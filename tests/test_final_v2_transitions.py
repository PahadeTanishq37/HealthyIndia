"""Automated regression, transition-graph, uniform, and baseline tests for Phase 10.1."""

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

from src.build_healthlab import build_final_debug_project, build_final_v2_project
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
    ("dist/healthlab_home.sb3", "174AAFE3DD629CB5D43580FC0D2DF16D2F979FFA8B60B722DCEC7251B46E2202"),
    ("dist/healthlab_final.sb3", "B143D9BEF5EB446037430A66F37EB9C92B7745D5E6E9607C3651EB97DA48CE83"),
)


def _walk_gc_start_auto_dialogue(gc_blocks: dict) -> list[tuple[str, dict]]:
    """Return ordered (block_id, block_dict) traversal of START_AUTO_DIALOGUE."""
    hat = next(
        bid
        for bid, b in gc_blocks.items()
        if b.get("topLevel")
        and b.get("opcode") == "event_whenbroadcastreceived"
        and b.get("fields", {}).get("BROADCAST_OPTION", [None])[0] == "START_AUTO_DIALOGUE"
    )
    ordered: list[tuple[str, dict]] = []

    def visit(bid: str | None) -> None:
        while bid:
            b = gc_blocks.get(bid)
            if not isinstance(b, dict):
                break
            ordered.append((bid, b))
            for k in ("SUBSTACK", "SUBSTACK2"):
                sub = b.get("inputs", {}).get(k)
                if isinstance(sub, list) and len(sub) >= 2 and isinstance(sub[1], str):
                    visit(sub[1])
            bid = b.get("next")

    visit(hat)
    return ordered


