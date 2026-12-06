"""Temporary placeholder SVG backdrops and sprite costumes for Phase 5."""

from __future__ import annotations

from src.assets.registry import AssetRegistry, RegisteredAsset


def _backdrop_svg(title: str, subtitle: str, bg_color: str, floor_color: str, accent: str) -> str:
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" width="480" height="360" viewBox="0 0 480 360">\n'
        f'  <rect width="480" height="360" fill="{bg_color}"/>\n'
        f'  <rect x="0" y="255" width="480" height="105" fill="{floor_color}"/>\n'
        f'  <rect x="28" y="24" width="424" height="68" rx="12" fill="{accent}" fill-opacity="0.14"/>\n'
        f'  <text x="240" y="54" text-anchor="middle" font-family="Arial, sans-serif" '
        f'font-size="22" font-weight="bold" fill="{accent}">{title}</text>\n'
        f'  <text x="240" y="78" text-anchor="middle" font-family="Arial, sans-serif" '
        f'font-size="13" fill="#2b2d42">{subtitle}</text>\n'
        '</svg>\n'
    )


def _button_svg(label: str, fill: str, stroke: str) -> str:
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" width="140" height="48" viewBox="0 0 140 48">\n'
        f'  <rect x="2" y="2" width="136" height="44" rx="12" fill="{fill}" stroke="{stroke}" stroke-width="3"/>\n'
        f'  <text x="70" y="30" text-anchor="middle" font-family="Arial, sans-serif" '
        f'font-size="17" font-weight="bold" fill="#ffffff">{label}</text>\n'
        '</svg>\n'
    )


def register_demo_backdrops(registry: AssetRegistry) -> dict[str, RegisteredAsset]:
    """Register the three temporary demonstration SVG backdrops."""
    specs = {
        "BG_Intro": _backdrop_svg(
            "HEALTHLAB",
            "The Invisible Germs — A Day in Aarav's Life",
            "#e8f6ff",
            "#cdeac0",
            "#1b4965",
        ),
        "BG_Bedroom": _backdrop_svg(
            "BG_Bedroom",
            "Morning — Aarav Wakes Up",
            "#fff4e0",
            "#e6ccb2",
            "#9c6644",
        ),
        "BG_Bathroom": _backdrop_svg(
            "BG_Bathroom",
            "Bathroom — Germ Surprise",
            "#e0fbfc",
            "#b8e0d2",
            "#006d77",
        ),
    }
    return {
        name: registry.register_svg_text(name, svg, rotation_center_x=240, rotation_center_y=180)
        for name, svg in specs.items()
    }


def register_placeholder_costumes(registry: AssetRegistry) -> dict[str, list[RegisteredAsset]]:
    """Register temporary placeholder SVG costumes for all framework sprites."""
    aarav_idle = (
        '<svg xmlns="http://www.w3.org/2000/svg" width="100" height="120" viewBox="0 0 100 120">\n'
        '  <circle cx="50" cy="36" r="22" fill="#f4b886" stroke="#333333" stroke-width="2"/>\n'
        '  <circle cx="42" cy="32" r="3" fill="#222222"/>\n'
        '  <circle cx="58" cy="32" r="3" fill="#222222"/>\n'
        '  <path d="M 41 43 Q 50 50 59 43" fill="none" stroke="#222222" stroke-width="2.5" stroke-linecap="round"/>\n'
        '  <rect x="28" y="60" width="44" height="44" rx="10" fill="#2a9d8f" stroke="#333333" stroke-width="2"/>\n'
        '</svg>\n'
    )
    aarav_surprised = (
        '<svg xmlns="http://www.w3.org/2000/svg" width="100" height="120" viewBox="0 0 100 120">\n'
        '  <circle cx="50" cy="36" r="22" fill="#f4b886" stroke="#333333" stroke-width="2"/>\n'
        '  <circle cx="42" cy="31" r="3.5" fill="#222222"/>\n'
        '  <circle cx="58" cy="31" r="3.5" fill="#222222"/>\n'
        '  <ellipse cx="50" cy="45" rx="5" ry="6" fill="#222222"/>\n'
        '  <rect x="28" y="60" width="44" height="44" rx="10" fill="#2a9d8f" stroke="#333333" stroke-width="2"/>\n'
        '</svg>\n'
    )
    labby_svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" width="90" height="90" viewBox="0 0 90 90">\n'
        '  <rect x="18" y="20" width="54" height="50" rx="14" fill="#4cc9f0" stroke="#1d3557" stroke-width="2.5"/>\n'
        '  <circle cx="35" cy="40" r="5" fill="#ffffff"/>\n'
        '  <circle cx="55" cy="40" r="5" fill="#ffffff"/>\n'
        '  <circle cx="35" cy="40" r="2.5" fill="#1d3557"/>\n'
        '  <circle cx="55" cy="40" r="2.5" fill="#1d3557"/>\n'
        '  <path d="M 34 55 Q 45 62 56 55" fill="none" stroke="#1d3557" stroke-width="2.5" stroke-linecap="round"/>\n'
        '</svg>\n'
    )
    germ1_svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" width="70" height="70" viewBox="0 0 70 70">\n'
        '  <circle cx="35" cy="35" r="20" fill="#8ac926" stroke="#386641" stroke-width="2.5"/>\n'
        '  <circle cx="28" cy="30" r="3.5" fill="#1b4332"/>\n'
        '  <circle cx="42" cy="30" r="3.5" fill="#1b4332"/>\n'
        '  <path d="M 27 42 Q 35 47 43 42" fill="none" stroke="#1b4332" stroke-width="2" stroke-linecap="round"/>\n'
        '</svg>\n'
    )
    germ2_svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" width="70" height="70" viewBox="0 0 70 70">\n'
        '  <ellipse cx="35" cy="35" rx="22" ry="17" fill="#ff595e" stroke="#6a040f" stroke-width="2.5"/>\n'
        '  <circle cx="27" cy="31" r="3.5" fill="#370617"/>\n'
        '  <circle cx="43" cy="31" r="3.5" fill="#370617"/>\n'
        '  <path d="M 27 41 Q 35 46 43 41" fill="none" stroke="#370617" stroke-width="2" stroke-linecap="round"/>\n'
        '</svg>\n'
    )
    controller_svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" width="32" height="32" viewBox="0 0 32 32">\n'
        '  <rect x="4" y="4" width="24" height="24" rx="6" fill="#6c757d" stroke="#212529" stroke-width="2"/>\n'
        '</svg>\n'
    )

    return {
        "Aarav": [
            registry.register_svg_text("aarav_idle", aarav_idle, 50, 60),
            registry.register_svg_text("aarav_surprised", aarav_surprised, 50, 60),
        ],
        "Labby": [registry.register_svg_text("labby_idle", labby_svg, 45, 45)],
        "Germ1": [registry.register_svg_text("germ_a", germ1_svg, 35, 35)],
        "Germ2": [registry.register_svg_text("germ_b", germ2_svg, 35, 35)],
        "StartButton": [registry.register_svg_text("start_btn", _button_svg("START", "#2a9d8f", "#1b4965"), 70, 24)],
        "NextButton": [registry.register_svg_text("next_btn", _button_svg("NEXT", "#0077b6", "#03045e"), 70, 24)],
        "RestartButton": [registry.register_svg_text("restart_btn", _button_svg("RESTART", "#e76f51", "#9b2226"), 70, 24)],
        "GameController": [registry.register_svg_text("controller_icon", controller_svg, 16, 16)],
    }
