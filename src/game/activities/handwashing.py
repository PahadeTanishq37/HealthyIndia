"""Phase 7 Breakfast story, Mother character, HandZoom discovery, Handwashing Mission, and School transition."""

from __future__ import annotations

from src.game.animation import build_play_sfx_if_unmuted
from src.game.constants import (
    HANDWASH_BROADCASTS,
    SPEAKER_AARAV,
    SPEAKER_GERM,
    SPEAKER_MOTHER,
    SPRITE_AARAV,
    SPRITE_GERM_1,
    SPRITE_GERM_2,
    SPRITE_MOTHER,
    SPRITE_RESTART_BUTTON,
)
from src.game.game_state import GameContext
from src.game.scene_manager import build_scene_transition_sequence
from src.scratch.blocks import BlockBuilder, var_reporter
from src.scratch.project import BroadcastRef, VarRef

HANDWASH_VAR_NAMES: tuple[str, ...] = (
    "handwashStage",
    "handsWet",
    "soapApplied",
    "scrubProgress",
    "scrubActiveTime",
    "palmsCleaned",
    "backsCleaned",
    "betweenFingersCleaned",
    "thumbsCleaned",
    "fingertipsCleaned",
    "handsRinsed",
    "handsDried",
    "handwashCompleted",
    "handwashRewardGiven",
    "waterRunning",
)

HW_ZONES: tuple[tuple[str, str, int, int], ...] = (
    ("ZonePalms", "palmsCleaned", -42, -10),
    ("ZoneBacks", "backsCleaned", 42, -10),
    ("ZoneBetween", "betweenFingersCleaned", 0, 12),
    ("ZoneThumbs", "thumbsCleaned", -58, 22),
    ("ZoneFingertips", "fingertipsCleaned", 58, 22),
)


def init_handwashing_state(ctx: GameContext) -> tuple[dict[str, VarRef], dict[str, BroadcastRef]]:
    """Register Handwashing Stage variables, broadcasts, and handwashScore monitor."""
    stage = ctx.project.stage
    hw_vars = {
        name: stage.add_variable(name, initial_value="" if name == "handwashStage" else 0)
        for name in HANDWASH_VAR_NAMES
    }
    hw_bcasts = {name: stage.add_broadcast(name) for name in HANDWASH_BROADCASTS}
    ctx.project.add_variable_monitor(ctx.vars["handwashScore"], x=10, y=70, visible=True)
    return hw_vars, hw_bcasts


