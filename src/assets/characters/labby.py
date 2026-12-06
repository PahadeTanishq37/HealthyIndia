"""High-quality 2D storybook cartoon SVG rig for Labby (science mascot)."""

from __future__ import annotations

from src.assets.registry import AssetRegistry, RegisteredAsset

LABBY_W = 140
LABBY_H = 190
LABBY_CX = 70
LABBY_CY = 95


def _labby_svg(*, mouth: str = "smile", welcome_arm: bool = False, dy: float = 0.0) -> str:
    r_arm = "M 98 96 Q 120 76 124 56" if welcome_arm else "M 98 96 Q 112 114 108 130"
    r_hand = (124, 54) if welcome_arm else (108, 132)

    if mouth == "talk_1":
        mouth_svg = '<ellipse cx="70" cy="68" rx="5" ry="3.8" fill="#8d2b2b"/>'
    elif mouth == "talk_2":
        mouth_svg = '<path d="M 62 66 Q 70 75 78 66 Z" fill="#8d2b2b"/>'
    else:
        mouth_svg = '<path d="M 61 65 Q 70 73 79 65" fill="none" stroke="#1d3557" stroke-width="2.4" stroke-linecap="round"/>'

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{LABBY_W}" height="{LABBY_H}" viewBox="0 0 {LABBY_W} {LABBY_H}">
  <ellipse cx="70" cy="176" rx="30" ry="6" fill="#000000" fill-opacity="0.15"/>
  <g transform="translate(0, {dy})">
    <!-- Shoes -->
    <rect x="49" y="162" width="17" height="10" rx="5" fill="#1d3557" stroke="#111827" stroke-width="1.8"/>
    <rect x="74" y="162" width="17" height="10" rx="5" fill="#1d3557" stroke="#111827" stroke-width="1.8"/>
    <!-- Legs -->
    <rect x="52" y="138" width="11" height="26" rx="4" fill="#457b9d" stroke="#1d3557" stroke-width="1.8"/>
    <rect x="77" y="138" width="11" height="26" rx="4" fill="#457b9d" stroke="#1d3557" stroke-width="1.8"/>
    <!-- Arms -->
    <path d="M 42 96 Q 28 114 32 130" fill="none" stroke="#f8fafc" stroke-width="10" stroke-linecap="round"/>
    <path d="M 42 96 Q 28 114 32 130" fill="none" stroke="#1d3557" stroke-width="2" stroke-linecap="round"/>
    <circle cx="32" cy="132" r="5.5" fill="#f7c59f" stroke="#1d3557" stroke-width="1.8"/>
    <path d="{r_arm}" fill="none" stroke="#f8fafc" stroke-width="10" stroke-linecap="round"/>
    <path d="{r_arm}" fill="none" stroke="#1d3557" stroke-width="2" stroke-linecap="round"/>
    <circle cx="{r_hand[0]}" cy="{r_hand[1]}" r="5.5" fill="#f7c59f" stroke="#1d3557" stroke-width="1.8"/>
    <!-- White Lab Coat over Teal Shirt -->
    <path d="M 42 90 Q 70 84 98 90 L 103 144 L 37 144 Z" fill="#ffffff" stroke="#1d3557" stroke-width="2.2" stroke-linejoin="round"/>
    <path d="M 60 90 L 70 116 L 80 90 Z" fill="#2ec4b6" stroke="#1d3557" stroke-width="1.6"/>
    <line x1="70" y1="116" x2="70" y2="144" stroke="#cbd5e1" stroke-width="2"/>
    <rect x="78" y="116" width="14" height="14" rx="2.5" fill="#f1f5f9" stroke="#94a3b8" stroke-width="1.4"/>
    <!-- Head -->
    <ellipse cx="70" cy="54" rx="24" ry="25" fill="#f7c59f" stroke="#1d3557" stroke-width="2.2"/>
    <path d="M 46 49 Q 48 24 70 23 Q 92 24 94 49 Q 84 36 70 37 Q 56 36 46 49 Z" fill="#457b9d" stroke="#1d3557" stroke-width="2"/>
    <!-- Science Glasses -->
    <circle cx="59" cy="53" r="8" fill="#e0fbfc" fill-opacity="0.7" stroke="#1d3557" stroke-width="2.2"/>
    <circle cx="81" cy="53" r="8" fill="#e0fbfc" fill-opacity="0.7" stroke="#1d3557" stroke-width="2.2"/>
    <line x1="67" y1="53" x2="73" y2="53" stroke="#1d3557" stroke-width="2.2"/>
    <circle cx="60" cy="53" r="2.8" fill="#1d3557"/>
    <circle cx="80" cy="53" r="2.8" fill="#1d3557"/>
    {mouth_svg}
  </g>
</svg>
'''


def register_labby_costumes(
    registry: AssetRegistry,
    *,
    include_conclude_costumes: bool = False,
) -> list[RegisteredAsset]:
    """Register animation costumes for Labby."""
    specs = [
        ("labby_idle", {}),
        ("labby_talking_1", {"mouth": "talk_1"}),
        ("labby_talking_2", {"mouth": "talk_2", "dy": -1.5}),
        ("labby_welcome", {"welcome_arm": True, "dy": -2}),
    ]
    if include_conclude_costumes:
        specs.extend(
            [
                ("labby_congratulating", {"welcome_arm": True, "mouth": "talk_2", "dy": -3}),
                ("labby_encouraging", {"welcome_arm": False, "mouth": "talk_1", "dy": -1}),
            ]
        )
    return [
        registry.register_svg_text(name, _labby_svg(**kw), LABBY_CX, LABBY_CY)
        for name, kw in specs
    ]
