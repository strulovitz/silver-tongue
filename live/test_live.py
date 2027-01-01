"""Live tests L1 to L7. Run from the repository root."""

import argparse
import difflib
import re
import time
from pathlib import Path

from engine.common import ROOT, load_json, load_settings

LOGS = ROOT / "logs" / "live"


def _ensure_logs():
    LOGS.mkdir(parents=True, exist_ok=True)


def _words(text):
    return re.findall(r"[a-z0-9']+", (text or "").lower().replace("’", "'"))


def _reference_utterances(path):
    utterances = []
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        if line.startswith("#") or not line.strip():
            continue
        match = re.match(r"\[[^\]]+\]\s+Speaker\s+([A-D]):\s*(.*)$", line)
        if match:
            utterances.append((match.group(1), match.group(2).strip()))
    return utterances


def test_l1(seconds=5.0, settings=None):
    from .devices import record_loudness
    return record_loudness(seconds, settings)


def test_l2(settings=None):
    from .stt import Stt

    if settings is None:
        settings = load_settings()
    _ensure_logs()
    utterances = _reference_utterances(ROOT / "testdata" / "ami-10min-reference.txt")
    reference_words = _words(" ".join(text for _speaker, text in utterances))
    stt = Stt(settings)
    stt.load()
    lines = []
    lines.append("L2 SPEECH-TO-TEXT COMPARISON")
    lines.append(f"reference words: {len(reference_words)}")
    results = {}
    for label, filename in (
        ("close microphone mix", "ami-10min-close.wav"),
        ("far microphone channel", "ami-10min-far.wav"),
    ):
        from .audio import FileSource

        audio = []
        for chunk in FileSource(ROOT / "testdata" / filename, realtime=False).chunks():
            audio.append(chunk)
        import numpy as np
        full = np.concatenate(audio)
        started = time.monotonic()
        text = stt.transcribe(full)
        elapsed = time.monotonic() - started
        hypothesis_words = _words(text)
        matcher = difflib.SequenceMatcher(None, reference_words, hypothesis_words, autojunk=False)
        matched = sum(block.size for block in matcher.get_matching_blocks())
        differing = len(reference_words) + len(hypothesis_words) - 2 * matched
        results[label] = {
            "transcript": text,
            "seconds": elapsed,
            "hypothesis_words": len(hypothesis_words),
            "differing_words": differing,
            "ratio": matcher.ratio(),
        }
        lines.append("")
        lines.append(f"{label.upper()}: {len(hypothesis_words)} words, {differing} differing, "
                     f"ratio {matcher.ratio():.3f}, {elapsed:.1f} seconds")
        lines.append(text)
    report = LOGS / "stt-compare.txt"
    report.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"wrote {report}")
    return results


def test_l3(settings=None):
    from .listener import Listener
    from .audio import FileSource

    if settings is None:
        settings = load_settings()
    _ensure_logs()
    lines = ["L3 LISTENER SENTENCE BOUNDARIES"]
    results = {}
    for label, filename in (
        ("close microphone mix", "ami-10min-close.wav"),
        ("far microphone channel", "ami-10min-far.wav"),
    ):
        listener = Listener(settings)
        pieces = []
        for chunk in FileSource(ROOT / "testdata" / filename, realtime=False).chunks():
            pieces.extend(listener.process(chunk))
        pieces.extend(listener.flush())
        durations = [piece["voiced_end"] - piece["start"] for piece in pieces]
        over = [piece for piece in pieces if piece["end"] - piece["start"] > 12.001]
        short = [piece for piece in pieces if piece["voiced_end"] - piece["start"] < 0.4]
        results[label] = {
            "sentences": len(pieces),
            "longest": max(durations) if durations else 0,
            "over_12s": len(over),
            "under_04s": len(short),
        }
        lines.append("")
        lines.append(f"{label.upper()}: {len(pieces)} sentences, longest {results[label]['longest']:.2f}s, "
                     f"over 12s: {len(over)}, under 0.4s: {len(short)}")
        for index, piece in enumerate(pieces, 1):
            lines.append(f"{index:03d} start={piece['start']:.2f} end={piece['end']:.2f} "
                         f"voiced_end={piece['voiced_end']:.2f} "
                         f"duration={piece['voiced_end'] - piece['start']:.2f}")
    report = LOGS / "listener-report.txt"
    report.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"wrote {report}")
    return results


