"""High-quality SVG assets for Classroom furniture and Food Safety Detectives mini-game."""

from __future__ import annotations

from src.assets.registry import AssetRegistry, RegisteredAsset


def _case_illustration_svg(case_num: int, w: int = 230, h: int = 136) -> str:
    """Render detailed, unmistakable food-safety illustration for cases 1..6."""
    if case_num == 1:
        # Uncovered sandwich on plate with fly nearby
        scene = (
            '<rect x="20" y="96" width="190" height="22" rx="6" fill="#d4a373" stroke="#78350f" stroke-width="2"/>'
            '<ellipse cx="115" cy="94" rx="58" ry="14" fill="#ffffff" stroke="#94a3b8" stroke-width="2"/>'
            '<polygon points="78,90 115,64 152,90" fill="#fde68a" stroke="#b45309" stroke-width="2"/>'
            '<path d="M 84 84 Q 115 78 146 84" stroke="#22c55e" stroke-width="5" stroke-linecap="round"/>'
            '<path d="M 86 80 Q 115 74 144 80" stroke="#ef4444" stroke-width="3.5" stroke-linecap="round"/>'
            '<!-- Fly -->'
            '<ellipse cx="152" cy="46" rx="7" ry="5" fill="#1e293b"/>'
            '<ellipse cx="148" cy="40" rx="5" ry="3" fill="#e2e8f0" fill-opacity="0.8" stroke="#475569" stroke-width="1"/>'
            '<ellipse cx="156" cy="40" rx="5" ry="3" fill="#e2e8f0" fill-opacity="0.8" stroke="#475569" stroke-width="1"/>'
            '<path d="M 152 54 Q 140 62 132 68" fill="none" stroke="#64748b" stroke-width="1.5" stroke-dasharray="3,3"/>'
        )
    elif case_num == 2:
        # Clean covered lunchbox with secure lid
        scene = (
            '<rect x="20" y="96" width="190" height="22" rx="6" fill="#d4a373" stroke="#78350f" stroke-width="2"/>'
            '<rect x="58" y="54" width="114" height="48" rx="12" fill="#38bdf8" stroke="#0369a1" stroke-width="2.2"/>'
            '<rect x="54" y="42" width="122" height="16" rx="8" fill="#0284c7" stroke="#0c4a6e" stroke-width="2.2"/>'
            '<rect x="92" y="36" width="46" height="8" rx="4" fill="#bae6fd" stroke="#0369a1" stroke-width="1.6"/>'
            '<path d="M 102 76 L 111 85 L 128 67" fill="none" stroke="#ffffff" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>'
        )
    elif case_num == 3:
        # Unwashed hands handling food (no soap/sink, smudged/germ-context hands reaching for apple/snack)
        scene = (
            '<rect x="20" y="96" width="190" height="22" rx="6" fill="#d4a373" stroke="#78350f" stroke-width="2"/>'
            '<circle cx="136" cy="84" r="18" fill="#ef4444" stroke="#7f1d1d" stroke-width="2"/>'
            '<path d="M 136 66 Q 140 58 146 60" fill="none" stroke="#15803d" stroke-width="2.5" stroke-linecap="round"/>'
            '<!-- Unwashed hand with smudge + crossed-out soap icon -->'
            '<path d="M 48 64 L 84 64 L 106 72 L 106 82 L 82 84 L 48 84 Z" fill="#e7a977" stroke="#2c1d18" stroke-width="2"/>'
            '<circle cx="76" cy="74" r="4" fill="#92400e" fill-opacity="0.45"/>'
            '<circle cx="92" cy="76" r="3" fill="#92400e" fill-opacity="0.45"/>'
            '<circle cx="52" cy="34" r="14" fill="#fee2e2" stroke="#dc2626" stroke-width="2"/>'
            '<line x1="43" y1="25" x2="61" y2="43" stroke="#dc2626" stroke-width="2.5"/>'
        )
    elif case_num == 4:
        # Washed fruit under clean running water
        scene = (
            '<rect x="98" y="14" width="34" height="10" rx="4" fill="#64748b" stroke="#334155" stroke-width="1.8"/>'
            '<path d="M 108 24 L 104 82 L 126 82 L 122 24 Z" fill="#38bdf8" fill-opacity="0.6" stroke="#0284c7" stroke-width="1.5"/>'
            '<circle cx="115" cy="92" r="22" fill="#ef4444" stroke="#7f1d1d" stroke-width="2"/>'
            '<ellipse cx="107" cy="84" rx="5" ry="3" fill="#ffffff" fill-opacity="0.5"/>'
            '<path d="M 115 70 Q 122 60 128 64" fill="none" stroke="#16a34a" stroke-width="3" stroke-linecap="round"/>'
            '<circle cx="84" cy="78" r="4" fill="#7dd3fc"/><circle cx="146" cy="82" r="4" fill="#7dd3fc"/>'
        )
    elif case_num == 5:
        # Dirty food preparation surface with crumbs, spills, and messy knife
        scene = (
            '<rect x="20" y="76" width="190" height="40" rx="8" fill="#d4a373" stroke="#78350f" stroke-width="2"/>'
            '<ellipse cx="74" cy="92" rx="18" ry="8" fill="#92400e" fill-opacity="0.55"/>'
            '<ellipse cx="148" cy="98" rx="14" ry="6" fill="#ca8a04" fill-opacity="0.55"/>'
            '<circle cx="106" cy="88" r="3" fill="#78350f"/><circle cx="118" cy="96" r="2.5" fill="#78350f"/>'
            '<circle cx="126" cy="86" r="3" fill="#78350f"/>'
            '<rect x="78" y="58" width="68" height="10" rx="3" fill="#cbd5e1" stroke="#475569" stroke-width="1.6"/>'
            '<circle cx="102" cy="63" r="3" fill="#92400e" fill-opacity="0.6"/>'
        )
    else:
        # Clean food preparation surface with clean board & utensils
        scene = (
            '<rect x="20" y="76" width="190" height="40" rx="8" fill="#fefce8" stroke="#0f766e" stroke-width="2"/>'
            '<rect x="48" y="64" width="96" height="24" rx="6" fill="#bbf7d0" stroke="#16a34a" stroke-width="1.8"/>'
            '<circle cx="84" cy="72" r="9" fill="#ef4444" stroke="#7f1d1d" stroke-width="1.5"/>'
            '<rect x="156" y="66" width="32" height="14" rx="4" fill="#e2e8f0" stroke="#475569" stroke-width="1.5"/>'
            '<path d="M 164 44 L 167 50 L 173 53 L 167 56 L 164 62 L 161 56 L 155 53 L 161 50 Z" fill="#fde047" stroke="#f59e0b" stroke-width="1.2"/>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
  <rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="18" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2"/>
  {scene}
</svg>
'''


def register_school_assets(
    registry: AssetRegistry,
    *,
    include_blackboard: bool = False,
) -> dict[str, list[RegisteredAsset]]:
    """Register classroom furniture and Food Safety Detectives SVG assets."""
    classroom_chair_svg = '''<svg xmlns="http://www.w3.org/2000/svg" width="84" height="126" viewBox="0 0 84 126">
  <ellipse cx="42" cy="119" rx="32" ry="5" fill="#000000" fill-opacity="0.16"/>
  <rect x="16" y="72" width="10" height="46" rx="3" fill="#8b5a2b" stroke="#4a2c11" stroke-width="2"/>
  <rect x="58" y="72" width="10" height="46" rx="3" fill="#a47148" stroke="#4a2c11" stroke-width="2"/>
  <rect x="13" y="14" width="14" height="62" rx="5" fill="#a47148" stroke="#4a2c11" stroke-width="2"/>
  <rect x="14" y="66" width="56" height="12" rx="4" fill="#a47148" stroke="#4a2c11" stroke-width="2"/>
  <rect x="18" y="60" width="48" height="8" rx="4" fill="#3b82f6" stroke="#1e3a8a" stroke-width="1.5"/>
</svg>
'''

    classroom_desk_svg = '''<svg xmlns="http://www.w3.org/2000/svg" width="136" height="102" viewBox="0 0 136 102">
  <rect x="14" y="28" width="12" height="68" rx="3" fill="#8b5a2b" stroke="#4a2c11" stroke-width="2"/>
  <rect x="110" y="28" width="12" height="68" rx="3" fill="#8b5a2b" stroke="#4a2c11" stroke-width="2"/>
  <rect x="12" y="24" width="112" height="16" rx="3" fill="#9c6644" stroke="#4a2c11" stroke-width="2"/>
  <rect x="4" y="8" width="128" height="20" rx="6" fill="#d4a373" stroke="#4a2c11" stroke-width="2.2"/>
  <!-- Notebook & pencil on desk -->
  <rect x="38" y="4" width="42" height="12" rx="3" fill="#38bdf8" stroke="#0369a1" stroke-width="1.5"/>
  <rect x="86" y="7" width="24" height="5" rx="2" fill="#fbbf24" stroke="#92400e" stroke-width="1.2"/>
</svg>
'''

    backpack_svg = '''<svg xmlns="http://www.w3.org/2000/svg" width="56" height="64" viewBox="0 0 56 64">
  <ellipse cx="28" cy="58" rx="22" ry="4.5" fill="#000000" fill-opacity="0.16"/>
  <rect x="10" y="12" width="36" height="44" rx="10" fill="#f59e0b" stroke="#92400e" stroke-width="2"/>
  <rect x="15" y="30" width="26" height="18" rx="6" fill="#fbbf24" stroke="#92400e" stroke-width="1.6"/>
  <path d="M 21 12 Q 28 3 35 12" fill="none" stroke="#92400e" stroke-width="3" stroke-linecap="round"/>
</svg>
'''

    detective_intro_svg = '''<svg xmlns="http://www.w3.org/2000/svg" width="390" height="190" viewBox="0 0 390 190">
  <rect x="6" y="8" width="378" height="174" rx="24" fill="#0f172a" fill-opacity="0.2"/>
  <rect x="2" y="2" width="378" height="174" rx="24" fill="#fffdf7" stroke="#0284c7" stroke-width="3.2"/>
  <rect x="2" y="2" width="378" height="44" rx="22" fill="#0284c7"/>
  <text x="191" y="30" text-anchor="middle" font-family="Arial, sans-serif" font-size="18" font-weight="bold" fill="#ffffff">FOOD SAFETY DETECTIVES</text>
  <text x="191" y="70" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="bold" fill="#0f172a">Investigate six situations and find the safer choices!</text>
  <text x="191" y="98" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#334155">1. Select an investigation card.</text>
  <text x="191" y="118" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#334155">2. Choose Safer Practice or Risky Practice.</text>
  <text x="191" y="138" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#334155">3. Learn why it matters and complete all 6 cases!</text>
</svg>
'''

    case_titles = (
        (1, "Uncovered Sandwich", "Food left uncovered with a fly nearby."),
        (2, "Covered Lunchbox", "Fresh food stored in a clean, covered box."),
        (3, "Unwashed Hands", "Handling food without washing hands first."),
        (4, "Washed Fruit", "Rinsing fresh fruit under clean water."),
        (5, "Dirty Prep Surface", "Preparing food on a messy, dirty counter."),
        (6, "Clean Prep Area", "Preparing food on a clean surface & utensils."),
    )

    def case_card_svg(num: int, title: str, done: bool) -> str:
        border = "#16a34a" if done else "#0284c7"
        bg = "#f0fdf4" if done else "#ffffff"
        badge = (
            '<circle cx="118" cy="18" r="11" fill="#16a34a" stroke="#ffffff" stroke-width="2"/>'
            '<path d="M 113 18 L 117 22 L 124 14" fill="none" stroke="#ffffff" stroke-width="2.5" stroke-linecap="round"/>'
            if done
            else ""
        )
        return f'''<svg xmlns="http://www.w3.org/2000/svg" width="136" height="100" viewBox="0 0 136 100">
  <rect x="3" y="5" width="130" height="92" rx="14" fill="#0f172a" fill-opacity="0.14"/>
  <rect x="2" y="2" width="130" height="92" rx="14" fill="{bg}" stroke="{border}" stroke-width="2.5"/>
  <g transform="translate(18, 6) scale(0.43)">{_case_illustration_svg(num)}</g>
  <text x="67" y="82" text-anchor="middle" font-family="Arial, sans-serif" font-size="10.5" font-weight="bold" fill="#0f172a">#{num}: {title}</text>
  {badge}
</svg>
'''

    def inv_panel_svg(num: int, title: str, desc: str) -> str:
        return f'''<svg xmlns="http://www.w3.org/2000/svg" width="350" height="225" viewBox="0 0 350 225">
  <rect x="4" y="6" width="342" height="215" rx="22" fill="#0f172a" fill-opacity="0.18"/>
  <rect x="2" y="2" width="342" height="215" rx="22" fill="#ffffff" stroke="#0284c7" stroke-width="3"/>
  <text x="173" y="28" text-anchor="middle" font-family="Arial, sans-serif" font-size="15" font-weight="bold" fill="#0369a1">Case #{num}: {title}</text>
  <g transform="translate(58, 36)">{_case_illustration_svg(num)}</g>
  <text x="173" y="196" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="bold" fill="#334155">{desc}</text>
</svg>
'''

    def choice_btn_svg(label: str, c1: str, border: str, icon: str) -> str:
        return f'''<svg xmlns="http://www.w3.org/2000/svg" width="164" height="48" viewBox="0 0 164 48">
  <rect x="2" y="4" width="160" height="42" rx="15" fill="#0f172a" fill-opacity="0.2"/>
  <rect x="2" y="2" width="160" height="42" rx="15" fill="{c1}" stroke="{border}" stroke-width="2.4"/>
  {icon}
  <text x="92" y="29" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="bold" fill="#ffffff">{label}</text>
</svg>
'''

    shield_icon = '<path d="M 18 14 L 26 14 L 26 24 Q 22 30 18 24 Z" fill="#ffffff"/>'
    warn_icon = '<polygon points="22,13 14,29 30,29" fill="#ffffff"/><text x="22" y="27" text-anchor="middle" font-family="Arial" font-size="11" font-weight="bold" fill="#d97706">!</text>'

    case_feedback_copy = {
        1: ("Risky Practice", "Uncovered food can be exposed to flies and contamination.", "Keep food covered."),
        2: ("Safer Practice", "A clean, covered lunchbox helps protect food from", "contamination."),
        3: ("Risky Practice", "Unwashed hands can transfer harmful germs to food.", "Wash your hands with soap before handling food."),
        4: ("Safer Practice", "Washing fruit with clean running water helps remove", "dirt and reduce contamination."),
        5: ("Risky Practice", "Dirty surfaces and utensils can contaminate food.", "Keep preparation areas clean."),
        6: ("Safer Practice", "Using clean surfaces and utensils helps reduce the", "risk of food contamination."),
    }

    def fb_svg(num: int, is_correct: bool) -> str:
        cls_label, l1, l2 = case_feedback_copy[num]
        header = "Excellent investigation!" if is_correct else "Good try! Let's learn why."
        hdr_col = "#16a34a" if is_correct else "#d97706"
        return f'''<svg xmlns="http://www.w3.org/2000/svg" width="380" height="145" viewBox="0 0 380 145">
  <rect x="4" y="6" width="372" height="135" rx="20" fill="#0f172a" fill-opacity="0.18"/>
  <rect x="2" y="2" width="372" height="135" rx="20" fill="#fffdf7" stroke="{hdr_col}" stroke-width="3"/>
  <rect x="2" y="2" width="372" height="36" rx="18" fill="{hdr_col}"/>
  <text x="188" y="26" text-anchor="middle" font-family="Arial, sans-serif" font-size="15" font-weight="bold" fill="#ffffff">{header} ({cls_label})</text>
  <text x="188" y="68" text-anchor="middle" font-family="Arial, sans-serif" font-size="12.5" fill="#1e293b">{l1}</text>
  <text x="188" y="88" text-anchor="middle" font-family="Arial, sans-serif" font-size="12.5" fill="#1e293b">{l2}</text>
</svg>
'''

    def inv_prog_svg(done_count: int) -> str:
        return f'''<svg xmlns="http://www.w3.org/2000/svg" width="220" height="36" viewBox="0 0 220 36">
  <rect x="2" y="2" width="216" height="32" rx="14" fill="#ffffff" fill-opacity="0.95" stroke="#0284c7" stroke-width="2.2"/>
  <text x="110" y="22" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="bold" fill="#0369a1">Investigations completed: {done_count}/6</text>
</svg>
'''

    def food_score_svg(score: int) -> str:
        return f'''<svg xmlns="http://www.w3.org/2000/svg" width="170" height="36" viewBox="0 0 170 36">
  <rect x="2" y="2" width="166" height="32" rx="14" fill="#fef3c7" stroke="#f59e0b" stroke-width="2.2"/>
  <text x="85" y="22" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="bold" fill="#92400e">Mission score: {score}/60</text>
</svg>
'''

    detective_card_svg = '''<svg xmlns="http://www.w3.org/2000/svg" width="380" height="190" viewBox="0 0 380 190">
  <rect x="6" y="8" width="368" height="174" rx="24" fill="#0f172a" fill-opacity="0.22"/>
  <rect x="2" y="2" width="368" height="174" rx="24" fill="#fffdf7" stroke="#0284c7" stroke-width="3.2"/>
  <rect x="2" y="2" width="368" height="42" rx="22" fill="#0284c7"/>
  <text x="186" y="29" text-anchor="middle" font-family="Arial, sans-serif" font-size="17" font-weight="bold" fill="#ffffff">MISSION COMPLETE! Food Safety Detective</text>
  <text x="186" y="68" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="bold" fill="#0f766e">Investigations completed: 6/6</text>
  <text x="186" y="96" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#334155">Keep food covered, wash your hands, and use clean</text>
  <text x="186" y="114" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#334155">surfaces and utensils.</text>
</svg>
'''

    home_card_svg = '''<svg xmlns="http://www.w3.org/2000/svg" width="380" height="170" viewBox="0 0 380 170">
  <rect x="6" y="8" width="368" height="154" rx="22" fill="#0f172a" fill-opacity="0.2"/>
  <rect x="2" y="2" width="368" height="154" rx="22" fill="#fffbeb" stroke="#d97706" stroke-width="3"/>
  <text x="186" y="52" text-anchor="middle" font-family="Arial, sans-serif" font-size="21" font-weight="bold" fill="#b45309">Time to Go Home!</text>
  <text x="186" y="84" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="bold" fill="#78350f">Next: Sharing Healthy Habits</text>
  <text x="186" y="112" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" fill="#451a03">Evening home &amp; Healthy India Pledge coming in Phase 9!</text>
</svg>
'''

    assets: dict[str, list[RegisteredAsset]] = {
        "ClassroomChair": [registry.register_svg_text("classroom_chair", classroom_chair_svg, 42, 63)],
        "ClassroomDeskForeground": [registry.register_svg_text("classroom_desk_fg", classroom_desk_svg, 68, 51)],
        "AaravBackpack": [registry.register_svg_text("school_backpack", backpack_svg, 28, 32)],
        "DetectiveIntroCard": [registry.register_svg_text("detective_intro_card", detective_intro_svg, 195, 95)],
        "StartInvestigationButton": [
            registry.register_svg_text("start_inv_normal", choice_btn_svg("Start Investigation", "#0284c7", "#0369a1", ""), 82, 24),
            registry.register_svg_text("start_inv_hover", choice_btn_svg("Start Investigation", "#38bdf8", "#0369a1", ""), 82, 24),
        ],
        "InvestigationPanel": [
            registry.register_svg_text(f"inv_case_{n}", inv_panel_svg(n, t, d), 175, 112)
            for n, t, d in case_titles
        ],
        "SaferPracticeButton": [
            registry.register_svg_text("safer_normal", choice_btn_svg("SAFER PRACTICE", "#16a34a", "#14532d", shield_icon), 82, 24),
            registry.register_svg_text("safer_hover", choice_btn_svg("SAFER PRACTICE", "#22c55e", "#14532d", shield_icon), 82, 24),
        ],
        "RiskyPracticeButton": [
            registry.register_svg_text("risky_normal", choice_btn_svg("RISKY PRACTICE", "#ea580c", "#7c2d12", warn_icon), 82, 24),
            registry.register_svg_text("risky_hover", choice_btn_svg("RISKY PRACTICE", "#f97316", "#7c2d12", warn_icon), 82, 24),
        ],
        "InvestigationFeedback": [
            *[registry.register_svg_text(f"fb_correct_{n}", fb_svg(n, True), 190, 72) for n in range(1, 7)],
            *[registry.register_svg_text(f"fb_incorrect_{n}", fb_svg(n, False), 190, 72) for n in range(1, 7)],
        ],
        "InvestigationContinueButton": [
            registry.register_svg_text("inv_cont_normal", choice_btn_svg("Continue", "#0284c7", "#0369a1", ""), 82, 24),
            registry.register_svg_text("inv_cont_hover", choice_btn_svg("Continue", "#38bdf8", "#0369a1", ""), 82, 24),
        ],
        "InvestigationProgress": [
            registry.register_svg_text(f"inv_prog_{i}", inv_prog_svg(i), 110, 18) for i in range(7)
        ],
        "FoodScoreDisplay": [
            registry.register_svg_text(f"fscore_{s}", food_score_svg(s), 85, 18) for s in range(0, 61, 10)
        ],
        "DetectiveAchievementCard": [
            registry.register_svg_text("detective_card", detective_card_svg, 190, 95),
        ],
        "ReturnClassroomButton": [
            registry.register_svg_text("ret_cls_normal", choice_btn_svg("Return to Classroom", "#10b981", "#065f46", ""), 82, 24),
            registry.register_svg_text("ret_cls_hover", choice_btn_svg("Return to Classroom", "#34d399", "#065f46", ""), 82, 24),
        ],
        "HomeDepartureCard": [
            registry.register_svg_text("home_card", home_card_svg, 190, 85),
        ],
    }
    for n, t, _ in case_titles:
        assets[f"FoodCase{n}"] = [
            registry.register_svg_text(f"case_{n}_normal", case_card_svg(n, t, False), 68, 50),
            registry.register_svg_text(f"case_{n}_done", case_card_svg(n, t, True), 68, 50),
        ]
    if include_blackboard:
        def blackboard_svg(title: str, subtitle: str) -> str:
            return f'''<svg xmlns="http://www.w3.org/2000/svg" width="220" height="96" viewBox="0 0 220 96">
  <rect x="2" y="2" width="216" height="92" rx="8" fill="#14532d" stroke="#92400e" stroke-width="5"/>
  <rect x="8" y="8" width="204" height="80" rx="4" fill="#166534"/>
  <text x="110" y="29" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="bold" fill="#fef08a">{title}</text>
  <text x="110" y="45" text-anchor="middle" font-family="Arial, sans-serif" font-size="9.5" fill="#dcfce7">{subtitle}</text>
  <!-- 4 simple hygiene icons: Covered food, Clean hands, Washed fruit, Clean utensils -->
  <ellipse cx="38" cy="70" rx="14" ry="7" fill="#fef3c7" stroke="#fde047" stroke-width="1.5"/>
  <path d="M 24 70 A 14 12 0 0 1 52 70 Z" fill="#93c5fd" fill-opacity="0.7" stroke="#ffffff" stroke-width="1.5"/>
  <circle cx="86" cy="68" r="9" fill="#fbcfe8" stroke="#ffffff" stroke-width="1.5"/>
  <circle cx="94" cy="62" r="3" fill="#e0f2fe"/><circle cx="79" cy="63" r="2.5" fill="#e0f2fe"/>
  <circle cx="134" cy="69" r="9" fill="#ef4444" stroke="#fca5a5" stroke-width="1.5"/>
  <path d="M 134 59 Q 138 54 142 57" stroke="#4ade80" stroke-width="2" fill="none"/>
  <line x1="174" y1="58" x2="174" y2="78" stroke="#e2e8f0" stroke-width="2.5" stroke-linecap="round"/>
  <line x1="184" y1="58" x2="184" y2="78" stroke="#e2e8f0" stroke-width="2.5" stroke-linecap="round"/>
  <circle cx="184" cy="61" r="4" fill="#e2e8f0"/>
</svg>
'''
        assets["ClassroomBlackboard"] = [
            registry.register_svg_text("board_food_safety", blackboard_svg("FOOD SAFETY", "Prepare • Handle • Store Safely"), 110, 48),
            registry.register_svg_text("board_detectives", blackboard_svg("FOOD SAFETY DETECTIVES", "Spot Safer vs. Risky Practices!"), 110, 48),
        ]
    return assets
