# HEALTHLAB — Voiceover & Automatic Cinematic Dialogue System

This document describes the Phase 8.1 voiceover pipeline and native Scratch automatic dialogue system packaged in `dist/healthlab_voiced.sb3`.

---

## 1. Speech Generation Method & Dependency

- **Generator:** Microsoft Edge Neural Text-to-Speech via `edge-tts` (`7.4.2`, installed inside `.venv` only).
- **Audio Format:** `24000 Hz` mono `.mp3`, natively supported by Scratch 3 (`dataFormat: "mp3"`) and packaged directly inside the `.sb3` ZIP archive. No live TTS API or external audio URLs are used at runtime.

---

## 2. Character Voice Profiles (`src/assets/voices/voice_profiles.json`)

| Character | Voice | Rate / Pitch | Role |
| :--- | :--- | :--- | :--- |
| **Aarav** | `en-US-AnaNeural` | `+4%` / `+0Hz` | Youthful, energetic boy |
| **Mother** | `en-IN-NeerjaNeural` | `-4%` / `+0Hz` | Warm, gentle Indian English mother |
| **Teacher** | `en-GB-SoniaNeural` | `+0%` / `-2Hz` | Clear, confident classroom teacher |
| **Germ1** | `en-US-GuyNeural` | `+12%` / `+28Hz` | Higher-pitched playful green germ (unnamed in UI) |
| **Germ2** | `en-GB-RyanNeural` | `+4%` / `-16Hz` | Deeper mischievous purple germ (unnamed in UI) |
| **Labby** | `en-IN-PrabhatNeural` | `+4%` / `+6Hz` | Friendly science mascot |
| **Students** | `en-US-AnaNeural` | `-2%` / `+4Hz` | Youthful classroom greeting |

---

## 3. Generating & Caching Voiceovers

```powershell
.\.venv\Scripts\Activate.ps1
python -m src.assets.voice_generator
```

- Reads all lines from `SCHOOL_DIALOGUE_LINES`, `ACTIVITY_SPOKEN_LINES`, Phase 8.2 `HAND_GERM_V2_DIALOGUE_LINES`, and Phase 8.3 `CLASSROOM_V3_DIALOGUE_LINES` (`90` total cached clips in `voice_manifest.json`).
- Saves MP3 files under `src/assets/voices/<character>/<dialogue_id>.mp3`.
- Writes `src/assets/voices/voice_manifest.json` with `dialogue_id`, `speaker`, `text`, `voice_profile`, `filename`, `duration_sec`, `sample_rate`, `md5`, and `size_bytes`.
- **Caching:** Only missing clips or lines whose text/profile changed are re-synthesized.

---

## 4. Native Scratch Automatic Dialogue Architecture

1. `build_start_scene_dialogue_blocks` locates the first line for `currentScene`, sets `dialogueActive = 1`, and broadcasts `START_AUTO_DIALOGUE`.
2. `GameController` runs a `repeat until (dialogueActive == 0) or (dialogueCancelled == 1)` loop:
   - Sets `dialogueSpeaker` and `dialogueAudioId` from `dialogueSpeakers` / `dialogueAudioIds`.
   - Calls `broadcast_and_wait(SHOW_DIALOGUE)`: the matching sprite activates its talking animation, shows `say (text)`, plays its `VO_*` sound with `sound_playuntildone`, then returns to idle/seated pose and clears its speech bubble.
   - Waits `0.35s` for natural pacing, increments `dialogueIndex`, and broadcasts `DIALOGUE_COMPLETE` at the end of the scene's lines.
3. **Mute Handling:** Each speaking sprite runs a non-blocking `forever` loop checking `audioMuted`: setting sprite volume to `0%` when muted and `100%` when unmuted. `sound_playuntildone` continues for the exact audio duration so subtitles and animations stay readable and synchronized even while muted.
4. **Reset & Skip Safety:** `RESET_GAME` and `SCENE_EXIT` run `sound_stopallsounds`, set `dialogueCancelled = 1`, `dialogueActive = 0`, and increment `dialogueGeneration`. `SkipDialogueButton` sets `dialoguePlaying = 0` and calls `sound_stopallsounds` to advance safely to the next line. `NextButton` remains hidden during automatic dialogue.

---

## 5. Building the Voiced SB3

```powershell
.\.venv\Scripts\Activate.ps1
python src/build_healthlab.py --target voiced_v3
# (or --target voiced_v2 / --target voiced / --target dialogue_debug)
```

---

## 6. Adding Future Voiced Dialogue

1. Append `DialogueLine(scene_id, speaker, text)` to `story_data.py`.
2. Run `python -m src.assets.voice_generator` to synthesize only the new line(s).
3. Rebuild with `python src/build_healthlab.py --target voiced`.
