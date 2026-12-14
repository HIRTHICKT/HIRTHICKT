"""Build all 10 animated iOS 26 Liquid Glass SVGs for Hirthick T's GitHub Profile README."""

from __future__ import annotations

from pathlib import Path
from xml.sax.saxutils import escape

from glass_engine import (
    FONT_MONO,
    FONT_SANS,
    OrbSpec,
    build_shared_defs,
    render_aurora_group,
    render_hud_section_header,
    render_liquid_glass_card,
    render_shell_backdrop,
    render_tech_pill,
)
from icons import get_social_icon

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"


def _estimate_pill_width(label: str) -> float:
    """Estimate generous pill width so labels never clip across OS font metrics."""
    # 34px left icon slot + ~7.6px per char + 24px right padding/dot
    wide_chars = sum(1 for ch in label if ch in "MW@#%&+")
    narrow_chars = sum(1 for ch in label if ch in "ilIjtfr., /")
    normal_chars = len(label) - wide_chars - narrow_chars
    text_w = normal_chars * 7.6 + wide_chars * 9.4 + narrow_chars * 5.2
    return max(74.0, round(34.0 + text_w + 26.0, 1))


def _layout_pills(
    prefix: str,
    card_x: float,
    card_y: float,
    card_w: float,
    items: list[tuple[str, str]],
    base_delay: float = 0.0,
    max_per_row: int | None = None,
) -> str:
    """Wrap and align tech pills neatly inside a Bento card with generous padding."""
    pad_x = 18.0
    start_y = card_y + 52.0
    max_w = card_w - pad_x * 2
    pill_h = 33.0
    gap_x = 9.0
    gap_y = 10.0

    rows: list[list[tuple[str, str, float]]] = [[]]
    cur_w = 0.0
    for label, accent in items:
        pw = _estimate_pill_width(label)
        needed = pw if not rows[-1] else cur_w + gap_x + pw
        hit_count_cap = max_per_row is not None and len(rows[-1]) >= max_per_row
        if (needed > max_w or hit_count_cap) and rows[-1]:
            rows.append([(label, accent, pw)])
            cur_w = pw
        else:
            rows[-1].append((label, accent, pw))
            cur_w = needed

    svg_parts: list[str] = []
    idx = 0
    for r_i, row in enumerate(rows):
        py = start_y + r_i * (pill_h + gap_y)
        px = card_x + pad_x
        for label, accent, pw in row:
            svg_parts.append(
                render_tech_pill(
                    prefix=prefix,
                    x=px,
                    y=py,
                    w=pw,
                    h=pill_h,
                    label=label,
                    accent=accent,
                    delay=base_delay + idx * 0.22,
                )
            )
            px += pw + gap_x
            idx += 1
    return "\n".join(svg_parts)


def _card_header(
    x: float,
    y: float,
    w: float,
    title: str,
    count: int,
    accent: str,
    motifs: str = "",
) -> str:
    """Render card title, subtle item count pill, and optional animated vector motif."""
    safe_title = escape(title.upper())
    return f"""
    <g>
      <circle cx="{x + 22:.1f}" cy="{y + 25:.1f}" r="4.2" fill="{accent}" filter="url(#softGlowDot)">
        <animate attributeName="opacity" values="0.5;1;0.5" dur="3s" repeatCount="indefinite"/>
      </circle>
      <text x="{x + 34:.1f}" y="{y + 29:.1f}" font-family="{FONT_MONO}" font-size="11.2" font-weight="700" fill="#e2e8f0" letter-spacing="1.25">{safe_title}</text>
      <rect x="{x + w - 58:.1f}" y="{y + 15:.1f}" width="40" height="20" rx="10" fill="#ffffff" fill-opacity="0.06" stroke="{accent}" stroke-opacity="0.35" stroke-width="0.9"/>
      <text x="{x + w - 38:.1f}" y="{y + 28.5:.1f}" text-anchor="middle" font-family="{FONT_MONO}" font-size="9.8" font-weight="600" fill="{accent}">{count:02d}</text>
      <line x1="{x + 18:.1f}" y1="{y + 42:.1f}" x2="{x + w - 18:.1f}" y2="{y + 42:.1f}" stroke="#ffffff" stroke-opacity="0.08" stroke-width="0.9"/>
      {motifs}
    </g>
"""


