"""Offline tests for the Engine; no model or network is used."""

import json
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from .common import ROOT, _extract_json, load_json
from .simulate import simulate_event
from .report import write_report
from .validators import validate_cheatsheet, validate_moments


TONES = {"SMART": "smart", "FUNNY": "funny", "BOSS": "boss", "PEERS": "peers"}


def sheets():
    return {
        "setting": {"title": "Thursday budget review", "where_when": "Thursday on video",
                    "at_stake": "Two engineers and the project date", "likely_agenda": ["Budget", "Hiring"]},
        "our_guy": {"name": "Alex", "role": "Team lead", "interest": "Deliver Falcon without burnout",
                    "must_get": ["Two engineers"], "must_avoid": ["An earlier demo"],
                    "strengths": ["Knows the project"], "weak_spots": ["Overexplains"],
                    "facts": ["The vendor delivered late"]},
        "persons": [
            {"id": "p1", "name": "Dana", "role": "Director", "wants": "Lower costs",
             "hides": "Pressure from above", "style": "Direct", "attitude_to_our_guy": "Skeptical",
             "pressure_points": ["Schedule"], "likely_moves": ["Demands cuts"],
             "sample_phrases": ["Cut costs.", "Move faster.", "Explain the delay."]},
            {"id": "p2", "name": "Marcus", "role": "Finance", "wants": "No new spending",
             "hides": "A budget surplus", "style": "Terse", "attitude_to_our_guy": "Hostile",
             "pressure_points": ["Overtime"], "likely_moves": ["Rejects hiring"],
             "sample_phrases": ["No hiring.", "Too expensive.", "Show me the numbers."]},
        ],
    }


def variation(index):
    return {"title": f"Variation {index}", "twist": "A different objection", "opening": "Dana opens",
            "moods": [{"id": "p1", "mood": "Firm", "secret_plan": "Push cuts"},
                      {"id": "p2", "mood": "Guarded", "secret_plan": "Block spending"}],
            "trouble": "An earlier date is demanded"}


class FakeModels:
    def __init__(self):
        self.calls = []
        self.fail_steps = set()

    def call(self, prompt_file, variables, validator, role, event_id, step_name,
             settings=None, explicit_model=None, stop_check=None, post_process=None):
        if stop_check:
            stop_check()
        if step_name in self.fail_steps:
            return None
        self.calls.append(step_name)
        if prompt_file == "sheets.txt":
            result = sheets()
        elif prompt_file == "variations.txt":
            result = {"variations": [variation(index + 1) for index in range(int(variables["COUNT"]))]}
        elif prompt_file == "stage.txt":
            turns = variables["TRANSCRIPT"].count("\n[") + (1 if variables["TRANSCRIPT"].startswith("[") else 0)
            result = {"next": "p1" if turns % 2 == 0 else "OUR_GUY",
                      "direction": "Test the next answer", "end": turns + 1 >= 6}
        elif prompt_file == "character.txt":
            result = {"says": f"{variables['NAME']} presses the budget issue in turn {len(self.calls)}."}
        elif prompt_file == "avatar.txt":
            result = {"says": "The vendor caused the delay, so two engineers will protect the demo."}
        elif prompt_file == "coach.txt":
            result = {"outcome": "Alex held his ground. The delay was explained. Hiring stayed open.",
                      "turning_points": [{"turn": 2, "what_happened": "Alex answered directly",
                                          "better": "Keep using the vendor fact"}],
                      "lessons": ["Lead with the vendor delay"], "surprises": ["A sudden cost demand"]}
        elif prompt_file == "moments.txt":
            result = {"moments": [{
                "turn": turn, "situation": "The schedule is being challenged",
                "also_heard_as": ["Why is this late?", "Explain the schedule problem"],
                "lines": {tone: "The vendor delay changed our timeline, not our commitment." for tone in TONES},
                "best": "SMART",
            } for turn in json.loads(variables["TURN_NUMBERS"])]}
        elif prompt_file == "gaps.txt":
            result = {"moments": [{
                "cue": f"Hard question {index + 1}", "situation": "A trap appears",
                "also_heard_as": ["Answer this trap", "Explain this objection"],
                "lines": {tone: "Let us protect the fixed demo with the right staffing." for tone in TONES},
                "best": "SMART",
            } for index in range(2)]}
        elif prompt_file == "merge.txt":
            result = {"lessons": ["Lead with the vendor delay"],
                      "live_brief": "Alex needs two engineers and must protect the fixed customer demo date."}
        elif prompt_file == "forecast.txt":
            result = {"reasoning": "The people want certainty", "headline": "Facts protect the demo",
                      "tldr": "Expect pressure. Use the vendor facts.", "forecast": "Costs will dominate",
                      "people": [{"id": "p1", "expect": "Demand cuts"}, {"id": "p2", "expect": "Question spending"}],
                      "do": ["Use facts", "Stay brief", "Protect the demo"],
                      "dont": ["Overexplain", "Blame others", "Accept an earlier date"],
                      "opening": "State the fixed demo and the staffing need"}
        elif prompt_file == "last_resort.txt":
            result = {"last_resort": {tone: ["Let me check that fact.", "I want to answer precisely.", "Give me a moment."] for tone in TONES}}
        else:
            raise AssertionError(prompt_file)
        if post_process:
            result = post_process(result)
        validator(result)
        return result


class EngineTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.event_dir = Path(self.temporary.name) / "sample-meeting"
        shutil.copytree(ROOT / "events" / "sample-meeting" / "input", self.event_dir / "input")
        self.settings = {
            "ROUNDS": "1", "RUNS_PER_ROUND": "2", "MIN_TURNS": "6", "MAX_TURNS": "6",
            "PARALLEL_RUNS": "2", "GAP_COUNT": "2", "MODEL_DIRECTOR": "fake",
            "MODEL_STAGE": "fake", "MODEL_AVATAR": "fake", "MODEL_COACH": "fake",
            "MODELS_CAST": "fake-one,fake-two", "MAX_TOTAL_CALLS": "100",
        }

    def tearDown(self):
        self.temporary.cleanup()

    def test_extract_json(self):
        self.assertEqual(_extract_json("<think>x</think>```json\n{\"ok\": true}\n```"), {"ok": True})

    def test_word_limit(self):
        moment = {"cue": "Question", "situation": "Test", "also_heard_as": ["One", "Two"],
                  "lines": {tone: "too many words " * 15 for tone in TONES}, "best": "SMART"}
        with self.assertRaises(ValueError):
            validate_moments(set(TONES))({"moments": [moment]})

    def test_full_offline_job_and_resume(self):
        fake = FakeModels()
        with patch("engine.simulate.llm_json", fake.call):
            self.assertEqual(simulate_event("sample-meeting", self.settings, self.event_dir), "ready")
            sheet = load_json(self.event_dir / "cheatsheet.json")
            validate_cheatsheet(sheet)
            self.assertEqual(len(sheet["moments"]), 8)
            self.assertEqual(load_json(self.event_dir / "work" / "runs" / "r1_v1.json")["lessons_given"], [])
            self.assertNotIn("reasoning", sheet["forecast"])
            report = write_report("sample-meeting", self.settings, self.event_dir)
            self.assertIn("20 MOMENTS", report.read_text(encoding="utf-8"))
            call_count = len(fake.calls)
            self.assertEqual(simulate_event("sample-meeting", self.settings, self.event_dir), "ready")
            self.assertEqual(len(fake.calls), call_count)

    def test_resume_in_middle_of_run(self):
        run_dir = self.event_dir / "work" / "runs"
        run_dir.mkdir(parents=True)
        from .common import save_json
        save_json(run_dir / "r1_v1.json", {
            "round": 1, "variation_index": 1, "variation": variation(1),
            "cast": {"p1": "fake-one", "p2": "fake-two"},
            "turns": [
                {"n": 1, "speaker": "p1", "name": "Dana", "direction": "Open", "says": "We must cut costs."},
                {"n": 2, "speaker": "OUR_GUY", "name": "Alex", "direction": "Answer", "says": "The vendor was late."},
            ], "ended": None,
        })
        fake = FakeModels()
        with patch("engine.simulate.llm_json", fake.call):
            self.assertEqual(simulate_event("sample-meeting", self.settings, self.event_dir), "ready")
        run = load_json(run_dir / "r1_v1.json")
        self.assertEqual([turn["n"] for turn in run["turns"]], [1, 2, 3, 4, 5, 6])
        self.assertEqual(run["ended"], "natural")

    def test_failed_run_is_not_ready_and_can_resume(self):
        fake = FakeModels()
        fake.fail_steps.add("r1_v1_stage_4")
        with patch("engine.simulate.llm_json", fake.call):
            self.assertEqual(simulate_event("sample-meeting", self.settings, self.event_dir), "failed_incomplete_runs")
            self.assertFalse((self.event_dir / "cheatsheet.json").exists())
            fake.fail_steps.clear()
            self.assertEqual(simulate_event("sample-meeting", self.settings, self.event_dir), "ready")
            self.assertTrue((self.event_dir / "cheatsheet.json").exists())
            run = load_json(self.event_dir / "work" / "runs" / "r1_v1.json")
            self.assertEqual(len(run["turns"]), 6)

    def test_live_max_moments_selection(self):
        from .pack import select_moments
        def mk(source, index):
            return {"source": source, "cue": f"cue{index}"}
        moments = [mk("gap", 0), mk("gap", 1), mk("r1_v1_t1", 2), mk("r1_v1_t2", 3),
                   mk("r2_v1_t1", 4), mk("r2_v1_t2", 5), mk("r1_v2_t1", 6)]
        selected, left_out = select_moments(moments, 2, 5)
        self.assertEqual([m["cue"] for m in selected],
                         ["cue0", "cue1", "cue4", "cue5", "cue2"])
        self.assertEqual(left_out, 2)
        selected, left_out = select_moments(moments, 2, 100)
        self.assertEqual([m["cue"] for m in selected], [m["cue"] for m in moments])
        self.assertEqual(left_out, 0)

    def test_live_max_moments_in_packed_sheet(self):
        import contextlib
        import io
        fake = FakeModels()
        settings = dict(self.settings)
        settings["LIVE_MAX_MOMENTS"] = "2"
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            with patch("engine.simulate.llm_json", fake.call):
                self.assertEqual(simulate_event("sample-meeting", settings, self.event_dir), "ready")
        sheet = load_json(self.event_dir / "cheatsheet.json")
        validate_cheatsheet(sheet)
        self.assertEqual(len(sheet["moments"]), 2)
        self.assertTrue(all(m["source"] == "gap" for m in sheet["moments"]))
        self.assertEqual([m["id"] for m in sheet["moments"]], ["m0001", "m0002"])
        self.assertIn("left out 6", output.getvalue())

    def test_stop_file_is_clean_and_resumable(self):
        work = self.event_dir / "work"
        work.mkdir()
        (work / "STOP").write_text("", encoding="utf-8")
        fake = FakeModels()
        with patch("engine.simulate.llm_json", fake.call):
            self.assertEqual(simulate_event("sample-meeting", self.settings, self.event_dir), "stopped")
        self.assertFalse((work / "STOP").exists())
        self.assertEqual(load_json(work / "status.json")["engine"], "stopped")


if __name__ == "__main__":
    unittest.main()
