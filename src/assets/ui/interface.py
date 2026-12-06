"""Polished 2D educational game UI SVG assets for HEALTHLAB."""

from __future__ import annotations

from src.assets.registry import AssetRegistry, RegisteredAsset


def _button_svg(
    label: str,
    width: int,
    height: int,
    grad_top: str,
    grad_bot: str,
    border: str,
    icon_svg: str,
    hover: bool = False,
) -> str:
    shine_opacity = "0.35" if hover else "0.22"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">
  <defs>
    <linearGradient id="btnG" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{grad_top}"/>
      <stop offset="100%" stop-color="{grad_bot}"/>
    </linearGradient>
  </defs>
  <rect x="2" y="5" width="{width - 4}" height="{height - 7}" rx="18" fill="#0f172a" fill-opacity="0.22"/>
  <rect x="2" y="2" width="{width - 4}" height="{height - 7}" rx="18" fill="url(#btnG)" stroke="{border}" stroke-width="2.5"/>
  <rect x="8" y="5" width="{width - 16}" height="{(height - 14) // 2}" rx="11" fill="#ffffff" fill-opacity="{shine_opacity}"/>
  {icon_svg}
  <text x="{width // 2 + 8}" y="{height // 2 + 4}" text-anchor="middle" font-family="Arial, sans-serif" font-size="16" font-weight="bold" fill="#ffffff">{label}</text>
</svg>
'''


def register_ui_assets(
    registry: AssetRegistry,
    *,
    include_germ_zoom: bool = True,
    include_skip_button: bool = False,
) -> dict[str, list[RegisteredAsset]]:
    """Register all polished UI SVG costumes."""
    title_logo_svg = '''<svg xmlns="http://www.w3.org/2000/svg" width="380" height="145" viewBox="0 0 380 145">
  <defs>
    <linearGradient id="logoCard" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="0.96"/>
      <stop offset="100%" stop-color="#e0f7fa" stop-opacity="0.96"/>
    </linearGradient>
    <linearGradient id="titleGrad" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#0f766e"/>
      <stop offset="50%" stop-color="#0284c7"/>
      <stop offset="100%" stop-color="#0d9488"/>
    </linearGradient>
  </defs>
  <rect x="6" y="10" width="368" height="128" rx="26" fill="#0f172a" fill-opacity="0.16"/>
  <rect x="4" y="4" width="368" height="128" rx="26" fill="url(#logoCard)" stroke="#0f766e" stroke-width="3"/>
  <!-- Magnifying glass icon -->
  <circle cx="46" cy="46" r="16" fill="#bae6fd" stroke="#0369a1" stroke-width="3"/>
  <line x1="57" y1="57" x2="68" y2="68" stroke="#0369a1" stroke-width="4.5" stroke-linecap="round"/>
  <circle cx="42" cy="42" r="5" fill="#ffffff" fill-opacity="0.8"/>
  <!-- Title -->
  <text x="205" y="54" text-anchor="middle" font-family="Arial, sans-serif" font-size="38" font-weight="bold" fill="url(#titleGrad)">HEALTHLAB</text>
  <text x="190" y="80" text-anchor="middle" font-family="Arial, sans-serif" font-size="15" font-weight="bold" fill="#1e293b">The Invisible Germs: A Day in Aarav's Life</text>
  <rect x="85" y="94" width="210" height="24" rx="12" fill="#fef3c7" stroke="#f59e0b" stroke-width="1.5"/>
  <text x="190" y="110" text-anchor="middle" font-family="Arial, sans-serif" font-size="12" font-weight="bold" fill="#92400e">Small habits. Big protection!</text>
</svg>
'''

    germ_zoom_svg = '''<svg xmlns="http://www.w3.org/2000/svg" width="210" height="160" viewBox="0 0 210 160">
  <ellipse cx="105" cy="80" rx="96" ry="70" fill="#ffffff" fill-opacity="0.92" stroke="#0284c7" stroke-width="4"/>
  <ellipse cx="105" cy="80" rx="88" ry="62" fill="#e0f2fe" fill-opacity="0.65" stroke="#7dd3fc" stroke-width="2" stroke-dasharray="6,4"/>
  <path d="M 32 132 L 10 154" stroke="#0369a1" stroke-width="8" stroke-linecap="round"/>
</svg>
'''

    dialogue_panel_svg = '''<svg xmlns="http://www.w3.org/2000/svg" width="456" height="80" viewBox="0 0 456 80">
  <rect x="4" y="6" width="448" height="70" rx="18" fill="#0f172a" fill-opacity="0.18"/>
  <rect x="2" y="2" width="448" height="70" rx="18" fill="#fffdf7" fill-opacity="0.95" stroke="#0f766e" stroke-width="2.6"/>
  <rect x="14" y="10" width="96" height="20" rx="10" fill="#0f766e"/>
  <text x="62" y="24" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" font-weight="bold" fill="#ffffff">STORY</text>
