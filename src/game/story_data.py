"""Structured scene and dialogue definitions for the HEALTHLAB framework."""

from __future__ import annotations

from dataclasses import dataclass

from src.game.constants import (
    ALL_PLANNED_SCENES,
    DEMO_SCENES,
    SPEAKER_AARAV,
    SPEAKER_GERM,
    SPEAKER_GERM_1,
    SPEAKER_GERM_2,
    SPEAKER_LABBY,
    SPEAKER_MOTHER,
    SPEAKER_STUDENTS,
    SPEAKER_TEACHER,
    SPRITE_AARAV,
    SPRITE_GERM_1,
    SPRITE_GERM_2,
    VALID_SPEAKERS,
)


@dataclass(frozen=True)
class DialogueLine:
    """Represents a single line of character dialogue in a scene."""

    scene_id: str
    speaker: str
    text: str


@dataclass(frozen=True)
class SceneDef:
    """Metadata and sprite layout for a single HEALTHLAB scene."""

    scene_id: str
    backdrop_name: str
    title: str
    visible_sprites: tuple[str, ...]
    next_scene_id: str | None = None


DEMO_SCENE_DEFS: tuple[SceneDef, ...] = (
    SceneDef(
        scene_id="BG_Intro",
        backdrop_name="BG_Intro",
        title="HEALTHLAB — The Invisible Germs: A Day in Aarav's Life",
        visible_sprites=(),
        next_scene_id="BG_Bedroom",
    ),
    SceneDef(
        scene_id="BG_Bedroom",
        backdrop_name="BG_Bedroom",
        title="Scene 1: Aarav Wakes Up",
        visible_sprites=(SPRITE_AARAV,),
        next_scene_id="BG_Bathroom",
    ),
    SceneDef(
        scene_id="BG_Bathroom",
        backdrop_name="BG_Bathroom",
        title="Scene 2: Bathroom Surprise",
        visible_sprites=(SPRITE_AARAV, SPRITE_GERM_1, SPRITE_GERM_2),
        next_scene_id=None,
    ),
)

DEMO_DIALOGUE_LINES: tuple[DialogueLine, ...] = (
    DialogueLine("BG_Bedroom", SPEAKER_AARAV, "Good morning!"),
    DialogueLine("BG_Bedroom", SPEAKER_AARAV, "It's time to get ready for school."),
    DialogueLine("BG_Bedroom", SPEAKER_AARAV, "Let me brush my teeth first!"),
    DialogueLine("BG_Bathroom", SPEAKER_AARAV, "Wait! What are those tiny things?"),
    DialogueLine("BG_Bathroom", SPEAKER_GERM, "Hehe! We are having a party on these teeth!"),
    DialogueLine("BG_Bathroom", SPEAKER_AARAV, "I need to brush my teeth properly!"),
)

BRUSHING_DIALOGUE_LINES: tuple[DialogueLine, ...] = (
    DialogueLine("BG_Bedroom", SPEAKER_AARAV, "Good morning!"),
    DialogueLine("BG_Bedroom", SPEAKER_AARAV, "It's time to get ready for school."),
    DialogueLine("BG_Bedroom", SPEAKER_AARAV, "Let me brush my teeth first!"),
    DialogueLine("BG_Bathroom", SPEAKER_GERM, "Hehe! We are having a party on these teeth!"),
    DialogueLine("BG_Bathroom", SPEAKER_GERM, "If Aarav doesn't clean his teeth properly, we might cause trouble!"),
    DialogueLine("BG_Bathroom", SPEAKER_AARAV, "Oh no! What are you doing there?"),
    DialogueLine("BG_Bathroom", SPEAKER_GERM, "We are too tiny for you to see without special equipment!"),
    DialogueLine("BG_Bathroom", SPEAKER_AARAV, "I know what to do. It's time to brush my teeth!"),
    DialogueLine("BG_Bathroom", SPEAKER_AARAV, "Can you help me?"),
)

