"""Original copyright-free stylized-geometric SVG portraits for all 57 trainer avatars in TradeSync PG."""
from __future__ import annotations
from typing import Dict, List, Tuple

S = "#0f172a"

# Format: slug -> (bg_aura, hair_or_hat, outfit_primary, accent, skin, headgear_kind)
TRAINER_AVATAR_SPECS: Dict[str, Tuple[str, str, str, str, str, str]] = {
    # Pokémon GO
    "blanche":      ("#162c45", "#bae6fd", "#1d4ed8", "#f8fafc", "#fde2cc", "glasses"),
    "candela":      ("#3d1c1c", "#7f1d1d", "#dc2626", "#facc15", "#e2a982", "spiky"),
    "spark":        ("#3a3014", "#facc15", "#1e293b", "#fde047", "#f5cfa8", "spiky"),
    "willow":       ("#1e3830", "#cbd5e1", "#f8fafc", "#38bdf8", "#f1c49f", "glasses"),
    "arlo":         ("#2b1c36", "#dc2626", "#1e293b", "#ef4444", "#f5cfa8", "visor"),
    "cliff":        ("#24242c", "#78350f", "#1e293b", "#dc2626", "#c68b59", "beard"),
    "sierra":       ("#2b1a3d", "#a855f7", "#1e293b", "#ec4899", "#f0c8a4", "wave"),
    # Protagonists
    "red":          ("#3d1c1c", "#dc2626", "#ef4444", "#f8fafc", "#f5cfa8", "cap"),
    "blue":         ("#162a45", "#9a5b32", "#2563eb", "#facc15", "#f5cfa8", "spiky"),
    "leaf":         ("#1c3820", "#9a5b32", "#22c55e", "#f8fafc", "#fde2cc", "sunhat"),
    "ash":          ("#182a45", "#1e293b", "#2563eb", "#dc2626", "#f0c49a", "cap"),
    "ethan":        ("#3a2c14", "#facc15", "#dc2626", "#1e293b", "#f5cfa8", "cap"),
    "lyra":         ("#3d2232", "#9a5b32", "#f8fafc", "#ef4444", "#fde2cc", "beret"),
    "silver":       ("#3d181c", "#dc2626", "#1e293b", "#ef4444", "#fde2cc", "wave"),
    "brendan":      ("#1c3824", "#f8fafc", "#dc2626", "#22c55e", "#f5cfa8", "bandana"),
    "may":          ("#3d1e24", "#9a5b32", "#ef4444", "#22c55e", "#fde2cc", "bandana"),
    "lucas":        ("#162a45", "#1e293b", "#2563eb", "#dc2626", "#f5cfa8", "beret"),
    "dawn":         ("#3d2232", "#1e3a8a", "#f8fafc", "#ec4899", "#fde2cc", "beanie"),
    "hilbert":      ("#162a45", "#78350f", "#2563eb", "#dc2626", "#f5cfa8", "cap"),
    "hilda":        ("#3d2230", "#9a5b32", "#ec4899", "#f8fafc", "#fde2cc", "cap"),
    "rosa":         ("#162e45", "#78350f", "#38bdf8", "#facc15", "#fde2cc", "buns"),
    "nate":         ("#162a45", "#78350f", "#2563eb", "#dc2626", "#f5cfa8", "visor"),
    "calem":        ("#162a45", "#1e293b", "#2563eb", "#dc2626", "#f5cfa8", "cap"),
    "serena":       ("#3d1e28", "#eab308", "#ec4899", "#1e293b", "#fde2cc", "sunhat"),
    "elio":         ("#162e45", "#1e293b", "#38bdf8", "#ef4444", "#f0c49a", "beanie"),
    "selene":       ("#3d2028", "#1e293b", "#f43f5e", "#facc15", "#f0c49a", "beanie"),
    "victor":       ("#3d1c22", "#78350f", "#dc2626", "#f8fafc", "#f5cfa8", "beanie"),
    "gloria":       ("#3d2030", "#78350f", "#f472b6", "#22c55e", "#fde2cc", "beret"),
    "florian":      ("#3d2216", "#78350f", "#f97316", "#facc15", "#f5cfa8", "cap"),
    "juliana":      ("#2b1e40", "#78350f", "#7e22ce", "#facc15", "#fde2cc", "cap"),
    "akari":        ("#3d1e24", "#1e293b", "#dc2626", "#f8fafc", "#fde2cc", "bandana"),
    "rei":          ("#162a45", "#1e293b", "#2563eb", "#f8fafc", "#f5cfa8", "bandana"),
    # Champions, Gym Leaders & Rivals
    "cynthia":      ("#24222c", "#facc15", "#1e293b", "#cbd5e1", "#fde2cc", "wave"),
    "steven":       ("#182d42", "#94a3b8", "#1e293b", "#38bdf8", "#fde2cc", "spiky"),
    "lance":        ("#3d181c", "#dc2626", "#1e293b", "#facc15", "#f5cfa8", "spiky"),
    "leon":         ("#2b1c40", "#7e22ce", "#dc2626", "#facc15", "#c68b59", "crown"),
    "n":            ("#1c3820", "#4ade80", "#f8fafc", "#1e293b", "#fde2cc", "cap"),
    "volo":         ("#383118", "#facc15", "#f8fafc", "#38bdf8", "#fde2cc", "wave"),
    "lillie":       ("#282c38", "#fef08a", "#f8fafc", "#bae6fd", "#fde2cc", "sunhat"),
    "marnie":       ("#291e34", "#1e293b", "#ec4899", "#f8fafc", "#fde2cc", "buns"),
    "nemona":       ("#1c3824", "#1e293b", "#f97316", "#4ade80", "#e2a982", "spiky"),
    "arven":        ("#362a1c", "#fde68a", "#dc2626", "#f8fafc", "#f5cfa8", "wave"),
    "penny":        ("#182845", "#dc2626", "#2563eb", "#f472b6", "#fde2cc", "glasses"),
    "misty":        ("#162e45", "#f97316", "#facc15", "#38bdf8", "#fde2cc", "spiky"),
    "brock":        ("#33261c", "#573b22", "#16a34a", "#f97316", "#c68b59", "spiky"),
    "sabrina":      ("#2b1c40", "#1e293b", "#dc2626", "#a855f7", "#fde2cc", "wave"),
    "giovanni":     ("#242228", "#451a03", "#1e293b", "#f97316", "#f0c49a", "suit"),
    # Professors & NPCs
    "oak":          ("#332c24", "#94a3b8", "#f8fafc", "#dc2626", "#f0c49a", "suit"),
    "kukui":        ("#16323d", "#1e293b", "#f8fafc", "#22c55e", "#d49a6a", "cap"),
    "sada":         ("#3d201c", "#78350f", "#f8fafc", "#dc2626", "#e2a982", "wave"),
    "turo":         ("#241e42", "#334155", "#f8fafc", "#a855f7", "#f0c49a", "beard"),
    "rocketgrunt":  ("#1e2026", "#1e293b", "#1e293b", "#dc2626", "#f5cfa8", "cap"),
    "rocketgruntf": ("#1e2026", "#1e293b", "#1e293b", "#dc2626", "#fde2cc", "cap"),
    "acetrainer":   ("#182a45", "#3b82f6", "#1e293b", "#38bdf8", "#f5cfa8", "spiky"),
    "acetrainerf":  ("#3d2032", "#ec4899", "#1e293b", "#f472b6", "#fde2cc", "wave"),
    "hexmaniac":    ("#2b1a40", "#7e22ce", "#1e293b", "#c084fc", "#f1e4f3", "wave"),
    "ballguy":      ("#3d1c1c", "#dc2626", "#f8fafc", "#1e293b", "#f8fafc", "pokeball"),
}


