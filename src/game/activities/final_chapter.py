"""Phase 10 Final 5-Question Quiz, Interactive 3-Promise Health Hero Pledge & Closing Ceremony."""

from __future__ import annotations

from typing import Any

from src.game.animation import build_play_sfx_if_unmuted
from src.game.constants import (
    FINAL_CHAPTER_BROADCASTS,
    SPRITE_AARAV,
    SPRITE_LABBY,
    SPRITE_RESTART_BUTTON,
)
from src.game.game_state import GameContext
from src.game.story_data import FINAL_QUIZ_DEFS
from src.scratch.blocks import BlockBuilder, BlockNode, var_reporter
from src.scratch.project import BroadcastRef, VarRef

FINAL_CHAPTER_VARS: tuple[str, ...] = (
    "finalQuizScore",
    "finalQuizIndex",
    "finalQuizCorrectCount",
    "finalQuizAnswerLocked",
    "finalQuizCompleted",
    "finalQuizStarted",
    "finalQuizActive",
    "pledgeStarted",
    "pledgeBusy",
    "pledgeCount",
    "pledgeBrushingDone",
    "pledgeHandwashingDone",
    "pledgeFoodDone",
    "pledgeCompleted",
    "gameCompleted",
)


def init_final_chapter_state(ctx: GameContext) -> tuple[dict[str, VarRef], dict[str, BroadcastRef]]:
    """Register Phase 10 quiz and pledge Stage variables and broadcasts."""
    stage = ctx.project.stage
    fq_vars = {name: stage.add_variable(name, initial_value=0) for name in FINAL_CHAPTER_VARS}
    fq_bcasts = {name: stage.add_broadcast(name) for name in FINAL_CHAPTER_BROADCASTS}
    for name, bcast in fq_bcasts.items():
        ctx.broadcasts[name] = bcast
    return fq_vars, fq_bcasts


def build_final_stage_and_controller_scripts(
    ctx: GameContext,
    fq_vars: dict[str, VarRef],
    fq_bcasts: dict[str, BroadcastRef],
    home_vars: dict[str, VarRef],
    home_bcasts: dict[str, BroadcastRef],
    vo_vars: dict[str, VarRef],
) -> None:
    """Attach Stage backdrop switcher and guarded transitions for BG_FinalQuiz and BG_Pledge."""
    scene_var = var_reporter(ctx.vars["currentScene"])
    cancel_var = var_reporter(vo_vars["dialogueCancelled"])

    stage_bb = BlockBuilder(ctx.project.stage, ctx.project.ids)
    stage_bb.add_script(
        [
            stage_bb.when_broadcast_received(ctx.broadcasts["SCENE_ENTER"]),
            stage_bb.if_then(stage_bb.equals(scene_var, "BG_FinalQuiz"), [stage_bb.switch_backdrop_to("BG_FinalQuiz")]),
            stage_bb.if_then(stage_bb.equals(scene_var, "BG_Pledge"), [stage_bb.switch_backdrop_to("BG_Pledge")]),
        ],
        x=1620,
        y=60,
    )

    cbb = BlockBuilder(ctx.sprites["GameController"], ctx.project.ids)
    cbb.add_script(
        [
            cbb.when_broadcast_received(ctx.broadcasts["RESET_GAME"]),
            *[cbb.set_variable(v, 0) for v in fq_vars.values()],
        ],
        x=2820,
        y=60,
    )

    # Guarded BG_LabbyConclude -> BG_FinalQuiz
    cbb.add_script(
        [
            cbb.when_broadcast_received(home_bcasts["LABBY_CONVERSATION_COMPLETE"]),
            cbb.if_then(
                cbb.op_and(
                    cbb.equals(scene_var, "BG_LabbyConclude"),
                    cbb.op_and(
                        cbb.equals(var_reporter(home_vars["labbyConvStarted"]), 1),
                        cbb.op_and(
                            cbb.equals(var_reporter(home_vars["labbyConvCompleted"]), 1),
                            cbb.op_and(
                                cbb.equals(cancel_var, 0),
                                cbb.equals(var_reporter(fq_vars["finalQuizStarted"]), 0),
                            ),
                        ),
                    ),
                ),
                [
                    cbb.set_variable(ctx.vars["transitionLock"], 1),
                    cbb.set_variable(fq_vars["finalQuizStarted"], 1),
                    cbb.broadcast_and_wait(ctx.broadcasts["SCENE_EXIT"]),
                    cbb.set_variable(ctx.vars["currentScene"], "BG_FinalQuiz"),
                    cbb.broadcast_and_wait(ctx.broadcasts["SCENE_ENTER"]),
                    cbb.set_variable(ctx.vars["transitionLock"], 0),
                ],
            ),
        ],
        x=2820,
        y=460,
    )

    # Guarded BG_FinalQuiz -> BG_Pledge
    cbb.add_script(
        [
            cbb.when_broadcast_received(fq_bcasts["FINAL_QUIZ_COMPLETE"]),
            cbb.if_then(
                cbb.op_and(
                    cbb.equals(scene_var, "BG_FinalQuiz"),
                    cbb.op_and(
                        cbb.equals(var_reporter(fq_vars["finalQuizCompleted"]), 1),
                        cbb.equals(var_reporter(fq_vars["pledgeStarted"]), 0),
                    ),
                ),
                [
                    cbb.set_variable(ctx.vars["transitionLock"], 1),
                    cbb.set_variable(fq_vars["pledgeStarted"], 1),
                    cbb.broadcast_and_wait(ctx.broadcasts["SCENE_EXIT"]),
                    cbb.set_variable(ctx.vars["currentScene"], "BG_Pledge"),
                    cbb.broadcast_and_wait(ctx.broadcasts["SCENE_ENTER"]),
                    cbb.set_variable(ctx.vars["transitionLock"], 0),
                ],
            ),
        ],
        x=2820,
        y=880,
    )


