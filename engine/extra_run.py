"""Play one extra run of an event, saved under testdata/ and kept out of the Cheat Sheet."""

import argparse
import json
import queue

from .common import (
    ROOT,
    load_json,
    load_settings,
    log,
    save_json,
    set_log_path,
    usage_snapshot,
)
from .simulate import (
    _all_lessons,
    _coach_reports,
    _json_text,
    _play_run,
    _stop_check,
)
from .validators import validate_variations


def extra_run(event_id, output=None, settings=None):
    if settings is None:
        settings = load_settings()
    event_dir = ROOT / "events" / event_id
    work = event_dir / "work"
    set_log_path(work / "logs" / "engine.log")
    sheets = load_json(work / "sheets.json")
    person_ids = [person["id"] for person in sheets["persons"]]
    variations = load_json(work / "variations_r1.json")["variations"] if (work / "variations_r1.json").exists() else []
    from .common import llm_json

    result = llm_json(
        "variations.txt",
        {
            "SHEETS": _json_text(sheets),
            "EARLIER": _json_text(_coach_reports(event_dir)),
            "COUNT": 1,
        },
        validate_variations(1, person_ids),
        "DIRECTOR",
        event_id,
        "extra_variation",
        settings,
        stop_check=lambda: _stop_check(event_dir),
    )
    if result is None:
        raise RuntimeError("Could not write an extra variation")
    variation = result["variations"][0]
    lessons = _all_lessons(event_dir)
    progress = queue.Queue()
    status = _play_run(
        0, 1, variation, sheets, lessons, settings, event_dir, progress,
    )
    if status != "done":
        raise RuntimeError(f"Extra run did not finish: {status}")
    run = load_json(work / "runs" / "r0_v1.json")
    run["event_id"] = event_id
    output = ROOT / "testdata" / "extra-run.json" if output is None else output
    save_json(output, run)
    totals = usage_snapshot()
    log(
        f"Extra run saved to {output} | TOTALS: calls={totals['calls']}, "
        f"prompt_tokens={totals['prompt_tokens']}, "
        f"completion_tokens={totals['completion_tokens']}"
    )
    return run


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("event_id")
    parser.add_argument("--output", default=None)
    args = parser.parse_args()
    run = extra_run(args.event_id, args.output)
    totals = usage_snapshot()
    print(
        f"TOTALS: calls={totals['calls']}, prompt_tokens={totals['prompt_tokens']}, "
        f"completion_tokens={totals['completion_tokens']}"
    )
    print(f"turns={len(run['turns'])} ended={run['ended']}")


if __name__ == "__main__":
    main()
