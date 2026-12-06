"""High-quality 2D storybook SVG backdrops and UI/interactive assets for Phase 10 Quiz & Pledge."""

from __future__ import annotations

import html
import textwrap

from src.assets.registry import AssetRegistry, RegisteredAsset
from src.game.story_data import FINAL_QUIZ_DEFS


def register_final_svg_backdrops(registry: AssetRegistry) -> dict[str, RegisteredAsset]:
    """Register BG_FinalQuiz and BG_Pledge 480x360 storybook vector backdrops."""
    final_quiz_svg = '''<svg xmlns="http://www.w3.org/2000/svg" width="480" height="360" viewBox="0 0 480 360">
  <defs>
    <linearGradient id="quizBg" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#0f172a"/>
      <stop offset="55%" stop-color="#1e3a8a"/>
      <stop offset="100%" stop-color="#0f766e"/>
    </linearGradient>
  </defs>
  <rect width="480" height="360" fill="url(#quizBg)"/>
  <!-- Subtle science decorations -->
  <circle cx="46" cy="54" r="24" fill="#38bdf8" fill-opacity="0.14" stroke="#7dd3fc" stroke-opacity="0.35" stroke-width="2"/>
  <circle cx="436" cy="58" r="28" fill="#2dd4bf" fill-opacity="0.14" stroke="#5eead4" stroke-opacity="0.35" stroke-width="2"/>
  <circle cx="40" cy="306" r="18" fill="#fde047" fill-opacity="0.12"/>
  <circle cx="442" cy="302" r="20" fill="#fde047" fill-opacity="0.12"/>
  <!-- Lab floor -->
  <rect y="286" width="480" height="74" fill="#0f172a" fill-opacity="0.45"/>
  <line x1="0" y1="286" x2="480" y2="286" stroke="#2dd4bf" stroke-opacity="0.4" stroke-width="2"/>
</svg>
'''

    pledge_svg = '''<svg xmlns="http://www.w3.org/2000/svg" width="480" height="360" viewBox="0 0 480 360">
  <defs>
    <linearGradient id="pledgeBg" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#fffbeb"/>
      <stop offset="60%" stop-color="#fef3c7"/>
      <stop offset="100%" stop-color="#dcfce7"/>
    </linearGradient>
    <radialGradient id="spotGlow" cx="0.5" cy="0.38" r="0.55">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="0.95"/>
      <stop offset="100%" stop-color="#fef3c7" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect width="480" height="360" fill="url(#pledgeBg)"/>
  <circle cx="240" cy="145" r="210" fill="url(#spotGlow)"/>
  <!-- Subtle Indian tricolour-inspired celebration ribbon -->
  <path d="M 0 12 Q 120 30 240 12 Q 360 -4 480 14" fill="none" stroke="#f97316" stroke-width="6"/>
  <path d="M 0 18 Q 120 36 240 18 Q 360 2 480 20" fill="none" stroke="#ffffff" stroke-width="5"/>
  <path d="M 0 24 Q 120 42 240 24 Q 360 8 480 26" fill="none" stroke="#16a34a" stroke-width="6"/>
  <!-- Ceremony stage floor -->
  <rect y="286" width="480" height="74" fill="#fde68a"/>
  <line x1="0" y1="286" x2="480" y2="286" stroke="#d97706" stroke-width="2"/>
</svg>
'''
    return {
        "BG_FinalQuiz": registry.register_svg_text("BG_FinalQuiz", final_quiz_svg, 240, 180),
        "BG_Pledge": registry.register_svg_text("BG_Pledge", pledge_svg, 240, 180),
    }


def register_final_chapter_assets(registry: AssetRegistry) -> dict[str, list[RegisteredAsset]]:
    """Register all SVG costumes for Final Quiz and Interactive Health Hero Pledge."""

    def btn_svg(w: int, h: int, label: str, fill: str, stroke: str, font_size: int = 14) -> str:
        esc = html.escape(label)
        return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
  <rect x="2" y="4" width="{w-4}" height="{h-6}" rx="12" fill="#0f172a" fill-opacity="0.22"/>
  <rect x="2" y="2" width="{w-4}" height="{h-6}" rx="12" fill="{fill}" stroke="{stroke}" stroke-width="2.4"/>
  <text x="{w//2}" y="{h//2 + 4}" text-anchor="middle" font-family="Arial, sans-serif" font-size="{font_size}" font-weight="bold" fill="#ffffff">{esc}</text>