def build_hero_cinema() -> str:
    w, h = 900, 456
    p = "hero"
    orbs = [
        OrbSpec(160, 120, 210, 150, "#06b6d4", 0.55, 55, 28, 16, 0),
        OrbSpec(520, 310, 240, 175, "#4f46e5", 0.52, -62, -32, 20, 1.5),
        OrbSpec(730, 140, 200, 155, "#a855f7", 0.48, -44, 42, 18, 0.8),
        OrbSpec(320, 390, 210, 130, "#ec4899", 0.32, 48, -24, 22, 2.2),
    ]
    stars = [
        (78, 54, 1.4, 3.8, "#67e8f9"),
        (245, 36, 1.1, 4.4, "#e2e8f0"),
        (415, 32, 1.5, 5.1, "#c084fc"),
        (604, 72, 1.2, 3.6, "#38bdf8"),
        (855, 118, 1.4, 4.8, "#f0abfc"),
        (842, 310, 1.2, 4.1, "#67e8f9"),
        (140, 422, 1.3, 5.0, "#a78bfa"),
        (590, 428, 1.1, 3.9, "#38bdf8"),
        (48, 290, 1.3, 4.5, "#f0abfc"),
        (670, 240, 1.0, 3.4, "#e0f2fe"),
    ]

    # Spatial 3D AR/VR Gyroscope on right side (center 752, 226)
    gyro = f"""
  <g transform="translate(752, 226)">
    <!-- Ambient core aura -->
    <circle cx="0" cy="0" r="88" fill="#38bdf8" fill-opacity="0.06">
      <animate attributeName="r" values="80;94;80" dur="5s" repeatCount="indefinite"/>
    </circle>
    <!-- Outer telemetry ring -->
    <circle cx="0" cy="0" r="96" fill="none" stroke="#67e8f9" stroke-opacity="0.2" stroke-width="1" stroke-dasharray="3 7">
      <animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="42s" repeatCount="indefinite"/>
    </circle>
    <!-- Tilted Orbital Plane 1 -->
    <g transform="rotate(-26)">
      <ellipse cx="0" cy="0" rx="92" ry="34" fill="none" stroke="#38bdf8" stroke-opacity="0.32" stroke-width="1.2"/>
      <ellipse cx="0" cy="0" rx="92" ry="34" fill="none" stroke="#67e8f9" stroke-width="2" stroke-dasharray="48 280" stroke-linecap="round">
        <animate attributeName="stroke-dashoffset" from="0" to="-328" dur="5.2s" repeatCount="indefinite"/>
      </ellipse>
    </g>
    <!-- Tilted Orbital Plane 2 -->
    <g transform="rotate(34)">
      <ellipse cx="0" cy="0" rx="88" ry="32" fill="none" stroke="#a855f7" stroke-opacity="0.34" stroke-width="1.2"/>
      <ellipse cx="0" cy="0" rx="88" ry="32" fill="none" stroke="#f0abfc" stroke-width="2" stroke-dasharray="42 272" stroke-linecap="round">
        <animate attributeName="stroke-dashoffset" from="0" to="314" dur="6.4s" repeatCount="indefinite"/>
      </ellipse>
    </g>
    <!-- Vertical spatial meridian -->
    <g transform="rotate(86)">
      <ellipse cx="0" cy="0" rx="74" ry="26" fill="none" stroke="#e2e8f0" stroke-opacity="0.16" stroke-width="1"/>
    </g>
    <!-- Floating Liquid Glass Core Orb -->
    <circle cx="0" cy="0" r="30" fill="#0f172a" fill-opacity="0.72" stroke="url(#{p}_fresnelRim)" stroke-width="1.4"/>
    <circle cx="0" cy="0" r="24" fill="url(#{p}_glassFill)"/>
    <ellipse cx="-7" cy="-9" rx="11" ry="6" fill="#ffffff" fill-opacity="0.24" transform="rotate(-28)"/>
    <!-- Core AR reticle diamond -->
    <polygon points="0,-13 13,0 0,13 -13,0" fill="none" stroke="#67e8f9" stroke-width="1.3">
      <animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="14s" repeatCount="indefinite"/>
    </polygon>
    <circle cx="0" cy="0" r="3.8" fill="#67e8f9">
      <animate attributeName="r" values="3.2;5.2;3.2" dur="2.6s" repeatCount="indefinite"/>
    </circle>
  </g>
"""

    # Animated Role Carousel inside hero card
    roles = [
        ("UI / UX DESIGNER", "Crafting tactile iOS liquid glass &amp; spatial interfaces", "#38bdf8"),
        ("AI / ML ENTHUSIAST", "Building neural intelligence, vision &amp; deep pipelines", "#a78bfa"),
        ("FULL-STACK DEVELOPER", "Architecting resilient Web2 &amp; Web3 applications", "#34d399"),
        ("UNITY &amp; AR / VR", "Engineering immersive 3D worlds &amp; spatial XR", "#f472b6"),
    ]
    role_slides = []
    for idx, (r_title, r_sub, r_col) in enumerate(roles):
        # 16s total cycle, each slot 4s
        role_slides.append(
            f"""
      <g class="role-slide role-{idx}">
        <circle cx="72" cy="240" r="4" fill="{r_col}"/>
        <text x="86" y="236" font-family="{FONT_SANS}" font-size="14.5" font-weight="700" fill="#f8fafc" letter-spacing="1.2">{r_title}</text>
        <text x="86" y="254" font-family="{FONT_SANS}" font-size="11.5" fill="#cbd5e1" letter-spacing="0.2">{r_sub}</text>
      </g>"""
        )

    # 7-bar animated cinema telemetry equalizer
    eq_bars = []
    for bi in range(7):
        bx = 516 + bi * 7
        bdur = 1.1 + (bi % 4) * 0.25
        bdel = bi * 0.14
        eq_bars.append(
            f'<rect x="{bx}" y="70" width="3.5" height="12" rx="1.75" fill="#67e8f9" opacity="0.85">'
            f'<animate attributeName="height" values="4;14;6;12;4" dur="{bdur:.2f}s" begin="{bdel:.2f}s" repeatCount="indefinite"/>'
            f'<animate attributeName="y" values="76;66;74;68;76" dur="{bdur:.2f}s" begin="{bdel:.2f}s" repeatCount="indefinite"/>'
            f"</rect>"
        )

    # Persistent domain pills inside hero card
    domain_chips = [
        (56, 286, 122, "UI/UX Design", "#38bdf8", 0.0),
        (186, 286, 118, "AI / ML / DL", "#a78bfa", 0.4),
        (312, 286, 126, "Full-Stack", "#34d399", 0.8),
        (446, 286, 134, "Unity &amp; AR/VR", "#f472b6", 1.2),
    ]
    chips_svg = []
    for cx, cy, cw, clabel, ccol, cdel in domain_chips:
        chips_svg.append(
            f'<rect x="{cx}" y="{cy}" width="{cw}" height="32" rx="16" fill="#ffffff" fill-opacity="0.065" stroke="{ccol}" stroke-opacity="0.42" stroke-width="0.95"/>'
            f'<circle cx="{cx + 15}" cy="{cy + 16}" r="3.2" fill="{ccol}">'
            f'<animate attributeName="opacity" values="0.45;1;0.45" dur="2.8s" begin="{cdel:.1f}s" repeatCount="indefinite"/>'
            f"</circle>"
            f'<text x="{cx + 25}" y="{cy + 20.2}" font-family="{FONT_SANS}" font-size="11.5" font-weight="600" fill="#f1f5f9">{clabel}</text>'
        )

    hero_inner = f"""
      <!-- Top cinema telemetry HUD -->
      <rect x="56" y="64" width="194" height="24" rx="12" fill="#0f172a" fill-opacity="0.6" stroke="#38bdf8" stroke-opacity="0.38" stroke-width="0.9"/>
      <circle cx="71" cy="76" r="3.2" fill="#34d399">
        <animate attributeName="opacity" values="0.3;1;0.3" dur="1.8s" repeatCount="indefinite"/>
      </circle>
      <text x="82" y="79.5" font-family="{FONT_MONO}" font-size="10" font-weight="700" fill="#bae6fd" letter-spacing="0.9">SPATIAL PROFILE // LIVE</text>
      {"".join(eq_bars)}

      <!-- Eyebrow + Monumental Name -->
      <text x="58" y="122" font-family="{FONT_MONO}" font-size="11.5" font-weight="600" fill="#67e8f9" letter-spacing="2.4">HI, I&apos;M</text>
      <text x="56" y="176" font-family="{FONT_SANS}" font-size="54" font-weight="800" fill="url(#{p}_titleGrad)" letter-spacing="-0.8">Hirthick T</text>

      <!-- Subtle optical flare underline beneath name -->
      <rect x="56" y="191" width="248" height="2" rx="1" fill="url(#{p}_flareCyan)">
        <animate attributeName="width" values="180;280;180" dur="6s" repeatCount="indefinite"/>
      </rect>

      <!-- Frosted Inner Role Sequencer Pill -->
      <rect x="56" y="212" width="524" height="56" rx="16" fill="#050916" fill-opacity="0.58" stroke="url(#{p}_pillRim)" stroke-width="1"/>
      {"".join(role_slides)}

      <!-- Persistent 4-Pillar Chips -->
      {"".join(chips_svg)}

      <!-- Bottom Status Divider -->
      <line x1="56" y1="342" x2="580" y2="342" stroke="#ffffff" stroke-opacity="0.1" stroke-width="1"/>
      <text x="56" y="368" font-family="{FONT_MONO}" font-size="10.2" fill="#94a3b8" letter-spacing="0.9">DESIGNING EXPERIENCES  •  BUILDING INTELLIGENCE  •  SHIPPING PRODUCTS</text>
      <rect x="56" y="382" width="524" height="3" rx="1.5" fill="#ffffff" fill-opacity="0.06"/>
      <rect x="56" y="382" width="120" height="3" rx="1.5" fill="url(#{p}_flareCyan)">
        <animate attributeName="x" values="56;460;56" dur="8.5s" repeatCount="indefinite"/>
      </rect>
"""

    main_card = render_liquid_glass_card(
        card_id="mainCard",
        prefix=p,
        aurora_id=f"{p}_aurora",
        x=34,
        y=38,
        w=572,
        h=380,
        rx=28,
        sheen_dur=7.2,
        sheen_delay=0.2,
        inner_content=hero_inner,
        frost_opacity=0.88,
        accent_color="#67e8f9",
    )

    top_badge = render_liquid_glass_card(
        card_id="topMini",
        prefix=p,
        aurora_id=f"{p}_aurora",
        x=632,
        y=38,
        w=234,
        h=62,
        rx=18,
        sheen_dur=8.4,
        sheen_delay=1.6,
        float_amp=3.0,
        float_dur=6.2,
        accent_color="#c084fc",
        inner_content=f"""
          <circle cx="655" cy="69" r="5" fill="#c084fc" filter="url(#{p}_softGlow)">
            <animate attributeName="opacity" values="0.45;1;0.45" dur="2.5s" repeatCount="indefinite"/>
          </circle>
          <text x="670" y="64" font-family="{FONT_MONO}" font-size="9.5" fill="#94a3b8" letter-spacing="1.1">INTERFACE MODE</text>
          <text x="670" y="81" font-family="{FONT_SANS}" font-size="13" font-weight="700" fill="#f8fafc">iOS Liquid Glass</text>
        """,
    )

    bot_badge = render_liquid_glass_card(
        card_id="botMini",
        prefix=p,
        aurora_id=f"{p}_aurora",
        x=632,
        y=356,
        w=234,
        h=62,
        rx=18,
        sheen_dur=9.0,
        sheen_delay=3.1,
        float_amp=3.0,
        float_dur=7.0,
        accent_color="#34d399",
        inner_content=f"""
          <circle cx="655" cy="387" r="5" fill="#34d399" filter="url(#{p}_softGlow)">
            <animate attributeName="opacity" values="0.45;1;0.45" dur="2.2s" repeatCount="indefinite"/>
          </circle>
          <text x="670" y="382" font-family="{FONT_MONO}" font-size="9.5" fill="#94a3b8" letter-spacing="1.1">SYSTEM ARSENAL</text>
          <text x="670" y="399" font-family="{FONT_SANS}" font-size="13" font-weight="700" fill="#f8fafc">46+ Technologies</text>
        """,
    )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" fill="none">
  <style>
    .role-slide {{ opacity: 0; }}
    .role-0 {{ animation: roleCycle0 16s ease-in-out infinite; }}
    .role-1 {{ animation: roleCycle1 16s ease-in-out infinite; }}
    .role-2 {{ animation: roleCycle2 16s ease-in-out infinite; }}
    .role-3 {{ animation: roleCycle3 16s ease-in-out infinite; }}

    @keyframes roleCycle0 {{
      0%, 21% {{ opacity: 1; transform: translateY(0px); }}
      25%, 95% {{ opacity: 0; transform: translateY(-7px); }}
      98%, 100% {{ opacity: 1; transform: translateY(0px); }}
    }}
    @keyframes roleCycle1 {{
      0%, 22% {{ opacity: 0; transform: translateY(8px); }}
      26%, 46% {{ opacity: 1; transform: translateY(0px); }}
      50%, 100% {{ opacity: 0; transform: translateY(-7px); }}
    }}
    @keyframes roleCycle2 {{
      0%, 47% {{ opacity: 0; transform: translateY(8px); }}
      51%, 71% {{ opacity: 1; transform: translateY(0px); }}
      75%, 100% {{ opacity: 0; transform: translateY(-7px); }}
    }}
    @keyframes roleCycle3 {{
      0%, 72% {{ opacity: 0; transform: translateY(8px); }}
      76%, 96% {{ opacity: 1; transform: translateY(0px); }}
      100% {{ opacity: 0; transform: translateY(-7px); }}
    }}
  </style>
  {build_shared_defs(w, h, p)}
  <defs>
    {render_aurora_group(f"{p}_aurora", orbs)}
  </defs>
  {render_shell_backdrop(w, h, p, f"{p}_aurora", stars)}
  <!-- Top & bottom anamorphic lens flare rails -->
  <rect x="90" y="14" width="720" height="1.5" rx="0.75" fill="url(#{p}_flareCyan)" opacity="0.65">
    <animate attributeName="opacity" values="0.35;0.85;0.35" dur="5s" repeatCount="indefinite"/>
  </rect>
  <rect x="130" y="{h - 15}" width="640" height="1.5" rx="0.75" fill="url(#{p}_flareCyan)" opacity="0.5">
    <animate attributeName="opacity" values="0.25;0.75;0.25" dur="6.2s" repeatCount="indefinite"/>
  </rect>
  {gyro}
  {main_card}
  {top_badge}
  {bot_badge}
