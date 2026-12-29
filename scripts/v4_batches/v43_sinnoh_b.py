"""
High-craft v4.3 cel-shaded SVG upgrades for Sinnoh B Pokémon (#441–#493,
skipping #445 Garchomp, #465 Tangrowth, and #481 Mesprit):

  #441 Chatot, #442 Spiritomb, #443 Gible, #444 Gabite, #446 Munchlax,
  #447 Riolu, #448 Lucario, #449 Hippopotas, #450 Hippowdon, #451 Skorupi,
  #452 Drapion, #453 Croagunk, #454 Toxicroak, #455 Carnivine, #456 Finneon,
  #457 Lumineon, #458 Mantyke, #459 Snover, #460 Abomasnow, #461 Weavile,
  #462 Magnezone, #463 Lickilicky, #464 Rhyperior, #466 Electivire, #467 Magmortar,
  #468 Togekiss, #469 Yanmega, #470 Leafeon, #471 Glaceon, #472 Gliscor,
  #473 Mamoswine, #474 Porygon-Z, #475 Gallade, #476 Probopass, #477 Dusknoir,
  #478 Froslass, #479 Rotom, #480 Uxie, #482 Azelf, #483 Dialga,
  #484 Palkia, #485 Heatran, #486 Regigigas, #487 Giratina, #488 Cresselia,
  #489 Phione, #490 Manaphy, #491 Darkrai, #492 Shaymin, #493 Arceus.

Every species satisfies SVG_QUALITY_RULES.md: >= 14 anatomical primitives,
>= 4 curved paths/polygons, cel-shading shadows + specular highlights,
expressive species-accurate eyes, and verified authentic Normal & Shiny palettes.
"""
from __future__ import annotations

from typing import Dict, List
from v4_batches.svg_primitives import OUTLINE, cel_highlight, cel_shadow, cute_eyes, fierce_eyes, dot_eyes

# Verified authentic Normal ("np") and Shiny ("sp") 5-tuples: (bg, c1, c2, c3, eye)
V43_PALETTE_OVERRIDES_SINNOH_B: Dict[int, dict] = {
    441: {"curated": True, "np": ("#182d42","#1e293b","#38bdf8","#facc15","#22c55e"), "sp": ("#2b1c42","#3730a3","#ec4899","#facc15","#ef4444")},
    442: {"curated": True, "np": ("#2b1a3d","#9333ea","#4ade80","#a89f91","#22c55e"), "sp": ("#163242","#38bdf8","#a855f7","#94a3b8","#c084fc")},
    443: {"curated": True, "np": ("#1a2b42","#3b82f6","#ef4444","#93c5fd","#facc15"), "sp": ("#162a42","#2563eb","#facc15","#60a5fa","#fde047")},
    444: {"curated": True, "np": ("#182942","#2563eb","#ef4444","#facc15","#fde047"), "sp": ("#162245","#1d4ed8","#f97316","#fde047","#facc15")},
    446: {"curated": True, "np": ("#15303d","#0d9488","#fef3c7","#14b8a6","#1e293b"), "sp": ("#162a45","#2563eb","#fef3c7","#3b82f6","#1e293b")},
    447: {"curated": True, "np": ("#162a45","#3b82f6","#1e293b","#fde047","#dc2626"), "sp": ("#3a3114","#facc15","#1e293b","#38bdf8","#dc2626")},
    448: {"curated": True, "np": ("#162945","#2563eb","#1e293b","#fef08a","#dc2626"), "sp": ("#3a3014","#eab308","#1e293b","#38bdf8","#dc2626")},
    449: {"curated": True, "np": ("#382e1c","#d4a359","#92542b","#fef3c7","#1e293b"), "sp": ("#333318","#a3a642","#6b6e2a","#fef3c7","#1e293b")},
    450: {"curated": True, "np": ("#382c1a","#ca8a3e","#78350f","#fef3c7","#dc2626"), "sp": ("#2e331a","#849438","#4d5e24","#fef3c7","#dc2626")},
    451: {"curated": True, "np": ("#2b1e40","#7e22ce","#c084fc","#f8fafc","#1e293b"), "sp": ("#3d1c22","#dc2626","#f87171","#f8fafc","#1e293b")},
    452: {"curated": True, "np": ("#291a40","#6b21a8","#a855f7","#38bdf8","#ef4444"), "sp": ("#3d1c26","#be123c","#fb7185","#38bdf8","#facc15")},
    453: {"curated": True, "np": ("#1a2a45","#2563eb","#f97316","#1e293b","#facc15"), "sp": ("#163838","#2dd4bf","#f43f5e","#1e293b","#facc15")},
    454: {"curated": True, "np": ("#182645","#2563eb","#dc2626","#1e293b","#facc15"), "sp": ("#163838","#14b8a6","#ec4899","#1e293b","#facc15")},
    455: {"curated": True, "np": ("#1f381c","#84cc16","#ef4444","#facc15","#16a34a"), "sp": ("#2d381c","#a3e635","#f97316","#fde047","#15803d")},
    456: {"curated": True, "np": ("#182a45","#1e293b","#38bdf8","#f472b6","#f472b6"), "sp": ("#33261c","#6b4423","#facc15","#f472b6","#facc15")},
    457: {"curated": True, "np": ("#162642","#1e293b","#38bdf8","#f472b6","#38bdf8"), "sp": ("#33241c","#5c3a21","#facc15","#fb7185","#fde047")},
    458: {"curated": True, "np": ("#162c45","#38bdf8","#e0f2fe","#2563eb","#1e293b"), "sp": ("#163442","#22d3ee","#f0f9ff","#0284c7","#1e293b")},
    459: {"curated": True, "np": ("#1e3824","#f8fafc","#22c55e","#92400e","#dc2626"), "sp": ("#162c42","#f8fafc","#3b82f6","#92400e","#dc2626")},
    460: {"curated": True, "np": ("#1c3824","#f8fafc","#16a34a","#38bdf8","#facc15"), "sp": ("#162a45","#f8fafc","#2563eb","#60a5fa","#facc15")},
    461: {"curated": True, "np": ("#1c2236","#1e293b","#ef4444","#facc15","#ef4444"), "sp": ("#3d2036","#ec4899","#facc15","#38bdf8","#dc2626")},
    462: {"curated": True, "np": ("#242936","#94a3b8","#ef4444","#3b82f6","#facc15"), "sp": ("#242938","#cbd5e1","#38bdf8","#1e293b","#facc15")},
    463: {"curated": True, "np": ("#3d2232","#f472b6","#fef3c7","#f43f5e","#1e293b"), "sp": ("#3a3114","#facc15","#fef9c3","#f472b6","#1e293b")},
    464: {"curated": True, "np": ("#33241c","#475569","#f97316","#e2e8f0","#ef4444"), "sp": ("#382c16","#57534e","#facc15","#fef9c3","#ef4444")},
    466: {"curated": True, "np": ("#3a3014","#facc15","#1e293b","#ef4444","#dc2626"), "sp": ("#3d2714","#f59e0b","#1e293b","#38bdf8","#38bdf8")},
    467: {"curated": True, "np": ("#3d1c1c","#ef4444","#facc15","#f472b6","#facc15"), "sp": ("#3d1e32","#ec4899","#facc15","#f9a8d4","#fde047")},
    468: {"curated": True, "np": ("#262c3d","#f8fafc","#ef4444","#2563eb","#1e293b"), "sp": ("#383124","#fef3c7","#2563eb","#ef4444","#1e293b")},
    469: {"curated": True, "np": ("#1a3824","#16a34a","#dc2626","#bae6fd","#facc15"), "sp": ("#162c45","#0ea5e9","#f97316","#e0f2fe","#facc15")},
    470: {"curated": True, "np": ("#24381e","#fef3c7","#22c55e","#92400e","#78350f"), "sp": ("#2c381a","#fde047","#16a34a","#78350f","#78350f")},
    471: {"curated": True, "np": ("#162e42","#bae6fd","#38bdf8","#0284c7","#1e3a8a"), "sp": ("#182c45","#f0f9ff","#60a5fa","#1d4ed8","#1e3a8a")},
    472: {"curated": True, "np": ("#261e40","#5b21b6","#f43f5e","#facc15","#fde047"), "sp": ("#162c45","#2563eb","#facc15","#fef08a","#facc15")},
    473: {"curated": True, "np": ("#36261c","#9a5b32","#f8fafc","#38bdf8","#1e293b"), "sp": ("#2a381a","#65a30d","#f8fafc","#fde047","#1e293b")},
    474: {"curated": True, "np": ("#3d1e2b","#f43f5e","#38bdf8","#facc15","#1e293b"), "sp": ("#1b2a47","#3b82f6","#c084fc","#facc15","#1e293b")},
    475: {"curated": True, "np": ("#1c3828","#f8fafc","#22c55e","#ef4444","#dc2626"), "sp": ("#182a45","#f8fafc","#2563eb","#f97316","#ea580c")},
    476: {"curated": True, "np": ("#1c2a42","#3b82f6","#ef4444","#1e293b","#facc15"), "sp": ("#3a3014","#eab308","#ef4444","#1e293b","#38bdf8")},
    477: {"curated": True, "np": ("#222430","#334155","#facc15","#dc2626","#ef4444"), "sp": ("#182640","#1e3a8a","#facc15","#dc2626","#ef4444")},
    478: {"curated": True, "np": ("#222c42","#f8fafc","#ef4444","#38bdf8","#facc15"), "sp": ("#2b2242","#f8fafc","#ec4899","#a855f7","#fde047")},
    479: {"curated": True, "np": ("#3d2416","#f97316","#38bdf8","#bae6fd","#38bdf8"), "sp": ("#3d1c24","#ef4444","#e879f9","#fbcfe8","#38bdf8")},
    480: {"curated": True, "np": ("#3a3116","#e2e8f0","#facc15","#dc2626","#1e293b"), "sp": ("#3b2b14","#fef08a","#f59e0b","#dc2626","#1e293b")},
    482: {"curated": True, "np": ("#162c45","#e2e8f0","#38bdf8","#dc2626","#facc15"), "sp": ("#163442","#fef08a","#0ea5e9","#dc2626","#facc15")},
    483: {"curated": True, "np": ("#162645","#1d4ed8","#cbd5e1","#38bdf8","#dc2626"), "sp": ("#163834","#0d9488","#cbd5e1","#5eead4","#dc2626")},
    484: {"curated": True, "np": ("#33203d","#f1f5f9","#ec4899","#9333ea","#facc15"), "sp": ("#3d1e34","#fbcfe8","#e11d48","#a855f7","#facc15")},
    485: {"curated": True, "np": ("#3d2018","#9a5b32","#94a3b8","#f97316","#ef4444"), "sp": ("#3d1c22","#b91c1c","#cbd5e1","#f97316","#c084fc")},
    486: {"curated": True, "np": ("#33301c","#f8fafc","#facc15","#22c55e","#1e293b"), "sp": ("#1c2845","#f8fafc","#2563eb","#22c55e","#1e293b")},
    487: {"curated": True, "np": ("#29202e","#cbd5e1","#facc15","#dc2626","#ef4444"), "sp": ("#1a2b3d","#fef3c7","#60a5fa","#38bdf8","#ef4444")},
    488: {"curated": True, "np": ("#332440","#fde047","#f472b6","#38bdf8","#ec4899"), "sp": ("#261e45","#38bdf8","#a855f7","#c084fc","#f472b6")},
    489: {"curated": True, "np": ("#162d45","#38bdf8","#ef4444","#facc15","#1d4ed8"), "sp": ("#163840","#22d3ee","#f43f5e","#fde047","#0284c7")},
    490: {"curated": True, "np": ("#162c45","#38bdf8","#ef4444","#facc15","#2563eb"), "sp": ("#163840","#67e8f9","#ef4444","#fde047","#0ea5e9")},
    491: {"curated": True, "np": ("#1c1b29","#1e293b","#dc2626","#f8fafc","#38bdf8"), "sp": ("#2a1b3d","#4338ca","#ec4899","#f8fafc","#22c55e")},
    492: {"curated": True, "np": ("#1e3820","#f8fafc","#22c55e","#f472b6","#1e293b"), "sp": ("#163834","#f8fafc","#2dd4bf","#f472b6","#1e293b")},
    493: {"curated": True, "np": ("#333024","#f8fafc","#facc15","#22c55e","#dc2626"), "sp": ("#3a3118","#fef08a","#f59e0b","#22c55e","#dc2626")},
}


