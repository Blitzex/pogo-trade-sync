"""Bespoke stylized-geometric SVG creature specs for Sinnoh #387-#440 + Burmy/Wormadam/Cherrim/Shellos/Gastrodon forms."""
from __future__ import annotations
from typing import Dict, List

SPECIES_BATCH_387_440: Dict[int, dict] = {
    387: {"n": "Turtwig",    "np": ("#21381c","#84cc16","#9a5b32","#facc15","#1e293b"), "sp": ("#163834","#2dd4bf","#78350f","#fde047","#1e293b"), "sc": 0.90},
    388: {"n": "Grotle",     "np": ("#23381c","#a3e635","#4ade80","#facc15","#1e293b"), "sp": ("#163832","#2dd4bf","#84cc16","#fde047","#1e293b"), "sc": 0.95},
    389: {"n": "Torterra",   "np": ("#1f381c","#65a30d","#78350f","#22c55e","#dc2626"), "sp": ("#25381c","#84cc16","#57534e","#4ade80","#dc2626"), "sc": 1.00},
    390: {"n": "Chimchar",   "np": ("#3d2416","#f97316","#fef3c7","#ef4444","#1e293b"), "sp": ("#3d1e2b","#f43f5e","#fef3c7","#f97316","#1e293b"), "sc": 0.90},
    391: {"n": "Monferno",   "np": ("#3d2216","#f97316","#38bdf8","#ef4444","#1e293b"), "sp": ("#3d1c26","#e11d48","#38bdf8","#facc15","#1e293b"), "sc": 0.95},
    392: {"n": "Infernape",  "np": ("#3d1d16","#ea580c","#f8fafc","#facc15","#2563eb"), "sp": ("#3b1c2c","#e11d48","#f8fafc","#facc15","#38bdf8"), "sc": 1.00},
    393: {"n": "Piplup",     "np": ("#162d45","#38bdf8","#1d4ed8","#facc15","#1e293b"), "sp": ("#163640","#22d3ee","#0284c7","#facc15","#1e293b"), "sc": 0.90},
    394: {"n": "Prinplup",   "np": ("#162a45","#2563eb","#0284c7","#facc15","#1e293b"), "sp": ("#163640","#06b6d4","#0369a1","#facc15","#1e293b"), "sc": 0.95},
    395: {"n": "Empoleon",   "np": ("#17243d","#1e3a8a","#38bdf8","#facc15","#e2e8f0"), "sp": ("#15303d","#0f766e","#67e8f9","#facc15","#e2e8f0"), "sc": 1.00},
    396: {"n": "Starly",     "np": ("#24242c","#475569","#f8fafc","#f97316","#1e293b"), "sp": ("#332820","#9a5b32","#f8fafc","#f97316","#1e293b"), "sc": 0.90},
    397: {"n": "Staravia",   "np": ("#24252e","#334155","#f8fafc","#f97316","#1e293b"), "sp": ("#332720","#92400e","#f8fafc","#f97316","#1e293b"), "sc": 0.95},
    398: {"n": "Staraptor",  "np": ("#22242c","#334155","#f8fafc","#ef4444","#facc15"), "sp": ("#332620","#78350f","#f8fafc","#3b82f6","#facc15"), "sc": 1.00},
    399: {"n": "Bidoof",     "np": ("#36281c","#b4733c","#fef3c7","#f43f5e","#1e293b"), "sp": ("#3a2e1a","#d4a359","#fef9c3","#f43f5e","#1e293b"), "sc": 0.91},
    400: {"n": "Bibarel",    "np": ("#36271c","#a16236","#fef3c7","#451a03","#1e293b"), "sp": ("#3a2c1a","#ca8a3e","#fef9c3","#78350f","#1e293b"), "sc": 0.97},
    401: {"n": "Kricketot",  "np": ("#3d1c1c","#ef4444","#fef3c7","#1e293b","#facc15"), "sp": ("#3b2b14","#f59e0b","#fef3c7","#1e293b","#fde047"), "sc": 0.90},
    402: {"n": "Kricketune", "np": ("#3d1b1c","#dc2626","#fef3c7","#1e293b","#facc15"), "sp": ("#3b2c14","#eab308","#fef3c7","#1e293b","#fde047"), "sc": 0.98},
    403: {"n": "Shinx",      "np": ("#182c45","#38bdf8","#1e293b","#facc15","#f59e0b"), "sp": ("#3a3014","#facc15","#1e293b","#f97316","#ef4444"), "sc": 0.91},
    404: {"n": "Luxio",      "np": ("#172845","#3b82f6","#1e293b","#facc15","#f59e0b"), "sp": ("#3a2f14","#eab308","#1e293b","#f97316","#ef4444"), "sc": 0.95},
    405: {"n": "Luxray",     "np": ("#1a2238","#1e293b","#3b82f6","#facc15","#ef4444"), "sp": ("#3a2c14","#1e293b","#eab308","#f97316","#ef4444"), "sc": 1.00},
    406: {"n": "Budew",      "np": ("#1d3820","#4ade80","#22c55e","#facc15","#1e293b"), "sp": ("#1f3820","#86efac","#a855f7","#facc15","#1e293b"), "sc": 0.89},
    407: {"n": "Roserade",   "np": ("#1c3822","#4ade80","#ef4444","#2563eb","#f8fafc"), "sp": ("#1f3824","#86efac","#1e293b","#a855f7","#f8fafc"), "sc": 0.99},
    408: {"n": "Cranidos",   "np": ("#242938","#64748b","#38bdf8","#e2e8f0","#ef4444"), "sp": ("#382024","#78716c","#ef4444","#e2e8f0","#facc15"), "sc": 0.92},
    409: {"n": "Rampardos",  "np": ("#222636","#475569","#2563eb","#e2e8f0","#ef4444"), "sp": ("#3b1c22","#57534e","#dc2626","#e2e8f0","#facc15"), "sc": 1.00},
    410: {"n": "Shieldon",   "np": ("#362d1e","#d6d3d1","#334155","#facc15","#1e293b"), "sp": ("#242938","#94a3b8","#1e3a8a","#facc15","#1e293b"), "sc": 0.92},
    411: {"n": "Bastiodon",  "np": ("#332c20","#a8a29e","#334155","#facc15","#e2e8f0"), "sp": ("#22283a","#64748b","#1e3a8a","#facc15","#e2e8f0"), "sc": 1.00},
    412: {"n": "Burmy",      "np": ("#1d3820","#22c55e","#1e293b","#facc15","#f59e0b"), "sp": ("#1b3826","#16a34a","#334155","#facc15","#f59e0b"), "sc": 0.90},
    413: {"n": "Wormadam",   "np": ("#1c3820","#22c55e","#1e293b","#4ade80","#facc15"), "sp": ("#1b3826","#16a34a","#334155","#86efac","#facc15"), "sc": 0.96},
    414: {"n": "Mothim",     "np": ("#382e18","#facc15","#f97316","#1e293b","#fef3c7"), "sp": ("#1a2f42","#38bdf8","#f97316","#1e293b","#fef3c7"), "sc": 0.97},
    415: {"n": "Combee",     "np": ("#3a3014","#facc15","#f59e0b","#ef4444","#1e293b"), "sp": ("#3d2416","#f97316","#ea580c","#ef4444","#1e293b"), "sc": 0.92},
    416: {"n": "Vespiquen",  "np": ("#382d14","#facc15","#1e293b","#ef4444","#f59e0b"), "sp": ("#3d2216","#f97316","#1e293b","#ef4444","#facc15"), "sc": 1.00},
    417: {"n": "Pachirisu",  "np": ("#192f42","#f8fafc","#38bdf8","#facc15","#1e293b"), "sp": ("#3d2434","#f8fafc","#f472b6","#facc15","#1e293b"), "sc": 0.92},
    418: {"n": "Buizel",     "np": ("#3d2416","#f97316","#facc15","#fef3c7","#1e293b"), "sp": ("#3a3114","#facc15","#fef9c3","#f8fafc","#1e293b"), "sc": 0.92},
    419: {"n": "Floatzel",   "np": ("#3d2216","#ea580c","#facc15","#fef3c7","#1e293b"), "sp": ("#3a3014","#eab308","#fef9c3","#f8fafc","#1e293b"), "sc": 0.98},
    420: {"n": "Cherubi",    "np": ("#3d2030","#f43f5e","#22c55e","#fbcfe8","#1e293b"), "sp": ("#381c2c","#e11d48","#84cc16","#fda4af","#1e293b"), "sc": 0.89},
    421: {"n": "Cherrim",    "np": ("#2b1e3d","#6d28d9","#4ade80","#f472b6","#1e293b"), "sp": ("#261c40","#4c1d95","#86efac","#f472b6","#1e293b"), "sc": 0.93},
    422: {"n": "Shellos",    "np": ("#3d2232","#f472b6","#fef3c7","#facc15","#1e293b"), "sp": ("#3d2638","#f9a8d4","#fef9c3","#facc15","#1e293b"), "sc": 0.91},
    423: {"n": "Gastrodon",  "np": ("#3d202e","#ec4899","#a8794b","#facc15","#1e293b"), "sp": ("#3d2636","#f472b6","#c48a54","#fde047","#1e293b"), "sc": 0.98},
    424: {"n": "Ambipom",    "np": ("#2e1e40","#a855f7","#fef3c7","#ef4444","#1e293b"), "sp": ("#3d2234","#ec4899","#fef3c7","#ef4444","#1e293b"), "sc": 0.98},
    425: {"n": "Drifloon",   "np": ("#2d1e40","#a855f7","#facc15","#f8fafc","#1e293b"), "sp": ("#3a3114","#facc15","#38bdf8","#f8fafc","#1e293b"), "sc": 0.92},
    426: {"n": "Drifblim",   "np": ("#2b1c40","#9333ea","#facc15","#f8fafc","#ef4444"), "sp": ("#3a3014","#eab308","#38bdf8","#f8fafc","#ef4444"), "sc": 0.99},
    427: {"n": "Buneary",    "np": ("#36281c","#9a5b32","#fef3c7","#f472b6","#1e293b"), "sp": ("#3b222e","#9a5b32","#f9a8d4","#ec4899","#1e293b"), "sc": 0.91},
    428: {"n": "Lopunny",    "np": ("#36271c","#a16236","#fef3c7","#f472b6","#dc2626"), "sp": ("#3b222e","#9a5b32","#f472b6","#ec4899","#dc2626"), "sc": 0.98},
    429: {"n": "Mismagius",  "np": ("#2b1a40","#7e22ce","#ec4899","#facc15","#ef4444"), "sp": ("#2c3818","#84cc16","#facc15","#ec4899","#ef4444"), "sc": 0.99},
    430: {"n": "Honchkrow",  "np": ("#1b2033","#1e293b","#f8fafc","#dc2626","#facc15"), "sp": ("#351c3d","#9333ea","#f8fafc","#ec4899","#facc15"), "sc": 1.00},
    431: {"n": "Glameow",    "np": ("#242838","#94a3b8","#f8fafc","#facc15","#1e293b"), "sp": ("#32203d","#c084fc","#f8fafc","#facc15","#1e293b"), "sc": 0.92},
    432: {"n": "Purugly",    "np": ("#242838","#94a3b8","#f8fafc","#a855f7","#facc15"), "sp": ("#32203d","#c084fc","#f8fafc","#ec4899","#facc15"), "sc": 0.98},
    433: {"n": "Chingling",  "np": ("#3a3114","#facc15","#ef4444","#f8fafc","#1e293b"), "sp": ("#382914","#f59e0b","#f97316","#f8fafc","#1e293b"), "sc": 0.89},
    434: {"n": "Stunky",     "np": ("#2d1c3d","#7e22ce","#fef3c7","#a855f7","#1e293b"), "sp": ("#3d1c26","#e11d48","#fef3c7","#f43f5e","#1e293b"), "sc": 0.91},
    435: {"n": "Skuntank",   "np": ("#2a1a3d","#6b21a8","#fef3c7","#a855f7","#ef4444"), "sp": ("#3d1c24","#dc2626","#fef3c7","#f43f5e","#facc15"), "sc": 0.98},
    436: {"n": "Bronzor",    "np": ("#16323d","#38bdf8","#0284c7","#facc15","#1e293b"), "sp": ("#1c3824","#4ade80","#16a34a","#facc15","#1e293b"), "sc": 0.91},
    437: {"n": "Bronzong",   "np": ("#16323d","#0ea5e9","#0369a1","#dc2626","#facc15"), "sp": ("#1c3824","#22c55e","#15803d","#dc2626","#facc15"), "sc": 0.99},
    438: {"n": "Bonsly",     "np": ("#33261a","#a8794b","#22c55e","#facc15","#1e293b"), "sp": ("#38261a","#ca8a04","#f43f5e","#facc15","#1e293b"), "sc": 0.90},
    439: {"n": "Mime Jr.",   "np": ("#3d2434","#f9a8d4","#2563eb","#ef4444","#1e293b"), "sp": ("#213826","#f9a8d4","#22c55e","#ef4444","#1e293b"), "sc": 0.90},
    440: {"n": "Happiny",    "np": ("#3d2232","#f9a8d4","#f43f5e","#f8fafc","#1e293b"), "sp": ("#3b2038","#f0abfc","#ec4899","#f8fafc","#1e293b"), "sc": 0.89},
}