</svg>
"""


def build_social_pill(kind: str, label: str, sub: str, orb_color: str, accent: str, delay: float) -> str:
    w, h = 280, 74
    p = f"soc_{kind}"
    orbs = [
        OrbSpec(55, 37, 88, 42, orb_color, 0.72, 28, 10, 8.5, delay),
        OrbSpec(225, 42, 82, 40, accent, 0.48, -24, -10, 10.2, delay + 1.0),
    ]
    icon_svg = get_social_icon(kind)
    inner = f"""
      <!-- Icon Frosted Well -->
      <rect x="16" y="15" width="44" height="44" rx="14" fill="#ffffff" fill-opacity="0.08" stroke="{accent}" stroke-opacity="0.45" stroke-width="1"/>
      <g transform="translate(27, 26)">{icon_svg}</g>

      <text x="74" y="34" font-family="{FONT_SANS}" font-size="14.5" font-weight="700" fill="#f8fafc" letter-spacing="0.2">{escape(label)}</text>
      <text x="74" y="51" font-family="{FONT_MONO}" font-size="10.2" fill="#94a3b8" letter-spacing="0.3">{escape(sub)}</text>

      <!-- Animated optical arrow indicator -->
      <g transform="translate(248, 37)">
        <path d="M-4,-5 L2,0 L-4,5" fill="none" stroke="{accent}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
          <animateTransform attributeName="transform" type="translate" values="0,0;4,0;0,0" dur="2.2s" begin="{delay:.1f}s" repeatCount="indefinite"/>
        </path>
      </g>
    """
    card = render_liquid_glass_card(
        card_id="pill",
        prefix=p,
        aurora_id=f"{p}_aurora",
        x=2,
        y=2,
        w=w - 4,
        h=h - 4,
        rx=22,
        sheen_dur=6.0,
        sheen_delay=delay,
        inner_content=inner,
        frost_opacity=0.9,
        accent_color=accent,
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" fill="none">
  {build_shared_defs(w, h, p)}
  <defs>
    {render_aurora_group(f"{p}_aurora", orbs)}
  </defs>
  <rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="22" fill="#040711"/>
  {card}
</svg>
"""


