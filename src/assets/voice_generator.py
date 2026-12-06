"""Voiceover generation, caching, and manifest management using edge-tts."""

from __future__ import annotations

import asyncio
import hashlib
import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from src.game.constants import SPEAKER_GERM
from src.game.story_data import (
    CLASSROOM_V3_DIALOGUE_LINES,
    DialogueLine,
    FINAL_QUIZ_DEFS,
    HAND_GERM_V2_DIALOGUE_LINES,
    HOME_EVENING_DIALOGUE_LINES,
    LABBY_CONCLUDE_DIALOGUE_LINES,
    LABBY_QUIZ_INTRO_LINES,
    RETURN_HOME_DIALOGUE_LINES,
    SCHOOL_DIALOGUE_LINES,
)

VOICES_DIR = Path(__file__).resolve().parent / "voices"
PROFILES_PATH = VOICES_DIR / "voice_profiles.json"
MANIFEST_PATH = VOICES_DIR / "voice_manifest.json"


@dataclass(frozen=True)
class VoiceEntry:
    """Represents one spoken line requiring a voiceover clip."""

    dialogue_id: str
    speaker: str
    text: str
    scene_tag: str


# Hardcoded / activity-specific spoken lines outside SCHOOL_DIALOGUE_LINES
ACTIVITY_SPOKEN_LINES: tuple[VoiceEntry, ...] = (
    VoiceEntry("VO_AARAV_BATH_CHECK", "Aarav", "Let me check my teeth!", "BG_Bathroom"),
    VoiceEntry("VO_AARAV_BRUSH_PROMPT", "Aarav", "Brush Away the Germs! Choose the right items to brush my teeth.", "BG_Bathroom"),
    VoiceEntry("VO_ITEM_TOOTHBRUSH", "Aarav", "Great! A toothbrush sweeps away plaque!", "BG_Bathroom"),
    VoiceEntry("VO_ITEM_TOOTHPASTE", "Aarav", "Awesome! Fluoride toothpaste protects teeth!", "BG_Bathroom"),
    VoiceEntry("VO_ITEM_SOAP", "Aarav", "That's for washing hands, not teeth! Try again!", "BG_Bathroom"),
    VoiceEntry("VO_ITEM_TOWEL", "Aarav", "We use a towel to dry off! Choose brushing items!", "BG_Bathroom"),
    VoiceEntry("VO_AARAV_BRUSH_START", "Aarav", "Hold and move the toothbrush over all four tooth areas!", "BG_Bathroom"),
    VoiceEntry("VO_GERM1_BRUSH_REACT", "Germ1", "Oh no! The toothbrush!", "BG_Bathroom"),
    VoiceEntry("VO_AARAV_BRUSH_DONE", "Aarav", "My teeth feel fresh and clean!", "BG_Bathroom"),
    VoiceEntry("VO_AARAV_EATING_DONE", "Aarav", "Yum! That was a healthy breakfast!", "BG_Breakfast_Return"),
    VoiceEntry("VO_MOTHER_SCHOOL_BYE", "Mother", "It's time for school! Have a great day!", "BG_Breakfast_Return"),
    VoiceEntry("VO_AARAV_SCHOOL_BYE", "Aarav", "I'm in my school uniform and ready! Bye, Mom!", "BG_Breakfast_Return"),
    VoiceEntry("VO_HW_NEED_TAP", "Aarav", "First, click the tap to wet your hands!", "BG_Handwash"),
    VoiceEntry("VO_HW_NEED_WASH", "Aarav", "Wash and rinse your hands before drying!", "BG_Handwash"),
    VoiceEntry("VO_GERM1_FOOD_FEEDBACK", "Germ1", "Uh-oh! Our hiding place was discovered!", "BG_FoodChallenge"),
    VoiceEntry("VO_AARAV_FOOD_DONE", "Aarav", "Great work! Let's see our total score!", "BG_FoodChallenge"),
    VoiceEntry("VO_TEACHER_BYE", "Teacher", "Have a safe trip home, Aarav!", "BG_Classroom_Return"),
    VoiceEntry("VO_AARAV_HOME_BYE", "Aarav", "Bye, Ma'am! See you tomorrow!", "BG_Classroom_Return"),
    VoiceEntry("VO_LABBY_SAMPLE_001", "Labby", "Well done, Health Hero!", "Future"),
)


