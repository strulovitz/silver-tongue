"""Silver Tongue shared utilities.

The settings, JSON, logging, prompt, JSON extraction and HTTP helpers in this
file are adapted from Crystal Balls pipeline/common.py.

MIT License
Copyright (c) 2026 Nir Strulovitz

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
"""

import hashlib
import json
import re
import threading
import time
from datetime import datetime
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parent.parent
SYSTEM_MESSAGE = (
    "You are part of Silver Tongue, a system that prepares one person for one "
    "real conversation. Do the task exactly. Return one JSON object and nothing "
    "else: no Markdown, no commentary. Write natural spoken English."
)

_PLACEHOLDER_RE = re.compile(r"\{\{(\w+)\}\}")
_THINK_RE = re.compile(r"<think>.*?</think>", re.DOTALL | re.IGNORECASE)
_FENCE_RE = re.compile(r"```(?:json)?\s*", re.IGNORECASE)
_response_format_unsupported = set()
_active_log_path = None
_usage_lock = threading.Lock()
_usage = {"calls": 0, "prompt_tokens": 0, "completion_tokens": 0}
LAST_REQUEST_OPTIONS = {}


class StopRequested(Exception):
    """The user asked the Engine to stop cleanly."""


class SpendLimitReached(Exception):
    """The configured call limit has been reached."""


def load_settings(path=None):
    """Read config/settings.env (KEY=VALUE per line) into a dict of strings."""
    if path is None:
        path = ROOT / "config" / "settings.env"
    path = Path(path)
    settings = {}
    if not path.exists():
        return settings
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        settings[key.strip()] = value.strip()
    return settings


def load_json(path):
    with Path(path).open("r", encoding="utf-8") as handle:
        return json.load(handle)


def save_json(path, obj):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    text = json.dumps(obj, indent=2, ensure_ascii=False, sort_keys=False) + "\n"
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(text, encoding="utf-8")
    temporary.replace(path)


def set_log_path(path):
    global _active_log_path
    _active_log_path = Path(path) if path else None
    if _active_log_path:
        _active_log_path.parent.mkdir(parents=True, exist_ok=True)


def log(message):
    line = f"{datetime.now().strftime('%H:%M:%S')} {message}"
    print(line, flush=True)
    if _active_log_path:
        try:
            with _active_log_path.open("a", encoding="utf-8") as handle:
                handle.write(line + "\n")
        except OSError:
            pass


def fill_prompt(prompt_file, variables):
    path = ROOT / "prompts" / prompt_file
    template = path.read_text(encoding="utf-8")
    needed = set(_PLACEHOLDER_RE.findall(template))
    missing = [name for name in needed if name not in variables]
    if missing:
        raise KeyError(f"Missing variables for {prompt_file}: {sorted(missing)}")

    def substitute(match):
        return str(variables[match.group(1)])

    return _PLACEHOLDER_RE.sub(substitute, template)


def _extract_json(text):
    text = _THINK_RE.sub("", text or "")
    text = _FENCE_RE.sub("", text).replace("```", "")
    start = text.find("{")
    end = text.rfind("}")
    if start == -1 or end == -1 or end < start:
        raise ValueError("No JSON object found in model reply")
    return json.loads(text[start:end + 1])


def seed_for(event_id, step_name, attempt=1):
    digest = hashlib.sha256(f"{event_id}|{step_name}".encode("utf-8")).hexdigest()
    return int(digest[:8], 16) % (2 ** 31 - 1000) + (attempt - 1)


def usage_snapshot():
    with _usage_lock:
        return dict(_usage)


def restore_usage(saved):
    with _usage_lock:
        _usage.update({
            "calls": int(saved.get("calls", 0)),
            "prompt_tokens": int(saved.get("prompt_tokens", 0)),
            "completion_tokens": int(saved.get("completion_tokens", 0)),
        })


def _record_call():
    with _usage_lock:
        _usage["calls"] += 1


