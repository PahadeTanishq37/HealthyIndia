"""Shared scene names, broadcast names, sprite identifiers, and variable/list keys."""

from __future__ import annotations

# All 12 planned HEALTHLAB scenes (backdrops)
ALL_PLANNED_SCENES: tuple[str, ...] = (
    "BG_Intro",
    "BG_Bedroom",
    "BG_Bathroom",
    "BG_Breakfast",
    "BG_HandZoom",
    "BG_Handwash",
    "BG_School",
    "BG_Classroom",
    "BG_FoodChallenge",
    "BG_HomeEvening",
    "BG_Pledge",
    "BG_Report",
)

# Phase 5 demonstration scenes
DEMO_SCENES: tuple[str, ...] = (
    "BG_Intro",
    "BG_Bedroom",
    "BG_Bathroom",
)

# All 19 planned global broadcasts
ALL_PLANNED_BROADCASTS: tuple[str, ...] = (
    "START_GAME",
    "RESET_GAME",
    "SCENE_EXIT",
    "SCENE_ENTER",
    "SCENE_INTRO",
    "SCENE_BEDROOM",
    "SCENE_BRUSHING",
    "SCENE_BREAKFAST",
    "SCENE_HAND_GERMS",
    "SCENE_HANDWASH",
    "SCENE_SCHOOL",
    "SCENE_FOOD_CHALLENGE",
    "SCENE_HOME",
    "SCENE_PLEDGE",
    "SCENE_REPORT",
    "SHOW_DIALOGUE",
    "NEXT_DIALOGUE",
    "DIALOGUE_COMPLETE",
    "CHECK_ANSWER",
)

# Phase 6.1 Bathroom & Brushing activity broadcasts
BRUSHING_BROADCASTS: tuple[str, ...] = (
    "MIRROR_LOOK",
    "REVEAL_TEETH",
    "REVEAL_GERMS",
    "START_BRUSHING_SELECTION",
    "CHECK_BRUSHING_ITEMS",
    "START_BRUSHING",
    "UPDATE_BRUSHING_PROGRESS",
    "BRUSHING_COMPLETE",
)

# Phase 7 Breakfast & Handwashing activity broadcasts
HANDWASH_BROADCASTS: tuple[str, ...] = (
    "REVEAL_HANDS",
    "REVEAL_HAND_GERMS",
    "START_HANDWASH",
    "HANDWASH_WET",
    "HANDWASH_SOAP",
    "HANDWASH_SCRUB",
    "HANDWASH_RINSE",
    "HANDWASH_DRY",
    "UPDATE_HANDWASH_PROGRESS",
    "HANDWASH_COMPLETE",
    "RETURN_TO_BREAKFAST",
    "READY_FOR_SCHOOL",
)

# Phase 8 School, Classroom & Food Safety Detectives broadcasts
FOOD_SAFETY_BROADCASTS: tuple[str, ...] = (
    "ENTER_CLASSROOM",
    "START_FOOD_CHALLENGE",
    "SELECT_FOOD_CASE",
    "SHOW_FOOD_FEEDBACK",
    "FOOD_CHALLENGE_COMPLETE",
    "RETURN_TO_CLASSROOM",
    "SCHOOL_DAY_COMPLETE",
)

# Phase 9 Evening Home, Healthy India & Labby Conclusion broadcasts
HOME_CHAPTER_BROADCASTS: tuple[str, ...] = (
    "RETURN_HOME_DIALOGUE_COMPLETE",
    "HOME_CONVERSATION_COMPLETE",
    "HEALTHY_INDIA_COMPLETE",
    "LABBY_CONVERSATION_COMPLETE",
    "SHOW_PHASE10_TRANSITION",
)

# Phase 10 Final Quiz & Health Hero Pledge broadcasts
FINAL_CHAPTER_BROADCASTS: tuple[str, ...] = (
    "FINAL_QUIZ_INTRO_COMPLETE",
    "START_FINAL_QUIZ",
    "SHOW_QUIZ_QUESTION",
    "QUIZ_ANSWER_SELECTED",
    "QUIZ_FEEDBACK_COMPLETE",
    "FINAL_QUIZ_COMPLETE",
    "PLEDGE_INTRO_COMPLETE",
    "PLEDGE_PROMISE_COMPLETE",
    "PLEDGE_COMPLETE",
    "GAME_COMPLETE",
)

# Sprite identifiers
SPRITE_GAME_CONTROLLER = "GameController"
SPRITE_AARAV = "Aarav"
SPRITE_MOTHER = "Mother"
SPRITE_TEACHER = "Teacher"
SPRITE_LABBY = "Labby"
SPRITE_GERM_1 = "Germ1"
SPRITE_GERM_2 = "Germ2"
SPRITE_START_BUTTON = "StartButton"
SPRITE_NEXT_BUTTON = "NextButton"
SPRITE_RESTART_BUTTON = "RestartButton"

CHARACTER_SPRITES: tuple[str, ...] = (
    SPRITE_AARAV,
    SPRITE_LABBY,
    SPRITE_GERM_1,
    SPRITE_GERM_2,
)

# Speaker tags used in dialogue data (Germs remain unnamed in the story)
SPEAKER_AARAV = "Aarav"
SPEAKER_MOTHER = "Mother"
SPEAKER_TEACHER = "Teacher"
SPEAKER_STUDENTS = "Students"
SPEAKER_LABBY = "Labby"
SPEAKER_GERM = "Germ"
SPEAKER_GERM_1 = "Germ1"
SPEAKER_GERM_2 = "Germ2"

VALID_SPEAKERS: tuple[str, ...] = (
    SPEAKER_AARAV,
    SPEAKER_MOTHER,
    SPEAKER_TEACHER,
    SPEAKER_STUDENTS,
    SPEAKER_LABBY,
    SPEAKER_GERM,
    SPEAKER_GERM_1,
    SPEAKER_GERM_2,
)

# Stage-level global variable names
GLOBAL_VARIABLE_NAMES: tuple[str, ...] = (
    "currentScene",
    "dialogueIndex",
    "dialogueActive",
    "transitionLock",
    "gameScore",
    "brushScore",
    "handwashScore",
    "foodSafetyScore",
    "quizScore",
    "selectedChoice",
    "foundItems",
    "totalFoodItems",
)

# Stage-level dialogue list names
LIST_DIALOGUE_SCENES = "dialogueScenes"
LIST_DIALOGUE_SPEAKERS = "dialogueSpeakers"
LIST_DIALOGUE_TEXTS = "dialogueTexts"
