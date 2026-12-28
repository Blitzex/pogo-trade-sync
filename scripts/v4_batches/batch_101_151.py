"""Bespoke stylized-geometric SVG creature specs for Kanto #101-#151 + regional forms."""
from __future__ import annotations
from typing import Dict, List

SPECIES_BATCH_101_151: Dict[int, dict] = {
    101: {"n": "Electrode",  "np": ("#3d1a1c","#f8fafc","#dc2626","#1e293b","#fef08a"), "sp": ("#172845","#f8fafc","#2563eb","#1e293b","#bae6fd"), "sc": 0.94},
    102: {"n": "Exeggcute",  "np": ("#3d2432","#fbcfe8","#f472b6","#facc15","#1e293b"), "sp": ("#3a3114","#fef08a","#eab308","#f59e0b","#1e293b"), "sc": 0.94},
    103: {"n": "Exeggutor",  "np": ("#26381c","#d9b372","#22c55e","#fef3c7","#1e293b"), "sp": ("#382618","#c28742","#f97316","#fef3c7","#1e293b"), "sc": 1.00},
    104: {"n": "Cubone",     "np": ("#36281c","#b87943","#f8fafc","#fef3c7","#1e293b"), "sp": ("#21381e","#65a30d","#f8fafc","#fef9c3","#1e293b"), "sc": 0.91},
    105: {"n": "Marowak",    "np": ("#36281c","#a86938","#f8fafc","#fef3c7","#1e293b"), "sp": ("#1f381e","#65a30d","#f8fafc","#fef9c3","#1e293b"), "sc": 0.98},
    106: {"n": "Hitmonlee",  "np": ("#38291c","#b88456","#fef3c7","#1e293b","#ef4444"), "sp": ("#26381c","#65a30d","#fef9c3","#1e293b","#ef4444"), "sc": 0.98},
    107: {"n": "Hitmonchan", "np": ("#362426","#b88456","#f472b6","#dc2626","#1e293b"), "sp": ("#1e3338","#a8794b","#60a5fa","#2563eb","#1e293b"), "sc": 0.98},
    108: {"n": "Lickitung",  "np": ("#3d2232","#f9a8d4","#fef08a","#f43f5e","#1e293b"), "sp": ("#3a3116","#facc15","#fef9c3","#f43f5e","#1e293b"), "sc": 0.95},
    109: {"n": "Koffing",    "np": ("#2e1e3d","#9333ea","#fef08a","#c084fc","#1e293b"), "sp": ("#163834","#14b8a6","#f9a8d4","#5eead4","#1e293b"), "sc": 0.92},
    110: {"n": "Weezing",    "np": ("#2b1a3d","#7e22ce","#fef08a","#c084fc","#1e293b"), "sp": ("#163834","#0d9488","#f472b6","#5eead4","#1e293b"), "sc": 0.99},
    111: {"n": "Rhyhorn",    "np": ("#262930","#94a3b8","#64748b","#e2e8f0","#1e293b"), "sp": ("#382419","#c26a32","#9a3412","#fed7aa","#1e293b"), "sc": 0.93},
    112: {"n": "Rhydon",     "np": ("#242830","#94a3b8","#fef3c7","#cbd5e1","#dc2626"), "sp": ("#333020","#d6c496","#fef9c3","#e7e5e4","#dc2626"), "sc": 1.00},
    113: {"n": "Chansey",    "np": ("#3d2433","#f9a8d4","#fce7f3","#fef3c7","#1e293b"), "sp": ("#1e3824","#86efac","#dcfce7","#fef3c7","#1e293b"), "sc": 0.96},
    114: {"n": "Tangela",    "np": ("#182845","#2563eb","#1e293b","#dc2626","#ffffff"), "sp": ("#1c3822","#22c55e","#1e293b","#dc2626","#ffffff"), "sc": 0.93},
    115: {"n": "Kangaskhan", "np": ("#36281c","#a8794b","#fef3c7","#818cf8","#1e293b"), "sp": ("#2d2e28","#94a398","#fef9c3","#a3e635","#1e293b"), "sc": 1.00},
    116: {"n": "Horsea",     "np": ("#152f42","#38bdf8","#fef3c7","#0284c7","#dc2626"), "sp": ("#163836","#2dd4bf","#fef3c7","#0d9488","#dc2626"), "sc": 0.90},
    117: {"n": "Seadra",     "np": ("#162a42","#2563eb","#fef3c7","#0ea5e9","#dc2626"), "sp": ("#271e42","#7c3aed","#fef3c7","#a855f7","#dc2626"), "sc": 0.97},
    118: {"n": "Goldeen",    "np": ("#3d2218","#f8fafc","#f97316","#dc2626","#38bdf8"), "sp": ("#3a2e16","#f8fafc","#facc15","#f97316","#38bdf8"), "sc": 0.92},
    119: {"n": "Seaking",    "np": ("#3d2116","#ea580c","#f8fafc","#1e293b","#facc15"), "sp": ("#3a2d14","#f59e0b","#f8fafc","#1e293b","#fef08a"), "sc": 0.98},
    120: {"n": "Staryu",     "np": ("#382918","#b87943","#facc15","#dc2626","#fde047"), "sp": ("#24332a","#a3b899","#facc15","#38bdf8","#fde047"), "sc": 0.92},
    121: {"n": "Starmie",    "np": ("#291c40","#7e22ce","#facc15","#ef4444","#c084fc"), "sp": ("#182945","#2563eb","#facc15","#ec4899","#60a5fa"), "sc": 0.99},
    122: {"n": "Mr. Mime",   "np": ("#3b2232","#f8fafc","#ec4899","#2563eb","#1e293b"), "sp": ("#1f3824","#f8fafc","#22c55e","#16a34a","#1e293b"), "sc": 0.97},
    123: {"n": "Scyther",    "np": ("#1c3a20","#22c55e","#fef3c7","#f8fafc","#1e293b"), "sp": ("#243a1c","#4ade80","#f43f5e","#f8fafc","#1e293b"), "sc": 1.00},
    124: {"n": "Jynx",       "np": ("#3d1a26","#dc2626","#facc15","#7e22ce","#f8fafc"), "sp": ("#3b1c36","#ec4899","#fef08a","#a855f7","#f8fafc"), "sc": 0.98},
    125: {"n": "Electabuzz", "np": ("#3a3114","#facc15","#1e293b","#fef08a","#dc2626"), "sp": ("#3d2414","#f97316","#1e293b","#fdba74","#dc2626"), "sc": 0.98},
    126: {"n": "Magmar",     "np": ("#3d1c16","#dc2626","#facc15","#f97316","#1e293b"), "sp": ("#3b1e36","#ec4899","#fde047","#f472b6","#1e293b"), "sc": 0.98},
    127: {"n": "Pinsir",     "np": ("#33261c","#a8794b","#f8fafc","#fef3c7","#1e293b"), "sp": ("#291e3d","#7c3aed","#f8fafc","#e9d5ff","#1e293b"), "sc": 0.99},
    128: {"n": "Tauros",     "np": ("#362819","#b87943","#78350f","#cbd5e1","#1e293b"), "sp": ("#26381c","#84cc16","#4d7c0f","#cbd5e1","#1e293b"), "sc": 0.99},
    129: {"n": "Magikarp",   "np": ("#3d2016","#ea580c","#facc15","#f8fafc","#1e293b"), "sp": ("#3b3214","#facc15","#fef08a","#f8fafc","#1e293b"), "sc": 0.92},
    130: {"n": "Gyarados",   "np": ("#152a45","#2563eb","#fef3c7","#f8fafc","#dc2626"), "sp": ("#3d1919","#dc2626","#fef3c7","#f8fafc","#facc15"), "sc": 1.00},
    131: {"n": "Lapras",     "np": ("#162d42","#38bdf8","#fef3c7","#94a3b8","#1e293b"), "sp": ("#2b1e42","#9333ea","#fef3c7","#cbd5e1","#1e293b"), "sc": 1.00},
    132: {"n": "Ditto",      "np": ("#2e1e3d","#c084fc","#a855f7","#e9d5ff","#1e293b"), "sp": ("#162f42","#38bdf8","#0284c7","#bae6fd","#1e293b"), "sc": 0.90},
    133: {"n": "Eevee",      "np": ("#382819","#b87943","#fef3c7","#78350f","#1e293b"), "sp": ("#292b30","#cbd5e1","#f8fafc","#64748b","#1e293b"), "sc": 0.92},
    134: {"n": "Vaporeon",   "np": ("#152f42","#38bdf8","#fef3c7","#1d4ed8","#1e293b"), "sp": ("#2e1c3d","#a855f7","#fef3c7","#7e22ce","#1e293b"), "sc": 0.98},
    135: {"n": "Jolteon",    "np": ("#3a3214","#facc15","#f8fafc","#fef08a","#1e293b"), "sp": ("#243a1a","#84cc16","#f8fafc","#bef264","#1e293b"), "sc": 0.98},
    136: {"n": "Flareon",    "np": ("#3d2214","#ea580c","#fde68a","#f97316","#1e293b"), "sp": ("#3a2e14","#eab308","#fef9c3","#facc15","#1e293b"), "sc": 0.98},
    137: {"n": "Porygon",    "np": ("#381f2c","#f43f5e","#38bdf8","#fda4af","#1e293b"), "sp": ("#222442","#6366f1","#a855f7","#38bdf8","#1e293b"), "sc": 0.94},
    138: {"n": "Omanyte",    "np": ("#182d40","#fef3c7","#38bdf8","#d9b372","#1e293b"), "sp": ("#2b1e3d","#fef3c7","#a855f7","#d9b372","#1e293b"), "sc": 0.91},
    139: {"n": "Omastar",    "np": ("#162a42","#fef3c7","#0ea5e9","#b45309","#dc2626"), "sp": ("#2b1d40","#fef3c7","#9333ea","#b45309","#dc2626"), "sc": 0.98},
    140: {"n": "Kabuto",     "np": ("#332519","#a86938","#1e293b","#78350f","#ef4444"), "sp": ("#22381c","#65a30d","#1e293b","#365314","#ef4444"), "sc": 0.90},
    141: {"n": "Kabutops",   "np": ("#332519","#a86938","#f8fafc","#78350f","#ef4444"), "sp": ("#21381c","#65a30d","#f8fafc","#365314","#ef4444"), "sc": 1.00},
    142: {"n": "Aerodactyl", "np": ("#282636","#94a3b8","#7c3aed","#cbd5e1","#f8fafc"), "sp": ("#362238","#c084fc","#38bdf8","#e9d5ff","#f8fafc"), "sc": 1.00},
    143: {"n": "Snorlax",    "np": ("#172d38","#1e586e","#fef3c7","#0f3d4f","#1e293b"), "sp": ("#152542","#1d4ed8","#fef3c7","#1e3a8a","#1e293b"), "sc": 1.00},
    144: {"n": "Articuno",   "np": ("#152c45","#38bdf8","#bae6fd","#1d4ed8","#dc2626"), "sp": ("#1a3347","#7dd3fc","#f0f9ff","#38bdf8","#dc2626"), "sc": 1.00},
    145: {"n": "Zapdos",     "np": ("#3a3114","#facc15","#1e293b","#f97316","#fef08a"), "sp": ("#3d2b14","#f59e0b","#1e293b","#ea580c","#fde047"), "sc": 1.00},
    146: {"n": "Moltres",    "np": ("#3d2114","#f59e0b","#ef4444","#f97316","#fde047"), "sp": ("#3d1d2e","#f472b6","#ef4444","#f97316","#fde047"), "sc": 1.00},
    147: {"n": "Dratini",    "np": ("#1a2a47","#60a5fa","#f8fafc","#3b82f6","#1e293b"), "sp": ("#381e38","#f472b6","#f8fafc","#ec4899","#1e293b"), "sc": 0.91},
    148: {"n": "Dragonair",  "np": ("#182947","#3b82f6","#f8fafc","#38bdf8","#1e293b"), "sp": ("#381d38","#ec4899","#f8fafc","#facc15","#1e293b"), "sc": 0.97},
    149: {"n": "Dragonite",  "np": ("#3d2814","#f59e0b","#fef3c7","#0d9488","#1e293b"), "sp": ("#1d3820","#4ade80","#fef3c7","#7e22ce","#1e293b"), "sc": 1.00},
    150: {"n": "Mewtwo",     "np": ("#291d3d","#e2e8f0","#9333ea","#cbd5e1","#7c3aed"), "sp": ("#1d3824","#e2e8f0","#22c55e","#cbd5e1","#16a34a"), "sc": 1.00},
    151: {"n": "Mew",        "np": ("#3d2434","#f9a8d4","#fce7f3","#38bdf8","#0284c7"), "sp": ("#162f42","#7dd3fc","#e0f2fe","#2563eb","#1d4ed8"), "sc": 0.94},
}