def build_cinema_reel_core() -> str:
    w, h = 900, 218
    p = "core"
    orbs = [
        OrbSpec(140, 110, 170, 95, "#06b6d4", 0.5, 45, 20, 15, 0),
        OrbSpec(450, 100, 210, 110, "#6366f1", 0.52, -55, 22, 18, 1.2),
        OrbSpec(760, 115, 170, 95, "#e879f9", 0.48, -42, -20, 17, 2.0),
    ]

    pillars = [
        (
            "UI / UX",
            "Liquid Glass &amp; Systems",
            "#38bdf8",
            # Animated bezier pen-curve motif
            '<path d="M18 32 Q42 8 66 28" fill="none" stroke="#38bdf8" stroke-width="1.5" stroke-dasharray="60" stroke-dashoffset="0">'
            '<animate attributeName="stroke-dashoffset" values="60;0;60" dur="5s" repeatCount="indefinite"/></path>'
            '<circle cx="18" cy="32" r="2.8" fill="#e0f2fe"/><circle cx="66" cy="28" r="2.8" fill="#38bdf8"/>',
        ),
        (
            "AI / ML",
            "Neural Vision &amp; Models",
            "#a78bfa",
            # Pulsing neural nodes
            '<line x1="16" y1="20" x2="40" y2="14" stroke="#a78bfa" stroke-opacity="0.6" stroke-width="1.1"/>'
            '<line x1="16" y1="20" x2="40" y2="28" stroke="#a78bfa" stroke-opacity="0.6" stroke-width="1.1"/>'
            '<line x1="40" y1="14" x2="64" y2="21" stroke="#c084fc" stroke-opacity="0.8" stroke-width="1.1"/>'
            '<line x1="40" y1="28" x2="64" y2="21" stroke="#c084fc" stroke-opacity="0.8" stroke-width="1.1"/>'
            '<circle cx="16" cy="20" r="3" fill="#67e8f9"/>'
            '<circle cx="40" cy="14" r="3" fill="#a78bfa"/>'
            '<circle cx="40" cy="28" r="3" fill="#a78bfa"/>'
            '<circle cx="64" cy="21" r="3.4" fill="#f0abfc"><animate attributeName="r" values="2.8;4.5;2.8" dur="2.4s" repeatCount="indefinite"/></circle>',
        ),
        (
            "FULL-STACK",
            "Web2 APIs &amp; Web3",
            "#34d399",
            # Animated terminal brackets & chain pulse
            '<path d="M22 14 L13 22 L22 30 M58 14 L67 22 L58 30 M44 12 L36 32" fill="none" stroke="#34d399" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">'
            '<animate attributeName="opacity" values="0.5;1;0.5" dur="3.2s" repeatCount="indefinite"/></path>',
        ),
        (
            "UNITY &amp; XR",
            "3D Worlds &amp; AR / VR",
            "#f472b6",
            # Rotating isometric diamond wireframe
            '<g transform="translate(42, 22)">'
            '<polygon points="0,-11 11,0 0,11 -11,0" fill="none" stroke="#f472b6" stroke-width="1.4">'
            '<animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="12s" repeatCount="indefinite"/></polygon>'
            '<circle cx="0" cy="0" r="2.8" fill="#67e8f9"/></g>',
        ),
    ]

    cards_svg = []
    # 4 cards: w=198, gap=20 -> 4*198 + 3*20 = 852, x starts at 24
    for i, (title, desc, col, motif) in enumerate(pillars):
        cx = 24 + i * 218
        inner = f"""
          <text x="{cx + 18}" y="68" font-family="{FONT_MONO}" font-size="10" font-weight="700" fill="{col}" letter-spacing="1.2">0{i + 1} // PILLAR</text>
          <text x="{cx + 18}" y="94" font-family="{FONT_SANS}" font-size="17" font-weight="800" fill="#f8fafc">{title}</text>
          <text x="{cx + 18}" y="114" font-family="{FONT_SANS}" font-size="11.2" fill="#cbd5e1">{desc}</text>
          <g transform="translate({cx + 10}, 126)">{motif}</g>
        """
        cards_svg.append(
            render_liquid_glass_card(
                card_id=f"pillar_{i}",
                prefix=p,
                aurora_id=f"{p}_aurora",
                x=cx,
                y=38,
                w=198,
                h=142,
                rx=20,
                sheen_dur=7.6,
                sheen_delay=i * 1.1,
                float_amp=3.2,
                float_dur=5.4 + i * 0.4,
                accent_color=col,
                inner_content=inner,
            )
        )

    # Flowing optical fiber connector line passing horizontally behind cards
    conduit = f"""
      <path d="M 10 109 C 220 74, 380 144, 560 104 C 700 74, 810 128, 890 106" fill="none" stroke="#ffffff" stroke-opacity="0.08" stroke-width="1.5"/>
      <path d="M 10 109 C 220 74, 380 144, 560 104 C 700 74, 810 128, 890 106" fill="none" stroke="url(#{p}_flareCyan)" stroke-width="2.4" stroke-dasharray="110 820" stroke-linecap="round">
        <animate attributeName="stroke-dashoffset" from="930" to="-930" dur="5.5s" repeatCount="indefinite"/>
      </path>
    """

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" fill="none">
  {build_shared_defs(w, h, p)}
  <defs>
    {render_aurora_group(f"{p}_aurora", orbs)}
  </defs>
  {render_shell_backdrop(w, h, p, f"{p}_aurora")}
  {conduit}
  {"".join(cards_svg)}
