"""Bespoke stylized-geometric SVG creature specs for Paldea #906-#965 + Oinkologne/Maushold/Squawkabilly forms."""
from __future__ import annotations
from typing import Dict, List

SPECIES_BATCH_906_965: Dict[int, dict] = {
    906: {"n": "Sprigatito",   "np": ("#1d3820","#86efac","#22c55e","#f472b6","#dc2626"), "sp": ("#163834","#5eead4","#14b8a6","#a855f7","#7e22ce"), "sc": 0.90},
    907: {"n": "Floragato",    "np": ("#1c3820","#4ade80","#22c55e","#ec4899","#dc2626"), "sp": ("#163834","#2dd4bf","#0f766e","#a855f7","#7e22ce"), "sc": 0.95},
    908: {"n": "Meowscarada",  "np": ("#1c3822","#22c55e","#1e293b","#ec4899","#dc2626"), "sp": ("#183634","#14b8a6","#334155","#a855f7","#7e22ce"), "sc": 1.00},
    909: {"n": "Fuecoco",      "np": ("#3d1c1c","#ef4444","#fef3c7","#facc15","#1e293b"), "sp": ("#3d2032","#ec4899","#fef3c7","#facc15","#1e293b"), "sc": 0.90},
    910: {"n": "Crocalor",     "np": ("#3d1e18","#ea580c","#facc15","#fef3c7","#1e293b"), "sp": ("#3d2032","#ec4899","#facc15","#fef3c7","#1e293b"), "sc": 0.96},
    911: {"n": "Skeledirge",   "np": ("#3d1a1c","#dc2626","#f8fafc","#f97316","#facc15"), "sp": ("#3d1c32","#ec4899","#f8fafc","#f97316","#facc15"), "sc": 1.00},
    912: {"n": "Quaxly",       "np": ("#162f45","#f8fafc","#38bdf8","#facc15","#1e293b"), "sp": ("#163838","#f8fafc","#2dd4bf","#facc15","#1e293b"), "sc": 0.90},
    913: {"n": "Quaxwell",     "np": ("#162c45","#f8fafc","#2563eb","#38bdf8","#1e293b"), "sp": ("#163838","#f8fafc","#14b8a6","#5eead4","#1e293b"), "sc": 0.95},
    914: {"n": "Quaquaval",    "np": ("#162845","#2563eb","#dc2626","#facc15","#38bdf8"), "sp": ("#163838","#14b8a6","#f472b6","#facc15","#5eead4"), "sc": 1.00},
    915: {"n": "Lechonk",      "np": ("#242228","#334155","#f472b6","#facc15","#1e293b"), "sp": ("#3d2432","#f9a8d4","#f472b6","#facc15","#1e293b"), "sc": 0.91},
    916: {"n": "Oinkologne",   "np": ("#222028","#1e293b","#f472b6","#facc15","#1e293b"), "sp": ("#3d2232","#f472b6","#fbcfe8","#facc15","#1e293b"), "sc": 0.98},
    917: {"n": "Tarountula",   "np": ("#2c3024","#f8fafc","#84cc16","#22c55e","#1e293b"), "sp": ("#3d1c22","#dc2626","#f8fafc","#ef4444","#1e293b"), "sc": 0.90},
    918: {"n": "Spidops",      "np": ("#1f381c","#4ade80","#22c55e","#facc15","#dc2626"), "sp": ("#3d1c22","#dc2626","#f43f5e","#facc15","#38bdf8"), "sc": 0.98},
    919: {"n": "Nymble",       "np": ("#24262c","#334155","#22c55e","#facc15","#1e293b"), "sp": ("#3a3014","#eab308","#84cc16","#facc15","#1e293b"), "sc": 0.90},
    920: {"n": "Lokix",        "np": ("#1e2028","#1e293b","#334155","#dc2626","#facc15"), "sp": ("#24381c","#65a30d","#334155","#f97316","#facc15"), "sc": 0.99},
    921: {"n": "Pawmi",        "np": ("#3d2616","#f97316","#fef3c7","#facc15","#1e293b"), "sp": ("#3d2230","#f43f5e","#fef3c7","#facc15","#1e293b"), "sc": 0.90},
    922: {"n": "Pawmo",        "np": ("#3d2416","#f97316","#fef3c7","#facc15","#1e293b"), "sp": ("#3d2030","#f43f5e","#fef3c7","#facc15","#1e293b"), "sc": 0.95},
    923: {"n": "Pawmot",       "np": ("#3d2416","#f97316","#fef3c7","#facc15","#1e293b"), "sp": ("#3d2030","#f43f5e","#fef3c7","#facc15","#1e293b"), "sc": 0.99},
    924: {"n": "Tandemaus",    "np": ("#2a2c34","#f8fafc","#bae6fd","#f472b6","#1e293b"), "sp": ("#383024","#f8fafc","#fef08a","#f472b6","#1e293b"), "sc": 0.92},
    925: {"n": "Maushold",     "np": ("#2a2c34","#f8fafc","#bae6fd","#f472b6","#1e293b"), "sp": ("#383024","#f8fafc","#fef08a","#f472b6","#1e293b"), "sc": 0.97},
    926: {"n": "Fidough",      "np": ("#3a3018","#fef08a","#facc15","#f472b6","#1e293b"), "sp": ("#382818","#d97706","#f59e0b","#f472b6","#1e293b"), "sc": 0.91},
    927: {"n": "Dachsbun",     "np": ("#382618","#d97706","#fef3c7","#f59e0b","#1e293b"), "sp": ("#332216","#9a3412","#fde68a","#d97706","#1e293b"), "sc": 0.98},
    928: {"n": "Smoliv",       "np": ("#22381c","#84cc16","#22c55e","#facc15","#1e293b"), "sp": ("#24242c","#84cc16","#1e293b","#facc15","#1e293b"), "sc": 0.89},
    929: {"n": "Dolliv",       "np": ("#22381c","#86efac","#22c55e","#facc15","#1e293b"), "sp": ("#242828","#86efac","#1e293b","#facc15","#1e293b"), "sc": 0.95},
    930: {"n": "Arboliva",     "np": ("#1c3820","#4ade80","#22c55e","#1e293b","#dc2626"), "sp": ("#242824","#86efac","#1e293b","#a855f7","#dc2626"), "sc": 1.00},
    931: {"n": "Squawkabilly", "np": ("#1c3820","#22c55e","#1e293b","#facc15","#f8fafc"), "sp": ("#1f3824","#4ade80","#1e293b","#f472b6","#f8fafc"), "sc": 0.95},
    932: {"n": "Nacli",        "np": ("#332c24","#f8fafc","#d6d3d1","#a8794b","#f97316"), "sp": ("#382a1c","#fde68a","#d4a359","#9a5b32","#f97316"), "sc": 0.90},
    933: {"n": "Naclstack",    "np": ("#332c24","#f8fafc","#d6d3d1","#a8794b","#f97316"), "sp": ("#382a1c","#fde68a","#d4a359","#9a5b32","#f97316"), "sc": 0.95},
    934: {"n": "Garganacl",    "np": ("#332c24","#f8fafc","#d6d3d1","#a8794b","#f97316"), "sp": ("#382a1c","#fde68a","#d4a359","#9a5b32","#f97316"), "sc": 1.00},
    935: {"n": "Charcadet",    "np": ("#3d1c1c","#dc2626","#1e293b","#f97316","#facc15"), "sp": ("#3d1c1c","#dc2626","#1e293b","#38bdf8","#60a5fa"), "sc": 0.92},
    936: {"n": "Armarouge",    "np": ("#3d2016","#dc2626","#facc15","#f97316","#38bdf8"), "sp": ("#3d2016","#dc2626","#facc15","#38bdf8","#60a5fa"), "sc": 1.00},
    937: {"n": "Ceruledge",    "np": ("#241c40","#1e1b4b","#a855f7","#ec4899","#facc15"), "sp": ("#241c40","#1e1b4b","#a855f7","#facc15","#dc2626"), "sc": 1.00},
    938: {"n": "Tadbulb",      "np": ("#3a3114","#facc15","#fef08a","#1e293b","#38bdf8"), "sp": ("#3d2416","#f97316","#fef08a","#1e293b","#38bdf8"), "sc": 0.90},
    939: {"n": "Bellibolt",    "np": ("#1f381c","#4ade80","#facc15","#f8fafc","#1e293b"), "sp": ("#3a3114","#facc15","#f97316","#f8fafc","#1e293b"), "sc": 0.99},
    940: {"n": "Wattrel",      "np": ("#262420","#1e293b","#facc15","#f8fafc","#f97316"), "sp": ("#33261c","#78350f","#facc15","#f8fafc","#f97316"), "sc": 0.92},
    941: {"n": "Kilowattrel",  "np": ("#28261e","#1e293b","#facc15","#f8fafc","#f97316"), "sp": ("#382618","#9a3412","#facc15","#f8fafc","#f97316"), "sc": 0.99},
    942: {"n": "Maschiff",     "np": ("#36281c","#a8794b","#1e293b","#f8fafc","#1e293b"), "sp": ("#2e1e3d","#9333ea","#1e293b","#f8fafc","#1e293b"), "sc": 0.92},
    943: {"n": "Mabosstiff",   "np": ("#24242c","#475569","#f8fafc","#1e293b","#dc2626"), "sp": ("#2b1e3d","#6b21a8","#f8fafc","#1e293b","#dc2626"), "sc": 1.00},
    944: {"n": "Shroodle",     "np": ("#262632","#475569","#a855f7","#22c55e","#facc15"), "sp": ("#2b2238","#64748b","#ec4899","#4ade80","#facc15"), "sc": 0.90},
    945: {"n": "Grafaiai",     "np": ("#242430","#334155","#22c55e","#ec4899","#facc15"), "sp": ("#332030","#475569","#f97316","#f43f5e","#facc15"), "sc": 0.98},
    946: {"n": "Bramblin",     "np": ("#33261c","#9a5b32","#d4a359","#facc15","#1e293b"), "sp": ("#382e24","#cbd5e1","#a8794b","#facc15","#1e293b"), "sc": 0.91},
    947: {"n": "Brambleghast", "np": ("#33261c","#9a5b32","#d4a359","#facc15","#ef4444"), "sp": ("#382e24","#cbd5e1","#a8794b","#facc15","#ef4444"), "sc": 0.99},
    948: {"n": "Toedscool",    "np": ("#362a1e","#d4a359","#1e293b","#f8fafc","#1e293b"), "sp": ("#382a34","#f8fafc","#a855f7","#fbcfe8","#1e293b"), "sc": 0.92},
    949: {"n": "Toedscruel",   "np": ("#26262c","#334155","#f472b6","#f8fafc","#1e293b"), "sp": ("#3d2434","#f472b6","#f8fafc","#fbcfe8","#1e293b"), "sc": 0.99},
    950: {"n": "Klawf",        "np": ("#3d2216","#f97316","#fef3c7","#dc2626","#1e293b"), "sp": ("#162f45","#38bdf8","#fef3c7","#0284c7","#1e293b"), "sc": 0.98},
    951: {"n": "Capsakid",     "np": ("#1f381c","#4ade80","#22c55e","#facc15","#1e293b"), "sp": ("#29381c","#84cc16","#16a34a","#facc15","#1e293b"), "sc": 0.90},
    952: {"n": "Scovillain",   "np": ("#3d1c1c","#dc2626","#22c55e","#facc15","#1e293b"), "sp": ("#262c38","#dc2626","#3b82f6","#facc15","#1e293b"), "sc": 0.99},
    953: {"n": "Rellor",       "np": ("#36261a","#78350f","#f97316","#facc15","#1e293b"), "sp": ("#3a3014","#facc15","#d97706","#fef08a","#1e293b"), "sc": 0.90},
    954: {"n": "Rabsca",       "np": ("#2e1e40","#a855f7","#facc15","#38bdf8","#f8fafc"), "sp": ("#3d1c22","#dc2626","#facc15","#38bdf8","#f8fafc"), "sc": 0.98},
    955: {"n": "Flittle",      "np": ("#3a3114","#fef08a","#f472b6","#facc15","#1e293b"), "sp": ("#1c3824","#86efac","#f472b6","#facc15","#1e293b"), "sc": 0.90},
    956: {"n": "Espathra",     "np": ("#3a3014","#facc15","#ec4899","#38bdf8","#1e293b"), "sp": ("#33241c","#78350f","#ec4899","#38bdf8","#1e293b"), "sc": 1.00},
    957: {"n": "Tinkatink",    "np": ("#3d2434","#f472b6","#94a3b8","#f8fafc","#1e293b"), "sp": ("#382824","#f472b6","#b45309","#f8fafc","#1e293b"), "sc": 0.91},
    958: {"n": "Tinkatuff",    "np": ("#3d2234","#f472b6","#94a3b8","#f8fafc","#1e293b"), "sp": ("#382624","#f472b6","#b45309","#f8fafc","#1e293b"), "sc": 0.95},
    959: {"n": "Tinkaton",     "np": ("#3d2034","#f472b6","#94a3b8","#cbd5e1","#1e293b"), "sp": ("#382424","#f472b6","#b45309","#d4a359","#1e293b"), "sc": 1.00},
    960: {"n": "Wiglett",      "np": ("#2a2c34","#f8fafc","#f472b6","#94a3b8","#1e293b"), "sp": ("#3a3114","#facc15","#a855f7","#94a3b8","#1e293b"), "sc": 0.91},
    961: {"n": "Wugtrio",      "np": ("#3d1c1c","#ef4444","#f8fafc","#f472b6","#1e293b"), "sp": ("#162c45","#38bdf8","#f8fafc","#facc15","#1e293b"), "sc": 0.98},
    962: {"n": "Bombirdier",   "np": ("#262832","#f8fafc","#1e293b","#f97316","#38bdf8"), "sp": ("#282834","#cbd5e1","#334155","#f97316","#38bdf8"), "sc": 0.99},
    963: {"n": "Finizen",      "np": ("#162f45","#38bdf8","#f8fafc","#f472b6","#1e293b"), "sp": ("#2e1e40","#c084fc","#f8fafc","#f472b6","#1e293b"), "sc": 0.92},
    964: {"n": "Palafin",      "np": ("#162a45","#2563eb","#f8fafc","#ec4899","#facc15"), "sp": ("#261c42","#4c1d95","#f8fafc","#ec4899","#facc15"), "sc": 1.00},
    965: {"n": "Varoom",       "np": ("#242834","#94a3b8","#facc15","#38bdf8","#1e293b"), "sp": ("#3a3014","#facc15","#f59e0b","#38bdf8","#1e293b"), "sc": 0.93},
}