REGIONAL_OVERRIDES_101_151: Dict[str, dict] = {
    "f-101-hisui": {"np": ("#382516","#fef3c7","#b45309","#451a03","#22c55e"), "sp": ("#242429","#fef3c7","#334155","#0f172a","#22c55e")},
    "f-103-alola": {"np": ("#22381c","#d9b372","#22c55e","#fef3c7","#facc15"), "sp": ("#382716","#c28742","#f97316","#fef3c7","#facc15"), "extra_svg": '<rect x="242" y="136" width="28" height="190" fill="#d9b372" stroke="#0f172a" stroke-width="7"/>'},
    "f-105-alola": {"np": ("#221c33","#334155","#f8fafc","#22c55e","#a855f7"), "sp": ("#2a1b3d","#7e22ce","#f8fafc","#38bdf8","#a855f7"), "extra_svg": '<circle cx="116" cy="210" r="24" fill="#22c55e" stroke="#0f172a" stroke-width="5"/><circle cx="396" cy="210" r="24" fill="#22c55e" stroke="#0f172a" stroke-width="5"/>'},
    "f-110-galar": {"np": ("#24292b","#64748b","#22c55e","#1e293b","#f8fafc"), "sp": ("#33241c","#78350f","#ec4899","#1e293b","#f8fafc"), "extra_svg": '<rect x="196" y="70" width="44" height="92" rx="8" fill="#1e293b" stroke="#0f172a" stroke-width="6"/><rect x="276" y="84" width="38" height="82" rx="8" fill="#1e293b" stroke="#0f172a" stroke-width="6"/>'},
    "f-122-galar": {"np": ("#162a42","#f8fafc","#2563eb","#1e293b","#38bdf8"), "sp": ("#24263d","#f8fafc","#818cf8","#1e293b","#c4b5fd"), "extra_svg": '<ellipse cx="256" cy="118" rx="44" ry="18" fill="#1e293b" stroke="#0f172a" stroke-width="6"/>'},
    "f-128-paldea-combat": {"np": ("#1f2026","#334155","#1e293b","#cbd5e1","#dc2626"), "sp": ("#18191f","#1e293b","#0f172a","#cbd5e1","#dc2626")},
    "f-128-paldea-blaze":  {"np": ("#3b1c18","#334155","#dc2626","#f97316","#facc15"), "sp": ("#3d2416","#1e293b","#f97316","#facc15","#ef4444")},
    "f-128-paldea-aqua":   {"np": ("#162a42","#334155","#0ea5e9","#38bdf8","#bae6fd"), "sp": ("#152f3f","#1e293b","#38bdf8","#67e8f9","#e0f2fe")},
    "f-144-galar": {"np": ("#2c183d","#7e22ce","#1e293b","#c084fc","#38bdf8"), "sp": ("#162d42","#38bdf8","#f8fafc","#1d4ed8","#dc2626")},
    "f-145-galar": {"np": ("#3d2014","#ea580c","#1e293b","#f97316","#fef08a"), "sp": ("#3a3114","#facc15","#1e293b","#f97316","#fef08a")},
    "f-146-galar": {"np": ("#331526","#1e293b","#e11d48","#f43f5e","#facc15"), "sp": ("#3d2014","#f59e0b","#ef4444","#f97316","#fde047")},
}


