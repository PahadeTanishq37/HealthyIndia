"""Phase 6.1 Bathroom mirror reflection, germ discovery, and interactive toothbrushing activity."""

from __future__ import annotations

from src.game.animation import build_play_sfx_if_unmuted
from src.game.constants import (
    BRUSHING_BROADCASTS,
    CHARACTER_SPRITES,
    SPEAKER_AARAV,
    SPEAKER_GERM,
    SPEAKER_LABBY,
    SPRITE_AARAV,
    SPRITE_GERM_1,
    SPRITE_GERM_2,
    SPRITE_LABBY,
    SPRITE_NEXT_BUTTON,
    SPRITE_RESTART_BUTTON,
    SPRITE_START_BUTTON,
)
from src.game.game_state import GameContext
from src.scratch.blocks import BlockBuilder, var_reporter
from src.scratch.project import BroadcastRef, VarRef

BRUSHING_VAR_NAMES: tuple[str, ...] = (
    "toothbrushSelected",
    "toothpasteSelected",
    "brushingActive",
    "brushingProgress",
    "upperLeftProgress",
    "upperRightProgress",
    "lowerLeftProgress",
    "lowerRightProgress",
    "brushingCompleted",
    "brushingRewardGiven",
)

ZONE_POSITIONS: tuple[tuple[str, str, int, int], ...] = (
    ("ZoneUpperLeft", "upperLeftProgress", 34, 34),
    ("ZoneUpperRight", "upperRightProgress", 106, 34),
    ("ZoneLowerLeft", "lowerLeftProgress", 34, -12),
    ("ZoneLowerRight", "lowerRightProgress", 106, -12),
)


def init_brushing_state(
    ctx: GameContext,
    *,
    include_monitors: bool = True,
) -> tuple[dict[str, VarRef], dict[str, BroadcastRef]]:
    """Register brushing-activity Stage variables, broadcasts, and optional score monitors."""
    stage = ctx.project.stage
    bvars = {name: stage.add_variable(name, initial_value=0) for name in BRUSHING_VAR_NAMES}
    bbcasts = {name: stage.add_broadcast(name) for name in BRUSHING_BROADCASTS}

    if include_monitors:
        ctx.project.add_variable_monitor(ctx.vars["brushScore"], x=10, y=10, visible=True)
        ctx.project.add_variable_monitor(ctx.vars["gameScore"], x=10, y=40, visible=True)

    return bvars, bbcasts


