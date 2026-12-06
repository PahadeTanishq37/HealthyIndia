"""Phase 8.1 Automatic voiced dialogue system, mute volume sync, and Skip control."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from src.assets.voice_generator import (
    ACTIVITY_SPOKEN_LINES,
    VOICES_DIR,
    get_phase10_entries,
    get_story_dialogue_entries,
    load_voice_manifest,
)
from src.game.story_data import DialogueLine, SCHOOL_DIALOGUE_LINES
from src.game.constants import (
    SPEAKER_AARAV,
    SPEAKER_GERM,
    SPEAKER_GERM_1,
    SPEAKER_GERM_2,
    SPEAKER_LABBY,
    SPEAKER_MOTHER,
    SPEAKER_STUDENTS,
    SPEAKER_TEACHER,
    SPRITE_AARAV,
    SPRITE_GERM_1,
    SPRITE_GERM_2,
    SPRITE_LABBY,
    SPRITE_MOTHER,
    SPRITE_NEXT_BUTTON,
    SPRITE_TEACHER,
)
from src.game.game_state import GameContext
from src.scratch.blocks import BlockBuilder, BlockNode, var_reporter
from src.scratch.project import BroadcastRef, ListRef, ScratchProject, VarRef


def register_all_voice_assets(
    project: ScratchProject,
    sprites: dict[str, Any],
    *,
    dialogue_lines: tuple[DialogueLine, ...] = SCHOOL_DIALOGUE_LINES,
    handzoom_tag: str = "HANDZOOM",
    classroom_tag: str = "CLASSROOM",
    labby_tag: str = "LABBYCONCLUDE",
    include_phase10: bool = False,
) -> dict[str, dict[str, Any]]:
    """Load voiceover MP3s from voice_manifest.json for the active dialogue set and register them."""
    manifest = load_voice_manifest()
    needed_ids = {
        *(
            e.dialogue_id
            for e in get_story_dialogue_entries(
                dialogue_lines,
                handzoom_tag=handzoom_tag,
                classroom_tag=classroom_tag,
                labby_tag=labby_tag,
            )
        ),
        *(e.dialogue_id for e in ACTIVITY_SPOKEN_LINES),
        *((e.dialogue_id for e in get_phase10_entries()) if include_phase10 else ()),
    }
    speaker_to_sprite = {
        "Aarav": SPRITE_AARAV,
        "Mother": SPRITE_MOTHER,
        "Teacher": SPRITE_TEACHER,
        "Germ1": SPRITE_GERM_1,
        "Germ2": SPRITE_GERM_2,
        "Labby": SPRITE_LABBY,
        "Students": "Classmate1",
    }
    for did in needed_ids:
        clip = manifest[did]
        mp3_path = VOICES_DIR / clip["filename"]
        raw_bytes = mp3_path.read_bytes()
        sample_count = int(clip["duration_sec"] * clip["sample_rate"])
        snd_asset = project.assets.register_sound(
            name=clip["dialogue_id"],
            raw_bytes=raw_bytes,
            data_format="mp3",
            rate=clip["sample_rate"],
            sample_count=sample_count,
        )
        target_sprite = sprites[speaker_to_sprite[clip["speaker"]]]
        target_sprite.add_sound(snd_asset)
        item_sprite_map = {
            "VO_ITEM_TOOTHBRUSH": "ItemToothbrush",
            "VO_ITEM_TOOTHPASTE": "ItemToothpaste",
            "VO_ITEM_SOAP": "ItemSoap",
            "VO_ITEM_TOWEL": "ItemTowel",
        }
        if clip["dialogue_id"] in item_sprite_map:
            sprites[item_sprite_map[clip["dialogue_id"]]].add_sound(snd_asset)
    return {did: manifest[did] for did in needed_ids}


def init_voiced_dialogue_state(
    ctx: GameContext,
    *,
    dialogue_lines: tuple[DialogueLine, ...] = SCHOOL_DIALOGUE_LINES,
    handzoom_tag: str = "HANDZOOM",
    classroom_tag: str = "CLASSROOM",
    labby_tag: str = "LABBYCONCLUDE",
    include_scene_guards: bool = False,
    include_debug_log: bool = False,
) -> tuple[dict[str, VarRef], ListRef, BroadcastRef]:
    """Register Stage variables, parallel dialogueAudioIds list, and START_AUTO_DIALOGUE broadcast."""
    stage = ctx.project.stage
    story_entries = get_story_dialogue_entries(
        dialogue_lines,
        handzoom_tag=handzoom_tag,
        classroom_tag=classroom_tag,
        labby_tag=labby_tag,
    )
    audio_ids_list = stage.add_list("dialogueAudioIds", [e.dialogue_id for e in story_entries])

    vo_vars = {
        "dialogueSpeaker": stage.add_variable("dialogueSpeaker", initial_value=""),
        "dialogueAudioId": stage.add_variable("dialogueAudioId", initial_value=""),
        "dialoguePlaying": stage.add_variable("dialoguePlaying", initial_value=0),
        "dialogueCancelled": stage.add_variable("dialogueCancelled", initial_value=0),
        "dialogueGeneration": stage.add_variable("dialogueGeneration", initial_value=0),
    }
    if include_scene_guards:
        vo_vars.update(
            {
                "activeDialogueScene": stage.add_variable("activeDialogueScene", initial_value=""),
                "dialogueSessionId": stage.add_variable("dialogueSessionId", initial_value=0),
                "handGermDialogueStarted": stage.add_variable("handGermDialogueStarted", initial_value=0),
                "handGermDialogueCompleted": stage.add_variable("handGermDialogueCompleted", initial_value=0),
                "handGermLinesFinished": stage.add_variable("handGermLinesFinished", initial_value=0),
                "handwashStarted": stage.add_variable("handwashStarted", initial_value=0),
                "classroomIntroStarted": stage.add_variable("classroomIntroStarted", initial_value=0),
                "classroomIntroCompleted": stage.add_variable("classroomIntroCompleted", initial_value=0),
                "classroomLinesFinished": stage.add_variable("classroomLinesFinished", initial_value=0),
                "foodChallengeStarted": stage.add_variable("foodChallengeStarted", initial_value=0),
            }
        )
        ctx.broadcasts["HAND_GERM_DIALOGUE_COMPLETE"] = stage.add_broadcast("HAND_GERM_DIALOGUE_COMPLETE")
        ctx.broadcasts["CLASSROOM_INTRO_COMPLETE"] = stage.add_broadcast("CLASSROOM_INTRO_COMPLETE")
    if include_debug_log:
        stage.add_list("debugDialogueEvents", [])
    start_auto_bcast = stage.add_broadcast("START_AUTO_DIALOGUE")
    ctx.broadcasts["START_AUTO_DIALOGUE"] = start_auto_bcast
    return vo_vars, audio_ids_list, start_auto_bcast


def build_voiced_auto_dialogue_controller(
    ctx: GameContext,
    vo_vars: dict[str, VarRef],
    audio_ids_list: ListRef,
    start_auto_bcast: BroadcastRef,
    *,
    include_scene_guards: bool = False,
    include_debug_log: bool = False,
    home_vars: dict[str, VarRef] | None = None,
    home_bcasts: dict[str, BroadcastRef] | None = None,
) -> None:
    """Replace manual NEXT_DIALOGUE with automatic voiced progression on GameController."""
    cbb = BlockBuilder(ctx.sprites["GameController"], ctx.project.ids)
    idx_var = var_reporter(ctx.vars["dialogueIndex"])
    scene_var = var_reporter(ctx.vars["currentScene"])
    active_var = var_reporter(ctx.vars["dialogueActive"])
    cancel_var = var_reporter(vo_vars["dialogueCancelled"])
    debug_list = (
        next(
            (
                ListRef(id=lid, name=lval[0], target_name="Stage")
                for lid, lval in ctx.project.stage.lists.items()
                if lval[0] == "debugDialogueEvents"
            ),
            None,
        )
        if include_debug_log
        else None
    )

    def _log(label_or_fn: Any) -> list[BlockNode]:
        if debug_list is None:
            return []
        val = label_or_fn() if callable(label_or_fn) else label_or_fn
        return [cbb.add_to_list(debug_list, val)]

    # Cancel and stop all sounds on RESET_GAME and SCENE_EXIT
    reset_guard_blocks: list[BlockNode] = []
    if include_scene_guards:
        reset_guard_blocks = [
            cbb.set_variable(vo_vars["activeDialogueScene"], ""),
            cbb.set_variable(vo_vars["dialogueSessionId"], 0),
            cbb.set_variable(vo_vars["handGermDialogueStarted"], 0),
            cbb.set_variable(vo_vars["handGermDialogueCompleted"], 0),
            cbb.set_variable(vo_vars["handGermLinesFinished"], 0),
            cbb.set_variable(vo_vars["handwashStarted"], 0),
            cbb.set_variable(vo_vars["classroomIntroStarted"], 0),
            cbb.set_variable(vo_vars["classroomIntroCompleted"], 0),
            cbb.set_variable(vo_vars["classroomLinesFinished"], 0),
            cbb.set_variable(vo_vars["foodChallengeStarted"], 0),
            *([cbb.delete_all_of_list(debug_list)] if debug_list is not None else []),
        ]

    cbb.add_script(
        [
            cbb.when_broadcast_received(ctx.broadcasts["RESET_GAME"]),
            cbb.set_variable(vo_vars["dialogueCancelled"], 1),
            cbb.set_variable(ctx.vars["dialogueActive"], 0),
            cbb.set_variable(vo_vars["dialoguePlaying"], 0),
            cbb.change_variable(vo_vars["dialogueGeneration"], 1),
            *reset_guard_blocks,
            cbb.stop_all_sounds(),
        ],
        x=1620,
        y=1820,
    )
    cbb.add_script(
        [
            cbb.when_broadcast_received(ctx.broadcasts["SCENE_EXIT"]),
            cbb.set_variable(vo_vars["dialogueCancelled"], 1),
            cbb.set_variable(ctx.vars["dialogueActive"], 0),
            cbb.set_variable(vo_vars["dialoguePlaying"], 0),
            cbb.change_variable(vo_vars["dialogueGeneration"], 1),
            *([cbb.set_variable(vo_vars["activeDialogueScene"], "")] if include_scene_guards else []),
            cbb.stop_all_sounds(),
        ],
        x=1620,
        y=2040,
    )

    start_guard_blocks: list[BlockNode] = []
    if include_scene_guards:
        start_guard_blocks = [
            cbb.set_variable(vo_vars["activeDialogueScene"], scene_var),
            cbb.change_variable(vo_vars["dialogueSessionId"], 1),
            cbb.if_then(
                cbb.equals(scene_var, "BG_HandZoom"),
                [
                    cbb.set_variable(vo_vars["handGermDialogueStarted"], 1),
                    cbb.set_variable(vo_vars["handGermLinesFinished"], 0),
                    cbb.set_variable(vo_vars["handGermDialogueCompleted"], 0),
                    *_log("HANDZOOM_DIALOGUE_STARTED"),
                ],
            ),
            cbb.if_then(
                cbb.equals(scene_var, "BG_Classroom"),
                [
                    cbb.set_variable(vo_vars["classroomIntroStarted"], 1),
                    cbb.set_variable(vo_vars["classroomLinesFinished"], 0),
                    cbb.set_variable(vo_vars["classroomIntroCompleted"], 0),
                    *_log("CLASSROOM_DIALOGUE_STARTED"),
                ],
            ),
            *(
                [
                    cbb.if_then(
                        cbb.equals(scene_var, "BG_ReturnHome"),
                        [
                            cbb.set_variable(home_vars["returnHomeStarted"], 1),
                            cbb.set_variable(home_vars["returnHomeCompleted"], 0),
                            *_log("RETURN_HOME_DIALOGUE_STARTED"),
                        ],
                    ),
                    cbb.if_then(
                        cbb.equals(scene_var, "BG_HomeEvening"),
                        [
                            cbb.set_variable(home_vars["homeConvStarted"], 1),
                            cbb.set_variable(home_vars["homeConvCompleted"], 0),
                            *_log("HOME_DIALOGUE_STARTED"),
                        ],
                    ),
                    cbb.if_then(
                        cbb.equals(scene_var, "BG_LabbyConclude"),
                        [
                            cbb.set_variable(home_vars["labbyConvStarted"], 1),
                            cbb.set_variable(home_vars["labbyConvCompleted"], 0),
                            *_log("LABBY_DIALOGUE_STARTED"),
                        ],
                    ),
                ]
                if home_vars is not None
                else []
            ),
        ]

    if include_scene_guards:
        active_scene_var = var_reporter(vo_vars["activeDialogueScene"])
        hz_started_var = var_reporter(vo_vars["handGermDialogueStarted"])
        cr_started_var = var_reporter(vo_vars["classroomIntroStarted"])
        completion_blocks: list[BlockNode] = [
            cbb.set_variable(ctx.vars["dialogueActive"], 0),
            cbb.if_else(
                cbb.op_and(
                    cbb.equals(active_scene_var, "BG_HandZoom"),
                    cbb.op_and(cbb.equals(scene_var, "BG_HandZoom"), cbb.equals(hz_started_var, 1)),
                ),
                [
                    cbb.set_variable(vo_vars["handGermLinesFinished"], 1),
                    cbb.set_variable(vo_vars["handGermDialogueCompleted"], 1),
                    cbb.set_variable(vo_vars["activeDialogueScene"], ""),
                    *_log("HANDZOOM_DIALOGUE_FINISHED"),
                    cbb.broadcast(ctx.broadcasts["HAND_GERM_DIALOGUE_COMPLETE"]),
                ],
                [
                    cbb.if_else(
                        cbb.op_and(
                            cbb.equals(active_scene_var, "BG_Classroom"),
                            cbb.op_and(cbb.equals(scene_var, "BG_Classroom"), cbb.equals(cr_started_var, 1)),
                        ),
                        [
                            cbb.set_variable(vo_vars["classroomLinesFinished"], 1),
                            cbb.set_variable(vo_vars["classroomIntroCompleted"], 1),
                            cbb.set_variable(vo_vars["activeDialogueScene"], ""),
                            *_log("CLASSROOM_DIALOGUE_FINISHED"),
                            cbb.broadcast(ctx.broadcasts["CLASSROOM_INTRO_COMPLETE"]),
                        ],
                        [
                            *(
                                [
                                    cbb.if_else(
                                        cbb.op_and(
                                            cbb.equals(active_scene_var, "BG_ReturnHome"),
                                            cbb.op_and(cbb.equals(scene_var, "BG_ReturnHome"), cbb.equals(var_reporter(home_vars["returnHomeStarted"]), 1)),
                                        ),
                                        [
                                            cbb.set_variable(home_vars["returnHomeCompleted"], 1),
                                            cbb.set_variable(vo_vars["activeDialogueScene"], ""),
                                            *_log("RETURN_HOME_COMPLETION_DISPATCHED"),
                                            cbb.broadcast(home_bcasts["RETURN_HOME_DIALOGUE_COMPLETE"]),
                                        ],
                                        [
                                            cbb.if_else(
                                                cbb.op_and(
                                                    cbb.equals(active_scene_var, "BG_HomeEvening"),
                                                    cbb.op_and(cbb.equals(scene_var, "BG_HomeEvening"), cbb.equals(var_reporter(home_vars["homeConvStarted"]), 1)),
                                                ),
                                                [
                                                    cbb.set_variable(home_vars["homeConvCompleted"], 1),
                                                    cbb.set_variable(vo_vars["activeDialogueScene"], ""),
                                                    *_log("HOME_DIALOGUE_FINISHED"),
                                                    cbb.broadcast(home_bcasts["HOME_CONVERSATION_COMPLETE"]),
                                                ],
                                                [
                                                    cbb.if_else(
                                                        cbb.op_and(
                                                            cbb.equals(active_scene_var, "BG_LabbyConclude"),
                                                            cbb.op_and(cbb.equals(scene_var, "BG_LabbyConclude"), cbb.equals(var_reporter(home_vars["labbyConvStarted"]), 1)),
                                                        ),
                                                        [
                                                            cbb.set_variable(home_vars["labbyConvCompleted"], 1),
                                                            cbb.set_variable(vo_vars["activeDialogueScene"], ""),
                                                            *_log("LABBY_DIALOGUE_FINISHED"),
                                                            cbb.broadcast(home_bcasts["LABBY_CONVERSATION_COMPLETE"]),
                                                        ],
                                                        [
                                                            cbb.set_variable(vo_vars["activeDialogueScene"], ""),
                                                            *_log(lambda: cbb.op_join(scene_var, "_DIALOGUE_FINISHED")),
                                                            cbb.broadcast(ctx.broadcasts["DIALOGUE_COMPLETE"]),
                                                        ],
                                                    )
                                                ],
                                            )
                                        ],
                                    )
                                ]
                                if (home_vars is not None and home_bcasts is not None)
                                else [
                                    cbb.set_variable(vo_vars["activeDialogueScene"], ""),
                                    *_log(lambda: cbb.op_join(scene_var, "_DIALOGUE_FINISHED")),
                                    cbb.broadcast(ctx.broadcasts["DIALOGUE_COMPLETE"]),
                                ]
                            ),
                        ],
                    )
                ],
            ),
        ]
    else:
        completion_blocks = [
            cbb.set_variable(ctx.vars["dialogueActive"], 0),
            cbb.broadcast(ctx.broadcasts["DIALOGUE_COMPLETE"]),
        ]

    # Automatic progression loop (runs asynchronously via broadcast, never inside broadcast_and_wait)
    cbb.add_script(
        [
            cbb.when_broadcast_received(start_auto_bcast),
            cbb.set_variable(vo_vars["dialogueCancelled"], 0),
            *start_guard_blocks,
            cbb.repeat_until(
                cbb.op_or(cbb.equals(active_var, 0), cbb.equals(cancel_var, 1)),
                [
                    cbb.set_variable(vo_vars["dialogueSpeaker"], cbb.item_of_list(ctx.dialogue_speakers, idx_var)),
                    cbb.set_variable(vo_vars["dialogueAudioId"], cbb.item_of_list(audio_ids_list, idx_var)),
                    cbb.set_variable(vo_vars["dialoguePlaying"], 1),
                    *_log(lambda: cbb.op_join("LINE_START:", var_reporter(vo_vars["dialogueAudioId"]))),
                    cbb.broadcast_and_wait(ctx.broadcasts["SHOW_DIALOGUE"]),
                    cbb.set_variable(vo_vars["dialoguePlaying"], 0),
                    *_log(lambda: cbb.op_join("LINE_DONE:", var_reporter(vo_vars["dialogueAudioId"]))),
                    cbb.if_then(
                        cbb.equals(cancel_var, 0),
                        [
                            cbb.wait(0.35),
                            cbb.change_variable(ctx.vars["dialogueIndex"], 1),
                            cbb.if_else(
                                cbb.op_and(
                                    cbb.op_not(cbb.gt(idx_var, cbb.length_of_list(ctx.dialogue_scenes))),
                                    cbb.equals(cbb.item_of_list(ctx.dialogue_scenes, idx_var), scene_var),
                                ),
                                [],
                                completion_blocks,
                            ),
                        ],
                    ),
                ],
            ),
        ],
        x=2020,
        y=480,
    )


def build_voiced_speaker_handlers(
    ctx: GameContext,
    anim_vars: dict[str, VarRef],
    vo_vars: dict[str, VarRef],
    *,
    dialogue_lines: tuple[DialogueLine, ...] = SCHOOL_DIALOGUE_LINES,
    handzoom_tag: str = "HANDZOOM",
    classroom_tag: str = "CLASSROOM",
    labby_tag: str = "LABBYCONCLUDE",
    enhanced_handzoom_reactions: bool = False,
    enhanced_classroom_reactions: bool = False,
    enhanced_home_reactions: bool = False,
) -> None:
    """Attach voiced SHOW_DIALOGUE handlers and mute-volume watchers to every speaking sprite."""
    idx_var = var_reporter(ctx.vars["dialogueIndex"])
    audio_id_var = var_reporter(vo_vars["dialogueAudioId"])
    scene_var = var_reporter(ctx.vars["currentScene"])
    muted_var = var_reporter(ctx.vars["audioMuted"])

    story_entries = get_story_dialogue_entries(
        dialogue_lines,
        handzoom_tag=handzoom_tag,
        classroom_tag=classroom_tag,
        labby_tag=labby_tag,
    )

    def entries_for(sprite_speaker: str) -> list[Any]:
        return [e for e in story_entries if e.speaker == sprite_speaker]

    speaker_configs = [
        (SPRITE_AARAV, (SPEAKER_AARAV,), "Aarav"),
        (SPRITE_MOTHER, (SPEAKER_MOTHER,), "Mother"),
        (SPRITE_TEACHER, (SPEAKER_TEACHER,), "Teacher"),
        (SPRITE_GERM_1, (SPEAKER_GERM, SPEAKER_GERM_1), "Germ1"),
        (SPRITE_GERM_2, (SPEAKER_GERM_2,), "Germ2"),
        ("Classmate1", (SPEAKER_STUDENTS,), "Students"),
        *([(SPRITE_LABBY, (SPEAKER_LABBY,), "Labby")] if enhanced_home_reactions else []),
    ]

    for sprite_name, speaker_tags, manifest_speaker in speaker_configs:
        sprite = ctx.sprites[sprite_name]
        sbb = BlockBuilder(sprite, ctx.project.ids)

        # Continuous mute-volume sync so muting silences audio without skipping subtitle timing
        sbb.add_script(
            [
                sbb.when_flag_clicked(),
                sbb.forever(
                    [
                        sbb.if_else(
                            sbb.equals(muted_var, 1),
                            [sbb.set_volume_to(0)],
                            [sbb.set_volume_to(100)],
                        ),
                        sbb.wait(0.08),
                    ]
                ),
            ],
            x=1220,
            y=60,
        )

        # Match speaker tag
        cond = sbb.equals(sbb.item_of_list(ctx.dialogue_speakers, idx_var), speaker_tags[0])
        for extra_tag in speaker_tags[1:]:
            cond = sbb.op_or(cond, sbb.equals(sbb.item_of_list(ctx.dialogue_speakers, idx_var), extra_tag))

        # Play matching VO_* sound until done
        vo_dispatch: list[BlockNode] = [
            sbb.if_then(
                sbb.equals(audio_id_var, entry.dialogue_id),
                [sbb.play_sound_until_done(entry.dialogue_id)],
            )
            for entry in entries_for(manifest_speaker)
        ]

        start_talk_blocks: list[BlockNode] = []
        end_talk_blocks: list[BlockNode] = [sbb.say("")]
        other_speaker_blocks: list[BlockNode] = [sbb.say("")]
        if sprite_name == SPRITE_LABBY and enhanced_home_reactions:
            start_talk_blocks.append(
                sbb.if_else(
                    sbb.equals(audio_id_var, "VO_LABBY_LABBYCONCLUDE_001"),
                    [sbb.switch_costume_to("labby_congratulating")],
                    [sbb.switch_costume_to("labby_talking_2")],
                )
            )
            end_talk_blocks.append(sbb.switch_costume_to("labby_idle"))
        if sprite_name in anim_vars:
            anim_v = anim_vars[sprite_name]
            if sprite_name == SPRITE_AARAV:
                classroom_start = (
                    [
                        sbb.set_variable(anim_v, "waking"),
                        sbb.if_else(
                            sbb.equals(audio_id_var, "VO_AARAV_CLASSROOM_V3_004"),
                            [sbb.switch_costume_to("aarav_school_thinking")],
                            [
                                sbb.if_else(
                                    sbb.equals(audio_id_var, "VO_AARAV_CLASSROOM_V3_007"),
                                    [sbb.switch_costume_to("aarav_school_raising_hand")],
                                    [
                                        sbb.if_else(
                                            sbb.equals(audio_id_var, "VO_AARAV_CLASSROOM_V3_013"),
                                            [sbb.switch_costume_to("aarav_school_excited")],
                                            [sbb.switch_costume_to("aarav_school_seated_talking_1")],
                                        )
                                    ],
                                )
                            ],
                        ),
                    ]
                    if enhanced_classroom_reactions
                    else [sbb.set_variable(anim_v, "waking"), sbb.switch_costume_to("aarav_school_seated_talking_1")]
                )
                start_talk_blocks.append(
                    sbb.if_else(
                        sbb.op_or(sbb.equals(scene_var, "BG_Classroom"), sbb.equals(scene_var, "BG_Classroom_Return")),
                        classroom_start,
                        [
                            sbb.if_else(
                                sbb.op_or(sbb.equals(scene_var, "BG_Breakfast"), sbb.equals(scene_var, "BG_Breakfast_Return")),
                                [sbb.set_variable(anim_v, "waking"), sbb.switch_costume_to("aarav_seated_idle")],
                                [
                                    sbb.if_else(
                                        sbb.equals(scene_var, "BG_ReturnHome"),
                                        [sbb.set_variable(anim_v, "waking"), sbb.switch_costume_to("aarav_school_talking_1")],
                                        [
                                            sbb.if_else(
                                                sbb.equals(scene_var, "BG_HomeEvening"),
                                                [
                                                    sbb.set_variable(anim_v, "waking"),
                                                    sbb.if_else(
                                                        sbb.equals(audio_id_var, "VO_AARAV_HOMEEVENING_015"),
                                                        [sbb.switch_costume_to("aarav_home_excited")],
                                                        [sbb.switch_costume_to("aarav_home_seated_talking_1")],
                                                    ),
                                                ],
                                                [sbb.set_variable(anim_v, "talk")],
                                            )
                                        ],
                                    )
                                ]
                                if enhanced_home_reactions
                                else [sbb.set_variable(anim_v, "talk")],
                            )
                        ],
                    )
                )
                handzoom_end = (
                    [
                        sbb.if_else(
                            sbb.op_or(
                                sbb.equals(audio_id_var, "VO_AARAV_HANDZOOM_V2_003"),
                                sbb.equals(audio_id_var, "VO_AARAV_HANDZOOM_V2_006"),
                            ),
                            [sbb.set_variable(anim_v, "surprised")],
                            [
                                sbb.if_else(
                                    sbb.equals(audio_id_var, "VO_AARAV_HANDZOOM_V2_011"),
                                    [sbb.set_variable(anim_v, "happy")],
                                    [sbb.set_variable(anim_v, "idle")],
                                )
                            ],
                        )
                    ]
                    if enhanced_handzoom_reactions
                    else [sbb.set_variable(anim_v, "idle")]
                )
                end_talk_blocks.append(
                    sbb.if_else(
                        sbb.equals(scene_var, "BG_Bathroom"),
                        [sbb.set_variable(anim_v, "surprised")],
                        [
                            sbb.if_else(
                                sbb.op_or(sbb.equals(scene_var, "BG_Classroom"), sbb.equals(scene_var, "BG_Classroom_Return")),
                                [sbb.set_variable(anim_v, "waking"), sbb.switch_costume_to("aarav_school_seated")],
                                [
                                    sbb.if_else(
                                        sbb.equals(scene_var, "BG_HandZoom"),
                                        handzoom_end,
                                        [
                                            sbb.if_else(
                                                sbb.equals(scene_var, "BG_ReturnHome"),
                                                [sbb.set_variable(anim_v, "waking"), sbb.switch_costume_to("aarav_school_happy")],
                                                [
                                                    sbb.if_else(
                                                        sbb.equals(scene_var, "BG_HomeEvening"),
                                                        [sbb.set_variable(anim_v, "waking"), sbb.switch_costume_to("aarav_home_sitting")],
                                                        [
                                                            sbb.if_else(
                                                                sbb.equals(scene_var, "BG_LabbyConclude"),
                                                                [sbb.set_variable(anim_v, "waking"), sbb.switch_costume_to("aarav_home_thumbs_up")],
                                                                [sbb.set_variable(anim_v, "idle")],
                                                            )
                                                        ],
                                                    )
                                                ],
                                            )
                                        ]
                                        if enhanced_home_reactions
                                        else [sbb.set_variable(anim_v, "idle")],
                                    )
                                ],
                            )
                        ],
                    )
                )
            elif enhanced_handzoom_reactions and sprite_name == SPRITE_GERM_1:
                start_talk_blocks.append(
                    sbb.if_else(
                        sbb.op_or(
                            sbb.equals(audio_id_var, "VO_GERM1_HANDZOOM_V2_001"),
                            sbb.equals(audio_id_var, "VO_GERM1_HANDZOOM_V2_007"),
                        ),
                        [sbb.set_variable(anim_v, "laugh")],
                        [sbb.set_variable(anim_v, "talk")],
                    )
                )
                end_talk_blocks.append(sbb.set_variable(anim_v, "idle"))
                other_speaker_blocks.append(
                    sbb.if_then(
                        sbb.equals(scene_var, "BG_HandZoom"),
                        [
                            sbb.if_else(
                                sbb.equals(audio_id_var, "VO_AARAV_HANDZOOM_V2_008"),
                                [sbb.set_variable(anim_v, "surprised")],
                                [sbb.set_variable(anim_v, "idle")],
                            )
                        ],
                    )
                )
            elif enhanced_handzoom_reactions and sprite_name == SPRITE_GERM_2:
                start_talk_blocks.append(
                    sbb.if_else(
                        sbb.equals(audio_id_var, "VO_GERM2_HANDZOOM_V2_002"),
                        [sbb.set_variable(anim_v, "laugh")],
                        [sbb.set_variable(anim_v, "talk")],
                    )
                )
                end_talk_blocks.append(
                    sbb.if_else(
                        sbb.equals(audio_id_var, "VO_GERM2_HANDZOOM_V2_010"),
                        [sbb.set_variable(anim_v, "surprised")],
                        [sbb.set_variable(anim_v, "idle")],
                    )
                )
                other_speaker_blocks.append(
                    sbb.if_then(
                        sbb.equals(scene_var, "BG_HandZoom"),
                        [
                            sbb.if_else(
                                sbb.equals(audio_id_var, "VO_MOTHER_HANDZOOM_V2_009"),
                                [sbb.set_variable(anim_v, "surprised")],
                                [sbb.set_variable(anim_v, "idle")],
                            )
                        ],
                    )
                )
            elif enhanced_classroom_reactions and sprite_name == SPRITE_TEACHER:
                if "UPDATE_BLACKBOARD_DETECTIVES" in ctx.broadcasts:
                    start_talk_blocks.append(
                        sbb.if_then(
                            sbb.equals(audio_id_var, "VO_TEACHER_CLASSROOM_V3_009"),
                            [sbb.broadcast(ctx.broadcasts["UPDATE_BLACKBOARD_DETECTIVES"])],
                        )
                    )
                start_talk_blocks.append(sbb.set_variable(anim_v, "talk"))
                end_talk_blocks.append(
                    sbb.if_else(
                        sbb.equals(audio_id_var, "VO_TEACHER_CLASSROOM_V3_014"),
                        [sbb.set_variable(anim_v, "waving")],
                        [sbb.set_variable(anim_v, "idle")],
                    )
                )
            elif enhanced_home_reactions and sprite_name == SPRITE_MOTHER:
                start_talk_blocks.append(
                    sbb.if_else(
                        sbb.equals(scene_var, "BG_HomeEvening"),
                        [sbb.set_variable(anim_v, "waking"), sbb.switch_costume_to("mother_explaining")],
                        [sbb.set_variable(anim_v, "talk")],
                    )
                )
                end_talk_blocks.append(
                    sbb.if_else(
                        sbb.equals(scene_var, "BG_HomeEvening"),
                        [sbb.set_variable(anim_v, "waking"), sbb.switch_costume_to("mother_proud")],
                        [sbb.set_variable(anim_v, "idle")],
                    )
                )
            else:
                start_talk_blocks.append(sbb.set_variable(anim_v, "talk"))
                end_talk_blocks.append(sbb.set_variable(anim_v, "idle"))

        sbb.add_script(
            [
                sbb.when_broadcast_received(ctx.broadcasts["SHOW_DIALOGUE"]),
                sbb.if_else(
                    cond,
                    [
                        *start_talk_blocks,
                        sbb.say(sbb.item_of_list(ctx.dialogue_texts, idx_var)),
                        *vo_dispatch,
                        *end_talk_blocks,
                    ],
                    other_speaker_blocks,
                ),
            ],
            x=1220,
            y=340,
        )


def build_voiced_ui_and_skip_controls(
    ctx: GameContext,
    vo_vars: dict[str, VarRef],
) -> None:
    """Hide NextButton during automatic dialogue and wire optional SkipDialogueButton."""
    active_var = var_reporter(ctx.vars["dialogueActive"])
    playing_var = var_reporter(vo_vars["dialoguePlaying"])

    # Explicitly keep NextButton hidden during automatic voiced dialogue
    nbb = BlockBuilder(ctx.sprites[SPRITE_NEXT_BUTTON], ctx.project.ids)
    for b_obj, y_off in (
        (ctx.broadcasts["RESET_GAME"], 60),
        (ctx.broadcasts["SCENE_ENTER"], 180),
        (ctx.broadcasts["SHOW_DIALOGUE"], 300),
        (ctx.broadcasts["DIALOGUE_COMPLETE"], 420),
    ):
        nbb.add_script([nbb.when_broadcast_received(b_obj), nbb.hide()], x=60, y=y_off)

    # Optional SkipDialogueButton
    sk_bb = BlockBuilder(ctx.sprites["SkipDialogueButton"], ctx.project.ids)
    for b_obj, y_off in (
        (ctx.broadcasts["RESET_GAME"], 60),
        (ctx.broadcasts["SCENE_EXIT"], 160),
        (ctx.broadcasts["DIALOGUE_COMPLETE"], 260),
    ):
        sk_bb.add_script([sk_bb.when_broadcast_received(b_obj), sk_bb.hide()], x=60, y=y_off)

    sk_bb.add_script(
        [
            sk_bb.when_broadcast_received(ctx.broadcasts["SHOW_DIALOGUE"]),
            sk_bb.if_then(
                sk_bb.equals(active_var, 1),
                [sk_bb.go_to_xy(176, -152), sk_bb.go_to_front_back("front"), sk_bb.show()],
            ),
        ],
        x=60,
        y=360,
    )
    sk_bb.add_script(
        [
            sk_bb.when_sprite_clicked(),
            sk_bb.if_then(
                sk_bb.equals(playing_var, 1),
                [
                    sk_bb.set_variable(vo_vars["dialoguePlaying"], 0),
                    sk_bb.stop_all_sounds(),
                ],
            ),
        ],
        x=60,
        y=540,
    )