def test_l4(settings=None):
    from .choose_check import Check

    _ensure_logs()
    check = Check()
    passed = check.run()
    print(f"L4 choice check: {'PASSED' if passed else 'FAILED'} (see logs/choose/)")
    return {"passed": passed}


def _run_session(audio_file, speed, debug, settings=None, event_id=None):
    from .session import Session
    from .audio import FileSource

    if settings is None:
        settings = load_settings()
    settings = dict(settings)
    settings["DEBUG_TRANSCRIPTS"] = "on" if debug else "off"
    session = Session(settings, event_id=event_id)
    source = FileSource(audio_file, realtime=True, speed=speed)
    records = session.run(source)
    return session, records


def test_l5(settings=None, audio_file=None):
    _ensure_logs()
    if audio_file is None:
        audio_file = ROOT / "testdata" / "sample-run.wav"
    session, records = _run_session(audio_file, 1.0, True, settings)
    lines = ["L5 LIVE CHAIN ON THE SAMPLE RUN"]
    lines.append("DEBUG_TRANSCRIPTS=on: test audio only")
    last_resort_count = 0
    missing = []
    for n in sorted(records):
        record = records[n]
        text = record.get("text") or ""
        base = record.get("stream_started", 0) + record.get("end_of_speech", 0)
        lines.append("")
        lines.append(f"sentence {n}: {text}")
        if record.get("cancelled"):
            lines.append("  no answer: the call was cancelled by a newer sentence")
            continue
        kind = record.get("kind")
        if kind in ("prepared", "new", "quiet", "last_resort"):
            means = record.get("means")
            if means is not None:
                lines.append(f"  understood: {means}")
            at = record.get("at")
            when = f"{at - base:.2f}s after the speech ended" if at is not None else "time unknown"
            if kind == "quiet":
                lines.append(f"  kind: quiet ({when})")
            else:
                moment = record.get("moment")
                label = f"{kind} ({moment})" if moment else kind
                lines.append(f"  kind: {label} ({when}), best {record.get('best')}")
                block = record.get("lines") or {}
                lines.append("  lines: " + " | ".join(f"{key}={value}" for key, value in block.items()))
                if record.get("pending_at") is not None:
                    lines.append(f"  pending shown at {record['pending_at'] - base:.2f}s")
                if kind == "last_resort":
                    last_resort_count += 1
            continue
        if kind in ("failed", "limit") or record.get("pending_at") is not None:
            missing.append(n)
            lines.append(f"  kind: {kind or 'none'} (NO RESULT)")
        else:
            lines.append("  no answer: a newer sentence overtook it before it was chosen")
    usage = getattr(session.chooser, "usage", {}) or {}
    passed = not missing and last_resort_count <= 2
    lines.append("")
    lines.append(f"sentences heard: {len(records)}; cancelled: {session.abandoned_calls}; "
                 f"last_resort: {last_resort_count}; calls: {usage.get('calls', 0)}")
    lines.append(f"result: {'PASS' if passed else 'FAIL'}")
    report = LOGS / "session-report.txt"
    report.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"wrote {report} sentences={len(records)} abandoned={session.abandoned_calls} "
          f"last_resort={last_resort_count} missing={len(missing)} calls={usage.get('calls', 0)}")
    return {"records": records, "abandoned": session.abandoned_calls, "passed": passed}


