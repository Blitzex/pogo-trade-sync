"""
High-craft v4.3 cel-shaded SVG upgrades for Hoenn B Pokémon (#319–#386,
skipping #337 Lunatone, #338 Solrock, #374 Beldum, and #384 Rayquaza):

  #319 Sharpedo, #320 Wailmer, #321 Wailord, #322 Numel, #323 Camerupt,
  #324 Torkoal, #325 Spoink, #326 Grumpig, #327 Spinda, #328 Trapinch,
  #329 Vibrava, #330 Flygon, #331 Cacnea, #332 Cacturne, #333 Swablu,
  #334 Altaria, #335 Zangoose, #336 Seviper, #339 Barboach, #340 Whiscash,
  #341 Corphish, #342 Crawdaunt, #343 Baltoy, #344 Claydol, #345 Lileep,
  #346 Cradily, #347 Anorith, #348 Armaldo, #349 Feebas, #350 Milotic,
  #351 Castform, #352 Kecleon, #353 Shuppet, #354 Banette, #355 Duskull,
  #356 Dusclops, #357 Tropius, #358 Chimecho, #359 Absol, #360 Wynaut,
  #361 Snorunt, #362 Glalie, #363 Spheal, #364 Sealeo, #365 Walrein,
  #366 Clamperl, #367 Huntail, #368 Gorebyss, #369 Relicanth, #370 Luvdisc,
  #371 Bagon, #372 Shelgon, #373 Salamence, #375 Metang, #376 Metagross,
  #377 Regirock, #378 Regice, #379 Registeel, #380 Latias, #381 Latios,
  #382 Kyogre, #383 Groudon, #385 Jirachi, #386 Deoxys.

Every species satisfies SVG_QUALITY_RULES.md: >= 14 anatomical primitives,
>= 4 curved paths/polygons, cel-shading shadows + specular highlights,
expressive species-accurate eyes, and verified authentic Normal & Shiny palettes.
"""
from __future__ import annotations

from typing import Dict, List
from v4_batches.svg_primitives import OUTLINE, cel_highlight, cel_shadow, cute_eyes, fierce_eyes, dot_eyes

# Verified authentic Normal ("np") and Shiny ("sp") 5-tuples: (bg, c1, c2, c3, eye)
V43_PALETTE_OVERRIDES_HOENN_B: Dict[int, dict] = {
    319: {"curated": True, "np": ("#142240","#1d4ed8","#f8fafc","#facc15","#ef4444"), "sp": ("#2b183d","#9333ea","#f8fafc","#facc15","#ef4444")},
    320: {"curated": True, "np": ("#152c45","#3b82f6","#fef3c7","#1d4ed8","#1e293b"), "sp": ("#2d1a40","#a855f7","#fef3c7","#7e22ce","#1e293b")},
    321: {"curated": True, "np": ("#142545","#2563eb","#fef3c7","#f8fafc","#1e293b"), "sp": ("#2b1840","#9333ea","#fef3c7","#f8fafc","#1e293b")},
    322: {"curated": True, "np": ("#382f14","#facc15","#22c55e","#fef08a","#1e293b"), "sp": ("#24333d","#fde047","#38bdf8","#fef9c3","#1e293b")},
    323: {"curated": True, "np": ("#3d1c16","#e04f26","#64748b","#2563eb","#facc15"), "sp": ("#1c1d24","#27272a","#64748b","#facc15","#f97316")},
    324: {"curated": True, "np": ("#3b2116","#ea580c","#475569","#f8fafc","#facc15"), "sp": ("#382f14","#eab308","#475569","#f8fafc","#f97316")},
    325: {"curated": True, "np": ("#242834","#94a3b8","#f472b6","#64748b","#1e293b"), "sp": ("#3a2b1c","#f5b971","#cbd5e1","#c27828","#1e293b")},
    326: {"curated": True, "np": ("#2b1c3d","#9333ea","#1e293b","#e2e8f0","#f472b6"), "sp": ("#3a3014","#eab308","#27272a","#fef08a","#f472b6")},
    327: {"curated": True, "np": ("#38281c","#fef3c7","#dc2626","#ef4444","#1e293b"), "sp": ("#23361c","#fef3c7","#65a30d","#84cc16","#1e293b")},
    328: {"curated": True, "np": ("#3d2314","#f97316","#fef3c7","#ea580c","#1e293b"), "sp": ("#143634","#14b8a6","#fef3c7","#0f766e","#1e293b")},
    329: {"curated": True, "np": ("#23381c","#fde047","#22c55e","#86efac","#1e293b"), "sp": ("#3d2314","#f97316","#facc15","#ea580c","#1e293b")},
    330: {"curated": True, "np": ("#1a3820","#4ade80","#ef4444","#16a34a","#dc2626"), "sp": ("#143638","#2dd4bf","#f97316","#0ea5e9","#f97316")},
    331: {"curated": True, "np": ("#1c381e","#22c55e","#facc15","#15803d","#1e293b"), "sp": ("#3d2014","#ea580c","#facc15","#9a3412","#1e293b")},
    332: {"curated": True, "np": ("#18361c","#22c55e","#14532d","#facc15","#fde047"), "sp": ("#3d1c16","#dc2626","#7f1d1d","#facc15","#fde047")},
    333: {"curated": True, "np": ("#152e42","#38bdf8","#f8fafc","#bae6fd","#1e293b"), "sp": ("#3a3014","#facc15","#f8fafc","#fef08a","#1e293b")},
    334: {"curated": True, "np": ("#142c45","#38bdf8","#f8fafc","#bae6fd","#1e293b"), "sp": ("#3a2f14","#facc15","#f8fafc","#fef08a","#1e293b")},
    335: {"curated": True, "np": ("#381d22","#f8fafc","#dc2626","#cbd5e1","#facc15"), "sp": ("#162c45","#f8fafc","#38bdf8","#cbd5e1","#facc15")},
    336: {"curated": True, "np": ("#231a36","#1e293b","#a855f7","#facc15","#dc2626"), "sp": ("#182c36","#1e293b","#22c55e","#ec4899","#38bdf8")},
    339: {"curated": True, "np": ("#1d2e3d","#cbd5e1","#38bdf8","#1e293b","#0f172a"), "sp": ("#362e18","#fde68a","#facc15","#78350f","#0f172a")},
    340: {"curated": True, "np": ("#152442","#1e3a8a","#facc15","#60a5fa","#1e293b"), "sp": ("#1c1c36","#1e293b","#f97316","#818cf8","#1e293b")},
    341: {"curated": True, "np": ("#3d1c1c","#ef4444","#fef3c7","#dc2626","#1e293b"), "sp": ("#3d1e2a","#fb7185","#fef3c7","#e11d48","#1e293b")},
    342: {"curated": True, "np": ("#3d181c","#dc2626","#facc15","#1e3a8a","#fef3c7"), "sp": ("#3d1c30","#ec4899","#facc15","#312e81","#fef3c7")},
    343: {"curated": True, "np": ("#382b1c","#d9b372","#dc2626","#1e293b","#ef4444"), "sp": ("#24361c","#e6d57a","#22c55e","#1e293b","#4ade80")},
    344: {"curated": True, "np": ("#24202c","#334155","#dc2626","#f8fafc","#ef4444"), "sp": ("#2e2b1c","#475569","#facc15","#f8fafc","#fde047")},
    345: {"curated": True, "np": ("#2b1c3d","#a855f7","#facc15","#f472b6","#facc15"), "sp": ("#1c3824","#4ade80","#facc15","#f472b6","#facc15")},
    346: {"curated": True, "np": ("#1c3822","#22c55e","#f472b6","#facc15","#fde047"), "sp": ("#32203d","#a855f7","#f9a8d4","#facc15","#fde047")},
    347: {"curated": True, "np": ("#1d3136","#64748b","#ef4444","#f8fafc","#facc15"), "sp": ("#382a16","#ca8a04","#ef4444","#f8fafc","#fde047")},
    348: {"curated": True, "np": ("#1b2a42","#3b82f6","#facc15","#dc2626","#f8fafc"), "sp": ("#3a221c","#c2410c","#facc15","#ef4444","#f8fafc")},
    349: {"curated": True, "np": ("#362c1c","#d9b372","#38bdf8","#92400e","#1e293b"), "sp": ("#2b1c3d","#a855f7","#c084fc","#581c87","#1e293b")},
    350: {"curated": True, "np": ("#362230","#fef3c7","#f43f5e","#38bdf8","#e11d48"), "sp": ("#1d2b42","#fef3c7","#38bdf8","#facc15","#a855f7")},
    351: {"curated": True, "np": ("#252936","#cbd5e1","#f8fafc","#94a3b8","#1e293b"), "sp": ("#2e203d","#d8b4fe","#f8fafc","#c084fc","#1e293b")},
    352: {"curated": True, "np": ("#1c3820","#4ade80","#ef4444","#facc15","#1e293b"), "sp": ("#18362a","#4ade80","#38bdf8","#facc15","#1e293b")},
    353: {"curated": True, "np": ("#202336","#475569","#38bdf8","#334155","#facc15"), "sp": ("#143636","#0d9488","#5eead4","#115e59","#facc15")},
    354: {"curated": True, "np": ("#1f222e","#334155","#facc15","#ec4899","#f8fafc"), "sp": ("#162340","#1e40af","#facc15","#ec4899","#f8fafc")},
    355: {"curated": True, "np": ("#1e1f29","#1e293b","#f8fafc","#dc2626","#ef4444"), "sp": ("#3d1b22","#b91c1c","#f8fafc","#facc15","#ef4444")},
    356: {"curated": True, "np": ("#23242e","#475569","#cbd5e1","#dc2626","#ef4444"), "sp": ("#3d1c22","#b91c1c","#fecaca","#facc15","#ef4444")},
    357: {"curated": True, "np": ("#1e361c","#9a5b32","#22c55e","#facc15","#1e293b"), "sp": ("#2a361a","#ca8a04","#84cc16","#fde047","#1e293b")},
    358: {"curated": True, "np": ("#182e42","#bae6fd","#ef4444","#facc15","#1e293b"), "sp": ("#1b3826","#86efac","#f97316","#facc15","#1e293b")},
    359: {"curated": True, "np": ("#202533","#f8fafc","#1e293b","#dc2626","#dc2626"), "sp": ("#3d1e24","#f8fafc","#dc2626","#f97316","#f97316")},
    360: {"curated": True, "np": ("#152e42","#38bdf8","#1e293b","#0284c7","#ffffff"), "sp": ("#3d1f36","#ec4899","#1e293b","#db2777","#ffffff")},
    361: {"curated": True, "np": ("#382b14","#facc15","#f97316","#1e293b","#38bdf8"), "sp": ("#152e42","#38bdf8","#f97316","#1e293b","#bae6fd")},
    362: {"curated": True, "np": ("#202838","#cbd5e1","#1e293b","#38bdf8","#38bdf8"), "sp": ("#2e1e26","#cbd5e1","#1e293b","#dc2626","#ef4444")},
    363: {"curated": True, "np": ("#172b45","#60a5fa","#fef3c7","#f8fafc","#1e293b"), "sp": ("#2e1d3d","#c084fc","#fef3c7","#f8fafc","#1e293b")},
    364: {"curated": True, "np": ("#152c45","#38bdf8","#f8fafc","#fef3c7","#1e293b"), "sp": ("#2c1b3d","#a855f7","#f8fafc","#fef3c7","#1e293b")},
    365: {"curated": True, "np": ("#142645","#2563eb","#f8fafc","#fef9c3","#facc15"), "sp": ("#2b1940","#9333ea","#f8fafc","#fef9c3","#facc15")},
    366: {"curated": True, "np": ("#152c42","#38bdf8","#f472b6","#0284c7","#1e293b"), "sp": ("#2b1c40","#9333ea","#f472b6","#6b21a8","#1e293b")},
    367: {"curated": True, "np": ("#152c45","#38bdf8","#f97316","#f8fafc","#1e293b"), "sp": ("#1c3824","#4ade80","#f97316","#f8fafc","#1e293b")},
    368: {"curated": True, "np": ("#3d2234","#f472b6","#a855f7","#fce7f3","#1e293b"), "sp": ("#3a3014","#facc15","#38bdf8","#fef08a","#1e293b")},
    369: {"curated": True, "np": ("#332820","#a8794b","#dc2626","#d6d3d1","#1e293b"), "sp": ("#172c42","#60a5fa","#dc2626","#e2e8f0","#1e293b")},
    370: {"curated": True, "np": ("#3d2030","#f472b6","#fbcfe8","#f43f5e","#1e293b"), "sp": ("#3a3014","#facc15","#fef08a","#f59e0b","#1e293b")},
    371: {"curated": True, "np": ("#152c45","#38bdf8","#cbd5e1","#fde047","#1e293b"), "sp": ("#1c3820","#4ade80","#cbd5e1","#fde047","#1e293b")},
    372: {"curated": True, "np": ("#262b36","#f1f5f9","#cbd5e1","#334155","#facc15"), "sp": ("#1c3822","#86efac","#22c55e","#334155","#facc15")},
    373: {"curated": True, "np": ("#152845","#2563eb","#dc2626","#e2e8f0","#facc15"), "sp": ("#1b381e","#22c55e","#f97316","#fef3c7","#facc15")},
    375: {"curated": True, "np": ("#152645","#2563eb","#e2e8f0","#dc2626","#ef4444"), "sp": ("#2a2c36","#e2e8f0","#facc15","#dc2626","#ef4444")},
    376: {"curated": True, "np": ("#152645","#2563eb","#e2e8f0","#dc2626","#ef4444"), "sp": ("#2a2c36","#e2e8f0","#facc15","#dc2626","#ef4444")},
    377: {"curated": True, "np": ("#33251c","#b5835a","#78350f","#f97316","#facc15"), "sp": ("#381e16","#7c2d12","#451a03","#f97316","#facc15")},
    378: {"curated": True, "np": ("#142e45","#7dd3fc","#e0f2fe","#facc15","#0284c7"), "sp": ("#132645","#38bdf8","#7dd3fc","#fde047","#0369a1")},
    379: {"curated": True, "np": ("#212630","#94a3b8","#1e293b","#dc2626","#cbd5e1"), "sp": ("#143634","#2dd4bf","#1e293b","#dc2626","#99f6e4")},
    380: {"curated": True, "np": ("#3d1b22","#ef4444","#f8fafc","#2563eb","#facc15"), "sp": ("#3a3014","#facc15","#f8fafc","#22c55e","#f59e0b")},
    381: {"curated": True, "np": ("#152945","#3b82f6","#f8fafc","#ef4444","#dc2626"), "sp": ("#143634","#14b8a6","#f8fafc","#facc15","#eab308")},
    382: {"curated": True, "np": ("#122345","#1d4ed8","#ef4444","#f8fafc","#facc15"), "sp": ("#3b1736","#ec4899","#ef4444","#f8fafc","#facc15")},
    383: {"curated": True, "np": ("#3d1616","#dc2626","#1e293b","#e2e8f0","#facc15"), "sp": ("#2e3816","#a3e635","#1e293b","#fef3c7","#f59e0b")},
    385: {"curated": True, "np": ("#3a3014","#facc15","#f8fafc","#38bdf8","#1e293b"), "sp": ("#3d1e24","#facc15","#f8fafc","#ef4444","#1e293b")},
    386: {"curated": True, "np": ("#3d1d18","#f97316","#14b8a6","#a855f7","#f8fafc"), "sp": ("#3a3014","#facc15","#2dd4bf","#a855f7","#f8fafc")},
}


