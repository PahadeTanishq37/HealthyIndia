"""Native Scratch navigation button scripts (StartButton, NextButton, RestartButton)."""

from __future__ import annotations

from src.game.constants import SPRITE_NEXT_BUTTON, SPRITE_RESTART_BUTTON, SPRITE_START_BUTTON
from src.game.game_state import GameContext
from src.scratch.blocks import BlockBuilder, var_reporter


def build_navigation_scripts(ctx: GameContext) -> None:
    """Attach native click and visibility scripts to StartButton, NextButton, and RestartButton."""
    lock_var = var_reporter(ctx.vars["transitionLock"])
    active_var = var_reporter(ctx.vars["dialogueActive"])
    scene_var = var_reporter(ctx.vars["currentScene"])

    # --- StartButton ---
    start_bb = BlockBuilder(ctx.sprites[SPRITE_START_BUTTON], ctx.project.ids)
    start_bb.add_script(
        [
            start_bb.when_sprite_clicked(),
            start_bb.if_then(
                start_bb.equals(lock_var, 0),
                [start_bb.broadcast(ctx.broadcasts["START_GAME"])],
            ),
        ],
        x=60,
        y=60,
    )
    start_bb.add_script(
        [
            start_bb.when_broadcast_received(ctx.broadcasts["SCENE_ENTER"]),
            start_bb.if_else(
                start_bb.equals(scene_var, "BG_Intro"),
                [start_bb.go_to_xy(0, -60), start_bb.show()],
                [start_bb.hide()],
            ),
        ],
        x=60,
        y=240,
    )
    start_bb.add_script(
        [
            start_bb.when_broadcast_received(ctx.broadcasts["SCENE_EXIT"]),
            start_bb.hide(),
        ],
        x=60,
        y=460,
    )

    # --- NextButton ---
    next_bb = BlockBuilder(ctx.sprites[SPRITE_NEXT_BUTTON], ctx.project.ids)
    next_bb.add_script(
        [
            next_bb.when_sprite_clicked(),
            next_bb.if_then(
                next_bb.op_and(next_bb.equals(lock_var, 0), next_bb.equals(active_var, 1)),
                [next_bb.broadcast(ctx.broadcasts["NEXT_DIALOGUE"])],
            ),
        ],
        x=60,
        y=60,
    )
    next_bb.add_script(
        [
            next_bb.when_broadcast_received(ctx.broadcasts["SHOW_DIALOGUE"]),
            next_bb.if_then(
                next_bb.equals(active_var, 1),
                [next_bb.go_to_xy(155, -135), next_bb.show()],
            ),
        ],
        x=60,
        y=240,
    )
    next_bb.add_script(
        [
            next_bb.when_broadcast_received(ctx.broadcasts["SCENE_EXIT"]),
            next_bb.hide(),
        ],
        x=60,
        y=440,
    )
    next_bb.add_script(
        [
            next_bb.when_broadcast_received(ctx.broadcasts["DIALOGUE_COMPLETE"]),
            next_bb.hide(),
        ],
        x=60,
        y=580,
    )

    # --- RestartButton ---
    restart_bb = BlockBuilder(ctx.sprites[SPRITE_RESTART_BUTTON], ctx.project.ids)
    restart_bb.add_script(
        [
            restart_bb.when_sprite_clicked(),
            restart_bb.if_then(
                restart_bb.equals(lock_var, 0),
                [restart_bb.broadcast(ctx.broadcasts["RESET_GAME"])],
            ),
        ],
        x=60,
        y=60,
    )
    restart_bb.add_script(
        [
            restart_bb.when_broadcast_received(ctx.broadcasts["SCENE_EXIT"]),
            restart_bb.hide(),
        ],
        x=60,
        y=240,
    )
    restart_bb.add_script(
        [
            restart_bb.when_broadcast_received(ctx.broadcasts["DIALOGUE_COMPLETE"]),
            restart_bb.if_then(
                restart_bb.equals(scene_var, "BG_Bathroom"),
                [restart_bb.go_to_xy(0, -135), restart_bb.show()],
            ),
        ],
        x=60,
        y=380,
    )