HANDWASH_DIALOGUE_LINES: tuple[DialogueLine, ...] = (
    *BRUSHING_DIALOGUE_LINES,
    DialogueLine("BG_Breakfast", SPEAKER_MOTHER, "Aarav! Breakfast is ready!"),
    DialogueLine("BG_Breakfast", SPEAKER_AARAV, "Coming, Mom! I'm really hungry!"),
    DialogueLine("BG_Breakfast", SPEAKER_MOTHER, "Wait, Aarav! Did you wash your hands?"),
    DialogueLine("BG_Breakfast", SPEAKER_AARAV, "But Mom, my hands look clean!"),
    DialogueLine("BG_Breakfast", SPEAKER_MOTHER, "Even when your hands look clean, they can carry tiny germs."),
    DialogueLine("BG_Breakfast", SPEAKER_AARAV, "Really? But I can't see any!"),
    DialogueLine("BG_Breakfast", SPEAKER_MOTHER, "Let's imagine what your hands might look like if we could see those tiny germs."),
    DialogueLine("BG_HandZoom", SPEAKER_GERM, "Look! He thinks his hands are clean!"),
    DialogueLine("BG_HandZoom", SPEAKER_GERM, "If he eats without washing his hands, some of us could travel with his food!"),
    DialogueLine("BG_HandZoom", SPEAKER_AARAV, "Oh no! I don't want that!"),
    DialogueLine("BG_HandZoom", SPEAKER_MOTHER, "Washing your hands with soap and clean water helps stop germs from spreading."),
    DialogueLine("BG_HandZoom", SPEAKER_AARAV, "I'll wash my hands before eating!"),
    DialogueLine("BG_HandZoom", SPEAKER_AARAV, "Can you help me do it properly?"),
    DialogueLine("BG_Breakfast_Return", SPEAKER_AARAV, "Mom! I've washed my hands properly!"),
    DialogueLine("BG_Breakfast_Return", SPEAKER_MOTHER, "Well done, Aarav! Now you're ready to eat."),
    DialogueLine("BG_Breakfast_Return", SPEAKER_AARAV, "I didn't know tiny germs could spread so easily!"),
    DialogueLine("BG_Breakfast_Return", SPEAKER_MOTHER, "That's why healthy habits are important every day."),
    DialogueLine("BG_Breakfast_Return", SPEAKER_AARAV, "I'll remember to wash my hands before eating."),
)

HANDWASH_V2_DIALOGUE_LINES: tuple[DialogueLine, ...] = (
    *BRUSHING_DIALOGUE_LINES,
    DialogueLine("BG_Breakfast", SPEAKER_MOTHER, "Aarav! Breakfast is ready!"),
    DialogueLine("BG_Breakfast", SPEAKER_AARAV, "Coming, Mom! I'm really hungry!"),
    DialogueLine("BG_Breakfast", SPEAKER_MOTHER, "Wait, Aarav! Did you wash your hands?"),
    DialogueLine("BG_Breakfast", SPEAKER_AARAV, "But Mom, my hands look clean!"),
    DialogueLine("BG_Breakfast", SPEAKER_MOTHER, "Even when your hands look clean, they can carry tiny germs."),
    DialogueLine("BG_Breakfast", SPEAKER_AARAV, "Really? But I can't see any!"),
    DialogueLine("BG_Breakfast", SPEAKER_MOTHER, "Let's imagine what your hands might look like if we could see those tiny germs."),
    DialogueLine("BG_HandZoom", SPEAKER_GERM_1, "Hehe! Aarav thinks his hands are clean!"),
    DialogueLine("BG_HandZoom", SPEAKER_GERM_2, "And he's about to eat his breakfast!"),
    DialogueLine("BG_HandZoom", SPEAKER_GERM_1, "We might get a free ride with his food!"),
    DialogueLine("BG_HandZoom", SPEAKER_AARAV, "What?! You were on my hands all this time?"),
    DialogueLine("BG_HandZoom", SPEAKER_GERM_2, "We're so tiny that you can't see us with your eyes!"),
    DialogueLine("BG_HandZoom", SPEAKER_MOTHER, "That's why washing your hands with soap is so important."),
    DialogueLine("BG_HandZoom", SPEAKER_AARAV, "Not so fast, germs! I'm going to wash my hands!"),
    DialogueLine("BG_HandZoom", SPEAKER_AARAV, "Come on! Help me wash them properly."),
    DialogueLine("BG_Breakfast_Return", SPEAKER_AARAV, "Mom! I've washed my hands properly!"),
    DialogueLine("BG_Breakfast_Return", SPEAKER_MOTHER, "Well done, Aarav! Now you're ready to eat."),
    DialogueLine("BG_Breakfast_Return", SPEAKER_AARAV, "I didn't know tiny germs could spread so easily!"),
    DialogueLine("BG_Breakfast_Return", SPEAKER_MOTHER, "That's why healthy habits are important every day."),
    DialogueLine("BG_Breakfast_Return", SPEAKER_AARAV, "I'll remember to wash my hands before eating."),
)


