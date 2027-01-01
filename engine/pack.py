"""Assemble the Cheat Sheet with Python only, never with a model."""

import argparse
from datetime import datetime, timezone
from pathlib import Path

from .common import ROOT, load_json, load_settings, save_json, usage_snapshot
from .validators import (
    validate_cheatsheet,
    validate_forecast,
    validate_last_resort,
    validate_moments,
)


def select_moments(moments, rounds, limit):
    """Keep at most limit moments: all gaps, then the last round, then earlier rounds."""
    if not limit or limit <= 0 or len(moments) <= int(limit):
        return list(moments), 0

    def round_of(moment):
        source = moment.get("source", "")
        if source == "gap":
            return None
        head = source.split("_", 1)[0]
        if head.startswith("r"):
            try:
                return int(head[1:])
            except ValueError:
                return 0
        return 0

    def key(item):
        index, moment = item
        round_number = round_of(moment)
        if round_number is None:
            return (0, 0, index)
        if round_number == rounds:
            return (1, 0, index)
        return (2, -round_number, index)

    ordered = [moment for _, moment in sorted(enumerate(moments), key=key)]
    selected = ordered[:int(limit)]
    return selected, len(moments) - len(selected)


def _moment_files(work, rounds):
    for run_path in sorted((work / "runs").glob(f"r{rounds}_v*.json")):
        moment_path = work / "moments" / f"{run_path.stem}.json"
        if moment_path.exists():
            yield run_path, moment_path


def pack_event(event_id, settings=None, event_dir=None):
    if settings is None:
        settings = load_settings()
    event_dir = Path(event_dir) if event_dir else ROOT / "events" / event_id
    work = event_dir / "work"
    event_input = load_json(event_dir / "input" / "event.json")
    sheets = load_json(work / "sheets.json")
    merge = load_json(work / "merge.json")
    forecast = load_json(work / "forecast.json")
    last_resort = load_json(work / "last_resort.json")["last_resort"]
    tone_sets = load_json(ROOT / "config" / "tones.json")
    tone_set_name = event_input.get("tone_set", "meeting")
    tones = tone_sets[tone_set_name]
    tone_keys = set(tones)
    rounds = int(settings.get("ROUNDS", 2))

    validate_forecast(forecast)
    validate_last_resort(tone_keys)({"last_resort": last_resort})
    moments = []
    seen = set()

    def add_moment(moment, source, cue, from_run):
        candidate = dict(moment)
        candidate["cue"] = cue
        if from_run:
            validator = validate_moments(tone_keys, run_turns=[candidate["turn"]])
        else:
            validator = validate_moments(tone_keys)
        try:
            validator({"moments": [candidate]})
        except ValueError:
            return
        signature = (cue, tuple(sorted(candidate["lines"].items())))
        if signature in seen:
            return
        seen.add(signature)
        output = {
            "source": source,
            "cue": cue,
            "also_heard_as": candidate["also_heard_as"],
            "situation": candidate["situation"],
            "lines": candidate["lines"],
            "best": candidate["best"],
        }
        moments.append(output)

    for run_path, moment_path in _moment_files(work, rounds):
        run = load_json(run_path)
        turns = {turn["n"]: turn for turn in run["turns"]}
        for moment in load_json(moment_path)["moments"]:
            turn = turns.get(moment.get("turn"))
            if turn:
                add_moment(moment, f"{run_path.stem}_t{turn['n']}", turn["says"], True)

    gaps_path = work / "moments" / "gaps.json"
    if gaps_path.exists():
        for moment in load_json(gaps_path)["moments"]:
            add_moment(moment, "gap", moment["cue"], False)

    live_limit = int(settings.get("LIVE_MAX_MOMENTS", 100))
    moments, left_out = select_moments(moments, rounds, live_limit)
    if left_out:
        print(f"LIVE_MAX_MOMENTS={live_limit}: kept {len(moments)} moments, left out "
              f"{left_out} moments (kept the gaps, then the last round, then earlier rounds)")

    for index, moment in enumerate(moments, 1):
        moment["id"] = f"m{index:04d}"
        moments[index - 1] = {
            "id": moment["id"],
            "source": moment["source"],
            "cue": moment["cue"],
            "also_heard_as": moment["also_heard_as"],
            "situation": moment["situation"],
            "lines": moment["lines"],
            "best": moment["best"],
        }

    expected = {person["id"]: person["expect"] for person in forecast["people"]}
    people = []
    for person in sheets["persons"]:
        people.append({
            "id": person["id"],
            "name": person["name"],
            "role": person["role"],
            "expect": expected[person["id"]],
        })
    public_forecast = {key: value for key, value in forecast.items() if key != "reasoning"}
    created_path = work / "created_at.json"
    if created_path.exists():
        created_at = load_json(created_path)["created_at"]
    else:
        created_at = datetime.now(timezone.utc).isoformat()
        save_json(created_path, {"created_at": created_at})
    run_count = sum(1 for path in (work / "runs").glob("r*_v*.json") if load_json(path).get("ended"))
    cheatsheet = {
        "schema_version": 1,
        "event": {"id": event_id, "title": event_input["title"], "created_at": created_at},
        "our_guy_name": sheets["our_guy"]["name"],
        "tones": [{"key": key, "meaning": meaning} for key, meaning in tones.items()],
        "live_brief": merge["live_brief"],
        "lessons": merge["lessons"],
        "forecast": public_forecast,
        "people": people,
        "moments": moments,
        "last_resort": last_resort,
        "made_with": {
            "models": {
                "DIRECTOR": settings.get("MODEL_DIRECTOR", ""),
                "STAGE": settings.get("MODEL_STAGE", ""),
                "AVATAR": settings.get("MODEL_AVATAR", ""),
                "COACH": settings.get("MODEL_COACH", ""),
                "CAST": settings.get("MODELS_CAST", "").split(",") if settings.get("MODELS_CAST") else [],
            },
            "rounds": rounds,
            "runs": run_count,
            "calls": usage_snapshot()["calls"],
        },
    }
    validate_cheatsheet(cheatsheet)
    save_json(event_dir / "cheatsheet.json", cheatsheet)
    return cheatsheet


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("event_id")
    args = parser.parse_args()
    result = pack_event(args.event_id)
    print(f"Packed {len(result['moments'])} moments into events/{args.event_id}/cheatsheet.json")


if __name__ == "__main__":
    main()
