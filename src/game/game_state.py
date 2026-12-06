"""Global Scratch variables, broadcasts, dialogue lists, and reset scripts."""

from __future__ import annotations

from dataclasses import dataclass

from src.game.constants import (
    ALL_PLANNED_BROADCASTS,
    LIST_DIALOGUE_SCENES,
    LIST_DIALOGUE_SPEAKERS,
    LIST_DIALOGUE_TEXTS,
)
from src.game.story_data import DEMO_DIALOGUE_LINES, DialogueLine
from src.scratch.blocks import BlockBuilder
from src.scratch.project import BroadcastRef, ListRef, ScratchProject, Sprite, VarRef


@dataclass(frozen=True)
class GameContext:
    """Holds typed references to all global Stage variables, lists, broadcasts, and sprites."""

    project: ScratchProject
    vars: dict[str, VarRef]
    broadcasts: dict[str, BroadcastRef]
    dialogue_scenes: ListRef
    dialogue_speakers: ListRef
    dialogue_texts: ListRef
    sprites: dict[str, Sprite]


def init_game_state(
    project: ScratchProject,
    sprites: dict[str, Sprite],
    dialogue_lines: tuple[DialogueLine, ...] = DEMO_DIALOGUE_LINES,
    *,
    include_audio: bool = False,
) -> GameContext:
    """Register all Stage-level variables, broadcasts, and parallel dialogue lists."""
    stage = project.stage

    initial_vars: dict[str, object] = {
        "currentScene": "BG_Intro",
        "dialogueIndex": 0,
        "dialogueActive": 0,
        "transitionLock": 0,
        "gameScore": 0,
        "brushScore": 0,
        "handwashScore": 0,
        "foodSafetyScore": 0,
        "quizScore": 0,
        "selectedChoice": "",
        "foundItems": 0,
        "totalFoodItems": 6,
    }
    if include_audio:
        initial_vars["audioMuted"] = 0
    var_refs = {name: stage.add_variable(name, initial_value=val) for name, val in initial_vars.items()}

    # Development-only monitors remain hidden during normal gameplay
    project.add_variable_monitor(var_refs["currentScene"], x=10, y=10, visible=False)
    project.add_variable_monitor(var_refs["gameScore"], x=10, y=40, visible=False)

    bcast_refs = {name: stage.add_broadcast(name) for name in ALL_PLANNED_BROADCASTS}

    scenes_list = stage.add_list(LIST_DIALOGUE_SCENES, [line.scene_id for line in dialogue_lines])
    speakers_list = stage.add_list(LIST_DIALOGUE_SPEAKERS, [line.speaker for line in dialogue_lines])
    texts_list = stage.add_list(LIST_DIALOGUE_TEXTS, [line.text for line in dialogue_lines])

    return GameContext(
        project=project,
        vars=var_refs,
        broadcasts=bcast_refs,
        dialogue_scenes=scenes_list,
        dialogue_speakers=speakers_list,
        dialogue_texts=texts_list,
        sprites=sprites,
    )


def build_controller_reset_scripts(ctx: GameContext) -> None:
    """Add Green Flag and RESET_GAME initialization scripts to GameController."""
    controller = ctx.sprites["GameController"]
    bb = BlockBuilder(controller, ctx.project.ids)

    # Green Flag delegates cleanly to RESET_GAME so reset logic lives in one place
    bb.add_script(
        [
            bb.when_flag_clicked(),
            bb.hide(),
            bb.broadcast(ctx.broadcasts["RESET_GAME"]),
        ],
        x=60,
        y=60,
    )

    bb.add_script(
        [
            bb.when_broadcast_received(ctx.broadcasts["RESET_GAME"]),
            bb.hide(),
            bb.set_variable(ctx.vars["transitionLock"], 1),
            bb.broadcast_and_wait(ctx.broadcasts["SCENE_EXIT"]),
            bb.set_variable(ctx.vars["gameScore"], 0),
            bb.set_variable(ctx.vars["brushScore"], 0),
            bb.set_variable(ctx.vars["handwashScore"], 0),
            bb.set_variable(ctx.vars["foodSafetyScore"], 0),
            bb.set_variable(ctx.vars["quizScore"], 0),
            bb.set_variable(ctx.vars["foundItems"], 0),
            bb.set_variable(ctx.vars["totalFoodItems"], 6),
            bb.set_variable(ctx.vars["selectedChoice"], ""),
            bb.set_variable(ctx.vars["dialogueIndex"], 0),
            bb.set_variable(ctx.vars["dialogueActive"], 0),
            bb.set_variable(ctx.vars["currentScene"], "BG_Intro"),
            bb.broadcast_and_wait(ctx.broadcasts["SCENE_ENTER"]),
            bb.set_variable(ctx.vars["transitionLock"], 0),
        ],
        x=60,
        y=240,
    )