@dataclass(frozen=True)
class FoodCaseDef:
    """Definition of one Food Safety Detectives investigation case."""

    case_id: int
    title: str
    correct_answer: str  # "Safer" or "Risky"
    feedback: str


FOOD_CASE_DEFS: tuple[FoodCaseDef, ...] = (
    FoodCaseDef(1, "Uncovered Sandwich", "Risky", "Uncovered food can be exposed to flies and contamination. Keep food covered."),
    FoodCaseDef(2, "Covered Lunchbox", "Safer", "A clean, covered lunchbox helps protect food from contamination."),
    FoodCaseDef(3, "Unwashed Hands", "Risky", "Unwashed hands can transfer harmful germs to food. Wash your hands with soap before handling food."),
    FoodCaseDef(4, "Washed Fruit", "Safer", "Washing fruit with clean running water helps remove dirt and reduce contamination."),
    FoodCaseDef(5, "Dirty Prep Surface", "Risky", "Dirty surfaces and utensils can contaminate food. Keep preparation areas clean."),
    FoodCaseDef(6, "Clean Prep Area", "Safer", "Using clean surfaces and utensils helps reduce the risk of food contamination."),
)

SCHOOL_DIALOGUE_LINES: tuple[DialogueLine, ...] = (
    *HANDWASH_V2_DIALOGUE_LINES,
    DialogueLine("BG_School", SPEAKER_AARAV, "I've reached school! I wonder what exciting things we'll learn today!"),
    DialogueLine("BG_Classroom", SPEAKER_TEACHER, "Good morning, students!"),
    DialogueLine("BG_Classroom", SPEAKER_STUDENTS, "Good morning, Ma'am!"),
    DialogueLine("BG_Classroom", SPEAKER_TEACHER, "Today, we are going to become Food Safety Detectives!"),
    DialogueLine("BG_Classroom", SPEAKER_AARAV, "Food Safety Detectives? That sounds exciting!"),
    DialogueLine("BG_Classroom", SPEAKER_TEACHER, "Can anyone tell me why we should keep our food clean and covered?"),
    DialogueLine("BG_Classroom", SPEAKER_AARAV, "Because tiny germs can spread through dirty hands and unsafe food-handling practices!"),
    DialogueLine("BG_Classroom", SPEAKER_TEACHER, "Excellent, Aarav!"),
    DialogueLine("BG_Classroom", SPEAKER_TEACHER, "But remember, food can look perfectly fine and still be unsafe."),
    DialogueLine("BG_Classroom", SPEAKER_TEACHER, "We need to follow safe habits when preparing, handling and storing food."),
    DialogueLine("BG_Classroom", SPEAKER_TEACHER, "Your mission is to investigate different situations and identify the safer choices."),
    DialogueLine("BG_Classroom", SPEAKER_AARAV, "I'm ready! Come on, let's investigate together!"),
    DialogueLine("BG_Classroom_Return", SPEAKER_TEACHER, "Well done, everyone! You have completed the Food Safety Detectives challenge."),
    DialogueLine("BG_Classroom_Return", SPEAKER_TEACHER, "Food safety is not only about what we eat. It is also about how we prepare, handle and store our food."),
    DialogueLine("BG_Classroom_Return", SPEAKER_AARAV, "Now I understand! Even if food looks clean, we should follow proper hygiene."),
    DialogueLine("BG_Classroom_Return", SPEAKER_TEACHER, "Exactly, Aarav! Healthy habits help protect us and the people around us."),
    DialogueLine("BG_Classroom_Return", SPEAKER_AARAV, "I'm going to tell my family everything I've learned today!"),
)

