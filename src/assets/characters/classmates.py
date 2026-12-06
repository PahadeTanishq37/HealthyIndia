"""High-quality 2D cartoon SVG rigs for 3 supporting classmates in matching school uniform."""

from __future__ import annotations

from src.assets.registry import AssetRegistry, RegisteredAsset

CM_W = 120
CM_H = 140
CM_CX = 60
CM_CY = 70


def _classmate_svg(
    *,
    skin_top: str,
    skin_bot: str,
    hair_style: str,
    glasses: bool = False,
    pose: str = "idle",
) -> str:
    if pose == "blink":
        eyes = '<path d="M 46 46 Q 50 50 54 46" fill="none" stroke="#2c1d18" stroke-width="2.2" stroke-linecap="round"/><path d="M 66 46 Q 70 50 74 46" fill="none" stroke="#2c1d18" stroke-width="2.2" stroke-linecap="round"/>'
    elif pose in ("happy", "clap_1", "clap_2"):
        eyes = '<path d="M 45 47 Q 50 42 55 47" fill="none" stroke="#2c1d18" stroke-width="2.3" stroke-linecap="round"/><path d="M 65 47 Q 70 42 75 47" fill="none" stroke="#2c1d18" stroke-width="2.3" stroke-linecap="round"/>'
    else:
        eyes = (
            '<circle cx="50" cy="46" r="4.2" fill="#ffffff" stroke="#2c1d18" stroke-width="1.3"/>'
            '<circle cx="50.5" cy="46.5" r="2.4" fill="#3b2316"/>'
            '<circle cx="70" cy="46" r="4.2" fill="#ffffff" stroke="#2c1d18" stroke-width="1.3"/>'
            '<circle cx="69.5" cy="46.5" r="2.4" fill="#3b2316"/>'
        )

    glasses_svg = ""
    if glasses:
        glasses_svg = '<circle cx="50" cy="46" r="6.5" fill="none" stroke="#334155" stroke-width="1.6"/><circle cx="70" cy="46" r="6.5" fill="none" stroke="#334155" stroke-width="1.6"/><line x1="56.5" y1="46" x2="63.5" y2="46" stroke="#334155" stroke-width="1.6"/>'

    mouth = '<path d="M 52 57 Q 60 66 68 57 Z" fill="#9b2226" stroke="#2c1d18" stroke-width="1.4"/>' if pose in ("happy", "clap_1", "clap_2") else '<path d="M 53 58 Q 60 63 67 58" fill="none" stroke="#2c1d18" stroke-width="2" stroke-linecap="round"/>'

    if pose == "clap_1":
        arms = '<path d="M 38 82 Q 48 92 56 84" fill="none" stroke="#e7a977" stroke-width="7.5" stroke-linecap="round"/><path d="M 82 82 Q 72 92 64 84" fill="none" stroke="#e7a977" stroke-width="7.5" stroke-linecap="round"/><circle cx="57" cy="84" r="4.8" fill="#f7c59f" stroke="#2c1d18" stroke-width="1.4"/><circle cx="63" cy="84" r="4.8" fill="#f7c59f" stroke="#2c1d18" stroke-width="1.4"/>'
    elif pose == "clap_2":
        arms = '<path d="M 38 82 Q 44 96 52 88" fill="none" stroke="#e7a977" stroke-width="7.5" stroke-linecap="round"/><path d="M 82 82 Q 76 96 68 88" fill="none" stroke="#e7a977" stroke-width="7.5" stroke-linecap="round"/><circle cx="52" cy="88" r="4.8" fill="#f7c59f" stroke="#2c1d18" stroke-width="1.4"/><circle cx="68" cy="88" r="4.8" fill="#f7c59f" stroke="#2c1d18" stroke-width="1.4"/>'
    else:
        arms = '<path d="M 38 82 Q 32 100 36 112" fill="none" stroke="#e7a977" stroke-width="7.5" stroke-linecap="round"/><path d="M 82 82 Q 88 100 84 112" fill="none" stroke="#e7a977" stroke-width="7.5" stroke-linecap="round"/>'

    if hair_style == "braids":
        hair = (
            '<ellipse cx="34" cy="58" rx="6" ry="18" fill="#1f1e24" stroke="#111115" stroke-width="1.6"/>'
            '<ellipse cx="86" cy="58" rx="6" ry="18" fill="#1f1e24" stroke="#111115" stroke-width="1.6"/>'
            '<path d="M 36 42 Q 36 18 60 17 Q 84 18 84 42 Q 74 30 60 32 Q 46 30 36 42 Z" fill="#1f1e24" stroke="#111115" stroke-width="1.8"/>'
        )
    elif hair_style == "ponytail":
        hair = (
            '<ellipse cx="88" cy="40" rx="8" ry="14" fill="#1f1e24" stroke="#111115" stroke-width="1.6"/>'
            '<path d="M 36 42 Q 36 18 60 17 Q 84 18 84 42 Q 72 28 60 30 Q 48 28 36 42 Z" fill="#1f1e24" stroke="#111115" stroke-width="1.8"/>'
        )
    else:
        hair = '<path d="M 36 42 Q 36 18 60 17 Q 84 18 84 42 Q 75 30 65 29 Q 55 26 36 42 Z" fill="#1f1e24" stroke="#111115" stroke-width="1.8"/>'

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{CM_W}" height="{CM_H}" viewBox="0 0 {CM_W} {CM_H}">
  <defs>
    <linearGradient id="cSkin" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{skin_top}"/>
      <stop offset="100%" stop-color="{skin_bot}"/>
    </linearGradient>
  </defs>
  <!-- Seated uniform torso & desk-ready lower silhouette -->
  <path d="M 38 78 Q 60 72 82 78 L 84 114 L 36 114 Z" fill="#f8fafc" stroke="#2c1d18" stroke-width="2"/>
  <polygon points="56,79 64,79 62,102 60,106 58,102" fill="#dc2626"/>
  <rect x="36" y="112" width="48" height="20" rx="4" fill="#1d3557" stroke="#111827" stroke-width="1.8"/>
  {arms}
  <rect x="54" y="68" width="12" height="10" rx="4" fill="{skin_bot}" stroke="#2c1d18" stroke-width="1.5"/>
  <ellipse cx="60" cy="46" rx="23" ry="24" fill="url(#cSkin)" stroke="#2c1d18" stroke-width="2"/>
  {hair}
  {eyes}
  {glasses_svg}
  {mouth}
</svg>
'''


def register_classmate_costumes(registry: AssetRegistry) -> dict[str, list[RegisteredAsset]]:
    """Register 3 supporting classmates with idle, blink, happy, and clapping costumes."""
    specs = {
        "Classmate1": ("#f7c59f", "#e7a977", "braids", False),
        "Classmate2": ("#f3ba92", "#df9d6c", "short", True),
        "Classmate3": ("#f9cfb0", "#ebaf82", "ponytail", False),
    }
    poses = ("idle", "blink", "happy", "clap_1", "clap_2")
    return {
        name: [
            registry.register_svg_text(
                f"{name.lower()}_{pose}",
                _classmate_svg(skin_top=st, skin_bot=sb, hair_style=hs, glasses=gl, pose=pose),
                CM_CX,
                CM_CY,
            )
            for pose in poses
        ]
        for name, (st, sb, hs, gl) in specs.items()
    }
