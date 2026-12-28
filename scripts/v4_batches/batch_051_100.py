"""Bespoke stylized-geometric SVG creature specs for Kanto #051-#100 + regional forms."""
from __future__ import annotations
from typing import Dict, List

SPECIES_BATCH_051_100: Dict[int, dict] = {
    51:  {"n": "Dugtrio",    "np": ("#332519","#9a5b32","#f472b6","#78350f","#d97706"), "sp": ("#24243b","#8c5432","#38bdf8","#573b22","#60a5fa"), "sc": 0.96},
    52:  {"n": "Meowth",     "np": ("#38311c","#fef3c7","#92400e","#facc15","#1e293b"), "sp": ("#3a2c24","#fef9c3","#f472b6","#facc15","#1e293b"), "sc": 0.91},
    53:  {"n": "Persian",    "np": ("#38311c","#fef3c7","#eab308","#dc2626","#1e293b"), "sp": ("#3b2a2d","#fef9c3","#f472b6","#e11d48","#1e293b"), "sc": 0.97},
    54:  {"n": "Psyduck",    "np": ("#3a3114","#facc15","#fef3c7","#1e293b","#0f172a"), "sp": ("#152f3f","#38bdf8","#fef3c7","#1e293b","#0f172a"), "sc": 0.92},
    55:  {"n": "Golduck",    "np": ("#162a42","#2563eb","#93c5fd","#ef4444","#fef08a"), "sp": ("#152545","#1d4ed8","#60a5fa","#f43f5e","#f472b6"), "sc": 0.98},
    56:  {"n": "Mankey",     "np": ("#382d1e","#fef3c7","#92400e","#f472b6","#dc2626"), "sp": ("#1f3822","#a3e635","#4d7c0f","#f472b6","#dc2626"), "sc": 0.91},
    57:  {"n": "Primeape",   "np": ("#382c1e","#fef3c7","#78350f","#64748b","#dc2626"), "sp": ("#213820","#bef264","#4d7c0f","#64748b","#dc2626"), "sc": 0.98},
    58:  {"n": "Growlithe",  "np": ("#3d2414","#f97316","#fef3c7","#1e293b","#78350f"), "sp": ("#3a3114","#facc15","#fef9c3","#1e293b","#a16207"), "sc": 0.92},
    59:  {"n": "Arcanine",   "np": ("#3d2314","#ea580c","#fef3c7","#1e293b","#f59e0b"), "sp": ("#3a2f14","#eab308","#fefce8","#1e293b","#facc15"), "sc": 1.00},
    60:  {"n": "Poliwag",    "np": ("#172a45","#3b82f6","#ffffff","#f472b6","#1e293b"), "sp": ("#183245","#7dd3fc","#ffffff","#f9a8d4","#1e293b"), "sc": 0.90},
    61:  {"n": "Poliwhirl",  "np": ("#162845","#2563eb","#ffffff","#1e293b","#93c5fd"), "sp": ("#183045","#38bdf8","#ffffff","#1e293b","#bae6fd"), "sc": 0.95},
    62:  {"n": "Poliwrath",  "np": ("#142442","#1d4ed8","#ffffff","#1e293b","#60a5fa"), "sp": ("#1c3822","#22c55e","#ffffff","#1e293b","#86efac"), "sc": 1.00},
    63:  {"n": "Abra",       "np": ("#3a3216","#facc15","#92400e","#fef08a","#1e293b"), "sp": ("#38331e","#fef08a","#78350f","#fef9c3","#1e293b"), "sc": 0.90},
    64:  {"n": "Kadabra",    "np": ("#3a2e14","#eab308","#92400e","#dc2626","#cbd5e1"), "sp": ("#382c26","#fde047","#a855f7","#ef4444","#e2e8f0"), "sc": 0.96},
    65:  {"n": "Alakazam",   "np": ("#3a2f14","#facc15","#92400e","#cbd5e1","#fef08a"), "sp": ("#33243b","#fde047","#c084fc","#e2e8f0","#fef08a"), "sc": 1.00},
    66:  {"n": "Machop",     "np": ("#212b38","#94a3b8","#fde68a","#64748b","#dc2626"), "sp": ("#29331c","#84a942","#fde68a","#4d7c0f","#dc2626"), "sc": 0.91},
    67:  {"n": "Machoke",    "np": ("#22263d","#818cf8","#dc2626","#facc15","#1e293b"), "sp": ("#1f3822","#4ade80","#dc2626","#facc15","#1e293b"), "sc": 0.96},
    68:  {"n": "Machamp",    "np": ("#1f293d","#64748b","#facc15","#1e293b","#dc2626"), "sp": ("#1e3a20","#4ade80","#facc15","#1e293b","#dc2626"), "sc": 1.00},
    69:  {"n": "Bellsprout", "np": ("#26381c","#facc15","#22c55e","#f472b6","#78350f"), "sp": ("#333819","#fde047","#84cc16","#fb7185","#78350f"), "sc": 0.91},
    70:  {"n": "Weepinbell", "np": ("#28381c","#eab308","#22c55e","#f472b6","#1e293b"), "sp": ("#2e3819","#fde047","#4ade80","#fb7185","#1e293b"), "sc": 0.95},
    71:  {"n": "Victreebel", "np": ("#25381b","#eab308","#16a34a","#f43f5e","#78350f"), "sp": ("#1e382e","#d9e84c","#14b8a6","#60a5fa","#78350f"), "sc": 1.00},
    72:  {"n": "Tentacool",  "np": ("#162d42","#38bdf8","#dc2626","#1e3a8a","#fef08a"), "sp": ("#232342","#818cf8","#22c55e","#312e81","#fef08a"), "sc": 0.91},
    73:  {"n": "Tentacruel", "np": ("#162a42","#0ea5e9","#dc2626","#1e293b","#fef08a"), "sp": ("#1b2e42","#38bdf8","#22c55e","#334155","#fef08a"), "sc": 0.99},
    74:  {"n": "Geodude",    "np": ("#2e2922","#a8a29e","#78716c","#d6d3d1","#1e293b"), "sp": ("#3a3016","#eab308","#a16207","#fde047","#1e293b"), "sc": 0.91},
    75:  {"n": "Graveler",   "np": ("#2b2722","#948d84","#57534e","#d6d3d1","#1e293b"), "sp": ("#3d2416","#ea580c","#9a3412","#fdba74","#1e293b"), "sc": 0.96},
    76:  {"n": "Golem",      "np": ("#29261e","#78716c","#a8a29e","#44403c","#dc2626"), "sp": ("#3a2716","#ca8a04","#d97706","#78350f","#dc2626"), "sc": 1.00},
    77:  {"n": "Ponyta",     "np": ("#3d2416","#fef3c7","#f97316","#ef4444","#78350f"), "sp": ("#1a2b42","#fef3c7","#38bdf8","#0284c7","#78350f"), "sc": 0.94},
    78:  {"n": "Rapidash",   "np": ("#3d2116","#fef3c7","#f97316","#dc2626","#eab308"), "sp": ("#282838","#f8fafc","#94a3b8","#64748b","#cbd5e1"), "sc": 1.00},
    79:  {"n": "Slowpoke",   "np": ("#3d2432","#f472b6","#fef3c7","#fbcfe8","#1e293b"), "sp": ("#382636","#f9a8d4","#fef9c3","#e9d5ff","#1e293b"), "sc": 0.92},
    80:  {"n": "Slowbro",    "np": ("#3b2232","#f472b6","#fef3c7","#94a3b8","#1e293b"), "sp": ("#2c1f40","#a855f7","#fef3c7","#cbd5e1","#1e293b"), "sc": 0.99},
    81:  {"n": "Magnemite",  "np": ("#212b38","#cbd5e1","#ef4444","#3b82f6","#64748b"), "sp": ("#332d18","#facc15","#1e293b","#475569","#a16207"), "sc": 0.90},
    82:  {"n": "Magneton",   "np": ("#212b38","#cbd5e1","#ef4444","#3b82f6","#64748b"), "sp": ("#332d18","#eab308","#1e293b","#475569","#a16207"), "sc": 0.98},
    83:  {"n": "Farfetch’d", "np": ("#2c2e1c","#b88456","#fef3c7","#22c55e","#1e293b"), "sp": ("#382628","#e5989b","#fff1f2","#4ade80","#1e293b"), "sc": 0.94},
    84:  {"n": "Doduo",      "np": ("#38291a","#b87943","#fef3c7","#f59e0b","#1e293b"), "sp": ("#26381c","#84cc16","#ecfccb","#eab308","#1e293b"), "sc": 0.94},
    85:  {"n": "Dodrio",     "np": ("#36261a","#a86938","#1e293b","#f43f5e","#f59e0b"), "sp": ("#25381a","#84cc16","#365314","#facc15","#f59e0b"), "sc": 1.00},
    86:  {"n": "Seel",       "np": ("#1e2e3d","#f1f5f9","#cbd5e1","#f43f5e","#1e293b"), "sp": ("#333022","#fef3c7","#e5d5a7","#f43f5e","#1e293b"), "sc": 0.92},
    87:  {"n": "Dewgong",    "np": ("#1c2e3f","#f8fafc","#bae6fd","#cbd5e1","#1e293b"), "sp": ("#363222","#fef9c3","#fde68a","#d6d3d1","#1e293b"), "sc": 0.99},
    88:  {"n": "Grimer",     "np": ("#2e1c3d","#9333ea","#c084fc","#581c87","#fef08a"), "sp": ("#1c3822","#22c55e","#86efac","#14532d","#fef08a"), "sc": 0.92},
    89:  {"n": "Muk",        "np": ("#2a183b","#7e22ce","#a855f7","#3b0764","#fef08a"), "sp": ("#1a3820","#16a34a","#4ade80","#14532d","#fef08a"), "sc": 0.99},
    90:  {"n": "Shellder",   "np": ("#2b1e3d","#7e22ce","#1e293b","#f43f5e","#ffffff"), "sp": ("#3d2414","#f97316","#1e293b","#f43f5e","#ffffff"), "sc": 0.90},
    91:  {"n": "Cloyster",   "np": ("#261c3d","#6b21a8","#1e293b","#cbd5e1","#ffffff"), "sp": ("#172845","#2563eb","#1e293b","#bae6fd","#ffffff"), "sc": 0.99},
    92:  {"n": "Gastly",     "np": ("#241638","#1e1b2e","#9333ea","#c084fc","#ffffff"), "sp": ("#182640","#1e1b2e","#38bdf8","#7dd3fc","#ffffff"), "sc": 0.92},
    93:  {"n": "Haunter",    "np": ("#29163d","#6b21a8","#f43f5e","#c084fc","#ffffff"), "sp": ("#221a40","#581c87","#38bdf8","#93c5fd","#ffffff"), "sc": 0.96},
    94:  {"n": "Gengar",     "np": ("#251838","#581c87","#dc2626","#ffffff","#3b0764"), "sp": ("#1f2029","#475569","#ef4444","#ffffff","#334155"), "sc": 1.00},
    95:  {"n": "Onix",       "np": ("#262930","#94a3b8","#64748b","#cbd5e1","#1e293b"), "sp": ("#2e331c","#84a942","#4d7c0f","#bef264","#1e293b"), "sc": 1.00},
    96:  {"n": "Drowzee",    "np": ("#3a2e16","#facc15","#78350f","#fef08a","#1e293b"), "sp": ("#381e36","#f472b6","#7e22ce","#fbcfe8","#1e293b"), "sc": 0.93},
    97:  {"n": "Hypno",      "np": ("#3a3016","#eab308","#f8fafc","#cbd5e1","#1e293b"), "sp": ("#3a1f36","#ec4899","#fce7f3","#e2e8f0","#1e293b"), "sc": 0.99},
    98:  {"n": "Krabby",     "np": ("#3d2216","#ea580c","#fef3c7","#dc2626","#1e293b"), "sp": ("#383116","#eab308","#fef9c3","#ca8a04","#1e293b"), "sc": 0.91},
    99:  {"n": "Kingler",    "np": ("#3d1f16","#ea580c","#fef3c7","#b91c1c","#1e293b"), "sp": ("#26381c","#84cc16","#fef9c3","#4d7c0f","#1e293b"), "sc": 0.99},
    100: {"n": "Voltorb",    "np": ("#3d1a1c","#dc2626","#f8fafc","#1e293b","#fef08a"), "sp": ("#172845","#2563eb","#f8fafc","#1e293b","#bae6fd"), "sc": 0.90},
}

