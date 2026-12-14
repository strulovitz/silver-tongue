"""Write a plain-text report for Nir and the architect."""

import argparse
import json
from pathlib import Path

from .common import ROOT, load_json, load_settings


def _run_text(run, sheets):
    lines = [f"Round {run['round']}, variation {run['variation_index']}: {run['variation']['title']}"]
    if run["round"] >= 2:
        lines.extend([
            "LESSONS GIVEN TO THIS RUN:",
            json.dumps(run.get("lessons_given", []), ensure_ascii=False, indent=2),
        ])
    for turn in run["turns"]:
        lines.append(f"[{turn['n']}] {turn['name']}: {turn['says']}")
    lines.append(f"Ended: {run['ended']}")
    names = {"OUR_GUY": sheets["our_guy"]["name"]}
    names.update({person["id"]: person["name"] for person in sheets["persons"]})
    turns = {speaker_id: 0 for speaker_id in names}
    for turn in run["turns"]:
        turns[turn["speaker"]] = turns.get(turn["speaker"], 0) + 1
    cuts = run.get("cuts", {})
    lines.append("TURNS PER SPEAKER:")
    for speaker_id, name in names.items():
        lines.append(f"{name}: {turns.get(speaker_id, 0)}")
    lines.append("CUTS PER SPEAKER:")
    for speaker_id, name in names.items():
        lines.append(f"{name}: {cuts.get(speaker_id, 0)}")
    return "\n".join(lines)


def write_report(event_id, settings=None, event_dir=None):
    if settings is None:
        settings = load_settings()
    event_dir = Path(event_dir) if event_dir else ROOT / "events" / event_id
    work = event_dir / "work"
    sheet = load_json(event_dir / "cheatsheet.json")
    sheets = load_json(work / "sheets.json")
    forecast = sheet["forecast"]
    lines = [
        f"SILVER TONGUE REPORT: {sheet['event']['title']}",
        "",
        "FORECAST",
        forecast["headline"],
        "",
        forecast["tldr"],
        "",
        forecast["forecast"],
        "",
        "WHAT TO EXPECT FROM EACH PERSON",
    ]
    for person in sheet["people"]:
        lines.append(f"{person['name']} ({person['role']}): {person['expect']}")
    lines.extend(["", "DO"])
    lines.extend(f"- {item}" for item in forecast["do"])
    lines.extend(["", "DO NOT"])
    lines.extend(f"- {item}" for item in forecast["dont"])
    lines.extend(["", f"OPENING: {forecast['opening']}", "", "FINAL LESSONS"])
    lines.extend(f"- {lesson}" for lesson in sheet["lessons"])

    rounds = int(settings.get("ROUNDS", 2))
    selected = []
    first = work / "runs" / "r1_v1.json"
    if first.exists():
        selected.append(first)
    selected.extend(path for path in sorted((work / "runs").glob(f"r{rounds}_v*.json")) if path not in selected)
    for path in selected:
        run = load_json(path)
        lines.extend(["", "FULL RUN", _run_text(run, sheets)])
        coach_path = work / "coach" / f"{path.stem}.json"
        if coach_path.exists():
            coach = load_json(coach_path)
            lines.extend(["", "COACH REPORT", coach["outcome"]])
            for point in coach["turning_points"]:
                lines.append(f"Turn {point['turn']}: {point['what_happened']} Better: {point['better']}")
            lines.extend(f"Lesson: {lesson}" for lesson in coach["lessons"])
            lines.extend(f"Surprise: {surprise}" for surprise in coach["surprises"])

    lines.extend(["", "20 MOMENTS WITH FOUR LINES"])
    tones = [tone["key"] for tone in sheet["tones"]]
    for moment in sheet["moments"][:20]:
        lines.extend(["", f"{moment['id']} — {moment['cue']}", moment["situation"]])
        for tone in tones:
            best = " (BEST)" if moment["best"] == tone else ""
            lines.append(f"{tone}{best}: {moment['lines'][tone]}")
    text = "\n".join(lines) + "\n"
    output = event_dir / "REPORT.txt"
    output.write_text(text, encoding="utf-8")
    return output


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("event_id")
    args = parser.parse_args()
    print(write_report(args.event_id))


if __name__ == "__main__":
    main()