def test_l6(settings=None, audio_file=None):
    _ensure_logs()
    if audio_file is None:
        audio_file = ROOT / "testdata" / "sample-run.wav"
    session, records = _run_session(audio_file, 3.0, True, settings)
    lines = ["L6 NEWEST FIRST AT TRIPLE SPEED"]
    usage = getattr(session.chooser, "usage", {}) or {}
    lines.append(f"sentences heard: {len(records)}")
    lines.append(f"cancelled calls: {session.abandoned_calls}")
    cancelled_ns = [n for n in sorted(records) if records[n].get("cancelled")]
    lines.append("cancelled sentences: " + (", ".join(str(n) for n in cancelled_ns) or "none"))
    produced = [n for n in cancelled_ns
                if records[n].get("kind") in ("prepared", "new", "quiet", "last_resort")]
    lines.append(f"cancelled sentences that produced a result: {len(produced)}")
    seq = getattr(session, "processed", [])
    consecutive = 0
    for first, second in zip(seq, seq[1:]):
        if first.get("cancelled") and second.get("cancelled"):
            consecutive += 1
    lines.append(f"two cancelled calls in a row: {consecutive}")
    max_active = getattr(session, "max_active_calls", 0)
    lines.append(f"largest number of calls at the same time: {max_active}")
    results = [item["n"] for item in seq
               if item.get("kind") in ("prepared", "new", "quiet", "last_resort")]
    stale = sum(1 for first, second in zip(results, results[1:]) if second <= first)
    lines.append(f"results sent in an older order after a newer one (stale): {stale}")
    lines.append(f"calls used: {usage.get('calls', 0)}")
    passed = (len(produced) == 0 and consecutive == 0 and max_active <= 1 and stale == 0)
    lines.append(f"result: {'PASS' if passed else 'FAIL'}")
    report = LOGS / "latest-wins-report.txt"
    report.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"wrote {report} sentences={len(records)} abandoned={session.abandoned_calls} "
          f"produced={len(produced)} consecutive={consecutive} max_active={max_active} stale={stale}")
    return {"records": records, "abandoned": session.abandoned_calls, "stale": stale, "passed": passed}


def _search_text(probe):
    found = set()
    if not probe:
        return found
    for path in ROOT.rglob("*"):
        if not path.is_file():
            continue
        if ".git" in path.parts:
            continue
        if path.suffix.lower() in {".wav", ".mp3", ".png", ".mp4"}:
            continue
        try:
            content = path.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        if probe in content:
            found.add(str(path.relative_to(ROOT)))
    return found


def test_l7(settings=None, audio_file=None):
    _ensure_logs()
    if audio_file is None:
        audio_file = ROOT / "testdata" / "sample-run.wav"
    probe = None
    source_path = ROOT / "testdata" / "extra-run.json"
    if source_path.exists():
        source = load_json(source_path)
        run = source.get("run", source) if isinstance(source, dict) else {}
        for turn in run.get("turns", []):
            if len(turn.get("says", "").split()) >= 8:
                probe = turn["says"].strip()
                break
    baseline = _search_text(probe)
    session, records = _run_session(audio_file, 1.0, False, settings)
    after = _search_text(probe)
    new_files = sorted(after - baseline)
    lines = ["L7 PRIVACY SEARCH"]
    lines.append("DEBUG_TRANSCRIPTS=off")
    words = len(probe.split()) if probe else 0
    lines.append(f"probe: one sentence of {words} words from testdata/extra-run.json (not printed here)")
    lines.append(f"files that already contain it before the session: {len(baseline)}")
    for item in sorted(baseline):
        lines.append(f"  source: {item}")
    lines.append(f"new files containing it after the session: {len(new_files)}")
    for item in new_files:
        lines.append(f"  found: {item}")
    passed = bool(probe) and len(new_files) == 0
    lines.append(f"result: {'PASS' if passed else 'FAIL'}")
    report = LOGS / "privacy-report.txt"
    report.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"wrote {report} new={len(new_files)} probe_words={words}")
    return {"found": new_files, "baseline": sorted(baseline), "passed": passed}


class _LoopSource:
    """Loop one WAV file for a fixed time, at real speed, until asked to stop."""

    def __init__(self, path, seconds, state, speed=1.0):
        self.path = path
        self.seconds = float(seconds)
        self.state = state
        self.speed = float(speed)

    def chunks(self):
        from .audio import FileSource

        end = time.monotonic() + self.seconds
        while time.monotonic() < end and not self.state.get("stop"):
            source = FileSource(self.path, realtime=True, speed=self.speed)
            for chunk in source.chunks():
                if time.monotonic() >= end or self.state.get("stop"):
                    source.close()
                    return
                yield chunk
            source.close()

    def close(self):
        pass


