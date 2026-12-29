"""
High-craft v4.3 cel-shaded SVG upgrades for Unova A failing species (#494–#545, 49 species):
  #494 Victini, #495 Snivy, #496 Servine, #497 Serperior, #499 Pignite, #500 Emboar,
  #501 Oshawott, #503 Samurott, #504 Patrat, #505 Watchog, #506 Lillipup, #507 Herdier,
  #508 Stoutland, #509 Purrloin, #510 Liepard, #511 Pansage, #513 Pansear, #514 Simisear,
  #515 Panpour, #516 Simipour, #517 Munna, #518 Musharna, #519 Pidove, #520 Tranquill,
  #521 Unfezant, #522 Blitzle, #523 Zebstrika, #524 Roggenrola, #525 Boldore, #526 Gigalith,
  #527 Woobat, #528 Swoobat, #529 Drilbur, #530 Excadrill, #531 Audino, #532 Timburr,
  #533 Gurdurr, #534 Conkeldurr, #535 Tympole, #536 Palpitoad, #537 Seismitoad,
  #538 Throh, #539 Sawk, #540 Sewaddle, #541 Swadloon, #542 Leavanny,
  #543 Venipede, #544 Whirlipede, #545 Scolipede.

Every species strictly follows SVG_QUALITY_RULES.md:
  - >= 14 anatomical SVG primitives (>= 4 curved <path>/<polygon> silhouettes)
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
V43_PALETTE_OVERRIDES_UNOVA_A: Dict[int, dict] = {
    494: {"curated": True, "np": ("#3d2414", "#fef3c7", "#f97316", "#ea580c", "#38bdf8"), "sp": ("#3d1e20", "#f8fafc", "#ef4444", "#dc2626", "#38bdf8")},
    495: {"curated": True, "np": ("#1c3820", "#22c55e", "#fef08a", "#facc15", "#dc2626"), "sp": ("#163834", "#14b8a6", "#fef08a", "#facc15", "#dc2626")},
    496: {"curated": True, "np": ("#1c3820", "#22c55e", "#fef3c7", "#facc15", "#dc2626"), "sp": ("#163834", "#0d9488", "#fef08a", "#fde047", "#dc2626")},
    497: {"curated": True, "np": ("#1a3820", "#16a34a", "#fef9c3", "#facc15", "#dc2626"), "sp": ("#163834", "#0f766e", "#ecfccb", "#eab308", "#dc2626")},
    499: {"curated": True, "np": ("#3d2016", "#ea580c", "#1e293b", "#facc15", "#ef4444"), "sp": ("#3a2c14", "#eab308", "#1e293b", "#f97316", "#ef4444")},
    500: {"curated": True, "np": ("#3d1a16", "#dc2626", "#f97316", "#facc15", "#1e293b"), "sp": ("#182845", "#e69138", "#2563eb", "#38bdf8", "#1e293b")},
    501: {"curated": True, "np": ("#162d42", "#f8fafc", "#38bdf8", "#fef08a", "#1e3a8a"), "sp": ("#163642", "#fffbeb", "#22d3ee", "#fde047", "#312e81")},
    503: {"curated": True, "np": ("#162645", "#1d4ed8", "#fef3c7", "#1e293b", "#dc2626"), "sp": ("#222045", "#4338ca", "#fef9c3", "#1e1b4b", "#ef4444")},
    504: {"curated": True, "np": ("#36281c", "#b4733c", "#fef3c7", "#78350f", "#ef4444"), "sp": ("#382c1c", "#ca8a3e", "#fef9c3", "#854d0e", "#38bdf8")},
    505: {"curated": True, "np": ("#38221c", "#b91c1c", "#facc15", "#1e293b", "#ef4444"), "sp": ("#351e38", "#9333ea", "#fde047", "#1e293b", "#38bdf8")},
    506: {"curated": True, "np": ("#36281c", "#c48a54", "#fef3c7", "#334155", "#1e293b"), "sp": ("#3a301a", "#eab308", "#fefce8", "#475569", "#1e293b")},
    507: {"curated": True, "np": ("#332820", "#c48a54", "#334155", "#fef3c7", "#1e293b"), "sp": ("#382e1a", "#d9b64c", "#1e3a8a", "#fef9c3", "#1e293b")},
    508: {"curated": True, "np": ("#332820", "#fef3c7", "#c48a54", "#334155", "#d97706"), "sp": ("#382f1a", "#fef08a", "#ca8a3e", "#1e3a8a", "#d97706")},
    509: {"curated": True, "np": ("#2d1e40", "#7e22ce", "#fef3c7", "#f472b6", "#22c55e"), "sp": ("#1a2645", "#2563eb", "#fef3c7", "#ec4899", "#facc15")},
    510: {"curated": True, "np": ("#2b1c40", "#7e22ce", "#facc15", "#ec4899", "#22c55e"), "sp": ("#3d1c26", "#be123c", "#fde047", "#f472b6", "#22c55e")},
    511: {"curated": True, "np": ("#1c3820", "#22c55e", "#fef3c7", "#4ade80", "#1e293b"), "sp": ("#1f3822", "#84cc16", "#fef9c3", "#bef264", "#1e293b")},
    513: {"curated": True, "np": ("#3d1c1c", "#ef4444", "#fef3c7", "#f97316", "#1e293b"), "sp": ("#3d1e28", "#e11d48", "#fff1f2", "#fb7185", "#1e293b")},
    514: {"curated": True, "np": ("#3d1a1c", "#dc2626", "#fef3c7", "#f97316", "#1e293b"), "sp": ("#3d1c28", "#be123c", "#ffe4e6", "#fb923c", "#1e293b")},
    515: {"curated": True, "np": ("#162e42", "#38bdf8", "#fef3c7", "#bae6fd", "#1e293b"), "sp": ("#163642", "#22d3ee", "#f0f9ff", "#a5f3fc", "#1e293b")},
    516: {"curated": True, "np": ("#162c45", "#0ea5e9", "#fef3c7", "#7dd3fc", "#1e293b"), "sp": ("#163642", "#06b6d4", "#ecfeff", "#67e8f9", "#1e293b")},
    517: {"curated": True, "np": ("#3d2434", "#f9a8d4", "#f43f5e", "#a855f7", "#dc2626"), "sp": ("#3a3118", "#fde047", "#22c55e", "#84cc16", "#dc2626")},
    518: {"curated": True, "np": ("#38203a", "#f472b6", "#c084fc", "#f3e8ff", "#1e293b"), "sp": ("#261e45", "#a855f7", "#3b82f6", "#dbeafe", "#1e293b")},
    519: {"curated": True, "np": ("#242833", "#94a3b8", "#f8fafc", "#f472b6", "#facc15"), "sp": ("#24332a", "#86efac", "#f8fafc", "#f472b6", "#facc15")},
    520: {"curated": True, "np": ("#242936", "#64748b", "#f8fafc", "#22c55e", "#facc15"), "sp": ("#22362a", "#4ade80", "#f8fafc", "#9333ea", "#facc15")},
    521: {"curated": True, "np": ("#222933", "#475569", "#22c55e", "#ec4899", "#facc15"), "sp": ("#263322", "#65a30d", "#a3e635", "#f472b6", "#fef08a")},
    522: {"curated": True, "np": ("#1e222e", "#1e293b", "#f8fafc", "#38bdf8", "#facc15"), "sp": ("#222042", "#312e81", "#f8fafc", "#22d3ee", "#facc15")},
    523: {"curated": True, "np": ("#1c202e", "#1e293b", "#f8fafc", "#facc15", "#38bdf8"), "sp": ("#241d42", "#312e81", "#f8fafc", "#fde047", "#38bdf8")},
    524: {"curated": True, "np": ("#1e2840", "#1e3a8a", "#f97316", "#d97706", "#0f172a"), "sp": ("#2c1e40", "#581c87", "#facc15", "#ca8a04", "#0f172a")},
    525: {"curated": True, "np": ("#1c2640", "#1e3a8a", "#f97316", "#fb923c", "#b45309"), "sp": ("#261c42", "#312e81", "#0ea5e9", "#67e8f9", "#64748b")},
    526: {"curated": True, "np": ("#1a2442", "#1e3a8a", "#ef4444", "#f97316", "#facc15"), "sp": ("#182d45", "#1e4e68", "#06b6d4", "#67e8f9", "#fde047")},
    527: {"curated": True, "np": ("#182d45", "#38bdf8", "#1e293b", "#f472b6", "#f8fafc"), "sp": ("#1f3820", "#4ade80", "#1e293b", "#f472b6", "#f8fafc")},
    528: {"curated": True, "np": ("#182c45", "#38bdf8", "#facc15", "#f472b6", "#1e3a8a"), "sp": ("#2b3818", "#a3e635", "#fde047", "#f472b6", "#0f766e")},
    529: {"curated": True, "np": ("#242836", "#334155", "#38bdf8", "#cbd5e1", "#fef3c7"), "sp": ("#2e1e3d", "#6b21a8", "#f472b6", "#e2e8f0", "#fef3c7")},
    530: {"curated": True, "np": ("#2c2224", "#44403c", "#dc2626", "#cbd5e1", "#fef3c7"), "sp": ("#262445", "#3b4990", "#f43f5e", "#e2e8f0", "#fef3c7")},
    531: {"curated": True, "np": ("#3d2432", "#f9a8d4", "#fef3c7", "#f472b6", "#38bdf8"), "sp": ("#352040", "#a855f7", "#fef9c3", "#c084fc", "#38bdf8")},
    532: {"curated": True, "np": ("#332820", "#cbd5e1", "#a16236", "#f472b6", "#1e293b"), "sp": ("#382c1c", "#fde68a", "#92400e", "#f472b6", "#1e293b")},
    533: {"curated": True, "np": ("#302626", "#cbd5e1", "#64748b", "#f43f5e", "#1e293b"), "sp": ("#382c1c", "#fde047", "#64748b", "#fb7185", "#1e293b")},
    534: {"curated": True, "np": ("#332620", "#a8794b", "#94a3b8", "#f43f5e", "#f8fafc"), "sp": ("#3d241c", "#ea580c", "#94a3b8", "#f472b6", "#f8fafc")},
    535: {"curated": True, "np": ("#182d42", "#fef3c7", "#38bdf8", "#1e293b", "#facc15"), "sp": ("#383118", "#fef08a", "#f59e0b", "#451a03", "#f97316")},
    536: {"curated": True, "np": ("#162c45", "#38bdf8", "#1e3a8a", "#fef3c7", "#facc15"), "sp": ("#163834", "#2dd4bf", "#f59e0b", "#fef08a", "#f97316")},
    537: {"curated": True, "np": ("#162845", "#2563eb", "#38bdf8", "#1e293b", "#ef4444"), "sp": ("#163834", "#14b8a6", "#facc15", "#1e293b", "#ef4444")},
    538: {"curated": True, "np": ("#3d1c1c", "#dc2626", "#f8fafc", "#1e293b", "#facc15"), "sp": ("#3d2418", "#ea580c", "#f8fafc", "#1e293b", "#facc15")},
    539: {"curated": True, "np": ("#162a45", "#2563eb", "#f8fafc", "#1e293b", "#facc15"), "sp": ("#242045", "#4f46e5", "#f8fafc", "#1e293b", "#facc15")},
    540: {"curated": True, "np": ("#24381c", "#22c55e", "#facc15", "#f97316", "#1e293b"), "sp": ("#1c3824", "#10b981", "#bef264", "#f97316", "#1e293b")},
    541: {"curated": True, "np": ("#1f381c", "#22c55e", "#fef08a", "#15803d", "#1e293b"), "sp": ("#26381c", "#84cc16", "#fde047", "#3f6212", "#1e293b")},
    542: {"curated": True, "np": ("#23381c", "#facc15", "#22c55e", "#15803d", "#ef4444"), "sp": ("#2d381c", "#fde047", "#84cc16", "#16a34a", "#ef4444")},
    543: {"curated": True, "np": ("#3b1c26", "#be123c", "#15803d", "#1e293b", "#facc15"), "sp": ("#3d221c", "#dc2626", "#16a34a", "#1e293b", "#fde047")},
    544: {"curated": True, "np": ("#2b1e3d", "#6d28d9", "#be123c", "#312e81", "#facc15"), "sp": ("#162c45", "#1d4ed8", "#06b6d4", "#1e3a8a", "#fde047")},
    545: {"curated": True, "np": ("#3b1a28", "#be123c", "#312e81", "#1e293b", "#facc15"), "sp": ("#163834", "#dc2626", "#06b6d4", "#facc15", "#fde047")},
}


def build_v43_unova_a_body(dex: int, c1: str, c2: str, c3: str, eye: str) -> List[str] | None:
    S = OUTLINE
    s: List[str] = []

    if dex == 494:  # Victini: victory myth sprite with iconic giant V-ears, twin tail-wings & cheerful pose
        s += [
            # Twin cream victory wing-tails fanning behind lower body
            f'<path d="M210,330 C142,324 102,286 98,256 C128,258 158,274 186,294 C156,296 124,296 112,318 C142,338 182,346 218,348 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M302,330 C370,324 410,286 414,256 C384,258 354,274 326,294 C356,296 388,296 400,318 C370,338 330,346 294,348 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Giant iconic orange/red V-shaped victory ears soaring upward
            f'<path d="M214,186 C168,144 128,96 106,58 C146,72 192,108 242,162 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M298,186 C344,144 384,96 406,58 C366,72 320,108 270,162 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M138,88 C166,104 196,128 224,158" fill="none" stroke="{c3}" stroke-width="7" stroke-linecap="round"/>',
            f'<path d="M374,88 C346,104 316,128 288,158" fill="none" stroke="{c3}" stroke-width="7" stroke-linecap="round"/>',
            # Pointed orange/red boots & rounded chibi torso
            f'<path d="M208,366 C198,396 206,416 228,414 C240,412 246,396 242,370 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M304,366 C314,396 306,416 284,414 C272,412 266,396 270,370 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M212,278 C192,316 196,374 256,378 C316,374 320,316 300,278 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_shadow("M296,288 C312,324 304,368 256,376 C286,366 298,332 292,292 Z", 0.16),
            # Cheerful raised orange/red arms
            f'<path d="M206,294 C166,282 142,254 150,234 C162,226 184,246 212,268 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M306,294 C346,282 370,254 362,234 C350,226 328,246 300,268 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Large adorable cream head with orange/red top crown & cheek tufts
            f'<path d="M180,214 C174,162 212,134 256,134 C300,134 338,162 332,214 C330,256 298,284 256,284 C214,284 182,256 180,214 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M196,162 C214,136 298,136 316,162 C292,172 272,182 256,192 C240,182 220,172 196,162 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            cel_highlight(224, 174, 24, 11, -20, 0.30),
            cel_shadow("M328,208 C328,252 296,280 256,282 C290,274 316,246 320,208 Z", 0.16),
            # Giant sparkling sky-blue eyes + happy cat smile with cute fang
            *cute_eyes(222, 290, 218, r=18.0, iris=eye, sclera="#ffffff", blush="#fb7185"),
            f'<path d="M236,246 Q256,262 276,246" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
            f'<polygon points="244,251 249,261 254,252" fill="#ffffff" stroke="{S}" stroke-width="2.5"/>',
        ]
        return s

    if dex == 495:  # Snivy: smug bipedal grass snake with pointed snout, gold shoulder curls & 3-point leaf tail
        s += [
            # Curving tail + sharp 3-lobed leaf fan
            f'<path d="M286,350 C342,354 380,318 392,264 C396,246 376,246 370,266 C360,304 330,324 286,322 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M386,258 L362,196 L398,214 L430,176 L422,232 L456,246 L402,268 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M390,256 L418,204 M396,254 L436,242" stroke="{S}" stroke-width="4" opacity="0.45" stroke-linecap="round"/>',
            # Bipedal slender legs & small feet
            f'<path d="M214,368 C206,396 196,412 224,412 C238,412 242,394 240,368 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M276,368 C274,394 278,412 292,412 C320,412 310,396 302,368 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Sweeping golden collar flares behind neck
            f'<path d="M216,268 C166,252 146,216 170,192 C190,196 198,224 226,246 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M296,268 C346,252 366,216 342,192 C322,196 314,224 286,246 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Slender green torso with cream belly stripe
            f'<path d="M222,248 C196,294 200,366 256,374 C312,366 316,294 290,248 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M236,254 C224,298 226,356 256,368 C286,356 288,298 276,254 Z" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<path d="M222,262 L290,262" stroke="{c3}" stroke-width="7" stroke-linecap="round"/>',
            cel_shadow("M296,268 C312,310 302,358 256,372 C286,360 296,318 292,272 Z", 0.18),
            # Confident little arms on hips
            f'<path d="M214,282 C188,292 186,314 208,322" fill="none" stroke="{S}" stroke-width="15" stroke-linecap="round"/>',
            f'<path d="M214,282 C188,292 186,314 208,322" fill="none" stroke="{c1}" stroke-width="7" stroke-linecap="round"/>',
            f'<path d="M298,282 C324,292 326,314 304,322" fill="none" stroke="{S}" stroke-width="15" stroke-linecap="round"/>',
            f'<path d="M298,282 C324,292 326,314 304,322" fill="none" stroke="{c1}" stroke-width="7" stroke-linecap="round"/>',
            # Pointed aristocratic snake head with cream lower jaw & yellow eye-stripe
            f'<path d="M160,184 C196,154 242,126 284,132 C314,140 328,170 314,204 C294,238 238,248 188,220 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M168,194 C202,216 254,226 306,204 C286,238 232,246 186,218 Z" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<path d="M180,192 Q242,208 308,190" fill="none" stroke="{c3}" stroke-width="7" stroke-linecap="round"/>',
            cel_highlight(246, 150, 26, 10, -14, 0.28),
            # Smug half-lidded crimson eyes + cheeky smirk
            *fierce_eyes(228, 286, 178, w=30, h=18, iris=eye, sclera="#ffffff"),
            f'<path d="M196,208 Q226,222 252,210" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 496:  # Servine: tall sleek upright vine serpent with sweeping high gold lapels & triple leaf tail
        s += [
            # Long sinuous vine tail with 3 distinct serrated leaf blades
            f'<path d="M286,368 C356,368 394,316 402,242 C404,226 382,228 378,248 C370,302 338,340 284,344 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M394,236 L362,172 L396,194 L424,148 L420,206 L456,216 L406,246 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M398,232 L416,174" stroke="{S}" stroke-width="4" opacity="0.45" stroke-linecap="round"/>',
            # Sweeping high royal gold collar wrapping up behind shoulders
            f'<path d="M214,254 C140,224 120,152 168,142 C192,150 202,196 232,226 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M298,254 C372,224 392,152 344,142 C320,150 310,196 280,226 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M168,162 Q184,194 214,226 M344,162 Q328,194 298,226" fill="none" stroke="#ffffff" stroke-width="4.5" opacity="0.34" stroke-linecap="round"/>',
            # Sinuous upright legs & tapering body with cream front sash
            f'<path d="M222,366 C214,398 206,414 232,414 C244,414 248,394 246,366 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M266,366 C264,394 268,414 280,414 C306,414 298,398 290,366 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M234,210 C206,262 204,352 256,386 C308,352 306,262 278,210 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M244,218 C228,274 228,342 256,378 C284,342 284,274 268,218 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M214,248 Q256,284 298,248 L292,268 Q256,302 220,268 Z" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            cel_shadow("M288,242 C304,296 296,356 256,382 C282,356 290,304 282,248 Z", 0.18),
            # Slender arms tucked elegantly
            f'<path d="M218,276 C192,292 194,316 218,320" fill="none" stroke="{S}" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M218,276 C192,292 194,316 218,320" fill="none" stroke="{c2}" stroke-width="6.5" stroke-linecap="round"/>',
            f'<path d="M294,276 C320,292 318,316 294,320" fill="none" stroke="{S}" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M294,276 C320,292 318,316 294,320" fill="none" stroke="{c2}" stroke-width="6.5" stroke-linecap="round"/>',
            # Narrow pointed Servine head with sweeping back crest
            f'<path d="M256,118 L298,94 L284,132 L318,120 L296,154 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M174,162 C208,132 254,114 294,128 C314,142 316,174 294,198 C272,222 222,220 186,188 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M184,174 C216,192 260,198 298,184 C278,216 226,218 186,188 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            cel_highlight(246, 136, 22, 9, -15, 0.28),
            *fierce_eyes(228, 280, 162, w=28, h=16, iris=eye, sclera="#ffffff"),
            f'<path d="M204,186 Q230,198 256,190" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 497:  # Serperior: majestic coiled royal serpent with grand fleur-de-lis collar & crown horns
        s += [
            # Triple emerald leaf tail fan sweeping left
            f'<path d="M136,368 L74,326 L108,374 L68,402 L126,396 L106,428 L156,392 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Majestic coiled legless S-curve serpent body (thick outline + cream belly + gold filigree)
            f'<path d="M132,374 C126,306 238,314 328,316 C388,316 402,256 352,232 C296,208 256,226 256,172" '
            f'fill="none" stroke="{S}" stroke-width="70" stroke-linecap="round"/>',
            f'<path d="M132,374 C126,306 238,314 328,316 C388,316 402,256 352,232 C296,208 256,226 256,172" '
            f'fill="none" stroke="{c1}" stroke-width="54" stroke-linecap="round"/>',
            f'<path d="M142,382 C152,324 246,332 330,330 C376,328 386,274 344,248" '
            f'fill="none" stroke="{c2}" stroke-width="24" stroke-linecap="round"/>',
            # Golden royal filigree swirl markings along coils
            f'<path d="M188,318 Q216,294 244,318 M282,318 Q312,294 342,318 M352,262 Q334,244 316,262" '
            f'fill="none" stroke="{c3}" stroke-width="8" stroke-linecap="round"/>',
            # Grand symmetrical golden fleur-de-lis royal collar wings
            f'<path d="M220,218 C126,196 92,118 158,108 C184,106 200,148 228,186 Z" fill="{c3}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M292,218 C386,196 420,118 354,108 C328,106 312,148 284,186 Z" fill="{c3}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M148,136 C168,154 192,174 218,194 M364,136 C344,154 320,174 294,194" fill="none" stroke="#ffffff" stroke-width="5" opacity="0.35" stroke-linecap="round"/>',
            # Emerald chest shield & central golden royal diamond
            f'<path d="M220,196 C214,254 232,296 256,312 C280,296 298,254 292,196 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="256,222 276,254 256,288 236,254" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Sweeping twin royal head horns & slender aristocratic head
            f'<path d="M226,128 L188,68 L244,110 M286,128 L324,68 L268,110" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M202,148 C222,108 290,108 310,148 C306,184 276,214 256,218 C236,214 206,184 202,148 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M214,166 C234,188 278,188 298,166 C288,198 268,214 256,216 C244,214 224,198 214,166 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            cel_highlight(244, 128, 22, 9, -15, 0.30),
            # Regal fierce crimson eyes
            *fierce_eyes(228, 284, 152, w=28, h=15, iris=eye, sclera="#ffffff"),
            f'<path d="M240,188 Q256,196 272,188" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 499:  # Pignite: stocky sumo fire-pig wrestler with dark singlet, gold belly swirls & flame tail
        s += [
            # Coiled spring tail with bright blazing flame tuft
            f'<path d="M336,336 C378,332 372,290 400,278" fill="none" stroke="{S}" stroke-width="16" stroke-linecap="round"/>',
            f'<path d="M336,336 C378,332 372,290 400,278" fill="none" stroke="{c2}" stroke-width="8" stroke-linecap="round"/>',
            f'<path d="M396,282 C388,246 416,222 426,204 C434,232 446,248 438,274 C428,292 406,294 396,282 Z" fill="{eye}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M408,274 C406,254 418,240 424,228 C428,248 432,260 426,274 Z" fill="{c3}"/>',
            # Sturdy sumo legs & dark hooves
            f'<path d="M188,354 L174,408 L226,408 L234,362 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M324,354 L338,408 L286,408 L278,362 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M174,394 L226,394 M286,394 L338,394" stroke="{c3}" stroke-width="6"/>',
            # Pointed dark pig ears flaring upward
            f'<polygon points="196,178 164,104 234,154" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="316,178 348,104 278,154" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Plump round wrestling torso (orange shoulders + dark singlet + bold gold swirls)
            f'<path d="M156,286 C156,216 196,158 256,158 C316,158 356,216 356,286 C356,356 318,386 256,386 C194,386 156,356 156,286 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Dark charcoal wrestler singlet across chest & lower torso
            f'<path d="M164,258 C196,274 316,274 348,258 C358,318 332,382 256,384 C180,382 154,318 164,258 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Signature golden-yellow swirl belly emblem
            f'<circle cx="256" cy="316" r="44" fill="none" stroke="{c3}" stroke-width="11"/>',
            f'<path d="M224,316 C238,292 274,292 288,316 C274,340 238,340 224,316 Z" fill="{c1}" stroke="{c3}" stroke-width="7"/>',
            cel_highlight(224, 184, 28, 12, -20, 0.28),
            cel_shadow("M346,246 C362,312 326,378 256,384 C308,372 340,320 338,252 Z", 0.20),
            # Muscular flexed orange arms with golden wrist cuffs
            f'<path d="M168,246 C122,250 106,288 128,316 C148,332 174,318 182,294 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M344,246 C390,250 406,288 384,316 C364,332 338,318 330,294 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="144" cy="306" rx="18" ry="11" transform="rotate(-28 144 306)" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="368" cy="306" rx="18" ry="11" transform="rotate(28 368 306)" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            # Forehead dark mask, fierce eyes, snout & upturned tusks
            f'<path d="M202,172 Q256,192 310,172 Q294,154 256,154 Q218,154 202,172 Z" fill="{c2}"/>',
            *fierce_eyes(218, 294, 206, w=32, h=18, iris="#ffffff", sclera="#fef08a"),
            f'<ellipse cx="256" cy="226" rx="28" ry="18" fill="{eye}" stroke="{S}" stroke-width="6.5"/>',
            f'<ellipse cx="246" cy="226" rx="4.5" ry="7" fill="{S}"/><ellipse cx="266" cy="226" rx="4.5" ry="7" fill="{S}"/>',
            f'<polygon points="222,248 212,230 232,244" fill="#ffffff" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<polygon points="290,248 300,230 280,244" fill="#ffffff" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 500:  # Emboar: towering flame-bearded boar king (Normal orange fire / Shiny iconic electric-blue fire!)
        s += [
            # Blazing flamed tail whipping out right
            f'<path d="M352,334 C394,324 416,288 424,244 C442,268 446,304 426,332 C408,354 378,356 352,348 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M388,332 C412,316 420,290 422,266 C432,290 426,318 402,336 Z" fill="{c3}"/>',
            # Massive blazing fire beard & shoulder collar rising dramatically behind head!
            f'<path d="M126,226 C110,164 148,118 186,144 C188,92 228,74 256,108 C284,74 324,92 326,144 C364,118 402,164 386,226 '
            f'C376,264 334,284 256,284 C178,284 136,264 126,226 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M150,218 C144,174 172,148 196,166 C204,126 234,112 256,138 C278,112 308,126 316,166 C340,148 368,174 362,218 '
            f'C346,248 310,264 256,264 C202,264 166,248 150,218 Z" fill="{c3}"/>',
            # Thick stomping armored legs
            f'<path d="M174,344 L158,414 L222,414 L232,354 Z" fill="{eye}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M338,344 L354,414 L290,414 L280,354 Z" fill="{eye}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M164,394 L220,394 M292,394 L348,394" stroke="#facc15" stroke-width="7"/>',
            # Hulking armored sumo body + bold golden swirling torso plates
            f'<path d="M152,276 C150,218 194,188 256,188 C318,188 362,218 360,276 C358,348 320,386 256,386 C192,386 154,348 152,276 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M160,274 C196,292 316,292 352,274 C358,334 326,384 256,384 C186,384 154,334 160,274 Z" fill="{eye}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Golden royal chest & belt filigree
            f'<path d="M188,312 C214,288 240,294 256,318 C272,294 298,288 324,312 C308,344 278,354 256,336 C234,354 204,344 188,312 Z" '
            f'fill="none" stroke="#facc15" stroke-width="10" stroke-linejoin="round"/>',
            cel_shadow("M346,246 C362,310 328,378 256,384 C308,372 340,320 338,252 Z", 0.22),
            # Massive dark armored fists with gold gauntlets
            f'<path d="M162,244 C112,244 92,286 114,324 C134,346 168,334 176,304 Z" fill="{eye}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M350,244 C400,244 420,286 398,324 C378,346 344,334 336,304 Z" fill="{eye}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M114,284 L164,284 M348,284 L398,284" stroke="#facc15" stroke-width="8" stroke-linecap="round"/>',
            # Boar king head with pointed dark ears, heavy brow, wide snout & curved tusks
            f'<polygon points="204,166 184,116 232,148" fill="{eye}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="308,166 328,116 280,148" fill="{eye}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M194,196 C192,150 222,134 256,134 C290,134 320,150 318,196 C316,232 292,250 256,250 C220,250 196,232 194,196 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(234, 152, 22, 10, -18, 0.25),
            *fierce_eyes(224, 288, 182, w=30, h=16, iris="#dc2626", sclera="#fef08a"),
            f'<ellipse cx="256" cy="208" rx="30" ry="18" fill="{eye}" stroke="{S}" stroke-width="6.5"/>',
            f'<ellipse cx="245" cy="208" rx="4.5" ry="7" fill="#facc15"/><ellipse cx="267" cy="208" rx="4.5" ry="7" fill="#facc15"/>',
            f'<polygon points="212,234 196,198 228,224" fill="#fef9c3" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="300,234 316,198 284,224" fill="#fef9c3" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Blazing flame chin beard lapping over chest
            f'<path d="M206,234 L224,268 L242,248 L256,278 L270,248 L288,268 L306,234 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 501:  # Oshawott: adorable sea-otter with big white head, dark ears, blue body & iconic belly scalchop!
        s += [
            # Flat wide dark-navy otter tail peeking right
            f'<path d="M308,354 C362,356 400,334 398,306 C394,284 358,296 312,324 Z" fill="{eye}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Dark navy otter feet
            f'<ellipse cx="212" cy="396" rx="32" ry="18" fill="{eye}" stroke="{S}" stroke-width="7.5"/>',
            f'<ellipse cx="300" cy="396" rx="32" ry="18" fill="{eye}" stroke="{S}" stroke-width="7.5"/>',
            # Plump sky-blue teardrop torso
            f'<path d="M188,292 C178,348 200,394 256,396 C312,394 334,348 324,292 C314,258 198,258 188,292 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_shadow("M318,288 C332,340 310,388 256,394 C294,386 314,344 312,292 Z", 0.18),
            # Iconic scalloped cream-yellow scalchop shell worn on belly!
            f'<path d="M222,320 C216,294 296,294 290,320 C288,344 274,362 256,364 C238,362 224,344 222,320 Z" '
            f'fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M256,358 L256,302 M256,358 L236,308 M256,358 L276,308" stroke="{S}" stroke-width="4" opacity="0.5" stroke-linecap="round"/>',
            # Short white otter arms
            f'<path d="M194,298 C156,296 144,316 158,332 C172,342 194,334 204,322 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M318,298 C356,296 368,316 354,332 C340,342 318,334 308,322 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Dark triangular otter ears on sides of head
            f'<path d="M174,174 L138,126 L204,142 Z" fill="{eye}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M338,174 L374,126 L308,142 Z" fill="{eye}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Oversized adorable crisp white round head
            f'<ellipse cx="256" cy="204" rx="86" ry="74" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_highlight(224, 162, 30, 14, -20, 0.35),
            cel_shadow("M336,196 C340,244 302,276 256,276 C296,268 324,240 328,196 Z", 0.14),
            # Expressive cute oval eyes, brown oval otter nose, freckles & cheerful smile
            *cute_eyes(216, 296, 198, r=14.0, iris="#1e293b", sclera="#ffffff"),
            f'<ellipse cx="256" cy="218" rx="18" ry="12" fill="#92400e" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="251" cy="214" rx="6" ry="3.5" fill="#ffffff" opacity="0.45"/>',
            f'<circle cx="192" cy="222" r="3.5" fill="{S}"/><circle cx="202" cy="230" r="3.5" fill="{S}"/><circle cx="186" cy="232" r="3.5" fill="{S}"/>',
            f'<circle cx="320" cy="222" r="3.5" fill="{S}"/><circle cx="310" cy="230" r="3.5" fill="{S}"/><circle cx="326" cy="232" r="3.5" fill="{S}"/>',
            f'<path d="M236,240 Q256,256 276,240" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 503:  # Samurott: noble quadrupedal samurai sea-lion with conch-shell helmet, grand mustache & seamitar armor!
        s += [
            # Broad plated navy/cream fan tail sweeping back
            f'<path d="M332,302 C388,286 436,256 442,216 C446,264 426,316 382,342 C356,354 334,348 326,334 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M366,296 L426,246 M366,320 L422,286" stroke="{c2}" stroke-width="7" stroke-linecap="round"/>',
            # Powerful quadrupedal back & front legs with ivory seamitar leg-armor plates
            f'<path d="M286,336 L306,406 L346,406 L336,336 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M162,334 L148,408 L194,408 L208,338 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M226,342 L222,412 L268,412 L272,344 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Layered ivory shell armor gauntlets (seamitar sheaths) on forelegs
            f'<path d="M150,330 L198,322 L192,384 L144,378 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M222,334 L272,334 L268,392 L220,388 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Heavy muscular sea-lion torso & dark belly mane
            f'<path d="M164,274 C166,228 242,222 332,256 C366,274 366,334 328,354 C266,374 176,360 164,274 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M174,314 C214,352 294,362 342,336 C322,366 234,376 174,314 Z" fill="{c3}"/>',
            cel_shadow("M346,272 C364,312 344,348 296,358 C328,342 344,312 342,276 Z", 0.20),
            # Iconic tall spiraling ivory conch-shell samurai helmet with sharp forward horn!
            f'<path d="M162,158 C166,102 222,68 274,98 C306,120 302,164 268,186 C230,198 178,188 162,158 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M188,128 C216,110 256,114 278,136 M178,154 C214,142 254,144 276,162" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
            f'<polygon points="186,128 112,78 212,102" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_highlight(232, 108, 24, 10, -16, 0.30),
            # Noble blue sea-lion head beneath helmet + fierce crimson samurai eyes
            f'<path d="M166,178 C176,154 252,154 264,186 C268,224 242,254 206,254 C174,254 156,216 166,178 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            *fierce_eyes(184, 232, 198, w=26, h=14, iris=eye, sclera="#ffffff"),
            # Grand sweeping white samurai mustache & flowing chest beard!
            f'<path d="M174,224 C122,226 98,256 108,284 C138,274 162,256 184,244 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M236,224 C288,226 312,256 302,284 C272,274 248,256 226,244 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M176,242 L206,304 L236,242 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<ellipse cx="206" cy="218" rx="14" ry="9" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
        ]
        return s

    if dex == 504:  # Patrat: alert upright chipmunk-meerkat lookout with puffy cheeks & hypnotic ringed eyes
        s += [
            # Erect bushy tail with cream tip
            f'<path d="M300,348 C354,344 388,284 384,204 C378,176 352,182 350,214 C346,274 328,314 294,322 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M352,216 C356,184 378,176 384,206 C386,226 376,242 356,238 Z" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            # Compact feet & upright body with cream belly
            f'<ellipse cx="216" cy="396" rx="28" ry="15" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="288" cy="396" rx="28" ry="15" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<path d="M198,286 C188,342 204,394 252,396 C300,394 316,342 306,286 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<ellipse cx="252" cy="336" rx="36" ry="44" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            cel_shadow("M302,292 C314,340 296,386 252,394 C284,384 300,344 298,296 Z", 0.18),
            # Small alert paws held near chest
            f'<path d="M204,306 C178,308 176,332 200,336 L218,326 Z" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M300,306 C326,308 328,332 304,336 L286,326 Z" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Rounded dark-tipped chipmunk ears
            f'<ellipse cx="198" cy="142" rx="22" ry="30" transform="rotate(-18 198 142)" fill="{c3}" stroke="{S}" stroke-width="7.5"/>',
            f'<ellipse cx="306" cy="142" rx="22" ry="30" transform="rotate(18 306 142)" fill="{c3}" stroke="{S}" stroke-width="7.5"/>',
            f'<ellipse cx="198" cy="146" rx="10" ry="16" transform="rotate(-18 198 146)" fill="{c2}"/>',
            f'<ellipse cx="306" cy="146" rx="10" ry="16" transform="rotate(18 306 146)" fill="{c2}"/>',
            # Wide puffy-cheeked head + cream lower face
            f'<path d="M168,224 C164,170 202,144 252,144 C302,144 340,170 336,224 C338,266 306,290 252,290 C198,290 166,266 168,224 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M170,236 C198,220 228,236 252,232 C276,236 306,220 334,236 C332,272 298,288 252,288 C206,288 172,272 170,236 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            cel_highlight(224, 168, 26, 11, -18, 0.26),
            # Iconic hypnotic concentric ringed eyes (red/yellow normal, sky-blue/yellow shiny!)
            f'<circle cx="218" cy="204" r="22" fill="{eye}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="218" cy="204" r="13" fill="#facc15" stroke="{S}" stroke-width="3.5"/>',
            f'<circle cx="218" cy="204" r="5.5" fill="{S}"/>',
            f'<circle cx="211" cy="197" r="4" fill="#ffffff"/>',
            f'<circle cx="286" cy="204" r="22" fill="{eye}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="286" cy="204" r="13" fill="#facc15" stroke="{S}" stroke-width="3.5"/>',
            f'<circle cx="286" cy="204" r="5.5" fill="{S}"/>',
            f'<circle cx="279" cy="197" r="4" fill="#ffffff"/>',
            # Cute nose & buck-tooth chipmunk grin
            f'<ellipse cx="252" cy="232" rx="10" ry="7" fill="{S}"/>',
            f'<rect x="244" y="246" width="16" height="14" rx="4" fill="#ffffff" stroke="{S}" stroke-width="4"/>',
        ]
        return s

    if dex == 505:  # Watchog: tall stiff upright lookout meerkat with neon-yellow glowing vest stripes & hypnotic eyes
        s += [
            # Long upright whip-like tail with dark tip
            f'<path d="M294,368 C362,366 394,296 390,186" fill="none" stroke="{S}" stroke-width="24" stroke-linecap="round"/>',
            f'<path d="M294,368 C362,366 394,296 390,186" fill="none" stroke="{c1}" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M390,236 L390,182" stroke="{c3}" stroke-width="15" stroke-linecap="round"/>',
            # Tall upright feet & slender sentry torso
            f'<ellipse cx="218" cy="404" rx="28" ry="14" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="284" cy="404" rx="28" ry="14" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<path d="M206,238 C192,298 194,384 251,396 C308,384 310,298 296,238 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_shadow("M296,252 C308,314 296,378 251,394 C282,380 294,320 290,256 Z", 0.20),
            # Iconic neon-yellow high-visibility safety-vest cross stripes across chest & waist!
            f'<path d="M204,264 L298,324 M298,264 L204,324" stroke="{S}" stroke-width="22" stroke-linecap="round"/>',
            f'<path d="M204,264 L298,324 M298,264 L204,324" stroke="{c2}" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M200,342 Q251,356 302,342" fill="none" stroke="{S}" stroke-width="20" stroke-linecap="round"/>',
            f'<path d="M200,342 Q251,356 302,342" fill="none" stroke="{c2}" stroke-width="12" stroke-linecap="round"/>',
            # Slender dark-tipped arms held at alert
            f'<path d="M202,272 C172,292 170,322 192,334" fill="none" stroke="{S}" stroke-width="18" stroke-linecap="round"/>',
            f'<path d="M202,272 C172,292 170,322 192,334" fill="none" stroke="{c3}" stroke-width="10" stroke-linecap="round"/>',
            f'<path d="M300,272 C330,292 332,322 310,334" fill="none" stroke="{S}" stroke-width="18" stroke-linecap="round"/>',
            f'<path d="M300,272 C330,292 332,322 310,334" fill="none" stroke="{c3}" stroke-width="10" stroke-linecap="round"/>',
            # Pointed erect ears & head with wide fluffy cream cheek-whiskers
            f'<polygon points="204,142 186,88 232,126" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="298,142 316,88 270,126" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M174,196 L142,210 L176,226 L156,244 L251,252 L346,244 L326,226 L360,210 L328,196 Z" fill="#fef3c7" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M188,184 C186,138 216,118 251,118 C286,118 316,138 314,184 C314,224 288,246 251,246 C214,246 188,224 188,184 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Glowing neon-yellow forehead V-band
            f'<path d="M206,144 L251,164 L296,144" fill="none" stroke="{c2}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>',
            cel_highlight(230, 134, 20, 8, -16, 0.26),
            # Intense wide hypnotic ringed eyes
            f'<circle cx="222" cy="186" r="20" fill="{eye}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="222" cy="186" r="11" fill="#fde047" stroke="{S}" stroke-width="3"/>',
            f'<circle cx="222" cy="186" r="4.5" fill="{S}"/>',
            f'<circle cx="216" cy="180" r="3.5" fill="#ffffff"/>',
            f'<circle cx="280" cy="186" r="20" fill="{eye}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="280" cy="186" r="11" fill="#fde047" stroke="{S}" stroke-width="3"/>',
            f'<circle cx="280" cy="186" r="4.5" fill="{S}"/>',
            f'<circle cx="274" cy="180" r="3.5" fill="#ffffff"/>',
            f'<ellipse cx="251" cy="212" rx="9" ry="6" fill="{S}"/>',
            f'<path d="M236,226 Q251,236 266,226" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 506:  # Lillipup: adorable fluffy Yorkshire terrier puppy with starburst cream face-ruff & dark back saddle
        s += [
            # Wagging fluffy puppy tail
            f'<path d="M332,302 C368,284 388,252 372,236 C352,226 334,254 322,282 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Four stubby puppy paws
            f'<rect x="184" y="346" width="32" height="54" rx="14" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            f'<rect x="234" y="352" width="32" height="52" rx="14" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            f'<rect x="294" y="344" width="32" height="54" rx="14" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            f'<ellipse cx="200" cy="396" rx="16" ry="9" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            f'<ellipse cx="250" cy="400" rx="16" ry="9" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            f'<ellipse cx="310" cy="394" rx="16" ry="9" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            # Compact tan puppy torso with dark slate-navy back fur saddle
            f'<ellipse cx="268" cy="316" rx="82" ry="56" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M222,268 C264,252 320,264 344,296 C324,322 274,332 232,312 Z" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            cel_shadow("M342,298 C354,334 322,366 268,370 C306,360 334,336 336,302 Z", 0.18),
            # Large floppy fluffy rounded tan ears
            f'<path d="M168,184 C118,162 96,216 122,256 C144,274 174,254 182,222 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M286,184 C336,162 358,216 332,256 C310,274 280,254 272,222 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Tan rounded puppy skull behind starburst cream face-ruff
            f'<circle cx="227" cy="206" r="68" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            # Iconic spiky starburst fluffy cream face-ruff!
            f'<path d="M227,138 L244,162 L278,152 L272,186 L306,204 L276,226 L292,260 L256,256 L227,282 L198,256 L162,260 L178,226 L148,204 L182,186 L176,152 L210,162 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            cel_highlight(212, 168, 22, 10, -22, 0.30),
            # Adorable shiny puppy eyes, button nose & happy mouth
            *cute_eyes(198, 256, 206, r=12.5, iris=eye, sclera="#ffffff"),
            f'<ellipse cx="227" cy="224" rx="11" ry="8" fill="#dc2626" stroke="{S}" stroke-width="4.5"/>',
            f'<path d="M214,238 Q227,248 240,238" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 507:  # Herdier: sturdy loyal terrier with dark protective fur cloak & fluffy cream mustache
        s += [
            # Fluffy curled tail
            f'<path d="M342,294 C382,272 396,232 372,218 C350,214 336,246 330,276 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Sturdy tan legs
            f'<rect x="172" y="340" width="34" height="66" rx="14" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="228" y="346" width="34" height="62" rx="14" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="296" y="340" width="34" height="66" rx="14" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            # Sturdy body draped in thick dark protective fur cape
            f'<ellipse cx="268" cy="306" rx="88" ry="60" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M188,262 C234,238 326,244 358,292 C354,344 316,356 266,348 C222,358 188,336 188,262 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_shadow("M348,286 C362,324 330,352 276,352 C314,342 340,318 342,288 Z", 0.20),
            # Large floppy tan ears
            f'<path d="M164,174 C112,164 96,220 124,262 C148,274 174,250 178,216 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M276,174 C328,164 344,220 316,262 C292,274 266,250 262,216 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Noble terrier head + bushy eyebrows + lush cream mustache & beard
            f'<path d="M160,204 C158,148 192,130 220,130 C248,130 282,148 280,204 C280,248 254,274 220,274 C186,274 160,248 160,204 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(206, 152, 22, 10, -18, 0.26),
            # Fluffy cream beard & twin sweeping mustache tufts
            f'<path d="M148,236 C166,210 198,216 220,224 C242,216 274,210 292,236 C280,276 250,298 220,304 C190,298 160,276 148,236 Z" '
            f'fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M180,264 Q220,282 260,264" fill="none" stroke="{S}" stroke-width="4" opacity="0.4" stroke-linecap="round"/>',
            # Tufted cream eyebrows + brave eyes + dark nose
            f'<polygon points="172,184 214,178 206,198 168,196" fill="{c3}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<polygon points="268,184 226,178 234,198 272,196" fill="{c3}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            *cute_eyes(194, 246, 202, r=11.0, iris=eye, sclera="#ffffff"),
            f'<ellipse cx="220" cy="224" rx="14" ry="10" fill="{S}"/>',
        ]
        return s

    if dex == 508:  # Stoutland: majestic highland terrier with enormous sweeping cream mustache, bushy brow & shaggy cape
        s += [
            # Shaggy dark-slate cloak body & sturdy paws
            f'<path d="M342,296 C386,276 404,236 382,216 C358,210 342,244 334,276 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<rect x="174" y="344" width="38" height="66" rx="14" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="298" y="344" width="38" height="66" rx="14" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M156,276 C168,224 276,220 356,264 C378,298 370,362 324,376 L186,376 C152,362 146,318 156,276 Z" '
            f'fill="{c3}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_shadow("M352,276 C374,316 360,364 316,374 C344,356 356,318 348,280 Z", 0.22),
            # Giant drooping fluffy golden-tan ears framing head
            f'<path d="M168,164 C110,162 94,226 124,274 C148,286 174,256 182,214 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M306,164 C364,162 380,226 350,274 C326,286 300,256 292,214 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Golden-tan noble head + spiky forehead fur crest
            f'<path d="M172,188 C170,130 202,108 237,108 C272,108 304,130 302,188 C302,232 274,256 237,256 C200,256 172,232 172,188 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="204,126 196,86 226,112 237,76 248,112 278,86 270,126" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            cel_highlight(222, 134, 22, 10, -16, 0.28),
            # Enormous iconic sweeping cream-white mustache & cascading floor-length beard!
            f'<path d="M237,214 C194,202 124,218 96,284 C90,322 120,356 156,368 C178,342 198,318 214,292 '
            f'L237,396 L260,292 C276,318 296,342 318,368 C354,356 384,322 378,284 C350,218 280,202 237,214 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M130,298 Q166,262 208,254 M344,298 Q308,262 266,254 M237,264 L237,366" fill="none" stroke="{S}" stroke-width="5" opacity="0.4" stroke-linecap="round"/>',
            # Fluffy brow tufts + warm wise amber eyes + bold dark nose
            f'<path d="M176,166 Q204,154 232,174 M298,166 Q270,154 242,174" fill="none" stroke="{c1}" stroke-width="14" stroke-linecap="round"/>',
            *cute_eyes(206, 268, 188, r=11.0, iris=eye, sclera="#ffffff"),
            f'<ellipse cx="237" cy="212" rx="16" ry="11" fill="{S}"/>',
        ]
        return s

    if dex == 509:  # Purrloin: sleek mischievous purple cat with cream muzzle, pink eyelids & sickle-hook tail
        s += [
            # Iconic curving sickle-hook tail with pink-rose blade tip
            f'<path d="M294,352 C360,352 406,304 398,236 C394,202 366,184 346,196" fill="none" stroke="{S}" stroke-width="20" stroke-linecap="round"/>',
            f'<path d="M294,352 C360,352 406,304 398,236 C394,202 366,184 346,196" fill="none" stroke="{c1}" stroke-width="11" stroke-linecap="round"/>',
            f'<path d="M352,188 C326,182 320,214 344,226 C362,232 384,218 394,198 C380,192 366,190 352,188 Z" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Slender feline legs with cream paws
            f'<path d="M214,344 L204,406 L236,406 L242,350 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M276,344 L286,406 L318,406 L306,350 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<ellipse cx="218" cy="406" rx="18" ry="10" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="304" cy="406" rx="18" ry="10" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            # Sleek purple cat torso with cream crescent belly patch
            f'<path d="M214,256 C198,298 202,362 256,368 C310,362 314,298 298,256 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="316" rx="32" ry="40" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            cel_shadow("M296,266 C312,306 302,356 256,366 C286,356 296,314 292,270 Z", 0.18),
            # Graceful feline arms with white/cream mittens
            f'<path d="M214,274 C180,290 176,322 198,334 C210,336 220,322 222,302 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M298,274 C332,290 336,322 314,334 C302,336 292,322 290,302 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<circle cx="196" cy="328" r="11" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="316" cy="328" r="11" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            # Tall pointed cat ears with pink inner triangles
            f'<polygon points="196,174 174,94 238,144" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="316,174 338,94 274,144" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="198,162 186,116 226,146" fill="{c3}"/>',
            f'<polygon points="314,162 326,116 286,146" fill="{c3}"/>',
            # Sleek cat head with cream muzzle & pink forehead diamond
            f'<path d="M180,204 C178,154 214,134 256,134 C298,134 334,154 332,204 C330,248 296,272 256,272 C216,272 182,248 180,204 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M192,226 C214,210 298,210 320,226 C316,256 288,270 256,270 C224,270 196,256 192,226 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M204,186 Q226,170 246,186 M266,186 Q286,170 308,186" fill="none" stroke="{c3}" stroke-width="9" stroke-linecap="round"/>',
            cel_highlight(232, 152, 22, 9, -18, 0.28),
            # Sly emerald feline eyes + cute pink nose & cat smirk
            *fierce_eyes(224, 288, 198, w=30, h=16, iris=eye, sclera="#ffffff"),
            f'<polygon points="248,220 264,220 256,230" fill="{c3}" stroke="{S}" stroke-width="3.5" stroke-linejoin="round"/>',
            f'<path d="M236,240 Q246,248 256,238 Q266,248 276,240" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 510:  # Liepard: graceful prowling spotted leopard with golden accents & pink crescent-scythe tail
        s += [
            # Long graceful sweeping tail ending in pink crescent scythe
            f'<path d="M338,292 C394,274 426,216 404,162" fill="none" stroke="{S}" stroke-width="20" stroke-linecap="round"/>',
            f'<path d="M338,292 C394,274 426,216 404,162" fill="none" stroke="{c1}" stroke-width="11" stroke-linecap="round"/>',
            f'<path d="M406,158 C384,132 346,144 352,172 C368,158 388,162 404,180 C416,176 416,166 406,158 Z" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Lithe prowling legs (back + front with golden cuffs)
            f'<path d="M300,322 L326,406 L360,406 L342,320 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M266,330 L276,408 L308,408 L304,328 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M168,318 L142,408 L178,408 L206,324 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M214,324 L208,412 L242,412 L252,324 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="158" cy="408" rx="18" ry="9" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<ellipse cx="224" cy="412" rx="18" ry="9" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            # Slender arched leopard torso with golden belly & iconic leopard spots
            f'<path d="M164,268 C194,228 296,232 350,272 C368,298 358,336 320,344 C264,352 192,344 164,268 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M188,308 C236,332 296,334 338,318 C318,346 238,354 188,308 Z" fill="{c2}"/>',
            f'<circle cx="248" cy="276" r="14" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="294" cy="284" r="12" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="326" cy="296" r="9" fill="{c2}" stroke="{S}" stroke-width="3.5"/>',
            cel_shadow("M344,274 C362,306 344,338 304,344 C330,330 344,304 340,278 Z", 0.20),
            # Aristocratic slender neck & golden collar band
            f'<path d="M162,262 L176,184 L224,196 L220,274 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M166,244 Q196,262 224,244" fill="none" stroke="{c2}" stroke-width="11" stroke-linecap="round"/>',
            # Tall pointed golden-tipped ears & sleek feline head
            f'<polygon points="164,162 138,88 196,136" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="222,162 248,88 190,136" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="154,132 142,96 176,124" fill="{c2}"/><polygon points="232,132 244,96 210,124" fill="{c2}"/>',
            f'<path d="M138,184 C140,140 168,124 196,124 C224,124 252,140 250,184 C248,220 222,238 194,238 C166,238 140,220 138,184 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M150,204 C172,190 218,190 238,204 C232,228 214,238 194,238 C174,238 156,228 150,204 Z" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<path d="M154,168 Q172,154 188,168 M200,168 Q216,154 234,168" fill="none" stroke="{c3}" stroke-width="8" stroke-linecap="round"/>',
            *fierce_eyes(170, 218, 178, w=26, h=14, iris=eye, sclera="#ffffff"),
            f'<polygon points="186,202 202,202 194,212" fill="{c3}" stroke="{S}" stroke-width="3.5"/>',
        ]
        return s

    if dex == 511:  # Pansage: cheerful green grass monkey with iconic fluffy broccoli crest & twin-leaf tail
        s += [
            # Curling monkey tail ending in twin-leaf sprout
            f'<path d="M302,344 C368,346 404,296 392,246" fill="none" stroke="{S}" stroke-width="18" stroke-linecap="round"/>',
            f'<path d="M302,344 C368,346 404,296 392,246" fill="none" stroke="{c1}" stroke-width="9" stroke-linecap="round"/>',
            f'<path d="M392,246 C374,224 384,202 406,214 C418,196 440,208 424,234 C414,248 400,252 392,246 Z" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Monkey feet & lively compact torso
            f'<ellipse cx="218" cy="396" rx="28" ry="15" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="294" cy="396" rx="28" ry="15" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<path d="M204,274 C192,326 202,386 256,390 C310,386 320,326 308,274 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="332" rx="34" ry="44" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            cel_shadow("M304,284 C318,330 304,380 256,388 C288,378 302,336 298,288 Z", 0.18),
            # Expressive monkey arms waving cheerfully
            f'<path d="M206,288 C162,276 146,248 160,232 C174,226 194,248 214,272 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M306,288 C350,276 366,248 352,232 C338,226 318,248 298,272 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Large round monkey ears with cream inner ovals
            f'<ellipse cx="166" cy="196" rx="30" ry="36" transform="rotate(-14 166 196)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="346" cy="196" rx="30" ry="36" transform="rotate(14 346 196)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="168" cy="198" rx="16" ry="22" transform="rotate(-14 168 198)" fill="{c2}"/>',
            f'<ellipse cx="344" cy="198" rx="16" ry="22" transform="rotate(14 344 198)" fill="{c2}"/>',
            # Iconic fluffy broccoli-floret tuft atop head!
            f'<path d="M236,154 L232,126 C210,124 208,92 232,90 C240,70 272,70 280,90 C304,92 302,124 280,126 L276,154 Z" '
            f'fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="242" cy="102" r="10" fill="#ffffff" opacity="0.24"/>',
            # Round green monkey head with cream heart-shaped face mask
            f'<circle cx="256" cy="204" r="70" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M196,214 C194,174 226,164 256,184 C286,164 318,174 316,214 C314,252 288,272 256,272 C224,272 198,252 196,214 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            cel_highlight(228, 158, 22, 10, -22, 0.28),
            # Cute shiny eyes & cheerful smile
            *cute_eyes(226, 286, 206, r=12.0, iris=eye, sclera="#ffffff"),
            f'<ellipse cx="256" cy="222" rx="7" ry="4.5" fill="{S}"/>',
            f'<path d="M236,238 Q256,254 276,238" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 513:  # Pansear: fiery crimson monkey with iconic swirling teardrop flame-crest & puff-tip tail
        s += [
            # Curving red tail with fluffy flame-puff tip
            f'<path d="M302,344 C368,346 404,296 392,244" fill="none" stroke="{S}" stroke-width="18" stroke-linecap="round"/>',
            f'<path d="M302,344 C368,346 404,296 392,244" fill="none" stroke="{c1}" stroke-width="9" stroke-linecap="round"/>',
            f'<path d="M392,246 C374,228 386,196 410,188 C422,208 430,226 418,244 C410,254 398,252 392,246 Z" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Monkey feet & red torso with cream belly
            f'<ellipse cx="218" cy="396" rx="28" ry="15" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="294" cy="396" rx="28" ry="15" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<path d="M204,274 C192,326 202,386 256,390 C310,386 320,326 308,274 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="332" rx="34" ry="44" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            cel_shadow("M304,284 C318,330 304,380 256,388 C288,378 302,336 298,288 Z", 0.18),
            # Energetic arms raised on hips/cheering
            f'<path d="M206,288 C162,286 146,312 162,330 C178,338 200,326 214,310 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M306,288 C350,286 366,312 350,330 C334,338 312,326 298,310 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Big curved fiery ears
            f'<path d="M192,172 C142,150 124,196 150,228 C168,240 190,228 198,208 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M320,172 C370,150 388,196 362,228 C344,240 322,228 314,208 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="164" cy="202" rx="14" ry="18" fill="{c2}"/><ellipse cx="348" cy="202" rx="14" ry="18" fill="{c2}"/>',
            # Iconic swirling teardrop flame-crest atop head!
            f'<path d="M226,148 C218,108 248,66 286,74 C266,94 282,114 288,144 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M242,134 C240,108 258,92 272,94" fill="none" stroke="#ffffff" stroke-width="4.5" opacity="0.32" stroke-linecap="round"/>',
            # Round crimson head with cream heart face
            f'<circle cx="256" cy="204" r="68" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M198,214 C196,174 228,166 256,186 C284,166 316,174 314,214 C312,250 288,270 256,270 C224,270 200,250 198,214 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            cel_highlight(228, 160, 22, 10, -22, 0.28),
            *cute_eyes(226, 286, 206, r=12.0, iris=eye, sclera="#ffffff"),
            f'<ellipse cx="256" cy="222" rx="7" ry="4.5" fill="{S}"/>',
            f'<path d="M236,238 Q256,256 276,238 Z" fill="#ef4444" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 514:  # Simisear: charismatic brawny fire-ape with swirling flame hair, fluffy shoulder mane & fiery cuffs
        s += [
            # Long flaming monkey tail sweeping right
            f'<path d="M312,354 C382,356 416,296 402,226" fill="none" stroke="{S}" stroke-width="20" stroke-linecap="round"/>',
            f'<path d="M312,354 C382,356 416,296 402,226" fill="none" stroke="{c1}" stroke-width="11" stroke-linecap="round"/>',
            f'<path d="M402,228 C382,202 400,168 424,162 C438,186 444,210 428,230 C418,240 408,238 402,228 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Sturdy red legs & cream feet
            f'<path d="M204,354 L194,410 L236,410 L242,358 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M308,354 L318,410 L276,410 L270,358 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="212" cy="408" rx="22" ry="11" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="300" cy="408" rx="22" ry="11" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            # Broad brawny ape torso with cream chest & waist
            f'<path d="M188,248 C176,308 190,378 256,384 C322,378 336,308 324,248 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M210,256 C204,306 214,362 256,374 C298,362 308,306 302,256 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            cel_shadow("M318,266 C334,316 316,372 256,382 C294,370 314,324 310,270 Z", 0.20),
            # Massive fluffy fiery-orange shoulder mane wrapping neck!
            f'<path d="M156,264 C144,226 176,204 206,218 C222,204 290,204 306,218 C336,204 368,226 356,264 C338,288 302,282 256,288 C210,282 174,288 156,264 Z" '
            f'fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Expressive brawny cream arms with fluffy red-orange flame wrist-cuffs
            f'<path d="M186,268 C138,274 114,306 130,336 C148,350 176,336 188,312 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M326,268 C374,274 398,306 382,336 C364,350 336,336 324,312 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="154" cy="314" r="18" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="358" cy="314" r="18" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            # Large ape ears + towering swirling flame pompadour atop head!
            f'<ellipse cx="176" cy="176" rx="26" ry="32" transform="rotate(-14 176 176)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="336" cy="176" rx="26" ry="32" transform="rotate(14 336 176)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M214,142 C196,94 236,56 286,64 C264,84 292,102 298,142 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="182" r="62" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M204,192 C204,158 232,150 256,168 C280,150 308,158 308,192 C306,226 284,244 256,244 C228,244 206,226 204,192 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            cel_highlight(234, 140, 20, 9, -18, 0.28),
            *fierce_eyes(228, 284, 184, w=26, h=14, iris=eye, sclera="#ffffff"),
            f'<path d="M234,214 Q256,228 278,214" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 515:  # Panpour: cheerful sky-blue water monkey with frothy fountain geyser crest & serene closed smile
        s += [
            # Curving water monkey tail with frothy splash-droplet tip
            f'<path d="M302,344 C368,346 404,296 392,244" fill="none" stroke="{S}" stroke-width="18" stroke-linecap="round"/>',
            f'<path d="M302,344 C368,346 404,296 392,244" fill="none" stroke="{c1}" stroke-width="9" stroke-linecap="round"/>',
            f'<path d="M392,246 C374,230 388,200 408,190 C422,210 434,230 416,248 Z" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Cute feet & compact blue torso with cream belly
            f'<ellipse cx="218" cy="396" rx="28" ry="15" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="294" cy="396" rx="28" ry="15" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<path d="M204,274 C192,326 202,386 256,390 C310,386 320,326 308,274 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="332" rx="34" ry="44" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            cel_shadow("M304,284 C318,330 304,380 256,388 C288,378 302,336 298,288 Z", 0.18),
            # Playful arms raised out
            f'<path d="M206,288 C162,276 146,252 162,236 C178,230 198,250 214,272 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M306,288 C350,276 366,252 350,236 C334,230 314,250 298,272 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Wide flared rounded blue monkey ears
            f'<ellipse cx="164" cy="196" rx="30" ry="34" transform="rotate(-14 164 196)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="348" cy="196" rx="30" ry="34" transform="rotate(14 348 196)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="166" cy="198" rx="16" ry="20" transform="rotate(-14 166 198)" fill="{c2}"/>',
            f'<ellipse cx="346" cy="198" rx="16" ry="20" transform="rotate(14 346 198)" fill="{c2}"/>',
            # Iconic 3-spout frothy water fountain crest atop head!
            f'<path d="M236,154 L232,126 C204,122 194,94 218,86 C230,84 240,94 244,104 C244,72 268,72 268,104 C272,94 282,84 294,86 C318,94 308,122 280,126 L276,154 Z" '
            f'fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Round sky-blue head with cream face
            f'<circle cx="256" cy="204" r="68" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M198,214 C196,174 228,166 256,186 C284,166 316,174 314,214 C312,250 288,270 256,270 C224,270 200,250 198,214 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            cel_highlight(228, 160, 22, 10, -22, 0.30),
            # Canonical happy serene closed crescent eyes + joyful smile
            f'<path d="M210,206 Q226,190 242,206 M270,206 Q286,190 302,206" fill="none" stroke="{S}" stroke-width="6.5" stroke-linecap="round"/>',
            f'<ellipse cx="206" cy="220" rx="10" ry="5.5" fill="#fb7185" opacity="0.45"/>',
            f'<ellipse cx="306" cy="220" rx="10" ry="5.5" fill="#fb7185" opacity="0.45"/>',
            f'<ellipse cx="256" cy="220" rx="7" ry="4.5" fill="{S}"/>',
            f'<path d="M236,236 Q256,252 276,236" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 516:  # Simipour: groovy chilled cerulean water ape with cascading water dreadlocks & wavy water skirt
        s += [
            # Flowing water tail with fountain splash tip
            f'<path d="M312,354 C382,356 418,298 404,228" fill="none" stroke="{S}" stroke-width="20" stroke-linecap="round"/>',
            f'<path d="M312,354 C382,356 418,298 404,228" fill="none" stroke="{c1}" stroke-width="11" stroke-linecap="round"/>',
            f'<path d="M404,228 C380,214 384,186 404,174 C412,190 422,184 432,196 C440,214 424,236 404,228 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Slender blue legs & cream feet
            f'<path d="M208,356 L198,410 L238,410 L244,360 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M304,356 L314,410 L274,410 L268,360 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="216" cy="408" rx="22" ry="10" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="296" cy="408" rx="22" ry="10" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            # Graceful cream upper torso + iconic ruffled wavy blue water-skirt!
            f'<path d="M206,234 C196,284 202,344 256,352 C310,344 316,284 306,234 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M188,308 C176,342 184,376 218,376 C238,386 274,386 294,376 C328,376 336,342 324,308 C294,322 218,322 188,308 Z" '
            f'fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M214,324 L210,368 M256,326 L256,374 M298,324 L302,368" stroke="{S}" stroke-width="4" opacity="0.4" stroke-linecap="round"/>',
            # Graceful arms with pale-blue water cuffs
            f'<path d="M204,258 C154,268 134,302 150,328 C166,340 190,324 204,298 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M308,258 C358,268 378,302 362,328 C346,340 322,324 308,298 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Big ape ears + iconic cascading water dreadlocks flowing down both sides of head!
            f'<ellipse cx="176" cy="176" rx="26" ry="30" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            f'<ellipse cx="336" cy="176" rx="26" ry="30" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            f'<path d="M204,132 C154,142 126,204 138,268 C156,280 182,258 192,216 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M308,132 C358,142 386,204 374,268 C356,280 330,258 320,216 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M216,138 C218,90 248,70 278,86 C298,98 304,126 296,144 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Head & chill smiling face
            f'<circle cx="256" cy="184" r="62" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M204,194 C204,160 232,152 256,170 C280,152 308,160 308,194 C306,226 284,244 256,244 C228,244 206,226 204,194 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            cel_highlight(236, 138, 20, 9, -18, 0.28),
            f'<path d="M214,186 Q228,174 242,186 M270,186 Q284,174 298,186" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
            f'<path d="M236,214 Q256,228 276,214" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 517:  # Munna: plump floating pastel-pink dream tapir covered in vivid 5-petal flowers
        s += [
            # Soft dream aura shimmer rings floating beneath
            f'<ellipse cx="256" cy="396" rx="76" ry="14" fill="{c3}" opacity="0.28"/>',
            # Four adorable stubby floating tapir legs
            f'<ellipse cx="182" cy="342" rx="22" ry="26" transform="rotate(14 182 342)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="230" cy="356" rx="20" ry="24" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="294" cy="354" rx="20" ry="24" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="336" cy="336" rx="22" ry="26" transform="rotate(-14 336 336)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            # Plump floating oval dream-tapir body with rounded snout left & cute stubby tail right
            f'<path d="M116,256 C116,184 184,132 268,136 C348,140 396,192 394,258 C392,326 334,364 256,364 C184,364 140,334 126,294 C118,282 116,270 116,256 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Small stubby tapir snout protruding left
            f'<path d="M126,232 C98,236 92,268 114,284 C128,290 144,284 150,268" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linecap="round"/>',
            cel_highlight(218, 172, 42, 18, -18, 0.30),
            cel_shadow("M386,238 C394,306 342,358 256,362 C320,352 372,308 378,242 Z", 0.18),
            # Iconic floral 5-petal dream blossom patterns across side & back!
            f'<g fill="{c2}" stroke="{S}" stroke-width="3.5">'
            f'<circle cx="246" cy="212" r="16"/><circle cx="272" cy="196" r="16"/><circle cx="292" cy="220" r="16"/>'
            f'<circle cx="280" cy="248" r="16"/><circle cx="250" cy="244" r="16"/>'
            f'</g><circle cx="268" cy="224" r="11" fill="{c3}" stroke="{S}" stroke-width="3"/>',
            f'<g fill="{c2}" stroke="{S}" stroke-width="3.5">'
            f'<circle cx="332" cy="262" r="13"/><circle cx="354" cy="252" r="13"/><circle cx="364" cy="274" r="13"/>'
            f'<circle cx="348" cy="292" r="13"/><circle cx="328" cy="284" r="13"/>'
            f'</g><circle cx="346" cy="272" r="9" fill="{c3}" stroke="{S}" stroke-width="2.5"/>',
            f'<circle cx="212" cy="296" r="14" fill="{c2}" stroke="{S}" stroke-width="3.5"/>',
            f'<circle cx="212" cy="296" r="6" fill="{c3}"/>',
            # Cute small rounded ears + sweet ruby-red oval eyes
            f'<ellipse cx="186" cy="166" rx="16" ry="22" transform="rotate(-24 186 166)" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="176" cy="238" rx="11" ry="14" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="172" cy="233" r="4" fill="#ffffff"/>',
            f'<path d="M120,270 Q138,278 152,270" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 518:  # Musharna: serene floating curled dream tapir with billowing magical forehead dream-mist!
        s += [
            # Billowing magical swirling dream-mist clouds pouring from forehead across top & right!
            f'<path d="M214,174 C162,134 176,74 236,78 C264,54 328,58 346,96 C402,94 434,144 406,190 C428,224 402,272 358,266 '
            f'C340,224 316,184 268,170 C246,164 228,168 214,174 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M222,124 Q256,96 296,118 M326,124 Q366,118 384,154 M360,188 Q388,208 372,238" fill="none" stroke="#ffffff" stroke-width="6" opacity="0.38" stroke-linecap="round"/>',
            # Floating curled fetal dream-tapir body (lavender underside + orchid-pink back)
            f'<path d="M138,266 C134,196 198,162 276,174 C350,186 382,248 364,316 C348,378 278,402 214,386 C158,370 140,322 138,266 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Soft pale-lavender curled belly & tucked dream limbs
            f'<path d="M188,286 C202,256 268,262 292,298 C306,336 276,374 228,370 C190,364 174,322 188,286 Z" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="212" cy="304" rx="26" ry="18" transform="rotate(-18 212 304)" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="274" cy="342" rx="28" ry="20" transform="rotate(18 274 342)" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            cel_highlight(246, 198, 34, 14, -14, 0.28),
            cel_shadow("M356,246 C374,306 336,376 256,388 C312,374 352,324 350,252 Z", 0.18),
            # Curved tapir trunk-snout & forehead mist-vent gem
            f'<path d="M168,224 C122,226 106,268 130,294 C148,308 176,296 184,274 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="206" cy="186" rx="18" ry="12" transform="rotate(-24 206 186)" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            # Small oval ear + serene peacefully closed sleeping crescent eyes
            f'<ellipse cx="242" cy="212" rx="16" ry="24" transform="rotate(16 242 212)" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<path d="M174,242 Q194,258 216,244" fill="none" stroke="{S}" stroke-width="6.5" stroke-linecap="round"/>',
            f'<path d="M188,248 L184,258 M200,250 L200,260" stroke="{S}" stroke-width="3.5" stroke-linecap="round"/>',
            # Decorative swirl markings on curled back
            f'<path d="M294,232 C322,232 334,264 314,282 C298,292 284,276 296,262" fill="none" stroke="{c2}" stroke-width="7" stroke-linecap="round"/>',
        ]
        return s

    if dex == 519:  # Pidove: plump adorable city pigeon with iconic white chest heart & pink heart-shaped cere!
        s += [
            # Angled layered tail feathers fanning right
            f'<path d="M326,326 L414,344 L396,368 L422,380 L318,368 Z" fill="#475569" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Cute pink pigeon feet
            f'<path d="M214,376 L208,408 M208,408 L190,414 M208,408 L226,414" stroke="{c3}" stroke-width="9" stroke-linecap="round"/>',
            f'<path d="M276,376 L282,408 M282,408 L264,414 M282,408 L300,414" stroke="{c3}" stroke-width="9" stroke-linecap="round"/>',
            # Plump rounded pigeon torso
            f'<path d="M162,296 C158,238 228,224 306,258 C356,282 362,346 318,374 C266,398 168,380 162,296 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Iconic white heart-shaped chest patch!
            f'<path d="M216,324 C194,296 170,312 182,336 C194,358 216,370 216,370 C216,370 238,358 250,336 C262,312 238,296 216,324 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            # Sculpted folded pigeon wing with dark slate bars & white trim
            f'<path d="M244,274 C286,262 346,284 358,326 C330,352 276,352 246,324 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M266,294 L334,306 M270,314 L338,326" stroke="#334155" stroke-width="7" stroke-linecap="round"/>',
            cel_shadow("M346,296 C358,334 332,370 278,382 C314,368 340,336 340,300 Z", 0.18),
            # Round pigeon head with dark nape collar
            f'<circle cx="206" cy="202" r="58" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M168,246 Q206,264 246,246" fill="none" stroke="#334155" stroke-width="9" stroke-linecap="round"/>',
            cel_highlight(194, 168, 20, 10, -24, 0.30),
            # Iconic pink heart-shaped cere + short hooked beak + bright golden-yellow eye
            f'<polygon points="154,204 118,218 156,232" fill="#475569" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M158,200 C148,188 134,198 144,210 C150,218 158,220 158,220 C158,220 166,216 170,206 C174,194 164,188 158,200 Z" '
            f'fill="{c3}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            *cute_eyes(188, 228, 198, r=11.0, iris=eye, sclera="#ffffff"),
        ]
        return s

    if dex == 520:  # Tranquill: sleek upright dove-pheasant with sculpted wings, emerald tail/chest trim & head crest
        s += [
            # Long tapered dark/emerald tail feathers sweeping back
            f'<path d="M306,336 L422,386 L396,406 L414,424 L292,374 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M312,348 L404,394" stroke="{S}" stroke-width="4.5" opacity="0.45"/>',
            # Slender bird legs & talons
            f'<path d="M222,366 L216,410 M216,410 L196,416 M216,410 L236,416" stroke="#f472b6" stroke-width="8.5" stroke-linecap="round"/>',
            f'<path d="M276,366 L282,410 M282,410 L262,416 M282,410 L302,416" stroke="#f472b6" stroke-width="8.5" stroke-linecap="round"/>',
            # Aerodynamic upright torso with crisp white breast & emerald belly band
            f'<path d="M174,274 C174,218 242,216 308,260 C346,290 344,354 294,376 C236,394 176,364 174,274 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M180,276 C188,244 236,248 256,282 C264,324 236,368 198,358 C176,342 174,306 180,276 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M192,346 Q244,376 304,354 C284,384 226,390 192,346 Z" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            # Sculpted layered folded wing with crisp white tip accents
            f'<path d="M236,260 C286,242 356,268 378,322 C346,352 284,348 244,312 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M294,272 L364,312 M276,294 L350,330" stroke="{c2}" stroke-width="6.5" stroke-linecap="round"/>',
            cel_shadow("M334,296 C348,336 322,370 274,380 C306,366 328,334 328,300 Z", 0.18),
            # Sleek upright neck, head & sweeping head-plume feathers
            f'<path d="M194,154 L244,104 L232,146 L268,120 L242,166 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<circle cx="204" cy="186" r="52" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_highlight(192, 156, 18, 9, -22, 0.28),
            # Golden cere, curved beak & alert fierce yellow eye
            f'<polygon points="158,186 116,198 158,214" fill="{eye}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<ellipse cx="162" cy="186" rx="14" ry="9" fill="{eye}" stroke="{S}" stroke-width="4.5"/>',
            *fierce_eyes(188, 224, 180, w=24, h=14, iris=eye, sclera="#ffffff"),
        ]
        return s

    if dex == 521:  # Unfezant: regal male pheasant with flamboyant hot-pink ribbon facial mask & emerald breast!
        s += [
            # Long elegant fanned slate & emerald pheasant tail plumes
            f'<path d="M316,326 L446,354 L414,376 L440,398 L314,372 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M332,344 L424,364 M328,360 L416,384" stroke="{c2}" stroke-width="6" stroke-linecap="round"/>',
            # Tall pheasant legs & talons
            f'<path d="M222,366 L216,414 M216,414 L194,420 M216,414 L238,420" stroke="#94a3b8" stroke-width="8.5" stroke-linecap="round"/>',
            f'<path d="M278,366 L284,414 M284,414 L262,420 M284,414 L306,420" stroke="#94a3b8" stroke-width="8.5" stroke-linecap="round"/>',
            # Regal chest & torso with vibrant emerald-green breast plumage
            f'<path d="M168,266 C170,210 242,212 314,258 C354,288 352,354 300,378 C240,398 172,364 168,266 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M174,264 C194,234 252,246 270,294 C278,342 246,382 200,368 C174,348 168,304 174,264 Z" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            # Sculpted dark-slate pheasant wing with layered feather lines
            f'<path d="M242,256 C296,238 366,266 386,322 C352,354 288,350 248,312 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M274,280 L358,304 M276,302 L352,324" stroke="#cbd5e1" stroke-width="5" opacity="0.65" stroke-linecap="round"/>',
            cel_shadow("M342,296 C356,336 328,372 280,382 C314,368 336,336 336,300 Z", 0.20),
            # Proud upright neck & pheasant head
            f'<path d="M182,256 L186,174 L238,184 L236,262 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="204" cy="170" r="46" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            # Iconic flamboyant hot-pink ribbon-wattle mask flowing dramatically back & down!
            f'<path d="M158,154 C172,110 232,74 302,88 C268,108 256,126 238,148 C272,138 318,140 342,164 C298,170 264,178 232,188 '
            f'C204,196 176,184 158,154 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M168,184 C144,218 148,256 176,274 C172,244 176,218 192,198 Z" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            cel_highlight(218, 122, 22, 8, -24, 0.30),
            # Sharp yellow hooked beak & regal fierce yellow eyes
            f'<polygon points="160,168 118,184 162,196" fill="{eye}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            *fierce_eyes(184, 218, 166, w=22, h=13, iris=eye, sclera="#ffffff"),
        ]
        return s