class TestFinalV2Transitions(unittest.TestCase):
    """Regression & runtime-structure verification for Phase 10.1."""

    def setUp(self) -> None:
        self.project = build_final_v2_project()
        self.project_dict = self.project.to_dict()
        self.stage = self.project_dict["targets"][0]
        self.sprites_by_name = {t["name"]: t for t in self.project_dict["targets"][1:]}

    def test_active_dialogue_scene_not_cleared_before_return_home_check(self) -> None:
        """Regression test: fails on defective healthlab_final.sb3, passes on final_v2."""
        # Confirm defective pattern existed in healthlab_final.sb3
        with zipfile.ZipFile(PROJECT_ROOT / "dist" / "healthlab_final.sb3") as zf:
            old_pj = json.loads(zf.read("project.json"))
        old_gc = next(t["blocks"] for t in old_pj["targets"] if t["name"] == "GameController")
        old_seq = _walk_gc_start_auto_dialogue(old_gc)
        old_clear_idx = next(
            i
            for i, (_, b) in enumerate(old_seq)
            if b["opcode"] == "data_setvariableto"
            and b["fields"]["VARIABLE"][0] == "activeDialogueScene"
            and b["inputs"]["VALUE"][1][1] == ""
            and i > 10
        )
        old_rh_bcast_idx = next(
            i
            for i, (_, b) in enumerate(old_seq)
            if b["opcode"] == "event_broadcast"
            and b["inputs"]["BROADCAST_INPUT"][1][1] == "RETURN_HOME_DIALOGUE_COMPLETE"
        )
        self.assertLess(old_clear_idx, old_rh_bcast_idx, "Expected defective early clear in healthlab_final.sb3")

        # Confirm fixed ordering in final_v2: RETURN_HOME_DIALOGUE_COMPLETE branch clears activeDialogueScene itself
        new_seq = _walk_gc_start_auto_dialogue(self.sprites_by_name["GameController"]["blocks"])
        new_rh_bcast_idx = next(
            i
            for i, (_, b) in enumerate(new_seq)
            if b["opcode"] == "event_broadcast"
            and b["inputs"]["BROADCAST_INPUT"][1][1] == "RETURN_HOME_DIALOGUE_COMPLETE"
        )
        # No activeDialogueScene="" clear should appear immediately before RETURN_HOME_DIALOGUE_COMPLETE
        # other than the ones inside BG_HandZoom / BG_Classroom SUBSTACKs (which are followed by their own broadcasts)
        prev_bcast_idx = max(
            i
            for i, (_, b) in enumerate(new_seq[:new_rh_bcast_idx])
            if b["opcode"] == "event_broadcast"
        )
        clears_between = [
            i
            for i, (_, b) in enumerate(new_seq[prev_bcast_idx + 1 : new_rh_bcast_idx], start=prev_bcast_idx + 1)
            if b["opcode"] == "data_setvariableto"
            and b["fields"]["VARIABLE"][0] == "activeDialogueScene"
            and b["inputs"]["VALUE"][1][1] == ""
        ]
        self.assertEqual(len(clears_between), 1)
        # That single clear is inside the BG_ReturnHome SUBSTACK right before RETURN_HOME_DIALOGUE_COMPLETE
        self.assertEqual(new_seq[clears_between[0] + 1][1]["opcode"], "event_broadcast")

    def test_aarav_uses_school_uniform_costumes_during_return_home(self) -> None:
        aarav = self.sprites_by_name["Aarav"]
        costume_names = {c["name"] for c in aarav["costumes"]}
        self.assertIn("aarav_school_talking_1", costume_names)
        self.assertIn("aarav_school_talking_2", costume_names)
        self.assertIn("aarav_school_happy", costume_names)

        # Verify Aarav's SHOW_DIALOGUE script references aarav_school_talking_1
        menus = [
            b["fields"]["COSTUME"][0]
            for b in aarav["blocks"].values()
            if b["opcode"] == "looks_costume"
        ]
        self.assertIn("aarav_school_talking_1", menus)

    def test_all_completion_senders_and_receivers_connected_and_debug_clean(self) -> None:
        gc_blocks = self.sprites_by_name["GameController"]["blocks"]
        hat_bcasts = {
            b["fields"]["BROADCAST_OPTION"][0]
            for b in gc_blocks.values()
            if b.get("topLevel") and b["opcode"] == "event_whenbroadcastreceived"
        }
        for req in (
            "RETURN_HOME_DIALOGUE_COMPLETE",
            "HOME_CONVERSATION_COMPLETE",
            "HEALTHY_INDIA_COMPLETE",
            "LABBY_CONVERSATION_COMPLETE",
            "FINAL_QUIZ_COMPLETE",
        ):
            self.assertIn(req, hat_bcasts)

        # Release build must have NO debug buttons or debugDialogueEvents list
        for dbg_sp in ("DebugBtnReturnHome", "DebugBtnHomeEvening", "DebugBtnHealthyIndia", "DebugBtnFinalQuiz", "DebugBtnPledge"):
            self.assertNotIn(dbg_sp, self.sprites_by_name)
        self.assertNotIn("debugDialogueEvents", {v[0] for v in self.stage["lists"].values()})

        # Debug build MUST have all 5 quick-test buttons and debugDialogueEvents list
        dbg_dict = build_final_debug_project().to_dict()
        dbg_sprites = {t["name"] for t in dbg_dict["targets"][1:]}
        for dbg_sp in ("DebugBtnReturnHome", "DebugBtnHomeEvening", "DebugBtnHealthyIndia", "DebugBtnFinalQuiz", "DebugBtnPledge"):
            self.assertIn(dbg_sp, dbg_sprites)
        self.assertIn("debugDialogueEvents", {v[0] for v in dbg_dict["targets"][0]["lists"].values()})

    def test_final_v2_sb3_packaging_and_all_thirteen_baselines_preserved(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            out_path = Path(tmpdir) / "final_v2_test.sb3"
            package_sb3(self.project, out_path)
            with zipfile.ZipFile(out_path, "r") as zf:
                self.assertIsNone(zf.testzip())
                parsed = json.loads(zf.read("project.json").decode("utf-8"))
                self.assertEqual(len(parsed["targets"]), 96)
            validate_sb3_archive(out_path)

        for path_str, expected in BASELINE_HASHES:
            actual = hashlib.sha256((PROJECT_ROOT / path_str).read_bytes()).hexdigest().upper()
            self.assertEqual(actual, expected, f"Baseline modified: {path_str}")


if __name__ == "__main__":
    unittest.main()
