"""Bespoke stylized-geometric SVG creature specs for Hoenn #351-#386 + Castform/Deoxys forms."""
from __future__ import annotations
from typing import Dict, List

SPECIES_BATCH_351_386: Dict[int, dict] = {
    351: {"n": "Castform",   "np": ("#262933","#cbd5e1","#f8fafc","#94a3b8","#1e293b"), "sp": ("#2d2238","#d8b4fe","#f8fafc","#c084fc","#1e293b"), "sc": 0.92},
    352: {"n": "Kecleon",    "np": ("#1d3a22","#4ade80","#ef4444","#facc15","#1e293b"), "sp": ("#1d3a22","#4ade80","#38bdf8","#facc15","#1e293b"), "sc": 0.94},
    353: {"n": "Shuppet",    "np": ("#222436","#475569","#38bdf8","#334155","#facc15"), "sp": ("#163838","#0d9488","#5eead4","#115e59","#facc15"), "sc": 0.92},
    354: {"n": "Banette",    "np": ("#20222e","#334155","#facc15","#ec4899","#f8fafc"), "sp": ("#182640","#1e3a8a","#facc15","#ec4899","#f8fafc"), "sc": 0.98},
    355: {"n": "Duskull",    "np": ("#1f2029","#1e293b","#f8fafc","#dc2626","#ef4444"), "sp": ("#3d1c24","#b91c1c","#f8fafc","#facc15","#ef4444"), "sc": 0.92},
    356: {"n": "Dusclops",   "np": ("#24242c","#475569","#cbd5e1","#dc2626","#ef4444"), "sp": ("#3d1c24","#b91c1c","#fecaca","#facc15","#ef4444"), "sc": 0.99},
    357: {"n": "Tropius",    "np": ("#1f381e","#9a5b32","#22c55e","#facc15","#1e293b"), "sp": ("#29381c","#ca8a04","#84cc16","#fde047","#1e293b"), "sc": 1.00},
    358: {"n": "Chimecho",   "np": ("#182e42","#bae6fd","#ef4444","#facc15","#1e293b"), "sp": ("#1d3826","#86efac","#f97316","#facc15","#1e293b"), "sc": 0.94},
    359: {"n": "Absol",      "np": ("#222633","#f8fafc","#1e293b","#dc2626","#cbd5e1"), "sp": ("#3d2024","#f8fafc","#dc2626","#f97316","#fecaca"), "sc": 1.00},
    360: {"n": "Wynaut",     "np": ("#162f42","#38bdf8","#1e293b","#0284c7","#ffffff"), "sp": ("#3d2036","#ec4899","#1e293b","#db2777","#ffffff"), "sc": 0.89},
    361: {"n": "Snorunt",    "np": ("#382c16","#facc15","#f97316","#1e293b","#38bdf8"), "sp": ("#162f42","#38bdf8","#f97316","#1e293b","#bae6fd"), "sc": 0.91},
    362: {"n": "Glalie",     "np": ("#222838","#cbd5e1","#1e293b","#38bdf8","#f8fafc"), "sp": ("#262433","#cbd5e1","#1e293b","#dc2626","#f8fafc"), "sc": 0.98},
    363: {"n": "Spheal",     "np": ("#182c45","#60a5fa","#fef3c7","#f8fafc","#1e293b"), "sp": ("#2e1e3d","#c084fc","#fef3c7","#f8fafc","#1e293b"), "sc": 0.92},
    364: {"n": "Sealeo",     "np": ("#162c45","#38bdf8","#f8fafc","#fef3c7","#1e293b"), "sp": ("#2c1c3d","#a855f7","#f8fafc","#fef3c7","#1e293b"), "sc": 0.96},
    365: {"n": "Walrein",    "np": ("#162845","#2563eb","#f8fafc","#e2e8f0","#1e293b"), "sp": ("#2b1a40","#9333ea","#f8fafc","#e2e8f0","#1e293b"), "sc": 1.00},
    366: {"n": "Clamperl",   "np": ("#162d42","#38bdf8","#f472b6","#0284c7","#1e293b"), "sp": ("#2b1e40","#9333ea","#f472b6","#7e22ce","#1e293b"), "sc": 0.91},
    367: {"n": "Huntail",    "np": ("#162c45","#38bdf8","#f97316","#f8fafc","#1e293b"), "sp": ("#1e3824","#4ade80","#f97316","#f8fafc","#1e293b"), "sc": 0.98},
    368: {"n": "Gorebyss",   "np": ("#3d2434","#f472b6","#a855f7","#fce7f3","#1e293b"), "sp": ("#3a3114","#facc15","#38bdf8","#fef08a","#1e293b"), "sc": 0.98},
    369: {"n": "Relicanth",  "np": ("#332820","#a8794b","#dc2626","#d6d3d1","#1e293b"), "sp": ("#182d42","#60a5fa","#dc2626","#e2e8f0","#1e293b"), "sc": 0.97},
    370: {"n": "Luvdisc",    "np": ("#3d2232","#f472b6","#fbcfe8","#f43f5e","#1e293b"), "sp": ("#3a3114","#facc15","#fef08a","#f59e0b","#1e293b"), "sc": 0.92},
    371: {"n": "Bagon",      "np": ("#162c45","#38bdf8","#cbd5e1","#facc15","#1e293b"), "sp": ("#1e3a20","#4ade80","#cbd5e1","#facc15","#1e293b"), "sc": 0.91},
    372: {"n": "Shelgon",    "np": ("#282c36","#f1f5f9","#cbd5e1","#334155","#facc15"), "sp": ("#203822","#bbf7d0","#4ade80","#334155","#facc15"), "sc": 0.96},
    373: {"n": "Salamence",  "np": ("#162a45","#2563eb","#dc2626","#fef3c7","#facc15"), "sp": ("#1d3a20","#22c55e","#f97316","#fef3c7","#facc15"), "sc": 1.00},
    374: {"n": "Beldum",     "np": ("#162a45","#3b82f6","#cbd5e1","#dc2626","#1e293b"), "sp": ("#2c2e36","#e2e8f0","#facc15","#dc2626","#1e293b"), "sc": 0.91},
    375: {"n": "Metang",     "np": ("#162845","#2563eb","#cbd5e1","#dc2626","#1e293b"), "sp": ("#2c2e36","#e2e8f0","#facc15","#dc2626","#1e293b"), "sc": 0.97},
    376: {"n": "Metagross",  "np": ("#162845","#2563eb","#e2e8f0","#dc2626","#94a3b8"), "sp": ("#2a2d36","#e2e8f0","#facc15","#dc2626","#94a3b8"), "sc": 1.00},
    377: {"n": "Regirock",   "np": ("#33261c","#a8794b","#78350f","#f97316","#facc15"), "sp": ("#382018","#7c2d12","#451a03","#f97316","#facc15"), "sc": 1.00},
    378: {"n": "Regice",     "np": ("#152f45","#7dd3fc","#bae6fd","#facc15","#0284c7"), "sp": ("#162a45","#38bdf8","#7dd3fc","#facc15","#0369a1"), "sc": 1.00},
    379: {"n": "Registeel",  "np": ("#22262e","#94a3b8","#1e293b","#dc2626","#cbd5e1"), "sp": ("#163834","#2dd4bf","#1e293b","#dc2626","#99f6e4"), "sc": 1.00},
    380: {"n": "Latias",     "np": ("#3d1c22","#ef4444","#f8fafc","#2563eb","#facc15"), "sp": ("#3a3114","#facc15","#f8fafc","#22c55e","#f59e0b"), "sc": 1.00},
    381: {"n": "Latios",     "np": ("#162a45","#3b82f6","#f8fafc","#ef4444","#1d4ed8"), "sp": ("#163834","#14b8a6","#f8fafc","#facc15","#0d9488"), "sc": 1.00},
    382: {"n": "Kyogre",     "np": ("#142445","#1d4ed8","#dc2626","#f8fafc","#facc15"), "sp": ("#381a38","#ec4899","#dc2626","#f8fafc","#facc15"), "sc": 1.00},
    383: {"n": "Groudon",    "np": ("#3d1818","#dc2626","#1e293b","#cbd5e1","#facc15"), "sp": ("#333818","#a3e635","#1e293b","#cbd5e1","#facc15"), "sc": 1.00},
    384: {"n": "Rayquaza",   "np": ("#183820","#22c55e","#facc15","#ef4444","#1e293b"), "sp": ("#1b1d26","#1e293b","#facc15","#ef4444","#0f172a"), "sc": 1.00},
    385: {"n": "Jirachi",    "np": ("#3a3116","#facc15","#f8fafc","#38bdf8","#1e293b"), "sp": ("#3b2226","#facc15","#f8fafc","#ef4444","#1e293b"), "sc": 0.96},
    386: {"n": "Deoxys",     "np": ("#3d1e1c","#f97316","#14b8a6","#a855f7","#f8fafc"), "sp": ("#3a3114","#facc15","#2dd4bf","#a855f7","#f8fafc"), "sc": 1.00},
}

