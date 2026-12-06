"""High-quality SVG assets for Phase 9 Evening Home, Flashbacks, Healthy India & Labby Conclusion."""

from __future__ import annotations

from src.assets.registry import AssetRegistry, RegisteredAsset


def register_home_chapter_assets(registry: AssetRegistry) -> dict[str, list[RegisteredAsset]]:
    """Register SVG assets for HomeFlashbackCard, HealthyIndiaBanner, HealthHeroEmblem, and Phase10TransitionCard."""

    def flashback_card_svg(title: str, subtitle: str, accent: str, icon_svg: str) -> str:
        return f'''<svg xmlns="http://www.w3.org/2000/svg" width="210" height="124" viewBox="0 0 210 124">
  <rect x="4" y="6" width="202" height="112" rx="18" fill="#0f172a" fill-opacity="0.16"/>
  <rect x="2" y="2" width="202" height="112" rx="18" fill="#ffffff" stroke="{accent}" stroke-width="3"/>
  <rect x="10" y="10" width="186" height="24" rx="8" fill="{accent}" fill-opacity="0.15"/>
  <text x="103" y="27" text-anchor="middle" font-family="Arial, sans-serif" font-size="12.5" font-weight="bold" fill="{accent}">{title}</text>
  {icon_svg}
  <text x="103" y="102" text-anchor="middle" font-family="Arial, sans-serif" font-size="10.5" font-weight="bold" fill="#334155">{subtitle}</text>
</svg>
'''

    icon_brush = (
        '<rect x="46" y="54" width="66" height="8" rx="4" fill="#0284c7"/>'
        '<rect x="96" y="45" width="18" height="10" rx="2" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.5"/>'
        '<path d="M 128 50 Q 146 42 162 50 Q 162 74 145 78 Q 128 74 128 50 Z" fill="#ffffff" stroke="#0ea5e9" stroke-width="2"/>'
        '<polygon points="158,42 160,48 166,50 160,52 158,58 156,52 150,50 156,48" fill="#fde047"/>'
    )
    icon_handwash = (
        '<circle cx="74" cy="64" r="14" fill="#fbcfe8" stroke="#db2777" stroke-width="2"/>'
        '<circle cx="96" cy="64" r="14" fill="#fbcfe8" stroke="#db2777" stroke-width="2"/>'
        '<circle cx="85" cy="50" r="8" fill="#e0f2fe" stroke="#38bdf8" stroke-width="1.8"/>'
        '<circle cx="116" cy="54" r="6" fill="#bae6fd" stroke="#0284c7" stroke-width="1.5"/>'
        '<rect x="132" y="54" width="28" height="22" rx="6" fill="#38bdf8" stroke="#0369a1" stroke-width="1.8"/>'
        '<text x="146" y="69" text-anchor="middle" font-family="Arial" font-size="8" font-weight="bold" fill="#ffffff">SOAP</text>'
    )
    icon_food = (
        '<rect x="46" y="58" width="54" height="24" rx="6" fill="#38bdf8" stroke="#0369a1" stroke-width="2"/>'
        '<rect x="44" y="52" width="58" height="8" rx="4" fill="#0284c7"/>'
        '<circle cx="136" cy="66" r="14" fill="#ef4444" stroke="#b91c1c" stroke-width="2"/>'
        '<path d="M 136 52 Q 142 44 148 48" stroke="#16a34a" stroke-width="2.5" fill="none"/>'
        '<circle cx="154" cy="54" r="3" fill="#7dd3fc"/>'
    )
    icon_clean = (
        '<rect x="64" y="50" width="28" height="34" rx="4" fill="#16a34a" stroke="#14532d" stroke-width="2"/>'
        '<rect x="60" y="45" width="36" height="6" rx="2" fill="#15803d"/>'
        '<circle cx="132" cy="68" r="15" fill="#bbf7d0" stroke="#16a34a" stroke-width="2"/>'
        '<path d="M 124 68 L 130 74 L 142 60" stroke="#15803d" stroke-width="3" fill="none" stroke-linecap="round"/>'
    )

    def healthy_india_banner_svg(line1: str, line2: str, line3: str, step: int) -> str:
        c1 = "#ea580c" if step >= 1 else "#cbd5e1"
        c2 = "#0f766e" if step >= 2 else "#cbd5e1"
        c3 = "#15803d" if step >= 3 else "#cbd5e1"
        sub = (
            "Good hygiene helps reduce the spread of harmful germs and supports community health."
            if step >= 3
            else "Small daily habits build stronger families and communities."
        )
        return f'''<svg xmlns="http://www.w3.org/2000/svg" width="420" height="170" viewBox="0 0 420 170">
  <rect x="4" y="6" width="412" height="158" rx="22" fill="#0f172a" fill-opacity="0.22"/>
  <rect x="2" y="2" width="412" height="158" rx="22" fill="#ffffff" fill-opacity="0.95" stroke="#0f766e" stroke-width="3"/>
  <!-- Subtle tricolour-inspired top accent bar -->
  <rect x="22" y="12" width="124" height="6" rx="3" fill="#f97316"/>
  <rect x="148" y="12" width="124" height="6" rx="3" fill="#e2e8f0"/>
  <rect x="274" y="12" width="124" height="6" rx="3" fill="#16a34a"/>
  <text x="210" y="48" text-anchor="middle" font-family="Arial, sans-serif" font-size="20" font-weight="bold" fill="{c1}">{line1}</text>
  <text x="210" y="78" text-anchor="middle" font-family="Arial, sans-serif" font-size="21" font-weight="bold" fill="{c2}">{line2}</text>
  <text x="210" y="110" text-anchor="middle" font-family="Arial, sans-serif" font-size="24" font-weight="bold" fill="{c3}">{line3}</text>
  <text x="210" y="140" text-anchor="middle" font-family="Arial, sans-serif" font-size="10.5" fill="#334155">{sub}</text>
</svg>
'''

    emblem_svg = '''<svg xmlns="http://www.w3.org/2000/svg" width="110" height="110" viewBox="0 0 110 110">
  <circle cx="55" cy="55" r="48" fill="#fef08a" stroke="#d97706" stroke-width="4"/>
  <circle cx="55" cy="55" r="39" fill="#0f766e" stroke="#ffffff" stroke-width="2.5"/>
  <polygon points="55,22 62,42 83,42 66,54 72,74 55,62 38,74 44,54 27,42 48,42" fill="#fde047" stroke="#b45309" stroke-width="1.5"/>
  <text x="55" y="92" text-anchor="middle" font-family="Arial, sans-serif" font-size="9.5" font-weight="bold" fill="#ffffff">HEALTH HERO</text>
</svg>
'''

    phase10_card_svg = '''<svg xmlns="http://www.w3.org/2000/svg" width="400" height="195" viewBox="0 0 400 195">
  <rect x="6" y="8" width="388" height="179" rx="24" fill="#0f172a" fill-opacity="0.22"/>
  <rect x="2" y="2" width="388" height="179" rx="24" fill="#fffbeb" stroke="#0f766e" stroke-width="3.5"/>
  <rect x="22" y="12" width="116" height="5" rx="2.5" fill="#f97316"/>
  <rect x="142" y="12" width="116" height="5" rx="2.5" fill="#cbd5e1"/>
  <rect x="262" y="12" width="116" height="5" rx="2.5" fill="#16a34a"/>
  <text x="196" y="48" text-anchor="middle" font-family="Arial, sans-serif" font-size="22" font-weight="bold" fill="#0f766e">YOUR HEALTH HERO JOURNEY</text>
  <text x="196" y="78" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" fill="#1e293b">You've learned how small habits can make a big difference!</text>
  <rect x="52" y="96" width="288" height="34" rx="10" fill="#dcfce7" stroke="#16a34a" stroke-width="2"/>
  <text x="196" y="118" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="bold" fill="#15803d">Next: Make Your Health Hero Promise</text>
  <text x="196" y="152" text-anchor="middle" font-family="Arial, sans-serif" font-size="11.5" fill="#475569">Your cumulative score is displayed above! Click Play Again to replay.</text>
</svg>
'''

    return {
        "HomeFlashbackCard": [
            registry.register_svg_text("fb_brushing", flashback_card_svg("Brush Twice Daily", "Clean teeth & fresh smile!", "#0284c7", icon_brush), 105, 62),
            registry.register_svg_text("fb_handwashing", flashback_card_svg("Wash Hands with Soap", "Before every meal!", "#0d9488", icon_handwash), 105, 62),
            registry.register_svg_text("fb_food_safety", flashback_card_svg("Safe Food Habits", "Covered food & clean utensils!", "#ea580c", icon_food), 105, 62),
            registry.register_svg_text("fb_cleanliness", flashback_card_svg("Clean Surroundings", "Keep home & school tidy!", "#16a34a", icon_clean), 105, 62),
        ],
        "HealthyIndiaBanner": [
            registry.register_svg_text("hi_msg_1", healthy_india_banner_svg("HEALTHY HABITS", "", "", 1), 210, 85),
            registry.register_svg_text("hi_msg_2", healthy_india_banner_svg("HEALTHY HABITS", "HEALTHY FAMILIES", "", 2), 210, 85),
            registry.register_svg_text("hi_msg_3", healthy_india_banner_svg("HEALTHY HABITS", "HEALTHY FAMILIES", "HEALTHY INDIA", 3), 210, 85),
        ],
        "HealthHeroEmblem": [registry.register_svg_text("health_hero_emblem", emblem_svg, 55, 55)],
        "Phase10TransitionCard": [registry.register_svg_text("phase10_card", phase10_card_svg, 200, 97)],
    }
