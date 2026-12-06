"""Phase 9 Evening Home, Healthy India montage, Labby conclusion, and Phase 10 transition."""

from __future__ import annotations

from src.game.animation import build_play_sfx_if_unmuted
from src.game.constants import (
    HOME_CHAPTER_BROADCASTS,
    SPEAKER_AARAV,
    SPEAKER_LABBY,
    SPEAKER_MOTHER,
    SPRITE_AARAV,
    SPRITE_LABBY,
    SPRITE_MOTHER,
    SPRITE_RESTART_BUTTON,
)
from src.game.game_state import GameContext
from src.game.scene_manager import build_scene_transition_sequence
from src.scratch.blocks import BlockBuilder, BlockNode, var_reporter
from src.scratch.project import BroadcastRef, VarRef

HOME_GUARD_VARS: tuple[str, ...] = (
    "returnHomeStarted",
    "returnHomeCompleted",
    "homeConvStarted",
    "homeConvCompleted",
    "healthyIndiaStarted",
    "healthyIndiaCompleted",
    "labbyConvStarted",
    "labbyConvCompleted",
    "phase10Shown",
)


def init_home_chapter_state(ctx: GameContext) -> tuple[dict[str, VarRef], dict[str, BroadcastRef]]:
    """Register Phase 9 Stage guard variables and dedicated completion broadcasts."""
    stage = ctx.project.stage
    home_vars = {name: stage.add_variable(name, initial_value=0) for name in HOME_GUARD_VARS}
    home_bcasts = {name: stage.add_broadcast(name) for name in HOME_CHAPTER_BROADCASTS}
    for name, bcast in home_bcasts.items():
        ctx.broadcasts[name] = bcast
    return home_vars, home_bcasts