REGIONAL_OVERRIDES_351_386: Dict[str, dict] = {
    "f-351-sol":    {"np": ("#3d2014","#f97316","#facc15","#ef4444","#1e293b"), "sp": ("#3b1c2a","#ec4899","#facc15","#f43f5e","#1e293b")},
    "f-351-lluvia": {"np": ("#162c45","#38bdf8","#bae6fd","#0284c7","#1e293b"), "sp": ("#291c40","#a855f7","#bae6fd","#7c3aed","#1e293b")},
    "f-351-hielo":  {"np": ("#242442","#c4b5fd","#e0f2fe","#818cf8","#1e293b"), "sp": ("#163838","#5eead4","#e0f2fe","#14b8a6","#1e293b")},
    "f-386-ataque": {"np": ("#3d1818","#ef4444","#14b8a6","#a855f7","#f8fafc"), "sp": ("#3a3014","#facc15","#14b8a6","#a855f7","#f8fafc"), "extra_svg": '<polygon points="104,226 196,246 138,296" fill="#ef4444" stroke="#0f172a" stroke-width="7"/><polygon points="408,226 316,246 374,296" fill="#ef4444" stroke="#0f172a" stroke-width="7"/>'},
    "f-386-defensa":{"np": ("#3d2018","#f97316","#0d9488","#a855f7","#f8fafc"), "sp": ("#3a3014","#eab308","#0d9488","#a855f7","#f8fafc"), "extra_svg": '<ellipse cx="256" cy="276" rx="126" ry="96" fill="none" stroke="#f97316" stroke-width="14"/>'},
    "f-386-velocidad":{"np": ("#3d1e1c","#f97316","#14b8a6","#a855f7","#f8fafc"), "sp": ("#3a3014","#facc15","#14b8a6","#a855f7","#f8fafc"), "extra_svg": '<polygon points="256,54 226,136 286,136" fill="#f97316" stroke="#0f172a" stroke-width="7"/>'},
}


