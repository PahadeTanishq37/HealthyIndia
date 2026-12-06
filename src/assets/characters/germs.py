"""High-quality 2D cartoon microorganism SVG rigs for Germ1 and Germ2 (unnamed in story)."""

from __future__ import annotations

from src.assets.registry import AssetRegistry, RegisteredAsset

GERM_W = 110
GERM_H = 110
GERM_CX = 55
GERM_CY = 55


def _germ1_svg(
    *,
    mouth: str = "grin",
    eyes: str = "normal",
    dy: float = 0.0,
    scale: float = 1.0,
    arm_up: bool = False,
) -> str:
    """Render Germ character A (lime-green organic amoeba with rounded protrusions)."""
    arm_l = "M 24 58 Q 10 42 16 32" if arm_up else "M 24 58 Q 10 64 14 74"
    arm_r = "M 86 58 Q 100 42 94 32" if arm_up else "M 86 58 Q 100 64 96 74"

    if eyes == "laugh":
        eyes_svg = (
            '<path d="M 34 48 Q 41 41 48 48" fill="none" stroke="#1b4332" stroke-width="3" stroke-linecap="round"/>\n'
            '<path d="M 62 48 Q 69 41 76 48" fill="none" stroke="#1b4332" stroke-width="3" stroke-linecap="round"/>'
        )
    elif eyes == "surprised":
        eyes_svg = (
            '<circle cx="41" cy="46" r="9.5" fill="#ffffff" stroke="#1b4332" stroke-width="2"/>\n'
            '<circle cx="42" cy="46" r="4" fill="#1b4332"/>\n'
            '<circle cx="43.5" cy="44" r="1.6" fill="#ffffff"/>\n'
            '<circle cx="69" cy="46" r="9.5" fill="#ffffff" stroke="#1b4332" stroke-width="2"/>\n'
            '<circle cx="68" cy="46" r="4" fill="#1b4332"/>\n'
            '<circle cx="69.5" cy="44" r="1.6" fill="#ffffff"/>'
        )
    else:
        eyes_svg = (
            '<circle cx="41" cy="47" r="8" fill="#ffffff" stroke="#1b4332" stroke-width="2"/>\n'
            '<circle cx="42.5" cy="48" r="4.2" fill="#1b4332"/>\n'
            '<circle cx="44" cy="46" r="1.6" fill="#ffffff"/>\n'
            '<circle cx="69" cy="47" r="8" fill="#ffffff" stroke="#1b4332" stroke-width="2"/>\n'
            '<circle cx="67.5" cy="48" r="4.2" fill="#1b4332"/>\n'
            '<circle cx="69" cy="46" r="1.6" fill="#ffffff"/>'
        )

    if mouth == "talk_1":
        mouth_svg = '<ellipse cx="55" cy="67" rx="8" ry="5" fill="#1b4332"/>'
    elif mouth == "talk_2":
        mouth_svg = '<path d="M 42 63 Q 55 77 68 63 Z" fill="#1b4332"/><path d="M 47 64 L 51 68 L 55 64 L 59 68 L 63 64" fill="#ffffff"/>'
    elif mouth == "laugh":
        mouth_svg = '<path d="M 40 61 Q 55 79 70 61 Z" fill="#1b4332"/><ellipse cx="55" cy="69" rx="6" ry="3.5" fill="#ff758f"/>'
    elif mouth == "surprised":
        mouth_svg = '<ellipse cx="55" cy="68" rx="6" ry="7.5" fill="#1b4332"/>'
    else:
        mouth_svg = '<path d="M 41 64 Q 55 75 69 63" fill="none" stroke="#1b4332" stroke-width="2.8" stroke-linecap="round"/>'

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{GERM_W}" height="{GERM_H}" viewBox="0 0 {GERM_W} {GERM_H}">
  <defs>
    <radialGradient id="g1Body" cx="40%" cy="35%" r="65%">
      <stop offset="0%" stop-color="#b5e48c"/>
      <stop offset="100%" stop-color="#52b788"/>
    </radialGradient>
  </defs>
  <g transform="translate(55, 55) scale({scale}) translate(-55, {dy - 55})">
    <path d="{arm_l}" fill="none" stroke="#2d6a4f" stroke-width="5" stroke-linecap="round"/>
    <path d="{arm_r}" fill="none" stroke="#2d6a4f" stroke-width="5" stroke-linecap="round"/>
    <!-- Organic amoeba silhouette with rounded protrusions -->
    <path d="M 55 16 C 65 10, 74 18, 76 26 C 86 24, 94 34, 88 45 C 96 54, 93 69, 82 74 C 82 86, 68 92, 56 87 C 44 93, 29 86, 29 74 C 18 69, 15 54, 23 44 C 17 33, 25 23, 35 26 C 37 17, 46 11, 55 16 Z" fill="url(#g1Body)" stroke="#1b4332" stroke-width="2.5"/>
    <circle cx="34" cy="30" r="4" fill="#d8f3dc" fill-opacity="0.7"/>
    <circle cx="76" cy="72" r="3.5" fill="#40916c" fill-opacity="0.45"/>
    <circle cx="33" cy="70" r="3" fill="#40916c" fill-opacity="0.45"/>
    {eyes_svg}
    {mouth_svg}
  </g>
