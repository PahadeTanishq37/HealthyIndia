"""Phase 8 School arrival, Classroom story, Teacher, Classmates, and Food Safety Detectives."""

from __future__ import annotations

from src.game.animation import build_play_sfx_if_unmuted
from src.game.constants import (
    FOOD_SAFETY_BROADCASTS,
    SPEAKER_AARAV,
    SPEAKER_STUDENTS,
    SPEAKER_TEACHER,
    SPRITE_AARAV,
    SPRITE_GERM_1,
    SPRITE_GERM_2,
    SPRITE_RESTART_BUTTON,
    SPRITE_TEACHER,
)
from src.game.game_state import GameContext
from src.game.scene_manager import build_scene_transition_sequence
from src.game.story_data import FOOD_CASE_DEFS
from src.scratch.blocks import BlockBuilder, var_reporter
from src.scratch.project import BroadcastRef, VarRef

FOOD_SAFETY_VAR_NAMES: tuple[str, ...] = (
    "selectedFoodCase",
    "foodChallengeActive",
    "foodAnswerLocked",
    "foodCasesCompleted",
    "foodCorrectCount",
    "foodLastCorrect",
    "case1Done",
    "case2Done",
    "case3Done",
    "case4Done",
    "case5Done",
    "case6Done",
)

CASE_POSITIONS: tuple[tuple[int, int, int], ...] = (
    (1, -145, 42),
    (2, 0, 42),
    (3, 145, 42),
    (4, -145, -66),
    (5, 0, -66),
    (6, 145, -66),
)


def init_food_safety_state(ctx: GameContext) -> tuple[dict[str, VarRef], dict[str, BroadcastRef]]:
    """Register Food Safety Detectives variables, lists, and broadcasts."""
    stage = ctx.project.stage
    fs_vars = {name: stage.add_variable(name, initial_value=0) for name in FOOD_SAFETY_VAR_NAMES}
    stage.add_list("foodCaseStatus", [0, 0, 0, 0, 0, 0])
    stage.add_list("foodCaseAnswers", [c.correct_answer for c in FOOD_CASE_DEFS])
    fs_bcasts = {name: stage.add_broadcast(name) for name in FOOD_SAFETY_BROADCASTS}
    return fs_vars, fs_bcasts


def build_school_stage_and_controller_scripts(
    ctx: GameContext,
    hw_bcasts: dict[str, BroadcastRef],
    fs_vars: dict[str, VarRef],
    fs_bcasts: dict[str, BroadcastRef],
    *,
    vo_vars: dict[str, VarRef] | None = None,
    use_explicit_classroom_guard: bool = False,
) -> None:
    """Extend Stage backdrop switcher and GameController for School, Classroom & FoodChallenge."""
    scene_var = var_reporter(ctx.vars["currentScene"])
    lock_var = var_reporter(ctx.vars["transitionLock"])

    stage_bb = BlockBuilder(ctx.project.stage, ctx.project.ids)
    stage_bb.add_script(
        [
            stage_bb.when_broadcast_received(ctx.broadcasts["SCENE_ENTER"]),
            stage_bb.if_then(stage_bb.equals(scene_var, "BG_School"), [stage_bb.switch_backdrop_to("BG_School")]),
            stage_bb.if_then(
                stage_bb.op_or(
                    stage_bb.equals(scene_var, "BG_Classroom"),
                    stage_bb.equals(scene_var, "BG_Classroom_Return"),
                ),
                [stage_bb.switch_backdrop_to("BG_Classroom")],
            ),
            stage_bb.if_then(stage_bb.equals(scene_var, "BG_FoodChallenge"), [stage_bb.switch_backdrop_to("BG_FoodChallenge")]),
        ],
        x=820,
        y=60,
    )

    cbb = BlockBuilder(ctx.sprites["GameController"], ctx.project.ids)
    cbb.add_script(
        [
            cbb.when_broadcast_received(ctx.broadcasts["SCENE_SCHOOL"]),
            cbb.if_then(
                cbb.equals(lock_var, 0),
                build_scene_transition_sequence(ctx, cbb, "BG_School"),
            ),
        ],
        x=1620,
        y=420,
    )

    food_challenge_transition_blocks = [
        cbb.set_variable(ctx.vars["transitionLock"], 1),
        cbb.broadcast_and_wait(ctx.broadcasts["SCENE_EXIT"]),
        cbb.set_variable(ctx.vars["currentScene"], "BG_FoodChallenge"),
        cbb.broadcast_and_wait(ctx.broadcasts["SCENE_ENTER"]),
        cbb.set_variable(ctx.vars["transitionLock"], 0),
    ]

    if use_explicit_classroom_guard and vo_vars is not None and "CLASSROOM_INTRO_COMPLETE" in ctx.broadcasts:
        cbb.add_script(
            [
                cbb.when_broadcast_received(ctx.broadcasts["DIALOGUE_COMPLETE"]),
                cbb.if_else(
                    cbb.equals(scene_var, "BG_School"),
                    [
                        build_play_sfx_if_unmuted(ctx, cbb, "snd_bell"),
                        *build_scene_transition_sequence(ctx, cbb, "BG_Classroom"),
                    ],
                    [
                        cbb.if_then(
                            cbb.equals(scene_var, "BG_Classroom_Return"),
                            [
                                build_play_sfx_if_unmuted(ctx, cbb, "snd_bell"),
                                cbb.broadcast(fs_bcasts["SCHOOL_DAY_COMPLETE"]),
                            ],
                        )
                    ],
                ),
            ],
            x=1620,
            y=760,
        )
        cr_guard = cbb.op_and(
            cbb.equals(scene_var, "BG_Classroom"),
            cbb.op_and(
                cbb.equals(var_reporter(vo_vars["classroomIntroStarted"]), 1),
                cbb.op_and(
                    cbb.equals(var_reporter(vo_vars["classroomLinesFinished"]), 1),
                    cbb.op_and(
                        cbb.equals(var_reporter(vo_vars["classroomIntroCompleted"]), 1),
                        cbb.op_and(
                            cbb.equals(var_reporter(vo_vars["dialogueCancelled"]), 0),
                            cbb.equals(var_reporter(vo_vars["foodChallengeStarted"]), 0),
                        ),
                    ),
                ),
            ),
        )
        cbb.add_script(
            [
                cbb.when_broadcast_received(ctx.broadcasts["CLASSROOM_INTRO_COMPLETE"]),
                cbb.if_then(
                    cr_guard,
                    [
                        cbb.set_variable(vo_vars["foodChallengeStarted"], 1),
                        *food_challenge_transition_blocks,
                    ],
                ),
            ],
            x=1620,
            y=1080,
        )
    else:
        cbb.add_script(
            [
                cbb.when_broadcast_received(ctx.broadcasts["DIALOGUE_COMPLETE"]),
                cbb.if_else(
                    cbb.equals(scene_var, "BG_School"),
                    [
                        build_play_sfx_if_unmuted(ctx, cbb, "snd_bell"),
                        *build_scene_transition_sequence(ctx, cbb, "BG_Classroom"),
                    ],
                    [
                        cbb.if_else(
                            cbb.equals(scene_var, "BG_Classroom"),
                            food_challenge_transition_blocks,
                            [
                                cbb.if_then(
                                    cbb.equals(scene_var, "BG_Classroom_Return"),
                                    [
                                        build_play_sfx_if_unmuted(ctx, cbb, "snd_bell"),
                                        cbb.broadcast(fs_bcasts["SCHOOL_DAY_COMPLETE"]),
                                    ],
                                )
                            ],
                        )
                    ],
                ),
            ],
            x=1620,
            y=760,
        )

    cbb.add_script(
        [
            cbb.when_broadcast_received(fs_bcasts["RETURN_TO_CLASSROOM"]),
            cbb.if_then(
                cbb.equals(lock_var, 0),
                build_scene_transition_sequence(ctx, cbb, "BG_Classroom_Return"),
            ),
        ],
        x=1620,
        y=1340,
    )

    # Reset Food Safety variables on RESET_GAME
    cbb.add_script(
        [
            cbb.when_broadcast_received(ctx.broadcasts["RESET_GAME"]),
            *[cbb.set_variable(v, 0) for v in fs_vars.values()],
        ],
        x=1620,
        y=1680,
    )


