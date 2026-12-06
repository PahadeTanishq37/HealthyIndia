"""High-quality SVG assets for the bathroom mirror, germ discovery, and toothbrushing activity."""

from __future__ import annotations

from src.assets.registry import AssetRegistry, RegisteredAsset


def _mirror_reflection_svg(mouth: str = "smile", eyes: str = "normal") -> str:
    if eyes == "surprised":
        eyes_svg = (
            '<circle cx="43" cy="48" r="6" fill="#ffffff" stroke="#2c1d18" stroke-width="1.5"/>\n'
            '<circle cx="43.5" cy="48" r="3" fill="#3b2316"/>\n'
            '<circle cx="67" cy="48" r="6" fill="#ffffff" stroke="#2c1d18" stroke-width="1.5"/>\n'
            '<circle cx="66.5" cy="48" r="3" fill="#3b2316"/>'
        )
    else:
        eyes_svg = (
            '<circle cx="43" cy="49" r="5" fill="#ffffff" stroke="#2c1d18" stroke-width="1.5"/>\n'
            '<circle cx="44" cy="49" r="3" fill="#3b2316"/>\n'
            '<circle cx="45" cy="47.5" r="1.1" fill="#ffffff"/>\n'
            '<circle cx="67" cy="49" r="5" fill="#ffffff" stroke="#2c1d18" stroke-width="1.5"/>\n'
            '<circle cx="66" cy="49" r="3" fill="#3b2316"/>\n'
            '<circle cx="67" cy="47.5" r="1.1" fill="#ffffff"/>'
        )

    if mouth == "teeth_smile":
        mouth_svg = (
            '<path d="M 45 62 Q 55 72 65 62 Z" fill="#ffffff" stroke="#2c1d18" stroke-width="1.6"/>\n'
            '<line x1="48" y1="65" x2="62" y2="65" stroke="#cbd5e1" stroke-width="1"/>'
        )
    elif mouth == "open_mouth":
        mouth_svg = (
            '<ellipse cx="55" cy="65" rx="6.5" ry="5.5" fill="#8d2b2b" stroke="#2c1d18" stroke-width="1.6"/>\n'
            '<path d="M 50 61 L 60 61" stroke="#ffffff" stroke-width="2" stroke-linecap="round"/>\n'
            '<path d="M 50 69 L 60 69" stroke="#ffffff" stroke-width="2" stroke-linecap="round"/>'
        )
    elif mouth == "surprised":
        mouth_svg = '<ellipse cx="55" cy="65" rx="4.5" ry="5.5" fill="#8d2b2b" stroke="#2c1d18" stroke-width="1.6"/>'
    else:
        mouth_svg = '<path d="M 48 63 Q 55 69 62 63" fill="none" stroke="#2c1d18" stroke-width="2" stroke-linecap="round"/>'

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="110" height="110" viewBox="0 0 110 110">
  <rect x="6" y="6" width="98" height="98" rx="20" fill="#d8f3ff" fill-opacity="0.35"/>
  <!-- Reflected shoulders & shirt -->
  <path d="M 28 104 Q 32 82 55 80 Q 78 82 82 104 Z" fill="#2a9d8f" fill-opacity="0.88" stroke="#1d4e4f" stroke-width="1.8"/>
  <path d="M 44 82 L 55 91 L 66 82" fill="none" stroke="#ffffff" stroke-width="1.8" stroke-linecap="round"/>
  <!-- Neck & Face -->
  <rect x="49" y="72" width="12" height="11" rx="4" fill="#e7a977"/>
  <ellipse cx="55" cy="50" rx="24" ry="25" fill="#f7c59f" stroke="#2c1d18" stroke-width="2"/>
  <ellipse cx="39" cy="57" rx="3.8" ry="2.2" fill="#f28482" fill-opacity="0.45"/>
  <ellipse cx="71" cy="57" rx="3.8" ry="2.2" fill="#f28482" fill-opacity="0.45"/>
  <!-- Hair -->
  <path d="M 30 46 Q 30 20 55 19 Q 80 20 80 46 Q 74 34 63 33 Q 56 28 46 34 Q 36 34 30 46 Z" fill="#1f1e24"/>
  {eyes_svg}
  {mouth_svg}
  <!-- Mirror glass sheen -->
  <path d="M 16 26 L 34 14 L 46 14 L 16 38 Z" fill="#ffffff" fill-opacity="0.32"/>
