"""High-quality 2D storybook cartoon SVG character rig for Teacher (12 aligned costumes)."""

from __future__ import annotations

from src.assets.registry import AssetRegistry, RegisteredAsset

TEACHER_W = 160
TEACHER_H = 235
TEACHER_CX = 80
TEACHER_CY = 117


def _teacher_svg(
    *,
    eye_mode: str = "normal",
    mouth_mode: str = "smile",
    brow_mode: str = "normal",
    arm_pose: str = "idle",
    dy: float = 0.0,
    head_tilt: float = 0.0,
) -> str:
    if arm_pose == "greeting":
        l_arm = "M 54 102 Q 42 124 47 146"
        r_arm = "M 106 102 Q 128 84 134 58"
        l_hand = (47, 148)
        r_hand = (134, 56)
    elif arm_pose == "pointing":
        l_arm = "M 54 102 Q 42 124 48 146"
        r_arm = "M 106 102 Q 128 96 144 86"
        l_hand = (48, 148)
        r_hand = (146, 86)
    elif arm_pose == "explaining":
        l_arm = "M 54 102 Q 36 112 34 96"
        r_arm = "M 106 102 Q 124 112 126 96"
        l_hand = (34, 94)
        r_hand = (126, 94)
    elif arm_pose == "question":
        l_arm = "M 54 102 Q 44 124 48 144"
        r_arm = "M 106 102 Q 122 114 116 98"
        l_hand = (48, 146)
        r_hand = (116, 96)
    elif arm_pose == "talk":
        l_arm = "M 54 102 Q 43 124 48 144"
        r_arm = "M 106 102 Q 122 116 126 104"
        l_hand = (48, 146)
        r_hand = (127, 102)
    else:
        l_arm = "M 54 102 Q 44 124 48 146"
        r_arm = "M 106 102 Q 116 124 112 146"
        l_hand = (48, 148)
        r_hand = (112, 148)

    if eye_mode == "blink":
        eyes_svg = (
            '<path d="M 63 59 Q 68 63 73 59" fill="none" stroke="#2c1d18" stroke-width="2.4" stroke-linecap="round"/>\n'
            '<path d="M 87 59 Q 92 63 97 59" fill="none" stroke="#2c1d18" stroke-width="2.4" stroke-linecap="round"/>'
        )
    elif eye_mode == "happy":
        eyes_svg = (
            '<path d="M 62 60 Q 68 54 74 60" fill="none" stroke="#2c1d18" stroke-width="2.5" stroke-linecap="round"/>\n'
            '<path d="M 86 60 Q 92 54 98 60" fill="none" stroke="#2c1d18" stroke-width="2.5" stroke-linecap="round"/>'
        )
    else:
        eyes_svg = (
            '<ellipse cx="68" cy="59" rx="5.2" ry="5.8" fill="#ffffff" stroke="#2c1d18" stroke-width="1.5"/>\n'
            '<circle cx="69" cy="59.5" r="3.2" fill="#3b2316"/>\n'
            '<circle cx="70.2" cy="57.8" r="1.2" fill="#ffffff"/>\n'
            '<ellipse cx="92" cy="59" rx="5.2" ry="5.8" fill="#ffffff" stroke="#2c1d18" stroke-width="1.5"/>\n'
            '<circle cx="91" cy="59.5" r="3.2" fill="#3b2316"/>\n'
            '<circle cx="92.2" cy="57.8" r="1.2" fill="#ffffff"/>'
        )

    brows_svg = (
        '<path d="M 61 50 Q 68 47 75 50" fill="none" stroke="#1e1b18" stroke-width="2" stroke-linecap="round"/>\n'
        '<path d="M 85 48 Q 92 44 99 49" fill="none" stroke="#1e1b18" stroke-width="2" stroke-linecap="round"/>'
        if brow_mode == "question"
        else '<path d="M 61 50 Q 68 47 75 50" fill="none" stroke="#1e1b18" stroke-width="2" stroke-linecap="round"/>\n'
        '<path d="M 85 50 Q 92 47 99 50" fill="none" stroke="#1e1b18" stroke-width="2" stroke-linecap="round"/>'
    )

    if mouth_mode == "talk_1":
        mouth_svg = '<ellipse cx="80" cy="75" rx="5" ry="3.5" fill="#9b2226" stroke="#2c1d18" stroke-width="1.5"/>'
    elif mouth_mode == "talk_2":
        mouth_svg = '<path d="M 73 72 Q 80 82 87 72 Z" fill="#9b2226" stroke="#2c1d18" stroke-width="1.5"/>'
    elif mouth_mode == "talk_3":
        mouth_svg = '<ellipse cx="80" cy="75" rx="3.8" ry="5" fill="#9b2226" stroke="#2c1d18" stroke-width="1.5"/>'
    elif mouth_mode == "happy":
        mouth_svg = '<path d="M 71 72 Q 80 83 89 72 Z" fill="#9b2226" stroke="#2c1d18" stroke-width="1.6"/><path d="M 74 73 L 86 73" stroke="#ffffff" stroke-width="2" stroke-linecap="round"/>'
    elif mouth_mode == "question":
        mouth_svg = '<path d="M 74 75 Q 80 73 86 75" fill="none" stroke="#2c1d18" stroke-width="2" stroke-linecap="round"/>'
    else:
        mouth_svg = '<path d="M 72 72 Q 80 79 88 72" fill="none" stroke="#2c1d18" stroke-width="2.2" stroke-linecap="round"/>'

    pointer_svg = ""
    if arm_pose == "pointing":
        pointer_svg = '<line x1="146" y1="86" x2="156" y2="62" stroke="#92400e" stroke-width="3" stroke-linecap="round"/>'

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{TEACHER_W}" height="{TEACHER_H}" viewBox="0 0 {TEACHER_W} {TEACHER_H}">
  <defs>
    <linearGradient id="tSkin" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#f7c59f"/>
      <stop offset="100%" stop-color="#e7a977"/>
    </linearGradient>
    <linearGradient id="sariGrad" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#3b82f6"/>
      <stop offset="100%" stop-color="#1d4ed8"/>
    </linearGradient>
  </defs>
  <ellipse cx="80" cy="221" rx="35" ry="7" fill="#000000" fill-opacity="0.16"/>
  <g transform="translate(0, {dy})">
    <!-- Footwear -->
    <rect x="60" y="206" width="16" height="9" rx="4.5" fill="#1e293b" stroke="#0f172a" stroke-width="1.6"/>
    <rect x="84" y="206" width="16" height="9" rx="4.5" fill="#1e293b" stroke="#0f172a" stroke-width="1.6"/>
    <!-- Arms -->
    <path d="{l_arm}" fill="none" stroke="#f0b688" stroke-width="8.5" stroke-linecap="round"/>
    <circle cx="{l_hand[0]}" cy="{l_hand[1]}" r="5.8" fill="#f7c59f" stroke="#2c1d18" stroke-width="1.6"/>
    <path d="{r_arm}" fill="none" stroke="#f0b688" stroke-width="8.5" stroke-linecap="round"/>
    <circle cx="{r_hand[0]}" cy="{r_hand[1]}" r="5.8" fill="#f7c59f" stroke="#2c1d18" stroke-width="1.6"/>
    {pointer_svg}
    <!-- Royal-blue & gold Sari -->
    <path d="M 54 94 Q 80 88 106 94 L 114 206 L 46 206 Z" fill="url(#sariGrad)" stroke="#1e3a8a" stroke-width="2.1" stroke-linejoin="round"/>
    <path d="M 48 198 L 112 198" stroke="#fbbf24" stroke-width="4"/>
    <path d="M 55 94 Q 76 126 108 148 L 104 160 Q 68 136 52 102 Z" fill="#60a5fa" stroke="#1e3a8a" stroke-width="1.6"/>
    <path d="M 55 94 Q 76 126 108 148" fill="none" stroke="#fbbf24" stroke-width="2.6"/>
    <!-- Neck -->
    <rect x="74" y="80" width="12" height="14" rx="5" fill="#e7a977" stroke="#2c1d18" stroke-width="1.6"/>
    <!-- Head & Hair -->
    <g transform="rotate({head_tilt}, 80, 58)">
      <ellipse cx="80" cy="34" rx="16" ry="13" fill="#1f1e24" stroke="#111115" stroke-width="1.8"/>
      <circle cx="54" cy="60" r="5" fill="#e7a977" stroke="#2c1d18" stroke-width="1.6"/>
      <circle cx="106" cy="60" r="5" fill="#e7a977" stroke="#2c1d18" stroke-width="1.6"/>
      <ellipse cx="80" cy="58" rx="25" ry="26" fill="url(#tSkin)" stroke="#2c1d18" stroke-width="2.1"/>
      <path d="M 54 55 Q 55 27 80 27 Q 105 27 106 55 Q 98 39 80 39 Q 62 39 54 55 Z" fill="#1f1e24" stroke="#111115" stroke-width="1.8"/>
      <circle cx="80" cy="49" r="2.2" fill="#1d4ed8"/>
      <!-- Glasses -->
      <rect x="61" y="53" width="14" height="11" rx="4" fill="none" stroke="#334155" stroke-width="1.6"/>
      <rect x="85" y="53" width="14" height="11" rx="4" fill="none" stroke="#334155" stroke-width="1.6"/>
      <line x1="75" y1="58" x2="85" y2="58" stroke="#334155" stroke-width="1.6"/>
      {brows_svg}
      {eyes_svg}
      <path d="M 78.5 65 Q 80 68 81.5 65" fill="none" stroke="#c98656" stroke-width="1.6" stroke-linecap="round"/>
      {mouth_svg}
    </g>
  </g>
