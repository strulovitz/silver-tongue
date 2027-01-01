"""List microphones, and optionally record from the chosen one into memory."""

import argparse
import math

import numpy as np


def list_devices():
    import sounddevice as sd

    print("INPUT DEVICES")
    for index, device in enumerate(sd.query_devices()):
        if device["max_input_channels"] <= 0:
            continue
        print(
            f"{index}: {device['name']} | inputs={device['max_input_channels']} | "
            f"rate={int(device['default_samplerate'])} | hostapi={device['hostapi']}"
        )


def record_loudness(seconds, settings=None):
    import sounddevice as sd

    from .audio import SR, UsbSource, pick_input_device

    if settings is None:
        from engine.common import load_settings
        settings = load_settings()
    device = pick_input_device(settings)
    name = sd.query_devices(device)["name"]
    frames = []
    source = UsbSource(settings)
    remaining = int(seconds * SR)
    stream = sd.InputStream(
        device=device, channels=1, samplerate=SR, dtype="float32",
        blocksize=int(SR * 0.1),
    )
    stream.start()
    try:
        while remaining > 0:
            block, _overflow = stream.read(min(int(SR * 0.1), remaining))
            frames.append(block[:, 0].copy())
            remaining -= len(block)
    finally:
        stream.stop()
        stream.close()
    audio = np.concatenate(frames) if frames else np.zeros(1, dtype=np.float32)
    rms = float(np.sqrt(np.mean(audio ** 2)))
    dbfs = 20.0 * math.log10(rms) if rms > 0 else float("-inf")
    print(f"device: {device} {name}")
    print(f"seconds: {seconds}")
    print(f"rms: {rms:.6f}")
    print(f"loudness_dbfs: {dbfs:.1f}")
    return {"device": device, "name": name, "rms": rms, "dbfs": dbfs}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--record", type=float, default=0)
    args = parser.parse_args()
    list_devices()
    if args.record > 0:
        record_loudness(args.record)


if __name__ == "__main__":
    main()
