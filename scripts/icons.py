"""Pure vector 16x16 brand & domain glyphs for self-contained GitHub SVGs.

Each helper returns an SVG fragment designed for a 16x16 local coordinate box
so it can be embedded inside <g transform="translate(x, y)"> without external
network requests or raster dependencies.
"""

from __future__ import annotations

from xml.sax.saxutils import escape


def _monogram(text: str, bg: str, fg: str = "#ffffff", font_size: float = 7.4) -> str:
    """Render a crisp rounded square vector badge with a short monogram."""
    safe = escape(text)
    return (
        f'<rect x="1" y="1" width="14" height="14" rx="4" fill="{bg}" fill-opacity="0.22" '
        f'stroke="{bg}" stroke-opacity="0.72" stroke-width="0.9"/>'
        f'<text x="8" y="10.7" text-anchor="middle" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" '
        f'font-size="{font_size}" font-weight="700" fill="{fg}">{safe}</text>'
    )


def get_tech_icon(name: str, accent: str) -> str:
    """Return a pure-SVG 16x16 vector glyph for a given technology name."""
    key = name.lower().strip()

    if key == "c":
        return _monogram("C", "#38bdf8", "#e0f2fe", 8.6)
    if key == "c++":
        return _monogram("C+", "#60a5fa", "#dbeafe", 7.2)
    if key == "python":
        return (
            '<path d="M8 1.6c-2.6 0-2.5 1.1-2.5 1.1v1.2h2.6v.4H4.5S2.2 4 2.2 6.8s2 2.7 2 2.7h1.1V8.2'
            's-.1-1.9 1.9-1.9h2.6s1.6 0 1.6-1.5V2.8S11.6 1.6 8 1.6Zm-1.4.8a.5.5 0 1 1 0 1 .5.5 0 0 1 0-1Z" '
            'fill="#38bdf8"/>'
            '<path d="M8 14.4c2.6 0 2.5-1.1 2.5-1.1v-1.2H7.9v-.4h3.6s2.3.3 2.3-2.5-2-2.7-2-2.7h-1.1v1.3'
            's.1 1.9-1.9 1.9H6.2s-1.6 0-1.6 1.5v2s-.2 1.2 3.4 1.2Zm1.4-.8a.5.5 0 1 1 0-1 .5.5 0 0 1 0 1Z" '
            'fill="#facc15"/>'
        )
    if key == "java":
        return (
            '<path d="M6.2 10.6c-.9.3.5.8 1.8.8 1 0 1.8-.2 2.1-.5M5.6 12c-1.3.4.8 1.1 2.6 1.1 1.4 0 2.5-.3 2.7-.8" '
            'fill="none" stroke="#fb923c" stroke-width="1.15" stroke-linecap="round"/>'
            '<path d="M8.3 2.2c1 1.4-.9 2.3-.5 3.6.3 1 1.2 1.4.8 2.6M10.2 3.4c.5 1-.7 1.7-.3 2.8" '
            'fill="none" stroke="#fdba74" stroke-width="1.1" stroke-linecap="round"/>'
            '<path d="M4.6 9.3h5.9c.7 0 1.3.4 1.3 1s-.6 1-1.3 1h-.6" fill="none" stroke="#f97316" stroke-width="1.1" stroke-linecap="round"/>'
        )
    if key == "javascript":
        return _monogram("JS", "#facc15", "#fef08a", 7.4)

    if key == "html5":
        return (
            '<path d="M2.6 2h10.8l-1 10.4L8 14l-4.4-1.6L2.6 2Z" fill="#f97316" fill-opacity="0.22" '
            'stroke="#fb923c" stroke-width="1.1" stroke-linejoin="round"/>'
            '<path d="M10.5 5.2H5.6l.2 2.3h4.3l-.3 2.8L8 10.9l-1.8-.6-.1-1.1" fill="none" '
            'stroke="#fed7aa" stroke-width="1.1" stroke-linecap="round" stroke-linejoin="round"/>'
        )
    if key == "css3":
        return (
            '<path d="M2.6 2h10.8l-1 10.4L8 14l-4.4-1.6L2.6 2Z" fill="#38bdf8" fill-opacity="0.22" '
            'stroke="#38bdf8" stroke-width="1.1" stroke-linejoin="round"/>'
            '<path d="M5.4 5.2h5.2l-.3 2.3H6.6m3.7 0-.3 2.8L8 10.9l-1.9-.6" fill="none" '
            'stroke="#bae6fd" stroke-width="1.1" stroke-linecap="round" stroke-linejoin="round"/>'
        )
    if key == "bootstrap":
        return _monogram("B", "#a855f7", "#f3e8ff", 8.6)
    if key == "tailwindcss":
        return (
            '<path d="M4.4 6.5c.6-2.1 2-3.1 4-3.1 2.9 0 3.3 2.1 4.7 2.4.9.2 1.7-.1 2.4-.9-.6 2.1-2 3.1-4 3.1'
            '-2.9 0-3.3-2.1-4.7-2.4-.9-.2-1.7.1-2.4.9Zm-3.6 4.4c.6-2.1 2-3.1 4-3.1 2.9 0 3.3 2.1 4.7 2.4'
            '.9.2 1.7-.1 2.4-.9-.6 2.1-2 3.1-4 3.1-2.9 0-3.3-2.1-4.7-2.4-.9-.2-1.7.1-2.4.9Z" '
            'fill="#22d3ee" transform="scale(0.88) translate(1,1)"/>'
        )
    if key == "jquery":
        return (
            '<path d="M3.5 9.5a5.5 5.5 0 0 0 8.2 1.8M5.8 6.4a3.9 3.9 0 0 0 5.9 1.4M8.3 3.4a2.3 2.3 0 0 0 3.4.9" '
            'fill="none" stroke="#38bdf8" stroke-width="1.25" stroke-linecap="round"/>'
        )
    if key == "react":
        return (
            '<circle cx="8" cy="8" r="1.45" fill="#67e8f9"/>'
            '<ellipse cx="8" cy="8" rx="6.2" ry="2.3" fill="none" stroke="#22d3ee" stroke-width="1"/>'
            '<ellipse cx="8" cy="8" rx="6.2" ry="2.3" fill="none" stroke="#22d3ee" stroke-width="1" transform="rotate(60 8 8)"/>'
            '<ellipse cx="8" cy="8" rx="6.2" ry="2.3" fill="none" stroke="#22d3ee" stroke-width="1" transform="rotate(120 8 8)"/>'
        )
    if key == "mui":
        return (
            '<path d="M2 4.5v5.8l2 1.2V7.2l4 2.4 4-2.4v4.3l2-1.2V4.5L8 8.1 2 4.5Zm10 6.8v2.2l2-1.1v-2.2l-2 1.1Z" '
            'fill="#38bdf8"/>'
        )
    if key == "next.js":
        return (
            '<circle cx="8" cy="8" r="6.3" fill="#ffffff" fill-opacity="0.1" stroke="#e2e8f0" stroke-width="1"/>'
            '<path d="M5.5 11.2V5l6 7.5M10.5 5v4.2" fill="none" stroke="#f8fafc" stroke-width="1.25" stroke-linecap="round" stroke-linejoin="round"/>'
        )

    if key == "node.js":
        return (
            '<path d="M8 1.7 13.4 4.8v6.4L8 14.3l-5.4-3.1V4.8L8 1.7Z" fill="#4ade80" fill-opacity="0.18" '
            'stroke="#4ade80" stroke-width="1.15" stroke-linejoin="round"/>'
            '<path d="M6.2 10V6l3.6 4V6" fill="none" stroke="#bbf7d0" stroke-width="1.15" stroke-linecap="round" stroke-linejoin="round"/>'
        )
    if key == "express.js":
        return _monogram("ex", "#94a3b8", "#f1f5f9", 7.3)
    if key == "jwt":
        return (
            '<g stroke-linecap="round" stroke-width="1.35">'
            '<line x1="8" y1="2" x2="8" y2="5.4" stroke="#f472b6"/>'
            '<line x1="8" y1="10.6" x2="8" y2="14" stroke="#38bdf8"/>'
            '<line x1="2.8" y1="5" x2="5.7" y2="6.7" stroke="#c084fc"/>'
            '<line x1="10.3" y1="9.3" x2="13.2" y2="11" stroke="#22d3ee"/>'
            '<line x1="13.2" y1="5" x2="10.3" y2="6.7" stroke="#f472b6"/>'
            '<line x1="5.7" y1="9.3" x2="2.8" y2="11" stroke="#a78bfa"/>'
            '</g>'
        )
    if key == "npm":
        return _monogram("npm", "#ef4444", "#fee2e2", 5.6)

    if key == "mongodb":
        return (
            '<path d="M8 1.6c1.9 2.4 3.2 4.7 3.2 7.2 0 2.3-1.3 4-3.2 5.3-1.9-1.3-3.2-3-3.2-5.3 0-2.5 1.3-4.8 3.2-7.2Z" '
            'fill="#4ade80" fill-opacity="0.24" stroke="#4ade80" stroke-width="1.1"/>'
            '<line x1="8" y1="5.2" x2="8" y2="14.5" stroke="#bbf7d0" stroke-width="1.05" stroke-linecap="round"/>'
        )
    if key in ("mysql", "sqlite"):
        color = "#38bdf8" if key == "mysql" else "#60a5fa"
        return (
            f'<ellipse cx="8" cy="4.2" rx="4.8" ry="1.8" fill="{color}" fill-opacity="0.2" stroke="{color}" stroke-width="1.05"/>'
            f'<path d="M3.2 4.2v7.6c0 1 2.1 1.8 4.8 1.8s4.8-.8 4.8-1.8V4.2" fill="none" stroke="{color}" stroke-width="1.05"/>'
            f'<path d="M3.2 8c0 1 2.1 1.8 4.8 1.8s4.8-.8 4.8-1.8" fill="none" stroke="{color}" stroke-opacity="0.7" stroke-width="1"/>'
        )
    if key == "firebase":
        return (
            '<path d="M4.2 12.2 5.6 3.2l2.7 3.9L10.8 4l1 8.2L8 14.3l-3.8-2.1Z" fill="#facc15" fill-opacity="0.25" '
            'stroke="#fbbf24" stroke-width="1.1" stroke-linejoin="round"/>'
        )

    if key == "numpy":
        return (
            '<path d="M8 1.9 13 4.7v6.6L8 14.1 3 11.3V4.7L8 1.9Z" fill="#38bdf8" fill-opacity="0.18" '
            'stroke="#38bdf8" stroke-width="1.05" stroke-linejoin="round"/>'
            '<path d="M8 1.9v12.2M3 4.7l5 2.8 5-2.8" fill="none" stroke="#7dd3fc" stroke-width="0.95"/>'
        )
    if key == "pandas":
        return (
            '<rect x="4" y="2" width="1.8" height="7" rx="0.7" fill="#c084fc"/>'
            '<rect x="4" y="10.4" width="1.8" height="3.4" rx="0.7" fill="#facc15"/>'
            '<rect x="7.1" y="4.5" width="1.8" height="9.3" rx="0.7" fill="#e2e8f0"/>'
            '<rect x="10.2" y="2" width="1.8" height="3.4" rx="0.7" fill="#f43f5e"/>'
            '<rect x="10.2" y="6.8" width="1.8" height="7" rx="0.7" fill="#818cf8"/>'
        )
    if key == "matplotlib":
        return (
            '<circle cx="8" cy="8" r="5.6" fill="#0ea5e9" fill-opacity="0.16" stroke="#38bdf8" stroke-width="1.05"/>'
            '<path d="M8 8V2.4A5.6 5.6 0 0 1 13.4 9.5L8 8Z" fill="#fb923c" fill-opacity="0.65"/>'
            '<path d="M8 8 4 11.9A5.6 5.6 0 0 1 8 2.4V8Z" fill="#38bdf8" fill-opacity="0.45"/>'
        )
    if key == "scikit-learn":
        return (
            '<circle cx="6.2" cy="8.2" r="4.1" fill="#38bdf8" fill-opacity="0.25" stroke="#38bdf8" stroke-width="1"/>'
            '<circle cx="10.3" cy="6.8" r="3.4" fill="#fb923c" fill-opacity="0.3" stroke="#fb923c" stroke-width="1"/>'
        )
    if key == "tensorflow":
        return (
            '<path d="M8 2 2.4 5.2v2.4L6.4 5.3v8.7l1.6.9 1.6-.9V9.6l2 1.1V8.6l-2-1.1V5.3l4 2.3V5.2L8 2Z" '
            'fill="#fb923c" fill-opacity="0.32" stroke="#fb923c" stroke-width="0.95" stroke-linejoin="round"/>'
        )
    if key == "opencv":
        return (
            '<path d="M8 2.1a2.6 2.6 0 1 0 1.9 4.4" fill="none" stroke="#f43f5e" stroke-width="1.7" stroke-linecap="round"/>'
            '<path d="M3.1 8.8a2.6 2.6 0 1 0 3.7 2.4" fill="none" stroke="#4ade80" stroke-width="1.7" stroke-linecap="round"/>'
            '<path d="M12.9 8.8a2.6 2.6 0 1 1-3.7 2.4" fill="none" stroke="#38bdf8" stroke-width="1.7" stroke-linecap="round"/>'
        )

    if key == "ethereum":
        return (
            '<path d="M8 1.6 3.7 8.2 8 10.8l4.3-2.6L8 1.6Z" fill="#a78bfa" fill-opacity="0.3" stroke="#c4b5fd" stroke-width="1" stroke-linejoin="round"/>'
            '<path d="M3.7 9.4 8 14.4l4.3-5L8 11.8 3.7 9.4Z" fill="#818cf8" fill-opacity="0.25" stroke="#a5b4fc" stroke-width="1" stroke-linejoin="round"/>'
        )
    if key == "solidity":
        return (
            '<path d="M9.6 2 5.4 2 3.3 5.7h4.2L9.6 2Zm-3.2 8.3h4.2L12.7 14H8.5l-2.1-3.7Z" '
            'fill="#cbd5e1" fill-opacity="0.35" stroke="#e2e8f0" stroke-width="0.85" stroke-linejoin="round"/>'
            '<path d="M10.6 5.7 8.5 9.4h4.2l-2.1-3.7Z" fill="#94a3b8" fill-opacity="0.45"/>'
        )
    if key == "web3.js":
        return (
            '<circle cx="8" cy="8" r="5.6" fill="none" stroke="#fb923c" stroke-width="1.05" stroke-dasharray="2.5 1.8"/>'
            '<circle cx="8" cy="8" r="2.1" fill="#fb923c"/>'
        )

    if key == "unity":
        return (
            '<path d="M8 1.9 13.2 4.9v6.2L8 14.1l-5.2-3V4.9L8 1.9Z" fill="#e2e8f0" fill-opacity="0.12" '
            'stroke="#f8fafc" stroke-width="1.05" stroke-linejoin="round"/>'
            '<path d="M8 8V1.9M8 8l5.2 3.1M8 8l-5.2 3.1" fill="none" stroke="#cbd5e1" stroke-width="1"/>'
        )
    if key == "ar / vr":
        return (
            '<path d="M2.2 6.2c0-.9.7-1.6 1.6-1.6h8.4c.9 0 1.6.7 1.6 1.6v4.1c0 .9-.7 1.6-1.6 1.6H9.8l-1.3-1.8'
            'c-.3-.4-.8-.4-1.1 0L6.1 11.9H3.8c-.9 0-1.6-.7-1.6-1.6V6.2Z" fill="#c084fc" fill-opacity="0.25" '
            'stroke="#e879f9" stroke-width="1.1"/>'
            '<circle cx="5.2" cy="8" r="1" fill="#67e8f9"/><circle cx="10.8" cy="8" r="1" fill="#67e8f9"/>'
        )

    if key == "adobe xd":
        return _monogram("Xd", "#f472b6", "#fbcfe8", 7.1)
    if key == "photoshop":
        return _monogram("Ps", "#38bdf8", "#bae6fd", 7.1)
    if key == "figma":
        return (
            '<rect x="5" y="1.8" width="3" height="3.1" rx="1.5" fill="#f43f5e"/>'
            '<rect x="8" y="1.8" width="3" height="3.1" rx="1.5" fill="#fb923c"/>'
            '<rect x="5" y="4.9" width="3" height="3.1" rx="1.5" fill="#a855f7"/>'
            '<circle cx="9.5" cy="6.45" r="1.5" fill="#38bdf8"/>'
            '<path d="M5 9.5A1.5 1.5 0 0 1 6.5 8H8v1.6a1.5 1.5 0 1 1-3-.1Z" fill="#4ade80"/>'
        )

    if key == "vs code":
        return (
            '<path d="M11.6 2 5.4 8l6.2 6 2-.9V2.9l-2-.9ZM3 5.5l1.9 2.5L3 10.5l-1-.6V6.1l1-.6Z" '
            'fill="#38bdf8" fill-opacity="0.28" stroke="#38bdf8" stroke-width="1" stroke-linejoin="round"/>'
        )
    if key == "android studio":
        return (
            '<path d="M4.6 7.5h6.8v4.2a3.4 3.4 0 0 1-6.8 0V7.5Z" fill="#4ade80" fill-opacity="0.25" stroke="#4ade80" stroke-width="1"/>'
            '<path d="M5 6.4a3.1 3.1 0 0 1 6 0H5Z" fill="#4ade80"/>'
            '<path d="M5.7 3.6 4.7 2.2M10.3 3.6l1-1.4" stroke="#86efac" stroke-width="1" stroke-linecap="round"/>'
        )
    if key == "antigravity":
        return (
            '<circle cx="8" cy="8" r="5.6" fill="#22d3ee" fill-opacity="0.15" stroke="#67e8f9" stroke-width="1"/>'
            '<path d="M8 3.2 4.8 12.2M8 3.2l3.2 9M5.8 9.6h4.4" fill="none" stroke="#f0abfc" stroke-width="1.2" stroke-linecap="round"/>'
        )
    if key == "jupyter":
        return (
            '<ellipse cx="8" cy="8" rx="5.5" ry="2.6" fill="none" stroke="#fb923c" stroke-width="1.15" transform="rotate(-18 8 8)"/>'
            '<circle cx="4.2" cy="4.2" r="1.1" fill="#94a3b8"/>'
            '<circle cx="11.9" cy="12" r="1.25" fill="#fb923c"/>'
        )

    if key == "git":
        return (
            '<circle cx="5.2" cy="4.4" r="1.3" fill="#fb923c"/>'
            '<circle cx="5.2" cy="11.6" r="1.3" fill="#fb923c"/>'
            '<circle cx="11" cy="7.2" r="1.3" fill="#fdba74"/>'
            '<path d="M5.2 5.7v4.6M5.2 5.7c0 1.4 1.6 1.5 4.5 1.5" fill="none" stroke="#fb923c" stroke-width="1.2"/>'
        )
    if key == "github":
        return (
            '<path d="M8 1.8a6.2 6.2 0 0 0-2 12.1c.3.1.4-.1.4-.3v-1.1c-1.7.4-2.1-.7-2.1-.7-.3-.7-.7-.9-.7-.9'
            '-.6-.4 0-.4 0-.4.6 0 1 .7 1 .7.6 1 1.5.7 1.8.5.1-.4.2-.7.4-.9-1.4-.2-2.8-.7-2.8-3 0-.7.2-1.2.6-1.7'
            '-.1-.2-.3-.8.1-1.6 0 0 .5-.2 1.7.6a5.8 5.8 0 0 1 3.1 0c1.2-.8 1.7-.6 1.7-.6.4.8.2 1.4.1 1.6'
            '.4.5.6 1 .6 1.7 0 2.3-1.4 2.8-2.8 3 .2.2.4.6.4 1.2v1.8c0 .2.1.4.4.3A6.2 6.2 0 0 0 8 1.8Z" fill="#f1f5f9"/>'
        )

    if key == "vercel":
        return '<path d="M8 2.6 13.8 12.8H2.2L8 2.6Z" fill="#f8fafc"/>'
    if key == "netlify":
        return (
            '<path d="M8 1.8 14.2 8 8 14.2 1.8 8 8 1.8Z" fill="#2dd4bf" fill-opacity="0.24" stroke="#2dd4bf" stroke-width="1.1"/>'
            '<path d="M5 8h6M8 5v6" stroke="#99f6e4" stroke-width="1" stroke-linecap="round"/>'
        )
    if key == "render":
        return (
            '<circle cx="8" cy="8" r="5.3" fill="#4ade80" fill-opacity="0.18" stroke="#4ade80" stroke-width="1.1"/>'
            '<path d="M6.2 10.5V5.5h2.2a1.6 1.6 0 0 1 0 3.2H6.2m2.1 0 1.8 1.8" fill="none" stroke="#bbf7d0" stroke-width="1.15" stroke-linecap="round"/>'
        )
    if key == "heroku":
        return (
            '<rect x="3" y="2" width="10" height="12" rx="2" fill="#a855f7" fill-opacity="0.22" stroke="#c084fc" stroke-width="1.05"/>'
            '<path d="M5.8 11.4V4.6m0 4.1c1.6-.9 3.6-.8 4.4 0v2.7M9.6 5.2l.9-.7" fill="none" stroke="#e9d5ff" stroke-width="1.1" stroke-linecap="round"/>'
        )

    return f'<circle cx="8" cy="8" r="4" fill="{accent}" fill-opacity="0.35" stroke="{accent}" stroke-width="1.2"/>'


