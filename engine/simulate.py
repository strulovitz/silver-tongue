"""Run resumable conversation simulations and pack their Cheat Sheet."""

import argparse
import json
import queue
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path

from .common import (
    ROOT,
    SpendLimitReached,
    StopRequested,
    fill_prompt,
    llm_json,
    load_json,
    load_settings,
    log,
    restore_usage,
    save_json,
    set_log_path,
    usage_snapshot,
)
from .pack import pack_event
from .conversation import limit_sentences, next_speaker_override
from .validators import (
    validate_coach,
    validate_digest,
    validate_forecast,
    validate_last_resort,
    validate_merge,
    validate_moments,
    validate_sheets,
    validate_speech,
    validate_stage,
    validate_variations,
)


def _json_text(value):
    return json.dumps(value, ensure_ascii=False, indent=2)


def _transcript(run):
    return "\n".join(f"[{turn['n']}] {turn['name']}: {turn['says']}" for turn in run["turns"])


def _public_cast(sheets):
    return [{"id": person["id"], "name": person["name"], "role": person["role"]}
            for person in sheets["persons"]]


def _save_status(event_dir, status):
    status["usage"] = usage_snapshot()
    save_json(event_dir / "work" / "status.json", status)
    save_json(event_dir / "work" / "usage.json", status["usage"])


def _mark(event_dir, status, step, state):
    status[step] = state
    _save_status(event_dir, status)


def _stop_check(event_dir):
    if (event_dir / "work" / "STOP").exists():
        raise StopRequested()


def _load_inputs(event_dir):
    input_dir = event_dir / "input"
    event = load_json(input_dir / "event.json")
    goal = (input_dir / "goal.txt").read_text(encoding="utf-8")
    people = (input_dir / "people.txt").read_text(encoding="utf-8")
    sources = []
    for path in sorted((input_dir / "sources").iterdir()):
        if path.is_file() and path.suffix.lower() in {".txt", ".md"}:
            sources.append((path.name, path.read_text(encoding="utf-8")))
    return event, goal, people, sources


def _cast_models(settings):
    return [model.strip() for model in settings.get("MODELS_CAST", "").split(",") if model.strip()]


def _speaker_details(sheets, speaker_id):
    if speaker_id == "OUR_GUY":
        return sheets["our_guy"]["name"], sheets["our_guy"]["role"]
    person = next(person for person in sheets["persons"] if person["id"] == speaker_id)
    return person["name"], person["role"]


def _trim_speech(obj, run, speaker_id, settings):
    maximum = int(settings.get("max_sentences_per_turn", 2))
    trimmed, was_cut = limit_sentences(obj["says"], maximum)
    if was_cut:
        run["cuts"][speaker_id] = run["cuts"].get(speaker_id, 0) + 1
    return {**obj, "says": trimmed}


