"""The state of one Live session, in memory only.

Bible Part 3, sections 3.6 to 3.8. One local model call at a time, newest
sentence first. A call is cancelled when a newer sentence arrives, but never
twice in a row: after one cancelled call the next one finishes and is sent.
The story so far runs only when no sentence is waiting.

Handler methods: heard(n, text), pending(n), quiet(n), lines(n, kind, lines, best).
"""

import queue
import threading
import time
from collections import deque

import numpy as np

from engine.common import ROOT, load_json, load_settings, log

from .chooser import Cancelled, Chooser
from .listener import Listener
from .stt import Stt


class NullHandler:
    def heard(self, n, text):
        pass

    def pending(self, n):
        pass

    def quiet(self, n):
        pass

    def lines(self, n, kind, lines, best):
        pass


def active_event_id(settings=None):
    if settings is None:
        settings = load_settings()
    configured = (settings.get("ACTIVE_EVENT") or "").strip()
    if configured:
        return configured
    path = ROOT / "config" / "active_event.txt"
    if path.exists():
        value = path.read_text(encoding="utf-8").strip()
        if value:
            return value
    return "sample-meeting"


class Session:
    """One real conversation, from start to end. Transcript lives in memory."""

    def __init__(self, settings=None, event_id=None, handler=None,
                 chooser=None, stt=None, listener=None):
        if settings is None:
            settings = load_settings()
        self.settings = settings
        self.event_id = event_id or active_event_id(settings)
        self.cheatsheet = load_json(ROOT / "events" / self.event_id / "cheatsheet.json")
        self.handler = handler or NullHandler()
        self.debug_transcripts = (
            str(settings.get("DEBUG_TRANSCRIPTS", "off")).strip().lower() == "on"
        )
        self.chooser = chooser or Chooser(self.cheatsheet, settings)
        self.stt = stt or Stt(settings)
        self.listener = listener or Listener(settings)
        self.context_sentences = int(settings.get("CONTEXT_SENTENCES", 12))
        self.summary_every = int(settings.get("SUMMARY_EVERY", 20))
        self.call_limit = int(settings.get("MAX_TOTAL_CALLS", 1500))
        self.state = "IDLE"
        self.sentence_count = 0
        self.latest_n = 0
        self.abandoned_calls = 0
        self.all_texts = []
        self.so_far = ""
        self.summary_cursor = 0
        self.offered = deque(maxlen=4)
        self.records = {}
        self._lock = threading.RLock()
        self._cond = threading.Condition(self._lock)
        self._pending = None
        self._stop = False
        self._worker = None
        self._previous_cancelled = False
        self._active_event = None
        self._active_protected = False
        self._processing = False
        self._summary_target = None
        self._summary_event = None
        self._summarizing = False
        self.processed = []
        self.active_calls = 0
        self.max_active_calls = 0

    def start(self):
        with self._lock:
            if self.state == "SESSION":
                return
            self.state = "SESSION"
            self.sentence_count = 0
            self.latest_n = 0
            self.abandoned_calls = 0
            self.all_texts = []
            self.so_far = ""
            self.summary_cursor = 0
            self.offered.clear()
            self.records = {}
            self._pending = None
            self._stop = False
            self._previous_cancelled = False
            self._active_event = None
            self._active_protected = False
            self._processing = False
            self._summary_target = None
            self._summary_event = None
            self._summarizing = False
            self.processed = []
            self.active_calls = 0
            self.max_active_calls = 0
        if self.debug_transcripts:
            log("DEBUG_TRANSCRIPTS=on: text is written for test audio only")
        self.stt.load()
        self.chooser.warm_up()
        self._worker = threading.Thread(target=self._work, daemon=True)
        self._worker.start()

    def _at_limit(self):
        usage = getattr(self.chooser, "usage", {}) or {}
        return self.call_limit > 0 and int(usage.get("calls", 0)) >= self.call_limit

    def _reserve_result(self):
        getter = getattr(self.chooser, "last_resort", None)
        if getter is not None:
            try:
                result = getter()
                if isinstance(result, dict) and result.get("kind") == "last_resort":
                    return result
            except Exception:
                pass
        return {"kind": "failed"}

    def _emit_lines(self, n, kind, lines, best, moment=None, means=None, seconds=None):
        at = time.monotonic()
        self.handler.lines(n, kind, lines, best)
        with self._lock:
            record = self.records.setdefault(n, {})
            record["kind"] = kind
            record["lines"] = dict(lines or {})
            record["best"] = best
            record["at"] = at
            if means is not None:
                record["means"] = means
            if seconds is not None:
                record["seconds"] = seconds
            if moment:
                record["moment"] = moment
            if kind in ("prepared", "new"):
                line = (lines or {}).get(best, "")
                prefix = moment if (kind == "prepared" and moment) else "new"
                self.offered.append(f"{prefix}: {line}")

    def _emit_quiet(self, n, result):
        at = time.monotonic()
        self.handler.quiet(n)
        with self._lock:
            record = self.records.setdefault(n, {})
            record["kind"] = "quiet"
            record["at"] = at
            record["means"] = result.get("means")
            if result.get("seconds") is not None:
                record["seconds"] = result.get("seconds")

    def _process(self, info, cancel_event):
        n = info["n"]
        text = info["text"]
        recent = info["recent"]
        so_far = info["so_far"]
        if self._at_limit():
            log(f"sentence {n}: call limit reached; no answer")
            with self._lock:
                self.records.setdefault(n, {})["kind"] = "limit"
            return False
        try:
            with self._lock:
                offered = list(self.offered)
            result = self.chooser.choose(
                text, recent, so_far=so_far, offered=offered,
                cancel_event=cancel_event,
            )
            kind = result.get("kind")
            if kind == "quiet":
                self._emit_quiet(n, result)
                return False
            if kind == "prepared":
                self._emit_lines(
                    n, "prepared", result["lines"], result["best"],
                    moment=result.get("moment"), means=result.get("means"),
                    seconds=result.get("seconds"),
                )
                return False
            if kind == "write":
                if cancel_event.is_set():
                    raise Cancelled()
                self.handler.pending(n)
                with self._lock:
                    record = self.records.setdefault(n, {})
                    record["pending_at"] = time.monotonic()
                    record["means"] = result.get("means")
                written = self.chooser.write(
                    text, recent, so_far=so_far, cancel_event=cancel_event,
                )
                wkind = written.get("kind")
                if wkind == "new":
                    self._emit_lines(
                        n, "new", written["lines"], written["best"],
                        means=result.get("means"), seconds=written.get("seconds"),
                    )
                elif wkind == "last_resort":
                    self._emit_lines(
                        n, "last_resort", written["lines"], written["best"],
                        means=result.get("means"), seconds=written.get("seconds"),
                    )
                else:
                    log(f"sentence {n}: writing failed and no last_resort")
                    with self._lock:
                        self.records.setdefault(n, {})["kind"] = "failed"
                return False
            reserve = self._reserve_result()
            if reserve.get("kind") == "last_resort":
                self._emit_lines(
                    n, "last_resort", reserve["lines"], reserve["best"],
                    means=result.get("means"),
                )
            else:
                log(f"sentence {n}: choose failed and no last_resort")
                with self._lock:
                    self.records.setdefault(n, {})["kind"] = "failed"
            return False
        except Cancelled:
            with self._lock:
                if self._stop:
                    log(f"sentence {n}: cancelled at the end of the session")
                else:
                    self.abandoned_calls += 1
                    self.records.setdefault(n, {})["cancelled"] = True
                    log(f"sentence {n}: cancelled (newer sentence {self.latest_n})")
            return True
        except Exception as error:
            log(f"sentence {n}: error {type(error).__name__}: {str(error)[:120]}")
            with self._lock:
                self.records.setdefault(n, {})["kind"] = "failed"
            return False

    def _work(self):
        while True:
            with self._cond:
                while True:
                    if self._stop:
                        return
                    if self._pending is not None:
                        break
                    if (self._summary_target is not None
                            and self._summary_target > self.summary_cursor):
                        break
                    self._cond.wait()
                if self._pending is not None:
                    info = self._pending
                    self._pending = None
                    protected = self._previous_cancelled
                    event = threading.Event()
                    self._active_event = event
                    self._active_protected = protected
                    self._processing = True
                    self.active_calls += 1
                    if self.active_calls > self.max_active_calls:
                        self.max_active_calls = self.active_calls
                else:
                    info = None
                    target = self._summary_target
                    if self._at_limit():
                        self._summary_target = None
                        continue
                    sentences = self.all_texts[self.summary_cursor:target]
                    base_so_far = self.so_far
                    event = threading.Event()
                    self._summary_event = event
                    self._summarizing = True
                    self.active_calls += 1
                    if self.active_calls > self.max_active_calls:
                        self.max_active_calls = self.active_calls
            if info is not None:
                cancelled = self._process(info, event)
                with self._cond:
                    self.active_calls -= 1
                    self.processed.append({
                        "n": info["n"], "cancelled": bool(cancelled),
                        "kind": self.records.get(info["n"], {}).get("kind"),
                        "at": time.monotonic(),
                    })
                    self._active_event = None
                    self._active_protected = False
                    self._processing = False
                    self._previous_cancelled = bool(cancelled)
                    self._cond.notify_all()
                continue
            result = None
            was_cancelled = False
            try:
                result = self.chooser.summarize(
                    base_so_far, sentences, cancel_event=event,
                )
            except Cancelled:
                was_cancelled = True
            except Exception:
                result = None
            with self._cond:
                self.active_calls -= 1
                self._summary_event = None
                self._summarizing = False
                if result:
                    self.so_far = result
                    self.summary_cursor = target
                    if (self._summary_target is not None
                            and self._summary_target <= self.summary_cursor):
                        self._summary_target = None
                elif not was_cancelled:
                    self._summary_target = None
                self._cond.notify_all()

    def _handle_sentence(self, text, stream_started=None, voiced_end=0.0):
        if not text or not str(text).strip():
            return
        text = str(text).strip()
        with self._cond:
            if self.state != "SESSION":
                return
            self.sentence_count += 1
            n = self.sentence_count
            self.latest_n = n
            self.all_texts.append(text)
            if self.context_sentences > 0:
                recent = self.all_texts[:-1][-self.context_sentences:]
            else:
                recent = []
            arrived = time.monotonic()
            info = {
                "n": n, "text": text, "recent": list(recent),
                "so_far": self.so_far,
                "stream_started": stream_started if stream_started is not None else arrived,
                "voiced_end": voiced_end, "arrived_at": arrived,
            }
            self._pending = info
            record = self.records.setdefault(n, {})
            record["end_of_speech"] = voiced_end
            record["stream_started"] = info["stream_started"]
            record["arrived_at"] = arrived
            if self.debug_transcripts:
                record["text"] = text
            if self.summary_every > 0 and n % self.summary_every == 0:
                older_end = len(self.all_texts) - self.context_sentences
                if older_end > self.summary_cursor:
                    self._summary_target = older_end
            if self._active_event is not None and not self._active_protected:
                self._active_event.set()
            if self._summary_event is not None:
                self._summary_event.set()
            self.handler.heard(n, text)
            self._cond.notify_all()

    def wait_idle(self, timeout=60.0):
        deadline = time.monotonic() + timeout
        with self._cond:
            while self._pending is not None or self._processing or self._summarizing:
                remaining = deadline - time.monotonic()
                if remaining <= 0:
                    return False
                self._cond.wait(remaining)
            return True

    def stop(self):
        with self._cond:
            self.state = "IDLE"
            self._stop = True
            if self._active_event is not None:
                self._active_event.set()
            if self._summary_event is not None:
                self._summary_event.set()
            self._cond.notify_all()
            worker = self._worker
            self._worker = None
        if worker is not None and worker is not threading.current_thread():
            worker.join(timeout=30)
        with self._lock:
            self._pending = None
            self.all_texts = []
            self.so_far = ""
            self.offered.clear()
            self.summary_cursor = 0
            self._summary_target = None
            self._processing = False
            self._summarizing = False
            self._active_event = None
            self._summary_event = None
            try:
                self.listener.buffer = []
            except Exception:
                pass

    def run(self, source):
        """Run the chain over one audio source until it ends."""
        self.start()
        started = time.monotonic()
        segments = queue.Queue()

        def stt_worker():
            while True:
                item = segments.get()
                if item is None:
                    break
                batch = [item]
                if segments.qsize() >= 2:
                    while True:
                        try:
                            batch.append(segments.get_nowait())
                        except queue.Empty:
                            break
                audio = np.concatenate([entry["audio"] for entry in batch])
                voiced_end = max(entry["voiced_end"] for entry in batch)
                text = self.stt.transcribe(audio)
                if text:
                    self._handle_sentence(text, started, voiced_end)
                else:
                    log("speech piece dropped: empty transcription")

        worker = threading.Thread(target=stt_worker, daemon=True)
        worker.start()
        try:
            for chunk in source.chunks():
                for piece in self.listener.process(chunk):
                    segments.put(piece)
            for piece in self.listener.flush():
                segments.put(piece)
        finally:
            source.close()
            segments.put(None)
            worker.join(timeout=120)
            self.wait_idle(timeout=120)
            records = dict(self.records)
            usage = getattr(self.chooser, "usage", {}) or {}
            log(
                f"session totals: calls={usage.get('calls', 0)}, "
                f"prompt_tokens={usage.get('prompt_tokens', 0)}, "
                f"completion_tokens={usage.get('completion_tokens', 0)}"
            )
            self.stop()
        return records
