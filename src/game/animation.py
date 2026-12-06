"""Reusable native Scratch 3 character and UI animation scripts."""

from __future__ import annotations

from src.game.constants import (
    SPRITE_AARAV,
    SPRITE_GERM_1,
    SPRITE_GERM_2,
    SPRITE_NEXT_BUTTON,
    SPRITE_RESTART_BUTTON,
    SPRITE_START_BUTTON,
)
from src.game.game_state import GameContext
from src.scratch.blocks import BlockBuilder, BlockNode, var_reporter
from src.scratch.project import VarRef


def attach_character_animation_loops(ctx: GameContext) -> dict[str, VarRef]:
    """Add sprite-local animState variables and non-blocking forever animation loops."""
    anim_vars: dict[str, VarRef] = {}

    # --- Aarav Animation Loop ---
    aarav = ctx.sprites[SPRITE_AARAV]
    aarav_anim = aarav.add_variable("animState", initial_value="hidden")
    anim_vars[SPRITE_AARAV] = aarav_anim
    abb = BlockBuilder(aarav, ctx.project.ids)
    a_state = var_reporter(aarav_anim)

    abb.add_script(
        [
            abb.when_flag_clicked(),
            abb.forever(
                [
                    abb.if_else(
                        abb.equals(a_state, "walk"),
                        [
                            abb.switch_costume_to("aarav_walk_1"),
                            abb.wait(0.1),
                            abb.switch_costume_to("aarav_walk_2"),
                            abb.wait(0.1),
                            abb.switch_costume_to("aarav_walk_3"),
                            abb.wait(0.1),
                            abb.switch_costume_to("aarav_walk_4"),
                            abb.wait(0.1),
                        ],
                        [
                            abb.if_else(
                                abb.equals(a_state, "talk"),
                                [
                                    abb.switch_costume_to("aarav_talking_1"),
                                    abb.wait(0.12),
                                    abb.switch_costume_to("aarav_talking_2"),
                                    abb.wait(0.12),
                                    abb.switch_costume_to("aarav_talking_3"),
                                    abb.wait(0.12),
                                ],
                                [
                                    abb.if_else(
                                        abb.equals(a_state, "surprised"),
                                        [
                                            abb.switch_costume_to("aarav_surprised"),
                                            abb.wait(0.15),
                                        ],
                                        [
                                            abb.if_else(
                                                abb.equals(a_state, "brushing"),
                                                [
                                                    abb.switch_costume_to("aarav_brushing_1"),
                                                    abb.wait(0.11),
                                                    abb.switch_costume_to("aarav_brushing_2"),
                                                    abb.wait(0.11),
                                                    abb.switch_costume_to("aarav_brushing_3"),
                                                    abb.wait(0.11),
                                                ],
                                                [
                                                    abb.if_else(
                                                        abb.equals(a_state, "happy"),
                                                        [
                                                            abb.switch_costume_to("aarav_happy"),
                                                            abb.wait(0.15),
                                                        ],
                                                        [
                                                            abb.if_then(
                                                                abb.equals(a_state, "idle"),
                                                                [
                                                                    abb.switch_costume_to("aarav_idle_1"),
                                                                    abb.wait(0.35),
                                                                    abb.switch_costume_to("aarav_idle_2"),
                                                                    abb.wait(0.35),
                                                                    abb.switch_costume_to("aarav_blink"),
                                                                    abb.wait(0.12),
                                                                ],
                                                            )
                                                        ],
                                                    )
                                                ],
                                            )
                                        ],
                                    )
                                ],
                            )
                        ],
                    ),
                    abb.wait(0.05),
                ]
            ),
        ],
        x=440,
        y=60,
    )

    # --- Germ1 & Germ2 Animation Loops ---
    germ_configs = [
        (SPRITE_GERM_1, "germ1_idle", "germ1_bounce", "germ1_talking_1", "germ1_talking_2", "germ1_laughing", "germ1_surprised"),
        (SPRITE_GERM_2, "germ2_idle", "germ2_bounce", "germ2_talking_1", "germ2_talking_2", "germ2_laughing", "germ2_surprised"),
    ]
    for g_name, c_idle, c_bounce, c_talk1, c_talk2, c_laugh, c_surprised in germ_configs:
        g_sprite = ctx.sprites[g_name]
        g_anim = g_sprite.add_variable("animState", initial_value="hidden")
        anim_vars[g_name] = g_anim
        gbb = BlockBuilder(g_sprite, ctx.project.ids)
        g_state = var_reporter(g_anim)

        gbb.add_script(
            [
                gbb.when_flag_clicked(),
                gbb.forever(
                    [
                        gbb.if_else(
                            gbb.equals(g_state, "laugh"),
                            [
                                gbb.switch_costume_to(c_laugh),
                                gbb.wait(0.14),
                                gbb.switch_costume_to(c_talk1),
                                gbb.wait(0.12),
                                gbb.switch_costume_to(c_talk2),
                                gbb.wait(0.12),
                            ],
                            [
                                gbb.if_else(
                                    gbb.equals(g_state, "surprised"),
                                    [
                                        gbb.switch_costume_to(c_surprised),
                                        gbb.wait(0.15),
                                    ],
                                    [
                                        gbb.if_else(
                                            gbb.equals(g_state, "talk"),
                                            [
                                                gbb.switch_costume_to(c_talk1),
                                                gbb.wait(0.13),
                                                gbb.switch_costume_to(c_talk2),
                                                gbb.wait(0.13),
                                            ],
                                            [
                                                gbb.if_then(
                                                    gbb.equals(g_state, "idle"),
                                                    [
                                                        gbb.switch_costume_to(c_idle),
                                                        gbb.change_y_by(4),
                                                        gbb.wait(0.22),
                                                        gbb.switch_costume_to(c_bounce),
                                                        gbb.change_y_by(-4),
                                                        gbb.wait(0.22),
                                                    ],
                                                )
                                            ],
                                        )
                                    ],
                                )
                            ],
                        ),
                        gbb.wait(0.05),
                    ]
                ),
            ],
            x=440,
            y=60,
        )

    return anim_vars


def attach_button_hover_loops(ctx: GameContext) -> None:
    """Add smooth hover scale and costume feedback loops to Start, Next, and Restart buttons."""
    button_costumes = {
        SPRITE_START_BUTTON: ("start_normal", "start_hover"),
        SPRITE_NEXT_BUTTON: ("next_normal", "next_hover"),
        SPRITE_RESTART_BUTTON: ("restart_normal", "restart_hover"),
    }
    for btn_name, (normal_c, hover_c) in button_costumes.items():
        bb = BlockBuilder(ctx.sprites[btn_name], ctx.project.ids)
        bb.add_script(
            [
                bb.when_flag_clicked(),
                bb.forever(
                    [
                        bb.if_else(
                            bb.touching_mouse(),
                            [bb.switch_costume_to(hover_c), bb.set_size_to(106)],
                            [bb.switch_costume_to(normal_c), bb.set_size_to(100)],
                        ),
                        bb.wait(0.06),
                    ]
                ),
            ],
            x=420,
            y=60,
        )


def build_play_sfx_if_unmuted(ctx: GameContext, bb: BlockBuilder, sound_name: str) -> BlockNode:
    """Return a conditional sound-play block respecting the global audioMuted variable."""
    muted_var = var_reporter(ctx.vars["audioMuted"])
    return bb.if_then(bb.equals(muted_var, 0), [bb.play_sound(sound_name)])