</svg>
'''


def _germ2_svg(
    *,
    mouth: str = "smirk",
    eyes: str = "normal",
    dy: float = 0.0,
    scale: float = 1.0,
    arm_up: bool = False,
) -> str:
    """Render Germ character B (purple-magenta spiky-rounded microorganism with antennae)."""
    arm_l = "M 24 62 Q 11 46 18 36" if arm_up else "M 24 62 Q 12 68 17 78"
    arm_r = "M 86 62 Q 99 46 92 36" if arm_up else "M 86 62 Q 98 68 93 78"

    if eyes == "laugh":
        eyes_svg = (
            '<path d="M 35 52 Q 42 45 49 52" fill="none" stroke="#3c096c" stroke-width="3" stroke-linecap="round"/>\n'
            '<path d="M 61 52 Q 68 45 75 52" fill="none" stroke="#3c096c" stroke-width="3" stroke-linecap="round"/>'
        )
    elif eyes == "surprised":
        eyes_svg = (
            '<circle cx="42" cy="50" r="9" fill="#ffffff" stroke="#3c096c" stroke-width="2"/>\n'
            '<circle cx="42" cy="50" r="4" fill="#3c096c"/>\n'
            '<circle cx="68" cy="50" r="9" fill="#ffffff" stroke="#3c096c" stroke-width="2"/>\n'
            '<circle cx="68" cy="50" r="4" fill="#3c096c"/>'
        )
    else:
        eyes_svg = (
            '<circle cx="42" cy="51" r="8.5" fill="#ffffff" stroke="#3c096c" stroke-width="2"/>\n'
            '<circle cx="44" cy="51" r="4" fill="#3c096c"/>\n'
            '<circle cx="45.5" cy="49" r="1.5" fill="#ffffff"/>\n'
            '<circle cx="68" cy="51" r="6.5" fill="#ffffff" stroke="#3c096c" stroke-width="2"/>\n'
            '<circle cx="67" cy="52" r="3.2" fill="#3c096c"/>\n'
            '<circle cx="68" cy="50.5" r="1.2" fill="#ffffff"/>'
        )

    if mouth == "talk_1":
        mouth_svg = '<ellipse cx="55" cy="69" rx="7" ry="4.5" fill="#3c096c"/>'
    elif mouth == "talk_2":
        mouth_svg = '<path d="M 43 66 Q 55 78 67 66 Z" fill="#3c096c"/>'
    elif mouth == "laugh":
        mouth_svg = '<path d="M 41 64 Q 55 80 69 64 Z" fill="#3c096c"/><ellipse cx="55" cy="71" rx="5.5" ry="3" fill="#ff8fab"/>'
    elif mouth == "surprised":
        mouth_svg = '<ellipse cx="55" cy="70" rx="5.5" ry="7" fill="#3c096c"/>'
    else:
        mouth_svg = '<path d="M 43 68 Q 56 75 68 65" fill="none" stroke="#3c096c" stroke-width="2.8" stroke-linecap="round"/>'

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{GERM_W}" height="{GERM_H}" viewBox="0 0 {GERM_W} {GERM_H}">
  <defs>
    <radialGradient id="g2Body" cx="40%" cy="35%" r="65%">
      <stop offset="0%" stop-color="#e0aaff"/>
      <stop offset="100%" stop-color="#9d4edd"/>
    </radialGradient>
  </defs>
  <g transform="translate(55, 55) scale({scale}) translate(-55, {dy - 55})">
    <!-- Cute rounded antennae -->
    <path d="M 42 26 Q 36 14 31 14" fill="none" stroke="#5a189a" stroke-width="3.2" stroke-linecap="round"/>
    <circle cx="30" cy="14" r="4.5" fill="#ff70a6" stroke="#3c096c" stroke-width="1.8"/>
    <path d="M 68 26 Q 74 14 79 14" fill="none" stroke="#5a189a" stroke-width="3.2" stroke-linecap="round"/>
    <circle cx="80" cy="14" r="4.5" fill="#ff70a6" stroke="#3c096c" stroke-width="1.8"/>
    <!-- Appendages -->
    <path d="{arm_l}" fill="none" stroke="#5a189a" stroke-width="5" stroke-linecap="round"/>
    <path d="{arm_r}" fill="none" stroke="#5a189a" stroke-width="5" stroke-linecap="round"/>
    <!-- Body -->
    <path d="M 55 24 C 72 22, 88 35, 88 55 C 90 74, 75 88, 55 88 C 35 88, 20 74, 22 55 C 22 35, 38 22, 55 24 Z" fill="url(#g2Body)" stroke="#3c096c" stroke-width="2.5"/>
    <circle cx="36" cy="36" r="4.5" fill="#f3d5ff" fill-opacity="0.7"/>
    <circle cx="74" cy="72" r="4" fill="#7b2cbf" fill-opacity="0.4"/>
    {eyes_svg}
    {mouth_svg}
  </g>
</svg>
'''


