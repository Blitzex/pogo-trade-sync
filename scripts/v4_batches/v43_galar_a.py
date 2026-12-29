"""
High-craft v4.3 cel-shaded SVG upgrades for ALL 46 remaining Galar A Pokémon (#810–#857,
skipping #831 Wooloo and #832 Dubwool which live in v43_priority.py):

  #810 Grookey, #811 Thwackey, #812 Rillaboom, #813 Scorbunny, #814 Raboot,
  #815 Cinderace, #816 Sobble, #817 Drizzile, #818 Inteleon, #819 Skwovet,
  #820 Greedent, #821 Rookidee, #822 Corvisquire, #823 Corviknight, #824 Blipbug,
  #825 Dottler, #826 Orbeetle, #827 Nickit, #828 Thievul, #829 Gossifleur,
  #830 Eldegoss, #833 Chewtle, #834 Drednaw, #835 Yamper, #836 Boltund,
  #837 Rolycoly, #838 Carkol, #839 Coalossal, #840 Applin, #841 Flapple,
  #842 Appletun, #843 Silicobra, #844 Sandaconda, #845 Cramorant, #846 Arrokuda,
  #847 Barraskewda, #848 Toxel, #849 Toxtricity, #850 Sizzlipede, #851 Centiskorch,
  #852 Clobbopus, #853 Grapploct, #854 Sinistea, #855 Polteageist, #856 Hatenna,
  #857 Hattrem.

Every species satisfies SVG_QUALITY_RULES.md: >= 16 anatomical primitives,
>= 5 curved paths/polygons, cel-shading shadows + specular highlights,
expressive species-accurate eyes, and verified authentic Normal & Shiny palettes.
"""
from __future__ import annotations

from typing import Dict, List
from v4_batches.svg_primitives import OUTLINE, cel_highlight, cel_shadow, cute_eyes, fierce_eyes, dot_eyes

# Verified authentic Normal ("np") and Shiny ("sp") 5-tuples: (bg, c1, c2, c3, eye)
V43_PALETTE_OVERRIDES_GALAR_A: Dict[int, dict] = {
    810: {"curated": True, "np": ("#1d381c", "#65c447", "#f97316", "#9a5b32", "#1e293b"), "sp": ("#2b381a", "#bef264", "#facc15", "#b45309", "#1e293b")},
    811: {"curated": True, "np": ("#19381d", "#22c55e", "#a3e635", "#f97316", "#1e293b"), "sp": ("#29381a", "#84cc16", "#d9f99d", "#facc15", "#1e293b")},
    812: {"curated": True, "np": ("#1b361e", "#8c5a3c", "#16a34a", "#d9a066", "#dc2626"), "sp": ("#28381a", "#b5894c", "#84cc16", "#fde047", "#ea580c")},
    813: {"curated": True, "np": ("#3d2418", "#f8fafc", "#f97316", "#facc15", "#dc2626"), "sp": ("#3a2e16", "#fef9c3", "#facc15", "#f97316", "#ea580c")},
    814: {"curated": True, "np": ("#2a1e24", "#334155", "#dc2626", "#f8fafc", "#facc15"), "sp": ("#332620", "#78716c", "#f59e0b", "#fef9c3", "#fde047")},
    815: {"curated": True, "np": ("#3d1d1c", "#f8fafc", "#dc2626", "#1e3a8a", "#facc15"), "sp": ("#2b262c", "#cbd5e1", "#f97316", "#334155", "#fde047")},
    816: {"curated": True, "np": ("#152f45", "#38bdf8", "#facc15", "#0284c7", "#1e293b"), "sp": ("#2b1e42", "#a855f7", "#f472b6", "#6b21a8", "#1e293b")},
    817: {"curated": True, "np": ("#162c45", "#38bdf8", "#22c55e", "#7e22ce", "#facc15"), "sp": ("#2b1c40", "#9333ea", "#ec4899", "#2dd4bf", "#fde047")},
    818: {"curated": True, "np": ("#152845", "#2563eb", "#bae6fd", "#facc15", "#0ea5e9"), "sp": ("#2c1d40", "#f8fafc", "#6366f1", "#ec4899", "#38bdf8")},
    819: {"curated": True, "np": ("#36281c", "#b4733c", "#fef3c7", "#78350f", "#1e293b"), "sp": ("#3d1e24", "#dc2626", "#fef3c7", "#991b1b", "#1e293b")},
    820: {"curated": True, "np": ("#36251a", "#9a5b32", "#fef3c7", "#6b3410", "#1e293b"), "sp": ("#3d1c22", "#b91c1c", "#fef3c7", "#7f1d1d", "#1e293b")},
    821: {"curated": True, "np": ("#152a45", "#2563eb", "#facc15", "#1e293b", "#dc2626"), "sp": ("#3a3014", "#facc15", "#f8fafc", "#1e293b", "#dc2626")},
    822: {"curated": True, "np": ("#152545", "#1d4ed8", "#1e293b", "#cbd5e1", "#dc2626"), "sp": ("#282b36", "#94a3b8", "#1e293b", "#f8fafc", "#dc2626")},
    823: {"curated": True, "np": ("#1e2638", "#2d3a4f", "#475569", "#dc2626", "#ef4444"), "sp": ("#262936", "#cbd5e1", "#64748b", "#dc2626", "#ef4444")},
    824: {"curated": True, "np": ("#182a45", "#2563eb", "#f97316", "#facc15", "#38bdf8"), "sp": ("#2b1e40", "#7e22ce", "#f97316", "#facc15", "#38bdf8")},
    825: {"curated": True, "np": ("#382616", "#ea580c", "#facc15", "#38bdf8", "#fde047"), "sp": ("#2b1d40", "#7e22ce", "#38bdf8", "#f97316", "#facc15")},
    826: {"curated": True, "np": ("#3d1a1c", "#dc2626", "#1e293b", "#facc15", "#38bdf8"), "sp": ("#2b1942", "#7e22ce", "#1e293b", "#38bdf8", "#fde047")},
    827: {"curated": True, "np": ("#3d2416", "#ea580c", "#fef3c7", "#1e293b", "#22c55e"), "sp": ("#242834", "#64748b", "#f8fafc", "#1e293b", "#38bdf8")},
    828: {"curated": True, "np": ("#3d2016", "#c2410c", "#fef3c7", "#1e293b", "#facc15"), "sp": ("#242834", "#64748b", "#f8fafc", "#1e293b", "#38bdf8")},
    829: {"curated": True, "np": ("#24381c", "#facc15", "#22c55e", "#ef4444", "#1e293b"), "sp": ("#33203d", "#f472b6", "#22c55e", "#9333ea", "#1e293b")},
    830: {"curated": True, "np": ("#223820", "#f8fafc", "#22c55e", "#facc15", "#1e293b"), "sp": ("#38301a", "#fef08a", "#4ade80", "#f97316", "#1e293b")},
    833: {"curated": True, "np": ("#153242", "#38bdf8", "#facc15", "#4d7c0f", "#1e293b"), "sp": ("#1e381c", "#4ade80", "#facc15", "#15803d", "#1e293b")},
    834: {"curated": True, "np": ("#152c42", "#0284c7", "#64748b", "#f97316", "#facc15"), "sp": ("#1a3820", "#16a34a", "#57534e", "#ea580c", "#facc15")},
    835: {"curated": True, "np": ("#3a3014", "#facc15", "#f8fafc", "#9a5b32", "#22c55e"), "sp": ("#3d2432", "#f472b6", "#f8fafc", "#d97706", "#22c55e")},
    836: {"curated": True, "np": ("#3a3014", "#facc15", "#1e293b", "#4ade80", "#22c55e"), "sp": ("#3d2614", "#f59e0b", "#334155", "#a3e635", "#22c55e")},
    837: {"curated": True, "np": ("#1e2028", "#334155", "#ef4444", "#1e293b", "#f97316"), "sp": ("#172540", "#1e3a8a", "#ef4444", "#3b82f6", "#f97316")},
    838: {"curated": True, "np": ("#1e2028", "#334155", "#f97316", "#dc2626", "#facc15"), "sp": ("#172540", "#1e3a8a", "#f97316", "#dc2626", "#fde047")},
    839: {"curated": True, "np": ("#261c1c", "#1e293b", "#dc2626", "#f97316", "#facc15"), "sp": ("#17243d", "#1e3a8a", "#dc2626", "#f97316", "#fde047")},
    840: {"curated": True, "np": ("#3d1c1c", "#dc2626", "#22c55e", "#bef264", "#1e293b"), "sp": ("#1e381c", "#84cc16", "#16a34a", "#facc15", "#1e293b")},
    841: {"curated": True, "np": ("#3d1c1c", "#dc2626", "#84cc16", "#fef08a", "#1e293b"), "sp": ("#1e381c", "#22c55e", "#a3e635", "#fef9c3", "#1e293b")},
    842: {"curated": True, "np": ("#20381c", "#4ade80", "#b4733c", "#dc2626", "#1e293b"), "sp": ("#29381a", "#a3e635", "#ca8a3e", "#22c55e", "#1e293b")},
    843: {"curated": True, "np": ("#332e22", "#a8a29e", "#fef3c7", "#57534e", "#f59e0b"), "sp": ("#382918", "#ca8a3e", "#fef9c3", "#78350f", "#facc15")},
    844: {"curated": True, "np": ("#332d22", "#a8a29e", "#fef3c7", "#57534e", "#facc15"), "sp": ("#25361d", "#65a30d", "#fef3c7", "#3f6212", "#fde047")},
    845: {"curated": True, "np": ("#152c45", "#2563eb", "#f8fafc", "#facc15", "#22c55e"), "sp": ("#3d2416", "#f97316", "#f8fafc", "#facc15", "#22c55e")},
    846: {"curated": True, "np": ("#33251c", "#9a5b32", "#cbd5e1", "#facc15", "#dc2626"), "sp": ("#242442", "#4f46e5", "#e2e8f0", "#facc15", "#ef4444")},
    847: {"curated": True, "np": ("#33251c", "#8c522c", "#38bdf8", "#cbd5e1", "#dc2626"), "sp": ("#222242", "#4338ca", "#67e8f9", "#e2e8f0", "#ef4444")},
    848: {"curated": True, "np": ("#2b1e40", "#9333ea", "#f8fafc", "#facc15", "#1e293b"), "sp": ("#3d1c2e", "#e11d48", "#f8fafc", "#facc15", "#1e293b")},
    849: {"curated": True, "np": ("#2b1c42", "#7e22ce", "#facc15", "#1e293b", "#38bdf8"), "sp": ("#3d1a2c", "#e11d48", "#facc15", "#3b0764", "#38bdf8")},
    850: {"curated": True, "np": ("#3d1c1c", "#dc2626", "#facc15", "#f97316", "#1e293b"), "sp": ("#241d38", "#b91c1c", "#38bdf8", "#0ea5e9", "#1e293b")},
    851: {"curated": True, "np": ("#3d1a1c", "#dc2626", "#facc15", "#f97316", "#fde047"), "sp": ("#1e1f42", "#991b1b", "#2563eb", "#38bdf8", "#facc15")},
    852: {"curated": True, "np": ("#3d2416", "#f97316", "#f8fafc", "#38bdf8", "#1e293b"), "sp": ("#152c45", "#38bdf8", "#f8fafc", "#ef4444", "#1e293b")},
    853: {"curated": True, "np": ("#162645", "#1d4ed8", "#facc15", "#38bdf8", "#fde047"), "sp": ("#3d1a1c", "#dc2626", "#f8fafc", "#38bdf8", "#facc15")},
    854: {"curated": True, "np": ("#24223d", "#7e22ce", "#f8fafc", "#2563eb", "#facc15"), "sp": ("#3d2036", "#ec4899", "#fae8ff", "#9333ea", "#fde047")},
    855: {"curated": True, "np": ("#24203d", "#7e22ce", "#f8fafc", "#2563eb", "#facc15"), "sp": ("#3d1e36", "#ec4899", "#fce7f3", "#9333ea", "#fde047")},
    856: {"curated": True, "np": ("#3a2434", "#93c5fd", "#f472b6", "#f8fafc", "#1e293b"), "sp": ("#3a2638", "#f8fafc", "#f9a8d4", "#bae6fd", "#1e293b")},
    857: {"curated": True, "np": ("#3a2434", "#7dd3fc", "#f472b6", "#f8fafc", "#1e293b"), "sp": ("#3a2638", "#f8fafc", "#f472b6", "#ddd6fe", "#1e293b")},
}