HAND_GERM_V2_DIALOGUE_LINES: tuple[DialogueLine, ...] = (
    DialogueLine("BG_HandZoom", SPEAKER_GERM_1, "Hehehe! Look, he thinks his hands are clean!"),
    DialogueLine("BG_HandZoom", SPEAKER_GERM_2, "And he's about to eat his breakfast. This is our lucky day!"),
    DialogueLine("BG_HandZoom", SPEAKER_AARAV, "Wait a minute! Who are you? What are you doing on my hands?"),
    DialogueLine("BG_HandZoom", SPEAKER_GERM_1, "We're tiny germs! You can't normally see us with your eyes."),
    DialogueLine("BG_HandZoom", SPEAKER_GERM_2, "If you eat without washing your hands, some of us might travel with your food!"),
    DialogueLine("BG_HandZoom", SPEAKER_AARAV, "What?! You're planning to get inside my tummy?"),
    DialogueLine("BG_HandZoom", SPEAKER_GERM_1, "Hehehe! That's what we're hoping for!"),
    DialogueLine("BG_HandZoom", SPEAKER_AARAV, "Not today! I know exactly how to stop you!"),
    DialogueLine("BG_HandZoom", SPEAKER_MOTHER, "That's right, Aarav! Washing your hands with soap and clean water helps stop harmful germs from spreading."),
    DialogueLine("BG_HandZoom", SPEAKER_GERM_2, "Oh no! Not the soap again!"),
    DialogueLine("BG_HandZoom", SPEAKER_AARAV, "Come on, Health Hero! Help me wash my hands before breakfast!"),
)

_hz_start = next(i for i, l in enumerate(SCHOOL_DIALOGUE_LINES) if l.scene_id == "BG_HandZoom")
_hz_end = next(i for i, l in enumerate(SCHOOL_DIALOGUE_LINES) if l.scene_id == "BG_Breakfast_Return")
VOICED_V2_DIALOGUE_LINES: tuple[DialogueLine, ...] = (
    *SCHOOL_DIALOGUE_LINES[:_hz_start],
    *HAND_GERM_V2_DIALOGUE_LINES,
    *SCHOOL_DIALOGUE_LINES[_hz_end:],
)

CLASSROOM_V3_DIALOGUE_LINES: tuple[DialogueLine, ...] = (
    DialogueLine("BG_Classroom", SPEAKER_TEACHER, "Good morning, students!"),
    DialogueLine("BG_Classroom", SPEAKER_STUDENTS, "Good morning, Ma'am!"),
    DialogueLine("BG_Classroom", SPEAKER_TEACHER, "Today, we are going to learn something very interesting about food safety."),
    DialogueLine("BG_Classroom", SPEAKER_AARAV, "Food safety? What does that mean, Ma'am?"),
    DialogueLine("BG_Classroom", SPEAKER_TEACHER, "It means making sure our food is prepared, handled and stored safely."),
    DialogueLine("BG_Classroom", SPEAKER_TEACHER, "Sometimes, food may look clean but still carry harmful germs."),
    DialogueLine("BG_Classroom", SPEAKER_AARAV, "Just like the invisible germs I learned about this morning!"),
    DialogueLine("BG_Classroom", SPEAKER_TEACHER, "Exactly, Aarav! That's why healthy habits are so important."),
    DialogueLine("BG_Classroom", SPEAKER_TEACHER, "Today, all of you are going to become Food Safety Detectives!"),
    DialogueLine("BG_Classroom", SPEAKER_STUDENTS, "Yay!"),
    DialogueLine("BG_Classroom", SPEAKER_TEACHER, "You will investigate six different situations and decide whether each one is a safer practice or a risky practice."),
    DialogueLine("BG_Classroom", SPEAKER_TEACHER, "Look carefully at each situation and choose the correct answer."),
    DialogueLine("BG_Classroom", SPEAKER_AARAV, "That sounds exciting! I'm ready to become a Food Safety Detective!"),
    DialogueLine("BG_Classroom", SPEAKER_TEACHER, "Wonderful! Let's begin our investigation!"),
)

_cr_start = next(i for i, l in enumerate(VOICED_V2_DIALOGUE_LINES) if l.scene_id == "BG_Classroom")
_cr_end = next(i for i, l in enumerate(VOICED_V2_DIALOGUE_LINES) if l.scene_id == "BG_Classroom_Return")
VOICED_V3_DIALOGUE_LINES: tuple[DialogueLine, ...] = (
    *VOICED_V2_DIALOGUE_LINES[:_cr_start],
    *CLASSROOM_V3_DIALOGUE_LINES,
    *VOICED_V2_DIALOGUE_LINES[_cr_end:],
)