</svg>
'''

    quiz_title_svg = '''<svg xmlns="http://www.w3.org/2000/svg" width="380" height="146" viewBox="0 0 380 146">
  <rect x="4" y="6" width="372" height="134" rx="22" fill="#0f172a" fill-opacity="0.24"/>
  <rect x="2" y="2" width="372" height="134" rx="22" fill="#fffbeb" stroke="#0f766e" stroke-width="3.5"/>
  <text x="188" y="48" text-anchor="middle" font-family="Arial, sans-serif" font-size="18" font-weight="bold" fill="#0f766e">ULTIMATE HEALTH HERO CHALLENGE</text>
  <text x="188" y="78" text-anchor="middle" font-family="Arial, sans-serif" font-size="13.5" font-weight="bold" fill="#1e293b">Let's see what you've learned!</text>
  <text x="188" y="106" text-anchor="middle" font-family="Arial, sans-serif" font-size="11.5" fill="#475569">5 questions • 10 points each • Click Start Challenge below</text>
</svg>
'''

    def q_panel_svg(q_num: int, topic: str, question: str) -> str:
        lines = textwrap.wrap(question, width=38)[:2]
        t1 = html.escape(lines[0])
        t2 = html.escape(lines[1]) if len(lines) > 1 else ""
        return f'''<svg xmlns="http://www.w3.org/2000/svg" width="320" height="92" viewBox="0 0 320 92">
  <rect x="3" y="4" width="314" height="84" rx="16" fill="#0f172a" fill-opacity="0.22"/>
  <rect x="1" y="1" width="314" height="84" rx="16" fill="#ffffff" stroke="#0284c7" stroke-width="2.6"/>
  <rect x="12" y="8" width="136" height="18" rx="9" fill="#e0f2fe"/>
  <text x="80" y="20" text-anchor="middle" font-family="Arial, sans-serif" font-size="10" font-weight="bold" fill="#0369a1">Q{q_num}: {html.escape(topic)}</text>
  <text x="158" y="46" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="bold" fill="#0f172a">{t1}</text>
  <text x="158" y="66" text-anchor="middle" font-family="Arial, sans-serif" font-size="13" font-weight="bold" fill="#0f172a">{t2}</text>
</svg>
'''

    def q_fb_svg(ok: bool, feedback: str) -> str:
        prefix = "Excellent work! " if ok else "Good try! Here's what to remember: "
        lines = textwrap.wrap(prefix + feedback, width=46)[:2]
        bg = "#dcfce7" if ok else "#fef3c7"
        stroke = "#16a34a" if ok else "#d97706"
        fg = "#14532d" if ok else "#78350f"
        t1 = html.escape(lines[0])
        t2 = html.escape(lines[1]) if len(lines) > 1 else ""
        return f'''<svg xmlns="http://www.w3.org/2000/svg" width="340" height="62" viewBox="0 0 340 62">
  <rect x="2" y="2" width="336" height="58" rx="14" fill="{bg}" stroke="{stroke}" stroke-width="2.4"/>
  <text x="170" y="24" text-anchor="middle" font-family="Arial, sans-serif" font-size="11.5" font-weight="bold" fill="{fg}">{t1}</text>
  <text x="170" y="43" text-anchor="middle" font-family="Arial, sans-serif" font-size="11.5" font-weight="bold" fill="{fg}">{t2}</text>
</svg>
'''

    def q_badge_svg(label: str, fill: str, stroke: str) -> str:
        return f'''<svg xmlns="http://www.w3.org/2000/svg" width="136" height="30" viewBox="0 0 136 30">
  <rect x="1" y="1" width="134" height="28" rx="10" fill="{fill}" stroke="{stroke}" stroke-width="2"/>
  <text x="68" y="19" text-anchor="middle" font-family="Arial, sans-serif" font-size="11.5" font-weight="bold" fill="#ffffff">{html.escape(label)}</text>
</svg>
'''

    def q_done_svg(score: int) -> str:
        return f'''<svg xmlns="http://www.w3.org/2000/svg" width="340" height="120" viewBox="0 0 340 120">
  <rect x="4" y="6" width="332" height="108" rx="20" fill="#0f172a" fill-opacity="0.24"/>
  <rect x="2" y="2" width="332" height="108" rx="20" fill="#fffbeb" stroke="#16a34a" stroke-width="3"/>
  <text x="168" y="44" text-anchor="middle" font-family="Arial, sans-serif" font-size="20" font-weight="bold" fill="#15803d">CHALLENGE COMPLETE!</text>
  <text x="168" y="78" text-anchor="middle" font-family="Arial, sans-serif" font-size="15" font-weight="bold" fill="#0f172a">Your quiz score: {score}/50</text>