def build_v43_hoenn_b_body(dex: int, c1: str, c2: str, c3: str, eye: str) -> List[str] | None:
    S = OUTLINE
    s: List[str] = []

    if dex == 319:  # Sharpedo: torpedo half-shark with notched crimson-tipped fins, snout star, X-scar & fierce jaws!
        s += [
            # Tall notched dorsal fin curving back
            f'<path d="M210,162 C228,88 296,68 338,94 L304,132 L326,144 L298,176 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M238,154 L274,108 L292,158 Z" fill="{eye}" opacity="0.72"/>',
            # Swept back pectoral fins
            f'<path d="M174,284 C112,302 82,344 102,368 C134,370 176,348 206,326 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M338,284 C400,302 430,344 410,368 C378,370 336,348 306,326 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Ventral anal fin
            f'<path d="M228,364 L256,418 L284,364 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Bullet-shaped truncated torpedo shark torso (wide front, abruptly tapered rear)
            f'<path d="M114,258 C120,174 190,144 268,148 C346,152 396,200 398,266 C398,332 344,376 264,376 C188,376 122,336 114,258 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Crisp white lower belly/jaw plate
            f'<path d="M126,274 Q256,294 388,274 C382,334 334,372 264,372 C192,372 138,334 126,274 Z" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            cel_highlight(210, 184, 48, 16, -14, 0.28),
            cel_shadow("M388,242 C394,306 346,368 264,372 C320,360 364,316 374,248 Z", 0.19),
            # Signature 4-point yellow star on snout + yellow X battle scar
            f'<polygon points="256,170 264,190 284,196 264,202 256,222 248,202 228,196 248,190" fill="{c3}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<path d="M312,188 L338,214 M338,188 L312,214" stroke="{c3}" stroke-width="7.5" stroke-linecap="round"/>',
            # Gill slits on flanks
            f'<path d="M144,234 L152,262 M158,236 L166,264 M368,234 L360,262 M354,236 L346,264" stroke="{S}" stroke-width="4.5" stroke-linecap="round" opacity="0.65"/>',
            # Gaping jagged toothy shark maw
            f'<path d="M174,284 Q256,266 338,284 Q324,344 256,348 Q188,344 174,284 Z" fill="#991b1b" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<polygon points="188,284 202,308 216,282 232,310 248,280 264,310 280,282 296,308 310,284 326,304 332,284" fill="#ffffff" stroke="{S}" stroke-width="3.5" stroke-linejoin="round"/>',
            f'<polygon points="200,336 216,314 232,340 256,316 280,340 296,314 312,336" fill="#ffffff" stroke="{S}" stroke-width="3.5" stroke-linejoin="round"/>',
            # Piercing red shark eyes
            *fierce_eyes(198, 314, 240, w=38, h=22, iris=eye, sclera="#fef08a"),
        ]
        return s

    if dex == 320:  # Wailmer: bouncy spherical ball whale with huge toothy grin, pleated cream belly & stubby flippers!
        s += [
            # Cute forked whale tail peeking behind upper-right
            f'<path d="M352,216 C394,186 430,192 426,226 C408,232 394,238 418,260 C392,276 364,262 346,244 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Stubby left & right side flippers
            f'<path d="M132,294 C86,298 76,336 106,350 C130,352 152,336 160,318 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M380,294 C426,298 436,336 406,350 C382,352 360,336 352,318 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Plump bouncy spherical whale body
            f'<path d="M116,258 C114,174 176,124 256,124 C336,124 398,174 396,258 C394,344 334,394 256,394 C178,394 118,344 116,258 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Pale cream pleated whale underside
            f'<path d="M126,296 Q256,316 386,296 C374,358 322,392 256,392 C190,392 138,358 126,296 Z" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<path d="M174,308 L184,374 M214,312 L218,388 M256,314 L256,392 M298,312 L294,388 M338,308 L328,374" stroke="{S}" stroke-width="4" opacity="0.55" stroke-linecap="round"/>',
            cel_highlight(212, 168, 48, 20, -20, 0.30),
            cel_shadow("M386,232 C394,306 340,384 256,392 C314,378 362,324 374,244 Z", 0.18),
            # Twin blowholes on forehead + soft water-drop spots
            f'<ellipse cx="234" cy="148" rx="10" ry="5" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<ellipse cx="278" cy="148" rx="10" ry="5" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="170" cy="206" r="14" fill="#ffffff" opacity="0.28"/>',
            f'<circle cx="342" cy="206" r="14" fill="#ffffff" opacity="0.28"/>',
            # Iconic enormous wide square-toothed smile!
            f'<path d="M148,256 Q256,284 364,256 C356,304 316,322 256,322 C196,322 156,304 148,256 Z" fill="#ffffff" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M182,268 L182,310 M218,274 L218,320 M256,276 L256,322 M294,274 L294,320 M330,268 L330,310" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
            # Cheerful small round eyes set wide apart
            *dot_eyes(172, 340, 224, r=11, color=eye),
        ]
        return s

    if dex == 321:  # Wailord: gigantic sleek blimp whale with 4 white back spots, sweeping tail fluke & pleated jaw!
        s += [
            # Giant sweeping rear whale tail fluke curving up-right
            f'<path d="M366,236 C410,180 454,158 452,198 C436,214 422,226 446,256 C418,278 384,268 358,258 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Far right pectoral flipper
            f'<path d="M274,328 C306,368 344,384 358,362 C356,338 326,316 292,312 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Enormous elongated blimp-torpedo body sweeping left-to-right
            f'<path d="M68,266 C66,184 144,144 246,154 C328,162 396,204 402,256 C406,312 344,352 246,356 C144,360 70,334 68,266 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Huge pale cream ribbed lower jaw & belly
            f'<path d="M74,284 Q226,304 388,284 C368,334 312,354 242,356 C148,358 88,334 74,284 Z" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<path d="M114,292 L120,338 M152,296 L156,348 M192,298 L194,354 M234,300 L234,356 M276,298 L274,352 M318,294 L314,344 M356,290 L350,332" stroke="{S}" stroke-width="4" opacity="0.52" stroke-linecap="round"/>',
            cel_highlight(192, 186, 76, 18, -6, 0.28),
            cel_shadow("M396,242 C396,302 332,348 238,354 C306,342 362,306 382,248 Z", 0.18),
            # Signature 4 bright white oval spots across upper back
            f'<ellipse cx="146" cy="196" rx="18" ry="10" transform="rotate(-12 146 196)" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<ellipse cx="204" cy="186" rx="20" ry="11" transform="rotate(-4 204 186)" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<ellipse cx="264" cy="190" rx="19" ry="10" transform="rotate(6 264 190)" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<ellipse cx="320" cy="204" rx="16" ry="9" transform="rotate(14 320 204)" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            # Front broad sweeping pectoral flipper
            f'<path d="M188,314 C146,356 122,388 152,394 C188,390 220,358 232,324 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Wide serene smile line + gentle small whale eye
            f'<path d="M74,284 Q146,292 218,284" fill="none" stroke="{S}" stroke-width="6.5" stroke-linecap="round"/>',
            *dot_eyes(114, 152, 246, r=8.5, color=eye),
            # Tiny water spout mist above head
            f'<path d="M174,148 Q162,118 142,118 M178,148 Q194,116 214,120" fill="none" stroke="{c3}" stroke-width="6" stroke-linecap="round" opacity="0.8"/>',
        ]
        return s

    if dex == 322:  # Numel: chubby sleepy desert camel with green volcano hump, droopy ears & sleepy lidded eyes!
        s += [
            # Stubby little camel tail
            f'<path d="M362,282 C392,276 404,296 390,312 C376,314 364,306 356,298 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Back legs
            f'<path d="M214,344 L210,398 C210,408 242,408 244,398 L248,348 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M312,344 L310,398 C310,408 342,408 344,398 L346,348 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Front legs
            f'<path d="M168,338 L162,400 C162,410 198,410 200,400 L206,344 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M268,342 L268,400 C268,410 304,410 306,400 L308,344 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Iconic volcanic green (or shiny blue) hump rising on back
            f'<path d="M218,228 C236,142 326,142 346,228 C332,258 232,258 218,228 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<ellipse cx="282" cy="168" rx="22" ry="9" fill="#334155" stroke="{S}" stroke-width="5"/>',
            # Plump yellow camel torso
            f'<path d="M162,288 C162,226 218,198 282,204 C346,210 378,248 374,302 C370,350 326,368 266,368 C206,368 162,342 162,288 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Soft pale belly patch + green ring spot on flank
            f'<ellipse cx="268" cy="340" rx="68" ry="22" fill="{c3}" opacity="0.82"/>',
            f'<circle cx="292" cy="276" r="24" fill="none" stroke="{c2}" stroke-width="9"/>',
            cel_highlight(248, 224, 34, 13, -10, 0.28),
            cel_shadow("M368,266 C374,322 336,364 264,366 C318,354 352,322 360,270 Z", 0.16),
            # Droopy camel ears behind head
            f'<path d="M138,192 C108,166 94,186 112,216 C122,224 138,218 148,208 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M212,182 C238,154 256,174 238,206 C226,216 210,212 202,202 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Round boxy snout head
            f'<path d="M108,246 C106,198 140,174 182,178 C220,182 238,210 232,254 C226,294 190,310 154,306 C118,302 108,280 108,246 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<ellipse cx="144" cy="274" rx="34" ry="22" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            # Sleepy half-lidded eyes + cute nose & blank smile
            f'<ellipse cx="144" cy="226" rx="14" ry="14" fill="#ffffff" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="144" cy="229" r="6" fill="{eye}"/>',
            f'<path d="M128,220 L160,220" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
            f'<ellipse cx="198" cy="226" rx="14" ry="14" fill="#ffffff" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="196" cy="229" r="6" fill="{eye}"/>',
            f'<path d="M182,220 L214,220" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
            f'<circle cx="132" cy="268" r="3.5" fill="{S}"/><circle cx="156" cy="268" r="3.5" fill="{S}"/>',
            f'<path d="M132,286 Q146,294 162,284" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 323:  # Camerupt: heavy volcanic camel with twin stone volcano craters erupting magma & blue/gold flank rings!
        s += [
            # Fluffy tufted camel tail
            f'<path d="M366,276 C400,268 418,288 402,312 C386,316 370,308 360,296 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Glowing magma plumes bubbling from twin volcanoes
            f'<path d="M214,132 C210,104 234,94 246,112 C258,92 276,108 268,134 Z" fill="{eye}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<path d="M300,136 C298,110 322,98 334,116 C348,100 364,116 354,138 Z" fill="{eye}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Twin rocky stone volcano humps on back
            f'<path d="M196,222 L216,132 Q242,142 268,132 L286,222 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M282,224 L302,136 Q328,146 354,136 L372,226 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<ellipse cx="242" cy="134" rx="26" ry="8" fill="#1e293b" stroke="{S}" stroke-width="4"/>',
            f'<ellipse cx="328" cy="138" rx="26" ry="8" fill="#1e293b" stroke="{S}" stroke-width="4"/>',
            # Heavy quadrupedal camel legs with dark hooves
            f'<path d="M174,344 L168,406 L210,406 L214,348 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M230,348 L228,406 L266,406 L268,350 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M294,348 L292,406 L332,406 L334,348 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M342,342 L344,404 L380,404 L376,342 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<rect x="168" y="392" width="42" height="14" rx="4" fill="#1e293b" stroke="{S}" stroke-width="4"/>',
            f'<rect x="292" y="392" width="40" height="14" rx="4" fill="#1e293b" stroke="{S}" stroke-width="4"/>',
            # Bulky red-orange (or shiny jet-black) volcano torso
            f'<path d="M164,292 C164,224 222,198 288,202 C354,206 392,248 388,308 C384,358 338,374 276,374 C210,374 164,348 164,292 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_shadow("M380,268 C386,328 344,368 274,370 C330,358 364,324 372,272 Z", 0.20),
            # Signature 3 blue (shiny gold) circular flank rings!
            f'<circle cx="240" cy="284" r="18" fill="none" stroke="{c3}" stroke-width="9"/>',
            f'<circle cx="294" cy="296" r="18" fill="none" stroke="{c3}" stroke-width="9"/>',
            f'<circle cx="344" cy="278" r="16" fill="none" stroke="{c3}" stroke-width="8.5"/>',
            # Broad camel head with shaggy forehead hair tuft & thick jaw
            f'<path d="M88,264 C88,214 128,184 176,188 C218,192 238,224 232,272 C226,314 186,326 144,324 C104,322 88,298 88,264 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Shaggy brow tufts
            f'<polygon points="116,204 134,174 156,196 176,170 192,198 214,182 214,216 116,216" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            cel_highlight(154, 212, 24, 10, -14, 0.25),
            # Stern sleepy eyes & wide muzzle
            *fierce_eyes(126, 184, 244, w=30, h=17, iris=eye, sclera="#ffffff"),
            f'<path d="M108,290 Q154,306 202,288" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 324:  # Torkoal: coal tortoise with dark domed magma-vent shell, billowing white coal smoke & long neck!
        s += [
            # Billowing clouds of white coal smoke rising from top crater!
            f'<path d="M242,146 C220,118 238,84 274,90 C294,68 338,76 346,108 C372,114 374,146 344,158 C318,166 266,164 242,146 Z" '
            f'fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            cel_highlight(296, 102, 28, 12, -10, 0.45),
            # Stubby smoking tail
            f'<path d="M366,316 C398,312 414,332 396,348 C382,352 368,342 360,334 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Sturdy tortoise legs with dark claws
            f'<path d="M180,352 L172,404 L214,404 L218,354 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M236,356 L232,404 L272,404 L274,356 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M306,354 L304,404 L344,404 L346,354 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Heavy charcoal domed volcano-coal shell with scalloped rim
            f'<path d="M168,324 C166,222 222,162 292,164 C362,166 402,226 398,324 C394,356 352,366 286,366 C218,366 172,354 168,324 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Glowing orange-gold magma vents dotted across charcoal shell
            f'<ellipse cx="290" cy="176" rx="28" ry="11" fill="#ea580c" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="236" cy="242" r="18" fill="#ea580c" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="298" cy="236" r="20" fill="#ea580c" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="352" cy="258" r="16" fill="#ea580c" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="264" cy="304" r="17" fill="#ea580c" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="328" cy="312" r="16" fill="#ea580c" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="298" cy="236" r="9" fill="{eye}" opacity="0.88"/>',
            f'<circle cx="236" cy="242" r="8" fill="{eye}" opacity="0.88"/>',
            cel_shadow("M392,248 C398,308 364,358 286,364 C344,352 378,314 384,254 Z", 0.22),
            # Long banded orange-red (or shiny gold) tortoise neck curving forward
            f'<path d="M192,318 C144,316 116,282 118,228 C120,192 146,178 170,190 C186,198 182,228 170,256 C168,274 182,286 204,288 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M126,256 Q150,264 172,258 M132,282 Q156,290 180,282" fill="none" stroke="{c2}" stroke-width="6.5" stroke-linecap="round"/>',
            # Expressive tortoise head with little nostril smoke puffs
            f'<path d="M84,218 C82,178 118,158 156,166 C188,172 198,200 188,232 C176,256 138,262 106,252 C90,246 84,234 84,218 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="76" cy="202" r="12" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="60" cy="186" r="9" fill="{c3}" stroke="{S}" stroke-width="3.5"/>',
            # Gentle drooping eyelids & wise turtle grin
            f'<ellipse cx="136" cy="206" rx="13" ry="12" fill="#ffffff" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="134" cy="208" r="5.5" fill="{S}"/>',
            f'<path d="M120,200 Q136,196 152,202" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
            f'<path d="M98,234 Q134,248 172,232" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 325:  # Spoink: bouncy piglet balancing a big glowing Clamperl pearl on its head with a coiled spring tail!
        s += [
            # Coiled spring tail bouncing vertically underneath body!
            f'<path d="M256,314 C216,322 216,342 256,344 C296,346 296,366 256,368 C222,370 224,390 256,396 C276,400 278,412 256,416" '
            f'fill="none" stroke="{S}" stroke-width="24" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M256,314 C216,322 216,342 256,344 C296,346 296,366 256,368 C222,370 224,390 256,396 C276,400 278,412 256,416" '
            f'fill="none" stroke="{c3}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>',
            # Stubby piglet arms hugging its belly
            f'<path d="M192,272 C158,284 156,314 186,318 C202,318 214,306 218,294 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M320,272 C354,284 356,314 326,318 C310,318 298,306 294,294 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Pear-shaped bouncy pig body
            f'<path d="M190,266 C188,214 218,186 256,186 C294,186 324,214 322,266 C320,308 292,328 256,328 C220,328 192,308 190,266 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_shadow("M314,242 C320,290 296,322 256,326 C288,314 306,288 308,246 Z", 0.18),
            # Perky floppy pig ears framing the balanced pearl
            f'<path d="M204,202 C176,174 154,196 178,224 C188,232 202,226 210,216 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M308,202 C336,174 358,196 334,224 C324,232 310,226 302,216 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Iconic large glossy pink (shiny silver-gray) Clamperl pearl balanced on top of head!
            f'<circle cx="256" cy="134" r="56" fill="{c2}" stroke="{S}" stroke-width="8.5"/>',
            cel_highlight(236, 112, 20, 12, -28, 0.52),
            cel_shadow("M304,114 C312,152 288,186 256,188 C282,178 298,154 298,118 Z", 0.18),
            # Oval pig snout + nostrils + cute bead eyes
            f'<ellipse cx="256" cy="258" rx="30" ry="20" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="246" cy="256" rx="4.5" ry="7" fill="{S}"/>',
            f'<ellipse cx="266" cy="256" rx="4.5" ry="7" fill="{S}"/>',
            *dot_eyes(222, 290, 226, r=8.5, color=eye),
            f'<path d="M242,286 Q256,296 270,286" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 326:  # Grumpig: bipedal psychic boar with black pearls on forehead & belly, curly spring tail & pink snout!
        s += [
            # Curled dark spring tail behind right hip
            f'<path d="M332,334 C382,334 402,296 376,276 C356,264 344,284 362,296 C378,306 394,288 394,264" '
            f'fill="none" stroke="{S}" stroke-width="20" stroke-linecap="round"/>',
            f'<path d="M332,334 C382,334 402,296 376,276 C356,264 344,284 362,296 C378,306 394,288 394,264" '
            f'fill="none" stroke="{c2}" stroke-width="9" stroke-linecap="round"/>',
            # Sturdy black legs with cloven hooves
            f'<path d="M192,344 L182,404 C184,414 226,414 228,404 L234,352 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M278,352 L284,404 C286,414 328,414 330,404 L320,344 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Expressive psychic dancing arms
            f'<path d="M180,256 C126,232 104,264 126,294 C146,308 176,302 194,288 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M332,256 C386,232 408,264 386,294 C366,308 336,302 318,288 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Plump torso (dark charcoal lower belly + purple/shiny-gold upper chest)
            f'<path d="M174,296 C172,232 208,202 256,202 C304,202 340,232 338,296 C336,356 302,380 256,380 C210,380 176,356 174,296 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M180,256 Q256,282 332,256 C328,214 298,202 256,202 C214,202 184,214 180,256 Z" fill="{c1}" stroke="{S}" stroke-width="5.5"/>',
            cel_shadow("M332,262 C338,322 308,374 256,378 C296,364 320,326 324,268 Z", 0.22),
            # Twin glossy black belly pearls with silver specular gleam
            f'<circle cx="228" cy="316" r="22" fill="#0f172a" stroke="{c3}" stroke-width="4.5"/>',
            f'<circle cx="284" cy="316" r="22" fill="#0f172a" stroke="{c3}" stroke-width="4.5"/>',
            f'<circle cx="220" cy="308" r="6" fill="{c3}" opacity="0.88"/>',
            f'<circle cx="276" cy="308" r="6" fill="{c3}" opacity="0.88"/>',
            # Big rounded boar ears + purple/gold head
            f'<path d="M196,154 C156,110 132,146 164,186 C176,196 194,188 202,178 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M316,154 C356,110 380,146 348,186 C336,196 318,188 310,178 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="176" rx="70" ry="58" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_highlight(232, 146, 22, 10, -18, 0.28),
            # Prominent forehead black pearl!
            f'<circle cx="256" cy="140" r="20" fill="#0f172a" stroke="{c3}" stroke-width="4.5"/>',
            f'<circle cx="249" cy="133" r="5.5" fill="{c3}" opacity="0.9"/>',
            # Big pink pig snout + mischievous eyes
            f'<ellipse cx="256" cy="204" rx="28" ry="18" fill="{eye}" stroke="{S}" stroke-width="5.5"/>',
            f'<ellipse cx="246" cy="203" rx="4" ry="6" fill="{S}"/>',
            f'<ellipse cx="266" cy="203" rx="4" ry="6" fill="{S}"/>',
            *cute_eyes(218, 294, 178, r=11, iris="#1e293b", sclera="#ffffff"),
        ]
        return s

    if dex == 327:  # Spinda: dizzy spotted panda-rabbit with spiral eyes, big floppy ears & red/shiny-green spots!
        s += [
            # Cute stubby tail
            f'<circle cx="318" cy="346" r="18" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            # Wobbling panda legs
            f'<ellipse cx="216" cy="382" rx="28" ry="22" transform="rotate(-14 216 382)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="296" cy="382" rx="28" ry="22" transform="rotate(14 296 382)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            # Raised dizzy arms
            f'<path d="M188,280 C138,262 126,294 154,316 C172,324 192,316 202,304 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M324,280 C374,250 388,282 360,308 C342,318 322,314 312,302 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Plump cream panda torso with red/green lower hip mark
            f'<path d="M188,314 C186,258 216,238 256,238 C296,238 326,258 324,314 C322,362 292,380 256,380 C220,380 190,362 188,314 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M194,328 Q256,310 318,328 C312,362 288,378 256,378 C224,378 200,362 194,328 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            cel_shadow("M316,286 C322,336 296,374 256,378 C288,366 308,334 310,290 Z", 0.16),
            # Big iconic round spotted panda-bunny ears
            f'<path d="M214,154 C174,82 122,94 146,158 C160,182 188,186 208,176 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M298,154 C338,82 390,94 366,158 C352,182 324,186 304,176 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<circle cx="164" cy="134" r="22" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="348" cy="134" r="22" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            # Big round head with iconic red (shiny lime-green) asymmetrical spots!
            f'<circle cx="256" cy="204" r="76" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<circle cx="218" cy="184" r="24" fill="{c2}" opacity="0.92"/>',
            f'<circle cx="298" cy="212" r="22" fill="{c3}" opacity="0.90"/>',
            f'<circle cx="262" cy="150" r="15" fill="{c2}" opacity="0.88"/>',
            cel_highlight(230, 158, 24, 11, -20, 0.30),
            # Iconic hypnotic spiral dizzy eyes!
            f'<circle cx="222" cy="202" r="19" fill="#ffffff" stroke="{S}" stroke-width="4.5"/>',
            f'<path d="M222,202 m-2,0 a4,4 0 1,1 8,0 a8,8 0 1,1 -16,0 a12,12 0 1,1 24,0" fill="none" stroke="{eye}" stroke-width="3.8" stroke-linecap="round"/>',
            f'<circle cx="290" cy="202" r="19" fill="#ffffff" stroke="{S}" stroke-width="4.5"/>',
            f'<path d="M290,202 m-2,0 a4,4 0 1,1 8,0 a8,8 0 1,1 -16,0 a12,12 0 1,1 24,0" fill="none" stroke="{eye}" stroke-width="3.8" stroke-linecap="round"/>',
            # Cute open woozy mouth
            f'<path d="M242,238 Q256,226 270,238 Q256,258 242,238 Z" fill="#f43f5e" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 328:  # Trapinch: giant oversized orange/teal head with iconic zig-zag snapping jaws & stubby 4-legged body!
        s += [
            # Stubby quadrupedal antlion body & 4 little legs behind massive head
            f'<path d="M188,342 L182,398 C184,408 214,408 216,398 L220,348 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M292,348 L296,398 C298,408 328,408 330,398 L324,342 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="336" rx="76" ry="52" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<ellipse cx="256" cy="356" rx="54" ry="26" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M222,356 L220,404 C222,412 248,412 250,404 L252,360 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M260,360 L262,404 C264,412 290,412 292,404 L290,356 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Iconic GIGANTIC round snapping boulder-head!
            f'<path d="M126,232 C124,142 184,104 256,104 C328,104 388,142 386,232 C384,312 328,344 256,344 C184,344 128,312 126,232 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_highlight(210, 146, 46, 18, -18, 0.30),
            cel_shadow("M376,204 C384,274 334,336 256,342 C314,328 358,284 366,214 Z", 0.18),
            # Subtle orange-rust temple contour
            f'<path d="M162,158 Q256,124 350,158" fill="none" stroke="{c3}" stroke-width="6" opacity="0.55" stroke-linecap="round"/>',
            # Iconic jagged zig-zag jaw seam cutting across the entire giant head!
            f'<path d="M134,254 L168,282 L198,248 L228,288 L256,252 L284,288 L314,248 L344,282 L378,254" '
            f'fill="none" stroke="{S}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M174,276 L198,254 L222,280 M290,280 L314,254 L338,276" fill="none" stroke="#ffffff" stroke-width="3.5" opacity="0.35"/>',
            # Iconic Trapinch round dark eyes with crisp white X-glint!
            f'<circle cx="196" cy="204" r="22" fill="{eye}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M185,193 L207,215 M207,193 L185,215" stroke="#ffffff" stroke-width="4.5" stroke-linecap="round"/>',
            f'<circle cx="316" cy="204" r="22" fill="{eye}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M305,193 L327,215 M327,193 L305,215" stroke="#ffffff" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 329:  # Vibrava: slender dragonfly-antlion with 4 emerald diamond wings, curled antennae & banded tail!
        s += [
            # Upper-left & upper-right giant diamond dragonfly wings
            f'<polygon points="244,234 114,126 78,198 186,262" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="268,234 398,126 434,198 326,262" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="222,232 126,154 104,196 184,244" fill="{c3}" opacity="0.72"/>',
            f'<polygon points="290,232 386,154 408,196 328,244" fill="{c3}" opacity="0.72"/>',
            # Lower-left & lower-right diamond hind wings
            f'<polygon points="240,264 118,266 108,334 206,304" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="272,264 394,266 404,334 306,304" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Segmented curved dragonfly abdomen + twin diamond tail fans
            f'<path d="M256,282 C256,338 280,382 326,396 C340,398 346,380 332,372 C302,358 286,326 282,282 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M262,318 L288,314 M270,344 L298,338 M288,368 L314,358" stroke="{c2}" stroke-width="6.5" stroke-linecap="round"/>',
            f'<polygon points="334,386 382,360 398,392 350,406" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<polygon points="326,394 342,430 374,418 344,394" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Slender thorax + tucked insect legs
            f'<ellipse cx="256" cy="252" rx="34" ry="44" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M234,274 L214,304 M278,274 L298,304 M236,292 L220,322 M276,292 L292,322" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
            # Twin long swept antennae
            f'<path d="M236,154 Q202,94 166,104" fill="none" stroke="{c1}" stroke-width="9" stroke-linecap="round"/>',
            f'<path d="M236,154 Q202,94 166,104" fill="none" stroke="{S}" stroke-width="3.5" stroke-linecap="round"/>',
            f'<path d="M276,154 Q310,94 346,104" fill="none" stroke="{c1}" stroke-width="9" stroke-linecap="round"/>',
            f'<path d="M276,154 Q310,94 346,104" fill="none" stroke="{S}" stroke-width="3.5" stroke-linecap="round"/>',
            # Expressive dragonfly head + big compound dark eyes
            f'<path d="M214,186 C212,152 232,138 256,138 C280,138 300,152 298,186 C296,214 278,224 256,224 C234,224 216,214 214,186 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_highlight(244, 156, 16, 8, -14, 0.30),
            *cute_eyes(230, 282, 182, r=14, iris=eye, sclera="#fef9c3"),
            f'<path d="M244,206 Q256,214 268,206" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 330:  # Flygon: desert dragon with red-rimmed diamond wings, red eye goggles, swept horns & banded tail fan!
        s += [
            # Iconic giant red-trimmed emerald diamond dragon wings!
            f'<polygon points="222,248 64,132 58,236 184,292" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="208,252 84,158 80,228 182,276" fill="{c1}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<polygon points="290,248 448,132 454,236 328,292" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="304,252 428,158 432,228 330,276" fill="{c1}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            # Sinuous banded dragon tail curving out right with 3 red-rimmed tail-fan diamonds
            f'<path d="M286,348 C356,368 418,342 426,288 C414,284 402,292 396,306 C380,330 338,336 292,324 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M332,336 L338,358 M364,332 L374,352 M392,318 L406,334" stroke="{c3}" stroke-width="7.5" stroke-linecap="round"/>',
            f'<polygon points="418,288 410,244 438,252 444,288" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="424,294 460,274 466,302 428,312" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Strong dragon thighs & clawed feet
            f'<path d="M192,336 C176,374 186,406 218,406 C238,406 242,382 234,352 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M278,352 C270,382 274,406 294,406 C326,406 336,374 320,336 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Sleek slender emerald torso with darker chest stripes
            f'<path d="M206,288 C202,240 226,216 256,216 C286,216 310,240 306,288 C304,344 286,368 256,368 C226,368 208,344 206,288 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M214,274 Q256,288 298,274 M214,306 Q256,320 298,306 M218,336 Q256,348 294,336" fill="none" stroke="{c3}" stroke-width="8" stroke-linecap="round"/>',
            cel_shadow("M300,262 C308,314 292,360 256,366 C284,352 296,316 296,268 Z", 0.18),
            # Expressive 3-clawed forearms
            f'<path d="M214,254 C180,268 174,296 198,306 C214,304 222,290 226,276 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M298,254 C332,268 338,296 314,306 C298,304 290,290 286,276 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Twin long swept dragon-antennae horns
            f'<path d="M236,136 C210,84 166,68 134,82 C164,96 196,114 218,148 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M276,136 C302,84 346,68 378,82 C348,96 316,114 294,148 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Sculpted dragon head + iconic translucent red desert goggles!
            f'<path d="M204,174 C202,136 226,120 256,120 C286,120 310,136 308,174 C306,208 282,226 256,226 C230,226 206,208 204,174 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(240, 140, 18, 8, -14, 0.28),
            f'<ellipse cx="226" cy="176" rx="22" ry="18" fill="{eye}" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="286" cy="176" rx="22" ry="18" fill="{eye}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="226" cy="176" r="7" fill="#fef08a"/><circle cx="226" cy="176" r="3.5" fill="{S}"/>',
            f'<circle cx="286" cy="176" r="7" fill="#fef08a"/><circle cx="286" cy="176" r="3.5" fill="{S}"/>',
            f'<ellipse cx="218" cy="168" rx="6" ry="3.5" fill="#ffffff" opacity="0.65"/>',
            f'<ellipse cx="278" cy="168" rx="6" ry="3.5" fill="#ffffff" opacity="0.65"/>',
            f'<path d="M238,206 Q256,216 274,206" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 331:  # Cacnea: round prickly desert cactus ball with yellow 3-petal crown, thorny club arms & zig-zag mouth!
        s += [
            # Stubby little cactus feet
            f'<ellipse cx="216" cy="392" rx="26" ry="18" fill="{c3}" stroke="{S}" stroke-width="7.5"/>',
            f'<ellipse cx="296" cy="392" rx="26" ry="18" fill="{c3}" stroke="{S}" stroke-width="7.5"/>',
            # Prickly club cactus arms waving cheerfully
            f'<path d="M168,266 C112,238 92,272 114,308 C134,322 164,316 180,302 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M344,266 C400,238 420,272 398,308 C378,322 348,316 332,302 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Thorns jutting from club arms
            f'<polygon points="104,264 82,254 98,278" fill="{c3}" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            f'<polygon points="106,304 84,316 112,316" fill="{c3}" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            f'<polygon points="408,264 430,254 414,278" fill="{c3}" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            f'<polygon points="406,304 428,316 400,316" fill="{c3}" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            # Iconic bright yellow 3-petal desert flower crown on top!
            f'<path d="M214,174 C194,124 222,100 246,144 C252,92 276,92 272,144 C298,100 324,124 298,174 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Plump ribbed cactus ball body
            f'<path d="M158,282 C156,198 202,162 256,162 C310,162 356,198 354,282 C352,356 310,388 256,388 C202,388 160,356 158,282 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Dark green cactus collar scallops & vertical ribs
            f'<path d="M206,174 Q194,274 208,376 M306,174 Q318,274 304,376" fill="none" stroke="{c3}" stroke-width="5" opacity="0.55"/>',
            f'<polygon points="178,342 204,368 230,348 256,374 282,348 308,368 334,342 324,372 256,386 188,372" fill="{c3}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            cel_highlight(218, 206, 30, 14, -22, 0.28),
            cel_shadow("M346,246 C354,316 314,380 256,386 C302,372 336,324 340,254 Z", 0.18),
            # Iconic diamond-shaped black eyes + stitched zig-zag smile!
            f'<polygon points="218,228 232,248 218,268 204,248" fill="{eye}" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            f'<polygon points="294,228 308,248 294,268 280,248" fill="{eye}" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            f'<circle cx="215" cy="242" r="4" fill="#ffffff"/><circle cx="291" cy="242" r="4" fill="#ffffff"/>',
            f'<path d="M210,294 L224,310 L240,294 L256,312 L272,294 L288,310 L302,294" fill="none" stroke="{S}" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 332:  # Cacturne: eerie scarecrow cactus with pointed witch hat, spiked collar, diamond chest buttons & glowing yellow eyes!
        s += [
            # Tall thorny scarecrow legs
            f'<path d="M210,336 L196,412 L234,412 L242,340 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M270,340 L278,412 L316,412 L302,336 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Long outstretched spiked club arms
            f'<path d="M204,248 C142,232 96,256 96,294 C118,308 164,300 206,282 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M308,248 C370,232 416,256 416,294 C394,308 348,300 306,282 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Spikes along both arms
            f'<polygon points="122,246 112,222 138,242" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            f'<polygon points="154,242 148,218 170,240" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            f'<polygon points="390,246 400,222 374,242" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            f'<polygon points="358,242 364,218 342,240" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            # Scarecrow torso + spiked dark poncho collar
            f'<path d="M202,244 C198,296 206,348 256,352 C306,348 314,296 310,244 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="194,234 218,266 240,246 256,274 272,246 294,266 318,234 304,220 208,220" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Signature vertical dark diamond buttons down torso
            f'<polygon points="256,280 268,296 256,312 244,296" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            f'<polygon points="256,318 266,332 256,346 246,332" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            cel_shadow("M306,258 C312,308 296,344 256,350 C284,338 298,306 298,264 Z", 0.20),
            # Scarecrow head + tall crooked pointed witch-cactus hat!
            f'<ellipse cx="256" cy="186" rx="52" ry="44" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M168,162 Q256,142 344,162 Q256,184 168,162 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M208,158 C216,104 246,66 286,74 C272,102 292,130 304,158 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="242,102 224,90 238,116" fill="{c3}" stroke="{S}" stroke-width="3.5"/>',
            # Glowing eerie yellow eyes inside dark sockets + stitched grin
            f'<polygon points="220,174 244,182 236,198 216,192" fill="{S}"/>',
            f'<polygon points="292,174 268,182 276,198 296,192" fill="{S}"/>',
            f'<circle cx="230" cy="186" r="6" fill="{eye}"/><circle cx="282" cy="186" r="6" fill="{eye}"/>',
            f'<path d="M226,210 L236,218 L246,208 L256,218 L266,208 L276,218 L286,210" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 333:  # Swablu: adorable sky-blue (shiny gold) songbird with huge fluffy cotton-cloud wings & twin head plumes!
        s += [
            # Cute fanned blue/gold tail feathers
            f'<polygon points="232,334 218,388 256,368 294,388 280,334" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Dainty little white bird feet
            f'<path d="M234,344 L224,376 M234,364 L214,374 M234,364 L236,378" stroke="#f8fafc" stroke-width="7" stroke-linecap="round"/>',
            f'<path d="M278,344 L288,376 M278,364 L298,374 M278,364 L276,378" stroke="#f8fafc" stroke-width="7" stroke-linecap="round"/>',
            # Iconic GIGANTIC fluffy billowing cotton-cloud wings!
            f'<path d="M204,234 C156,196 96,204 82,248 C62,272 78,322 122,326 C142,344 188,334 206,304 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M308,234 C356,196 416,204 430,248 C450,272 434,322 390,326 C370,344 324,334 306,304 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M106,258 Q132,242 156,262 M116,296 Q146,282 174,298" fill="none" stroke="{c3}" stroke-width="6" stroke-linecap="round"/>',
            f'<path d="M406,258 Q380,242 356,262 M396,296 Q366,282 338,298" fill="none" stroke="{c3}" stroke-width="6" stroke-linecap="round"/>',
            # Twin sweeping forehead ribbon crest feathers!
            f'<path d="M248,184 C230,130 198,112 184,132 C206,144 226,164 238,194 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M262,184 C276,122 308,100 326,122 C304,138 286,162 272,194 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Plump adorable round songbird body
            f'<circle cx="256" cy="264" r="68" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_highlight(232, 224, 24, 12, -24, 0.32),
            cel_shadow("M318,244 C326,292 296,330 256,332 C288,320 310,292 312,250 Z", 0.16),
            # Sparkling big cute bird eyes & tiny white triangular beak
            *cute_eyes(228, 284, 254, r=12, iris=eye, sclera="#ffffff"),
            f'<polygon points="244,274 268,274 256,294" fill="#ffffff" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 334:  # Altaria: graceful dragon-bird wrapped in massive cloud plumage with long swan neck & twin crest ribbons!
        s += [
            # Long trailing sky-blue (shiny gold) fanned tail plumes
            f'<path d="M214,352 L174,418 L224,394 L256,426 L288,394 L338,418 L298,352 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Huge layered cumulus cloud wings wrapping entire torso!
            f'<path d="M188,256 C132,216 74,234 72,286 C54,324 88,368 144,362 C178,382 224,376 256,368 C288,376 334,382 368,362 C424,368 458,324 440,286 C438,234 380,216 324,256 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Inner billowy cloud puffs for depth
            f'<path d="M138,314 C122,276 164,248 202,268 C222,240 290,240 310,268 C348,248 390,276 374,314 C378,352 332,374 294,358 C272,374 240,374 218,358 C180,374 134,352 138,314 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M112,298 Q144,276 172,298 M340,298 Q368,276 400,298 M218,342 Q256,362 294,342" fill="none" stroke="{c3}" stroke-width="6" stroke-linecap="round"/>',
            cel_shadow("M432,296 C444,336 404,368 342,364 C384,354 416,332 424,298 Z", 0.14),
            # Long graceful curved sky-blue (shiny gold) swan neck rising from clouds
            f'<path d="M226,282 C218,226 226,184 244,162 L272,162 C288,184 294,226 286,282 Q256,296 226,282 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Twin long flowing ribbon-like crest plumes curving gracefully back!
            f'<path d="M244,132 C220,76 160,64 136,96 C168,94 202,110 228,144 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M268,132 C292,76 352,64 376,96 C344,94 310,110 284,144 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Delicate sculpted bird-dragon head
            f'<ellipse cx="256" cy="158" rx="44" ry="38" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            cel_highlight(242, 136, 15, 7, -18, 0.34),
            *cute_eyes(236, 276, 156, r=10.5, iris=eye, sclera="#ffffff"),
            f'<polygon points="244,174 268,174 256,194" fill="#ffffff" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 335:  # Zangoose: fierce white cat-mongoose with jagged crimson (shiny blue) scars, big slashing claws & bushy tail!
        s += [
            # Big fluffy upright mongoose tail curving behind right
            f'<path d="M312,334 C382,326 428,266 408,200 C384,210 368,236 364,264 C350,286 330,298 308,304 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M352,296 Q388,268 398,224" fill="none" stroke="{c3}" stroke-width="6" opacity="0.7" stroke-linecap="round"/>',
            # Muscular hind legs + clawed paws
            f'<path d="M192,336 L180,404 L224,404 L234,344 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M278,344 L288,404 L332,404 L320,336 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Agile white torso with signature jagged M-shaped crimson (shiny blue) chest scar!
            f'<path d="M188,292 C186,232 214,208 256,208 C298,208 326,232 324,292 C322,352 294,376 256,376 C218,376 190,352 188,292 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M196,262 L222,296 L256,258 L290,296 L316,262 L308,298 L288,324 L256,290 L224,324 L204,298 Z" fill="{c2}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            cel_shadow("M318,262 C324,320 298,370 256,374 C290,362 310,324 312,268 Z", 0.16),
            # Slashing arms with huge black razor claws!
            f'<path d="M194,254 C140,248 112,282 132,314 C152,326 184,312 200,294 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="122,300 94,322 128,314 106,338 140,320 128,344 152,320" fill="#1e293b" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            f'<path d="M318,254 C372,248 400,282 380,314 C360,326 328,312 312,294 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="390,300 418,322 384,314 406,338 372,320 384,344 360,320" fill="#1e293b" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            # Pointed cat-mongoose ears (one notched!) + spiky cheek tufts
            f'<polygon points="196,154 166,94 232,128" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="316,154 346,94 280,128" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="192,146 176,112 218,134" fill="{c2}"/>',
            f'<polygon points="320,146 336,112 294,134" fill="{c2}"/>',
            # Fierce sculpted white head + iconic red (shiny blue) lightning eye-scar!
            f'<path d="M188,186 C188,136 220,118 256,118 C292,118 324,136 324,186 C324,226 292,244 256,244 C220,244 188,226 188,186 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M214,124 L230,162 L212,174 L236,204 L214,228 L194,196 L208,176 L194,146 Z" fill="{c2}" opacity="0.92"/>',
            cel_highlight(278, 144, 20, 9, 14, 0.35),
            *fierce_eyes(222, 290, 182, w=34, h=20, iris="#dc2626", sclera=eye),
            f'<path d="M234,218 Q256,208 278,218" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 336:  # Seviper: coiled glossy black viper with purple/green hex scales, yellow/pink scars & crimson/cyan blade-tail!
        s += [
            # Iconic massive curved blade-tail slicing up on the right!
            f'<path d="M326,304 C394,284 434,214 406,142 C384,164 366,204 358,244 C346,266 332,276 318,282 Z" fill="{eye}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M402,154 C394,194 378,236 356,264" fill="none" stroke="#ffffff" stroke-width="5" opacity="0.45" stroke-linecap="round"/>',
            # Sinuous coiled glossy black serpent body!
            f'<path d="M126,356 C94,316 118,266 178,268 C222,270 256,288 308,284 C368,280 398,322 368,366 C338,408 246,412 178,396 C148,388 134,372 126,356 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M148,348 C156,316 204,306 256,312 C308,318 352,324 344,354 C334,378 272,386 210,378 C172,374 146,362 148,348 Z" '
            f'fill="#0f172a" stroke="{S}" stroke-width="5" opacity="0.55"/>',
            # Upright cobra-like neck rising to fierce fanged viper head
            f'<path d="M192,284 C180,236 188,194 212,174 L268,174 C284,198 286,242 272,288 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Purple (shiny neon-green) hexagonal scales & yellow (shiny pink) jagged scars!
            f'<polygon points="154,322 170,312 186,322 186,340 170,350 154,340" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            f'<polygon points="222,336 238,326 254,336 254,354 238,364 222,354" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            f'<polygon points="292,332 308,322 324,332 324,350 308,360 292,350" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            f'<path d="M196,238 L224,226 L216,252 L252,240 L242,268 L272,254" fill="none" stroke="{c3}" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<ellipse cx="238" cy="212" rx="34" ry="11" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            # Fierce angular viper head with twin crimson/cyan fangs & spiked crest!
            f'<path d="M168,172 C164,126 196,104 242,108 C288,112 316,138 308,180 C300,214 266,226 230,224 C192,222 170,202 168,172 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="204,116 218,86 240,110 264,88 274,118" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            cel_highlight(228, 134, 24, 9, -12, 0.28),
            # Twin menacing crimson/pink fangs hanging from upper jaw
            f'<polygon points="196,204 206,244 220,208" fill="{eye}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<polygon points="262,208 276,244 286,204" fill="{eye}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            *fierce_eyes(206, 270, 166, w=34, h=20, iris=eye, sclera="#fef08a"),
        ]
        return s

    if dex == 339:  # Barboach: sleek mud-loach fish with twin wavy whiskers, jagged black zig-zag flank stripe & translucent fins!
        s += [
            # Rounded translucent dorsal & ventral fins + broad fanned caudal tail
            f'<path d="M234,202 C254,158 298,158 308,204 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M254,306 C268,348 308,348 318,302 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M358,242 C398,204 440,214 436,262 C440,308 398,318 358,280 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M376,250 L420,236 M378,262 L424,262 M376,274 L420,288" stroke="{S}" stroke-width="3.5" opacity="0.45" stroke-linecap="round"/>',
            # Sleek sinuous silver-blue (shiny cream-gold) mud-loach body
            f'<path d="M96,264 C96,214 156,192 238,198 C306,204 358,224 374,262 C358,300 306,318 238,322 C156,326 96,310 96,264 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(202, 224, 58, 14, -8, 0.34),
            cel_shadow("M368,256 C352,296 302,316 226,320 C286,310 338,290 356,258 Z", 0.18),
            # Iconic jagged zig-zag black (shiny brown) lateral stripe!
            f'<path d="M168,262 L192,238 L216,282 L244,238 L272,282 L298,242 L324,278 L348,258" '
            f'fill="none" stroke="{c3}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>',
            # Pectoral side fin
            f'<path d="M174,284 C156,318 176,340 206,324 C216,312 212,292 198,284 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Twin long flowing feeler whiskers sweeping forward!
            f'<path d="M114,254 C74,230 54,202 68,184" fill="none" stroke="{S}" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M114,254 C74,230 54,202 68,184" fill="none" stroke="{c2}" stroke-width="7" stroke-linecap="round"/>',
            f'<path d="M114,274 C76,296 58,328 76,342" fill="none" stroke="{S}" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M114,274 C76,296 58,328 76,342" fill="none" stroke="{c2}" stroke-width="7" stroke-linecap="round"/>',
            # Cute loach bead eyes & pouty mouth
            *dot_eyes(134, 158, 240, r=7.5, color=eye),
            f'<path d="M100,276 Q122,288 144,276" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 340:  # Whiscash: plump navy-blue catfish with iconic yellow W-mark on forehead, long wavy whiskers & wide goofy grin!
        s += [
            # Sweeping rounded catfish dorsal fin & tail fluke
            f'<path d="M220,160 C246,104 294,104 302,162 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M358,244 C404,202 442,216 436,266 C442,316 404,332 358,292 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Side pectoral fins
            f'<path d="M138,316 C92,332 82,368 116,376 C144,376 164,356 172,336 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M374,316 C420,332 430,368 396,376 C368,376 348,356 340,336 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Plump broad catfish body
            f'<path d="M114,276 C112,188 174,146 256,146 C338,146 398,188 396,276 C394,352 338,384 256,384 C174,384 116,352 114,276 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Pale scalloped light-blue belly
            f'<path d="M148,324 Q184,306 220,326 Q256,306 292,326 Q328,306 364,324 C350,366 308,382 256,382 C204,382 162,366 148,324 Z" '
            f'fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            cel_highlight(212, 182, 46, 16, -16, 0.25),
            cel_shadow("M386,244 C394,312 342,376 256,382 C316,368 364,322 374,252 Z", 0.20),
            # Iconic bright yellow (shiny orange) W-mark on forehead!
            f'<path d="M210,174 L228,214 L256,184 L284,214 L302,174" fill="none" stroke="{S}" stroke-width="17" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M210,174 L228,214 L256,184 L284,214 L302,174" fill="none" stroke="{c2}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>',
            # Iconic long wavy yellow (shiny orange) catfish whiskers!
            f'<path d="M146,274 C98,256 64,276 58,314 C72,302 98,298 134,300" fill="none" stroke="{S}" stroke-width="16" stroke-linecap="round"/>',
            f'<path d="M146,274 C98,256 64,276 58,314" fill="none" stroke="{c2}" stroke-width="9" stroke-linecap="round"/>',
            f'<path d="M366,274 C414,256 448,276 454,314" fill="none" stroke="{S}" stroke-width="16" stroke-linecap="round"/>',
            f'<path d="M366,274 C414,256 448,276 454,314" fill="none" stroke="{c2}" stroke-width="9" stroke-linecap="round"/>',
            # Huge happy open catfish grin + tiny cheerful bead eyes
            f'<path d="M158,282 Q256,316 354,282 Q336,330 256,332 Q176,330 158,282 Z" fill="#f472b6" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M168,288 Q256,306 344,288" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
            *dot_eyes(184, 328, 240, r=9.5, color=eye),
        ]
        return s

    if dex == 341:  # Corphish: feisty red crayfish with twin big snapping pincers, 3-prong head crest & fanned lobster tail!
        s += [
            # Fanned 3-plate lobster tail behind body
            f'<path d="M214,344 L182,402 Q216,416 240,394 L256,418 L272,394 Q296,416 330,402 L298,344 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Scuttling crayfish legs
            f'<path d="M196,356 L168,392 M214,366 L196,404 M316,356 L344,392 M298,366 L316,404" stroke="{S}" stroke-width="13" stroke-linecap="round"/>',
            f'<path d="M196,356 L168,392 M214,366 L196,404 M316,356 L344,392 M298,366 L316,404" stroke="{c1}" stroke-width="6" stroke-linecap="round"/>',
            # Twin BIG oversized snapping crayfish pincers raised high!
            f'<path d="M188,274 L144,252 C100,236 74,190 96,154 C118,144 132,164 132,188 L156,162 C176,176 178,218 158,242 L198,256 Z" '
            f'fill="{c3}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M324,274 L368,252 C412,236 438,190 416,154 C394,144 380,164 380,188 L356,162 C336,176 334,218 354,242 L314,256 Z" '
            f'fill="{c3}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(108, 178, 12, 6, -30, 0.35),
            cel_highlight(404, 178, 12, 6, 30, 0.35),
            # Iconic 3-pronged pointed crayfish head crest!
            f'<polygon points="222,172 198,108 242,148 256,88 270,148 314,108 290,172" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Plump oval crustacean shell body + cream lower torso/jaw
            f'<path d="M184,264 C180,186 212,154 256,154 C300,154 332,186 328,264 C326,338 296,368 256,368 C216,368 186,338 184,264 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M192,262 Q256,282 320,262 C318,330 292,364 256,364 C220,364 194,330 192,262 Z" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            f'<path d="M204,306 Q256,318 308,306 M212,334 Q256,346 300,334" fill="none" stroke="{S}" stroke-width="4" opacity="0.5"/>',
            cel_highlight(232, 180, 26, 10, -18, 0.28),
            cel_shadow("M320,236 C328,304 298,360 256,366 C290,352 312,312 314,244 Z", 0.18),
            # Feisty wide expressive round eyes + confident grin
            *cute_eyes(222, 290, 224, r=16, iris=eye, sclera="#ffffff"),
            f'<path d="M226,272 Q256,286 286,272" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 342:  # Crawdaunt: armored rogue lobster with giant spiked pincers, big golden star crown & navy chest bands!
        s += [
            # Heavy lobster armored legs
            f'<path d="M196,346 L176,408 L216,408 L228,354 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M316,346 L336,408 L296,408 L284,354 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Enormous jagged twin rogue pincer-claws!
            f'<path d="M188,266 L142,248 C82,226 56,162 90,118 C118,116 128,154 126,180 L158,136 C188,162 186,216 158,236 L198,250 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M98,176 L116,188 L108,206 L128,212" fill="none" stroke="{eye}" stroke-width="6" stroke-linecap="round"/>',
            f'<path d="M324,266 L370,248 C430,226 456,162 422,118 C394,116 384,154 386,180 L354,136 C324,162 326,216 354,236 L314,250 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M414,176 L396,188 L404,206 L384,212" fill="none" stroke="{eye}" stroke-width="6" stroke-linecap="round"/>',
            # Broad armored torso with signature navy-blue chest bands!
            f'<path d="M184,262 C180,192 214,166 256,166 C298,166 332,192 328,262 C326,338 296,368 256,368 C216,368 186,338 184,262 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M196,266 Q256,284 316,266 L312,344 Q256,366 200,344 Z" fill="{eye}" stroke="{S}" stroke-width="5.5"/>',
            f'<path d="M196,292 Q256,308 316,292 M200,322 Q256,338 312,322" fill="none" stroke="{c3}" stroke-width="11" stroke-linecap="round"/>',
            cel_shadow("M320,236 C328,306 298,360 256,366 C290,352 312,312 314,244 Z", 0.20),
            # Iconic giant 5-point GOLDEN STAR CROWN on forehead!
            f'<polygon points="256,74 274,126 328,128 286,160 302,210 256,180 210,210 226,160 184,128 238,126" '
            f'fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_highlight(256, 134, 18, 10, 0, 0.34),
            # Fierce rogue lobster eyes + scowling jaw
            *fierce_eyes(220, 292, 224, w=34, h=20, iris="#0f172a", sclera="#ffffff"),
            f'<path d="M218,256 Q256,244 294,256" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
        ]
        return s

    if dex == 343:  # Baltoy: spinning ancient clay-doll top balancing on one pointed foot with crimson/green spirals & arms!
        s += [
            # Spinning aura rings beneath pointed single foot
            f'<ellipse cx="256" cy="402" rx="68" ry="13" fill="none" stroke="{c2}" stroke-width="4.5" stroke-dasharray="12 8" opacity="0.72"/>',
            # Outstretched clay-doll horizontal arms with banded cuffs
            f'<path d="M214,264 C162,250 116,246 106,270 C104,292 146,298 206,296 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M298,264 C350,250 396,246 406,270 C408,292 366,298 306,296 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M142,256 L140,292 M370,256 L372,292" stroke="{c2}" stroke-width="8" stroke-linecap="round"/>',
            # Tapered spinning-top ancient clay body narrowing to a single point!
            f'<path d="M196,248 C196,222 316,222 316,248 C320,308 286,356 256,404 C226,356 192,308 196,248 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Ancient crimson (shiny green) circular chest target & waist band
            f'<circle cx="256" cy="296" r="24" fill="none" stroke="{c2}" stroke-width="8"/>',
            f'<circle cx="256" cy="296" r="8" fill="{c2}"/>',
            f'<path d="M216,342 Q256,356 296,342" fill="none" stroke="{c2}" stroke-width="7.5" stroke-linecap="round"/>',
            cel_shadow("M312,262 C314,316 284,362 256,400 C280,356 302,314 306,266 Z", 0.18),
            # Wide flared clay idol head + top spire knob
            f'<path d="M242,126 L256,82 L270,126 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M168,176 C164,132 204,116 256,116 C308,116 348,132 344,176 C340,222 304,242 256,242 C208,242 172,222 168,176 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(222, 142, 26, 10, -16, 0.28),
            # Signature ancient crimson/green eye mask rings & glowing eyes!
            f'<path d="M188,166 Q220,148 248,170 Q220,202 188,186 Z" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<path d="M324,166 Q292,148 264,170 Q292,202 324,186 Z" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<circle cx="218" cy="176" r="10" fill="{c3}"/><circle cx="218" cy="176" r="5" fill="{eye}"/>',
            f'<circle cx="294" cy="176" r="10" fill="{c3}"/><circle cx="294" cy="176" r="5" fill="{eye}"/>',
            f'<circle cx="256" cy="212" r="9" fill="{c2}" stroke="{S}" stroke-width="3.5"/>',
        ]
        return s

    if dex == 344:  # Claydol: levitating ancient clay idol with ring of 360-degree eyes, floating detached arms & white chest swirls!
        s += [
            # Floating detached cannon-like ancient clay arms levitating on each side!
            f'<path d="M158,256 C126,252 94,268 82,302 C82,326 112,334 146,318 C164,306 170,278 158,256 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M114,274 L132,318" stroke="{c2}" stroke-width="9" stroke-linecap="round"/>',
            f'<ellipse cx="94" cy="306" rx="12" ry="18" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M354,256 C386,252 418,268 430,302 C430,326 400,334 366,318 C348,306 342,278 354,256 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M398,274 L380,318" stroke="{c2}" stroke-width="9" stroke-linecap="round"/>',
            f'<ellipse cx="418" cy="306" rx="12" ry="18" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            # Bulbous amphora-like levitating charcoal clay torso tapering to bottom point
            f'<path d="M180,276 C174,218 208,196 256,196 C304,196 338,218 332,276 C326,348 290,388 256,412 C222,388 186,348 180,276 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Iconic crimson (shiny gold) & crisp white ancient chest swirls!
            f'<path d="M196,262 Q256,282 316,262" fill="none" stroke="{c2}" stroke-width="11" stroke-linecap="round"/>',
            f'<circle cx="222" cy="310" r="19" fill="none" stroke="{c3}" stroke-width="7.5"/>',
            f'<circle cx="290" cy="310" r="19" fill="none" stroke="{c3}" stroke-width="7.5"/>',
            f'<path d="M222,310 L256,356 L290,310" fill="none" stroke="{c2}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>',
            cel_shadow("M324,252 C328,324 292,374 256,406 C286,368 312,320 316,258 Z", 0.22),
            # Wide saucer-domed head + top spire knob
            f'<path d="M240,120 L256,78 L272,120 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M160,168 C158,122 200,108 256,108 C312,108 354,122 352,168 C350,210 310,226 256,226 C202,226 162,210 160,168 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_highlight(224, 128, 28, 9, -12, 0.24),
            # Iconic ring of big staring ancient white-and-red/gold eyes all around head!
            f'<ellipse cx="182" cy="168" rx="16" ry="20" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="182" cy="168" r="8" fill="{eye}"/>',
            f'<ellipse cx="230" cy="172" rx="20" ry="22" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="230" cy="172" r="10" fill="{eye}"/><circle cx="230" cy="172" r="4.5" fill="{S}"/>',
            f'<ellipse cx="282" cy="172" rx="20" ry="22" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="282" cy="172" r="10" fill="{eye}"/><circle cx="282" cy="172" r="4.5" fill="{S}"/>',
            f'<ellipse cx="330" cy="168" rx="16" ry="20" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="330" cy="168" r="8" fill="{eye}"/>',
        ]
        return s

    if dex == 345:  # Lileep: prehistoric purple (shiny green) sea-lily with waving pink tentacles & glowing eyes in dark hood!
        s += [
            # Bulbous anchored sea-lily stalk base gripping rock floor with 4 root toes
            f'<path d="M174,382 C164,348 202,324 256,324 C310,324 348,348 338,382 C328,408 292,412 256,412 C220,412 184,408 174,382 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M214,376 Q256,392 298,376" fill="none" stroke="{c2}" stroke-width="7.5" stroke-linecap="round"/>',
            # Curved slender prehistoric stalk neck with yellow stripe
            f'<path d="M226,336 C214,290 218,262 232,242 L280,242 C294,262 298,290 286,336 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M224,292 Q256,304 288,292" fill="none" stroke="{c2}" stroke-width="8" stroke-linecap="round"/>',
            # Waving ring of 6 coral-pink sea-anemone flower tentacles radiating around head!
            f'<path d="M214,158 C178,108 134,116 146,154 C156,174 188,184 210,184 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M298,158 C334,108 378,116 366,154 C356,174 324,184 302,184 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M242,140 C222,82 256,64 264,128 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M270,140 C292,82 324,96 290,148 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M198,202 C142,196 122,232 156,248 C178,254 202,240 214,226 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M314,202 C370,196 390,232 356,248 C334,254 310,240 298,226 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Bulbous purple/green flower-cup head + dark inner shadow cavity!
            f'<path d="M188,196 C188,144 220,126 256,126 C292,126 324,144 324,196 C324,244 294,262 256,262 C218,262 188,244 188,196 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(224, 148, 22, 9, -20, 0.28),
            # Yellow prehistoric eye-like rings on lower rim + dark glowing-eye cavity
            f'<circle cx="206" cy="238" r="10" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="306" cy="238" r="10" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            f'<ellipse cx="256" cy="196" rx="46" ry="34" fill="#0f172a" stroke="{S}" stroke-width="6"/>',
            # Glowing bright yellow prehistoric eyes peering out of darkness!
            f'<circle cx="236" cy="196" r="11" fill="{eye}"/><circle cx="236" cy="196" r="4" fill="#ffffff"/>',
            f'<circle cx="276" cy="196" r="11" fill="{eye}"/><circle cx="276" cy="196" r="4" fill="#ffffff"/>',
        ]
        return s

    if dex == 346:  # Cradily: tall prehistoric green (shiny purple) crinoid dino-plant with 8 pink crown tentacles & yellow eye-spots!
        s += [
            # Sturdy ancient root-tail & 4 clawed base feet
            f'<path d="M164,376 C142,394 156,414 196,408 L224,394 L256,412 L288,394 L316,408 C356,414 370,394 348,376 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Bulbous ringed pear-shaped dinosaur body
            f'<path d="M174,344 C168,284 204,254 256,254 C308,254 344,284 338,344 C334,386 300,398 256,398 C212,398 178,386 174,344 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Iconic pale green-yellow leafy collar spots around lower body
            f'<circle cx="212" cy="342" r="14" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="256" cy="356" r="16" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="300" cy="342" r="14" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            cel_shadow("M330,308 C338,358 308,392 256,396 C294,384 320,354 324,312 Z", 0.18),
            # Long graceful curved sauropod-crinoid neck rising high!
            f'<path d="M226,272 C216,222 222,190 232,172 L280,172 C290,190 296,222 286,272 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M228,224 Q256,236 284,224 M228,248 Q256,260 284,248" fill="none" stroke="{c3}" stroke-width="6.5" stroke-linecap="round"/>',
            # Iconic 8 glowing pink coral tentacles sprouting around the crown!
            f'<path d="M214,132 C170,84 128,100 148,136 C162,152 192,158 212,158 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M298,132 C342,84 384,100 364,136 C350,152 320,158 300,158 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M238,116 C216,60 248,52 256,108 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M274,116 C296,60 264,52 256,108 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M196,174 C138,162 118,202 154,218 C178,224 202,208 212,194 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M316,174 C374,162 394,202 358,218 C334,224 310,208 300,194 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Hooded crinoid flower head with iconic decoy yellow eye-spots on brow + glowing eyes inside cowl!
            f'<path d="M192,162 C192,114 222,98 256,98 C290,98 320,114 320,162 C320,204 292,220 256,220 C220,220 192,204 192,162 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<ellipse cx="224" cy="124" rx="14" ry="8" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<ellipse cx="288" cy="124" rx="14" ry="8" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<ellipse cx="256" cy="170" rx="44" ry="30" fill="#0f172a" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="236" cy="170" r="10" fill="{eye}"/><circle cx="236" cy="170" r="3.5" fill="#ffffff"/>',
            f'<circle cx="276" cy="170" r="10" fill="{eye}"/><circle cx="276" cy="170" r="3.5" fill="#ffffff"/>',
        ]
        return s

    if dex == 347:  # Anorith: ancient shrimp-trilobite with stalked eyes, twin curved claws & 8 red-tipped swimming feathers!
        s += [
            # 8 iconic red-and-white feathered lateral swimming paddles fanning out both sides!
            f'<path d="M196,232 C136,204 88,212 84,238 C108,252 152,258 194,256 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M194,268 C132,262 84,282 90,308 C116,316 158,310 196,294 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M202,306 C150,322 114,352 132,374 C158,376 192,356 214,332 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M316,232 C376,204 424,212 428,238 C404,252 360,258 318,256 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M318,268 C380,262 428,282 422,308 C396,316 354,310 316,294 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M310,306 C362,322 398,352 380,374 C354,376 320,356 298,332 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Fanned trilobite tail paddles
            f'<polygon points="222,344 188,408 242,388 256,416 270,388 324,408 290,344" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Segmented slate-gray (shiny bronze) armored trilobite carapace!
            f'<path d="M188,248 C184,174 216,138 256,138 C296,138 328,174 324,248 C320,332 292,370 256,370 C220,370 192,332 188,248 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Armored plate seams + crisp white facial stripes & red forehead crest
            f'<path d="M196,248 Q256,264 316,248 M200,290 Q256,306 312,290 M208,330 Q256,344 304,330" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
            f'<path d="M214,164 L256,188 L298,164" fill="none" stroke="{c3}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<polygon points="232,148 256,120 280,148 256,164" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            cel_highlight(232, 198, 22, 10, -18, 0.28),
            # Twin curved raptorial shrimp claws tucked under front face!
            f'<path d="M214,208 C186,222 182,256 218,266 C234,264 240,248 232,234 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M298,208 C326,222 330,256 294,266 C278,264 272,248 280,234 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Iconic wide stalked eyes jutting out from sides of head!
            f'<path d="M194,174 L148,154" stroke="{S}" stroke-width="18" stroke-linecap="round"/>',
            f'<path d="M194,174 L148,154" stroke="{c1}" stroke-width="9" stroke-linecap="round"/>',
            f'<circle cx="144" cy="152" r="18" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="142" cy="152" r="8" fill="{eye}"/><circle cx="139" cy="148" r="3" fill="#ffffff"/>',
            f'<path d="M318,174 L364,154" stroke="{S}" stroke-width="18" stroke-linecap="round"/>',
            f'<path d="M318,174 L364,154" stroke="{c1}" stroke-width="9" stroke-linecap="round"/>',
            f'<circle cx="368" cy="152" r="18" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="370" cy="152" r="8" fill="{eye}"/><circle cx="367" cy="148" r="3" fill="#ffffff"/>',
        ]
        return s

    if dex == 348:  # Armaldo: armored bipedal ancient predator with broad blue/rust carapace, stalked eyes, massive claws & crimson wing-fronds!
        s += [
            # Six crimson-and-yellow wing-fronds fanning behind shoulders & tail!
            f'<path d="M188,218 C122,164 78,184 96,228 C118,244 156,246 190,240 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M324,218 C390,164 434,184 416,228 C394,244 356,246 322,240 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M294,352 C368,368 426,336 426,288 C402,286 382,306 364,322 C338,334 314,334 294,330 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Armored bipedal legs with yellow knee plates
            f'<path d="M194,340 L176,408 L224,408 L234,348 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M278,348 L288,408 L336,408 L318,340 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="188,370 218,370 204,394" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<polygon points="294,370 324,370 308,394" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            # Broad armored shoulder carapace + segmented chest plates
            f'<path d="M174,254 C174,196 212,174 256,174 C300,174 338,196 338,254 C336,330 302,366 256,366 C210,366 176,330 174,254 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="204,220 256,250 308,220 296,268 256,290 216,268" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="218,298 256,322 294,298 286,342 256,358 226,342" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            cel_shadow("M330,238 C338,308 304,360 256,364 C294,352 320,312 324,244 Z", 0.20),
            # Massive armored arms ending in huge twin curved bone-white slashing claws!
            f'<path d="M182,248 C134,250 106,282 114,322 L152,324 C156,302 174,286 196,278 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M114,316 L84,368 L124,344 L112,386 L150,336 Z" fill="{eye}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M330,248 C378,250 406,282 398,322 L360,324 C356,302 338,286 316,278 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M398,316 L428,368 L388,344 L400,386 L362,336 Z" fill="{eye}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Armored predator head + side stalked fierce eyes + yellow brow crest!
            f'<path d="M204,158 C202,114 226,96 256,96 C286,96 310,114 308,158 C306,192 284,206 256,206 C228,206 206,192 204,158 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="224,116 256,92 288,116 256,142" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<path d="M204,150 L166,138 M308,150 L346,138" stroke="{S}" stroke-width="16" stroke-linecap="round"/>',
            f'<path d="M204,150 L166,138 M308,150 L346,138" stroke="{c1}" stroke-width="8" stroke-linecap="round"/>',
            f'<circle cx="160" cy="136" r="15" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="160" cy="136" r="6" fill="{c2}"/>',
            f'<circle cx="352" cy="136" r="15" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="352" cy="136" r="6" fill="{c2}"/>',
        ]
        return s

    if dex == 349:  # Feebas: scrappy tattered tan/purple fish with ragged notched blue fins, lumpy spotted flanks & deadpan stare!
        s += [
            # Ragged notched dorsal, ventral & tattered caudal tail fins!
            f'<path d="M214,174 L236,112 L258,144 L282,116 L296,150 L318,128 L314,184 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M236,336 L252,390 L276,364 L298,392 L310,334 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M342,240 L422,188 L402,240 L432,262 L404,288 L424,334 L342,286 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Lumpy scrappy fish body (facing left)
            f'<path d="M98,274 C98,214 148,168 232,168 C312,168 358,208 360,262 C360,316 314,348 234,348 C156,348 100,322 98,274 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(204, 198, 44, 13, -12, 0.26),
            cel_shadow("M352,252 C354,306 308,342 232,346 C288,334 334,304 344,258 Z", 0.18),
            # Scrappy rough brown (shiny dark purple) patches & gill curve
            f'<ellipse cx="222" cy="242" rx="18" ry="13" fill="{c3}" opacity="0.72"/>',
            f'<ellipse cx="284" cy="282" rx="22" ry="15" fill="{c3}" opacity="0.72"/>',
            f'<circle cx="318" cy="238" r="12" fill="{c3}" opacity="0.68"/>',
            f'<path d="M186,214 Q202,262 186,312" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
            # Ragged pectoral side fin
            f'<path d="M194,282 L152,326 L186,318 L178,344 L224,308 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Pouty thick fish lips + iconic blank deadpan stare eye!
            f'<path d="M92,272 C82,256 106,246 122,260 C112,274 128,286 112,298 C96,298 88,286 92,272 Z" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<circle cx="152" cy="236" r="20" fill="#ffffff" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="150" cy="238" r="6" fill="{eye}"/>',
            f'<path d="M132,226 L172,226" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 350:  # Milotic: majestic serpentine sea-empress with sleek ivory coils, sweeping crimson/blue hair fins & mosaic fan tail!
        s += [
            # Iconic iridescent mosaic peacock-fan tail sweeping out top-right!
            f'<path d="M312,326 C356,310 384,264 388,216 C428,212 454,238 446,274 C458,306 436,342 396,346 C380,378 340,384 316,356 Z" '
            f'fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="412" cy="252" rx="16" ry="10" transform="rotate(-24 412 252)" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            f'<ellipse cx="422" cy="296" rx="16" ry="10" transform="rotate(8 422 296)" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            f'<ellipse cx="384" cy="336" rx="16" ry="10" transform="rotate(34 384 336)" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            # Graceful S-curved serpentine body (cream upper, patterned iridescent lower coils!)
            f'<path d="M236,164 C188,202 150,248 166,304 C182,358 264,378 326,352 C352,338 354,306 324,300 C276,294 214,316 208,284 C204,256 244,218 274,174 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Iridescent mosaic lower scale band wrapping lower serpentine coil
            f'<path d="M168,308 C184,358 264,376 326,350 C346,338 346,310 322,302 C276,298 222,316 168,308 Z" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            f'<path d="M204,318 L224,356 M246,316 L264,364 M288,312 L302,358" stroke="{c2}" stroke-width="6.5" stroke-linecap="round"/>',
            cel_highlight(202, 232, 16, 32, 22, 0.30),
            # Long sweeping crimson (shiny ocean-blue) flowing hair-fins & twin ribbon antennae!
            f'<path d="M224,132 C176,120 124,158 112,226 C136,216 158,204 176,184 C194,166 210,156 226,154 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M286,132 C336,118 378,154 386,214 C362,204 342,194 324,176 C308,162 296,154 282,152 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M242,116 C224,78 184,68 156,82 C188,88 214,102 232,126 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M270,116 C288,78 328,68 356,82 C324,88 298,102 280,126 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Delicate regal sculpted cream dragon-serpent head
            f'<path d="M214,154 C214,116 234,102 256,102 C278,102 298,116 298,154 C298,184 278,198 256,198 C234,198 214,184 214,154 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_highlight(244, 122, 14, 7, -16, 0.36),
            # Serene elegant eyes + graceful crest horn
            *fierce_eyes(234, 278, 152, w=26, h=14, iris=eye, sclera="#ffffff"),
            f'<path d="M246,178 Q256,186 266,178" fill="none" stroke="{S}" stroke-width="4" stroke-linecap="round"/>',
        ]
        return s

    if dex == 351:  # Castform: floating weather molecule cloud sprite with cute teardrop head curl, white eye-mask & twin cloud puffs!
        s += [
            # Subtle swirling weather breeze ribbons behind Castform
            f'<path d="M108,274 Q142,248 168,266 M344,266 Q370,248 404,274" fill="none" stroke="{c3}" stroke-width="6" stroke-linecap="round" opacity="0.65"/>',
            # Iconic twin plump lower cloud-molecule puffs!
            f'<path d="M168,324 C166,282 204,266 236,284 C248,292 264,292 276,284 C308,266 346,282 344,324 C342,366 302,380 274,364 C264,358 248,358 238,364 C210,380 170,366 168,324 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_shadow("M336,308 C342,346 312,374 274,362 C304,356 326,336 330,312 Z", 0.16),
            # Cute floating teardrop swirl cowlick curling cleanly on top of head!
            f'<path d="M238,144 C228,104 256,74 282,92 C298,104 286,128 272,144 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Smooth round cloud-head
            f'<path d="M166,216 C164,154 206,126 256,126 C306,126 348,154 346,216 C344,276 304,300 256,300 C208,300 168,276 166,216 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(220, 156, 30, 13, -22, 0.38),
            cel_shadow("M338,194 C344,250 308,294 256,298 C294,286 326,252 332,202 Z", 0.16),
            # Signature white figure-eight raccoon/goggle eye mask!
            f'<path d="M192,216 C192,188 234,186 256,204 C278,186 320,188 320,216 C320,244 278,246 256,228 C234,246 192,244 192,216 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Bright expressive cute eyes + sweet little smile
            *cute_eyes(222, 290, 216, r=13, iris=eye, sclera="#ffffff"),
            f'<path d="M244,254 Q256,266 268,254" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 352:  # Kecleon: quirky green chameleon with bright red (shiny blue) zig-zag belly stripe, spiral tail & big yellow-rimmed eyes!
        s += [
            # Iconic tightly coiled spiral chameleon tail curving right!
            f'<path d="M312,346 C378,354 426,312 418,254 C410,208 364,200 352,236 C344,262 370,280 386,262" '
            f'fill="none" stroke="{S}" stroke-width="26" stroke-linecap="round"/>',
            f'<path d="M312,346 C378,354 426,312 418,254 C410,208 364,200 352,236 C344,262 370,280 386,262" '
            f'fill="none" stroke="{c1}" stroke-width="13" stroke-linecap="round"/>',
            # Chameleon mitten-claw legs
            f'<path d="M196,348 L184,404 L222,404 L232,354 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M280,354 L290,404 L328,404 L316,348 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Plump pear-shaped chameleon torso
            f'<path d="M182,300 C180,242 214,218 256,218 C298,218 332,242 330,300 C328,356 296,380 256,380 C216,380 184,356 182,300 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Iconic UNCAMOUFLAGABLE bright crimson (shiny electric-blue) ZIG-ZAG belly stripe!
            f'<path d="M188,308 L212,282 L234,322 L256,282 L278,322 L300,282 L324,308" '
            f'fill="none" stroke="{S}" stroke-width="19" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M188,308 L212,282 L234,322 L256,282 L278,322 L300,282 L324,308" '
            f'fill="none" stroke="{c2}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>',
            cel_shadow("M322,272 C328,326 300,374 256,378 C292,366 314,330 316,278 Z", 0.17),
            # Cheeky chameleon arms
            f'<path d="M190,260 C144,264 134,298 164,310 C182,312 196,298 202,284 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M322,260 C368,264 378,298 348,310 C330,312 316,298 310,284 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Dorsal head crest + yellow cheek frills!
            f'<polygon points="242,130 256,82 272,130" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="184,186 154,196 174,218 196,214" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="328,186 358,196 338,218 316,214" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Wide chameleon head + huge yellow-ringed turret eyes + mischievous grin!
            f'<path d="M186,184 C184,136 218,118 256,118 C294,118 328,136 326,184 C324,224 294,240 256,240 C218,240 188,224 186,184 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(234, 140, 22, 9, -16, 0.28),
            f'<circle cx="218" cy="176" r="22" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="218" cy="176" r="13" fill="#ffffff" stroke="{S}" stroke-width="3.5"/>',
            f'<circle cx="218" cy="176" r="6" fill="{eye}"/><circle cx="215" cy="173" r="2.5" fill="#ffffff"/>',
            f'<circle cx="294" cy="176" r="22" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="294" cy="176" r="13" fill="#ffffff" stroke="{S}" stroke-width="3.5"/>',
            f'<circle cx="294" cy="176" r="6" fill="{eye}"/><circle cx="291" cy="173" r="2.5" fill="#ffffff"/>',
            f'<path d="M214,214 Q256,232 298,214" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 353:  # Shuppet: floating spooky puppet-sheet ghost with tall horn spire, jagged cloak hem & glowing bright eyes!
        s += [
            # Eerie spectral glow wisps floating near hem
            f'<ellipse cx="256" cy="382" rx="88" ry="18" fill="{c2}" opacity="0.22"/>',
            # Tall pointed puppet-spire horn rising from crown of sheet!
            f'<path d="M226,154 L256,64 L286,154 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M248,136 L256,88 L264,136 Z" fill="#ffffff" opacity="0.18"/>',
            # Flowing draped sheet-ghost cloak widening into jagged tattered bottom hem!
            f'<path d="M174,218 C176,154 212,134 256,134 C300,134 336,154 338,218 C346,274 374,324 388,368 L338,342 L316,386 L278,354 L256,396 L234,354 L196,386 L174,342 L124,368 C138,324 166,274 174,218 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Soft vertical cloak folds & inner shadow hem
            f'<path d="M206,276 Q198,324 196,374 M256,284 L256,384 M306,276 Q314,324 316,374" fill="none" stroke="{c3}" stroke-width="6" opacity="0.65" stroke-linecap="round"/>',
            cel_highlight(224, 174, 24, 11, -20, 0.24),
            cel_shadow("M332,208 C342,272 364,316 380,362 L336,338 C328,292 322,250 322,212 Z", 0.22),
            # Signature icy-blue/mint spectral brow sheen + glowing golden spooky eyes!
            f'<ellipse cx="222" cy="222" rx="22" ry="26" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            f'<ellipse cx="290" cy="222" rx="22" ry="26" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            f'<ellipse cx="222" cy="224" rx="11" ry="14" fill="{eye}"/>',
            f'<ellipse cx="290" cy="224" rx="11" ry="14" fill="{eye}"/>',
            f'<circle cx="222" cy="224" r="5" fill="{S}"/><circle cx="290" cy="224" r="5" fill="{S}"/>',
            f'<circle cx="216" cy="216" r="4" fill="#ffffff"/><circle cx="284" cy="216" r="4" fill="#ffffff"/>',
            # Subtle haunted chin-fold line
            f'<path d="M234,268 Q256,276 278,268" fill="none" stroke="{c2}" stroke-width="4.5" opacity="0.55" stroke-linecap="round"/>',
        ]
        return s

    if dex == 354:  # Banette: creepy cursed plush doll with wide golden zipper grin, 3-tasseled head tuft & glowing crimson-pink eyes!
        s += [
            # Curled shadow-plush tail curving out right
            f'<path d="M294,344 C354,348 394,314 388,274 C374,274 364,286 356,302 C340,318 318,324 294,322 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Stitched plush legs dangling slightly
            f'<path d="M214,346 L202,406 C206,414 234,414 238,404 L244,350 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M268,350 L274,404 C278,414 306,414 310,406 L298,346 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Creepy articulated 3-finger plush arms outstretched!
            f'<path d="M204,264 C156,262 124,288 122,318 L150,312 L144,334 L168,318 C184,306 196,296 208,290 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M308,264 C356,262 388,288 390,318 L362,312 L368,334 L344,318 C328,306 316,296 304,290 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Narrow stitched puppet torso with golden chest zipper pull!
            f'<path d="M206,256 C202,306 212,354 256,358 C300,354 310,306 306,256 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<line x1="256" y1="264" x2="256" y2="348" stroke="{S}" stroke-width="5" stroke-dasharray="6 6"/>',
            f'<ellipse cx="256" cy="306" rx="10" ry="15" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            cel_shadow("M300,268 C306,314 294,350 256,356 C282,344 294,312 294,272 Z", 0.22),
            # Iconic 3-tasseled jagged plush crest sweeping back from top of head!
            f'<path d="M226,126 C214,82 174,78 164,106 C188,108 206,120 218,138 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M242,118 C248,72 284,64 296,94 C280,100 272,112 268,124 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M286,126 C312,86 350,94 348,124 C328,124 310,132 296,144 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Wide menacing puppet head with iconic GOLDEN ZIPPER GRIN!
            f'<path d="M174,186 C172,134 210,114 256,114 C302,114 340,134 338,186 C336,238 302,262 256,262 C210,262 176,238 174,186 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_highlight(224, 140, 26, 10, -18, 0.24),
            # Wide eerie golden zipper mouth with interlocking teeth + zipper tab!
            f'<path d="M188,214 Q256,246 324,214 Q314,248 256,254 Q198,248 188,214 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M208,224 L208,242 M226,230 L226,250 M246,234 L246,254 M266,234 L266,254 M286,230 L286,250 M304,224 L304,242" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
            f'<circle cx="328" cy="214" r="9" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            # Menacing glowing crimson-pink slanted eyes!
            *fierce_eyes(220, 292, 180, w=38, h=24, iris=c3, sclera=eye),
        ]
        return s

    if dex == 355:  # Duskull: grim-reaper skull ghost with bone-white skull mask, jagged cloak, shoulder bones & single glowing red eye!
        s += [
            # Twin floating bone-like shoulder wings behind cloak!
            f'<path d="M168,224 C122,202 86,214 96,244 C112,260 144,264 174,256 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M344,224 C390,202 426,214 416,244 C400,260 368,264 338,256 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Jagged floating grim-reaper cloak (jet-black / shiny crimson)
            f'<path d="M174,234 C166,158 206,120 256,120 C306,120 346,158 338,234 C346,294 364,344 368,382 L318,354 L288,396 L256,364 L224,396 L194,354 L144,382 C148,344 166,294 174,234 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M214,296 L210,368 M256,302 L256,362 M298,296 L302,368" stroke="#ffffff" stroke-width="4" opacity="0.16" stroke-linecap="round"/>',
            cel_shadow("M332,224 C342,288 358,334 362,374 L318,350 C324,306 324,266 324,228 Z", 0.22),
            # Iconic stark BONE-WHITE SKULL MASK!
            f'<path d="M188,184 C188,128 218,108 256,108 C294,108 324,128 324,184 C324,218 308,236 292,246 L290,278 L272,268 L256,282 L240,268 L222,278 L220,246 C204,236 188,218 188,184 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(232, 134, 24, 10, -18, 0.42),
            # Deep hollow eye sockets bridging across skull + nasal notch
            f'<path d="M202,196 C200,164 238,162 248,188 L264,188 C274,162 312,164 310,196 C308,224 274,226 262,208 L250,208 C238,226 204,224 202,196 Z" '
            f'fill="#0f172a" stroke="{S}" stroke-width="5"/>',
            f'<polygon points="248,226 264,226 256,244" fill="#0f172a"/>',
            # Single glowing wandering red/gold spectral cyclops orb peering from left socket!
            f'<circle cx="232" cy="196" r="14" fill="{c3}" opacity="0.55"/>',
            f'<circle cx="232" cy="196" r="9" fill="{eye}"/>',
            f'<circle cx="229" cy="192" r="3.5" fill="#ffffff"/>',
        ]
        return s

    if dex == 356:  # Dusclops: hulking cyclops mummy wrapped in gray/crimson bandages with floating streamers & single blazing eye!
        s += [
            # Floating spectral bandage tail-streamers trailing behind shoulders
            f'<path d="M168,182 C112,158 76,188 86,230 C106,222 128,216 158,220 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M344,182 C400,158 436,188 426,230 C406,222 384,216 354,220 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Sturdy bandaged mummy stump legs
            f'<path d="M184,352 L172,412 L226,412 L236,358 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M276,358 L286,412 L340,412 L328,352 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Hulking barrel-chested mummy torso wrapped in criss-cross bandage strips!
            f'<path d="M156,262 C154,174 196,138 256,138 C316,138 358,174 356,262 C354,344 316,374 256,374 C196,374 158,344 156,262 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Layered horizontal & diagonal cloth bandage wraps across torso
            f'<path d="M164,254 Q256,278 348,254 M164,296 Q256,318 348,296 M174,334 Q256,354 338,334" fill="none" stroke="{c2}" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M164,254 Q256,278 348,254 M164,296 Q256,318 348,296 M174,334 Q256,354 338,334" fill="none" stroke="{S}" stroke-width="4" opacity="0.5" stroke-linecap="round"/>',
            f'<path d="M196,248 L316,342 M316,248 L196,342" stroke="{c2}" stroke-width="10" opacity="0.72" stroke-linecap="round"/>',
            cel_shadow("M346,232 C356,306 320,366 256,372 C302,358 334,316 338,242 Z", 0.22),
            # Iconic GIGANTIC grasping mummy hands raised menacingly in front!
            f'<path d="M166,266 C116,258 84,284 86,324 C98,344 128,348 152,332 L176,316 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M104,296 L128,314 M96,314 L124,328" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
            f'<path d="M346,266 C396,258 428,284 426,324 C414,344 384,348 360,332 L336,316 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M408,296 L384,314 M416,314 L388,328" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
            # Bandage crest crown & hooded cyclops face cavity!
            f'<polygon points="222,146 210,104 244,130 256,92 268,130 302,104 290,146" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M192,196 C192,162 222,152 256,152 C290,152 320,162 320,196 C320,228 290,238 256,238 C222,238 192,228 192,196 Z" '
            f'fill="#0f172a" stroke="{S}" stroke-width="7"/>',
            # Single blazing crimson/golden cyclops eye!
            f'<circle cx="256" cy="196" r="24" fill="{c3}" opacity="0.52"/>',
            f'<circle cx="256" cy="196" r="15" fill="{eye}" stroke="{S}" stroke-width="3.5"/>',
            f'<circle cx="256" cy="196" r="6" fill="#ffffff"/>',
        ]
        return s
