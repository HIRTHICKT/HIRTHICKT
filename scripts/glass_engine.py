"""Reusable iOS 26 Liquid Glass + Spatial Obsidian SVG primitives.

Designed specifically for native GitHub Profile README rendering (inside <img>):
- 100% self-contained SVG (no external fonts, images, scripts, or foreignObject).
- Combines CSS @keyframes (transform, opacity, stroke-dashoffset) and SMIL
  (<animate>, <animateTransform>) for continuous 60fps cinema motion.
- Simulates physical backdrop-filter refraction by clipping heavily blurred
  live-animated aurora scenes inside each glass card's clipPath.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable
from xml.sax.saxutils import escape

from icons import get_tech_icon

FONT_SANS = (
    "-apple-system, BlinkMacSystemFont, 'SF Pro Display', "
    "'Segoe UI', Roboto, Helvetica, Arial, sans-serif"
)
FONT_MONO = (
    "ui-monospace, SFMono-Regular, 'SF Mono', 'JetBrains Mono', "
    "Consolas, Menlo, monospace"
)


@dataclass(frozen=True)
class OrbSpec:
    cx: float
    cy: float
    rx: float
    ry: float
    color: str
    opacity: float
    dx: float
    dy: float
    dur: float
    delay: float = 0.0


def build_shared_defs(width: int, height: int, prefix: str) -> str:
    """Common filters, gradients, and grid pattern for an obsidian glass SVG."""
    return f"""
  <defs>
    <!-- Canvas background & ambient depth -->
    <linearGradient id="{prefix}_bgGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#03050c"/>
      <stop offset="48%" stop-color="#070b18"/>
      <stop offset="100%" stop-color="#090717"/>
    </linearGradient>

    <radialGradient id="{prefix}_vignette" cx="50%" cy="45%" r="72%">
      <stop offset="55%" stop-color="#000000" stop-opacity="0"/>
      <stop offset="100%" stop-color="#010206" stop-opacity="0.72"/>
    </radialGradient>

    <!-- Full-canvas userSpaceOnUse blur for authentic backdrop refraction -->
    <filter id="{prefix}_auroraBlur" filterUnits="userSpaceOnUse" x="-140" y="-140" width="{width + 280}" height="{height + 280}">
      <feGaussianBlur stdDeviation="44"/>
    </filter>

    <filter id="{prefix}_frostBlur" filterUnits="userSpaceOnUse" x="-140" y="-140" width="{width + 280}" height="{height + 280}">
      <feGaussianBlur stdDeviation="24"/>
    </filter>

    <filter id="{prefix}_softGlow" x="-40%" y="-40%" width="180%" height="180%">
      <feGaussianBlur stdDeviation="5" result="blur"/>
      <feMerge>
        <feMergeNode in="blur"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>

    <filter id="{prefix}_cardShadow" x="-10%" y="-15%" width="120%" height="140%">
      <feDropShadow dx="0" dy="14" stdDeviation="16" flood-color="#000000" flood-opacity="0.62"/>
    </filter>

    <!-- Liquid Glass surface tints & Fresnel chromatic rims -->
    <linearGradient id="{prefix}_glassFill" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="0.115"/>
      <stop offset="32%" stop-color="#93c5fd" stop-opacity="0.045"/>
      <stop offset="70%" stop-color="#0f172a" stop-opacity="0.46"/>
      <stop offset="100%" stop-color="#c084fc" stop-opacity="0.085"/>
    </linearGradient>

    <linearGradient id="{prefix}_glassDarkTint" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#0b1326" stop-opacity="0.46"/>
      <stop offset="100%" stop-color="#050814" stop-opacity="0.66"/>
    </linearGradient>

    <linearGradient id="{prefix}_fresnelRim" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="0.64"/>
      <stop offset="22%" stop-color="#67e8f9" stop-opacity="0.34"/>
      <stop offset="50%" stop-color="#ffffff" stop-opacity="0.07"/>
      <stop offset="78%" stop-color="#a78bfa" stop-opacity="0.28"/>
      <stop offset="100%" stop-color="#f0abfc" stop-opacity="0.48"/>
    </linearGradient>

    <linearGradient id="{prefix}_innerBevel" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="0.28"/>
      <stop offset="25%" stop-color="#ffffff" stop-opacity="0.04"/>
      <stop offset="100%" stop-color="#38bdf8" stop-opacity="0.09"/>
    </linearGradient>

    <linearGradient id="{prefix}_meniscus" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="#ffffff" stop-opacity="0"/>
    </linearGradient>

    <linearGradient id="{prefix}_sheenGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="0"/>
      <stop offset="42%" stop-color="#e0f2fe" stop-opacity="0.06"/>
      <stop offset="50%" stop-color="#ffffff" stop-opacity="0.19"/>
      <stop offset="58%" stop-color="#f5d0fe" stop-opacity="0.06"/>
      <stop offset="100%" stop-color="#ffffff" stop-opacity="0"/>
    </linearGradient>

    <linearGradient id="{prefix}_pillRim" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="0.46"/>
      <stop offset="45%" stop-color="#67e8f9" stop-opacity="0.16"/>
      <stop offset="100%" stop-color="#c084fc" stop-opacity="0.34"/>
    </linearGradient>

    <linearGradient id="{prefix}_pillBg" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="0.11"/>
      <stop offset="100%" stop-color="#090f21" stop-opacity="0.62"/>
    </linearGradient>

    <linearGradient id="{prefix}_titleGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#f8fafc"/>
      <stop offset="40%" stop-color="#bae6fd"/>
      <stop offset="72%" stop-color="#e9d5ff"/>
      <stop offset="100%" stop-color="#f8fafc"/>
    </linearGradient>

    <linearGradient id="{prefix}_flareCyan" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#22d3ee" stop-opacity="0"/>
      <stop offset="25%" stop-color="#22d3ee" stop-opacity="0.35"/>
      <stop offset="50%" stop-color="#e0f2fe" stop-opacity="0.95"/>
      <stop offset="75%" stop-color="#c084fc" stop-opacity="0.4"/>
      <stop offset="100%" stop-color="#c084fc" stop-opacity="0"/>
    </linearGradient>

    <!-- Subtle spatial telemetry grid -->
    <pattern id="{prefix}_grid" width="36" height="36" patternUnits="userSpaceOnUse">
      <path d="M 36 0 L 0 0 0 36" fill="none" stroke="#94a3b8" stroke-opacity="0.045" stroke-width="0.8"/>
    </pattern>

    <radialGradient id="{prefix}_gridMaskGrad" cx="50%" cy="48%" r="58%">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="0.95"/>
      <stop offset="70%" stop-color="#ffffff" stop-opacity="0.35"/>
      <stop offset="100%" stop-color="#ffffff" stop-opacity="0"/>
    </radialGradient>
    <mask id="{prefix}_gridMask">
      <rect x="0" y="0" width="{width}" height="{height}" fill="url(#{prefix}_gridMaskGrad)"/>
    </mask>

    <!-- Outer rounded monolith shell clip -->
    <clipPath id="{prefix}_shellClip">
      <rect x="1" y="1" width="{width - 2}" height="{height - 2}" rx="26"/>
    </clipPath>
  </defs>
