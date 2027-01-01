"""Offline tests for the chooser and the session, with a fake model. No GPU."""

import json
import threading
import time
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from engine.common import ROOT, load_json

from .chooser import Cancelled, Chooser, avoid_repeat, clean_written
from .session import Session

SHEET = load_json(ROOT / "events" / "sample-meeting" / "cheatsheet.json")
TONE_KEYS = [tone["key"] for tone in SHEET["tones"]]


class FakeStt:
    def load(self):
        pass

    def transcribe(self, audio):
        return ""


class FakeListener:
    def __init__(self):
        self.buffer = []


class Handler:
    def __init__(self):
        self.events = []

    def heard(self, n, text):
        self.events.append(("heard", n, text))

    def pending(self, n):
        self.events.append(("pending", n))

    def quiet(self, n):
        self.events.append(("quiet", n))

    def lines(self, n, kind, lines, best):
        self.events.append(("lines", n, kind, dict(lines), best))

    def kinds(self):
        return [(e[0], e[1]) for e in self.events]


class FakeChooser:
    def __init__(self, choose_fn=None, write_fn=None, summarize_fn=None):
        self.usage = {"calls": 0, "prompt_tokens": 0, "completion_tokens": 0}
        self.choose_fn = choose_fn
        self.write_fn = write_fn
        self.summarize_fn = summarize_fn
        self.choose_calls = []
        self.write_calls = []
        self.summary_calls = []
        self.active = 0
        self.max_active = 0
        self._mu = threading.Lock()

    def _enter(self):
        with self._mu:
            self.active += 1
            self.max_active = max(self.max_active, self.active)

    def _exit(self):
        with self._mu:
            self.active -= 1

    def warm_up(self, cancel_event=None):
        return 0.0

    def last_resort(self):
        reserve = SHEET.get("last_resort") or {}
        lines = {}
        for key in TONE_KEYS:
            for value in reserve.get(key, []):
                if isinstance(value, str) and value.strip():
                    lines[key] = value.strip()
                    break
        if not lines:
            return {"kind": "failed"}
        best = TONE_KEYS[0] if TONE_KEYS[0] in lines else next(iter(lines))
        return {"kind": "last_resort", "lines": lines, "best": best}

    def choose(self, text, recent, so_far="", offered=None, cancel_event=None):
        self._enter()
        self.usage["calls"] += 1
        try:
            self.choose_calls.append((text, list(offered or [])))
            if self.choose_fn:
                return self.choose_fn(text, recent, so_far, offered, cancel_event)
            return {"kind": "quiet", "means": "", "seconds": 0.0}
        finally:
            self._exit()

    def write(self, newest, recent, so_far="", cancel_event=None):
        self._enter()
        self.usage["calls"] += 1
        try:
            self.write_calls.append(newest)
            if self.write_fn:
                return self.write_fn(newest, recent, so_far, cancel_event)
            return {"kind": "failed"}
        finally:
            self._exit()

    def summarize(self, so_far, sentences, cancel_event=None):
        self._enter()
        self.usage["calls"] += 1
        try:
            self.summary_calls.append((so_far, list(sentences)))
            if self.summarize_fn:
                return self.summarize_fn(so_far, sentences, cancel_event)
            return None
        finally:
            self._exit()


def base_settings(**overrides):
    settings = {
        "MODEL_LIVE": "fake-live",
        "LIVE_BASE_URL": "http://127.0.0.1:9/v1",
        "LIVE_API_KEY": "",
        "LIVE_THINKING_STYLE": "ollama",
        "THINKING_LIVE": "off",
        "CHOOSE_MAX_TOKENS": 80,
        "WRITE_MAX_TOKENS": 220,
        "CONTEXT_SENTENCES": 12,
        "SUMMARY_EVERY": 0,
        "MAX_TOTAL_CALLS": 1500,
        "LIVE_TIMEOUT_SECONDS": 2,
        "DEBUG_TRANSCRIPTS": "off",
    }
    settings.update(overrides)
    return settings


def make_session(chooser, handler, **overrides):
    return Session(
        base_settings(**overrides), event_id="sample-meeting", handler=handler,
        chooser=chooser, stt=FakeStt(), listener=FakeListener(),
    )


