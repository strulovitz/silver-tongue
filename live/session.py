"""The state of one Live session, in memory only."""

import queue
import threading
import time
from collections import deque
from pathlib import Path

import numpy as np

from engine.common import ROOT, load_json, load_settings, log

from .listener import Listener
from .matcher import Matcher
from .stt import Stt
from .writer import LiveWriter


class NullHandler:
    def heard(self, n, text):
        pass

    def pending(self, n):
        pass

    def lines(self, n, kind, lines, best):
        pass

    def status(self, payload):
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

    def __init__(self, settings=None, event_id=None, handler=None):
        if settings is None:
            settings = load_settings()
        self.settings = settings
        self.event_id = event_id or active_event_id(settings)
        self.cheatsheet = load_json(ROOT / "events" / self.event_id / "cheatsheet.json")
        self.handler = handler or NullHandler()
        self.debug_transcripts = (
            str(settings.get("DEBUG_TRANSCRIPTS", "off")).strip().lower() == "on"
        )
        self.matcher = Matcher(self.cheatsheet, settings)
        self.writer = LiveWriter(self.cheatsheet, settings)
        self.stt = Stt(settings)
        self.listener = Listener(settings)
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
        self.summarizing = False
        self._lock = threading.Lock()
        self.records = {}
        self._threads = []

    def start(self):
        self.state = "SESSION"
        self.sentence_count = 0
        self.latest_n = 0
        self.abandoned_calls = 0
        self.all_texts = []
        self.so_far = ""
        self.summary_cursor = 0
        self.records = {}
        if self.debug_transcripts:
            log("DEBUG_TRANSCRIPTS=on: text is written for test audio only")
        self.stt.load()

    def _emit_lines(self, n, kind, lines, best):
        self.handler.lines(n, kind, lines, best)
        with self._lock:
            record = self.records.setdefault(n, {})
            record[kind] = {"lines": lines, "best": best, "at": time.monotonic()}
            if kind == "refined":
                record["end_of_speech"] = record.get("end_of_speech")
                record["stream_started"] = record.get("stream_started")

    def _handle_sentence(self, text, stream_started, voiced_end):
        with self._lock:
            self.sentence_count += 1
            n = self.sentence_count
            self.latest_n = n
            self.all_texts.append(text)
            recent = self.all_texts[:-1][-self.context_sentences:]
            so_far = self.so_far
        self.handler.heard(n, text if self.debug_transcripts else None)

        found = self.matcher.find(text, previous=recent[-1] if recent else None)
        instant = found["instant"]
        if instant:
            self._emit_lines(n, "instant", instant["lines"], instant["best"])
        else:
            self.handler.pending(n)

        should_summarize = (
            self.summary_every > 0 and n % self.summary_every == 0
        )
        if should_summarize:
            self._maybe_summarize()

        def refine():
            try:
                if self.writer.usage["calls"] >= self.call_limit:
                    log(f"sentence {n}: call limit reached; instant lines stay")
                    return
                started = time.monotonic()
                result = self.writer.write(text, recent, so_far, found["nearest"])
                elapsed = time.monotonic() - started
                if result is None:
                    log(f"sentence {n}: refined failed after {elapsed:.2f}s")
                    return
                with self._lock:
                    if self.state != "SESSION":
                        return
                    if self.latest_n != n:
                        self.abandoned_calls += 1
                        log(f"sentence {n}: abandoned (newer sentence {self.latest_n})")
                        return
                self._emit_lines(n, "refined", result["lines"], result["best"])
                with self._lock:
                    self.records.setdefault(n, {})["refined_seconds"] = elapsed
            except Exception as error:
                log(f"sentence {n}: refine error {type(error).__name__}")

        thread = threading.Thread(target=refine, daemon=True)
        self._threads.append(thread)
        thread.start()
        with self._lock:
            record = self.records.setdefault(n, {})
            record["end_of_speech"] = voiced_end
            record["stream_started"] = stream_started
            record["text"] = text if self.debug_transcripts else None

    def _maybe_summarize(self):
        with self._lock:
            if self.summarizing:
                return
            if self.writer.usage["calls"] >= self.call_limit:
                return
            older_end = len(self.all_texts) - self.context_sentences
            if older_end <= self.summary_cursor:
                return
            sentences = self.all_texts[self.summary_cursor:older_end]
            if not sentences:
                return
            self.summarizing = True
            so_far = self.so_far
            target = older_end

        def summarize():
            try:
                result = self.writer.summarize(so_far, sentences)
                with self._lock:
                    if result and self.state == "SESSION":
                        self.so_far = result
                        self.summary_cursor = target
            finally:
                with self._lock:
                    self.summarizing = False

        thread = threading.Thread(target=summarize, daemon=True)
        self._threads.append(thread)
        thread.start()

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
            for thread in list(self._threads):
                thread.join(timeout=60)
        self.state = "IDLE"
        self.all_texts = []
        self.so_far = ""
        self.listener.buffer = []
        log(
            f"session totals: calls={self.writer.usage['calls']}, "
            f"prompt_tokens={self.writer.usage['prompt_tokens']}, "
            f"completion_tokens={self.writer.usage['completion_tokens']}"
        )
        return self.records
