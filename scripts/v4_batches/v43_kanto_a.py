"""
High-craft v4.3 cel-shaded SVG upgrades for Kanto A failing species (#001–#075, 45 species):
  #004 Charmander, #007 Squirtle, #008 Wartortle, #009 Blastoise,
  #010 Caterpie, #011 Metapod, #013 Weedle, #014 Kakuna, #015 Beedrill,
  #017 Pidgeotto, #021 Spearow, #022 Fearow, #023 Ekans, #024 Arbok,
  #027 Sandshrew, #028 Sandslash, #031 Nidoqueen, #032 Nidoran♂, #033 Nidorino,
  #040 Wigglytuff, #043 Oddish, #044 Gloom, #045 Vileplume, #046 Paras, #047 Parasect,
  #048 Venonat, #049 Venomoth, #050 Diglett, #051 Dugtrio, #054 Psyduck, #055 Golduck,
  #059 Arcanine, #060 Poliwag, #061 Poliwhirl, #062 Poliwrath, #063 Abra, #064 Kadabra,
  #066 Machop, #069 Bellsprout, #070 Weepinbell, #071 Victreebel,
  #072 Tentacool, #073 Tentacruel, #074 Geodude, #075 Graveler.

Every species strictly follows SVG_QUALITY_RULES.md:
  - >= 14 anatomical SVG primitives (>= 4 curved <path>/<polygon> contours)
  - Cel-shaded anime-chibi style with OUTLINE="#0f172a" stroke hierarchy
  - cel_highlight() + cel_shadow() + expressive species-accurate eyes
  - Verified canonical Normal & Shiny 5-tuples with curated=True
"""
from __future__ import annotations

from typing import Dict, List
from v4_batches.svg_primitives import (
    OUTLINE,
    cel_highlight,
    cel_shadow,
    cute_eyes,
    dot_eyes,
    fierce_eyes,
)

# Verified authentic Normal & Shiny palette overrides (bg, c1, c2, c3, eye)
V43_PALETTE_OVERRIDES_KANTO_A: Dict[int, dict] = {
    4:  {"curated": True, "np": ("#3b2216", "#f97316", "#fde68a", "#ef4444", "#0284c7"), "sp": ("#3a3016", "#facc15", "#fef9c3", "#f97316", "#0284c7")},
    7:  {"curated": True, "np": ("#152f3f", "#60a5fa", "#b45309", "#fef3c7", "#9a3412"), "sp": ("#183638", "#67e8f9", "#16a34a", "#fef3c7", "#9a3412")},
    8:  {"curated": True, "np": ("#1b2847", "#5b7cfa", "#92400e", "#e0e7ff", "#9a3412"), "sp": ("#2b1e44", "#9333ea", "#15803d", "#dcfce7", "#9a3412")},
    9:  {"curated": True, "np": ("#162845", "#2563eb", "#92400e", "#cbd5e1", "#fef3c7"), "sp": ("#2b1c45", "#7e22ce", "#15803d", "#e2e8f0", "#fef3c7")},
    10: {"curated": True, "np": ("#1d3820", "#4ade80", "#fef08a", "#ef4444", "#1e293b"), "sp": ("#3b3216", "#facc15", "#fef9c3", "#f97316", "#1e293b")},
    11: {"curated": True, "np": ("#1c3a23", "#22c55e", "#15803d", "#86efac", "#f8fafc"), "sp": ("#3b2216", "#ea580c", "#9a3412", "#fdba74", "#fef9c3")},
    13: {"curated": True, "np": ("#382819", "#d98a3c", "#fde68a", "#f472b6", "#f8fafc"), "sp": ("#3b3519", "#eab308", "#fef9c3", "#fb7185", "#f8fafc")},
    14: {"curated": True, "np": ("#3a2f16", "#eab308", "#a16207", "#334155", "#f8fafc"), "sp": ("#1e3a24", "#4ade80", "#166534", "#1e293b", "#fef08a")},
    15: {"curated": True, "np": ("#382e14", "#facc15", "#1e293b", "#bae6fd", "#ef4444"), "sp": ("#1f3a23", "#84cc16", "#1e293b", "#dcfce7", "#0284c7")},
    17: {"curated": True, "np": ("#36261c", "#b87943", "#fef3c7", "#ef4444", "#f59e0b"), "sp": ("#3a3118", "#d9b648", "#fef9c3", "#f59e0b", "#fbbf24")},
    21: {"curated": True, "np": ("#38221c", "#9a5b32", "#e11d48", "#fef3c7", "#f59e0b"), "sp": ("#353016", "#b89c32", "#eab308", "#fef9c3", "#f59e0b")},
    22: {"curated": True, "np": ("#382419", "#8c522b", "#dc2626", "#fde68a", "#f59e0b"), "sp": ("#333318", "#9ea63a", "#d97706", "#fef08a", "#f59e0b")},
    23: {"curated": True, "np": ("#2e1c3b", "#9333ea", "#facc15", "#6b21a8", "#fde047"), "sp": ("#25361b", "#65a30d", "#fde047", "#3f6212", "#f59e0b")},
    24: {"curated": True, "np": ("#2b1a3d", "#7e22ce", "#ef4444", "#facc15", "#fef08a"), "sp": ("#383016", "#ca8a04", "#dc2626", "#fde047", "#38bdf8")},
    27: {"curated": True, "np": ("#3a3118", "#e6c453", "#fef3c7", "#b45309", "#1e293b"), "sp": ("#1f3822", "#65c466", "#ecfccb", "#3f6212", "#1e293b")},
    28: {"curated": True, "np": ("#3a2d16", "#e6c453", "#9a4a1c", "#fef3c7", "#1e293b"), "sp": ("#3a1d1c", "#d4b457", "#b91c1c", "#fef3c7", "#1e293b")},
    31: {"curated": True, "np": ("#172c42", "#2563eb", "#fef3c7", "#1d4ed8", "#dc2626"), "sp": ("#1c3825", "#4ade80", "#f472b6", "#15803d", "#dc2626")},
    32: {"curated": True, "np": ("#331d3d", "#a855f7", "#14b8a6", "#7e22ce", "#dc2626"), "sp": ("#1a3240", "#38bdf8", "#0d9488", "#1d4ed8", "#dc2626")},
    33: {"curated": True, "np": ("#301b3d", "#9333ea", "#0d9488", "#6b21a8", "#dc2626"), "sp": ("#183042", "#0ea5e9", "#0f766e", "#1d4ed8", "#dc2626")},
    40: {"curated": True, "np": ("#3b2234", "#f472b6", "#fce7f3", "#0284c7", "#38bdf8"), "sp": ("#2f203d", "#e879f9", "#fae8ff", "#16a34a", "#4ade80")},
    43: {"curated": True, "np": ("#1b2b3d", "#2563eb", "#22c55e", "#15803d", "#ef4444"), "sp": ("#1f3822", "#4ade80", "#16a34a", "#86efac", "#ef4444")},
    44: {"curated": True, "np": ("#1e293d", "#3b5998", "#b91c1c", "#f97316", "#facc15"), "sp": ("#273820", "#65a30d", "#ca8a04", "#fde047", "#fb923c")},
    45: {"curated": True, "np": ("#242440", "#3730a3", "#dc2626", "#fef3c7", "#f59e0b"), "sp": ("#253820", "#65a30d", "#ea580c", "#fde047", "#facc15")},
    46: {"curated": True, "np": ("#3b2516", "#f97316", "#dc2626", "#fde047", "#fef3c7"), "sp": ("#3b1c18", "#dc2626", "#f59e0b", "#fef08a", "#fef3c7")},
    47: {"curated": True, "np": ("#3d2116", "#ea580c", "#dc2626", "#fde047", "#f8fafc"), "sp": ("#3b1c18", "#c2410c", "#eab308", "#fef9c3", "#f8fafc")},
    48: {"curated": True, "np": ("#2a1d3d", "#6b21a8", "#dc2626", "#e9d5ff", "#f8fafc"), "sp": ("#241e42", "#581c87", "#38bdf8", "#bae6fd", "#f8fafc")},
    49: {"curated": True, "np": ("#2e2040", "#c084fc", "#7e22ce", "#581c87", "#60a5fa"), "sp": ("#1b2a47", "#38bdf8", "#0284c7", "#1e3a8a", "#fde047")},
    50: {"curated": True, "np": ("#332519", "#9a5b32", "#f472b6", "#78350f", "#d97706"), "sp": ("#262238", "#8c5432", "#38bdf8", "#573b22", "#94a3b8")},
    51: {"curated": True, "np": ("#332519", "#9a5b32", "#f472b6", "#78350f", "#d97706"), "sp": ("#24243b", "#8c5432", "#38bdf8", "#573b22", "#94a3b8")},
    54: {"curated": True, "np": ("#3a3114", "#facc15", "#fef3c7", "#1e293b", "#0f172a"), "sp": ("#152f3f", "#38bdf8", "#fef3c7", "#1e293b", "#0f172a")},
    55: {"curated": True, "np": ("#162a42", "#2563eb", "#93c5fd", "#ef4444", "#fef08a"), "sp": ("#152545", "#1d4ed8", "#f472b6", "#f43f5e", "#fde047")},
    59: {"curated": True, "np": ("#3d2314", "#ea580c", "#fef3c7", "#1e293b", "#f59e0b"), "sp": ("#3a2f14", "#eab308", "#fefce8", "#1e293b", "#facc15")},
    60: {"curated": True, "np": ("#172a45", "#3b82f6", "#f8fafc", "#f472b6", "#bae6fd"), "sp": ("#183245", "#7dd3fc", "#f8fafc", "#f9a8d4", "#cffafe")},
    61: {"curated": True, "np": ("#162845", "#2563eb", "#f8fafc", "#1e293b", "#93c5fd"), "sp": ("#183045", "#38bdf8", "#f8fafc", "#1e293b", "#bae6fd")},
    62: {"curated": True, "np": ("#142442", "#1d4ed8", "#f8fafc", "#1e293b", "#60a5fa"), "sp": ("#1c3822", "#22c55e", "#f8fafc", "#1e293b", "#86efac")},
    63: {"curated": True, "np": ("#3a3216", "#facc15", "#92400e", "#fef08a", "#1e293b"), "sp": ("#38331e", "#fef08a", "#78350f", "#fef9c3", "#1e293b")},
    64: {"curated": True, "np": ("#3a2e14", "#eab308", "#92400e", "#dc2626", "#cbd5e1"), "sp": ("#382c26", "#fde047", "#a855f7", "#ef4444", "#e2e8f0")},
    66: {"curated": True, "np": ("#212b38", "#7c93ad", "#fde68a", "#526982", "#dc2626"), "sp": ("#29331c", "#7ea844", "#fde68a", "#4d7c0f", "#dc2626")},
    69: {"curated": True, "np": ("#26381c", "#facc15", "#22c55e", "#f472b6", "#854d0e"), "sp": ("#333819", "#fde047", "#a3e635", "#fb7185", "#713f12")},
    70: {"curated": True, "np": ("#28381c", "#eab308", "#22c55e", "#f472b6", "#1e293b"), "sp": ("#2e3819", "#d9e84c", "#4ade80", "#fb7185", "#1e293b")},
    71: {"curated": True, "np": ("#25381b", "#eab308", "#16a34a", "#f43f5e", "#b45309"), "sp": ("#1e382e", "#d9e84c", "#14b8a6", "#38bdf8", "#a16207")},
    72: {"curated": True, "np": ("#162d42", "#38bdf8", "#dc2626", "#1e3a8a", "#fef08a"), "sp": ("#232342", "#818cf8", "#22c55e", "#312e81", "#fef08a")},
    73: {"curated": True, "np": ("#162a42", "#0ea5e9", "#dc2626", "#1e3a8a", "#fef08a"), "sp": ("#1b2e42", "#6366f1", "#22c55e", "#312e81", "#fde047")},
    74: {"curated": True, "np": ("#2e2922", "#a8a29e", "#78716c", "#d6d3d1", "#1e293b"), "sp": ("#3a3016", "#eab308", "#a16207", "#fde047", "#1e293b")},
    75: {"curated": True, "np": ("#2b2722", "#948d84", "#57534e", "#d6d3d1", "#1e293b"), "sp": ("#3d2416", "#ea580c", "#9a3412", "#fdba74", "#1e293b")},
}