REGIONAL_OVERRIDES_906_965: Dict[str, dict] = {
    "f-916-macho":      {"np": ("#222028","#1e293b","#f472b6","#facc15","#1e293b"), "sp": ("#3d2232","#f472b6","#fbcfe8","#facc15","#1e293b")},
    "f-916-hembra":     {"np": ("#36281c","#9a5b32","#f472b6","#facc15","#1e293b"), "sp": ("#3d2432","#f9a8d4","#f472b6","#facc15","#1e293b")},
    "f-925-cuatro":     {"np": ("#2a2c34","#f8fafc","#bae6fd","#f472b6","#1e293b"), "sp": ("#383024","#f8fafc","#fef08a","#f472b6","#1e293b")},
    "f-925-tres":       {"np": ("#2a2c34","#f8fafc","#bae6fd","#f472b6","#1e293b"), "sp": ("#383024","#f8fafc","#fef08a","#f472b6","#1e293b")},
    "f-931-verde":      {"np": ("#1c3820","#22c55e","#1e293b","#facc15","#f8fafc"), "sp": ("#1f3824","#4ade80","#1e293b","#f472b6","#f8fafc")},
    "f-931-azul":       {"np": ("#162f45","#38bdf8","#1e293b","#facc15","#f8fafc"), "sp": ("#163445","#7dd3fc","#1e293b","#f472b6","#f8fafc")},
    "f-931-amarillo":   {"np": ("#3a3114","#facc15","#1e293b","#f97316","#f8fafc"), "sp": ("#3a3218","#fef08a","#1e293b","#f472b6","#f8fafc")},
    "f-931-blanco":     {"np": ("#282a34","#f8fafc","#1e293b","#facc15","#38bdf8"), "sp": ("#2a2a36","#e2e8f0","#1e293b","#f472b6","#38bdf8")},
}