def build_v43_galar_a_body(dex: int, c1: str, c2: str, c3: str, eye: str) -> List[str] | None:
    S = OUTLINE
    s: List[str] = []

    if dex == 810:  # Grookey: lively chimp starter + curled tail + orange muzzle/ears/paws + twin head leaves + tucked wooden stick
        s += [
            # Curled monkey tail sweeping behind
            f'<path d="M312,348 C384,358 418,308 400,264 C386,232 346,242 350,272 C354,292 374,288 374,274" '
            f'fill="none" stroke="{S}" stroke-width="26" stroke-linecap="round"/>',
            f'<path d="M312,348 C384,358 418,308 400,264 C386,232 346,242 350,272 C354,292 374,288 374,274" '
            f'fill="none" stroke="{c3}" stroke-width="14" stroke-linecap="round"/>',
            # Little orange feet
            f'<path d="M188,378 C176,396 186,412 214,410 C230,408 238,396 232,380 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M280,380 C274,396 282,408 298,410 C326,412 336,396 324,378 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Compact monkey torso
            f'<path d="M198,274 C184,316 192,374 224,386 L288,386 C320,374 328,316 314,274 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_shadow("M310,282 C320,328 310,372 284,384 L256,384 C284,368 298,328 296,282 Z", 0.18),
            # Playful monkey arms with orange paws
            f'<path d="M200,294 C164,302 150,334 166,356 C178,366 196,356 202,334 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<circle cx="168" cy="350" r="16" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<path d="M312,294 C348,302 362,334 346,356 C334,366 316,356 310,334 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<circle cx="344" cy="350" r="16" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            # Rounded orange monkey ears
            f'<circle cx="168" cy="198" r="26" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="168" cy="198" r="13" fill="{c3}" opacity="0.5"/>',
            f'<circle cx="344" cy="198" r="26" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="344" cy="198" r="13" fill="{c3}" opacity="0.5"/>',
            # Wooden drumstick tucked diagonally through head leaves!
            f'<path d="M174,114 L344,82" stroke="{S}" stroke-width="24" stroke-linecap="round"/>',
            f'<path d="M174,114 L344,82" stroke="{c3}" stroke-width="13" stroke-linecap="round"/>',
            # Twin vibrant head leaves holding the stick
            f'<path d="M254,132 C226,118 202,94 218,74 C236,64 258,86 258,124 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M258,132 C286,118 310,94 294,74 C276,64 254,86 254,124 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M226,88 L250,116 M286,88 L262,116" stroke="{S}" stroke-width="3.5" opacity="0.45" stroke-linecap="round"/>',
            # Big cheerful monkey head
            f'<path d="M180,204 C178,150 212,126 256,126 C300,126 334,150 332,204 C330,256 298,284 256,284 C214,284 182,256 180,204 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_highlight(224, 152, 28, 12, -22, 0.28),
            # Iconic warm orange mask-muzzle & happy grin
            f'<path d="M206,222 C202,196 226,184 256,192 C286,184 310,196 306,222 C304,256 282,272 256,272 C230,272 208,256 206,222 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            *cute_eyes(224, 288, 196, r=14, iris=eye, sclera="#ffffff"),
            f'<ellipse cx="248" cy="222" rx="4" ry="2.5" fill="{S}"/><ellipse cx="264" cy="222" rx="4" ry="2.5" fill="{S}"/>',
            f'<path d="M234,240 Q256,260 278,240" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 811:  # Thwackey: rhythmic punk-chimp + twin wooden drumsticks + spiky yellow-green mohawk + athletic stance
        s += [
            # Long energetic curled tail
            f'<path d="M312,350 C388,360 420,300 398,246 C384,216 352,228 358,256" fill="none" stroke="{S}" stroke-width="24" stroke-linecap="round"/>',
            f'<path d="M312,350 C388,360 420,300 398,246 C384,216 352,228 358,256" fill="none" stroke="{c1}" stroke-width="12" stroke-linecap="round"/>',
            # Agile legs & orange monkey feet
            f'<path d="M214,344 L196,396 L228,408 L244,352 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="204" cy="404" rx="24" ry="13" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<path d="M298,344 L316,396 L284,408 L268,352 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="308" cy="404" rx="24" ry="13" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            # Slender rhythmic torso + bright chartreuse belly
            f'<path d="M206,256 C194,296 200,348 228,362 L284,362 C312,348 318,296 306,256 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M224,274 C218,308 226,346 256,352 C286,346 294,308 288,274 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            cel_shadow("M304,264 C314,308 306,348 280,360 L262,360 C286,344 296,306 294,264 Z", 0.18),
            # Left & right arms raised holding twin wooden drumsticks!
            f'<path d="M206,274 C168,266 142,292 146,320 C162,330 184,316 202,298 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M138,314 L98,230" stroke="{S}" stroke-width="18" stroke-linecap="round"/>',
            f'<path d="M138,314 L98,230" stroke="#92400e" stroke-width="9" stroke-linecap="round"/>',
            f'<circle cx="148" cy="316" r="15" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<path d="M306,274 C344,266 370,292 366,320 C350,330 328,316 310,298 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M374,314 L414,230" stroke="{S}" stroke-width="18" stroke-linecap="round"/>',
            f'<path d="M374,314 L414,230" stroke="#92400e" stroke-width="9" stroke-linecap="round"/>',
            f'<circle cx="364" cy="316" r="15" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            # Sweeping spiky yellow-green mohawk crest
            f'<path d="M222,138 L244,72 L274,104 L318,74 L308,128 L346,112 L310,156 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Pointed orange ears
            f'<ellipse cx="180" cy="186" rx="22" ry="18" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="332" cy="186" rx="22" ry="18" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            # Sharp upbeat head + orange face muzzle
            f'<path d="M192,194 C190,148 218,128 256,128 C294,128 322,148 320,194 C318,242 292,262 256,262 C220,262 194,242 192,194 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_highlight(228, 150, 24, 10, -20, 0.28),
            f'<path d="M214,210 C212,188 232,180 256,186 C280,180 300,188 298,210 C296,242 278,256 256,256 C234,256 216,242 214,210 Z" '
            f'fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            *cute_eyes(228, 284, 188, r=12, iris=eye, sclera="#ffffff"),
            f'<path d="M236,226 Q256,242 276,226" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 812:  # Rillaboom: hulking gorilla drummer + massive flowing leafy vine-mane + wooden stump drum + twin sticks
        s += [
            # Enormous leafy green dreadlock mane billowing behind shoulders & crown
            f'<path d="M114,274 C86,214 114,128 178,100 C216,74 296,74 334,100 C398,128 426,214 398,274 '
            f'C412,324 378,368 338,364 L174,364 C134,368 100,324 114,274 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M140,148 Q120,210 136,282 M372,148 Q392,210 376,282 M200,96 Q256,82 312,96" '
            f'fill="none" stroke="{S}" stroke-width="5.5" opacity="0.45" stroke-linecap="round"/>',
            # Broad gorilla shoulders & muscular torso
            f'<path d="M158,246 C146,296 158,364 198,386 L314,386 C354,364 366,296 354,246 C334,212 178,212 158,246 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M196,262 C192,302 204,334 256,338 C308,334 320,302 316,262 Z" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            # Muscular arms raised with twin wooden drumsticks
            f'<path d="M158,256 C114,268 96,316 122,356 C142,374 174,362 184,332 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M128,332 L172,262" stroke="{S}" stroke-width="20" stroke-linecap="round"/>',
            f'<path d="M128,332 L172,262" stroke="{c3}" stroke-width="10" stroke-linecap="round"/>',
            f'<path d="M354,256 C398,268 416,316 390,356 C370,374 338,362 328,332 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M384,332 L340,262" stroke="{S}" stroke-width="20" stroke-linecap="round"/>',
            f'<path d="M384,332 L340,262" stroke="{c3}" stroke-width="10" stroke-linecap="round"/>',
            # Iconic wooden tree-stump battle drum right in front!
            f'<path d="M188,332 L176,412 Q256,432 336,412 L324,332 Z" fill="#78350f" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="332" rx="68" ry="20" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="256" cy="332" rx="44" ry="11" fill="none" stroke="{c1}" stroke-width="4" opacity="0.65"/>',
            f'<path d="M214,358 L210,406 M256,364 L256,414 M298,358 L302,406" stroke="{S}" stroke-width="4" opacity="0.45" stroke-linecap="round"/>',
            # Leafy crown tuft & stern gorilla head
            f'<path d="M196,174 C194,132 222,114 256,114 C290,114 318,132 316,174 C314,224 290,248 256,248 C222,248 198,224 196,174 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M204,134 Q256,104 308,134 L296,154 Q256,138 216,154 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            cel_highlight(232, 134, 24, 9, -15, 0.25),
            f'<ellipse cx="256" cy="212" rx="42" ry="28" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            *fierce_eyes(228, 284, 180, w=30, h=16, iris=eye, sclera="#ffffff"),
            f'<path d="M228,220 Q256,210 284,220 L278,234 Q256,228 234,234 Z" fill="#f8fafc" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 813:  # Scorbunny: energetic white rabbit + tall orange-tipped ears + yellow nose bandage + fire-pad feet
        s += [
            # Fluffy little white tail puff peeking behind
            f'<circle cx="322" cy="348" r="24" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            # Tall sweeping bunny ears with orange tips
            f'<path d="M222,174 C190,126 172,72 198,62 C220,56 244,104 246,164 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M188,102 C180,78 188,64 198,62 C210,60 222,80 226,102 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M290,174 C322,126 340,72 314,62 C292,56 268,104 266,164 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M324,102 C332,78 324,64 314,62 C302,60 290,80 286,102 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            # Oversized energetic bunny feet with orange toes & yellow fire-pads
            f'<path d="M174,386 C164,404 186,418 224,414 C244,410 248,392 234,376 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="192" cy="400" rx="16" ry="9" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            f'<path d="M338,386 C348,404 326,418 288,414 C268,410 264,392 278,376 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="320" cy="400" rx="16" ry="9" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            # Slim athletic rabbit torso + orange neck-collar
            f'<path d="M214,268 C202,306 206,364 232,382 L280,382 C306,364 310,306 298,268 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_shadow("M296,274 C306,314 300,362 278,380 L258,380 C282,360 290,316 286,274 Z", 0.16),
            f'<path d="M210,264 Q256,294 302,264 L298,284 Q256,312 214,284 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Cheerful arms raised in excitement
            f'<path d="M210,282 C174,274 156,296 168,318 C180,328 200,316 212,302 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M302,282 C338,274 356,296 344,318 C332,328 312,316 300,302 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Round expressive bunny head with fluffy cheek tufts
            f'<path d="M184,212 C182,162 214,142 256,142 C298,142 330,162 328,212 C340,224 334,242 314,244 '
            f'C302,266 280,274 256,274 C232,274 210,266 198,244 C178,242 172,224 184,212 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_highlight(228, 164, 24, 11, -22, 0.30),
            # Signature yellow bandage across bridge of nose!
            f'<rect x="234" y="196" width="44" height="16" rx="6" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<line x1="246" y1="198" x2="246" y2="210" stroke="{S}" stroke-width="2.5" opacity="0.5"/>',
            f'<line x1="266" y1="198" x2="266" y2="210" stroke="{S}" stroke-width="2.5" opacity="0.5"/>',
            *cute_eyes(218, 294, 212, r=14, iris=eye, sclera="#ffffff"),
            # Pink nose & cheerful open rabbit smile
            f'<polygon points="256,228 248,220 264,220" fill="{c2}" stroke="{S}" stroke-width="3.5" stroke-linejoin="round"/>',
            f'<path d="M236,242 Q256,262 276,242" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 814:  # Raboot: cool brooding ninja-hare + hands-in-pockets charcoal hoodie + high crimson turtleneck + swept ears
        s += [
            # Tall swept-back dark bunny ears with crimson stripe
            f'<path d="M214,154 C176,108 148,76 172,62 C196,52 228,96 240,144 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M174,88 L196,80 L212,116 L190,120 Z" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            f'<path d="M298,154 C336,108 364,76 340,62 C316,52 284,96 272,144 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M338,88 L316,80 L300,116 L322,120 Z" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            # Sleek ninja legs + crimson socks + agile feet
            f'<path d="M212,340 L196,404 L232,408 L242,346 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M200,378 L234,380 L232,408 L196,404 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M300,340 L316,404 L280,408 L270,346 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M312,378 L278,380 L280,408 L316,404 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            # Brooding dark hoodie torso with hands tucked coolly into front pockets!
            f'<path d="M188,244 C174,284 182,346 214,358 L298,358 C330,346 338,284 324,244 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_shadow("M320,252 C334,294 324,344 296,356 L264,356 C296,338 308,294 304,252 Z", 0.22),
            # Pocket creases showing tucked forearms
            f'<path d="M200,296 Q226,312 242,334 M312,296 Q286,312 270,334" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
            f'<path d="M218,322 L248,330 M294,322 L264,330" fill="none" stroke="{c2}" stroke-width="5" stroke-linecap="round"/>',
            # Head with white upper forehead & crimson forehead patch
            f'<path d="M192,188 C192,140 220,124 256,124 C292,124 320,140 320,188 C320,228 294,248 256,248 C218,248 192,228 192,188 Z" '
            f'fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M196,158 C206,126 306,126 316,158 L294,168 Q256,152 218,168 Z" fill="{c1}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="256,138 242,162 270,162" fill="{c2}" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            cel_highlight(230, 144, 18, 8, -18, 0.25),
            # Iconic high crimson turtleneck collar hiding mouth!
            f'<path d="M188,216 C214,202 298,202 324,216 L332,262 Q256,286 180,262 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M204,234 Q256,248 308,234" fill="none" stroke="{S}" stroke-width="4" opacity="0.4" stroke-linecap="round"/>',
            # Cool narrowed eyes peering over the high collar
            *fierce_eyes(224, 288, 188, w=30, h=15, iris=eye, sclera="#ffffff"),
        ]
        return s

    if dex == 815:  # Cinderace: heroic soccer-striker hare + golden crown crest + navy shorts + blazing Pyro Ball
        s += [
            # Long sweeping soccer-ace bunny ears with red tips & gold accents
            f'<path d="M220,146 C182,102 150,58 176,48 C202,42 232,88 244,136 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M168,82 C164,62 170,50 176,48 C192,46 206,66 212,86 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M292,146 C330,102 362,58 336,48 C310,42 280,88 268,136 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M344,82 C348,62 342,50 336,48 C320,46 306,66 300,86 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            # Dynamic athletic legs with navy shorts & red striker-socks
            f'<path d="M214,324 L184,398 L218,412 L244,338 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M192,374 L222,384 L218,412 L184,398 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M298,324 L334,384 L302,402 L268,338 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M318,358 L292,374 L302,402 L334,384 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            # Blazing Pyro Ball hovering near right kicking foot!
            f'<path d="M366,338 C392,324 416,356 404,386 C394,410 356,412 346,388 C338,366 346,348 366,338 Z" '
            f'fill="#f97316" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<circle cx="376" cy="378" r="18" fill="{eye}"/>',
            f'<circle cx="372" cy="374" r="8" fill="#ffffff" opacity="0.7"/>',
            # Navy-blue soccer shorts with golden belt
            f'<path d="M204,296 L308,296 L318,348 L272,344 L256,326 L240,344 L194,348 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<rect x="206" y="288" width="100" height="14" rx="5" fill="{eye}" stroke="{S}" stroke-width="5"/>',
            # Sleek white jersey torso with crimson chest-V & shoulder pads
            f'<path d="M208,218 L304,218 L308,292 L204,292 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M208,218 L256,266 L304,218 L292,248 L256,282 L220,248 Z" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            # Confident arms in striker pose
            f'<path d="M208,232 C164,244 146,278 164,298 C178,306 196,288 210,264 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M304,232 C348,244 366,278 348,298 C334,306 316,288 302,264 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Heroic rabbit head + golden royal crown-crest!
            f'<path d="M196,174 C194,132 222,116 256,116 C290,116 318,132 316,174 C314,212 290,232 256,232 C222,232 198,212 196,174 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="224,138 236,96 256,120 276,96 288,138 256,146" fill="{eye}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            cel_highlight(232, 150, 20, 8, -20, 0.28),
            *fierce_eyes(226, 286, 174, w=30, h=16, iris=c2, sclera="#ffffff"),
            f'<path d="M236,204 Q256,218 278,200" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 816:  # Sobble: adorable shy water chameleon + spiraling tail + tall yellow head-fin + teary eyes
        s += [
            # Iconic tightly coiled chameleon spiral tail
            f'<path d="M304,352 C376,368 418,322 406,272 C394,228 346,230 342,266 C338,296 372,306 378,282 C382,268 366,262 362,272" '
            f'fill="none" stroke="{S}" stroke-width="26" stroke-linecap="round"/>',
            f'<path d="M304,352 C376,368 418,322 406,272 C394,228 346,230 342,266 C338,296 372,306 378,282 C382,268 366,262 362,272" '
            f'fill="none" stroke="{c1}" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M342,266 C338,296 372,306 378,282" fill="none" stroke="{c3}" stroke-width="6" stroke-linecap="round"/>',
            # Tall curved yellow head-fin sail!
            f'<path d="M244,148 C236,96 274,64 316,80 C306,112 288,138 274,154 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M256,144 C256,110 278,88 302,88" fill="none" stroke="{c3}" stroke-width="5" opacity="0.55" stroke-linecap="round"/>',
            # Little webbed chameleon feet
            f'<ellipse cx="212" cy="390" rx="26" ry="15" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="298" cy="390" rx="26" ry="15" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            # Compact pear-shaped chameleon body + pale chest
            f'<path d="M206,278 C190,318 196,374 230,388 L282,388 C316,374 322,318 306,278 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="338" rx="34" ry="38" fill="#e0f2fe" opacity="0.85" stroke="{S}" stroke-width="4.5"/>',
            cel_shadow("M302,286 C316,326 308,370 280,386 L262,386 C288,368 298,328 294,286 Z", 0.18),
            # Shy little mitten-arms folded over tummy
            f'<path d="M206,298 C180,312 188,344 218,342 C230,340 232,324 218,314 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M306,298 C332,312 324,344 294,342 C282,340 280,324 294,314 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Oversized expressive chameleon head
            f'<path d="M174,210 C172,154 208,134 256,134 C304,134 340,154 338,210 C336,264 302,290 256,290 C210,290 176,264 174,210 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_highlight(224, 158, 28, 12, -20, 0.30),
            # Iconic bright yellow oval cheek-circles
            f'<ellipse cx="198" cy="244" rx="18" ry="13" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<ellipse cx="314" cy="244" rx="18" ry="13" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            # Huge watery teary eyes + trembling little frown + glistening teardrop
            *cute_eyes(220, 292, 206, r=18, iris=eye, sclera="#ffffff"),
            f'<path d="M204,228 C196,244 206,256 214,244 C218,238 212,230 204,228 Z" fill="#bae6fd" stroke="{S}" stroke-width="3.5"/>',
            f'<path d="M240,256 Q256,244 272,256" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 817:  # Drizzile: aloof emo lizard + swooping green hair bangs + purple vest + glowing water balloon orb
        s += [
            # Curled chameleon tail with dark purple bands
            f'<path d="M308,354 C384,368 418,314 398,266 C384,234 352,248 358,274" fill="none" stroke="{S}" stroke-width="24" stroke-linecap="round"/>',
            f'<path d="M308,354 C384,368 418,314 398,266 C384,234 352,248 358,274" fill="none" stroke="{c1}" stroke-width="12" stroke-linecap="round"/>',
            # Slender purple-striped legs & green feet
            f'<path d="M214,344 L200,404 L232,408 L244,350 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="206" cy="404" rx="22" ry="12" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<path d="M298,344 L312,404 L280,408 L268,350 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="306" cy="404" rx="22" ry="12" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            # Slim body + dark purple chest-armor vest
            f'<path d="M208,248 C196,294 202,348 228,362 L284,362 C310,348 316,294 304,248 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M214,256 L298,256 L286,336 L256,352 L226,336 Z" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            cel_shadow("M302,256 C312,298 304,344 282,360 L264,360 C288,342 296,300 292,256 Z", 0.18),
            # Left arm holding a translucent glowing water-balloon orb!
            f'<path d="M208,268 C166,268 142,296 150,322 C164,330 184,314 206,292 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<circle cx="146" cy="316" r="14" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="136" cy="278" r="24" fill="#7dd3fc" stroke="{S}" stroke-width="6" opacity="0.92"/>',
            cel_highlight(128, 268, 9, 5, -28, 0.55),
            # Right arm posed casually on hip with green glove
            f'<path d="M304,268 C340,278 348,314 326,332 C312,334 302,318 306,296 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<circle cx="322" cy="326" r="14" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            # Tall swept-back dorsal head-fin crest
            f'<path d="M242,134 C248,80 298,64 330,90 C316,122 294,142 276,150 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Lizard head + dramatic emo swooping green bangs covering left eye!
            f'<path d="M192,188 C190,142 218,124 256,124 C294,124 322,142 320,188 C318,236 292,256 256,256 C220,256 194,236 192,188 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_highlight(236, 144, 22, 9, -18, 0.25),
            # Visible cool half-lidded right eye
            f'<ellipse cx="284" cy="192" rx="16" ry="13" fill="#ffffff" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="284" cy="194" r="8" fill="{eye}"/><circle cx="284" cy="194" r="4" fill="{S}"/>',
            f'<path d="M266,184 L302,188" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
            # Swooping emo lime-green bangs across forehead & left eye
            f'<path d="M202,136 C226,118 286,120 302,146 C272,150 248,186 218,224 C194,202 188,162 202,136 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M240,228 Q260,236 280,224" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 818:  # Inteleon: suave secret-agent chameleon + flared cape-wings + finger-gun Snipe Shot pose + tall crest
        s += [
            # Dramatic gliding wing-cape membrane flaring out behind shoulders!
            f'<path d="M220,228 C144,208 94,256 112,334 C146,356 190,342 224,312 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M292,228 C368,208 418,256 400,334 C366,356 322,342 288,312 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M126,282 L208,274 M386,282 L304,274" stroke="{S}" stroke-width="4.5" opacity="0.45" stroke-linecap="round"/>',
            # Long sleek striped spy-tail sweeping gracefully behind
            f'<path d="M280,352 C346,386 416,374 422,334" fill="none" stroke="{S}" stroke-width="22" stroke-linecap="round"/>',
            f'<path d="M280,352 C346,386 416,374 422,334" fill="none" stroke="{c1}" stroke-width="11" stroke-linecap="round"/>',
            # Tall slender legs in suave stance
            f'<path d="M226,326 L204,414 L232,418 L248,336 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M286,326 L308,414 L280,418 L264,336 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Sleek tapering secret-agent tuxedo torso
            f'<path d="M218,216 L294,216 L286,338 L226,338 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M234,220 L278,220 L270,322 L256,336 L242,322 Z" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            cel_shadow("M290,224 L284,336 L266,336 L278,224 Z", 0.20),
            # Right arm poised on hip + Left arm raised in iconic Snipe Shot finger-gun!
            f'<path d="M294,234 C330,252 332,294 300,312" fill="none" stroke="{S}" stroke-width="20" stroke-linecap="round"/>',
            f'<path d="M294,234 C330,252 332,294 300,312" fill="none" stroke="{c2}" stroke-width="10" stroke-linecap="round"/>',
            f'<path d="M218,236 L146,214" stroke="{S}" stroke-width="20" stroke-linecap="round"/>',
            f'<path d="M218,236 L146,214" stroke="{c2}" stroke-width="10" stroke-linecap="round"/>',
            # Yellow/pink spy glove pointing + glowing Snipe Shot water-glint!
            f'<path d="M150,214 L118,202 L124,224 L152,226 Z" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="104,196 110,204 118,208 110,212 104,220 98,212 90,208 98,204" fill="#38bdf8" stroke="{S}" stroke-width="2.5"/>',
            # Sweeping tall regal spy head-crest
            f'<path d="M242,126 C248,68 308,52 346,84 C324,116 296,136 276,144 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Sleek angular chameleon head
            f'<path d="M204,174 C202,130 226,114 256,114 C286,114 310,130 308,174 C306,210 284,226 256,226 C228,226 206,210 204,174 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M206,150 Q256,120 306,150 L294,166 Q256,146 218,166 Z" fill="{c1}" stroke="{S}" stroke-width="5"/>',
            cel_highlight(238, 134, 20, 8, -20, 0.28),
            *fierce_eyes(230, 282, 174, w=28, h=14, iris=eye, sclera="#ffffff"),
            f'<path d="M238,202 Q256,212 276,198" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 819:  # Skwovet: chubby woodland squirrel + huge billowing S-tail + super-stuffed cream cheeks + buck tooth
        s += [
            # Giant fluffy billowing squirrel tail curving dramatically up behind
            f'<path d="M294,356 C386,372 430,296 410,218 C394,158 334,132 298,172 C276,198 302,248 336,246 '
            f'C360,244 360,294 312,318 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M372,184 C394,218 394,274 358,314" fill="none" stroke="{c3}" stroke-width="12" stroke-linecap="round"/>',
            cel_highlight(360, 174, 22, 12, 32, 0.24),
            # Stubby seated squirrel feet
            f'<ellipse cx="196" cy="390" rx="28" ry="16" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="292" cy="390" rx="28" ry="16" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            # Chubby round squirrel torso + cream belly
            f'<path d="M174,278 C162,326 176,386 244,390 C312,386 326,326 314,278 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="244" cy="340" rx="44" ry="42" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            # Little paws clutching chest
            f'<ellipse cx="204" cy="318" rx="18" ry="13" transform="rotate(24 204 318)" fill="{c1}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="284" cy="318" rx="18" ry="13" transform="rotate(-24 284 318)" fill="{c1}" stroke="{S}" stroke-width="6"/>',
            # Rounded squirrel ears
            f'<ellipse cx="188" cy="148" rx="22" ry="28" transform="rotate(-18 188 148)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="188" cy="150" rx="11" ry="16" transform="rotate(-18 188 150)" fill="{c2}"/>',
            f'<ellipse cx="300" cy="148" rx="22" ry="28" transform="rotate(18 300 148)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="300" cy="150" rx="11" ry="16" transform="rotate(18 300 150)" fill="{c2}"/>',
            # Wide squirrel head + super-stuffed bulging cream cheeks!
            f'<path d="M168,216 C166,162 200,140 244,140 C288,140 322,162 320,216 C336,238 326,282 288,286 '
            f'L200,286 C162,282 152,238 168,216 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_highlight(218, 162, 24, 10, -20, 0.28),
            # Puffy bulging cream cheeks
            f'<ellipse cx="192" cy="252" rx="34" ry="26" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="296" cy="252" rx="34" ry="26" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="244" cy="248" rx="32" ry="24" fill="{c2}"/>',
            *cute_eyes(212, 276, 204, r=14, iris=eye, sclera="#ffffff"),
            f'<ellipse cx="244" cy="228" rx="10" ry="7" fill="{c3}" stroke="{S}" stroke-width="3.5"/>',
            # Cute buck tooth!
            f'<rect x="236" y="244" width="16" height="15" rx="3" fill="#ffffff" stroke="{S}" stroke-width="4"/>',
            f'<path d="M222,244 Q244,256 266,244" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 820:  # Greedent: extra-chonky greedy squirrel king + berry-stuffed mega-tail + colossal cheeks + buck teeth
        s += [
            # Colossal bulbous berry-stashing tail curling dramatically behind
            f'<path d="M296,368 C406,386 448,298 424,198 C404,124 334,94 290,142 C266,174 294,226 332,230 '
            f'C366,232 372,298 318,326 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M350,152 C394,186 408,264 364,322" fill="none" stroke="{c3}" stroke-width="18" stroke-linecap="round"/>',
            # Stashed colorful berries peeking from fluffy tail!
            f'<circle cx="384" cy="182" r="14" fill="#ef4444" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="402" cy="212" r="13" fill="#38bdf8" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="394" cy="242" r="12" fill="#facc15" stroke="{S}" stroke-width="5"/>',
            # Stubby seated feet
            f'<ellipse cx="184" cy="398" rx="34" ry="18" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="294" cy="398" rx="34" ry="18" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            # Extra-round royal chonk body + wide cream belly
            f'<path d="M148,288 C136,348 164,404 240,406 C316,404 344,348 332,288 C320,236 160,236 148,288 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="240" cy="342" rx="64" ry="52" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            cel_shadow("M328,288 C338,342 316,396 240,404 C288,390 316,348 314,290 Z", 0.20),
            # Short chubby arms clutching chest
            f'<path d="M160,296 C136,314 148,348 182,344 C196,342 198,324 182,310 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M320,296 C344,314 332,348 298,344 C284,342 282,324 298,310 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Rounded ears
            f'<ellipse cx="182" cy="142" rx="22" ry="26" transform="rotate(-16 182 142)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="298" cy="142" rx="22" ry="26" transform="rotate(16 298 142)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            # Broad jovial head + gigantic bulging cream cheeks
            f'<path d="M164,202 C164,148 198,130 240,130 C282,130 316,148 316,202 C338,224 332,276 286,282 '
            f'L194,282 C148,276 142,224 164,202 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_highlight(214, 152, 24, 10, -20, 0.26),
            f'<ellipse cx="186" cy="246" rx="40" ry="30" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="294" cy="246" rx="40" ry="30" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="240" cy="244" rx="34" ry="26" fill="{c2}"/>',
            *cute_eyes(206, 274, 192, r=13, iris=eye, sclera="#ffffff"),
            f'<path d="M188,172 Q208,164 222,174 M292,172 Q272,164 258,174" fill="none" stroke="{c3}" stroke-width="6" stroke-linecap="round"/>',
            f'<ellipse cx="240" cy="218" rx="12" ry="8" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<rect x="228" y="236" width="24" height="18" rx="4" fill="#ffffff" stroke="{S}" stroke-width="4.5"/>',
            f'<line x1="240" y1="236" x2="240" y2="254" stroke="{S}" stroke-width="3.5"/>',
        ]
        return s

    if dex == 821:  # Rookidee: feisty plump titmouse-bird + yellow chest + black bandit mask + fierce red eyes + spread wings
        s += [
            # Fanned dark tail feathers
            f'<polygon points="228,348 256,412 284,348" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Spread swept-back royal blue/black wings
            f'<path d="M184,248 C110,214 78,246 98,298 C122,324 162,322 192,298 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M98,266 L156,276 M106,288 L164,292" stroke="{c3}" stroke-width="6" stroke-linecap="round"/>',
            f'<path d="M328,248 C402,214 434,246 414,298 C390,324 350,322 320,298 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M414,266 L356,276 M406,288 L348,292" stroke="{c3}" stroke-width="6" stroke-linecap="round"/>',
            # Little gripping talons
            f'<path d="M214,368 L200,406 M214,368 L216,408 M214,368 L228,402" stroke="{S}" stroke-width="7" stroke-linecap="round"/>',
            f'<path d="M298,368 L312,406 M298,368 L296,408 M298,368 L284,402" stroke="{S}" stroke-width="7" stroke-linecap="round"/>',
            # Plump round bird body + bright canary-yellow belly
            f'<path d="M174,254 C166,184 202,140 256,140 C310,140 346,184 338,254 C332,334 298,376 256,376 C214,376 180,334 174,254 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M190,268 C192,328 216,368 256,370 C296,368 320,328 322,268 C294,254 218,254 190,268 Z" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            cel_shadow("M332,228 C338,304 308,366 256,374 C296,356 320,308 322,232 Z", 0.18),
            # Feisty backward-swept head crest
            f'<path d="M226,144 L206,96 L248,124 L268,90 L282,128 L312,102 L292,148 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            cel_highlight(232, 166, 26, 12, -20, 0.28),
            # Iconic jet-black eye mask with crisp white flaring brows!
            f'<path d="M180,204 Q256,178 332,204 L322,248 Q256,262 190,248 Z" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M188,196 L238,208 M324,196 L274,208" stroke="#f8fafc" stroke-width="8" stroke-linecap="round"/>',
            *fierce_eyes(222, 290, 224, w=28, h=16, iris=eye, sclera="#fef08a"),
            # Sharp hooked beak
            f'<polygon points="256,226 238,248 256,272 274,248" fill="#cbd5e1" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 822:  # Corvisquire: agile raven-squire + swept sapphire/black wings + silver chest plate + proud crest
        s += [
            # Long forked raven tail feathers
            f'<polygon points="222,340 206,418 256,392 306,418 290,340" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Dramatic swept-back pointed wings
            f'<path d="M196,242 C122,196 76,226 94,296 C114,334 162,334 198,298 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M96,264 L172,276 M108,292 L176,294" stroke="{c2}" stroke-width="7" stroke-linecap="round"/>',
            f'<path d="M316,242 C390,196 436,226 418,296 C398,334 350,334 314,298 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M416,264 L340,276 M404,292 L336,294" stroke="{c2}" stroke-width="7" stroke-linecap="round"/>',
            # Sharp gripping talons
            f'<path d="M222,362 L208,408 M222,362 L226,412 M290,362 L304,408 M290,362 L286,412" stroke="{S}" stroke-width="8" stroke-linecap="round"/>',
            # Sleek athletic bird torso + dark chest + silver chest-band
            f'<path d="M194,234 C182,286 196,356 256,374 C316,356 330,286 318,234 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M204,264 Q256,296 308,264 L302,306 Q256,334 210,306 Z" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            cel_shadow("M312,242 C324,296 308,354 256,370 C292,348 308,298 304,242 Z", 0.20),
            # Sleek raven head + sweeping black knight-squire crest
            f'<path d="M220,136 L192,84 L244,114 L268,78 L286,118 L322,88 L296,144 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M198,188 C196,140 222,122 256,122 C290,122 316,140 314,188 C312,232 288,248 256,248 C224,248 200,232 198,188 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M202,166 Q256,144 310,166 L304,208 Q256,220 208,208 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            cel_highlight(232, 142, 22, 9, -20, 0.26),
            *fierce_eyes(226, 286, 184, w=28, h=15, iris=eye, sclera="#fef08a"),
            # Hooked metallic squire beak
            f'<polygon points="256,192 234,216 256,248 278,216" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<line x1="240" y1="218" x2="272" y2="218" stroke="{S}" stroke-width="4"/>',
        ]
        return s

    if dex == 823:  # Corviknight: majestic armored gothic raven-knight + massive steel blade-wings + knight helm + crimson eyes
        s += [
            # Armored layered tail-fan
            f'<polygon points="214,344 188,426 256,400 324,426 298,344" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Massive spreading steel-plated blade-wings!
            f'<path d="M196,226 C112,146 58,182 68,266 C76,326 132,356 196,312 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M84,218 L178,248 M74,258 L178,274 M94,298 L184,296" stroke="{c2}" stroke-width="10" stroke-linecap="round"/>',
            f'<path d="M84,218 L178,248 M74,258 L178,274" stroke="#ffffff" stroke-width="3" opacity="0.28" stroke-linecap="round"/>',
            f'<path d="M316,226 C400,146 454,182 444,266 C436,326 380,356 316,312 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M428,218 L334,248 M438,258 L334,274 M418,298 L328,296" stroke="{c2}" stroke-width="10" stroke-linecap="round"/>',
            f'<path d="M428,218 L334,248 M438,258 L334,274" stroke="#ffffff" stroke-width="3" opacity="0.28" stroke-linecap="round"/>',
            # Heavy steel talons
            f'<path d="M214,368 L194,414 M214,368 L216,420 M214,368 L234,410" stroke="{S}" stroke-width="9" stroke-linecap="round"/>',
            f'<path d="M298,368 L318,414 M298,368 L296,420 M298,368 L278,410" stroke="{S}" stroke-width="9" stroke-linecap="round"/>',
            # Broad gothic steel breastplate
            f'<path d="M186,224 L326,224 L310,364 L256,388 L202,364 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M204,244 L308,244 L294,344 L256,364 L218,344 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M212,282 Q256,304 300,282 M220,318 Q256,336 292,318" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
            cel_highlight(232, 266, 26, 10, -18, 0.25),
            # Dramatic V-horned raven-knight helm!
            f'<path d="M222,126 L176,66 L246,104 L256,74 L266,104 L336,66 L290,126 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M196,174 C194,126 220,108 256,108 C292,108 318,126 316,174 C314,218 288,236 256,236 C224,236 198,218 196,174 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_highlight(232, 130, 24, 9, -20, 0.30),
            # Piercing glowing crimson knight eyes + hooked armored steel beak
            *fierce_eyes(224, 288, 174, w=32, h=15, iris=c3, sclera=eye),
            f'<polygon points="256,182 232,208 256,246 280,208" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<line x1="238" y1="210" x2="274" y2="210" stroke="{S}" stroke-width="4.5"/>',
        ]
        return s

    if dex == 824:  # Blipbug: quirky nerdy caterpillar + segmented curved larva body + yellow spectacle-rims + antennae
        s += [
            # Curved segmented larva tail/lower body
            f'<path d="M286,334 C354,358 398,324 388,284 C378,252 342,262 332,292 C322,306 306,312 288,312 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M326,336 Q356,332 372,306" fill="none" stroke="{c2}" stroke-width="9" stroke-linecap="round"/>',
            # Tiny stubby larva legs
            f'<ellipse cx="206" cy="378" rx="16" ry="12" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="256" cy="386" rx="16" ry="12" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="306" cy="378" rx="16" ry="12" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            # Plump segmented upright caterpillar torso with bright orange belly armor
            f'<path d="M188,266 C174,316 188,376 256,380 C324,376 338,316 324,266 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M204,296 Q256,318 308,296 L304,332 Q256,352 208,332 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M214,344 Q256,364 298,344" fill="none" stroke="{c3}" stroke-width="7" stroke-linecap="round"/>',
            cel_shadow("M318,274 C330,322 316,368 256,378 C294,364 312,324 308,276 Z", 0.18),
            # Twin expressive sensor-antennae
            f'<path d="M234,136 C214,92 184,82 174,98" fill="none" stroke="{S}" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M234,136 C214,92 184,82 174,98" fill="none" stroke="{c3}" stroke-width="7" stroke-linecap="round"/>',
            f'<path d="M278,136 C298,92 328,82 338,98" fill="none" stroke="{S}" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M278,136 C298,92 328,82 338,98" fill="none" stroke="{c3}" stroke-width="7" stroke-linecap="round"/>',
            # Large round nerdy larva head
            f'<path d="M180,206 C178,150 212,126 256,126 C300,126 334,150 332,206 C330,256 298,280 256,280 C214,280 182,256 180,206 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_highlight(224, 152, 26, 11, -20, 0.28),
            # Iconic yellow horn-rimmed spectacle markings framing giant curious eyes!
            f'<circle cx="218" cy="206" r="28" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="294" cy="206" r="28" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<line x1="246" y1="204" x2="266" y2="204" stroke="{S}" stroke-width="6"/>',
            *cute_eyes(218, 294, 206, r=16, iris=eye, sclera="#ffffff"),
            f'<path d="M238,248 Q256,262 274,248" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 825:  # Dottler: faceted geometric radome-pupa + glowing diamond sensor-lights + peeking blue inner face
        s += [
            # Stubby little insect feet peeking beneath the heavy shell
            f'<ellipse cx="186" cy="378" rx="22" ry="14" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="326" cy="378" rx="22" ry="14" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="256" cy="388" rx="24" ry="13" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            # Iconic faceted geometric dome-shell silhouette (radome / geodesic tent)
            f'<polygon points="256,94 366,158 402,286 356,374 156,374 110,286 146,158" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Crisp geodesic facet-lines dividing the radome shell
            f'<path d="M256,94 L256,214 M146,158 L256,214 L366,158 M110,286 L204,242 M402,286 L308,242" '
            f'fill="none" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            cel_shadow("M366,158 L402,286 L356,374 L286,374 L334,274 L318,184 Z", 0.20),
            cel_highlight(204, 152, 34, 14, -28, 0.28),
            # Glowing yellow/cyan diamond sensor-lights across the geometric facets!
            f'<polygon points="256,122 272,144 256,166 240,144" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<polygon points="164,202 184,218 164,234 144,218" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<polygon points="348,202 368,218 348,234 328,218" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<polygon points="154,302 174,316 154,330 134,316" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<polygon points="358,302 378,316 358,330 338,316" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            # Recessed dark arch window in front revealing Dottler's inner blue head & glowing eyes!
            f'<path d="M196,266 C196,222 316,222 316,266 L316,356 Q256,368 196,356 Z" fill="#0f172a" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="306" rx="44" ry="38" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            # Intense glowing radar-eyes peering from inside the radome
            f'<ellipse cx="234" cy="296" rx="13" ry="15" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            f'<ellipse cx="278" cy="296" rx="13" ry="15" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="234" cy="296" r="5" fill="{S}"/><circle cx="278" cy="296" r="5" fill="{S}"/>',
            f'<circle cx="230" cy="291" r="3" fill="#ffffff"/><circle cx="274" cy="291" r="3" fill="#ffffff"/>',
        ]
        return s

    if dex == 826:  # Orbeetle: sci-fi psychic ladybug-UFO mastermind + giant spotted dome + glowing wing-flares + alien visor
        s += [
            # Glowing translucent psychic energy wings flaring from behind dome
            f'<path d="M178,248 C102,216 74,258 96,304 C122,326 160,310 192,286 Z" fill="{eye}" opacity="0.72" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M334,248 C410,216 438,258 416,304 C390,326 352,310 320,286 Z" fill="{eye}" opacity="0.72" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Massive iconic UFO ladybug dome-shell crowning Orbeetle!
            f'<path d="M108,214 C108,108 176,78 256,78 C336,78 404,108 404,214 C404,256 350,278 256,278 C162,278 108,256 108,214 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Metallic rim + central seam line on dome
            f'<path d="M112,220 Q256,252 400,220" fill="none" stroke="{c2}" stroke-width="14" stroke-linecap="round"/>',
            f'<line x1="256" y1="80" x2="256" y2="234" stroke="{S}" stroke-width="6"/>',
            cel_highlight(196, 126, 44, 18, -22, 0.30),
            cel_shadow("M392,164 C404,214 368,268 256,276 C324,264 374,226 382,168 Z", 0.20),
            # Iconic psychic sensor spots across the UFO shell!
            f'<circle cx="176" cy="166" r="22" fill="{c2}" stroke="{S}" stroke-width="5"/><circle cx="176" cy="166" r="10" fill="{c3}"/>',
            f'<circle cx="336" cy="166" r="22" fill="{c2}" stroke="{S}" stroke-width="5"/><circle cx="336" cy="166" r="10" fill="{c3}"/>',
            f'<circle cx="218" cy="122" r="16" fill="{c2}" stroke="{S}" stroke-width="4.5"/><circle cx="218" cy="122" r="7" fill="{c3}"/>',
            f'<circle cx="294" cy="122" r="16" fill="{c2}" stroke="{S}" stroke-width="4.5"/><circle cx="294" cy="122" r="7" fill="{c3}"/>',
            # Hovering slender alien bug-mastermind torso + four posed limbs
            f'<path d="M216,272 L296,272 L280,382 L256,406 L232,382 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M222,306 L168,334 L182,354 L228,332 M290,306 L344,334 L330,354 L284,332" '
            f'fill="none" stroke="{S}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M222,306 L168,334 L182,354 L228,332 M290,306 L344,334 L330,354 L284,332" '
            f'fill="none" stroke="{c1}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>',
            # Alien-visor head peeking cleanly beneath the UFO brim
            f'<path d="M204,264 C204,228 308,228 308,264 C308,302 284,322 256,322 C228,322 204,302 204,264 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            *fierce_eyes(228, 284, 274, w=28, h=16, iris=eye, sclera=c3),
            f'<path d="M236,348 Q256,360 276,348" fill="none" stroke="{c3}" stroke-width="6" stroke-linecap="round"/>',
        ]
        return s

    if dex == 827:  # Nickit: sly bandit-fox + huge broom-like sweeping tail + black domino mask & boots + green eyes
        s += [
            # Huge iconic sweeping broom-tail curling up high behind!
            f'<path d="M294,358 C384,368 430,294 412,216 C398,158 348,136 318,176 C300,202 324,242 350,248 '
            f'C366,252 358,306 306,326 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M318,176 C336,144 378,144 404,186 C384,202 354,206 322,196 Z" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            # Slender seated fox legs with jet-black bandit boots
            f'<path d="M204,336 L192,406 L224,408 L234,344 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M282,336 L294,406 L262,408 L252,344 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Agile fox torso + fluffy cream chest
            f'<path d="M188,266 C176,308 188,358 244,362 C300,358 312,308 300,266 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M214,274 L274,274 L264,342 L244,356 L224,342 Z" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            cel_shadow("M296,274 C306,314 296,352 244,360 C278,348 292,314 288,274 Z", 0.18),
            # Large alert pointed fox ears with dark inner-lining
            f'<polygon points="184,184 156,96 226,146" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="186,168 170,116 212,148" fill="{c3}"/>',
            f'<polygon points="304,184 332,96 262,146" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="302,168 318,116 276,148" fill="{c3}"/>',
            # Sharp sly fox head + cream lower cheeks
            f'<path d="M174,204 C174,154 204,136 244,136 C284,136 314,154 314,204 C314,244 284,274 244,278 C204,274 174,244 174,204 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M178,220 Q212,216 244,236 Q276,216 310,220 C306,254 278,274 244,278 C210,274 182,254 178,220 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            cel_highlight(222, 154, 22, 9, -20, 0.28),
            # Iconic black bandit domino-mask across eyes!
            f'<path d="M180,192 Q244,174 308,192 L302,224 Q244,234 186,224 Z" fill="{c3}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            *fierce_eyes(214, 274, 206, w=28, h=15, iris=eye, sclera="#ffffff"),
            f'<polygon points="244,244 236,234 252,234" fill="{c3}" stroke="{S}" stroke-width="3" stroke-linejoin="round"/>',
            f'<path d="M226,254 Q244,266 262,254" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 828:  # Thievul: dashing gentleman-thief fox + huge plume tail + domino mask + curling handlebar mustache!
        s += [
            # Massive billowing plume tail curving up proudly behind
            f'<path d="M290,360 C392,374 440,294 420,198 C404,134 348,112 316,158 C298,188 324,234 352,244 '
            f'C370,252 362,308 308,328 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M316,158 C336,122 384,124 410,174 C386,192 352,196 320,184 Z" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            # Tall slender black thief-boots
            f'<path d="M204,332 L188,412 L222,416 L234,342 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M280,332 L296,412 L262,416 L250,342 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Sleek gentleman-fox body + ruffled cream chest jabot
            f'<path d="M192,250 C180,296 192,354 242,360 C292,354 304,296 292,250 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M214,254 L270,254 L264,332 L242,352 L220,332 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Tall sharp fox ears
            f'<polygon points="188,166 156,74 228,132" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="190,152 172,96 216,134" fill="{c3}"/>',
            f'<polygon points="296,166 328,74 256,132" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="294,152 312,96 268,134" fill="{c3}"/>',
            # Sleek angular fox head
            f'<path d="M178,192 C178,142 206,124 242,124 C278,124 306,142 306,192 C306,232 278,262 242,268 C206,262 178,232 178,192 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_highlight(220, 144, 20, 8, -20, 0.26),
            # Sleek black domino-mask across eyes
            f'<path d="M182,178 Q242,160 302,178 L296,210 Q242,220 188,210 Z" fill="{c3}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            *fierce_eyes(214, 270, 192, w=28, h=14, iris=eye, sclera="#ffffff"),
            # Iconic curling gentleman-thief black handlebar mustache!
            f'<path d="M242,232 C222,222 192,248 162,234 C174,264 218,264 242,246 C266,264 310,264 322,234 C292,248 262,222 242,232 Z" '
            f'fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="242,234 234,224 250,224" fill="{c3}" stroke="{S}" stroke-width="3" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 829:  # Gossifleur: radiant dancing blossom sprite + huge layered flower bonnet + twirling leaf skirt
        s += [
            # Lush layered green dancing leaf-skirt & graceful stem
            f'<path d="M256,314 L256,412" stroke="{S}" stroke-width="18" stroke-linecap="round"/>',
            f'<path d="M256,314 L256,412" stroke="{c2}" stroke-width="9" stroke-linecap="round"/>',
            f'<path d="M256,304 C202,308 162,346 184,376 C214,386 244,366 256,338 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M256,304 C310,308 350,346 328,376 C298,386 268,366 256,338 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M256,314 C232,348 232,388 256,404 C280,388 280,348 256,314 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Graceful leaf arms reaching out in a twirl
            f'<path d="M214,292 C164,274 134,292 146,316 C166,326 196,316 218,306 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M298,292 C348,274 378,292 366,316 C346,326 316,316 294,306 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Giant radiant flower-petal crown framing the head!
            f'<path d="M256,74 C294,74 314,116 292,158 C338,136 382,164 374,206 C366,244 326,254 294,242 '
            f'C314,276 286,304 256,288 C226,304 198,276 218,242 C186,254 146,244 138,206 C130,164 174,136 220,158 '
            f'C198,116 218,74 256,74 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_highlight(218, 124, 28, 14, -24, 0.30),
            # Inner vivid red/purple blossom collar framing the sweet face
            f'<path d="M188,184 C194,142 224,132 256,144 C288,132 318,142 324,184 C326,232 296,262 256,262 C216,262 186,232 188,184 Z" '
            f'fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Sweet tiny green/cream face inside the blossom
            f'<ellipse cx="256" cy="218" rx="46" ry="38" fill="#fef3c7" stroke="{S}" stroke-width="6"/>',
            *cute_eyes(236, 276, 214, r=11, iris=eye, sclera="#ffffff", blush="#f472b6"),
            f'<path d="M244,234 Q256,244 268,234" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 830:  # Eldegoss: regal floating dandelion cotton-sage + giant seed-speckled puff dome + green calyx gown
        s += [
            # Elegant layered green leaf-calyx dress & delicate floating stem
            f'<path d="M256,336 C214,352 184,386 206,404 C228,410 246,392 256,372 C266,392 284,410 306,404 C328,386 298,352 256,336 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M190,308 C154,322 146,356 174,368 C196,370 218,352 232,332 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M322,308 C358,322 366,356 338,368 C316,370 294,352 280,332 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Enormous billowing fluffy white/gold cotton-puff cloud dome!
            f'<path d="M114,224 C92,174 120,110 174,98 C202,64 310,64 338,98 C392,110 420,174 398,224 '
            f'C408,274 366,314 314,308 L198,308 C146,314 104,274 114,224 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_highlight(194, 128, 44, 22, -20, 0.42),
            cel_shadow("M388,184 C406,244 372,304 256,310 C326,296 374,254 380,192 Z", 0.16),
            # Soft cotton puff contours & glowing golden pollen-seeds embedded in the fluff!
            f'<path d="M156,168 Q204,142 256,162 Q308,142 356,168" fill="none" stroke="{S}" stroke-width="4.5" opacity="0.24" stroke-linecap="round"/>',
            f'<circle cx="176" cy="146" r="11" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="256" cy="112" r="12" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="336" cy="146" r="11" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="152" cy="218" r="10" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="360" cy="218" r="10" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            # Leafy green collar framing the serene face tucked beneath the giant cotton puff
            f'<path d="M196,292 Q256,266 316,292 L302,344 Q256,368 210,344 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="306" rx="44" ry="34" fill="#fef3c7" stroke="{S}" stroke-width="6"/>',
            *cute_eyes(236, 276, 302, r=10, iris=eye, sclera="#ffffff", blush="#f472b6"),
            f'<path d="M244,322 Q256,332 268,322" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 833:  # Chewtle: goofy big-headed snapping turtle + small bumpy shell + huge curved yellow beak + head-horn
        s += [
            # Little wagging cyan turtle tail
            f'<polygon points="338,348 386,334 358,366" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Compact bumpy olive-green back-shell behind big head
            f'<path d="M254,264 C324,254 374,296 364,352 L248,366 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M286,278 L314,304 L296,342 M324,284 L352,318" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
            # Stubby turtle legs & webbed feet
            f'<path d="M188,354 L178,402 L218,404 L224,358 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M286,354 L280,402 L320,404 L322,358 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Compact turtle belly
            f'<ellipse cx="258" cy="348" rx="72" ry="34" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            # Comically HUGE blocky cyan snapping-turtle head!
            f'<path d="M130,224 C126,154 166,126 226,128 C286,130 318,166 312,232 C308,288 268,314 218,312 C164,310 134,282 130,224 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Iconic blocky rocky yellow/gray head-horn on crown!
            f'<polygon points="196,134 218,78 254,96 250,136" fill="#94a3b8" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            cel_highlight(178, 162, 28, 12, -22, 0.30),
            cel_shadow("M306,204 C312,262 278,306 218,310 C258,296 290,262 296,208 Z", 0.18),
            # Massive overhanging curved yellow snapping beak + single cute buck fang!
            f'<path d="M126,246 C144,218 228,220 264,250 C256,294 218,314 174,312 C138,310 118,282 126,246 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M132,272 Q192,292 254,268" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
            f'<polygon points="168,278 180,300 192,282" fill="#ffffff" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            # Wide expressive eyes
            *cute_eyes(172, 248, 202, r=16, iris=eye, sclera="#ffffff"),
            f'<path d="M150,180 L194,186 M270,180 L226,186" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
        ]
        return s

    if dex == 834:  # Drednaw: heavy armored alligator-snapping turtle + jagged boulder shell + fiery orange crest + crushing jaw
        s += [
            # Spiked heavy tail behind
            f'<polygon points="346,336 420,322 374,368" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Massive jagged stony boulder-shell with spiked orange rim!
            f'<path d="M168,266 L204,174 L268,144 L334,172 L386,246 L382,336 L176,344 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M204,174 L268,224 L334,172 M268,144 L268,224 L360,264 M268,224 L214,292" '
            f'fill="none" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            cel_shadow("M334,172 L386,246 L382,336 L296,338 L342,256 Z", 0.22),
            # Spiky orange-rock collar/rim along shell edge
            f'<polygon points="184,322 222,306 264,326 312,306 368,324 374,352 180,354" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Heavy armored pillar legs with sharp white claws
            f'<path d="M164,334 L152,404 L216,408 L224,344 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="154,404 142,418 170,414" fill="#f8fafc" stroke="{S}" stroke-width="4"/>',
            f'<polygon points="184,406 184,422 204,412" fill="#f8fafc" stroke="{S}" stroke-width="4"/>',
            f'<path d="M304,334 L298,404 L362,408 L366,344 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="300,404 290,418 318,414" fill="#f8fafc" stroke="{S}" stroke-width="4"/>',
            f'<polygon points="334,406 336,422 356,412" fill="#f8fafc" stroke="{S}" stroke-width="4"/>',
            # Armored extending neck + fiery orange serrated head-horn crest!
            f'<path d="M188,266 L156,220 L214,204 L238,266 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="134,176 168,108 198,144 232,126 218,184" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Fierce armored snapper head + crushing overhanging rocky cream beak
            f'<path d="M98,214 C104,166 154,156 212,174 C236,192 238,242 206,274 C168,296 108,284 98,214 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_highlight(150, 184, 22, 9, -18, 0.25),
            f'<path d="M94,234 C128,224 198,236 218,262 C202,298 142,306 102,282 Z" fill="#fef3c7" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M104,256 L132,272 L152,256 L176,274 L204,258" fill="none" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Menacing fierce eye
            f'<polygon points="132,196 176,204 166,224 134,218" fill="#ffffff" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<circle cx="154" cy="210" r="7" fill="{eye}"/><circle cx="154" cy="210" r="3.5" fill="{S}"/>',
        ]
        return s

    if dex == 835:  # Yamper: bouncy corgi loaf + giant ears + spiky electric ruff + iconic heart-shaped rump & lightning tail
        s += [
            # Wagging zig-zag electric lightning-bolt tail!
            f'<polygon points="348,294 388,256 376,282 418,248 394,304 366,296 348,324" '
            f'fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Stubby corgi legs
            f'<path d="M188,348 L182,398 L216,400 L220,354 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M294,348 L292,398 L326,400 L328,354 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Loaf-shaped plump corgi body with brown saddle & white belly
            f'<path d="M162,274 C158,234 210,224 282,226 C348,228 378,266 372,318 C366,364 316,374 256,372 C194,370 166,342 162,274 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Cinnamon-brown corgi back-saddle + white chest/belly
            f'<path d="M226,226 C276,222 332,234 352,268 C324,294 268,298 228,278 Z" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M168,312 Q256,336 346,326 C336,362 296,372 256,370 C206,368 176,348 168,312 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            # Iconic heart-shaped patch on Yamper's rump!
            f'<path d="M336,288 C336,274 352,270 356,282 C360,270 374,274 374,288 C374,302 356,314 356,314 C356,314 336,302 336,288 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            # Spiky yellow electric neck-ruff!
            f'<polygon points="146,274 166,244 196,262 224,244 250,268 232,304 192,298 164,310" '
            f'fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Giant triangular upright corgi ears
            f'<polygon points="154,192 114,96 196,144" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="156,174 132,118 184,148" fill="{c1}"/>',
            f'<polygon points="244,186 286,96 208,144" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="242,170 268,118 220,148" fill="{c1}"/>',
            # Cheerful corgi head + white muzzle + happy panting tongue!
            f'<path d="M134,206 C134,154 164,136 202,136 C240,136 270,154 270,206 C270,252 240,276 202,276 C164,276 134,252 134,206 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="202" cy="240" rx="44" ry="26" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            cel_highlight(178, 158, 22, 10, -20, 0.30),
            *cute_eyes(172, 232, 198, r=14, iris=eye, sclera="#ffffff"),
            f'<ellipse cx="202" cy="224" rx="10" ry="7" fill="{S}"/>',
            f'<path d="M182,240 Q202,256 222,240" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
            f'<path d="M192,246 C192,268 212,268 212,246 Z" fill="#f472b6" stroke="{S}" stroke-width="4"/>',
        ]
        return s

    if dex == 836:  # Boltund: sleek electric greyhound + black coat saddle + neon-green lightning markings + whip tail
        s += [
            # Long crackling whip-tail sweeping high behind
            f'<path d="M342,292 C398,284 426,232 406,184 L424,162" fill="none" stroke="{S}" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M342,292 C398,284 426,232 406,184 L424,162" fill="none" stroke="{c1}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<polygon points="416,150 434,162 414,174 426,188 402,172" fill="{c3}" stroke="{S}" stroke-width="3.5" stroke-linejoin="round"/>',
            # Tall athletic greyhound legs in sprint stance
            f'<path d="M196,314 L164,412 L192,416 L222,324 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M312,314 L344,412 L316,416 L288,324 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M232,324 L216,406 L240,408 L252,332 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Aerodynamic arched hound torso + black coat + white chest + neon-green lightning stripe!
            f'<path d="M168,266 C168,224 224,218 296,230 C348,238 368,274 354,316 C336,348 278,342 232,340 C184,338 168,312 168,266 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M214,226 C272,222 332,238 352,278 C318,296 266,296 226,274 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="242,256 292,246 278,266 324,258 270,282 284,264" fill="{c3}" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            f'<path d="M174,284 C174,322 196,342 224,340 L226,296 Z" fill="#f8fafc" stroke="{S}" stroke-width="5"/>',
            # Tall pointed black hound ears
            f'<polygon points="158,176 132,82 196,136" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="222,170 256,82 192,136" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Sleek noble greyhound head + black eye-mask + pointed muzzle
            f'<path d="M136,192 C140,144 172,128 206,134 C236,140 248,172 240,214 C230,248 192,262 152,248 C122,238 118,212 136,192 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M152,162 Q196,148 232,172 L226,204 Q190,212 148,198 Z" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            cel_highlight(182, 148, 20, 8, -18, 0.28),
            *fierce_eyes(166, 212, 184, w=24, h=14, iris=eye, sclera="#ffffff"),
            f'<ellipse cx="134" cy="222" rx="9" ry="7" fill="{S}"/>',
            f'<path d="M142,238 Q168,248 192,234" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 837:  # Rolycoly: rugged faceted coal-boulder unicycle + carved stone wheel + single glowing red cyclops eye!
        s += [
            # Carved stone unicycle wheel rolling cleanly beneath!
            f'<circle cx="256" cy="364" r="52" fill="{c3}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="364" r="28" fill="{c1}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="256" cy="364" r="10" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            f'<path d="M256,314 L256,336 M256,392 L256,414 M206,364 L228,364 M284,364 L306,364" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
            # Jagged multi-faceted angular coal-boulder main body (NOT a circle!)
            f'<polygon points="154,328 118,260 144,174 206,112 276,94 348,134 394,214 382,306 330,352 192,352" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Crisp angular rock-crystal facet lines & cel-shading planes
            f'<polygon points="206,112 276,94 294,158 214,168" fill="#ffffff" opacity="0.14"/>',
            f'<polygon points="348,134 394,214 382,306 330,352 316,256 322,172" fill="#000000" opacity="0.24"/>',
            f'<path d="M144,174 L214,168 L294,158 L348,134 M118,260 L182,248 M394,214 L322,226" '
            f'fill="none" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            cel_highlight(196, 152, 26, 12, -26, 0.24),
            # Deep recessed angular eye-socket framing Rolycoly's iconic glowing red cyclops eye!
            f'<polygon points="184,224 256,192 328,224 316,294 256,316 196,294" fill="#0f172a" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="254" rx="46" ry="38" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="256" cy="254" rx="26" ry="22" fill="{eye}"/>',
            f'<circle cx="256" cy="254" r="10" fill="#fef08a"/>',
            f'<circle cx="238" cy="238" r="7" fill="#ffffff" opacity="0.85"/>',
            # Craggy rocky brow jutting fiercely over the glowing eye
            f'<polygon points="172,216 256,184 340,216 320,236 256,214 192,236" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 838:  # Carkol: chugging coal-minecart monster + blazing glowing coal-pile on back + stone wheels + glaring yellow eyes
        s += [
            # Blazing mound of jagged incandescent glowing coals piled high on top!
            f'<polygon points="148,224 176,144 222,164 256,104 300,154 344,132 372,224" '
            f'fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="196,204 232,138 264,166 298,136 328,204" fill="{c3}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<polygon points="228,192 256,142 284,192" fill="{eye}" opacity="0.88"/>',
            # Floating hot ember sparks
            f'<circle cx="192" cy="112" r="8" fill="{c2}" stroke="{S}" stroke-width="3"/>',
            f'<circle cx="326" cy="102" r="7" fill="{eye}" stroke="{S}" stroke-width="3"/>',
            # Twin heavy rotating stone minecart wheels
            f'<circle cx="176" cy="378" r="40" fill="#1e293b" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="176" cy="378" r="18" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="336" cy="378" r="40" fill="#1e293b" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="336" cy="378" r="18" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            # Heavy armored jagged coal-minecart hull!
            f'<polygon points="112,222 400,222 374,358 138,358" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="112,222 152,200 360,200 400,222 388,248 124,248" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            cel_shadow("M356,222 L400,222 L374,358 L314,358 Z", 0.22),
            cel_highlight(176, 236, 36, 10, -8, 0.22),
            # Riveted rocky hull ribs
            f'<path d="M188,248 L194,354 M324,248 L318,354" stroke="{S}" stroke-width="6" opacity="0.55"/>',
            # Dark furnace visor-slot with fierce glowing yellow eyes & jagged coal-grill mouth!
            f'<polygon points="168,266 344,266 332,324 180,324" fill="#0f172a" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            *fierce_eyes(218, 294, 292, w=34, h=18, iris=c3, sclera=eye),
            f'<path d="M196,342 L220,334 L244,344 L268,334 L292,344 L316,336" fill="none" stroke="{c2}" stroke-width="6" stroke-linecap="round"/>',
        ]
        return s

    if dex == 839:  # Coalossal: towering volcanic coal-titan kaiju + blazing coal-mountain back + molten chest furnace + glowing eyes
        s += [
            # Massive jagged mountain of blazing volcanic coals towering over shoulders!
            f'<polygon points="134,204 166,104 218,136 256,70 302,130 352,98 380,204" '
            f'fill="{c3}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="178,196 218,116 256,144 298,112 336,196" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="222,174 256,108 290,174" fill="{eye}" opacity="0.88"/>',
            # Hulking heavy obsidian legs
            f'<path d="M168,342 L152,418 L224,422 L234,352 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M344,342 L360,418 L288,422 L278,352 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Enormous boulder-armored kaiju torso
            f'<polygon points="146,204 366,204 344,364 168,364" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_shadow("M314,204 L366,204 L344,364 L288,364 Z", 0.24),
            # Glowing molten magma furnace cracks blazing across chest!
            f'<polygon points="204,264 256,246 308,264 294,334 256,348 218,334" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M214,284 L256,298 L298,284 M222,314 L256,326 L290,314" fill="none" stroke="{eye}" stroke-width="7" stroke-linecap="round"/>',
            # Massive hulking rocky arms with molten knuckle cracks
            f'<path d="M150,224 C98,236 82,298 106,350 C128,368 164,356 172,318 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M110,296 L146,312" stroke="{c2}" stroke-width="8" stroke-linecap="round"/>',
            f'<path d="M362,224 C414,236 430,298 406,350 C384,368 348,356 340,318 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M402,296 L366,312" stroke="{c2}" stroke-width="8" stroke-linecap="round"/>',
            # Craggy horned kaiju head + blazing eyes & jagged molten jaw
            f'<polygon points="196,176 226,144 286,144 316,176 306,242 256,258 206,242" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_highlight(234, 162, 22, 8, -16, 0.22),
            *fierce_eyes(228, 284, 198, w=30, h=15, iris=c2, sclera=eye),
            f'<polygon points="222,224 240,236 256,226 272,236 290,224 282,246 230,246" fill="{c3}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 840:  # Applin: adorable wyrm peeking out of a shiny sculpted apple + curved leaf + twin eye-stalks + curled tail
        s += [
            # Cute curved green wyrm-tail poking playfully out of the bottom right of the apple!
            f'<path d="M342,326 C388,332 414,296 394,264 C378,248 358,268 364,292 C356,302 346,306 336,308 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M384,274 L394,284" stroke="{c3}" stroke-width="5" stroke-linecap="round"/>',
            # Curved brown apple stem + fresh green leaf at top
            f'<path d="M256,162 C254,124 274,98 294,94" fill="none" stroke="{S}" stroke-width="18" stroke-linecap="round"/>',
            f'<path d="M256,162 C254,124 274,98 294,94" fill="none" stroke="#78350f" stroke-width="9" stroke-linecap="round"/>',
            f'<path d="M276,114 C312,92 356,108 354,142 C324,158 288,148 276,114 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M286,120 Q316,122 342,136" fill="none" stroke="{S}" stroke-width="4" opacity="0.45" stroke-linecap="round"/>',
            # Twin adorable wyrm eye-stalks peeking out from top of the apple!
            f'<path d="M214,174 C198,132 184,116 196,104 C210,94 228,118 234,166 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M244,168 C236,124 232,102 248,96 C264,94 266,122 262,166 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            *dot_eyes(202, 248, 114, r=8.5, color=eye),
            # Iconic sculpted glossy whole apple silhouette (classic double-lobed apple curve!)
            f'<path d="M256,178 C214,152 142,174 134,254 C126,334 176,406 232,402 C246,400 252,392 256,392 '
            f'C260,392 266,400 280,402 C336,406 386,334 378,254 C370,174 298,152 256,178 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Crisp apple specular gloss & ambient shadow
            cel_highlight(186, 224, 24, 42, 18, 0.36),
            cel_highlight(172, 276, 10, 14, 12, 0.28),
            cel_shadow("M368,224 C384,306 344,394 268,398 C316,382 354,322 358,232 Z", 0.20),
            # Top dimple crease & cute rosy cheek-blush hint on apple skin
            f'<path d="M222,184 Q256,204 290,184" fill="none" stroke="{S}" stroke-width="5.5" opacity="0.45" stroke-linecap="round"/>',
            f'<ellipse cx="212" cy="304" rx="14" ry="8" fill="#ffffff" opacity="0.16"/>',
        ]
        return s

    if dex == 841:  # Flapple: dynamic swooping apple-peel wyvern + twin curved apple-skin wings + apple-cap helmet + green wyrm body
        s += [
            # Apple-peel tail fin curling behind
            f'<path d="M256,342 C248,386 286,416 328,394 C314,376 302,366 284,352 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Huge iconic crescent apple-skin wings spread wide (outer skin + pale apple flesh!)
            f'<path d="M224,256 C158,186 78,208 82,282 C86,342 156,368 224,316 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M214,274 C162,226 106,244 108,288 C112,326 164,342 214,304 Z" fill="{c3}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<path d="M288,256 C354,186 434,208 430,282 C426,342 356,368 288,316 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M298,274 C350,226 406,244 404,288 C400,326 348,342 298,304 Z" fill="{c3}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            cel_highlight(126, 242, 24, 10, -28, 0.30),
            cel_highlight(386, 242, 24, 10, 28, 0.30),
            # Curved lime-green wyrm body
            f'<path d="M224,224 C216,282 224,348 256,364 C288,348 296,282 288,224 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M234,274 Q256,286 278,274 M236,308 Q256,320 276,308" fill="none" stroke="{c3}" stroke-width="6" stroke-linecap="round"/>',
            # Cute wyrm head + expressive cheeked snout
            f'<path d="M206,196 C204,152 226,136 256,136 C286,136 308,152 306,196 C304,234 282,250 256,250 C230,250 208,234 206,196 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Iconic curved apple-cap helmet + stem & leaf perched jauntily on head!
            f'<path d="M196,158 C202,110 310,110 316,158 C286,144 226,144 196,158 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M256,120 C256,96 270,82 284,82" fill="none" stroke="{S}" stroke-width="12" stroke-linecap="round"/>',
            f'<path d="M256,120 C256,96 270,82 284,82" fill="none" stroke="#78350f" stroke-width="6" stroke-linecap="round"/>',
            f'<path d="M268,94 C294,78 322,90 318,112 C298,120 276,114 268,94 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Cheeky dragon eyes & playful grin
            *fierce_eyes(228, 284, 188, w=26, h=15, iris=eye, sclera="#ffffff"),
            f'<path d="M234,218 Q256,232 278,218" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 842:  # Appletun: cozy chubby apple-pie dragon + golden lattice pie dome + floppy apple-helmet ears
        s += [
            # Cute leafy tail peeking behind
            f'<path d="M352,332 C394,322 414,296 396,274 C374,274 356,294 344,316 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Four sturdy stubby chubby dragon legs
            f'<path d="M158,344 L148,402 L196,406 L204,352 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M312,344 L318,402 L366,406 L356,352 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Plump cozy green body
            f'<path d="M138,298 C134,356 178,382 256,382 C334,382 378,356 374,298 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Iconic enormous golden-brown lattice apple-pie dome across its entire back!
            f'<path d="M134,296 C134,194 190,152 268,152 C346,152 388,202 384,296 C356,320 162,320 134,296 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Criss-cross baked lattice pastry strips on the pie shell!
            f'<path d="M168,204 L344,296 M218,164 L374,252 M152,256 L264,312 M344,196 L186,304 M296,158 L146,262 M372,240 L264,312" '
            f'fill="none" stroke="{S}" stroke-width="5.5" opacity="0.55" stroke-linecap="round"/>',
            cel_highlight(234, 184, 42, 16, -16, 0.26),
            cel_shadow("M370,214 C388,256 378,302 316,314 C354,294 370,258 366,216 Z", 0.20),
            # Cozy green neck & head protruding forward on the left
            f'<path d="M108,242 C108,196 144,178 184,184 C216,190 226,232 214,274 C202,306 164,314 134,298 C112,286 108,266 108,242 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Iconic red/green apple-helmet cap & drooping floppy ear-eye-flaps!
            f'<path d="M114,202 C122,158 206,156 218,198 C192,184 142,184 114,202 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M118,198 C92,216 86,256 106,274 C126,272 136,244 132,208 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M214,198 C236,218 240,256 220,274 C202,272 194,244 198,208 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Cute sleepy eyes peeking right under the floppy ear-flaps + gentle smile
            *dot_eyes(148, 184, 244, r=7.5, color=eye),
            f'<path d="M150,272 Q166,284 182,272" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 843:  # Silicobra: coiled desert sand-snake + inflated donut neck-pouch + flared twin nostrils
        s += [
            # Layered coiled desert-snake lower coils
            f'<path d="M126,354 C118,312 178,292 256,294 C334,296 394,316 386,358 C378,400 320,414 256,412 C192,410 134,394 126,354 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M152,356 Q256,384 360,356" fill="none" stroke="{c2}" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M174,318 L188,342 M234,312 L242,338 M296,314 L290,340 M344,324 L332,346" stroke="{c3}" stroke-width="7" stroke-linecap="round"/>',
            cel_shadow("M378,326 C390,368 346,406 256,410 C316,400 364,372 370,330 Z", 0.20),
            # Tail tip curling out right
            f'<path d="M368,366 C406,368 424,338 408,314 C394,316 384,334 374,344 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Iconic plump inflated cream-and-gray sand-pouch collar around neck!
            f'<path d="M156,266 C148,214 196,192 256,194 C316,196 364,218 356,270 C348,314 306,326 256,326 C206,326 164,314 156,266 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M176,282 Q256,314 336,282 C326,310 296,322 256,322 C216,322 186,310 176,282 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M188,224 L204,256 M256,216 L256,252 M324,224 L308,256" stroke="{c3}" stroke-width="7" stroke-linecap="round"/>',
            cel_highlight(208, 222, 32, 12, -18, 0.26),
            # Sharp viper head rising out of the center of the sand-pouch!
            f'<path d="M196,174 C194,126 222,108 256,108 C290,108 318,126 316,174 C314,216 288,236 256,236 C224,236 198,216 196,174 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M214,196 Q256,222 298,196 L288,226 Q256,242 224,226 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            # Iconic large dark flared twin nostrils!
            f'<circle cx="236" cy="186" r="10" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="276" cy="186" r="10" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            *fierce_eyes(222, 290, 152, w=28, h=15, iris=eye, sclera="#ffffff"),
            f'<path d="M236,212 Q256,220 276,212" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 844:  # Sandaconda: massive coiled desert python + giant tire-like diagonal sand-sac torus + flared nostrils + forked tongue
        s += [
            # Heavy coiled base tail underneath
            f'<path d="M126,356 C122,318 184,302 256,304 C328,306 390,322 386,360 C382,404 320,418 256,416 C192,414 130,398 126,356 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M154,370 Q256,398 358,370" fill="none" stroke="{c2}" stroke-width="14" stroke-linecap="round"/>',
            # Enormous iconic coiled tire-like sand-sac torus wrapping dramatically around upper torso!
            f'<path d="M104,244 C94,158 168,108 256,112 C344,116 418,166 408,252 C398,334 334,366 256,364 C178,362 114,328 104,244 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Diagonal layered coil ridges & diamond scale vents across the huge sand-sac!
            f'<path d="M124,202 Q256,158 388,202 M116,274 Q256,326 396,274" fill="none" stroke="{S}" stroke-width="7" stroke-linecap="round"/>',
            f'<polygon points="154,218 176,204 192,226 170,242" fill="{c3}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<polygon points="358,218 336,204 320,226 342,242" fill="{c3}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<polygon points="164,296 188,282 204,306 180,318" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            f'<polygon points="348,296 324,282 308,306 332,318" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            cel_highlight(192, 148, 42, 16, -22, 0.25),
            cel_shadow("M396,196 C416,268 374,352 256,362 C326,348 380,296 386,204 Z", 0.22),
            # Recessed center cavity inside the coil + fierce flat viper head emerging boldly!
            f'<ellipse cx="256" cy="242" rx="76" ry="62" fill="#0f172a" stroke="{S}" stroke-width="7"/>',
            f'<path d="M196,228 C196,184 224,168 256,168 C288,168 316,184 316,228 C316,270 288,292 256,294 C224,292 196,270 196,228 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Huge dark sand-blasting nostrils + fierce eyes + red forked tongue!
            f'<circle cx="232" cy="242" r="13" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="280" cy="242" r="13" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            *fierce_eyes(224, 288, 206, w=28, h=14, iris=eye, sclera="#fef08a"),
            f'<path d="M256,282 L256,314 L244,328 M256,314 L268,328" fill="none" stroke="#ef4444" stroke-width="6" stroke-linecap="round"/>',
        ]
        return s

    if dex == 845:  # Cramorant: goofy gulp-cormorant + S-curved neck + raised wings + bright yellow beak + wide blank emerald eyes
        s += [
            # Tail feathers behind
            f'<polygon points="334,334 396,314 374,358 332,366" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Raised flapping seabird wings
            f'<path d="M224,274 C156,204 102,216 116,276 C132,312 178,320 218,304 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M306,274 C374,204 428,216 414,276 C398,312 352,320 312,304 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M130,264 L196,278 M398,264 L334,278" stroke="{S}" stroke-width="5" opacity="0.45" stroke-linecap="round"/>',
            # Webbed bright yellow cormorant feet
            f'<polygon points="208,380 236,380 248,414 188,414" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<polygon points="282,380 310,380 328,414 268,414" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Sleek seabird body + crisp snowy white belly
            f'<ellipse cx="264" cy="332" rx="80" ry="62" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="346" rx="54" ry="44" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            cel_shadow("M338,308 C348,354 318,388 264,392 C304,378 330,350 332,312 Z", 0.18),
            # Long graceful S-curved cormorant neck with gulping throat pouch!
            f'<path d="M214,306 C198,256 206,202 224,162 L274,162 C282,208 296,256 296,306 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M224,274 C218,236 224,202 238,184 L260,184 C264,224 274,256 274,296 Z" fill="{c2}" opacity="0.9"/>',
            # Messy spiky backward-swept head crest
            f'<path d="M236,118 L266,76 L272,108 L314,88 L286,128 L322,126 L282,152 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Round goofy cormorant head
            f'<circle cx="242" cy="156" r="48" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            cel_highlight(230, 128, 18, 9, -20, 0.28),
            # Long bright yellow hooked fisherman beak!
            f'<path d="M204,158 L112,168 C104,174 112,190 132,192 L208,194 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M122,182 L204,180" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
            # Iconic wide blank-stare emerald eyes!
            f'<circle cx="222" cy="152" r="18" fill="#ffffff" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="220" cy="152" r="11" fill="{eye}"/><circle cx="218" cy="152" r="5" fill="{S}"/>',
            f'<circle cx="214" cy="146" r="4" fill="#ffffff"/>',
            f'<circle cx="264" cy="152" r="16" fill="#ffffff" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="262" cy="152" r="10" fill="{eye}"/><circle cx="260" cy="152" r="4.5" fill="{S}"/>',
            f'<circle cx="256" cy="146" r="3.5" fill="#ffffff"/>',
        ]
        return s

    if dex == 846:  # Arrokuda: streamlined torpedo barracuda + sharp protruding yellow lower jaw + spiky dorsal & propeller tail
        s += [
            # Spinning propeller-like forked tail fin on right
            f'<polygon points="358,266 432,208 416,266 432,324" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="376,266 416,236 406,266 416,296" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            # Spiky dorsal & ventral missile fins
            f'<polygon points="224,202 276,144 306,204" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="236,316 286,368 312,312" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Sleek horizontal torpedo fish body
            f'<path d="M96,264 C138,214 234,196 312,216 C352,226 376,246 378,266 C376,286 352,306 312,316 C234,336 138,314 96,264 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Bronze/indigo dorsal armor plating along upper half
            f'<path d="M104,262 C146,216 236,198 312,218 C348,228 370,244 374,264 Q256,276 104,262 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            cel_highlight(212, 224, 48, 12, -6, 0.28),
            cel_shadow("M138,292 C216,326 322,318 374,272 C324,302 224,312 146,286 Z", 0.18),
            # Iconic sharp protruding yellow spear-jaw & needle teeth!
            f'<polygon points="62,272 138,260 156,292 108,296" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M94,272 L106,284 L118,270 L132,282 L144,268" fill="none" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            # Pectoral side fin & gill slits
            f'<polygon points="204,284 254,306 238,324 196,298" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<path d="M206,244 Q216,262 206,280 M222,246 Q232,262 222,278" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
            # Sharp intense red predator eye
            f'<polygon points="146,236 188,242 182,262 148,258" fill="#ffffff" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<circle cx="166" cy="249" r="8" fill="{eye}"/><circle cx="166" cy="249" r="4" fill="{S}"/>',
            f'<circle cx="162" cy="245" r="2.8" fill="#ffffff"/>',
        ]
        return s

    if dex == 847:  # Barraskewda: apex skewer-pike + brutal serrated metallic spear-jaw + twin spinning propeller tail blades
        s += [
            # Iconic twin rotating turbine-blade propeller tail fins!
            f'<path d="M366,258 C406,192 446,196 426,258 C446,320 406,324 366,258 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="408" cy="258" rx="16" ry="54" fill="none" stroke="{c2}" stroke-width="5" stroke-dasharray="10 8" opacity="0.85"/>',
            # Razor-sharp swept dorsal & ventral battle fins
            f'<polygon points="196,204 268,128 318,202 276,204" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="214,316 284,382 326,310" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Long armored torpedo pike body
            f'<path d="M98,256 C138,200 240,186 322,208 C358,218 380,238 384,258 C380,278 358,298 322,308 C240,330 138,312 98,256 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Heavy brown/indigo armored dorsal ridge & angled speed-stripes!
            f'<path d="M104,254 C144,202 240,188 322,210 C354,220 374,236 378,256 Q256,268 104,254 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M236,210 L218,258 M274,212 L256,260 M312,218 L296,262" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
            cel_highlight(214, 214, 52, 11, -6, 0.28),
            cel_shadow("M134,288 C218,324 328,312 378,264 C328,296 226,306 144,282 Z", 0.18),
            # Brutal lance-like protruding metallic spear-jaw with serrated teeth!
            f'<polygon points="48,266 146,248 168,288 108,294" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M84,264 L98,278 L112,262 L126,276 L140,260 L154,274" fill="none" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            # Pectoral stabilizer blade fin
            f'<polygon points="196,278 264,306 244,328 188,294" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Menacing glowing crimson predator eye + fierce brow
            f'<polygon points="142,226 192,234 184,256 144,250" fill="#fef08a" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<circle cx="166" cy="242" r="8.5" fill="{eye}"/><circle cx="166" cy="242" r="4" fill="{S}"/>',
            f'<circle cx="162" cy="238" r="3" fill="#ffffff"/>',
        ]
        return s

    if dex == 848:  # Toxel: grumpy electric baby-lizard + iconic white diaper-wrap + yellow lightning crest + sleepy eyes
        s += [
            # Cute spiky little purple/pink lizard tail
            f'<path d="M312,350 C366,356 394,324 374,296 C356,288 338,308 326,326 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Stubby seated baby legs
            f'<ellipse cx="204" cy="390" rx="28" ry="17" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="308" cy="390" rx="28" ry="17" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            # Plump baby-lizard torso + unmistakable puffy white diaper wrap!
            f'<path d="M192,272 C182,318 192,380 256,386 C320,380 330,318 320,272 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M188,322 Q256,340 324,322 C328,364 300,388 256,388 C212,388 184,364 188,322 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M222,334 L256,384 L290,334" fill="none" stroke="{S}" stroke-width="4.5" opacity="0.35" stroke-linecap="round"/>',
            # Yellow jagged lightning neck-collar + white chest bib
            f'<polygon points="188,274 218,298 256,282 294,298 324,274 304,254 208,254" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Stubby outstretched baby arms
            f'<path d="M194,284 C154,284 140,310 156,328 C170,336 188,322 198,308 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M318,284 C358,284 372,310 356,328 C342,336 324,322 314,308 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Jagged electric-yellow lightning-bolt mohawk crest on top of head!
            f'<polygon points="236,136 248,74 282,102 308,82 288,136" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Big grumpy round baby-lizard head
            f'<path d="M174,198 C174,146 210,126 256,126 C302,126 338,146 338,198 C338,248 302,276 256,276 C210,276 174,248 174,198 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_highlight(222, 152, 26, 11, -20, 0.28),
            cel_shadow("M332,188 C336,238 302,272 256,274 C294,262 320,236 324,192 Z", 0.18),
            # Sleepy grumpy half-lidded eyes + pouty mouth
            *cute_eyes(220, 292, 200, r=15, iris=eye, sclera="#ffffff"),
            f'<path d="M198,186 L242,194 M314,186 L270,194" stroke="{c1}" stroke-width="11" stroke-linecap="round"/>',
            f'<path d="M198,188 L242,196 M314,188 L270,196" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
            f'<path d="M232,240 Q256,228 280,240" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 849:  # Toxtricity: punk rockstar lizard + spiky yellow mohawk + 6 electric guitar-string chest ribs + strumming pose
        s += [
            # Long tapering punk-lizard tail with electric yellow lightning-tip
            f'<path d="M294,354 C372,370 422,332 414,276" fill="none" stroke="{S}" stroke-width="24" stroke-linecap="round"/>',
            f'<path d="M294,354 C372,370 422,332 414,276" fill="none" stroke="{c1}" stroke-width="12" stroke-linecap="round"/>',
            f'<polygon points="414,276 394,246 420,254 436,228 428,274" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            # Slender rockstar legs with dark knee-guards & spiked boots
            f'<path d="M214,334 L190,412 L226,416 L244,342 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M298,334 L322,412 L286,416 L268,342 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M194,380 L228,384 L226,416 L190,412 Z M318,380 L284,384 L286,416 L322,412 Z" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            # Sleek punk torso + iconic 6 glowing yellow electric guitar-string ribs on chest!
            f'<path d="M204,216 L308,216 L298,348 L214,348 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M218,236 L294,236 L288,324 L224,324 Z" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<path d="M212,250 L300,250 M212,268 L300,268 M214,286 L298,286 M216,304 L296,304" '
            f'stroke="{c2}" stroke-width="7.5" stroke-linecap="round"/>',
            # Left arm reaching across to strum the chest guitar-strings + Right arm raised rocking out!
            f'<path d="M208,236 C160,256 154,298 198,314 L232,298" fill="none" stroke="{S}" stroke-width="24" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M208,236 C160,256 154,298 198,314 L232,298" fill="none" stroke="{c1}" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M304,236 C348,224 378,244 374,274" fill="none" stroke="{S}" stroke-width="24" stroke-linecap="round"/>',
            f'<path d="M304,236 C348,224 378,244 374,274" fill="none" stroke="{c1}" stroke-width="13" stroke-linecap="round"/>',
            f'<circle cx="372" cy="274" r="15" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            # Huge jagged electric-yellow punk mohawk fin sweeping dramatically from head!
            f'<polygon points="220,134 242,58 274,98 318,64 304,116 346,102 308,148" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Angular punk-lizard head with dark visor-mask & cocky grin
            f'<path d="M196,178 C194,132 222,116 256,116 C290,116 318,132 316,178 C314,218 288,234 256,234 C224,234 198,218 196,178 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M200,158 Q256,140 312,158 L306,192 Q256,204 206,192 Z" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            cel_highlight(232, 134, 20, 8, -18, 0.25),
            *fierce_eyes(228, 284, 174, w=28, h=14, iris=eye, sclera="#ffffff"),
            f'<path d="M234,208 Q258,222 284,204" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 850:  # Sizzlipede: fiery S-curved radiator-centipede + glowing heat-ring belly discs + blazing flame-mustache!
        s += [
            # Little angled centipede legs along lower body
            f'<path d="M162,334 L144,366 M206,356 L194,390 M256,360 L256,396 M306,352 L318,386 M352,326 L372,356" '
            f'stroke="{S}" stroke-width="11" stroke-linecap="round"/>',
            f'<path d="M162,334 L144,366 M206,356 L194,390 M256,360 L256,396 M306,352 L318,386 M352,326 L372,356" '
            f'stroke="{c2}" stroke-width="4.5" stroke-linecap="round"/>',
            # Undulating segmented crimson radiator-centipede body curling across canvas!
            f'<path d="M114,274 C104,214 154,186 204,218 C246,246 286,288 338,274 C382,262 414,284 404,328 '
            f'C390,374 316,386 254,376 C178,364 124,334 114,274 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Dorsal segmented armor ridges
            f'<path d="M214,234 L196,294 M262,264 L250,324 M314,276 L306,336 M362,276 L354,334" '
            f'stroke="{S}" stroke-width="5.5" opacity="0.55" stroke-linecap="round"/>',
            # Glowing bright yellow/blue circular radiator heat-ring discs along belly!
            f'<circle cx="176" cy="322" r="20" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="228" cy="342" r="22" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="284" cy="344" r="22" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="338" cy="332" r="20" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="382" cy="306" r="16" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            # Iconic flaring flame-mustache whiskers erupting from cheeks!
            f'<path d="M126,252 C74,236 54,264 78,284 C58,296 76,318 118,298 Z" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M216,252 C264,232 286,256 264,280 C282,292 262,314 222,294 Z" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Cute rounded crimson centipede head on left
            f'<path d="M114,234 C112,184 142,166 174,166 C206,166 236,184 234,234 C232,276 206,296 174,296 C142,296 116,276 114,234 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_highlight(152, 188, 20, 9, -20, 0.30),
            # Twin cute yellow head-horns/antennae
            f'<polygon points="142,174 124,132 164,162" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="206,174 224,132 184,162" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            *cute_eyes(148, 200, 226, r=13, iris=eye, sclera="#ffffff"),
            f'<path d="M158,258 Q174,270 190,258" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 851:  # Centiskorch: towering rearing furnace-millipede dragon + blazing radiator chest coils + huge flame mustache & spine flames
        s += [
            # Raging dorsal back-flames along rearing serpentine spine!
            f'<path d="M312,158 C362,124 412,146 392,196 C434,202 440,254 398,278 C430,308 408,358 364,362 L292,356 Z" '
            f'fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Coiled lower furnace-millipede tail base sweeping across bottom
            f'<path d="M126,368 C118,324 186,304 268,308 C354,312 406,342 396,384 C386,418 312,424 246,422 C172,420 132,402 126,368 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Angled fiery centipede legs along lower coil
            f'<path d="M150,398 L134,424 M206,412 L198,434 M276,414 L282,434 M346,404 L362,428" stroke="{S}" stroke-width="9" stroke-linecap="round"/>',
            # Towering rearing S-curved armored furnace torso!
            f'<path d="M184,358 C172,286 184,204 218,162 L322,162 C348,214 352,298 334,366 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_shadow("M314,168 C342,218 346,298 328,362 L294,362 C318,298 316,222 296,168 Z", 0.22),
            # Iconic glowing row of circular yellow/blue radiator heating-coil plates down belly!
            f'<circle cx="256" cy="242" r="24" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="256" cy="296" r="26" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="256" cy="354" r="26" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="192" cy="376" r="20" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="322" cy="376" r="20" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            # Enormous blazing flame-mustache whiskers erupting dramatically from both cheeks!
            f'<path d="M198,176 C126,144 76,168 96,204 C68,224 94,256 154,228 L208,202 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M314,176 C386,144 436,168 416,204 C444,224 418,256 358,228 L304,202 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Crown flame-antennae horns
            f'<polygon points="214,122 184,64 242,104" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="298,122 328,64 270,104" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Fierce armored furnace-dragon head
            f'<path d="M194,162 C194,114 222,96 256,96 C290,96 318,114 318,162 C318,204 290,224 256,224 C222,224 194,204 194,162 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_highlight(232, 118, 22, 9, -18, 0.28),
            *fierce_eyes(226, 286, 158, w=30, h=15, iris=c3, sclera=eye),
            f'<path d="M226,196 L242,208 L256,196 L270,208 L286,196" fill="none" stroke="#ffffff" stroke-width="5.5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 852:  # Clobbopus: scrappy octopus boxer + boxing-glove white tentacle fists + headband stripes + blue suction cups
        s += [
            # Rear curling support tentacles
            f'<path d="M206,334 C162,364 156,408 194,412 C222,414 240,384 244,352 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M306,334 C350,364 356,408 318,412 C290,414 272,384 268,352 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="192" cy="396" r="11" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="320" cy="396" r="11" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            # Compact octopus lower mantle torso
            f'<ellipse cx="256" cy="326" rx="64" ry="52" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            # Raised left & right punching tentacles ending in chunky white boxing-glove fists!
            f'<path d="M196,304 C144,296 112,262 126,226 C144,212 178,236 188,274 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="132" cy="236" r="32" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="122" cy="226" r="10" fill="{c3}" stroke="{S}" stroke-width="3.5"/>',
            f'<path d="M316,304 C368,296 400,262 386,226 C368,212 334,236 324,274 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="380" cy="236" r="32" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="390" cy="226" r="10" fill="{c3}" stroke="{S}" stroke-width="3.5"/>',
            # Rounded octopus boxer mantle-head with top curled knot!
            f'<path d="M236,126 C236,92 276,92 276,126 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M174,218 C172,148 206,118 256,118 C306,118 340,148 338,218 C336,274 302,298 256,298 C210,298 176,274 174,218 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_highlight(222, 148, 28, 12, -20, 0.30),
            cel_shadow("M332,196 C336,254 304,292 256,296 C296,282 322,250 324,200 Z", 0.18),
            # Crisp white boxing-headband & cheek markings around face!
            f'<path d="M180,188 Q256,164 332,188 L328,210 Q256,188 184,210 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            *cute_eyes(222, 290, 224, r=15, iris=eye, sclera="#ffffff"),
            # Determined brows & cheeky circular octopus mouth-pucker
            f'<path d="M202,202 L240,210 M310,202 L272,210" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
            f'<circle cx="256" cy="260" r="13" fill="{c3}" stroke="{S}" stroke-width="5"/>',
        ]
        return s

    if dex == 853:  # Grapploct: imposing jiu-jitsu grappling octopus + flexed tentacle arms + knotted judo belt + wrestler mask head
        s += [
            # Heavy muscular grappling stance tentacles spreading as legs
            f'<path d="M214,328 C156,348 134,404 172,418 C206,426 238,392 248,354 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M298,328 C356,348 378,404 340,418 C306,426 274,392 264,354 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<circle cx="174" cy="400" r="11" fill="{c2}" stroke="{S}" stroke-width="4"/><circle cx="204" cy="396" r="10" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="338" cy="400" r="11" fill="{c2}" stroke="{S}" stroke-width="4"/><circle cx="308" cy="396" r="10" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            # Muscular jiu-jitsu torso + iconic knotted yellow/white judo championship belt!
            f'<path d="M192,232 L320,232 L308,356 L204,356 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<rect x="194" y="294" width="124" height="24" rx="8" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<polygon points="240,318 272,318 286,368 264,358 256,334 248,358 226,368" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Huge flexed muscular grappling tentacle arms raised like a pro wrestler!
            f'<path d="M196,256 C134,264 96,226 110,174 C126,154 162,174 166,216 C174,232 186,238 200,240 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<circle cx="128" cy="186" r="12" fill="{c2}" stroke="{S}" stroke-width="4"/><circle cx="144" cy="212" r="11" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            f'<path d="M316,256 C378,264 416,226 402,174 C386,154 350,174 346,216 C338,232 326,238 312,240 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<circle cx="384" cy="186" r="12" fill="{c2}" stroke="{S}" stroke-width="4"/><circle cx="368" cy="212" r="11" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            # Imposing domed wrestler-mask octopus head with yellow/white lucha ridges!
            f'<path d="M188,176 C186,112 216,88 256,88 C296,88 326,112 324,176 C322,226 292,248 256,248 C220,248 190,226 188,176 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M256,90 L256,210 M194,158 Q256,138 318,158" fill="none" stroke="{c2}" stroke-width="11" stroke-linecap="round"/>',
            cel_highlight(224, 118, 24, 10, -22, 0.28),
            *fierce_eyes(224, 288, 178, w=32, h=16, iris=c3, sclera=eye),
            f'<ellipse cx="256" cy="218" rx="18" ry="12" fill="{c2}" stroke="{S}" stroke-width="5"/>',
        ]
        return s

    if dex == 854:  # Sinistea: haunted chipped porcelain teacup + ornate filigree + swirling spectral purple/pink tea spirit & spiral eyes
        s += [
            # Ornate curved porcelain teacup ear-handle on right
            f'<path d="M342,256 C406,246 416,326 352,344" fill="none" stroke="{S}" stroke-width="28" stroke-linecap="round"/>',
            f'<path d="M342,256 C406,246 416,326 352,344" fill="none" stroke="{c2}" stroke-width="14" stroke-linecap="round"/>',
            # Swirling ghostly spectral liquid tea rising dramatically out of the teacup!
            f'<path d="M158,236 C144,178 186,126 238,136 C252,102 292,76 322,94 C300,118 294,140 318,158 '
            f'C356,174 362,216 346,242 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_highlight(210, 162, 24, 12, -24, 0.26),
            # Floating spectral tea droplets
            f'<circle cx="144" cy="154" r="12" fill="{c1}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="372" cy="146" r="10" fill="{c1}" stroke="{S}" stroke-width="5"/>',
            # Iconic haunted glowing golden spiral-eyes & cheeky ghost grin inside the rising tea!
            f'<circle cx="222" cy="196" r="17" fill="{eye}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M222,188 A8,8 0 1,1 216,198" fill="none" stroke="{S}" stroke-width="4" stroke-linecap="round"/>',
            f'<circle cx="290" cy="196" r="17" fill="{eye}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M290,188 A8,8 0 1,1 284,198" fill="none" stroke="{S}" stroke-width="4" stroke-linecap="round"/>',
            f'<path d="M236,222 Q256,238 276,222" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
            # Chipped antique porcelain teacup body!
            f'<path d="M144,238 L216,238 L228,258 L244,238 L368,238 C362,334 320,394 256,396 C192,394 150,334 144,238 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Dainty porcelain foot-base
            f'<path d="M204,386 L308,386 L320,408 L192,408 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            cel_shadow("M358,244 C354,332 316,386 256,394 C298,378 336,326 342,244 Z", 0.16),
            # Delicate royal blue/purple Victorian teacup filigree border & motif!
            f'<path d="M156,266 Q256,288 356,266" fill="none" stroke="{c3}" stroke-width="8" stroke-linecap="round"/>',
            f'<path d="M174,316 Q214,344 256,316 Q298,344 338,316" fill="none" stroke="{c3}" stroke-width="7" stroke-linecap="round"/>',
            f'<polygon points="256,288 270,306 256,324 242,306" fill="{c3}" stroke="{S}" stroke-width="3.5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 855:  # Polteageist: haunted Victorian porcelain teapot + tilted floating lid + swirling ghostly tea-arms & spout spirit
        s += [
            # Tall curved Victorian teapot spout on left + swirling spectral tea-hand emerging!
            f'<path d="M158,318 C108,302 92,254 114,216 L138,226 C126,256 136,282 172,288 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M122,220 C94,186 106,144 136,154 C146,174 138,198 130,218 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Ornate curved teapot handle on right
            f'<path d="M350,248 C418,236 426,336 354,352" fill="none" stroke="{S}" stroke-width="28" stroke-linecap="round"/>',
            f'<path d="M350,248 C418,236 426,336 354,352" fill="none" stroke="{c2}" stroke-width="14" stroke-linecap="round"/>',
            # Swirling ghostly purple/pink tea-spirit torso rising out of the teapot neck!
            f'<path d="M188,224 C178,164 206,126 256,126 C306,126 334,164 324,224 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Spectral ghost right arm waving gracefully
            f'<path d="M312,188 C356,164 388,184 374,214 C354,224 328,214 310,204 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Tilted floating porcelain teapot lid hovering playfully above the ghost head!
            f'<path d="M188,136 C204,96 296,86 326,120 L188,136 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="254" cy="86" r="16" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            # Glowing golden haunted ghost eyes peering under the floating teapot lid!
            f'<circle cx="230" cy="176" r="14" fill="{eye}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="230" cy="176" r="5" fill="{S}"/>',
            f'<circle cx="282" cy="176" r="14" fill="{eye}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="282" cy="176" r="5" fill="{S}"/>',
            f'<path d="M238,202 Q256,216 274,202" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
            # Bulbous antique porcelain teapot body + delicate base!
            f'<path d="M174,222 L338,222 C376,268 372,366 314,394 L198,394 C140,366 136,268 174,222 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M202,390 L310,390 L322,412 L190,412 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            cel_highlight(204, 274, 22, 36, 16, 0.36),
            cel_shadow("M346,248 C372,298 358,366 296,392 C334,368 352,312 338,252 Z", 0.16),
            # Ornate cobalt/purple Victorian filigree rings & central crest on teapot!
            f'<path d="M168,252 Q256,274 344,252" fill="none" stroke="{c3}" stroke-width="9" stroke-linecap="round"/>',
            f'<path d="M164,334 Q210,364 256,334 Q302,364 348,334" fill="none" stroke="{c3}" stroke-width="8" stroke-linecap="round"/>',
            f'<circle cx="256" cy="302" r="20" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="256" cy="302" r="9" fill="{eye}"/>',
        ]
        return s

    if dex == 856:  # Hatenna: precious tiny psychic witch-sprite + tall crooked pastel witch-hat + puffy pink ear-buns + tiny dress
        s += [
            # Tiny dainty white cloak-dress & little feet peeking at bottom
            f'<ellipse cx="228" cy="396" rx="18" ry="12" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="284" cy="396" rx="18" ry="12" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<path d="M206,312 L306,312 L322,390 Q256,406 190,390 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_shadow("M302,316 L318,388 L278,396 L284,316 Z", 0.15),
            # Oversized puffy bubblegum-pink earmuff-like hair buns on left & right!
            f'<path d="M188,244 C132,238 112,286 138,324 C162,344 196,332 204,298 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M324,244 C380,238 400,286 374,324 C350,344 316,332 308,298 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_highlight(152, 272, 16, 9, -24, 0.30),
            cel_highlight(356, 272, 16, 9, 24, 0.30),
            # Delicate shy face nestled beneath the oversized witch-hat brim
            f'<ellipse cx="256" cy="286" rx="58" ry="46" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            *cute_eyes(234, 278, 290, r=11, iris=eye, sclera="#ffffff", blush=c2),
            f'<path d="M248,308 Q256,316 264,308" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
            # Iconic tall crooked pastel-blue witch-hat curving playfully over head + glowing pink bobble spire!
            f'<path d="M132,256 C158,214 198,176 232,126 C256,92 296,82 324,104 C298,128 294,166 322,202 '
            f'C350,224 374,240 380,256 Q256,282 132,256 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_highlight(218, 174, 24, 12, -32, 0.32),
            cel_shadow("M314,198 C346,222 370,238 376,254 Q326,266 286,266 C312,248 318,224 314,198 Z", 0.16),
            # Pink witch-hat pom-pom crest tip & trim band
            f'<circle cx="328" cy="102" r="24" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<path d="M168,236 Q256,258 344,236" fill="none" stroke="{c2}" stroke-width="10" stroke-linecap="round"/>',
        ]
        return s

    if dex == 857:  # Hattrem: serene witch-apprentice + tall sweeping spire hat + twin flowing braids ending in chunky pink fists!
        s += [
            # Long flowing twin pastel-blue braids cascading down both sides ending in chunky pink fist-tassels!
            f'<path d="M188,234 C140,268 122,318 140,356" fill="none" stroke="{S}" stroke-width="26" stroke-linecap="round"/>',
            f'<path d="M188,234 C140,268 122,318 140,356" fill="none" stroke="{c1}" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M116,342 C104,368 118,396 146,396 C172,396 184,370 168,346 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M324,234 C372,268 390,318 372,356" fill="none" stroke="{S}" stroke-width="26" stroke-linecap="round"/>',
            f'<path d="M324,234 C372,268 390,318 372,356" fill="none" stroke="{c1}" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M396,342 C408,368 394,396 366,396 C340,396 328,370 344,346 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Dainty legs peeking under pleated white apprentice dress
            f'<path d="M234,374 L228,414 M278,374 L284,414" stroke="{S}" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M234,374 L228,414 M278,374 L284,414" stroke="{c3}" stroke-width="6" stroke-linecap="round"/>',
            # Elegant bell-shaped pleated white dress torso
            f'<path d="M214,274 L298,274 L322,380 Q256,400 190,380 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M236,288 L226,378 M276,288 L286,378" stroke="{S}" stroke-width="4" opacity="0.28" stroke-linecap="round"/>',
            cel_shadow("M296,278 L318,378 L276,388 L282,278 Z", 0.16),
            # Serene pale face peeking gently beneath the broad witch-hat brim
            f'<ellipse cx="256" cy="252" rx="52" ry="42" fill="{c3}" stroke="{S}" stroke-width="7.5"/>',
            *cute_eyes(236, 276, 256, r=10.5, iris=eye, sclera="#ffffff", blush=c2),
            f'<path d="M222,248 Q236,242 248,248 M264,248 Q276,242 290,248" fill="none" stroke="{S}" stroke-width="4" stroke-linecap="round"/>',
            f'<path d="M248,274 Q256,280 264,274" fill="none" stroke="{S}" stroke-width="4" stroke-linecap="round"/>',
            # Tall elegant sweeping pastel-blue witch-apprentice spire hat + pink curved crown tip!
            f'<path d="M126,236 C168,202 204,154 228,96 C248,66 286,66 302,94 C284,126 286,162 316,192 '
            f'C346,212 374,224 386,236 Q256,264 126,236 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M228,96 C248,66 286,66 302,94 C290,114 276,126 254,126 C238,126 228,112 228,96 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            cel_highlight(214, 158, 22, 11, -30, 0.30),
            f'<path d="M160,218 Q256,242 352,218" fill="none" stroke="{c2}" stroke-width="9" stroke-linecap="round"/>',
        ]
        return s

    return None