REGIONAL_OVERRIDES_387_440: Dict[str, dict] = {
    "f-412-planta":      {"np": ("#1d3820","#22c55e","#1e293b","#4ade80","#facc15"), "sp": ("#1b3826","#16a34a","#334155","#86efac","#facc15")},
    "f-412-arena":       {"np": ("#382d1c","#eab308","#1e293b","#fde68a","#f59e0b"), "sp": ("#382918","#d97706","#334155","#fef08a","#f59e0b")},
    "f-412-basura":      {"np": ("#3d2232","#f472b6","#1e293b","#fbcfe8","#facc15"), "sp": ("#3b2038","#ec4899","#334155","#f9a8d4","#facc15")},
    "f-413-planta":      {"np": ("#1d3820","#22c55e","#1e293b","#4ade80","#facc15"), "sp": ("#1b3826","#16a34a","#334155","#86efac","#facc15")},
    "f-413-arena":       {"np": ("#382d1c","#eab308","#1e293b","#fde68a","#f59e0b"), "sp": ("#382918","#d97706","#334155","#fef08a","#f59e0b")},
    "f-413-basura":      {"np": ("#3d2232","#f472b6","#1e293b","#fbcfe8","#facc15"), "sp": ("#3b2038","#ec4899","#334155","#f9a8d4","#facc15")},
    "f-421-encapuchado": {"np": ("#2b1e3d","#6d28d9","#4ade80","#a855f7","#1e293b"), "sp": ("#261c40","#4c1d95","#86efac","#c084fc","#1e293b")},
    "f-421-soleado":     {"np": ("#3d202e","#f472b6","#facc15","#22c55e","#1e293b"), "sp": ("#3d2820","#fb923c","#fde047","#4ade80","#1e293b"), "extra_svg": '<circle cx="172" cy="186" r="32" fill="#f472b6" stroke="#0f172a" stroke-width="6"/><circle cx="340" cy="186" r="32" fill="#f472b6" stroke="#0f172a" stroke-width="6"/>'},
    "f-422-oeste":       {"np": ("#3d2232","#f472b6","#fef3c7","#facc15","#1e293b"), "sp": ("#3d2638","#f9a8d4","#fef9c3","#facc15","#1e293b")},
    "f-422-este":        {"np": ("#163042","#38bdf8","#22c55e","#facc15","#1e293b"), "sp": ("#163840","#22d3ee","#4ade80","#fde047","#1e293b")},
    "f-423-oeste":       {"np": ("#3d202e","#ec4899","#a8794b","#facc15","#1e293b"), "sp": ("#3d2636","#f472b6","#c48a54","#fde047","#1e293b")},
    "f-423-este":        {"np": ("#163242","#0ea5e9","#22c55e","#facc15","#1e293b"), "sp": ("#163840","#06b6d4","#4ade80","#fde047","#1e293b")},
}


