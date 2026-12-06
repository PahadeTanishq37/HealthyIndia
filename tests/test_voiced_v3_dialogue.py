"""Automated structural, guard, regression, and baseline tests for Phase 8.3 voiced_v3 build."""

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

from src.assets.voice_generator import VOICES_DIR, get_v2_handzoom_entries, get_v3_classroom_entries, load_voice_manifest
from src.build_healthlab import build_dialogue_debug_project, build_voiced_v3_project
from src.game.story_data import CLASSROOM_V3_DIALOGUE_LINES, HAND_GERM_V2_DIALOGUE_LINES, VOICED_V3_DIALOGUE_LINES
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
)

EXPECTED_CLASSROOM_SPEAKERS = (
    "Teacher",
    "Students",
    "Teacher",
    "Aarav",
    "Teacher",
    "Teacher",
    "Aarav",
    "Teacher",
    "Teacher",
    "Students",
    "Teacher",
    "Teacher",
    "Aarav",
    "Teacher",
)


class TestVoicedV3Dialogue(unittest.TestCase):
    """Structural, AST-regression, guard, and audio tests for Phase 8.3."""

    def setUp(self) -> None:
        self.project = build_voiced_v3_project()
        self.project_dict = self.project.to_dict()
        self.stage = self.project_dict["targets"][0]
        self.sprites_by_name = {t["name"]: t for t in self.project_dict["targets"][1:]}
        self.manifest = load_voice_manifest()

    def test_handzoom_11_and_classroom_14_records_and_manifest(self) -> None:
        hz_lines = [l for l in VOICED_V3_DIALOGUE_LINES if l.scene_id == "BG_HandZoom"]
        cr_lines = [l for l in VOICED_V3_DIALOGUE_LINES if l.scene_id == "BG_Classroom"]
        cr_ret_lines = [l for l in VOICED_V3_DIALOGUE_LINES if l.scene_id == "BG_Classroom_Return"]

        self.assertEqual(hz_lines, list(HAND_GERM_V2_DIALOGUE_LINES))
        self.assertEqual(len(cr_lines), 14)
        self.assertEqual(cr_lines, list(CLASSROOM_V3_DIALOGUE_LINES))
        self.assertEqual(tuple(l.speaker for l in cr_lines), EXPECTED_CLASSROOM_SPEAKERS)
        self.assertEqual(len(cr_ret_lines), 5)

        for entry in (*get_v2_handzoom_entries(), *get_v3_classroom_entries()):
            self.assertIn(entry.dialogue_id, self.manifest)
            clip = self.manifest[entry.dialogue_id]
            self.assertEqual(clip["text"], entry.text)
            self.assertEqual(clip["speaker"], entry.speaker)
            self.assertGreater(clip["duration_sec"], 0.4)
            mp3_path = VOICES_DIR / clip["filename"]
            self.assertTrue(mp3_path.is_file())
            self.assertEqual(hashlib.md5(mp3_path.read_bytes()).hexdigest(), clip["md5"])

    def test_no_dialogue_complete_fallthrough_regression(self) -> None:
        """Regression test: DIALOGUE_COMPLETE must not chain BG_HandZoom or BG_Classroom transitions."""
        gc_blocks = self.sprites_by_name["GameController"]["blocks"]
        dc_hats = [
            bid
            for bid, b in gc_blocks.items()
            if b.get("topLevel")
            and b.get("opcode") == "event_whenbroadcastreceived"
            and b.get("fields", {}).get("BROADCAST_OPTION", [None])[0] == "DIALOGUE_COMPLETE"
        ]
        self.assertEqual(len(dc_hats), 3)

        # Collect all literal string operands inside all DIALOGUE_COMPLETE scripts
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

        # Neither BG_Handwash nor BG_FoodChallenge may be reachable from generic DIALOGUE_COMPLETE
        self.assertNotIn("BG_Handwash", dc_strings)
        self.assertNotIn("BG_FoodChallenge", dc_strings)

    def test_explicit_scene_completion_guards_and_dedicated_broadcasts(self) -> None:
        bcasts = set(self.stage["broadcasts"].values())
        self.assertIn("HAND_GERM_DIALOGUE_COMPLETE", bcasts)
        self.assertIn("CLASSROOM_INTRO_COMPLETE", bcasts)
        self.assertIn("UPDATE_BLACKBOARD_DETECTIVES", bcasts)

        var_names = {v[0] for v in self.stage["variables"].values()}
        for req in (
            "activeDialogueScene",
            "dialogueSessionId",
            "handGermDialogueStarted",
            "handGermDialogueCompleted",
            "handGermLinesFinished",
            "handwashStarted",
            "classroomIntroStarted",
            "classroomIntroCompleted",
            "classroomLinesFinished",
            "foodChallengeStarted",
        ):
            self.assertIn(req, var_names)

        gc_blocks = self.sprites_by_name["GameController"]["blocks"]
        hat_bcasts = {
            b.get("fields", {}).get("BROADCAST_OPTION", [None])[0]
            for b in gc_blocks.values()
            if b.get("topLevel") and b.get("opcode") == "event_whenbroadcastreceived"
        }
        self.assertIn("HAND_GERM_DIALOGUE_COMPLETE", hat_bcasts)
        self.assertIn("CLASSROOM_INTRO_COMPLETE", hat_bcasts)

    def test_classroom_blackboard_sounds_mute_and_clean_release(self) -> None:
        self.assertIn("ClassroomBlackboard", self.sprites_by_name)
        bb_costumes = {c["name"] for c in self.sprites_by_name["ClassroomBlackboard"]["costumes"]}
        self.assertEqual(bb_costumes, {"board_food_safety", "board_detectives"})

        for sp_name in ("Aarav", "Mother", "Teacher", "Germ1", "Germ2", "Classmate1"):
            opcodes = {b["opcode"] for b in self.sprites_by_name[sp_name]["blocks"].values()}
            self.assertIn("sound_playuntildone", opcodes)
            self.assertIn("sound_setvolumeto", opcodes)

        # Release build must NOT expose debugDialogueEvents list
        list_names = {v[0] for v in self.stage["lists"].values()}
        self.assertNotIn("debugDialogueEvents", list_names)

        # Debug build MUST expose debugDialogueEvents list
        dbg = build_dialogue_debug_project().to_dict()
        dbg_lists = {v[0] for v in dbg["targets"][0]["lists"].values()}
        self.assertIn("debugDialogueEvents", dbg_lists)

    def test_voiced_v3_sb3_packaging_and_all_ten_baselines_preserved(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            out_path = Path(tmpdir) / "voiced_v3_test.sb3"
            package_sb3(self.project, out_path)
            with zipfile.ZipFile(out_path, "r") as zf:
                self.assertIsNone(zf.testzip())
                parsed = json.loads(zf.read("project.json").decode("utf-8"))
                self.assertEqual(len(parsed["targets"]), 73)
                names = set(zf.namelist())
                for entry in (*get_v2_handzoom_entries(), *get_v3_classroom_entries()):
                    md5 = self.manifest[entry.dialogue_id]["md5"]
                    self.assertIn(f"{md5}.mp3", names)
            validate_sb3_archive(out_path)

        for path_str, expected in BASELINE_HASHES:
            actual = hashlib.sha256((PROJECT_ROOT / path_str).read_bytes()).hexdigest().upper()
            self.assertEqual(actual, expected, f"Baseline modified: {path_str}")


if __name__ == "__main__":
    unittest.main()
