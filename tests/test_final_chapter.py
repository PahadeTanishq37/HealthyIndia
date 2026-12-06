"""Automated structural, block-graph, audio, guard, and baseline tests for Phase 10 final build."""

from __future__ import annotations

import hashlib
import json
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.assets.voice_generator import VOICES_DIR, get_phase10_entries, load_voice_manifest
from src.build_healthlab import build_final_project
from src.game.story_data import FINAL_CHAPTER_DIALOGUE_LINES, FINAL_QUIZ_DEFS, LABBY_QUIZ_INTRO_LINES
from src.scratch.packager import package_sb3
from src.scratch.validator import validate_sb3_archive

BASELINE_HASHES = (
    ("dist/healthlab_poc.sb3", "6C2C003B735BF84AB19E9FA64ED9AB3AA62091BCBF150EEC68060D305F8EF9BC"),
    ("dist/healthlab_framework.sb3", "21ED15C5091807CEC36530C1E34486D6021F4C02B0DB80A584A0D562D12EC5E2"),
    ("dist/healthlab_visual.sb3", "B1B176C39DBCACC4ABBA6A6363FA5F7638EBA7A3B1BC2334F7B35B29F3B46E87"),
    ("dist/healthlab_brushing.sb3", "599DEF0FFCB7834EC9DBE16F861E8C6557A65DA3C3519429467EA72509B26937"),
    ("dist/healthlab_handwashing.sb3", "32F5350FA7CCF0A5B2BE1119AFDBDB4F233A510064FC5CE87F31186E3950AA1D"),
    ("dist/healthlab_handwashing_v2.sb3", "070ECEA54EA7477A23B7926F1247A77A813EC5734D80342829B1B158F71D313E"),
    ("dist/healthlab_handwashing_v3.sb3", "56BE3883DB059C2BA2FD289FF6E4BD3C0E4FD81ED44A1B47E1F175C6F2687590"),
    ("dist/healthlab_school.sb3", "FFD21A90FE89F3359C7FA3BE25CA519FF40C26F82977A30543EAD73B9008C7D7"),
    ("dist/healthlab_voiced.sb3", "5DA85BB0370295E7686FA5F168985B091C32F3A548C3963044E1BA752EE8C746"),
    ("dist/healthlab_voiced_v2.sb3", "19BBD2C0B92F4C7FF07C49FC7171D5395891C91B5DF1E4F20D3384115ADDB51F"),
    ("dist/healthlab_voiced_v3.sb3", "E42F39EEE54B0FFC1D052781F612F411CB0990235402BF7D78DC7D4D80DCEC5B"),
    ("dist/healthlab_home.sb3", "174AAFE3DD629CB5D43580FC0D2DF16D2F979FFA8B60B722DCEC7251B46E2202"),
)