def build_body_387_440(dex: int, c1: str, c2: str, c3: str, eye: str) -> List[str]:
    S = "#0f172a"
    s: List[str] = []

    if dex == 387:  # Turtwig: leaf-twig seedling turtle + brown earth shell + yellow jaw
        s += [
            f'<ellipse cx="268" cy="304" rx="102" ry="72" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="212" cy="236" rx="76" ry="66" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M148,262 Q212,294 276,262 Z" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<line x1="212" y1="170" x2="212" y2="112" stroke="{c2}" stroke-width="10" stroke-linecap="round"/>',
            f'<ellipse cx="182" cy="112" rx="34" ry="18" transform="rotate(-24 182 112)" fill="{c1}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="242" cy="112" rx="34" ry="18" transform="rotate(24 242 112)" fill="{c1}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="192" cy="222" r="12" fill="{eye}"/><circle cx="242" cy="222" r="12" fill="{eye}"/>',
        ]
    elif dex == 388:  # Grotle: shrub-backed tortoise + dual emerald back bushes + yellow shell rim
        s += [
            f'<ellipse cx="264" cy="286" rx="116" ry="82" fill="{c3}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="222" cy="196" r="46" fill="{c2}" stroke="{S}" stroke-width="8"/><circle cx="308" cy="196" r="46" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="164" cy="286" r="56" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="152" cy="276" r="11" fill="{eye}"/>',
        ]
    elif dex == 389:  # Torterra: continent tortoise + full bonsai tree + jagged rock peaks on shell
        s += [
            f'<polygon points="294,218 332,126 364,218" fill="#94a3b8" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<rect x="196" y="138" width="28" height="84" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="210" cy="116" r="56" fill="{c3}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="268" cy="296" rx="126" ry="86" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="268" cy="264" rx="118" ry="52" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="136" cy="296" r="52" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="122" cy="288" r="10" fill="{eye}"/>',
        ]
    elif dex == 390:  # Chimchar: orange fire chimp + head swirl + flaming tail plume
        s += [
            f'<path d="M312,346 Q396,316 376,226 Q356,266 336,246" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="316" rx="76" ry="74" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="176" cy="186" r="28" fill="{c1}" stroke="{S}" stroke-width="7"/><circle cx="336" cy="186" r="28" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="196" r="68" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="216" rx="48" ry="34" fill="{c2}"/>',
            f'<circle cx="228" cy="186" r="12" fill="{eye}"/><circle cx="284" cy="186" r="12" fill="{eye}"/>',
        ]
    elif dex == 391:  # Monferno: fiery acrobat monkey + blue face mask + blazing tail
        s += [
            f'<path d="M312,346 Q414,296 382,196 Q356,246 332,222" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="316" rx="80" ry="82" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="188" r="66" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M196,178 L256,196 L316,178 L296,158 L256,174 L216,158 Z" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="228" cy="188" r="11" fill="{eye}"/><circle cx="284" cy="188" r="11" fill="{eye}"/>',
        ]
    elif dex == 392:  # Infernape: flaming crown martial ape + white chest armor + gold shoulder pads
        s += [
            f'<path d="M188,156 Q216,56 256,112 Q296,56 324,156 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="312" rx="88" ry="88" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="176" cy="264" r="32" fill="{c3}" stroke="{S}" stroke-width="7"/><circle cx="336" cy="264" r="32" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="188" r="62" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="212,172 256,194 300,172 284,154 256,168 228,154" fill="{c1}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="228" cy="188" r="10" fill="{eye}"/><circle cx="284" cy="188" r="10" fill="{eye}"/>',
        ]
    elif dex == 393:  # Piplup: round proud blue penguin chick + white mask + yellow beak + chest buttons
        s += [
            f'<ellipse cx="256" cy="318" rx="78" ry="74" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="232" cy="316" r="14" fill="#fff"/><circle cx="280" cy="316" r="14" fill="#fff"/>',
            f'<circle cx="256" cy="196" r="76" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="212" rx="58" ry="48" fill="#fff"/>',
            f'<polygon points="236,216 256,246 276,216" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<circle cx="224" cy="196" r="11" fill="{eye}"/><circle cx="288" cy="196" r="11" fill="{eye}"/>',
        ]
    elif dex == 394:  # Prinplup: royal penguin + twin yellow head crests + sturdy flippers
        s += [
            f'<ellipse cx="148" cy="296" rx="46" ry="26" transform="rotate(-28 148 296)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="364" cy="296" rx="46" ry="26" transform="rotate(28 364 296)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="312" rx="88" ry="88" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="186" r="66" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M214,132 L256,162 L298,132" fill="none" stroke="{c3}" stroke-width="14" stroke-linecap="round"/>',
            f'<polygon points="236,204 256,236 276,204" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="226" cy="184" r="10" fill="{eye}"/><circle cx="286" cy="184" r="10" fill="{eye}"/>',
        ]
    elif dex == 395:  # Empoleon: armored emperor penguin + iconic golden 3-prong trident crown
        s += [
            f'<polygon points="184,158 214,84 242,144 256,74 270,144 298,84 328,158" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="306" rx="108" ry="102" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="218,224 294,224 278,396 234,396" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="182" r="62" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="226" cy="176" r="10" fill="{eye}"/><circle cx="286" cy="176" r="10" fill="{eye}"/>',
        ]
    elif dex == 396:  # Starly: cute plump gray songbird + white face mask + curly crest
        s += [
            f'<ellipse cx="256" cy="284" rx="92" ry="86" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="242" rx="64" ry="52" fill="{c2}"/>',
            f'<circle cx="256" cy="316" r="24" fill="{c2}"/>',
            f'<polygon points="238,248 256,276 274,248" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="224" cy="232" r="11" fill="{eye}"/><circle cx="288" cy="232" r="11" fill="{eye}"/>',
        ]
    elif dex == 397:  # Staravia: sleek hawk + bold forehead crest curl + sharp wings
        s += [
            f'<polygon points="154,284 74,196 196,246" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="358,284 438,196 316,246" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="306" rx="82" ry="82" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="196" r="62" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M256,134 Q298,84 268,142" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="238,204 256,238 274,204" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="226" cy="188" r="10" fill="{eye}"/><circle cx="286" cy="188" r="10" fill="{eye}"/>',
        ]
    elif dex == 398:  # Staraptor: fierce predator falcon + iconic crimson-tipped swept crest
        s += [
            f'<polygon points="154,274 58,176 202,246" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="358,274 454,176 310,246" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="306" rx="88" ry="88" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="222,256 290,256 256,348" fill="{c2}"/>',
            f'<circle cx="256" cy="186" r="64" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M236,136 Q326,64 338,144 L274,158 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="236,198 256,238 276,198" fill="{eye}" stroke="{S}" stroke-width="6"/>',
        ]
    elif dex == 399:  # Bidoof: plump lovable brown beaver + big buck teeth + fluffy cheeks
        s += [
            f'<ellipse cx="256" cy="284" rx="112" ry="96" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="176" cy="276" r="34" fill="{c2}" stroke="{S}" stroke-width="7"/><circle cx="336" cy="276" r="34" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="256" r="24" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<rect x="234" y="294" width="20" height="32" rx="4" fill="#fff" stroke="{S}" stroke-width="5"/>',
            f'<rect x="258" y="294" width="20" height="32" rx="4" fill="#fff" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="216" cy="232" r="11" fill="{eye}"/><circle cx="296" cy="232" r="11" fill="{eye}"/>',
        ]
    elif dex == 400:  # Bibarel: sturdy river beaver + wide paddle tail + cream belly bib
        s += [
            f'<ellipse cx="382" cy="326" rx="58" ry="34" fill="{c3}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="242" cy="296" rx="108" ry="98" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="242" cy="326" rx="74" ry="54" fill="{c2}"/>',
            f'<circle cx="242" cy="196" r="68" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="224" y="226" width="16" height="28" fill="#fff" stroke="{S}" stroke-width="5"/><rect x="244" y="226" width="16" height="28" fill="#fff" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="214" cy="186" r="10" fill="{eye}"/><circle cx="270" cy="186" r="10" fill="{eye}"/>',
        ]
    elif dex == 401:  # Kricketot: round crimson musical beetle + cream collar + big antennae
        s += [
            f'<path d="M226,136 Q186,74 166,94 M286,136 Q326,74 346,94" fill="none" stroke="{c3}" stroke-width="10" stroke-linecap="round"/>',
            f'<ellipse cx="256" cy="296" rx="88" ry="94" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="226" rx="82" ry="30" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="176" r="56" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="232" cy="172" r="10" fill="{eye}"/><circle cx="280" cy="172" r="10" fill="{eye}"/>',
        ]
    elif dex == 402:  # Kricketune: cello-bodied maestro cricket + sweeping blade arms + grand mustache
        s += [
            f'<path d="M168,264 L78,326 L138,348 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M344,264 L434,326 L374,348 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="316" rx="84" ry="88" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="176" r="58" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M174,206 Q256,246 338,206" fill="none" stroke="{c2}" stroke-width="20" stroke-linecap="round"/>',
            f'<circle cx="232" cy="168" r="11" fill="{eye}"/><circle cx="280" cy="168" r="11" fill="{eye}"/>',
        ]
    elif dex == 403:  # Shinx: sky-blue electric cub + round yellow-rimmed ears + star tail
        s += [
            f'<polygon points="356,316 376,274 396,316 426,316 398,342 408,376 376,356 344,376 354,342 326,316" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="174" cy="162" r="38" fill="{c1}" stroke="{S}" stroke-width="8"/><circle cx="174" cy="162" r="18" fill="{c3}"/>',
            f'<circle cx="338" cy="162" r="38" fill="{c1}" stroke="{S}" stroke-width="8"/><circle cx="338" cy="162" r="18" fill="{c3}"/>',
            f'<ellipse cx="256" cy="316" rx="82" ry="74" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="206" r="72" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="226" cy="202" r="14" fill="{eye}" stroke="{S}" stroke-width="4"/><circle cx="286" cy="202" r="14" fill="{eye}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 404:  # Luxio: bold lynx + spiky black mane + twin gold leg bands
        s += [
            f'<circle cx="174" cy="154" r="34" fill="{c1}" stroke="{S}" stroke-width="8"/><circle cx="338" cy="154" r="34" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="316" rx="88" ry="78" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M188,242 L256,112 L324,242 Z" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="204" r="68" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="226" cy="198" r="14" fill="{c3}" stroke="{S}" stroke-width="4"/><circle cx="286" cy="198" r="14" fill="{c3}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 405:  # Luxray: apex electric lion + grand spiky black mane + gleaming red-gold eyes
        s += [
            f'<polygon points="256,74 306,126 376,126 356,196 396,246 336,276 256,284 176,276 116,246 156,196 136,126 206,126" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="326" rx="92" ry="78" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="196" r="58" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="214,186 244,198 220,208" fill="{c3}" stroke="{S}" stroke-width="4"/><polygon points="298,186 268,198 292,208" fill="{c3}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 406:  # Budew: petite green rosebud + twin curled sprout tips + yellow bib
        s += [
            f'<path d="M236,148 Q216,84 256,104 Q296,84 276,148 Z" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="256" r="98" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="218,316 294,316 256,368" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="224" cy="242" r="11" fill="{eye}"/><circle cx="288" cy="242" r="11" fill="{eye}"/>',
        ]
    elif dex == 407:  # Roserade: masked floral duelist + red/blue bouquet hands + white rose-petal hair
        s += [
            f'<circle cx="118" cy="276" r="46" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="394" cy="276" r="46" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="256,216 176,396 336,396" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="176" r="64" fill="{eye}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="196" y="162" width="120" height="28" rx="10" fill="{c1}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="232" cy="176" r="9" fill="#facc15"/><circle cx="280" cy="176" r="9" fill="#facc15"/>',
        ]
    elif dex == 408:  # Cranidos: dome-headed dino + bright cyan armored skull cap + spikes
        s += [
            f'<ellipse cx="256" cy="316" rx="84" ry="82" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="186" r="76" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M184,186 C184,96 328,96 328,186 Z" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="226" cy="204" r="12" fill="{eye}"/><circle cx="286" cy="204" r="12" fill="{eye}"/>',
        ]
    elif dex == 409:  # Rampardos: massive battering-ram pachycephalosaur + crown of bone spikes
        s += [
            f'<polygon points="174,158 148,96 206,136" fill="{c3}" stroke="{S}" stroke-width="7"/><polygon points="338,158 364,96 306,136" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="256" cy="316" rx="102" ry="92" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="182" r="78" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="222" cy="196" r="13" fill="{eye}"/><circle cx="290" cy="196" r="13" fill="{eye}"/>',
        ]
    elif dex == 410:  # Shieldon: flat dark-armored shield face + cream torso
        s += [
            f'<ellipse cx="284" cy="306" rx="92" ry="76" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="132" y="164" width="144" height="168" rx="34" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="156" y="186" width="96" height="24" rx="8" fill="{c3}"/>',
            f'<circle cx="176" cy="242" r="12" fill="#fff"/><circle cx="236" cy="242" r="12" fill="#fff"/>',
        ]
    elif dex == 411:  # Bastiodon: fortress-faced triceratops wall + golden window ramparts
        s += [
            f'<rect x="108" y="128" width="296" height="226" rx="28" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="138" y="156" width="44" height="58" rx="8" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<rect x="206" y="156" width="44" height="58" rx="8" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<rect x="274" y="156" width="44" height="58" rx="8" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<rect x="330" y="156" width="44" height="58" rx="8" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<rect x="156" y="256" width="200" height="72" rx="18" fill="{c1}" stroke="{S}" stroke-width="8"/>',
        ]
    elif dex == 412:  # Burmy: dangling bagworm cloak + curled top hook + bright golden eyes
        s += [
            f'<path d="M256,126 C256,74 294,74 294,104" fill="none" stroke="{c2}" stroke-width="12" stroke-linecap="round"/>',
            f'<polygon points="256,126 154,368 358,368" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="236" r="46" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="238" cy="232" r="11" fill="{c3}"/><circle cx="274" cy="232" r="11" fill="{c3}"/>',
        ]
    elif dex == 413:  # Wormadam: full layered cloak dress + dark moth head + side pom-poms
        s += [
            f'<path d="M168,204 C132,376 380,376 344,204 Z" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<circle cx="154" cy="284" r="32" fill="{c3}" stroke="{S}" stroke-width="7"/><circle cx="358" cy="284" r="32" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="184" r="52" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="236" cy="178" r="11" fill="{eye}"/><circle cx="276" cy="178" r="11" fill="{eye}"/>',
        ]
    elif dex == 414:  # Mothim: golden-orange geometric wings + dark agile moth body
        s += [
            f'<polygon points="236,246 78,126 108,296 226,284" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="276,246 434,126 404,296 286,284" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<circle cx="148" cy="212" r="28" fill="{c2}"/><circle cx="364" cy="212" r="28" fill="{c2}"/>',
            f'<ellipse cx="256" cy="264" rx="34" ry="88" fill="{c3}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="242" cy="204" r="9" fill="{c1}"/><circle cx="270" cy="204" r="9" fill="{c1}"/>',
        ]
    elif dex == 415:  # Combee: triple golden hexagonal honeycomb trio + fluttering wings
        s += [
            f'<polygon points="204,164 256,134 308,164 308,224 256,254 204,224" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="146,248 198,218 250,248 250,308 198,338 146,308" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="262,248 314,218 366,248 366,308 314,338 262,308" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="244,292 256,274 268,292" fill="{c3}"/>',
            f'<circle cx="182" cy="272" r="8" fill="{eye}"/><circle cx="214" cy="272" r="8" fill="{eye}"/>',
            f'<circle cx="298" cy="272" r="8" fill="{eye}"/><circle cx="330" cy="272" r="8" fill="{eye}"/>',
        ]
    elif dex == 416:  # Vespiquen: regal armored queen bee + flared honeycomb gown + crimson forehead gem
        s += [
            f'<polygon points="256,216 146,396 366,396" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<line x1="176" y1="306" x2="336" y2="306" stroke="{c2}" stroke-width="18"/><line x1="162" y1="356" x2="350" y2="356" stroke="{c2}" stroke-width="18"/>',
            f'<circle cx="256" cy="176" r="56" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="256,126 238,156 256,174 274,156" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="232" cy="182" r="10" fill="{c3}"/><circle cx="280" cy="182" r="10" fill="{c3}"/>',
        ]
    elif dex == 417:  # Pachirisu: snow-white electric squirrel + giant curled sky-blue striped tail
        s += [
            f'<path d="M296,366 C426,376 446,166 346,126 C296,106 286,186 336,196" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M356,146 C396,176 396,266 346,326" fill="none" stroke="{c2}" stroke-width="22" stroke-linecap="round"/>',
            f'<ellipse cx="222" cy="316" rx="68" ry="74" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="222" cy="204" r="62" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="186" cy="222" r="14" fill="{c3}"/><circle cx="258" cy="222" r="14" fill="{c3}"/>',
            f'<circle cx="198" cy="196" r="10" fill="{eye}"/><circle cx="246" cy="196" r="10" fill="{eye}"/>',
        ]
    elif dex == 418:  # Buizel: agile orange sea weasel + inflatable yellow neck buoy + twin tails
        s += [
            f'<ellipse cx="256" cy="316" rx="76" ry="78" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="242" rx="92" ry="30" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="176" r="62" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="196" rx="44" ry="26" fill="{c3}"/>',
            f'<circle cx="228" cy="172" r="11" fill="{eye}"/><circle cx="284" cy="172" r="11" fill="{eye}"/>',
        ]
    elif dex == 419:  # Floatzel: streamlined rescue otter + huge curved yellow flotation collar
        s += [
            f'<path d="M136,246 C106,136 406,136 376,246 C356,284 156,284 136,246 Z" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="326" rx="84" ry="82" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="186" r="58" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="232" cy="182" r="10" fill="{eye}"/><circle cx="280" cy="182" r="10" fill="{eye}"/>',
        ]
    elif dex == 420:  # Cherubi: twin glossy cherries joined by curved green stem
        s += [
            f'<path d="M206,226 Q256,112 316,226" fill="none" stroke="{c2}" stroke-width="12" stroke-linecap="round"/>',
            f'<ellipse cx="276" cy="136" rx="34" ry="16" transform="rotate(-24 276 136)" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="206" cy="296" r="78" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="326" cy="316" r="52" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="184" cy="286" r="11" fill="{eye}"/><circle cx="228" cy="286" r="11" fill="{eye}"/>',
        ]
    elif dex == 421:  # Cherrim: closed purple-petal bud / sunny blossom sprite
        s += [
            f'<path d="M256,104 C174,146 154,284 186,368 L256,336 L326,368 C358,284 338,146 256,104 Z" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="112" rx="38" ry="18" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="232" cy="236" r="11" fill="{c3}"/><circle cx="280" cy="236" r="11" fill="{c3}"/>',
        ]
    elif dex == 422:  # Shellos: cute sea slug with yellow-trimmed neck frill + twin head horns
        s += [
            f'<ellipse cx="276" cy="336" rx="108" ry="56" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="216" cy="226" rx="68" ry="74" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="216" cy="284" rx="76" ry="22" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="192" cy="212" r="11" fill="{eye}"/><circle cx="242" cy="212" r="11" fill="{eye}"/>',
        ]
    elif dex == 423:  # Gastrodon: grand broad-backed sea slug + three head/neck eyespot ridges
        s += [
            f'<ellipse cx="276" cy="326" rx="126" ry="74" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="276" cy="356" rx="122" ry="42" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="184" cy="212" r="64" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="184" cy="176" r="14" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="162" cy="216" r="10" fill="{eye}"/><circle cx="206" cy="216" r="10" fill="{eye}"/>',
        ]
    elif dex == 424:  # Ambipom: twin-tailed purple monkey + two giant cream-red palm hands raised high
        s += [
            f'<path d="M196,326 C116,296 106,176 146,146" fill="none" stroke="{c1}" stroke-width="18" stroke-linecap="round"/>',
            f'<path d="M316,326 C396,296 406,176 366,146" fill="none" stroke="{c1}" stroke-width="18" stroke-linecap="round"/>',
            f'<circle cx="146" cy="136" r="38" fill="{c2}" stroke="{S}" stroke-width="8"/><circle cx="366" cy="136" r="38" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="316" rx="76" ry="74" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="196" r="64" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="212" rx="48" ry="32" fill="{c2}"/>',
            f'<circle cx="232" cy="192" r="10" fill="{eye}"/><circle cx="280" cy="192" r="10" fill="{eye}"/>',
        ]
    elif dex == 425:  # Drifloon: floating purple ghost balloon + yellow tape X + fluffy cloud tuft + string hands
        s += [
            f'<path d="M226,316 Q216,386 196,406 M286,316 Q296,386 316,406" fill="none" stroke="{S}" stroke-width="8" stroke-linecap="round"/>',
            f'<circle cx="256" cy="226" r="98" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="126" r="38" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<line x1="224" y1="204" x2="288" y2="268" stroke="{c2}" stroke-width="22" stroke-linecap="round"/>',
            f'<line x1="288" y1="204" x2="224" y2="268" stroke="{c2}" stroke-width="22" stroke-linecap="round"/>',
            f'<circle cx="206" cy="222" r="11" fill="{eye}"/><circle cx="306" cy="222" r="11" fill="{eye}"/>',
        ]
    elif dex == 426:  # Drifblim: stately hot-air phantom blimp + yellow X mask + four dangling ribbons
        s += [
            f'<path d="M186,326 L166,416 M236,336 L226,422 M276,336 L286,422 M326,326 L346,416" stroke="{c1}" stroke-width="14" stroke-linecap="round"/>',
            f'<ellipse cx="256" cy="226" rx="126" ry="108" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="116" r="42" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<line x1="216" y1="204" x2="296" y2="268" stroke="{c2}" stroke-width="20"/><line x1="296" y1="204" x2="216" y2="268" stroke="{c2}" stroke-width="20"/>',
            f'<circle cx="196" cy="224" r="12" fill="{eye}"/><circle cx="316" cy="224" r="12" fill="{eye}"/>',
        ]
    elif dex == 427:  # Buneary: fluffy-eared bunny + coiled cream puff ear + pink nose
        s += [
            f'<ellipse cx="184" cy="126" rx="28" ry="64" transform="rotate(-14 184 126)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="336" cy="146" r="46" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="326" rx="82" ry="72" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="212" r="64" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="228" cy="204" r="11" fill="{eye}"/><circle cx="284" cy="204" r="11" fill="{eye}"/>',
            f'<circle cx="256" cy="224" r="10" fill="{c3}"/>',
        ]
    elif dex == 428:  # Lopunny: sleek long-eared rabbit + huge cream ear-fluffs + fluffy wrist cuffs
        s += [
            f'<ellipse cx="146" cy="242" rx="46" ry="116" transform="rotate(14 146 242)" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="366" cy="242" rx="46" ry="116" transform="rotate(-14 366 242)" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="316" rx="68" ry="86" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="186" r="56" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="232" cy="182" r="10" fill="{eye}"/><circle cx="280" cy="182" r="10" fill="{eye}"/>',
        ]
    elif dex == 429:  # Mismagius: witch-hatted phantom mage + crimson pearl collar + floating robe
        s += [
            f'<path d="M168,232 C146,356 206,396 256,376 C306,396 366,356 344,232 Z" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="158" rx="116" ry="26" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="184,154 256,58 328,154" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<circle cx="216" cy="264" r="16" fill="{c2}" stroke="{S}" stroke-width="5"/><circle cx="256" cy="274" r="18" fill="{c2}" stroke="{S}" stroke-width="5"/><circle cx="296" cy="264" r="16" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="228" cy="206" r="12" fill="{c3}"/><circle cx="284" cy="206" r="12" fill="{c3}"/>',
        ]
    elif dex == 430:  # Honchkrow: mob-boss raven + wide feathered fedora hat + stark white chest beard
        s += [
            f'<ellipse cx="256" cy="146" rx="126" ry="28" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="186,144 256,74 326,144" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="306" rx="108" ry="96" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="196,246 316,246 256,376" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="236,196 256,236 276,196" fill="{eye}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="222" cy="184" r="11" fill="{c3}"/><circle cx="290" cy="184" r="11" fill="{c3}"/>',
        ]
    elif dex == 431:  # Glameow: sassy silver cat + iconic spring-coiled tail + pointed ears
        s += [
            f'<path d="M316,346 C396,346 416,246 356,246 C316,246 326,176 386,176" fill="none" stroke="{c1}" stroke-width="18" stroke-linecap="round"/>',
            f'<ellipse cx="242" cy="316" rx="76" ry="74" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="242" cy="196" r="64" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="184,162 174,104 226,142" fill="{c1}" stroke="{S}" stroke-width="8"/><polygon points="300,162 310,104 258,142" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="218" cy="192" r="12" fill="{c3}"/><circle cx="266" cy="192" r="12" fill="{c3}"/>',
        ]
    elif dex == 432:  # Purugly: enormous grumpy tabby cat + cinched twin-ribbon tail waist
        s += [
            f'<ellipse cx="256" cy="306" rx="126" ry="102" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="326" rx="76" ry="62" fill="{c2}"/>',
            f'<circle cx="256" cy="186" r="68" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M188,162 L148,136 M324,162 L364,136" stroke="{c2}" stroke-width="14" stroke-linecap="round"/>',
            f'<circle cx="226" cy="184" r="12" fill="{eye}"/><circle cx="286" cy="184" r="12" fill="{eye}"/>',
        ]
    elif dex == 433:  # Chingling: golden spherical jingle bell + crimson-white bow ribbon
        s += [
            f'<path d="M184,126 Q256,88 328,126" fill="none" stroke="{c2}" stroke-width="18" stroke-linecap="round"/>',
            f'<circle cx="256" cy="264" r="98" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M168,284 Q256,316 344,284" fill="none" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="222" cy="236" r="12" fill="{eye}"/><circle cx="290" cy="236" r="12" fill="{eye}"/>',
        ]
    elif dex == 434:  # Stunky: purple skunk + cream stripe over enormous fluffy tail
        s += [
            f'<path d="M296,336 C396,336 426,156 326,136 C276,126 286,216 316,246" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="236" cy="306" rx="88" ry="78" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="236" cy="226" rx="64" ry="54" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="236" cy="212" rx="48" ry="26" fill="{c2}"/>',
            f'<circle cx="212" cy="212" r="10" fill="{eye}"/><circle cx="260" cy="212" r="10" fill="{eye}"/>',
        ]
    elif dex == 435:  # Skuntank: heavy-tail purple skunk + forward-curving cannon tail crest
        s += [
            f'<path d="M316,346 C436,284 396,84 256,96 C196,102 226,162 286,162" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="242" cy="316" rx="102" ry="84" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="216" cy="226" r="62" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="216" cy="216" rx="46" ry="26" fill="{c2}"/>',
            f'<circle cx="194" cy="216" r="11" fill="{eye}"/><circle cx="238" cy="216" r="11" fill="{eye}"/>',
        ]
    elif dex == 436:  # Bronzor: ancient bronze mirror disc + 6 edge beads + glowing golden eyes
        s += [
            f'<circle cx="256" cy="256" r="116" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="256" r="82" fill="none" stroke="{c2}" stroke-width="10"/>',
            f'<circle cx="256" cy="146" r="16" fill="{c2}" stroke="{S}" stroke-width="5"/><circle cx="256" cy="366" r="16" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="146" cy="256" r="16" fill="{c2}" stroke="{S}" stroke-width="5"/><circle cx="366" cy="256" r="16" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="216" cy="256" r="20" fill="{c3}" stroke="{S}" stroke-width="5"/><circle cx="296" cy="256" r="20" fill="{c3}" stroke="{S}" stroke-width="5"/>',
        ]
    elif dex == 437:  # Bronzong: floating temple bell + arched yoke arms + glowing crimson eyes
        s += [
            f'<path d="M168,146 C168,74 344,74 344,146" fill="none" stroke="{c1}" stroke-width="24" stroke-linecap="round"/>',
            f'<path d="M164,162 L348,162 L378,386 L134,386 Z" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<rect x="176" y="216" width="160" height="24" fill="{c2}"/><rect x="166" y="296" width="180" height="24" fill="{c2}"/>',
            f'<circle cx="216" cy="264" r="18" fill="{c3}" stroke="{S}" stroke-width="5"/><circle cx="296" cy="264" r="18" fill="{c3}" stroke="{S}" stroke-width="5"/>',
        ]
    elif dex == 438:  # Bonsly: potted miniature bonsai rock + 3 emerald foliage orbs on top
        s += [
            f'<circle cx="212" cy="136" r="34" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="108" r="38" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="300" cy="136" r="34" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="168,216 344,216 312,386 200,386" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<rect x="156" y="204" width="200" height="32" rx="14" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="222" cy="276" r="12" fill="{eye}"/><circle cx="290" cy="276" r="12" fill="{eye}"/>',
        ]
    elif dex == 439:  # Mime Jr.: cheerful clown baby + tall blue bent jester cap + red nose
        s += [
            f'<path d="M188,204 Q236,68 336,104 L288,196 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<circle cx="336" cy="104" r="18" fill="#fff" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="256" cy="326" rx="74" ry="68" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="226" r="64" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="236" r="16" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="224" cy="212" r="10" fill="{eye}"/><circle cx="288" cy="212" r="10" fill="{eye}"/>',
        ]
    elif dex == 440:  # Happiny: round pink egg-baby + ponytail top curl + white oval stone pouch
        s += [
            f'<path d="M256,148 Q284,88 256,88 Q228,88 246,148" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="264" r="112" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M156,296 Q256,376 356,296 L342,356 Q256,406 170,356 Z" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="256" cy="316" rx="34" ry="42" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="218" cy="226" r="12" fill="{eye}"/><circle cx="294" cy="226" r="12" fill="{eye}"/>',
        ]

    return s