"""


def render_aurora_group(group_id: str, orbs: Iterable[OrbSpec]) -> str:
    """Create a reusable <g id=...> of smoothly orbiting colorful plasma orbs."""
    parts = [f'<g id="{group_id}">']
    for i, orb in enumerate(orbs):
        parts.append(
            f'  <ellipse cx="{orb.cx:.1f}" cy="{orb.cy:.1f}" rx="{orb.rx:.1f}" ry="{orb.ry:.1f}" '
            f'fill="{orb.color}" fill-opacity="{orb.opacity}">'
            f'\n    <animate attributeName="cx" values="{orb.cx:.1f};{orb.cx + orb.dx:.1f};{orb.cx - orb.dx * 0.6:.1f};{orb.cx:.1f}" '
            f'dur="{orb.dur:.1f}s" begin="{orb.delay:.1f}s" repeatCount="indefinite"/>'
            f'\n    <animate attributeName="cy" values="{orb.cy:.1f};{orb.cy + orb.dy:.1f};{orb.cy - orb.dy * 0.7:.1f};{orb.cy:.1f}" '
            f'dur="{orb.dur * 1.18:.1f}s" begin="{orb.delay:.1f}s" repeatCount="indefinite"/>'
            f'\n    <animate attributeName="rx" values="{orb.rx:.1f};{orb.rx * 1.14:.1f};{orb.rx * 0.9:.1f};{orb.rx:.1f}" '
            f'dur="{orb.dur * 0.92:.1f}s" begin="{orb.delay:.1f}s" repeatCount="indefinite"/>'
            f'\n  </ellipse>'
        )
    parts.append("</g>")
    return "\n".join(parts)


def render_shell_backdrop(
    width: int,
    height: int,
    prefix: str,
    aurora_id: str,
    star_points: Iterable[tuple[float, float, float, float, str]] = (),
) -> str:
    """Render the deep obsidian outer slate, blurred aurora ambient wash, grid, and bokeh."""
    stars_svg = []
    for idx, (sx, sy, sr, sdur, scolor) in enumerate(star_points):
        sdel = (idx * 0.7) % 4.0
        stars_svg.append(
            f'<circle cx="{sx}" cy="{sy}" r="{sr}" fill="{scolor}">'
            f'<animate attributeName="opacity" values="0.12;0.78;0.12" dur="{sdur}s" begin="{sdel:.1f}s" repeatCount="indefinite"/>'
            f'<animate attributeName="cy" values="{sy};{sy - 14};{sy}" dur="{sdur * 2.1:.1f}s" begin="{sdel:.1f}s" repeatCount="indefinite"/>'
            f"</circle>"
        )

    return f"""
  <g clip-path="url(#{prefix}_shellClip)">
    <rect x="0" y="0" width="{width}" height="{height}" fill="url(#{prefix}_bgGrad)"/>
    <g filter="url(#{prefix}_auroraBlur)" opacity="0.58">
      <use href="#{aurora_id}"/>
    </g>
    <rect x="0" y="0" width="{width}" height="{height}" fill="url(#{prefix}_grid)" mask="url(#{prefix}_gridMask)"/>
    <rect x="0" y="0" width="{width}" height="{height}" fill="url(#{prefix}_vignette)"/>
    {"".join(stars_svg)}
  </g>
  <!-- Outer Obsidian Glass Monolith Frame -->
  <rect x="1" y="1" width="{width - 2}" height="{height - 2}" rx="26" fill="none" stroke="url(#{prefix}_fresnelRim)" stroke-opacity="0.45" stroke-width="1.2"/>
