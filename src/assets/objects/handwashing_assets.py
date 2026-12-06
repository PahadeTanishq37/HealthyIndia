"""High-quality SVG assets for HandZoom, interactive Handwashing Mission, Breakfast & School transition."""

from __future__ import annotations

from src.assets.registry import AssetRegistry, RegisteredAsset


def _hand_svg(side: str, state: str, rot: int = 0) -> str:
    """Render LeftHand or RightHand (dry, wet, soap, clean, or scrub technique pose)."""
    flip = "translate(120, 0) scale(-1, 1)" if side == "right" else ""
    sheen = ""
    if state == "wet":
        sheen = (
            '<ellipse cx="52" cy="84" rx="4" ry="7" fill="#38bdf8" fill-opacity="0.7"/>'
            '<ellipse cx="74" cy="96" rx="3.5" ry="6" fill="#38bdf8" fill-opacity="0.7"/>'
        )
    elif state in ("soap", "palms", "backs", "between", "thumbs", "tips"):
        sheen = (
            '<circle cx="48" cy="80" r="13" fill="#ffffff" fill-opacity="0.92" stroke="#bae6fd" stroke-width="1.6"/>'
            '<circle cx="68" cy="86" r="15" fill="#ffffff" fill-opacity="0.92" stroke="#bae6fd" stroke-width="1.6"/>'
            '<circle cx="58" cy="64" r="11" fill="#e0f2fe" fill-opacity="0.92" stroke="#bae6fd" stroke-width="1.5"/>'
        )
    elif state == "clean":
        sheen = '<path d="M 88 46 L 91 54 L 99 57 L 91 60 L 88 68 L 85 60 L 77 57 L 85 54 Z" fill="#fde047" stroke="#f59e0b" stroke-width="1.2"/>'

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="120" height="140" viewBox="0 0 120 140">
  <g transform="rotate({rot}, 60, 70) {flip}">
    <path d="M 42 134 L 40 100 C 32 95, 22 80, 22 68 C 22 61, 30 60, 35 67 L 40 76 L 38 36 C 38 29, 47 29, 48 36 L 51 64 L 54 24 C 54 17, 63 17, 64 24 L 65 62 L 70 28 C 71 21, 80 22, 80 29 L 78 66 L 86 42 C 88 35, 96 38, 94 45 L 84 96 L 80 134 Z" fill="#f7c59f" stroke="#2c1d18" stroke-width="2.2" stroke-linejoin="round"/>
    <path d="M 48 90 Q 62 96 74 88" fill="none" stroke="#e7a977" stroke-width="2" stroke-linecap="round"/>
    {sheen}
  </g>
</svg>
'''


def register_handwashing_assets(
    registry: AssetRegistry,
    *,
    include_v2_assets: bool = False,
    include_school_card: bool = True,
    include_magnifying_glass: bool = False,
) -> dict[str, list[RegisteredAsset]]:
    """Register all HandZoom, Handwashing, Breakfast-eating, and School-transition SVG assets."""
    magnified_hands_svg = '''<svg xmlns="http://www.w3.org/2000/svg" width="300" height="210" viewBox="0 0 300 210">
  <rect x="4" y="6" width="292" height="198" rx="28" fill="#0f172a" fill-opacity="0.14"/>
  <rect x="2" y="2" width="292" height="198" rx="28" fill="#f0fdf4" fill-opacity="0.92" stroke="#0284c7" stroke-width="3.5"/>
  <!-- Left & Right open palms -->
  <g transform="translate(26, 20) scale(0.95)">
    <path d="M 42 134 L 40 100 C 32 95, 22 80, 22 68 C 22 61, 30 60, 35 67 L 40 76 L 38 36 C 38 29, 47 29, 48 36 L 51 64 L 54 24 C 54 17, 63 17, 64 24 L 65 62 L 70 28 C 71 21, 80 22, 80 29 L 78 66 L 86 42 C 88 35, 96 38, 94 45 L 84 96 L 80 134 Z" fill="#f7c59f" stroke="#2c1d18" stroke-width="2.2"/>
  </g>
  <g transform="translate(274, 20) scale(-0.95, 0.95)">
    <path d="M 42 134 L 40 100 C 32 95, 22 80, 22 68 C 22 61, 30 60, 35 67 L 40 76 L 38 36 C 38 29, 47 29, 48 36 L 51 64 L 54 24 C 54 17, 63 17, 64 24 L 65 62 L 70 28 C 71 21, 80 22, 80 29 L 78 66 L 86 42 C 88 35, 96 38, 94 45 L 84 96 L 80 134 Z" fill="#f7c59f" stroke="#2c1d18" stroke-width="2.2"/>
  </g>
  <rect x="64" y="168" width="172" height="22" rx="11" fill="#e0f2fe" stroke="#7dd3fc" stroke-width="1.5"/>
  <text x="150" y="183" text-anchor="middle" font-family="Arial, sans-serif" font-size="11.5" font-weight="bold" fill="#0369a1">Imaginary magnified view</text>
