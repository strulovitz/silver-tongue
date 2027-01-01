"""Test L4 (Bible Part 3): does the live model choose by meaning?

python -m live.choose_check [--model NAME]
Writes logs/choose/<model>.txt. Uses only testdata and the sample Cheat Sheet.
Whether an answer fits is judged by reading, never by this program.
"""

import argparse
import json
import statistics
import time

import requests

from engine.common import ROOT, _extract_json, fill_prompt, load_json, load_settings

SMALL_TALK = [
    "Can everyone hear me okay?",
    "Does anybody want coffee before we begin?",
    "Alex, how was your weekend?",
    "Let's move on to the office relocation, who wants to take that?",
]
SURPRISES = [
    "Alex, would you take over Marcus's reporting line if I asked you?",
    "Two engineers left because of how you treat people, Alex.",
    "The customer just called. They want to cancel the demo.",
]


class Check:
    def __init__(self, model=None):
        settings = load_settings()
        self.model = model or "silver-live"
        self.url = settings.get("LIVE_BASE_URL") or "http://localhost:11434/v1"
        self.sheet = load_json(ROOT / "events" / "sample-meeting" / "cheatsheet.json")
        self.moments = {m["id"]: m for m in self.sheet["moments"]}
        self.tones = {t["key"] for t in self.sheet["tones"]}
        self.name = self.sheet["our_guy_name"]
        self.system = fill_prompt("live_system.txt", {
            "OUR_GUY_NAME": self.name,
            "LIVE_BRIEF": self.sheet["live_brief"],
            "LESSONS": "\n".join(f"- {x}" for x in self.sheet["lessons"]),
            "PEOPLE": "\n".join(
                f"- {p['name']}, {p['role']}: {p['expect']}" for p in self.sheet["people"]),
            "TONES": "\n".join(f"{t['key']}: {t['meaning']}" for t in self.sheet["tones"]),
            "MOMENTS": "\n".join(
                f"{m['id']} | {m['cue']} | {m['situation']} | {m['lines'][m['best']]}"
                for m in self.sheet["moments"]),
        })
        self.out = []
        self.invalid = 0
        self.choice_seconds = []

    def say(self, text):
        print(text, flush=True)
        self.out.append(text)

    def call(self, user, max_tokens):
        started = time.monotonic()
        reply = requests.post(f"{self.url}/chat/completions", timeout=300, json={
            "model": self.model, "reasoning_effort": "none", "temperature": 0.2,
            "max_tokens": max_tokens, "response_format": {"type": "json_object"},
            "messages": [{"role": "system", "content": self.system},
                         {"role": "user", "content": user}]})
        reply.raise_for_status()
        data = reply.json()
        content = data["choices"][0]["message"]["content"]
        return _extract_json(content), time.monotonic() - started, data.get("usage")

    def one(self, tag, newest, recent=(), offered=()):
        recent_text = "\n".join(recent) or "(none)"
        try:
            answer, seconds, _ = self.call(fill_prompt("live_choose.txt", {
                "SO_FAR": "(nothing yet)", "RECENT": recent_text,
                "OFFERED": "\n".join(offered) or "(none)", "NEWEST": newest}), 80)
            choice = answer.get("choice")
        except Exception as error:
            answer, seconds, choice = {"means": type(error).__name__}, 0.0, None
        self.choice_seconds.append(seconds)
        line = ""
        if choice in self.moments:
            moment = self.moments[choice]
            line = moment["lines"][moment["best"]]
            offer = f"{choice}: {line}"
        elif choice == "none":
            offer = None
            try:
                written, more, _ = self.call(fill_prompt("live_write.txt", {
                    "SO_FAR": "(nothing yet)", "RECENT": recent_text,
                    "NEWEST": newest, "OUR_GUY_NAME": self.name}), 220)
                seconds += more
                line = json.dumps(written.get("lines"), ensure_ascii=False)
                best = (written.get("lines") or {}).get(written.get("best"))
                offer = f"new: {best}" if best else None
                if set(written.get("lines") or {}) != self.tones or not best:
                    self.invalid += 1
            except Exception as error:
                self.invalid += 1
                line = f"writing failed: {type(error).__name__}"
        else:
            offer = None
            if choice != "quiet":
                self.invalid += 1
        self.say(f"{tag} [{choice}] {seconds:.1f}s\n  heard: {newest}\n"
                 f"  means: {answer.get('means')}\n  answer: {line}")
        return choice, offer

    def run(self):
        _, seconds, usage = self.call("Hello.", 20)
        self.say(f"model {self.model}, loading {seconds:.1f}s, usage {usage}")
        self.say("\nTWENTY SENTENCES")
        prepared = exact = 0
        for moment in self.sheet["moments"][:20]:
            choice, _ = self.one(moment["id"], moment["also_heard_as"][0])
            prepared += choice in self.moments
            exact += choice == moment["id"]
        self.say("\nA MEETING IT HAS NEVER SEEN")
        run = load_json(ROOT / "testdata" / "extra-run.json")
        heard, offered = [], []
        for turn in run.get("run", run)["turns"]:
            _, offer = self.one(f"{turn['n']} {turn['name']}", turn["says"],
                                heard[-12:], offered[-4:])
            heard.append(turn["says"])
            if offer:
                offered.append(offer)
        self.say("\nSMALL TALK (all must be quiet)")
        quiet = sum(self.one("-", s)[0] == "quiet" for s in SMALL_TALK)
        self.say("\nSURPRISES (none of them may be quiet)")
        awake = sum(self.one("-", s)[0] not in ("quiet", None) for s in SURPRISES)
        median = statistics.median(self.choice_seconds)
        passed = (self.invalid == 0 and prepared >= 14 and quiet == len(SMALL_TALK)
                  and awake == len(SURPRISES) and median <= 3)
        self.say(f"\nprepared {prepared} of 20 (the very same moment {exact}), small talk quiet "
                 f"{quiet} of {len(SMALL_TALK)}, surprises noticed {awake} of {len(SURPRISES)}, "
                 f"invalid {self.invalid}, median choice {median:.2f}s, "
                 f"longest {max(self.choice_seconds):.2f}s")
        self.say("PASSED, now read the answers" if passed else "FAILED")
        folder = ROOT / "logs" / "choose"
        folder.mkdir(parents=True, exist_ok=True)
        path = folder / (self.model.replace("/", "_").replace(":", "_") + ".txt")
        path.write_text("\n".join(self.out) + "\n", encoding="utf-8")
        return passed


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--model")
    raise SystemExit(0 if Check(parser.parse_args().model).run() else 1)