def build_school_and_classroom_scripts(
    ctx: GameContext,
    anim_vars: dict[str, VarRef],
    hw_bcasts: dict[str, BroadcastRef],
    fs_bcasts: dict[str, BroadcastRef],
    *,
    include_show_dialogue: bool = True,
    voiced_mode: bool = False,
    vo_vars: dict[str, VarRef] | None = None,
    enhanced_classroom: bool = False,
    transition_to_home_chapter: bool = False,
) -> None:
    """Attach School arrival, Classroom seating, Teacher, and Classmates choreography."""
    scene_var = var_reporter(ctx.vars["currentScene"])
    idx_var = var_reporter(ctx.vars["dialogueIndex"])

    # --- Teacher sprite + animState ---
    teacher = ctx.sprites[SPRITE_TEACHER]
    t_anim = teacher.add_variable("animState", initial_value="hidden")
    anim_vars[SPRITE_TEACHER] = t_anim
    tbb = BlockBuilder(teacher, ctx.project.ids)
    t_state = var_reporter(t_anim)

    tbb.add_script(
        [
            tbb.when_flag_clicked(),
            tbb.forever(
                [
                    tbb.if_else(
                        tbb.equals(t_state, "talk"),
                        [
                            tbb.switch_costume_to("teacher_talking_1"),
                            tbb.wait(0.14),
                            tbb.switch_costume_to("teacher_talking_2"),
                            tbb.wait(0.14),
                            tbb.switch_costume_to("teacher_talking_3"),
                            tbb.wait(0.14),
                        ],
                        [
                            tbb.if_else(
                                tbb.equals(t_state, "waving"),
                                [tbb.switch_costume_to("teacher_greeting"), tbb.wait(0.2)],
                                [
                                    tbb.if_then(
                                        tbb.equals(t_state, "idle"),
                                        [
                                            tbb.switch_costume_to("teacher_idle"),
                                            tbb.wait(0.45),
                                            tbb.switch_costume_to("teacher_blink"),
                                            tbb.wait(0.12),
                                        ],
                                    )
                                ],
                            )
                        ],
                    ),
                    tbb.wait(0.05),
                ]
            ),
        ],
        x=440,
        y=60,
    )
    tbb.add_script([tbb.when_broadcast_received(ctx.broadcasts["SCENE_EXIT"]), tbb.set_variable(t_anim, "hidden"), tbb.say(""), tbb.hide()], x=60, y=60)
    tbb.add_script(
        [
            tbb.when_broadcast_received(ctx.broadcasts["SCENE_ENTER"]),
            tbb.if_else(
                tbb.op_or(tbb.equals(scene_var, "BG_Classroom"), tbb.equals(scene_var, "BG_Classroom_Return")),
                [
                    tbb.set_size_to(84),
                    tbb.go_to_xy(150, -32),
                    tbb.set_variable(t_anim, "idle"),
                    tbb.switch_costume_to("teacher_greeting"),
                    tbb.show(),
                ],
                [tbb.set_variable(t_anim, "hidden"), tbb.hide()],
            ),
        ],
        x=60,
        y=220,
    )
    if include_show_dialogue:
        tbb.add_script(
            [
                tbb.when_broadcast_received(ctx.broadcasts["SHOW_DIALOGUE"]),
                tbb.if_else(
                    tbb.equals(tbb.item_of_list(ctx.dialogue_speakers, idx_var), SPEAKER_TEACHER),
                    [tbb.set_variable(t_anim, "talk"), tbb.say(tbb.item_of_list(ctx.dialogue_texts, idx_var))],
                    [tbb.say(""), tbb.set_variable(t_anim, "idle")],
                ),
            ],
            x=60,
            y=460,
        )
    tbb.add_script(
        [
            tbb.when_broadcast_received(fs_bcasts["SCHOOL_DAY_COMPLETE"]),
            tbb.set_variable(t_anim, "waving"),
            *([tbb.play_sound("VO_TEACHER_BYE")] if voiced_mode else []),
            tbb.say_for_secs("Have a safe trip home, Aarav!", 1.8),
        ],
        x=60,
        y=680,
    )

    # --- 3 Classmates (with shared blinking + clapping on BG_Classroom_Return) ---
    cm_layout = (
        ("Classmate1", -165, -45, True),
        ("Classmate2", 18, -45, False),
        ("Classmate3", 92, -45, False),
    )
    for cm_name, cx, cy, is_speaker in cm_layout:
        cbb_cm = BlockBuilder(ctx.sprites[cm_name], ctx.project.ids)
        prefix = cm_name.lower()
        cm_anim = ctx.sprites[cm_name].add_variable("animState", initial_value="hidden")
        cm_st = var_reporter(cm_anim)

        cbb_cm.add_script(
            [
                cbb_cm.when_flag_clicked(),
                cbb_cm.forever(
                    [
                        cbb_cm.if_else(
                            cbb_cm.equals(cm_st, "clap"),
                            [
                                cbb_cm.switch_costume_to(f"{prefix}_clap_1"),
                                cbb_cm.wait(0.16),
                                cbb_cm.switch_costume_to(f"{prefix}_clap_2"),
                                cbb_cm.wait(0.16),
                            ],
                            [
                                cbb_cm.if_then(
                                    cbb_cm.equals(cm_st, "idle"),
                                    [
                                        cbb_cm.switch_costume_to(f"{prefix}_idle"),
                                        cbb_cm.wait(0.55),
                                        cbb_cm.switch_costume_to(f"{prefix}_blink"),
                                        cbb_cm.wait(0.12),
                                    ],
                                )
                            ],
                        ),
                        cbb_cm.wait(0.05),
                    ]
                ),
            ],
            x=440,
            y=60,
        )
        cbb_cm.add_script([cbb_cm.when_broadcast_received(ctx.broadcasts["SCENE_EXIT"]), cbb_cm.set_variable(cm_anim, "hidden"), cbb_cm.say(""), cbb_cm.hide()], x=60, y=60)
        cbb_cm.add_script(
            [
                cbb_cm.when_broadcast_received(ctx.broadcasts["SCENE_ENTER"]),
                cbb_cm.if_else(
                    cbb_cm.op_or(cbb_cm.equals(scene_var, "BG_Classroom"), cbb_cm.equals(scene_var, "BG_Classroom_Return")),
                    [
                        cbb_cm.go_to_xy(cx, cy),
                        cbb_cm.set_variable(cm_anim, "clap" if False else "idle"),
                        cbb_cm.if_then(cbb_cm.equals(scene_var, "BG_Classroom_Return"), [cbb_cm.set_variable(cm_anim, "clap")]),
                        cbb_cm.show(),
                    ],
                    [cbb_cm.set_variable(cm_anim, "hidden"), cbb_cm.hide()],
                ),
            ],
            x=60,
            y=220,
        )
        if enhanced_classroom and vo_vars is not None:
            audio_id_var = var_reporter(vo_vars["dialogueAudioId"])
            cbb_cm.add_script(
                [
                    cbb_cm.when_broadcast_received(ctx.broadcasts["SHOW_DIALOGUE"]),
                    cbb_cm.if_then(
                        cbb_cm.equals(scene_var, "BG_Classroom"),
                        [
                            cbb_cm.if_else(
                                cbb_cm.equals(audio_id_var, "VO_STUDENTS_CLASSROOM_V3_010"),
                                [cbb_cm.set_variable(cm_anim, "clap")],
                                [cbb_cm.set_variable(cm_anim, "idle")],
                            )
                        ],
                    ),
                ],
                x=60,
                y=580,
            )
        if is_speaker and include_show_dialogue:
            cbb_cm.add_script(
                [
                    cbb_cm.when_broadcast_received(ctx.broadcasts["SHOW_DIALOGUE"]),
                    cbb_cm.if_else(
                        cbb_cm.equals(cbb_cm.item_of_list(ctx.dialogue_speakers, idx_var), SPEAKER_STUDENTS),
                        [cbb_cm.say(cbb_cm.item_of_list(ctx.dialogue_texts, idx_var))],
                        [cbb_cm.say("")],
                    ),
                ],
                x=60,
                y=460,
            )

    # --- Classroom Furniture Layering (Chair -> Aarav -> DeskForeground -> Backpack) ---
    if enhanced_classroom and "ClassroomBlackboard" in ctx.sprites:
        bb_bcast = ctx.project.stage.add_broadcast("UPDATE_BLACKBOARD_DETECTIVES")
        ctx.broadcasts["UPDATE_BLACKBOARD_DETECTIVES"] = bb_bcast
        bk_bb = BlockBuilder(ctx.sprites["ClassroomBlackboard"], ctx.project.ids)
        bk_bb.add_script([bk_bb.when_broadcast_received(ctx.broadcasts["SCENE_EXIT"]), bk_bb.hide()], x=60, y=60)
        bk_bb.add_script(
            [
                bk_bb.when_broadcast_received(ctx.broadcasts["SCENE_ENTER"]),
                bk_bb.if_else(
                    bk_bb.equals(scene_var, "BG_Classroom"),
                    [
                        bk_bb.go_to_xy(18, 92),
                        bk_bb.switch_costume_to("board_food_safety"),
                        bk_bb.go_to_front_back("back"),
                        bk_bb.show(),
                    ],
                    [
                        bk_bb.if_else(
                            bk_bb.equals(scene_var, "BG_Classroom_Return"),
                            [
                                bk_bb.go_to_xy(18, 92),
                                bk_bb.switch_costume_to("board_detectives"),
                                bk_bb.go_to_front_back("back"),
                                bk_bb.show(),
                            ],
                            [bk_bb.hide()],
                        )
                    ],
                ),
            ],
            x=60,
            y=180,
        )
        bk_bb.add_script(
            [bk_bb.when_broadcast_received(bb_bcast), bk_bb.switch_costume_to("board_detectives")],
            x=60,
            y=400,
        )

    chair_bb = BlockBuilder(ctx.sprites["ClassroomChair"], ctx.project.ids)
    chair_bb.add_script([chair_bb.when_broadcast_received(ctx.broadcasts["SCENE_EXIT"]), chair_bb.hide()], x=60, y=60)
    chair_bb.add_script(
        [
            chair_bb.when_broadcast_received(ctx.broadcasts["SCENE_ENTER"]),
            chair_bb.if_else(
                chair_bb.op_or(chair_bb.equals(scene_var, "BG_Classroom"), chair_bb.equals(scene_var, "BG_Classroom_Return")),
                [chair_bb.go_to_xy(-108, -74), chair_bb.go_to_front_back("front"), chair_bb.show()],
                [chair_bb.hide()],
            ),
        ],
        x=60,
        y=180,
    )

    desk_bb = BlockBuilder(ctx.sprites["ClassroomDeskForeground"], ctx.project.ids)
    desk_bb.add_script([desk_bb.when_broadcast_received(ctx.broadcasts["SCENE_EXIT"]), desk_bb.hide()], x=60, y=60)
    desk_bb.add_script(
        [
            desk_bb.when_broadcast_received(ctx.broadcasts["SCENE_ENTER"]),
            desk_bb.if_else(
                desk_bb.op_or(desk_bb.equals(scene_var, "BG_Classroom"), desk_bb.equals(scene_var, "BG_Classroom_Return")),
                [desk_bb.go_to_xy(-42, -78), desk_bb.go_to_front_back("front"), desk_bb.show()],
                [desk_bb.hide()],
            ),
        ],
        x=60,
        y=180,
    )

    bp_bb = BlockBuilder(ctx.sprites["AaravBackpack"], ctx.project.ids)
    for b_obj, y_off in ((ctx.broadcasts["SCENE_EXIT"], 60), (fs_bcasts["SCHOOL_DAY_COMPLETE"], 160)):
        bp_bb.add_script([bp_bb.when_broadcast_received(b_obj), bp_bb.hide()], x=60, y=y_off)
    bp_bb.add_script(
        [
            bp_bb.when_broadcast_received(ctx.broadcasts["SCENE_ENTER"]),
            bp_bb.if_else(
                bp_bb.op_or(bp_bb.equals(scene_var, "BG_Classroom"), bp_bb.equals(scene_var, "BG_Classroom_Return")),
                [bp_bb.go_to_xy(-148, -96), bp_bb.go_to_front_back("front"), bp_bb.show()],
                [bp_bb.hide()],
            ),
        ],
        x=60,
        y=280,
    )

    # --- Aarav School, Classroom, FoodChallenge & Departure Scripts ---
    abb = BlockBuilder(ctx.sprites[SPRITE_AARAV], ctx.project.ids)
    a_anim = anim_vars[SPRITE_AARAV]
    abb.add_script(
        [
            abb.when_broadcast_received(ctx.broadcasts["SCENE_ENTER"]),
            abb.if_then(
                abb.equals(scene_var, "BG_School"),
                [
                    abb.set_size_to(82),
                    abb.go_to_xy(-175, -82),
                    abb.set_variable(a_anim, "waking"),
                    abb.show(),
                    abb.repeat(
                        4,
                        [
                            abb.switch_costume_to("aarav_school_uniform_walk_1"),
                            abb.change_x_by(14),
                            abb.change_y_by(4),
                            abb.wait(0.09),
                            abb.switch_costume_to("aarav_school_uniform_walk_2"),
                            abb.change_x_by(14),
                            abb.change_y_by(4),
                            abb.wait(0.09),
                        ],
                    ),
                    abb.switch_costume_to("aarav_school_uniform_happy"),
                ],
            ),
            abb.if_then(
                abb.equals(scene_var, "BG_Classroom"),
                [
                    abb.set_size_to(84),
                    abb.go_to_xy(-175, -64),
                    abb.set_variable(a_anim, "waking"),
                    abb.show(),
                    abb.repeat(2, [abb.switch_costume_to("aarav_school_uniform_walk_1"), abb.change_x_by(16), abb.wait(0.09), abb.switch_costume_to("aarav_school_uniform_walk_2"), abb.change_x_by(16), abb.wait(0.09)]),
                    abb.switch_costume_to("aarav_school_sitting_down"),
                    abb.glide_secs_to_xy(0.25, -108, -36),
                    abb.switch_costume_to("aarav_school_seated"),
                ],
            ),
            abb.if_then(
                abb.equals(scene_var, "BG_Classroom_Return"),
                [
                    abb.set_size_to(84),
                    abb.go_to_xy(-108, -36),
                    abb.set_variable(a_anim, "waking"),
                    abb.switch_costume_to("aarav_school_excited"),
                    abb.show(),
                ],
            ),
            abb.if_then(
                abb.equals(scene_var, "BG_FoodChallenge"),
                [
                    abb.set_size_to(78),
                    abb.go_to_xy(-178, -58),
                    abb.set_variable(a_anim, "waking"),
                    abb.switch_costume_to("aarav_detective_idle"),
                    abb.show(),
                ],
            ),
        ],
        x=840,
        y=60,
    )

    if include_show_dialogue:
        # Aarav seated expressions during classroom dialogue
        abb.add_script(
            [
                abb.when_broadcast_received(ctx.broadcasts["SHOW_DIALOGUE"]),
                abb.if_then(
                    abb.op_and(
                        abb.op_or(abb.equals(scene_var, "BG_Classroom"), abb.equals(scene_var, "BG_Classroom_Return")),
                        abb.equals(abb.item_of_list(ctx.dialogue_speakers, idx_var), SPEAKER_AARAV),
                    ),
                    [
                        abb.set_variable(a_anim, "waking"),
                        abb.switch_costume_to("aarav_school_raising_hand"),
                    ],
                ),
            ],
            x=840,
            y=620,
        )

    # School departure sequence
    abb.add_script(
        [
            abb.when_broadcast_received(fs_bcasts["SCHOOL_DAY_COMPLETE"]),
            abb.set_variable(a_anim, "waking"),
            abb.switch_costume_to("aarav_school_standing_up"),
            abb.glide_secs_to_xy(0.25, -146, -64),
            abb.switch_costume_to("aarav_school_uniform_happy"),
            *([abb.play_sound("VO_AARAV_HOME_BYE")] if voiced_mode else []),
            abb.say_for_secs("Bye, Ma'am! See you tomorrow!", 1.3),
            abb.repeat(
                5,
                [
                    abb.switch_costume_to("aarav_school_uniform_walk_1"),
                    abb.change_x_by(-16),
                    abb.wait(0.09),
                    abb.switch_costume_to("aarav_school_uniform_walk_2"),
                    abb.change_x_by(-16),
                    abb.wait(0.09),
                ],
            ),
            abb.hide(),
            *([abb.broadcast(ctx.broadcasts["SCENE_HOME"])] if transition_to_home_chapter else []),
        ],
        x=840,
        y=840,
    )

    if not transition_to_home_chapter:
        # End-of-chapter HomeDepartureCard + RestartButton
        hc_bb = BlockBuilder(ctx.sprites["HomeDepartureCard"], ctx.project.ids)
        hc_bb.add_script([hc_bb.when_broadcast_received(ctx.broadcasts["SCENE_EXIT"]), hc_bb.hide()], x=60, y=60)
        hc_bb.add_script(
            [
                hc_bb.when_broadcast_received(fs_bcasts["SCHOOL_DAY_COMPLETE"]),
                hc_bb.wait(3.0),
                hc_bb.go_to_xy(0, 22),
                hc_bb.go_to_front_back("front"),
                hc_bb.show(),
            ],
            x=60,
            y=180,
        )
        rst_bb = BlockBuilder(ctx.sprites[SPRITE_RESTART_BUTTON], ctx.project.ids)
        rst_bb.add_script(
            [
                rst_bb.when_broadcast_received(fs_bcasts["SCHOOL_DAY_COMPLETE"]),
                rst_bb.wait(3.1),
                rst_bb.go_to_xy(0, -118),
                rst_bb.go_to_front_back("front"),
                rst_bb.show(),
            ],
            x=60,
            y=880,
        )


