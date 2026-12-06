"""High-quality 2D storybook vector SVG backdrops for BG_ReturnHome and BG_HomeEvening."""

from __future__ import annotations

from src.assets.registry import AssetRegistry, RegisteredAsset


def register_home_svg_backdrops(registry: AssetRegistry) -> dict[str, RegisteredAsset]:
    """Register rich 480x360 storybook vector backdrops for BG_ReturnHome and BG_HomeEvening."""
    return_home_svg = '''<svg xmlns="http://www.w3.org/2000/svg" width="480" height="360" viewBox="0 0 480 360">
  <defs>
    <linearGradient id="sunsetSky" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#c2410c"/>
      <stop offset="32%" stop-color="#f97316"/>
      <stop offset="68%" stop-color="#fdba74"/>
      <stop offset="100%" stop-color="#fef3c7"/>
    </linearGradient>
    <radialGradient id="sunGlow" cx="0.2" cy="0.3" r="0.38">
      <stop offset="0%" stop-color="#fffbeb" stop-opacity="0.98"/>
      <stop offset="42%" stop-color="#fde047" stop-opacity="0.55"/>
      <stop offset="100%" stop-color="#fb923c" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="pathGrad" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#e2e8f0"/>
      <stop offset="100%" stop-color="#cbd5e1"/>
    </linearGradient>
  </defs>
  <rect width="480" height="360" fill="url(#sunsetSky)"/>
  <circle cx="96" cy="102" r="105" fill="url(#sunGlow)"/>
  <circle cx="96" cy="102" r="27" fill="#fef9c3"/>
  <!-- Soft layered sunset clouds -->
  <ellipse cx="210" cy="58" rx="52" ry="13" fill="#ffedd5" fill-opacity="0.72"/>
  <ellipse cx="238" cy="64" rx="34" ry="10" fill="#fed7aa" fill-opacity="0.65"/>
  <ellipse cx="378" cy="48" rx="58" ry="14" fill="#ffedd5" fill-opacity="0.68"/>
  <!-- Distant hills and atmospheric foliage -->
  <path d="M 0 212 Q 95 178 190 206 Q 285 172 375 202 Q 435 184 480 204 L 480 264 L 0 264 Z" fill="#166534"/>
  <path d="M 0 226 Q 75 204 155 222 Q 250 198 340 220 Q 415 204 480 220 L 480 264 L 0 264 Z" fill="#15803d"/>
  <!-- Left neighbourhood house with compound wall and balcony -->
  <rect x="18" y="152" width="114" height="98" rx="4" fill="#fed7aa" stroke="#9a3412" stroke-width="2"/>
  <polygon points="10,154 75,110 140,154" fill="#b91c1c" stroke="#7f1d1d" stroke-width="2"/>
  <rect x="38" y="172" width="26" height="28" rx="3" fill="#fef08a" stroke="#9a3412" stroke-width="1.8"/>
  <line x1="51" y1="172" x2="51" y2="200" stroke="#9a3412" stroke-width="1.4"/>
  <rect x="88" y="172" width="26" height="28" rx="3" fill="#fef08a" stroke="#9a3412" stroke-width="1.8"/>
  <line x1="101" y1="172" x2="101" y2="200" stroke="#9a3412" stroke-width="1.4"/>
  <rect x="18" y="232" width="114" height="18" fill="#fdba74" stroke="#9a3412" stroke-width="1.6"/>
  <!-- Middle house -->
  <rect x="164" y="162" width="98" height="88" rx="4" fill="#fef3c7" stroke="#92400e" stroke-width="2"/>
  <polygon points="154,164 213,124 272,164" fill="#0f766e" stroke="#115e59" stroke-width="2"/>
  <rect x="180" y="182" width="24" height="26" rx="3" fill="#fef08a" stroke="#92400e" stroke-width="1.8"/>
  <rect x="220" y="182" width="24" height="26" rx="3" fill="#fef08a" stroke="#92400e" stroke-width="1.8"/>
  <rect x="202" y="218" width="22" height="32" rx="3" fill="#78350f"/>
  <!-- Organic multi-layered trees -->
  <path d="M 146 250 L 146 196 M 146 214 L 136 202 M 146 210 L 156 198" stroke="#78350f" stroke-width="6" stroke-linecap="round"/>
  <path d="M 122 192 Q 124 166 146 164 Q 168 166 172 192 Q 158 206 146 202 Q 132 206 122 192 Z" fill="#15803d" stroke="#14532d" stroke-width="1.6"/>
  <path d="M 128 184 Q 134 168 148 168 Q 160 172 162 186 Z" fill="#22c55e"/>
  <path d="M 288 250 L 288 188 M 288 208 L 276 194 M 288 204 L 300 192" stroke="#78350f" stroke-width="7" stroke-linecap="round"/>
  <path d="M 260 184 Q 264 154 288 152 Q 312 154 316 184 Q 302 200 288 196 Q 272 200 260 184 Z" fill="#15803d" stroke="#14532d" stroke-width="1.6"/>
  <path d="M 268 176 Q 276 158 290 158 Q 304 162 306 178 Z" fill="#22c55e"/>
  <!-- Streetlamp with warm evening halo -->
  <rect x="306" y="168" width="4" height="88" fill="#334155"/>
  <circle cx="308" cy="166" r="18" fill="#fef08a" fill-opacity="0.45"/>
  <circle cx="308" cy="166" r="5" fill="#fef9c3" stroke="#b45309" stroke-width="1.4"/>
  <!-- Aarav's welcoming home entrance on the right -->
  <rect x="328" y="132" width="142" height="120" rx="5" fill="#fffbeb" stroke="#9a3412" stroke-width="2.2"/>
  <polygon points="318,134 399,86 480,134" fill="#ea580c" stroke="#7c2d12" stroke-width="2.2"/>
  <rect x="348" y="164" width="34" height="32" rx="4" fill="#fef08a" stroke="#9a3412" stroke-width="2"/>
  <line x1="365" y1="164" x2="365" y2="196" stroke="#9a3412" stroke-width="1.5"/>
  <line x1="348" y1="180" x2="382" y2="180" stroke="#9a3412" stroke-width="1.5"/>
  <rect x="400" y="172" width="40" height="80" rx="5" fill="#92400e" stroke="#451a03" stroke-width="2"/>
  <path d="M 400 172 Q 420 154 440 172 Z" fill="#fb923c" stroke="#7c2d12" stroke-width="1.8"/>
  <circle cx="432" cy="212" r="3" fill="#fde047"/>
  <!-- Front lawn, garden bushes, curb and paved footpath -->
  <rect x="0" y="250" width="480" height="22" fill="#22c55e"/>
  <ellipse cx="48" cy="256" rx="30" ry="12" fill="#15803d"/>
  <ellipse cx="322" cy="256" rx="22" ry="10" fill="#15803d"/>
  <rect x="0" y="270" width="480" height="6" fill="#94a3b8"/>
  <rect x="0" y="276" width="480" height="84" fill="url(#pathGrad)"/>
  <line x1="0" y1="316" x2="480" y2="316" stroke="#94a3b8" stroke-width="1.6" stroke-dasharray="22 14"/>
  <!-- Soft evening foreground shadows -->
  <ellipse cx="146" cy="268" rx="36" ry="5" fill="#0f172a" fill-opacity="0.14"/>
  <ellipse cx="288" cy="268" rx="40" ry="5" fill="#0f172a" fill-opacity="0.14"/>
</svg>
'''

    home_evening_svg = '''<svg xmlns="http://www.w3.org/2000/svg" width="480" height="360" viewBox="0 0 480 360">
  <defs>
    <linearGradient id="wallGrad" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#fffbeb"/>
      <stop offset="100%" stop-color="#fef3c7"/>
    </linearGradient>
    <radialGradient id="lampLight" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0%" stop-color="#fef08a" stop-opacity="0.7"/>
      <stop offset="100%" stop-color="#fef08a" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <!-- Living room walls and warm wooden floor -->
  <rect width="480" height="258" fill="url(#wallGrad)"/>
  <rect y="220" width="480" height="38" fill="#fde68a"/>
  <line x1="0" y1="220" x2="480" y2="220" stroke="#d97706" stroke-width="2"/>
  <rect y="258" width="480" height="102" fill="#d4a373"/>
  <line x1="0" y1="258" x2="480" y2="258" stroke="#92400e" stroke-width="2.5"/>
  <!-- Cozy rug -->
  <ellipse cx="240" cy="306" rx="165" ry="34" fill="#fef3c7" stroke="#f59e0b" stroke-width="2.5"/>
  <ellipse cx="240" cy="306" rx="142" ry="25" fill="#fde68a"/>
  <!-- Window with evening sunset -->
  <rect x="34" y="42" width="110" height="96" rx="6" fill="#fb923c" stroke="#78350f" stroke-width="4"/>
  <rect x="40" y="48" width="98" height="84" fill="#fdba74"/>
  <circle cx="72" cy="84" r="16" fill="#fef08a"/>
  <line x1="89" y1="44" x2="89" y2="136" stroke="#78350f" stroke-width="3"/>
  <line x1="36" y1="90" x2="142" y2="90" stroke="#78350f" stroke-width="3"/>
  <!-- Curtains -->
  <path d="M 28 38 Q 48 88 34 146 L 52 146 Q 58 88 46 38 Z" fill="#0d9488"/>
  <path d="M 150 38 Q 130 88 144 146 L 126 146 Q 120 88 132 38 Z" fill="#0d9488"/>
  <!-- Framed family wall decorations -->
  <rect x="206" y="48" width="68" height="52" rx="4" fill="#ffffff" stroke="#92400e" stroke-width="3"/>
  <rect x="213" y="55" width="54" height="38" fill="#bae6fd"/>
  <circle cx="240" cy="70" r="9" fill="#fde047"/>
  <path d="M 213 93 L 234 74 L 250 86 L 267 70 L 267 93 Z" fill="#22c55e"/>
  <rect x="292" y="56" width="46" height="38" rx="4" fill="#ffffff" stroke="#92400e" stroke-width="2.5"/>
  <circle cx="315" cy="75" r="11" fill="#fbcfe8"/>
  <!-- Warm standing lamp on right -->
  <circle cx="424" cy="110" r="65" fill="url(#lampLight)"/>
  <rect x="421" y="114" width="6" height="144" fill="#78350f"/>
  <ellipse cx="424" cy="258" rx="18" ry="5" fill="#451a03"/>
  <polygon points="402,116 446,116 436,84 412,84" fill="#fef08a" stroke="#d97706" stroke-width="2"/>
  <!-- Indoor potted plant on left -->
  <rect x="42" y="218" width="28" height="36" rx="4" fill="#b45309" stroke="#78350f" stroke-width="2"/>
  <path d="M 56 218 Q 36 184 26 172 M 56 218 Q 56 176 58 160 M 56 218 Q 76 184 86 170" stroke="#16a34a" stroke-width="5" stroke-linecap="round" fill="none"/>
  <!-- Comfortable family sofa (center) -->
  <rect x="136" y="168" width="208" height="72" rx="16" fill="#0f766e" stroke="#115e59" stroke-width="2.5"/>
  <rect x="148" y="212" width="184" height="34" rx="10" fill="#14b8a6" stroke="#115e59" stroke-width="2"/>
  <rect x="126" y="190" width="24" height="58" rx="9" fill="#0d9488" stroke="#115e59" stroke-width="2"/>
  <rect x="330" y="190" width="24" height="58" rx="9" fill="#0d9488" stroke="#115e59" stroke-width="2"/>
  <!-- Soft sofa cushions -->
  <rect x="156" y="182" width="32" height="30" rx="7" fill="#fb923c" stroke="#c2410c" stroke-width="1.8"/>
  <rect x="292" y="182" width="32" height="30" rx="7" fill="#fde047" stroke="#ca8a04" stroke-width="1.8"/>
  <!-- Small wooden coffee table in front -->
  <rect x="184" y="266" width="112" height="16" rx="5" fill="#b45309" stroke="#78350f" stroke-width="2"/>
  <rect x="196" y="282" width="10" height="24" fill="#78350f"/>
  <rect x="274" y="282" width="10" height="24" fill="#78350f"/>
  <!-- Teacup & fruit bowl on coffee table -->
  <ellipse cx="240" cy="264" rx="18" ry="6" fill="#e2e8f0" stroke="#94a3b8" stroke-width="1.5"/>
  <circle cx="234" cy="259" r="5" fill="#ef4444"/>
  <circle cx="245" cy="259" r="5" fill="#22c55e"/>
</svg>
'''

    return {
        "BG_ReturnHome": registry.register_svg_text("BG_ReturnHome", return_home_svg, 240, 180),
        "BG_HomeEvening": registry.register_svg_text("BG_HomeEvening", home_evening_svg, 240, 180),
    }
