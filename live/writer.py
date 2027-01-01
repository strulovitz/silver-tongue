"""The live model call: four lines for the newest sentence."""

import json
import time

import requests

from engine.common import ROOT, _extract_json, fill_prompt, load_json, load_settings, log

MAX_LINE_WORDS = 14


def _nearest_text(nearest):
    blocks = []
    for moment in nearest or []:
        best = moment.get("best")
        best_line = moment.get("lines", {}).get(best, "")
        blocks.append(
            f"cue: {moment.get('cue', '')}\n"
            f"situation: {moment.get('situation', '')}\n"
            f"best line ({best}): {best_line}"
        )
    return "\n\n".join(blocks) if blocks else "(none)"


def validate_live_answer(obj, tone_keys):
    if not isinstance(obj, dict):
        raise ValueError("answer is not an object")
    lines = obj.get("lines")
    if not isinstance(lines, dict):
        raise ValueError("lines must be an object")
    if set(lines) != set(tone_keys):
        raise ValueError(f"lines keys must be exactly {sorted(tone_keys)}")
    for key, line in lines.items():
        if not isinstance(line, str) or not line.strip():
            raise ValueError(f"lines.{key} is empty")
        if len(line.split()) > MAX_LINE_WORDS:
            raise ValueError(f"lines.{key} has more than {MAX_LINE_WORDS} words")
    if obj.get("best") not in tone_keys:
        raise ValueError("best must be one of the tone keys")
    return obj


class LiveWriter:
    def __init__(self, cheatsheet, settings=None):
        if settings is None:
            settings = load_settings()
        self.settings = settings
        self.cheatsheet = cheatsheet
        self.tone_keys = [tone["key"] for tone in cheatsheet["tones"]]
        self.our_guy_name = cheatsheet.get("our_guy_name") or "our guy"
        self.model = settings.get("MODEL_LIVE", "").strip()
        self.base_url = settings.get("LIVE_BASE_URL", settings.get("LLM_BASE_URL", "")).rstrip("/")
        self.api_key = settings.get("LIVE_API_KEY", settings.get("LLM_API_KEY", ""))
        self.style = settings.get(
            "LIVE_THINKING_STYLE", settings.get("THINKING_STYLE", "openrouter"),
        ).strip()
        self.thinking = str(settings.get("THINKING_LIVE", "off")).lower() == "on"
        self.max_tokens = int(settings.get("LIVE_MAX_TOKENS", 200))
        self.timeout = float(settings.get("LIVE_TIMEOUT_SECONDS", 8))
        self.temperature = float(settings.get("TEMPERATURE_OTHER", 0.6))
        self.usage = {"calls": 0, "prompt_tokens": 0, "completion_tokens": 0}
        people = "\n".join(
            f"- {person['name']}, {person['role']}: {person.get('expect', '')}"
            for person in cheatsheet.get("people", [])
        )
        tones = "\n".join(
            f"{tone['key']}: {tone['meaning']}" for tone in cheatsheet["tones"]
        )
        self.system_prompt = fill_prompt("live_system.txt", {
            "OUR_GUY_NAME": self.our_guy_name,
            "LIVE_BRIEF": cheatsheet.get("live_brief", ""),
            "LESSONS": "\n".join(f"- {lesson}" for lesson in cheatsheet.get("lessons", [])),
            "PEOPLE": people,
            "TONES": tones,
        })

    def _post(self, messages, max_tokens=None):
        if not self.model:
            raise ValueError("Missing MODEL_LIVE in config/settings.env")
        payload = {
            "model": self.model,
            "messages": messages,
            "temperature": self.temperature,
            "max_tokens": int(max_tokens or self.max_tokens),
            "response_format": {"type": "json_object"},
        }
        if self.style == "ollama":
            if not self.thinking:
                payload["reasoning_effort"] = "none"
        elif self.style == "openrouter":
            payload["reasoning"] = {"enabled": bool(self.thinking)}
        headers = {"Content-Type": "application/json"}
        if self.api_key:
            headers["Authorization"] = f"Bearer {self.api_key}"
        started = time.monotonic()
        response = requests.post(
            f"{self.base_url}/chat/completions", json=payload, headers=headers,
            timeout=self.timeout,
        )
        if response.status_code != 200 and "response_format" in response.text.lower():
            payload.pop("response_format", None)
            response = requests.post(
                f"{self.base_url}/chat/completions", json=payload, headers=headers,
                timeout=self.timeout,
            )
        elapsed = time.monotonic() - started
        if response.status_code != 200:
            raise RuntimeError(f"HTTP {response.status_code}")
        data = response.json()
        usage = data.get("usage") or {}
        self.usage["calls"] += 1
        self.usage["prompt_tokens"] += int(usage.get("prompt_tokens") or 0)
        self.usage["completion_tokens"] += int(usage.get("completion_tokens") or 0)
        reply = data["choices"][0]["message"].get("content") or ""
        return _extract_json(reply), elapsed

    def write(self, newest, recent, so_far, nearest):
        user_prompt = fill_prompt("live_turn.txt", {
            "SO_FAR": so_far or "(nothing yet)",
            "RECENT": "\n".join(recent) if recent else "(none)",
            "NEAREST": _nearest_text(nearest),
            "NEWEST": newest,
        })
        messages = [
            {"role": "system", "content": self.system_prompt},
            {"role": "user", "content": user_prompt},
        ]
        try:
            obj, elapsed = self._post(messages)
            validate_live_answer(obj, self.tone_keys)
            log(f"live writer ok in {elapsed:.2f}s")
            return obj
        except Exception as error:
            log(f"live writer failed: {type(error).__name__}: {str(error)[:120]}")
            return None

    def summarize(self, so_far, sentences):
        prompt = fill_prompt("live_sofar.txt", {
            "SO_FAR": so_far or "(nothing yet)",
            "SENTENCES": "\n".join(sentences),
            "OUR_GUY_NAME": self.our_guy_name,
        })
        messages = [
            {"role": "system", "content": self.system_prompt},
            {"role": "user", "content": prompt},
        ]
        try:
            obj, elapsed = self._post(messages)
            text = obj.get("so_far")
            if isinstance(text, str) and text.strip():
                log(f"live summary ok in {elapsed:.2f}s")
                return text.strip()
        except Exception as error:
            log(f"live summary failed: {type(error).__name__}: {str(error)[:120]}")
        return None