</svg>
"""


def build_tech_stack_top() -> str:
    w, h = 900, 474
    p = "top"
    orbs = [
        OrbSpec(180, 150, 210, 145, "#06b6d4", 0.5, 58, 28, 17, 0),
        OrbSpec(650, 160, 220, 155, "#6366f1", 0.5, -52, 24, 20, 1.3),
        OrbSpec(420, 360, 230, 140, "#a855f7", 0.44, 48, -26, 19, 0.7),
    ]
    stars = [
        (80, 74, 1.2, 4.0, "#67e8f9"),
        (840, 92, 1.3, 4.5, "#c084fc"),
        (450, 262, 1.1, 3.8, "#38bdf8"),
        (46, 444, 1.2, 4.3, "#f0abfc"),
        (860, 446, 1.3, 4.8, "#67e8f9"),
    ]

    lang_items = [
        ("C", "#38bdf8"),
        ("C++", "#60a5fa"),
        ("Python", "#facc15"),
        ("Java", "#fb923c"),
        ("JavaScript", "#fde047"),
    ]
    fe_items = [
        ("HTML5", "#fb923c"),
        ("CSS3", "#38bdf8"),
        ("Bootstrap", "#a855f7"),
        ("TailwindCSS", "#22d3ee"),
        ("jQuery", "#60a5fa"),
        ("React", "#67e8f9"),
        ("MUI", "#38bdf8"),
        ("Next.js", "#f8fafc"),
    ]
    be_items = [
        ("Node.js", "#4ade80"),
        ("Express.js", "#cbd5e1"),
        ("JWT", "#f472b6"),
        ("NPM", "#f87171"),
    ]
    db_items = [
        ("MongoDB", "#4ade80"),
        ("MySQL", "#38bdf8"),
        ("SQLite", "#60a5fa"),
        ("Firebase", "#fbbf24"),
    ]

    # Row 1: x=24 w=322 | x=362 w=514 (322 + 16 + 514 = 852) -> both pack in 2 symmetrical rows!
    c1 = render_liquid_glass_card(
        card_id="langs",
        prefix=p,
        aurora_id=f"{p}_aurora",
        x=24,
        y=82,
        w=322,
        h=174,
        rx=22,
        sheen_dur=7.4,
        sheen_delay=0.2,
        accent_color="#38bdf8",
        inner_content=(
            _card_header(24, 82, 322, "Programming Languages", len(lang_items), "#38bdf8")
            + _layout_pills(p, 24, 82, 322, lang_items, 0.0)
        ),
    )

    c2 = render_liquid_glass_card(
        card_id="frontend",
        prefix=p,
        aurora_id=f"{p}_aurora",
        x=362,
        y=82,
        w=514,
        h=174,
        rx=22,
        sheen_dur=8.0,
        sheen_delay=1.4,
        accent_color="#22d3ee",
        inner_content=(
            _card_header(362, 82, 514, "Front-End Architecture", len(fe_items), "#22d3ee")
            + _layout_pills(p, 362, 82, 514, fe_items, 0.5)
        ),
    )

    # Row 2: x=24 w=418 | x=458 w=418 -> balanced 2x2 pills + live optical micro-telemetry
    be_motif = f"""
      <g transform="translate(298, 326)">
        <rect x="0" y="0" width="126" height="76" rx="14" fill="#ffffff" fill-opacity="0.035" stroke="#4ade80" stroke-opacity="0.24" stroke-width="0.9"/>
        <circle cx="16" cy="22" r="3" fill="#4ade80"><animate attributeName="opacity" values="0.35;1;0.35" dur="2.2s" repeatCount="indefinite"/></circle>
        <text x="26" y="25" font-family="{FONT_MONO}" font-size="9.2" fill="#bbf7d0" letter-spacing="0.6">REST / AUTH</text>
        <path d="M14 50 L36 50 L48 40 L62 58 L76 48 L110 48" fill="none" stroke="#4ade80" stroke-opacity="0.7" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="140" stroke-dashoffset="0">
          <animate attributeName="stroke-dashoffset" values="140;0;140" dur="4.6s" repeatCount="indefinite"/>
        </path>
      </g>
    """
    c3 = render_liquid_glass_card(
        card_id="backend",
        prefix=p,
        aurora_id=f"{p}_aurora",
        x=24,
        y=274,
        w=418,
        h=174,
        rx=22,
        sheen_dur=7.8,
        sheen_delay=2.4,
        accent_color="#4ade80",
        inner_content=(
            _card_header(24, 274, 418, "Back-End &amp; APIs", len(be_items), "#4ade80", be_motif)
            + _layout_pills(p, 24, 274, 418, be_items, 1.0, max_per_row=2)
        ),
    )

    db_motif = f"""
      <g transform="translate(724, 326)">
        <rect x="0" y="0" width="134" height="76" rx="14" fill="#ffffff" fill-opacity="0.035" stroke="#fbbf24" stroke-opacity="0.24" stroke-width="0.9"/>
        <circle cx="16" cy="22" r="3" fill="#fbbf24"><animate attributeName="opacity" values="0.35;1;0.35" dur="2.6s" repeatCount="indefinite"/></circle>
        <text x="26" y="25" font-family="{FONT_MONO}" font-size="9.2" fill="#fde68a" letter-spacing="0.6">SQL / NOSQL</text>
        <rect x="16" y="42" width="102" height="4" rx="2" fill="#fbbf24" fill-opacity="0.18"/>
        <rect x="16" y="42" width="38" height="4" rx="2" fill="#fbbf24" fill-opacity="0.85">
          <animate attributeName="x" values="16;80;16" dur="4.2s" repeatCount="indefinite"/>
        </rect>
        <rect x="16" y="54" width="102" height="4" rx="2" fill="#38bdf8" fill-opacity="0.16"/>
        <rect x="80" y="54" width="38" height="4" rx="2" fill="#38bdf8" fill-opacity="0.8">
          <animate attributeName="x" values="80;16;80" dur="4.2s" repeatCount="indefinite"/>
        </rect>
      </g>
    """
    c4 = render_liquid_glass_card(
        card_id="databases",
        prefix=p,
        aurora_id=f"{p}_aurora",
        x=458,
        y=274,
        w=418,
        h=174,
        rx=22,
        sheen_dur=8.4,
        sheen_delay=3.2,
        accent_color="#fbbf24",
        inner_content=(
            _card_header(458, 274, 418, "Databases", len(db_items), "#fbbf24", db_motif)
            + _layout_pills(p, 458, 274, 418, db_items, 1.5, max_per_row=2)
        ),
    )

    header = render_hud_section_header(
        prefix=p,
        y=26,
        index_tag="01",
        title="TECH MATRIX  ·  CORE &amp; FULL-STACK",
        subtitle="LANGUAGES  /  WEB  /  DATABASES",
        width=w,
    )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" fill="none">
  {build_shared_defs(w, h, p)}
  <defs>
    <filter id="softGlowDot" x="-80%" y="-80%" width="260%" height="260%">
      <feGaussianBlur stdDeviation="2.4" result="b"/>
      <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    {render_aurora_group(f"{p}_aurora", orbs)}
  </defs>
  {render_shell_backdrop(w, h, p, f"{p}_aurora", stars)}
  {header}
  {c1}
  {c2}
  {c3}
  {c4}
</svg>
"""