class _Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def do_POST(self):
        length = int(self.headers.get("Content-Length", "0"))
        raw = self.rfile.read(length)
        try:
            payload = json.loads(raw.decode("utf-8"))
        except Exception:
            payload = {}
        status, body = self.server.responder(payload)
        data = json.dumps(body).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        try:
            self.wfile.write(data)
        except Exception:
            pass


class FakeModelServer:
    def __init__(self, responder):
        self.server = ThreadingHTTPServer(("127.0.0.1", 0), _Handler)
        self.server.daemon_threads = True
        self.server.responder = responder
        port = self.server.server_address[1]
        self.url = f"http://127.0.0.1:{port}/v1"
        self.thread = None

    def __enter__(self):
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()
        return self

    def __exit__(self, *args):
        self.server.shutdown()
        self.server.server_close()


def request_kind(payload):
    content = payload.get("messages", [{}])[-1].get("content", "")
    if content.strip() == "Hello.":
        return "warm"
    if "ANSWERS ALREADY OFFERED TO HIM" in content:
        return "choose"
    if "Nothing we prepared answers this" in content:
        return "write"
    if "EARLIER SUMMARY:" in content:
        return "summary"
    return "other"


def reply(content):
    if not isinstance(content, str):
        content = json.dumps(content)
    return 200, {"choices": [{"message": {"content": content}}]}