def register_germ_costumes(registry: AssetRegistry) -> tuple[list[RegisteredAsset], list[RegisteredAsset]]:
    """Register animation costumes for Germ1 and Germ2."""
    g1_specs = [
        ("germ1_idle", {}),
        ("germ1_talking_1", {"mouth": "talk_1", "arm_up": True}),
        ("germ1_talking_2", {"mouth": "talk_2", "dy": -2}),
        ("germ1_laughing", {"eyes": "laugh", "mouth": "laugh", "arm_up": True, "dy": -3}),
        ("germ1_surprised", {"eyes": "surprised", "mouth": "surprised", "arm_up": True}),
        ("germ1_bounce", {"dy": -7, "arm_up": True}),
        ("germ1_shrink", {"scale": 0.45}),
    ]
    g2_specs = [
        ("germ2_idle", {}),
        ("germ2_talking_1", {"mouth": "talk_1", "arm_up": True}),
        ("germ2_talking_2", {"mouth": "talk_2", "dy": -2}),
        ("germ2_laughing", {"eyes": "laugh", "mouth": "laugh", "arm_up": True, "dy": -3}),
        ("germ2_surprised", {"eyes": "surprised", "mouth": "surprised", "arm_up": True}),
        ("germ2_bounce", {"dy": -7, "arm_up": True}),
        ("germ2_shrink", {"scale": 0.45}),
    ]
    g1_assets = [registry.register_svg_text(n, _germ1_svg(**kw), GERM_CX, GERM_CY) for n, kw in g1_specs]
    g2_assets = [registry.register_svg_text(n, _germ2_svg(**kw), GERM_CX, GERM_CY) for n, kw in g2_specs]
    return g1_assets, g2_assets
