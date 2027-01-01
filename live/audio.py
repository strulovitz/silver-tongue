"""Sound sources for Live: USB microphone, the phone, and WAV files.

Every source yields 16 kHz mono float audio. Sound lives in memory only.
"""

import queue
import threading
import time
import wave
from pathlib import Path

import numpy as np
import soxr

SR = 16000
CHUNK_SECONDS = 0.1
CHUNK_SAMPLES = int(SR * CHUNK_SECONDS)


class AudioSource:
    def chunks(self):
        raise NotImplementedError

    def close(self):
        pass


class FileSource(AudioSource):
    """A WAV file fed at real speed, or as fast as possible."""

    def __init__(self, path, realtime=True, speed=1.0):
        self.path = Path(path)
        self.realtime = realtime
        self.speed = float(speed)

    def chunks(self):
        with wave.open(str(self.path), "rb") as handle:
            channels = handle.getnchannels()
            rate = handle.getframerate()
            width = handle.getsampwidth()
            frames = handle.getnframes()
            raw = handle.readframes(frames)
        if width != 2:
            raise ValueError("Only 16-bit WAV files are supported")
        audio = np.frombuffer(raw, dtype="<i2").astype(np.float32) / 32768.0
        if channels > 1:
            audio = audio.reshape(-1, channels).mean(axis=1)
        if rate != SR:
            audio = soxr.resample(audio, rate, SR).astype(np.float32)
        started = time.monotonic()
        emitted = 0
        for index in range(0, len(audio), CHUNK_SAMPLES):
            chunk = audio[index:index + CHUNK_SAMPLES]
            if len(chunk) < CHUNK_SAMPLES:
                chunk = np.pad(chunk, (0, CHUNK_SAMPLES - len(chunk)))
            if self.realtime:
                target = emitted / (SR * self.speed)
                delay = target - (time.monotonic() - started)
                if delay > 0:
                    time.sleep(delay)
            emitted += len(chunk)
            yield chunk


def pick_input_device(settings):
    import sounddevice as sd

    fragment = (settings.get("MIC_DEVICE") or "").strip().lower()
    devices = sd.query_devices()
    if fragment:
        for index, device in enumerate(devices):
            if device["max_input_channels"] > 0 and fragment in device["name"].lower():
                return index
        raise RuntimeError(f"No input device matches MIC_DEVICE={fragment}")
    default = sd.default.device
    if default is not None:
        try:
            default = int(default[0])
        except (TypeError, IndexError, KeyError):
            try:
                default = int(default)
            except (TypeError, ValueError):
                default = None
    if default is not None and default >= 0:
        return default
    for index, device in enumerate(devices):
        if device["max_input_channels"] > 0:
            return index
    raise RuntimeError("No microphone was found")


class UsbSource(AudioSource):
    """A microphone on the laptop, chosen by a name fragment in MIC_DEVICE."""

    def __init__(self, settings=None):
        if settings is None:
            from engine.common import load_settings
            settings = load_settings()
        self.device = pick_input_device(settings)
        self.queue = queue.Queue()
        self.stream = None
        self.resampler = None

    def _callback(self, indata, frames, time_info, status):
        self.queue.put(indata[:, 0].copy())

    def chunks(self):
        import sounddevice as sd

        info = sd.query_devices(self.device)
        rate = int(info["default_samplerate"])
        self.resampler = soxr.ResampleStream(rate, SR, 1, dtype="float32")
        self.stream = sd.InputStream(
            device=self.device, channels=1, samplerate=rate, dtype="float32",
            blocksize=max(1, int(rate * CHUNK_SECONDS)), callback=self._callback,
        )
        self.stream.start()
        buffer = np.zeros(0, dtype=np.float32)
        try:
            while True:
                block = self.queue.get()
                if block is None:
                    break
                resampled = self.resampler.resample_chunk(block).astype(np.float32)
                if len(resampled) == 0:
                    continue
                buffer = np.concatenate([buffer, resampled])
                while len(buffer) >= CHUNK_SAMPLES:
                    yield buffer[:CHUNK_SAMPLES]
                    buffer = buffer[CHUNK_SAMPLES:]
        finally:
            self.close()

    def close(self):
        if self.stream is not None:
            try:
                self.stream.stop()
                self.stream.close()
            except Exception:
                pass
            self.stream = None
        self.queue.put(None)


class PhoneSource(AudioSource):
    """Sound sent by the phone over the Wire as 100 ms binary frames."""

    def __init__(self):
        self.queue = queue.Queue()
        self.buffer = np.zeros(0, dtype=np.float32)
        self.closed = False

    def feed_pcm16(self, data):
        audio = np.frombuffer(data, dtype="<i2").astype(np.float32) / 32768.0
        self.buffer = np.concatenate([self.buffer, audio])
        while len(self.buffer) >= CHUNK_SAMPLES:
            self.queue.put(self.buffer[:CHUNK_SAMPLES])
            self.buffer = self.buffer[CHUNK_SAMPLES:]

    def chunks(self):
        while not self.closed:
            chunk = self.queue.get()
            if chunk is None:
                break
            yield chunk

    def close(self):
        self.closed = True
        self.queue.put(None)


def open_source(settings, file_path=None, realtime=True, speed=1.0):
    """Choose the sound source named by MIC_SOURCE, or a file for a test."""
    if file_path is not None:
        return FileSource(file_path, realtime=realtime, speed=speed)
    choice = (settings.get("MIC_SOURCE") or "auto").strip().lower()
    if choice == "phone":
        return PhoneSource()
    if choice == "file":
        return FileSource(settings.get("MIC_FILE", ""), realtime=realtime, speed=speed)
    return UsbSource(settings)