def build_home_stage_and_controller_scripts(
    ctx: GameContext,
    home_vars: dict[str, VarRef],
    home_bcasts: dict[str, BroadcastRef],
    vo_vars: dict[str, VarRef],
    *,
    transition_to_final_quiz: bool = False,
) -> None:
    """Attach Stage backdrops and guarded GameController transitions for Phase 9."""
    scene_var = var_reporter(ctx.vars["currentScene"])
    lock_var = var_reporter(ctx.vars["transitionLock"])
    cancel_var = var_reporter(vo_vars["dialogueCancelled"])

    # Stage backdrop switching for BG_ReturnHome, BG_HomeEvening, BG_HealthyIndia, BG_LabbyConclude
    stage_bb = BlockBuilder(ctx.project.stage, ctx.project.ids)
    stage_bb.add_script(
        [
            stage_bb.when_broadcast_received(ctx.broadcasts["SCENE_ENTER"]),
            stage_bb.if_then(stage_bb.equals(scene_var, "BG_ReturnHome"), [stage_bb.switch_backdrop_to("BG_ReturnHome")]),
            stage_bb.if_then(stage_bb.equals(scene_var, "BG_HomeEvening"), [stage_bb.switch_backdrop_to("BG_HomeEvening")]),
            stage_bb.if_then(
                stage_bb.op_or(
                    stage_bb.equals(scene_var, "BG_HealthyIndia"),
                    stage_bb.equals(scene_var, "BG_LabbyConclude"),
                ),
                [stage_bb.switch_backdrop_to("BG_HealthyIndia")],
            ),
        ],
        x=1220,
        y=60,
    )

    cbb = BlockBuilder(ctx.sprites["GameController"], ctx.project.ids)

    # Reset Phase 9 guards and hide totalScore monitor on RESET_GAME
    cbb.add_script(
        [
            cbb.when_broadcast_received(ctx.broadcasts["RESET_GAME"]),
            *[cbb.set_variable(v, 0) for v in home_vars.values()],
        ],
        x=2420,
        y=60,
    )

    # School departure triggers SCENE_HOME -> BG_ReturnHome (preserving all scores)
    cbb.add_script(
        [
            cbb.when_broadcast_received(ctx.broadcasts["SCENE_HOME"]),
            cbb.if_then(
                cbb.equals(lock_var, 0),
                [
                    build_play_sfx_if_unmuted(ctx, cbb, "snd_transition"),
                    *build_scene_transition_sequence(ctx, cbb, "BG_ReturnHome"),
                ],
            ),
        ],
        x=2420,
        y=340,
    )

    # Guarded BG_ReturnHome -> BG_HomeEvening
    cbb.add_script(
        [
            cbb.when_broadcast_received(home_bcasts["RETURN_HOME_DIALOGUE_COMPLETE"]),
            cbb.if_then(
                cbb.op_and(
                    cbb.equals(scene_var, "BG_ReturnHome"),
                    cbb.op_and(
                        cbb.equals(var_reporter(home_vars["returnHomeStarted"]), 1),
                        cbb.op_and(
                            cbb.equals(var_reporter(home_vars["returnHomeCompleted"]), 1),
                            cbb.op_and(
                                cbb.equals(cancel_var, 0),
                                cbb.equals(var_reporter(home_vars["homeConvStarted"]), 0),
                            ),
                        ),
                    ),
                ),
                [
                    build_play_sfx_if_unmuted(ctx, cbb, "snd_transition"),
                    *build_scene_transition_sequence(ctx, cbb, "BG_HomeEvening"),
                ],
            ),
        ],
        x=2420,
        y=640,
    )

    # Guarded BG_HomeEvening -> BG_HealthyIndia
    cbb.add_script(
        [
            cbb.when_broadcast_received(home_bcasts["HOME_CONVERSATION_COMPLETE"]),
            cbb.if_then(
                cbb.op_and(
                    cbb.equals(scene_var, "BG_HomeEvening"),
                    cbb.op_and(
                        cbb.equals(var_reporter(home_vars["homeConvStarted"]), 1),
                        cbb.op_and(
                            cbb.equals(var_reporter(home_vars["homeConvCompleted"]), 1),
                            cbb.op_and(
                                cbb.equals(cancel_var, 0),
                                cbb.equals(var_reporter(home_vars["healthyIndiaStarted"]), 0),
                            ),
                        ),
                    ),
                ),
                [
                    cbb.set_variable(ctx.vars["transitionLock"], 1),
                    cbb.set_variable(home_vars["healthyIndiaStarted"], 1),
                    cbb.broadcast_and_wait(ctx.broadcasts["SCENE_EXIT"]),
                    cbb.set_variable(ctx.vars["currentScene"], "BG_HealthyIndia"),
                    cbb.broadcast_and_wait(ctx.broadcasts["SCENE_ENTER"]),
                    cbb.set_variable(ctx.vars["transitionLock"], 0),
                ],
            ),
        ],
        x=2420,
        y=1020,
    )

    # Guarded BG_HealthyIndia -> BG_LabbyConclude
    cbb.add_script(
        [
            cbb.when_broadcast_received(home_bcasts["HEALTHY_INDIA_COMPLETE"]),
            cbb.if_then(
                cbb.op_and(
                    cbb.equals(scene_var, "BG_HealthyIndia"),
                    cbb.op_and(
                        cbb.equals(var_reporter(home_vars["healthyIndiaStarted"]), 1),
                        cbb.op_and(
                            cbb.equals(var_reporter(home_vars["healthyIndiaCompleted"]), 1),
                            cbb.equals(var_reporter(home_vars["labbyConvStarted"]), 0),
                        ),
                    ),
                ),
                build_scene_transition_sequence(ctx, cbb, "BG_LabbyConclude"),
            ),
        ],
        x=2420,
        y=1380,
    )

    # Guarded BG_LabbyConclude -> Phase 10 Transition Screen (skipped when final_chapter=True)
    if not transition_to_final_quiz:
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
                                    cbb.equals(var_reporter(home_vars["phase10Shown"]), 0),
                                ),
                            ),
                        ),
                    ),
                    [
                        cbb.set_variable(home_vars["phase10Shown"], 1),
                        cbb.broadcast(home_bcasts["SHOW_PHASE10_TRANSITION"]),
                    ],
                ),
            ],
            x=2420,
            y=1720,
        )