</svg>
'''

    pledge_header_svg = '''<svg xmlns="http://www.w3.org/2000/svg" width="360" height="58" viewBox="0 0 360 58">
  <rect x="2" y="2" width="356" height="54" rx="16" fill="#ffffff" fill-opacity="0.94" stroke="#0f766e" stroke-width="2.5"/>
  <text x="180" y="26" text-anchor="middle" font-family="Arial, sans-serif" font-size="17" font-weight="bold" fill="#0f766e">THE HEALTH HERO PLEDGE</text>
  <text x="180" y="45" text-anchor="middle" font-family="Arial, sans-serif" font-size="11.5" font-weight="bold" fill="#334155">Three promises for a healthier tomorrow! Click each card.</text>
</svg>
'''

    def promise_card_svg(title: str, text: str, done: bool, icon_svg: str) -> str:
        bg = "#dcfce7" if done else "#ffffff"
        stroke = "#16a34a" if done else "#0284c7"
        chk = (
            '<circle cx="116" cy="20" r="10" fill="#16a34a"/>'
            '<path d="M 111 20 L 115 24 L 122 16" stroke="#ffffff" stroke-width="2.4" fill="none" stroke-linecap="round"/>'
            if done
            else ""
        )
        lines = textwrap.wrap(text, width=22)[:3]
        tspans = "".join(
            f'<text x="68" y="{94 + i * 13}" text-anchor="middle" font-family="Arial, sans-serif" font-size="9.5" font-weight="bold" fill="#1e293b">{html.escape(ln)}</text>'
            for i, ln in enumerate(lines)
        )
        return f'''<svg xmlns="http://www.w3.org/2000/svg" width="136" height="136" viewBox="0 0 136 136">
  <rect x="3" y="5" width="130" height="126" rx="16" fill="#0f172a" fill-opacity="0.16"/>
  <rect x="1" y="1" width="130" height="126" rx="16" fill="{bg}" stroke="{stroke}" stroke-width="2.5"/>
  <text x="64" y="22" text-anchor="middle" font-family="Arial, sans-serif" font-size="10.5" font-weight="bold" fill="{stroke}">{html.escape(title)}</text>
  {chk}
  {icon_svg}
  {tspans}
</svg>
'''

    p1_icon = '<rect x="34" y="48" width="44" height="7" rx="3.5" fill="#0284c7"/><rect x="64" y="40" width="14" height="8" rx="2" fill="#bae6fd"/><circle cx="94" cy="52" r="11" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.8"/>'
    p2_icon = '<circle cx="52" cy="52" r="12" fill="#fbcfe8" stroke="#db2777" stroke-width="1.8"/><circle cx="68" cy="52" r="12" fill="#fbcfe8" stroke="#db2777" stroke-width="1.8"/><rect x="82" y="42" width="22" height="18" rx="5" fill="#38bdf8" stroke="#0369a1" stroke-width="1.6"/>'
    p3_icon = '<rect x="36" y="46" width="34" height="18" rx="5" fill="#38bdf8" stroke="#0369a1" stroke-width="1.8"/><rect x="80" y="40" width="22" height="24" rx="4" fill="#16a34a" stroke="#14532d" stroke-width="1.8"/>'

    def emblem_svg(lit: int) -> str:
        c1 = "#f97316" if lit >= 1 else "#cbd5e1"
        c2 = "#0d9488" if lit >= 2 else "#cbd5e1"
        c3 = "#16a34a" if lit >= 3 else "#cbd5e1"
        star = "#fde047" if lit >= 3 else "#e2e8f0"
        return f'''<svg xmlns="http://www.w3.org/2000/svg" width="96" height="96" viewBox="0 0 96 96">
  <circle cx="48" cy="48" r="42" fill="#ffffff" stroke="#d97706" stroke-width="3.5"/>
  <path d="M 48 10 A 38 38 0 0 1 81 67 L 48 48 Z" fill="{c1}"/>
  <path d="M 81 67 A 38 38 0 0 1 15 67 L 48 48 Z" fill="{c2}"/>
  <path d="M 15 67 A 38 38 0 0 1 48 10 L 48 48 Z" fill="{c3}"/>
  <polygon points="48,22 54,38 71,38 57,48 62,64 48,54 34,64 39,48 25,38 42,38" fill="{star}" stroke="#92400e" stroke-width="1.5"/>
