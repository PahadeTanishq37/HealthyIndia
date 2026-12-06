"""Phase 7.2 Bathroom step stool, elevated mirror alignment, and Breakfast seating choreography."""

from __future__ import annotations

from src.game.animation import build_play_sfx_if_unmuted
from src.game.constants import (
    CHARACTER_SPRITES,
    SPEAKER_AARAV,
    SPEAKER_GERM,
    SPEAKER_GERM_1,
    SPEAKER_GERM_2,
    SPEAKER_LABBY,
    SPRITE_AARAV,
    SPRITE_GERM_1,
    SPRITE_GERM_2,
    SPRITE_LABBY,
    SPRITE_MOTHER,
)
from src.game.game_state import GameContext
from src.scratch.blocks import BlockBuilder, var_reporter
from src.scratch.project import BroadcastRef, VarRef


def build_v3_bathroom_and_breakfast_scripts(
    ctx: GameContext,
    anim_vars: dict[str, VarRef],
    bvars: dict[str, VarRef],
    bbcasts: dict[str, BroadcastRef],
    hw_bcasts: dict[str, BroadcastRef],
    *,
    trigger_scene_school: bool = False,
    include_show_dialogue: bool = True,
    voiced_mode: bool = False,
    enhanced_handzoom: bool = False,
) -> None:
    """Build v3 Aarav, MirrorReflection, BathroomStepStool, and Breakfast furniture scripts."""
    scene_var = var_reporter(ctx.vars["currentScene"])
    idx_var = var_reporter(ctx.vars["dialogueIndex"])

    for sprite_name in CHARACTER_SPRITES:
        bb = BlockBuilder(ctx.sprites[sprite_name], ctx.project.ids)
        blocks = [bb.say(""), bb.hide()]
        if sprite_name in anim_vars:
            blocks.insert(0, bb.set_variable(anim_vars[sprite_name], "hidden"))
        bb.add_script([bb.when_broadcast_received(ctx.broadcasts["SCENE_EXIT"]), *blocks], x=60, y=60)

    # --- BathroomStepStool ---
    stool_bb = BlockBuilder(ctx.sprites["BathroomStepStool"], ctx.project.ids)
    for b_obj, y_off in ((ctx.broadcasts["SCENE_EXIT"], 60), (ctx.broadcasts["SCENE_BREAKFAST"], 160)):
        stool_bb.add_script([stool_bb.when_broadcast_received(b_obj), stool_bb.hide()], x=60, y=y_off)
    stool_bb.add_script(
        [
            stool_bb.when_broadcast_received(ctx.broadcasts["SCENE_ENTER"]),
            stool_bb.if_else(
                stool_bb.equals(scene_var, "BG_Bathroom"),
                [stool_bb.go_to_xy(-46, -132), stool_bb.show()],
                [stool_bb.hide()],
            ),
        ],
        x=60,
        y=280,
    )

    # --- MirrorReflection (aligned with elevated Aarav inside the bathroom mirror) ---
    mbb = BlockBuilder(ctx.sprites["MirrorReflection"], ctx.project.ids)
    for b_obj, y_off in (
        (ctx.broadcasts["SCENE_EXIT"], 60),
        (bbcasts["START_BRUSHING_SELECTION"], 160),
        (ctx.broadcasts["SCENE_BREAKFAST"], 260),
    ):
        mbb.add_script([mbb.when_broadcast_received(b_obj), mbb.hide()], x=60, y=y_off)
    mbb.add_script(
        [
            mbb.when_broadcast_received(bbcasts["MIRROR_LOOK"]),
            mbb.go_to_xy(-4, 78),
            mbb.set_size_to(102),
            mbb.switch_costume_to("mirror_neutral"),
            mbb.go_to_front_back("front"),
            mbb.show(),
            mbb.wait(0.5),
            mbb.switch_costume_to("mirror_smiling_teeth"),
            mbb.wait(0.6),
            mbb.switch_costume_to("mirror_open_mouth"),
            mbb.wait(0.5),
        ],
        x=60,
        y=380,
    )
    mbb.add_script(
        [mbb.when_broadcast_received(bbcasts["REVEAL_GERMS"]), mbb.switch_costume_to("mirror_surprised")],
        x=60,
        y=640,
    )

    # --- TeethCloseUp (positioned to the right so Aarav stays cleanly on the step stool) ---
    tbb = BlockBuilder(ctx.sprites["TeethCloseUp"], ctx.project.ids)
    for b_obj, y_off in (
        (ctx.broadcasts["SCENE_EXIT"], 60),
        (bbcasts["START_BRUSHING_SELECTION"], 160),
        (ctx.broadcasts["SCENE_BREAKFAST"], 260),
    ):
        tbb.add_script([tbb.when_broadcast_received(b_obj), tbb.hide()], x=60, y=y_off)
    tbb.add_script(
        [
            tbb.when_broadcast_received(bbcasts["REVEAL_TEETH"]),
            tbb.go_to_xy(114, 12),
            tbb.switch_costume_to("teeth_plaque"),
            tbb.go_to_front_back("front"),
            tbb.show(),
            tbb.wait(0.45),
        ],
        x=60,
        y=380,
    )
    tbb.add_script(
        [
            tbb.when_broadcast_received(bbcasts["START_BRUSHING"]),
            tbb.go_to_xy(98, 10),
            tbb.switch_costume_to("teeth_plaque"),
            tbb.show(),
        ],
        x=60,
        y=560,
    )
    tbb.add_script(
        [tbb.when_broadcast_received(bbcasts["BRUSHING_COMPLETE"]), tbb.switch_costume_to("teeth_clean")],
        x=60,
        y=720,
    )

    # --- Breakfast Furniture (layered: Chair -> Aarav -> TableForeground -> Plate) ---
    furn_specs = [
        ("BreakfastChair", -108, -74, None),
        ("BreakfastTableForeground", -12, -82, None),
        ("BreakfastPlate", -44, -48, "plate_full"),
    ]
    for s_name, fx, fy, init_c in furn_specs:
        fbb = BlockBuilder(ctx.sprites[s_name], ctx.project.ids)
        for b_obj, y_off in ((ctx.broadcasts["SCENE_EXIT"], 60), (hw_bcasts["READY_FOR_SCHOOL"], 160)):
            if s_name == "BreakfastPlate" and b_obj == hw_bcasts["READY_FOR_SCHOOL"]:
                fbb.add_script(
                    [fbb.when_broadcast_received(b_obj), fbb.wait(0.8), fbb.switch_costume_to("plate_eating")],
                    x=60,
                    y=y_off,
                )
            elif b_obj == ctx.broadcasts["SCENE_EXIT"]:
                fbb.add_script([fbb.when_broadcast_received(b_obj), fbb.hide()], x=60, y=y_off)
        enter_blocks = [
            fbb.go_to_xy(fx, fy),
            *([fbb.switch_costume_to(init_c)] if init_c else []),
            fbb.go_to_front_back("front"),
            fbb.show(),
        ]
        fbb.add_script(
            [
                fbb.when_broadcast_received(ctx.broadcasts["SCENE_ENTER"]),
                fbb.if_else(
                    fbb.op_or(
                        fbb.equals(scene_var, "BG_Breakfast"),
                        fbb.equals(scene_var, "BG_Breakfast_Return"),
                    ),
                    enter_blocks,
                    [fbb.hide()],
                ),
            ],
            x=60,
            y=280,
        )

    # --- Aarav Complete Unified Choreography (Intro, Bedroom, Bathroom+Stool, Breakfast+Chair, HandZoom, School) ---
    abb = BlockBuilder(ctx.sprites[SPRITE_AARAV], ctx.project.ids)
    a_anim = anim_vars[SPRITE_AARAV]
    abb.add_script(
        [
            abb.when_broadcast_received(ctx.broadcasts["SCENE_ENTER"]),
            abb.if_then(
                abb.equals(scene_var, "BG_Intro"),
                [abb.set_size_to(82), abb.go_to_xy(-132, -32), abb.set_variable(a_anim, "idle"), abb.show()],
            ),
            abb.if_then(
                abb.equals(scene_var, "BG_Bedroom"),
                [
                    abb.set_size_to(86),
                    abb.go_to_xy(-20, -18),
                    abb.set_variable(a_anim, "waking"),
                    abb.switch_costume_to("aarav_sleeping"),
                    abb.show(),
                    abb.wait(0.45),
                    abb.switch_costume_to("aarav_blink"),
                    abb.wait(0.2),
                    abb.switch_costume_to("aarav_stretching"),
                    abb.wait(0.45),
                    abb.switch_costume_to("aarav_happy"),
                    abb.wait(0.35),
                    abb.set_variable(a_anim, "walk"),
                    abb.glide_secs_to_xy(0.55, -85, -42),
                    abb.set_variable(a_anim, "idle"),
                ],
            ),
            abb.if_then(
                abb.equals(scene_var, "BG_Bathroom"),
                [
                    abb.set_size_to(88),
                    abb.go_to_xy(-175, -68),
                    abb.set_variable(a_anim, "walk"),
                    abb.show(),
                    abb.repeat(4, [abb.change_x_by(16), abb.wait(0.08)]),
                    abb.set_variable(a_anim, "waking"),
                    abb.switch_costume_to("aarav_step_up_1"),
                    abb.wait(0.16),
                    abb.switch_costume_to("aarav_step_up_2"),
                    abb.glide_secs_to_xy(0.28, -46, -30),
                    abb.switch_costume_to("aarav_standing_on_stool"),
                    abb.wait(0.18),
                    abb.switch_costume_to("aarav_back_view"),
                    *([abb.play_sound("VO_AARAV_BATH_CHECK")] if voiced_mode else []),
                    abb.say_for_secs("Let me check my teeth!", 1.4),
                    abb.broadcast_and_wait(bbcasts["MIRROR_LOOK"]),
                    abb.broadcast_and_wait(bbcasts["REVEAL_TEETH"]),
                    abb.broadcast_and_wait(bbcasts["REVEAL_GERMS"]),
                    abb.switch_costume_to("aarav_surprised"),
                    abb.set_variable(a_anim, "surprised"),
                ],
            ),
            abb.if_then(
                abb.equals(scene_var, "BG_Breakfast"),
                [
                    abb.set_size_to(84),
                    abb.go_to_xy(-175, -64),
                    abb.set_variable(a_anim, "walk"),
                    abb.show(),
                    abb.repeat(3, [abb.change_x_by(13), abb.wait(0.08)]),
                    abb.set_variable(a_anim, "waking"),
                    abb.switch_costume_to("aarav_sitting_down"),
                    abb.glide_secs_to_xy(0.25, -108, -36),
                    abb.switch_costume_to("aarav_seated_reaching"),
                    abb.wait(0.3),
                    abb.switch_costume_to("aarav_looking_at_hands"),
                ],
            ),
            abb.if_then(
                abb.equals(scene_var, "BG_HandZoom"),
                [
                    abb.set_size_to(72),
                    abb.go_to_xy(-175, -52),
                    abb.set_variable(a_anim, "waking"),
                    abb.switch_costume_to("aarav_showing_hands"),
                    abb.show(),
                    abb.broadcast_and_wait(hw_bcasts["REVEAL_HANDS"]),
                    abb.broadcast_and_wait(hw_bcasts["REVEAL_HAND_GERMS"]),
                    *(
                        [
                            abb.set_variable(a_anim, "surprised"),
                            abb.switch_costume_to("aarav_surprised"),
                            abb.wait(0.25),
                        ]
                        if enhanced_handzoom
                        else []
                    ),
                ],
            ),
            abb.if_then(
                abb.equals(scene_var, "BG_Breakfast_Return"),
                [
                    abb.set_size_to(84),
                    abb.go_to_xy(-168, -64),
                    abb.set_variable(a_anim, "walk"),
                    abb.show(),
                    abb.repeat(3, [abb.change_x_by(11), abb.wait(0.08)]),
                    abb.set_variable(a_anim, "waking"),
                    abb.switch_costume_to("aarav_sitting_down"),
                    abb.glide_secs_to_xy(0.25, -108, -36),
                    abb.switch_costume_to("aarav_seated_idle"),
                ],
            ),
            abb.if_then(
                abb.equals(scene_var, "BG_Handwash"),
                [abb.set_variable(a_anim, "hidden"), abb.hide()],
            ),
        ],
        x=60,
        y=220,
    )

    if enhanced_handzoom and "MAGNIFY_HANDS_TRANSITION" in hw_bcasts:
        abb.add_script(
            [
                abb.when_broadcast_received(hw_bcasts["MAGNIFY_HANDS_TRANSITION"]),
                abb.if_then(
                    abb.equals(scene_var, "BG_Breakfast"),
                    [
                        abb.set_variable(a_anim, "waking"),
                        abb.switch_costume_to("aarav_showing_hands"),
                        abb.wait(0.4),
                        abb.switch_costume_to("aarav_looking_at_hands"),
                        abb.wait(0.45),
                    ],
                ),
            ],
            x=60,
            y=1380,
        )

    if include_show_dialogue:
        abb.add_script(
            [
                abb.when_broadcast_received(ctx.broadcasts["SHOW_DIALOGUE"]),
                abb.if_else(
                    abb.equals(abb.item_of_list(ctx.dialogue_speakers, idx_var), SPEAKER_AARAV),
                    [
                        abb.if_else(
                            abb.op_or(abb.equals(scene_var, "BG_Breakfast"), abb.equals(scene_var, "BG_Breakfast_Return")),
                            [abb.set_variable(a_anim, "waking"), abb.switch_costume_to("aarav_seated_idle")],
                            [abb.set_variable(a_anim, "talk")],
                        ),
                        abb.say(abb.item_of_list(ctx.dialogue_texts, idx_var)),
                    ],
                    [
                        abb.say(""),
                        abb.if_then(
                            abb.equals(scene_var, "BG_Bathroom"),
                            [abb.set_variable(a_anim, "surprised")],
                        ),
                        abb.if_then(
                            abb.equals(scene_var, "BG_Bedroom"),
                            [abb.set_variable(a_anim, "idle")],
                        ),
                    ],
                ),
            ],
            x=60,
            y=1020,
        )

    abb.add_script(
        [
            abb.when_broadcast_received(ctx.broadcasts["DIALOGUE_COMPLETE"]),
            abb.if_else(
                abb.equals(scene_var, "BG_Bedroom"),
                [
                    abb.say(""),
                    abb.set_variable(a_anim, "walk"),
                    abb.repeat(6, [abb.change_x_by(18), abb.wait(0.08)]),
                    abb.set_variable(a_anim, "hidden"),
                ],
                [
                    abb.if_then(
                        abb.equals(scene_var, "BG_Bathroom"),
                        [
                            abb.say(""),
                            abb.set_variable(a_anim, "idle"),
                            abb.broadcast(bbcasts["START_BRUSHING_SELECTION"]),
                        ],
                    )
                ],
            ),
        ],
        x=60,
        y=1360,
    )

    # Keep Aarav standing on the step stool during brushing & completion
    abb.add_script(
        [
            abb.when_broadcast_received(bbcasts["START_BRUSHING_SELECTION"]),
            abb.go_to_xy(-46, -30),
            abb.switch_costume_to("aarav_thinking"),
            *([abb.play_sound("VO_AARAV_BRUSH_PROMPT")] if voiced_mode else []),
            abb.say("Brush Away the Germs! Choose the right items to brush my teeth."),
        ],
        x=440,
        y=420,
    )
    abb.add_script(
        [
            abb.when_broadcast_received(bbcasts["START_BRUSHING"]),
            abb.go_to_xy(-46, -30),
            abb.set_variable(a_anim, "brushing"),
            *([abb.play_sound("VO_AARAV_BRUSH_START")] if voiced_mode else []),
            abb.say("Hold & move the toothbrush over all 4 tooth areas!"),
        ],
        x=440,
        y=620,
    )
    abb.add_script(
        [
            abb.when_broadcast_received(bbcasts["BRUSHING_COMPLETE"]),
            abb.set_variable(a_anim, "waking"),
            abb.switch_costume_to("aarav_happy"),
            *([abb.play_sound("VO_AARAV_BRUSH_DONE")] if voiced_mode else []),
            abb.say("My teeth feel fresh and clean!"),
        ],
        x=440,
        y=820,
    )

    # Breakfast eating -> standing up -> School uniform walk out
    abb.add_script(
        [
            abb.when_broadcast_received(hw_bcasts["READY_FOR_SCHOOL"]),
            abb.set_variable(a_anim, "waking"),
            abb.switch_costume_to("aarav_seated_reaching"),
            abb.wait(0.3),
            abb.repeat(
                3,
                [
                    abb.switch_costume_to("aarav_seated_eating_1"),
                    abb.wait(0.22),
                    abb.switch_costume_to("aarav_seated_eating_2"),
                    abb.wait(0.22),
                ],
            ),
            abb.switch_costume_to("aarav_seated_happy"),
            *([abb.play_sound("VO_AARAV_EATING_DONE")] if voiced_mode else []),
            abb.say_for_secs("Yum! That was a healthy breakfast!", 1.3),
            abb.switch_costume_to("aarav_standing_up"),
            abb.glide_secs_to_xy(0.28, -142, -64),
            abb.switch_costume_to("aarav_school_uniform_happy"),
            *([abb.play_sound("VO_AARAV_SCHOOL_BYE")] if voiced_mode else []),
            abb.say_for_secs("I'm in my school uniform and ready! Bye, Mom!", 1.5),
            abb.repeat(
                6,
                [
                    abb.switch_costume_to("aarav_school_uniform_walk_1"),
                    abb.change_x_by(-16),
                    abb.wait(0.09),
                    abb.switch_costume_to("aarav_school_uniform_walk_2"),
                    abb.change_x_by(-16),
                    abb.wait(0.09),
                    abb.switch_costume_to("aarav_school_uniform_walk_3"),
                    abb.change_x_by(-16),
                    abb.wait(0.09),
                    abb.switch_costume_to("aarav_school_uniform_walk_4"),
                    abb.change_x_by(-16),
                    abb.wait(0.09),
                ],
            ),
            abb.hide(),
            *([abb.broadcast(ctx.broadcasts["SCENE_SCHOOL"])] if trigger_scene_school else []),
        ],
        x=440,
        y=1020,
    )

    # Germ1 & Germ2 bathroom/handzoom reveal scripts (compatible with v3 TeethCloseUp at x=98/114)
    germ_cfg = {
        SPRITE_GERM_1: {"intro": (132, -26, 68), "reveal": (80, 24, 68), "brush": (70, 22, 66), "hz": (-48, 22)},
        SPRITE_GERM_2: {"intro": (182, -52, 62), "reveal": (146, 6, 62), "brush": (126, -2, 62), "hz": (46, 18)},
    }
    for g_name, cfg in germ_cfg.items():
        gbb = BlockBuilder(ctx.sprites[g_name], ctx.project.ids)
        g_anim = anim_vars[g_name]
        ix, iy, isize = cfg["intro"]
        rx, ry, rsize = cfg["reveal"]
        bx, by, bsize = cfg["brush"]
        hx, hy = cfg["hz"]

        gbb.add_script(
            [
                gbb.when_broadcast_received(ctx.broadcasts["SCENE_ENTER"]),
                gbb.set_effect_to("GHOST", 0),
                gbb.if_else(
                    gbb.equals(scene_var, "BG_Intro"),
                    [gbb.set_size_to(isize), gbb.go_to_xy(ix, iy), gbb.set_variable(g_anim, "idle"), gbb.show()],
                    [gbb.set_variable(g_anim, "hidden"), gbb.hide()],
                ),
            ],
            x=60,
            y=220,
        )
        gbb.add_script(
            [
                gbb.when_broadcast_received(bbcasts["REVEAL_GERMS"]),
                gbb.set_effect_to("GHOST", 0),
                gbb.set_size_to(rsize),
                gbb.go_to_xy(rx, ry),
                gbb.go_to_front_back("front"),
                gbb.set_variable(g_anim, "idle"),
                gbb.show(),
                build_play_sfx_if_unmuted(ctx, gbb, "snd_germ_pop"),
            ],
            x=60,
            y=460,
        )
        gbb.add_script(
            [gbb.when_broadcast_received(bbcasts["START_BRUSHING_SELECTION"]), gbb.say(""), gbb.set_variable(g_anim, "hidden"), gbb.hide()],
            x=60,
            y=680,
        )
        gbb.add_script(
            [
                gbb.when_broadcast_received(bbcasts["START_BRUSHING"]),
                gbb.set_effect_to("GHOST", 0),
                gbb.set_size_to(bsize),
                gbb.go_to_xy(bx, by),
                gbb.go_to_front_back("front"),
                gbb.set_variable(g_anim, "idle"),
                gbb.show(),
            ],
            x=60,
            y=840,
        )
        gbb.add_script(
            [gbb.when_broadcast_received(bbcasts["BRUSHING_COMPLETE"]), gbb.say(""), gbb.set_variable(g_anim, "hidden"), gbb.hide()],
            x=60,
            y=1040,
        )
        gbb.add_script(
            [
                gbb.when_broadcast_received(hw_bcasts["REVEAL_HAND_GERMS"]),
                gbb.set_effect_to("GHOST", 0),
                gbb.set_size_to(62),
                gbb.go_to_xy(hx, hy),
                gbb.go_to_front_back("front"),
                gbb.set_variable(g_anim, "laugh" if enhanced_handzoom else "idle"),
                gbb.show(),
                build_play_sfx_if_unmuted(ctx, gbb, "snd_germ_pop"),
                *(
                    [
                        gbb.change_y_by(8),
                        gbb.wait(0.2),
                        gbb.change_y_by(-8),
                        gbb.wait(0.2),
                        gbb.change_y_by(6),
                        gbb.wait(0.18),
                        gbb.change_y_by(-6),
                        gbb.wait(0.18),
                        gbb.set_variable(g_anim, "idle"),
                    ]
                    if enhanced_handzoom
                    else []
                ),
            ],
            x=440,
            y=820,
        )

    # Labby
    lbb = BlockBuilder(ctx.sprites[SPRITE_LABBY], ctx.project.ids)
    lbb.add_script([lbb.when_broadcast_received(ctx.broadcasts["SCENE_ENTER"]), lbb.hide()], x=60, y=220)
    lbb.add_script(
        [
            lbb.when_broadcast_received(ctx.broadcasts["SHOW_DIALOGUE"]),
            lbb.if_else(
                lbb.equals(lbb.item_of_list(ctx.dialogue_speakers, idx_var), SPEAKER_LABBY),
                [lbb.say(lbb.item_of_list(ctx.dialogue_texts, idx_var))],
                [lbb.say("")],
            ),
        ],
        x=60,
        y=360,
    )
