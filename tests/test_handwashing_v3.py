"""Automated structural, layering, and baseline tests for Phase 7.2 handwashing_v3 build."""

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

from src.build_healthlab import build_handwashing_v3_project
from src.scratch.packager import package_sb3
from src.scratch.validator import validate_sb3_archive

BASELINE_HASHES = (
    ("dist/healthlab_poc.sb3", "6C2C003B735BF84AB19E9FA64ED9AB3AA62091BCBF150EEC68060D305F8EF9BC"),
    ("dist/healthlab_framework.sb3", "21ED15C5091807CEC36530C1E34486D6021F4C02B0DB80A584A0D562D12EC5E2"),
    ("dist/healthlab_visual.sb3", "B1B176C39DBCACC4ABBA6A6363FA5F7638EBA7A3B1BC2334F7B35B29F3B46E87"),
    ("dist/healthlab_brushing.sb3", "599DEF0FFCB7834EC9DBE16F861E8C6557A65DA3C3519429467EA72509B26937"),
    ("dist/healthlab_handwashing.sb3", "32F5350FA7CCF0A5B2BE1119AFDBDB4F233A510064FC5CE87F31186E3950AA1D"),
    ("dist/healthlab_handwashing_v2.sb3", "070ECEA54EA7477A23B7926F1247A77A813EC5734D80342829B1B158F71D313E"),
)


class TestHandwashingV3(unittest.TestCase):
    """Structural and archive validation for Phase 7.2 breakfast seating & bathroom step stool."""

    def setUp(self) -> None:
        self.project = build_handwashing_v3_project()
        self.project_dict = self.project.to_dict()
        self.sprites_by_name = {t["name"]: t for t in self.project_dict["targets"][1:]}

    def test_stool_and_breakfast_furniture_sprites_exist(self) -> None:
        for name in ("BathroomStepStool", "BreakfastChair", "BreakfastTableForeground", "BreakfastPlate"):
            self.assertIn(name, self.sprites_by_name)
            self.assertGreaterEqual(len(self.sprites_by_name[name]["costumes"]), 1)

        for name in ("BreakfastChair", "BreakfastTableForeground", "BreakfastPlate"):
            opcodes = {b["opcode"] for b in self.sprites_by_name[name]["blocks"].values()}
            self.assertIn("looks_gotofrontback", opcodes)

    def test_aarav_sitting_and_stepping_costumes(self) -> None:
        aarav_costumes = {c["name"] for c in self.sprites_by_name["Aarav"]["costumes"]}
        for req in (
            "aarav_sitting_down",
            "aarav_seated_idle",
            "aarav_seated_reaching",
            "aarav_seated_eating_1",
            "aarav_seated_eating_2",
            "aarav_seated_happy",
            "aarav_standing_up",
            "aarav_step_up_1",
            "aarav_step_up_2",
            "aarav_standing_on_stool",
            "aarav_facing_mirror_elevated",
            "aarav_step_down_1",
            "aarav_step_down_2",
        ):
            self.assertIn(req, aarav_costumes)

    def test_v3_sb3_packaging_and_all_six_baselines_preserved(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            out_path = Path(tmpdir) / "handwashing_v3_test.sb3"
            package_sb3(self.project, out_path)
            with zipfile.ZipFile(out_path, "r") as zf:
                self.assertIsNone(zf.testzip())
                parsed = json.loads(zf.read("project.json").decode("utf-8"))
                self.assertEqual(len(parsed["targets"]), 46)
            validate_sb3_archive(out_path)

        for path_str, expected in BASELINE_HASHES:
            actual = hashlib.sha256((PROJECT_ROOT / path_str).read_bytes()).hexdigest().upper()
            self.assertEqual(actual, expected, f"Baseline modified: {path_str}")


if __name__ == "__main__":
    unittest.main(verbosity=2)
