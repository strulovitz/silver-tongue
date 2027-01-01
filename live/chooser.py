"""The live model: choose a prepared moment, write new lines, or stay quiet.

Bible Part 3, sections 3.6 and 3.7. One local model, thinking off. The system
message is built once per session and never changes, so the server keeps it
cached. Every call streams, so that a cancelled call really stops.
"""

import json
import time

import requests

from engine.common import _extract_json, fill_prompt, log

MAX_WRITE_WORDS = 18
CONNECT_TIMEOUT_SECONDS = 5
WARM_UP_SECONDS = 120


class Cancelled(Exception):
    """The call was cancelled because a newer sentence arrived."""


def _tone_keys(cheatsheet):
    return [tone["key"] for tone in cheatsheet.get("tones", [])]


def clean_written(obj, tone_keys):
    """Keep the usable lines of a written answer; drop only the bad ones."""
    lines = obj.get("lines") if isinstance(obj, dict) else None
    kept = {}
    if isinstance(lines, dict):
        for key in tone_keys:
            line = lines.get(key)
            if isinstance(line, str) and line.strip() and len(line.split()) <= MAX_WRITE_WORDS:
                kept[key] = line.strip()
    if not kept:
        return None
    best = obj.get("best")
    if best not in kept:
        best = next(iter(kept))
    return {"lines": kept, "best": best}


def _offered_prefix(entry):
    if not isinstance(entry, str) or ":" not in entry:
        return None, None
    prefix, rest = entry.split(":", 1)
    return prefix.strip(), rest.strip()


def avoid_repeat(moment, tone_keys, offered, current_best):
    """Never say the same words twice in a row from one moment."""
    lines = moment.get("lines", {})
    offered_lines = []
    for entry in offered or []:
        prefix, rest = _offered_prefix(entry)
        if prefix == moment.get("id") and rest:
            offered_lines.append(rest)
    if not offered_lines:
        return current_best
    offered_tones = []
    for rest in offered_lines:
        for key in tone_keys:
            if lines.get(key, "").strip() == rest:
                offered_tones.append(key)
                break
    if not offered_tones:
        offered_tones = [current_best] if current_best in tone_keys else [tone_keys[0]]
    last = offered_tones[-1]
    start = tone_keys.index(last)
    count = len(tone_keys)
    for step in range(1, count + 1):
        key = tone_keys[(start + step) % count]
        if lines.get(key, "").strip() not in offered_lines:
            return key
    return tone_keys[(start + 1) % count]


