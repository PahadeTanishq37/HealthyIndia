"""Automated structural, block-graph, audio, and baseline tests for Phase 9 Home chapter."""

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

from src.assets.voice_generator import VOICES_DIR, get_home_chapter_entries, load_voice_manifest
from src.build_healthlab import build_home_project
from src.game.story_data import (
    HOME_CHAPTER_DIALOGUE_LINES,
    HOME_EVENING_DIALOGUE_LINES,
    LABBY_CONCLUDE_DIALOGUE_LINES,
    RETURN_HOME_DIALOGUE_LINES,
)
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
)


class TestHomeChapter(unittest.TestCase):
    """Structural, block-graph, audio, guard, and baseline tests for Phase 9."""

    def setUp(self) -> None:
        self.project = build_home_project()
        self.project_dict = self.project.to_dict()
        self.stage = self.project_dict["targets"][0]
        self.sprites_by_name = {t["name"]: t for t in self.project_dict["targets"][1:]}
        self.manifest = load_voice_manifest()

    def test_twelve_backdrops_and_home_sprites_and_costumes(self) -> None:
        bg_names = {c["name"] for c in self.stage["costumes"]}
        self.assertEqual(len(self.stage["costumes"]), 12)
        for req_bg in ("BG_ReturnHome", "BG_HomeEvening", "BG_HealthyIndia"):
            self.assertIn(req_bg, bg_names)

        for sp_name in ("HomeFlashbackCard", "HealthyIndiaBanner", "HealthHeroEmblem", "Phase10TransitionCard"):
            self.assertIn(sp_name, self.sprites_by_name)

        fb_costumes = {c["name"] for c in self.sprites_by_name["HomeFlashbackCard"]["costumes"]}
        self.assertEqual(fb_costumes, {"fb_brushing", "fb_handwashing", "fb_food_safety", "fb_cleanliness"})

        aarav_costumes = {c["name"] for c in self.sprites_by_name["Aarav"]["costumes"]}
        for cname in (
            "aarav_school_happy",
            "aarav_backpack_remove",
            "aarav_home_sitting",
            "aarav_home_seated_talking_1",
            "aarav_home_seated_talking_2",
            "aarav_home_excited",
            "aarav_home_thumbs_up",
        ):
            self.assertIn(cname, aarav_costumes)

        mother_costumes = {c["name"] for c in self.sprites_by_name["Mother"]["costumes"]}
        for cname in (
            "mother_welcoming",
            "mother_home_seated",
            "mother_proud",
            "mother_explaining",
            "mother_encouraging",
        ):
            self.assertIn(cname, mother_costumes)

    def test_25_home_dialogue_lines_and_manifest_audio(self) -> None:
        self.assertEqual(len(RETURN_HOME_DIALOGUE_LINES), 3)
        self.assertEqual(len(HOME_EVENING_DIALOGUE_LINES), 16)
        self.assertEqual(len(LABBY_CONCLUDE_DIALOGUE_LINES), 6)

        entries = get_home_chapter_entries()
        self.assertEqual(len(entries), 25)
        for entry in entries:
            self.assertIn(entry.dialogue_id, self.manifest)
            clip = self.manifest[entry.dialogue_id]
            self.assertEqual(clip["text"], entry.text)
            self.assertEqual(clip["speaker"], entry.speaker)
            mp3_path = VOICES_DIR / clip["filename"]
            self.assertTrue(mp3_path.is_file())
            self.assertEqual(hashlib.md5(mp3_path.read_bytes()).hexdigest(), clip["md5"])

        lists_by_name = {v[0]: v[1] for v in self.stage["lists"].values()}
        self.assertEqual(len(lists_by_name["dialogueAudioIds"]), len(HOME_CHAPTER_DIALOGUE_LINES))
        self.assertEqual(len(lists_by_name["dialogueTexts"]), len(HOME_CHAPTER_DIALOGUE_LINES))

    def test_scene_specific_guards_no_fallthrough_and_phase10_ready(self) -> None:
        bcasts = set(self.stage["broadcasts"].values())
        for req_b in (
            "SCENE_HOME",
            "SCENE_PLEDGE",
            "RETURN_HOME_DIALOGUE_COMPLETE",
            "HOME_CONVERSATION_COMPLETE",
            "HEALTHY_INDIA_COMPLETE",
            "LABBY_CONVERSATION_COMPLETE",
            "SHOW_PHASE10_TRANSITION",
        ):
            self.assertIn(req_b, bcasts)

        # Ensure DIALOGUE_COMPLETE does not chain any Phase 9 scenes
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
        for scene_name in ("BG_ReturnHome", "BG_HomeEvening", "BG_HealthyIndia", "BG_LabbyConclude"):
            self.assertNotIn(scene_name, dc_strings)

        # Labby has native sound blocks and mute sync
        labby_opcodes = {b["opcode"] for b in self.sprites_by_name["Labby"]["blocks"].values()}
        self.assertIn("sound_playuntildone", labby_opcodes)
        self.assertIn("sound_setvolumeto", labby_opcodes)

    def test_home_sb3_packaging_and_all_eleven_baselines_preserved(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            out_path = Path(tmpdir) / "home_test.sb3"
            package_sb3(self.project, out_path)
            with zipfile.ZipFile(out_path, "r") as zf:
                self.assertIsNone(zf.testzip())
                parsed = json.loads(zf.read("project.json").decode("utf-8"))
                self.assertEqual(len(parsed["targets"]), 77)
                names = set(zf.namelist())
                for entry in get_home_chapter_entries():
                    md5 = self.manifest[entry.dialogue_id]["md5"]
                    self.assertIn(f"{md5}.mp3", names)
            validate_sb3_archive(out_path)

        for path_str, expected in BASELINE_HASHES:
            actual = hashlib.sha256((PROJECT_ROOT / path_str).read_bytes()).hexdigest().upper()
            self.assertEqual(actual, expected, f"Baseline modified: {path_str}")


if __name__ == "__main__":
    unittest.main()
