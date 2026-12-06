"""Automated structural, asset, and state-safety tests for Phase 7 handwashing build."""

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

from src.build_healthlab import build_handwashing_project
from src.game.activities.handwashing import HANDWASH_VAR_NAMES, HW_ZONES
from src.game.constants import HANDWASH_BROADCASTS
from src.scratch.packager import package_sb3
from src.scratch.validator import validate_sb3_archive

POC_SHA256 = "6C2C003B735BF84AB19E9FA64ED9AB3AA62091BCBF150EEC68060D305F8EF9BC"
FRAMEWORK_SHA256 = "21ED15C5091807CEC36530C1E34486D6021F4C02B0DB80A584A0D562D12EC5E2"
VISUAL_SHA256 = "B1B176C39DBCACC4ABBA6A6363FA5F7638EBA7A3B1BC2334F7B35B29F3B46E87"
BRUSHING_SHA256 = "599DEF0FFCB7834EC9DBE16F861E8C6557A65DA3C3519429467EA72509B26937"


class TestHandwashingActivity(unittest.TestCase):
    """Structural and archive validation for Phase 7 Breakfast & Handwashing build."""

    def setUp(self) -> None:
        self.project = build_handwashing_project()
        self.project_dict = self.project.to_dict()
        self.stage = self.project_dict["targets"][0]
        self.sprites_by_name = {t["name"]: t for t in self.project_dict["targets"][1:]}

    def test_six_backdrops_with_bitmap_resolution(self) -> None:
        bg_names = [c["name"] for c in self.stage["costumes"]]
        self.assertEqual(
            bg_names,
            ["BG_Intro", "BG_Bedroom", "BG_Bathroom", "BG_Breakfast", "BG_HandZoom", "BG_Handwash"],
        )
        for bg in self.stage["costumes"]:
            self.assertEqual(bg["bitmapResolution"], 2)

    def test_mother_and_extended_aarav_costumes(self) -> None:
        self.assertIn("Mother", self.sprites_by_name)
        self.assertEqual(len(self.sprites_by_name["Mother"]["costumes"]), 12)
        aarav_costumes = {c["name"] for c in self.sprites_by_name["Aarav"]["costumes"]}
        for req in (
            "aarav_sitting",
            "aarav_reaching_for_food",
            "aarav_eating_1",
            "aarav_eating_2",
            "aarav_showing_hands",
            "aarav_looking_at_hands",
            "aarav_school_uniform_idle",
            "aarav_school_uniform_happy",
            "aarav_school_uniform_walk_1",
            "aarav_school_uniform_walk_4",
        ):
            self.assertIn(req, aarav_costumes)

    def test_breakfast_and_handzoom_dialogue_and_substate(self) -> None:
        lists_by_name = {v[0]: v[1] for v in self.stage["lists"].values()}
        scenes = lists_by_name["dialogueScenes"]
        speakers = lists_by_name["dialogueSpeakers"]
        self.assertIn("BG_Breakfast", scenes)
        self.assertIn("BG_HandZoom", scenes)
        self.assertIn("BG_Breakfast_Return", scenes)
        self.assertIn("Mother", speakers)
        self.assertEqual(len(scenes), len(speakers))

    def test_handwashing_variables_broadcasts_and_scrub_sensing(self) -> None:
        stage_vars = {v[0] for v in self.stage["variables"].values()}
        for vname in HANDWASH_VAR_NAMES:
            self.assertIn(vname, stage_vars)

        bcasts = set(self.stage["broadcasts"].values())
        for bname in HANDWASH_BROADCASTS:
            self.assertIn(bname, bcasts)

        bub_opcodes = {b["opcode"] for b in self.sprites_by_name["SoapBubbles"]["blocks"].values()}
        self.assertIn("sensing_mousedown", bub_opcodes)
        self.assertIn("sensing_mousex", bub_opcodes)
        self.assertIn("sensing_mousey", bub_opcodes)
        self.assertIn("sensing_touchingobject", bub_opcodes)

        for z_name, _, _, _ in HW_ZONES:
            self.assertIn(z_name, self.sprites_by_name)

    def test_water_and_reset_cleanup_structures(self) -> None:
        ctrl_opcodes = {b["opcode"] for b in self.sprites_by_name["GameController"]["blocks"].values()}
        self.assertIn("data_setvariableto", ctrl_opcodes)
        self.assertIn("data_changevariableby", ctrl_opcodes)

        stream_opcodes = {b["opcode"] for b in self.sprites_by_name["WaterStream"]["blocks"].values()}
        self.assertIn("control_forever", stream_opcodes)
        self.assertIn("looks_hide", stream_opcodes)

    def test_handwashing_sb3_packaging_and_all_four_baseline_hashes_preserved(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            out_path = Path(tmpdir) / "handwashing_test.sb3"
            package_sb3(self.project, out_path)
            with zipfile.ZipFile(out_path, "r") as zf:
                self.assertIsNone(zf.testzip())
                parsed = json.loads(zf.read("project.json").decode("utf-8"))
                self.assertGreaterEqual(len(parsed["targets"]), 40)
            validate_sb3_archive(out_path)

        for path_str, expected in (
            ("dist/healthlab_poc.sb3", POC_SHA256),
            ("dist/healthlab_framework.sb3", FRAMEWORK_SHA256),
            ("dist/healthlab_visual.sb3", VISUAL_SHA256),
            ("dist/healthlab_brushing.sb3", BRUSHING_SHA256),
        ):
            actual = hashlib.sha256((PROJECT_ROOT / path_str).read_bytes()).hexdigest().upper()
            self.assertEqual(actual, expected, f"Baseline modified: {path_str}")


if __name__ == "__main__":
    unittest.main(verbosity=2)