def _play_run(round_number, variation_index, variation, sheets, lessons,
              settings, event_dir, progress):
    run_name = f"r{round_number}_v{variation_index}"
    run_path = event_dir / "work" / "runs" / f"{run_name}.json"
    models = _cast_models(settings)
    if not models:
        raise ValueError("MODELS_CAST is empty")
    persons = sheets["persons"]
    if run_path.exists():
        run = load_json(run_path)
    else:
        run = {
            "round": round_number,
            "variation_index": variation_index,
            "variation": variation,
            "cast": {person["id"]: models[index % len(models)] for index, person in enumerate(persons)},
            "turns": [],
            "ended": None,
            "lessons_given": lessons,
            "cuts": {},
        }
        save_json(run_path, run)
    run.setdefault("cuts", {})
    run.setdefault("lessons_given", lessons)
    if run.get("ended"):
        return "done"

    min_turns = int(settings.get("MIN_TURNS", 12))
    max_turns = int(settings.get("MAX_TURNS", 30))
    known_ids = {person["id"] for person in persons}
    names = [person["name"] for person in persons] + [sheets["our_guy"]["name"]]
    prompt_log_written = False
    while len(run["turns"]) < max_turns:
        _stop_check(event_dir)
        turn_number = len(run["turns"]) + 1
        stage_variables = {
            "PUBLIC_CAST": _json_text(_public_cast(sheets)),
            "OUR_GUY_NAME": sheets["our_guy"]["name"],
            "VARIATION": _json_text(variation),
            "TRANSCRIPT": _transcript(run),
        }
        stage = llm_json(
            "stage.txt", stage_variables, validate_stage(known_ids), "STAGE",
            event_dir.name, f"{run_name}_stage_{turn_number}", settings,
            stop_check=lambda: _stop_check(event_dir),
        )
        if stage is None:
            return "failed"
        speaker_id = stage["next"]
        previous = run["turns"][-1]["speaker"] if run["turns"] else None
        if speaker_id == previous:
            speaker_id = "OUR_GUY" if previous != "OUR_GUY" else persons[0]["id"]
        recent = run["turns"][-3:]
        if recent and all(turn["speaker"] != "OUR_GUY" for turn in recent) and len(recent) == 3:
            speaker_id = "OUR_GUY"
        if speaker_id == previous:
            speaker_id = next(person["id"] for person in persons if person["id"] != previous)
        override = next_speaker_override(run, sheets, int(settings.get("max_silent_turns", 12)))
        if override:
            speaker_id = override
        speaker_name, speaker_role = _speaker_details(sheets, speaker_id)
        direction = stage["direction"]

        if speaker_id == "OUR_GUY":
            variables = {
                "OUR_GUY_NAME": speaker_name,
                "OUR_GUY_SHEET": _json_text(sheets["our_guy"]),
                "PUBLIC_CAST": _json_text(_public_cast(sheets)),
                "LESSONS": _json_text(lessons),
                "TRANSCRIPT": _transcript(run),
            }
            speech = llm_json(
                "avatar.txt", variables, validate_speech(names, speaker_name), "AVATAR",
                event_dir.name, f"{run_name}_avatar_{turn_number}", settings,
                stop_check=lambda: _stop_check(event_dir),
                post_process=lambda obj: _trim_speech(obj, run, "OUR_GUY", settings),
            )
            if speech is None:
                return "failed"
        else:
            person = next(person for person in persons if person["id"] == speaker_id)
            mood = next((item for item in variation["moods"] if item["id"] == speaker_id), {})
            variables = {
                "NAME": speaker_name,
                "ROLE": speaker_role,
                "SHEET": _json_text(person),
                "SETTING": _json_text(sheets["setting"]),
                "MOOD": _json_text(mood),
                "PUBLIC_CAST": _json_text(_public_cast(sheets)),
                "TRANSCRIPT": _transcript(run),
                "DIRECTION": direction,
                "OUR_GUY_NAME": sheets["our_guy"]["name"],
            }
            if not prompt_log_written:
                prompt_log = event_dir / "work" / "logs" / f"{run_name}-character-prompt.txt"
                prompt_log.parent.mkdir(parents=True, exist_ok=True)
                prompt_log.write_text(fill_prompt("character.txt", variables), encoding="utf-8")
                prompt_log_written = True
            speech = None
            for _ in range(len(models)):
                current_model = run["cast"][speaker_id]
                speech = llm_json(
                    "character.txt", variables, validate_speech(names, speaker_name), "CAST",
                    event_dir.name, f"{run_name}_{speaker_id}_{turn_number}", settings,
                    explicit_model=current_model,
                    stop_check=lambda: _stop_check(event_dir),
                    post_process=lambda obj: _trim_speech(obj, run, speaker_id, settings),
                )
                if speech is not None:
                    break
                current_index = models.index(current_model)
                run["cast"][speaker_id] = models[(current_index + 1) % len(models)]
                save_json(run_path, run)
                log(f"[{run_name}] switched {speaker_id} to fallback model {run['cast'][speaker_id]}")
            if speech is None:
                return "failed"

        run["turns"].append({
            "n": turn_number,
            "speaker": speaker_id,
            "name": speaker_name,
            "direction": direction,
            "says": speech["says"],
        })
        save_json(run_path, run)
        progress.put(f"Round {round_number}, run {variation_index}: turn {turn_number} of {max_turns}")
        if stage["end"] and turn_number >= min_turns:
            run["ended"] = "natural"
            save_json(run_path, run)
            return "done"
    run["ended"] = "max_turns"
    save_json(run_path, run)
    return "done"


