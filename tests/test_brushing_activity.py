"""Automated structural, asset, and state-safety tests for Phase 6.1 brushing build."""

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

from src.build_healthlab import build_brushing_project
from src.game.activities.brushing import BRUSHING_VAR_NAMES, ZONE_POSITIONS
from src.game.constants import BRUSHING_BROADCASTS
from src.scratch.packager import package_sb3
from src.scratch.validator import validate_sb3_archive

POC_SHA256 = "6C2C003B735BF84AB19E9FA64ED9AB3AA62091BCBF150EEC68060D305F8EF9BC"
FRAMEWORK_SHA256 = "21ED15C5091807CEC36530C1E34486D6021F4C02B0DB80A584A0D562D12EC5E2"
VISUAL_SHA256 = "B1B176C39DBCACC4ABBA6A6363FA5F7638EBA7A3B1BC2334F7B35B29F3B46E87"


class TestBrushingActivity(unittest.TestCase):
    """Structural and archive validation for Phase 6.1 bathroom & toothbrushing build."""

    def setUp(self) -> None:
        self.project = build_brushing_project()
        self.project_dict = self.project.to_dict()
        self.stage = self.project_dict["targets"][0]
        self.sprites_by_name = {t["name"]: t for t in self.project_dict["targets"][1:]}

    def test_mirror_reflection_and_new_aarav_costumes(self) -> None:
        self.assertIn("MirrorReflection", self.sprites_by_name)
        mirror_costumes = {c["name"] for c in self.sprites_by_name["MirrorReflection"]["costumes"]}
        self.assertEqual(
            mirror_costumes,
            {"mirror_neutral", "mirror_smiling_teeth", "mirror_open_mouth", "mirror_surprised"},
        )

        aarav_costumes = {c["name"] for c in self.sprites_by_name["Aarav"]["costumes"]}
        for req in (
            "aarav_back_view",
            "aarav_facing_mirror",
            "aarav_smiling_teeth",
            "aarav_open_mouth",
            "aarav_examining_teeth",
        ):
            self.assertIn(req, aarav_costumes)

    def test_germ_reveal_and_brushing_broadcasts(self) -> None:
        bcasts = set(self.stage["broadcasts"].values())
        for req in BRUSHING_BROADCASTS:
            self.assertIn(req, bcasts)

    def test_brushing_selection_and_no_duplicate_points_guard(self) -> None:
        for item in ("ItemToothbrush", "ItemToothpaste", "ItemSoap", "ItemTowel"):
            self.assertIn(item, self.sprites_by_name)
            opcodes = {b["opcode"] for b in self.sprites_by_name[item]["blocks"].values()}
            self.assertIn("event_whenthisspriteclicked", opcodes)

        # Correct items guard reward with control_if checking toothbrushSelected / toothpasteSelected == 0
        for item in ("ItemToothbrush", "ItemToothpaste"):
            opcodes = {b["opcode"] for b in self.sprites_by_name[item]["blocks"].values()}
            self.assertIn("control_if", opcodes)
            self.assertIn("data_changevariableby", opcodes)

    def test_brushing_progress_variables_and_sensing_blocks(self) -> None:
        stage_vars = {v[0] for v in self.stage["variables"].values()}
        for vname in BRUSHING_VAR_NAMES:
            self.assertIn(vname, stage_vars)

        brush_blocks = self.sprites_by_name["BrushingToothbrush"]["blocks"].values()
        brush_opcodes = {b["opcode"] for b in brush_blocks}
        self.assertIn("sensing_mousedown", brush_opcodes)
        self.assertIn("sensing_mousex", brush_opcodes)
        self.assertIn("sensing_mousey", brush_opcodes)
        self.assertIn("sensing_touchingobject", brush_opcodes)
        self.assertIn("motion_gotoxy", brush_opcodes)

        for z_name, _, _, _ in ZONE_POSITIONS:
            self.assertIn(z_name, self.sprites_by_name)

    def test_completion_and_continue_to_breakfast_structures(self) -> None:
        for name in ("CompletionCard", "ContinueBreakfastButton", "BreakfastBanner", "BrushSparkle", "BrushProgressBar"):
            self.assertIn(name, self.sprites_by_name)

        cont_opcodes = {b["opcode"] for b in self.sprites_by_name["ContinueBreakfastButton"]["blocks"].values()}
        self.assertIn("event_whenthisspriteclicked", cont_opcodes)
        self.assertIn("event_broadcast", cont_opcodes)

    def test_brushing_sb3_packaging_and_all_baseline_hashes_preserved(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            out_path = Path(tmpdir) / "brushing_test.sb3"
            package_sb3(self.project, out_path)
            with zipfile.ZipFile(out_path, "r") as zf:
                self.assertIsNone(zf.testzip())
                parsed = json.loads(zf.read("project.json").decode("utf-8"))
                self.assertGreaterEqual(len(parsed["targets"]), 20)
            validate_sb3_archive(out_path)

        for path_str, expected in (
            ("dist/healthlab_poc.sb3", POC_SHA256),
            ("dist/healthlab_framework.sb3", FRAMEWORK_SHA256),
            ("dist/healthlab_visual.sb3", VISUAL_SHA256),
        ):
            actual = hashlib.sha256((PROJECT_ROOT / path_str).read_bytes()).hexdigest().upper()
            self.assertEqual(actual, expected, f"Baseline modified: {path_str}")


if __name__ == "__main__":
    unittest.main(verbosity=2)