class TestFinalChapter(unittest.TestCase):
    """Structural, block-graph, audio, quiz, pledge, and baseline tests for Phase 10."""

    def setUp(self) -> None:
        self.project = build_final_project()
        self.project_dict = self.project.to_dict()
        self.stage = self.project_dict["targets"][0]
        self.sprites_by_name = {t["name"]: t for t in self.project_dict["targets"][1:]}
        self.manifest = load_voice_manifest()

    def test_fourteen_backdrops_five_quiz_questions_and_three_pledges(self) -> None:
        bg_names = {c["name"] for c in self.stage["costumes"]}
        self.assertEqual(len(self.stage["costumes"]), 14)
        self.assertIn("BG_FinalQuiz", bg_names)
        self.assertIn("BG_Pledge", bg_names)

        self.assertEqual(len(FINAL_QUIZ_DEFS), 5)
        self.assertEqual([q.correct_letter for q in FINAL_QUIZ_DEFS], ["B", "A", "C", "B", "A"])
        self.assertEqual(len(LABBY_QUIZ_INTRO_LINES), 5)

        for sp_name in (
            "QuizTitleCard",
            "StartChallengeButton",
            "QuizQuestionPanel",
            "QuizOptionA",
            "QuizOptionB",
            "QuizOptionC",
            "QuizFeedbackBanner",
            "QuizProgressDisplay",
            "QuizScoreDisplay",
            "QuizCompleteCard",
            "PledgeHeaderBanner",
            "PledgeBrushing",
            "PledgeHandwashing",
            "PledgeFoodSafety",
            "PledgeProgressDisplay",
            "IPromiseButton",
            "PledgeEmblem",
            "CelebrationConfetti",
            "ClosingMessageCard",
        ):
            self.assertIn(sp_name, self.sprites_by_name)

        self.assertEqual(len(self.sprites_by_name["QuizQuestionPanel"]["costumes"]), 5)
        self.assertEqual(len(self.sprites_by_name["PledgeEmblem"]["costumes"]), 4)
        self.assertEqual(
            {c["name"] for c in self.sprites_by_name["ClosingMessageCard"]["costumes"]},
            {"closing_healthy_india", "closing_final"},
        )

    def test_26_phase10_voiceovers_and_manifest_integrity(self) -> None:
        entries = get_phase10_entries()
        self.assertEqual(len(entries), 26)
        for entry in entries:
            self.assertIn(entry.dialogue_id, self.manifest)
            clip = self.manifest[entry.dialogue_id]
            self.assertEqual(clip["text"], entry.text)
            self.assertEqual(clip["speaker"], entry.speaker)
            mp3_path = VOICES_DIR / clip["filename"]
            self.assertTrue(mp3_path.is_file())
            self.assertEqual(hashlib.md5(mp3_path.read_bytes()).hexdigest(), clip["md5"])

        lists_by_name = {v[0]: v[1] for v in self.stage["lists"].values()}
        self.assertEqual(len(lists_by_name["dialogueAudioIds"]), len(FINAL_CHAPTER_DIALOGUE_LINES))
        self.assertEqual(len(lists_by_name["dialogueTexts"]), len(FINAL_CHAPTER_DIALOGUE_LINES))

    def test_quiz_pledge_guards_no_fallthrough_and_reset_mute(self) -> None:
        var_names = {v[0] for v in self.stage["variables"].values()}
        for req_v in (
            "finalQuizScore",
            "finalQuizIndex",
            "finalQuizCorrectCount",
            "finalQuizAnswerLocked",
            "finalQuizCompleted",
            "pledgeCount",
            "pledgeBrushingDone",
            "pledgeHandwashingDone",
            "pledgeFoodDone",
            "pledgeCompleted",
            "gameCompleted",
        ):
            self.assertIn(req_v, var_names)

        bcasts = set(self.stage["broadcasts"].values())
        for req_b in (
            "FINAL_QUIZ_COMPLETE",
            "PLEDGE_COMPLETE",
            "GAME_COMPLETE",
            "ENABLE_I_PROMISE",
        ):
            self.assertIn(req_b, bcasts)

        # Ensure DIALOGUE_COMPLETE does not chain any Phase 9 or Phase 10 scenes
        gc_blocks = self.sprites_by_name["GameController"]["blocks"]
        dc_hats = [
            bid
            for bid, b in gc_blocks.items()
            if b.get("topLevel")
            and b.get("opcode") == "event_whenbroadcastreceived"
            and b.get("fields", {}).get("BROADCAST_OPTION", [None])[0] == "DIALOGUE_COMPLETE"
        ]

        def collect_strings(bid: str, out: set[str]) -> None:
            blk = gc_blocks.get(bid)
            if not isinstance(blk, dict):
                return
            for v in blk.get("inputs", {}).values():
                if isinstance(v, list) and len(v) >= 2:
                    if isinstance(v[1], str):
                        collect_strings(v[1], out)
                    elif isinstance(v[1], list) and len(v[1]) >= 2:
                        out.add(str(v[1][1]))
            if blk.get("next"):
                collect_strings(blk["next"], out)

        dc_strings: set[str] = set()
        for hat in dc_hats:
            collect_strings(hat, dc_strings)
        for s in ("BG_ReturnHome", "BG_HomeEvening", "BG_HealthyIndia", "BG_LabbyConclude", "BG_FinalQuiz", "BG_Pledge"):
            self.assertNotIn(s, dc_strings)

        # Answer buttons and promise cards use locks
        for opt in ("QuizOptionA", "QuizOptionB", "QuizOptionC"):
            opcodes = {b["opcode"] for b in self.sprites_by_name[opt]["blocks"].values()}
            self.assertIn("event_whenthisspriteclicked", opcodes)
        for sp in ("Aarav", "Labby"):
            opcodes = {b["opcode"] for b in self.sprites_by_name[sp]["blocks"].values()}
            self.assertIn("sound_playuntildone", opcodes)
            self.assertIn("sound_setvolumeto", opcodes)

    def test_final_sb3_packaging_and_all_twelve_baselines_preserved(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            out_path = Path(tmpdir) / "final_test.sb3"
            package_sb3(self.project, out_path)
            with zipfile.ZipFile(out_path, "r") as zf:
                self.assertIsNone(zf.testzip())
                parsed = json.loads(zf.read("project.json").decode("utf-8"))
                self.assertEqual(len(parsed["targets"]), 96)
                names = set(zf.namelist())
                for entry in get_phase10_entries():
                    md5 = self.manifest[entry.dialogue_id]["md5"]
                    self.assertIn(f"{md5}.mp3", names)
            validate_sb3_archive(out_path)

        for path_str, expected in BASELINE_HASHES:
            actual = hashlib.sha256((PROJECT_ROOT / path_str).read_bytes()).hexdigest().upper()
            self.assertEqual(actual, expected, f"Baseline modified: {path_str}")


if __name__ == "__main__":
    unittest.main()
