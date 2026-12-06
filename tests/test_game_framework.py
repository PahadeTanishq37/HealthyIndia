"""Automated structural and asset validation tests for the Phase 5 HEALTHLAB framework."""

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

from src.build_healthlab import build_framework_project
from src.game.constants import (
    ALL_PLANNED_BROADCASTS,
    ALL_PLANNED_SCENES,
    GLOBAL_VARIABLE_NAMES,
    LIST_DIALOGUE_SCENES,
    LIST_DIALOGUE_SPEAKERS,
    LIST_DIALOGUE_TEXTS,
    VALID_SPEAKERS,
)
from src.game.story_data import DEMO_DIALOGUE_LINES, DEMO_SCENE_DEFS, validate_story_data
from src.scratch.packager import package_sb3
from src.scratch.validator import validate_sb3_archive


class TestGameFramework(unittest.TestCase):
    """Structural and schema validation for the HEALTHLAB scene and dialogue framework."""

    def setUp(self) -> None:
        self.project = build_framework_project()
        self.project_dict = self.project.to_dict()
        self.assets_map = self.project.assets.get_all_assets()
        self.stage = self.project_dict["targets"][0]
        self.sprites_by_name = {t["name"]: t for t in self.project_dict["targets"][1:]}

    def test_scene_definitions_and_uniqueness(self) -> None:
        validate_story_data(DEMO_SCENE_DEFS, DEMO_DIALOGUE_LINES)
        scene_ids = [s.scene_id for s in DEMO_SCENE_DEFS]
        self.assertEqual(len(scene_ids), len(set(scene_ids)))
        backdrop_names = {c["name"] for c in self.stage["costumes"]}
        for scene in DEMO_SCENE_DEFS:
            self.assertIn(scene.backdrop_name, ALL_PLANNED_SCENES)
            self.assertIn(scene.backdrop_name, backdrop_names)

    def test_dialogue_speakers_and_parallel_list_consistency(self) -> None:
        for line in DEMO_DIALOGUE_LINES:
            self.assertIn(line.speaker, VALID_SPEAKERS)
        lists_by_name = {val[0]: val[1] for val in self.stage["lists"].values()}
        self.assertIn(LIST_DIALOGUE_SCENES, lists_by_name)
        self.assertIn(LIST_DIALOGUE_SPEAKERS, lists_by_name)
        self.assertIn(LIST_DIALOGUE_TEXTS, lists_by_name)
        n = len(DEMO_DIALOGUE_LINES)
        self.assertEqual(len(lists_by_name[LIST_DIALOGUE_SCENES]), n)
        self.assertEqual(len(lists_by_name[LIST_DIALOGUE_SPEAKERS]), n)
        self.assertEqual(len(lists_by_name[LIST_DIALOGUE_TEXTS]), n)

    def test_required_global_variables_and_broadcasts_exist(self) -> None:
        var_names = {val[0] for val in self.stage["variables"].values()}
        for req_var in GLOBAL_VARIABLE_NAMES:
            self.assertIn(req_var, var_names)

        bcast_names = set(self.stage["broadcasts"].values())
        for req_bcast in ALL_PLANNED_BROADCASTS:
            self.assertIn(req_bcast, bcast_names)

    def test_navigation_scripts_have_click_and_broadcast_blocks(self) -> None:
        for btn_name in ("StartButton", "NextButton", "RestartButton"):
            self.assertIn(btn_name, self.sprites_by_name)
            blocks = self.sprites_by_name[btn_name]["blocks"]
            opcodes = {b["opcode"] for b in blocks.values()}
            self.assertIn("event_whenthisspriteclicked", opcodes)
            self.assertIn("event_broadcast", opcodes)

    def test_menu_shadow_blocks_for_backdrops_and_costumes(self) -> None:
        stage_blocks = self.stage["blocks"]
        backdrop_menus = [b for b in stage_blocks.values() if b["opcode"] == "looks_backdrops"]
        self.assertGreaterEqual(len(backdrop_menus), 3)
        for menu in backdrop_menus:
            self.assertTrue(menu["shadow"])
            self.assertFalse(menu["topLevel"])
            self.assertIn(menu["parent"], stage_blocks)

        aarav_blocks = self.sprites_by_name["Aarav"]["blocks"]
        costume_menus = [b for b in aarav_blocks.values() if b["opcode"] == "looks_costume"]
        self.assertGreaterEqual(len(costume_menus), 2)
        for menu in costume_menus:
            self.assertTrue(menu["shadow"])
            self.assertFalse(menu["topLevel"])
            self.assertIn(menu["parent"], aarav_blocks)

    def test_nested_condition_and_list_reporter_structures(self) -> None:
        ctrl_blocks = self.sprites_by_name["GameController"]["blocks"]
        opcodes = {b["opcode"] for b in ctrl_blocks.values()}
        self.assertIn("control_if_else", opcodes)
        self.assertIn("control_repeat_until", opcodes)
        self.assertIn("operator_and", opcodes)
        self.assertIn("operator_or", opcodes)
        self.assertIn("data_itemoflist", opcodes)
        self.assertIn("data_lengthoflist", opcodes)

        for bid, block in ctrl_blocks.items():
            if block["next"] is not None:
                self.assertEqual(ctrl_blocks[block["next"]]["parent"], bid)
            if not block["topLevel"]:
                self.assertIn(block["parent"], ctrl_blocks)

    def test_all_sprites_and_backdrops_metadata_and_md5(self) -> None:
        for target in self.project_dict["targets"]:
            self.assertGreaterEqual(len(target["costumes"]), 1)
            for asset in target["costumes"]:
                md5ext = asset["md5ext"]
                self.assertIn(md5ext, self.assets_map)
                self.assertEqual(asset["assetId"], hashlib.md5(self.assets_map[md5ext]).hexdigest())
                self.assertIn("rotationCenterX", asset)
                self.assertIn("rotationCenterY", asset)

    def test_framework_sb3_archive_integrity_and_poc_preserved(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            out_path = Path(tmpdir) / "framework_test.sb3"
            package_sb3(self.project, out_path)
            with zipfile.ZipFile(out_path, "r") as zf:
                self.assertIsNone(zf.testzip())
                parsed = json.loads(zf.read("project.json").decode("utf-8"))
                self.assertEqual(len(parsed["targets"]), 9)
            validate_sb3_archive(out_path)

        poc_path = PROJECT_ROOT / "dist" / "healthlab_poc.sb3"
        self.assertTrue(poc_path.is_file(), "Phase 4 POC dist/healthlab_poc.sb3 must remain intact.")
        validate_sb3_archive(poc_path)


if __name__ == "__main__":
    unittest.main(verbosity=2)
