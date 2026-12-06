"""High-quality 2D storybook cartoon SVG character rig for Aarav (18 aligned costumes)."""

from __future__ import annotations

from src.assets.registry import AssetRegistry, RegisteredAsset

AARAV_WIDTH = 160
AARAV_HEIGHT = 220
AARAV_CX = 80
AARAV_CY = 110


def _aarav_svg(
    *,
    eye_mode: str = "normal",
    mouth_mode: str = "smile",
    brow_mode: str = "normal",
    arm_pose: str = "idle",
    leg_pose: str = "stand",
    body_dy: float = 0.0,
    head_tilt: float = 0.0,
    toothbrush: bool = False,
    brush_dx: float = 0.0,
    school_uniform: bool = False,
    show_backpack: bool = True,
    magnifying_glass: bool = False,
) -> str:
    """Render a consistent full-body cartoon SVG frame for Aarav."""
    # Leg coordinates (feet anchored near y=206)
    if leg_pose == "walk_a":
        l_leg = "M 67 146 L 56 184 L 68 186 L 76 148 Z"
        r_leg = "M 86 146 L 98 184 L 109 182 L 95 146 Z"
        l_shoe = (52, 184, -8)
        r_shoe = (96, 181, 8)
    elif leg_pose == "walk_b":
        l_leg = "M 67 146 L 63 184 L 74 185 L 77 148 Z"
        r_leg = "M 86 146 L 90 183 L 101 182 L 95 146 Z"
        l_shoe = (60, 183, 0)
        r_shoe = (88, 181, 0)
    elif leg_pose == "walk_c":
        l_leg = "M 67 146 L 96 184 L 107 181 L 78 146 Z"
        r_leg = "M 86 146 L 57 183 L 68 186 L 95 146 Z"
        l_shoe = (94, 181, 8)
        r_shoe = (53, 183, -8)
    elif leg_pose == "sitting":
        l_leg = "M 64 146 L 44 156 L 44 184 L 56 184 L 56 164 L 74 152 Z"
        r_leg = "M 86 146 L 66 156 L 66 184 L 78 184 L 78 164 L 96 152 Z"
        l_shoe = (36, 182, 0)
        r_shoe = (58, 182, 0)
    elif leg_pose == "sitting_right":
        # Seated facing right toward the dining table: thighs forward-right, knees bent, feet down
        l_leg = "M 66 144 L 98 148 L 102 184 L 90 184 L 87 158 L 66 156 Z"
        r_leg = "M 78 144 L 110 148 L 114 184 L 102 184 L 99 158 L 78 156 Z"
        l_shoe = (88, 182, 0)
        r_shoe = (100, 182, 0)
    elif leg_pose == "step_up_1":
        l_leg = "M 66 146 L 63 186 L 75 186 L 77 146 Z"
        r_leg = "M 84 146 L 92 168 L 104 166 L 95 144 Z"
        l_shoe = (59, 184, 0)
        r_shoe = (90, 164, -10)
    elif leg_pose == "step_up_2":
        l_leg = "M 66 146 L 58 172 L 70 172 L 77 146 Z"
        r_leg = "M 84 146 L 86 176 L 98 176 L 95 146 Z"
        l_shoe = (56, 170, 0)
        r_shoe = (84, 174, 0)
    else:
        l_leg = "M 66 146 L 63 186 L 75 186 L 77 146 Z"
        r_leg = "M 84 146 L 86 186 L 98 186 L 95 146 Z"
        l_shoe = (59, 184, 0)
        r_shoe = (85, 184, 0)

    # Arm paths
    if arm_pose == "idle_2":
        l_arm = "M 54 102 Q 42 124 46 144"
        r_arm = "M 106 102 Q 118 124 114 144"
        l_hand = (46, 146)
        r_hand = (114, 146)
    elif arm_pose == "wave":
        l_arm = "M 54 102 Q 43 124 47 142"
        r_arm = "M 106 102 Q 128 84 134 62"
        l_hand = (47, 144)
        r_hand = (134, 60)
    elif arm_pose == "talk":
        l_arm = "M 54 102 Q 42 122 48 140"
        r_arm = "M 106 102 Q 124 116 128 104"
        l_hand = (48, 142)
        r_hand = (129, 102)
    elif arm_pose == "surprised":
        l_arm = "M 54 102 Q 36 86 34 66"
        r_arm = "M 106 102 Q 124 86 126 66"
        l_hand = (34, 64)
        r_hand = (126, 64)
    elif arm_pose == "think":
        l_arm = "M 54 102 Q 44 124 49 142"
        r_arm = "M 106 102 Q 116 112 94 90"
        l_hand = (49, 144)
        r_hand = (92, 88)
    elif arm_pose == "stretch":
        l_arm = "M 54 100 Q 44 68 56 42"
        r_arm = "M 106 100 Q 116 68 104 42"
        l_hand = (56, 40)
        r_hand = (104, 40)
    elif arm_pose == "walk_a":
        l_arm = "M 54 102 Q 40 120 38 138"
        r_arm = "M 106 102 Q 122 118 126 134"
        l_hand = (38, 140)
        r_hand = (126, 136)
    elif arm_pose == "walk_c":
        l_arm = "M 54 102 Q 62 120 64 138"
        r_arm = "M 106 102 Q 96 120 94 138"
        l_hand = (64, 140)
        r_hand = (94, 140)
    elif arm_pose == "brush":
        l_arm = "M 54 102 Q 44 124 48 142"
        r_arm = f"M 106 102 Q 122 104 {102 + brush_dx} 84"
        l_hand = (48, 144)
        r_hand = (102 + brush_dx, 83)
    elif arm_pose == "reach":
        l_arm = "M 54 102 Q 44 122 48 140"
        r_arm = "M 106 102 Q 124 106 138 114"
        l_hand = (48, 142)
        r_hand = (140, 114)
    elif arm_pose == "eat_1":
        l_arm = "M 54 102 Q 44 122 48 140"
        r_arm = "M 106 102 Q 120 112 114 126"
        l_hand = (48, 142)
        r_hand = (114, 128)
    elif arm_pose == "eat_2":
        l_arm = "M 54 102 Q 44 122 48 140"
        r_arm = "M 106 102 Q 116 96 94 82"
        l_hand = (48, 142)
        r_hand = (92, 80)
    elif arm_pose in ("show_hands", "look_hands"):
        l_arm = "M 54 102 Q 44 106 54 96"
        r_arm = "M 106 102 Q 116 106 106 96"
        l_hand = (54, 94)
        r_hand = (106, 94)
    elif arm_pose in ("wash_1", "wash_2", "wash_3", "dry_hands"):
        dx = -5 if arm_pose == "wash_1" else (5 if arm_pose == "wash_3" else 0)
        l_arm = f"M 54 102 Q 62 114 {74 + dx} 112"
        r_arm = f"M 106 102 Q 98 114 {86 + dx} 112"
        l_hand = (74 + dx, 112)
        r_hand = (86 + dx, 112)
    elif arm_pose == "raise_hand":
        l_arm = "M 54 102 Q 44 123 47 142"
        r_arm = "M 106 102 Q 126 76 122 44"
        l_hand = (47, 144)
        r_hand = (122, 42)
    elif arm_pose == "clap":
        l_arm = "M 54 102 Q 62 114 75 108"
        r_arm = "M 106 102 Q 98 114 85 108"
        l_hand = (76, 108)
        r_hand = (84, 108)
    else:
        l_arm = "M 54 102 Q 44 123 47 142"
        r_arm = "M 106 102 Q 116 123 113 142"
        l_hand = (47, 144)
        r_hand = (113, 144)

    # Eyes
    if eye_mode in ("blink", "sleep"):
        eyes_svg = (
            '<path d="M 62 63 Q 67 67 72 63" fill="none" stroke="#2c1d18" stroke-width="2.6" stroke-linecap="round"/>\n'
            '<path d="M 88 63 Q 93 67 98 63" fill="none" stroke="#2c1d18" stroke-width="2.6" stroke-linecap="round"/>'
        )
    elif eye_mode == "surprised":
        eyes_svg = (
            '<ellipse cx="67" cy="61" rx="6.5" ry="7.5" fill="#ffffff" stroke="#2c1d18" stroke-width="1.8"/>\n'
            '<circle cx="67.5" cy="61.5" r="3.4" fill="#3b2316"/>\n'
            '<circle cx="69" cy="59.5" r="1.3" fill="#ffffff"/>\n'
            '<ellipse cx="93" cy="61" rx="6.5" ry="7.5" fill="#ffffff" stroke="#2c1d18" stroke-width="1.8"/>\n'
            '<circle cx="92.5" cy="61.5" r="3.4" fill="#3b2316"/>\n'
            '<circle cx="94" cy="59.5" r="1.3" fill="#ffffff"/>'
        )
    elif eye_mode == "happy":
        eyes_svg = (
            '<path d="M 61 63 Q 67 57 73 63" fill="none" stroke="#2c1d18" stroke-width="2.8" stroke-linecap="round"/>\n'
            '<path d="M 87 63 Q 93 57 99 63" fill="none" stroke="#2c1d18" stroke-width="2.8" stroke-linecap="round"/>'
        )
    else:
        eyes_svg = (
            '<ellipse cx="67" cy="62" rx="5.5" ry="6.2" fill="#ffffff" stroke="#2c1d18" stroke-width="1.6"/>\n'
            '<circle cx="68" cy="62.5" r="3.5" fill="#3b2316"/>\n'
            '<circle cx="69.3" cy="60.6" r="1.3" fill="#ffffff"/>\n'
            '<ellipse cx="93" cy="62" rx="5.5" ry="6.2" fill="#ffffff" stroke="#2c1d18" stroke-width="1.6"/>\n'
            '<circle cx="92" cy="62.5" r="3.5" fill="#3b2316"/>\n'
            '<circle cx="93.3" cy="60.6" r="1.3" fill="#ffffff"/>'
        )

    # Eyebrows
    if brow_mode == "surprised":
        brows_svg = (
            '<path d="M 60 50 Q 67 46 74 50" fill="none" stroke="#1e1b18" stroke-width="2.4" stroke-linecap="round"/>\n'
            '<path d="M 86 50 Q 93 46 100 50" fill="none" stroke="#1e1b18" stroke-width="2.4" stroke-linecap="round"/>'
        )
    elif brow_mode == "think":
        brows_svg = (
            '<path d="M 60 53 Q 67 50 74 52" fill="none" stroke="#1e1b18" stroke-width="2.4" stroke-linecap="round"/>\n'
            '<path d="M 86 50 Q 93 47 100 51" fill="none" stroke="#1e1b18" stroke-width="2.4" stroke-linecap="round"/>'
        )
    else:
        brows_svg = (
            '<path d="M 60 53 Q 67 50 74 53" fill="none" stroke="#1e1b18" stroke-width="2.3" stroke-linecap="round"/>\n'
            '<path d="M 86 53 Q 93 50 100 53" fill="none" stroke="#1e1b18" stroke-width="2.3" stroke-linecap="round"/>'
        )

    # Mouth
    if mouth_mode == "talk_1":
        mouth_svg = '<ellipse cx="80" cy="79" rx="5.5" ry="4" fill="#8d2b2b" stroke="#2c1d18" stroke-width="1.8"/>'
    elif mouth_mode == "talk_2":
        mouth_svg = (
            '<path d="M 72 76 Q 80 86 88 76 Z" fill="#8d2b2b" stroke="#2c1d18" stroke-width="1.8"/>\n'
            '<path d="M 74 77 L 86 77" stroke="#ffffff" stroke-width="2" stroke-linecap="round"/>'
        )
    elif mouth_mode == "talk_3":
        mouth_svg = '<ellipse cx="80" cy="79" rx="4" ry="5.5" fill="#8d2b2b" stroke="#2c1d18" stroke-width="1.8"/>'
    elif mouth_mode == "surprised":
        mouth_svg = '<ellipse cx="80" cy="80" rx="5" ry="6.5" fill="#8d2b2b" stroke="#2c1d18" stroke-width="1.8"/>'
    elif mouth_mode == "happy":
        mouth_svg = (
            '<path d="M 70 75 Q 80 87 90 75 Z" fill="#8d2b2b" stroke="#2c1d18" stroke-width="1.8"/>\n'
            '<path d="M 73 76 L 87 76" stroke="#ffffff" stroke-width="2.2" stroke-linecap="round"/>'
        )
    elif mouth_mode == "sleep":
        mouth_svg = '<path d="M 75 78 Q 80 80 85 78" fill="none" stroke="#2c1d18" stroke-width="2" stroke-linecap="round"/>'
    elif mouth_mode == "think":
        mouth_svg = '<path d="M 74 79 Q 80 77 86 79" fill="none" stroke="#2c1d18" stroke-width="2.2" stroke-linecap="round"/>'
    elif mouth_mode == "teeth_smile":
        mouth_svg = (
            '<path d="M 69 75 Q 80 86 91 75 Z" fill="#ffffff" stroke="#2c1d18" stroke-width="1.8"/>\n'
            '<line x1="72" y1="79" x2="88" y2="79" stroke="#cbd5e1" stroke-width="1.1"/>'
        )
    elif mouth_mode == "open_examine":
        mouth_svg = (
            '<ellipse cx="80" cy="79" rx="7.5" ry="6.2" fill="#8d2b2b" stroke="#2c1d18" stroke-width="1.8"/>\n'
            '<path d="M 74 75 L 86 75" stroke="#ffffff" stroke-width="2.4" stroke-linecap="round"/>\n'
            '<path d="M 75 83 L 85 83" stroke="#ffffff" stroke-width="2.2" stroke-linecap="round"/>'
        )
    else:
        mouth_svg = '<path d="M 72 76 Q 80 83 88 76" fill="none" stroke="#2c1d18" stroke-width="2.4" stroke-linecap="round"/>'

    brush_svg = ""
    if toothbrush:
        bx = 96 + brush_dx
        brush_svg = (
            f'<g transform="translate({bx}, 76) rotate(-18)">\n'
            '  <rect x="-18" y="0" width="32" height="5" rx="2.5" fill="#ff9f1c" stroke="#2c1d18" stroke-width="1.4"/>\n'
            '  <rect x="-18" y="-5" width="10" height="5" rx="1.5" fill="#ffffff" stroke="#2c1d18" stroke-width="1.2"/>\n'
            '</g>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{AARAV_WIDTH}" height="{AARAV_HEIGHT}" viewBox="0 0 {AARAV_WIDTH} {AARAV_HEIGHT}">
  <defs>
    <linearGradient id="skinGrad" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#f7c59f"/>
      <stop offset="100%" stop-color="#e7a977"/>
    </linearGradient>
    <linearGradient id="shirtGrad" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#38b2ac"/>
      <stop offset="100%" stop-color="#228b86"/>
    </linearGradient>
    <linearGradient id="shortsGrad" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#2b4c7e"/>
      <stop offset="100%" stop-color="#1d3557"/>
    </linearGradient>
  </defs>
  <ellipse cx="80" cy="206" rx="34" ry="7" fill="#000000" fill-opacity="0.16"/>
  <g transform="translate(0, {body_dy})">
    <!-- Legs -->
    <path d="{l_leg}" fill="url(#skinGrad)" stroke="#2c1d18" stroke-width="2" stroke-linejoin="round"/>
    <path d="{r_leg}" fill="url(#skinGrad)" stroke="#2c1d18" stroke-width="2" stroke-linejoin="round"/>
    <!-- Shoes -->
    <g transform="translate({l_shoe[0]}, {l_shoe[1]}) rotate({l_shoe[2]})">
      <rect x="0" y="0" width="22" height="11" rx="5.5" fill="{"#1f2937" if school_uniform else "#2a9d8f"}" stroke="#2c1d18" stroke-width="2"/>
      <path d="M 2 9 L 20 9" stroke="{"#4b5563" if school_uniform else "#ffffff"}" stroke-width="2.5" stroke-linecap="round"/>
    </g>
    <g transform="translate({r_shoe[0]}, {r_shoe[1]}) rotate({r_shoe[2]})">
      <rect x="0" y="0" width="22" height="11" rx="5.5" fill="{"#1f2937" if school_uniform else "#2a9d8f"}" stroke="#2c1d18" stroke-width="2"/>
      <path d="M 2 9 L 20 9" stroke="{"#4b5563" if school_uniform else "#ffffff"}" stroke-width="2.5" stroke-linecap="round"/>
    </g>
    <!-- Shorts / Trousers -->
    {('<path d="M 57 132 L 103 132 L 104 176 L 83 176 L 80 144 L 77 176 L 56 176 Z" fill="url(#shortsGrad)" stroke="#2c1d18" stroke-width="2" stroke-linejoin="round"/>' if school_uniform else '<path d="M 57 132 L 103 132 L 106 156 L 83 156 L 80 144 L 77 156 L 54 156 Z" fill="url(#shortsGrad)" stroke="#2c1d18" stroke-width="2" stroke-linejoin="round"/>')}
    <!-- Backpack (behind shoulders when in school uniform and wearing backpack) -->
    {('<rect x="44" y="96" width="72" height="40" rx="12" fill="#f59e0b" stroke="#92400e" stroke-width="2"/>' if (school_uniform and show_backpack) else '')}
    <!-- Arms -->
    <path d="{l_arm}" fill="none" stroke="#e7a977" stroke-width="11" stroke-linecap="round"/>
    <path d="{l_arm}" fill="none" stroke="#2c1d18" stroke-width="13" stroke-linecap="round" opacity="0.15"/>
    <path d="{l_arm}" fill="none" stroke="#f0b688" stroke-width="9" stroke-linecap="round"/>
    <circle cx="{l_hand[0]}" cy="{l_hand[1]}" r="6.5" fill="#f7c59f" stroke="#2c1d18" stroke-width="1.8"/>
    <path d="{r_arm}" fill="none" stroke="#2c1d18" stroke-width="13" stroke-linecap="round" opacity="0.15"/>
    <path d="{r_arm}" fill="none" stroke="#f0b688" stroke-width="9" stroke-linecap="round"/>
    <circle cx="{r_hand[0]}" cy="{r_hand[1]}" r="6.5" fill="#f7c59f" stroke="#2c1d18" stroke-width="1.8"/>
    <!-- Torso / Shirt -->
    {('<path d="M 54 96 Q 80 90 106 96 L 104 136 L 56 136 Z" fill="#f8fafc" stroke="#2c1d18" stroke-width="2.2" stroke-linejoin="round"/><polygon points="75,98 85,98 83,128 80,132 77,128" fill="#dc2626" stroke="#7f1d1d" stroke-width="1.2"/>' + ('<path d="M 62 96 L 62 136 M 98 96 L 98 136" stroke="#f59e0b" stroke-width="4" stroke-linecap="round"/>' if show_backpack else '') if school_uniform else '<path d="M 54 96 Q 80 90 106 96 L 104 136 L 56 136 Z" fill="url(#shirtGrad)" stroke="#2c1d18" stroke-width="2.2" stroke-linejoin="round"/><path d="M 68 95 L 80 105 L 92 95" fill="none" stroke="#ffffff" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/><rect x="86" y="108" width="11" height="10" rx="2.5" fill="#4fd1c5" stroke="#1d4e4f" stroke-width="1.3"/>')}
    {('<g transform="translate(124, 96)"><line x1="0" y1="8" x2="10" y2="-6" stroke="#78350f" stroke-width="4" stroke-linecap="round"/><circle cx="15" cy="-12" r="10" fill="#bae6fd" fill-opacity="0.7" stroke="#0369a1" stroke-width="2.5"/></g>' if magnifying_glass else '')}
    <!-- Neck -->
    <rect x="74" y="84" width="12" height="14" rx="5" fill="#e7a977" stroke="#2c1d18" stroke-width="1.8"/>
    <!-- Head -->
    <g transform="rotate({head_tilt}, 80, 64)">
      <circle cx="52" cy="64" r="6" fill="#e7a977" stroke="#2c1d18" stroke-width="1.8"/>
      <circle cx="108" cy="64" r="6" fill="#e7a977" stroke="#2c1d18" stroke-width="1.8"/>
      <ellipse cx="80" cy="61" rx="28" ry="29" fill="url(#skinGrad)" stroke="#2c1d18" stroke-width="2.2"/>
      <ellipse cx="61" cy="70" rx="4.5" ry="2.6" fill="#f28482" fill-opacity="0.45"/>
      <ellipse cx="99" cy="70" rx="4.5" ry="2.6" fill="#f28482" fill-opacity="0.45"/>
      <!-- Hair -->
      <path d="M 51 56 Q 50 25 80 24 Q 110 25 109 56 Q 103 41 90 40 Q 82 34 70 41 Q 58 41 51 56 Z" fill="#1f1e24" stroke="#111115" stroke-width="2" stroke-linejoin="round"/>
      <path d="M 65 32 Q 79 27 93 33" fill="none" stroke="#454352" stroke-width="2.5" stroke-linecap="round"/>
      {brows_svg}
      {eyes_svg}
      <path d="M 78 69 Q 80 72 82 69" fill="none" stroke="#c98656" stroke-width="1.8" stroke-linecap="round"/>
      {mouth_svg}
      {brush_svg}
    </g>
  </g>
</svg>
'''


def _aarav_back_svg() -> str:
    """Render Aarav from behind (standing at the bathroom sink looking into the mirror)."""
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{AARAV_WIDTH}" height="{AARAV_HEIGHT}" viewBox="0 0 {AARAV_WIDTH} {AARAV_HEIGHT}">
  <ellipse cx="80" cy="206" rx="34" ry="7" fill="#000000" fill-opacity="0.16"/>
  <path d="M 66 146 L 63 186 L 75 186 L 77 146 Z" fill="#e7a977" stroke="#2c1d18" stroke-width="2"/>
  <path d="M 84 146 L 86 186 L 98 186 L 95 146 Z" fill="#e7a977" stroke="#2c1d18" stroke-width="2"/>
  <rect x="59" y="184" width="22" height="11" rx="5.5" fill="#2a9d8f" stroke="#2c1d18" stroke-width="2"/>
  <rect x="85" y="184" width="22" height="11" rx="5.5" fill="#2a9d8f" stroke="#2c1d18" stroke-width="2"/>
  <path d="M 57 132 L 103 132 L 106 156 L 83 156 L 80 144 L 77 156 L 54 156 Z" fill="#1d3557" stroke="#2c1d18" stroke-width="2"/>
  <path d="M 54 102 Q 45 123 48 142" fill="none" stroke="#e7a977" stroke-width="9" stroke-linecap="round"/>
  <path d="M 106 102 Q 115 123 112 142" fill="none" stroke="#e7a977" stroke-width="9" stroke-linecap="round"/>
  <path d="M 54 96 Q 80 90 106 96 L 104 136 L 56 136 Z" fill="#2a9d8f" stroke="#2c1d18" stroke-width="2.2"/>
  <rect x="74" y="84" width="12" height="14" rx="5" fill="#e7a977" stroke="#2c1d18" stroke-width="1.8"/>
  <circle cx="52" cy="64" r="5.5" fill="#e7a977" stroke="#2c1d18" stroke-width="1.8"/>
  <circle cx="108" cy="64" r="5.5" fill="#e7a977" stroke="#2c1d18" stroke-width="1.8"/>
  <ellipse cx="80" cy="59" rx="28" ry="29" fill="#1f1e24" stroke="#111115" stroke-width="2.2"/>
  <path d="M 62 34 Q 80 28 98 34" fill="none" stroke="#454352" stroke-width="2.5" stroke-linecap="round"/>
</svg>
'''


def register_aarav_costumes(
    registry: AssetRegistry,
    *,
    include_mirror_costumes: bool = False,
    include_breakfast_costumes: bool = False,
    include_v3_costumes: bool = False,
    include_school_costumes: bool = False,
    include_home_costumes: bool = False,
) -> list[RegisteredAsset]:
    """Register all aligned SVG costumes for Aarav (18 core + 5 optional mirror costumes)."""
    specs: list[tuple[str, dict]] = [
        ("aarav_idle_1", {"body_dy": 0}),
        ("aarav_idle_2", {"arm_pose": "idle_2", "body_dy": -1.5}),
        ("aarav_blink", {"eye_mode": "blink"}),
        ("aarav_happy", {"eye_mode": "happy", "mouth_mode": "happy", "arm_pose": "wave", "body_dy": -2}),
        ("aarav_talking_1", {"mouth_mode": "talk_1", "arm_pose": "talk"}),
        ("aarav_talking_2", {"mouth_mode": "talk_2", "arm_pose": "talk", "body_dy": -1}),
        ("aarav_talking_3", {"mouth_mode": "talk_3", "arm_pose": "idle_2"}),
        ("aarav_walk_1", {"leg_pose": "walk_a", "arm_pose": "walk_a", "body_dy": -1.5}),
        ("aarav_walk_2", {"leg_pose": "walk_b", "arm_pose": "idle"}),
        ("aarav_walk_3", {"leg_pose": "walk_c", "arm_pose": "walk_c", "body_dy": -1.5}),
        ("aarav_walk_4", {"leg_pose": "walk_b", "arm_pose": "idle_2"}),
        ("aarav_surprised", {"eye_mode": "surprised", "brow_mode": "surprised", "mouth_mode": "surprised", "arm_pose": "surprised"}),
        ("aarav_thinking", {"brow_mode": "think", "mouth_mode": "think", "arm_pose": "think", "head_tilt": -4}),
        ("aarav_sleeping", {"eye_mode": "sleep", "mouth_mode": "sleep", "head_tilt": 6, "body_dy": 3}),
        ("aarav_stretching", {"eye_mode": "happy", "mouth_mode": "talk_3", "arm_pose": "stretch", "body_dy": -3}),
        ("aarav_brushing_1", {"mouth_mode": "talk_1", "arm_pose": "brush", "toothbrush": True, "brush_dx": -4}),
        ("aarav_brushing_2", {"mouth_mode": "talk_2", "arm_pose": "brush", "toothbrush": True, "brush_dx": 2}),
        ("aarav_brushing_3", {"mouth_mode": "talk_1", "arm_pose": "brush", "toothbrush": True, "brush_dx": 7}),
    ]
    assets = [
        registry.register_svg_text(name, _aarav_svg(**kwargs), AARAV_CX, AARAV_CY)
        for name, kwargs in specs
    ]
    if include_mirror_costumes:
        mirror_specs: list[tuple[str, dict]] = [
            ("aarav_facing_mirror", {"body_dy": 0}),
            ("aarav_smiling_teeth", {"mouth_mode": "teeth_smile"}),
            ("aarav_open_mouth", {"mouth_mode": "open_examine"}),
            ("aarav_examining_teeth", {"eye_mode": "surprised", "mouth_mode": "teeth_smile", "head_tilt": -3}),
        ]
        assets.append(registry.register_svg_text("aarav_back_view", _aarav_back_svg(), AARAV_CX, AARAV_CY))
        for name, kwargs in mirror_specs:
            assets.append(registry.register_svg_text(name, _aarav_svg(**kwargs), AARAV_CX, AARAV_CY))
    if include_breakfast_costumes:
        bf_specs: list[tuple[str, dict]] = [
            ("aarav_sitting", {"leg_pose": "sitting", "body_dy": 8}),
            ("aarav_reaching_for_food", {"leg_pose": "sitting", "arm_pose": "reach", "body_dy": 8}),
            ("aarav_eating_1", {"leg_pose": "sitting", "arm_pose": "eat_1", "mouth_mode": "talk_1", "body_dy": 8}),
            ("aarav_eating_2", {"leg_pose": "sitting", "arm_pose": "eat_2", "mouth_mode": "happy", "eye_mode": "happy", "body_dy": 8}),
            ("aarav_showing_hands", {"arm_pose": "show_hands"}),
            ("aarav_looking_at_hands", {"arm_pose": "look_hands", "head_tilt": 5, "brow_mode": "think"}),
            ("aarav_confused", {"brow_mode": "think", "mouth_mode": "think", "arm_pose": "think", "head_tilt": -4}),
            ("aarav_handwashing_1", {"arm_pose": "wash_1", "mouth_mode": "happy"}),
            ("aarav_handwashing_2", {"arm_pose": "wash_2", "mouth_mode": "talk_1"}),
            ("aarav_handwashing_3", {"arm_pose": "wash_3", "mouth_mode": "happy"}),
            ("aarav_drying_hands", {"arm_pose": "dry_hands", "eye_mode": "happy", "mouth_mode": "happy"}),
            ("aarav_school_uniform_idle", {"school_uniform": True}),
            ("aarav_school_uniform_happy", {"school_uniform": True, "eye_mode": "happy", "mouth_mode": "happy", "arm_pose": "wave", "body_dy": -2}),
            ("aarav_school_uniform_walk_1", {"school_uniform": True, "leg_pose": "walk_a", "arm_pose": "walk_a", "body_dy": -1.5}),
            ("aarav_school_uniform_walk_2", {"school_uniform": True, "leg_pose": "walk_b", "arm_pose": "idle"}),
            ("aarav_school_uniform_walk_3", {"school_uniform": True, "leg_pose": "walk_c", "arm_pose": "walk_c", "body_dy": -1.5}),
            ("aarav_school_uniform_walk_4", {"school_uniform": True, "leg_pose": "walk_b", "arm_pose": "idle_2"}),
        ]
        for name, kwargs in bf_specs:
            assets.append(registry.register_svg_text(name, _aarav_svg(**kwargs), AARAV_CX, AARAV_CY))
    if include_v3_costumes:
        v3_specs: list[tuple[str, dict]] = [
            ("aarav_sitting_down", {"leg_pose": "sitting_right", "body_dy": 4}),
            ("aarav_seated_idle", {"leg_pose": "sitting_right", "body_dy": 8}),
            ("aarav_seated_reaching", {"leg_pose": "sitting_right", "arm_pose": "reach", "body_dy": 8}),
            ("aarav_seated_eating_1", {"leg_pose": "sitting_right", "arm_pose": "eat_1", "mouth_mode": "talk_1", "body_dy": 8}),
            ("aarav_seated_eating_2", {"leg_pose": "sitting_right", "arm_pose": "eat_2", "mouth_mode": "happy", "eye_mode": "happy", "body_dy": 8}),
            ("aarav_seated_happy", {"leg_pose": "sitting_right", "eye_mode": "happy", "mouth_mode": "happy", "body_dy": 8}),
            ("aarav_standing_up", {"leg_pose": "walk_b", "arm_pose": "idle_2", "body_dy": 2}),
            ("aarav_step_up_1", {"leg_pose": "step_up_1", "arm_pose": "walk_a", "body_dy": -2}),
            ("aarav_step_up_2", {"leg_pose": "step_up_2", "arm_pose": "idle_2", "body_dy": -4}),
            ("aarav_standing_on_stool", {"body_dy": 0}),
            ("aarav_facing_mirror_elevated", {"mouth_mode": "teeth_smile"}),
            ("aarav_step_down_1", {"leg_pose": "step_up_2", "arm_pose": "idle_2", "body_dy": -2}),
            ("aarav_step_down_2", {"leg_pose": "step_up_1", "arm_pose": "idle", "body_dy": 0}),
        ]
        for name, kwargs in v3_specs:
            assets.append(registry.register_svg_text(name, _aarav_svg(**kwargs), AARAV_CX, AARAV_CY))
    if include_school_costumes:
        school_specs: list[tuple[str, dict]] = [
            ("aarav_school_sitting_down", {"school_uniform": True, "show_backpack": False, "leg_pose": "sitting_right", "body_dy": 4}),
            ("aarav_school_seated", {"school_uniform": True, "show_backpack": False, "leg_pose": "sitting_right", "body_dy": 8}),
            ("aarav_school_seated_talking_1", {"school_uniform": True, "show_backpack": False, "leg_pose": "sitting_right", "mouth_mode": "talk_1", "arm_pose": "talk", "body_dy": 8}),
            ("aarav_school_seated_talking_2", {"school_uniform": True, "show_backpack": False, "leg_pose": "sitting_right", "mouth_mode": "talk_2", "arm_pose": "talk", "body_dy": 8}),
            ("aarav_school_raising_hand", {"school_uniform": True, "show_backpack": False, "leg_pose": "sitting_right", "arm_pose": "raise_hand", "mouth_mode": "talk_1", "body_dy": 8}),
            ("aarav_school_thinking", {"school_uniform": True, "show_backpack": False, "leg_pose": "sitting_right", "brow_mode": "think", "arm_pose": "think", "body_dy": 8}),
            ("aarav_school_excited", {"school_uniform": True, "show_backpack": False, "leg_pose": "sitting_right", "eye_mode": "happy", "mouth_mode": "happy", "arm_pose": "wave", "body_dy": 7}),
            ("aarav_school_standing_up", {"school_uniform": True, "show_backpack": False, "leg_pose": "walk_b", "arm_pose": "idle_2", "body_dy": 2}),
            ("aarav_school_clapping", {"school_uniform": True, "show_backpack": False, "leg_pose": "sitting_right", "eye_mode": "happy", "mouth_mode": "happy", "arm_pose": "clap", "body_dy": 8}),
            ("aarav_detective_idle", {"school_uniform": True, "show_backpack": False, "arm_pose": "talk", "magnifying_glass": True}),
            ("aarav_detective_happy", {"school_uniform": True, "show_backpack": False, "eye_mode": "happy", "mouth_mode": "happy", "arm_pose": "talk", "magnifying_glass": True, "body_dy": -2}),
        ]
        for name, kwargs in school_specs:
            assets.append(registry.register_svg_text(name, _aarav_svg(**kwargs), AARAV_CX, AARAV_CY))
    if include_home_costumes:
        home_specs: list[tuple[str, dict]] = [
            ("aarav_school_happy", {"school_uniform": True, "eye_mode": "happy", "mouth_mode": "happy", "arm_pose": "wave", "body_dy": -2}),
            ("aarav_school_talking_1", {"school_uniform": True, "mouth_mode": "talk_1", "arm_pose": "talk"}),
            ("aarav_school_talking_2", {"school_uniform": True, "mouth_mode": "talk_2", "arm_pose": "talk", "body_dy": -1}),
            ("aarav_backpack_remove", {"school_uniform": True, "show_backpack": False, "arm_pose": "idle_2", "head_tilt": -3}),
            ("aarav_home_sitting", {"school_uniform": True, "show_backpack": False, "leg_pose": "sitting", "body_dy": 8}),
            ("aarav_home_seated_talking_1", {"school_uniform": True, "show_backpack": False, "leg_pose": "sitting", "mouth_mode": "talk_1", "arm_pose": "talk", "body_dy": 8}),
            ("aarav_home_seated_talking_2", {"school_uniform": True, "show_backpack": False, "leg_pose": "sitting", "mouth_mode": "talk_2", "arm_pose": "talk", "body_dy": 7}),
            ("aarav_home_excited", {"school_uniform": True, "show_backpack": False, "leg_pose": "sitting", "eye_mode": "happy", "mouth_mode": "happy", "arm_pose": "wave", "body_dy": 7}),
            ("aarav_home_thumbs_up", {"school_uniform": True, "show_backpack": False, "eye_mode": "happy", "mouth_mode": "happy", "arm_pose": "raise_hand", "body_dy": -1}),
        ]
        for name, kwargs in home_specs:
            assets.append(registry.register_svg_text(name, _aarav_svg(**kwargs), AARAV_CX, AARAV_CY))
    return assets