def build_body_351_386(dex: int, c1: str, c2: str, c3: str, eye: str) -> List[str]:
    S = "#0f172a"
    s: List[str] = []

    if dex == 351:  # Castform: floating weather molecule cloud sprite + teardrop top curl
        s += [
            f'<circle cx="222" cy="316" r="46" fill="{c2}" stroke="{S}" stroke-width="8"/><circle cx="290" cy="316" r="46" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="226" r="78" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M256,148 Q284,102 256,94 Q232,102 246,148" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="224" cy="222" r="14" fill="#fff" stroke="{S}" stroke-width="5"/><circle cx="288" cy="222" r="14" fill="#fff" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="224" cy="222" r="5" fill="{eye}"/><circle cx="288" cy="222" r="5" fill="{eye}"/>',
        ]
    elif dex == 352:  # Kecleon: green chameleon + iconic crimson zigzag belly band + curled tail
        s += [
            f'<path d="M312,356 C394,364 416,284 364,284 C344,284 344,312 364,312" fill="none" stroke="{c1}" stroke-width="22" stroke-linecap="round"/>',
            f'<ellipse cx="248" cy="306" rx="82" ry="88" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M174,296 L206,274 L238,316 L270,274 L302,316 L326,296" fill="none" stroke="{c2}" stroke-width="16" stroke-linejoin="round"/>',
            f'<circle cx="248" cy="186" r="64" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="218" cy="182" r="18" fill="{c3}" stroke="{S}" stroke-width="5"/><circle cx="278" cy="182" r="18" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="218" cy="182" r="6" fill="{eye}"/><circle cx="278" cy="182" r="6" fill="{eye}"/>',
        ]
    elif dex == 353:  # Shuppet: floating ghost-puppet sheet + horn spike + bright glowing cyan eyes
        s += [
            f'<polygon points="242,136 256,74 270,136" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M154,242 C154,136 358,136 358,242 L378,376 L316,348 L256,396 L196,348 L134,376 Z" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<circle cx="222" cy="236" r="18" fill="{c2}" stroke="{S}" stroke-width="5"/><circle cx="290" cy="236" r="18" fill="{c2}" stroke="{S}" stroke-width="5"/>',
        ]
    elif dex == 354:  # Banette: possessed dark plush doll + glowing yellow zipper grin + ruby eyes
        s += [
            f'<ellipse cx="256" cy="316" rx="74" ry="82" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="196" r="76" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M192,226 Q256,262 320,226" fill="none" stroke="{c2}" stroke-width="18" stroke-linecap="round"/>',
            f'<line x1="216" y1="224" x2="216" y2="246" stroke="{S}" stroke-width="5"/><line x1="256" y1="232" x2="256" y2="254" stroke="{S}" stroke-width="5"/><line x1="296" y1="224" x2="296" y2="246" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="222" cy="182" r="16" fill="{c3}" stroke="{S}" stroke-width="5"/><circle cx="290" cy="182" r="16" fill="{c3}" stroke="{S}" stroke-width="5"/>',
        ]
    elif dex == 355:  # Duskull: hooded black reaper sprite + stark white skull mask + single roving crimson eye
        s += [
            f'<path d="M154,232 C154,126 358,126 358,232 L366,386 L298,356 L256,396 L214,356 L146,386 Z" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="212" rx="68" ry="58" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="226" cy="204" r="18" fill="{S}"/><circle cx="286" cy="204" r="18" fill="{S}"/>',
            f'<circle cx="286" cy="204" r="9" fill="{c3}"/>',
        ]
    elif dex == 356:  # Dusclops: mummy-wrapped cyclops phantom + huge gripping hands + glowing crimson eye
        s += [
            f'<ellipse cx="256" cy="284" rx="116" ry="118" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="164" y="232" width="184" height="34" rx="12" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<rect x="164" y="296" width="184" height="34" rx="12" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="256" cy="212" r="32" fill="{S}"/><circle cx="256" cy="212" r="16" fill="{c3}"/>',
        ]
    elif dex == 357:  # Tropius: soaring tropical dinosaur + giant emerald banana-leaf wings + chin fruit
        s += [
            f'<ellipse cx="132" cy="212" rx="92" ry="44" transform="rotate(-24 132 212)" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="380" cy="212" rx="92" ry="44" transform="rotate(24 380 212)" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="316" rx="88" ry="74" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="232" y="164" width="48" height="106" rx="22" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="148" rx="48" ry="38" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="204" rx="22" ry="32" fill="{c3}" stroke="{S}" stroke-width="6"/>',
        ]
    elif dex == 358:  # Chimecho: drifting ice-blue wind chime + yellow suction orb + crimson ribbon stripes
        s += [
            f'<circle cx="256" cy="96" r="24" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<path d="M214,126 L298,126 L286,386 L256,348 L226,386 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<rect x="218" y="218" width="76" height="22" fill="{c2}"/><rect x="220" y="276" width="72" height="22" fill="{c2}"/>',
            f'<circle cx="236" cy="166" r="9" fill="{eye}"/><circle cx="276" cy="166" r="9" fill="{eye}"/>',
        ]
    elif dex == 359:  # Absol: snow-white omen hound + iconic dark crescent head-scythe + crimson eyes
        s += [
            f'<path d="M294,148 C356,88 394,162 346,216 C364,174 334,144 294,164 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="316" rx="86" ry="74" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="196" r="64" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="242" cy="204" r="38" fill="{c2}"/>',
            f'<polygon points="216,196 242,204 220,212" fill="{c3}"/><polygon points="274,196 248,204 270,212" fill="{c3}"/>',
        ]
    elif dex == 360:  # Wynaut: cheerful round cyan baby + flopping wide ears + happy eyes
        s += [
            f'<ellipse cx="144" cy="196" rx="52" ry="26" transform="rotate(-18 144 196)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="368" cy="196" rx="52" ry="26" transform="rotate(18 368 196)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="276" r="98" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M214,242 L238,252 L214,262 M298,242 L274,252 L298,262" fill="none" stroke="{S}" stroke-width="8" stroke-linecap="round"/>',
            f'<path d="M226,296 Q256,326 286,296 Z" fill="#f472b6" stroke="{S}" stroke-width="6"/>',
        ]
    elif dex == 361:  # Snorunt: shivering little ghost wrapped in yellow/orange conical snow cloak
        s += [
            f'<polygon points="256,88 146,376 366,376" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="184,296 328,296 348,348 164,348" fill="{c2}"/>',
            f'<circle cx="256" cy="242" r="54" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="232" cy="236" r="11" fill="{eye}"/><circle cx="280" cy="236" r="11" fill="{eye}"/>',
            f'<rect x="226" y="264" width="60" height="16" rx="6" fill="#fff"/>',
        ]
    elif dex == 362:  # Glalie: floating horned ice-mask boulder + glowing icy eyes + menacing grin
        s += [
            f'<polygon points="184,162 124,94 218,136" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="328,162 388,94 294,136" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="264" r="114" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="204,216 248,236 212,248" fill="{c3}" stroke="{S}" stroke-width="5"/><polygon points="308,216 264,236 300,248" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M188,284 Q256,356 324,284 Q256,304 188,284 Z" fill="{eye}" stroke="{S}" stroke-width="7"/>',
        ]
    elif dex == 363:  # Spheal: adorable round sky-blue seal ball + white spots + tiny tusks
        s += [
            f'<circle cx="256" cy="264" r="116" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M154,306 Q256,396 358,306 Z" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="196" cy="212" r="14" fill="{c3}"/><circle cx="316" cy="212" r="14" fill="{c3}"/>',
            f'<circle cx="222" cy="252" r="12" fill="{eye}"/><circle cx="290" cy="252" r="12" fill="{eye}"/>',
            f'<polygon points="232,292 240,316 248,292" fill="#fff"/><polygon points="264,292 272,316 280,292" fill="#fff"/>',
        ]
    elif dex == 364:  # Sealeo: whiskered blue sea lion + broad white handlebar mustache
        s += [
            f'<ellipse cx="256" cy="296" rx="108" ry="96" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="186" r="64" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="212" cy="216" rx="46" ry="22" fill="{c2}" stroke="{S}" stroke-width="7"/><ellipse cx="300" cy="216" rx="46" ry="22" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="228" cy="176" r="10" fill="{eye}"/><circle cx="284" cy="176" r="10" fill="{eye}"/>',
        ]
    elif dex == 365:  # Walrein: mighty walrus + voluminous white beard mane + giant ivory tusks
        s += [
            f'<ellipse cx="256" cy="296" rx="122" ry="102" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M148,216 C148,116 364,116 364,216 L348,316 L164,316 Z" fill="{c2}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="186" r="56" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="212,226 224,336 242,226" fill="{c3}" stroke="{S}" stroke-width="7"/><polygon points="270,226 288,336 300,226" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="230" cy="176" r="10" fill="{eye}"/><circle cx="282" cy="176" r="10" fill="{eye}"/>',
        ]
    elif dex == 366:  # Clamperl: ridged blue clam shell cradling a large smiling pink pearl
        s += [
            f'<path d="M138,242 C138,136 374,136 374,242 Z" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M138,284 C138,386 374,386 374,284 Z" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="264" r="68" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="232" cy="256" r="10" fill="{eye}"/><circle cx="280" cy="256" r="10" fill="{eye}"/>',
            f'<path d="M236,284 Q256,298 276,284" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
        ]
    elif dex == 367:  # Huntail: serpentine blue deep-sea eel + orange spots & dorsal crest + big jaws
        s += [
            f'<path d="M138,356 C108,276 196,264 266,296 C348,336 408,274 374,196" fill="none" stroke="{c1}" stroke-width="50" stroke-linecap="round"/>',
            f'<circle cx="222" cy="284" r="14" fill="{c2}"/><circle cx="296" cy="306" r="14" fill="{c2}"/>',
            f'<ellipse cx="184" cy="196" rx="74" ry="54" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="154,216 218,216 204,246 168,246" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="174" cy="186" r="12" fill="{eye}"/>',
        ]
    elif dex == 368:  # Gorebyss: graceful pink sea serpent + purple shell accents + delicate snout
        s += [
            f'<path d="M138,366 C112,286 196,256 276,286 C356,316 408,256 374,186" fill="none" stroke="{c1}" stroke-width="42" stroke-linecap="round"/>',
            f'<circle cx="226" cy="276" r="24" fill="{c2}" stroke="{S}" stroke-width="7"/><circle cx="286" cy="286" r="24" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="204" cy="186" rx="58" ry="44" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="152,186 102,196 156,208" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="192" cy="182" r="9" fill="{eye}"/>',
        ]
    elif dex == 369:  # Relicanth: armored prehistoric coelacanth + map-like brown plates + crimson bullseye dot
        s += [
            f'<polygon points="336,264 416,204 396,264 416,324" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="242" cy="264" rx="116" ry="82" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="276" cy="264" r="24" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="182" cy="242" r="12" fill="{eye}"/>',
        ]
    elif dex == 370:  # Luvdisc: sleek glossy pink heart-shaped reef fish + sweet eyes
        s += [
            f'<path d="M256,396 C148,326 108,236 146,162 C182,102 246,126 256,174 C266,126 330,102 366,162 C404,236 364,326 256,396 Z" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<ellipse cx="196" cy="236" rx="22" ry="14" fill="{c2}"/>',
            f'<circle cx="192" cy="204" r="12" fill="{eye}"/><circle cx="189" cy="200" r="4" fill="#fff"/>',
        ]
    elif dex == 371:  # Bagon: determined blue baby dragon + thick silver armored skull helmet
        s += [
            f'<ellipse cx="256" cy="316" rx="74" ry="78" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="192" r="64" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M188,186 C188,104 324,104 324,186 Z" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="228" cy="202" r="12" fill="{c3}" stroke="{S}" stroke-width="4"/><circle cx="284" cy="202" r="12" fill="{c3}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 372:  # Shelgon: armored white bone-shell sphere + dark inner slit + glowing yellow eyes
        s += [
            f'<ellipse cx="256" cy="264" rx="126" ry="112" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M148,242 Q256,204 364,242 M148,306 Q256,344 364,306" fill="none" stroke="{c2}" stroke-width="12"/>',
            f'<rect x="192" y="242" width="128" height="44" rx="18" fill="{c3}"/>',
            f'<circle cx="228" cy="264" r="12" fill="{eye}"/><circle cx="284" cy="264" r="12" fill="{eye}"/>',
        ]
    elif dex == 373:  # Salamence: iconic cobalt dragon + twin sweeping crimson crescent wings + cream belly
        s += [
            f'<polygon points="222,246 72,112 104,284 206,306" fill="{c2}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="290,246 440,112 408,284 306,306" fill="{c2}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="306" rx="84" ry="86" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="316" rx="54" ry="62" fill="{c3}"/>',
            f'<polygon points="184,186 256,126 328,186 306,242 206,242" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="184,186 138,154 196,216" fill="{c2}" stroke="{S}" stroke-width="7"/><polygon points="328,186 374,154 316,216" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="228" cy="186" r="11" fill="{eye}"/><circle cx="284" cy="186" r="11" fill="{eye}"/>',
        ]
    elif dex == 374:  # Beldum: sleek hovering blue steel cylinder + silver rear claw + single ruby eye
        s += [
            f'<rect x="174" y="186" width="164" height="148" rx="68" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="256" r="46" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="256" r="22" fill="{c3}" stroke="{S}" stroke-width="5"/>',
        ]
    elif dex == 375:  # Metang: twin-armed steel saucer + silver nose ridge + piercing ruby eyes
        s += [
            f'<rect x="92" y="216" width="76" height="96" rx="28" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="344" y="216" width="76" height="96" rx="28" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="264" rx="112" ry="86" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="242,174 270,174 264,296 248,296" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<polygon points="196,242 238,256 204,268" fill="{c3}"/><polygon points="316,242 274,256 308,268" fill="{c3}"/>',
        ]
    elif dex == 376:  # Metagross: colossal steel supercomputer spider + iconic bold silver X faceplate
        s += [
            f'<rect x="86" y="232" width="64" height="126" rx="22" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="362" y="232" width="64" height="126" rx="22" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="256" rx="134" ry="102" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M188,196 L324,316 M324,196 L188,316" stroke="{c2}" stroke-width="28" stroke-linecap="round"/>',
            f'<polygon points="196,242 236,256 204,266" fill="{c3}"/><polygon points="316,242 276,256 308,266" fill="{c3}"/>',
        ]
    elif dex == 377:  # Regirock: monolithic rock golem + glowing orange H-shaped braille eyes
        s += [
            f'<polygon points="154,126 358,126 388,376 124,376" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<circle cx="212" cy="196" r="12" fill="{c3}"/><circle cx="212" cy="232" r="12" fill="{c3}"/><circle cx="212" cy="268" r="12" fill="{c3}"/>',
            f'<circle cx="256" cy="232" r="12" fill="{c3}"/>',
            f'<circle cx="300" cy="196" r="12" fill="{c3}"/><circle cx="300" cy="232" r="12" fill="{c3}"/><circle cx="300" cy="268" r="12" fill="{c3}"/>',
        ]
    elif dex == 378:  # Regice: faceted crystalline glacier golem + glowing golden "+" braille eyes
        s += [
            f'<polygon points="256,82 374,186 336,386 176,386 138,186" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="256,82 336,186 256,386" fill="{c2}" opacity="0.45"/>',
            f'<circle cx="256" cy="204" r="12" fill="{c3}"/><circle cx="256" cy="242" r="12" fill="{c3}"/><circle cx="256" cy="280" r="12" fill="{c3}"/>',
            f'<circle cx="218" cy="242" r="12" fill="{c3}"/><circle cx="294" cy="242" r="12" fill="{c3}"/>',
        ]
    elif dex == 379:  # Registeel: metallic iron dome golem + black faceplate + 7 glowing crimson hexagon eyes
        s += [
            f'<ellipse cx="256" cy="264" rx="126" ry="126" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="232" rx="88" ry="62" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="232" r="11" fill="{c3}"/><circle cx="216" cy="212" r="10" fill="{c3}"/><circle cx="296" cy="212" r="10" fill="{c3}"/><circle cx="216" cy="252" r="10" fill="{c3}"/><circle cx="296" cy="252" r="10" fill="{c3}"/>',
        ]
    elif dex == 380:  # Latias: sleek scarlet jet-dragon + white torso + blue chest triangle
        s += [
            f'<polygon points="222,246 72,174 108,316 206,306" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="290,246 440,174 404,316 306,306" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="296" rx="64" ry="86" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="256,264 286,326 226,326" fill="none" stroke="{c3}" stroke-width="10"/>',
            f'<polygon points="204,174 256,104 308,174 282,226 230,226" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<circle cx="234" cy="176" r="10" fill="{eye}"/><circle cx="278" cy="176" r="10" fill="{eye}"/>',
        ]
    elif dex == 381:  # Latios: sleek cobalt jet-dragon + white torso + crimson chest triangle
        s += [
            f'<polygon points="222,246 72,164 108,316 206,306" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="290,246 440,164 404,316 306,306" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="296" rx="64" ry="86" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="256,264 286,326 226,326" fill="none" stroke="{c3}" stroke-width="10"/>',
            f'<polygon points="204,174 256,96 308,174 282,226 230,226" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<circle cx="234" cy="176" r="10" fill="{c3}"/><circle cx="278" cy="176" r="10" fill="{c3}"/>',
        ]
    elif dex == 382:  # Kyogre: colossal ocean leviathan + huge wing-fins + glowing crimson ancient markings
        s += [
            f'<polygon points="204,232 68,164 98,326 204,306" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="308,232 444,164 414,326 308,306" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="264" rx="112" ry="92" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M174,236 L338,236 M124,242 L174,264 M388,242 L338,264" stroke="{c2}" stroke-width="14" stroke-linecap="round"/>',
            f'<circle cx="212" cy="256" r="12" fill="{eye}"/><circle cx="300" cy="256" r="12" fill="{eye}"/>',
        ]
    elif dex == 383:  # Groudon: armored crimson magma behemoth + black tectonic seams + white shoulder spikes
        s += [
            f'<polygon points="154,216 92,162 154,284" fill="{c3}" stroke="{S}" stroke-width="8"/><polygon points="358,216 420,162 358,284" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="306" rx="116" ry="96" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M174,266 L338,266 M184,316 L328,316 M256,236 L256,376" stroke="{c2}" stroke-width="12"/>',
            f'<polygon points="184,148 328,148 312,232 200,232" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="208,176 246,188 214,198" fill="{eye}"/><polygon points="304,176 266,188 298,198" fill="{eye}"/>',
        ]
    elif dex == 384:  # Rayquaza: sky-high emerald serpentine dragon + glowing golden rings + crimson fin trim
        s += [
            f'<path d="M132,376 C92,296 174,246 256,276 C348,312 404,236 364,154 C338,104 282,116 266,154" fill="none" stroke="{c1}" stroke-width="58" stroke-linecap="round"/>',
            f'<circle cx="174" cy="284" r="18" fill="none" stroke="{c2}" stroke-width="9"/><circle cx="326" cy="256" r="18" fill="none" stroke="{c2}" stroke-width="9"/>',
            f'<polygon points="184,154 256,112 328,154 304,226 208,226" fill="{c1}" stroke="{c3}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="212,164 246,176 218,186" fill="{c2}"/><polygon points="300,164 266,176 294,186" fill="{c2}"/>',
        ]
    elif dex == 385:  # Jirachi: wish-granting star sprite + 3-pointed golden star head + cyan wish tags
        s += [
            f'<polygon points="256,82 296,174 396,174 316,236 256,246 196,236 116,174 216,174" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<rect x="116" y="174" width="24" height="46" rx="4" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<rect x="372" y="174" width="24" height="46" rx="4" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M196,386 L222,256 L290,256 L316,386 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="204" r="46" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="236" cy="204" r="9" fill="{eye}"/><circle cx="276" cy="204" r="9" fill="{eye}"/>',
        ]
    elif dex == 386:  # Deoxys: alien DNA virus humanoid + double-helix tentacles + glowing violet chest core
        s += [
            f'<path d="M188,266 Q116,216 112,316 M324,266 Q396,216 400,316" fill="none" stroke="{c1}" stroke-width="24" stroke-linecap="round"/>',
            f'<path d="M188,284 Q124,326 118,226 M324,284 Q388,326 394,226" fill="none" stroke="{c2}" stroke-width="18" stroke-linecap="round"/>',
            f'<polygon points="196,236 316,236 296,376 216,376" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="296" r="32" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="184,176 256,112 328,176 298,226 214,226" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="186" rx="48" ry="24" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="234" cy="186" r="9" fill="{eye}"/><circle cx="278" cy="186" r="9" fill="{eye}"/>',
        ]
    return s