def build_phase7_stage_and_controller_scripts(
    ctx: GameContext,
    hw_vars: dict[str, VarRef],
    hw_bcasts: dict[str, BroadcastRef],
    *,
    include_magnify_transition: bool = False,
    vo_vars: dict[str, VarRef] | None = None,
    use_explicit_hand_germ_guard: bool = False,
) -> None:
    """Extend Stage backdrop switcher and GameController chapter transitions."""
    if include_magnify_transition and "MAGNIFY_HANDS_TRANSITION" not in hw_bcasts:
        hw_bcasts["MAGNIFY_HANDS_TRANSITION"] = ctx.project.stage.add_broadcast("MAGNIFY_HANDS_TRANSITION")
    # Stage: switch backdrops for BG_Breakfast, BG_Breakfast_Return, BG_HandZoom, BG_Handwash
    stage_bb = BlockBuilder(ctx.project.stage, ctx.project.ids)
    scene_var = var_reporter(ctx.vars["currentScene"])
    stage_bb.add_script(
        [
            stage_bb.when_broadcast_received(ctx.broadcasts["SCENE_ENTER"]),
            stage_bb.if_then(
                stage_bb.op_or(
                    stage_bb.equals(scene_var, "BG_Breakfast"),
                    stage_bb.equals(scene_var, "BG_Breakfast_Return"),
                ),
                [stage_bb.switch_backdrop_to("BG_Breakfast")],
            ),
            stage_bb.if_then(stage_bb.equals(scene_var, "BG_HandZoom"), [stage_bb.switch_backdrop_to("BG_HandZoom")]),
            stage_bb.if_then(stage_bb.equals(scene_var, "BG_Handwash"), [stage_bb.switch_backdrop_to("BG_Handwash")]),
        ],
        x=440,
        y=60,
    )

    # GameController: transitions between Breakfast -> HandZoom -> Handwash -> Breakfast_Return -> School
    cbb = BlockBuilder(ctx.sprites["GameController"], ctx.project.ids)
    lock_var = var_reporter(ctx.vars["transitionLock"])

    cbb.add_script(
        [
            cbb.when_broadcast_received(ctx.broadcasts["SCENE_BREAKFAST"]),
            cbb.if_then(
                cbb.equals(lock_var, 0),
                build_scene_transition_sequence(ctx, cbb, "BG_Breakfast"),
            ),
        ],
        x=1220,
        y=60,
    )

    handwash_transition_blocks = [
        cbb.set_variable(ctx.vars["transitionLock"], 1),
        cbb.broadcast_and_wait(ctx.broadcasts["SCENE_EXIT"]),
        cbb.set_variable(ctx.vars["currentScene"], "BG_Handwash"),
        cbb.broadcast_and_wait(ctx.broadcasts["SCENE_ENTER"]),
        cbb.broadcast(hw_bcasts["START_HANDWASH"]),
        cbb.set_variable(ctx.vars["transitionLock"], 0),
    ]

    if use_explicit_hand_germ_guard and vo_vars is not None and "HAND_GERM_DIALOGUE_COMPLETE" in ctx.broadcasts:
        cbb.add_script(
            [
                cbb.when_broadcast_received(ctx.broadcasts["DIALOGUE_COMPLETE"]),
                cbb.if_else(
                    cbb.equals(scene_var, "BG_Breakfast"),
                    [
                        cbb.set_variable(ctx.vars["transitionLock"], 1),
                        cbb.broadcast_and_wait(hw_bcasts["MAGNIFY_HANDS_TRANSITION"]),
                        *build_scene_transition_sequence(ctx, cbb, "BG_HandZoom"),
                    ]
                    if include_magnify_transition
                    else build_scene_transition_sequence(ctx, cbb, "BG_HandZoom"),
                    [
                        cbb.if_then(
                            cbb.equals(scene_var, "BG_Breakfast_Return"),
                            [cbb.broadcast(hw_bcasts["READY_FOR_SCHOOL"])],
                        )
                    ],
                ),
            ],
            x=1220,
            y=440,
        )
        hz_guard = cbb.op_and(
            cbb.equals(scene_var, "BG_HandZoom"),
            cbb.op_and(
                cbb.equals(var_reporter(vo_vars["handGermDialogueStarted"]), 1),
                cbb.op_and(
                    cbb.equals(var_reporter(vo_vars["handGermLinesFinished"]), 1),
                    cbb.op_and(
                        cbb.equals(var_reporter(vo_vars["handGermDialogueCompleted"]), 1),
                        cbb.op_and(
                            cbb.equals(var_reporter(vo_vars["dialogueCancelled"]), 0),
                            cbb.equals(var_reporter(vo_vars["handwashStarted"]), 0),
                        ),
                    ),
                ),
            ),
        )
        cbb.add_script(
            [
                cbb.when_broadcast_received(ctx.broadcasts["HAND_GERM_DIALOGUE_COMPLETE"]),
                cbb.if_then(
                    hz_guard,
                    [
                        cbb.set_variable(vo_vars["handwashStarted"], 1),
                        *handwash_transition_blocks,
                    ],
                ),
            ],
            x=1220,
            y=740,
        )
    else:
        cbb.add_script(
            [
                cbb.when_broadcast_received(ctx.broadcasts["DIALOGUE_COMPLETE"]),
                cbb.if_else(
                    cbb.equals(scene_var, "BG_Breakfast"),
                    [
                        cbb.set_variable(ctx.vars["transitionLock"], 1),
                        cbb.broadcast_and_wait(hw_bcasts["MAGNIFY_HANDS_TRANSITION"]),
                        *build_scene_transition_sequence(ctx, cbb, "BG_HandZoom"),
                    ]
                    if include_magnify_transition
                    else build_scene_transition_sequence(ctx, cbb, "BG_HandZoom"),
                    [
                        cbb.if_else(
                            cbb.equals(scene_var, "BG_HandZoom"),
                            handwash_transition_blocks,
                            [
                                cbb.if_then(
                                    cbb.equals(scene_var, "BG_Breakfast_Return"),
                                    [cbb.broadcast(hw_bcasts["READY_FOR_SCHOOL"])],
                                )
                            ],
                        )
                    ],
                ),
            ],
            x=1220,
            y=440,
        )

    cbb.add_script(
        [
            cbb.when_broadcast_received(hw_bcasts["RETURN_TO_BREAKFAST"]),
            cbb.if_then(
                cbb.equals(lock_var, 0),
                build_scene_transition_sequence(ctx, cbb, "BG_Breakfast_Return"),
            ),
        ],
        x=1220,
        y=980,
    )

    # Reset handwash state on SCENE_EXIT / RESET_GAME
    reset_blocks = [
        cbb.set_variable(v, "" if k == "handwashStage" else 0) for k, v in hw_vars.items()
    ]
    cbb.add_script(
        [cbb.when_broadcast_received(ctx.broadcasts["RESET_GAME"]), *reset_blocks],
        x=1220,
        y=1300,
    )