def build_brushing_character_and_reveal_scripts(
    ctx: GameContext,
    anim_vars: dict[str, VarRef],
    bvars: dict[str, VarRef],
    bbcasts: dict[str, BroadcastRef],
    *,
    include_germ_dialogue: bool = True,
) -> None:
    """Build BG_Intro, BG_Bedroom, and BG_Bathroom (mirror -> teeth -> germ reveal -> dialogue)."""
    scene_var = var_reporter(ctx.vars["currentScene"])
    idx_var = var_reporter(ctx.vars["dialogueIndex"])

    for sprite_name in CHARACTER_SPRITES:
        bb = BlockBuilder(ctx.sprites[sprite_name], ctx.project.ids)
        blocks = [bb.say(""), bb.hide()]
        if sprite_name in anim_vars:
            blocks.insert(0, bb.set_variable(anim_vars[sprite_name], "hidden"))
        bb.add_script([bb.when_broadcast_received(ctx.broadcasts["SCENE_EXIT"]), *blocks], x=60, y=60)

    # --- Aarav ---
    abb = BlockBuilder(ctx.sprites[SPRITE_AARAV], ctx.project.ids)
    a_anim = anim_vars[SPRITE_AARAV]
    abb.add_script(
        [
            abb.when_broadcast_received(ctx.broadcasts["SCENE_ENTER"]),
            abb.if_else(
                abb.equals(scene_var, "BG_Intro"),
                [abb.set_size_to(82), abb.go_to_xy(-132, -32), abb.set_variable(a_anim, "idle"), abb.show()],
                [
                    abb.if_else(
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
                        [
                            abb.if_else(
                                abb.equals(scene_var, "BG_Bathroom"),
                                [
                                    abb.set_size_to(88),
                                    abb.go_to_xy(-175, -52),
                                    abb.set_variable(a_anim, "walk"),
                                    abb.show(),
                                    abb.repeat(6, [abb.change_x_by(18), abb.wait(0.08)]),
                                    abb.set_variable(a_anim, "waking"),
                                    abb.switch_costume_to("aarav_back_view"),
                                    abb.say_for_secs("Let me check my teeth!", 1.5),
                                    abb.broadcast_and_wait(bbcasts["MIRROR_LOOK"]),
                                    abb.broadcast_and_wait(bbcasts["REVEAL_TEETH"]),
                                    abb.broadcast_and_wait(bbcasts["REVEAL_GERMS"]),
                                    abb.switch_costume_to("aarav_surprised"),
                                    abb.set_variable(a_anim, "surprised"),
                                ],
                                [abb.set_variable(a_anim, "hidden"), abb.hide()],
                            )
                        ],
                    )
                ],
            ),
        ],
        x=60,
        y=220,
    )

    abb.add_script(
        [
            abb.when_broadcast_received(ctx.broadcasts["SHOW_DIALOGUE"]),
            abb.if_else(
                abb.equals(abb.item_of_list(ctx.dialogue_speakers, idx_var), SPEAKER_AARAV),
                [abb.set_variable(a_anim, "talk"), abb.say(abb.item_of_list(ctx.dialogue_texts, idx_var))],
                [
                    abb.say(""),
                    abb.if_else(
                        abb.equals(scene_var, "BG_Bathroom"),
                        [abb.set_variable(a_anim, "surprised")],
                        [abb.set_variable(a_anim, "idle")],
                    ),
                ],
            ),
        ],
        x=60,
        y=820,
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
        y=1080,
    )

    # --- MirrorReflection ---
    mbb = BlockBuilder(ctx.sprites["MirrorReflection"], ctx.project.ids)
    for bcast_key in ("SCENE_EXIT", "START_BRUSHING_SELECTION"):
        mbb.add_script([mbb.when_broadcast_received(ctx.broadcasts[bcast_key] if bcast_key in ctx.broadcasts else bbcasts[bcast_key]), mbb.hide()], x=60, y=60 if bcast_key == "SCENE_EXIT" else 180)
    mbb.add_script(
        [
            mbb.when_broadcast_received(bbcasts["MIRROR_LOOK"]),
            mbb.go_to_xy(-14, 58),
            mbb.switch_costume_to("mirror_neutral"),
            mbb.show(),
            mbb.wait(0.55),
            mbb.switch_costume_to("mirror_smiling_teeth"),
            mbb.wait(0.65),
            mbb.switch_costume_to("mirror_open_mouth"),
            mbb.wait(0.55),
        ],
        x=60,
        y=300,
    )
    mbb.add_script(
        [mbb.when_broadcast_received(bbcasts["REVEAL_GERMS"]), mbb.switch_costume_to("mirror_surprised")],
        x=60,
        y=560,
    )

    # --- TeethCloseUp ---
    tbb = BlockBuilder(ctx.sprites["TeethCloseUp"], ctx.project.ids)
    tbb.add_script([tbb.when_broadcast_received(ctx.broadcasts["SCENE_EXIT"]), tbb.hide()], x=60, y=60)
    tbb.add_script(
        [
            tbb.when_broadcast_received(bbcasts["REVEAL_TEETH"]),
            tbb.go_to_xy(108, 12),
            tbb.switch_costume_to("teeth_plaque"),
            tbb.go_to_front_back("front"),
            tbb.show(),
            tbb.wait(0.45),
        ],
        x=60,
        y=180,
    )
    tbb.add_script([tbb.when_broadcast_received(bbcasts["START_BRUSHING_SELECTION"]), tbb.hide()], x=60, y=380)
    tbb.add_script(
        [
            tbb.when_broadcast_received(bbcasts["START_BRUSHING"]),
            tbb.go_to_xy(70, 10),
            tbb.switch_costume_to("teeth_plaque"),
            tbb.show(),
        ],
        x=60,
        y=500,
    )
    tbb.add_script(
        [
            tbb.when_broadcast_received(bbcasts["BRUSHING_COMPLETE"]),
            tbb.switch_costume_to("teeth_clean"),
        ],
        x=60,
        y=680,
    )
    tbb.add_script([tbb.when_broadcast_received(ctx.broadcasts["SCENE_BREAKFAST"]), tbb.hide()], x=60, y=800)

    # --- Germ1 & Germ2 (hidden during bathroom walk; revealed only on REVEAL_GERMS) ---
    germ_cfg = {
        SPRITE_GERM_1: {"intro": (132, -26, 68), "reveal": (74, 24, 68), "brush": (42, 22, 66), "speaker": True},
        SPRITE_GERM_2: {"intro": (182, -52, 62), "reveal": (142, 6, 62), "brush": (98, -2, 62), "speaker": False},
    }
    for g_name, cfg in germ_cfg.items():
        gbb = BlockBuilder(ctx.sprites[g_name], ctx.project.ids)
        g_anim = anim_vars[g_name]
        ix, iy, isize = cfg["intro"]
        rx, ry, rsize = cfg["reveal"]
        bx, by, bsize = cfg["brush"]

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
            [
                gbb.when_broadcast_received(bbcasts["START_BRUSHING_SELECTION"]),
                gbb.say(""),
                gbb.set_variable(g_anim, "hidden"),
                gbb.hide(),
            ],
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
            [
                gbb.when_broadcast_received(bbcasts["BRUSHING_COMPLETE"]),
                gbb.say(""),
                gbb.set_variable(g_anim, "hidden"),
                gbb.hide(),
            ],
            x=60,
            y=1040,
        )
        if cfg["speaker"] and include_germ_dialogue:
            gbb.add_script(
                [
                    gbb.when_broadcast_received(ctx.broadcasts["SHOW_DIALOGUE"]),
                    gbb.if_else(
                        gbb.equals(gbb.item_of_list(ctx.dialogue_speakers, idx_var), SPEAKER_GERM),
                        [gbb.set_variable(g_anim, "talk"), gbb.say(gbb.item_of_list(ctx.dialogue_texts, idx_var))],
                        [gbb.say(""), gbb.set_variable(g_anim, "idle")],
                    ),
                ],
                x=440,
                y=320,
            )

    # --- Labby ---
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


