"""Automated structural, audio-manifest, and baseline tests for Phase 8.2 voiced_v2 build."""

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

from src.assets.voice_generator import VOICES_DIR, get_v2_handzoom_entries, load_voice_manifest
from src.build_healthlab import build_voiced_v2_project
from src.game.story_data import HAND_GERM_V2_DIALOGUE_LINES, VOICED_V2_DIALOGUE_LINES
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
)

EXPECTED_SPEAKERS = (
    "Germ1",
    "Germ2",
    "Aarav",
    "Germ1",
    "Germ2",
    "Aarav",
    "Germ1",
    "Aarav",
    "Mother",
    "Germ2",
    "Aarav",
)


class TestVoicedV2Dialogue(unittest.TestCase):
    """Structural, audio, animation, and transition checks for Phase 8.2 voiced_v2."""

    def setUp(self) -> None:
        self.project = build_voiced_v2_project()
        self.project_dict = self.project.to_dict()
        self.stage = self.project_dict["targets"][0]
        self.sprites_by_name = {t["name"]: t for t in self.project_dict["targets"][1:]}
        self.manifest = load_voice_manifest()

    def test_eleven_handzoom_lines_ordering_speakers_and_manifest(self) -> None:
        self.assertEqual(len(HAND_GERM_V2_DIALOGUE_LINES), 11)
        hz_lines = [line for line in VOICED_V2_DIALOGUE_LINES if line.scene_id == "BG_HandZoom"]
        self.assertEqual(hz_lines, list(HAND_GERM_V2_DIALOGUE_LINES))
        self.assertEqual(tuple(line.speaker for line in hz_lines), EXPECTED_SPEAKERS)
        for line in hz_lines:
            self.assertNotIn("Germ1", line.text)
            self.assertNotIn("Germ2", line.text)

        v2_entries = get_v2_handzoom_entries()
        self.assertEqual(len(v2_entries), 11)
        for entry in v2_entries:
            self.assertIn(entry.dialogue_id, self.manifest)
            clip = self.manifest[entry.dialogue_id]
            self.assertEqual(clip["text"], entry.text)
            self.assertEqual(clip["speaker"], entry.speaker)
            self.assertGreater(clip["duration_sec"], 0.4)
            self.assertGreater(clip["size_bytes"], 256)
            mp3_path = VOICES_DIR / clip["filename"]
            self.assertTrue(mp3_path.is_file())
            self.assertEqual(hashlib.md5(mp3_path.read_bytes()).hexdigest(), clip["md5"])

    def test_voiced_v2_sound_references_mute_and_reactions(self) -> None:
        lists_by_name = {v[0]: v[1] for v in self.stage["lists"].values()}
        self.assertEqual(len(lists_by_name["dialogueAudioIds"]), len(VOICED_V2_DIALOGUE_LINES))
        self.assertEqual(len(lists_by_name["dialogueTexts"]), len(VOICED_V2_DIALOGUE_LINES))

        for sp_name in ("Aarav", "Mother", "Germ1", "Germ2"):
            sounds_by_name = {s["name"]: s for s in self.sprites_by_name[sp_name]["sounds"]}
            opcodes = {b["opcode"] for b in self.sprites_by_name[sp_name]["blocks"].values()}
            self.assertIn("sound_playuntildone", opcodes)
            self.assertIn("sound_setvolumeto", opcodes)
            for entry in get_v2_handzoom_entries():
                if entry.speaker == sp_name:
                    self.assertIn(entry.dialogue_id, sounds_by_name)

    def test_magnification_transition_and_no_premature_handwash(self) -> None:
        bcasts = set(self.stage["broadcasts"].values())
        self.assertIn("MAGNIFY_HANDS_TRANSITION", bcasts)
        self.assertIn("START_AUTO_DIALOGUE", bcasts)
        self.assertIn("HandMagnifyingGlass", self.sprites_by_name)

        ctrl_blocks = self.sprites_by_name["GameController"]["blocks"].values()
        ctrl_opcodes = {b["opcode"] for b in ctrl_blocks}
        self.assertIn("sound_stopallsounds", ctrl_opcodes)
        self.assertIn("data_hidevariable", ctrl_opcodes)

        next_opcodes = {b["opcode"] for b in self.sprites_by_name["NextButton"]["blocks"].values()}
        self.assertNotIn("event_whenthisspriteclicked", next_opcodes)

    def test_voiced_v2_sb3_packaging_and_all_nine_baselines_preserved(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            out_path = Path(tmpdir) / "voiced_v2_test.sb3"
            package_sb3(self.project, out_path)
            with zipfile.ZipFile(out_path, "r") as zf:
                self.assertIsNone(zf.testzip())
                parsed = json.loads(zf.read("project.json").decode("utf-8"))
                self.assertEqual(len(parsed["targets"]), 72)
                names = set(zf.namelist())
                for entry in get_v2_handzoom_entries():
                    md5 = self.manifest[entry.dialogue_id]["md5"]
                    self.assertIn(f"{md5}.mp3", names)
            validate_sb3_archive(out_path)

        for path_str, expected in BASELINE_HASHES:
            actual = hashlib.sha256((PROJECT_ROOT / path_str).read_bytes()).hexdigest().upper()
            self.assertEqual(actual, expected, f"Baseline modified: {path_str}")


if __name__ == "__main__":
    unittest.main()
