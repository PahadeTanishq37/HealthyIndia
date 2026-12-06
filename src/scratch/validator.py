"""Structural, referential, and asset integrity validation for Scratch 3 projects and .sb3 archives."""

from __future__ import annotations

import hashlib
import json
import zipfile
from pathlib import Path
from typing import Any


class ScratchValidationError(ValueError):
    """Raised when a Scratch 3 project or .sb3 archive fails validation."""


def validate_project_dict(
    project: dict[str, Any],
    assets_by_md5ext: dict[str, bytes],
) -> None:
    """Validate an in-memory project.json dict and its asset byte map."""
    for key in ("targets", "monitors", "extensions", "meta"):
        if key not in project:
            raise ScratchValidationError(f"Missing top-level key in project.json: {key!r}")

    if project["meta"].get("semver") != "3.0.0":
        raise ScratchValidationError(f"Expected meta.semver == '3.0.0', got {project['meta'].get('semver')!r}")

    targets = project["targets"]
    if not isinstance(targets, list) or not targets:
        raise ScratchValidationError("project.json 'targets' must be a non-empty list.")

    stage = targets[0]
    if stage.get("isStage") is not True or stage.get("name") != "Stage":
        raise ScratchValidationError("targets[0] must be the Stage (isStage=True, name='Stage').")

    stage_vars = stage.get("variables", {})
    stage_lists = stage.get("lists", {})
    stage_broadcasts = stage.get("broadcasts", {})
    stage_backdrops = {c.get("name") for c in stage.get("costumes", []) if c.get("name")}

    seen_names: set[str] = set()
    referenced_md5exts: set[str] = set()

    for idx, target in enumerate(targets):
        name = target.get("name")
        if not name or not isinstance(name, str):
            raise ScratchValidationError(f"Target at index {idx} has invalid name: {name!r}")
        if name in seen_names:
            raise ScratchValidationError(f"Duplicate target name: {name!r}")
        seen_names.add(name)

        if idx > 0:
            if target.get("isStage") is not False:
                raise ScratchValidationError(f"Sprite {name!r} at index {idx} must have isStage=False.")
            for sprite_key in ("visible", "x", "y", "size", "direction", "draggable", "rotationStyle"):
                if sprite_key not in target:
                    raise ScratchValidationError(f"Sprite {name!r} missing required field {sprite_key!r}.")

        _validate_target_assets(target, assets_by_md5ext, referenced_md5exts)
        _validate_target_blocks(target, stage_vars, stage_lists, stage_broadcasts, stage_backdrops)

    orphan_assets = set(assets_by_md5ext.keys()) - referenced_md5exts
    if orphan_assets:
        raise ScratchValidationError(f"Unreferenced orphan assets found: {sorted(orphan_assets)}")


def _validate_target_assets(
    target: dict[str, Any],
    assets_by_md5ext: dict[str, bytes],
    referenced_md5exts: set[str],
) -> None:
    name = target["name"]
    costumes = target.get("costumes", [])
    if not costumes:
        raise ScratchValidationError(f"Target {name!r} must have at least one costume/backdrop.")

    current_costume = target.get("currentCostume")
    if not isinstance(current_costume, int) or not (0 <= current_costume < len(costumes)):
        raise ScratchValidationError(
            f"Target {name!r} has invalid currentCostume {current_costume!r} for {len(costumes)} costumes."
        )

    for asset in [*costumes, *target.get("sounds", [])]:
        asset_id = asset.get("assetId")
        md5ext = asset.get("md5ext")
        data_format = asset.get("dataFormat")
        if not asset_id or not md5ext or not data_format:
            raise ScratchValidationError(f"Target {name!r} has malformed asset entry: {asset!r}")
        if md5ext != f"{asset_id}.{data_format}":
            raise ScratchValidationError(f"Asset md5ext {md5ext!r} does not match {asset_id}.{data_format}")
        if md5ext not in assets_by_md5ext:
            raise ScratchValidationError(f"Target {name!r} references missing asset {md5ext!r}")

        actual_md5 = hashlib.md5(assets_by_md5ext[md5ext]).hexdigest()
        if actual_md5 != asset_id:
            raise ScratchValidationError(
                f"MD5 mismatch for {md5ext!r}: expected {asset_id}, got {actual_md5}"
            )
        referenced_md5exts.add(md5ext)


