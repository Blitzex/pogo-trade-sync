"""Bespoke stylized-geometric SVG creature specs for Johto #201-#251 + regional forms."""
from __future__ import annotations
from typing import Dict, List

SPECIES_BATCH_201_251: Dict[int, dict] = {
    201: {"n": "Unown",      "np": ("#1f2029","#1e293b","#ffffff","#475569","#0f172a"), "sp": ("#162a45","#2563eb","#ffffff","#60a5fa","#0f172a"), "sc": 0.94},
    202: {"n": "Wobbuffet",  "np": ("#162e42","#38bdf8","#1e293b","#0284c7","#ffffff"), "sp": ("#3d2036","#ec4899","#1e293b","#db2777","#ffffff"), "sc": 0.96},
    203: {"n": "Girafarig",  "np": ("#3a3016","#facc15","#451a03","#f472b6","#ffffff"), "sp": ("#242d40","#fde047","#2563eb","#38bdf8","#ffffff"), "sc": 0.98},
    204: {"n": "Pineco",     "np": ("#193438","#2e868c","#164e63","#5eead4","#dc2626"), "sp": ("#382e14","#eab308","#854d0e","#fde047","#dc2626"), "sc": 0.91},
    205: {"n": "Forretress", "np": ("#2b2236","#94a3b8","#dc2626","#475569","#facc15"), "sp": ("#382e14","#eab308","#ca8a04","#854d0e","#f8fafc"), "sc": 0.99},
    206: {"n": "Dunsparce",  "np": ("#383118","#fef08a","#38bdf8","#f8fafc","#1e293b"), "sp": ("#382236","#fef08a","#f472b6","#f8fafc","#1e293b"), "sc": 0.93},
    207: {"n": "Gligar",     "np": ("#382038","#d946ef","#7e22ce","#f472b6","#facc15"), "sp": ("#1a2645","#6366f1","#312e81","#818cf8","#facc15"), "sc": 0.95},
    208: {"n": "Steelix",    "np": ("#242830","#94a3b8","#cbd5e1","#475569","#dc2626"), "sp": ("#3a3014","#eab308","#fde047","#a16207","#dc2626"), "sc": 1.00},
    209: {"n": "Snubbull",   "np": ("#3d2434","#f9a8d4","#2563eb","#1e293b","#ffffff"), "sp": ("#2b2442","#c4b5fd","#9333ea","#1e293b","#ffffff"), "sc": 0.91},
    210: {"n": "Granbull",   "np": ("#2e1f3d","#c084fc","#1e293b","#ffffff","#7e22ce"), "sp": ("#382b1e","#fed7aa","#1e293b","#ffffff","#ea580c"), "sc": 0.98},
    211: {"n": "Qwilfish",   "np": ("#173238","#2dd4bf","#fef3c7","#f43f5e","#1e293b"), "sp": ("#382038","#f472b6","#fef3c7","#ef4444","#1e293b"), "sc": 0.92},
    212: {"n": "Scizor",     "np": ("#3d1818","#dc2626","#1e293b","#cbd5e1","#facc15"), "sp": ("#1e3a1c","#4ade80","#1e293b","#cbd5e1","#facc15"), "sc": 1.00},
    213: {"n": "Shuckle",    "np": ("#3d1c1c","#dc2626","#facc15","#fef3c7","#1e293b"), "sp": ("#162845","#2563eb","#facc15","#fef3c7","#1e293b"), "sc": 0.91},
    214: {"n": "Heracross",  "np": ("#172645","#2563eb","#1e3a8a","#facc15","#ffffff"), "sp": ("#3d1f36","#ec4899","#be185d","#facc15","#ffffff"), "sc": 1.00},
    215: {"n": "Sneasel",    "np": ("#1b2236","#334155","#f43f5e","#facc15","#ffffff"), "sp": ("#3d2034","#f472b6","#facc15","#fde047","#ffffff"), "sc": 0.94},
    216: {"n": "Teddiursa",  "np": ("#382819","#d98a3c","#fef3c7","#78350f","#1e293b"), "sp": ("#1e3a22","#4ade80","#fef3c7","#15803d","#1e293b"), "sc": 0.90},
    217: {"n": "Ursaring",   "np": ("#332518","#9a5b32","#facc15","#78350f","#1e293b"), "sp": ("#1e3820","#22c55e","#fef08a","#15803d","#1e293b"), "sc": 1.00},
    218: {"n": "Slugma",     "np": ("#3d1d16","#ef4444","#f97316","#facc15","#1e293b"), "sp": ("#262930","#cbd5e1","#94a3b8","#facc15","#1e293b"), "sc": 0.91},
    219: {"n": "Magcargo",   "np": ("#3d1c16","#ef4444","#94a3b8","#facc15","#1e293b"), "sp": ("#2d1c3d","#a855f7","#94a3b8","#facc15","#1e293b"), "sc": 0.97},
    220: {"n": "Swinub",     "np": ("#36281c","#a86938","#78350f","#f472b6","#1e293b"), "sp": ("#1e3822","#4ade80","#166534","#f472b6","#1e293b"), "sc": 0.90},
    221: {"n": "Piloswine",  "np": ("#332518","#9a5b32","#f8fafc","#78350f","#1e293b"), "sp": ("#383114","#eab308","#f8fafc","#a16207","#1e293b"), "sc": 0.97},
    222: {"n": "Corsola",    "np": ("#3d2432","#f472b6","#f8fafc","#fbcfe8","#1e293b"), "sp": ("#162f42","#38bdf8","#f8fafc","#bae6fd","#1e293b"), "sc": 0.92},
    223: {"n": "Remoraid",   "np": ("#1e2e3d","#93c5fd","#f8fafc","#475569","#1e293b"), "sp": ("#2e1e3d","#c084fc","#f8fafc","#7e22ce","#1e293b"), "sc": 0.90},
    224: {"n": "Octillery",  "np": ("#3d1a1c","#dc2626","#facc15","#ef4444","#1e293b"), "sp": ("#363016","#ca8a04","#fde047","#eab308","#1e293b"), "sc": 0.98},
    225: {"n": "Delibird",   "np": ("#3d1a1c","#dc2626","#f8fafc","#facc15","#1e293b"), "sp": ("#2e1c3d","#9333ea","#f8fafc","#facc15","#1e293b"), "sc": 0.95},
    226: {"n": "Mantine",    "np": ("#1a2b42","#60a5fa","#e0f2fe","#1e3a8a","#1e293b"), "sp": ("#162f42","#38bdf8","#f0f9ff","#0369a1","#1e293b"), "sc": 1.00},
    227: {"n": "Skarmory",   "np": ("#242933","#cbd5e1","#dc2626","#64748b","#facc15"), "sp": ("#332d1c","#d4b457","#22c55e","#854d0e","#facc15"), "sc": 1.00},
    228: {"n": "Houndour",   "np": ("#1e1d24","#1e293b","#ea580c","#f8fafc","#dc2626"), "sp": ("#172845","#2563eb","#ea580c","#f8fafc","#dc2626"), "sc": 0.92},
    229: {"n": "Houndoom",   "np": ("#1c1b22","#1e293b","#ea580c","#e2e8f0","#dc2626"), "sp": ("#162642","#1d4ed8","#ea580c","#e2e8f0","#dc2626"), "sc": 1.00},
    230: {"n": "Kingdra",    "np": ("#152b45","#38bdf8","#fef3c7","#1d4ed8","#dc2626"), "sp": ("#2b1c42","#9333ea","#fef3c7","#7e22ce","#dc2626"), "sc": 1.00},
    231: {"n": "Phanpy",     "np": ("#182f42","#7dd3fc","#ef4444","#38bdf8","#1e293b"), "sp": ("#1e3342","#bae6fd","#ef4444","#7dd3fc","#1e293b"), "sc": 0.91},
    232: {"n": "Donphan",    "np": ("#222630","#94a3b8","#334155","#f8fafc","#1e293b"), "sp": ("#36281c","#b88456","#78350f","#f8fafc","#1e293b"), "sc": 0.99},
    233: {"n": "Porygon2",   "np": ("#381f2c","#f43f5e","#38bdf8","#fda4af","#1e293b"), "sp": ("#1c2645","#3b82f6","#a855f7","#7dd3fc","#1e293b"), "sc": 0.94},
    234: {"n": "Stantler",   "np": ("#36281c","#c48a54","#fef3c7","#78350f","#1e293b"), "sp": ("#1f3a20","#4ade80","#fef3c7","#166534","#1e293b"), "sc": 0.98},
    235: {"n": "Smeargle",   "np": ("#332d22","#fef3c7","#a8794b","#22c55e","#1e293b"), "sp": ("#382820","#fef3c7","#b87943","#dc2626","#1e293b"), "sc": 0.95},
    236: {"n": "Tyrogue",    "np": ("#332433","#d8b4fe","#92400e","#f472b6","#1e293b"), "sp": ("#222842","#c4b5fd","#2563eb","#38bdf8","#1e293b"), "sc": 0.89},
    237: {"n": "Hitmontop",  "np": ("#222b3d","#60a5fa","#b88456","#f8fafc","#1e293b"), "sp": ("#2e1e3d","#c084fc","#a855f7","#f8fafc","#1e293b"), "sc": 0.97},
    238: {"n": "Smoochum",   "np": ("#3d2434","#f472b6","#facc15","#fef08a","#1e293b"), "sp": ("#382038","#f9a8d4","#fde047","#fef9c3","#1e293b"), "sc": 0.88},
    239: {"n": "Elekid",     "np": ("#3a3114","#facc15","#1e293b","#fef08a","#0f172a"), "sp": ("#3a3218","#fde047","#1e293b","#fef9c3","#0f172a"), "sc": 0.89},
    240: {"n": "Magby",      "np": ("#3d1d16","#ef4444","#facc15","#f97316","#1e293b"), "sp": ("#3a2916","#f59e0b","#fef08a","#fb923c","#1e293b"), "sc": 0.89},
    241: {"n": "Miltank",    "np": ("#3d2432","#f9a8d4","#fef3c7","#1e293b","#38bdf8"), "sp": ("#162f42","#38bdf8","#fef3c7","#1e293b","#60a5fa"), "sc": 0.97},
    242: {"n": "Blissey",    "np": ("#3d2433","#f9a8d4","#ffffff","#fef3c7","#1e293b"), "sp": ("#3d2838","#fbcfe8","#ffffff","#fef3c7","#1e293b"), "sc": 1.00},
    243: {"n": "Raikou",     "np": ("#3a3114","#facc15","#7c3aed","#1e293b","#38bdf8"), "sp": ("#3d2614","#f97316","#facc15","#1e293b","#dc2626"), "sc": 1.00},
    244: {"n": "Entei",      "np": ("#3b2218","#b86938","#dc2626","#cbd5e1","#facc15"), "sp": ("#332524","#78554a","#64748b","#cbd5e1","#facc15"), "sc": 1.00},
    245: {"n": "Suicune",    "np": ("#162c45","#38bdf8","#9333ea","#e0f2fe","#dc2626"), "sp": ("#162645","#2563eb","#38bdf8","#e0f2fe","#dc2626"), "sc": 1.00},
    246: {"n": "Larvitar",   "np": ("#22381c","#84cc16","#dc2626","#1e293b","#facc15"), "sp": ("#1e3a1c","#4ade80","#a855f7","#1e293b","#facc15"), "sc": 0.90},
    247: {"n": "Pupitar",    "np": ("#1e2e42","#60a5fa","#334155","#93c5fd","#dc2626"), "sp": ("#2c1e42","#a855f7","#334155","#c4b5fd","#dc2626"), "sc": 0.95},
    248: {"n": "Tyranitar",  "np": ("#1f381c","#65a30d","#38bdf8","#1e293b","#dc2626"), "sp": ("#382e18","#ca8a04","#a855f7","#1e293b","#dc2626"), "sc": 1.00},
    249: {"n": "Lugia",      "np": ("#182842","#f8fafc","#1d4ed8","#60a5fa","#1e293b"), "sp": ("#3b1c2c","#f8fafc","#e11d48","#f472b6","#1e293b"), "sc": 1.00},
    250: {"n": "Ho-Oh",      "np": ("#3d1c16","#dc2626","#facc15","#22c55e","#f8fafc"), "sp": ("#3a3014","#facc15","#cbd5e1","#f97316","#f8fafc"), "sc": 1.00},
    251: {"n": "Celebi",     "np": ("#1d3a22","#86efac","#22c55e","#38bdf8","#1e293b"), "sp": ("#3d2034","#f9a8d4","#ec4899","#38bdf8","#1e293b"), "sc": 0.94},
}