class SessionTests(unittest.TestCase):
    def test_known_id_prepared(self):
        moment = SHEET["moments"][0]
        chooser = FakeChooser(choose_fn=lambda *a: {
            "kind": "prepared", "moment": moment["id"],
            "lines": dict(moment["lines"]), "best": moment["best"],
            "means": "Demands a decision now", "seconds": 0.1,
        })
        handler = Handler()
        session = make_session(chooser, handler)
        session.start()
        try:
            session._handle_sentence("Take the contractor and eliminate overtime.", 0.0, 1.0)
            self.assertTrue(session.wait_idle(5))
        finally:
            session.stop()
        lines_events = [e for e in handler.events if e[0] == "lines"]
        self.assertEqual(len(lines_events), 1)
        _, n, kind, lines, best = lines_events[0]
        self.assertEqual((n, kind, best), (1, "prepared", moment["best"]))
        self.assertEqual(lines, moment["lines"])
        self.assertIn(("heard", 1, "Take the contractor and eliminate overtime."), handler.events)
        self.assertLess(
            handler.events.index(("heard", 1, "Take the contractor and eliminate overtime.")),
            handler.events.index(lines_events[0]),
        )
        record = session.records[1]
        self.assertEqual(record["kind"], "prepared")
        self.assertEqual(record["means"], "Demands a decision now")
        self.assertNotIn("text", record)

    def test_none_then_new(self):
        new_lines = {key: f"new line for {key}" for key in TONE_KEYS}
        chooser = FakeChooser(
            choose_fn=lambda *a: {"kind": "write", "means": "A surprise", "seconds": 0.1},
            write_fn=lambda *a: {"kind": "new", "lines": dict(new_lines),
                                 "best": TONE_KEYS[0], "seconds": 0.3},
        )
        handler = Handler()
        session = make_session(chooser, handler)
        session.start()
        try:
            session._handle_sentence("The customer just called. They want to cancel the demo.", 0.0, 1.0)
            self.assertTrue(session.wait_idle(5))
        finally:
            session.stop()
        self.assertEqual(
            handler.kinds(),
            [("heard", 1), ("pending", 1), ("lines", 1)],
        )
        line_event = [e for e in handler.events if e[0] == "lines"][0]
        self.assertEqual(line_event[2], "new")
        self.assertEqual(line_event[3], new_lines)
        self.assertEqual(line_event[4], TONE_KEYS[0])
        self.assertEqual(len(chooser.write_calls), 1)
        self.assertEqual(session.records[1]["kind"], "new")

    def test_quiet(self):
        chooser = FakeChooser(choose_fn=lambda *a: {
            "kind": "quiet", "means": "Only a greeting", "seconds": 0.2,
        })
        handler = Handler()
        session = make_session(chooser, handler)
        session.start()
        try:
            session._handle_sentence("Can everyone hear me okay?", 0.0, 1.0)
            self.assertTrue(session.wait_idle(5))
        finally:
            session.stop()
        self.assertEqual(handler.kinds(), [("heard", 1), ("quiet", 1)])
        self.assertEqual(session.records[1]["kind"], "quiet")
        self.assertEqual(chooser.write_calls, [])

    def test_broken_json_uses_last_resort(self):
        responder = lambda payload: reply("this is not json at all")
        with FakeModelServer(responder) as server:
            settings = base_settings(LIVE_BASE_URL=server.url)
            chooser = Chooser(SHEET, settings)
            handler = Handler()
            session = make_session(chooser, handler, LIVE_BASE_URL=server.url)
            session.start()
            try:
                session._handle_sentence("Will you take the deal or not?", 0.0, 1.0)
                self.assertTrue(session.wait_idle(5))
            finally:
                session.stop()
        line_event = [e for e in handler.events if e[0] == "lines"][0]
        self.assertEqual(line_event[2], "last_resort")
        reserve = SHEET["last_resort"]
        for key in TONE_KEYS:
            self.assertEqual(line_event[3][key], reserve[key][0])
        self.assertNotIn(("pending", 1), handler.kinds())

    def test_timeout_uses_last_resort(self):
        def responder(payload):
            if request_kind(payload) == "warm":
                return reply({})
            time.sleep(1.5)
            return reply({"means": "late", "choice": "quiet"})

        with FakeModelServer(responder) as server:
            settings = base_settings(LIVE_BASE_URL=server.url, LIVE_TIMEOUT_SECONDS=0.3)
            chooser = Chooser(SHEET, settings)
            handler = Handler()
            session = make_session(chooser, handler, LIVE_TIMEOUT_SECONDS=0.3)
            session.start()
            try:
                started = time.monotonic()
                session._handle_sentence("Will you take the deal or not?", 0.0, 1.0)
                self.assertTrue(session.wait_idle(5))
                elapsed = time.monotonic() - started
            finally:
                session.stop()
        self.assertLess(elapsed, 1.4)
        line_event = [e for e in handler.events if e[0] == "lines"][0]
        self.assertEqual(line_event[2], "last_resort")
        self.assertEqual(line_event[1], 1)

    def test_twenty_word_line_dropped(self):
        long_line = " ".join(["word"] * 20)
        written = {
            "lines": {"SMART": long_line, "FUNNY": "short funny line",
                      "BOSS": "short boss line", "PEERS": "short peers line"},
            "best": "SMART",
        }

        def responder(payload):
            kind = request_kind(payload)
            if kind == "choose":
                return reply({"means": "A surprise", "choice": "none", "best": "SMART"})
            if kind == "write":
                return reply(written)
            return reply({})

        with FakeModelServer(responder) as server:
            settings = base_settings(LIVE_BASE_URL=server.url)
            chooser = Chooser(SHEET, settings)
            handler = Handler()
            session = make_session(chooser, handler, LIVE_BASE_URL=server.url)
            session.start()
            try:
                session._handle_sentence("The customer just called. They want to cancel the demo.", 0.0, 1.0)
                self.assertTrue(session.wait_idle(5))
            finally:
                session.stop()
        line_event = [e for e in handler.events if e[0] == "lines"][0]
        self.assertEqual(line_event[2], "new")
        self.assertNotIn("SMART", line_event[3])
        self.assertEqual(set(line_event[3]), {"FUNNY", "BOSS", "PEERS"})
        self.assertEqual(line_event[4], "FUNNY")
        self.assertEqual(session.records[1]["best"], "FUNNY")

    def test_repeated_moment_next_tone(self):
        moment = SHEET["moments"][0]

        def responder(payload):
            if request_kind(payload) == "choose":
                return reply({"means": "Same demand again", "choice": moment["id"],
                              "best": moment["best"]})
            return reply({})

        with FakeModelServer(responder) as server:
            settings = base_settings(LIVE_BASE_URL=server.url)
            chooser = Chooser(SHEET, settings)
            handler = Handler()
            session = make_session(chooser, handler, LIVE_BASE_URL=server.url)
            session.start()
            try:
                for text in ("Sentence one.", "Sentence two.", "Sentence three."):
                    session._handle_sentence(text, 0.0, 1.0)
                    self.assertTrue(session.wait_idle(5))
            finally:
                session.stop()
        bests = [e[4] for e in handler.events if e[0] == "lines"]
        self.assertEqual(bests[0], moment["best"])
        self.assertNotEqual(bests[1], bests[0])
        self.assertNotEqual(bests[2], bests[1])
        self.assertEqual(len(set(bests)), 3)

    def test_fast_sentences_cancel_once_never_twice(self):
        started = {name: threading.Event() for name in ("one", "two", "three")}

        def choose_fn(text, recent, so_far, offered, cancel_event):
            if text == "one":
                started["one"].set()
                while True:
                    if cancel_event is not None and cancel_event.is_set():
                        raise Cancelled()
                    time.sleep(0.005)
            if text == "two":
                started["two"].set()
                time.sleep(0.25)
                return {"kind": "quiet", "means": "two", "seconds": 0.25}
            started["three"].set()
            return {"kind": "quiet", "means": "three", "seconds": 0.0}

        chooser = FakeChooser(choose_fn=choose_fn)
        handler = Handler()
        session = make_session(chooser, handler)
        session.start()
        try:
            session._handle_sentence("one", 0.0, 1.0)
            self.assertTrue(started["one"].wait(2))
            session._handle_sentence("two", 0.0, 2.0)
            self.assertTrue(started["two"].wait(2))
            session._handle_sentence("three", 0.0, 3.0)
            self.assertTrue(session.wait_idle(5))
        finally:
            session.stop()
        self.assertEqual(session.abandoned_calls, 1)
        self.assertEqual([c[0] for c in chooser.choose_calls], ["one", "two", "three"])
        self.assertEqual(chooser.max_active, 1)
        quiet_ns = [e[1] for e in handler.events if e[0] == "quiet"]
        self.assertEqual(quiet_ns, [2, 3])
        self.assertNotIn("kind", session.records[1])
        self.assertTrue(session.records[1].get("cancelled"))

    def test_summary_waits_for_silence(self):
        summary_started = threading.Event()
        first = {"done": False}

        def choose_fn(text, recent, so_far, offered, cancel_event):
            return {"kind": "quiet", "means": text, "seconds": 0.0}

        def summarize_fn(so_far, sentences, cancel_event):
            if not first["done"]:
                first["done"] = True
                summary_started.set()
                while True:
                    if cancel_event is not None and cancel_event.is_set():
                        raise Cancelled()
                    time.sleep(0.005)
            return "the story so far"

        chooser = FakeChooser(choose_fn=choose_fn, summarize_fn=summarize_fn)
        handler = Handler()
        session = make_session(chooser, handler, SUMMARY_EVERY=2, CONTEXT_SENTENCES=1)
        session.start()
        try:
            session._handle_sentence("first sentence", 0.0, 1.0)
            self.assertTrue(session.wait_idle(5))
            session._handle_sentence("second sentence", 0.0, 2.0)
            self.assertTrue(summary_started.wait(2))
            session._handle_sentence("third sentence", 0.0, 3.0)
            deadline = time.monotonic() + 5
            while time.monotonic() < deadline:
                if len(chooser.summary_calls) >= 2 and session.so_far == "the story so far":
                    break
                time.sleep(0.01)
            self.assertTrue(session.wait_idle(5))
            self.assertGreaterEqual(len(chooser.summary_calls), 2)
            self.assertEqual(chooser.summary_calls[0][1], ["first sentence"])
            self.assertEqual(session.records[3]["kind"], "quiet")
            self.assertEqual(session.so_far, "the story so far")
        finally:
            session.stop()


class HelperTests(unittest.TestCase):
    def test_avoid_repeat_and_clean_written(self):
        moment = SHEET["moments"][0]
        keys = TONE_KEYS
        first = moment["lines"][moment["best"]]
        offered = [f"{moment['id']}: {first}"]
        nxt = avoid_repeat(moment, keys, offered, moment["best"])
        self.assertNotEqual(nxt, moment["best"])
        self.assertEqual(moment["lines"][nxt] not in [first], True)
        cleaned = clean_written({
            "lines": {"SMART": "x " * 20, "FUNNY": "fine", "BOSS": "", "PEERS": "also fine"},
            "best": "SMART",
        }, keys)
        self.assertEqual(set(cleaned["lines"]), {"FUNNY", "PEERS"})
        self.assertEqual(cleaned["best"], "FUNNY")


if __name__ == "__main__":
    unittest.main()