REGIONAL_OVERRIDES_051_100: Dict[str, dict] = {
    "f-51-alola": {"np": ("#332519","#9a5b32","#f472b6","#78350f","#d97706"), "sp": ("#24243b","#8c5432","#38bdf8","#573b22","#60a5fa"), "extra_svg": '<path d="M214,158 Q256,82 298,158 M132,226 Q164,162 200,226 M312,226 Q348,162 380,226" fill="none" stroke="#facc15" stroke-width="14" stroke-linecap="round"/>'},
    "f-52-alola": {"np": ("#24233b","#64748b","#334155","#facc15","#1e293b"), "sp": ("#242542","#6366f1","#312e81","#facc15","#1e293b")},
    "f-52-galar": {"np": ("#292724","#a8a29e","#44403c","#1e293b","#facc15"), "sp": ("#383016","#d97706","#78350f","#1e293b","#fde047"), "extra_svg": '<path d="M196,260 Q256,312 316,260" fill="#44403c" stroke="#0f172a" stroke-width="7"/>'},
    "f-53-alola": {"np": ("#22263b","#64748b","#475569","#2563eb","#1e293b"), "sp": ("#1e2745","#4f46e5","#312e81","#38bdf8","#1e293b")},
    "f-58-hisui": {"np": ("#3d1c16","#dc2626","#fef3c7","#1e293b","#f59e0b"), "sp": ("#3a3014","#eab308","#fef9c3","#334155","#facc15"), "extra_svg": '<path d="M192,168 Q256,120 320,168 Q292,202 256,192 Q220,202 192,168 Z" fill="#fef3c7" stroke="#0f172a" stroke-width="7"/>'},
    "f-59-hisui": {"np": ("#3b1c18","#b91c1c","#475569","#1e293b","#f97316"), "sp": ("#3a2f14","#ca8a04","#64748b","#1e293b","#facc15")},
    "f-74-alola": {"np": ("#23262e","#64748b","#1e293b","#facc15","#fde047"), "sp": ("#3a2616","#c2410c","#1e293b","#facc15","#fde047"), "extra_svg": '<path d="M210,152 L238,128 L256,148 L274,128 L302,152" fill="none" stroke="#1e293b" stroke-width="12" stroke-linecap="round"/>'},
    "f-75-alola": {"np": ("#23262e","#57534e","#1e293b","#facc15","#f59e0b"), "sp": ("#3a2316","#b45309","#1e293b","#facc15","#f59e0b"), "extra_svg": '<polygon points="228,118 256,82 284,118" fill="#facc15" stroke="#0f172a" stroke-width="6"/>'},
    "f-76-alola": {"np": ("#23262e","#44403c","#1e293b","#facc15","#ef4444"), "sp": ("#3a2316","#9a3412","#1e293b","#facc15","#ef4444"), "extra_svg": '<polygon points="184,148 214,84 242,144" fill="#1e293b" stroke="#0f172a" stroke-width="7"/><polygon points="328,148 298,84 270,144" fill="#1e293b" stroke="#0f172a" stroke-width="7"/><line x1="214" y1="98" x2="298" y2="98" stroke="#facc15" stroke-width="8"/>'},
    "f-77-galar": {"np": ("#2e223d","#f8fafc","#f9a8d4","#67e8f9","#a855f7"), "sp": ("#26382b","#f8fafc","#fef08a","#86efac","#22c55e")},
    "f-78-galar": {"np": ("#2c203d","#f8fafc","#c084fc","#67e8f9","#a855f7"), "sp": ("#22382b","#f8fafc","#bef264","#5eead4","#14b8a6")},
    "f-79-galar": {"np": ("#3d2432","#f472b6","#facc15","#fbcfe8","#1e293b"), "sp": ("#3a3114","#facc15","#fde047","#fef9c3","#1e293b"), "extra_svg": '<ellipse cx="256" cy="148" rx="46" ry="20" fill="#facc15" stroke="#0f172a" stroke-width="5"/>'},
    "f-80-galar": {"np": ("#34203b","#f472b6","#7e22ce","#facc15","#1e293b"), "sp": ("#362f18","#facc15","#a855f7","#fef08a","#1e293b"), "extra_svg": '<polygon points="318,256 416,228 408,296 318,296" fill="#7e22ce" stroke="#0f172a" stroke-width="7" stroke-linejoin="round"/>'},
    "f-83-galar": {"np": ("#262420","#78350f","#fef3c7","#22c55e","#1e293b"), "sp": ("#382f18","#ca8a04","#fef9c3","#4ade80","#1e293b"), "extra_svg": '<rect x="330" y="96" width="26" height="260" rx="10" transform="rotate(14 343 226)" fill="#16a34a" stroke="#0f172a" stroke-width="7"/>'},
    "f-88-alola": {"np": ("#1b3822","#22c55e","#facc15","#15803d","#fef08a"), "sp": ("#2e1c3d","#9333ea","#facc15","#581c87","#fef08a")},
    "f-89-alola": {"np": ("#1f3828","#22c55e","#ec4899","#facc15","#38bdf8"), "sp": ("#2d1c3d","#9333ea","#4ade80","#facc15","#f472b6")},
    "f-100-hisui": {"np": ("#382516","#b45309","#fef3c7","#451a03","#22c55e"), "sp": ("#242429","#334155","#fef3c7","#0f172a","#22c55e")},
}


