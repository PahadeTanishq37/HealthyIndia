"""Automated structural, asset, and state-safety tests for Phase 7.1 handwashing_v2 build."""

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

from src.build_healthlab import build_handwashing_v2_project
from src.scratch.packager import package_sb3
from src.scratch.validator import validate_sb3_archive

BASELINE_HASHES = (
    ("dist/healthlab_poc.sb3", "6C2C003B735BF84AB19E9FA64ED9AB3AA62091BCBF150EEC68060D305F8EF9BC"),
    ("dist/healthlab_framework.sb3", "21ED15C5091807CEC36530C1E34486D6021F4C02B0DB80A584A0D562D12EC5E2"),
    ("dist/healthlab_visual.sb3", "B1B176C39DBCACC4ABBA6A6363FA5F7638EBA7A3B1BC2334F7B35B29F3B46E87"),
    ("dist/healthlab_brushing.sb3", "599DEF0FFCB7834EC9DBE16F861E8C6557A65DA3C3519429467EA72509B26937"),
    ("dist/healthlab_handwashing.sb3", "32F5350FA7CCF0A5B2BE1119AFDBDB4F233A510064FC5CE87F31186E3950AA1D"),
)


class TestHandwashingV2(unittest.TestCase):
    """Structural and archive validation for Phase 7.1 simplified handwashing & germ dialogue."""

    def setUp(self) -> None:
        self.project = build_handwashing_v2_project()
        self.project_dict = self.project.to_dict()
        self.stage = self.project_dict["targets"][0]
        self.sprites_by_name = {t["name"]: t for t in self.project_dict["targets"][1:]}

    def test_dual_germ_dialogue_in_handzoom(self) -> None:
        lists_by_name = {v[0]: v[1] for v in self.stage["lists"].values()}
        scenes = lists_by_name["dialogueScenes"]
        speakers = lists_by_name["dialogueSpeakers"]
        hz_speakers = [sp for sc, sp in zip(scenes, speakers) if sc == "BG_HandZoom"]
        self.assertIn("Germ1", hz_speakers)
        self.assertIn("Germ2", hz_speakers)
        self.assertIn("Aarav", hz_speakers)
        self.assertIn("Mother", hz_speakers)
        self.assertEqual(len(hz_speakers), 8)

        for g_name in ("Germ1", "Germ2"):
            opcodes = {b["opcode"] for b in self.sprites_by_name[g_name]["blocks"].values()}
            self.assertIn("event_whenbroadcastreceived", opcodes)
            self.assertIn("looks_say", opcodes)

    def test_five_manual_scrub_zones_removed(self) -> None:
        for removed in ("ZonePalms", "ZoneBacks", "ZoneBetween", "ZoneThumbs", "ZoneFingertips"):
            self.assertNotIn(removed, self.sprites_by_name)

    def test_automatic_scrubbing_and_rinsing_structures(self) -> None:
        for prefix, sprite_name in (("lhand", "LeftHand"), ("rhand", "RightHand")):
            costumes = {c["name"] for c in self.sprites_by_name[sprite_name]["costumes"]}
            for tech in ("palms", "backs", "between", "thumbs", "tips"):
                self.assertIn(f"{prefix}_{tech}", costumes)
            opcodes = {b["opcode"] for b in self.sprites_by_name[sprite_name]["blocks"].values()}
            self.assertIn("motion_glidesecstoxy", opcodes)
            self.assertIn("motion_changeyby", opcodes)

        soap_opcodes = {b["opcode"] for b in self.sprites_by_name["SoapDispenser"]["blocks"].values()}
        self.assertIn("event_broadcast", soap_opcodes)
        self.assertIn("event_broadcastandwait", soap_opcodes)

        towel_opcodes = {b["opcode"] for b in self.sprites_by_name["CleanTowel"]["blocks"].values()}
        self.assertIn("control_if_else", towel_opcodes)
        self.assertIn("data_changevariableby", towel_opcodes)

    def test_hidden_monitors_and_explicit_hide_blocks(self) -> None:
        for monitor in self.project_dict["monitors"]:
            self.assertFalse(monitor["visible"])

        ctrl_opcodes = {b["opcode"] for b in self.sprites_by_name["GameController"]["blocks"].values()}
        self.assertIn("data_hidevariable", ctrl_opcodes)

    def test_v2_sb3_packaging_and_all_five_baselines_preserved(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            out_path = Path(tmpdir) / "handwashing_v2_test.sb3"
            package_sb3(self.project, out_path)
            with zipfile.ZipFile(out_path, "r") as zf:
                self.assertIsNone(zf.testzip())
                parsed = json.loads(zf.read("project.json").decode("utf-8"))
                self.assertEqual(len(parsed["targets"]), 42)
            validate_sb3_archive(out_path)

        for path_str, expected in BASELINE_HASHES:
            actual = hashlib.sha256((PROJECT_ROOT / path_str).read_bytes()).hexdigest().upper()
            self.assertEqual(actual, expected, f"Baseline modified: {path_str}")


if __name__ == "__main__":
    unittest.main(verbosity=2)
