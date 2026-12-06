# Asset Credits & Licensing — HEALTHLAB

All assets in `dist/healthlab_visual.sb3` are packaged inside the `.sb3` archive with zero external runtime requests.

## 1. Illustrated Scene Backdrops (`src/assets/backgrounds/`)

- **Files:** `bg_intro.jpg`, `bg_bedroom.jpg`, `bg_bathroom.jpg`, `bg_breakfast.jpg`, `bg_handzoom.jpg`, `bg_handwash.jpg`, `bg_school.jpg`, `bg_classroom.jpg`, `bg_food_challenge.jpg` (resized to `960x720` for Scratch `bitmapResolution: 2` 4:3 stage fit)
- **Source:** Original AI-generated 2D storybook illustrations created specifically for HEALTHLAB via Antigravity's `image-generator` tool during Phase 6.
- **License / Usage:** Original project artwork generated for HEALTHLAB; free to bundle and redistribute inside the Scratch `.sb3` project. No third-party trademarks or watermarked content.

## 2. Character Vector Rigs (`src/assets/characters/`)

- **Files:** `aarav.py` (18 aligned SVG costumes), `germs.py` (7 `Germ1` + 7 `Germ2` SVG costumes), `labby.py` (4 SVG costumes)
- **Author / Source:** Original vector SVG illustrations authored in-repo for HEALTHLAB.
- **License / Usage:** Original project artwork; directly editable in Scratch's Vector Costume Editor.

## 3. User Interface Vector Assets (`src/assets/ui/interface.py`)

- **Files / Sprites:** `TitleLogo`, `GermZoom`, `DialoguePanel`, `StartButton`, `NextButton`, `RestartButton`, `MuteButton`
- **Author / Source:** Original SVG UI components authored in-repo for HEALTHLAB.
- **License / Usage:** Original project artwork.

## 4. Sound Effects (`src/assets/sounds/sfx.py`)

- **Sounds:** `snd_click.wav`, `snd_transition.wav`, `snd_germ_pop.wav`, `snd_positive.wav`, `snd_morning.wav`, `snd_brush.wav`
- **Author / Source:** Original sine-wave PCM `.wav` audio synthesized in-repo using Python's `wave`, `struct`, and `math` standard library modules.
- **License / Usage:** Original project audio; zero external dependencies or unlicensed clips.

## 5. Bathroom Mirror, Dental & Brushing Activity Assets (`src/assets/objects/brushing_assets.py`)

- **Sprites / Costumes:** `MirrorReflection`, `TeethCloseUp`, `ItemToothbrush`, `ItemToothpaste`, `ItemSoap`, `ItemTowel`, `BrushingToothbrush`, `BrushingFoam`, `BrushZone`, `BrushSparkle`, `BrushProgressBar`, `CompletionCard`, `ContinueBreakfastButton`, `BreakfastBanner`, plus 5 mirror/teeth examination costumes in `aarav.py` (`aarav_back_view`, `aarav_facing_mirror`, `aarav_smiling_teeth`, `aarav_open_mouth`, `aarav_examining_teeth`).
- **Author / Source:** Original SVG vector illustrations authored in-repo for HEALTHLAB.
- **License / Usage:** Original project artwork; directly editable in Scratch's Vector Costume Editor.

## 6. Mother, School Uniform & Handwashing Mission Assets (Phase 7)

- **Mother (`src/assets/characters/mother.py`):** 12 original SVG costumes (`mother_idle`, `mother_blink`, `mother_smiling`, `mother_talking_1..3`, `mother_calling`, `mother_pointing`, `mother_questioning`, `mother_serving`, `mother_happy`, `mother_waving`).
- **Aarav Breakfast & School Uniform (`src/assets/characters/aarav.py`):** 17 additional SVG costumes (`aarav_sitting`, `aarav_reaching_for_food`, `aarav_eating_1..2`, `aarav_showing_hands`, `aarav_looking_at_hands`, `aarav_confused`, `aarav_handwashing_1..3`, `aarav_drying_hands`, `aarav_school_uniform_idle`, `aarav_school_uniform_happy`, `aarav_school_uniform_walk_1..4`).
- **Handwashing Objects (`src/assets/objects/handwashing_assets.py`):** `MagnifiedHands`, `WaterTap`, `WaterStream`, `SoapDispenser`, `SoapBubbles`, `LeftHand`, `RightHand`, `CleanTowel`, `HandwashZone`, `HandwashProgressBar`, `HandwashInstructionPanel`, `HandwashCompletionCard`, `ReturnBreakfastButton`, `SchoolTransitionCard`.
- **Audio (`src/assets/sounds/sfx.py`):** `snd_water`, `snd_soap`, `snd_scrub` synthesized in-repo with Python standard library.

