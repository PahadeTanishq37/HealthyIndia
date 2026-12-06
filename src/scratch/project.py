"""Data models and JSON serializers for Scratch 3 projects, targets, variables, lists, and broadcasts."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from src.assets.registry import AssetRegistry, RegisteredAsset
from src.scratch.ids import IdRegistry


@dataclass(frozen=True)
class VarRef:
    """Typed reference to a Scratch variable."""

    id: str
    name: str
    target_name: str


@dataclass(frozen=True)
class ListRef:
    """Typed reference to a Scratch list."""

    id: str
    name: str
    target_name: str


@dataclass(frozen=True)
class BroadcastRef:
    """Typed reference to a Scratch broadcast message."""

    id: str
    name: str


@dataclass
class Monitor:
    """Represents a Stage HUD monitor for a variable or list."""

    id: str
    opcode: str
    params: dict[str, str]
    mode: str = "default"
    sprite_name: str | None = None
    value: Any = 0
    width: int = 0
    height: int = 0
    x: int = 5
    y: int = 5
    visible: bool = True
    slider_min: int = 0
    slider_max: int = 100
    is_discrete: bool = True

    def to_dict(self) -> dict[str, Any]:
        """Serialize monitor to Scratch 3 JSON format."""
        return {
            "id": self.id,
            "mode": self.mode,
            "opcode": self.opcode,
            "params": self.params,
            "spriteName": self.sprite_name,
            "value": self.value,
            "width": self.width,
            "height": self.height,
            "x": self.x,
            "y": self.y,
            "visible": self.visible,
            "sliderMin": self.slider_min,
            "sliderMax": self.slider_max,
            "isDiscrete": self.is_discrete,
        }


class Target:
    """Base class for Scratch Stage and Sprite targets."""

    def __init__(self, name: str, is_stage: bool, layer_order: int, ids: IdRegistry) -> None:
        self.name = name
        self.is_stage = is_stage
        self.layer_order = layer_order
        self._ids = ids

        self.variables: dict[str, list[Any]] = {}
        self.lists: dict[str, list[Any]] = {}
        self.broadcasts: dict[str, str] = {}
        self.blocks: dict[str, dict[str, Any]] = {}
        self.comments: dict[str, dict[str, Any]] = {}
        self.costumes: list[RegisteredAsset] = []
        self.sounds: list[RegisteredAsset] = []
        self.current_costume: int = 0
        self.volume: int = 100

    def add_variable(self, name: str, initial_value: Any = 0, is_cloud: bool = False) -> VarRef:
        """Register a variable on this target and return its VarRef."""
        var_id = self._ids.next_id("var")
        entry: list[Any] = [name, initial_value]
        if is_cloud:
            entry.append(True)
        self.variables[var_id] = entry
        return VarRef(id=var_id, name=name, target_name=self.name)

    def add_list(self, name: str, items: list[Any] | None = None) -> ListRef:
        """Register a list on this target and return its ListRef."""
        list_id = self._ids.next_id("list")
        self.lists[list_id] = [name, list(items) if items is not None else []]
        return ListRef(id=list_id, name=name, target_name=self.name)

    def add_costume(self, asset: RegisteredAsset) -> None:
        """Attach a registered costume or backdrop asset."""
        if asset.kind != "costume":
            raise ValueError(f"Expected costume asset, got {asset.kind!r}")
        self.costumes.append(asset)

    def add_sound(self, asset: RegisteredAsset) -> None:
        """Attach a registered sound asset."""
        if asset.kind != "sound":
            raise ValueError(f"Expected sound asset, got {asset.kind!r}")
        self.sounds.append(asset)

    def _base_dict(self) -> dict[str, Any]:
        return {
            "isStage": self.is_stage,
            "name": self.name,
            "variables": self.variables,
            "lists": self.lists,
            "broadcasts": self.broadcasts,
            "blocks": self.blocks,
            "comments": self.comments,
            "currentCostume": self.current_costume,
            "costumes": [c.to_costume_dict() for c in self.costumes],
            "sounds": [s.to_sound_dict() for s in self.sounds],
            "volume": self.volume,
            "layerOrder": self.layer_order,
        }


class Stage(Target):
    """Represents the Scratch Stage (always targets[0])."""

    def __init__(self, ids: IdRegistry) -> None:
        super().__init__(name="Stage", is_stage=True, layer_order=0, ids=ids)
        self.tempo: int = 60
        self.video_state: str = "off"
        self.video_transparency: int = 50
        self.text_to_speech_language: str | None = None

    def add_broadcast(self, message_name: str) -> BroadcastRef:
        """Register a broadcast message on the Stage and return its BroadcastRef."""
        for existing_id, existing_name in self.broadcasts.items():
            if existing_name == message_name:
                return BroadcastRef(id=existing_id, name=existing_name)
        bcast_id = self._ids.next_id("bcast")
        self.broadcasts[bcast_id] = message_name
        return BroadcastRef(id=bcast_id, name=message_name)

    def to_dict(self) -> dict[str, Any]:
        """Serialize Stage to Scratch 3 JSON format."""
        data = self._base_dict()
        data.update(
            {
                "tempo": self.tempo,
                "videoState": self.video_state,
                "videoTransparency": self.video_transparency,
                "textToSpeechLanguage": self.text_to_speech_language,
            }
        )
        return data


class Sprite(Target):
    """Represents an interactive Scratch Sprite."""

    def __init__(
        self,
        name: str,
        layer_order: int,
        ids: IdRegistry,
        *,
        x: int | float = 0,
        y: int | float = 0,
        size: int | float = 100,
        direction: int | float = 90,
        visible: bool = True,
        draggable: bool = False,
        rotation_style: str = "all around",
    ) -> None:
        if name == "Stage":
            raise ValueError("Sprite name cannot be 'Stage'.")
        super().__init__(name=name, is_stage=False, layer_order=layer_order, ids=ids)
        self.x = x
        self.y = y
        self.size = size
        self.direction = direction
        self.visible = visible
        self.draggable = draggable
        self.rotation_style = rotation_style

    def to_dict(self) -> dict[str, Any]:
        """Serialize Sprite to Scratch 3 JSON format."""
        data = self._base_dict()
        data.update(
            {
                "visible": self.visible,
                "x": self.x,
                "y": self.y,
                "size": self.size,
                "direction": self.direction,
                "draggable": self.draggable,
                "rotationStyle": self.rotation_style,
            }
        )
        return data


@dataclass
class ScratchProject:
    """Top-level Scratch 3 project container."""

    ids: IdRegistry = field(default_factory=IdRegistry)
    assets: AssetRegistry = field(default_factory=AssetRegistry)
    extensions: list[str] = field(default_factory=list)
    monitors: list[Monitor] = field(default_factory=list)
    meta: dict[str, str] = field(
        default_factory=lambda: {
            "semver": "3.0.0",
            "vm": "0.2.0",
            "agent": "HEALTHLAB-Builder/1.0",
        }
    )

    def __post_init__(self) -> None:
        self.stage = Stage(ids=self.ids)
        self.sprites: list[Sprite] = []

    def add_sprite(
        self,
        name: str,
        *,
        x: int | float = 0,
        y: int | float = 0,
        size: int | float = 100,
        direction: int | float = 90,
        visible: bool = True,
        draggable: bool = False,
        rotation_style: str = "all around",
    ) -> Sprite:
        """Create and register a new Sprite on the project."""
        if any(s.name == name for s in self.sprites):
            raise ValueError(f"Duplicate sprite name: {name!r}")
        sprite = Sprite(
            name=name,
            layer_order=len(self.sprites) + 1,
            ids=self.ids,
            x=x,
            y=y,
            size=size,
            direction=direction,
            visible=visible,
            draggable=draggable,
            rotation_style=rotation_style,
        )
        self.sprites.append(sprite)
        return sprite

    def add_variable_monitor(
        self,
        var_ref: VarRef,
        *,
        x: int = 5,
        y: int = 5,
        mode: str = "default",
        visible: bool = True,
    ) -> Monitor:
        """Add a visible Stage monitor for a variable."""
        sprite_name = None if var_ref.target_name == "Stage" else var_ref.target_name
        initial_val = (
            self.stage.variables[var_ref.id][1]
            if sprite_name is None
            else next(s.variables[var_ref.id][1] for s in self.sprites if s.name == sprite_name)
        )
        monitor = Monitor(
            id=var_ref.id,
            opcode="data_variable",
            params={"VARIABLE": var_ref.name},
            mode=mode,
            sprite_name=sprite_name,
            value=initial_val,
            x=x,
            y=y,
            visible=visible,
        )
        self.monitors.append(monitor)
        return monitor

    def to_dict(self) -> dict[str, Any]:
        """Serialize the complete Scratch 3 project.json structure."""
        return {
            "targets": [self.stage.to_dict(), *[s.to_dict() for s in self.sprites]],
            "monitors": [m.to_dict() for m in self.monitors],
            "extensions": list(self.extensions),
            "meta": dict(self.meta),
        }