def _record_tokens(data):
    usage = data.get("usage") or {}
    with _usage_lock:
        _usage["prompt_tokens"] += int(usage.get("prompt_tokens") or 0)
        _usage["completion_tokens"] += int(usage.get("completion_tokens") or 0)


def _guard(settings, stop_check):
    if stop_check:
        stop_check()
    limit = int(settings.get("MAX_TOTAL_CALLS", 1500))
    if usage_snapshot()["calls"] >= limit:
        raise SpendLimitReached(f"Stopped at MAX_TOTAL_CALLS={limit}")


def _chat_completion(messages, settings, role, model, temperature, thinking,
                     max_tokens, seed=None, use_response_format=True):
    base_url = settings.get(f"{role}_BASE_URL", settings.get("LLM_BASE_URL", "")).rstrip("/")
    if not base_url:
        raise ValueError(f"Missing LLM_BASE_URL for role {role}")
    api_key = settings.get(f"{role}_API_KEY", settings.get("LLM_API_KEY", ""))
    timeout = int(settings.get("LLM_TIMEOUT_SECONDS", 300))
    style = settings.get(f"{role}_THINKING_STYLE", settings.get("THINKING_STYLE", "openrouter"))
    payload = {
        "model": model,
        "messages": messages,
        "temperature": temperature,
        "max_tokens": max_tokens,
    }
    if use_response_format:
        payload["response_format"] = {"type": "json_object"}
    if seed is not None:
        payload["seed"] = int(seed)
    if style == "ollama":
        if not thinking:
            payload["reasoning_effort"] = "none"
    elif style == "openrouter":
        payload["reasoning"] = {"enabled": bool(thinking)}
    else:
        raise ValueError(f"Unknown THINKING_STYLE for {role}: {style}")

    LAST_REQUEST_OPTIONS.clear()
    LAST_REQUEST_OPTIONS.update({key: value for key, value in payload.items() if key != "messages"})
    headers = {"Content-Type": "application/json"}
    if api_key:
        headers["Authorization"] = f"Bearer {api_key}"
    _record_call()
    return requests.post(
        f"{base_url}/chat/completions", json=payload, headers=headers, timeout=timeout,
    )


def _role_options(role, explicit_model, settings):
    model = explicit_model or settings.get(f"MODEL_{role}", "").strip()
    if not model:
        raise ValueError(f"Missing MODEL_{role} in config/settings.env")
    thinking = str(settings.get(f"THINKING_{role}", "off")).lower() == "on"
    temperature = float(settings.get(
        "TEMPERATURE_CAST" if role == "CAST" else "TEMPERATURE_OTHER", 0.9 if role == "CAST" else 0.6,
    ))
    token_key = "MAX_TOKENS_THINKING" if thinking else "MAX_TOKENS_PLAIN"
    max_tokens = int(settings.get(token_key, 30000 if thinking else 4000))
    return model, thinking, temperature, max_tokens