def build_v43_sinnoh_b_body(dex: int, c1: str, c2: str, c3: str, eye: str) -> List[str] | None:
    S = OUTLINE
    s: List[str] = []

    if dex == 441:  # Chatot: musical eighth-note black head crest, white neck ruff, blue wings, yellow chest & green belly + metronome tail
        s += [
            # Metronome-like slender tail swinging to lower left
            f'<path d="M214,356 L142,418" stroke="{S}" stroke-width="18" stroke-linecap="round"/>',
            f'<path d="M214,356 L142,418" stroke="{c1}" stroke-width="8" stroke-linecap="round"/>',
            f'<polygon points="154,394 128,404 136,426 164,414" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Perching pink bird feet
            f'<path d="M228,384 L214,416 M228,384 L236,418 M282,384 L274,418 M282,384 L298,416" stroke="{S}" stroke-width="11" stroke-linecap="round"/>',
            f'<path d="M228,384 L214,416 M228,384 L236,418 M282,384 L274,418 M282,384 L298,416" stroke="#f472b6" stroke-width="5" stroke-linecap="round"/>',
            # Spread sculpted cobalt-blue wings
            f'<path d="M188,266 C116,246 84,284 114,332 C136,356 174,352 198,328 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M324,266 C396,246 428,284 398,332 C376,356 338,352 314,328 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M126,298 L174,302 M136,320 L180,320 M386,298 L338,302 M376,320 L332,320" stroke="{S}" stroke-width="4" opacity="0.45" stroke-linecap="round"/>',
            # Plump colorful parrot torso: green belly + yellow upper chest
            f'<path d="M190,264 C184,328 206,386 256,388 C306,386 328,328 322,264 Z" fill="{eye}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M192,262 Q256,282 320,262 C322,298 308,322 256,328 C204,322 190,298 192,262 Z" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            cel_shadow("M318,274 C324,332 302,380 256,386 C288,376 306,338 308,278 Z", 0.18),
            # Fluffy white feathered collar ruff
            f'<path d="M188,248 Q206,276 226,258 Q256,282 286,258 Q306,276 324,248 Q256,226 188,248 Z" fill="#f8fafc" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Iconic eighth-note musical flag rising from top of black head!
            f'<path d="M274,148 L280,72 C324,78 358,108 350,148 C340,122 318,108 294,106 L290,152 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Oval tilted eighth-note head
            f'<ellipse cx="254" cy="188" rx="68" ry="56" transform="rotate(-8 254 188)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            cel_highlight(228, 156, 22, 10, -24, 0.28),
            # White cheek patches + rosy blush marks
            f'<path d="M194,200 C196,232 224,246 256,244 C288,246 316,232 318,200 C296,204 276,216 256,218 C236,216 216,204 194,200 Z" fill="#f8fafc" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            *cute_eyes(224, 286, 186, r=13.5, iris=c2, sclera="#ffffff"),
            # Curved parrot beak
            f'<path d="M240,204 Q256,192 272,204 Q266,234 256,238 Q246,234 240,204 Z" fill="#fb7185" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M244,214 Q256,222 268,214" fill="none" stroke="{S}" stroke-width="3.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 442:  # Spiritomb: cracked Odd Keystone base + swirling ghostly vortex + orbiting green/purple orbs & jagged grin!
        s += [
            # Cracked Odd Keystone polygonal boulder at bottom
            f'<polygon points="184,366 212,336 300,336 328,366 314,424 198,424" fill="{c3}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M224,344 L236,374 L218,402 M288,348 L272,380 L294,410 M242,386 L270,382" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>',
            cel_shadow("M300,338 L326,366 L312,422 L256,422 C288,404 304,376 300,338 Z", 0.22),
            # Swirling ghostly spirit cloud erupting from keystone crack
            f'<path d="M256,348 C184,348 118,308 110,236 C104,174 152,110 222,98 C258,72 326,82 362,124 C406,154 414,228 386,282 C364,324 316,348 256,348 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Inner darker spectral spiral swirl
            f'<path d="M256,316 C198,314 154,274 154,220 C154,166 204,126 260,130 C316,134 352,174 348,224 C344,264 310,294 268,296" '
            f'fill="none" stroke="{S}" stroke-width="7" opacity="0.45" stroke-linecap="round"/>',
            cel_shadow("M376,166 C408,218 394,296 328,334 C362,296 378,240 366,178 Z", 0.22),
            cel_highlight(206, 146, 36, 16, -28, 0.26),
            # Ring of 7 eerie glowing orbs circling the vortex!
            f'<circle cx="136" cy="218" r="19" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="164" cy="144" r="16" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="242" cy="110" r="18" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="332" cy="134" r="17" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="378" cy="204" r="19" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="352" cy="284" r="15" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="162" cy="292" r="15" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            # Luminous sinister eyes (one spiral + one glowing slit)
            f'<path d="M196,204 C198,184 234,186 238,208 C240,224 216,232 200,222 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<path d="M316,204 C314,184 278,186 274,208 C272,224 296,232 312,222 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<circle cx="218" cy="206" r="6" fill="{S}"/>',
            f'<circle cx="294" cy="206" r="6" fill="{S}"/>',
            # Iconic jagged wicked lightning-bolt grin
            f'<polygon points="196,246 218,266 236,244 256,272 276,244 294,266 316,246 300,292 276,274 256,298 236,274 212,292" '
            f'fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 443:  # Gible: chunky round land-shark body, giant dorsal fin, twin hammerhead ear-jets, huge toothy mouth & red belly
        s += [
            # Stubby shark tail with fin notch
            f'<path d="M332,316 C378,312 406,282 396,252 C376,266 364,274 344,276 L354,296 L326,338 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Tall notched dorsal shark fin on top!
            f'<path d="M236,126 C244,74 282,66 304,100 L286,112 L296,126 C276,128 256,128 236,126 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Twin side hammerhead jet-ear horns
            f'<path d="M156,184 L106,158 C96,174 102,198 118,208 L156,214 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M356,184 L406,158 C416,174 410,198 394,208 L356,214 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<line x1="126" y1="168" x2="122" y2="204" stroke="{c3}" stroke-width="7" stroke-linecap="round"/>',
            f'<line x1="386" y1="168" x2="390" y2="204" stroke="{c3}" stroke-width="7" stroke-linecap="round"/>',
            # Stubby feet
            f'<ellipse cx="200" cy="390" rx="34" ry="20" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="312" cy="390" rx="34" ry="20" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            # Big chunky round head-torso silhouette
            f'<path d="M148,254 C144,168 190,122 256,122 C322,122 368,168 364,254 C362,334 324,386 256,388 C188,386 150,334 148,254 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Iconic bright red-orange lower jaw & belly
            f'<path d="M168,292 C194,274 318,274 344,292 C346,348 310,384 256,386 C202,384 166,348 168,292 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            cel_shadow("M358,214 C368,298 332,374 256,386 C308,370 344,312 346,222 Z", 0.18),
            cel_highlight(214, 158, 30, 14, -22, 0.28),
            # Light blue side stripe markings
            f'<path d="M158,236 Q180,248 164,268 M354,236 Q332,248 348,268" fill="none" stroke="{c3}" stroke-width="8" stroke-linecap="round"/>',
            # Short stubby clawed arms
            f'<path d="M156,282 C130,290 124,314 142,326 L168,322 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M356,282 C382,290 388,314 370,326 L344,322 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Wide cavernous toothy chomping smile
            f'<path d="M174,250 Q256,238 338,250 C334,296 300,316 256,316 C212,316 178,296 174,250 Z" fill="#991b1b" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<polygon points="196,248 208,274 222,246" fill="#ffffff" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            f'<polygon points="290,246 304,274 316,248" fill="#ffffff" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            # Fierce cute golden-black shark eyes
            *cute_eyes(206, 306, 204, r=14, iris=eye, sclera="#1e293b"),
        ]
        return s

    if dex == 444:  # Gabite: sleek bipedal dragon-shark with wing-fins, horn jets, notched dorsal fin, crimson belly & yellow chevron
        s += [
            # Strong curved shark tail behind right
            f'<path d="M312,334 C378,342 424,300 416,248 C394,268 378,284 352,294 L370,314 L314,368 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Swept wing-like arm fins behind arms
            f'<path d="M188,244 L104,218 L116,266 L176,294 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M324,244 L408,218 L396,266 L336,294 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Muscular hind legs + 3 white claws
            f'<path d="M196,336 C174,364 176,404 204,414 L236,414 C242,386 240,356 234,336 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M316,336 C338,364 336,404 308,414 L276,414 C270,386 272,356 278,336 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="188,414 196,428 206,414 216,428 226,414" fill="#f8fafc" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            f'<polygon points="286,414 296,428 306,414 316,428 324,414" fill="#f8fafc" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            # Sleek torso + crimson belly + golden belly chevron
            f'<path d="M196,226 C182,286 196,364 256,374 C316,364 330,286 316,226 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M214,234 C208,290 220,354 256,366 C292,354 304,290 298,234 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="222,306 256,338 290,306 280,348 256,364 232,348" fill="{c3}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            # Forearms with sharp white claws
            f'<path d="M194,254 L144,302 L166,318 L206,286 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M318,254 L368,302 L346,318 L306,286 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="144,302 128,318 152,320" fill="#f8fafc" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            f'<polygon points="368,302 384,318 360,320" fill="#f8fafc" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            # Tall dorsal crest + twin hammerhead jet horns
            f'<path d="M244,126 L256,74 L274,104 L264,116 L272,128 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M198,162 L126,138 C118,154 124,174 142,182 L196,188 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M314,162 L386,138 C394,154 388,174 370,182 L316,188 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Angular shark-dragon head + crimson chin
            f'<path d="M192,180 C194,132 220,118 256,118 C292,118 318,132 320,180 C318,220 292,240 256,242 C220,240 194,220 192,180 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M214,218 Q256,246 298,218 Q256,232 214,218 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            cel_highlight(232, 142, 22, 9, -20, 0.28),
            *fierce_eyes(226, 286, 178, w=30, h=17, iris=eye, sclera="#1e293b"),
            f'<path d="M214,206 L232,216 L256,208 L280,216 L298,206" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 446:  # Munchlax: round teal bear-cub with floppy pointed ears, shaggy tunic skirt, cream face & belly, cute claws
        s += [
            # Big cream bear feet with tiny dark paw pads
            f'<ellipse cx="196" cy="394" rx="38" ry="24" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="316" cy="394" rx="38" ry="24" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="196" cy="398" rx="18" ry="11" fill="#b45309" opacity="0.55"/>',
            f'<ellipse cx="316" cy="398" rx="18" ry="11" fill="#b45309" opacity="0.55"/>',
            # Shaggy flared teal fur tunic body!
            f'<path d="M168,266 C148,314 146,368 176,386 L204,376 L232,390 L256,378 L280,390 L308,376 L336,386 C366,368 364,314 344,266 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Cream upper chest bib & shaggy teal chest-tuft
            f'<path d="M196,262 C194,302 218,334 256,336 C294,334 318,302 316,262 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="228,274 244,302 256,284 268,302 284,274 256,264" fill="{c3}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            cel_shadow("M342,272 C360,318 358,366 332,384 C324,352 332,310 330,276 Z", 0.20),
            # Happy raised arms
            f'<path d="M174,278 C126,258 106,288 128,318 C144,332 166,326 184,310 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M338,278 C386,258 406,288 384,318 C368,332 346,326 328,310 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Iconic large triangular bear ears
            f'<path d="M162,162 L134,92 L212,126 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M350,162 L378,92 L300,126 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="154,148 148,112 194,132" fill="{c3}" opacity="0.7"/>',
            f'<polygon points="358,148 364,112 318,132" fill="{c3}" opacity="0.7"/>',
            # Wide plump head with cream lower-face mask
            f'<ellipse cx="256" cy="196" rx="102" ry="78" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M164,196 C174,174 210,174 228,196 C244,182 268,182 284,196 C302,174 338,174 348,196 C348,246 310,274 256,274 C202,274 164,246 164,196 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            cel_highlight(224, 146, 30, 12, -18, 0.26),
            *cute_eyes(214, 298, 206, r=12.5, iris=eye, sclera="#ffffff"),
            # Wide smiling mouth with two tiny pointed white fangs!
            f'<path d="M210,236 Q256,262 302,236" fill="none" stroke="{S}" stroke-width="6.5" stroke-linecap="round"/>',
            f'<polygon points="222,240 232,254 240,244" fill="#ffffff" stroke="{S}" stroke-width="3.5" stroke-linejoin="round"/>',
            f'<polygon points="290,240 280,254 272,244" fill="#ffffff" stroke="{S}" stroke-width="3.5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 447:  # Riolu: energetic blue aura jackal pup with black mask, floppy aura-feelers, yellow collar & agile stance
        s += [
            # Curved blue jackal tail behind right hip
            f'<path d="M300,342 C356,348 394,316 382,280 C362,292 342,312 302,320 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Sleek black torso & agile legs with blue thighs
            f'<path d="M204,330 L184,412 L222,412 L236,346 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M308,330 L328,412 L290,412 L276,346 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M202,256 C192,300 202,348 256,352 C310,348 320,300 310,256 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<ellipse cx="212" cy="340" rx="22" ry="18" fill="{c1}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="300" cy="340" rx="22" ry="18" fill="{c1}" stroke="{S}" stroke-width="6"/>',
            # Blue energetic arms + white knuckle bumps
            f'<path d="M204,264 C156,262 126,288 134,314 C150,322 178,308 206,294 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M308,264 C356,262 386,288 378,314 C362,322 334,308 306,294 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="144" cy="300" r="6" fill="#f8fafc" stroke="{S}" stroke-width="3.5"/>',
            f'<circle cx="368" cy="300" r="6" fill="#f8fafc" stroke="{S}" stroke-width="3.5"/>',
            # Iconic golden-yellow aura collar around neck
            f'<path d="M204,252 Q256,274 308,252 L312,272 Q256,294 200,272 Z" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Twin dangling black aura sensors behind cheeks
            f'<path d="M188,204 C152,212 138,242 152,262 C172,260 188,236 198,218 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M324,204 C360,212 374,242 360,262 C340,260 324,236 314,218 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Tall pointed jackal ears
            f'<path d="M196,154 L168,84 L234,126 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M316,154 L344,84 L278,126 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Blue head + iconic black bandit aura mask
            f'<path d="M184,186 C182,134 214,116 256,116 C298,116 330,134 328,186 C326,232 296,256 256,258 C216,256 186,232 184,186 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M188,180 C206,160 236,162 256,178 C276,162 306,160 324,180 C322,208 298,218 256,210 C214,218 190,208 188,180 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            cel_highlight(232, 138, 24, 10, -22, 0.28),
            *fierce_eyes(224, 288, 190, w=28, h=18, iris=eye, sclera="#ffffff"),
            f'<path d="M236,226 Q256,238 276,226" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 448:  # Lucario: iconic aura jackal warrior with tall pointed ears, 4 aura dreadlocks, spiked chest, blue shorts & fierce ruby eyes
        s += [
            # Flowing blue jackal tail
            f'<path d="M300,336 C366,348 418,312 406,266 C382,282 356,306 306,314 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # 4 signature black aura sensor dreadlocks floating behind head
            f'<path d="M196,174 C146,184 118,220 132,248 C158,244 184,218 202,196 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M316,174 C366,184 394,220 380,248 C354,244 328,218 310,196 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M204,196 C164,222 150,256 168,274 C188,266 202,238 214,214 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M308,196 C348,222 362,256 344,274 C324,266 310,238 298,214 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Agile digitigrade black legs + puffy blue martial-arts thigh shorts!
            f'<path d="M204,344 L182,424 L216,424 L232,356 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M308,344 L330,424 L296,424 L280,356 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M196,304 C174,322 178,362 214,368 L244,354 L236,308 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M316,304 C338,322 334,362 298,368 L268,354 L276,308 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Slender cream-yellow fur torso + black belt & chest steel spike!
            f'<path d="M214,228 C202,268 206,314 256,322 C306,314 310,268 298,228 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M208,302 Q256,318 304,302 L302,324 Q256,338 210,324 Z" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<polygon points="256,242 242,276 256,292 270,276" fill="#e2e8f0" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Martial-arts arms with spiked gauntlets
            f'<path d="M212,240 L146,274 L132,306 L160,312 L176,288 L216,268 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M300,240 L366,274 L380,306 L352,312 L336,288 L296,268 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="134,296 116,286 138,278" fill="#f8fafc" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            f'<polygon points="378,296 396,286 374,278" fill="#f8fafc" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            # Tall Anubis-style pointed jackal ears
            f'<path d="M214,136 L184,56 L246,112 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M298,136 L328,56 L266,112 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Sleek sculpted jackal head + sharp black aura mask + snout
            f'<path d="M202,162 C202,120 226,104 256,104 C286,104 310,120 310,162 C308,204 286,232 256,236 C226,232 204,204 202,162 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M204,158 C222,142 242,146 256,162 C270,146 290,142 308,158 C306,184 286,192 256,186 C226,192 206,184 204,158 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            cel_highlight(236, 124, 18, 8, -20, 0.28),
            *fierce_eyes(228, 284, 166, w=26, h=16, iris=eye, sclera="#ffffff"),
            f'<polygon points="248,200 256,208 264,200" fill="{S}"/>',
            f'<path d="M234,214 Q256,222 278,214" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 449:  # Hippopotas: stout sandy hippo with huge snout & twin nostrils, mottled camouflage saddle, raised periscope eyes
        s += [
            # Short brown tail
            f'<path d="M372,298 C404,294 416,314 398,326 L368,324 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # 4 stout hippo legs
            f'<rect x="150" y="344" width="44" height="58" rx="16" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="218" y="352" width="44" height="56" rx="16" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="292" y="346" width="44" height="58" rx="16" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            # Rounded sandy barrel body with camouflage saddle spots
            f'<path d="M126,294 C122,232 178,196 266,198 C350,200 392,240 388,302 C384,358 338,376 256,376 C174,376 130,352 126,294 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M242,202 C292,204 350,224 374,264 C354,294 316,304 282,290 C254,278 232,242 242,202 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<ellipse cx="328" cy="318" rx="26" ry="18" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            cel_shadow("M384,264 C394,320 356,370 256,374 C318,364 366,332 372,268 Z", 0.18),
            # Periscope hippo ears + raised eye mounds
            f'<circle cx="174" cy="184" r="18" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="258" cy="184" r="18" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            # Huge blocky hippo head & oversized wide muzzle
            f'<path d="M120,270 C116,214 148,182 214,182 C276,182 308,214 304,268 C300,322 264,344 210,344 C150,344 124,316 120,270 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(190, 206, 28, 12, -14, 0.28),
            # Prominent twin circular hippo nostrils!
            f'<ellipse cx="164" cy="272" rx="18" ry="15" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="236" cy="272" rx="18" ry="15" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="164" cy="272" r="7" fill="{S}"/>',
            f'<circle cx="236" cy="272" r="7" fill="{S}"/>',
            # Cute wide smile + 2 blocky cream teeth
            f'<path d="M150,312 Q200,334 252,312" fill="none" stroke="{S}" stroke-width="6.5" stroke-linecap="round"/>',
            f'<rect x="168" y="308" width="16" height="14" rx="4" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<rect x="218" y="308" width="16" height="14" rx="4" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            *cute_eyes(176, 246, 222, r=13, iris=eye, sclera="#ffffff"),
        ]
        return s

    if dex == 450:  # Hippowdon: colossal sand-vent hippo with gaping jaw, 4 flat boulder teeth, sand plumes & glowing red eyes
        s += [
            # Swirling sand plumes erupting from dorsal sand vents!
            f'<path d="M196,182 C176,136 206,104 236,120 C248,96 290,104 294,134 C324,118 354,148 334,186 Z" fill="{c3}" opacity="0.72" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Massive heavy legs
            f'<rect x="136" y="346" width="52" height="62" rx="16" fill="{c2}" stroke="{S}" stroke-width="8.5"/>',
            f'<rect x="224" y="354" width="52" height="58" rx="16" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<rect x="316" y="346" width="52" height="62" rx="16" fill="{c2}" stroke="{S}" stroke-width="8.5"/>',
            # Hulking rocky hippo body with dark vent ports along back
            f'<path d="M112,292 C110,214 166,174 268,176 C362,178 408,224 402,296 C398,358 346,380 256,380 C166,380 114,352 112,292 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="304" cy="222" rx="22" ry="14" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="352" cy="252" rx="20" ry="13" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="304" cy="222" rx="10" ry="6" fill="{S}"/>',
            f'<ellipse cx="352" cy="252" rx="9" ry="5" fill="{S}"/>',
            cel_shadow("M398,256 C408,324 362,374 256,378 C326,366 378,330 384,262 Z", 0.22),
            # Massive armored hippo head & gaping roar jaw
            f'<path d="M104,256 C104,192 146,162 214,162 C278,162 314,196 310,256 C306,326 266,356 208,356 C142,356 104,316 104,256 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_highlight(190, 186, 30, 12, -16, 0.25),
            # Giant dark-red gaping mouth + 4 colossal squared hippo tusks!
            f'<path d="M124,268 Q208,248 290,268 C286,328 252,348 208,348 C162,348 128,326 124,268 Z" fill="#7f1d1d" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<rect x="140" y="256" width="24" height="26" rx="5" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<rect x="248" y="256" width="24" height="26" rx="5" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<rect x="144" y="314" width="24" height="24" rx="5" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<rect x="244" y="314" width="24" height="24" rx="5" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            # Raised armored nostrils
            f'<circle cx="164" cy="236" r="14" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="250" cy="236" r="14" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            # Fierce glowing crimson eyes set beneath heavy brow ridges
            *fierce_eyes(172, 244, 198, w=32, h=18, iris=eye, sclera="#fef08a"),
        ]
        return s

    if dex == 451:  # Skorupi: segmented purple scorpion with huge pincer-claws, arching twin-pronged venomous tail & wide bulbous eyes
        s += [
            # Iconic curving segmented scorpion tail arching high over head with twin white stingers!
            f'<path d="M276,274 C346,246 376,174 342,114 C312,74 252,72 230,104" fill="none" stroke="{S}" stroke-width="34" stroke-linecap="round"/>',
            f'<path d="M276,274 C346,246 376,174 342,114 C312,74 252,72 230,104" fill="none" stroke="{c1}" stroke-width="20" stroke-linecap="round"/>',
            f'<circle cx="348" cy="194" r="18" fill="{c2}" stroke="{S}" stroke-width="6.5"/>',
            f'<circle cx="344" cy="134" r="17" fill="{c2}" stroke="{S}" stroke-width="6.5"/>',
            f'<circle cx="292" cy="88" r="17" fill="{c2}" stroke="{S}" stroke-width="6.5"/>',
            # Twin forked bone-white tail pincer stingers!
            f'<path d="M236,92 L188,78 L216,112 L186,132 L238,122 Z" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # 4 segmented purple scorpion legs
            f'<path d="M188,334 L148,396 M224,348 L204,412 M288,348 L308,412 M324,334 L364,396" stroke="{S}" stroke-width="18" stroke-linecap="round"/>',
            f'<path d="M188,334 L148,396 M224,348 L204,412 M288,348 L308,412 M324,334 L364,396" stroke="{c1}" stroke-width="8" stroke-linecap="round"/>',
            # Heavy front pincer arms with white snapping claws!
            f'<path d="M174,274 C122,262 94,284 100,322 L126,304 L122,340 C150,336 172,318 184,296 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M338,274 C390,262 418,284 412,322 L386,304 L390,340 C362,336 340,318 328,296 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="100,322 126,304 122,340" fill="{c3}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<polygon points="412,322 386,304 390,340" fill="{c3}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            # Segmented bulbous scorpion body + pale lavender belly
            f'<ellipse cx="256" cy="286" rx="84" ry="70" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="304" rx="54" ry="44" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            cel_shadow("M334,264 C344,314 310,352 256,354 C296,342 322,310 324,268 Z", 0.20),
            cel_highlight(224, 240, 26, 12, -20, 0.26),
            # Signature oversized bulging white bug-eyes on forehead!
            *cute_eyes(212, 300, 244, r=21, iris=eye, sclera="#ffffff"),
            # Tiny spiked mandibles
            f'<polygon points="228,284 242,302 252,286" fill="{c3}" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            f'<polygon points="284,284 270,302 260,286" fill="{c3}" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 452:  # Drapion: towering armored ogre-scorpion with massive accordion pincer-arms, accordion neck, barbed tail & cyan plates
        s += [
            # Massive barbed curved scorpion tail sweeping behind right
            f'<path d="M306,330 C384,332 426,274 410,196 C398,154 366,136 336,154" fill="none" stroke="{S}" stroke-width="34" stroke-linecap="round"/>',
            f'<path d="M306,330 C384,332 426,274 410,196 C398,154 366,136 336,154" fill="none" stroke="{c1}" stroke-width="20" stroke-linecap="round"/>',
            f'<circle cx="404" cy="234" r="14" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<polygon points="338,144 300,148 326,174 306,192 346,176" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # 4 armored crab-scorpion legs
            f'<path d="M188,354 L144,412 L176,418 L214,368 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M324,354 L368,412 L336,418 L298,368 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M222,366 L206,422 L236,422 L246,374 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M290,366 L306,422 L276,422 L266,374 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Colossal armored lower torso with cyan waist ring
            f'<path d="M174,282 C164,334 192,374 256,376 C320,374 348,334 338,282 C328,244 184,244 174,282 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M180,314 Q256,336 332,314" fill="none" stroke="{c3}" stroke-width="12" stroke-linecap="round"/>',
            # Giant accordion-segmented claw arms sprouting from head/shoulders!
            f'<path d="M206,184 C140,180 96,214 96,268 L138,252 L114,310 C154,306 178,274 192,232 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M306,184 C372,180 416,214 416,268 L374,252 L398,310 C358,306 334,274 320,232 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<circle cx="146" cy="212" r="14" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="366" cy="212" r="14" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            # Accordion-ringed towering neck
            f'<rect x="218" y="182" width="76" height="74" rx="22" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<line x1="220" y1="208" x2="292" y2="208" stroke="{S}" stroke-width="6"/>',
            f'<line x1="220" y1="232" x2="292" y2="232" stroke="{S}" stroke-width="6"/>',
            # Crowned armored scorpion head + mandibles + fierce red eyes
            f'<path d="M196,156 L178,108 L224,126 L256,92 L288,126 L334,108 L316,156 C312,196 286,212 256,214 C226,212 200,196 196,156 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(236, 134, 20, 8, -18, 0.28),
            *fierce_eyes(228, 284, 162, w=28, h=17, iris=eye, sclera="#fef08a"),
            f'<path d="M226,188 L244,198 L256,188 L268,198 L286,188" fill="none" stroke="{c3}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 453:  # Croagunk: mischievous crouched poison frog with big puffed orange cheek-sacs, chest bandages, wide toothy grin & orange middle fingers
        s += [
            # Crouched frog hind legs + dark webbed feet
            f'<path d="M194,334 C156,348 148,388 172,410 L226,410 L224,368 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M318,334 C356,348 364,388 340,410 L286,410 L288,368 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<rect x="164" y="394" width="62" height="18" rx="9" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<rect x="286" y="394" width="62" height="18" rx="9" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            # Lean frog torso with iconic white chest bandage stripes!
            f'<path d="M198,256 C188,308 198,368 256,372 C314,368 324,308 314,256 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M198,292 Q256,306 314,292 L316,310 Q256,324 196,310 Z" fill="#f8fafc" stroke="{S}" stroke-width="5"/>',
            f'<path d="M198,326 Q256,340 314,326 L312,344 Q256,358 200,344 Z" fill="#f8fafc" stroke="{S}" stroke-width="5"/>',
            f'<line x1="256" y1="274" x2="256" y2="366" stroke="{c3}" stroke-width="10"/>',
            # Arms with black forearms & iconic glowing orange middle-finger poison tips!
            f'<path d="M202,268 L142,296 L152,324 L206,300 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M310,268 L370,296 L360,324 L306,300 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="136" cy="312" rx="14" ry="10" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="376" cy="312" rx="14" ry="10" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            # Wide frog head with dark crown stripe & huge puffed orange cheek poison-sacs!
            f'<path d="M168,196 C168,136 206,116 256,116 C306,116 344,136 344,196 C344,244 310,268 256,268 C202,268 168,244 168,196 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M202,124 C220,114 292,114 310,124 L298,162 L214,162 Z" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<circle cx="164" cy="220" r="30" fill="{c2}" stroke="{S}" stroke-width="7.5"/>',
            f'<circle cx="348" cy="220" r="30" fill="{c2}" stroke="{S}" stroke-width="7.5"/>',
            cel_highlight(154, 210, 10, 6, -24, 0.32),
            cel_highlight(338, 210, 10, 6, -24, 0.32),
            # Signature wide flat mischievous white toothy grin!
            f'<path d="M198,224 L314,224 C312,248 288,256 256,256 C224,256 200,248 198,224 Z" fill="#f8fafc" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<path d="M222,226 L222,250 M244,226 L244,254 M268,226 L268,254 M290,226 L290,250" stroke="{S}" stroke-width="4"/>',
            # Piercing yellow frog eyes with sharp dark rims
            *cute_eyes(216, 296, 178, r=17, iris=eye, sclera=eye),
        ]
        return s

    if dex == 454:  # Toxicroak: tall agile poison-fighter frog with red chin-sac, sharp head horn, spiked wrist-claws & sleek fighter build
        s += [
            # Tall athletic crouched frog legs
            f'<path d="M204,332 L156,364 L168,416 L204,416 L200,376 L232,354 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M308,332 L356,364 L344,416 L308,416 L312,376 L280,354 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<rect x="160" y="396" width="46" height="22" rx="8" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<rect x="306" y="396" width="46" height="22" rx="8" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            # Slender torso with black chest stripes & glowing red throat sac!
            f'<path d="M206,232 C194,284 202,344 256,352 C310,344 318,284 306,232 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M202,286 Q256,304 310,286 L308,308 Q256,326 204,308 Z" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            f'<ellipse cx="256" cy="248" rx="34" ry="26" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            cel_highlight(244, 238, 12, 6, -20, 0.32),
            # Long black-banded martial arms with iconic protruding crimson poison knuckle-blades!
            f'<path d="M206,246 L136,274 L118,314 L148,322 L164,296 L210,276 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M306,246 L376,274 L394,314 L364,322 L348,296 L302,276 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="122,302 78,284 112,324" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<polygon points="390,302 434,284 400,324" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Sharp central crimson head fin/horn!
            f'<path d="M242,134 L256,64 L270,134 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Angular dark-masked frog head
            f'<path d="M188,180 C188,130 218,116 256,116 C294,116 324,130 324,180 C320,222 292,238 256,240 C220,238 192,222 188,180 Z" '
            f'fill="{c3}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M196,192 C214,228 298,228 316,192 C310,222 288,238 256,238 C224,238 202,222 196,192 Z" fill="{c1}" stroke="{S}" stroke-width="5"/>',
            cel_highlight(232, 136, 18, 8, -20, 0.25),
            *fierce_eyes(224, 288, 174, w=32, h=18, iris="#0f172a", sclera=eye),
            f'<path d="M214,206 Q256,220 298,206" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 455:  # Carnivine: floating Venus flytrap head, gaping toothed crimson maw, twin broad leaf-arms & trailing yellow tentacle vines
        s += [
            # Trailing yellow vine tentacles floating gracefully below
            f'<path d="M222,318 C206,368 176,392 162,418 M256,324 C256,374 244,404 256,424 M290,318 C306,368 336,392 350,418" '
            f'fill="none" stroke="{S}" stroke-width="18" stroke-linecap="round"/>',
            f'<path d="M222,318 C206,368 176,392 162,418 M256,324 C256,374 244,404 256,424 M290,318 C306,368 336,392 350,418" '
            f'fill="none" stroke="{c3}" stroke-width="8.5" stroke-linecap="round"/>',
            # Iconic broad paddle-leaf wing-arms!
            f'<path d="M196,296 C126,274 74,230 98,196 C128,184 176,220 212,272 Z" fill="{eye}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M316,296 C386,274 438,230 414,196 C384,184 336,220 300,272 Z" fill="{eye}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M108,208 L194,274 M404,208 L318,274" stroke="{c1}" stroke-width="5" stroke-linecap="round"/>',
            # Stem-neck connecting giant flytrap head to vine cluster
            f'<path d="M224,276 C220,308 234,332 256,334 C278,332 292,308 288,276 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Giant lime-green Venus flytrap head dome with yellow spots!
            f'<path d="M140,192 C140,112 192,84 256,84 C320,84 372,112 372,192 C372,262 326,298 256,298 C186,298 140,262 140,192 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<circle cx="192" cy="126" r="14" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="320" cy="126" r="14" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            cel_highlight(228, 114, 28, 11, -18, 0.28),
            # Massive gaping crimson Venus flytrap mouth + jagged white teeth!
            f'<path d="M156,192 Q256,160 356,192 C352,256 312,286 256,286 C200,286 160,256 156,192 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="174,186 190,218 206,182 224,218 242,178 256,216 270,178 288,218 306,182 322,218 338,186" '
            f'fill="#ffffff" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<polygon points="188,264 206,238 224,270 256,242 288,270 306,238 324,264" fill="#ffffff" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            # Goofy alert bead eyes perched above gaping jaws
            *cute_eyes(214, 298, 146, r=14, iris="#0f172a", sclera="#ffffff"),
        ]
        return s

    if dex == 456:  # Finneon: sleek navy-black butterfly fish with glowing cyan wave stripe, twin butterfly tail-wings & rosy pink accents
        s += [
            # Iconic double butterfly-wing caudal tail fins (upper & lower cyan wings with glowing pink eye-spots!)
            f'<path d="M294,254 C336,162 414,132 434,178 C446,214 404,256 334,266 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M294,266 C336,358 414,388 434,342 C446,306 404,264 334,254 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="386" cy="196" rx="22" ry="14" transform="rotate(-26 386 196)" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<ellipse cx="386" cy="324" rx="22" ry="14" transform="rotate(26 386 324)" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            # Dorsal & ventral cyan-pink fins
            f'<path d="M188,202 C206,154 252,146 276,196 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M204,316 C220,358 264,360 280,314 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Sleek teardrop fish body (dark upper half + glowing cyan lower half + pink wave line)
            f'<path d="M84,260 C98,200 166,178 238,186 C284,192 316,222 326,260 C316,298 284,328 238,334 C166,342 98,320 84,260 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M90,274 Q168,256 236,278 Q284,292 322,264 C312,302 280,328 234,332 C164,338 104,316 90,274 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<path d="M92,272 Q168,252 238,274 Q282,286 318,262" fill="none" stroke="{c3}" stroke-width="9" stroke-linecap="round"/>',
            cel_highlight(178, 212, 34, 12, -12, 0.28),
            # Delicate pectoral fin
            f'<path d="M184,284 C164,318 192,334 218,304 Z" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Large sparkling pink-rimmed fish eye + gentle smile
            f'<circle cx="144" cy="242" r="22" fill="#ffffff" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="142" cy="242" r="14" fill="{eye}"/>',
            f'<circle cx="140" cy="242" r="7" fill="{S}"/>',
            f'<circle cx="135" cy="235" r="5" fill="#ffffff"/>',
            f'<path d="M94,268 Q112,278 128,268" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 457:  # Lumineon: graceful deep-sea butterfly fish with massive sweeping ribbon-wings, luminous glowing spots & elegant antennae
        s += [
            # Giant sweeping upper & lower bioluminescent butterfly-wings!
            f'<path d="M214,218 C178,108 100,72 86,124 C74,174 134,228 198,248 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M298,218 C334,108 412,72 426,124 C438,174 378,228 314,248 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M110,126 C134,106 176,144 196,214 C150,204 102,162 110,126 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M402,126 C378,106 336,144 316,214 C362,204 410,162 402,126 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            # Flowing lower swallowtail ribbon fins with pink bioluminescent orbs
            f'<path d="M216,282 C164,332 132,396 156,418 C182,424 218,376 240,324 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M296,282 C348,332 380,396 356,418 C330,424 294,376 272,324 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="170" cy="378" r="12" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="342" cy="378" r="12" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            # Sleek vertical deep-sea mermaid-fish torso
            f'<path d="M214,234 C214,174 234,154 256,154 C278,154 298,174 298,234 C298,296 278,348 256,356 C234,348 214,296 214,234 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M224,244 C226,294 240,336 256,344 C272,336 286,294 288,244 Q256,262 224,244 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            # Delicate glowing pink brow-ribbon antennae
            f'<path d="M238,162 C214,124 196,112 186,120 M274,162 C298,124 316,112 326,120" fill="none" stroke="{c3}" stroke-width="8" stroke-linecap="round"/>',
            cel_highlight(244, 180, 14, 8, -18, 0.30),
            *cute_eyes(234, 278, 206, r=12, iris=eye, sclera="#ffffff"),
            f'<circle cx="146" cy="156" r="10" fill="{c3}"/>',
            f'<circle cx="366" cy="156" r="10" fill="{c3}"/>',
            f'<path d="M244,232 Q256,242 268,232" fill="none" stroke="{c3}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 458:  # Mantyke: joyful baby manta ray with broad flapping sky-blue wings, twin bobbing antennae, cream belly & whip tail
        s += [
            # Slender pale-blue whip tail curving below
            f'<path d="M256,338 C258,386 286,412 326,408" fill="none" stroke="{S}" stroke-width="16" stroke-linecap="round"/>',
            f'<path d="M256,338 C258,386 286,412 326,408" fill="none" stroke="{c2}" stroke-width="7" stroke-linecap="round"/>',
            # Broad joyful flapping manta wings with deep-blue wingtips!
            f'<path d="M188,244 C124,186 72,188 76,238 C80,288 134,316 196,312 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M324,244 C388,186 440,188 436,238 C432,288 378,316 316,312 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M118,200 C84,200 76,222 82,250 C102,254 128,242 142,216 Z" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M394,200 C428,200 436,222 430,250 C410,254 384,242 370,216 Z" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            # Cute bobbing manta antennae with round blue tips!
            f'<path d="M214,178 C196,136 174,124 166,134" fill="none" stroke="{S}" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M214,178 C196,136 174,124 166,134" fill="none" stroke="{c1}" stroke-width="6.5" stroke-linecap="round"/>',
            f'<circle cx="164" cy="134" r="11" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M298,178 C316,136 338,124 346,134" fill="none" stroke="{S}" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M298,178 C316,136 338,124 346,134" fill="none" stroke="{c1}" stroke-width="6.5" stroke-linecap="round"/>',
            f'<circle cx="348" cy="134" r="11" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            # Plump cheerful kite-shaped manta body + icy-white belly
            f'<path d="M174,258 C174,196 208,166 256,166 C304,166 338,196 338,258 C338,318 302,350 256,352 C210,350 174,318 174,258 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M196,262 C196,222 222,208 256,208 C290,208 316,222 316,262 C314,314 288,342 256,344 C224,342 198,314 196,262 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            cel_highlight(224, 194, 24, 10, -20, 0.30),
            # Happy red-ringed eyes & big cheerful smile
            *cute_eyes(220, 292, 236, r=13, iris=eye, sclera="#ffffff", blush="#fb7185"),
            f'<path d="M226,268 Q256,294 286,268" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
        ]
        return s

    if dex == 459:  # Snover: snowy pine-tree mountain sprite with snow-capped cone head, jagged evergreen skirt, woody base & pine-branch arms
        s += [
            # Stubby woody tree-root feet
            f'<ellipse cx="206" cy="396" rx="34" ry="20" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="306" cy="396" rx="34" ry="20" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            # Woody lower tree-trunk belly
            f'<path d="M178,298 C172,348 192,390 256,392 C320,390 340,348 334,298 Z" fill="{c3}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Jagged evergreen pine-bough skirt wrapping waist!
            f'<polygon points="154,288 186,334 218,308 256,346 294,308 326,334 358,288 328,258 184,258" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Outstretched leafy pine-branch arms
            f'<path d="M188,256 C132,250 100,278 112,306 C132,314 166,304 192,286 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M324,256 C380,250 412,278 400,306 C380,314 346,304 320,286 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Iconic snow-covered pine-cone upper body & peaked white snowcap!
            f'<path d="M168,266 C168,186 206,104 256,92 C306,104 344,186 344,266 L316,282 L286,262 L256,288 L226,262 L196,282 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_shadow("M278,108 C318,148 340,214 338,266 L314,278 C316,222 302,162 278,108 Z", 0.16),
            cel_highlight(230, 146, 20, 10, -30, 0.35),
            # Green cheek spots & evergreen brow patches
            f'<ellipse cx="212" cy="180" rx="18" ry="12" transform="rotate(-14 212 180)" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<ellipse cx="300" cy="180" rx="18" ry="12" transform="rotate(14 300 180)" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="256" cy="244" r="10" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            # Cute alert eyes & open surprised triangle mouth
            *cute_eyes(222, 290, 206, r=12.5, iris=eye, sclera="#ffffff"),
            f'<polygon points="242,226 270,226 256,244" fill="#b91c1c" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 460:  # Abomasnow: colossal shaggy snow-yeti with evergreen pine-frond back spikes, bushy frost beard, huge clawed fists & golden eyes
        s += [
            # Towering jagged evergreen pine-frond spikes fanning behind shoulders!
            f'<polygon points="178,196 104,116 196,144 214,84 256,126 298,84 316,144 408,116 334,196" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Thick snowy yeti legs + dark claws
            f'<path d="M174,344 L158,416 L220,416 L226,356 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M338,344 L354,416 L292,416 L286,356 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Hulking snowy yeti torso with jagged fur hem & evergreen chest tufts
            f'<path d="M156,232 C142,298 158,366 256,374 C354,366 370,298 356,232 C340,188 172,188 156,232 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M188,292 Q256,326 324,292 L310,336 Q256,364 202,336 Z" fill="{c3}" opacity="0.65" stroke="{S}" stroke-width="5"/>',
            cel_shadow("M350,236 C366,298 346,360 256,372 C314,358 342,312 342,242 Z", 0.16),
            # Massive shaggy arms with evergreen forearm cuffs & huge snow-fists!
            f'<path d="M168,236 C112,242 82,286 96,334 C118,346 154,334 176,304 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M344,236 C400,242 430,286 416,334 C394,346 358,334 336,304 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="104,284 152,272 162,306 112,318" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="408,284 360,272 350,306 400,318" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Fierce snow-yeti head with jagged shaggy ice-mustache & evergreen brow!
            f'<path d="M194,174 C194,126 220,108 256,108 C292,108 318,126 318,174 L334,218 L296,234 L256,216 L216,234 L178,218 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="204,154 256,174 308,154 294,132 256,144 218,132" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            cel_highlight(236, 124, 18, 8, -18, 0.34),
            *fierce_eyes(228, 284, 174, w=28, h=16, iris=eye, sclera="#1e293b"),
            f'<path d="M222,202 L240,192 L256,204 L272,192 L290,202" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 461:  # Weavile: sleek dark weasel-cat with iconic crimson fan-feather headdress, red collar plumes, twin tail feathers & sharp white claws
        s += [
            # Twin vibrant feathered crimson tail-plumes fanning behind right hip!
            f'<path d="M292,326 C354,316 408,284 416,252 C384,256 352,272 312,298 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M296,342 C356,348 408,334 422,306 C388,304 352,312 310,322 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Agile feline-weasel legs with razor white claws
            f'<path d="M214,344 L196,416 L228,416 L242,354 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M298,344 L316,416 L284,416 L270,354 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="194,414 186,428 204,416 212,428 224,414" fill="#f8fafc" stroke="{S}" stroke-width="3.5" stroke-linejoin="round"/>',
            f'<polygon points="288,414 298,428 308,416 318,428 318,414" fill="#f8fafc" stroke="{S}" stroke-width="3.5" stroke-linejoin="round"/>',
            # Slender dark torso + crimson feathered Egyptian collar!
            f'<path d="M216,246 C206,294 212,352 256,358 C300,352 306,294 296,246 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M196,248 Q256,286 316,248 L302,294 Q256,314 210,294 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Razor-clawed arms raised in mischievous slash pose!
            f'<path d="M214,256 L146,276 L132,306 L160,312 L176,292 L218,282 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M298,256 L366,276 L380,306 L352,312 L336,292 L294,282 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="134,294 102,286 128,312 106,328 144,314" fill="#f8fafc" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<polygon points="378,294 410,286 384,312 406,328 368,314" fill="#f8fafc" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            # Iconic Egyptian crimson fan-feather headdress crowning head + crimson ear plumes!
            f'<path d="M194,148 C184,84 222,64 256,64 C290,64 328,84 318,148 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M228,74 L236,136 M256,66 L256,134 M284,74 L276,136" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
            f'<path d="M196,174 L132,148 L152,194 L196,204 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M316,174 L380,148 L360,194 L316,204 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Sharp sleek cat-weasel head + glowing golden forehead oval gem!
            f'<path d="M192,188 C192,140 218,128 256,128 C294,128 320,140 320,188 C316,232 288,250 256,252 C224,250 196,232 192,188 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="154" rx="14" ry="18" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            cel_highlight(252, 148, 5, 6, -20, 0.45),
            *fierce_eyes(224, 288, 192, w=28, h=17, iris=eye, sclera="#ffffff"),
            f'<path d="M226,222 Q256,238 286,222" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
            f'<polygon points="234,226 242,238 248,228" fill="#ffffff" stroke="{S}" stroke-width="3"/>',
            f'<polygon points="278,226 270,238 264,228" fill="#ffffff" stroke="{S}" stroke-width="3"/>',
        ]
        return s

    if dex == 462:  # Magnezone: levitating steel UFO saucer with yellow top antenna, 3 horseshoe magnets (red/blue tips) & glowing cyclops red eye
        s += [
            # Top glowing yellow magnetic lightning-rod antenna!
            f'<path d="M244,166 L248,96 L264,96 L268,166 Z" fill="{eye}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="92" r="18" fill="{eye}" stroke="{S}" stroke-width="7"/>',
            # Bottom rear stabilizing horseshoe magnet
            f'<path d="M224,334 L224,398 L246,398 L246,356 L266,356 L266,398 L288,398 L288,334 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<rect x="224" y="382" width="22" height="18" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<rect x="266" y="382" width="22" height="18" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            # Left & right wide armored horseshoe magnets with red & blue poles!
            f'<path d="M148,222 L86,214 L86,244 L126,246 L126,274 L86,276 L86,306 L148,298 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<rect x="82" y="214" width="24" height="30" rx="4" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            f'<rect x="82" y="276" width="24" height="30" rx="4" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            f'<path d="M364,222 L426,214 L426,244 L386,246 L386,274 L426,276 L426,306 L364,298 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<rect x="406" y="214" width="24" height="30" rx="4" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            f'<rect x="406" y="276" width="24" height="30" rx="4" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            # Main metallic UFO saucer dome & wide rimmed hull!
            f'<path d="M126,264 C126,184 182,148 256,148 C330,148 386,184 386,264 C386,326 332,354 256,354 C180,354 126,326 126,264 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M134,274 Q256,306 378,274" fill="none" stroke="{S}" stroke-width="7"/>',
            cel_shadow("M378,228 C392,296 344,348 256,352 C320,340 366,302 368,232 Z", 0.22),
            cel_highlight(214, 178, 34, 14, -22, 0.34),
            # Giant central glowing crimson cyclops eye + twin side Magneton saucer-eyes!
            f'<circle cx="256" cy="244" r="38" fill="#1e293b" stroke="{S}" stroke-width="7.5"/>',
            f'<circle cx="256" cy="244" r="26" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="256" cy="244" r="10" fill="{S}"/>',
            f'<circle cx="246" cy="234" r="7" fill="#ffffff"/>',
            # Twin side spherical steel pods with bead eyes
            f'<circle cx="174" cy="284" r="24" fill="#ffffff" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="174" cy="284" r="9" fill="{S}"/>',
            f'<circle cx="338" cy="284" r="24" fill="#ffffff" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="338" cy="284" r="9" fill="{S}"/>',
            # Screw bolts on forehead
            f'<circle cx="212" cy="184" r="8" fill="#e2e8f0" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="300" cy="184" r="8" fill="#e2e8f0" stroke="{S}" stroke-width="4"/>',
        ]
        return s

    if dex == 463:  # Lickilicky: plump rosy gourmet creature with iconic curled hair-swirl cowlick, cream bib, curled tongue & belly stripes
        s += [
            # Stubby pink tail behind right
            f'<path d="M352,334 C394,334 414,312 402,292 C384,292 364,304 344,314 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Chubby pink legs
            f'<ellipse cx="194" cy="396" rx="40" ry="24" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<ellipse cx="318" cy="396" rx="40" ry="24" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            # Wide round chubby pink body + iconic cream ruffled bib & yellow/cream tummy stripes!
            f'<path d="M134,274 C126,184 180,144 256,144 C332,144 386,184 378,274 C372,354 328,392 256,392 C184,392 140,354 134,274 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Cream ruffled bib around upper chest
            f'<path d="M168,236 Q256,262 344,236 C340,278 318,296 296,282 Q256,310 216,282 C194,296 172,278 168,236 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Signature cream curved belly bands
            f'<path d="M174,322 Q256,348 338,322 M186,352 Q256,374 326,352" fill="none" stroke="{c2}" stroke-width="11" stroke-linecap="round"/>',
            cel_shadow("M372,226 C386,304 344,380 256,390 C316,378 358,324 360,236 Z", 0.16),
            # Iconic tall curled pompadour hair-swirl on top of head!
            f'<path d="M226,154 C214,98 256,64 294,88 C316,106 300,136 276,132 C260,128 256,110 272,106" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linecap="round" stroke-linejoin="round"/>',
            # Cheerful short waving arms
            f'<path d="M148,256 C104,244 86,274 106,302 C124,316 146,308 162,292 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M364,256 C408,244 426,274 406,302 C388,316 366,308 350,292 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_highlight(212, 174, 28, 12, -22, 0.28),
            # Happy cute eyes
            *cute_eyes(214, 298, 198, r=12.5, iris=eye, sclera="#ffffff"),
            # Wide joyful mouth + iconic long curled rosy tongue sticking out!
            f'<path d="M202,226 Q256,246 310,226" fill="none" stroke="{S}" stroke-width="6.5" stroke-linecap="round"/>',
            f'<path d="M232,232 C226,284 256,316 296,298 C318,286 314,258 292,262 C276,264 276,282 262,278 C252,272 256,248 268,232 Z" '
            f'fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M248,242 Q256,272 284,278" fill="none" stroke="#ffffff" stroke-width="4" opacity="0.42" stroke-linecap="round"/>',
        ]
        return s

    if dex == 464:  # Rhyperior: armored colossus rhino with bright orange protector plates, spinning ivory drill horn, boulder-cannon arms & club tail
        s += [
            # Heavy wrecking-ball spiked club tail swinging right
            f'<path d="M332,336 C378,342 406,326 416,294" fill="none" stroke="{S}" stroke-width="24" stroke-linecap="round"/>',
            f'<path d="M332,336 C378,342 406,326 416,294" fill="none" stroke="{c1}" stroke-width="12" stroke-linecap="round"/>',
            f'<circle cx="418" cy="284" r="24" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            f'<polygon points="418,252 426,266 410,266" fill="{c3}" stroke="{S}" stroke-width="3.5"/>',
            f'<polygon points="448,284 434,292 434,276" fill="{c3}" stroke="{S}" stroke-width="3.5"/>',
            # Massive armored rhino legs
            f'<path d="M168,346 L154,418 L224,418 L232,354 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M344,346 L358,418 L288,418 L280,354 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<rect x="164" y="396" width="52" height="22" rx="6" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<rect x="296" y="396" width="52" height="22" rx="6" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            # Colossal rock-slate torso + iconic bright orange protector chest & shoulder armor plates!
            f'<path d="M148,236 C136,304 156,374 256,380 C356,374 376,304 364,236 C348,188 164,188 148,236 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="172,228 244,242 238,314 166,298" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="340,228 268,242 274,314 346,298" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="204,322 308,322 296,368 216,368" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Heavy orange-armored boulder-cannon forearms with dark cannon bore holes!
            f'<path d="M158,238 L94,264 L90,324 L154,328 L174,284 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M354,238 L418,264 L422,324 L358,328 L338,284 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<circle cx="118" cy="298" r="16" fill="#0f172a" stroke="{c3}" stroke-width="4.5"/>',
            f'<circle cx="394" cy="298" r="16" fill="#0f172a" stroke="{c3}" stroke-width="4.5"/>',
            # Armored rhino head + orange brow visor + spinning ivory drill horn!
            f'<path d="M192,180 C192,130 220,114 256,114 C292,114 320,130 320,180 C318,220 292,238 256,240 C220,238 194,220 192,180 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M196,158 L256,136 L316,158 L304,130 L256,114 L208,130 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Tall spiral ivory horn drill on snout!
            f'<polygon points="234,158 256,74 278,158" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M242,132 L270,124 M246,110 L266,104" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
            *fierce_eyes(224, 288, 178, w=28, h=16, iris=eye, sclera="#fef08a"),
            f'<path d="M214,212 L236,222 L256,210 L276,222 L298,212" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 466:  # Electivire: massive thunder-yellow yeti with jagged black bolt stripes, twin red-tipped plug tails & 3-prong head antennae
        s += [
            # Iconic twin black-cable tails arching over shoulders with glowing red plug prongs!
            f'<path d="M188,266 C116,224 94,148 134,106" fill="none" stroke="{S}" stroke-width="24" stroke-linecap="round"/>',
            f'<path d="M188,266 C116,224 94,148 134,106" fill="none" stroke="{c2}" stroke-width="12" stroke-linecap="round"/>',
            f'<circle cx="138" cy="102" r="16" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<path d="M324,266 C396,224 418,148 378,106" fill="none" stroke="{S}" stroke-width="24" stroke-linecap="round"/>',
            f'<path d="M324,266 C396,224 418,148 378,106" fill="none" stroke="{c2}" stroke-width="12" stroke-linecap="round"/>',
            f'<circle cx="374" cy="102" r="16" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            # Heavy banded yeti legs
            f'<path d="M174,344 L162,418 L224,418 L230,356 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M338,344 L350,418 L288,418 L282,356 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<line x1="168" y1="386" x2="222" y2="386" stroke="{c2}" stroke-width="10"/>',
            f'<line x1="290" y1="386" x2="344" y2="386" stroke="{c2}" stroke-width="10"/>',
            # Hulking shaggy thunder-yellow body + iconic black electric chest stripe!
            f'<path d="M150,236 C136,304 156,374 256,380 C356,374 376,304 362,236 C346,184 166,184 150,236 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="184,254 236,274 218,308 278,286 256,348 328,274 274,258 294,228" fill="{c2}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            cel_shadow("M356,238 C372,302 348,366 256,378 C316,364 344,314 346,242 Z", 0.16),
            # Massive black-striped gorilla arms + clenched fists!
            f'<path d="M162,236 C104,244 78,292 98,340 C122,354 156,340 176,304 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M350,236 C408,244 434,292 414,340 C390,354 356,340 336,304 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M98,282 L162,272 M96,310 L156,302 M414,282 L350,272 M416,310 L356,302" stroke="{c2}" stroke-width="11" stroke-linecap="round"/>',
            # Twin head antennae + fierce spiky yellow head with black mask!
            f'<path d="M222,124 L208,76 M290,124 L304,76" stroke="{S}" stroke-width="12" stroke-linecap="round"/>',
            f'<circle cx="206" cy="74" r="12" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="306" cy="74" r="12" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M188,176 C188,124 218,108 256,108 C294,108 324,124 324,176 C322,216 296,234 256,236 C216,234 190,216 188,176 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M198,154 L256,174 L314,154 L304,130 L256,144 L208,130 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            cel_highlight(232, 122, 18, 8, -20, 0.30),
            *fierce_eyes(224, 288, 174, w=28, h=16, iris=eye, sclera="#ffffff"),
            f'<path d="M214,206 Q256,192 298,206" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
        ]
        return s

    if dex == 467:  # Magmortar: bulky crimson magma-cannon beast with blazing yellow flame mane, twin black arm-cannons, pink snout & flame tail
        s += [
            # Blazing flame-tipped tail behind right
            f'<path d="M332,336 C384,334 420,296 418,248 C392,262 378,242 368,274 C354,296 340,312 324,316 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Towering yellow-and-red flame mane arching around head & shoulders!
            f'<path d="M148,224 L118,144 L178,162 L188,92 L236,138 L256,74 L276,138 L324,92 L334,162 L394,144 L364,224 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Stout red legs + dark claws
            f'<path d="M174,344 L162,416 L224,416 L232,354 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M338,344 L350,416 L288,416 L280,354 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Massive barrel magma torso with yellow flame belly & pink-black shoulder rings
            f'<path d="M150,236 C136,304 156,374 256,380 C356,374 376,304 362,236 C346,188 166,188 150,236 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M188,266 L216,244 L236,274 L256,240 L276,274 L296,244 L324,266 C322,332 296,368 256,372 C216,368 190,332 188,266 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Iconic twin black-and-pink magma cannon arms!
            f'<path d="M160,242 L94,254 L84,322 L152,324 L172,282 Z" fill="#1e293b" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M352,242 L418,254 L428,322 L360,324 L340,282 Z" fill="#1e293b" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<ellipse cx="96" cy="288" rx="18" ry="26" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="94" cy="288" rx="9" ry="15" fill="#0f172a"/>',
            f'<ellipse cx="416" cy="288" rx="18" ry="26" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="418" cy="288" rx="9" ry="15" fill="#0f172a"/>',
            # Rounded volcanic head with pink magma-bill snout!
            f'<path d="M192,184 C192,134 218,118 256,118 C294,118 320,134 320,184 C318,224 292,242 256,244 C220,242 194,224 192,184 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(232, 134, 18, 8, -18, 0.28),
            *fierce_eyes(224, 288, 174, w=28, h=16, iris="#0f172a", sclera=eye),
            # Signature protruding pink duck-bill mouth
            f'<path d="M214,202 Q256,188 298,202 C304,228 286,242 256,244 C226,242 208,228 214,202 Z" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M222,220 Q256,232 290,220" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 468:  # Togekiss: jubilant wide-winged pure-white sky bird with tri-tip crown (red/white/blue), speckled triangles & serene smile
        s += [
            # Graceful twin cloud tail-feathers behind bottom
            f'<path d="M214,344 L176,406 L236,386 L256,418 L276,386 L336,406 L298,344 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Iconic enormous sweeping aerodynamic cloud wings spanning nearly full width!
            f'<path d="M188,226 C118,176 58,194 64,254 C70,308 134,328 198,314 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M324,226 C394,176 454,194 448,254 C442,308 378,328 314,314 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_shadow("M442,248 C438,302 380,324 316,312 C368,308 416,288 432,250 Z", 0.14),
            # Signature 3-spiked crown with blue left tip & red right tip!
            f'<path d="M216,158 L190,94 L240,136 L256,82 L272,136 L322,94 L296,158 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="190,94 216,120 202,132" fill="{c3}" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            f'<polygon points="322,94 296,120 310,132" fill="{c2}" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            # Sleek oval snow-white dove body + classic red & blue jubilee triangles!
            f'<path d="M174,254 C170,174 206,136 256,136 C306,136 342,174 338,254 C334,334 300,376 256,378 C212,376 178,334 174,254 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_shadow("M332,216 C340,298 308,366 256,376 C296,362 324,308 324,224 Z", 0.14),
            cel_highlight(224, 174, 24, 11, -24, 0.36),
            # Iconic red & blue geometric mosaic triangles across chest & belly
            f'<polygon points="212,262 238,262 225,286" fill="{c2}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<polygon points="274,262 300,262 287,286" fill="{c3}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<polygon points="244,300 268,300 256,326" fill="{c2}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<polygon points="204,316 226,316 215,338" fill="{c3}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<polygon points="286,316 308,316 297,338" fill="{c2}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            # Gentle joyful eyes + sweet beakless happy smile
            *cute_eyes(224, 288, 196, r=12.5, iris=eye, sclera="#ffffff", blush="#fda4af"),
            f'<path d="M238,224 Q256,238 274,224" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 469:  # Yanmega: fierce emerald dragonfly with 4 sprawling translucent ice-blue wings, spiked crimson face-guard & segmented scorpion-tail
        s += [
            # 4 sprawling translucent dragonfly wings with dark veins!
            f'<path d="M226,204 C156,126 76,112 72,158 C68,198 134,224 216,226 Z" fill="{c3}" opacity="0.88" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M286,204 C356,126 436,112 440,158 C444,198 378,224 296,226 Z" fill="{c3}" opacity="0.88" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M224,234 C144,218 82,238 92,276 C102,310 162,296 222,262 Z" fill="{c3}" opacity="0.86" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M288,234 C368,218 430,238 420,276 C410,310 350,296 290,262 Z" fill="{c3}" opacity="0.86" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M98,162 L206,214 M414,162 L306,214 M112,268 L212,248 M400,268 L300,248" stroke="{c2}" stroke-width="4.5" opacity="0.7" stroke-linecap="round"/>',
            # Segmented sweeping dragonfly abdomen with twin spiky tail blades!
            f'<path d="M236,276 C228,334 244,386 256,418 C268,386 284,334 276,276 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M236,314 L276,314 M238,346 L274,346 M244,376 L268,376" stroke="{c2}" stroke-width="7" stroke-linecap="round"/>',
            f'<polygon points="244,398 214,424 252,414" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<polygon points="268,398 298,424 260,414" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            # Armored insect thorax + tucked insect legs
            f'<ellipse cx="256" cy="242" rx="44" ry="48" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M226,232 Q256,250 286,232 M224,258 Q256,274 288,258" fill="none" stroke="{S}" stroke-width="5.5"/>',
            # Fierce spiked dragonfly head with crimson horned brow & huge golden-yellow compound eyes!
            f'<path d="M196,170 L176,124 L222,144 L256,112 L290,144 L336,124 L316,170 C312,208 286,222 256,224 C226,222 200,208 196,170 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="216" cy="176" rx="22" ry="26" transform="rotate(-14 216 176)" fill="{eye}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="296" cy="176" rx="22" ry="26" transform="rotate(14 296 176)" fill="{eye}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="210" cy="168" r="7" fill="#ffffff" opacity="0.82"/>',
            f'<circle cx="290" cy="168" r="7" fill="#ffffff" opacity="0.82"/>',
            f'<path d="M234,202 L256,214 L278,202" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 470:  # Leafeon: graceful cream grass-fox with big serrated leaf-blade ears, forehead sprout, lush sweeping leaf tail & earthy brown paws
        s += [
            # Iconic massive serrated leaf-blade tail curving proudly behind right!
            f'<path d="M300,322 C376,304 426,228 408,162 C372,182 356,202 338,224 L354,234 C332,262 310,286 292,302 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M312,304 Q362,248 398,182" fill="none" stroke="{c3}" stroke-width="5.5" stroke-linecap="round"/>',
            # Slender graceful fox legs + dark earthy brown paws!
            f'<path d="M198,326 L184,412 L218,412 L228,342 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M294,326 L308,412 L274,412 L264,342 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<rect x="182" y="388" width="38" height="24" rx="8" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<rect x="272" y="388" width="38" height="24" rx="8" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            # Lithe cream feline-fox torso with sprouting green chest & shoulder leaves!
            f'<path d="M196,246 C188,296 198,348 248,354 C298,348 310,296 302,246 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="204,254 172,276 210,286" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="292,254 324,276 286,286" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="248,262 232,296 248,286 264,296" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            # Iconic tall serrated leaf-blade fox ears!
            f'<path d="M206,158 C172,118 148,74 176,66 C206,70 228,108 232,148 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M290,158 C324,118 348,74 320,66 C290,70 268,108 264,148 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M182,82 L216,144 M314,82 L280,144" stroke="{c3}" stroke-width="4.5" stroke-linecap="round"/>',
            # Curled forehead leaf sprout!
            f'<path d="M248,144 C236,104 268,84 282,114 C272,126 260,136 248,144 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Graceful cream fox head + warm chestnut eyes + dainty muzzle
            f'<path d="M190,192 C190,144 216,128 248,128 C280,128 306,144 306,192 C304,234 278,254 248,256 C218,254 192,234 190,192 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(224, 152, 20, 9, -20, 0.30),
            *cute_eyes(220, 276, 196, r=13.5, iris=eye, sclera="#ffffff"),
            f'<polygon points="242,216 248,224 254,216" fill="{c3}"/>',
            f'<path d="M234,232 Q248,242 262,232" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 471:  # Glaceon: elegant frost-blue ice-fox with diamond crystal crest, twin dangling icy ear-braids, pointed fox ears & faceted crystal tail
        s += [
            # Faceted ice-crystal sweeping tail with dark diamond tip!
            f'<path d="M302,326 C372,306 420,232 406,174 C378,194 344,244 294,298 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="406,174 374,198 386,232 414,206" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Slender frost legs + deep arctic-blue icy boots!
            f'<path d="M198,326 L184,412 L218,412 L228,342 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M294,326 L308,412 L274,412 L264,342 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<rect x="182" y="382" width="38" height="30" rx="8" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<rect x="272" y="382" width="38" height="30" rx="8" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            # Sleek frost-cyan torso with arctic diamond chest mark
            f'<path d="M196,248 C188,298 198,348 248,354 C298,348 310,298 302,248 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="248,266 232,294 248,322 264,294" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            # Iconic tall faceted fox ears!
            f'<path d="M204,158 L168,72 L236,136 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M292,158 L328,72 L260,136 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="180,92 204,142 222,134" fill="{c3}" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            f'<polygon points="316,92 292,142 274,134" fill="{c3}" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            # Elegant frost-blue fox head + iconic icy ushanka-style diamond cap & dangling side ear-ribbons!
            f'<path d="M190,192 C190,144 216,128 248,128 C280,128 306,144 306,192 C304,234 278,254 248,256 C218,254 192,234 190,192 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Signature diamond ice-bangs crest + hanging diamond braids!
            f'<polygon points="196,158 248,118 300,158 274,174 248,154 222,174" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M196,166 L166,256 L186,294 L204,256 L208,184 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M300,166 L330,256 L310,294 L292,256 L288,184 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="168,260 186,294 202,260 186,246" fill="{c3}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<polygon points="328,260 310,294 294,260 310,246" fill="{c3}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            cel_highlight(232, 140, 16, 7, -20, 0.36),
            *cute_eyes(222, 274, 198, r=13, iris=eye, sclera="#ffffff"),
            f'<polygon points="242,216 248,222 254,216" fill="{c3}"/>',
            f'<path d="M236,232 Q248,240 260,232" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 472:  # Gliscor: menacing purple vampire-bat scorpion with enormous cape-wings, big crab pincers, jagged bat ears & hooked stinger tail
        s += [
            # Iconic curving segmented scorpion tail sweeping high behind right!
            f'<path d="M266,338 C342,356 414,316 408,246" fill="none" stroke="{S}" stroke-width="26" stroke-linecap="round"/>',
            f'<path d="M266,338 C342,356 414,316 408,246" fill="none" stroke="{c1}" stroke-width="14" stroke-linecap="round"/>',
            f'<polygon points="406,254 374,214 426,204 438,244" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Enormous sweeping scalloped vampire-bat glide cape wings!
            f'<path d="M214,224 C146,164 68,162 66,226 C64,284 114,324 156,304 C178,322 204,306 218,284 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M298,224 C366,164 444,162 446,226 C448,284 398,324 356,304 C334,322 308,306 294,284 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M84,228 C96,192 146,198 194,234 C168,282 114,296 84,228 Z" fill="{c2}" opacity="0.88" stroke="{S}" stroke-width="5"/>',
            f'<path d="M428,228 C416,192 366,198 318,234 C344,282 398,296 428,228 Z" fill="{c2}" opacity="0.88" stroke="{S}" stroke-width="5"/>',
            # Agile legs with 2 sharp bat-talons
            f'<path d="M222,334 L196,406 L228,406 L246,348 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M290,334 L316,406 L284,406 L266,348 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Sleek purple torso + crimson armored chest plates
            f'<path d="M212,238 C204,288 216,344 256,350 C296,344 308,288 300,238 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="224,256 288,256 276,306 236,306" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            # Iconic massive snapping crab-pincer claws at front!
            f'<path d="M186,288 L124,316 L154,326 L132,356 C168,354 196,332 206,304 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M326,288 L388,316 L358,326 L380,356 C344,354 316,332 306,304 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Huge jagged bat ears with vibrant red/gold inner ears!
            f'<path d="M206,158 L150,76 L236,134 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M306,158 L362,76 L276,134 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="168,100 206,144 224,136" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            f'<polygon points="344,100 306,144 288,136" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            # Fierce vampire-gargoyle head + glowing golden eyes & fanged wicked grin!
            f'<path d="M196,184 C196,136 222,120 256,120 C290,120 316,136 316,184 C312,226 286,244 256,246 C226,244 200,226 196,184 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            *fierce_eyes(228, 284, 174, w=28, h=16, iris="#0f172a", sclera=eye),
            f'<path d="M214,206 Q256,228 298,206 C294,230 278,238 256,238 C234,238 218,230 214,206 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="224,208 234,228 242,210" fill="#ffffff" stroke="{S}" stroke-width="3.5"/>',
            f'<polygon points="288,208 278,228 270,210" fill="#ffffff" stroke="{S}" stroke-width="3.5"/>',
        ]
        return s

    if dex == 473:  # Mamoswine: colossal shaggy wool-mammoth with twin towering curved white ice-tusks, icy ski-goggle mask & pig snout
        s += [
            # Stout hidden mammoth feet peeking below shaggy wool coat
            f'<ellipse cx="164" cy="396" rx="34" ry="20" fill="#334155" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="236" cy="402" rx="34" ry="20" fill="#334155" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="336" cy="396" rx="34" ry="20" fill="#334155" stroke="{S}" stroke-width="8"/>',
            # Enormous shaggy domed woolly-mammoth hump body!
            f'<path d="M98,318 C92,208 150,124 256,120 C362,124 418,208 412,318 L394,376 L356,356 L324,384 L288,360 L256,388 L224,360 L188,384 L156,356 L118,376 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9.5" stroke-linejoin="round"/>',
            # Shaggy fur tuft contours & cel shadow
            f'<path d="M148,194 Q176,226 154,264 M364,194 Q336,226 358,264 M214,132 Q256,162 298,132" fill="none" stroke="{S}" stroke-width="6" opacity="0.45" stroke-linecap="round"/>',
            cel_shadow("M396,216 C422,286 404,358 324,382 C368,348 394,292 386,224 Z", 0.22),
            cel_highlight(218, 156, 36, 16, -22, 0.24),
            # Iconic colossal upward-curving snow-white ice-tusks sweeping outward!
            f'<path d="M188,284 C122,286 68,236 74,158 C96,192 128,234 198,246 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M324,284 C390,286 444,236 438,158 C416,192 384,234 314,246 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M108,216 Q138,248 182,258 M404,216 Q374,248 330,258" fill="none" stroke="#bae6fd" stroke-width="6" opacity="0.7" stroke-linecap="round"/>',
            # Signature icy sky-blue ski-goggle mask around eyes!
            f'<path d="M162,216 C176,184 232,188 256,210 C280,188 336,184 350,216 C348,252 308,264 256,246 C204,264 164,252 162,216 Z" '
            f'fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Fierce eyes set inside ice mask
            *fierce_eyes(214, 298, 222, w=32, h=17, iris=eye, sclera="#ffffff"),
            # Broad pinkish-tan boar snout with twin nostrils
            f'<ellipse cx="256" cy="276" rx="44" ry="30" fill="#e6a89c" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="238" cy="274" rx="8" ry="12" fill="{S}"/>',
            f'<ellipse cx="274" cy="274" rx="8" ry="12" fill="{S}"/>',
        ]
        return s

    if dex == 474:  # Porygon-Z: glitching floating cyber-duck with detached hovering bobble-head, crooked antenna, concentric yellow glitch eyes & floating paddles
        s += [
            # Floating cyan digital tail behind bottom
            f'<path d="M276,348 C312,386 356,406 378,386 C374,358 338,338 296,332 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Detached hovering curved paddle wing-arms floating beside torso!
            f'<path d="M174,262 C112,238 86,274 102,318 C122,334 156,316 184,292 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M338,262 C400,238 426,274 410,318 C390,334 356,316 328,292 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Sleek floating egg-shaped cyber-torso (magenta top + wide cyan waist band!)
            f'<path d="M188,274 C188,224 218,214 256,214 C294,214 324,224 324,274 C324,334 294,376 256,380 C218,376 188,334 188,274 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M190,268 Q256,288 322,268 L318,318 Q256,336 194,318 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            cel_shadow("M318,248 C328,308 302,366 256,378 C292,362 312,314 312,254 Z", 0.18),
            # Iconic crooked zig-zag head antenna (glitching upside-down duck crest!)
            f'<path d="M256,118 C248,74 286,58 318,86 C306,104 282,102 272,122 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Detached floating bobbing cyber-duck head tilted playfully!
            f'<g transform="rotate(-10 256 164)">',
            f'<ellipse cx="256" cy="164" rx="68" ry="52" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_highlight(228, 134, 22, 10, -18, 0.30),
            # Pointed cyan digital duck bill
            f'<polygon points="242,174 270,174 256,214" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Signature manic hypnotic concentric yellow/black glitch target eyes!
            f'<circle cx="212" cy="162" r="24" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="212" cy="162" r="14" fill="none" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="212" cy="162" r="6" fill="{eye}"/>',
            f'<circle cx="300" cy="162" r="24" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="300" cy="162" r="14" fill="none" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="300" cy="162" r="6" fill="{eye}"/>',
            f'</g>',
            # Subtle floating digital pixel glitch cubes
            f'<rect x="116" y="138" width="16" height="16" rx="3" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            f'<rect x="380" y="148" width="14" height="14" rx="3" fill="{c3}" stroke="{S}" stroke-width="4"/>',
        ]
        return s

    if dex == 475:  # Gallade: noble white & emerald gladiator-knight with swept helmet plume, crimson chest horn, extendable emerald elbow blades & armored hips
        s += [
            # Sleek noble knight legs & wide rounded armored white hip-plates!
            f'<path d="M214,334 L198,424 L232,424 L244,344 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M298,334 L314,424 L280,424 L268,344 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M188,308 C176,348 202,374 256,374 C310,374 336,348 324,308 C312,282 200,282 188,308 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Slender emerald upper torso + iconic protruding crimson chest blade-horn!
            f'<path d="M222,226 C214,266 218,304 256,310 C294,304 298,266 290,226 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="256,222 238,266 256,294 274,266" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Iconic extended emerald gladiator elbow-tonfa blades in heroic battle stance!
            f'<path d="M222,236 L168,268 L108,216 L90,236 L146,298 L178,298 L226,266 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M290,236 L344,268 L404,216 L422,236 L366,298 L334,298 L286,266 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M104,226 L164,280 M408,226 L348,280" stroke="#ffffff" stroke-width="4.5" opacity="0.45" stroke-linecap="round"/>',
            # Tall sweeping cyan-green Roman gladiator helmet crest!
            f'<path d="M224,134 C228,74 276,56 326,86 C298,100 286,118 282,142 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # White cheek-guards + helmet face framing fierce crimson eyes
            f'<path d="M204,174 C204,132 226,118 256,118 C286,118 308,132 308,174 C306,214 284,234 256,236 C228,234 206,214 204,174 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M204,158 C218,128 294,128 308,158 L296,174 L256,162 L216,174 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="196,176 212,216 226,204 214,174" fill="{c1}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="316,176 300,216 286,204 298,174" fill="{c1}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            cel_highlight(246, 134, 16, 7, -20, 0.34),
            *fierce_eyes(230, 282, 184, w=24, h=15, iris=eye, sclera="#ffffff"),
        ]
        return s

    if dex == 476:  # Probopass: magnetic Easter-Island moai head with bright red compass nose, giant bushy iron-filing mustache, red rimmed cap & 3 orbiting Mini-Noses
        s += [
            # 3 orbiting Mini-Nose magnetic drones floating beside body!
            f'<polygon points="104,224 128,196 140,236 112,246" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<polygon points="104,224 114,210 122,232" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            f'<polygon points="408,224 384,196 372,236 400,246" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<polygon points="408,224 398,210 390,232" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            f'<polygon points="366,356 392,334 402,374 374,382" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Sturdy stony blue moai feet
            f'<rect x="178" y="380" width="52" height="34" rx="10" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="282" y="380" width="52" height="34" rx="10" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            # Towering blocky magnetic moai stone monolith body!
            f'<path d="M168,162 L344,162 L364,376 L148,376 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_shadow("M332,166 L362,374 L288,374 L318,166 Z", 0.20),
            # Signature red magnetic cap dome + rimmed brim on top of moai!
            f'<path d="M168,162 C176,94 336,94 344,162 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<rect x="148" y="150" width="216" height="26" rx="12" fill="{c2}" stroke="{S}" stroke-width="7.5"/>',
            cel_highlight(224, 120, 26, 10, -18, 0.30),
            # Huge iconic red triangular magnetic compass nose!
            f'<polygon points="256,184 218,302 294,302" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_highlight(246, 224, 10, 20, -10, 0.28),
            # Iconic enormous bushy iron-filing black mustache spanning entire lower face!
            f'<path d="M126,326 C138,292 184,284 216,304 C236,294 276,294 296,304 C328,284 374,292 386,326 '
            f'C376,368 332,376 294,358 C272,374 240,374 218,358 C180,376 136,368 126,326 Z" '
            f'fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Glowing focused eyes with stern dark lids flanking big red nose
            f'<ellipse cx="200" cy="222" rx="20" ry="14" fill="{eye}" stroke="{S}" stroke-width="5.5"/>',
            f'<ellipse cx="312" cy="222" rx="20" ry="14" fill="{eye}" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="202" cy="222" r="7" fill="{S}"/>',
            f'<circle cx="310" cy="222" r="7" fill="{S}"/>',
        ]
        return s

    if dex == 477:  # Dusknoir: looming phantom cyclops reaper with golden spirit-antenna, jagged yellow belly mouth, floating spectral hands & single crimson eye
        s += [
            # Trailing wispy ghost tail curving down to bottom point
            f'<path d="M214,358 C222,400 250,424 282,420 C266,400 274,378 298,358 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Towering golden spirit-receiver head antenna!
            f'<path d="M244,132 L256,64 L268,132 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="70" r="14" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            # Massive detached hovering ghostly clawed hands with golden wrist bands!
            f'<path d="M138,266 C88,244 64,284 82,324 L106,306 L108,342 L134,322 L152,334 L162,292 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M374,266 C424,244 448,284 430,324 L406,306 L404,342 L378,322 L360,334 L350,292 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="148" cy="284" rx="14" ry="26" transform="rotate(-18 148 284)" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            f'<ellipse cx="364" cy="284" rx="14" ry="26" transform="rotate(18 364 284)" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            # Broad looming slate-charcoal phantom torso!
            f'<path d="M158,216 C144,296 174,368 256,374 C338,368 368,296 354,216 C338,176 174,176 158,216 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_shadow("M346,218 C362,292 334,360 256,372 C308,356 336,304 338,224 Z", 0.22),
            # Iconic golden zig-zag belly mouth & twin chest eye-markings!
            f'<circle cx="212" cy="242" r="14" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="300" cy="242" r="14" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<polygon points="174,284 202,314 228,284 256,318 284,284 310,314 338,284 318,334 284,308 256,342 228,308 194,334" '
            f'fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Floating jagged golden neck collar ruff
            f'<path d="M188,204 Q256,226 324,204 L314,226 Q256,246 198,226 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Hooded dark ghost head + iconic lone glowing crimson cyclops eye inside shadow visor!
            f'<path d="M196,166 C196,120 222,106 256,106 C290,106 316,120 316,166 C314,200 290,214 256,216 C222,214 198,200 196,166 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<rect x="206" y="148" width="100" height="36" rx="18" fill="#0f172a" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="256" cy="166" r="16" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="256" cy="166" r="7" fill="{c2}"/>',
            f'<circle cx="250" cy="160" r="4" fill="#ffffff"/>',
        ]
        return s

    if dex == 478:  # Froslass: ethereal floating snow-kimono spirit with hollow white mask head, twin icy horn-crystals, crimson obi sash & bell sleeves
        s += [
            # Flowing white kimono bell-sleeves drifting outward from head/neck!
            f'<path d="M214,208 C142,202 88,242 96,294 C118,306 164,296 198,272 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M298,208 C370,202 424,242 416,294 C394,306 348,296 314,272 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M104,284 C122,298 158,292 184,274" fill="none" stroke="{c3}" stroke-width="10" stroke-linecap="round"/>',
            f'<path d="M408,284 C390,298 354,292 328,274" fill="none" stroke="{c3}" stroke-width="10" stroke-linecap="round"/>',
            # Slender floating white snow-kimono dress body tapering gently down!
            f'<path d="M212,216 C192,286 184,364 198,414 Q256,430 314,414 C328,364 320,286 300,216 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_shadow("M296,220 C316,286 322,362 310,412 C288,418 272,420 256,422 C288,386 302,312 296,220 Z", 0.14),
            # Iconic vibrant crimson/magenta kimono obi sash + trailing ribbons!
            f'<path d="M198,272 Q256,292 314,272 L318,312 Q256,332 194,312 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M236,312 L212,386 L242,374 L256,320 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M276,312 L300,386 L270,374 L256,320 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Twin sculpted icy-crystal horns projecting sideways from top of head!
            f'<path d="M206,138 L148,96 L174,154 L204,162 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M306,138 L364,96 L338,154 L308,162 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Iconic hollow oval snow-mask head with recessed icy-blue face cavity!
            f'<ellipse cx="256" cy="166" rx="68" ry="62" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M210,166 C214,132 298,132 302,166 C300,202 280,214 256,214 C232,214 212,202 210,166 Z" fill="#1e293b" stroke="{S}" stroke-width="6"/>',
            # Top ice-crystal crest diamond on forehead
            f'<polygon points="256,94 238,128 256,144 274,128" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            cel_highlight(224, 126, 18, 8, -22, 0.36),
            # Eerie glowing pale-yellow/blue slanted spirit eyes
            *fierce_eyes(232, 280, 174, w=24, h=14, iris=c3, sclera=eye),
        ]
        return s
