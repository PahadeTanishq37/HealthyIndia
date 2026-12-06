"""Native Scratch scene transition and character visibility management."""

from __future__ import annotations

from src.game.constants import CHARACTER_SPRITES, SPRITE_AARAV, SPRITE_GERM_1, SPRITE_GERM_2
from src.game.dialogue_manager import build_start_scene_dialogue_blocks
from src.game.game_state import GameContext
from src.scratch.blocks import BlockBuilder, BlockNode, var_reporter


def build_scene_transition_sequence(ctx: GameContext, bb: BlockBuilder, target_scene: str) -> list[BlockNode]:
    """Return the native Scratch blocks for a locked, synchronized scene transition."""
    return [
        bb.set_variable(ctx.vars["transitionLock"], 1),
        bb.broadcast_and_wait(ctx.broadcasts["SCENE_EXIT"]),
        bb.set_variable(ctx.vars["currentScene"], target_scene),
        bb.broadcast_and_wait(ctx.broadcasts["SCENE_ENTER"]),
        *build_start_scene_dialogue_blocks(ctx, bb),
        bb.set_variable(ctx.vars["transitionLock"], 0),
    ]


def build_stage_backdrop_scripts(ctx: GameContext) -> None:
    """Add Stage script to switch backdrops on SCENE_ENTER."""
    bb = BlockBuilder(ctx.project.stage, ctx.project.ids)
    scene_var = var_reporter(ctx.vars["currentScene"])

    bb.add_script(
        [
            bb.when_broadcast_received(ctx.broadcasts["SCENE_ENTER"]),
            bb.if_then(bb.equals(scene_var, "BG_Intro"), [bb.switch_backdrop_to("BG_Intro")]),
            bb.if_then(bb.equals(scene_var, "BG_Bedroom"), [bb.switch_backdrop_to("BG_Bedroom")]),
            bb.if_then(bb.equals(scene_var, "BG_Bathroom"), [bb.switch_backdrop_to("BG_Bathroom")]),
        ],
        x=60,
        y=60,
    )


def build_controller_scene_scripts(ctx: GameContext) -> None:
    """Add START_GAME and DIALOGUE_COMPLETE scene-transition scripts on GameController."""
    controller = ctx.sprites["GameController"]
    bb = BlockBuilder(controller, ctx.project.ids)
    lock_var = var_reporter(ctx.vars["transitionLock"])
    scene_var = var_reporter(ctx.vars["currentScene"])

    # Start button triggers BG_Bedroom transition when unlocked
    bb.add_script(
        [
            bb.when_broadcast_received(ctx.broadcasts["START_GAME"]),
            bb.if_then(
                bb.equals(lock_var, 0),
                build_scene_transition_sequence(ctx, bb, "BG_Bedroom"),
            ),
        ],
        x=420,
        y=60,
    )

    # Completing dialogue advances BG_Bedroom -> BG_Bathroom
    bb.add_script(
        [
            bb.when_broadcast_received(ctx.broadcasts["DIALOGUE_COMPLETE"]),
            bb.if_then(
                bb.equals(scene_var, "BG_Bedroom"),
                build_scene_transition_sequence(ctx, bb, "BG_Bathroom"),
            ),
        ],
        x=420,
        y=440,
    )


def build_character_scene_scripts(ctx: GameContext) -> None:
    """Add SCENE_EXIT and SCENE_ENTER visibility/position/costume scripts on character sprites."""
    scene_var = var_reporter(ctx.vars["currentScene"])

    for sprite_name in CHARACTER_SPRITES:
        sprite = ctx.sprites[sprite_name]
        bb = BlockBuilder(sprite, ctx.project.ids)

        # Every character hides and clears its speech bubble on SCENE_EXIT
        bb.add_script(
            [
                bb.when_broadcast_received(ctx.broadcasts["SCENE_EXIT"]),
                bb.say(""),
                bb.hide(),
            ],
            x=60,
            y=60,
        )

    # Aarav: visible in BG_Bedroom (idle) and BG_Bathroom (surprised)
    aarav_bb = BlockBuilder(ctx.sprites[SPRITE_AARAV], ctx.project.ids)
    aarav_bb.add_script(
        [
            aarav_bb.when_broadcast_received(ctx.broadcasts["SCENE_ENTER"]),
            aarav_bb.if_else(
                aarav_bb.equals(scene_var, "BG_Bedroom"),
                [
                    aarav_bb.switch_costume_to("aarav_idle"),
                    aarav_bb.go_to_xy(-60, -45),
                    aarav_bb.show(),
                ],
                [
                    aarav_bb.if_else(
                        aarav_bb.equals(scene_var, "BG_Bathroom"),
                        [
                            aarav_bb.switch_costume_to("aarav_surprised"),
                            aarav_bb.go_to_xy(-85, -45),
                            aarav_bb.show(),
                        ],
                        [aarav_bb.hide()],
                    )
                ],
            ),
        ],
        x=60,
        y=240,
    )

    # Aarav displays the demo completion message at the end of BG_Bathroom
    aarav_bb.add_script(
        [
            aarav_bb.when_broadcast_received(ctx.broadcasts["DIALOGUE_COMPLETE"]),
            aarav_bb.if_then(
                aarav_bb.equals(scene_var, "BG_Bathroom"),
                [aarav_bb.say("Demo complete! Click Restart to play again.")],
            ),
        ],
        x=60,
        y=620,
    )

    # Germ1 & Germ2: visible only in BG_Bathroom
    germ_positions = {SPRITE_GERM_1: (75, -20), SPRITE_GERM_2: (145, -40)}
    for germ_name, (gx, gy) in germ_positions.items():
        germ_bb = BlockBuilder(ctx.sprites[germ_name], ctx.project.ids)
        germ_bb.add_script(
            [
                germ_bb.when_broadcast_received(ctx.broadcasts["SCENE_ENTER"]),
                germ_bb.if_else(
                    germ_bb.equals(scene_var, "BG_Bathroom"),
                    [germ_bb.go_to_xy(gx, gy), germ_bb.show()],
                    [germ_bb.hide()],
                ),
            ],
            x=60,
            y=240,
        )

    # Labby: hidden in all 3 demo scenes (ready for future scenes)
    labby_bb = BlockBuilder(ctx.sprites["Labby"], ctx.project.ids)
    labby_bb.add_script(
        [
            labby_bb.when_broadcast_received(ctx.broadcasts["SCENE_ENTER"]),
            labby_bb.hide(),
        ],
        x=60,
        y=240,
    )
