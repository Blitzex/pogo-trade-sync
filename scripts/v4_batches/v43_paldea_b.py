"""
High-craft v4.3 cel-shaded SVG upgrades for ALL 51 remaining Paldea B Pokémon
(#967–#1025, skipping #966, #968, #977, #980, #996, #997, #998, #1017, #1024
which are already upgraded in v43_priority.py):

  #967 Cyclizar, #969 Glimmet, #970 Glimmora, #971 Greavard, #972 Houndstone,
  #973 Flamigo, #974 Cetoddle, #975 Cetitan, #976 Veluza, #978 Tatsugiri,
  #979 Annihilape, #981 Farigiraf, #982 Dudunsparce, #983 Kingambit,
  #984 Colmilargo (Great Tusk), #985 Colagrito (Scream Tail),
  #986 Furioseta (Brute Bonnet), #987 Melenaleteo (Flutter Mane),
  #988 Reptalada (Slither Wing), #989 Pelarena (Sandy Shocks),
  #990 Ferrodada (Iron Treads), #991 Ferrosaco (Iron Bundle),
  #992 Ferropalmas (Iron Hands), #993 Ferrocuello (Iron Jugulis),
  #994 Ferropolilla (Iron Moth), #995 Ferropúas (Iron Thorns),
  #999 Gimmighoul, #1000 Gholdengo, #1001 Wo-Chien, #1002 Chien-Pao,
  #1003 Ting-Lu, #1004 Chi-Yu, #1005 Bramaluna (Roaring Moon),
  #1006 Ferropaladín (Iron Valiant), #1007 Koraidon, #1008 Miraidon,
  #1009 Ondulagua (Walking Wake), #1010 Ferroverdor (Iron Leaves),
  #1011 Dipplin, #1012 Poltchageist, #1013 Sinistcha,
  #1014 Okidogi, #1015 Munkidori, #1016 Fezandipiti,
  #1018 Archaludon, #1019 Hydrapple, #1020 Flamariete (Gouging Fire),
  #1021 Electrofuria (Raging Bolt), #1022 Ferromole (Iron Boulder),
  #1023 Ferrotesta (Iron Crown), #1025 Pecharunt.

Every species satisfies SVG_QUALITY_RULES.md: >= 14 anatomical primitives,
>= 5 curved paths/polygons, cel-shading shadows + specular highlights,
expressive species-accurate eyes, and verified authentic Normal & Shiny palettes.
"""
from __future__ import annotations

from typing import Dict, List
from v4_batches.svg_primitives import OUTLINE, cel_highlight, cel_shadow, cute_eyes, fierce_eyes, dot_eyes

# Verified authentic Normal ("np") and Shiny ("sp") 5-tuples: (bg, c1, c2, c3, eye)
V43_PALETTE_OVERRIDES_PALDEA_B: Dict[int, dict] = {
    967:  {"curated": True, "np": ("#1a3820", "#22c55e", "#f8fafc", "#1e293b", "#38bdf8"), "sp": ("#262b36", "#cbd5e1", "#e2f5e8", "#334155", "#38bdf8")},
    969:  {"curated": True, "np": ("#152a45", "#38bdf8", "#581c87", "#bae6fd", "#facc15"), "sp": ("#143638", "#2dd4bf", "#0369a1", "#99f6e4", "#fde047")},
    970:  {"curated": True, "np": ("#162745", "#38bdf8", "#6b21a8", "#ec4899", "#facc15"), "sp": ("#143838", "#2dd4bf", "#0284c7", "#7dd3fc", "#fde047")},
    971:  {"curated": True, "np": ("#282738", "#f8fafc", "#a855f7", "#64748b", "#facc15"), "sp": ("#3a3114", "#fde047", "#a855f7", "#a16207", "#f59e0b")},
    972:  {"curated": True, "np": ("#262636", "#e2e8f0", "#a855f7", "#94a3b8", "#facc15"), "sp": ("#3a2f14", "#facc15", "#a855f7", "#fef08a", "#f97316")},
    973:  {"curated": True, "np": ("#3d2030", "#f472b6", "#f8fafc", "#1e293b", "#facc15"), "sp": ("#3d2835", "#fbcfe8", "#fff1f2", "#334155", "#fde047")},
    974:  {"curated": True, "np": ("#222c3a", "#f8fafc", "#f472b6", "#64748b", "#1e293b"), "sp": ("#20222c", "#334155", "#f97316", "#f8fafc", "#facc15")},
    975:  {"curated": True, "np": ("#202b3a", "#f8fafc", "#f472b6", "#334155", "#38bdf8"), "sp": ("#1c1e28", "#1e293b", "#f97316", "#f8fafc", "#facc15")},
    976:  {"curated": True, "np": ("#24263a", "#cbd5e1", "#7e22ce", "#38bdf8", "#ef4444"), "sp": ("#1a3822", "#4ade80", "#7e22ce", "#38bdf8", "#ef4444")},
    978:  {"curated": True, "np": ("#3d2214", "#f97316", "#f8fafc", "#facc15", "#1e293b"), "sp": ("#332218", "#92400e", "#f8fafc", "#fb923c", "#1e293b")},
    979:  {"curated": True, "np": ("#242436", "#64748b", "#e2e8f0", "#334155", "#dc2626"), "sp": ("#18283e", "#60a5fa", "#f1f5f9", "#475569", "#ef4444")},
    981:  {"curated": True, "np": ("#3a2f14", "#facc15", "#78350f", "#f472b6", "#1e293b"), "sp": ("#162a45", "#facc15", "#2563eb", "#38bdf8", "#1e293b")},
    982:  {"curated": True, "np": ("#3a3116", "#facc15", "#38bdf8", "#f8fafc", "#1e293b"), "sp": ("#3d2232", "#fde047", "#ec4899", "#fff1f2", "#1e293b")},
    983:  {"curated": True, "np": ("#3d181c", "#1e293b", "#dc2626", "#facc15", "#fef08a"), "sp": ("#152845", "#1e293b", "#2563eb", "#facc15", "#fde047")},
    984:  {"curated": True, "np": ("#262432", "#475569", "#dc2626", "#facc15", "#fde047"), "sp": ("#24381a", "#84cc16", "#dc2626", "#fef08a", "#facc15")},
    985:  {"curated": True, "np": ("#3d2234", "#f9a8d4", "#f472b6", "#ef4444", "#facc15"), "sp": ("#3a1e38", "#f472b6", "#d946ef", "#fbcfe8", "#dc2626")},
    986:  {"curated": True, "np": ("#1b3820", "#22c55e", "#dc2626", "#f8fafc", "#facc15"), "sp": ("#152b45", "#22c55e", "#2563eb", "#f8fafc", "#fde047")},
    987:  {"curated": True, "np": ("#202440", "#312e81", "#ec4899", "#dc2626", "#facc15"), "sp": ("#28381a", "#a3e635", "#f97316", "#ec4899", "#fde047")},
    988:  {"curated": True, "np": ("#3d2014", "#f8fafc", "#f97316", "#334155", "#38bdf8"), "sp": ("#3a3014", "#f8fafc", "#facc15", "#451a03", "#38bdf8")},
    989:  {"curated": True, "np": ("#242834", "#94a3b8", "#ef4444", "#2563eb", "#facc15"), "sp": ("#3a3014", "#eab308", "#ef4444", "#2563eb", "#fef08a")},
    990:  {"curated": True, "np": ("#242836", "#94a3b8", "#ef4444", "#38bdf8", "#38bdf8"), "sp": ("#282c38", "#e2e8f0", "#64748b", "#67e8f9", "#67e8f9")},
    991:  {"curated": True, "np": ("#3d1a1c", "#dc2626", "#f8fafc", "#38bdf8", "#facc15"), "sp": ("#282b36", "#cbd5e1", "#f8fafc", "#38bdf8", "#facc15")},
    992:  {"curated": True, "np": ("#222634", "#334155", "#facc15", "#f97316", "#38bdf8"), "sp": ("#282b36", "#cbd5e1", "#facc15", "#f97316", "#38bdf8")},
    993:  {"curated": True, "np": ("#242238", "#334155", "#a855f7", "#ec4899", "#38bdf8"), "sp": ("#282b38", "#cbd5e1", "#c084fc", "#94a3b8", "#38bdf8")},
    994:  {"curated": True, "np": ("#3d2016", "#f8fafc", "#f97316", "#a855f7", "#38bdf8"), "sp": ("#282c38", "#cbd5e1", "#e2e8f0", "#a855f7", "#38bdf8")},
    995:  {"curated": True, "np": ("#1a3822", "#22c55e", "#334155", "#facc15", "#38bdf8"), "sp": ("#282c38", "#cbd5e1", "#64748b", "#facc15", "#38bdf8")},
    999:  {"curated": True, "np": ("#3a2c16", "#cbd5e1", "#dc2626", "#facc15", "#1e293b"), "sp": ("#3a321a", "#f8fafc", "#b91c1c", "#fde047", "#1e293b")},
    1000: {"curated": True, "np": ("#3a2f14", "#facc15", "#d97706", "#ef4444", "#1e293b"), "sp": ("#383118", "#fde047", "#cbd5e1", "#dc2626", "#1e293b")},
    1001: {"curated": True, "np": ("#1a3820", "#22c55e", "#92400e", "#facc15", "#dc2626"), "sp": ("#362414", "#d97706", "#78350f", "#fde047", "#dc2626")},
    1002: {"curated": True, "np": ("#162e45", "#f8fafc", "#38bdf8", "#334155", "#facc15"), "sp": ("#33241a", "#92400e", "#7dd3fc", "#451a03", "#facc15")},
    1003: {"curated": True, "np": ("#30241c", "#57534e", "#16a34a", "#f97316", "#facc15"), "sp": ("#1a3330", "#475569", "#10b981", "#fb923c", "#fde047")},
    1004: {"curated": True, "np": ("#3d1c14", "#f97316", "#dc2626", "#facc15", "#f8fafc"), "sp": ("#152a45", "#38bdf8", "#2563eb", "#fef08a", "#f8fafc")},
    1005: {"curated": True, "np": ("#152645", "#1d4ed8", "#dc2626", "#facc15", "#38bdf8"), "sp": ("#1c3820", "#22c55e", "#facc15", "#ef4444", "#38bdf8")},
    1006: {"curated": True, "np": ("#3d1e32", "#f8fafc", "#ec4899", "#22c55e", "#38bdf8"), "sp": ("#282b36", "#cbd5e1", "#e2e8f0", "#22c55e", "#38bdf8")},
    1007: {"curated": True, "np": ("#3d181c", "#dc2626", "#facc15", "#f8fafc", "#38bdf8"), "sp": ("#191c26", "#1e293b", "#dc2626", "#facc15", "#38bdf8")},
    1008: {"curated": True, "np": ("#221a45", "#4f46e5", "#a855f7", "#38bdf8", "#facc15"), "sp": ("#262936", "#cbd5e1", "#a855f7", "#38bdf8", "#facc15")},
    1009: {"curated": True, "np": ("#152d45", "#38bdf8", "#a855f7", "#f8fafc", "#dc2626"), "sp": ("#143838", "#2dd4bf", "#0284c7", "#f8fafc", "#ef4444")},
    1010: {"curated": True, "np": ("#1a3822", "#4ade80", "#ec4899", "#f8fafc", "#38bdf8"), "sp": ("#282c38", "#cbd5e1", "#ec4899", "#4ade80", "#38bdf8")},
    1011: {"curated": True, "np": ("#3d1a1c", "#dc2626", "#facc15", "#22c55e", "#1e293b"), "sp": ("#3a3014", "#facc15", "#d97706", "#4ade80", "#1e293b")},
    1012: {"curated": True, "np": ("#1a3820", "#22c55e", "#166534", "#facc15", "#1e293b"), "sp": ("#18332c", "#10b981", "#334155", "#fde047", "#1e293b")},
    1013: {"curated": True, "np": ("#1a3820", "#22c55e", "#f8fafc", "#facc15", "#1e293b"), "sp": ("#183230", "#14b8a6", "#475569", "#fde047", "#1e293b")},
    1014: {"curated": True, "np": ("#20262c", "#1e293b", "#a855f7", "#22c55e", "#facc15"), "sp": ("#242438", "#334155", "#d946ef", "#2dd4bf", "#fde047")},
    1015: {"curated": True, "np": ("#22243a", "#1e293b", "#a855f7", "#38bdf8", "#facc15"), "sp": ("#24223a", "#334155", "#e879f9", "#67e8f9", "#fde047")},
    1016: {"curated": True, "np": ("#2a2034", "#1e293b", "#a855f7", "#ec4899", "#facc15"), "sp": ("#2c2038", "#334155", "#c084fc", "#f472b6", "#fde047")},
    1018: {"curated": True, "np": ("#22283a", "#cbd5e1", "#1d4ed8", "#ef4444", "#facc15"), "sp": ("#282c38", "#f1f5f9", "#64748b", "#facc15", "#ef4444")},
    1019: {"curated": True, "np": ("#3d1a1c", "#dc2626", "#facc15", "#22c55e", "#fde047"), "sp": ("#3a3014", "#facc15", "#d97706", "#4ade80", "#dc2626")},
    1020: {"curated": True, "np": ("#3d1e16", "#f97316", "#dc2626", "#facc15", "#fde047"), "sp": ("#382214", "#ea580c", "#facc15", "#fef3c7", "#38bdf8")},
    1021: {"curated": True, "np": ("#3a2f14", "#facc15", "#a855f7", "#1e293b", "#38bdf8"), "sp": ("#3d2814", "#f59e0b", "#c084fc", "#1e293b", "#67e8f9")},
    1022: {"curated": True, "np": ("#332820", "#cbd5e1", "#a8794b", "#f97316", "#38bdf8"), "sp": ("#282b36", "#e2e8f0", "#94a3b8", "#fb923c", "#38bdf8")},
    1023: {"curated": True, "np": ("#152b45", "#38bdf8", "#facc15", "#cbd5e1", "#67e8f9"), "sp": ("#282b36", "#e2e8f0", "#fde047", "#94a3b8", "#38bdf8")},
    1025: {"curated": True, "np": ("#2a1940", "#a855f7", "#ec4899", "#1e293b", "#facc15"), "sp": ("#331d42", "#c084fc", "#f472b6", "#312e81", "#fde047")},
}