class Chooser:
    def __init__(self, cheatsheet, settings):
        self.settings = settings
        self.cheatsheet = cheatsheet
        self.tone_keys = _tone_keys(cheatsheet)
        self.moments = {moment["id"]: moment for moment in cheatsheet.get("moments", [])}
        self.our_guy_name = cheatsheet.get("our_guy_name") or "our guy"
        self.model = (settings.get("MODEL_LIVE") or "").strip()
        self.base_url = (settings.get("LIVE_BASE_URL") or "http://localhost:11434/v1").rstrip("/")
        self.api_key = settings.get("LIVE_API_KEY", "")
        self.style = (settings.get("LIVE_THINKING_STYLE") or "ollama").strip()
        self.thinking = str(settings.get("THINKING_LIVE", "off")).lower() == "on"
        self.choose_max_tokens = int(settings.get("CHOOSE_MAX_TOKENS", 80))
        self.write_max_tokens = int(settings.get("WRITE_MAX_TOKENS", 220))
        self.context_sentences = int(settings.get("CONTEXT_SENTENCES", 12))
        self.timeout = float(settings.get("LIVE_TIMEOUT_SECONDS", 12))
        self.temperature = 0.2
        self.usage = {"calls": 0, "prompt_tokens": 0, "completion_tokens": 0}
        people = "\n".join(
            f"- {person['name']}, {person['role']}: {person.get('expect', '')}"
            for person in cheatsheet.get("people", [])
        )
        tones = "\n".join(
            f"{tone['key']}: {tone['meaning']}" for tone in cheatsheet.get("tones", [])
        )
        moments = "\n".join(
            f"{m['id']} | {m['cue']} | {m.get('situation', '')} | {m['lines'][m['best']]}"
            for m in cheatsheet.get("moments", []) if m.get("best") in m.get("lines", {})
        )
        self.system_prompt = fill_prompt("live_system.txt", {
            "OUR_GUY_NAME": self.our_guy_name,
            "LIVE_BRIEF": cheatsheet.get("live_brief", ""),
            "LESSONS": "\n".join(f"- {lesson}" for lesson in cheatsheet.get("lessons", [])),
            "PEOPLE": people,
            "TONES": tones,
            "MOMENTS": moments,
        })

    def _headers(self):
        headers = {"Content-Type": "application/json"}
        if self.api_key:
            headers["Authorization"] = f"Bearer {self.api_key}"
        return headers

    def _payload(self, user_text, max_tokens):
        payload = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": self.system_prompt},
                {"role": "user", "content": user_text},
            ],
            "temperature": self.temperature,
            "max_tokens": int(max_tokens),
            "response_format": {"type": "json_object"},
            "stream": True,
            "stream_options": {"include_usage": True},
        }
        if self.style == "ollama":
            if not self.thinking:
                payload["reasoning_effort"] = "none"
        elif self.style == "openrouter":
            payload["reasoning"] = {"enabled": bool(self.thinking)}
        return payload

    def _call(self, user_text, max_tokens, cancel_event=None, timeout=None):
        if not self.model:
            raise ValueError("Missing MODEL_LIVE in config/settings.env")
        if cancel_event is not None and cancel_event.is_set():
            raise Cancelled()
        timeout = float(timeout or self.timeout)
        url = f"{self.base_url}/chat/completions"
        payload = self._payload(user_text, max_tokens)
        headers = self._headers()
        started = time.monotonic()
        deadline = started + timeout
        response = None
        for attempt in (1, 2):
            if cancel_event is not None and cancel_event.is_set():
                raise Cancelled()
            response = requests.post(
                url, json=payload, headers=headers, stream=True,
                timeout=(min(CONNECT_TIMEOUT_SECONDS, timeout), timeout),
            )
            if response.status_code == 200:
                break
            body = ""
            try:
                body = response.text[:500]
            except Exception:
                pass
            response.close()
            if (attempt == 1 and "response_format" in body.lower()
                    and "response_format" in payload):
                payload.pop("response_format", None)
                continue
            raise RuntimeError(f"HTTP {response.status_code}")
        content = []
        try:
            content_type = (response.headers.get("Content-Type") or "").lower()
            if "event-stream" in content_type or "text/stream" in content_type:
                for raw in response.iter_lines(decode_unicode=False):
                    if cancel_event is not None and cancel_event.is_set():
                        raise Cancelled()
                    if raw is None:
                        continue
                    if isinstance(raw, bytes):
                        raw = raw.decode("utf-8", "replace")
                    line = raw.strip()
                    if not line:
                        continue
                    data = line[5:].strip() if line.startswith("data:") else line
                    if data == "[DONE]":
                        break
                    try:
                        chunk = json.loads(data)
                    except ValueError:
                        continue
                    if isinstance(chunk, dict) and chunk.get("error"):
                        raise RuntimeError(str(chunk["error"])[:200])
                    self._add_usage(chunk.get("usage") if isinstance(chunk, dict) else None)
                    choices = chunk.get("choices") if isinstance(chunk, dict) else None
                    if choices:
                        delta = choices[0].get("delta") or choices[0].get("message") or {}
                        piece = delta.get("content")
                        if isinstance(piece, str):
                            content.append(piece)
                    if time.monotonic() > deadline:
                        raise TimeoutError("live call exceeded LIVE_TIMEOUT_SECONDS")
            else:
                data = response.json()
                if isinstance(data, dict) and data.get("error"):
                    raise RuntimeError(str(data["error"])[:200])
                self._add_usage(data.get("usage") if isinstance(data, dict) else None)
                reply = data["choices"][0]["message"].get("content") or ""
                content.append(reply)
        finally:
            response.close()
        elapsed = time.monotonic() - started
        self.usage["calls"] += 1
        return _extract_json("".join(content)), elapsed

    def _add_usage(self, usage):
        if not isinstance(usage, dict):
            return
        self.usage["prompt_tokens"] += int(usage.get("prompt_tokens") or 0)
        self.usage["completion_tokens"] += int(usage.get("completion_tokens") or 0)

    def warm_up(self, cancel_event=None):
        """Load the model and let the server read the long beginning once."""
        try:
            _, elapsed = self._call(
                "Hello.", 20, cancel_event=cancel_event,
                timeout=max(self.timeout, WARM_UP_SECONDS),
            )
            log(f"live model ready in {elapsed:.2f}s")
            return elapsed
        except Cancelled:
            raise
        except Exception as error:
            log(f"live model warm-up failed: {type(error).__name__}: {str(error)[:120]}")
            return None

    def choose(self, newest, recent, so_far="", offered=None, cancel_event=None):
        offered = list(offered or [])
        prompt = fill_prompt("live_choose.txt", {
            "SO_FAR": so_far or "(nothing yet)",
            "RECENT": "\n".join(recent) if recent else "(none)",
            "OFFERED": "\n".join(offered) if offered else "(none)",
            "NEWEST": newest,
        })
        try:
            obj, elapsed = self._call(
                prompt, self.choose_max_tokens, cancel_event=cancel_event,
            )
        except Cancelled:
            raise
        except Exception as error:
            log(f"live choose failed: {type(error).__name__}: {str(error)[:120]}")
            return {"kind": "failed", "error": type(error).__name__, "seconds": 0.0}
        means = obj.get("means") if isinstance(obj, dict) else ""
        means = means.strip() if isinstance(means, str) else ""
        choice = obj.get("choice") if isinstance(obj, dict) else None
        if choice == "quiet":
            return {"kind": "quiet", "means": means, "seconds": elapsed}
        if choice == "none":
            return {"kind": "write", "means": means, "seconds": elapsed}
        if isinstance(choice, str) and choice in self.moments:
            moment = self.moments[choice]
            best = obj.get("best") if isinstance(obj, dict) else None
            if best not in self.tone_keys:
                best = moment["best"]
            best = avoid_repeat(moment, self.tone_keys, offered, best)
            return {
                "kind": "prepared", "moment": choice,
                "lines": dict(moment["lines"]), "best": best,
                "means": means, "seconds": elapsed,
            }
        log("live choose failed: invalid choice")
        return {"kind": "failed", "error": "invalid choice", "seconds": elapsed, "means": means}

    def _reserve(self, error=None, seconds=0.0):
        reserve = self.cheatsheet.get("last_resort") or {}
        lines = {}
        for key in self.tone_keys:
            values = reserve.get(key)
            if isinstance(values, list):
                for value in values:
                    if isinstance(value, str) and value.strip():
                        lines[key] = value.strip()
                        break
        if not lines:
            return {"kind": "failed", "error": error or "no last_resort", "seconds": seconds}
        best = self.tone_keys[0] if self.tone_keys[0] in lines else next(iter(lines))
        return {"kind": "last_resort", "lines": lines, "best": best,
                "error": error, "seconds": seconds}

    def last_resort(self):
        """The reserved lines for the rare moment the model failed."""
        return self._reserve()

    def write(self, newest, recent, so_far="", cancel_event=None):
        prompt = fill_prompt("live_write.txt", {
            "SO_FAR": so_far or "(nothing yet)",
            "RECENT": "\n".join(recent) if recent else "(none)",
            "NEWEST": newest,
            "OUR_GUY_NAME": self.our_guy_name,
        })
        try:
            obj, elapsed = self._call(
                prompt, self.write_max_tokens, cancel_event=cancel_event,
            )
        except Cancelled:
            raise
        except Exception as error:
            log(f"live write failed: {type(error).__name__}: {str(error)[:120]}")
            return self._reserve(type(error).__name__)
        cleaned = clean_written(obj, self.tone_keys)
        if cleaned is None:
            log("live write failed: no usable lines")
            return self._reserve("no usable lines", elapsed)
        dropped = [k for k in self.tone_keys if k not in cleaned["lines"]]
        if dropped:
            log(f"live write dropped long or empty lines: {','.join(dropped)}")
        return {
            "kind": "new", "lines": cleaned["lines"], "best": cleaned["best"],
            "seconds": elapsed, "dropped": dropped,
        }

    def summarize(self, so_far, sentences, cancel_event=None):
        prompt = fill_prompt("live_sofar.txt", {
            "SO_FAR": so_far or "(nothing yet)",
            "SENTENCES": "\n".join(sentences),
            "OUR_GUY_NAME": self.our_guy_name,
        })
        try:
            obj, elapsed = self._call(
                prompt, self.write_max_tokens, cancel_event=cancel_event,
            )
        except Cancelled:
            raise
        except Exception as error:
            log(f"live summary failed: {type(error).__name__}: {str(error)[:120]}")
            return None
        text = obj.get("so_far") if isinstance(obj, dict) else None
        if isinstance(text, str) and text.strip():
            log(f"live summary ok in {elapsed:.2f}s")
            return text.strip()
        return None
