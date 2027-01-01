"""Turn testdata/extra-run.json into testdata/sample-run.wav with Piper voices.

Each speaker of the run gets one distinct synthetic native-English voice.
No real person's voice is used or cloned.
"""

import argparse
import subprocess
import sys
import tempfile
import wave
from pathlib import Path

import numpy as np
import soxr

from engine.common import ROOT

SR = 16000
VOICE_DIR = ROOT / "local" / "models" / "piper"
DEFAULT_VOICES = {
    "Alex": "en_US-ryan-high",
    "Dana": "en_US-lessac-high",
    "Marcus": "en_US-norman-medium",
    "Priya": "en_US-amy-medium",
    "Tom": "en_US-joe-medium",
}
PAUSE_SECONDS = 0.6


def _read_wav(path):
    with wave.open(str(path), "rb") as handle:
        rate = handle.getframerate()
        channels = handle.getnchannels()
        width = handle.getsampwidth()
        raw = handle.readframes(handle.getnframes())
    if width != 2:
        raise ValueError("Piper output must be 16-bit PCM")
    audio = np.frombuffer(raw, dtype="<i2").astype(np.float32) / 32768.0
    if channels > 1:
        audio = audio.reshape(-1, channels).mean(axis=1)
    if rate != SR:
        audio = soxr.resample(audio, rate, SR).astype(np.float32)
    return audio


def _write_wav(path, audio):
    samples = np.clip(audio, -1.0, 1.0)
    pcm = (samples * 32767.0).astype("<i2")
    with wave.open(str(path), "wb") as handle:
        handle.setnchannels(1)
        handle.setsampwidth(2)
        handle.setframerate(SR)
        handle.writeframes(pcm.tobytes())


def make_sample_run(run_path=None, output=None, voices=None):
    run_path = Path(run_path) if run_path else ROOT / "testdata" / "extra-run.json"
    output = Path(output) if output else ROOT / "testdata" / "sample-run.wav"
    import json

    run = json.loads(run_path.read_text(encoding="utf-8"))
    names = sorted({turn["name"] for turn in run["turns"]})
    mapping = dict(DEFAULT_VOICES)
    if voices:
        mapping.update(voices)
    missing = [name for name in names if name not in mapping]
    if missing:
        raise KeyError(f"No voice chosen for speakers: {missing}")

    pieces = []
    with tempfile.TemporaryDirectory() as tmp:
        for index, turn in enumerate(run["turns"], 1):
            voice = mapping[turn["name"]]
            text_file = Path(tmp) / f"{index}.txt"
            wav_file = Path(tmp) / f"{index}.wav"
            text_file.write_text(turn["says"], encoding="utf-8")
            command = [
                sys.executable, "-m", "piper_tts",
                "-m", str(VOICE_DIR / f"{voice}.onnx"),
                "-c", str(VOICE_DIR / f"{voice}.onnx.json"),
                "-i", str(text_file),
                "-f", str(wav_file),
            ]
            subprocess.run(command, check=True, capture_output=True)
            pieces.append(_read_wav(wav_file))
            pieces.append(np.zeros(int(PAUSE_SECONDS * SR), dtype=np.float32))

    audio = np.concatenate(pieces)
    _write_wav(output, audio)
    return {
        "turns": len(run["turns"]),
        "speakers": names,
        "seconds": round(len(audio) / SR, 2),
        "output": str(output),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--run", default=None)
    parser.add_argument("--output", default=None)
    args = parser.parse_args()
    result = make_sample_run(args.run, args.output)
    print(
        f"wrote {result['output']}: {result['turns']} turns, "
        f"{result['seconds']} seconds, voices={result['speakers']}"
    )


if __name__ == "__main__":
    main()