def build_mother_and_breakfast_character_scripts(
    ctx: GameContext,
    anim_vars: dict[str, VarRef],
    hw_bcasts: dict[str, BroadcastRef],
    *,
    include_aarav_and_germs: bool = True,
    include_school_transition_card: bool = True,
    include_show_dialogue: bool = True,
    voiced_mode: bool = False,
    include_magnify_transition: bool = False,
) -> None:
    """Attach Mother animation loop + Breakfast/HandZoom/School-uniform choreography."""
    scene_var = var_reporter(ctx.vars["currentScene"])
    idx_var = var_reporter(ctx.vars["dialogueIndex"])

    # --- Mother sprite + animState ---
    mother = ctx.sprites[SPRITE_MOTHER]
    m_anim = mother.add_variable("animState", initial_value="hidden")
    anim_vars[SPRITE_MOTHER] = m_anim
    mbb = BlockBuilder(mother, ctx.project.ids)
    m_state = var_reporter(m_anim)

    mbb.add_script(
        [
            mbb.when_flag_clicked(),
            mbb.forever(
                [
                    mbb.if_else(
                        mbb.equals(m_state, "talk"),
                        [
                            mbb.switch_costume_to("mother_talking_1"),
                            mbb.wait(0.14),
                            mbb.switch_costume_to("mother_talking_2"),
                            mbb.wait(0.14),
                            mbb.switch_costume_to("mother_talking_3"),
                            mbb.wait(0.14),
                        ],
                        [
                            mbb.if_else(
                                mbb.equals(m_state, "waving"),
                                [mbb.switch_costume_to("mother_waving"), mbb.wait(0.2)],
                                [
                                    mbb.if_then(
                                        mbb.equals(m_state, "idle"),
                                        [
                                            mbb.switch_costume_to("mother_idle"),
                                            mbb.wait(0.45),
                                            mbb.switch_costume_to("mother_blink"),
                                            mbb.wait(0.12),
                                        ],
                                    )
                                ],
                            )
                        ],
                    ),
                    mbb.wait(0.05),
                ]
            ),
        ],
        x=440,
        y=60,
    )

    mbb.add_script(
        [mbb.when_broadcast_received(ctx.broadcasts["SCENE_EXIT"]), mbb.set_variable(m_anim, "hidden"), mbb.say(""), mbb.hide()],
        x=60,
        y=60,
    )
    mbb.add_script(
        [
            mbb.when_broadcast_received(ctx.broadcasts["SCENE_ENTER"]),
            mbb.if_else(
                mbb.op_or(mbb.equals(scene_var, "BG_Breakfast"), mbb.equals(scene_var, "BG_Breakfast_Return")),
                [
                    mbb.set_size_to(84),
                    mbb.go_to_xy(135, -38),
                    mbb.set_variable(m_anim, "idle"),
                    mbb.switch_costume_to("mother_calling"),
                    mbb.show(),
                ],
                [
                    mbb.if_else(
                        mbb.equals(scene_var, "BG_HandZoom"),
                        [
                            mbb.set_size_to(72),
                            mbb.go_to_xy(175, -52),
                            mbb.set_variable(m_anim, "idle"),
                            mbb.switch_costume_to("mother_pointing"),
                            mbb.show(),
                        ],
                        [mbb.set_variable(m_anim, "hidden"), mbb.hide()],
                    )
                ],
            ),
        ],
        x=60,
        y=220,
    )
    if include_show_dialogue:
        mbb.add_script(
            [
                mbb.when_broadcast_received(ctx.broadcasts["SHOW_DIALOGUE"]),
                mbb.if_else(
                    mbb.equals(mbb.item_of_list(ctx.dialogue_speakers, idx_var), SPEAKER_MOTHER),
                    [mbb.set_variable(m_anim, "talk"), mbb.say(mbb.item_of_list(ctx.dialogue_texts, idx_var))],
                    [mbb.say(""), mbb.set_variable(m_anim, "idle")],
                ),
            ],
            x=60,
            y=520,
        )

    if include_aarav_and_germs:
        # --- Aarav extensions for BG_Breakfast, BG_HandZoom, BG_Breakfast_Return, and School ---
        abb = BlockBuilder(ctx.sprites[SPRITE_AARAV], ctx.project.ids)
        a_anim = anim_vars[SPRITE_AARAV]
        abb.add_script(
            [
                abb.when_broadcast_received(ctx.broadcasts["SCENE_ENTER"]),
                abb.if_then(
                    abb.equals(scene_var, "BG_Breakfast"),
                    [
                        abb.set_size_to(84),
                        abb.go_to_xy(-175, -48),
                        abb.set_variable(a_anim, "walk"),
                        abb.show(),
                        abb.repeat(5, [abb.change_x_by(14), abb.wait(0.08)]),
                        abb.set_variable(a_anim, "waking"),
                        abb.switch_costume_to("aarav_reaching_for_food"),
                        abb.wait(0.35),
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
                    ],
                ),
                abb.if_then(
                    abb.equals(scene_var, "BG_Breakfast_Return"),
                    [
                        abb.set_size_to(84),
                        abb.go_to_xy(-95, -52),
                        abb.set_variable(a_anim, "waking"),
                        abb.switch_costume_to("aarav_sitting"),
                        abb.show(),
                    ],
                ),
            ],
            x=440,
            y=1180,
        )

        # Eating & School Uniform sequence on READY_FOR_SCHOOL
        abb.add_script(
            [
                abb.when_broadcast_received(hw_bcasts["READY_FOR_SCHOOL"]),
                abb.set_variable(a_anim, "waking"),
                abb.repeat(
                    3,
                    [
                        abb.switch_costume_to("aarav_eating_1"),
                        abb.wait(0.22),
                        abb.switch_costume_to("aarav_eating_2"),
                        abb.wait(0.22),
                    ],
                ),
                abb.say_for_secs("Yum! That was a healthy breakfast!", 1.4),
                abb.switch_costume_to("aarav_school_uniform_happy"),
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
            ],
            x=440,
            y=1580,
        )

    mbb.add_script(
        [
            mbb.when_broadcast_received(hw_bcasts["READY_FOR_SCHOOL"]),
            mbb.set_variable(m_anim, "waking"),
            mbb.switch_costume_to("mother_smiling"),
            mbb.wait(1.5),
            *([mbb.play_sound("VO_MOTHER_SCHOOL_BYE")] if voiced_mode else []),
            mbb.say_for_secs("It's time for school! Have a great day!", 1.6),
            mbb.set_variable(m_anim, "waving"),
        ],
        x=60,
        y=760,
    )
    if include_magnify_transition and "MAGNIFY_HANDS_TRANSITION" in hw_bcasts:
        mbb.add_script(
            [
                mbb.when_broadcast_received(hw_bcasts["MAGNIFY_HANDS_TRANSITION"]),
                mbb.set_variable(m_anim, "waking"),
                mbb.switch_costume_to("mother_pointing"),
                mbb.wait(0.35),
            ],
            x=60,
            y=940,
        )

    # --- MagnifiedHands & HandZoom Germs ---
    mh_bb = BlockBuilder(ctx.sprites["MagnifiedHands"], ctx.project.ids)
    mh_bb.add_script([mh_bb.when_broadcast_received(ctx.broadcasts["SCENE_EXIT"]), mh_bb.hide()], x=60, y=60)
    mh_bb.add_script(
        [
            mh_bb.when_broadcast_received(hw_bcasts["REVEAL_HANDS"]),
            mh_bb.go_to_xy(0, 14),
            *(
                [
                    mh_bb.go_to_front_back("back"),
                    mh_bb.set_size_to(45),
                    mh_bb.show(),
                    mh_bb.repeat(5, [mh_bb.change_size_by(11), mh_bb.wait(0.05)]),
                    mh_bb.set_size_to(100),
                ]
                if include_magnify_transition
                else [mh_bb.show(), mh_bb.wait(0.4)]
            ),
        ],
        x=60,
        y=180,
    )
    if include_magnify_transition and "HandMagnifyingGlass" in ctx.sprites and "MAGNIFY_HANDS_TRANSITION" in hw_bcasts:
        mg_bb = BlockBuilder(ctx.sprites["HandMagnifyingGlass"], ctx.project.ids)
        for b_obj, y_off in (
            (ctx.broadcasts["RESET_GAME"], 60),
            (ctx.broadcasts["SCENE_EXIT"], 160),
            (ctx.broadcasts["SCENE_ENTER"], 260),
        ):
            mg_bb.add_script([mg_bb.when_broadcast_received(b_obj), mg_bb.hide()], x=60, y=y_off)
        mg_bb.add_script(
            [
                mg_bb.when_broadcast_received(hw_bcasts["MAGNIFY_HANDS_TRANSITION"]),
                mg_bb.wait(0.45),
                mg_bb.go_to_xy(-95, -24),
                mg_bb.go_to_front_back("front"),
                mg_bb.set_size_to(45),
                mg_bb.show(),
                mg_bb.repeat(5, [mg_bb.change_size_by(12), mg_bb.wait(0.06)]),
                mg_bb.wait(0.25),
            ],
            x=60,
            y=380,
        )

    if include_aarav_and_germs:
        for g_name, rx, ry in ((SPRITE_GERM_1, -48, 22), (SPRITE_GERM_2, 46, 18)):
            gbb = BlockBuilder(ctx.sprites[g_name], ctx.project.ids)
            g_anim = anim_vars[g_name]
            gbb.add_script(
                [
                    gbb.when_broadcast_received(hw_bcasts["REVEAL_HAND_GERMS"]),
                    gbb.set_effect_to("GHOST", 0),
                    gbb.set_size_to(62),
                    gbb.go_to_xy(rx, ry),
                    gbb.go_to_front_back("front"),
                    gbb.set_variable(g_anim, "idle"),
                    gbb.show(),
                    build_play_sfx_if_unmuted(ctx, gbb, "snd_germ_pop"),
                ],
                x=440,
                y=820,
            )

    if include_school_transition_card:
        # SchoolTransitionCard + RestartButton at end of chapter
        sc_bb = BlockBuilder(ctx.sprites["SchoolTransitionCard"], ctx.project.ids)
        sc_bb.add_script([sc_bb.when_broadcast_received(ctx.broadcasts["SCENE_EXIT"]), sc_bb.hide()], x=60, y=60)
        sc_bb.add_script(
            [
                sc_bb.when_broadcast_received(hw_bcasts["READY_FOR_SCHOOL"]),
                sc_bb.wait(5.2),
                sc_bb.go_to_xy(0, 22),
                sc_bb.go_to_front_back("front"),
                sc_bb.show(),
            ],
            x=60,
            y=180,
        )
        rst_bb = BlockBuilder(ctx.sprites[SPRITE_RESTART_BUTTON], ctx.project.ids)
        rst_bb.add_script(
            [
                rst_bb.when_broadcast_received(hw_bcasts["READY_FOR_SCHOOL"]),
                rst_bb.wait(5.3),
                rst_bb.go_to_xy(0, -118),
                rst_bb.go_to_front_back("front"),
                rst_bb.show(),
            ],
            x=60,
            y=760,
        )


