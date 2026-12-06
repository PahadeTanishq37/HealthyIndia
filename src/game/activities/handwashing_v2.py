"""Phase 7.1 Germ dialogue in BG_HandZoom and simplified 3-click animated Handwashing Mission."""

from __future__ import annotations

from src.game.animation import build_play_sfx_if_unmuted
from src.game.constants import (
    HANDWASH_BROADCASTS,
    SPEAKER_GERM,
    SPEAKER_GERM_1,
    SPEAKER_GERM_2,
    SPRITE_GERM_1,
    SPRITE_GERM_2,
)
from src.game.game_state import GameContext
from src.scratch.blocks import BlockBuilder, var_reporter
from src.scratch.project import BroadcastRef, VarRef

HANDWASH_V2_VAR_NAMES: tuple[str, ...] = (
    "handwashStage",
    "handwashBusy",
    "handsWet",
    "soapApplied",
    "scrubProgress",
    "handsRinsed",
    "handsDried",
    "handwashCompleted",
    "handwashRewardGiven",
    "waterRunning",
)


def init_handwashing_v2_state(ctx: GameContext) -> tuple[dict[str, VarRef], dict[str, BroadcastRef]]:
    """Register v2 Handwashing Stage variables and broadcasts with all monitors hidden."""
    stage = ctx.project.stage
    hw_vars = {
        name: stage.add_variable(name, initial_value="" if name == "handwashStage" else 0)
        for name in HANDWASH_V2_VAR_NAMES
    }
    hw_bcasts = {name: stage.add_broadcast(name) for name in HANDWASH_BROADCASTS}
    return hw_vars, hw_bcasts


def build_hide_all_monitors_script(ctx: GameContext, bvars: dict[str, VarRef], hw_vars: dict[str, VarRef]) -> None:
    """Explicitly hide all native Scratch variable monitors during Green Flag / Reset."""
    cbb = BlockBuilder(ctx.sprites["GameController"], ctx.project.ids)
    all_vars = [*ctx.vars.values(), *bvars.values(), *hw_vars.values()]
    cbb.add_script(
        [
            cbb.when_broadcast_received(ctx.broadcasts["RESET_GAME"]),
            *[cbb.hide_variable(v) for v in all_vars],
        ],
        x=1620,
        y=60,
    )


def build_v2_germ_dialogue_scripts(ctx: GameContext, anim_vars: dict[str, VarRef]) -> None:
    """Enable both Germ1 and Germ2 to speak and react during BG_HandZoom."""
    idx_var = var_reporter(ctx.vars["dialogueIndex"])
    scene_var = var_reporter(ctx.vars["currentScene"])
    speaker_expr = lambda bb: bb.item_of_list(ctx.dialogue_speakers, idx_var)

    # Germ1 speaks for SPEAKER_GERM (BG_Bathroom) or SPEAKER_GERM_1 (BG_HandZoom)
    g1_bb = BlockBuilder(ctx.sprites[SPRITE_GERM_1], ctx.project.ids)
    g1_anim = anim_vars[SPRITE_GERM_1]
    g1_bb.add_script(
        [
            g1_bb.when_broadcast_received(ctx.broadcasts["SHOW_DIALOGUE"]),
            g1_bb.if_else(
                g1_bb.op_or(
                    g1_bb.equals(speaker_expr(g1_bb), SPEAKER_GERM),
                    g1_bb.equals(speaker_expr(g1_bb), SPEAKER_GERM_1),
                ),
                [
                    g1_bb.set_variable(g1_anim, "talk"),
                    g1_bb.say(g1_bb.item_of_list(ctx.dialogue_texts, idx_var)),
                ],
                [g1_bb.say(""), g1_bb.set_variable(g1_anim, "idle")],
            ),
        ],
        x=440,
        y=320,
    )

    # Germ2 speaks for SPEAKER_GERM_2 (BG_HandZoom)
    g2_bb = BlockBuilder(ctx.sprites[SPRITE_GERM_2], ctx.project.ids)
    g2_anim = anim_vars[SPRITE_GERM_2]
    g2_bb.add_script(
        [
            g2_bb.when_broadcast_received(ctx.broadcasts["SHOW_DIALOGUE"]),
            g2_bb.if_else(
                g2_bb.equals(speaker_expr(g2_bb), SPEAKER_GERM_2),
                [
                    g2_bb.set_variable(g2_anim, "talk"),
                    g2_bb.say(g2_bb.item_of_list(ctx.dialogue_texts, idx_var)),
                ],
                [g2_bb.say(""), g2_bb.set_variable(g2_anim, "idle")],
            ),
        ],
        x=440,
        y=320,
    )

    # Aarav switches to surprised on BG_HandZoom germ reveal
    abb = BlockBuilder(ctx.sprites["Aarav"], ctx.project.ids)
    a_anim = anim_vars["Aarav"]
    abb.add_script(
        [
            abb.when_broadcast_received(ctx.broadcasts["SHOW_DIALOGUE"]),
            abb.if_then(
                abb.op_and(
                    abb.equals(scene_var, "BG_HandZoom"),
                    abb.op_not(abb.equals(speaker_expr(abb), "Aarav")),
                ),
                [abb.set_variable(a_anim, "surprised"), abb.switch_costume_to("aarav_surprised")],
            ),
        ],
        x=820,
        y=60,
    )


