"""Native Scratch 3 block, input, field, shadow, and script-stack builders."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from src.scratch.ids import IdRegistry
from src.scratch.project import BroadcastRef, ListRef, Target, VarRef


@dataclass(frozen=True)
class BlockNode:
    """Handle to a block created inside a Target's blocks dictionary."""

    id: str


@dataclass(frozen=True)
class ShadowMenuSpec:
    """Specification for an embedded shadow menu block (e.g., looks_costume)."""

    opcode: str
    fields: dict[str, list[Any]]


def num_input(value: int | float | str) -> list[Any]:
    """Return a Scratch number primitive input with default shadow: [1, [4, str(value)]]."""
    return [1, [4, str(value)]]


def text_input(value: str) -> list[Any]:
    """Return a Scratch text primitive input with default shadow: [1, [10, value]]."""
    return [1, [10, str(value)]]


def var_reporter(var_ref: VarRef) -> list[Any]:
    """Return a variable reporter input with obscured text shadow: [3, [12, name, id], [10, '']]."""
    return [3, [12, var_ref.name, var_ref.id], [10, ""]]


def list_reporter(list_ref: ListRef) -> list[Any]:
    """Return a list reporter input with obscured text shadow: [3, [13, name, id], [10, '']]."""
    return [3, [13, list_ref.name, list_ref.id], [10, ""]]


def bcast_input(bcast_ref: BroadcastRef) -> list[Any]:
    """Return a broadcast dropdown input: [1, [11, name, id]]."""
    return [1, [11, bcast_ref.name, bcast_ref.id]]


