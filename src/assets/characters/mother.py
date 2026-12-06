"""High-quality 2D storybook cartoon SVG character rig for Mother (12 aligned costumes)."""

from __future__ import annotations

from src.assets.registry import AssetRegistry, RegisteredAsset

MOTHER_W = 160
MOTHER_H = 230
MOTHER_CX = 80
MOTHER_CY = 115


def _mother_svg(
    *,
    eye_mode: str = "normal",
    mouth_mode: str = "smile",
    brow_mode: str = "normal",
    arm_pose: str = "idle",
    dy: float = 0.0,
    head_tilt: float = 0.0,
) -> str:
    # Arms
    if arm_pose == "calling":
        l_arm = "M 54 102 Q 38 124 44 146"
        r_arm = "M 106 102 Q 124 82 114 68"
        l_hand = (44, 148)
        r_hand = (112, 66)
    elif arm_pose == "pointing":
        l_arm = "M 54 102 Q 42 126 48 146"
        r_arm = "M 106 102 Q 126 104 140 96"
        l_hand = (48, 148)
        r_hand = (142, 96)
    elif arm_pose == "question":
        l_arm = "M 54 102 Q 38 118 42 104"
        r_arm = "M 106 102 Q 122 118 118 104"
        l_hand = (42, 102)
        r_hand = (118, 102)
    elif arm_pose == "serving":
        l_arm = "M 54 102 Q 62 124 72 126"
        r_arm = "M 106 102 Q 100 124 92 126"
        l_hand = (74, 126)
        r_hand = (90, 126)
    elif arm_pose == "waving":
        l_arm = "M 54 102 Q 44 126 47 146"
        r_arm = "M 106 102 Q 130 82 134 56"
        l_hand = (47, 148)
        r_hand = (134, 54)
    elif arm_pose == "talk":
        l_arm = "M 54 102 Q 42 124 47 142"
        r_arm = "M 106 102 Q 122 118 126 106"
        l_hand = (47, 144)
        r_hand = (127, 104)
    else:
        l_arm = "M 54 102 Q 44 126 47 146"
        r_arm = "M 106 102 Q 116 126 113 146"
        l_hand = (47, 148)
        r_hand = (113, 148)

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

    tray_svg = ""
    if arm_pose == "serving":
        tray_svg = (
            '<ellipse cx="82" cy="127" rx="22" ry="6" fill="#fef3c7" stroke="#d97706" stroke-width="1.8"/>'
            '<circle cx="76" cy="124" r="4.5" fill="#ffffff" stroke="#cbd5e1" stroke-width="1"/>'
            '<circle cx="86" cy="124" r="4.5" fill="#ffffff" stroke="#cbd5e1" stroke-width="1"/>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{MOTHER_W}" height="{MOTHER_H}" viewBox="0 0 {MOTHER_W} {MOTHER_H}">
  <defs>
    <linearGradient id="mSkin" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#f7c59f"/>
      <stop offset="100%" stop-color="#e7a977"/>
    </linearGradient>
    <linearGradient id="kurtaGrad" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#e05a47"/>
      <stop offset="100%" stop-color="#b93829"/>
    </linearGradient>
  </defs>
  <ellipse cx="80" cy="216" rx="34" ry="7" fill="#000000" fill-opacity="0.16"/>
  <g transform="translate(0, {dy})">
    <!-- Footwear -->
    <rect x="61" y="200" width="16" height="9" rx="4.5" fill="#7c2d12" stroke="#2c1d18" stroke-width="1.6"/>
    <rect x="83" y="200" width="16" height="9" rx="4.5" fill="#7c2d12" stroke="#2c1d18" stroke-width="1.6"/>
    <!-- Salwar -->
    <path d="M 60 164 L 78 164 L 75 202 L 62 202 Z" fill="#fef3c7" stroke="#b45309" stroke-width="1.8"/>
    <path d="M 82 164 L 100 164 L 98 202 L 85 202 Z" fill="#fef3c7" stroke="#b45309" stroke-width="1.8"/>
    <!-- Arms -->
    <path d="{l_arm}" fill="none" stroke="#f0b688" stroke-width="8.5" stroke-linecap="round"/>
    <circle cx="{l_hand[0]}" cy="{l_hand[1]}" r="5.8" fill="#f7c59f" stroke="#2c1d18" stroke-width="1.6"/>
    <path d="{r_arm}" fill="none" stroke="#f0b688" stroke-width="8.5" stroke-linecap="round"/>
    <circle cx="{r_hand[0]}" cy="{r_hand[1]}" r="5.8" fill="#f7c59f" stroke="#2c1d18" stroke-width="1.6"/>
    <!-- Kurta & Dupatta -->
    <path d="M 54 94 Q 80 88 106 94 L 112 174 L 48 174 Z" fill="url(#kurtaGrad)" stroke="#2c1d18" stroke-width="2.1" stroke-linejoin="round"/>
    <path d="M 52 169 L 108 169" stroke="#fbbf24" stroke-width="3"/>
    <path d="M 56 94 Q 76 124 108 142 L 104 152 Q 68 132 52 100 Z" fill="#fde68a" fill-opacity="0.92" stroke="#d97706" stroke-width="1.5"/>
    {tray_svg}
    <!-- Neck -->
    <rect x="74" y="80" width="12" height="14" rx="5" fill="#e7a977" stroke="#2c1d18" stroke-width="1.6"/>
    <!-- Head & Hair Bun -->
    <g transform="rotate({head_tilt}, 80, 58)">
      <circle cx="80" cy="30" r="14" fill="#1f1e24" stroke="#111115" stroke-width="1.8"/>
      <circle cx="54" cy="60" r="5" fill="#e7a977" stroke="#2c1d18" stroke-width="1.6"/>
      <circle cx="106" cy="60" r="5" fill="#e7a977" stroke="#2c1d18" stroke-width="1.6"/>
      <ellipse cx="80" cy="58" rx="25" ry="26" fill="url(#mSkin)" stroke="#2c1d18" stroke-width="2.1"/>
      <path d="M 54 55 Q 55 27 80 27 Q 105 27 106 55 Q 98 39 80 39 Q 62 39 54 55 Z" fill="#1f1e24" stroke="#111115" stroke-width="1.8"/>
      <circle cx="80" cy="49" r="2.2" fill="#dc2626"/>
      <ellipse cx="62" cy="66" rx="4" ry="2.2" fill="#f28482" fill-opacity="0.4"/>
      <ellipse cx="98" cy="66" rx="4" ry="2.2" fill="#f28482" fill-opacity="0.4"/>
      {brows_svg}
      {eyes_svg}
      <path d="M 78.5 65 Q 80 68 81.5 65" fill="none" stroke="#c98656" stroke-width="1.6" stroke-linecap="round"/>
      {mouth_svg}
    </g>
  </g>
</svg>
'''


def register_mother_costumes(
    registry: AssetRegistry,
    *,
    include_home_costumes: bool = False,
) -> list[RegisteredAsset]:
    """Register all 12 aligned SVG costumes for Mother."""
    specs: list[tuple[str, dict]] = [
        ("mother_idle", {"dy": 0}),
        ("mother_blink", {"eye_mode": "blink"}),
        ("mother_smiling", {"mouth_mode": "happy", "dy": -1}),
        ("mother_talking_1", {"mouth_mode": "talk_1", "arm_pose": "talk"}),
        ("mother_talking_2", {"mouth_mode": "talk_2", "arm_pose": "talk", "dy": -1}),
        ("mother_talking_3", {"mouth_mode": "talk_3"}),
        ("mother_calling", {"mouth_mode": "talk_2", "arm_pose": "calling"}),
        ("mother_pointing", {"mouth_mode": "talk_1", "arm_pose": "pointing"}),
        ("mother_questioning", {"brow_mode": "question", "mouth_mode": "question", "arm_pose": "question", "head_tilt": -3}),
        ("mother_serving", {"mouth_mode": "happy", "arm_pose": "serving"}),
        ("mother_happy", {"eye_mode": "happy", "mouth_mode": "happy", "dy": -2}),
        ("mother_waving", {"eye_mode": "happy", "mouth_mode": "happy", "arm_pose": "waving"}),
    ]
    if include_home_costumes:
        specs.extend(
            [
                ("mother_welcoming", {"eye_mode": "happy", "mouth_mode": "happy", "arm_pose": "waving", "dy": -1}),
                ("mother_home_seated", {"mouth_mode": "happy", "dy": 4}),
                ("mother_proud", {"eye_mode": "happy", "mouth_mode": "happy", "arm_pose": "talk", "dy": -1}),
                ("mother_explaining", {"mouth_mode": "talk_1", "arm_pose": "pointing"}),
                ("mother_encouraging", {"eye_mode": "happy", "mouth_mode": "talk_2", "arm_pose": "calling", "dy": -1}),
            ]
        )
    return [
        registry.register_svg_text(name, _mother_svg(**kwargs), MOTHER_CX, MOTHER_CY)
        for name, kwargs in specs
    ]