def build_simplified_handwashing_scripts(
    ctx: GameContext,
    hw_vars: dict[str, VarRef],
    hw_bcasts: dict[str, BroadcastRef],
) -> None:
    """Build the 3-click Handwashing Mission with automatic 6s scrubbing & 2s rinsing."""
    stage_var = var_reporter(hw_vars["handwashStage"])
    busy_var = var_reporter(hw_vars["handwashBusy"])
    water_var = var_reporter(hw_vars["waterRunning"])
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
    )
    for s_name in hw_sprites:
        bb = BlockBuilder(ctx.sprites[s_name], ctx.project.ids)
        bb.add_script([bb.when_broadcast_received(ctx.broadcasts["SCENE_EXIT"]), bb.hide()], x=60, y=60)
        bb.add_script([bb.when_broadcast_received(hw_bcasts["RETURN_TO_BREAKFAST"]), bb.hide()], x=60, y=160)

    # Reset v2 variables on RESET_GAME
    cbb = BlockBuilder(ctx.sprites["GameController"], ctx.project.ids)
    cbb.add_script(
        [
            cbb.when_broadcast_received(ctx.broadcasts["RESET_GAME"]),
            *[cbb.set_variable(v, "" if k == "handwashStage" else 0) for k, v in hw_vars.items()],
        ],
        x=1220,
        y=1300,
    )

    # Instruction Panel (clean top placement, no overlapping monitors)
    ibb = BlockBuilder(ctx.sprites["HandwashInstructionPanel"], ctx.project.ids)
    ibb.add_script(
        [
            ibb.when_broadcast_received(hw_bcasts["START_HANDWASH"]),
            ibb.set_variable(hw_vars["handwashStage"], "wet"),
            ibb.set_variable(hw_vars["handwashBusy"], 0),
            ibb.switch_costume_to("hw_inst_wet"),
            ibb.go_to_xy(0, 146),
            ibb.go_to_front_back("front"),
            ibb.show(),
        ],
        x=60,
        y=280,
    )
    for b_key, cost_name, y_off in (
        ("HANDWASH_SOAP", "hw_inst_soap", 480),
        ("HANDWASH_SCRUB", "hw_inst_scrub", 580),
        ("HANDWASH_RINSE", "hw_inst_rinse", 680),
        ("HANDWASH_DRY", "hw_inst_dry", 780),
    ):
        ibb.add_script(
            [ibb.when_broadcast_received(hw_bcasts[b_key]), ibb.switch_costume_to(cost_name)],
            x=60,
            y=y_off,
        )
    ibb.add_script([ibb.when_broadcast_received(hw_bcasts["HANDWASH_COMPLETE"]), ibb.hide()], x=60, y=880)

    # LeftHand & RightHand (centered under tap stream when wetting/rinsing, rubbing together when scrubbing)
    for h_name, rest_x, stream_x, prefix in (
        ("LeftHand", -44, -20, "lhand"),
        ("RightHand", 44, 20, "rhand"),
    ):
        hbb = BlockBuilder(ctx.sprites[h_name], ctx.project.ids)
        hbb.add_script(
            [
                hbb.when_broadcast_received(hw_bcasts["START_HANDWASH"]),
                hbb.switch_costume_to(f"{prefix}_dry"),
                hbb.go_to_xy(rest_x, -26),
                hbb.go_to_front_back("front"),
                hbb.show(),
            ],
            x=60,
            y=280,
        )
        hbb.add_script(
            [
                hbb.when_broadcast_received(hw_bcasts["HANDWASH_WET"]),
                hbb.glide_secs_to_xy(0.25, stream_x, -22),
                hbb.switch_costume_to(f"{prefix}_wet"),
                hbb.wait(1.1),
                hbb.glide_secs_to_xy(0.25, rest_x, -26),
            ],
            x=60,
            y=460,
        )
        hbb.add_script([hbb.when_broadcast_received(hw_bcasts["HANDWASH_SOAP"]), hbb.switch_costume_to(f"{prefix}_soap")], x=60, y=640)
        # Automatic 6-second rubbing choreography across all 5 handwashing techniques
        scrub_dx = 16 if h_name == "LeftHand" else -16
        scrub_seq = []
        for tech in ("palms", "backs", "between", "thumbs", "tips"):
            scrub_seq.extend(
                [
                    hbb.if_then(
                        hbb.equals(stage_var, "scrub"),
                        [
                            hbb.switch_costume_to(f"{prefix}_{tech}"),
                            hbb.glide_secs_to_xy(0.2, rest_x + scrub_dx, -22),
                            hbb.change_y_by(5),
                            hbb.wait(0.25),
                            hbb.change_y_by(-5),
                            hbb.glide_secs_to_xy(0.2, rest_x + scrub_dx // 2, -26),
                            hbb.wait(0.3),
                        ],
                    )
                ]
            )
        hbb.add_script([hbb.when_broadcast_received(hw_bcasts["HANDWASH_SCRUB"]), *scrub_seq], x=420, y=60)
        hbb.add_script(
            [
                hbb.when_broadcast_received(hw_bcasts["HANDWASH_RINSE"]),
                hbb.glide_secs_to_xy(0.25, stream_x, -22),
                hbb.switch_costume_to(f"{prefix}_wet"),
                hbb.wait(1.4),
                hbb.glide_secs_to_xy(0.25, rest_x, -26),
            ],
            x=60,
            y=740,
        )
        hbb.add_script([hbb.when_broadcast_received(hw_bcasts["HANDWASH_DRY"]), hbb.switch_costume_to(f"{prefix}_clean")], x=60, y=920)
        hbb.add_script([hbb.when_broadcast_received(hw_bcasts["HANDWASH_COMPLETE"]), hbb.hide()], x=60, y=1020)

    # WaterTap (centered at (-22, 72) so WaterStream at (4, 42) falls directly onto the hands!)
    tbb = BlockBuilder(ctx.sprites["WaterTap"], ctx.project.ids)
    tbb.add_script(
        [
            tbb.when_broadcast_received(hw_bcasts["START_HANDWASH"]),
            tbb.switch_costume_to("tap_highlight"),
            tbb.go_to_xy(-22, 72),
            tbb.go_to_front_back("front"),
            tbb.show(),
        ],
        x=60,
        y=280,
    )
    tbb.add_script(
        [
            tbb.when_sprite_clicked(),
            tbb.if_then(
                tbb.op_and(tbb.equals(stage_var, "wet"), tbb.equals(busy_var, 0)),
                [
                    tbb.set_variable(hw_vars["handwashBusy"], 1),
                    tbb.switch_costume_to("tap_on"),
                    tbb.set_variable(hw_vars["waterRunning"], 1),
                    tbb.set_variable(hw_vars["handsWet"], 1),
                    tbb.change_variable(ctx.vars["handwashScore"], 10),
                    tbb.change_variable(ctx.vars["gameScore"], 10),
                    build_play_sfx_if_unmuted(ctx, tbb, "snd_water"),
                    tbb.broadcast_and_wait(hw_bcasts["HANDWASH_WET"]),
                    tbb.switch_costume_to("tap_off"),
                    tbb.set_variable(hw_vars["waterRunning"], 0),
                    tbb.set_variable(hw_vars["handwashStage"], "soap"),
                    tbb.set_variable(hw_vars["handwashBusy"], 0),
                    tbb.broadcast(hw_bcasts["HANDWASH_SOAP"]),
                ],
            ),
        ],
        x=60,
        y=460,
    )
    tbb.add_script(
        [
            tbb.when_broadcast_received(hw_bcasts["HANDWASH_RINSE"]),
            tbb.switch_costume_to("tap_on"),
            tbb.set_variable(hw_vars["waterRunning"], 1),
            build_play_sfx_if_unmuted(ctx, tbb, "snd_water"),
        ],
        x=60,
        y=820,
    )
    tbb.add_script(
        [
            tbb.when_broadcast_received(hw_bcasts["HANDWASH_DRY"]),
            tbb.switch_costume_to("tap_off"),
            tbb.set_variable(hw_vars["waterRunning"], 0),
        ],
        x=60,
        y=980,
    )
    tbb.add_script([tbb.when_broadcast_received(hw_bcasts["HANDWASH_COMPLETE"]), tbb.hide()], x=60, y=1100)

    # WaterStream (flows directly from tap spout at x=4, y=42 onto hands at y=-22)
    ws_bb = BlockBuilder(ctx.sprites["WaterStream"], ctx.project.ids)
    ws_bb.add_script(
        [
            ws_bb.when_flag_clicked(),
            ws_bb.forever(
                [
                    ws_bb.if_else(
                        ws_bb.equals(water_var, 1),
                        [
                            ws_bb.go_to_xy(4, 42),
                            ws_bb.go_to_front_back("front"),
                            ws_bb.show(),
                            ws_bb.switch_costume_to("stream_1"),
                            ws_bb.wait(0.08),
                            ws_bb.switch_costume_to("stream_2"),
                            ws_bb.wait(0.08),
                            ws_bb.switch_costume_to("stream_3"),
                            ws_bb.wait(0.08),
                        ],
                        [ws_bb.hide(), ws_bb.wait(0.08)],
                    )
                ]
            ),
        ],
        x=420,
        y=60,
    )

    # SoapDispenser (Stage 2 click -> triggers automatic Stage 3 Scrubbing -> Stage 4 Rinsing)
    sbb = BlockBuilder(ctx.sprites["SoapDispenser"], ctx.project.ids)
    sbb.add_script(
        [
            sbb.when_broadcast_received(hw_bcasts["START_HANDWASH"]),
            sbb.switch_costume_to("soap_idle"),
            sbb.go_to_xy(-155, -24),
            sbb.go_to_front_back("front"),
            sbb.show(),
        ],
        x=60,
        y=280,
    )
    sbb.add_script([sbb.when_broadcast_received(hw_bcasts["HANDWASH_SOAP"]), sbb.switch_costume_to("soap_highlight")], x=60, y=460)
    sbb.add_script(
        [
            sbb.when_sprite_clicked(),
            sbb.if_else(
                sbb.op_and(sbb.equals(stage_var, "soap"), sbb.equals(busy_var, 0)),
                [
                    sbb.set_variable(hw_vars["handwashBusy"], 1),
                    sbb.switch_costume_to("soap_pressed"),
                    sbb.set_variable(hw_vars["soapApplied"], 1),
                    sbb.change_variable(ctx.vars["handwashScore"], 10),
                    sbb.change_variable(ctx.vars["gameScore"], 10),
                    build_play_sfx_if_unmuted(ctx, sbb, "snd_soap"),
                    sbb.wait(0.3),
                    sbb.switch_costume_to("soap_idle"),
                    # Stage 3: Automatic 6-second scrubbing
                    sbb.set_variable(hw_vars["handwashStage"], "scrub"),
                    sbb.broadcast(hw_bcasts["HANDWASH_SCRUB"]),
                    sbb.wait(5.8),
                    sbb.change_variable(ctx.vars["handwashScore"], 10),
                    sbb.change_variable(ctx.vars["gameScore"], 10),
                    # Stage 4: Automatic 2-second rinsing
                    sbb.set_variable(hw_vars["handwashStage"], "rinse"),
                    sbb.broadcast_and_wait(hw_bcasts["HANDWASH_RINSE"]),
                    sbb.set_variable(hw_vars["handsRinsed"], 1),
                    sbb.change_variable(ctx.vars["handwashScore"], 10),
                    sbb.change_variable(ctx.vars["gameScore"], 10),
                    # Stage 5: Ready for towel
                    sbb.set_variable(hw_vars["handwashStage"], "dry"),
                    sbb.set_variable(hw_vars["handwashBusy"], 0),
                    sbb.broadcast(hw_bcasts["HANDWASH_DRY"]),
                ],
                [
                    sbb.if_then(
                        sbb.op_and(sbb.equals(stage_var, "wet"), sbb.equals(busy_var, 0)),
                        [sbb.say_for_secs("First, click the tap to wet your hands!", 1.4)],
                    )
                ],
            ),
        ],
        x=60,
        y=580,
    )
    sbb.add_script([sbb.when_broadcast_received(hw_bcasts["HANDWASH_COMPLETE"]), sbb.hide()], x=60, y=1180)

    # SoapBubbles (non-blocking animation during scrub, hides on rinse)
    bub_bb = BlockBuilder(ctx.sprites["SoapBubbles"], ctx.project.ids)
    bub_bb.add_script(
        [
            bub_bb.when_flag_clicked(),
            bub_bb.forever(
                [
                    bub_bb.if_else(
                        bub_bb.equals(stage_var, "scrub"),
                        [
                            bub_bb.go_to_xy(0, -18),
                            bub_bb.go_to_front_back("front"),
                            bub_bb.show(),
                            bub_bb.switch_costume_to("bubbles_1"),
                            bub_bb.wait(0.14),
                            bub_bb.switch_costume_to("bubbles_2"),
                            bub_bb.wait(0.14),
                            bub_bb.switch_costume_to("bubbles_3"),
                            bub_bb.wait(0.14),
                        ],
                        [bub_bb.hide(), bub_bb.wait(0.08)],
                    )
                ]
            ),
        ],
        x=420,
        y=60,
    )

    # HandwashProgressBar (steps smoothly 0/5 -> 5/5 over the 6-second automatic scrub)
    pbb = BlockBuilder(ctx.sprites["HandwashProgressBar"], ctx.project.ids)
    pbb.add_script(
        [
            pbb.when_broadcast_received(hw_bcasts["HANDWASH_SCRUB"]),
            pbb.go_to_xy(0, -142),
            pbb.go_to_front_back("front"),
            pbb.switch_costume_to("hw_prog_0"),
            pbb.show(),
            *[
                block
                for i in range(1, 6)
                for block in (
                    pbb.wait(1.1),
                    pbb.if_then(
                        pbb.equals(stage_var, "scrub"),
                        [
                            pbb.set_variable(hw_vars["scrubProgress"], i),
                            pbb.switch_costume_to(f"hw_prog_{i}"),
                            build_play_sfx_if_unmuted(ctx, pbb, "snd_scrub"),
                        ],
                    ),
                )
            ],
        ],
        x=60,
        y=280,
    )
    for b_obj, y_off in ((hw_bcasts["HANDWASH_RINSE"], 680), (hw_bcasts["HANDWASH_COMPLETE"], 780)):
        pbb.add_script([pbb.when_broadcast_received(b_obj), pbb.hide()], x=60, y=y_off)

    # CleanTowel (Stage 5 — Dry hands)
    tw_bb = BlockBuilder(ctx.sprites["CleanTowel"], ctx.project.ids)
    tw_bb.add_script(
        [
            tw_bb.when_broadcast_received(hw_bcasts["START_HANDWASH"]),
            tw_bb.switch_costume_to("towel_idle"),
            tw_bb.go_to_xy(155, -24),
            tw_bb.go_to_front_back("front"),
            tw_bb.show(),
        ],
        x=60,
        y=280,
    )
    tw_bb.add_script([tw_bb.when_broadcast_received(hw_bcasts["HANDWASH_DRY"]), tw_bb.switch_costume_to("towel_highlight")], x=60, y=460)
    tw_bb.add_script(
        [
            tw_bb.when_sprite_clicked(),
            tw_bb.if_else(
                tw_bb.op_and(tw_bb.equals(stage_var, "dry"), tw_bb.equals(busy_var, 0)),
                [
                    tw_bb.set_variable(hw_vars["handwashBusy"], 1),
                    tw_bb.set_variable(hw_vars["handsDried"], 1),
                    tw_bb.set_variable(hw_vars["handwashCompleted"], 1),
                    tw_bb.set_variable(hw_vars["handwashStage"], "done"),
                    tw_bb.switch_costume_to("towel_drying"),
                    tw_bb.glide_secs_to_xy(0.35, 0, -22),
                    tw_bb.repeat(2, [tw_bb.change_x_by(14), tw_bb.wait(0.12), tw_bb.change_x_by(-14), tw_bb.wait(0.12)]),
                    tw_bb.if_then(
                        tw_bb.equals(hw_rew_var, 0),
                        [
                            tw_bb.set_variable(hw_vars["handwashRewardGiven"], 1),
                            tw_bb.change_variable(ctx.vars["handwashScore"], 10),
                            tw_bb.change_variable(ctx.vars["gameScore"], 10),
                        ],
                    ),
                    build_play_sfx_if_unmuted(ctx, tw_bb, "snd_positive"),
                    tw_bb.set_variable(hw_vars["handwashBusy"], 0),
                    tw_bb.broadcast(hw_bcasts["HANDWASH_COMPLETE"]),
                ],
                [
                    tw_bb.if_then(
                        tw_bb.equals(busy_var, 0),
                        [tw_bb.say_for_secs("Wash and rinse your hands before drying!", 1.4)],
                    )
                ],
            ),
        ],
        x=60,
        y=580,
    )
    tw_bb.add_script([tw_bb.when_broadcast_received(hw_bcasts["HANDWASH_COMPLETE"]), tw_bb.hide()], x=60, y=1080)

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