def build_tech_stack_bottom() -> str:
    w, h = 900, 672
    p = "bot"
    orbs = [
        OrbSpec(200, 160, 220, 150, "#8b5cf6", 0.52, 54, 24, 18, 0.3),
        OrbSpec(700, 220, 200, 160, "#ec4899", 0.44, -48, 32, 20, 1.4),
        OrbSpec(240, 520, 220, 150, "#06b6d4", 0.48, 52, -26, 17, 0.9),
        OrbSpec(690, 530, 210, 140, "#4f46e5", 0.5, -45, -22, 21, 2.0),
    ]
    stars = [
        (60, 120, 1.2, 4.1, "#c084fc"),
        (850, 150, 1.3, 4.7, "#f0abfc"),
        (450, 270, 1.1, 3.6, "#67e8f9"),
        (74, 456, 1.2, 4.4, "#38bdf8"),
        (846, 628, 1.3, 5.0, "#a78bfa"),
    ]

    ai_items = [
        ("NumPy", "#38bdf8"),
        ("Pandas", "#c084fc"),
        ("Matplotlib", "#fb923c"),
        ("Scikit-Learn", "#fbbf24"),
        ("TensorFlow", "#f97316"),
        ("OpenCV", "#4ade80"),
    ]
    web3_items = [
        ("Ethereum", "#a78bfa"),
        ("Solidity", "#cbd5e1"),
        ("Web3.js", "#fb923c"),
    ]
    game_items = [
        ("Unity", "#f8fafc"),
        ("AR / VR", "#e879f9"),
    ]
    design_items = [
        ("Adobe XD", "#f472b6"),
        ("Photoshop", "#38bdf8"),
        ("Figma", "#4ade80"),
    ]
    vcs_items = [
        ("Git", "#fb923c"),
        ("GitHub", "#f8fafc"),
    ]
    ide_items = [
        ("VS Code", "#38bdf8"),
        ("Android Studio", "#4ade80"),
        ("Antigravity", "#f0abfc"),
        ("Jupyter", "#fb923c"),
    ]
    cloud_items = [
        ("Vercel", "#f8fafc"),
        ("Netlify", "#2dd4bf"),
        ("Render", "#4ade80"),
        ("Firebase", "#fbbf24"),
        ("Heroku", "#c084fc"),
    ]

    # Row 1: y=82, h=174 | AI (514) + Web3 (322)
    c5 = render_liquid_glass_card(
        card_id="aiml",
        prefix=p,
        aurora_id=f"{p}_aurora",
        x=24,
        y=82,
        w=514,
        h=174,
        rx=22,
        sheen_dur=7.5,
        sheen_delay=0.2,
        accent_color="#a78bfa",
        inner_content=(
            _card_header(24, 82, 514, "AI / ML / DL", len(ai_items), "#a78bfa")
            + _layout_pills(p, 24, 82, 514, ai_items, 0.0)
        ),
    )

    c6 = render_liquid_glass_card(
        card_id="web3",
        prefix=p,
        aurora_id=f"{p}_aurora",
        x=554,
        y=82,
        w=322,
        h=174,
        rx=22,
        sheen_dur=8.2,
        sheen_delay=1.2,
        accent_color="#c084fc",
        inner_content=(
            _card_header(554, 82, 322, "Web3 / Blockchain", len(web3_items), "#c084fc")
            + _layout_pills(p, 554, 82, 322, web3_items, 0.5)
        ),
    )

    # Row 2: y=274, h=174 | Game (250) + Design (322) + VCS (248) -> 250+16+322+16+248 = 852
    xr_motif = f"""
      <g transform="translate(42, 384)">
        <rect x="0" y="0" width="214" height="44" rx="12" fill="#ffffff" fill-opacity="0.035" stroke="#e879f9" stroke-opacity="0.24" stroke-width="0.9"/>
        <circle cx="22" cy="22" r="9" fill="none" stroke="#e879f9" stroke-opacity="0.6" stroke-width="1" stroke-dasharray="3 3">
          <animateTransform attributeName="transform" type="rotate" from="0 22 22" to="360 22 22" dur="10s" repeatCount="indefinite"/>
        </circle>
        <circle cx="22" cy="22" r="2.6" fill="#67e8f9"/>
        <text x="40" y="20" font-family="{FONT_MONO}" font-size="8.8" font-weight="700" fill="#f5d0fe" letter-spacing="0.8">SPATIAL 6DOF</text>
        <text x="40" y="33" font-family="{FONT_MONO}" font-size="8.4" fill="#94a3b8" letter-spacing="0.4">SHADERS &amp; XR WORLDS</text>
      </g>
    """
    c7 = render_liquid_glass_card(
        card_id="gamedev",
        prefix=p,
        aurora_id=f"{p}_aurora",
        x=24,
        y=274,
        w=250,
        h=174,
        rx=22,
        sheen_dur=7.8,
        sheen_delay=2.0,
        accent_color="#e879f9",
        inner_content=(
            _card_header(24, 274, 250, "Game / AR / VR", len(game_items), "#e879f9", xr_motif)
            + _layout_pills(p, 24, 274, 250, game_items, 0.9)
        ),
    )

    c8 = render_liquid_glass_card(
        card_id="design",
        prefix=p,
        aurora_id=f"{p}_aurora",
        x=290,
        y=274,
        w=322,
        h=174,
        rx=22,
        sheen_dur=8.5,
        sheen_delay=2.9,
        accent_color="#f472b6",
        inner_content=(
            _card_header(290, 274, 322, "UI / UX &amp; Design", len(design_items), "#f472b6")
            + _layout_pills(p, 290, 274, 322, design_items, 1.3)
        ),
    )

    vcs_motif = f"""
      <g transform="translate(646, 384)">
        <rect x="0" y="0" width="212" height="44" rx="12" fill="#ffffff" fill-opacity="0.035" stroke="#fb923c" stroke-opacity="0.24" stroke-width="0.9"/>
        <text x="14" y="17" font-family="{FONT_MONO}" font-size="8.6" font-weight="700" fill="#fed7aa" letter-spacing="0.8">MAIN // COMMIT STREAM</text>
        <line x1="16" y1="30" x2="194" y2="30" stroke="#fb923c" stroke-opacity="0.32" stroke-width="1.5"/>
        <line x1="16" y1="30" x2="194" y2="30" stroke="#fdba74" stroke-width="2" stroke-dasharray="36 160" stroke-linecap="round">
          <animate attributeName="stroke-dashoffset" from="196" to="-196" dur="4.0s" repeatCount="indefinite"/>
        </line>
        <circle cx="32" cy="30" r="3.2" fill="#fb923c"/>
        <circle cx="86" cy="30" r="3.2" fill="#38bdf8"/>
        <circle cx="140" cy="30" r="3.2" fill="#c084fc"/>
        <circle cx="186" cy="30" r="3.6" fill="#34d399"><animate attributeName="r" values="3;4.6;3" dur="2.2s" repeatCount="indefinite"/></circle>
      </g>
    """
    c9 = render_liquid_glass_card(
        card_id="vcs",
        prefix=p,
        aurora_id=f"{p}_aurora",
        x=628,
        y=274,
        w=248,
        h=174,
        rx=22,
        sheen_dur=7.2,
        sheen_delay=3.6,
        accent_color="#fb923c",
        inner_content=(
            _card_header(628, 274, 248, "Version Control", len(vcs_items), "#fb923c", vcs_motif)
            + _layout_pills(p, 628, 274, 248, vcs_items, 1.7)
        ),
    )

    # Row 3: y=466, h=178 | IDEs (418) + Hosting (418)
    ide_motif = f"""
      <g transform="translate(328, 518)">
        <rect x="0" y="0" width="96" height="76" rx="14" fill="#ffffff" fill-opacity="0.035" stroke="#38bdf8" stroke-opacity="0.24" stroke-width="0.9"/>
        <circle cx="14" cy="14" r="2.2" fill="#f43f5e" opacity="0.8"/>
        <circle cx="22" cy="14" r="2.2" fill="#fbbf24" opacity="0.8"/>
        <circle cx="30" cy="14" r="2.2" fill="#34d399" opacity="0.8"/>
        <rect x="12" y="28" width="46" height="3.5" rx="1.75" fill="#38bdf8" fill-opacity="0.55"/>
        <rect x="12" y="38" width="68" height="3.5" rx="1.75" fill="#c084fc" fill-opacity="0.48"/>
        <rect x="12" y="48" width="40" height="3.5" rx="1.75" fill="#94a3b8" fill-opacity="0.45"/>
        <rect x="56" y="48" width="8" height="10" rx="1" fill="#67e8f9">
          <animate attributeName="opacity" values="0;1;0" dur="1.4s" repeatCount="indefinite"/>
        </rect>
      </g>
    """
    c10 = render_liquid_glass_card(
        card_id="ides",
        prefix=p,
        aurora_id=f"{p}_aurora",
        x=24,
        y=466,
        w=418,
        h=178,
        rx=22,
        sheen_dur=8.1,
        sheen_delay=1.5,
        accent_color="#38bdf8",
        inner_content=(
            _card_header(24, 466, 418, "IDEs / Editors", len(ide_items), "#38bdf8", ide_motif)
            + _layout_pills(p, 24, 466, 418, ide_items, 2.0)
        ),
    )

    c11 = render_liquid_glass_card(
        card_id="cloud",
        prefix=p,
        aurora_id=f"{p}_aurora",
        x=458,
        y=466,
        w=418,
        h=178,
        rx=22,
        sheen_dur=8.8,
        sheen_delay=2.5,
        accent_color="#2dd4bf",
        inner_content=(
            _card_header(458, 466, 418, "Hosting &amp; Deployment", len(cloud_items), "#2dd4bf")
            + _layout_pills(p, 458, 466, 418, cloud_items, 2.5)
        ),
    )

    header = render_hud_section_header(
        prefix=p,
        y=26,
        index_tag="02",
        title="INTELLIGENCE, SPATIAL XR &amp; CLOUD",
        subtitle="AI / ML  •  WEB3  •  AR/VR  •  DESIGN  •  DEPLOY",
        width=w,
    )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" fill="none">
  {build_shared_defs(w, h, p)}
  <defs>
    <filter id="softGlowDot" x="-80%" y="-80%" width="260%" height="260%">
      <feGaussianBlur stdDeviation="2.4" result="b"/>
      <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    {render_aurora_group(f"{p}_aurora", orbs)}
  </defs>
  {render_shell_backdrop(w, h, p, f"{p}_aurora", stars)}
  {header}
  {c5}
  {c6}
  {c7}
  {c8}
  {c9}
  {c10}
  {c11}