def _validate_target_blocks(
    target: dict[str, Any],
    stage_vars: dict[str, Any],
    stage_lists: dict[str, Any],
    stage_broadcasts: dict[str, str],
    stage_backdrops: set[str],
) -> None:
    name = target["name"]
    blocks: dict[str, dict[str, Any]] = target.get("blocks", {})
    valid_vars = {**stage_vars, **target.get("variables", {})}
    valid_lists = {**stage_lists, **target.get("lists", {})}
    target_costumes = {c.get("name") for c in target.get("costumes", []) if c.get("name")}
    target_sounds = {s.get("name") for s in target.get("sounds", []) if s.get("name")}

    for block_id, block in blocks.items():
        if not block_id or not isinstance(block_id, str):
            raise ScratchValidationError(f"Target {name!r} contains an empty/invalid block ID.")
        if "opcode" not in block or not block["opcode"]:
            raise ScratchValidationError(f"Block {block_id!r} in {name!r} missing opcode.")

        top_level = block.get("topLevel")
        parent_id = block.get("parent")
        next_id = block.get("next")

        if top_level is True:
            if parent_id is not None:
                raise ScratchValidationError(f"Top-level block {block_id!r} in {name!r} must have parent=None.")
            if "x" not in block or "y" not in block:
                raise ScratchValidationError(f"Top-level block {block_id!r} in {name!r} missing x/y coordinates.")
        elif top_level is False:
            if not parent_id or parent_id not in blocks:
                raise ScratchValidationError(
                    f"Non-top-level block {block_id!r} in {name!r} has invalid parent {parent_id!r}."
                )
        else:
            raise ScratchValidationError(f"Block {block_id!r} in {name!r} has invalid topLevel {top_level!r}.")

        if next_id is not None:
            if next_id not in blocks:
                raise ScratchValidationError(f"Block {block_id!r} in {name!r} points to missing next {next_id!r}.")
            if blocks[next_id].get("parent") != block_id:
                raise ScratchValidationError(
                    f"Asymmetric link in {name!r}: {block_id!r}.next={next_id!r}, "
                    f"but {next_id!r}.parent={blocks[next_id].get('parent')!r}."
                )

        # Cycle check along next pointers
        visited: set[str] = {block_id}
        cursor = next_id
        while cursor is not None:
            if cursor in visited:
                raise ScratchValidationError(f"Cycle detected in next-block chain at {cursor!r} in {name!r}.")
            visited.add(cursor)
            cursor = blocks[cursor].get("next")

        # Validate inputs
        for input_name, input_val in block.get("inputs", {}).items():
            if not isinstance(input_val, list) or len(input_val) < 2:
                raise ScratchValidationError(f"Malformed input {input_name!r} on {block_id!r} in {name!r}.")
            _validate_input_element(
                input_val[1], block_id, input_name, name, blocks, valid_vars, valid_lists, stage_broadcasts
            )

        # Validate fields
        fields = block.get("fields", {})
        if "VARIABLE" in fields:
            var_id = fields["VARIABLE"][1]
            if var_id not in valid_vars:
                raise ScratchValidationError(
                    f"Block {block_id!r} in {name!r} references unknown variable ID {var_id!r}."
                )
        if "LIST" in fields:
            list_id = fields["LIST"][1]
            if list_id not in valid_lists:
                raise ScratchValidationError(
                    f"Block {block_id!r} in {name!r} references unknown list ID {list_id!r}."
                )
        if "BROADCAST_OPTION" in fields:
            bcast_id = fields["BROADCAST_OPTION"][1]
            if bcast_id not in stage_broadcasts:
                raise ScratchValidationError(
                    f"Block {block_id!r} in {name!r} references unknown broadcast ID {bcast_id!r}."
                )
        if block.get("shadow") is True and top_level is not False:
            raise ScratchValidationError(f"Shadow block {block_id!r} in {name!r} must have topLevel=False.")
        if block["opcode"] == "looks_costume" and "COSTUME" in fields:
            costume_name = fields["COSTUME"][0]
            if costume_name not in target_costumes:
                raise ScratchValidationError(
                    f"Block {block_id!r} in {name!r} references unknown costume {costume_name!r}."
                )
        if block["opcode"] == "looks_backdrops" and "BACKDROP" in fields:
            backdrop_name = fields["BACKDROP"][0]
            if backdrop_name not in stage_backdrops:
                raise ScratchValidationError(
                    f"Block {block_id!r} in {name!r} references unknown backdrop {backdrop_name!r}."
                )
        if block["opcode"] == "sound_sounds_menu" and "SOUND_MENU" in fields:
            sound_name = fields["SOUND_MENU"][0]
            if sound_name not in target_sounds:
                raise ScratchValidationError(
                    f"Block {block_id!r} in {name!r} references unknown sound {sound_name!r}."
                )