def build_final_quiz_and_pledge_scripts(
    ctx: GameContext,
    anim_vars: dict[str, VarRef],
    fq_vars: dict[str, VarRef],
    fq_bcasts: dict[str, BroadcastRef],
) -> None:
    """Build the 5-question quiz, 3-promise pledge, and closing ceremony scripts."""
    scene_var = var_reporter(ctx.vars["currentScene"])
    q_idx_var = var_reporter(fq_vars["finalQuizIndex"])
    q_lock_var = var_reporter(fq_vars["finalQuizAnswerLocked"])
    q_act_var = var_reporter(fq_vars["finalQuizActive"])
    q_score_var = var_reporter(fq_vars["finalQuizScore"])
    choice_var = var_reporter(ctx.vars["selectedChoice"])

    p_busy_var = var_reporter(fq_vars["pledgeBusy"])
    p_cnt_var = var_reporter(fq_vars["pledgeCount"])
    p_comp_var = var_reporter(fq_vars["pledgeCompleted"])

    all_final_sprites = (
        "QuizTitleCard",
        "StartChallengeButton",
        "QuizQuestionPanel",
        "QuizOptionA",
        "QuizOptionB",
        "QuizOptionC",
        "QuizFeedbackBanner",
        "QuizProgressDisplay",
        "QuizScoreDisplay",
        "QuizCompleteCard",
        "PledgeHeaderBanner",
        "PledgeBrushing",
        "PledgeHandwashing",
        "PledgeFoodSafety",
        "PledgeProgressDisplay",
        "IPromiseButton",
        "PledgeEmblem",
        "CelebrationConfetti",
        "ClosingMessageCard",
    )
    for s_name in all_final_sprites:
        bb = BlockBuilder(ctx.sprites[s_name], ctx.project.ids)
        bb.add_script([bb.when_broadcast_received(ctx.broadcasts["RESET_GAME"]), bb.hide()], x=60, y=60)
        bb.add_script([bb.when_broadcast_received(ctx.broadcasts["SCENE_EXIT"]), bb.hide()], x=60, y=140)

    # --- Aarav in BG_FinalQuiz & BG_Pledge ---
    abb = BlockBuilder(ctx.sprites[SPRITE_AARAV], ctx.project.ids)
    a_anim = anim_vars[SPRITE_AARAV]
    abb.add_script(
        [
            abb.when_broadcast_received(ctx.broadcasts["SCENE_ENTER"]),
            abb.if_then(
                abb.equals(scene_var, "BG_FinalQuiz"),
                [
                    abb.set_size_to(74),
                    abb.go_to_xy(-186, -58),
                    abb.set_variable(a_anim, "waking"),
                    abb.switch_costume_to("aarav_school_happy"),
                    abb.show(),
                ],
            ),
            abb.if_then(
                abb.equals(scene_var, "BG_Pledge"),
                [
                    abb.set_size_to(74),
                    abb.go_to_xy(-186, -74),
                    abb.set_variable(a_anim, "waking"),
                    abb.switch_costume_to("aarav_school_happy"),
                    abb.show(),
                ],
            ),
        ],
        x=440,
        y=2040,
    )

    # --- Labby in BG_FinalQuiz & BG_Pledge ---
    lbb = BlockBuilder(ctx.sprites[SPRITE_LABBY], ctx.project.ids)
    lbb.add_script(
        [
            lbb.when_broadcast_received(ctx.broadcasts["SCENE_ENTER"]),
            lbb.if_then(
                lbb.equals(scene_var, "BG_FinalQuiz"),
                [
                    lbb.set_size_to(82),
                    lbb.go_to_xy(186, -56),
                    lbb.switch_costume_to("labby_welcome"),
                    lbb.go_to_front_back("front"),
                    lbb.show(),
                ],
            ),
            lbb.if_then(
                lbb.equals(scene_var, "BG_Pledge"),
                [
                    lbb.set_size_to(80),
                    lbb.go_to_xy(186, -72),
                    lbb.switch_costume_to("labby_welcome"),
                    lbb.go_to_front_back("front"),
                    lbb.show(),
                ],
            ),
        ],
        x=60,
        y=820,
    )

    # --- Quiz Intro Card & StartChallengeButton ---
    qtc_bb = BlockBuilder(ctx.sprites["QuizTitleCard"], ctx.project.ids)
    qtc_bb.add_script(
        [
            qtc_bb.when_broadcast_received(ctx.broadcasts["SCENE_ENTER"]),
            qtc_bb.if_then(
                qtc_bb.equals(scene_var, "BG_FinalQuiz"),
                [qtc_bb.go_to_xy(0, 48), qtc_bb.go_to_front_back("front"), qtc_bb.show()],
            ),
        ],
        x=60,
        y=240,
    )
    qtc_bb.add_script([qtc_bb.when_broadcast_received(fq_bcasts["START_FINAL_QUIZ"]), qtc_bb.hide()], x=60, y=380)

    scb_bb = BlockBuilder(ctx.sprites["StartChallengeButton"], ctx.project.ids)
    scb_bb.add_script(
        [
            scb_bb.when_broadcast_received(ctx.broadcasts["SCENE_ENTER"]),
            scb_bb.if_then(
                scb_bb.equals(scene_var, "BG_FinalQuiz"),
                [scb_bb.go_to_xy(0, -56), scb_bb.switch_costume_to("start_ch_normal"), scb_bb.go_to_front_back("front"), scb_bb.show()],
            ),
        ],
        x=60,
        y=240,
    )
    scb_bb.add_script(
        [
            scb_bb.when_sprite_clicked(),
            scb_bb.if_then(
                scb_bb.op_and(scb_bb.equals(scene_var, "BG_FinalQuiz"), scb_bb.equals(q_act_var, 0)),
                [
                    build_play_sfx_if_unmuted(ctx, scb_bb, "snd_click"),
                    scb_bb.set_variable(fq_vars["finalQuizActive"], 1),
                    scb_bb.set_variable(fq_vars["finalQuizIndex"], 1),
                    scb_bb.set_variable(fq_vars["finalQuizScore"], 0),
                    scb_bb.set_variable(fq_vars["finalQuizCorrectCount"], 0),
                    scb_bb.set_variable(fq_vars["finalQuizAnswerLocked"], 1),
                    scb_bb.set_variable(fq_vars["finalQuizCompleted"], 0),
                    scb_bb.hide(),
                    scb_bb.broadcast(fq_bcasts["START_FINAL_QUIZ"]),
                    scb_bb.broadcast(fq_bcasts["SHOW_QUIZ_QUESTION"]),
                ],
            ),
        ],
        x=60,
        y=400,
    )

    # --- Quiz Panels, Progress, Score, Options & Feedback ---
    qpp_bb = BlockBuilder(ctx.sprites["QuizQuestionPanel"], ctx.project.ids)
    qpp_bb.add_script(
        [
            qpp_bb.when_broadcast_received(fq_bcasts["SHOW_QUIZ_QUESTION"]),
            *[
                qpp_bb.if_then(qpp_bb.equals(q_idx_var, q.q_id), [qpp_bb.switch_costume_to(f"quiz_q{q.q_id}")])
                for q in FINAL_QUIZ_DEFS
            ],
            qpp_bb.go_to_xy(0, 92),
            qpp_bb.go_to_front_back("front"),
            qpp_bb.show(),
        ],
        x=60,
        y=240,
    )

    qprog_bb = BlockBuilder(ctx.sprites["QuizProgressDisplay"], ctx.project.ids)
    qprog_bb.add_script(
        [
            qprog_bb.when_broadcast_received(fq_bcasts["SHOW_QUIZ_QUESTION"]),
            *[
                qprog_bb.if_then(qprog_bb.equals(q_idx_var, i), [qprog_bb.switch_costume_to(f"qprog_{i}")])
                for i in range(1, 6)
            ],
            qprog_bb.go_to_xy(-78, 156),
            qprog_bb.go_to_front_back("front"),
            qprog_bb.show(),
        ],
        x=60,
        y=240,
    )

    qsc_bb = BlockBuilder(ctx.sprites["QuizScoreDisplay"], ctx.project.ids)
    for b_obj, y_off in ((fq_bcasts["SHOW_QUIZ_QUESTION"], 240), (fq_bcasts["QUIZ_ANSWER_SELECTED"], 420)):
        qsc_bb.add_script(
            [
                qsc_bb.when_broadcast_received(b_obj),
                *[
                    qsc_bb.if_then(qsc_bb.equals(q_score_var, s), [qsc_bb.switch_costume_to(f"qscore_{s}")])
                    for s in range(0, 51, 10)
                ],
                qsc_bb.go_to_xy(78, 156),
                qsc_bb.go_to_front_back("front"),
                qsc_bb.show(),
            ],
            x=60,
            y=y_off,
        )

    for letter, y_pos in (("A", 14), ("B", -32), ("C", -78)):
        obb = BlockBuilder(ctx.sprites[f"QuizOption{letter}"], ctx.project.ids)
        obb.add_script(
            [
                obb.when_broadcast_received(fq_bcasts["SHOW_QUIZ_QUESTION"]),
                *[
                    obb.if_then(obb.equals(q_idx_var, q.q_id), [obb.switch_costume_to(f"opt_{letter}_q{q.q_id}_normal")])
                    for q in FINAL_QUIZ_DEFS
                ],
                obb.go_to_xy(0, y_pos),
                obb.go_to_front_back("front"),
                obb.show(),
            ],
            x=60,
            y=240,
        )
        obb.add_script(
            [
                obb.when_broadcast_received(fq_bcasts["QUIZ_ANSWER_SELECTED"]),
                *[
                    obb.if_then(
                        obb.equals(q_idx_var, q.q_id),
                        [
                            obb.if_else(
                                obb.equals(q.correct_letter, letter),
                                [obb.switch_costume_to(f"opt_{letter}_q{q.q_id}_correct")],
                                [
                                    obb.if_then(
                                        obb.equals(choice_var, letter),
                                        [obb.switch_costume_to(f"opt_{letter}_q{q.q_id}_wrong")],
                                    )
                                ],
                            )
                        ],
                    )
                    for q in FINAL_QUIZ_DEFS
                ],
            ],
            x=60,
            y=440,
        )
        obb.add_script(
            [
                obb.when_sprite_clicked(),
                obb.if_then(
                    obb.op_and(obb.equals(q_act_var, 1), obb.equals(q_lock_var, 0)),
                    [
                        obb.set_variable(fq_vars["finalQuizAnswerLocked"], 1),
                        obb.set_variable(ctx.vars["selectedChoice"], letter),
                        obb.broadcast(fq_bcasts["QUIZ_ANSWER_SELECTED"]),
                    ],
                ),
            ],
            x=60,
            y=640,
        )

    qfb_bb = BlockBuilder(ctx.sprites["QuizFeedbackBanner"], ctx.project.ids)
    qfb_bb.add_script([qfb_bb.when_broadcast_received(fq_bcasts["SHOW_QUIZ_QUESTION"]), qfb_bb.hide()], x=60, y=240)

    # Labby drives each question readout and answer evaluation + feedback + auto-advance
    lbb.add_script(
        [
            lbb.when_broadcast_received(fq_bcasts["SHOW_QUIZ_QUESTION"]),
            lbb.set_variable(fq_vars["finalQuizAnswerLocked"], 1),
            *[
                lbb.if_then(
                    lbb.equals(q_idx_var, q.q_id),
                    [
                        lbb.switch_costume_to("labby_talking_1"),
                        lbb.say(q.question),
                        lbb.play_sound_until_done(f"VO_QUIZ_Q{q.q_id}"),
                        lbb.say(""),
                        lbb.switch_costume_to("labby_idle"),
                    ],
                )
                for q in FINAL_QUIZ_DEFS
            ],
            lbb.set_variable(fq_vars["finalQuizAnswerLocked"], 0),
        ],
        x=440,
        y=240,
    )

    lbb.add_script(
        [
            lbb.when_broadcast_received(fq_bcasts["QUIZ_ANSWER_SELECTED"]),
            *[
                lbb.if_then(
                    lbb.equals(q_idx_var, q.q_id),
                    [
                        lbb.if_else(
                            lbb.equals(choice_var, q.correct_letter),
                            [
                                lbb.change_variable(fq_vars["finalQuizScore"], 10),
                                lbb.change_variable(fq_vars["finalQuizCorrectCount"], 1),
                                lbb.change_variable(ctx.vars["gameScore"], 10),
                                build_play_sfx_if_unmuted(ctx, lbb, "snd_positive"),
                                lbb.switch_costume_to("labby_congratulating"),
                                lbb.say(f"Excellent work! {q.feedback}"),
                                lbb.play_sound_until_done("VO_QUIZ_CORRECT"),
                            ],
                            [
                                build_play_sfx_if_unmuted(ctx, lbb, "snd_wrong"),
                                lbb.switch_costume_to("labby_encouraging"),
                                lbb.say(f"Good try! Here's what to remember. {q.feedback}"),
                                lbb.play_sound_until_done("VO_QUIZ_TRY_AGAIN"),
                            ],
                        ),
                        lbb.switch_costume_to("labby_talking_2"),
                        lbb.play_sound_until_done(f"VO_QUIZ_FB{q.q_id}"),
                        lbb.say(""),
                        lbb.switch_costume_to("labby_idle"),
                    ],
                )
                for q in FINAL_QUIZ_DEFS
            ],
            lbb.wait(0.35),
            lbb.if_then(
                lbb.equals(scene_var, "BG_FinalQuiz"),
                [
                    lbb.if_else(
                        lbb.lt(q_idx_var, 5),
                        [
                            lbb.change_variable(fq_vars["finalQuizIndex"], 1),
                            lbb.broadcast(fq_bcasts["SHOW_QUIZ_QUESTION"]),
                        ],
                        [
                            lbb.set_variable(fq_vars["finalQuizActive"], 0),
                            lbb.set_variable(fq_vars["finalQuizCompleted"], 1),
                            lbb.broadcast(fq_bcasts["QUIZ_FEEDBACK_COMPLETE"]),
                        ],
                    )
                ],
            ),
        ],
        x=440,
        y=620,
    )

    qfb_bb.add_script(
        [
            qfb_bb.when_broadcast_received(fq_bcasts["QUIZ_ANSWER_SELECTED"]),
            *[
                qfb_bb.if_then(
                    qfb_bb.equals(q_idx_var, q.q_id),
                    [
                        qfb_bb.if_else(
                            qfb_bb.equals(choice_var, q.correct_letter),
                            [qfb_bb.switch_costume_to(f"qfb_correct_{q.q_id}")],
                            [qfb_bb.switch_costume_to(f"qfb_try_{q.q_id}")],
                        )
                    ],
                )
                for q in FINAL_QUIZ_DEFS
            ],
            qfb_bb.go_to_xy(0, -134),
            qfb_bb.go_to_front_back("front"),
            qfb_bb.show(),
        ],
        x=60,
        y=380,
    )

    # Hide quiz widgets & show QuizCompleteCard + 3-line pledge transition
    for s_name in ("QuizQuestionPanel", "QuizOptionA", "QuizOptionB", "QuizOptionC", "QuizFeedbackBanner"):
        bb = BlockBuilder(ctx.sprites[s_name], ctx.project.ids)
        bb.add_script([bb.when_broadcast_received(fq_bcasts["QUIZ_FEEDBACK_COMPLETE"]), bb.hide()], x=60, y=820)

    qcc_bb = BlockBuilder(ctx.sprites["QuizCompleteCard"], ctx.project.ids)
    qcc_bb.add_script(
        [
            qcc_bb.when_broadcast_received(fq_bcasts["QUIZ_FEEDBACK_COMPLETE"]),
            *[
                qcc_bb.if_then(qcc_bb.equals(q_score_var, s), [qcc_bb.switch_costume_to(f"qdone_{s}")])
                for s in range(0, 51, 10)
            ],
            qcc_bb.go_to_xy(0, 42),
            qcc_bb.go_to_front_back("front"),
            qcc_bb.show(),
            build_play_sfx_if_unmuted(ctx, qcc_bb, "snd_positive"),
            qcc_bb.wait(2.2),
            qcc_bb.hide(),
            qcc_bb.broadcast(fq_bcasts["PLEDGE_INTRO_COMPLETE"]),
        ],
        x=60,
        y=240,
    )

    lbb.add_script(
        [
            lbb.when_broadcast_received(fq_bcasts["PLEDGE_INTRO_COMPLETE"]),
            lbb.switch_costume_to("labby_congratulating"),
            lbb.say("Well done! You've completed your final challenge."),
            lbb.play_sound_until_done("VO_PLEDGE_INTRO_001"),
            lbb.switch_costume_to("labby_talking_1"),
            lbb.say("Remember, a true Health Hero doesn't just learn healthy habits. A true Health Hero practises them every day."),
            lbb.play_sound_until_done("VO_PLEDGE_INTRO_002"),
            lbb.say(""),
            lbb.switch_costume_to("labby_idle"),
            lbb.broadcast(fq_bcasts["PLEDGE_PROMISE_COMPLETE"]),
        ],
        x=440,
        y=1140,
    )
    abb.add_script(
        [
            abb.when_broadcast_received(fq_bcasts["PLEDGE_PROMISE_COMPLETE"]),
            abb.if_then(
                abb.equals(scene_var, "BG_FinalQuiz"),
                [
                    abb.set_variable(a_anim, "waking"),
                    abb.switch_costume_to("aarav_home_thumbs_up"),
                    abb.say("I promise to follow these healthy habits. Will you join me?"),
                    abb.play_sound_until_done("VO_PLEDGE_INTRO_003"),
                    abb.say(""),
                    abb.wait(0.3),
                    abb.broadcast(fq_bcasts["FINAL_QUIZ_COMPLETE"]),
                ],
            ),
        ],
        x=440,
        y=2280,
    )

    # --- Interactive 3-Promise Health Hero Pledge (BG_Pledge) ---
    for s_name, x_pos, y_pos, init_c in (
        ("PledgeHeaderBanner", 0, 146, "pledge_header"),
        ("PledgeProgressDisplay", -115, 96, "pprog_0"),
        ("PledgeEmblem", 115, 92, "emblem_0"),
        ("PledgeBrushing", -140, -10, "pledge_brush_idle"),
        ("PledgeHandwashing", 0, -10, "pledge_wash_idle"),
        ("PledgeFoodSafety", 140, -10, "pledge_food_idle"),
    ):
        pbb = BlockBuilder(ctx.sprites[s_name], ctx.project.ids)
        pbb.add_script(
            [
                pbb.when_broadcast_received(ctx.broadcasts["SCENE_ENTER"]),
                pbb.if_then(
                    pbb.equals(scene_var, "BG_Pledge"),
                    [pbb.switch_costume_to(init_c), pbb.go_to_xy(x_pos, y_pos), pbb.go_to_front_back("front"), pbb.show()],
                ),
            ],
            x=60,
            y=240,
        )

    promise_specs = (
        ("PledgeBrushing", "pledgeBrushingDone", "pledge_brush_done", "I promise to brush my teeth twice a day.", "VO_PLEDGE_PROMISE_1"),
        ("PledgeHandwashing", "pledgeHandwashingDone", "pledge_wash_done", "I promise to wash my hands with soap before eating.", "VO_PLEDGE_PROMISE_2"),
        ("PledgeFoodSafety", "pledgeFoodDone", "pledge_food_done", "I promise to follow safe food habits and keep my surroundings clean.", "VO_PLEDGE_PROMISE_3"),
    )
    update_pledge_bcast = ctx.project.stage.add_broadcast("UPDATE_PLEDGE_UI")
    enable_ipromise_bcast = ctx.project.stage.add_broadcast("ENABLE_I_PROMISE")
    ctx.broadcasts["UPDATE_PLEDGE_UI"] = update_pledge_bcast
    ctx.broadcasts["ENABLE_I_PROMISE"] = enable_ipromise_bcast
    promise_bcasts = {
        sp_name: ctx.project.stage.add_broadcast(f"SPEAK_{sp_name.upper()}")
        for sp_name, *_ in promise_specs
    }
    for sp_name, done_key, done_costume, p_text, vo_id in promise_specs:
        pbb = BlockBuilder(ctx.sprites[sp_name], ctx.project.ids)
        pbb.add_script(
            [
                pbb.when_sprite_clicked(),
                pbb.if_then(
                    pbb.op_and(
                        pbb.equals(scene_var, "BG_Pledge"),
                        pbb.op_and(
                            pbb.equals(p_busy_var, 0),
                            pbb.op_and(
                                pbb.equals(var_reporter(fq_vars[done_key]), 0),
                                pbb.equals(p_comp_var, 0),
                            ),
                        ),
                    ),
                    [
                        pbb.set_variable(fq_vars["pledgeBusy"], 1),
                        pbb.set_variable(fq_vars[done_key], 1),
                        pbb.change_variable(fq_vars["pledgeCount"], 1),
                        pbb.switch_costume_to(done_costume),
                        build_play_sfx_if_unmuted(ctx, pbb, "snd_positive"),
                        pbb.broadcast(update_pledge_bcast),
                        pbb.broadcast(promise_bcasts[sp_name]),
                    ],
                ),
            ],
            x=60,
            y=400,
        )

    # Wire UPDATE_PLEDGE_UI onto PledgeProgressDisplay & PledgeEmblem
    pprog_bb = BlockBuilder(ctx.sprites["PledgeProgressDisplay"], ctx.project.ids)
    pprog_bb.add_script(
        [
            pprog_bb.when_broadcast_received(update_pledge_bcast),
            *[pprog_bb.if_then(pprog_bb.equals(p_cnt_var, i), [pprog_bb.switch_costume_to(f"pprog_{i}")]) for i in range(4)],
        ],
        x=60,
        y=380,
    )
    pemb_bb = BlockBuilder(ctx.sprites["PledgeEmblem"], ctx.project.ids)
    pemb_bb.add_script(
        [
            pemb_bb.when_broadcast_received(update_pledge_bcast),
            *[pemb_bb.if_then(pemb_bb.equals(p_cnt_var, i), [pemb_bb.switch_costume_to(f"emblem_{i}")]) for i in range(4)],
        ],
        x=60,
        y=380,
    )

    # Aarav speaks each accepted promise and enables IPromiseButton once 3/3 are accepted
    for idx_p, (sp_name, _, _, p_text, vo_id) in enumerate(promise_specs):
        abb.add_script(
            [
                abb.when_broadcast_received(promise_bcasts[sp_name]),
                abb.set_variable(a_anim, "waking"),
                abb.switch_costume_to("aarav_home_thumbs_up"),
                abb.say(p_text),
                abb.play_sound_until_done(vo_id),
                abb.say(""),
                abb.switch_costume_to("aarav_school_happy"),
                abb.set_variable(fq_vars["pledgeBusy"], 0),
                abb.if_then(abb.equals(p_cnt_var, 3), [abb.broadcast(enable_ipromise_bcast)]),
            ],
            x=440,
            y=2520 + idx_p * 240,
        )

    ip_bb = BlockBuilder(ctx.sprites["IPromiseButton"], ctx.project.ids)
    ip_bb.add_script(
        [
            ip_bb.when_broadcast_received(enable_ipromise_bcast),
            ip_bb.if_then(
                ip_bb.op_and(ip_bb.equals(scene_var, "BG_Pledge"), ip_bb.equals(p_comp_var, 0)),
                [ip_bb.go_to_xy(0, -126), ip_bb.switch_costume_to("ipromise_normal"), ip_bb.go_to_front_back("front"), ip_bb.show()],
            ),
        ],
        x=60,
        y=540,
    )
    ip_bb.add_script(
        [
            ip_bb.when_broadcast_received(fq_bcasts["PLEDGE_COMPLETE"]),
            ip_bb.hide(),
        ],
        x=60,
        y=240,
    )
    ip_bb.add_script(
        [
            ip_bb.when_sprite_clicked(),
            ip_bb.if_then(
                ip_bb.op_and(
                    ip_bb.equals(scene_var, "BG_Pledge"),
                    ip_bb.op_and(
                        ip_bb.equals(p_cnt_var, 3),
                        ip_bb.op_and(ip_bb.equals(p_busy_var, 0), ip_bb.equals(p_comp_var, 0)),
                    ),
                ),
                [
                    ip_bb.set_variable(fq_vars["pledgeCompleted"], 1),
                    ip_bb.set_variable(fq_vars["pledgeBusy"], 1),
                    build_play_sfx_if_unmuted(ctx, ip_bb, "snd_positive"),
                    ip_bb.hide(),
                    ip_bb.broadcast(fq_bcasts["PLEDGE_COMPLETE"]),
                ],
            ),
        ],
        x=60,
        y=380,
    )

    # Hide promise cards on PLEDGE_COMPLETE, celebrate with emblem + confetti + closing dialogue!
    for s_name in ("PledgeHeaderBanner", "PledgeProgressDisplay", "PledgeBrushing", "PledgeHandwashing", "PledgeFoodSafety"):
        bb = BlockBuilder(ctx.sprites[s_name], ctx.project.ids)
        bb.add_script([bb.when_broadcast_received(fq_bcasts["PLEDGE_COMPLETE"]), bb.hide()], x=60, y=540)

    pemb_bb.add_script(
        [
            pemb_bb.when_broadcast_received(fq_bcasts["PLEDGE_COMPLETE"]),
            pemb_bb.switch_costume_to("emblem_3"),
            pemb_bb.go_to_xy(0, 108),
            pemb_bb.go_to_front_back("front"),
            pemb_bb.show(),
        ],
        x=60,
        y=540,
    )

    conf_bb = BlockBuilder(ctx.sprites["CelebrationConfetti"], ctx.project.ids)
    conf_bb.add_script(
        [
            conf_bb.when_broadcast_received(fq_bcasts["PLEDGE_COMPLETE"]),
            conf_bb.go_to_xy(0, 20),
            conf_bb.go_to_front_back("back"),
            conf_bb.show(),
            conf_bb.repeat(6, [conf_bb.switch_costume_to("confetti_1"), conf_bb.wait(0.25), conf_bb.switch_costume_to("confetti_2"), conf_bb.wait(0.25)]),
        ],
        x=60,
        y=240,
    )

    # Closing 3-line ceremony -> ClosingMessageCard -> Play Again
    closing_step2 = ctx.project.stage.add_broadcast("CLOSING_STEP_2")
    closing_step3 = ctx.project.stage.add_broadcast("CLOSING_STEP_3")
    abb.add_script(
        [
            abb.when_broadcast_received(fq_bcasts["PLEDGE_COMPLETE"]),
            abb.set_variable(a_anim, "waking"),
            abb.switch_costume_to("aarav_home_thumbs_up"),
            abb.say("I am a Health Hero!"),
            abb.play_sound_until_done("VO_CLOSING_001"),
            abb.say(""),
            abb.if_then(abb.equals(scene_var, "BG_Pledge"), [abb.broadcast(closing_step2)]),
        ],
        x=440,
        y=3280,
    )
    lbb.add_script(
        [
            lbb.when_broadcast_received(closing_step2),
            lbb.switch_costume_to("labby_congratulating"),
            lbb.say("Remember, healthy habits help protect you, your family and everyone around you."),
            lbb.play_sound_until_done("VO_CLOSING_002"),
            lbb.say(""),
            lbb.switch_costume_to("labby_idle"),
            lbb.if_then(lbb.equals(scene_var, "BG_Pledge"), [lbb.broadcast(closing_step3)]),
        ],
        x=440,
        y=1420,
    )
    abb.add_script(
        [
            abb.when_broadcast_received(closing_step3),
            abb.switch_costume_to("aarav_home_excited"),
            abb.say("Together, let's build a healthier India!"),
            abb.play_sound_until_done("VO_CLOSING_003"),
            abb.say(""),
            abb.if_then(
                abb.equals(scene_var, "BG_Pledge"),
                [
                    abb.set_variable(fq_vars["gameCompleted"], 1),
                    abb.broadcast(fq_bcasts["GAME_COMPLETE"]),
                ],
            ),
        ],
        x=440,
        y=3500,
    )

    cmc_bb = BlockBuilder(ctx.sprites["ClosingMessageCard"], ctx.project.ids)
    cmc_bb.add_script(
        [
            cmc_bb.when_broadcast_received(fq_bcasts["GAME_COMPLETE"]),
            cmc_bb.switch_costume_to("closing_healthy_india"),
            cmc_bb.go_to_xy(0, -10),
            cmc_bb.go_to_front_back("front"),
            cmc_bb.show(),
            build_play_sfx_if_unmuted(ctx, cmc_bb, "snd_positive"),
            cmc_bb.wait(2.4),
            cmc_bb.switch_costume_to("closing_final"),
            build_play_sfx_if_unmuted(ctx, cmc_bb, "snd_positive"),
        ],
        x=60,
        y=240,
    )

    rst_bb = BlockBuilder(ctx.sprites[SPRITE_RESTART_BUTTON], ctx.project.ids)
    rst_bb.add_script(
        [
            rst_bb.when_broadcast_received(fq_bcasts["GAME_COMPLETE"]),
            rst_bb.wait(2.5),
            rst_bb.go_to_xy(0, -134),
            rst_bb.go_to_front_back("front"),
            rst_bb.show(),
        ],
        x=60,
        y=920,
    )