</svg>
"""


def build_telemetry_header() -> str:
    w, h = 900, 108
    p = "telh"
    orbs = [
        OrbSpec(200, 54, 180, 70, "#06b6d4", 0.55, 65, 10, 14, 0),
        OrbSpec(700, 54, 180, 70, "#a855f7", 0.5, -65, -10, 16, 1.0),
    ]
    header = render_hud_section_header(
        prefix=p,
        y=22,
        index_tag="03",
        title="LIVE GITHUB TELEMETRY",
        subtitle="REALTIME METRICS  ·  @HIRTHICKT",
        width=w,
    )

    # Oscillating waveform strip below header
    wave = f"""
  <g opacity="0.72">
    <path d="M24 84 Q 90 68, 160 84 T 296 84 T 432 84 T 568 84 T 704 84 T 876 84" fill="none" stroke="#38bdf8" stroke-opacity="0.3" stroke-width="1.2">
      <animate attributeName="d" values="M24 84 Q 90 68, 160 84 T 296 84 T 432 84 T 568 84 T 704 84 T 876 84;M24 84 Q 90 98, 160 84 T 296 84 T 432 84 T 568 84 T 704 84 T 876 84;M24 84 Q 90 68, 160 84 T 296 84 T 432 84 T 568 84 T 704 84 T 876 84" dur="5.5s" repeatCount="indefinite"/>
    </path>
    <path d="M24 84 Q 90 98, 160 84 T 296 84 T 432 84 T 568 84 T 704 84 T 876 84" fill="none" stroke="#c084fc" stroke-opacity="0.38" stroke-width="1.2">
      <animate attributeName="d" values="M24 84 Q 90 98, 160 84 T 296 84 T 432 84 T 568 84 T 704 84 T 876 84;M24 84 Q 90 68, 160 84 T 296 84 T 432 84 T 568 84 T 704 84 T 876 84;M24 84 Q 90 98, 160 84 T 296 84 T 432 84 T 568 84 T 704 84 T 876 84" dur="5.5s" repeatCount="indefinite"/>
    </path>
  </g>
