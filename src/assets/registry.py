"""Asset registration, MD5 hashing, and Scratch costume/backdrop/sound metadata."""

from __future__ import annotations

import hashlib
import io
import wave
from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class RegisteredAsset:
    """Represents a registered Scratch asset and its raw bytes."""

    asset_id: str
    name: str
    data_format: str
    md5ext: str
    raw_bytes: bytes
    kind: str  # "costume" or "sound"
    rotation_center_x: int | float = 0
    rotation_center_y: int | float = 0
    bitmap_resolution: int = 1
    rate: int = 0
    sample_count: int = 0

    def to_costume_dict(self) -> dict[str, Any]:
        """Serialize as a Scratch 3 costume or backdrop JSON object."""
        data: dict[str, Any] = {
            "assetId": self.asset_id,
            "name": self.name,
            "md5ext": self.md5ext,
            "dataFormat": self.data_format,
            "rotationCenterX": self.rotation_center_x,
            "rotationCenterY": self.rotation_center_y,
        }
        if self.data_format != "svg":
            data["bitmapResolution"] = self.bitmap_resolution
        else:
            data["bitmapResolution"] = 1
        return data

    def to_sound_dict(self) -> dict[str, Any]:
        """Serialize as a Scratch 3 sound JSON object."""
        return {
            "assetId": self.asset_id,
            "name": self.name,
            "dataFormat": self.data_format,
            "format": "",
            "rate": self.rate,
            "sampleCount": self.sample_count,
            "md5ext": self.md5ext,
        }


class AssetRegistry:
    """Stores raw asset bytes deduplicated by MD5 hash and produces Scratch asset metadata."""

    SUPPORTED_IMAGE_FORMATS = {"svg", "png", "jpg"}
    SUPPORTED_SOUND_FORMATS = {"wav", "mp3"}

    def __init__(self) -> None:
        self._assets_by_md5ext: dict[str, bytes] = {}

    @staticmethod
    def compute_md5(raw_bytes: bytes) -> str:
        """Return the lowercase hexadecimal MD5 digest of raw_bytes."""
        return hashlib.md5(raw_bytes).hexdigest()

    def register_costume(
        self,
        name: str,
        raw_bytes: bytes,
        data_format: str = "svg",
        rotation_center_x: int | float = 0,
        rotation_center_y: int | float = 0,
        bitmap_resolution: int = 1,
    ) -> RegisteredAsset:
        """Register an image/vector costume or backdrop and return its metadata."""
        fmt = data_format.lower().lstrip(".")
        if fmt not in self.SUPPORTED_IMAGE_FORMATS:
            raise ValueError(f"Unsupported costume format: {data_format!r}")
        if not raw_bytes:
            raise ValueError(f"Costume {name!r} cannot have empty bytes.")
        if fmt == "svg" and b"<svg" not in raw_bytes:
            raise ValueError(f"SVG costume {name!r} does not contain an <svg> element.")

        asset_id = self.compute_md5(raw_bytes)
        md5ext = f"{asset_id}.{fmt}"
        self._store_bytes(md5ext, raw_bytes)

        return RegisteredAsset(
            asset_id=asset_id,
            name=name,
            data_format=fmt,
            md5ext=md5ext,
            raw_bytes=raw_bytes,
            kind="costume",
            rotation_center_x=rotation_center_x,
            rotation_center_y=rotation_center_y,
            bitmap_resolution=bitmap_resolution,
        )

    def register_svg_text(
        self,
        name: str,
        svg_markup: str,
        rotation_center_x: int | float = 0,
        rotation_center_y: int | float = 0,
    ) -> RegisteredAsset:
        """Convenience wrapper to register UTF-8 SVG markup as a costume or backdrop."""
        return self.register_costume(
            name=name,
            raw_bytes=svg_markup.encode("utf-8"),
            data_format="svg",
            rotation_center_x=rotation_center_x,
            rotation_center_y=rotation_center_y,
        )

    def register_sound(
        self,
        name: str,
        raw_bytes: bytes,
        data_format: str = "wav",
        rate: int = 44100,
        sample_count: int = 0,
    ) -> RegisteredAsset:
        """Register an audio asset and extract WAV metadata when applicable."""
        fmt = data_format.lower().lstrip(".")
        if fmt not in self.SUPPORTED_SOUND_FORMATS:
            raise ValueError(f"Unsupported sound format: {data_format!r}")
        if not raw_bytes:
            raise ValueError(f"Sound {name!r} cannot have empty bytes.")

        if fmt == "wav":
            with wave.open(io.BytesIO(raw_bytes), "rb") as wav_file:
                rate = wav_file.getframerate()
                sample_count = wav_file.getnframes()

        asset_id = self.compute_md5(raw_bytes)
        md5ext = f"{asset_id}.{fmt}"
        self._store_bytes(md5ext, raw_bytes)

        return RegisteredAsset(
            asset_id=asset_id,
            name=name,
            data_format=fmt,
            md5ext=md5ext,
            raw_bytes=raw_bytes,
            kind="sound",
            rate=rate,
            sample_count=sample_count,
        )

    def _store_bytes(self, md5ext: str, raw_bytes: bytes) -> None:
        existing = self._assets_by_md5ext.get(md5ext)
        if existing is not None and existing != raw_bytes:
            raise ValueError(f"MD5 collision detected for {md5ext}.")
        self._assets_by_md5ext[md5ext] = raw_bytes

    def get_all_assets(self) -> dict[str, bytes]:
        """Return a copy of all registered {md5ext: raw_bytes} pairs."""
        return dict(self._assets_by_md5ext)