</svg>
'''


def _teeth_closeup_svg(clean: bool = False) -> str:
    plaque_spots = "" if clean else '''
  <ellipse cx="72" cy="78" rx="9" ry="5" fill="#d9ed92" fill-opacity="0.85"/>
  <ellipse cx="148" cy="79" rx="10" ry="5" fill="#d9ed92" fill-opacity="0.85"/>
  <ellipse cx="86" cy="126" rx="8" ry="4.5" fill="#d9ed92" fill-opacity="0.85"/>
  <ellipse cx="152" cy="125" rx="9" ry="4.5" fill="#d9ed92" fill-opacity="0.85"/>'''

    tooth_fill = "#ffffff" if clean else "#fefce8"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="230" height="190" viewBox="0 0 230 190">
  <rect x="4" y="6" width="222" height="178" rx="28" fill="#0f172a" fill-opacity="0.16"/>
  <rect x="2" y="2" width="222" height="178" rx="28" fill="#f0f9ff" stroke="#0284c7" stroke-width="3.5"/>
  <!-- Mouth cavity & gums -->
  <rect x="22" y="34" width="182" height="114" rx="44" fill="#6b1d2f" stroke="#4a101e" stroke-width="2.5"/>
  <path d="M 26 60 Q 113 42 200 60 L 200 38 Q 113 24 26 38 Z" fill="#fb7185"/>
  <path d="M 26 124 Q 113 142 200 124 L 200 144 Q 113 158 26 144 Z" fill="#fb7185"/>
  <!-- Upper teeth -->
  <g fill="{tooth_fill}" stroke="#cbd5e1" stroke-width="1.6">
    <rect x="34" y="54" width="25" height="32" rx="7"/>
    <rect x="61" y="52" width="25" height="35" rx="7"/>
    <rect x="88" y="50" width="25" height="37" rx="7"/>
    <rect x="115" y="50" width="25" height="37" rx="7"/>
    <rect x="142" y="52" width="25" height="35" rx="7"/>
    <rect x="169" y="54" width="25" height="32" rx="7"/>
    <!-- Lower teeth -->
    <rect x="36" y="102" width="24" height="30" rx="7"/>
    <rect x="62" y="100" width="25" height="33" rx="7"/>
    <rect x="89" y="99" width="24" height="34" rx="7"/>
    <rect x="115" y="99" width="24" height="34" rx="7"/>
    <rect x="141" y="100" width="25" height="33" rx="7"/>
    <rect x="168" y="102" width="24" height="30" rx="7"/>
  </g>
  {plaque_spots}
  <rect x="34" y="154" width="158" height="20" rx="10" fill="#e0f2fe" stroke="#7dd3fc" stroke-width="1.4"/>
  <text x="113" y="168" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" font-weight="bold" fill="#0369a1">Imaginary magnified view</text>
</svg>
'''


def _checkmark_badge() -> str:
    return (
        '<circle cx="80" cy="20" r="13" fill="#16a34a" stroke="#ffffff" stroke-width="2.2"/>'
        '<path d="M 74 20 L 78 24 L 87 15" fill="none" stroke="#ffffff" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"/>'
    )


def _card_item_svg(title: str, art_svg: str, selected: bool = False, border: str = "#0284c7") -> str:
    badge = _checkmark_badge() if selected else ""
    stroke_col = "#16a34a" if selected else border
    bg_col = "#f0fdf4" if selected else "#ffffff"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="100" height="106" viewBox="0 0 100 106">
  <rect x="4" y="6" width="92" height="96" rx="16" fill="#0f172a" fill-opacity="0.14"/>
  <rect x="2" y="2" width="92" height="96" rx="16" fill="{bg_col}" stroke="{stroke_col}" stroke-width="2.8"/>
  {art_svg}
  <text x="48" y="90" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" font-weight="bold" fill="#1e293b">{title}</text>
  {badge}
