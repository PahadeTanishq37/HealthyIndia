"""Pure-Python gentle WAV sound-effect synthesizer for HEALTHLAB."""

from __future__ import annotations

import io
import math
import struct
import wave

from src.assets.registry import AssetRegistry, RegisteredAsset

SAMPLE_RATE = 22050


def _render_tone_sequence(notes: list[tuple[float, float, float]]) -> bytes:
    """Synthesize a soft sine-wave note sequence [(freq_hz, duration_s, gain), ...] to WAV bytes."""
    buf = io.BytesIO()
    with wave.open(buf, "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SAMPLE_RATE)

        frames = bytearray()
        for freq, dur, gain in notes:
            n_samples = int(SAMPLE_RATE * dur)
            for i in range(n_samples):
                t = i / SAMPLE_RATE
                env = math.sin(math.pi * i / max(1, n_samples - 1))
                sample = math.sin(2.0 * math.pi * freq * t) * env * gain
                val = max(-32767, min(32767, int(sample * 32767)))
                frames.extend(struct.pack("<h", val))
        wf.writeframes(bytes(frames))
    return buf.getvalue()


def register_sound_effects(registry: AssetRegistry) -> dict[str, RegisteredAsset]:
    """Register gentle UI, transition, germ-pop, positive, and morning ambience WAV sounds."""
    specs = {
        "snd_click": [(660.0, 0.05, 0.28), (880.0, 0.05, 0.22)],
        "snd_transition": [(523.25, 0.09, 0.22), (659.25, 0.14, 0.24)],
        "snd_germ_pop": [(330.0, 0.06, 0.25), (495.0, 0.07, 0.26), (740.0, 0.09, 0.20)],
        "snd_positive": [(523.25, 0.09, 0.22), (659.25, 0.09, 0.24), (783.99, 0.18, 0.26)],
        "snd_morning": [(587.33, 0.16, 0.14), (739.99, 0.16, 0.14), (880.0, 0.26, 0.16)],
    }
    return {
        name: registry.register_sound(name, _render_tone_sequence(notes), data_format="wav")
        for name, notes in specs.items()
    }


def register_brushing_sound(registry: AssetRegistry) -> RegisteredAsset:
    """Register a gentle rhythmic brushing sound effect."""
    notes = [(440.0, 0.045, 0.14), (520.0, 0.045, 0.14), (440.0, 0.045, 0.12)]
    return registry.register_sound("snd_brush", _render_tone_sequence(notes), data_format="wav")


def register_handwash_sounds(registry: AssetRegistry) -> dict[str, RegisteredAsset]:
    """Register water, soap dispenser, and scrubbing sound effects."""
    specs = {
        "snd_water": [(392.0, 0.08, 0.12), (440.0, 0.08, 0.12), (493.88, 0.10, 0.12)],
        "snd_soap": [(587.33, 0.05, 0.20), (880.0, 0.07, 0.22)],
        "snd_scrub": [(460.0, 0.04, 0.12), (540.0, 0.04, 0.12)],
    }
    return {
        name: registry.register_sound(name, _render_tone_sequence(notes), data_format="wav")
        for name, notes in specs.items()
    }


def register_school_sounds(registry: AssetRegistry) -> dict[str, RegisteredAsset]:
    """Register school bell, investigation selection, and gentle wrong-answer nudge sounds."""
    specs = {
        "snd_bell": [(783.99, 0.18, 0.20), (659.25, 0.22, 0.20), (783.99, 0.28, 0.18)],
        "snd_select": [(620.0, 0.05, 0.22), (760.0, 0.06, 0.22)],
        "snd_wrong": [(392.0, 0.09, 0.16), (349.23, 0.14, 0.16)],
    }
    return {
        name: registry.register_sound(name, _render_tone_sequence(notes), data_format="wav")
        for name, notes in specs.items()
    }