</svg>
'''

    play_icon = '<polygon points="22,16 22,34 37,25" fill="#ffffff"/>'
    next_icon = '<polygon points="20,17 20,33 32,25" fill="#ffffff"/><rect x="33" y="17" width="3" height="16" rx="1.5" fill="#ffffff"/>'
    replay_icon = '<path d="M 27 17 A 8 8 0 1 1 20 26" fill="none" stroke="#ffffff" stroke-width="2.6" stroke-linecap="round"/><polygon points="26,13 26,21 32,17" fill="#ffffff"/>'

    mute_off_svg = '''<svg xmlns="http://www.w3.org/2000/svg" width="38" height="38" viewBox="0 0 38 38">
  <circle cx="19" cy="19" r="16" fill="#ffffff" fill-opacity="0.92" stroke="#0f766e" stroke-width="2.2"/>
  <polygon points="10,16 15,16 21,11 21,27 15,22 10,22" fill="#0f766e"/>
  <path d="M 24 14 Q 28 19 24 24" fill="none" stroke="#0f766e" stroke-width="2.2" stroke-linecap="round"/>
</svg>
'''
    mute_on_svg = '''<svg xmlns="http://www.w3.org/2000/svg" width="38" height="38" viewBox="0 0 38 38">
  <circle cx="19" cy="19" r="16" fill="#fee2e2" fill-opacity="0.94" stroke="#b91c1c" stroke-width="2.2"/>
  <polygon points="10,16 15,16 21,11 21,27 15,22 10,22" fill="#b91c1c"/>
  <line x1="24" y1="14" x2="29" y2="24" stroke="#b91c1c" stroke-width="2.4" stroke-linecap="round"/>
  <line x1="29" y1="14" x2="24" y2="24" stroke="#b91c1c" stroke-width="2.4" stroke-linecap="round"/>
</svg>
'''

    assets: dict[str, list[RegisteredAsset]] = {
        "TitleLogo": [registry.register_svg_text("title_logo", title_logo_svg, 190, 72)],
        "DialoguePanel": [registry.register_svg_text("dialogue_panel", dialogue_panel_svg, 228, 40)],
        "StartButton": [
            registry.register_svg_text(
                "start_normal",
                _button_svg("Start Adventure", 190, 52, "#14b8a6", "#0f766e", "#115e59", play_icon, False),
                95,
                26,
            ),
            registry.register_svg_text(
                "start_hover",
                _button_svg("Start Adventure", 190, 52, "#2dd4bf", "#0d9488", "#115e59", play_icon, True),
                95,
                26,
            ),
        ],
        "NextButton": [
            registry.register_svg_text(
                "next_normal",
                _button_svg("Next", 116, 46, "#38bdf8", "#0284c7", "#0369a1", next_icon, False),
                58,
                23,
            ),
            registry.register_svg_text(
                "next_hover",
                _button_svg("Next", 116, 46, "#7dd3fc", "#0ea5e9", "#0369a1", next_icon, True),
                58,
                23,
            ),
        ],
        "RestartButton": [
            registry.register_svg_text(
                "restart_normal",
                _button_svg("Play Again", 154, 48, "#fb923c", "#ea580c", "#9a3412", replay_icon, False),
                77,
                24,
            ),
            registry.register_svg_text(
                "restart_hover",
                _button_svg("Play Again", 154, 48, "#fdba74", "#f97316", "#9a3412", replay_icon, True),
                77,
                24,
            ),
        ],
        "MuteButton": [
            registry.register_svg_text("mute_off", mute_off_svg, 19, 19),
            registry.register_svg_text("mute_on", mute_on_svg, 19, 19),
        ],
    }
    if include_germ_zoom:
        assets["GermZoom"] = [registry.register_svg_text("germ_zoom", germ_zoom_svg, 105, 80)]
    if include_skip_button:
        skip_svg = (
            '<svg xmlns="http://www.w3.org/2000/svg" width="74" height="28" viewBox="0 0 74 28">'
            '<rect x="1" y="1" width="72" height="26" rx="13" fill="#0f172a" fill-opacity="0.72" stroke="#94a3b8" stroke-width="1.5"/>'
            '<text x="37" y="18" text-anchor="middle" font-family="Arial, sans-serif" font-size="11" font-weight="bold" fill="#ffffff">Skip &gt;&gt;</text>'
            '</svg>\n'
        )
        assets["SkipDialogueButton"] = [registry.register_svg_text("skip_btn", skip_svg, 37, 14)]
    return assets