def build_body_101_151(dex: int, c1: str, c2: str, c3: str, eye: str) -> List[str]:
    S = "#0f172a"
    s: List[str] = []

    if dex == 101:  # Electrode: inverted white-over-red electric sphere + wide smug grin
        s += [
            f'<path d="M132,264 A124,124 0 0,1 380,264 Z" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M132,264 A124,124 0 0,0 380,264 Z" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<line x1="132" y1="264" x2="380" y2="264" stroke="{c3}" stroke-width="10"/>',
            f'<path d="M196,216 L236,226 M316,216 L276,226" stroke="{S}" stroke-width="9" stroke-linecap="round"/>',
            f'<circle cx="216" cy="236" r="8" fill="{S}"/><circle cx="296" cy="236" r="8" fill="{S}"/>',
            f'<path d="M188,284 Q256,348 324,284 Q256,304 188,284 Z" fill="#fff" stroke="{S}" stroke-width="7"/>',
        ]
    elif dex == 102:  # Exeggcute: clustered 6 pink eggs with cracked golden yolk egg
        eggs = [(186,218), (256,192), (326,218), (168,308), (256,316), (344,308)]
        for i, (cx, cy) in enumerate(eggs):
            s += [f'<ellipse cx="{cx}" cy="{cy}" rx="46" ry="56" fill="{c1}" stroke="{S}" stroke-width="8"/>']
            if i == 1:
                s += [f'<path d="M220,166 L240,180 L256,162 L272,180 L292,166" fill="none" stroke="{c3}" stroke-width="9"/>']
            s += [f'<circle cx="{cx-12}" cy="{cy}" r="5" fill="{eye}"/><circle cx="{cx+12}" cy="{cy}" r="5" fill="{eye}"/>']
    elif dex == 103:  # Exeggutor: palm tree trunk + lush green fronds + 3 coconut faces
        s += [
            f'<ellipse cx="146" cy="146" rx="84" ry="30" transform="rotate(-24 146 146)" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="366" cy="146" rx="84" ry="30" transform="rotate(24 366 146)" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="108" rx="44" ry="72" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M196,396 L216,226 L296,226 L316,396 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<circle cx="196" cy="212" r="42" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="196" r="44" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="316" cy="212" r="42" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="242" cy="192" r="6" fill="{eye}"/><circle cx="270" cy="192" r="6" fill="{eye}"/>',
            f'<path d="M238,214 Q256,228 274,214" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
        ]
    elif dex == 104:  # Cubone: brown reptilian body + iconic white skull helmet + bone club
        s += [
            f'<line x1="344" y1="336" x2="394" y2="196" stroke="{c2}" stroke-width="18" stroke-linecap="round"/>',
            f'<circle cx="394" cy="188" r="14" fill="{c2}" stroke="{S}" stroke-width="5"/><circle cx="342" cy="342" r="14" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="248" cy="316" rx="76" ry="78" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="248" cy="326" rx="46" ry="48" fill="{c3}"/>',
            f'<polygon points="184,182 162,116 226,154" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="312,182 334,116 270,154" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M174,196 C174,126 322,126 322,196 L306,258 L190,258 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="204,196 238,208 210,224" fill="{eye}"/><polygon points="292,196 258,208 286,224" fill="{eye}"/>',
            '<circle cx="220" cy="210" r="4" fill="#fff"/><circle cx="276" cy="210" r="4" fill="#fff"/>',
        ]
    elif dex == 105:  # Marowak: fierce skull warrior + long bone staff + spiked tail
        s += [
            f'<line x1="116" y1="212" x2="396" y2="212" stroke="{c2}" stroke-width="16" stroke-linecap="round"/>',
            f'<circle cx="116" cy="212" r="14" fill="{c2}" stroke="{S}" stroke-width="5"/><circle cx="396" cy="212" r="14" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="256" cy="314" rx="74" ry="82" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="324" rx="44" ry="52" fill="{c3}"/>',
            f'<path d="M180,186 C180,116 332,116 332,186 L312,250 L200,250 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="206,184 244,198 214,212" fill="{eye}"/><polygon points="306,184 268,198 298,212" fill="{eye}"/>',
        ]
    elif dex == 106:  # Hitmonlee: headless brown martial-artist torso + spring-wrapped limbs + sharp eyes
        s += [
            f'<rect x="194" y="316" width="38" height="90" rx="14" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="280" y="316" width="38" height="90" rx="14" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<line x1="194" y1="344" x2="232" y2="344" stroke="{S}" stroke-width="5"/><line x1="194" y1="368" x2="232" y2="368" stroke="{S}" stroke-width="5"/>',
            f'<line x1="280" y1="344" x2="318" y2="344" stroke="{S}" stroke-width="5"/><line x1="280" y1="368" x2="318" y2="368" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="256" cy="214" rx="84" ry="118" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="190" y="168" width="132" height="44" rx="18" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<polygon points="204,178 248,194 212,202" fill="#fff"/><polygon points="308,178 264,194 300,202" fill="#fff"/>',
            f'<circle cx="222" cy="192" r="5" fill="{eye}"/><circle cx="290" cy="192" r="5" fill="{eye}"/>',
        ]
    elif dex == 107:  # Hitmonchan: crowned boxer + pink tunic + big red boxing gloves
        s += [
            f'<polygon points="212,138 222,94 242,126 256,88 270,126 290,94 300,138" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M188,236 L324,236 L342,378 L170,378 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="178" r="56" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="136" cy="272" r="46" fill="{c3}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="376" cy="272" r="46" fill="{c3}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="218,174 246,184 222,192" fill="#fff" stroke="{S}" stroke-width="4"/><polygon points="294,174 266,184 290,192" fill="#fff" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 108:  # Lickitung: plump pink lizard + yellow belly bands + giant curling tongue
        s += [
            f'<ellipse cx="256" cy="306" rx="102" ry="90" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M184,304 Q256,336 328,304" fill="none" stroke="{c2}" stroke-width="16" stroke-linecap="round"/>',
            f'<circle cx="256" cy="184" r="66" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="226" cy="176" r="11" fill="{eye}"/><circle cx="286" cy="176" r="11" fill="{eye}"/>',
            '<circle cx="223" cy="172" r="3.5" fill="#fff"/><circle cx="283" cy="172" r="3.5" fill="#fff"/>',
            f'<path d="M236,216 C236,296 312,318 338,266 C352,236 306,226 286,250 C274,264 274,234 276,216 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
        ]
    elif dex == 109:  # Koffing: floating purple gas mine + craters + yellow skull-and-crossbones emblem
        s += [
            f'<circle cx="164" cy="172" r="24" fill="{c3}" opacity="0.6"/><circle cx="348" cy="172" r="24" fill="{c3}" opacity="0.6"/><circle cx="256" cy="118" r="22" fill="{c3}" opacity="0.6"/>',
            f'<circle cx="256" cy="264" r="112" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="218" cy="226" r="17" fill="#fff" stroke="{S}" stroke-width="5"/><circle cx="294" cy="226" r="17" fill="#fff" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="218" cy="226" r="6" fill="{eye}"/><circle cx="294" cy="226" r="6" fill="{eye}"/>',
            f'<path d="M222,262 Q256,282 290,262" fill="none" stroke="{S}" stroke-width="7" stroke-linecap="round"/>',
            f'<circle cx="256" cy="316" r="18" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M226,342 L286,326 M226,326 L286,342" stroke="{c2}" stroke-width="8" stroke-linecap="round"/>',
        ]
    elif dex == 110:  # Weezing: twin conjoined purple gas spheres + grumpy faces + yellow skull badges
        s += [
            f'<line x1="212" y1="264" x2="318" y2="236" stroke="{c1}" stroke-width="34"/>',
            f'<circle cx="192" cy="272" r="96" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="336" cy="228" r="72" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="162" cy="242" r="14" fill="#fff" stroke="{S}" stroke-width="5"/><circle cx="222" cy="242" r="14" fill="#fff" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="316" cy="208" r="11" fill="#fff" stroke="{S}" stroke-width="4"/><circle cx="356" cy="208" r="11" fill="#fff" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="192" cy="316" r="14" fill="{c2}"/><path d="M168,338 L216,324 M168,324 L216,338" stroke="{c2}" stroke-width="7"/>',
        ]
    elif dex == 111:  # Rhyhorn: armored gray geometric rhino + snout horn + heavy plates
        s += [
            f'<polygon points="132,356 144,218 228,176 346,196 382,286 356,356" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="184,212 284,200 326,288 184,296" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="148,246 86,184 166,204" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="172,248 202,256 178,268" fill="#fff" stroke="{S}" stroke-width="4"/>',
            f'<rect x="164" y="346" width="44" height="54" rx="12" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="304" y="346" width="44" height="54" rx="12" fill="{c2}" stroke="{S}" stroke-width="8"/>',
        ]
    elif dex == 112:  # Rhydon: standing armored kaiju rhino + spiral drill horn + cream belly plates
        s += [
            f'<polygon points="256,82 232,162 280,162" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="306" rx="94" ry="92" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="206" y="256" width="100" height="122" rx="28" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="186,162 326,162 312,244 200,244" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="208,188 244,198 214,208" fill="{eye}" stroke="{S}" stroke-width="4"/><polygon points="304,188 268,198 298,208" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            f'<rect x="120" y="252" width="46" height="74" rx="18" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="346" y="252" width="46" height="74" rx="18" fill="{c1}" stroke="{S}" stroke-width="8"/>',
        ]
    elif dex == 113:  # Chansey: cheerful pink egg creature + 6 side tufts + belly pouch holding egg
        s += [
            f'<path d="M148,186 L108,162 M140,214 L98,206 M146,242 L110,248 M364,186 L404,162 M372,214 L414,206 M366,242 L402,248" stroke="{c1}" stroke-width="22" stroke-linecap="round"/>',
            f'<ellipse cx="256" cy="272" rx="116" ry="126" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M188,288 Q256,326 324,288 L314,358 Q256,396 198,358 Z" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="256" cy="306" rx="34" ry="42" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="220" cy="212" r="10" fill="{eye}"/><circle cx="292" cy="212" r="10" fill="{eye}"/>',
            f'<path d="M236,238 Q256,254 276,238" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
        ]
    elif dex == 114:  # Tangela: tangled bundle of cobalt vines + peeking eyes + twin red shoes
        s += [
            f'<ellipse cx="204" cy="382" rx="38" ry="22" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="308" cy="382" rx="38" ry="22" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="252" r="118" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M156,226 Q256,164 356,226 M146,276 Q256,336 366,276 M186,156 Q256,246 326,156" fill="none" stroke="{S}" stroke-width="8" stroke-linecap="round" opacity="0.55"/>',
            f'<rect x="196" y="218" width="120" height="58" rx="28" fill="{c2}"/>',
            f'<circle cx="228" cy="246" r="18" fill="{eye}" stroke="{S}" stroke-width="5"/><circle cx="284" cy="246" r="18" fill="{eye}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="228" cy="246" r="7" fill="{S}"/><circle cx="284" cy="246" r="7" fill="{S}"/>',
        ]
    elif dex == 115:  # Kangaskhan: armored kangaroo mother + purple joey peeking out of pouch
        s += [
            f'<ellipse cx="256" cy="306" rx="108" ry="96" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="322" rx="68" ry="56" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="310" r="32" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="244" cy="308" r="5" fill="{S}"/><circle cx="268" cy="308" r="5" fill="{S}"/>',
            f'<ellipse cx="256" cy="176" rx="64" ry="52" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="196,156 174,104 226,138" fill="{c1}" stroke="{S}" stroke-width="8"/><polygon points="316,156 338,104 286,138" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="230" cy="176" r="10" fill="{eye}"/><circle cx="282" cy="176" r="10" fill="{eye}"/>',
        ]
    elif dex == 116:  # Horsea: cyan seahorse + curled tail + trumpet snout + cream belly ridges
        s += [
            f'<path d="M256,368 C256,416 196,414 196,374 C196,348 228,348 232,372" fill="none" stroke="{c1}" stroke-width="26" stroke-linecap="round"/>',
            f'<polygon points="304,228 368,202 356,274 304,264" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="292" rx="54" ry="72" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="232" cy="296" rx="28" ry="50" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="256" cy="182" r="56" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="148" y="176" width="64" height="24" rx="10" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="244" cy="176" r="13" fill="{eye}" stroke="{S}" stroke-width="4"/><circle cx="244" cy="176" r="5" fill="{S}"/>',
        ]
    elif dex == 117:  # Seadra: spiked sea dragon + sharp dorsal fins + fierce eye
        s += [
            f'<polygon points="294,148 364,116 338,176 382,196 322,226 374,268 304,284" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M256,368 C256,416 190,414 190,372 C190,344 226,344 232,370" fill="none" stroke="{c1}" stroke-width="28" stroke-linecap="round"/>',
            f'<ellipse cx="256" cy="292" rx="58" ry="74" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="232" cy="296" rx="30" ry="54" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="256" cy="178" r="58" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="138" y="172" width="70" height="24" rx="10" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="222,162 256,176 232,188" fill="{eye}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 118:  # Goldeen: elegant white/orange goldfish + forehead horn + flowing veil tail
        s += [
            f'<path d="M326,256 Q418,176 414,256 Q418,336 326,256 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="244" cy="264" rx="92" ry="74" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M184,218 Q244,242 308,218 Q264,190 184,218 Z" fill="{c2}"/>',
            f'<polygon points="184,210 124,148 206,192" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<circle cx="204" cy="252" r="14" fill="{eye}" stroke="{S}" stroke-width="5"/><circle cx="204" cy="252" r="5" fill="{S}"/>',
            f'<ellipse cx="164" cy="278" rx="14" ry="10" fill="{c3}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 119:  # Seaking: bold orange/black-patched koi + regal horn + broad fin
        s += [
            f'<path d="M326,256 Q426,162 420,256 Q426,350 326,256 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="244" cy="264" rx="98" ry="78" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="268" cy="236" rx="34" ry="22" fill="{c3}"/>',
            f'<polygon points="182,204 114,132 212,186" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="202" cy="252" r="14" fill="{eye}" stroke="{S}" stroke-width="5"/><circle cx="202" cy="252" r="5" fill="{S}"/>',
        ]
    elif dex == 120:  # Staryu: crisp 5-point bronze sea star + golden ring + glowing ruby core
        s += [
            f'<polygon points="256,82 296,196 416,204 320,278 354,394 256,326 158,394 192,278 96,204 216,196" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="256" r="54" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="256" r="30" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            '<circle cx="246" cy="244" r="8" fill="#fff" opacity="0.7"/>',
        ]
    elif dex == 121:  # Starmie: double-layered 10-point violet crystal star + golden faceted ruby
        s += [
            f'<polygon points="256,74 292,190 412,198 318,274 352,394 256,324 160,394 194,274 100,198 220,190" transform="rotate(36 256 256)" fill="{c3}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="256,84 294,196 410,204 318,276 350,390 256,322 162,390 194,276 102,204 218,196" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="256,196 310,256 256,316 202,256" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="256,216 290,256 256,296 222,256" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="256" cy="256" r="24" fill="{eye}" stroke="{S}" stroke-width="5"/>',
        ]
    elif dex == 122:  # Mr. Mime: theatrical geometric mime + blue horn tufts + pink spheres
        s += [
            f'<polygon points="196,174 136,112 184,204" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="316,174 376,112 328,204" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="306" r="76" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="306" r="32" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="174" cy="264" r="28" fill="{c2}" stroke="{S}" stroke-width="7"/><circle cx="338" cy="264" r="28" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="186" r="60" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="212" cy="202" r="14" fill="{c2}"/><circle cx="300" cy="202" r="14" fill="{c2}"/>',
            f'<circle cx="234" cy="182" r="9" fill="{eye}"/><circle cx="278" cy="182" r="9" fill="{eye}"/>',
            f'<path d="M232,216 Q256,232 280,216" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
        ]
    elif dex == 123:  # Scyther: emerald mantis warrior + twin sweeping silver scythe blades + wings
        s += [
            f'<polygon points="222,232 104,132 146,232" fill="{c3}" opacity="0.85" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="290,232 408,132 366,232" fill="{c3}" opacity="0.85" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M188,266 L104,296 L154,376 L194,306 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M324,266 L408,296 L358,376 L318,306 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="306" rx="56" ry="76" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="306" rx="34" ry="52" fill="{c2}"/>',
            f'<polygon points="204,174 256,118 308,174 282,234 230,234" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="218,176 248,188 224,198" fill="#facc15" stroke="{S}" stroke-width="4"/><polygon points="294,176 264,188 288,198" fill="#facc15" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 124:  # Jynx: flowing crimson gown + golden hair silhouette + violet face
        s += [
            f'<path d="M156,148 C132,232 132,324 166,386 L346,386 C380,324 380,232 356,148 C332,96 180,96 156,148 Z" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M174,394 L212,246 L300,246 L338,394 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="186" r="54" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="232" cy="180" r="14" fill="{eye}" stroke="{S}" stroke-width="4"/><circle cx="280" cy="180" r="14" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="234" cy="180" r="5" fill="{S}"/><circle cx="278" cy="180" r="5" fill="{S}"/>',
            f'<ellipse cx="256" cy="216" rx="22" ry="12" fill="#f472b6" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 125:  # Electabuzz: yellow thunder brawler + black lightning stripes + twin antennae
        s += [
            f'<line x1="224" y1="138" x2="202" y2="86" stroke="{c2}" stroke-width="10" stroke-linecap="round"/><circle cx="200" cy="84" r="12" fill="{c2}"/>',
            f'<line x1="288" y1="138" x2="310" y2="86" stroke="{c2}" stroke-width="10" stroke-linecap="round"/><circle cx="312" cy="84" r="12" fill="{c2}"/>',
            f'<ellipse cx="256" cy="306" rx="88" ry="86" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="222,262 288,262 246,306 286,306 226,356 248,314 218,314" fill="{c2}"/>',
            f'<circle cx="256" cy="184" r="62" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="212,174 246,186 218,196" fill="{eye}" stroke="{S}" stroke-width="4"/><polygon points="300,174 266,186 294,196" fill="{eye}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 126:  # Magmar: blazing flame-crested body + yellow belly + duck-like beak
        s += [
            f'<path d="M188,166 Q216,74 256,124 Q296,74 324,166 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="306" rx="88" ry="88" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="204,264 232,298 256,264 280,298 308,264 294,368 218,368" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="188" r="58" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="222,208 290,208 256,238" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="216,176 246,186 220,196" fill="#fff" stroke="{S}" stroke-width="4"/><polygon points="296,176 266,186 292,196" fill="#fff" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 127:  # Pinsir: brown stag beetle + massive spiked white pincers + vertical toothed maw
        s += [
            f'<path d="M212,184 C158,142 152,88 214,76 C192,118 206,144 234,166 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M300,184 C354,142 360,88 298,76 C320,118 306,144 278,166 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="284" rx="92" ry="112" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="202,232 242,244 208,254" fill="#fff" stroke="{S}" stroke-width="5"/><polygon points="310,232 270,244 304,254" fill="#fff" stroke="{S}" stroke-width="5"/>',
            f'<rect x="234" y="274" width="44" height="82" rx="18" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<line x1="256" y1="274" x2="256" y2="356" stroke="{S}" stroke-width="6"/>',
        ]
    elif dex == 128:  # Tauros: charging bull + shaggy dark mane + curved horns + 3 whipping tails
        s += [
            f'<path d="M342,262 Q408,218 404,174 M346,276 Q422,256 414,226 M342,292 Q414,296 404,334" fill="none" stroke="{c2}" stroke-width="8" stroke-linecap="round"/>',
            f'<rect x="164" y="242" width="184" height="114" rx="48" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="240" cy="232" r="82" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M188,174 Q146,128 176,104 M292,174 Q334,128 304,104" fill="none" stroke="{c3}" stroke-width="18" stroke-linecap="round"/>',
            f'<ellipse cx="240" cy="222" rx="56" ry="48" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="240" cy="188" r="6" fill="{c3}"/><circle cx="228" cy="200" r="6" fill="{c3}"/><circle cx="252" cy="200" r="6" fill="{c3}"/>',
            f'<polygon points="206,214 232,222 210,232" fill="{eye}"/><polygon points="274,214 248,222 270,232" fill="{eye}"/>',
            f'<rect x="184" y="344" width="32" height="62" rx="10" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="296" y="344" width="32" height="62" rx="10" fill="{c1}" stroke="{S}" stroke-width="8"/>',
        ]
    elif dex == 129:  # Magikarp: iconic orange carp + golden crown fin + whiskers + gaping mouth
        s += [
            f'<polygon points="324,264 416,192 396,264 416,336" fill="{c3}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="210,184 226,118 256,162 286,118 302,184" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="242" cy="264" rx="102" ry="86" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="192" cy="238" r="22" fill="#fff" stroke="{S}" stroke-width="6"/><circle cx="192" cy="238" r="7" fill="{eye}"/>',
            f'<ellipse cx="144" cy="276" rx="22" ry="30" fill="#f472b6" stroke="{S}" stroke-width="7"/>',
            f'<path d="M166,296 Q134,356 188,366" fill="none" stroke="{c2}" stroke-width="10" stroke-linecap="round"/>',
        ]
    elif dex == 130:  # Gyarados: coiling sea serpent dragon + 3-pronged crest + fierce roaring jaws
        s += [
            f'<path d="M132,374 C92,286 154,232 232,272 C310,312 394,256 374,174 C362,126 308,128 294,166" fill="none" stroke="{c1}" stroke-width="58" stroke-linecap="round"/>',
            f'<path d="M132,374 C92,286 154,232 232,272 C310,312 394,256 374,174" fill="none" stroke="{c2}" stroke-width="20" stroke-linecap="round"/>',
            f'<polygon points="222,128 256,74 290,128 318,98 304,158 208,158 194,98" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="184,158 324,158 304,238 204,238" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="208,196 300,196 286,234 222,234" fill="{eye}" stroke="{S}" stroke-width="5"/>',
            f'<polygon points="218,196 228,218 238,196" fill="{c3}"/><polygon points="270,196 280,218 290,196" fill="{c3}"/>',
            f'<polygon points="208,170 244,180 214,188" fill="#fff" stroke="{S}" stroke-width="4"/><polygon points="300,170 264,180 294,188" fill="#fff" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 131:  # Lapras: gentle sea plesiosaur + bumpy gray shell + curled ears + flippers
        s += [
            f'<ellipse cx="294" cy="296" rx="94" ry="72" fill="{c3}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="268" cy="264" r="14" fill="{c3}" stroke="{S}" stroke-width="6"/><circle cx="320" cy="272" r="14" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<path d="M138,342 C164,316 224,316 378,332 C356,374 204,386 138,342 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M196,336 C174,264 176,184 206,154" fill="none" stroke="{c1}" stroke-width="46" stroke-linecap="round"/>',
            f'<path d="M196,336 C174,264 176,184 206,154" fill="none" stroke="{c2}" stroke-width="18" stroke-linecap="round"/>',
            f'<ellipse cx="196" cy="146" rx="46" ry="38" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="184,112 196,86 208,112" fill="{c1}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="182" cy="142" r="9" fill="{eye}"/><circle cx="179" cy="139" r="3" fill="#fff"/>',
        ]
    elif dex == 132:  # Ditto: charming wavy lavender blob + two dots + wide happy smile
        s += [
            f'<path d="M126,356 C96,318 124,256 154,232 C142,184 190,152 232,174 C264,132 332,148 336,204 C382,216 408,284 378,344 C354,394 156,396 126,356 Z" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<circle cx="218" cy="248" r="8" fill="{eye}"/><circle cx="294" cy="248" r="8" fill="{eye}"/>',
            f'<path d="M214,274 Q256,304 298,274" fill="none" stroke="{eye}" stroke-width="7" stroke-linecap="round"/>',
        ]
    elif dex == 133:  # Eevee: warm fox + huge long ears + fluffy cream collar & tail tip
        s += [
            f'<path d="M312,334 Q404,302 384,218 Q344,236 322,282 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="204,172 138,74 236,144" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="308,172 374,74 276,144" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="158,98 202,154 220,144" fill="{c3}"/><polygon points="354,98 310,154 292,144" fill="{c3}"/>',
            f'<ellipse cx="256" cy="322" rx="68" ry="70" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="184,252 224,296 256,274 288,296 328,252 296,232 216,232" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="194" r="62" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="230" cy="196" rx="11" ry="15" fill="{eye}"/><ellipse cx="282" cy="196" rx="11" ry="15" fill="{eye}"/>',
            '<circle cx="227" cy="190" r="4" fill="#fff"/><circle cx="279" cy="190" r="4" fill="#fff"/>',
            f'<polygon points="256,218 249,211 263,211" fill="{S}"/>',
        ]
    elif dex == 134:  # Vaporeon: sleek aquatic fox + wide cream ear-fins + mermaid tail fin
        s += [
            f'<path d="M316,336 Q418,314 404,218 L370,248 L398,274 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="196,174 114,142 184,218" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="316,174 398,142 328,218" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="244,136 256,74 268,136" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="256" cy="316" rx="68" ry="74" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="252" rx="74" ry="22" fill="#fff" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="188" r="58" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="232" cy="188" r="10" fill="{eye}"/><circle cx="280" cy="188" r="10" fill="{eye}"/>',
            '<circle cx="229" cy="184" r="3.5" fill="#fff"/><circle cx="277" cy="184" r="3.5" fill="#fff"/>',
        ]
    elif dex == 135:  # Jolteon: spiky lightning fox + jagged white collar + long angular ears
        s += [
            f'<polygon points="204,174 134,68 238,142" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="308,174 378,68 274,142" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="318" rx="68" ry="72" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="172,248 214,296 238,266 256,304 274,266 298,296 340,248 296,232 216,232" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="190" r="58" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="218,184 244,192 222,202" fill="{eye}"/><polygon points="294,184 268,192 290,202" fill="{eye}"/>',
        ]
    elif dex == 136:  # Flareon: fiery orange fox + plush golden mane, head tuft & huge fluffy tail
        s += [
            f'<path d="M308,336 Q424,296 396,196 Q348,216 320,276 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="202,174 140,76 236,144" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="310,174 372,76 276,144" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="318" rx="70" ry="74" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="264" rx="82" ry="38" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="192" r="58" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="234,136 256,88 278,136" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<circle cx="232" cy="192" r="10" fill="{eye}"/><circle cx="280" cy="192" r="10" fill="{eye}"/>',
            '<circle cx="229" cy="188" r="3.5" fill="#fff"/><circle cx="277" cy="188" r="3.5" fill="#fff"/>',
        ]
    elif dex == 137:  # Porygon: crisp angular low-poly cyber duck (coral pink + electric cyan facets)
        s += [
            f'<polygon points="314,274 406,204 376,304" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="174,254 338,254 316,356 196,356" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="204,254 308,254 288,334 224,334" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="184,136 296,136 322,226 168,226" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="168,186 112,216 178,226" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="212,164 242,164 236,192 206,192" fill="#fff" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="224" cy="178" r="5" fill="{eye}"/>',
            f'<polygon points="176,356 236,356 226,396 164,396" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="276,356 336,356 348,396 286,396" fill="{c2}" stroke="{S}" stroke-width="8"/>',
        ]
    elif dex == 138:  # Omanyte: spiral fossil ammonite shell + cyan tentacled face
        s += [
            f'<circle cx="272" cy="212" r="108" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M272,212 m-56,0 a56,56 0 1,1 112,0 a36,36 0 1,1 -72,0 a18,18 0 1,1 36,0" fill="none" stroke="{c3}" stroke-width="10" stroke-linecap="round"/>',
            f'<path d="M148,266 C148,218 256,218 256,284 C256,336 166,344 148,266 Z" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M162,326 L136,386 M192,334 L178,396 M224,334 L224,396 M252,326 L274,386" stroke="{c2}" stroke-width="16" stroke-linecap="round"/>',
            f'<circle cx="184" cy="264" r="16" fill="#fff" stroke="{S}" stroke-width="5"/><circle cx="226" cy="264" r="16" fill="#fff" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="184" cy="264" r="6" fill="{eye}"/><circle cx="226" cy="264" r="6" fill="{eye}"/>',
        ]
    elif dex == 139:  # Omastar: spiked fossil ammonite + fierce beaked face + blue tentacles
        s += [
            f'<polygon points="256,74 236,124 276,124" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="354,116 322,158 368,168" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="270" cy="214" r="108" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M270,214 m-56,0 a56,56 0 1,1 112,0 a36,36 0 1,1 -72,0" fill="none" stroke="{c3}" stroke-width="10"/>',
            f'<ellipse cx="204" cy="284" rx="68" ry="56" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M154,326 L124,392 M186,336 L172,400 M222,336 L236,400 M254,326 L284,392" stroke="{c2}" stroke-width="16" stroke-linecap="round"/>',
            f'<polygon points="172,262 204,274 176,284" fill="#fff" stroke="{S}" stroke-width="4"/><polygon points="236,262 204,274 232,284" fill="#fff" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 140:  # Kabuto: domed fossil trilobite carapace + glowing red eyes underneath
        s += [
            f'<path d="M124,296 C124,148 388,148 388,296 C388,334 124,334 124,296 Z" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<line x1="256" y1="162" x2="256" y2="306" stroke="{c3}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="316" rx="108" ry="38" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="212" cy="316" r="13" fill="{eye}"/><circle cx="300" cy="316" r="13" fill="{eye}"/>',
            f'<circle cx="204" cy="222" r="9" fill="{S}"/><circle cx="308" cy="222" r="9" fill="{S}"/>',
        ]
    elif dex == 141:  # Kabutops: sleek armored predator + wide crescent helmet + twin white scythe blades
        s += [
            f'<path d="M196,262 L102,216 L124,344 L196,304 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M316,262 L410,216 L388,344 L316,304 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="306" rx="64" ry="82" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M138,186 C158,96 354,96 374,186 C322,226 190,226 138,186 Z" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="204,174 244,186 212,198" fill="{eye}" stroke="{S}" stroke-width="4"/><polygon points="308,174 268,186 300,198" fill="{eye}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 142:  # Aerodactyl: fierce stone pterodactyl + violet wings + jagged jaw + arrow tail
        s += [
            f'<polygon points="222,246 84,128 118,282 204,296" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="290,246 428,128 394,282 308,296" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="294" rx="58" ry="74" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="196,154 166,94 236,136 276,136 346,94 316,154 256,236" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="216,162 246,174 222,184" fill="#facc15" stroke="{S}" stroke-width="4"/><polygon points="296,162 266,174 290,184" fill="#facc15" stroke="{S}" stroke-width="4"/>',
            f'<polygon points="228,204 242,224 256,204 270,224 284,204" fill="{eye}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 143:  # Snorlax: colossal sleeping teal bear + giant cream belly + huge padded feet
        s += [
            f'<circle cx="256" cy="296" r="126" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="306" r="92" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="198,136 178,86 228,120" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="314,136 334,86 284,120" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="166" r="64" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="176" rx="48" ry="38" fill="{c2}"/>',
            f'<path d="M218,168 L244,168 M268,168 L294,168" stroke="{eye}" stroke-width="8" stroke-linecap="round"/>',
            f'<path d="M236,192 Q256,202 276,192" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
            f'<ellipse cx="164" cy="378" rx="44" ry="34" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="348" cy="378" rx="44" ry="34" fill="{c2}" stroke="{S}" stroke-width="8"/>',
        ]
    elif dex == 144:  # Articuno: majestic ice bird + triple crest + crystal wings + flowing ribbon tail
        s += [
            f'<path d="M256,348 Q348,408 416,356 Q378,342 324,352" fill="none" stroke="{c1}" stroke-width="24" stroke-linecap="round"/>',
            f'<polygon points="222,232 82,126 114,256 202,286" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="290,232 430,126 398,256 310,286" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="224,136 218,74 246,120 256,64 266,120 294,74 288,136" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="276" rx="58" ry="84" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="284" rx="38" ry="56" fill="{c2}"/>',
            f'<circle cx="256" cy="166" r="46" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="244,174 268,174 256,202" fill="#94a3b8" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="236" cy="162" r="8" fill="{eye}"/><circle cx="276" cy="162" r="8" fill="{eye}"/>',
        ]
    elif dex == 145:  # Zapdos: jagged electric thunderbird + black wing underlayer + needle beak
        s += [
            f'<polygon points="224,236 74,142 128,216 86,264 166,268 122,316 210,296" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="288,236 438,142 384,216 426,264 346,268 390,316 302,296" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="212,246 118,196 154,264" fill="{c2}"/><polygon points="300,246 394,196 358,264" fill="{c2}"/>',
            f'<polygon points="204,154 226,84 256,128 286,84 308,154 286,226 226,226" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="286" rx="56" ry="74" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="240,186 272,186 256,246" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="222,162 248,172 226,180" fill="{S}"/><polygon points="290,162 264,172 286,180" fill="{S}"/>',
        ]
    elif dex == 146:  # Moltres: phoenix of flames + blazing crimson wings + flame crown
        s += [
            f'<path d="M220,236 C144,124 88,148 96,214 C126,204 112,258 148,284 L212,286 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M292,236 C368,124 424,148 416,214 C386,204 400,258 364,284 L300,286 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M224,136 Q256,56 288,136 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="284" rx="54" ry="80" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="166" r="44" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="242,174 270,174 256,218" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<circle cx="236" cy="162" r="8" fill="{S}"/><circle cx="276" cy="162" r="8" fill="{S}"/>',
        ]
    elif dex == 147:  # Dratini: coiled sky-blue baby serpent + white cheek wings + oval forehead spot
        s += [
            f'<path d="M174,366 C132,324 166,274 246,274 C332,274 366,336 312,374 C264,404 196,396 174,366 Z" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M188,364 Q256,386 314,358" fill="none" stroke="{c2}" stroke-width="18" stroke-linecap="round"/>',
            f'<path d="M256,276 L256,184" stroke="{c1}" stroke-width="46" stroke-linecap="round"/>',
            f'<polygon points="204,174 156,144 196,204" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="308,174 356,144 316,204" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="176" r="54" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="144" rx="14" ry="10" fill="{c2}"/>',
            f'<circle cx="232" cy="178" r="11" fill="{eye}"/><circle cx="280" cy="178" r="11" fill="{eye}"/>',
            '<circle cx="229" cy="174" r="4" fill="#fff"/><circle cx="277" cy="174" r="4" fill="#fff"/>',
        ]
    elif dex == 148:  # Dragonair: graceful sapphire serpent + winged ears + glowing crystal pearl
        s += [
            f'<path d="M162,376 C122,316 174,256 266,276 C356,296 382,366 322,394" fill="none" stroke="{c1}" stroke-width="44" stroke-linecap="round"/>',
            f'<path d="M256,274 L256,166" stroke="{c1}" stroke-width="40" stroke-linecap="round"/>',
            f'<polygon points="210,154 142,110 186,188" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="302,154 370,110 326,188" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="162" r="48" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="256,102 246,130 266,130" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="256" cy="232" r="18" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="236" cy="164" r="9" fill="{eye}"/><circle cx="276" cy="164" r="9" fill="{eye}"/>',
        ]
    elif dex == 149:  # Dragonite: friendly golden dragon + teal wings + twin curved antennae + striped belly
        s += [
            f'<polygon points="204,242 98,144 128,284 196,304" fill="{c3}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="308,242 414,144 384,284 316,304" fill="{c3}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="306" rx="92" ry="92" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="316" rx="60" ry="68" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<path d="M234,126 Q216,74 188,88 M278,126 Q296,74 324,88" fill="none" stroke="{c1}" stroke-width="10" stroke-linecap="round"/>',
            f'<circle cx="256" cy="176" r="56" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="232" cy="172" r="10" fill="{eye}"/><circle cx="280" cy="172" r="10" fill="{eye}"/>',
            '<circle cx="229" cy="168" r="3.5" fill="#fff"/><circle cx="277" cy="168" r="3.5" fill="#fff"/>',
            f'<path d="M234,202 Q256,216 278,202" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
        ]
    elif dex == 150:  # Mewtwo: sleek psychic humanoid + thick purple curving tail + neck tube + fierce eyes
        s += [
            f'<path d="M284,344 C378,348 416,262 384,186 C366,144 334,162 346,196" fill="none" stroke="{c2}" stroke-width="32" stroke-linecap="round"/>',
            f'<path d="M256,146 C312,158 312,216 282,232" fill="none" stroke="{c3}" stroke-width="14" stroke-linecap="round"/>',
            f'<ellipse cx="256" cy="324" rx="58" ry="68" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M214,226 L298,226 L282,296 L230,296 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="216,136 202,88 238,126" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="296,136 310,88 274,126" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="166" rx="52" ry="46" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="218,162 248,172 222,180" fill="{eye}" stroke="{S}" stroke-width="4"/><polygon points="294,162 264,172 290,180" fill="{eye}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 151:  # Mew: floating pink feline sprite + long ribbon tail + big cerulean eyes
        s += [
            f'<path d="M286,336 C378,344 416,226 364,142 C336,96 296,118 326,154" fill="none" stroke="{c1}" stroke-width="18" stroke-linecap="round"/>',
            f'<circle cx="326" cy="154" r="16" fill="{c1}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="242" cy="306" rx="54" ry="66" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="204" cy="366" rx="22" ry="42" transform="rotate(-18 204 366)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="280" cy="366" rx="22" ry="42" transform="rotate(18 280 366)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="196,162 178,108 228,142" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="288,162 306,108 256,142" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="242" cy="186" r="56" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="220" cy="188" rx="13" ry="18" fill="{c3}" stroke="{S}" stroke-width="4"/><ellipse cx="264" cy="188" rx="13" ry="18" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            '<circle cx="216" cy="182" r="5" fill="#fff"/><circle cx="260" cy="182" r="5" fill="#fff"/>',
        ]
    return s