def build_home_character_and_montage_scripts(
    ctx: GameContext,
    anim_vars: dict[str, VarRef],
    home_vars: dict[str, VarRef],
    home_bcasts: dict[str, BroadcastRef],
    vo_vars: dict[str, VarRef],
    *,
    transition_to_final_quiz: bool = False,
) -> None:
    """Attach Aarav, Mother, Labby, Backpack, Flashbacks, HealthyIndiaBanner & Phase 10 scripts."""
    scene_var = var_reporter(ctx.vars["currentScene"])
    audio_id_var = var_reporter(vo_vars["dialogueAudioId"])

    # --- Aarav in BG_ReturnHome, BG_HomeEvening, BG_HealthyIndia, BG_LabbyConclude ---
    abb = BlockBuilder(ctx.sprites[SPRITE_AARAV], ctx.project.ids)
    a_anim = anim_vars[SPRITE_AARAV]
    abb.add_script(
        [
            abb.when_broadcast_received(ctx.broadcasts["SCENE_ENTER"]),
            abb.if_then(
                abb.equals(scene_var, "BG_ReturnHome"),
                [
                    abb.set_size_to(82),
                    abb.go_to_xy(-185, -86),
                    abb.set_variable(a_anim, "waking"),
                    abb.show(),
                    abb.repeat(
                        5,
                        [
                            abb.switch_costume_to("aarav_school_uniform_walk_1"),
                            abb.change_x_by(14),
                            abb.wait(0.08),
                            abb.switch_costume_to("aarav_school_uniform_walk_2"),
                            abb.change_x_by(14),
                            abb.wait(0.08),
                        ],
                    ),
                    abb.switch_costume_to("aarav_school_happy"),
                ],
            ),
            abb.if_then(
                abb.equals(scene_var, "BG_HomeEvening"),
                [
                    abb.set_size_to(84),
                    abb.go_to_xy(-178, -56),
                    abb.set_variable(a_anim, "waking"),
                    abb.show(),
                    abb.repeat(
                        3,
                        [
                            abb.switch_costume_to("aarav_school_uniform_walk_1"),
                            abb.change_x_by(16),
                            abb.wait(0.08),
                            abb.switch_costume_to("aarav_school_uniform_walk_2"),
                            abb.change_x_by(16),
                            abb.wait(0.08),
                        ],
                    ),
                    abb.switch_costume_to("aarav_backpack_remove"),
                    abb.wait(0.28),
                    abb.glide_secs_to_xy(0.25, -44, -30),
                    abb.switch_costume_to("aarav_home_sitting"),
                ],
            ),
            abb.if_then(
                abb.equals(scene_var, "BG_HealthyIndia"),
                [abb.set_variable(a_anim, "hidden"), abb.hide()],
            ),
            abb.if_then(
                abb.equals(scene_var, "BG_LabbyConclude"),
                [
                    abb.set_size_to(88),
                    abb.go_to_xy(-115, -48),
                    abb.set_variable(a_anim, "waking"),
                    abb.switch_costume_to("aarav_home_thumbs_up"),
                    abb.show(),
                ],
            ),
        ],
        x=440,
        y=1680,
    )

    # --- Mother in BG_HomeEvening ---
    mbb = BlockBuilder(ctx.sprites[SPRITE_MOTHER], ctx.project.ids)
    m_anim = anim_vars[SPRITE_MOTHER]
    mbb.add_script(
        [
            mbb.when_broadcast_received(ctx.broadcasts["SCENE_ENTER"]),
            mbb.if_then(
                mbb.equals(scene_var, "BG_HomeEvening"),
                [
                    mbb.set_size_to(84),
                    mbb.go_to_xy(54, -28),
                    mbb.set_variable(m_anim, "waking"),
                    mbb.switch_costume_to("mother_welcoming"),
                    mbb.show(),
                ],
            ),
        ],
        x=60,
        y=1140,
    )

    # --- AaravBackpack placed beside sofa in BG_HomeEvening ---
    bp_bb = BlockBuilder(ctx.sprites["AaravBackpack"], ctx.project.ids)
    bp_bb.add_script(
        [
            bp_bb.when_broadcast_received(ctx.broadcasts["SCENE_ENTER"]),
            bp_bb.if_then(
                bp_bb.equals(scene_var, "BG_HomeEvening"),
                [bp_bb.wait(0.55), bp_bb.go_to_xy(-126, -86), bp_bb.go_to_front_back("front"), bp_bb.show()],
            ),
        ],
        x=60,
        y=440,
    )

    # --- HomeFlashbackCard synchronized with Aarav's 4 habit lines ---
    fb_bb = BlockBuilder(ctx.sprites["HomeFlashbackCard"], ctx.project.ids)
    for b_obj, y_off in (
        (ctx.broadcasts["RESET_GAME"], 60),
        (ctx.broadcasts["SCENE_EXIT"], 160),
        (ctx.broadcasts["SCENE_ENTER"], 260),
        (home_bcasts["HOME_CONVERSATION_COMPLETE"], 360),
    ):
        fb_bb.add_script([fb_bb.when_broadcast_received(b_obj), fb_bb.hide()], x=60, y=y_off)
    fb_bb.add_script(
        [
            fb_bb.when_broadcast_received(ctx.broadcasts["SHOW_DIALOGUE"]),
            fb_bb.if_else(
                fb_bb.equals(scene_var, "BG_HomeEvening"),
                [
                    fb_bb.if_else(
                        fb_bb.equals(audio_id_var, "VO_AARAV_HOMEEVENING_006"),
                        [fb_bb.switch_costume_to("fb_brushing"), fb_bb.go_to_xy(0, 108), fb_bb.go_to_front_back("front"), fb_bb.show()],
                        [
                            fb_bb.if_else(
                                fb_bb.equals(audio_id_var, "VO_AARAV_HOMEEVENING_007"),
                                [fb_bb.switch_costume_to("fb_handwashing"), fb_bb.go_to_xy(0, 108), fb_bb.go_to_front_back("front"), fb_bb.show()],
                                [
                                    fb_bb.if_else(
                                        fb_bb.equals(audio_id_var, "VO_AARAV_HOMEEVENING_008"),
                                        [fb_bb.switch_costume_to("fb_food_safety"), fb_bb.go_to_xy(0, 108), fb_bb.go_to_front_back("front"), fb_bb.show()],
                                        [
                                            fb_bb.if_else(
                                                fb_bb.equals(audio_id_var, "VO_AARAV_HOMEEVENING_009"),
                                                [fb_bb.switch_costume_to("fb_cleanliness"), fb_bb.go_to_xy(0, 108), fb_bb.go_to_front_back("front"), fb_bb.show()],
                                                [fb_bb.hide()],
                                            )
                                        ],
                                    )
                                ],
                            )
                        ],
                    )
                ],
                [fb_bb.hide()],
            ),
        ],
        x=60,
        y=480,
    )

    # --- HealthyIndiaBanner progressive montage in BG_HealthyIndia ---
    hi_bb = BlockBuilder(ctx.sprites["HealthyIndiaBanner"], ctx.project.ids)
    for b_obj, y_off in ((ctx.broadcasts["RESET_GAME"], 60), (ctx.broadcasts["SCENE_EXIT"], 160)):
        hi_bb.add_script([hi_bb.when_broadcast_received(b_obj), hi_bb.hide()], x=60, y=y_off)
    hi_bb.add_script(
        [
            hi_bb.when_broadcast_received(ctx.broadcasts["SCENE_ENTER"]),
            hi_bb.if_else(
                hi_bb.equals(scene_var, "BG_HealthyIndia"),
                [
                    hi_bb.go_to_xy(0, 12),
                    hi_bb.go_to_front_back("front"),
                    hi_bb.switch_costume_to("hi_msg_1"),
                    hi_bb.show(),
                    build_play_sfx_if_unmuted(ctx, hi_bb, "snd_positive"),
                    hi_bb.wait(1.6),
                    hi_bb.switch_costume_to("hi_msg_2"),
                    hi_bb.wait(1.6),
                    hi_bb.switch_costume_to("hi_msg_3"),
                    hi_bb.wait(2.4),
                    hi_bb.set_variable(home_vars["healthyIndiaCompleted"], 1),
                    hi_bb.broadcast(home_bcasts["HEALTHY_INDIA_COMPLETE"]),
                ],
                [hi_bb.hide()],
            ),
        ],
        x=60,
        y=280,
    )

    # --- Labby & HealthHeroEmblem in BG_LabbyConclude ---
    lbb = BlockBuilder(ctx.sprites[SPRITE_LABBY], ctx.project.ids)
    lbb.add_script([lbb.when_broadcast_received(ctx.broadcasts["RESET_GAME"]), lbb.say(""), lbb.hide()], x=60, y=60)
    lbb.add_script(
        [
            lbb.when_broadcast_received(ctx.broadcasts["SCENE_ENTER"]),
            lbb.if_else(
                lbb.equals(scene_var, "BG_LabbyConclude"),
                [
                    lbb.set_size_to(92),
                    lbb.go_to_xy(115, -48),
                    lbb.switch_costume_to("labby_welcome"),
                    lbb.go_to_front_back("front"),
                    lbb.show(),
                ],
                [lbb.say(""), lbb.hide()],
            ),
        ],
        x=60,
        y=560,
    )

    em_bb = BlockBuilder(ctx.sprites["HealthHeroEmblem"], ctx.project.ids)
    for b_obj, y_off in ((ctx.broadcasts["RESET_GAME"], 60), (ctx.broadcasts["SCENE_EXIT"], 160)):
        em_bb.add_script([em_bb.when_broadcast_received(b_obj), em_bb.hide()], x=60, y=y_off)
    em_bb.add_script(
        [
            em_bb.when_broadcast_received(ctx.broadcasts["SCENE_ENTER"]),
            em_bb.if_else(
                em_bb.equals(scene_var, "BG_LabbyConclude"),
                [em_bb.go_to_xy(0, 76), em_bb.go_to_front_back("front"), em_bb.show()],
                [em_bb.hide()],
            ),
        ],
        x=60,
        y=280,
    )
    em_bb.add_script(
        [
            em_bb.when_broadcast_received(home_bcasts["SHOW_PHASE10_TRANSITION"]),
            em_bb.go_to_xy(0, 134),
            em_bb.go_to_front_back("front"),
            em_bb.show(),
        ],
        x=60,
        y=440,
    )

    # --- Phase10TransitionCard & RestartButton ---
    p10_bb = BlockBuilder(ctx.sprites["Phase10TransitionCard"], ctx.project.ids)
    for b_obj, y_off in ((ctx.broadcasts["RESET_GAME"], 60), (ctx.broadcasts["SCENE_EXIT"], 160), (ctx.broadcasts["SCENE_ENTER"], 260)):
        p10_bb.add_script([p10_bb.when_broadcast_received(b_obj), p10_bb.hide()], x=60, y=y_off)
    p10_bb.add_script(
        [
            p10_bb.when_broadcast_received(home_bcasts["SHOW_PHASE10_TRANSITION"]),
            p10_bb.go_to_xy(0, 12),
            p10_bb.go_to_front_back("front"),
            p10_bb.show(),
            build_play_sfx_if_unmuted(ctx, p10_bb, "snd_positive"),
        ],
        x=60,
        y=380,
    )

    if not transition_to_final_quiz:
        rst_bb = BlockBuilder(ctx.sprites[SPRITE_RESTART_BUTTON], ctx.project.ids)
        rst_bb.add_script(
            [
                rst_bb.when_broadcast_received(home_bcasts["SHOW_PHASE10_TRANSITION"]),
                rst_bb.go_to_xy(0, -124),
                rst_bb.go_to_front_back("front"),
                rst_bb.show(),
            ],
            x=60,
            y=760,
        )