"""


def render_liquid_glass_card(
    card_id: str,
    prefix: str,
    aurora_id: str,
    x: float,
    y: float,
    w: float,
    h: float,
    rx: float = 20,
    sheen_dur: float = 7.5,
    sheen_delay: float = 0.0,
    inner_content: str = "",
    frost_opacity: float = 0.86,
    float_amp: float = 0.0,
    float_dur: float = 6.0,
    accent_color: str = "#38bdf8",
) -> str:
    """Render a multi-layer iOS 26 Liquid Glass panel with true frosted aurora refraction."""
    clip_id = f"{prefix}_{card_id}_clip"
    sheen_w = max(130.0, w * 0.42)
    start_x = -sheen_w - 60
    end_x = w + 80

    float_anim = ""
    if float_amp > 0:
        float_anim = (
            f'<animateTransform attributeName="transform" type="translate" '
            f'values="0,0; 0,{-float_amp:.1f}; 0,0" dur="{float_dur:.1f}s" '
            f'begin="{sheen_delay:.1f}s" repeatCount="indefinite"/>'
        )

    return f"""
  <g id="{prefix}_{card_id}">
    {float_anim}
    <defs>
      <clipPath id="{clip_id}">
        <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}"/>
      </clipPath>
    </defs>

    <!-- Soft spatial ambient drop shadow -->
    <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="#02040a" fill-opacity="0.35" filter="url(#{prefix}_cardShadow)"/>

    <!-- Clipped Liquid Glass optical stack -->
    <g clip-path="url(#{clip_id})">
      <!-- Live frosted refraction of drifting aurora behind the glass -->
      <g filter="url(#{prefix}_frostBlur)" opacity="{frost_opacity}">
        <use href="#{aurora_id}"/>
      </g>
      <!-- Smoked translucent glass tint -->
      <rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#{prefix}_glassDarkTint)"/>
      <rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#{prefix}_glassFill)"/>
      <!-- Curved top glass meniscus highlight -->
      <ellipse cx="{x + w * 0.5:.1f}" cy="{y + 6:.1f}" rx="{w * 0.46:.1f}" ry="26" fill="url(#{prefix}_meniscus)" opacity="0.65"/>

      <!-- Travelling specular glass sheen -->
      <g transform="translate({x}, {y})">
        <rect x="{start_x:.1f}" y="-20" width="{sheen_w:.1f}" height="{h + 40}" fill="url(#{prefix}_sheenGrad)" transform="skewX(-22)">
          <animate attributeName="x" values="{start_x:.1f};{end_x:.1f};{end_x:.1f}" keyTimes="0;0.34;1" dur="{sheen_dur:.1f}s" begin="{sheen_delay:.1f}s" repeatCount="indefinite"/>
        </rect>
      </g>

      <!-- Card interior content -->
      {inner_content}
    </g>

    <!-- Inner glass thickness bevel -->
    <rect x="{x + 1}" y="{y + 1}" width="{w - 2}" height="{h - 2}" rx="{max(4.0, rx - 1):.1f}" fill="none" stroke="url(#{prefix}_innerBevel)" stroke-width="1"/>
    <!-- Outer Fresnel chromatic specular rim -->
    <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="none" stroke="url(#{prefix}_fresnelRim)" stroke-width="1.2"/>

    <!-- Top-left corner caustic glint -->
    <circle cx="{x + 14:.1f}" cy="{y + 1.2:.1f}" r="1.4" fill="#ffffff" opacity="0.8">
      <animate attributeName="opacity" values="0.35;0.95;0.35" dur="{sheen_dur * 0.8:.1f}s" begin="{sheen_delay:.1f}s" repeatCount="indefinite"/>
    </circle>
    <line x1="{x + 18:.1f}" y1="{y + 0.6:.1f}" x2="{x + min(92.0, w * 0.28):.1f}" y2="{y + 0.6:.1f}" stroke="{accent_color}" stroke-width="1.3" stroke-linecap="round" opacity="0.65"/>
  </g>