</svg>
'''

    def tap_svg(on: bool) -> str:
        handle_rot = -32 if on else 0
        glow = '<circle cx="48" cy="20" r="18" fill="#38bdf8" fill-opacity="0.25"/>' if on else ""
        return f'''<svg xmlns="http://www.w3.org/2000/svg" width="96" height="80" viewBox="0 0 96 80">
  {glow}
  <rect x="34" y="42" width="28" height="28" rx="6" fill="#94a3b8" stroke="#334155" stroke-width="2"/>
  <path d="M 48 44 Q 48 22 66 22 Q 78 22 78 38" fill="none" stroke="#cbd5e1" stroke-width="14" stroke-linecap="round"/>
  <path d="M 48 44 Q 48 22 66 22 Q 78 22 78 38" fill="none" stroke="#475569" stroke-width="2" stroke-linecap="round"/>
  <g transform="rotate({handle_rot}, 48, 22)">
    <rect x="30" y="16" width="36" height="9" rx="4.5" fill="#0284c7" stroke="#0f172a" stroke-width="1.8"/>
  </g>
  <rect x="70" y="36" width="16" height="7" rx="2" fill="#64748b" stroke="#334155" stroke-width="1.5"/>
</svg>
'''

    def stream_svg(phase: int) -> str:
        dy = phase * 5
        return f'''<svg xmlns="http://www.w3.org/2000/svg" width="44" height="120" viewBox="0 0 44 120">
  <path d="M 16 0 Q 12 40 16 80 Q 14 100 18 118 L 28 118 Q 32 95 28 75 Q 32 38 28 0 Z" fill="#38bdf8" fill-opacity="0.65" stroke="#0284c7" stroke-width="1.6"/>
  <ellipse cx="22" cy="{18 + dy}" rx="3" ry="6" fill="#ffffff" fill-opacity="0.7"/>
  <ellipse cx="20" cy="{58 + dy}" rx="2.5" ry="6" fill="#ffffff" fill-opacity="0.7"/>
  <ellipse cx="24" cy="{94 + dy}" rx="3" ry="5" fill="#ffffff" fill-opacity="0.7"/>
</svg>
'''

    def soap_disp_svg(pressed: bool) -> str:
        pump_y = 14 if pressed else 6
        return f'''<svg xmlns="http://www.w3.org/2000/svg" width="84" height="108" viewBox="0 0 84 108">
  <rect x="20" y="34" width="44" height="64" rx="14" fill="#38bdf8" stroke="#0369a1" stroke-width="2.2"/>
  <rect x="27" y="48" width="30" height="28" rx="6" fill="#ffffff" fill-opacity="0.9"/>
  <text x="42" y="66" text-anchor="middle" font-family="Arial, sans-serif" font-size="10" font-weight="bold" fill="#0369a1">SOAP</text>
  <rect x="33" y="24" width="18" height="10" rx="3" fill="#e2e8f0" stroke="#475569" stroke-width="1.6"/>
  <rect x="39" y="{pump_y}" width="6" height="{24 - pump_y}" fill="#cbd5e1" stroke="#475569" stroke-width="1.4"/>
  <path d="M 28 {pump_y} L 56 {pump_y} L 64 {pump_y + 6}" fill="none" stroke="#0284c7" stroke-width="5" stroke-linecap="round"/>
