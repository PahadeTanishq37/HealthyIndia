"""HEALTHLAB — The Invisible Germs: A Day in Aarav's Life.

Native Scratch 3 (.sb3) project generator supporting both the Phase 4 POC
and the Phase 5 reusable scene/dialogue framework.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.assets.backgrounds.home_backgrounds import register_home_svg_backdrops
from src.assets.characters.aarav import register_aarav_costumes
from src.assets.characters.classmates import register_classmate_costumes
from src.assets.characters.germs import register_germ_costumes
from src.assets.characters.labby import register_labby_costumes
from src.assets.characters.mother import register_mother_costumes
from src.assets.characters.teacher import register_teacher_costumes
from src.assets.objects.brushing_assets import register_brushing_assets
from src.assets.objects.final_assets import register_final_chapter_assets, register_final_svg_backdrops
from src.assets.objects.handwashing_assets import register_handwashing_assets
from src.assets.objects.home_assets import register_home_chapter_assets
from src.assets.objects.school_assets import register_school_assets
from src.assets.objects.v3_furniture import register_v3_furniture_assets
from src.assets.placeholders import register_demo_backdrops, register_placeholder_costumes
from src.assets.sounds.sfx import register_brushing_sound, register_handwash_sounds, register_school_sounds, register_sound_effects
from src.assets.ui.interface import register_ui_assets
from src.game.activities.brushing import (
    ZONE_POSITIONS,
    build_brushing_activity_scripts,
    build_brushing_character_and_reveal_scripts,
    init_brushing_state,
)
from src.game.activities.final_chapter import (
    build_final_debug_controls,
    build_final_quiz_and_pledge_scripts,
    build_final_stage_and_controller_scripts,
    init_final_chapter_state,
    register_final_debug_assets,
)
from src.game.activities.food_safety import (
    build_food_safety_mission_scripts,
    build_school_and_classroom_scripts,
    build_school_stage_and_controller_scripts,
    init_food_safety_state,
)
from src.game.activities.handwashing import (
    HW_ZONES,
    build_handwashing_mission_scripts,
    build_mother_and_breakfast_character_scripts,
    build_phase7_stage_and_controller_scripts,
    init_handwashing_state,
)
from src.game.activities.home_chapter import (
    build_home_character_and_montage_scripts,
    build_home_stage_and_controller_scripts,
    init_home_chapter_state,
)
from src.game.activities.handwashing_v2 import (
    build_hide_all_monitors_script,
    build_simplified_handwashing_scripts,
    build_v2_germ_dialogue_scripts,
    init_handwashing_v2_state,
)
from src.game.activities.v3_refinements import build_v3_bathroom_and_breakfast_scripts
from src.game.voiced_dialogue import (
    build_voiced_auto_dialogue_controller,
    build_voiced_speaker_handlers,
    build_voiced_ui_and_skip_controls,
    init_voiced_dialogue_state,
    register_all_voice_assets,
)
from src.game.animation import attach_button_hover_loops, attach_character_animation_loops
from src.game.visual_scenes import build_visual_character_scripts, build_visual_ui_and_audio_scripts
from src.game.constants import (
    SPRITE_AARAV,
    SPRITE_GAME_CONTROLLER,
    SPRITE_GERM_1,
    SPRITE_GERM_2,
    SPRITE_LABBY,
    SPRITE_MOTHER,
    SPRITE_NEXT_BUTTON,
    SPRITE_RESTART_BUTTON,
    SPRITE_START_BUTTON,
    SPRITE_TEACHER,
)
from src.game.dialogue_manager import build_controller_dialogue_scripts, build_speaker_dialogue_scripts
from src.game.game_state import build_controller_reset_scripts, init_game_state
from src.game.navigation import build_navigation_scripts
from src.game.scene_manager import (
    build_character_scene_scripts,
    build_controller_scene_scripts,
    build_stage_backdrop_scripts,
)
from src.game.story_data import (
    BRUSHING_DIALOGUE_LINES,
    FINAL_CHAPTER_DIALOGUE_LINES,
    HANDWASH_DIALOGUE_LINES,
    HANDWASH_V2_DIALOGUE_LINES,
    HOME_CHAPTER_DIALOGUE_LINES,
    SCHOOL_DIALOGUE_LINES,
    VOICED_V2_DIALOGUE_LINES,
    VOICED_V3_DIALOGUE_LINES,
    validate_story_data,
)
from src.scratch.blocks import BlockBuilder, var_reporter
from src.scratch.packager import package_sb3
from src.scratch.project import ScratchProject, Sprite

POC_BACKDROP_SVG = """<svg xmlns="http://www.w3.org/2000/svg" width="480" height="360" viewBox="0 0 480 360">
  <rect width="480" height="360" fill="#e8f6ff"/>
  <rect x="0" y="270" width="480" height="90" fill="#d4ecd9"/>
  <text x="240" y="42" text-anchor="middle" font-family="Arial, sans-serif" font-size="22" font-weight="bold" fill="#1b4965">HEALTHLAB — POC Stage</text>
</svg>
"""

POC_SPRITE_SVG = """<svg xmlns="http://www.w3.org/2000/svg" width="100" height="100" viewBox="0 0 100 100">
  <circle cx="50" cy="40" r="24" fill="#f4b886" stroke="#333333" stroke-width="2"/>
  <circle cx="42" cy="36" r="3" fill="#222222"/>
  <circle cx="58" cy="36" r="3" fill="#222222"/>
  <path d="M 41 47 Q 50 54 59 47" fill="none" stroke="#222222" stroke-width="2.5" stroke-linecap="round"/>
  <rect x="30" y="64" width="40" height="30" rx="8" fill="#2a9d8f" stroke="#333333" stroke-width="2"/>