</svg>
'''


def register_brushing_assets(
    registry: AssetRegistry,
    *,
    include_breakfast_banner: bool = True,
) -> dict[str, list[RegisteredAsset]]:
    """Register all mirror, teeth, item-selection, brushing, and completion SVG assets."""
    toothbrush_art = (
        '<g transform="translate(14, 16) rotate(-18, 34, 34)">'
        '<rect x="6" y="34" width="58" height="9" rx="4.5" fill="#0d9488" stroke="#134e4a" stroke-width="1.8"/>'
        '<rect x="46" y="24" width="18" height="10" rx="2.5" fill="#ffffff" stroke="#134e4a" stroke-width="1.5"/>'
        '<rect x="48" y="26" width="14" height="4" rx="2" fill="#38bdf8"/>'
        '</g>'
    )
    toothpaste_art = (
        '<g transform="translate(18, 18) rotate(-12, 30, 30)">'
        '<path d="M 10 22 L 50 18 L 50 42 L 10 38 Z" fill="#38bdf8" stroke="#0369a1" stroke-width="1.8"/>'
        '<rect x="18" y="25" width="24" height="10" rx="3" fill="#ffffff"/>'
        '<rect x="50" y="24" width="9" height="12" rx="2" fill="#0284c7" stroke="#0369a1" stroke-width="1.5"/>'
        '</g>'
    )
    soap_art = (
        '<g transform="translate(22, 18)">'
        '<rect x="10" y="18" width="32" height="36" rx="9" fill="#60a5fa" stroke="#1d4ed8" stroke-width="1.8"/>'
        '<rect x="19" y="10" width="14" height="8" rx="2" fill="#e2e8f0" stroke="#475569" stroke-width="1.5"/>'
        '<path d="M 26 10 L 26 4 L 38 4" fill="none" stroke="#475569" stroke-width="3" stroke-linecap="round"/>'
        '<rect x="16" y="28" width="20" height="14" rx="4" fill="#ffffff" fill-opacity="0.85"/>'
        '</g>'
    )
    towel_art = (
        '<g transform="translate(18, 20)">'
        '<rect x="8" y="14" width="44" height="34" rx="7" fill="#fbbf24" stroke="#b45309" stroke-width="1.8"/>'
        '<rect x="8" y="24" width="44" height="7" fill="#fb7185"/>'
        '<rect x="8" y="36" width="44" height="5" fill="#fb7185"/>'
        '</g>'
    )

    active_brush_1 = '''<svg xmlns="http://www.w3.org/2000/svg" width="120" height="48" viewBox="0 0 120 48">
  <g transform="rotate(-12, 30, 24)">
    <rect x="24" y="22" width="90" height="11" rx="5.5" fill="#0d9488" stroke="#134e4a" stroke-width="2"/>
    <rect x="8" y="10" width="26" height="12" rx="3" fill="#ffffff" stroke="#134e4a" stroke-width="1.6"/>
    <path d="M 10 11 Q 20 4 32 11" fill="#38bdf8"/>
  </g>
</svg>
'''
    active_brush_2 = '''<svg xmlns="http://www.w3.org/2000/svg" width="120" height="48" viewBox="0 0 120 48">
  <g transform="rotate(8, 30, 24)">
    <rect x="24" y="22" width="90" height="11" rx="5.5" fill="#0d9488" stroke="#134e4a" stroke-width="2"/>
    <rect x="8" y="10" width="26" height="12" rx="3" fill="#ffffff" stroke="#134e4a" stroke-width="1.6"/>
    <path d="M 10 11 Q 20 4 32 11" fill="#38bdf8"/>
  </g>
</svg>
'''

    def foam_svg(scale: float) -> str:
        return f'''<svg xmlns="http://www.w3.org/2000/svg" width="76" height="54" viewBox="0 0 76 54">
  <g transform="translate(38, 27) scale({scale}) translate(-38, -27)">
    <circle cx="24" cy="28" r="12" fill="#ffffff" fill-opacity="0.92" stroke="#bae6fd" stroke-width="1.8"/>
    <circle cx="38" cy="22" r="14" fill="#ffffff" fill-opacity="0.95" stroke="#bae6fd" stroke-width="1.8"/>
    <circle cx="52" cy="28" r="11" fill="#ffffff" fill-opacity="0.92" stroke="#bae6fd" stroke-width="1.8"/>
    <circle cx="38" cy="34" r="11" fill="#e0f2fe" fill-opacity="0.9" stroke="#bae6fd" stroke-width="1.5"/>
  </g>