def get_story_dialogue_entries(
    dialogue_lines: tuple[DialogueLine, ...] = SCHOOL_DIALOGUE_LINES,
    handzoom_tag: str = "HANDZOOM",
    classroom_tag: str = "CLASSROOM",
    labby_tag: str = "LABBYCONCLUDE",
) -> list[VoiceEntry]:
    """Return VoiceEntry records for every line in dialogue_lines in exact order."""
    counts: dict[str, int] = {}
    entries: list[VoiceEntry] = []
    for line in dialogue_lines:
        raw_tag = line.scene_id.replace("BG_", "").upper()
        if line.scene_id == "BG_HandZoom":
            tag = handzoom_tag
        elif line.scene_id == "BG_Classroom":
            tag = classroom_tag
        elif line.scene_id == "BG_LabbyConclude":
            tag = labby_tag
        else:
            tag = raw_tag
        counts[tag] = counts.get(tag, 0) + 1
        speaker = "Germ1" if line.speaker == SPEAKER_GERM else line.speaker
        did = f"VO_{speaker.upper()}_{tag}_{counts[tag]:03d}"
        entries.append(VoiceEntry(dialogue_id=did, speaker=speaker, text=line.text, scene_tag=line.scene_id))
    return entries


def get_v2_handzoom_entries() -> list[VoiceEntry]:
    """Return VoiceEntry records for the 11 Phase 8.2 BG_HandZoom dialogue lines."""
    return [
        VoiceEntry(
            dialogue_id=f"VO_{('Germ1' if line.speaker == SPEAKER_GERM else line.speaker).upper()}_HANDZOOM_V2_{idx:03d}",
            speaker="Germ1" if line.speaker == SPEAKER_GERM else line.speaker,
            text=line.text,
            scene_tag=line.scene_id,
        )
        for idx, line in enumerate(HAND_GERM_V2_DIALOGUE_LINES, start=1)
    ]


def get_v3_classroom_entries() -> list[VoiceEntry]:
    """Return VoiceEntry records for the 14 Phase 8.3 BG_Classroom dialogue lines."""
    return [
        VoiceEntry(
            dialogue_id=f"VO_{('Germ1' if line.speaker == SPEAKER_GERM else line.speaker).upper()}_CLASSROOM_V3_{idx:03d}",
            speaker="Germ1" if line.speaker == SPEAKER_GERM else line.speaker,
            text=line.text,
            scene_tag=line.scene_id,
        )
        for idx, line in enumerate(CLASSROOM_V3_DIALOGUE_LINES, start=1)
    ]


def get_home_chapter_entries() -> list[VoiceEntry]:
    """Return VoiceEntry records for the 25 Phase 9 evening home, montage & Labby lines."""
    return get_story_dialogue_entries(
        (
            *RETURN_HOME_DIALOGUE_LINES,
            *HOME_EVENING_DIALOGUE_LINES,
            *LABBY_CONCLUDE_DIALOGUE_LINES,
        )
    )


