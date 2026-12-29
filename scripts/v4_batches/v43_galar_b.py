"""
High-craft v4.3 cel-shaded SVG upgrades for ALL 48 Galar B & Hisui Pokémon (#858–#905):

  #858 Hatterene, #859 Impidimp, #860 Morgrem, #861 Grimmsnarl, #862 Obstagoon,
  #863 Perrserker, #864 Cursola, #865 Sirfetch’d, #866 Mr. Rime, #867 Runerigus,
  #868 Milcery, #869 Alcremie, #870 Falinks, #871 Pincurchin, #872 Snom,
  #873 Frosmoth, #874 Stonjourner, #875 Eiscue, #876 Indeedee, #877 Morpeko,
  #878 Cufant, #879 Copperajah, #880 Dracozolt, #881 Arctozolt, #882 Dracovish,
  #883 Arctovish, #884 Duraludon, #885 Dreepy, #886 Drakloak, #887 Dragapult,
  #888 Zacian, #889 Zamazenta, #890 Eternatus, #891 Kubfu, #892 Urshifu,
  #893 Zarude, #894 Regieleki, #895 Regidrago, #896 Glastrier, #897 Spectrier,
  #898 Calyrex, #899 Wyrdeer, #900 Kleavor, #901 Ursaluna, #902 Basculegion,
  #903 Sneasler, #904 Overqwil, #905 Enamorus.

Every species satisfies SVG_QUALITY_RULES.md: >= 14 anatomical primitives,
>= 5 curved paths/polygons, cel-shading shadows + specular highlights,
expressive species-accurate eyes, and verified authentic Normal & Shiny palettes.
"""
from __future__ import annotations

from typing import Dict, List
from v4_batches.svg_primitives import OUTLINE, cel_highlight, cel_shadow, cute_eyes, fierce_eyes, dot_eyes

# Verified authentic Normal ("np") and Shiny ("sp") 5-tuples: (bg, c1, c2, c3, eye)
V43_PALETTE_OVERRIDES_GALAR_B: Dict[int, dict] = {
    858: {"curated": True, "np": ("#2b223d", "#93c5fd", "#f472b6", "#f8fafc", "#1e293b"), "sp": ("#3d2438", "#f8fafc", "#f9a8d4", "#fce7f3", "#1e293b")},
    859: {"curated": True, "np": ("#3d2034", "#ec4899", "#7e22ce", "#facc15", "#1e293b"), "sp": ("#163245", "#38bdf8", "#c084fc", "#facc15", "#1e293b")},
    860: {"curated": True, "np": ("#381e34", "#ec4899", "#1e293b", "#4ade80", "#facc15"), "sp": ("#163045", "#38bdf8", "#334155", "#4ade80", "#facc15")},
    861: {"curated": True, "np": ("#1a3624", "#273449", "#16a34a", "#ec4899", "#facc15"), "sp": ("#222c38", "#f8fafc", "#22c55e", "#ec4899", "#facc15")},
    862: {"curated": True, "np": ("#22242e", "#1e293b", "#f8fafc", "#dc2626", "#ef4444"), "sp": ("#3d1c28", "#dc2626", "#38bdf8", "#f8fafc", "#4ade80")},
    863: {"curated": True, "np": ("#272932", "#94a3b8", "#475569", "#facc15", "#f59e0b"), "sp": ("#3a3016", "#eab308", "#92400e", "#fef08a", "#dc2626")},
    864: {"curated": True, "np": ("#252438", "#f8fafc", "#cbd5e1", "#a855f7", "#1e293b"), "sp": ("#3d2236", "#fbcfe8", "#f8fafc", "#ec4899", "#1e293b")},
    865: {"curated": True, "np": ("#203820", "#f8fafc", "#22c55e", "#facc15", "#1e293b"), "sp": ("#3a3114", "#fde047", "#16a34a", "#f59e0b", "#1e293b")},
    866: {"curated": True, "np": ("#182845", "#1e3a8a", "#f8fafc", "#38bdf8", "#ef4444"), "sp": ("#262436", "#475569", "#f8fafc", "#c4b5fd", "#f43f5e")},
    867: {"curated": True, "np": ("#282236", "#64748b", "#dc2626", "#581c87", "#fde047"), "sp": ("#26223a", "#94a3b8", "#a855f7", "#38bdf8", "#fde047")},
    868: {"curated": True, "np": ("#332f28", "#f8fafc", "#fef3c7", "#f9a8d4", "#1e293b"), "sp": ("#262832", "#e2e8f0", "#64748b", "#334155", "#0f172a")},
    869: {"curated": True, "np": ("#3d2432", "#fef9c3", "#fbcfe8", "#ef4444", "#db2777"), "sp": ("#24262e", "#475569", "#cbd5e1", "#ef4444", "#f8fafc")},
    870: {"curated": True, "np": ("#3a2c14", "#facc15", "#dc2626", "#f8fafc", "#38bdf8"), "sp": ("#332316", "#92400e", "#facc15", "#fef3c7", "#38bdf8")},
    871: {"curated": True, "np": ("#1e2330", "#293548", "#facc15", "#f97316", "#fef08a"), "sp": ("#28222a", "#4b4b56", "#f97316", "#facc15", "#f8fafc")},
    872: {"curated": True, "np": ("#162f45", "#bae6fd", "#f8fafc", "#38bdf8", "#1e293b"), "sp": ("#1b3824", "#bbf7d0", "#fefce8", "#4ade80", "#1e293b")},
    873: {"curated": True, "np": ("#162f45", "#bae6fd", "#f8fafc", "#38bdf8", "#1e293b"), "sp": ("#1b3828", "#a7f3d0", "#f0fdf4", "#22c55e", "#1e293b")},
    874: {"curated": True, "np": ("#28272c", "#78716c", "#a8a29e", "#e7e5e4", "#1e293b"), "sp": ("#222126", "#44403c", "#d6d3d1", "#f8fafc", "#0f172a")},
    875: {"curated": True, "np": ("#162f45", "#7dd3fc", "#1e293b", "#f8fafc", "#f97316"), "sp": ("#3d2434", "#f9a8d4", "#312e81", "#f8fafc", "#f97316")},
    876: {"curated": True, "np": ("#2b1e40", "#6d28d9", "#f8fafc", "#c4b5fd", "#1e293b"), "sp": ("#222042", "#3730a3", "#f8fafc", "#a5b4fc", "#1e293b")},
    877: {"curated": True, "np": ("#3a3014", "#facc15", "#27272a", "#f472b6", "#1e293b"), "sp": ("#3a2832", "#f8fafc", "#a16207", "#f472b6", "#1e293b")},
    878: {"curated": True, "np": ("#38261a", "#ea580c", "#14b8a6", "#facc15", "#1e293b"), "sp": ("#3a3014", "#eab308", "#2dd4bf", "#fef08a", "#1e293b")},
    879: {"curated": True, "np": ("#163834", "#0d9488", "#ea580c", "#facc15", "#1e293b"), "sp": ("#1c3824", "#16a34a", "#eab308", "#fef08a", "#1e293b")},
    880: {"curated": True, "np": ("#2c381c", "#facc15", "#22c55e", "#ef4444", "#1e293b"), "sp": ("#282b34", "#e2e8f0", "#475569", "#facc15", "#1e293b")},
    881: {"curated": True, "np": ("#162f45", "#facc15", "#7dd3fc", "#38bdf8", "#1e293b"), "sp": ("#282b34", "#e2e8f0", "#64748b", "#bae6fd", "#1e293b")},
    882: {"curated": True, "np": ("#163834", "#0284c7", "#16a34a", "#ef4444", "#fde047"), "sp": ("#262934", "#cbd5e1", "#475569", "#94a3b8", "#f59e0b")},
    883: {"curated": True, "np": ("#162d45", "#0ea5e9", "#bae6fd", "#ef4444", "#fde047"), "sp": ("#262934", "#cbd5e1", "#e2e8f0", "#64748b", "#f59e0b")},
    884: {"curated": True, "np": ("#242938", "#cbd5e1", "#2563eb", "#ef4444", "#38bdf8"), "sp": ("#282c38", "#f8fafc", "#475569", "#ef4444", "#38bdf8")},
    885: {"curated": True, "np": ("#163834", "#14b8a6", "#ef4444", "#facc15", "#fde047"), "sp": ("#183638", "#2dd4bf", "#facc15", "#fef08a", "#fde047")},
    886: {"curated": True, "np": ("#163834", "#0d9488", "#dc2626", "#facc15", "#fde047"), "sp": ("#183638", "#14b8a6", "#facc15", "#fef08a", "#38bdf8")},
    887: {"curated": True, "np": ("#163238", "#0f766e", "#dc2626", "#facc15", "#fde047"), "sp": ("#183438", "#14b8a6", "#facc15", "#fef08a", "#38bdf8")},
    888: {"curated": True, "np": ("#162e45", "#38bdf8", "#ec4899", "#facc15", "#fde047"), "sp": ("#143844", "#22d3ee", "#0284c7", "#facc15", "#fef9c3")},
    889: {"curated": True, "np": ("#3d1c26", "#dc2626", "#1d4ed8", "#facc15", "#fde047"), "sp": ("#3d1c34", "#ec4899", "#be185d", "#facc15", "#fef9c3")},
    890: {"curated": True, "np": ("#291638", "#4c1d95", "#e11d48", "#f472b6", "#facc15"), "sp": ("#3d161e", "#dc2626", "#18181b", "#fb7185", "#fde047")},
    891: {"curated": True, "np": ("#332820", "#a8794b", "#f8fafc", "#573926", "#1e293b"), "sp": ("#382c1c", "#d4a359", "#f8fafc", "#784824", "#1e293b")},
    892: {"curated": True, "np": ("#22242c", "#1e293b", "#f8fafc", "#94a3b8", "#facc15"), "sp": ("#282832", "#475569", "#fef9c3", "#d6b88d", "#f97316")},
    893: {"curated": True, "np": ("#1b3820", "#1e293b", "#16a34a", "#dc2626", "#ef4444"), "sp": ("#272238", "#3f3454", "#4ade80", "#ec4899", "#facc15")},
    894: {"curated": True, "np": ("#3a3014", "#facc15", "#38bdf8", "#f8fafc", "#38bdf8"), "sp": ("#383118", "#fef08a", "#f8fafc", "#bae6fd", "#38bdf8")},
    895: {"curated": True, "np": ("#3d181c", "#dc2626", "#1e293b", "#f43f5e", "#fde047"), "sp": ("#2a1b38", "#ef4444", "#1e3a8a", "#38bdf8", "#fef08a")},
    896: {"curated": True, "np": ("#162f45", "#f8fafc", "#38bdf8", "#bae6fd", "#0284c7"), "sp": ("#26263a", "#ffffff", "#c4b5fd", "#e0e7ff", "#6366f1")},
    897: {"curated": True, "np": ("#241a3d", "#292540", "#a855f7", "#d8b4fe", "#e0f2fe"), "sp": ("#2e1a40", "#3730a3", "#ec4899", "#f9a8d4", "#f8fafc")},
    898: {"curated": True, "np": ("#1b3822", "#16a34a", "#f8fafc", "#38bdf8", "#1e293b"), "sp": ("#25381c", "#84cc16", "#fefce8", "#facc15", "#1e293b")},
    899: {"curated": True, "np": ("#2a2c34", "#f8fafc", "#94a3b8", "#1e293b", "#f59e0b"), "sp": ("#1e3824", "#86efac", "#22c55e", "#1e293b", "#facc15")},
    900: {"curated": True, "np": ("#36281c", "#c48a54", "#334155", "#fde68a", "#dc2626"), "sp": ("#1d381c", "#4ade80", "#334155", "#fef08a", "#dc2626")},
    901: {"curated": True, "np": ("#332418", "#573b26", "#a8794b", "#facc15", "#dc2626"), "sp": ("#3d1c1a", "#991b1b", "#d97706", "#fef08a", "#facc15")},
    902: {"curated": True, "np": ("#1a3824", "#15803d", "#dc2626", "#f1f5f9", "#facc15"), "sp": ("#383118", "#eab308", "#f8fafc", "#fde047", "#ef4444")},
    903: {"curated": True, "np": ("#2b2238", "#cbd5e1", "#7e22ce", "#dc2626", "#facc15"), "sp": ("#3a3016", "#facc15", "#4c1d95", "#ec4899", "#f8fafc")},
    904: {"curated": True, "np": ("#241c38", "#1e293b", "#9333ea", "#f8fafc", "#facc15"), "sp": ("#382032", "#3f2745", "#f472b6", "#f8fafc", "#facc15")},
    905: {"curated": True, "np": ("#3d2034", "#ec4899", "#f8fafc", "#7e22ce", "#facc15"), "sp": ("#3d2638", "#f9a8d4", "#f8fafc", "#c084fc", "#fde047")},
}


