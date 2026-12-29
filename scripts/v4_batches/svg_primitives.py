"""
Reusable high-craft cel-shaded SVG anatomical helpers for TradeSync PG v4.3+ sprites.

Provides consistent linework, expressive Pokémon-style eyes, cel-shading highlights/shadows,
and detailed fitted costume overlays so every generated creature shares one cohesive,
studio-grade art direction.
"""
from __future__ import annotations

from typing import List

OUTLINE = "#0f172a"


def cel_highlight(cx: float, cy: float, rx: float, ry: float, rot: float = -22.0, opacity: float = 0.28) -> str:
    """Soft top-left specular sheen ellipse for cel-shaded volume."""
    return (
        f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" '
        f'fill="#ffffff" opacity="{opacity:.2f}" transform="rotate({rot:.1f} {cx:.1f} {cy:.1f})"/>'
    )


def cel_shadow(d: str, opacity: float = 0.18) -> str:
    """Clean ambient shadow contour inside a body/head region."""
    return f'<path d="{d}" fill="#000000" opacity="{opacity:.2f}"/>'


def cute_eyes(
    lx: float,
    rx: float,
    y: float,
    r: float = 13.0,
    iris: str = "#0f172a",
    sclera: str = "#ffffff",
    blush: str = "",
) -> List[str]:
    """Expressive round/oval Pokémon eyes with sclera, iris, pupil, and dual catchlights."""
    out: List[str] = []
    for cx in (lx, rx):
        out += [
            f'<ellipse cx="{cx:.1f}" cy="{y:.1f}" rx="{r:.1f}" ry="{r * 1.15:.1f}" fill="{sclera}" stroke="{OUTLINE}" stroke-width="4.5"/>',
            f'<ellipse cx="{cx:.1f}" cy="{y + 1:.1f}" rx="{r * 0.68:.1f}" ry="{r * 0.82:.1f}" fill="{iris}"/>',
            f'<circle cx="{cx:.1f}" cy="{y + 1:.1f}" r="{r * 0.34:.1f}" fill="{OUTLINE}"/>',
            f'<circle cx="{cx - r * 0.32:.1f}" cy="{y - r * 0.36:.1f}" r="{max(2.8, r * 0.28):.1f}" fill="#ffffff"/>',
            f'<circle cx="{cx + r * 0.28:.1f}" cy="{y + r * 0.38:.1f}" r="{max(1.8, r * 0.15):.1f}" fill="#ffffff" opacity="0.88"/>',
        ]
    if blush:
        out += [
            f'<ellipse cx="{lx - r * 1.2:.1f}" cy="{y + r * 1.1:.1f}" rx="{r * 0.85:.1f}" ry="{r * 0.45:.1f}" fill="{blush}" opacity="0.48"/>',
            f'<ellipse cx="{rx + r * 1.2:.1f}" cy="{y + r * 1.1:.1f}" rx="{r * 0.85:.1f}" ry="{r * 0.45:.1f}" fill="{blush}" opacity="0.48"/>',
        ]
    return out


def fierce_eyes(
    lx: float,
    rx: float,
    y: float,
    w: float = 34.0,
    h: float = 20.0,
    iris: str = "#dc2626",
    sclera: str = "#fef08a",
) -> List[str]:
    """Sharp angled predator/dragon/legendary Pokémon eyes with fierce upper brow & glint."""
    hw = w / 2.0
    hh = h / 2.0
    return [
        f'<polygon points="{lx - hw:.1f},{y - hh:.1f} {lx + hw:.1f},{y - hh * 0.1:.1f} {lx + hw * 0.65:.1f},{y + hh:.1f} {lx - hw * 0.75:.1f},{y + hh * 0.7:.1f}" '
        f'fill="{sclera}" stroke="{OUTLINE}" stroke-width="4.5" stroke-linejoin="round"/>',
        f'<polygon points="{rx + hw:.1f},{y - hh:.1f} {rx - hw:.1f},{y - hh * 0.1:.1f} {rx - hw * 0.65:.1f},{y + hh:.1f} {rx + hw * 0.75:.1f},{y + hh * 0.7:.1f}" '
        f'fill="{sclera}" stroke="{OUTLINE}" stroke-width="4.5" stroke-linejoin="round"/>',
        f'<circle cx="{lx + 2:.1f}" cy="{y + 1:.1f}" r="{h * 0.36:.1f}" fill="{iris}"/>',
        f'<circle cx="{rx - 2:.1f}" cy="{y + 1:.1f}" r="{h * 0.36:.1f}" fill="{iris}"/>',
        f'<circle cx="{lx + 2:.1f}" cy="{y + 1:.1f}" r="{h * 0.17:.1f}" fill="{OUTLINE}"/>',
        f'<circle cx="{rx - 2:.1f}" cy="{y + 1:.1f}" r="{h * 0.17:.1f}" fill="{OUTLINE}"/>',
        f'<circle cx="{lx - 2:.1f}" cy="{y - 2:.1f}" r="{max(2.5, h * 0.15):.1f}" fill="#ffffff"/>',
        f'<circle cx="{rx - 6:.1f}" cy="{y - 2:.1f}" r="{max(2.5, h * 0.15):.1f}" fill="#ffffff"/>',
    ]


