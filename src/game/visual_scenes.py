"""Phase 6 animated scene, dialogue-panel, UI, and audio scripts for HEALTHLAB."""

from __future__ import annotations

from src.game.animation import build_play_sfx_if_unmuted
from src.game.constants import (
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
from src.scratch.project import VarRef


def build_visual_character_scripts(ctx: GameContext, anim_vars: dict[str, VarRef]) -> None:
    """Attach animated SCENE_EXIT, SCENE_ENTER, SHOW_DIALOGUE, and DIALOGUE_COMPLETE scripts."""
    scene_var = var_reporter(ctx.vars["currentScene"])
    idx_var = var_reporter(ctx.vars["dialogueIndex"])

    for sprite_name in CHARACTER_SPRITES:
        bb = BlockBuilder(ctx.sprites[sprite_name], ctx.project.ids)
        exit_blocks = [bb.say(""), bb.hide()]
        if sprite_name in anim_vars:
            exit_blocks.insert(0, bb.set_variable(anim_vars[sprite_name], "hidden"))
        bb.add_script([bb.when_broadcast_received(ctx.broadcasts["SCENE_EXIT"]), *exit_blocks], x=60, y=60)

    # --- Aarav ---
    aarav_bb = BlockBuilder(ctx.sprites[SPRITE_AARAV], ctx.project.ids)
    a_anim = anim_vars[SPRITE_AARAV]
    aarav_bb.add_script(
        [
            aarav_bb.when_broadcast_received(ctx.broadcasts["SCENE_ENTER"]),
            aarav_bb.if_else(
                aarav_bb.equals(scene_var, "BG_Intro"),
                [
                    aarav_bb.set_size_to(82),
                    aarav_bb.go_to_xy(-132, -32),
                    aarav_bb.set_variable(a_anim, "idle"),
                    aarav_bb.show(),
                ],
                [
                    aarav_bb.if_else(
                        aarav_bb.equals(scene_var, "BG_Bedroom"),
                        [
                            aarav_bb.set_size_to(86),
                            aarav_bb.go_to_xy(-20, -18),
                            aarav_bb.set_variable(a_anim, "waking"),
                            aarav_bb.switch_costume_to("aarav_sleeping"),
                            aarav_bb.show(),
                            aarav_bb.wait(0.45),
                            aarav_bb.switch_costume_to("aarav_blink"),
                            aarav_bb.wait(0.2),
                            aarav_bb.switch_costume_to("aarav_stretching"),
                            aarav_bb.wait(0.45),
                            aarav_bb.switch_costume_to("aarav_happy"),
                            aarav_bb.wait(0.35),
                            aarav_bb.set_variable(a_anim, "walk"),
                            aarav_bb.glide_secs_to_xy(0.55, -85, -42),
                            aarav_bb.set_variable(a_anim, "idle"),
                        ],
                        [
                            aarav_bb.if_else(
                                aarav_bb.equals(scene_var, "BG_Bathroom"),
                                [
                                    aarav_bb.set_size_to(88),
                                    aarav_bb.go_to_xy(-170, -42),
                                    aarav_bb.set_variable(a_anim, "walk"),
                                    aarav_bb.show(),
                                    aarav_bb.repeat(5, [aarav_bb.change_x_by(16), aarav_bb.wait(0.08)]),
                                    aarav_bb.set_variable(a_anim, "surprised"),
                                    aarav_bb.switch_costume_to("aarav_surprised"),
                                ],
                                [aarav_bb.set_variable(a_anim, "hidden"), aarav_bb.hide()],
                            )
                        ],
                    )
                ],
            ),
        ],
        x=60,
        y=220,
    )

    aarav_bb.add_script(
        [
            aarav_bb.when_broadcast_received(ctx.broadcasts["SHOW_DIALOGUE"]),
            aarav_bb.if_else(
                aarav_bb.equals(aarav_bb.item_of_list(ctx.dialogue_speakers, idx_var), SPEAKER_AARAV),
                [
                    aarav_bb.set_variable(a_anim, "talk"),
                    aarav_bb.say(aarav_bb.item_of_list(ctx.dialogue_texts, idx_var)),
                ],
                [
                    aarav_bb.say(""),
                    aarav_bb.if_else(
                        aarav_bb.equals(scene_var, "BG_Bathroom"),
                        [aarav_bb.set_variable(a_anim, "surprised")],
                        [aarav_bb.set_variable(a_anim, "idle")],
                    ),
                ],
            ),
        ],
        x=60,
        y=760,
    )

    aarav_bb.add_script(
        [
            aarav_bb.when_broadcast_received(ctx.broadcasts["DIALOGUE_COMPLETE"]),
            aarav_bb.if_else(
                aarav_bb.equals(scene_var, "BG_Bedroom"),
                [
                    aarav_bb.say(""),
                    aarav_bb.set_variable(a_anim, "walk"),
                    aarav_bb.repeat(6, [aarav_bb.change_x_by(18), aarav_bb.wait(0.08)]),
                    aarav_bb.set_variable(a_anim, "hidden"),
                ],
                [
                    aarav_bb.if_then(
                        aarav_bb.equals(scene_var, "BG_Bathroom"),
                        [
                            aarav_bb.set_variable(a_anim, "idle"),
                            aarav_bb.say("Demo complete! Click Play Again to replay."),
                        ],
                    )
                ],
            ),
        ],
        x=60,
        y=1020,
    )

    # --- Germ1 & Germ2 ---
    germ_layout = {
        SPRITE_GERM_1: {"intro": (132, -26, 68), "bath": (74, -14, 72), "speaker": True},
        SPRITE_GERM_2: {"intro": (182, -52, 62), "bath": (142, -26, 66), "speaker": False},
    }
    for g_name, cfg in germ_layout.items():
        g_bb = BlockBuilder(ctx.sprites[g_name], ctx.project.ids)
        g_anim = anim_vars[g_name]
        ix, iy, isize = cfg["intro"]
        bx, by, bsize = cfg["bath"]
        g_bb.add_script(
            [
                g_bb.when_broadcast_received(ctx.broadcasts["SCENE_ENTER"]),
                g_bb.if_else(
                    g_bb.equals(scene_var, "BG_Intro"),
                    [
                        g_bb.set_size_to(isize),
                        g_bb.go_to_xy(ix, iy),
                        g_bb.set_variable(g_anim, "idle"),
                        g_bb.show(),
                    ],
                    [
                        g_bb.if_else(
                            g_bb.equals(scene_var, "BG_Bathroom"),
                            [
                                g_bb.set_size_to(bsize),
                                g_bb.go_to_xy(bx, by),
                                g_bb.go_to_front_back("front"),
                                g_bb.set_variable(g_anim, "idle"),
                                g_bb.show(),
                            ],
                            [g_bb.set_variable(g_anim, "hidden"), g_bb.hide()],
                        )
                    ],
                ),
            ],
            x=60,
            y=220,
        )
        if cfg["speaker"]:
            g_bb.add_script(
                [
                    g_bb.when_broadcast_received(ctx.broadcasts["SHOW_DIALOGUE"]),
                    g_bb.if_else(
                        g_bb.equals(g_bb.item_of_list(ctx.dialogue_speakers, idx_var), SPEAKER_GERM),
                        [
                            g_bb.set_variable(g_anim, "talk"),
                            g_bb.say(g_bb.item_of_list(ctx.dialogue_texts, idx_var)),
                        ],
                        [g_bb.say(""), g_bb.set_variable(g_anim, "idle")],
                    ),
                ],
                x=60,
                y=560,
            )
            g_bb.add_script(
                [
                    g_bb.when_broadcast_received(ctx.broadcasts["DIALOGUE_COMPLETE"]),
                    g_bb.say(""),
                    g_bb.set_variable(g_anim, "idle"),
                ],
                x=60,
                y=780,
            )

    # --- Labby (ready for future scenes) ---
    labby_bb = BlockBuilder(ctx.sprites[SPRITE_LABBY], ctx.project.ids)
    labby_bb.add_script(
        [labby_bb.when_broadcast_received(ctx.broadcasts["SCENE_ENTER"]), labby_bb.hide()],
        x=60,
        y=220,
    )
    labby_bb.add_script(
        [
            labby_bb.when_broadcast_received(ctx.broadcasts["SHOW_DIALOGUE"]),
            labby_bb.if_else(
                labby_bb.equals(labby_bb.item_of_list(ctx.dialogue_speakers, idx_var), SPEAKER_LABBY),
                [labby_bb.say(labby_bb.item_of_list(ctx.dialogue_texts, idx_var))],
                [labby_bb.say("")],
            ),
        ],
        x=60,
        y=400,
    )


def build_visual_ui_and_audio_scripts(ctx: GameContext) -> None:
    """Attach scripts for TitleLogo, GermZoom, DialoguePanel, MuteButton, and UI buttons."""
    scene_var = var_reporter(ctx.vars["currentScene"])
    lock_var = var_reporter(ctx.vars["transitionLock"])
    active_var = var_reporter(ctx.vars["dialogueActive"])
    muted_var = var_reporter(ctx.vars["audioMuted"])

    # --- TitleLogo ---
    logo_bb = BlockBuilder(ctx.sprites["TitleLogo"], ctx.project.ids)
    logo_bb.add_script(
        [logo_bb.when_broadcast_received(ctx.broadcasts["SCENE_EXIT"]), logo_bb.hide()],
        x=60,
        y=60,
    )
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
        y=200,
    )

    # --- GermZoom ---
    zoom_bb = BlockBuilder(ctx.sprites["GermZoom"], ctx.project.ids)
    zoom_bb.add_script(
        [zoom_bb.when_broadcast_received(ctx.broadcasts["SCENE_EXIT"]), zoom_bb.hide()],
        x=60,
        y=60,
    )
    zoom_bb.add_script(
        [
            zoom_bb.when_broadcast_received(ctx.broadcasts["SCENE_ENTER"]),
            zoom_bb.if_else(
                zoom_bb.equals(scene_var, "BG_Bathroom"),
                [zoom_bb.go_to_xy(106, -18), zoom_bb.show()],
                [zoom_bb.hide()],
            ),
        ],
        x=60,
        y=200,
    )

    # --- DialoguePanel ---
    panel_bb = BlockBuilder(ctx.sprites["DialoguePanel"], ctx.project.ids)
    panel_bb.add_script(
        [panel_bb.when_broadcast_received(ctx.broadcasts["SCENE_EXIT"]), panel_bb.hide()],
        x=60,
        y=60,
    )
    panel_bb.add_script(
        [panel_bb.when_broadcast_received(ctx.broadcasts["DIALOGUE_COMPLETE"]), panel_bb.hide()],
        x=60,
        y=180,
    )
    panel_bb.add_script(
        [
            panel_bb.when_broadcast_received(ctx.broadcasts["SHOW_DIALOGUE"]),
            panel_bb.if_then(
                panel_bb.equals(active_var, 1),
                [panel_bb.go_to_xy(0, -138), panel_bb.show()],
            ),
        ],
        x=60,
        y=300,
    )

    # --- MuteButton ---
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
                [
                    mute_bb.set_variable(ctx.vars["audioMuted"], 0),
                    mute_bb.switch_costume_to("mute_off"),
                    mute_bb.play_sound("snd_click"),
                ],
            ),
        ],
        x=60,
        y=260,
    )

    # --- StartButton ---
    start_bb = BlockBuilder(ctx.sprites[SPRITE_START_BUTTON], ctx.project.ids)
    start_bb.add_script(
        [
            start_bb.when_sprite_clicked(),
            start_bb.if_then(
                start_bb.equals(lock_var, 0),
                [
                    start_bb.set_size_to(94),
                    build_play_sfx_if_unmuted(ctx, start_bb, "snd_click"),
                    start_bb.wait(0.08),
                    start_bb.set_size_to(100),
                    start_bb.broadcast(ctx.broadcasts["START_GAME"]),
                ],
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
                [start_bb.go_to_xy(0, -108), start_bb.go_to_front_back("front"), start_bb.show()],
                [start_bb.hide()],
            ),
        ],
        x=60,
        y=280,
    )
    start_bb.add_script(
        [start_bb.when_broadcast_received(ctx.broadcasts["SCENE_EXIT"]), start_bb.hide()],
        x=60,
        y=500,
    )

    # --- NextButton ---
    next_bb = BlockBuilder(ctx.sprites[SPRITE_NEXT_BUTTON], ctx.project.ids)
    next_bb.add_script(
        [
            next_bb.when_sprite_clicked(),
            next_bb.if_then(
                next_bb.op_and(next_bb.equals(lock_var, 0), next_bb.equals(active_var, 1)),
                [
                    next_bb.set_size_to(94),
                    build_play_sfx_if_unmuted(ctx, next_bb, "snd_click"),
                    next_bb.wait(0.08),
                    next_bb.set_size_to(100),
                    next_bb.broadcast(ctx.broadcasts["NEXT_DIALOGUE"]),
                ],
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
                [next_bb.go_to_xy(156, -138), next_bb.go_to_front_back("front"), next_bb.show()],
            ),
        ],
        x=60,
        y=280,
    )
    next_bb.add_script(
        [next_bb.when_broadcast_received(ctx.broadcasts["SCENE_EXIT"]), next_bb.hide()],
        x=60,
        y=480,
    )
    next_bb.add_script(
        [next_bb.when_broadcast_received(ctx.broadcasts["DIALOGUE_COMPLETE"]), next_bb.hide()],
        x=60,
        y=620,
    )

    # --- RestartButton ---
    restart_bb = BlockBuilder(ctx.sprites[SPRITE_RESTART_BUTTON], ctx.project.ids)
    restart_bb.add_script(
        [
            restart_bb.when_sprite_clicked(),
            restart_bb.if_then(
                restart_bb.equals(lock_var, 0),
                [
                    restart_bb.set_size_to(94),
                    build_play_sfx_if_unmuted(ctx, restart_bb, "snd_click"),
                    restart_bb.wait(0.08),
                    restart_bb.set_size_to(100),
                    restart_bb.broadcast(ctx.broadcasts["RESET_GAME"]),
                ],
            ),
        ],
        x=60,
        y=60,
    )
    restart_bb.add_script(
        [restart_bb.when_broadcast_received(ctx.broadcasts["SCENE_EXIT"]), restart_bb.hide()],
        x=60,
        y=280,
    )
    restart_bb.add_script(
        [
            restart_bb.when_broadcast_received(ctx.broadcasts["DIALOGUE_COMPLETE"]),
            restart_bb.if_then(
                restart_bb.equals(scene_var, "BG_Bathroom"),
                [restart_bb.go_to_xy(0, -138), restart_bb.go_to_front_back("front"), restart_bb.show()],
            ),
        ],
        x=60,
        y=420,
    )

    # --- Scene Audio Cue on GameController ---
    ctrl_bb = BlockBuilder(ctx.sprites["GameController"], ctx.project.ids)
    ctrl_bb.add_script(
        [
            ctrl_bb.when_broadcast_received(ctx.broadcasts["SCENE_ENTER"]),
            ctrl_bb.if_else(
                ctrl_bb.equals(scene_var, "BG_Bedroom"),
                [build_play_sfx_if_unmuted(ctx, ctrl_bb, "snd_morning")],
                [
                    ctrl_bb.if_then(
                        ctrl_bb.equals(scene_var, "BG_Bathroom"),
                        [build_play_sfx_if_unmuted(ctx, ctrl_bb, "snd_germ_pop")],
                    )
                ],
            ),
        ],
        x=420,
        y=1060,
    )
    ctrl_bb.add_script(
        [
            ctrl_bb.when_broadcast_received(ctx.broadcasts["DIALOGUE_COMPLETE"]),
            ctrl_bb.if_then(
                ctrl_bb.equals(scene_var, "BG_Bathroom"),
                [build_play_sfx_if_unmuted(ctx, ctrl_bb, "snd_positive")],
            ),
        ],
        x=420,
        y=1280,
    )