RETURN_HOME_DIALOGUE_LINES: tuple[DialogueLine, ...] = (
    DialogueLine("BG_ReturnHome", SPEAKER_AARAV, "What an amazing day!"),
    DialogueLine("BG_ReturnHome", SPEAKER_AARAV, "I learned so much about invisible germs and healthy habits."),
    DialogueLine("BG_ReturnHome", SPEAKER_AARAV, "I can't wait to tell Mom everything!"),
)

HOME_EVENING_DIALOGUE_LINES: tuple[DialogueLine, ...] = (
    DialogueLine("BG_HomeEvening", SPEAKER_MOTHER, "Welcome home, Aarav! How was your day at school?"),
    DialogueLine("BG_HomeEvening", SPEAKER_AARAV, "It was amazing, Mom! We became Food Safety Detectives today!"),
    DialogueLine("BG_HomeEvening", SPEAKER_MOTHER, "That sounds exciting! What did you learn?"),
    DialogueLine("BG_HomeEvening", SPEAKER_AARAV, "I learned that even when our hands and food look clean, harmful germs can still be present."),
    DialogueLine("BG_HomeEvening", SPEAKER_MOTHER, "Very good! And what can we do to protect ourselves?"),
    DialogueLine("BG_HomeEvening", SPEAKER_AARAV, "We should brush our teeth twice a day!"),
    DialogueLine("BG_HomeEvening", SPEAKER_AARAV, "We should wash our hands with soap before eating."),
    DialogueLine("BG_HomeEvening", SPEAKER_AARAV, "We should keep our food covered and use clean utensils."),
    DialogueLine("BG_HomeEvening", SPEAKER_AARAV, "And we should keep our surroundings clean!"),
    DialogueLine("BG_HomeEvening", SPEAKER_MOTHER, "That's wonderful, Aarav! I'm very proud of you."),
    DialogueLine("BG_HomeEvening", SPEAKER_AARAV, "I never knew that such small habits could make such a big difference."),
    DialogueLine("BG_HomeEvening", SPEAKER_MOTHER, "These small habits can help protect not only you, but also your family and the people around you."),
    DialogueLine("BG_HomeEvening", SPEAKER_AARAV, "Really, Mom? Can we help others stay healthy too?"),
    DialogueLine("BG_HomeEvening", SPEAKER_MOTHER, "Of course! A healthier India begins with healthy habits in our everyday lives."),
    DialogueLine("BG_HomeEvening", SPEAKER_AARAV, "Then I'll share what I've learned with my friends and family!"),
    DialogueLine("BG_HomeEvening", SPEAKER_MOTHER, "That's the spirit! Together, we can help build a healthier India."),
)

LABBY_CONCLUDE_DIALOGUE_LINES: tuple[DialogueLine, ...] = (
    DialogueLine("BG_LabbyConclude", SPEAKER_LABBY, "Fantastic work, Aarav! You've discovered how invisible germs can spread."),
    DialogueLine("BG_LabbyConclude", SPEAKER_LABBY, "You've learned how brushing, handwashing and safe food habits can help protect your health."),
    DialogueLine("BG_LabbyConclude", SPEAKER_AARAV, "And healthy habits can help protect everyone around us too!"),
    DialogueLine("BG_LabbyConclude", SPEAKER_LABBY, "Exactly! Being a Health Hero means practising these habits every day and encouraging others to do the same."),
    DialogueLine("BG_LabbyConclude", SPEAKER_LABBY, "Are you ready to make your Health Hero promise?"),
    DialogueLine("BG_LabbyConclude", SPEAKER_AARAV, "Absolutely! Let's do it together!"),
)

HOME_CHAPTER_DIALOGUE_LINES: tuple[DialogueLine, ...] = (
    *VOICED_V3_DIALOGUE_LINES,
    *RETURN_HOME_DIALOGUE_LINES,
    *HOME_EVENING_DIALOGUE_LINES,
    *LABBY_CONCLUDE_DIALOGUE_LINES,
)


@dataclass(frozen=True)
class FinalQuizQuestionDef:
    """Definition of one question in Labby's 5-question Ultimate Health Hero Challenge."""

    q_id: int
    topic: str
    question: str
    option_a: str
    option_b: str
    option_c: str
    correct_letter: str  # "A", "B", or "C"
    feedback: str