def llm_json(prompt_file, variables, validator, role, event_id, step_name,
             settings=None, explicit_model=None, stop_check=None, post_process=None):
    """Call one role, validate its JSON, and retry up to the configured limit."""
    if settings is None:
        settings = load_settings()
    model, thinking, temperature, max_tokens = _role_options(role, explicit_model, settings)
    base_url = settings.get(f"{role}_BASE_URL", settings.get("LLM_BASE_URL", "")).rstrip("/")
    max_retries = int(settings.get("LLM_MAX_RETRIES", 3))
    messages = [
        {"role": "system", "content": SYSTEM_MESSAGE},
        {"role": "user", "content": fill_prompt(prompt_file, variables)},
    ]
    use_response_format = base_url not in _response_format_unsupported
    last_reply = None
    attempt = 0
    while attempt < max_retries:
        attempt += 1
        started = time.monotonic()
        try:
            _guard(settings, stop_check)
            response = _chat_completion(
                messages, settings, role, model, temperature, thinking, max_tokens,
                seed=seed_for(event_id, step_name, attempt),
                use_response_format=use_response_format,
            )
        except requests.RequestException as error:
            log(f"[{event_id} {step_name}] request error on attempt {attempt}: {error}")
            last_reply = f"(request error: {error})"
            continue

        if response.status_code == 429:
            retry_after = response.headers.get("Retry-After")
            wait = float(retry_after) if retry_after and retry_after.isdigit() else min(2 ** attempt, 30)
            log(f"[{event_id} {step_name}] HTTP 429; waiting {wait:g}s without using an attempt")
            attempt -= 1
            time.sleep(wait)
            continue
        if response.status_code != 200 and use_response_format and "response_format" in response.text.lower():
            use_response_format = False
            _response_format_unsupported.add(base_url)
            attempt -= 1
            continue
        if response.status_code != 200:
            log(f"[{event_id} {step_name}] HTTP {response.status_code} on attempt {attempt}: {response.text[:300]}")
            last_reply = response.text
            continue

        try:
            data = response.json()
        except ValueError:
            last_reply = response.text
            continue
        _record_tokens(data)
        try:
            message = data["choices"][0]["message"]
            reply = message.get("content") or ""
        except (KeyError, IndexError, TypeError, AttributeError) as error:
            log(f"[{event_id} {step_name}] malformed success response on attempt {attempt}: {error}")
            last_reply = response.text
            continue
        last_reply = reply
        log(
            f"[{event_id} {step_name}] attempt {attempt}: {time.monotonic() - started:.1f}s, "
            f"calls={usage_snapshot()['calls']}"
        )
        try:
            obj = _extract_json(reply)
            if post_process:
                obj = post_process(obj)
            validator(obj)
            return obj
        except (ValueError, KeyError, TypeError, json.JSONDecodeError) as error:
            log(f"[{event_id} {step_name}] attempt {attempt} rejected: {str(error)[:500]}")
            if attempt < max_retries:
                messages.append({"role": "assistant", "content": reply})
                messages.append({
                    "role": "user",
                    "content": (
                        f"Your previous answer was rejected for these reasons: {error}\n"
                        "Return only corrected JSON, with the same structure, no commentary.\n"
                        "If any line exceeded a word limit, rewrite that line with a safety margin: "
                        "at most 13 words for a 14-word limit, or at most 11 for a 12-word limit. "
                        "Do not repeat the offending line."
                    ),
                })

    log(f"[{event_id} {step_name}] FAILED after {max_retries} attempts")
    failure_path = ROOT / "logs" / "engine" / f"{event_id}_{step_name}_failed.txt"
    failure_path.parent.mkdir(parents=True, exist_ok=True)
    failure_path.write_text(last_reply or "(no reply received)", encoding="utf-8")
    return None


def llm_ping(role, settings=None, explicit_model=None):
    """Test one role and report its model, time and whether reasoning text returned."""
    if settings is None:
        settings = load_settings()
    model, thinking, temperature, max_tokens = _role_options(role, explicit_model, settings)
    started = time.monotonic()
    try:
        _guard(settings, None)
        response = _chat_completion(
            [{"role": "user", "content": "Reply with the single word OK."}],
            settings, role, model, temperature, thinking, max_tokens,
            use_response_format=False,
        )
        elapsed = time.monotonic() - started
        if response.status_code != 200:
            return {"works": False, "model": model, "seconds": round(elapsed, 2),
                    "thinking": thinking, "reasoning_text": False, "error": response.text[:300]}
        data = response.json()
        _record_tokens(data)
        message = data["choices"][0]["message"]
        reasoning = message.get("reasoning") or message.get("reasoning_content") or ""
        return {"works": True, "model": model, "seconds": round(elapsed, 2),
                "thinking": thinking, "reasoning_text": bool(reasoning)}
    except (requests.RequestException, ValueError, KeyError) as error:
        return {"works": False, "model": model, "seconds": round(time.monotonic() - started, 2),
                "thinking": thinking, "reasoning_text": False, "error": str(error)}