def _coach_reports(event_dir):
    reports = {}
    for path in sorted((event_dir / "work" / "coach").glob("r*_v*.json")):
        reports[path.stem] = load_json(path)
    return reports


def _all_lessons(event_dir):
    lessons = []
    for report in _coach_reports(event_dir).values():
        lessons.extend(report.get("lessons", []))
    return lessons


def _call_required(prompt, variables, validator, role, event_id, step, settings, event_dir, status=None):
    result = llm_json(
        prompt, variables, validator, role, event_id, step, settings,
        stop_check=lambda: _stop_check(event_dir),
    )
    if result is None:
        if status is not None:
            _mark(event_dir, status, step, "failed")
        raise RuntimeError(f"Required step failed: {step}")
    return result


def simulate_event(event_id, settings=None, event_dir=None):
    if settings is None:
        settings = load_settings()
    event_dir = Path(event_dir) if event_dir else ROOT / "events" / event_id
    work = event_dir / "work"
    for folder in ["runs", "coach", "moments", "digest", "logs"]:
        (work / folder).mkdir(parents=True, exist_ok=True)
    set_log_path(work / "logs" / "engine.log")
    usage_path = work / "usage.json"
    restore_usage(load_json(usage_path) if usage_path.exists() else {})
    status_path = work / "status.json"
    status = load_json(status_path) if status_path.exists() else {"progress": []}
    status.setdefault("progress", [])
    created_path = work / "created_at.json"
    if not created_path.exists():
        save_json(created_path, {"created_at": datetime.now(timezone.utc).isoformat()})
    _save_status(event_dir, status)
    event, goal, people_text, sources = _load_inputs(event_dir)
    tone_set = load_json(ROOT / "config" / "tones.json")[event.get("tone_set", "meeting")]

    try:
        if status.get("digest") != "done":
            combined_sources = "\n\n".join(f"FILE: {name}\n{text}" for name, text in sources)
            context_tokens = int(settings.get("DIRECTOR_CONTEXT_TOKENS", 32768))
            if len(combined_sources) // 4 > context_tokens * 0.75:
                digested = []
                for name, text in sources:
                    digest = _call_required(
                        "digest.txt",
                        {"GOAL": goal, "SOURCE_NAME": name, "SOURCE_TEXT": text},
                        validate_digest, "DIRECTOR", event_id, f"digest_{name}", settings, event_dir, status=status,
                    )
                    save_json(work / "digest" / f"{name}.json", digest)
                    digested.append((name, digest["notes"]))
                sources = digested
            _mark(event_dir, status, "digest", "done")
        else:
            digested = []
            for name, source_text in sources:
                path = work / "digest" / f"{name}.json"
                digested.append((name, load_json(path)["notes"] if path.exists() else source_text))
            sources = digested
        source_text = "\n\n".join(f"FILE: {name}\n{text}" for name, text in sources)

        if status.get("sheets") != "done":
            sheets = _call_required(
                "sheets.txt", {"GOAL": goal, "PEOPLE": people_text, "SOURCES": source_text},
                validate_sheets, "DIRECTOR", event_id, "sheets", settings, event_dir, status=status,
            )
            save_json(work / "sheets.json", sheets)
            _mark(event_dir, status, "sheets", "done")
        sheets = load_json(work / "sheets.json")
        person_ids = [person["id"] for person in sheets["persons"]]
        rounds = int(settings.get("ROUNDS", 2))
        runs_per_round = int(settings.get("RUNS_PER_ROUND", 4))

        for round_number in range(1, rounds + 1):
            variations_name = f"variations_r{round_number}"
            variations_path = work / f"{variations_name}.json"
            if status.get(variations_name) != "done":
                variations = _call_required(
                    "variations.txt",
                    {"SHEETS": _json_text(sheets), "EARLIER": _json_text(_coach_reports(event_dir)),
                     "COUNT": runs_per_round},
                    validate_variations(runs_per_round, person_ids), "DIRECTOR",
                    event_id, variations_name, settings, event_dir, status=status,
                )
                save_json(variations_path, variations)
                _mark(event_dir, status, variations_name, "done")
            variations = load_json(variations_path)["variations"]
            lessons = _all_lessons(event_dir)
            progress_queue = queue.Queue()
            futures = {}
            with ThreadPoolExecutor(max_workers=int(settings.get("PARALLEL_RUNS", 3))) as executor:
                for index, variation in enumerate(variations, 1):
                    run_name = f"r{round_number}_v{index}"
                    if status.get(f"run_{run_name}") == "done":
                        continue
                    future = executor.submit(
                        _play_run, round_number, index, variation, sheets, lessons,
                        settings, event_dir, progress_queue,
                    )
                    futures[future] = (run_name, index)
                pending = set(futures)
                while pending:
                    try:
                        message = progress_queue.get(timeout=0.2)
                        status["progress"].append(message)
                        _save_status(event_dir, status)
                    except queue.Empty:
                        pass
                    for future in list(pending):
                        if future.done():
                            pending.remove(future)
                while not progress_queue.empty():
                    status["progress"].append(progress_queue.get())
                _save_status(event_dir, status)
                errors = []
                for future, (run_name, _) in futures.items():
                    try:
                        result = future.result()
                        _mark(event_dir, status, f"run_{run_name}", result)
                    except Exception as error:
                        errors.append(error)
                        _mark(event_dir, status, f"run_{run_name}", "failed")
                        log(f"[{run_name}] stopped: {error}")
                if any(isinstance(error, StopRequested) for error in errors):
                    raise StopRequested()
                if any(isinstance(error, SpendLimitReached) for error in errors):
                    raise SpendLimitReached()

            for index in range(1, runs_per_round + 1):
                run_name = f"r{round_number}_v{index}"
                coach_name = f"coach_{run_name}"
                run_path = work / "runs" / f"{run_name}.json"
                if status.get(coach_name) == "done" or not run_path.exists():
                    continue
                run = load_json(run_path)
                if not run.get("ended"):
                    continue
                coach = llm_json(
                    "coach.txt",
                    {"SHEETS": _json_text(sheets), "VARIATION": _json_text(run["variation"]),
                     "TRANSCRIPT": _transcript(run)},
                    validate_coach, "COACH", event_id, coach_name, settings,
                    stop_check=lambda: _stop_check(event_dir),
                )
                if coach is None:
                    _mark(event_dir, status, coach_name, "failed")
                else:
                    save_json(work / "coach" / f"{run_name}.json", coach)
                    _mark(event_dir, status, coach_name, "done")

            if round_number == rounds:
                incomplete = [
                    f"run_r{round_number}_v{index}"
                    for index in range(1, runs_per_round + 1)
                    if status.get(f"run_r{round_number}_v{index}") != "done"
                ]
                if incomplete:
                    status["engine"] = "failed_incomplete_runs"
                    status["incomplete_runs"] = incomplete
                    _save_status(event_dir, status)
                    return "failed_incomplete_runs"

        final_round = rounds
        for index in range(1, runs_per_round + 1):
            run_name = f"r{final_round}_v{index}"
            moments_name = f"moments_{run_name}"
            run_path = work / "runs" / f"{run_name}.json"
            if status.get(moments_name) == "done" or not run_path.exists():
                continue
            run = load_json(run_path)
            if not run.get("ended"):
                continue
            turn_numbers = [turn["n"] for turn in run["turns"] if turn["speaker"] != "OUR_GUY"]
            all_moments = []
            failed = False
            for start in range(0, len(turn_numbers), 15):
                chunk = turn_numbers[start:start + 15]
                result = llm_json(
                    "moments.txt",
                    {"SHEETS": _json_text(sheets), "LESSONS": _json_text(_all_lessons(event_dir)),
                     "TRANSCRIPT": _transcript(run), "TURN_NUMBERS": _json_text(chunk),
                     "TONES": _json_text(tone_set)},
                    validate_moments(tone_set, run_turns=chunk), "COACH",
                    event_id, f"{moments_name}_{start // 15 + 1}", settings,
                    stop_check=lambda: _stop_check(event_dir),
                )
                if result is None:
                    failed = True
                    break
                all_moments.extend(result["moments"])
            if failed:
                _mark(event_dir, status, moments_name, "failed")
            else:
                save_json(work / "moments" / f"{run_name}.json", {"moments": all_moments})
                _mark(event_dir, status, moments_name, "done")

        cues = []
        for path in sorted((work / "moments").glob(f"r{final_round}_v*.json")):
            run = load_json(work / "runs" / f"{path.stem}.json")
            turns = {turn["n"]: turn["says"] for turn in run["turns"]}
            cues.extend(turns[moment["turn"]] for moment in load_json(path)["moments"])
        if status.get("gaps") != "done":
            gaps = llm_json(
                "gaps.txt",
                {"SHEETS": _json_text(sheets), "LESSONS": _json_text(_all_lessons(event_dir)),
                 "CUES": "\n".join(cues), "TONES": _json_text(tone_set),
                 "GAP_COUNT": int(settings.get("GAP_COUNT", 15))},
                validate_moments(tone_set, maximum=int(settings.get("GAP_COUNT", 15))),
                "COACH", event_id, "gaps", settings,
                stop_check=lambda: _stop_check(event_dir),
            )
            if gaps is not None:
                save_json(work / "moments" / "gaps.json", gaps)
                _mark(event_dir, status, "gaps", "done")
            else:
                _mark(event_dir, status, "gaps", "failed")

        if status.get("merge") != "done":
            merge = _call_required(
                "merge.txt",
                {"OUR_GUY_SHEET": _json_text(sheets["our_guy"]),
                 "PERSONS": _json_text(_public_cast(sheets)),
                 "COACH_REPORTS": _json_text(_coach_reports(event_dir))},
                validate_merge, "COACH", event_id, "merge", settings, event_dir, status=status,
            )
            save_json(work / "merge.json", merge)
            _mark(event_dir, status, "merge", "done")
        if status.get("forecast") != "done":
            forecast = _call_required(
                "forecast.txt", {"SHEETS": _json_text(sheets), "COACH_REPORTS": _json_text(_coach_reports(event_dir))},
                validate_forecast, "COACH", event_id, "forecast", settings, event_dir, status=status,
            )
            save_json(work / "forecast.json", forecast)
            _mark(event_dir, status, "forecast", "done")
        if status.get("last_resort") != "done":
            resort = _call_required(
                "last_resort.txt", {"OUR_GUY_SHEET": _json_text(sheets["our_guy"]), "TONES": _json_text(tone_set)},
                validate_last_resort(set(tone_set)), "COACH", event_id, "last_resort", settings, event_dir, status=status,
            )
            save_json(work / "last_resort.json", resort)
            _mark(event_dir, status, "last_resort", "done")
        if status.get("pack") != "done":
            pack_event(event_id, settings, event_dir)
            _mark(event_dir, status, "pack", "done")
        status["engine"] = "ready"
        _save_status(event_dir, status)
        return "ready"
    except StopRequested:
        (work / "STOP").unlink(missing_ok=True)
        status["engine"] = "stopped"
        _save_status(event_dir, status)
        log("Engine stopped cleanly; finished steps are saved")
        return "stopped"
    except SpendLimitReached:
        status["engine"] = "stopped_at_call_limit"
        _save_status(event_dir, status)
        log("Engine stopped at the call limit; finished steps are saved")
        return "stopped_at_call_limit"
    except Exception as error:
        status["engine"] = "failed"
        status["error"] = str(error)
        _save_status(event_dir, status)
        log(f"Engine failed: {error}")
        raise
    finally:
        totals = usage_snapshot()
        _save_status(event_dir, status)
        print(
            f"TOTALS: calls={totals['calls']}, prompt_tokens={totals['prompt_tokens']}, "
            f"completion_tokens={totals['completion_tokens']}",
            flush=True,
        )


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("event_id")
    args = parser.parse_args()
    simulate_event(args.event_id)


if __name__ == "__main__":
    main()