</svg>
'''

    zone_dirty = '''<svg xmlns="http://www.w3.org/2000/svg" width="82" height="42" viewBox="0 0 82 42">
  <rect x="2" y="2" width="78" height="38" rx="12" fill="#fde047" fill-opacity="0.28" stroke="#eab308" stroke-width="1.8" stroke-dasharray="5,3"/>
</svg>
'''
    zone_clean = '''<svg xmlns="http://www.w3.org/2000/svg" width="82" height="42" viewBox="0 0 82 42">
  <rect x="2" y="2" width="78" height="38" rx="12" fill="#ffffff" fill-opacity="0.02"/>
</svg>
'''

    def sparkle_svg(rot: int) -> str:
        return f'''<svg xmlns="http://www.w3.org/2000/svg" width="60" height="60" viewBox="0 0 60 60">
  <g transform="rotate({rot}, 30, 30)">
    <path d="M 30 4 L 35 25 L 56 30 L 35 35 L 30 56 L 25 35 L 4 30 L 25 25 Z" fill="#fde047" stroke="#f59e0b" stroke-width="1.8"/>
  </g>
</svg>
'''

    def progress_svg(done_count: int) -> str:
        w = int(172 * (done_count / 4.0))
        fill_bar = f'<rect x="14" y="18" width="{w}" height="14" rx="7" fill="#10b981"/>' if w > 0 else ""
        return f'''<svg xmlns="http://www.w3.org/2000/svg" width="200" height="44" viewBox="0 0 200 44">
  <rect x="2" y="2" width="196" height="40" rx="14" fill="#ffffff" fill-opacity="0.94" stroke="#0284c7" stroke-width="2.2"/>
  <text x="100" y="14" text-anchor="middle" font-family="Arial, sans-serif" font-size="10" font-weight="bold" fill="#0369a1">Cleaning Progress: {done_count} / 4 Areas</text>
  <rect x="14" y="18" width="172" height="14" rx="7" fill="#e2e8f0"/>
  {fill_bar}
</svg>
'''

    completion_card_svg = '''<svg xmlns="http://www.w3.org/2000/svg" width="380" height="205" viewBox="0 0 380 205">
  <rect x="6" y="8" width="368" height="190" rx="24" fill="#0f172a" fill-opacity="0.22"/>
  <rect x="2" y="2" width="368" height="190" rx="24" fill="#fffdf7" stroke="#0f766e" stroke-width="3.2"/>
  <rect x="2" y="2" width="368" height="42" rx="22" fill="#0f766e"/>
  <text x="186" y="29" text-anchor="middle" font-family="Arial, sans-serif" font-size="17" font-weight="bold" fill="#ffffff">Brushing Mission Completed!</text>
  <text x="186" y="68" text-anchor="middle" font-family="Arial, sans-serif" font-size="18" font-weight="bold" fill="#0f766e">Great job, Health Hero!</text>
  <text x="186" y="96" text-anchor="middle" font-family="Arial, sans-serif" font-size="12.5" fill="#334155">Brushing helps remove plaque and protect your teeth.</text>
  <text x="186" y="118" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#334155">Brush twice a day for two minutes using fluoride toothpaste.</text>
  <rect x="76" y="136" width="220" height="32" rx="12" fill="#fef3c7" stroke="#f59e0b" stroke-width="1.8"/>
  <text x="186" y="156" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="bold" fill="#92400e">Check your Brushing Score above!</text>
</svg>
'''

    def continue_btn_svg(hover: bool) -> str:
        c1, c2 = ("#34d399", "#059669") if hover else ("#10b981", "#047857")
        return f'''<svg xmlns="http://www.w3.org/2000/svg" width="210" height="48" viewBox="0 0 210 48">
  <rect x="2" y="4" width="206" height="42" rx="16" fill="#0f172a" fill-opacity="0.2"/>
  <rect x="2" y="2" width="206" height="42" rx="16" fill="{c1}" stroke="#065f46" stroke-width="2.4"/>
  <rect x="2" y="2" width="206" height="20" rx="14" fill="#ffffff" fill-opacity="0.2"/>
  <text x="105" y="29" text-anchor="middle" font-family="Arial, sans-serif" font-size="15" font-weight="bold" fill="#ffffff">Continue to Breakfast</text>
