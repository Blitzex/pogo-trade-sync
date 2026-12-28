"""Bespoke stylized-geometric SVG creature specs for Hoenn #252-#300 + regional forms."""
from __future__ import annotations
from typing import Dict, List

SPECIES_BATCH_252_300: Dict[int, dict] = {
    252: {"n": "Treecko",    "np": ("#1d3a22","#4ade80","#ef4444","#16a34a","#facc15"), "sp": ("#163838","#2dd4bf","#ef4444","#0d9488","#facc15"), "sc": 0.91},
    253: {"n": "Grovyle",    "np": ("#1a3820","#22c55e","#ef4444","#4ade80","#facc15"), "sp": ("#163838","#14b8a6","#dc2626","#5eead4","#facc15"), "sc": 0.96},
    254: {"n": "Sceptile",   "np": ("#183820","#16a34a","#ef4444","#facc15","#fde047"), "sp": ("#153838","#0d9488","#dc2626","#facc15","#fde047"), "sc": 1.00},
    255: {"n": "Torchic",    "np": ("#3d2414","#f97316","#facc15","#fde047","#1e293b"), "sp": ("#3a3114","#facc15","#f97316","#fb923c","#1e293b"), "sc": 0.90},
    256: {"n": "Combusken",  "np": ("#3d2214","#f97316","#facc15","#dc2626","#1e293b"), "sp": ("#3d1d16","#ea580c","#fde047","#b91c1c","#1e293b"), "sc": 0.96},
    257: {"n": "Blaziken",   "np": ("#3d1a18","#dc2626","#facc15","#fef3c7","#38bdf8"), "sp": ("#381418","#991b1b","#fde047","#fef3c7","#38bdf8"), "sc": 1.00},
    258: {"n": "Mudkip",     "np": ("#162f42","#38bdf8","#f97316","#bae6fd","#1e293b"), "sp": ("#2e1e3d","#a855f7","#f97316","#e9d5ff","#1e293b"), "sc": 0.90},
    259: {"n": "Marshtomp",  "np": ("#162c42","#38bdf8","#f97316","#1e293b","#0284c7"), "sp": ("#2c1e3d","#9333ea","#f97316","#1e293b","#a855f7"), "sc": 0.95},
    260: {"n": "Swampert",   "np": ("#152842","#2563eb","#f97316","#1e293b","#bae6fd"), "sp": ("#2a1c3d","#9333ea","#f97316","#1e293b","#e9d5ff"), "sc": 1.00},
    261: {"n": "Poochyena",  "np": ("#24262e","#64748b","#1e293b","#f43f5e","#facc15"), "sp": ("#3a3016","#eab308","#78350f","#f43f5e","#38bdf8"), "sc": 0.91},
    262: {"n": "Mightyena",  "np": ("#1e2028","#475569","#1e293b","#dc2626","#facc15"), "sp": ("#382c16","#ca8a04","#78350f","#dc2626","#38bdf8"), "sc": 0.99},
    263: {"n": "Zigzagoon",  "np": ("#36281c","#b87943","#fef3c7","#78350f","#1e293b"), "sp": ("#3d2416","#f97316","#fef3c7","#c2410c","#1e293b"), "sc": 0.91},
    264: {"n": "Linoone",    "np": ("#33281c","#f8fafc","#9a5b32","#78350f","#38bdf8"), "sp": ("#3d2416","#f8fafc","#ea580c","#c2410c","#38bdf8"), "sc": 0.97},
    265: {"n": "Wurmple",    "np": ("#3d1c22","#ef4444","#fef3c7","#facc15","#1e293b"), "sp": ("#2e1c3d","#a855f7","#fef3c7","#facc15","#1e293b"), "sc": 0.90},
    266: {"n": "Silcoon",    "np": ("#2c2e38","#f1f5f9","#cbd5e1","#e2e8f0","#dc2626"), "sp": ("#363420","#fef08a","#eab308","#fde047","#dc2626"), "sc": 0.92},
    267: {"n": "Beautifly",  "np": ("#382d16","#facc15","#ef4444","#38bdf8","#1e293b"), "sp": ("#3b2818","#fde047","#f97316","#ec4899","#1e293b"), "sc": 0.98},
    268: {"n": "Cascoon",    "np": ("#2e1e3d","#c084fc","#9333ea","#e9d5ff","#dc2626"), "sp": ("#1e3a20","#4ade80","#22c55e","#bbf7d0","#dc2626"), "sc": 0.92},
    269: {"n": "Dustox",     "np": ("#263820","#4ade80","#ef4444","#facc15","#9333ea"), "sp": ("#383018","#ca8a04","#f97316","#facc15","#7e22ce"), "sc": 0.98},
    270: {"n": "Lotad",      "np": ("#1c3824","#22c55e","#2563eb","#facc15","#1e293b"), "sp": ("#1c3834","#14b8a6","#4338ca","#facc15","#1e293b"), "sc": 0.91},
    271: {"n": "Lombre",     "np": ("#1c3822","#22c55e","#0d9488","#ef4444","#1e293b"), "sp": ("#263820","#4ade80","#7c3aed","#ef4444","#1e293b"), "sc": 0.95},
    272: {"n": "Ludicolo",   "np": ("#26381c","#facc15","#22c55e","#78350f","#f97316"), "sp": ("#1a3832","#fde047","#14b8a6","#1e3a8a","#f97316"), "sc": 1.00},
    273: {"n": "Seedot",     "np": ("#332518","#9a5b32","#cbd5e1","#78350f","#1e293b"), "sp": ("#3d1f18","#b91c1c","#cbd5e1","#7f1d1d","#1e293b"), "sc": 0.90},
    274: {"n": "Nuzleaf",    "np": ("#332518","#b87943","#22c55e","#fef3c7","#1e293b"), "sp": ("#3d1f18","#dc2626","#22c55e","#fef3c7","#1e293b"), "sc": 0.95},
    275: {"n": "Shiftry",    "np": ("#2e241b","#9a5b32","#f8fafc","#22c55e","#dc2626"), "sp": ("#3d1e1c","#dc2626","#f8fafc","#22c55e","#facc15"), "sc": 1.00},
    276: {"n": "Taillow",    "np": ("#182640","#1e3a8a","#dc2626","#f8fafc","#facc15"), "sp": ("#1b3824","#16a34a","#f97316","#f8fafc","#facc15"), "sc": 0.91},
    277: {"n": "Swellow",    "np": ("#172540","#1e3a8a","#dc2626","#f8fafc","#facc15"), "sp": ("#1a3822","#16a34a","#22c55e","#f8fafc","#facc15"), "sc": 0.99},
    278: {"n": "Wingull",    "np": ("#182f42","#f8fafc","#38bdf8","#facc15","#1e293b"), "sp": ("#1c3824","#f8fafc","#22c55e","#facc15","#1e293b"), "sc": 0.92},
    279: {"n": "Pelipper",   "np": ("#1a2e42","#f8fafc","#facc15","#38bdf8","#1e293b"), "sp": ("#1c3824","#f8fafc","#facc15","#22c55e","#1e293b"), "sc": 0.99},
    280: {"n": "Ralts",      "np": ("#1c3a24","#f8fafc","#4ade80","#ef4444","#1e293b"), "sp": ("#162f42","#f8fafc","#38bdf8","#f97316","#1e293b"), "sc": 0.90},
    281: {"n": "Kirlia",     "np": ("#1c3a24","#f8fafc","#4ade80","#ef4444","#1e293b"), "sp": ("#162f42","#f8fafc","#38bdf8","#f97316","#1e293b"), "sc": 0.95},
    282: {"n": "Gardevoir",  "np": ("#1b3824","#f8fafc","#4ade80","#ef4444","#16a34a"), "sp": ("#162e42","#f8fafc","#38bdf8","#f97316","#0284c7"), "sc": 1.00},
    283: {"n": "Surskit",    "np": ("#162f42","#38bdf8","#facc15","#f472b6","#1e293b"), "sp": ("#1f202c","#334155","#facc15","#f472b6","#1e293b"), "sc": 0.90},
    284: {"n": "Masquerain", "np": ("#262838","#cbd5e1","#f97316","#1e293b","#ef4444"), "sp": ("#1e3824","#4ade80","#f97316","#1e293b","#ef4444"), "sc": 0.99},
    285: {"n": "Shroomish",  "np": ("#28381c","#fef3c7","#22c55e","#16a34a","#1e293b"), "sp": ("#3d2018","#fef3c7","#f97316","#ea580c","#1e293b"), "sc": 0.90},
    286: {"n": "Breloom",    "np": ("#1d3a20","#22c55e","#fef3c7","#ef4444","#1e293b"), "sp": ("#3d1d18","#ef4444","#fef3c7","#f97316","#1e293b"), "sc": 0.98},
    287: {"n": "Slakoth",    "np": ("#36291c","#d9b382","#78350f","#f472b6","#1e293b"), "sp": ("#3b2232","#f9a8d4","#9333ea","#f472b6","#1e293b"), "sc": 0.92},
    288: {"n": "Vigoroth",   "np": ("#332422","#f8fafc","#dc2626","#9a5b32","#1e293b"), "sp": ("#38281c","#fef3c7","#f97316","#a86938","#1e293b"), "sc": 0.97},
    289: {"n": "Slaking",    "np": ("#33261c","#b88456","#fef3c7","#f472b6","#1e293b"), "sp": ("#36281c","#c49a6c","#fef3c7","#f97316","#1e293b"), "sc": 1.00},
    290: {"n": "Nincada",    "np": ("#283424","#e2e8f0","#84cc16","#78350f","#1e293b"), "sp": ("#383018","#fef08a","#eab308","#78350f","#1e293b"), "sc": 0.90},
    291: {"n": "Ninjask",    "np": ("#382e14","#1e293b","#facc15","#e0f2fe","#dc2626"), "sp": ("#382614","#78350f","#facc15","#e0f2fe","#dc2626"), "sc": 0.97},
    292: {"n": "Shedinja",   "np": ("#382c1c","#d9a86c","#f8fafc","#facc15","#1e293b"), "sp": ("#38321c","#fde047","#f8fafc","#fef08a","#1e293b"), "sc": 0.96},
    293: {"n": "Whismur",    "np": ("#3d2434","#f9a8d4","#facc15","#f472b6","#1e293b"), "sp": ("#382236","#f472b6","#4ade80","#db2777","#1e293b"), "sc": 0.90},
    294: {"n": "Loudred",    "np": ("#242442","#6366f1","#facc15","#f472b6","#1e293b"), "sp": ("#2e1e42","#9333ea","#facc15","#4ade80","#1e293b"), "sc": 0.96},
    295: {"n": "Exploud",    "np": ("#242042","#6366f1","#facc15","#dc2626","#f8fafc"), "sp": ("#2b1d42","#9333ea","#facc15","#ec4899","#f8fafc"), "sc": 1.00},
    296: {"n": "Makuhita",   "np": ("#3a3014","#facc15","#1e293b","#ef4444","#0f172a"), "sp": ("#382418","#facc15","#dc2626","#ef4444","#0f172a"), "sc": 0.92},
    297: {"n": "Hariyama",   "np": ("#36281c","#fed7aa","#1e3a8a","#facc15","#f97316"), "sp": ("#2e1e3d","#fed7aa","#9333ea","#facc15","#f97316"), "sc": 1.00},
    298: {"n": "Azurill",    "np": ("#162a45","#3b82f6","#f8fafc","#f472b6","#1e293b"), "sp": ("#1e3a22","#22c55e","#f8fafc","#f472b6","#1e293b"), "sc": 0.89},
    299: {"n": "Nosepass",   "np": ("#1e2942","#60a5fa","#dc2626","#334155","#1e293b"), "sp": ("#3a3014","#facc15","#dc2626","#a16207","#1e293b"), "sc": 0.94},
    300: {"n": "Skitty",     "np": ("#3d2433","#f472b6","#fef3c7","#facc15","#1e293b"), "sp": ("#3d241c","#fb7185","#fef3c7","#facc15","#1e293b"), "sc": 0.90},
}

