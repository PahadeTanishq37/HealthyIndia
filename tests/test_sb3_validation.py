"""Automated validation tests for the HEALTHLAB native Scratch 3 (.sb3) builder."""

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

from src.build_healthlab import build_poc_project
from src.scratch.ids import DuplicateIdError, IdRegistry
from src.scratch.packager import package_sb3
from src.scratch.validator import ScratchValidationError, validate_project_dict, validate_sb3_archive


class TestIdRegistry(unittest.TestCase):
    """Tests unique ID generation and collision detection."""

    def test_unique_generation_and_collision_detection(self) -> None:
        ids = IdRegistry()
        id1 = ids.next_id("blk")
        id2 = ids.next_id("blk")
        self.assertNotEqual(id1, id2)
        self.assertTrue(ids.is_used(id1))

        ids.register("custom_1")
        with self.assertRaises(DuplicateIdError):
            ids.register("custom_1")


class TestScratchPocBuilder(unittest.TestCase):
    """Tests project serialization, block relationships, asset integrity, and ZIP packaging."""

    def setUp(self) -> None:
        self.project = build_poc_project()
        self.project_dict = self.project.to_dict()
        self.assets_map = self.project.assets.get_all_assets()

    def test_stage_and_sprite_structure(self) -> None:
        targets = self.project_dict["targets"]
        self.assertEqual(len(targets), 2)
        self.assertTrue(targets[0]["isStage"])
        self.assertEqual(targets[0]["name"], "Stage")
        self.assertFalse(targets[1]["isStage"])
        self.assertEqual(targets[1]["name"], "Aarav")

    def test_block_relationships_and_nested_inputs(self) -> None:
        blocks = self.project_dict["targets"][1]["blocks"]
        top_levels = [bid for bid, b in blocks.items() if b["topLevel"]]
        self.assertEqual(len(top_levels), 3)

        # Verify parent/next symmetry
        for bid, block in blocks.items():
            if block["next"] is not None:
                self.assertEqual(blocks[block["next"]]["parent"], bid)
            if not block["topLevel"]:
                self.assertIn(block["parent"], blocks)

        # Verify nested operator_join inside looks_sayforsecs
        join_blocks = [bid for bid, b in blocks.items() if b["opcode"] == "operator_join"]
        self.assertEqual(len(join_blocks), 1)
        join_id = join_blocks[0]
        join_parent = blocks[join_id]["parent"]
        self.assertEqual(blocks[join_parent]["opcode"], "looks_sayforsecs")
        self.assertEqual(blocks[join_parent]["inputs"]["MESSAGE"][1], join_id)

    def test_variable_and_broadcast_references(self) -> None:
        stage = self.project_dict["targets"][0]
        self.assertEqual(len(stage["variables"]), 1)
        self.assertEqual(len(stage["broadcasts"]), 1)
        var_id = next(iter(stage["variables"]))
        bcast_id = next(iter(stage["broadcasts"]))
        self.assertEqual(stage["variables"][var_id][0], "testScore")
        self.assertEqual(stage["broadcasts"][bcast_id], "POC_TEST")

        # Validator must catch broken variable/broadcast refs
        broken = json.loads(json.dumps(self.project_dict))
        broken["targets"][0]["variables"] = {}
        with self.assertRaises(ScratchValidationError):
            validate_project_dict(broken, self.assets_map)

    def test_asset_md5_and_costume_references(self) -> None:
        for target in self.project_dict["targets"]:
            for costume in target["costumes"]:
                md5ext = costume["md5ext"]
                self.assertIn(md5ext, self.assets_map)
                expected_md5 = hashlib.md5(self.assets_map[md5ext]).hexdigest()
                self.assertEqual(costume["assetId"], expected_md5)

        # Validator must catch missing asset
        with self.assertRaises(ScratchValidationError):
            validate_project_dict(self.project_dict, {})

    def test_sb3_zip_packaging_and_extraction(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            out_path = Path(tmpdir) / "test_poc.sb3"
            package_sb3(self.project, out_path)
            self.assertTrue(out_path.is_file())

            with zipfile.ZipFile(out_path, "r") as zf:
                self.assertIsNone(zf.testzip())
                self.assertIn("project.json", zf.namelist())
                parsed = json.loads(zf.read("project.json").decode("utf-8"))
                self.assertEqual(parsed["meta"]["semver"], "3.0.0")

            validated = validate_sb3_archive(out_path)
            self.assertEqual(len(validated["targets"]), 2)


if __name__ == "__main__":
    unittest.main(verbosity=2)