</svg>
'''

    breakfast_banner_svg = '''<svg xmlns="http://www.w3.org/2000/svg" width="380" height="170" viewBox="0 0 380 170">
  <rect x="6" y="8" width="368" height="154" rx="22" fill="#0f172a" fill-opacity="0.2"/>
  <rect x="2" y="2" width="368" height="154" rx="22" fill="#fffbeb" stroke="#d97706" stroke-width="3"/>
  <text x="186" y="46" text-anchor="middle" font-family="Arial, sans-serif" font-size="20" font-weight="bold" fill="#b45309">Next Chapter: Breakfast</text>
  <text x="186" y="78" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#451a03">Aarav's teeth are sparkling clean and ready for breakfast!</text>
  <text x="186" y="104" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#78350f">Breakfast &amp; Handwashing Mission coming in the next phase.</text>
</svg>
'''

    assets: dict[str, list[RegisteredAsset]] = {
        "MirrorReflection": [
            registry.register_svg_text("mirror_neutral", _mirror_reflection_svg("smile", "normal"), 55, 55),
            registry.register_svg_text("mirror_smiling_teeth", _mirror_reflection_svg("teeth_smile", "normal"), 55, 55),
            registry.register_svg_text("mirror_open_mouth", _mirror_reflection_svg("open_mouth", "normal"), 55, 55),
            registry.register_svg_text("mirror_surprised", _mirror_reflection_svg("surprised", "surprised"), 55, 55),
        ],
        "TeethCloseUp": [
            registry.register_svg_text("teeth_plaque", _teeth_closeup_svg(clean=False), 115, 95),
            registry.register_svg_text("teeth_clean", _teeth_closeup_svg(clean=True), 115, 95),
        ],
        "ItemToothbrush": [
            registry.register_svg_text("brush_normal", _card_item_svg("Toothbrush", toothbrush_art, False), 50, 53),
            registry.register_svg_text("brush_selected", _card_item_svg("Toothbrush", toothbrush_art, True), 50, 53),
        ],
        "ItemToothpaste": [
            registry.register_svg_text("paste_normal", _card_item_svg("Toothpaste", toothpaste_art, False), 50, 53),
            registry.register_svg_text("paste_selected", _card_item_svg("Toothpaste", toothpaste_art, True), 50, 53),
        ],
        "ItemSoap": [
            registry.register_svg_text("soap_normal", _card_item_svg("Hand Soap", soap_art, False), 50, 53),
        ],
        "ItemTowel": [
            registry.register_svg_text("towel_normal", _card_item_svg("Towel", towel_art, False), 50, 53),
        ],
        "BrushingToothbrush": [
            registry.register_svg_text("brush_active_1", active_brush_1, 24, 24),
            registry.register_svg_text("brush_active_2", active_brush_2, 24, 24),
        ],
        "BrushingFoam": [
            registry.register_svg_text("foam_1", foam_svg(0.85), 38, 27),
            registry.register_svg_text("foam_2", foam_svg(1.05), 38, 27),
            registry.register_svg_text("foam_3", foam_svg(0.95), 38, 27),
        ],
        "BrushZone": [
            registry.register_svg_text("zone_dirty", zone_dirty, 41, 21),
            registry.register_svg_text("zone_clean", zone_clean, 41, 21),
        ],
        "BrushSparkle": [
            registry.register_svg_text("sparkle_1", sparkle_svg(0), 30, 30),
            registry.register_svg_text("sparkle_2", sparkle_svg(22), 30, 30),
        ],
        "BrushProgressBar": [
            registry.register_svg_text(f"prog_{i}", progress_svg(i), 100, 22) for i in range(5)
        ],
        "CompletionCard": [
            registry.register_svg_text("completion_card", completion_card_svg, 190, 102),
        ],
        "ContinueBreakfastButton": [
            registry.register_svg_text("continue_normal", continue_btn_svg(False), 105, 24),
            registry.register_svg_text("continue_hover", continue_btn_svg(True), 105, 24),
        ],
    }
    if include_breakfast_banner:
        assets["BreakfastBanner"] = [
            registry.register_svg_text("breakfast_banner", breakfast_banner_svg, 190, 85),
        ]
    return assets