def build_v43_kanto_a_body(dex: int, c1: str, c2: str, c3: str, eye: str) -> List[str] | None:
    S = OUTLINE
    s: List[str] = []

    if dex == 4:  # Charmander: upright salamander with expressive snout, arms, clawed feet & blazing tail flame
        s += [
            # Curving tail with cream underside & bright layered flame
            f'<path d="M294,358 C358,364 402,324 408,266 C410,252 392,252 384,274 C374,308 342,328 298,326 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M312,350 C354,352 384,324 394,284 C382,312 350,336 310,338 Z" fill="{c2}"/>',
            f'<path d="M402,268 C374,238 384,186 414,162 C422,190 448,214 438,252 C432,272 414,278 402,268 Z" '
            f'fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M406,260 C392,240 400,208 416,196 C424,214 434,234 424,256 Z" fill="#facc15"/>',
            f'<ellipse cx="412" cy="246" rx="7" ry="11" fill="#fef9c3"/>',
            # Sturdy hind legs with tiny white claws
            f'<path d="M180,342 C164,368 168,402 204,406 L224,406 C230,388 226,356 210,340 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M312,342 C328,368 324,402 288,406 L268,406 C262,388 266,356 282,340 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="178,402 186,390 194,404" fill="#ffffff" stroke="{S}" stroke-width="3.5"/>',
            f'<polygon points="196,404 204,392 212,404" fill="#ffffff" stroke="{S}" stroke-width="3.5"/>',
            f'<polygon points="280,404 288,392 296,404" fill="#ffffff" stroke="{S}" stroke-width="3.5"/>',
            f'<polygon points="298,402 306,390 314,404" fill="#ffffff" stroke="{S}" stroke-width="3.5"/>',
            # Sculpted pear-shaped body & cream belly
            f'<path d="M192,248 C176,294 176,368 246,386 C316,368 316,294 300,248 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M210,264 C198,306 206,364 246,378 C286,364 294,306 282,264 Q246,274 210,264 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="5"/>',
            cel_shadow("M296,258 C312,302 306,360 250,382 C280,362 294,316 288,262 Z", 0.17),
            # Expressive raised chibi arms
            f'<path d="M192,268 C160,262 146,282 158,302 C170,312 192,306 204,292 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M300,268 C332,262 346,282 334,302 C322,312 300,306 288,292 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Charmander sculpted head with rounded brow & slight muzzle
            f'<path d="M180,194 C180,136 218,118 248,118 C286,118 316,144 316,194 C316,238 286,260 248,260 C206,260 180,236 180,194 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_highlight(224, 146, 26, 12, -24, 0.30),
            cel_shadow("M312,182 C314,226 286,256 248,258 C278,248 300,224 304,184 Z", 0.16),
            *cute_eyes(220, 276, 190, r=14, iris=eye, sclera="#ffffff"),
            # Cheerful smile with tiny fangs & nostrils
            f'<circle cx="238" cy="212" r="2.5" fill="{S}"/><circle cx="258" cy="212" r="2.5" fill="{S}"/>',
            f'<path d="M218,226 Q248,246 278,226" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
            f'<polygon points="228,230 233,238 238,231" fill="#ffffff"/>',
            f'<polygon points="258,231 263,238 268,230" fill="#ffffff"/>',
        ]
        return s

    if dex == 7:  # Squirtle: lively turtle with spiral tail, hexagonal brown/green shell, cream belly & expressive face
        s += [
            # Iconic big curling squirrel-tail with inner spiral line
            f'<path d="M312,338 C374,344 418,302 414,252 C410,208 366,196 342,226 C326,246 338,278 362,276 C378,274 378,252 364,252" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round" stroke-linecap="round"/>',
            f'<path d="M358,236 C374,230 390,248 382,268 C372,286 344,284 340,264" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
            # Thick rounded back shell with white rim & hexagonal tile lines
            f'<path d="M168,246 C148,288 158,360 202,380 L294,380 C338,360 348,288 328,246 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M178,266 L194,296 L180,336 M318,266 L302,296 L316,336" fill="none" stroke="{S}" stroke-width="4.5" opacity="0.45"/>',
            # Sturdy feet
            f'<path d="M188,366 C174,388 182,408 214,408 L234,408 C238,390 234,370 218,364 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M308,366 C322,388 314,408 282,408 L262,408 C258,390 262,370 278,364 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # White shell rim + cream segmented plastron belly
            f'<ellipse cx="248" cy="316" rx="74" ry="74" fill="#ffffff" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="248" cy="318" rx="60" ry="62" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            f'<path d="M248,260 L248,378 M194,300 Q248,312 302,300 M196,340 Q248,350 300,340" '
            f'fill="none" stroke="{S}" stroke-width="4" opacity="0.55"/>',
            cel_shadow("M308,286 C318,332 292,374 248,382 C280,370 300,338 302,290 Z", 0.16),
            # Cute chubby blue arms
            f'<path d="M182,272 C146,262 134,284 152,306 C168,318 192,310 198,294 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M314,272 C350,262 362,284 344,306 C328,318 304,310 298,294 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Smooth domed turtle head + joyful smile
            f'<path d="M178,196 C178,136 212,120 248,120 C284,120 318,136 318,196 C318,242 288,264 248,264 C208,264 178,242 178,196 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8"/>',
            cel_highlight(222, 148, 28, 13, -20, 0.32),
            cel_shadow("M314,186 C316,230 286,260 248,262 C280,252 302,226 306,188 Z", 0.16),
            *cute_eyes(218, 278, 194, r=14.5, iris=eye, sclera="#ffffff"),
            f'<path d="M214,228 Q248,252 282,228 Q266,246 248,246 Q230,246 214,228 Z" fill="#f43f5e" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<path d="M214,228 Q248,244 282,228" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 8:  # Wartortle: determined indigo turtle with feathery wing-ears, billowing foamy tail & armored plastron
        s += [
            # Flowing feathery wave tail with spiral foam tips
            f'<path d="M308,354 C374,364 428,314 422,250 C416,196 368,180 340,214 C320,238 338,274 364,268 '
            f'C386,264 384,234 366,232 C352,232 346,248 354,256" '
            f'fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round" stroke-linecap="round"/>',
            f'<path d="M342,318 Q384,306 398,266 M336,336 Q372,334 394,306" fill="none" stroke="{c1}" stroke-width="5" opacity="0.55" stroke-linecap="round"/>',
            # Shell back + white collar rim
            f'<path d="M160,244 C142,292 156,364 202,384 L296,384 C342,364 356,292 338,244 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Feet with 3 sharp claws each
            f'<path d="M184,366 C172,390 180,410 216,410 L234,410 C238,390 232,370 216,364 Z" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M312,366 C324,390 316,410 280,410 L262,410 C258,390 264,370 280,364 Z" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="184,408 192,394 200,408" fill="#ffffff" stroke="{S}" stroke-width="3.5"/>',
            f'<polygon points="296,408 304,394 312,408" fill="#ffffff" stroke="{S}" stroke-width="3.5"/>',
            # White shell rim + cream segmented plastron
            f'<ellipse cx="248" cy="318" rx="76" ry="74" fill="#ffffff" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="248" cy="320" rx="62" ry="62" fill="#fef3c7" stroke="{S}" stroke-width="5.5"/>',
            f'<path d="M248,262 L248,380 M192,302 Q248,314 304,302 M194,342 Q248,354 302,342" fill="none" stroke="{S}" stroke-width="4" opacity="0.55"/>',
            # Muscular arms with claws
            f'<path d="M180,268 C142,256 128,284 148,308 C166,320 190,312 198,292 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M316,268 C354,256 368,284 348,308 C330,320 306,312 298,292 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Signature feathery wing-like ears!
            f'<path d="M188,168 C154,132 118,128 112,158 C128,166 138,176 124,186 C144,198 168,200 188,194 Z" '
            f'fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M308,168 C342,132 378,128 384,158 C368,166 358,176 372,186 C352,198 328,200 308,194 Z" '
            f'fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Head + confident fierce eyes + slight toothy smirk
            f'<path d="M180,192 C180,136 212,118 248,118 C284,118 316,136 316,192 C316,238 286,262 248,262 C210,262 180,238 180,192 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8"/>',
            cel_highlight(222, 146, 24, 11, -22, 0.28),
            cel_shadow("M312,182 C314,228 284,258 248,260 C278,250 300,224 304,184 Z", 0.18),
            *fierce_eyes(218, 278, 194, w=32, h=18, iris=eye, sclera="#ffffff"),
            f'<path d="M218,230 Q248,244 278,230" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
            f'<polygon points="228,233 234,244 240,235" fill="#ffffff" stroke="{S}" stroke-width="3"/>',
            f'<polygon points="256,235 262,244 268,233" fill="#ffffff" stroke="{S}" stroke-width="3"/>',
        ]
        return s

    if dex == 9:  # Blastoise: titanic armored turtle with dual steel shoulder hydro-cannons, heavy limbs & fierce jaw
        s += [
            # Twin angled metallic water cannons rising from the upper shell!
            f'<path d="M150,184 L120,106 L166,94 L196,172 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="143" cy="100" rx="24" ry="12" transform="rotate(-16 143 100)" fill="#1e293b" stroke="{S}" stroke-width="6"/>',
            f'<path d="M362,184 L392,106 L346,94 L316,172 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="369" cy="100" rx="24" ry="12" transform="rotate(16 369 100)" fill="#1e293b" stroke="{S}" stroke-width="6"/>',
            f'<line x1="138" y1="126" x2="176" y2="116" stroke="#ffffff" stroke-width="5" opacity="0.5"/>',
            f'<line x1="336" y1="116" x2="374" y2="126" stroke="#ffffff" stroke-width="5" opacity="0.5"/>',
            # Massive dark-armored dome shell + stubby tail
            f'<path d="M126,256 C122,182 178,144 256,144 C334,144 390,182 386,256 C384,332 346,386 256,392 C166,386 128,332 126,256 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # White shell rim
            f'<path d="M148,266 C148,198 194,166 256,166 C318,166 364,198 364,266 C364,334 326,384 256,388 C186,384 148,334 148,266 Z" '
            f'fill="#ffffff" stroke="{S}" stroke-width="7"/>',
            # Heavy tree-trunk legs with 3 bold white claws
            f'<path d="M158,348 C144,378 152,414 196,416 L224,414 C230,390 226,358 206,348 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M354,348 C368,378 360,414 316,416 L288,414 C282,390 286,358 306,348 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="158,414 168,396 178,414" fill="#ffffff" stroke="{S}" stroke-width="4"/>',
            f'<polygon points="182,416 192,398 202,416" fill="#ffffff" stroke="{S}" stroke-width="4"/>',
            f'<polygon points="310,416 320,398 330,416" fill="#ffffff" stroke="{S}" stroke-width="4"/>',
            f'<polygon points="334,414 344,396 354,414" fill="#ffffff" stroke="{S}" stroke-width="4"/>',
            # Armored cream plastron belly
            f'<path d="M174,256 C168,318 196,378 256,382 C316,378 344,318 338,256 Z" fill="{eye}" stroke="{S}" stroke-width="6.5"/>',
            f'<path d="M256,258 L256,380 M180,298 Q256,312 332,298 M188,340 Q256,352 324,340" fill="none" stroke="{S}" stroke-width="4.5" opacity="0.55"/>',
            cel_shadow("M334,264 C342,320 314,374 256,382 C296,368 322,330 326,266 Z", 0.18),
            # Massive blue arms with clenched claws
            f'<path d="M174,242 C120,236 96,274 114,312 C130,334 166,326 184,296 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M338,242 C392,236 416,274 398,312 C382,334 346,326 328,296 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Triangular pointed ears + broad armored Blastoise head & lower cream jaw
            f'<polygon points="200,158 184,118 228,140" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="312,158 328,118 284,140" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M188,188 C188,142 218,128 256,128 C294,128 324,142 324,188 C324,234 294,256 256,256 C218,256 188,234 188,188 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M204,226 Q256,258 308,226 Q292,258 256,262 Q220,258 204,226 Z" fill="{eye}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            cel_highlight(232, 152, 24, 10, -18, 0.28),
            *fierce_eyes(224, 288, 192, w=32, h=17, iris="#9a3412", sclera="#ffffff"),
            f'<path d="M214,224 Q256,238 298,224" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
        ]
        return s

    if dex == 10:  # Caterpie: curling segmented caterpillar with bright red Y-osmeterium, yellow ring spots & glossy eyes
        s += [
            # Curving segmented body from tail horn forward!
            f'<path d="M352,324 L394,296 L364,348 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M324,308 C354,302 374,334 358,360 C342,380 308,382 290,362 C272,388 228,396 200,378 '
            f'C168,364 156,326 172,288 C186,254 226,246 254,264 C284,268 310,288 324,308 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Soft yellow segmented underside
            f'<path d="M180,350 C206,384 268,388 302,364 C326,374 354,364 358,348 C332,358 292,354 264,344 C228,348 196,342 180,350 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="5"/>',
            # Segment crease arcs + iconic yellow oval side spots + tiny suction feet
            f'<path d="M238,274 Q230,322 246,368 M288,288 Q280,328 294,362 M332,312 Q326,338 336,358" fill="none" stroke="{S}" stroke-width="5" opacity="0.55" stroke-linecap="round"/>',
            f'<circle cx="264" cy="316" r="14" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="312" cy="332" r="12" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<ellipse cx="204" cy="382" rx="14" ry="10" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            f'<ellipse cx="248" cy="388" rx="14" ry="10" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            f'<ellipse cx="294" cy="384" rx="13" ry="9" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            # Iconic bright red/orange Y-shaped osmeterium antenna on top of head!
            f'<path d="M206,154 L206,120 M206,122 L166,86 M206,122 L246,86" fill="none" stroke="{S}" stroke-width="24" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M206,154 L206,120 M206,122 L166,86 M206,122 L246,86" fill="none" stroke="{c3}" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<circle cx="164" cy="84" r="11" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="248" cy="84" r="11" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            # Large adorable rounded Caterpie head + mouth plate + ringed yellow-rimmed eyes
            f'<ellipse cx="206" cy="212" rx="74" ry="68" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_highlight(178, 174, 24, 12, -26, 0.34),
            cel_shadow("M276,204 C276,248 242,278 202,278 C236,268 262,242 268,204 Z", 0.16),
            f'<path d="M168,244 Q206,274 244,244 Q228,284 206,284 Q184,284 168,244 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Iconic black eyes ringed in yellow!
            f'<circle cx="176" cy="208" r="22" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="236" cy="208" r="22" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="176" cy="208" r="14" fill="{eye}"/>',
            f'<circle cx="236" cy="208" r="14" fill="{eye}"/>',
            '<circle cx="171" cy="202" r="5" fill="#ffffff"/><circle cx="231" cy="202" r="5" fill="#ffffff"/>',
            f'<path d="M190,256 Q206,266 222,256" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 11:  # Metapod: iconic crescent-curved hard chrysalis with sharp nose ridge, angular armor plates & half-lidded eyes
        s += [
            # Outer sculpted crescent chrysalis silhouette
            f'<path d="M270,84 C326,112 362,184 358,262 C354,334 316,388 268,408 C222,418 164,394 148,354 '
            f'C166,348 188,334 196,310 C174,280 172,238 196,210 C168,188 180,148 214,132 C232,102 252,84 270,84 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Shaded back spine bevel
            f'<path d="M270,88 C322,118 354,186 350,262 C346,328 312,380 268,402 C294,366 312,312 314,254 C316,192 298,132 270,88 Z" '
            f'fill="{c2}"/>',
            # Bright front ridge highlight facet
            f'<path d="M254,104 C224,138 206,178 212,216 C230,224 250,214 258,196 C262,158 264,126 254,104 Z" '
            f'fill="{c3}" opacity="0.65"/>',
            # Sharp sculpted dorsal armor plates & horizontal carapace ribs
            f'<path d="M198,210 L264,226 L346,196" fill="none" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M196,308 L266,296 L348,274" fill="none" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M174,358 L256,356 L326,336" fill="none" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M266,94 L274,224 L264,354 L268,404" fill="none" stroke="{S}" stroke-width="5.5" opacity="0.55"/>',
            # Protruding sharp chrysalis nose ridge
            f'<polygon points="196,210 156,232 198,256" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            cel_highlight(242, 152, 18, 34, 14, 0.30),
            cel_shadow("M312,268 C312,326 286,374 246,404 C284,394 338,354 352,272 Z", 0.16),
            # Iconic intense sleepy half-lidded Metapod eyes!
            f'<path d="M208,186 L252,196 L246,216 C228,218 210,208 208,186 Z" fill="{eye}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<circle cx="228" cy="202" r="7.5" fill="{S}"/>',
            '<circle cx="225" cy="199" r="2.6" fill="#ffffff"/>',
            f'<path d="M204,184 L256,196" stroke="{S}" stroke-width="6.5" stroke-linecap="round"/>',
            # Back carapace highlight dots
            f'<path d="M294,154 Q314,196 314,244" fill="none" stroke="{c3}" stroke-width="5" opacity="0.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 13:  # Weedle: segmented ochre caterpillar with ivory forehead horn, tail stinger, big pink nose & feet
        s += [
            # Tail venom stinger
            f'<polygon points="354,328 418,284 374,354" fill="{eye}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Segmented curving worm body
            f'<path d="M360,322 C376,348 352,384 316,380 C294,394 252,396 226,380 C186,378 160,342 172,296 '
            f'C186,262 222,256 254,274 C288,274 328,294 360,322 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Cream belly edge
            f'<path d="M188,356 C214,386 276,390 318,374 C340,378 358,366 362,352 C332,362 282,360 246,352 C216,356 198,350 188,356 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            # Segment dividers + cute pink peg-feet
            f'<path d="M236,278 Q226,326 244,376 M284,290 Q276,334 294,376 M330,312 Q324,344 338,372" fill="none" stroke="{S}" stroke-width="5" opacity="0.55" stroke-linecap="round"/>',
            f'<circle cx="204" cy="382" r="11" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="250" cy="388" r="11" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="296" cy="384" r="10.5" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="338" cy="374" r="9.5" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            # Sharp ivory forehead horn
            f'<polygon points="204,74 176,154 232,154" fill="{eye}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="204,84 192,148 206,148" fill="#ffffff" opacity="0.55"/>',
            # Round Weedle head + big rosy oval nose + bead eyes
            f'<ellipse cx="204" cy="212" rx="70" ry="64" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_highlight(178, 178, 22, 11, -24, 0.30),
            cel_shadow("M270,204 C272,246 240,274 202,274 C236,264 260,240 264,204 Z", 0.17),
            *dot_eyes(172, 236, 200, r=9.5, color=S),
            f'<ellipse cx="204" cy="236" rx="34" ry="21" fill="{c3}" stroke="{S}" stroke-width="6.5"/>',
            cel_highlight(194, 228, 11, 5, -14, 0.36),
        ]
        return s

    if dex == 14:  # Kakuna: regal golden pupa cocoon with necktie collar, dark face mask & menacing triangular eyes
        s += [
            # Pointed teardrop cocoon body
            f'<path d="M256,80 C306,84 342,138 336,198 C348,254 336,334 256,416 C176,334 164,254 176,198 C170,138 206,84 256,80 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Sculpted outer wing-folds wrapping around torso like a formal coat
            f'<path d="M174,218 C164,274 190,342 256,406 C216,348 210,282 222,232 Z" fill="{c2}" opacity="0.45"/>',
            f'<path d="M338,218 C348,274 322,342 256,406 C296,348 302,282 290,232 Z" fill="{c2}" opacity="0.45"/>',
            # Classic Kakuna necktie-like folded carapace seams
            f'<path d="M178,202 L256,256 L334,202" fill="none" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M256,256 L256,408" stroke="{S}" stroke-width="6.5"/>',
            f'<path d="M192,282 L256,318 L320,282" fill="none" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M214,344 L256,374 L298,344" fill="none" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Recessed dark slate V-face cavity
            f'<path d="M194,162 C216,148 296,148 318,162 L302,216 L256,238 L210,216 Z" '
            f'fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Crown head dome highlight & shadow
            cel_highlight(232, 114, 22, 12, -18, 0.34),
            cel_shadow("M332,202 C346,272 324,352 256,412 C294,354 320,284 320,206 Z", 0.18),
            # Sharp menacing triangular eyes inside the dark mask
            f'<polygon points="208,176 248,194 216,204" fill="{eye}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<polygon points="304,176 264,194 296,204" fill="{eye}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<circle cx="226" cy="192" r="5" fill="{S}"/><circle cx="286" cy="192" r="5" fill="{S}"/>',
            f'<path d="M226,118 Q256,102 286,118" fill="none" stroke="#ffffff" stroke-width="4.5" opacity="0.32" stroke-linecap="round"/>',
        ]
        return s

    if dex == 15:  # Beedrill: fierce hornet with 4 veined translucent wings, twin arm lances, striped abdomen & stinger
        s += [
            # Four swept translucent veined insect wings
            f'<path d="M236,194 C164,114 96,120 96,174 C98,218 168,230 232,216 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M276,194 C348,114 416,120 416,174 C414,218 344,230 280,216 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M232,216 C164,218 118,248 134,276 C152,294 202,274 236,240 Z" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round" opacity="0.9"/>',
            f'<path d="M280,216 C348,218 394,248 378,276 C360,294 310,274 276,240 Z" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round" opacity="0.9"/>',
            f'<path d="M126,168 L216,196 M146,204 L218,208 M386,168 L296,196 M366,204 L294,208" stroke="{S}" stroke-width="3.5" opacity="0.4" stroke-linecap="round"/>',
            # Slender black waist & striped bulbous abdomen + sharp bottom stinger
            f'<polygon points="256,422 238,376 274,376" fill="#f8fafc" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M214,296 C204,336 220,384 256,396 C292,384 308,336 298,296 C284,276 228,276 214,296 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M212,318 Q256,332 300,318 L296,342 Q256,356 216,342 Z" fill="{c2}"/>',
            f'<path d="M222,360 Q256,372 290,360 L282,378 Q256,388 230,378 Z" fill="{c2}"/>',
            # Hind legs
            f'<path d="M226,282 L192,338 L206,374 M286,282 L320,338 L306,374" fill="none" stroke="{c2}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>',
            # Thorax + twin formidable conical arm drill-lances!
            f'<ellipse cx="256" cy="236" rx="44" ry="38" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M214,234 L178,256 L112,334 L198,284 Z" fill="#f8fafc" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M298,234 L334,256 L400,334 L314,284 Z" fill="#f8fafc" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<line x1="154" y1="292" x2="184" y2="274" stroke="{S}" stroke-width="4" opacity="0.45"/>',
            f'<line x1="358" y1="292" x2="328" y2="274" stroke="{S}" stroke-width="4" opacity="0.45"/>',
            # Antennae + pointed wasp head + fierce giant crimson/blue eyes
            f'<path d="M236,124 L214,82 L188,92 M276,124 L298,82 L324,92" fill="none" stroke="{c2}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M206,154 C206,118 306,118 306,154 C306,188 278,214 256,216 C234,214 206,188 206,154 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(242, 134, 18, 8, -16, 0.34),
            f'<polygon points="212,150 248,168 232,190 212,174" fill="{eye}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<polygon points="300,150 264,168 280,190 300,174" fill="{eye}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            '<circle cx="226" cy="166" r="4.5" fill="#ffffff"/><circle cx="286" cy="166" r="4.5" fill="#ffffff"/>',
        ]
        return s

    if dex == 17:  # Pidgeotto: proud raptor with sweeping crimson crest, spread layered wings, fan tail & golden talons
        s += [
            # Vivid crimson & gold spread tail fan
            f'<polygon points="222,354 186,416 238,396 256,422 274,396 326,416 290,354" '
            f'fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="240,362 256,414 272,362" fill="{eye}" stroke="{S}" stroke-width="4.5"/>',
            # Spread majestic layered falcon wings
            f'<path d="M204,244 C138,186 78,204 72,248 C92,260 112,264 96,282 C122,294 148,292 132,312 C164,316 196,304 214,282 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M308,244 C374,186 434,204 440,248 C420,260 400,264 416,282 C390,294 364,292 380,312 C348,316 316,304 298,282 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M110,246 Q156,254 196,266 M130,278 Q168,280 202,280 M402,246 Q356,254 316,266 M382,278 Q344,280 310,280" '
            f'fill="none" stroke="{c2}" stroke-width="5" opacity="0.7" stroke-linecap="round"/>',
            # Taloned feet
            f'<path d="M224,362 L212,400 M212,400 L194,406 M212,400 L226,408 M288,362 L300,400 M300,400 L318,406 M300,400 L286,408" '
            f'fill="none" stroke="{eye}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>',
            # Sleek feathered chest & brown mantle
            f'<ellipse cx="256" cy="296" rx="64" ry="74" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M206,256 C200,308 218,358 256,368 C294,358 312,308 306,256 Q256,282 206,256 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="5"/>',
            cel_shadow("M314,264 C322,312 298,358 256,368 C286,354 304,316 306,268 Z", 0.16),
            # Iconic swept-back crimson head plume crest!
            f'<path d="M214,158 C218,96 258,72 326,88 C296,112 318,128 334,142 C294,148 274,162 246,164 Z" '
            f'fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Head + cream face mask + black eye bands + hooked raptor beak
            f'<circle cx="256" cy="186" r="56" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M208,186 C210,158 302,158 304,186 C302,222 278,242 256,242 C234,242 210,222 208,186 Z" fill="{c2}"/>',
            f'<path d="M204,174 L240,186 L230,204 L202,190 Z" fill="{S}"/>',
            f'<path d="M308,174 L272,186 L282,204 L310,190 Z" fill="{S}"/>',
            *fierce_eyes(226, 286, 186, w=26, h=14, iris="#1e293b", sclera="#ffffff"),
            f'<path d="M238,202 Q256,192 274,202 L256,236 Z" fill="{eye}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            cel_highlight(238, 146, 18, 8, -20, 0.28),
        ]
        return s

    if dex == 21:  # Spearow: feisty compact brown sparrow with ragged crimson wings, shaggy crown & hooked yellow beak
        s += [
            # Forked tail feathers
            f'<polygon points="222,348 192,412 244,386 256,416 268,386 320,412 290,348" '
            f'fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Ragged jagged crimson-rose wings
            f'<path d="M200,256 C140,218 86,238 82,276 L112,282 L94,306 L132,306 L124,328 C160,324 192,310 212,286 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M312,256 C372,218 426,238 430,276 L400,282 L418,306 L380,306 L388,328 C352,324 320,310 300,286 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Talons
            f'<path d="M224,360 L214,398 L196,404 M214,398 L228,408 M288,360 L298,398 L316,404 M298,398 L284,408" '
            f'fill="none" stroke="{eye}" stroke-width="8.5" stroke-linecap="round" stroke-linejoin="round"/>',
            # Plump chest with jagged cream collar feathers
            f'<ellipse cx="256" cy="298" rx="64" ry="68" fill="{c3}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M196,262 L218,284 L238,266 L256,288 L274,266 L294,284 L316,262 L308,236 L204,236 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            cel_shadow("M312,272 C320,316 296,358 256,366 C286,352 302,318 304,274 Z", 0.16),
            # Shaggy spiky head crown + bold dark brows + fierce hooked beak
            f'<path d="M202,164 L184,122 L222,138 L244,98 L266,134 L298,108 L292,146 L326,132 L308,172 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="194" rx="62" ry="54" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_highlight(232, 160, 20, 9, -22, 0.28),
            *fierce_eyes(226, 286, 192, w=28, h=15, iris="#1e293b", sclera="#ffffff"),
            f'<path d="M234,210 Q256,198 278,210 L256,248 Z" fill="{eye}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M242,216 L256,236 L270,216" fill="none" stroke="{S}" stroke-width="4" opacity="0.45"/>',
        ]
        return s

    if dex == 22:  # Fearow: imposing wide-winged crane-hawk with jagged red crown, ruffled beige neck & spear beak
        s += [
            # Long forked brown & cream tail feathers
            f'<polygon points="228,348 198,424 246,392 256,432 266,392 314,424 284,348" '
            f'fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Sweeping broad falcon wings spanning nearly full canvas
            f'<path d="M206,246 C144,174 72,168 54,216 C78,236 102,240 82,262 C110,278 138,274 122,298 C158,304 192,294 212,276 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M306,246 C368,174 440,168 458,216 C434,236 410,240 430,262 C402,278 374,274 390,298 C354,304 320,294 300,276 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M84,216 Q138,232 194,254 M104,258 Q152,264 198,272 M428,216 Q374,232 318,254 M408,258 Q360,264 314,272" '
            f'fill="none" stroke="{c3}" stroke-width="5.5" opacity="0.72" stroke-linecap="round"/>',
            # Lean feathered body + shaggy beige neck ruff!
            f'<ellipse cx="256" cy="304" rx="56" ry="68" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_shadow("M306,274 C314,316 292,360 256,370 C282,354 298,320 298,276 Z", 0.18),
            f'<path d="M188,244 L214,274 L236,252 L256,282 L276,252 L298,274 L324,244 L302,216 L210,216 Z" '
            f'fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Slender neck + spiky jagged crimson rooster-like crown crest
            f'<path d="M234,226 L236,162 L276,162 L278,226 Z" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            f'<path d="M214,132 L202,82 L238,112 L256,66 L274,112 L310,82 L298,132 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="156" rx="48" ry="42" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            cel_highlight(238, 134, 16, 8, -18, 0.28),
            *fierce_eyes(230, 282, 152, w=24, h=13, iris="#1e293b", sclera="#ffffff"),
            # Iconic long dagger-sharp spear beak!
            f'<polygon points="236,168 276,168 256,238" fill="{eye}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<line x1="256" y1="172" x2="256" y2="232" stroke="{S}" stroke-width="4" opacity="0.45"/>',
            # Talons tucked beneath body
            f'<path d="M226,362 L214,398 L196,404 M286,362 L298,398 L316,404" fill="none" stroke="{eye}" stroke-width="8.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 23:  # Ekans: coiled purple rattlesnake with bold yellow neck collar, banded coils, rattle tail & slit eyes
        s += [
            # Rear coiled loops + iconic segmented yellow rattle pointing up right!
            f'<path d="M352,294 C394,274 410,224 398,176 C388,162 368,174 374,200 C376,228 364,256 338,270 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M376,204 L402,200 M372,226 L402,226 M364,248 L394,254" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
            # Broad bottom coil
            f'<path d="M126,356 C126,314 386,314 386,356 C386,396 322,412 256,412 C190,412 126,396 126,356 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M148,378 Q256,408 364,378" fill="none" stroke="{c2}" stroke-width="14" stroke-linecap="round"/>',
            # Middle coil
            f'<path d="M150,308 C150,272 362,272 362,308 C362,344 306,358 256,358 C206,358 150,344 150,308 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            # Dark band stripes on coils
            f'<path d="M196,282 L188,334 M256,276 L256,338 M316,282 L324,334 M214,362 L206,404 M298,362 L306,404" '
            f'stroke="{c3}" stroke-width="12" stroke-linecap="round"/>',
            cel_shadow("M356,304 C362,338 312,356 256,356 C302,348 340,334 348,306 Z", 0.20),
            # Upright neck + bright yellow collar ring!
            f'<path d="M216,286 C214,234 222,200 226,184 L286,184 C290,200 298,234 296,286 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M214,242 Q256,262 298,242 L298,266 Q256,286 214,266 Z" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            # Sculpted viper head + forked pink tongue + intense yellow slit eyes
            f'<path d="M194,166 C194,116 318,116 318,166 C318,210 290,234 256,234 C222,234 194,210 194,166 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M206,204 Q256,234 306,204 Q292,234 256,236 Q220,234 206,204 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            cel_highlight(232, 138, 22, 10, -18, 0.30),
            f'<polygon points="212,162 246,174 222,188" fill="{eye}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<polygon points="300,162 266,174 290,188" fill="{eye}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<rect x="226" y="168" width="5" height="16" rx="2" fill="{S}"/><rect x="281" y="168" width="5" height="16" rx="2" fill="{S}"/>',
            f'<path d="M256,226 L256,254 M256,254 L244,268 M256,254 L268,268" fill="none" stroke="#f43f5e" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 24:  # Arbok: towering hooded king cobra with terrifying crimson-gold face-pattern hood & sinuous coils
        s += [
            # Sinuous coiled lower serpent body + lifted tail tip
            f'<path d="M342,354 C402,354 426,306 404,264 C392,250 374,266 382,286 C386,306 372,324 344,326 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M128,364 C128,320 384,320 384,364 C384,404 322,418 256,418 C190,418 128,404 128,364 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M168,388 Q256,412 344,388" fill="none" stroke="{c3}" stroke-width="11" stroke-linecap="round"/>',
            # Iconic wide flared cobra hood!
            f'<path d="M256,120 C168,124 110,182 118,262 C126,320 182,348 256,348 C330,348 386,320 394,262 C402,182 344,124 256,120 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_shadow("M384,226 C394,292 342,344 256,346 C318,334 366,296 376,232 Z", 0.20),
            # Intimidating crimson & golden-yellow false-face hood markings!
            f'<path d="M158,218 C176,192 222,202 230,236 C214,254 168,250 158,218 Z" fill="{c2}" stroke="{S}" stroke-width="6.5"/>',
            f'<path d="M354,218 C336,192 290,202 282,236 C298,254 344,250 354,218 Z" fill="{c2}" stroke="{S}" stroke-width="6.5"/>',
            f'<circle cx="196" cy="224" r="14" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="316" cy="224" r="14" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="196" cy="224" r="5" fill="{S}"/><circle cx="316" cy="224" r="5" fill="{S}"/>',
            f'<path d="M174,284 Q256,322 338,284" fill="none" stroke="{S}" stroke-width="10" stroke-linecap="round"/>',
            f'<path d="M188,286 L196,304 L208,292 M324,286 L316,304 L304,292" fill="none" stroke="{c3}" stroke-width="6" stroke-linecap="round"/>',
            f'<path d="M236,262 L256,282 L276,262" fill="none" stroke="{c2}" stroke-width="8" stroke-linecap="round"/>',
            # Sculpted fierce cobra head rising from hood top + venom fangs + glowing eyes
            f'<path d="M204,132 C204,88 308,88 308,132 C308,176 286,198 256,198 C226,198 204,176 204,132 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_highlight(236, 108, 20, 9, -18, 0.28),
            *fierce_eyes(228, 284, 136, w=26, h=14, iris=eye, sclera="#ffffff"),
            f'<path d="M218,166 Q256,184 294,166" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
            f'<polygon points="228,170 236,190 244,172" fill="#ffffff" stroke="{S}" stroke-width="3.5"/>',
            f'<polygon points="268,172 276,190 284,170" fill="#ffffff" stroke="{S}" stroke-width="3.5"/>',
        ]
        return s

    if dex == 27:  # Sandshrew: adorable brick-plated desert armadillo with cream belly, conical tail & digging claws
        s += [
            # Pointed brick-scaled tail
            f'<path d="M312,344 C368,354 414,316 410,276 C384,292 356,302 316,308 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Plump body + cream oval belly
            f'<path d="M174,256 C158,312 178,382 252,390 C326,382 346,312 330,256 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<ellipse cx="252" cy="326" rx="54" ry="56" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            # Sturdy clawed feet
            f'<ellipse cx="204" cy="392" rx="34" ry="18" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="300" cy="392" rx="34" ry="18" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="184,398 192,384 200,398" fill="#ffffff" stroke="{S}" stroke-width="3.5"/>',
            f'<polygon points="304,398 312,384 320,398" fill="#ffffff" stroke="{S}" stroke-width="3.5"/>',
            # Short paws with twin white digging claws
            f'<path d="M182,278 C144,274 134,300 156,318 C174,324 194,314 202,296 Z" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            f'<path d="M322,278 C360,274 370,300 348,318 C330,324 310,314 302,296 Z" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            f'<polygon points="142,306 124,314 148,318" fill="#ffffff" stroke="{S}" stroke-width="3.5"/>',
            f'<polygon points="362,306 380,314 356,318" fill="#ffffff" stroke="{S}" stroke-width="3.5"/>',
            # Pointed triangular ears
            f'<polygon points="182,174 152,118 214,142" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="322,174 352,118 290,142" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="180,162 166,132 200,148" fill="{c2}"/>',
            f'<polygon points="324,162 338,132 304,148" fill="{c2}"/>',
            # Rounded brick-tiled head + cream lower muzzle!
            f'<ellipse cx="252" cy="196" rx="76" ry="66" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M196,216 C214,202 290,202 308,216 C298,252 276,262 252,262 C228,262 206,252 196,216 Z" fill="{c2}"/>',
            # Signature brick-wall tile seams across forehead!
            f'<path d="M194,162 Q252,148 310,162 M186,184 Q252,172 318,184 M226,136 L226,158 M278,136 L278,158 M252,158 L252,180" '
            f'fill="none" stroke="{c3}" stroke-width="4.5" stroke-linecap="round"/>',
            cel_highlight(224, 150, 24, 10, -20, 0.30),
            cel_shadow("M324,188 C326,232 292,260 252,262 C286,252 312,226 316,188 Z", 0.16),
            *cute_eyes(218, 286, 198, r=14, iris=eye, sclera="#ffffff"),
            f'<path d="M242,232 Q252,242 262,232" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 28:  # Sandslash: spiny desert pangolin with layered russet/crimson back quills & huge curved digging claws
        s += [
            # Layered fan of sharp overlapping back quills!
            f'<polygon points="256,64 218,162 294,162" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="184,88 164,196 232,176" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="328,88 348,196 280,176" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="126,144 134,254 198,214" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="386,144 378,254 314,214" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="116,226 144,322 192,276" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="396,226 368,322 320,276" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Sturdy pangolin body + cream belly
            f'<path d="M180,256 C168,314 186,382 256,390 C326,382 344,314 332,256 Z" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<ellipse cx="256" cy="330" rx="54" ry="54" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            # Clawed feet
            f'<ellipse cx="204" cy="394" rx="34" ry="18" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="308" cy="394" rx="34" ry="18" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="178,398 188,382 198,398" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<polygon points="314,398 324,382 334,398" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            # Powerful arms + signature huge curved twin white slashing claws!
            f'<path d="M184,274 L142,292 L156,324 L198,308 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M328,274 L370,292 L356,324 L314,308 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M148,292 C112,286 92,312 104,334 C118,322 134,316 150,318 Z" fill="#ffffff" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M154,314 C122,326 112,354 128,368 C138,350 152,338 164,332 Z" fill="#ffffff" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M364,292 C400,286 420,312 408,334 C394,322 378,316 362,318 Z" fill="#ffffff" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M358,314 C390,326 400,354 384,368 C374,350 360,338 348,332 Z" fill="#ffffff" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Pointed ears + sculpted snouted Sandslash head + fierce eyes
            f'<polygon points="196,174 176,126 226,154" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="316,174 336,126 286,154" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M192,198 C192,150 320,150 320,198 C320,238 286,262 256,264 C226,262 192,238 192,198 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_highlight(234, 168, 22, 9, -18, 0.28),
            *fierce_eyes(226, 286, 198, w=28, h=15, iris=eye, sclera="#ffffff"),
            f'<path d="M242,238 L256,248 L270,238" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 31:  # Nidoqueen: armored kaiju queen with broad spiked ears, cream/pink chest plates, horn & heavy tail
        s += [
            # Heavy armored tail curving right
            f'<path d="M318,342 C376,348 416,310 412,268 C384,288 358,302 318,306 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Broad spiky armored back ridge
            f'<polygon points="234,116 256,74 278,116" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Massive lower body & heavy legs with white claws
            f'<path d="M164,244 C144,308 164,386 256,396 C348,386 368,308 348,244 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M166,356 C152,384 162,412 204,414 L230,412 C234,390 230,366 212,358 Z" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M346,356 C360,384 350,412 308,414 L282,412 C278,390 282,366 300,358 Z" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<polygon points="172,412 182,394 192,412" fill="#ffffff" stroke="{S}" stroke-width="3.5"/>',
            f'<polygon points="320,412 330,394 340,412" fill="#ffffff" stroke="{S}" stroke-width="3.5"/>',
            # Signature Nidoqueen twin chest armor plates + lower belly shield!
            f'<ellipse cx="222" cy="278" rx="34" ry="24" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="290" cy="278" rx="34" ry="24" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<path d="M196,314 Q256,304 316,314 C312,362 288,386 256,388 C224,386 200,362 196,314 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M206,342 Q256,354 306,342 M214,366 Q256,376 298,366" fill="none" stroke="{S}" stroke-width="4" opacity="0.45"/>',
            # Strong clawed arms
            f'<path d="M174,254 C132,250 116,282 136,310 C156,322 180,312 192,292 Z" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M338,254 C380,250 396,282 376,310 C356,322 332,312 320,292 Z" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            # Huge broad flared ears with darker interior!
            f'<path d="M196,174 C144,126 112,86 142,84 C178,86 212,118 228,150 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M316,174 C368,126 400,86 370,84 C334,86 300,118 284,150 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M188,160 C156,128 136,104 152,104 C176,108 198,128 212,148 Z" fill="{c3}"/>',
            f'<path d="M324,160 C356,128 376,104 360,104 C336,108 314,128 300,148 Z" fill="{c3}"/>',
            # Armored reptilian head + forehead horn + cream/pink lower jaw + fierce red eyes
            f'<path d="M188,186 C188,136 220,118 256,118 C292,118 324,136 324,186 C324,228 292,252 256,252 C220,252 188,228 188,186 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M204,218 Q256,252 308,218 Q294,252 256,254 Q218,252 204,218 Z" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            f'<polygon points="256,122 242,164 270,164" fill="#ffffff" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            cel_highlight(224, 148, 18, 9, -22, 0.28),
            *fierce_eyes(222, 290, 190, w=32, h=17, iris=eye, sclera="#ffffff"),
            f'<path d="M220,222 Q256,236 292,222" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 32:  # Nidoran♂: spiky purple rabbit-rhino with huge teal-lined ears, forehead horn & dorsal spikes
        s += [
            # Dorsal poison spines along back
            f'<polygon points="222,196 202,152 246,184" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="286,204 316,158 310,214" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="326,236 368,204 348,258" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Huge upright flared ears with iconic teal interior!
            f'<path d="M204,200 C158,144 134,82 172,78 C210,82 234,132 242,184 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M288,196 C330,142 356,84 318,80 C282,84 264,134 258,184 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M200,184 C170,142 156,102 178,100 C202,104 220,138 226,174 Z" fill="{c2}"/>',
            f'<path d="M292,182 C318,142 334,104 312,102 C290,106 276,138 272,174 Z" fill="{c2}"/>',
            # Compact quadruped torso + sturdy stubby legs
            f'<path d="M154,284 C150,224 202,196 272,202 C338,208 372,256 362,316 C352,360 310,378 248,378 C184,378 156,342 154,284 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Darker purple camouflage spots on flank
            f'<ellipse cx="316" cy="272" rx="18" ry="13" fill="{c3}"/>',
            f'<ellipse cx="332" cy="312" rx="14" ry="10" fill="{c3}"/>',
            f'<ellipse cx="284" cy="322" rx="12" ry="9" fill="{c3}"/>',
            cel_highlight(214, 224, 26, 12, -22, 0.28),
            cel_shadow("M356,282 C362,336 322,374 252,376 C300,364 338,334 348,284 Z", 0.18),
            # Four grounded feet
            f'<rect x="172" y="348" width="38" height="46" rx="14" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="228" y="354" width="38" height="44" rx="14" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="298" y="348" width="40" height="46" rx="14" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            # Sharp white forehead horn + fierce crimson eye + cute buck tooth!
            f'<polygon points="184,226 146,184 210,206" fill="#ffffff" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            *fierce_eyes(188, 248, 262, w=28, h=17, iris=eye, sclera="#ffffff"),
            f'<path d="M188,306 Q216,320 244,306" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
            f'<polygon points="208,312 216,326 224,312" fill="#ffffff" stroke="{S}" stroke-width="3.5"/>',
        ]
        return s

    if dex == 33:  # Nidorino: aggressive spiked poison rhino with massive forehead horn, jagged back crest & fierce stance
        s += [
            # Jagged tall dorsal venom crest spines
            f'<polygon points="230,174 208,110 264,158" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="282,184 316,120 320,192" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="326,214 374,164 360,236" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="354,258 402,226 376,292" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Large angular ears with teal lining
            f'<path d="M196,192 C148,136 122,78 164,74 C206,80 232,128 242,176 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M276,184 C314,132 338,78 300,76 C268,82 254,130 250,176 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M194,176 C164,136 148,100 172,98 C196,102 216,134 224,166 Z" fill="{c2}"/>',
            f'<path d="M278,170 C302,132 316,98 296,98 C276,102 264,134 260,166 Z" fill="{c2}"/>',
            # Muscular charging rhino body
            f'<path d="M140,282 C138,218 194,186 272,194 C346,202 384,254 374,318 C364,366 318,386 248,386 C178,386 142,346 140,282 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Dark armor spots
            f'<ellipse cx="322" cy="272" rx="22" ry="15" fill="{c3}"/>',
            f'<ellipse cx="342" cy="316" rx="16" ry="12" fill="{c3}"/>',
            f'<ellipse cx="288" cy="328" rx="16" ry="11" fill="{c3}"/>',
            cel_highlight(206, 214, 28, 12, -22, 0.28),
            cel_shadow("M368,284 C374,340 330,382 252,384 C306,372 348,338 358,286 Z", 0.20),
            # Heavy clawed legs
            f'<rect x="160" y="346" width="44" height="54" rx="14" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="224" y="356" width="44" height="50" rx="14" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="304" y="348" width="46" height="54" rx="14" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="164,398 174,382 184,398" fill="#ffffff" stroke="{S}" stroke-width="3.5"/>',
            f'<polygon points="326,398 336,382 346,398" fill="#ffffff" stroke="{S}" stroke-width="3.5"/>',
            # Massive piercing ivory horn + fierce predator eyes + snarl
            f'<polygon points="168,226 102,158 206,196" fill="#ffffff" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            *fierce_eyes(182, 244, 258, w=30, h=17, iris=eye, sclera="#ffffff"),
            f'<path d="M168,306 Q208,324 246,304" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
            f'<polygon points="184,310 194,328 204,312" fill="#ffffff" stroke="{S}" stroke-width="3.5"/>',
            f'<polygon points="222,312 232,326 240,308" fill="#ffffff" stroke="{S}" stroke-width="3.5"/>',
        ]
        return s

    if dex == 40:  # Wigglytuff: plush tall pink balloon-rabbit with tall dark-lined bunny ears, forehead curl & huge sparkly eyes
        s += [
            # Tall upright rabbit ears with deep charcoal inner lining!
            f'<path d="M214,162 C182,116 164,52 198,48 C230,48 242,102 246,154 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M298,162 C330,116 348,52 314,48 C282,48 270,102 266,154 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M210,148 C188,112 178,72 198,68 C218,70 228,108 232,144 Z" fill="#1e293b"/>',
            f'<path d="M302,148 C324,112 334,72 314,68 C294,70 284,108 280,144 Z" fill="#1e293b"/>',
            # Cute stubby rabbit feet
            f'<ellipse cx="204" cy="396" rx="34" ry="18" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="308" cy="396" rx="34" ry="18" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            # Plump tall oval balloon body + soft pale belly patch!
            f'<path d="M150,272 C146,184 196,144 256,144 C316,144 366,184 362,272 C360,352 318,394 256,396 C194,394 152,352 150,272 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M188,284 C188,236 324,236 324,284 C326,348 298,386 256,388 C214,386 186,348 188,284 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="5"/>',
            cel_highlight(212, 180, 26, 13, -24, 0.34),
            cel_shadow("M356,262 C362,334 322,386 256,394 C306,378 340,334 348,266 Z", 0.16),
            # Short chubby arms hugging inward
            f'<path d="M162,258 C126,256 120,286 144,302 C164,310 184,298 188,282 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M350,258 C386,256 392,286 368,302 C348,310 328,298 324,282 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Iconic swirling forehead tuft curl!
            f'<path d="M222,158 C222,126 276,120 286,150 C294,174 268,188 250,178 C238,172 242,154 256,156" '
            f'fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linecap="round" stroke-linejoin="round"/>',
            # Giant adorable sparkling aqua/green Wigglytuff eyes!
            *cute_eyes(212, 300, 222, r=21, iris=c3, sclera="#ffffff", blush="#fb7185"),
            f'<ellipse cx="212" cy="226" rx="9" ry="11" fill="{eye}" opacity="0.65"/>',
            f'<ellipse cx="300" cy="226" rx="9" ry="11" fill="{eye}" opacity="0.65"/>',
            # Sweet cat-like smiling mouth
            f'<path d="M240,254 Q248,264 256,254 Q264,264 272,254" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 43:  # Oddish: cute indigo bulb radish with 5 sweeping curved green leaves, red eyes & stubby feet
        s += [
            # Five lush sculpted sweeping radish leaves fanning from crown!
            f'<path d="M256,216 C224,158 174,104 118,118 C132,164 176,204 234,226 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M256,216 C288,158 338,104 394,118 C380,164 336,204 278,226 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M256,212 C202,148 168,80 198,64 C230,72 252,134 256,204 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M256,212 C310,148 344,80 314,64 C282,72 260,134 256,204 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M256,214 C230,138 232,68 256,52 C280,68 282,138 256,214 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Crisp central leaf veins
            f'<path d="M256,74 L256,198 M204,88 L244,196 M308,88 L268,196 M142,132 L236,210 M370,132 L276,210" '
            f'fill="none" stroke="{c3}" stroke-width="4.5" stroke-linecap="round"/>',
            # Cute stubby walking feet
            f'<path d="M204,358 C184,376 184,404 214,408 C236,408 242,386 232,362 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M308,358 C328,376 328,404 298,408 C276,408 270,386 280,362 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Plump glossy round indigo radish body
            f'<circle cx="256" cy="296" r="88" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            cel_highlight(218, 250, 28, 14, -26, 0.32),
            cel_shadow("M338,284 C342,338 304,380 256,382 C296,368 326,334 332,286 Z", 0.20),
            # Bright glowing red eyes + cheerful little smile!
            f'<circle cx="222" cy="290" r="14" fill="{eye}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="290" cy="290" r="14" fill="{eye}" stroke="{S}" stroke-width="4.5"/>',
            '<circle cx="218" cy="285" r="4.5" fill="#ffffff"/><circle cx="286" cy="285" r="4.5" fill="#ffffff"/>',
            f'<path d="M236,322 Q256,338 276,322" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
        ]
        return s

    if dex == 44:  # Gloom: drowsy indigo flower-bulb with 4 lumpy red spotted petals, orange center bulb, closed eyes & honey drool
        s += [
            # Sprouting green base leaves behind flower
            f'<path d="M188,214 C146,192 124,206 140,236 C158,246 184,242 204,230 Z" fill="#16a34a" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M324,214 C366,192 388,206 372,236 C354,246 328,242 308,230 Z" fill="#16a34a" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Four plump lumpy Rafflesia flower petals with golden spots!
            f'<path d="M238,166 C188,108 134,126 142,174 C150,208 202,216 238,196 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M274,166 C324,108 378,126 370,174 C362,208 310,216 274,196 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M244,158 C206,96 236,68 256,82 C276,68 306,96 268,158 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="176" cy="166" r="10" fill="{eye}"/><circle cx="336" cy="166" r="10" fill="{eye}"/>',
            f'<circle cx="256" cy="112" r="9" fill="{eye}"/><circle cx="204" cy="144" r="6" fill="{eye}"/><circle cx="308" cy="144" r="6" fill="{eye}"/>',
            # Bulbous amber-orange center flower bud
            f'<ellipse cx="256" cy="176" rx="44" ry="30" fill="{c3}" stroke="{S}" stroke-width="7.5"/>',
            cel_highlight(242, 164, 14, 7, -18, 0.34),
            # Stubby limbs & plump sleepy body
            f'<ellipse cx="208" cy="390" rx="28" ry="18" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="304" cy="390" rx="28" ry="18" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M168,284 C166,218 206,196 256,196 C306,196 346,218 344,284 C344,348 310,384 256,386 C202,384 168,348 168,284 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M174,274 C138,266 128,292 148,312 C164,320 182,312 188,296 Z" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            f'<path d="M338,274 C374,266 384,292 364,312 C348,320 330,312 324,296 Z" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            cel_shadow("M338,268 C344,330 308,378 256,384 C298,370 326,330 332,270 Z", 0.19),
            # Iconic sleepy closed V-eyes + open lip + hanging nectar drool strand!
            f'<path d="M204,268 Q224,254 240,268 M272,268 Q288,254 308,268" fill="none" stroke="{S}" stroke-width="7" stroke-linecap="round"/>',
            f'<ellipse cx="256" cy="312" rx="28" ry="16" fill="#be123c" stroke="{S}" stroke-width="6"/>',
            f'<path d="M270,316 C276,338 274,358 264,368 C254,376 248,360 256,348 C260,338 262,326 260,318 Z" '
            f'fill="{c3}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<circle cx="264" cy="378" r="8" fill="{c3}" stroke="{S}" stroke-width="4"/>',
        ]
        return s

    if dex == 45:  # Vileplume: adorable indigo body crowned by giant 5-petal spotted scarlet Rafflesia umbrella!
        s += [
            # Sturdy walking feet & short outstretched arms
            f'<ellipse cx="204" cy="396" rx="32" ry="18" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="308" cy="396" rx="32" ry="18" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M174,306 C132,292 122,320 144,342 C164,350 186,340 194,324 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M338,306 C380,292 390,320 368,342 C348,350 326,340 318,324 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Plump indigo body tucked under giant flower cap
            f'<path d="M180,264 C166,318 184,386 256,392 C328,386 346,318 332,264 Z" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            cel_shadow("M332,278 C344,332 316,384 256,390 C298,376 322,336 326,282 Z", 0.20),
            # Happy ruby eyes & wide smiling face
            f'<circle cx="222" cy="310" r="13" fill="#ef4444" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="290" cy="310" r="13" fill="#ef4444" stroke="{S}" stroke-width="4.5"/>',
            '<circle cx="218" cy="306" r="4.5" fill="#ffffff"/><circle cx="286" cy="306" r="4.5" fill="#ffffff"/>',
            f'<path d="M234,342 Q256,360 278,342" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
            # Giant iconic 5-petal Rafflesia canopy with cream spots!
            f'<path d="M256,166 C192,102 104,122 100,188 C98,244 176,266 244,234 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M256,166 C320,102 408,122 412,188 C414,244 336,266 268,234 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M256,174 C174,174 114,224 148,266 C182,292 238,272 256,232 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M256,174 C338,174 398,224 364,266 C330,292 274,272 256,232 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M256,184 C198,126 204,70 256,64 C308,70 314,126 256,184 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Creamy polka spots across all 5 petals
            f'<circle cx="256" cy="106" r="14" fill="{c3}"/><circle cx="156" cy="176" r="15" fill="{c3}"/><circle cx="356" cy="176" r="15" fill="{c3}"/>',
            f'<circle cx="188" cy="242" r="13" fill="{c3}"/><circle cx="324" cy="242" r="13" fill="{c3}"/>',
            f'<circle cx="132" cy="212" r="8" fill="{c3}"/><circle cx="380" cy="212" r="8" fill="{c3}"/>',
            # Amber ringed Rafflesia central cup!
            f'<ellipse cx="256" cy="182" rx="46" ry="32" fill="{eye}" stroke="{S}" stroke-width="7.5"/>',
            f'<ellipse cx="256" cy="182" rx="22" ry="14" fill="#78350f" stroke="{S}" stroke-width="4.5"/>',
            cel_highlight(236, 168, 12, 6, -16, 0.36),
        ]
        return s

    if dex == 46:  # Paras: orange cicada-crab nymph with twin spotted tochukaso mushrooms, pincers & wide cute eyes
        s += [
            # Six jointed crab-insect legs
            f'<path d="M174,314 L118,342 L112,386 M192,338 L148,374 L148,408 M338,314 L394,342 L400,386 M320,338 L364,374 L364,408" '
            f'fill="none" stroke="{S}" stroke-width="17" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M174,314 L118,342 L112,386 M192,338 L148,374 L148,408 M338,314 L394,342 L400,386 M320,338 L364,374 L364,408" '
            f'fill="none" stroke="{c1}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>',
            # Twin iconic tochukaso mushroom caps sprouting from back!
            f'<path d="M192,238 L184,186 L214,186 L214,238 Z" fill="#fef3c7" stroke="{S}" stroke-width="6.5"/>',
            f'<path d="M320,238 L328,186 L298,186 L298,238 Z" fill="#fef3c7" stroke="{S}" stroke-width="6.5"/>',
            f'<path d="M138,196 C138,136 246,124 250,188 C222,202 162,206 138,196 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M374,196 C374,136 266,124 262,188 C290,202 350,206 374,196 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="176" cy="166" r="11" fill="{c3}"/><circle cx="216" cy="158" r="8" fill="{c3}"/>',
            f'<circle cx="336" cy="166" r="11" fill="{c3}"/><circle cx="296" cy="158" r="8" fill="{c3}"/>',
            # Rounded segmented orange bug body
            f'<path d="M158,284 C158,224 354,224 354,284 C354,344 316,374 256,374 C196,374 158,344 158,284 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_highlight(218, 250, 26, 11, -18, 0.30),
            cel_shadow("M348,274 C354,328 314,368 256,372 C298,360 332,326 340,276 Z", 0.18),
            # Front crab claws reaching forward
            f'<path d="M174,316 C144,318 134,348 156,368 C176,374 196,360 198,340 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M338,316 C368,318 378,348 356,368 C336,374 316,360 314,340 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Large round cream-white eyes with tiny startled pupils + little crab mouth!
            f'<circle cx="214" cy="288" r="22" fill="{eye}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="298" cy="288" r="22" fill="{eye}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="214" cy="288" r="7" fill="{S}"/><circle cx="298" cy="288" r="7" fill="{S}"/>',
            '<circle cx="210" cy="283" r="3" fill="#ffffff"/><circle cx="294" cy="283" r="3" fill="#ffffff"/>',
            f'<path d="M234,330 L246,320 L256,332 L266,320 L278,330" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 47:  # Parasect: massive spotted scarlet mushroom dome engulfing orange cicada-crab with giant pincers & eerie white eyes
        s += [
            # Massive overhanging spotted parasitic mushroom shell!
            f'<path d="M98,256 C92,138 164,74 256,74 C348,74 420,138 414,256 C384,284 324,292 256,292 C188,292 128,284 98,256 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Underside mushroom gills rim
            f'<path d="M118,262 Q256,298 394,262 Q364,298 256,304 Q148,298 118,262 Z" fill="#fef3c7" stroke="{S}" stroke-width="6"/>',
            # Giant yellow spots on mushroom dome
            f'<circle cx="176" cy="164" r="24" fill="{c3}" stroke="{S}" stroke-width="4" opacity="0.95"/>',
            f'<circle cx="264" cy="128" r="22" fill="{c3}" stroke="{S}" stroke-width="4" opacity="0.95"/>',
            f'<circle cx="344" cy="176" r="24" fill="{c3}" stroke="{S}" stroke-width="4" opacity="0.95"/>',
            f'<circle cx="242" cy="210" r="18" fill="{c3}" stroke="{S}" stroke-width="4" opacity="0.95"/>',
            cel_highlight(192, 118, 38, 16, -24, 0.28),
            cel_shadow("M404,196 C418,248 378,284 256,290 C336,278 386,248 396,198 Z", 0.20),
            # Sharp insectoid crab legs
            f'<path d="M180,334 L122,360 L108,404 M200,356 L154,388 L150,418 M332,334 L390,360 L404,404 M312,356 L358,388 L362,418" '
            f'fill="none" stroke="{S}" stroke-width="17" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M180,334 L122,360 L108,404 M200,356 L154,388 L150,418 M332,334 L390,360 L404,404 M312,356 L358,388 L362,418" '
            f'fill="none" stroke="{c1}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>',
            # Orange crab body + massive front sickle pincer claws!
            f'<path d="M174,296 C174,264 338,264 338,296 C338,348 306,378 256,378 C206,378 174,348 174,296 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M182,312 C124,298 92,326 112,368 C134,376 168,366 190,342 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M330,312 C388,298 420,326 400,368 C378,376 344,366 322,342 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Iconic vacant pupil-less glowing white eyes & mandibles!
            f'<ellipse cx="218" cy="316" rx="22" ry="19" fill="{eye}" stroke="{S}" stroke-width="6.5"/>',
            f'<ellipse cx="294" cy="316" rx="22" ry="19" fill="{eye}" stroke="{S}" stroke-width="6.5"/>',
            f'<path d="M236,352 L248,340 L256,356 L264,340 L276,352" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 48:  # Venonat: fluffy jagged purple furball with tall pale antennae, huge grid compound eyes, tiny fangs & feet
        s += [
            # Tall curved pale antennae
            f'<path d="M214,164 C194,116 174,78 156,74 M298,164 C318,116 338,78 356,74" '
            f'fill="none" stroke="{S}" stroke-width="18" stroke-linecap="round"/>',
            f'<path d="M214,164 C194,116 174,78 156,74 M298,164 C318,116 338,78 356,74" '
            f'fill="none" stroke="{c3}" stroke-width="9" stroke-linecap="round"/>',
            f'<circle cx="154" cy="74" r="9" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="358" cy="74" r="9" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            # Cute pale big feet beneath fluff
            f'<ellipse cx="204" cy="390" rx="36" ry="20" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="308" cy="390" rx="36" ry="20" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            # Shaggy spiky furball silhouette (NOT a smooth circle!)
            f'<path d="M256,126 L284,142 L318,134 L334,166 L368,176 L364,212 L388,242 L370,278 L382,316 L348,342 '
            f'L334,374 L292,374 L256,390 L220,374 L178,374 L164,342 L130,316 L142,278 L124,242 L148,212 L144,176 L178,166 L194,134 L228,142 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(218, 174, 28, 12, -24, 0.25),
            cel_shadow("M376,246 C384,316 342,374 256,386 C306,368 352,324 364,252 Z", 0.22),
            # Tiny pale front hands + fang mouth
            f'<ellipse cx="184" cy="326" rx="18" ry="14" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="328" cy="326" rx="18" ry="14" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            # Iconic giant crimson/sky-blue compound faceted radar eyes!
            f'<circle cx="206" cy="252" r="44" fill="{c2}" stroke="{S}" stroke-width="7.5"/>',
            f'<circle cx="306" cy="252" r="44" fill="{c2}" stroke="{S}" stroke-width="7.5"/>',
            f'<path d="M170,252 L242,252 M206,214 L206,290 M180,228 L232,276 M232,228 L180,276" stroke="{eye}" stroke-width="3.5" opacity="0.55"/>',
            f'<path d="M270,252 L342,252 M306,214 L306,290 M280,228 L332,276 M332,228 L280,276" stroke="{eye}" stroke-width="3.5" opacity="0.55"/>',
            '<circle cx="190" cy="236" r="9" fill="#ffffff" opacity="0.85"/><circle cx="290" cy="236" r="9" fill="#ffffff" opacity="0.85"/>',
            # Cute nose & twin tiny vampire fangs!
            f'<path d="M238,314 Q256,326 274,314" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
            f'<polygon points="244,318 249,332 254,319" fill="#ffffff" stroke="{S}" stroke-width="3"/>',
            f'<polygon points="258,319 263,332 268,318" fill="#ffffff" stroke="{S}" stroke-width="3"/>',
        ]
        return s

    if dex == 49:  # Venomoth: graceful broad-winged lilac/sky moth with triple head crest, powdery wing bands & segmented abdomen
        s += [
            # Broad sweeping upper butterfly/moth wings with wavy dust-band stripes!
            f'<path d="M242,216 C180,104 72,94 64,174 C60,236 124,274 228,256 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M270,216 C332,104 440,94 448,174 C452,236 388,274 284,256 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Lower scalloped hind wings
            f'<path d="M236,246 C154,248 92,286 112,334 C136,368 202,344 238,298 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M276,246 C358,248 420,286 400,334 C376,368 310,344 274,298 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Signature dark wing patterns & soft dusty bands
            f'<path d="M104,158 Q154,186 218,224 M94,202 Q154,218 216,240 M408,158 Q358,186 294,224 M418,202 Q358,218 296,240" '
            f'fill="none" stroke="{c2}" stroke-width="11" opacity="0.65" stroke-linecap="round"/>',
            f'<ellipse cx="142" cy="304" rx="22" ry="14" transform="rotate(-18 142 304)" fill="{c2}" opacity="0.55"/>',
            f'<ellipse cx="370" cy="304" rx="22" ry="14" transform="rotate(18 370 304)" fill="{c2}" opacity="0.55"/>',
            # Segmented deep-purple moth thorax & tapered abdomen
            f'<path d="M222,226 C214,296 226,374 256,406 C286,374 298,296 290,226 Z" fill="{c3}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M222,268 Q256,282 290,268 M226,306 Q256,320 286,306 M232,344 Q256,356 280,344" '
            f'fill="none" stroke="{c1}" stroke-width="6" stroke-linecap="round" opacity="0.85"/>',
            # Three iconic spiky forehead horn-crests!
            f'<polygon points="228,154 202,94 246,138" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="256,144 256,78 272,140" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="284,154 310,94 266,138" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Moth head + fierce luminous eyes + tiny folded insect forelegs
            f'<ellipse cx="256" cy="184" rx="46" ry="42" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            cel_highlight(240, 160, 14, 7, -18, 0.28),
            *fierce_eyes(232, 280, 184, w=24, h=14, iris=eye, sclera="#ffffff"),
            f'<path d="M224,234 L208,266 L224,284 M288,234 L304,266 L288,284" fill="none" stroke="{c1}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 50:  # Diglett: iconic glossy brown mole dome emerging from layered rocky earth crater with big glossy oval nose!
        s += [
            # Rear earth mound silhouette
            f'<path d="M108,386 C116,326 164,296 256,296 C348,296 396,326 404,386 Q342,412 256,414 Q170,412 108,386 Z" '
            f'fill="{c3}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Smooth dome-topped cylindrical Diglett body rising from earth!
            f'<path d="M174,344 L174,210 C174,132 338,132 338,210 L338,344 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_highlight(220, 178, 22, 34, 16, 0.28),
            cel_shadow("M332,202 L332,338 L294,342 C310,302 318,248 320,194 Z", 0.22),
            # Classic tall vertical oval Diglett eyes with crisp white highlight!
            f'<ellipse cx="222" cy="212" rx="11" ry="20" fill="{S}"/>',
            f'<ellipse cx="290" cy="212" rx="11" ry="20" fill="{S}"/>',
            '<ellipse cx="219" cy="204" rx="4" ry="7" fill="#ffffff"/>',
            '<ellipse cx="287" cy="204" rx="4" ry="7" fill="#ffffff"/>',
            # Iconic big glossy oval pink/sky-blue Diglett nose!
            f'<ellipse cx="256" cy="258" rx="36" ry="21" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            cel_highlight(242, 250, 14, 6, -12, 0.42),
            # Layered chiseled earth clumps & pebbles circling the base!
            f'<polygon points="104,388 134,334 188,354 226,336 274,358 324,334 374,356 408,388 358,412 256,416 154,412" '
            f'fill="{eye}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="148,392 178,364 218,394" fill="{c3}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<polygon points="292,394 330,362 364,394" fill="{c3}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="388" rx="28" ry="14" fill="{c3}" stroke="{S}" stroke-width="5"/>',
        ]
        return s

    if dex == 51:  # Dugtrio: trio of expressive staggered brown mole heads bursting from a jagged rocky crater!
        s += [
            # Broad background dirt crater
            f'<path d="M84,388 C98,324 160,294 256,294 C352,294 414,324 428,388 Q348,416 256,418 Q164,416 84,388 Z" '
            f'fill="{c3}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Tall center Diglett leader
            f'<path d="M198,342 L198,166 C198,96 314,96 314,166 L314,342 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(228, 144, 15, 24, 14, 0.28),
            # Left Diglett leaning slightly
            f'<path d="M116,358 L116,242 C116,182 216,182 216,242 L216,358 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(142, 224, 13, 20, 14, 0.26),
            # Right Diglett
            f'<path d="M296,358 L296,242 C296,182 396,182 396,242 L396,358 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(322, 224, 13, 20, 14, 0.26),
            # Tall vertical oval eyes on all 3 heads
            f'<ellipse cx="234" cy="176" rx="8" ry="15" fill="{S}"/><ellipse cx="278" cy="176" rx="8" ry="15" fill="{S}"/>',
            '<circle cx="232" cy="170" r="3" fill="#ffffff"/><circle cx="276" cy="170" r="3" fill="#ffffff"/>',
            f'<ellipse cx="146" cy="248" rx="7.5" ry="13" fill="{S}"/><ellipse cx="186" cy="248" rx="7.5" ry="13" fill="{S}"/>',
            '<circle cx="144" cy="243" r="2.6" fill="#ffffff"/><circle cx="184" cy="243" r="2.6" fill="#ffffff"/>',
            f'<ellipse cx="326" cy="248" rx="7.5" ry="13" fill="{S}"/><ellipse cx="366" cy="248" rx="7.5" ry="13" fill="{S}"/>',
            '<circle cx="324" cy="243" r="2.6" fill="#ffffff"/><circle cx="364" cy="243" r="2.6" fill="#ffffff"/>',
            # Three glossy pink/sky-blue noses!
            f'<ellipse cx="256" cy="214" rx="26" ry="15" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="166" cy="282" rx="23" ry="13.5" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="346" cy="282" rx="23" ry="13.5" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            cel_highlight(246, 208, 9, 4, -10, 0.42),
            cel_highlight(158, 276, 8, 3.5, -10, 0.42),
            cel_highlight(338, 276, 8, 3.5, -10, 0.42),
            # Foreground shattered rock rubble rim
            f'<polygon points="82,390 120,336 174,362 218,334 264,360 314,334 366,360 404,338 430,390 368,416 256,420 144,416" '
            f'fill="{eye}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="152,396 190,364 234,398" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<polygon points="282,398 324,364 362,396" fill="{c3}" stroke="{S}" stroke-width="5"/>',
        ]
        return s

    if dex == 54:  # Psyduck: lovable plump duck clutching its aching head, wide cream bill, 3 black hairs & dazed eyes!
        s += [
            # Short duck tail peeking behind right hip
            f'<polygon points="326,336 378,314 352,364" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Webbed cream duck feet
            f'<path d="M188,376 L168,410 L194,404 L214,414 L234,406 L228,374 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M324,376 L344,410 L318,404 L298,414 L278,406 L284,374 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Plump pear-shaped duck body
            f'<path d="M168,286 C158,348 190,392 256,394 C322,392 354,348 344,286 C334,242 178,242 168,286 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_shadow("M338,282 C352,340 318,386 256,392 C300,378 330,340 334,286 Z", 0.16),
            # Iconic 3 jet-black tuft hairs on crown!
            f'<path d="M240,122 L222,78 M256,118 L256,70 M272,122 L290,78" fill="none" stroke="{c3}" stroke-width="11" stroke-linecap="round"/>',
            # Round Psyduck head + wide duckbill + bewildered tiny-pupil eyes!
            f'<circle cx="256" cy="184" r="68" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_highlight(228, 146, 22, 11, -24, 0.32),
            # Both duck-flipper hands raised clutching its headache temples!
            f'<path d="M182,276 C140,262 128,220 156,196 C176,184 194,198 188,222 C184,242 186,258 196,268 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M330,276 C372,262 384,220 356,196 C336,184 318,198 324,222 C328,242 326,258 316,268 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Wide flat cream platypus-duck bill with nostrils
            f'<path d="M196,226 C198,200 314,200 316,226 C322,256 292,272 256,272 C220,272 190,256 196,226 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<circle cx="238" cy="222" r="4" fill="{S}"/><circle cx="274" cy="222" r="4" fill="{S}"/>',
            f'<path d="M214,246 Q256,258 298,246" fill="none" stroke="{S}" stroke-width="4.5" opacity="0.45" stroke-linecap="round"/>',
            # Classic blankly staring wide white Psyduck eyes with tiny dot pupils!
            f'<circle cx="222" cy="182" r="19" fill="#ffffff" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="290" cy="182" r="19" fill="#ffffff" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="222" cy="182" r="4.5" fill="{eye}"/><circle cx="290" cy="182" r="4.5" fill="{eye}"/>',
        ]
        return s

    if dex == 55:  # Golduck: athletic streamlined kappa-duck with 4 head spikes, blazing crimson forehead gem, webbed claws & tail
        s += [
            # Long tapered swimmer tail curving right
            f'<path d="M312,354 C374,360 416,324 416,282 C388,304 358,318 316,322 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Four swept-back hydrodynamic head spikes!
            f'<polygon points="222,136 184,74 246,122" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="246,126 242,58 268,122" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="266,126 278,60 288,128" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="290,136 328,76 280,126" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Athletic webbed feet
            f'<path d="M192,374 L172,412 L202,404 L224,414 L236,374 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M320,374 L340,412 L310,404 L288,414 L276,374 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Sleek swimmer torso
            f'<path d="M192,246 C174,306 188,378 256,390 C324,378 338,306 320,246 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_shadow("M318,256 C334,312 314,372 256,386 C292,370 314,324 312,262 Z", 0.19),
            # Muscular arms with signature pale-blue/pink webbed clawed hands!
            f'<path d="M192,260 C150,256 122,276 112,306 L140,302 L134,328 L164,312 L198,298 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M320,260 C362,256 390,276 400,306 L372,302 L378,328 L348,312 L314,298 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="112,306 140,302 134,328 158,312 146,290" fill="{c2}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<polygon points="400,306 372,302 378,328 354,312 366,290" fill="{c2}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            # Sculpted head + glowing ruby psychic gem + intense narrowed eyes + sharp swimmer bill
            f'<ellipse cx="256" cy="184" rx="60" ry="54" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_highlight(232, 152, 18, 9, -22, 0.28),
            f'<circle cx="256" cy="150" r="14" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            '<circle cx="251" cy="145" r="4.5" fill="#ffffff" opacity="0.85"/>',
            *fierce_eyes(224, 288, 184, w=30, h=15, iris="#dc2626", sclera=eye),
            f'<path d="M214,210 Q256,198 298,210 L282,248 Q256,258 230,248 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M226,226 Q256,236 286,226" fill="none" stroke="{S}" stroke-width="4" opacity="0.45"/>',
        ]
        return s

    if dex == 59:  # Arcanine: noble legendary tiger-hound with billowing cream mane, sweeping tail, black stripes & fierce stance
        s += [
            # Billowing fluffy cream flame-like tail!
            f'<path d="M332,294 C394,274 434,218 416,154 C392,164 384,142 368,148 C354,186 336,222 318,256 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M342,262 Q382,232 396,184" fill="none" stroke="{S}" stroke-width="4" opacity="0.35" stroke-linecap="round"/>',
            # Sturdy muscular hind & fore legs with fluffy cream ankle tufts!
            f'<path d="M160,318 L156,402 C156,412 198,412 204,402 L212,324 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M300,324 L308,402 C314,412 356,412 356,402 L352,318 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M148,376 L168,366 L184,382 L202,368 L210,392 L152,394 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<path d="M302,392 L310,368 L328,382 L344,366 L364,376 L360,394 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Powerful striped orange/gold hound body
            f'<path d="M148,274 C146,226 188,214 256,214 C324,214 366,226 364,274 C362,334 328,356 256,356 C184,356 150,334 148,274 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            # Bold jagged jet-black tiger stripes!
            f'<polygon points="174,230 198,224 188,284 166,274" fill="{c3}"/>',
            f'<polygon points="338,230 314,224 324,284 346,274" fill="{c3}"/>',
            f'<polygon points="164,344 198,334 196,356 164,362" fill="{c3}"/>',
            f'<polygon points="348,344 314,334 316,356 348,362" fill="{c3}"/>',
            # Voluminous sculpted cream lion-mane framing neck & chest!
            f'<path d="M168,202 L148,144 L192,150 L206,96 L256,122 L306,96 L320,150 L364,144 L344,202 '
            f'L358,256 L316,282 L292,324 L256,304 L220,324 L196,282 L154,256 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_shadow("M342,208 L354,254 L314,280 L292,318 L260,300 C294,286 326,254 334,210 Z", 0.14),
            # Pointed canine ears peeking through mane
            f'<polygon points="184,158 158,100 218,136" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="328,158 354,100 294,136" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="184,148 172,116 206,136" fill="{c3}"/>',
            f'<polygon points="328,148 340,116 306,136" fill="{c3}"/>',
            # Regal Arcanine head + forehead stripe + fierce noble eyes + muzzle
            f'<path d="M196,192 C196,144 316,144 316,192 C316,232 288,254 256,256 C224,254 196,232 196,192 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="246,148 256,178 266,148" fill="{c3}"/>',
            cel_highlight(228, 162, 18, 8, -20, 0.28),
            *fierce_eyes(226, 286, 192, w=28, h=15, iris=eye, sclera="#ffffff"),
            f'<polygon points="256,222 244,210 268,210" fill="{S}"/>',
            f'<path d="M228,236 Q256,248 284,236" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 60:  # Poliwag: beloved iconic cute blue tadpole with crisp white swirl belly, rosy oval lips, wide eyes & translucent tail!
        s += [
            # Flowing translucent tadpole fin tail with inner fin rib & gentle wave!
            f'<path d="M326,274 C382,250 434,264 432,306 C430,342 376,348 322,318 Z" '
            f'fill="{eye}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M332,294 C368,284 402,292 418,306 C394,316 364,316 330,308 Z" fill="{c2}" opacity="0.65"/>',
            f'<path d="M336,298 Q376,298 408,304" fill="none" stroke="{S}" stroke-width="4.5" opacity="0.45" stroke-linecap="round"/>',
            # Cute curved blue feet
            f'<path d="M180,368 C170,388 184,408 214,406 C236,404 242,386 232,368 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M312,368 C322,388 308,408 278,406 C256,404 250,386 260,368 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Iconic adorable round blue Poliwag body + silky cel-shading!
            f'<circle cx="246" cy="276" r="104" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            cel_highlight(202, 214, 30, 14, -28, 0.34),
            cel_shadow("M344,256 C352,320 310,376 246,378 C298,364 334,320 338,260 Z", 0.18),
            # Iconic off-white belly patch + bold clean hypnotic swirl!
            f'<circle cx="246" cy="298" r="64" fill="{c2}" stroke="{S}" stroke-width="6.5"/>',
            f'<path d="M246,298 m-36,0 a36,36 0 1,1 72,0 a25,25 0 1,1 -50,0 a14,14 0 1,1 28,0 a5,5 0 1,1 -10,0" '
            f'fill="none" stroke="{S}" stroke-width="8.5" stroke-linecap="round"/>',
            # Beloved big bright round eyes perched atop the head!
            f'<circle cx="208" cy="182" r="27" fill="#ffffff" stroke="{S}" stroke-width="7.5"/>',
            f'<circle cx="284" cy="182" r="27" fill="#ffffff" stroke="{S}" stroke-width="7.5"/>',
            f'<circle cx="212" cy="184" r="12.5" fill="{S}"/><circle cx="280" cy="184" r="12.5" fill="{S}"/>',
            '<circle cx="206" cy="177" r="4.8" fill="#ffffff"/><circle cx="274" cy="177" r="4.8" fill="#ffffff"/>',
            '<circle cx="218" cy="190" r="2.2" fill="#ffffff" opacity="0.85"/><circle cx="286" cy="190" r="2.2" fill="#ffffff" opacity="0.85"/>',
            # Adorable glossy rosy-pink oval Poliwag lips!
            f'<ellipse cx="246" cy="222" rx="22" ry="13" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            cel_highlight(238, 217, 7, 3, -12, 0.45),
        ]
        return s

    if dex == 61:  # Poliwhirl: beloved iconic bipedal blue frog with crisp belly swirl, wide perched eyes & white boxing gloves!
        s += [
            # Sturdy curved blue feet
            f'<path d="M180,368 C170,392 184,412 218,410 C240,408 244,388 234,368 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M332,368 C342,392 328,412 294,410 C272,408 268,388 278,368 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Expressive blue upper arms connecting cleanly to boxing gloves
            f'<path d="M174,256 C146,256 130,270 132,296 L166,304 C174,292 182,276 184,264 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M338,256 C366,256 382,270 380,296 L346,304 C338,292 330,276 328,264 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Iconic round sapphire-blue Poliwhirl body + clean cel-shading!
            f'<circle cx="256" cy="276" r="106" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            cel_highlight(210, 214, 30, 14, -26, 0.34),
            cel_shadow("M356,256 C364,322 320,378 256,380 C308,366 344,322 350,260 Z", 0.18),
            # Iconic crisp off-white belly patch + bold hypnotic swirl!
            f'<circle cx="256" cy="296" r="68" fill="{c2}" stroke="{S}" stroke-width="6.5"/>',
            f'<path d="M256,296 m-40,0 a40,40 0 1,1 80,0 a27,27 0 1,1 -54,0 a15,15 0 1,1 30,0 a5,5 0 1,1 -10,0" '
            f'fill="none" stroke="{c3}" stroke-width="9" stroke-linecap="round"/>',
            # Beloved big wide sparkling eyes perched atop head!
            f'<circle cx="216" cy="176" r="28" fill="#ffffff" stroke="{S}" stroke-width="7.5"/>',
            f'<circle cx="296" cy="176" r="28" fill="#ffffff" stroke="{S}" stroke-width="7.5"/>',
            f'<circle cx="220" cy="178" r="13" fill="{S}"/><circle cx="292" cy="178" r="13" fill="{S}"/>',
            '<circle cx="214" cy="171" r="5" fill="#ffffff"/><circle cx="286" cy="171" r="5" fill="#ffffff"/>',
            '<circle cx="226" cy="184" r="2.3" fill="#ffffff" opacity="0.85"/><circle cx="298" cy="184" r="2.3" fill="#ffffff" opacity="0.85"/>',
            # Signature white boxing gloves with cute thumb notch & cool blue cuff trim!
            f'<path d="M118,256 C94,262 88,296 106,318 C126,334 156,326 164,302 C170,282 154,254 134,256 C132,246 118,246 118,256 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M394,256 C418,262 424,296 406,318 C386,334 356,326 348,302 C342,282 358,254 378,256 C380,246 394,246 394,256 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M148,266 Q162,284 152,306" fill="none" stroke="{eye}" stroke-width="8" stroke-linecap="round"/>',
            f'<path d="M364,266 Q350,284 360,306" fill="none" stroke="{eye}" stroke-width="8" stroke-linecap="round"/>',
            cel_highlight(116, 276, 10, 6, -24, 0.45),
            cel_highlight(396, 276, 10, 6, 24, 0.45),
        ]
        return s

    if dex == 62:  # Poliwrath: muscular brawler frog with broad shoulders, angry brow eyes, spiral belly & heavy power fists!
        s += [
            # Wide grounded muscular legs & feet
            f'<path d="M174,352 C158,382 168,412 212,414 L238,412 C242,390 238,366 222,356 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M338,352 C354,382 344,412 300,414 L274,412 C270,390 274,366 290,356 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Massive bulging muscular biceps & shoulders!
            f'<path d="M178,216 C132,208 104,234 114,274 L164,284 C178,266 184,242 184,224 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M334,216 C380,208 408,234 398,274 L348,284 C334,266 328,242 328,224 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Broad athletic frog torso
            f'<path d="M150,266 C144,196 190,164 256,164 C322,164 368,196 362,266 C358,342 320,384 256,386 C192,384 154,342 150,266 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9"/>',
            # Shoulder muscle definition arcs in lighter tone (`eye`)
            f'<path d="M172,226 Q194,202 224,204 M340,226 Q318,202 288,204" fill="none" stroke="{eye}" stroke-width="8" opacity="0.65" stroke-linecap="round"/>',
            cel_shadow("M356,246 C364,322 322,378 256,384 C308,368 344,320 350,252 Z", 0.20),
            # Crisp off-white spiral belly!
            f'<circle cx="256" cy="298" r="68" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<path d="M256,298 m-40,0 a40,40 0 1,1 80,0 a27,27 0 1,1 -54,0 a15,15 0 1,1 30,0 a5,5 0 1,1 -10,0" '
            f'fill="none" stroke="{c3}" stroke-width="9.5" stroke-linecap="round"/>',
            # Fierce half-hooded brawler eyes on upper ridge!
            f'<path d="M188,164 L244,186 L236,208 C210,214 188,202 188,164 Z" fill="#ffffff" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M324,164 L268,186 L276,208 C302,214 324,202 324,164 Z" fill="#ffffff" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<circle cx="216" cy="192" r="9.5" fill="{S}"/><circle cx="296" cy="192" r="9.5" fill="{S}"/>',
            '<circle cx="213" cy="188" r="3.2" fill="#ffffff"/><circle cx="293" cy="188" r="3.2" fill="#ffffff"/>',
            # Heavy heavyweight white boxing fists with blue/green wrist bands & knuckle lines!
            f'<path d="M98,244 C72,256 68,298 92,324 C118,342 154,332 162,300 C166,274 148,242 122,244 C116,232 100,234 98,244 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M414,244 C440,256 444,298 420,324 C394,342 358,332 350,300 C346,274 364,242 390,244 C396,232 412,234 414,244 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M142,262 Q158,286 146,314 M370,262 Q354,286 366,314" fill="none" stroke="{eye}" stroke-width="9" stroke-linecap="round"/>',
            f'<path d="M98,284 L118,288 M102,304 L122,306 M414,284 L394,288 M410,304 L390,306" stroke="{S}" stroke-width="4.5" opacity="0.45" stroke-linecap="round"/>',
        ]
        return s

    if dex == 63:  # Abra: levitating meditating psychic fox with brown armor plates, thick banded tail & serene closed eyes
        s += [
            # Long thick banded psychic tail curving behind
            f'<path d="M304,348 C374,358 422,314 412,260 C398,238 370,254 368,286 C356,310 330,322 302,320 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M366,282 Q388,284 404,298" fill="none" stroke="{c2}" stroke-width="14" stroke-linecap="round"/>',
            # Cross-legged floating meditation legs & feet
            f'<path d="M196,348 C166,360 166,396 206,402 L248,392 L242,364 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M316,348 C346,360 346,396 306,402 L264,392 L270,364 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Slender torso with brown armored chest & shoulder pauldrons!
            f'<path d="M204,252 C192,302 204,366 256,374 C308,366 320,302 308,252 Z" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M202,254 L310,254 L296,326 Q256,340 216,326 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M214,290 Q256,302 298,290" fill="none" stroke="{S}" stroke-width="4.5" opacity="0.5"/>',
            # Folded meditating arms with brown shoulder pads
            f'<path d="M204,264 C166,274 158,312 192,332 C210,336 226,326 228,312 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M308,264 C346,274 354,312 320,332 C302,336 286,326 284,312 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<ellipse cx="192" cy="264" rx="18" ry="14" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            f'<ellipse cx="320" cy="264" rx="18" ry="14" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            # Tall pointed fox ears + angular geometric fox head!
            f'<polygon points="196,170 158,86 238,136" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="316,170 354,86 274,136" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="194,154 174,108 220,138" fill="{c3}"/>',
            f'<polygon points="318,154 338,108 292,138" fill="{c3}"/>',
            f'<path d="M188,162 C202,130 310,130 324,162 C326,204 298,244 256,258 C214,244 186,204 188,162 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(232, 152, 22, 9, -18, 0.34),
            # Signature serene closed meditating slit eyes + calm smile!
            f'<path d="M206,196 L244,206 M306,196 L268,206" fill="none" stroke="{eye}" stroke-width="7.5" stroke-linecap="round"/>',
            f'<path d="M244,234 Q256,242 268,234" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 64:  # Kadabra: psychic fox sage with crimson forehead star, wavy belly marks, grand mustache, fluffy tail & bent silver spoon!
        s += [
            # Massive fluffy banded fox tail curving right!
            f'<path d="M312,350 C384,362 436,314 422,252 C406,222 364,238 354,274 C344,302 326,314 306,316 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M358,278 Q386,282 406,304" fill="none" stroke="{c2}" stroke-width="18" stroke-linecap="round"/>',
            # Legs & feet
            f'<path d="M200,356 L186,406 L224,408 L238,364 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M312,356 L326,406 L288,408 L274,364 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Armored psychic torso with crimson Zener wave markings on belly!
            f'<path d="M202,244 C190,302 204,368 256,376 C308,368 322,302 310,244 Z" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M202,244 L310,244 L298,308 Q256,322 214,308 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M226,332 Q242,322 256,332 Q270,342 286,332 M230,352 Q244,344 256,352 Q268,360 282,352" '
            f'fill="none" stroke="{c3}" stroke-width="5.5" stroke-linecap="round"/>',
            # Bent telekinetic silver spoon held up in left hand!
            f'<path d="M140,334 L144,236 Q146,220 138,204" fill="none" stroke="{S}" stroke-width="16" stroke-linecap="round"/>',
            f'<path d="M140,334 L144,236 Q146,220 138,204" fill="none" stroke="{eye}" stroke-width="8" stroke-linecap="round"/>',
            f'<ellipse cx="136" cy="184" rx="20" ry="30" transform="rotate(-14 136 184)" fill="{eye}" stroke="{S}" stroke-width="6.5"/>',
            cel_highlight(128, 174, 7, 13, -14, 0.50),
            # Arms + shoulder pauldrons
            f'<path d="M204,260 L148,284 L160,312 L212,292 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M308,260 L356,288 L342,314 L298,292 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<ellipse cx="194" cy="256" rx="20" ry="15" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="318" cy="256" rx="20" ry="15" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            # Tall fox ears + angular head + crimson 5-point forehead star + sweeping handlebar mustache!
            f'<polygon points="196,160 156,74 238,128" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="316,160 356,74 274,128" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M190,158 C202,126 310,126 322,158 C324,202 296,240 256,252 C216,240 188,202 190,158 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="256,144 263,160 280,162 267,172 271,188 256,179 241,188 245,172 232,162 249,160" fill="{c3}" stroke="{S}" stroke-width="2.5"/>',
            *fierce_eyes(224, 288, 198, w=26, h=13, iris="#1e293b", sclera="#ffffff"),
            f'<path d="M244,224 L154,254 L188,264 L250,242 Z" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M268,224 L358,254 L324,264 L262,242 Z" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 66:  # Machop: heroic muscular blue-grey/green martial-artist with 3 cream head crests, rib lines, tail & flexed fists!
        s += [
            # Short reptilian fighter tail peeking right
            f'<path d="M302,344 C354,352 388,326 384,296 C358,312 332,320 304,322 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Sturdy athletic fighter legs
            f'<path d="M196,342 L182,406 C192,414 226,414 234,404 L240,348 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M316,342 L330,406 C320,414 286,414 278,404 L272,348 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Muscular V-tapered martial arts torso with iconic side rib-ridge scars!
            f'<path d="M188,246 C182,298 196,358 256,368 C316,358 330,298 324,246 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M214,274 Q256,288 298,274 M200,302 L226,306 M202,322 L226,324 M312,302 L286,306 M310,322 L286,324" '
            f'fill="none" stroke="{c3}" stroke-width="5.5" stroke-linecap="round"/>',
            cel_shadow("M318,254 C328,304 308,354 256,366 C290,350 312,312 312,258 Z", 0.18),
            # Heroic flexed fighter arms with clenched fists!
            f'<path d="M190,256 C146,254 118,236 126,202 C142,196 158,204 162,226 L196,240 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="142" cy="196" r="22" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            f'<path d="M322,256 C366,254 394,236 386,202 C370,196 354,204 350,226 L316,240 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="370" cy="196" r="22" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            # Iconic 3 pale-yellow parallel ridge crests atop Machop's head!
            f'<path d="M214,142 C202,94 228,84 242,126 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M242,132 C242,74 270,74 270,132 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M298,142 C310,94 284,84 270,126 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Determined Machop head + fierce crimson eyes + confident grin
            f'<path d="M192,184 C192,134 222,120 256,120 C290,120 320,134 320,184 C320,228 292,250 256,252 C220,250 192,228 192,184 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_highlight(228, 148, 20, 9, -22, 0.30),
            *fierce_eyes(224, 288, 186, w=30, h=17, iris=eye, sclera="#fef08a"),
            f'<path d="M226,222 Q256,238 286,222" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 69:  # Bellsprout: swaying slender vine stem with twin green leaf-arms, golden bell-bulb head & rosy puckered O-lips!
        s += [
            # Slender S-curved vine stem & forked root-legs!
            f'<path d="M256,222 C242,276 274,316 256,356" fill="none" stroke="{S}" stroke-width="22" stroke-linecap="round"/>',
            f'<path d="M256,222 C242,276 274,316 256,356" fill="none" stroke="{eye}" stroke-width="11" stroke-linecap="round"/>',
            f'<path d="M256,352 C230,378 202,396 184,404 M256,352 C282,378 310,396 328,404" '
            f'fill="none" stroke="{S}" stroke-width="20" stroke-linecap="round"/>',
            f'<path d="M256,352 C230,378 202,396 184,404 M256,352 C282,378 310,396 328,404" '
            f'fill="none" stroke="{eye}" stroke-width="10" stroke-linecap="round"/>',
            # Broad lush green leaf-arms extending gracefully from the stem!
            f'<path d="M248,292 C196,262 128,274 114,314 C156,336 212,332 252,306 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M264,292 C316,262 384,274 398,314 C356,336 300,332 260,306 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M138,310 Q188,302 240,300 M374,310 Q324,302 272,300" fill="none" stroke="{S}" stroke-width="4" opacity="0.45" stroke-linecap="round"/>',
            # Green calyx cap atop the yellow bell-bulb head
            f'<path d="M226,112 C244,90 278,94 294,116 L264,132 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Classic golden-yellow bell-shaped bulbous head tilted cheekily!
            f'<path d="M188,166 C188,112 224,98 264,104 C312,110 334,148 326,196 C318,236 286,252 246,248 C202,242 188,208 188,166 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(232, 134, 24, 11, -24, 0.36),
            cel_shadow("M322,162 C328,206 296,246 248,246 C284,234 310,204 316,164 Z", 0.16),
            # Expressive bead eyes + iconic protruding rosy pink O-trumpet mouth!
            *dot_eyes(228, 286, 162, r=10, color=S),
            f'<ellipse cx="256" cy="212" rx="34" ry="26" fill="{c3}" stroke="{S}" stroke-width="7.5"/>',
            f'<ellipse cx="256" cy="212" rx="18" ry="13" fill="#450a0a" stroke="{S}" stroke-width="4.5"/>',
            cel_highlight(242, 198, 10, 4, -14, 0.42),
        ]
        return s

    if dex == 70:  # Weepinbell: hanging golden-yellow pitcher plant with hooked stem, twin green side leaves, wide eyes & pink rimmed mouth!
        s += [
            # Curled hanging vine hook rising from top of bell
            f'<path d="M256,120 C256,74 316,66 324,104 C328,126 304,134 296,118" '
            f'fill="none" stroke="{S}" stroke-width="20" stroke-linecap="round"/>',
            f'<path d="M256,120 C256,74 316,66 324,104 C328,126 304,134 296,118" '
            f'fill="none" stroke="{c2}" stroke-width="10" stroke-linecap="round"/>',
            # Twin flapping leafy green side wings!
            f'<path d="M168,248 C108,214 78,256 96,304 C122,324 156,314 176,288 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M344,248 C404,214 434,256 416,304 C390,324 356,314 336,288 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M108,284 L164,274 M404,284 L348,274" stroke="{S}" stroke-width="4.5" opacity="0.45" stroke-linecap="round"/>',
            # Bulbous golden bell-pitcher body!
            f'<path d="M158,274 C156,162 198,116 256,116 C314,116 356,162 354,274 C354,348 318,388 256,392 C194,388 158,348 158,274 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Organic pitcher spots on upper dome
            f'<ellipse cx="206" cy="176" rx="16" ry="11" fill="#ca8a04" opacity="0.6"/>',
            f'<ellipse cx="308" cy="184" rx="14" ry="10" fill="#ca8a04" opacity="0.6"/>',
            f'<circle cx="256" cy="148" r="10" fill="#ca8a04" opacity="0.6"/>',
            cel_highlight(214, 162, 26, 13, -24, 0.34),
            cel_shadow("M348,244 C356,322 318,382 256,390 C306,374 338,322 342,248 Z", 0.18),
            # Iconic wide-rimmed rosy pink open pitcher mouth at base!
            f'<path d="M174,334 C196,296 316,296 338,334 C346,368 308,396 256,396 C204,396 166,368 174,334 Z" '
            f'fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="348" rx="54" ry="26" fill="#450a0a" stroke="{S}" stroke-width="5.5"/>',
            # Wide startled/mischievous eyes on lower cheeks!
            *cute_eyes(206, 306, 256, r=19, iris=eye, sclera="#ffffff"),
        ]
        return s

    if dex == 71:  # Victreebel: fierce carnivorous hanging pitcher with huge emerald leaf-lid, curling whip-vine, pink/blue fanged mouth & glare!
        s += [
            # Long trailing whip-vine curving gracefully from pitcher base!
            f'<path d="M286,386 C356,412 426,376 426,304 C426,264 394,254 388,280" '
            f'fill="none" stroke="{S}" stroke-width="18" stroke-linecap="round"/>',
            f'<path d="M286,386 C356,412 426,376 426,304 C426,264 394,254 388,280" '
            f'fill="none" stroke="{c2}" stroke-width="9" stroke-linecap="round"/>',
            f'<polygon points="386,274 366,246 406,256 396,288" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Twin flared side leaves
            f'<path d="M168,268 C108,244 82,282 104,326 C132,338 164,326 180,302 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M344,268 C404,244 430,282 408,326 C380,338 348,326 332,302 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Deep yellow spotted carnivorous pitcher body!
            f'<path d="M158,204 C150,298 184,386 256,396 C328,386 362,298 354,204 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="204" cy="316" rx="18" ry="12" fill="{eye}" opacity="0.65"/>',
            f'<ellipse cx="308" cy="318" rx="18" ry="12" fill="{eye}" opacity="0.65"/>',
            f'<circle cx="256" cy="356" r="13" fill="{eye}" opacity="0.65"/>',
            cel_shadow("M346,232 C354,312 318,382 256,394 C306,376 336,316 340,236 Z", 0.18),
            # Iconic gaping rosy-red / shiny sky-blue thick rimmed pitcher maw + sharp fangs!
            f'<ellipse cx="256" cy="204" rx="108" ry="52" fill="{c3}" stroke="{S}" stroke-width="8.5"/>',
            f'<ellipse cx="256" cy="204" rx="82" ry="34" fill="#450a0a" stroke="{S}" stroke-width="6"/>',
            f'<polygon points="204,224 218,196 232,226" fill="#ffffff" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<polygon points="280,226 294,196 308,224" fill="#ffffff" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            # Huge sculpted emerald leaf-lid arching over the maw!
            f'<path d="M256,160 C216,90 144,68 120,108 C144,142 204,166 256,162 C308,166 368,142 392,108 C368,68 296,90 256,160 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M148,112 Q204,136 256,154 Q308,136 364,112" fill="none" stroke="{S}" stroke-width="4.5" opacity="0.45" stroke-linecap="round"/>',
            cel_highlight(200, 108, 22, 8, -14, 0.28),
            # Fierce predator glare right below the rim!
            *fierce_eyes(212, 300, 274, w=34, h=17, iris="#1e293b", sclera="#ffffff"),
        ]
        return s

    if dex == 72:  # Tentacool: glowing translucent jellyfish dome with 3 giant ruby/emerald gems, dark visor & twin whipping tentacles!
        s += [
            # Twin long flowing S-curved stinging tentacles!
            f'<path d="M222,292 C192,334 152,356 168,396 C178,414 202,406 206,386 C208,362 224,334 238,298 Z" '
            f'fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M290,292 C320,334 360,356 344,396 C334,414 310,406 306,386 C304,362 288,334 274,298 Z" '
            f'fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M174,364 L196,368 M338,364 L316,368" stroke="{c2}" stroke-width="6" stroke-linecap="round"/>',
            # Sculpted sky-blue / violet jellyfish bell dome!
            f'<path d="M158,214 C150,118 198,74 256,74 C314,74 362,118 354,214 C346,246 318,266 256,266 C194,266 166,246 158,214 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_highlight(224, 114, 24, 12, -22, 0.36),
            cel_shadow("M348,174 C354,226 318,262 256,264 C306,250 338,220 342,176 Z", 0.18),
            # Iconic giant ruby-red (or emerald shiny) translucent crystal domes on both sides & forehead!
            f'<ellipse cx="164" cy="186" rx="30" ry="44" transform="rotate(-12 164 186)" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="348" cy="186" rx="30" ry="44" transform="rotate(12 348 186)" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="126" rx="22" ry="30" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            cel_highlight(154, 168, 9, 14, -14, 0.48),
            cel_highlight(338, 168, 9, 14, 14, 0.48),
            cel_highlight(248, 114, 7, 10, -14, 0.50),
            # Deep ocean-blue lower face collar + sharp glowing yellow eyes!
            f'<path d="M188,236 C206,220 306,220 324,236 C324,282 296,306 256,306 C216,306 188,282 188,236 Z" '
            f'fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            *fierce_eyes(224, 288, 256, w=30, h=15, iris="#0f172a", sclera=eye),
            f'<path d="M242,286 L256,296 L270,286" fill="none" stroke="{c1}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 73:  # Tentacruel: towering deep-sea jellyfish sovereign with huge crowned ruby/emerald orbs, beak collar & 6 sweeping tentacles!
        s += [
            # Six sprawling undulating abyssal tentacles fanning outward!
            f'<path d="M196,294 C146,320 96,338 92,386 C110,402 134,384 148,358 C166,334 186,318 206,308 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M316,294 C366,320 416,338 420,386 C402,402 378,384 364,358 C346,334 326,318 306,308 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M222,306 C192,354 166,386 182,414 C202,418 214,394 222,366 C230,342 238,322 242,308 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M290,306 C320,354 346,386 330,414 C310,418 298,394 290,366 C282,342 274,322 270,308 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M244,312 C238,360 242,398 256,418 C270,398 274,360 268,312 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Glowing crimson/green suction rings on outer tentacles
            f'<circle cx="122" cy="364" r="7" fill="{c2}" stroke="{S}" stroke-width="3.5"/>',
            f'<circle cx="390" cy="364" r="7" fill="{c2}" stroke="{S}" stroke-width="3.5"/>',
            # Huge domed umbrella cap + billowing side fins!
            f'<path d="M108,216 C100,112 164,66 256,66 C348,66 412,112 404,216 C378,246 326,256 256,256 C186,256 134,246 108,216 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Iconic colossal glowing central ruby/emerald crystal orb + twin side crystal orbs!
            f'<ellipse cx="256" cy="144" rx="52" ry="44" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="144" cy="196" rx="28" ry="34" transform="rotate(-16 144 196)" fill="{c2}" stroke="{S}" stroke-width="7.5"/>',
            f'<ellipse cx="368" cy="196" rx="28" ry="34" transform="rotate(16 368 196)" fill="{c2}" stroke="{S}" stroke-width="7.5"/>',
            cel_highlight(236, 126, 18, 12, -20, 0.48),
            cel_highlight(136, 184, 8, 11, -16, 0.46),
            cel_highlight(360, 184, 8, 11, 16, 0.46),
            cel_shadow("M396,174 C404,224 358,252 256,254 C326,242 378,218 390,178 Z", 0.20),
            # Armored navy face collar with dual lower pincer-beak points & piercing fierce yellow eyes!
            f'<path d="M174,236 C202,216 310,216 338,236 L328,298 L288,318 L272,296 L256,314 L240,296 L224,318 L184,298 Z" '
            f'fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            *fierce_eyes(222, 290, 256, w=34, h=16, iris="#dc2626", sclera=eye),
            f'<polygon points="244,284 256,304 268,284" fill="{c1}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 74:  # Geodude: chiseled angular floating boulder with thick rocky brow, muscular rocky arms & clenched five-finger fists!
        s += [
            # Strong sculpted rocky arms flexing outward!
            f'<path d="M174,264 L118,242 L94,284 L128,312 L182,296 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M338,264 L394,242 L418,284 L384,312 L330,296 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Massive clenched rocky fists!
            f'<path d="M62,256 L104,232 L128,268 L112,318 L68,312 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M450,256 L408,232 L384,268 L400,318 L444,312 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M74,274 L106,274 M76,294 L108,294 M438,274 L406,274 M436,294 L404,294" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
            # Chiseled faceted polygonal boulder torso/head (NOT a plain circle!)
            f'<polygon points="184,186 244,148 318,162 356,222 346,306 286,350 212,346 164,296 158,232" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Geometric rock highlight & dark shadow facets for real 3D mineral volume!
            f'<polygon points="184,186 244,148 274,186 206,214" fill="{c3}" opacity="0.65"/>',
            f'<polygon points="346,306 286,350 258,312 318,274" fill="{c2}" opacity="0.72"/>',
            f'<polygon points="212,346 164,296 208,286 242,324" fill="{c2}" opacity="0.52"/>',
            # Cracked mineral fissure lines
            f'<path d="M244,152 L252,188 L284,196 M166,242 L192,256 M346,238 L322,252" fill="none" stroke="{S}" stroke-width="4.5" opacity="0.5" stroke-linecap="round"/>',
            cel_highlight(228, 178, 22, 10, -24, 0.32),
            # Iconic heavy overhanging rocky brow ridge + fierce eyes + wide grin!
            f'<path d="M188,224 L238,242 L256,232 L274,242 L324,224 L318,208 L256,222 L194,208 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            *fierce_eyes(220, 292, 246, w=32, h=17, iris=eye, sclera="#ffffff"),
            f'<path d="M214,294 Q256,316 298,294" fill="none" stroke="{S}" stroke-width="7" stroke-linecap="round"/>',
        ]
        return s

    if dex == 75:  # Graveler: craggy four-armed rolling boulder giant with heavy legs, faceted rock plates, crossed lower arms & intense scowl!
        s += [
            # Heavy stumpy boulder legs
            f'<polygon points="180,348 236,348 226,412 172,412" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="276,348 332,348 340,412 286,412" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Massive upper rocky arms swinging outward!
            f'<path d="M158,224 L94,204 L74,254 L112,286 L162,262 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M354,224 L418,204 L438,254 L400,286 L350,262 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M84,234 L108,244 M82,256 L106,264 M428,234 L404,244 M430,256 L406,264" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
            # Massive craggy polygonal boulder body!
            f'<polygon points="168,142 256,102 344,142 384,226 364,328 296,374 216,374 148,328 128,226" '
            f'fill="{c1}" stroke="{S}" stroke-width="9.5" stroke-linejoin="round"/>',
            # Chiseled rock strata highlights & dark shadows!
            f'<polygon points="168,142 256,102 288,148 204,174" fill="{c3}" opacity="0.65"/>',
            f'<polygon points="364,328 296,374 274,324 342,276" fill="{c2}" opacity="0.72"/>',
            f'<polygon points="148,328 216,374 232,326 170,278" fill="{c2}" opacity="0.52"/>',
            f'<path d="M256,106 L248,154 L288,168 M152,226 L186,238 M360,226 L326,238" fill="none" stroke="{S}" stroke-width="5" opacity="0.55" stroke-linecap="round"/>',
            cel_highlight(232, 134, 24, 11, -20, 0.30),
            # Signature Graveler smaller second pair of arms folded across chest!
            f'<path d="M168,288 L228,274 L244,306 L188,324 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M344,288 L284,274 L268,306 L324,324 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Heavy jagged crag-brow + fierce Graveler eyes + grim mouth!
            f'<path d="M180,186 L240,206 L256,194 L272,206 L332,186 L322,166 L256,184 L190,166 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            *fierce_eyes(218, 294, 212, w=34, h=17, iris=eye, sclera="#ffffff"),
            f'<path d="M214,254 L236,246 L256,258 L276,246 L298,254" fill="none" stroke="{S}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>',
        ]
        return s

    return None