def get_phase10_entries() -> list[VoiceEntry]:
    """Return VoiceEntry records for all 26 Phase 10 quiz, pledge, and closing lines."""
    entries: list[VoiceEntry] = [
        VoiceEntry(
            dialogue_id=f"VO_{line.speaker.upper()}_QUIZ_INTRO_{idx:03d}",
            speaker=line.speaker,
            text=line.text,
            scene_tag="BG_LabbyConclude",
        )
        for idx, line in enumerate(LABBY_QUIZ_INTRO_LINES, start=1)
    ]
    for q in FINAL_QUIZ_DEFS:
        entries.append(VoiceEntry(f"VO_QUIZ_Q{q.q_id}", "Labby", q.question, "BG_FinalQuiz"))
        entries.append(VoiceEntry(f"VO_QUIZ_FB{q.q_id}", "Labby", q.feedback, "BG_FinalQuiz"))
    entries.extend(
        [
            VoiceEntry("VO_QUIZ_CORRECT", "Labby", "Excellent work!", "BG_FinalQuiz"),
            VoiceEntry("VO_QUIZ_TRY_AGAIN", "Labby", "Good try! Here's what to remember.", "BG_FinalQuiz"),
            VoiceEntry("VO_PLEDGE_INTRO_001", "Labby", "Well done! You've completed your final challenge.", "BG_FinalQuiz"),
            VoiceEntry(
                "VO_PLEDGE_INTRO_002",
                "Labby",
                "Remember, a true Health Hero doesn't just learn healthy habits. A true Health Hero practises them every day.",
                "BG_FinalQuiz",
            ),
            VoiceEntry("VO_PLEDGE_INTRO_003", "Aarav", "I promise to follow these healthy habits. Will you join me?", "BG_FinalQuiz"),
            VoiceEntry("VO_PLEDGE_PROMISE_1", "Aarav", "I promise to brush my teeth twice a day.", "BG_Pledge"),
            VoiceEntry("VO_PLEDGE_PROMISE_2", "Aarav", "I promise to wash my hands with soap before eating.", "BG_Pledge"),
            VoiceEntry(
                "VO_PLEDGE_PROMISE_3",
                "Aarav",
                "I promise to follow safe food habits and keep my surroundings clean.",
                "BG_Pledge",
            ),
            VoiceEntry("VO_CLOSING_001", "Aarav", "I am a Health Hero!", "BG_Pledge"),
            VoiceEntry(
                "VO_CLOSING_002",
                "Labby",
                "Remember, healthy habits help protect you, your family and everyone around you.",
                "BG_Pledge",
            ),
            VoiceEntry("VO_CLOSING_003", "Aarav", "Together, let's build a healthier India!", "BG_Pledge"),
        ]
    )
    return entries


def get_all_dialogue_entries(
    include_v2_handzoom: bool = False,
    include_v3_classroom: bool = False,
    include_home_chapter: bool = False,
    include_phase10: bool = False,
) -> list[VoiceEntry]:
    """Return the complete inventory of all spoken lines in HEALTHLAB."""
    base = [*get_story_dialogue_entries(), *ACTIVITY_SPOKEN_LINES]
    if include_v2_handzoom:
        base.extend(get_v2_handzoom_entries())
    if include_v3_classroom:
        base.extend(get_v3_classroom_entries())
    if include_home_chapter:
        base.extend(get_home_chapter_entries())
    if include_phase10:
        base.extend(get_phase10_entries())
    return base


def _estimate_mp3_duration_seconds(mp3_bytes: bytes) -> float:
    """Estimate MP3 duration in seconds from file size at Edge TTS 48 kbps CBR."""
    # Edge TTS outputs 24 kHz mono MP3 at ~48 kbps (6000 bytes/sec).
    return round(max(0.4, len(mp3_bytes) / 6000.0), 2)


async def _synthesize_one(
    entry: VoiceEntry,
    profile: dict[str, Any],
    out_path: Path,
) -> dict[str, Any]:
    import edge_tts

    communicate = edge_tts.Communicate(
        entry.text,
        voice=profile["voice"],
        rate=profile.get("rate", "+0%"),
        pitch=profile.get("pitch", "+0Hz"),
    )
    out_path.parent.mkdir(parents=True, exist_ok=True)
    await communicate.save(str(out_path))
    raw = out_path.read_bytes()
    if len(raw) < 256:
        raise RuntimeError(f"Generated audio too small for {entry.dialogue_id}: {len(raw)} bytes")

    dur = _estimate_mp3_duration_seconds(raw)
    return {
        "dialogue_id": entry.dialogue_id,
        "speaker": entry.speaker,
        "scene_tag": entry.scene_tag,
        "text": entry.text,
        "voice_profile": profile["voice"],
        "rate": profile.get("rate", "+0%"),
        "pitch": profile.get("pitch", "+0Hz"),
        "filename": str(out_path.relative_to(VOICES_DIR)).replace("\\", "/"),
        "duration_sec": dur,
        "format": "mp3",
        "sample_rate": 24000,
        "md5": hashlib.md5(raw).hexdigest(),
        "size_bytes": len(raw),
        "method": "edge-tts",
    }