</svg>
'''

    def bubbles_svg(scale: float) -> str:
        return f'''<svg xmlns="http://www.w3.org/2000/svg" width="120" height="80" viewBox="0 0 120 80">
  <g transform="translate(60, 40) scale({scale}) translate(-60, -40)">
    <circle cx="34" cy="42" r="14" fill="#ffffff" fill-opacity="0.88" stroke="#7dd3fc" stroke-width="2"/>
    <circle cx="58" cy="30" r="18" fill="#ffffff" fill-opacity="0.9" stroke="#7dd3fc" stroke-width="2"/>
    <circle cx="84" cy="44" r="13" fill="#ffffff" fill-opacity="0.88" stroke="#7dd3fc" stroke-width="2"/>
    <circle cx="58" cy="52" r="14" fill="#e0f2fe" fill-opacity="0.88" stroke="#7dd3fc" stroke-width="1.8"/>
    <circle cx="52" cy="24" r="4" fill="#ffffff"/>
  </g>
</svg>
'''

    def towel_svg(drying: bool) -> str:
        rot = -10 if drying else 0
        return f'''<svg xmlns="http://www.w3.org/2000/svg" width="96" height="96" viewBox="0 0 96 96">
  <g transform="rotate({rot}, 48, 48)">
    <rect x="14" y="16" width="68" height="64" rx="10" fill="#fbbf24" stroke="#b45309" stroke-width="2.2"/>
    <rect x="14" y="34" width="68" height="10" fill="#fb7185"/>
    <rect x="14" y="54" width="68" height="7" fill="#fb7185"/>
    <text x="48" y="74" text-anchor="middle" font-family="Arial, sans-serif" font-size="10" font-weight="bold" fill="#78350f">TOWEL</text>
  </g>
</svg>
'''

    hzone_dirty = '''<svg xmlns="http://www.w3.org/2000/svg" width="66" height="40" viewBox="0 0 66 40">
  <rect x="2" y="2" width="62" height="36" rx="12" fill="#fde047" fill-opacity="0.30" stroke="#eab308" stroke-width="1.8" stroke-dasharray="5,3"/>
</svg>
'''
    hzone_clean = '''<svg xmlns="http://www.w3.org/2000/svg" width="66" height="40" viewBox="0 0 66 40">
  <rect x="2" y="2" width="62" height="36" rx="12" fill="#bbf7d0" fill-opacity="0.20" stroke="#22c55e" stroke-width="1.4"/>
</svg>
'''

    def hw_prog_svg(done_count: int) -> str:
        w = int(196 * (done_count / 5.0))
        fill_bar = f'<rect x="14" y="20" width="{w}" height="14" rx="7" fill="#10b981"/>' if w > 0 else ""
        return f'''<svg xmlns="http://www.w3.org/2000/svg" width="224" height="44" viewBox="0 0 224 44">
  <rect x="2" y="2" width="220" height="40" rx="14" fill="#ffffff" fill-opacity="0.95" stroke="#0284c7" stroke-width="2.2"/>
  <text x="112" y="15" text-anchor="middle" font-family="Arial, sans-serif" font-size="10" font-weight="bold" fill="#0369a1">Handwash Progress: {done_count} / 5 Areas</text>
  <rect x="14" y="20" width="196" height="14" rx="7" fill="#e2e8f0"/>
  {fill_bar}
</svg>
'''

    def inst_svg(title: str, subtitle: str) -> str:
        return f'''<svg xmlns="http://www.w3.org/2000/svg" width="400" height="54" viewBox="0 0 400 54">
  <rect x="2" y="2" width="396" height="50" rx="16" fill="#fffdf7" fill-opacity="0.95" stroke="#0f766e" stroke-width="2.4"/>
  <text x="200" y="22" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="bold" fill="#0f766e">{title}</text>
  <text x="200" y="40" text-anchor="middle" font-family="Arial, sans-serif" font-size="11.5" fill="#334155">{subtitle}</text>
</svg>
'''

    hw_completion_svg = '''<svg xmlns="http://www.w3.org/2000/svg" width="390" height="210" viewBox="0 0 390 210">
  <rect x="6" y="8" width="378" height="194" rx="24" fill="#0f172a" fill-opacity="0.22"/>
  <rect x="2" y="2" width="378" height="194" rx="24" fill="#fffdf7" stroke="#0f766e" stroke-width="3.2"/>
  <rect x="2" y="2" width="378" height="42" rx="22" fill="#0f766e"/>
  <text x="191" y="29" text-anchor="middle" font-family="Arial, sans-serif" font-size="17" font-weight="bold" fill="#ffffff">Handwashing Mission Completed!</text>
  <text x="191" y="68" text-anchor="middle" font-family="Arial, sans-serif" font-size="18" font-weight="bold" fill="#0f766e">Fantastic, Health Hero!</text>
  <text x="191" y="96" text-anchor="middle" font-family="Arial, sans-serif" font-size="12.5" fill="#334155">Wash your hands with soap and clean water before eating.</text>
  <text x="191" y="118" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#334155">Remember to scrub for at least 20 seconds.</text>
  <rect x="66" y="138" width="250" height="34" rx="12" fill="#fef3c7" stroke="#f59e0b" stroke-width="1.8"/>
  <text x="191" y="159" text-anchor="middle" font-family="Arial, sans-serif" font-size="12.5" font-weight="bold" fill="#92400e">Check Handwash &amp; Total Scores above!</text>