REGIONAL_OVERRIDES_201_251: Dict[str, dict] = {
    "f-211-hisui": {"np": ("#241c33","#334155","#f43f5e","#7e22ce","#f8fafc"), "sp": ("#2e1e3d","#a855f7","#f472b6","#581c87","#f8fafc")},
    "f-215-hisui": {"np": ("#2d2438","#cbd5e1","#a855f7","#f472b6","#1e293b"), "sp": ("#383118","#facc15","#64748b","#f97316","#1e293b")},
    "f-222-galar": {"np": ("#24262e","#e2e8f0","#cbd5e1","#94a3b8","#475569"), "sp": ("#332433","#f1f5f9","#f9a8d4","#cbd5e1","#475569")},
}


def build_body_201_251(dex: int, c1: str, c2: str, c3: str, eye: str) -> List[str]:
    S = "#0f172a"
    s: List[str] = []

    if dex == 201:  # Unown: ancient geometric glyph (A-rune) with wide central white eye
        s += [
            f'<path d="M256,88 L154,386 M256,88 L358,386 M184,316 L328,316" stroke="{c1}" stroke-width="26" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="212" r="78" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="212" r="52" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="212" r="22" fill="{eye}"/>',
        ]
    elif dex == 202:  # Wobbuffet: tall cyan punching bag saluting forehead + sneaky black tail with eyes
        s += [
            f'<ellipse cx="364" cy="348" rx="46" ry="30" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="354" cy="344" r="7" fill="{eye}"/><circle cx="378" cy="344" r="7" fill="{eye}"/>',
            f'<rect x="174" y="128" width="164" height="264" rx="76" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M214,204 L240,214 L214,224 M298,204 L272,214 L298,224" fill="none" stroke="{S}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M218,266 Q256,282 294,266 Q256,246 218,266 Z" fill="{S}"/>',
            f'<ellipse cx="144" cy="242" rx="28" ry="56" transform="rotate(-24 144 242)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
        ]
    elif dex == 203:  # Girafarig: yellow front giraffe + dark brown hind half + biting tail head
        s += [
            f'<ellipse cx="304" cy="306" rx="78" ry="64" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="394" cy="276" r="28" fill="{c2}" stroke="{S}" stroke-width="7"/><circle cx="390" cy="272" r="5" fill="{eye}"/>',
            f'<ellipse cx="212" cy="306" rx="64" ry="64" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="184" y="156" width="54" height="122" rx="24" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="204" cy="148" rx="52" ry="38" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="164" cy="160" rx="22" ry="18" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="196" cy="144" r="9" fill="{S}"/>',
        ]
    elif dex == 204:  # Pineco: armored teal pinecone scales + peering crimson eyes
        s += [
            f'<polygon points="256,88 156,196 356,196" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="256,136 136,264 376,264" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="256,184 146,342 366,342" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="256,396 174,342 338,342" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<rect x="196" y="222" width="120" height="44" rx="18" fill="{S}"/>',
            f'<circle cx="228" cy="244" r="12" fill="{eye}"/><circle cx="284" cy="244" r="12" fill="{eye}"/>',
        ]
    elif dex == 205:  # Forretress: heavy steel shell fortress + crimson inner core + 4 cannon ports
        s += [
            f'<rect x="108" y="182" width="64" height="32" rx="12" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="340" y="182" width="64" height="32" rx="12" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="264" rx="134" ry="118" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="264" rx="112" ry="52" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="184" y="242" width="144" height="44" rx="18" fill="{S}"/>',
            f'<circle cx="222" cy="264" r="12" fill="{eye}"/><circle cx="290" cy="264" r="12" fill="{eye}"/>',
        ]
    elif dex == 206:  # Dunsparce: plump yellow/blue striped land-snake + tiny white wings + drill tail
        s += [
            f'<polygon points="348,296 426,274 358,334" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="246" cy="296" rx="116" ry="68" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M184,234 Q256,266 326,234 L344,274 Q256,306 168,274 Z" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="246" cy="212" rx="44" ry="20" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<path d="M168,292 L198,292" stroke="{eye}" stroke-width="8" stroke-linecap="round"/>',
        ]
    elif dex == 207:  # Gligar: winged violet scorpion + twin pincers + barbed tail + grinning tongue
        s += [
            f'<polygon points="212,246 92,158 124,296 204,306" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="300,246 420,158 388,296 308,306" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M256,364 Q346,414 396,356" fill="none" stroke="{c1}" stroke-width="20" stroke-linecap="round"/>',
            f'<polygon points="384,344 416,326 408,366" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="256" cy="256" r="76" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="204,192 174,116 238,174" fill="{c1}" stroke="{S}" stroke-width="8"/><polygon points="308,192 338,116 274,174" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="230" cy="246" r="12" fill="{S}"/><circle cx="282" cy="246" r="12" fill="{S}"/>',
            f'<ellipse cx="256" cy="296" rx="18" ry="14" fill="{c3}" stroke="{S}" stroke-width="5"/>',
        ]
    elif dex == 208:  # Steelix: colossal iron serpent + massive steel jaw + spiked segments + red eyes
        for cx, cy, r in ((362, 366, 36), (304, 376, 44), (232, 368, 48), (168, 326, 52), (162, 252, 54)):
            s += [f'<polygon points="{cx},{cy-r} {cx+r},{cy} {cx},{cy+r} {cx-r},{cy}" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>']
        s += [
            f'<polygon points="184,148 308,118 378,176 364,256 266,282 192,232" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="236,216 364,216 350,256 248,256" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="256,166 308,178 272,192" fill="{eye}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 209:  # Snubbull: pink fairy bulldog + blue polka-dot dress + protruding lower fangs
        s += [
            f'<path d="M184,386 L208,266 L304,266 L328,386 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<circle cx="232" cy="326" r="12" fill="{c3}"/><circle cx="282" cy="346" r="12" fill="{c3}"/>',
            f'<ellipse cx="256" cy="202" rx="84" ry="72" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="196,144 156,104 226,136" fill="{c1}" stroke="{S}" stroke-width="8"/><polygon points="316,144 356,104 286,136" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="212,248 224,220 236,248" fill="{eye}" stroke="{S}" stroke-width="5"/><polygon points="276,248 288,220 300,248" fill="{eye}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="226" cy="196" r="11" fill="{S}"/><circle cx="286" cy="196" r="11" fill="{S}"/>',
        ]
    elif dex == 210:  # Granbull: tough lavender bulldog + black spiked collar + huge white tusks
        s += [
            f'<ellipse cx="256" cy="316" rx="88" ry="84" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="184" y="242" width="144" height="28" rx="10" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="256" cy="186" r="68" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="204,238 220,186 238,238" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="274,238 292,186 308,238" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="214,166 244,176 220,184" fill="{S}"/><polygon points="298,166 268,176 292,184" fill="{S}"/>',
        ]
    elif dex == 211:  # Qwilfish: spiky teal pufferfish + cream lower belly + big pink lips + paddle tail
        for ang in range(0, 360, 45):
            s += [f'<polygon points="244,142 256,86 268,142" transform="rotate({ang} 256 264)" fill="{c1}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>']
        s += [
            f'<circle cx="256" cy="264" r="102" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M164,284 Q256,374 348,284 Z" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="256" cy="296" rx="26" ry="16" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="218" cy="236" r="16" fill="#fff" stroke="{S}" stroke-width="5"/><circle cx="294" cy="236" r="16" fill="#fff" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="218" cy="236" r="6" fill="{eye}"/><circle cx="294" cy="236" r="6" fill="{eye}"/>',
        ]
    elif dex == 212:  # Scizor: armored crimson mantis + giant eye-spotted pincer claws + silver wings
        s += [
            f'<polygon points="222,232 104,132 146,232" fill="{c3}" opacity="0.85" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="290,232 408,132 366,232" fill="{c3}" opacity="0.85" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<circle cx="128" cy="284" r="46" fill="{c1}" stroke="{S}" stroke-width="9"/><circle cx="128" cy="284" r="14" fill="{eye}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="384" cy="284" r="46" fill="{c1}" stroke="{S}" stroke-width="9"/><circle cx="384" cy="284" r="14" fill="{eye}" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="256" cy="306" rx="58" ry="82" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="218" y="294" width="76" height="22" rx="8" fill="{c2}"/>',
            f'<polygon points="204,166 256,104 308,166 284,226 228,226" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="218,174 246,184 222,194" fill="{eye}"/><polygon points="294,174 266,184 290,194" fill="{eye}"/>',
        ]
    elif dex == 213:  # Shuckle: bright red perforated rock-shell + noodly yellow head & limbs
        s += [
            f'<path d="M188,284 Q124,256 126,186" fill="none" stroke="{c2}" stroke-width="28" stroke-linecap="round"/>',
            f'<circle cx="126" cy="176" r="26" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="118" cy="174" r="5" fill="{eye}"/><circle cx="136" cy="174" r="5" fill="{eye}"/>',
            f'<ellipse cx="274" cy="284" rx="116" ry="96" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="242" cy="242" r="22" fill="{c3}" stroke="{S}" stroke-width="6"/><circle cx="316" cy="264" r="22" fill="{c3}" stroke="{S}" stroke-width="6"/><circle cx="268" cy="322" r="22" fill="{c3}" stroke="{S}" stroke-width="6"/>',
        ]
    elif dex == 214:  # Heracross: cobalt rhinoceros beetle + grand cross-tipped stag horn + golden eyes
        s += [
            f'<path d="M256,174 L256,76 M216,104 L256,76 L296,104" fill="none" stroke="{c1}" stroke-width="24" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="304" rx="88" ry="94" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="196" r="64" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="226" cy="196" rx="16" ry="18" fill="{c3}" stroke="{S}" stroke-width="5"/><ellipse cx="286" cy="196" rx="16" ry="18" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="226" cy="196" r="6" fill="{S}"/><circle cx="286" cy="196" r="6" fill="{S}"/>',
            f'<rect x="134" y="256" width="44" height="86" rx="18" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="334" y="256" width="44" height="86" rx="18" fill="{c1}" stroke="{S}" stroke-width="8"/>',
        ]
    elif dex == 215:  # Sneasel: sharp dark weasel + crimson ear feather + golden forehead gem + white claws
        s += [
            f'<polygon points="184,162 114,96 204,132" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="316" rx="64" ry="74" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="192" r="58" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="164" r="12" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<polygon points="216,188 246,198 220,206" fill="{c2}"/><polygon points="296,188 266,198 292,206" fill="{c2}"/>',
            f'<polygon points="164,284 114,326 178,316" fill="{eye}" stroke="{S}" stroke-width="6"/><polygon points="348,284 398,326 334,316" fill="{eye}" stroke="{S}" stroke-width="6"/>',
        ]
    elif dex == 216:  # Teddiursa: cute caramel bear cub + glowing cream crescent moon on forehead
        s += [
            f'<circle cx="192" cy="144" r="32" fill="{c1}" stroke="{S}" stroke-width="8"/><circle cx="320" cy="144" r="32" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="316" rx="74" ry="78" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="196" r="68" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M236,154 A20,20 0 1,0 276,154 A14,14 0 1,1 236,154 Z" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            f'<ellipse cx="256" cy="222" rx="34" ry="24" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="226" cy="196" r="10" fill="{eye}"/><circle cx="286" cy="196" r="10" fill="{eye}"/>',
        ]
    elif dex == 217:  # Ursaring: towering brown grizzly + bold golden chest ring + spiked shoulders
        s += [
            f'<circle cx="196" cy="136" r="28" fill="{c1}" stroke="{S}" stroke-width="8"/><circle cx="316" cy="136" r="28" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="306" rx="108" ry="96" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="306" r="46" fill="none" stroke="{c2}" stroke-width="18"/>',
            f'<circle cx="256" cy="176" r="60" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="218,166 246,176 222,184" fill="{eye}"/><polygon points="294,166 266,176 290,184" fill="{eye}"/>',
            f'<ellipse cx="256" cy="204" rx="34" ry="22" fill="{c3}" stroke="{S}" stroke-width="6"/>',
        ]
    elif dex == 218:  # Slugma: molten lava slug + glowing yellow eyes + flame-tipped crest
        s += [
            f'<path d="M126,386 Q134,284 196,256 L196,176 Q226,104 256,144 Q286,98 308,166 L308,266 Q388,296 394,386 Z" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<circle cx="228" cy="204" r="20" fill="{c3}" stroke="{S}" stroke-width="5"/><circle cx="284" cy="204" r="20" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="228" cy="204" r="7" fill="{eye}"/><circle cx="284" cy="204" r="7" fill="{eye}"/>',
        ]
    elif dex == 219:  # Magcargo: lava snail carrying hardened glowing volcanic boulder shell
        s += [
            f'<circle cx="304" cy="242" r="96" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M126,386 C126,284 176,226 212,186 C236,156 266,186 256,246 L256,316 C322,316 382,344 394,386 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<circle cx="204" cy="212" r="16" fill="{c3}" stroke="{S}" stroke-width="5"/><circle cx="240" cy="212" r="16" fill="{c3}" stroke="{S}" stroke-width="5"/>',
        ]
    elif dex == 220:  # Swinub: fuzzy striped brown piglet mound + pink snout
        s += [
            f'<path d="M124,356 C124,204 388,204 388,356 Z" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M174,242 L204,354 M256,212 L256,354 M338,242 L308,354" stroke="{c2}" stroke-width="18" stroke-linecap="round"/>',
            f'<ellipse cx="256" cy="316" rx="34" ry="22" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="244" cy="316" r="5" fill="{eye}"/><circle cx="268" cy="316" r="5" fill="{eye}"/>',
        ]
    elif dex == 221:  # Piloswine: shaggy mammoth boar + big white tusks + humpback fur
        s += [
            f'<path d="M116,374 C116,174 396,174 396,374 Z" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="184,334 148,256 214,316" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="328,334 364,256 298,316" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="316" rx="38" ry="24" fill="#f472b6" stroke="{S}" stroke-width="7"/>',
        ]
    elif dex == 222:  # Corsola: cheerful pink coral reef + branching white-tipped antlers + white belly
        s += [
            f'<path d="M256,184 L256,96 M204,196 L154,116 M308,196 L358,116 M184,148 L142,162 M328,148 L370,162" stroke="{c1}" stroke-width="24" stroke-linecap="round"/>',
            f'<ellipse cx="256" cy="296" rx="108" ry="88" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M164,316 Q256,396 348,316 Z" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="222" cy="272" r="11" fill="{eye}"/><circle cx="290" cy="272" r="11" fill="{eye}"/>',
            f'<path d="M236,304 Q256,320 276,304" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
        ]
    elif dex == 223:  # Remoraid: sleek torpedo fish + striped dorsal fins + twin white tail flukes
        s += [
            f'<polygon points="334,264 416,204 394,264 416,324" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="242" cy="264" rx="112" ry="62" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="226" y="212" width="18" height="104" fill="{c3}" opacity="0.65"/><rect x="266" y="212" width="18" height="104" fill="{c3}" opacity="0.65"/>',
            f'<circle cx="176" cy="252" r="14" fill="#fff" stroke="{S}" stroke-width="5"/><circle cx="176" cy="252" r="5" fill="{eye}"/>',
        ]
    elif dex == 224:  # Octillery: crimson octopus + golden suction cups + tubular cannon mouth
        s += [
            f'<path d="M174,316 Q116,356 112,396 M224,334 Q196,386 184,404 M288,334 Q316,386 328,404 M338,316 Q396,356 400,396" fill="none" stroke="{c1}" stroke-width="26" stroke-linecap="round"/>',
            f'<circle cx="256" cy="226" r="102" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="284" r="34" fill="{c3}" stroke="{S}" stroke-width="8"/><circle cx="256" cy="284" r="16" fill="{S}"/>',
            f'<circle cx="216" cy="222" r="18" fill="{c2}" stroke="{S}" stroke-width="5"/><circle cx="296" cy="222" r="18" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="216" cy="222" r="6" fill="{eye}"/><circle cx="296" cy="222" r="6" fill="{eye}"/>',
        ]
    elif dex == 225:  # Delibird: festive crimson penguin + fluffy white beard + gift-sack tail
        s += [
            f'<circle cx="364" cy="276" r="56" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="242" cy="306" rx="82" ry="92" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="242" cy="306" rx="54" ry="64" fill="{c2}"/>',
            f'<circle cx="242" cy="184" r="58" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="222,202 262,202 242,232" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="220" cy="182" r="10" fill="{eye}"/><circle cx="264" cy="182" r="10" fill="{eye}"/>',
        ]
    elif dex == 226:  # Mantine: graceful wide manta ray gliding with twin antennae + smiling belly
        s += [
            f'<polygon points="256,164 82,246 154,344 256,316 358,344 430,246" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="272" rx="74" ry="52" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="226" cy="264" r="10" fill="{eye}"/><circle cx="286" cy="264" r="10" fill="{eye}"/>',
            f'<path d="M236,290 Q256,304 276,290" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
        ]
    elif dex == 227:  # Skarmory: razor-edged steel raptor + crimson sword-feather wings + crested head
        s += [
            f'<polygon points="220,236 82,126 118,284 204,296" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="292,236 430,126 394,284 308,296" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="212,246 118,162 154,274" fill="{c1}"/><polygon points="300,246 394,162 358,274" fill="{c1}"/>',
            f'<ellipse cx="256" cy="296" rx="54" ry="80" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="218,154 256,88 294,154 276,214 236,214" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="236,184 276,184 256,226" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="234" cy="166" r="8" fill="{eye}"/><circle cx="278" cy="166" r="8" fill="{eye}"/>',
        ]
    elif dex == 228:  # Houndour: dark hellhound pup + white skull forehead plate + orange snout & anklets
        s += [
            f'<rect x="168" y="252" width="176" height="112" rx="48" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="196" y="256" width="120" height="22" rx="8" fill="{c3}"/>',
            f'<circle cx="256" cy="186" r="60" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="216,136 296,136 278,176 234,176" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="214" rx="34" ry="22" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<polygon points="220,182 246,192 224,200" fill="{eye}"/><polygon points="292,182 266,192 288,200" fill="{eye}"/>',
            f'<rect x="184" y="346" width="34" height="58" rx="12" fill="{c1}" stroke="{S}" stroke-width="8"/><rect x="294" y="346" width="34" height="58" rx="12" fill="{c1}" stroke="{S}" stroke-width="8"/>',
        ]
    elif dex == 229:  # Houndoom: demonic hound + giant swept-back curved bone horns + ribcage armor
        s += [
            f'<path d="M214,148 Q126,76 154,186 M298,148 Q386,76 358,186" fill="none" stroke="{c3}" stroke-width="22" stroke-linecap="round"/>',
            f'<rect x="164" y="246" width="184" height="116" rx="48" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M196,264 L316,264 M206,292 L306,292" stroke="{c3}" stroke-width="12" stroke-linecap="round"/>',
            f'<circle cx="256" cy="184" r="56" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="214" rx="34" ry="20" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<polygon points="220,178 246,188 224,196" fill="{eye}"/><polygon points="292,178 266,188 288,196" fill="{eye}"/>',
            f'<rect x="184" y="346" width="34" height="60" rx="12" fill="{c1}" stroke="{S}" stroke-width="8"/><rect x="294" y="346" width="34" height="60" rx="12" fill="{c1}" stroke="{S}" stroke-width="8"/>',
        ]
    elif dex == 230:  # Kingdra: regal deep-blue sea dragon + sweeping twin head crests + curled tail
        s += [
            f'<path d="M256,368 C256,416 184,414 184,368 C184,336 226,336 232,368" fill="none" stroke="{c1}" stroke-width="28" stroke-linecap="round"/>',
            f'<polygon points="284,146 396,86 336,196 394,256 304,274" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="292" rx="62" ry="76" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="232" cy="296" rx="32" ry="56" fill="{c2}"/>',
            f'<circle cx="256" cy="176" r="56" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="132" y="170" width="76" height="24" rx="10" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="222,162 256,174 230,186" fill="{eye}"/>',
        ]
    elif dex == 231:  # Phanpy: baby sky-blue elephant + flapping big ears + curled trunk with red band
        s += [
            f'<ellipse cx="148" cy="226" rx="54" ry="72" fill="{c1}" stroke="{S}" stroke-width="9"/><ellipse cx="364" cy="226" rx="54" ry="72" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="286" rx="92" ry="88" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M256,246 Q256,336 312,326" fill="none" stroke="{c1}" stroke-width="34" stroke-linecap="round"/>',
            f'<rect x="242" y="264" width="28" height="16" rx="6" fill="{c2}"/>',
            f'<circle cx="218" cy="236" r="11" fill="{eye}"/><circle cx="294" cy="236" r="11" fill="{eye}"/>',
        ]
    elif dex == 232:  # Donphan: armored tire-tread elephant + massive curved white tusks + dark crest
        s += [
            f'<ellipse cx="256" cy="276" rx="124" ry="104" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="220" y="156" width="72" height="224" rx="28" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="184,316 114,256 174,356" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="328,316 398,256 338,356" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="196" cy="236" r="11" fill="{eye}"/><circle cx="316" cy="236" r="11" fill="{eye}"/>',
        ]
    elif dex == 233:  # Porygon2: smooth glossy rounded cyber-duck (coral pink + cyan belly)
        s += [
            f'<ellipse cx="256" cy="306" rx="96" ry="74" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="322" rx="66" ry="44" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="186" r="56" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="192" cy="196" rx="34" ry="16" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="238" cy="176" r="14" fill="#fff" stroke="{S}" stroke-width="5"/><circle cx="238" cy="176" r="5" fill="{eye}"/>',
        ]
    elif dex == 234:  # Stantler: graceful tan stag + huge curving antlers framing glowing orbs
        s += [
            f'<path d="M214,154 C144,116 144,68 206,82 C188,108 196,128 226,144 M298,154 C368,116 368,68 306,82 C324,108 316,128 286,144" fill="none" stroke="{c3}" stroke-width="16" stroke-linecap="round"/>',
            f'<circle cx="182" cy="108" r="16" fill="{eye}"/><circle cx="330" cy="108" r="16" fill="{eye}"/>',
            f'<ellipse cx="256" cy="306" rx="84" ry="68" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="186" rx="52" ry="46" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="212" r="18" fill="{c3}"/>',
            f'<circle cx="232" cy="182" r="9" fill="{eye}"/><circle cx="280" cy="182" r="9" fill="{eye}"/>',
        ]
    elif dex == 235:  # Smeargle: artistic beagle + beret-shaped head + paintbrush tail dripping paint
        s += [
            f'<path d="M312,344 Q404,316 394,204" fill="none" stroke="{c1}" stroke-width="18" stroke-linecap="round"/>',
            f'<circle cx="394" cy="188" r="24" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="256" cy="316" rx="68" ry="76" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="196" rx="64" ry="52" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="144" rx="72" ry="28" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="230" cy="196" r="10" fill="{eye}"/><circle cx="282" cy="196" r="10" fill="{eye}"/>',
        ]
    elif dex == 236:  # Tyrogue: determined martial-arts kid + 3 head spikes + brown karate shorts
        s += [
            f'<polygon points="218,136 226,86 248,126 256,78 264,126 286,86 294,136" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<rect x="204" y="246" width="104" height="126" rx="34" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="204" y="316" width="104" height="56" rx="18" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="186" r="56" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="222,182 248,190 226,198" fill="{eye}"/><polygon points="290,182 264,190 286,198" fill="{eye}"/>',
        ]
    elif dex == 237:  # Hitmontop: spinning blue-and-tan capoeira top balanced inverted on head spike
        s += [
            f'<polygon points="236,348 276,348 256,412" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="306" r="62" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="216" rx="74" ry="58" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M188,186 L108,136 M324,186 L404,136" stroke="{c2}" stroke-width="26" stroke-linecap="round"/>',
            f'<circle cx="234" cy="316" r="9" fill="{eye}"/><circle cx="278" cy="316" r="9" fill="{eye}"/>',
        ]
    elif dex == 238:  # Smoochum: pink toddler psychic + tall golden beehive hair + big expressive eyes
        s += [
            f'<path d="M184,186 C184,88 328,88 328,186 Z" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="316" rx="64" ry="68" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="204" r="60" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="230" cy="198" r="14" fill="#fff" stroke="{S}" stroke-width="4"/><circle cx="282" cy="198" r="14" fill="#fff" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="232" cy="198" r="5" fill="{eye}"/><circle cx="280" cy="198" r="5" fill="{eye}"/>',
        ]
    elif dex == 239:  # Elekid: electric plug-headed baby + bold black lightning bolt chest
        s += [
            f'<rect x="208" y="88" width="22" height="72" rx="8" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<rect x="282" y="88" width="22" height="72" rx="8" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="256" cy="276" rx="96" ry="104" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="222,262 288,262 246,306 286,306 226,356 248,314 218,314" fill="{c2}"/>',
            f'<polygon points="208,214 244,226 216,236" fill="{eye}"/><polygon points="304,214 268,226 296,236" fill="{eye}"/>',
        ]
    elif dex == 240:  # Magby: fiery red-and-yellow baby with bumpy ember crest + cute duck bill
        s += [
            f'<circle cx="222" cy="128" r="24" fill="{c1}" stroke="{S}" stroke-width="7"/><circle cx="256" cy="112" r="26" fill="{c1}" stroke="{S}" stroke-width="7"/><circle cx="290" cy="128" r="24" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="256" cy="316" rx="74" ry="74" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="326" rx="48" ry="48" fill="{c2}"/>',
            f'<circle cx="256" cy="196" r="60" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="232,212 280,212 256,238" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="230" cy="192" r="10" fill="{eye}"/><circle cx="282" cy="192" r="10" fill="{eye}"/>',
        ]
    elif dex == 241:  # Miltank: cheerful pink dairy cow + cream belly + black-tipped ears & horns
        s += [
            f'<polygon points="212,136 196,94 234,126" fill="{c2}" stroke="{S}" stroke-width="6"/><polygon points="300,136 316,94 278,126" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="256" cy="306" rx="102" ry="92" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="316" rx="74" ry="62" fill="{c2}"/>',
            f'<ellipse cx="256" cy="192" rx="68" ry="56" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="218" rx="46" ry="24" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="228" cy="182" r="10" fill="{c3}"/><circle cx="284" cy="182" r="10" fill="{c3}"/>',
        ]
    elif dex == 242:  # Blissey: grand pink nurse fairy + white ruffled wings + cozy pouch egg
        s += [
            f'<ellipse cx="144" cy="264" rx="54" ry="74" fill="{c2}" stroke="{S}" stroke-width="8"/><ellipse cx="368" cy="264" rx="54" ry="74" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="276" rx="118" ry="122" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M168,316 Q256,396 344,316 Z" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="256" cy="312" rx="36" ry="44" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="220" cy="206" r="10" fill="{eye}"/><circle cx="292" cy="206" r="10" fill="{eye}"/>',
            f'<path d="M234,234 Q256,252 278,234" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
        ]
    elif dex == 243:  # Raikou: saber-toothed thunder tiger + purple stormcloud cape + lightning tail
        s += [
            f'<path d="M332,276 L388,226 L364,204 L424,148" fill="none" stroke="{eye}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M154,232 C144,144 368,144 358,232 Z" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="164" y="242" width="184" height="114" rx="48" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="212,246 236,246 222,304" fill="{c3}"/><polygon points="282,246 306,246 292,304" fill="{c3}"/>',
            f'<circle cx="256" cy="196" r="58" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="222,226 232,276 244,226" fill="#fff" stroke="{S}" stroke-width="5"/><polygon points="268,226 280,276 290,226" fill="#fff" stroke="{S}" stroke-width="5"/>',
            f'<polygon points="216,184 246,194 220,202" fill="#dc2626"/><polygon points="296,184 266,194 292,202" fill="#dc2626"/>',
        ]
    elif dex == 244:  # Entei: volcano lion + flowing smoke mane + golden forehead crown + red cheek plates
        s += [
            f'<path d="M148,222 C138,118 374,118 364,222 Z" fill="{c3}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="162" y="244" width="188" height="116" rx="48" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="196" r="60" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="224,144 256,88 288,144" fill="{eye}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="184,212 224,196 224,242" fill="{c2}" stroke="{S}" stroke-width="6"/><polygon points="328,212 288,196 288,242" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<polygon points="222,184 248,192 226,200" fill="#dc2626"/><polygon points="290,184 264,192 286,200" fill="#dc2626"/>',
        ]
    elif dex == 245:  # Suicune: aurora wolf + regal crystal cyan crest + flowing violet mane + white ribbons
        s += [
            f'<path d="M156,226 C144,116 368,116 356,226 Z" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="212,148 256,64 300,148" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<rect x="166" y="246" width="180" height="114" rx="48" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="218,266 242,292 218,318 194,292" fill="{c3}"/><polygon points="294,266 318,292 294,318 270,292" fill="{c3}"/>',
            f'<circle cx="256" cy="192" r="54" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="222,186 248,194 226,202" fill="{eye}"/><polygon points="290,186 264,194 286,202" fill="{eye}"/>',
        ]
    elif dex == 246:  # Larvitar: lime earth dino + head horn + crimson diamond belly
        s += [
            f'<polygon points="240,126 256,74 272,126" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="316" rx="74" ry="78" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="256,264 294,316 256,368 218,316" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="256" cy="186" r="60" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="214,178 246,190 218,200" fill="{c2}"/><polygon points="298,178 266,190 294,200" fill="{c2}"/>',
        ]
    elif dex == 247:  # Pupitar: armored sky-blue angular chrysalis + dark vent slots + glowing red eyes
        s += [
            f'<polygon points="256,82 356,196 332,356 256,406 180,356 156,196" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="184,216 226,242 192,262" fill="{c2}"/><polygon points="328,216 286,242 320,262" fill="{c2}"/>',
            f'<polygon points="212,186 246,198 218,208" fill="{eye}" stroke="{S}" stroke-width="4"/><polygon points="300,186 266,198 294,208" fill="{eye}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 248:  # Tyranitar: massive armored green kaiju + spiked crest + cobalt chest plate
        s += [
            f'<polygon points="214,136 232,74 256,118 280,74 298,136" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="306" rx="108" ry="96" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="256,246 312,312 256,378 200,312" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="184,148 328,148 312,232 200,232" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="208,176 246,188 214,198" fill="{eye}" stroke="{S}" stroke-width="4"/><polygon points="304,176 266,188 298,198" fill="{eye}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 249:  # Lugia: majestic silver-white guardian + massive hand-like wings + cobalt eye masks
        s += [
            f'<polygon points="222,246 72,112 96,246 134,296 206,296" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="290,246 440,112 416,246 378,296 306,296" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="306" rx="76" ry="86" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="316" rx="48" ry="60" fill="{c3}"/>',
            f'<rect x="232" y="166" width="48" height="84" rx="22" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="148" rx="48" ry="38" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="208,136 244,152 214,166" fill="{c2}"/><polygon points="304,136 268,152 298,166" fill="{c2}"/>',
        ]
    elif dex == 250:  # Ho-Oh: blazing rainbow phoenix + crimson/gold/emerald wings + golden crown crest
        s += [
            f'<polygon points="222,236 74,116 106,274 202,296" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="290,236 438,116 406,274 310,296" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="106,274 148,296 174,256 128,232" fill="{c3}"/><polygon points="406,274 364,296 338,256 384,232" fill="{c3}"/>',
            f'<polygon points="232,126 256,64 280,126" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="296" rx="64" ry="84" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="312" rx="42" ry="56" fill="{eye}"/>',
            f'<circle cx="256" cy="166" r="44" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="242,174 270,174 256,214" fill="{c2}" stroke="{S}" stroke-width="6"/>',
        ]
    elif dex == 251:  # Celebi: glowing time-traveling forest fairy + onion-crest head + blue-tipped antennae + wings
        s += [
            f'<ellipse cx="164" cy="276" rx="56" ry="26" transform="rotate(-18 164 276)" fill="#e0f2fe" opacity="0.85" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="348" cy="276" rx="56" ry="26" transform="rotate(18 348 276)" fill="#e0f2fe" opacity="0.85" stroke="{S}" stroke-width="7"/>',
            f'<path d="M236,126 Q216,74 188,88 M276,126 Q296,74 324,88" fill="none" stroke="{c2}" stroke-width="10" stroke-linecap="round"/>',
            f'<circle cx="188" cy="88" r="10" fill="{c3}"/><circle cx="324" cy="88" r="10" fill="{c3}"/>',
            f'<ellipse cx="256" cy="316" rx="54" ry="64" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M188,196 C188,126 256,96 256,96 C256,96 324,126 324,196 C324,242 292,262 256,262 C220,262 188,242 188,196 Z" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="228" cy="196" rx="16" ry="20" fill="{c3}" stroke="{S}" stroke-width="5"/><ellipse cx="284" cy="196" rx="16" ry="20" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            '<circle cx="224" cy="190" r="5" fill="#fff"/><circle cx="280" cy="190" r="5" fill="#fff"/>',
        ]
    return s
