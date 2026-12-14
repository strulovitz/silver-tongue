"""Unit tests for deterministic conversation guards."""

import unittest

from .common import ROOT
from .conversation import limit_sentences, next_speaker_override, split_sentences
from .report import _run_text


def sheets():
    return {"our_guy": {"name": "Alex"}, "persons": [
        {"id": "p1", "name": "Dana Director"},
        {"id": "p2", "name": "Marcus Finance"},
        {"id": "p3", "name": "Priya Peer"},
        {"id": "p4", "name": "Tom Engineer"},
    ]}


def run_with_avatar(text, turns=3):
    turns_list = [
        {"n": 1, "speaker": "p1", "name": "Dana Director", "says": "Dana speaks."},
        {"n": 2, "speaker": "p2", "name": "Marcus Finance", "says": "Marcus speaks."},
        {"n": 3, "speaker": "OUR_GUY", "name": "Alex", "says": text},
    ]
    return {"turns": turns_list[:turns]}


class ConversationTests(unittest.TestCase):
    def test_sentence_limit(self):
        text = "One sentence. Two sentences! Three sentences? Four sentences."
        self.assertEqual(len(split_sentences(text)), 4)
        self.assertEqual(limit_sentences(text, 2), ("One sentence. Two sentences!", True))
        self.assertEqual(limit_sentences("Only one.", 2), ("Only one.", False))

    def test_avatar_question_names_tom(self):
        run = run_with_avatar("Tom, what can we defer?")
        self.assertEqual(next_speaker_override(run, sheets()), "p4")

    def test_avatar_question_uses_last_named_person(self):
        run = run_with_avatar("Marcus, noted. Dana, will you hold both roles?")
        self.assertEqual(next_speaker_override(run, sheets()), "p1")

    def test_silent_cast_member_speaks_after_twelve(self):
        run = {"turns": [{"n": index + 1, "speaker": "OUR_GUY" if index % 2 else "p1", "says": "Turn."}
                         for index in range(12)]}
        self.assertEqual(next_speaker_override(run, sheets()), "p2")

    def test_avatar_prompt_is_verbatim(self):
        answer = (ROOT / "memory/handoffs/2026-12-14-engine-tuning-answer.md").read_text(encoding="utf-8")
        expected = answer.split("----- BEGIN avatar.txt -----\n", 1)[1].split("\n----- END avatar.txt -----", 1)[0] + "\n"
        self.assertEqual((ROOT / "prompts/avatar.txt").read_text(encoding="utf-8"), expected)

    def test_report_has_lessons_turns_and_cuts(self):
        run = run_with_avatar("Tom, what can we defer?")
        run.update({"round": 2, "variation_index": 1, "variation": {"title": "Test"},
                    "ended": "max_turns", "lessons_given": ["Use Tom's facts"], "cuts": {"OUR_GUY": 1}})
        text = _run_text(run, sheets())
        self.assertIn("LESSONS GIVEN TO THIS RUN:", text)
        self.assertIn("Use Tom's facts", text)
        self.assertIn("TURNS PER SPEAKER:", text)
        self.assertIn("CUTS PER SPEAKER:", text)
        self.assertIn("Alex: 1", text)

    def test_no_override_before_twelve(self):
        run = {"turns": [{"n": index + 1, "speaker": "p1", "says": "Turn."} for index in range(11)]}
        self.assertIsNone(next_speaker_override(run, sheets()))


if __name__ == "__main__":
    unittest.main()
