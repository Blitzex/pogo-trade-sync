"""
High-craft v4.3 cel-shaded SVG upgrades for Johto A Pokémon (#152–#200,
skipping #172 Pichu [already passing] and #194 Wooper [in v43_priority.py]):

  #152 Chikorita, #153 Bayleef, #154 Meganium, #155 Cyndaquil, #156 Quilava,
  #157 Typhlosion, #158 Totodile, #159 Croconaw, #160 Feraligatr, #161 Sentret,
  #162 Furret, #163 Hoothoot, #164 Noctowl, #165 Ledyba, #166 Ledian,
  #167 Spinarak, #168 Ariados, #169 Crobat, #170 Chinchou, #171 Lanturn,
  #173 Cleffa, #174 Igglybuff, #175 Togepi, #176 Togetic, #177 Natu,
  #178 Xatu, #179 Mareep, #180 Flaaffy, #181 Ampharos, #182 Bellossom,
  #183 Marill, #184 Azumarill, #185 Sudowoodo, #186 Politoed, #187 Hoppip,
  #188 Skiploom, #189 Jumpluff, #190 Aipom, #191 Sunkern, #192 Sunflora,
  #193 Yanma, #195 Quagsire, #196 Espeon, #197 Umbreon, #198 Murkrow,
  #199 Slowking, #200 Misdreavus.

Every species satisfies SVG_QUALITY_RULES.md: >= 14 anatomical primitives,
>= 4 curved paths/polygons, cel-shading shadows + specular highlights,
expressive species-accurate eyes, and verified authentic Normal & Shiny palettes.
"""
from __future__ import annotations

from typing import Dict, List
from v4_batches.svg_primitives import OUTLINE, cel_highlight, cel_shadow, cute_eyes, fierce_eyes, dot_eyes

# Verified authentic Normal ("np") and Shiny ("sp") 5-tuples: (bg, c1, c2, c3, eye)
V43_PALETTE_OVERRIDES_JOHTO_A: Dict[int, dict] = {
    152: {"curated": True, "np": ("#1c3820","#a8e070","#2e9e44","#166534","#dc2626"), "sp": ("#3a2e16","#f5d76e","#d96b27","#9a3412","#dc2626")},
    153: {"curated": True, "np": ("#27381b","#f4e076","#2ea44f","#15803d","#dc2626"), "sp": ("#3b2a15","#e8a848","#d95d24","#9a3412","#dc2626")},
    154: {"curated": True, "np": ("#1d3820","#7ec850","#f06292","#facc15","#d97706"), "sp": ("#383016","#c8b544","#ef5350","#fde047","#b45309")},
    155: {"curated": True, "np": ("#1b2d3b","#215a6d","#fef0c7","#f97316","#fde047"), "sp": ("#38221a","#9c4a32","#fef0c7","#f97316","#fde047")},
    156: {"curated": True, "np": ("#1a2c3b","#245670","#fdecc8","#f97316","#dc2626"), "sp": ("#3a201a","#a63e2e","#fdecc8","#fb923c","#dc2626")},
    157: {"curated": True, "np": ("#182738","#1f4868","#fdecc8","#f97316","#dc2626"), "sp": ("#381e1a","#8c362c","#fdecc8","#fb923c","#dc2626")},
    158: {"curated": True, "np": ("#142f42","#38bdf8","#fef08a","#ef4444","#dc2626"), "sp": ("#143834","#2dd4bf","#fef08a","#2563eb","#dc2626")},
    159: {"curated": True, "np": ("#152c42","#0ea5e9","#fef08a","#ef4444","#dc2626"), "sp": ("#143834","#14b8a6","#fef08a","#2563eb","#dc2626")},
    160: {"curated": True, "np": ("#142542","#2563eb","#fde68a","#dc2626","#ef4444"), "sp": ("#133634","#0d9488","#fef08a","#3b82f6","#ef4444")},
    161: {"curated": True, "np": ("#36281b","#b87c4b","#fef3c7","#5c3317","#1e293b"), "sp": ("#3a3115","#eab308","#fefce8","#b45309","#1e293b")},
    162: {"curated": True, "np": ("#382b1d","#fdecc8","#b57642","#6b3e1f","#1e293b"), "sp": ("#3d2234","#fce7f3","#f472b6","#db2777","#1e293b")},
    163: {"curated": True, "np": ("#35261a","#a86a3d","#f3dfb8","#1e293b","#dc2626"), "sp": ("#3a3014","#e5b832","#fef9c3","#78350f","#dc2626")},
    164: {"curated": True, "np": ("#342519","#9e6136","#f3dfb8","#452310","#dc2626"), "sp": ("#3a3014","#e8ba30","#fef9c3","#854d0e","#dc2626")},
    165: {"curated": True, "np": ("#3d2118","#ea580c","#fef3c7","#1e293b","#facc15"), "sp": ("#3b2b14","#f59e0b","#fef9c3","#1e293b","#fde047")},
    166: {"curated": True, "np": ("#3d1c1c","#dc2626","#fef3c7","#1e293b","#facc15"), "sp": ("#3d2614","#f97316","#fef3c7","#1e293b","#fde047")},
    167: {"curated": True, "np": ("#1d3820","#4ade80","#facc15","#1e293b","#dc2626"), "sp": ("#152f42","#38bdf8","#f472b6","#1e293b","#dc2626")},
    168: {"curated": True, "np": ("#3d1d1c","#ef4444","#facc15","#6d28d9","#f8fafc"), "sp": ("#2e1c3d","#a855f7","#f472b6","#0ea5e9","#f8fafc")},
    169: {"curated": True, "np": ("#2a193d","#7e22ce","#38bdf8","#facc15","#dc2626"), "sp": ("#3d1e34","#ec4899","#4ade80","#facc15","#dc2626")},
    170: {"curated": True, "np": ("#152845","#2563eb","#facc15","#fef08a","#1d4ed8"), "sp": ("#143045","#0284c7","#4ade80","#bbf7d0","#0369a1")},
    171: {"curated": True, "np": ("#152a45","#2563eb","#fef08a","#facc15","#dc2626"), "sp": ("#231f45","#6366f1","#fef08a","#facc15","#dc2626")},
    173: {"curated": True, "np": ("#3d2434","#f9a8d4","#78350f","#f472b6","#1e293b"), "sp": ("#243828","#fbcfe8","#22c55e","#f472b6","#1e293b")},
    174: {"curated": True, "np": ("#3d2434","#f9a8d4","#f472b6","#fce7f3","#dc2626"), "sp": ("#34223d","#e8b4f8","#c084fc","#f5d0fe","#ef4444")},
    175: {"curated": True, "np": ("#383124","#f8fafc","#fef3c7","#dc2626","#2563eb"), "sp": ("#382c20","#fef9c3","#fed7aa","#2563eb","#dc2626")},
    176: {"curated": True, "np": ("#2c303a","#f8fafc","#dc2626","#2563eb","#1e293b"), "sp": ("#363022","#fef3c7","#2563eb","#dc2626","#1e293b")},
    177: {"curated": True, "np": ("#1b3822","#22c55e","#dc2626","#facc15","#1e293b"), "sp": ("#26381c","#84cc16","#f97316","#fde047","#1e293b")},
    178: {"curated": True, "np": ("#1b3822","#22c55e","#facc15","#dc2626","#f8fafc"), "sp": ("#26381c","#84cc16","#fb923c","#f97316","#f8fafc")},
    179: {"curated": True, "np": ("#38311b","#fef3c7","#2563eb","#f97316","#1e293b"), "sp": ("#3d2234","#f472b6","#3b82f6","#f59e0b","#1e293b")},
    180: {"curated": True, "np": ("#3d2434","#f472b6","#f8fafc","#38bdf8","#1e293b"), "sp": ("#3d2638","#fbcfe8","#f8fafc","#4ade80","#1e293b")},
    181: {"curated": True, "np": ("#3a3114","#facc15","#1e293b","#dc2626","#f8fafc"), "sp": ("#381e3b","#e879f9","#1e293b","#38bdf8","#f8fafc")},
    182: {"curated": True, "np": ("#1d3822","#4ade80","#dc2626","#facc15","#16a34a"), "sp": ("#2c1d3d","#a855f7","#ec4899","#facc15","#22c55e")},
    183: {"curated": True, "np": ("#152a45","#3b82f6","#f8fafc","#f472b6","#1e293b"), "sp": ("#1c3822","#22c55e","#f8fafc","#f472b6","#1e293b")},
    184: {"curated": True, "np": ("#152945","#2563eb","#f8fafc","#f472b6","#1e293b"), "sp": ("#3a3114","#facc15","#f8fafc","#f472b6","#1e293b")},
    185: {"curated": True, "np": ("#332619","#9a5b32","#22c55e","#facc15","#1e293b"), "sp": ("#383016","#ca8a04","#dc2626","#fde047","#1e293b")},
    186: {"curated": True, "np": ("#1c3a22","#4ade80","#fef08a","#f472b6","#facc15"), "sp": ("#152f42","#38bdf8","#f9a8d4","#facc15","#f472b6")},
    187: {"curated": True, "np": ("#3d2030","#f472b6","#22c55e","#facc15","#ec4899"), "sp": ("#1d3822","#4ade80","#16a34a","#facc15","#86efac")},
    188: {"curated": True, "np": ("#1d3a20","#4ade80","#facc15","#fef9c3","#dc2626"), "sp": ("#3d2032","#f472b6","#fef08a","#facc15","#dc2626")},
    189: {"curated": True, "np": ("#172a45","#3b82f6","#fef3c7","#22c55e","#dc2626"), "sp": ("#3d2034","#f472b6","#fef3c7","#4ade80","#dc2626")},
    190: {"curated": True, "np": ("#2b1d3d","#9333ea","#fde68a","#c084fc","#1e293b"), "sp": ("#3d2034","#ec4899","#fde68a","#f9a8d4","#1e293b")},
    191: {"curated": True, "np": ("#383116","#facc15","#78350f","#22c55e","#1e293b"), "sp": ("#3a2b14","#f59e0b","#9a3412","#4ade80","#1e293b")},
    192: {"curated": True, "np": ("#383214","#facc15","#4ade80","#16a34a","#d97706"), "sp": ("#3a2914","#f59e0b","#84cc16","#15803d","#b45309")},
    193: {"curated": True, "np": ("#3d1d1c","#ef4444","#4ade80","#bae6fd","#f8fafc"), "sp": ("#152f42","#0ea5e9","#4ade80","#e0f2fe","#f8fafc")},
    195: {"curated": True, "np": ("#152f42","#38bdf8","#1d4ed8","#7dd3fc","#0f172a"), "sp": ("#35203d","#e879f9","#7e22ce","#f5d0fe","#0f172a")},
    196: {"curated": True, "np": ("#33203d","#c084fc","#f3e8ff","#dc2626","#6b21a8"), "sp": ("#1d3a20","#4ade80","#dcfce7","#dc2626","#15803d")},
    197: {"curated": True, "np": ("#2c334d","#263044","#facc15","#475569","#ef4444"), "sp": ("#1e3654","#263044","#38bdf8","#475569","#facc15")},
    198: {"curated": True, "np": ("#2b3652","#29354d","#facc15","#475569","#dc2626"), "sp": ("#38224a","#7e22ce","#facc15","#a855f7","#ec4899")},
    199: {"curated": True, "np": ("#3b2232","#f472b6","#cbd5e1","#dc2626","#fef3c7"), "sp": ("#2c1f40","#c084fc","#cbd5e1","#3b82f6","#fef3c7")},
    200: {"curated": True, "np": ("#1b2a3b","#1e586e","#ec4899","#dc2626","#facc15"), "sp": ("#2a381b","#84a942","#facc15","#f97316","#fde047")},
}


