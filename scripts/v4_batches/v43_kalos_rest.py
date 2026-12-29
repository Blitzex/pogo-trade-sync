"""
High-craft v4.3 cel-shaded SVG upgrades for ALL 46 remaining Kalos Pokémon (#650–#721):

  #650 Chespin, #651 Quilladin, #652 Chesnaught, #653 Fennekin, #654 Braixen,
  #655 Delphox, #663 Talonflame, #666 Vivillon, #670 Floette, #675 Pangoro,
  #678 Meowstic, #683 Aromatisse, #688 Binacle, #689 Barbaracle, #690 Skrelp,
  #691 Dragalge, #692 Clauncher, #693 Clawitzer, #694 Helioptile, #695 Heliolisk,
  #696 Tyrunt, #697 Tyrantrum, #698 Amaura, #699 Aurorus, #700 Sylveon,
  #701 Hawlucha, #702 Dedenne, #703 Carbink, #704 Goomy, #705 Sliggoo,
  #706 Goodra, #707 Klefki, #708 Phantump, #709 Trevenant, #710 Pumpkaboo,
  #711 Gourgeist, #712 Bergmite, #713 Avalugg, #714 Noibat, #715 Noivern,
  #716 Xerneas, #717 Yveltal, #718 Zygarde, #719 Diancie, #720 Hoopa,
  #721 Volcanion.

Every species satisfies SVG_QUALITY_RULES.md: >= 14 anatomical primitives,
>= 5 curved paths/polygons, cel-shading shadows + specular highlights,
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
V43_PALETTE_OVERRIDES_KALOS_REST: Dict[int, dict] = {
    650: {"curated": True, "np": ("#1c3820","#c49a6c","#22c55e","#ea580c","#3b2314"), "sp": ("#3a1f1c","#9a482d","#b91c1c","#f97316","#3b2314")},
    651: {"curated": True, "np": ("#1f381c","#84cc16","#16a34a","#b47b4e","#3b2314"), "sp": ("#3b201c","#b94a3b","#7f1d1d","#c27849","#3b2314")},
    652: {"curated": True, "np": ("#1e3620","#f1f5f9","#16a34a","#b45309","#dc2626"), "sp": ("#2c361c","#5c7c2c","#991b1b","#c2410c","#facc15")},
    653: {"curated": True, "np": ("#3a3014","#fde047","#f97316","#fef9c3","#ea580c"), "sp": ("#242838","#cbd5e1","#dc2626","#f8fafc","#ef4444")},
    654: {"curated": True, "np": ("#3a2d16","#facc15","#f8fafc","#ef4444","#dc2626"), "sp": ("#2c1c42","#9333ea","#e2e8f0","#dc2626","#ef4444")},
    655: {"curated": True, "np": ("#3d1e18","#dc2626","#facc15","#f97316","#dc2626"), "sp": ("#2a1a40","#6d28d9","#cbd5e1","#ef4444","#ef4444")},
    663: {"curated": True, "np": ("#3d1a18","#dc2626","#475569","#facc15","#facc15"), "sp": ("#3d2216","#ea580c","#92400e","#fde047","#fde047")},
    666: {"curated": True, "np": ("#3d2232","#334155","#f472b6","#fbcfe8","#f8fafc"), "sp": ("#3d2434","#f8fafc","#f472b6","#fbcfe8","#1e293b")},
    670: {"curated": True, "np": ("#3d2026","#f8fafc","#ef4444","#22c55e","#1e293b"), "sp": ("#2b1e40","#f8fafc","#ef4444","#7e22ce","#3b82f6")},
    675: {"curated": True, "np": ("#22242c","#1e293b","#f8fafc","#22c55e","#facc15"), "sp": ("#33221c","#78350f","#f8fafc","#4ade80","#fde047")},
    678: {"curated": True, "np": ("#182a45","#1e3a8a","#f8fafc","#38bdf8","#22c55e"), "sp": ("#3a3014","#eab308","#f8fafc","#fef08a","#16a34a")},
    683: {"curated": True, "np": ("#3d2032","#f472b6","#a855f7","#facc15","#dc2626"), "sp": ("#2b1c40","#9333ea","#f472b6","#fde047","#dc2626")},
    688: {"curated": True, "np": ("#36281c","#c48a54","#38bdf8","#f97316","#f8fafc"), "sp": ("#1c3828","#c48a54","#22c55e","#ec4899","#f8fafc")},
    689: {"curated": True, "np": ("#332820","#64748b","#38bdf8","#f97316","#f8fafc"), "sp": ("#1c3824","#57534e","#22c55e","#ec4899","#f8fafc")},
    690: {"curated": True, "np": ("#2c2036","#9333ea","#8c5a32","#d8b4fe","#ef4444"), "sp": ("#261c40","#7c3aed","#4c1d95","#facc15","#ef4444")},
    691: {"curated": True, "np": ("#2c1e36","#7e22ce","#8c5e35","#ef4444","#facc15"), "sp": ("#183834","#a855f7","#2dd4bf","#f43f5e","#facc15")},
    692: {"curated": True, "np": ("#162e45","#38bdf8","#1e3a8a","#facc15","#1e293b"), "sp": ("#3d1c1c","#ef4444","#991b1b","#facc15","#1e293b")},
    693: {"curated": True, "np": ("#162a45","#2563eb","#1e293b","#facc15","#38bdf8"), "sp": ("#3d1a1c","#dc2626","#1e293b","#facc15","#f97316")},
    694: {"curated": True, "np": ("#3a3014","#facc15","#1e293b","#f97316","#38bdf8"), "sp": ("#3d1c1c","#ef4444","#1e293b","#facc15","#38bdf8")},
    695: {"curated": True, "np": ("#3a2e14","#facc15","#1e293b","#f97316","#38bdf8"), "sp": ("#3d1c1c","#dc2626","#1e293b","#facc15","#38bdf8")},
    696: {"curated": True, "np": ("#36241c","#9a5b32","#f97316","#f8fafc","#dc2626"), "sp": ("#162c45","#2563eb","#1e3a8a","#f8fafc","#f97316")},
    697: {"curated": True, "np": ("#3d1a1c","#dc2626","#facc15","#f8fafc","#f97316"), "sp": ("#162845","#2563eb","#cbd5e1","#f8fafc","#facc15")},
    698: {"curated": True, "np": ("#162f45","#7dd3fc","#f472b6","#2563eb","#1d4ed8"), "sp": ("#242938","#f8fafc","#38bdf8","#60a5fa","#0284c7")},
    699: {"curated": True, "np": ("#162d45","#38bdf8","#f472b6","#facc15","#0284c7"), "sp": ("#242938","#f8fafc","#38bdf8","#c084fc","#0284c7")},
    700: {"curated": True, "np": ("#3d2434","#f8fafc","#f472b6","#38bdf8","#0284c7"), "sp": ("#162f45","#f8fafc","#38bdf8","#f472b6","#ec4899")},
    701: {"curated": True, "np": ("#1c3824","#f8fafc","#dc2626","#16a34a","#facc15"), "sp": ("#261e36","#334155","#a855f7","#22c55e","#facc15")},
    702: {"curated": True, "np": ("#3d2416","#f97316","#fef3c7","#ef4444","#1e293b"), "sp": ("#33241c","#7c4a26","#fef3c7","#f97316","#1e293b")},
    703: {"curated": True, "np": ("#182d45","#94a3b8","#38bdf8","#f8fafc","#38bdf8"), "sp": ("#182645","#475569","#2563eb","#e2e8f0","#60a5fa")},
    704: {"curated": True, "np": ("#2e2040","#d8b4fe","#a855f7","#4ade80","#1e293b"), "sp": ("#3a3118","#fef08a","#f9a8d4","#4ade80","#1e293b")},
    705: {"curated": True, "np": ("#2c1e40","#d8b4fe","#9333ea","#4ade80","#1e293b"), "sp": ("#3a3016","#fde047","#f472b6","#4ade80","#1e293b")},
    706: {"curated": True, "np": ("#2b1e40","#d8b4fe","#a855f7","#4ade80","#16a34a"), "sp": ("#3a3016","#fef08a","#fb923c","#4ade80","#16a34a")},
    707: {"curated": True, "np": ("#262b38","#cbd5e1","#f472b6","#facc15","#1e293b"), "sp": ("#3a3016","#facc15","#38bdf8","#e2e8f0","#1e293b")},
    708: {"curated": True, "np": ("#2b2620","#784421","#1e293b","#22c55e","#ef4444"), "sp": ("#2c2a32","#e2e8f0","#1e293b","#dc2626","#ef4444")},
    709: {"curated": True, "np": ("#262620","#6b4226","#16a34a","#1e293b","#ef4444"), "sp": ("#2c2a32","#e2e8f0","#dc2626","#1e293b","#ef4444")},
    710: {"curated": True, "np": ("#3d2416","#f97316","#5c3a21","#fde047","#fde047"), "sp": ("#2b1c40","#7e22ce","#1e293b","#fde047","#fde047")},
    711: {"curated": True, "np": ("#3d2216","#f97316","#5c3a21","#fde68a","#facc15"), "sp": ("#291a40","#7e22ce","#1e293b","#e9d5ff","#ef4444")},
    712: {"curated": True, "np": ("#152e45","#7dd3fc","#e0f2fe","#0284c7","#facc15"), "sp": ("#183245","#bae6fd","#fef08a","#eab308","#f59e0b")},
    713: {"curated": True, "np": ("#152c45","#7dd3fc","#e0f2fe","#0284c7","#facc15"), "sp": ("#183245","#bae6fd","#fef08a","#0ea5e9","#f97316")},
    714: {"curated": True, "np": ("#291e40","#7e22ce","#1e293b","#c084fc","#facc15"), "sp": ("#143834","#14b8a6","#1e293b","#99f6e4","#facc15")},
    715: {"curated": True, "np": ("#241c3d","#1e293b","#7e22ce","#2dd4bf","#facc15"), "sp": ("#143834","#14b8a6","#1e293b","#ef4444","#facc15")},
    716: {"curated": True, "np": ("#162a45","#1d4ed8","#1e293b","#facc15","#38bdf8"), "sp": ("#163245","#38bdf8","#f8fafc","#facc15","#0ea5e9")},
    717: {"curated": True, "np": ("#3d181c","#dc2626","#1e293b","#cbd5e1","#38bdf8"), "sp": ("#3d1c22","#dc2626","#f8fafc","#e2e8f0","#38bdf8")},
    718: {"curated": True, "np": ("#1a3820","#1e293b","#4ade80","#16a34a","#f8fafc"), "sp": ("#143838","#f8fafc","#2dd4bf","#0d9488","#14b8a6")},
    719: {"curated": True, "np": ("#3d2236","#f472b6","#f8fafc","#facc15","#dc2626"), "sp": ("#3b1c36","#ec4899","#1e293b","#facc15","#dc2626")},
    720: {"curated": True, "np": ("#351e40","#c084fc","#facc15","#ec4899","#22c55e"), "sp": ("#3a3014","#facc15","#f59e0b","#ec4899","#22c55e")},
    721: {"curated": True, "np": ("#3d1c1c","#dc2626","#facc15","#38bdf8","#7dd3fc"), "sp": ("#3a3014","#eab308","#a855f7","#38bdf8","#7dd3fc")},
}


def build_v43_kalos_rest_body(dex: int, c1: str, c2: str, c3: str, eye: str) -> List[str] | None:
    S = OUTLINE
    s: List[str] = []

    if dex == 650:  # Chespin: bipedal chestnut hedgehog with 4-spiked green hood, buck-tooth grin & flame-tipped tail
        s += [
            # Tapered tail with fiery-orange tip curving right
            f'<path d="M312,356 C362,360 398,324 388,282 C368,298 352,320 310,330 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M364,312 C376,298 386,288 388,282 C398,302 390,322 374,334 Z" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Sturdy hind paws
            f'<ellipse cx="212" cy="396" rx="34" ry="20" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="300" cy="396" rx="34" ry="20" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M196,404 L196,392 M212,408 L212,394 M300,408 L300,394 M316,404 L316,392" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
            # Plump chestnut torso + cream oval belly
            f'<path d="M190,278 C176,324 186,386 256,390 C326,386 336,324 322,278 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="342" rx="40" ry="34" fill="#fef3c7" stroke="{S}" stroke-width="4.5"/>',
            cel_shadow("M314,292 C328,334 316,380 256,388 C294,376 312,340 310,296 Z", 0.18),
            # Stubby brown arms waving cheerfully
            f'<path d="M192,298 C156,284 142,310 162,332 C176,338 192,330 198,318 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M320,298 C356,284 370,310 350,332 C336,338 320,330 314,318 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Iconic green chestnut hood with 4 sharp spikes (2 tall crown, 2 side ear-quills)
            f'<path d="M174,236 C158,186 176,138 256,134 C336,138 354,186 338,236 C322,272 294,284 256,284 C218,284 190,272 174,236 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="180,164 114,124 166,204" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="332,164 398,124 346,204" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="218,142 198,74 252,134" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="294,142 314,74 260,134" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Orange quill tips on top spikes
            f'<polygon points="204,98 198,74 220,96" fill="{c3}" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            f'<polygon points="308,98 314,74 292,96" fill="{c3}" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            cel_highlight(224, 152, 26, 12, -18, 0.28),
            # Framed oval face inside chestnut hood + freckles + cute buck-tooth smile
            f'<path d="M196,216 C196,178 224,166 256,166 C288,166 316,178 316,216 C316,256 290,276 256,276 C222,276 196,256 196,216 Z" fill="#fef3c7" stroke="{S}" stroke-width="6"/>',
            *cute_eyes(228, 284, 214, r=12.5, iris=eye, blush="#f97316"),
            f'<polygon points="256,226 248,236 264,236" fill="{c3}" stroke="{S}" stroke-width="3.5" stroke-linejoin="round"/>',
            f'<path d="M232,246 Q256,264 280,246" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
            f'<rect x="249" y="250" width="14" height="11" rx="2" fill="#ffffff" stroke="{S}" stroke-width="3.5"/>',
        ]
        return s

    if dex == 651:  # Quilladin: plump spherical armored chestnut knight with banded belly plates & cheek spikes
        s += [
            # Short spiky tail behind
            f'<polygon points="338,342 400,322 364,376" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Sturdy brown clawed feet
            f'<path d="M180,374 C162,386 164,412 198,412 L226,408 C230,394 224,376 208,370 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M332,374 C350,386 348,412 314,412 L286,408 C282,394 288,376 304,370 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Upper head/shoulder armor spikes fanning out
            f'<polygon points="154,202 104,158 142,244" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="358,202 408,158 370,244" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="212,134 196,76 244,126" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="300,134 316,76 268,126" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Massive spherical armored shell body
            f'<ellipse cx="256" cy="272" rx="122" ry="126" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            # Darker green upper mantle & segmented chest/belly shell plates
            f'<path d="M138,242 C152,162 204,144 256,144 C308,144 360,162 374,242 C338,218 296,210 256,210 C216,210 174,218 138,242 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M160,298 Q256,330 352,298" fill="none" stroke="{S}" stroke-width="6.5" stroke-linecap="round"/>',
            f'<path d="M174,344 Q256,374 338,344" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
            f'<polygon points="256,262 288,298 256,334 224,298" fill="#fef3c7" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            cel_shadow("M356,216 C378,278 354,368 256,396 C318,372 352,312 346,220 Z", 0.20),
            cel_highlight(206, 178, 36, 16, -24, 0.28),
            # Chubby brown arms tucked near belly
            f'<path d="M150,278 C118,284 114,322 144,334 C164,336 178,318 176,298 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M362,278 C394,284 398,322 368,334 C348,336 334,318 336,298 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Framed face plate + pointed cheeks + cheerful grin
            f'<path d="M196,204 C196,170 226,158 256,158 C286,158 316,170 316,204 C316,240 288,256 256,256 C224,256 196,240 196,204 Z" fill="{c3}" stroke="{S}" stroke-width="6.5"/>',
            f'<polygon points="196,214 176,226 198,236" fill="#f97316" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            f'<polygon points="316,214 336,226 314,236" fill="#f97316" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            *cute_eyes(228, 284, 200, r=11.5, iris=eye),
            f'<polygon points="256,214 248,224 264,224" fill="#ea580c" stroke="{S}" stroke-width="3.5"/>',
            f'<path d="M232,232 Q256,248 280,232" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 652:  # Chesnaught: hulking spiked-shell paladin hedgehog with massive pauldrons, shield arms & bearded helmet
        s += [
            # Huge spiked green dome-carapace rising behind shoulders
            f'<path d="M120,276 C106,162 168,94 256,92 C344,94 406,162 392,276 C366,310 318,324 256,324 C194,324 146,310 120,276 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="140,148 92,98 168,122" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="372,148 420,98 344,122" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="212,100 198,54 240,94" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="300,100 314,54 272,94" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Spiked stout tail peeking at right
            f'<path d="M336,348 C378,354 416,336 426,310 C394,312 368,322 338,326 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Heavy armored legs + 3-clawed feet
            f'<path d="M174,328 L156,404 L218,412 L236,340 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M338,328 L356,404 L294,412 L276,340 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M168,358 L224,366 M288,366 L344,358" stroke="{c3}" stroke-width="8" stroke-linecap="round"/>',
            # Broad armored ivory torso + V-plate chest armor
            f'<path d="M178,224 C166,282 184,356 256,362 C328,356 346,282 334,224 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="196,242 256,284 316,242 302,312 256,334 210,312" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M214,264 L256,294 L298,264" fill="none" stroke="{c3}" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"/>',
            cel_shadow("M328,236 C340,288 322,348 256,358 C298,344 322,298 320,240 Z", 0.18),
            # Massive spiky pauldrons + gauntleted shield-forearms
            f'<path d="M180,214 C128,208 98,244 106,296 C114,330 144,344 176,332 L188,284 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M332,214 C384,208 414,244 406,296 C398,330 368,344 336,332 L324,284 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="110,248 76,232 104,274" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<polygon points="402,248 436,232 408,274" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M122,324 L112,350 M142,332 L138,358 M390,324 L400,350 M370,332 L374,358" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
            # Helmeted knight head + green crest + pointed white beard
            f'<path d="M212,188 C210,144 232,126 256,126 C280,126 302,144 300,188 L286,230 L256,250 L226,230 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M216,162 C228,132 284,132 296,162 L256,148 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            cel_highlight(240, 146, 18, 9, -20, 0.28),
            *fierce_eyes(234, 278, 180, w=24, h=14, iris=eye, sclera="#ffffff"),
            f'<polygon points="256,196 248,206 264,206" fill="{c3}" stroke="{S}" stroke-width="3.5"/>',
            f'<path d="M236,216 L256,226 L276,216" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 653:  # Fennekin: petite golden fennec fox with huge billowing fiery ear-tufts & bushy sweeping tail
        s += [
            # Big sweeping bushy fox tail + fiery tip
            f'<path d="M300,342 C376,348 424,284 404,226 C384,218 354,234 344,268 C332,294 312,310 292,314 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M368,240 C384,226 400,224 406,234 C414,258 398,284 374,296 C378,274 376,254 368,240 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Slender quadrupedal fox legs & dainty paws
            f'<path d="M204,334 L192,404 L218,406 L228,342 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M286,334 L296,404 L322,404 L310,336 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M234,344 L228,408 L252,408 L256,348 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Compact fennec torso + fluffy cream chest ruff
            f'<path d="M198,288 C186,326 204,358 256,360 C306,358 322,324 310,286 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M224,286 L242,322 L256,308 L270,322 L288,286 Z" fill="{c3}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            cel_shadow("M304,294 C318,326 302,354 256,358 C288,348 302,324 300,296 Z", 0.18),
            # ENORMOUS flared fennec ears + dramatic fiery orange billowing tufts!
            f'<path d="M214,174 C156,118 96,104 82,126 C88,176 132,216 196,216 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M298,174 C356,118 416,104 430,126 C424,176 380,216 316,216 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M196,192 C152,162 114,142 96,144 C112,168 128,178 106,184 C132,202 162,210 198,208 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M316,192 C360,162 398,142 416,144 C400,168 384,178 406,184 C380,202 350,210 314,208 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Pointed fennec head + fluffy cream cheeks
            f'<path d="M194,218 C194,168 224,152 256,152 C288,152 318,168 318,218 C318,256 286,278 256,282 C226,278 194,256 194,218 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M196,232 C198,260 226,278 256,280 C286,278 314,260 316,232 C294,244 276,246 256,240 C236,246 218,244 196,232 Z" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            cel_highlight(236, 174, 24, 11, -18, 0.30),
            *cute_eyes(228, 284, 214, r=12.5, iris=eye),
            f'<polygon points="256,234 250,242 262,242" fill="{S}"/>',
            f'<path d="M244,252 Q256,260 268,252" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 654:  # Braixen: bipedal magician-fox with fluffy skirt, dark stockings & flaming wand tucked in bushy tail
        s += [
            # Big bushy tail curving right holding a flaming wooden twig wand!
            f'<path d="M286,336 C362,344 414,296 402,242 C380,236 352,256 336,286 C322,304 302,312 284,314 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M358,266 L414,174" stroke="#78350f" stroke-width="11" stroke-linecap="round"/>',
            f'<path d="M414,174 C394,160 400,130 420,122 C434,140 442,162 426,180 Z" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<path d="M414,168 C406,154 412,140 422,136 C428,148 430,160 420,170 Z" fill="#fef08a"/>',
            # Slender dark-stockinged legs + pointed fox feet
            f'<path d="M218,342 L208,408 L234,410 L244,348 Z" fill="#1e293b" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M294,342 L304,408 L278,410 L268,348 Z" fill="#1e293b" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Fluffy flared magician hip-skirt (white/silver) + slender torso
            f'<path d="M180,328 C188,282 218,266 256,266 C294,266 324,282 332,328 L308,354 L282,338 L256,358 L230,338 L204,354 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M222,228 L216,284 L296,284 L290,228 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M228,236 L256,274 L284,236 Z" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            cel_shadow("M318,288 C328,314 322,340 296,350 C310,334 316,312 312,288 Z", 0.16),
            # Expressive slender magician arms (left on hip, right reaching toward wand)
            f'<path d="M220,242 L172,276 L192,306 L216,284" fill="none" stroke="{c1}" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M220,242 L172,276 L192,306" fill="none" stroke="{S}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M292,242 L344,234 L360,214" fill="none" stroke="{c1}" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M292,242 L344,234 L360,214" fill="none" stroke="{S}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>',
            # Huge flared fox ears with fiery orange/red tufts
            f'<path d="M218,154 C162,102 104,96 92,118 C102,160 144,194 202,194 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M294,154 C350,102 408,96 420,118 C410,160 368,194 310,194 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M200,174 C160,148 124,132 108,136 C126,162 156,184 200,188 Z" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<path d="M312,174 C352,148 388,132 404,136 C386,162 356,184 312,188 Z" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Sleek fox head + fluffy cheek tufts + confident eyes
            f'<path d="M204,186 C204,144 228,128 256,128 C284,128 308,144 308,186 C308,220 282,240 256,244 C230,240 204,220 204,186 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M206,204 L182,216 L212,226 C228,238 244,242 256,242 C268,242 284,238 300,226 L330,216 L306,204 Z" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            cel_highlight(238, 148, 20, 9, -20, 0.28),
            *cute_eyes(232, 280, 184, r=11, iris=eye),
            f'<polygon points="256,200 251,207 261,207" fill="{S}"/>',
            f'<path d="M244,216 Q256,224 268,216" fill="none" stroke="{S}" stroke-width="4" stroke-linecap="round"/>',
        ]
        return s

    if dex == 655:  # Delphox: regal fox-mage in floor-length flame-hemmed robe wielding blazing wooden wand
        s += [
            # Sweeping rear cape/fur mantle framing the silhouette
            f'<path d="M174,230 C134,274 120,348 138,408 L374,408 C392,348 378,274 338,230 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Main tall billowing flame-hemmed mage robe
            f'<path d="M206,220 C176,282 152,354 148,412 L192,396 L224,416 L256,398 L288,416 L320,396 L364,412 C360,354 336,282 306,220 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Golden/silver draped upper tunic & flame-scalloped waist sash
            f'<path d="M210,206 L186,294 L224,274 L256,312 L288,274 L326,294 L302,206 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M190,346 Q256,374 322,346" fill="none" stroke="{c3}" stroke-width="8" stroke-linecap="round"/>',
            cel_shadow("M312,238 C340,296 352,356 354,406 L306,406 C318,354 316,294 298,240 Z", 0.22),
            # Dramatic wide mage sleeves + blazing wooden staff/wand raised right!
            f'<path d="M214,226 C168,234 134,264 132,306 C158,314 190,296 212,268 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M298,226 C344,232 374,256 382,292 C356,304 324,290 302,266 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M358,298 L404,132" stroke="#78350f" stroke-width="12" stroke-linecap="round"/>',
            f'<path d="M404,132 C376,120 380,82 408,68 C432,88 440,122 418,144 Z" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M404,126 C392,110 398,92 410,86 C422,100 424,116 412,130 Z" fill="#fef08a"/>',
            # Tall regal fox ears + sweeping flame-like billowing ear-tufts
            f'<path d="M222,138 C176,84 120,76 108,98 C122,138 158,168 206,174 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M290,138 C336,84 392,76 404,98 C390,138 354,168 306,174 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M204,160 C156,144 114,134 94,154 C122,174 158,186 204,180 Z" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M308,160 C356,144 398,134 418,154 C390,174 354,186 308,180 Z" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Slender aristocratic fox head + pointed snout
            f'<path d="M214,168 C214,126 234,110 256,110 C278,110 298,126 298,168 C298,200 278,220 256,226 C234,220 214,200 214,168 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_highlight(242, 130, 16, 8, -18, 0.28),
            *fierce_eyes(236, 276, 166, w=22, h=13, iris=eye, sclera="#fef08a"),
            f'<polygon points="256,184 251,191 261,191" fill="{S}"/>',
            f'<path d="M244,202 Q256,210 268,202" fill="none" stroke="{S}" stroke-width="4" stroke-linecap="round"/>',
        ]
        return s

    if dex == 663:  # Talonflame: diving peregrine falcon with wide flame-scalloped wings & bold yellow-chevron forked tail
        s += [
            # Long forked black/slate falcon tail with signature bold yellow V-chevrons!
            f'<polygon points="222,324 188,430 236,412 256,438 276,412 324,430 290,324" fill="#1e293b" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M216,356 L256,374 L296,356 M206,386 L256,404 L306,386" fill="none" stroke="{c3}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>',
            # Dramatic sweeping peregrine wings (red upper flame-scallops transitioning to slate-gray flight feathers!)
            f'<path d="M210,224 C144,166 76,144 48,162 C68,214 106,258 158,284 L204,282 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M302,224 C368,166 436,144 464,162 C444,214 406,258 354,284 L308,282 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Fiery scarlet upper wing-mantle with flame tips
            f'<path d="M210,224 C154,174 100,152 68,162 C92,194 114,210 144,206 L132,230 L172,232 L166,256 L208,258 Z" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M302,224 C358,174 412,152 444,162 C420,194 398,210 368,206 L380,230 L340,232 L346,256 L304,258 Z" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Sleek aerodynamic raptor torso + speckled pale-amber belly
            f'<path d="M204,228 C192,282 210,342 256,350 C302,342 320,282 308,228 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M216,264 C214,312 230,342 256,346 C282,342 298,312 296,264 L276,278 L256,262 L236,278 Z" fill="#fef3c7" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<circle cx="242" cy="304" r="5" fill="{c1}"/><circle cx="270" cy="304" r="5" fill="{c1}"/><circle cx="256" cy="322" r="5" fill="{c1}"/>',
            cel_shadow("M302,236 C314,284 298,334 256,346 C286,332 298,288 294,240 Z", 0.18),
            # Sharp yellow gripping raptor talons tucked under chest
            f'<path d="M214,338 L200,368 L224,372 L232,346 Z" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M298,338 L312,368 L288,372 L280,346 Z" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Fierce crested falcon head + sharp hooked beak
            f'<path d="M216,184 C216,138 236,118 256,118 C276,118 296,138 296,184 C296,216 278,236 256,238 C234,236 216,216 216,184 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="240,124 256,74 274,124 292,98 282,140 230,140 220,98" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            cel_highlight(242, 138, 16, 8, -22, 0.28),
            *fierce_eyes(234, 278, 174, w=24, h=14, iris="#1e293b", sclera=eye),
            f'<path d="M242,190 L256,180 L270,190 L256,218 Z" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 666:  # Vivillon: Meadow butterfly with iconic pixelated mosaic wings (gray body Normal, pure white body Shiny!)
        s += [
            # Huge 4-lobed symmetrical butterfly wings with dark outer border
            f'<path d="M246,248 C184,142 84,118 66,178 C54,224 94,274 166,282 C108,302 88,354 124,390 C166,418 220,378 246,320 Z" fill="#1e293b" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M266,248 C328,142 428,118 446,178 C458,224 418,274 346,282 C404,302 424,354 388,390 C346,418 292,378 266,320 Z" fill="#1e293b" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Vibrant Meadow pink inner wing panels
            f'<path d="M240,248 C186,162 104,142 86,186 C78,220 112,262 178,270 C130,292 114,338 140,368 C174,392 216,358 240,312 Z" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<path d="M272,248 C326,162 408,142 426,186 C434,220 400,262 334,270 C382,292 398,338 372,368 C338,392 296,358 272,312 Z" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            # Signature Vivillon pixelated mosaic squares on upper & lower wings!
            f'<rect x="116" y="182" width="28" height="28" rx="3" fill="{c3}" stroke="{S}" stroke-width="3.5"/>',
            f'<rect x="148" y="204" width="24" height="24" rx="3" fill="#ffffff" stroke="{S}" stroke-width="3.5"/>',
            f'<rect x="176" y="184" width="22" height="22" rx="3" fill="{c3}" stroke="{S}" stroke-width="3.5"/>',
            f'<rect x="146" y="308" width="26" height="26" rx="3" fill="#ffffff" stroke="{S}" stroke-width="3.5"/>',
            f'<rect x="176" y="324" width="22" height="22" rx="3" fill="{c3}" stroke="{S}" stroke-width="3.5"/>',
            f'<rect x="368" y="182" width="28" height="28" rx="3" fill="{c3}" stroke="{S}" stroke-width="3.5"/>',
            f'<rect x="340" y="204" width="24" height="24" rx="3" fill="#ffffff" stroke="{S}" stroke-width="3.5"/>',
            f'<rect x="314" y="184" width="22" height="22" rx="3" fill="{c3}" stroke="{S}" stroke-width="3.5"/>',
            f'<rect x="340" y="308" width="26" height="26" rx="3" fill="#ffffff" stroke="{S}" stroke-width="3.5"/>',
            f'<rect x="314" y="324" width="22" height="22" rx="3" fill="{c3}" stroke="{S}" stroke-width="3.5"/>',
            # Curled antennae (c1 body color!)
            f'<path d="M242,158 C228,118 200,104 186,118" fill="none" stroke="{S}" stroke-width="11" stroke-linecap="round"/>',
            f'<path d="M242,158 C228,118 200,104 186,118" fill="none" stroke="{c1}" stroke-width="5.5" stroke-linecap="round"/>',
            f'<path d="M270,158 C284,118 312,104 326,118" fill="none" stroke="{S}" stroke-width="11" stroke-linecap="round"/>',
            f'<path d="M270,158 C284,118 312,104 326,118" fill="none" stroke="{c1}" stroke-width="5.5" stroke-linecap="round"/>',
            # Slender butterfly thorax/abdomen (c1: dark gray Normal, pure white Shiny!)
            f'<path d="M236,240 C230,294 238,348 256,368 C274,348 282,294 276,240 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Fluffy neck ruff collar
            f'<path d="M222,238 Q256,262 290,238 L280,220 L232,220 Z" fill="#f8fafc" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Rounded blocky-cute butterfly head (c1!) + pixel-cute Vivillon eyes
            f'<ellipse cx="256" cy="192" rx="36" ry="34" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            cel_highlight(242, 174, 14, 7, -20, 0.28),
            f'<rect x="228" y="182" width="20" height="22" rx="5" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            f'<rect x="264" y="182" width="20" height="22" rx="5" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="236" cy="190" r="4" fill="#ffffff"/>',
            f'<circle cx="272" cy="190" r="4" fill="#ffffff"/>',
        ]
        return s

    if dex == 670:  # Floette: floating fairy holding a giant blooming 5-petal parasol flower on curved stem
        s += [
            # Curved green flower stem held diagonally behind/beside Floette
            f'<path d="M188,396 C236,334 294,254 344,168" fill="none" stroke="{S}" stroke-width="18" stroke-linecap="round"/>',
            f'<path d="M188,396 C236,334 294,254 344,168" fill="none" stroke="#22c55e" stroke-width="9" stroke-linecap="round"/>',
            # Giant blooming 5-petal parasol flower at top-right
            f'<ellipse cx="344" cy="118" rx="34" ry="44" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="388" cy="152" rx="44" ry="32" transform="rotate(-14 388 152)" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="372" cy="200" rx="34" ry="42" transform="rotate(-30 372 200)" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="316" cy="200" rx="34" ry="42" transform="rotate(30 316 200)" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="300" cy="152" rx="44" ry="32" transform="rotate(14 300 152)" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="344" cy="162" r="22" fill="#facc15" stroke="{S}" stroke-width="6"/>',
            cel_highlight(336, 154, 8, 5, -20, 0.36),
            # Delicate floating fairy lower body/tail (green Normal, royal-purple Shiny!)
            f'<path d="M190,296 C176,348 160,388 196,412 C228,392 246,356 244,298 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M174,302 L156,332 L188,324 M242,302 L262,332 L232,324" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Slender white fairy torso + dainty arms reaching to clutch flower stem
            f'<path d="M192,248 C184,274 188,302 216,304 C244,302 248,274 240,248 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M236,264 C264,256 286,244 296,232" fill="none" stroke="{S}" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M236,264 C264,256 286,244 296,232" fill="none" stroke="{c1}" stroke-width="6.5" stroke-linecap="round"/>',
            f'<path d="M196,266 C168,274 152,292 146,308" fill="none" stroke="{S}" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M196,266 C168,274 152,292 146,308" fill="none" stroke="{c1}" stroke-width="6.5" stroke-linecap="round"/>',
            # Petal-shaped fairy ears flanking head + leafy crown cap
            f'<path d="M176,196 C132,164 110,188 130,224 C146,238 168,232 180,218 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M256,196 C294,164 314,186 294,222 C278,236 260,232 250,218 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Fairy head + leafy green/purple cap + cheerful cute eyes
            f'<circle cx="216" cy="204" r="46" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M172,184 C182,148 250,148 260,184 Q216,170 172,184 Z" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            cel_highlight(202, 174, 16, 8, -22, 0.30),
            *cute_eyes(198, 234, 206, r=9.5, iris=eye, blush="#f472b6"),
            f'<path d="M206,226 Q216,236 226,226" fill="none" stroke="{S}" stroke-width="4" stroke-linecap="round"/>',
        ]
        return s

    if dex == 675:  # Pangoro: burly delinquent panda-boss with shaggy shoulder cape, scowl & bamboo twig in mouth!
        s += [
            # Heavy delinquent panda legs & clawed feet
            f'<path d="M168,328 L152,408 L224,412 L236,340 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M344,328 L360,408 L288,412 L276,340 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Broad white belly + charcoal shaggy banchō coat draped across shoulders!
            f'<ellipse cx="256" cy="306" rx="92" ry="84" fill="{c2}" stroke="{S}" stroke-width="8.5"/>',
            cel_shadow("M336,274 C354,320 326,378 256,388 C306,374 334,332 332,276 Z", 0.18),
            # Shaggy jagged shoulder coat/cape + burly muscular arms with big fists
            f'<path d="M150,214 C112,238 96,296 112,350 L144,366 L176,340 L178,274 L212,286 L256,256 L300,286 L334,274 L336,340 L368,366 L400,350 C416,296 400,238 362,214 C330,194 182,194 150,214 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # White chest triangle & knuckle claws
            f'<path d="M126,356 L118,376 M146,364 L144,384 M386,356 L394,376 M366,364 L368,384" stroke="#f8fafc" stroke-width="6" stroke-linecap="round"/>',
            # Rounded panda ears
            f'<circle cx="192" cy="126" r="28" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="320" cy="126" r="28" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            # Stern scowling panda head + dark cheek ruff
            f'<path d="M180,184 C178,128 212,110 256,110 C300,110 334,128 332,184 C332,226 298,248 256,250 C214,248 180,226 180,184 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="236,114 256,84 276,114" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            cel_highlight(232, 132, 24, 11, -18, 0.28),
            # Signature angled black panda eye patches + glaring fierce eyes
            f'<path d="M194,162 L244,178 L236,208 L194,196 Z" fill="{c1}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<path d="M318,162 L268,178 L276,208 L318,196 Z" fill="{c1}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            *fierce_eyes(220, 292, 184, w=24, h=13, iris="#0f172a", sclera=eye),
            # Bear snout + scowl + iconic diagonal green bamboo twig with leaves!
            f'<polygon points="256,196 244,208 268,208" fill="{S}"/>',
            f'<path d="M234,226 Q256,216 278,226" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
            f'<line x1="264" y1="224" x2="366" y2="188" stroke="{S}" stroke-width="14" stroke-linecap="round"/>',
            f'<line x1="264" y1="224" x2="366" y2="188" stroke="{c3}" stroke-width="7.5" stroke-linecap="round"/>',
            f'<ellipse cx="354" cy="176" rx="18" ry="8" transform="rotate(-32 354 176)" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<ellipse cx="372" cy="196" rx="16" ry="7" transform="rotate(14 372 196)" fill="{c3}" stroke="{S}" stroke-width="4"/>',
        ]
        return s

    if dex == 678:  # Meowstic: poised psychic feline with twin curled white-tipped tails, folded psychic ears & white chest collar
        s += [
            # Twin symmetrical curled tails sweeping outward!
            f'<path d="M226,368 C144,376 102,318 124,256 C144,242 174,264 166,294 C156,316 178,336 226,340 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M286,368 C368,376 410,318 388,256 C368,242 338,264 346,294 C356,316 334,336 286,340 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M124,256 C144,242 174,264 166,294 C146,294 128,282 124,256 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<path d="M388,256 C368,242 338,264 346,294 C366,294 384,282 388,256 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Slender poised feline legs + white paws
            f'<path d="M222,334 L214,406 L242,408 L248,342 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M290,334 L298,406 L270,408 L264,342 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<ellipse cx="228" cy="404" rx="16" ry="10" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            f'<ellipse cx="284" cy="404" rx="16" ry="10" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            # Sleek slender cat torso + fluffy ruffled white chest collar
            f'<path d="M214,244 C202,292 212,352 256,356 C300,352 310,292 298,244 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M212,248 C206,276 226,298 256,304 C286,298 306,276 300,248 L278,266 L256,246 L234,266 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            cel_shadow("M294,254 C306,296 296,344 256,354 C282,340 292,300 288,256 Z", 0.18),
            # Slender graceful forelimbs folded neatly + white mittens
            f'<path d="M216,262 L182,308 L206,320 L226,288 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M296,262 L330,308 L306,320 L286,288 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<circle cx="194" cy="314" r="12" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="318" cy="314" r="12" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            # Iconic folded psychic ears with sky-blue inner rings + white ear-flaps
            f'<path d="M218,154 C194,104 160,96 154,132 C156,162 178,186 208,188 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M294,154 C318,104 352,96 358,132 C356,162 334,186 304,188 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="182" cy="144" rx="14" ry="20" transform="rotate(-24 182 144)" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<ellipse cx="330" cy="144" rx="14" ry="20" transform="rotate(24 330 144)" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            # Poised feline head + curled white bangs + calm emerald eyes
            f'<ellipse cx="256" cy="196" rx="58" ry="52" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M234,148 C248,128 274,132 276,154 C264,160 250,158 242,168 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            cel_highlight(236, 168, 20, 10, -18, 0.28),
            *cute_eyes(232, 280, 198, r=11.5, iris=eye),
            f'<polygon points="256,210 251,216 261,216" fill="{S}"/>',
            f'<path d="M244,224 Q256,232 268,224" fill="none" stroke="{S}" stroke-width="4" stroke-linecap="round"/>',
        ]
        return s

    if dex == 683:  # Aromatisse: flamboyant perfume-bird fairy with fluffy feathered tutu, purple bustle, bird-mask beak & kicked leg!
        s += [
            # Slender dark bird-dancer legs (right leg kicked out playfully with yellow ribbon!)
            f'<path d="M224,344 L212,410 L236,412 L246,352 Z" fill="#1e293b" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M294,334 L356,374 L344,394 L278,354 Z" fill="#1e293b" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M318,350 L332,374" stroke="{c3}" stroke-width="7" stroke-linecap="round"/>',
            # Voluminous purple ruffled rear feather-bustle
            f'<path d="M138,290 C118,328 144,376 206,384 C256,392 316,386 356,354 C384,324 378,274 344,262 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Fluffy pink feathered can-can tutu gown + scalloped trim
            f'<path d="M168,240 C134,272 132,326 168,352 C194,364 218,348 238,364 C264,372 288,352 312,360 C354,352 372,302 344,252 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Purple ruffled waist sash + puffy yellow bow
            f'<path d="M186,256 Q256,282 326,256 L334,284 Q256,310 178,284 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="284" r="14" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            cel_shadow("M336,266 C362,298 352,344 304,358 C334,340 346,304 332,268 Z", 0.18),
            # Fluffy pink feathered wing-arms raised dramatically
            f'<path d="M184,242 C142,226 122,250 134,278 C154,288 178,278 190,262 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M328,242 C370,226 390,250 378,278 C358,288 334,278 322,262 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Curled feathered ear-plumes flanking head
            f'<path d="M204,162 C164,132 138,164 166,198 C184,206 202,196 208,184 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M308,162 C348,132 374,164 346,198 C328,206 310,196 304,184 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Fluffy bird-fairy head + iconic white plague-doctor bird mask & yellow beak!
            f'<ellipse cx="256" cy="186" rx="58" ry="52" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M214,174 C228,162 246,166 256,178 C266,166 284,162 298,174 C300,200 280,218 256,220 C232,218 212,200 214,174 Z" fill="#f8fafc" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            cel_highlight(236, 152, 20, 9, -20, 0.30),
            *cute_eyes(234, 278, 186, r=10.5, iris=eye),
            f'<path d="M244,198 L256,192 L268,198 L256,222 Z" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 688:  # Binacle: twin feisty striped hand-barnacles sprouting from a jagged coastal boulder
        s += [
            # Cracked coastal boulder base with blue/green mineral stripes
            f'<path d="M114,386 L134,306 L194,284 L256,294 L322,282 L380,310 L398,388 L334,412 L176,412 Z" fill="#78716c" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M138,354 L208,334 L286,356 L378,336" fill="none" stroke="{c2}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M168,386 L256,374 L344,390" fill="none" stroke="{S}" stroke-width="5" opacity="0.45" stroke-linecap="round"/>',
            cel_shadow("M376,314 L394,386 L332,408 L280,408 C332,390 362,356 376,314 Z", 0.22),
            # Left taller barnacle stalk + 3-clawed hand-head (striped!)
            f'<path d="M164,302 C156,246 154,196 176,174 L218,176 C228,208 222,256 218,302 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="154,186 124,116 168,154 192,88 212,152 246,118 228,186" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M144,148 L234,148 M160,248 L220,248" stroke="#ffffff" stroke-width="7" stroke-linecap="round"/>',
            f'<ellipse cx="194" cy="196" rx="40" ry="36" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M158,196 Q194,180 230,196" fill="none" stroke="{c2}" stroke-width="7"/>',
            *fierce_eyes(180, 208, 192, w=18, h=11, iris="#1e293b", sclera=eye),
            f'<path d="M180,214 L194,206 L208,214" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
            # Right shorter feisty barnacle stalk + 3-clawed hand-head
            f'<path d="M294,302 C288,256 290,218 308,200 L348,202 C356,228 352,266 346,302 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="286,210 264,148 302,182 326,124 344,182 378,152 358,210" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M282,174 L366,174 M294,262 L348,262" stroke="#ffffff" stroke-width="7" stroke-linecap="round"/>',
            f'<ellipse cx="326" cy="218" rx="36" ry="32" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M294,218 Q326,204 358,218" fill="none" stroke="{c2}" stroke-width="7"/>',
            *fierce_eyes(314, 338, 214, w=17, h=10, iris="#1e293b", sclera=eye),
            f'<path d="M312,234 Q326,226 340,234" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 689:  # Barbaracle: towering 7-barnacle rock golem with 4 clawed hand-arms, banded rock torso & 5-fingered hand-head!
        s += [
            # Heavy rock legs ending in striped barnacle hand-feet
            f'<path d="M188,330 L166,406 L226,412 L242,338 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M324,330 L346,406 L286,412 L270,338 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M168,386 L226,386 M286,386 L344,386" stroke="{c3}" stroke-width="10" stroke-linecap="round"/>',
            # Lower pair of muscular rock arms with clawed barnacle hands
            f'<path d="M184,268 L112,302 L92,344 L138,348 L194,300 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M328,268 L400,302 L420,344 L374,348 L318,300 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="94,334 66,348 92,364 114,358" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="418,334 446,348 420,364 398,358" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Upper pair of massive raised rock arms + giant 3-clawed barnacle hands!
            f'<path d="M188,214 L118,176 L92,198 L138,246 L194,252 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M324,214 L394,176 L420,198 L374,246 L318,252 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="104,196 64,142 106,162 118,118 134,174" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="408,196 448,142 406,162 394,118 378,174" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<circle cx="106" cy="186" r="10" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="406" cy="186" r="10" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            # Broad faceted stone torso with glowing cyan/green bands & orange belt
            f'<polygon points="184,198 328,198 340,282 316,342 196,342 172,282" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M186,232 L256,258 L326,232" fill="none" stroke="{c2}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M184,296 L328,296" stroke="{c3}" stroke-width="10" stroke-linecap="round"/>',
            cel_shadow("M324,204 L336,282 L314,338 L266,338 C302,318 318,270 324,204 Z", 0.22),
            # Iconic giant 5-fingered central barnacle hand-head!
            f'<polygon points="204,158 176,94 218,128 232,68 256,120 280,68 294,128 336,94 308,158" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M192,126 L320,126" stroke="#ffffff" stroke-width="7" stroke-linecap="round"/>',
            f'<ellipse cx="256" cy="168" rx="52" ry="42" fill="#c48a54" stroke="{S}" stroke-width="8"/>',
            f'<path d="M210,162 L302,162" stroke="{c2}" stroke-width="8"/>',
            cel_highlight(238, 146, 18, 8, -18, 0.26),
            *fierce_eyes(236, 276, 168, w=22, h=13, iris="#0f172a", sclera=eye),
            f'<path d="M238,190 L256,182 L274,190" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 690:  # Skrelp: floating kelp-camouflaged pygmy seahorse with trumpet snout, ragged seaweed hood & coiled spiral tail
        s += [
            # Coiled seahorse spiral tail curving beneath
            f'<path d="M266,318 C272,384 210,418 164,394 C132,374 138,326 174,322 C198,320 206,348 188,360" fill="none" stroke="{S}" stroke-width="34" stroke-linecap="round"/>',
            f'<path d="M266,318 C272,384 210,418 164,394 C132,374 138,326 174,322 C198,320 206,348 188,360" fill="none" stroke="{c1}" stroke-width="20" stroke-linecap="round"/>',
            # Ragged kelp dorsal wing-fin fluttering left
            f'<path d="M222,262 C164,234 114,254 102,294 C134,296 154,284 148,308 C178,308 202,296 226,288 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M294,274 C342,262 374,282 376,310 C346,312 320,302 294,296 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Curved seahorse torso + lilac banded belly
            f'<path d="M214,224 C196,274 212,334 256,340 C300,334 316,276 294,224 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M266,246 C288,266 294,306 270,328 C252,318 248,274 266,246 Z" fill="{c3}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<path d="M256,268 L286,272 M254,292 L286,294 M258,314 L280,316" stroke="{S}" stroke-width="4" opacity="0.5"/>',
            cel_shadow("M220,236 C206,276 218,322 254,334 C232,318 224,278 228,238 Z", 0.18),
            # Drooping ragged seaweed-kelp hood/crest over head!
            f'<path d="M206,184 C166,144 130,164 118,202 C148,198 164,190 166,212 C188,204 202,196 214,192 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M220,148 C228,96 266,78 296,102 C282,118 278,130 296,138 C274,150 248,154 220,148 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Seahorse head + elongated trumpet snout pointing right
            f'<path d="M210,188 C208,144 238,128 272,134 C298,140 312,162 314,186 L374,184 C382,196 382,210 374,220 L310,214 C298,232 276,242 252,240 C224,238 210,218 210,188 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="374" cy="202" rx="9" ry="18" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            cel_highlight(246, 152, 20, 9, -18, 0.28),
            # Sleepy-fierce drooping crimson eye + lilac cheek spot
            f'<path d="M248,176 L292,174 C292,194 278,206 262,202 C250,198 246,186 248,176 Z" fill="#fef08a" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<circle cx="272" cy="188" r="8.5" fill="{eye}"/>',
            f'<circle cx="272" cy="188" r="4" fill="{S}"/>',
            f'<circle cx="268" cy="184" r="2.8" fill="#ffffff"/>',
            f'<circle cx="234" cy="204" r="9" fill="{c3}" stroke="{S}" stroke-width="3.5"/>',
        ]
        return s

    if dex == 691:  # Dragalge: majestic leafy sea-dragon with sweeping kelp wing-fins, antler crest & curled serpentine tail
        s += [
            # Flowing ragged leafy sea-dragon wing-fins sprawling left & right
            f'<path d="M222,238 C154,194 86,204 58,248 C96,256 122,244 106,282 C142,286 162,272 152,306 C188,302 212,284 228,270 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M294,238 C362,194 430,204 458,248 C420,256 394,244 410,282 C374,286 354,272 364,306 C328,302 304,284 288,270 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Crimson leaf-tip accents on wings
            f'<polygon points="84,228 58,248 94,252" fill="{c3}" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            f'<polygon points="432,228 458,248 422,252" fill="{c3}" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            f'<polygon points="118,266 106,282 136,282" fill="{c3}" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            f'<polygon points="398,266 410,282 380,282" fill="{c3}" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            # Sinuous coiled sea-dragon tail spiraling below
            f'<path d="M256,316 C252,386 322,424 374,394 C404,374 396,326 356,324 C332,324 324,350 344,364" fill="none" stroke="{S}" stroke-width="34" stroke-linecap="round"/>',
            f'<path d="M256,316 C252,386 322,424 374,394 C404,374 396,326 356,324 C332,324 324,350 344,364" fill="none" stroke="{c1}" stroke-width="20" stroke-linecap="round"/>',
            # Regal upright sea-dragon neck & chest with ribbed belly plates
            f'<path d="M224,186 C206,246 212,322 256,340 C300,322 306,246 288,186 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M236,236 Q256,248 276,236 M232,268 Q256,280 280,268 M236,300 Q256,312 276,300" fill="none" stroke="{c2}" stroke-width="7" stroke-linecap="round"/>',
            cel_shadow("M284,198 C298,252 292,316 256,336 C280,316 288,260 280,202 Z", 0.20),
            # Sweeping crowned kelp-antler crest rising high above head!
            f'<path d="M228,132 C194,86 154,74 134,96 C162,108 178,116 164,132 C190,142 212,146 230,146 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M284,132 C318,86 358,74 378,96 C350,108 334,116 348,132 C322,142 300,146 282,146 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="244,124 256,64 268,124" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Sharp sea-dragon head + elongated downward snout + fierce yellow eyes
            f'<path d="M214,158 C216,124 236,112 256,112 C276,112 296,124 298,158 L278,204 L256,228 L234,204 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_highlight(242, 130, 16, 8, -20, 0.28),
            *fierce_eyes(236, 276, 158, w=22, h=13, iris="#dc2626", sclera=eye),
            f'<path d="M244,198 L256,214 L268,198" fill="none" stroke="{c3}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 692:  # Clauncher: asymmetric pistol-shrimp with ONE MASSIVE banded right cannon-claw & fanned tail
        s += [
            # Long sweeping yellow shrimp antennae
            f'<path d="M188,186 C152,126 106,104 72,118" fill="none" stroke="{S}" stroke-width="11" stroke-linecap="round"/>',
            f'<path d="M188,186 C152,126 106,104 72,118" fill="none" stroke="{c3}" stroke-width="5.5" stroke-linecap="round"/>',
            f'<path d="M222,174 C216,118 242,84 274,82" fill="none" stroke="{S}" stroke-width="11" stroke-linecap="round"/>',
            f'<path d="M222,174 C216,118 242,84 274,82" fill="none" stroke="{c3}" stroke-width="5.5" stroke-linecap="round"/>',
            # Fanned lobster tail curving left
            f'<path d="M156,304 C118,322 92,358 106,396 L158,382 L176,404 L204,358 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M106,396 L136,368 L158,382" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            # Four dainty shrimp walking legs
            f'<path d="M168,326 L152,374 M192,334 L182,382 M220,338 L216,386 M246,334 L252,380" stroke="{S}" stroke-width="10" stroke-linecap="round"/>',
            f'<path d="M168,326 L152,374 M192,334 L182,382 M220,338 L216,386 M246,334 L252,380" stroke="{c2}" stroke-width="4.5" stroke-linecap="round"/>',
            # Dainty small left pincer
            f'<path d="M148,266 C112,254 90,268 88,292 L116,286 L108,308 C134,306 150,292 158,278 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Segmented curved pistol-shrimp torso & head
            f'<path d="M144,252 C142,194 182,166 230,174 C264,180 282,216 276,268 C270,318 232,344 186,336 C154,328 144,296 144,252 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M148,278 Q210,296 266,274 M156,306 Q208,322 254,304" fill="none" stroke="{c2}" stroke-width="6.5" stroke-linecap="round"/>',
            cel_highlight(188, 198, 22, 10, -24, 0.30),
            # Sharp determined shrimp eyes + dark facial band
            f'<path d="M158,218 L242,218 L236,246 L164,246 Z" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            *fierce_eyes(182, 222, 230, w=20, h=12, iris=eye, sclera="#f8fafc"),
            # MASSIVE asymmetric right pistol-cannon claw dominating right side!
            f'<path d="M254,252 C284,186 358,154 420,184 C456,210 456,276 426,316 C386,348 318,348 274,314 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Open snapping claw jaw & dark-yellow hazard stripe!
            f'<path d="M380,192 C416,184 442,202 444,234 L384,242 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M304,196 L326,332" stroke="{S}" stroke-width="24" stroke-linecap="round"/>',
            f'<path d="M304,196 L326,332" stroke="{c3}" stroke-width="13" stroke-linecap="round"/>',
            f'<path d="M342,182 L364,330" stroke="{c2}" stroke-width="10" stroke-linecap="round"/>',
            cel_highlight(352, 212, 28, 12, -18, 0.30),
            cel_shadow("M436,246 C446,282 426,318 378,334 C408,314 424,284 426,248 Z", 0.22),
        ]
        return s

    if dex == 693:  # Clawitzer: sleek sniper lobster with GIGANTIC dragon-faced right howitzer cannon claw & jet tail!
        s += [
            # Long trailing yellow sniper antennae
            f'<path d="M168,162 C132,102 88,82 54,104" fill="none" stroke="{S}" stroke-width="11" stroke-linecap="round"/>',
            f'<path d="M168,162 C132,102 88,82 54,104" fill="none" stroke="{c3}" stroke-width="5.5" stroke-linecap="round"/>',
            f'<path d="M196,154 C198,98 228,72 262,76" fill="none" stroke="{S}" stroke-width="11" stroke-linecap="round"/>',
            f'<path d="M196,154 C198,98 228,72 262,76" fill="none" stroke="{c3}" stroke-width="5.5" stroke-linecap="round"/>',
            # Flared triple-fin propulsion lobster tail curving left
            f'<path d="M148,312 L84,352 L114,380 L88,412 L152,392 L176,416 L196,356 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M104,364 L158,348 M118,392 L166,374" stroke="{c3}" stroke-width="5.5" stroke-linecap="round"/>',
            # Slender armored sniper lobster torso + pointed visor crest
            f'<path d="M126,222 C128,168 166,144 208,154 C242,164 258,202 250,256 C244,308 210,348 164,342 C132,334 124,280 126,222 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="154,158 176,104 202,156" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M134,264 Q188,282 242,262 M142,298 Q188,314 234,296" fill="none" stroke="{c2}" stroke-width="8" stroke-linecap="round"/>',
            # Sharp black visor & glowing cyan eyes
            f'<polygon points="136,198 232,198 222,232 146,232" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            *fierce_eyes(164, 204, 214, w=20, h=12, iris=eye, sclera="#fef08a"),
            # Small secondary left pincer
            f'<path d="M134,274 C98,274 78,292 80,314 L106,304 L102,324 C124,322 140,304 146,288 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # COLOSSAL dragon-faced right howitzer cannon claw + rear hydro-jet vents!
            f'<path d="M230,248 C252,162 346,118 424,152 C464,178 468,256 446,308 C414,358 326,368 258,324 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Rear water-jet exhaust nozzles on back of cannon
            f'<polygon points="248,176 218,136 266,144" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="236,214 198,196 244,192" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Dragon-jaw gaping cannon barrel opening + fiery yellow/black chevron stripes!
            f'<path d="M372,196 L454,186 L458,272 L374,266 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<circle cx="416" cy="230" r="24" fill="{eye}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="416" cy="230" r="11" fill="#ffffff" opacity="0.82"/>',
            f'<path d="M286,164 L322,232 L292,332" fill="none" stroke="{S}" stroke-width="24" stroke-linejoin="round"/>',
            f'<path d="M286,164 L322,232 L292,332" fill="none" stroke="{c3}" stroke-width="13" stroke-linejoin="round"/>',
            # Fake fierce dragon-eye markings on side of giant cannon!
            f'<polygon points="340,180 376,170 368,194" fill="{c3}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            cel_highlight(330, 162, 26, 11, -18, 0.30),
        ]
        return s

    if dex == 694:  # Helioptile: desert frill-gecko with twin drooping black-and-yellow ear flaps & curved tipped tail
        s += [
            # Slender curved lizard tail with dark pointed tip
            f'<path d="M294,356 C358,362 404,316 392,268 C374,280 356,314 294,332 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M366,294 C378,280 388,270 392,268 C400,286 392,306 376,320 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Cute agile hind legs & little lizard feet
            f'<path d="M204,344 L184,404 L222,408 L234,350 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M298,344 L318,404 L280,408 L268,350 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Slender desert gecko torso + orange neck band
            f'<path d="M210,264 C194,310 206,368 256,370 C306,368 318,310 302,264 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M218,266 Q256,288 294,266 L288,288 Q256,306 224,288 Z" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            cel_shadow("M298,274 C312,316 300,362 256,368 C286,356 298,320 294,276 Z", 0.18),
            # Dainty front gecko paws
            f'<path d="M212,286 L176,318 L194,332 L222,308 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M300,286 L336,318 L318,332 L290,308 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Iconic big floppy drooping black ear-frills with bright orange/yellow accent tips!
            f'<path d="M198,176 C134,174 96,214 104,266 C126,284 166,272 192,238 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M314,176 C378,174 416,214 408,266 C386,284 346,272 320,238 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M114,244 C128,262 152,264 172,248 L158,228 C142,238 124,238 114,244 Z" fill="{c3}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<path d="M398,244 C384,262 360,264 340,248 L354,228 C370,238 388,238 398,244 Z" fill="{c3}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            # Rounded gecko head with signature black forehead cap + huge sparkling blue eyes!
            f'<ellipse cx="256" cy="206" rx="64" ry="56" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M196,192 C202,148 232,142 256,142 C280,142 310,148 316,192 C292,172 272,188 256,172 C240,188 220,172 196,192 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            cel_highlight(236, 160, 20, 9, -18, 0.28),
            *cute_eyes(228, 284, 210, r=14, iris=eye),
            f'<path d="M238,240 Q256,252 274,240" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 695:  # Heliolisk: dynamic frilled-neck lizard with HUGE jagged solar-lightning collar frill!
        s += [
            # Long sweeping banded lizard tail curving right
            f'<path d="M292,346 C366,356 426,312 430,256 C404,274 374,310 294,320 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M388,292 C406,276 422,262 430,256 C434,276 422,298 402,314 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # MASSIVE fully-flared jagged sunburst/lightning solar neck frill!
            f'<polygon points="256,100 222,126 174,88 164,142 104,132 134,186 78,208 134,234 108,284 170,276 198,314 256,282 314,314 342,276 404,284 378,234 434,208 378,186 408,132 348,142 338,88 290,126" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="256,120 228,144 188,116 180,158 132,152 156,194 114,210 158,230 138,266 186,258 210,288 256,264 302,288 326,258 374,266 354,230 398,210 356,194 380,152 332,158 324,116 284,144" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Sprinter hind legs + slender agile torso
            f'<path d="M214,330 L188,408 L224,412 L244,340 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M298,330 L324,408 L288,412 L268,340 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M214,254 C202,298 212,354 256,360 C300,354 310,298 298,254 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M234,280 L278,280 M230,308 L282,308" stroke="{c2}" stroke-width="7" stroke-linecap="round"/>',
            cel_shadow("M292,262 C304,302 296,348 256,356 C282,344 292,306 288,266 Z", 0.18),
            # Agile slender forearms
            f'<path d="M216,274 L172,314 L188,332 L226,302 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M296,274 L340,314 L324,332 L286,302 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Sleek black-capped reptile head + tapered snout + fierce sky-blue eyes
            f'<path d="M206,204 C206,158 230,142 256,142 C282,142 306,158 306,204 C306,236 282,254 256,256 C230,254 206,236 206,204 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M208,184 C216,144 240,140 256,140 C272,140 296,144 304,184 L280,172 L256,184 L232,172 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            cel_highlight(240, 158, 18, 8, -20, 0.28),
            *fierce_eyes(232, 280, 202, w=24, h=14, iris=eye, sclera="#ffffff"),
            f'<path d="M236,230 Q256,242 276,230" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 696:  # Tyrunt: feisty oversized-head baby T-Rex with jagged fangs, crown horns & white neck ruff!
        s += [
            # Stout wagging baby T-Rex tail curving left
            f'<path d="M188,342 C132,344 96,314 102,276 C128,288 156,308 196,314 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Sturdy clawed T-Rex hind legs
            f'<path d="M196,336 L180,406 L232,410 L240,342 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M286,336 L304,406 L256,410 L248,342 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="178,406 164,412 184,414" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<polygon points="306,406 320,412 300,414" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            # Compact baby dino torso + orange belly stripe
            f'<path d="M194,256 C180,302 192,358 248,362 C304,358 314,302 300,256 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<ellipse cx="252" cy="316" rx="34" ry="38" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            cel_shadow("M296,266 C308,306 296,352 248,358 C280,348 294,314 290,268 Z", 0.18),
            # Fluffy white feathery neck collar ruff!
            f'<path d="M184,254 L206,284 L228,266 L252,292 L276,266 L298,284 L318,254 L298,236 L204,236 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Tiny stubby 2-clawed baby T-Rex arms!
            f'<path d="M198,288 L164,296 L170,316 L204,310 Z" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M300,288 L334,296 L328,316 L294,310 Z" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Oversized blocky T-Rex head + 3-pronged orange crown crest!
            f'<polygon points="204,132 192,86 232,120 256,74 280,120 320,86 308,132" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M174,178 C174,126 212,110 264,114 C314,118 352,144 358,186 C358,214 334,236 294,242 L206,242 C182,232 174,208 174,178 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Orange lower jaw with jagged protruding white fangs!
            f'<path d="M214,224 L344,218 C340,244 310,256 268,256 C238,256 218,244 214,224 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="262,222 272,240 284,220" fill="{c3}" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            f'<polygon points="304,220 314,238 326,218" fill="{c3}" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            cel_highlight(236, 134, 28, 11, -18, 0.28),
            *fierce_eyes(228, 284, 174, w=26, h=16, iris=eye, sclera="#ffffff"),
        ]
        return s

    if dex == 697:  # Tyrantrum: massive crowned tyrannosaur king with jagged fangs, white feathered royal mane & spiked tail
        s += [
            # Massive spiked royal T-Rex tail curving left
            f'<path d="M188,332 C122,344 76,304 68,256 C104,274 142,298 194,302 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="104,276 88,246 122,272" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="136,294 126,262 156,288" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Colossal stomping dinosaur thighs & 3-clawed talons
            f'<path d="M182,312 L158,408 L224,414 L240,328 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M312,312 L338,408 L272,414 L256,328 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="158,408 140,414 166,418" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<polygon points="338,408 356,414 330,418" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            # Powerful armored dinosaur body + dark charcoal ribbed chest plates
            f'<path d="M184,226 C168,284 184,358 250,364 C316,358 332,284 316,226 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M214,264 C210,312 226,350 252,354 C278,350 294,312 290,264 Z" fill="#334155" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M218,292 L286,292 M222,320 L282,320" stroke="{S}" stroke-width="5" opacity="0.6"/>',
            cel_shadow("M312,238 C326,292 310,350 250,360 C290,346 310,300 306,242 Z", 0.20),
            # Shaggy royal-white feathered neck collar!
            f'<path d="M172,226 L196,268 L224,244 L254,278 L284,244 L312,268 L334,226 L306,204 L200,204 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Tiny clawed T-Rex forelimbs
            f'<path d="M192,276 L154,288 L162,308 L200,298 Z" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M312,276 L350,288 L342,308 L304,298 Z" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Glorious 3-pronged golden royal crown crest!
            f'<polygon points="196,120 176,66 226,108 256,52 286,108 336,66 316,120" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Massive roaring T-Rex upper skull & snout
            f'<path d="M172,166 C172,114 214,98 272,102 C332,106 376,132 384,174 C382,196 364,210 332,212 L208,214 C182,208 172,190 172,166 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Gaping roaring lower jaw with white feathered beard & sharp fangs!
            f'<path d="M214,206 L362,212 C356,244 316,256 266,252 C230,248 214,230 214,206 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="264,206 276,228 288,206" fill="#ffffff" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<polygon points="316,206 328,228 340,206" fill="#ffffff" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<polygon points="288,244 298,224 308,244" fill="#ffffff" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            cel_highlight(244, 122, 30, 11, -18, 0.28),
            *fierce_eyes(228, 286, 160, w=28, h=16, iris=eye, sclera="#fef08a"),
        ]
        return s

    if dex == 698:  # Amaura: gentle baby sauropod with twin iridescent aurora brow-sails & sapphire flank gems!
        s += [
            # Cute tapered sauropod tail curving right
            f'<path d="M312,334 C368,334 406,304 414,274 C386,288 354,304 310,306 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Four sturdy baby sauropod legs
            f'<path d="M178,336 L172,408 L206,410 L214,344 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M224,344 L222,412 L254,412 L256,348 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M286,340 L292,408 L326,408 L318,338 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Plump sauropod torso + graceful tall neck
            f'<path d="M180,264 C160,294 166,356 248,360 C322,360 342,318 326,274 C312,248 274,246 248,254 L236,196 L186,196 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Gleaming faceted sapphire crystal gem embedded on flank + chest gem
            f'<polygon points="274,284 294,308 274,332 254,308" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="274,292 284,308 274,324 264,308" fill="#ffffff" opacity="0.38"/>',
            f'<polygon points="204,288 218,308 204,328 190,308" fill="{c3}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            cel_shadow("M320,280 C336,318 314,352 248,358 C294,346 318,320 314,282 Z", 0.16),
            # Twin flowing translucent ribbon-like AURORA BROW SAILS streaming back!
            f'<path d="M228,144 C264,96 332,88 378,120 C346,138 308,154 252,168 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M236,154 C282,118 338,118 374,148 C338,164 296,174 246,176 Z" fill="#fef08a" stroke="{S}" stroke-width="5.5" stroke-linejoin="round" opacity="0.88"/>',
            f'<path d="M188,146 C158,108 118,106 94,132 C122,148 152,160 184,168 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Gentle rounded sauropod head + huge sparkling anime eyes
            f'<ellipse cx="208" cy="176" rx="52" ry="44" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            cel_highlight(192, 152, 18, 9, -22, 0.30),
            *cute_eyes(188, 228, 178, r=12.5, iris=eye, blush="#f472b6"),
            f'<path d="M196,204 Q208,214 220,204" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 699:  # Aurorus: tall majestic tundra sauropod with billowing dual-layer aurora borealis neck sails & ice crystals!
        s += [
            # Flowing graceful sauropod tail curving right
            f'<path d="M312,322 C376,326 426,288 438,244 C406,268 366,294 310,296 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Dramatic billowing AURORA BOREALIS neck sails streaming from crown all the way down neck!
            f'<path d="M224,114 C288,68 374,78 416,128 C374,154 344,174 378,208 C328,224 282,232 238,236 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M228,132 C286,98 354,108 394,144 C354,166 322,184 348,206 C306,218 268,224 236,226 Z" fill="{c3}" stroke="{S}" stroke-width="5" stroke-linejoin="round" opacity="0.86"/>',
            f'<path d="M190,118 C142,80 96,94 74,134 C112,150 144,168 182,190 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M188,134 C150,108 114,118 96,144 C128,156 156,170 182,184 Z" fill="{c3}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round" opacity="0.86"/>',
            # Four tall graceful tundra sauropod legs
            f'<path d="M174,316 L162,412 L196,414 L208,326 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M220,324 L216,416 L248,416 L252,328 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M286,320 L296,412 L330,412 L318,318 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Tall regal S-curved sauropod neck & torso
            f'<path d="M178,256 C158,284 166,348 250,350 C324,350 344,306 328,266 C312,240 270,242 244,248 L234,154 L190,154 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Row of gleaming faceted diamond ice crystals embedded on flanks & chest!
            f'<polygon points="244,274 260,296 244,318 228,296" fill="#0284c7" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<polygon points="286,274 302,296 286,318 270,296" fill="#0284c7" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<polygon points="204,264 218,284 204,304 190,284" fill="#38bdf8" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            cel_shadow("M322,272 C338,310 314,344 250,348 C296,338 318,312 316,274 Z", 0.16),
            # Graceful crowned head + serene ice-blue eyes
            f'<ellipse cx="210" cy="144" rx="44" ry="38" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="204,108 214,76 226,108" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            cel_highlight(196, 124, 16, 8, -20, 0.30),
            *cute_eyes(194, 226, 146, r=10.5, iris=eye),
            f'<path d="M200,168 Q210,176 220,168" fill="none" stroke="{S}" stroke-width="4" stroke-linecap="round"/>',
        ]
        return s

    if dex == 700:  # Sylveon: fairy Eeveelution with twin bows, 4 swirling feeler-ribbons & tall flared ears!
        s += [
            # Fluffy curled pastel tail behind right
            f'<path d="M300,336 C362,334 398,288 386,248 C362,250 344,272 336,298 C324,312 308,318 294,320 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # FOUR gracefully swirling fairy feeler-ribbons with banded sky-blue/pink tips!
            f'<path d="M196,178 C134,162 86,204 82,262 C80,296 108,318 134,302" fill="none" stroke="{S}" stroke-width="22" stroke-linecap="round"/>',
            f'<path d="M196,178 C134,162 86,204 82,262 C80,296 108,318 134,302" fill="none" stroke="{c1}" stroke-width="11" stroke-linecap="round"/>',
            f'<path d="M84,272 C84,298 110,316 134,302" fill="none" stroke="{c3}" stroke-width="11" stroke-linecap="round"/>',
            f'<path d="M286,274 C354,276 416,238 424,180 C426,154 402,138 384,154" fill="none" stroke="{S}" stroke-width="22" stroke-linecap="round"/>',
            f'<path d="M286,274 C354,276 416,238 424,180 C426,154 402,138 384,154" fill="none" stroke="{c1}" stroke-width="11" stroke-linecap="round"/>',
            f'<path d="M422,192 C426,160 404,140 384,154" fill="none" stroke="{c3}" stroke-width="11" stroke-linecap="round"/>',
            f'<path d="M226,286 C168,316 122,360 96,342" fill="none" stroke="{S}" stroke-width="20" stroke-linecap="round"/>',
            f'<path d="M226,286 C168,316 122,360 96,342" fill="none" stroke="{c2}" stroke-width="10" stroke-linecap="round"/>',
            f'<path d="M294,296 C348,324 388,362 418,342" fill="none" stroke="{S}" stroke-width="20" stroke-linecap="round"/>',
            f'<path d="M294,296 C348,324 388,362 418,342" fill="none" stroke="{c2}" stroke-width="10" stroke-linecap="round"/>',
            # Slender dainty paws & legs with colored stockings
            f'<path d="M206,334 L196,406 L224,408 L234,342 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M286,334 L296,406 L268,408 L258,342 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M198,382 L224,382 L224,406 L196,406 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M268,382 L294,382 L296,406 L268,406 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            # Graceful fairy-fox torso
            f'<path d="M206,258 C192,304 206,356 252,360 C298,356 312,304 298,258 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_shadow("M292,268 C306,308 294,350 252,358 C280,346 292,312 288,270 Z", 0.16),
            # Iconic throat bow!
            f'<polygon points="252,274 218,256 222,294" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="252,274 286,256 282,294" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<circle cx="252" cy="274" r="12" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            # Tall flared rabbit-fox ears with dark-blue/pink inner ear
            f'<path d="M220,164 C188,92 154,68 144,96 C146,138 174,174 206,186 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M288,164 C320,92 354,68 364,96 C362,138 334,174 302,186 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M164,102 C164,128 180,152 200,166 C188,140 176,116 164,102 Z" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<path d="M344,102 C344,128 328,152 308,166 C320,140 332,116 344,102 Z" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            # Ear-base bow on left ear!
            f'<polygon points="200,166 166,144 166,184" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="200,166 230,146 224,182" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<circle cx="200" cy="166" r="10" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            # Sweet oval head with colored crown bangs + large sparkling eyes
            f'<ellipse cx="254" cy="204" rx="56" ry="48" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M214,172 C230,146 278,146 294,172 L274,166 L254,180 L234,166 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            cel_highlight(236, 174, 18, 8, -18, 0.30),
            *cute_eyes(230, 278, 206, r=12, iris=eye, blush="#f472b6"),
            f'<path d="M242,228 Q254,238 266,228" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 701:  # Hawlucha: dynamic luchador hawk with masked eagle crest, wide winged cape & belted wrestling stance!
        s += [
            # Fanned hawk tail feathers behind legs
            f'<polygon points="218,342 186,404 232,386 256,412 280,386 326,404 294,342" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Dramatic spread winged luchador cape behind arms (red/purple outer, green inner lining!)
            f'<path d="M218,224 C144,186 74,198 54,244 C82,286 132,310 198,302 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M294,224 C368,186 438,198 458,244 C430,286 380,310 314,302 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M204,244 C150,224 100,236 78,258 C108,284 150,298 202,292 Z" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M308,244 C362,224 412,236 434,258 C404,284 362,298 310,292 Z" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Athletic crouching luchador legs + red/purple boots & yellow talons
            f'<path d="M218,324 L182,396 L224,404 L248,338 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M294,324 L330,396 L288,404 L264,338 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="184,394 166,414 202,414 222,404" fill="{eye}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="328,394 346,414 310,414 290,404" fill="{eye}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Muscular wrestler torso + championship belt & red/purple trunks
            f'<path d="M206,226 C194,274 206,334 256,342 C306,334 318,274 306,226 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M204,296 L308,296 L296,338 L256,346 L216,338 Z" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<rect x="206" y="286" width="100" height="18" rx="6" fill="{eye}" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="256" cy="295" r="9" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            cel_shadow("M300,236 C312,276 300,324 256,338 C286,322 296,284 294,240 Z", 0.18),
            # Muscular flexed luchador arms
            f'<path d="M210,238 L156,246 L142,276 L172,284 L212,268 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M302,238 L356,246 L370,276 L340,284 L300,268 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Iconic 3-feathered mohawk crest + luchador masked eagle head!
            f'<polygon points="234,132 222,74 252,118 256,64 260,118 290,74 278,132" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="176" rx="52" ry="48" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M212,172 C228,150 284,150 300,172 C288,196 274,202 256,192 C238,202 224,196 212,172 Z" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            cel_highlight(238, 146, 18, 8, -20, 0.28),
            *fierce_eyes(234, 278, 174, w=24, h=14, iris="#0f172a", sclera=eye),
            f'<path d="M242,188 L256,178 L270,188 L256,214 Z" fill="{eye}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 702:  # Dedenne: chubby electric hamster with big round ears, black antenna whiskers & curled plug tail!
        s += [
            # Iconic long black curled wire tail ending in a 2-pronged electric plug/star!
            f'<path d="M312,344 C382,354 426,306 410,256 C394,226 356,238 360,266" fill="none" stroke="{S}" stroke-width="18" stroke-linecap="round"/>',
            f'<path d="M312,344 C382,354 426,306 410,256 C394,226 356,238 360,266" fill="none" stroke="#1e293b" stroke-width="10" stroke-linecap="round"/>',
            f'<polygon points="360,266 340,256 354,284 378,274" fill="{c1}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Cute stubby hamster hind paws
            f'<ellipse cx="212" cy="392" rx="30" ry="18" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            f'<ellipse cx="300" cy="392" rx="30" ry="18" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            # Big round dark-rimmed hamster ears!
            f'<circle cx="164" cy="154" r="46" fill="#1e293b" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="348" cy="154" r="46" fill="#1e293b" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="168" cy="160" r="28" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="344" cy="160" r="28" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            # Plump chubby spherical orange/brown hamster body & head
            f'<path d="M158,278 C152,202 184,156 256,156 C328,156 360,202 354,278 C350,352 316,392 256,394 C196,392 162,352 158,278 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Creamy tan oval belly & lower muzzle
            f'<ellipse cx="256" cy="336" rx="58" ry="48" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            f'<ellipse cx="256" cy="252" rx="46" ry="26" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            cel_shadow("M344,226 C360,286 338,368 256,390 C306,374 338,324 338,230 Z", 0.18),
            cel_highlight(222, 184, 28, 12, -20, 0.30),
            # Tiny tucked paws on belly
            f'<ellipse cx="206" cy="316" rx="22" ry="14" transform="rotate(24 206 316)" fill="{c1}" stroke="{S}" stroke-width="6.5"/>',
            f'<ellipse cx="306" cy="316" rx="22" ry="14" transform="rotate(-24 306 316)" fill="{c1}" stroke="{S}" stroke-width="6.5"/>',
            # Bright electric cheek pouches + ICONIC jagged black radar-antenna whiskers!
            f'<circle cx="192" cy="248" r="22" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="320" cy="248" r="22" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<path d="M174,244 L118,228 M172,256 L124,270" stroke="{S}" stroke-width="8" stroke-linecap="round"/>',
            f'<path d="M338,244 L394,228 M340,256 L388,270" stroke="{S}" stroke-width="8" stroke-linecap="round"/>',
            # Cheerful bead eyes + tiny buck-tooth smile
            *cute_eyes(224, 288, 222, r=12, iris=eye),
            f'<polygon points="256,236 250,244 262,244" fill="{S}"/>',
            f'<path d="M238,252 Q256,268 274,252" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
            f'<rect x="250" y="256" width="12" height="9" rx="2" fill="#ffffff" stroke="{S}" stroke-width="3"/>',
        ]
        return s

    if dex == 703:  # Carbink: hovering jewel-bunny golem with faceted stone body, fluffy white cloud collar & diamond ears!
        s += [
            # Floating faceted polygonal lower stone-crystal body
            f'<polygon points="184,296 256,274 328,296 314,370 256,412 198,370" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="256,274 328,296 314,370 256,412" fill="#000000" opacity="0.16"/>',
            # Gleaming embedded diamond crystals jutting out of lower stone!
            f'<polygon points="256,312 282,344 256,378 230,344" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="194,328 160,344 186,372 208,354" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="318,328 352,344 326,372 304,354" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="256,322 268,344 256,366 244,344" fill="#ffffff" opacity="0.35"/>',
            # Fluffy cloud-like white fur collar ringing its waist/neck!
            f'<path d="M158,284 C146,256 172,232 200,242 C214,224 242,224 256,238 C270,224 298,224 312,242 C340,232 366,256 354,284 C344,306 318,312 296,304 C282,318 230,318 216,304 C194,312 168,306 158,284 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Tall faceted bunny-like stone & diamond ears!
            f'<polygon points="214,174 166,78 214,102 238,164" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="298,174 346,78 298,102 274,164" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="204,158 178,100 212,118 224,156" fill="{c2}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<polygon points="308,158 334,100 300,118 288,156" fill="{c2}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            # Rounded rocky jewel head + central forehead diamond
            f'<ellipse cx="256" cy="204" rx="64" ry="54" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<polygon points="256,144 274,166 256,188 238,166" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            cel_highlight(224, 174, 20, 9, -22, 0.28),
            # Signature Carbink glowing blue eyes inside dark horizontal eye slits!
            f'<rect x="200" y="198" width="44" height="18" rx="9" fill="#0f172a"/>',
            f'<rect x="268" y="198" width="44" height="18" rx="9" fill="#0f172a"/>',
            f'<ellipse cx="222" cy="207" rx="14" ry="7" fill="{eye}"/>',
            f'<ellipse cx="290" cy="207" rx="14" ry="7" fill="{eye}"/>',
            f'<circle cx="218" cy="205" r="3.5" fill="#ffffff"/>',
            f'<circle cx="286" cy="205" r="3.5" fill="#ffffff"/>',
        ]
        return s

    if dex == 704:  # Goomy: adorable squishy goo-slug dragon with 4 wiggly horns, wavy melting puddle base & green cheek dots!
        s += [
            # Four wiggly sensory dragon-slug horns (two tall curved upper, two shorter outer feelers)
            f'<path d="M222,196 C206,128 184,96 164,108 C154,122 174,158 198,204 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M290,196 C306,128 328,96 348,108 C358,122 338,158 314,204 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M188,236 C144,200 112,202 108,224 C112,246 146,260 182,264 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M324,236 C368,200 400,202 404,224 C400,246 366,260 330,264 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Plump domed teardrop slime-dragon body with melting wavy puddle base!
            f'<path d="M134,358 C126,282 162,188 256,186 C350,188 386,282 378,358 C382,392 346,410 314,396 C290,414 268,402 256,396 C244,402 222,414 198,396 C166,410 130,392 134,358 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Deeper violet/pink lower wavy slime drip rim!
            f'<path d="M136,348 C158,332 184,356 208,342 C232,328 244,358 268,344 C292,330 316,356 340,342 C356,334 368,342 378,354 C380,388 346,408 314,394 C290,412 268,400 256,394 C244,400 222,412 198,394 C166,408 132,388 136,348 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            cel_shadow("M358,248 C380,300 374,366 322,392 C352,364 364,312 352,252 Z", 0.16),
            cel_highlight(214, 224, 34, 15, -24, 0.34),
            cel_highlight(178, 260, 12, 7, -20, 0.28),
            # Iconic Goomy twin round emerald-green cheek spots!
            f'<circle cx="176" cy="296" r="22" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="336" cy="296" r="22" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="170" cy="290" r="6" fill="#ffffff" opacity="0.4"/>',
            f'<circle cx="330" cy="290" r="6" fill="#ffffff" opacity="0.4"/>',
            # Cute bead eyes + wavy Goomy `w` mouth!
            *dot_eyes(222, 290, 278, r=10.5, color=eye),
            f'<path d="M226,306 Q241,322 256,308 Q271,322 286,306" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 705:  # Sliggoo: upright goo-snail dragon with glossy spiraled shell on back, 4 swaying horns & green flank dots!
        s += [
            # Big glossy spiraled snail shell mounted on its arched back (right)!
            f'<path d="M262,256 C322,220 398,254 402,324 C404,378 354,408 294,402 C264,398 250,374 252,334 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M312,282 C352,272 378,304 368,342 C358,370 322,374 306,352 C296,334 312,312 332,320" fill="none" stroke="{S}" stroke-width="7.5" stroke-linecap="round"/>',
            cel_highlight(336, 268, 22, 10, 18, 0.28),
            # Four tall swaying dragon-snail horns
            f'<path d="M186,158 C164,98 134,82 122,102 C122,126 146,152 174,174 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M226,154 C236,92 264,74 282,92 C286,116 264,146 242,168 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M158,194 C122,172 94,182 96,204 C104,222 134,224 162,218 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M254,194 C286,174 312,186 306,206 C298,222 272,224 248,218 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Slender upright curved snail-dragon neck, torso & melting goo foot-base!
            f'<path d="M164,196 C158,154 182,138 208,138 C236,138 258,158 254,202 C252,248 274,296 296,348 C306,386 276,412 224,410 C168,408 132,390 132,358 C134,328 164,300 166,248 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Deeper purple/pink wavy underside rim
            f'<path d="M134,362 C164,348 192,372 224,358 C252,346 278,366 298,356 C302,388 274,410 224,408 C170,406 134,390 134,362 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Melting goo arms reaching forward
            f'<path d="M168,262 C132,264 114,288 124,306 C140,312 162,298 176,286 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            cel_highlight(194, 162, 18, 9, -20, 0.32),
            # Signature emerald-green oval spots along neck & flanks!
            f'<circle cx="176" cy="238" r="11" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="222" cy="264" r="12" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="242" cy="306" r="13" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="196" cy="316" r="11" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            # Gentle bead eyes & soft smile
            *dot_eyes(184, 226, 184, r=8.5, color=eye),
            f'<path d="M190,206 Q206,216 222,206" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 706:  # Goodra: friendly huggable slime-dragon with long sweeping twin horns, dripping arms & huge spotted tail!
        s += [
            # HUGE thick curved dragon tail sweeping right with emerald green spots!
            f'<path d="M276,348 C356,374 432,334 436,262 C434,218 394,202 372,226 C358,248 378,278 354,300 C332,316 304,316 280,312 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M294,352 C360,370 422,336 432,282 C408,314 362,338 302,330 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<circle cx="388" cy="272" r="13" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="352" cy="322" r="14" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            # Long gracefully sweeping twin snail-dragon horns arching back from head!
            f'<path d="M214,132 C174,82 114,76 86,108 C108,118 144,124 196,154 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M262,126 C294,76 346,72 372,102 C348,114 316,122 276,148 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Sturdy gentle dragon legs
            f'<path d="M180,342 L170,408 L216,412 L228,354 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M266,342 L278,408 L236,412 L228,354 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Plump pear-shaped huggable dragon torso + wavy violet/apricot belly
            f'<path d="M192,202 C164,258 158,352 232,374 C306,368 318,286 288,210 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M180,312 C202,296 226,316 248,300 C270,288 286,310 302,302 C298,348 268,370 232,372 C196,370 174,344 180,312 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            cel_shadow("M284,222 C310,276 300,348 242,368 C276,348 292,292 278,226 Z", 0.16),
            # Friendly outstretched dripping-slime arms!
            f'<path d="M190,236 C144,230 112,248 112,272 C122,286 142,274 148,290 C162,294 176,274 196,266 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M278,236 C318,236 348,256 344,278 C332,290 318,278 308,292 C294,292 286,274 274,266 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Gentle rounded dragon head + dripping chin + green cheek dots + warm emerald eyes!
            f'<ellipse cx="236" cy="170" rx="52" ry="46" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M214,210 C220,232 232,232 236,214 C244,228 256,226 258,210" fill="{c1}" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
            cel_highlight(218, 146, 18, 9, -20, 0.30),
            f'<circle cx="198" cy="184" r="10" fill="{c3}" stroke="{S}" stroke-width="3.5"/>',
            f'<circle cx="274" cy="184" r="10" fill="{c3}" stroke="{S}" stroke-width="3.5"/>',
            *cute_eyes(216, 256, 166, r=10.5, iris=eye),
            f'<path d="M222,190 Q236,202 250,190" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 707:  # Klefki: mischievous floating metallic keyring fairy with keyhole face & 4 ornate dangling keys!
        s += [
            # Big circular open metallic keyring looping smoothly around body!
            f'<circle cx="256" cy="276" r="102" fill="none" stroke="{S}" stroke-width="28"/>',
            f'<circle cx="256" cy="276" r="102" fill="none" stroke="{c1}" stroke-width="14"/>',
            # FOUR distinct ornate keys dangling cleanly from the bottom arc of the keyring!
            # Key 1 (far left, silver-bronze ornate)
            f'<g transform="rotate(28 176 340)">'
            f'<circle cx="176" cy="348" r="14" fill="{c3}" stroke="{S}" stroke-width="5.5"/>'
            f'<path d="M170,360 L170,418 L182,418 L182,404 L196,404 L196,392 L182,392 L182,382 L194,382 L194,370 L182,370 L182,360 Z" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>'
            f'</g>',
            # Key 2 (center-left, rosy-pink heart-bow key)
            f'<g transform="rotate(10 228 376)">'
            f'<circle cx="228" cy="378" r="15" fill="{c2}" stroke="{S}" stroke-width="5.5"/>'
            f'<path d="M222,390 L222,442 L234,442 L234,428 L248,428 L248,416 L234,416 L234,390 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>'
            f'</g>',
            # Key 3 (center-right, tall royal gold skeleton key)
            f'<g transform="rotate(-12 284 376)">'
            f'<circle cx="284" cy="378" r="15" fill="{c3}" stroke="{S}" stroke-width="5.5"/>'
            f'<path d="M278,390 L278,444 L290,444 L290,432 L306,432 L306,418 L290,418 L290,406 L302,406 L302,394 L290,394 L290,390 Z" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>'
            f'</g>',
            # Key 4 (far right, silver wing-bow key)
            f'<g transform="rotate(-30 336 340)">'
            f'<circle cx="336" cy="348" r="14" fill="{c1}" stroke="{S}" stroke-width="5.5"/>'
            f'<path d="M330,360 L330,418 L342,418 L342,404 L356,404 L356,390 L342,390 L342,360 Z" fill="{c1}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>'
            f'</g>',
            # Tiny fairy wing-tabs flanking the head
            f'<path d="M196,174 C156,144 134,174 162,202 C176,210 192,204 202,192 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M316,174 C356,144 378,174 350,202 C336,210 320,204 310,192 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Cute horn-ears rising from head top (ring clasp)
            f'<path d="M226,126 C210,88 186,86 184,114 C188,132 204,142 222,144 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M286,126 C302,88 326,86 328,114 C324,132 308,142 290,144 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Metallic fairy head-locket + pink collar trim
            f'<circle cx="256" cy="176" r="56" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M214,216 Q256,238 298,216 L284,242 L256,232 L228,242 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            cel_highlight(234, 146, 20, 9, -22, 0.36),
            # Iconic central KEYHOLE mouth + cute wide bead eyes + pink cheeks!
            *dot_eyes(228, 284, 168, r=9, color=eye),
            f'<circle cx="212" cy="186" r="10" fill="{c2}" opacity="0.72"/>',
            f'<circle cx="300" cy="186" r="10" fill="{c2}" opacity="0.72"/>',
            f'<circle cx="256" cy="184" r="11" fill="{S}"/>',
            f'<polygon points="249,190 263,190 268,214 244,214" fill="{S}"/>',
        ]
        return s

    if dex == 708:  # Phantump: spooky-cute floating tree-stump spirit with leafy forked branch-horns & glowing red eyes!
        s += [
            # Trailing wispy smoky ghost lower body & curled spectral tail!
            f'<path d="M196,294 C182,344 196,396 256,412 C316,396 330,344 316,294 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M236,396 C244,424 274,432 296,412 C276,412 268,398 272,388 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Wispy floating ghost arms reaching outward
            f'<path d="M192,306 C144,296 114,322 118,354 C144,358 172,346 196,330 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M320,306 C368,296 398,322 394,354 C368,358 340,346 316,330 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Twin forked branch-horns sprouting from hollow stump helmet + lush green/autumn leaves!
            f'<path d="M196,174 C162,130 144,96 154,78 C174,88 190,116 214,158 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M316,174 C350,130 368,96 358,78 C338,88 322,116 298,158 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M158,124 C122,98 92,114 96,144 C122,154 148,148 168,136 Z" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M168,94 C174,60 206,56 218,84 C204,104 186,108 168,94 Z" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M354,124 C390,98 420,114 416,144 C390,154 364,148 344,136 Z" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M344,94 C338,60 306,56 294,84 C308,104 326,108 344,94 Z" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Rugged hollow wooden tree-stump helmet framing its dark ghostly face!
            f'<path d="M164,256 C158,196 176,146 212,140 L236,164 L256,136 L276,164 L300,140 C336,146 354,196 348,256 L334,306 L306,290 L282,312 L256,294 L230,312 L206,290 L178,306 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Bark grain lines + cel shading on stump
            f'<path d="M188,174 L184,220 M324,174 L328,220" stroke="{S}" stroke-width="4.5" opacity="0.45" stroke-linecap="round"/>',
            cel_shadow("M332,164 C350,206 346,262 330,302 L304,288 C322,254 330,210 326,166 Z", 0.20),
            cel_highlight(204, 168, 18, 9, -24, 0.25),
            # Dark shadowy hollow face cavity + glowing crimson ghost eyes & surprised O-mouth!
            f'<ellipse cx="256" cy="238" rx="60" ry="54" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="232" cy="232" rx="14" ry="18" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            f'<ellipse cx="280" cy="232" rx="14" ry="18" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="228" cy="226" r="5" fill="#fef08a"/>',
            f'<circle cx="276" cy="226" r="5" fill="#fef08a"/>',
            f'<ellipse cx="256" cy="264" rx="10" ry="13" fill="{eye}" stroke="{S}" stroke-width="3.5"/>',
        ]
        return s

    if dex == 709:  # Trevenant: terrifying haunted ent-tree with spider-like wooden root legs, clawed branch arms, leafy canopy & cyclops red eye!
        s += [
            # Wild billowing dark-green (crimson shiny!) leafy tree canopy crowning the top!
            f'<path d="M126,164 C96,126 126,76 176,88 C196,52 256,42 296,74 C346,56 400,86 386,138 C406,166 376,204 334,196 L178,196 C136,204 108,186 126,164 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(210, 92, 34, 14, -18, 0.24),
            # Six splayed spider-like gnarled wooden root-legs anchoring Trevenant!
            f'<path d="M210,334 L138,396 L164,412 L226,356 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M236,348 L208,414 L236,418 L254,358 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M276,348 L304,414 L276,418 L258,358 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M302,334 L374,396 L348,412 L286,356 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Enormous sweeping gnarled clawed branch-arms with leafy shoulder tufts!
            f'<path d="M196,246 L112,216 L66,244 L104,264 L82,294 L126,282 L144,252 L202,276 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M316,246 L400,216 L446,244 L408,264 L430,294 L386,282 L368,252 L310,276 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="146" cy="222" rx="34" ry="22" transform="rotate(-18 146 222)" fill="{c2}" stroke="{S}" stroke-width="6.5"/>',
            f'<ellipse cx="366" cy="222" rx="34" ry="22" transform="rotate(18 366 222)" fill="{c2}" stroke="{S}" stroke-width="6.5"/>',
            # Massive gnarled ancient oak trunk torso + spiked wooden crown horns
            f'<path d="M196,178 L184,136 L220,164 L256,128 L292,164 L328,136 L316,178 C328,236 322,318 300,356 L212,356 C190,318 184,236 196,178 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M214,296 L210,342 M298,296 L302,342" stroke="{S}" stroke-width="5" opacity="0.45" stroke-linecap="round"/>',
            cel_shadow("M310,188 C324,242 318,314 298,352 L266,352 C290,314 300,252 302,190 Z", 0.22),
            # Jagged shadowy trunk-face fissure + ONE blazing menacing cyclops crimson eye!
            f'<path d="M214,224 L256,204 L298,224 L286,276 L256,294 L226,276 Z" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="242" r="22" fill="{eye}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="256" cy="242" r="10" fill="#fef08a"/>',
            f'<circle cx="256" cy="242" r="4.5" fill="{S}"/>',
            f'<path d="M228,284 L242,272 L256,288 L270,272 L284,284" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 710:  # Pumpkaboo: floating Halloween pumpkin-ghost with ribbed lantern lower body, dark cat-eared upper hood & glowing holes!
        s += [
            # Plump ribbed jack-o'-lantern pumpkin lower body!
            f'<path d="M142,318 C134,258 182,226 256,226 C330,226 378,258 370,318 C364,376 318,408 256,410 C194,408 148,376 142,318 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Ribbed pumpkin vertical seams
            f'<path d="M204,234 C182,292 184,356 212,402 M308,234 C330,292 328,356 300,402 M256,228 L256,408" fill="none" stroke="{S}" stroke-width="5" opacity="0.45"/>',
            cel_shadow("M356,274 C374,318 352,384 256,406 C312,388 348,342 348,276 Z", 0.20),
            # Iconic glowing golden jack-o'-lantern circular belly light holes!
            f'<circle cx="218" cy="340" r="20" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="294" cy="340" r="20" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="214" cy="334" r="6" fill="#ffffff" opacity="0.55"/>',
            f'<circle cx="290" cy="334" r="6" fill="#ffffff" opacity="0.55"/>',
            # Scalloped dark-brown/black ghostly skirt-hood rising into cat-eared spirit head!
            f'<path d="M162,258 C172,226 198,214 212,196 L212,158 C216,124 238,112 256,112 C274,112 296,124 300,158 L300,196 C314,214 340,226 350,258 L322,276 L296,256 L274,282 L256,262 L238,282 L216,256 L190,276 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Curly twin cat-horn tufts swirling outward from top of head!
            f'<path d="M222,126 C188,82 142,84 140,118 C144,136 168,136 178,122 C190,136 206,144 222,144 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M290,126 C324,82 370,84 372,118 C368,136 344,136 334,122 C322,136 306,144 290,144 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Little ghostly wing-arms
            f'<path d="M188,224 C150,214 134,234 150,252 L192,246 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M324,224 C362,214 378,234 362,252 L320,246 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            cel_highlight(236, 134, 16, 8, -20, 0.24),
            # Glowing golden eyes + cute fang smile
            *cute_eyes(234, 278, 174, r=10.5, iris="#0f172a", sclera=eye),
            f'<path d="M236,198 Q256,214 276,198" fill="none" stroke="{c3}" stroke-width="4.5" stroke-linecap="round"/>',
            f'<polygon points="242,200 247,212 252,202" fill="#ffffff"/>',
            f'<polygon points="270,200 265,212 260,202" fill="#ffffff"/>',
        ]
        return s

    if dex == 711:  # Gourgeist: eerie elegant pumpkin-witch with ribbed pumpkin gown, slender tall neck & sweeping twin hair-arms!
        s += [
            # TWO massive sweeping curled hair-like arms arching gracefully from head down to waist!
            f'<path d="M232,102 C156,96 98,162 106,244 C112,286 146,310 176,292 C160,268 152,226 164,186 C178,150 206,134 234,132 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M280,102 C356,96 414,162 406,244 C400,286 366,310 336,292 C352,268 360,226 348,186 C334,150 306,134 278,132 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Pale hand-like hair tips
            f'<path d="M134,274 L112,302 L144,296 L154,316 L176,292 Z" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<path d="M378,274 L400,302 L368,296 L358,316 L336,292 Z" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Wide ribbed jack-o'-lantern pumpkin-gown skirt!
            f'<path d="M148,332 C142,272 188,248 256,248 C324,248 370,272 364,332 C358,386 314,412 256,414 C198,412 154,386 148,332 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M204,256 C184,306 188,366 216,408 M308,256 C328,306 324,366 296,408 M256,250 L256,412" fill="none" stroke="{S}" stroke-width="5" opacity="0.45"/>',
            cel_shadow("M350,288 C368,328 346,388 256,410 C310,392 344,348 344,290 Z", 0.20),
            # Glowing golden lantern circles on pumpkin gown
            f'<circle cx="218" cy="354" r="18" fill="#fde047" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="294" cy="354" r="18" fill="#fde047" stroke="{S}" stroke-width="5"/>',
            # Scalloped dark gothic corset waist + tall slender pale neck!
            f'<path d="M196,264 L222,288 L256,268 L290,288 L316,264 L292,230 L220,230 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M236,166 L228,238 L284,238 L276,166 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Small sly witch-pumpkin head + curled hair stem atop
            f'<path d="M244,94 C244,62 272,56 280,76 C268,84 264,92 266,104 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="134" rx="44" ry="38" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M214,126 C222,94 290,94 298,126 L278,116 L256,128 L234,116 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            cel_highlight(240, 114, 14, 7, -18, 0.28),
            *fierce_eyes(236, 276, 138, w=20, h=12, iris="#0f172a", sclera=eye),
            f'<path d="M238,156 Q256,168 274,156" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 712:  # Bergmite: angular faceted glacier-ice tortoise with jagged crystal dorsal ridge & fierce yellow eyes!
        s += [
            # Four sturdy faceted ice-chunk feet
            f'<polygon points="154,354 142,404 190,406 202,358" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="358,354 370,404 322,406 310,358" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="212,366 208,412 248,412 250,368" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="300,366 304,412 264,412 262,368" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Dark icy under-hull cavity
            f'<polygon points="146,320 256,304 366,320 352,374 256,386 160,374" fill="{c3}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Iconic angular jagged glacier-crystal carapace rising to twin crystalline peaks!
            f'<polygon points="116,326 146,214 218,128 264,174 314,136 372,226 396,326 324,344 256,324 188,344" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Frosted top snow-ice bevel facets (turns golden-yellow in Shiny!)
            f'<polygon points="146,214 218,128 264,174 236,244 176,258" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="264,174 314,136 372,226 316,256 266,232" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Crystalline crack & facet lines across glacier shell
            f'<path d="M218,128 L236,244 L188,344 M314,136 L316,256 L324,344 M176,258 L266,232" fill="none" stroke="{S}" stroke-width="4.5" opacity="0.5" stroke-linejoin="round"/>',
            cel_shadow("M372,226 L396,326 L324,344 L316,256 Z", 0.22),
            cel_highlight(214, 174, 24, 10, -34, 0.36),
            # Dark tucked face cavity peering fiercely from beneath angular ice overhang!
            f'<polygon points="184,322 256,306 328,322 316,368 256,378 196,368" fill="#0f172a" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            *fierce_eyes(226, 286, 338, w=26, h=14, iris="#0f172a", sclera=eye),
            f'<path d="M236,360 L256,354 L276,360" fill="none" stroke="{c2}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 713:  # Avalugg: colossal flat-topped glacial aircraft-carrier tortoise with wide ice plateau & massive pillar legs!
        s += [
            # Four massive chiseled glacial ice-pillar legs!
            f'<polygon points="114,332 98,412 162,414 178,342" fill="{c3}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="398,332 414,412 350,414 334,342" fill="{c3}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="184,346 176,418 232,418 238,352" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="328,346 336,418 280,418 274,352" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Massive wide faceted iceberg lower cliff body
            f'<polygon points="62,216 450,216 426,338 352,366 160,366 86,338" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Iconic ultra-flat aircraft-carrier glacier tabletop plateau!
            f'<polygon points="62,216 112,168 400,168 450,216 392,238 120,238" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Deep chiseled glacial fissure cracks across cliffs & deck
            f'<path d="M138,238 L156,304 L128,350 M374,238 L356,304 L384,350 M186,168 L206,216 M326,168 L306,216" fill="none" stroke="{c3}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M138,238 L156,304 L128,350 M374,238 L356,304 L384,350" fill="none" stroke="{S}" stroke-width="4" opacity="0.5"/>',
            cel_shadow("M450,216 L426,338 L352,366 L364,242 Z", 0.22),
            cel_highlight(256, 194, 78, 12, 0, 0.34),
            # Heavy angular chiseled tortoise head & jagged ice jaw jutting forward center!
            f'<polygon points="184,256 256,244 328,256 336,338 294,376 218,376 176,338" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="196,262 256,252 316,262 308,292 204,292" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Intense glowing yellow eyes + jagged frozen jaw line
            *fierce_eyes(224, 288, 304, w=28, h=14, iris="#dc2626", sclera=eye),
            f'<path d="M196,334 L224,350 L256,336 L288,350 L316,334" fill="none" stroke="{S}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 714:  # Noibat: ultrasonic purple/teal bat with ENORMOUS concentric speaker-cone ears & wide bat wings!
        s += [
            # Wide jagged bat wings with hooked wing-thumbs spread left & right
            f'<path d="M214,274 C144,236 78,248 56,294 C88,308 112,302 106,334 C138,328 164,334 180,356 L218,330 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M298,274 C368,236 434,248 456,294 C424,308 400,302 406,334 C374,328 348,334 332,356 L294,330 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M108,272 L192,298 M404,272 L320,298" stroke="{c1}" stroke-width="5.5" stroke-linecap="round"/>',
            # Tiny perched bat feet
            f'<path d="M224,368 L214,406 L238,408 L244,372 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M288,368 L298,406 L274,408 L268,372 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Compact fuzzy bat torso + fluffy purple/teal collar ruff
            f'<ellipse cx="256" cy="316" rx="52" ry="58" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M204,276 L224,312 L256,294 L288,312 L308,276 L292,254 L220,254 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            cel_shadow("M302,292 C312,324 294,366 256,372 C284,360 296,330 296,294 Z", 0.20),
            # ENORMOUS horn-like ultrasonic SPEAKER-CONE EARS wider than its body!
            f'<path d="M214,196 C164,104 96,74 74,114 C64,162 114,224 196,236 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M298,196 C348,104 416,74 438,114 C448,162 398,224 316,236 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Concentric acoustic subwoofer speaker rings inside both giant ears!
            f'<ellipse cx="136" cy="158" rx="44" ry="30" transform="rotate(34 136 158)" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="140" cy="162" rx="22" ry="15" transform="rotate(34 140 162)" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<ellipse cx="376" cy="158" rx="44" ry="30" transform="rotate(-34 376 158)" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="372" cy="162" rx="22" ry="15" transform="rotate(-34 372 162)" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            # Fluffy rounded bat head + upturned pig-bat nose + glowing golden eyes!
            f'<ellipse cx="256" cy="214" rx="58" ry="52" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            cel_highlight(234, 184, 20, 9, -20, 0.28),
            *cute_eyes(230, 282, 210, r=12.5, iris="#0f172a", sclera=eye),
            f'<ellipse cx="256" cy="226" rx="14" ry="9" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="251" cy="226" r="2.5" fill="{S}"/><circle cx="261" cy="226" r="2.5" fill="{S}"/>',
            f'<path d="M236,244 Q256,256 276,244" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
            f'<polygon points="242,246 247,256 252,248" fill="#ffffff"/>',
            f'<polygon points="270,246 265,256 260,248" fill="#ffffff"/>',
        ]
        return s

    if dex == 715:  # Noivern: fierce sonic boom wyvern with huge jagged wings, fluffy teal/white mane & giant dual subwoofer ears!
        s += [
            # Whip-like barbed wyvern dragon tail sweeping right
            f'<path d="M286,350 C362,374 426,348 446,294 C422,314 378,334 294,326 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="446,294 426,272 458,274 452,312" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # MASSIVE jagged sonic wyvern wings with vivid teal/crimson acoustic membranes & hooked claws!
            f'<path d="M222,238 C148,154 74,142 42,188 C62,238 92,262 82,306 C122,296 154,310 176,344 L224,296 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M290,238 C364,154 438,142 470,188 C450,238 420,262 430,306 C390,296 358,310 336,344 L288,296 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M214,248 C154,184 94,174 68,202 C90,238 112,256 108,284 C142,282 168,294 186,318 L218,286 Z" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<path d="M298,248 C358,184 418,174 444,202 C422,238 400,256 404,284 C370,282 344,294 326,318 L294,286 Z" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Hooked purple/red wing-claws at top joints
            f'<polygon points="94,166 74,132 114,156" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="418,166 438,132 398,156" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Powerful clawed wyvern hind legs
            f'<path d="M216,326 L186,404 L224,412 L248,340 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M296,326 L326,404 L288,412 L264,340 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Sleek muscular wyvern torso + armored purple chest + fluffy neck mane!
            f'<path d="M210,224 C194,274 206,342 256,350 C306,342 318,274 302,224 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="222,262 256,288 290,262 280,328 256,342 232,328" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M190,228 L214,264 L236,246 L256,274 L276,246 L298,264 L322,228 L300,202 L212,202 Z" fill="#f8fafc" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # MASSIVE dual concentric subwoofer-speaker wyvern ears jutting dramatically upward!
            f'<path d="M226,158 C184,84 128,54 106,86 C100,130 144,178 206,192 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M286,158 C328,84 384,54 406,86 C412,130 368,178 306,192 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="156" cy="126" rx="34" ry="22" transform="rotate(36 156 126)" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            f'<ellipse cx="158" cy="128" rx="15" ry="10" transform="rotate(36 158 128)" fill="{S}"/>',
            f'<ellipse cx="356" cy="126" rx="34" ry="22" transform="rotate(-36 356 126)" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            f'<ellipse cx="354" cy="128" rx="15" ry="10" transform="rotate(-36 354 128)" fill="{S}"/>',
            # Sharp reptilian bat-dragon head + fierce golden eyes + fanged snarl!
            f'<path d="M208,176 C210,136 232,122 256,122 C280,122 302,136 304,176 L282,216 L256,226 L230,216 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_highlight(240, 140, 16, 7, -18, 0.26),
            *fierce_eyes(234, 278, 174, w=24, h=14, iris="#0f172a", sclera=eye),
            f'<path d="M236,204 L256,214 L276,204" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
            f'<polygon points="242,206 246,216 252,208" fill="#ffffff"/>',
            f'<polygon points="270,206 266,216 260,208" fill="#ffffff"/>',
        ]
        return s

    if dex == 716:  # Xerneas: legendary Life Stag with towering symmetrical rainbow-gemmed golden antlers & sword-blade legs!
        s += [
            # GLORIOUS towering 8-branched golden antlers crowned with multi-colored rainbow prism gems!
            f'<path d="M234,158 C184,142 126,104 94,58 M168,128 C144,96 140,68 152,48 M142,110 C104,110 74,126 58,150 M200,144 C188,108 192,76 212,56" fill="none" stroke="{S}" stroke-width="20" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M234,158 C184,142 126,104 94,58 M168,128 C144,96 140,68 152,48 M142,110 C104,110 74,126 58,150 M200,144 C188,108 192,76 212,56" fill="none" stroke="{c3}" stroke-width="10.5" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M278,158 C328,142 386,104 418,58 M344,128 C368,96 372,68 360,48 M370,110 C408,110 438,126 454,150 M312,144 C324,108 320,76 300,56" fill="none" stroke="{S}" stroke-width="20" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M278,158 C328,142 386,104 418,58 M344,128 C368,96 372,68 360,48 M370,110 C408,110 438,126 454,150 M312,144 C324,108 320,76 300,56" fill="none" stroke="{c3}" stroke-width="10.5" stroke-linecap="round" stroke-linejoin="round"/>',
            # Radiant Active-Mode Rainbow Prism Crystals along both antlers!
            f'<circle cx="94" cy="58" r="11" fill="#ec4899" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="152" cy="48" r="10" fill="#38bdf8" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="58" cy="150" r="10" fill="#f97316" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="212" cy="56" r="10" fill="#4ade80" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="418" cy="58" r="11" fill="#ec4899" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="360" cy="48" r="10" fill="#38bdf8" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="454" cy="150" r="10" fill="#f97316" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="300" cy="56" r="10" fill="#4ade80" stroke="{S}" stroke-width="4"/>',
            # Sleek tapered sword-blade stag legs (black Normal, pure white Shiny!) with golden ankle accents
            f'<path d="M188,308 L168,424 L190,424 L214,320 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M224,316 L216,426 L236,426 L246,322 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M288,316 L296,426 L276,426 L266,322 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M324,308 L344,424 L322,424 L298,320 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Regal stag torso (blue/cyan upper chest, obsidian/white lower flanks)
            f'<path d="M182,258 C174,300 198,334 256,336 C314,334 338,300 330,258 C312,240 200,240 182,258 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Proud royal blue/cyan neck & dramatic flaring chest plumage!
            f'<path d="M224,186 L206,256 L176,274 L218,292 L256,324 L294,292 L336,274 L306,256 L288,186 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M256,238 L256,314 M228,256 L256,282 L284,256" fill="none" stroke="{c3}" stroke-width="6.5" stroke-linecap="round"/>',
            cel_shadow("M318,266 C332,296 312,326 256,334 C294,322 316,298 312,268 Z", 0.18),
            # Noble stag head with cheek crests & X-glint sapphire eyes!
            f'<path d="M214,174 C216,136 234,124 256,124 C278,124 296,136 298,174 L276,216 L256,228 L236,216 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="216,184 186,196 222,206" fill="{c1}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="296,184 326,196 290,206" fill="{c1}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            cel_highlight(242, 142, 14, 7, -20, 0.30),
            *fierce_eyes(236, 276, 174, w=22, h=13, iris="#0f172a", sclera=eye),
        ]
        return s

    if dex == 717:  # Yveltal: menacing Destruction Wyvern forming dramatic letter "Y" with 5-clawed crimson/black-or-white wings & tail!
        s += [
            # Sweeping third clawed wing-tail curving down (bottom stem of the iconic "Y"!)
            f'<path d="M226,304 C216,356 224,412 256,442 C288,412 296,356 286,304 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M224,334 L196,386 L236,374 M288,334 L316,386 L276,374" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # HUGE raised crimson & black/white veined wings forming the upper arms of the "Y"!
            f'<path d="M228,228 C164,180 104,126 56,94 C54,158 84,234 156,276 L222,286 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M284,228 C348,180 408,126 456,94 C458,158 428,234 356,276 L290,286 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Dramatic dark-black (pure white Shiny "bacon bird"!) outer wing armor & jagged branching veins!
            f'<path d="M56,94 L98,130 L132,166 L216,232" fill="none" stroke="{c2}" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M456,94 L414,130 L380,166 L296,232" fill="none" stroke="{c2}" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M110,184 L168,216 M124,224 L182,248 M402,184 L344,216 M388,224 L330,248" stroke="{c2}" stroke-width="9" stroke-linecap="round"/>',
            # Iconic 5-clawed wing-hand tips at the top of both wings!
            f'<polygon points="74,114 34,64 78,86 64,46 102,94 114,56 118,118" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<polygon points="438,114 478,64 434,86 448,46 410,94 398,56 394,118" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Armored wyvern chest & crimson belly
            f'<path d="M214,220 C198,266 212,324 256,334 C300,324 314,266 298,220 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M222,254 L256,282 L290,254 M226,288 L256,312 L286,288" fill="none" stroke="{c2}" stroke-width="8" stroke-linecap="round"/>',
            # Shaggy silver-white vulture neck mane ruff!
            f'<path d="M196,216 L214,254 L238,236 L256,262 L274,236 L298,254 L316,216 L296,192 L216,192 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Swept-back twin dark/white head horns + fierce hooked vulture-wyvern head!
            f'<path d="M224,154 C194,116 174,104 166,126 C178,148 198,166 222,174 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M288,154 C318,116 338,104 346,126 C334,148 314,166 290,174 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M214,174 C216,138 236,124 256,124 C276,124 296,138 298,174 L276,212 L256,226 L236,212 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_highlight(242, 140, 14, 7, -18, 0.28),
            *fierce_eyes(236, 276, 172, w=24, h=14, iris="#0f172a", sclera=eye),
            f'<path d="M242,190 L256,182 L270,190 L256,218 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 718:  # Zygarde (50% Forme): coiled emerald-hexagon order serpent with hooded cape frills & 5-pronged fanning tail!
        s += [
            # Coiled heavy armored serpent lower body & 5-pronged fanned hexagonal tail!
            f'<path d="M136,368 C134,316 184,292 256,294 C328,292 380,316 378,368 C374,404 326,418 256,416 C186,418 138,404 136,368 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="366,356 432,334 404,368 442,382 394,394 422,420 356,396" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="390,368 424,354 416,384" fill="{c2}" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            # Dramatic hooded cobra-dragon winged shoulder frills flaring left & right with glowing hexagons!
            f'<path d="M222,196 C158,154 92,158 64,202 C78,248 118,284 196,288 L224,264 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M290,196 C354,154 420,158 448,202 C434,248 394,284 316,288 L288,264 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Glowing emerald/teal hexagonal scales lining the hooded frills!
            f'<polygon points="108,196 130,184 152,196 152,220 130,232 108,220" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<polygon points="158,224 180,212 202,224 202,248 180,260 158,248" fill="{c3}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<polygon points="404,196 382,184 360,196 360,220 382,232 404,220" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<polygon points="354,224 332,212 310,224 310,248 332,260 354,248" fill="{c3}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            # Towering armored serpent neck & chest with luminous hexagonal plates!
            f'<path d="M212,174 C196,232 198,308 256,336 C314,308 316,232 300,174 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="256,220 278,234 278,260 256,274 234,260 234,234" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<polygon points="256,282 276,296 276,320 256,334 236,320 236,296" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<polygon points="196,356 218,344 240,356 240,378 218,390 196,378" fill="{c2}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<polygon points="272,356 294,344 316,356 316,378 294,390 272,378" fill="{c2}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            # Angular armored cobra-dragon head + glowing split crest + four diamond-glow eyes!
            f'<polygon points="214,132 188,82 238,118 256,74 274,118 324,82 298,132" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M206,154 C210,122 234,112 256,112 C278,112 302,122 306,154 L288,196 L256,210 L224,196 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="256,120 270,136 256,152 242,136" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            # Iconic glowing faceted Zygarde compound eyes!
            f'<polygon points="218,154 242,162 234,178 216,170" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            f'<polygon points="294,154 270,162 278,178 296,170" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="228" cy="164" r="3" fill="{c2}"/><circle cx="284" cy="164" r="3" fill="{c2}"/>',
        ]
        return s

    if dex == 719:  # Diancie: ethereal jewel-princess with faceted pink diamond crown, billowing ballgown & giant quartz stone base!
        s += [
            # Massive gleaming polygonal pink-diamond & dark-stone lower base floating below!
            f'<polygon points="186,330 256,310 326,330 342,384 256,428 170,384" fill="#475569" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="256,328 294,368 256,418 218,368" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<polygon points="256,342 276,368 256,396 236,368" fill="#ffffff" opacity="0.35"/>',
            f'<polygon points="188,354 156,368 184,398 206,380" fill="{c1}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="324,354 356,368 328,398 306,380" fill="{c1}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Flowing diamond-tipped ribbon sashes streaming gracefully left & right
            f'<path d="M214,264 C162,276 124,306 116,346 C144,344 172,324 206,294 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M298,264 C350,276 388,306 396,346 C368,344 340,324 306,294 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Regal flared princess ballgown (snow-white Normal, obsidian-black Shiny!) + golden waist ring!
            f'<path d="M218,236 C192,278 168,324 166,356 Q256,384 346,356 C344,324 320,278 294,236 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M214,254 Q256,274 298,254" fill="none" stroke="{c3}" stroke-width="9" stroke-linecap="round"/>',
            # Sparkling pink diamond chest brooch!
            f'<polygon points="256,256 276,282 256,308 236,282" fill="{c1}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            cel_shadow("M314,274 C332,304 342,334 342,354 L288,366 C312,340 318,308 310,276 Z", 0.16),
            # Shimmering multi-faceted pink diamond crystal headpiece & ear-shards!
            f'<polygon points="196,174 146,112 204,116 232,66 256,106 280,66 308,116 366,112 316,174" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="178,198 134,196 154,242 198,224" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="334,198 378,196 358,242 314,224" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="232,66 256,106 244,142 204,116" fill="#ffffff" opacity="0.28"/>',
            # Golden tiara band & central forehead gem
            f'<path d="M204,162 Q256,144 308,162" fill="none" stroke="{c3}" stroke-width="9" stroke-linecap="round"/>',
            f'<polygon points="256,136 270,154 256,172 242,154" fill="{c3}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            # Delicate princess face + radiant ruby-red anime eyes
            f'<ellipse cx="256" cy="198" rx="48" ry="42" fill="#f8fafc" stroke="{S}" stroke-width="7.5"/>',
            cel_highlight(238, 176, 16, 8, -20, 0.30),
            *cute_eyes(234, 278, 198, r=11.5, iris=eye, blush="#f472b6"),
            f'<path d="M246,220 Q256,228 266,220" fill="none" stroke="{S}" stroke-width="4" stroke-linecap="round"/>',
        ]
        return s

    if dex == 720:  # Hoopa (Confined): mischievous levitating djinn with golden teleport rings around horns, waist & detached floating hands!
        s += [
            # Giant gleaming GOLDEN TELEPORTATION RING encircling Hoopa's floating torso!
            f'<ellipse cx="256" cy="316" rx="94" ry="34" fill="none" stroke="{S}" stroke-width="24"/>',
            f'<ellipse cx="256" cy="316" rx="94" ry="34" fill="none" stroke="{c2}" stroke-width="13"/>',
            # Floating tapered djinn lower body & magenta waist sash
            f'<path d="M214,256 C198,304 206,368 256,404 C306,368 314,304 298,256 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M206,274 Q256,296 306,274 L300,302 Q256,322 212,302 Z" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="256,272 272,292 256,312 240,292" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            cel_shadow("M294,268 C306,310 296,362 256,396 C284,364 294,318 288,270 Z", 0.18),
            # Front arc of golden torso ring overlapping torso!
            f'<path d="M162,316 A94,34 0 0,0 350,316" fill="none" stroke="{S}" stroke-width="24" stroke-linecap="round"/>',
            f'<path d="M162,316 A94,34 0 0,0 350,316" fill="none" stroke="{c2}" stroke-width="13" stroke-linecap="round"/>',
            # TWO detached mischievous floating djinn hands ringed by golden wrist hoops!
            f'<circle cx="132" cy="252" r="24" fill="none" stroke="{S}" stroke-width="14"/>',
            f'<circle cx="132" cy="252" r="24" fill="none" stroke="{c2}" stroke-width="7.5"/>',
            f'<path d="M120,256 C94,242 78,258 92,282 C108,292 128,284 134,270 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<circle cx="380" cy="252" r="24" fill="none" stroke="{S}" stroke-width="14"/>',
            f'<circle cx="380" cy="252" r="24" fill="none" stroke="{c2}" stroke-width="7.5"/>',
            f'<path d="M392,256 C418,242 434,258 420,282 C404,292 384,284 378,270 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Curved dark-gray djinn horns looped through gleaming golden rings!
            f'<path d="M214,158 C178,128 158,92 174,72 C194,88 206,118 228,144 Z" fill="#475569" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M298,158 C334,128 354,92 338,72 C318,88 306,118 284,144 Z" fill="#475569" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="182" cy="116" rx="22" ry="12" transform="rotate(-38 182 116)" fill="none" stroke="{S}" stroke-width="13"/>',
            f'<ellipse cx="182" cy="116" rx="22" ry="12" transform="rotate(-38 182 116)" fill="none" stroke="{c2}" stroke-width="7"/>',
            f'<ellipse cx="330" cy="116" rx="22" ry="12" transform="rotate(38 330 116)" fill="none" stroke="{S}" stroke-width="13"/>',
            f'<ellipse cx="330" cy="116" rx="22" ry="12" transform="rotate(38 330 116)" fill="none" stroke="{c2}" stroke-width="7"/>',
            # Sweeping magenta ponytail tuft rising from top of head!
            f'<path d="M242,134 C236,88 268,66 296,86 C278,104 272,118 272,136 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Sly grinning djinn head + golden forehead gem + vivid emerald eyes!
            f'<ellipse cx="256" cy="188" rx="54" ry="48" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="160" r="10" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            cel_highlight(236, 162, 16, 8, -20, 0.28),
            *fierce_eyes(232, 280, 190, w=24, h=15, iris=eye, sclera="#fef08a"),
            f'<path d="M228,214 Q256,232 284,214" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 721:  # Volcanion: massive mythical steam-turbine quadruped with iconic GIANT ARCHED RING-ARMS overhead & blue steam vents!
        s += [
            # ICONIC GIANT ARCHED STEAM-CANNON RING-ARMS curving high overhead behind Volcanion!
            f'<path d="M138,244 C106,126 172,56 256,56 C340,56 406,126 374,244" fill="none" stroke="{S}" stroke-width="44" stroke-linecap="round"/>',
            f'<path d="M138,244 C106,126 172,56 256,56 C340,56 406,126 374,244" fill="none" stroke="{c1}" stroke-width="28" stroke-linecap="round"/>',
            # Golden mechanical cannon-clasp collar at peak of ring + twin blue steam-nozzle joints!
            f'<rect x="232" y="34" width="48" height="44" rx="10" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<line x1="256" y1="34" x2="256" y2="78" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="152" cy="144" r="16" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="152" cy="144" r="7" fill="{c3}"/>',
            f'<circle cx="360" cy="144" r="16" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="360" cy="144" r="7" fill="{c3}"/>',
            # Four thick heavy armored steam-boiler legs with sharp golden claws!
            f'<path d="M158,316 L138,408 L194,412 L210,332 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M354,316 L374,408 L318,412 L302,332 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M214,330 L204,414 L246,414 L250,338 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M298,330 L308,414 L266,414 L262,338 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M148,386 L192,386 M320,386 L364,386" stroke="{c2}" stroke-width="9" stroke-linecap="round"/>',
            # Massive armored barrel-boiler torso + glowing cyan steam-vent chest cores!
            f'<path d="M144,244 C134,304 166,356 256,360 C346,356 378,304 368,244 C344,218 168,218 144,244 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="184,264 256,294 328,264 316,336 256,352 196,336" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<circle cx="228" cy="306" r="18" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="284" cy="306" r="18" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="224" cy="302" r="6" fill="#ffffff" opacity="0.72"/>',
            f'<circle cx="280" cy="302" r="6" fill="#ffffff" opacity="0.72"/>',
            cel_shadow("M356,256 C372,298 346,346 256,356 C312,344 350,308 350,258 Z", 0.20),
            # Fierce lion-dragon armored head + golden cheek spikes & crown horn!
            f'<polygon points="196,204 150,188 188,236" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="316,204 362,188 324,236" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="234,158 256,114 278,158" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M196,202 C198,158 224,144 256,144 C288,144 314,158 316,202 L296,250 L256,264 L216,250 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(236, 164, 18, 8, -18, 0.28),
            *fierce_eyes(230, 282, 198, w=26, h=15, iris="#0f172a", sclera=eye),
            f'<path d="M226,232 L244,242 L256,230 L268,242 L286,232" fill="none" stroke="{c2}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>',
        ]
        return s

    return None