def render_trainer_svg(slug: str) -> str:
    bg, hair, outfit, acc, skin, kind = TRAINER_AVATAR_SPECS[slug]
    uid = f"tr_{slug}"
    parts: List[str] = []

    if kind == "pokeball":
        parts += [
            f'<ellipse cx="256" cy="368" rx="116" ry="76" fill="{outfit}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="212" r="102" fill="#f8fafc" stroke="{S}" stroke-width="10"/>',
            f'<path d="M154,212 A102,102 0 0,1 358,212 Z" fill="{hair}" stroke="{S}" stroke-width="8"/>',
            f'<line x1="154" y1="212" x2="358" y2="212" stroke="{S}" stroke-width="18"/>',
            f'<circle cx="256" cy="212" r="28" fill="#f8fafc" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="218" cy="176" r="10" fill="#fff"/><circle cx="294" cy="176" r="10" fill="#fff"/>',
        ]
    else:
        # Torso / trainer jacket + collar accent
        parts += [
            f'<path d="M126,436 C126,316 386,316 386,436 Z" fill="{outfit}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="212,332 256,396 300,332" fill="{acc}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
        ]
        # Back hair silhouette for wave/buns
        if kind == "wave":
            parts.append(f'<path d="M148,216 C136,316 176,368 256,368 C336,368 376,316 364,216 Z" fill="{hair}" stroke="{S}" stroke-width="9"/>')
        elif kind == "buns":
            parts.append(f'<circle cx="148" cy="196" r="42" fill="{hair}" stroke="{S}" stroke-width="9"/><circle cx="364" cy="196" r="42" fill="{hair}" stroke="{S}" stroke-width="9"/>')
        # Head
        parts += [
            f'<circle cx="256" cy="222" r="88" fill="{skin}" stroke="{S}" stroke-width="10"/>',
        ]
        # Hair / Hat style
        if kind == "cap":
            parts += [
                f'<path d="M162,202 C162,116 350,116 350,202 Z" fill="{hair}" stroke="{S}" stroke-width="9"/>',
                f'<path d="M148,198 Q256,174 378,204 Q256,216 148,198 Z" fill="{acc}" stroke="{S}" stroke-width="8"/>',
            ]
        elif kind == "sunhat":
            parts += [
                f'<ellipse cx="256" cy="184" rx="134" ry="26" fill="{acc}" stroke="{S}" stroke-width="9"/>',
                f'<path d="M174,184 C174,104 338,104 338,184 Z" fill="{acc}" stroke="{S}" stroke-width="9"/>',
            ]
        elif kind in ("beret", "beanie"):
            parts += [
                f'<path d="M158,206 C158,104 354,104 354,206 Z" fill="{acc}" stroke="{S}" stroke-width="9"/>',
                f'<circle cx="256" cy="108" r="18" fill="{hair}" stroke="{S}" stroke-width="6"/>',
            ]
        elif kind == "bandana":
            parts += [
                f'<path d="M164,202 C164,122 348,122 348,202 Z" fill="{hair}" stroke="{S}" stroke-width="9"/>',
                f'<rect x="164" y="172" width="184" height="32" rx="12" fill="{acc}" stroke="{S}" stroke-width="7"/>',
            ]
        elif kind == "crown":
            parts += [
                f'<path d="M164,202 C164,126 348,126 348,202 Z" fill="{hair}" stroke="{S}" stroke-width="9"/>',
                f'<polygon points="188,154 206,96 236,136 256,88 276,136 306,96 324,154" fill="{acc}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            ]
        elif kind == "spiky":
            parts += [
                f'<polygon points="164,212 146,142 196,158 222,96 256,142 290,96 316,158 366,142 348,212" fill="{hair}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            ]
        else:
            parts += [
                f'<path d="M164,206 C164,112 348,112 348,206 C306,182 206,182 164,206 Z" fill="{hair}" stroke="{S}" stroke-width="9"/>',
            ]

        # Eyes + optional glasses/visor/beard
        if slug == "brock":
            parts += [
                f'<path d="M206,232 Q222,224 238,232" fill="none" stroke="{S}" stroke-width="7" stroke-linecap="round"/>',
                f'<path d="M274,232 Q290,224 306,232" fill="none" stroke="{S}" stroke-width="7" stroke-linecap="round"/>',
            ]
        elif kind == "glasses":
            if slug == "penny":
                parts += [
                    f'<circle cx="220" cy="233" r="24" fill="#ffffff" stroke="{S}" stroke-width="6"/>',
                    f'<circle cx="292" cy="233" r="24" fill="#ffffff" stroke="{S}" stroke-width="6"/>',
                    f'<line x1="244" y1="233" x2="268" y2="233" stroke="{S}" stroke-width="6"/>',
                    f'<circle cx="220" cy="233" r="8" fill="{S}"/><circle cx="292" cy="233" r="8" fill="{S}"/>',
                ]
            else:
                parts += [
                    f'<rect x="194" y="216" width="52" height="34" rx="10" fill="#ffffff" stroke="{S}" stroke-width="6"/>',
                    f'<rect x="266" y="216" width="52" height="34" rx="10" fill="#ffffff" stroke="{S}" stroke-width="6"/>',
                    f'<line x1="246" y1="232" x2="266" y2="232" stroke="{S}" stroke-width="6"/>',
                    f'<circle cx="220" cy="233" r="8" fill="{S}"/><circle cx="292" cy="233" r="8" fill="{S}"/>',
                ]
        elif kind == "visor":
            parts += [
                f'<rect x="190" y="214" width="132" height="34" rx="14" fill="{acc}" stroke="{S}" stroke-width="7"/>',
            ]
        else:
            parts += [
                f'<circle cx="222" cy="232" r="11" fill="{S}"/><circle cx="290" cy="232" r="11" fill="{S}"/>',
                f'<circle cx="218" cy="228" r="4" fill="#fff"/><circle cx="286" cy="228" r="4" fill="#fff"/>',
            ]
        if kind == "beard":
            parts.append(f'<path d="M196,268 Q256,326 316,268 L296,304 Q256,332 216,304 Z" fill="{hair}" stroke="{S}" stroke-width="6"/>')
        else:
            parts.append(f'<path d="M234,274 Q256,292 278,274" fill="none" stroke="{S}" stroke-width="7" stroke-linecap="round"/>')

        # Character-distinct signature details (emblems, ornaments, accessories, hair locks)
        if slug == "ash":
            parts += [
                f'<path d="M188,248 L202,254 L190,260" fill="none" stroke="{S}" stroke-width="4" stroke-linecap="round"/>',
                f'<path d="M324,248 L310,254 L322,260" fill="none" stroke="{S}" stroke-width="4" stroke-linecap="round"/>',
                '<path d="M236,154 A22,22 0 0,1 276,154" fill="none" stroke="#22c55e" stroke-width="8" stroke-linecap="round"/>',
            ]
        elif slug == "red":
            parts.append('<path d="M226,156 A30,20 0 0,1 286,156 Z" fill="#f8fafc" stroke="#0f172a" stroke-width="5"/>')
        elif slug in ("rocketgrunt", "rocketgruntf", "giovanni"):
            parts.append('<text x="256" y="408" text-anchor="middle" font-family="sans-serif" font-weight="900" font-size="48" fill="#dc2626">R</text>')
            if slug == "rocketgruntf":
                parts.append(f'<path d="M168,256 Q142,306 164,344 M344,256 Q370,306 348,344" fill="none" stroke="{hair}" stroke-width="18" stroke-linecap="round"/>')
        elif slug == "cynthia":
            parts += [
                f'<circle cx="174" cy="176" r="18" fill="#1e293b" stroke="{S}" stroke-width="5"/><circle cx="174" cy="176" r="8" fill="#facc15"/>',
                f'<circle cx="338" cy="176" r="18" fill="#1e293b" stroke="{S}" stroke-width="5"/><circle cx="338" cy="176" r="8" fill="#facc15"/>',
            ]
        elif slug == "lance":
            parts += [
                f'<polygon points="122,356 176,274 206,348" fill="{outfit}" stroke="{S}" stroke-width="8"/><polygon points="390,356 336,274 306,348" fill="{outfit}" stroke="{S}" stroke-width="8"/>',
            ]
        elif slug == "misty":
            parts.append(f'<polygon points="174,174 102,146 132,224" fill="{hair}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>')
        elif slug == "nemona":
            parts.append('<path d="M292,148 Q336,204 322,276" fill="none" stroke="#4ade80" stroke-width="14" stroke-linecap="round"/>')
        elif slug == "steven":
            parts.append('<polygon points="256,348 274,368 256,388 238,368" fill="#38bdf8" stroke="#0f172a" stroke-width="5"/>')
        elif slug == "spark":
            parts.append('<polygon points="256,338 242,368 258,368 248,398 274,360 258,360" fill="#facc15" stroke="#0f172a" stroke-width="4"/>')
        elif slug == "candela":
            parts.append('<path d="M256,342 C240,362 242,386 256,396 C270,386 272,362 256,342 Z" fill="#facc15" stroke="#0f172a" stroke-width="4"/>')
        elif slug == "blanche":
            parts.append('<polygon points="256,338 272,368 256,398 240,368" fill="#38bdf8" stroke="#0f172a" stroke-width="4"/>')
        elif slug == "willow":
            parts.append('<circle cx="256" cy="368" r="18" fill="#38bdf8" stroke="#0f172a" stroke-width="5"/><circle cx="256" cy="368" r="7" fill="#fff"/>')
        elif slug == "oak":
            parts.append('<rect x="242" y="344" width="28" height="58" rx="8" fill="#dc2626" stroke="#0f172a" stroke-width="5"/>')
        elif slug == "sada":
            parts.append('<polygon points="222,346 234,376 246,346" fill="#f8fafc" stroke="#0f172a" stroke-width="4"/><polygon points="266,346 278,376 290,346" fill="#f8fafc" stroke="#0f172a" stroke-width="4"/>')
        elif slug == "turo":
            parts.append('<rect x="206" y="348" width="100" height="14" rx="7" fill="#a855f7" stroke="#0f172a" stroke-width="4"/>')
        elif slug == "n":
            parts.append('<rect x="336" y="336" width="32" height="32" rx="6" fill="#38bdf8" stroke="#0f172a" stroke-width="5"/>')
        elif slug == "volo":
            parts.append(f'<path d="M256,124 Q332,96 346,162" fill="none" stroke="{hair}" stroke-width="18" stroke-linecap="round"/>')
        elif slug == "lillie":
            parts.append('<path d="M188,184 Q256,164 324,184" fill="none" stroke="#38bdf8" stroke-width="10"/>')
        elif slug == "serena":
            parts.append('<rect x="196" y="138" width="120" height="22" rx="8" fill="#1e293b"/>')
        elif slug == "marnie":
            parts.append('<polygon points="154,162 178,196 142,212" fill="#ec4899" stroke="#0f172a" stroke-width="5"/><polygon points="358,162 334,196 370,212" fill="#ec4899" stroke="#0f172a" stroke-width="5"/>')
        elif slug == "hexmaniac":
            parts.append('<circle cx="222" cy="232" r="20" fill="none" stroke="#c084fc" stroke-width="4"/><circle cx="290" cy="232" r="20" fill="none" stroke="#c084fc" stroke-width="4"/>')
        elif slug == "kukui":
            parts.append('<path d="M196,216 L246,216 L236,246 L206,246 Z M266,216 L316,216 L306,246 L276,246 Z" fill="#1e293b"/>')

    body = "\n    ".join(parts)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512" '
        f'role="img" aria-label="Trainer {slug}">\n'
        f'  <defs>\n'
        f'    <radialGradient id="{uid}_bg" cx="50%" cy="42%" r="55%">\n'
        f'      <stop offset="0%" stop-color="{bg}" stop-opacity="0.95"/>\n'
        f'      <stop offset="100%" stop-color="{bg}" stop-opacity="0.0"/>\n'
        f'    </radialGradient>\n'
        f'  </defs>\n'
        f'  <circle cx="256" cy="256" r="228" fill="url(#{uid}_bg)"/>\n'
        f'  <g>\n    {body}\n  </g>\n'
        f'</svg>\n'
    )
