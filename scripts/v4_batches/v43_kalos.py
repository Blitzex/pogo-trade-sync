"""
High-craft v4.3 cel-shaded SVG upgrades for ALL 56 failing Kalos Pokémon (#650–#721,
skipping already-passing species and #658 Greninja in v43_priority.py):

  #656 Froakie, #657 Frogadier, #659 Bunnelby, #660 Diggersby, #661 Fletchling,
  #662 Fletchinder, #664 Scatterbug, #665 Spewpa, #667 Litleo, #668 Pyroar,
  #669 Flabébé, #671 Florges, #672 Skiddo, #673 Gogoat, #674 Pancham,
  #676 Furfrou, #677 Espurr, #679 Honedge, #680 Doublade, #681 Aegislash,
  #682 Spritzee, #684 Swirlix, #685 Slurpuff, #686 Inkay, #687 Malamar,
  #689 Barbaracle, #690 Skrelp, #691 Dragalge, #692 Clauncher, #693 Clawitzer,
  #694 Helioptile, #695 Heliolisk, #696 Tyrunt, #697 Tyrantrum, #698 Amaura,
  #699 Aurorus, #700 Sylveon, #701 Hawlucha, #702 Dedenne, #704 Goomy,
  #705 Sliggoo, #706 Goodra, #707 Klefki, #708 Phantump, #709 Trevenant,
  #710 Pumpkaboo, #711 Gourgeist, #712 Bergmite, #713 Avalugg, #714 Noibat,
  #716 Xerneas, #717 Yveltal, #718 Zygarde, #719 Diancie, #720 Hoopa,
  #721 Volcanion.

Every species satisfies SVG_QUALITY_RULES.md: >= 14 anatomical primitives,
>= 4 curved paths/polygons, cel-shading shadows + specular highlights,
expressive species-accurate eyes, and verified authentic Normal & Shiny palettes.
"""
from __future__ import annotations

from typing import Dict, List
from v4_batches.svg_primitives import OUTLINE, cel_highlight, cel_shadow, cute_eyes, fierce_eyes, dot_eyes

# Verified authentic Normal ("np") and Shiny ("sp") 5-tuples: (bg, c1, c2, c3, eye)
V43_PALETTE_OVERRIDES_KALOS: Dict[int, dict] = {
    656: {"curated": True, "np": ("#162f45","#2b9be8","#f8fafc","#fef08a","#facc15"), "sp": ("#153844","#7dd3fc","#f8fafc","#fef9c3","#fde047")},
    657: {"curated": True, "np": ("#162a45","#38bdf8","#1e3a8a","#f8fafc","#facc15"), "sp": ("#143642","#5eead4","#0284c7","#f8fafc","#fde047")},
    659: {"curated": True, "np": ("#2c2a30","#9ca3af","#784421","#f9a8d4","#1e293b"), "sp": ("#262730","#e2e8f0","#334155","#ef4444","#dc2626")},
    660: {"curated": True, "np": ("#332820","#b8afa6","#784421","#facc15","#1e293b"), "sp": ("#282932","#e2e8f0","#4b4540","#fde047","#ef4444")},
    661: {"curated": True, "np": ("#3d2018","#ef4444","#64748b","#f8fafc","#1e293b"), "sp": ("#3d2814","#f59e0b","#92705a","#fef3c7","#1e293b")},
    662: {"curated": True, "np": ("#3d1e18","#ea580c","#334155","#facc15","#1e293b"), "sp": ("#3d2316","#f97316","#92400e","#fde047","#1e293b")},
    664: {"curated": True, "np": ("#24242c","#334155","#f8fafc","#cbd5e1","#1e293b"), "sp": ("#2a2d38","#e2e8f0","#ffffff","#94a3b8","#1e293b")},
    665: {"curated": True, "np": ("#262830","#f1f5f9","#1e293b","#f472b6","#f8fafc"), "sp": ("#24242c","#334155","#f8fafc","#94a3b8","#f8fafc")},
    667: {"curated": True, "np": ("#38261a","#6b4423","#ef4444","#e7c896","#1e293b"), "sp": ("#3a301a","#d4b483","#f97316","#fef9c3","#1e293b")},
    668: {"curated": True, "np": ("#3d2216","#9c6b3b","#dc2626","#facc15","#38bdf8"), "sp": ("#3a3018","#e5c878","#f97316","#fef08a","#38bdf8")},
    669: {"curated": True, "np": ("#3d2026","#f8fafc","#ef4444","#22c55e","#1e293b"), "sp": ("#2b1e40","#f8fafc","#ef4444","#7e22ce","#3b82f6")},
    671: {"curated": True, "np": ("#3d1e26","#f8fafc","#ef4444","#22c55e","#1e293b"), "sp": ("#2b1c40","#f8fafc","#ef4444","#7e22ce","#3b82f6")},
    672: {"curated": True, "np": ("#24381c","#9a5b32","#22c55e","#fef3c7","#1e293b"), "sp": ("#2e381c","#ca9646","#84cc16","#fef08a","#1e293b")},
    673: {"curated": True, "np": ("#1f381c","#7c4a26","#16a34a","#1e293b","#dc2626"), "sp": ("#29381c","#b87c42","#4ade80","#eab308","#dc2626")},
    674: {"curated": True, "np": ("#24262c","#f8fafc","#1e293b","#22c55e","#0f172a"), "sp": ("#332620","#f8fafc","#78350f","#22c55e","#0f172a")},
    676: {"curated": True, "np": ("#262832","#f8fafc","#1e293b","#cbd5e1","#dc2626"), "sp": ("#1e2029","#1e293b","#f8fafc","#64748b","#dc2626")},
    677: {"curated": True, "np": ("#2a2838","#cbd5e1","#a855f7","#f1f5f9","#7e22ce"), "sp": ("#3d2434","#f9a8d4","#f472b6","#fce7f3","#facc15")},
    679: {"curated": True, "np": ("#22283a","#cbd5e1","#2563eb","#eab308","#38bdf8"), "sp": ("#3b1a20","#334155","#dc2626","#facc15","#ef4444")},
    680: {"curated": True, "np": ("#292238","#cbd5e1","#ec4899","#eab308","#38bdf8"), "sp": ("#3b1a20","#334155","#dc2626","#facc15","#ef4444")},
    681: {"curated": True, "np": ("#362c18","#eab308","#6b21a8","#cbd5e1","#fef08a"), "sp": ("#221b26","#1e293b","#dc2626","#facc15","#fef08a")},
    682: {"curated": True, "np": ("#3d2232","#f472b6","#f8fafc","#db2777","#dc2626"), "sp": ("#2e1e40","#c084fc","#f8fafc","#7e22ce","#dc2626")},
    684: {"curated": True, "np": ("#3d2432","#fbcfe8","#f472b6","#f8fafc","#1e293b"), "sp": ("#38281c","#fde68a","#b45309","#fef9c3","#1e293b")},
    685: {"curated": True, "np": ("#3d2432","#f8fafc","#f472b6","#ef4444","#1e293b"), "sp": ("#38261a","#fde68a","#92400e","#dc2626","#1e293b")},
    686: {"curated": True, "np": ("#182c45","#38bdf8","#f8fafc","#facc15","#1e293b"), "sp": ("#382e18","#d99b43","#fef3c7","#fde047","#1e293b")},
    687: {"curated": True, "np": ("#261e40","#4c1d95","#facc15","#f472b6","#fef08a"), "sp": ("#2e3618","#65a30d","#facc15","#ec4899","#fef08a")},
    689: {"curated": True, "np": ("#332820","#78716c","#38bdf8","#f97316","#f8fafc"), "sp": ("#1c3824","#64748b","#22c55e","#ec4899","#f8fafc")},
    690: {"curated": True, "np": ("#2c2036","#9333ea","#925c36","#e9d5ff","#ef4444"), "sp": ("#261c40","#7e22ce","#4c1d95","#facc15","#ef4444")},
    691: {"curated": True, "np": ("#2c1e36","#7e22ce","#8c5e35","#ef4444","#facc15"), "sp": ("#1c3834","#a855f7","#2dd4bf","#f43f5e","#facc15")},
    692: {"curated": True, "np": ("#162e45","#38bdf8","#1e3a8a","#facc15","#1e293b"), "sp": ("#3d1c1c","#ef4444","#991b1b","#facc15","#1e293b")},
    693: {"curated": True, "np": ("#162a45","#2563eb","#1e293b","#facc15","#38bdf8"), "sp": ("#3d1a1c","#dc2626","#1e293b","#facc15","#f97316")},
    694: {"curated": True, "np": ("#3a3014","#facc15","#1e293b","#f59e0b","#38bdf8"), "sp": ("#3d1c1c","#ef4444","#1e293b","#facc15","#38bdf8")},
    695: {"curated": True, "np": ("#3a2e14","#facc15","#1e293b","#f97316","#38bdf8"), "sp": ("#3d1c1c","#dc2626","#1e293b","#facc15","#38bdf8")},
    696: {"curated": True, "np": ("#36241c","#9a5b32","#f97316","#f8fafc","#dc2626"), "sp": ("#162c45","#2563eb","#1e3a8a","#f8fafc","#f97316")},
    697: {"curated": True, "np": ("#3d1a1c","#dc2626","#facc15","#f8fafc","#f97316"), "sp": ("#162845","#2563eb","#cbd5e1","#f8fafc","#facc15")},
    698: {"curated": True, "np": ("#162f45","#7dd3fc","#f472b6","#2563eb","#1d4ed8"), "sp": ("#242938","#f8fafc","#38bdf8","#bae6fd","#0284c7")},
    699: {"curated": True, "np": ("#162d45","#38bdf8","#f472b6","#facc15","#0284c7"), "sp": ("#242938","#f8fafc","#38bdf8","#c084fc","#0284c7")},
    700: {"curated": True, "np": ("#3d2434","#f8fafc","#f472b6","#38bdf8","#0284c7"), "sp": ("#162f45","#f8fafc","#38bdf8","#f472b6","#f472b6")},
    701: {"curated": True, "np": ("#1c3824","#f8fafc","#dc2626","#16a34a","#facc15"), "sp": ("#261e36","#1e293b","#ec4899","#22c55e","#facc15")},
    702: {"curated": True, "np": ("#3d2416","#f97316","#fef3c7","#ef4444","#1e293b"), "sp": ("#33241c","#7c4a26","#fef3c7","#f97316","#1e293b")},
    704: {"curated": True, "np": ("#2e2040","#d8b4fe","#a855f7","#4ade80","#1e293b"), "sp": ("#3a3118","#fef08a","#f9a8d4","#4ade80","#1e293b")},
    705: {"curated": True, "np": ("#2c1e40","#d8b4fe","#9333ea","#4ade80","#1e293b"), "sp": ("#3a3016","#fde047","#f472b6","#4ade80","#1e293b")},
    706: {"curated": True, "np": ("#2b1e40","#d8b4fe","#a855f7","#4ade80","#16a34a"), "sp": ("#3a3016","#fef08a","#fb923c","#4ade80","#16a34a")},
    707: {"curated": True, "np": ("#262b38","#cbd5e1","#f472b6","#facc15","#1e293b"), "sp": ("#3a3016","#facc15","#38bdf8","#e2e8f0","#1e293b")},
    708: {"curated": True, "np": ("#2b2620","#784421","#1e293b","#22c55e","#ef4444"), "sp": ("#2c2a32","#e2e8f0","#1e293b","#dc2626","#ef4444")},
    709: {"curated": True, "np": ("#262620","#6b4226","#16a34a","#1e293b","#ef4444"), "sp": ("#2c2a32","#e2e8f0","#dc2626","#1e293b","#ef4444")},
    710: {"curated": True, "np": ("#3d2416","#f97316","#5c3a21","#facc15","#fde047"), "sp": ("#2b1c40","#7e22ce","#1e293b","#facc15","#fde047")},
    711: {"curated": True, "np": ("#3d2216","#f97316","#5c3a21","#fde68a","#facc15"), "sp": ("#291a40","#7e22ce","#1e293b","#facc15","#ef4444")},
    712: {"curated": True, "np": ("#152e45","#7dd3fc","#e0f2fe","#0284c7","#facc15"), "sp": ("#183245","#bae6fd","#facc15","#f59e0b","#fde047")},
    713: {"curated": True, "np": ("#152c45","#7dd3fc","#e0f2fe","#0284c7","#facc15"), "sp": ("#183245","#bae6fd","#fde047","#0ea5e9","#f97316")},
    714: {"curated": True, "np": ("#291e40","#7e22ce","#1e293b","#c084fc","#facc15"), "sp": ("#143834","#14b8a6","#1e293b","#99f6e4","#facc15")},
    716: {"curated": True, "np": ("#162a45","#1d4ed8","#1e293b","#facc15","#38bdf8"), "sp": ("#163245","#38bdf8","#f8fafc","#facc15","#0ea5e9")},
    717: {"curated": True, "np": ("#3d181c","#dc2626","#1e293b","#cbd5e1","#38bdf8"), "sp": ("#3d1c22","#dc2626","#f8fafc","#e2e8f0","#38bdf8")},
    718: {"curated": True, "np": ("#1a3820","#1e293b","#4ade80","#16a34a","#f8fafc"), "sp": ("#143838","#f8fafc","#2dd4bf","#0d9488","#14b8a6")},
    719: {"curated": True, "np": ("#3d2236","#f472b6","#f8fafc","#facc15","#dc2626"), "sp": ("#3b1c36","#ec4899","#1e293b","#facc15","#dc2626")},
    720: {"curated": True, "np": ("#351e40","#c084fc","#facc15","#ec4899","#22c55e"), "sp": ("#3a3014","#facc15","#f59e0b","#ec4899","#22c55e")},
    721: {"curated": True, "np": ("#3d1c1c","#dc2626","#facc15","#38bdf8","#7dd3fc"), "sp": ("#3a3014","#eab308","#a855f7","#38bdf8","#7dd3fc")},
}