def dot_eyes(lx: float, rx: float, y: float, r: float = 8.0, color: str = OUTLINE) -> List[str]:
    """Charming bead eyes (Wooper, Clodsire, Quagsire, Ditto, Wooloo) with crisp specular dot."""
    return [
        f'<circle cx="{lx:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{color}"/>',
        f'<circle cx="{rx:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{color}"/>',
        f'<circle cx="{lx - r * 0.3:.1f}" cy="{y - r * 0.3:.1f}" r="{max(2.2, r * 0.32):.1f}" fill="#ffffff"/>',
        f'<circle cx="{rx - r * 0.3:.1f}" cy="{y - r * 0.3:.1f}" r="{max(2.2, r * 0.32):.1f}" fill="#ffffff"/>',
    ]


def winter_attire_overlay(
    hat_y: float = 132.0,
    hat_scale: float = 1.0,
    scarf_y: float | None = None,
    accent: str = "#dc2626",
    trim: str = "#16a34a",
) -> str:
    """
    Rich, festive cel-shaded Winter Attire costume overlay (knitted pom-pom holiday hat,
    holly leaf & berries, optional striped winter scarf + subtle snowflakes).
    """
    parts: List[str] = ['<g>']
    if scarf_y is not None:
        parts += [
            f'<path d="M188,{scarf_y:.1f} Q256,{scarf_y + 26:.1f} 324,{scarf_y:.1f} L330,{scarf_y + 26:.1f} Q256,{scarf_y + 50:.1f} 182,{scarf_y + 26:.1f} Z" '
            f'fill="{accent}" stroke="{OUTLINE}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M214,{scarf_y + 10:.1f} L218,{scarf_y + 34:.1f} M256,{scarf_y + 16:.1f} L256,{scarf_y + 40:.1f} M298,{scarf_y + 10:.1f} L294,{scarf_y + 34:.1f}" '
            f'stroke="#fef08a" stroke-width="5" stroke-linecap="round"/>',
            f'<path d="M286,{scarf_y + 26:.1f} L306,{scarf_y + 82:.1f} L276,{scarf_y + 86:.1f} L264,{scarf_y + 32:.1f} Z" '
            f'fill="{accent}" stroke="{OUTLINE}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<line x1="274" y1="{scarf_y + 72:.1f}" x2="302" y2="{scarf_y + 68:.1f}" stroke="{trim}" stroke-width="6"/>',
        ]
    # Fitted winter Santa / knit cap scaled cleanly around (256, hat_y)
    parts += [
        f'<g transform="translate(256 {hat_y:.1f}) scale({hat_scale:.2f}) translate(-256 -136)">',
        f'<path d="M186,136 C194,76 260,50 326,108 L302,138 Z" fill="{accent}" stroke="{OUTLINE}" stroke-width="7" stroke-linejoin="round"/>',
        f'<path d="M214,96 Q256,74 294,104" fill="none" stroke="#ffffff" stroke-width="5" opacity="0.32" stroke-linecap="round"/>',
        f'<rect x="178" y="124" width="150" height="26" rx="13" fill="#f8fafc" stroke="{OUTLINE}" stroke-width="6"/>',
        f'<circle cx="332" cy="112" r="16" fill="#f8fafc" stroke="{OUTLINE}" stroke-width="6"/>',
        # Holly leaves + twin red/gold berries on cap trim
        f'<ellipse cx="208" cy="128" rx="16" ry="8" transform="rotate(-26 208 128)" fill="{trim}" stroke="{OUTLINE}" stroke-width="4"/>',
        f'<ellipse cx="232" cy="128" rx="16" ry="8" transform="rotate(24 232 128)" fill="{trim}" stroke="{OUTLINE}" stroke-width="4"/>',
        f'<circle cx="220" cy="130" r="6.5" fill="#ef4444" stroke="{OUTLINE}" stroke-width="3"/>',
        f'<circle cx="228" cy="135" r="5" fill="#facc15" stroke="{OUTLINE}" stroke-width="2.5"/>',
        '</g>',
        # Subtle frost sparkles
        '<polygon points="116,130 120,140 130,144 120,148 116,158 112,148 102,144 112,140" fill="#bae6fd" opacity="0.82"/>',
        '<polygon points="396,120 399,128 407,131 399,134 396,142 393,134 385,131 393,128" fill="#e0f2fe" opacity="0.75"/>',
        '</g>',
    ]
    return "".join(parts)
