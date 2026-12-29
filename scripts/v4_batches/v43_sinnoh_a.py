"""
High-craft v4.3 cel-shaded SVG upgrades for Sinnoh A Pokémon (#387–#440):

  #387 Turtwig, #388 Grotle, #389 Torterra, #390 Chimchar, #391 Monferno,
  #392 Infernape, #393 Piplup, #394 Prinplup, #395 Empoleon, #396 Starly,
  #397 Staravia, #398 Staraptor, #399 Bidoof, #400 Bibarel, #401 Kricketot,
  #402 Kricketune, #403 Shinx, #404 Luxio, #405 Luxray, #406 Budew,
  #407 Roserade, #408 Cranidos, #409 Rampardos, #410 Shieldon, #411 Bastiodon,
  #412 Burmy, #413 Wormadam, #414 Mothim, #415 Combee, #416 Vespiquen,
  #417 Pachirisu, #418 Buizel, #419 Floatzel, #420 Cherubi, #421 Cherrim,
  #422 Shellos, #423 Gastrodon, #424 Ambipom, #425 Drifloon, #426 Drifblim,
  #427 Buneary, #428 Lopunny, #429 Mismagius, #430 Honchkrow, #431 Glameow,
  #432 Purugly, #433 Chingling, #434 Stunky, #435 Skuntank, #436 Bronzor,
  #437 Bronzong, #438 Bonsly, #439 Mime Jr., #440 Happiny.

Every species satisfies SVG_QUALITY_RULES.md: >= 14 anatomical primitives,
>= 4 curved paths/polygons, cel-shading shadows + specular highlights,
expressive species-accurate eyes, and verified authentic Normal & Shiny palettes.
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

# Verified authentic Normal ("np") and Shiny ("sp") 5-tuples: (bg, c1, c2, c3, eye)
V43_PALETTE_OVERRIDES_SINNOH_A: Dict[int, dict] = {
    387: {"curated": True, "np": ("#1f381c", "#94c958", "#7c4d2b", "#f4de70", "#facc15"), "sp": ("#143834", "#4ecdc4", "#6b4423", "#fde68a", "#facc15")},
    388: {"curated": True, "np": ("#21381c", "#a8d96e", "#f4de6c", "#3fa34d", "#dc2626"), "sp": ("#143832", "#45c4b0", "#d9e67a", "#84cc16", "#dc2626")},
    389: {"curated": True, "np": ("#1d381c", "#7cb342", "#6d4c41", "#2e7d32", "#dc2626"), "sp": ("#163830", "#4db6ac", "#a89448", "#84cc16", "#ef4444")},
    390: {"curated": True, "np": ("#3d2316", "#f97316", "#fef0c7", "#ef4444", "#1e293b"), "sp": ("#3d1c2e", "#ec4899", "#fef3c7", "#f97316", "#1e293b")},
    391: {"curated": True, "np": ("#3d2116", "#f97316", "#38bdf8", "#ef4444", "#1e293b"), "sp": ("#3d1a28", "#e11d48", "#38bdf8", "#facc15", "#1e293b")},
    392: {"curated": True, "np": ("#3d1d16", "#ea580c", "#f8fafc", "#facc15", "#2563eb"), "sp": ("#3b1a2e", "#db2777", "#fdf2f8", "#facc15", "#38bdf8")},
    393: {"curated": True, "np": ("#152d45", "#38bdf8", "#1d4ed8", "#facc15", "#1e293b"), "sp": ("#14383c", "#5eead4", "#0284c7", "#fde047", "#1e293b")},
    394: {"curated": True, "np": ("#152a45", "#2563eb", "#1e3a8a", "#facc15", "#1e293b"), "sp": ("#14363c", "#06b6d4", "#0f766e", "#fde047", "#1e293b")},
    395: {"curated": True, "np": ("#16233d", "#1e293b", "#38bdf8", "#facc15", "#60a5fa"), "sp": ("#14323b", "#0f4c5c", "#67e8f9", "#fde047", "#38bdf8")},
    396: {"curated": True, "np": ("#242630", "#475569", "#f8fafc", "#f97316", "#1e293b"), "sp": ("#36281e", "#9a6238", "#f8fafc", "#f97316", "#1e293b")},
    397: {"curated": True, "np": ("#222530", "#334155", "#f8fafc", "#f97316", "#1e293b"), "sp": ("#34261d", "#92400e", "#fef3c7", "#f97316", "#1e293b")},
    398: {"curated": True, "np": ("#21242e", "#334155", "#f8fafc", "#ef4444", "#facc15"), "sp": ("#33251c", "#854d0e", "#f8fafc", "#3b82f6", "#facc15")},
    399: {"curated": True, "np": ("#36281c", "#b4733c", "#fef3c7", "#ef4444", "#1e293b"), "sp": ("#3a2f1a", "#d4a348", "#fefce8", "#f43f5e", "#1e293b")},
    400: {"curated": True, "np": ("#36261b", "#a16236", "#fef3c7", "#451a03", "#1e293b"), "sp": ("#3a2d18", "#ca8a3e", "#fef9c3", "#78350f", "#1e293b")},
    401: {"curated": True, "np": ("#3d1c1c", "#ef4444", "#fef3c7", "#1e293b", "#facc15"), "sp": ("#3b2c14", "#f59e0b", "#fef9c3", "#1e293b", "#fde047")},
    402: {"curated": True, "np": ("#3d1a1c", "#dc2626", "#fef3c7", "#1e293b", "#facc15"), "sp": ("#3b2d14", "#eab308", "#fef9c3", "#1e293b", "#fde047")},
    403: {"curated": True, "np": ("#172c45", "#38bdf8", "#1e293b", "#facc15", "#f59e0b"), "sp": ("#3a3014", "#facc15", "#1e293b", "#fb923c", "#f97316")},
    404: {"curated": True, "np": ("#162745", "#3b82f6", "#1e293b", "#facc15", "#f59e0b"), "sp": ("#3a2f14", "#eab308", "#1e293b", "#f97316", "#ef4444")},
    405: {"curated": True, "np": ("#192138", "#1e293b", "#3b82f6", "#facc15", "#ef4444"), "sp": ("#3a2b14", "#1e293b", "#eab308", "#fb923c", "#ef4444")},
    406: {"curated": True, "np": ("#1c3820", "#4ade80", "#16a34a", "#fef08a", "#1e293b"), "sp": ("#243628", "#86efac", "#9333ea", "#fef08a", "#1e293b")},
    407: {"curated": True, "np": ("#1b3822", "#4ade80", "#ef4444", "#2563eb", "#ef4444"), "sp": ("#1f3626", "#86efac", "#1e293b", "#9333ea", "#a855f7")},
    408: {"curated": True, "np": ("#232a38", "#64748b", "#38bdf8", "#f8fafc", "#ef4444"), "sp": ("#381e22", "#78716c", "#dc2626", "#f8fafc", "#facc15")},
    409: {"curated": True, "np": ("#212636", "#475569", "#2563eb", "#e2e8f0", "#ef4444"), "sp": ("#3b1c20", "#57534e", "#dc2626", "#f8fafc", "#facc15")},
    410: {"curated": True, "np": ("#362e1e", "#e5d3a1", "#334155", "#f8fafc", "#1e293b"), "sp": ("#202a3d", "#cbd5e1", "#1d4ed8", "#fef08a", "#1e293b")},
    411: {"curated": True, "np": ("#322b20", "#a8a29e", "#334155", "#facc15", "#e2e8f0"), "sp": ("#1e273d", "#94a3b8", "#1e3a8a", "#facc15", "#e2e8f0")},
    412: {"curated": True, "np": ("#1c3820", "#22c55e", "#1e293b", "#facc15", "#f59e0b"), "sp": ("#16382b", "#10b981", "#3b82f6", "#fde047", "#f59e0b")},
    413: {"curated": True, "np": ("#1b3820", "#22c55e", "#1e293b", "#f472b6", "#facc15"), "sp": ("#16382c", "#10b981", "#3b82f6", "#facc15", "#fde047")},
    414: {"curated": True, "np": ("#382e16", "#facc15", "#ea580c", "#1e293b", "#fef3c7"), "sp": ("#182f45", "#38bdf8", "#f97316", "#1e293b", "#fef3c7")},
    415: {"curated": True, "np": ("#3a3014", "#facc15", "#f59e0b", "#ef4444", "#1e293b"), "sp": ("#3d2416", "#f97316", "#c2410c", "#dc2626", "#1e293b")},
    416: {"curated": True, "np": ("#382d14", "#facc15", "#1e293b", "#ef4444", "#f59e0b"), "sp": ("#3d2216", "#ea580c", "#1e293b", "#dc2626", "#facc15")},
    417: {"curated": True, "np": ("#182f42", "#f8fafc", "#38bdf8", "#facc15", "#1e293b"), "sp": ("#3d2334", "#f8fafc", "#f472b6", "#facc15", "#1e293b")},
    418: {"curated": True, "np": ("#3d2416", "#f97316", "#facc15", "#fef3c7", "#1e293b"), "sp": ("#3a3114", "#facc15", "#f8fafc", "#fef9c3", "#1e293b")},
    419: {"curated": True, "np": ("#3d2216", "#ea580c", "#facc15", "#fef3c7", "#1e293b"), "sp": ("#3a3014", "#eab308", "#f8fafc", "#fef9c3", "#1e293b")},
    420: {"curated": True, "np": ("#3d1f2e", "#f43f5e", "#22c55e", "#fb7185", "#1e293b"), "sp": ("#381a2a", "#e11d48", "#84cc16", "#fda4af", "#1e293b")},
    421: {"curated": True, "np": ("#2b1d3d", "#7c3aed", "#4ade80", "#f472b6", "#1e293b"), "sp": ("#1f2242", "#4338ca", "#2dd4bf", "#f472b6", "#1e293b")},
    422: {"curated": True, "np": ("#3d2232", "#f472b6", "#fef3c7", "#facc15", "#1e293b"), "sp": ("#3d2834", "#fda4af", "#fffbeb", "#fde047", "#1e293b")},
    423: {"curated": True, "np": ("#3d202e", "#ec4899", "#8c5a32", "#facc15", "#1e293b"), "sp": ("#3d2734", "#f472b6", "#b88446", "#fef08a", "#1e293b")},
    424: {"curated": True, "np": ("#2d1d40", "#9333ea", "#fef3c7", "#ef4444", "#1e293b"), "sp": ("#3d2034", "#ec4899", "#fef3c7", "#f43f5e", "#1e293b")},
    425: {"curated": True, "np": ("#2c1e40", "#a855f7", "#facc15", "#f8fafc", "#1e293b"), "sp": ("#3a3114", "#facc15", "#38bdf8", "#f8fafc", "#1e293b")},
    426: {"curated": True, "np": ("#2a1c40", "#9333ea", "#facc15", "#f8fafc", "#ef4444"), "sp": ("#3a3014", "#eab308", "#38bdf8", "#f8fafc", "#ef4444")},
    427: {"curated": True, "np": ("#36281c", "#9a5b32", "#fef3c7", "#f472b6", "#1e293b"), "sp": ("#3b212e", "#9a5b32", "#f9a8d4", "#ec4899", "#1e293b")},
    428: {"curated": True, "np": ("#36261b", "#a16236", "#fef3c7", "#f472b6", "#dc2626"), "sp": ("#3b202e", "#8c4f2b", "#f472b6", "#ec4899", "#ef4444")},
    429: {"curated": True, "np": ("#2b1a40", "#7e22ce", "#ec4899", "#facc15", "#ef4444"), "sp": ("#2a3818", "#84cc16", "#facc15", "#a3e635", "#ef4444")},
    430: {"curated": True, "np": ("#1b2033", "#1e293b", "#f8fafc", "#dc2626", "#facc15"), "sp": ("#341b3d", "#7e22ce", "#f8fafc", "#ec4899", "#facc15")},
    431: {"curated": True, "np": ("#242838", "#94a3b8", "#f8fafc", "#a855f7", "#facc15"), "sp": ("#321f3d", "#c084fc", "#f8fafc", "#ec4899", "#facc15")},
    432: {"curated": True, "np": ("#232838", "#94a3b8", "#f8fafc", "#a855f7", "#facc15"), "sp": ("#321e3d", "#c084fc", "#f8fafc", "#ec4899", "#facc15")},
    433: {"curated": True, "np": ("#3a3114", "#facc15", "#ef4444", "#f8fafc", "#1e293b"), "sp": ("#382914", "#f59e0b", "#fb923c", "#fef9c3", "#1e293b")},
    434: {"curated": True, "np": ("#2d1b3d", "#7e22ce", "#fef3c7", "#a855f7", "#1e293b"), "sp": ("#3d1b26", "#e11d48", "#fef3c7", "#fb7185", "#1e293b")},
    435: {"curated": True, "np": ("#2a1a3d", "#6b21a8", "#fef3c7", "#c084fc", "#ef4444"), "sp": ("#3d1b22", "#dc2626", "#fef3c7", "#f472b6", "#facc15")},
    436: {"curated": True, "np": ("#15313d", "#38bdf8", "#0369a1", "#facc15", "#facc15"), "sp": ("#1a3822", "#4ade80", "#15803d", "#fde047", "#fde047")},
    437: {"curated": True, "np": ("#15303d", "#0ea5e9", "#0369a1", "#dc2626", "#ef4444"), "sp": ("#1a3822", "#22c55e", "#15803d", "#ef4444", "#ef4444")},
    438: {"curated": True, "np": ("#34261a", "#a86e3c", "#22c55e", "#eab308", "#1e293b"), "sp": ("#382818", "#ca8a2e", "#f43f5e", "#fde047", "#1e293b")},
    439: {"curated": True, "np": ("#3d2434", "#f9a8d4", "#2563eb", "#ef4444", "#1e293b"), "sp": ("#203826", "#fbcfe8", "#22c55e", "#ef4444", "#1e293b")},
    440: {"curated": True, "np": ("#3d2232", "#f9a8d4", "#ec4899", "#f8fafc", "#1e293b"), "sp": ("#3b203a", "#f0abfc", "#d946ef", "#f8fafc", "#1e293b")},
}


def build_v43_sinnoh_a_body(dex: int, c1: str, c2: str, c3: str, eye: str) -> List[str] | None:
    S = OUTLINE
    s: List[str] = []

    if dex == 387:  # Turtwig: leaf-twig seedling turtle + brown earth shell + yellow jaw & rim
        s += [
            # Cute pointed green tail
            f'<path d="M366,334 Q404,316 398,290 Q374,298 358,318 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Back & front sturdy turtle legs
            f'<path d="M320,342 L314,398 Q334,406 356,396 L354,344 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M254,346 L248,402 Q268,410 290,400 L288,348 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M188,342 L182,398 Q202,406 226,398 L224,344 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Yellow lower plastron rim
            f'<path d="M188,334 Q282,374 374,328 L368,352 Q280,388 194,352 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Domed earthy brown shell + dark ridge stripe
            f'<path d="M184,328 C184,234 372,226 378,324 Q282,356 184,328 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M276,246 L278,340" stroke="{S}" stroke-width="10" stroke-linecap="round"/>',
            f'<path d="M214,274 Q278,262 346,274" fill="none" stroke="{S}" stroke-width="5.5" opacity="0.55" stroke-linecap="round"/>',
            cel_shadow("M372,318 C362,262 324,244 282,244 C324,256 354,282 362,324 Z", 0.20),
            cel_highlight(244, 266, 28, 11, -18, 0.24),
            # Signature wooden twig + twin bright green seedling leaves on head!
            f'<path d="M198,176 Q196,136 206,108" fill="none" stroke="{S}" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M198,176 Q196,136 206,108" fill="none" stroke="{c2}" stroke-width="7" stroke-linecap="round"/>',
            f'<path d="M204,114 C168,84 128,104 140,132 C164,140 192,132 204,114 Z" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M206,112 C238,76 286,92 274,124 C250,134 220,128 206,112 Z" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M150,120 L196,114 M214,112 L264,112" stroke="{S}" stroke-width="3.5" opacity="0.45" stroke-linecap="round"/>',
            # Large round leafy-green head + iconic pale yellow lower jaw
            f'<path d="M128,238 C124,174 176,154 224,166 C264,176 274,228 260,276 C236,304 162,306 136,274 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M132,264 Q192,280 256,264 Q246,302 192,304 Q142,300 132,264 Z" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            cel_highlight(178, 186, 26, 12, -22, 0.28),
            # Expressive yellow-rimmed eyes + cheerful notched turtle beak
            *cute_eyes(166, 224, 224, r=14, iris="#0f172a", sclera=eye),
            f'<path d="M148,262 Q188,274 224,260" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 388:  # Grotle: stocky tortoise + yellow domed shell + dual lush emerald back bushes
        s += [
            # Short blunt tail
            f'<polygon points="376,324 414,312 394,344" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Heavy tortoise legs with pale claws
            f'<path d="M312,336 L306,400 Q332,408 358,398 L354,336 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M236,342 L230,404 Q256,412 282,402 L278,342 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M168,334 L160,398 Q186,406 212,398 L208,336 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M166,396 L176,386 M192,398 L200,388 M238,402 L248,392 M314,398 L324,388" stroke="{c2}" stroke-width="5" stroke-linecap="round"/>',
            # Dual lush emerald bushes + yellow nut berries on top of shell!
            f'<path d="M188,218 C176,164 220,136 254,158 C274,132 322,144 316,192 C328,214 304,238 258,236 C214,238 190,236 188,218 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M282,216 C276,160 326,138 356,166 C384,162 396,204 374,234 C344,248 294,242 282,216 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="242" cy="182" r="10" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="340" cy="186" r="10" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            cel_highlight(222, 164, 18, 9, -20, 0.26),
            cel_highlight(322, 168, 16, 8, -16, 0.24),
            # Wide yellow-tan armored dome shell + segmented band
            f'<path d="M174,334 C170,224 382,216 392,326 Q284,362 174,334 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M184,306 Q284,330 384,302" fill="none" stroke="{S}" stroke-width="6.5" stroke-linecap="round"/>',
            f'<path d="M238,242 L236,318 M316,240 L320,316" stroke="{S}" stroke-width="5.5" opacity="0.55" stroke-linecap="round"/>',
            cel_shadow("M386,320 C376,258 334,236 286,236 C334,252 364,282 374,324 Z", 0.18),
            # Stocky green head with cheek points & yellow jaw
            f'<path d="M108,284 C106,226 158,208 202,226 C228,238 232,282 214,316 C188,338 124,336 108,284 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M110,294 Q158,310 212,296 Q204,334 158,334 Q118,332 110,294 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            cel_highlight(146, 238, 20, 10, -24, 0.26),
            *cute_eyes(142, 188, 266, r=12.5, iris=eye, sclera="#fef08a"),
            f'<path d="M122,296 Q158,308 190,294" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 389:  # Torterra: continent tortoise + full bonsai tree + 3 jagged rocky mountains + spiked cheeks
        s += [
            # Heavy mossy tail
            f'<polygon points="384,326 434,304 402,350" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Massive pillar legs + stone claws
            f'<path d="M316,336 L308,408 Q338,416 368,406 L364,336 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M236,342 L228,412 Q258,420 288,410 L284,342 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M158,336 L148,408 Q178,416 208,406 L204,336 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="154,406 164,390 176,408" fill="#e2e8f0" stroke="{S}" stroke-width="4.5"/>',
            f'<polygon points="234,410 246,394 258,412" fill="#e2e8f0" stroke="{S}" stroke-width="4.5"/>',
            f'<polygon points="314,406 326,390 338,408" fill="#e2e8f0" stroke="{S}" stroke-width="4.5"/>',
            # 3 jagged continent rock peaks on rear right of shell!
            f'<polygon points="292,246 322,162 350,240" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="326,250 364,144 394,254" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="366,262 406,192 418,274" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Iconic gnarled bonsai tree on left-center of shell!
            f'<path d="M236,244 Q224,202 246,166 L268,172 Q254,208 264,244 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M174,160 C160,118 206,92 244,108 C270,84 322,102 318,144 C338,166 312,192 268,186 C218,196 172,188 174,160 Z" fill="{c3}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(222, 126, 26, 11, -18, 0.28),
            # Massive flat-rimmed earth continent shell with white stone border
            f'<path d="M168,334 C166,226 396,216 408,326 Q288,366 168,334 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M172,318 Q288,346 404,316 L400,338 Q288,368 176,338 Z" fill="#e2e8f0" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            cel_shadow("M402,312 C392,256 346,238 294,238 C342,254 374,278 388,316 Z", 0.22),
            # Heavy dinosaur-tortoise head with dual white cheek spikes + fierce red eyes
            f'<polygon points="184,274 220,256 206,294" fill="#e2e8f0" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="182,302 216,298 198,326" fill="#e2e8f0" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M90,294 C88,238 144,224 188,242 C210,254 212,300 192,330 C162,348 102,344 90,294 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M94,308 Q144,322 192,306 Q182,342 140,342 Q102,340 94,308 Z" fill="#e2e8f0" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            *fierce_eyes(126, 168, 276, w=26, h=15, iris=eye, sclera="#fef08a"),
        ]
        return s

    if dex == 390:  # Chimchar: agile orange fire chimp + large ears + swirl tuft + roaring rear flame!
        s += [
            # Roaring rear flame tail (blazing red-orange outer + bright yellow inner core)
            f'<path d="M312,338 C362,334 398,284 376,226 C356,248 346,232 344,206 C318,242 308,282 322,312 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M326,326 C356,318 374,284 360,252 C346,266 336,256 334,242 C322,268 320,298 326,326 Z" fill="#fde047"/>',
            # Monkey feet & hands
            f'<path d="M188,370 C168,386 168,412 204,410 C222,408 228,394 224,376 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M286,376 C282,394 290,408 312,410 C344,412 344,386 322,370 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Agile orange torso + cream belly with swirl mark
            f'<path d="M202,268 C184,306 188,366 226,384 C256,396 292,388 312,366 C328,334 320,288 300,266 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<ellipse cx="252" cy="332" rx="36" ry="42" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M242,324 C256,314 268,328 256,338 C246,346 238,334 246,326" fill="none" stroke="{S}" stroke-width="4" stroke-linecap="round"/>',
            cel_shadow("M310,288 C322,324 310,368 266,386 C294,372 308,336 306,294 Z", 0.18),
            # Left & right arms raised playfully
            f'<path d="M204,288 C166,278 144,296 154,324 C166,336 186,332 204,316 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="152" cy="316" r="16" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<path d="M300,288 C334,274 354,292 346,320 C334,332 316,328 302,314 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="348" cy="312" r="16" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            # Large round chimp ears with red-orange insides
            f'<circle cx="164" cy="192" r="34" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="164" cy="192" r="20" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="340" cy="192" r="34" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="340" cy="192" r="20" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            # Head + signature curling swirl tuft on top!
            f'<path d="M246,130 C236,96 276,84 282,114 C284,126 266,132 258,122" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<ellipse cx="252" cy="198" rx="72" ry="66" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            # Cream heart-shaped face mask + muzzle
            f'<path d="M194,202 C194,166 236,162 252,184 C268,162 310,166 310,202 C312,246 286,262 252,262 C218,262 192,246 194,202 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            cel_highlight(222, 152, 24, 10, -20, 0.26),
            *cute_eyes(224, 280, 202, r=14, iris=eye, sclera="#ffffff"),
            f'<path d="M236,232 Q252,248 268,232" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 391:  # Monferno: martial-arts fire monkey + blue/red face mask + white ruff + long flaming tail
        s += [
            # Long arching tail with blazing flame tip!
            f'<path d="M306,338 C362,334 396,294 392,226 C390,196 372,172 364,158" fill="none" stroke="{S}" stroke-width="18" stroke-linecap="round"/>',
            f'<path d="M306,338 C362,334 396,294 392,226 C390,196 372,172 364,158" fill="none" stroke="{c1}" stroke-width="10" stroke-linecap="round"/>',
            f'<path d="M364,168 C334,142 346,96 374,84 C382,106 398,94 406,116 C422,146 400,180 364,168 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M370,158 C354,140 360,116 376,108 C392,126 398,148 370,158 Z" fill="#fde047"/>',
            # Agile martial-arts legs + white banded ankles
            f'<path d="M204,352 L182,408 L216,412 L234,364 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M286,352 L310,408 L276,412 L262,364 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<rect x="182" y="384" width="34" height="14" rx="6" fill="#f8fafc" stroke="{S}" stroke-width="4.5"/>',
            f'<rect x="276" y="384" width="34" height="14" rx="6" fill="#f8fafc" stroke="{S}" stroke-width="4.5"/>',
            # Slender orange body + white collar fluff
            f'<path d="M204,256 C192,302 200,356 248,368 C294,358 306,304 292,256 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M188,256 L216,282 L248,266 L280,282 L308,256 L288,242 L208,242 Z" fill="#f8fafc" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Dynamic martial-arts arms + white wristbands
            f'<path d="M202,272 C158,262 128,284 134,316 C152,324 180,312 204,296 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M294,272 C330,254 354,274 346,308 C332,318 310,308 294,296 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="136" cy="306" r="14" fill="#fef0c7" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="344" cy="300" r="14" fill="#fef0c7" stroke="{S}" stroke-width="5.5"/>',
            # Big monkey ears + spiky forehead crown
            f'<circle cx="172" cy="186" r="28" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            f'<circle cx="324" cy="186" r="28" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            f'<polygon points="222,138 238,94 252,132 272,98 278,142" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Head + signature blue-and-red painted brow mask!
            f'<ellipse cx="248" cy="192" rx="66" ry="58" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M188,184 Q248,158 308,184 L298,204 Q248,184 198,204 Z" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<path d="M206,170 Q248,150 290,170 L282,182 Q248,168 214,182 Z" fill="{c3}"/>',
            f'<ellipse cx="248" cy="224" rx="44" ry="28" fill="#fef0c7" stroke="{S}" stroke-width="5"/>',
            cel_highlight(222, 152, 20, 9, -20, 0.25),
            *fierce_eyes(222, 274, 196, w=26, h=15, iris=eye, sclera="#ffffff"),
            f'<path d="M232,232 Q248,244 264,232" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 392:  # Infernape: martial-arts fire ape + towering crown flame + white limbs + gold armor swirls
        s += [
            # Towering blazing crown of fire behind/above head!
            f'<path d="M204,158 C172,110 202,64 238,88 C248,46 286,50 288,88 C326,68 348,116 310,162 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M224,152 C206,118 228,88 250,104 C260,76 282,82 282,108 C306,98 314,128 292,154 Z" fill="{c3}"/>',
            # Long sweeping martial-arts tail
            f'<path d="M294,344 C362,356 410,312 396,256 C388,230 364,236 364,256" fill="none" stroke="{S}" stroke-width="16" stroke-linecap="round"/>',
            f'<path d="M294,344 C362,356 410,312 396,256 C388,230 364,236 364,256" fill="none" stroke="{c1}" stroke-width="8" stroke-linecap="round"/>',
            # Athletic white legs + gold knee guards + blue toes
            f'<path d="M208,332 L176,412 L212,414 L240,348 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M304,332 L336,412 L300,414 L272,348 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="204" cy="368" rx="16" ry="11" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<ellipse cx="308" cy="368" rx="16" ry="11" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            # Crimson-orange torso + crisp white chest plate with gold spiral trim!
            f'<path d="M196,242 L316,242 L294,346 L218,346 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M214,254 Q256,246 298,254 L286,322 Q256,336 226,322 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<path d="M226,274 Q256,288 286,274 M234,300 Q256,312 278,300" fill="none" stroke="{c3}" stroke-width="6.5" stroke-linecap="round"/>',
            # Golden armored shoulder pads + muscular white martial-arts arms!
            f'<path d="M196,246 C150,242 118,274 134,316 L164,312 C158,288 176,276 202,278 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M316,246 C362,242 394,274 378,316 L348,312 C354,288 336,276 310,278 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M168,244 C180,224 214,228 214,256 C192,262 174,258 168,244 Z" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M344,244 C332,224 298,228 298,256 C320,262 338,258 344,244 Z" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<circle cx="146" cy="316" r="15" fill="{eye}" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="366" cy="316" r="15" fill="{eye}" stroke="{S}" stroke-width="5.5"/>',
            # Sculpted fiery ape head + crimson mask + fierce blue eyes
            f'<path d="M202,190 C200,144 312,144 310,190 C306,232 284,248 256,248 C228,248 206,232 202,190 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M204,174 Q256,154 308,174 L298,200 Q256,184 214,200 Z" fill="{c1}" stroke="{S}" stroke-width="5"/>',
            *fierce_eyes(232, 280, 190, w=26, h=15, iris=eye, sclera="#fef08a"),
            f'<path d="M240,226 Q256,234 272,226" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 393:  # Piplup: adorable round penguin chick + royal-blue hood/cape + white face + yellow beak/feet
        s += [
            # Cute yellow webbed penguin feet
            f'<path d="M188,386 C174,404 186,418 226,414 C236,406 232,390 220,384 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M292,384 C280,390 276,406 286,414 C326,418 338,404 324,386 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Royal blue back cape peeking behind shoulders
            f'<path d="M174,264 C162,324 182,380 256,386 C330,380 350,324 338,264 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Outstretched sky-blue flippers
            f'<path d="M186,274 C132,272 110,308 134,334 C156,342 184,328 194,308 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M326,274 C380,272 402,308 378,334 C356,342 328,328 318,308 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Plump sky-blue penguin belly + royal-blue collar + twin white buttons!
            f'<ellipse cx="256" cy="328" rx="68" ry="64" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M196,272 Q256,304 316,272 L308,296 Q256,322 204,296 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<circle cx="232" cy="330" r="13" fill="#f8fafc" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="280" cy="330" r="13" fill="#f8fafc" stroke="{S}" stroke-width="4.5"/>',
            cel_shadow("M320,312 C326,356 294,388 256,390 C288,378 310,352 314,314 Z", 0.16),
            # Large round penguin head (royal-blue hood + crisp white twin-cheek face mask)
            f'<circle cx="256" cy="192" r="82" fill="{c2}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M236,112 C248,92 266,92 276,112" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linecap="round"/>',
            f'<path d="M184,202 C184,158 228,154 248,184 L256,196 L264,184 C284,154 328,158 328,202 C328,248 296,268 256,268 C216,268 184,248 184,202 Z" fill="#f8fafc" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            cel_highlight(218, 140, 26, 11, -24, 0.28),
            # Big adorable dark penguin eyes + bright yellow diamond beak!
            *cute_eyes(218, 294, 200, r=14, iris=eye, sclera="#ffffff"),
            f'<polygon points="256,204 232,226 256,246 280,226" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M236,226 Q256,236 276,226" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 394:  # Prinplup: proud tuxedo penguin + sweeping yellow brow crests + 4 belly buttons + bladed wings
        s += [
            # Sturdy yellow webbed feet
            f'<polygon points="184,388 232,388 242,418 170,416" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="280,388 328,388 342,416 270,418" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Broad navy-blue flippers spread proudly
            f'<path d="M184,256 C122,256 96,304 126,342 C154,348 182,326 196,302 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M328,256 C390,256 416,304 386,342 C358,348 330,326 316,302 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Proud royal-blue torso + darker navy coat lapels + 4 golden tuxedo buttons!
            f'<path d="M188,244 C174,306 184,384 256,396 C328,384 338,306 324,244 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M192,244 L236,276 L216,372 C192,354 182,302 192,244 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<path d="M320,244 L276,276 L296,372 C320,354 330,302 320,244 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<circle cx="234" cy="306" r="11" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="278" cy="306" r="11" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="234" cy="346" r="11" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="278" cy="346" r="11" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            cel_shadow("M324,284 C332,338 308,382 256,392 C292,378 314,344 318,288 Z", 0.18),
            # Navy-blue head + white lower face + iconic sweeping yellow brow horns!
            f'<ellipse cx="256" cy="186" rx="68" ry="66" fill="{c2}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M196,204 C196,174 228,170 256,192 C284,170 316,174 316,204 C314,238 286,252 256,252 C226,252 198,238 196,204 Z" fill="#f8fafc" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<path d="M256,184 C236,144 206,104 176,106 C192,134 218,162 246,192 Z" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M256,184 C276,144 306,104 336,106 C320,134 294,162 266,192 Z" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            cel_highlight(232, 138, 22, 10, -20, 0.24),
            *fierce_eyes(224, 288, 198, w=26, h=16, iris=eye, sclera="#ffffff"),
            f'<polygon points="256,196 234,224 256,244 278,224" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 395:  # Empoleon: regal emperor penguin + golden trident crown + icy-blue formal shirt collar + bladed wings
        s += [
            # Regal webbed claws
            f'<polygon points="184,394 236,394 244,422 168,420" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="276,394 328,394 344,420 268,422" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Dramatic bladed steel-edged flipper wings with golden 3-claw trim!
            f'<path d="M188,246 C112,238 82,298 112,356 C144,352 178,324 196,294 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M112,356 C100,322 106,282 146,258 L156,274 C128,294 124,324 134,344 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<polygon points="118,332 92,352 126,356" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<path d="M324,246 C400,238 430,298 400,356 C368,352 334,324 316,294 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M400,356 C412,322 406,282 366,258 L356,274 C384,294 388,324 378,344 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<polygon points="394,332 420,352 386,356" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            # Tall tuxedo emperor body + icy-blue jagged regal chest ruff!
            f'<path d="M186,238 C174,312 184,392 256,406 C328,392 338,312 326,238 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M206,234 L256,266 L306,234 L318,266 L278,312 L256,396 L234,312 L194,266 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M256,266 L256,392" stroke="{S}" stroke-width="4.5" opacity="0.5"/>',
            cel_shadow("M324,274 C334,336 308,392 256,402 C292,388 312,348 318,280 Z", 0.22),
            # Sleek emperor head
            f'<ellipse cx="256" cy="186" rx="60" ry="58" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_highlight(232, 152, 20, 9, -22, 0.24),
            # Iconic 3-pronged GOLDEN TRIDENT CROWN & beak!
            f'<path d="M256,230 L236,202 L244,174 L196,120 L226,138 L248,162 L256,80 L264,162 L286,138 L316,120 L268,174 L276,202 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            *fierce_eyes(224, 288, 192, w=24, h=14, iris=eye, sclera="#fef08a"),
        ]
        return s

    if dex == 396:  # Starly: plump songbird + spiky head crest + white face/chest + orange beak + notched tail
        s += [
            # Notched black-slate tail feathers
            f'<polygon points="308,334 402,298 374,340 406,368 302,366" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Thin orange bird legs & claws
            f'<path d="M226,374 L220,412 M220,412 L202,418 M220,412 L238,418" fill="none" stroke="{c3}" stroke-width="8" stroke-linecap="round"/>',
            f'<path d="M280,374 L286,412 M286,412 L268,418 M286,412 L304,418" fill="none" stroke="{c3}" stroke-width="8" stroke-linecap="round"/>',
            # Plump round songbird body + white chest patch
            f'<ellipse cx="252" cy="314" rx="76" ry="68" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M186,294 C192,350 236,374 276,364 C296,356 296,314 274,288 C244,272 200,276 186,294 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            cel_shadow("M324,296 C328,342 296,376 252,380 C286,368 310,342 316,298 Z", 0.18),
            # Folded sharp wing with white tip accents
            f'<path d="M242,276 C302,262 354,284 362,330 C328,354 278,348 242,324 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M294,296 L342,306 M288,318 L338,324" stroke="{c2}" stroke-width="6" stroke-linecap="round"/>',
            # Songbird head + spiky crest tuft + crisp white face mask!
            f'<polygon points="222,146 208,104 242,134 258,98 266,138 286,118 276,154" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<circle cx="240" cy="204" r="64" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M180,206 C182,172 222,164 252,184 C272,198 268,242 238,256 C202,262 178,238 180,206 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            cel_highlight(230, 158, 20, 9, -20, 0.24),
            *cute_eyes(204, 246, 204, r=12, iris=eye, sclera="#ffffff"),
            # Cute pointed orange beak with dark tip
            f'<polygon points="184,210 132,226 188,240" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<polygon points="154,219 132,226 156,232" fill="{S}"/>',
        ]
        return s

    if dex == 397:  # Staravia: sleek hawk + bold forward-curling crest + spread wings + white chest ring
        s += [
            # Forked striped hawk tail
            f'<polygon points="292,334 398,324 366,364 396,396 286,374" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<line x1="336" y1="342" x2="352" y2="378" stroke="{c2}" stroke-width="8"/>',
            # Left & right wide soaring hawk wings!
            f'<path d="M214,256 C144,202 88,214 96,274 C122,294 168,302 210,296 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M294,256 C364,202 422,216 414,276 C386,296 340,304 298,296 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M120,256 L184,274 M390,258 L326,274" stroke="{S}" stroke-width="4.5" opacity="0.45" stroke-linecap="round"/>',
            # Orange bird talons
            f'<path d="M226,374 L218,414 M218,414 L200,418 M218,414 L236,418" fill="none" stroke="{c3}" stroke-width="8.5" stroke-linecap="round"/>',
            f'<path d="M282,374 L290,414 M290,414 L272,418 M290,414 L308,418" fill="none" stroke="{c3}" stroke-width="8.5" stroke-linecap="round"/>',
            # Sleek hawk torso + white chest oval ring!
            f'<ellipse cx="254" cy="316" rx="64" ry="68" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<ellipse cx="254" cy="322" rx="44" ry="48" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            f'<ellipse cx="254" cy="324" rx="22" ry="28" fill="{c1}" stroke="{S}" stroke-width="4.5"/>',
            cel_shadow("M314,294 C318,342 290,378 254,382 C284,368 302,340 308,298 Z", 0.18),
            # Hawk head + iconic bold forward-curling hair crest!
            f'<circle cx="254" cy="196" r="58" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M276,144 C266,94 200,82 178,126 C172,140 192,150 206,136 C220,122 246,128 248,148 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M198,196 C202,164 236,162 254,182 C272,162 306,164 310,196 C308,234 282,248 254,248 C226,248 200,234 198,196 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            cel_highlight(240, 152, 18, 8, -20, 0.24),
            *fierce_eyes(226, 282, 198, w=26, h=14, iris=eye, sclera="#ffffff"),
            f'<polygon points="254,202 232,226 254,244 276,226" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="244,234 254,244 264,234" fill="{S}"/>',
        ]
        return s

    if dex == 398:  # Staraptor: fierce raptor + dramatic red-tipped forward crest plume + soaring wings + shaggy ruff
        s += [
            # Wide flared raptor tail feathers
            f'<polygon points="274,344 394,348 358,386 382,418 276,390" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Huge soaring dark-gray wings with layered primary feathers!
            f'<path d="M206,244 C122,162 66,184 82,262 C108,292 158,306 204,296 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M306,244 C390,162 446,184 430,262 C404,292 354,306 308,296 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M100,236 L176,268 M112,266 L180,284 M412,236 L336,268 M400,266 L332,284" stroke="{S}" stroke-width="5" opacity="0.5" stroke-linecap="round"/>',
            # Sharp golden raptor talons
            f'<path d="M224,380 L212,418 M212,418 L194,422 M212,418 L230,424" fill="none" stroke="{eye}" stroke-width="9" stroke-linecap="round"/>',
            f'<path d="M288,380 L300,418 M300,418 L282,424 M300,418 L318,422" fill="none" stroke="{eye}" stroke-width="9" stroke-linecap="round"/>',
            # Powerful dark chest + jagged white chest crest & shaggy collar
            f'<path d="M196,242 C184,306 196,378 256,392 C316,378 328,306 316,242 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M214,274 L256,294 L298,274 L286,356 L256,376 L226,356 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<path d="M236,304 L256,338 L276,304" fill="none" stroke="{c1}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>',
            cel_shadow("M318,284 C324,336 300,378 256,388 C288,374 306,340 312,288 Z", 0.22),
            # Fierce raptor head + white face mask
            f'<ellipse cx="256" cy="196" rx="58" ry="56" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M204,198 C206,170 234,166 256,184 C278,166 306,170 308,198 C306,232 282,246 256,246 C230,246 206,232 204,198 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Iconic gigantic sweeping crest plume with bold CRIMSON/BLUE tip!
            f'<path d="M286,154 C294,96 226,64 176,104 C150,124 142,162 162,174 C178,144 218,126 258,154 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M196,92 C164,108 144,148 162,174 C174,154 192,138 214,132 Z" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            *fierce_eyes(228, 284, 198, w=28, h=15, iris="#dc2626", sclera=eye),
            # Hooked golden raptor beak
            f'<path d="M236,214 Q256,198 276,214 L256,252 Z" fill="{eye}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 399:  # Bidoof: adorable chubby plump beaver + puffy cheeks + buck teeth + red nose + multi-tuft tail
        s += [
            # Fluffy multi-tufted beaver tail behind body
            f'<path d="M332,318 C374,290 416,314 398,352 C412,374 378,396 346,374 C332,364 326,342 332,318 Z" fill="#5c3317" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Stubby dark-brown paws
            f'<ellipse cx="182" cy="390" rx="28" ry="18" fill="#5c3317" stroke="{S}" stroke-width="7.5"/>',
            f'<ellipse cx="268" cy="394" rx="28" ry="18" fill="#5c3317" stroke="{S}" stroke-width="7.5"/>',
            f'<ellipse cx="332" cy="386" rx="26" ry="18" fill="#5c3317" stroke="{S}" stroke-width="7.5"/>',
            # Plump barrel-shaped furry brown body
            f'<path d="M148,308 C142,232 216,204 292,218 C360,230 384,296 364,352 C344,394 218,398 168,368 C150,354 148,332 148,308 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<ellipse cx="242" cy="358" rx="68" ry="26" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            cel_shadow("M368,288 C378,336 350,378 274,386 C322,374 352,340 358,292 Z", 0.18),
            # Rounded beaver ears
            f'<circle cx="152" cy="186" r="24" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            f'<circle cx="152" cy="186" r="11" fill="#5c3317"/>',
            f'<circle cx="256" cy="184" r="24" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            f'<circle cx="256" cy="184" r="11" fill="#5c3317"/>',
            # Puffy tufted beaver face + iconic cream mask!
            f'<path d="M126,258 C118,200 156,174 204,176 C254,178 286,208 278,262 C272,306 238,322 200,320 C158,320 130,302 126,258 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Iconic puffy cream cheeks + muzzle + buck teeth + red nose!
            f'<circle cx="156" cy="274" r="28" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="244" cy="274" r="28" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="200" cy="270" r="26" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            f'<rect x="184" y="286" width="16" height="22" rx="4" fill="#ffffff" stroke="{S}" stroke-width="4.5"/>',
            f'<rect x="200" y="286" width="16" height="22" rx="4" fill="#ffffff" stroke="{S}" stroke-width="4.5"/>',
            f'<ellipse cx="200" cy="254" rx="13" ry="9" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            cel_highlight(178, 198, 22, 10, -18, 0.24),
            *cute_eyes(172, 228, 228, r=12, iris=eye, sclera="#ffffff"),
        ]
        return s

    if dex == 400:  # Bibarel: sturdy upright beaver + huge cross-hatched flat paddle tail + cream bib & mask + buck teeth
        s += [
            # Huge iconic cross-hatched dark-brown beaver paddle tail!
            f'<path d="M308,334 C372,318 430,334 424,376 C418,412 360,414 304,386 Z" fill="{c3}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M332,342 L374,394 M360,334 L402,388 M332,384 L404,344 M358,396 L416,362" stroke="{S}" stroke-width="4.5" opacity="0.55" stroke-linecap="round"/>',
            # Dark webbed feet
            f'<ellipse cx="192" cy="400" rx="36" ry="18" fill="{c3}" stroke="{S}" stroke-width="7.5"/>',
            f'<ellipse cx="288" cy="400" rx="36" ry="18" fill="{c3}" stroke="{S}" stroke-width="7.5"/>',
            # Sturdy upright beaver body + cream bib chest
            f'<path d="M168,266 C152,324 166,396 240,404 C314,396 328,324 312,266 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M192,284 C208,348 272,348 288,284 C272,270 208,270 192,284 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            cel_shadow("M314,296 C322,348 296,392 242,400 C278,388 302,352 308,300 Z", 0.18),
            # Dark-brown stubby beaver arms
            f'<path d="M174,284 C138,292 134,328 164,336 C178,336 186,322 186,306 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M306,284 C342,292 346,328 316,336 C302,336 294,322 294,306 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Rounded beaver ears
            f'<circle cx="176" cy="166" r="22" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            f'<circle cx="304" cy="166" r="22" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            # Broad beaver head + cream mask + puffy cheeks + buck teeth + red nose
            f'<ellipse cx="240" cy="212" rx="76" ry="68" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M174,226 C174,186 212,182 240,198 C268,182 306,186 306,226 C308,266 276,278 240,278 C204,278 172,266 174,226 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<rect x="224" y="254" width="16" height="22" rx="4" fill="#ffffff" stroke="{S}" stroke-width="4.5"/>',
            f'<rect x="240" y="254" width="16" height="22" rx="4" fill="#ffffff" stroke="{S}" stroke-width="4.5"/>',
            f'<ellipse cx="240" cy="232" rx="14" ry="10" fill="#ef4444" stroke="{S}" stroke-width="4.5"/>',
            cel_highlight(214, 166, 24, 10, -18, 0.24),
            *cute_eyes(208, 272, 208, r=12.5, iris=eye, sclera="#ffffff"),
        ]
        return s

    if dex == 401:  # Kricketot: cute red cricket + cream Victorian tuxedo collar + long curling antennae + yellow eyes
        s += [
            # Long graceful curling black antennae!
            f'<path d="M228,154 C192,98 142,88 134,124 C128,146 154,154 162,136" fill="none" stroke="{S}" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M228,154 C192,98 142,88 134,124 C128,146 154,154 162,136" fill="none" stroke="{c3}" stroke-width="7" stroke-linecap="round"/>',
            f'<path d="M284,154 C320,98 370,88 378,124 C384,146 358,154 350,136" fill="none" stroke="{S}" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M284,154 C320,98 370,88 378,124 C384,146 358,154 350,136" fill="none" stroke="{c3}" stroke-width="7" stroke-linecap="round"/>',
            # Cute stubby black cricket legs
            f'<ellipse cx="212" cy="396" rx="26" ry="16" fill="{c3}" stroke="{S}" stroke-width="7.5"/>',
            f'<ellipse cx="300" cy="396" rx="26" ry="16" fill="{c3}" stroke="{S}" stroke-width="7.5"/>',
            # Plump crimson tuxedo cricket body + black side wings/coattails
            f'<path d="M182,256 C164,316 178,386 256,392 C334,386 348,316 330,256 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M224,274 L288,274 L276,374 L236,374 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Flamboyant ruffled cream Victorian collar!
            f'<path d="M174,258 L206,294 L234,274 L256,298 L278,274 L306,294 L338,258 L314,242 L198,242 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            cel_shadow("M328,288 C338,338 312,380 256,388 C292,374 316,340 322,292 Z", 0.18),
            # Stubby arms
            f'<path d="M180,296 C150,302 146,334 174,336" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linecap="round"/>',
            f'<path d="M332,296 C362,302 366,334 338,336" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linecap="round"/>',
            # Red head + black cap band + huge cute golden-yellow eyes
            f'<ellipse cx="256" cy="196" rx="68" ry="62" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M196,172 Q256,144 316,172 Q302,134 256,134 Q210,134 196,172 Z" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            cel_highlight(224, 158, 20, 9, -22, 0.25),
            *cute_eyes(222, 290, 206, r=16, iris="#0f172a", sclera=eye),
            f'<path d="M244,234 Q256,244 268,234" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 402:  # Kricketune: violinist cricket + huge curling black mustache + scythe-bow blade arms + cello torso
        s += [
            # Tall sweeping antennae
            f'<path d="M236,132 C214,82 178,76 168,104" fill="none" stroke="{S}" stroke-width="11" stroke-linecap="round"/>',
            f'<path d="M276,132 C298,82 334,76 344,104" fill="none" stroke="{S}" stroke-width="11" stroke-linecap="round"/>',
            # Slender dark insect legs
            f'<path d="M222,358 L200,418 L224,418 L244,368 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M290,358 L312,418 L288,418 L268,368 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Iconic giant violin-bow scythe blade arms!
            f'<path d="M198,256 C130,224 88,266 106,338 C134,344 166,316 196,292 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M108,334 C104,288 128,258 164,254 L168,268 C138,274 124,296 126,326 Z" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<path d="M314,256 C382,224 424,266 406,338 C378,344 346,316 316,292 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M404,334 C408,288 384,258 348,254 L344,268 C374,274 388,296 386,326 Z" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            # Cello-shaped crimson torso + cream violin soundboard + black f-stripes!
            f'<path d="M206,238 C184,292 192,366 256,378 C320,366 328,292 306,238 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M224,260 C216,304 224,352 256,362 C288,352 296,304 288,260 Z" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            f'<path d="M236,286 L276,286 M232,316 L280,316 M240,342 L272,342" stroke="{c3}" stroke-width="6.5" stroke-linecap="round"/>',
            cel_shadow("M308,276 C318,322 300,364 256,374 C288,360 304,328 304,280 Z", 0.20),
            # Sharp maestro head + fierce yellow eyes
            f'<path d="M208,186 C204,132 308,132 304,186 C300,228 280,244 256,244 C232,244 212,228 208,186 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="256,110 236,144 276,144" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            *fierce_eyes(230, 282, 184, w=26, h=15, iris="#0f172a", sclera=eye),
            # Iconic HUGE flamboyant curling black conductor's mustache!
            f'<path d="M256,216 C224,200 174,218 158,256 C186,262 214,242 238,236 L256,228 L274,236 C298,242 326,262 354,256 C338,218 288,200 256,216 Z" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 403:  # Shinx: adorable electric lion cub + round star-ears + black rear + yellow 4-point star tail!
        s += [
            # Black tail tipped with iconic bright 4-point golden star!
            f'<path d="M322,318 C368,312 396,274 388,224" fill="none" stroke="{S}" stroke-width="16" stroke-linecap="round"/>',
            f'<path d="M322,318 C368,312 396,274 388,224" fill="none" stroke="{c2}" stroke-width="8" stroke-linecap="round"/>',
            f'<polygon points="388,184 398,214 428,224 398,234 388,264 378,234 348,224 378,214" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Cub legs (blue front legs with yellow ankle rings, black hind legs)
            f'<path d="M294,328 L296,396 Q312,404 328,396 L326,328 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M188,326 L184,398 Q202,406 220,398 L220,326 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M236,332 L234,400 Q252,408 268,400 L268,332 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<rect x="184" y="366" width="36" height="12" rx="5" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<rect x="234" y="368" width="34" height="12" rx="5" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            # Two-tone cub torso (sky-blue front, black hindquarters)
            f'<path d="M182,286 C180,256 268,252 328,274 C348,296 342,344 314,352 C266,360 194,354 182,286 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M180,288 C184,258 232,254 268,268 L256,352 C214,354 184,334 180,288 Z" fill="{c1}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Big round cub ears with yellow inner star bursts!
            f'<circle cx="152" cy="166" r="36" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="152" cy="166" r="20" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            f'<polygon points="152,150 156,162 168,166 156,170 152,182 148,170 136,166 148,162" fill="{c3}"/>',
            f'<circle cx="272" cy="166" r="36" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="272" cy="166" r="20" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            f'<polygon points="272,150 276,162 288,166 276,170 272,182 268,170 256,166 268,162" fill="{c3}"/>',
            # Cute blue cub head + spiky forehead tuft + fluffy cheeks + glowing golden eyes!
            f'<path d="M142,226 C136,166 184,144 212,146 C244,146 286,168 282,226 C276,272 246,288 212,288 C178,288 148,272 142,226 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="196,148 212,116 226,148" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            cel_highlight(188, 174, 22, 10, -20, 0.28),
            *cute_eyes(184, 240, 220, r=14, iris="#0f172a", sclera=eye),
            f'<polygon points="204,242 220,242 212,252" fill="#f43f5e" stroke="{S}" stroke-width="3.5"/>',
            f'<path d="M196,260 Q212,272 228,260" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 404:  # Luxio: sleek electric lynx + spiky black mane + double gold rings + lightning star tail
        s += [
            # Crooked lightning tail with 4-point star tip!
            f'<path d="M332,306 L378,276 L362,246 L402,208" fill="none" stroke="{S}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M332,306 L378,276 L362,246 L402,208" fill="none" stroke="{c2}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<polygon points="402,168 412,198 442,208 412,218 402,248 392,218 362,208 392,198" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Athletic lynx legs + double golden rings on forelegs
            f'<path d="M300,322 L308,402 L338,402 L334,316 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M174,318 L168,402 L202,402 L208,318 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M226,322 L224,404 L256,404 L258,322 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<line x1="170" y1="358" x2="204" y2="358" stroke="{c3}" stroke-width="7"/>',
            f'<line x1="168" y1="376" x2="202" y2="376" stroke="{c3}" stroke-width="7"/>',
            # Sleek lynx torso
            f'<path d="M176,278 C184,248 278,244 338,266 C356,294 348,342 316,348 C264,354 188,346 176,278 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Spiky jet-black neck mane + shoulder fur!
            f'<path d="M148,246 L176,222 L166,282 L198,266 L208,308 L236,278 L266,296 L272,248 L244,218 L174,218 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Round lynx ears with yellow centers
            f'<circle cx="156" cy="158" r="32" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="156" cy="158" r="15" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="268" cy="158" r="32" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="268" cy="158" r="15" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            # Fierce lynx head + spiky black forehead crest
            f'<path d="M150,214 C146,160 184,142 212,142 C242,142 278,160 274,214 C268,256 242,272 212,272 C182,272 156,256 150,214 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="184,152 204,104 218,144 236,112 242,154" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            cel_highlight(188, 174, 20, 9, -20, 0.24),
            *fierce_eyes(184, 240, 208, w=28, h=16, iris="#0f172a", sclera=eye),
            f'<path d="M196,244 Q212,256 228,244" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 405:  # Luxray: majestic electric lion + giant spiky black mane + blue/gold face & haunches + blazing star tail
        s += [
            # Long crackling tail with blazing 4-point golden star!
            f'<path d="M336,312 C382,306 408,266 396,214" fill="none" stroke="{S}" stroke-width="16" stroke-linecap="round"/>',
            f'<path d="M336,312 C382,306 408,266 396,214" fill="none" stroke="{c1}" stroke-width="8" stroke-linecap="round"/>',
            f'<polygon points="396,170 408,202 440,214 408,226 396,258 384,226 352,214 384,202" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Muscular lion legs + golden ankle rings!
            f'<path d="M304,316 L316,406 L348,406 L342,308 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M168,314 L158,406 L196,406 L204,314 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M224,318 L220,408 L256,408 L260,318 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<line x1="160" y1="364" x2="196" y2="364" stroke="{c3}" stroke-width="8"/>',
            f'<line x1="222" y1="366" x2="256" y2="366" stroke="{c3}" stroke-width="8"/>',
            # Sleek blue/gold lion hindquarters + black rib band
            f'<path d="M188,274 C210,242 296,242 346,268 C362,298 352,344 316,352 C264,358 198,348 188,274 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Iconic MASSIVE jagged spiky black lion mane framing entire head & chest!
            f'<path d="M108,214 L144,174 L132,126 L184,132 L212,82 L240,132 L292,126 L280,174 L318,214 L278,252 L292,298 L244,284 L212,324 L180,284 L132,298 L146,252 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Round lion ears with golden inner rings
            f'<circle cx="152" cy="146" r="28" fill="{c2}" stroke="{S}" stroke-width="7.5"/>',
            f'<circle cx="152" cy="146" r="14" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="272" cy="146" r="28" fill="{c2}" stroke="{S}" stroke-width="7.5"/>',
            f'<circle cx="272" cy="146" r="14" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            # Sculpted lion muzzle/face emerging cleanly from black mane
            f'<path d="M162,208 C160,164 188,148 212,148 C236,148 264,164 262,208 C258,248 236,264 212,264 C188,264 166,248 162,208 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="184,154 212,186 240,154 226,138 198,138" fill="{c1}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            cel_highlight(192, 168, 16, 8, -20, 0.24),
            # Iconic glowing golden-and-red predator X-ray eyes!
            *fierce_eyes(188, 236, 204, w=28, h=16, iris=eye, sclera=c3),
            f'<path d="M196,238 L212,248 L228,238" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 406:  # Budew: adorable flower-bud baby + folded twin top bud petals + leaf bib + yellow smiling face
        s += [
            # Cute stubby green bud feet
            f'<ellipse cx="212" cy="390" rx="30" ry="20" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="300" cy="390" rx="30" ry="20" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            # Folded twin top bud petals (iconic V-shaped opening bud on head!)
            f'<path d="M256,162 C216,136 184,96 206,74 C228,62 254,104 256,144 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M256,162 C296,136 328,96 306,74 C284,62 258,104 256,144 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Subtle inner rose/blue bud hints peeking between petals
            f'<path d="M236,124 Q248,106 256,132 Q264,106 276,124" fill="none" stroke="#ef4444" stroke-width="6" stroke-linecap="round"/>',
            # Plump tear-drop green bud body
            f'<path d="M160,282 C156,192 204,142 256,142 C308,142 356,192 352,282 C348,354 312,386 256,386 C200,386 164,354 160,282 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_shadow("M346,246 C356,314 322,374 256,382 C300,368 332,324 338,252 Z", 0.18),
            # Iconic pale leaf/purple bib draping down front of chest!
            f'<path d="M174,282 Q216,326 256,348 Q296,326 338,282 Q296,304 256,296 Q216,304 174,282 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M256,298 L256,342" stroke="{S}" stroke-width="4.5" opacity="0.45" stroke-linecap="round"/>',
            # Cheerful sunny-yellow face circle!
            f'<ellipse cx="256" cy="236" rx="64" ry="52" fill="{c3}" stroke="{S}" stroke-width="6.5"/>',
            cel_highlight(224, 206, 22, 10, -20, 0.30),
            # Happy upturned smiling eyes + rosy cheeks + cheerful smile
            f'<path d="M208,236 Q224,218 240,236" fill="none" stroke="{eye}" stroke-width="7.5" stroke-linecap="round"/>',
            f'<path d="M272,236 Q288,218 304,236" fill="none" stroke="{eye}" stroke-width="7.5" stroke-linecap="round"/>',
            f'<ellipse cx="206" cy="252" rx="11" ry="6" fill="#fb7185" opacity="0.55"/>',
            f'<ellipse cx="306" cy="252" rx="11" ry="6" fill="#fb7185" opacity="0.55"/>',
            f'<path d="M242,256 Q256,270 270,256" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 407:  # Roserade: elegant masked rose-dancer + flowing leaf cape + white rose bonnet + crimson & blue hand bouquets!
        s += [
            # Flowing dark-green leafy masquerade cape behind body
            f'<path d="M196,246 C144,296 132,374 166,414 L256,386 L346,414 C380,374 368,296 316,246 Z" fill="#15803d" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Slender leafy green dancer torso & skirt
            f'<path d="M226,248 C214,298 202,364 196,412 L256,396 L316,412 C310,364 298,298 286,248 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M226,252 L256,282 L286,252 L274,236 L238,236 Z" fill="#facc15" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            cel_shadow("M296,274 C306,326 308,376 312,406 L278,396 C290,362 292,318 288,274 Z", 0.18),
            # Left arm & LUSH CRIMSON/BLACK ROSE BOUQUET!
            f'<path d="M224,264 C186,266 154,274 134,278" fill="none" stroke="{S}" stroke-width="16" stroke-linecap="round"/>',
            f'<path d="M224,264 C186,266 154,274 134,278" fill="none" stroke="{c1}" stroke-width="8" stroke-linecap="round"/>',
            f'<path d="M84,256 C76,222 114,202 140,222 C164,218 176,256 156,282 C162,310 124,326 102,304 C76,300 72,272 84,256 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M106,258 C112,240 138,242 136,262 C134,278 110,278 114,260" fill="none" stroke="#ffffff" stroke-width="4" opacity="0.45" stroke-linecap="round"/>',
            # Right arm & LUSH COBALT/PURPLE ROSE BOUQUET!
            f'<path d="M288,264 C326,266 358,274 378,278" fill="none" stroke="{S}" stroke-width="16" stroke-linecap="round"/>',
            f'<path d="M288,264 C326,266 358,274 378,278" fill="none" stroke="{c1}" stroke-width="8" stroke-linecap="round"/>',
            f'<path d="M356,282 C336,256 348,218 372,222 C398,202 436,222 428,256 C440,272 436,300 410,304 C388,326 350,310 356,282 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M376,262 C374,242 400,240 406,258 C402,278 378,278 376,262" fill="none" stroke="#ffffff" stroke-width="4" opacity="0.45" stroke-linecap="round"/>',
            # Sculpted white rose-petal hair bonnet + green face + masquerade eye mask!
            f'<path d="M190,174 C180,118 224,84 256,102 C288,84 332,118 322,174 C312,196 296,204 282,202 L230,202 C216,204 200,196 190,174 Z" fill="#f8fafc" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M214,132 Q256,106 298,132" fill="none" stroke="{S}" stroke-width="4.5" opacity="0.35" stroke-linecap="round"/>',
            f'<path d="M208,186 C206,226 230,248 256,248 C282,248 306,226 304,186 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Crisp white masquerade butterfly mask!
            f'<path d="M196,192 Q226,172 256,194 Q286,172 316,192 L302,216 Q278,204 256,216 Q234,204 210,216 Z" fill="#f8fafc" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            *fierce_eyes(230, 282, 198, w=24, h=13, iris=eye, sclera="#fef08a"),
        ]
        return s

    if dex == 408:  # Cranidos: pachycephalosaur dino + glossy sky-blue/red domed helmet + 4 white horns + banded tail
        s += [
            # Sturdy spiked dino tail with blue/red band
            f'<path d="M312,326 C366,318 412,286 420,254 C392,262 354,284 314,296 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M366,282 L386,302" stroke="{c2}" stroke-width="16" stroke-linecap="round"/>',
            # Muscular dino legs + white claws
            f'<path d="M278,334 L298,408 L334,408 L322,326 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M196,334 L178,408 L216,408 L234,334 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="178,408 164,404 182,394" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<polygon points="298,408 286,404 302,394" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            # Bipedal slate-gray dino torso + small clawed arms
            f'<path d="M196,262 C182,314 196,368 256,374 C314,370 332,322 318,266 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M196,286 C158,292 142,312 158,330 C172,334 188,322 200,308 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M306,286 C340,292 354,312 338,330 C324,334 310,322 300,308 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            cel_shadow("M318,288 C326,332 304,366 256,372 C290,358 308,332 312,292 Z", 0.20),
            # 4 iconic bone-white skull crown horns behind/around dome!
            f'<polygon points="174,166 136,118 194,142" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="212,134 196,86 238,122" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="298,134 316,86 274,122" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="338,166 376,118 318,142" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Huge glossy domed blue/crimson pachycephalosaur skull helmet!
            f'<path d="M158,214 C156,120 356,120 354,214 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_highlight(224, 152, 34, 14, -22, 0.36),
            # Dino lower jaw/snout + fierce red eyes + fangs
            f'<path d="M168,212 L344,212 C338,266 300,284 256,284 C212,284 174,266 168,212 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            *fierce_eyes(218, 294, 232, w=30, h=17, iris=eye, sclera="#fef08a"),
            f'<path d="M214,262 Q256,276 298,262" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
            f'<polygon points="224,264 232,278 240,266" fill="#ffffff" stroke="{S}" stroke-width="3.5"/>',
            f'<polygon points="288,264 280,278 272,266" fill="#ffffff" stroke="{S}" stroke-width="3.5"/>',
        ]
        return s

    if dex == 409:  # Rampardos: massive battering-ram dino + gigantic cobalt/crimson dome + 4 giant spikes + spiked knees
        s += [
            # Heavy spiked armored tail sweeping right
            f'<path d="M312,334 C378,332 430,294 438,248 C406,262 364,284 318,294 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="366,276 382,248 394,270" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            # Massive muscular dino legs + white knee spikes + heavy claws!
            f'<path d="M186,322 L156,412 L206,416 L236,332 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M326,322 L356,412 L306,416 L276,332 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="174,358 148,348 170,378" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            f'<polygon points="338,358 364,348 342,378" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            # Heavy charcoal torso + cobalt/crimson armor stripe across chest/shoulders
            f'<path d="M182,244 C168,308 184,376 256,384 C328,376 344,308 330,244 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M196,282 Q256,304 316,282 L308,314 Q256,334 204,314 Z" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            # Strong clawed arms
            f'<path d="M186,264 C138,274 118,306 144,332 C164,334 182,318 194,296 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M326,264 C374,274 394,306 368,332 C348,334 330,318 318,296 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # 4 gigantic curved bone-white battering-ram crown horns!
            f'<polygon points="164,162 106,104 184,132" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="208,128 186,68 236,112" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="304,128 326,68 276,112" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="348,162 406,104 328,132" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Massive glossy cobalt/crimson battering dome skull!
            f'<path d="M148,208 C144,104 368,104 364,208 Z" fill="{c2}" stroke="{S}" stroke-width="9.5" stroke-linejoin="round"/>',
            cel_highlight(222, 144, 38, 16, -20, 0.36),
            # Fierce armored dino jaw + glaring red/yellow eyes + fangs
            f'<path d="M160,206 L352,206 C344,264 304,282 256,282 C208,282 168,264 160,206 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            *fierce_eyes(216, 296, 228, w=34, h=18, iris=eye, sclera="#fef08a"),
            f'<path d="M204,260 Q256,274 308,260" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
            f'<polygon points="218,262 226,278 236,264" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<polygon points="294,262 286,278 276,264" fill="{c3}" stroke="{S}" stroke-width="4"/>',
        ]
        return s

    if dex == 410:  # Shieldon: cute armored ceratopsian calf + broad dark-iron shield face plate + cream-tan back
        s += [
            # Short pointed cream-tan tail
            f'<polygon points="354,322 406,304 380,348" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Sturdy quadruped legs with dark armored hooves
            f'<path d="M308,338 L306,400 Q328,408 348,400 L346,338 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M236,342 L234,404 Q256,412 276,404 L274,342 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M168,338 L166,400 Q188,408 208,400 L206,338 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<rect x="166" y="384" width="42" height="16" rx="6" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<rect x="234" y="388" width="42" height="16" rx="6" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<rect x="306" y="384" width="42" height="16" rx="6" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            # Rounded cream-tan ceratopsian torso + dark saddle armor spot
            f'<path d="M174,326 C174,236 356,226 376,316 C378,354 344,370 278,370 C216,370 176,356 174,326 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M238,246 C268,236 318,244 338,274 C312,286 266,286 238,274 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            cel_shadow("M372,312 C376,348 340,368 278,368 C324,358 356,338 364,312 Z", 0.18),
            # Broad iconic armored IRON/BLUE SHIELD FACE PLATE!
            f'<path d="M104,174 C122,148 228,148 246,174 L264,254 C260,308 222,340 175,342 C128,340 90,308 86,254 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Beveled inner shield border + white brow/cheek armor trim!
            f'<path d="M120,188 C134,168 216,168 230,188 L244,252 C240,294 210,320 175,322 C140,320 110,294 106,252 Z" fill="none" stroke="{c3}" stroke-width="5.5" opacity="0.65"/>',
            f'<polygon points="104,290 80,298 106,314" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="246,290 270,298 244,314" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            cel_highlight(154, 190, 26, 11, -18, 0.24),
            # Cute expressive eyes + white nose beak peeking from shield
            *cute_eyes(142, 208, 250, r=13, iris=eye, sclera="#ffffff"),
            f'<polygon points="175,274 152,296 175,314 198,296" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 411:  # Bastiodon: living fortress-wall dino + huge castle battlement face shield + 4 glowing yellow windows!
        s += [
            # Heavy iron tail
            f'<polygon points="366,318 426,296 396,352" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Massive stone-pillar legs + yellow armor knee plates
            f'<path d="M312,334 L306,412 L354,412 L356,334 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M236,340 L232,414 L280,414 L282,340 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M162,334 L156,412 L206,412 L208,334 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<rect x="164" y="388" width="36" height="16" rx="4" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<rect x="238" y="390" width="36" height="16" rx="4" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<rect x="312" y="388" width="36" height="16" rx="4" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            # Broad armored quadruped body + dark steel spine ridge
            f'<path d="M174,332 C174,242 368,230 392,318 C394,358 354,376 286,376 C218,376 176,360 174,332 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="244,242 272,216 296,242 324,220 344,254 244,254" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Iconic ENORMOUS RECTANGULAR CASTLE-WALL FACE SHIELD!
            f'<path d="M84,132 L116,132 L116,154 L144,154 L144,132 L212,132 L212,154 L240,154 L240,132 L272,132 L272,304 C272,334 244,352 178,352 C112,352 84,334 84,304 Z" fill="{c2}" stroke="{S}" stroke-width="9.5" stroke-linejoin="round"/>',
            # 4 iconic glowing YELLOW castle-window squares across upper fortress crest!
            f'<rect x="102" y="170" width="30" height="34" rx="4" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<rect x="142" y="170" width="30" height="34" rx="4" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<rect x="184" y="170" width="30" height="34" rx="4" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<rect x="224" y="170" width="30" height="34" rx="4" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            # Twin massive white fortress cheek tusks + steel nose ridge!
            f'<polygon points="88,284 52,296 90,320" fill="{eye}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<polygon points="268,284 304,296 266,320" fill="{eye}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M150,248 L206,248 L216,326 L140,326 Z" fill="{c1}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            *fierce_eyes(126, 230, 256, w=26, h=15, iris="#0f172a", sclera=c3),
            f'<path d="M150,308 L206,308" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
        ]
        return s

    if dex == 412:  # Burmy: bagworm wrapped in ragged layered green leaf cloak + black bug head + curled top hook!
        s += [
            # Signature curled golden/black hanging hook antenna on top of head!
            f'<path d="M256,144 C256,88 296,82 296,112 C296,130 274,132 270,118" fill="none" stroke="{S}" stroke-width="15" stroke-linecap="round"/>',
            f'<path d="M256,144 C256,88 296,82 296,112 C296,130 274,132 270,118" fill="none" stroke="{c2}" stroke-width="7.5" stroke-linecap="round"/>',
            # Ragged multi-layered leafy bagworm cloak (overlapping organic leaf tiers!)
            f'<path d="M188,224 C146,244 134,306 164,344 L148,378 L196,386 L218,414 L256,396 L294,414 L316,386 L364,378 L348,344 C378,306 366,244 324,224 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Layered overlapping jagged leaf blades & twigs across cloak!
            f'<path d="M168,266 L214,310 L256,282 L298,310 L344,266" fill="none" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M162,324 L212,360 L256,334 L300,360 L350,324" fill="none" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<polygon points="154,282 122,296 158,314" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<polygon points="358,282 390,296 354,314" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M196,246 L186,284 M316,246 L326,284" stroke="#78350f" stroke-width="7" stroke-linecap="round"/>',
            cel_shadow("M342,248 C368,296 356,364 292,404 C324,378 344,324 338,256 Z", 0.22),
            cel_highlight(218, 264, 22, 10, -24, 0.26),
            # Peeking dark bug head + bright yellow eyes & beak!
            f'<ellipse cx="256" cy="196" rx="52" ry="48" fill="{c2}" stroke="{S}" stroke-width="8.5"/>',
            cel_highlight(236, 168, 16, 7, -20, 0.24),
            *cute_eyes(230, 282, 198, r=13, iris="#0f172a", sclera=c3),
            f'<polygon points="256,204 240,224 256,236 272,224" fill="{c3}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 413:  # Wormadam: wide ornate leafy dress-cloak + tucked blossoms + black bug torso & head hook
        s += [
            # Curled antenna crest on top of head
            f'<path d="M256,124 C256,74 294,70 294,98 C294,114 274,116 270,104" fill="none" stroke="{S}" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M256,124 C256,74 294,70 294,98 C294,114 274,116 270,104" fill="none" stroke="{c2}" stroke-width="7" stroke-linecap="round"/>',
            # Wide flared tiered leafy gown cloak!
            f'<path d="M198,214 C132,246 102,324 128,392 Q192,424 256,406 Q320,424 384,392 C410,324 380,246 314,214 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Ornate tiered scalloped leaf flounces!
            f'<path d="M138,308 Q176,342 214,316 Q256,348 298,316 Q336,342 374,308" fill="none" stroke="{S}" stroke-width="6.5" stroke-linecap="round"/>',
            f'<path d="M158,256 Q204,284 256,264 Q308,284 354,256" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
            # Tucked decorative pink/gold blossoms embedded in leafy gown!
            f'<circle cx="176" cy="296" r="18" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="176" cy="296" r="6" fill="{eye}"/>',
            f'<circle cx="336" cy="296" r="18" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="336" cy="296" r="6" fill="{eye}"/>',
            f'<circle cx="256" cy="364" r="18" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="256" cy="364" r="6" fill="{eye}"/>',
            cel_shadow("M362,256 C394,312 384,378 318,408 C354,380 374,328 358,262 Z", 0.20),
            # Slender dark bug torso + twin little arms + yellow-eyed head
            f'<path d="M214,218 C214,194 298,194 298,218 L286,256 L226,256 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="176" rx="52" ry="48" fill="{c2}" stroke="{S}" stroke-width="8.5"/>',
            cel_highlight(236, 150, 16, 7, -20, 0.24),
            *cute_eyes(232, 280, 178, r=13, iris="#0f172a", sclera=eye),
            f'<polygon points="256,188 242,204 256,214 270,204" fill="{eye}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 414:  # Mothim: sleek golden/blue moth + 4 patterned wings + feathery antennae + charcoal fuzzy body
        s += [
            # Upper wide patterned moth wings (golden/sky-blue with orange borders & black bands!)
            f'<path d="M236,248 C184,154 78,128 74,202 C72,252 138,290 228,284 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M276,248 C328,154 434,128 438,202 C440,252 374,290 284,284 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Orange & black wing trim patterns on upper wings!
            f'<path d="M98,198 C108,164 156,166 184,204 C166,232 118,236 98,198 Z" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            f'<path d="M414,198 C404,164 356,166 328,204 C346,232 394,236 414,198 Z" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="144" cy="202" r="14" fill="{c3}"/>',
            f'<circle cx="368" cy="202" r="14" fill="{c3}"/>',
            # Lower scalloped moth hindwings!
            f'<path d="M236,282 C164,292 122,344 154,386 C190,404 232,374 244,324 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M276,282 C348,292 390,344 358,386 C322,404 280,374 268,324 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="182" cy="352" r="16" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="330" cy="352" r="16" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            # Feathery orange moth antennae!
            f'<path d="M240,162 C214,114 180,98 162,118" fill="none" stroke="{S}" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M240,162 C214,114 180,98 162,118" fill="none" stroke="{c2}" stroke-width="7" stroke-linecap="round"/>',
            f'<path d="M272,162 C298,114 332,98 350,118" fill="none" stroke="{S}" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M272,162 C298,114 332,98 350,118" fill="none" stroke="{c2}" stroke-width="7" stroke-linecap="round"/>',
            # Fuzzy dark charcoal moth body + golden chest collar
            f'<ellipse cx="256" cy="300" rx="34" ry="74" fill="{c3}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M224,254 Q256,274 288,254 L282,276 Q256,294 230,276 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="256" cy="202" r="42" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            cel_highlight(242, 180, 14, 7, -20, 0.24),
            *cute_eyes(236, 276, 204, r=12.5, iris="#0f172a", sclera=eye),
        ]
        return s

    if dex == 415:  # Combee: iconic trio of hexagonal honeycomb bees fused in a triangle + fluttering wings + red forehead gem!
        s += [
            # Translucent buzzing bee wings on left & right!
            f'<path d="M138,186 C76,124 54,174 88,224 C106,240 132,238 148,220 Z" fill="#e0f2fe" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M374,186 C436,124 458,174 424,224 C406,240 380,238 364,220 Z" fill="#e0f2fe" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M98,188 L136,204 M414,188 L376,204" stroke="{S}" stroke-width="4" opacity="0.4" stroke-linecap="round"/>',
            # Tiny antennae on top two hexagons
            f'<path d="M168,144 L152,112 M214,144 L224,112 M298,144 L288,112 M344,144 L360,112" stroke="{S}" stroke-width="7" stroke-linecap="round"/>',
            # Top-Left Honeycomb Bee Hexagon!
            f'<polygon points="190,136 250,170 250,238 190,272 130,238 130,170" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="190,152 236,178 236,230 190,256 144,230 144,178" fill="none" stroke="{c2}" stroke-width="5"/>',
            # Top-Right Honeycomb Bee Hexagon!
            f'<polygon points="322,136 382,170 382,238 322,272 262,238 262,170" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="322,152 368,178 368,230 322,256 276,230 276,178" fill="none" stroke="{c2}" stroke-width="5"/>',
            # Bottom-Center Queen-Bearing Honeycomb Bee Hexagon!
            f'<polygon points="256,246 316,280 316,348 256,382 196,348 196,280" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="256,262 302,288 302,340 256,366 210,340 210,288" fill="none" stroke="{c2}" stroke-width="5"/>',
            cel_highlight(172, 168, 18, 8, -22, 0.30),
            cel_highlight(304, 168, 18, 8, -22, 0.30),
            cel_highlight(238, 278, 18, 8, -22, 0.30),
            # Iconic red triangular royal forehead mark on bottom female Combee!
            f'<polygon points="256,268 242,292 270,292" fill="{c3}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            # Three expressive cute bee faces (top-left, top-right, bottom-center)!
            *dot_eyes(172, 208, 200, r=7.5, color=eye),
            f'<path d="M178,220 Q190,230 202,220" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
            *dot_eyes(304, 340, 200, r=7.5, color=eye),
            f'<path d="M310,220 Q322,230 334,220" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
            *dot_eyes(238, 274, 314, r=8, color=eye),
            f'<path d="M244,334 Q256,346 268,334" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 416:  # Vespiquen: regal queen bee + tiered honeycomb hive gown + flared black shoulder pads + ruby crown!
        s += [
            # Twin pairs of crisp translucent royal bee wings!
            f'<path d="M222,226 C142,144 82,164 106,228 C126,256 176,266 220,256 Z" fill="#e0f2fe" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M290,226 C370,144 430,164 406,228 C386,256 336,266 292,256 Z" fill="#e0f2fe" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Iconic wide tiered hexagonal HONEYCOMB HIVE BALLGOWN!
            f'<path d="M214,258 C166,294 148,354 166,402 Q256,426 346,402 C364,354 346,294 298,258 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Bold black horizontal queen-bee bands & hexagonal hive cells on dress!
            f'<path d="M174,312 Q256,334 338,312 L344,334 Q256,356 168,334 Z" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<path d="M164,366 Q256,388 348,366 L346,388 Q256,410 166,388 Z" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<polygon points="256,336 274,346 274,364 256,374 238,364 238,346" fill="#0f172a" stroke="{c1}" stroke-width="3"/>',
            f'<polygon points="212,334 228,344 228,360 212,370 196,360 196,344" fill="#0f172a" stroke="{c1}" stroke-width="3"/>',
            f'<polygon points="300,334 316,344 316,360 300,370 284,360 284,344" fill="#0f172a" stroke="{c1}" stroke-width="3"/>',
            cel_shadow("M338,292 C358,336 352,386 308,408 C334,382 344,340 332,296 Z", 0.20),
            # Slender armored black wasp-waist bodice + dramatic flared black shoulder pauldrons!
            f'<path d="M226,216 L286,216 L274,274 L238,274 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M228,218 C184,202 150,224 166,262 L212,258 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M284,218 C328,202 362,224 346,262 L300,258 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Regal golden queen head + winged golden crown + blazing crimson RUBY forehead gem!
            f'<path d="M204,158 L178,108 L224,132 L256,94 L288,132 L334,108 L308,158 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M208,176 C206,136 306,136 304,176 C300,214 280,228 256,228 C232,228 212,214 208,176 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="256,124 240,152 256,174 272,152" fill="{c3}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            *fierce_eyes(232, 280, 186, w=24, h=14, iris="#dc2626", sclera=eye),
        ]
        return s

    if dex == 417:  # Pachirisu: adorable white electric squirrel + GIGANTIC fluffy blue/pink striped tail + yellow cheeks!
        s += [
            # Iconic GIGANTIC fluffy curled squirrel tail with 3 spiky tip tufts + blue/pink dorsal stripe!
            f'<path d="M284,358 C362,374 434,316 426,216 C420,148 368,116 322,138 C302,118 278,138 286,164 C264,186 280,224 316,222 C336,244 334,292 288,312 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M312,334 C372,336 408,284 402,216 C398,166 356,144 316,164 C346,184 368,214 366,256 C364,292 342,318 312,334 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            cel_highlight(368, 162, 24, 10, 26, 0.30),
            # Cute white paws & feet
            f'<ellipse cx="182" cy="392" rx="28" ry="18" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            f'<ellipse cx="256" cy="394" rx="28" ry="18" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            # Plump snowy-white squirrel torso
            f'<path d="M168,286 C158,334 172,386 226,392 C278,392 296,348 286,288 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_shadow("M282,306 C290,348 270,384 226,388 C258,376 276,348 278,310 Z", 0.14),
            # Cute little arms held at chest
            f'<path d="M174,306 C144,310 140,340 168,342 C180,342 188,332 188,318 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M266,306 C292,310 296,340 268,342 C256,342 250,332 250,318 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Pointed blue/pink-tipped squirrel ears!
            f'<path d="M168,180 C142,124 170,96 206,154 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M254,174 C276,118 308,128 282,188 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Round snowy-white squirrel head + blue/pink forehead racing stripe!
            f'<ellipse cx="218" cy="226" rx="74" ry="66" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M204,160 C216,156 230,158 242,164 L234,204 Q218,214 202,204 Z" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            cel_highlight(182, 188, 22, 10, -22, 0.36),
            # Iconic bright YELLOW electric cheek pouches!
            f'<circle cx="164" cy="252" r="20" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="272" cy="252" r="20" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            *cute_eyes(188, 248, 224, r=13.5, iris=eye, sclera="#ffffff"),
            f'<polygon points="212,240 224,240 218,248" fill="#f43f5e"/>',
            f'<path d="M204,256 Q218,268 232,256" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
            f'<rect x="213" y="258" width="10" height="10" rx="2" fill="#ffffff" stroke="{S}" stroke-width="3.5"/>',
        ]
        return s

    if dex == 418:  # Buizel: energetic sea-weasel + bright yellow/white floatation collar + blue arm fins + TWIN tails!
        s += [
            # Iconic TWIN swirling propeller tails with cream-white tips!
            f'<path d="M298,342 C360,336 410,296 414,254 C388,266 354,294 304,312 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M380,278 C396,268 408,260 414,254 C410,274 398,290 384,300 Z" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M298,358 C362,382 414,368 424,330 C394,334 358,342 302,336 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M388,346 C404,342 416,336 424,330 C418,350 404,362 388,366 Z" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            # Agile orange sea-weasel legs
            f'<path d="M196,356 L176,408 L216,412 L230,364 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M276,356 L296,408 L256,412 L246,364 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Sleek orange otter torso + cream belly patch
            f'<path d="M190,264 C178,314 190,370 240,376 C290,370 302,314 290,264 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<ellipse cx="240" cy="332" rx="34" ry="36" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            # Arms with signature slate-blue swimming wrist fins!
            f'<path d="M192,282 C148,284 128,312 146,334 C164,336 184,322 198,306 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="154,284 122,262 142,304" fill="#38bdf8" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M288,282 C332,284 352,312 334,334 C316,336 296,322 282,306 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="326,284 358,262 338,304" fill="#38bdf8" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Iconic inflatable YELLOW/WHITE FLOATATION NECK SAC!
            f'<path d="M168,262 C164,230 316,230 312,262 C314,296 286,308 240,308 C194,308 166,296 168,262 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(208, 256, 26, 9, -12, 0.34),
            # Twin pointed head fins + confident orange weasel head + cheek stripes!
            f'<polygon points="212,150 202,102 238,142" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="268,150 278,102 242,142" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<ellipse cx="240" cy="196" rx="68" ry="58" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M192,216 Q240,204 288,216 C284,244 264,254 240,254 C216,254 196,244 192,216 Z" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<line x1="176" y1="210" x2="198" y2="214" stroke="#38bdf8" stroke-width="6" stroke-linecap="round"/>',
            f'<line x1="282" y1="214" x2="304" y2="210" stroke="#38bdf8" stroke-width="6" stroke-linecap="round"/>',
            *fierce_eyes(212, 268, 194, w=26, h=15, iris=eye, sclera="#ffffff"),
            f'<path d="M226,232 Q240,242 254,232" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 419:  # Floatzel: heroic rescue otter + giant sweeping life-raft floatation sac + long blue arm blades + twin tails
        s += [
            # Iconic GIANT sweeping inflatable life-raft sac arching behind head & looping around hips!
            f'<path d="M164,306 C104,254 114,124 206,102 C256,90 318,108 358,154 C396,198 396,274 342,316 C318,334 294,322 296,296 C340,276 352,214 324,174 C294,134 222,126 184,162 C152,196 154,252 192,286 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_highlight(246, 120, 38, 12, -8, 0.34),
            # Twin swirling rescue-propeller tails
            f'<path d="M294,352 C366,356 416,322 424,284 C394,296 356,314 300,324 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M296,368 C362,398 416,386 426,352 C394,356 356,360 302,348 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Tall athletic otter legs
            f'<path d="M200,342 L174,414 L214,418 L236,354 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M292,342 L318,414 L278,418 L256,354 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Sleek muscular orange torso + cream chest stripe
            f'<path d="M196,238 C184,298 196,358 246,366 C296,358 308,298 296,238 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M214,254 Q246,244 278,254 L270,342 Q246,354 222,342 Z" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            # Dynamic arms with long hydro-blade blue fins!
            f'<path d="M196,262 C146,272 122,306 144,334 C166,336 188,318 202,294 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="154,274 96,246 132,306" fill="#38bdf8" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M296,262 C346,272 370,306 348,334 C326,336 304,318 290,294 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="338,274 396,246 360,306" fill="#38bdf8" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Heroic otter head + swept crest + confident gaze
            f'<polygon points="222,148 214,108 244,142" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="270,148 278,108 248,142" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<ellipse cx="246" cy="192" rx="60" ry="52" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M202,208 Q246,196 290,208 C286,236 268,244 246,244 C224,244 206,236 202,208 Z" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            *fierce_eyes(222, 270, 188, w=26, h=14, iris=eye, sclera="#ffffff"),
            f'<path d="M232,224 Q246,234 260,224" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 420:  # Cherubi: adorable glossy twin cherries connected by green stem & leaf + happy smiling main cherry!
        s += [
            # Curved green cherry stem joining main cherry and smaller side buddy cherry!
            f'<path d="M214,206 C216,136 258,108 282,116 C318,128 352,188 352,254" fill="none" stroke="{S}" stroke-width="18" stroke-linecap="round"/>',
            f'<path d="M214,206 C216,136 258,108 282,116 C318,128 352,188 352,254" fill="none" stroke="{c2}" stroke-width="10" stroke-linecap="round"/>',
            # Lush cherry leaf sprouting from top of stem!
            f'<path d="M266,114 C286,74 354,74 368,116 C340,144 294,142 266,114 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M276,114 L352,112" stroke="{S}" stroke-width="4" opacity="0.45" stroke-linecap="round"/>',
            # Tiny stubby rosy feet under main cherry
            f'<ellipse cx="176" cy="384" rx="28" ry="18" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="250" cy="384" rx="28" ry="18" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            # Smaller sleeping companion cherry hanging on right!
            f'<circle cx="354" cy="296" r="54" fill="{c3}" stroke="{S}" stroke-width="8.5"/>',
            cel_highlight(336, 272, 16, 8, -24, 0.34),
            cel_shadow("M402,276 C412,314 388,348 354,348 C378,338 394,316 398,280 Z", 0.16),
            f'<path d="M330,298 Q340,306 350,298 M362,298 Q372,306 382,298" fill="none" stroke="{eye}" stroke-width="5" stroke-linecap="round"/>',
            f'<path d="M348,314 Q356,320 364,314" fill="none" stroke="{S}" stroke-width="4" stroke-linecap="round"/>',
            # Plump glossy main cherry body!
            f'<path d="M126,288 C122,216 170,186 214,200 C258,186 306,216 302,288 C298,354 264,382 214,382 C164,382 130,354 126,288 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_highlight(176, 232, 28, 12, -26, 0.36),
            cel_shadow("M296,262 C304,324 274,372 214,378 C256,364 284,326 290,268 Z", 0.18),
            # Joyful expressive eyes + rosy cheeks + wide happy smile!
            *cute_eyes(182, 246, 284, r=15, iris=eye, sclera="#ffffff", blush="#fda4af"),
            f'<path d="M196,316 Q214,336 232,316 Z" fill="#9f1239" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 421:  # Cherrim (Overcast): cute hooded violet cherry-bud cloak + green sepal crown & stem + peeking face!
        s += [
            # Curled green stem on top of bud crown
            f'<path d="M256,126 C256,82 292,76 300,104 C304,116 286,120 282,110" fill="none" stroke="{S}" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M256,126 C256,82 292,76 300,104 C304,116 286,120 282,110" fill="none" stroke="{c2}" stroke-width="7" stroke-linecap="round"/>',
            # Cute tiny pink feet peeking out beneath cloak
            f'<ellipse cx="216" cy="396" rx="26" ry="16" fill="{c3}" stroke="{S}" stroke-width="7.5"/>',
            f'<ellipse cx="296" cy="396" rx="26" ry="16" fill="{c3}" stroke="{S}" stroke-width="7.5"/>',
            # Iconic folded violet-purple cherry-blossom hood cloak wrapping entire body!
            f'<path d="M256,124 C178,142 134,218 144,306 C150,356 174,386 212,390 L256,374 L300,390 C338,386 362,356 368,306 C378,218 334,142 256,124 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Overlapping vertical petal-cloak folds!
            f'<path d="M168,202 C188,266 196,330 206,386 M344,202 C324,266 316,330 306,386" fill="none" stroke="{S}" stroke-width="6.5" stroke-linecap="round"/>',
            f'<path d="M206,158 C218,224 222,298 228,376 M306,158 C294,224 290,298 284,376" fill="none" stroke="{S}" stroke-width="5" opacity="0.45" stroke-linecap="round"/>',
            cel_shadow("M352,216 C374,284 362,360 300,386 C334,360 352,306 346,222 Z", 0.22),
            cel_highlight(206, 184, 22, 10, -28, 0.24),
            # Fresh green jagged leaf-sepal crown at top of bud!
            f'<path d="M190,154 L224,132 L256,114 L288,132 L322,154 L296,178 L256,158 L216,178 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Peeking cozy shadow slit & cute rosy face + bright eyes!
            f'<path d="M214,254 C214,226 298,226 298,254 C298,292 278,310 256,310 C234,310 214,292 214,254 Z" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            *cute_eyes(236, 276, 266, r=11, iris=eye, sclera="#ffffff"),
            f'<path d="M246,288 Q256,296 266,288" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 422:  # Shellos (West Sea): plump pink sea slug + ruffled cream mantle + yellow skirt + curled head crest & horns
        s += [
            # Wavy yellow sea-slug foot skirt along bottom!
            f'<path d="M134,366 Q164,344 198,368 Q232,344 268,368 Q304,344 338,368 Q372,348 394,374 C384,404 336,410 264,410 C192,410 144,404 134,366 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Plump slug body & rounded tail (pink upper, creamy-white belly)
            f'<path d="M150,358 C148,294 214,264 294,274 C358,282 396,322 388,368 C356,392 184,392 150,358 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M154,346 Q256,362 374,346 C362,382 186,386 154,346 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            # Ruffled creamy-white mantle collar draped over back!
            f'<path d="M188,284 C202,256 268,248 318,266 C348,278 358,314 334,328 C312,316 286,334 260,322 C236,336 202,324 188,284 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            cel_shadow("M382,322 C390,352 366,380 306,388 C346,376 372,354 376,326 Z", 0.16),
            # Cute curved upright sea-slug head + curled top crest + twin little cheek horns!
            f'<path d="M152,188 C126,164 140,126 172,154 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M236,184 C256,144 282,164 256,200 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M174,150 C178,104 228,98 228,136 C228,154 206,158 200,144" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M142,248 C134,186 168,148 206,150 C244,152 272,188 264,248 C258,292 232,312 204,312 C170,312 146,292 142,248 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(178, 178, 20, 9, -22, 0.30),
            *cute_eyes(176, 232, 224, r=13, iris=eye, sclera="#ffffff"),
            f'<path d="M188,256 Q204,270 220,256" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 423:  # Gastrodon (West Sea): large sturdy sea slug + brown spotted back saddle + yellow scalloped mantle + 3 head nubs
        s += [
            # Wide ruffled yellow sea-slug mantle skirt!
            f'<path d="M112,364 Q152,336 194,366 Q236,336 278,366 Q320,336 362,366 Q394,344 416,374 C406,408 352,416 266,416 C178,416 122,408 112,364 Z" fill="{c3}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Plump pink lower slug body
            f'<path d="M130,360 C130,286 212,248 308,262 C374,272 414,318 406,368 C368,398 168,398 130,360 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Iconic earthy BROWN shell-less back saddle with golden-yellow oval spots!
            f'<path d="M188,278 C212,216 332,212 376,274 C394,302 392,344 358,354 C314,364 234,362 198,338 C182,324 180,298 188,278 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<ellipse cx="264" cy="272" rx="22" ry="14" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="326" cy="296" rx="20" ry="13" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="242" cy="316" rx="18" ry="11" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            cel_shadow("M386,296 C402,336 382,374 320,388 C356,372 378,342 380,300 Z", 0.18),
            # Sturdy upright neck & broad pink Gastrodon head + 3 yellow-tipped crown nubs!
            f'<path d="M142,174 C114,142 134,112 166,144 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M182,148 C184,104 218,104 220,148 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M236,174 C264,142 246,112 216,144 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M132,248 C124,180 158,142 200,144 C242,146 274,182 266,248 C260,296 232,322 200,322 C164,322 138,296 132,248 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Iconic tiny third forehead eye dot + relaxed cute eyes + big happy smile!
            f'<circle cx="200" cy="186" r="8" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            cel_highlight(168, 174, 18, 8, -20, 0.28),
            *cute_eyes(168, 232, 224, r=13, iris=eye, sclera="#ffffff"),
            f'<path d="M174,262 Q200,280 226,262" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
        ]
        return s

    if dex == 424:  # Ambipom: mischievous purple twin-tailed monkey + TWO giant red-tipped hand-tails + big ears + bowl-cut hair!
        s += [
            # Iconic LEFT giant sweeping purple tail ending in a huge 3-fingered cream hand with red tips!
            f'<path d="M214,334 C144,332 96,284 102,212" fill="none" stroke="{S}" stroke-width="22" stroke-linecap="round"/>',
            f'<path d="M214,334 C144,332 96,284 102,212" fill="none" stroke="{c1}" stroke-width="12" stroke-linecap="round"/>',
            f'<path d="M74,202 C62,166 86,154 98,184 L104,152 C114,144 126,158 118,186 L136,166 C148,174 136,204 124,218 C114,234 86,232 74,202 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<circle cx="80" cy="176" r="9" fill="{c3}"/><circle cx="110" cy="158" r="9" fill="{c3}"/><circle cx="134" cy="174" r="9" fill="{c3}"/>',
            # Iconic RIGHT giant sweeping purple tail ending in a huge 3-fingered cream hand with red tips!
            f'<path d="M298,334 C368,332 416,284 410,212" fill="none" stroke="{S}" stroke-width="22" stroke-linecap="round"/>',
            f'<path d="M298,334 C368,332 416,284 410,212" fill="none" stroke="{c1}" stroke-width="12" stroke-linecap="round"/>',
            f'<path d="M438,202 C450,166 426,154 414,184 L408,152 C398,144 386,158 394,186 L376,166 C364,174 376,204 388,218 C398,234 426,232 438,202 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<circle cx="432" cy="176" r="9" fill="{c3}"/><circle cx="402" cy="158" r="9" fill="{c3}"/><circle cx="378" cy="174" r="9" fill="{c3}"/>',
            # Agile monkey legs & feet
            f'<path d="M222,356 L204,412 L234,414 L248,366 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M290,356 L308,412 L278,414 L264,366 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Slender purple body + cream belly
            f'<path d="M214,258 C202,304 210,362 256,370 C302,362 310,304 298,258 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="318" rx="30" ry="38" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            # Big round cream-lined monkey ears
            f'<circle cx="184" cy="186" r="30" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="184" cy="186" r="17" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="328" cy="186" r="30" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="328" cy="186" r="17" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            # Twin spiky forehead hair tufts + bowl-cut purple head + cream face & wide mischievous grin!
            f'<polygon points="236,136 226,88 254,126 276,88 276,138" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="196" rx="64" ry="58" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M204,196 C204,174 236,174 256,192 C276,174 308,174 308,196 C308,236 284,252 256,252 C228,252 204,236 204,196 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            cel_highlight(232, 154, 20, 9, -20, 0.26),
            *cute_eyes(232, 280, 198, r=12, iris=eye, sclera="#ffffff"),
            f'<path d="M224,224 Q256,250 288,224 Q256,236 224,224 Z" fill="#ffffff" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
        ]
        return s