</svg>
'''

    def ret_btn_svg(hover: bool) -> str:
        c1 = "#34d399" if hover else "#10b981"
        return f'''<svg xmlns="http://www.w3.org/2000/svg" width="210" height="48" viewBox="0 0 210 48">
  <rect x="2" y="4" width="206" height="42" rx="16" fill="#0f172a" fill-opacity="0.2"/>
  <rect x="2" y="2" width="206" height="42" rx="16" fill="{c1}" stroke="#065f46" stroke-width="2.4"/>
  <text x="105" y="29" text-anchor="middle" font-family="Arial, sans-serif" font-size="15" font-weight="bold" fill="#ffffff">Return to Breakfast</text>
</svg>
'''

    school_card_svg = '''<svg xmlns="http://www.w3.org/2000/svg" width="380" height="175" viewBox="0 0 380 175">
  <rect x="6" y="8" width="368" height="160" rx="22" fill="#0f172a" fill-opacity="0.2"/>
  <rect x="2" y="2" width="368" height="160" rx="22" fill="#f0f9ff" stroke="#0284c7" stroke-width="3"/>
  <text x="186" y="48" text-anchor="middle" font-family="Arial, sans-serif" font-size="19" font-weight="bold" fill="#0369a1">Next Adventure: Food Safety Detectives!</text>
  <text x="186" y="82" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#1e293b">Aarav is clean, nourished, and off to school!</text>
  <text x="186" y="108" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#475569">Check your Total Score above — School chapter coming next!</text>