</svg>
"""


def build_poc_project() -> ScratchProject:
    """Construct the minimal HEALTHLAB native Scratch 3 proof-of-concept project."""
    project = ScratchProject()

    backdrop = project.assets.register_svg_text(
        name="poc_backdrop",
        svg_markup=POC_BACKDROP_SVG,
        rotation_center_x=240,
        rotation_center_y=180,
    )
    project.stage.add_costume(backdrop)

    test_score = project.stage.add_variable("testScore", initial_value=0)
    project.add_variable_monitor(test_score, x=10, y=10, visible=True)
    poc_test_bcast = project.stage.add_broadcast("POC_TEST")

    aarav = project.add_sprite("Aarav", x=0, y=-20, size=100, visible=True)
    aarav_costume = project.assets.register_svg_text(
        name="aarav_idle",
        svg_markup=POC_SPRITE_SVG,
        rotation_center_x=50,
        rotation_center_y=50,
    )
    aarav.add_costume(aarav_costume)

    bb = BlockBuilder(aarav, project.ids)
    bb.add_script(
        [
            bb.when_flag_clicked(),
            bb.set_variable(test_score, 0),
            bb.say("Click Aarav to test!"),
        ],
        x=60,
        y=60,
    )
    bb.add_script(
        [
            bb.when_sprite_clicked(),
            bb.change_variable(test_score, 1),
            bb.broadcast(poc_test_bcast),
        ],
        x=60,
        y=280,
    )
    bb.add_script(
        [
            bb.when_broadcast_received(poc_test_bcast),
            bb.say_for_secs(
                bb.join("POC_TEST received! Score: ", var_reporter(test_score)),
                2,
            ),
        ],
        x=60,
        y=500,
    )

    return project


def build_framework_project() -> ScratchProject:
    """Construct the Phase 5 reusable scene, dialogue, and navigation framework project."""
    validate_story_data()

    project = ScratchProject()
    backdrops = register_demo_backdrops(project.assets)
    for backdrop in backdrops.values():
        project.stage.add_costume(backdrop)

    costumes_by_sprite = register_placeholder_costumes(project.assets)
    sprite_order = (
        (SPRITE_AARAV, False),
        (SPRITE_LABBY, False),
        (SPRITE_GERM_1, False),
        (SPRITE_GERM_2, False),
        (SPRITE_START_BUTTON, False),
        (SPRITE_NEXT_BUTTON, False),
        (SPRITE_RESTART_BUTTON, False),
        (SPRITE_GAME_CONTROLLER, False),
    )
    sprites: dict[str, Sprite] = {}
    for sprite_name, visible in sprite_order:
        sprite = project.add_sprite(sprite_name, x=0, y=0, size=100, visible=visible)
        for costume in costumes_by_sprite[sprite_name]:
            sprite.add_costume(costume)
        sprites[sprite_name] = sprite

    ctx = init_game_state(project, sprites)
    build_controller_reset_scripts(ctx)
    build_stage_backdrop_scripts(ctx)
    build_controller_scene_scripts(ctx)
    build_character_scene_scripts(ctx)
    build_controller_dialogue_scripts(ctx)
    build_speaker_dialogue_scripts(ctx)
    build_navigation_scripts(ctx)

    return project


def build_visual_project() -> ScratchProject:
    """Construct the Phase 6 visually overhauled, animated HEALTHLAB project."""
    validate_story_data()

    project = ScratchProject()

    # 960x720 (bitmapResolution=2) storybook backdrops
    bg_dir = PROJECT_ROOT / "src" / "assets" / "backgrounds"
    for bg_name, file_name in (
        ("BG_Intro", "bg_intro.jpg"),
        ("BG_Bedroom", "bg_bedroom.jpg"),
        ("BG_Bathroom", "bg_bathroom.jpg"),
    ):
        bg_bytes = (bg_dir / file_name).read_bytes()
        bg_asset = project.assets.register_costume(
            name=bg_name,
            raw_bytes=bg_bytes,
            data_format="jpg",
            rotation_center_x=480,
            rotation_center_y=360,
            bitmap_resolution=2,
        )
        project.stage.add_costume(bg_asset)

    # Character & UI costumes
    aarav_costumes = register_aarav_costumes(project.assets)
    germ1_costumes, germ2_costumes = register_germ_costumes(project.assets)
    labby_costumes = register_labby_costumes(project.assets)
    ui_costumes = register_ui_assets(project.assets)
    controller_costume = project.assets.register_svg_text(
        "controller_icon",
        '<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24">'
        '<rect x="2" y="2" width="20" height="20" rx="5" fill="#0f766e"/></svg>',
        12,
        12,
    )

    costume_map = {
        SPRITE_AARAV: aarav_costumes,
        SPRITE_LABBY: labby_costumes,
        SPRITE_GERM_1: germ1_costumes,
        SPRITE_GERM_2: germ2_costumes,
        "TitleLogo": ui_costumes["TitleLogo"],
        "GermZoom": ui_costumes["GermZoom"],
        "DialoguePanel": ui_costumes["DialoguePanel"],
        SPRITE_START_BUTTON: ui_costumes["StartButton"],
        SPRITE_NEXT_BUTTON: ui_costumes["NextButton"],
        SPRITE_RESTART_BUTTON: ui_costumes["RestartButton"],
        "MuteButton": ui_costumes["MuteButton"],
        SPRITE_GAME_CONTROLLER: [controller_costume],
    }

    sprites: dict[str, Sprite] = {}
    for sprite_name, assets_list in costume_map.items():
        sprite = project.add_sprite(sprite_name, x=0, y=0, size=100, visible=False)
        for asset in assets_list:
            sprite.add_costume(asset)
        sprites[sprite_name] = sprite

    # Sound effects
    sounds = register_sound_effects(project.assets)
    for snd in sounds.values():
        sprites[SPRITE_GAME_CONTROLLER].add_sound(snd)
    for btn_name in (SPRITE_START_BUTTON, SPRITE_NEXT_BUTTON, SPRITE_RESTART_BUTTON, "MuteButton"):
        sprites[btn_name].add_sound(sounds["snd_click"])

    ctx = init_game_state(project, sprites, include_audio=True)
    build_controller_reset_scripts(ctx)
    build_stage_backdrop_scripts(ctx)
    build_controller_scene_scripts(ctx)
    build_controller_dialogue_scripts(ctx)

    anim_vars = attach_character_animation_loops(ctx)
    attach_button_hover_loops(ctx)
    build_visual_character_scripts(ctx, anim_vars)
    build_visual_ui_and_audio_scripts(ctx)

    return project


def build_brushing_project() -> ScratchProject:
    """Construct the Phase 6.1 project with bathroom mirror reveal and interactive toothbrushing."""
    validate_story_data(lines=BRUSHING_DIALOGUE_LINES)

    project = ScratchProject()

    bg_dir = PROJECT_ROOT / "src" / "assets" / "backgrounds"
    for bg_name, file_name in (
        ("BG_Intro", "bg_intro.jpg"),
        ("BG_Bedroom", "bg_bedroom.jpg"),
        ("BG_Bathroom", "bg_bathroom.jpg"),
    ):
        bg_asset = project.assets.register_costume(
            name=bg_name,
            raw_bytes=(bg_dir / file_name).read_bytes(),
            data_format="jpg",
            rotation_center_x=480,
            rotation_center_y=360,
            bitmap_resolution=2,
        )
        project.stage.add_costume(bg_asset)

    aarav_costumes = register_aarav_costumes(project.assets, include_mirror_costumes=True)
    germ1_costumes, germ2_costumes = register_germ_costumes(project.assets)
    labby_costumes = register_labby_costumes(project.assets)
    ui_costumes = register_ui_assets(project.assets, include_germ_zoom=False)
    brushing_assets = register_brushing_assets(project.assets)
    controller_costume = project.assets.register_svg_text(
        "controller_icon",
        '<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24">'
        '<rect x="2" y="2" width="20" height="20" rx="5" fill="#0f766e"/></svg>',
        12,
        12,
    )

    costume_map = {
        SPRITE_AARAV: aarav_costumes,
        SPRITE_LABBY: labby_costumes,
        SPRITE_GERM_1: germ1_costumes,
        SPRITE_GERM_2: germ2_costumes,
        "MirrorReflection": brushing_assets["MirrorReflection"],
        "TeethCloseUp": brushing_assets["TeethCloseUp"],
        "ItemToothbrush": brushing_assets["ItemToothbrush"],
        "ItemToothpaste": brushing_assets["ItemToothpaste"],
        "ItemSoap": brushing_assets["ItemSoap"],
        "ItemTowel": brushing_assets["ItemTowel"],
        **{z_name: brushing_assets["BrushZone"] for z_name, _, _, _ in ZONE_POSITIONS},
        "BrushingToothbrush": brushing_assets["BrushingToothbrush"],
        "BrushingFoam": brushing_assets["BrushingFoam"],
        "BrushSparkle": brushing_assets["BrushSparkle"],
        "BrushProgressBar": brushing_assets["BrushProgressBar"],
        "CompletionCard": brushing_assets["CompletionCard"],
        "ContinueBreakfastButton": brushing_assets["ContinueBreakfastButton"],
        "BreakfastBanner": brushing_assets["BreakfastBanner"],
        "TitleLogo": ui_costumes["TitleLogo"],
        "DialoguePanel": ui_costumes["DialoguePanel"],
        SPRITE_START_BUTTON: ui_costumes["StartButton"],
        SPRITE_NEXT_BUTTON: ui_costumes["NextButton"],
        SPRITE_RESTART_BUTTON: ui_costumes["RestartButton"],
        "MuteButton": ui_costumes["MuteButton"],
        SPRITE_GAME_CONTROLLER: [controller_costume],
    }

    sprites: dict[str, Sprite] = {}
    for sprite_name, assets_list in costume_map.items():
        sprite = project.add_sprite(sprite_name, x=0, y=0, size=100, visible=False)
        for asset in assets_list:
            sprite.add_costume(asset)
        sprites[sprite_name] = sprite

    sounds = register_sound_effects(project.assets)
    snd_brush = register_brushing_sound(project.assets)
    for snd in (*sounds.values(), snd_brush):
        sprites[SPRITE_GAME_CONTROLLER].add_sound(snd)
    for btn_name in (SPRITE_START_BUTTON, SPRITE_NEXT_BUTTON, SPRITE_RESTART_BUTTON, "MuteButton", "ContinueBreakfastButton"):
        sprites[btn_name].add_sound(sounds["snd_click"])
    sprites["ContinueBreakfastButton"].add_sound(sounds["snd_transition"])
    for item_name in ("ItemToothbrush", "ItemToothpaste"):
        sprites[item_name].add_sound(sounds["snd_positive"])
    for item_name in ("ItemSoap", "ItemTowel"):
        sprites[item_name].add_sound(sounds["snd_click"])
    sprites["BrushingToothbrush"].add_sound(snd_brush)
    sprites[SPRITE_GERM_1].add_sound(sounds["snd_germ_pop"])
    sprites[SPRITE_GERM_2].add_sound(sounds["snd_germ_pop"])

    ctx = init_game_state(project, sprites, dialogue_lines=BRUSHING_DIALOGUE_LINES, include_audio=True)
    bvars, bbcasts = init_brushing_state(ctx)
    build_controller_reset_scripts(ctx)
    build_stage_backdrop_scripts(ctx)
    build_controller_scene_scripts(ctx)
    build_controller_dialogue_scripts(ctx)

    anim_vars = attach_character_animation_loops(ctx)
    attach_button_hover_loops(ctx)
    build_brushing_character_and_reveal_scripts(ctx, anim_vars, bvars, bbcasts)
    build_brushing_activity_scripts(ctx, anim_vars, bvars, bbcasts)

    return project


def build_handwashing_project() -> ScratchProject:
    """Construct the Phase 7 project with Breakfast story, Mother, HandZoom, Handwashing & School transition."""
    validate_story_data(
        lines=HANDWASH_DIALOGUE_LINES,
        extra_scene_ids=("BG_Breakfast", "BG_HandZoom", "BG_Breakfast_Return"),
    )

    project = ScratchProject()

    bg_dir = PROJECT_ROOT / "src" / "assets" / "backgrounds"
    for bg_name, file_name in (
        ("BG_Intro", "bg_intro.jpg"),
        ("BG_Bedroom", "bg_bedroom.jpg"),
        ("BG_Bathroom", "bg_bathroom.jpg"),
        ("BG_Breakfast", "bg_breakfast.jpg"),
        ("BG_HandZoom", "bg_handzoom.jpg"),
        ("BG_Handwash", "bg_handwash.jpg"),
    ):
        bg_asset = project.assets.register_costume(
            name=bg_name,
            raw_bytes=(bg_dir / file_name).read_bytes(),
            data_format="jpg",
            rotation_center_x=480,
            rotation_center_y=360,
            bitmap_resolution=2,
        )
        project.stage.add_costume(bg_asset)

    aarav_costumes = register_aarav_costumes(
        project.assets,
        include_mirror_costumes=True,
        include_breakfast_costumes=True,
    )
    mother_costumes = register_mother_costumes(project.assets)
    germ1_costumes, germ2_costumes = register_germ_costumes(project.assets)
    labby_costumes = register_labby_costumes(project.assets)
    ui_costumes = register_ui_assets(project.assets, include_germ_zoom=False)
    brushing_assets = register_brushing_assets(project.assets, include_breakfast_banner=False)
    hw_assets = register_handwashing_assets(project.assets)
    controller_costume = project.assets.register_svg_text(
        "controller_icon",
        '<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24">'
        '<rect x="2" y="2" width="20" height="20" rx="5" fill="#0f766e"/></svg>',
        12,
        12,
    )

    costume_map = {
        SPRITE_AARAV: aarav_costumes,
        SPRITE_MOTHER: mother_costumes,
        SPRITE_LABBY: labby_costumes,
        SPRITE_GERM_1: germ1_costumes,
        SPRITE_GERM_2: germ2_costumes,
        "MirrorReflection": brushing_assets["MirrorReflection"],
        "TeethCloseUp": brushing_assets["TeethCloseUp"],
        "ItemToothbrush": brushing_assets["ItemToothbrush"],
        "ItemToothpaste": brushing_assets["ItemToothpaste"],
        "ItemSoap": brushing_assets["ItemSoap"],
        "ItemTowel": brushing_assets["ItemTowel"],
        **{z_name: brushing_assets["BrushZone"] for z_name, _, _, _ in ZONE_POSITIONS},
        "BrushingToothbrush": brushing_assets["BrushingToothbrush"],
        "BrushingFoam": brushing_assets["BrushingFoam"],
        "BrushSparkle": brushing_assets["BrushSparkle"],
        "BrushProgressBar": brushing_assets["BrushProgressBar"],
        "CompletionCard": brushing_assets["CompletionCard"],
        "ContinueBreakfastButton": brushing_assets["ContinueBreakfastButton"],
        "MagnifiedHands": hw_assets["MagnifiedHands"],
        "WaterTap": hw_assets["WaterTap"],
        "WaterStream": hw_assets["WaterStream"],
        "SoapDispenser": hw_assets["SoapDispenser"],
        "SoapBubbles": hw_assets["SoapBubbles"],
        "LeftHand": hw_assets["LeftHand"],
        "RightHand": hw_assets["RightHand"],
        "CleanTowel": hw_assets["CleanTowel"],
        **{z_name: hw_assets["HandwashZone"] for z_name, _, _, _ in HW_ZONES},
        "HandwashProgressBar": hw_assets["HandwashProgressBar"],
        "HandwashInstructionPanel": hw_assets["HandwashInstructionPanel"],
        "HandwashCompletionCard": hw_assets["HandwashCompletionCard"],
        "ReturnBreakfastButton": hw_assets["ReturnBreakfastButton"],
        "SchoolTransitionCard": hw_assets["SchoolTransitionCard"],
        "TitleLogo": ui_costumes["TitleLogo"],
        "DialoguePanel": ui_costumes["DialoguePanel"],
        SPRITE_START_BUTTON: ui_costumes["StartButton"],
        SPRITE_NEXT_BUTTON: ui_costumes["NextButton"],
        SPRITE_RESTART_BUTTON: ui_costumes["RestartButton"],
        "MuteButton": ui_costumes["MuteButton"],
        SPRITE_GAME_CONTROLLER: [controller_costume],
    }

    sprites: dict[str, Sprite] = {}
    for sprite_name, assets_list in costume_map.items():
        sprite = project.add_sprite(sprite_name, x=0, y=0, size=100, visible=False)
        for asset in assets_list:
            sprite.add_costume(asset)
        sprites[sprite_name] = sprite

    sounds = register_sound_effects(project.assets)
    snd_brush = register_brushing_sound(project.assets)
    hw_sounds = register_handwash_sounds(project.assets)
    for snd in (*sounds.values(), snd_brush, *hw_sounds.values()):
        sprites[SPRITE_GAME_CONTROLLER].add_sound(snd)
    for btn_name in (
        SPRITE_START_BUTTON,
        SPRITE_NEXT_BUTTON,
        SPRITE_RESTART_BUTTON,
        "MuteButton",
        "ContinueBreakfastButton",
        "ReturnBreakfastButton",
    ):
        sprites[btn_name].add_sound(sounds["snd_click"])
    sprites["ContinueBreakfastButton"].add_sound(sounds["snd_transition"])
    sprites["ReturnBreakfastButton"].add_sound(sounds["snd_transition"])
    for item_name in ("ItemToothbrush", "ItemToothpaste"):
        sprites[item_name].add_sound(sounds["snd_positive"])
    for item_name in ("ItemSoap", "ItemTowel"):
        sprites[item_name].add_sound(sounds["snd_click"])
    sprites["BrushingToothbrush"].add_sound(snd_brush)
    sprites["WaterTap"].add_sound(hw_sounds["snd_water"])
    sprites["SoapDispenser"].add_sound(hw_sounds["snd_soap"])
    sprites["SoapBubbles"].add_sound(hw_sounds["snd_scrub"])
    sprites["CleanTowel"].add_sound(sounds["snd_positive"])
    sprites[SPRITE_GERM_1].add_sound(sounds["snd_germ_pop"])
    sprites[SPRITE_GERM_2].add_sound(sounds["snd_germ_pop"])

    ctx = init_game_state(project, sprites, dialogue_lines=HANDWASH_DIALOGUE_LINES, include_audio=True)
    bvars, bbcasts = init_brushing_state(ctx)
    hw_vars, hw_bcasts = init_handwashing_state(ctx)

    build_controller_reset_scripts(ctx)
    build_stage_backdrop_scripts(ctx)
    build_controller_scene_scripts(ctx)
    build_controller_dialogue_scripts(ctx)
    build_phase7_stage_and_controller_scripts(ctx, hw_vars, hw_bcasts)

    anim_vars = attach_character_animation_loops(ctx)
    attach_button_hover_loops(ctx)
    build_brushing_character_and_reveal_scripts(ctx, anim_vars, bvars, bbcasts)
    build_brushing_activity_scripts(ctx, anim_vars, bvars, bbcasts, include_breakfast_placeholder=False)
    build_mother_and_breakfast_character_scripts(ctx, anim_vars, hw_bcasts)
    build_handwashing_mission_scripts(ctx, anim_vars, hw_vars, hw_bcasts)

    return project


def build_handwashing_v2_project() -> ScratchProject:
    """Construct the Phase 7.1 project with dual-germ dialogue & 3-click animated handwashing."""
    validate_story_data(
        lines=HANDWASH_V2_DIALOGUE_LINES,
        extra_scene_ids=("BG_Breakfast", "BG_HandZoom", "BG_Breakfast_Return"),
    )

    project = ScratchProject()

    bg_dir = PROJECT_ROOT / "src" / "assets" / "backgrounds"
    for bg_name, file_name in (
        ("BG_Intro", "bg_intro.jpg"),
        ("BG_Bedroom", "bg_bedroom.jpg"),
        ("BG_Bathroom", "bg_bathroom.jpg"),
        ("BG_Breakfast", "bg_breakfast.jpg"),
        ("BG_HandZoom", "bg_handzoom.jpg"),
        ("BG_Handwash", "bg_handwash.jpg"),
    ):
        bg_asset = project.assets.register_costume(
            name=bg_name,
            raw_bytes=(bg_dir / file_name).read_bytes(),
            data_format="jpg",
            rotation_center_x=480,
            rotation_center_y=360,
            bitmap_resolution=2,
        )
        project.stage.add_costume(bg_asset)

    aarav_costumes = register_aarav_costumes(
        project.assets,
        include_mirror_costumes=True,
        include_breakfast_costumes=True,
    )
    mother_costumes = register_mother_costumes(project.assets)
    germ1_costumes, germ2_costumes = register_germ_costumes(project.assets)
    labby_costumes = register_labby_costumes(project.assets)
    ui_costumes = register_ui_assets(project.assets, include_germ_zoom=False)
    brushing_assets = register_brushing_assets(project.assets, include_breakfast_banner=False)
    hw_assets = register_handwashing_assets(project.assets, include_v2_assets=True)
    controller_costume = project.assets.register_svg_text(
        "controller_icon",
        '<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24">'
        '<rect x="2" y="2" width="20" height="20" rx="5" fill="#0f766e"/></svg>',
        12,
        12,
    )

    costume_map = {
        SPRITE_AARAV: aarav_costumes,
        SPRITE_MOTHER: mother_costumes,
        SPRITE_LABBY: labby_costumes,
        SPRITE_GERM_1: germ1_costumes,
        SPRITE_GERM_2: germ2_costumes,
        "MirrorReflection": brushing_assets["MirrorReflection"],
        "TeethCloseUp": brushing_assets["TeethCloseUp"],
        "ItemToothbrush": brushing_assets["ItemToothbrush"],
        "ItemToothpaste": brushing_assets["ItemToothpaste"],
        "ItemSoap": brushing_assets["ItemSoap"],
        "ItemTowel": brushing_assets["ItemTowel"],
        **{z_name: brushing_assets["BrushZone"] for z_name, _, _, _ in ZONE_POSITIONS},
        "BrushingToothbrush": brushing_assets["BrushingToothbrush"],
        "BrushingFoam": brushing_assets["BrushingFoam"],
        "BrushSparkle": brushing_assets["BrushSparkle"],
        "BrushProgressBar": brushing_assets["BrushProgressBar"],
        "CompletionCard": brushing_assets["CompletionCard"],
        "ContinueBreakfastButton": brushing_assets["ContinueBreakfastButton"],
        "MagnifiedHands": hw_assets["MagnifiedHands"],
        "WaterTap": hw_assets["WaterTap"],
        "WaterStream": hw_assets["WaterStream"],
        "SoapDispenser": hw_assets["SoapDispenser"],
        "SoapBubbles": hw_assets["SoapBubbles"],
        "LeftHand": hw_assets["LeftHand"],
        "RightHand": hw_assets["RightHand"],
        "CleanTowel": hw_assets["CleanTowel"],
        "HandwashProgressBar": hw_assets["HandwashProgressBar"],
        "HandwashInstructionPanel": hw_assets["HandwashInstructionPanel"],
        "HandwashCompletionCard": hw_assets["HandwashCompletionCard"],
        "ReturnBreakfastButton": hw_assets["ReturnBreakfastButton"],
        "SchoolTransitionCard": hw_assets["SchoolTransitionCard"],
        "TitleLogo": ui_costumes["TitleLogo"],
        "DialoguePanel": ui_costumes["DialoguePanel"],
        SPRITE_START_BUTTON: ui_costumes["StartButton"],
        SPRITE_NEXT_BUTTON: ui_costumes["NextButton"],
        SPRITE_RESTART_BUTTON: ui_costumes["RestartButton"],
        "MuteButton": ui_costumes["MuteButton"],
        SPRITE_GAME_CONTROLLER: [controller_costume],
    }

    sprites: dict[str, Sprite] = {}
    for sprite_name, assets_list in costume_map.items():
        sprite = project.add_sprite(sprite_name, x=0, y=0, size=100, visible=False)
        for asset in assets_list:
            sprite.add_costume(asset)
        sprites[sprite_name] = sprite

    sounds = register_sound_effects(project.assets)
    snd_brush = register_brushing_sound(project.assets)
    hw_sounds = register_handwash_sounds(project.assets)
    for snd in (*sounds.values(), snd_brush, *hw_sounds.values()):
        sprites[SPRITE_GAME_CONTROLLER].add_sound(snd)
    for btn_name in (
        SPRITE_START_BUTTON,
        SPRITE_NEXT_BUTTON,
        SPRITE_RESTART_BUTTON,
        "MuteButton",
        "ContinueBreakfastButton",
        "ReturnBreakfastButton",
    ):
        sprites[btn_name].add_sound(sounds["snd_click"])
    sprites["ContinueBreakfastButton"].add_sound(sounds["snd_transition"])
    sprites["ReturnBreakfastButton"].add_sound(sounds["snd_transition"])
    for item_name in ("ItemToothbrush", "ItemToothpaste"):
        sprites[item_name].add_sound(sounds["snd_positive"])
    for item_name in ("ItemSoap", "ItemTowel"):
        sprites[item_name].add_sound(sounds["snd_click"])
    sprites["BrushingToothbrush"].add_sound(snd_brush)
    sprites["WaterTap"].add_sound(hw_sounds["snd_water"])
    sprites["SoapDispenser"].add_sound(hw_sounds["snd_soap"])
    sprites["HandwashProgressBar"].add_sound(hw_sounds["snd_scrub"])
    sprites["CleanTowel"].add_sound(sounds["snd_positive"])
    sprites[SPRITE_GERM_1].add_sound(sounds["snd_germ_pop"])
    sprites[SPRITE_GERM_2].add_sound(sounds["snd_germ_pop"])

    ctx = init_game_state(project, sprites, dialogue_lines=HANDWASH_V2_DIALOGUE_LINES, include_audio=True)
    bvars, bbcasts = init_brushing_state(ctx, include_monitors=False)
    hw_vars, hw_bcasts = init_handwashing_v2_state(ctx)

    build_controller_reset_scripts(ctx)
    build_stage_backdrop_scripts(ctx)
    build_controller_scene_scripts(ctx)
    build_controller_dialogue_scripts(ctx)
    build_phase7_stage_and_controller_scripts(ctx, hw_vars, hw_bcasts)
    build_hide_all_monitors_script(ctx, bvars, hw_vars)

    anim_vars = attach_character_animation_loops(ctx)
    attach_button_hover_loops(ctx)
    build_brushing_character_and_reveal_scripts(ctx, anim_vars, bvars, bbcasts, include_germ_dialogue=False)
    build_brushing_activity_scripts(ctx, anim_vars, bvars, bbcasts, include_breakfast_placeholder=False)
    build_mother_and_breakfast_character_scripts(ctx, anim_vars, hw_bcasts)
    build_v2_germ_dialogue_scripts(ctx, anim_vars)
    build_simplified_handwashing_scripts(ctx, hw_vars, hw_bcasts)

    return project


def build_school_project() -> ScratchProject:
    """Construct the Phase 8 project with School, Classroom, Teacher, Classmates & Food Safety Detectives."""
    validate_story_data(
        lines=SCHOOL_DIALOGUE_LINES,
        extra_scene_ids=(
            "BG_Breakfast",
            "BG_HandZoom",
            "BG_Breakfast_Return",
            "BG_School",
            "BG_Classroom",
            "BG_Classroom_Return",
        ),
    )

    project = ScratchProject()

    bg_dir = PROJECT_ROOT / "src" / "assets" / "backgrounds"
    for bg_name, file_name in (
        ("BG_Intro", "bg_intro.jpg"),
        ("BG_Bedroom", "bg_bedroom.jpg"),
        ("BG_Bathroom", "bg_bathroom.jpg"),
        ("BG_Breakfast", "bg_breakfast.jpg"),
        ("BG_HandZoom", "bg_handzoom.jpg"),
        ("BG_Handwash", "bg_handwash.jpg"),
        ("BG_School", "bg_school.jpg"),
        ("BG_Classroom", "bg_classroom.jpg"),
        ("BG_FoodChallenge", "bg_food_challenge.jpg"),
    ):
        bg_asset = project.assets.register_costume(
            name=bg_name,
            raw_bytes=(bg_dir / file_name).read_bytes(),
            data_format="jpg",
            rotation_center_x=480,
            rotation_center_y=360,
            bitmap_resolution=2,
        )
        project.stage.add_costume(bg_asset)

    aarav_costumes = register_aarav_costumes(
        project.assets,
        include_mirror_costumes=True,
        include_breakfast_costumes=True,
        include_v3_costumes=True,
        include_school_costumes=True,
    )
    mother_costumes = register_mother_costumes(project.assets)
    teacher_costumes = register_teacher_costumes(project.assets)
    classmate_costumes = register_classmate_costumes(project.assets)
    germ1_costumes, germ2_costumes = register_germ_costumes(project.assets)
    labby_costumes = register_labby_costumes(project.assets)
    ui_costumes = register_ui_assets(project.assets, include_germ_zoom=False)
    brushing_assets = register_brushing_assets(project.assets, include_breakfast_banner=False)
    hw_assets = register_handwashing_assets(
        project.assets,
        include_v2_assets=True,
        include_school_card=False,
    )
    v3_furn = register_v3_furniture_assets(project.assets)
    school_assets = register_school_assets(project.assets)
    controller_costume = project.assets.register_svg_text(
        "controller_icon",
        '<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24">'
        '<rect x="2" y="2" width="20" height="20" rx="5" fill="#0f766e"/></svg>',
        12,
        12,
    )

    costume_map = {
        SPRITE_AARAV: aarav_costumes,
        SPRITE_MOTHER: mother_costumes,
        SPRITE_TEACHER: teacher_costumes,
        **classmate_costumes,
        SPRITE_LABBY: labby_costumes,
        SPRITE_GERM_1: germ1_costumes,
        SPRITE_GERM_2: germ2_costumes,
        "BathroomStepStool": v3_furn["BathroomStepStool"],
        "BreakfastChair": v3_furn["BreakfastChair"],
        "BreakfastTableForeground": v3_furn["BreakfastTableForeground"],
        "BreakfastPlate": v3_furn["BreakfastPlate"],
        "MirrorReflection": brushing_assets["MirrorReflection"],
        "TeethCloseUp": brushing_assets["TeethCloseUp"],
        "ItemToothbrush": brushing_assets["ItemToothbrush"],
        "ItemToothpaste": brushing_assets["ItemToothpaste"],
        "ItemSoap": brushing_assets["ItemSoap"],
        "ItemTowel": brushing_assets["ItemTowel"],
        **{z_name: brushing_assets["BrushZone"] for z_name, _, _, _ in ZONE_POSITIONS},
        "BrushingToothbrush": brushing_assets["BrushingToothbrush"],
        "BrushingFoam": brushing_assets["BrushingFoam"],
        "BrushSparkle": brushing_assets["BrushSparkle"],
        "BrushProgressBar": brushing_assets["BrushProgressBar"],
        "CompletionCard": brushing_assets["CompletionCard"],
        "ContinueBreakfastButton": brushing_assets["ContinueBreakfastButton"],
        "MagnifiedHands": hw_assets["MagnifiedHands"],
        "WaterTap": hw_assets["WaterTap"],
        "WaterStream": hw_assets["WaterStream"],
        "SoapDispenser": hw_assets["SoapDispenser"],
        "SoapBubbles": hw_assets["SoapBubbles"],
        "LeftHand": hw_assets["LeftHand"],
        "RightHand": hw_assets["RightHand"],
        "CleanTowel": hw_assets["CleanTowel"],
        "HandwashProgressBar": hw_assets["HandwashProgressBar"],
        "HandwashInstructionPanel": hw_assets["HandwashInstructionPanel"],
        "HandwashCompletionCard": hw_assets["HandwashCompletionCard"],
        "ReturnBreakfastButton": hw_assets["ReturnBreakfastButton"],
        **school_assets,
        "TitleLogo": ui_costumes["TitleLogo"],
        "DialoguePanel": ui_costumes["DialoguePanel"],
        SPRITE_START_BUTTON: ui_costumes["StartButton"],
        SPRITE_NEXT_BUTTON: ui_costumes["NextButton"],
        SPRITE_RESTART_BUTTON: ui_costumes["RestartButton"],
        "MuteButton": ui_costumes["MuteButton"],
        SPRITE_GAME_CONTROLLER: [controller_costume],
    }

    sprites: dict[str, Sprite] = {}
    for sprite_name, assets_list in costume_map.items():
        sprite = project.add_sprite(sprite_name, x=0, y=0, size=100, visible=False)
        for asset in assets_list:
            sprite.add_costume(asset)
        sprites[sprite_name] = sprite

    sounds = register_sound_effects(project.assets)
    snd_brush = register_brushing_sound(project.assets)
    hw_sounds = register_handwash_sounds(project.assets)
    sch_sounds = register_school_sounds(project.assets)
    for snd in (*sounds.values(), snd_brush, *hw_sounds.values(), *sch_sounds.values()):
        sprites[SPRITE_GAME_CONTROLLER].add_sound(snd)
    for btn_name in (
        SPRITE_START_BUTTON,
        SPRITE_NEXT_BUTTON,
        SPRITE_RESTART_BUTTON,
        "MuteButton",
        "ContinueBreakfastButton",
        "ReturnBreakfastButton",
        "StartInvestigationButton",
        "InvestigationContinueButton",
        "ReturnClassroomButton",
    ):
        sprites[btn_name].add_sound(sounds["snd_click"])
    sprites["ContinueBreakfastButton"].add_sound(sounds["snd_transition"])
    sprites["ReturnBreakfastButton"].add_sound(sounds["snd_transition"])
    sprites["ReturnClassroomButton"].add_sound(sounds["snd_transition"])
    for item_name in ("ItemToothbrush", "ItemToothpaste"):
        sprites[item_name].add_sound(sounds["snd_positive"])
    for item_name in ("ItemSoap", "ItemTowel"):
        sprites[item_name].add_sound(sounds["snd_click"])
    for n in range(1, 7):
        sprites[f"FoodCase{n}"].add_sound(sch_sounds["snd_select"])
    sprites["DetectiveAchievementCard"].add_sound(sounds["snd_positive"])
    sprites["BrushingToothbrush"].add_sound(snd_brush)
    sprites["WaterTap"].add_sound(hw_sounds["snd_water"])
    sprites["SoapDispenser"].add_sound(hw_sounds["snd_soap"])
    sprites["HandwashProgressBar"].add_sound(hw_sounds["snd_scrub"])
    sprites["CleanTowel"].add_sound(sounds["snd_positive"])
    sprites[SPRITE_GERM_1].add_sound(sounds["snd_germ_pop"])
    sprites[SPRITE_GERM_2].add_sound(sounds["snd_germ_pop"])

    ctx = init_game_state(project, sprites, dialogue_lines=SCHOOL_DIALOGUE_LINES, include_audio=True)
    bvars, bbcasts = init_brushing_state(ctx, include_monitors=False)
    hw_vars, hw_bcasts = init_handwashing_v2_state(ctx)
    fs_vars, fs_bcasts = init_food_safety_state(ctx)

    build_controller_reset_scripts(ctx)
    build_stage_backdrop_scripts(ctx)
    build_controller_scene_scripts(ctx)
    build_controller_dialogue_scripts(ctx)
    build_phase7_stage_and_controller_scripts(ctx, hw_vars, hw_bcasts)
    build_school_stage_and_controller_scripts(ctx, hw_bcasts, fs_vars, fs_bcasts)
    build_hide_all_monitors_script(ctx, bvars, {**hw_vars, **fs_vars})

    anim_vars = attach_character_animation_loops(ctx)
    attach_button_hover_loops(ctx)
    build_v3_bathroom_and_breakfast_scripts(ctx, anim_vars, bvars, bbcasts, hw_bcasts, trigger_scene_school=True)
    build_brushing_activity_scripts(
        ctx,
        anim_vars,
        bvars,
        bbcasts,
        include_breakfast_placeholder=False,
        include_aarav_prompts=False,
    )
    build_mother_and_breakfast_character_scripts(
        ctx,
        anim_vars,
        hw_bcasts,
        include_aarav_and_germs=False,
        include_school_transition_card=False,
    )
    build_v2_germ_dialogue_scripts(ctx, anim_vars)
    build_simplified_handwashing_scripts(ctx, hw_vars, hw_bcasts)
    build_school_and_classroom_scripts(ctx, anim_vars, hw_bcasts, fs_bcasts)
    build_food_safety_mission_scripts(ctx, anim_vars, fs_vars, fs_bcasts)

    return project


def build_voiced_project(
    *,
    voiced_v2: bool = False,
    voiced_v3: bool = False,
    home_chapter: bool = False,
    final_chapter: bool = False,
    debug_log: bool = False,
) -> ScratchProject:
    """Construct the Phase 8.1 / 8.2 / 8.3 / 9 / 10 fully voiced project with automatic dialogue."""
    has_home = home_chapter or final_chapter
    has_v3 = voiced_v3 or has_home
    has_v2_handzoom = voiced_v2 or has_v3
    dialogue_lines = (
        FINAL_CHAPTER_DIALOGUE_LINES
        if final_chapter
        else (
            HOME_CHAPTER_DIALOGUE_LINES
            if home_chapter
            else (
                VOICED_V3_DIALOGUE_LINES
                if voiced_v3
                else (VOICED_V2_DIALOGUE_LINES if voiced_v2 else SCHOOL_DIALOGUE_LINES)
            )
        )
    )
    handzoom_tag = "HANDZOOM_V2" if has_v2_handzoom else "HANDZOOM"
    classroom_tag = "CLASSROOM_V3" if has_v3 else "CLASSROOM"
    labby_tag = "QUIZ_INTRO" if final_chapter else "LABBYCONCLUDE"
    validate_story_data(
        lines=dialogue_lines,
        extra_scene_ids=(
            "BG_Breakfast",
            "BG_HandZoom",
            "BG_Breakfast_Return",
            "BG_School",
            "BG_Classroom",
            "BG_Classroom_Return",
            *(("BG_ReturnHome", "BG_HomeEvening", "BG_HealthyIndia", "BG_LabbyConclude") if has_home else ()),
        ),
    )

    project = ScratchProject()

    bg_dir = PROJECT_ROOT / "src" / "assets" / "backgrounds"
    for bg_name, file_name in (
        ("BG_Intro", "bg_intro.jpg"),
        ("BG_Bedroom", "bg_bedroom.jpg"),
        ("BG_Bathroom", "bg_bathroom.jpg"),
        ("BG_Breakfast", "bg_breakfast.jpg"),
        ("BG_HandZoom", "bg_handzoom.jpg"),
        ("BG_Handwash", "bg_handwash.jpg"),
        ("BG_School", "bg_school.jpg"),
        ("BG_Classroom", "bg_classroom.jpg"),
        ("BG_FoodChallenge", "bg_food_challenge.jpg"),
        *((("BG_HealthyIndia", "bg_healthy_india.jpg"),) if has_home else ()),
    ):
        bg_asset = project.assets.register_costume(
            name=bg_name,
            raw_bytes=(bg_dir / file_name).read_bytes(),
            data_format="jpg",
            rotation_center_x=480,
            rotation_center_y=360,
            bitmap_resolution=2,
        )
        project.stage.add_costume(bg_asset)

    if has_home:
        home_bgs = register_home_svg_backdrops(project.assets)
        project.stage.add_costume(home_bgs["BG_ReturnHome"])
        project.stage.add_costume(home_bgs["BG_HomeEvening"])
    if final_chapter:
        final_bgs = register_final_svg_backdrops(project.assets)
        project.stage.add_costume(final_bgs["BG_FinalQuiz"])
        project.stage.add_costume(final_bgs["BG_Pledge"])

    aarav_costumes = register_aarav_costumes(
        project.assets,
        include_mirror_costumes=True,
        include_breakfast_costumes=True,
        include_v3_costumes=True,
        include_school_costumes=True,
        include_home_costumes=has_home,
    )
    mother_costumes = register_mother_costumes(project.assets, include_home_costumes=has_home)
    teacher_costumes = register_teacher_costumes(project.assets)
    classmate_costumes = register_classmate_costumes(project.assets)
    germ1_costumes, germ2_costumes = register_germ_costumes(project.assets)
    labby_costumes = register_labby_costumes(project.assets, include_conclude_costumes=has_home)
    ui_costumes = register_ui_assets(project.assets, include_germ_zoom=False, include_skip_button=True)
    brushing_assets = register_brushing_assets(project.assets, include_breakfast_banner=False)
    hw_assets = register_handwashing_assets(
        project.assets,
        include_v2_assets=True,
        include_school_card=False,
        include_magnifying_glass=has_v2_handzoom,
    )
    v3_furn = register_v3_furniture_assets(project.assets)
    school_assets = register_school_assets(project.assets, include_blackboard=has_v3)
    home_assets = register_home_chapter_assets(project.assets) if has_home else {}
    final_assets = register_final_chapter_assets(project.assets) if final_chapter else {}
    debug_assets = register_final_debug_assets(project.assets) if (final_chapter and debug_log) else {}
    controller_costume = project.assets.register_svg_text(
        "controller_icon",
        '<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24">'
        '<rect x="2" y="2" width="20" height="20" rx="5" fill="#0f766e"/></svg>',
        12,
        12,
    )

    costume_map = {
        SPRITE_AARAV: aarav_costumes,
        SPRITE_MOTHER: mother_costumes,
        SPRITE_TEACHER: teacher_costumes,
        **classmate_costumes,
        SPRITE_LABBY: labby_costumes,
        SPRITE_GERM_1: germ1_costumes,
        SPRITE_GERM_2: germ2_costumes,
        "BathroomStepStool": v3_furn["BathroomStepStool"],
        "BreakfastChair": v3_furn["BreakfastChair"],
        "BreakfastTableForeground": v3_furn["BreakfastTableForeground"],
        "BreakfastPlate": v3_furn["BreakfastPlate"],
        "MirrorReflection": brushing_assets["MirrorReflection"],
        "TeethCloseUp": brushing_assets["TeethCloseUp"],
        "ItemToothbrush": brushing_assets["ItemToothbrush"],
        "ItemToothpaste": brushing_assets["ItemToothpaste"],
        "ItemSoap": brushing_assets["ItemSoap"],
        "ItemTowel": brushing_assets["ItemTowel"],
        **{z_name: brushing_assets["BrushZone"] for z_name, _, _, _ in ZONE_POSITIONS},
        "BrushingToothbrush": brushing_assets["BrushingToothbrush"],
        "BrushingFoam": brushing_assets["BrushingFoam"],
        "BrushSparkle": brushing_assets["BrushSparkle"],
        "BrushProgressBar": brushing_assets["BrushProgressBar"],
        "CompletionCard": brushing_assets["CompletionCard"],
        "ContinueBreakfastButton": brushing_assets["ContinueBreakfastButton"],
        "MagnifiedHands": hw_assets["MagnifiedHands"],
        "WaterTap": hw_assets["WaterTap"],
        "WaterStream": hw_assets["WaterStream"],
        "SoapDispenser": hw_assets["SoapDispenser"],
        "SoapBubbles": hw_assets["SoapBubbles"],
        "LeftHand": hw_assets["LeftHand"],
        "RightHand": hw_assets["RightHand"],
        "CleanTowel": hw_assets["CleanTowel"],
        "HandwashProgressBar": hw_assets["HandwashProgressBar"],
        "HandwashInstructionPanel": hw_assets["HandwashInstructionPanel"],
        "HandwashCompletionCard": hw_assets["HandwashCompletionCard"],
        "ReturnBreakfastButton": hw_assets["ReturnBreakfastButton"],
        **({"HandMagnifyingGlass": hw_assets["HandMagnifyingGlass"]} if has_v2_handzoom else {}),
        **school_assets,
        **home_assets,
        **final_assets,
        **debug_assets,
        "TitleLogo": ui_costumes["TitleLogo"],
        "DialoguePanel": ui_costumes["DialoguePanel"],
        SPRITE_START_BUTTON: ui_costumes["StartButton"],
        SPRITE_NEXT_BUTTON: ui_costumes["NextButton"],
        SPRITE_RESTART_BUTTON: ui_costumes["RestartButton"],
        "MuteButton": ui_costumes["MuteButton"],
        "SkipDialogueButton": ui_costumes["SkipDialogueButton"],
        SPRITE_GAME_CONTROLLER: [controller_costume],
    }

    sprites: dict[str, Sprite] = {}
    for sprite_name, assets_list in costume_map.items():
        sprite = project.add_sprite(sprite_name, x=0, y=0, size=100, visible=False)
        for asset in assets_list:
            sprite.add_costume(asset)
        sprites[sprite_name] = sprite

    # Register SFX + all 65 voiceover MP3s on speaking sprites
    sounds = register_sound_effects(project.assets)
    snd_brush = register_brushing_sound(project.assets)
    hw_sounds = register_handwash_sounds(project.assets)
    sch_sounds = register_school_sounds(project.assets)
    for snd in (*sounds.values(), snd_brush, *hw_sounds.values(), *sch_sounds.values()):
        sprites[SPRITE_GAME_CONTROLLER].add_sound(snd)
    for btn_name in (
        SPRITE_START_BUTTON,
        SPRITE_NEXT_BUTTON,
        SPRITE_RESTART_BUTTON,
        "MuteButton",
        "SkipDialogueButton",
        "ContinueBreakfastButton",
        "ReturnBreakfastButton",
        "StartInvestigationButton",
        "InvestigationContinueButton",
        "ReturnClassroomButton",
    ):
        sprites[btn_name].add_sound(sounds["snd_click"])
    sprites["ContinueBreakfastButton"].add_sound(sounds["snd_transition"])
    sprites["ReturnBreakfastButton"].add_sound(sounds["snd_transition"])
    sprites["ReturnClassroomButton"].add_sound(sounds["snd_transition"])
    for item_name in ("ItemToothbrush", "ItemToothpaste"):
        sprites[item_name].add_sound(sounds["snd_positive"])
    for item_name in ("ItemSoap", "ItemTowel"):
        sprites[item_name].add_sound(sounds["snd_click"])
    for n in range(1, 7):
        sprites[f"FoodCase{n}"].add_sound(sch_sounds["snd_select"])
    sprites["DetectiveAchievementCard"].add_sound(sounds["snd_positive"])
    sprites["BrushingToothbrush"].add_sound(snd_brush)
    sprites["WaterTap"].add_sound(hw_sounds["snd_water"])
    sprites["SoapDispenser"].add_sound(hw_sounds["snd_soap"])
    sprites["HandwashProgressBar"].add_sound(hw_sounds["snd_scrub"])
    sprites["CleanTowel"].add_sound(sounds["snd_positive"])
    sprites[SPRITE_GERM_1].add_sound(sounds["snd_germ_pop"])
    sprites[SPRITE_GERM_2].add_sound(sounds["snd_germ_pop"])
    if has_home:
        sprites["HealthyIndiaBanner"].add_sound(sounds["snd_positive"])
        sprites["Phase10TransitionCard"].add_sound(sounds["snd_positive"])
    if final_chapter:
        for s_name in ("StartChallengeButton", "IPromiseButton"):
            sprites[s_name].add_sound(sounds["snd_click"])
        for s_name in ("QuizCompleteCard", "PledgeBrushing", "PledgeHandwashing", "PledgeFoodSafety", "IPromiseButton", "ClosingMessageCard"):
            sprites[s_name].add_sound(sounds["snd_positive"])
        sprites[SPRITE_LABBY].add_sound(sounds["snd_positive"])
        sprites[SPRITE_LABBY].add_sound(sch_sounds["snd_wrong"])

    register_all_voice_assets(
        project,
        sprites,
        dialogue_lines=dialogue_lines,
        handzoom_tag=handzoom_tag,
        classroom_tag=classroom_tag,
        labby_tag=labby_tag,
        include_phase10=final_chapter,
    )

    ctx = init_game_state(project, sprites, dialogue_lines=dialogue_lines, include_audio=True)
    bvars, bbcasts = init_brushing_state(ctx, include_monitors=False)
    hw_vars, hw_bcasts = init_handwashing_v2_state(ctx)
    fs_vars, fs_bcasts = init_food_safety_state(ctx)
    vo_vars, audio_ids_list, start_auto_bcast = init_voiced_dialogue_state(
        ctx,
        dialogue_lines=dialogue_lines,
        handzoom_tag=handzoom_tag,
        classroom_tag=classroom_tag,
        labby_tag=labby_tag,
        include_scene_guards=has_v3,
        include_debug_log=debug_log,
    )
    home_vars, home_bcasts = init_home_chapter_state(ctx) if has_home else ({}, {})
    fq_vars, fq_bcasts = init_final_chapter_state(ctx) if final_chapter else ({}, {})
    if has_home:
        ctx.broadcasts["SCENE_PLEDGE"] = project.stage.add_broadcast("SCENE_PLEDGE")

    build_controller_reset_scripts(ctx)
    build_stage_backdrop_scripts(ctx)
    build_controller_scene_scripts(ctx)
    build_phase7_stage_and_controller_scripts(
        ctx,
        hw_vars,
        hw_bcasts,
        include_magnify_transition=has_v2_handzoom,
        vo_vars=vo_vars,
        use_explicit_hand_germ_guard=has_v3,
    )
    build_school_stage_and_controller_scripts(
        ctx,
        hw_bcasts,
        fs_vars,
        fs_bcasts,
        vo_vars=vo_vars,
        use_explicit_classroom_guard=has_v3,
    )
    if has_home:
        build_home_stage_and_controller_scripts(
            ctx,
            home_vars,
            home_bcasts,
            vo_vars,
            transition_to_final_quiz=final_chapter,
        )
    if final_chapter:
        build_final_stage_and_controller_scripts(ctx, fq_vars, fq_bcasts, home_vars, home_bcasts, vo_vars)
    build_voiced_auto_dialogue_controller(
        ctx,
        vo_vars,
        audio_ids_list,
        start_auto_bcast,
        include_scene_guards=has_v3,
        include_debug_log=debug_log,
        home_vars=home_vars if has_home else None,
        home_bcasts=home_bcasts if has_home else None,
    )
    build_hide_all_monitors_script(ctx, bvars, {**hw_vars, **fs_vars, **vo_vars, **home_vars, **fq_vars})

    anim_vars = attach_character_animation_loops(ctx)
    attach_button_hover_loops(ctx)
    build_v3_bathroom_and_breakfast_scripts(
        ctx,
        anim_vars,
        bvars,
        bbcasts,
        hw_bcasts,
        trigger_scene_school=True,
        include_show_dialogue=False,
        voiced_mode=True,
        enhanced_handzoom=has_v2_handzoom,
    )
    build_brushing_activity_scripts(
        ctx,
        anim_vars,
        bvars,
        bbcasts,
        include_breakfast_placeholder=False,
        include_aarav_prompts=False,
        include_next_button=False,
        voiced_mode=True,
    )
    build_mother_and_breakfast_character_scripts(
        ctx,
        anim_vars,
        hw_bcasts,
        include_aarav_and_germs=False,
        include_school_transition_card=False,
        include_show_dialogue=False,
        voiced_mode=True,
        include_magnify_transition=has_v2_handzoom,
    )
    build_simplified_handwashing_scripts(ctx, hw_vars, hw_bcasts)
    build_school_and_classroom_scripts(
        ctx,
        anim_vars,
        hw_bcasts,
        fs_bcasts,
        include_show_dialogue=False,
        voiced_mode=True,
        vo_vars=vo_vars,
        enhanced_classroom=has_v3,
        transition_to_home_chapter=has_home,
    )
    build_food_safety_mission_scripts(ctx, anim_vars, fs_vars, fs_bcasts, voiced_mode=True)
    if has_home:
        build_home_character_and_montage_scripts(
            ctx,
            anim_vars,
            home_vars,
            home_bcasts,
            vo_vars,
            transition_to_final_quiz=final_chapter,
        )
    if final_chapter:
        build_final_quiz_and_pledge_scripts(ctx, anim_vars, fq_vars, fq_bcasts)
        if debug_log:
            build_final_debug_controls(ctx, home_vars, fq_vars)
    build_voiced_speaker_handlers(
        ctx,
        anim_vars,
        vo_vars,
        dialogue_lines=dialogue_lines,
        handzoom_tag=handzoom_tag,
        classroom_tag=classroom_tag,
        labby_tag=labby_tag,
        enhanced_handzoom_reactions=has_v2_handzoom,
        enhanced_classroom_reactions=has_v3,
        enhanced_home_reactions=has_home,
    )
    build_voiced_ui_and_skip_controls(ctx, vo_vars)

    return project


def build_voiced_v2_project() -> ScratchProject:
    """Construct the Phase 8.2 voiced build with enhanced hand-germ conversation and magnification."""
    return build_voiced_project(voiced_v2=True)


def build_voiced_v3_project() -> ScratchProject:
    """Construct the Phase 8.3 corrected voiced build with scene guards and 14-line classroom intro."""
    return build_voiced_project(voiced_v3=True)


def build_home_project() -> ScratchProject:
    """Construct the Phase 9 Evening Home, Healthy India & Labby Conclusion build."""
    return build_voiced_project(home_chapter=True)


def build_final_project() -> ScratchProject:
    """Construct the Phase 10 complete HEALTHLAB game with Final Quiz & Health Hero Pledge."""
    return build_voiced_project(final_chapter=True)


def build_final_v2_project() -> ScratchProject:
    """Construct the Phase 10.1 corrected final HEALTHLAB release build."""
    return build_voiced_project(final_chapter=True)


def build_final_debug_project() -> ScratchProject:
    """Construct the Phase 10.1 development-only quick-test + diagnostic build."""
    return build_voiced_project(final_chapter=True, debug_log=True)


def build_dialogue_debug_project() -> ScratchProject:
    """Construct the Phase 8.3 development-only diagnostic build with debugDialogueEvents logging."""
    return build_voiced_project(voiced_v3=True, debug_log=True)


def build_handwashing_v3_project() -> ScratchProject:
    """Construct the Phase 7.2 project with Breakfast seating, Bathroom step stool & mirror alignment."""
    validate_story_data(
        lines=HANDWASH_V2_DIALOGUE_LINES,
        extra_scene_ids=("BG_Breakfast", "BG_HandZoom", "BG_Breakfast_Return"),
    )

    project = ScratchProject()

    bg_dir = PROJECT_ROOT / "src" / "assets" / "backgrounds"
    for bg_name, file_name in (
        ("BG_Intro", "bg_intro.jpg"),
        ("BG_Bedroom", "bg_bedroom.jpg"),
        ("BG_Bathroom", "bg_bathroom.jpg"),
        ("BG_Breakfast", "bg_breakfast.jpg"),
        ("BG_HandZoom", "bg_handzoom.jpg"),
        ("BG_Handwash", "bg_handwash.jpg"),
    ):
        bg_asset = project.assets.register_costume(
            name=bg_name,
            raw_bytes=(bg_dir / file_name).read_bytes(),
            data_format="jpg",
            rotation_center_x=480,
            rotation_center_y=360,
            bitmap_resolution=2,
        )
        project.stage.add_costume(bg_asset)

    aarav_costumes = register_aarav_costumes(
        project.assets,
        include_mirror_costumes=True,
        include_breakfast_costumes=True,
        include_v3_costumes=True,
    )
    mother_costumes = register_mother_costumes(project.assets)
    germ1_costumes, germ2_costumes = register_germ_costumes(project.assets)
    labby_costumes = register_labby_costumes(project.assets)
    ui_costumes = register_ui_assets(project.assets, include_germ_zoom=False)
    brushing_assets = register_brushing_assets(project.assets, include_breakfast_banner=False)
    hw_assets = register_handwashing_assets(project.assets, include_v2_assets=True)
    v3_furn = register_v3_furniture_assets(project.assets)
    controller_costume = project.assets.register_svg_text(
        "controller_icon",
        '<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24">'
        '<rect x="2" y="2" width="20" height="20" rx="5" fill="#0f766e"/></svg>',
        12,
        12,
    )

    costume_map = {
        SPRITE_AARAV: aarav_costumes,
        SPRITE_MOTHER: mother_costumes,
        SPRITE_LABBY: labby_costumes,
        SPRITE_GERM_1: germ1_costumes,
        SPRITE_GERM_2: germ2_costumes,
        "BathroomStepStool": v3_furn["BathroomStepStool"],
        "BreakfastChair": v3_furn["BreakfastChair"],
        "BreakfastTableForeground": v3_furn["BreakfastTableForeground"],
        "BreakfastPlate": v3_furn["BreakfastPlate"],
        "MirrorReflection": brushing_assets["MirrorReflection"],
        "TeethCloseUp": brushing_assets["TeethCloseUp"],
        "ItemToothbrush": brushing_assets["ItemToothbrush"],
        "ItemToothpaste": brushing_assets["ItemToothpaste"],
        "ItemSoap": brushing_assets["ItemSoap"],
        "ItemTowel": brushing_assets["ItemTowel"],
        **{z_name: brushing_assets["BrushZone"] for z_name, _, _, _ in ZONE_POSITIONS},
        "BrushingToothbrush": brushing_assets["BrushingToothbrush"],
        "BrushingFoam": brushing_assets["BrushingFoam"],
        "BrushSparkle": brushing_assets["BrushSparkle"],
        "BrushProgressBar": brushing_assets["BrushProgressBar"],
        "CompletionCard": brushing_assets["CompletionCard"],
        "ContinueBreakfastButton": brushing_assets["ContinueBreakfastButton"],
        "MagnifiedHands": hw_assets["MagnifiedHands"],
        "WaterTap": hw_assets["WaterTap"],
        "WaterStream": hw_assets["WaterStream"],
        "SoapDispenser": hw_assets["SoapDispenser"],
        "SoapBubbles": hw_assets["SoapBubbles"],
        "LeftHand": hw_assets["LeftHand"],
        "RightHand": hw_assets["RightHand"],
        "CleanTowel": hw_assets["CleanTowel"],
        "HandwashProgressBar": hw_assets["HandwashProgressBar"],
        "HandwashInstructionPanel": hw_assets["HandwashInstructionPanel"],
        "HandwashCompletionCard": hw_assets["HandwashCompletionCard"],
        "ReturnBreakfastButton": hw_assets["ReturnBreakfastButton"],
        "SchoolTransitionCard": hw_assets["SchoolTransitionCard"],
        "TitleLogo": ui_costumes["TitleLogo"],
        "DialoguePanel": ui_costumes["DialoguePanel"],
        SPRITE_START_BUTTON: ui_costumes["StartButton"],
        SPRITE_NEXT_BUTTON: ui_costumes["NextButton"],
        SPRITE_RESTART_BUTTON: ui_costumes["RestartButton"],
        "MuteButton": ui_costumes["MuteButton"],
        SPRITE_GAME_CONTROLLER: [controller_costume],
    }

    sprites: dict[str, Sprite] = {}
    for sprite_name, assets_list in costume_map.items():
        sprite = project.add_sprite(sprite_name, x=0, y=0, size=100, visible=False)
        for asset in assets_list:
            sprite.add_costume(asset)
        sprites[sprite_name] = sprite

    sounds = register_sound_effects(project.assets)
    snd_brush = register_brushing_sound(project.assets)
    hw_sounds = register_handwash_sounds(project.assets)
    for snd in (*sounds.values(), snd_brush, *hw_sounds.values()):
        sprites[SPRITE_GAME_CONTROLLER].add_sound(snd)
    for btn_name in (
        SPRITE_START_BUTTON,
        SPRITE_NEXT_BUTTON,
        SPRITE_RESTART_BUTTON,
        "MuteButton",
        "ContinueBreakfastButton",
        "ReturnBreakfastButton",
    ):
        sprites[btn_name].add_sound(sounds["snd_click"])
    sprites["ContinueBreakfastButton"].add_sound(sounds["snd_transition"])
    sprites["ReturnBreakfastButton"].add_sound(sounds["snd_transition"])
    for item_name in ("ItemToothbrush", "ItemToothpaste"):
        sprites[item_name].add_sound(sounds["snd_positive"])
    for item_name in ("ItemSoap", "ItemTowel"):
        sprites[item_name].add_sound(sounds["snd_click"])
    sprites["BrushingToothbrush"].add_sound(snd_brush)
    sprites["WaterTap"].add_sound(hw_sounds["snd_water"])
    sprites["SoapDispenser"].add_sound(hw_sounds["snd_soap"])
    sprites["HandwashProgressBar"].add_sound(hw_sounds["snd_scrub"])
    sprites["CleanTowel"].add_sound(sounds["snd_positive"])
    sprites[SPRITE_GERM_1].add_sound(sounds["snd_germ_pop"])
    sprites[SPRITE_GERM_2].add_sound(sounds["snd_germ_pop"])

    ctx = init_game_state(project, sprites, dialogue_lines=HANDWASH_V2_DIALOGUE_LINES, include_audio=True)
    bvars, bbcasts = init_brushing_state(ctx, include_monitors=False)
    hw_vars, hw_bcasts = init_handwashing_v2_state(ctx)

    build_controller_reset_scripts(ctx)
    build_stage_backdrop_scripts(ctx)
    build_controller_scene_scripts(ctx)
    build_controller_dialogue_scripts(ctx)
    build_phase7_stage_and_controller_scripts(ctx, hw_vars, hw_bcasts)
    build_hide_all_monitors_script(ctx, bvars, hw_vars)

    anim_vars = attach_character_animation_loops(ctx)
    attach_button_hover_loops(ctx)
    build_v3_bathroom_and_breakfast_scripts(ctx, anim_vars, bvars, bbcasts, hw_bcasts)
    build_brushing_activity_scripts(
        ctx,
        anim_vars,
        bvars,
        bbcasts,
        include_breakfast_placeholder=False,
        include_aarav_prompts=False,
    )
    build_mother_and_breakfast_character_scripts(ctx, anim_vars, hw_bcasts, include_aarav_and_germs=False)
    build_v2_germ_dialogue_scripts(ctx, anim_vars)
    build_simplified_handwashing_scripts(ctx, hw_vars, hw_bcasts)

    return project


def build_school_project() -> ScratchProject:
    """Construct the Phase 8 project with School, Classroom, Teacher, Classmates & Food Safety Detectives."""
    validate_story_data(
        lines=SCHOOL_DIALOGUE_LINES,
        extra_scene_ids=(
            "BG_Breakfast",
            "BG_HandZoom",
            "BG_Breakfast_Return",
            "BG_School",
            "BG_Classroom",
            "BG_Classroom_Return",
        ),
    )

    project = ScratchProject()

    bg_dir = PROJECT_ROOT / "src" / "assets" / "backgrounds"
    for bg_name, file_name in (
        ("BG_Intro", "bg_intro.jpg"),
        ("BG_Bedroom", "bg_bedroom.jpg"),
        ("BG_Bathroom", "bg_bathroom.jpg"),
        ("BG_Breakfast", "bg_breakfast.jpg"),
        ("BG_HandZoom", "bg_handzoom.jpg"),
        ("BG_Handwash", "bg_handwash.jpg"),
        ("BG_School", "bg_school.jpg"),
        ("BG_Classroom", "bg_classroom.jpg"),
        ("BG_FoodChallenge", "bg_food_challenge.jpg"),
    ):
        bg_asset = project.assets.register_costume(
            name=bg_name,
            raw_bytes=(bg_dir / file_name).read_bytes(),
            data_format="jpg",
            rotation_center_x=480,
            rotation_center_y=360,
            bitmap_resolution=2,
        )
        project.stage.add_costume(bg_asset)

    aarav_costumes = register_aarav_costumes(
        project.assets,
        include_mirror_costumes=True,
        include_breakfast_costumes=True,
        include_v3_costumes=True,
        include_school_costumes=True,
    )
    mother_costumes = register_mother_costumes(project.assets)
    teacher_costumes = register_teacher_costumes(project.assets)
    classmate_costumes = register_classmate_costumes(project.assets)
    germ1_costumes, germ2_costumes = register_germ_costumes(project.assets)
    labby_costumes = register_labby_costumes(project.assets)
    ui_costumes = register_ui_assets(project.assets, include_germ_zoom=False)
    brushing_assets = register_brushing_assets(project.assets, include_breakfast_banner=False)
    hw_assets = register_handwashing_assets(
        project.assets,
        include_v2_assets=True,
        include_school_card=False,
    )
    v3_furn = register_v3_furniture_assets(project.assets)
    school_assets = register_school_assets(project.assets)
    controller_costume = project.assets.register_svg_text(
        "controller_icon",
        '<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24">'
        '<rect x="2" y="2" width="20" height="20" rx="5" fill="#0f766e"/></svg>',
        12,
        12,
    )

    costume_map = {
        SPRITE_AARAV: aarav_costumes,
        SPRITE_MOTHER: mother_costumes,
        SPRITE_TEACHER: teacher_costumes,
        **classmate_costumes,
        SPRITE_LABBY: labby_costumes,
        SPRITE_GERM_1: germ1_costumes,
        SPRITE_GERM_2: germ2_costumes,
        "BathroomStepStool": v3_furn["BathroomStepStool"],
        "BreakfastChair": v3_furn["BreakfastChair"],
        "BreakfastTableForeground": v3_furn["BreakfastTableForeground"],
        "BreakfastPlate": v3_furn["BreakfastPlate"],
        "MirrorReflection": brushing_assets["MirrorReflection"],
        "TeethCloseUp": brushing_assets["TeethCloseUp"],
        "ItemToothbrush": brushing_assets["ItemToothbrush"],
        "ItemToothpaste": brushing_assets["ItemToothpaste"],
        "ItemSoap": brushing_assets["ItemSoap"],
        "ItemTowel": brushing_assets["ItemTowel"],
        **{z_name: brushing_assets["BrushZone"] for z_name, _, _, _ in ZONE_POSITIONS},
        "BrushingToothbrush": brushing_assets["BrushingToothbrush"],
        "BrushingFoam": brushing_assets["BrushingFoam"],
        "BrushSparkle": brushing_assets["BrushSparkle"],
        "BrushProgressBar": brushing_assets["BrushProgressBar"],
        "CompletionCard": brushing_assets["CompletionCard"],
        "ContinueBreakfastButton": brushing_assets["ContinueBreakfastButton"],
        "MagnifiedHands": hw_assets["MagnifiedHands"],
        "WaterTap": hw_assets["WaterTap"],
        "WaterStream": hw_assets["WaterStream"],
        "SoapDispenser": hw_assets["SoapDispenser"],
        "SoapBubbles": hw_assets["SoapBubbles"],
        "LeftHand": hw_assets["LeftHand"],
        "RightHand": hw_assets["RightHand"],
        "CleanTowel": hw_assets["CleanTowel"],
        "HandwashProgressBar": hw_assets["HandwashProgressBar"],
        "HandwashInstructionPanel": hw_assets["HandwashInstructionPanel"],
        "HandwashCompletionCard": hw_assets["HandwashCompletionCard"],
        "ReturnBreakfastButton": hw_assets["ReturnBreakfastButton"],
        **school_assets,
        "TitleLogo": ui_costumes["TitleLogo"],
        "DialoguePanel": ui_costumes["DialoguePanel"],
        SPRITE_START_BUTTON: ui_costumes["StartButton"],
        SPRITE_NEXT_BUTTON: ui_costumes["NextButton"],
        SPRITE_RESTART_BUTTON: ui_costumes["RestartButton"],
        "MuteButton": ui_costumes["MuteButton"],
        SPRITE_GAME_CONTROLLER: [controller_costume],
    }

    sprites: dict[str, Sprite] = {}
    for sprite_name, assets_list in costume_map.items():
        sprite = project.add_sprite(sprite_name, x=0, y=0, size=100, visible=False)
        for asset in assets_list:
            sprite.add_costume(asset)
        sprites[sprite_name] = sprite

    sounds = register_sound_effects(project.assets)
    snd_brush = register_brushing_sound(project.assets)
    hw_sounds = register_handwash_sounds(project.assets)
    sch_sounds = register_school_sounds(project.assets)
    for snd in (*sounds.values(), snd_brush, *hw_sounds.values(), *sch_sounds.values()):
        sprites[SPRITE_GAME_CONTROLLER].add_sound(snd)
    for btn_name in (
        SPRITE_START_BUTTON,
        SPRITE_NEXT_BUTTON,
        SPRITE_RESTART_BUTTON,
        "MuteButton",
        "ContinueBreakfastButton",
        "ReturnBreakfastButton",
        "StartInvestigationButton",
        "InvestigationContinueButton",
        "ReturnClassroomButton",
    ):
        sprites[btn_name].add_sound(sounds["snd_click"])
    sprites["ContinueBreakfastButton"].add_sound(sounds["snd_transition"])
    sprites["ReturnBreakfastButton"].add_sound(sounds["snd_transition"])
    sprites["ReturnClassroomButton"].add_sound(sounds["snd_transition"])
    for item_name in ("ItemToothbrush", "ItemToothpaste"):
        sprites[item_name].add_sound(sounds["snd_positive"])
    for item_name in ("ItemSoap", "ItemTowel"):
        sprites[item_name].add_sound(sounds["snd_click"])
    for n in range(1, 7):
        sprites[f"FoodCase{n}"].add_sound(sch_sounds["snd_select"])
    sprites["DetectiveAchievementCard"].add_sound(sounds["snd_positive"])
    sprites["BrushingToothbrush"].add_sound(snd_brush)
    sprites["WaterTap"].add_sound(hw_sounds["snd_water"])
    sprites["SoapDispenser"].add_sound(hw_sounds["snd_soap"])
    sprites["HandwashProgressBar"].add_sound(hw_sounds["snd_scrub"])
    sprites["CleanTowel"].add_sound(sounds["snd_positive"])
    sprites[SPRITE_GERM_1].add_sound(sounds["snd_germ_pop"])
    sprites[SPRITE_GERM_2].add_sound(sounds["snd_germ_pop"])

    ctx = init_game_state(project, sprites, dialogue_lines=SCHOOL_DIALOGUE_LINES, include_audio=True)
    bvars, bbcasts = init_brushing_state(ctx, include_monitors=False)
    hw_vars, hw_bcasts = init_handwashing_v2_state(ctx)
    fs_vars, fs_bcasts = init_food_safety_state(ctx)

    build_controller_reset_scripts(ctx)
    build_stage_backdrop_scripts(ctx)
    build_controller_scene_scripts(ctx)
    build_controller_dialogue_scripts(ctx)
    build_phase7_stage_and_controller_scripts(ctx, hw_vars, hw_bcasts)
    build_school_stage_and_controller_scripts(ctx, hw_bcasts, fs_vars, fs_bcasts)
    build_hide_all_monitors_script(ctx, bvars, {**hw_vars, **fs_vars})

    anim_vars = attach_character_animation_loops(ctx)
    attach_button_hover_loops(ctx)
    build_v3_bathroom_and_breakfast_scripts(ctx, anim_vars, bvars, bbcasts, hw_bcasts, trigger_scene_school=True)
    build_brushing_activity_scripts(
        ctx,
        anim_vars,
        bvars,
        bbcasts,
        include_breakfast_placeholder=False,
        include_aarav_prompts=False,
    )
    build_mother_and_breakfast_character_scripts(
        ctx,
        anim_vars,
        hw_bcasts,
        include_aarav_and_germs=False,
        include_school_transition_card=False,
    )
    build_v2_germ_dialogue_scripts(ctx, anim_vars)
    build_simplified_handwashing_scripts(ctx, hw_vars, hw_bcasts)
    build_school_and_classroom_scripts(ctx, anim_vars, hw_bcasts, fs_bcasts)
    build_food_safety_mission_scripts(ctx, anim_vars, fs_vars, fs_bcasts)

    return project


def build_voiced_project(
    *,
    voiced_v2: bool = False,
    voiced_v3: bool = False,
    home_chapter: bool = False,
    final_chapter: bool = False,
    debug_log: bool = False,
) -> ScratchProject:
    """Construct the Phase 8.1 / 8.2 / 8.3 / 9 / 10 fully voiced project with automatic dialogue."""
    has_home = home_chapter or final_chapter
    has_v3 = voiced_v3 or has_home
    has_v2_handzoom = voiced_v2 or has_v3
    dialogue_lines = (
        FINAL_CHAPTER_DIALOGUE_LINES
        if final_chapter
        else (
            HOME_CHAPTER_DIALOGUE_LINES
            if home_chapter
            else (
                VOICED_V3_DIALOGUE_LINES
                if voiced_v3
                else (VOICED_V2_DIALOGUE_LINES if voiced_v2 else SCHOOL_DIALOGUE_LINES)
            )
        )
    )
    handzoom_tag = "HANDZOOM_V2" if has_v2_handzoom else "HANDZOOM"
    classroom_tag = "CLASSROOM_V3" if has_v3 else "CLASSROOM"
    labby_tag = "QUIZ_INTRO" if final_chapter else "LABBYCONCLUDE"
    validate_story_data(
        lines=dialogue_lines,
        extra_scene_ids=(
            "BG_Breakfast",
            "BG_HandZoom",
            "BG_Breakfast_Return",
            "BG_School",
            "BG_Classroom",
            "BG_Classroom_Return",
            *(("BG_ReturnHome", "BG_HomeEvening", "BG_HealthyIndia", "BG_LabbyConclude") if has_home else ()),
        ),
    )

    project = ScratchProject()

    bg_dir = PROJECT_ROOT / "src" / "assets" / "backgrounds"
    for bg_name, file_name in (
        ("BG_Intro", "bg_intro.jpg"),
        ("BG_Bedroom", "bg_bedroom.jpg"),
        ("BG_Bathroom", "bg_bathroom.jpg"),
        ("BG_Breakfast", "bg_breakfast.jpg"),
        ("BG_HandZoom", "bg_handzoom.jpg"),
        ("BG_Handwash", "bg_handwash.jpg"),
        ("BG_School", "bg_school.jpg"),
        ("BG_Classroom", "bg_classroom.jpg"),
        ("BG_FoodChallenge", "bg_food_challenge.jpg"),
        *((("BG_HealthyIndia", "bg_healthy_india.jpg"),) if has_home else ()),
    ):
        bg_asset = project.assets.register_costume(
            name=bg_name,
            raw_bytes=(bg_dir / file_name).read_bytes(),
            data_format="jpg",
            rotation_center_x=480,
            rotation_center_y=360,
            bitmap_resolution=2,
        )
        project.stage.add_costume(bg_asset)

    if has_home:
        home_bgs = register_home_svg_backdrops(project.assets)
        project.stage.add_costume(home_bgs["BG_ReturnHome"])
        project.stage.add_costume(home_bgs["BG_HomeEvening"])
    if final_chapter:
        final_bgs = register_final_svg_backdrops(project.assets)
        project.stage.add_costume(final_bgs["BG_FinalQuiz"])
        project.stage.add_costume(final_bgs["BG_Pledge"])

    aarav_costumes = register_aarav_costumes(
        project.assets,
        include_mirror_costumes=True,
        include_breakfast_costumes=True,
        include_v3_costumes=True,
        include_school_costumes=True,
        include_home_costumes=has_home,
    )
    mother_costumes = register_mother_costumes(project.assets, include_home_costumes=has_home)
    teacher_costumes = register_teacher_costumes(project.assets)
    classmate_costumes = register_classmate_costumes(project.assets)
    germ1_costumes, germ2_costumes = register_germ_costumes(project.assets)
    labby_costumes = register_labby_costumes(project.assets, include_conclude_costumes=has_home)
    ui_costumes = register_ui_assets(project.assets, include_germ_zoom=False, include_skip_button=True)
    brushing_assets = register_brushing_assets(project.assets, include_breakfast_banner=False)
    hw_assets = register_handwashing_assets(
        project.assets,
        include_v2_assets=True,
        include_school_card=False,
        include_magnifying_glass=has_v2_handzoom,
    )
    v3_furn = register_v3_furniture_assets(project.assets)
    school_assets = register_school_assets(project.assets, include_blackboard=has_v3)
    home_assets = register_home_chapter_assets(project.assets) if has_home else {}
    final_assets = register_final_chapter_assets(project.assets) if final_chapter else {}
    debug_assets = register_final_debug_assets(project.assets) if (final_chapter and debug_log) else {}
    controller_costume = project.assets.register_svg_text(
        "controller_icon",
        '<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24">'
        '<rect x="2" y="2" width="20" height="20" rx="5" fill="#0f766e"/></svg>',
        12,
        12,
    )

    costume_map = {
        SPRITE_AARAV: aarav_costumes,
        SPRITE_MOTHER: mother_costumes,
        SPRITE_TEACHER: teacher_costumes,
        **classmate_costumes,
        SPRITE_LABBY: labby_costumes,
        SPRITE_GERM_1: germ1_costumes,
        SPRITE_GERM_2: germ2_costumes,
        "BathroomStepStool": v3_furn["BathroomStepStool"],
        "BreakfastChair": v3_furn["BreakfastChair"],
        "BreakfastTableForeground": v3_furn["BreakfastTableForeground"],
        "BreakfastPlate": v3_furn["BreakfastPlate"],
        "MirrorReflection": brushing_assets["MirrorReflection"],
        "TeethCloseUp": brushing_assets["TeethCloseUp"],
        "ItemToothbrush": brushing_assets["ItemToothbrush"],
        "ItemToothpaste": brushing_assets["ItemToothpaste"],
        "ItemSoap": brushing_assets["ItemSoap"],
        "ItemTowel": brushing_assets["ItemTowel"],
        **{z_name: brushing_assets["BrushZone"] for z_name, _, _, _ in ZONE_POSITIONS},
        "BrushingToothbrush": brushing_assets["BrushingToothbrush"],
        "BrushingFoam": brushing_assets["BrushingFoam"],
        "BrushSparkle": brushing_assets["BrushSparkle"],
        "BrushProgressBar": brushing_assets["BrushProgressBar"],
        "CompletionCard": brushing_assets["CompletionCard"],
        "ContinueBreakfastButton": brushing_assets["ContinueBreakfastButton"],
        "MagnifiedHands": hw_assets["MagnifiedHands"],
        "WaterTap": hw_assets["WaterTap"],
        "WaterStream": hw_assets["WaterStream"],
        "SoapDispenser": hw_assets["SoapDispenser"],
        "SoapBubbles": hw_assets["SoapBubbles"],
        "LeftHand": hw_assets["LeftHand"],
        "RightHand": hw_assets["RightHand"],
        "CleanTowel": hw_assets["CleanTowel"],
        "HandwashProgressBar": hw_assets["HandwashProgressBar"],
        "HandwashInstructionPanel": hw_assets["HandwashInstructionPanel"],
        "HandwashCompletionCard": hw_assets["HandwashCompletionCard"],
        "ReturnBreakfastButton": hw_assets["ReturnBreakfastButton"],
        **({"HandMagnifyingGlass": hw_assets["HandMagnifyingGlass"]} if has_v2_handzoom else {}),
        **school_assets,
        **home_assets,
        **final_assets,
        **debug_assets,
        "TitleLogo": ui_costumes["TitleLogo"],
        "DialoguePanel": ui_costumes["DialoguePanel"],
        SPRITE_START_BUTTON: ui_costumes["StartButton"],
        SPRITE_NEXT_BUTTON: ui_costumes["NextButton"],
        SPRITE_RESTART_BUTTON: ui_costumes["RestartButton"],
        "MuteButton": ui_costumes["MuteButton"],
        "SkipDialogueButton": ui_costumes["SkipDialogueButton"],
        SPRITE_GAME_CONTROLLER: [controller_costume],
    }

    sprites: dict[str, Sprite] = {}
    for sprite_name, assets_list in costume_map.items():
        sprite = project.add_sprite(sprite_name, x=0, y=0, size=100, visible=False)
        for asset in assets_list:
            sprite.add_costume(asset)
        sprites[sprite_name] = sprite

    # Register SFX + all 65 voiceover MP3s on speaking sprites
    sounds = register_sound_effects(project.assets)
    snd_brush = register_brushing_sound(project.assets)
    hw_sounds = register_handwash_sounds(project.assets)
    sch_sounds = register_school_sounds(project.assets)
    for snd in (*sounds.values(), snd_brush, *hw_sounds.values(), *sch_sounds.values()):
        sprites[SPRITE_GAME_CONTROLLER].add_sound(snd)
    for btn_name in (
        SPRITE_START_BUTTON,
        SPRITE_NEXT_BUTTON,
        SPRITE_RESTART_BUTTON,
        "MuteButton",
        "SkipDialogueButton",
        "ContinueBreakfastButton",
        "ReturnBreakfastButton",
        "StartInvestigationButton",
        "InvestigationContinueButton",
        "ReturnClassroomButton",
    ):
        sprites[btn_name].add_sound(sounds["snd_click"])
    sprites["ContinueBreakfastButton"].add_sound(sounds["snd_transition"])
    sprites["ReturnBreakfastButton"].add_sound(sounds["snd_transition"])
    sprites["ReturnClassroomButton"].add_sound(sounds["snd_transition"])
    for item_name in ("ItemToothbrush", "ItemToothpaste"):
        sprites[item_name].add_sound(sounds["snd_positive"])
    for item_name in ("ItemSoap", "ItemTowel"):
        sprites[item_name].add_sound(sounds["snd_click"])
    for n in range(1, 7):
        sprites[f"FoodCase{n}"].add_sound(sch_sounds["snd_select"])
    sprites["DetectiveAchievementCard"].add_sound(sounds["snd_positive"])
    sprites["BrushingToothbrush"].add_sound(snd_brush)
    sprites["WaterTap"].add_sound(hw_sounds["snd_water"])
    sprites["SoapDispenser"].add_sound(hw_sounds["snd_soap"])
    sprites["HandwashProgressBar"].add_sound(hw_sounds["snd_scrub"])
    sprites["CleanTowel"].add_sound(sounds["snd_positive"])
    sprites[SPRITE_GERM_1].add_sound(sounds["snd_germ_pop"])
    sprites[SPRITE_GERM_2].add_sound(sounds["snd_germ_pop"])
    if has_home:
        sprites["HealthyIndiaBanner"].add_sound(sounds["snd_positive"])
        sprites["Phase10TransitionCard"].add_sound(sounds["snd_positive"])
    if final_chapter:
        for s_name in ("StartChallengeButton", "IPromiseButton"):
            sprites[s_name].add_sound(sounds["snd_click"])
        for s_name in ("QuizCompleteCard", "PledgeBrushing", "PledgeHandwashing", "PledgeFoodSafety", "IPromiseButton", "ClosingMessageCard"):
            sprites[s_name].add_sound(sounds["snd_positive"])
        sprites[SPRITE_LABBY].add_sound(sounds["snd_positive"])
        sprites[SPRITE_LABBY].add_sound(sch_sounds["snd_wrong"])

    register_all_voice_assets(
        project,
        sprites,
        dialogue_lines=dialogue_lines,
        handzoom_tag=handzoom_tag,
        classroom_tag=classroom_tag,
        labby_tag=labby_tag,
        include_phase10=final_chapter,
    )

    ctx = init_game_state(project, sprites, dialogue_lines=dialogue_lines, include_audio=True)
    bvars, bbcasts = init_brushing_state(ctx, include_monitors=False)
    hw_vars, hw_bcasts = init_handwashing_v2_state(ctx)
    fs_vars, fs_bcasts = init_food_safety_state(ctx)
    vo_vars, audio_ids_list, start_auto_bcast = init_voiced_dialogue_state(
        ctx,
        dialogue_lines=dialogue_lines,
        handzoom_tag=handzoom_tag,
        classroom_tag=classroom_tag,
        labby_tag=labby_tag,
        include_scene_guards=has_v3,
        include_debug_log=debug_log,
    )
    home_vars, home_bcasts = init_home_chapter_state(ctx) if has_home else ({}, {})
    fq_vars, fq_bcasts = init_final_chapter_state(ctx) if final_chapter else ({}, {})
    if has_home:
        ctx.broadcasts["SCENE_PLEDGE"] = project.stage.add_broadcast("SCENE_PLEDGE")

    build_controller_reset_scripts(ctx)
    build_stage_backdrop_scripts(ctx)
    build_controller_scene_scripts(ctx)
    build_phase7_stage_and_controller_scripts(
        ctx,
        hw_vars,
        hw_bcasts,
        include_magnify_transition=has_v2_handzoom,
        vo_vars=vo_vars,
        use_explicit_hand_germ_guard=has_v3,
    )
    build_school_stage_and_controller_scripts(
        ctx,
        hw_bcasts,
        fs_vars,
        fs_bcasts,
        vo_vars=vo_vars,
        use_explicit_classroom_guard=has_v3,
    )
    if has_home:
        build_home_stage_and_controller_scripts(
            ctx,
            home_vars,
            home_bcasts,
            vo_vars,
            transition_to_final_quiz=final_chapter,
        )
    if final_chapter:
        build_final_stage_and_controller_scripts(ctx, fq_vars, fq_bcasts, home_vars, home_bcasts, vo_vars)
    build_voiced_auto_dialogue_controller(
        ctx,
        vo_vars,
        audio_ids_list,
        start_auto_bcast,
        include_scene_guards=has_v3,
        include_debug_log=debug_log,
        home_vars=home_vars if has_home else None,
        home_bcasts=home_bcasts if has_home else None,
    )
    build_hide_all_monitors_script(ctx, bvars, {**hw_vars, **fs_vars, **vo_vars, **home_vars, **fq_vars})

    anim_vars = attach_character_animation_loops(ctx)
    attach_button_hover_loops(ctx)
    build_v3_bathroom_and_breakfast_scripts(
        ctx,
        anim_vars,
        bvars,
        bbcasts,
        hw_bcasts,
        trigger_scene_school=True,
        include_show_dialogue=False,
        voiced_mode=True,
        enhanced_handzoom=has_v2_handzoom,
    )
    build_brushing_activity_scripts(
        ctx,
        anim_vars,
        bvars,
        bbcasts,
        include_breakfast_placeholder=False,
        include_aarav_prompts=False,
        include_next_button=False,
        voiced_mode=True,
    )
    build_mother_and_breakfast_character_scripts(
        ctx,
        anim_vars,
        hw_bcasts,
        include_aarav_and_germs=False,
        include_school_transition_card=False,
        include_show_dialogue=False,
        voiced_mode=True,
        include_magnify_transition=has_v2_handzoom,
    )
    build_simplified_handwashing_scripts(ctx, hw_vars, hw_bcasts)
    build_school_and_classroom_scripts(
        ctx,
        anim_vars,
        hw_bcasts,
        fs_bcasts,
        include_show_dialogue=False,
        voiced_mode=True,
        vo_vars=vo_vars,
        enhanced_classroom=has_v3,
        transition_to_home_chapter=has_home,
    )
    build_food_safety_mission_scripts(ctx, anim_vars, fs_vars, fs_bcasts, voiced_mode=True)
    if has_home:
        build_home_character_and_montage_scripts(
            ctx,
            anim_vars,
            home_vars,
            home_bcasts,
            vo_vars,
            transition_to_final_quiz=final_chapter,
        )
    if final_chapter:
        build_final_quiz_and_pledge_scripts(ctx, anim_vars, fq_vars, fq_bcasts)
        if debug_log:
            build_final_debug_controls(ctx, home_vars, fq_vars)
    build_voiced_speaker_handlers(
        ctx,
        anim_vars,
        vo_vars,
        dialogue_lines=dialogue_lines,
        handzoom_tag=handzoom_tag,
        classroom_tag=classroom_tag,
        labby_tag=labby_tag,
        enhanced_handzoom_reactions=has_v2_handzoom,
        enhanced_classroom_reactions=has_v3,
        enhanced_home_reactions=has_home,
    )
    build_voiced_ui_and_skip_controls(ctx, vo_vars)

    return project


def build_voiced_v2_project() -> ScratchProject:
    """Construct the Phase 8.2 voiced build with enhanced hand-germ conversation and magnification."""
    return build_voiced_project(voiced_v2=True)


def build_voiced_v3_project() -> ScratchProject:
    """Construct the Phase 8.3 corrected voiced build with scene guards and 14-line classroom intro."""
    return build_voiced_project(voiced_v3=True)


def build_home_project() -> ScratchProject:
    """Construct the Phase 9 Evening Home, Healthy India & Labby Conclusion build."""
    return build_voiced_project(home_chapter=True)


def build_final_project() -> ScratchProject:
    """Construct the Phase 10 complete HEALTHLAB game with Final Quiz & Health Hero Pledge."""
    return build_voiced_project(final_chapter=True)


def build_final_v2_project() -> ScratchProject:
    """Construct the Phase 10.1 corrected final HEALTHLAB release build."""
    return build_voiced_project(final_chapter=True)


def build_final_debug_project() -> ScratchProject:
    """Construct the Phase 10.1 development-only quick-test + diagnostic build."""
    return build_voiced_project(final_chapter=True, debug_log=True)


def build_dialogue_debug_project() -> ScratchProject:
    """Construct the Phase 8.3 development-only diagnostic build with debugDialogueEvents logging."""
    return build_voiced_project(voiced_v3=True, debug_log=True)


def _print_summary(project: ScratchProject, packaged_path: Path) -> None:
    all_targets = [project.stage, *project.sprites]
    total_blocks = sum(len(t.blocks) for t in all_targets)
    total_top_level = sum(
        sum(1 for b in t.blocks.values() if b.get("topLevel") is True) for t in all_targets
    )
    total_costumes = sum(len(s.costumes) for s in project.sprites)
    archive_size = packaged_path.stat().st_size

    print(f"Built and validated: {packaged_path}")
    print(f"  Targets:           {len(all_targets)} (1 Stage, {len(project.sprites)} Sprites)")
    print(f"  Backdrops:         {len(project.stage.costumes)}")
    print(f"  Sprite costumes:   {total_costumes}")
    print(f"  Scratch blocks:    {total_blocks}")
    print(f"  Top-level scripts: {total_top_level}")
    print(f"  Global variables:  {len(project.stage.variables)}")
    print(f"  Global lists:      {len(project.stage.lists)}")
    print(f"  Broadcasts:        {len(project.stage.broadcasts)}")
    print(f"  Packaged assets:   {len(project.assets.get_all_assets())}")
    print(f"  Archive size:      {archive_size} bytes")


def main(argv: list[str] | None = None) -> Path:
    """Build, validate, and package the requested HEALTHLAB .sb3 target."""
    parser = argparse.ArgumentParser(description="Build HEALTHLAB native Scratch 3 (.sb3) projects.")
    parser.add_argument(
        "--target",
        choices=("poc", "framework", "visual", "brushing", "handwashing", "handwashing_v2", "handwashing_v3", "school", "voiced", "voiced_v2", "voiced_v3", "home", "final", "final_v2", "final_debug", "dialogue_debug"),
        default="framework",
        help="Which SB3 artifact to build (default: framework).",
    )
    args = parser.parse_args(argv)

    if args.target == "poc":
        output_path = PROJECT_ROOT / "dist" / "healthlab_poc.sb3"
        project = build_poc_project()
    elif args.target == "visual":
        output_path = PROJECT_ROOT / "dist" / "healthlab_visual.sb3"
        project = build_visual_project()
    elif args.target == "brushing":
        output_path = PROJECT_ROOT / "dist" / "healthlab_brushing.sb3"
        project = build_brushing_project()
    elif args.target == "handwashing":
        output_path = PROJECT_ROOT / "dist" / "healthlab_handwashing.sb3"
        project = build_handwashing_project()
    elif args.target == "handwashing_v2":
        output_path = PROJECT_ROOT / "dist" / "healthlab_handwashing_v2.sb3"
        project = build_handwashing_v2_project()
    elif args.target == "handwashing_v3":
        output_path = PROJECT_ROOT / "dist" / "healthlab_handwashing_v3.sb3"
        project = build_handwashing_v3_project()
    elif args.target == "school":
        output_path = PROJECT_ROOT / "dist" / "healthlab_school.sb3"
        project = build_school_project()
    elif args.target == "voiced":
        output_path = PROJECT_ROOT / "dist" / "healthlab_voiced.sb3"
        project = build_voiced_project()
    elif args.target == "voiced_v2":
        output_path = PROJECT_ROOT / "dist" / "healthlab_voiced_v2.sb3"
        project = build_voiced_v2_project()
    elif args.target == "voiced_v3":
        output_path = PROJECT_ROOT / "dist" / "healthlab_voiced_v3.sb3"
        project = build_voiced_v3_project()
    elif args.target == "home":
        output_path = PROJECT_ROOT / "dist" / "healthlab_home.sb3"
        project = build_home_project()
    elif args.target == "final":
        output_path = PROJECT_ROOT / "dist" / "healthlab_final.sb3"
        project = build_final_project()
    elif args.target == "final_v2":
        output_path = PROJECT_ROOT / "dist" / "healthlab_final_v2.sb3"
        project = build_final_v2_project()
    elif args.target == "final_debug":
        output_path = PROJECT_ROOT / "dist" / "healthlab_final_debug.sb3"
        project = build_final_debug_project()
    elif args.target == "dialogue_debug":
        output_path = PROJECT_ROOT / "dist" / "healthlab_dialogue_debug.sb3"
        project = build_dialogue_debug_project()
    else:
        output_path = PROJECT_ROOT / "dist" / "healthlab_framework.sb3"
        project = build_framework_project()

    packaged_path = package_sb3(project, output_path)
    _print_summary(project, packaged_path)
    return packaged_path


if __name__ == "__main__":
    main()