"""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" fill="none">
  {build_shared_defs(w, h, p)}
  <defs>
    {render_aurora_group(f"{p}_aurora", orbs)}
  </defs>
  {render_shell_backdrop(w, h, p, f"{p}_aurora")}
  {header}
  {wave}
</svg>
"""


def build_telemetry_footer() -> str:
    w, h = 900, 52
    p = "telf"
    orbs = [
        OrbSpec(450, 26, 260, 45, "#38bdf8", 0.45, 70, 0, 12, 0),
    ]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" fill="none">
  {build_shared_defs(w, h, p)}
  <defs>
    {render_aurora_group(f"{p}_aurora", orbs)}
  </defs>
  {render_shell_backdrop(w, h, p, f"{p}_aurora")}
  <line x1="28" y1="26" x2="872" y2="26" stroke="#ffffff" stroke-opacity="0.1" stroke-width="1"/>
  <rect x="28" y="25" width="160" height="2" rx="1" fill="url(#{p}_flareCyan)">
    <animate attributeName="x" values="28;712;28" dur="6.8s" repeatCount="indefinite"/>
  </rect>
  <rect x="355" y="13" width="190" height="26" rx="13" fill="#070c1a" stroke="#38bdf8" stroke-opacity="0.38" stroke-width="1"/>
  <circle cx="372" cy="26" r="2.6" fill="#22d3ee">
    <animate attributeName="opacity" values="0.3;1;0.3" dur="2s" repeatCount="indefinite"/>
  </circle>
  <text x="456" y="29.5" text-anchor="middle" font-family="{FONT_MONO}" font-size="9.8" font-weight="600" fill="#bae6fd" letter-spacing="1.1">TELEMETRY SYNCED</text>
</svg>
"""


def build_outro_cinema() -> str:
    w, h = 900, 224
    p = "outro"
    orbs = [
        OrbSpec(180, 112, 220, 120, "#06b6d4", 0.54, 65, 22, 16, 0),
        OrbSpec(460, 112, 230, 125, "#6366f1", 0.56, -50, -18, 19, 1.0),
        OrbSpec(730, 112, 200, 115, "#e879f9", 0.48, -55, 22, 17, 1.8),
    ]
    stars = [
        (72, 46, 1.3, 3.8, "#67e8f9"),
        (824, 52, 1.4, 4.4, "#f0abfc"),
        (140, 184, 1.1, 4.1, "#a78bfa"),
        (768, 180, 1.2, 4.6, "#38bdf8"),
        (450, 26, 1.3, 5.0, "#e0f2fe"),
    ]

    waves = """
  <g opacity="0.65">
    <path d="M 0 112 Q 225 56, 450 112 T 900 112" fill="none" stroke="#38bdf8" stroke-opacity="0.32" stroke-width="1.5">
      <animate attributeName="d" values="M 0 112 Q 225 56, 450 112 T 900 112;M 0 112 Q 225 168, 450 112 T 900 112;M 0 112 Q 225 56, 450 112 T 900 112" dur="9s" repeatCount="indefinite"/>
    </path>
    <path d="M 0 112 Q 225 168, 450 112 T 900 112" fill="none" stroke="#c084fc" stroke-opacity="0.32" stroke-width="1.5">
      <animate attributeName="d" values="M 0 112 Q 225 168, 450 112 T 900 112;M 0 112 Q 225 56, 450 112 T 900 112;M 0 112 Q 225 168, 450 112 T 900 112" dur="9s" repeatCount="indefinite"/>
    </path>
  </g>
"""

    inner = f"""
      <text x="450" y="76" text-anchor="middle" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" fill="#67e8f9" letter-spacing="2.6">✦  CREATIVE PHILOSOPHY  ✦</text>
      <text x="450" y="114" text-anchor="middle" font-family="{FONT_SANS}" font-size="22" font-weight="700" fill="url(#{p}_titleGrad)" letter-spacing="0.3">Designing experiences. Building intelligence. Shipping products.</text>
      <rect x="275" y="132" width="350" height="1.6" rx="0.8" fill="url(#{p}_flareCyan)">
        <animate attributeName="width" values="240;410;240" dur="6.4s" repeatCount="indefinite"/>
        <animate attributeName="x" values="330;245;330" dur="6.4s" repeatCount="indefinite"/>
      </rect>
      <text x="450" y="162" text-anchor="middle" font-family="{FONT_MONO}" font-size="10.2" fill="#94a3b8" letter-spacing="1.4">HIRTHICK T  •  SPATIAL LIQUID GLASS PROFILE  •  END OF REEL</text>
    """

    plaque = render_liquid_glass_card(
        card_id="outroCard",
        prefix=p,
        aurora_id=f"{p}_aurora",
        x=68,
        y=34,
        w=764,
        h=156,
        rx=26,
        sheen_dur=7.5,
        sheen_delay=0.5,
        float_amp=2.6,
        float_dur=6.8,
        accent_color="#c084fc",
        inner_content=inner,
    )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" fill="none">
  {build_shared_defs(w, h, p)}
  <defs>
    {render_aurora_group(f"{p}_aurora", orbs)}
  </defs>
  {render_shell_backdrop(w, h, p, f"{p}_aurora", stars)}
  {waves}
  {plaque}
</svg>
"""


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)
    outputs = {
        "01-hero-cinema.svg": build_hero_cinema(),
        "02-social-linkedin.svg": build_social_pill(
            "linkedin", "LinkedIn", "in/hirthick-t", "#0A66C2", "#38bdf8", 0.0
        ),
        "02-social-instagram.svg": build_social_pill(
            "instagram", "Instagram", "@hirthick.t", "#E4405F", "#f472b6", 1.5
        ),
        "02-social-github.svg": build_social_pill(
            "github", "GitHub", "@HIRTHICKT", "#6366f1", "#c084fc", 3.0
        ),
        "03-cinema-reel-core.svg": build_cinema_reel_core(),
        "04-tech-stack-top.svg": build_tech_stack_top(),
        "05-tech-stack-bottom.svg": build_tech_stack_bottom(),
        "06-telemetry-header.svg": build_telemetry_header(),
        "06-telemetry-footer.svg": build_telemetry_footer(),
        "07-outro-cinema.svg": build_outro_cinema(),
    }
    for filename, content in outputs.items():
        target = ASSETS / filename
        target.write_text(content, encoding="utf-8")
        print(f"Wrote {target.name} ({len(content):,} bytes)")


if __name__ == "__main__":
    main()