def register_final_debug_assets(registry: Any) -> dict[str, list[Any]]:
    """Register compact development-only quick-jump buttons for dist/healthlab_final_debug.sb3."""
    specs = (
        ("DebugBtnReturnHome", "Dbg:ReturnHome"),
        ("DebugBtnHomeEvening", "Dbg:Evening"),
        ("DebugBtnHealthyIndia", "Dbg:HealthyIndia"),
        ("DebugBtnFinalQuiz", "Dbg:Quiz"),
        ("DebugBtnPledge", "Dbg:Pledge"),
    )
    out: dict[str, list[Any]] = {}
    for sp_name, label in specs:
        svg = (
            '<svg xmlns="http://www.w3.org/2000/svg" width="84" height="22" viewBox="0 0 84 22">'
            '<rect x="1" y="1" width="82" height="20" rx="6" fill="#0f172a" fill-opacity="0.85" stroke="#38bdf8" stroke-width="1.5"/>'
            f'<text x="42" y="15" text-anchor="middle" font-family="Arial, sans-serif" font-size="9" font-weight="bold" fill="#e0f2fe">{label}</text>'
            '</svg>'
        )
        out[sp_name] = [registry.register_svg_text(f"{sp_name.lower()}_icon", svg, 42, 11)]
    return out