</svg>
'''


def register_teacher_costumes(registry: AssetRegistry) -> list[RegisteredAsset]:
    """Register all 12 aligned SVG costumes for Teacher."""
    specs: list[tuple[str, dict]] = [
        ("teacher_idle", {"dy": 0}),
        ("teacher_blink", {"eye_mode": "blink"}),
        ("teacher_smiling", {"mouth_mode": "happy", "dy": -1}),
        ("teacher_talking_1", {"mouth_mode": "talk_1", "arm_pose": "talk"}),
        ("teacher_talking_2", {"mouth_mode": "talk_2", "arm_pose": "talk", "dy": -1}),
        ("teacher_talking_3", {"mouth_mode": "talk_3"}),
        ("teacher_greeting", {"eye_mode": "happy", "mouth_mode": "happy", "arm_pose": "greeting"}),
        ("teacher_pointing", {"mouth_mode": "talk_1", "arm_pose": "pointing"}),
        ("teacher_explaining", {"mouth_mode": "talk_2", "arm_pose": "explaining"}),
        ("teacher_questioning", {"brow_mode": "question", "mouth_mode": "question", "arm_pose": "question", "head_tilt": -3}),
        ("teacher_happy", {"eye_mode": "happy", "mouth_mode": "happy", "dy": -2}),
        ("teacher_congratulating", {"eye_mode": "happy", "mouth_mode": "happy", "arm_pose": "explaining", "dy": -2}),
    ]
    return [
        registry.register_svg_text(name, _teacher_svg(**kwargs), TEACHER_CX, TEACHER_CY)
        for name, kwargs in specs
    ]