def build_food_safety_mission_scripts(
    ctx: GameContext,
    anim_vars: dict[str, VarRef],
    fs_vars: dict[str, VarRef],
    fs_bcasts: dict[str, BroadcastRef],
    *,
    voiced_mode: bool = False,
) -> None:
    """Build Food Safety Detectives intro, 6-case grid, Safer/Risky evaluation, and completion."""
    scene_var = var_reporter(ctx.vars["currentScene"])
    active_var = var_reporter(fs_vars["foodChallengeActive"])
    sel_var = var_reporter(fs_vars["selectedFoodCase"])
    locked_var = var_reporter(fs_vars["foodAnswerLocked"])
    comp_var = var_reporter(fs_vars["foodCasesCompleted"])
    last_ok_var = var_reporter(fs_vars["foodLastCorrect"])
    score_var = var_reporter(ctx.vars["foodSafetyScore"])

    fs_sprites = (
        "DetectiveIntroCard",
        "StartInvestigationButton",
        "InvestigationPanel",
        "SaferPracticeButton",
        "RiskyPracticeButton",
        "InvestigationFeedback",
        "InvestigationContinueButton",
        "InvestigationProgress",
        "FoodScoreDisplay",
        "DetectiveAchievementCard",
        "ReturnClassroomButton",
        *(f"FoodCase{n}" for n in range(1, 7)),
    )
    for s_name in fs_sprites:
        bb = BlockBuilder(ctx.sprites[s_name], ctx.project.ids)
        bb.add_script([bb.when_broadcast_received(ctx.broadcasts["SCENE_EXIT"]), bb.hide()], x=60, y=60)
        bb.add_script([bb.when_broadcast_received(fs_bcasts["RETURN_TO_CLASSROOM"]), bb.hide()], x=60, y=160)

    # DetectiveIntroCard & StartInvestigationButton
    dic_bb = BlockBuilder(ctx.sprites["DetectiveIntroCard"], ctx.project.ids)
    dic_bb.add_script(
        [
            dic_bb.when_broadcast_received(ctx.broadcasts["SCENE_ENTER"]),
            dic_bb.if_then(dic_bb.equals(scene_var, "BG_FoodChallenge"), [dic_bb.go_to_xy(15, 22), dic_bb.go_to_front_back("front"), dic_bb.show()]),
        ],
        x=60,
        y=280,
    )
    dic_bb.add_script([dic_bb.when_broadcast_received(fs_bcasts["START_FOOD_CHALLENGE"]), dic_bb.hide()], x=60, y=460)

    sib_bb = BlockBuilder(ctx.sprites["StartInvestigationButton"], ctx.project.ids)
    sib_bb.add_script(
        [
            sib_bb.when_broadcast_received(ctx.broadcasts["SCENE_ENTER"]),
            sib_bb.if_then(sib_bb.equals(scene_var, "BG_FoodChallenge"), [sib_bb.go_to_xy(15, -116), sib_bb.go_to_front_back("front"), sib_bb.show()]),
        ],
        x=60,
        y=280,
    )
    sib_bb.add_script(
        [
            sib_bb.when_sprite_clicked(),
            build_play_sfx_if_unmuted(ctx, sib_bb, "snd_click"),
            sib_bb.set_variable(fs_vars["foodChallengeActive"], 1),
            sib_bb.hide(),
            sib_bb.broadcast(fs_bcasts["START_FOOD_CHALLENGE"]),
        ],
        x=60,
        y=460,
    )

    # InvestigationProgress & FoodScoreDisplay
    ip_bb = BlockBuilder(ctx.sprites["InvestigationProgress"], ctx.project.ids)
    ip_bb.add_script(
        [
            ip_bb.when_broadcast_received(fs_bcasts["START_FOOD_CHALLENGE"]),
            ip_bb.switch_costume_to("inv_prog_0"),
            ip_bb.go_to_xy(-105, 146),
            ip_bb.go_to_front_back("front"),
            ip_bb.show(),
        ],
        x=60,
        y=280,
    )
    ip_bb.add_script(
        [
            ip_bb.when_broadcast_received(fs_bcasts["SHOW_FOOD_FEEDBACK"]),
            *[ip_bb.if_then(ip_bb.equals(comp_var, i), [ip_bb.switch_costume_to(f"inv_prog_{i}")]) for i in range(7)],
        ],
        x=60,
        y=460,
    )
    ip_bb.add_script([ip_bb.when_broadcast_received(fs_bcasts["FOOD_CHALLENGE_COMPLETE"]), ip_bb.hide()], x=60, y=680)

    fsd_bb = BlockBuilder(ctx.sprites["FoodScoreDisplay"], ctx.project.ids)
    fsd_bb.add_script(
        [
            fsd_bb.when_broadcast_received(fs_bcasts["START_FOOD_CHALLENGE"]),
            fsd_bb.switch_costume_to("fscore_0"),
            fsd_bb.go_to_xy(115, 146),
            fsd_bb.go_to_front_back("front"),
            fsd_bb.show(),
        ],
        x=60,
        y=280,
    )
    fsd_bb.add_script(
        [
            fsd_bb.when_broadcast_received(fs_bcasts["SHOW_FOOD_FEEDBACK"]),
            *[fsd_bb.if_then(fsd_bb.equals(score_var, s), [fsd_bb.switch_costume_to(f"fscore_{s}")]) for s in range(0, 61, 10)],
        ],
        x=60,
        y=460,
    )
    fsd_bb.add_script([fsd_bb.when_broadcast_received(fs_bcasts["FOOD_CHALLENGE_COMPLETE"]), fsd_bb.hide()], x=60, y=680)

    # 6 FoodCase Station Sprites
    for case_num, cx, cy in CASE_POSITIONS:
        fc_bb = BlockBuilder(ctx.sprites[f"FoodCase{case_num}"], ctx.project.ids)
        done_var = var_reporter(fs_vars[f"case{case_num}Done"])
        for b_obj, y_off in ((fs_bcasts["SELECT_FOOD_CASE"], 240), (fs_bcasts["FOOD_CHALLENGE_COMPLETE"], 340)):
            fc_bb.add_script([fc_bb.when_broadcast_received(b_obj), fc_bb.hide()], x=60, y=y_off)
        fc_bb.add_script(
            [
                fc_bb.when_broadcast_received(fs_bcasts["START_FOOD_CHALLENGE"]),
                fc_bb.if_else(
                    fc_bb.equals(done_var, 1),
                    [fc_bb.switch_costume_to(f"case_{case_num}_done")],
                    [fc_bb.switch_costume_to(f"case_{case_num}_normal")],
                ),
                fc_bb.go_to_xy(cx, cy),
                fc_bb.go_to_front_back("front"),
                fc_bb.show(),
            ],
            x=60,
            y=460,
        )
        fc_bb.add_script(
            [
                fc_bb.when_sprite_clicked(),
                fc_bb.if_then(
                    fc_bb.op_and(fc_bb.equals(active_var, 1), fc_bb.equals(done_var, 0)),
                    [
                        fc_bb.set_variable(fs_vars["selectedFoodCase"], case_num),
                        fc_bb.set_variable(fs_vars["foodAnswerLocked"], 0),
                        build_play_sfx_if_unmuted(ctx, fc_bb, "snd_select"),
                        fc_bb.broadcast(fs_bcasts["SELECT_FOOD_CASE"]),
                    ],
                ),
            ],
            x=60,
            y=700,
        )

    # InvestigationPanel
    pan_bb = BlockBuilder(ctx.sprites["InvestigationPanel"], ctx.project.ids)
    pan_bb.add_script(
        [
            pan_bb.when_broadcast_received(fs_bcasts["SELECT_FOOD_CASE"]),
            *[pan_bb.if_then(pan_bb.equals(sel_var, n), [pan_bb.switch_costume_to(f"inv_case_{n}")]) for n in range(1, 7)],
            pan_bb.go_to_xy(0, 14),
            pan_bb.go_to_front_back("front"),
            pan_bb.show(),
        ],
        x=60,
        y=280,
    )
    for b_obj, y_off in ((fs_bcasts["SHOW_FOOD_FEEDBACK"], 540), (fs_bcasts["START_FOOD_CHALLENGE"], 640)):
        pan_bb.add_script([pan_bb.when_broadcast_received(b_obj), pan_bb.hide()], x=60, y=y_off)

    # SaferPracticeButton & RiskyPracticeButton
    for btn_name, choice_val, bx in (("SaferPracticeButton", "Safer", -95), ("RiskyPracticeButton", "Risky", 95)):
        btn_bb = BlockBuilder(ctx.sprites[btn_name], ctx.project.ids)
        btn_bb.add_script(
            [
                btn_bb.when_broadcast_received(fs_bcasts["SELECT_FOOD_CASE"]),
                btn_bb.go_to_xy(bx, -134),
                btn_bb.go_to_front_back("front"),
                btn_bb.show(),
            ],
            x=60,
            y=280,
        )
        btn_bb.add_script([btn_bb.when_broadcast_received(fs_bcasts["SHOW_FOOD_FEEDBACK"]), btn_bb.hide()], x=60, y=440)
        btn_bb.add_script(
            [
                btn_bb.when_sprite_clicked(),
                btn_bb.if_then(
                    btn_bb.equals(locked_var, 0),
                    [
                        btn_bb.set_variable(fs_vars["foodAnswerLocked"], 1),
                        btn_bb.set_variable(ctx.vars["selectedChoice"], choice_val),
                        btn_bb.broadcast(ctx.broadcasts["CHECK_ANSWER"]),
                    ],
                ),
            ],
            x=60,
            y=560,
        )

    # GameController: Evaluate CHECK_ANSWER
    cbb = BlockBuilder(ctx.sprites["GameController"], ctx.project.ids)
    choice_var = var_reporter(ctx.vars["selectedChoice"])
    ans_list = ctx.project.stage.lists[[k for k, v in ctx.project.stage.lists.items() if v[0] == "foodCaseAnswers"][0]]
    from src.scratch.project import ListRef
    ans_ref = ListRef(
        id=[k for k, v in ctx.project.stage.lists.items() if v[0] == "foodCaseAnswers"][0],
        name="foodCaseAnswers",
        target_name="Stage",
    )

    cbb.add_script(
        [
            cbb.when_broadcast_received(ctx.broadcasts["CHECK_ANSWER"]),
            cbb.if_else(
                cbb.equals(choice_var, cbb.item_of_list(ans_ref, sel_var)),
                [
                    cbb.set_variable(fs_vars["foodLastCorrect"], 1),
                    cbb.change_variable(fs_vars["foodCorrectCount"], 1),
                    cbb.change_variable(ctx.vars["foodSafetyScore"], 10),
                    cbb.change_variable(ctx.vars["gameScore"], 10),
                    build_play_sfx_if_unmuted(ctx, cbb, "snd_positive"),
                ],
                [
                    cbb.set_variable(fs_vars["foodLastCorrect"], 0),
                    build_play_sfx_if_unmuted(ctx, cbb, "snd_wrong"),
                ],
            ),
            *[
                cbb.if_then(
                    cbb.op_and(cbb.equals(sel_var, n), cbb.equals(var_reporter(fs_vars[f"case{n}Done"]), 0)),
                    [
                        cbb.set_variable(fs_vars[f"case{n}Done"], 1),
                        cbb.change_variable(fs_vars["foodCasesCompleted"], 1),
                    ],
                )
                for n in range(1, 7)
            ],
            cbb.broadcast(fs_bcasts["SHOW_FOOD_FEEDBACK"]),
        ],
        x=2020,
        y=60,
    )

    # InvestigationFeedback & InvestigationContinueButton
    fb_bb = BlockBuilder(ctx.sprites["InvestigationFeedback"], ctx.project.ids)
    fb_bb.add_script(
        [
            fb_bb.when_broadcast_received(fs_bcasts["SHOW_FOOD_FEEDBACK"]),
            *[
                fb_bb.if_then(
                    fb_bb.equals(sel_var, n),
                    [
                        fb_bb.if_else(
                            fb_bb.equals(last_ok_var, 1),
                            [fb_bb.switch_costume_to(f"fb_correct_{n}")],
                            [fb_bb.switch_costume_to(f"fb_incorrect_{n}")],
                        )
                    ],
                )
                for n in range(1, 7)
            ],
            fb_bb.go_to_xy(0, 20),
            fb_bb.go_to_front_back("front"),
            fb_bb.show(),
        ],
        x=60,
        y=280,
    )
    fb_bb.add_script([fb_bb.when_broadcast_received(fs_bcasts["START_FOOD_CHALLENGE"]), fb_bb.hide()], x=60, y=680)

    ic_bb = BlockBuilder(ctx.sprites["InvestigationContinueButton"], ctx.project.ids)
    ic_bb.add_script(
        [
            ic_bb.when_broadcast_received(fs_bcasts["SHOW_FOOD_FEEDBACK"]),
            ic_bb.go_to_xy(0, -108),
            ic_bb.go_to_front_back("front"),
            ic_bb.show(),
        ],
        x=60,
        y=280,
    )
    ic_bb.add_script(
        [
            ic_bb.when_sprite_clicked(),
            build_play_sfx_if_unmuted(ctx, ic_bb, "snd_click"),
            ic_bb.hide(),
            ic_bb.if_else(
                ic_bb.equals(comp_var, 6),
                [
                    ic_bb.set_variable(fs_vars["foodChallengeActive"], 0),
                    ic_bb.broadcast(fs_bcasts["FOOD_CHALLENGE_COMPLETE"]),
                ],
                [ic_bb.broadcast(fs_bcasts["START_FOOD_CHALLENGE"])],
            ),
        ],
        x=60,
        y=440,
    )

    # Brief Germ reaction ONLY AFTER answering
    g1_bb = BlockBuilder(ctx.sprites[SPRITE_GERM_1], ctx.project.ids)
    g1_anim = anim_vars[SPRITE_GERM_1]
    g1_bb.add_script(
        [
            g1_bb.when_broadcast_received(fs_bcasts["SHOW_FOOD_FEEDBACK"]),
            g1_bb.set_effect_to("GHOST", 0),
            g1_bb.set_size_to(58),
            g1_bb.go_to_xy(-165, -96),
            g1_bb.go_to_front_back("front"),
            g1_bb.set_variable(g1_anim, "idle"),
            g1_bb.show(),
            *([g1_bb.play_sound("VO_GERM1_FOOD_FEEDBACK")] if voiced_mode else []),
            g1_bb.say("Uh-oh! Our hiding place was discovered!"),
        ],
        x=440,
        y=620,
    )
    for b_obj, y_off in ((fs_bcasts["START_FOOD_CHALLENGE"], 820), (fs_bcasts["FOOD_CHALLENGE_COMPLETE"], 920)):
        g1_bb.add_script([g1_bb.when_broadcast_received(b_obj), g1_bb.say(""), g1_bb.set_variable(g1_anim, "hidden"), g1_bb.hide()], x=440, y=y_off)

    # DetectiveAchievementCard & ReturnClassroomButton
    da_bb = BlockBuilder(ctx.sprites["DetectiveAchievementCard"], ctx.project.ids)
    da_bb.add_script(
        [
            da_bb.when_broadcast_received(fs_bcasts["FOOD_CHALLENGE_COMPLETE"]),
            build_play_sfx_if_unmuted(ctx, da_bb, "snd_positive"),
            da_bb.go_to_xy(15, 22),
            da_bb.go_to_front_back("front"),
            da_bb.show(),
        ],
        x=60,
        y=280,
    )

    rc_bb = BlockBuilder(ctx.sprites["ReturnClassroomButton"], ctx.project.ids)
    rc_bb.add_script(
        [
            rc_bb.when_broadcast_received(fs_bcasts["FOOD_CHALLENGE_COMPLETE"]),
            rc_bb.go_to_xy(15, -118),
            rc_bb.go_to_front_back("front"),
            rc_bb.show(),
        ],
        x=60,
        y=280,
    )
    rc_bb.add_script(
        [
            rc_bb.when_sprite_clicked(),
            build_play_sfx_if_unmuted(ctx, rc_bb, "snd_transition"),
            rc_bb.broadcast(fs_bcasts["RETURN_TO_CLASSROOM"]),
        ],
        x=60,
        y=440,
    )

    # Aarav celebrates with dynamic Total Score announcement on FOOD_CHALLENGE_COMPLETE
    abb = BlockBuilder(ctx.sprites[SPRITE_AARAV], ctx.project.ids)
    abb.add_script(
        [
            abb.when_broadcast_received(fs_bcasts["FOOD_CHALLENGE_COMPLETE"]),
            abb.switch_costume_to("aarav_detective_happy"),
            *([abb.play_sound("VO_AARAV_FOOD_DONE")] if voiced_mode else []),
            abb.say(abb.join("Mission complete! Total score: ", var_reporter(ctx.vars["gameScore"]))),
        ],
        x=840,
        y=1140,
    )