def get_social_icon(kind: str) -> str:
    """Return a crisp 22x22 pure vector social icon."""
    k = kind.lower()
    if k == "linkedin":
        return (
            '<rect x="1.5" y="1.5" width="19" height="19" rx="5.5" fill="#0ea5e9" fill-opacity="0.22" stroke="#38bdf8" stroke-width="1.2"/>'
            '<circle cx="7" cy="7" r="1.25" fill="#e0f2fe"/>'
            '<rect x="5.9" y="9.4" width="2.2" height="6.8" rx="0.8" fill="#e0f2fe"/>'
            '<path d="M10.2 9.4h2.1v1c.5-.7 1.3-1.2 2.4-1.2 1.8 0 2.9 1.1 2.9 3.2v3.8h-2.2v-3.4c0-1-.4-1.7-1.4-1.7'
            '-.9 0-1.6.6-1.6 1.7v3.4h-2.2V9.4Z" fill="#e0f2fe"/>'
        )
    if k == "instagram":
        return (
            '<rect x="2" y="2" width="18" height="18" rx="5.5" fill="#ec4899" fill-opacity="0.2" stroke="#f472b6" stroke-width="1.35"/>'
            '<circle cx="11" cy="11" r="3.9" fill="none" stroke="#fce7f3" stroke-width="1.45"/>'
            '<circle cx="15.7" cy="6.3" r="1.1" fill="#fbcfe8"/>'
        )
    # github
    return (
        '<path d="M11 2.1a8.9 8.9 0 0 0-2.8 17.3c.4.1.6-.2.6-.4v-1.5c-2.5.5-3-1.1-3-1.1-.4-1-1-1.3-1-1.3'
        '-.8-.5.1-.5.1-.5.9.1 1.4.9 1.4.9.8 1.4 2.1 1 2.6.8.1-.6.3-1 .6-1.2-2-.2-4.1-1-4.1-4.4 0-1 .3-1.8.9-2.4'
        '-.1-.2-.4-1.1.1-2.3 0 0 .8-.2 2.5.9a8.5 8.5 0 0 1 4.5 0c1.7-1.1 2.5-.9 2.5-.9.5 1.2.2 2.1.1 2.3'
        '.6.6.9 1.4.9 2.4 0 3.4-2.1 4.2-4.1 4.4.3.3.6.8.6 1.7v2.5c0 .2.2.5.6.4A8.9 8.9 0 0 0 11 2.1Z" fill="#f8fafc"/>'
    )
