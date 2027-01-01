"""Voice detection and cutting speech into sentences."""

import numpy as np
from pysilero_vad import SileroVoiceActivityDetector

from .audio import SR

MIN_SPEECH_SECONDS = 0.4
VAD_THRESHOLD = 0.5


class Listener:
    """Cut a 16 kHz mono stream into sentences with Silero voice detection.

    Speech starts when voice is detected. A sentence ends after SILENCE_MS of
    no voice, or at MAX_UTTERANCE_SECONDS. Pieces shorter than 0.4 seconds are
    dropped.
    """

    def __init__(self, settings=None, threshold=VAD_THRESHOLD):
        if settings is None:
            from engine.common import load_settings
            settings = load_settings()
        self.silence_samples = int(float(settings.get("SILENCE_MS", 600)) / 1000.0 * SR)
        self.max_samples = int(float(settings.get("MAX_UTTERANCE_SECONDS", 12)) * SR)
        self.min_samples = int(MIN_SPEECH_SECONDS * SR)
        self.threshold = threshold
        self.frame_samples = SileroVoiceActivityDetector.chunk_samples()
        self.vad = SileroVoiceActivityDetector()
        self.vad.reset()
        self.carry = np.zeros(0, dtype=np.float32)
        self.sample_cursor = 0
        self.in_speech = False
        self.speech_start = 0
        self.last_voice = 0
        self.buffer = []

    def _finish(self, end_sample, voiced_end):
        audio = np.concatenate(self.buffer) if self.buffer else np.zeros(0, dtype=np.float32)
        start_sample = self.speech_start
        self.buffer = []
        self.in_speech = False
        if voiced_end - start_sample < self.min_samples:
            return None
        return {
            "audio": audio.astype(np.float32),
            "start": start_sample / SR,
            "end": end_sample / SR,
            "voiced_end": voiced_end / SR,
        }

    def process(self, chunk):
        finished = []
        chunk = np.asarray(chunk, dtype=np.float32)
        data = np.concatenate([self.carry, chunk])
        index = 0
        size = self.frame_samples
        while index + size <= len(data):
            frame = data[index:index + size]
            index += size
            frame_start = self.sample_cursor
            frame_end = frame_start + size
            self.sample_cursor = frame_end
            probability = self.vad.process_samples(frame.tolist())
            voice = probability >= self.threshold
            if self.in_speech:
                self.buffer.append(frame)
                if voice:
                    self.last_voice = frame_end
                if (frame_end - self.last_voice >= self.silence_samples
                        or frame_end - self.speech_start >= self.max_samples):
                    piece = self._finish(frame_end, self.last_voice)
                    if piece:
                        finished.append(piece)
            elif voice:
                self.in_speech = True
                self.speech_start = frame_start
                self.last_voice = frame_end
                self.buffer = [frame]
        self.carry = data[index:]
        return finished

    def flush(self):
        if not self.in_speech:
            return []
        piece = self._finish(self.sample_cursor, self.last_voice)
        return [piece] if piece else []