def test_l8(settings=None, audio_file=None, minutes=30.0, wait_unplug=3600.0,
            require_battery=True):
    import statistics
    import threading

    import psutil

    from .health import read_health
    from .session import Session

    _ensure_logs()
    if settings is None:
        settings = load_settings()
    settings = dict(settings)
    settings["DEBUG_TRANSCRIPTS"] = "off"
    if audio_file is None:
        audio_file = ROOT / "testdata" / "sample-run.wav"
    state = {"stop": False, "reason": None}
    if require_battery:
        print("L8 waiting for the charger to be unplugged...", flush=True)
        waited = time.monotonic()
        while True:
            battery = psutil.sensors_battery()
            if battery is not None and not battery.power_plugged:
                break
            if time.monotonic() - waited > float(wait_unplug):
                print("L8 ABORTED: still on mains after waiting.", flush=True)
                return {"aborted": "still on mains"}
            time.sleep(2.0)
    started_health = read_health(settings)
    samples = []
    stop_monitor = threading.Event()

    def monitor():
        while not stop_monitor.is_set():
            health = read_health(settings)
            sample = {
                "time": time.monotonic(),
                "percent": health["battery"]["percent"],
                "on_mains": health["battery"]["on_mains"],
                "gpu_temp": health.get("gpu_temp"),
                "cpu_temp": health.get("cpu_temp"),
            }
            samples.append(sample)
            if sample["percent"] is not None and sample["percent"] <= 8:
                state["stop"] = True
                state["reason"] = "battery at 8 percent or less"
            if require_battery and sample["on_mains"]:
                state["stop"] = True
                state["reason"] = "charger plugged in during the test"
            stop_monitor.wait(10.0)

    monitor_thread = threading.Thread(target=monitor, daemon=True)
    monitor_thread.start()
    session = Session(settings)
    source = _LoopSource(audio_file, float(minutes) * 60.0, state)
    run_started = time.monotonic()
    try:
        records = session.run(source)
    finally:
        run_ended = time.monotonic()
        stop_monitor.set()
        monitor_thread.join(timeout=5)
    ended_health = read_health(settings)
    duration = max(run_ended - run_started, 0.001)
    start_pct = started_health["battery"]["percent"]
    end_pct = ended_health["battery"]["percent"]
    lost = None
    if start_pct is not None and end_pct is not None:
        lost = start_pct - end_pct
    gpu_values = [x["gpu_temp"] for x in samples if x["gpu_temp"] is not None]
    cpu_values = [x["cpu_temp"] for x in samples if x["cpu_temp"] is not None]
    if ended_health.get("gpu_temp") is not None:
        gpu_values.append(ended_health["gpu_temp"])
    if ended_health.get("cpu_temp") is not None:
        cpu_values.append(ended_health["cpu_temp"])
    highest_gpu = max(gpu_values) if gpu_values else None
    highest_cpu = max(cpu_values) if cpu_values else None
    latencies = []
    call_seconds = []
    kinds = {}
    result_kinds = ("prepared", "new", "quiet", "last_resort")
    for n in sorted(records):
        record = records[n]
        kind = record.get("kind")
        if kind in result_kinds:
            kinds[kind] = kinds.get(kind, 0) + 1
            if record.get("at") is not None:
                base = record.get("stream_started", 0) + record.get("end_of_speech", 0)
                latencies.append(record["at"] - base)
            if record.get("seconds") is not None:
                call_seconds.append(record["seconds"])
    usage = getattr(session.chooser, "usage", {}) or {}
    minutes_used = duration / 60.0
    rate = lost / minutes_used if (lost is not None and minutes_used > 0) else None
    full_minutes = None
    to_warning_minutes = None
    if rate and rate > 0:
        full_minutes = 100.0 / rate
        to_warning_minutes = 80.0 / rate
    lat_median = statistics.median(latencies) if latencies else None
    lat_max = max(latencies) if latencies else None
    call_median = statistics.median(call_seconds) if call_seconds else None
    call_max = max(call_seconds) if call_seconds else None
    lines = ["L8 BAG RUN ON BATTERY"]
    lines.append(f"duration: {minutes_used:.1f} minutes ({duration:.0f} seconds)")
    lines.append(f"audio: {Path(audio_file).name} looped at real speed; DEBUG_TRANSCRIPTS=off")
    lines.append(f"battery at start: {start_pct}%; at end: {end_pct}%")
    if lost is not None and rate is not None:
        lines.append(f"battery lost: {lost:.1f} points in {minutes_used:.1f} minutes "
                     f"({rate:.2f} points per minute)")
    else:
        lines.append("battery lost: could not be read")
    if full_minutes is not None:
        lines.append(f"one charge, this load, 100% to 0%: about {full_minutes:.0f} minutes")
        lines.append(f"one charge, this load, 100% to the 20% warning: about {to_warning_minutes:.0f} minutes")
    else:
        lines.append("one charge: not measured (no battery change seen)")
    lines.append(f"highest GPU temperature: {highest_gpu} C; highest CPU temperature: {highest_cpu} C")
    lines.append(f"sentences heard: {len(records)}; results: "
                 + ", ".join(f"{key} {value}" for key, value in sorted(kinds.items())))
    if latencies:
        lines.append(f"seconds from end of speech to result: median {lat_median:.2f}, longest {lat_max:.2f} "
                     f"({len(latencies)} sentences)")
    else:
        lines.append("seconds from end of speech to result: no results")
    if call_seconds:
        lines.append(f"model call seconds: median {call_median:.2f}, longest {call_max:.2f}")
    lines.append(f"cancelled sentences: {session.abandoned_calls}; calls: {usage.get('calls', 0)} "
                 f"(prompt tokens {usage.get('prompt_tokens', 0)}, completion {usage.get('completion_tokens', 0)})")
    if state.get("reason"):
        lines.append(f"stopped early: {state['reason']}")
    if require_battery and not state.get("reason") == "charger plugged in during the test":
        replugged = any(x["on_mains"] for x in samples)
        if replugged:
            lines.append("note: the charger was seen plugged in during the test")
    warnings = []
    if full_minutes is not None and full_minutes < 60:
        warnings.append("a full charge at this load is under 60 minutes (Part 6, 6.4)")
    if lat_max is not None and lat_max > 4.0:
        warnings.append("the longest choice took more than about 4 seconds (Part 6, 6.4)")
    if warnings:
        for warning in warnings:
            lines.append(f"WARNING: {warning}")
    else:
        lines.append("no warning by the Bible limits (60 minutes on one charge; 4 seconds per choice)")
    report = LOGS / "bag-report.txt"
    report.write_text("\n".join(lines) + "\n", encoding="utf-8")
    for line in lines:
        print(line)
    print(f"wrote {report}")
    return {
        "minutes": minutes_used, "start_percent": start_pct, "end_percent": end_pct,
        "lost": lost, "full_minutes": full_minutes, "gpu_max": highest_gpu,
        "cpu_max": highest_cpu, "latency_median": lat_median, "latency_max": lat_max,
        "sentences": len(records), "kinds": kinds, "calls": usage.get("calls", 0),
        "stopped": state.get("reason"),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("test", choices=["l1", "l2", "l3", "l4", "l5", "l6", "l7", "l8"])
    parser.add_argument("--file", default=None)
    parser.add_argument("--minutes", type=float, default=30.0)
    args = parser.parse_args()
    if args.test == "l1":
        test_l1()
    elif args.test == "l2":
        test_l2()
    elif args.test == "l3":
        test_l3()
    elif args.test == "l4":
        test_l4()
    elif args.test == "l5":
        test_l5(audio_file=args.file)
    elif args.test == "l6":
        test_l6(audio_file=args.file)
    elif args.test == "l7":
        test_l7(audio_file=args.file)
    elif args.test == "l8":
        test_l8(audio_file=args.file, minutes=args.minutes)


if __name__ == "__main__":
    main()