def build_v43_johto_a_body(dex: int, c1: str, c2: str, c3: str, eye: str) -> List[str] | None:
    S = OUTLINE
    s: List[str] = []

    if dex == 152:  # Chikorita: pear-shaped sprout dino + giant sweeping emerald head leaf + necklace of leaf buds
        s += [
            # Tapered stubby tail behind right hip
            f'<path d="M326,330 C364,334 386,312 378,292 C360,296 340,304 322,308 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Back hind legs
            f'<path d="M188,348 C178,382 184,404 206,404 C226,404 232,384 226,356 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M292,350 C286,384 294,404 316,404 C336,404 340,382 328,348 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Iconic oversized sweeping head leaf curving gracefully right
            f'<path d="M244,142 C252,70 356,58 408,118 C394,154 338,164 274,154 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M256,144 Q324,104 394,120" fill="none" stroke="{c3}" stroke-width="5.5" stroke-linecap="round"/>',
            f'<path d="M312,122 L330,104 M346,118 L362,102" fill="none" stroke="{c3}" stroke-width="4" stroke-linecap="round"/>',
            cel_highlight(322, 98, 28, 10, -14, 0.28),
            # Smooth pear-shaped continuous head-and-body silhouette
            f'<path d="M256,136 C206,136 178,176 184,228 C166,262 158,312 174,352 C194,384 318,384 338,352 C354,312 346,262 328,228 C334,176 306,136 256,136 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_shadow("M328,228 C346,272 344,332 314,364 C288,378 240,380 212,372 C276,368 318,332 322,256 Z", 0.18),
            cel_highlight(222, 168, 26, 12, -24, 0.30),
            # Front legs + single cute white toenails
            f'<path d="M212,344 C206,378 210,408 232,408 C252,408 256,382 252,352 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M262,352 C258,382 262,408 282,408 C304,408 308,378 302,344 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="224,406 232,394 240,406" fill="#f8fafc" stroke="{S}" stroke-width="3.5" stroke-linejoin="round"/>',
            f'<polygon points="274,406 282,394 290,406" fill="#f8fafc" stroke="{S}" stroke-width="3.5" stroke-linejoin="round"/>',
            # Necklace ring of plump teardrop green leaf buds around neck!
            f'<ellipse cx="192" cy="248" rx="13" ry="18" transform="rotate(-24 192 248)" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="222" cy="264" rx="13" ry="18" transform="rotate(-10 222 264)" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="256" cy="270" rx="13" ry="18" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="290" cy="264" rx="13" ry="18" transform="rotate(10 290 264)" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="320" cy="248" rx="13" ry="18" transform="rotate(24 320 248)" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            # Big expressive crimson anime eyes + sweet smile
            *cute_eyes(222, 290, 194, r=14.5, iris=eye, sclera="#ffffff"),
            f'<path d="M240,224 Q256,236 272,224" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 153:  # Bayleef: graceful long-necked sauropod + notched scythe head leaf + curled rolled-leaf collar
        s += [
            # Curving sauropod tail
            f'<path d="M330,336 C376,342 414,316 420,278 C394,292 364,304 334,306 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Back legs
            f'<path d="M180,342 L172,406 C172,414 208,414 212,404 L220,348 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M296,342 L292,406 C292,414 328,414 332,404 L336,346 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Iconic notched scythe-blade head leaf
            f'<path d="M244,126 C262,62 356,56 402,112 L374,118 L392,136 C344,148 286,148 244,126 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M254,126 Q318,92 384,112" fill="none" stroke="{c3}" stroke-width="5" stroke-linecap="round"/>',
            # Sauropod torso + arched neck + sculpted head
            f'<path d="M196,260 C162,276 154,324 176,356 C206,384 316,384 344,350 C360,318 346,272 310,256 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_shadow("M334,274 C354,314 342,356 296,374 C264,380 222,380 198,370 C272,366 322,336 326,278 Z", 0.18),
            f'<path d="M214,258 L216,174 C216,134 242,114 268,116 C302,118 320,144 316,178 C312,196 296,204 282,206 L288,260 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(244, 138, 22, 10, -20, 0.30),
            # Front sturdy legs + white toenails
            f'<path d="M212,340 L208,408 C208,416 244,416 246,406 L248,348 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M266,348 L266,408 C266,416 302,416 304,406 L300,340 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="218,412 226,398 234,412" fill="#f8fafc" stroke="{S}" stroke-width="3.5"/>',
            f'<polygon points="276,412 284,398 292,412" fill="#f8fafc" stroke="{S}" stroke-width="3.5"/>',
            # Signature collar of rolled-up tubular green leaves around neck!
            f'<path d="M188,236 C172,222 186,202 204,218 L212,248 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<path d="M208,246 C198,274 218,284 232,262 L228,236 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<path d="M242,244 C240,278 264,282 270,256 L262,238 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<path d="M276,242 C282,274 304,274 302,248 L292,232 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<path d="M304,234 C324,226 330,248 310,254 L296,242 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<circle cx="216" cy="264" r="5" fill="{c3}"/><circle cx="256" cy="266" r="5" fill="{c3}"/><circle cx="290" cy="258" r="5" fill="{c3}"/>',
            # Determined red eyes + confident smile
            *fierce_eyes(242, 294, 162, w=26, h=17, iris=eye, sclera="#ffffff"),
            f'<path d="M250,188 Q274,198 298,186" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 154:  # Meganium: majestic floral sauropod + lush 6-petal hibiscus collar + twin yellow stamen antennae
        s += [
            # Long graceful tail curving up behind
            f'<path d="M332,338 C384,344 426,312 434,264 C408,284 374,302 332,308 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Back sturdy legs
            f'<path d="M172,340 L166,408 C166,416 206,416 210,406 L216,348 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M298,340 L294,408 C294,416 334,416 338,406 L342,346 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Plump sauropod body
            f'<path d="M188,266 C156,286 150,332 178,362 C210,388 312,388 342,358 C362,326 350,282 316,264 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_shadow("M334,282 C356,318 344,358 296,376 C258,384 218,382 194,372 C270,368 322,338 326,284 Z", 0.18),
            # Front legs + white toenails
            f'<path d="M208,342 L204,410 C204,418 244,418 246,408 L248,348 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M266,348 L266,410 C266,418 306,418 308,408 L304,342 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="214,414 222,402 230,414" fill="#f8fafc" stroke="{S}" stroke-width="3"/><polygon points="230,414 238,402 244,414" fill="#f8fafc" stroke="{S}" stroke-width="3"/>',
            f'<polygon points="272,414 280,402 288,414" fill="#f8fafc" stroke="{S}" stroke-width="3"/><polygon points="288,414 296,402 302,414" fill="#f8fafc" stroke="{S}" stroke-width="3"/>',
            # Iconic giant 6-petal hibiscus flower collar fanning around the neck!
            f'<path d="M196,240 C138,204 114,254 156,282 C136,314 186,336 226,304 C244,330 278,330 294,302 C336,332 384,308 362,276 C400,248 372,198 316,238 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M178,266 L216,262 M334,266 L296,262 M212,294 L234,272 M300,294 L278,272" stroke="{S}" stroke-width="4" opacity="0.35" stroke-linecap="round"/>',
            # Sunny yellow wavy inner flower rim
            f'<ellipse cx="256" cy="258" rx="64" ry="30" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            # Graceful long green neck & gentle dinosaur head
            f'<path d="M222,256 L220,170 C218,128 244,104 272,108 C302,112 318,138 312,168 C306,184 292,194 282,198 L286,256 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(246, 132, 22, 10, -22, 0.28),
            # Twin curling yellow stamen antennae with fuzzy pollen tips!
            f'<path d="M236,120 C216,80 182,76 168,94" fill="none" stroke="{c3}" stroke-width="8" stroke-linecap="round"/>',
            f'<path d="M276,118 C298,78 332,76 346,96" fill="none" stroke="{c3}" stroke-width="8" stroke-linecap="round"/>',
            f'<ellipse cx="164" cy="96" rx="14" ry="10" transform="rotate(-24 164 96)" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="350" cy="98" rx="14" ry="10" transform="rotate(24 350 98)" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            # Gentle amber almond eyes + serene smile
            *cute_eyes(242, 290, 152, r=12.5, iris=eye, sclera="#fef9c3"),
            f'<path d="M250,178 Q272,190 294,178" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 155:  # Cyndaquil: hunched fire echidna + long cream snout + closed ^ ^ eyes + erupting back flame plume
        s += [
            # Dramatic multi-layered flame plume erupting from the back!
            f'<path d="M238,208 C220,136 268,94 284,148 C308,82 368,96 348,168 C396,128 432,174 378,224 C412,232 406,274 360,282 Z" '
            f'fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M258,214 C252,164 282,142 292,174 C314,132 346,144 334,192 C368,172 386,202 352,236 Z" '
            f'fill="{eye}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            # Back hind foot
            f'<ellipse cx="310" cy="382" rx="34" ry="20" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            # Rounded dark-teal (shiny: chestnut) dorsal shell
            f'<path d="M168,262 C178,192 252,174 316,204 C364,228 378,298 344,352 C308,386 218,386 184,352 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_shadow("M346,236 C374,284 364,344 314,370 C338,342 350,294 336,242 Z", 0.20),
            # Cream lower belly + long iconic pointed echidna snout!
            f'<path d="M204,220 C166,222 106,248 92,272 C104,294 148,296 176,294 C166,334 186,374 246,382 C298,386 336,364 334,324 C324,274 268,218 204,220 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(198, 250, 26, 12, -20, 0.30),
            # 4 flame-vent spots along back seam
            f'<circle cx="272" cy="216" r="8" fill="{c3}" stroke="{S}" stroke-width="3.5"/>',
            f'<circle cx="308" cy="232" r="8" fill="{c3}" stroke="{S}" stroke-width="3.5"/>',
            f'<circle cx="332" cy="264" r="8" fill="{c3}" stroke="{S}" stroke-width="3.5"/>',
            # Cute front paws & front hind foot
            f'<ellipse cx="186" cy="356" rx="22" ry="16" transform="rotate(-18 186 356)" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="242" cy="368" rx="22" ry="16" transform="rotate(12 242 368)" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="294" cy="388" rx="34" ry="18" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            # Iconic happy closed curved eyes (`^ ^` squint!) + cute little smile
            f'<path d="M168,258 Q182,240 198,256" fill="none" stroke="{S}" stroke-width="7.5" stroke-linecap="round"/>',
            f'<path d="M214,262 Q228,244 244,260" fill="none" stroke="{S}" stroke-width="7.5" stroke-linecap="round"/>',
            f'<path d="M114,282 Q138,292 158,284" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
            # Snout tip highlight
            f'<circle cx="106" cy="268" r="5" fill="#ffffff" opacity="0.55"/>',
        ]
        return s

    if dex == 156:  # Quilava: agile crouched fire stoat + blazing forehead crest flame + rear rump flame plume
        s += [
            # Rear blazing rump flame plume
            f'<path d="M312,262 C336,192 406,184 396,246 C434,226 446,274 398,308 C422,324 396,356 350,342 Z" '
            f'fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M326,274 C346,226 386,226 380,266 C406,256 410,288 372,310 Z" fill="#fde047" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            # Sweeping forehead fire crest streaming up & back!
            f'<path d="M214,158 C196,94 268,62 276,122 C308,74 358,92 324,152 C356,136 362,174 310,188 Z" '
            f'fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M232,158 C226,118 262,102 268,136 C292,108 320,120 298,158 Z" fill="#fde047" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            # Back legs
            f'<path d="M298,334 C312,374 328,396 356,396 C366,386 352,358 340,328 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Sleek arched dark-teal (shiny: mahogany) dorsal body
            f'<path d="M134,218 C154,164 218,144 268,168 C312,190 354,234 360,298 C362,344 322,368 268,366 C206,364 156,316 134,218 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_shadow("M336,246 C362,288 356,342 308,362 C334,334 342,290 326,248 Z", 0.20),
            # Pointed swept-back ear
            f'<path d="M226,162 L262,130 L264,174 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M236,162 L256,144 L256,168 Z" fill="{c2}" stroke="{S}" stroke-width="3.5"/>',
            # Cream sleek face, throat & lower belly
            f'<path d="M112,216 C128,236 164,244 196,246 C188,294 214,354 282,364 C324,366 346,346 346,320 C318,324 270,308 242,258 C226,226 190,192 146,192 C126,192 114,202 112,216 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_highlight(174, 212, 22, 10, -18, 0.28),
            # Agile front paw & hind paw
            f'<path d="M168,318 L142,390 C142,400 174,402 182,388 L206,326 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M254,344 L242,404 C242,412 276,412 282,398 L292,346 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Fierce crimson eyes + sleek smirk
            *fierce_eyes(166, 214, 206, w=28, h=15, iris=eye, sclera="#ffffff"),
            f'<path d="M126,226 Q152,236 178,228" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 157:  # Typhlosion: massive upright volcano badger + roaring spiky neck-fire ruff + fanged jaws
        s += [
            # Giant explosive spiky volcanic flame collar erupting all around neck & shoulders!
            f'<path d="M174,234 L112,174 L164,174 L128,108 L194,142 L206,72 L248,124 L278,66 L296,126 L354,84 L344,152 L404,126 L362,188 L412,208 L346,246 Z" '
            f'fill="{c3}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M194,224 L154,174 L190,174 L172,130 L216,154 L232,108 L256,144 L280,106 L292,150 L334,128 L322,172 L364,174 L326,224 Z" '
            f'fill="#fde047" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            # Muscular dark-teal (shiny: burgundy) back & shoulders
            f'<path d="M176,220 C142,262 140,342 178,386 C214,412 298,412 334,386 C372,342 370,262 336,220 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_shadow("M342,248 C368,302 358,366 308,396 C336,364 348,308 334,254 Z", 0.22),
            # Broad cream chest & belly
            f'<path d="M192,238 C176,288 182,366 218,394 C244,404 268,404 294,394 C330,366 336,288 320,238 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Raised muscular clawed arms
            f'<path d="M174,254 C132,264 106,294 114,326 C126,342 162,332 184,306 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M338,254 C380,264 406,294 398,326 C386,342 350,332 328,306 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="114,322 100,336 120,336" fill="#f8fafc" stroke="{S}" stroke-width="3.5"/><polygon points="398,322 412,336 392,336" fill="#f8fafc" stroke="{S}" stroke-width="3.5"/>',
            # Sturdy feet with white claws
            f'<ellipse cx="204" cy="402" rx="40" ry="20" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="308" cy="402" rx="40" ry="20" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="178,412 186,396 194,412" fill="#f8fafc" stroke="{S}" stroke-width="3.5"/><polygon points="318,412 326,396 334,412" fill="#f8fafc" stroke="{S}" stroke-width="3.5"/>',
            # Sculpted fierce badger head & ears
            f'<polygon points="204,158 192,126 226,144" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="308,158 320,126 286,144" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M196,192 C194,148 224,132 256,132 C288,132 318,148 316,192 C314,228 288,246 256,246 C224,246 198,228 196,192 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Cream lower jaw & roaring fanged mouth
            f'<path d="M204,202 C210,236 232,248 256,248 C280,248 302,236 308,202 C284,212 228,212 204,202 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M220,206 Q256,236 292,206 Q256,216 220,206 Z" fill="#991b1b" stroke="{S}" stroke-width="4.5"/>',
            f'<polygon points="228,208 234,222 240,210" fill="#f8fafc" stroke="{S}" stroke-width="2.5"/><polygon points="284,208 278,222 272,210" fill="#f8fafc" stroke="{S}" stroke-width="2.5"/>',
            cel_highlight(236, 154, 22, 9, -18, 0.25),
            *fierce_eyes(228, 284, 182, w=30, h=17, iris=eye, sclera="#ffffff"),
        ]
        return s

    if dex == 158:  # Totodile: energetic wide-jawed chibi gator + spiky red/blue dorsal crests + yellow V-chest
        s += [
            # Thick spiky gator tail sweeping right
            f'<path d="M316,324 C368,328 408,302 414,264 C386,282 356,294 316,292 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="354,288 370,254 384,282" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Tall dorsal red (shiny: blue) crest spikes on back of head
            f'<polygon points="204,132 184,84 234,114" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="244,120 256,68 282,116" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="292,130 326,90 320,148" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Sturdy gator body
            f'<ellipse cx="256" cy="318" rx="78" ry="74" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_shadow("M326,286 C340,328 320,378 264,390 C298,376 322,338 318,290 Z", 0.18),
            # Iconic yellow V-shaped chest band!
            f'<path d="M186,286 L256,326 L326,286 L324,322 L256,360 L188,322 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Energetic raised arms & stomping feet with claws
            f'<path d="M184,284 C144,274 126,298 144,324 C160,334 182,324 192,310 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M328,284 C368,274 386,298 368,324 C352,334 330,324 320,310 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="204" cy="396" rx="38" ry="20" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="308" cy="396" rx="38" ry="20" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="178,404 186,390 194,404" fill="#f8fafc" stroke="{S}" stroke-width="3"/><polygon points="318,404 326,390 334,404" fill="#f8fafc" stroke="{S}" stroke-width="3"/>',
            # Wide cheerful gator head + giant protruding chompy snout!
            f'<path d="M174,186 C174,132 214,112 256,112 C298,112 338,132 338,186 C356,204 354,244 316,258 C278,270 234,270 196,258 C158,244 156,204 174,186 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(228, 138, 28, 12, -16, 0.30),
            # Dark eye-mask patches + big eager red eyes
            f'<ellipse cx="216" cy="176" rx="26" ry="22" fill="{S}" opacity="0.72"/>',
            f'<ellipse cx="296" cy="176" rx="26" ry="22" fill="{S}" opacity="0.72"/>',
            *cute_eyes(216, 296, 176, r=14, iris=eye, sclera="#ffffff"),
            # Iconic big jagged toothy gator grin!
            f'<path d="M176,220 Q256,252 336,220" fill="none" stroke="{S}" stroke-width="7" stroke-linecap="round"/>',
            f'<polygon points="196,226 206,246 218,232" fill="#f8fafc" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            f'<polygon points="244,238 256,256 268,238" fill="#f8fafc" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            f'<polygon points="316,226 306,246 294,232" fill="#f8fafc" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 159:  # Croconaw: chunky bipedal gator wearing spotted yellow caveman toga + big head fin + protruding fangs
        s += [
            # Heavy tail with twin dorsal crests
            f'<path d="M326,336 C382,340 422,306 426,262 C396,284 364,296 326,296 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="360,292 376,256 392,286" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Large swept-back red (shiny: blue) caveman-crest head fin!
            f'<path d="M222,126 C214,68 278,56 302,114 L322,86 L332,148 L216,144 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Chunky gator torso
            f'<path d="M174,234 C146,276 146,350 184,386 C220,408 292,408 328,386 C366,350 366,276 338,234 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_shadow("M338,266 C364,312 354,368 304,394 C332,366 344,316 330,270 Z", 0.20),
            # Signature jagged yellow caveman-toga pelt across belly with dark spots!
            f'<path d="M172,272 L206,258 L236,276 L268,256 L300,276 L340,268 L346,358 L312,382 L280,362 L256,386 L228,362 L196,382 L166,356 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<ellipse cx="212" cy="306" rx="14" ry="10" fill="{S}" opacity="0.72"/>',
            f'<ellipse cx="298" cy="300" rx="15" ry="11" fill="{S}" opacity="0.72"/>',
            f'<ellipse cx="256" cy="342" rx="16" ry="11" fill="{S}" opacity="0.72"/>',
            # Muscular arms & clawed hands
            f'<path d="M174,264 C130,264 108,294 122,326 C138,338 168,326 184,304 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M338,264 C382,264 404,294 390,326 C374,338 344,326 328,304 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Sturdy clawed feet
            f'<ellipse cx="204" cy="402" rx="40" ry="20" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="308" cy="402" rx="40" ry="20" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="178,412 186,396 194,412" fill="#f8fafc" stroke="{S}" stroke-width="3.5"/><polygon points="318,412 326,396 334,412" fill="#f8fafc" stroke="{S}" stroke-width="3.5"/>',
            # Heavy sloped gator head + massive lower jaw with protruding fangs!
            f'<path d="M176,184 C178,128 218,112 256,112 C294,112 334,128 336,184 C354,206 348,248 310,258 C276,268 236,268 202,258 C164,248 158,206 176,184 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(232, 138, 26, 11, -18, 0.28),
            *fierce_eyes(220, 292, 174, w=30, h=18, iris=eye, sclera="#ffffff"),
            f'<path d="M178,220 Q256,248 334,220" fill="none" stroke="{S}" stroke-width="7" stroke-linecap="round"/>',
            f'<polygon points="198,226 208,204 220,230" fill="#f8fafc" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            f'<polygon points="314,226 304,204 292,230" fill="#f8fafc" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            f'<polygon points="244,234 256,252 268,234" fill="#f8fafc" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 160:  # Feraligatr: hulking armored apex alligator + towering tri-fin crest + segmented belly + jagged jaws
        s += [
            # Heavy spiked tail sweeping behind right
            f'<path d="M332,334 C390,340 432,304 434,254 C402,282 368,294 330,296 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="354,292 372,250 390,282" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<polygon points="392,276 414,238 422,270" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Towering jagged tri-point red (shiny: blue) head fin
            f'<polygon points="204,132 192,76 234,112 258,62 282,112 320,78 308,136" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Massive broad armored torso
            f'<path d="M164,224 C134,274 138,354 182,390 C222,412 290,412 330,390 C374,354 378,274 348,224 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_shadow("M346,254 C374,306 364,368 310,398 C340,366 352,312 338,258 Z", 0.22),
            # Cream segmented crocodile belly scales!
            f'<path d="M194,254 C180,302 186,368 220,394 C244,404 268,404 292,394 C326,368 332,302 318,254 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M194,294 Q256,312 318,294 M192,332 Q256,350 320,332 M204,368 Q256,384 308,368" fill="none" stroke="{S}" stroke-width="5" opacity="0.55"/>',
            # Bulky armored arms with red (shiny: blue) elbow ridges & sharp claws
            f'<path d="M168,244 C118,248 94,284 108,324 C126,342 162,330 180,298 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M344,244 C394,248 418,284 404,324 C386,342 350,330 332,298 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="116,268 96,252 134,254" fill="{c3}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<polygon points="396,268 416,252 378,254" fill="{c3}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            # Heavy stomping legs with sharp white claws
            f'<ellipse cx="202" cy="404" rx="44" ry="20" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<ellipse cx="310" cy="404" rx="44" ry="20" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<polygon points="172,414 182,396 192,414" fill="#f8fafc" stroke="{S}" stroke-width="3.5"/><polygon points="320,414 330,396 340,414" fill="#f8fafc" stroke="{S}" stroke-width="3.5"/>',
            # Massive armored alligator jaws + fierce brow ridges
            f'<path d="M172,182 C174,126 214,108 256,108 C298,108 338,126 340,182 C360,204 352,250 312,262 C276,272 236,272 200,262 C160,250 152,204 172,182 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_highlight(232, 134, 26, 10, -16, 0.28),
            *fierce_eyes(218, 294, 170, w=32, h=18, iris=eye, sclera="#fef08a"),
            # Wide snarling fanged jaws
            f'<path d="M170,214 Q256,246 342,214 Q316,248 256,254 Q196,248 170,214 Z" fill="#991b1b" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="190,220 200,242 212,226" fill="#f8fafc" stroke="{S}" stroke-width="3.5"/><polygon points="244,232 256,252 268,232" fill="#f8fafc" stroke="{S}" stroke-width="3.5"/><polygon points="322,220 312,242 300,226" fill="#f8fafc" stroke="{S}" stroke-width="3.5"/>',
        ]
        return s

    if dex == 161:  # Sentret: adorable lookout squirrel balanced upright on its thick striped raccoon tail!
        s += [
            # Giant thick banded tail acting as tripod base behind & curving right!
            f'<path d="M236,348 C218,402 258,422 316,412 C380,400 416,356 406,304 C394,274 352,284 334,314 C316,342 288,354 256,348 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Crisp cream & dark stripes wrapping the fluffy tail
            f'<path d="M312,356 Q336,386 322,410 M356,310 Q382,340 374,380" fill="none" stroke="{c2}" stroke-width="18" stroke-linecap="round"/>',
            f'<path d="M336,336 Q358,366 348,398" fill="none" stroke="{c3}" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M236,348 C218,402 258,422 316,412 C380,400 416,356 406,304 C394,274 352,284 334,314 C316,342 288,354 256,348 Z" '
            f'fill="none" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Long tall oval rabbit-like lookout ears with dark tips & cream centers
            f'<path d="M204,174 C162,114 166,68 196,68 C226,68 238,118 232,168 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M174,100 C176,74 196,68 214,82 L204,112 Z" fill="{c3}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<ellipse cx="204" cy="132" rx="11" ry="26" transform="rotate(-14 204 132)" fill="{c2}"/>',
            f'<path d="M308,174 C350,114 346,68 316,68 C286,68 274,118 280,168 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M338,100 C336,74 316,68 298,82 L308,112 Z" fill="{c3}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<ellipse cx="308" cy="132" rx="11" ry="26" transform="rotate(14 308 132)" fill="{c2}"/>',
            # Plump round fur body
            f'<ellipse cx="256" cy="264" rx="88" ry="102" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_shadow("M334,224 C352,276 334,344 274,364 C308,346 332,294 326,232 Z", 0.18),
            cel_highlight(222, 198, 28, 14, -22, 0.28),
            # Iconic cream oval belly target-ring!
            f'<ellipse cx="256" cy="298" rx="46" ry="42" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="256" cy="298" rx="22" ry="20" fill="{c1}" stroke="{S}" stroke-width="4.5"/>',
            # Cute dark paws held up & tiny hind feet
            f'<ellipse cx="192" cy="282" rx="18" ry="14" transform="rotate(-24 192 282)" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="320" cy="282" rx="18" ry="14" transform="rotate(24 320 282)" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="218" cy="368" rx="18" ry="13" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="294" cy="368" rx="18" ry="13" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            # Bright curious eyes + cute pink nose & w smile
            *cute_eyes(224, 288, 214, r=13, iris=eye, sclera="#ffffff"),
            f'<ellipse cx="256" cy="230" rx="7" ry="5" fill="#f472b6" stroke="{S}" stroke-width="3"/>',
            f'<path d="M242,240 Q249,248 256,240 Q263,248 270,240" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 162:  # Furret: long sinuous S-curved ferret with iconic alternating stripes (shiny: candy pink!)
        s += [
            # Long sweeping striped ferret body curling in a graceful S-curve into a fluffy tail!
            f'<path d="M206,162 C196,232 162,284 166,348 C170,404 240,420 318,408 C388,396 426,344 416,282 C406,242 362,244 344,284 C328,320 294,344 260,336 C264,286 284,232 280,162 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Iconic alternating brown (shiny: strawberry pink) stripes across torso & tail!
            f'<path d="M188,242 Q232,256 276,240 L270,276 Q224,292 178,274 Z" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<path d="M168,318 Q216,336 260,318 L258,354 Q212,374 168,356 Z" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<path d="M268,342 Q296,374 282,412 L322,406 Q338,368 310,332 Z" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<path d="M352,272 C376,246 408,252 416,284 C422,312 406,344 384,368 L354,342 C372,324 380,298 352,272 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            cel_shadow("M376,344 C354,382 308,408 238,410 C296,400 344,376 368,334 Z", 0.16),
            # Cute pointed ferret ears with colored tips
            f'<path d="M202,134 L182,82 L232,114 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M284,134 L304,82 L254,114 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Sculpted ferret head with brown/pink crown cap & cheek tufts
            f'<ellipse cx="243" cy="156" rx="54" ry="48" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M194,142 C204,104 282,104 292,142 C272,126 214,126 194,142 Z" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            cel_highlight(224, 130, 18, 8, -18, 0.28),
            # Whiskers & tucked little paws
            f'<path d="M190,164 L164,158 M190,174 L166,178 M296,164 L322,158 M296,174 L320,178" stroke="{S}" stroke-width="4" stroke-linecap="round"/>',
            f'<ellipse cx="192" cy="222" rx="18" ry="12" transform="rotate(-22 192 222)" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="288" cy="222" rx="18" ry="12" transform="rotate(22 288 222)" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="198" cy="396" rx="22" ry="13" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            # Expressive cheerful eyes + pink nose + happy smile
            *cute_eyes(220, 266, 154, r=10.5, iris=eye, sclera="#ffffff"),
            f'<ellipse cx="243" cy="168" rx="6.5" ry="4.5" fill="#f472b6" stroke="{S}" stroke-width="3"/>',
            f'<path d="M230,178 Q243,188 256,178" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 163:  # Hoothoot: round clock-owl balanced on ONE talon + giant red eyes + black clock-hand brows
        s += [
            # Fanned tail feathers behind right
            f'<polygon points="334,306 398,288 380,322 406,342 332,346" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Signature SINGLE three-toed owl foot perched neatly!
            f'<path d="M256,356 L256,396" stroke="{c3}" stroke-width="12" stroke-linecap="round"/>',
            f'<path d="M224,404 L256,394 L288,404 M256,394 L256,412" fill="none" stroke="{S}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M224,404 L256,394 L288,404 M256,394 L256,412" fill="none" stroke="#eab308" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"/>',
            # Plump spherical owl body
            f'<circle cx="256" cy="258" r="112" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_shadow("M358,214 C378,274 348,354 264,370 C316,356 354,304 352,226 Z", 0.20),
            cel_highlight(212, 186, 30, 14, -26, 0.26),
            # Folded scalloped side wings
            f'<path d="M150,244 C124,264 128,318 164,334 C174,304 172,268 150,244 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M362,244 C388,264 384,318 348,334 C338,304 340,268 362,244 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Pale cream breast with dark feather chevron marks
            f'<path d="M196,306 C206,356 306,356 316,306 C288,296 224,296 196,306 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<path d="M222,318 L230,328 L238,318 M248,322 L256,332 L264,322 M274,318 L282,328 L290,318" fill="none" stroke="{c1}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>',
            # Giant mesmerizing concentric crimson owl eyes!
            f'<circle cx="212" cy="238" r="38" fill="{eye}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="300" cy="238" r="38" fill="{eye}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="212" cy="238" r="18" fill="{S}"/>',
            f'<circle cx="300" cy="238" r="18" fill="{S}"/>',
            f'<circle cx="204" cy="228" r="7" fill="#ffffff"/><circle cx="292" cy="228" r="7" fill="#ffffff"/>',
            # Iconic black clock-hand forked eyebrows rising from center!
            f'<path d="M256,226 L192,158 L178,176 M192,158 L210,144" fill="none" stroke="{c3}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M256,226 L320,158 L334,176 M320,158 L302,144" fill="none" stroke="{c3}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>',
            # Cute hooked rosy-gold beak
            f'<polygon points="242,262 270,262 256,292" fill="#f59e0b" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 164:  # Noctowl: tall regal great-horned owl + jagged V-horn brows + layered wings + chevron chest
        s += [
            # Layered dark-tipped tail feathers behind
            f'<polygon points="218,354 202,418 238,396 256,422 274,396 310,418 294,354" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Dramatic semi-spread feathered wings with dark flight tips
            f'<path d="M188,230 C114,220 76,266 94,324 C122,344 166,338 196,312 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M94,296 L142,296 M104,316 L154,314" stroke="{c3}" stroke-width="7" stroke-linecap="round"/>',
            f'<path d="M324,230 C398,220 436,266 418,324 C390,344 346,338 316,312 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M418,296 L370,296 M408,316 L358,314" stroke="{c3}" stroke-width="7" stroke-linecap="round"/>',
            # Tall proud owl body & cream chevron-marked chest
            f'<path d="M192,210 C176,266 184,354 224,380 C246,390 266,390 288,380 C328,354 336,266 320,210 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M204,232 C196,284 204,352 256,374 C308,352 316,284 308,232 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Iconic rows of dark downward chevron triangles on Noctowl's chest!
            f'<polygon points="222,258 238,258 230,276" fill="{c3}"/><polygon points="248,258 264,258 256,276" fill="{c3}"/><polygon points="274,258 290,258 282,276" fill="{c3}"/>',
            f'<polygon points="232,292 248,292 240,310" fill="{c3}"/><polygon points="264,292 280,292 272,310" fill="{c3}"/>',
            f'<polygon points="248,326 264,326 256,344" fill="{c3}"/>',
            # Talons gripping below
            f'<path d="M214,380 L204,406 M226,382 L224,410 M238,380 L242,404" stroke="#eab308" stroke-width="8" stroke-linecap="round"/>',
            f'<path d="M298,380 L308,406 M286,382 L288,410 M274,380 L270,404" stroke="#eab308" stroke-width="8" stroke-linecap="round"/>',
            # Regal owl head + dramatic jagged sweeping V-horn eyebrows!
            f'<ellipse cx="256" cy="176" rx="64" ry="56" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_highlight(234, 146, 22, 10, -22, 0.25),
            f'<path d="M256,162 L162,84 L180,126 L154,132 L212,166 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M256,162 L350,84 L332,126 L358,132 L300,166 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Piercing red-gold owl eyes + hooked golden beak
            *fierce_eyes(224, 288, 178, w=32, h=20, iris=eye, sclera="#fef08a"),
            f'<polygon points="242,194 270,194 256,226" fill="#eab308" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 165:  # Ledyba: chibi upright ladybug + spotted red-orange shell + 6 black mitten hands/feet + antennae
        s += [
            # Curved clubbed black antennae
            f'<path d="M232,138 C216,86 176,78 164,102" fill="none" stroke="{c3}" stroke-width="11" stroke-linecap="round"/>',
            f'<path d="M280,138 C296,86 336,78 348,102" fill="none" stroke="{c3}" stroke-width="11" stroke-linecap="round"/>',
            f'<circle cx="164" cy="102" r="10" fill="{c3}"/><circle cx="348" cy="102" r="10" fill="{c3}"/>',
            # Rounded ladybug wing-shell peeking generously on both flanks with big black spots!
            f'<path d="M168,236 C122,256 122,344 182,368 L330,368 C390,344 390,256 344,236 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<circle cx="156" cy="288" r="16" fill="{c3}"/><circle cx="174" cy="336" r="14" fill="{c3}"/>',
            f'<circle cx="356" cy="288" r="16" fill="{c3}"/><circle cx="338" cy="336" r="14" fill="{c3}"/>',
            # Cream belly torso
            f'<ellipse cx="256" cy="306" rx="68" ry="72" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            cel_shadow("M318,274 C328,318 306,364 256,376 C288,364 312,326 310,280 Z", 0.16),
            # Iconic 4 cute black mitten-arms + 2 rounded feet!
            f'<path d="M192,268 L144,244" stroke="{c3}" stroke-width="14" stroke-linecap="round"/><circle cx="138" cy="240" r="14" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<path d="M190,312 L138,318" stroke="{c3}" stroke-width="14" stroke-linecap="round"/><circle cx="132" cy="318" r="14" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<path d="M320,268 L368,244" stroke="{c3}" stroke-width="14" stroke-linecap="round"/><circle cx="374" cy="240" r="14" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<path d="M322,312 L374,318" stroke="{c3}" stroke-width="14" stroke-linecap="round"/><circle cx="380" cy="318" r="14" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<ellipse cx="218" cy="388" rx="26" ry="16" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="294" cy="388" rx="26" ry="16" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            # Plump ladybug head with red-orange cap + cream face + triangular cheek marks
            f'<circle cx="256" cy="188" r="64" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<ellipse cx="256" cy="202" rx="50" ry="42" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            cel_highlight(232, 144, 24, 10, -20, 0.28),
            f'<polygon points="222,158 242,166 226,174" fill="{c3}"/><polygon points="290,158 270,166 286,174" fill="{c3}"/>',
            *cute_eyes(228, 284, 198, r=14, iris=c3, sclera="#ffffff"),
            f'<path d="M242,224 Q256,236 270,224" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 166:  # Ledian: heroic superhero ladybug + spread starry elytra + translucent wings + 4 boxing-glove arms
        s += [
            # Shimmering translucent hind wings unfurled wide
            f'<path d="M226,238 C144,186 78,214 96,266 C118,292 178,288 220,272 Z" fill="#e0f2fe" opacity="0.82" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M286,238 C368,186 434,214 416,266 C394,292 334,288 292,272 Z" fill="#e0f2fe" opacity="0.82" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Red spotted ladybug wing-covers angled high like hero cape-wings!
            f'<path d="M230,228 C172,148 92,144 106,204 C122,238 178,248 222,246 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="144" cy="186" r="14" fill="{c3}"/><circle cx="182" cy="212" r="11" fill="{c3}"/>',
            f'<path d="M282,228 C340,148 420,144 406,204 C390,238 334,248 290,246 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="368" cy="186" r="14" fill="{c3}"/><circle cx="330" cy="212" r="11" fill="{c3}"/>',
            # Sweeping curled superhero antennae
            f'<path d="M236,128 C216,74 176,72 168,98" fill="none" stroke="{c3}" stroke-width="10" stroke-linecap="round"/>',
            f'<path d="M276,128 C296,74 336,72 344,98" fill="none" stroke="{c3}" stroke-width="10" stroke-linecap="round"/>',
            # Sleek tapered hero torso + cream chest armor
            f'<path d="M214,230 C198,274 206,334 256,354 C306,334 314,274 298,230 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M226,244 C220,282 228,324 256,338 C284,324 292,282 286,244 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # 4 dynamic punch-ready arms with chunky white boxing-gloves!
            f'<path d="M214,252 L162,232" stroke="{c3}" stroke-width="12" stroke-linecap="round"/><circle cx="152" cy="228" r="17" fill="#f8fafc" stroke="{S}" stroke-width="6"/>',
            f'<path d="M210,294 L166,316" stroke="{c3}" stroke-width="12" stroke-linecap="round"/><circle cx="156" cy="322" r="16" fill="#f8fafc" stroke="{S}" stroke-width="6"/>',
            f'<path d="M298,252 L350,232" stroke="{c3}" stroke-width="12" stroke-linecap="round"/><circle cx="360" cy="228" r="17" fill="#f8fafc" stroke="{S}" stroke-width="6"/>',
            f'<path d="M302,294 L346,316" stroke="{c3}" stroke-width="12" stroke-linecap="round"/><circle cx="356" cy="322" r="16" fill="#f8fafc" stroke="{S}" stroke-width="6"/>',
            # Slender heroic legs + boots
            f'<path d="M236,348 L216,406" stroke="{c3}" stroke-width="13" stroke-linecap="round"/><ellipse cx="212" cy="408" rx="22" ry="12" fill="{c1}" stroke="{S}" stroke-width="6"/>',
            f'<path d="M276,348 L296,406" stroke="{c3}" stroke-width="13" stroke-linecap="round"/><ellipse cx="300" cy="408" rx="22" ry="12" fill="{c1}" stroke="{S}" stroke-width="6"/>',
            # Sleek helmet head with heroic yellow-rimmed eyes!
            f'<ellipse cx="256" cy="176" rx="54" ry="50" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M216,184 C224,220 288,220 296,184 C274,196 238,196 216,184 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            cel_highlight(236, 142, 20, 9, -18, 0.30),
            *fierce_eyes(228, 284, 174, w=32, h=20, iris=c3, sclera=eye),
        ]
        return s

    if dex == 167:  # Spinarak: plump spider + iconic black smiley/frown back face + 6 banded yellow/pink legs + white horn
        s += [
            # 6 segmented banded spider legs (3 left, 3 right)
            f'<path d="M188,262 L114,226 L86,288" fill="none" stroke="{S}" stroke-width="20" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M188,262 L114,226 L86,288" fill="none" stroke="{c2}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M182,298 L106,294 L82,356" fill="none" stroke="{S}" stroke-width="20" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M182,298 L106,294 L82,356" fill="none" stroke="{c2}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M196,330 L132,354 L118,408" fill="none" stroke="{S}" stroke-width="19" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M196,330 L132,354 L118,408" fill="none" stroke="{c2}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M324,262 L398,226 L426,288" fill="none" stroke="{S}" stroke-width="20" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M324,262 L398,226 L426,288" fill="none" stroke="{c2}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M330,298 L406,294 L430,356" fill="none" stroke="{S}" stroke-width="20" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M330,298 L406,294 L430,356" fill="none" stroke="{c2}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M316,330 L380,354 L394,408" fill="none" stroke="{S}" stroke-width="19" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M316,330 L380,354 L394,408" fill="none" stroke="{c2}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>',
            # Plump bulbous green (shiny: cyan) spider abdomen tilted up to show the iconic back face!
            f'<ellipse cx="256" cy="236" rx="102" ry="88" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_shadow("M348,204 C366,252 338,312 264,324 C312,312 344,270 342,214 Z", 0.18),
            cel_highlight(214, 178, 30, 14, -22, 0.30),
            # Iconic black decoy face pattern on Spinarak's back!
            f'<circle cx="218" cy="206" r="14" fill="{c3}"/><circle cx="294" cy="206" r="14" fill="{c3}"/>',
            f'<path d="M214,250 Q256,228 298,250" fill="none" stroke="{c3}" stroke-width="11" stroke-linecap="round"/>',
            # Front head with white forehead horn, cute bright eyes & yellow/pink pincers!
            f'<ellipse cx="256" cy="322" rx="58" ry="44" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="244,290 256,256 268,290" fill="#f8fafc" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            *cute_eyes(230, 282, 322, r=11, iris=eye, sclera="#ffffff"),
            f'<path d="M226,356 L240,382 L252,362" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<path d="M286,356 L272,382 L260,362" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 168:  # Ariados: sleek menacing striped spider + 4 long purple/cyan legs + rear spinneret legs + white horn
        s += [
            # Rear twin spinneret-legs arching proudly off the striped abdomen!
            f'<path d="M226,164 C188,108 144,96 124,132" fill="none" stroke="{S}" stroke-width="20" stroke-linecap="round"/>',
            f'<path d="M226,164 C188,108 144,96 124,132" fill="none" stroke="{c3}" stroke-width="10" stroke-linecap="round"/>',
            f'<path d="M286,164 C324,108 368,96 388,132" fill="none" stroke="{S}" stroke-width="20" stroke-linecap="round"/>',
            f'<path d="M286,164 C324,108 368,96 388,132" fill="none" stroke="{c3}" stroke-width="10" stroke-linecap="round"/>',
            # 4 long angular purple (shiny: cyan) banded legs splayed dynamically
            f'<path d="M196,276 L112,216 L76,326" fill="none" stroke="{S}" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M196,276 L112,216 L76,326" fill="none" stroke="{c3}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M204,316 L124,318 L104,406" fill="none" stroke="{S}" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M204,316 L124,318 L104,406" fill="none" stroke="{c3}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M316,276 L400,216 L436,326" fill="none" stroke="{S}" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M316,276 L400,216 L436,326" fill="none" stroke="{c3}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M308,316 L388,318 L408,406" fill="none" stroke="{S}" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M308,316 L388,318 L408,406" fill="none" stroke="{c3}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>',
            # Large bulbous red-and-yellow striped abdomen!
            f'<ellipse cx="256" cy="212" rx="90" ry="76" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M172,196 Q256,172 340,196 L338,226 Q256,204 174,226 Z" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="220" cy="214" r="11" fill="{S}"/><circle cx="292" cy="214" r="11" fill="{S}"/>',
            cel_highlight(224, 158, 26, 11, -18, 0.28),
            # Sleek crimson/purple thorax & head with sharp white horn & fangs
            f'<ellipse cx="256" cy="306" rx="64" ry="54" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<polygon points="244,264 256,222 268,264" fill="{eye}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            *fierce_eyes(228, 284, 304, w=28, h=16, iris="#1e293b", sclera="#fef08a"),
            f'<polygon points="222,344 236,386 248,350" fill="{eye}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="290,344 276,386 264,350" fill="{eye}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 169:  # Crobat: unmistakable X-shaped FOUR-WINGED supersonic bat (shiny: neon pink + lime wings!)
        s += [
            # Giant UPPER pair of bat wings with vibrant cyan (shiny: lime) inner webbing!
            f'<path d="M214,222 C164,126 98,80 68,128 C98,154 90,186 78,214 C118,214 140,236 156,258 L216,252 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M214,222 C164,126 98,80 68,128 C118,144 166,184 214,222 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M298,222 C348,126 414,80 444,128 C414,154 422,186 434,214 C394,214 372,236 356,258 L296,252 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M298,222 C348,126 414,80 444,128 C394,144 346,184 298,222 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Distinct LOWER stabilizer pair of bat wings forming Crobat's iconic X-silhouette!
            f'<path d="M216,294 L118,334 C124,368 152,390 186,382 C202,364 216,340 228,318 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M216,294 L118,334 C156,336 188,322 216,294 Z" fill="{c1}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M296,294 L394,334 C388,368 360,390 326,382 C310,364 296,340 284,318 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M296,294 L394,334 C356,336 324,322 296,294 Z" fill="{c1}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Pointed swept-back bat ears
            f'<polygon points="212,186 196,126 244,168" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="300,186 316,126 268,168" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Sleek aerodynamic oval body
            f'<ellipse cx="256" cy="258" rx="68" ry="86" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            cel_shadow("M318,220 C332,268 312,326 256,344 C290,328 312,284 310,228 Z", 0.20),
            cel_highlight(232, 198, 22, 11, -20, 0.28),
            # Fierce angry yellow eyes with crimson pupils + wicked white-fanged grimace!
            *fierce_eyes(226, 286, 240, w=32, h=19, iris=eye, sclera=c3),
            f'<path d="M212,282 Q256,298 300,282 Q292,312 256,314 Q220,312 212,282 Z" fill="#f8fafc" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<line x1="234" y1="288" x2="234" y2="310" stroke="{S}" stroke-width="4"/><line x1="256" y1="290" x2="256" y2="312" stroke="{S}" stroke-width="4"/><line x1="278" y1="288" x2="278" y2="310" stroke="{S}" stroke-width="4"/>',
        ]
        return s

    if dex == 170:  # Chinchou: plump anglerfish + dual glowing lantern antennae + iconic '+' plus-sign eyes!
        s += [
            # Forked yellow-tipped tail fin behind right
            f'<path d="M336,296 L414,244 L394,296 L418,348 L334,322 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Dual arching anglerfish lantern antennae sweeping high and forward!
            f'<path d="M236,216 C206,120 132,102 106,158" fill="none" stroke="{S}" stroke-width="18" stroke-linecap="round"/>',
            f'<path d="M236,216 C206,120 132,102 106,158" fill="none" stroke="{c1}" stroke-width="9" stroke-linecap="round"/>',
            f'<path d="M276,216 C306,120 380,102 406,158" fill="none" stroke="{S}" stroke-width="18" stroke-linecap="round"/>',
            f'<path d="M276,216 C306,120 380,102 406,158" fill="none" stroke="{c1}" stroke-width="9" stroke-linecap="round"/>',
            # Glowing radiant lantern orbs with soft aura halos!
            f'<circle cx="104" cy="164" r="34" fill="{c3}" opacity="0.34"/>',
            f'<circle cx="104" cy="164" r="22" fill="{c2}" stroke="{S}" stroke-width="6.5"/>',
            f'<circle cx="96" cy="156" r="6" fill="#ffffff" opacity="0.8"/>',
            f'<circle cx="408" cy="164" r="34" fill="{c3}" opacity="0.34"/>',
            f'<circle cx="408" cy="164" r="22" fill="{c2}" stroke="{S}" stroke-width="6.5"/>',
            f'<circle cx="400" cy="156" r="6" fill="#ffffff" opacity="0.8"/>',
            # Little side pectoral fins
            f'<path d="M168,314 C128,324 126,356 164,358 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M344,314 C384,324 386,356 348,358 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Plump oval anglerfish body
            f'<ellipse cx="256" cy="294" rx="102" ry="82" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_shadow("M350,264 C366,312 336,368 262,376 C314,364 344,326 344,274 Z", 0.20),
            cel_highlight(214, 240, 32, 14, -18, 0.30),
            # Iconic bright yellow eyes with unmistakable '+' PLUS-SIGN pupils!
            f'<circle cx="212" cy="292" r="26" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="300" cy="292" r="26" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<path d="M198,292 L226,292 M212,278 L212,306" stroke="{S}" stroke-width="7" stroke-linecap="round"/>',
            f'<path d="M286,292 L314,292 M300,278 L300,306" stroke="{S}" stroke-width="7" stroke-linecap="round"/>',
            f'<path d="M238,332 Q256,346 274,332" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 171:  # Lanturn: glowing deep-sea angler dolphin + dual-orb arching lure + yellow eye-mask + forked fluke
        s += [
            # Tall curved dorsal lure sweeping up & forward with TWO glowing orbs!
            f'<path d="M264,218 C252,118 176,84 148,136" fill="none" stroke="{S}" stroke-width="20" stroke-linecap="round"/>',
            f'<path d="M264,218 C252,118 176,84 148,136" fill="none" stroke="{c1}" stroke-width="11" stroke-linecap="round"/>',
            f'<circle cx="144" cy="144" r="32" fill="{c2}" opacity="0.35"/>',
            f'<circle cx="144" cy="144" r="20" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="176" cy="118" r="18" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="138" cy="136" r="5" fill="#ffffff" opacity="0.85"/>',
            # Sweeping golden dorsal fin & forked tail fluke
            f'<path d="M288,218 L342,174 L334,244 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M342,308 C392,276 426,262 436,288 C416,312 406,326 434,358 C406,368 372,354 342,334 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Streamlined curving dolphin-fish body
            f'<path d="M122,282 C122,226 186,198 258,208 C326,218 368,268 362,324 C354,368 294,386 226,376 C158,366 122,330 122,282 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_shadow("M348,268 C368,314 342,366 266,378 C316,364 344,328 342,276 Z", 0.20),
            cel_highlight(218, 232, 34, 13, -12, 0.28),
            # Sweeping golden pectoral fins
            f'<path d="M188,332 C142,358 136,396 178,396 C206,392 222,364 224,342 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M276,342 C294,382 332,398 350,378 C344,352 318,336 292,332 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Iconic pale-yellow face mask wrapping the eyes!
            f'<path d="M132,268 C154,244 222,244 246,272 C252,296 226,312 184,308 C148,304 126,290 132,268 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            *cute_eyes(160, 214, 278, r=12.5, iris=eye, sclera="#ffffff"),
            f'<path d="M158,324 Q190,342 224,326" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
        ]
        return s

    if dex == 173:  # Cleffa: plump 5-pointed star-shaped baby fairy + brown/green ear tips + forehead swirl
        s += [
            # Cute curled tail peeking behind right
            f'<path d="M332,318 C368,312 378,280 356,268 C340,266 336,284 348,292" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linecap="round" stroke-linejoin="round"/>',
            # Iconic 5-pointed star silhouette (two ears + outstretched stubby arms + stubby legs)
            f'<path d="M256,144 C228,144 210,126 178,108 C148,106 144,144 166,184 C124,200 100,226 116,258 C132,282 164,284 182,282 C164,326 164,374 198,386 C224,394 244,368 256,356 C268,368 288,394 314,386 C348,374 348,326 330,282 C348,284 380,282 396,258 C412,226 388,200 346,184 C368,144 364,106 334,108 C302,126 284,144 256,144 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Iconic brown (shiny: vivid green!) ear tips
            f'<path d="M178,108 C148,106 144,144 160,174 C178,162 194,144 202,124 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M334,108 C364,106 368,144 352,174 C334,162 318,144 310,124 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            cel_shadow("M330,282 C346,326 344,372 314,384 C294,388 276,374 264,360 C306,364 328,332 322,284 Z", 0.16),
            cel_highlight(222, 184, 28, 12, -20, 0.32),
            # Signature cute coiled forehead hair curl!
            f'<path d="M236,146 C236,112 280,112 280,144 C280,164 256,166 254,152 C252,142 266,140 266,148" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linecap="round"/>',
            # Sweet expressive eyes + rosy blush ovals + tiny happy smile
            *cute_eyes(218, 294, 240, r=13, iris=eye, sclera="#ffffff", blush=c3),
            f'<path d="M242,266 Q249,276 256,266 Q263,276 270,266" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 174:  # Igglybuff: bouncy pink balloon baby + triple hair tuft + forehead swirl + big ruby-red eyes!
        s += [
            # Cute stubby little feet & bouncy little arms
            f'<ellipse cx="204" cy="378" rx="28" ry="18" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="308" cy="378" rx="28" ry="18" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="144" cy="276" rx="24" ry="16" transform="rotate(-24 144 276)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="368" cy="276" rx="24" ry="16" transform="rotate(24 368 276)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            # Iconic triple-tuft curled hair crown on top!
            f'<circle cx="222" cy="146" r="24" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            f'<circle cx="290" cy="146" r="24" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            f'<circle cx="256" cy="134" r="30" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            # Bouncy plump balloon body
            f'<circle cx="256" cy="264" r="112" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_shadow("M358,218 C378,278 348,358 264,374 C316,360 352,308 350,230 Z", 0.16),
            cel_highlight(210, 198, 30, 14, -26, 0.34),
            # Signature coiled swirl mark right on the forehead!
            f'<path d="M256,192 C240,192 240,174 256,174 C272,174 274,196 254,202 C242,204 234,196 234,186" fill="none" stroke="{c2}" stroke-width="6.5" stroke-linecap="round"/>',
            # Huge glistening ruby-red eyes (canonical to Igglybuff!) + rosy cheeks + cheerful open mouth
            *cute_eyes(210, 302, 256, r=23, iris=eye, sclera="#ffffff", blush=c2),
            f'<path d="M236,300 Q256,326 276,300 Z" fill="#f43f5e" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<path d="M244,312 Q256,306 268,312" fill="none" stroke="#fda4af" stroke-width="4" stroke-linecap="round"/>',
        ]
        return s

    if dex == 175:  # Togepi: adorable spiked-head chick inside cracked white eggshell with red & blue geometric rings/triangles!
        s += [
            # Stubby little feet peeking under the eggshell
            f'<ellipse cx="218" cy="390" rx="24" ry="15" fill="{c2}" stroke="{S}" stroke-width="7.5"/>',
            f'<ellipse cx="294" cy="390" rx="24" ry="15" fill="{c2}" stroke="{S}" stroke-width="7.5"/>',
            # Iconic 5-spike crown head peeking out of the shell
            f'<path d="M180,238 L164,162 L206,184 L218,120 L256,162 L294,120 L306,184 L348,162 L332,238 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(236, 174, 24, 10, -16, 0.32),
            # Stubby joyful reaching arms
            f'<path d="M174,248 C134,246 124,274 152,288 L178,282 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M338,248 C378,246 388,274 360,288 L334,282 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Rounded white eggshell with crisp jagged cracked rim!
            f'<path d="M168,268 L194,248 L224,272 L256,246 L288,272 L318,248 L344,268 C354,328 320,384 256,386 C192,384 158,328 168,268 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_shadow("M342,272 C352,328 320,380 256,384 C302,374 334,332 334,278 Z", 0.16),
            # Signature red & blue (shiny: swapped blue & red!) hollow geometric shell markings!
            f'<polygon points="200,296 226,288 214,316" fill="none" stroke="{c3}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="284,290 314,298 296,320" fill="none" stroke="{eye}" stroke-width="7" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="342" r="15" fill="none" stroke="{c3}" stroke-width="7"/>',
            f'<circle cx="196" cy="346" r="11" fill="none" stroke="{eye}" stroke-width="6"/>',
            f'<circle cx="316" cy="346" r="11" fill="none" stroke="{c3}" stroke-width="6"/>',
            # Cute wide happy eyes + joyful open grin
            *cute_eyes(224, 288, 206, r=12, iris="#1e293b", sclera="#ffffff", blush="#f472b6"),
            f'<path d="M240,226 Q256,244 272,226 Z" fill="#f43f5e" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 176:  # Togetic: graceful white fairy-bird + spread angel wings + 3-spike head + red & blue torso triangles
        s += [
            # Sweeping scalloped white angel wings spread gracefully on both sides!
            f'<path d="M214,234 C146,162 84,180 94,238 C104,276 144,296 196,284 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M126,232 Q162,240 194,254 M124,258 Q162,264 192,272" fill="none" stroke="{S}" stroke-width="4" opacity="0.35" stroke-linecap="round"/>',
            f'<path d="M298,234 C366,162 428,180 418,238 C408,276 368,296 316,284 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M386,232 Q350,240 318,254 M388,258 Q350,264 320,272" fill="none" stroke="{S}" stroke-width="4" opacity="0.35" stroke-linecap="round"/>',
            # Stubby two-toed feet below
            f'<ellipse cx="226" cy="396" rx="22" ry="16" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            f'<ellipse cx="286" cy="396" rx="22" ry="16" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            # Slender neck & plump teardrop fairy torso
            f'<path d="M232,196 L228,234 C194,256 188,334 218,370 C238,386 274,386 294,370 C324,334 318,256 284,234 L280,196 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_shadow("M308,266 C322,312 308,360 264,378 C294,364 310,322 304,274 Z", 0.14),
            # Iconic red & blue (shiny: swapped!) geometric triangle markings on belly
            f'<polygon points="222,276 248,272 234,298" fill="{c2}" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            f'<polygon points="266,282 292,278 278,306" fill="{c3}" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            f'<polygon points="236,326 262,320 250,348" fill="{c3}" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            f'<polygon points="274,330 296,326 286,352" fill="{c2}" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            # Dainty reaching arms
            f'<path d="M210,264 C180,276 178,298 202,302" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linecap="round"/>',
            f'<path d="M302,264 C332,276 334,298 310,302" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linecap="round"/>',
            # 3-spike crown head + gentle serene face!
            f'<path d="M206,158 L194,110 L232,126 L256,84 L280,126 L318,110 L306,158 C310,194 286,214 256,214 C226,214 202,194 206,158 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(242, 138, 18, 9, -18, 0.35),
            *cute_eyes(232, 280, 166, r=10.5, iris=eye, sclera="#ffffff", blush="#f472b6"),
            f'<path d="M244,188 Q256,198 268,188" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 177:  # Natu: adorable round emerald mystic chick + sweeping red head-curl + striped wings + yellow beak
        s += [
            # Fanned crimson (shiny: orange) tail feathers sticking out behind right
            f'<polygon points="334,302 410,278 394,316 416,342 328,340" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Perched three-toed yellow talons
            f'<path d="M226,356 L216,396 M202,402 L238,402 M216,396 L216,412" stroke="{c3}" stroke-width="10" stroke-linecap="round"/>',
            f'<path d="M286,356 L296,396 M274,402 L310,402 M296,396 L296,412" stroke="{c3}" stroke-width="10" stroke-linecap="round"/>',
            # Sweeping curved crimson (shiny: orange) head-crest curl arching over the forehead!
            f'<path d="M242,162 C238,88 326,74 352,130 C324,126 300,136 286,162 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M262,150 Q294,108 334,122" fill="none" stroke="{c3}" stroke-width="4.5" stroke-linecap="round"/>',
            # Plump spherical green chick body
            f'<circle cx="256" cy="264" r="106" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_shadow("M352,222 C372,282 342,356 264,370 C314,356 348,308 346,234 Z", 0.18),
            cel_highlight(214, 198, 28, 13, -24, 0.28),
            # Layered red-and-yellow mystic patterned side wings!
            f'<path d="M158,248 C118,264 114,324 156,342 C176,322 182,282 174,256 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M132,296 L172,288 M136,318 L170,310" stroke="{c3}" stroke-width="7" stroke-linecap="round"/>',
            f'<path d="M354,248 C394,264 398,324 356,342 C336,322 330,282 338,256 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M380,296 L340,288 M376,318 L342,310" stroke="{c3}" stroke-width="7" stroke-linecap="round"/>',
            # Large intense wide-open dark-ringed eyes + crisp triangular yellow beak
            f'<ellipse cx="212" cy="248" rx="22" ry="24" fill="#ffffff" stroke="{S}" stroke-width="6.5"/>',
            f'<ellipse cx="300" cy="248" rx="22" ry="24" fill="#ffffff" stroke="{S}" stroke-width="6.5"/>',
            f'<circle cx="212" cy="248" r="10" fill="{eye}"/><circle cx="300" cy="248" r="10" fill="{eye}"/>',
            f'<circle cx="206" cy="240" r="4" fill="#ffffff"/><circle cx="294" cy="240" r="4" fill="#ffffff"/>',
            f'<polygon points="238,272 274,272 256,304" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<line x1="242" y1="284" x2="270" y2="284" stroke="{S}" stroke-width="4"/>',
        ]
        return s

    if dex == 178:  # Xatu: tall stately totem-pole bird + twin sweeping red head plumes + geometric eye-wings + banded chest
        s += [
            # Long sleek pointed tail feathers extending below
            f'<polygon points="224,358 212,424 256,404 300,424 288,358" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="236,368 256,402 276,368" fill="{c3}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            # Twin dramatic sweeping red (shiny: orange) head plumes curving backward!
            f'<path d="M242,118 C218,62 152,66 144,106 C178,96 206,112 224,132 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M270,118 C294,62 360,66 368,106 C334,96 306,112 288,132 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Perched yellow bird claws
            f'<path d="M220,378 L206,406 M230,380 L230,410 M240,378 L246,404" stroke="{c2}" stroke-width="8" stroke-linecap="round"/>',
            f'<path d="M292,378 L306,406 M282,380 L282,410 M272,378 L266,404" stroke="{c2}" stroke-width="8" stroke-linecap="round"/>',
            # Tall totem-column green torso + head
            f'<path d="M204,158 C206,108 232,96 256,96 C280,96 306,108 308,158 L322,332 C320,368 288,386 256,386 C224,386 192,368 190,332 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(236, 128, 18, 9, -18, 0.28),
            # Iconic bold totem chest stripes (yellow, black, white, red)!
            f'<path d="M202,226 L310,226 L314,344 C296,370 216,370 198,344 Z" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<rect x="200" y="242" width="112" height="18" fill="{S}"/>',
            f'<rect x="200" y="274" width="112" height="18" fill="#f8fafc" stroke="{S}" stroke-width="4"/>',
            f'<rect x="200" y="308" width="112" height="18" fill="{S}"/>',
            f'<polygon points="256,246 276,282 256,318 236,282" fill="{c3}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            # Sweeping folded totem wings framing both flanks with mystic eye-stripes!
            f'<path d="M204,200 C152,208 134,274 156,348 C184,346 202,318 206,274 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M154,284 L196,268 M158,314 L196,298" stroke="{c3}" stroke-width="8" stroke-linecap="round"/>',
            f'<path d="M308,200 C360,208 378,274 356,348 C328,346 310,318 306,274 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M358,284 L316,268 M354,314 L316,298" stroke="{c3}" stroke-width="8" stroke-linecap="round"/>',
            # Stoic wide white mystic eyes + crisp angular yellow beak
            f'<ellipse cx="226" cy="156" rx="16" ry="18" fill="{eye}" stroke="{S}" stroke-width="5.5"/>',
            f'<ellipse cx="286" cy="156" rx="16" ry="18" fill="{eye}" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="226" cy="156" r="6.5" fill="{S}"/><circle cx="286" cy="156" r="6.5" fill="{S}"/>',
            f'<polygon points="240,178 272,178 256,210" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 179:  # Mareep: super-fluffy cloud electric sheep (shiny: cotton-candy pink!) + striped ears + glowing orange tail orb
        s += [
            # Striped electric tail curling out right + glowing orange beacon orb!
            f'<path d="M332,318 C374,316 396,282 396,248" fill="none" stroke="{S}" stroke-width="22" stroke-linecap="round"/>',
            f'<path d="M332,318 C374,316 396,282 396,248" fill="none" stroke="#facc15" stroke-width="12" stroke-linecap="round"/>',
            f'<path d="M362,308 L376,296 M386,282 L398,272" stroke="{S}" stroke-width="7" stroke-linecap="round"/>',
            f'<circle cx="396" cy="236" r="32" fill="{c3}" opacity="0.34"/>',
            f'<circle cx="396" cy="236" r="22" fill="{c3}" stroke="{S}" stroke-width="6.5"/>',
            f'<circle cx="388" cy="228" r="6" fill="#ffffff" opacity="0.82"/>',
            # 4 stubby royal-blue legs underneath fleece
            f'<ellipse cx="192" cy="382" rx="22" ry="26" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="236" cy="390" rx="22" ry="26" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="288" cy="390" rx="22" ry="26" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="328" cy="380" rx="22" ry="26" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            # Giant scalloped fluffy cumulus cloud fleece body!
            f'<path d="M138,284 C116,252 132,208 168,200 C178,162 224,146 258,162 C296,144 344,164 352,204 C386,216 396,264 370,298 C382,334 346,374 304,368 C276,386 236,386 208,368 C164,376 124,334 138,284 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_shadow("M362,248 C388,286 376,348 308,368 C340,348 364,306 356,254 Z", 0.16),
            cel_highlight(218, 184, 30, 14, -18, 0.36),
            # Iconic yellow-and-black striped cone ears flaring horizontally from head!
            f'<polygon points="184,226 112,202 178,262" fill="#facc15" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<line x1="144" y1="214" x2="142" y2="244" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="328,226 400,202 334,262" fill="#facc15" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<line x1="368" y1="214" x2="370" y2="244" stroke="{S}" stroke-width="7"/>',
            # Royal-blue sheep face + fluffy top wool crown poof!
            f'<ellipse cx="256" cy="250" rx="64" ry="52" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M196,216 C188,184 218,166 238,182 C252,162 284,166 290,186 C312,176 330,198 314,218 C290,224 222,224 196,216 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Cute bright sheep eyes & happy muzzle smile
            *cute_eyes(228, 284, 250, r=11.5, iris=eye, sclera="#ffffff"),
            f'<path d="M242,276 Q256,288 270,276" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 180:  # Flaaffy: bipedal rosy-pink electric sheep + fluffy white wool collar/afro + glowing blue/green tail orb!
        s += [
            # Black-and-white striped tail curving up right to a glowing sky-blue (shiny: lime) orb!
            f'<path d="M312,336 C362,334 396,294 396,252" fill="none" stroke="{S}" stroke-width="22" stroke-linecap="round"/>',
            f'<path d="M312,336 C362,334 396,294 396,252" fill="none" stroke="{c2}" stroke-width="11" stroke-linecap="round"/>',
            f'<path d="M350,322 L364,308 M378,292 L392,282" stroke="{S}" stroke-width="7" stroke-linecap="round"/>',
            f'<circle cx="396" cy="238" r="32" fill="{c3}" opacity="0.35"/>',
            f'<circle cx="396" cy="238" r="22" fill="{c3}" stroke="{S}" stroke-width="6.5"/>',
            f'<circle cx="388" cy="230" r="6" fill="#ffffff" opacity="0.82"/>',
            # Sturdy standing legs & rounded hooves
            f'<path d="M206,348 L200,404 C200,414 236,414 238,402 L242,352 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M270,352 L274,402 C276,414 312,414 312,404 L306,348 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Smooth pear-shaped pink sheep torso + white belly oval
            f'<path d="M192,248 C168,288 176,364 218,382 C244,390 268,390 294,382 C336,364 344,288 320,248 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_shadow("M324,274 C342,318 328,368 282,384 C308,368 326,326 318,278 Z", 0.16),
            f'<ellipse cx="256" cy="322" rx="44" ry="42" fill="{c2}" opacity="0.55"/>',
            # Cute waving pink arms
            f'<path d="M188,262 C146,262 128,288 144,308 C160,316 184,304 194,288 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M324,262 C366,262 384,288 368,308 C352,316 328,304 318,288 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Fluffy scalloped white wool mane/collar around shoulders!
            f'<path d="M168,236 C152,216 172,190 198,198 C218,180 294,180 314,198 C340,190 360,216 344,236 C352,262 326,282 296,272 C274,288 238,288 216,272 C186,282 160,262 168,236 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Striped cone ears sticking out sideways
            f'<polygon points="196,174 134,148 192,202" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<line x1="164" y1="160" x2="162" y2="188" stroke="{S}" stroke-width="6.5"/>',
            f'<polygon points="316,174 378,148 320,202" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<line x1="348" y1="160" x2="350" y2="188" stroke="{S}" stroke-width="6.5"/>',
            # Pink face + big puffy white wool crown poof on top!
            f'<ellipse cx="256" cy="184" rx="58" ry="48" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M204,146 C192,114 222,94 244,108 C258,86 290,94 294,116 C318,108 332,134 310,150 C282,158 230,158 204,146 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            cel_highlight(244, 112, 22, 10, -18, 0.36),
            *cute_eyes(230, 282, 184, r=11.5, iris=eye, sclera="#ffffff"),
            f'<path d="M242,208 Q256,220 270,208" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 181:  # Ampharos: tall graceful golden (shiny: orchid-pink!) beacon dragon-sheep + black rings + red/blue orbs!
        s += [
            # Long thick black-ringed tail arching gracefully right up to a glowing beacon orb!
            f'<path d="M308,342 C368,344 410,294 406,232 C392,230 374,244 368,266 C356,294 332,306 306,306 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M342,306 L354,336 M372,272 L396,292" stroke="{c2}" stroke-width="11" stroke-linecap="round"/>',
            f'<circle cx="404" cy="214" r="34" fill="{c3}" opacity="0.36"/>',
            f'<circle cx="404" cy="214" r="23" fill="{c3}" stroke="{S}" stroke-width="6.5"/>',
            f'<circle cx="396" cy="206" r="6.5" fill="#ffffff" opacity="0.85"/>',
            # Sturdy bipedal legs & hooves
            f'<path d="M204,352 L196,406 C196,416 236,416 240,404 L244,356 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M268,356 L272,404 C276,416 316,416 316,406 L308,352 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Graceful pear-shaped body + tall ringed neck
            f'<path d="M224,186 L220,236 C178,266 172,354 214,382 C242,394 270,394 298,382 C340,354 334,266 292,236 L288,186 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_shadow("M318,268 C338,314 326,366 280,386 C308,368 322,324 314,274 Z", 0.16),
            # Crisp black neck rings!
            f'<path d="M222,206 Q256,216 290,206 M220,228 Q256,238 292,228" fill="none" stroke="{c2}" stroke-width="10" stroke-linecap="round"/>',
            # Clean snowy-white belly oval
            f'<ellipse cx="256" cy="322" rx="48" ry="50" fill="{eye}" stroke="{S}" stroke-width="5.5"/>',
            # Long expressive arms
            f'<path d="M204,254 C156,262 130,296 146,320 C162,328 188,312 204,288 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M308,254 C356,262 382,296 366,320 C350,328 324,312 308,288 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Swept-back black-ringed cone ears!
            f'<polygon points="212,138 148,96 198,166" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<line x1="176" y1="118" x2="168" y2="146" stroke="{c2}" stroke-width="8"/>',
            f'<polygon points="300,138 364,96 314,166" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<line x1="336" y1="118" x2="344" y2="146" stroke="{c2}" stroke-width="8"/>',
            # Sculpted friendly head + radiant glowing forehead gem!
            f'<ellipse cx="256" cy="148" rx="54" ry="48" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_highlight(232, 120, 18, 8, -20, 0.30),
            f'<circle cx="256" cy="126" r="15" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="252" cy="122" r="4.5" fill="#ffffff" opacity="0.85"/>',
            *cute_eyes(230, 282, 154, r=11, iris="#1e293b", sclera="#ffffff"),
            f'<path d="M238,176 Q256,190 274,176" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 182:  # Bellossom: joyful tropical hula dancer (shiny: purple!) + twin 5-petal head flowers + layered leaf hula skirt!
        s += [
            # Back layer of lush tropical hula skirt (deep green leaves)
            f'<path d="M188,274 L126,374 L182,366 L186,404 L256,386 L326,404 L330,366 L386,374 L324,274 Z" '
            f'fill="{eye}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Front alternating pointed yellow & bright-green tropical hula skirt petals!
            f'<polygon points="204,268 158,382 218,366" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<polygon points="234,272 218,396 256,376" fill="{eye}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<polygon points="256,272 256,404 294,396 278,272" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<polygon points="308,268 354,382 294,366" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<polygon points="256,270 232,374 256,396 280,374" fill="{eye}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Graceful dancing green (shiny: purple) arms raised in hula pose!
            f'<path d="M196,262 C152,248 128,220 144,204 C162,204 184,226 206,244 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M316,262 C360,248 384,220 368,204 C350,204 328,226 306,244 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Round cheerful hula dancer head
            f'<circle cx="256" cy="204" r="68" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_shadow("M316,174 C330,214 310,260 256,272 C288,260 310,224 308,182 Z", 0.16),
            cel_highlight(232, 162, 22, 10, -22, 0.28),
            # Twin big 5-petal tropical hibiscus flowers crowning both temples!
            f'<g transform="translate(184 148)">'
            f'<circle cx="-22" cy="-12" r="20" fill="{c2}" stroke="{S}" stroke-width="6"/>'
            f'<circle cx="0" cy="-26" r="20" fill="{c2}" stroke="{S}" stroke-width="6"/>'
            f'<circle cx="22" cy="-10" r="20" fill="{c2}" stroke="{S}" stroke-width="6"/>'
            f'<circle cx="14" cy="16" r="20" fill="{c2}" stroke="{S}" stroke-width="6"/>'
            f'<circle cx="-14" cy="16" r="20" fill="{c2}" stroke="{S}" stroke-width="6"/>'
            f'<circle cx="0" cy="0" r="14" fill="{c3}" stroke="{S}" stroke-width="5"/>'
            f'</g>',
            f'<g transform="translate(328 148)">'
            f'<circle cx="-22" cy="-10" r="20" fill="{c2}" stroke="{S}" stroke-width="6"/>'
            f'<circle cx="0" cy="-26" r="20" fill="{c2}" stroke="{S}" stroke-width="6"/>'
            f'<circle cx="22" cy="-12" r="20" fill="{c2}" stroke="{S}" stroke-width="6"/>'
            f'<circle cx="14" cy="16" r="20" fill="{c2}" stroke="{S}" stroke-width="6"/>'
            f'<circle cx="-14" cy="16" r="20" fill="{c2}" stroke="{S}" stroke-width="6"/>'
            f'<circle cx="0" cy="0" r="14" fill="{c3}" stroke="{S}" stroke-width="5"/>'
            f'</g>',
            # Joyful curved dancing eyes + rosy crimson cheeks + wide happy smile!
            f'<path d="M214,202 Q226,184 238,202" fill="none" stroke="{S}" stroke-width="6.5" stroke-linecap="round"/>',
            f'<path d="M274,202 Q286,184 298,202" fill="none" stroke="{S}" stroke-width="6.5" stroke-linecap="round"/>',
            f'<circle cx="206" cy="222" r="12" fill="{c2}" opacity="0.72"/>',
            f'<circle cx="306" cy="222" r="12" fill="{c2}" opacity="0.72"/>',
            f'<path d="M236,226 Q256,246 276,226" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 183:  # Marill: plump spherical aqua mouse (shiny: emerald green!) + big pink-lined round ears + zig-zag buoy tail
        s += [
            # Iconic black zig-zag lightning tail tipped with a buoyant glossy blue (shiny: green) water-orb!
            f'<path d="M342,320 L376,306 L364,274 L402,258 L392,226" fill="none" stroke="{S}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<circle cx="404" cy="202" r="32" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            cel_highlight(392, 188, 12, 7, -26, 0.42),
            # Big circular mouse ears with vibrant pink interiors!
            f'<circle cx="176" cy="158" r="46" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<circle cx="176" cy="158" r="28" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="336" cy="158" r="46" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<circle cx="336" cy="158" r="28" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            # Cute stubby feet & arms
            f'<ellipse cx="210" cy="390" rx="28" ry="18" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="302" cy="390" rx="28" ry="18" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            # Plump spherical water-mouse body
            f'<circle cx="256" cy="276" r="110" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_shadow("M356,232 C376,294 344,370 264,386 C316,372 350,322 348,244 Z", 0.18),
            cel_highlight(212, 204, 30, 14, -24, 0.34),
            # Crisp wavy white belly patch!
            f'<path d="M168,318 Q196,296 226,316 Q256,294 286,316 Q316,296 344,318 C326,368 294,386 256,386 C218,386 186,368 168,318 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Cute stubby outstretched arms
            f'<ellipse cx="152" cy="290" rx="24" ry="16" transform="rotate(-24 152 290)" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            f'<ellipse cx="360" cy="290" rx="24" ry="16" transform="rotate(24 360 290)" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            # Expressive cheerful mouse eyes + tiny nose & happy w smile
            *cute_eyes(218, 294, 242, r=14, iris=eye, sclera="#ffffff"),
            f'<polygon points="250,256 262,256 256,264" fill="{S}"/>',
            f'<path d="M236,274 Q246,284 256,274 Q266,284 276,274" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 184:  # Azumarill: tall egg-shaped aqua bunny (shiny: golden yellow!) + long pink-lined rabbit ears + bubbly white belly + zig-zag buoy tail
        s += [
            # Iconic zig-zag black tail ending in a big glossy buoy sphere!
            f'<path d="M338,340 L374,322 L362,288 L402,270 L392,238" fill="none" stroke="{S}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<circle cx="404" cy="212" r="32" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            cel_highlight(392, 198, 12, 7, -26, 0.42),
            # Tall upright rabbit ears with bright pink wavy interiors!
            f'<path d="M214,178 C184,116 176,68 206,66 C234,64 246,114 240,174 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M208,154 C194,114 194,86 210,86 C224,86 228,118 224,154 Z" fill="{c3}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<path d="M298,178 C328,116 336,68 306,66 C278,64 266,114 272,174 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M304,154 C318,114 318,86 302,86 C288,86 284,118 288,154 Z" fill="{c3}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            # Cute rounded bunny feet
            f'<ellipse cx="212" cy="398" rx="30" ry="18" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="300" cy="398" rx="30" ry="18" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            # Tall plump egg-shaped aqua-rabbit body
            f'<path d="M256,154 C196,154 156,222 158,302 C160,364 202,394 256,394 C310,394 352,364 354,302 C356,222 316,154 256,154 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_shadow("M344,242 C362,306 338,374 264,392 C312,378 342,326 340,250 Z", 0.18),
            cel_highlight(222, 186, 26, 12, -22, 0.34),
            # Signature scalloped bubbly-foam white belly pattern + floating white bubble dots!
            f'<path d="M164,316 C182,286 218,288 232,310 C244,288 268,288 280,310 C294,288 330,286 348,316 C340,366 304,394 256,394 C208,394 172,366 164,316 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<circle cx="192" cy="272" r="14" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="320" cy="272" r="14" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="216" cy="252" r="9" fill="{c2}"/><circle cx="296" cy="252" r="9" fill="{c2}"/>',
            # Tucked oval arms
            f'<ellipse cx="164" cy="278" rx="22" ry="15" transform="rotate(-28 164 278)" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            f'<ellipse cx="348" cy="278" rx="22" ry="15" transform="rotate(28 348 278)" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            # Cheerful bunny eyes + tiny nose & joyful grin
            *cute_eyes(224, 288, 214, r=13.5, iris=eye, sclera="#ffffff"),
            f'<polygon points="250,228 262,228 256,236" fill="{S}"/>',
            f'<path d="M236,244 Q246,254 256,244 Q266,254 276,244" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 185:  # Sudowoodo: faux-bonsai rock mimic (shiny: autumn gold + crimson orbs!) + Y-branch head + triple foliage-orb hands
        s += [
            # Iconic Y-shaped forked bonsai branch sprouting from top of head!
            f'<path d="M242,154 L234,112 L192,84 L208,72 L248,96 L264,96 L304,72 L320,84 L278,112 L270,154 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Posed lanky rock-trunk arms reaching out to both sides!
            f'<path d="M214,244 L144,218 L128,184" fill="none" stroke="{S}" stroke-width="28" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M214,244 L144,218 L128,184" fill="none" stroke="{c1}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M298,244 L368,218 L384,184" fill="none" stroke="{S}" stroke-width="28" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M298,244 L368,218 L384,184" fill="none" stroke="{c1}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>',
            # Iconic TRIPLE glossy green (shiny: crimson!) moss-orb hands on each side!
            f'<circle cx="102" cy="176" r="24" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="128" cy="148" r="24" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="152" cy="174" r="24" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="122" cy="140" r="6" fill="#ffffff" opacity="0.45"/>',
            f'<circle cx="410" cy="176" r="24" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="384" cy="148" r="24" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="360" cy="174" r="24" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="378" cy="140" r="6" fill="#ffffff" opacity="0.45"/>',
            # Root-like flared feet
            f'<path d="M224,334 L196,404 C192,414 232,414 240,400 L248,342 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M288,334 L316,404 C320,414 280,414 272,400 L264,342 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Tall cylindrical wooden-rock trunk body & head
            f'<path d="M214,162 C214,138 298,138 298,162 L308,326 C308,354 204,354 204,326 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_shadow("M296,174 L306,326 C306,348 268,354 248,350 C276,342 292,320 290,180 Z", 0.20),
            cel_highlight(234, 174, 14, 24, -6, 0.22),
            # Iconic golden-yellow oval tree-knot spots down the trunk!
            f'<ellipse cx="234" cy="274" rx="14" ry="18" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<ellipse cx="278" cy="296" rx="15" ry="19" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<ellipse cx="236" cy="322" rx="12" ry="15" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            # Innocent cheeky eyes + wide beaming smile
            *cute_eyes(232, 280, 198, r=12.5, iris=eye, sclera="#ffffff"),
            f'<path d="M224,228 Q256,252 288,228" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
        ]
        return s

    if dex == 186:  # Politoed: cheerful plump tree frog (shiny: cotton-candy blue & pink!) + tall spiral head curl + swirl belly
        s += [
            # Iconic tall curled spring-antenna rising proudly from the top of Politoed's head!
            f'<path d="M256,154 C254,104 298,74 322,98 C338,114 322,140 302,130 C290,124 294,108 306,110" '
            f'fill="none" stroke="{S}" stroke-width="18" stroke-linecap="round"/>',
            f'<path d="M256,154 C254,104 298,74 322,98 C338,114 322,140 302,130 C290,124 294,108 306,110" '
            f'fill="none" stroke="{c1}" stroke-width="9" stroke-linecap="round"/>',
            # Bouncy frog legs with padded yellow (shiny: pink) toes!
            f'<path d="M188,342 C148,354 146,396 184,404 L232,396 L222,356 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M324,342 C364,354 366,396 328,404 L280,396 L290,356 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="164" cy="396" r="11" fill="{eye}" stroke="{S}" stroke-width="4.5"/><circle cx="192" cy="404" r="11" fill="{eye}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="348" cy="396" r="11" fill="{eye}" stroke="{S}" stroke-width="4.5"/><circle cx="320" cy="404" r="11" fill="{eye}" stroke="{S}" stroke-width="4.5"/>',
            # Waving happy webbed frog arms!
            f'<path d="M172,272 C126,254 106,222 126,204 C146,200 166,226 184,248 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="122" cy="204" r="12" fill="{eye}" stroke="{S}" stroke-width="4.5"/>',
            f'<path d="M340,272 C386,254 406,222 386,204 C366,200 346,226 328,248 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="390" cy="204" r="12" fill="{eye}" stroke="{S}" stroke-width="4.5"/>',
            # Plump cheerful frog body + wide head
            f'<path d="M174,218 C164,168 206,144 256,144 C306,144 348,168 338,218 C364,258 358,348 312,378 C278,394 234,394 200,378 C154,348 148,258 174,218 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_shadow("M342,248 C362,302 342,364 282,386 C318,368 340,320 334,256 Z", 0.16),
            # Yellow (shiny: pink) throat & large round belly with iconic green/blue coiled swirl!
            f'<path d="M196,226 Q256,250 316,226 Q296,264 256,266 Q216,264 196,226 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="256" cy="322" r="56" fill="{c2}" stroke="{S}" stroke-width="6.5"/>',
            f'<path d="M256,322 C256,304 282,304 282,322 C282,348 232,350 230,320 C228,288 286,282 292,318" fill="none" stroke="{c1}" stroke-width="8" stroke-linecap="round"/>',
            # Bulbous frog eye-domes perched on top + big bright eyes + rosy cheeks + beaming smile!
            f'<circle cx="208" cy="168" r="28" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            f'<circle cx="304" cy="168" r="28" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            *cute_eyes(208, 304, 168, r=14, iris="#1e293b", sclera="#ffffff"),
            f'<circle cx="192" cy="212" r="16" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="320" cy="212" r="16" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<path d="M210,214 Q256,246 302,214" fill="none" stroke="{S}" stroke-width="6.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 187:  # Hoppip: floating pink (shiny: green!) dandelion sprite + twin huge spinning helicopter leaves + cat ears
        s += [
            # Twin giant sweeping helicopter-blade leaves curving from top of head!
            f'<path d="M256,192 C232,124 146,84 102,126 C126,174 192,196 256,192 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M244,184 Q182,144 118,132" fill="none" stroke="{S}" stroke-width="4.5" opacity="0.45" stroke-linecap="round"/>',
            f'<path d="M256,192 C280,124 366,84 410,126 C386,174 320,196 256,192 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M268,184 Q330,144 394,132" fill="none" stroke="{S}" stroke-width="4.5" opacity="0.45" stroke-linecap="round"/>',
            # Pointed cute tail peeking behind right
            f'<path d="M320,322 C356,326 376,304 364,284 C346,292 332,298 318,302 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Wide pointed triangular cat-ears sticking out horizontally
            f'<polygon points="186,238 118,214 166,282" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="172,244 134,228 162,268" fill="{eye}"/>',
            f'<polygon points="326,238 394,214 346,282" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="340,244 378,228 350,268" fill="{eye}"/>',
            # Floating little stubby arms & feet
            f'<ellipse cx="170" cy="316" rx="22" ry="14" transform="rotate(-24 170 316)" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            f'<ellipse cx="342" cy="316" rx="22" ry="14" transform="rotate(24 342 316)" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            f'<ellipse cx="222" cy="376" rx="22" ry="15" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            f'<ellipse cx="290" cy="376" rx="22" ry="15" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            # Plump floating spherical radish body
            f'<circle cx="256" cy="284" r="90" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_shadow("M338,248 C354,296 328,360 262,374 C306,360 334,318 332,256 Z", 0.16),
            cel_highlight(220, 226, 26, 12, -22, 0.34),
            # Iconic glowing golden-yellow eyes + sweet cat smile!
            *cute_eyes(222, 290, 276, r=14, iris=c3, sclera=c3),
            f'<path d="M238,308 Q247,318 256,308 Q265,318 274,308" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 188:  # Skiploom: joyful floating green (shiny: hot-pink!) flower-sprite crowned with giant blooming yellow dandelion blossom!
        s += [
            # Giant radiant blooming multi-petal yellow dandelion flower right on top of head!
            f'<g transform="translate(256 146)">'
            f'<ellipse cx="0" cy="-42" rx="18" ry="34" fill="{c2}" stroke="{S}" stroke-width="6.5"/>'
            f'<ellipse cx="36" cy="-24" rx="18" ry="34" transform="rotate(52 36 -24)" fill="{c2}" stroke="{S}" stroke-width="6.5"/>'
            f'<ellipse cx="42" cy="14" rx="18" ry="34" transform="rotate(104 42 14)" fill="{c2}" stroke="{S}" stroke-width="6.5"/>'
            f'<ellipse cx="-36" cy="-24" rx="18" ry="34" transform="rotate(-52 -36 -24)" fill="{c2}" stroke="{S}" stroke-width="6.5"/>'
            f'<ellipse cx="-42" cy="14" rx="18" ry="34" transform="rotate(-104 -42 14)" fill="{c2}" stroke="{S}" stroke-width="6.5"/>'
            f'<ellipse cx="22" cy="34" rx="16" ry="28" transform="rotate(152 22 34)" fill="{c2}" stroke="{S}" stroke-width="6"/>'
            f'<ellipse cx="-22" cy="34" rx="16" ry="28" transform="rotate(-152 -22 34)" fill="{c2}" stroke="{S}" stroke-width="6"/>'
            f'<circle cx="0" cy="0" r="24" fill="{c3}" stroke="{S}" stroke-width="6"/>'
            f'</g>',
            # Green stem & sepal base under flower
            f'<rect x="246" y="182" width="20" height="32" rx="8" fill="#16a34a" stroke="{S}" stroke-width="6"/>',
            # Pointed floating cat-ears & stubby puff tail
            f'<polygon points="184,252 114,226 164,296" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="328,252 398,226 348,296" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="344" cy="326" r="18" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            # Cute floating little limbs
            f'<ellipse cx="170" cy="326" rx="22" ry="14" transform="rotate(-22 170 326)" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            f'<ellipse cx="342" cy="326" rx="22" ry="14" transform="rotate(22 342 326)" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            f'<ellipse cx="222" cy="382" rx="22" ry="15" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            f'<ellipse cx="290" cy="382" rx="22" ry="15" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            # Plump floating green (shiny: pink) spherical body
            f'<circle cx="256" cy="292" r="88" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_shadow("M336,256 C352,304 326,366 262,380 C306,366 332,324 330,264 Z", 0.16),
            cel_highlight(222, 236, 26, 12, -22, 0.32),
            # Gleaming ruby-red eyes + joyful wide smile
            *cute_eyes(222, 290, 286, r=14, iris=eye, sclera="#ffffff"),
            f'<path d="M236,316 Q256,336 276,316" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 189:  # Jumpluff: drifting blue (shiny: hot-pink!) spore-sprite with THREE huge snowy-cream fluffy cotton pom-poms!
        s += [
            # Curved green stem supporting the TOP fluffy cotton pom-pom
            f'<path d="M256,216 C252,184 264,162 280,148" fill="none" stroke="{S}" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M256,216 C252,184 264,162 280,148" fill="none" stroke="{c3}" stroke-width="6.5" stroke-linecap="round"/>',
            # TOP giant scalloped fluffy cotton-cloud pom-pom!
            f'<path d="M226,128 C210,104 234,74 262,82 C282,66 320,80 318,108 C344,118 338,154 308,156 C294,174 256,174 244,156 C214,156 210,136 226,128 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_highlight(264, 102, 22, 10, -18, 0.45),
            # LEFT giant fluffy cotton-ball pom-pom arm!
            f'<path d="M98,274 C72,248 92,202 126,208 C144,188 184,200 184,232 C206,246 202,292 174,300 C162,324 120,324 108,300 C82,298 80,282 98,274 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_highlight(132, 232, 20, 10, -22, 0.45),
            # RIGHT giant fluffy cotton-ball pom-pom arm!
            f'<path d="M414,274 C440,248 420,202 386,208 C368,188 328,200 328,232 C306,246 310,292 338,300 C350,324 392,324 404,300 C430,298 432,282 414,274 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_highlight(376, 232, 20, 10, -18, 0.45),
            # Cute floating little blue/pink feet hanging below
            f'<ellipse cx="222" cy="382" rx="22" ry="18" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="290" cy="382" rx="22" ry="18" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            # Plump floating blue (shiny: magenta-pink) body sphere
            f'<circle cx="256" cy="290" r="84" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_shadow("M332,256 C348,302 322,362 262,374 C304,362 328,322 326,264 Z", 0.18),
            cel_highlight(224, 238, 24, 11, -22, 0.34),
            # Bright joyful ruby-red eyes + open happy smile
            *cute_eyes(224, 288, 282, r=14, iris=eye, sclera="#ffffff"),
            f'<path d="M236,312 Q256,338 276,312 Z" fill="#f43f5e" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 190:  # Aipom: mischievous purple (shiny: hot-pink!) monkey with GIANT three-fingered hand-tail waving high!
        s += [
            # Iconic arching purple/pink tail sweeping high right & ending in a GIANT three-fingered cream-palmed hand!
            f'<path d="M294,344 C366,348 408,292 388,220 C376,184 368,164 368,144" fill="none" stroke="{S}" stroke-width="24" stroke-linecap="round"/>',
            f'<path d="M294,344 C366,348 408,292 388,220 C376,184 368,164 368,144" fill="none" stroke="{c1}" stroke-width="13" stroke-linecap="round"/>',
            f'<path d="M336,150 C318,124 334,92 354,106 L354,76 C356,56 382,56 382,78 L384,104 L402,82 C422,72 436,96 418,118 L404,142 C398,170 350,174 336,150 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M352,134 Q370,126 388,136" fill="none" stroke="{S}" stroke-width="4.5" opacity="0.45" stroke-linecap="round"/>',
            # Huge round monkey ears with cream interiors!
            f'<circle cx="152" cy="184" r="38" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="152" cy="184" r="22" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="316" cy="184" r="38" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="316" cy="184" r="22" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            # Agile gripping monkey legs & feet
            f'<path d="M198,342 L184,402 C182,412 218,412 222,400 L228,348 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M248,348 L254,400 C258,412 294,412 292,402 L278,342 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Sleek purple/pink monkey torso + cream belly patch
            f'<ellipse cx="234" cy="306" rx="64" ry="68" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<ellipse cx="234" cy="316" rx="38" ry="44" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            cel_shadow("M290,272 C304,314 286,362 238,374 C270,360 288,324 284,278 Z", 0.18),
            # Cheeky outstretched monkey arms
            f'<path d="M178,278 C134,272 114,296 130,318 C146,326 170,314 184,298 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M290,278 C326,272 344,296 328,318 C312,326 294,314 284,298 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Pointed forehead fur spike + round monkey head + wide cream cheeky grin mask!
            f'<polygon points="212,134 234,78 258,134" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="234" cy="190" r="70" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M172,196 C170,162 204,154 234,172 C264,154 298,162 296,196 C298,238 272,256 234,256 C196,256 170,238 172,196 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            cel_highlight(212, 136, 20, 9, -22, 0.28),
            *cute_eyes(206, 262, 186, r=13, iris=eye, sclera="#ffffff"),
            # Huge signature mischievous white toothy grin!
            f'<path d="M186,216 Q234,234 282,216 Q272,246 234,248 Q196,246 186,216 Z" fill="#f8fafc" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<line x1="210" y1="224" x2="210" y2="242" stroke="{S}" stroke-width="4"/><line x1="234" y1="226" x2="234" y2="246" stroke="{S}" stroke-width="4"/><line x1="258" y1="224" x2="258" y2="242" stroke="{S}" stroke-width="4"/>',
        ]
        return s

    if dex == 191:  # Sunkern: plump teardrop sunflower seed + crisp dark-brown vertical seed stripes + twin emerald sprout leaves!
        s += [
            # Green stem + twin perky veined emerald sprout-leaves on top!
            f'<path d="M256,158 L256,112" stroke="{c3}" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M256,124 C216,74 156,88 156,128 C184,152 228,148 256,124 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M244,122 Q204,110 172,124" fill="none" stroke="{S}" stroke-width="4" opacity="0.45" stroke-linecap="round"/>',
            f'<path d="M256,124 C296,74 356,88 356,128 C328,152 284,148 256,124 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M268,122 Q308,110 340,124" fill="none" stroke="{S}" stroke-width="4" opacity="0.45" stroke-linecap="round"/>',
            # Plump pointed-top / rounded-bottom teardrop sunflower seed body!
            f'<path d="M256,152 C210,164 152,232 154,306 C156,368 202,402 256,402 C310,402 356,368 358,306 C360,232 302,164 256,152 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Signature curved dark-brown vertical sunflower-seed stripes flanking both sides!
            f'<path d="M214,174 C178,224 174,316 202,382 C180,368 156,332 156,296 C156,244 186,196 214,174 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<path d="M298,174 C334,224 338,316 310,382 C332,368 356,332 356,296 C356,244 326,196 298,174 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<path d="M242,162 C230,192 228,218 232,238" fill="none" stroke="{c2}" stroke-width="10" stroke-linecap="round"/>',
            f'<path d="M270,162 C282,192 284,218 280,238" fill="none" stroke="{c2}" stroke-width="10" stroke-linecap="round"/>',
            cel_shadow("M348,256 C362,314 334,382 264,400 C312,384 342,334 342,266 Z", 0.16),
            cel_highlight(224, 214, 22, 12, -24, 0.34),
            # Wide adorable shimmering eyes + rosy blush + tiny worried/sweet mouth
            *cute_eyes(222, 290, 294, r=15, iris=eye, sclera="#ffffff", blush="#f472b6"),
            f'<path d="M240,334 Q256,324 272,334" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 192:  # Sunflora: radiant 12-petal yellow (shiny: orange-gold!) sunburst head + leafy green body + waving leaf arms!
        s += [
            # Pointed green leaf-feet at base
            f'<path d="M224,368 C184,376 168,400 186,412 C214,414 238,402 246,382 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M288,368 C328,376 344,400 326,412 C298,414 274,402 266,382 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Waving lush green leaf-arms!
            f'<path d="M206,294 C150,276 116,292 126,326 C148,342 184,334 210,322 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M306,294 C362,276 396,292 386,326 C364,342 328,334 302,322 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Plump leafy green torso with scalloped leaf-collar
            f'<path d="M204,268 C192,318 204,376 256,386 C308,376 320,318 308,268 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_shadow("M304,284 C318,326 304,370 260,384 C288,372 304,334 300,290 Z", 0.18),
            # Full radiant 12-petal sunburst sunflower crown!
            f'<g transform="translate(256 184)">'
            + "".join(
                f'<path d="M-20,-70 Q0,-124 20,-70 Z" fill="{c1 if idx % 2 == 0 else eye}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round" transform="rotate({idx * 30})"/>'
                for idx in range(12)
            )
            + '</g>',
            # Big beaming yellow sunflower face circle
            f'<circle cx="256" cy="184" r="76" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_highlight(224, 146, 26, 12, -24, 0.34),
            # Joyful squinting happy crescent eyes + huge radiant beaming smile!
            f'<path d="M206,174 Q224,152 242,174" fill="none" stroke="{S}" stroke-width="7.5" stroke-linecap="round"/>',
            f'<path d="M270,174 Q288,152 306,174" fill="none" stroke="{S}" stroke-width="7.5" stroke-linecap="round"/>',
            f'<ellipse cx="202" cy="194" rx="13" ry="8" fill="#f97316" opacity="0.45"/>',
            f'<ellipse cx="310" cy="194" rx="13" ry="8" fill="#f97316" opacity="0.45"/>',
            f'<path d="M214,200 Q256,246 298,200 Z" fill="#dc2626" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M230,220 Q256,212 282,220" fill="none" stroke="#fca5a5" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 193:  # Yanma: sleek supersonic dragonfly (shiny: electric cyan!) + 4 translucent veined wings + huge goggle eyes + forked tail
        s += [
            # FOUR sweeping translucent ice-blue dragonfly wings with crisp veins!
            f'<path d="M236,232 C164,132 76,126 70,176 C76,214 148,242 228,252 Z" fill="{c3}" opacity="0.88" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M224,240 L102,174 M176,214 L126,210" stroke="{S}" stroke-width="3.5" opacity="0.45" stroke-linecap="round"/>',
            f'<path d="M276,232 C348,132 436,126 442,176 C436,214 364,242 284,252 Z" fill="{c3}" opacity="0.88" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M288,240 L410,174 M336,214 L386,210" stroke="{S}" stroke-width="3.5" opacity="0.45" stroke-linecap="round"/>',
            f'<path d="M236,258 C164,256 96,294 106,330 C128,350 186,320 238,284 Z" fill="{c3}" opacity="0.85" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M276,258 C348,256 416,294 406,330 C384,350 326,320 274,284 Z" fill="{c3}" opacity="0.85" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Long curved segmented dragonfly abdomen with green ring bands & twin forked tail spikes!
            f'<path d="M242,276 C234,322 252,374 302,396 C322,382 324,364 300,354 C276,342 272,310 272,276 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M244,316 L274,314 M254,348 L286,338 M274,376 L300,358" stroke="{c2}" stroke-width="8" stroke-linecap="round"/>',
            f'<polygon points="304,378 346,374 316,396" fill="{c1}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="298,392 330,418 286,400" fill="{c1}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Vibrant green-trimmed thorax + tucked insect legs
            f'<ellipse cx="256" cy="256" rx="44" ry="38" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="242" rx="28" ry="18" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M222,278 L202,308 M290,278 L310,308" stroke="{S}" stroke-width="7" stroke-linecap="round"/>',
            # Iconic huge bulging compound goggle eyes framed in bright green brow!
            f'<path d="M196,174 C218,144 294,144 316,174 C300,194 212,194 196,174 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<circle cx="212" cy="196" r="34" fill="{eye}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="300" cy="196" r="34" fill="{eye}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="216" cy="196" r="14" fill="{S}"/><circle cx="296" cy="196" r="14" fill="{S}"/>',
            f'<circle cx="206" cy="186" r="7" fill="#ffffff"/><circle cx="290" cy="186" r="7" fill="#ffffff"/>',
            # Cute little red/cyan snout under goggles
            f'<ellipse cx="256" cy="212" rx="22" ry="14" fill="{c1}" stroke="{S}" stroke-width="6"/>',
        ]
        return s

    if dex == 195:  # Quagsire: lovably derpy chubby giant salamander (shiny: lavender-pink!) + wavy dark dorsal fin + huge goofy grin!
        s += [
            # Thick paddle salamander tail with wavy dark-blue (shiny: royal purple) dorsal fin sweeping right!
            f'<path d="M324,344 C384,352 426,312 420,262 C398,252 366,274 344,302 C332,314 320,318 310,320 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M332,300 C344,274 366,268 378,256 C394,242 414,246 420,262 C398,274 372,294 344,312 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Wavy scalloped dorsal ridge peeking behind shoulders
            f'<path d="M294,174 C324,180 342,204 334,234 C350,254 346,282 328,294 L298,266 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Sturdy splayed feet
            f'<ellipse cx="202" cy="398" rx="38" ry="20" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="308" cy="398" rx="38" ry="20" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            # Chubby smooth pear-shaped salamander body + head merging smoothly!
            f'<path d="M256,126 C200,126 168,162 174,218 C154,258 148,332 178,374 C208,402 304,402 334,374 C364,332 358,258 338,218 C344,162 312,126 256,126 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_shadow("M336,230 C360,282 352,350 302,386 C328,362 346,308 330,236 Z", 0.18),
            cel_highlight(222, 152, 28, 12, -20, 0.32),
            # Soft pale-cyan (shiny: lilac) belly oval + signature dorsal belly rim
            f'<ellipse cx="256" cy="324" rx="64" ry="56" fill="{c3}" opacity="0.65"/>',
            # Stubby friendly 3-fingered waving arms
            f'<path d="M168,268 C122,262 104,292 124,316 C142,326 168,314 180,298 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M344,268 C390,262 408,292 388,316 C370,326 344,314 332,298 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Unmistakable tiny derpy black bead eyes (`dot_eyes`) + MASSIVE goofy cheek-to-cheek smile!
            *dot_eyes(212, 300, 178, r=9.5, color=eye),
            f'<path d="M180,210 Q256,258 332,210" fill="none" stroke="{S}" stroke-width="7.5" stroke-linecap="round"/>',
            f'<circle cx="242" cy="196" r="4" fill="{S}" opacity="0.55"/><circle cx="270" cy="196" r="4" fill="{S}" opacity="0.55"/>',
        ]
        return s

    if dex == 196:  # Espeon: sleek regal psychic feline (shiny: NEON GREEN!) + forehead ruby gem + tall ears + FORKED twin-tip tail!
        s += [
            # Iconic sinuous psychic FORKED twin-tip tail curving gracefully behind right!
            f'<path d="M302,344 C372,342 406,288 386,232 C376,204 374,186 382,166" fill="none" stroke="{S}" stroke-width="22" stroke-linecap="round"/>',
            f'<path d="M302,344 C372,342 406,288 386,232 C376,204 374,186 382,166" fill="none" stroke="{c1}" stroke-width="11" stroke-linecap="round"/>',
            f'<path d="M380,196 L354,142 M382,196 L416,144" fill="none" stroke="{S}" stroke-width="18" stroke-linecap="round"/>',
            f'<path d="M380,196 L354,142 M382,196 L416,144" fill="none" stroke="{c1}" stroke-width="9" stroke-linecap="round"/>',
            # Graceful tall flared lynx/feline ears with pale interiors
            f'<path d="M210,164 C162,118 134,76 156,66 C186,66 220,104 238,148 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M204,152 C176,120 156,92 168,88 C186,88 208,116 222,144 Z" fill="{c2}" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            f'<path d="M302,164 C350,118 378,76 356,66 C326,66 292,104 274,148 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M308,152 C336,120 356,92 344,88 C326,88 304,116 290,144 Z" fill="{c2}" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            # Seated graceful feline hind haunches
            f'<path d="M188,296 C158,322 158,376 196,396 L246,396 L242,320 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M324,296 C354,322 354,376 316,396 L266,396 L270,320 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Slender poised feline chest & front legs with dainty paws
            f'<path d="M216,244 C198,284 202,356 226,398 L286,398 C310,356 314,284 296,244 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_shadow("M296,264 C312,306 306,364 274,394 C292,366 298,314 290,268 Z", 0.16),
            f'<path d="M224,306 L216,404 C216,412 246,412 248,402 L250,316 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M288,306 L296,404 C296,412 266,412 264,402 L262,316 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Sculpted psychic feline head + delicate cheek fur tufts!
            f'<path d="M192,196 L160,208 L192,226 C206,248 232,258 256,258 C280,258 306,248 320,226 L352,208 L320,196 C318,154 292,134 256,134 C220,134 194,154 192,196 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(232, 154, 22, 9, -20, 0.30),
            # Iconic glowing crimson forehead ruby jewel!
            f'<circle cx="256" cy="176" r="15" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="252" cy="172" r="4.5" fill="#ffffff" opacity="0.85"/>',
            # Serene mystical almond psychic eyes + tiny cat smile
            *cute_eyes(224, 288, 204, r=12.5, iris=eye, sclera="#ffffff"),
            f'<polygon points="252,220 260,220 256,226" fill="{S}"/>',
            f'<path d="M242,232 Q249,240 256,232 Q263,240 270,232" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 197:  # Umbreon: sleek obsidian moonlit feline + iconic glowing GOLD (shiny: ELECTRIC BLUE!) rings + piercing crimson/gold eyes!
        s += [
            # Thick sweeping moonlit tail with glowing luminous ring band!
            f'<path d="M306,348 C374,352 422,296 410,222 C398,196 368,202 358,236 C348,274 330,304 302,310 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M362,250 Q388,266 406,250" fill="none" stroke="{c2}" stroke-width="13" stroke-linecap="round"/>',
            # Tall sleek rabbit-fox ears each encircled by a glowing gold (shiny: electric-blue!) ring!
            f'<path d="M214,162 C180,104 166,64 192,62 C218,62 238,104 242,152 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M180,104 Q204,116 226,100" fill="none" stroke="{c2}" stroke-width="11" stroke-linecap="round"/>',
            f'<path d="M298,162 C332,104 346,64 320,62 C294,62 274,104 270,152 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M332,104 Q308,116 286,100" fill="none" stroke="{c2}" stroke-width="11" stroke-linecap="round"/>',
            # Poised seated feline hind haunches with glowing oval moon rings!
            f'<path d="M188,296 C158,322 158,376 196,396 L246,396 L242,320 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<ellipse cx="188" cy="352" rx="14" ry="20" fill="none" stroke="{c2}" stroke-width="7.5"/>',
            f'<path d="M324,296 C354,322 354,376 316,396 L266,396 L270,320 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<ellipse cx="324" cy="352" rx="14" ry="20" fill="none" stroke="{c2}" stroke-width="7.5"/>',
            # Sleek nocturnal torso & poised front legs
            f'<path d="M214,244 C198,284 202,356 226,398 L286,398 C310,356 314,284 298,244 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M224,306 L216,404 C216,412 246,412 248,402 L250,316 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M288,306 L296,404 C296,412 266,412 264,402 L262,316 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Glowing leg rings on front shoulders
            f'<ellipse cx="232" cy="330" rx="11" ry="15" fill="none" stroke="{c2}" stroke-width="6.5"/>',
            f'<ellipse cx="280" cy="330" rx="11" ry="15" fill="none" stroke="{c2}" stroke-width="6.5"/>',
            # Sleek feline head + unmistakable glowing circular forehead moon-ring!
            f'<path d="M194,196 C194,152 222,134 256,134 C290,134 318,152 318,196 C318,236 290,258 256,258 C222,258 194,236 194,196 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(228, 152, 20, 9, -20, 0.22),
            f'<circle cx="256" cy="172" r="16" fill="none" stroke="{c2}" stroke-width="8"/>',
            # Piercing crimson (shiny: golden-amber!) fierce nocturnal eyes + calm feline muzzle
            *fierce_eyes(224, 288, 204, w=28, h=17, iris=eye, sclera=eye),
            f'<path d="M244,232 Q256,240 268,232" fill="none" stroke="{c3}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 198:  # Murkrow: mischievous witch-hat crow (shiny: royal purple!) + wide pointed feather hat + broomstick tail + golden beak
        s += [
            # Iconic broomstick-shaped spiked tail feathers sticking out behind right!
            f'<path d="M312,334 L410,308 L390,336 L418,358 L382,366 L396,386 L306,360 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<line x1="336" y1="340" x2="352" y2="364" stroke="{eye}" stroke-width="9" stroke-linecap="round"/>',
            # Perched sharp yellow crow talons
            f'<path d="M222,366 L210,404 M196,408 L234,408 M210,404 L214,418" stroke="{c2}" stroke-width="9" stroke-linecap="round"/>',
            f'<path d="M286,366 L298,404 M274,408 L312,408 M298,404 L294,418" stroke="{c2}" stroke-width="9" stroke-linecap="round"/>',
            # Jaunty fanned feathered crow wings on both flanks!
            f'<path d="M196,264 C134,254 96,288 108,334 C134,344 166,340 198,324 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M118,312 L168,308 M124,330 L174,322" stroke="{c3}" stroke-width="5" stroke-linecap="round"/>',
            f'<path d="M316,264 C378,254 416,288 404,334 C378,344 346,340 314,324 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M394,312 L344,308 M388,330 L338,322" stroke="{c3}" stroke-width="5" stroke-linecap="round"/>',
            # Plump crow torso with ruffled jagged neck collar!
            f'<ellipse cx="256" cy="316" rx="68" ry="64" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M194,264 L214,292 L236,270 L256,298 L276,270 L298,292 L318,264 Z" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Round crow head + unmistakable WIDE-BRIMMED POINTED WITCH-HAT FEATHER CREST!
            f'<circle cx="256" cy="222" r="56" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M138,184 C178,162 214,158 228,136 C244,96 274,72 308,82 C292,108 296,136 312,158 C340,164 366,172 378,188 C332,202 180,202 138,184 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M210,164 Q256,174 304,164" fill="none" stroke="{c3}" stroke-width="7" stroke-linecap="round"/>',
            cel_highlight(246, 118, 20, 9, -28, 0.24),
            # Sly mischievous crimson eyes + sharp curved golden crow beak!
            *fierce_eyes(228, 284, 218, w=28, h=16, iris=eye, sclera="#fef08a"),
            f'<path d="M236,232 Q256,222 276,232 Q272,258 256,268 Q240,258 236,232 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M242,244 Q256,252 270,244" fill="none" stroke="{S}" stroke-width="4" stroke-linecap="round"/>',
        ]
        return s

    if dex == 199:  # Slowking: wise royal hippo-salamander + towering spiked Shellder crown with crimson ruby gem + striped royal collar ruff!
        s += [
            # Tapering pink (shiny: lavender) tail behind right
            f'<path d="M326,356 C378,360 416,332 414,296 C392,306 364,318 326,322 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Sturdy rounded feet with single white toe-claws
            f'<ellipse cx="204" cy="400" rx="38" ry="20" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="308" cy="400" rx="38" ry="20" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="180,410 188,396 196,410" fill="#f8fafc" stroke="{S}" stroke-width="3"/><polygon points="316,410 324,396 332,410" fill="#f8fafc" stroke="{S}" stroke-width="3"/>',
            # Plump dignified pink torso + cream striped belly!
            f'<ellipse cx="256" cy="328" rx="86" ry="74" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<ellipse cx="256" cy="342" rx="56" ry="52" fill="{eye}" stroke="{S}" stroke-width="5.5"/>',
            f'<path d="M206,336 Q256,348 306,336 M212,362 Q256,374 300,362" fill="none" stroke="{S}" stroke-width="4" opacity="0.38"/>',
            cel_shadow("M332,296 C348,338 326,386 264,400 C304,386 330,348 326,302 Z", 0.16),
            # Dignified gesturing arms
            f'<path d="M178,290 C134,296 118,326 138,346 C156,352 178,338 190,320 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M334,290 C378,296 394,326 374,346 C356,352 334,338 322,320 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Iconic wide pleated red-and-white (shiny: blue-and-white!) royal jester collar ruff!
            f'<path d="M158,266 Q182,296 206,274 Q230,304 256,280 Q282,304 306,274 Q330,296 354,266 L334,238 L178,238 Z" '
            f'fill="#f8fafc" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M180,256 L192,282 M224,258 L232,288 M288,258 L280,288 M332,256 L320,282" stroke="{c3}" stroke-width="11" stroke-linecap="round"/>',
            # Wise serene pink head + broad cream hippo muzzle!
            f'<ellipse cx="256" cy="204" rx="66" ry="52" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<ellipse cx="256" cy="228" rx="54" ry="28" fill="{eye}" stroke="{S}" stroke-width="6.5"/>',
            f'<path d="M220,232 Q256,246 292,232" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
            # Dreamy half-lidded wise eyes
            f'<ellipse cx="222" cy="196" rx="16" ry="15" fill="#ffffff" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="290" cy="196" rx="16" ry="15" fill="#ffffff" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="222" cy="198" r="6" fill="{S}"/><circle cx="290" cy="198" r="6" fill="{S}"/>',
            f'<path d="M204,190 L240,192 M272,192 L308,190" stroke="{c1}" stroke-width="9" stroke-linecap="round"/>',
            f'<path d="M204,192 L240,194 M272,194 L308,192" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
            # Towering spiked metallic-silver Shellder CROWN HELMET biting onto Slowking's head + glowing crimson ruby gem!
            f'<path d="M186,166 L172,126 L208,136 L220,90 L244,114 L256,66 L268,114 L292,90 L304,136 L340,126 L326,166 C296,178 216,178 186,166 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(242, 108, 16, 8, -20, 0.40),
            # Glowing crimson ruby jewel in center of Shellder crown!
            f'<circle cx="256" cy="144" r="17" fill="#dc2626" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="251" cy="139" r="5" fill="#ffffff" opacity="0.85"/>',
            # Cheeky Shellder eyes peeking on sides of crown
            f'<circle cx="212" cy="154" r="6" fill="{S}"/><circle cx="300" cy="154" r="6" fill="{S}"/>',
        ]
        return s

    if dex == 200:  # Misdreavus: floating eerie banshee-wisp + 4 sweeping magenta/gold-tipped wavy hair tendrils + glowing crimson pearl necklace!
        s += [
            # FOUR sweeping dynamic wavy banshee hair tendrils flaring outward with vibrant magenta (shiny: gold) tips!
            f'<path d="M204,200 C150,158 106,110 82,134 C94,174 134,202 184,224 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M126,134 C104,118 88,122 82,134 C92,162 114,182 142,196 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<path d="M308,200 C362,158 406,110 430,134 C418,174 378,202 328,224 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M386,134 C408,118 424,122 430,134 C420,162 398,182 370,196 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<path d="M196,246 C140,256 96,294 94,334 C128,334 166,306 202,276 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M138,278 C110,296 96,316 94,334 C120,334 146,318 168,298 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<path d="M316,246 C372,256 416,294 418,334 C384,334 346,306 310,276 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M374,278 C402,296 416,316 418,334 C392,334 366,318 344,298 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Wispy floating ghost-cloak lower body hem (ZERO limbs!)
            f'<path d="M204,264 C186,316 174,366 196,396 C214,376 232,398 256,408 C280,398 298,376 316,396 C338,366 326,316 308,264 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_shadow("M312,286 C332,332 328,374 302,394 C314,366 318,326 304,290 Z", 0.20),
            # Floating round banshee head + spiky crown hair tuft
            f'<path d="M226,144 L236,92 L256,126 L278,86 L288,144 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="204" r="68" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_highlight(232, 162, 22, 10, -20, 0.28),
            # Unmistakable necklace of 5 large glossy crimson (shiny: glowing orange!) pearl beads!
            f'<circle cx="204" cy="264" r="16" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="228" cy="282" r="17" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="256" cy="288" r="18" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="284" cy="282" r="17" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="308" cy="264" r="16" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="250" cy="282" r="5" fill="#ffffff" opacity="0.72"/><circle cx="222" cy="276" r="4.5" fill="#ffffff" opacity="0.72"/><circle cx="278" cy="276" r="4.5" fill="#ffffff" opacity="0.72"/>',
            # Glowing eerie yellow-sclera red-iris ghost eyes + mischievous banshee smirk!
            *fierce_eyes(226, 286, 202, w=32, h=19, iris=c3, sclera=eye),
            f'<path d="M232,234 Q244,244 256,236 Q268,244 280,234" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    return None
