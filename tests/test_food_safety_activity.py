"""Automated structural, asset, and state-safety tests for Phase 8 school & food-safety build."""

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

from src.build_healthlab import build_school_project
from src.game.activities.food_safety import FOOD_SAFETY_VAR_NAMES
from src.game.constants import FOOD_SAFETY_BROADCASTS
from src.game.story_data import FOOD_CASE_DEFS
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
)


class TestFoodSafetyActivity(unittest.TestCase):
    """Structural and archive validation for Phase 8 School & Food Safety Detectives."""

    def setUp(self) -> None:
        self.project = build_school_project()
        self.project_dict = self.project.to_dict()
        self.stage = self.project_dict["targets"][0]
        self.sprites_by_name = {t["name"]: t for t in self.project_dict["targets"][1:]}

    def test_nine_backdrops_and_school_characters(self) -> None:
        bg_names = [c["name"] for c in self.stage["costumes"]]
        self.assertEqual(
            bg_names,
            [
                "BG_Intro",
                "BG_Bedroom",
                "BG_Bathroom",
                "BG_Breakfast",
                "BG_HandZoom",
                "BG_Handwash",
                "BG_School",
                "BG_Classroom",
                "BG_FoodChallenge",
            ],
        )
        self.assertIn("Teacher", self.sprites_by_name)
        self.assertEqual(len(self.sprites_by_name["Teacher"]["costumes"]), 12)
        for cm in ("Classmate1", "Classmate2", "Classmate3"):
            self.assertIn(cm, self.sprites_by_name)
            self.assertEqual(len(self.sprites_by_name[cm]["costumes"]), 5)

        aarav_costumes = {c["name"] for c in self.sprites_by_name["Aarav"]["costumes"]}
        for req in (
            "aarav_school_sitting_down",
            "aarav_school_seated",
            "aarav_school_raising_hand",
            "aarav_school_clapping",
            "aarav_detective_idle",
            "aarav_detective_happy",
        ):
            self.assertIn(req, aarav_costumes)

    def test_classroom_dialogue_and_return_substate(self) -> None:
        lists_by_name = {v[0]: v[1] for v in self.stage["lists"].values()}
        scenes = lists_by_name["dialogueScenes"]
        speakers = lists_by_name["dialogueSpeakers"]
        self.assertIn("BG_School", scenes)
        self.assertIn("BG_Classroom", scenes)
        self.assertIn("BG_Classroom_Return", scenes)
        self.assertIn("Teacher", speakers)
        self.assertIn("Students", speakers)
        self.assertEqual(len(scenes), len(speakers))

    def test_six_food_cases_and_answers_mapping(self) -> None:
        self.assertEqual(len(FOOD_CASE_DEFS), 6)
        self.assertEqual([c.correct_answer for c in FOOD_CASE_DEFS], ["Risky", "Safer", "Risky", "Safer", "Risky", "Safer"])

        lists_by_name = {v[0]: v[1] for v in self.stage["lists"].values()}
        self.assertEqual(lists_by_name["foodCaseAnswers"], ["Risky", "Safer", "Risky", "Safer", "Risky", "Safer"])
        self.assertEqual(lists_by_name["foodCaseStatus"], [0, 0, 0, 0, 0, 0])

        for n in range(1, 7):
            self.assertIn(f"FoodCase{n}", self.sprites_by_name)

    def test_food_safety_variables_broadcasts_and_answer_locks(self) -> None:
        stage_vars = {v[0] for v in self.stage["variables"].values()}
        for vname in FOOD_SAFETY_VAR_NAMES:
            self.assertIn(vname, stage_vars)
        bcasts = set(self.stage["broadcasts"].values())
        for bname in FOOD_SAFETY_BROADCASTS:
            self.assertIn(bname, bcasts)

        for btn in ("SaferPracticeButton", "RiskyPracticeButton"):
            opcodes = {b["opcode"] for b in self.sprites_by_name[btn]["blocks"].values()}
            self.assertIn("control_if", opcodes)
            self.assertIn("event_whenthisspriteclicked", opcodes)

    def test_school_sb3_packaging_and_all_seven_baselines_preserved(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            out_path = Path(tmpdir) / "school_test.sb3"
            package_sb3(self.project, out_path)
            with zipfile.ZipFile(out_path, "r") as zf:
                self.assertIsNone(zf.testzip())
                parsed = json.loads(zf.read("project.json").decode("utf-8"))
                self.assertGreaterEqual(len(parsed["targets"]), 60)
            validate_sb3_archive(out_path)

        for path_str, expected in BASELINE_HASHES:
            actual = hashlib.sha256((PROJECT_ROOT / path_str).read_bytes()).hexdigest().upper()
            self.assertEqual(actual, expected, f"Baseline modified: {path_str}")


if __name__ == "__main__":
    unittest.main(verbosity=2)