def build_body_906_965(dex: int, c1: str, c2: str, c3: str, eye: str) -> List[str]:
    S = "#0f172a"
    s: List[str] = []

    if dex == 906:  # Sprigatito: cute seated grass kitten + leaf face mask + fluffy leaf-ruff + curled leaf tail
        s += [
            f'<path d="M312,366 C392,366 418,286 376,252 C356,282 346,322 308,342 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="184,158 134,82 224,128" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="328,158 378,82 288,128" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="336" rx="64" ry="56" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="206" y="362" width="32" height="44" rx="14" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="274" y="362" width="32" height="44" rx="14" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="196,264 256,312 316,264 282,252 256,274 230,252" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="192" r="68" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M214,174 L256,204 L298,174 L276,222 L256,208 L236,222 Z" fill="{c2}"/>',
            f'<circle cx="224" cy="188" r="13" fill="{eye}"/><circle cx="288" cy="188" r="13" fill="{eye}"/>',
            f'<polygon points="248,208 264,208 256,218" fill="{c3}"/>',
        ]
    elif dex == 907:  # Floragato: agile bipedal swashbuckler cat + leafy shoulder poncho + dangling pink yo-yo flower!
        s += [
            f'<path d="M332,262 Q404,284 406,356" fill="none" stroke="{c2}" stroke-width="8" stroke-linecap="round"/>',
            f'<circle cx="406" cy="368" r="28" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="196,144 156,74 232,118" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="316,144 356,74 280,118" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M206,348 L192,414 M306,348 L320,414" stroke="{c1}" stroke-width="24" stroke-linecap="round"/>',
            f'<ellipse cx="256" cy="316" rx="64" ry="74" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="154,264 256,216 358,264 316,304 256,282 196,304" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="176" r="58" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="208,162 256,192 304,162 284,198 256,184 228,198" fill="{c2}"/>',
            f'<circle cx="230" cy="174" r="12" fill="{eye}"/><circle cx="282" cy="174" r="12" fill="{eye}"/>',
        ]
    elif dex == 908:  # Meowscarada: dramatic phantom-thief magician cat + flared sweeping cape + dark domino mask + floating flower-bomb
        s += [
            f'<polygon points="168,236 82,396 256,374 430,396 344,236" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="216,236 168,386 344,386 296,236" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<circle cx="408" cy="184" r="30" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="204,132 168,62 238,112" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="308,132 344,62 274,112" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="166" r="56" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="196,154 256,182 316,154 294,196 256,178 218,196" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="234,224 256,262 278,224" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="230" cy="168" r="10" fill="{eye}"/><circle cx="282" cy="168" r="10" fill="{eye}"/>',
        ]
    elif dex == 909:  # Fuecoco: chunky apple-shaped baby fire croc + cream skull face + twin yellow hair-sparks + boxy tooth
        s += [
            f'<path d="M236,116 Q216,66 252,88 Q278,62 282,116" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="326,336 404,356 336,386" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<rect x="176" y="362" width="44" height="44" rx="14" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="292" y="362" width="44" height="44" rx="14" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M168,204 C156,126 356,126 344,204 C368,284 352,374 256,374 C160,374 144,284 168,204 Z" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M188,208 C188,154 324,154 324,208 C324,256 286,256 256,244 C226,256 188,256 188,208 Z" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<rect x="234" y="294" width="44" height="34" rx="8" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<rect x="242" y="236" width="28" height="24" rx="4" fill="#fff" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="222" cy="204" r="11" fill="{eye}"/><circle cx="290" cy="204" r="11" fill="{eye}"/>',
        ]
    elif dex == 910:  # Crocalor: stout fire croc wearing a WIDE-BRIMMED flaming sombrero with glowing fireball egg on top!
        s += [
            f'<polygon points="338,326 426,356 348,386" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="316" rx="108" ry="84" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="326" rx="68" ry="54" fill="{c3}"/>',
            f'<rect x="176" y="372" width="46" height="38" rx="14" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="290" y="372" width="46" height="38" rx="14" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="208" r="64" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="148" rx="116" ry="28" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="108" r="38" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="226" cy="204" r="11" fill="{eye}"/><circle cx="286" cy="204" r="11" fill="{eye}"/>',
        ]
    elif dex == 911:  # Skeledirge: quadrupedal Day-of-the-Dead ghost-fire crocodile + elongated jaws + flame mane + tiny fire-bird on nose!
        s += [
            f'<path d="M168,204 Q88,158 98,256 M344,204 Q424,158 414,256" fill="none" stroke="{c3}" stroke-width="28" stroke-linecap="round"/>',
            f'<path d="M312,336 L446,316 L418,382 L316,386 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<rect x="136" y="346" width="48" height="62" rx="14" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="284" y="346" width="48" height="62" rx="14" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="236" cy="316" rx="112" ry="66" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M88,216 L246,162 L308,218 L246,262 L98,252 Z" fill="{c2}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="116,232 134,256 152,232 170,256 188,232" fill="#fff" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="116" cy="184" r="24" fill="{eye}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="88,184 68,192 92,198" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="226" cy="198" r="12" fill="{c1}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 912:  # Quaxly: neat plump sailor-duckling + slicked sky-blue pompadour cap + yellow beak & webbed feet
        s += [
            f'<polygon points="196,386 168,412 226,412" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="316,386 286,412 344,412" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="316" rx="76" ry="74" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="196" r="64" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M188,176 C192,98 318,86 354,148 C312,174 236,178 188,176 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="228,212 256,244 284,212" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<circle cx="226" cy="196" r="11" fill="{eye}"/><circle cx="286" cy="196" r="11" fill="{eye}"/>',
        ]
    elif dex == 913:  # Quaxwell: slim ballet-dancer duck + twin-swept royal-blue crest + poised dance wings & legs
        s += [
            f'<path d="M226,348 L194,418 M286,348 L334,404" stroke="{c2}" stroke-width="20" stroke-linecap="round"/>',
            f'<polygon points="194,264 96,216 122,296 206,296" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="318,264 416,216 390,296 306,296" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="306" rx="64" ry="82" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M188,162 Q232,74 348,118 L314,166 Q262,156 188,162 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="184" r="54" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="234,198 256,228 278,198" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="232" cy="180" r="10" fill="{eye}"/><circle cx="280" cy="180" r="10" fill="{eye}"/>',
        ]
    elif dex == 914:  # Quaquaval: flamboyant Samba carnival peacock-duck + MASSIVE fanned water/crimson/gold tail halo!
        s += [
            f'<path d="M256,296 L68,144 L112,306 L256,336 L400,306 L444,144 Z" fill="{eye}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="256,276 118,164 156,284" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="256,276 394,164 356,284" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<path d="M226,356 L186,422 M286,356 L346,412" stroke="{c1}" stroke-width="24" stroke-linecap="round"/>',
            f'<ellipse cx="256" cy="306" rx="70" ry="82" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M196,144 Q256,56 346,118 L296,162 Z" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="176" r="54" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="234,186 256,222 278,186" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="232" cy="172" r="11" fill="{c3}"/><circle cx="280" cy="172" r="11" fill="{c3}"/>',
        ]
    elif dex == 915:  # Lechonk: compact chubby charcoal piglet + floppy triangle ears + tear marks + round pink snout
        s += [
            f'<rect x="172" y="346" width="36" height="48" rx="12" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="304" y="346" width="36" height="48" rx="12" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="284" rx="124" ry="88" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="158,212 108,274 186,256" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="354,212 404,274 326,256" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="302" rx="46" ry="32" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="240" cy="302" r="7" fill="{S}"/><circle cx="272" cy="302" r="7" fill="{S}"/>',
            f'<polygon points="202,256 226,256 214,284" fill="{c3}"/><polygon points="286,256 310,256 298,284" fill="{c3}"/>',
            f'<circle cx="214" cy="252" r="10" fill="{eye}"/><circle cx="298" cy="252" r="10" fill="{eye}"/>',
        ]
    elif dex == 916:  # Oinkologne: stately regal truffle-boar + swept pompadour mane + tall stance + proud curled tail
        s += [
            f'<path d="M356,284 Q422,252 402,216 Q382,226 392,248" fill="none" stroke="{c2}" stroke-width="16" stroke-linecap="round"/>',
            f'<rect x="156" y="336" width="44" height="72" rx="14" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="306" y="336" width="44" height="72" rx="14" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="296" rx="122" ry="78" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M168,202 C188,118 324,118 344,202 L296,226 L216,226 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="264" rx="52" ry="34" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="238" cy="264" r="8" fill="{S}"/><circle cx="274" cy="264" r="8" fill="{S}"/>',
            f'<circle cx="204" cy="216" r="12" fill="{c3}"/><circle cx="308" cy="216" r="12" fill="{c3}"/>',
        ]
    elif dex == 917:  # Tarountula: tiny green spider hauling a MASSIVE crisscrossed white yarn cocoon sphere on its back!
        s += [
            f'<path d="M174,336 L112,374 M192,356 L142,402 M338,336 L400,374 M320,356 L370,402" stroke="{c3}" stroke-width="14" stroke-linecap="round"/>',
            f'<circle cx="256" cy="214" r="118" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M158,158 L354,270 M158,270 L354,158 M256,96 L256,332" stroke="{S}" stroke-width="7" opacity="0.45"/>',
            f'<ellipse cx="256" cy="348" rx="64" ry="44" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="230" cy="344" r="11" fill="{eye}"/><circle cx="282" cy="344" r="11" fill="{eye}"/>',
        ]
    elif dex == 918:  # Spidops: tall lanky tactical ninja-spider + 8 angular spider limbs + crimson-visored bug helmet
        s += [
            f'<path d="M196,264 L92,188 L74,264 M316,264 L420,188 L438,264" fill="none" stroke="{c2}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M196,316 L104,354 L118,414 M316,316 L408,354 L394,414" fill="none" stroke="{c2}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="306" rx="68" ry="84" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="316" r="28" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<polygon points="204,142 308,142 324,226 188,226" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<circle cx="226" cy="186" r="14" fill="{eye}"/><circle cx="286" cy="186" r="14" fill="{eye}"/>',
        ]
    elif dex == 919:  # Nymble: small crouched spring-loaded grasshopper + giant folded Z-shaped green jumping legs
        s += [
            f'<path d="M296,284 L388,162 L416,368 L342,356" fill="none" stroke="{c2}" stroke-width="24" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M204,204 L148,128 M236,196 L216,118" stroke="{c1}" stroke-width="12" stroke-linecap="round"/>',
            f'<ellipse cx="246" cy="296" rx="94" ry="62" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="176" cy="242" r="54" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="156" cy="234" rx="18" ry="24" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="156" cy="234" r="7" fill="{eye}"/>',
        ]
    elif dex == 920:  # Lokix: upright Kamen-Rider superhero locust + giant twin saw-blade axe-legs + V-antennae + red visor
        s += [
            f'<path d="M188,296 L94,196 L108,374 M324,296 L418,196 L404,374" fill="none" stroke="{c2}" stroke-width="24" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<polygon points="94,196 132,236 98,276" fill="{c3}" stroke="{S}" stroke-width="6"/><polygon points="418,196 380,236 414,276" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<path d="M226,136 L178,66 M286,136 L334,66" stroke="{c1}" stroke-width="14" stroke-linecap="round"/>',
            f'<polygon points="204,224 308,224 288,396 224,396" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="208,136 304,136 288,226 224,226" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="212,164 252,186 218,196" fill="{c3}"/><polygon points="300,164 260,186 294,196" fill="{c3}"/>',
        ]
    elif dex == 921:  # Pawmi: small quadrupedal orange hamster-mouse + big round ears + cream paws + glowing yellow cheeks
        s += [
            f'<circle cx="174" cy="176" r="38" fill="{c1}" stroke="{S}" stroke-width="9"/><circle cx="338" cy="176" r="38" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="174" cy="176" r="18" fill="{c2}"/><circle cx="338" cy="176" r="18" fill="{c2}"/>',
            f'<ellipse cx="256" cy="322" rx="92" ry="62" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="204" cy="368" rx="28" ry="18" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="308" cy="368" rx="28" ry="18" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="226" r="68" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="206" cy="242" r="16" fill="{c3}" stroke="{S}" stroke-width="4"/><circle cx="306" cy="242" r="16" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="230" cy="218" r="11" fill="{eye}"/><circle cx="282" cy="218" r="11" fill="{eye}"/>',
        ]
    elif dex == 922:  # Pawmo: upright bipedal standing marmot + spiked tuft + cream shock-paws raised in front
        s += [
            f'<circle cx="176" cy="148" r="34" fill="{c1}" stroke="{S}" stroke-width="9"/><circle cx="336" cy="148" r="34" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="234,132 256,82 278,132" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="316" rx="76" ry="86" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="326" rx="44" ry="52" fill="{c2}"/>',
            f'<circle cx="182" cy="284" r="28" fill="{c2}" stroke="{S}" stroke-width="8"/><circle cx="330" cy="284" r="28" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="192" r="62" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="212" cy="206" r="15" fill="{c3}"/><circle cx="300" cy="206" r="15" fill="{c3}"/>',
            f'<circle cx="232" cy="186" r="10" fill="{eye}"/><circle cx="280" cy="186" r="10" fill="{eye}"/>',
        ]
    elif dex == 923:  # Pawmot: wild-haired electric fighting marmot + giant shaggy hair crest + oversized defibrillator palms!
        s += [
            f'<polygon points="184,146 196,68 242,116 266,62 294,116 334,74 328,146" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="316" rx="88" ry="86" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="128" cy="264" r="44" fill="{c2}" stroke="{S}" stroke-width="9"/><circle cx="128" cy="264" r="20" fill="{c3}"/>',
            f'<circle cx="384" cy="264" r="44" fill="{c2}" stroke="{S}" stroke-width="9"/><circle cx="384" cy="264" r="20" fill="{c3}"/>',
            f'<circle cx="256" cy="188" r="66" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="206" cy="204" r="17" fill="{c3}" stroke="{S}" stroke-width="4"/><circle cx="306" cy="204" r="17" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="230" cy="182" r="11" fill="{eye}"/><circle cx="282" cy="182" r="11" fill="{eye}"/>',
        ]
    elif dex == 924:  # Tandemaus: pair of TWO minimalist snow-white mice standing side-by-side with pastel outfits
        s += [
            f'<circle cx="126" cy="176" r="26" fill="{c1}" stroke="{S}" stroke-width="8"/><circle cx="216" cy="176" r="26" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="296" cy="176" r="26" fill="{c1}" stroke="{S}" stroke-width="8"/><circle cx="386" cy="176" r="26" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="171" cy="322" rx="52" ry="66" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="341" cy="322" rx="52" ry="66" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="294" y="336" width="94" height="44" rx="18" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="171" cy="224" r="56" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="341" cy="224" r="56" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="152" cy="218" r="8" fill="{eye}"/><circle cx="190" cy="218" r="8" fill="{eye}"/>',
            f'<circle cx="322" cy="218" r="8" fill="{eye}"/><circle cx="360" cy="218" r="8" fill="{eye}"/>',
        ]
    elif dex == 925:  # Maushold: cozy family of FOUR mice (two taller parents flanking two tiny baby mice in front!)
        s += [
            f'<circle cx="104" cy="164" r="24" fill="{c1}" stroke="{S}" stroke-width="7"/><circle cx="184" cy="164" r="24" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="328" cy="164" r="24" fill="{c1}" stroke="{S}" stroke-width="7"/><circle cx="408" cy="164" r="24" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="144" cy="306" rx="50" ry="72" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="368" cy="306" rx="50" ry="72" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="144" cy="206" r="52" fill="{c1}" stroke="{S}" stroke-width="9"/><circle cx="368" cy="206" r="52" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="222" cy="336" r="42" fill="{c1}" stroke="{S}" stroke-width="9"/><circle cx="290" cy="336" r="42" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="128" cy="202" r="7" fill="{eye}"/><circle cx="160" cy="202" r="7" fill="{eye}"/>',
            f'<circle cx="352" cy="202" r="7" fill="{eye}"/><circle cx="384" cy="202" r="7" fill="{eye}"/>',
            f'<circle cx="212" cy="332" r="6" fill="{eye}"/><circle cx="232" cy="332" r="6" fill="{eye}"/>',
            f'<circle cx="280" cy="332" r="6" fill="{eye}"/><circle cx="300" cy="332" r="6" fill="{eye}"/>',
        ]
    elif dex == 926:  # Fidough: cute plump dough-puppy + twin round swirl-bun ears + rosy cheeks + stubby paws
        s += [
            f'<circle cx="152" cy="192" r="44" fill="{c2}" stroke="{S}" stroke-width="9"/><circle cx="360" cy="192" r="44" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="184" y="352" width="38" height="44" rx="14" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="290" y="352" width="38" height="44" rx="14" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="316" rx="88" ry="66" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="208" r="68" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="204" cy="222" r="14" fill="{c3}"/><circle cx="308" cy="222" r="14" fill="{c3}"/>',
            f'<circle cx="228" cy="202" r="11" fill="{eye}"/><circle cx="284" cy="202" r="11" fill="{eye}"/>',
        ]
    elif dex == 927:  # Dachsbun: long horizontal golden-baked croissant dachshund + braided pastry ring collar & pretzel tail
        s += [
            f'<path d="M356,284 Q426,256 416,204 Q388,214 388,246" fill="none" stroke="{c1}" stroke-width="22" stroke-linecap="round"/>',
            f'<rect x="156" y="344" width="38" height="58" rx="14" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="318" y="344" width="38" height="58" rx="14" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="148" y="256" width="222" height="106" rx="48" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="188" cy="274" rx="44" ry="64" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="116" cy="186" r="36" fill="{c1}" stroke="{S}" stroke-width="9"/><circle cx="244" cy="186" r="36" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="180" cy="204" r="58" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="158" cy="198" r="10" fill="{eye}"/><circle cx="202" cy="198" r="10" fill="{eye}"/>',
        ]
    elif dex == 928:  # Smoliv: tiny shy oval olive fruit + golden oil-fruit crown nestled between two leaf sprouts
        s += [
            f'<polygon points="244,162 184,108 228,176" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="268,162 328,108 284,176" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="136" r="28" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="284" rx="88" ry="104" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="228" cy="272" r="11" fill="{eye}"/><circle cx="284" cy="272" r="11" fill="{eye}"/>',
            f'<path d="M244,302 Q256,292 268,302" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
        ]
    elif dex == 929:  # Dolliv: graceful olive-girl + flared leafy bell skirt + twin round olive pigtails + golden crown
        s += [
            f'<polygon points="256,232 146,396 366,396" fill="{c2}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="256,246 196,384 316,384" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="176" cy="176" r="38" fill="{c2}" stroke="{S}" stroke-width="9"/><circle cx="336" cy="176" r="38" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="128" r="24" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="192" r="54" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="234" cy="190" r="10" fill="{eye}"/><circle cx="278" cy="190" r="10" fill="{eye}"/>',
        ]
    elif dex == 930:  # Arboliva: towering Mediterranean olive-tree mother + wide wreath-canopy studded with glossy black olives!
        s += [
            f'<circle cx="144" cy="226" r="76" fill="{c2}" stroke="{S}" stroke-width="9"/><circle cx="368" cy="226" r="76" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="156" r="82" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="136" cy="216" r="20" fill="{c3}" stroke="{S}" stroke-width="5"/><circle cx="376" cy="216" r="20" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="206" cy="134" r="18" fill="{c3}" stroke="{S}" stroke-width="5"/><circle cx="306" cy="134" r="18" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<polygon points="256,226 176,406 336,406" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="222" r="48" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="236" cy="218" r="10" fill="{eye}"/><circle cx="276" cy="218" r="10" fill="{eye}"/>',
        ]
    elif dex == 931:  # Squawkabilly: greaser parrot with slick jet-black pompadour hair + bright plumage
        s += [
            f'<path d="M188,156 Q256,64 346,136 L296,172 Z" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="316" rx="84" ry="86" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="192" r="62" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="236,204 256,236 276,204" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="228" cy="186" r="11" fill="{eye}"/><circle cx="284" cy="186" r="11" fill="{eye}"/>',
        ]
    elif dex == 932:  # Nacli: cute mushroom-shaped white salt cube + brown rocky dome cap + single orange slit eye
        s += [
            f'<rect x="176" y="226" width="160" height="146" rx="26" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M156,232 C156,128 356,128 356,232 Z" fill="{c3}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="218" y="278" width="76" height="24" rx="10" fill="{eye}" stroke="{S}" stroke-width="6"/>',
        ]
    elif dex == 933:  # Naclstack: heavy four-legged blocky salt-table quadruped + protruding cubic snout
        s += [
            f'<rect x="116" y="316" width="48" height="86" rx="10" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="348" y="316" width="48" height="86" rx="10" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="112" y="182" width="288" height="148" rx="16" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="136" y="142" width="240" height="58" rx="12" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="196" y="224" width="120" height="74" rx="12" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="216" y="246" width="24" height="20" fill="{eye}"/><rect x="272" y="246" width="24" height="20" fill="{eye}"/>',
        ]
    elif dex == 934:  # Garganacl: colossal Mayan stepped-pyramid salt golem + gigantic hanging cubic white fists
        s += [
            f'<rect x="64" y="218" width="74" height="148" rx="14" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="374" y="218" width="74" height="148" rx="14" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="164" y="336" width="66" height="72" rx="10" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="282" y="336" width="66" height="72" rx="10" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="132" y="168" width="248" height="176" rx="16" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="164" y="114" width="184" height="68" rx="12" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="212" y="74" width="88" height="48" rx="10" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="214" y="212" width="26" height="22" fill="{eye}"/><rect x="272" y="212" width="26" height="22" fill="{eye}"/>',
        ]
    elif dex == 935:  # Charcadet: plucky small ember squire + oversized crimson helmet + upright flame plume
        s += [
            f'<path d="M236,142 Q256,56 292,102 L274,154 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<rect x="206" y="348" width="32" height="54" rx="12" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="274" y="348" width="32" height="54" rx="12" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="306" rx="56" ry="64" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="196" r="66" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="208" y="182" width="96" height="32" rx="12" fill="{S}"/>',
            f'<circle cx="234" cy="198" r="11" fill="{eye}"/><circle cx="278" cy="198" r="11" fill="{eye}"/>',
        ]
    elif dex == 936:  # Armarouge: heroic crimson-and-gold megabuster paladin + giant round golden shoulder cannons
        s += [
            f'<circle cx="118" cy="256" r="56" fill="{c2}" stroke="{S}" stroke-width="10"/><circle cx="118" cy="256" r="24" fill="{c3}"/>',
            f'<circle cx="394" cy="256" r="56" fill="{c2}" stroke="{S}" stroke-width="10"/><circle cx="394" cy="256" r="24" fill="{c3}"/>',
            f'<polygon points="184,226 328,226 306,402 206,402" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="212,248 256,316 300,248" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="228,128 256,64 284,128" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="176" r="56" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="208" y="162" width="96" height="30" rx="10" fill="{S}"/>',
            f'<circle cx="234" cy="177" r="10" fill="{eye}"/><circle cx="278" cy="177" r="10" fill="{eye}"/>',
        ]
    elif dex == 937:  # Ceruledge: sleek dark-indigo phantom-blade knight + twin massive blazing magenta SWORD ARMS!
        s += [
            f'<polygon points="196,264 56,176 92,316 204,316" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="316,264 456,176 420,316 308,316" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="148,244 82,208 112,286" fill="{c3}"/><polygon points="364,244 430,208 400,286" fill="{c3}"/>',
            f'<polygon points="216,226 296,226 280,404 232,404" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<path d="M224,138 Q256,52 332,94 L286,154 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="208,144 304,144 286,224 226,224" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="218,174 248,188 222,196" fill="{eye}"/><polygon points="294,174 264,188 290,196" fill="{eye}"/>',
        ]
    elif dex == 938:  # Tadbulb: cute floating yellow lightbulb-tadpole + wriggling dark wire tail + antenna nubs
        s += [
            f'<path d="M256,316 Q216,356 268,382 Q302,398 256,422" fill="none" stroke="{c3}" stroke-width="24" stroke-linecap="round"/>',
            f'<circle cx="212" cy="144" r="18" fill="{c1}" stroke="{S}" stroke-width="7"/><circle cx="300" cy="144" r="18" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="236" r="96" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M168,266 Q256,326 344,266 A96,96 0 0,1 168,266 Z" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="222" cy="216" r="13" fill="{eye}" stroke="{S}" stroke-width="4"/><circle cx="290" cy="216" r="13" fill="{eye}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 939:  # Bellibolt: huge bouncy lime-green frog + GIANT fake white side-eye bumps + dynamo belly coil
        s += [
            f'<circle cx="128" cy="182" r="52" fill="{c3}" stroke="{S}" stroke-width="10"/><circle cx="384" cy="182" r="52" fill="{c3}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="128" cy="182" r="24" fill="{c2}"/><circle cx="384" cy="182" r="24" fill="{c2}"/>',
            f'<ellipse cx="256" cy="286" rx="134" ry="112" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="316" r="56" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="234" cy="222" r="8" fill="{eye}"/><circle cx="278" cy="222" r="8" fill="{eye}"/>',
            f'<path d="M226,248 Q256,268 286,248" fill="none" stroke="{S}" stroke-width="7" stroke-linecap="round"/>',
        ]
    elif dex == 940:  # Wattrel: compact perched coastal storm-petrel + yellow wing stripes + sharp orange beak
        s += [
            f'<polygon points="174,264 114,328 196,342" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="338,264 398,328 316,342" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M138,312 L188,294 M374,312 L324,294" stroke="{c2}" stroke-width="14" stroke-linecap="round"/>',
            f'<ellipse cx="256" cy="306" rx="76" ry="78" fill="{c3}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="186" r="58" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="236,196 256,232 276,196" fill="{eye}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<circle cx="232" cy="180" r="10" fill="{c2}"/><circle cx="280" cy="180" r="10" fill="{c2}"/>',
        ]
    elif dex == 941:  # Kilowattrel: giant W-winged storm frigatebird + inflated yellow throat pouch + lightning wing edges
        s += [
            f'<polygon points="204,242 54,118 88,284 188,296" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="308,242 458,118 424,284 324,296" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<path d="M74,148 L156,232 M438,148 L356,232" stroke="{c2}" stroke-width="14" stroke-linecap="round"/>',
            f'<ellipse cx="256" cy="306" rx="82" ry="74" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="176" r="54" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="232,186 256,242 280,186" fill="{eye}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<circle cx="232" cy="168" r="10" fill="{c3}"/><circle cx="280" cy="168" r="10" fill="{c3}"/>',
        ]
    elif dex == 942:  # Maschiff: stocky grumpy pug-mastiff puppy + oversized dark jowly snout + twin upward underbite fangs
        s += [
            f'<rect x="176" y="346" width="42" height="54" rx="14" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="294" y="346" width="42" height="54" rx="14" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="316" rx="88" ry="64" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="184,162 128,224 188,216" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="328,162 384,224 324,216" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="196" r="68" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="196" y="196" width="120" height="58" rx="22" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="212,248 224,214 236,248" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<polygon points="276,248 288,214 300,248" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="226" cy="176" r="10" fill="{eye}"/><circle cx="286" cy="176" r="10" fill="{eye}"/>',
        ]
    elif dex == 943:  # Mabosstiff: imposing mafia-boss mastiff hound + massive white beard-mane + fierce crimson eyes
        s += [
            f'<rect x="148" y="344" width="52" height="66" rx="16" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="312" y="344" width="52" height="66" rx="16" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="306" rx="116" ry="76" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="158,218 256,374 354,218" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<rect x="184" y="128" width="144" height="106" rx="34" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M196,158 L244,174 M316,158 L268,174" stroke="{c3}" stroke-width="14" stroke-linecap="round"/>',
            f'<circle cx="224" cy="186" r="12" fill="{eye}"/><circle cx="288" cy="186" r="12" fill="{eye}"/>',
        ]
    elif dex == 944:  # Shroodle: tiny sneaky toxic shrew-mouse + giant round ears + dripping neon-purple/green nose!
        s += [
            f'<circle cx="152" cy="176" r="46" fill="{c1}" stroke="{S}" stroke-width="9"/><circle cx="360" cy="176" r="46" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="152" cy="176" r="22" fill="{c2}"/><circle cx="360" cy="176" r="22" fill="{c2}"/>',
            f'<ellipse cx="256" cy="306" rx="92" ry="76" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="224" r="66" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="222" cy="212" r="16" fill="{eye}" stroke="{S}" stroke-width="5"/><circle cx="290" cy="212" r="16" fill="{eye}" stroke="{S}" stroke-width="5"/>',
            f'<polygon points="236,244 256,294 276,244" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
        ]
    elif dex == 945:  # Grafaiai: graffiti-artist aye-aye lemur + huge bat ears + neon-green hood + paint-dipped long finger!
        s += [
            f'<path d="M324,336 C408,354 434,274 378,242" fill="none" stroke="{c1}" stroke-width="18" stroke-linecap="round"/>',
            f'<polygon points="184,162 96,104 166,214" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="328,162 416,104 346,214" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="322" rx="74" ry="74" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M188,284 Q256,242 324,284 L306,336 L206,336 Z" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="192" r="64" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="224" cy="188" r="22" fill="{eye}" stroke="{S}" stroke-width="6"/><circle cx="288" cy="188" r="22" fill="{eye}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="224" cy="188" r="8" fill="{S}"/><circle cx="288" cy="188" r="8" fill="{S}"/>',
            f'<path d="M186,326 L104,264" stroke="{c1}" stroke-width="16" stroke-linecap="round"/>',
            f'<circle cx="96" cy="256" r="18" fill="{c3}" stroke="{S}" stroke-width="6"/>',
        ]
    elif dex == 946:  # Bramblin: compact spiky open twig-ball tumbleweed + peeking golden ghost eyes
        s += [
            f'<circle cx="256" cy="264" r="102" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M168,204 L344,324 M168,324 L344,204 M256,154 L256,374 M146,264 L366,264" stroke="{c2}" stroke-width="14" stroke-linecap="round"/>',
            f'<circle cx="256" cy="264" r="56" fill="{S}"/>',
            f'<circle cx="232" cy="258" r="13" fill="{c3}"/><circle cx="280" cy="258" r="13" fill="{c3}"/>',
        ]
    elif dex == 947:  # Brambleghast: massive thorny haunted tumbleweed vortex + radiating vine spikes + crimson-rimmed eyes
        s += [
            f'<polygon points="256,64 282,146 376,96 346,184 446,226 364,284 426,376 326,356 256,422 186,356 86,376 148,284 66,226 166,184 136,96 230,146" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="256" r="86" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="256" r="58" fill="{S}"/>',
            f'<circle cx="228" cy="248" r="16" fill="{eye}"/><circle cx="284" cy="248" r="16" fill="{eye}"/>',
            f'<circle cx="228" cy="248" r="8" fill="{c3}"/><circle cx="284" cy="248" r="8" fill="{c3}"/>',
        ]
    elif dex == 948:  # Toedscool: goofy sprinting mushroom + TWO hilariously long striding noodle legs!
        s += [
            f'<path d="M224,256 L176,348 L112,396 M288,256 L336,348 L400,396" fill="none" stroke="{c1}" stroke-width="24" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M162,216 C162,118 350,118 350,216 C350,256 162,256 162,216 Z" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M174,232 Q256,268 338,232" fill="none" stroke="{c2}" stroke-width="14" stroke-linecap="round"/>',
            f'<circle cx="224" cy="212" r="14" fill="{c3}" stroke="{S}" stroke-width="5"/><circle cx="288" cy="212" r="14" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="224" cy="212" r="6" fill="{eye}"/><circle cx="288" cy="212" r="6" fill="{eye}"/>',
        ]
    elif dex == 949:  # Toedscruel: tall ominous umbrella wood-ear mushroom + pink gill crests + dense curtain of tentacles
        s += [
            f'<path d="M148,264 Q124,344 148,412 M194,274 Q182,356 196,418 M236,278 L236,422 M276,278 L276,422 M318,274 Q330,356 316,418 M364,264 Q388,344 364,412" fill="none" stroke="{c1}" stroke-width="18" stroke-linecap="round"/>',
            f'<path d="M96,246 C96,104 416,104 416,246 C416,282 96,282 96,246 Z" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="188" cy="182" rx="34" ry="24" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="324" cy="182" rx="34" ry="24" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="226" cy="236" r="12" fill="{c3}"/><circle cx="286" cy="236" r="12" fill="{c3}"/>',
        ]
    elif dex == 950:  # Klawf: wide-eyed giant rock cliff crab + huge pincers + protruding eyes
        s += [
            f'<circle cx="116" cy="242" r="48" fill="{c1}" stroke="{S}" stroke-width="9"/><circle cx="396" cy="242" r="48" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="284" rx="116" ry="86" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="216" cy="216" r="20" fill="#fff" stroke="{S}" stroke-width="6"/><circle cx="296" cy="216" r="20" fill="#fff" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="216" cy="216" r="8" fill="{eye}"/><circle cx="296" cy="216" r="8" fill="{eye}"/>',
        ]
    elif dex == 951:  # Capsakid: cute single-headed baby green chili-lizard + leafy calyx hair-stem + yellow buck-teeth
        s += [
            f'<path d="M256,138 Q242,84 276,78" fill="none" stroke="{c2}" stroke-width="16" stroke-linecap="round"/>',
            f'<polygon points="186,158 256,128 326,158 286,184 226,184" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<rect x="196" y="346" width="38" height="52" rx="14" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="278" y="346" width="38" height="52" rx="14" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="316" rx="74" ry="66" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="208" r="66" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="234" y="242" width="18" height="22" rx="4" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<rect x="260" y="242" width="18" height="22" rx="4" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="228" cy="198" r="11" fill="{eye}"/><circle cx="284" cy="198" r="11" fill="{eye}"/>',
        ]
    elif dex == 952:  # Scovillain: wild TWO-HEADED red-and-green habanero pepper monster + curved twin necks + leafy collar
        s += [
            f'<path d="M226,284 Q168,242 168,186 M286,284 Q344,242 344,186" fill="none" stroke="{c2}" stroke-width="34" stroke-linecap="round"/>',
            f'<rect x="184" y="352" width="44" height="58" rx="14" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="284" y="352" width="44" height="58" rx="14" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="316" rx="84" ry="72" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="104,174 176,132 222,184 166,226" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="408,174 336,132 290,184 346,226" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<circle cx="164" cy="176" r="12" fill="{c3}"/><circle cx="348" cy="176" r="12" fill="{c3}"/>',
        ]
    elif dex == 953:  # Rellor: tiny upside-down brown dung beetle pushing a HUGE textured mud-ball!
        s += [
            f'<circle cx="288" cy="276" r="114" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="236" r="24" fill="{c2}" opacity="0.55"/><circle cx="332" cy="306" r="30" fill="{c2}" opacity="0.55"/>',
            f'<path d="M168,284 L196,246 M168,326 L204,316" stroke="{S}" stroke-width="12" stroke-linecap="round"/>',
            f'<ellipse cx="144" cy="316" rx="52" ry="62" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="144" cy="356" r="28" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="132" cy="358" r="7" fill="{eye}"/><circle cx="156" cy="358" r="7" fill="{eye}"/>',
        ]
    elif dex == 954:  # Rabsca: golden Egyptian scarab beetle levitating a radiant violet/cyan cosmic crystal sphere!
        s += [
            f'<circle cx="256" cy="186" r="108" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="186" r="72" fill="{c3}" opacity="0.65"/>',
            f'<path d="M226,186 Q256,144 286,186 Q256,228 226,186 Z" fill="{eye}" stroke="{S}" stroke-width="6"/>',
            f'<polygon points="154,322 104,284 136,368" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="358,322 408,284 376,368" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="356" rx="92" ry="48" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="228" cy="352" r="10" fill="{c3}"/><circle cx="284" cy="352" r="10" fill="{c3}"/>',
        ]
    elif dex == 955:  # Flittle: tiny hovering ruffle-bell yellow chick + flared wavy pink frill skirt
        s += [
            f'<path d="M138,296 Q178,356 218,306 Q256,356 294,306 Q334,356 374,296 L336,236 L176,236 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M168,264 C168,144 344,144 344,264 C344,304 168,304 168,264 Z" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="228" cy="222" r="12" fill="{eye}"/><circle cx="284" cy="222" r="12" fill="{eye}"/>',
            f'<polygon points="246,242 256,258 266,242" fill="{c3}"/>',
        ]
    elif dex == 956:  # Espathra: tall dramatic Cleopatra-bob psychic ostrich + stepped bob feathers + flared bustle + long legs
        s += [
            f'<path d="M226,336 L196,422 M286,336 L316,422" stroke="{c2}" stroke-width="18" stroke-linecap="round"/>',
            f'<polygon points="154,284 74,236 96,356 196,346" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="358,284 438,236 416,356 316,346" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="306" rx="88" ry="64" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="234" y="176" width="44" height="96" rx="18" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M168,184 C168,78 344,78 344,184 L318,208 L194,208 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<rect x="196" y="136" width="120" height="48" rx="20" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="230" cy="158" r="11" fill="{c3}"/><circle cx="282" cy="158" r="11" fill="{c3}"/>',
        ]
    elif dex == 957:  # Tinkatink: tiny baby pink fairy holding up a small riveted metal scrap-rattle!
        s += [
            f'<line x1="286" y1="276" x2="366" y2="196" stroke="{c2}" stroke-width="16" stroke-linecap="round"/>',
            f'<rect x="332" y="138" width="76" height="68" rx="14" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="222" cy="326" rx="54" ry="58" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="222" cy="226" r="56" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="204,174 222,134 242,174" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="202" cy="224" r="10" fill="{eye}"/><circle cx="242" cy="224" r="10" fill="{eye}"/>',
        ]
    elif dex == 958:  # Tinkatuff: plucky teen pink fairy hoisting a solid forged iron sledgehammer diagonally over shoulder
        s += [
            f'<line x1="204" y1="316" x2="368" y2="152" stroke="{c3}" stroke-width="18" stroke-linecap="round"/>',
            f'<polygon points="316,96 426,118 408,214 298,192" fill="{c2}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<path d="M168,204 Q112,236 122,312 M268,204 Q298,242 290,296" fill="none" stroke="{c1}" stroke-width="26" stroke-linecap="round"/>',
            f'<ellipse cx="218" cy="326" rx="64" ry="68" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="218" cy="212" r="58" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="196" cy="210" r="11" fill="{eye}"/><circle cx="240" cy="210" r="11" fill="{eye}"/>',
        ]
    elif dex == 959:  # Tinkaton: mischievous twin-tail pink gremlin wielding a COLOSSAL bolted Corviknight-steel WARHAMMER!
        s += [
            f'<line x1="184" y1="316" x2="346" y2="162" stroke="{c3}" stroke-width="24" stroke-linecap="round"/>',
            f'<rect x="248" y="66" width="206" height="148" rx="22" fill="{c2}" stroke="{S}" stroke-width="11"/>',
            f'<polygon points="454,112 472,140 454,168" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="282" cy="102" r="10" fill="{c3}"/><circle cx="418" cy="102" r="10" fill="{c3}"/>',
            f'<circle cx="282" cy="178" r="10" fill="{c3}"/><circle cx="418" cy="178" r="10" fill="{c3}"/>',
            f'<path d="M138,226 Q64,256 76,356" fill="none" stroke="{c1}" stroke-width="32" stroke-linecap="round"/>',
            f'<ellipse cx="176" cy="336" rx="64" ry="66" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="176" cy="236" r="56" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="154" cy="232" r="10" fill="{eye}"/><circle cx="198" cy="232" r="10" fill="{eye}"/>',
        ]
    elif dex == 960:  # Wiglett: single long sinuous S-curved snow-white garden eel rising from a rocky burrow
        s += [
            f'<ellipse cx="256" cy="382" rx="116" ry="38" fill="{c3}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M256,374 C216,304 296,246 256,136" fill="none" stroke="{S}" stroke-width="78" stroke-linecap="round"/>',
            f'<path d="M256,374 C216,304 296,246 256,136" fill="none" stroke="{c1}" stroke-width="58" stroke-linecap="round"/>',
            f'<ellipse cx="256" cy="174" rx="26" ry="18" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="238" cy="144" r="8" fill="{eye}"/><circle cx="274" cy="144" r="8" fill="{eye}"/>',
        ]
    elif dex == 961:  # Wugtrio: THREE wriggling bright-red garden eels fanning out from a shared sandy white rock mound!
        s += [
            f'<ellipse cx="256" cy="382" rx="146" ry="42" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M188,366 C144,304 114,254 128,176" fill="none" stroke="{S}" stroke-width="64" stroke-linecap="round"/>',
            f'<path d="M188,366 C144,304 114,254 128,176" fill="none" stroke="{c1}" stroke-width="46" stroke-linecap="round"/>',
            f'<path d="M324,366 C368,304 398,254 384,176" fill="none" stroke="{S}" stroke-width="64" stroke-linecap="round"/>',
            f'<path d="M324,366 C368,304 398,254 384,176" fill="none" stroke="{c1}" stroke-width="46" stroke-linecap="round"/>',
            f'<path d="M256,366 L256,126" fill="none" stroke="{S}" stroke-width="68" stroke-linecap="round"/>',
            f'<path d="M256,366 L256,126" fill="none" stroke="{c1}" stroke-width="50" stroke-linecap="round"/>',
            f'<ellipse cx="128" cy="186" rx="18" ry="12" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="256" cy="138" rx="20" ry="14" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="384" cy="186" rx="18" ry="12" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="242" cy="114" r="7" fill="{eye}"/><circle cx="270" cy="114" r="7" fill="{eye}"/>',
        ]
    elif dex == 962:  # Bombirdier: white stork + giant dark apron pouch carrying boulders
        s += [
            f'<polygon points="168,256 64,146 104,316 196,296" fill="{c2}" stroke="{S}" stroke-width="9"/><polygon points="344,256 448,146 408,316 316,296" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="306" rx="88" ry="88" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="176" r="56" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="236,188 256,238 276,188" fill="{c3}" stroke="{S}" stroke-width="6"/>',
        ]
    elif dex == 963:  # Finizen: playful leaping ocean dolphin + curved dorsal fin + pink water-ring halo around tail!
        s += [
            f'<polygon points="228,196 266,128 296,198" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="348,296 436,246 416,306 436,356" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="364" cy="296" rx="22" ry="48" fill="none" stroke="{c3}" stroke-width="14"/>',
            f'<path d="M84,264 C112,188 296,176 356,284 C308,344 134,344 84,264 Z" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<path d="M108,284 Q224,332 332,296 Q236,274 108,284 Z" fill="{c2}"/>',
            f'<circle cx="154" cy="242" r="12" fill="{eye}"/>',
        ]
    elif dex == 964:  # Palafin: buff Hero-Form superhero dolphin + muscular fists + fin-cape + glowing pink heart chest emblem!
        s += [
            f'<polygon points="168,216 86,386 256,362 426,386 344,216" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<circle cx="114" cy="274" r="44" fill="{c1}" stroke="{S}" stroke-width="10"/><circle cx="398" cy="274" r="44" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="168,216 344,216 312,386 200,386" fill="{c2}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<path d="M256,322 L218,282 A20,20 0 0,1 256,266 A20,20 0 0,1 294,282 Z" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="228,128 256,74 284,128" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="172" r="56" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="212,158 248,176 218,184" fill="{eye}"/><polygon points="300,158 264,176 294,184" fill="{eye}"/>',
        ]
    elif dex == 965:  # Varoom: single-cylinder metallic engine monster + glowing yellow eye + exhaust pipe
        s += [
            f'<rect x="148" y="186" width="216" height="176" rx="34" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="274" r="46" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="274" r="18" fill="{c3}"/>',
        ]

    return [x for x in s if x]