def build_brushing_activity_scripts(
    ctx: GameContext,
    anim_vars: dict[str, VarRef],
    bvars: dict[str, VarRef],
    bbcasts: dict[str, BroadcastRef],
    *,
    include_breakfast_placeholder: bool = True,
    include_aarav_prompts: bool = True,
    include_next_button: bool = True,
    voiced_mode: bool = False,
) -> None:
    """Build item-selection, interactive toothbrushing, progress, completion, and reset scripts."""
    ctrl = ctx.sprites["GameController"]
    cbb = BlockBuilder(ctrl, ctx.project.ids)

    # Reset all brushing variables on RESET_GAME / SCENE_EXIT
    reset_var_blocks = [cbb.set_variable(v, 0) for v in bvars.values()]
    cbb.add_script(
        [cbb.when_broadcast_received(ctx.broadcasts["SCENE_EXIT"]), *reset_var_blocks],
        x=820,
        y=60,
    )

    # Check if both toothbrush & toothpaste are selected
    tb_sel = var_reporter(bvars["toothbrushSelected"])
    tp_sel = var_reporter(bvars["toothpasteSelected"])
    cbb.add_script(
        [
            cbb.when_broadcast_received(bbcasts["CHECK_BRUSHING_ITEMS"]),
            cbb.if_then(
                cbb.op_and(cbb.equals(tb_sel, 1), cbb.equals(tp_sel, 1)),
                [cbb.wait(0.75), cbb.broadcast(bbcasts["START_BRUSHING"])],
            ),
        ],
        x=820,
        y=420,
    )

    if include_aarav_prompts:
        # Selection prompt on Aarav
        abb = BlockBuilder(ctx.sprites[SPRITE_AARAV], ctx.project.ids)
        a_anim = anim_vars[SPRITE_AARAV]
        abb.add_script(
            [
                abb.when_broadcast_received(bbcasts["START_BRUSHING_SELECTION"]),
                abb.go_to_xy(-155, -52),
                abb.switch_costume_to("aarav_thinking"),
                abb.say("Brush Away the Germs! Choose the right items to brush my teeth."),
            ],
            x=440,
            y=420,
        )
        abb.add_script(
            [
                abb.when_broadcast_received(bbcasts["START_BRUSHING"]),
                abb.go_to_xy(-145, -45),
                abb.set_variable(a_anim, "brushing"),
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
                abb.say("My teeth feel fresh and clean!"),
            ],
            x=440,
            y=820,
        )
        abb.add_script([abb.when_broadcast_received(ctx.broadcasts["SCENE_BREAKFAST"]), abb.say(""), abb.hide()], x=440, y=1000)

    # --- 4 Selection Object Sprites ---
    item_layout = [
        ("ItemToothbrush", -120, 45, "brush_normal", "brush_selected", "toothbrushSelected", "Great! A toothbrush sweeps away plaque!"),
        ("ItemToothpaste", -20, 45, "paste_normal", "paste_selected", "toothpasteSelected", "Awesome! Fluoride toothpaste protects teeth!"),
        ("ItemSoap", 80, 45, "soap_normal", None, None, "That's for washing hands, not teeth! Try again!"),
        ("ItemTowel", 175, 45, "towel_normal", None, None, "We use a towel to dry off! Choose brushing items!"),
    ]
    for s_name, ix, iy, norm_c, sel_c, var_key, msg in item_layout:
        ibb = BlockBuilder(ctx.sprites[s_name], ctx.project.ids)
        for bcast_obj in (ctx.broadcasts["SCENE_EXIT"], bbcasts["START_BRUSHING"], ctx.broadcasts["SCENE_BREAKFAST"]):
            ibb.add_script([ibb.when_broadcast_received(bcast_obj), ibb.hide()], x=60, y=60 if bcast_obj == ctx.broadcasts["SCENE_EXIT"] else 160)
        ibb.add_script(
            [
                ibb.when_broadcast_received(bbcasts["START_BRUSHING_SELECTION"]),
                ibb.switch_costume_to(norm_c),
                ibb.go_to_xy(ix, iy),
                ibb.go_to_front_back("front"),
                ibb.show(),
            ],
            x=60,
            y=280,
        )
        if var_key is not None and sel_c is not None:
            sel_var = var_reporter(bvars[var_key])
            ibb.add_script(
                [
                    ibb.when_sprite_clicked(),
                    ibb.if_then(
                        ibb.equals(sel_var, 0),
                        [
                            ibb.set_variable(bvars[var_key], 1),
                            ibb.switch_costume_to(sel_c),
                            ibb.change_variable(ctx.vars["brushScore"], 10),
                            ibb.change_variable(ctx.vars["gameScore"], 10),
                            build_play_sfx_if_unmuted(ctx, ibb, "snd_positive"),
                            *([ibb.play_sound("VO_ITEM_TOOTHBRUSH" if s_name == "ItemToothbrush" else "VO_ITEM_TOOTHPASTE")] if voiced_mode else []),
                            ibb.say_for_secs(msg, 1.5),
                            ibb.broadcast(bbcasts["CHECK_BRUSHING_ITEMS"]),
                        ],
                    ),
                ],
                x=60,
                y=460,
            )
        else:
            ibb.add_script(
                [
                    ibb.when_sprite_clicked(),
                    build_play_sfx_if_unmuted(ctx, ibb, "snd_click"),
                    *([ibb.play_sound("VO_ITEM_SOAP" if s_name == "ItemSoap" else "VO_ITEM_TOWEL")] if voiced_mode else []),
                    ibb.say_for_secs(msg, 1.6),
                ],
                x=60,
                y=460,
            )

    # --- 4 Tooth Quadrant Zones ---
    for z_name, _, zx, zy in ZONE_POSITIONS:
        zbb = BlockBuilder(ctx.sprites[z_name], ctx.project.ids)
        for bcast_obj in (ctx.broadcasts["SCENE_EXIT"], bbcasts["BRUSHING_COMPLETE"], ctx.broadcasts["SCENE_BREAKFAST"]):
            zbb.add_script([zbb.when_broadcast_received(bcast_obj), zbb.hide()], x=60, y=60 if bcast_obj == ctx.broadcasts["SCENE_EXIT"] else 160)
        zbb.add_script(
            [
                zbb.when_broadcast_received(bbcasts["START_BRUSHING"]),
                zbb.switch_costume_to("zone_dirty"),
                zbb.go_to_xy(zx, zy),
                zbb.go_to_front_back("front"),
                zbb.show(),
            ],
            x=60,
            y=280,
        )

    # --- BrushingToothbrush (mouse-hold + movement required) ---
    brush_sprite = ctx.sprites["BrushingToothbrush"]
    prev_x = brush_sprite.add_variable("prevBrushX", initial_value=0)
    prev_y = brush_sprite.add_variable("prevBrushY", initial_value=0)
    br_bb = BlockBuilder(brush_sprite, ctx.project.ids)
    active_br = var_reporter(bvars["brushingActive"])

    for bcast_obj in (ctx.broadcasts["SCENE_EXIT"], bbcasts["BRUSHING_COMPLETE"], ctx.broadcasts["SCENE_BREAKFAST"]):
        br_bb.add_script([br_bb.when_broadcast_received(bcast_obj), br_bb.hide()], x=60, y=60 if bcast_obj == ctx.broadcasts["SCENE_EXIT"] else 160)

    br_bb.add_script(
        [
            br_bb.when_broadcast_received(bbcasts["START_BRUSHING"]),
            br_bb.set_variable(bvars["brushingActive"], 1),
            br_bb.go_to_xy(70, -95),
            br_bb.go_to_front_back("front"),
            br_bb.show(),
        ],
        x=60,
        y=280,
    )

    zone_checks = [
        br_bb.if_then(
            br_bb.op_and(br_bb.touching_object(z_name), br_bb.lt(var_reporter(bvars[z_var]), 5)),
            [
                br_bb.change_variable(bvars[z_var], 1),
                build_play_sfx_if_unmuted(ctx, br_bb, "snd_brush"),
                br_bb.broadcast(bbcasts["UPDATE_BRUSHING_PROGRESS"]),
            ],
        )
        for z_name, z_var, _, _ in ZONE_POSITIONS
    ]

    br_bb.add_script(
        [
            br_bb.when_flag_clicked(),
            br_bb.forever(
                [
                    br_bb.if_then(
                        br_bb.op_and(br_bb.equals(active_br, 1), br_bb.mouse_down()),
                        [
                            br_bb.go_to_xy(br_bb.mouse_x(), br_bb.mouse_y()),
                            br_bb.if_then(
                                br_bb.op_not(
                                    br_bb.op_and(
                                        br_bb.equals(br_bb.mouse_x(), var_reporter(prev_x)),
                                        br_bb.equals(br_bb.mouse_y(), var_reporter(prev_y)),
                                    )
                                ),
                                [
                                    br_bb.set_variable(prev_x, br_bb.mouse_x()),
                                    br_bb.set_variable(prev_y, br_bb.mouse_y()),
                                    br_bb.switch_costume_to("brush_active_1"),
                                    *zone_checks,
                                    br_bb.wait(0.06),
                                    br_bb.switch_costume_to("brush_active_2"),
                                ],
                            ),
                        ],
                    ),
                    br_bb.wait(0.04),
                ]
            ),
        ],
        x=420,
        y=60,
    )

    # --- BrushingFoam ---
    fbb = BlockBuilder(ctx.sprites["BrushingFoam"], ctx.project.ids)
    for bcast_obj in (ctx.broadcasts["SCENE_EXIT"], bbcasts["BRUSHING_COMPLETE"], ctx.broadcasts["SCENE_BREAKFAST"]):
        fbb.add_script([fbb.when_broadcast_received(bcast_obj), fbb.hide()], x=60, y=60 if bcast_obj == ctx.broadcasts["SCENE_EXIT"] else 160)
    fbb.add_script(
        [
            fbb.when_broadcast_received(bbcasts["UPDATE_BRUSHING_PROGRESS"]),
            fbb.go_to_xy(fbb.mouse_x(), fbb.mouse_y()),
            fbb.go_to_front_back("front"),
            fbb.show(),
            fbb.switch_costume_to("foam_1"),
            fbb.wait(0.08),
            fbb.switch_costume_to("foam_2"),
        ],
        x=60,
        y=280,
    )

    # --- Progress & Germ Reduction Controller ---
    p_var = var_reporter(bvars["brushingProgress"])
    comp_var = var_reporter(bvars["brushingCompleted"])
    cbb.add_script(
        [
            cbb.when_broadcast_received(bbcasts["UPDATE_BRUSHING_PROGRESS"]),
            cbb.set_variable(bvars["brushingProgress"], 0),
            *[
                cbb.if_then(
                    cbb.op_not(cbb.lt(var_reporter(bvars[z_var]), 5)),
                    [cbb.change_variable(bvars["brushingProgress"], 1)],
                )
                for _, z_var, _, _ in ZONE_POSITIONS
            ],
            cbb.if_then(
                cbb.op_and(cbb.equals(p_var, 4), cbb.equals(comp_var, 0)),
                [
                    cbb.set_variable(bvars["brushingCompleted"], 1),
                    cbb.set_variable(bvars["brushingActive"], 0),
                    cbb.broadcast(bbcasts["BRUSHING_COMPLETE"]),
                ],
            ),
        ],
        x=820,
        y=640,
    )

    # Germ1 & Germ2 shrink/fade + humorous reaction on UPDATE_BRUSHING_PROGRESS
    for g_name in (SPRITE_GERM_1, SPRITE_GERM_2):
        gbb = BlockBuilder(ctx.sprites[g_name], ctx.project.ids)
        gbb.add_script(
            [
                gbb.when_broadcast_received(bbcasts["UPDATE_BRUSHING_PROGRESS"]),
                gbb.if_then(
                    gbb.gt(p_var, 0),
                    [gbb.switch_costume_to("germ1_surprised" if g_name == SPRITE_GERM_1 else "germ2_surprised")],
                ),
                gbb.if_then(gbb.equals(p_var, 1), [gbb.set_size_to(56), gbb.set_effect_to("GHOST", 20)]),
                gbb.if_then(
                    gbb.equals(p_var, 2),
                    [
                        gbb.set_size_to(44),
                        gbb.set_effect_to("GHOST", 45),
                        *([gbb.play_sound("VO_GERM1_BRUSH_REACT")] if (g_name == SPRITE_GERM_1 and voiced_mode) else []),
                        *([gbb.say_for_secs("Oh no! The toothbrush!", 1.2)] if g_name == SPRITE_GERM_1 else []),
                    ],
                ),
                gbb.if_then(gbb.equals(p_var, 3), [gbb.set_size_to(32), gbb.set_effect_to("GHOST", 72)]),
            ],
            x=440,
            y=580,
        )

    # BrushProgressBar
    pbb = BlockBuilder(ctx.sprites["BrushProgressBar"], ctx.project.ids)
    for bcast_obj in (ctx.broadcasts["SCENE_EXIT"], bbcasts["BRUSHING_COMPLETE"], ctx.broadcasts["SCENE_BREAKFAST"]):
        pbb.add_script([pbb.when_broadcast_received(bcast_obj), pbb.hide()], x=60, y=60 if bcast_obj == ctx.broadcasts["SCENE_EXIT"] else 160)
    pbb.add_script(
        [
            pbb.when_broadcast_received(bbcasts["START_BRUSHING"]),
            pbb.switch_costume_to("prog_0"),
            pbb.go_to_xy(70, 140),
            pbb.go_to_front_back("front"),
            pbb.show(),
        ],
        x=60,
        y=280,
    )
    pbb.add_script(
        [
            pbb.when_broadcast_received(bbcasts["UPDATE_BRUSHING_PROGRESS"]),
            *[
                pbb.if_then(pbb.equals(p_var, i), [pbb.switch_costume_to(f"prog_{i}")])
                for i in range(5)
            ],
        ],
        x=60,
        y=460,
    )

    # --- Completion Reward, Sparkles, Card & Continue to Breakfast ---
    rew_var = var_reporter(bvars["brushingRewardGiven"])
    cbb.add_script(
        [
            cbb.when_broadcast_received(bbcasts["BRUSHING_COMPLETE"]),
            cbb.if_then(
                cbb.equals(rew_var, 0),
                [
                    cbb.set_variable(bvars["brushingRewardGiven"], 1),
                    cbb.change_variable(ctx.vars["brushScore"], 10),
                    cbb.change_variable(ctx.vars["gameScore"], 10),
                    build_play_sfx_if_unmuted(ctx, cbb, "snd_positive"),
                ],
            ),
        ],
        x=820,
        y=1020,
    )

    sp_bb = BlockBuilder(ctx.sprites["BrushSparkle"], ctx.project.ids)
    for bcast_obj in (ctx.broadcasts["SCENE_EXIT"], ctx.broadcasts["SCENE_BREAKFAST"]):
        sp_bb.add_script([sp_bb.when_broadcast_received(bcast_obj), sp_bb.hide()], x=60, y=60 if bcast_obj == ctx.broadcasts["SCENE_EXIT"] else 160)
    sp_bb.add_script(
        [
            sp_bb.when_broadcast_received(bbcasts["BRUSHING_COMPLETE"]),
            sp_bb.go_to_xy(70, 22),
            sp_bb.go_to_front_back("front"),
            sp_bb.show(),
            sp_bb.repeat(6, [sp_bb.switch_costume_to("sparkle_1"), sp_bb.wait(0.18), sp_bb.switch_costume_to("sparkle_2"), sp_bb.wait(0.18)]),
        ],
        x=60,
        y=280,
    )

    card_bb = BlockBuilder(ctx.sprites["CompletionCard"], ctx.project.ids)
    for bcast_obj in (ctx.broadcasts["SCENE_EXIT"], ctx.broadcasts["SCENE_BREAKFAST"]):
        card_bb.add_script([card_bb.when_broadcast_received(bcast_obj), card_bb.hide()], x=60, y=60 if bcast_obj == ctx.broadcasts["SCENE_EXIT"] else 160)
    card_bb.add_script(
        [
            card_bb.when_broadcast_received(bbcasts["BRUSHING_COMPLETE"]),
            card_bb.wait(0.6),
            card_bb.go_to_xy(0, 22),
            card_bb.go_to_front_back("front"),
            card_bb.show(),
        ],
        x=60,
        y=280,
    )

    cont_bb = BlockBuilder(ctx.sprites["ContinueBreakfastButton"], ctx.project.ids)
    for bcast_obj in (ctx.broadcasts["SCENE_EXIT"], ctx.broadcasts["SCENE_BREAKFAST"]):
        cont_bb.add_script([cont_bb.when_broadcast_received(bcast_obj), cont_bb.hide()], x=60, y=60 if bcast_obj == ctx.broadcasts["SCENE_EXIT"] else 160)
    cont_bb.add_script(
        [
            cont_bb.when_broadcast_received(bbcasts["BRUSHING_COMPLETE"]),
            cont_bb.wait(0.7),
            cont_bb.go_to_xy(0, -118),
            cont_bb.go_to_front_back("front"),
            cont_bb.show(),
        ],
        x=60,
        y=280,
    )
    cont_bb.add_script(
        [
            cont_bb.when_sprite_clicked(),
            build_play_sfx_if_unmuted(ctx, cont_bb, "snd_transition"),
            cont_bb.broadcast(ctx.broadcasts["SCENE_BREAKFAST"]),
        ],
        x=60,
        y=460,
    )

    if include_breakfast_placeholder:
        # Temporary Breakfast Chapter Banner + Play Again
        bk_bb = BlockBuilder(ctx.sprites["BreakfastBanner"], ctx.project.ids)
        bk_bb.add_script([bk_bb.when_broadcast_received(ctx.broadcasts["SCENE_EXIT"]), bk_bb.hide()], x=60, y=60)
        bk_bb.add_script(
            [
                bk_bb.when_broadcast_received(ctx.broadcasts["SCENE_BREAKFAST"]),
                bk_bb.go_to_xy(0, 25),
                bk_bb.go_to_front_back("front"),
                bk_bb.show(),
            ],
            x=60,
            y=180,
        )

        # RestartButton shows on SCENE_BREAKFAST (end of chapter)
        rst_bb = BlockBuilder(ctx.sprites[SPRITE_RESTART_BUTTON], ctx.project.ids)
        rst_bb.add_script(
            [
                rst_bb.when_broadcast_received(ctx.broadcasts["SCENE_BREAKFAST"]),
                rst_bb.go_to_xy(0, -118),
                rst_bb.go_to_front_back("front"),
                rst_bb.show(),
            ],
            x=60,
            y=560,
        )

    # Also ensure StartButton/NextButton/DialoguePanel/MuteButton are wired cleanly
    _wire_shared_ui_buttons(ctx, include_next_button=include_next_button)