</svg>
'''

    def confetti_svg(shift: int) -> str:
        return f'''<svg xmlns="http://www.w3.org/2000/svg" width="440" height="240" viewBox="0 0 440 240">
  <polygon points="{48+shift},28 {52+shift},38 {62+shift},40 {54+shift},47 {56+shift},57 {48+shift},52 {40+shift},57 {42+shift},47 {34+shift},40 {44+shift},38" fill="#fde047"/>
  <polygon points="{386-shift},34 {390-shift},44 {400-shift},46 {392-shift},53 {394-shift},63 {386-shift},58 {378-shift},63 {380-shift},53 {372-shift},46 {382-shift},44" fill="#fde047"/>
  <circle cx="{110+shift}" cy="{44+shift}" r="6" fill="#f97316"/>
  <circle cx="{320-shift}" cy="{52+shift}" r="6" fill="#16a34a"/>
  <circle cx="{170-shift}" cy="{28+shift}" r="5" fill="#38bdf8"/>
  <circle cx="{268+shift}" cy="{32+shift}" r="5" fill="#ec4899"/>
  <rect x="{84+shift}" y="90" width="8" height="14" rx="2" fill="#22c55e" transform="rotate(20 {84+shift} 90)"/>
  <rect x="{348-shift}" y="96" width="8" height="14" rx="2" fill="#f97316" transform="rotate(-25 {348-shift} 96)"/>
</svg>
'''

    closing_1 = '''<svg xmlns="http://www.w3.org/2000/svg" width="380" height="130" viewBox="0 0 380 130">
  <rect x="4" y="6" width="372" height="118" rx="22" fill="#0f172a" fill-opacity="0.22"/>
  <rect x="2" y="2" width="372" height="118" rx="22" fill="#ffffff" stroke="#0f766e" stroke-width="3.2"/>
  <text x="188" y="42" text-anchor="middle" font-family="Arial, sans-serif" font-size="20" font-weight="bold" fill="#f97316">HEALTHY ME</text>
  <text x="188" y="70" text-anchor="middle" font-family="Arial, sans-serif" font-size="20" font-weight="bold" fill="#0f766e">HEALTHY FAMILY</text>
  <text x="188" y="98" text-anchor="middle" font-family="Arial, sans-serif" font-size="22" font-weight="bold" fill="#16a34a">HEALTHY INDIA</text>
</svg>
'''

    closing_2 = '''<svg xmlns="http://www.w3.org/2000/svg" width="380" height="142" viewBox="0 0 380 142">
  <rect x="4" y="6" width="372" height="130" rx="22" fill="#0f172a" fill-opacity="0.22"/>
  <rect x="2" y="2" width="372" height="130" rx="22" fill="#fffbeb" stroke="#d97706" stroke-width="3.2"/>
  <text x="188" y="42" text-anchor="middle" font-family="Arial, sans-serif" font-size="22" font-weight="bold" fill="#0f766e">HEALTHLAB</text>
  <text x="188" y="70" text-anchor="middle" font-family="Arial, sans-serif" font-size="14" font-weight="bold" fill="#334155">Small habits. Big protection!</text>
  <text x="188" y="106" text-anchor="middle" font-family="Arial, sans-serif" font-size="18" font-weight="bold" fill="#15803d">Congratulations, Health Hero!</text>