class BlockBuilder:
    """Constructs valid, connected Scratch 3 blocks on a Target."""

    def __init__(self, target: Target, ids: IdRegistry) -> None:
        self.target = target
        self.ids = ids

    def _create_block(
        self,
        opcode: str,
        *,
        inputs: dict[str, Any] | None = None,
        fields: dict[str, list[Any]] | None = None,
        shadow: bool = False,
        top_level: bool = False,
        x: int | float | None = None,
        y: int | float | None = None,
    ) -> BlockNode:
        """Create a block in target.blocks and wire any nested child BlockNodes."""
        block_id = self.ids.next_id("blk")
        resolved_inputs: dict[str, Any] = {}

        if inputs:
            for key, spec in inputs.items():
                resolved_inputs[key] = self._resolve_input(block_id, spec)

        block_dict: dict[str, Any] = {
            "opcode": opcode,
            "next": None,
            "parent": None,
            "inputs": resolved_inputs,
            "fields": dict(fields) if fields else {},
            "shadow": shadow,
            "topLevel": top_level,
        }
        if top_level:
            block_dict["x"] = 0 if x is None else x
            block_dict["y"] = 0 if y is None else y

        self.target.blocks[block_id] = block_dict
        return BlockNode(id=block_id)

    def _resolve_input(self, parent_id: str, spec: Any) -> Any:
        """Convert BlockNode, ShadowMenuSpec, or tuple specs into Scratch input arrays."""
        if isinstance(spec, BlockNode):
            if self.target.blocks[spec.id]["parent"] is not None:
                raise ValueError(f"BlockNode {spec.id!r} already has a parent; do not reuse a BlockNode.")
            self.target.blocks[spec.id]["parent"] = parent_id
            self.target.blocks[spec.id]["topLevel"] = False
            return [3, spec.id, [10, ""]]

        if isinstance(spec, ShadowMenuSpec):
            menu_node = self._create_block(
                spec.opcode,
                fields=spec.fields,
                shadow=True,
                top_level=False,
            )
            self.target.blocks[menu_node.id]["parent"] = parent_id
            return [1, menu_node.id]

        if isinstance(spec, list) and len(spec) >= 2 and isinstance(spec[1], BlockNode):
            shadow_flag = spec[0]
            child_node: BlockNode = spec[1]
            if self.target.blocks[child_node.id]["parent"] is not None:
                raise ValueError(
                    f"BlockNode {child_node.id!r} already has a parent; do not reuse a BlockNode."
                )
            self.target.blocks[child_node.id]["parent"] = parent_id
            self.target.blocks[child_node.id]["topLevel"] = False
            if len(spec) == 3:
                return [shadow_flag, child_node.id, spec[2]]
            return [shadow_flag, child_node.id]

        return spec

    def add_script(self, blocks: list[BlockNode], *, x: int = 80, y: int = 80) -> BlockNode:
        """Chain a sequence of BlockNodes into a top-level Scratch script at (x, y)."""
        if not blocks:
            raise ValueError("Cannot add an empty script.")

        head = blocks[0]
        head_dict = self.target.blocks[head.id]
        head_dict["topLevel"] = True
        head_dict["parent"] = None
        head_dict["x"] = x
        head_dict["y"] = y

        self._chain_blocks(blocks)
        return head

    def _chain_blocks(self, blocks: list[BlockNode]) -> None:
        """Link a non-empty list of BlockNodes sequentially via next/parent pointers."""
        for i in range(len(blocks) - 1):
            curr_id = blocks[i].id
            next_id = blocks[i + 1].id
            self.target.blocks[curr_id]["next"] = next_id
            self.target.blocks[next_id]["parent"] = curr_id
            self.target.blocks[next_id]["topLevel"] = False

    def _attach_substack(self, parent_node: BlockNode, key: str, substack: list[BlockNode]) -> None:
        """Chain substack blocks and attach the first block under parent_node.inputs[key]."""
        if not substack:
            return
        self._chain_blocks(substack)
        first_id = substack[0].id
        self.target.blocks[first_id]["parent"] = parent_node.id
        self.target.blocks[first_id]["topLevel"] = False
        self.target.blocks[parent_node.id]["inputs"][key] = [2, first_id]

    # --- Event Hat & Broadcast Blocks ---

    def when_flag_clicked(self) -> BlockNode:
        """Create an `event_whenflagclicked` hat block."""
        return self._create_block("event_whenflagclicked")

    def when_sprite_clicked(self) -> BlockNode:
        """Create an `event_whenthisspriteclicked` hat block."""
        return self._create_block("event_whenthisspriteclicked")

    def when_broadcast_received(self, bcast_ref: BroadcastRef) -> BlockNode:
        """Create an `event_whenbroadcastreceived` hat block."""
        return self._create_block(
            "event_whenbroadcastreceived",
            fields={"BROADCAST_OPTION": [bcast_ref.name, bcast_ref.id]},
        )

    def broadcast(self, bcast_ref: BroadcastRef) -> BlockNode:
        """Create an `event_broadcast` stack block."""
        return self._create_block(
            "event_broadcast",
            inputs={"BROADCAST_INPUT": bcast_input(bcast_ref)},
        )

    def broadcast_and_wait(self, bcast_ref: BroadcastRef) -> BlockNode:
        """Create an `event_broadcastandwait` stack block."""
        return self._create_block(
            "event_broadcastandwait",
            inputs={"BROADCAST_INPUT": bcast_input(bcast_ref)},
        )

    # --- Looks Blocks ---

    def say(self, message: str | BlockNode | list[Any]) -> BlockNode:
        """Create a `looks_say` block."""
        msg_input = message if isinstance(message, (BlockNode, list)) else text_input(message)
        return self._create_block("looks_say", inputs={"MESSAGE": msg_input})

    def say_for_secs(
        self,
        message: str | BlockNode | list[Any],
        secs: int | float | BlockNode | list[Any],
    ) -> BlockNode:
        """Create a `looks_sayforsecs` block."""
        msg_input = message if isinstance(message, (BlockNode, list)) else text_input(message)
        secs_input = secs if isinstance(secs, (BlockNode, list)) else num_input(secs)
        return self._create_block(
            "looks_sayforsecs",
            inputs={"MESSAGE": msg_input, "SECS": secs_input},
        )

    def show(self) -> BlockNode:
        """Create a `looks_show` block."""
        return self._create_block("looks_show")

    def hide(self) -> BlockNode:
        """Create a `looks_hide` block."""
        return self._create_block("looks_hide")

    def switch_costume_to(self, costume_name: str) -> BlockNode:
        """Create a `looks_switchcostumeto` block with a `looks_costume` shadow menu."""
        return self._create_block(
            "looks_switchcostumeto",
            inputs={
                "COSTUME": ShadowMenuSpec(
                    opcode="looks_costume",
                    fields={"COSTUME": [costume_name, None]},
                )
            },
        )

    def switch_backdrop_to(self, backdrop_name: str) -> BlockNode:
        """Create a `looks_switchbackdropto` block with a `looks_backdrops` shadow menu."""
        return self._create_block(
            "looks_switchbackdropto",
            inputs={
                "BACKDROP": ShadowMenuSpec(
                    opcode="looks_backdrops",
                    fields={"BACKDROP": [backdrop_name, None]},
                )
            },
        )

    # --- Motion Blocks ---

    def go_to_xy(self, x: int | float | BlockNode, y: int | float | BlockNode) -> BlockNode:
        """Create a `motion_gotoxy` block."""
        x_in = x if isinstance(x, (BlockNode, list)) else num_input(x)
        y_in = y if isinstance(y, (BlockNode, list)) else num_input(y)
        return self._create_block("motion_gotoxy", inputs={"X": x_in, "Y": y_in})

    # --- Data (Variables & Lists) Blocks ---

    def set_variable(self, var_ref: VarRef, value: Any) -> BlockNode:
        """Create a `data_setvariableto` block."""
        val_input = value if isinstance(value, (BlockNode, list)) else text_input(str(value))
        return self._create_block(
            "data_setvariableto",
            inputs={"VALUE": val_input},
            fields={"VARIABLE": [var_ref.name, var_ref.id]},
        )

    def change_variable(self, var_ref: VarRef, delta: int | float | BlockNode) -> BlockNode:
        """Create a `data_changevariableby` block."""
        delta_input = delta if isinstance(delta, (BlockNode, list)) else num_input(delta)
        return self._create_block(
            "data_changevariableby",
            inputs={"VALUE": delta_input},
            fields={"VARIABLE": [var_ref.name, var_ref.id]},
        )

    def hide_variable(self, var_ref: VarRef) -> BlockNode:
        """Create a `data_hidevariable` block to hide a variable monitor on Stage."""
        return self._create_block(
            "data_hidevariable",
            fields={"VARIABLE": [var_ref.name, var_ref.id]},
        )

    def item_of_list(self, list_ref: ListRef, index: int | BlockNode | list[Any]) -> BlockNode:
        """Create a `data_itemoflist` reporter block."""
        idx_input = index if isinstance(index, (BlockNode, list)) else num_input(index)
        return self._create_block(
            "data_itemoflist",
            inputs={"INDEX": idx_input},
            fields={"LIST": [list_ref.name, list_ref.id]},
        )

    def add_to_list(self, list_ref: ListRef, item: str | int | float | BlockNode | list[Any]) -> BlockNode:
        """Create a `data_addtolist` statement block."""
        item_in = item if isinstance(item, (BlockNode, list)) else text_input(item)
        return self._create_block(
            "data_addtolist",
            inputs={"ITEM": item_in},
            fields={"LIST": [list_ref.name, list_ref.id]},
        )

    def delete_all_of_list(self, list_ref: ListRef) -> BlockNode:
        """Create a `data_deletealloflist` statement block."""
        return self._create_block(
            "data_deletealloflist",
            fields={"LIST": [list_ref.name, list_ref.id]},
        )

    def length_of_list(self, list_ref: ListRef) -> BlockNode:
        """Create a `data_lengthoflist` reporter block."""
        return self._create_block(
            "data_lengthoflist",
            fields={"LIST": [list_ref.name, list_ref.id]},
        )

    # --- Control Blocks ---

    def wait(self, secs: int | float | BlockNode) -> BlockNode:
        """Create a `control_wait` block."""
        dur_input = secs if isinstance(secs, (BlockNode, list)) else num_input(secs)
        return self._create_block("control_wait", inputs={"DURATION": dur_input})

    def if_then(self, condition: BlockNode | None, substack: list[BlockNode]) -> BlockNode:
        """Create a `control_if` C-block."""
        inputs: dict[str, Any] = {}
        if condition is not None:
            inputs["CONDITION"] = [2, condition]
        node = self._create_block("control_if", inputs=inputs)
        self._attach_substack(node, "SUBSTACK", substack)
        return node

    def if_else(
        self,
        condition: BlockNode | None,
        substack_true: list[BlockNode],
        substack_false: list[BlockNode],
    ) -> BlockNode:
        """Create a `control_if_else` C-block."""
        inputs: dict[str, Any] = {}
        if condition is not None:
            inputs["CONDITION"] = [2, condition]
        node = self._create_block("control_if_else", inputs=inputs)
        self._attach_substack(node, "SUBSTACK", substack_true)
        self._attach_substack(node, "SUBSTACK2", substack_false)
        return node

    def repeat(self, times: int | BlockNode, substack: list[BlockNode]) -> BlockNode:
        """Create a `control_repeat` C-block."""
        times_input = times if isinstance(times, (BlockNode, list)) else num_input(times)
        node = self._create_block("control_repeat", inputs={"TIMES": times_input})
        self._attach_substack(node, "SUBSTACK", substack)
        return node

    def repeat_until(self, condition: BlockNode | None, substack: list[BlockNode]) -> BlockNode:
        """Create a `control_repeat_until` C-block."""
        inputs: dict[str, Any] = {}
        if condition is not None:
            inputs["CONDITION"] = [2, condition]
        node = self._create_block("control_repeat_until", inputs=inputs)
        self._attach_substack(node, "SUBSTACK", substack)
        return node

    # --- Operator Blocks ---

    def _binary_op(self, opcode: str, key1: str, val1: Any, key2: str, val2: Any) -> BlockNode:
        in1 = val1 if isinstance(val1, (BlockNode, list)) else text_input(str(val1))
        in2 = val2 if isinstance(val2, (BlockNode, list)) else text_input(str(val2))
        return self._create_block(opcode, inputs={key1: in1, key2: in2})

    def join(self, string1: Any, string2: Any) -> BlockNode:
        """Create an `operator_join` reporter block."""
        return self._binary_op("operator_join", "STRING1", string1, "STRING2", string2)

    def equals(self, operand1: Any, operand2: Any) -> BlockNode:
        """Create an `operator_equals` boolean block."""
        return self._binary_op("operator_equals", "OPERAND1", operand1, "OPERAND2", operand2)

    def gt(self, operand1: Any, operand2: Any) -> BlockNode:
        """Create an `operator_gt` boolean block."""
        return self._binary_op("operator_gt", "OPERAND1", operand1, "OPERAND2", operand2)

    def lt(self, operand1: Any, operand2: Any) -> BlockNode:
        """Create an `operator_lt` boolean block."""
        return self._binary_op("operator_lt", "OPERAND1", operand1, "OPERAND2", operand2)

    def op_and(self, operand1: BlockNode, operand2: BlockNode) -> BlockNode:
        """Create an `operator_and` boolean block."""
        return self._create_block(
            "operator_and",
            inputs={"OPERAND1": [2, operand1], "OPERAND2": [2, operand2]},
        )

    def op_or(self, operand1: BlockNode, operand2: BlockNode) -> BlockNode:
        """Create an `operator_or` boolean block."""
        return self._create_block(
            "operator_or",
            inputs={"OPERAND1": [2, operand1], "OPERAND2": [2, operand2]},
        )

    def op_not(self, operand: BlockNode) -> BlockNode:
        """Create an `operator_not` boolean block."""
        return self._create_block("operator_not", inputs={"OPERAND": [2, operand]})

    def op_join(
        self,
        string1: str | BlockNode | list[Any],
        string2: str | BlockNode | list[Any],
    ) -> BlockNode:
        """Create an `operator_join` reporter block."""
        s1 = string1 if isinstance(string1, (BlockNode, list)) else text_input(string1)
        s2 = string2 if isinstance(string2, (BlockNode, list)) else text_input(string2)
        return self._create_block("operator_join", inputs={"STRING1": s1, "STRING2": s2})

    # --- Additional Motion, Looks, Control, Sensing & Sound Blocks ---

    def glide_secs_to_xy(
        self,
        secs: int | float | BlockNode | list[Any],
        x: int | float | BlockNode | list[Any],
        y: int | float | BlockNode | list[Any],
    ) -> BlockNode:
        """Create a `motion_glidesecstoxy` block."""
        s_in = secs if isinstance(secs, (BlockNode, list)) else num_input(secs)
        x_in = x if isinstance(x, (BlockNode, list)) else num_input(x)
        y_in = y if isinstance(y, (BlockNode, list)) else num_input(y)
        return self._create_block("motion_glidesecstoxy", inputs={"SECS": s_in, "X": x_in, "Y": y_in})

    def change_x_by(self, dx: int | float | BlockNode | list[Any]) -> BlockNode:
        """Create a `motion_changexby` block."""
        dx_in = dx if isinstance(dx, (BlockNode, list)) else num_input(dx)
        return self._create_block("motion_changexby", inputs={"DX": dx_in})

    def change_y_by(self, dy: int | float | BlockNode | list[Any]) -> BlockNode:
        """Create a `motion_changeyby` block."""
        dy_in = dy if isinstance(dy, (BlockNode, list)) else num_input(dy)
        return self._create_block("motion_changeyby", inputs={"DY": dy_in})

    def set_size_to(self, size: int | float | BlockNode | list[Any]) -> BlockNode:
        """Create a `looks_setsizeto` block."""
        sz_in = size if isinstance(size, (BlockNode, list)) else num_input(size)
        return self._create_block("looks_setsizeto", inputs={"SIZE": sz_in})

    def change_size_by(self, delta: int | float | BlockNode | list[Any]) -> BlockNode:
        """Create a `looks_changesizeby` block."""
        d_in = delta if isinstance(delta, (BlockNode, list)) else num_input(delta)
        return self._create_block("looks_changesizeby", inputs={"CHANGE": d_in})

    def set_effect_to(self, effect: str, value: int | float | BlockNode | list[Any]) -> BlockNode:
        """Create a `looks_seteffectto` block (e.g., GHOST)."""
        v_in = value if isinstance(value, (BlockNode, list)) else num_input(value)
        return self._create_block(
            "looks_seteffectto",
            inputs={"VALUE": v_in},
            fields={"EFFECT": [effect, None]},
        )

    def go_to_front_back(self, front_back: str = "front") -> BlockNode:
        """Create a `looks_gotofrontback` block ('front' or 'back')."""
        return self._create_block("looks_gotofrontback", fields={"FRONT_BACK": [front_back, None]})

    def forever(self, substack: list[BlockNode]) -> BlockNode:
        """Create a `control_forever` C-block."""
        node = self._create_block("control_forever")
        self._attach_substack(node, "SUBSTACK", substack)
        return node

    def touching_mouse(self) -> BlockNode:
        """Create a `sensing_touchingobject` boolean block for `_mouse_`."""
        return self.touching_object("_mouse_")

    def touching_object(self, target_name: str) -> BlockNode:
        """Create a `sensing_touchingobject` boolean block for a sprite or `_mouse_`."""
        return self._create_block(
            "sensing_touchingobject",
            inputs={
                "TOUCHINGOBJECTMENU": ShadowMenuSpec(
                    opcode="sensing_touchingobjectmenu",
                    fields={"TOUCHINGOBJECTMENU": [target_name, None]},
                )
            },
        )

    def mouse_down(self) -> BlockNode:
        """Create a `sensing_mousedown` boolean block."""
        return self._create_block("sensing_mousedown")

    def mouse_x(self) -> BlockNode:
        """Create a `sensing_mousex` reporter block."""
        return self._create_block("sensing_mousex")

    def mouse_y(self) -> BlockNode:
        """Create a `sensing_mousey` reporter block."""
        return self._create_block("sensing_mousey")

    def point_in_direction(self, direction: int | float | BlockNode | list[Any]) -> BlockNode:
        """Create a `motion_pointindirection` block."""
        d_in = direction if isinstance(direction, (BlockNode, list)) else num_input(direction)
        return self._create_block("motion_pointindirection", inputs={"DIRECTION": d_in})

    def play_sound(self, sound_name: str) -> BlockNode:
        """Create a `sound_play` block with a `sound_sounds_menu` shadow."""
        return self._create_block(
            "sound_play",
            inputs={
                "SOUND_MENU": ShadowMenuSpec(
                    opcode="sound_sounds_menu",
                    fields={"SOUND_MENU": [sound_name, None]},
                )
            },
        )

    def play_sound_until_done(self, sound_name: str) -> BlockNode:
        """Create a `sound_playuntildone` block with a `sound_sounds_menu` shadow."""
        return self._create_block(
            "sound_playuntildone",
            inputs={
                "SOUND_MENU": ShadowMenuSpec(
                    opcode="sound_sounds_menu",
                    fields={"SOUND_MENU": [sound_name, None]},
                )
            },
        )

    def stop_all_sounds(self) -> BlockNode:
        """Create a `sound_stopallsounds` block."""
        return self._create_block("sound_stopallsounds")

    def set_volume_to(self, volume: int | float | BlockNode | list[Any]) -> BlockNode:
        """Create a `sound_setvolumeto` block."""
        v_in = volume if isinstance(volume, (BlockNode, list)) else num_input(volume)
        return self._create_block("sound_setvolumeto", inputs={"VOLUME": v_in})

    def change_volume_by(self, delta: int | float | BlockNode | list[Any]) -> BlockNode:
        """Create a `sound_changevolumeby` block."""
        d_in = delta if isinstance(delta, (BlockNode, list)) else num_input(delta)
        return self._create_block("sound_changevolumeby", inputs={"VOLUME": d_in})