def build_handwashing_mission_scripts(
    ctx: GameContext,
    anim_vars: dict[str, VarRef],
    hw_vars: dict[str, VarRef],
    hw_bcasts: dict[str, BroadcastRef],
) -> None:
    """Build the 5-stage interactive Handwashing Mission in BG_Handwash."""
    stage_var = var_reporter(hw_vars["handwashStage"])
    water_var = var_reporter(hw_vars["waterRunning"])
    scrub_prog_var = var_reporter(hw_vars["scrubProgress"])
    hw_comp_var = var_reporter(hw_vars["handwashCompleted"])
    hw_rew_var = var_reporter(hw_vars["handwashRewardGiven"])

    hw_sprites = (
        "WaterTap",
        "WaterStream",
        "SoapDispenser",
        "SoapBubbles",
        "LeftHand",
        "RightHand",
        "CleanTowel",
        "HandwashProgressBar",
        "HandwashInstructionPanel",
        "HandwashCompletionCard",
        "ReturnBreakfastButton",
        *(z[0] for z in HW_ZONES),
    )
    for s_name in hw_sprites:
        bb = BlockBuilder(ctx.sprites[s_name], ctx.project.ids)
        bb.add_script([bb.when_broadcast_received(ctx.broadcasts["SCENE_EXIT"]), bb.hide()], x=60, y=60)
        bb.add_script([bb.when_broadcast_received(hw_bcasts["RETURN_TO_BREAKFAST"]), bb.hide()], x=60, y=160)

    # Instruction Panel
    ibb = BlockBuilder(ctx.sprites["HandwashInstructionPanel"], ctx.project.ids)
    ibb.add_script(
        [
            ibb.when_broadcast_received(hw_bcasts["START_HANDWASH"]),
            ibb.set_variable(hw_vars["handwashStage"], "wet"),
            ibb.switch_costume_to("hw_inst_wet"),
            ibb.go_to_xy(0, 146),
            ibb.go_to_front_back("front"),
            ibb.show(),
        ],
        x=60,
        y=280,
    )
    for b_key, cost_name in (
        ("HANDWASH_SOAP", "hw_inst_soap"),
        ("HANDWASH_SCRUB", "hw_inst_scrub"),
        ("HANDWASH_RINSE", "hw_inst_rinse"),
        ("HANDWASH_DRY", "hw_inst_dry"),
    ):
        ibb.add_script(
            [ibb.when_broadcast_received(hw_bcasts[b_key]), ibb.switch_costume_to(cost_name)],
            x=60,
            y=480 if b_key == "HANDWASH_SOAP" else (580 if b_key == "HANDWASH_SCRUB" else (680 if b_key == "HANDWASH_RINSE" else 780)),
        )
    ibb.add_script([ibb.when_broadcast_received(hw_bcasts["HANDWASH_COMPLETE"]), ibb.hide()], x=60, y=880)

    # LeftHand & RightHand
    for h_name, hx, prefix in (("LeftHand", -45, "lhand"), ("RightHand", 45, "rhand")):
        hbb = BlockBuilder(ctx.sprites[h_name], ctx.project.ids)
        hbb.add_script(
            [
                hbb.when_broadcast_received(hw_bcasts["START_HANDWASH"]),
                hbb.switch_costume_to(f"{prefix}_dry"),
                hbb.go_to_xy(hx, -28),
                hbb.go_to_front_back("front"),
                hbb.show(),
            ],
            x=60,
            y=280,
        )
        hbb.add_script([hbb.when_broadcast_received(hw_bcasts["HANDWASH_WET"]), hbb.switch_costume_to(f"{prefix}_wet")], x=60, y=460)
        hbb.add_script([hbb.when_broadcast_received(hw_bcasts["HANDWASH_SOAP"]), hbb.switch_costume_to(f"{prefix}_soap")], x=60, y=560)
        hbb.add_script([hbb.when_broadcast_received(hw_bcasts["HANDWASH_RINSE"]), hbb.switch_costume_to(f"{prefix}_wet")], x=60, y=660)
        hbb.add_script([hbb.when_broadcast_received(hw_bcasts["HANDWASH_DRY"]), hbb.switch_costume_to(f"{prefix}_clean")], x=60, y=760)
        hbb.add_script([hbb.when_broadcast_received(hw_bcasts["HANDWASH_COMPLETE"]), hbb.hide()], x=60, y=860)

    # WaterTap & WaterStream
    tbb = BlockBuilder(ctx.sprites["WaterTap"], ctx.project.ids)
    tbb.add_script(
        [
            tbb.when_broadcast_received(hw_bcasts["START_HANDWASH"]),
            tbb.switch_costume_to("tap_off"),
            tbb.go_to_xy(0, 78),
            tbb.go_to_front_back("front"),
            tbb.show(),
        ],
        x=60,
        y=280,
    )
    tbb.add_script(
        [
            tbb.when_sprite_clicked(),
            tbb.if_else(
                tbb.equals(stage_var, "wet"),
                [
                    tbb.switch_costume_to("tap_on"),
                    tbb.set_variable(hw_vars["waterRunning"], 1),
                    tbb.set_variable(hw_vars["handsWet"], 1),
                    tbb.change_variable(ctx.vars["handwashScore"], 10),
                    tbb.change_variable(ctx.vars["gameScore"], 10),
                    build_play_sfx_if_unmuted(ctx, tbb, "snd_water"),
                    tbb.broadcast_and_wait(hw_bcasts["HANDWASH_WET"]),
                    tbb.wait(0.6),
                    tbb.set_variable(hw_vars["handwashStage"], "soap"),
                    tbb.broadcast(hw_bcasts["HANDWASH_SOAP"]),
                ],
                [
                    tbb.if_else(
                        tbb.equals(stage_var, "rinse"),
                        [
                            tbb.switch_costume_to("tap_on"),
                            tbb.set_variable(hw_vars["waterRunning"], 1),
                            tbb.set_variable(hw_vars["handsRinsed"], 1),
                            tbb.change_variable(ctx.vars["handwashScore"], 10),
                            tbb.change_variable(ctx.vars["gameScore"], 10),
                            build_play_sfx_if_unmuted(ctx, tbb, "snd_water"),
                            tbb.broadcast_and_wait(hw_bcasts["HANDWASH_RINSE"]),
                            tbb.wait(0.7),
                            tbb.switch_costume_to("tap_off"),
                            tbb.set_variable(hw_vars["waterRunning"], 0),
                            tbb.set_variable(hw_vars["handwashStage"], "dry"),
                            tbb.broadcast(hw_bcasts["HANDWASH_DRY"]),
                        ],
                        [
                            tbb.if_then(
                                tbb.equals(stage_var, "scrub"),
                                [tbb.say_for_secs("Keep scrubbing! Don't forget your fingers and thumbs.", 1.5)],
                            )
                        ],
                    )
                ],
            ),
        ],
        x=60,
        y=460,
    )
    tbb.add_script([tbb.when_broadcast_received(hw_bcasts["HANDWASH_SOAP"]), tbb.switch_costume_to("tap_off"), tbb.set_variable(hw_vars["waterRunning"], 0)], x=60, y=960)
    tbb.add_script([tbb.when_broadcast_received(hw_bcasts["HANDWASH_COMPLETE"]), tbb.hide()], x=60, y=1080)

    ws_bb = BlockBuilder(ctx.sprites["WaterStream"], ctx.project.ids)
    ws_bb.add_script(
        [
            ws_bb.when_flag_clicked(),
            ws_bb.forever(
                [
                    ws_bb.if_else(
                        ws_bb.equals(water_var, 1),
                        [
                            ws_bb.go_to_xy(26, 48),
                            ws_bb.show(),
                            ws_bb.switch_costume_to("stream_1"),
                            ws_bb.wait(0.09),
                            ws_bb.switch_costume_to("stream_2"),
                            ws_bb.wait(0.09),
                            ws_bb.switch_costume_to("stream_3"),
                            ws_bb.wait(0.09),
                        ],
                        [ws_bb.hide(), ws_bb.wait(0.08)],
                    )
                ]
            ),
        ],
        x=420,
        y=60,
    )

    # SoapDispenser & SoapBubbles
    sbb = BlockBuilder(ctx.sprites["SoapDispenser"], ctx.project.ids)
    sbb.add_script(
        [
            sbb.when_broadcast_received(hw_bcasts["START_HANDWASH"]),
            sbb.switch_costume_to("soap_idle"),
            sbb.go_to_xy(-155, -20),
            sbb.go_to_front_back("front"),
            sbb.show(),
        ],
        x=60,
        y=280,
    )
    sbb.add_script(
        [
            sbb.when_sprite_clicked(),
            sbb.if_else(
                sbb.equals(stage_var, "soap"),
                [
                    sbb.switch_costume_to("soap_pressed"),
                    sbb.set_variable(hw_vars["soapApplied"], 1),
                    sbb.change_variable(ctx.vars["handwashScore"], 10),
                    sbb.change_variable(ctx.vars["gameScore"], 10),
                    build_play_sfx_if_unmuted(ctx, sbb, "snd_soap"),
                    sbb.wait(0.25),
                    sbb.switch_costume_to("soap_idle"),
                    sbb.set_variable(hw_vars["handwashStage"], "scrub"),
                    sbb.broadcast(hw_bcasts["HANDWASH_SCRUB"]),
                ],
                [
                    sbb.if_then(
                        sbb.equals(stage_var, "wet"),
                        [sbb.say_for_secs("First, turn on the tap to wet your hands!", 1.5)],
                    )
                ],
            ),
        ],
        x=60,
        y=460,
    )
    sbb.add_script([sbb.when_broadcast_received(hw_bcasts["HANDWASH_COMPLETE"]), sbb.hide()], x=60, y=820)

    bub_bb = BlockBuilder(ctx.sprites["SoapBubbles"], ctx.project.ids)
    for b_obj in (hw_bcasts["HANDWASH_RINSE"], hw_bcasts["HANDWASH_COMPLETE"]):
        bub_bb.add_script([bub_bb.when_broadcast_received(b_obj), bub_bb.hide()], x=60, y=260 if b_obj == hw_bcasts["HANDWASH_RINSE"] else 360)
    bub_bb.add_script(
        [
            bub_bb.when_broadcast_received(hw_bcasts["UPDATE_HANDWASH_PROGRESS"]),
            bub_bb.go_to_xy(bub_bb.mouse_x(), bub_bb.mouse_y()),
            bub_bb.go_to_front_back("front"),
            bub_bb.show(),
            bub_bb.switch_costume_to("bubbles_1"),
            bub_bb.wait(0.08),
            bub_bb.switch_costume_to("bubbles_2"),
        ],
        x=60,
        y=480,
    )

    # 5 Scrubbing Zones + mouse-movement scrub loop on SoapBubbles (or HandwashProgressBar)
    for z_name, _, zx, zy in HW_ZONES:
        zbb = BlockBuilder(ctx.sprites[z_name], ctx.project.ids)
        for b_obj in (hw_bcasts["HANDWASH_RINSE"], hw_bcasts["HANDWASH_COMPLETE"]):
            zbb.add_script([zbb.when_broadcast_received(b_obj), zbb.hide()], x=60, y=240 if b_obj == hw_bcasts["HANDWASH_RINSE"] else 340)
        zbb.add_script(
            [
                zbb.when_broadcast_received(hw_bcasts["HANDWASH_SCRUB"]),
                zbb.switch_costume_to("hzone_dirty"),
                zbb.go_to_xy(zx, zy),
                zbb.go_to_front_back("front"),
                zbb.show(),
            ],
            x=60,
            y=460,
        )

    # Scrubbing detector (requires mouse_down + actual pointer movement across all 5 areas)
    scrub_sprite = ctx.sprites["HandwashProgressBar"]
    bub_sprite = ctx.sprites["SoapBubbles"]
    prev_sx = bub_sprite.add_variable("prevScrubX", initial_value=0)
    prev_sy = bub_sprite.add_variable("prevScrubY", initial_value=0)
    pbb = BlockBuilder(scrub_sprite, ctx.project.ids)
    pbb.add_script(
        [
            pbb.when_broadcast_received(hw_bcasts["HANDWASH_SCRUB"]),
            pbb.switch_costume_to("hw_prog_0"),
            pbb.go_to_xy(0, -142),
            pbb.go_to_front_back("front"),
            pbb.show(),
        ],
        x=60,
        y=280,
    )
    pbb.add_script([pbb.when_broadcast_received(hw_bcasts["HANDWASH_COMPLETE"]), pbb.hide()], x=60, y=460)
    pbb.add_script(
        [
            pbb.when_broadcast_received(hw_bcasts["UPDATE_HANDWASH_PROGRESS"]),
            *[
                pbb.if_then(pbb.equals(scrub_prog_var, i), [pbb.switch_costume_to(f"hw_prog_{i}")])
                for i in range(6)
            ],
        ],
        x=60,
        y=580,
    )

    zone_checks = [
        bub_bb.if_then(
            bub_bb.op_and(bub_bb.touching_object(z_name), bub_bb.lt(var_reporter(hw_vars[z_var]), 3)),
            [
                bub_bb.change_variable(hw_vars[z_var], 1),
                bub_bb.change_variable(hw_vars["scrubActiveTime"], 1),
                build_play_sfx_if_unmuted(ctx, bub_bb, "snd_scrub"),
                bub_bb.broadcast(hw_bcasts["UPDATE_HANDWASH_PROGRESS"]),
            ],
        )
        for z_name, z_var, _, _ in HW_ZONES
    ]

    bub_bb.add_script(
        [
            bub_bb.when_flag_clicked(),
            bub_bb.forever(
                [
                    bub_bb.if_then(
                        bub_bb.op_and(bub_bb.equals(stage_var, "scrub"), bub_bb.mouse_down()),
                        [
                            bub_bb.go_to_xy(bub_bb.mouse_x(), bub_bb.mouse_y()),
                            bub_bb.if_then(
                                bub_bb.op_not(
                                    bub_bb.op_and(
                                        bub_bb.equals(bub_bb.mouse_x(), var_reporter(prev_sx)),
                                        bub_bb.equals(bub_bb.mouse_y(), var_reporter(prev_sy)),
                                    )
                                ),
                                [
                                    bub_bb.set_variable(prev_sx, bub_bb.mouse_x()),
                                    bub_bb.set_variable(prev_sy, bub_bb.mouse_y()),
                                    *zone_checks,
                                ],
                            ),
                        ],
                    ),
                    bub_bb.wait(0.05),
                ]
            ),
        ],
        x=420,
        y=60,
    )

    # GameController: compute scrubProgress & advance scrub -> rinse
    cbb = BlockBuilder(ctx.sprites["GameController"], ctx.project.ids)
    cbb.add_script(
        [
            cbb.when_broadcast_received(hw_bcasts["UPDATE_HANDWASH_PROGRESS"]),
            cbb.set_variable(hw_vars["scrubProgress"], 0),
            *[
                cbb.if_then(
                    cbb.op_not(cbb.lt(var_reporter(hw_vars[z_var]), 3)),
                    [cbb.change_variable(hw_vars["scrubProgress"], 1)],
                )
                for _, z_var, _, _ in HW_ZONES
            ],
            cbb.if_then(
                cbb.op_and(cbb.equals(scrub_prog_var, 5), cbb.equals(stage_var, "scrub")),
                [
                    cbb.change_variable(ctx.vars["handwashScore"], 10),
                    cbb.change_variable(ctx.vars["gameScore"], 10),
                    cbb.set_variable(hw_vars["handwashStage"], "rinse"),
                    cbb.broadcast(hw_bcasts["HANDWASH_RINSE"]),
                ],
            ),
        ],
        x=1220,
        y=1680,
    )

    # CleanTowel (Stage 5 — Dry hands)
    tw_bb = BlockBuilder(ctx.sprites["CleanTowel"], ctx.project.ids)
    tw_bb.add_script(
        [
            tw_bb.when_broadcast_received(hw_bcasts["START_HANDWASH"]),
            tw_bb.switch_costume_to("towel_idle"),
            tw_bb.go_to_xy(155, -20),
            tw_bb.go_to_front_back("front"),
            tw_bb.show(),
        ],
        x=60,
        y=280,
    )
    tw_bb.add_script(
        [
            tw_bb.when_sprite_clicked(),
            tw_bb.if_else(
                tw_bb.equals(stage_var, "dry"),
                [
                    tw_bb.set_variable(hw_vars["handsDried"], 1),
                    tw_bb.set_variable(hw_vars["handwashCompleted"], 1),
                    tw_bb.set_variable(hw_vars["handwashStage"], "done"),
                    tw_bb.switch_costume_to("towel_drying"),
                    tw_bb.glide_secs_to_xy(0.45, 0, -24),
                    tw_bb.if_then(
                        tw_bb.equals(hw_rew_var, 0),
                        [
                            tw_bb.set_variable(hw_vars["handwashRewardGiven"], 1),
                            tw_bb.change_variable(ctx.vars["handwashScore"], 10),
                            tw_bb.change_variable(ctx.vars["gameScore"], 10),
                        ],
                    ),
                    build_play_sfx_if_unmuted(ctx, tw_bb, "snd_positive"),
                    tw_bb.broadcast(hw_bcasts["HANDWASH_COMPLETE"]),
                ],
                [
                    tw_bb.if_else(
                        tw_bb.equals(stage_var, "rinse"),
                        [tw_bb.say_for_secs("First, rinse the soap away!", 1.5)],
                        [tw_bb.say_for_secs("Let's wash and rinse before drying!", 1.5)],
                    )
                ],
            ),
        ],
        x=60,
        y=460,
    )
    tw_bb.add_script([tw_bb.when_broadcast_received(hw_bcasts["HANDWASH_COMPLETE"]), tw_bb.hide()], x=60, y=940)

    # HandwashCompletionCard & ReturnBreakfastButton
    hc_bb = BlockBuilder(ctx.sprites["HandwashCompletionCard"], ctx.project.ids)
    hc_bb.add_script(
        [
            hc_bb.when_broadcast_received(hw_bcasts["HANDWASH_COMPLETE"]),
            hc_bb.go_to_xy(0, 22),
            hc_bb.go_to_front_back("front"),
            hc_bb.show(),
        ],
        x=60,
        y=280,
    )
    rb_bb = BlockBuilder(ctx.sprites["ReturnBreakfastButton"], ctx.project.ids)
    rb_bb.add_script(
        [
            rb_bb.when_broadcast_received(hw_bcasts["HANDWASH_COMPLETE"]),
            rb_bb.go_to_xy(0, -118),
            rb_bb.go_to_front_back("front"),
            rb_bb.show(),
        ],
        x=60,
        y=280,
    )
    rb_bb.add_script(
        [
            rb_bb.when_sprite_clicked(),
            build_play_sfx_if_unmuted(ctx, rb_bb, "snd_transition"),
            rb_bb.broadcast(hw_bcasts["RETURN_TO_BREAKFAST"]),
        ],
        x=60,
        y=460,
    )