def _validate_input_element(
    elem: Any,
    host_id: str,
    input_name: str,
    target_name: str,
    blocks: dict[str, dict[str, Any]],
    valid_vars: dict[str, Any],
    valid_lists: dict[str, Any],
    stage_broadcasts: dict[str, str],
) -> None:
    if isinstance(elem, str):
        if elem not in blocks:
            raise ScratchValidationError(
                f"Input {input_name!r} on {host_id!r} in {target_name!r} references missing block {elem!r}."
            )
        if blocks[elem].get("parent") != host_id:
            raise ScratchValidationError(
                f"Child block {elem!r} referenced by {host_id!r}.{input_name} has parent={blocks[elem].get('parent')!r}."
            )
    elif isinstance(elem, list) and len(elem) >= 2:
        code = elem[0]
        if code == 11:
            bcast_id = elem[2] if len(elem) > 2 else None
            if bcast_id not in stage_broadcasts:
                raise ScratchValidationError(
                    f"Input {input_name!r} on {host_id!r} references unknown broadcast ID {bcast_id!r}."
                )
        elif code == 12:
            var_id = elem[2] if len(elem) > 2 else None
            if var_id not in valid_vars:
                raise ScratchValidationError(
                    f"Input {input_name!r} on {host_id!r} references unknown variable ID {var_id!r}."
                )
        elif code == 13:
            list_id = elem[2] if len(elem) > 2 else None
            if list_id not in valid_lists:
                raise ScratchValidationError(
                    f"Input {input_name!r} on {host_id!r} references unknown list ID {list_id!r}."
                )


def validate_sb3_archive(sb3_path: Path | str) -> dict[str, Any]:
    """Verify ZIP integrity, extract project.json and assets, and run full validation."""
    path = Path(sb3_path)
    if not path.is_file():
        raise ScratchValidationError(f"SB3 archive not found: {path}")

    with zipfile.ZipFile(path, "r") as zf:
        bad_member = zf.testzip()
        if bad_member is not None:
            raise ScratchValidationError(f"Corrupt ZIP member in {path}: {bad_member}")

        names = zf.namelist()
        if "project.json" not in names:
            raise ScratchValidationError(f"Archive {path} is missing 'project.json'.")

        project_data = json.loads(zf.read("project.json").decode("utf-8"))
        assets_by_md5ext = {
            member: zf.read(member) for member in names if member != "project.json"
        }

    validate_project_dict(project_data, assets_by_md5ext)
    return project_data
