# HEALTHLAB — Reusable Scene, Dialogue & Navigation Framework

This document describes the Phase 5 native Scratch 3 framework built in `src/game/` and packaged into `dist/healthlab_framework.sb3`.

---

## 1. Scene Architecture

All 12 planned HEALTHLAB backdrops are defined in `src/game/constants.py`:

1. `BG_Intro` *(implemented in Phase 5 demo)*
2. `BG_Bedroom` *(implemented in Phase 5 demo)*
3. `BG_Bathroom` *(implemented in Phase 5 demo)*
4. `BG_Breakfast`
5. `BG_HandZoom`
6. `BG_Handwash`
7. `BG_School`
8. `BG_Classroom`
9. `BG_FoodChallenge`
10. `BG_HomeEvening`
11. `BG_Pledge`
12. `BG_Report`

Scene metadata (`SceneDef`) and dialogue lines (`DialogueLine`) live in `src/game/story_data.py`.

---

## 2. `GameController` Responsibilities

`GameController` is a hidden native Scratch sprite that coordinates:
- **Green Flag & Reset (`RESET_GAME`)**: Initializes all 12 global variables, clears previous dialogue/sprites, switches to `BG_Intro`, and shows `StartButton`.
- **Scene Transitions (`START_GAME`, `DIALOGUE_COMPLETE`)**: Acquires `transitionLock`, broadcasts `SCENE_EXIT` and waits, updates `currentScene`, broadcasts `SCENE_ENTER` and waits, initializes dialogue, and releases `transitionLock`.
- **Dialogue Progression (`NEXT_DIALOGUE`)**: Advances `dialogueIndex` safely with `transitionLock`, broadcasts `SHOW_DIALOGUE` and waits, or broadcasts `DIALOGUE_COMPLETE` and waits at the end of a scene's lines.

---

## 3. Scene Transition Lifecycle

1. Set `transitionLock` to `1`.
2. Broadcast `SCENE_EXIT` and wait (sprites hide and clear speech bubbles with `say ""`).
3. Set `currentScene` to the target scene ID.
4. Broadcast `SCENE_ENTER` and wait (Stage switches backdrop; each sprite checks `currentScene` to set position/costume and `show` or `hide`).
5. Locate the first dialogue line for `currentScene`, set `dialogueActive = 1`, and broadcast `SHOW_DIALOGUE` and wait (which also shows `NextButton`).
6. Set `transitionLock` to `0`.

---

## 4. Dialogue Data Format

Dialogue is stored in three synchronized Stage-level Scratch lists:
- `dialogueScenes` — Scene ID for each line (e.g., `"BG_Bedroom"`)
- `dialogueSpeakers` — Speaker tag (`"Aarav"`, `"Labby"`, or `"Germ"`)
- `dialogueTexts` — Displayed dialogue string

Each speaking sprite (`Aarav`, `Germ1`, `Labby`) listens for `SHOW_DIALOGUE`: if `item (dialogueIndex) of dialogueSpeakers` matches its speaker tag, it runs `say (item (dialogueIndex) of dialogueTexts)`; otherwise it runs `say ""` to clear any previous bubble.

---

## 5. Global Variables

| Variable | Initial Value | Purpose |
| :--- | :--- | :--- |
| `currentScene` | `"BG_Intro"` | Active scene/backdrop identifier |
| `dialogueIndex` | `0` | 1-based index into the parallel dialogue lists |
| `dialogueActive` | `0` | `1` while scene dialogue is active, `0` otherwise |
| `transitionLock` | `0` | `1` during transitions/advances to prevent overlapping clicks |
| `gameScore` | `0` | Total score |
| `brushScore` | `0` | Brushing mini-game score |
| `handwashScore` | `0` | Handwashing mini-game score |
| `foodSafetyScore` | `0` | Food safety challenge score |
| `quizScore` | `0` | Classroom quiz score |
| `selectedChoice` | `""` | Current player choice identifier |
| `foundItems` | `0` | Count of items found in interactive challenges |
| `totalFoodItems` | `6` | Total target items in the food safety challenge |

---

## 6. Broadcast Communication

Defined in `ALL_PLANNED_BROADCASTS`: `START_GAME`, `RESET_GAME`, `SCENE_EXIT`, `SCENE_ENTER`, `SCENE_INTRO`, `SCENE_BEDROOM`, `SCENE_BRUSHING`, `SCENE_BREAKFAST`, `SCENE_HAND_GERMS`, `SCENE_HANDWASH`, `SCENE_SCHOOL`, `SCENE_FOOD_CHALLENGE`, `SCENE_HOME`, `SCENE_PLEDGE`, `SCENE_REPORT`, `SHOW_DIALOGUE`, `NEXT_DIALOGUE`, `DIALOGUE_COMPLETE`, `CHECK_ANSWER`.

---

## 7. Navigation & Reset Behavior

- **`StartButton`**: Visible only on `BG_Intro`. On click (if `transitionLock = 0`), broadcasts `START_GAME`.
- **`NextButton`**: Visible when `SHOW_DIALOGUE` runs with `dialogueActive = 1`; hidden on `SCENE_EXIT` and `DIALOGUE_COMPLETE`. On click (if `transitionLock = 0` and `dialogueActive = 1`), broadcasts `NEXT_DIALOGUE`.
- **`RestartButton`**: Shown on `DIALOGUE_COMPLETE` at the end of `BG_Bathroom`. On click (if `transitionLock = 0`), broadcasts `RESET_GAME`, restoring the exact Green Flag initial state.

---

## 8. Extending the Framework

- **Add a new scene**:
  1. Register its backdrop SVG in `src/assets/placeholders.py` (or final backdrop generator) using a name from `ALL_PLANNED_SCENES`.
  2. Add a `SceneDef` entry in `src/game/story_data.py`.
  3. Add a `SCENE_ENTER` backdrop branch in `src/game/scene_manager.py` (`build_stage_backdrop_scripts`) and sprite visibility rules in `build_character_scene_scripts`.
- **Add new dialogue lines**:
  1. Append `DialogueLine(scene_id, speaker, text)` entries to `DEMO_DIALOGUE_LINES` (or the full story list) in `src/game/story_data.py`, grouped by scene.

---

## 9. Building the Framework SB3

```powershell
.\.venv\Scripts\Activate.ps1
python src/build_healthlab.py --target framework
```

To rebuild the Phase 4 POC without affecting the framework:

```powershell
python src/build_healthlab.py --target poc
```

---

## 10. Known Limitations

- Placeholder SVG artwork is used for all backdrops and sprites in Phase 5.
- Only the first 3 scenes (`BG_Intro`, `BG_Bedroom`, `BG_Bathroom`) are connected in the demonstration build.
- Official Scratch Web Editor runtime verification must be performed manually in a browser.