def build_v43_paldea_b_body(dex: int, c1: str, c2: str, c3: str, eye: str) -> List[str] | None:
    S = OUTLINE
    s: List[str] = []

    if dex == 967:  # Cyclizar: agile bike-lizard with curled rear tire-tail, black throat wheel, sleek snout & handlebar crests
        s += [
            # Rear curled tire-like tail wheel
            f'<path d="M312,306 C386,296 426,348 394,394 C362,426 306,408 312,358" fill="none" stroke="{S}" stroke-width="30" stroke-linecap="round"/>',
            f'<path d="M312,306 C386,296 426,348 394,394 C362,426 306,408 312,358" fill="none" stroke="{c3}" stroke-width="18" stroke-linecap="round"/>',
            f'<path d="M322,318 C374,312 406,348 384,382" fill="none" stroke="{c1}" stroke-width="8" stroke-linecap="round"/>',
            # Muscular hind legs & clawed feet
            f'<path d="M276,330 C306,336 322,368 312,402 L274,404 C272,378 262,358 252,344 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M188,334 C168,354 160,382 170,404 L206,404 C206,380 212,360 220,344 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M168,402 L152,410 M184,404 L178,414 M282,404 L276,414 M304,404 L318,410" stroke="{c2}" stroke-width="6" stroke-linecap="round"/>',
            # Sleek aerodynamic torso + cream belly plate
            f'<path d="M174,274 C188,236 258,232 308,262 C338,282 336,334 294,352 C246,370 184,354 170,316 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M192,292 C228,284 274,292 304,316 C284,344 224,350 188,324 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            cel_shadow("M314,268 C334,296 324,340 278,354 C306,334 316,300 304,270 Z", 0.18),
            # Iconic puffed black front tire-wheel throat sac!
            f'<circle cx="192" cy="296" r="46" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="192" cy="296" r="24" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="192" cy="296" r="10" fill="{c1}" stroke="{S}" stroke-width="3.5"/>',
            # Slender front arms gripping like handlebars
            f'<path d="M226,274 C244,296 248,328 232,346 L216,338 C226,320 222,298 208,284 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Swept white handlebar head-crests (twin aerodynamic horns)
            f'<path d="M214,158 C248,118 312,102 356,120 C324,142 276,158 238,176 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M174,154 C146,126 112,118 86,136 C116,152 146,162 174,174 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Sleek reptile head & snout
            f'<path d="M138,194 C144,154 196,138 236,156 C262,168 264,208 236,228 C204,244 150,236 136,214 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M138,208 C158,204 192,208 216,222 C192,236 156,232 138,214 Z" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            cel_highlight(192, 162, 22, 9, -14, 0.28),
            *fierce_eyes(172, 220, 186, w=26, h=15, iris=eye, sclera="#ffffff"),
            f'<path d="M150,214 Q178,224 206,212" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 969:  # Glimmet: hovering crystalline cave-flower bud with 4 overlapping faceted petals & bright starry eyes
        s += [
            # Trailing lower crystal skirt petals (back layer)
            f'<polygon points="256,272 174,386 218,412 256,356" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="256,272 338,386 294,412 256,356" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="256,282 228,418 256,436 284,418" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Upper wide crystal hood / crown petals
            f'<path d="M256,94 L334,156 L362,254 L298,290 L256,248 L214,290 L150,254 L178,156 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Facet bevel highlights on upper crystal crown
            f'<polygon points="256,102 316,158 256,184 196,158" fill="{c3}" opacity="0.65" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            f'<path d="M178,156 L220,212 M334,156 L292,212 M256,94 L256,182" stroke="{S}" stroke-width="4.5" opacity="0.5"/>',
            cel_shadow("M334,156 L362,254 L298,290 L318,224 Z", 0.20),
            # Flanking floating crystal wing-petals
            f'<polygon points="154,242 96,294 140,342 192,296" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="358,242 416,294 372,342 320,296" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="154,256 116,296 144,324 176,292" fill="{c3}" opacity="0.5"/>',
            f'<polygon points="358,256 396,296 368,324 336,292" fill="{c3}" opacity="0.5"/>',
            # Dark purple rocky core center
            f'<ellipse cx="256" cy="244" rx="64" ry="56" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            cel_highlight(232, 214, 22, 10, -20, 0.25),
            # Glowing crystal flower-ring around core
            f'<path d="M196,266 Q256,312 316,266" fill="none" stroke="{c3}" stroke-width="7" stroke-linecap="round"/>',
            # Large glowing yellow starry eyes inside the dark core
            f'<ellipse cx="226" cy="242" rx="18" ry="20" fill="{eye}" stroke="{S}" stroke-width="4.5"/>',
            f'<ellipse cx="286" cy="242" rx="18" ry="20" fill="{eye}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="226" cy="242" r="7" fill="{S}"/><circle cx="286" cy="242" r="7" fill="{S}"/>',
            f'<circle cx="220" cy="234" r="5" fill="#ffffff"/><circle cx="280" cy="234" r="5" fill="#ffffff"/>',
            f'<polygon points="256,264 264,274 256,282 248,274" fill="{c3}" stroke="{S}" stroke-width="3"/>',
        ]
        return s

    if dex == 970:  # Glimmora: radiant 6-petaled crystal lotus flower with tiered outer & inner facets, central rocky eye-core & cyan spire
        s += [
            # 6 large radiating crystal lotus petals (outer ring)
            f'<polygon points="256,64 294,142 256,192 218,142" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="256,448 294,370 256,320 218,370" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="88,154 174,162 214,224 140,224" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="424,154 338,162 298,224 372,224" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="88,358 174,350 214,288 140,288" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="424,358 338,350 298,288 372,288" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Glowing accent crystalline tips on all 6 petals
            f'<polygon points="256,74 274,126 256,154 238,126" fill="{c3}" opacity="0.72"/>',
            f'<polygon points="256,438 274,386 256,358 238,386" fill="{c3}" opacity="0.72"/>',
            f'<polygon points="104,162 162,174 186,210 144,210" fill="{c3}" opacity="0.72"/>',
            f'<polygon points="408,162 350,174 326,210 368,210" fill="{c3}" opacity="0.72"/>',
            f'<polygon points="104,350 162,338 186,302 144,302" fill="{c3}" opacity="0.72"/>',
            f'<polygon points="408,350 350,338 326,302 368,302" fill="{c3}" opacity="0.72"/>',
            # Inner diagonal dark-crystal calyx spikes
            f'<polygon points="172,118 224,186 196,214" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="340,118 288,186 316,214" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="172,394 224,326 196,298" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="340,394 288,326 316,298" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Central dark faceted core
            f'<polygon points="256,184 316,218 316,294 256,328 196,294 196,218" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_highlight(236, 212, 20, 10, -22, 0.25),
            cel_shadow("M312,224 L312,292 L256,324 L290,284 Z", 0.22),
            # Sharp glowing yellow flower-eyes
            *fierce_eyes(228, 284, 252, w=32, h=18, iris=eye, sclera="#fef9c3"),
            f'<polygon points="256,274 268,288 256,302 244,288" fill="{c1}" stroke="{S}" stroke-width="4"/>',
        ]
        return s

    if dex == 971:  # Greavard: shaggy ghost-puppy with glowing purple head-candle, floppy hair covering eyes & happy panting grin
        s += [
            # Shaggy stubby tail wagging right
            f'<path d="M332,324 C368,312 390,282 374,264 C354,254 334,274 322,298 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Sturdy gray puppy paws
            f'<ellipse cx="186" cy="388" rx="30" ry="20" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="242" cy="396" rx="28" ry="18" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="320" cy="388" rx="30" ry="20" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            # Shaggy wool-tufted ghost-dog body
            f'<path d="M148,310 C138,256 174,218 256,218 C338,218 374,256 362,318 C374,344 348,374 316,368 C294,386 254,386 232,370 C196,386 154,368 148,340 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_shadow("M356,276 C370,322 346,368 292,374 C326,356 346,322 346,280 Z", 0.16),
            # Melting white wax candle on top of head + glowing purple ghost flame!
            f'<path d="M240,152 L240,94 L272,94 L272,152 Z" fill="#e2e8f0" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M238,112 Q246,128 252,112 Q260,134 268,116" fill="none" stroke="#cbd5e1" stroke-width="5" stroke-linecap="round"/>',
            f'<path d="M256,96 C234,82 236,56 256,36 C276,56 278,82 256,96 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M256,90 C246,80 248,66 256,56 C264,66 266,80 256,90 Z" fill="#f3e8ff"/>',
            # Big floppy shaggy ears framing head
            f'<path d="M162,188 C120,196 104,252 128,284 C148,292 172,272 176,238 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M350,188 C392,196 408,252 384,284 C364,292 340,272 336,238 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Shaggy round dog head with bangs draping over brow
            f'<path d="M164,226 C158,168 198,136 256,136 C314,136 354,168 348,226 C344,274 306,298 256,298 C206,298 168,274 164,226 Z" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            cel_highlight(222, 162, 26, 12, -16, 0.30),
            # Shaggy fur bangs over forehead
            f'<path d="M174,198 L196,228 L224,202 L256,232 L288,202 L316,228 L338,198" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Peeking bright amber eyes + dark snout + big happy open mouth & fangs
            f'<circle cx="216" cy="236" r="10" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="296" cy="236" r="10" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="213" cy="233" r="3.5" fill="#ffffff"/><circle cx="293" cy="233" r="3.5" fill="#ffffff"/>',
            f'<ellipse cx="256" cy="252" rx="16" ry="11" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M214,264 Q256,304 298,264 Q256,274 214,264 Z" fill="#7f1d1d" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="226,268 234,282 242,268" fill="#ffffff" stroke="{S}" stroke-width="3"/>',
            f'<polygon points="270,268 278,282 286,268" fill="#ffffff" stroke="{S}" stroke-width="3"/>',
        ]
        return s

    if dex == 972:  # Houndstone: hulking shaggy ghost-hound with carved gravestone slab on head, skeletal jaw & purple spectral aura
        s += [
            # Eerie purple spectral smoke aura behind headstone
            f'<path d="M164,176 C140,124 184,74 256,74 C328,74 372,124 348,176" fill="none" stroke="{c2}" stroke-width="18" opacity="0.45" stroke-linecap="round"/>',
            # Carved tombstone slab rising straight from top of head!
            f'<path d="M204,174 L208,82 C214,58 298,58 304,82 L308,174 Z" fill="{c3}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M236,92 L276,92 M256,78 L256,136" stroke="{c2}" stroke-width="8" stroke-linecap="round"/>',
            f'<path d="M216,120 L228,136 L218,148" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
            # Heavy shaggy rear haunches & skeletal paws
            f'<path d="M138,318 C126,250 174,206 256,206 C338,206 386,250 374,318 L360,384 L318,368 L286,392 L256,374 L226,392 L194,368 L152,384 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_shadow("M362,260 C382,306 364,366 318,376 C348,348 362,306 352,262 Z", 0.20),
            # Skeletal bone paws gripping ground
            f'<path d="M158,382 L208,382 L216,412 L150,412 Z" fill="#f8fafc" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M304,382 L354,382 L362,412 L296,412 Z" fill="#f8fafc" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M174,392 L174,412 M194,392 L194,412 M320,392 L320,412 M340,392 L340,412" stroke="{S}" stroke-width="4"/>',
            # Exposed ghostly ribcage stripes on chest
            f'<path d="M214,316 Q256,334 298,316 M222,340 Q256,356 290,340" fill="none" stroke="{c2}" stroke-width="7" stroke-linecap="round"/>',
            # Shaggy hood-curtain of fur draping over head & cheeks
            f'<path d="M154,234 C150,168 196,144 256,144 C316,144 362,168 358,234 L344,296 L312,264 L286,294 L256,264 L226,294 L200,264 L168,296 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_highlight(220, 174, 24, 12, -18, 0.28),
            # Dark haunted eye hollow with single/twin eerie glowing golden eyes
            f'<path d="M192,226 Q256,210 320,226 Q304,264 256,266 Q208,264 192,226 Z" fill="{S}"/>',
            f'<ellipse cx="226" cy="240" rx="12" ry="8" fill="{eye}"/><ellipse cx="286" cy="240" rx="12" ry="8" fill="{eye}"/>',
            f'<circle cx="224" cy="238" r="3.5" fill="#ffffff"/><circle cx="284" cy="238" r="3.5" fill="#ffffff"/>',
            # Exposed grinning skeletal mandible jaw
            f'<path d="M204,274 L256,304 L308,274 L296,314 L256,326 L216,314 Z" fill="#f8fafc" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M224,284 L224,306 M244,292 L244,316 M268,292 L268,316 M288,284 L288,306" stroke="{S}" stroke-width="4.5"/>',
        ]
        return s

    if dex == 973:  # Flamigo: graceful pink flamingo with knotted neck, tucked one-leg pose, boxing-glove body & hooked black-tipped beak
        s += [
            # Long slender standing flamingo leg + folded second leg
            f'<path d="M242,324 L236,412 L206,416 L256,416" fill="none" stroke="{S}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M242,324 L236,412 L206,416 L256,416" fill="none" stroke="{c1}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M268,324 L294,368 L244,362" fill="none" stroke="{S}" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M268,324 L294,368 L244,362" fill="none" stroke="{c1}" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"/>',
            # Plump lawn-flamingo / boxing-glove oval torso + fluffy tail feathers
            f'<path d="M324,268 L382,256 L360,292 L386,310 L328,318 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<ellipse cx="264" cy="282" rx="84" ry="56" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            cel_shadow("M342,268 C354,304 316,338 258,336 C302,326 332,302 334,268 Z", 0.18),
            # Folded layered pink wing with crisp feather scallops
            f'<path d="M214,254 C256,238 318,248 342,286 C318,318 258,320 218,298 Z" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M236,274 Q282,272 322,286 M242,292 Q280,292 310,300" fill="none" stroke="{S}" stroke-width="4" opacity="0.45" stroke-linecap="round"/>',
            cel_highlight(262, 256, 30, 11, -8, 0.28),
            # Signature knotted flamingo neck! (S-curve with distinct knot tied at base)
            f'<path d="M196,264 C162,248 166,184 206,142 C226,120 248,118 262,134" fill="none" stroke="{S}" stroke-width="34" stroke-linecap="round"/>',
            f'<path d="M196,264 C162,248 166,184 206,142 C226,120 248,118 262,134" fill="none" stroke="{c1}" stroke-width="20" stroke-linecap="round"/>',
            # Iconic neck knot detail!
            f'<ellipse cx="182" cy="222" rx="22" ry="15" transform="rotate(-24 182 222)" fill="{c1}" stroke="{S}" stroke-width="6.5"/>',
            f'<path d="M168,218 Q182,232 198,218" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
            # Slender head with white face mask & hooked black-tipped flamingo beak
            f'<circle cx="256" cy="134" r="38" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M254,116 C276,114 294,128 292,146 C278,154 256,152 248,140 Z" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            # Hooked flamingo bill (white base + jet black curved tip)
            f'<path d="M286,126 C318,124 334,144 332,174 L306,164 C306,150 296,146 284,146 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M308,144 C324,148 332,162 332,178 L306,166 Z" fill="{c3}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            # Expressive golden flamingo eye
            f'<circle cx="268" cy="130" r="11" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="270" cy="130" r="4.5" fill="{S}"/>',
            f'<circle cx="266" cy="126" r="3" fill="#ffffff"/>',
        ]
        return s

    if dex == 974:  # Cetoddle: chubby round snow-whale baby with pink lower jaw, stubby legs, dorsal ice-horns & beaming smile
        s += [
            # Stubby whale tail fin peeking behind
            f'<path d="M350,318 C394,300 416,324 398,354 C382,364 358,354 344,340 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Chunky white stubby legs
            f'<ellipse cx="182" cy="382" rx="34" ry="26" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="318" cy="382" rx="34" ry="26" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="222" cy="394" rx="28" ry="20" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            # Three rounded ice-crystal horns atop head & back (pink base + gray-blue tips)
            f'<path d="M204,154 L184,96 L232,134 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M256,144 L256,82 L288,136 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M302,164 L344,126 L326,182 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Plump snowman-whale rounded body
            f'<path d="M132,268 C132,174 188,136 256,136 C324,136 378,178 378,268 C378,348 326,386 256,386 C186,386 132,348 132,268 Z" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            # Iconic pink lower belly/chin patch + cheek horns
            f'<path d="M142,286 C168,256 218,266 256,266 C294,266 344,256 368,286 C362,348 316,384 256,384 C196,384 148,348 142,286 Z" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            cel_shadow("M372,238 C382,310 338,378 262,384 C318,368 358,314 362,244 Z", 0.16),
            cel_highlight(218, 174, 34, 15, -18, 0.34),
            # Stubby side flippers
            f'<path d="M144,274 C108,284 102,320 128,334 C146,336 160,322 162,302 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M366,274 C402,284 408,320 382,334 C364,336 350,322 348,302 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Iconic pink side-cheek oval spots
            f'<ellipse cx="164" cy="242" rx="18" ry="12" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<ellipse cx="348" cy="242" rx="18" ry="12" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            # Cute dark eyes & giant happy whale smile
            *cute_eyes(206, 306, 224, r=12, iris=eye, sclera="#ffffff"),
            f'<path d="M188,268 Q256,320 324,268 Q256,282 188,268 Z" fill="#9d174d" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="288" rx="30" ry="10" fill="#fb7185"/>',
        ]
        return s

    if dex == 975:  # Cetitan: colossal bipedal land-whale with armored steel-gray dorsal ridges, 3 huge ice horns & wide toothy pink jaw
        s += [
            # Massive whale tail sweeping out behind
            f'<path d="M348,318 C402,294 438,256 426,222 C398,228 378,254 366,282 C384,296 416,312 436,304 C422,344 384,358 344,344 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Massive pillar legs with dark armored ice-claws
            f'<path d="M158,342 L150,414 L214,414 L222,354 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M290,354 L298,414 L362,414 L354,342 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M150,414 L138,418 M178,414 L178,422 M204,414 L212,420 M302,414 L296,420 M330,414 L330,422 M356,414 L368,418" stroke="{c3}" stroke-width="7" stroke-linecap="round"/>',
            # Giant armored ice-whale body
            f'<path d="M120,256 C116,158 180,116 256,116 C332,116 396,158 392,256 C388,338 332,378 256,378 C180,378 124,338 120,256 Z" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            # Dark dorsal armored saddle & jaw markings
            f'<path d="M158,154 C196,116 316,116 354,154 C332,188 180,188 158,154 Z" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            # Iconic 3 massive spiked ice horns (2 brow horns + 1 central crown horn)
            f'<polygon points="184,148 134,76 218,128" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="328,148 378,76 294,128" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="228,122 256,56 284,122" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="242,112 256,66 270,112" fill="{c2}" opacity="0.65"/>',
            # Huge broad whale-arms with pink-lined ice spikes
            f'<path d="M130,236 C78,248 64,296 92,330 C114,336 136,314 146,288 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M382,236 C434,248 448,296 420,330 C398,336 376,314 366,288 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Massive pink lower jaw & underside
            f'<path d="M138,266 Q256,244 374,266 C368,338 318,376 256,376 C194,376 144,338 138,266 Z" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            cel_shadow("M378,218 C394,296 348,368 264,376 C324,358 366,304 368,224 Z", 0.20),
            cel_highlight(218, 166, 36, 14, -14, 0.28),
            # Wide jagged whale mouth + sharp teeth + fierce eyes
            f'<path d="M154,264 Q256,312 358,264 Q256,274 154,264 Z" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<polygon points="184,270 196,292 208,272" fill="#ffffff" stroke="{S}" stroke-width="3.5"/>',
            f'<polygon points="244,278 256,300 268,278" fill="#ffffff" stroke="{S}" stroke-width="3.5"/>',
            f'<polygon points="304,272 316,292 328,270" fill="#ffffff" stroke="{S}" stroke-width="3.5"/>',
            *fierce_eyes(194, 318, 218, w=32, h=18, iris=eye, sclera="#ffffff"),
        ]
        return s

    if dex == 976:  # Veluza: razor-sharp torpedo hake-fish with armored purple helm, glowing cyan psychic fillets & ferocious jaws
        s += [
            # Forked razor caudal tail fin
            f'<path d="M358,256 L444,186 L414,256 L444,326 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M372,256 L426,214 M372,256 L426,298" stroke="{c3}" stroke-width="5" stroke-linecap="round"/>',
            # Spiny dorsal & anal psychic fins
            f'<path d="M196,192 L242,126 L278,176 L324,136 L346,204 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M230,318 L278,378 L312,334 L346,368 L354,302 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Long streamlined silver-green torpedo fish body
            f'<path d="M74,256 C106,196 204,174 316,198 C362,210 388,236 392,256 C388,276 362,302 316,314 C204,338 106,316 74,256 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Glowing cyan psychic fillet rib lines!
            f'<path d="M192,216 C236,210 296,218 344,242" fill="none" stroke="{c3}" stroke-width="10" stroke-linecap="round"/>',
            f'<path d="M192,296 C236,302 296,294 344,270" fill="none" stroke="{c3}" stroke-width="10" stroke-linecap="round"/>',
            f'<path d="M236,218 L224,294 M276,222 L264,290 M314,232 L304,280" stroke="{c3}" stroke-width="6" opacity="0.85" stroke-linecap="round"/>',
            cel_shadow("M126,294 C210,328 326,312 384,264 C346,298 228,314 134,284 Z", 0.18),
            # Armored purple predator head-helm & gill crest
            f'<path d="M74,256 C102,196 156,180 202,194 L182,256 L202,318 C156,332 102,316 74,256 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_highlight(158, 212, 28, 10, -18, 0.30),
            # Swept pectoral blade fin
            f'<path d="M194,274 L148,342 L212,324 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Snarling jagged fish jaws with sharp fangs
            f'<path d="M80,264 L152,276 L118,296 L84,278 Z" fill="#450a0a" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="96,268 104,282 112,270" fill="#ffffff"/><polygon points="120,272 128,286 136,274" fill="#ffffff"/>',
            # Piercing red predator eye
            f'<polygon points="122,226 164,234 156,254 126,248" fill="#fef08a" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<circle cx="144" cy="240" r="8" fill="{eye}"/><circle cx="144" cy="240" r="3.5" fill="{S}"/>',
            f'<circle cx="140" cy="236" r="2.5" fill="#ffffff"/>',
        ]
        return s

    if dex == 978:  # Tatsugiri (Curly Form): adorable arched nigiri-sushi fish-dragon with puffed white rice throat-sac & curved tail
        s += [
            # Sweeping curved sushi tail curled upward in iconic C-arch
            f'<path d="M326,294 C386,282 422,232 396,184 C378,158 344,174 348,204 C354,230 332,256 306,262 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M396,184 L434,158 L412,202 L438,224 L388,214 Z" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Puffed snowy-white rice-like throat sac & underside (nigiri base!)
            f'<path d="M138,318 C144,270 198,256 266,266 C332,274 368,312 346,356 C322,388 214,394 162,366 C140,354 134,336 138,318 Z" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M174,342 Q216,358 258,348 Q298,358 330,338" fill="none" stroke="#cbd5e1" stroke-width="5" stroke-linecap="round"/>',
            cel_shadow("M342,306 C356,342 324,378 248,382 C298,370 332,344 334,308 Z", 0.15),
            # Arched salmon-orange nigiri dorsal body curving gracefully over the rice sac
            f'<path d="M118,292 C112,206 184,154 268,166 C328,176 356,226 342,286 C306,272 238,266 174,284 C150,292 132,302 118,292 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Iconic sushi sashimi / fish-scale diagonal yellow stripes
            f'<path d="M182,180 C200,204 202,238 194,268" fill="none" stroke="{c3}" stroke-width="9" stroke-linecap="round"/>',
            f'<path d="M234,168 C252,196 254,234 246,264" fill="none" stroke="{c3}" stroke-width="9" stroke-linecap="round"/>',
            f'<path d="M286,176 C302,204 304,238 296,268" fill="none" stroke="{c3}" stroke-width="9" stroke-linecap="round"/>',
            cel_highlight(218, 192, 34, 12, -16, 0.30),
            # Cute fanned dorsal fin crest & side pectoral fins
            f'<path d="M214,166 L236,118 L266,158 L294,124 L306,176 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M188,284 C162,310 156,342 184,344 C202,342 214,322 212,296 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Cute stubby fish-dragon snout, rosy cheeks & big expressive eyes
            f'<circle cx="152" cy="248" r="14" fill="#ffffff" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="150" cy="248" r="8" fill="{eye}"/><circle cx="147" cy="244" r="3" fill="#ffffff"/>',
            f'<circle cx="204" cy="248" r="14" fill="#ffffff" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="202" cy="248" r="8" fill="{eye}"/><circle cx="199" cy="244" r="3" fill="#ffffff"/>',
            f'<path d="M158,274 Q178,288 198,274" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
            # Cute whisker barbels
            f'<path d="M126,272 Q96,264 88,282 M224,274 Q248,272 256,288" fill="none" stroke="{c3}" stroke-width="6" stroke-linecap="round"/>',
        ]
        return s

    if dex == 979:  # Annihilape: berserk ghost-ape with huge surging spectral smoke-mane, broken iron shackles & blazing red rage eyes
        s += [
            # Towering surging spectral ghost-flame hair rising wildly behind head!
            f'<path d="M138,242 C104,174 134,98 188,88 C196,52 246,38 268,78 C298,42 356,64 352,114 C396,124 408,196 374,248 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M168,214 C150,158 182,112 222,118 C242,84 282,88 296,122 C336,118 358,162 342,214" fill="none" stroke="#ffffff" stroke-width="8" opacity="0.45" stroke-linecap="round"/>',
            # Sturdy muscular monkey legs with dark anklets
            f'<path d="M168,326 L152,398 L206,406 L222,348 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M344,326 L360,398 L306,406 L290,348 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<rect x="150" y="362" width="58" height="18" rx="6" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<rect x="304" y="362" width="58" height="18" rx="6" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            # Round muscular shaggy ghost-ape torso
            f'<ellipse cx="256" cy="276" rx="96" ry="88" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            cel_shadow("M346,246 C360,308 320,362 256,364 C308,350 338,306 338,252 Z", 0.22),
            cel_highlight(222, 222, 34, 14, -20, 0.26),
            # Massive raised punching arms with broken iron wrist cuffs & glowing spectral fists
            f'<path d="M164,264 C118,252 94,218 98,176 L142,184 C140,208 156,226 178,236 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M348,264 C394,252 418,218 414,176 L370,184 C372,208 356,226 334,236 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="114" cy="176" r="32" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="398" cy="176" r="32" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            # Broken iron shackle rings & hanging chain links
            f'<rect x="92" y="198" width="48" height="18" rx="6" fill="#475569" stroke="{S}" stroke-width="5"/>',
            f'<rect x="372" y="198" width="48" height="18" rx="6" fill="#475569" stroke="{S}" stroke-width="5"/>',
            # Cross-shaped rage vein mark on brow + fierce pig-snout & blazing crimson eyes!
            f'<path d="M244,212 L254,222 L244,232 M268,212 L258,222 L268,232" fill="none" stroke="{eye}" stroke-width="5" stroke-linecap="round"/>',
            *fierce_eyes(212, 300, 258, w=36, h=20, iris=eye, sclera="#fef08a"),
            f'<ellipse cx="256" cy="292" rx="28" ry="18" fill="#cbd5e1" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="246" cy="290" r="4.5" fill="{S}"/><circle cx="266" cy="290" r="4.5" fill="{S}"/>',
            f'<path d="M222,324 Q256,312 290,324" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
        ]
        return s

    if dex == 981:  # Farigiraf: tall yellow giraffe fused with its brown/blue tail-head hoodie wrapping over its crown & white teeth visor!
        s += [
            # Tall slender giraffe legs & dark hooves
            f'<path d="M188,324 L176,416 L204,416 L216,336 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M296,336 L308,416 L336,416 L324,324 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M232,334 L228,412 L252,412 L256,338 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<rect x="174" y="402" width="32" height="16" rx="4" fill="{S}"/>',
            f'<rect x="306" y="402" width="32" height="16" rx="4" fill="{S}"/>',
            # Giraffe torso (golden front + brown/blue spotted rear)
            f'<path d="M168,284 C168,244 218,234 274,242 C328,248 352,276 346,314 C338,348 292,356 236,350 C186,346 168,322 168,284 Z" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M256,240 C316,242 350,268 346,314 C338,344 304,354 264,352 C272,312 268,274 256,240 Z" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="204" cy="284" r="12" fill="{c2}"/><circle cx="232" cy="316" r="10" fill="{c2}"/>',
            cel_shadow("M340,274 C350,316 322,350 264,352 C304,340 332,314 334,276 Z", 0.18),
            # Long vertical giraffe neck rising high + dark neck-mane
            f'<path d="M196,262 L212,148 L266,148 L272,262 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="230" cy="222" r="10" fill="{c2}"/><circle cx="248" cy="186" r="9" fill="{c2}"/>',
            # Iconic fused tail-head HOODIE wrapping over & framing the giraffe's head!
            f'<path d="M156,162 C142,102 186,58 256,58 C326,58 368,106 352,168 C338,214 294,226 266,202 L262,138 C262,106 206,106 196,144 L196,202 C172,210 162,188 156,162 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Twin glowing pink/blue bobble antennae atop the hoodie!
            f'<line x1="216" y1="68" x2="196" y2="38" stroke="{S}" stroke-width="8" stroke-linecap="round"/>',
            f'<circle cx="194" cy="36" r="14" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<line x1="296" y1="68" x2="316" y2="38" stroke="{S}" stroke-width="8" stroke-linecap="round"/>',
            f'<circle cx="318" cy="36" r="14" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            # White hoodie teeth-lining framing the giraffe face!
            f'<path d="M174,116 L188,128 L178,142 L192,152 M338,116 L324,128 L334,142 L320,152" fill="none" stroke="#ffffff" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>',
            # Yellow giraffe head peeking smugly out from inside the hoodie!
            f'<ellipse cx="242" cy="148" rx="48" ry="42" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            cel_highlight(224, 126, 18, 8, -16, 0.30),
            *cute_eyes(218, 266, 140, r=10, iris=eye, sclera="#ffffff"),
            # Pink giraffe muzzle + cheerful smile
            f'<ellipse cx="242" cy="168" rx="28" ry="16" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M226,170 Q242,180 258,170" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 982:  # Dudunsparce: plump coiled butter-yellow segmented land-serpent with blue/pink back-stripes, tiny white wings & drill tail!
        s += [
            # Rear body segment + segmented white drill-tail curling right!
            f'<ellipse cx="330" cy="306" rx="68" ry="54" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M294,264 Q330,248 366,264 Q346,288 310,288 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M388,284 L446,246 L420,308 L450,322 L386,334 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M398,292 L434,274 M398,312 L432,308" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
            # Middle plump segment with blue/pink dorsal saddle & tiny fluttering white wings
            f'<ellipse cx="248" cy="316" rx="76" ry="58" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M196,272 Q248,252 300,272 Q284,306 212,306 Z" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            f'<path d="M214,344 Q248,368 284,344" fill="none" stroke="{c3}" stroke-width="14" stroke-linecap="round"/>',
            cel_shadow("M314,294 C324,334 294,370 238,372 C278,360 304,332 306,298 Z", 0.16),
            # Tiny adorable white angel-wings fluttering on sides!
            f'<path d="M220,274 C188,236 174,202 204,196 C224,198 238,228 240,264 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M294,270 C324,234 342,204 316,196 C296,198 284,228 280,262 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Big lovable head with blue/pink mask, 2 chin-spikes & half-closed sleepy eyes
            f'<ellipse cx="176" cy="252" rx="82" ry="66" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M104,236 C116,188 186,174 238,202 C226,238 148,252 104,236 Z" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            cel_highlight(158, 206, 26, 10, -16, 0.30),
            # Iconic double cream chin-fangs / spikes
            f'<polygon points="134,306 116,356 156,320" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<polygon points="196,310 210,358 176,322" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Sleepy closed-lid Dunsparce eyes + big blissful smile
            f'<path d="M126,244 Q146,230 166,244 Q146,256 126,244 Z" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<line x1="128" y1="244" x2="164" y2="244" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
            f'<path d="M186,244 Q206,230 226,244 Q206,256 186,244 Z" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<line x1="188" y1="244" x2="224" y2="244" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
            f'<path d="M138,278 Q176,302 214,278" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
        ]
        return s

    if dex == 983:  # Kingambit: imposing samurai shogun sitting atop its huge black hair-throne with giant golden V-crest blade & ribbed red/blue armor
        s += [
            # Massive billowing black samurai hair-cape forming a throne base!
            f'<path d="M88,376 C72,306 108,240 168,224 L344,224 C404,240 440,306 424,376 C394,418 326,422 256,418 C186,422 118,418 88,376 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M122,366 Q164,344 192,386 M390,366 Q348,344 320,386" fill="none" stroke="#475569" stroke-width="6" stroke-linecap="round"/>',
            # Heavy crimson/blue armored samurai shoulder pauldrons & bladed arms
            f'<path d="M158,238 L94,264 L118,324 L178,296 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M354,238 L418,264 L394,324 L334,296 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Razor wrist-blades extending from gauntlets
            f'<polygon points="104,316 74,368 134,354" fill="#e2e8f0" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="408,316 438,368 378,354" fill="#e2e8f0" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Ribbed samurai chest armor with twin horizontal chest-blades
            f'<path d="M180,224 L332,224 L320,364 L256,386 L192,364 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M184,268 L328,268 L314,290 L198,290 Z" fill="#e2e8f0" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M192,312 L320,312 L308,334 L204,334 Z" fill="#e2e8f0" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            cel_shadow("M324,234 L314,360 L256,382 L296,348 Z", 0.22),
            # Giant iconic golden samurai kabuto V-crest blade crowning head!
            f'<polygon points="256,128 134,54 188,148 256,138 324,148 378,54" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="256,124 236,68 256,42 276,68" fill="#e2e8f0" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Red/blue samurai helmet + dark face visor + fierce golden eyes
            f'<path d="M186,184 C186,136 218,118 256,118 C294,118 326,136 326,184 L312,232 L256,246 L200,232 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_highlight(232, 138, 22, 9, -18, 0.30),
            f'<path d="M204,174 L308,174 L298,214 L214,214 Z" fill="{c1}" stroke="{S}" stroke-width="5"/>',
            *fierce_eyes(230, 282, 192, w=32, h=17, iris=eye, sclera="#fef08a"),
            # Iconic swept white/gold samurai mustache & beard spikes!
            f'<path d="M256,214 L182,226 L216,246 L256,232 L296,246 L330,226 Z" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 984:  # Colmilargo (Great Tusk): colossal prehistoric armored mastodon with gigantic curved ivory tusks, crimson wheel-spines & spiky tail
        s += [
            # Spiky armored prehistoric tail
            f'<path d="M352,276 L422,234 L402,286 L432,306 L354,316 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Massive pillar-like armored legs with jagged toe-claws
            f'<path d="M150,318 L142,412 L212,412 L222,334 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M292,334 L302,412 L372,412 L364,318 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="146,412 162,390 176,412" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<polygon points="180,412 194,390 208,412" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<polygon points="306,412 320,390 334,412" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<polygon points="340,412 354,390 368,412" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            # Towering jagged red dorsal spine-plate crest along entire back!
            f'<polygon points="164,166 196,96 232,142 266,82 298,142 336,104 358,184" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Hulking armored prehistoric Donphan body
            f'<path d="M126,258 C124,174 186,134 264,138 C342,142 390,192 384,268 C378,334 328,366 256,366 C182,366 128,326 126,258 Z" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            cel_shadow("M376,222 C390,288 346,356 266,364 C324,344 364,296 364,228 Z", 0.22),
            # Large red jagged prehistoric elephant ears flaring sideways
            f'<path d="M156,192 L84,158 L98,236 L152,248 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M356,192 L428,158 L414,236 L360,248 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Heavy crimson tread-stripe down forehead & curling armored trunk!
            f'<path d="M214,142 L298,142 L292,262 C292,312 272,344 256,348 C240,344 220,312 220,262 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M226,184 L286,184 M228,224 L284,224 M232,264 L280,264 M238,302 L274,302" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
            cel_highlight(246, 162, 22, 9, -12, 0.26),
            # COLOSSAL curving golden-ivory tusks jutting dramatically up & outward!
            f'<path d="M218,266 C150,278 96,244 76,174 C112,216 158,232 218,232 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M294,266 C362,278 416,244 436,174 C400,216 354,232 294,232 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Fierce glowing prehistoric eyes
            *fierce_eyes(196, 316, 212, w=34, h=18, iris=eye, sclera="#fef08a"),
        ]
        return s

    if dex == 985:  # Colagrito (Scream Tail): feral ancient Jigglypuff with wild cascading long pink mane-tail, vampire fangs & fierce eyes
        s += [
            # Dramatic cascading prehistoric mane sweeping high above & flowing down behind!
            f'<path d="M188,162 C176,84 238,48 310,66 C384,86 428,166 414,266 C404,334 366,386 322,406 C348,354 358,296 346,244 C334,196 296,154 242,158 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M262,88 C332,96 382,162 374,256 C370,304 354,344 334,372" fill="none" stroke="#ffffff" stroke-width="7" opacity="0.32" stroke-linecap="round"/>',
            # Large pointed feral ears with dark inner hollows
            f'<polygon points="154,218 112,126 208,166" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="156,200 132,148 190,174" fill="{S}"/>',
            f'<polygon points="316,218 358,126 262,166" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="314,200 338,148 280,174" fill="{S}"/>',
            # Stubby paws & legs
            f'<ellipse cx="182" cy="382" rx="34" ry="20" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="288" cy="382" rx="34" ry="20" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            # Plump feral pink Jigglypuff body
            f'<circle cx="236" cy="276" r="108" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            cel_shadow("M334,234 C350,298 310,368 236,382 C294,366 330,310 326,240 Z", 0.16),
            cel_highlight(196, 214, 34, 15, -22, 0.34),
            # Signature giant swirled forehead hair-curl + wild cheek tufts
            f'<path d="M188,186 C192,138 258,128 278,164 C290,192 256,222 224,206 C208,196 216,174 238,176" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>',
            # Short waving paws
            f'<path d="M138,284 C104,274 96,306 124,322 L152,314 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M334,284 C368,274 376,306 348,322 L320,314 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Fierce giant golden/red glowing ancient eyes!
            *fierce_eyes(190, 282, 266, w=46, h=28, iris=eye, sclera="#ffffff"),
            # Wide shrieking feral mouth with sharp vampire fangs!
            f'<path d="M192,310 Q236,364 280,310 Q236,322 192,310 Z" fill="#991b1b" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<polygon points="204,316 214,336 224,318" fill="#ffffff" stroke="{S}" stroke-width="3.5"/>',
            f'<polygon points="248,318 258,336 268,316" fill="#ffffff" stroke="{S}" stroke-width="3.5"/>',
        ]
        return s

    if dex == 986:  # Furioseta (Brute Bonnet): savage dinosaur-mushroom with huge red/blue Poké Ball cap, mossy neck-frills & clawed legs
        s += [
            # Sturdy dark-green dinosaur legs + sharp claws
            f'<path d="M168,324 L152,408 L216,408 L224,338 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M344,324 L360,408 L296,408 L288,338 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M154,408 L142,418 M182,408 L182,420 M208,408 L216,418 M304,408 L296,418 M330,408 L330,420 M358,408 L370,418" stroke="{c3}" stroke-width="6" stroke-linecap="round"/>',
            # Hanging mossy prehistoric leaf-skirt / fur collar around waist
            f'<path d="M144,296 L118,354 L172,338 L206,368 L256,342 L306,368 L340,338 L394,354 L368,296 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Broad fungal stalk torso
            f'<path d="M168,214 L344,214 L354,324 C312,348 200,348 158,324 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_shadow("M342,226 L350,322 C314,344 264,344 256,342 C304,330 330,294 334,226 Z", 0.16),
            # Huge Poké Ball mushroom shields on both arms!
            f'<circle cx="118" cy="286" r="46" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M72,286 A46,46 0 0,0 164,286 Z" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<line x1="72" y1="286" x2="164" y2="286" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="118" cy="286" r="13" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="394" cy="286" r="46" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M348,286 A46,46 0 0,0 440,286 Z" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<line x1="348" y1="286" x2="440" y2="286" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="394" cy="286" r="13" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            # Giant domed Poké Ball mushroom cap hat with wild mossy spikes underneath!
            f'<path d="M98,202 C98,96 172,62 256,62 C340,62 414,96 414,202 C356,222 156,222 98,202 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M106,184 Q256,204 406,184 L412,202 Q256,222 100,202 Z" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="148" r="32" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="148" r="14" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            cel_highlight(202, 102, 38, 14, -20, 0.28),
            # Fierce yellow glowing eyes & snarling prehistoric mouth under cap shadow
            *fierce_eyes(218, 294, 246, w=34, h=18, iris=eye, sclera="#fef08a"),
            f'<path d="M214,284 Q256,268 298,284 Q256,308 214,284 Z" fill="#7f1d1d" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="228,284 236,298 244,284" fill="#ffffff"/><polygon points="268,284 276,298 284,284" fill="#ffffff"/>',
        ]
        return s

    if dex == 987:  # Melenaleteo (Flutter Mane): ethereal prehistoric Misdreavus with huge flowing magenta-tipped wing-locks & ruby pearl necklace
        s += [
            # Massive flowing wing-like spectral hair tendrils sweeping wide on both sides!
            f'<path d="M188,186 C116,126 62,158 58,236 C56,314 118,368 176,348 C152,312 162,262 198,242 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M324,186 C396,126 450,158 454,236 C456,314 394,368 336,348 C360,312 350,262 314,242 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Vibrant magenta/orange glowing feather-tips on the wing-hair!
            f'<path d="M72,262 C68,314 114,358 166,344 C138,328 112,298 106,258 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M440,262 C444,314 398,358 346,344 C374,328 400,298 406,258 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Long trailing central ghostly dress tendrils beneath necklace
            f'<path d="M188,294 L164,412 L218,382 L256,428 L294,382 L348,412 L324,294 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="164,412 192,366 218,382" fill="{c2}" opacity="0.85"/>',
            f'<polygon points="348,412 320,366 294,382" fill="{c2}" opacity="0.85"/>',
            f'<polygon points="256,428 236,374 276,374" fill="{c2}" opacity="0.85"/>',
            # Swept upper horn-like hair spikes atop crown
            f'<path d="M214,148 C186,92 152,66 132,76 C158,108 176,136 188,166 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M298,148 C326,92 360,66 380,76 C354,108 336,136 324,166 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M236,138 L256,64 L276,138 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Smooth haunting oval ghost-head
            f'<ellipse cx="256" cy="218" rx="78" ry="74" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            cel_shadow("M328,194 C340,244 306,288 256,290 C296,276 322,242 322,196 Z", 0.20),
            cel_highlight(224, 176, 26, 12, -20, 0.28),
            # Iconic glossy ruby pearl bead necklace!
            f'<circle cx="204" cy="296" r="14" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="230" cy="312" r="15" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="256" cy="318" r="16" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="282" cy="312" r="15" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="308" cy="296" r="14" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            # Fierce glowing ancient yellow/red eyes + wicked smirk
            *fierce_eyes(220, 292, 218, w=38, h=22, iris=eye, sclera="#fef08a"),
            f'<path d="M226,258 Q256,274 286,258" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 988:  # Reptalada (Slither Wing): majestic crawling prehistoric Volcarona with 6 blazing spotted wings, snowy fluffy mane & standing tail
        s += [
            # 6 dramatic blazing prehistoric moth wings fanned behind fluffy torso!
            f'<path d="M214,218 C134,124 68,128 74,198 C82,248 148,266 206,254 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M298,218 C378,124 444,128 438,198 C430,248 364,266 306,254 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M204,254 C112,236 62,282 96,330 C134,356 184,332 214,296 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M308,254 C400,236 450,282 416,330 C378,356 328,332 298,296 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Iconic black & cyan-outlined solar spots on the 4 main wings!
            f'<circle cx="122" cy="190" r="16" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="390" cy="190" r="16" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="132" cy="296" r="14" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="380" cy="296" r="14" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            # Segmented dark abdomen curving downward as a heavy dinosaur tail
            f'<path d="M216,326 C214,384 248,424 314,412 C346,404 356,374 332,356 C306,356 292,344 288,324 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M236,368 Q272,382 308,368 M256,396 Q292,406 326,390" fill="none" stroke="{c2}" stroke-width="6" stroke-linecap="round"/>',
            # Fluffy snowy-white moth-dinosaur torso & cloud-like chest mane!
            f'<path d="M180,256 C172,196 208,166 256,166 C304,166 340,196 332,256 C348,294 316,348 256,348 C196,348 164,294 180,256 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_shadow("M326,232 C346,284 314,344 256,346 C298,334 322,288 320,236 Z", 0.16),
            cel_highlight(224, 204, 28, 13, -18, 0.34),
            # 4 orange insectoid clawed forelimbs hugging chest
            f'<path d="M192,284 L154,324 L178,342 L208,308 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M320,284 L358,324 L334,342 L304,308 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Fiery 3-pronged solar head-horns + dark face & glowing cyan compound eyes!
            f'<polygon points="222,166 178,94 244,148" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="290,166 334,94 268,148" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="242,154 256,82 270,154" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="202" rx="44" ry="34" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            *cute_eyes(236, 276, 200, r=13, iris=eye, sclera="#e0f2fe"),
        ]
        return s

    if dex == 989:  # Pelarena (Sandy Shocks): bipedal prehistoric Magneton walking on giant horseshoe-magnet legs with spiky iron-filing hair & 3 eyeballs
        s += [
            # Giant left & right horseshoe-magnet walking legs! (red & blue poles)
            f'<path d="M168,266 C118,286 102,356 138,408 L178,404 C156,364 166,318 202,298 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M126,374 L164,370 L178,406 L138,412 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M344,266 C394,286 410,356 374,408 L334,404 C356,364 346,318 310,298 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M386,374 L348,370 L334,406 L374,412 Z" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Flanking lower horseshoe magnet units with side eyes
            f'<circle cx="174" cy="284" r="54" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="338" cy="284" r="54" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            # Wild spiky black magnetic iron-sand mohawk crest & tail spikes!
            f'<polygon points="196,158 176,82 224,132 256,58 288,132 336,82 316,158" fill="#1e293b" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="224,334 256,406 288,334" fill="#1e293b" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Upper central metallic Magneton orb with giant Phillips screw & side magnets
            f'<path d="M174,174 L124,142 L116,192 L168,208 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M338,174 L388,142 L396,192 L344,208 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="198" r="68" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            cel_shadow("M318,174 C332,218 300,264 256,266 C294,252 316,220 314,176 Z", 0.20),
            cel_highlight(230, 158, 24, 11, -20, 0.34),
            # 3 expressive Magneton eyes (1 big central + 2 lower flanking)
            f'<circle cx="256" cy="198" r="24" fill="#ffffff" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="256" cy="198" r="11" fill="{eye}"/><circle cx="256" cy="198" r="5" fill="{S}"/>',
            f'<circle cx="248" cy="190" r="4" fill="#ffffff"/>',
            f'<circle cx="174" cy="284" r="19" fill="#ffffff" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="174" cy="284" r="8" fill="{S}"/><circle cx="169" cy="279" r="3" fill="#ffffff"/>',
            f'<circle cx="338" cy="284" r="19" fill="#ffffff" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="338" cy="284" r="8" fill="{S}"/><circle cx="333" cy="279" r="3" fill="#ffffff"/>',
            # Golden metallic screw rivets on side orbs
            f'<circle cx="174" cy="234" r="10" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="338" cy="234" r="10" fill="{eye}" stroke="{S}" stroke-width="4"/>',
        ]
        return s

    if dex == 990:  # Ferrodada (Iron Treads): futuristic cyber-Donphan with giant glowing red/silver segmented tread-wheel, LED visor & neon tusks
        s += [
            # Sturdy metallic cyber-legs
            f'<path d="M164,334 L154,408 L212,408 L218,342 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M294,342 L300,408 L358,408 L348,334 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<rect x="156" y="388" width="54" height="18" rx="5" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<rect x="302" y="388" width="54" height="18" rx="5" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            # Giant armored circular robot-wheel chassis
            f'<circle cx="256" cy="248" r="134" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            # Glowing segmented vertical tank-tread band wrapping over entire head & trunk!
            f'<path d="M210,104 L302,104 L310,362 C292,382 220,382 202,362 Z" fill="#1e293b" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<rect x="220" y="116" width="72" height="22" rx="6" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<rect x="218" y="152" width="76" height="22" rx="6" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<rect x="218" y="294" width="76" height="22" rx="6" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<rect x="222" y="330" width="68" height="22" rx="6" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            cel_shadow("M376,204 C396,274 358,358 286,374 C334,348 368,284 366,210 Z", 0.20),
            # Futuristic articulated holographic metallic ears
            f'<path d="M134,196 L72,172 L86,258 L138,266 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M378,196 L440,172 L426,258 L374,266 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<line x1="88" y1="204" x2="128" y2="218" stroke="{c2}" stroke-width="8" stroke-linecap="round"/>',
            f'<line x1="424" y1="204" x2="384" y2="218" stroke="{c2}" stroke-width="8" stroke-linecap="round"/>',
            # Glowing cyber LED tusks jutting forward
            f'<polygon points="204,264 114,224 148,292 206,294" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="308,264 398,224 364,292 306,294" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Glossy black digital LED face-screen visor with pixel-bar eyes!
            f'<rect x="190" y="192" width="132" height="72" rx="22" fill="#0f172a" stroke="{S}" stroke-width="7"/>',
            cel_highlight(232, 206, 26, 8, -10, 0.28),
            f'<rect x="212" y="216" width="28" height="22" rx="6" fill="{eye}"/>',
            f'<rect x="272" y="216" width="28" height="22" rx="6" fill="{eye}"/>',
            f'<circle cx="222" cy="222" r="4" fill="#ffffff"/><circle cx="282" cy="222" r="4" fill="#ffffff"/>',
        ]
        return s

    if dex == 991:  # Ferrosaco (Iron Bundle): robotic Delibird penguin with spherical hover-ice-sack, glowing cyan hose, spring-neck & digital eyes!
        s += [
            # Spherical futuristic ice-cannon sack floating behind & connected by glowing cyan hose!
            f'<path d="M294,296 C348,308 378,294 378,244" fill="none" stroke="{S}" stroke-width="20" stroke-linecap="round"/>',
            f'<path d="M294,296 C348,308 378,294 378,244" fill="none" stroke="{c3}" stroke-width="10" stroke-linecap="round"/>',
            f'<circle cx="384" cy="224" r="56" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="384" cy="224" r="24" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            cel_highlight(368, 204, 16, 9, -24, 0.34),
            # Robotic yellow ski-feet
            f'<path d="M168,386 L236,386 L224,414 L152,414 Z" fill="{eye}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M276,386 L344,386 L360,414 L288,414 Z" fill="{eye}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Glossy robotic penguin torso (crimson/chrome outer + crisp white oval belly)
            f'<ellipse cx="244" cy="296" rx="86" ry="96" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="240" cy="316" rx="56" ry="66" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            cel_shadow("M324,258 C338,314 304,382 244,390 C288,376 318,326 316,264 Z", 0.18),
            # Mechanical flipper wings
            f'<path d="M162,262 C118,268 102,310 128,336 C152,340 168,318 172,292 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M322,262 C356,274 362,312 338,332 C318,336 310,312 312,288 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Glowing cyan spring-collar neck joint
            f'<rect x="212" y="198" width="64" height="22" rx="10" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            # Robotic owl-penguin head with golden V-crest horns & white facial beard-plate
            f'<polygon points="212,126 174,78 238,112" fill="{eye}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="276,126 314,78 250,112" fill="{eye}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<circle cx="244" cy="158" r="58" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M196,170 C202,208 286,208 292,170 C272,184 216,184 196,170 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            cel_highlight(222, 126, 20, 9, -20, 0.30),
            # Black digital visor + glowing yellow-cyan eyes + robotic beak
            f'<rect x="200" y="138" width="88" height="34" rx="14" fill="#0f172a" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="222" cy="155" r="10" fill="{eye}"/><circle cx="266" cy="155" r="10" fill="{eye}"/>',
            f'<circle cx="219" cy="152" r="3.5" fill="#ffffff"/><circle cx="263" cy="152" r="3.5" fill="#ffffff"/>',
            f'<polygon points="232,176 256,176 244,198" fill="{eye}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 992:  # Ferropalmas (Iron Hands): towering futuristic sumo cyborg with massive DETACHED floating yellow hands & glowing cyan visor!
        s += [
            # Heavy armored cyber-sumo legs
            f'<path d="M174,344 L160,418 L226,418 L234,356 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M338,344 L352,418 L286,418 L278,356 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Colossal armored sumo torso with glowing orange cyber-stripes & loin-apron
            f'<path d="M148,256 C142,184 192,152 256,152 C320,152 370,184 364,256 C362,336 318,374 256,374 C194,374 150,336 148,256 Z" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M168,266 Q256,294 344,266 L338,308 Q256,334 174,308 Z" fill="{c2}" stroke="{S}" stroke-width="6.5"/>',
            f'<path d="M220,308 L292,308 L282,386 L256,372 L230,386 Z" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            cel_shadow("M358,214 C374,284 334,364 262,372 C314,352 348,292 348,220 Z", 0.22),
            # High glowing yellow armored samurai-collar framing head
            f'<path d="M188,164 L162,124 L214,136 L256,118 L298,136 L350,124 L324,164 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Glowing cyan electromagnetic hover-arcs connecting detached mega-hands!
            f'<path d="M146,238 L108,238 M366,238 L404,238" stroke="{eye}" stroke-width="10" stroke-dasharray="8 8" stroke-linecap="round"/>',
            # MASSIVE DETACHED FLOATING CYBER-PALMS (Iconic Iron Hands signature!)
            f'<path d="M52,204 C44,174 74,164 88,188 L98,166 C114,168 122,186 118,208 L128,266 C126,298 86,312 62,292 C46,274 48,234 52,204 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="88" cy="248" r="18" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M460,204 C468,174 438,164 424,188 L414,166 C398,168 390,186 394,208 L384,266 C386,298 426,312 450,292 C466,274 464,234 460,204 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="424" cy="248" r="18" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            # Compact robotic sumo head with topknot crest & glowing cyan LED visor
            f'<polygon points="242,102 256,64 270,102" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="144" rx="52" ry="44" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            cel_highlight(236, 118, 18, 8, -16, 0.28),
            f'<rect x="212" y="132" width="88" height="26" rx="10" fill="#0f172a" stroke="{S}" stroke-width="5"/>',
            f'<polygon points="222,138 248,144 244,152 224,150" fill="{eye}"/>',
            f'<polygon points="290,138 264,144 268,152 288,150" fill="{eye}"/>',
        ]
        return s

    if dex == 993:  # Ferrocuello (Iron Jugulis): futuristic cyber-Hydreigon with 3 angular robotic hydra heads, 6 neon-purple hover-wings & glowing visor eyes!
        s += [
            # 6 sharp holographic angular hover-wings fanning wide on both sides!
            f'<polygon points="204,226 78,128 112,202 186,250" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="308,226 434,128 400,202 326,250" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="196,256 68,236 106,294 188,282" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="316,256 444,236 406,294 324,282" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="198,288 104,334 148,368 206,318" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="314,288 408,334 364,368 306,318" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Segmented mechanical tail tapering down
            f'<path d="M222,344 L256,434 L290,344 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M234,376 L278,376 M244,402 L268,402" stroke="{c2}" stroke-width="5"/>',
            # Armored hexagonal robotic dragon torso with neon energy ribs
            f'<path d="M194,242 C188,196 220,176 256,176 C292,176 324,196 318,242 L302,354 L256,374 L210,354 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M214,264 L298,264 M218,298 L294,298 M224,330 L288,330" stroke="{c3}" stroke-width="7" stroke-linecap="round"/>',
            cel_shadow("M312,216 L298,350 L256,370 L288,336 Z", 0.22),
            # Left & Right robotic puppet-arm hydra heads!
            f'<path d="M194,254 L132,272 L106,306 L168,318 L200,286 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M318,254 L380,272 L406,306 L344,318 L312,286 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<rect x="122" y="282" width="32" height="14" rx="5" fill="#0f172a"/><circle cx="138" cy="289" r="5" fill="{eye}"/>',
            f'<rect x="358" y="282" width="32" height="14" rx="5" fill="#0f172a"/><circle cx="374" cy="289" r="5" fill="{eye}"/>',
            # Glowing neon-purple spiky collar mane around central robotic head
            f'<polygon points="184,186 154,116 212,148 256,82 300,148 358,116 328,186" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Sleek angular central robotic hydra head + glowing cyan LED eyes
            f'<path d="M204,174 C204,126 226,108 256,108 C286,108 308,126 308,174 L292,226 L256,238 L220,226 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_highlight(236, 128, 18, 8, -16, 0.30),
            f'<rect x="214" y="156" width="84" height="30" rx="10" fill="#0f172a" stroke="{S}" stroke-width="5"/>',
            f'<polygon points="224,164 248,170 244,178 226,176" fill="{eye}"/>',
            f'<polygon points="288,164 264,170 268,178 286,176" fill="{eye}"/>',
        ]
        return s

    if dex == 994:  # Ferropolilla (Iron Moth): futuristic cyber-Volcarona with 6 DETACHED floating orange/chrome solar-panel wings & glowing violet abdomen!
        s += [
            # 6 DETACHED hexagonal solar-panel hover-wings arrayed symmetrically in a radiant halo!
            f'<polygon points="186,174 88,92 146,72 212,148" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="326,174 424,92 366,72 300,148" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="172,226 56,196 76,262 178,266" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="340,226 456,196 436,262 334,266" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="186,282 96,326 138,372 206,312" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="326,282 416,326 374,372 306,312" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Glowing hexagonal solar-grid cells inside detached wings
            f'<polygon points="134,116 156,108 176,138 152,146" fill="{c3}" opacity="0.72"/>',
            f'<polygon points="378,116 356,108 336,138 360,146" fill="{c3}" opacity="0.72"/>',
            f'<polygon points="94,218 142,224 140,248 98,244" fill="{c3}" opacity="0.72"/>',
            f'<polygon points="418,218 370,224 372,248 414,244" fill="{c3}" opacity="0.72"/>',
            # Segmented glowing violet/obsidian cyber-abdomen tapering gracefully down
            f'<path d="M214,274 L298,274 L286,386 L256,430 L226,386 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M222,318 L290,318 M228,356 L284,356" stroke="{eye}" stroke-width="6" stroke-linecap="round"/>',
            # Sleek porcelain-white/chrome armored thoracic carapace
            f'<path d="M196,214 C196,154 224,132 256,132 C288,132 316,154 316,214 L304,284 L256,302 L208,284 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_shadow("M310,186 L300,280 L256,298 L290,268 Z", 0.18),
            cel_highlight(236, 162, 22, 10, -18, 0.34),
            # Twin glowing cyber-antennae horns atop head
            f'<path d="M224,142 L198,86 L236,128 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M288,142 L314,86 L276,128 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Glossy dark visor + bright twin cyan compound-LED eyes!
            f'<ellipse cx="256" cy="186" rx="46" ry="30" fill="#0f172a" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="234" cy="186" rx="14" ry="12" fill="{eye}"/><ellipse cx="278" cy="186" rx="14" ry="12" fill="{eye}"/>',
            f'<circle cx="230" cy="182" r="4" fill="#ffffff"/><circle cx="274" cy="182" r="4" fill="#ffffff"/>',
        ]
        return s

    if dex == 995:  # Ferropúas (Iron Thorns): futuristic cyber-Tyranitar kaiju with glowing yellow lightning-spines, armored steel chest & glowing cyan visor!
        s += [
            # Heavy segmented mecha kaiju tail sweeping right with glowing yellow spines
            f'<path d="M312,332 C376,326 426,288 438,242 L404,254 C394,282 362,302 318,306 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="366,296 382,256 398,286" fill="{c3}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            # Towering glowing yellow cyber-dorsal spikes down back!
            f'<polygon points="184,148 154,74 218,124" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="232,126 256,52 280,126" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="328,148 358,74 294,124" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Heavy armored pillar legs with steel claws
            f'<path d="M158,332 L144,414 L214,414 L224,344 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M354,332 L368,414 L298,414 L288,344 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="148,414 162,394 176,414" fill="#f8fafc" stroke="{S}" stroke-width="4"/>',
            f'<polygon points="336,414 350,394 364,414" fill="#f8fafc" stroke="{S}" stroke-width="4"/>',
            # Hulking armored metallic kaiju torso + dark segmented diamond chest plate
            f'<path d="M152,262 C148,184 196,154 256,154 C316,154 364,184 360,262 C356,336 314,368 256,368 C198,368 156,336 152,262 Z" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="256,216 308,274 256,348 204,274" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M222,274 L290,274 M234,306 L278,306" stroke="{eye}" stroke-width="6" stroke-linecap="round"/>',
            cel_shadow("M352,216 C366,282 328,358 262,366 C312,348 344,292 344,224 Z", 0.22),
            # Armored angular kaiju arms with sharp mechanical claws
            f'<path d="M164,226 L104,258 L122,306 L176,274 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M348,226 L408,258 L390,306 L336,274 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Angular metallic dinosaur head + black digital visor + glowing cyan eyes!
            f'<path d="M192,158 C192,114 222,96 256,96 C290,96 320,114 320,158 L308,214 L256,228 L204,214 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_highlight(232, 118, 20, 8, -16, 0.30),
            f'<rect x="204" y="144" width="104" height="32" rx="10" fill="#0f172a" stroke="{S}" stroke-width="5.5"/>',
            f'<polygon points="216,152 246,158 242,168 218,166" fill="{eye}"/>',
            f'<polygon points="296,152 266,158 270,168 294,166" fill="{eye}"/>',
            f'<path d="M214,196 L256,214 L298,196" fill="none" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 999:  # Gimmighoul (Chest Form): quirky tiny silver ghost bursting from its ornate crimson-and-gold treasure chest with coin antennae!
        s += [
            # Open hinged red & gold treasure chest lid tilted back behind Gimmighoul!
            f'<path d="M138,246 C144,174 202,154 256,154 C310,154 368,174 374,246 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M158,246 L168,168 M354,246 L344,168" stroke="{c3}" stroke-width="12" stroke-linecap="round"/>',
            # Sparkling mound of golden Gimmighoul coins spilling inside open chest!
            f'<ellipse cx="256" cy="264" rx="104" ry="34" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="192" cy="262" r="14" fill="#fef08a" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="320" cy="262" r="14" fill="#fef08a" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="224" cy="252" r="14" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="288" cy="252" r="14" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            # Twin curling golden dowsing-rod antennae with coin tips!
            f'<path d="M228,158 C210,104 166,86 146,104" fill="none" stroke="{S}" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M228,158 C210,104 166,86 146,104" fill="none" stroke="{c3}" stroke-width="7" stroke-linecap="round"/>',
            f'<circle cx="144" cy="106" r="16" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<path d="M284,158 C302,104 346,86 366,104" fill="none" stroke="{S}" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M284,158 C302,104 346,86 366,104" fill="none" stroke="{c3}" stroke-width="7" stroke-linecap="round"/>',
            f'<circle cx="368" cy="106" r="16" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            # Tiny cheeky silver-white ghost body popping up out of the coin pile!
            f'<path d="M206,258 L214,196 C214,156 298,156 298,196 L306,258 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_highlight(236, 178, 16, 8, -16, 0.34),
            # Little waving ghost arms
            f'<path d="M214,226 L176,204 L186,232 L214,244 Z" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M298,226 L336,204 L326,232 L298,244 Z" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Adorable coin-slot oval eyes & mischievous grin
            *cute_eyes(236, 276, 202, r=11, iris=eye, sclera="#ffffff"),
            f'<path d="M236,226 Q256,238 276,226" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
            # Heavy ornate crimson-and-gold lower chest box with golden keyhole clasp!
            f'<rect x="132" y="266" width="248" height="134" rx="20" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="150" y="266" width="24" height="134" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<rect x="338" y="266" width="24" height="134" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            cel_shadow("M358,274 L376,274 L376,396 L154,396 L154,382 L358,382 Z", 0.20),
            f'<rect x="232" y="286" width="48" height="58" rx="10" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="256" cy="308" r="8" fill="{S}"/><polygon points="251,314 261,314 264,332 248,332" fill="{S}"/>',
        ]
        return s

    if dex == 1000:  # Gholdengo: gleaming solid-gold coin-stacked surfer riding a giant golden coin surfboard with dreadlocks & red belt buckle!
        s += [
            # Giant gleaming golden coin SURFBOARD beneath Gholdengo's feet!
            f'<ellipse cx="256" cy="404" rx="146" ry="28" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="404" rx="112" ry="16" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            # Gleaming stacked-coin golden surfer legs
            f'<path d="M204,316 L186,396 L228,396 L242,326 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M308,316 L326,396 L284,396 L270,326 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Flowing golden coin-dreadlock antennae trailing wildly behind head!
            f'<path d="M220,126 C176,104 146,126 138,162 M242,108 C222,68 176,66 154,96 M270,108 C292,68 338,66 360,96 M292,126 C336,104 366,126 374,162" fill="none" stroke="{S}" stroke-width="20" stroke-linecap="round"/>',
            f'<path d="M220,126 C176,104 146,126 138,162 M242,108 C222,68 176,66 154,96 M270,108 C292,68 338,66 360,96 M292,126 C336,104 366,126 374,162" fill="none" stroke="{c1}" stroke-width="10" stroke-linecap="round"/>',
            # Slender cool metallic golden surfer torso with segmented coin-stack ribs!
            f'<path d="M196,214 C196,184 316,184 316,214 L306,324 L206,324 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M206,236 L306,236 M208,262 L304,262" stroke="{c2}" stroke-width="7" stroke-linecap="round"/>',
            cel_shadow("M308,214 L302,322 L256,322 L290,296 Z", 0.20),
            # Iconic Treasure-Chest Belt Buckle & red belt strap around waist!
            f'<rect x="196" y="284" width="120" height="36" rx="10" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<rect x="234" y="278" width="44" height="48" rx="8" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="256" cy="302" r="9" fill="{S}"/>',
            # Cool balancing surfer arms stretched out wide!
            f'<path d="M202,218 C154,208 118,224 96,252 L118,274 C140,254 168,244 202,248 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M310,218 C358,208 394,224 416,252 L394,274 C372,254 344,244 310,248 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Smooth shiny elongated golden head + cool sunglasses-like dark coin eyes & confident grin!
            f'<ellipse cx="256" cy="148" rx="58" ry="52" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            cel_highlight(234, 120, 22, 10, -20, 0.36),
            f'<ellipse cx="232" cy="146" rx="16" ry="12" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="280" cy="146" rx="16" ry="12" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<line x1="224" y1="146" x2="240" y2="146" stroke="{eye}" stroke-width="5" stroke-linecap="round"/>',
            f'<line x1="272" y1="146" x2="288" y2="146" stroke="{eye}" stroke-width="5" stroke-linecap="round"/>',
            f'<path d="M226,174 Q256,194 286,174" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
        ]
        return s

    if dex == 1001:  # Wo-Chien: ancient giant mossy snail with spiral wooden bamboo-tablet shell, golden runes & twin curved wooden eye-stalks!
        s += [
            # Giant spiral shell constructed from stacked ancient wooden bamboo Tablets of Ruin!
            f'<path d="M196,296 C196,162 292,118 374,158 C436,192 436,296 382,344 C336,374 248,374 204,336 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Carved tablet slat segments & glowing golden ancient runes on shell
            f'<path d="M236,162 L248,354 M286,142 L294,362 M336,148 L342,356 M384,174 L384,336" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
            f'<path d="M256,214 L274,214 M264,204 L264,238 M306,204 L324,224 M324,204 L306,224 M354,234 L370,234 M362,222 L362,254" stroke="{c3}" stroke-width="5.5" stroke-linecap="round"/>',
            cel_shadow("M396,184 C434,234 422,318 362,352 C394,316 408,248 386,188 Z", 0.22),
            # Lush mossy-leafy snail body gliding forward with curling mossy tail
            f'<path d="M88,358 C94,296 144,244 218,266 C264,280 314,324 388,354 C368,396 296,412 204,406 C132,402 88,386 88,358 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M118,368 Q186,386 258,376 Q312,388 358,368" fill="none" stroke="#14532d" stroke-width="6" opacity="0.55" stroke-linecap="round"/>',
            cel_highlight(158, 304, 28, 12, -18, 0.28),
            # Upright mossy snail neck & overhanging leafy brow
            f'<path d="M112,312 C104,234 132,188 188,188 C234,188 254,236 244,302 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Twin dramatic curved wooden bamboo-tablet horns/eye-stalks rising high!
            f'<path d="M148,194 C118,136 92,98 114,68 L142,82 C132,114 152,148 176,186 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M212,194 C242,136 268,98 246,68 L218,82 C228,114 208,148 184,186 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M120,104 L138,112 M240,104 L222,112" stroke="{c3}" stroke-width="5"/>',
            # Mossy hanging beard-tendrils & glowing crimson ancient eyes!
            f'<path d="M126,274 L112,326 L146,304 L168,334 L194,304 L218,326 L228,274" fill="{c1}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="134,236 172,246 164,266 138,258" fill="{eye}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<polygon points="226,236 188,246 196,266 222,258" fill="{eye}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<circle cx="154" cy="250" r="5" fill="{c3}"/><circle cx="206" cy="250" r="5" fill="{c3}"/>',
        ]
        return s

    if dex == 1002:  # Chien-Pao: sleek glacial snow-leopard with MASSIVE broken-sword ice-blade saber fangs, ice-spike collar & swirling snow tail!
        s += [
            # Long sweeping curved snow-leopard tail with jagged glacial ice-spikes!
            f'<path d="M316,296 C386,282 436,216 404,158 C382,126 346,144 352,178 C362,216 334,254 298,266 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="396,174 440,136 416,196" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="374,236 426,226 394,264" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Agile snow-leopard legs & frost-clawed paws
            f'<path d="M168,314 L148,408 L194,408 L212,330 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M316,314 L336,408 L290,408 L272,330 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M148,408 L136,416 M170,408 L170,418 M316,408 L316,418 M338,408 L350,416" stroke="{c2}" stroke-width="6" stroke-linecap="round"/>',
            # Lithe snow-leopard body with charcoal leopard spots
            f'<path d="M158,274 C156,220 206,204 268,214 C328,224 356,262 344,308 C332,344 282,354 224,348 C176,342 158,312 158,274 Z" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="248" cy="264" r="12" fill="{c3}"/><circle cx="292" cy="284" r="14" fill="{c3}"/><circle cx="268" cy="316" r="10" fill="{c3}"/>',
            cel_shadow("M338,256 C352,298 322,344 256,348 C298,336 330,304 332,260 Z", 0.16),
            # Jagged frozen-crystal ice-blade mane collar around neck
            f'<polygon points="154,236 124,186 184,202 216,158 248,202 292,174 268,244" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Fierce snow-leopard head with dark forehead stripes & pointed cat ears
            f'<polygon points="154,158 134,94 196,132" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="246,158 266,94 204,132" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="200" cy="176" rx="64" ry="52" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            cel_highlight(180, 146, 22, 9, -18, 0.34),
            f'<path d="M188,128 L200,152 L212,128" fill="none" stroke="{c3}" stroke-width="7" stroke-linecap="round"/>',
            # COLOSSAL BROKEN SWORD-BLADE SABER FANGS (Iconic Sword of Ruin signature!)
            f'<path d="M156,204 L132,334 L178,316 L186,214 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M244,204 L268,334 L222,316 L214,214 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M148,256 L172,248 M252,256 L228,248" stroke="#ffffff" stroke-width="5" stroke-linecap="round"/>',
            # Piercing golden predator eyes
            *fierce_eyes(172, 228, 174, w=32, h=18, iris=eye, sclera="#fef9c3"),
        ]
        return s

    if dex == 1003:  # Ting-Lu: titanic rocky earth-moose crowned with an ancient bronze-green cauldron Vessel of Ruin & glowing magma cracks!
        s += [
            # Massive jagged bronze-green antler branches jutting out from cauldron crown!
            f'<path d="M174,142 L104,76 L132,126 L78,126 L144,174 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M338,142 L408,76 L380,126 L434,126 L368,174 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Ancient Vessel of Ruin bronze cauldron bowl resting atop its colossal head!
            f'<path d="M168,158 L182,84 C216,66 296,66 330,84 L344,158 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="86" rx="74" ry="18" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<path d="M196,124 L236,124 M276,124 L316,124 M256,108 L256,144" stroke="{eye}" stroke-width="5.5" stroke-linecap="round"/>',
            # Heavy rocky stone-pillar moose legs
            f'<path d="M138,316 L128,414 L196,414 L208,334 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M374,316 L384,414 L316,414 L304,334 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M148,376 L184,368 M328,368 L364,376" stroke="{c3}" stroke-width="6" stroke-linecap="round"/>',
            # Massive boulder-plated moose body with glowing magma earth-fissures!
            f'<path d="M114,256 C112,184 176,154 256,154 C336,154 400,184 398,256 C394,328 340,362 256,362 C172,362 118,328 114,256 Z" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M138,242 L182,262 L162,310 M374,242 L330,262 L350,310 M214,324 L256,304 L298,324" fill="none" stroke="{c3}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>',
            cel_shadow("M386,214 C402,284 358,354 266,360 C328,342 372,292 374,220 Z", 0.24),
            # Massive square rocky moose muzzle & hanging beard-boulders
            f'<path d="M174,178 L338,178 L328,288 L256,312 L184,288 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_highlight(224, 198, 28, 11, -14, 0.24),
            # Glowing golden-orange eyes nestled under heavy brow ridge + wide nostrils
            *fierce_eyes(212, 300, 220, w=36, h=18, iris=eye, sclera="#fef08a"),
            f'<ellipse cx="228" cy="272" rx="12" ry="8" fill="{S}"/><ellipse cx="284" cy="272" rx="12" ry="8" fill="{S}"/>',
            f'<path d="M204,294 L224,334 L256,314 L288,334 L308,294" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 1004:  # Chi-Yu: incandescent blazing flame-goldfish (normal orange / shiny blue!) with 4 glossy Bead-of-Ruin eyes & flowing silk fire-fins!
        s += [
            # Enormous billowing silk-flame caudal goldfish tail sweeping grandly right & up!
            f'<path d="M294,256 C348,162 438,118 456,184 C464,228 414,256 384,264 C428,274 468,318 436,368 C398,402 332,354 294,292 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M312,256 C362,194 422,166 432,202 C416,232 378,248 346,262 C384,274 426,306 414,338 C384,352 338,316 312,276 Z" fill="{c1}" opacity="0.88"/>',
            # Flowing dorsal & ventral fire-veil fins
            f'<path d="M186,184 C204,112 276,88 326,136 C294,162 274,186 266,204 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M188,334 C206,396 274,420 326,374 C294,350 274,330 266,314 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Glowing fiery goldfish core body!
            f'<path d="M84,264 C84,186 154,154 236,166 C298,176 336,216 336,264 C336,312 298,352 236,362 C154,374 84,342 84,264 Z" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="212" cy="264" rx="84" ry="62" fill="{c3}" opacity="0.65"/>',
            cel_shadow("M324,224 C344,276 306,348 224,360 C278,344 316,294 318,228 Z", 0.18),
            cel_highlight(178, 204, 34, 14, -18, 0.34),
            # Flowing pectoral flame-sleeve fin
            f'<path d="M214,292 C178,348 134,376 112,352 C118,322 152,298 188,284 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # ICONIC 4 GLOSSY BEADS OF RUIN forming Chi-Yu's round goggles/eyes (2 big main beads + 2 flanking temple beads)!
            f'<circle cx="132" cy="242" r="30" fill="{eye}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="132" cy="242" r="14" fill="{S}"/>',
            f'<circle cx="124" cy="232" r="6" fill="#ffffff"/>',
            f'<circle cx="198" cy="242" r="30" fill="{eye}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="198" cy="242" r="14" fill="{S}"/>',
            f'<circle cx="190" cy="232" r="6" fill="#ffffff"/>',
            f'<circle cx="242" cy="212" r="16" fill="{eye}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="242" cy="212" r="7" fill="{S}"/>',
            f'<circle cx="266" cy="246" r="14" fill="{eye}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="266" cy="246" r="6" fill="{S}"/>',
            # Cute blazing pouting goldfish mouth
            f'<path d="M104,288 Q128,308 152,288" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
        ]
        return s

    if dex == 1005:  # Bramaluna (Roaring Moon): ferocious prehistoric Salamence with COLOSSAL feathered crimson-and-gold crescent wings & spiked dragon tail!
        s += [
            # COLOSSAL FEATHERED CRESCENT WINGS arching like a dramatic blood-moon eclipse behind body!
            f'<path d="M226,232 C164,104 68,84 44,174 C34,244 88,312 154,324 C128,284 128,236 168,224 C144,258 156,294 202,292 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M286,232 C348,104 444,84 468,174 C478,244 424,312 358,324 C384,284 384,236 344,224 C368,258 356,294 310,292 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Radiant golden prehistoric feather-plumes tipping the crescent wings!
            f'<polygon points="74,254 42,298 94,296 76,342 132,318" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="438,254 470,298 418,296 436,342 380,318" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Long spiked sweeping dragon tail
            f'<path d="M294,344 C354,376 418,392 448,368 C416,418 342,424 274,374 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Sturdy muscular dragon legs & sharp claws
            f'<path d="M174,324 L156,412 L214,412 L224,340 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M338,324 L356,412 L298,412 L288,340 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Armored royal-blue/lime prehistoric dragon body with crimson chest plates
            f'<path d="M180,276 C176,216 212,194 256,194 C300,194 336,216 332,276 C328,342 298,370 256,370 C214,370 184,342 180,276 Z" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M214,264 Q256,282 298,264 L290,336 Q256,356 222,336 Z" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<path d="M220,296 L292,296 M226,322 L286,322" stroke="{S}" stroke-width="4.5"/>',
            cel_shadow("M326,232 C340,288 312,358 260,368 C298,350 322,302 320,238 Z", 0.22),
            # Dramatic swept dragon cheek-fins (3 sharp crimson & gold blades per side)
            f'<polygon points="204,162 140,124 166,174 134,194 198,198" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="308,162 372,124 346,174 378,194 314,198" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Fierce armored prehistoric dragon head + golden brow crest + cyan eyes!
            f'<path d="M202,172 C202,124 226,104 256,104 C286,104 310,124 310,172 L294,224 L256,238 L218,224 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="240,114 256,66 272,114" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            cel_highlight(236, 128, 18, 8, -16, 0.30),
            *fierce_eyes(226, 286, 174, w=32, h=18, iris=eye, sclera="#fef08a"),
            f'<path d="M224,206 L256,222 L288,206" fill="none" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 1006:  # Ferropaladín (Iron Valiant): sleek futuristic cyber-Gardevoir/Gallade knight wielding a blazing double-ended cyan laser glaive!
        s += [
            # Iconic DOUBLE-ENDED GLOWING CYAN LASER GLAIVE held diagonally across back!
            f'<line x1="76" y1="362" x2="436" y2="124" stroke="{S}" stroke-width="18" stroke-linecap="round"/>',
            f'<line x1="76" y1="362" x2="436" y2="124" stroke="#cbd5e1" stroke-width="8" stroke-linecap="round"/>',
            f'<polygon points="418,136 476,72 456,144 426,162" fill="{eye}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="94,350 36,414 56,342 86,324" fill="{eye}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Slender armored futuristic knight legs
            f'<path d="M222,334 L208,424 L234,424 L244,344 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M290,334 L304,424 L278,424 L268,344 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Dramatic flared cyber-Gardevoir bladed pink/chrome gown skirt!
            f'<path d="M204,264 L132,374 L196,362 L256,396 L316,362 L380,374 L308,264 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M224,274 L192,364 L256,392 L320,364 L288,274 Z" fill="{c1}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Emerald armored torso with iconic crimson/pink chest heart-fin!
            f'<path d="M214,202 L298,202 L288,278 L224,278 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="256,214 274,244 256,274 238,244" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            cel_shadow("M292,208 L284,276 L256,276 L278,256 Z", 0.20),
            # Sleek cyber-Gallade tonfa-blade arms gripping the energy glaive
            f'<path d="M214,216 L154,268 L174,294 L222,248 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M298,216 L358,186 L346,216 L298,242 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="154,268 122,256 146,304 174,294" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Iconic swept pink/chrome gladiator-knight helmet crest + curved side-fins!
            f'<path d="M232,124 C236,64 282,48 318,74 C296,94 282,114 278,134 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="204,158 148,144 186,188" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="308,158 364,144 326,188" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Porcelain-white cyber head + sleek black LED visor with fierce glowing cyan eyes!
            f'<ellipse cx="256" cy="156" rx="48" ry="44" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            cel_highlight(238, 132, 16, 8, -16, 0.34),
            f'<path d="M214,152 L298,152 L288,176 L224,176 Z" fill="#0f172a" stroke="{S}" stroke-width="5"/>',
            f'<polygon points="224,158 248,164 244,172 226,170" fill="{eye}"/>',
            f'<polygon points="288,158 264,164 268,172 286,170" fill="{eye}"/>',
        ]
        return s

    if dex == 1007:  # Koraidon: majestic Winged King apex lizard with HUGE feathered head-plumes, puffed wheel-chest, feathered tail & crimson/black scales!
        s += [
            # COLOSSAL FEATHERED HEAD-WING PLUMES fanning dramatically left & right!
            f'<path d="M214,132 C142,58 64,68 58,134 C56,178 104,196 154,186 C126,168 124,142 152,134 L196,154 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M298,132 C370,58 448,68 454,134 C456,178 408,196 358,186 C386,168 388,142 360,134 L316,154 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M96,118 L156,144 M82,152 L144,164 M416,118 L356,144 M430,152 L368,164" stroke="{c2}" stroke-width="7" stroke-linecap="round"/>',
            # Sweeping feathered prehistoric tail curling behind right
            f'<path d="M312,324 C382,318 434,274 438,224 C406,244 378,274 328,288 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="418,246 462,216 446,266 468,288 412,286" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Muscular apex predator legs & gold-clawed feet
            f'<path d="M168,324 L148,412 L212,412 L226,340 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M344,324 L364,412 L300,412 L286,340 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M150,412 L138,420 M178,412 L178,422 M334,412 L334,422 M362,412 L374,420" stroke="{c2}" stroke-width="6" stroke-linecap="round"/>',
            # Powerful upright draconic body with iconic PUFFED WHEEL-LIKE THROAT SAC!
            f'<path d="M174,264 C170,202 208,182 256,182 C304,182 342,202 338,264 C334,334 300,368 256,368 C212,368 178,334 174,264 Z" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="284" r="56" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="284" r="32" fill="{c1}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="256" cy="284" r="14" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            cel_shadow("M332,226 C348,288 318,358 262,366 C304,348 328,300 326,232 Z", 0.22),
            # Fierce clawed arms flexed proudly at sides
            f'<path d="M180,236 L118,266 L138,312 L190,282 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M332,236 L394,266 L374,312 L322,282 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Regal armored Winged King head + glowing cyan crown horn + fierce golden-cyan eyes!
            f'<polygon points="242,108 256,56 270,108" fill="{eye}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M196,158 C196,112 222,96 256,96 C290,96 316,112 316,158 L302,212 L256,226 L210,212 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_highlight(234, 118, 20, 8, -16, 0.30),
            *fierce_eyes(226, 286, 162, w=34, h=18, iris=eye, sclera="#fef08a"),
            f'<path d="M222,196 L256,214 L290,196" fill="none" stroke="{c2}" stroke-width="6" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 1008:  # Miraidon: sleek futuristic cyber-serpent hovering on glowing plasma jet-thrusters with lightning-bolt ear-crests & pixel visor!
        s += [
            # Twin glowing electric plasma-jet thruster flames flaring from rear!
            f'<path d="M158,348 L104,424 L178,396 L196,356 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M354,348 L408,424 L334,396 L316,356 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<ellipse cx="174" cy="348" rx="34" ry="26" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="338" cy="348" rx="34" ry="26" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            # Sweeping metallic serpent-tail coiling upward with glowing electric fin!
            f'<path d="M308,324 C394,324 446,262 422,188 C404,146 364,164 372,198 C384,238 352,282 298,292 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M404,166 L444,128 L428,186" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Sleek aerodynamic floating hover-dragon torso with glowing plasma-wheel chest core!
            f'<path d="M180,264 C174,196 212,174 256,174 C300,174 338,196 332,264 C328,334 298,374 256,374 C214,374 184,334 180,264 Z" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="284" rx="48" ry="62" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="284" rx="26" ry="38" fill="#0f172a" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="256" cy="284" rx="14" ry="22" fill="{c3}"/>',
            cel_shadow("M326,222 C342,288 314,362 262,372 C302,352 324,302 322,228 Z", 0.22),
            # Sleek futuristic cyber-arms swept back like wings
            f'<path d="M182,232 L106,258 L128,302 L188,274 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M330,232 L406,258 L384,302 L324,274 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # ICONIC LIGHTNING-BOLT ENERGY EAR CRESTS flaring dramatically out from head!
            f'<polygon points="214,126 146,56 158,108 92,102 184,158" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="298,126 366,56 354,108 420,102 328,158" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Sleek metallic visor dragon head + pixel-LED golden eyes!
            f'<path d="M196,158 C196,112 222,94 256,94 C290,94 316,112 316,158 L300,214 L256,228 L212,214 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_highlight(234, 116, 20, 8, -16, 0.34),
            f'<rect x="206" y="142" width="100" height="36" rx="14" fill="#0f172a" stroke="{S}" stroke-width="5.5"/>',
            f'<polygon points="216,150 248,156 244,168 218,166" fill="{eye}"/>',
            f'<polygon points="296,150 264,156 268,168 294,166" fill="{eye}"/>',
            f'<line x1="226" y1="158" x2="238" y2="158" stroke="#ffffff" stroke-width="3.5" stroke-linecap="round"/>',
            f'<line x1="274" y1="158" x2="286" y2="158" stroke="#ffffff" stroke-width="3.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 1009:  # Ondulagua (Walking Wake): fierce bipedal prehistoric raptor-Suicune with huge flowing purple crystal mane, white tail-ribbons & hexagonal crest!
        s += [
            # Long sweeping raptor tail + twin billowing white ribbon-plumes!
            f'<path d="M302,306 C378,298 434,254 452,196 C432,268 386,334 308,346 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M324,334 C384,358 438,344 452,306 C422,368 364,392 308,358 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Towering wild flowing purple crystal mane billowing dramatically behind neck!
            f'<path d="M168,196 C126,126 168,62 246,74 C312,84 366,138 344,218 C328,256 286,262 264,234 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M188,128 Q246,104 304,142 M198,164 Q256,144 316,178" fill="none" stroke="#e9d5ff" stroke-width="6" opacity="0.45" stroke-linecap="round"/>',
            # Powerful bipedal theropod raptor legs with curved killer claws!
            f'<path d="M186,314 C166,342 156,384 166,416 L212,416 C210,384 218,356 232,334 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M294,314 C314,342 324,384 314,416 L268,416 C270,384 262,356 248,334 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="166,414 144,418 164,398" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<polygon points="314,414 336,418 316,398" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            # Lithe cerulean/teal theropod torso with crisp white chest & diamond spots
            f'<path d="M174,274 C172,220 212,202 264,212 C314,222 338,262 326,312 C314,346 272,356 226,348 C186,342 174,312 174,274 Z" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M186,278 C206,258 242,262 256,288 C246,326 206,334 186,312 Z" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<polygon points="274,254 288,268 274,282 260,268" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            cel_shadow("M320,256 C334,298 308,346 254,350 C292,338 316,304 316,260 Z", 0.18),
            # Short grasping raptor forelimbs
            f'<path d="M196,264 L152,294 L168,314 L208,286 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Iconic Suicune crystalline horn-crown crest atop ferocious raptor snout!
            f'<polygon points="178,154 148,74 208,118 232,64 246,134" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M112,204 C118,156 168,136 224,148 C252,158 258,196 232,220 C196,236 138,236 112,204 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_highlight(174, 158, 22, 9, -14, 0.30),
            *fierce_eyes(152, 204, 184, w=28, h=16, iris=eye, sclera="#fef08a"),
            f'<path d="M122,208 L178,218 L152,232" fill="none" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 1010:  # Ferroverdor (Iron Leaves): sleek futuristic cyber-Virizion stag with blazing neon-pink laser head-blades & glowing collar!
        s += [
            # Elegant long cyber-gazelle legs with pointed metallic hooves
            f'<path d="M184,314 L166,418 L194,418 L212,328 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M312,314 L330,418 L302,418 L284,328 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M224,324 L218,412 L242,412 L248,328 Z" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M276,324 L282,412 L258,412 L252,328 Z" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Swept glowing neon-pink holographic tail-blade!
            f'<path d="M332,268 L418,224 L388,284 L332,298 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Sleek metallic stag torso with glowing neon-pink shoulder leaf-blades!
            f'<path d="M168,268 C168,224 216,208 274,216 C328,224 352,256 346,296 C338,332 292,342 238,336 C188,332 168,306 168,268 Z" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M182,248 L244,206 L278,246 L236,284 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            cel_shadow("M338,254 C352,294 322,336 264,338 C302,326 330,298 332,258 Z", 0.18),
            # Graceful upright metallic neck with glowing cyan energy ring
            f'<path d="M182,246 L192,156 L242,156 L246,246 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<line x1="188" y1="208" x2="244" y2="208" stroke="{eye}" stroke-width="8" stroke-linecap="round"/>',
            # ICONIC TWIN BLAZING NEON-PINK LASER SWORD HORNS arching dramatically up & back!
            f'<path d="M204,132 C172,76 118,54 88,78 C124,96 156,124 184,154 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M236,132 C268,76 322,54 352,78 C316,96 284,124 256,154 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="212,126 220,68 232,126" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Sleek angular porcelain/chrome gazelle head + black cyber-visor + glowing pink/cyan eyes!
            f'<path d="M158,176 C164,134 202,118 242,130 C266,142 268,176 244,196 C214,208 168,202 158,176 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_highlight(204, 140, 18, 8, -16, 0.34),
            f'<rect x="168" y="152" width="76" height="24" rx="10" fill="#0f172a" stroke="{S}" stroke-width="5"/>',
            f'<polygon points="178,158 202,162 198,170 180,168" fill="{c2}"/>',
            f'<polygon points="234,158 210,162 214,170 232,168" fill="{c2}"/>',
        ]
        return s

    if dex == 1011:  # Dipplin: glossy candied red/gold syrup-apple with dripping caramel glaze, twin peeking green wyrm head & tail + candy stick!
        s += [
            # Diagonal wooden candy-apple stick jutting from top-right of apple!
            f'<path d="M294,162 L364,74 L388,92 L316,180 Z" fill="#d97706" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<line x1="312" y1="158" x2="368" y2="88" stroke="#fef3c7" stroke-width="4" opacity="0.45"/>',
            # Cute coiled second wyrm tail-head poking out from bottom-right of candy apple!
            f'<path d="M342,318 C392,312 426,282 416,246 C398,236 376,254 368,278 L334,294 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="414,248 438,228 424,264" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            # Glossy plump candied-apple shell body (deep dimpled top & round glossy sides!)
            f'<path d="M128,276 C120,192 178,156 238,176 C250,180 262,180 274,176 C334,156 392,192 384,276 C376,362 324,404 256,396 C188,404 136,362 128,276 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Dripping golden caramel syrup glaze crowning & oozing down the apple!
            f'<path d="M138,242 C142,188 188,164 256,178 C324,164 370,188 374,242 C354,266 334,234 316,262 C298,286 276,242 256,274 C236,242 214,286 196,262 C178,234 158,266 138,242 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            cel_shadow("M376,238 C390,308 346,388 264,394 C318,378 362,322 366,244 Z", 0.20),
            cel_highlight(192, 296, 28, 13, -24, 0.34),
            # Cute green-and-yellow primary wyrm head popping happily out of the top center of the candy apple!
            f'<path d="M214,186 C206,136 226,98 256,98 C286,98 306,136 298,186 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Cute apple-leaf ear crests + glowing golden horn-nub on wyrm head!
            f'<ellipse cx="206" cy="112" rx="22" ry="12" transform="rotate(-32 206 112)" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="306" cy="112" rx="22" ry="12" transform="rotate(32 306 112)" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<polygon points="246,102 256,74 266,102" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            cel_highlight(240, 122, 14, 7, -16, 0.30),
            # Adorable wyrm eyes & cheerful smile + apple-body rosy cheeks
            *cute_eyes(236, 276, 144, r=10, iris=eye, sclera="#ffffff"),
            f'<path d="M240,166 Q256,178 272,166" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
            f'<ellipse cx="186" cy="322" rx="18" ry="10" fill="{c2}" opacity="0.55"/>',
            f'<ellipse cx="326" cy="322" rx="18" ry="10" fill="{c2}" opacity="0.55"/>',
        ]
        return s

    if dex == 1012:  # Poltchageist: eerie hovering matcha tea-caddy jar with golden kintsugi crack, swirling matcha-smoke cloud & hypnotic swirl eyes!
        s += [
            # Swirling glowing matcha-green tea ghost smoke rising above & around jar!
            f'<path d="M214,174 C168,126 196,64 256,64 C316,64 344,126 298,174 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M236,118 C238,94 274,94 276,118 C276,136 250,140 248,124" fill="none" stroke="#dcfce7" stroke-width="6" stroke-linecap="round"/>',
            # Floating spectral matcha-smoke wisps curling from sides
            f'<path d="M168,266 C112,248 92,296 124,334 C146,348 168,332 174,306 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M344,266 C400,248 420,296 388,334 C366,348 344,332 338,306 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Iconic Japanese ceramic tea-caddy (chaire) jar body with ivory rim lid!
            f'<path d="M174,234 C164,198 196,174 256,174 C316,174 348,198 338,234 L334,358 C332,396 298,412 256,412 C214,412 180,396 178,358 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Decorative ivory ceramic top rim & collar band
            f'<rect x="196" y="162" width="120" height="28" rx="12" fill="#f8fafc" stroke="{S}" stroke-width="7"/>',
            # Flowing green matcha glaze drip & GOLDEN KINTSUGI repaired crack zigzag!
            f'<path d="M178,244 C204,264 228,236 256,258 C284,236 308,264 334,244 L334,356 C330,394 296,410 256,410 C216,410 182,394 178,356 Z" fill="{c1}" stroke="{S}" stroke-width="6"/>',
            f'<path d="M294,198 L272,244 L302,276 L276,334 L298,376" fill="none" stroke="{c3}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>',
            cel_shadow("M328,214 L328,356 C326,390 294,408 256,408 C294,394 318,360 320,220 Z", 0.22),
            cel_highlight(214, 218, 22, 10, -20, 0.30),
            # Eerie glowing hypnotic yellow/swirl eyes & cheeky zigzag grin on jar belly!
            f'<circle cx="222" cy="296" r="18" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="222" cy="296" r="7" fill="{eye}"/><circle cx="217" cy="291" r="3" fill="#ffffff"/>',
            f'<circle cx="290" cy="296" r="18" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="290" cy="296" r="7" fill="{eye}"/><circle cx="285" cy="291" r="3" fill="#ffffff"/>',
            f'<path d="M226,340 L242,352 L256,338 L270,352 L286,340" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 1013:  # Sinistcha: elegant hovering matcha tea-bowl (chawan) spirit with golden kintsugi seams, foaming green tea-ghost face & bamboo whisk crown!
        s += [
            # Tall carved bamboo tea-whisk (chasen) spirit crown rising from frothy matcha head!
            f'<path d="M226,134 L214,68 L240,118 L256,56 L272,118 L298,68 L286,134 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Frothy swirling matcha-green tea ghost emerging playfully from wide ceramic bowl!
            f'<path d="M162,248 C146,184 188,124 256,124 C324,124 366,184 350,248 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Spectral matcha tea-arms gesturing gracefully on both sides!
            f'<path d="M168,214 C112,188 86,226 112,262 C132,276 156,262 172,242 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M344,214 C400,188 426,226 400,262 C380,276 356,262 340,242 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            cel_highlight(222, 158, 26, 11, -18, 0.30),
            # Expressive ghost eyes & charming spirit grin on the frothy matcha face!
            *cute_eyes(224, 288, 188, r=13, iris=eye, sclera="#fef08a"),
            f'<path d="M234,218 Q256,232 278,218" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
            # Wide artisanal Japanese ceramic Chawan tea-bowl cradling the spirit!
            f'<path d="M114,244 C112,346 168,396 256,396 C344,396 400,346 398,244 Q256,268 114,244 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Bowl foot ring base
            f'<rect x="196" y="388" width="120" height="24" rx="10" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            # Artisanal matcha-green swirl wave & gleaming GOLDEN KINTSUGI repair cracks across bowl!
            f'<path d="M126,296 Q192,334 256,296 Q320,334 386,296" fill="none" stroke="{c1}" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M174,262 L198,314 L178,368 M316,258 L296,308 L328,358" fill="none" stroke="{c3}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>',
            cel_shadow("M388,254 C394,338 342,392 256,394 C318,382 374,334 380,256 Z", 0.20),
            # Signature gold-rimmed swirl eye crest painted on front of ceramic bowl
            f'<circle cx="256" cy="336" r="24" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="256" cy="336" r="10" fill="{c1}" stroke="{S}" stroke-width="4"/>',
        ]
        return s

    if dex == 1014:  # Okidogi (Loyal Three #1): HUGE WIDE-SHOULDERED MUSCULAR DOG-OGRE WARRIOR with massive biceps, boxy bulldog snout & heavy SPIKED PURPLE TOXIC CHAIN COLLAR!
        s += [
            # Heavy powerful dog-warrior legs planted in wide sumo-brawler stance
            f'<path d="M158,332 L134,418 L206,418 L224,344 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M354,332 L378,418 L306,418 L288,344 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Vibrant green fur tufts around ankles & thighs
            f'<polygon points="134,378 158,362 184,382 206,368 206,398 134,398" fill="{c3}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<polygon points="378,378 354,362 328,382 306,368 306,398 378,398" fill="{c3}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            # MASSIVE BROAD MUSCULAR HULKING CHEST & SHOULDERS (V-tapered brawler torso!)
            f'<path d="M126,204 C124,158 184,144 256,144 C328,144 388,158 386,204 L356,348 L256,368 L156,348 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Broad muscular pec plates & green belly fur sash
            f'<path d="M174,244 Q216,274 256,248 Q296,274 338,244" fill="none" stroke="#475569" stroke-width="7" stroke-linecap="round"/>',
            f'<path d="M188,296 Q256,326 324,296 L314,346 Q256,364 198,346 Z" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            cel_shadow("M376,184 L350,344 L256,364 L328,326 Z", 0.24),
            # GIGANTIC FLEXED MUSCULAR BICEPS & ENORMOUS PUNCHING FISTS!
            f'<path d="M138,196 C82,198 54,246 72,302 C86,334 128,344 152,312 L166,262 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M374,196 C430,198 458,246 440,302 C426,334 384,344 360,312 L346,262 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<circle cx="106" cy="306" r="36" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="406" cy="306" r="36" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            # SIGNATURE HEAVY SPIKED PURPLE TOXIC CHAIN DRAPED LIKE A MASSIVE COLLAR/SCARF OVER SHOULDERS!
            f'<path d="M114,202 C164,258 348,258 398,202 C416,174 378,144 332,164 C292,196 220,196 180,164 C134,144 96,174 114,202 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="144" cy="196" r="18" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="200" cy="224" r="18" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="256" cy="234" r="20" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="312" cy="224" r="18" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="368" cy="196" r="18" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            # Pointed Shiba/Bulldog ears + fierce boxy dog-warrior head with green brow tufts & fangs!
            f'<polygon points="196,112 164,54 228,92" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="316,112 348,54 284,92" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M188,142 C188,96 218,82 256,82 C294,82 324,96 324,142 L314,196 L256,210 L198,196 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M214,158 L298,158 L290,198 L256,208 L222,198 Z" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            *fierce_eyes(228, 284, 134, w=32, h=17, iris=eye, sclera="#fef08a"),
            f'<polygon points="228,186 238,166 248,186" fill="#ffffff" stroke="{S}" stroke-width="3.5"/>',
            f'<polygon points="264,186 274,166 284,186" fill="#ffffff" stroke="{S}" stroke-width="3.5"/>',
        ]
        return s

    if dex == 1015:  # Munkidori (Loyal Three #2): SLENDER AGILE TRICKSTER MONKEY with huge round ears, PURPLE TOXIC CHAIN HEADBAND, long curled S-tail & cyan face!
        s += [
            # LONG THIN S-CURVED PREHENSILE MONKEY TAIL whipping high up behind right!
            f'<path d="M294,328 C374,334 426,276 414,202 C404,144 356,116 332,148 C318,172 344,194 366,182" fill="none" stroke="{S}" stroke-width="26" stroke-linecap="round"/>',
            f'<path d="M294,328 C374,334 426,276 414,202 C404,144 356,116 332,148 C318,172 344,194 366,182" fill="none" stroke="{c1}" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M306,324 C378,326 420,272 410,202 C400,152 362,126 338,148" fill="none" stroke="#64748b" stroke-width="4.5" opacity="0.65" stroke-linecap="round"/>',
            # Billowing trailing purple Toxic Chain headband ribbons flying left behind head!
            f'<path d="M188,128 C128,116 86,144 68,184 L108,188 C124,166 154,154 192,154 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Slender nimble monkey legs perched dynamically
            f'<path d="M214,324 C194,352 178,386 184,418 L216,418 C218,390 228,366 244,344 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M278,324 C298,352 314,386 308,418 L276,418 C274,390 264,366 248,344 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<ellipse cx="196" cy="416" rx="22" ry="12" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="296" cy="416" rx="22" ry="12" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            # Lean, slender pear-shaped agile monkey torso with bright sky-blue oval belly!
            f'<path d="M204,244 C198,202 224,186 248,186 C272,186 298,202 292,244 L288,334 C272,352 224,352 208,334 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="248" cy="274" rx="28" ry="44" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            cel_shadow("M288,214 L284,332 C270,348 250,348 248,346 C268,334 282,298 282,218 Z", 0.22),
            # Long lanky gesturing monkey arms with slender cyan hands!
            f'<path d="M208,218 C164,234 134,264 118,304 L144,316 C160,284 182,262 212,248 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M288,218 C328,238 352,272 346,312 L320,312 C322,284 308,260 284,246 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<circle cx="126" cy="312" r="18" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="334" cy="312" r="18" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            # BIG ROUND MONKEY EARS sticking prominently out from sides of head!
            f'<circle cx="172" cy="148" r="28" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="172" cy="148" r="14" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="324" cy="148" r="28" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="324" cy="148" r="14" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            # Slender monkey head with heart-shaped cyan face mask & smug smirk!
            f'<ellipse cx="248" cy="146" rx="56" ry="52" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M204,154 C206,124 236,124 248,140 C260,124 290,124 292,154 C292,188 270,198 248,198 C226,198 204,188 204,154 Z" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            # SIGNATURE PURPLE TOXIC CHAIN WRAPPED LIKE A STYLISH HEADBAND ACROSS FOREHEAD!
            f'<path d="M184,122 Q248,94 312,122 L308,146 Q248,120 188,146 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<circle cx="218" cy="122" r="11" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="248" cy="116" r="13" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="278" cy="122" r="11" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            cel_highlight(232, 108, 16, 6, -12, 0.30),
            # Clever smug golden monkey eyes & cunning grin
            *fierce_eyes(224, 272, 156, w=28, h=16, iris=eye, sclera="#ffffff"),
            f'<path d="M228,180 Q248,192 268,176" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 1016:  # Fezandipiti (Loyal Three #3): GRACEFUL WIDE-WINGED PHEASANT BIRD with colossal rose-pink plumage wings, long flowing tail-ribbons, golden beak & PURPLE TOXIC CHAIN BOA!
        s += [
            # LONG ORNATE CASCADING PHEASANT TAIL PLUMES flowing gracefully downward!
            f'<path d="M236,334 C202,386 168,426 144,444 C188,434 224,404 252,366 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M276,334 C310,386 344,426 368,444 C324,434 288,404 260,366 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M242,338 C236,396 244,438 256,454 C268,438 276,396 270,338 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # COLOSSAL OUTSTRETCHED LAYERED PHEASANT WINGS fanning wide across the whole canvas!
            f'<path d="M214,224 C144,148 56,154 44,218 C42,262 84,296 142,286 L104,322 C146,328 194,306 220,268 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M298,224 C368,148 456,154 468,218 C470,262 428,296 370,286 L408,322 C366,328 318,306 292,268 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Radiant rose-pink inner wing-feather plumes!
            f'<path d="M196,232 C142,188 86,192 78,226 C88,254 134,268 188,256 Z" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M316,232 C370,188 426,192 434,226 C424,254 378,268 324,256 Z" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Delicate perched avian bird legs & talons
            f'<path d="M234,334 L224,398 L206,408 M224,398 L240,408" fill="none" stroke="{eye}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M278,334 L288,398 L272,408 M288,398 L306,408" fill="none" stroke="{eye}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>',
            # Sleek tapered slender pheasant bird body with rose-pink chest plumage
            f'<path d="M212,248 C208,204 232,184 256,184 C280,184 304,204 300,248 C296,312 278,348 256,348 C234,348 216,312 212,248 Z" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M226,258 Q256,282 286,258 L278,326 Q256,342 234,326 Z" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            cel_shadow("M296,216 C304,274 286,338 256,346 C278,332 292,286 290,220 Z", 0.22),
            # SIGNATURE PURPLE TOXIC CHAIN DRAPED LIKE AN ELEGANT FEATHERED BOA SASH ACROSS NECK & SHOULDERS!
            f'<path d="M188,218 C214,258 298,258 324,218 C342,204 328,178 302,194 C276,216 236,216 210,194 C184,178 170,204 188,218 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<circle cx="212" cy="218" r="13" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="256" cy="230" r="15" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="300" cy="218" r="13" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            # Slender upright avian neck + swept rose-pink pheasant crown crest + pointed golden bird beak!
            f'<path d="M240,188 L244,126 L268,126 L272,188 Z" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<path d="M262,102 C298,64 348,66 364,96 C332,104 302,116 276,128 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<ellipse cx="252" cy="126" rx="34" ry="28" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            cel_highlight(242, 110, 12, 6, -16, 0.30),
            # Pointed golden pheasant beak jutting left!
            f'<polygon points="222,122 174,132 224,144" fill="{eye}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Poised golden avian eye with rose-pink mask accent
            f'<ellipse cx="240" cy="122" rx="13" ry="9" fill="{c3}" stroke="{S}" stroke-width="3.5"/>',
            f'<circle cx="238" cy="122" r="6" fill="{eye}"/><circle cx="237" cy="122" r="2.5" fill="{S}"/>',
            f'<circle cx="236" cy="120" r="2" fill="#ffffff"/>',
        ]
        return s

    if dex == 1018:  # Archaludon: towering sleek suspension-bridge dragon with arched steel bridge-neck, twin towering pylons & glowing laser core!
        s += [
            # Massive arched metallic suspension-bridge spine sweeping from tail over back to head!
            f'<path d="M116,326 C126,184 218,96 346,126 C394,140 426,178 432,226 L388,226 C382,190 356,166 322,162 C236,154 182,216 172,326 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Iconic suspension-bridge tension cables & geometric truss grid inside arch!
            f'<path d="M196,172 L196,268 M242,138 L242,248 M292,130 L292,238 M342,142 L342,224" stroke="{c3}" stroke-width="6" stroke-linecap="round"/>',
            # Sturdy armored navy/slate dragon pillar legs & metallic feet
            f'<path d="M148,324 L132,418 L206,418 L216,338 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M312,324 L328,418 L254,418 L244,338 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<rect x="134" y="394" width="70" height="22" rx="6" fill="{c1}" stroke="{S}" stroke-width="6"/>',
            f'<rect x="256" y="394" width="70" height="22" rx="6" fill="{c1}" stroke="{S}" stroke-width="6"/>',
            # Heavy steel-armored dragon body deck connecting the bridge piers!
            f'<path d="M126,266 L342,266 L332,348 L138,348 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<rect x="148" y="284" width="174" height="24" rx="8" fill="{c1}" stroke="{S}" stroke-width="5.5"/>',
            cel_shadow("M332,272 L326,344 L152,344 L306,326 Z", 0.22),
            # Giant armored bridge-beam forearms extended forward like drawbridges!
            f'<path d="M142,276 L72,294 L82,338 L152,320 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M326,276 L396,294 L386,338 L316,320 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<rect x="78" y="302" width="22" height="26" rx="4" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<rect x="368" y="302" width="22" height="26" rx="4" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            # Sleek high-tower steel dragon head atop right bridge arch with glowing red/gold optic!
            f'<path d="M332,128 L428,118 L452,166 L418,208 L342,196 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="366,118 398,74 416,118" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            cel_highlight(376, 134, 22, 8, -10, 0.34),
            f'<polygon points="374,148 424,148 416,172 378,170" fill="#0f172a" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="404" cy="158" r="9" fill="{c3}"/><circle cx="402" cy="155" r="3" fill="#ffffff"/>',
            # Glowing electric Electro-Shot core inside arch!
            f'<circle cx="256" cy="222" r="22" fill="{eye}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="256" cy="222" r="10" fill="#ffffff"/>',
        ]
        return s

    if dex == 1019:  # Hydrapple: giant glossy crimson/gold candy-apple cauldron with FIVE distinct writhing green/yellow wyrm heads (1 tall central crowned head + 4 flanking hydra heads)!
        s += [
            # Tall central royal crowned serpentine wyrm neck & fierce dragon head!
            f'<path d="M236,246 C234,174 238,118 256,88 C274,118 278,174 276,246 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="96" rx="34" ry="26" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="234,76 226,42 250,68 256,36 262,68 286,42 278,76" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<circle cx="242" cy="92" r="7" fill="{eye}" stroke="{S}" stroke-width="3"/><circle cx="270" cy="92" r="7" fill="{eye}" stroke="{S}" stroke-width="3"/>',
            # Upper-Left & Upper-Right writhing hydra wyrm heads arching out!
            f'<path d="M204,244 C156,196 124,154 114,118" fill="none" stroke="{S}" stroke-width="32" stroke-linecap="round"/>',
            f'<path d="M204,244 C156,196 124,154 114,118" fill="none" stroke="{c3}" stroke-width="18" stroke-linecap="round"/>',
            f'<ellipse cx="108" cy="116" rx="26" ry="20" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="102" cy="112" r="6" fill="{eye}" stroke="{S}" stroke-width="2.5"/>',
            f'<path d="M308,244 C356,196 388,154 398,118" fill="none" stroke="{S}" stroke-width="32" stroke-linecap="round"/>',
            f'<path d="M308,244 C356,196 388,154 398,118" fill="none" stroke="{c3}" stroke-width="18" stroke-linecap="round"/>',
            f'<ellipse cx="404" cy="116" rx="26" ry="20" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="410" cy="112" r="6" fill="{eye}" stroke="{S}" stroke-width="2.5"/>',
            # Lower-Left & Lower-Right peeking hydra wyrm heads flanking the apple!
            f'<path d="M168,308 C114,296 82,276 74,242" fill="none" stroke="{S}" stroke-width="28" stroke-linecap="round"/>',
            f'<path d="M168,308 C114,296 82,276 74,242" fill="none" stroke="{c3}" stroke-width="15" stroke-linecap="round"/>',
            f'<ellipse cx="74" cy="238" rx="24" ry="18" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="68" cy="234" r="5.5" fill="{eye}" stroke="{S}" stroke-width="2.5"/>',
            f'<path d="M344,308 C398,296 430,276 438,242" fill="none" stroke="{S}" stroke-width="28" stroke-linecap="round"/>',
            f'<path d="M344,308 C398,296 430,276 438,242" fill="none" stroke="{c3}" stroke-width="15" stroke-linecap="round"/>',
            f'<ellipse cx="438" cy="238" rx="24" ry="18" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="444" cy="234" r="5.5" fill="{eye}" stroke="{S}" stroke-width="2.5"/>',
            # Colossal glossy candy-apple cauldron body!
            f'<path d="M132,298 C126,222 182,196 256,204 C330,196 386,222 380,298 C374,376 322,412 256,406 C190,412 138,376 132,298 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Dripping golden caramel syrup rim crowning the cauldron!
            f'<path d="M142,254 C166,228 212,216 256,222 C300,216 346,228 370,254 C350,282 328,252 308,284 C288,308 272,268 256,294 C240,268 224,308 204,284 C184,252 162,282 142,254 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            cel_shadow("M372,266 C384,330 342,400 264,404 C318,388 360,336 362,272 Z", 0.22),
            cel_highlight(194, 326, 30, 14, -22, 0.34),
        ]
        return s

    if dex == 1020:  # Flamariete (Gouging Fire): massive armored prehistoric Triceratops-Entei with GIGANTIC jagged flame-crested fossil frill & volcanic plumes!
        s += [
            # Billowing volcanic smoke & flame tail plumes flaring behind right!
            f'<path d="M336,282 C388,242 436,252 444,296 C446,334 402,356 352,334 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Heavy armored dinosaur legs with volcanic cuff bands
            f'<path d="M156,318 L142,414 L208,414 L220,334 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M324,318 L338,414 L272,414 L260,334 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<rect x="144" y="376" width="64" height="18" rx="6" fill="#334155" stroke="{S}" stroke-width="5"/>',
            f'<rect x="272" y="376" width="64" height="18" rx="6" fill="#334155" stroke="{S}" stroke-width="5"/>',
            # Hulking armored prehistoric Entei-Triceratops body with charcoal dorsal armor!
            f'<path d="M138,274 C136,214 186,192 256,196 C326,200 374,234 366,294 C358,342 308,358 248,354 C184,350 140,322 138,274 Z" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M196,198 C246,178 326,188 358,236 L334,274 C296,244 246,238 196,248 Z" fill="#334155" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            cel_shadow("M358,248 C372,298 338,348 262,354 C312,340 348,302 350,254 Z", 0.22),
            # COLOSSAL JAGGED TRICERATOPS FLAME-CREST SHIELD FRILL encircling head! (Unmistakable Gouging Fire signature!)
            f'<path d="M174,236 L86,196 L112,146 L76,102 L148,108 L174,56 L218,98 L256,48 L294,98 L338,56 L354,116 L396,128 L352,178 L314,236 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M134,148 L176,118 L216,144 L256,96 L296,144 L336,122" fill="none" stroke="{c3}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>',
            # Fierce armored Triceratops-lion head with big curved nose horn & brow tusks!
            f'<path d="M154,202 C154,146 192,126 238,126 C284,126 322,146 322,202 L302,262 L238,278 L174,262 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Iconic central Triceratops nasal horn + armored cheek moustache plates!
            f'<polygon points="222,196 238,134 254,196" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M164,226 L124,258 L184,266 M312,226 L352,258 L292,266" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            cel_highlight(212, 146, 20, 8, -16, 0.28),
            *fierce_eyes(202, 274, 186, w=32, h=18, iris=eye, sclera="#fef08a"),
            f'<path d="M204,238 Q238,256 272,238" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
        ]
        return s

    if dex == 1021:  # Electrofuria (Raging Bolt): towering long-necked Brontosaurus-Raikou with a DRAMATIC PURPLE-AND-WHITE THUNDERCLOUD HALO RUFF around its saber-toothed head!
        s += [
            # Zigzagging electric lightning-bolt tail whipping out right!
            f'<polygon points="324,312 384,282 366,318 426,288 378,354 388,324 328,342" fill="{eye}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Sturdy long sauropod dinosaur legs with bold black tiger lightning-stripes!
            f'<path d="M168,318 L156,418 L208,418 L220,334 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M316,318 L328,418 L276,418 L264,334 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M164,364 L206,356 M276,356 L320,364" stroke="{c3}" stroke-width="8" stroke-linecap="round"/>',
            # Compact striped sauropod torso
            f'<path d="M158,296 C158,248 206,236 266,244 C324,252 356,282 346,322 C336,354 288,362 232,356 C178,352 158,328 158,296 Z" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M236,246 L252,292 L268,248 M288,254 L302,298 L318,262" fill="none" stroke="{c3}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>',
            cel_shadow("M340,282 C352,320 322,356 260,358 C302,346 332,320 334,286 Z", 0.18),
            # TOWERING LONG S-CURVED BRONTOSAURUS NECK soaring straight up to the clouds!
            f'<path d="M174,274 C166,204 184,142 208,108 L256,118 C236,162 224,216 228,278 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M178,224 L224,214 M186,184 L234,174" stroke="{c3}" stroke-width="8" stroke-linecap="round"/>',
            # ICONIC BILLOWING PURPLE & WHITE THUNDERCLOUD HALO RING encircling its towering head!
            f'<path d="M118,128 C98,96 124,62 162,72 C178,42 232,38 258,64 C294,42 346,62 344,102 C372,118 362,164 322,166 C304,192 254,194 232,174 C198,196 142,186 138,154 C112,154 108,138 118,128 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M142,118 C148,84 196,68 238,84 C278,66 328,88 322,126 C318,152 284,164 252,156" fill="none" stroke="#f8fafc" stroke-width="10" opacity="0.55" stroke-linecap="round"/>',
            # Fierce Raikou saber-toothed head emerging proudly from inside the thundercloud!
            f'<polygon points="184,96 164,58 212,86" fill="{eye}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<polygon points="280,96 300,58 252,86" fill="{eye}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<ellipse cx="232" cy="118" rx="48" ry="38" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            cel_highlight(214, 96, 16, 7, -14, 0.30),
            *fierce_eyes(208, 256, 114, w=28, h=16, iris=eye, sclera="#fef08a"),
            # Iconic Raikou saber-fangs!
            f'<polygon points="204,142 212,172 222,146" fill="#ffffff" stroke="{S}" stroke-width="4"/>',
            f'<polygon points="260,142 252,172 242,146" fill="#ffffff" stroke="{S}" stroke-width="4"/>',
        ]
        return s

    if dex == 1022:  # Ferromole (Iron Boulder): stocky armored futuristic cyber-Terrakion ox-bull with HUGE glowing neon-orange laser bull-horns & digital visor!
        s += [
            # Heavy metallic armored cyber-bull legs
            f'<path d="M154,316 L142,414 L208,414 L218,334 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M358,316 L370,414 L304,414 L294,334 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<rect x="144" y="384" width="64" height="22" rx="6" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<rect x="304" y="384" width="64" height="22" rx="6" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            # Broad armored robotic ox-bull torso with glowing neon-orange cyber-stripes!
            f'<path d="M126,256 C122,184 180,152 256,152 C332,152 390,184 386,256 C382,326 332,358 256,358 C180,358 130,326 126,256 Z" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            # Armored bronze/gunmetal chest shield & glowing neon-orange neck-collar vents
            f'<path d="M168,242 L256,282 L344,242 L328,336 L256,356 L184,336 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M188,274 L256,304 L324,274" fill="none" stroke="{c3}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>',
            cel_shadow("M376,214 C392,282 348,348 264,356 C322,338 364,290 366,220 Z", 0.22),
            # HUGE CURVING GLOWING NEON-ORANGE LASER BULL-HORNS sweeping wide & upward!
            f'<path d="M196,164 C132,158 84,116 74,64 C118,96 156,118 206,132 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M316,164 C380,158 428,116 438,64 C394,96 356,118 306,132 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M108,104 L178,136 M404,104 L334,136" stroke="#fef08a" stroke-width="5" opacity="0.65" stroke-linecap="round"/>',
            # Angular armored cyber-bull head + glossy black digital LED visor + cyan optic eyes!
            f'<path d="M186,184 C186,132 218,114 256,114 C294,114 326,132 326,184 L310,248 L256,264 L202,248 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_highlight(232, 134, 20, 8, -14, 0.30),
            f'<rect x="198" y="164" width="116" height="36" rx="12" fill="#0f172a" stroke="{S}" stroke-width="5.5"/>',
            f'<polygon points="210,174 244,180 240,192 212,188" fill="{eye}"/>',
            f'<polygon points="302,174 268,180 272,192 300,188" fill="{eye}"/>',
            f'<path d="M226,228 L256,242 L286,228" fill="none" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 1023:  # Ferrotesta (Iron Crown): regal sleek cyber-Cobalion stag with RADIANT GOLDEN SWORD-CROWN HORNS, azure chrome body & neon cyan visor!
        s += [
            # Regal slender metallic stag legs with armored steel greaves
            f'<path d="M182,316 L166,418 L198,418 L214,330 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M314,316 L330,418 L298,418 L282,330 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M224,324 L218,412 L242,412 L248,328 Z" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M276,324 L282,412 L258,412 L252,328 Z" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Swept glowing golden blade-tail
            f'<polygon points="334,274 416,238 388,292 332,304" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Sleek regal metallic azure/chrome stag torso with golden shoulder armor plates
            f'<path d="M168,274 C166,226 214,208 274,216 C332,224 354,258 346,298 C338,334 292,344 236,338 C186,332 168,308 168,274 Z" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M174,238 L244,218 L266,262 L202,286 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            cel_shadow("M340,256 C352,296 322,338 264,340 C302,328 330,300 332,260 Z", 0.18),
            # Tall noble metallic neck with glowing golden armored ruff collar!
            f'<path d="M184,248 L194,154 L244,154 L248,248 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M172,216 L218,246 L264,216 L248,186 L218,204 L188,186 Z" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # RADIANT GOLDEN ENERGY SWORD-CROWN HORNS arching majestically like lightning blades!
            f'<polygon points="196,136 124,54 152,116 112,112 184,158" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="240,136 312,54 284,116 324,112 252,158" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="208,128 218,62 230,128" fill="{eye}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Regal angular stag head + sleek black LED cyber-visor + glowing cyan optics!
            f'<path d="M158,176 C164,132 204,116 244,128 C268,140 270,174 246,194 C216,208 168,202 158,176 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_highlight(204, 138, 18, 8, -16, 0.34),
            f'<rect x="168" y="150" width="78" height="26" rx="10" fill="#0f172a" stroke="{S}" stroke-width="5"/>',
            f'<polygon points="178,158 202,162 198,170 180,168" fill="{eye}"/>',
            f'<polygon points="236,158 212,162 216,170 234,168" fill="{eye}"/>',
        ]
        return s

    if dex == 1025:  # Pecharunt: mischievous purple peach-shell Mythical splitting open like a clamshell with swirling indigo face, pink cheeks, curly devil-horns & toxic mist!
        s += [
            # Swirling glowing toxic pink-purple mist tendrils floating beneath shell!
            f'<path d="M196,354 C166,396 188,434 236,418 C252,438 286,434 294,412 C332,424 352,388 318,354 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # SPLIT GLOSSY PURPLE PEACH-SHELL HALVES opening wide like an ornate clamshell!
            f'<path d="M174,232 C104,194 64,256 96,326 C124,376 196,386 242,348 C206,324 188,282 174,232 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M338,232 C408,194 448,256 416,326 C388,376 316,386 270,348 C306,324 324,282 338,232 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Inner glowing pink-rose peach-flesh lining inside open shell halves!
            f'<path d="M170,248 C126,232 104,274 124,318 C144,352 186,358 218,334 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M342,248 C386,232 408,274 388,318 C368,352 326,358 294,334 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            cel_highlight(120, 246, 20, 10, -28, 0.34),
            cel_highlight(392, 246, 20, 10, 28, 0.34),
            # Pointed peach-tip crown & twin curly mischievous violet swirl-horns atop head!
            f'<path d="M236,154 C216,104 176,84 156,106 C144,122 162,144 182,136" fill="none" stroke="{S}" stroke-width="20" stroke-linecap="round"/>',
            f'<path d="M236,154 C216,104 176,84 156,106 C144,122 162,144 182,136" fill="none" stroke="{c1}" stroke-width="10" stroke-linecap="round"/>',
            f'<path d="M276,154 C296,104 336,84 356,106 C368,122 350,144 330,136" fill="none" stroke="{S}" stroke-width="20" stroke-linecap="round"/>',
            f'<path d="M276,154 C296,104 336,84 356,106 C368,122 350,144 330,136" fill="none" stroke="{c1}" stroke-width="10" stroke-linecap="round"/>',
            f'<polygon points="240,146 256,88 272,146" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Round glossy dark-indigo Mythical core head peeking from inside the split peach!
            f'<circle cx="256" cy="242" r="84" fill="{c3}" stroke="{S}" stroke-width="9"/>',
            cel_shadow("M332,208 C348,262 316,320 256,324 C300,310 328,266 326,214 Z", 0.24),
            cel_highlight(224, 192, 24, 11, -20, 0.28),
            # Rosy glowing pink peach-blush cheeks + mischievous curved golden eyes + impish grin!
            f'<ellipse cx="196" cy="264" rx="18" ry="12" fill="{c2}" opacity="0.85"/>',
            f'<ellipse cx="316" cy="264" rx="18" ry="12" fill="{c2}" opacity="0.85"/>',
            *fierce_eyes(222, 290, 234, w=34, h=20, iris=eye, sclera="#fef08a"),
            f'<path d="M222,276 Q256,304 290,276 Q256,286 222,276 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="236,280 242,292 248,280" fill="#ffffff"/><polygon points="264,280 270,292 276,280" fill="#ffffff"/>',
        ]
        return s

    return None