def build_v43_galar_b_body(dex: int, c1: str, c2: str, c3: str, eye: str) -> List[str] | None:
    S = OUTLINE
    s: List[str] = []

    if dex == 858:  # Hatterene: tall pastel witch-hatted forest mage + curved hair-claw tentacle + layered bell cloak
        s += [
            # Back sweeping prehensile hair tentacle curving out right with 3-clawed hand
            f'<path d="M294,132 C370,118 424,186 404,264 C394,300 364,316 344,302 C358,284 374,254 370,224 C366,190 330,170 290,174 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M352,298 L334,332 M368,304 L362,340 M384,296 L392,330" stroke="{S}" stroke-width="7" stroke-linecap="round"/>',
            f'<path d="M352,298 L336,328 M368,304 L362,336 M384,296 L390,326" stroke="{c2}" stroke-width="3.5" stroke-linecap="round"/>',
            # Sweeping bell-shaped outer hair-cloak with scalloped pastel wave hem
            f'<path d="M196,210 C158,274 130,348 124,412 C156,404 176,416 206,408 C236,420 276,420 306,408 C336,416 356,404 388,412 '
            f'C382,348 354,274 316,210 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Pink lower hair-cloak trim band
            f'<path d="M138,370 C172,386 216,374 256,386 C296,374 340,386 374,370 L386,410 C356,404 336,416 306,408 '
            f'C276,420 236,420 206,408 C176,416 156,404 126,410 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            cel_shadow("M312,216 C352,282 374,348 380,406 C348,408 326,396 312,350 C318,304 314,254 298,216 Z", 0.18),
            # Vertical hair-cloak pleats & inner dainty pale torso slit
            f'<path d="M226,274 C216,320 218,366 230,382 L282,382 C294,366 296,320 286,274 Z" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<path d="M192,268 Q174,330 162,380 M320,268 Q338,330 350,380" fill="none" stroke="{S}" stroke-width="4.5" opacity="0.45" stroke-linecap="round"/>',
            # Iconic curving tall witch-hat crown curving gracefully over to the right
            f'<path d="M158,214 C166,144 218,74 282,66 C330,60 364,90 342,124 C324,104 294,102 278,128 C306,154 334,182 354,214 '
            f'C314,234 198,234 158,214 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Pink sculpted witch-hat rim & forehead bangs
            f'<path d="M156,204 Q256,240 356,204 C350,226 322,244 294,242 Q256,222 218,242 C190,244 162,226 156,204 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            cel_highlight(224, 134, 24, 10, -48, 0.34),
            cel_highlight(192, 312, 16, 40, 12, 0.24),
            # Delicate oval pale face peeking cleanly beneath the bangs
            f'<ellipse cx="256" cy="252" rx="44" ry="38" fill="{c3}" stroke="{S}" stroke-width="6.5"/>',
            f'<path d="M210,236 Q234,218 256,238 Q278,218 302,236" fill="none" stroke="{c2}" stroke-width="8" stroke-linecap="round"/>',
            *cute_eyes(236, 276, 252, r=8.5, iris=eye, sclera="#ffffff", blush=c2),
            f'<path d="M248,272 Q256,278 264,272" fill="none" stroke="{S}" stroke-width="4" stroke-linecap="round"/>',
        ]
        return s

    if dex == 859:  # Impidimp: tiny mischievous pink imp + wide bat ears + upturned nose + sticking-out tongue + spade tail
        s += [
            # Curled devil tail with spade tip
            f'<path d="M294,358 C362,374 402,334 388,284" fill="none" stroke="{S}" stroke-width="18" stroke-linecap="round"/>',
            f'<path d="M294,358 C362,374 402,334 388,284" fill="none" stroke="{c1}" stroke-width="9" stroke-linecap="round"/>',
            f'<polygon points="388,266 410,286 388,302 368,286" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Wide pointed imp bat-ears
            f'<path d="M188,188 L88,128 C100,174 128,214 176,226 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M170,192 L114,154 C124,182 142,202 168,212 Z" fill="{c2}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<path d="M324,188 L424,128 C412,174 384,214 336,226 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M342,192 L398,154 C388,182 370,202 344,212 Z" fill="{c2}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            # Skinny bent legs & pointy imp feet
            f'<path d="M220,372 L204,406 L178,412 L226,416 L242,380 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M292,372 L308,406 L334,412 L286,416 L270,380 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Impish lanky arms raised cheekily
            f'<path d="M206,294 C166,294 140,322 146,348 C156,356 174,344 178,328 L212,320 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M306,294 C346,294 372,322 366,348 C356,356 338,344 334,328 L300,320 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Plump teardrop purple torso + pink shoulder-collar
            f'<path d="M204,274 C182,324 196,386 256,388 C316,386 330,324 308,274 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M214,272 L236,300 L256,282 L276,300 L298,272 Z" fill="{c1}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            cel_shadow("M304,284 C322,328 310,380 256,386 C288,376 306,338 296,288 Z", 0.20),
            # Large oval imp head with spiky cheek-tufts
            f'<path d="M180,204 C176,144 212,116 256,116 C300,116 336,144 332,204 C330,248 298,278 256,278 C214,278 182,248 180,204 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(224, 146, 26, 12, -24, 0.30),
            # Signature upturned pointed imp nose
            f'<path d="M244,210 L256,170 L268,210 Q256,218 244,210 Z" fill="{c1}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Mischievous yellow eyes with heavy inner lids
            *cute_eyes(220, 292, 198, r=13.5, iris=eye, sclera=c3),
            f'<path d="M204,184 L238,194 M308,184 L274,194" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
            # Cheeky wide grin + sticking-out tongue
            f'<path d="M214,232 Q256,260 298,232" fill="none" stroke="{S}" stroke-width="6.5" stroke-linecap="round"/>',
            f'<path d="M242,246 C244,274 268,274 270,246 Z" fill="#f43f5e" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<line x1="256" y1="248" x2="256" y2="262" stroke="{S}" stroke-width="3"/>',
        ]
        return s

    if dex == 860:  # Morgrem: sly lanky pink goblin + swept-back blade hair + bangs hiding one eye + green markings
        s += [
            # Iconic swept-back dark spear-blade hair plume behind head
            f'<path d="M264,132 C328,108 386,74 422,68 C398,118 368,162 324,188 L270,172 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M300,136 Q356,112 396,86" fill="none" stroke="#ffffff" stroke-width="4" opacity="0.22" stroke-linecap="round"/>',
            # Pointed goblin ears with green inner detail
            f'<path d="M188,176 L112,126 L166,214 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M174,182 L134,154 L166,202 Z" fill="{c3}" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            f'<path d="M318,176 L378,136 L332,212 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Slender bent goblin legs & clawed toes
            f'<path d="M216,356 L186,408 L224,412 L244,368 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M296,356 L326,408 L288,412 L268,368 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Lanky clawed arms with dark hair wrist-cuffs
            f'<path d="M204,268 L138,324 L158,342 L214,296 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M308,268 L374,324 L354,342 L298,296 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="138,324 118,346 144,348 158,342" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="374,324 394,346 368,348 354,342" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Lean hunched torso with dark hair-harness & lime-green diamond chest mark
            f'<path d="M202,256 C192,306 202,366 256,374 C310,366 320,306 310,256 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M206,262 L256,320 L306,262 L306,294 L256,348 L206,294 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="256,282 272,304 256,326 240,304" fill="{c3}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            cel_shadow("M306,262 C316,312 306,364 256,372 C288,362 302,318 296,266 Z", 0.18),
            # Sharp sly goblin head + dark bangs sweeping over left eye
            f'<path d="M188,186 C188,134 220,114 256,114 C294,114 324,138 322,190 C318,236 290,262 256,266 C222,262 192,234 188,186 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Sweeping bangs covering right-side eye (viewer's left)
            f'<path d="M182,162 C200,110 264,100 318,136 C284,148 258,166 244,218 C222,216 196,204 182,162 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            cel_highlight(248, 128, 22, 9, -15, 0.25),
            # Sharp nose + single visible sly golden eye + fanged smirk
            f'<polygon points="248,204 260,180 268,208" fill="{c1}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<polygon points="268,184 312,174 306,202 272,202" fill="{eye}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<circle cx="290" cy="190" r="6.5" fill="{S}"/><circle cx="287" cy="187" r="2.5" fill="#ffffff"/>',
            f'<path d="M222,232 Q258,248 294,224" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
            f'<polygon points="274,230 282,246 288,226" fill="#ffffff" stroke="{S}" stroke-width="3.5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 861:  # Grimmsnarl: hulking muscle-hair ogre + spiky horned mane + green chest with pink diamond + massive claws
        s += [
            # Towering spiky wild back-mane & twin curved hair-horns
            f'<path d="M184,158 L138,88 L206,124 L256,64 L306,124 L374,88 L328,158 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Pointed goblin ears peeking out with pink interiors
            f'<polygon points="178,176 116,158 164,212" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="334,176 396,158 348,212" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Massive hair-wrapped muscle legs & clawed feet
            f'<path d="M182,334 L156,412 L222,414 L236,348 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M330,334 L356,412 L290,414 L276,348 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M168,402 L152,422 M188,406 L184,424 M344,402 L360,422 M324,406 L328,424" stroke="{S}" stroke-width="6.5" stroke-linecap="round"/>',
            # Colossal coiled muscle-hair arms with massive green-and-pink clawed hands
            f'<path d="M174,226 C112,238 82,292 104,344 L144,352 L162,300 L196,274 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M338,226 C400,238 430,292 408,344 L368,352 L350,300 L316,274 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M104,344 L92,374 L120,362 L134,378 L144,352 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M408,344 L420,374 L392,362 L378,378 L368,352 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Broad dark-green muscular torso wrapped in hair-straps + pink chest diamond
            f'<path d="M174,218 C164,284 180,350 256,356 C332,350 348,284 338,218 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M176,232 C214,264 298,264 336,232 L332,272 C292,296 220,296 180,272 Z" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<polygon points="256,262 280,294 256,326 232,294" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            cel_shadow("M332,226 C344,284 330,346 256,354 C296,342 324,300 322,232 Z", 0.20),
            # Fierce green goblin head framed by jagged hair-beard & cheeks
            f'<path d="M188,186 C188,140 218,124 256,124 C294,124 324,140 324,186 C322,226 294,250 256,252 C218,250 190,226 188,186 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M184,186 C186,232 216,258 256,264 C296,258 326,232 328,186 L312,202 C304,228 282,242 256,242 C230,242 208,228 200,202 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Pink spiked cheek-flares & fierce hooked nose
            f'<polygon points="188,196 206,188 202,212" fill="{c3}"/><polygon points="324,196 306,188 310,212" fill="{c3}"/>',
            f'<polygon points="246,192 256,164 266,192" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            cel_highlight(236, 142, 20, 8, -14, 0.25),
            *fierce_eyes(224, 288, 178, w=32, h=18, iris=eye, sclera="#fef08a"),
            # Fanged snarl
            f'<path d="M218,214 Q256,232 294,214" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
            f'<polygon points="228,218 236,234 244,220" fill="#ffffff" stroke="{S}" stroke-width="3.5"/>',
            f'<polygon points="284,218 276,234 268,220" fill="#ffffff" stroke="{S}" stroke-width="3.5"/>',
        ]
        return s

    if dex == 862:  # Obstagoon: glam-rock badger-werewolf in iconic X-crossed arms stance + tongue + Kiss eye-mask
        s += [
            # Fluffy striped zigzag tail sweeping behind
            f'<path d="M306,334 C374,324 416,274 404,224 L376,248 L390,276 L354,284 L310,308 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M342,300 L382,270" stroke="{c2}" stroke-width="10" stroke-linecap="round"/>',
            # Sturdy punk-rocker legs with knee-tufts & clawed paws
            f'<path d="M204,344 L178,412 L224,414 L244,358 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M308,344 L334,412 L288,414 L268,358 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Broad furry torso + iconic white chest
            f'<path d="M180,228 C168,288 184,356 256,364 C328,356 344,288 332,228 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M174,234 L132,216 L166,262 L144,284 L184,282 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M338,234 L380,216 L346,262 L368,284 L328,282 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            cel_shadow("M328,236 C340,290 324,352 256,362 C294,350 320,306 318,240 Z", 0.18),
            # Iconic Obstruct X-crossed arms across chest with bold stripes & claws!
            f'<path d="M174,244 L336,336 L316,358 L156,268 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M338,244 L176,336 L196,358 L356,268 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M196,266 L312,332 M316,266 L200,332" stroke="{c2}" stroke-width="9" stroke-linecap="round"/>',
            f'<polygon points="154,264 134,246 154,248 164,230 176,252" fill="{c3}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<polygon points="358,264 378,246 358,248 348,230 336,252" fill="{c3}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            # Tall pointed badger ears & spiky mohawk head
            f'<polygon points="204,148 172,72 234,126" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="308,148 340,72 278,126" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M188,186 C188,132 222,114 256,114 C290,114 324,132 324,186 C322,226 292,246 256,246 C220,246 190,226 188,186 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Signature glam-rock jagged eye-mask stripes
            f'<polygon points="196,154 242,174 234,202 194,192" fill="{c1}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<polygon points="316,154 270,174 278,202 318,192" fill="{c1}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            cel_highlight(256, 134, 20, 8, 0, 0.28),
            *fierce_eyes(222, 290, 178, w=30, h=16, iris=eye, sclera="#fef08a"),
            # Pointed black nose + roaring mouth + long sticking-out rockstar tongue!
            f'<polygon points="246,198 266,198 256,210" fill="{S}"/>',
            f'<path d="M222,216 Q256,242 290,216" fill="none" stroke="{S}" stroke-width="6.5" stroke-linecap="round"/>',
            f'<path d="M244,226 C244,264 268,266 270,226 Z" fill="{c3}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 863:  # Perrserker: Viking berserker iron-cat + horned fur-helmet + gold coin + wild beard + iron dagger-claws
        s += [
            # Bushy iron-grey cat tail curling behind
            f'<path d="M312,340 C376,348 416,296 394,244 C378,228 354,246 364,274 C370,294 348,314 310,314 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Sturdy Viking cat legs & boots
            f'<path d="M196,352 L180,410 L234,412 L244,362 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M316,352 L332,410 L278,412 L268,362 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Compact stout armored torso
            f'<ellipse cx="256" cy="316" rx="74" ry="64" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_shadow("M326,284 C334,332 308,376 256,378 C290,368 314,334 314,288 Z", 0.20),
            # Muscular arms with massive iron dagger-claws fanned wide!
            f'<path d="M188,284 L132,298 L142,334 L196,322 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M324,284 L380,298 L370,334 L316,322 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="134,296 78,274 118,312 72,324 126,330 92,356 144,334" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<polygon points="378,296 434,274 394,312 440,324 386,330 420,356 368,334" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Iconic shaggy Viking fur-helmet with twin curving helmet horns!
            f'<path d="M174,174 C124,158 106,104 148,74 C144,108 164,128 194,132 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M338,174 C388,158 406,104 364,74 C368,108 348,128 318,132 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M170,192 C168,124 206,96 256,96 C306,96 344,124 342,192 C320,164 192,164 170,192 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(224, 122, 28, 10, -20, 0.26),
            # Face + wild jagged Viking beard cascading down over chest!
            f'<ellipse cx="256" cy="206" rx="74" ry="56" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M180,214 L198,296 L228,274 L256,326 L284,274 L314,296 L332,214 C308,242 204,242 180,214 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Iconic golden forehead coin!
            f'<ellipse cx="256" cy="144" rx="18" ry="26" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<line x1="256" y1="128" x2="256" y2="160" stroke="{S}" stroke-width="4" stroke-linecap="round"/>',
            # Manic grinning eyes & jagged teeth
            *fierce_eyes(220, 292, 196, w=32, h=20, iris=eye, sclera="#fef08a"),
            f'<path d="M214,224 Q256,252 298,224 L288,244 Q256,258 224,244 Z" fill="#1e293b" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="228,228 238,242 246,230" fill="#ffffff"/><polygon points="284,228 274,242 266,230" fill="#ffffff"/>',
        ]
        return s

    if dex == 864:  # Cursola: haunting translucent ghost-coral + cracked pale base shell + billowing ectoplasm antlers
        s += [
            # Outer ghostly swirling translucent coral-antler branches rising high
            f'<path d="M174,276 C120,256 88,200 108,144 C122,126 146,138 148,164 C148,188 166,204 186,202 '
            f'C164,158 172,96 208,74 C228,74 236,100 226,126 C244,104 268,104 286,126 C276,100 284,74 304,74 '
            f'C340,96 348,158 326,202 C346,204 364,188 364,164 C366,138 390,126 404,144 C424,200 392,256 338,276 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Inner ethereal purple/pink ectoplasm spirit aura inside the coral dome
            f'<path d="M190,290 C176,220 202,158 256,154 C310,158 336,220 322,290 Z" fill="{c3}" opacity="0.45"/>',
            cel_highlight(218, 178, 22, 12, -32, 0.35),
            cel_highlight(122, 166, 12, 22, -20, 0.30),
            # Floating spectral coral-spirit head glowing in the center
            f'<ellipse cx="256" cy="236" rx="64" ry="58" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<path d="M214,220 C210,188 232,174 256,174 C280,174 302,188 298,220" fill="none" stroke="{c3}" stroke-width="6" opacity="0.7" stroke-linecap="round"/>',
            # Cracked chalky white-grey lower coral shell bowl with jagged broken rim!
            f'<path d="M160,310 L194,328 L224,306 L256,332 L288,306 L318,328 L352,310 '
            f'C356,374 316,412 256,414 C196,412 156,374 160,310 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M194,328 L208,368 M256,332 L252,374 M318,328 L302,366" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
            cel_shadow("M346,318 C348,374 312,408 256,412 C294,402 328,372 334,322 Z", 0.20),
            # Haunting sad hollow eyes + tiny wistful ghost mouth
            f'<ellipse cx="232" cy="238" rx="13" ry="17" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            f'<ellipse cx="280" cy="238" rx="13" ry="17" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="232" cy="238" r="5" fill="{c3}"/><circle cx="280" cy="238" r="5" fill="{c3}"/>',
            f'<circle cx="228" cy="232" r="2.5" fill="#ffffff"/><circle cx="276" cy="232" r="2.5" fill="#ffffff"/>',
            f'<path d="M240,268 Q256,258 272,268" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
            # Floating spirit orbs drifting near branches
            f'<circle cx="136" cy="282" r="10" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="376" cy="282" r="10" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
        ]
        return s

    if dex == 865:  # Sirfetch'd: noble white knight-duck + swept spiky head-crest + giant leek-lance + leaf shield
        s += [
            # Giant green leek-lance extending diagonally forward-right!
            f'<path d="M150,356 L428,118 L442,134 L164,372 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M150,356 L240,278 L254,294 L164,372 Z" fill="#f8fafc" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="424,114 452,96 446,138" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M268,266 L396,156" stroke="#ffffff" stroke-width="4.5" opacity="0.32" stroke-linecap="round"/>',
            # Webbed golden-yellow knight-duck feet
            f'<polygon points="194,386 226,386 240,414 176,414" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<polygon points="282,386 314,386 330,414 268,414" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Proud noble white duck torso + tail feathers
            f'<polygon points="178,334 128,314 148,354 134,374 190,370" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<ellipse cx="252" cy="316" rx="72" ry="76" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_shadow("M318,284 C324,336 298,384 252,390 C286,378 306,342 308,288 Z", 0.16),
            # Right wing gripping the leek-lance
            f'<path d="M294,256 C334,256 354,284 336,314 C318,326 292,316 286,294 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Layered green leek-leaf shield braced proudly on left wing!
            f'<path d="M126,232 C104,274 116,336 164,358 C206,336 218,274 196,232 Q161,218 126,232 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M161,232 L161,346 M136,262 L186,262 M134,296 L188,296" stroke="{S}" stroke-width="4.5" opacity="0.55" stroke-linecap="round"/>',
            cel_highlight(146, 266, 12, 24, -14, 0.28),
            # Sculpted white knight-duck head + dramatic swept-up feather crest
            f'<path d="M220,144 L196,86 L236,120 L256,74 L274,120 L314,94 L288,144 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="194" r="62" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_highlight(234, 162, 22, 10, -24, 0.34),
            # Thick noble furrowed eyebrow ridge & determined fierce eyes
            f'<path d="M206,168 L256,186 L306,168" fill="none" stroke="{S}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>',
            *fierce_eyes(228, 284, 194, w=28, h=15, iris=eye, sclera="#ffffff"),
            # Golden duck bill
            f'<path d="M226,216 Q256,204 286,216 Q290,238 256,244 Q222,238 226,216 Z" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M232,226 Q256,234 280,226" fill="none" stroke="{S}" stroke-width="3.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 866:  # Mr. Rime: dapper tap-dancing ice-comedian + bowler hat + ice cane + iconic stomach-face!
        s += [
            # Twirled icy walking-cane held cleanly on the right
            f'<path d="M366,240 C366,206 410,206 410,238 L374,404" fill="none" stroke="{S}" stroke-width="18" stroke-linecap="round"/>',
            f'<path d="M366,240 C366,206 410,206 410,238 L374,404" fill="none" stroke="{c3}" stroke-width="10" stroke-linecap="round"/>',
            # Oversized tap-dancing clown shoes mid-step
            f'<path d="M188,378 L142,396 C132,414 160,424 198,414 L228,392 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M294,378 L340,396 C350,414 322,424 284,414 L254,392 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Navy tuxedo coattails & white round belly-body
            f'<path d="M174,242 L152,374 L212,356 L256,374 L300,356 L360,374 L338,242 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="306" rx="64" ry="70" fill="{c2}" stroke="{S}" stroke-width="7.5"/>',
            cel_shadow("M314,274 C322,324 298,368 256,374 C286,362 306,330 306,278 Z", 0.16),
            # Iconic second "belly-face" (two dark button eyes, red nose, and blue bowtie-moustache!)
            f'<circle cx="234" cy="286" r="7.5" fill="{S}"/><circle cx="278" cy="286" r="7.5" fill="{S}"/>',
            f'<circle cx="256" cy="308" r="10" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            f'<path d="M222,328 Q238,316 256,328 Q274,316 290,328 Q274,342 256,332 Q238,342 222,328 Z" fill="{c3}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            # Expressive tuxedo arms + white gloves
            f'<path d="M188,256 L136,288 L150,308 L196,282 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<circle cx="136" cy="298" r="18" fill="{c2}" stroke="{S}" stroke-width="6.5"/>',
            f'<path d="M324,256 L372,262 L368,284 L318,280 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<circle cx="372" cy="272" r="18" fill="{c2}" stroke="{S}" stroke-width="6.5"/>',
            # Cheerful white face + icy blue side-hair tufts
            f'<path d="M184,186 C158,176 154,212 184,216 Z" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M328,186 C354,176 358,212 328,216 Z" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="188" rx="64" ry="54" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            # Dapper navy bowler hat with red band & white snow-pom
            f'<path d="M198,144 C202,94 226,78 256,78 C286,78 310,94 314,144 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<rect x="200" y="128" width="112" height="14" rx="4" fill="{eye}" stroke="{S}" stroke-width="4.5"/>',
            f'<ellipse cx="256" cy="146" rx="82" ry="15" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            f'<circle cx="256" cy="76" r="14" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            cel_highlight(232, 102, 16, 7, -20, 0.28),
            # Rosy cheeks + eyes + iconic blue icy handlebar moustache!
            *cute_eyes(232, 280, 184, r=9.5, iris="#1e293b", sclera="#ffffff", blush=eye),
            f'<path d="M214,214 Q236,198 256,214 Q276,198 298,214 Q278,232 256,220 Q234,232 214,214 Z" fill="{c3}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 867:  # Runerigus: floating shattered rune-stone slabs + glowing red Norse serpent carving + shadowy ghost wisps
        s += [
            # Swirling dark shadowy ghost tendrils binding the floating stone slabs
            f'<path d="M160,152 C110,180 96,264 134,324 C172,384 256,420 338,382 C400,352 418,266 382,202 C356,158 314,126 266,120" '
            f'fill="none" stroke="{c3}" stroke-width="26" stroke-linecap="round"/>',
            f'<path d="M160,152 C110,180 96,264 134,324 C172,384 256,420 338,382 C400,352 418,266 382,202 C356,158 314,126 266,120" '
            f'fill="none" stroke="{S}" stroke-width="8" stroke-linecap="round"/>',
            # Ghostly shadowed horned crest & tail tendril
            f'<path d="M216,136 L184,78 L244,114 L268,68 L288,118 L344,86 L306,144 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # 4 floating cracked weathered stone rune-slabs arranged in coiled serpent-tablet silhouette!
            f'<polygon points="154,148 254,132 246,238 140,224" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="266,136 368,154 378,246 270,236" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="124,254 248,262 238,378 144,358" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="264,258 386,266 366,374 268,384" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_shadow("M346,154 L368,154 L378,246 L340,242 Z", 0.20),
            cel_shadow("M352,264 L386,266 L366,374 L336,376 Z", 0.20),
            cel_highlight(190, 168, 22, 10, -14, 0.22),
            # Bold carved crimson Viking rune-serpent paint spanning all four slabs!
            f'<path d="M168,194 C196,154 238,164 232,208 M288,166 C330,162 356,196 340,226 '
            f'M154,306 C174,278 216,288 222,344 M284,284 C324,280 356,312 342,354" '
            f'fill="none" stroke="{c2}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M180,334 L214,316 M298,332 L338,314 M176,178 L216,198" stroke="{c2}" stroke-width="8" stroke-linecap="round"/>',
            # Dark central shadow fissure housing the eerie glowing single spirit eye!
            f'<polygon points="222,220 290,220 298,274 256,294 214,274" fill="#0f172a" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="252" rx="22" ry="15" fill="{eye}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="256" cy="252" r="7" fill="{S}"/>',
            f'<circle cx="250" cy="248" r="3" fill="#ffffff"/>',
        ]
        return s

    if dex == 868:  # Milcery: adorable swirling whipped-cream droplet + floating cream beads + rosy blush
        s += [
            # Floating orbiting cream droplets
            f'<path d="M132,216 C122,192 146,176 154,198 C160,214 140,228 132,216 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M380,216 C390,192 366,176 358,198 C352,214 372,228 380,216 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<circle cx="152" cy="146" r="12" fill="{c1}" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="364" cy="154" r="10" fill="{c1}" stroke="{S}" stroke-width="5.5"/>',
            # Wavy melted-cream lower floating base & stubby cream arms
            f'<path d="M160,318 C136,282 146,232 184,210 C196,162 230,136 256,110 C272,144 316,162 328,210 '
            f'C366,232 376,282 352,318 C362,356 332,384 300,372 C282,394 230,394 212,372 C180,384 150,356 160,318 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Soft swirl crease lines + vanilla-cream lower ruffle tint
            f'<path d="M168,324 C196,344 226,330 256,348 C286,330 316,344 344,324 C346,356 322,376 296,368 '
            f'C278,386 234,386 216,368 C190,376 166,356 168,324 Z" fill="{c2}" opacity="0.85"/>',
            f'<path d="M256,114 C236,144 228,166 252,182 C276,170 284,150 266,130" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
            cel_shadow("M342,232 C368,284 346,364 256,386 C306,374 338,330 338,242 Z", 0.16),
            cel_highlight(214, 214, 24, 14, -26, 0.36),
            # Cute stubby cream arms
            f'<ellipse cx="164" cy="296" rx="22" ry="16" transform="rotate(-24 164 296)" fill="{c1}" stroke="{S}" stroke-width="6.5"/>',
            f'<ellipse cx="348" cy="296" rx="22" ry="16" transform="rotate(24 348 296)" fill="{c1}" stroke="{S}" stroke-width="6.5"/>',
            # Sparkling big adorable eyes + blush + tiny sweet mouth
            *cute_eyes(224, 288, 266, r=14, iris=eye, sclera="#ffffff", blush=c3),
            f'<path d="M244,292 Q256,304 268,292" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 869:  # Alcremie: elegant swirled whipped-cream fairy + twin strawberry hair sweets + tiered ruffle dress
        s += [
            # Flowing whipped-cream side hair-curls framing the dress
            f'<path d="M188,208 C134,218 114,274 134,322 C154,334 176,316 176,292 L194,254 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M324,208 C378,218 398,274 378,322 C358,334 336,316 336,292 L318,254 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Tiered swirled whipped-cream ballgown skirt with pastel pink scalloped ruffles
            f'<path d="M196,268 C164,312 146,368 156,406 C188,414 222,404 256,416 C290,404 324,414 356,406 '
            f'C366,368 348,312 316,268 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M174,344 C202,366 230,350 256,368 C282,350 310,366 338,344 L348,378 C318,392 288,380 256,392 '
            f'C224,380 194,392 164,378 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<path d="M196,298 Q256,326 316,298" fill="none" stroke="{S}" stroke-width="5" opacity="0.45" stroke-linecap="round"/>',
            cel_shadow("M324,282 C354,326 356,374 348,402 C318,406 300,390 306,336 Z", 0.16),
            # Delicate piped cream arms folded gracefully
            f'<path d="M198,278 C176,296 190,322 222,316" fill="none" stroke="{S}" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M198,278 C176,296 190,322 222,316" fill="none" stroke="{c1}" stroke-width="7" stroke-linecap="round"/>',
            f'<path d="M314,278 C336,296 322,322 290,316" fill="none" stroke="{S}" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M314,278 C336,296 322,322 290,316" fill="none" stroke="{c1}" stroke-width="7" stroke-linecap="round"/>',
            # Swirled meringue head + whipped top curl
            f'<path d="M192,208 C186,154 222,126 256,100 C282,126 326,154 320,208 C316,252 288,272 256,272 C224,272 196,252 192,208 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(234, 152, 22, 10, -24, 0.36),
            # Iconic twin bright red strawberry sweets perched on each side of head!
            f'<path d="M178,154 C164,132 184,114 206,128 C218,144 202,172 184,172 C174,170 174,162 178,154 Z" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M334,154 C348,132 328,114 306,128 C294,144 310,172 328,172 C338,170 338,162 334,154 Z" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="184,122 198,112 204,126 190,130" fill="#22c55e" stroke="{S}" stroke-width="3.5" stroke-linejoin="round"/>',
            f'<polygon points="328,122 314,112 308,126 322,130" fill="#22c55e" stroke="{S}" stroke-width="3.5" stroke-linejoin="round"/>',
            # Sweet dreamy eyes + rosy blush + tiny happy smile
            *cute_eyes(230, 282, 218, r=12.5, iris=eye, sclera="#ffffff", blush=c2),
            f'<path d="M246,242 Q256,250 266,242" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 870:  # Falinks: iconic marching Roman phalanx formation of 6 armored troopers led by the tall-plumed Brass!
        s += [
            # Rear 4 troopers curving in a cohesive phalanx marching line from back-right toward front-left
            f'<circle cx="384" cy="242" r="34" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            f'<ellipse cx="384" cy="244" rx="22" ry="13" fill="#0f172a"/>',
            f'<circle cx="378" cy="244" r="4.5" fill="{eye}"/><circle cx="392" cy="244" r="4.5" fill="{eye}"/>',
            f'<circle cx="352" cy="284" r="38" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            f'<polygon points="346,248 356,222 368,248" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<ellipse cx="350" cy="288" rx="24" ry="14" fill="#0f172a"/>',
            f'<circle cx="344" cy="288" r="5" fill="{eye}"/><circle cx="358" cy="288" r="5" fill="{eye}"/>',
            f'<circle cx="310" cy="322" r="42" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="300,282 312,254 324,282" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<ellipse cx="308" cy="326" rx="26" ry="15" fill="#0f172a"/>',
            f'<circle cx="300" cy="326" r="5.5" fill="{eye}"/><circle cx="316" cy="326" r="5.5" fill="{eye}"/>',
            f'<circle cx="252" cy="342" r="46" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="240,298 254,268 268,298" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<ellipse cx="250" cy="346" rx="28" ry="16" fill="#0f172a"/>',
            f'<circle cx="240" cy="346" r="6" fill="{eye}"/><circle cx="258" cy="346" r="6" fill="{eye}"/>',
            # Side shields carried by the formation troopers
            f'<ellipse cx="354" cy="336" rx="18" ry="32" transform="rotate(14 354 336)" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="288" cy="368" rx="20" ry="34" transform="rotate(10 288 368)" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            # The Brass (front leader!) with towering crimson Roman plume, twin white horns & grand round shield!
            f'<path d="M168,184 C166,118 228,108 266,144 C232,146 210,164 206,192 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="146,210 118,166 168,194" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<polygon points="216,204 242,162 200,192" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<circle cx="176" cy="274" r="68" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_highlight(154, 232, 22, 11, -24, 0.34),
            cel_shadow("M238,252 C246,298 220,338 176,340 C208,330 228,298 228,256 Z", 0.18),
            # Brass visor cavity & fierce glowing blue eyes
            f'<path d="M126,266 Q176,252 224,266 Q220,300 176,302 Q132,300 126,266 Z" fill="#0f172a" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="156" cy="278" r="9" fill="{eye}"/><circle cx="196" cy="278" r="9" fill="{eye}"/>',
            f'<circle cx="153" cy="275" r="3" fill="#ffffff"/><circle cx="193" cy="275" r="3" fill="#ffffff"/>',
            # Brass's bold white-and-gold Spartan front shield + sturdy feet
            f'<ellipse cx="118" cy="316" rx="28" ry="44" transform="rotate(-12 118 316)" fill="{c3}" stroke="{S}" stroke-width="7.5"/>',
            f'<circle cx="118" cy="316" r="14" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="154" cy="356" rx="22" ry="13" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="204" cy="356" rx="22" ry="13" fill="{c2}" stroke="{S}" stroke-width="6"/>',
        ]
        return s

    if dex == 871:  # Pincurchin: spiky electric sea-urchin dome + yellow-tipped radial quills + plump rubbery orange mouth
        s += [
            # Back radial crown of sharp electric spines with bright yellow tips!
            f'<polygon points="154,234 94,164 188,196" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="94,164 128,176 116,196" fill="{c2}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<polygon points="212,188 184,96 246,174" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="184,96 208,128 190,136" fill="{c2}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<polygon points="240,174 256,82 272,174" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="256,82 266,120 246,120" fill="{c2}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<polygon points="300,188 328,96 266,174" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="328,96 322,136 304,128" fill="{c2}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<polygon points="358,234 418,164 324,196" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="418,164 396,196 384,176" fill="{c2}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            # Side horizontal spikes
            f'<polygon points="140,296 72,276 146,256" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="72,276 106,266 104,286" fill="{c2}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<polygon points="372,296 440,276 366,256" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="440,276 408,286 406,266" fill="{c2}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            # Tiny stubby urchin feet
            f'<ellipse cx="192" cy="382" rx="22" ry="14" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="256" cy="388" rx="22" ry="14" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="320" cy="382" rx="22" ry="14" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            # Plump domed urchin body
            f'<path d="M134,324 C132,226 184,178 256,178 C328,178 380,226 378,324 C376,368 328,386 256,386 C184,386 136,368 134,324 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(218, 214, 30, 12, -20, 0.22),
            cel_shadow("M372,262 C384,324 352,378 256,384 C312,376 356,342 364,268 Z", 0.22),
            # Front-layered smaller electric nubs on cheeks
            f'<circle cx="176" cy="306" r="13" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="336" cy="306" r="13" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            # Cute wide-set glowing eyes + iconic rubbery double-lobe orange-yellow lips!
            f'<circle cx="218" cy="272" r="11" fill="{eye}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="294" cy="272" r="11" fill="{eye}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="215" cy="269" r="3.5" fill="#ffffff"/><circle cx="291" cy="269" r="3.5" fill="#ffffff"/>',
            f'<path d="M214,320 C212,296 244,292 256,308 C268,292 300,296 298,320 C300,342 268,348 256,334 C244,348 212,342 214,320 Z" '
            f'fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<line x1="256" y1="308" x2="256" y2="334" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 872:  # Snom: adorable tiny translucent crystal-spiked snow-caterpillar + cute twin-pillow ':3' face
        s += [
            # Tiny stubby underside snow-nubs
            f'<ellipse cx="182" cy="358" rx="22" ry="14" fill="{c2}" stroke="{S}" stroke-width="6.5"/>',
            f'<ellipse cx="242" cy="364" rx="22" ry="14" fill="{c2}" stroke="{S}" stroke-width="6.5"/>',
            f'<ellipse cx="304" cy="362" rx="22" ry="14" fill="{c2}" stroke="{S}" stroke-width="6.5"/>',
            f'<ellipse cx="358" cy="352" rx="20" ry="13" fill="{c2}" stroke="{S}" stroke-width="6.5"/>',
            # Soft snowy caterpillar lower body
            f'<path d="M126,314 C126,262 178,244 258,244 C338,244 398,274 396,326 C394,358 344,366 260,366 C174,366 126,350 126,314 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Iconic translucent spiky crystalline ice-shell arching over Snom's back!
            f'<path d="M150,248 L194,174 L240,204 L284,154 L322,202 L374,178 L390,244 L424,274 L394,328 '
            f'C364,346 294,340 248,324 C202,308 164,284 150,248 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Shimmering crystalline facet planes & bright specular ice sheen
            f'<polygon points="194,174 240,204 236,274 176,258" fill="{c3}" opacity="0.45"/>',
            f'<polygon points="284,154 322,202 316,282 256,268" fill="{c3}" opacity="0.45"/>',
            f'<polygon points="374,178 390,244 366,304 334,286" fill="{c3}" opacity="0.45"/>',
            f'<path d="M194,174 L236,274 M284,154 L268,278 M322,202 L338,302 M374,178 L366,304" stroke="{S}" stroke-width="4" opacity="0.45" stroke-linecap="round"/>',
            cel_highlight(246, 206, 28, 10, -24, 0.45),
            cel_highlight(332, 224, 22, 9, -18, 0.40),
            cel_shadow("M386,266 C406,294 398,326 364,340 C340,336 356,308 372,272 Z", 0.16),
            # Adorable soft rounded white face with signature twin-pill mouth & tiny bead eyes!
            f'<ellipse cx="164" cy="296" rx="52" ry="46" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            *dot_eyes(140, 186, 282, r=8.5, color=eye),
            f'<path d="M134,316 C132,302 156,300 162,314 C168,300 192,302 190,316 C192,332 168,336 162,324 C156,336 132,332 134,316 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 873:  # Frosmoth: majestic crystalline frost-moth + wide diamond-veined ice wings + fluffy snow-collar + feather antennae
        s += [
            # Lower sweeping crystal ice-wings with icicle tail-points
            f'<path d="M242,274 C176,272 108,304 114,358 C126,396 178,390 210,362 L236,388 L252,324 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M270,274 C336,272 404,304 398,358 C386,396 334,390 302,362 L276,388 L260,324 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Huge soaring translucent crystalline upper moth wings!
            f'<path d="M244,238 C192,158 104,116 66,158 C48,196 76,262 128,284 C168,296 212,286 244,268 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M268,238 C320,158 408,116 446,158 C464,196 436,262 384,284 C344,296 300,286 268,268 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Crystalline diamond frost cells & glowing cyan veins on wings
            f'<polygon points="104,174 146,162 178,214 132,232" fill="{c3}" opacity="0.52" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            f'<polygon points="408,174 366,162 334,214 380,232" fill="{c3}" opacity="0.52" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            f'<polygon points="154,322 186,304 202,340 166,356" fill="{c3}" opacity="0.48" stroke="{S}" stroke-width="3.5" stroke-linejoin="round"/>',
            f'<polygon points="358,322 326,304 310,340 346,356" fill="{c3}" opacity="0.48" stroke="{S}" stroke-width="3.5" stroke-linejoin="round"/>',
            cel_highlight(126, 178, 22, 10, -28, 0.42),
            cel_highlight(386, 178, 22, 10, 28, 0.42),
            # Feathery crystal antennae crowning head
            f'<path d="M238,162 C212,118 176,104 156,120 C176,136 206,154 232,174 Z" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M274,162 C300,118 336,104 356,120 C336,136 306,154 280,174 Z" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Fluffy snowy-white furred moth body & plush neck collar
            f'<ellipse cx="256" cy="316" rx="44" ry="62" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M196,258 C186,232 214,216 256,222 C298,216 326,232 316,258 C298,278 214,278 196,258 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            cel_shadow("M296,288 C302,332 284,372 256,376 C276,366 290,334 288,292 Z", 0.14),
            # Delicate white moth head + serene dark almond eyes
            f'<ellipse cx="256" cy="200" rx="46" ry="38" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="234" cy="204" rx="11" ry="15" transform="rotate(-12 234 204)" fill="{eye}" stroke="{S}" stroke-width="3.5"/>',
            f'<ellipse cx="278" cy="204" rx="11" ry="15" transform="rotate(12 278 204)" fill="{eye}" stroke="{S}" stroke-width="3.5"/>',
            f'<circle cx="230" cy="198" r="3.5" fill="#ffffff"/><circle cx="274" cy="198" r="3.5" fill="#ffffff"/>',
            f'<path d="M248,224 Q256,230 264,224" fill="none" stroke="{S}" stroke-width="4" stroke-linecap="round"/>',
        ]
        return s

    if dex == 874:  # Stonjourner: monumental Stonehenge trilithon golem + towering stone legs + floating slab arms + carved runes
        s += [
            # Massive horizontal rectangular arms jutting from the trilithon sides
            f'<polygon points="94,188 182,194 176,248 88,240" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="418,188 330,194 336,248 424,240" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="98,194 176,198 174,210 96,206" fill="{c2}" opacity="0.7"/>',
            f'<polygon points="414,194 336,198 338,210 416,206" fill="{c2}" opacity="0.7"/>',
            # Towering heavy megalith pillar legs & huge blocky stone feet!
            f'<polygon points="154,234 236,234 242,388 148,388" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="276,234 358,234 364,388 270,388" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="134,376 244,376 246,416 128,416" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="268,376 378,376 384,416 266,416" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Rock bevel cracks & mossy/weathered shading on legs
            cel_shadow("M222,240 L236,240 L240,374 L218,374 Z", 0.22),
            cel_shadow("M344,240 L358,240 L362,374 L340,374 Z", 0.22),
            f'<path d="M168,284 L196,294 L188,324 M302,276 L328,292 L316,326" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
            # Monumental horizontal Stonehenge lintel head-block!
            f'<polygon points="132,126 380,126 388,244 124,244" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="136,130 376,130 378,150 134,150" fill="{c2}" opacity="0.8"/>',
            # Iconic tiny crown-pebble stacked on top of the trilithon!
            f'<polygon points="222,92 290,92 298,128 214,128" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_highlight(246, 106, 20, 6, 0, 0.28),
            # Carved chalky-white face markings & expressive stone-ringed eyes!
            f'<path d="M158,166 L194,166 M318,166 L354,166 M184,218 L224,206 L256,222 L288,206 L328,218" fill="none" stroke="{c3}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<circle cx="216" cy="184" r="17" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="296" cy="184" r="17" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="216" cy="184" r="8" fill="{eye}"/><circle cx="296" cy="184" r="8" fill="{eye}"/>',
            f'<circle cx="213" cy="180" r="3" fill="#ffffff"/><circle cx="293" cy="180" r="3" fill="#ffffff"/>',
        ]
        return s

    if dex == 875:  # Eiscue: quirky Ice-Face penguin + translucent 3D beveled ice-cube head + bouncy single hair + orange feet
        s += [
            # Cheerful orange webbed penguin feet
            f'<polygon points="194,386 226,386 238,414 176,414" fill="{eye}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<polygon points="286,386 318,386 336,414 274,414" fill="{eye}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Cute penguin flippers held out at sides
            f'<path d="M192,276 C142,282 118,318 136,342 C156,348 184,330 198,312 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M320,276 C370,282 394,318 376,342 C356,348 328,330 314,312 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Sleek black-and-white oval penguin body
            f'<ellipse cx="256" cy="322" rx="68" ry="74" fill="{c2}" stroke="{S}" stroke-width="8.5"/>',
            f'<ellipse cx="256" cy="332" rx="46" ry="56" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            cel_shadow("M318,290 C324,338 298,386 256,394 C288,382 310,348 310,296 Z", 0.20),
            # Iconic single bouncy curved hair-strand poking out the top of the ice cube!
            f'<path d="M256,112 C252,78 286,62 296,86 C298,96 286,102 278,94" fill="none" stroke="{S}" stroke-width="8" stroke-linecap="round"/>',
            # Iconic translucent 3D-beveled Ice Face cube head!
            f'<polygon points="154,132 186,104 352,104 358,248 328,274 154,274" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # 3D top & right ice-cube facet planes for unmistakable cubic depth!
            f'<polygon points="154,132 186,104 352,104 324,132" fill="#ffffff" opacity="0.34" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<polygon points="324,132 352,104 358,248 328,274" fill="#000000" opacity="0.14" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<path d="M174,154 L204,184 M286,154 L306,174 M174,236 L202,256" stroke="#ffffff" stroke-width="5.5" opacity="0.48" stroke-linecap="round"/>',
            # Deadpan tiny dot-eyes + sharp neat orange penguin beak inside the ice block!
            *dot_eyes(206, 274, 198, r=8.5, color="#0f172a"),
            f'<polygon points="222,222 258,222 240,242" fill="{eye}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<line x1="226" y1="228" x2="254" y2="228" stroke="{S}" stroke-width="3.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 876:  # Indeedee: refined psychic butler/maid sprite + twin curled horns + droopy ears + pleated white apron
        s += [
            # Curled furry tail curving gracefully behind
            f'<path d="M308,348 C368,360 404,316 386,274 C372,256 346,272 356,298 C362,316 342,332 308,328 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Droopy soft rabbit-like ears with pale inner-tips
            f'<path d="M188,184 C144,188 118,238 134,284 C152,292 178,266 190,232 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M174,202 C148,214 136,246 144,270 C156,272 172,252 178,226 Z" fill="{c3}"/>',
            f'<path d="M324,184 C368,188 394,238 378,284 C360,292 334,266 322,232 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M338,202 C364,214 376,246 368,270 C356,272 340,252 334,226 Z" fill="{c3}"/>',
            # Iconic twin curled psychic spiral horns rising from crown!
            f'<path d="M214,144 C194,104 206,72 232,76 C244,82 238,104 226,102 C226,118 234,132 242,140 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M298,144 C318,104 306,72 280,76 C268,82 274,104 286,102 C286,118 278,132 270,140 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Neat small purple feet
            f'<ellipse cx="218" cy="396" rx="22" ry="15" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            f'<ellipse cx="294" cy="396" rx="22" ry="15" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            # Purple butler-coat torso + crisp pleated white apron front
            f'<path d="M196,262 C176,314 180,378 214,394 L298,394 C332,378 336,314 316,262 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M222,268 L290,268 L302,386 Q256,400 210,386 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M236,320 L234,382 M256,324 L256,386 M276,320 L278,382" stroke="{S}" stroke-width="3.5" opacity="0.32" stroke-linecap="round"/>',
            cel_shadow("M312,272 C330,318 326,374 298,390 C310,368 314,322 304,274 Z", 0.18),
            # Polite tucked arms & white paws
            f'<path d="M198,276 C174,302 186,334 220,328" fill="none" stroke="{S}" stroke-width="16" stroke-linecap="round"/>',
            f'<path d="M198,276 C174,302 186,334 220,328" fill="none" stroke="{c2}" stroke-width="8" stroke-linecap="round"/>',
            f'<path d="M314,276 C338,302 326,334 292,328" fill="none" stroke="{S}" stroke-width="16" stroke-linecap="round"/>',
            f'<path d="M314,276 C338,302 326,334 292,328" fill="none" stroke="{c2}" stroke-width="8" stroke-linecap="round"/>',
            # Rounded head with purple crown cap & creamy white face
            f'<ellipse cx="256" cy="196" rx="68" ry="60" fill="{c2}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M192,178 C200,138 232,132 256,132 C280,132 312,138 320,178 C294,160 278,176 256,162 C234,176 218,160 192,178 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            cel_highlight(232, 152, 20, 8, -18, 0.28),
            # Gentle calm eyes & serene smile
            *cute_eyes(228, 284, 202, r=11, iris=eye, sclera="#ffffff", blush=c3),
            f'<path d="M244,230 Q256,240 268,230" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 877:  # Morpeko: chubby two-tone electric hamster + split dark-yellow pattern + rosy cheek pouches + golden seed!
        s += [
            # Short rounded mouse ears (yellow left, dark right!)
            f'<ellipse cx="182" cy="154" rx="28" ry="34" transform="rotate(-24 182 154)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="182" cy="156" rx="14" ry="18" transform="rotate(-24 182 156)" fill="{c3}" opacity="0.65"/>',
            f'<ellipse cx="330" cy="154" rx="28" ry="34" transform="rotate(24 330 154)" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="330" cy="156" rx="14" ry="18" transform="rotate(24 330 156)" fill="{c3}" opacity="0.65"/>',
            # Cute stubby hind feet
            f'<ellipse cx="204" cy="384" rx="28" ry="16" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            f'<ellipse cx="308" cy="384" rx="28" ry="16" fill="{c2}" stroke="{S}" stroke-width="7.5"/>',
            # Chubby pear-shaped hamster body with iconic diagonal two-tone split!
            f'<path d="M148,274 C144,194 188,146 256,146 C324,146 368,194 364,274 C364,344 322,386 256,386 C190,386 148,344 148,274 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Iconic dark right-side patch + warm cream belly patch
            f'<path d="M276,150 C332,160 368,206 364,274 C364,330 336,368 292,380 C282,334 294,276 286,232 C280,196 270,170 276,150 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="322" rx="54" ry="50" fill="#fef3c7" stroke="{S}" stroke-width="5"/>',
            cel_shadow("M356,240 C372,306 340,374 256,384 C308,376 348,334 352,248 Z", 0.16),
            cel_highlight(208, 184, 24, 12, -24, 0.34),
            # Puffy rosy electric cheek-pouches
            f'<circle cx="176" cy="254" r="22" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="336" cy="254" r="22" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            # Little paws clutching a plump golden electric seed right at chest!
            f'<ellipse cx="256" cy="316" rx="22" ry="16" fill="#eab308" stroke="{S}" stroke-width="6"/>',
            f'<line x1="256" y1="302" x2="256" y2="330" stroke="#fef08a" stroke-width="4" stroke-linecap="round"/>',
            f'<ellipse cx="222" cy="318" rx="18" ry="13" fill="{c1}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="290" cy="318" rx="18" ry="13" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            # Adorable sparkling bead eyes, tiny nose & happy hamster w-mouth
            *dot_eyes(218, 294, 226, r=10.5, color=eye),
            f'<polygon points="250,242 262,242 256,249" fill="{S}"/>',
            f'<path d="M236,260 Q246,272 256,260 Q266,272 276,260" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 878:  # Cufant: stocky copper elephant calf + curled shovel-scoop trunk + wide verdigris-teal ears & saddle
        s += [
            # Cute stubby curling tail
            f'<path d="M358,286 C394,282 406,314 388,330" fill="none" stroke="{S}" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M358,286 C394,282 406,314 388,330" fill="none" stroke="{c1}" stroke-width="7" stroke-linecap="round"/>',
            # Four sturdy blocky elephant legs with golden toenails
            f'<rect x="172" y="324" width="46" height="72" rx="14" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="234" y="328" width="44" height="68" rx="14" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="298" y="324" width="46" height="72" rx="14" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="176" y="378" width="16" height="14" rx="4" fill="{c3}" stroke="{S}" stroke-width="3.5"/>',
            f'<rect x="200" y="378" width="16" height="14" rx="4" fill="{c3}" stroke="{S}" stroke-width="3.5"/>',
            f'<rect x="302" y="378" width="16" height="14" rx="4" fill="{c3}" stroke="{S}" stroke-width="3.5"/>',
            f'<rect x="326" y="378" width="16" height="14" rx="4" fill="{c3}" stroke="{S}" stroke-width="3.5"/>',
            # Rounded blocky copper body + verdigris teal geometric saddle blanket
            f'<rect x="156" y="198" width="212" height="146" rx="54" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M214,198 L322,198 L334,274 L268,292 L204,274 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M214,258 L268,274 L324,258" fill="none" stroke="{c3}" stroke-width="7" stroke-linecap="round"/>',
            cel_shadow("M352,216 C370,256 368,318 320,342 C346,320 356,274 344,222 Z", 0.18),
            # Big flat oxidized-teal elephant ear with golden border
            f'<path d="M214,202 C248,188 286,214 274,264 C260,290 222,284 210,254 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M222,216 C244,208 264,226 258,256" fill="none" stroke="{c3}" stroke-width="5" stroke-linecap="round"/>',
            # Teal head-cap + upturned curling copper trunk ending in a golden flat shovel-scoop!
            f'<path d="M156,226 C158,194 186,184 218,196 L210,224 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M164,248 C114,248 86,218 96,174 C104,154 128,158 128,182 C126,204 142,216 168,214 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="82,174 114,142 138,162 104,190" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            cel_highlight(248, 218, 34, 10, 0, 0.24),
            # Cheerful bright elephant eye
            *cute_eyes(184, 184, 242, r=10.5, iris=eye, sclera="#ffffff"),
        ]
        return s

    if dex == 879:  # Copperajah: colossal armored verdigris war-elephant + towering crowned head + articulated shovel-trunk + tusks
        s += [
            # Heavy pillar legs with gold armor toe-plates
            f'<rect x="172" y="316" width="54" height="86" rx="12" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<rect x="242" y="324" width="48" height="78" rx="12" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="312" y="316" width="54" height="86" rx="12" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<rect x="174" y="380" width="50" height="18" rx="4" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<rect x="314" y="380" width="50" height="18" rx="4" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            # Massive geometric armored teal body + copper-orange war-stripes
            f'<polygon points="164,174 374,174 396,244 382,332 158,332 146,244" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="222,176 322,176 334,274 272,298 210,274" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M214,254 L272,276 L330,254" fill="none" stroke="{c3}" stroke-width="8" stroke-linecap="round"/>',
            cel_shadow("M362,184 L392,244 L378,328 L338,328 L354,244 Z", 0.22),
            # Towering geometric crowned head + golden war-diadem
            f'<polygon points="146,120 246,120 264,234 140,234" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="154,96 196,118 238,96 244,132 148,132" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="184,114 196,86 208,114" fill="{c3}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            # Big ribbed fan ear with copper-orange & gold panels
            f'<polygon points="224,142 308,128 318,224 242,248" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M242,164 L298,158 M244,192 L302,190 M246,220 L294,218" stroke="{c3}" stroke-width="6" stroke-linecap="round"/>',
            # Colossal articulated armored trunk curving powerfully forward with golden pincer-shovel tip!
            f'<path d="M148,184 C96,184 72,238 86,294 C98,326 132,320 132,288 C126,258 136,232 162,228 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M98,212 L134,218 M88,248 L124,250 M90,282 L126,276" stroke="{c2}" stroke-width="7" stroke-linecap="round"/>',
            f'<polygon points="74,294 114,274 142,306 106,336" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Gleaming twin golden tusks
            f'<polygon points="146,224 118,248 158,246" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            cel_highlight(188, 152, 22, 9, 0, 0.26),
            # Stoic sharp elephant eye
            f'<polygon points="160,168 196,178 190,196 164,194" fill="#fef08a" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<circle cx="178" cy="184" r="6" fill="{eye}"/><circle cx="176" cy="182" r="2.2" fill="#ffffff"/>',
        ]
        return s

    if dex == 880:  # Dracozolt: hilarious mismatched fossil — tiny yellow electric raptor grafted onto huge green dinosaur hips & tail!
        s += [
            # Colossal striped green stegosaur-dragon tail sweeping right!
            f'<path d="M276,304 C354,300 416,256 436,204 C424,278 380,354 282,366 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="344,272 364,232 376,262" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="384,244 406,206 412,238" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<path d="M320,308 L338,348 M358,292 L374,328" stroke="{c3}" stroke-width="8" stroke-linecap="round"/>',
            # Massive thick green dinosaur thighs, calves & clawed feet!
            f'<path d="M168,266 C144,320 156,378 186,408 L244,412 L236,348 L248,292 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M254,266 C284,320 278,378 308,408 L356,412 L342,348 L322,284 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M164,254 C198,238 286,238 322,268 C332,318 302,360 246,362 C192,360 154,320 164,254 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M196,266 L296,266 M190,296 L302,296" stroke="{c3}" stroke-width="9" stroke-linecap="round"/>',
            cel_shadow("M310,270 C328,314 300,356 246,360 C282,348 304,314 300,274 Z", 0.20),
            # Hilariously tiny yellow electric-raptor upper torso & stubby arms grafted onto the front!
            f'<path d="M166,260 C158,214 172,174 202,158 C234,158 248,196 238,256 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M168,224 L132,248 L146,262 L176,242 Z" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M232,224 L268,242 L258,258 L224,242 Z" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Cheerful spiky-crested yellow raptor head + red electric cheek-dot
            f'<polygon points="184,132 162,92 204,116 218,86 226,124" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<ellipse cx="192" cy="154" rx="48" ry="38" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            cel_highlight(178, 134, 16, 7, -18, 0.34),
            f'<circle cx="212" cy="166" r="10" fill="{c3}" stroke="{S}" stroke-width="3.5"/>',
            *cute_eyes(170, 206, 148, r=8.5, iris=eye, sclera="#ffffff"),
            f'<path d="M150,170 Q176,184 198,170" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 881:  # Arctozolt: shivering yellow electric-raptor upper half grafted onto icy blue plesiosaur lower half & flippers!
        s += [
            # Wide sweeping icy sky-blue plesiosaur back-flippers & frozen tail
            f'<path d="M286,324 C346,312 414,322 436,356 C394,380 332,374 280,356 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M188,334 C130,334 86,360 88,392 C132,404 186,390 218,366 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M294,356 C348,366 390,394 374,414 C332,414 292,394 274,370 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Plump icy-cyan plesiosaur lower body with frost-crystal ridges
            f'<path d="M156,282 C154,236 220,232 294,254 C354,274 380,326 352,366 C318,396 204,394 166,358 C148,338 148,308 156,282 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="274,254 294,226 312,262" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="316,272 342,248 346,286" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            cel_shadow("M344,292 C372,330 356,368 294,386 C324,368 344,334 338,296 Z", 0.16),
            # Shivering tiny yellow raptor upper half grafted onto the front!
            f'<path d="M158,284 C150,234 168,186 204,174 C242,174 256,216 244,278 C220,294 182,296 158,284 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Frosty jagged ice-seam where the two halves meet
            f'<path d="M156,276 L178,294 L200,276 L222,296 L246,274" fill="none" stroke="{c3}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>',
            # Shivering flapping stubby yellow arms
            f'<path d="M164,238 L124,252 L134,268 L170,256 Z" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M236,238 L274,252 L264,268 L228,256 Z" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Spiky yellow raptor head + iconic dripping blue icicle-snot!
            f'<polygon points="184,140 162,98 206,124 224,94 232,134" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<ellipse cx="198" cy="166" rx="50" ry="40" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            cel_highlight(184, 144, 18, 8, -18, 0.34),
            # Iconic runny-nose frozen icicle drip!
            f'<path d="M162,188 C154,218 168,236 176,218 C180,204 174,192 162,188 Z" fill="{c3}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<circle cx="222" cy="176" r="10" fill="{c3}" stroke="{S}" stroke-width="3.5"/>',
            # Shivering worried eyes + wavy chattering mouth
            *cute_eyes(176, 214, 160, r=9, iris=eye, sclera="#ffffff"),
            f'<path d="M160,186 L172,180 L184,188 L196,180 L206,186" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 882:  # Dracovish: iconic armored dunkleosteus fish-head mounted on the tip of a green stegosaur tail & thick dino legs!
        s += [
            # Massive green stegosaur lower hips & thick stomping legs
            f'<path d="M160,286 C138,332 148,384 182,412 L240,414 L230,350 L244,300 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M254,286 C284,332 276,384 308,412 L362,414 L344,350 L322,296 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Long curving green-and-red stegosaur tail-neck sweeping up into the fish head!
            f'<path d="M156,282 C164,234 226,222 288,246 C332,262 356,232 346,196 C334,160 288,154 256,174 L244,218 '
            f'C286,210 302,222 296,248 C274,296 226,348 164,334 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Bold crimson stegosaur dorsal plates & belly stripes along the tail-neck
            f'<polygon points="330,248 370,236 352,276" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="344,202 384,186 362,226" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M182,272 L280,276 M184,304 L288,306" stroke="{c3}" stroke-width="9" stroke-linecap="round"/>',
            cel_shadow("M314,264 C332,306 312,344 256,356 C290,342 308,310 304,268 Z", 0.20),
            # Iconic giant armored Dunkleosteus fish head mounted right on the tail-tip!
            f'<path d="M98,176 C108,110 176,84 254,100 C298,110 326,144 316,192 C304,226 266,244 222,240 '
            f'L146,246 L112,216 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Armored bone-crest plates & crimson cheek-gill fins!
            f'<path d="M238,110 L282,82 L288,136 Z" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M248,184 C274,174 300,192 294,222 C272,232 248,224 244,202 Z" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            cel_highlight(176, 122, 34, 12, -16, 0.30),
            # Giant saw-tooth snapping prehistoric fish jaws!
            f'<path d="M104,196 L236,196 L220,236 L124,232 Z" fill="#1e293b" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<polygon points="116,196 130,218 144,196 160,220 176,196 192,218 208,196" fill="#f8fafc" stroke="{S}" stroke-width="3.5" stroke-linejoin="round"/>',
            f'<polygon points="132,232 146,214 162,232 178,214 194,234" fill="#f8fafc" stroke="{S}" stroke-width="3.5" stroke-linejoin="round"/>',
            # Bulging fierce yellow fish eye!
            f'<circle cx="174" cy="156" r="20" fill="{eye}" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="170" cy="156" r="8" fill="{S}"/><circle cx="166" cy="151" r="3.5" fill="#ffffff"/>',
        ]
        return s

    if dex == 883:  # Arctovish: upside-down glacial dunkleosteus fish head mounted on sleek pale-ice plesiosaur flipper body!
        s += [
            # Wide sweeping glacial plesiosaur side-flippers & pointed frozen tail
            f'<path d="M294,306 C362,298 424,322 436,356 C394,376 334,368 286,348 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M188,334 C128,334 86,364 90,398 C136,406 188,390 220,364 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M298,354 C354,364 394,394 378,416 C334,414 294,392 276,368 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Streamlined pale-ice plesiosaur body + frost spikes
            f'<path d="M158,274 C166,226 238,220 308,246 C366,268 386,322 356,362 C320,396 206,396 166,358 C148,338 148,304 158,274 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="282,240 308,208 320,252" fill="{c1}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="324,264 356,238 354,280" fill="{c1}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            cel_shadow("M348,284 C374,322 356,364 296,384 C326,366 346,332 340,290 Z", 0.16),
            # Iconic UPSIDE-DOWN armored glacial fish head (wide mouth on TOP, eyes near bottom chin!)
            f'<path d="M114,226 C112,162 152,118 220,114 C272,112 310,148 304,208 C298,254 252,282 192,282 '
            f'C146,282 116,262 114,226 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Crimson cheek-gill crests flaring near the bottom/back of the upside-down head
            f'<path d="M262,158 L314,132 L302,188 Z" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M254,228 L302,248 L272,272 Z" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Upside-down open jagged fish mouth right along the TOP brow of the head!
            f'<path d="M128,144 L244,126 L236,164 L132,174 Z" fill="#1e293b" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<polygon points="142,144 156,166 172,138 188,162 204,134 220,158 234,130" fill="#f8fafc" stroke="{S}" stroke-width="3.5" stroke-linejoin="round"/>',
            cel_highlight(196, 198, 28, 12, -14, 0.30),
            # Upside-down fierce yellow fish eye placed near the chin!
            f'<circle cx="174" cy="236" r="19" fill="{eye}" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="170" cy="238" r="7.5" fill="{S}"/><circle cx="166" cy="233" r="3" fill="#ffffff"/>',
            # Frosty seam line
            f'<path d="M188,282 L212,268 L236,286 L262,270" fill="none" stroke="{c2}" stroke-width="6" stroke-linecap="round"/>',
        ]
        return s

    if dex == 884:  # Duraludon: towering architectural skyscraper-alloy dragon + cobalt vents + glowing red radar-dome + blocky arms
        s += [
            # Sharp metallic skyscraper-fin tail sweeping back-right
            f'<polygon points="318,324 434,264 416,326 436,368 312,374" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="342,326 406,294 396,332 336,348" fill="{c2}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            # Heavy architectural steel pillar legs & angular clawed feet
            f'<polygon points="178,328 242,328 246,412 162,412" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="270,328 334,328 350,412 266,412" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="186,346 232,346 234,386 180,386" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<polygon points="280,346 326,346 332,386 278,386" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            # Tall faceted skyscraper-shard main body + cobalt-blue armor plates
            f'<polygon points="174,174 338,174 358,342 154,342" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="210,206 302,206 312,322 200,322" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M214,244 L298,244 M210,282 L302,282" stroke="{S}" stroke-width="5" opacity="0.5"/>',
            cel_shadow("M324,180 L338,174 L354,338 L314,338 Z", 0.20),
            # Massive angular blocky alloy arms with wide beveled claw-gauntlets!
            f'<polygon points="172,216 96,246 106,304 176,278" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="340,216 416,246 406,304 336,278" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="96,246 74,264 84,306 106,304" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="416,246 438,264 428,306 406,304" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Iconic sloped metallic spire-head crowned by a glowing red radar-dome!
            f'<polygon points="196,178 214,88 298,88 316,178" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M226,88 C230,58 282,58 286,88 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="116" r="14" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            cel_highlight(236, 134, 18, 8, -20, 0.34),
            # Sharp glowing alloy-dragon eyes & angular steel jaw
            *fierce_eyes(228, 284, 148, w=28, h=14, iris=eye, sclera="#ffffff"),
            f'<path d="M226,172 L242,164 L256,174 L270,164 L286,172" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 885:  # Dreepy: tiny sleek ghostly dart-amphibian + triangular arrowhead head + crimson cheek vents + fading tail!
        s += [
            # Long slender tapering ghostly-translucent curved tail sweeping behind
            f'<path d="M284,296 C356,310 416,282 434,226 C406,256 364,262 324,254 C350,218 334,196 302,216 L268,262 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M358,274 C394,266 418,248 430,228" fill="none" stroke="{c2}" stroke-width="7" opacity="0.7" stroke-linecap="round"/>',
            # Sleek floating slender body + tiny eager arms held forward
            f'<path d="M196,264 C194,316 226,350 278,340 C310,334 326,304 314,274 C298,250 242,242 196,264 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M204,284 L164,316 L176,332 L216,308 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M242,302 L220,342 L236,352 L262,318 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            cel_shadow("M308,278 C322,306 306,332 266,338 C292,326 306,304 300,280 Z", 0.18),
            # Iconic wide streamlined triangular stealth-dart head!
            f'<path d="M114,224 L224,132 L322,148 L292,202 L344,218 L254,274 C196,280 140,262 114,224 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Bright yellow chin-trim & ear-tips
            f'<polygon points="296,144 332,146 310,176" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="316,208 352,216 322,238" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Crimson forehead spot & sleek cheek vents!
            f'<circle cx="212" cy="176" r="10" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            f'<polygon points="236,216 286,204 276,226 232,232" fill="{c2}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            cel_highlight(192, 166, 26, 10, -34, 0.34),
            # Cute big glowing yellow eyes + happy tiny smile
            f'<ellipse cx="164" cy="212" rx="14" ry="16" fill="{eye}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="160" cy="212" r="6" fill="{S}"/><circle cx="156" cy="207" r="2.8" fill="#ffffff"/>',
            f'<ellipse cx="210" cy="222" rx="14" ry="16" fill="{eye}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="206" cy="222" r="6" fill="{S}"/><circle cx="202" cy="217" r="2.8" fill="#ffffff"/>',
            f'<path d="M158,246 Q180,260 202,248" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 886:  # Drakloak: aerodynamic stealth-jet caretaker + tiny happy Dreepy riding on its head + crimson tail fade!
        s += [
            # Long sweeping ghostly spectral tail curling dramatically with crimson fade
            f'<path d="M276,348 C354,376 426,334 422,262 C416,222 376,224 374,256 C374,294 338,318 286,314 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M254,322 C300,322 332,336 364,324 C324,366 280,368 250,350 Z" fill="{c1}" opacity="0.75"/>',
            # Slender hovering dragon torso with crimson racing belly bands & tiny legs
            f'<path d="M214,228 C192,276 202,344 256,368 C306,350 318,284 294,228 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M216,276 L296,276 M222,312 L292,312" stroke="{c2}" stroke-width="11" stroke-linecap="round"/>',
            cel_shadow("M292,238 C312,288 300,342 256,364 C284,344 298,296 286,242 Z", 0.18),
            # Folded delicate three-clawed stealth arms
            f'<path d="M214,252 L162,286 L186,312 L222,282 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M298,252 L350,286 L326,312 L290,282 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Aerodynamic boomerang swept-wing head!
            f'<path d="M108,186 L256,144 L404,186 L346,214 L256,244 L166,214 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="108,186 156,174 166,204 128,202" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<polygon points="404,186 356,174 346,204 384,202" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            # Iconic tiny happy Dreepy riding snugly on top of Drakloak's head!
            f'<path d="M206,142 L256,96 L306,142 L286,158 L226,158 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="282,118 318,108 302,138" fill="{c3}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<circle cx="240" cy="134" r="7.5" fill="{eye}" stroke="{S}" stroke-width="3.5"/>',
            f'<circle cx="272" cy="134" r="7.5" fill="{eye}" stroke="{S}" stroke-width="3.5"/>',
            f'<circle cx="238" cy="132" r="2.5" fill="{S}"/><circle cx="270" cy="132" r="2.5" fill="{S}"/>',
            cel_highlight(236, 174, 24, 8, -14, 0.28),
            # Drakloak's fierce glowing stealth eyes & yellow cheek-marks
            *fierce_eyes(220, 292, 198, w=32, h=16, iris=eye, sclera="#fef08a"),
            f'<path d="M236,226 Q256,238 276,226" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 887:  # Dragapult: supersonic stealth-bomber ghost dragon + twin Dreepy missile-bay horns + sweeping crimson/yellow tail!
        s += [
            # Colossal sweeping serpentine ghostly tail arcing dramatically behind with vibrant crimson/yellow tip!
            f'<path d="M276,342 C368,376 446,320 434,234 C422,190 380,196 382,236 C384,284 344,312 284,306 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M272,312 C320,316 356,310 384,276 C370,336 322,366 268,348 Z" fill="{c1}" opacity="0.8"/>',
            # Slender hovering stealth torso + glowing chest-chevron markings
            f'<path d="M214,218 C196,274 206,348 256,386 C306,348 316,274 298,218 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="224,254 256,276 288,254 282,276 256,296 230,276" fill="{c2}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<polygon points="230,304 256,324 282,304 276,324 256,342 236,324" fill="{c2}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            cel_shadow("M296,228 C312,280 298,342 256,382 C284,350 298,292 288,234 Z", 0.20),
            # Sleek folded clawed dragon forelimbs
            f'<path d="M214,248 L156,282 L182,310 L220,278 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M298,248 L356,282 L330,310 L292,278 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Iconic ultra-wide supersonic B-2 stealth-bomber triangular head with twin hollow missile-bay ear-horns!
            f'<path d="M62,158 L194,104 L256,128 L318,104 L450,158 L374,196 L256,232 L138,196 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Crimson/yellow supersonic horn-tips & stealth vents
            f'<polygon points="62,158 144,124 156,174 96,178" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="450,158 368,124 356,174 416,178" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Iconic twin tiny Dreepy missile-noses loaded inside the left & right wing-horn launchers!
            f'<ellipse cx="116" cy="158" rx="18" ry="12" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="110" cy="156" r="4" fill="{S}"/>',
            f'<ellipse cx="396" cy="158" rx="18" ry="12" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="402" cy="156" r="4" fill="{S}"/>',
            # Forehead yellow stealth-diamond & specular sheen
            f'<polygon points="256,136 270,158 256,176 242,158" fill="{c3}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            cel_highlight(212, 146, 26, 8, -22, 0.30),
            # Piercing fierce Dragapult eyes & smug grin
            *fierce_eyes(218, 294, 184, w=34, h=16, iris=eye, sclera="#fef08a"),
            f'<path d="M234,212 Q256,226 278,212" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 888:  # Zacian: legendary heroic cyan wolf + twin flowing magenta ribbon-braids + golden armor + legendary sword in jaws!
        s += [
            # Flowing magenta-pink & cyan royal wolf tail sweeping behind
            f'<path d="M318,284 C382,258 432,202 418,144 C394,166 376,204 348,224 C368,186 356,158 334,178 L296,258 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Sleek muscular cyan wolf legs with golden armor leg-guards
            f'<path d="M180,308 L156,410 L198,412 L218,322 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M232,312 L220,410 L262,412 L266,322 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M300,308 L322,410 L364,412 L338,312 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="158,368 202,368 198,402 156,402" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="316,368 360,368 364,402 322,402" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Regal cyan wolf torso + sculpted golden winged shoulder-plates!
            f'<path d="M168,236 C174,196 244,194 316,224 C346,248 350,306 318,326 C268,342 190,336 168,296 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M168,232 L252,208 L294,254 L236,288 L166,274 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            cel_shadow("M324,242 C346,278 336,314 294,328 C314,310 326,280 316,246 Z", 0.18),
            # Twin iconic long flowing magenta braided cheek-ribbons sweeping dramatically back!
            f'<path d="M224,186 C284,184 352,162 406,112 C384,158 342,204 264,214 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M214,206 C274,220 344,226 398,200 C366,238 312,254 244,238 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Noble cyan wolf head + tall pointed ears + golden warrior brow-crest
            f'<polygon points="164,138 148,74 198,118" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="224,132 254,74 258,128" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M138,184 C144,132 184,110 226,118 C258,128 266,166 250,204 C228,226 172,226 138,184 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="166,126 206,104 236,132 204,148" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            cel_highlight(190, 146, 18, 8, -20, 0.30),
            # Iconic legendary golden-and-cyan broadsword held fiercely in Zacian's jaws!
            f'<polygon points="74,200 324,188 358,200 324,214 74,212" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="104,198 312,194 334,200 312,208 104,206" fill="{c1}" opacity="0.72"/>',
            f'<rect x="112" y="176" width="16" height="52" rx="6" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            # Fierce noble legendary wolf eyes
            *fierce_eyes(172, 224, 166, w=28, h=14, iris=eye, sclera="#ffffff"),
        ]
        return s

    if dex == 889:  # Zamazenta: legendary armored crimson shield-wolf + monumental golden-crimson winged mane-shield + navy braids!
        s += [
            # Plumed navy-and-crimson royal tail sweeping behind
            f'<path d="M330,286 C394,264 434,212 420,158 C392,184 374,218 338,244 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Powerful armored wolf legs with navy fur & gold greaves
            f'<path d="M174,316 L152,412 L198,414 L216,326 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M234,322 L226,412 L268,414 L272,326 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M304,314 L326,412 L370,414 L344,316 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="154,370 202,370 198,402 152,402" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="322,370 366,370 370,402 326,402" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Broad crimson-armored lupine torso
            f'<path d="M168,236 C174,196 250,196 326,226 C356,252 356,310 322,330 C270,346 190,342 168,298 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_shadow("M328,244 C350,280 340,318 298,332 C318,314 330,284 320,248 Z", 0.20),
            # Iconic monumental golden-and-crimson winged crest-shield framing Zamazenta's shoulders & neck!
            f'<path d="M108,166 L184,126 L256,144 L328,126 L364,186 L332,298 L236,348 L142,298 Z" fill="{c3}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M132,184 L194,154 L236,166 L296,154 L334,196 L306,278 L236,318 L164,278 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M160,214 L236,246 L306,214 M236,246 L236,314" fill="none" stroke="{c3}" stroke-width="8" stroke-linecap="round"/>',
            # Sweeping royal-blue mane braids streaming back off the shield
            f'<path d="M294,148 C346,136 392,118 416,92 C398,136 362,172 310,184 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Regal crimson wolf head + tall pointed ears & golden crest centered inside the shield-collar!
            f'<polygon points="184,148 164,84 216,126" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="274,148 298,84 248,126" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M174,196 C174,144 202,124 236,124 C270,124 298,144 298,196 C296,232 268,252 236,254 C204,252 176,232 174,196 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="212,134 236,104 260,134 236,152" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            cel_highlight(214, 152, 18, 8, -18, 0.28),
            # Fierce noble wolf eyes & proud snout
            *fierce_eyes(206, 266, 184, w=28, h=14, iris=eye, sclera="#ffffff"),
            f'<polygon points="226,208 246,208 236,218" fill="{S}"/>',
            f'<path d="M214,228 Q236,238 258,228" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 890:  # Eternatus: cosmic skeletal alien dragon + blazing hexagonal Dynamax energy core + five-clawed skeletal wings!
        s += [
            # Sweeping jagged five-clawed cosmic skeletal wings fanning symmetrically wide!
            f'<path d="M206,244 L106,154 L132,208 L68,202 L126,248 L72,276 L140,282 L100,328 L194,296 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M306,244 L406,154 L380,208 L444,202 L386,248 L440,276 L372,282 L412,328 L318,296 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Glowing crimson-pink energy veins racing through the skeletal wing-blades
            f'<path d="M188,256 L112,174 M186,268 L84,214 M188,280 L94,274" stroke="{c3}" stroke-width="5.5" stroke-linecap="round"/>',
            f'<path d="M324,256 L400,174 M326,268 L428,214 M324,280 L418,274" stroke="{c3}" stroke-width="5.5" stroke-linecap="round"/>',
            # Coiling jagged skeletal spine-tail sweeping below
            f'<path d="M240,342 L222,388 L256,422 L290,388 L272,342 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="246,356 256,404 266,356" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            # Blazing hexagonal Dynamax cosmic energy core pulsing inside Eternatus's ribcage!
            f'<polygon points="256,210 306,240 306,304 256,334 206,304 206,240" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="256,228 288,248 288,296 256,316 224,296 224,248" fill="{c3}" opacity="0.85"/>',
            cel_highlight(242, 254, 16, 10, -24, 0.40),
            # Skeletal angular ribcage bars clamping over the blazing core
            f'<path d="M190,236 L232,258 L190,282 M322,236 L280,258 L322,282 M200,308 L240,296 M312,308 L272,296" '
            f'fill="none" stroke="{c1}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M190,236 L232,258 L190,282 M322,236 L280,258 L322,282" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
            # Long segmented alien spine-neck & sharp horned crystalline alien-dragon skull!
            f'<polygon points="236,214 246,164 266,164 276,214" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="190,118 148,72 222,96 256,58 290,96 364,72 322,118 296,174 256,196 216,174" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="216,120 256,96 296,120 278,162 256,178 234,162" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            # Glowing alien slit eyes & crystal jaw fangs
            f'<polygon points="212,134 246,144 236,156 210,148" fill="{eye}" stroke="{S}" stroke-width="3.5" stroke-linejoin="round"/>',
            f'<polygon points="300,134 266,144 276,156 302,148" fill="{eye}" stroke="{S}" stroke-width="3.5" stroke-linejoin="round"/>',
            f'<polygon points="232,174 242,196 252,176 260,176 270,196 280,174" fill="{c3}" stroke="{S}" stroke-width="3.5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 891:  # Kubfu: earnest martial-arts bear cub + long flowing white headband ribbon + kung-fu stance!
        s += [
            # Iconic long flowing snowy-white martial-arts headband ribbon streaming dynamically right!
            f'<path d="M292,158 C344,132 396,138 424,164 C394,174 358,176 318,186 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M288,174 C346,172 394,188 414,218 C378,218 342,208 298,196 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Sturdy kung-fu stance legs with dark-brown martial-arts fur shorts
            f'<path d="M204,336 L176,406 L224,410 L246,352 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M308,336 L336,406 L288,410 L266,352 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Compact martial-arts bear torso + snowy-white chest-bib & waist-band
            f'<ellipse cx="256" cy="306" rx="64" ry="66" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M208,266 Q256,282 304,266 L296,330 Q256,348 216,330 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<path d="M196,326 Q256,346 316,326 L312,356 Q256,374 200,356 Z" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            cel_shadow("M314,274 C324,316 300,362 256,368 C288,358 308,326 308,278 Z", 0.18),
            # Kung-fu bear arms: left fist raised in guard, right fist chambered ready to strike!
            f'<path d="M202,268 L138,246 L128,278 L194,302 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="132" cy="260" r="22" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            f'<path d="M310,276 L362,298 L350,328 L298,308 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="358" cy="312" r="22" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            # Fluffy rounded bear ears & earnest round bear head + white brow-band!
            f'<circle cx="192" cy="144" r="26" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="192" cy="146" r="12" fill="{c2}"/>',
            f'<circle cx="320" cy="144" r="26" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="320" cy="146" r="12" fill="{c2}"/>',
            f'<circle cx="256" cy="196" r="66" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            # Iconic snowy-white forehead martial-arts fur-band!
            f'<path d="M192,174 Q256,148 320,174 L318,194 Q256,174 194,194 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            cel_highlight(234, 152, 20, 8, -18, 0.28),
            # White muzzle + determined furrowed eyebrows & focused eyes!
            f'<ellipse cx="256" cy="224" rx="34" ry="24" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            f'<polygon points="246,214 266,214 256,224" fill="{S}"/>',
            f'<path d="M236,236 Q256,244 276,236" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
            *cute_eyes(226, 286, 198, r=10.5, iris=eye, sclera="#ffffff"),
            f'<path d="M208,182 L242,192 M304,182 L270,192" stroke="{S}" stroke-width="6.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 892:  # Urshifu: towering martial-arts master bear + spiky white shoulder-mane + flying headband + karate strike pose!
        s += [
            # Flowing snowy-white forehead headband ribbons flying dynamically right
            f'<path d="M286,126 C348,96 404,106 432,138 C394,148 354,148 308,156 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Muscular charcoal-black karate stance legs with white ankle wraps
            f'<path d="M194,328 L156,412 L212,414 L240,342 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M318,328 L356,412 L300,414 L272,342 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<rect x="164" y="380" width="44" height="16" rx="4" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<rect x="304" y="380" width="44" height="16" rx="4" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            # Broad muscular martial-arts torso + snowy-white waist sash-belt!
            f'<path d="M174,218 C164,274 184,344 256,352 C328,344 348,274 338,218 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M188,304 Q256,324 324,304 L320,334 Q256,354 192,334 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            cel_shadow("M332,226 C344,278 326,338 256,350 C296,338 324,296 322,232 Z", 0.22),
            # Dramatic spiked snowy-white shoulder-mane & chest-fur framing Urshifu's broad shoulders!
            f'<path d="M124,214 L172,184 L208,216 L256,192 L304,216 L340,184 L388,214 L344,256 L296,246 L256,274 L216,246 L168,256 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Iconic dynamic martial-arts strike arms (huge left thrust punch + right guard fist)!
            f'<path d="M176,244 L106,248 L108,288 L184,284 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<circle cx="102" cy="268" r="30" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M84,254 L118,254 M84,270 L118,270" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
            f'<path d="M336,246 L396,282 L378,314 L322,286 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<circle cx="394" cy="298" r="28" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            # Rugged bear head + spiky black ears + iconic white V-brow headband!
            f'<polygon points="196,136 168,86 226,114" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="316,136 344,86 286,114" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M192,168 C192,118 220,104 256,104 C292,104 320,118 320,168 C318,208 290,228 256,230 C222,228 194,208 192,168 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M192,148 L256,166 L320,148 L314,126 L256,144 L198,126 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="198" rx="34" ry="24" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            cel_highlight(236, 118, 18, 7, -14, 0.24),
            # Fierce golden-amber martial-arts eyes & snarling snout
            *fierce_eyes(226, 286, 166, w=28, h=14, iris=eye, sclera="#fef08a"),
            f'<polygon points="246,188 266,188 256,198" fill="{S}"/>',
            f'<path d="M234,210 Q256,218 278,210" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 893:  # Zarude: fierce rogue jungle-vine monkey + jet-black fur + lush green thorny vines coiled on wrists, neck & tail!
        s += [
            # Long whipping emerald-vine-wrapped monkey tail curving high right!
            f'<path d="M312,334 C384,334 426,274 406,210 C392,174 352,180 356,214 C362,256 346,294 304,302 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M324,316 C374,310 404,272 394,224" fill="none" stroke="{c2}" stroke-width="11" stroke-linecap="round"/>',
            f'<polygon points="396,216 420,204 404,234" fill="{c2}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            # Crouched muscular simian legs & gripping feet
            f'<path d="M196,332 L162,408 L216,412 L240,348 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M316,332 L350,408 L296,412 L272,348 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Muscular hunched rogue monkey torso + spiky black shoulder-tufts
            f'<path d="M180,224 C170,282 188,348 256,356 C324,348 342,282 332,224 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="184,228 134,194 166,248 142,266 188,266" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="328,228 378,194 346,248 370,266 324,266" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Thick emerald-green vine scarf coiled around Zarude's neck!
            f'<path d="M196,228 Q256,262 316,228 L312,258 Q256,288 200,258 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            cel_shadow("M326,236 C338,284 320,342 256,354 C294,342 320,300 318,242 Z", 0.22),
            # Massive vine-wrapped simian forearms & clawed fists!
            f'<path d="M184,256 L112,306 L138,344 L202,296 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M328,256 L400,306 L374,344 L310,296 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M132,292 L166,324 M152,276 L184,308 M380,292 L346,324 M360,276 L328,308" stroke="{c2}" stroke-width="11" stroke-linecap="round"/>',
            f'<circle cx="118" cy="328" r="22" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="394" cy="328" r="22" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            # Fierce rogue monkey head + pointed ears + crimson eye-mask!
            f'<polygon points="196,158 148,118 186,188" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="316,158 364,118 326,188" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M190,180 C190,126 220,108 256,108 C292,108 322,126 322,180 C320,218 292,238 256,240 C220,238 192,218 190,180 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M196,162 Q256,144 316,162 L308,194 Q256,182 204,194 Z" fill="{c3}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            cel_highlight(236, 126, 20, 8, -16, 0.24),
            # Fierce glowing eyes + grinning fanged monkey snout!
            *fierce_eyes(226, 286, 174, w=30, h=16, iris=eye, sclera="#fef08a"),
            f'<path d="M220,210 Q256,232 292,210" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
            f'<polygon points="228,214 236,228 244,216" fill="#ffffff"/><polygon points="284,214 276,228 268,216" fill="#ffffff"/>',
        ]
        return s

    if dex == 894:  # Regieleki: high-voltage electric titan + 7-dot cyan X-braille face + insulating rings + massive lightning-bolt arms!
        s += [
            # Colossal crackling jagged lightning-bolt energy arms sweeping wide left & right!
            f'<polygon points="184,244 128,154 114,204 54,142 98,256 64,264 134,322 146,274 188,284" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="328,244 384,154 398,204 458,142 414,256 448,264 378,322 366,274 324,284" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Cyan electric insulating wrist-rings clamping onto the lightning arms
            f'<ellipse cx="164" cy="264" rx="16" ry="30" transform="rotate(14 164 264)" fill="{c2}" stroke="{S}" stroke-width="6.5"/>',
            f'<ellipse cx="348" cy="264" rx="16" ry="30" transform="rotate(-14 348 264)" fill="{c2}" stroke="{S}" stroke-width="6.5"/>',
            # Twin pointed hovering lightning-spark legs below
            f'<polygon points="214,344 234,344 218,414 198,384" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="298,344 278,344 294,414 314,384" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Floating golden high-voltage oval titan core
            f'<ellipse cx="256" cy="256" rx="84" ry="96" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            cel_shadow("M334,218 C346,278 320,342 256,350 C296,338 326,294 326,226 Z", 0.18),
            cel_highlight(222, 198, 28, 14, -26, 0.36),
            # Iconic cyan insulating collar-band & crown-crest arcs wrapping Regieleki's orb!
            f'<path d="M174,284 Q256,318 338,284 L330,318 Q256,350 182,318 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="222,168 256,118 290,168 256,154" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Iconic 7-dot cyan X-pattern Regieleki braille eyes right across center face!
            f'<circle cx="256" cy="242" r="11" fill="{eye}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="230" cy="222" r="10" fill="{eye}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="282" cy="222" r="10" fill="{eye}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="206" cy="204" r="9.5" fill="{eye}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="306" cy="204" r="9.5" fill="{eye}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="230" cy="264" r="10" fill="{eye}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="282" cy="264" r="10" fill="{eye}" stroke="{S}" stroke-width="4.5"/>',
            # Crisp inner white energy glints in braille dots
            f'<circle cx="253" cy="239" r="3" fill="{c3}"/><circle cx="227" cy="219" r="2.8" fill="{c3}"/><circle cx="279" cy="219" r="2.8" fill="{c3}"/>',
        ]
        return s

    if dex == 895:  # Regidrago: primordial dragon-energy titan + 7-dot Y-braille core + colossal obsidian dragon-skull jaw arms!
        s += [
            # Compact obsidian dragon legs below core
            f'<polygon points="204,344 242,344 236,410 192,410" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="270,344 308,344 320,410 276,410" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Colossal LEFT arm = armored obsidian dragon UPPER SKULL with sweeping horns & sharp fangs!
            f'<path d="M188,204 L112,138 L80,104 L98,176 L58,206 L76,274 L138,298 L190,284 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="94,274 114,316 132,286 154,318 168,284" fill="{eye}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<polygon points="104,196 142,208 134,226 102,218" fill="{c1}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            # Colossal RIGHT arm = armored obsidian dragon LOWER JAW with upward-curving fangs!
            f'<path d="M324,224 L436,196 L454,264 L394,316 L322,296 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="348,220 364,186 382,214 402,182 418,206" fill="{eye}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<path d="M342,262 L428,244" stroke="{c1}" stroke-width="7" stroke-linecap="round"/>',
            # Glowing crimson primordial dragon-energy core orb!
            f'<circle cx="256" cy="258" r="88" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            cel_shadow("M336,222 C350,278 322,340 256,344 C296,334 328,292 328,230 Z", 0.22),
            cel_highlight(224, 202, 26, 12, -24, 0.32),
            # Jagged black dragon-horn crown atop core
            f'<polygon points="214,178 194,132 238,162 256,124 274,162 318,132 298,178" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Iconic 7-dot Y-shaped Regidrago braille eyes across center!
            f'<circle cx="256" cy="256" r="10.5" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="256" cy="284" r="10.5" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="256" cy="310" r="10" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="230" cy="236" r="10" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="282" cy="236" r="10" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="206" cy="216" r="9.5" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="306" cy="216" r="9.5" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="253" cy="253" r="3" fill="#ffffff"/><circle cx="227" cy="233" r="2.8" fill="#ffffff"/><circle cx="279" cy="233" r="2.8" fill="#ffffff"/>',
        ]
        return s

    if dex == 896:  # Glastrier: regal blizzard war-horse + faceted glacial-cyan ice-mask helmet + jagged icicle mane & crystal hooves!
        s += [
            # Sweeping jagged frost-crystal horse tail flaring right
            f'<path d="M332,262 L428,214 L394,264 L440,282 L378,314 L412,334 L332,318 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Powerful white stallion legs encased in heavy faceted glacial-cyan ice-crystal boots!
            f'<path d="M174,306 L146,408 L194,412 L216,322 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M236,314 L224,410 L266,412 L274,324 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M306,306 L332,408 L378,412 L344,312 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="142,364 198,360 200,412 138,412" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<polygon points="222,368 268,366 270,412 220,412" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="326,364 382,360 384,412 324,412" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Broad snowy-white muscular steed torso & arched neck
            f'<path d="M162,256 C164,212 238,208 324,234 C358,254 358,312 322,330 C268,346 188,342 162,298 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M168,266 L186,154 L250,162 L248,256 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_shadow("M330,248 C354,282 342,320 296,332 C318,314 330,286 320,252 Z", 0.16),
            # Jagged crystalline icicle-mane sweeping along neck!
            f'<polygon points="228,134 294,104 268,154 316,144 276,192 318,198 256,236 226,182" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="244,148 286,126 266,164" fill="{c3}" opacity="0.7"/>',
            # Proud equine head armored with iconic faceted ice-crystal mask helmet & horn!
            f'<polygon points="184,124 198,66 226,112" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M126,196 L156,126 L236,118 L254,174 L212,216 L138,218 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="124,186 164,118 228,118 194,166 132,202" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<polygon points="154,126 112,92 178,118" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            cel_highlight(174, 144, 18, 8, -32, 0.42),
            # Fierce icy-blue steed eye peering sharply under the glacial visor!
            f'<polygon points="168,166 208,158 202,178 172,180" fill="#ffffff" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<circle cx="186" cy="170" r="6" fill="{eye}"/><circle cx="184" cy="168" r="2.2" fill="#ffffff"/>',
        ]
        return s

    if dex == 897:  # Spectrier: haunting phantom shadow-horse + ethereal purple billowing ghost mane & tail + spectral hoof-wisps!
        s += [
            # Billowing ethereal royal-purple spectral ghost-tail floating upward!
            f'<path d="M324,256 C384,232 432,184 426,128 C396,154 388,186 356,204 C382,164 366,140 342,164 C326,184 316,218 308,242 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M342,232 C384,212 412,176 414,146" fill="none" stroke="{c3}" stroke-width="6" stroke-linecap="round"/>',
            # Slender dark spectral steed legs floating with purple flame-hooves!
            f'<path d="M180,308 L156,400 L186,404 L212,320 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M238,314 L228,402 L256,404 L268,322 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M308,308 L336,400 L366,404 L338,312 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M148,392 C142,414 176,422 192,404 C188,386 160,382 148,392 Z" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            f'<path d="M222,394 C216,416 250,422 264,404 C260,388 232,384 222,394 Z" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            f'<path d="M328,392 C322,414 356,422 372,404 C368,386 340,382 328,392 Z" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            # Lithe graceful midnight-black phantom horse body & slender arched neck
            f'<path d="M168,262 C172,216 244,210 322,236 C352,254 350,308 318,324 C266,340 192,336 168,296 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M174,264 L188,150 L242,158 L240,256 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_shadow("M326,250 C346,282 336,316 294,328 C314,312 326,286 318,254 Z", 0.22),
            # Ethereal billowing purple phantom mane & glowing floating crown-wisp!
            f'<path d="M222,126 C268,94 316,102 328,136 C292,146 284,168 314,186 C276,204 252,218 232,238 L220,162 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M236,144 C268,124 294,126 306,140" fill="none" stroke="{c3}" stroke-width="5.5" stroke-linecap="round"/>',
            # Slender haunting horse head + tall swept shadow ears + glowing lilac brow-wisp
            f'<polygon points="186,128 192,72 222,114" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="214,124 236,78 242,122" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M122,194 L158,128 L234,122 L248,174 L208,212 L134,214 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<circle cx="176" cy="140" r="10" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            cel_highlight(192, 152, 16, 7, -24, 0.24),
            # Haunting pale half-lidded phantom eye!
            f'<path d="M164,174 Q186,164 206,174 Q186,188 164,174 Z" fill="{eye}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<circle cx="184" cy="175" r="5" fill="{c2}"/><circle cx="182" cy="173" r="2" fill="#ffffff"/>',
        ]
        return s

    if dex == 898:  # Calyrex: High King psychic-grass hare + colossal floating emerald-and-white 3-lobed bud crown + leafy cape & cyan gem!
        s += [
            # Iconic colossal floating 3-lobed royal flower-bud crown towering high atop Calyrex!
            f'<path d="M158,196 C116,148 128,84 184,78 C206,76 226,96 232,118 C236,68 276,68 280,118 '
            f'C286,96 306,76 328,78 C384,84 396,148 354,196 C324,224 188,224 158,196 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Glowing snowy-white & cyan psychic energy veins inside the gigantic royal bud!
            f'<path d="M174,176 C158,140 176,104 208,108 C222,126 228,154 226,188 Z" fill="{c2}" opacity="0.88" stroke="{S}" stroke-width="4.5"/>',
            f'<path d="M338,176 C354,140 336,104 304,108 C290,126 284,154 286,188 Z" fill="{c2}" opacity="0.88" stroke="{S}" stroke-width="4.5"/>',
            f'<path d="M236,186 C234,132 244,90 256,88 C268,90 278,132 276,186 Z" fill="{c3}" opacity="0.72" stroke="{S}" stroke-width="4.5"/>',
            cel_highlight(212, 114, 18, 9, -28, 0.36),
            cel_shadow("M358,128 C382,160 364,202 316,216 C340,198 358,166 352,132 Z", 0.18),
            # Delicate slender green legs & dainty hooves
            f'<path d="M232,336 L220,410 L240,412 L250,342 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M280,336 L292,410 L272,412 L262,342 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Billowing royal emerald leafy mantle-collar & glowing cyan chest-orb!
            f'<path d="M196,266 L150,298 L192,318 L184,358 L256,342 L328,358 L320,318 L362,298 L316,266 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="296" r="18" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="250" cy="290" r="5" fill="#ffffff" opacity="0.75"/>',
            # Long slender white hare-ears poking gracefully from under the giant bud crown
            f'<path d="M224,228 L178,196 L194,236 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M288,228 L334,196 L318,236 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Tiny regal white hare face with serene noble eyes & dainty paws
            f'<ellipse cx="256" cy="244" rx="44" ry="34" fill="{c2}" stroke="{S}" stroke-width="7.5"/>',
            *cute_eyes(236, 276, 244, r=8.5, iris=eye, sclera="#ffffff"),
            f'<path d="M248,262 Q256,268 264,262" fill="none" stroke="{S}" stroke-width="4" stroke-linecap="round"/>',
        ]
        return s

    if dex == 899:  # Wyrdeer: majestic Hisuian elder-stag + grand curved black antlers cradling psychic orbs + billowing cloud-like white beard!
        s += [
            # Towering grand symmetrical curved black antlers cradling two dark psychic orbs!
            f'<path d="M228,154 C186,136 144,104 128,62 C158,76 184,96 204,114 C184,82 192,58 214,62 C214,88 228,118 242,142 Z" '
            f'fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M284,154 C326,136 368,104 384,62 C354,76 328,96 308,114 C328,82 320,58 298,62 C298,88 284,118 270,142 Z" '
            f'fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="176" cy="112" r="20" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="336" cy="112" r="20" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="170" cy="106" r="5" fill="#ffffff" opacity="0.65"/>',
            f'<circle cx="330" cy="106" r="5" fill="#ffffff" opacity="0.65"/>',
            # Fluffy white elder-stag tail & slender legs with snowy fur-cuffs and black hooves
            f'<ellipse cx="354" cy="276" rx="26" ry="22" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            f'<path d="M188,320 L172,408 L206,410 L220,328 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M240,324 L232,408 L264,410 L268,328 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M302,320 L318,408 L352,410 L334,324 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="188" cy="378" rx="22" ry="14" fill="{c1}" stroke="{S}" stroke-width="5.5"/>',
            f'<ellipse cx="334" cy="378" rx="22" ry="14" fill="{c1}" stroke="{S}" stroke-width="5.5"/>',
            # Proud slate-grey stag torso
            f'<path d="M174,264 C178,224 248,220 324,244 C354,262 354,316 322,332 C268,348 196,344 174,304 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_shadow("M328,256 C350,286 338,322 296,334 C316,318 328,290 320,260 Z", 0.18),
            # Lavish billowing cloud-like snowy-white beard cascading down its chest!
            f'<path d="M186,214 C156,238 158,284 188,308 C200,336 244,344 268,322 C298,324 316,294 304,264 C320,242 308,214 276,208 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M196,266 Q234,284 268,266 M206,296 Q238,312 266,294" fill="none" stroke="{S}" stroke-width="4.5" opacity="0.4" stroke-linecap="round"/>',
            # Noble elder-stag head + fluffy white elder-eyebrows + golden eyes!
            f'<ellipse cx="256" cy="186" rx="58" ry="48" fill="{c2}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M196,172 Q226,148 256,166 Q286,148 316,172 C304,186 276,184 256,176 C236,184 208,186 196,172 Z" fill="{c1}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            cel_highlight(236, 152, 18, 8, -16, 0.28),
            *fierce_eyes(228, 284, 188, w=28, h=14, iris=eye, sclera="#ffffff"),
            f'<ellipse cx="256" cy="212" rx="14" ry="9" fill="{c3}"/>',
        ]
        return s

    if dex == 900:  # Kleavor: ferocious Hisuian obsidian-axe mantis + colossal chipped-obsidian battle-axe forearms + rock armor!
        s += [
            # Jagged armored mantis abdomen & translucent wing-stubs behind
            f'<path d="M214,324 L176,386 L256,416 L336,386 L298,324 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M204,358 L308,358 M218,384 L294,384" stroke="{c3}" stroke-width="7" stroke-linecap="round"/>',
            # Sturdy clawed mantis legs bracing wide
            f'<path d="M206,338 L154,394 L184,412 L226,362 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M306,338 L358,394 L328,412 L286,362 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Rugged ochre-tan armored thorax + dark obsidian pauldrons & cream rib-plates
            f'<polygon points="196,214 316,214 334,326 256,348 178,326" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="154,196 214,204 202,258 148,244" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="358,196 298,204 310,258 364,244" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="220,236 292,236 284,316 256,332 228,316" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            cel_shadow("M312,222 L332,324 L256,346 C288,334 314,296 312,222 Z", 0.20),
            # TWO COLOSSAL JAGGED CHIPPED-OBSIDIAN BATTLE-AXE FOREARMS!
            f'<path d="M162,244 L102,216 L66,144 L54,234 L82,318 L142,306 L168,266 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M350,244 L410,216 L446,144 L458,234 L430,318 L370,306 L344,266 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Sharp pale-chipped flint-blade cutting edges along both axes!
            f'<path d="M74,164 L64,234 L86,304" fill="none" stroke="{c3}" stroke-width="8" stroke-linecap="round"/>',
            f'<path d="M438,164 L448,234 L426,304" fill="none" stroke="{c3}" stroke-width="8" stroke-linecap="round"/>',
            # Fierce armored insectoid head crowned with jagged obsidian rock-horns & chin-beard!
            f'<polygon points="204,132 184,78 238,112 256,66 274,112 328,78 308,132" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="200,132 312,132 318,194 256,226 194,194" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="222,196 256,238 290,196 256,214" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            cel_highlight(236, 146, 18, 7, -14, 0.26),
            *fierce_eyes(226, 286, 168, w=30, h=16, iris=eye, sclera="#fef08a"),
        ]
        return s

    if dex == 901:  # Ursaluna: colossal peat-armored Hisuian bear + shaggy tan cloud-armor back + iconic golden full-moon forehead!
        s += [
            # Massive heavy clawed bear legs in a grounded four-legged stance
            f'<path d="M126,310 L114,404 L182,408 L192,324 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M210,322 L204,408 L266,410 L270,326 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M316,310 L328,404 L394,408 L380,322 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Sharp pale bear claws on front & rear paws
            f'<path d="M124,404 L118,418 M146,406 L144,420 M168,406 L168,420 M336,404 L334,418 M360,406 L360,420" stroke="{c3}" stroke-width="6.5" stroke-linecap="round"/>',
            # Colossal hulking muddy-brown bear torso + stubby rounded bear tail
            f'<circle cx="388" cy="272" r="24" fill="{c2}" stroke="{S}" stroke-width="7.5"/>',
            f'<path d="M116,264 C112,174 188,136 276,144 C354,152 400,204 394,284 C390,340 338,358 256,358 C174,358 118,332 116,264 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Iconic billowing cloud-shaped tan peat-armor plates across Ursaluna's back & shoulders!
            f'<path d="M158,176 C174,132 232,120 272,144 C308,124 366,144 374,192 C394,218 374,264 332,262 C302,282 246,280 218,256 '
            f'C176,264 144,224 158,176 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_shadow("M376,220 C398,274 378,338 308,354 C346,336 376,294 372,226 Z", 0.20),
            # Massive rounded bear head + rounded bear ears + iconic golden FULL MOON forehead mark!
            f'<circle cx="144" cy="176" r="24" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="244" cy="176" r="24" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="194" cy="236" rx="74" ry="64" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            # Iconic glowing golden Full Moon disc on forehead framed by bushy peat-cloud eyebrows!
            f'<circle cx="194" cy="204" r="22" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            f'<path d="M132,226 C144,208 172,212 184,228 C166,238 142,238 132,226 Z" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<path d="M256,226 C244,208 216,212 204,228 C222,238 246,238 256,226 Z" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            cel_highlight(174, 188, 16, 7, -18, 0.28),
            # Broad tan snout + growling mouth & fierce glowing red eyes
            f'<ellipse cx="194" cy="266" rx="40" ry="26" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<polygon points="180,252 208,252 194,264" fill="{S}"/>',
            f'<path d="M168,276 Q194,288 220,276" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
            *fierce_eyes(164, 224, 236, w=26, h=14, iris=eye, sclera="#fef08a"),
        ]
        return s

    if dex == 902:  # Basculegion: haunted Hisuian warrior-bass + tattered ghostly spectral fin-plumes + razor underbite!
        s += [
            # Colossal billowing tattered ghostly spectral tail-fin & soul-wisps surging right!
            f'<path d="M276,246 C332,202 384,126 438,118 C416,174 396,204 446,216 C402,256 392,276 440,314 '
            f'C388,334 348,324 316,356 C306,320 294,296 270,288 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M322,226 C356,196 388,162 418,144 M326,266 C366,256 394,242 422,224 M322,298 C358,302 390,308 418,312" '
            f'fill="none" stroke="{c3}" stroke-width="5.5" opacity="0.65" stroke-linecap="round"/>',
            # Floating spectral soul-wisp orbs trailing behind
            f'<circle cx="430" cy="166" r="10" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="418" cy="348" r="11" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            # Spiked dorsal & pectoral warrior-bass fins
            f'<polygon points="184,186 244,122 276,178 308,144 316,204 200,214" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="196,316 254,386 286,324" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Huge streamlined ferocious jade-green warrior-bass body
            f'<path d="M72,262 C88,194 166,174 252,186 C312,196 350,226 350,268 C350,312 308,342 238,346 '
            f'C156,350 92,324 72,262 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Pale scarred warrior-stripes & crimson flank markings
            f'<path d="M134,204 L164,296 M192,194 L218,324 M254,196 L274,322" stroke="{c3}" stroke-width="9" opacity="0.72" stroke-linecap="round"/>',
            f'<path d="M158,244 C194,256 246,256 288,240" fill="none" stroke="{c2}" stroke-width="11" stroke-linecap="round"/>',
            cel_shadow("M336,246 C354,294 318,338 228,344 C280,334 326,304 332,250 Z", 0.20),
            cel_highlight(168, 208, 36, 12, -16, 0.28),
            # Massive jutting razor-fanged underbite jaw!
            f'<path d="M74,262 L176,274 L164,316 L84,306 Z" fill="#1e293b" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="88,266 102,294 118,268 134,296 150,272 164,294" fill="#f8fafc" stroke="{S}" stroke-width="3.5" stroke-linejoin="round"/>',
            f'<polygon points="96,306 112,282 128,308 144,284 158,310" fill="#f8fafc" stroke="{S}" stroke-width="3.5" stroke-linejoin="round"/>',
            # Fierce glowing yellow haunted bass eye
            f'<polygon points="116,224 162,216 156,244 120,242" fill="{eye}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<circle cx="136" cy="232" r="6.5" fill="{S}"/><circle cx="133" cy="229" r="2.5" fill="#ffffff"/>',
        ]
        return s

    if dex == 903:  # Sneasler: tall sleek venomous Hisuian climber + huge curved purple poison-claws + sweeping crimson ear-feather!
        s += [
            # Tall feathered crimson-and-purple tail fanning behind
            f'<path d="M294,322 L386,264 L366,306 L406,318 L348,348 L292,348 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Long sleek lanky purple climber legs & clawed feet
            f'<path d="M214,324 L184,412 L222,414 L246,338 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M298,324 L328,412 L290,414 L266,338 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Slender pale lavender-silver athletic climber torso + shaggy purple chest-mane
            f'<path d="M216,204 C202,256 206,326 256,342 C306,326 310,256 296,204 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M204,212 L236,264 L256,240 L276,264 L308,212 C284,226 228,226 204,212 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            cel_shadow("M296,218 C308,266 300,322 256,338 C284,322 296,274 288,222 Z", 0.18),
            # Long sweeping purple forearms ending in MASSIVE curved venomous climbing claws!
            f'<path d="M212,226 L136,268 L152,296 L220,258 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M300,226 L376,268 L360,296 L292,258 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M138,268 C94,274 74,312 94,344 L118,314 L114,352 L144,318 L154,296 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M374,268 C418,274 438,312 418,344 L394,314 L398,352 L368,318 L358,296 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Sharp pale-silver poison tips on the giant claws
            f'<path d="M94,344 L106,318 M114,352 L128,322 M418,344 L406,318 M398,352 L384,322" stroke="{c3}" stroke-width="6" stroke-linecap="round"/>',
            # Sleek feline-weasel head + iconic long sweeping crimson ear-feather curving off left ear!
            f'<path d="M214,132 C164,86 112,92 86,136 C126,132 164,148 202,162 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="292,134 328,84 316,154" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="166" rx="56" ry="48" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            # Purple head-stripe & crimson forehead gem
            f'<polygon points="240,118 272,118 264,154 248,154" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="256" cy="144" r="9" fill="{c3}" stroke="{S}" stroke-width="3.5"/>',
            cel_highlight(232, 136, 16, 7, -18, 0.30),
            # Sly half-lidded fierce golden eyes & cool smirk
            *fierce_eyes(228, 284, 170, w=28, h=14, iris=eye, sclera="#fef08a"),
            f'<path d="M232,196 Q256,210 282,194" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 904:  # Overqwil: massive floating toxic naval-mine pufferfish + huge purple-tipped quills + iconic 'Q' belly mark!
        s += [
            # Curling spiked toxic tail sweeping right
            f'<path d="M342,276 C394,274 426,238 418,198 L390,224 L408,248 L342,256 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Massive menacing radial toxic poison quills bursting out in all directions!
            f'<polygon points="228,154 256,56 284,154" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="256,56 270,108 242,108" fill="{c2}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<polygon points="164,194 94,104 202,162" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="94,104 140,138 122,158" fill="{c2}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<polygon points="348,194 418,104 310,162" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="418,104 390,158 372,138" fill="{c2}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<polygon points="148,284 56,256 154,234" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="56,256 106,244 104,270" fill="{c2}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<polygon points="364,284 456,256 358,234" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="456,256 408,270 406,244" fill="{c2}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<polygon points="172,346 112,414 212,368" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="340,346 400,414 300,368" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Huge spherical naval-mine obsidian body!
            f'<circle cx="256" cy="264" r="114" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            # Stark pale-white lower belly crescent
            f'<path d="M148,298 C178,334 334,334 364,298 C346,350 304,378 256,378 C208,378 166,350 148,298 Z" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Iconic twisted 'Q' poison emblem stamped across Overqwil's forehead/brow!
            f'<circle cx="256" cy="196" r="18" fill="none" stroke="{c3}" stroke-width="7"/>',
            f'<line x1="266" y1="206" x2="280" y2="220" stroke="{c3}" stroke-width="7" stroke-linecap="round"/>',
            cel_shadow("M358,214 C382,278 346,368 256,376 C312,364 356,316 354,224 Z", 0.22),
            cel_highlight(208, 198, 28, 12, -26, 0.24),
            # Fierce glowing yellow pufferfish eyes & grumpy pursed lips!
            *fierce_eyes(210, 302, 246, w=34, h=18, iris=eye, sclera="#fef08a"),
            f'<path d="M224,294 C224,274 250,274 256,286 C262,274 288,274 288,294 C288,312 262,316 256,304 C250,316 224,312 224,294 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 905:  # Enamorus: legendary Hisuian Spring-Love Genie + glowing heart-crest + white cumulus cloud + coiled purple serpent scarf!
        s += [
            # Iconic coiled royal-purple serpent scarf looping dramatically behind shoulders with a golden-eyed snake head curling right!
            f'<path d="M126,274 C88,224 114,142 184,148 C226,152 286,152 328,148 C398,142 424,224 386,274" '
            f'fill="none" stroke="{S}" stroke-width="34" stroke-linecap="round"/>',
            f'<path d="M126,274 C88,224 114,142 184,148 C226,152 286,152 328,148 C398,142 424,224 386,274" '
            f'fill="none" stroke="{c3}" stroke-width="20" stroke-linecap="round"/>',
            # Serpent head rising on the right coil!
            f'<ellipse cx="394" cy="272" rx="22" ry="18" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="400" cy="268" r="5" fill="{eye}"/><path d="M412,280 L428,286" stroke="#ef4444" stroke-width="4" stroke-linecap="round"/>',
            # Billowing snowy-white cumulus genie cloud base floating below!
            f'<path d="M142,366 C126,336 154,306 190,314 C212,292 300,292 322,314 C358,306 386,336 370,366 '
            f'C380,398 340,418 296,410 C274,424 238,424 216,410 C172,418 132,398 142,366 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_shadow("M362,336 C382,368 358,408 286,412 C328,402 358,376 356,340 Z", 0.16),
            # Graceful hot-pink genie upper torso & folded arms + golden heart-brooch!
            f'<path d="M198,228 C188,274 202,324 256,334 C310,324 324,274 314,228 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M204,244 L154,284 L178,312 L222,282 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M308,244 L358,284 L334,312 L290,282 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M256,288 C236,272 228,252 242,244 C250,240 256,248 256,254 C256,248 262,240 270,244 C284,252 276,272 256,288 Z" '
            f'fill="{eye}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            cel_shadow("M310,236 C320,278 304,318 256,330 C286,318 304,284 302,240 Z", 0.18),
            # Iconic towering purple hair-horn + glowing pink HEART-SHAPED forehead crest!
            f'<path d="M226,126 L256,56 L286,126 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M196,174 C194,124 222,106 256,106 C290,106 318,124 316,174 C314,214 288,236 256,238 C224,236 198,214 196,174 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M256,144 C232,126 226,102 242,96 C250,92 256,102 256,108 C256,102 262,92 270,96 C286,102 280,126 256,144 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Flowing white genie-eyebrows + fierce golden eyes & serene regal smile
            f'<path d="M188,164 Q220,142 250,164 M324,164 Q292,142 262,164" fill="none" stroke="{c2}" stroke-width="11" stroke-linecap="round"/>',
            f'<path d="M188,164 Q220,142 250,164 M324,164 Q292,142 262,164" fill="none" stroke="{S}" stroke-width="4" stroke-linecap="round"/>',
            cel_highlight(234, 134, 16, 7, -18, 0.30),
            *fierce_eyes(228, 284, 178, w=28, h=15, iris=eye, sclera="#fef08a"),
            f'<path d="M238,208 Q256,220 274,208" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    return None