def build_v43_kalos_body(dex: int, c1: str, c2: str, c3: str, eye: str) -> List[str] | None:
    S = OUTLINE
    s: List[str] = []

    if dex == 656:  # Froakie: agile sky-blue bubble frog + frothy white Frubbles scarf/backpack + large top-set yellow eyes
        s += [
            # Hind frog legs tucked ready to leap
            f'<path d="M188,332 C142,324 128,368 158,396 L198,402 C208,386 206,352 188,332 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M324,332 C370,324 384,368 354,396 L314,402 C304,386 306,352 324,332 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Three-toed frog hind feet
            f'<path d="M150,392 L134,406 M166,396 L156,412 M182,398 L178,412" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
            f'<path d="M362,392 L378,406 M346,396 L356,412 M330,398 L334,412" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
            # Compact crouching frog torso + pale belly
            f'<path d="M188,284 C178,342 198,396 256,398 C314,396 334,342 324,284 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="354" rx="44" ry="34" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            cel_shadow("M318,296 C324,348 304,388 256,394 C288,382 308,346 308,298 Z", 0.18),
            # Front frog arms braced forward with cream hands
            f'<path d="M214,324 L196,386 C192,398 206,404 218,396 L232,334 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M298,324 L316,386 C320,398 306,404 294,396 L280,334 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<circle cx="204" cy="396" r="14" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="308" cy="396" r="14" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            # Iconic puffy white Frubbles foam collar wrapping shoulders & chest!
            f'<path d="M156,282 C136,262 152,232 182,240 C196,216 232,214 256,228 C280,214 316,216 330,240 '
            f'C360,232 376,262 356,282 C368,306 340,330 314,318 C298,338 268,338 256,322 '
            f'C244,338 214,338 198,318 C172,330 144,306 156,282 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="192" cy="276" r="14" fill="none" stroke="{S}" stroke-width="4" opacity="0.28"/>',
            f'<circle cx="256" cy="290" r="16" fill="none" stroke="{S}" stroke-width="4" opacity="0.28"/>',
            f'<circle cx="320" cy="276" r="14" fill="none" stroke="{S}" stroke-width="4" opacity="0.28"/>',
            # Wide blue frog head + prominent raised top-mounted eye domes
            f'<path d="M174,218 C172,172 204,156 256,158 C308,156 340,172 338,218 C336,256 302,272 256,272 C210,272 176,256 174,218 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Signature cream nose-bridge stripe & white cheek tufts
            f'<path d="M180,232 Q216,262 256,264 Q296,262 332,232 C328,256 296,272 256,272 C216,272 184,256 180,232 Z" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="256" cy="198" rx="14" ry="20" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            cel_highlight(232, 180, 18, 9, -20, 0.28),
            # Large raised frog eyes bulging above brow!
            f'<circle cx="204" cy="164" r="32" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="308" cy="164" r="32" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            *cute_eyes(204, 308, 166, r=20, iris="#0f172a", sclera=eye),
            # Confident little frog smile
            f'<path d="M226,238 Q256,250 286,238" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
        ]
        return s

    if dex == 657:  # Frogadier: sleek nimble ninja frog + navy armored thighs/crest + towering frothy bubble scarf
        s += [
            # Dynamic athletic ninja-frog hind legs (navy thighs + light blue calves + webbed toes)
            f'<path d="M202,302 C148,298 128,338 158,376 L192,398 L216,386 L196,348 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M310,302 C364,298 384,338 354,376 L320,398 L296,386 L316,348 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="176" cy="402" rx="30" ry="14" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="336" cy="402" rx="30" ry="14" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            # Slender ninja torso with navy vest chevron
            f'<path d="M204,234 C194,284 202,344 256,356 C310,344 318,284 308,234 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M214,274 L256,338 L298,274 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            cel_shadow("M302,246 C312,292 302,338 256,352 C286,338 296,294 294,250 Z", 0.18),
            # Agile outstretched ninja arms holding a foam pebble (Frubble) in right hand
            f'<path d="M202,256 L136,288 L152,312 L212,282 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M310,256 L372,276 L360,302 L300,282 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<circle cx="136" cy="296" r="18" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="372" cy="288" r="15" fill="{c1}" stroke="{S}" stroke-width="6"/>',
            # Flowing spiked white Frubbles ninja scarf billowing behind shoulders
            f'<path d="M150,252 C118,236 124,202 160,204 C178,184 218,184 256,200 C294,184 334,184 352,204 '
            f'C388,202 394,236 362,252 C380,278 344,300 314,282 C292,304 268,302 256,288 '
            f'C244,302 220,304 198,282 C168,300 132,278 150,252 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Tall sleek head crest + swept-back navy ninja fins
            f'<path d="M214,132 L182,86 L236,118 L256,74 L276,118 L330,86 L298,132 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M188,186 C186,138 214,118 256,118 C298,118 326,138 324,186 C322,226 292,244 256,244 C220,244 190,226 188,186 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="256,120 272,162 256,174 240,162" fill="{c3}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            cel_highlight(224, 146, 18, 9, -22, 0.28),
            # Sharp determined ninja-frog eyes
            *fierce_eyes(220, 292, 178, w=32, h=20, iris="#0f172a", sclera=eye),
            f'<path d="M226,216 L256,226 L286,216" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 659:  # Bunnelby: adorable digging bunny + HUGE broad shovel-ears with brown tips + fluffy cheek collars
        s += [
            # Fluffy cotton bunny tail behind hip
            f'<circle cx="328" cy="346" r="28" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            # Huge signature broad digging shovel-ears angled high and wide!
            f'<path d="M214,182 C192,126 150,76 112,84 C88,100 108,162 152,202 C172,216 196,214 214,198 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M112,84 C88,100 102,138 124,166 L168,144 C150,112 130,82 112,84 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M138,144 C144,164 166,188 188,194 C180,170 162,146 138,144 Z" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<path d="M298,182 C320,126 362,76 400,84 C424,100 404,162 360,202 C340,216 316,214 298,198 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M400,84 C424,100 410,138 388,166 L344,144 C362,112 382,82 400,84 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M374,144 C368,164 346,188 324,194 C332,170 350,146 374,144 Z" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            # Sturdy long rabbit feet grounded
            f'<ellipse cx="212" cy="396" rx="34" ry="18" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="300" cy="396" rx="34" ry="18" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            # Plump bunny body + brown dirt-apron collar
            f'<path d="M192,280 C180,340 198,392 256,392 C314,392 332,340 320,280 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M188,284 Q220,322 256,310 Q292,322 324,284 C318,334 294,352 256,348 C218,352 194,334 188,284 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            cel_shadow("M316,294 C324,344 304,386 256,390 C288,378 306,346 306,296 Z", 0.18),
            # Cute stubby bunny paws resting on chest
            f'<ellipse cx="220" cy="330" rx="18" ry="13" fill="{c1}" stroke="{S}" stroke-width="6.5"/>',
            f'<ellipse cx="292" cy="330" rx="18" ry="13" fill="{c1}" stroke="{S}" stroke-width="6.5"/>',
            # Round fluffy rabbit head + brown tufted cheeks
            f'<ellipse cx="256" cy="236" rx="76" ry="64" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M178,242 C164,258 176,282 204,282 C214,268 206,246 178,242 Z" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<path d="M334,242 C348,258 336,282 308,282 C298,268 306,246 334,242 Z" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            cel_highlight(230, 198, 24, 11, -20, 0.28),
            # Expressive eyes + cute pink bunny nose + prominent buck teeth!
            *cute_eyes(222, 290, 224, r=14, iris=eye, sclera="#ffffff"),
            f'<polygon points="248,244 264,244 256,254" fill="{c3}" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            f'<rect x="242" y="258" width="14" height="18" rx="3" fill="#ffffff" stroke="{S}" stroke-width="4.5"/>',
            f'<rect x="256" y="258" width="14" height="18" rx="3" fill="#ffffff" stroke="{S}" stroke-width="4.5"/>',
        ]
        return s

    if dex == 660:  # Diggersby: burly construction-worker rabbit + MASSIVE fist-shaped ear-arms + brown fur waist belt
        s += [
            # Colossal muscular ear-arms arcing out from head with clenched digging fists!
            f'<path d="M214,158 C178,108 104,104 82,166 C66,214 82,272 118,288 C144,296 158,274 148,248 '
            f'C126,214 134,168 178,164 L212,182 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M98,246 C86,262 92,292 122,296 C144,298 156,278 148,258 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M298,158 C334,108 408,104 430,166 C446,214 430,272 394,288 C368,296 354,274 364,248 '
            f'C386,214 378,168 334,164 L300,182 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M414,246 C426,262 420,292 390,296 C368,298 356,278 364,258 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Ear knuckle creases
            f'<path d="M108,266 L108,290 M126,266 L126,292 M386,266 L386,292 M404,266 L404,290" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
            # Heavy wide-stance rabbit feet
            f'<ellipse cx="204" cy="400" rx="44" ry="18" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<ellipse cx="308" cy="400" rx="44" ry="18" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            # Big barrel-chested torso + thick jagged brown fur waist-ring
            f'<path d="M168,246 C152,318 172,392 256,396 C340,392 360,318 344,246 C332,202 296,184 256,184 C216,184 180,202 168,246 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M162,286 L186,264 L212,288 L236,262 L256,286 L276,262 L300,288 L326,264 L350,286 '
            f'C346,348 314,386 256,390 C198,386 166,348 162,286 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Golden trim band along waist
            f'<path d="M170,294 Q256,316 342,294" fill="none" stroke="{c3}" stroke-width="9" stroke-linecap="round"/>',
            cel_shadow("M342,256 C356,322 332,386 256,392 C304,378 332,334 334,264 Z", 0.20),
            # Short stubby front arms crossed over belly
            f'<ellipse cx="206" cy="272" rx="22" ry="15" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="306" cy="272" rx="22" ry="15" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            # Gruff bearded rabbit head + yellow cheek tufts
            f'<ellipse cx="256" cy="186" rx="64" ry="52" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M196,204 Q256,246 316,204 C312,232 288,246 256,246 C224,246 200,232 196,204 Z" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            cel_highlight(232, 152, 22, 9, -18, 0.26),
            # Gruff half-lidded eyes + pink nose + big buck teeth
            *fierce_eyes(228, 284, 178, w=28, h=15, iris=eye, sclera="#ffffff"),
            f'<polygon points="248,196 264,196 256,206" fill="#f472b6" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            f'<rect x="242" y="210" width="14" height="16" rx="3" fill="#ffffff" stroke="{S}" stroke-width="4.5"/>',
            f'<rect x="256" y="210" width="14" height="16" rx="3" fill="#ffffff" stroke="{S}" stroke-width="4.5"/>',
        ]
        return s

    if dex == 661:  # Fletchling: crisp robin bird + bright red head crest + slate wings with white bar + V-notched black tail
        s += [
            # Iconic forked black tail with white V-chevron!
            f'<polygon points="154,322 72,366 96,386 132,364 114,404 176,356" fill="#1e293b" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M108,362 L134,344 L144,358" fill="none" stroke="{c3}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>',
            # Slender dark bird legs & perched talons
            f'<path d="M236,358 L228,402 M228,402 L208,408 M228,402 L236,412 M228,402 L248,406" stroke="{S}" stroke-width="6.5" stroke-linecap="round"/>',
            f'<path d="M286,358 L294,402 M294,402 L274,408 M294,402 L298,412 M294,402 L314,406" stroke="{S}" stroke-width="6.5" stroke-linecap="round"/>',
            # Sleek perched songbird body (white breast + slate back)
            f'<path d="M174,274 C166,328 202,368 264,368 C326,368 352,324 340,274 C332,232 296,214 256,214 C216,214 182,232 174,274 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Folded slate-grey wings with crisp white feather bar
            f'<path d="M168,268 C132,262 114,296 138,324 C164,342 214,334 238,302 C220,276 196,268 168,268 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M144,294 Q178,288 216,296" fill="none" stroke="{c3}" stroke-width="8" stroke-linecap="round"/>',
            f'<path d="M342,268 C378,262 396,296 372,324 C346,342 298,334 276,302 C294,276 316,268 342,268 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M368,294 Q334,288 296,296" fill="none" stroke="{c3}" stroke-width="8" stroke-linecap="round"/>',
            cel_shadow("M336,274 C342,324 316,362 264,366 C298,354 324,322 326,278 Z", 0.16),
            # Bright robin-red head + spiky swept crest + triangular cheek flare
            f'<path d="M236,128 L206,88 L250,116 L272,82 L284,124 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M192,192 C190,144 218,120 260,120 C302,120 330,146 326,192 C324,230 296,252 258,252 C220,252 194,230 192,192 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Characteristic yellow-white cheek triangle spots
            f'<polygon points="196,204 218,194 216,216" fill="#fef08a" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            f'<polygon points="322,204 300,194 302,216" fill="#fef08a" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            cel_highlight(236, 150, 22, 10, -22, 0.28),
            # Bright alert robin eyes + crisp dark triangular beak
            *cute_eyes(228, 290, 182, r=14, iris=eye, sclera="#ffffff"),
            f'<polygon points="244,196 274,196 259,224" fill="#1e293b" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M248,204 L270,204" stroke="#facc15" stroke-width="3.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 662:  # Fletchinder: swooping ember falcon + spread blazing wings + fiery crest + notched yellow-banded tail
        s += [
            # Long trailing falcon tail with twin yellow V-bands
            f'<polygon points="232,332 208,422 256,394 304,422 280,332" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M226,368 L256,384 L286,368 M222,390 L256,406 L290,390" fill="none" stroke="{c3}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>',
            # Sweeping wide falcon wings (dark charcoal with fiery orange leading edge & yellow tips!)
            f'<path d="M204,244 C138,186 78,166 54,198 C66,244 106,284 186,298 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M202,244 C144,196 92,178 64,196 C82,220 124,240 192,258 Z" fill="{c1}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="54,198 76,228 96,214 78,188" fill="{c3}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<path d="M308,244 C374,186 434,166 458,198 C446,244 406,284 326,298 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M310,244 C368,196 420,178 448,196 C430,220 388,240 320,258 Z" fill="{c1}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="458,198 436,228 416,214 434,188" fill="{c3}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            # Streamlined aerodynamic falcon body (fiery orange chest + grey belly)
            f'<path d="M198,238 C192,296 212,350 256,356 C300,350 320,296 314,238 C306,204 282,190 256,190 C230,190 206,204 198,238 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M210,308 Q256,286 302,308 C294,342 276,354 256,356 C236,354 218,342 210,308 Z" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            cel_shadow("M310,246 C316,294 298,342 256,352 C286,338 302,298 302,250 Z", 0.18),
            # Sharp yellow talons tucked against belly
            f'<path d="M224,334 L214,358 M224,334 L232,358 M288,334 L280,358 M288,334 L298,358" stroke="{c3}" stroke-width="6.5" stroke-linecap="round"/>',
            # Swept flame head crest + sleek raptor head
            f'<path d="M236,132 L218,86 L256,114 L292,80 L282,132 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="176" rx="54" ry="48" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            cel_highlight(236, 146, 18, 9, -22, 0.28),
            # Fierce hawk eyes + hooked yellow raptor beak
            *fierce_eyes(228, 284, 172, w=30, h=17, iris="#facc15", sclera="#1e293b"),
            f'<path d="M242,188 L270,188 L256,220 Z" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 664:  # Scatterbug: charming tiny bug larva + giant square-pupiled eyes + fluffy white neck ruff + 3 head hairs
        s += [
            # Segmented dark caterpillar rear segments curling behind
            f'<ellipse cx="322" cy="346" rx="44" ry="36" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="288" cy="354" rx="48" ry="40" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="238" cy="356" rx="52" ry="42" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            cel_shadow("M358,338 C364,366 340,384 304,382 C332,374 350,360 352,338 Z", 0.22),
            # Little stubby bug feet underneath segments
            f'<circle cx="206" cy="394" r="13" fill="{c1}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="246" cy="398" r="13" fill="{c1}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="290" cy="396" r="13" fill="{c1}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="332" cy="388" r="12" fill="{c1}" stroke="{S}" stroke-width="6"/>',
            # Fluffy white powdered collar ruff circling neck!
            f'<path d="M168,288 C154,268 174,244 200,256 C216,238 244,240 256,254 C268,240 296,238 312,256 '
            f'C338,244 358,268 344,288 C354,312 328,332 302,320 C286,336 264,334 256,322 '
            f'C248,334 226,336 210,320 C184,332 158,312 168,288 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Three iconic spiky sensory hairs on top of head!
            f'<path d="M230,144 L210,94 M256,138 L256,84 M282,144 L302,94" stroke="{S}" stroke-width="9" stroke-linecap="round"/>',
            f'<circle cx="210" cy="94" r="7" fill="{c1}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="256" cy="84" r="7" fill="{c1}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="302" cy="94" r="7" fill="{c1}" stroke="{S}" stroke-width="4"/>',
            # Oversized round adorable larva head + pale face mask
            f'<circle cx="256" cy="212" r="78" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<ellipse cx="256" cy="222" rx="64" ry="52" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            cel_highlight(224, 160, 24, 11, -22, 0.28),
            # Signature big round eyes with quirky square-pixel white pupils!
            f'<circle cx="222" cy="212" r="24" fill="{eye}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="290" cy="212" r="24" fill="{eye}" stroke="{S}" stroke-width="5"/>',
            f'<rect x="212" y="202" width="18" height="18" rx="2" fill="#ffffff"/>',
            f'<rect x="280" y="202" width="18" height="18" rx="2" fill="#ffffff"/>',
            f'<rect x="218" y="208" width="7" height="7" fill="{eye}"/>',
            f'<rect x="286" y="208" width="7" height="7" fill="{eye}"/>',
            # Tiny smiling bug tooth-mouth
            f'<path d="M244,248 Q256,258 268,248" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 665:  # Spewpa: shrouded fluffy cocoon pupa + jagged fur cloak + colorful confetti specks + bright eyes peeking out
        s += [
            # Fluffy layered cocoon base resting on ground (broad, tufted, NOT a plain oval)
            f'<path d="M160,368 C134,328 140,256 172,216 C188,164 216,134 256,128 C296,134 324,164 340,216 '
            f'C372,256 378,328 352,368 C332,402 292,412 256,410 C220,412 180,402 160,368 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Spiky fur tufts protruding along cocoon sides & crown
            f'<polygon points="236,134 256,92 276,134" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="154,274 118,266 148,308" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="358,274 394,266 364,308" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="164,358 142,394 192,388" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="348,358 370,394 320,388" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            cel_shadow("M342,218 C370,264 370,336 334,380 C308,402 278,408 256,408 C306,396 340,348 342,248 Z", 0.18),
            # Shrouded dark inner face hood peeking from top-center of cocoon!
            f'<path d="M198,214 C202,162 224,146 256,146 C288,146 310,162 314,214 C310,256 284,266 256,266 C228,266 202,256 198,214 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Fluffy fur collar overlapping the chin of the face opening
            f'<path d="M188,244 Q216,274 242,256 Q256,274 270,256 Q296,274 324,244" fill="none" stroke="{c1}" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M188,244 Q216,274 242,256 Q256,274 270,256 Q296,274 324,244" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
            cel_highlight(218, 174, 18, 8, -20, 0.25),
            # Expressive boxy-glint eyes peeking from the dark hood
            f'<rect x="214" y="196" width="28" height="28" rx="7" fill="{eye}" stroke="{S}" stroke-width="4.5"/>',
            f'<rect x="270" y="196" width="28" height="28" rx="7" fill="{eye}" stroke="{S}" stroke-width="4.5"/>',
            f'<rect x="222" y="204" width="12" height="12" rx="2" fill="{S}"/>',
            f'<rect x="278" y="204" width="12" height="12" rx="2" fill="{S}"/>',
            f'<circle cx="225" cy="207" r="3.5" fill="#ffffff"/>',
            f'<circle cx="281" cy="207" r="3.5" fill="#ffffff"/>',
            # Colorful pixel confetti scales scattered across Spewpa's fluffy cocoon!
            f'<rect x="182" y="302" width="16" height="16" rx="3" fill="{c3}" stroke="{S}" stroke-width="3.5"/>',
            f'<rect x="246" y="318" width="18" height="18" rx="3" fill="#38bdf8" stroke="{S}" stroke-width="3.5"/>',
            f'<rect x="308" y="298" width="16" height="16" rx="3" fill="#facc15" stroke="{S}" stroke-width="3.5"/>',
            f'<rect x="212" y="352" width="15" height="15" rx="3" fill="#4ade80" stroke="{S}" stroke-width="3.5"/>',
            f'<rect x="284" y="350" width="15" height="15" rx="3" fill="{c3}" stroke="{S}" stroke-width="3.5"/>',
        ]
        return s

    if dex == 667:  # Litleo: feisty lion cub + fiery red forehead flame-tuft + round ears + cream paws/muzzle + red-tipped tail
        s += [
            # Curving lion cub tail with fiery red leaf-flame tuft
            f'<path d="M318,342 C368,334 396,294 388,248" fill="none" stroke="{c1}" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M318,342 C368,334 396,294 388,248" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round" opacity="0.35"/>',
            f'<path d="M388,248 C372,226 392,196 414,214 C424,238 408,262 388,248 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Sturdy lion cub legs with cream paws
            f'<path d="M188,326 L180,398 L216,398 L224,332 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M288,332 L296,398 L332,398 L324,326 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="198" cy="400" rx="22" ry="13" fill="{c3}" stroke="{S}" stroke-width="6.5"/>',
            f'<ellipse cx="314" cy="400" rx="22" ry="13" fill="{c3}" stroke="{S}" stroke-width="6.5"/>',
            # Plump cub body + cream belly
            f'<path d="M182,272 C170,322 194,368 256,368 C318,368 342,322 330,272 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="332" rx="44" ry="30" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            cel_shadow("M324,282 C336,326 314,362 256,366 C292,354 316,326 316,284 Z", 0.18),
            # Round bear-like lion cub ears with cream inner patches
            f'<circle cx="182" cy="166" r="32" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="182" cy="166" r="16" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="330" cy="166" r="32" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="330" cy="166" r="16" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            # Big expressive cub head + cream muzzle + signature fiery red forehead flame tuft!
            f'<ellipse cx="256" cy="222" rx="76" ry="66" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M226,162 C214,122 240,86 258,76 C268,98 286,98 292,126 C296,154 276,174 256,174 C238,174 228,168 226,162 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M244,154 C244,132 256,112 264,116 C272,130 272,152 256,158 Z" fill="#facc15"/>',
            f'<ellipse cx="256" cy="252" rx="46" ry="32" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            cel_highlight(222, 186, 18, 9, -22, 0.25),
            # Determined cub eyes + dark triangle nose + fierce little fangs
            *fierce_eyes(222, 290, 218, w=30, h=19, iris="#0f172a", sclera="#ffffff"),
            f'<polygon points="244,234 268,234 256,248" fill="#1e293b" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            f'<path d="M234,262 Q256,274 278,262" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 668:  # Pyroar (Male): regal fire lion + massive radiating crimson & gold kanji-flame mane + blue eyes
        s += [
            # Long sweeping lion tail with flame-shaped crimson tip
            f'<path d="M326,346 C382,340 416,294 402,240" fill="none" stroke="{c1}" stroke-width="14" stroke-linecap="round"/>',
            f'<polygon points="402,240 384,210 412,196 428,228 410,250" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Regal muscular lion legs grounded
            f'<path d="M188,314 L182,404 L220,404 L228,320 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M284,320 L292,404 L330,404 L324,314 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<ellipse cx="200" cy="404" rx="26" ry="13" fill="#fef3c7" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="312" cy="404" rx="26" ry="13" fill="#fef3c7" stroke="{S}" stroke-width="6"/>',
            # Powerful tawny lion body
            f'<path d="M178,256 C168,314 192,366 256,368 C320,366 344,314 334,256 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_shadow("M328,270 C338,320 314,362 256,366 C294,354 320,322 320,274 Z", 0.20),
            # ICONIC Pyroar Male Flame-Kanji Mane (radiating crimson & gold spikes!)
            f'<path d="M256,64 L286,118 L348,88 L334,148 L402,158 L356,204 L398,254 L336,262 L352,314 '
            f'L294,288 L256,332 L218,288 L160,314 L176,262 L114,254 L156,204 L110,158 L178,148 L164,88 L226,118 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Inner golden sunburst streaks inside the fiery mane
            f'<path d="M256,98 L276,140 L320,122 L308,166 L354,178 L320,210 L344,246 L300,248 '
            f'L256,294 L212,248 L168,246 L192,210 L158,178 L204,166 L192,122 L236,140 Z" '
            f'fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Noble lion head framed inside the blazing mane + round ears
            f'<circle cx="204" cy="164" r="22" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="308" cy="164" r="22" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<path d="M196,202 C194,162 220,144 256,144 C292,144 318,162 316,202 C314,244 288,266 256,266 C224,266 198,244 196,202 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="236" rx="40" ry="26" fill="#fef3c7" stroke="{S}" stroke-width="5"/>',
            cel_highlight(232, 168, 18, 9, -20, 0.25),
            # Piercing sky-blue lion eyes + black nose + regal smirk
            *fierce_eyes(226, 286, 198, w=30, h=17, iris=eye, sclera="#ffffff"),
            f'<polygon points="242,218 270,218 256,232" fill="#1e293b" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<path d="M234,246 Q256,258 278,246" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 669:  # Flabébé: delicate tiny white fairy perched atop a huge vibrant 5-petal blossom + pollen crown
        s += [
            # Giant lush 5-petal flower cushion supporting Flabébé!
            f'<ellipse cx="256" cy="316" rx="146" ry="74" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M256,316 C204,244 114,264 114,322 C114,368 186,386 256,356 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M256,316 C308,244 398,264 398,322 C398,368 326,386 256,356 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M256,324 C194,352 174,412 224,418 C252,418 258,392 256,368 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M256,324 C318,352 338,412 288,418 C260,418 254,392 256,368 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Golden glowing flower stamen center
            f'<ellipse cx="256" cy="318" rx="54" ry="30" fill="#facc15" stroke="{S}" stroke-width="6"/>',
            # Stem & leaf curling down from blossom
            f'<path d="M256,374 Q266,406 298,414" fill="none" stroke="{c3}" stroke-width="10" stroke-linecap="round"/>',
            # Flabébé's tiny green/purple leaf lower body hugging the stamen!
            f'<path d="M228,256 C224,294 238,322 256,326 C274,322 288,294 284,256 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Tiny white arms hugging the golden stamen
            f'<path d="M228,266 C204,274 202,298 224,302" fill="none" stroke="{c1}" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M228,266 C204,274 202,298 224,302" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round" opacity="0.4"/>',
            f'<path d="M284,266 C308,274 310,298 288,302" fill="none" stroke="{c1}" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M284,266 C308,274 310,298 288,302" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round" opacity="0.4"/>',
            # Sweeping elfin white fairy ears + yellow pollen crown
            f'<path d="M206,192 C164,174 148,194 176,216 C192,226 208,220 212,210 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M306,192 C348,174 364,194 336,216 C320,226 304,220 300,210 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="204" r="54" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            # Golden fluffy crown of pollen atop head + tiny stamen antenna
            f'<path d="M214,162 C216,136 242,134 256,144 C270,134 296,136 298,162 C282,174 230,174 214,162 Z" fill="#facc15" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M256,140 Q268,112 292,116" fill="none" stroke="{c3}" stroke-width="5.5" stroke-linecap="round"/>',
            f'<circle cx="294" cy="116" r="7" fill="#facc15" stroke="{S}" stroke-width="3.5"/>',
            cel_highlight(234, 180, 16, 8, -22, 0.30),
            # Sweet bead eyes + rosy pink blush cheeks + happy smile
            *cute_eyes(234, 278, 206, r=10, iris=eye, sclera="#ffffff", blush="#f472b6"),
            f'<path d="M244,226 Q256,236 268,226" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 671:  # Florges: regal flower-garden empress + massive crimson floral bouquet collar + flowing leafy gown
        s += [
            # Flowing emerald/purple leafy mermaid gown sweeping wide at the bottom!
            f'<path d="M224,254 C194,302 154,354 134,406 C192,418 240,404 256,396 C272,404 320,418 378,406 '
            f'C358,354 318,302 288,254 Z" fill="{c3}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M214,316 Q256,344 298,316 M184,366 Q256,396 328,366" fill="none" stroke="#ffffff" stroke-width="4.5" opacity="0.28" stroke-linecap="round"/>',
            cel_shadow("M284,264 C312,310 348,358 370,402 C332,408 296,400 264,392 C304,376 318,324 284,264 Z", 0.20),
            # Grand blooming floral bouquet collar fanning dramatically behind head & shoulders!
            f'<circle cx="156" cy="212" r="42" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="356" cy="212" r="42" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="182" cy="148" r="40" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="330" cy="148" r="40" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="122" r="42" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="196" cy="252" r="36" fill="{c2}" stroke="{S}" stroke-width="7.5"/>',
            f'<circle cx="316" cy="252" r="36" fill="{c2}" stroke="{S}" stroke-width="7.5"/>',
            # Golden floral centers & inner petal contours
            f'<circle cx="156" cy="212" r="14" fill="#facc15" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="356" cy="212" r="14" fill="#facc15" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="182" cy="148" r="13" fill="#facc15" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="330" cy="148" r="13" fill="#facc15" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="256" cy="122" r="14" fill="#facc15" stroke="{S}" stroke-width="4"/>',
            # Graceful porcelain-white upper torso & outstretched dancer arms
            f'<path d="M226,234 C222,272 232,298 256,304 C280,298 290,272 286,234 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M226,252 C192,262 174,284 168,304" fill="none" stroke="{c1}" stroke-width="16" stroke-linecap="round"/>',
            f'<path d="M286,252 C320,262 338,284 344,304" fill="none" stroke="{c1}" stroke-width="16" stroke-linecap="round"/>',
            # Serene white fairy head + sweeping ear-tendrils
            f'<path d="M214,194 C212,158 230,144 256,144 C282,144 300,158 298,194 C296,226 278,242 256,242 C234,242 216,226 214,194 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M218,162 Q256,146 294,162" fill="none" stroke="{c3}" stroke-width="8" stroke-linecap="round"/>',
            cel_highlight(238, 170, 14, 7, -20, 0.30),
            # Elegant serene eyes + delicate smile
            *cute_eyes(236, 276, 194, r=10, iris=eye, sclera="#ffffff"),
            f'<path d="M246,216 Q256,224 266,216" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 672:  # Skiddo: spirited mountain goat kid + leafy green neck/back bush + curved black horns + cream hooves
        s += [
            # Leafy green tail sprout
            f'<path d="M332,292 C368,280 388,250 374,230 C354,234 340,254 328,274 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Four agile brown goat legs with cream hooves
            f'<path d="M180,318 L172,398 L204,398 L212,324 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M224,328 L220,404 L250,404 L254,328 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M286,324 L292,404 L322,404 L318,324 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M322,314 L334,394 L362,394 L350,312 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<rect x="170" y="388" width="36" height="16" rx="5" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            f'<rect x="218" y="394" width="34" height="16" rx="5" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            f'<rect x="290" y="394" width="34" height="16" rx="5" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            f'<rect x="332" y="384" width="32" height="16" rx="5" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            # Sturdy brown kid torso + leafy green bush saddle & collar!
            f'<ellipse cx="268" cy="306" rx="88" ry="54" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M180,264 C172,226 204,206 238,224 C256,200 296,204 312,232 C340,224 362,250 344,278 '
            f'C328,296 292,294 274,280 C252,296 202,296 180,264 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_shadow("M348,294 C354,330 320,356 268,358 C306,348 336,326 340,296 Z", 0.18),
            # Curved little dark horns + floppy brown goat ears
            f'<path d="M174,158 C164,122 184,100 202,114 C194,132 194,148 196,162 Z" fill="#1e293b" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M234,158 C244,122 224,100 206,114 C214,132 214,148 212,162 Z" fill="#1e293b" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M150,192 C116,192 104,218 126,232 C142,234 156,220 162,206 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Expressive goat kid head + cream muzzle
            f'<ellipse cx="198" cy="204" rx="58" ry="52" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<ellipse cx="184" cy="230" rx="34" ry="22" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            cel_highlight(182, 174, 18, 9, -20, 0.28),
            *cute_eyes(174, 224, 198, r=12.5, iris=eye, sclera="#ffffff"),
            f'<path d="M172,232 Q184,242 198,232" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 673:  # Gogoat: majestic mountain ram + sweeping handlebar horns + thick lush foliage mane & beard
        s += [
            # Leafy green tail
            f'<path d="M352,290 C392,276 414,244 398,222 C376,226 360,248 346,272 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Powerful dark-hooved mountain legs
            f'<path d="M174,306 L166,406 L204,406 L214,316 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M224,318 L220,410 L254,410 L260,322 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M294,316 L298,410 L332,410 L328,314 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M332,304 L344,402 L378,402 L364,302 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<rect x="164" y="392" width="42" height="18" rx="5" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<rect x="218" y="396" width="38" height="18" rx="5" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<rect x="296" y="396" width="38" height="18" rx="5" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<rect x="342" y="388" width="38" height="18" rx="5" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            # Heavy athletic ram body
            f'<ellipse cx="274" cy="296" rx="102" ry="60" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            cel_shadow("M368,284 C376,326 334,354 274,354 C318,342 354,318 358,286 Z", 0.20),
            # Massive lush emerald foliage mane draped across chest, neck & back saddle!
            f'<path d="M148,252 C132,204 166,170 212,188 C236,162 288,166 310,198 C348,194 378,226 356,262 '
            f'C344,294 298,296 270,278 C244,306 184,304 164,282 C152,276 150,264 148,252 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M188,214 Q236,244 294,218 M178,256 Q234,278 308,254" fill="none" stroke="{S}" stroke-width="4.5" opacity="0.35" stroke-linecap="round"/>',
            # ICONIC giant sweeping handlebar ram horns curving far back!
            f'<path d="M174,148 C154,96 206,66 264,88 C294,102 314,126 302,148 C288,154 276,136 264,124 '
            f'C234,102 194,108 194,152 Z" fill="{c3}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M214,148 C208,104 252,82 308,108 C334,122 346,144 334,162 C320,166 308,150 296,138 '
            f'C268,118 232,120 232,154 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Proud noble ram head + leafy chin beard
            f'<path d="M132,216 C126,174 156,144 198,144 C236,144 256,172 250,212 C244,246 210,262 174,258 C144,254 134,238 132,216 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="156,252 178,292 204,256" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            cel_highlight(172, 168, 18, 9, -22, 0.25),
            # Fierce glowing crimson ram eyes + strong muzzle
            *fierce_eyes(156, 212, 194, w=28, h=16, iris=eye, sclera="#fef08a"),
            f'<path d="M150,228 Q174,240 198,228" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 674:  # Pancham: spunky baby panda + dark shoulder vest/ears + cheeky scowl + green bamboo leaf in mouth!
        s += [
            # Round cute panda tail peeking behind
            f'<circle cx="322" cy="356" r="20" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            # Chubby dark panda legs grounded wide in tough stance
            f'<path d="M196,342 C182,374 188,406 218,406 C242,406 246,380 242,348 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M316,342 C330,374 324,406 294,406 C270,406 266,380 270,348 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Plump panda torso (dark shoulder-cape + cream lower belly)
            f'<path d="M192,272 C180,322 196,374 256,376 C316,374 332,322 320,272 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M188,272 C188,308 214,322 256,318 C298,322 324,308 324,272 C314,254 288,248 256,248 C224,248 198,254 188,272 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            cel_shadow("M316,288 C324,334 304,368 256,372 C288,362 308,334 308,292 Z", 0.16),
            # Tough little dark panda arms raised ready to spar!
            f'<path d="M194,278 C154,282 140,312 162,332 C180,340 202,326 208,304 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M318,278 C358,282 372,312 350,332 C332,340 310,326 304,304 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Round dark panda ears + cheeky hair tuft on crown
            f'<circle cx="182" cy="146" r="30" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="330" cy="146" r="30" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M236,136 C234,104 258,92 270,114 C280,104 294,116 284,136 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Big cream-white round panda head
            f'<ellipse cx="256" cy="204" rx="78" ry="68" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_highlight(224, 162, 24, 11, -22, 0.28),
            # Iconic slanted dark panda eye patches!
            f'<ellipse cx="218" cy="202" rx="26" ry="20" transform="rotate(-16 218 202)" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="294" cy="202" rx="26" ry="20" transform="rotate(16 294 202)" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            # Fierce cute glaring eyes inside the dark patches
            *fierce_eyes(218, 294, 202, w=26, h=14, iris=eye, sclera="#ffffff"),
            # Dark panda nose + cheeky scowl + ICONIC green bamboo leaf sticking out of mouth!
            f'<ellipse cx="256" cy="222" rx="11" ry="8" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            f'<path d="M236,242 Q256,232 276,242" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
            f'<path d="M266,240 L318,226" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
            f'<path d="M294,232 C314,204 352,202 362,226 C346,244 314,248 294,232 Z" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M300,232 Q328,220 352,224" fill="none" stroke="{S}" stroke-width="3.5" opacity="0.55"/>',
        ]
        return s

    if dex == 676:  # Furfrou: aristocratic fluffy white poodle + long dark muzzle + sculpted cloud-fluff mane & pom-tail
        s += [
            # Fluffy poodle pom-pom tail held high
            f'<path d="M332,300 C366,292 384,264 374,242" fill="none" stroke="{c2}" stroke-width="11" stroke-linecap="round"/>',
            f'<path d="M356,242 C346,216 376,196 396,212 C416,216 416,246 396,256 C384,270 358,262 356,242 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Graceful slender dark poodle legs with fluffy ankle puffs!
            f'<path d="M196,310 L188,404 L214,404 L222,316 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M298,310 L306,404 L332,404 L324,316 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<circle cx="200" cy="368" r="22" fill="{c1}" stroke="{S}" stroke-width="6.5"/>',
            f'<circle cx="318" cy="368" r="22" fill="{c1}" stroke="{S}" stroke-width="6.5"/>',
            # Billowing snow-white poodle coat across torso & chest
            f'<path d="M174,274 C156,248 168,210 202,212 C222,190 278,190 302,216 C340,214 358,250 342,282 '
            f'C356,314 328,346 294,336 C276,354 236,354 218,336 C184,346 158,312 174,274 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_shadow("M340,256 C352,296 330,336 288,338 C316,326 334,296 332,262 Z", 0.16),
            # Long drooping fluffy poodle ears framing head
            f'<path d="M204,158 C164,162 150,218 166,256 C184,266 208,242 214,202 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M276,158 C316,162 330,218 314,256 C296,266 272,242 266,202 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Sleek dark hound head + long refined snout + towering fluffy topknot!
            f'<path d="M188,162 C180,118 214,88 248,104 C266,86 300,104 294,142 C310,162 290,188 264,182 '
            f'C244,192 204,188 188,162 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M198,176 C198,154 222,148 250,152 C276,154 290,168 286,196 C282,226 254,242 222,238 '
            f'C194,234 180,218 182,202 C184,190 194,184 198,176 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_highlight(232, 120, 22, 10, -20, 0.30),
            # Aristocratic sharp crimson eyes + pointed nose
            *fierce_eyes(214, 266, 184, w=26, h=14, iris=eye, sclera="#fef08a"),
            f'<circle cx="192" cy="210" r="8" fill="{S}"/>',
            f'<path d="M196,222 Q226,232 254,222" fill="none" stroke="{c3}" stroke-width="4" stroke-linecap="round"/>',
        ]
        return s

    if dex == 677:  # Espurr: tiny wide-eyed psychic kitten + folded flap ears hiding psychic orbs + blank thousand-yard stare!
        s += [
            # Curled kitten tail behind left side
            f'<path d="M306,368 C356,374 380,334 362,302 C346,294 334,316 336,336 C332,350 318,354 304,354 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Small tidy kitten feet
            f'<ellipse cx="222" cy="396" rx="22" ry="15" fill="{c3}" stroke="{S}" stroke-width="7.5"/>',
            f'<ellipse cx="290" cy="396" rx="22" ry="15" fill="{c3}" stroke="{S}" stroke-width="7.5"/>',
            # Compact slender kitten body + fluffy purple chest-tuft collar
            f'<path d="M210,276 C198,324 206,384 256,388 C306,384 314,324 302,276 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M212,282 C226,314 244,324 256,326 C268,324 286,314 300,282 C282,294 230,294 212,282 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            cel_shadow("M298,288 C308,334 298,378 256,384 C282,374 294,338 292,292 Z", 0.16),
            # Cute front paws held neatly together
            f'<ellipse cx="222" cy="336" rx="16" ry="20" transform="rotate(14 222 336)" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="290" cy="336" rx="16" ry="20" transform="rotate(-14 290 336)" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            # ICONIC thick folded-over flap ears (covering Espurr's psychic organs!)
            f'<path d="M196,162 C172,118 134,114 134,158 C134,196 164,218 190,214 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M148,158 C148,184 166,198 184,198" fill="none" stroke="{c2}" stroke-width="9" stroke-linecap="round"/>',
            f'<path d="M316,162 C340,118 378,114 378,158 C378,196 348,218 322,214 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M364,158 C364,184 346,198 328,198" fill="none" stroke="{c2}" stroke-width="9" stroke-linecap="round"/>',
            # Large round fluffy kitten head + twin crown fur tufts
            f'<path d="M238,144 L244,108 L260,136 L274,112 L276,144 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="212" rx="76" ry="68" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_highlight(224, 166, 24, 11, -22, 0.28),
            # SIGNATURE ESPURR WIDE BLANK PSYCHIC STARE (huge round colored sclera + pinpoint dark pupil!)
            f'<circle cx="220" cy="214" r="24" fill="{eye}" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="292" cy="214" r="24" fill="{eye}" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="220" cy="214" r="14" fill="#ffffff" opacity="0.28"/>',
            f'<circle cx="292" cy="214" r="14" fill="#ffffff" opacity="0.28"/>',
            f'<circle cx="220" cy="214" r="7" fill="{S}"/>',
            f'<circle cx="292" cy="214" r="7" fill="{S}"/>',
            f'<circle cx="212" cy="204" r="5" fill="#ffffff"/>',
            f'<circle cx="284" cy="204" r="5" fill="#ffffff"/>',
            # Tiny blank cat "w" mouth
            f'<path d="M242,246 Q249,254 256,246 Q263,254 270,246" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 679:  # Honedge: possessed royal sword + ornate bronze-gold hilt + single glowing eye + flowing cloth sash-hand
        s += [
            # Flowing ghostly cloth tassel-ribbon curving like an ethereal arm with tassel fingers!
            f'<path d="M242,102 C170,74 110,126 128,194 C144,248 118,302 152,340 C172,354 192,334 180,312 '
            f'C164,284 176,232 162,188 C154,152 184,118 242,130 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M142,326 L122,358 M156,336 L146,368 M172,334 L172,366" stroke="{c2}" stroke-width="9" stroke-linecap="round"/>',
            f'<path d="M142,326 L122,358 M156,336 L146,368 M172,334 L172,366" stroke="{S}" stroke-width="3.5" stroke-linecap="round" opacity="0.5"/>',
            # Gleaming broad double-edged sword blade angled dramatically!
            f'<polygon points="228,186 284,186 290,348 256,422 222,348" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Central blade fuller ridge & metallic cel-shading bevel
            f'<polygon points="256,186 284,186 290,348 256,422" fill="#000000" opacity="0.16"/>',
            f'<line x1="256" y1="196" x2="256" y2="394" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
            # Runic scroll bands on blade/sheath
            f'<path d="M230,264 Q256,278 282,264 M228,312 Q256,326 284,312" fill="none" stroke="{c3}" stroke-width="6.5" stroke-linecap="round"/>',
            f'<path d="M242,208 L238,256" stroke="#ffffff" stroke-width="6" opacity="0.40" stroke-linecap="round"/>',
            # Ornate golden crossguard & pommel!
            f'<path d="M174,174 C194,154 224,158 256,162 C288,158 318,154 338,174 C324,202 292,204 256,200 C220,204 188,202 174,174 Z" fill="{c3}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<rect x="240" y="98" width="32" height="66" rx="8" fill="{c3}" stroke="{S}" stroke-width="7.5"/>',
            f'<circle cx="256" cy="92" r="22" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            # Glowing single gem eye set directly in the center of the crossguard!
            f'<circle cx="256" cy="180" r="24" fill="{c2}" stroke="{S}" stroke-width="6.5"/>',
            f'<circle cx="256" cy="180" r="15" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="256" cy="180" r="6" fill="{S}"/>',
            f'<circle cx="249" cy="173" r="4.5" fill="#ffffff"/>',
        ]
        return s

    if dex == 680:  # Doublade: twin crossed royal swords + twin flowing pink/red cloth sashes + glowing guard eyes
        s += [
            # Twin flowing cloth ribbons trailing symmetrically from each pommel!
            f'<path d="M148,118 C92,118 76,184 106,246 C122,282 104,328 134,352 C152,354 156,326 142,302 '
            f'C128,272 140,224 128,188 C122,162 136,144 162,140 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M364,118 C420,118 436,184 406,246 C390,282 408,328 378,352 C360,354 356,326 370,302 '
            f'C384,272 372,224 384,188 C390,162 376,144 350,140 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Back blade (angled top-left to bottom-right)
            f'<g transform="rotate(-28 256 264)">'
            f'<polygon points="234,176 278,176 282,344 256,412 230,344" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>'
            f'<polygon points="256,176 278,176 282,344 256,412" fill="#000000" opacity="0.18"/>'
            f'<line x1="256" y1="188" x2="256" y2="386" stroke="{S}" stroke-width="4.5"/>'
            f'<path d="M192,166 C210,150 236,154 256,158 C276,154 302,150 320,166 C308,190 282,192 256,188 C230,192 204,190 192,166 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>'
            f'<rect x="244" y="102" width="24" height="58" rx="6" fill="{c3}" stroke="{S}" stroke-width="7"/>'
            f'<circle cx="256" cy="96" r="18" fill="{c3}" stroke="{S}" stroke-width="7"/>'
            f'<circle cx="256" cy="172" r="19" fill="{c2}" stroke="{S}" stroke-width="5.5"/>'
            f'<circle cx="256" cy="172" r="11" fill="{eye}"/>'
            f'<circle cx="256" cy="172" r="4.5" fill="{S}"/>'
            f'<circle cx="251" cy="167" r="3.5" fill="#ffffff"/>'
            f'</g>',
            # Front blade (angled top-right to bottom-left, crossing in iconic X!)
            f'<g transform="rotate(28 256 264)">'
            f'<polygon points="234,176 278,176 282,344 256,412 230,344" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>'
            f'<polygon points="256,176 278,176 282,344 256,412" fill="#000000" opacity="0.18"/>'
            f'<line x1="256" y1="188" x2="256" y2="386" stroke="{S}" stroke-width="4.5"/>'
            f'<path d="M192,166 C210,150 236,154 256,158 C276,154 302,150 320,166 C308,190 282,192 256,188 C230,192 204,190 192,166 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>'
            f'<rect x="244" y="102" width="24" height="58" rx="6" fill="{c3}" stroke="{S}" stroke-width="7"/>'
            f'<circle cx="256" cy="96" r="18" fill="{c3}" stroke="{S}" stroke-width="7"/>'
            f'<circle cx="256" cy="172" r="19" fill="{c2}" stroke="{S}" stroke-width="5.5"/>'
            f'<circle cx="256" cy="172" r="11" fill="{eye}"/>'
            f'<circle cx="256" cy="172" r="4.5" fill="{S}"/>'
            f'<circle cx="251" cy="167" r="3.5" fill="#ffffff"/>'
            f'</g>',
            # Central ornate mounting plaque where blades cross
            f'<polygon points="256,236 284,264 256,292 228,264" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 681:  # Aegislash: royal spectral sword & ornate round shield + purple/red ribbon arms + crowned hilt + glaring eye
        s += [
            # Flowing spectral purple/crimson ribbon-arms curving outward & holding the royal shield!
            f'<path d="M214,226 C138,202 88,248 112,306 C130,342 174,344 202,318 C178,308 158,284 166,262 C176,242 204,244 224,250 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M298,226 C374,202 424,248 400,306 C382,342 338,344 310,318 C334,308 354,284 346,262 C336,242 308,244 288,250 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Broad steel-and-gold double-edged sword blade extending downward
            f'<polygon points="222,196 290,196 298,354 256,426 214,354" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="236,216 276,216 280,346 256,396 232,346" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Royal spiked gold crown-pommel at top!
            f'<path d="M216,138 L200,88 L236,114 L256,74 L276,114 L312,88 L296,138 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M188,162 C210,136 302,136 324,162 L306,204 L206,204 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Narrow visor slit + glowing single royal eye!
            f'<path d="M204,174 L308,174 L292,196 L220,196 Z" fill="#0f172a" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="184" rx="22" ry="11" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="256" cy="184" r="6" fill="{S}"/>',
            f'<circle cx="250" cy="180" r="3.5" fill="#ffffff"/>',
            # Iconic Ornate Royal Round Shield held in front of lower blade!
            f'<circle cx="256" cy="306" r="82" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="306" r="64" fill="{c3}" stroke="{S}" stroke-width="6.5"/>',
            f'<circle cx="256" cy="306" r="44" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            # Crossed golden royal fleur-emblem on shield face
            f'<path d="M256,244 L256,368 M194,306 L318,306" stroke="{c1}" stroke-width="11" stroke-linecap="round"/>',
            f'<circle cx="256" cy="306" r="18" fill="{c1}" stroke="{S}" stroke-width="5.5"/>',
            cel_highlight(224, 266, 22, 10, -28, 0.30),
        ]
        return s

    if dex == 682:  # Spritzee: floating fluffy pink perfume bird + curved white plague-doctor mask beak + wide ears + ruby eyes
        s += [
            # Fluffy rose-pink tail puff behind lower body
            f'<path d="M214,352 C194,386 224,412 256,396 C288,412 318,386 298,352 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Two delicate dark bird legs dangling while floating
            f'<path d="M234,366 L226,406 M226,406 L212,414 M226,406 L236,416" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
            f'<path d="M278,366 L286,406 M286,406 L276,416 M286,406 L300,414" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
            # Fluffy small rose-tipped floating wings flapping at sides
            f'<path d="M174,268 C116,246 92,286 126,322 C148,338 176,328 190,308 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M116,284 C104,298 118,322 142,324 C138,304 130,290 116,284 Z" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<path d="M338,268 C396,246 420,286 386,322 C364,338 336,328 322,308 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M396,284 C408,298 394,322 370,324 C374,304 382,290 396,284 Z" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            # Round cloud-like fluffy pink perfume body + head
            f'<path d="M168,266 C158,214 186,162 256,160 C326,162 354,214 344,266 C352,318 318,370 256,370 C194,370 160,318 168,266 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Curled plume tuft on top of head + sweeping fluffy ear plumes
            f'<path d="M240,162 C230,114 268,94 282,126 C290,146 276,164 256,164 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M188,186 C150,152 132,184 156,214 C168,224 184,220 192,208 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M324,186 C362,152 380,184 356,214 C344,224 328,220 320,208 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            cel_shadow("M340,256 C348,314 316,364 256,366 C298,354 328,316 330,262 Z", 0.16),
            cel_highlight(222, 194, 24, 11, -22, 0.28),
            # SIGNATURE white plague-doctor masquerade beak-mask!
            f'<path d="M214,234 C224,212 288,212 298,234 C294,256 276,272 256,294 C236,272 218,256 214,234 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M234,252 Q256,274 278,252" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
            # Large expressive ruby eyes with lashes
            *cute_eyes(214, 298, 224, r=17, iris=eye, sclera="#ffffff"),
            f'<path d="M194,212 L182,202 M318,212 L330,202" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 684:  # Swirlix: floating cotton-candy fluff pup + stubby pink ears/feet + cheerful tongue sticking out!
        s += [
            # Tiny stubby pink paws peeking from bottom of fluff cloud
            f'<ellipse cx="216" cy="378" rx="22" ry="16" fill="{c2}" stroke="{S}" stroke-width="7.5"/>',
            f'<ellipse cx="296" cy="378" rx="22" ry="16" fill="{c2}" stroke="{S}" stroke-width="7.5"/>',
            # Floppy rounded cotton-candy ears at top corners
            f'<path d="M188,162 C152,134 128,164 152,196 C166,208 184,204 194,190 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M324,162 C360,134 384,164 360,196 C346,208 328,204 318,190 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Big billowing cotton-candy cloud body (scalloped multi-lobe silhouette, NOT a circle!)
            f'<path d="M148,258 C126,220 152,166 196,166 C216,130 296,130 316,166 C360,166 386,220 364,258 '
            f'C388,302 356,358 310,356 C288,382 224,382 202,356 C156,358 124,302 148,258 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Swirled top fluff curl!
            f'<path d="M236,144 C236,108 274,98 286,126 C290,144 274,154 256,148" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linecap="round" stroke-linejoin="round"/>',
            cel_shadow("M358,250 C376,294 352,350 306,354 C288,376 256,376 256,376 C306,364 344,322 350,256 Z", 0.14),
            cel_highlight(212, 184, 30, 14, -22, 0.36),
            # Soft interior cotton-candy cloud swirl curves
            f'<path d="M168,266 Q192,286 210,268 M302,268 Q320,286 344,266" fill="none" stroke="{c2}" stroke-width="6" opacity="0.45" stroke-linecap="round"/>',
            # Inner rosy face patch
            f'<ellipse cx="256" cy="256" rx="68" ry="52" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            # Bright cute eyes + happy little pink tongue sticking out!
            *cute_eyes(224, 288, 246, r=14, iris=eye, sclera="#ffffff", blush=c2),
            f'<path d="M236,274 Q256,284 276,274" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
            f'<path d="M244,278 C242,304 270,304 268,278 Z" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<line x1="256" y1="280" x2="256" y2="294" stroke="{S}" stroke-width="3.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 685:  # Slurpuff: joyful meringue-pastry pup + swirled whipped-cream hair-bun + cherry + tiered pink cupcake dress
        s += [
            # Plump frosting feet
            f'<ellipse cx="212" cy="396" rx="28" ry="18" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="300" cy="396" rx="28" ry="18" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            # Tiered strawberry-frosting cupcake dress & lower body!
            f'<path d="M174,316 C158,358 176,392 214,386 C234,398 278,398 298,386 C336,392 354,358 338,316 '
            f'C328,274 294,256 256,256 C218,256 184,274 174,316 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Whipped cream scalloped collar & belly trim
            f'<path d="M180,310 Q206,336 232,316 Q256,338 280,316 Q306,336 332,310" fill="none" stroke="{c1}" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M180,310 Q206,336 232,316 Q256,338 280,316 Q306,336 332,310" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
            cel_shadow("M334,314 C346,354 328,386 296,386 C318,370 330,342 328,316 Z", 0.18),
            # Happy stubby frosting arms waving!
            f'<path d="M182,276 C140,262 126,288 148,308 C164,316 182,308 190,296 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M330,276 C372,262 386,288 364,308 C348,316 330,308 322,296 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Cherry-red chest bow!
            f'<polygon points="256,284 226,268 228,298" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="256,284 286,268 284,298" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="284" r="9" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            # Round meringue head + pink frosting ears + towering swirled cupcake crown + cherry on top!
            f'<ellipse cx="182" cy="184" rx="28" ry="22" transform="rotate(-24 182 184)" fill="{c2}" stroke="{S}" stroke-width="7.5"/>',
            f'<ellipse cx="330" cy="184" rx="28" ry="22" transform="rotate(24 330 184)" fill="{c2}" stroke="{S}" stroke-width="7.5"/>',
            f'<ellipse cx="256" cy="214" rx="70" ry="58" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            # Swirled pink frosting bouffant atop head + shiny red cherry!
            f'<path d="M196,174 C188,136 226,118 256,122 C286,118 324,136 316,174 C296,188 216,188 196,174 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M216,134 C224,104 288,104 296,134" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="100" r="18" fill="{c3}" stroke="{S}" stroke-width="6.5"/>',
            cel_highlight(248, 94, 6, 4, -20, 0.45),
            # Happy eyes + goofy protruding tongue!
            *cute_eyes(226, 286, 210, r=13, iris=eye, sclera="#ffffff", blush=c2),
            f'<path d="M236,238 Q256,248 276,238" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
            f'<path d="M244,242 C242,268 270,268 268,242 Z" fill="{c3}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 686:  # Inkay: adorable floating neon squid + scalloped glowing-orb umbrella mantle + wavy dangling tentacles
        s += [
            # Wavy curling squid tentacles fanning gracefully below!
            f'<path d="M204,316 C174,344 156,384 184,408 C202,404 202,374 222,344 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M308,316 C338,344 356,384 328,408 C310,404 310,374 290,344 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M232,326 C218,364 218,402 242,414 C256,406 254,372 252,336 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M280,326 C294,364 294,402 270,414 C256,406 258,372 260,336 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Soft white lower squid head/body
            f'<path d="M188,248 C184,304 208,342 256,344 C304,342 328,304 324,248 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_shadow("M318,256 C322,304 298,338 256,340 C288,330 310,302 310,258 Z", 0.15),
            # Iconic umbrella-shaped blue/amber mantle cap with fluted wavy edge & twin upper fins!
            f'<path d="M214,126 C188,88 158,108 182,152 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M298,126 C324,88 354,108 330,152 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M150,248 C144,174 188,116 256,114 C324,116 368,174 362,248 '
            f'Q336,274 312,248 Q284,274 256,248 Q228,274 200,248 Q174,274 150,248 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(222, 152, 26, 12, -24, 0.30),
            # Signature glowing yellow bioluminescent flashing orbs on the mantle!
            f'<circle cx="216" cy="196" r="16" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="296" cy="196" r="16" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="256" cy="166" r="15" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="212" cy="192" r="5" fill="#ffffff" opacity="0.6"/>',
            f'<circle cx="292" cy="192" r="5" fill="#ffffff" opacity="0.6"/>',
            f'<circle cx="252" cy="162" r="5" fill="#ffffff" opacity="0.6"/>',
            # Cute big expressive squid eyes + tiny hooked pink beak
            *cute_eyes(222, 290, 286, r=15, iris=eye, sclera="#ffffff"),
            f'<polygon points="246,304 266,304 256,320" fill="#f472b6" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 687:  # Malamar: sinister upside-down hypnotic squid + wide sweeping blade-tentacles + glowing yellow belly orbs
        s += [
            # Wide sweeping razor-edged side fin-arms (iconic Malamar menacing silhouette!)
            f'<path d="M196,238 C126,204 72,232 68,284 C98,274 134,282 174,312 L198,286 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M316,238 C386,204 440,232 444,284 C414,274 378,282 338,312 L314,286 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M84,264 Q134,254 182,276" fill="none" stroke="{c3}" stroke-width="6.5" stroke-linecap="round"/>',
            f'<path d="M428,264 Q378,254 330,276" fill="none" stroke="{c3}" stroke-width="6.5" stroke-linecap="round"/>',
            # Lower mantle dress + twin sharp lower tail-fins
            f'<path d="M214,344 L176,416 L240,392 L256,422 L272,392 L336,416 L298,344 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M194,386 L236,374 M318,386 L276,374" stroke="{c3}" stroke-width="5.5" stroke-linecap="round"/>',
            # Towering upside-down tapered squid body + pink collar
            f'<path d="M188,228 C178,296 196,364 256,386 C316,364 334,296 324,228 C316,184 290,164 256,164 C222,164 196,184 188,228 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_shadow("M318,236 C328,298 310,356 256,380 C292,356 314,302 312,240 Z", 0.22),
            # Signature glowing hypnotic yellow belly pads!
            f'<ellipse cx="256" cy="274" rx="34" ry="18" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            f'<ellipse cx="256" cy="316" rx="28" ry="15" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            f'<ellipse cx="256" cy="352" rx="18" ry="11" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            # Upside-down wavy crown of tentacles flaring from head like evil hair!
            f'<path d="M212,168 C178,128 154,104 176,84 C202,94 218,124 234,152 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M300,168 C334,128 358,104 336,84 C310,94 294,124 278,152 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M234,156 C224,104 240,72 256,66 C272,72 288,104 278,156 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Pale hypnotic face panel + sharp glaring eyes + yellow beak
            f'<path d="M206,192 C214,162 298,162 306,192 C302,232 280,248 256,248 C232,248 210,232 206,192 Z" fill="#f8fafc" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            *fierce_eyes(228, 284, 198, w=28, h=15, iris="#dc2626", sclera=eye),
            f'<polygon points="244,218 268,218 256,238" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
        ]
        return s