async def generate_all_voices(force: bool = False) -> list[dict[str, Any]]:
    """Generate and cache all missing or changed voiceover MP3 clips and write voice_manifest.json."""
    profiles: dict[str, Any] = json.loads(PROFILES_PATH.read_text(encoding="utf-8"))
    existing_by_id: dict[str, dict[str, Any]] = {}
    existing_by_sig: dict[tuple[str, str, str, str, str], dict[str, Any]] = {}
    if MANIFEST_PATH.is_file() and not force:
        old_manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
        for item in old_manifest.get("clips", []):
            existing_by_id[item["dialogue_id"]] = item
            sig = (
                item.get("speaker", ""),
                item.get("text", ""),
                item.get("voice_profile", ""),
                item.get("rate", "+0%"),
                item.get("pitch", "+0Hz"),
            )
            existing_by_sig[sig] = item

    entries = get_all_dialogue_entries(
        include_v2_handzoom=True,
        include_v3_classroom=True,
        include_home_chapter=True,
        include_phase10=True,
    )
    manifest_clips: list[dict[str, Any]] = []
    sem = asyncio.Semaphore(4)

    async def process(entry: VoiceEntry) -> dict[str, Any]:
        profile = profiles[entry.speaker]
        out_path = VOICES_DIR / profile["subdir"] / f"{entry.dialogue_id}.mp3"
        prev = existing_by_id.get(entry.dialogue_id)
        if (
            not force
            and prev is not None
            and prev.get("text") == entry.text
            and prev.get("voice_profile") == profile["voice"]
            and prev.get("rate") == profile.get("rate", "+0%")
            and prev.get("pitch") == profile.get("pitch", "+0Hz")
            and out_path.is_file()
        ):
            return prev

        sig = (
            entry.speaker,
            entry.text,
            profile["voice"],
            profile.get("rate", "+0%"),
            profile.get("pitch", "+0Hz"),
        )
        matched = None if force else existing_by_sig.get(sig)
        if matched is not None:
            src_path = VOICES_DIR / matched["filename"]
            if src_path.is_file():
                out_path.parent.mkdir(parents=True, exist_ok=True)
                raw = src_path.read_bytes()
                out_path.write_bytes(raw)
                return {
                    **matched,
                    "dialogue_id": entry.dialogue_id,
                    "scene_tag": entry.scene_tag,
                    "filename": str(out_path.relative_to(VOICES_DIR)).replace("\\", "/"),
                }

        async with sem:
            return await _synthesize_one(entry, profile, out_path)

    manifest_clips = list(await asyncio.gather(*(process(e) for e in entries)))
    manifest = {
        "generator": "edge-tts",
        "total_clips": len(manifest_clips),
        "total_duration_sec": round(sum(c["duration_sec"] for c in manifest_clips), 2),
        "total_bytes": sum(c["size_bytes"] for c in manifest_clips),
        "clips": manifest_clips,
    }
    MANIFEST_PATH.write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
    return manifest_clips


def load_voice_manifest() -> dict[str, dict[str, Any]]:
    """Load voice_manifest.json keyed by dialogue_id."""
    if not MANIFEST_PATH.is_file():
        raise FileNotFoundError(f"Missing voice manifest: {MANIFEST_PATH}")
    data = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    return {clip["dialogue_id"]: clip for clip in data["clips"]}


if __name__ == "__main__":
    clips = asyncio.run(generate_all_voices())
    print(f"Generated/verified {len(clips)} voice clips -> {MANIFEST_PATH}")