</svg>
'''

    assets: dict[str, list[RegisteredAsset]] = {
        "MagnifiedHands": [registry.register_svg_text("magnified_hands", magnified_hands_svg, 150, 105)],
        "WaterTap": [
            registry.register_svg_text("tap_off", tap_svg(False), 48, 40),
            registry.register_svg_text("tap_on", tap_svg(True), 48, 40),
        ],
        "WaterStream": [
            registry.register_svg_text(f"stream_{i}", stream_svg(i), 22, 0) for i in range(1, 4)
        ],
        "SoapDispenser": [
            registry.register_svg_text("soap_idle", soap_disp_svg(False), 42, 54),
            registry.register_svg_text("soap_pressed", soap_disp_svg(True), 42, 54),
        ],
        "SoapBubbles": [
            registry.register_svg_text("bubbles_1", bubbles_svg(0.85), 60, 40),
            registry.register_svg_text("bubbles_2", bubbles_svg(1.08), 60, 40),
            registry.register_svg_text("bubbles_3", bubbles_svg(0.95), 60, 40),
        ],
        "LeftHand": [
            registry.register_svg_text(f"lhand_{st}", _hand_svg("left", st), 60, 70)
            for st in ("dry", "wet", "soap", "clean")
        ],
        "RightHand": [
            registry.register_svg_text(f"rhand_{st}", _hand_svg("right", st), 60, 70)
            for st in ("dry", "wet", "soap", "clean")
        ],
        "CleanTowel": [
            registry.register_svg_text("towel_idle", towel_svg(False), 48, 48),
            registry.register_svg_text("towel_drying", towel_svg(True), 48, 48),
        ],
        "HandwashProgressBar": [
            registry.register_svg_text(f"hw_prog_{i}", hw_prog_svg(i), 112, 22) for i in range(6)
        ],
        "HandwashInstructionPanel": (
            [
                registry.register_svg_text("hw_inst_wet", inst_svg("Step 1: Wet Hands", "Click the tap to wet Aarav's hands!"), 200, 27),
                registry.register_svg_text("hw_inst_soap", inst_svg("Step 2: Apply Soap", "Now click the soap dispenser!"), 200, 27),
                registry.register_svg_text("hw_inst_scrub", inst_svg("Washing hands...", "In real life, scrub your hands with soap for at least 20 seconds!"), 200, 27),
                registry.register_svg_text("hw_inst_rinse", inst_svg("Rinsing away the soap...", "Clean running water washes away soap and germs!"), 200, 27),
                registry.register_svg_text("hw_inst_dry", inst_svg("Step 5: Dry Hands", "Great! Click the clean towel to dry your hands."), 200, 27),
            ]
            if include_v2_assets
            else [
                registry.register_svg_text("hw_inst_wet", inst_svg("Step 1: Wet Hands", "Click the Water Tap to wet Aarav's hands!"), 200, 27),
                registry.register_svg_text("hw_inst_soap", inst_svg("Step 2: Apply Soap", "Click the Soap Dispenser to apply soap!"), 200, 27),
                registry.register_svg_text("hw_inst_scrub", inst_svg("Step 3: Scrub Thoroughly (20s real life!)", "Hold & rub across Palms, Backs, Fingers, Thumbs & Tips!"), 200, 27),
                registry.register_svg_text("hw_inst_rinse", inst_svg("Step 4: Rinse Hands", "Turn on the Tap & move hands under clean water!"), 200, 27),
                registry.register_svg_text("hw_inst_dry", inst_svg("Step 5: Dry Hands", "Click the Clean Towel to dry Aarav's hands!"), 200, 27),
            ]
        ),
        "HandwashCompletionCard": [
            registry.register_svg_text("hw_completion", hw_completion_svg, 195, 105),
        ],
        "ReturnBreakfastButton": [
            registry.register_svg_text("ret_normal", ret_btn_svg(False), 105, 24),
            registry.register_svg_text("ret_hover", ret_btn_svg(True), 105, 24),
        ],
    }
    if include_school_card:
        assets["SchoolTransitionCard"] = [
            registry.register_svg_text("school_card", school_card_svg, 190, 87),
        ]
    if not include_v2_assets:
        assets["HandwashZone"] = [
            registry.register_svg_text("hzone_dirty", hzone_dirty, 33, 20),
            registry.register_svg_text("hzone_clean", hzone_clean, 33, 20),
        ]
    else:
        for st, lrot, rrot in (
            ("palms", 10, -10),
            ("backs", -12, 12),
            ("between", 18, -18),
            ("thumbs", -20, 20),
            ("tips", 26, -26),
        ):
            assets["LeftHand"].append(registry.register_svg_text(f"lhand_{st}", _hand_svg("left", st, lrot), 60, 70))
            assets["RightHand"].append(registry.register_svg_text(f"rhand_{st}", _hand_svg("right", st, rrot), 60, 70))
        assets["WaterTap"].append(
            registry.register_svg_text("tap_highlight", tap_svg(False).replace("#0284c7", "#f59e0b"), 48, 40)
        )
        assets["SoapDispenser"].append(
            registry.register_svg_text("soap_highlight", soap_disp_svg(False).replace("#0369a1", "#f59e0b"), 42, 54)
        )
        assets["CleanTowel"].append(
            registry.register_svg_text("towel_highlight", towel_svg(False).replace("#b45309", "#16a34a"), 48, 48)
        )
    if include_magnifying_glass:
        mag_svg = '''<svg xmlns="http://www.w3.org/2000/svg" width="120" height="120" viewBox="0 0 120 120">
  <circle cx="52" cy="50" r="34" fill="#bae6fd" fill-opacity="0.38" stroke="#0f766e" stroke-width="6"/>
  <circle cx="52" cy="50" r="28" fill="none" stroke="#ffffff" stroke-width="2" stroke-opacity="0.7"/>
  <path d="M 38 35 A 18 18 0 0 1 60 30" fill="none" stroke="#ffffff" stroke-width="3.5" stroke-linecap="round"/>
  <line x1="76" y1="74" x2="104" y2="102" stroke="#0f172a" stroke-width="10" stroke-linecap="round"/>
  <line x1="76" y1="74" x2="104" y2="102" stroke="#14b8a6" stroke-width="6" stroke-linecap="round"/>
</svg>
'''
        assets["HandMagnifyingGlass"] = [
            registry.register_svg_text("magnifying_glass", mag_svg, 60, 60)
        ]
    return assets