def build_final_debug_controls(
    ctx: GameContext,
    home_vars: dict[str, VarRef],
    fq_vars: dict[str, VarRef],
) -> None:
    """Wire quick-jump test buttons (development-only) to jump cleanly to late-game scenes."""
    from src.game.scene_manager import build_scene_transition_sequence

    score_var = var_reporter(ctx.vars["gameScore"])
    targets = (
        ("DebugBtnReturnHome", "BG_ReturnHome", -190, [], False),
        ("DebugBtnHomeEvening", "BG_HomeEvening", -102, [], False),
        ("DebugBtnHealthyIndia", "BG_HealthyIndia", -14, [(home_vars["healthyIndiaStarted"], 1)], False),
        ("DebugBtnFinalQuiz", "BG_FinalQuiz", 74, [(fq_vars["finalQuizStarted"], 1)], False),
        ("DebugBtnPledge", "BG_Pledge", 162, [(fq_vars["finalQuizCompleted"], 1), (fq_vars["pledgeStarted"], 1)], False),
    )
    for sp_name, target_scene, x_pos, extra_sets, _ in targets:
        bb = BlockBuilder(ctx.sprites[sp_name], ctx.project.ids)
        bb.add_script(
            [
                bb.when_flag_clicked(),
                bb.go_to_xy(x_pos, 166),
                bb.go_to_front_back("front"),
                bb.show(),
            ],
            x=60,
            y=60,
        )
        bb.add_script(
            [
                bb.when_sprite_clicked(),
                bb.if_then(
                    bb.equals(score_var, 0),
                    [
                        bb.set_variable(ctx.vars["handwashScore"], 50),
                        bb.set_variable(ctx.vars["foodSafetyScore"], 40),
                        bb.set_variable(ctx.vars["gameScore"], 120),
                    ],
                ),
                *[bb.set_variable(v, val) for v, val in extra_sets],
                *build_scene_transition_sequence(ctx, bb, target_scene),
            ],
            x=60,
            y=200,
        )