REGIONAL_OVERRIDES_252_300: Dict[str, dict] = {
    "f-263-galar": {"np": ("#1e2028","#f8fafc","#1e293b","#dc2626","#facc15"), "sp": ("#3d1c24","#dc2626","#f8fafc","#38bdf8","#facc15")},
    "f-264-galar": {"np": ("#1e2028","#f8fafc","#1e293b","#dc2626","#facc15"), "sp": ("#3d1c24","#dc2626","#38bdf8","#f8fafc","#facc15")},
}


def build_body_252_300(dex: int, c1: str, c2: str, c3: str, eye: str) -> List[str]:
    S = "#0f172a"
    s: List[str] = []

    if dex == 252:  # Treecko: cool emerald gecko + crimson belly + twin leafy tail + yellow eyes
        s += [
            f'<path d="M312,334 Q404,316 394,218 L348,256 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="246" cy="316" rx="60" ry="74" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="246" cy="322" rx="34" ry="52" fill="{c2}"/>',
            f'<ellipse cx="246" cy="186" rx="68" ry="54" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="218" cy="176" r="18" fill="{eye}" stroke="{S}" stroke-width="5"/><circle cx="274" cy="176" r="18" fill="{eye}" stroke="{S}" stroke-width="5"/>',
            f'<rect x="216" y="164" width="5" height="24" fill="{S}"/><rect x="272" y="164" width="5" height="24" fill="{S}"/>',
        ]
    elif dex == 253:  # Grovyle: agile leaf-bladed raptor + sweeping head leaf + wrist leaves
        s += [
            f'<path d="M256,144 Q336,68 408,116 Q336,158 276,162 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="184,264 102,226 146,296" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="328,264 410,226 366,296" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="306" rx="64" ry="82" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="316" rx="36" ry="56" fill="{c2}"/>',
            f'<polygon points="196,174 256,136 316,174 286,232 226,232" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="216,176 248,188 222,198" fill="{eye}" stroke="{S}" stroke-width="4"/><polygon points="296,176 264,188 290,198" fill="{eye}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 254:  # Sceptile: jungle dragon + pine-tree tail + glowing yellow back seeds + leaf blades
        s += [
            f'<polygon points="312,334 426,264 388,236 426,184 366,186 382,136 312,246" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<circle cx="294" cy="242" r="16" fill="{c3}" stroke="{S}" stroke-width="5"/><circle cx="308" cy="276" r="16" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="242" cy="306" rx="74" ry="88" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="196" y="256" width="92" height="24" rx="10" fill="{c2}"/>',
            f'<polygon points="184,166 242,126 300,166 276,226 208,226" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="204,174 236,186 210,196" fill="{eye}"/><polygon points="280,174 248,186 274,196" fill="{eye}"/>',
        ]
    elif dex == 255:  # Torchic: adorable orange fire chick + triple yellow crest + fluffy neck ruff
        s += [
            f'<polygon points="232,126 218,74 250,114 256,64 262,114 294,74 280,126" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="316" rx="72" ry="74" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="252" rx="76" ry="26" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="184" r="64" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="242,204 270,204 256,228" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="228" cy="184" r="11" fill="{eye}"/><circle cx="284" cy="184" r="11" fill="{eye}"/>',
            '<circle cx="225" cy="180" r="4" fill="#fff"/><circle cx="281" cy="180" r="4" fill="#fff"/>',
        ]
    elif dex == 256:  # Combusken: kickboxing fire rooster + triple swept crest + yellow upper plumage
        s += [
            f'<polygon points="222,136 256,68 290,136" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="316" rx="76" ry="82" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="236" rx="78" ry="44" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="176" r="54" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="242,196 270,196 256,224" fill="{c1}" stroke="{S}" stroke-width="5"/>',
            f'<polygon points="218,166 246,176 222,184" fill="{c3}"/><polygon points="294,166 266,176 290,184" fill="{c3}"/>',
        ]
    elif dex == 257:  # Blaziken: martial-arts fire hawk + sweeping white mane + V-crest + fiery wrists
        s += [
            f'<polygon points="232,126 196,56 256,104 316,56 280,126" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="174,174 256,126 338,174 358,296 256,264 154,296" fill="{c3}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="316" rx="68" ry="86" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="174" r="52" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="216,164 246,174 222,184" fill="{eye}"/><polygon points="296,164 266,174 290,184" fill="{eye}"/>',
            f'<polygon points="116,274 154,236 168,296 128,316" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="396,274 358,236 344,296 384,316" fill="{c2}" stroke="{S}" stroke-width="7"/>',
        ]
    elif dex == 258:  # Mudkip: cute cyan mudfish + tall head fin + spiky orange cheek gills + tail fin
        s += [
            f'<polygon points="236,136 256,64 276,136" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="184,218 122,196 146,226 122,256 184,242" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="328,218 390,196 366,226 390,256 328,242" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="322" rx="76" ry="68" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="336" rx="52" ry="42" fill="{c3}"/>',
            f'<circle cx="256" cy="204" r="68" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="226" cy="196" r="11" fill="{eye}"/><circle cx="286" cy="196" r="11" fill="{eye}"/>',
            '<circle cx="223" cy="192" r="4" fill="#fff"/><circle cx="283" cy="192" r="4" fill="#fff"/>',
        ]
    elif dex == 259:  # Marshtomp: sturdy blue mud-skipper + tall dorsal crest + bright orange cheek fins
        s += [
            f'<polygon points="232,126 256,62 280,126" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="182,196 124,182 144,214 126,242 184,226" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="330,196 388,182 368,214 386,242 328,226" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="256" cy="316" rx="84" ry="82" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="326" rx="54" ry="52" fill="{c2}"/>',
            f'<circle cx="256" cy="196" r="64" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="226" cy="188" r="12" fill="{c2}" stroke="{S}" stroke-width="4"/><circle cx="286" cy="188" r="12" fill="{c2}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 260:  # Swampert: muscular cobalt amphibian + twin head fins + orange arm armor & cheek spikes
        s += [
            f'<polygon points="204,136 168,68 238,126" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="308,136 344,68 274,126" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="306" rx="108" ry="92" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="322" rx="72" ry="62" fill="{eye}"/>',
            f'<ellipse cx="256" cy="186" rx="74" ry="56" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="182,188 124,182 146,214 128,236 186,222" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="330,188 388,182 366,214 384,236 326,222" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="226" cy="176" r="12" fill="{c2}"/><circle cx="286" cy="176" r="12" fill="{c2}"/>',
        ]
    elif dex == 261:  # Poochyena: fierce gray hyena pup + dark mask & bushy tail + yellow eyes
        s += [
            f'<polygon points="324,284 408,216 392,316" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<rect x="168" y="256" width="176" height="106" rx="46" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="196,162 164,96 232,144" fill="{c1}" stroke="{S}" stroke-width="8"/><polygon points="316,162 348,96 280,144" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="196" r="62" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="214" rx="52" ry="34" fill="{c2}"/>',
            f'<polygon points="218,188 246,198 222,206" fill="{eye}"/><polygon points="294,188 266,198 290,206" fill="{eye}"/>',
            f'<circle cx="256" cy="222" r="9" fill="{c3}"/>',
        ]
    elif dex == 262:  # Mightyena: sleek dark-maned hyena wolf + glowing red-and-yellow eyes + jagged mane
        s += [
            f'<polygon points="164,226 256,136 348,226 364,336 148,336" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="196,154 162,82 232,136" fill="{c1}" stroke="{S}" stroke-width="8"/><polygon points="316,154 350,82 280,136" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="186" r="58" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="216,178 246,188 220,198" fill="{c3}"/><polygon points="296,178 266,188 292,198" fill="{c3}"/>',
            f'<rect x="184" y="336" width="34" height="68" rx="12" fill="{c2}" stroke="{S}" stroke-width="8"/><rect x="294" y="336" width="34" height="68" rx="12" fill="{c2}" stroke="{S}" stroke-width="8"/>',
        ]
    elif dex == 263:  # Zigzagoon: recognizable jagged-furred raccoon quadruped + zigzag saddle bands + bandit mask + spiky tail
        s += [
            # Spiky jagged raccoon tail curving up on the right
            f'<polygon points="326,312 418,224 396,274 434,274 374,336 392,356 322,356" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="354,312 404,256 392,292 364,332" fill="{c2}"/>',
            # Sturdy four-legged raccoon body with spiky fur silhouette
            f'<ellipse cx="268" cy="316" rx="94" ry="64" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            # Iconic zigzag cream fur bands across the back
            f'<polygon points="212,262 248,308 282,256 318,306 344,274 344,344 310,362 278,318 244,362 204,340" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Four little clawed paws
            f'<rect x="190" y="352" width="32" height="44" rx="14" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<rect x="296" y="352" width="32" height="44" rx="14" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            # Pointed raccoon ears
            f'<polygon points="146,204 114,132 186,166" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="244,174 268,118 278,194" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Spiky-cheeked raccoon head facing 3/4 left
            f'<polygon points="104,256 146,192 206,168 270,196 284,264 236,304 156,304" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Signature zigzag bandit mask around eyes + nose
            f'<polygon points="128,236 168,208 216,232 252,208 264,248 214,268 164,256" fill="{c1}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<circle cx="166" cy="236" r="12" fill="#ffffff" stroke="{S}" stroke-width="4"/><circle cx="166" cy="236" r="5" fill="{eye}"/>',
            f'<circle cx="228" cy="236" r="12" fill="#ffffff" stroke="{S}" stroke-width="4"/><circle cx="228" cy="236" r="5" fill="{eye}"/>',
            f'<ellipse cx="122" cy="264" rx="12" ry="9" fill="{c3}" stroke="{S}" stroke-width="5"/>',
        ]
    elif dex == 264:  # Linoone: sleek darting ferret/badger + bold arrow head-stripe + swept back ears + racing tail
        s += [
            # Long streamlined cream tail trailing right with brown tip
            f'<path d="M326,326 C386,326 426,274 446,242 C416,286 392,354 322,358 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Elongated low-slung sprinting ferret body
            f'<path d="M126,316 C126,246 216,232 346,262 C386,272 396,348 336,364 L172,368 C134,368 126,344 126,316 Z" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            # Iconic bold horizontal brown racing stripe along the body
            f'<path d="M164,274 L356,282 L374,316 L154,312 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Running legs
            f'<rect x="164" y="348" width="38" height="44" rx="16" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<rect x="292" y="346" width="40" height="46" rx="16" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            # Swept-back aerodynamic ears
            f'<polygon points="184,196 254,142 244,212" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="146,186 196,134 202,196" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Sharp wedge-shaped badger/ferret head + signature forehead arrow stripe
            f'<polygon points="82,256 146,184 234,192 252,254 196,292 124,284" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="116,216 218,196 226,226 112,240" fill="{c2}"/>',
            # Fierce blue eyes + pointed snout nose
            f'<polygon points="142,244 176,236 168,258" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            f'<polygon points="204,244 234,238 224,260" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="88" cy="258" r="10" fill="{S}"/>',
        ]
    elif dex == 265:  # Wurmple: segmented red caterpillar + yellow tail spikes + cream underbelly
        for cx, cy, r in ((344, 336, 38), (296, 326, 44), (242, 306, 48), (196, 266, 52)):
            s += [f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{c1}" stroke="{S}" stroke-width="8"/>']
        s += [
            f'<polygon points="184,218 164,162 212,204" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="366,316 416,284 384,344" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="176" cy="256" r="14" fill="{c3}" stroke="{S}" stroke-width="4"/><circle cx="176" cy="256" r="5" fill="{eye}"/>',
        ]
    elif dex == 266:  # Silcoon: white silken cocoon wrapped with geometric threads + peering crimson eye
        s += [
            f'<ellipse cx="256" cy="264" rx="116" ry="126" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M156,226 Q256,196 356,226 M148,296 Q256,336 364,296" fill="none" stroke="{c2}" stroke-width="10"/>',
            f'<rect x="196" y="236" width="120" height="44" rx="18" fill="{S}"/>',
            f'<circle cx="228" cy="258" r="12" fill="{eye}"/><circle cx="284" cy="258" r="12" fill="{eye}"/>',
        ]
    elif dex == 267:  # Beautifly: vibrant yellow/red/blue stained-glass butterfly wings
        s += [
            f'<polygon points="244,242 92,104 118,266 238,284" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="268,242 420,104 394,266 274,284" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<circle cx="148" cy="186" r="24" fill="{c2}"/><circle cx="364" cy="186" r="24" fill="{c2}"/>',
            f'<circle cx="164" cy="242" r="18" fill="{c3}"/><circle cx="348" cy="242" r="18" fill="{c3}"/>',
            f'<ellipse cx="256" cy="276" rx="28" ry="86" fill="{eye}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="176" r="34" fill="#cbd5e1" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="242" cy="172" r="9" fill="{c3}"/><circle cx="270" cy="172" r="9" fill="{c3}"/>',
        ]
    elif dex == 268:  # Cascoon: lavender spiked silken cocoon + crimson slit eyes
        s += [
            f'<ellipse cx="256" cy="264" rx="116" ry="126" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M156,226 Q256,256 356,226 M156,306 Q256,276 356,306" fill="none" stroke="{c2}" stroke-width="10"/>',
            f'<rect x="196" y="236" width="120" height="44" rx="18" fill="{S}"/>',
            f'<polygon points="212,248 246,258 216,268" fill="{eye}"/><polygon points="300,248 266,258 296,268" fill="{eye}"/>',
        ]
    elif dex == 269:  # Dustox: emerald-winged night moth with bright red & yellow rings + feathery antennae
        s += [
            f'<polygon points="244,242 88,128 116,296 238,296" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="268,242 424,128 396,296 274,296" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<circle cx="152" cy="204" r="26" fill="{c2}" stroke="{S}" stroke-width="5"/><circle cx="360" cy="204" r="26" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="256" cy="276" rx="34" ry="82" fill="{eye}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="184" r="36" fill="{eye}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="240" cy="180" r="12" fill="{c3}"/><circle cx="272" cy="180" r="12" fill="{c3}"/>',
        ]
    elif dex == 270:  # Lotad: flat emerald lily-pad hat resting over cute cobalt body + yellow duck bill
        s += [
            f'<ellipse cx="256" cy="284" rx="88" ry="64" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="204" rx="136" ry="52" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="256,204 388,186 388,222" fill="{S}"/>',
            f'<circle cx="222" cy="276" r="10" fill="{eye}"/><circle cx="290" cy="276" r="10" fill="{eye}"/>',
            f'<ellipse cx="256" cy="306" rx="28" ry="14" fill="{c3}" stroke="{S}" stroke-width="5"/>',
        ]
    elif dex == 271:  # Lombre: cheerful lily-pad kappa + big red grinning beak + green arms
        s += [
            f'<ellipse cx="256" cy="144" rx="116" ry="38" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="284" rx="92" ry="102" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="242" rx="48" ry="22" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="224" cy="204" r="12" fill="{eye}"/><circle cx="288" cy="204" r="12" fill="{eye}"/>',
        ]
    elif dex == 272:  # Ludicolo: festive dancing sombrero-pineapple duck + shaggy yellow poncho
        s += [
            f'<ellipse cx="256" cy="126" rx="134" ry="42" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="296" rx="116" ry="112" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="222" rx="64" ry="44" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="222,232 290,232 256,262" fill="{eye}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="232" cy="204" r="10" fill="{S}"/><circle cx="280" cy="204" r="10" fill="{S}"/>',
        ]
    elif dex == 273:  # Seedot: glossy brown acorn + silver cap + wide surprised eyes
        s += [
            f'<rect x="242" y="96" width="28" height="44" rx="10" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="256" cy="284" rx="96" ry="104" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M154,232 C154,132 358,132 358,232 Z" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="222" cy="284" r="16" fill="#fff" stroke="{S}" stroke-width="5"/><circle cx="290" cy="284" r="16" fill="#fff" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="222" cy="284" r="6" fill="{eye}"/><circle cx="290" cy="284" r="6" fill="{eye}"/>',
        ]
    elif dex == 274:  # Nuzleaf: mischievous forest tengu + head leaf + pointed long nose
        s += [
            f'<ellipse cx="256" cy="108" rx="26" ry="52" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="316" rx="76" ry="76" fill="{c3}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="196" r="64" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="244,196 268,196 256,246" fill="{c1}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="226" cy="186" r="11" fill="#fff" stroke="{S}" stroke-width="4"/><circle cx="286" cy="186" r="11" fill="#fff" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 275:  # Shiftry: wind-god tengu + billowing white mane + huge triple-leaf fan hands
        s += [
            f'<path d="M154,196 C142,88 370,88 358,196 L388,326 L124,326 Z" fill="{c2}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<ellipse cx="114" cy="276" rx="54" ry="38" fill="{c3}" stroke="{S}" stroke-width="8"/><ellipse cx="398" cy="276" rx="54" ry="38" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="212" r="56" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="242,216 270,216 256,262" fill="{c1}" stroke="{S}" stroke-width="6"/>',
            f'<polygon points="216,196 246,206 220,214" fill="{eye}"/><polygon points="296,196 266,206 292,214" fill="{eye}"/>',
        ]
    elif dex == 276:  # Taillow: brisk navy swallow + crimson face mask & chest + forked tail
        s += [
            f'<polygon points="204,256 92,174 128,284 204,296" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="308,256 420,174 384,284 308,296" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="296" rx="68" ry="82" fill="{c3}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="186" r="56" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="212" rx="44" ry="30" fill="{c2}"/>',
            f'<polygon points="242,204 270,204 256,228" fill="{eye}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="230" cy="182" r="9" fill="{S}"/><circle cx="282" cy="182" r="9" fill="{S}"/>',
        ]
    elif dex == 277:  # Swellow: razor-winged navy jet-swallow + twin forked tail + proud crimson crest
        s += [
            f'<polygon points="222,242 74,136 108,274 204,296" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="290,242 438,136 404,274 308,296" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="296" rx="62" ry="84" fill="{c3}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="174" r="50" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="204" rx="44" ry="26" fill="{c2}"/>',
            f'<polygon points="242,192 270,192 256,220" fill="{eye}" stroke="{S}" stroke-width="5"/>',
        ]
    elif dex == 278:  # Wingull: crisp white gull with sweeping cyan-striped glider wings + yellow bill
        s += [
            f'<polygon points="214,264 72,174 114,276 204,296" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="298,264 440,174 398,276 308,296" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="102,216 144,236 128,268 88,242" fill="{c2}"/><polygon points="410,216 368,236 384,268 424,242" fill="{c2}"/>',
            f'<ellipse cx="256" cy="276" rx="58" ry="64" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="236,274 276,274 256,316" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="234" cy="252" r="8" fill="{eye}"/><circle cx="278" cy="252" r="8" fill="{eye}"/>',
        ]
    elif dex == 279:  # Pelipper: huge golden pelican bill pouch + blue head crest + white wings
        s += [
            f'<polygon points="196,246 86,184 116,306 196,306" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="316,246 426,184 396,306 316,306" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M168,214 L344,214 L326,356 C306,404 206,404 186,356 Z" fill="{c2}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<path d="M188,214 C188,126 324,126 324,214 Z" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="222,138 256,88 290,138" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="226" cy="184" r="10" fill="{eye}"/><circle cx="286" cy="184" r="10" fill="{eye}"/>',
        ]
    elif dex == 280:  # Ralts: serene white sprite + emerald bowl-cut helmet + crimson emotion horns
        s += [
            f'<path d="M196,386 L222,256 L290,256 L316,386 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="196" r="64" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M188,204 C188,116 324,116 324,204 Z" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="242,148 256,88 270,148" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
        ]
    elif dex == 281:  # Kirlia: graceful ballerina sprite + green pigtails + crimson hairpin horns
        s += [
            f'<path d="M174,386 L216,256 L296,256 L338,386 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="184" r="56" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M196,196 C196,112 316,112 316,196 Z" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="184,186 154,136 206,162" fill="{c3}" stroke="{S}" stroke-width="6"/><polygon points="328,186 358,136 306,162" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="234" cy="196" r="8" fill="{c3}"/><circle cx="278" cy="196" r="8" fill="{c3}"/>',
        ]
    elif dex == 282:  # Gardevoir: elegant flowing white gown + emerald inner dress + crimson chest fin
        s += [
            f'<path d="M148,404 L214,232 L298,232 L364,404 Z" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="214,404 256,284 298,404" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="244,232 256,296 268,232" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="164" r="52" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M196,174 C196,96 316,96 316,174 C316,204 296,222 284,186 L228,186 C216,222 196,204 196,174 Z" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="236" cy="176" r="8" fill="{c3}"/><circle cx="276" cy="176" r="8" fill="{c3}"/>',
        ]
    elif dex == 283:  # Surskit: cyan pond-skater droplet + yellow top bead + 4 delicate water legs
        s += [
            f'<path d="M188,316 L112,386 M228,334 L176,404 M284,334 L336,404 M324,316 L400,386" stroke="{eye}" stroke-width="10" stroke-linecap="round"/>',
            f'<path d="M256,126 C324,186 344,274 326,326 C296,356 216,356 186,326 C168,274 188,186 256,126 Z" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="116" r="22" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="212" cy="276" r="14" fill="{c3}"/><circle cx="300" cy="276" r="14" fill="{c3}"/>',
            f'<circle cx="228" cy="252" r="9" fill="{eye}"/><circle cx="284" cy="252" r="9" fill="{eye}"/>',
        ]
    elif dex == 284:  # Masquerain: giant intimidating eye-spotted antennae wings + sleek silver body
        s += [
            f'<ellipse cx="148" cy="196" rx="84" ry="62" transform="rotate(-18 148 196)" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="364" cy="196" rx="84" ry="62" transform="rotate(18 364 196)" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="148" cy="196" rx="44" ry="30" fill="{c2}" stroke="{S}" stroke-width="6"/><circle cx="148" cy="196" r="14" fill="{c3}"/>',
            f'<ellipse cx="364" cy="196" rx="44" ry="30" fill="{c2}" stroke="{S}" stroke-width="6"/><circle cx="364" cy="196" r="14" fill="{c3}"/>',
            f'<ellipse cx="256" cy="296" rx="54" ry="74" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="236" cy="284" r="9" fill="{c3}"/><circle cx="276" cy="284" r="9" fill="{c3}"/>',
        ]
    elif dex == 285:  # Shroomish: grumpy cream/green spotted mushroom cap + furrowed frown
        s += [
            f'<ellipse cx="256" cy="296" rx="108" ry="88" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M138,266 C138,144 374,144 374,266 Q256,296 138,266 Z" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="196" cy="216" r="18" fill="{c2}"/><circle cx="316" cy="216" r="18" fill="{c2}"/>',
            f'<circle cx="222" cy="306" r="9" fill="{eye}"/><circle cx="290" cy="306" r="9" fill="{eye}"/>',
            f'<path d="M226,336 Q256,318 286,336" fill="none" stroke="{eye}" stroke-width="7" stroke-linecap="round"/>',
        ]
    elif dex == 286:  # Breloom: boxing mushroom kangaroo + red-capped dome + leafy collar + punch fists
        s += [
            f'<ellipse cx="256" cy="316" rx="76" ry="84" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="242" rx="84" ry="26" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="186" r="54" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M184,174 C184,88 328,88 328,174 Z" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="128" r="22" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="232" cy="186" r="9" fill="{eye}"/><circle cx="280" cy="186" r="9" fill="{eye}"/>',
        ]
    elif dex == 287:  # Slakoth: lounging tan sloth + brown face mask + pink nose + lazy eyes
        s += [
            f'<ellipse cx="256" cy="296" rx="126" ry="76" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="212" cy="284" rx="68" ry="52" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="188" cy="284" rx="18" ry="12" fill="{c2}"/><ellipse cx="236" cy="284" rx="18" ry="12" fill="{c2}"/>',
            f'<ellipse cx="212" cy="304" rx="16" ry="10" fill="{c3}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 288:  # Vigoroth: energetic white sloth brawler + wild red hair tuft + brown stripes
        s += [
            f'<polygon points="214,148 256,64 298,148" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="316" rx="84" ry="84" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="186" r="58" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="218,178 246,188 222,196" fill="{eye}"/><polygon points="294,178 266,188 290,196" fill="{eye}"/>',
            f'<rect x="122" y="256" width="46" height="84" rx="18" fill="{c1}" stroke="{S}" stroke-width="8"/><rect x="344" y="256" width="46" height="84" rx="18" fill="{c1}" stroke="{S}" stroke-width="8"/>',
        ]
    elif dex == 289:  # Slaking: colossal lounging gorilla-sloth + cream mane + pink nose
        s += [
            f'<ellipse cx="256" cy="316" rx="132" ry="88" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M164,256 C164,136 348,136 348,256 Z" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="212" r="58" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="236" rx="22" ry="14" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M214,204 L244,208 M298,204 L268,208" stroke="{eye}" stroke-width="8" stroke-linecap="round"/>',
        ]
    elif dex == 290:  # Nincada: armored silver/lime cicada nymph + digging front claws
        s += [
            f'<ellipse cx="256" cy="276" rx="108" ry="82" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M156,262 Q256,216 356,262" fill="none" stroke="{c2}" stroke-width="24"/>',
            f'<circle cx="212" cy="256" r="18" fill="{eye}"/><circle cx="300" cy="256" r="18" fill="{eye}"/>',
            f'<polygon points="154,336 116,386 184,366" fill="{c3}" stroke="{S}" stroke-width="7"/><polygon points="358,336 396,386 328,366" fill="{c3}" stroke="{S}" stroke-width="7"/>',
        ]
    elif dex == 291:  # Ninjask: speedster black-and-gold cicada ninja + translucent blur wings
        s += [
            f'<ellipse cx="144" cy="212" rx="92" ry="30" transform="rotate(-18 144 212)" fill="{c3}" opacity="0.85" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="368" cy="212" rx="92" ry="30" transform="rotate(18 368 212)" fill="{c3}" opacity="0.85" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="256" cy="284" rx="74" ry="88" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M196,264 Q256,226 316,264" fill="none" stroke="{c2}" stroke-width="22"/>',
            f'<circle cx="222" cy="242" r="18" fill="{eye}" stroke="{S}" stroke-width="5"/><circle cx="290" cy="242" r="18" fill="{eye}" stroke="{S}" stroke-width="5"/>',
        ]
    elif dex == 292:  # Shedinja: floating golden cicada husk + glowing angelic halo + dark eye slits
        s += [
            f'<ellipse cx="256" cy="96" rx="58" ry="18" fill="none" stroke="{c2}" stroke-width="12"/>',
            f'<polygon points="204,242 96,174 126,296 204,306" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="308,242 416,174 386,296 308,306" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="276" rx="74" ry="104" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="208,236 246,248 214,256" fill="{eye}"/><polygon points="304,236 266,248 298,256" fill="{eye}"/>',
        ]
    elif dex == 293:  # Whismur: cute pink sound bunny + big yellow "+" eyes + drooping flap ears
        s += [
            f'<ellipse cx="154" cy="186" rx="34" ry="64" transform="rotate(-24 154 186)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="358" cy="186" rx="34" ry="64" transform="rotate(24 358 186)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="264" r="98" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M214,242 L238,242 M226,230 L226,254 M274,242 L298,242 M286,230 L286,254" stroke="{eye}" stroke-width="8" stroke-linecap="round"/>',
            f'<circle cx="256" cy="296" r="18" fill="{c2}" stroke="{S}" stroke-width="5"/>',
        ]
    elif dex == 294:  # Loudred: indigo boombox beast + giant cylindrical speaker ears + wide roaring mouth
        s += [
            f'<circle cx="136" cy="196" r="46" fill="{c1}" stroke="{S}" stroke-width="9"/><circle cx="136" cy="196" r="24" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="376" cy="196" r="46" fill="{c1}" stroke="{S}" stroke-width="9"/><circle cx="376" cy="196" r="24" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="256" cy="276" rx="108" ry="104" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="306" rx="68" ry="44" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="222" cy="232" r="12" fill="{c2}"/><circle cx="290" cy="232" r="12" fill="{c2}"/>',
        ]
    elif dex == 295:  # Exploud: massive indigo pipe-organ monster + yellow tubes + roaring jaws
        s += [
            f'<rect x="114" y="126" width="38" height="114" rx="14" transform="rotate(-18 133 183)" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="360" y="126" width="38" height="114" rx="14" transform="rotate(18 379 183)" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="284" rx="118" ry="112" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="306" rx="84" ry="52" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="196,266 212,292 228,266" fill="{eye}"/><polygon points="284,266 300,292 316,266" fill="{eye}"/>',
            f'<polygon points="212,216 246,228 218,238" fill="{c3}"/><polygon points="300,216 266,228 294,238" fill="{c3}"/>',
        ]
    elif dex == 296:  # Makuhita: plump yellow punching-bag sumo + knotted topknot + red cheek circles
        s += [
            f'<polygon points="226,136 256,84 286,136" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="276" rx="108" ry="116" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="174" y="296" width="164" height="36" rx="12" fill="{c2}"/>',
            f'<circle cx="204" cy="242" r="22" fill="{c3}" stroke="{S}" stroke-width="5"/><circle cx="308" cy="242" r="22" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M218,222 L244,222 M268,222 L294,222" stroke="{eye}" stroke-width="8" stroke-linecap="round"/>',
        ]
    elif dex == 297:  # Hariyama: colossal sumo giant + navy mawashi + yellow loincloth + massive orange palms
        s += [
            f'<ellipse cx="256" cy="296" rx="118" ry="108" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M164,296 L348,296 L332,374 L180,374 Z" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="176" r="56" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="116" cy="284" r="46" fill="{eye}" stroke="{S}" stroke-width="9"/><circle cx="396" cy="284" r="46" fill="{eye}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="222,166 248,176 226,184" fill="{S}"/><polygon points="290,166 264,176 286,184" fill="{S}"/>',
        ]
    elif dex == 298:  # Azurill: tiny blue mouse perched on oversized bouncy blue tail ball
        s += [
            f'<circle cx="316" cy="348" r="68" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="176" cy="148" r="38" fill="{c1}" stroke="{S}" stroke-width="8"/><circle cx="296" cy="148" r="38" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="176" cy="148" r="20" fill="{c3}"/><circle cx="296" cy="148" r="20" fill="{c3}"/>',
            f'<circle cx="236" cy="232" r="76" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="208" cy="222" r="10" fill="{eye}"/><circle cx="264" cy="222" r="10" fill="{eye}"/>',
        ]
    elif dex == 299:  # Nosepass: moai compass-stone statue + giant glowing crimson magnetic nose
        s += [
            f'<polygon points="168,144 344,144 366,374 146,374" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="256,196 312,316 200,316" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<circle cx="204" cy="212" r="12" fill="{eye}"/><circle cx="308" cy="212" r="12" fill="{eye}"/>',
        ]
    elif dex == 300:  # Skitty: playful pink crescent-headed kitten + pom-pom pin tail + happy squint
        s += [
            f'<path d="M312,334 Q404,316 394,218" fill="none" stroke="{c1}" stroke-width="18" stroke-linecap="round"/>',
            f'<circle cx="394" cy="204" r="28" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="256" cy="316" rx="68" ry="68" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="196" r="68" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M196,216 Q256,266 316,216 Z" fill="{c2}"/>',
            f'<path d="M214,204 Q228,192 242,204 M270,204 Q284,192 298,204" fill="none" stroke="{eye}" stroke-width="7" stroke-linecap="round"/>',
        ]
    return s