</svg>
'''

    opt_a_assets, opt_b_assets, opt_c_assets = [], [], []
    for q in FINAL_QUIZ_DEFS:
        for letter, text, target in (("A", q.option_a, opt_a_assets), ("B", q.option_b, opt_b_assets), ("C", q.option_c, opt_c_assets)):
            target.append(registry.register_svg_text(f"opt_{letter}_q{q.q_id}_normal", btn_svg(280, 38, text, "#0284c7", "#0369a1", 12), 140, 19))
            target.append(registry.register_svg_text(f"opt_{letter}_q{q.q_id}_correct", btn_svg(280, 38, text, "#16a34a", "#14532d", 12), 140, 19))
            target.append(registry.register_svg_text(f"opt_{letter}_q{q.q_id}_wrong", btn_svg(280, 38, text, "#ea580c", "#7c2d12", 12), 140, 19))

    return {
        "QuizTitleCard": [registry.register_svg_text("quiz_title_card", quiz_title_svg, 190, 73)],
        "StartChallengeButton": [
            registry.register_svg_text("start_ch_normal", btn_svg(190, 44, "Start Challenge", "#16a34a", "#14532d", 15), 95, 22),
            registry.register_svg_text("start_ch_hover", btn_svg(190, 44, "Start Challenge", "#22c55e", "#14532d", 15), 95, 22),
        ],
        "QuizQuestionPanel": [
            registry.register_svg_text(f"quiz_q{q.q_id}", q_panel_svg(q.q_id, q.topic, q.question), 160, 46)
            for q in FINAL_QUIZ_DEFS
        ],
        "QuizOptionA": opt_a_assets,
        "QuizOptionB": opt_b_assets,
        "QuizOptionC": opt_c_assets,
        "QuizFeedbackBanner": [
            *[registry.register_svg_text(f"qfb_correct_{q.q_id}", q_fb_svg(True, q.feedback), 170, 31) for q in FINAL_QUIZ_DEFS],
            *[registry.register_svg_text(f"qfb_try_{q.q_id}", q_fb_svg(False, q.feedback), 170, 31) for q in FINAL_QUIZ_DEFS],
        ],
        "QuizProgressDisplay": [
            registry.register_svg_text(f"qprog_{i}", q_badge_svg(f"Question {i}/5", "#0369a1", "#0c4a6e"), 68, 15)
            for i in range(1, 6)
        ],
        "QuizScoreDisplay": [
            registry.register_svg_text(f"qscore_{s}", q_badge_svg(f"Quiz: {s}/50", "#0f766e", "#115e59"), 68, 15)
            for s in range(0, 51, 10)
        ],
        "QuizCompleteCard": [
            registry.register_svg_text(f"qdone_{s}", q_done_svg(s), 170, 60)
            for s in range(0, 51, 10)
        ],
        "PledgeHeaderBanner": [registry.register_svg_text("pledge_header", pledge_header_svg, 180, 29)],
        "PledgeBrushing": [
            registry.register_svg_text("pledge_brush_idle", promise_card_svg("Promise 1", "I promise to brush my teeth twice a day.", False, p1_icon), 68, 68),
            registry.register_svg_text("pledge_brush_done", promise_card_svg("Promise 1", "I promise to brush my teeth twice a day.", True, p1_icon), 68, 68),
        ],
        "PledgeHandwashing": [
            registry.register_svg_text("pledge_wash_idle", promise_card_svg("Promise 2", "I promise to wash my hands with soap before eating.", False, p2_icon), 68, 68),
            registry.register_svg_text("pledge_wash_done", promise_card_svg("Promise 2", "I promise to wash my hands with soap before eating.", True, p2_icon), 68, 68),
        ],
        "PledgeFoodSafety": [
            registry.register_svg_text("pledge_food_idle", promise_card_svg("Promise 3", "I promise to follow safe food habits and keep my surroundings clean.", False, p3_icon), 68, 68),
            registry.register_svg_text("pledge_food_done", promise_card_svg("Promise 3", "I promise to follow safe food habits and keep my surroundings clean.", True, p3_icon), 68, 68),
        ],
        "PledgeProgressDisplay": [
            registry.register_svg_text(f"pprog_{i}", q_badge_svg(f"Promises: {i}/3", "#0f766e", "#115e59"), 68, 15)
            for i in range(4)
        ],
        "IPromiseButton": [
            registry.register_svg_text("ipromise_normal", btn_svg(180, 44, "I PROMISE!", "#ea580c", "#7c2d12", 16), 90, 22),
            registry.register_svg_text("ipromise_hover", btn_svg(180, 44, "I PROMISE!", "#f97316", "#7c2d12", 16), 90, 22),
        ],
        "PledgeEmblem": [
            registry.register_svg_text(f"emblem_{i}", emblem_svg(i), 48, 48)
            for i in range(4)
        ],
        "CelebrationConfetti": [
            registry.register_svg_text("confetti_1", confetti_svg(0), 220, 120),
            registry.register_svg_text("confetti_2", confetti_svg(8), 220, 120),
        ],
        "ClosingMessageCard": [
            registry.register_svg_text("closing_healthy_india", closing_1, 190, 65),
            registry.register_svg_text("closing_final", closing_2, 190, 71),
        ],
    }
