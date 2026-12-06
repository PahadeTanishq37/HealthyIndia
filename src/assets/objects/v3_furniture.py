"""High-quality storybook SVG furniture & prop assets for Phase 7.2."""

from __future__ import annotations

from src.assets.registry import AssetRegistry, RegisteredAsset


def register_v3_furniture_assets(registry: AssetRegistry) -> dict[str, list[RegisteredAsset]]:
    """Register BathroomStepStool, BreakfastChair, BreakfastTableForeground, and BreakfastPlate."""
    step_stool_svg = '''<svg xmlns="http://www.w3.org/2000/svg" width="92" height="46" viewBox="0 0 92 46">
  <defs>
    <linearGradient id="stoolGrad" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#5eead4"/>
      <stop offset="100%" stop-color="#0d9488"/>
    </linearGradient>
  </defs>
  <ellipse cx="46" cy="41" rx="41" ry="4.5" fill="#000000" fill-opacity="0.18"/>
  <!-- Wide stable trapezoid body -->
  <path d="M 14 14 Q 14 8 22 8 L 70 8 Q 78 8 78 14 L 84 37 Q 84 40 78 40 L 66 40 L 64 31 L 28 31 L 26 40 L 14 40 Q 8 40 8 37 Z" fill="url(#stoolGrad)" stroke="#115e59" stroke-width="2.2" stroke-linejoin="round"/>
  <!-- Non-slip top pad -->
  <rect x="18" y="6" width="56" height="8" rx="4" fill="#f0fdfa" stroke="#115e59" stroke-width="1.6"/>
  <circle cx="30" cy="10" r="1.5" fill="#14b8a6"/>
  <circle cx="40" cy="10" r="1.5" fill="#14b8a6"/>
  <circle cx="52" cy="10" r="1.5" fill="#14b8a6"/>
  <circle cx="62" cy="10" r="1.5" fill="#14b8a6"/>
</svg>
'''

    chair_svg = '''<svg xmlns="http://www.w3.org/2000/svg" width="86" height="130" viewBox="0 0 86 130">
  <ellipse cx="43" cy="123" rx="34" ry="5.5" fill="#000000" fill-opacity="0.16"/>
  <!-- Back legs & front legs -->
  <rect x="16" y="74" width="10" height="48" rx="3" fill="#8b5a2b" stroke="#4a2c11" stroke-width="2"/>
  <rect x="60" y="74" width="10" height="48" rx="3" fill="#a47148" stroke="#4a2c11" stroke-width="2"/>
  <!-- Backrest -->
  <rect x="13" y="14" width="14" height="64" rx="5" fill="#a47148" stroke="#4a2c11" stroke-width="2"/>
  <rect x="16" y="20" width="8" height="16" rx="3" fill="#c38e63"/>
  <!-- Seat & teal cushion -->
  <rect x="14" y="68" width="58" height="12" rx="4" fill="#a47148" stroke="#4a2c11" stroke-width="2"/>
  <rect x="18" y="62" width="50" height="9" rx="4.5" fill="#2a9d8f" stroke="#134e4a" stroke-width="1.6"/>
</svg>
'''

    table_fg_svg = '''<svg xmlns="http://www.w3.org/2000/svg" width="180" height="108" viewBox="0 0 180 108">
  <defs>
    <linearGradient id="tblTop" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#d4a373"/>
      <stop offset="100%" stop-color="#b07d4f"/>
    </linearGradient>
  </defs>
  <!-- Table legs -->
  <rect x="18" y="28" width="14" height="74" rx="4" fill="#8b5a2b" stroke="#4a2c11" stroke-width="2"/>
  <rect x="148" y="28" width="14" height="74" rx="4" fill="#8b5a2b" stroke="#4a2c11" stroke-width="2"/>
  <!-- Apron -->
  <rect x="14" y="24" width="152" height="14" rx="3" fill="#9c6644" stroke="#4a2c11" stroke-width="2"/>
  <!-- Table surface & runner -->
  <rect x="4" y="6" width="172" height="22" rx="7" fill="url(#tblTop)" stroke="#4a2c11" stroke-width="2.2"/>
  <rect x="52" y="6" width="76" height="22" fill="#fef3c7" fill-opacity="0.88" stroke="#d97706" stroke-width="1.4"/>
</svg>
'''

    def plate_svg(eating: bool) -> str:
        idli_3 = '' if eating else '<ellipse cx="44" cy="18" rx="9" ry="5.5" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.2"/>'
        return f'''<svg xmlns="http://www.w3.org/2000/svg" width="74" height="44" viewBox="0 0 74 44">
  <ellipse cx="37" cy="24" rx="32" ry="15" fill="#ffffff" stroke="#94a3b8" stroke-width="2"/>
  <ellipse cx="37" cy="23" rx="24" ry="10" fill="#f8fafc" stroke="#e2e8f0" stroke-width="1.2"/>
  <ellipse cx="28" cy="21" rx="9" ry="5.5" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.2"/>
  {idli_3}
  <circle cx="46" cy="26" r="5" fill="#ea580c" stroke="#9a3412" stroke-width="1"/>
  <path d="M 56 26 L 68 18" stroke="#94a3b8" stroke-width="2.5" stroke-linecap="round"/>
</svg>
'''

    return {
        "BathroomStepStool": [registry.register_svg_text("step_stool", step_stool_svg, 46, 23)],
        "BreakfastChair": [registry.register_svg_text("breakfast_chair", chair_svg, 43, 65)],
        "BreakfastTableForeground": [registry.register_svg_text("breakfast_table_fg", table_fg_svg, 90, 54)],
        "BreakfastPlate": [
            registry.register_svg_text("plate_full", plate_svg(False), 37, 22),
            registry.register_svg_text("plate_eating", plate_svg(True), 37, 22),
        ],
    }
