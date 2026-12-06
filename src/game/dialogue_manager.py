"""Native Scratch list-driven dialogue manager and per-speaker handlers."""

from __future__ import annotations

from src.game.constants import SPEAKER_AARAV, SPEAKER_GERM, SPEAKER_LABBY, SPRITE_AARAV, SPRITE_GERM_1, SPRITE_LABBY
from src.game.game_state import GameContext
from src.scratch.blocks import BlockBuilder, BlockNode, var_reporter


def build_start_scene_dialogue_blocks(ctx: GameContext, bb: BlockBuilder) -> list[BlockNode]:
    """Return blocks that locate the first dialogue line for currentScene and show it."""
    idx_var = var_reporter(ctx.vars["dialogueIndex"])
    scene_var = var_reporter(ctx.vars["currentScene"])

    return [
        bb.set_variable(ctx.vars["dialogueIndex"], 1),
        bb.repeat_until(
            bb.op_or(
                bb.gt(idx_var, bb.length_of_list(ctx.dialogue_scenes)),
                bb.equals(bb.item_of_list(ctx.dialogue_scenes, idx_var), scene_var),
            ),
            [bb.change_variable(ctx.vars["dialogueIndex"], 1)],
        ),
        bb.if_else(
            bb.op_not(bb.gt(idx_var, bb.length_of_list(ctx.dialogue_scenes))),
            [
                bb.set_variable(ctx.vars["dialogueActive"], 1),
                bb.broadcast(ctx.broadcasts["START_AUTO_DIALOGUE"])
                if "START_AUTO_DIALOGUE" in ctx.broadcasts
                else bb.broadcast_and_wait(ctx.broadcasts["SHOW_DIALOGUE"]),
            ],
            [bb.set_variable(ctx.vars["dialogueActive"], 0)],
        ),
    ]


def build_controller_dialogue_scripts(ctx: GameContext) -> None:
    """Add NEXT_DIALOGUE progression script on GameController."""
    controller = ctx.sprites["GameController"]
    bb = BlockBuilder(controller, ctx.project.ids)

    idx_var = var_reporter(ctx.vars["dialogueIndex"])
    scene_var = var_reporter(ctx.vars["currentScene"])
    lock_var = var_reporter(ctx.vars["transitionLock"])
    active_var = var_reporter(ctx.vars["dialogueActive"])
    list_len = bb.length_of_list(ctx.dialogue_scenes)

    bb.add_script(
        [
            bb.when_broadcast_received(ctx.broadcasts["NEXT_DIALOGUE"]),
            bb.if_then(
                bb.op_and(bb.equals(lock_var, 0), bb.equals(active_var, 1)),
                [
                    bb.set_variable(ctx.vars["transitionLock"], 1),
                    bb.change_variable(ctx.vars["dialogueIndex"], 1),
                    bb.if_else(
                        bb.op_and(
                            bb.op_not(bb.gt(idx_var, list_len)),
                            bb.equals(bb.item_of_list(ctx.dialogue_scenes, idx_var), scene_var),
                        ),
                        [bb.broadcast_and_wait(ctx.broadcasts["SHOW_DIALOGUE"])],
                        [
                            bb.set_variable(ctx.vars["dialogueActive"], 0),
                            bb.broadcast_and_wait(ctx.broadcasts["DIALOGUE_COMPLETE"]),
                        ],
                    ),
                    bb.set_variable(ctx.vars["transitionLock"], 0),
                ],
            ),
        ],
        x=420,
        y=760,
    )


def build_speaker_dialogue_scripts(ctx: GameContext) -> None:
    """Add SHOW_DIALOGUE listeners to speaking sprites (Aarav, Germ1, Labby)."""
    idx_var = var_reporter(ctx.vars["dialogueIndex"])

    speaker_map = {
        SPRITE_AARAV: (SPEAKER_AARAV, 440),
        SPRITE_GERM_1: (SPEAKER_GERM, 440),
        SPRITE_LABBY: (SPEAKER_LABBY, 440),
    }
    for sprite_name, (speaker_tag, y_pos) in speaker_map.items():
        bb = BlockBuilder(ctx.sprites[sprite_name], ctx.project.ids)
        bb.add_script(
            [
                bb.when_broadcast_received(ctx.broadcasts["SHOW_DIALOGUE"]),
                bb.if_else(
                    bb.equals(bb.item_of_list(ctx.dialogue_speakers, idx_var), speaker_tag),
                    [bb.say(bb.item_of_list(ctx.dialogue_texts, idx_var))],
                    [bb.say("")],
                ),
            ],
            x=60,
            y=y_pos,
        )
