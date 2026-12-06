"""Automated structural, animation, and asset validation tests for Phase 6 visual build."""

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

from src.build_healthlab import build_visual_project
from src.scratch.packager import package_sb3
from src.scratch.validator import validate_sb3_archive

POC_SHA256 = "6C2C003B735BF84AB19E9FA64ED9AB3AA62091BCBF150EEC68060D305F8EF9BC"
FRAMEWORK_SHA256 = "21ED15C5091807CEC36530C1E34486D6021F4C02B0DB80A584A0D562D12EC5E2"


class TestVisualBuild(unittest.TestCase):
    """Validates Phase 6 visual assets, animations, audio, and baseline preservation."""

    def setUp(self) -> None:
        self.project = build_visual_project()
        self.project_dict = self.project.to_dict()
        self.assets_map = self.project.assets.get_all_assets()
        self.stage = self.project_dict["targets"][0]
        self.sprites_by_name = {t["name"]: t for t in self.project_dict["targets"][1:]}

    def test_backdrop_metadata_and_bitmap_resolution(self) -> None:
        self.assertEqual(len(self.stage["costumes"]), 3)
        for bg in self.stage["costumes"]:
            self.assertEqual(bg["dataFormat"], "jpg")
            self.assertEqual(bg["bitmapResolution"], 2)
            self.assertEqual(bg["rotationCenterX"], 480)
            self.assertEqual(bg["rotationCenterY"], 360)

    def test_character_costume_counts_and_alignment(self) -> None:
        self.assertEqual(len(self.sprites_by_name["Aarav"]["costumes"]), 18)
        self.assertEqual(len(self.sprites_by_name["Germ1"]["costumes"]), 7)
        self.assertEqual(len(self.sprites_by_name["Germ2"]["costumes"]), 7)
        self.assertEqual(len(self.sprites_by_name["Labby"]["costumes"]), 4)

        for name in ("Aarav", "Germ1", "Germ2", "Labby"):
            costumes = self.sprites_by_name[name]["costumes"]
            centers = {(c["rotationCenterX"], c["rotationCenterY"]) for c in costumes}
            self.assertEqual(len(centers), 1, f"{name} costumes must share consistent rotation centers.")

    def test_sprite_local_animation_variables_and_loops(self) -> None:
        for name in ("Aarav", "Germ1", "Germ2"):
            sprite = self.sprites_by_name[name]
            var_names = {v[0] for v in sprite["variables"].values()}
            self.assertIn("animState", var_names)
            opcodes = {b["opcode"] for b in sprite["blocks"].values()}
            self.assertIn("control_forever", opcodes)
            self.assertIn("looks_switchcostumeto", opcodes)

    def test_audio_assets_and_mute_control(self) -> None:
        ctrl_sounds = {s["name"] for s in self.sprites_by_name["GameController"]["sounds"]}
        self.assertEqual(
            ctrl_sounds,
            {"snd_click", "snd_transition", "snd_germ_pop", "snd_positive", "snd_morning"},
        )
        self.assertIn("MuteButton", self.sprites_by_name)
        stage_vars = {v[0] for v in self.stage["variables"].values()}
        self.assertIn("audioMuted", stage_vars)

    def test_visual_sb3_packaging_and_baseline_hashes_preserved(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            out_path = Path(tmpdir) / "visual_test.sb3"
            package_sb3(self.project, out_path)
            with zipfile.ZipFile(out_path, "r") as zf:
                self.assertIsNone(zf.testzip())
                parsed = json.loads(zf.read("project.json").decode("utf-8"))
                self.assertEqual(len(parsed["targets"]), 13)
            validate_sb3_archive(out_path)

        poc_path = PROJECT_ROOT / "dist" / "healthlab_poc.sb3"
        fw_path = PROJECT_ROOT / "dist" / "healthlab_framework.sb3"
        self.assertEqual(hashlib.sha256(poc_path.read_bytes()).hexdigest().upper(), POC_SHA256)
        self.assertEqual(hashlib.sha256(fw_path.read_bytes()).hexdigest().upper(), FRAMEWORK_SHA256)


if __name__ == "__main__":
    unittest.main(verbosity=2)
