"""
High-craft v4.3 cel-shaded SVG upgrades for Unova B failing species (#546–#599, 53 species;
#594 Alomomola is already upgraded in v43_priority.py):
  #546 Cottonee, #547 Whimsicott, #548 Petilil, #549 Lilligant, #550 Basculin,
  #551 Sandile, #552 Krokorok, #553 Krookodile, #554 Darumaka, #555 Darmanitan,
  #556 Maractus, #557 Dwebble, #558 Crustle, #559 Scraggy, #560 Scrafty,
  #561 Sigilyph, #562 Yamask, #563 Cofagrigus, #564 Tirtouga, #565 Carracosta,
  #566 Archen, #567 Archeops, #568 Trubbish, #569 Garbodor, #570 Zorua,
  #571 Zoroark, #572 Minccino, #573 Cinccino, #574 Gothita, #575 Gothorita,
  #576 Gothitelle, #577 Solosis, #578 Duosion, #579 Reuniclus, #580 Ducklett,
  #581 Swanna, #582 Vanillite, #583 Vanillish, #584 Vanilluxe, #585 Deerling,
  #586 Sawsbuck, #587 Emolga, #588 Karrablast, #589 Escavalier, #590 Foongus,
  #591 Amoonguss, #592 Frillish, #593 Jellicent, #595 Joltik, #596 Galvantula,
  #597 Ferroseed, #598 Ferrothorn, #599 Klink.

Every species strictly follows SVG_QUALITY_RULES.md:
  - >= 14 rich anatomical SVG primitives (>= 4 curved <path>/<polygon> silhouettes)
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
V43_PALETTE_OVERRIDES_UNOVA_B: Dict[int, dict] = {
    546: {"curated": True, "np": ("#1f3822", "#f8fafc", "#22c55e", "#f97316", "#ea580c"), "sp": ("#3a3016", "#fffbeb", "#f59e0b", "#facc15", "#ea580c")},
    547: {"curated": True, "np": ("#243820", "#f8fafc", "#8c5838", "#22c55e", "#f97316"), "sp": ("#1c2436", "#f8fafc", "#1e293b", "#38bdf8", "#f59e0b")},
    548: {"curated": True, "np": ("#22381c", "#a3e635", "#22c55e", "#fef9c3", "#ef4444"), "sp": ("#263820", "#bef264", "#4ade80", "#fefce8", "#38bdf8")},
    549: {"curated": True, "np": ("#1e3820", "#4ade80", "#ef4444", "#fef3c7", "#f59e0b"), "sp": ("#1e382c", "#6ee7b7", "#f472b6", "#fef9c3", "#38bdf8")},
    550: {"curated": True, "np": ("#1c3824", "#2f855a", "#ef4444", "#1e293b", "#ef4444"), "sp": ("#24381c", "#65a30d", "#f97316", "#334155", "#facc15")},
    551: {"curated": True, "np": ("#382c1c", "#c99663", "#1e293b", "#f472b6", "#facc15"), "sp": ("#3a3118", "#eab308", "#78350f", "#fda4af", "#38bdf8")},
    552: {"curated": True, "np": ("#382a1c", "#c2854d", "#1e293b", "#fef3c7", "#facc15"), "sp": ("#3a3016", "#d4a024", "#6b3e1f", "#fef9c3", "#38bdf8")},
    553: {"curated": True, "np": ("#3d1a1c", "#dc2626", "#1e293b", "#fef3c7", "#facc15"), "sp": ("#3a2e16", "#d4a017", "#6b3a1e", "#fef3c7", "#38bdf8")},
    554: {"curated": True, "np": ("#3d1c1c", "#ef4444", "#fef3c7", "#facc15", "#1e293b"), "sp": ("#3d1a2c", "#e11d6b", "#fff1f2", "#fde047", "#1e293b")},
    555: {"curated": True, "np": ("#3d1a18", "#dc2626", "#f97316", "#facc15", "#fef08a"), "sp": ("#381a38", "#a21caf", "#f43f5e", "#facc15", "#fde047")},
    556: {"curated": True, "np": ("#1f381e", "#22c55e", "#ec4899", "#facc15", "#facc15"), "sp": ("#1b382c", "#10b981", "#9333ea", "#fde047", "#facc15")},
    557: {"curated": True, "np": ("#38261a", "#f97316", "#a67c52", "#78492a", "#1e293b"), "sp": ("#3d1e1c", "#dc2626", "#b89060", "#5c3a21", "#1e293b")},
    558: {"curated": True, "np": ("#38251a", "#ea580c", "#b58352", "#7c4a26", "#1e293b"), "sp": ("#2c381c", "#84cc16", "#8c7a64", "#57534e", "#1e293b")},
    559: {"curated": True, "np": ("#3a3016", "#fde047", "#fef3c7", "#ef4444", "#1e293b"), "sp": ("#382c16", "#eab308", "#fde68a", "#f97316", "#1e293b")},
    560: {"curated": True, "np": ("#3d2216", "#f97316", "#dc2626", "#facc15", "#1e293b"), "sp": ("#26381c", "#65a30d", "#16a34a", "#fde047", "#1e293b")},
    561: {"curated": True, "np": ("#1e2636", "#1e293b", "#facc15", "#22c55e", "#38bdf8"), "sp": ("#36241c", "#7c4a26", "#facc15", "#ec4899", "#38bdf8")},
    562: {"curated": True, "np": ("#24222c", "#334155", "#facc15", "#ef4444", "#ef4444"), "sp": ("#1e283a", "#475569", "#cbd5e1", "#ef4444", "#ef4444")},
    563: {"curated": True, "np": ("#362c16", "#eab308", "#1d4ed8", "#1e293b", "#ef4444"), "sp": ("#202a3c", "#cbd5e1", "#3b82f6", "#1e293b", "#ef4444")},
    564: {"curated": True, "np": ("#162c45", "#38bdf8", "#1e3a5f", "#0284c7", "#1e293b"), "sp": ("#163642", "#22d3ee", "#0f4c5c", "#06b6d4", "#1e293b")},
    565: {"curated": True, "np": ("#162845", "#2563eb", "#1e293b", "#60a5fa", "#ef4444"), "sp": ("#163245", "#0ea5e9", "#164e63", "#67e8f9", "#ef4444")},
    566: {"curated": True, "np": ("#3a2818", "#facc15", "#ef4444", "#38bdf8", "#1e293b"), "sp": ("#3a3016", "#fde047", "#f97316", "#22c55e", "#1e293b")},
    567: {"curated": True, "np": ("#3a2818", "#facc15", "#dc2626", "#10b981", "#38bdf8"), "sp": ("#3d2418", "#fb923c", "#e11d48", "#38bdf8", "#facc15")},
    568: {"curated": True, "np": ("#1e3628", "#4d7c0f", "#166534", "#f472b6", "#f8fafc"), "sp": ("#16323d", "#0d9488", "#115e59", "#e879f9", "#f8fafc")},
    569: {"curated": True, "np": ("#243326", "#658042", "#1e4e5f", "#f472b6", "#facc15"), "sp": ("#163438", "#0d9488", "#1e3a8a", "#fb7185", "#fde047")},
    570: {"curated": True, "np": ("#24222c", "#3f4454", "#dc2626", "#1e293b", "#2dd4bf"), "sp": ("#1c283d", "#3f4454", "#38bdf8", "#1e293b", "#facc15")},
    571: {"curated": True, "np": ("#291e28", "#373c4a", "#dc2626", "#14b8a6", "#38bdf8"), "sp": ("#2b1e3d", "#373c4a", "#9333ea", "#facc15", "#facc15")},
    572: {"curated": True, "np": ("#282b36", "#cbd5e1", "#f8fafc", "#f472b6", "#334155"), "sp": ("#3d2632", "#f9a8d4", "#fff1f2", "#f43f5e", "#334155")},
    573: {"curated": True, "np": ("#2a2d36", "#f8fafc", "#cbd5e1", "#f472b6", "#334155"), "sp": ("#3a2c24", "#fef3c7", "#fda4af", "#fb7185", "#334155")},
    574: {"curated": True, "np": ("#242030", "#1e293b", "#f8fafc", "#c084fc", "#38bdf8"), "sp": ("#2c1e38", "#312e81", "#f8fafc", "#e879f9", "#38bdf8")},
    575: {"curated": True, "np": ("#221e2e", "#1e293b", "#f8fafc", "#a855f7", "#38bdf8"), "sp": ("#2a1c38", "#312e81", "#f8fafc", "#d946ef", "#60a5fa")},
    576: {"curated": True, "np": ("#1e1c2b", "#1e293b", "#f8fafc", "#a855f7", "#38bdf8"), "sp": ("#261a38", "#312e81", "#f8fafc", "#c084fc", "#60a5fa")},
    577: {"curated": True, "np": ("#1e3824", "#86efac", "#4ade80", "#facc15", "#1e293b"), "sp": ("#163838", "#5eead4", "#14b8a6", "#fde047", "#1e293b")},
    578: {"curated": True, "np": ("#1c3824", "#86efac", "#22c55e", "#facc15", "#1e293b"), "sp": ("#163640", "#67e8f9", "#06b6d4", "#fde047", "#1e293b")},
    579: {"curated": True, "np": ("#1a3824", "#86efac", "#22c55e", "#facc15", "#dc2626"), "sp": ("#163047", "#60a5fa", "#2563eb", "#facc15", "#ef4444")},
    580: {"curated": True, "np": ("#162f42", "#7dd3fc", "#0284c7", "#facc15", "#1e293b"), "sp": ("#35203d", "#f0abfc", "#a855f7", "#facc15", "#1e293b")},
    581: {"curated": True, "np": ("#192d42", "#f8fafc", "#38bdf8", "#facc15", "#1e293b"), "sp": ("#2b203d", "#f8fafc", "#c084fc", "#facc15", "#1e293b")},
    582: {"curated": True, "np": ("#182f45", "#f8fafc", "#7dd3fc", "#0284c7", "#1e293b"), "sp": ("#33203d", "#fdf4ff", "#f0abfc", "#a855f7", "#1e293b")},
    583: {"curated": True, "np": ("#182d45", "#f8fafc", "#7dd3fc", "#0284c7", "#1e293b"), "sp": ("#311e3d", "#faf5ff", "#d8b4fe", "#9333ea", "#1e293b")},
    584: {"curated": True, "np": ("#162c45", "#f8fafc", "#7dd3fc", "#0284c7", "#1e293b"), "sp": ("#2e1c3d", "#faf5ff", "#d8b4fe", "#7e22ce", "#1e293b")},
    585: {"curated": True, "np": ("#3d2432", "#f472b6", "#fef3c7", "#facc15", "#1e293b"), "sp": ("#3d2038", "#f9a8d4", "#fefce8", "#ec4899", "#1e293b")},
    586: {"curated": True, "np": ("#36281c", "#9a5b32", "#f472b6", "#fef3c7", "#1e293b"), "sp": ("#3a2e1c", "#c2854d", "#fb7185", "#fef9c3", "#1e293b")},
    587: {"curated": True, "np": ("#33301c", "#f8fafc", "#1e293b", "#facc15", "#1e293b"), "sp": ("#382c1c", "#f8fafc", "#8c5838", "#facc15", "#451a03")},
    588: {"curated": True, "np": ("#162a45", "#2563eb", "#facc15", "#1e293b", "#f8fafc"), "sp": ("#163834", "#14b8a6", "#fde047", "#134e4a", "#f8fafc")},
    589: {"curated": True, "np": ("#242836", "#cbd5e1", "#dc2626", "#2563eb", "#facc15"), "sp": ("#2a2438", "#e2e8f0", "#ec4899", "#6366f1", "#fde047")},
    590: {"curated": True, "np": ("#3d1c1c", "#ef4444", "#f8fafc", "#1e293b", "#f472b6"), "sp": ("#291e40", "#7e22ce", "#f8fafc", "#1e293b", "#f472b6")},
    591: {"curated": True, "np": ("#3d1a1c", "#dc2626", "#f8fafc", "#94a3b8", "#f472b6"), "sp": ("#291c40", "#7e22ce", "#f8fafc", "#a78bfa", "#f472b6")},
    592: {"curated": True, "np": ("#162f42", "#38bdf8", "#f8fafc", "#0284c7", "#ef4444"), "sp": ("#163834", "#2dd4bf", "#f8fafc", "#0d9488", "#ef4444")},
    593: {"curated": True, "np": ("#162c45", "#38bdf8", "#f8fafc", "#0284c7", "#facc15"), "sp": ("#163832", "#10b981", "#f8fafc", "#047857", "#fde047")},
    595: {"curated": True, "np": ("#3a3114", "#facc15", "#38bdf8", "#1e293b", "#0284c7"), "sp": ("#3d2b14", "#f59e0b", "#a855f7", "#1e293b", "#7c3aed")},
    596: {"curated": True, "np": ("#3a3014", "#facc15", "#8b5cf6", "#38bdf8", "#1e293b"), "sp": ("#3d2814", "#f59e0b", "#6d28d9", "#22d3ee", "#1e293b")},
    597: {"curated": True, "np": ("#222926", "#94a3b8", "#22c55e", "#475569", "#facc15"), "sp": ("#1c2a38", "#cbd5e1", "#38bdf8", "#334155", "#fde047")},
    598: {"curated": True, "np": ("#202b24", "#94a3b8", "#22c55e", "#15803d", "#facc15"), "sp": ("#36281c", "#d4a359", "#16a34a", "#dc2626", "#fde047")},
    599: {"curated": True, "np": ("#242936", "#94a3b8", "#cbd5e1", "#38bdf8", "#1e293b"), "sp": ("#383018", "#eab308", "#fde047", "#22c55e", "#1e293b")},
}


def build_v43_unova_b_body(dex: int, c1: str, c2: str, c3: str, eye: str) -> List[str] | None:
    S = OUTLINE
    s: List[str] = []

    if dex == 546:  # Cottonee: airy scalloped cotton boll + twin veined leaf-wings + green calyx + bright orange oval eyes
        s += [
            # Twin veined leaf wings sweeping out horizontally
            f'<path d="M168,266 C118,228 74,244 82,276 C92,306 144,304 176,284 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M102,270 Q134,264 166,274" fill="none" stroke="{S}" stroke-width="4" stroke-linecap="round"/>',
            f'<path d="M344,266 C394,228 438,244 430,276 C420,306 368,304 336,284 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M410,270 Q378,264 346,274" fill="none" stroke="{S}" stroke-width="4" stroke-linecap="round"/>',
            # Bottom green leaf-calyx pedestal
            f'<path d="M196,326 L224,376 L256,356 L288,376 L316,326 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Top crown fluff & scalloped cotton cloud silhouette
            f'<path d="M174,202 C142,208 136,256 154,284 C148,318 186,348 228,342 C244,352 268,352 284,342 C326,348 364,318 358,284 C376,256 370,208 338,202 C332,162 290,148 256,162 C222,148 180,162 174,202 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Top stem-tuft curl
            f'<path d="M242,164 C236,136 266,124 274,146 C278,156 268,164 256,164 Z" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Cel shading & soft cloud creases
            cel_shadow("M352,248 C358,298 320,342 256,344 C300,334 334,302 342,248 Z", 0.14),
            cel_highlight(214, 198, 30, 16, -24, 0.34),
            f'<path d="M188,214 Q202,226 196,240 M324,214 Q310,226 316,240" fill="none" stroke="{S}" stroke-width="3.5" opacity="0.28" stroke-linecap="round"/>',
            # Iconic tall oval orange eyes with crisp specular glints
            f'<ellipse cx="218" cy="260" rx="14" ry="22" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<ellipse cx="294" cy="260" rx="14" ry="22" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<ellipse cx="218" cy="264" rx="7" ry="11" fill="{eye}"/>',
            f'<ellipse cx="294" cy="264" rx="7" ry="11" fill="{eye}"/>',
            f'<circle cx="213" cy="250" r="4.5" fill="#ffffff"/>',
            f'<circle cx="289" cy="250" r="4.5" fill="#ffffff"/>',
            # Tiny cheerful cheek pips & smile
            f'<path d="M244,284 Q256,294 268,284" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 547:  # Whimsicott: mischievous wind-elf with massive billowing cotton cloud-mane, curled ram horns & green star-ruff
        s += [
            # Giant billowing cotton cloud-mane behind head & torso
            f'<path d="M126,238 C94,202 114,132 168,128 C184,78 244,62 288,88 C338,70 392,108 386,162 C424,186 418,256 376,282 C384,328 338,366 292,354 C272,374 240,374 220,354 C174,366 128,328 136,282 C104,268 102,252 126,238 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(218, 122, 42, 18, -18, 0.32),
            cel_shadow("M384,228 C388,292 346,352 276,360 C322,344 358,298 370,228 Z", 0.14),
            # Cotton puff curl seams
            f'<path d="M164,174 Q190,156 214,174 M304,168 Q332,154 354,176" fill="none" stroke="{S}" stroke-width="4" opacity="0.28" stroke-linecap="round"/>',
            # Small nimble elf torso & feet
            f'<ellipse cx="226" cy="382" rx="22" ry="15" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="286" cy="382" rx="22" ry="15" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<path d="M214,316 C206,358 224,380 256,380 C288,380 306,358 298,316 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Pointed green star-leaf neck collar
            f'<polygon points="184,302 222,346 256,322 290,346 328,302 288,294 256,282 224,294" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Tiny mischievous arms waving out
            f'<path d="M206,324 C178,318 168,338 186,350 C198,356 212,346 216,336 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M306,324 C334,318 344,338 326,350 C314,356 300,346 296,336 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Curled ram-like cheek horns with green tips
            f'<path d="M190,224 C146,192 126,232 148,262 C160,276 184,268 182,250" fill="none" stroke="{S}" stroke-width="24" stroke-linecap="round"/>',
            f'<path d="M190,224 C146,192 126,232 148,262 C160,276 184,268 182,250" fill="none" stroke="{c2}" stroke-width="13" stroke-linecap="round"/>',
            f'<circle cx="176" cy="248" r="8" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<path d="M322,224 C366,192 386,232 364,262 C352,276 328,268 330,250" fill="none" stroke="{S}" stroke-width="24" stroke-linecap="round"/>',
            f'<path d="M322,224 C366,192 386,232 364,262 C352,276 328,268 330,250" fill="none" stroke="{c2}" stroke-width="13" stroke-linecap="round"/>',
            f'<circle cx="336" cy="248" r="8" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            # Round brown/black elf face + cheeky smirk + bright orange eyes
            f'<ellipse cx="256" cy="252" rx="68" ry="54" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M220,210 C236,184 276,184 292,210 C274,202 238,202 220,210 Z" fill="{c1}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<ellipse cx="228" cy="248" rx="15" ry="12" fill="{eye}" stroke="{S}" stroke-width="4.5"/>',
            f'<ellipse cx="284" cy="248" rx="15" ry="12" fill="{eye}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="224" cy="244" r="4.5" fill="#ffffff"/>',
            f'<circle cx="280" cy="244" r="4.5" fill="#ffffff"/>',
            f'<path d="M236,274 Q256,290 276,274" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 548:  # Petilil: plump tear-drop onion-bulb sprite + 3 sprouting crown leaves + layered leafy skirt + cream face
        s += [
            # 3 curved sprouting crown leaves on top of head
            f'<path d="M256,162 C232,126 234,84 256,66 C278,84 280,126 256,162 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M242,168 C196,154 166,120 168,94 C202,94 232,126 246,166 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M270,168 C316,154 346,120 344,94 C310,94 280,126 266,166 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M256,152 L256,88 M236,156 L186,112 M276,156 L326,112" stroke="{S}" stroke-width="3.5" opacity="0.45" stroke-linecap="round"/>',
            # Tiny stubby green feet beneath skirt
            f'<ellipse cx="226" cy="388" rx="20" ry="14" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="286" cy="388" rx="20" ry="14" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            # Layered scalloped leaf-skirt wrapping bottom of bulb
            f'<path d="M150,308 C144,358 186,390 226,376 C244,394 268,394 286,376 C326,390 368,358 362,308 C346,274 320,264 256,264 C192,264 166,274 150,308 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Plump pear-shaped lime bulb head/torso
            f'<path d="M256,156 C308,158 344,210 344,274 C344,332 308,356 256,356 C204,356 168,332 168,274 C168,210 204,158 256,156 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_shadow("M338,248 C342,308 308,350 256,352 C298,342 324,306 330,248 Z", 0.16),
            cel_highlight(218, 198, 22, 12, -28, 0.30),
            # Cream oval face patch
            f'<ellipse cx="256" cy="266" rx="58" ry="50" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            # Side leaf-tuck cheek accents
            f'<path d="M174,312 Q212,332 256,326 Q300,332 338,312" fill="none" stroke="{c2}" stroke-width="10" stroke-linecap="round"/>',
            f'<path d="M174,312 Q212,332 256,326 Q300,332 338,312" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
            # Cute large vertical-oval eyes
            *cute_eyes(232, 280, 260, r=12.0, iris=eye, sclera="#ffffff", blush="#f472b6"),
            f'<path d="M248,288 Q256,294 264,288" fill="none" stroke="{S}" stroke-width="4" stroke-linecap="round"/>',
        ]
        return s

    if dex == 549:  # Lilligant: graceful floral dancer with layered tulip ballgown, sweeping leaf locks & vibrant crown flower
        s += [
            # Flowing emerald leaf-hair locks behind shoulders
            f'<path d="M214,196 C158,198 134,256 154,304 C174,284 196,262 214,242 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M298,196 C354,198 378,256 358,304 C338,284 316,262 298,242 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Outer billowing tulip ballgown skirt
            f'<path d="M196,266 C144,304 128,366 158,396 C194,414 232,398 256,412 C280,398 318,414 354,396 C384,366 368,304 316,266 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Inner layered light-cream tulip petals on gown
            f'<path d="M218,280 C192,326 190,374 218,398 C236,386 248,370 256,398 C264,370 276,386 294,398 C322,374 320,326 294,280 Z" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            cel_shadow("M356,316 C370,362 346,396 294,404 C328,390 348,360 346,316 Z", 0.16),
            # Leafy waist peplum collar + delicate folded leaf arms
            f'<path d="M204,260 L228,302 L256,284 L284,302 L308,260 Z" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M216,252 C192,262 184,296 206,306 C220,308 230,290 228,274 Z" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M296,252 C320,262 328,296 306,306 C292,308 282,290 284,274 Z" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Delicate cream-ivory head + emerald hair bangs
            f'<circle cx="256" cy="212" r="46" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M206,204 C212,162 298,162 306,204 C284,190 268,196 256,184 C244,196 228,190 206,204 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Iconic multi-petal crimson crown blossom perched slightly tilted on head
            f'<path d="M224,158 C184,142 182,94 224,96 C230,66 282,66 288,96 C330,94 328,142 288,158 C274,174 238,174 224,158 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="122" r="22" fill="{eye}" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="256" cy="122" r="9" fill="{c3}" stroke="{S}" stroke-width="3.5"/>',
            cel_highlight(234, 96, 16, 8, -22, 0.34),
            # Serene anime eyes & graceful smile
            *cute_eyes(236, 276, 214, r=10.5, iris=eye, sclera="#ffffff", blush="#f472b6"),
            f'<path d="M248,238 Q256,244 264,238" fill="none" stroke="{S}" stroke-width="4" stroke-linecap="round"/>',
        ]
        return s

    if dex == 550:  # Basculin: fierce streamlined piranha-bass with jagged red stripe, spiky dorsal crest & underbite fangs
        s += [
            # Forked spiky caudal tail fin (right side)
            f'<path d="M358,266 L432,202 L408,266 L438,324 L358,290 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M372,262 L416,226 M374,280 L418,306" stroke="{S}" stroke-width="4" opacity="0.45" stroke-linecap="round"/>',
            # Jagged top dorsal fin & ventral anal fin
            f'<polygon points="212,188 242,130 264,166 292,126 312,172 340,148 334,204" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="274,330 302,380 326,342 350,364 344,316" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Streamlined muscular bass body
            f'<path d="M88,262 C112,202 184,180 266,184 C326,188 368,224 380,268 C366,314 316,342 246,344 C172,346 112,320 88,262 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_shadow("M374,270 C356,318 300,342 224,342 C286,332 336,308 364,268 Z", 0.20),
            cel_highlight(210, 208, 52, 14, -8, 0.24),
            # Signature bold jagged stripe along lateral line
            f'<path d="M174,274 L210,248 L240,276 L276,246 L306,274 L344,254 L366,268 L342,292 L306,298 L274,276 L240,302 L208,280 L178,298 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Charcoal dorsal spots & gill slit
            f'<circle cx="242" cy="218" r="9" fill="{c3}"/>',
            f'<circle cx="288" cy="216" r="10" fill="{c3}"/>',
            f'<circle cx="328" cy="228" r="8" fill="{c3}"/>',
            f'<path d="M190,224 C178,256 182,292 198,314" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
            # Swept pectoral fin
            f'<path d="M214,296 L186,356 L246,344 L242,306 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Snarling underbite jaw with sharp white fangs
            f'<path d="M88,262 L152,276 L112,304 C92,296 82,280 88,262 Z" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<polygon points="104,268 112,286 122,270" fill="#ffffff" stroke="{S}" stroke-width="3.5"/>',
            f'<polygon points="124,274 134,290 142,276" fill="#ffffff" stroke="{S}" stroke-width="3.5"/>',
            # Fierce predator eye (profile left-facing)
            f'<polygon points="130,228 170,218 166,248 134,248" fill="#fef08a" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<circle cx="148" cy="236" r="8" fill="{eye}"/>',
            f'<circle cx="148" cy="236" r="3.5" fill="{S}"/>',
            f'<circle cx="144" cy="231" r="2.8" fill="#ffffff"/>',
        ]
        return s

    if dex == 551:  # Sandile: low-slung desert crocodile with black eye-mask, long banded snout, dorsal ridges & pink belly
        s += [
            # Curved striped crocodile tail sweeping back right
            f'<path d="M326,304 C384,306 426,274 432,238 C410,256 382,262 340,262 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M368,260 L380,294 M398,252 L406,278" stroke="{c2}" stroke-width="10" stroke-linecap="round"/>',
            # Sturdy reptilian legs with little white claws
            f'<path d="M190,336 L174,386 L216,386 L224,344 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M300,336 L292,386 L334,386 L334,344 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Low horizontal crocodile torso + pink underbelly
            f'<path d="M168,256 C214,234 316,238 352,276 C366,314 338,354 268,356 C198,358 158,330 168,256 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M188,326 Q258,348 334,328 C322,350 288,358 256,356 C216,356 196,344 188,326 Z" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            # Bold black crocodile saddle-stripes & spiky dorsal ridge
            f'<path d="M226,244 L236,314 M276,244 L286,314 M322,256 L326,308" stroke="{c2}" stroke-width="14" stroke-linecap="round"/>',
            f'<polygon points="222,240 236,216 250,242 270,214 286,242 308,220 320,250" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Raised blocky crocodile head + long tapered snout pointing left
            f'<path d="M174,238 C164,196 196,174 234,186 C252,196 258,236 244,264 C214,274 180,264 174,238 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M84,244 C92,216 144,210 194,218 L194,274 C144,278 96,274 84,244 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Black snout bands + nostrils + peeking teeth
            f'<path d="M118,218 L120,268 M152,216 L154,272" stroke="{c2}" stroke-width="11" stroke-linecap="round"/>',
            f'<circle cx="102" cy="232" r="4.5" fill="{S}"/>',
            f'<polygon points="104,264 110,276 118,266" fill="#ffffff" stroke="{S}" stroke-width="3"/>',
            f'<polygon points="134,268 140,280 148,268" fill="#ffffff" stroke="{S}" stroke-width="3"/>',
            cel_highlight(206, 198, 22, 9, -12, 0.26),
            # Iconic wraparound black sunglasses-membrane & raised crocodile eyes
            f'<path d="M168,200 C188,188 228,192 246,208 L240,236 C216,242 182,238 164,224 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<circle cx="188" cy="212" r="14" fill="{eye}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="222" cy="214" r="13" fill="{eye}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="186" cy="212" r="6" fill="{S}"/>',
            f'<circle cx="220" cy="214" r="5.5" fill="{S}"/>',
            f'<circle cx="183" cy="208" r="3" fill="#ffffff"/>',
            f'<circle cx="217" cy="210" r="3" fill="#ffffff"/>',
        ]
        return s

    if dex == 552:  # Krokorok: bipedal desert croc standing tall with long striped tail, bold black bands & cool shades-mask
        s += [
            # Thick striped tail curving behind right
            f'<path d="M294,344 C368,354 416,320 426,270 C394,294 358,308 308,304 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M350,308 L360,342 M386,294 L394,324" stroke="{c2}" stroke-width="12" stroke-linecap="round"/>',
            # Bipedal muscular legs & clawed feet
            f'<path d="M188,334 L170,398 L224,398 L234,348 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M280,334 L288,398 L342,398 L322,348 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Upright scaly torso with bold black stripes + cream belly plate
            f'<path d="M188,216 C224,204 292,204 322,226 C338,274 334,336 308,360 C276,374 236,374 204,360 C178,336 174,274 188,216 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M214,242 C240,236 272,236 296,242 C304,284 298,336 280,358 C264,364 248,364 232,358 C214,336 208,284 214,242 Z" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            f'<path d="M186,262 L214,264 M184,302 L212,304 M298,262 L326,264 M300,302 L326,304" stroke="{c2}" stroke-width="12" stroke-linecap="round"/>',
            # Clawed forearms crossed with swagger
            f'<path d="M188,246 L142,276 L160,304 L204,280 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M322,246 L368,276 L350,304 L306,280 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Long blocky crocodile head & protruding snout
            f'<path d="M196,158 C206,120 264,116 292,146 C304,174 298,210 274,224 L196,220 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M116,178 C128,154 176,154 216,162 L214,218 C170,224 124,216 116,178 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M150,158 L152,216 M182,160 L184,218" stroke="{c2}" stroke-width="11" stroke-linecap="round"/>',
            # Exposed white fang teeth along jaw
            f'<polygon points="134,206 142,222 150,208" fill="#ffffff" stroke="{S}" stroke-width="3.5"/>',
            f'<polygon points="164,210 172,226 180,210" fill="#ffffff" stroke="{S}" stroke-width="3.5"/>',
            # Iconic black wraparound sunglasses-mask + sharp yellow eyes
            f'<path d="M194,146 L284,154 L278,186 L192,180 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            *fierce_eyes(220, 264, 166, w=26, h=16, iris=eye, sclera="#ffffff"),
            cel_highlight(246, 134, 24, 9, -8, 0.26),
            cel_shadow("M324,242 C336,288 326,342 296,360 C316,338 322,292 316,244 Z", 0.18),
        ]
        return s

    if dex == 553:  # Krookodile: massive intimidation crimson/gold apex croc with spiked ridge, long ridged snout & black mask
        s += [
            # Spiky dorsal crest plates running behind back
            f'<polygon points="282,144 316,118 312,162 346,148 332,190 364,186 344,224" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Huge banded tail sweeping behind right
            f'<path d="M310,336 C386,344 438,302 444,244 C414,274 374,292 320,290 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M358,296 L368,334 M396,278 L406,310" stroke="{c2}" stroke-width="14" stroke-linecap="round"/>',
            # Heavy stomping legs & big white claws
            f'<path d="M174,324 L152,402 L222,402 L232,344 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M282,324 L290,402 L360,402 L338,344 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="154,402 164,384 176,402 188,384 200,402" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<polygon points="312,402 324,384 336,402 348,384 360,402" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            # Broad intimidating crocodile torso + cream belly + bold black bands
            f'<path d="M174,202 C216,184 298,184 338,212 C356,268 348,336 318,364 C282,380 230,380 194,364 C164,336 158,268 174,202 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M210,232 C238,224 274,224 302,232 C312,282 306,340 286,364 C266,372 246,372 226,364 C206,340 200,282 210,232 Z" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<path d="M170,248 L210,254 M168,292 L208,298 M302,254 L342,248 M304,298 L344,292" stroke="{c2}" stroke-width="15" stroke-linecap="round"/>',
            # Muscular arms with sharp claws
            f'<path d="M174,230 L118,268 L138,302 L194,274 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M338,230 L394,268 L374,302 L318,274 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Fierce angular head + extra-long ridged crocodile snout
            f'<path d="M196,136 C214,96 276,94 304,132 C314,164 304,204 278,218 L194,212 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M84,162 C98,136 156,134 214,144 L212,204 C156,210 100,202 84,162 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M122,142 L124,200 M162,142 L164,202" stroke="{c2}" stroke-width="12" stroke-linecap="round"/>',
            # Big jagged crocodile fangs
            f'<polygon points="104,192 114,214 124,194" fill="#ffffff" stroke="{S}" stroke-width="4"/>',
            f'<polygon points="140,196 150,218 160,196" fill="#ffffff" stroke="{S}" stroke-width="4"/>',
            f'<polygon points="176,196 186,216 196,196" fill="#ffffff" stroke="{S}" stroke-width="4"/>',
            # Menacing black bandit-mask & piercing fierce eyes
            f'<path d="M188,128 L298,136 L290,174 L186,166 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            *fierce_eyes(220, 272, 152, w=30, h=18, iris=eye, sclera="#ffffff"),
            cel_highlight(248, 114, 28, 10, -8, 0.26),
            cel_shadow("M342,232 C354,284 342,344 308,364 C332,338 338,288 332,234 Z", 0.20),
        ]
        return s

    if dex == 554:  # Darumaka: round cheerful daruma fire-doll with jagged flame eyebrows, oval belly spots & wide grin
        s += [
            # Stubby little red arms & rounded feet tucked close to daruma silhouette
            f'<ellipse cx="144" cy="272" rx="34" ry="26" transform="rotate(-18 144 272)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="368" cy="272" rx="34" ry="26" transform="rotate(18 368 272)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="198" cy="382" rx="34" ry="22" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="314" cy="382" rx="34" ry="22" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            # Plump egg-shaped daruma body
            f'<path d="M150,264 C150,168 196,118 256,118 C316,118 362,168 362,264 C362,344 320,384 256,384 C192,384 150,344 150,264 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_shadow("M356,246 C360,322 320,378 256,382 C304,368 336,320 344,246 Z", 0.18),
            cel_highlight(212, 152, 32, 16, -24, 0.30),
            # Cream oval face panel
            f'<ellipse cx="256" cy="232" rx="74" ry="56" fill="{c2}" stroke="{S}" stroke-width="6.5"/>',
            # Iconic 3 golden-yellow vertical ovals on belly
            f'<ellipse cx="206" cy="328" rx="16" ry="28" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            f'<ellipse cx="256" cy="336" rx="18" ry="30" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            f'<ellipse cx="306" cy="328" rx="16" ry="28" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            # Signature spiky flame-shaped yellow eyebrows
            f'<polygon points="168,184 206,154 218,176 246,162 238,200 184,204" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="344,184 306,154 294,176 266,162 274,200 328,204" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Cheerful wide eyes & yellow cheek circles
            f'<circle cx="196" cy="248" r="11" fill="{c3}" stroke="{S}" stroke-width="3.5"/>',
            f'<circle cx="316" cy="248" r="11" fill="{c3}" stroke="{S}" stroke-width="3.5"/>',
            *cute_eyes(224, 288, 224, r=13.0, iris=eye, sclera="#ffffff"),
            # Wide happy grinning teeth mouth
            f'<path d="M216,258 Q256,286 296,258 Z" fill="#ffffff" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<line x1="238" y1="262" x2="238" y2="274" stroke="{S}" stroke-width="3.5"/>',
            f'<line x1="256" y1="264" x2="256" y2="277" stroke="{S}" stroke-width="3.5"/>',
            f'<line x1="274" y1="262" x2="274" y2="274" stroke="{S}" stroke-width="3.5"/>',
        ]
        return s

    if dex == 555:  # Darmanitan: hulking fiery baboon-gorilla with blazing flame eyebrows, huge knuckle-fists & grinning teeth
        s += [
            # Squat powerful gorilla legs behind
            f'<path d="M180,336 L168,396 L224,396 L230,348 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M282,336 L288,396 L344,396 L332,348 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Massive hunched powerhouse gorilla torso
            f'<path d="M148,220 C156,144 206,116 256,116 C306,116 356,144 364,220 C372,296 336,364 256,366 C176,364 140,296 148,220 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_shadow("M358,214 C368,288 334,358 256,364 C308,350 342,298 348,216 Z", 0.18),
            # Massive knuckle-dragging muscular arms with blazing orange cuffs
            f'<path d="M158,204 C98,218 76,282 88,348 C100,384 146,388 164,354 C174,320 166,274 176,244 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M354,204 C414,218 436,282 424,348 C412,384 366,388 348,354 C338,320 346,274 336,244 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M90,322 L114,302 L134,322 L156,304 L164,352 C142,384 100,380 90,322 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M422,322 L398,302 L378,322 L356,304 L348,352 C370,384 412,380 422,322 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Iconic 3 blazing chest-ovals (daruma belly motif)
            f'<ellipse cx="206" cy="306" rx="16" ry="26" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            f'<ellipse cx="256" cy="316" rx="18" ry="28" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            f'<ellipse cx="306" cy="306" rx="16" ry="26" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            # Huge blazing flame-eyebrows sweeping upward like fire-horns
            f'<path d="M242,174 C216,136 168,118 112,130 C138,148 134,170 104,174 C144,194 196,198 242,188 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M270,174 C296,136 344,118 400,130 C374,148 378,170 408,174 C368,194 316,198 270,188 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M226,176 C202,150 172,140 144,146 C166,164 196,176 226,176 Z" fill="{c3}"/>',
            f'<path d="M286,176 C310,150 340,140 368,146 C346,164 316,176 286,176 Z" fill="{c3}"/>',
            # Wide manic face + fierce eyes + massive toothed grin
            *fierce_eyes(216, 296, 198, w=32, h=18, iris="#1e293b", sclera=eye),
            f'<path d="M188,228 Q256,268 324,228 C318,266 286,282 256,282 C226,282 194,266 188,228 Z" fill="#ffffff" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M214,238 L214,270 M236,244 L236,278 M256,246 L256,280 M276,244 L276,278 M298,238 L298,270" stroke="{S}" stroke-width="4"/>',
            cel_highlight(256, 136, 36, 12, 0, 0.25),
        ]
        return s

    if dex == 556:  # Maractus: dancing saguaro-maraca cactus with twin bunny-ear blossom buds, dancing arms & ruffled skirt
        s += [
            # Twin long cactus rabbit-ears topped with vibrant pink cactus blossoms!
            f'<path d="M224,186 C204,142 162,102 152,126 C144,148 178,184 208,214 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M288,186 C308,142 350,102 360,126 C368,148 334,184 304,214 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Pink cactus flower buds blooming on ear tips
            f'<path d="M148,128 C120,118 118,86 144,86 C150,64 182,72 178,98 C196,106 184,132 162,130 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M364,128 C392,118 394,86 368,86 C362,64 330,72 334,98 C316,106 328,132 350,130 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<circle cx="154" cy="104" r="9" fill="{c3}" stroke="{S}" stroke-width="3.5"/>',
            f'<circle cx="358" cy="104" r="9" fill="{c3}" stroke="{S}" stroke-width="3.5"/>',
            # Dancing raised cactus maraca-arms with yellow flower cuffs
            f'<path d="M206,272 C156,262 126,230 132,194 C156,190 176,222 208,246 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M306,272 C356,262 386,230 380,194 C356,190 336,222 304,246 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="144" cy="202" r="14" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="368" cy="202" r="14" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            # Frilly magenta-pink cactus dancer skirt & nimble legs
            f'<path d="M226,358 L216,408 L244,408 L248,364 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M286,358 L296,408 L268,408 L264,364 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M188,342 L212,374 L234,352 L256,378 L278,352 L300,374 L324,342 L306,306 L206,306 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Slender saguaro cactus head & torso
            f'<path d="M214,220 C216,174 296,174 298,220 L306,334 C276,348 236,348 206,334 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_shadow("M296,216 L304,332 C286,342 268,344 256,344 C282,334 290,282 290,218 Z", 0.18),
            cel_highlight(236, 206, 16, 10, -20, 0.28),
            # Iconic yellow cactus dot-stripes & face accents
            f'<circle cx="256" cy="282" r="7" fill="{c3}" stroke="{S}" stroke-width="3"/>',
            f'<circle cx="256" cy="306" r="7" fill="{c3}" stroke="{S}" stroke-width="3"/>',
            f'<circle cx="232" cy="296" r="5.5" fill="{c3}" stroke="{S}" stroke-width="2.5"/>',
            f'<circle cx="280" cy="296" r="5.5" fill="{c3}" stroke="{S}" stroke-width="2.5"/>',
            # Bright joyful yellow eyes & zig-zag cactus smile
            *cute_eyes(234, 278, 224, r=11.5, iris=eye, sclera="#1e293b"),
            f'<path d="M236,252 L246,260 L256,252 L266,260 L276,252" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 557:  # Dwebble: adorable orange hermit crab peeking from chunky faceted sandstone boulder shell
        s += [
            # Chunky angular sandstone rock shell behind & above crab
            f'<path d="M168,214 C182,138 242,102 316,120 C382,136 420,204 406,276 C394,334 344,360 282,356 L176,326 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Sedimentary rock facets & dark mineral cracks
            f'<path d="M214,132 L262,196 L354,180 M262,196 L296,296 L396,276 M296,296 L252,348" fill="none" stroke="{c3}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M202,216 C224,186 286,184 326,204 C354,234 362,286 346,324" fill="none" stroke="{S}" stroke-width="4" opacity="0.28" stroke-linecap="round"/>',
            cel_highlight(256, 150, 38, 16, -16, 0.25),
            cel_shadow("M402,240 C406,304 364,354 292,354 C346,342 380,300 390,242 Z", 0.20),
            # Dark rock cave entrance cavity
            f'<ellipse cx="196" cy="294" rx="64" ry="54" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            # Spiky orange crab legs scuttling underneath
            f'<path d="M162,334 L126,386 L154,394 L184,348 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M210,348 L194,402 L222,402 L236,352 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M262,346 L278,396 L304,388 L284,342 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Cute orange hermit crab body emerging from cave
            f'<ellipse cx="186" cy="296" rx="58" ry="48" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            # Chunky snapping crab pincers raised in front
            f'<path d="M142,296 C100,290 82,258 106,238 L124,262 L134,236 C158,248 160,282 142,296 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M226,304 C258,314 276,292 264,266 L246,282 L242,260 C222,268 214,292 226,304 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Expressive crab eyes & tiny toothy grin
            *cute_eyes(164, 206, 286, r=11.0, iris=eye, sclera="#ffffff"),
            f'<path d="M168,314 Q186,326 204,314" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
            f'<polygon points="176,317 180,326 185,318" fill="#ffffff"/>',
            f'<polygon points="189,318 194,326 198,317" fill="#ffffff"/>',
        ]
        return s

    if dex == 558:  # Crustle: towering stratified geological slab-cube shell + armored orange/green crab legs & heavy pincers
        s += [
            # Massive blocky stratified sedimentary rock cube on back
            f'<polygon points="118,124 236,92 388,118 408,266 364,314 142,306 106,254" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Distinct horizontal geological strata bands across the rock slab!
            f'<polygon points="112,174 396,174 402,216 108,212" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="118,242 404,244 392,276 124,274" fill="{c3}" stroke="{S}" stroke-width="5" stroke-linejoin="round" opacity="0.82"/>',
            # Craggy boulder cracks & specular top mesa ridge
            f'<path d="M166,112 L182,172 M304,106 L288,172 M224,216 L244,274" fill="none" stroke="{S}" stroke-width="5" opacity="0.45" stroke-linecap="round"/>',
            cel_highlight(236, 126, 62, 16, -6, 0.24),
            cel_shadow("M374,118 L406,266 L364,314 L344,310 L370,258 L354,122 Z", 0.22),
            # 6 stout armored crab legs supporting the giant boulder
            f'<path d="M148,302 L100,378 L132,392 L176,320 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M196,318 L176,404 L208,404 L224,326 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M294,326 L310,404 L342,404 L322,318 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M342,314 L388,390 L418,376 L368,298 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Wide stout crab head/chassis emerging below slab
            f'<path d="M180,298 C196,268 316,268 332,298 C338,342 308,368 256,368 C204,368 174,342 180,298 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Heavy boulder-crushing twin front claws
            f'<path d="M184,322 C136,330 116,374 152,394 L170,368 L184,394 C206,380 206,342 184,322 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M328,322 C376,330 396,374 360,394 L342,368 L328,394 C306,380 306,342 328,322 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Sharp stoic crab eyes & jagged mandibles
            *fierce_eyes(228, 284, 314, w=26, h=15, iris=eye, sclera="#ffffff"),
            f'<path d="M230,342 L244,352 L256,340 L268,352 L282,342" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 559:  # Scraggy: mischievous yellow shedding lizard hoisting oversized baggy cream trousers + red head crest
        s += [
            # Stubby reptilian tail peeking behind
            f'<path d="M308,336 C352,346 382,324 374,296 C354,306 334,312 306,312 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Red head-crest mohawk
            f'<polygon points="244,114 256,74 274,114 294,96 286,136 238,130" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Little yellow feet peeking out below baggy trousers
            f'<ellipse cx="216" cy="396" rx="26" ry="16" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            f'<ellipse cx="296" cy="396" rx="26" ry="16" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            # Slender yellow upper torso + red belly stripe
            f'<path d="M214,242 C226,230 286,230 298,242 L308,314 L204,314 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M236,246 L276,246 L270,308 L242,308 Z" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            # Iconic oversized baggy cream shed-skin trousers pulled up by both hands!
            f'<path d="M174,298 C210,318 302,318 338,298 L352,374 C326,396 286,394 256,374 C226,394 186,396 160,374 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M188,334 Q224,348 256,336 Q288,348 324,334" fill="none" stroke="{S}" stroke-width="4" opacity="0.35" stroke-linecap="round"/>',
            cel_shadow("M336,304 L350,372 C324,392 292,390 272,380 C306,374 328,348 330,304 Z", 0.16),
            # Little yellow arms gripping the waistband of its baggy pants!
            f'<path d="M206,258 C176,262 166,288 184,306 L206,296 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M306,258 C336,262 346,288 328,306 L306,296 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Oversized round bulbous yellow lizard head
            f'<ellipse cx="256" cy="184" rx="76" ry="68" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_highlight(222, 146, 26, 13, -22, 0.30),
            # Half-lidded punk eyes & cheeky smirk
            f'<ellipse cx="224" cy="186" rx="18" ry="20" fill="#ffffff" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="288" cy="186" rx="18" ry="20" fill="#ffffff" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="226" cy="190" r="8" fill="{eye}"/>',
            f'<circle cx="286" cy="190" r="8" fill="{eye}"/>',
            f'<circle cx="223" cy="186" r="3" fill="#ffffff"/>',
            f'<circle cx="283" cy="186" r="3" fill="#ffffff"/>',
            # Droopy cool eyelids
            f'<path d="M204,176 Q224,186 244,174 M268,174 Q288,186 308,176" fill="none" stroke="{S}" stroke-width="6.5" stroke-linecap="round"/>',
            f'<path d="M236,222 Q256,232 276,220" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 560:  # Scrafty: street-punk lizard with towering red mohawk, draped shed-skin hoodie, baggy yellow pants & swagger
        s += [
            # Curved punk tail with red tip
            f'<path d="M314,344 C374,352 414,316 404,274 C382,294 354,306 314,308 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="392,286 416,258 416,296" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Draped red-and-yellow shed-skin hoodie cape behind shoulders
            f'<path d="M180,214 C144,234 148,284 196,292 L316,292 C364,284 368,234 332,214 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M174,238 Q256,262 338,238" fill="none" stroke="{c3}" stroke-width="10" stroke-linecap="round"/>',
            # Tall yellow punk legs & oversized sagging yellow trousers
            f'<path d="M196,356 L186,408 L234,408 L240,360 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M316,356 L326,408 L278,408 L272,360 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M172,296 C214,318 298,318 340,296 L354,372 C326,396 286,392 256,368 C226,392 186,396 158,372 Z" fill="{c3}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Lean orange torso & belt-stripe
            f'<path d="M208,224 L304,224 L314,304 C278,316 234,316 198,304 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M236,244 L276,244 L272,306 L240,306 Z" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            # Swag orange arms holding waistband / flexing
            f'<path d="M206,240 L144,274 L164,308 L210,282 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M306,240 L368,274 L348,308 L302,282 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Towering punk crimson mohawk crest!
            f'<path d="M228,154 L216,96 L248,118 L266,68 L286,118 L314,88 L296,158 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Sharp hooded reptile head
            f'<ellipse cx="256" cy="186" rx="64" ry="52" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_highlight(230, 156, 22, 10, -18, 0.28),
            cel_shadow("M346,304 L354,370 C328,390 296,388 276,374 C312,368 334,344 338,304 Z", 0.16),
            # Fierce scowling street-punk eyes & cocky smirk
            *fierce_eyes(228, 284, 184, w=30, h=17, iris=eye, sclera="#ffffff"),
            f'<path d="M232,214 Q256,226 280,210" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 561:  # Sigilyph: ancient Nazca-lines floating bird totem with geometric rune wings, forked tail & Unown-like top eye
        s += [
            # Triple hanging ancient pendant tail feathers
            f'<path d="M256,336 L256,416 M228,328 L194,398 M284,328 L318,398" stroke="{S}" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M256,336 L256,416 M228,328 L194,398 M284,328 L318,398" stroke="{c1}" stroke-width="6" stroke-linecap="round"/>',
            f'<polygon points="256,400 242,426 256,436 270,426" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="192" cy="402" r="11" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="320" cy="402" r="11" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            # Geometric outstretched Nazca rune wings (left & right)
            f'<path d="M188,248 L80,174 L94,234 L68,266 L108,296 L188,288 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M324,248 L432,174 L418,234 L444,266 L404,296 L324,288 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Colorful Nazca stripe bands across wings
            f'<path d="M104,202 L176,254 M96,262 L174,274" stroke="{c2}" stroke-width="11" stroke-linecap="round"/>',
            f'<path d="M408,202 L336,254 M416,262 L338,274" stroke="{c2}" stroke-width="11" stroke-linecap="round"/>',
            f'<path d="M114,232 L172,262 M398,232 L340,262" stroke="{c3}" stroke-width="8" stroke-linecap="round"/>',
            # Spherical rune-engraved body orb
            f'<circle cx="256" cy="276" r="72" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            # Ancient golden & emerald glyph patterns on orb belly
            f'<path d="M214,262 L256,232 L298,262 L256,318 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="274" r="18" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="256" cy="274" r="7" fill="{eye}"/>',
            # Tall stalked Unown-like horned eye-head crowning the totem!
            f'<path d="M242,208 L242,158 L270,158 L270,208 Z" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<path d="M222,124 L194,80 L238,104 L256,74 L274,104 L318,80 L290,124 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="144" r="34" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="144" r="21" fill="#ffffff" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="256" cy="144" r="12" fill="{eye}"/>',
            f'<circle cx="256" cy="144" r="5.5" fill="{S}"/>',
            f'<circle cx="250" cy="138" r="3.5" fill="#ffffff"/>',
            cel_highlight(232, 238, 18, 9, -24, 0.25),
        ]
        return s

    if dex == 562:  # Yamask: floating wispy shadow-spirit cradling its gleaming golden/silver Egyptian human death-mask
        s += [
            # Swirling spectral ghost tail curling underneath & holding the mask!
            f'<path d="M256,282 C292,318 334,344 328,382 C320,412 268,418 242,392 C268,390 290,378 286,356 C278,334 242,324 228,296 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Wispy floating ghost body & little spectral arms
            f'<path d="M204,216 C188,254 202,306 256,312 C310,306 324,254 308,216 C300,180 278,162 256,162 C234,162 212,180 204,216 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M210,248 C176,256 154,284 166,304 C180,314 202,294 214,276 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M302,248 C336,256 358,284 346,304 C332,314 310,294 298,276 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Antenna-like ghost crown curl
            f'<path d="M256,164 C244,126 274,102 288,124 C294,136 278,150 264,164 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            cel_highlight(232, 186, 18, 9, -20, 0.22),
            # Large glowing sorrowful crimson eyes on shadow head
            f'<ellipse cx="232" cy="214" rx="15" ry="18" fill="{eye}" stroke="{S}" stroke-width="4.5"/>',
            f'<ellipse cx="280" cy="214" rx="15" ry="18" fill="{eye}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="234" cy="214" r="6" fill="#fef08a"/>',
            f'<circle cx="278" cy="214" r="6" fill="#fef08a"/>',
            f'<circle cx="229" cy="208" r="3.5" fill="#ffffff"/>',
            f'<circle cx="275" cy="208" r="3.5" fill="#ffffff"/>',
            # Iconic gleaming Egyptian death-mask carried prominently in front!
            f'<path d="M198,288 C206,262 306,262 314,288 L302,366 C284,386 228,386 210,366 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Mask ear-flanges & solemn carved brow/nose/mouth details
            f'<path d="M198,298 L178,308 L184,344 L206,342 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M314,298 L334,308 L328,344 L306,342 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<polygon points="222,306 248,312 244,324 224,322" fill="{S}"/>',
            f'<polygon points="290,306 264,312 268,324 288,322" fill="{S}"/>',
            f'<path d="M256,314 L256,340 M236,356 Q256,348 276,356" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
            cel_highlight(234, 286, 22, 8, -12, 0.36),
        ]
        return s

    if dex == 563:  # Cofagrigus: towering Egyptian pharaoh sarcophagus with 4 menacing shadow-hands, blue stripes & glowing red eyes
        s += [
            # 4 menacing shadowy spectral arms emerging from the coffin sides!
            f'<path d="M180,220 C124,198 86,158 76,118 L108,144 L104,104 L132,140 L146,112 L152,162 C164,178 176,192 188,200 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M332,220 C388,198 426,158 436,118 L404,144 L408,104 L380,140 L366,112 L360,162 C348,178 336,192 324,200 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M188,308 C132,308 92,334 78,368 L112,354 L106,386 L136,360 L150,382 L160,342 L194,334 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M324,308 C380,308 420,334 434,368 L400,354 L406,386 L376,360 L362,382 L352,342 L318,334 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Iconic pharaoh nemes headdress flaring around top of sarcophagus
            f'<path d="M156,164 C166,94 206,68 256,68 C306,68 346,94 356,164 L334,218 L178,218 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M168,124 L344,124 M162,154 L350,154 M172,186 L340,186" stroke="{c2}" stroke-width="11" stroke-linecap="round"/>',
            # Sculpted tapered golden/silver Egyptian sarcophagus body
            f'<path d="M174,202 L338,202 L316,386 L282,418 L230,418 L196,386 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Bold blue pharaoh geometric bands & central sarcophagus seam
            f'<polygon points="184,264 328,264 322,292 190,292" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<polygon points="194,328 318,328 312,356 200,356" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<line x1="256" y1="226" x2="256" y2="412" stroke="{S}" stroke-width="6"/>',
            cel_shadow("M318,206 L336,206 L316,386 L282,416 L274,416 L298,382 Z", 0.20),
            cel_highlight(218, 102, 26, 10, -14, 0.36),
            # Dark haunted face-slit with menacing glowing crimson eyes & jagged grin
            f'<path d="M196,136 C220,124 292,124 316,136 L306,208 C280,224 232,224 206,208 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M210,160 L302,160 L294,192 L218,192 Z" fill="{S}"/>',
            f'<polygon points="222,168 248,176 226,184" fill="{eye}"/>',
            f'<polygon points="290,168 264,176 286,184" fill="{eye}"/>',
            f'<path d="M218,214 L232,226 L244,214 L256,226 L268,214 L280,226 L294,214" fill="none" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 564:  # Tirtouga: ancient marine sea-turtle with broad wing-like flippers, dark armored carapace & friendly beak
        s += [
            # Wide sweeping front & rear sea-turtle flippers
            f'<path d="M174,256 C108,228 68,256 82,294 C102,320 156,314 190,296 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M338,256 C404,228 444,256 430,294 C410,320 356,314 322,296 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M190,336 C158,358 148,392 178,402 C204,404 224,378 228,352 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M322,336 C354,358 364,392 334,402 C308,404 288,378 284,352 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Flipper armor spots
            f'<circle cx="118" cy="276" r="10" fill="{c2}"/>',
            f'<circle cx="394" cy="276" r="10" fill="{c2}"/>',
            # Domed ancient dark-navy sea-turtle carapace with geometric scute plates
            f'<path d="M160,264 C160,174 202,134 256,134 C310,134 352,174 352,264 C352,336 312,370 256,370 C200,370 160,336 160,264 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Hexagonal shell scutes + sky-blue rim collar
            f'<polygon points="256,158 296,192 284,252 228,252 216,192" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round" opacity="0.65"/>',
            f'<path d="M168,262 Q256,294 344,262" fill="none" stroke="{c1}" stroke-width="10" stroke-linecap="round"/>',
            cel_highlight(224, 170, 28, 14, -22, 0.24),
            cel_shadow("M346,220 C354,288 320,362 256,368 C306,352 334,300 338,220 Z", 0.22),
            # Expressive sky-blue turtle head with dark face-mask band
            f'<path d="M196,262 C196,216 222,196 256,196 C290,196 316,216 316,262 C316,304 290,324 256,324 C222,324 196,304 196,262 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M202,240 L240,256 L256,244 L272,256 L310,240 L306,272 L256,278 L206,272 Z" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            *cute_eyes(228, 284, 256, r=12.0, iris=eye, sclera="#ffffff"),
            # Turtle beak mouth
            f'<path d="M232,296 L256,308 L280,296" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 565:  # Carracosta: towering armored bipedal sea-turtle titan with heavy jaw-plates, jagged shell & fin-arms
        s += [
            # Massive armored dark-slate dorsal shell rising behind shoulders
            f'<path d="M148,186 C164,106 212,84 256,84 C300,84 348,106 364,186 L354,328 L158,328 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="256,96 298,136 286,204 226,204 214,136" fill="{c1}" stroke="{S}" stroke-width="5.5" opacity="0.45"/>',
            # Thick stomping armored turtle legs & claws
            f'<path d="M174,316 L158,404 L224,404 L234,334 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M278,334 L288,404 L354,404 L338,316 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="160,404 172,384 184,404 198,384 210,404" fill="#e2e8f0" stroke="{S}" stroke-width="4.5"/>',
            f'<polygon points="302,404 314,384 326,404 340,384 352,404" fill="#e2e8f0" stroke="{S}" stroke-width="4.5"/>',
            # Broad armored cobalt chest & segmented rib-plates
            f'<path d="M180,206 C214,192 298,192 332,206 L336,334 C294,358 218,358 176,334 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M204,238 L308,238 M208,274 L304,274 M214,308 L298,308" stroke="{c3}" stroke-width="7" stroke-linecap="round"/>',
            # Sweeping powerhouse armored flipper-arms
            f'<path d="M178,224 C112,216 74,254 88,304 C106,332 152,324 186,294 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M334,224 C400,216 438,254 424,304 C406,332 360,324 326,294 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="94,284 134,270 144,296 104,306" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<polygon points="418,284 378,270 368,296 408,306" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            # Armored jagged turtle head with dark helmet-plate & fierce red eyes
            f'<path d="M204,174 C210,126 302,126 308,174 L300,224 C276,238 236,238 212,224 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M206,164 L256,144 L306,164 L296,192 L256,184 L216,192 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            *fierce_eyes(232, 280, 184, w=26, h=15, iris=eye, sclera="#fef08a"),
            # Crushing armored beak jaw
            f'<path d="M222,212 L242,226 L256,214 L270,226 L290,212" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>',
            cel_highlight(236, 114, 30, 12, -16, 0.24),
            cel_shadow("M328,214 L334,332 C308,348 282,352 264,352 C304,340 322,292 324,214 Z", 0.20),
        ]
        return s

    if dex == 566:  # Archen: colorful prehistoric archaeopteryx with splayed feathered wings, blue tail-plume & toothy snout
        s += [
            # Long trailing yellow tail with blue feathered tail-fan at tip!
            f'<path d="M312,302 C362,312 404,284 422,246" fill="none" stroke="{S}" stroke-width="18" stroke-linecap="round"/>',
            f'<path d="M312,302 C362,312 404,284 422,246" fill="none" stroke="{c1}" stroke-width="9" stroke-linecap="round"/>',
            f'<path d="M406,246 L444,202 L440,248 L452,272 L412,268 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Outstretched vibrant blue-and-red feathered proto-wings
            f'<path d="M196,244 C132,196 86,212 88,260 C106,296 156,304 202,286 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M114,232 L182,258 M104,264 L182,274" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
            f'<path d="M316,244 C380,196 426,212 424,260 C406,296 356,304 310,286 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M398,232 L330,258 M408,264 L330,274" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
            # Agile dinosaur legs & three-toed claws
            f'<path d="M222,334 L208,396 L186,406 L236,406 L246,342 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M290,334 L304,396 L326,406 L276,406 L266,342 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Red feathered dinosaur body & spiky shoulder plumage
            f'<path d="M194,248 C210,214 302,214 318,248 C328,302 302,348 256,350 C210,348 184,302 194,248 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="198,244 226,274 256,256 286,274 314,244 294,224 218,224" fill="{c1}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Sleek yellow reptile-bird head & toothy beak snout
            f'<path d="M192,188 C196,136 256,118 294,148 C312,174 308,214 280,228 L196,226 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M130,192 C144,166 184,166 210,174 L206,222 C172,226 140,218 130,192 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Sharp proto-bird teeth along jaw
            f'<polygon points="148,212 154,226 162,214" fill="#ffffff" stroke="{S}" stroke-width="3.5"/>',
            f'<polygon points="172,214 178,228 186,214" fill="#ffffff" stroke="{S}" stroke-width="3.5"/>',
            # Red crown feathers & bright alert eye
            f'<polygon points="244,132 268,94 282,130 306,108 296,148" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            *cute_eyes(222, 268, 178, r=12.0, iris=eye, sclera="#ffffff"),
            cel_highlight(236, 146, 20, 9, -18, 0.30),
            cel_shadow("M314,256 C322,304 298,344 256,348 C292,336 308,302 310,256 Z", 0.18),
        ]
        return s

    if dex == 567:  # Archeops: majestic vibrant feathered archaeopteryx with huge emerald/blue wing-fans, red collar & fierce grin
        s += [
            # Long trailing feathered tail curving right with grand fan-plume
            f'<path d="M294,328 C354,364 414,350 438,302" fill="none" stroke="{S}" stroke-width="18" stroke-linecap="round"/>',
            f'<path d="M294,328 C354,364 414,350 438,302" fill="none" stroke="{c1}" stroke-width="9" stroke-linecap="round"/>',
            f'<polygon points="416,304 454,258 452,304 466,330 422,332" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Huge sweeping multi-layered feathered wings (emerald green + blue tips)
            f'<path d="M204,228 C134,142 64,148 58,214 C68,266 132,292 204,274 Z" fill="{c3}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M84,180 L176,236 M74,216 L176,252 M92,252 L182,266" stroke="{eye}" stroke-width="9" stroke-linecap="round"/>',
            f'<path d="M308,228 C378,142 448,148 454,214 C444,266 380,292 308,274 Z" fill="{c3}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M428,180 L336,236 M438,216 L336,252 M420,252 L330,266" stroke="{eye}" stroke-width="9" stroke-linecap="round"/>',
            # Wing-hand raptor claws
            f'<polygon points="104,166 90,144 114,158 118,136 126,162" fill="{c1}" stroke="{S}" stroke-width="5"/>',
            f'<polygon points="408,166 422,144 398,158 394,136 386,162" fill="{c1}" stroke="{S}" stroke-width="5"/>',
            # Powerful raptor legs & green feather-trousers
            f'<path d="M214,332 L196,404 L176,412 L226,412 L238,344 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M298,332 L316,404 L336,412 L286,412 L274,344 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Sculpted red-feathered torso + blue collar ruff
            f'<path d="M204,226 C224,204 288,204 308,226 C318,284 300,342 256,348 C212,342 194,284 204,226 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="204,228 232,260 256,240 280,260 308,228 286,210 226,210" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Long agile yellow neck & crested raptor-bird head
            f'<path d="M236,214 L238,160 L274,160 L276,214 Z" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            f'<path d="M210,142 C218,98 284,96 306,134 C312,160 296,184 268,186 L204,182 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M148,150 C162,128 196,128 218,136 L214,178 C184,182 156,174 148,150 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Jagged raptor fangs + vibrant red crown-plume
            f'<polygon points="164,168 170,182 178,170" fill="#ffffff" stroke="{S}" stroke-width="3.5"/>',
            f'<polygon points="186,170 192,184 200,170" fill="#ffffff" stroke="{S}" stroke-width="3.5"/>',
            f'<polygon points="254,104 282,66 292,106 322,82 306,126" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            *fierce_eyes(232, 276, 146, w=26, h=16, iris="#dc2626", sclera="#ffffff"),
            cel_highlight(242, 118, 22, 8, -14, 0.28),
        ]
        return s

    if dex == 568:  # Trubbish: goofy knotted trash-bag buddy with rabbit-like tie-ears, lumpy leaking junk & buck teeth
        s += [
            # Twin knotted garbage-bag tie-ears sticking up!
            f'<path d="M230,174 C196,144 166,94 186,82 C206,72 232,116 248,158 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M282,174 C316,144 346,94 326,82 C306,72 280,116 264,158 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Dark tied bag-knot cinch collar
            f'<ellipse cx="256" cy="176" rx="44" ry="18" fill="{c2}" stroke="{S}" stroke-width="7.5"/>',
            # Stubby lumpy trash-bag arms & little stubby feet
            f'<path d="M168,266 C128,256 108,284 126,312 C144,324 168,312 178,298 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M344,266 C384,256 404,284 386,312 C368,324 344,312 334,298 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="206" cy="388" rx="30" ry="18" fill="{c2}" stroke="{S}" stroke-width="7.5"/>',
            f'<ellipse cx="306" cy="388" rx="30" ry="18" fill="{c2}" stroke="{S}" stroke-width="7.5"/>',
            # Lumpy bulging olive trash-bag torso
            f'<path d="M174,236 C166,192 208,176 256,176 C304,176 346,192 338,236 C362,286 352,358 318,380 C282,394 230,394 194,380 C160,358 150,286 174,236 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Rippled dark-green bag fold collar
            f'<path d="M178,214 L206,238 L234,214 L256,240 L278,214 L306,238 L334,214 L322,184 L190,184 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Iconic colorful protruding garbage lumps on lower sides!
            f'<circle cx="176" cy="326" r="18" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="336" cy="326" r="18" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="298" cy="356" r="13" fill="#facc15" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="212" cy="352" r="12" fill="#38bdf8" stroke="{S}" stroke-width="4.5"/>',
            cel_shadow("M342,262 C356,314 342,366 296,384 C328,364 340,320 334,262 Z", 0.18),
            cel_highlight(214, 246, 22, 10, -20, 0.24),
            # Goofy wide round white eyes & cute buck-toothed grin
            *cute_eyes(222, 290, 272, r=16.0, iris="#1e293b", sclera=eye),
            f'<path d="M224,308 Q256,332 288,308 Z" fill="#1e293b" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<polygon points="236,310 242,324 250,312" fill="#ffffff" stroke="{S}" stroke-width="3"/>',
            f'<polygon points="262,312 270,324 276,310" fill="#ffffff" stroke="{S}" stroke-width="3"/>',
        ]
        return s

    if dex == 569:  # Garbodor: towering burst-trash-bag monster with triple pipe-fingers, knotted ears & studded junk-mound
        s += [
            # Giant knotted trash-bag ear-cones sticking out on top
            f'<path d="M226,154 L182,78 L234,116 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M286,154 L330,78 L278,116 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Huge asymmetric garbage arms (left heavy pipe-claw, right triple-pipe cannon!)
            f'<path d="M168,244 C112,248 80,290 96,336 C116,356 154,344 176,314 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M344,244 C394,236 426,264 422,302 C406,326 368,322 338,302 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Triple exhaust pipe-fingers on right arm
            f'<rect x="404" y="254" width="38" height="16" rx="6" fill="#94a3b8" stroke="{S}" stroke-width="5.5"/>',
            f'<rect x="410" y="276" width="40" height="16" rx="6" fill="#94a3b8" stroke="{S}" stroke-width="5.5"/>',
            f'<rect x="402" y="298" width="36" height="16" rx="6" fill="#94a3b8" stroke="{S}" stroke-width="5.5"/>',
            # Heavy stomping trash-mound base feet
            f'<ellipse cx="196" cy="398" rx="44" ry="22" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="316" cy="398" rx="44" ry="22" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            # Hulking pear-shaped overflowing garbage heap body
            f'<path d="M174,218 C178,154 214,126 256,126 C298,126 334,154 338,218 C374,274 374,362 334,394 C288,412 224,412 178,394 C138,362 138,274 174,218 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Burst dark-teal trash-bag shawl draped over head & shoulders
            f'<path d="M168,210 C176,144 218,124 256,124 C294,124 336,144 344,210 L324,242 L292,216 L256,246 L220,216 L188,242 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Colorful junk lumps embedded in garbage mound
            f'<circle cx="194" cy="336" r="22" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="320" cy="330" r="20" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="256" cy="364" r="18" fill="#38bdf8" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="212" cy="290" r="14" fill="{eye}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="304" cy="294" r="13" fill="#38bdf8" stroke="{S}" stroke-width="4.5"/>',
            cel_shadow("M356,260 C372,324 356,380 304,400 C338,376 352,324 346,262 Z", 0.20),
            cel_highlight(224, 152, 24, 10, -18, 0.22),
            # Wide manic staring eyes & jagged mouth
            *cute_eyes(226, 286, 194, r=16.0, iris="#1e293b", sclera="#ffffff"),
            f'<path d="M214,238 L228,252 L242,238 L256,254 L270,238 L284,252 L298,238" fill="none" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 570:  # Zorua: sleek dark trickster fox-pup with huge triangular ears, fluffy ruff, red/blue head-tuft & teasing smirk
        s += [
            # Fluffy curled dark-slate fox tail behind right
            f'<path d="M302,340 C366,356 414,316 404,264 C394,234 360,248 352,278 C342,298 320,308 296,308 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Slender nimble fox legs with red/blue paw tips!
            f'<path d="M210,336 L198,396 L228,396 L236,342 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M276,342 L284,396 L314,396 L302,336 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<ellipse cx="212" cy="396" rx="18" ry="11" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            f'<ellipse cx="300" cy="396" rx="18" ry="11" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            # Compact dark fox torso + iconic spiky jet-black neck ruff!
            f'<ellipse cx="256" cy="316" rx="54" ry="48" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="184,266 208,308 234,292 256,316 278,292 304,308 328,266 296,256 216,256" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Large pointed triangular fox ears with crimson/cyan inner ear
            f'<path d="M198,176 L142,92 L236,144 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="196,164 162,114 222,146" fill="{c2}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<path d="M314,176 L370,92 L276,144 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="316,164 350,114 290,146" fill="{c2}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            # Iconic swept-back fiery/cyan head tuft crest!
            f'<path d="M236,142 C240,92 276,72 302,94 C284,104 282,126 276,144 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Fox head with pointed cheek tufts
            f'<path d="M174,202 C180,146 220,132 256,132 C292,132 332,146 338,202 L352,222 L322,232 C304,258 278,268 256,268 C234,268 208,258 190,232 L160,222 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(230, 156, 22, 9, -20, 0.24),
            # Signature colored brow ovals & clever teal/gold fox eyes
            f'<ellipse cx="222" cy="176" rx="10" ry="6" transform="rotate(-14 222 176)" fill="{c2}"/>',
            f'<ellipse cx="290" cy="176" rx="10" ry="6" transform="rotate(14 290 176)" fill="{c2}"/>',
            *cute_eyes(222, 290, 206, r=13.0, iris=eye, sclera="#ffffff"),
            # Cheeky sly trickster smile with red/blue mouth corners
            f'<path d="M234,238 Q256,254 278,238" fill="none" stroke="{c2}" stroke-width="6" stroke-linecap="round"/>',
            f'<path d="M238,238 Q256,250 274,238" fill="none" stroke="{S}" stroke-width="4" stroke-linecap="round"/>',
            f'<polygon points="250,226 262,226 256,234" fill="{S}"/>',
        ]
        return s

    if dex == 571:  # Zoroark: tall badass illusion-fox with massive flowing crimson/purple mane, teal/gold hair-beads & sharp claws
        s += [
            # Massive billowing flowing mane sweeping down behind back (iconic Zoroark silhouette!)
            f'<path d="M242,116 C312,72 414,104 432,188 C448,266 408,358 346,386 C358,348 354,316 334,296 C364,264 368,214 344,186 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Iconic teal/gold circular hair-bead cuff cinching the lower mane!
            f'<ellipse cx="382" cy="316" rx="28" ry="16" transform="rotate(-24 382 316)" fill="{c3}" stroke="{S}" stroke-width="6.5"/>',
            f'<path d="M352,146 Q394,174 398,234 M376,204 Q414,236 408,284" fill="none" stroke="{S}" stroke-width="5" opacity="0.35" stroke-linecap="round"/>',
            # Long athletic werewolf-fox legs
            f'<path d="M204,316 L180,404 L222,404 L236,334 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M276,334 L290,404 L332,404 L308,316 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Lean dark torso + huge jagged charcoal shoulder-ruff
            f'<path d="M214,226 L298,226 L306,336 C276,352 236,352 206,336 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="164,226 196,274 226,250 256,282 286,250 316,274 348,226 306,206 206,206" fill="#1e293b" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Slender arms tipped with razor-sharp crimson/purple claws!
            f'<path d="M204,242 L134,274 L148,302 L212,276 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="134,274 100,276 126,290 104,308 148,300" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<path d="M308,242 L364,284 L344,308 L296,276 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="364,284 396,294 366,304 382,324 344,306" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Tall pointed fox ears & flowing crimson bangs
            f'<path d="M206,154 L164,74 L242,126 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="204,142 180,96 228,126" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            f'<path d="M294,154 L334,76 L264,126 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Sharp wolf-fox snout & sinister fierce eyes with colored eyeliner
            f'<path d="M188,166 C198,124 294,124 304,166 L292,216 L256,232 L220,216 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M196,158 L256,170 L300,152 L292,134 L256,120 L212,132 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            *fierce_eyes(228, 280, 178, w=28, h=16, iris=eye, sclera="#ffffff"),
            f'<path d="M234,210 Q256,222 278,208" fill="none" stroke="{c2}" stroke-width="5.5" stroke-linecap="round"/>',
            cel_highlight(346, 132, 34, 14, 18, 0.28),
        ]
        return s

    if dex == 572:  # Minccino: adorable tidy chinchilla with oversized rounded pink-lined ears, head-curl & huge bushy plume-tail
        s += [
            # Giant fluffy white-tipped broom-like chinchilla tail sweeping behind right!
            f'<path d="M298,324 C368,324 426,268 416,204 C406,164 366,174 356,210 C346,248 326,280 296,294 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M358,214 C376,220 396,214 406,196" fill="none" stroke="{S}" stroke-width="4" opacity="0.35" stroke-linecap="round"/>',
            # Oversized round fan-like chinchilla ears with warm pink inner folds!
            f'<path d="M208,186 C158,158 106,104 128,74 C154,54 218,96 238,152 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M202,172 C164,148 134,110 144,92 C160,82 204,112 222,152 Z" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M304,186 C354,158 406,104 384,74 C358,54 294,96 274,152 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M310,172 C348,148 378,110 368,92 C352,82 308,112 290,152 Z" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            # Tiny neat chinchilla paws & feet
            f'<ellipse cx="222" cy="390" rx="22" ry="15" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="290" cy="390" rx="22" ry="15" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            # Plump petite body + snowy white chest fluff
            f'<ellipse cx="256" cy="322" rx="54" ry="56" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M222,282 C238,318 274,318 290,282 C282,324 270,348 256,356 C242,348 230,324 222,282 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<ellipse cx="204" cy="316" rx="18" ry="13" transform="rotate(-24 204 316)" fill="{c1}" stroke="{S}" stroke-width="6.5"/>',
            f'<ellipse cx="308" cy="316" rx="18" ry="13" transform="rotate(24 308 316)" fill="{c1}" stroke="{S}" stroke-width="6.5"/>',
            # Round chinchilla head + iconic fluffy white forehead-curl tuft
            f'<ellipse cx="256" cy="216" rx="68" ry="58" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M222,166 C224,132 268,122 288,148 C298,162 282,182 262,174 C244,168 230,174 222,166 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            cel_highlight(232, 184, 22, 10, -18, 0.30),
            cel_shadow("M318,210 C324,248 296,272 256,272 C290,264 310,242 314,210 Z", 0.16),
            # Sparkling big oval chinchilla eyes & tiny pink nose
            *cute_eyes(228, 284, 218, r=13.5, iris=eye, sclera="#ffffff", blush=c3),
            f'<ellipse cx="256" cy="236" rx="6" ry="4.5" fill="{c3}" stroke="{S}" stroke-width="3"/>',
            f'<path d="M244,246 Q256,256 268,246" fill="none" stroke="{S}" stroke-width="4" stroke-linecap="round"/>',
        ]
        return s

    return None