def _wire_shared_ui_buttons(ctx: GameContext, *, include_next_button: bool = True) -> None:
    """Wire TitleLogo, DialoguePanel, MuteButton, StartButton, NextButton, RestartButton click/visibility."""
    scene_var = var_reporter(ctx.vars["currentScene"])
    lock_var = var_reporter(ctx.vars["transitionLock"])
    active_var = var_reporter(ctx.vars["dialogueActive"])
    muted_var = var_reporter(ctx.vars["audioMuted"])

    logo_bb = BlockBuilder(ctx.sprites["TitleLogo"], ctx.project.ids)
    logo_bb.add_script([logo_bb.when_broadcast_received(ctx.broadcasts["SCENE_EXIT"]), logo_bb.hide()], x=60, y=60)
    logo_bb.add_script(
        [
            logo_bb.when_broadcast_received(ctx.broadcasts["SCENE_ENTER"]),
            logo_bb.if_else(
                logo_bb.equals(scene_var, "BG_Intro"),
                [logo_bb.go_to_xy(0, 92), logo_bb.go_to_front_back("front"), logo_bb.show()],
                [logo_bb.hide()],
            ),
        ],
        x=60,
        y=180,
    )

    panel_bb = BlockBuilder(ctx.sprites["DialoguePanel"], ctx.project.ids)
    for bcast_obj in (ctx.broadcasts["SCENE_EXIT"], ctx.broadcasts["DIALOGUE_COMPLETE"], ctx.broadcasts["SCENE_BREAKFAST"]):
        panel_bb.add_script([panel_bb.when_broadcast_received(bcast_obj), panel_bb.hide()], x=60, y=60 if bcast_obj == ctx.broadcasts["SCENE_EXIT"] else 160)
    panel_bb.add_script(
        [
            panel_bb.when_broadcast_received(ctx.broadcasts["SHOW_DIALOGUE"]),
            panel_bb.if_then(panel_bb.equals(active_var, 1), [panel_bb.go_to_xy(0, -138), panel_bb.show()]),
        ],
        x=60,
        y=280,
    )

    mute_bb = BlockBuilder(ctx.sprites["MuteButton"], ctx.project.ids)
    mute_bb.add_script(
        [
            mute_bb.when_flag_clicked(),
            mute_bb.go_to_xy(214, 154),
            mute_bb.switch_costume_to("mute_off"),
            mute_bb.go_to_front_back("front"),
            mute_bb.show(),
        ],
        x=60,
        y=60,
    )
    mute_bb.add_script(
        [
            mute_bb.when_sprite_clicked(),
            mute_bb.if_else(
                mute_bb.equals(muted_var, 0),
                [mute_bb.set_variable(ctx.vars["audioMuted"], 1), mute_bb.switch_costume_to("mute_on")],
                [mute_bb.set_variable(ctx.vars["audioMuted"], 0), mute_bb.switch_costume_to("mute_off"), mute_bb.play_sound("snd_click")],
            ),
        ],
        x=60,
        y=260,
    )

    sbb = BlockBuilder(ctx.sprites[SPRITE_START_BUTTON], ctx.project.ids)
    sbb.add_script(
        [
            sbb.when_sprite_clicked(),
            sbb.if_then(
                sbb.equals(lock_var, 0),
                [sbb.set_size_to(94), build_play_sfx_if_unmuted(ctx, sbb, "snd_click"), sbb.wait(0.08), sbb.set_size_to(100), sbb.broadcast(ctx.broadcasts["START_GAME"])],
            ),
        ],
        x=60,
        y=60,
    )
    sbb.add_script(
        [
            sbb.when_broadcast_received(ctx.broadcasts["SCENE_ENTER"]),
            sbb.if_else(
                sbb.equals(scene_var, "BG_Intro"),
                [sbb.go_to_xy(0, -108), sbb.go_to_front_back("front"), sbb.show()],
                [sbb.hide()],
            ),
        ],
        x=60,
        y=280,
    )
    sbb.add_script([sbb.when_broadcast_received(ctx.broadcasts["SCENE_EXIT"]), sbb.hide()], x=60, y=480)

    if include_next_button:
        nbb = BlockBuilder(ctx.sprites[SPRITE_NEXT_BUTTON], ctx.project.ids)
        nbb.add_script(
            [
                nbb.when_sprite_clicked(),
                nbb.if_then(
                    nbb.op_and(nbb.equals(lock_var, 0), nbb.equals(active_var, 1)),
                    [nbb.set_size_to(94), build_play_sfx_if_unmuted(ctx, nbb, "snd_click"), nbb.wait(0.08), nbb.set_size_to(100), nbb.broadcast(ctx.broadcasts["NEXT_DIALOGUE"])],
                ),
            ],
            x=60,
            y=60,
        )
        nbb.add_script(
            [
                nbb.when_broadcast_received(ctx.broadcasts["SHOW_DIALOGUE"]),
                nbb.if_then(nbb.equals(active_var, 1), [nbb.go_to_xy(156, -138), nbb.go_to_front_back("front"), nbb.show()]),
            ],
            x=60,
            y=280,
        )
        for bcast_obj in (ctx.broadcasts["SCENE_EXIT"], ctx.broadcasts["DIALOGUE_COMPLETE"]):
            nbb.add_script([nbb.when_broadcast_received(bcast_obj), nbb.hide()], x=60, y=460 if bcast_obj == ctx.broadcasts["SCENE_EXIT"] else 580)

    rbb = BlockBuilder(ctx.sprites[SPRITE_RESTART_BUTTON], ctx.project.ids)
    rbb.add_script(
        [
            rbb.when_sprite_clicked(),
            rbb.if_then(
                rbb.equals(lock_var, 0),
                [rbb.set_size_to(94), build_play_sfx_if_unmuted(ctx, rbb, "snd_click"), rbb.wait(0.08), rbb.set_size_to(100), rbb.broadcast(ctx.broadcasts["RESET_GAME"])],
            ),
        ],
        x=60,
        y=60,
    )
    rbb.add_script([rbb.when_broadcast_received(ctx.broadcasts["SCENE_EXIT"]), rbb.hide()], x=60, y=280)