def build_body_051_100(dex: int, c1: str, c2: str, c3: str, eye: str) -> List[str]:
    S = "#0f172a"
    s: List[str] = []

    if dex == 51:  # Dugtrio: three staggered brown domes rising from angular earth crater
        s += [
            f'<polygon points="96,392 132,326 380,326 416,392" fill="{c3}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<rect x="206" y="128" width="100" height="214" rx="50" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="122" y="198" width="94" height="156" rx="47" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="296" y="198" width="94" height="156" rx="47" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="212" rx="22" ry="13" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="169" cy="268" rx="20" ry="12" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="343" cy="268" rx="20" ry="12" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<rect x="234" y="172" width="10" height="22" rx="5" fill="{S}"/><rect x="268" y="172" width="10" height="22" rx="5" fill="{S}"/>',
            f'<rect x="148" y="232" width="9" height="19" rx="4" fill="{S}"/><rect x="180" y="232" width="9" height="19" rx="4" fill="{S}"/>',
            f'<rect x="322" y="232" width="9" height="19" rx="4" fill="{S}"/><rect x="354" y="232" width="9" height="19" rx="4" fill="{S}"/>',
            f'<polygon points="108,392 152,354 206,386 256,352 312,386 364,356 404,392" fill="{eye}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
        ]
    elif dex == 52:  # Meowth: feline head + golden forehead oval coin + 3 crisp whiskers + curled tail
        s += [
            f'<path d="M312,356 Q392,340 380,260 Q372,228 342,246" fill="none" stroke="{c2}" stroke-width="18" stroke-linecap="round"/>',
            f'<ellipse cx="256" cy="322" rx="64" ry="74" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="184,186 154,98 228,150" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="328,186 358,98 284,150" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="204" rx="76" ry="66" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="146" rx="16" ry="26" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<line x1="256" y1="132" x2="256" y2="160" stroke="{S}" stroke-width="4"/>',
            f'<path d="M174,196 L124,184 M174,216 L124,222 M338,196 L388,184 M338,216 L388,222" stroke="{S}" stroke-width="7" stroke-linecap="round"/>',
            f'<ellipse cx="224" cy="206" rx="14" ry="18" fill="#fff" stroke="{S}" stroke-width="5"/><ellipse cx="288" cy="206" rx="14" ry="18" fill="#fff" stroke="{S}" stroke-width="5"/>',
            f'<rect x="221" y="196" width="6" height="20" rx="3" fill="{eye}"/><rect x="285" y="196" width="6" height="20" rx="3" fill="{eye}"/>',
            f'<path d="M238,236 Q256,248 274,236" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
        ]
    elif dex == 53:  # Persian: sleek seated feline + crimson forehead gem + long sweeping tail
        s += [
            f'<path d="M312,374 Q418,354 406,244 Q398,196 362,210" fill="none" stroke="{c1}" stroke-width="18" stroke-linecap="round"/>',
            f'<path d="M312,374 Q418,354 406,244 Q398,196 362,210" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round" opacity="0.25"/>',
            f'<path d="M196,396 L214,254 L298,254 L316,396 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="196,174 176,104 234,148" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="316,174 336,104 278,148" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="186,118 202,152 218,144" fill="{S}"/><polygon points="326,118 310,152 294,144" fill="{S}"/>',
            f'<ellipse cx="256" cy="196" rx="68" ry="56" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="166" r="14" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M178,196 L128,184 M178,212 L130,224 M334,196 L384,184 M334,212 L382,224" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
            f'<polygon points="212,196 240,204 216,214" fill="{c2}" stroke="{S}" stroke-width="4"/><polygon points="300,196 272,204 296,214" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            f'<polygon points="256,218 248,210 264,210" fill="{c3}"/>',
        ]
    elif dex == 54:  # Psyduck: plump yellow duck + wide cream bill + 3 head hairs + holding head
        s += [
            f'<ellipse cx="256" cy="316" rx="92" ry="88" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="188" r="68" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M242,124 L230,88 M256,120 L256,82 M270,124 L282,88" stroke="{c3}" stroke-width="9" stroke-linecap="round"/>',
            f'<ellipse cx="256" cy="232" rx="56" ry="26" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="238" cy="224" r="4" fill="{S}"/><circle cx="274" cy="224" r="4" fill="{S}"/>',
            f'<circle cx="226" cy="184" r="17" fill="#fff" stroke="{S}" stroke-width="5"/><circle cx="286" cy="184" r="17" fill="#fff" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="226" cy="184" r="4.5" fill="{eye}"/><circle cx="286" cy="184" r="4.5" fill="{eye}"/>',
            f'<ellipse cx="164" cy="228" rx="22" ry="38" transform="rotate(-24 164 228)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="348" cy="228" rx="22" ry="38" transform="rotate(24 348 228)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="194,394 236,394 218,414 180,414" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<polygon points="318,394 276,394 294,414 332,414" fill="{c2}" stroke="{S}" stroke-width="6"/>',
        ]
    elif dex == 55:  # Golduck: athletic blue duck + 4 head spikes + crimson forehead gem + webbed hands
        s += [
            f'<polygon points="256,74 236,138 276,138" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="212,92 216,148 242,138" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="300,92 296,148 270,138" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="316" rx="72" ry="86" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="186" rx="60" ry="54" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="154" r="14" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<polygon points="214,208 298,208 278,242 234,242" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="212,182 242,190 218,198" fill="{eye}" stroke="{S}" stroke-width="4"/><polygon points="300,182 270,190 294,198" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            f'<polygon points="184,264 128,284 148,324 192,302" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="328,264 384,284 364,324 320,302" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
        ]
    elif dex == 56:  # Mankey: fuzzy cream sphere + pig snout + angry brow + long brown-tipped tail
        s += [
            f'<path d="M324,332 Q408,320 404,220 Q400,168 364,178" fill="none" stroke="{c2}" stroke-width="16" stroke-linecap="round"/>',
            f'<polygon points="182,164 150,104 218,140" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="330,164 362,104 294,140" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="248" r="102" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="264" rx="28" ry="18" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="246" cy="264" r="4" fill="{S}"/><circle cx="266" cy="264" r="4" fill="{S}"/>',
            f'<polygon points="204,216 244,230 212,244" fill="{eye}" stroke="{S}" stroke-width="5"/><polygon points="308,216 268,230 300,244" fill="{eye}" stroke="{S}" stroke-width="5"/>',
            f'<rect x="134" y="286" width="38" height="62" rx="18" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="340" y="286" width="38" height="62" rx="18" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="194" y="346" width="42" height="54" rx="16" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="276" y="346" width="42" height="54" rx="16" fill="{c2}" stroke="{S}" stroke-width="8"/>',
        ]
    elif dex == 57:  # Primeape: spiky furious torso + iron wrist/ankle shackles + red anger vein
        s += [
            f'<polygon points="178,158 144,94 218,136" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="334,158 368,94 294,136" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="244" r="106" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M294,166 L306,178 M306,166 L294,178" stroke="{eye}" stroke-width="7" stroke-linecap="round"/>',
            f'<ellipse cx="256" cy="262" rx="28" ry="17" fill="#f472b6" stroke="{S}" stroke-width="6"/>',
            f'<polygon points="200,214 244,228 208,242" fill="{eye}" stroke="{S}" stroke-width="5"/><polygon points="312,214 268,228 304,242" fill="{eye}" stroke="{S}" stroke-width="5"/>',
            f'<rect x="112" y="246" width="52" height="44" rx="14" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="348" y="246" width="52" height="44" rx="14" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="148" y="248" width="22" height="40" rx="6" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<rect x="342" y="248" width="22" height="40" rx="6" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<rect x="190" y="346" width="44" height="58" rx="14" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="278" y="346" width="44" height="58" rx="14" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="188" y="348" width="48" height="18" rx="6" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<rect x="276" y="348" width="48" height="18" rx="6" fill="{c3}" stroke="{S}" stroke-width="5"/>',
        ]
    elif dex == 58:  # Growlithe: orange tiger pup + fluffy cream crest/chest + black stripes
        s += [
            f'<ellipse cx="352" cy="274" rx="44" ry="26" transform="rotate(-34 352 274)" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="166" y="242" width="180" height="122" rx="54" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="212,246 234,246 220,294" fill="{c3}"/><polygon points="274,246 296,246 284,294" fill="{c3}"/>',
            f'<ellipse cx="256" cy="296" rx="58" ry="44" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="182" cy="172" rx="28" ry="38" transform="rotate(-24 182 172)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="330" cy="172" rx="28" ry="38" transform="rotate(24 330 172)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="196" r="64" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="222,142 256,96 290,142 274,162 238,162" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<circle cx="230" cy="198" r="11" fill="{eye}"/><circle cx="282" cy="198" r="11" fill="{eye}"/>',
            '<circle cx="227" cy="194" r="3.5" fill="#fff"/><circle cx="279" cy="194" r="3.5" fill="#fff"/>',
            f'<polygon points="256,222 246,212 266,212" fill="{S}"/>',
            f'<rect x="182" y="346" width="38" height="58" rx="14" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="292" y="346" width="38" height="58" rx="14" fill="{c1}" stroke="{S}" stroke-width="8"/>',
        ]
    elif dex == 59:  # Arcanine: grand striped lion-hound + voluminous cream mane + proud stance
        s += [
            f'<path d="M332,276 Q418,214 388,146 Q356,174 334,218 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<rect x="148" y="236" width="216" height="128" rx="54" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="210,238 238,238 220,304" fill="{c3}"/><polygon points="282,238 310,238 292,304" fill="{c3}"/>',
            f'<polygon points="172,188 208,104 256,126 304,104 340,188 316,298 256,326 196,298" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="192" r="56" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="222,186 248,194 226,204" fill="{S}"/><polygon points="290,186 264,194 286,204" fill="{S}"/>',
            f'<polygon points="256,218 244,206 268,206" fill="{S}"/>',
            f'<rect x="172" y="344" width="44" height="62" rx="14" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="296" y="344" width="44" height="62" rx="14" fill="{c1}" stroke="{S}" stroke-width="8"/>',
        ]
    elif dex == 60:  # Poliwag: blue tadpole orb + white belly swirl + pink lips + translucent tail
        s += [
            f'<path d="M336,284 Q420,264 416,324 Q376,342 332,318 Z" fill="#e0f2fe" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="246" cy="276" r="102" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="246" cy="296" r="64" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<path d="M246,296 m-34,0 a34,34 0 1,1 68,0 a24,24 0 1,1 -48,0 a14,14 0 1,1 28,0" fill="none" stroke="{eye}" stroke-width="8" stroke-linecap="round"/>',
            f'<circle cx="212" cy="186" r="24" fill="#fff" stroke="{S}" stroke-width="7"/><circle cx="280" cy="186" r="24" fill="#fff" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="214" cy="188" r="10" fill="{S}"/><circle cx="278" cy="188" r="10" fill="{S}"/>',
            f'<ellipse cx="246" cy="222" rx="20" ry="12" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="204" cy="384" rx="28" ry="16" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="288" cy="384" rx="28" ry="16" fill="{c1}" stroke="{S}" stroke-width="8"/>',
        ]
    elif dex == 61:  # Poliwhirl: bipedal frog + big white belly spiral + white boxing gloves
        s += [
            f'<circle cx="256" cy="274" r="104" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="292" r="68" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<path d="M256,292 m-38,0 a38,38 0 1,1 76,0 a26,26 0 1,1 -52,0 a14,14 0 1,1 28,0" fill="none" stroke="{c3}" stroke-width="9" stroke-linecap="round"/>',
            f'<circle cx="218" cy="176" r="26" fill="#fff" stroke="{S}" stroke-width="7"/><circle cx="294" cy="176" r="26" fill="#fff" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="220" cy="178" r="11" fill="{S}"/><circle cx="292" cy="178" r="11" fill="{S}"/>',
            f'<circle cx="132" cy="284" r="34" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="380" cy="284" r="34" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="212" cy="390" rx="32" ry="18" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="300" cy="390" rx="32" ry="18" fill="{c1}" stroke="{S}" stroke-width="8"/>',
        ]
    elif dex == 62:  # Poliwrath: muscular brawler frog + fierce angled eyes + heavy white gloves + spiral
        s += [
            f'<ellipse cx="256" cy="274" rx="112" ry="102" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="294" r="68" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<path d="M256,294 m-38,0 a38,38 0 1,1 76,0 a26,26 0 1,1 -52,0 a14,14 0 1,1 28,0" fill="none" stroke="{c3}" stroke-width="9" stroke-linecap="round"/>',
            f'<polygon points="196,170 246,188 214,206 192,192" fill="#fff" stroke="{S}" stroke-width="6"/>',
            f'<polygon points="316,170 266,188 298,206 320,192" fill="#fff" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="218" cy="190" r="8" fill="{S}"/><circle cx="294" cy="190" r="8" fill="{S}"/>',
            f'<circle cx="118" cy="264" r="42" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="394" cy="264" r="42" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="190" y="366" width="48" height="36" rx="14" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="274" y="366" width="48" height="36" rx="14" fill="{c1}" stroke="{S}" stroke-width="8"/>',
        ]
    elif dex == 63:  # Abra: meditating yellow fox-like psychic + brown chest armor + closed serene eyes
        s += [
            f'<ellipse cx="256" cy="316" rx="64" ry="74" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="204,264 308,264 292,334 220,334" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="196,164 166,94 236,138" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="316,164 346,94 276,138" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="196,162 316,162 292,246 256,262 220,246" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M214,202 L244,210 M298,202 L268,210" stroke="{eye}" stroke-width="7" stroke-linecap="round"/>',
            f'<ellipse cx="204" cy="382" rx="34" ry="18" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="308" cy="382" rx="34" ry="18" fill="{c1}" stroke="{S}" stroke-width="8"/>',
        ]
    elif dex == 64:  # Kadabra: psychic fox + crimson forehead star + long mustache + silver bent spoon
        s += [
            f'<ellipse cx="364" cy="318" rx="52" ry="26" transform="rotate(-18 364 318)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="312" rx="66" ry="76" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="204,258 308,258 292,324 220,324" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="192,158 158,86 234,132" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="320,158 354,86 278,132" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="194,158 318,158 292,242 256,256 220,242" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="256,166 264,182 280,184 268,194 272,208 256,200 240,208 244,194 232,184 248,182" fill="{c3}"/>',
            f'<polygon points="236,232 146,262 192,268" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="276,232 366,262 320,268" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<line x1="142" y1="342" x2="142" y2="210" stroke="{eye}" stroke-width="10" stroke-linecap="round"/>',
            f'<ellipse cx="142" cy="194" rx="18" ry="28" fill="{eye}" stroke="{S}" stroke-width="6"/>',
        ]
    elif dex == 65:  # Alakazam: twin silver spoons + grand sweeping mustache + armored psychic torso
        s += [
            f'<ellipse cx="256" cy="316" rx="64" ry="78" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="200,256 312,256 294,328 218,328" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="194,154 156,74 236,128" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="318,154 356,74 276,128" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="196,154 316,154 288,238 256,252 224,238" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="242,226 124,284 186,282" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="270,226 388,284 326,282" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<line x1="128" y1="342" x2="128" y2="206" stroke="{c3}" stroke-width="9" stroke-linecap="round"/><ellipse cx="128" cy="190" rx="16" ry="26" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<line x1="384" y1="342" x2="384" y2="206" stroke="{c3}" stroke-width="9" stroke-linecap="round"/><ellipse cx="384" cy="190" rx="16" ry="26" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<polygon points="214,190 242,198 218,206" fill="{S}"/><polygon points="298,190 270,198 294,206" fill="{S}"/>',
        ]
    elif dex == 66:  # Machop: blue-gray martial artist + 3 cream head ridges + crimson eyes
        s += [
            f'<polygon points="222,126 232,84 246,124" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<polygon points="244,122 256,74 268,122" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<polygon points="266,124 280,84 290,126" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<rect x="192" y="242" width="128" height="126" rx="46" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="184" r="58" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="232" cy="184" rx="12" ry="15" fill="{eye}" stroke="{S}" stroke-width="4"/><ellipse cx="280" cy="184" rx="12" ry="15" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            f'<rect x="136" y="252" width="44" height="84" rx="20" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="332" y="252" width="44" height="84" rx="20" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="200" y="352" width="42" height="54" rx="14" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="270" y="352" width="42" height="54" rx="14" fill="{c3}" stroke="{S}" stroke-width="8"/>',
        ]
    elif dex == 67:  # Machoke: powerful torso + red muscle stripes + gold champion belt
        s += [
            f'<polygon points="222,118 234,78 250,116" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<polygon points="244,114 256,70 268,114" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<polygon points="262,116 278,78 290,118" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<path d="M174,232 L338,232 L316,374 L196,374 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<rect x="190" y="330" width="132" height="30" rx="8" fill="{eye}" stroke="{S}" stroke-width="6"/>',
            f'<rect x="234" y="324" width="44" height="40" rx="10" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="256" cy="176" r="56" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="114" y="226" width="54" height="106" rx="22" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="344" y="226" width="54" height="106" rx="22" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="132" y="246" width="14" height="62" rx="6" fill="{c2}"/><rect x="366" y="246" width="14" height="62" rx="6" fill="{c2}"/>',
            f'<polygon points="220,174 248,184 224,194" fill="{c2}" stroke="{S}" stroke-width="4"/><polygon points="292,174 264,184 288,194" fill="{c2}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 68:  # Machamp: iconic 4 muscular arms + champion belt + duck-crest head
        s += [
            f'<polygon points="224,118 238,76 254,114" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<polygon points="244,114 256,68 268,114" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<polygon points="258,114 274,76 288,118" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<rect x="92" y="166" width="56" height="92" rx="24" transform="rotate(-24 120 212)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="364" y="166" width="56" height="92" rx="24" transform="rotate(24 392 212)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="104" y="256" width="52" height="96" rx="22" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="356" y="256" width="52" height="96" rx="22" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M174,228 L338,228 L314,376 L198,376 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<rect x="192" y="330" width="128" height="30" rx="8" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<rect x="234" y="324" width="44" height="40" rx="10" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="256" cy="176" r="56" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="220,174 248,184 224,194" fill="{eye}" stroke="{S}" stroke-width="4"/><polygon points="292,174 264,184 288,194" fill="{eye}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 69:  # Bellsprout: slender brown stem + two green leaves + yellow bell head with pink mouth
        s += [
            f'<path d="M256,226 Q234,306 256,396" fill="none" stroke="{eye}" stroke-width="16" stroke-linecap="round"/>',
            f'<path d="M256,396 L216,412 M256,396 L296,412" stroke="{eye}" stroke-width="12" stroke-linecap="round"/>',
            f'<ellipse cx="186" cy="302" rx="54" ry="26" transform="rotate(-24 186 302)" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="326" cy="302" rx="54" ry="26" transform="rotate(24 326 302)" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="242" cy="174" r="64" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="304" cy="186" rx="26" ry="38" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="304" cy="186" rx="14" ry="22" fill="{S}"/>',
            f'<circle cx="246" cy="154" r="9" fill="{S}"/>',
        ]
    elif dex == 70:  # Weepinbell: hanging yellow pitcher + two wide green leaves + wide pink lipped mouth
        s += [
            f'<path d="M256,94 Q282,66 306,96" fill="none" stroke="{c2}" stroke-width="10" stroke-linecap="round"/>',
            f'<ellipse cx="152" cy="242" rx="58" ry="26" transform="rotate(-28 152 242)" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="360" cy="242" rx="58" ry="26" transform="rotate(28 360 242)" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M174,234 C174,116 338,116 338,234 L352,326 L160,326 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="326" rx="98" ry="34" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="326" rx="70" ry="18" fill="{S}"/>',
            f'<circle cx="222" cy="248" r="14" fill="#fff" stroke="{S}" stroke-width="5"/><circle cx="290" cy="248" r="14" fill="#fff" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="222" cy="248" r="5" fill="{eye}"/><circle cx="290" cy="248" r="5" fill="{eye}"/>',
        ]
    elif dex == 71:  # Victreebel: huge golden pitcher trap + green leaf lid + fierce fangs + trailing vine
        s += [
            f'<path d="M326,356 Q408,354 398,274" fill="none" stroke="{eye}" stroke-width="12" stroke-linecap="round"/>',
            f'<ellipse cx="256" cy="112" rx="92" ry="32" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M164,186 C148,324 190,404 256,404 C322,404 364,324 348,186 Z" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="186" rx="94" ry="32" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="186" rx="68" ry="16" fill="{S}"/>',
            f'<polygon points="204,196 220,224 234,198" fill="#fff" stroke="{S}" stroke-width="4"/><polygon points="308,196 292,224 278,198" fill="#fff" stroke="{S}" stroke-width="4"/>',
            f'<polygon points="204,264 242,276 212,288" fill="#fff" stroke="{S}" stroke-width="5"/><polygon points="308,264 270,276 300,288" fill="#fff" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="222" cy="276" r="5" fill="{S}"/><circle cx="290" cy="276" r="5" fill="{S}"/>',
        ]
    elif dex == 72:  # Tentacool: glowing cyan jellyfish bell + 3 big ruby gems + twin whipping tentacles
        s += [
            f'<path d="M224,274 Q186,342 152,402 M288,274 Q326,342 360,402" fill="none" stroke="{c3}" stroke-width="18" stroke-linecap="round"/>',
            f'<ellipse cx="256" cy="184" rx="92" ry="86" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="182" cy="176" rx="28" ry="34" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="330" cy="176" rx="28" ry="34" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="126" r="22" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<polygon points="212,224 244,234 218,244" fill="{eye}" stroke="{S}" stroke-width="5"/><polygon points="300,224 268,234 294,244" fill="{eye}" stroke="{S}" stroke-width="5"/>',
        ]
    elif dex == 73:  # Tentacruel: wide armored sea-jelly crown + huge central ruby + multi tentacles
        s += [
            f'<path d="M190,278 Q134,334 114,404 M228,284 Q198,350 184,412 M284,284 Q314,350 328,412 M322,278 Q378,334 398,404" fill="none" stroke="{c3}" stroke-width="16" stroke-linecap="round"/>',
            f'<path d="M138,214 C138,98 374,98 374,214 L344,284 L168,284 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="166" rx="52" ry="36" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="164" cy="212" rx="22" ry="28" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="348" cy="212" rx="22" ry="28" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<polygon points="204,236 244,246 212,258" fill="{eye}" stroke="{S}" stroke-width="5"/><polygon points="308,236 268,246 300,258" fill="{eye}" stroke="{S}" stroke-width="5"/>',
        ]
    elif dex == 74:  # Geodude: faceted floating boulder + heavy muscular stone arms
        s += [
            f'<path d="M168,256 L108,216 L132,174 L176,204" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M344,256 L404,216 L380,174 L336,204" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="184,182 256,146 328,182 346,264 316,336 196,336 166,264" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="204,196 256,168 308,196 286,240 226,240" fill="{c3}" opacity="0.45"/>',
            f'<polygon points="204,234 246,246 214,256" fill="#fff" stroke="{S}" stroke-width="5"/><polygon points="308,234 266,246 298,256" fill="#fff" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="224" cy="246" r="5" fill="{eye}"/><circle cx="288" cy="246" r="5" fill="{eye}"/>',
            f'<path d="M226,292 Q256,308 286,292" fill="none" stroke="{S}" stroke-width="7" stroke-linecap="round"/>',
        ]
    elif dex == 75:  # Graveler: heavy faceted crag sphere + 4 stone arms + furrowed brow
        s += [
            f'<rect x="98" y="196" width="58" height="44" rx="16" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="356" y="196" width="58" height="44" rx="16" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="164,148 256,112 348,148 376,256 340,362 172,362 136,256" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="172,172 256,154 340,172 324,202 188,202" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="222" cy="222" r="13" fill="#fff" stroke="{S}" stroke-width="5"/><circle cx="290" cy="222" r="13" fill="#fff" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="222" cy="222" r="5" fill="{eye}"/><circle cx="290" cy="222" r="5" fill="{eye}"/>',
            f'<path d="M214,274 L298,274 L282,306 L230,306 Z" fill="{S}"/>',
            f'<rect x="192" y="354" width="44" height="52" rx="14" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="276" y="354" width="44" height="52" rx="14" fill="{c2}" stroke="{S}" stroke-width="8"/>',
        ]
    elif dex == 76:  # Golem: giant plated boulder shell + reptilian head & stout limbs protruding
        s += [
            f'<circle cx="256" cy="248" r="126" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="186,162 256,136 326,162 346,232 256,256 166,232" fill="{c3}" opacity="0.55" stroke="{S}" stroke-width="5"/>',
            f'<polygon points="166,232 256,256 346,232 326,332 256,356 186,332" fill="none" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="256" cy="264" rx="52" ry="44" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="234" cy="256" r="10" fill="{eye}" stroke="{S}" stroke-width="4"/><circle cx="278" cy="256" r="10" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            f'<rect x="108" y="254" width="48" height="68" rx="16" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="356" y="254" width="48" height="68" rx="16" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="186" y="354" width="46" height="54" rx="14" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="280" y="354" width="46" height="54" rx="14" fill="{c2}" stroke="{S}" stroke-width="8"/>',
        ]
    elif dex == 77:  # Ponyta: cream foal + blazing orange/red flame mane & tail
        s += [
            f'<path d="M332,262 Q418,224 410,148 Q372,174 342,208 Q382,210 356,274 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M214,154 Q236,68 278,108 Q304,84 304,154 Q276,174 214,154 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<rect x="172" y="246" width="168" height="96" rx="46" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="222" cy="186" rx="52" ry="46" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="172,188 136,204 166,222" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<circle cx="212" cy="182" r="9" fill="{S}"/><circle cx="209" cy="178" r="3" fill="#fff"/>',
            f'<rect x="184" y="330" width="28" height="76" rx="10" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="298" y="330" width="28" height="76" rx="10" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="184" y="388" width="28" height="18" rx="4" fill="{eye}"/><rect x="298" y="388" width="28" height="18" rx="4" fill="{eye}"/>',
        ]
    elif dex == 78:  # Rapidash: sleek unicorn steed + golden forehead horn + sweeping flame mane
        s += [
            f'<path d="M332,256 Q430,204 424,116 Q378,154 340,206 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M218,148 Q264,54 328,118 Q298,176 244,224 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="184,142 132,74 206,128" fill="{eye}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<rect x="164" y="238" width="184" height="98" rx="46" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="212" cy="176" rx="50" ry="42" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="202" cy="172" r="9" fill="{c3}" stroke="{S}" stroke-width="3"/>',
            f'<rect x="176" y="324" width="28" height="82" rx="10" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="304" y="324" width="28" height="82" rx="10" fill="{c1}" stroke="{S}" stroke-width="8"/>',
        ]
    elif dex == 79:  # Slowpoke: chill pink hippo-salamander + cream snout + white-tipped tail
        s += [
            f'<path d="M336,318 Q410,308 402,248" fill="none" stroke="{c1}" stroke-width="24" stroke-linecap="round"/>',
            f'<circle cx="402" cy="244" r="14" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="256" cy="306" rx="104" ry="76" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="322" rx="74" ry="44" fill="{c2}" opacity="0.7"/>',
            f'<circle cx="196" cy="174" r="22" fill="{c1}" stroke="{S}" stroke-width="8"/><circle cx="316" cy="174" r="22" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="214" rx="78" ry="62" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="244" rx="54" ry="26" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="222" cy="202" r="14" fill="#fff" stroke="{S}" stroke-width="5"/><circle cx="290" cy="202" r="14" fill="#fff" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="222" cy="202" r="4" fill="{eye}"/><circle cx="290" cy="202" r="4" fill="{eye}"/>',
        ]
    elif dex == 80:  # Slowbro: upright pink hippo + spiral gray shell clamped onto tail
        s += [
            f'<ellipse cx="358" cy="324" rx="56" ry="46" fill="{c3}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="340,280 358,248 376,280" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="344" cy="322" r="8" fill="#fff" stroke="{S}" stroke-width="4"/><circle cx="372" cy="322" r="8" fill="#fff" stroke="{S}" stroke-width="4"/>',
            f'<ellipse cx="236" cy="308" rx="88" ry="86" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="236" cy="316" rx="56" ry="54" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="236" cy="196" rx="68" ry="56" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="236" cy="224" rx="46" ry="22" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="208" cy="186" r="13" fill="#fff" stroke="{S}" stroke-width="5"/><circle cx="264" cy="186" r="13" fill="#fff" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="208" cy="186" r="4" fill="{eye}"/><circle cx="264" cy="186" r="4" fill="{eye}"/>',
        ]
    elif dex == 81:  # Magnemite: steel sphere + big central eye + twin red/blue horseshoe magnets + screws
        s += [
            f'<rect x="242" y="102" width="28" height="58" rx="8" fill="{eye}" stroke="{S}" stroke-width="7"/>',
            f'<rect x="220" y="96" width="72" height="22" rx="8" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<path d="M182,226 L124,226 L124,298 L182,298" fill="none" stroke="{c1}" stroke-width="26" stroke-linejoin="round"/>',
            f'<path d="M182,226 L124,226 L124,298 L182,298" fill="none" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<rect x="112" y="212" width="24" height="26" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<rect x="112" y="284" width="24" height="26" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M330,226 L388,226 L388,298 L330,298" fill="none" stroke="{c1}" stroke-width="26" stroke-linejoin="round"/>',
            f'<rect x="376" y="212" width="24" height="26" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<rect x="376" y="284" width="24" height="26" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="256" cy="262" r="82" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="262" r="40" fill="#fff" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="262" r="14" fill="{S}"/>',
        ]
    elif dex == 82:  # Magneton: triad of linked steel orbs + 6 magnets
        for cx, cy in ((256, 174), (176, 304), (336, 304)):
            s += [
                f'<circle cx="{cx}" cy="{cy}" r="60" fill="{c1}" stroke="{S}" stroke-width="9"/>',
                f'<circle cx="{cx}" cy="{cy}" r="28" fill="#fff" stroke="{S}" stroke-width="6"/>',
                f'<circle cx="{cx}" cy="{cy}" r="10" fill="{S}"/>',
            ]
        s += [
            f'<rect x="112" y="148" width="26" height="44" rx="6" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<rect x="374" y="148" width="26" height="44" rx="6" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<rect x="92" y="286" width="26" height="44" rx="6" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<rect x="394" y="286" width="26" height="44" rx="6" fill="{c2}" stroke="{S}" stroke-width="6"/>',
        ]
    elif dex == 83:  # Farfetch'd: brown wild duck + V-unibrow + proud green leek stalk
        s += [
            f'<rect x="334" y="124" width="26" height="224" rx="10" transform="rotate(18 347 236)" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="242" cy="306" rx="76" ry="82" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="242" cy="322" rx="46" ry="52" fill="{c2}"/>',
            f'<circle cx="242" cy="186" r="58" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="204,158 242,178 280,158 272,172 242,190 212,172" fill="{eye}"/>',
            f'<polygon points="216,214 268,214 242,246" fill="#f59e0b" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<circle cx="220" cy="188" r="10" fill="#fff" stroke="{S}" stroke-width="4"/><circle cx="264" cy="188" r="10" fill="#fff" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="222" cy="188" r="4" fill="{S}"/><circle cx="262" cy="188" r="4" fill="{S}"/>',
        ]
    elif dex == 84:  # Doduo: twin-headed brown kiwi runner + long necks + golden beaks
        s += [
            f'<line x1="220" y1="262" x2="178" y2="152" stroke="{c1}" stroke-width="24" stroke-linecap="round"/>',
            f'<line x1="292" y1="262" x2="334" y2="152" stroke="{c1}" stroke-width="24" stroke-linecap="round"/>',
            f'<circle cx="176" cy="144" r="40" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="336" cy="144" r="40" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="138,144 102,154 142,166" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<polygon points="374,144 410,154 370,166" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="164" cy="138" r="8" fill="{eye}"/><circle cx="348" cy="138" r="8" fill="{eye}"/>',
            f'<ellipse cx="256" cy="296" rx="84" ry="66" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="214" y="352" width="22" height="58" rx="8" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<rect x="276" y="352" width="22" height="58" rx="8" fill="{c2}" stroke="{S}" stroke-width="7"/>',
        ]
    elif dex == 85:  # Dodrio: three crowned heads + black torso + pink plume tail
        s += [
            f'<polygon points="324,264 396,216 382,296" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<line x1="220" y1="258" x2="156" y2="158" stroke="{c1}" stroke-width="20" stroke-linecap="round"/>',
            f'<line x1="256" y1="248" x2="256" y2="122" stroke="{c1}" stroke-width="22" stroke-linecap="round"/>',
            f'<line x1="292" y1="258" x2="356" y2="158" stroke="{c1}" stroke-width="20" stroke-linecap="round"/>',
            f'<circle cx="154" cy="152" r="34" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="118" r="36" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="358" cy="152" r="34" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="242,84 256,56 270,84" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="256" cy="294" rx="82" ry="64" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="214" y="350" width="22" height="60" rx="8" fill="{eye}" stroke="{S}" stroke-width="7"/>',
            f'<rect x="276" y="350" width="22" height="60" rx="8" fill="{eye}" stroke="{S}" stroke-width="7"/>',
        ]
    elif dex == 86:  # Seel: white sea lion + forehead horn + playful pink tongue
        s += [
            f'<path d="M168,354 C140,264 196,174 268,174 C338,174 374,262 346,348 C374,368 408,354 416,320 C414,382 342,402 256,396 C192,396 176,378 168,354 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="256,120 238,178 274,178" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<circle cx="222" cy="230" r="13" fill="{eye}"/><circle cx="290" cy="230" r="13" fill="{eye}"/>',
            '<circle cx="218" cy="226" r="4" fill="#fff"/><circle cx="286" cy="226" r="4" fill="#fff"/>',
            f'<ellipse cx="256" cy="272" rx="22" ry="18" fill="{c3}" stroke="{S}" stroke-width="5"/>',
        ]
    elif dex == 87:  # Dewgong: graceful snow-white sea lion + sweeping ice-blue tail fin + horn
        s += [
            f'<path d="M324,334 Q420,322 414,228 Q372,262 332,292 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M162,364 C138,266 196,158 260,158 C332,158 362,272 334,364 C296,404 202,404 162,364 Z" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="256,102 242,162 270,162" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<circle cx="226" cy="214" r="11" fill="{eye}"/><circle cx="286" cy="214" r="11" fill="{eye}"/>',
            '<circle cx="223" cy="210" r="3.5" fill="#fff"/><circle cx="283" cy="210" r="3.5" fill="#fff"/>',
            f'<path d="M234,248 Q256,262 278,248" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
        ]
    elif dex == 88:  # Grimer: oozy purple sludge mound + raised gooey arms + wide grinning mouth
        s += [
            f'<path d="M116,384 Q124,292 174,256 Q138,204 162,178 Q192,192 210,224 Q242,164 282,174 Q326,184 342,248 Q386,216 398,256 Q374,296 364,334 Q404,358 396,384 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M148,376 Q256,348 364,376" fill="none" stroke="{c2}" stroke-width="10" stroke-linecap="round" opacity="0.65"/>',
            f'<circle cx="228" cy="242" r="17" fill="#fff" stroke="{S}" stroke-width="5"/><circle cx="284" cy="242" r="17" fill="#fff" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="230" cy="244" r="6" fill="{S}"/><circle cx="282" cy="244" r="6" fill="{S}"/>',
            f'<path d="M214,290 Q256,332 298,290 Z" fill="{c3}" stroke="{S}" stroke-width="6"/>',
        ]
    elif dex == 89:  # Muk: massive towering toxic wave + angry eyes + dripping mouth
        s += [
            f'<path d="M96,396 Q104,274 162,216 Q130,156 168,128 Q210,148 228,176 Q268,120 318,158 Q364,196 382,262 Q420,304 416,396 Z" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<path d="M142,380 Q256,342 370,380" fill="none" stroke="{c2}" stroke-width="14" stroke-linecap="round" opacity="0.7"/>',
            f'<polygon points="198,214 246,232 204,244" fill="#fff" stroke="{S}" stroke-width="5"/><polygon points="314,214 266,232 308,244" fill="#fff" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="222" cy="230" r="6" fill="{S}"/><circle cx="290" cy="230" r="6" fill="{S}"/>',
            f'<path d="M188,284 Q256,356 324,284 Q256,304 188,284 Z" fill="{c3}" stroke="{S}" stroke-width="7"/>',
        ]
    elif dex == 90:  # Shellder: hinged purple bivalve shell + dark core + cheeky pink tongue
        s += [
            f'<polygon points="256,104 236,154 276,154" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<path d="M138,242 C138,142 374,142 374,242 Z" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M138,274 C138,374 374,374 374,274 Z" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="258" rx="92" ry="44" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="226" cy="246" r="15" fill="{eye}" stroke="{S}" stroke-width="4"/><circle cx="286" cy="246" r="15" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="228" cy="246" r="5" fill="{S}"/><circle cx="284" cy="246" r="5" fill="{S}"/>',
            f'<ellipse cx="256" cy="300" rx="22" ry="30" fill="{c3}" stroke="{S}" stroke-width="6"/>',
        ]
    elif dex == 91:  # Cloyster: spiked armored purple oyster + menacing dark pearl core + horn
        s += [
            f'<polygon points="256,74 234,144 278,144" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="148,142 184,186 154,218" fill="{c1}" stroke="{S}" stroke-width="7"/><polygon points="364,142 328,186 358,218" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="134,316 182,294 166,348" fill="{c1}" stroke="{S}" stroke-width="7"/><polygon points="378,316 330,294 346,348" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="256" cy="258" rx="116" ry="126" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="258" rx="78" ry="102" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="258" r="58" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="222,242 248,252 226,262" fill="{eye}"/><polygon points="290,242 264,252 286,262" fill="{eye}"/>',
            f'<path d="M232,286 Q256,302 280,286" fill="none" stroke="{eye}" stroke-width="6" stroke-linecap="round"/>',
        ]
    elif dex == 92:  # Gastly: dark spectral orb + billowing violet gas halo + fanged smile
        s += [
            f'<circle cx="256" cy="256" r="154" fill="{c2}" opacity="0.38"/>',
            f'<circle cx="176" cy="176" r="56" fill="{c3}" opacity="0.45"/><circle cx="344" cy="196" r="52" fill="{c2}" opacity="0.45"/><circle cx="326" cy="336" r="58" fill="{c3}" opacity="0.4"/>',
            f'<circle cx="256" cy="256" r="96" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="192,216 250,256 196,264" fill="{eye}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<polygon points="320,216 262,256 316,264" fill="{eye}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<circle cx="218" cy="248" r="6" fill="{S}"/><circle cx="294" cy="248" r="6" fill="{S}"/>',
            f'<path d="M212,296 Q256,334 300,296 Z" fill="#f43f5e" stroke="{S}" stroke-width="5"/>',
            f'<polygon points="224,298 232,316 240,298" fill="#fff"/><polygon points="288,298 280,316 272,298" fill="#fff"/>',
        ]
    elif dex == 93:  # Haunter: jagged floating phantom + detached clawed hands + sinister grin
        s += [
            f'<polygon points="118,294 148,254 166,286 144,324" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="394,294 364,254 346,286 368,324" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="160,136 220,164 256,112 292,164 352,136 334,242 256,374 178,242" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="200,204 248,236 204,244" fill="{eye}" stroke="{S}" stroke-width="5"/><polygon points="312,204 264,236 308,244" fill="{eye}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M198,274 L218,298 L236,280 L256,304 L276,280 L294,298 L314,274" fill="none" stroke="{c2}" stroke-width="10" stroke-linejoin="round"/>',
        ]
    elif dex == 94:  # Gengar: iconic spiky shadow silhouette + glowing crimson eyes + wide white grin
        s += [
            f'<polygon points="164,198 134,88 222,148" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="348,198 378,88 290,148" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="222,148 240,104 256,144 272,104 290,148" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="276" rx="116" ry="110" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="184,218 248,252 192,262" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="328,218 264,252 320,262" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M180,294 Q256,356 332,294 Q256,314 180,294 Z" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<line x1="216" y1="304" x2="216" y2="328" stroke="{S}" stroke-width="5"/><line x1="256" y1="308" x2="256" y2="336" stroke="{S}" stroke-width="5"/><line x1="296" y1="304" x2="296" y2="328" stroke="{S}" stroke-width="5"/>',
        ]
    elif dex == 95:  # Onix: coiling chain of faceted boulders + horned rock head
        for cx, cy, r in ((346, 368, 34), (296, 376, 40), (236, 368, 44), (176, 336, 48), (156, 272, 52), (192, 212, 54)):
            s += [f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{c2}" stroke="{S}" stroke-width="8"/>']
        s += [
            f'<polygon points="274,84 252,148 296,148" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="212,154 274,132 346,162 356,222 292,256 226,232" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="268,184 316,192 284,206" fill="{eye}"/>',
        ]
    elif dex == 96:  # Drowzee: yellow-and-brown tapir + drooping trunk + wavy hypnotic fingers
        s += [
            f'<ellipse cx="256" cy="316" rx="92" ry="82" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M164,296 Q256,262 348,296 L336,232 L176,232 Z" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="186" r="66" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M238,208 Q256,276 286,262" fill="none" stroke="{c1}" stroke-width="26" stroke-linecap="round"/>',
            f'<path d="M238,208 Q256,276 286,262" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
            f'<ellipse cx="226" cy="182" rx="14" ry="8" fill="#fff" stroke="{S}" stroke-width="5"/><ellipse cx="286" cy="182" rx="14" ry="8" fill="#fff" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="226" cy="182" r="4" fill="{eye}"/><circle cx="286" cy="182" r="4" fill="{eye}"/>',
        ]
    elif dex == 97:  # Hypno: yellow psychic + fluffy white neck ruff + swinging silver pendulum
        s += [
            f'<ellipse cx="256" cy="318" rx="74" ry="84" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="242" rx="84" ry="30" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="196,154 166,94 234,138" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="316,154 346,94 278,138" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="184" r="60" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="204" rx="14" ry="24" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="214,174 244,182 220,192" fill="#fff" stroke="{S}" stroke-width="4"/><polygon points="298,174 268,182 292,192" fill="#fff" stroke="{S}" stroke-width="4"/>',
            f'<line x1="362" y1="228" x2="386" y2="336" stroke="{c3}" stroke-width="6"/>',
            f'<circle cx="386" cy="348" r="22" fill="{c3}" stroke="{S}" stroke-width="7"/>',
        ]
    elif dex == 98:  # Krabby: orange/cream crab + twin large pincers + 4 nimble legs
        s += [
            f'<path d="M188,242 L134,182 C108,144 156,112 184,158 L166,184 L198,176 C214,202 204,228 188,242 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M324,242 L378,182 C404,144 356,112 328,158 L346,184 L314,176 C298,202 308,228 324,242 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="284" rx="88" ry="68" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M174,302 Q256,368 338,302 Z" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="222" cy="258" r="14" fill="#fff" stroke="{S}" stroke-width="5"/><circle cx="290" cy="258" r="14" fill="#fff" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="222" cy="258" r="5" fill="{eye}"/><circle cx="290" cy="258" r="5" fill="{eye}"/>',
            f'<path d="M188,334 L144,386 M224,346 L202,398 M288,346 L310,398 M324,334 L368,386" stroke="{c2}" stroke-width="14" stroke-linecap="round"/>',
        ]
    elif dex == 99:  # Kingler: crowned crimson crab + colossal asymmetrical left crusher claw
        s += [
            f'<path d="M196,246 L112,188 C74,132 138,76 196,136 L166,174 L214,162 C232,196 218,232 196,246 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M324,252 L372,202 C394,168 358,144 334,180 L348,200 L322,196 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="204,218 220,164 242,204 256,154 270,204 292,164 308,218" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="288" rx="92" ry="68" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M172,306 Q256,374 340,306 Z" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="222" cy="264" r="13" fill="#fff" stroke="{S}" stroke-width="5"/><circle cx="290" cy="264" r="13" fill="#fff" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="222" cy="264" r="5" fill="{eye}"/><circle cx="290" cy="264" r="5" fill="{eye}"/>',
        ]
    elif dex == 100:  # Voltorb: crisp red/white electric orb with angry furrowed eyes
        s += [
            f'<path d="M136,264 A120,120 0 0,1 376,264 Z" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M136,264 A120,120 0 0,0 376,264 Z" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<line x1="136" y1="264" x2="376" y2="264" stroke="{c3}" stroke-width="10"/>',
            f'<polygon points="188,208 242,232 204,244" fill="#fff" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="324,208 270,232 308,244" fill="#fff" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<circle cx="214" cy="230" r="6" fill="{S}"/><circle cx="298" cy="230" r="6" fill="{S}"/>',
        ]
    return s