## 7. School, Classroom & Food Safety Detectives Assets (Phase 8)

- **Teacher (`src/assets/characters/teacher.py`):** 12 original SVG costumes (`teacher_idle`, `teacher_blink`, `teacher_smiling`, `teacher_talking_1..3`, `teacher_greeting`, `teacher_pointing`, `teacher_explaining`, `teacher_questioning`, `teacher_happy`, `teacher_congratulating`).
- **Classmates (`src/assets/characters/classmates.py`):** 3 supporting classmates (`Classmate1`, `Classmate2`, `Classmate3`) with 5 poses each (`idle`, `blink`, `happy`, `clap_1`, `clap_2`).
- **Aarav School & Detective (`src/assets/characters/aarav.py`):** 11 additional SVG costumes (`aarav_school_sitting_down`, `aarav_school_seated`, `aarav_school_seated_talking_1..2`, `aarav_school_raising_hand`, `aarav_school_thinking`, `aarav_school_excited`, `aarav_school_standing_up`, `aarav_school_clapping`, `aarav_detective_idle`, `aarav_detective_happy`).
- **Classroom & Food Safety Objects (`src/assets/objects/school_assets.py`):** `ClassroomChair`, `ClassroomDeskForeground`, `AaravBackpack`, `DetectiveIntroCard`, `StartInvestigationButton`, `FoodCase1..6`, `InvestigationPanel`, `SaferPracticeButton`, `RiskyPracticeButton`, `InvestigationFeedback`, `InvestigationContinueButton`, `InvestigationProgress`, `FoodScoreDisplay`, `DetectiveAchievementCard`, `ReturnClassroomButton`, `HomeDepartureCard`.
- **Audio (`src/assets/sounds/sfx.py`):** `snd_bell`, `snd_select`, `snd_wrong` synthesized in-repo with Python standard library.

## 8. Character Voiceovers (Phase 8.1)

- **Generator:** Microsoft Edge Neural Text-to-Speech (`edge-tts` `7.4.2`, build-time only inside `.venv`).
- **Assets:** 65 cached `.mp3` speech clips (`24000 Hz` mono) stored in `src/assets/voices/<character>/` and indexed in `src/assets/voices/voice_manifest.json`.
- **Usage:** Packaged directly inside `dist/healthlab_voiced.sb3` with zero external runtime requests.

## 9. Evening Home, Healthy India & Labby Conclusion Assets (Phase 9)

- **Backdrops:** `bg_healthy_india.jpg` (`960x720`, resized from generated storybook artwork); `BG_ReturnHome` and `BG_HomeEvening` (`480x360` layered vector SVG backdrops in `src/assets/backgrounds/home_backgrounds.py`, authored in-repo after image-generator quota exhaustion).
- **Character Extensions:** `aarav_school_happy`, `aarav_backpack_remove`, `aarav_home_sitting`, `aarav_home_seated_talking_1..2`, `aarav_home_excited`, `aarav_home_thumbs_up` (`src/assets/characters/aarav.py`); `mother_welcoming`, `mother_home_seated`, `mother_proud`, `mother_explaining`, `mother_encouraging` (`src/assets/characters/mother.py`); `labby_congratulating`, `labby_encouraging` (`src/assets/characters/labby.py`).
- **Story Objects (`src/assets/objects/home_assets.py`):** `HomeFlashbackCard` (4 costumes), `HealthyIndiaBanner` (3 progressive costumes), `HealthHeroEmblem`, `Phase10TransitionCard`.
- **Voiceovers:** 25 additional `.mp3` clips (`115` total in `src/assets/voices/voice_manifest.json`) generated via `edge-tts`.

## 10. Final Quiz & Interactive Health Hero Pledge Assets (Phase 10)

- **Backdrops & Objects (`src/assets/objects/final_assets.py`):** `BG_FinalQuiz` and `BG_Pledge` (`480x360` layered vector SVG backdrops); `QuizTitleCard`, `StartChallengeButton`, `QuizQuestionPanel` (5 questions), `QuizOptionA/B/C`, `QuizFeedbackBanner`, `QuizProgressDisplay`, `QuizScoreDisplay`, `QuizCompleteCard`, `PledgeHeaderBanner`, `PledgeBrushing`, `PledgeHandwashing`, `PledgeFoodSafety`, `PledgeProgressDisplay`, `IPromiseButton`, `PledgeEmblem` (4 progressive states), `CelebrationConfetti`, `ClosingMessageCard`.
- **Voiceovers:** 26 additional `.mp3` clips (`141` total in `src/assets/voices/voice_manifest.json`) generated via `edge-tts` for quiz intro, 5 quiz questions, 5 feedback lines, encouraging phrases, pledge intro, 3 promises, and closing ceremony.