"""


def render_tech_pill(
    prefix: str,
    x: float,
    y: float,
    w: float,
    h: float,
    label: str,
    accent: str,
    delay: float = 0.0,
) -> str:
    """Render an animated micro Liquid Glass tech pill with a custom 16x16 vector glyph."""
    icon_svg = get_tech_icon(label, accent)
    safe_label = escape(label)
    icon_x = x + 10
    icon_y = y + (h - 16) / 2
    text_x = x + 32
    text_y = y + h / 2 + 4.2

    return f"""
    <g>
      <rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{h / 2:.1f}" fill="url(#{prefix}_pillBg)" stroke="url(#{prefix}_pillRim)" stroke-width="0.95"/>
      <!-- Subtle top rim gleam -->
      <line x1="{x + 12:.1f}" y1="{y + 0.8:.1f}" x2="{x + w - 12:.1f}" y2="{y + 0.8:.1f}" stroke="#ffffff" stroke-opacity="0.28" stroke-width="0.7" stroke-linecap="round"/>
      <!-- Animated subtle accent aura pulse on left side -->
      <circle cx="{x + 18:.1f}" cy="{y + h / 2:.1f}" r="11" fill="{accent}" fill-opacity="0.08">
        <animate attributeName="fill-opacity" values="0.05;0.22;0.05" dur="4.2s" begin="{delay:.2f}s" repeatCount="indefinite"/>
      </circle>
      <g transform="translate({icon_x:.1f}, {icon_y:.1f})">{icon_svg}</g>
      <text x="{text_x:.1f}" y="{text_y:.1f}" font-family="{FONT_SANS}" font-size="12.2" font-weight="600" fill="#f1f5f9" letter-spacing="0.15">{safe_label}</text>
      <!-- Tiny right-side optical status pip -->
      <circle cx="{x + w - 11:.1f}" cy="{y + h / 2:.1f}" r="1.9" fill="{accent}" opacity="0.45">
        <animate attributeName="opacity" values="0.25;0.95;0.25" dur="3.4s" begin="{delay:.2f}s" repeatCount="indefinite"/>
      </circle>
    </g>
"""


def render_hud_section_header(
    prefix: str,
    y: float,
    index_tag: str,
    title: str,
    subtitle: str,
    width: int = 900,
) -> str:
    """Render a sleek animated HUD section bar with sweeping laser telemetry line."""
    safe_tag = escape(index_tag)
    safe_title = escape(title)
    safe_sub = escape(subtitle)
    return f"""
  <g transform="translate(0, {y:.1f})">
    <!-- Left liquid pill tag -->
    <rect x="24" y="0" width="70" height="24" rx="12" fill="#0f172a" fill-opacity="0.72" stroke="#38bdf8" stroke-opacity="0.45" stroke-width="1"/>
    <circle cx="37" cy="12" r="2.7" fill="#22d3ee">
      <animate attributeName="opacity" values="0.35;1;0.35" dur="2.2s" repeatCount="indefinite"/>
    </circle>
    <text x="46" y="15.8" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" fill="#67e8f9" letter-spacing="0.8">{safe_tag}</text>

    <text x="108" y="16.5" font-family="{FONT_SANS}" font-size="15.5" font-weight="700" fill="#f8fafc" letter-spacing="1.4">{safe_title}</text>
    <text x="{width - 24}" y="15.8" text-anchor="end" font-family="{FONT_MONO}" font-size="10.5" fill="#94a3b8" letter-spacing="0.6">{safe_sub}</text>

    <!-- Animated scanning optical rail -->
    <line x1="24" y1="33" x2="{width - 24}" y2="33" stroke="#ffffff" stroke-opacity="0.1" stroke-width="1"/>
    <rect x="24" y="32" width="140" height="2" rx="1" fill="url(#{prefix}_flareCyan)">
      <animate attributeName="x" values="24;{width - 164};24" dur="7.5s" repeatCount="indefinite"/>
    </rect>
  </g>
"""