FINAL_QUIZ_DEFS: tuple[FinalQuizQuestionDef, ...] = (
    FinalQuizQuestionDef(
        1,
        "Toothbrushing",
        "How many times should you brush your teeth every day?",
        "A. Once a day",
        "B. Twice a day",
        "C. Once a week",
        "B",
        "Brush your teeth twice a day for two minutes using fluoride toothpaste.",
    ),
    FinalQuizQuestionDef(
        2,
        "Handwashing",
        "How long should you scrub your hands with soap?",
        "A. At least 20 seconds",
        "B. 5 seconds",
        "C. 10 seconds",
        "A",
        "Scrub your hands thoroughly with soap for at least 20 seconds.",
    ),
    FinalQuizQuestionDef(
        3,
        "Invisible germs",
        "Can harmful germs be present on hands that look clean?",
        "A. No",
        "B. Only when hands look dirty",
        "C. Yes",
        "C",
        "Many microorganisms are too small to see with our eyes. Hands that look clean can still carry harmful germs.",
    ),
    FinalQuizQuestionDef(
        4,
        "Food safety",
        "How can we help protect our food from flies?",
        "A. Leave it uncovered",
        "B. Keep it covered",
        "C. Place it near an open window",
        "B",
        "Keeping food covered helps protect it from flies and contamination.",
    ),
    FinalQuizQuestionDef(
        5,
        "Clean surroundings",
        "Where should you put an empty snack wrapper?",
        "A. In a suitable waste bin",
        "B. On the road",
        "C. Under the table",
        "A",
        "Proper waste disposal helps keep our homes, schools and communities clean.",
    ),
)

LABBY_QUIZ_INTRO_LINES: tuple[DialogueLine, ...] = (
    DialogueLine("BG_LabbyConclude", SPEAKER_LABBY, "Fantastic work, Aarav! You've learned so much about invisible germs and healthy habits."),
    DialogueLine("BG_LabbyConclude", SPEAKER_AARAV, "Yes! Small healthy habits can make a big difference!"),
    DialogueLine("BG_LabbyConclude", SPEAKER_LABBY, "Before you become a Health Hero, let's see how much you've learned today."),
    DialogueLine("BG_LabbyConclude", SPEAKER_LABBY, "I have five exciting questions for you!"),
    DialogueLine("BG_LabbyConclude", SPEAKER_AARAV, "Come on! Let's complete the challenge together!"),
)

FINAL_CHAPTER_DIALOGUE_LINES: tuple[DialogueLine, ...] = (
    *VOICED_V3_DIALOGUE_LINES,
    *RETURN_HOME_DIALOGUE_LINES,
    *HOME_EVENING_DIALOGUE_LINES,
    *LABBY_QUIZ_INTRO_LINES,
)


def validate_story_data(
    scenes: tuple[SceneDef, ...] = DEMO_SCENE_DEFS,
    lines: tuple[DialogueLine, ...] = DEMO_DIALOGUE_LINES,
    extra_scene_ids: tuple[str, ...] = (),
) -> None:
    """Verify scene uniqueness, backdrop references, and speaker validity."""
    seen_ids: set[str] = set()
    for scene in scenes:
        if scene.scene_id in seen_ids:
            raise ValueError(f"Duplicate scene_id: {scene.scene_id!r}")
        if scene.backdrop_name not in ALL_PLANNED_SCENES:
            raise ValueError(f"Invalid backdrop_name {scene.backdrop_name!r} in {scene.scene_id!r}")
        if scene.scene_id not in DEMO_SCENES:
            raise ValueError(f"Unexpected demo scene_id: {scene.scene_id!r}")
        seen_ids.add(scene.scene_id)

    valid_line_scenes = seen_ids | set(extra_scene_ids)
    for line in lines:
        if line.scene_id not in valid_line_scenes:
            raise ValueError(f"Dialogue line references unknown scene {line.scene_id!r}")
        if line.speaker not in VALID_SPEAKERS:
            raise ValueError(f"Dialogue line references invalid speaker {line.speaker!r}")
        if not line.text.strip():
            raise ValueError(f"Dialogue line in {line.scene_id!r} has empty text.")
