"""
High-craft v4.3 cel-shaded SVG upgrades for ALL 31 remaining Sinnoh Pokémon:
  #425 Drifloon, #426 Drifblim, #427 Buneary, #428 Lopunny, #429 Mismagius,
  #430 Honchkrow, #431 Glameow, #432 Purugly, #433 Chingling, #434 Stunky,
  #435 Skuntank, #436 Bronzor, #437 Bronzong, #438 Bonsly, #439 Mime Jr.,
  #440 Happiny, #479 Rotom, #480 Uxie, #481 Mesprit, #482 Azelf,
  #483 Dialga, #484 Palkia, #485 Heatran, #486 Regigigas, #487 Giratina,
  #488 Cresselia, #489 Phione, #490 Manaphy, #491 Darkrai, #492 Shaymin,
  #493 Arceus.

Every single species follows SVG_QUALITY_RULES.md strictly:
  - >= 16 rich anatomical SVG primitives (>= 6 curved <path>/<polygon> silhouettes)
  - Unified TradeSync PG v4.3 cel-shaded anime-chibi linework hierarchy
  - cel_highlight() & cel_shadow() volume shading
  - Expressive species-accurate eyes & unmistakable canonical silhouettes
  - Verified authentic Normal ("np") and Shiny ("sp") palettes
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

# Verified authentic Normal ("np") & Shiny ("sp") 5-tuples: (bg, c1, c2, c3, eye)
V43_PALETTE_OVERRIDES_SINNOH_REST: Dict[int, dict] = {
    # 425 Drifloon: purple/yellow/white -> yellow/cyan/white
    425: {"curated": True, "np": ("#2b1c40", "#a78bfa", "#facc15", "#f8fafc", "#1e293b"), "sp": ("#3a3114", "#facc15", "#38bdf8", "#f8fafc", "#1e293b")},
    # 426 Drifblim: deep violet/yellow/white/red-eyes -> golden-yellow/cyan/white/mint-eyes
    426: {"curated": True, "np": ("#27193d", "#7e5ea6", "#facc15", "#f8fafc", "#ef4444"), "sp": ("#382f14", "#eab308", "#38bdf8", "#f8fafc", "#34d399")},
    # 427 Buneary: chestnut/cream-fluff/pink -> cocoa/pink-fluff/rose
    427: {"curated": True, "np": ("#36261a", "#9c5a3c", "#fde68a", "#f9a8d4", "#1e293b"), "sp": ("#3b2030", "#a66c56", "#f472b6", "#fbcfe8", "#1e293b")},
    # 428 Lopunny: cinnamon-brown/cream-puffs/pink/red-eyes -> cocoa/pink-puffs/rose/red-eyes
    428: {"curated": True, "np": ("#36241b", "#a15c42", "#fde68a", "#f9a8d4", "#dc2626"), "sp": ("#3d2030", "#9d6454", "#f472b6", "#fbcfe8", "#ef4444")},
    # 429 Mismagius: mystic purple/magenta-pink/lavender/yellow -> olive-chartreuse/lemon-yellow/lime/red
    429: {"curated": True, "np": ("#29183d", "#6d4899", "#f472b6", "#c084fc", "#facc15"), "sp": ("#2b3314", "#a3a832", "#fde047", "#d9f99d", "#ef4444")},
    # 430 Honchkrow: midnight-navy/white-cravat/crimson/gold -> royal-purple/white-cravat/crimson/gold
    430: {"curated": True, "np": ("#142038", "#163864", "#f8fafc", "#dc2626", "#facc15"), "sp": ("#361842", "#a848b8", "#f8fafc", "#e11d48", "#facc15")},
    # 431 Glameow: slate-blue-grey/white/pink/yellow-eyes -> lilac-purple/white/pink/yellow-eyes
    431: {"curated": True, "np": ("#202a38", "#7393a8", "#f8fafc", "#f9a8d4", "#facc15"), "sp": ("#33203b", "#b084b8", "#f8fafc", "#f472b6", "#fde047")},
    # 432 Purugly: blue-grey/light-belly/lavender-stripes/yellow -> lilac/light-belly/periwinkle-stripes/yellow
    432: {"curated": True, "np": ("#222a38", "#7c98ad", "#e2e8f0", "#c084fc", "#facc15"), "sp": ("#32203b", "#a980b0", "#e5e7eb", "#818cf8", "#fde047")},
    # 433 Chingling: golden-bell/red-ribbon/white -> warm-gold-bell/orange-ribbon/white
    433: {"curated": True, "np": ("#3a3014", "#facc15", "#ef4444", "#f8fafc", "#1e293b"), "sp": ("#382914", "#eab308", "#fb923c", "#f8fafc", "#1e293b")},
    # 434 Stunky: deep-purple/cream-stripe/dark-plum/amber -> crimson-magenta/peach-cream/burgundy/orange
    434: {"curated": True, "np": ("#2d1a38", "#6b3478", "#fef0b8", "#3b1d45", "#f59e0b"), "sp": ("#3d1828", "#b8295c", "#fce4d6", "#7a183b", "#fb923c")},
    # 435 Skuntank: violet-purple/cream-crest/dark-plum/gold -> ruby-magenta/peach-crest/wine/gold
    435: {"curated": True, "np": ("#2b1936", "#663273", "#fef3b8", "#3e1e48", "#facc15"), "sp": ("#3d1626", "#b5285a", "#fde6d8", "#78163a", "#facc15")},
    # 436 Bronzor: turquoise-cyan/light-cyan/deep-teal/gold-eyes -> patina-green/sage-green/emerald/gold-eyes
    436: {"curated": True, "np": ("#143242", "#0ea5e9", "#38bdf8", "#0369a1", "#facc15"), "sp": ("#18381c", "#4ea64e", "#86efac", "#2d6a32", "#fde047")},
    # 437 Bronzong: verdigris-teal/pale-turquoise/dark-interior/red-eyes -> oxidized-green/pale-olive/dark/orange-eyes
    437: {"curated": True, "np": ("#18343b", "#5ba4ad", "#99d5db", "#1e293b", "#ef4444"), "sp": ("#1e361c", "#7aa66e", "#b7d9a3", "#1e293b", "#f97316")},
    # 438 Bonsly: terracotta-brown/emerald-spheres/yellow-collar -> golden-ochre/hot-magenta-spheres/pale-yellow
    438: {"curated": True, "np": ("#362818", "#c68a52", "#22c55e", "#fde047", "#1e293b"), "sp": ("#3b1c2e", "#d9c652", "#d92678", "#fef08a", "#1e293b")},
    # 439 Mime Jr.: pastel-pink/cobalt-blue-hat/red-nose -> rose-pink/emerald-green-hat/magenta-nose
    439: {"curated": True, "np": ("#182a42", "#f4a8cc", "#1d6fa3", "#f43f5e", "#1e293b"), "sp": ("#14382a", "#f7c8d4", "#229663", "#c026d3", "#1e293b")},
    # 440 Happiny: bubblegum-pink/deep-rose-pouch/white-egg -> lavender-pink/mauve-pouch/white-egg
    440: {"curated": True, "np": ("#3d2030", "#f9a8c4", "#e14d6c", "#f8fafc", "#1e293b"), "sp": ("#36203d", "#ecc4e6", "#b86ea6", "#f8fafc", "#1e293b")},
    # 479 Rotom: plasma-orange/electric-cyan-aura/white/blue-eye -> crimson-red-plasma/tangerine-aura/white/cyan-eye
    479: {"curated": True, "np": ("#142f42", "#f97316", "#38bdf8", "#f8fafc", "#0284c7"), "sp": ("#3d1c24", "#f43f5e", "#fb923c", "#f8fafc", "#38bdf8")},
    # 480 Uxie: silver-blue-body/golden-crest/red-gems/closed -> pale-gold-body/amber-crest/red-gems/closed
    480: {"curated": True, "np": ("#383016", "#d4ecf8", "#facc15", "#ef4444", "#1e293b"), "sp": ("#3a2c14", "#fef08a", "#eab308", "#ef4444", "#1e293b")},
    # 481 Mesprit: silver-blue-body/pink-plumes/red-gems/gold-eyes -> pale-gold-body/crimson-magenta-plumes/red-gems/gold
    481: {"curated": True, "np": ("#3b1e34", "#c5e3f6", "#f472b6", "#ef4444", "#facc15"), "sp": ("#3d1e24", "#fde68a", "#e11d48", "#ef4444", "#facc15")},
    # 482 Azelf: silver-blue-body/cerulean-crest/red-gems/gold-eyes -> pale-gold-body/royal-indigo-crest/red-gems/gold
    482: {"curated": True, "np": ("#142d47", "#c5e3f6", "#0ea5e9", "#ef4444", "#facc15"), "sp": ("#242e47", "#fde68a", "#6366f1", "#ef4444", "#facc15")},
    # 483 Dialga: royal-steel-blue/platinum-armor/cyan-diamond/red-eyes -> metallic-teal/mint-silver-armor/neon-mint-diamond
    483: {"curated": True, "np": ("#102542", "#255d94", "#cbd5e1", "#38bdf8", "#ef4444"), "sp": ("#103634", "#2d7a78", "#dbe8d4", "#4ade80", "#ef4444")},
    # 484 Palkia: pearl-white/rose-magenta-pearls/slate-grey/red-eyes -> rosy-pearl-pink/deep-magenta-pearls/mauve-grey
    484: {"curated": True, "np": ("#2b1c3d", "#e6e1ee", "#a85586", "#94a3b8", "#ef4444"), "sp": ("#3d1e32", "#f7d6e6", "#be3c78", "#8c7a84", "#ef4444")},
    # 485 Heatran: magma-brown/steel-mask/molten-amber/red-eyes -> crimson-brick/brassy-steel/molten-orange/magenta-eyes
    485: {"curated": True, "np": ("#3b1d14", "#7c3820", "#cbd5e1", "#f59e0b", "#ef4444"), "sp": ("#3d1614", "#a8260c", "#e8dcc0", "#fb923c", "#d946ef")},
    # 486 Regigigas: ivory-titan/golden-trim/emerald-moss/red-eye-core -> ice-white/royal-blue-trim/emerald-moss/orange-core
    486: {"curated": True, "np": ("#2b2e26", "#e2e8f0", "#eab308", "#16a34a", "#ef4444"), "sp": ("#1a2440", "#d8ebf0", "#5b72b8", "#22a866", "#f97316")},
    # 487 Giratina: slate-grey/gold-crown-rings/blood-red-wings/red-eyes -> warm-ivory/silver-crown-rings/ice-blue-wings
    487: {"curated": True, "np": ("#231c24", "#8c969e", "#facc15", "#dc2626", "#ef4444"), "sp": ("#142838", "#e3cda8", "#cbd5e1", "#38bdf8", "#ef4444")},
    # 488 Cresselia: moonlight-yellow/rose-pink-rings/sky-blue-belly -> moonlight-gold/aqua-cyan-rings/royal-purple-belly
    488: {"curated": True, "np": ("#2b1e3d", "#fde68a", "#f472b6", "#7dd3fc", "#ec4899"), "sp": ("#162945", "#fddf93", "#67e8f9", "#9364b8", "#38bdf8")},
    # 489 Phione: ocean-cyan/azure-ribbon/red-gem/gold-brows -> seafoam-aqua/turquoise-ribbon/coral-gem/gold-brows
    489: {"curated": True, "np": ("#143247", "#38bdf8", "#0284c7", "#ef4444", "#facc15"), "sp": ("#143838", "#5eead4", "#0ea5e9", "#f43f5e", "#fde047")},
    # 490 Manaphy: ocean-blue/gold-accents/red-gem/sapphire-eyes -> pale-cyan-aqua/sunshine-gold/coral-gem/cerulean-eyes
    490: {"curated": True, "np": ("#122e47", "#38bdf8", "#facc15", "#ef4444", "#0284c7"), "sp": ("#123838", "#67e8f9", "#fde047", "#f43f5e", "#0ea5e9")},
    # 491 Darkrai: charcoal-shadow/white-hair-plume/crimson-collar/ice-blue-eye -> indigo-purple/white-plume/hot-pink-collar/emerald-eye
    491: {"curated": True, "np": ("#1b1a28", "#363c4a", "#f8fafc", "#dc2626", "#38bdf8"), "sp": ("#291842", "#4c2d82", "#f8fafc", "#ec4899", "#4ade80")},
    # 492 Shaymin: snow-white/emerald-grass-back/pink-gracidea/green-eyes -> snow-white/mint-teal-back/pink-gracidea/teal-eyes
    492: {"curated": True, "np": ("#1b3822", "#f8fafc", "#4ade80", "#f472b6", "#15803d"), "sp": ("#123836", "#f8fafc", "#2dd4bf", "#f472b6", "#0d9488")},
    # 493 Arceus: celestial-white/gold-cosmic-wheel/cosmic-grey/red-eyes -> golden-cream-deity/burnished-gold-wheel/bronze-grey
    493: {"curated": True, "np": ("#2b2a34", "#f8fafc", "#facc15", "#475569", "#dc2626"), "sp": ("#383014", "#fef08a", "#eab308", "#57534e", "#dc2626")},
}


def build_v43_sinnoh_rest_body(dex: int, c1: str, c2: str, c3: str, eye: str) -> List[str] | None:
    S = OUTLINE
    s: List[str] = []

    if dex == 425:  # Drifloon: balloon ghost with fluffy cloud tuft, yellow/cyan X-tape mouth & dangling heart-string arms
        s += [
            # Dangling curly string arms with heart-shaped hands
            f'<path d="M226,332 C192,354 176,374 166,404" fill="none" stroke="{S}" stroke-width="11" stroke-linecap="round"/>',
            f'<path d="M226,332 C192,354 176,374 166,404" fill="none" stroke="#f8fafc" stroke-width="4.5" stroke-linecap="round"/>',
            f'<path d="M286,332 C320,354 336,374 346,404" fill="none" stroke="{S}" stroke-width="11" stroke-linecap="round"/>',
            f'<path d="M286,332 C320,354 336,374 346,404" fill="none" stroke="#f8fafc" stroke-width="4.5" stroke-linecap="round"/>',
            # Left & right heart hands (yellow in normal, cyan in shiny via c2!)
            f'<path d="M166,396 C154,386 138,398 148,412 L166,426 L184,412 C194,398 178,386 166,396 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<path d="M346,396 C334,386 318,398 328,412 L346,426 L364,412 C374,398 358,386 346,396 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Knotted balloon nozzle at bottom
            f'<polygon points="242,334 270,334 278,354 234,354" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Main round balloon ghost body
            f'<path d="M150,230 C150,162 200,126 256,126 C312,126 362,162 362,230 C362,296 316,340 256,340 C196,340 150,296 150,230 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(208, 178, 34, 18, -32, 0.30),
            cel_shadow("M356,216 C362,286 316,336 256,338 C298,324 334,284 344,218 Z", 0.18),
            # Fluffy multi-puff cloud hair on top of head
            f'<path d="M198,136 C186,104 214,82 238,94 C248,70 282,72 288,96 C314,88 334,114 316,138 C298,154 272,150 256,144 C236,154 210,152 198,136 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M216,118 Q236,104 256,116 Q278,104 298,118" fill="none" stroke="{S}" stroke-width="3.5" opacity="0.28" stroke-linecap="round"/>',
            cel_highlight(254, 96, 22, 10, -10, 0.32),
            # Iconic taped X across center of face!
            f'<path d="M222,226 L290,286 M290,226 L222,286" stroke="{S}" stroke-width="26" stroke-linecap="round"/>',
            f'<path d="M222,226 L290,286 M290,226 L222,286" stroke="{c2}" stroke-width="14" stroke-linecap="round"/>',
            # Cute dark oval eyes flanking the X
            *dot_eyes(196, 316, 250, r=10.5, color=eye),
        ]
        return s

    if dex == 426:  # Drifblim: hot-air dirigible ghost with huge puff crest, X-face, red/mint eyes & 4 knotted streamer limbs
        s += [
            # Four knotted dangling streamer arms with colored bands & diamond tips
            f'<path d="M188,308 C144,328 118,358 104,394" fill="none" stroke="{S}" stroke-width="20" stroke-linecap="round"/>',
            f'<path d="M188,308 C144,328 118,358 104,394" fill="none" stroke="{c1}" stroke-width="10" stroke-linecap="round"/>',
            f'<path d="M324,308 C368,328 394,358 408,394" fill="none" stroke="{S}" stroke-width="20" stroke-linecap="round"/>',
            f'<path d="M324,308 C368,328 394,358 408,394" fill="none" stroke="{c1}" stroke-width="10" stroke-linecap="round"/>',
            f'<path d="M224,326 C210,362 198,388 186,416" fill="none" stroke="{S}" stroke-width="20" stroke-linecap="round"/>',
            f'<path d="M224,326 C210,362 198,388 186,416" fill="none" stroke="{c1}" stroke-width="10" stroke-linecap="round"/>',
            f'<path d="M288,326 C302,362 314,388 326,416" fill="none" stroke="{S}" stroke-width="20" stroke-linecap="round"/>',
            f'<path d="M288,326 C302,362 314,388 326,416" fill="none" stroke="{c1}" stroke-width="10" stroke-linecap="round"/>',
            # Bright cross-bands & heart/spade tips on streamers
            f'<line x1="128" y1="354" x2="144" y2="366" stroke="{c2}" stroke-width="9" stroke-linecap="round"/>',
            f'<line x1="384" y1="354" x2="368" y2="366" stroke="{c2}" stroke-width="9" stroke-linecap="round"/>',
            f'<polygon points="104,386 90,404 106,414 118,396" fill="{c2}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<polygon points="408,386 422,404 406,414 394,396" fill="{c2}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<polygon points="186,408 172,424 190,432 200,414" fill="{c2}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<polygon points="326,408 340,424 322,432 312,414" fill="{c2}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            # Knotted lower collar
            f'<path d="M220,318 Q256,342 292,318 L286,348 Q256,360 226,348 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Huge bulbous blimp body with balloon ribs
            f'<path d="M126,220 C124,144 182,108 256,108 C330,108 388,144 386,220 C384,292 332,334 256,334 C180,334 128,292 126,220 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M188,124 C166,184 166,262 194,318 M324,124 C346,184 346,262 318,318" fill="none" stroke="{S}" stroke-width="4.5" opacity="0.28"/>',
            cel_highlight(194, 166, 40, 20, -28, 0.28),
            cel_shadow("M378,204 C384,276 334,328 256,332 C308,318 352,276 364,206 Z", 0.20),
            # Billowing wide white cloud puff crowning top of blimp
            f'<path d="M174,132 C156,96 190,68 220,86 C234,54 278,54 292,86 C322,68 356,96 338,132 C320,152 288,144 256,154 C224,144 192,152 174,132 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M200,114 Q228,96 256,112 Q284,96 312,114" fill="none" stroke="{S}" stroke-width="4" opacity="0.25" stroke-linecap="round"/>',
            cel_highlight(254, 86, 28, 12, -8, 0.30),
            # Bold X-tape mouth on center of face
            f'<path d="M218,224 L294,284 M294,224 L218,284" stroke="{S}" stroke-width="28" stroke-linecap="round"/>',
            f'<path d="M218,224 L294,284 M294,224 L218,284" stroke="{c2}" stroke-width="15" stroke-linecap="round"/>',
            # Iconic glowing red (or shiny mint-green!) eyes flanking the X
            f'<ellipse cx="184" cy="248" rx="14" ry="18" fill="{eye}" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="328" cy="248" rx="14" ry="18" fill="{eye}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="180" cy="242" r="4.5" fill="#ffffff"/>',
            f'<circle cx="324" cy="242" r="4.5" fill="#ffffff"/>',
        ]
        return s

    if dex == 427:  # Buneary: adorable bunny with ONE curled spring ear + ONE tall fluffy ear & puffy cream/pink hip fluff
        s += [
            # Fluffy cotton-tail peeking behind
            f'<circle cx="326" cy="346" r="24" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            # Left ear: tall upright curving out with fluffy puff tip
            f'<path d="M216,170 C178,136 164,86 190,68 C212,56 232,96 236,162 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M168,94 C150,78 164,52 188,60 C200,44 226,56 220,82 C232,98 208,116 192,106 C176,114 162,104 168,94 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Right ear: iconic tightly curled Buneary spring-coil ear!
            f'<path d="M286,166 C322,126 368,142 362,184 C356,214 316,218 308,194 C302,174 326,160 338,176" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M322,178 C332,162 356,166 356,184 C356,204 334,212 320,198 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Cute brown feet with fluffy cream ankle puffs
            f'<ellipse cx="222" cy="396" rx="28" ry="18" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            f'<ellipse cx="290" cy="396" rx="28" ry="18" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            # Slender upper torso
            f'<path d="M218,266 C210,308 206,348 256,356 C306,348 302,308 294,266 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Iconic puffy cloud-skirt hip fluff wrapping lower body!
            f'<path d="M188,332 C170,316 184,292 208,298 C222,282 250,286 256,302 C262,286 290,282 304,298 C328,292 342,316 324,332 C338,354 316,384 288,376 C272,390 240,390 224,376 C196,384 174,354 188,332 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            cel_shadow("M324,328 C334,356 312,380 278,378 C302,370 318,352 318,326 Z", 0.16),
            # Little paws held cheerfully near chest
            f'<path d="M216,282 C192,292 186,312 202,320 C216,324 228,312 230,298" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linecap="round"/>',
            f'<path d="M296,282 C320,292 326,312 310,320 C296,324 284,312 282,298" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linecap="round"/>',
            # Round bunny head with cute cheek fluff
            f'<path d="M188,208 C186,162 216,138 256,138 C296,138 326,162 324,208 C322,248 292,272 256,272 C220,272 190,248 188,208 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_highlight(228, 166, 22, 11, -24, 0.25),
            # Fluffy pale brow tufts
            f'<path d="M204,174 Q224,158 242,172 M308,174 Q288,158 270,172" fill="none" stroke="{c2}" stroke-width="10" stroke-linecap="round"/>',
            *cute_eyes(228, 284, 206, r=12.5, iris="#3b1d12", blush=c3),
            # Cute pink triangular nose & bunny mouth
            f'<polygon points="248,224 264,224 256,234" fill="{c3}" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            f'<path d="M242,240 Q250,248 256,240 Q262,248 270,240" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 428:  # Lopunny: graceful tall bunny with huge sweeping drooping fluffy ears, brow crests, wrist cuffs & hip fluff
        s += [
            # Huge iconic sweeping Lopunny ears arching from head down past waist with enormous fluffy puffs!
            f'<path d="M220,126 C144,104 98,178 112,262 C118,296 140,318 156,304 C168,286 156,226 178,178 C192,152 212,144 226,144 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M292,126 C368,104 414,178 400,262 C394,296 372,318 356,304 C344,286 356,226 334,178 C320,152 300,144 286,144 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Enormous cream (or shiny pink!) cotton puffs at bottom of both ears
            f'<path d="M98,274 C76,288 80,322 104,330 C98,354 128,370 150,352 C174,358 188,332 174,312 C186,290 162,266 140,276 C126,262 104,264 98,274 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M414,274 C436,288 432,322 408,330 C414,354 384,370 362,352 C338,358 324,332 338,312 C326,290 350,266 372,276 C386,262 408,264 414,274 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Round fluffy tail
            f'<circle cx="312" cy="340" r="22" fill="{c2}" stroke="{S}" stroke-width="6.5"/>',
            # Athletic legs & pointed feet with ankle puffs
            f'<path d="M234,322 C216,350 210,384 222,414 L244,414 C244,386 248,356 254,330 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M278,322 C296,350 302,384 290,414 L268,414 C268,386 264,356 258,330 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<ellipse cx="228" cy="396" rx="22" ry="14" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            f'<ellipse cx="284" cy="396" rx="22" ry="14" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            # Slender hourglass torso & chest fluff
            f'<path d="M230,214 C226,248 234,272 224,306 C220,328 240,342 256,342 C272,342 292,328 288,306 C278,272 286,248 282,214 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_shadow("M282,226 C288,266 290,316 264,338 C278,324 282,286 276,232 Z", 0.18),
            # Graceful arms posed on hips with fluffy wrist cuffs
            f'<path d="M232,228 C196,242 186,278 214,298" fill="none" stroke="{S}" stroke-width="18" stroke-linecap="round"/>',
            f'<path d="M232,228 C196,242 186,278 214,298" fill="none" stroke="{c1}" stroke-width="8" stroke-linecap="round"/>',
            f'<path d="M280,228 C316,242 326,278 298,298" fill="none" stroke="{S}" stroke-width="18" stroke-linecap="round"/>',
            f'<path d="M280,228 C316,242 326,278 298,298" fill="none" stroke="{c1}" stroke-width="8" stroke-linecap="round"/>',
            f'<circle cx="212" cy="296" r="16" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="300" cy="296" r="16" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            # Graceful head with iconic fluffy curved eyebrow crests
            f'<ellipse cx="256" cy="166" rx="48" ry="44" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            cel_highlight(240, 144, 16, 8, -22, 0.26),
            f'<path d="M214,132 C200,112 222,94 242,114 C250,122 254,132 256,138 C258,132 262,122 270,114 C290,94 312,112 298,132 C286,144 268,144 256,142 C244,144 226,144 214,132 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Confident expressive red eyes & cute pink nose
            *fierce_eyes(234, 278, 170, w=24, h=16, iris=eye, sclera="#ffffff"),
            f'<polygon points="250,186 262,186 256,194" fill="{c3}" stroke="{S}" stroke-width="3.5" stroke-linejoin="round"/>',
            f'<path d="M244,198 Q256,206 268,198" fill="none" stroke="{S}" stroke-width="4" stroke-linecap="round"/>',
        ]
        return s

    if dex == 429:  # Mismagius: spectral witch with huge crooked witch hat, billowing tattered cloak, 3 ruby pearls & sly eyes
        s += [
            # Flowing ragged ghostly cloak billowing out into 4 curving ribbon tails
            f'<path d="M188,248 C144,274 102,320 96,386 C132,374 156,386 174,412 C202,386 226,404 256,420 C286,404 310,386 338,412 C356,386 380,374 416,386 C410,320 368,274 324,248 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Luminous inner hem highlights along cloak tips
            f'<path d="M112,376 Q148,364 172,398 M398,376 Q364,364 340,398 M224,394 Q256,412 288,394" fill="none" stroke="{c3}" stroke-width="7" stroke-linecap="round" opacity="0.72"/>',
            cel_shadow("M322,256 C362,286 392,332 406,380 C366,368 338,386 318,398 C340,350 338,296 314,258 Z", 0.22),
            # Mystical neck/head peeking under hat brim
            f'<ellipse cx="256" cy="230" rx="54" ry="44" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            # Iconic 3 glowing oval gems around Mismagius's collar!
            f'<ellipse cx="212" cy="284" rx="16" ry="12" transform="rotate(24 212 284)" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="256" cy="296" rx="19" ry="14" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            f'<ellipse cx="300" cy="284" rx="16" ry="12" transform="rotate(-24 300 284)" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="250" cy="291" r="4.5" fill="#ffffff" opacity="0.8"/>',
            f'<circle cx="208" cy="280" r="3.5" fill="#ffffff" opacity="0.8"/>',
            f'<circle cx="296" cy="280" r="3.5" fill="#ffffff" opacity="0.8"/>',
            # Iconic enormous wide-brimmed witch hat with pink/yellow underside!
            f'<path d="M84,218 C126,184 190,176 256,176 C322,176 386,184 428,218 C392,248 334,254 256,244 C178,254 120,248 84,218 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M98,212 C142,174 196,162 256,162 C316,162 370,174 414,212 C376,222 326,214 256,210 C186,214 136,222 98,212 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Crooked pointed witch hat spire curling playfully to the right
            f'<path d="M180,180 C186,118 228,74 302,68 C334,66 364,86 376,108 C346,96 318,108 310,126 C324,142 330,164 332,182 Q256,198 180,180 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M186,170 Q256,188 326,170" fill="none" stroke="{c2}" stroke-width="9" stroke-linecap="round"/>',
            cel_highlight(236, 118, 28, 12, -32, 0.25),
            # Sly glowing witch eyes & mischievous wavy smile
            *fierce_eyes(230, 282, 232, w=26, h=16, iris="#dc2626", sclera=eye),
            f'<path d="M232,256 Q244,264 256,256 Q268,264 280,256" fill="none" stroke="{c2}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 430:  # Honchkrow: imperious mob-boss crow with huge fedora crest, dramatic cape wings, fluffy white cravat & crimson tail
        s += [
            # Crimson-tipped broom tail feathers flaring behind
            f'<path d="M226,356 L192,418 L234,404 L256,426 L278,404 L320,418 L286,356 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M234,352 L222,384 L256,374 L290,384 L278,352 Z" fill="{c1}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            # Dramatic sweeping mob-cape wings spread wide with crimson undersides
            f'<path d="M196,244 C122,226 68,264 78,332 C104,322 122,334 136,356 C158,340 176,348 198,332 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M316,244 C390,226 444,264 434,332 C408,322 390,334 376,356 C354,340 336,348 314,332 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M104,316 Q142,306 184,326 M408,316 Q370,306 328,326" fill="none" stroke="{c3}" stroke-width="8" stroke-linecap="round"/>',
            # Sturdy golden bird talons
            f'<path d="M222,374 L208,410 M222,374 L228,414 M290,374 L284,414 M290,374 L304,410" stroke="{S}" stroke-width="12" stroke-linecap="round"/>',
            f'<path d="M222,374 L208,410 M222,374 L228,414 M290,374 L284,414 M290,374 L304,410" stroke="{eye}" stroke-width="5.5" stroke-linecap="round"/>',
            # Broad authoritative avian torso
            f'<path d="M186,232 C176,296 196,368 256,376 C316,368 336,296 326,232 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_shadow("M320,248 C332,304 310,360 256,372 C292,360 310,314 312,254 Z", 0.22),
            # Iconic puffy white gentleman's ruffled chest cravat/beard!
            f'<path d="M202,248 C184,274 198,310 222,314 C220,334 244,346 256,336 C268,346 292,334 290,314 C314,310 328,274 310,248 C294,260 276,262 256,262 C236,262 218,260 202,248 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M222,286 Q238,302 256,292 Q274,302 290,286" fill="none" stroke="{S}" stroke-width="4" opacity="0.32" stroke-linecap="round"/>',
            # Head & enormous signature wide-brimmed gangster fedora crest!
            f'<ellipse cx="256" cy="202" rx="54" ry="48" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M74,178 C120,142 184,132 256,132 C328,132 392,142 438,178 C396,204 334,196 256,192 C178,196 116,204 74,178 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M182,146 C192,96 226,78 256,92 C286,78 320,96 330,146 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Crimson hat band & rear plume accent
            f'<path d="M180,144 Q256,160 332,144 L336,162 Q256,178 176,162 Z" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            cel_highlight(236, 110, 26, 10, -18, 0.25),
            # Sharp bossy eyes & curved golden hooked beak
            *fierce_eyes(228, 284, 206, w=26, h=15, iris="#dc2626", sclera="#ffffff"),
            f'<path d="M236,220 Q256,208 276,220 L264,252 Q256,260 248,252 Z" fill="{eye}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M242,232 Q256,240 270,232" fill="none" stroke="{S}" stroke-width="4" stroke-linecap="round"/>',
        ]
        return s

    if dex == 431:  # Glameow: sassy feline with scalloped notched ears, corkscrew spring tail & white tufted tip
        s += [
            # Iconic coiled corkscrew spring tail rising high behind right side!
            f'<path d="M300,352 C370,348 394,298 358,278 C332,266 322,296 350,298 C388,300 406,242 364,224 C338,214 332,242 356,242 C394,242 414,186 376,158" fill="none" stroke="{S}" stroke-width="24" stroke-linecap="round"/>',
            f'<path d="M300,352 C370,348 394,298 358,278 C332,266 322,296 350,298 C388,300 406,242 364,224 C338,214 332,242 356,242 C394,242 414,186 376,158" fill="none" stroke="{c1}" stroke-width="11" stroke-linecap="round"/>',
            # Fluffy white tuft at tip of spring tail
            f'<path d="M358,154 C350,132 372,116 388,132 C406,126 416,148 398,162 C392,174 368,172 358,154 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Poised seated feline body & hind haunch
            f'<path d="M188,266 C168,314 176,374 216,392 L292,392 C320,374 322,318 296,266 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_shadow("M292,276 C318,318 316,372 282,390 C300,368 304,322 286,280 Z", 0.18),
            # Fluffy white chest ruff & dainty white paws
            f'<path d="M214,274 Q244,308 274,274 Q264,316 244,326 Q224,316 214,274 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<path d="M210,336 L204,398 L234,398 L236,342 M258,342 L260,398 L290,398 L282,336" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<ellipse cx="218" cy="400" rx="20" ry="12" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="274" cy="400" rx="20" ry="12" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            # Iconic scalloped crescent-notched Glameow ears!
            f'<path d="M184,186 L156,112 L192,126 L204,106 L228,154 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M304,186 L332,112 L296,126 L284,106 L260,154 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="184,166 170,126 212,150" fill="{c3}" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            f'<polygon points="304,166 318,126 276,150" fill="{c3}" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            # Sassy cat head with white muzzle & forehead tuft
            f'<ellipse cx="244" cy="204" rx="68" ry="56" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M184,218 C196,248 220,260 244,260 C268,260 292,248 304,218 Q274,230 244,220 Q214,230 184,218 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            cel_highlight(218, 170, 22, 10, -24, 0.25),
            # Haughty half-lidded golden cat eyes & pink nose
            *fierce_eyes(214, 274, 202, w=30, h=17, iris="#1e293b", sclera=eye),
            f'<polygon points="237,220 251,220 244,229" fill="{c3}" stroke="{S}" stroke-width="3.5" stroke-linejoin="round"/>',
            f'<path d="M230,234 Q238,242 244,234 Q250,242 258,234" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 432:  # Purugly: super-plump bossy tabby cat with twin-forked striped tail cinching its belly & feathery cheek whiskers
        s += [
            # Twin-forked lavender/indigo striped tail sweeping up from behind & cinching the waist!
            f'<path d="M352,298 C406,274 426,214 396,174 C382,156 356,168 364,192" fill="none" stroke="{S}" stroke-width="26" stroke-linecap="round"/>',
            f'<path d="M352,298 C406,274 426,214 396,174 C382,156 356,168 364,192" fill="none" stroke="{c1}" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M396,174 L424,144 M396,174 L374,136" stroke="{S}" stroke-width="18" stroke-linecap="round"/>',
            f'<path d="M396,174 L424,144 M396,174 L374,136" stroke="{c3}" stroke-width="9" stroke-linecap="round"/>',
            # Chunky wide tabby body with huge puffy light belly!
            f'<path d="M126,278 C118,214 166,180 256,180 C346,180 394,214 386,278 C394,352 344,394 256,394 C168,394 118,352 126,278 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="306" rx="108" ry="80" fill="{c2}" stroke="{S}" stroke-width="6.5"/>',
            cel_shadow("M376,258 C386,326 346,382 264,392 C318,376 354,334 366,262 Z", 0.18),
            # Signature cinched tail-belt wrapping tightly around Purugly's waist!
            f'<path d="M140,318 Q256,356 372,318" fill="none" stroke="{S}" stroke-width="24" stroke-linecap="round"/>',
            f'<path d="M140,318 Q256,356 372,318" fill="none" stroke="{c1}" stroke-width="13" stroke-linecap="round"/>',
            f'<path d="M196,332 L212,336 M246,338 L266,338 M300,336 L316,332" stroke="{c3}" stroke-width="10" stroke-linecap="round"/>',
            # Chunky seated white paws
            f'<ellipse cx="188" cy="390" rx="34" ry="20" fill="{c2}" stroke="{S}" stroke-width="7.5"/>',
            f'<ellipse cx="324" cy="390" rx="34" ry="20" fill="{c2}" stroke="{S}" stroke-width="7.5"/>',
            # Big tufted scalloped cat ears
            f'<path d="M174,174 L148,104 L188,122 L204,100 L226,146 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M338,174 L364,104 L324,122 L308,100 L286,146 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="178,158 164,120 208,144" fill="{c3}" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            f'<polygon points="334,158 348,120 304,144" fill="{c3}" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            # Broad smug cat head + huge spiky feathery cheek whiskers jutting wide!
            f'<polygon points="168,214 96,194 128,224 100,248 176,244" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<polygon points="344,214 416,194 384,224 412,248 336,244" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="196" rx="82" ry="60" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M198,214 Q256,244 314,214 C306,244 282,256 256,256 C230,256 206,244 198,214 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            cel_highlight(224, 158, 28, 12, -20, 0.24),
            # Grumpy confident golden cat eyes + upturned snout
            *fierce_eyes(222, 290, 194, w=34, h=19, iris="#1e293b", sclera=eye),
            f'<polygon points="248,212 264,212 256,222" fill="#f472b6" stroke="{S}" stroke-width="3.5" stroke-linejoin="round"/>',
            f'<path d="M236,232 Q256,224 276,232" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 433:  # Chingling: joyful golden jingle-bell with wide red/orange striped fluttering ribbon & open chiming mouth
        s += [
            # Bell hanging loop ring at very top
            f'<circle cx="256" cy="128" r="24" fill="none" stroke="{S}" stroke-width="18"/>',
            f'<circle cx="256" cy="128" r="24" fill="none" stroke="{c1}" stroke-width="8"/>',
            # Iconic wide fluttering festive striped ribbon extending far left & right!
            f'<path d="M242,158 C196,118 118,128 84,186 C112,200 132,192 146,174 C174,192 214,194 246,176 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M270,158 C316,118 394,128 428,186 C400,200 380,192 366,174 C338,192 298,194 266,176 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Crisp white horizontal stripes across the fluttering ribbon!
            f'<path d="M126,154 L148,176 M166,144 L184,180 M204,148 L216,182" stroke="{c3}" stroke-width="10" stroke-linecap="round"/>',
            f'<path d="M386,154 L364,176 M346,144 L328,180 M308,148 L296,182" stroke="{c3}" stroke-width="10" stroke-linecap="round"/>',
            # Cute little golden stubby feet kicking playfully
            f'<ellipse cx="212" cy="374" rx="28" ry="20" transform="rotate(-18 212 374)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="300" cy="374" rx="28" ry="20" transform="rotate(18 300 374)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            # Cute stubby golden arms raised happily
            f'<ellipse cx="164" cy="286" rx="24" ry="18" transform="rotate(-24 164 286)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="348" cy="286" rx="24" ry="18" transform="rotate(24 348 286)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            # Round gleaming golden jingle-bell body
            f'<circle cx="256" cy="264" r="94" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            # Ribbon bow knot sitting right atop the bell
            f'<ellipse cx="256" cy="168" rx="28" ry="18" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            cel_highlight(214, 212, 32, 16, -32, 0.34),
            cel_shadow("M344,244 C350,304 312,354 256,356 C296,342 328,306 336,246 Z", 0.18),
            # Happy curved smiling eyes (classic Chingling joy!)
            f'<path d="M198,236 Q216,216 234,236 M278,236 Q296,216 314,236" fill="none" stroke="{eye}" stroke-width="8" stroke-linecap="round"/>',
            # Big cheerful open bell-mouth showing the inner red mouth & white bell-clapper sphere!
            f'<path d="M204,274 Q256,262 308,274 C308,324 284,344 256,344 C228,344 204,324 204,274 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="316" r="22" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            cel_highlight(250, 310, 7, 5, -20, 0.40),
        ]
        return s

    if dex == 434:  # Stunky: stocky purple/crimson skunk with enormous arching cream-striped plume tail & cheeky fluffy muzzle
        s += [
            # Enormous signature arching skunk plume tail sweeping high over its back!
            f'<path d="M292,282 C374,254 418,176 378,118 C346,74 268,78 232,126 C262,124 294,144 304,174 C312,202 292,238 272,256 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M366,136 C334,100 282,100 248,128 C286,124 324,142 332,184 C338,216 318,246 296,264 C350,244 392,186 366,136 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Sturdy skunk legs with tiny dark claws
            f'<path d="M174,346 L166,400 L204,400 L208,350 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M294,346 L298,400 L336,400 L332,350 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M216,356 L214,404 L246,404 L246,358 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M262,356 L262,404 L292,404 L290,358 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Plump quadruped body with bold cream back stripe
            f'<path d="M150,278 C154,230 202,212 268,218 C328,224 358,264 352,316 C346,362 304,376 248,374 C186,372 146,336 150,278 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M206,220 C248,214 294,224 328,252 C294,256 246,254 206,244 Z" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            cel_shadow("M346,274 C354,328 324,368 264,372 C304,360 332,328 338,278 Z", 0.20),
            # Triangular rounded ears
            f'<path d="M148,194 L132,134 L182,162 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M232,174 L256,128 L268,182 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="150,180 142,148 172,166" fill="{c3}"/>',
            f'<polygon points="240,168 254,142 260,174" fill="{c3}"/>',
            # Round head with cream forehead blaze & iconic puffed cheek muzzle!
            f'<circle cx="198" cy="232" r="64" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M190,170 Q206,192 198,218 Q186,194 190,170 Z" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            cel_highlight(172, 198, 20, 10, -28, 0.24),
            # Cheeky puffed twin-lobe cream muzzle
            f'<path d="M148,254 C144,232 174,224 192,240 C210,224 242,232 238,254 C236,278 212,288 192,276 C172,288 150,278 148,254 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<ellipse cx="192" cy="244" rx="8" ry="6" fill="#f472b6" stroke="{S}" stroke-width="3.5"/>',
            # Mischievous half-lidded amber eyes
            *fierce_eyes(168, 224, 222, w=26, h=16, iris=eye, sclera="#fef9c3"),
        ]
        return s

    if dex == 435:  # Skuntank: swaggering boss skunk with MASSIVE pompadour tail crest arching completely over its head!
        s += [
            # Iconic colossal pompadour tail arching from rear all the way over the top of Skuntank's head!
            f'<path d="M324,302 C412,262 426,154 364,96 C306,46 190,56 140,118 C114,150 132,188 168,180 C186,152 224,142 266,150 C316,160 338,212 310,264 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Bold wide cream pompadour center stripe sweeping across the entire tail crest!
            f'<path d="M364,132 C320,84 224,84 166,128 C196,122 246,124 288,142 C332,162 350,214 334,264 C384,232 396,166 364,132 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            cel_highlight(264, 96, 38, 13, -12, 0.25),
            # Sturdy clawed legs
            f'<path d="M164,344 L152,406 L196,406 L204,352 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M300,344 L306,406 L350,406 L342,352 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M152,406 L142,414 M168,406 L166,416 M336,406 L340,416 M350,406 L360,414" stroke="{c2}" stroke-width="6" stroke-linecap="round"/>',
            # Broad swaggering torso + fluffy cream chest/belly
            f'<path d="M148,266 C152,216 206,204 266,214 C332,226 364,268 354,326 C344,372 296,384 246,380 C186,376 144,332 148,266 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M166,294 C198,278 242,282 268,306 C264,346 232,374 188,368 C164,354 156,326 166,294 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            cel_shadow("M348,274 C358,330 326,374 264,380 C306,366 334,332 340,280 Z", 0.20),
            # Sharp tufted ears peeking under tail crest
            f'<polygon points="148,208 118,162 178,184" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="248,202 276,162 278,216" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Broad intimidating head + cream jaw/cheek ruff
            f'<ellipse cx="206" cy="242" rx="68" ry="56" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M150,256 C164,284 188,296 212,294 C236,292 258,280 264,254 Q236,268 208,260 Q178,268 150,256 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Fierce smug golden eyes & dark nose
            *fierce_eyes(178, 234, 234, w=30, h=18, iris="#dc2626", sclera=eye),
            f'<polygon points="198,252 214,252 206,262" fill="{c3}" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            f'<path d="M184,274 Q206,284 228,274" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 436:  # Bronzor: ancient metallic bronze mirror disc with 6 rim spheres, engraved tree/mandala runes & glowing golden eyes
        s += [
            # 6 iconic metallic spheres protruding around perimeter of the bronze mirror!
            f'<circle cx="256" cy="106" r="24" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="414" r="24" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="122" cy="182" r="24" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="390" cy="182" r="24" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="122" cy="338" r="24" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="390" cy="338" r="24" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            # Outer sculpted bronze mirror disc
            f'<circle cx="256" cy="260" r="144" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="260" r="118" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="256" cy="260" r="96" fill="{c1}" stroke="{S}" stroke-width="6"/>',
            # Engraved ancient bronze mirror geometric cross, curved leaf-arcs & central boss diamond
            f'<path d="M256,142 L256,214 M256,306 L256,378" stroke="{c3}" stroke-width="9" stroke-linecap="round"/>',
            f'<path d="M138,260 L180,260 M332,260 L374,260" stroke="{c3}" stroke-width="9" stroke-linecap="round"/>',
            f'<path d="M188,194 Q222,164 256,164 Q290,164 324,194" fill="none" stroke="{c3}" stroke-width="7.5" stroke-linecap="round"/>',
            f'<path d="M188,326 Q222,356 256,356 Q290,356 324,326" fill="none" stroke="{c3}" stroke-width="7.5" stroke-linecap="round"/>',
            f'<polygon points="256,190 296,260 256,330 216,260" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="256,228 278,260 256,292 234,260" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="260" r="10" fill="{c3}"/>',
            # Metallic cel sheen & ambient crescent shadow
            cel_highlight(198, 196, 44, 18, -36, 0.30),
            cel_shadow("M388,236 C398,322 338,398 256,402 C314,388 366,330 378,242 Z", 0.20),
            # Iconic glowing golden ancient eyes flanking the central boss!
            f'<ellipse cx="196" cy="260" rx="22" ry="20" fill="{eye}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="316" cy="260" rx="22" ry="20" fill="{eye}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="196" cy="260" r="9" fill="{c3}"/>',
            f'<circle cx="316" cy="260" r="9" fill="{c3}"/>',
            f'<circle cx="191" cy="254" r="4" fill="#ffffff"/>',
            f'<circle cx="311" cy="254" r="4" fill="#ffffff"/>',
        ]
        return s

    if dex == 437:  # Bronzong: floating ancient temple bell with arched yoke crown, broad floating paddle-arms, runes & glowing red eyes
        s += [
            # Dark hollow bell underside opening
            f'<ellipse cx="256" cy="390" rx="108" ry="28" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            # Two broad floating rectangular ancient bronze paddle-arms angled outward!
            f'<path d="M168,236 L80,196 L64,254 L154,286 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M344,236 L432,196 L448,254 L358,286 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M94,218 L142,242 M86,244 L134,264 M418,218 L370,242 M426,244 L378,264" stroke="{c2}" stroke-width="7" stroke-linecap="round"/>',
            # Iconic arched temple-bell hanging yoke handle on top with twin horned finials
            f'<path d="M188,162 C188,82 324,82 324,162 L292,162 C292,114 220,114 220,162 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="184,126 154,96 206,106" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="328,126 358,96 306,106" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Main imposing flared bronze temple bell body
            f'<path d="M174,166 C172,146 210,136 256,136 C302,136 340,146 338,166 L366,382 Q256,414 146,382 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_highlight(208, 214, 24, 52, -8, 0.24),
            cel_shadow("M332,166 L360,378 Q314,398 272,400 C306,374 328,284 324,168 Z", 0.22),
            # Ancient geometric bronze collar & horizontal totem rune bands
            f'<path d="M168,184 Q256,202 344,184 M156,334 Q256,358 356,334" fill="none" stroke="{c2}" stroke-width="11" stroke-linecap="round"/>',
            f'<path d="M176,360 L204,344 L230,366 L256,346 L282,366 L308,344 L336,360" fill="none" stroke="{c2}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>',
            # Glowing crimson-red rectangular temple eyes + dark toothy cutout mouth!
            f'<rect x="190" y="218" width="44" height="28" rx="6" fill="{eye}" stroke="{S}" stroke-width="6"/>',
            f'<rect x="278" y="218" width="44" height="28" rx="6" fill="{eye}" stroke="{S}" stroke-width="6"/>',
            f'<rect x="206" y="226" width="12" height="12" rx="3" fill="#fef08a"/>',
            f'<rect x="294" y="226" width="12" height="12" rx="3" fill="#fef08a"/>',
            f'<path d="M202,272 L310,272 L302,316 L278,304 L256,318 L234,304 L210,316 Z" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 438:  # Bonsly: adorable walking bonsai pot with 3 glossy green (or magenta!) head-spheres & cute watery eyes
        s += [
            # Three iconic glossy spheres sprouting from a branch stem on top of head!
            f'<path d="M256,196 L256,136 M256,162 L214,132 M256,162 L298,132" stroke="{S}" stroke-width="18" stroke-linecap="round"/>',
            f'<path d="M256,196 L256,136 M256,162 L214,132 M256,162 L298,132" stroke="{c1}" stroke-width="8" stroke-linecap="round"/>',
            f'<circle cx="204" cy="126" r="34" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="308" cy="126" r="34" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="96" r="38" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            cel_highlight(194, 114, 12, 7, -28, 0.34),
            cel_highlight(244, 82, 14, 8, -28, 0.34),
            cel_highlight(298, 114, 12, 7, -28, 0.34),
            # Stubby little bonsai feet
            f'<path d="M214,368 L206,410 L238,410 L242,370 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M270,370 L274,410 L306,410 L298,368 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Rounded bonsai-pot body + flared pot rim around waist!
            f'<path d="M188,290 C176,344 202,384 256,384 C310,384 336,344 324,290 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Signature scalloped flower-pot rim collar + yellow ring!
            f'<path d="M174,284 Q256,304 338,284 L330,308 Q256,326 182,308 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M192,272 Q256,290 320,272 L316,288 Q256,306 196,288 Z" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Cute yellow belly spot
            f'<circle cx="256" cy="348" r="14" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            # Rounded upper head-trunk
            f'<path d="M198,274 C194,218 216,184 256,184 C296,184 318,218 314,274 Q256,290 198,274 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(224, 206, 18, 10, -24, 0.25),
            cel_shadow("M306,204 C318,236 318,266 306,278 C306,254 304,226 298,204 Z", 0.18),
            # Expressive big eyes + signature glistening Bonsly tear-drop shine!
            *cute_eyes(228, 284, 236, r=12.5, iris=eye),
            f'<path d="M208,256 Q202,268 208,272 Q214,268 208,256 Z" fill="#7dd3fc" stroke="{S}" stroke-width="3"/>',
            f'<path d="M244,258 Q256,266 268,258" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 439:  # Mime Jr.: playful baby mime-jester with floppy pointed cap + pom-pom, ruffled collar & bright clown nose
        s += [
            # Iconic floppy pointed jester hat curving dramatically down to the right with white pom-pom!
            f'<path d="M198,176 C204,104 268,72 342,96 C382,110 402,152 384,186 C364,174 342,158 320,164 C308,144 276,138 252,158 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(264, 108, 26, 10, -14, 0.25),
            f'<circle cx="388" cy="192" r="22" fill="#f8fafc" stroke="{S}" stroke-width="7.5"/>',
            # Cute waving pink arms
            f'<path d="M206,288 C166,268 144,244 134,218" fill="none" stroke="{S}" stroke-width="19" stroke-linecap="round"/>',
            f'<path d="M206,288 C166,268 144,244 134,218" fill="none" stroke="{c1}" stroke-width="9" stroke-linecap="round"/>',
            f'<path d="M306,288 C346,268 368,244 378,218" fill="none" stroke="{S}" stroke-width="19" stroke-linecap="round"/>',
            f'<path d="M306,288 C346,268 368,244 378,218" fill="none" stroke="{c1}" stroke-width="9" stroke-linecap="round"/>',
            f'<circle cx="132" cy="214" r="14" fill="{c1}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="380" cy="214" r="14" fill="{c1}" stroke="{S}" stroke-width="6"/>',
            # Stubby little pink legs & shoes
            f'<ellipse cx="222" cy="396" rx="24" ry="16" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            f'<ellipse cx="290" cy="396" rx="24" ry="16" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            # Puffy jester shorts/body in blue (or shiny emerald-green!) + red/magenta button
            f'<path d="M196,292 C182,340 202,386 256,386 C310,386 330,340 316,292 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_shadow("M312,298 C326,342 304,380 256,384 C288,374 306,342 306,298 Z", 0.20),
            f'<circle cx="256" cy="336" r="16" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            # Festive white scalloped clown ruffle collar
            f'<path d="M188,284 Q206,312 224,292 Q240,316 256,296 Q272,316 288,292 Q306,312 324,284 Q256,272 188,284 Z" fill="#f8fafc" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Round cheerful pastel-pink head + brim of jester cap
            f'<circle cx="256" cy="214" r="64" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M190,192 C202,150 232,144 256,144 C280,144 310,150 322,192 Q256,166 190,192 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            cel_highlight(228, 192, 18, 9, -24, 0.25),
            *cute_eyes(228, 284, 212, r=12, iris=eye),
            # Iconic bright round red (or shiny magenta!) clown nose & big grin
            f'<circle cx="256" cy="232" r="14" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="252" cy="228" r="4" fill="#ffffff" opacity="0.8"/>',
            f'<path d="M234,252 Q256,266 278,252" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 440:  # Happiny: chubby joyful pink baby Pokémon with top ponytail ribbon & front pouch cradling a shiny white egg-stone!
        s += [
            # Iconic curled ponytail tuft tied with a ribbon band on top of head!
            f'<path d="M256,154 C246,112 276,82 308,100 C328,112 326,144 300,148 C286,150 278,136 286,126 C294,116 306,122 302,132" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<rect x="240" y="138" width="32" height="16" rx="8" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            # Cute stubby pink legs peeking underneath
            f'<ellipse cx="212" cy="392" rx="28" ry="18" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="300" cy="392" rx="28" ry="18" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            # Chubby oval pink body/head silhouette
            f'<path d="M148,274 C148,188 194,148 256,148 C318,148 364,188 364,274 C364,348 320,392 256,392 C192,392 148,348 148,274 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_highlight(206, 196, 30, 15, -28, 0.28),
            cel_shadow("M356,256 C364,328 324,386 256,390 C302,376 338,334 348,260 Z", 0.16),
            # Deep rose (or shiny mauve) diaper/pants lower wrap with scalloped top
            f'<path d="M150,294 Q202,318 256,306 Q310,318 362,294 C358,354 316,392 256,392 C196,392 154,354 150,294 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Iconic gleaming white oval "egg" stone tucked proudly in Happiny's front pouch!
            f'<ellipse cx="256" cy="316" rx="34" ry="42" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            cel_highlight(244, 298, 12, 16, -20, 0.45),
            # Front pouch lip cradling the white oval stone
            f'<path d="M204,322 Q256,356 308,322 C304,368 282,386 256,386 C230,386 208,368 204,322 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M210,326 Q256,354 302,326" fill="none" stroke="{c3}" stroke-width="6" stroke-linecap="round"/>',
            # Stubby joyful arms hugging toward the egg
            f'<path d="M158,272 C132,286 138,318 170,318 C186,318 196,306 198,296" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linecap="round"/>',
            f'<path d="M354,272 C380,286 374,318 342,318 C326,318 316,306 314,296" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linecap="round"/>',
            # Joyful round eyes + rosy cheeks + delighted open smile
            *cute_eyes(214, 298, 224, r=12.5, iris=eye, blush=c2),
            f'<path d="M236,246 Q256,268 276,246 Z" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 479:  # Rotom: electric plasma ghost bulb with tall lightning-rod spire, jagged cyan/tangerine bolt-arms & manic grin
        s += [
            # Outer electric plasma halo glowing around Rotom's entire silhouette!
            f'<path d="M256,54 L274,148 C332,166 360,218 354,276 C348,334 306,382 256,412 C206,382 164,334 158,276 C152,218 180,166 238,148 Z" fill="{c2}" opacity="0.34"/>',
            # Iconic wide crackling zig-zag thunderbolt plasma arms flaring dramatically left & right!
            f'<polygon points="184,254 114,218 134,174 66,222 104,264 78,308 158,284 188,286" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="328,254 398,218 378,174 446,222 408,264 434,308 354,284 324,286" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Inner bright electric bolt veins inside arms
            f'<polyline points="172,266 116,232 90,224 112,262 96,292" fill="none" stroke="#ffffff" stroke-width="4.5" opacity="0.72" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<polyline points="340,266 396,232 422,224 400,262 416,292" fill="none" stroke="#ffffff" stroke-width="4.5" opacity="0.72" stroke-linecap="round" stroke-linejoin="round"/>',
            # Secondary translucent electric sheath hugging the plasma core
            f'<path d="M256,74 L274,160 C322,176 344,224 338,278 C332,326 296,368 256,392 C216,368 180,326 174,278 C168,224 190,176 238,160 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Vibrant orange (or shiny crimson-red!) teardrop/lightbulb plasma core body + tall lightning spire!
            f'<path d="M256,102 L268,178 C306,192 322,232 318,276 C312,318 286,352 256,368 C226,352 200,318 194,276 C190,232 206,192 244,178 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            cel_highlight(224, 214, 18, 26, -18, 0.32),
            cel_shadow("M312,246 C320,302 292,348 256,364 C284,344 302,304 304,250 Z", 0.18),
            # Electric plasma waist ring belt
            f'<path d="M192,304 Q256,326 320,304" fill="none" stroke="{c2}" stroke-width="10" stroke-linecap="round"/>',
            # Iconic wide manic horizontal white eyes with electric blue pupils & notched brow!
            f'<path d="M194,242 C202,216 238,216 248,242 C238,266 202,266 194,242 Z" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M264,242 C274,216 310,216 318,242 C310,266 274,266 264,242 Z" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<circle cx="226" cy="242" r="10.5" fill="{eye}"/>',
            f'<circle cx="286" cy="242" r="10.5" fill="{eye}"/>',
            f'<circle cx="222" cy="238" r="4" fill="#ffffff"/>',
            f'<circle cx="282" cy="238" r="4" fill="#ffffff"/>',
            # Mischievous jagged grin
            f'<path d="M226,282 Q256,304 286,282" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
        ]
        return s

    if dex == 480:  # Uxie: floating Lake Guardian of Knowledge with golden helmet crest, serene closed eyes & twin ruby-tipped tails
        s += [
            # Twin graceful ribbon tails sweeping out and curling upward, each tipped with a crimson ruby gem!
            f'<path d="M236,348 C174,386 106,364 102,304 C100,268 128,256 144,274" fill="none" stroke="{S}" stroke-width="20" stroke-linecap="round"/>',
            f'<path d="M236,348 C174,386 106,364 102,304 C100,268 128,256 144,274" fill="none" stroke="{c1}" stroke-width="10" stroke-linecap="round"/>',
            f'<path d="M276,348 C338,386 406,364 410,304 C412,268 384,256 368,274" fill="none" stroke="{S}" stroke-width="20" stroke-linecap="round"/>',
            f'<path d="M276,348 C338,386 406,364 410,304 C412,268 384,256 368,274" fill="none" stroke="{c1}" stroke-width="10" stroke-linecap="round"/>',
            f'<ellipse cx="144" cy="276" rx="13" ry="16" transform="rotate(-24 144 276)" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="368" cy="276" rx="13" ry="16" transform="rotate(24 368 276)" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            # Petite slender floating pixie torso, arms & folded legs
            f'<path d="M232,268 C222,312 224,352 256,364 C288,352 290,312 280,268 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M228,282 C192,292 178,312 186,326 C198,332 218,318 232,304" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M284,282 C320,292 334,312 326,326 C314,332 294,318 280,304" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M238,354 L228,396 L248,394 L254,362 M274,354 L284,396 L264,394 L258,362" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Lower pale face peeking beneath Uxie's huge golden helmet crest
            f'<ellipse cx="256" cy="224" rx="54" ry="44" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            # Iconic enormous domed golden-yellow helmet crest flaring into curved wing-flanges!
            f'<path d="M126,208 C122,124 182,82 256,82 C330,82 390,124 386,208 C362,226 334,218 314,196 C292,174 220,174 198,196 C178,218 150,226 126,208 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M168,142 Q256,112 344,142" fill="none" stroke="{S}" stroke-width="4.5" opacity="0.24" stroke-linecap="round"/>',
            cel_highlight(218, 118, 36, 14, -18, 0.34),
            cel_shadow("M376,154 C390,186 382,212 356,216 C366,196 368,176 362,154 Z", 0.18),
            # Radiant crimson diamond ruby embedded in center of forehead!
            f'<polygon points="256,128 274,158 256,188 238,158" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="252,140 260,154 252,162 246,154" fill="#ffffff" opacity="0.65"/>',
            # Canonical serene peacefully CLOSED eyes & gentle calm smile!
            f'<path d="M214,224 Q230,238 244,224 M268,224 Q282,238 298,224" fill="none" stroke="{eye}" stroke-width="6.5" stroke-linecap="round"/>',
            f'<path d="M244,248 Q256,256 268,248" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 481:  # Mesprit: floating Lake Guardian of Emotion with 4 graceful pink/crimson head-plumes, golden eyes & twin ruby tails
        s += [
            # Twin ribbon tails sweeping dynamically outward & curling up with crimson gems
            f'<path d="M236,346 C170,382 108,358 106,296 C106,262 134,254 148,274" fill="none" stroke="{S}" stroke-width="20" stroke-linecap="round"/>',
            f'<path d="M236,346 C170,382 108,358 106,296 C106,262 134,254 148,274" fill="none" stroke="{c1}" stroke-width="10" stroke-linecap="round"/>',
            f'<path d="M276,346 C342,382 404,358 406,296 C406,262 378,254 364,274" fill="none" stroke="{S}" stroke-width="20" stroke-linecap="round"/>',
            f'<path d="M276,346 C342,382 404,358 406,296 C406,262 378,254 364,274" fill="none" stroke="{c1}" stroke-width="10" stroke-linecap="round"/>',
            f'<ellipse cx="148" cy="276" rx="13" ry="16" transform="rotate(-22 148 276)" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="364" cy="276" rx="13" ry="16" transform="rotate(22 364 276)" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            # Rear pair of Mesprit's 4 iconic draping pink/crimson head-plumes!
            f'<path d="M222,138 C164,126 112,174 114,242 C142,248 168,224 188,184 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M290,138 C348,126 400,174 398,242 C370,248 344,224 324,184 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Slender floating pixie torso, arms & poised fairy legs
            f'<path d="M232,264 C222,308 226,352 256,364 C286,352 290,308 280,264 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M228,278 C194,264 176,282 186,300 C200,310 218,304 232,296" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M284,278 C318,264 336,282 326,300 C312,310 294,304 280,296" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M238,354 L224,398 L244,394 L254,362 M274,354 L288,398 L268,394 L258,362" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Graceful oval face
            f'<ellipse cx="256" cy="212" rx="56" ry="48" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            # Front crown & sweeping twin upper pink/crimson hair-plumes!
            f'<path d="M188,196 C158,158 176,94 226,96 C242,98 250,112 256,124 C262,112 270,98 286,96 C336,94 354,158 324,196 C306,174 282,162 256,162 C230,162 206,174 188,196 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(218, 124, 24, 10, -24, 0.30),
            # Crimson oval gem in forehead
            f'<ellipse cx="256" cy="144" rx="15" ry="20" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="251" cy="138" r="4.5" fill="#ffffff" opacity="0.78"/>',
            # Bright expressive golden open eyes & sweet joyful smile
            *cute_eyes(228, 284, 212, r=12.5, iris=eye, sclera="#ffffff"),
            f'<path d="M242,238 Q256,248 270,238" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 482:  # Azelf: floating Lake Guardian of Willpower with sleek pointed blue star-cone crest, determined eyes & twin ruby tails
        s += [
            # Twin dynamic ribbon tails curving symmetrically upward with red ruby tips
            f'<path d="M236,346 C174,380 112,356 108,294 C106,258 134,250 150,270" fill="none" stroke="{S}" stroke-width="20" stroke-linecap="round"/>',
            f'<path d="M236,346 C174,380 112,356 108,294 C106,258 134,250 150,270" fill="none" stroke="{c1}" stroke-width="10" stroke-linecap="round"/>',
            f'<path d="M276,346 C338,380 400,356 404,294 C406,258 378,250 362,270" fill="none" stroke="{S}" stroke-width="20" stroke-linecap="round"/>',
            f'<path d="M276,346 C338,380 400,356 404,294 C406,258 378,250 362,270" fill="none" stroke="{c1}" stroke-width="10" stroke-linecap="round"/>',
            f'<ellipse cx="150" cy="272" rx="13" ry="16" transform="rotate(-22 150 272)" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="362" cy="272" rx="13" ry="16" transform="rotate(22 362 272)" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            # Slender floating fairy torso, poised arms & sleek legs
            f'<path d="M234,264 C224,308 228,352 256,364 C284,352 288,308 278,264 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M228,278 C192,284 176,304 186,320 C198,326 218,314 232,300" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M284,278 C320,284 336,304 326,320 C314,326 294,314 280,300" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M238,354 L228,398 L248,394 L254,362 M274,354 L284,398 L264,394 L258,362" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Face peeking beneath Azelf's sharp aerodynamic blue helmet crest
            f'<ellipse cx="256" cy="214" rx="54" ry="46" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            # Iconic sleek pointed cone & twin sweeping wing-fins of Azelf's blue crest!
            f'<path d="M256,66 L306,138 L402,164 L322,208 C298,176 280,168 256,168 C232,168 214,176 190,208 L110,164 L206,138 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(244, 118, 16, 22, -16, 0.30),
            cel_shadow("M256,66 L306,138 L402,164 L322,208 C306,184 294,166 278,154 Z", 0.16),
            # Crimson diamond willpower gem in forehead!
            f'<polygon points="256,118 272,146 256,174 240,146" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="252,130 259,144 252,152 246,144" fill="#ffffff" opacity="0.7"/>',
            # Determined focused golden eyes & confident smile
            *fierce_eyes(228, 284, 212, w=26, h=16, iris="#1e293b", sclera=eye),
            f'<path d="M244,238 Q256,246 268,238" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 483:  # DIALGA: EPIC Temporal Steel-Dragon with giant dorsal fan fin, swept head-crest, armored chestplate & radiant TIME DIAMOND!
        s += [
            # Colossal iconic flared fan-like dorsal fin & jagged temporal tail sweeping behind!
            f'<path d="M268,224 L374,108 L408,152 L348,222 L434,196 L422,256 L332,270 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M374,108 L398,144 L344,218 M434,196 L418,244 L334,262" fill="none" stroke="{c2}" stroke-width="7" stroke-linecap="round"/>',
            f'<path d="M356,314 L436,342 L416,374 L332,348 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Back armored dragon legs
            f'<path d="M300,322 L336,412 L380,412 L354,322 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M336,412 L322,422 M356,412 L352,424 M376,412 L386,422" stroke="{c2}" stroke-width="8" stroke-linecap="round"/>',
            f'<path d="M238,326 L248,410 L286,410 L282,326 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Muscular quadrupedal steel-dragon torso
            f'<path d="M168,260 C186,222 252,216 322,238 C364,252 378,298 354,342 C324,368 242,366 190,348 C164,332 156,294 168,260 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_shadow("M352,258 C372,296 356,342 308,358 C332,334 344,296 340,262 Z", 0.22),
            # Front armored pillar legs with steel shin plates & gleaming metallic claws
            f'<path d="M174,312 L148,414 L198,414 L216,326 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="164,334 198,334 190,394 156,394" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="146,414 134,426 160,420 164,428 182,420 198,426 196,412" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            # Glowing temporal cyan/mint energy stripes coursing across flank & neck!
            f'<path d="M242,276 L318,266 M252,302 L334,296 M246,328 L314,326" stroke="{c3}" stroke-width="8" stroke-linecap="round"/>',
            # Long powerful arched neck with metallic back-spines
            f'<path d="M174,264 C162,214 156,162 178,128 L224,142 C214,178 220,218 240,248 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M176,176 L216,176 M174,204 L218,204 M180,232 L226,232" stroke="{c3}" stroke-width="7" stroke-linecap="round"/>',
            # Iconic gleaming silver diamond-armored BREASTPLATE housing the radiant TIME DIAMOND!
            f'<polygon points="204,226 254,258 242,328 198,354 154,320 162,254" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="204,244 234,288 204,332 174,288" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<polygon points="204,258 220,288 204,316 188,288" fill="#ffffff" opacity="0.58"/>',
            # Regal dragon head with tall swept-back silver temporal crest & armored jaw-fins!
            f'<path d="M182,126 L268,64 L244,122 L288,108 L228,154 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M104,148 L156,112 L222,122 L226,166 L154,186 L108,172 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="102,150 154,114 212,124 198,144 138,148" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="168,174 224,166 238,196 190,192" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            cel_highlight(164, 126, 20, 7, -18, 0.34),
            # Fierce glowing crimson temporal dragon eye & fangs
            f'<polygon points="146,144 182,138 176,158 148,156" fill="{eye}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<circle cx="164" cy="148" r="4.5" fill="#fef08a"/>',
            f'<path d="M114,166 L158,170" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 484:  # PALKIA: EPIC Spatial Dragon with colossal shoulder-pearl pauldrons, angular spatial wings & magenta stripes!
        s += [
            # Sweeping angular spatial wing-plates flaring dramatically behind shoulders!
            f'<path d="M214,224 L94,136 L112,216 L76,244 L166,272 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M298,224 L418,136 L400,216 L436,244 L346,272 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M116,162 L182,226 M396,162 L330,226" stroke="{c2}" stroke-width="8" stroke-linecap="round"/>',
            # Thick powerful bipedal dragon tail sweeping behind lower right
            f'<path d="M292,354 C354,366 404,344 432,300 C406,374 358,408 286,396 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M332,374 L394,344" stroke="{c2}" stroke-width="7" stroke-linecap="round"/>',
            # Powerful armored bipedal thighs & clawed dragon legs
            f'<path d="M196,312 C164,332 162,386 178,418 L224,418 C222,388 228,354 242,332 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M316,312 C348,332 350,386 334,418 L288,418 C290,388 284,354 270,332 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M180,350 L216,362 M332,350 L296,362" stroke="{c2}" stroke-width="7" stroke-linecap="round"/>',
            f'<path d="M178,418 L166,426 M198,418 L196,428 M218,418 L224,426 M294,418 L288,426 M314,418 L316,428 M334,418 L346,426" stroke="{c3}" stroke-width="7" stroke-linecap="round"/>',
            # Armored pearl-white torso with slate under-plate & bold magenta spatial lines
            f'<path d="M204,218 C192,272 200,332 256,352 C312,332 320,272 308,218 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="222,248 290,248 278,338 234,338" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M214,234 L298,234 M228,274 L284,274 M234,304 L278,304" stroke="{c2}" stroke-width="7.5" stroke-linecap="round"/>',
            cel_shadow("M302,226 C316,276 306,326 266,346 C288,326 298,284 294,230 Z", 0.18),
            # Muscular arms with forearm crests & clawed spatial hands
            f'<path d="M174,236 C132,262 122,306 146,344 L178,334 C166,304 174,274 198,256 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M338,236 C380,262 390,306 366,344 L334,334 C346,304 338,274 314,256 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M138,340 L124,362 M154,344 L148,368 M170,338 L174,362 M374,340 L388,362 M358,344 L364,368 M342,338 L338,362" stroke="{c3}" stroke-width="7" stroke-linecap="round"/>',
            # ICONIC COLOSSAL SHOULDER PAULDRONS each inlaid with a gleaming SPACE PEARL ringed in dark bands!
            f'<circle cx="178" cy="218" r="44" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<circle cx="334" cy="218" r="44" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<circle cx="178" cy="218" r="24" fill="{c2}" stroke="{c3}" stroke-width="7"/>',
            f'<circle cx="334" cy="218" r="24" fill="{c2}" stroke="{c3}" stroke-width="7"/>',
            f'<circle cx="170" cy="210" r="7" fill="#ffffff" opacity="0.82"/>',
            f'<circle cx="326" cy="210" r="7" fill="#ffffff" opacity="0.82"/>',
            # Sculpted neck + unmistakable Palkia swept-back head crest & angular dragon visor!
            f'<path d="M234,218 L234,154 L278,154 L278,218 Z" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M236,174 L276,174 M236,196 L276,196" stroke="{c2}" stroke-width="6.5"/>',
            f'<path d="M214,124 L256,64 L298,124 L318,108 L294,166 L256,184 L218,166 L194,108 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M232,102 L256,76 L280,102" fill="none" stroke="{c2}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>',
            cel_highlight(246, 114, 16, 10, -20, 0.34),
            # Fierce glowing crimson spatial dragon eyes & armored jaw
            *fierce_eyes(234, 278, 146, w=24, h=14, iris=eye, sclera="#fef08a"),
            f'<path d="M236,168 L256,176 L276,168" fill="none" stroke="{c3}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 485:  # Heatran: heavy low-slung volcanic magma dome-beast with riveted iron visor mask, glowing furnace jaw & steel claws!
        s += [
            # Rear heavy metallic legs gripping the ground
            f'<path d="M126,306 L94,386 L146,396 L168,324 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M386,306 L418,386 L366,396 L344,324 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Massive domed volcanic carapace speckled with molten lava-orange magma spots!
            f'<path d="M106,278 C108,164 176,120 256,120 C336,120 404,164 406,278 C406,336 352,368 256,368 C160,368 106,336 106,278 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Molten magma spots & glowing volcanic seams across dome
            f'<ellipse cx="182" cy="176" rx="22" ry="15" transform="rotate(-24 182 176)" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<ellipse cx="330" cy="176" rx="22" ry="15" transform="rotate(24 330 176)" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<ellipse cx="256" cy="148" rx="24" ry="14" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<ellipse cx="144" cy="242" rx="18" ry="13" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<ellipse cx="368" cy="242" rx="18" ry="13" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            cel_highlight(204, 154, 34, 14, -22, 0.24),
            cel_shadow("M396,232 C408,302 362,360 272,366 C332,352 374,310 388,238 Z", 0.24),
            # Front muscular forged-steel legs with bold dark iron cuffs & huge splayed steel claws!
            f'<path d="M148,308 L130,404 L188,408 L200,322 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M364,308 L382,404 L324,408 L312,322 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M138,348 L194,354 M374,348 L318,354" stroke="{S}" stroke-width="10" stroke-linecap="round"/>',
            f'<polygon points="124,404 110,420 144,414 156,424 176,414 196,420 188,402" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="388,404 402,420 368,414 356,424 336,414 316,420 324,402" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # ICONIC FORGED STEEL IRON-MASK VISOR on front of face!
            f'<path d="M168,236 L210,192 L302,192 L344,236 L332,318 L256,342 L180,318 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M174,242 L256,222 L338,242" fill="none" stroke="{S}" stroke-width="6"/>',
            # Gaping glowing molten furnace-jaw with jagged steel teeth!
            f'<path d="M190,282 L212,302 L234,284 L256,304 L278,284 L300,302 L322,282 L314,324 L256,338 L198,324 Z" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M214,312 L256,326 L298,312" fill="none" stroke="#fef08a" stroke-width="6" stroke-linecap="round"/>',
            # Blazing red (or shiny glowing MAGENTA!) eyes peering from visor
            *fierce_eyes(214, 298, 252, w=32, h=18, iris=eye, sclera="#fef08a"),
        ]
        return s

    if dex == 486:  # Regigigas: Colossal Ancient Titan with 7-dot Braille eyes, golden/royal-blue shoulder bands, lush moss & elemental gems!
        s += [
            # Colossal pillar legs covered in emerald moss shrubs!
            f'<path d="M196,348 L182,418 L236,418 L244,354 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M316,348 L330,418 L276,418 L268,354 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M174,398 C178,376 208,372 238,386 L236,418 L178,418 Z" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M338,398 C334,376 304,372 274,386 L276,418 L334,418 Z" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Gigantic swinging titan arms with golden/blue banded forearms & 3 colossal fingers!
            f'<path d="M148,196 C92,220 74,284 88,356 L138,352 C132,298 144,262 178,244 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M364,196 C420,220 438,284 424,356 L374,352 C380,298 368,262 334,244 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M84,294 L138,298 M86,330 L138,334 M428,294 L374,298 M426,330 L374,334" stroke="{c2}" stroke-width="14" stroke-linecap="round"/>',
            f'<polygon points="84,356 72,394 94,386 106,404 122,386 138,398 140,352" fill="#1e293b" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<polygon points="428,356 440,394 418,386 406,404 390,386 374,398 372,352" fill="#1e293b" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Enormous rounded ivory titan torso!
            f'<path d="M148,186 C152,114 200,92 256,92 C312,92 360,114 364,186 C368,274 334,358 256,364 C178,358 144,274 148,186 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_shadow("M356,184 C368,266 336,348 262,362 C314,344 344,282 346,188 Z", 0.18),
            # Iconic massive golden (or shiny ROYAL-BLUE!) shoulder pauldrons + waist belt!
            f'<path d="M114,196 C112,138 158,108 206,126 L194,218 C156,226 116,216 114,196 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M398,196 C400,138 354,108 306,126 L318,218 C356,226 396,216 398,196 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M168,308 Q256,336 344,308 L338,334 Q256,362 174,334 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Lush emerald-green moss shrubs crowning both massive shoulders!
            f'<path d="M120,136 C112,108 136,92 158,104 C172,88 202,98 198,124 C176,138 142,144 120,136 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M392,136 C400,108 376,92 354,104 C340,88 310,98 314,124 C336,138 370,144 392,136 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Iconic central black Braille face plate with 7 glowing eye-dots (6 in oval + 1 center)!
            f'<path d="M222,126 L290,126 L282,256 L256,276 L230,256 Z" fill="#1e293b" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<circle cx="242" cy="148" r="7" fill="{c2}"/>',
            f'<circle cx="270" cy="148" r="7" fill="{c2}"/>',
            f'<circle cx="238" cy="176" r="7" fill="{c2}"/>',
            f'<circle cx="274" cy="176" r="7" fill="{c2}"/>',
            f'<circle cx="242" cy="204" r="7" fill="{c2}"/>',
            f'<circle cx="270" cy="204" r="7" fill="{c2}"/>',
            f'<circle cx="256" cy="234" r="9.5" fill="{eye}"/>',
            # Iconic 3 colored elemental gems (Rock, Ice, Steel) inlaid on chest!
            f'<circle cx="212" cy="264" r="11" fill="#ef4444" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="256" cy="292" r="11" fill="#38bdf8" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="300" cy="264" r="11" fill="#94a3b8" stroke="{S}" stroke-width="4.5"/>',
        ]
        return s

    if dex == 487:  # GIRATINA: EPIC Altered Forme Renegade Dragon with twin spectral clawed wings, golden/silver horned crown & 3 neck half-rings!
        s += [
            # COLOSSAL ICONIC SPECTRAL BAT-SHADOW WINGS sweeping dramatically wide with glowing RED (or shiny ICE-BLUE!) wing-claws!
            f'<path d="M214,226 C158,154 92,120 42,148 C68,186 72,226 52,268 C88,266 112,286 116,322 C154,296 186,288 214,284 Z" fill="#1e242b" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M298,226 C354,154 420,120 470,148 C444,186 440,226 460,268 C424,266 400,286 396,322 C358,296 326,288 298,284 Z" fill="#1e242b" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Three terrifying crimson (or shiny ice-blue!) curved wing-claws atop EACH spectral wing!
            f'<polygon points="74,136 42,96 106,126" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<polygon points="122,144 96,104 152,142" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<polygon points="168,166 154,126 194,174" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<polygon points="438,136 470,96 406,126" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<polygon points="390,144 416,104 360,142" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<polygon points="344,166 358,126 318,174" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Ringed antimatter dragon tail curving behind lower right
            f'<path d="M306,348 C362,360 402,386 428,354 C408,402 356,416 296,386 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Six sturdy clawed dragon legs (front, mid, rear pairs!)
            f'<path d="M168,334 L144,412 L182,412 L196,348 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M344,334 L368,412 L330,412 L316,348 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M212,344 L204,416 L238,416 L242,354 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M300,344 L308,416 L274,416 L270,354 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M144,412 L134,422 M162,412 L162,424 M204,416 L198,426 M308,416 L314,426 M350,412 L350,424 M368,412 L378,422" stroke="{c2}" stroke-width="7.5" stroke-linecap="round"/>',
            # Heavy armored antimatter dragon torso + black-and-red/blue striped chest!
            f'<path d="M164,282 C168,236 206,220 256,220 C306,220 344,236 348,282 C352,338 318,370 256,370 C194,370 160,338 164,282 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M206,228 L306,228 L296,358 L216,358 Z" fill="#1e242b" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M214,254 L298,254 M214,288 L298,288 M218,322 L294,322" stroke="{c3}" stroke-width="11" stroke-linecap="round"/>',
            # Thick arched neck banded with ICONIC 3 GOLDEN (or shiny SILVER!) curved rib half-rings!
            f'<path d="M222,248 L222,158 L290,158 L290,248 Z" fill="#1e242b" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M196,244 Q256,272 316,244" fill="none" stroke="{S}" stroke-width="24" stroke-linecap="round"/>',
            f'<path d="M196,244 Q256,272 316,244" fill="none" stroke="{c2}" stroke-width="13" stroke-linecap="round"/>',
            f'<path d="M202,210 Q256,236 310,210" fill="none" stroke="{S}" stroke-width="22" stroke-linecap="round"/>',
            f'<path d="M202,210 Q256,236 310,210" fill="none" stroke="{c2}" stroke-width="12" stroke-linecap="round"/>',
            f'<path d="M210,178 Q256,202 302,178" fill="none" stroke="{S}" stroke-width="20" stroke-linecap="round"/>',
            f'<path d="M210,178 Q256,202 302,178" fill="none" stroke="{c2}" stroke-width="11" stroke-linecap="round"/>',
            # Regal Renegade Dragon head with ICONIC GOLDEN/SILVER HORNED CROWN HELMET!
            f'<ellipse cx="256" cy="144" rx="48" ry="40" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M192,132 L152,66 L220,104 L256,74 L292,104 L360,66 L320,132 L288,162 L256,144 L224,162 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_highlight(254, 102, 22, 8, 0, 0.34),
            # Piercing glowing crimson eyes peering menacingly from beneath the golden/silver crown!
            *fierce_eyes(232, 280, 146, w=26, h=15, iris="#fef08a", sclera=eye),
        ]
        return s

    if dex == 488:  # CRESSELIA: EPIC Lunar Swan Goddess with dual golden crescent-moon horns, glowing Saturn aurora ring & cosmic plumes!
        s += [
            # Rear arc of Cresselia's iconic glowing translucent Saturn-like cosmic aurora ring!
            f'<path d="M96,336 C68,256 138,168 242,148 C346,128 432,172 426,238" fill="none" stroke="{S}" stroke-width="26" stroke-linecap="round" opacity="0.65"/>',
            f'<path d="M96,336 C68,256 138,168 242,148 C346,128 432,172 426,238" fill="none" stroke="{c2}" stroke-width="16" stroke-linecap="round" opacity="0.88"/>',
            # Flowing curved crescent wing-plumes flaring out from flanks in blue (or shiny royal-purple!)
            f'<path d="M204,264 C136,240 84,264 78,312 C112,306 146,312 186,310 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M308,264 C376,240 428,264 434,312 C400,306 366,312 326,310 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Curling lunar crescent tail plume at bottom
            f'<path d="M268,354 C332,374 378,354 398,308 C382,384 328,424 248,402 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Graceful floating swan-like lunar body: moonlight yellow upper & cosmic blue/purple lower belly!
            f'<path d="M174,274 C172,226 210,204 256,214 C302,224 342,256 340,312 C338,366 286,396 226,386 C184,376 176,326 174,274 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M176,294 C216,322 276,332 338,308 C332,362 284,394 226,386 C186,376 176,336 176,294 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Rose-pink (or shiny aqua-cyan!) chest crest plume
            f'<path d="M196,242 C180,276 202,318 244,322 C276,324 300,298 296,266 Q256,282 196,242 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Slender swan neck curving gracefully up to head
            f'<path d="M222,248 C210,204 218,162 246,144 L278,158 C264,186 266,220 278,248 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Iconic DUAL SWEEPING CRESCENT MOON HORNS framing Cresselia's head!
            f'<path d="M236,128 C176,104 148,156 174,194 C166,162 192,138 228,148 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M276,128 C336,104 364,156 338,194 C346,162 320,138 284,148 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Luminous pink/cyan forehead crescent plume rising between the moon horns
            f'<path d="M232,126 C234,74 268,60 288,82 C274,88 272,108 280,126 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Serene lunar head
            f'<ellipse cx="256" cy="150" rx="44" ry="38" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            cel_highlight(242, 134, 16, 8, -20, 0.34),
            # Serene graceful magenta/cyan eyes
            *cute_eyes(236, 276, 152, r=10.5, iris=eye, sclera="#ffffff"),
            f'<path d="M248,170 Q256,176 264,170" fill="none" stroke="{S}" stroke-width="4" stroke-linecap="round"/>',
            # Front luminous arc of Cresselia's Saturn cosmic aurora ring sweeping across the foreground!
            f'<path d="M426,238 C422,308 342,366 238,376 C158,384 114,366 96,336" fill="none" stroke="{S}" stroke-width="26" stroke-linecap="round"/>',
            f'<path d="M426,238 C422,308 342,366 238,376 C158,384 114,366 96,336" fill="none" stroke="{c2}" stroke-width="15" stroke-linecap="round"/>',
            f'<path d="M410,256 C392,306 322,350 236,360" fill="none" stroke="#ffffff" stroke-width="5" opacity="0.68" stroke-linecap="round"/>',
        ]
        return s

    if dex == 489:  # Phione: adorable floating sea-angel with SINGLE long curving head ribbon-sac, outstretched flippers & red chest gem
        s += [
            # Iconic SINGLE long flowing ribbon flotation streamer curling gracefully from top of head!
            f'<path d="M256,126 C264,74 334,62 368,104 C394,136 376,184 344,174 C324,168 326,144 346,144" fill="none" stroke="{S}" stroke-width="24" stroke-linecap="round"/>',
            f'<path d="M256,126 C264,74 334,62 368,104 C394,136 376,184 344,174 C324,168 326,144 346,144" fill="none" stroke="{c1}" stroke-width="13" stroke-linecap="round"/>',
            f'<circle cx="348" cy="144" r="14" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            # Outstretched sweeping sea-angel flipper-arms!
            f'<path d="M206,272 C142,256 96,282 104,316 C118,334 166,332 214,306 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M306,272 C370,256 416,282 408,316 C394,334 346,332 298,306 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Cute stubby floating lower tail-fin / sea-angel torso
            f'<path d="M210,264 C198,324 214,386 256,396 C298,386 314,324 302,264 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_shadow("M296,272 C310,326 296,378 256,392 C282,376 294,330 290,276 Z", 0.16),
            # Glowing crimson oval chest gem framed by blue ring!
            f'<ellipse cx="256" cy="322" rx="22" ry="26" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="256" cy="322" rx="14" ry="18" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="251" cy="315" r="4.5" fill="#ffffff" opacity="0.82"/>',
            # Conical teardrop floating sea-angel head!
            f'<path d="M256,118 C294,142 326,184 322,226 C318,266 288,284 256,284 C224,284 194,266 190,226 C186,184 218,142 256,118 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(232, 168, 20, 14, -24, 0.34),
            # Signature Phione blue eye-rings with cute yellow dot brows!
            f'<circle cx="222" cy="192" r="7" fill="{eye}" stroke="{S}" stroke-width="3.5"/>',
            f'<circle cx="290" cy="192" r="7" fill="{eye}" stroke="{S}" stroke-width="3.5"/>',
            *cute_eyes(226, 286, 224, r=14, iris=c2, sclera="#ffffff"),
            f'<path d="M242,250 Q256,262 270,250" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 490:  # Manaphy: Prince of the Sea with TWIN long orb-tipped antennae, scalloped head-crown, wide wing-flippers & gold-ringed red chest gem!
        s += [
            # Iconic TWIN long graceful antennae arching up and outward each ending in a gleaming round orb!
            f'<path d="M236,136 C214,82 152,66 116,104 C98,124 108,154 130,152" fill="none" stroke="{S}" stroke-width="20" stroke-linecap="round"/>',
            f'<path d="M236,136 C214,82 152,66 116,104 C98,124 108,154 130,152" fill="none" stroke="{c1}" stroke-width="10" stroke-linecap="round"/>',
            f'<path d="M276,136 C298,82 360,66 396,104 C414,124 404,154 382,152" fill="none" stroke="{S}" stroke-width="20" stroke-linecap="round"/>',
            f'<path d="M276,136 C298,82 360,66 396,104 C414,124 404,154 382,152" fill="none" stroke="{c1}" stroke-width="10" stroke-linecap="round"/>',
            f'<circle cx="132" cy="152" r="18" fill="{c1}" stroke="{S}" stroke-width="6.5"/>',
            f'<circle cx="380" cy="152" r="18" fill="{c1}" stroke="{S}" stroke-width="6.5"/>',
            cel_highlight(126, 146, 6, 4, -20, 0.45),
            cel_highlight(374, 146, 6, 4, -20, 0.45),
            # Long graceful sweeping aquatic flipper-arms raised joyfully!
            f'<path d="M210,276 C142,248 92,272 96,314 C112,334 166,334 214,306 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M302,276 C370,248 420,272 416,314 C400,334 346,334 298,306 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Cute floating lower legs/feet
            f'<ellipse cx="230" cy="388" rx="18" ry="14" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="282" cy="388" rx="18" ry="14" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            # Rounded sea-prince torso with crimson chest gem + TWO golden crescent-dot accents!
            f'<path d="M208,266 C198,322 214,380 256,386 C298,380 314,322 304,266 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="316" rx="18" ry="22" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="251" cy="310" r="5" fill="#ffffff" opacity="0.82"/>',
            f'<circle cx="230" cy="350" r="9.5" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="282" cy="350" r="9.5" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            # Iconic scalloped dome crown head of Manaphy!
            f'<path d="M188,224 C184,174 214,132 256,126 C298,132 328,174 324,224 C320,264 290,282 256,282 C222,282 192,264 188,224 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M214,154 Q236,138 256,148 Q276,138 298,154" fill="none" stroke="{eye}" stroke-width="6" stroke-linecap="round"/>',
            cel_highlight(224, 168, 22, 12, -24, 0.34),
            # Signature sparkling blue eyes with golden eyelash/brow dots!
            f'<circle cx="212" cy="196" r="7.5" fill="{c2}" stroke="{S}" stroke-width="3.5"/>',
            f'<circle cx="228" cy="188" r="6" fill="{c2}" stroke="{S}" stroke-width="3"/>',
            f'<circle cx="300" cy="196" r="7.5" fill="{c2}" stroke="{S}" stroke-width="3.5"/>',
            f'<circle cx="284" cy="188" r="6" fill="{c2}" stroke="{S}" stroke-width="3"/>',
            *cute_eyes(226, 286, 222, r=14, iris=eye, sclera="#ffffff"),
            f'<path d="M242,248 Q256,260 270,248" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 491:  # DARKRAI: EPIC Nightmare Wraith with billowing white ghostly hair-plume, crimson/magenta jagged collar, tattered shadow cloak & ONE piercing ice-blue eye!
        s += [
            # Flowing tattered dark nightmare shadow cloak billowing into jagged misty wisps at bottom!
            f'<path d="M182,222 C136,264 114,334 102,414 L152,386 L176,426 L216,392 L256,432 L296,392 L336,426 L360,386 L410,414 C398,334 376,264 330,222 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Ethereal dark inner shadow folds along tattered cloak
            f'<path d="M168,366 L204,274 M344,366 L308,274 M256,406 L256,296" stroke="#000000" stroke-width="6" opacity="0.34" stroke-linecap="round"/>',
            # Dramatic jagged shoulder-spikes & outstretched spindly dark clawed wraith arms!
            f'<path d="M188,218 L92,182 L134,234 L62,256 L112,282 L78,314 L156,282 L196,266 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M324,218 L420,182 L378,234 L450,256 L400,282 L434,314 L356,282 L316,266 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Glowing subtle aura rings on dark shoulders
            f'<path d="M108,248 L150,258 M404,248 L362,258" stroke="{c3}" stroke-width="5" opacity="0.55" stroke-linecap="round"/>',
            # ICONIC JAGGED BLOOD-CRIMSON (or shiny HOT-PINK!) SPIKED COLLAR framing the head!
            f'<polygon points="168,208 186,258 214,228 232,272 256,238 280,272 298,228 326,258 344,208 314,196 256,214 198,196" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Pitch-dark shadow head recessed inside the spiked collar
            f'<ellipse cx="256" cy="176" rx="58" ry="50" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            # ICONIC BILLOWING WHITE GHOSTLY HAIR-PLUME sweeping dramatically up & across the right half of its face!
            f'<path d="M214,132 C216,74 282,46 352,72 C398,90 426,134 404,166 C382,148 358,154 344,174 C326,144 304,148 294,178 C288,198 272,216 254,218 C264,192 262,166 244,148 C228,152 214,146 214,132 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M254,96 Q312,80 364,108 M274,124 Q326,112 368,136" fill="none" stroke="{S}" stroke-width="4.5" opacity="0.24" stroke-linecap="round"/>',
            cel_highlight(292, 92, 34, 12, -10, 0.35),
            # ONE PIERCING GLOWING ICE-BLUE (or shiny EMERALD!) NIGHTMARE EYE glaring intensely from the left shadow!
            f'<polygon points="204,166 248,176 238,196 206,192" fill="{eye}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<circle cx="228" cy="182" r="6" fill="#ffffff"/>',
            f'<circle cx="228" cy="182" r="2.5" fill="{S}"/>',
            # Subtle white crescent gleam on collar & cloak
            f'<path d="M236,246 L256,226 L276,246" fill="none" stroke="#ffffff" stroke-width="4" opacity="0.38" stroke-linecap="round"/>',
        ]
        return s

    if dex == 492:  # SHAYMIN: EPIC Land Forme Gratitude Hedgehog with lush spiky grass-bush back, twin blooming PINK GRACIDEA FLOWERS & snow-white face!
        s += [
            # Lush spiky domed emerald-green (or shiny glowing MINT-TEAL!) leafy grass-fur back!
            f'<path d="M108,296 C92,248 110,192 146,162 L134,132 L182,146 L204,102 L238,132 L268,94 L298,132 L338,108 L348,154 L394,148 L382,196 C410,224 418,266 400,308 C374,352 324,376 256,376 C188,376 124,344 108,296 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Layered leafy grass tuft detail arcs across bush back
            f'<path d="M168,184 Q198,164 226,184 M254,162 Q284,144 314,166 M318,216 Q348,200 374,224 M142,232 Q168,214 192,234" fill="none" stroke="{S}" stroke-width="5.5" opacity="0.34" stroke-linecap="round"/>',
            cel_highlight(236, 148, 42, 16, -14, 0.28),
            cel_shadow("M388,206 C412,246 410,298 378,334 C386,292 388,248 374,212 Z", 0.18),
            # Cute stubby snow-white hedgehog feet peeking under body
            f'<ellipse cx="182" cy="382" rx="30" ry="18" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="330" cy="382" rx="30" ry="18" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="222" cy="390" rx="26" ry="16" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="290" cy="390" rx="26" ry="16" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            # Adorable snow-white rounded hedgehog face & plump lower cheeks!
            f'<path d="M148,282 C154,230 198,204 256,204 C314,204 358,230 364,282 C368,342 320,382 256,382 C192,382 144,342 148,282 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Grassy bangs overhanging top of Shaymin's forehead!
            f'<path d="M164,234 L196,214 L218,236 L256,208 L294,236 L316,214 L348,234 C328,196 296,184 256,184 C216,184 184,196 164,234 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            cel_highlight(224, 252, 24, 11, -18, 0.32),
            # ICONIC TWIN BLOOMING PINK GRACIDEA FLOWERS on BOTH sides of Shaymin's head with green calyx leaves & golden centers!
            # Left Gracidea flower
            f'<ellipse cx="118" cy="212" rx="24" ry="13" transform="rotate(-38 118 212)" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            f'<ellipse cx="144" cy="224" rx="22" ry="16" transform="rotate(-24 144 224)" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="164" cy="252" rx="22" ry="16" transform="rotate(14 164 252)" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="132" cy="264" rx="22" ry="16" transform="rotate(42 132 264)" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="114" cy="240" rx="22" ry="16" transform="rotate(-8 114 240)" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="138" cy="244" r="14" fill="#facc15" stroke="{S}" stroke-width="5"/>',
            # Right Gracidea flower
            f'<ellipse cx="394" cy="212" rx="24" ry="13" transform="rotate(38 394 212)" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            f'<ellipse cx="368" cy="224" rx="22" ry="16" transform="rotate(24 368 224)" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="348" cy="252" rx="22" ry="16" transform="rotate(-14 348 252)" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="380" cy="264" rx="22" ry="16" transform="rotate(-42 380 264)" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="398" cy="240" rx="22" ry="16" transform="rotate(8 398 240)" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="374" cy="244" r="14" fill="#facc15" stroke="{S}" stroke-width="5"/>',
            # Innocent sparkling green/teal eyes, tiny button nose & joyous smile!
            *cute_eyes(216, 296, 286, r=14, iris=eye, sclera="#ffffff", blush=c3),
            f'<ellipse cx="256" cy="304" rx="7" ry="5" fill="{S}"/>',
            f'<path d="M242,316 Q256,328 270,316" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 493:  # ARCEUS: EPIC Alpha Creator Deity with majestic equine silhouette, sweeping celestial mane & ICONIC FOUR-POINTED GOLDEN COSMIC WHEEL with emerald gems!
        s += [
            # Rear arc of the ICONIC GOLDEN THOUSAND-ARMS COSMIC WHEEL encircling Arceus's torso!
            f'<path d="M222,226 C268,176 344,186 364,254 C382,316 336,374 268,366" fill="none" stroke="{S}" stroke-width="26" stroke-linecap="round"/>',
            f'<path d="M222,226 C268,176 344,186 364,254 C382,316 336,374 268,366" fill="none" stroke="{c2}" stroke-width="14" stroke-linecap="round"/>',
            # Sweeping celestial white/golden mane tail flowing dynamically behind
            f'<path d="M332,276 C394,256 440,214 452,162 C442,232 414,296 346,318 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Regal slender divine legs tapering to sharp GOLDEN HOOVES!
            f'<path d="M294,308 L328,412 L352,412 L328,302 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M266,316 L282,408 L304,408 L294,312 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M188,304 L162,414 L188,414 L216,308 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M220,312 L212,408 L234,408 L244,312 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Gleaming golden hooves!
            f'<polygon points="162,394 190,394 186,422 158,422" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="212,390 236,390 232,416 208,416" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="326,394 354,394 356,422 330,422" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Sculpted divine equine torso with cosmic-grey striped underbelly!
            f'<path d="M174,252 C202,226 286,232 338,262 C356,282 350,316 320,328 C276,340 212,336 182,318 C166,300 162,270 174,252 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M214,300 C254,304 294,304 328,294 C324,322 292,334 252,334 C224,334 208,322 214,300 Z" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Tall noble arched creator neck with golden chest-crest collar
            f'<path d="M176,266 C168,214 166,158 186,120 L226,134 C216,174 222,216 238,252 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M180,214 L224,218 M178,240 L230,246" stroke="{c3}" stroke-width="6.5" stroke-linecap="round"/>',
            f'<polygon points="172,248 206,274 236,246 204,228" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Majestic sweeping celestial head-plume flowing proudly back!
            f'<path d="M190,118 C236,68 318,54 388,78 C346,96 314,114 282,138 C258,128 228,132 208,144 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M210,126 C248,96 306,86 356,92" fill="none" stroke="{c2}" stroke-width="7" stroke-linecap="round"/>',
            # Sculpted divine head with cosmic-grey face contour, pointed crest & piercing green-and-red eyes!
            f'<path d="M114,142 L174,106 L228,118 L224,162 L162,174 L118,158 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M138,146 L178,124 L216,134 L208,156 L160,164 Z" fill="{c3}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<polygon points="154,138 188,134 182,152 154,150" fill="#22c55e" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            f'<circle cx="170" cy="144" r="5" fill="{eye}"/>',
            f'<circle cx="168" cy="142" r="2" fill="#ffffff"/>',
            cel_highlight(182, 118, 18, 7, -20, 0.36),
            # FOREGROUND ICONIC FOUR-POINTED GOLDEN COSMIC WHEEL-CROSS with 4 gleaming EMERALD GEMS!
            f'<path d="M222,226 C188,266 208,358 268,366" fill="none" stroke="{S}" stroke-width="26" stroke-linecap="round"/>',
            f'<path d="M222,226 C188,266 208,358 268,366" fill="none" stroke="{c2}" stroke-width="14" stroke-linecap="round"/>',
            # Four iconic spiked cross-spokes radiating from the Golden Wheel!
            f'<polygon points="282,196 294,130 314,198" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="354,244 422,232 362,274" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="274,358 286,422 308,354" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="212,282 146,294 210,312" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Four glowing emerald cosmic jewels embedded at the cardinal points of the wheel!
            f'<circle cx="298" cy="186" r="10" fill="#22c55e" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="362" cy="256" r="10" fill="#22c55e" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="290" cy="360" r="10" fill="#22c55e" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="206" cy="296" r="10" fill="#22c55e" stroke="{S}" stroke-width="4.5"/>',
        ]
        return s

    return None
