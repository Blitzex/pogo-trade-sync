"""Bespoke stylized-geometric SVG creature specs for Galar & Hisui #858-#905 + Indeedee/Zacian/Zamazenta/Urshifu/Basculegion/Enamorus."""
from __future__ import annotations
from typing import Dict, List

SPECIES_BATCH_858_905: Dict[int, dict] = {
    858: {"n": "Hatterene",   "np": ("#35223d","#bae6fd","#f472b6","#f8fafc","#1e293b"), "sp": ("#3d2438","#f8fafc","#f9a8d4","#e0f2fe","#1e293b"), "sc": 1.00},
    859: {"n": "Impidimp",    "np": ("#3d2034","#ec4899","#a855f7","#facc15","#1e293b"), "sp": ("#163245","#38bdf8","#c084fc","#facc15","#1e293b"), "sc": 0.91},
    860: {"n": "Morgrem",     "np": ("#381e34","#ec4899","#22c55e","#1e293b","#facc15"), "sp": ("#163045","#38bdf8","#4ade80","#1e293b","#facc15"), "sc": 0.95},
    861: {"n": "Grimmsnarl",  "np": ("#1c3824","#1e293b","#22c55e","#ec4899","#facc15"), "sp": ("#242c38","#f8fafc","#22c55e","#ec4899","#facc15"), "sc": 1.00},
    862: {"n": "Obstagoon",   "np": ("#22242c","#1e293b","#f8fafc","#dc2626","#f43f5e"), "sp": ("#3d1c28","#38bdf8","#dc2626","#f8fafc","#22c55e"), "sc": 1.00},
    863: {"n": "Perrserker",  "np": ("#282830","#94a3b8","#64748b","#facc15","#1e293b"), "sp": ("#3a3016","#eab308","#a16207","#facc15","#1e293b"), "sc": 0.98},
    864: {"n": "Cursola",     "np": ("#242636","#f8fafc","#cbd5e1","#a855f7","#1e293b"), "sp": ("#3d2236","#f8fafc","#f9a8d4","#ec4899","#1e293b"), "sc": 0.98},
    865: {"n": "Sirfetch’d",  "np": ("#223820","#f8fafc","#22c55e","#facc15","#1e293b"), "sp": ("#3a3114","#fef08a","#22c55e","#f59e0b","#1e293b"), "sc": 1.00},
    866: {"n": "Mr. Rime",    "np": ("#182845","#1e3a8a","#f8fafc","#facc15","#ef4444"), "sp": ("#262436","#475569","#f8fafc","#facc15","#ef4444"), "sc": 0.98},
    867: {"n": "Runerigus",   "np": ("#282236","#64748b","#dc2626","#7e22ce","#facc15"), "sp": ("#282236","#94a3b8","#38bdf8","#a855f7","#facc15"), "sc": 1.00},
    868: {"n": "Milcery",     "np": ("#333028","#f8fafc","#fef3c7","#f472b6","#1e293b"), "sp": ("#262830","#cbd5e1","#94a3b8","#1e293b","#f8fafc"), "sc": 0.90},
    869: {"n": "Alcremie",    "np": ("#3d2432","#fef9c3","#fbcfe8","#ef4444","#ec4899"), "sp": ("#24262e","#475569","#94a3b8","#ef4444","#f8fafc"), "sc": 0.96},
    870: {"n": "Falinks",     "np": ("#3a2c14","#facc15","#dc2626","#f8fafc","#38bdf8"), "sp": ("#332418","#9a5b32","#facc15","#f8fafc","#38bdf8"), "sc": 0.98},
    871: {"n": "Pincurchin",  "np": ("#1e2029","#1e293b","#facc15","#f97316","#f8fafc"), "sp": ("#262228","#334155","#f97316","#facc15","#f8fafc"), "sc": 0.92},
    872: {"n": "Snom",        "np": ("#162f45","#f8fafc","#bae6fd","#e0f2fe","#1e293b"), "sp": ("#1c3824","#f8fafc","#bbf7d0","#86efac","#1e293b"), "sc": 0.89},
    873: {"n": "Frosmoth",    "np": ("#162f45","#e0f2fe","#bae6fd","#38bdf8","#1e293b"), "sp": ("#1c3828","#dcfce7","#86efac","#22c55e","#1e293b"), "sc": 0.99},
    874: {"n": "Stonjourner", "np": ("#28282c","#78716c","#a8a29e","#f8fafc","#1e293b"), "sp": ("#242428","#57534e","#d6d3d1","#f8fafc","#1e293b"), "sc": 1.00},
    875: {"n": "Eiscue",      "np": ("#162f45","#bae6fd","#1e293b","#f8fafc","#f97316"), "sp": ("#3d2434","#f9a8d4","#1e293b","#f8fafc","#f97316"), "sc": 0.95},
    876: {"n": "Indeedee",    "np": ("#2b1e40","#7e22ce","#f8fafc","#c084fc","#1e293b"), "sp": ("#242042","#4f46e5","#f8fafc","#a855f7","#1e293b"), "sc": 0.96},
    877: {"n": "Morpeko",     "np": ("#3a3014","#facc15","#1e293b","#f472b6","#1e293b"), "sp": ("#3d2834","#f8fafc","#9a5b32","#f472b6","#1e293b"), "sc": 0.92},
    878: {"n": "Cufant",      "np": ("#38261a","#ea580c","#2dd4bf","#facc15","#1e293b"), "sp": ("#3a3014","#eab308","#2dd4bf","#fde047","#1e293b"), "sc": 0.93},
    879: {"n": "Copperajah",  "np": ("#163834","#14b8a6","#ea580c","#facc15","#1e293b"), "sp": ("#1c3824","#22c55e","#facc15","#fde047","#1e293b"), "sc": 1.00},
    880: {"n": "Dracozolt",   "np": ("#2c381c","#facc15","#22c55e","#ef4444","#1e293b"), "sp": ("#282b34","#cbd5e1","#475569","#facc15","#1e293b"), "sc": 0.99},
    881: {"n": "Arctozolt",   "np": ("#162f45","#facc15","#7dd3fc","#38bdf8","#1e293b"), "sp": ("#282b34","#cbd5e1","#94a3b8","#38bdf8","#1e293b"), "sc": 0.99},
    882: {"n": "Dracovish",   "np": ("#163834","#22c55e","#38bdf8","#ef4444","#1e293b"), "sp": ("#262934","#cbd5e1","#64748b","#ef4444","#1e293b"), "sc": 0.99},
    883: {"n": "Arctovish",   "np": ("#162d45","#38bdf8","#bae6fd","#ef4444","#1e293b"), "sp": ("#262934","#cbd5e1","#94a3b8","#ef4444","#1e293b"), "sc": 0.99},
    884: {"n": "Duraludon",   "np": ("#242938","#cbd5e1","#3b82f6","#ef4444","#1e293b"), "sp": ("#282c38","#e2e8f0","#64748b","#ef4444","#1e293b"), "sc": 1.00},
    885: {"n": "Dreepy",      "np": ("#163834","#2dd4bf","#ef4444","#facc15","#1e293b"), "sp": ("#183638","#5eead4","#facc15","#fde047","#1e293b"), "sc": 0.91},
    886: {"n": "Drakloak",    "np": ("#163834","#14b8a6","#ef4444","#facc15","#1e293b"), "sp": ("#183638","#2dd4bf","#facc15","#fde047","#1e293b"), "sc": 0.96},
    887: {"n": "Dragapult",   "np": ("#163238","#0f766e","#dc2626","#facc15","#38bdf8"), "sp": ("#183438","#14b8a6","#facc15","#fde047","#38bdf8"), "sc": 1.00},
    888: {"n": "Zacian",      "np": ("#162e45","#38bdf8","#ec4899","#facc15","#f8fafc"), "sp": ("#163842","#22d3ee","#38bdf8","#facc15","#f8fafc"), "sc": 1.00},
    889: {"n": "Zamazenta",   "np": ("#3d1c26","#dc2626","#2563eb","#facc15","#f8fafc"), "sp": ("#3d1e36","#ec4899","#f43f5e","#facc15","#f8fafc"), "sc": 1.00},
    890: {"n": "Eternatus",   "np": ("#291836","#4c1d95","#ef4444","#ec4899","#facc15"), "sp": ("#3d1822","#dc2626","#f43f5e","#1e293b","#facc15"), "sc": 1.00},
    891: {"n": "Kubfu",       "np": ("#332820","#a8794b","#f8fafc","#facc15","#1e293b"), "sp": ("#382c1c","#d4a359","#f8fafc","#facc15","#1e293b"), "sc": 0.92},
    892: {"n": "Urshifu",     "np": ("#22242c","#334155","#f8fafc","#dc2626","#facc15"), "sp": ("#282830","#475569","#f8fafc","#38bdf8","#facc15"), "sc": 1.00},
    893: {"n": "Zarude",      "np": ("#1c3820","#1e293b","#22c55e","#dc2626","#facc15"), "sp": ("#263820","#334155","#4ade80","#ec4899","#facc15"), "sc": 1.00},
    894: {"n": "Regieleki",   "np": ("#3a3014","#facc15","#38bdf8","#f8fafc","#1e293b"), "sp": ("#3a3118","#fde047","#f8fafc","#bae6fd","#1e293b"), "sc": 1.00},
    895: {"n": "Regidrago",   "np": ("#3d181c","#dc2626","#1e293b","#facc15","#f8fafc"), "sp": ("#3d1c24","#ef4444","#1e3a8a","#facc15","#f8fafc"), "sc": 1.00},
    896: {"n": "Glastrier",   "np": ("#162f45","#f8fafc","#7dd3fc","#38bdf8","#1e293b"), "sp": ("#262c38","#f8fafc","#e0f2fe","#bae6fd","#1e293b"), "sc": 1.00},
    897: {"n": "Spectrier",   "np": ("#241a3d","#1e293b","#a855f7","#c084fc","#f8fafc"), "sp": ("#2e1a40","#312e81","#c084fc","#ec4899","#f8fafc"), "sc": 1.00},
    898: {"n": "Calyrex",     "np": ("#1c3822","#22c55e","#f8fafc","#38bdf8","#1e293b"), "sp": ("#24381c","#84cc16","#f8fafc","#facc15","#1e293b"), "sc": 1.00},
    899: {"n": "Wyrdeer",     "np": ("#2a2c34","#f8fafc","#94a3b8","#1e293b","#facc15"), "sp": ("#223820","#86efac","#4ade80","#1e293b","#facc15"), "sc": 1.00},
    900: {"n": "Kleavor",     "np": ("#36281c","#c48a54","#334155","#facc15","#dc2626"), "sp": ("#1f381c","#4ade80","#334155","#facc15","#dc2626"), "sc": 1.00},
    901: {"n": "Ursaluna",    "np": ("#33251a","#78350f","#a8794b","#dc2626","#facc15"), "sp": ("#3d1e1c","#b91c1c","#d4a359","#facc15","#f8fafc"), "sc": 1.00},
    902: {"n": "Basculegion", "np": ("#1c3824","#22c55e","#dc2626","#f8fafc","#facc15"), "sp": ("#263820","#4ade80","#ec4899","#f8fafc","#facc15"), "sc": 1.00},
    903: {"n": "Sneasler",    "np": ("#2b2238","#cbd5e1","#7e22ce","#dc2626","#facc15"), "sp": ("#3a3016","#facc15","#475569","#dc2626","#f8fafc"), "sc": 1.00},
    904: {"n": "Overqwil",    "np": ("#241c38","#1e293b","#a855f7","#f8fafc","#facc15"), "sp": ("#282834","#334155","#38bdf8","#f8fafc","#facc15"), "sc": 1.00},
    905: {"n": "Enamorus",    "np": ("#3d2034","#ec4899","#f8fafc","#a855f7","#facc15"), "sp": ("#3d2638","#f472b6","#f8fafc","#c084fc","#facc15"), "sc": 1.00},
}

REGIONAL_OVERRIDES_858_905: Dict[str, dict] = {
    "f-876-macho":   {"np": ("#2b1e40","#7e22ce","#f8fafc","#c084fc","#1e293b"), "sp": ("#242042","#4f46e5","#f8fafc","#a855f7","#1e293b")},
    "f-876-hembra":  {"np": ("#352240","#9333ea","#f8fafc","#f472b6","#1e293b"), "sp": ("#2b2042","#6366f1","#f8fafc","#f472b6","#1e293b")},
    "f-888-espada":  {"np": ("#162c45","#38bdf8","#facc15","#ec4899","#f8fafc"), "sp": ("#163842","#22d3ee","#facc15","#38bdf8","#f8fafc"), "extra_svg": '<polygon points="104,212 408,212 436,226 408,240 104,240" fill="#facc15" stroke="#0f172a" stroke-width="7"/>'},
    "f-889-escudo":  {"np": ("#3d1c26","#dc2626","#facc15","#2563eb","#f8fafc"), "sp": ("#3d1e36","#ec4899","#facc15","#f43f5e","#f8fafc"), "extra_svg": '<path d="M126,156 L386,156 L356,336 L256,386 L156,336 Z" fill="none" stroke="#facc15" stroke-width="18"/>'},
    "f-892-brusco":  {"np": ("#22242c","#334155","#f8fafc","#dc2626","#facc15"), "sp": ("#282830","#475569","#f8fafc","#ef4444","#facc15")},
    "f-892-fluido":  {"np": ("#162a45","#334155","#f8fafc","#38bdf8","#facc15"), "sp": ("#182d45","#475569","#f8fafc","#67e8f9","#facc15")},
    "f-902-macho":   {"np": ("#1c3824","#22c55e","#dc2626","#f8fafc","#facc15"), "sp": ("#263820","#4ade80","#ec4899","#f8fafc","#facc15")},
    "f-902-hembra":  {"np": ("#1c3828","#22c55e","#f8fafc","#cbd5e1","#facc15"), "sp": ("#263824","#4ade80","#f8fafc","#e2e8f0","#facc15")},
    "f-905-avatar":  {"np": ("#3d2034","#ec4899","#f8fafc","#a855f7","#facc15"), "sp": ("#3d2638","#f472b6","#f8fafc","#c084fc","#facc15")},
    "f-905-totem":   {"np": ("#3d2034","#ec4899","#22c55e","#f8fafc","#facc15"), "sp": ("#3d2638","#f472b6","#4ade80","#f8fafc","#facc15")},
}


def build_body_858_905(dex: int, c1: str, c2: str, c3: str, eye: str) -> List[str]:
    S = "#0f172a"
    s: List[str] = []

    if dex == 858:  # Hatterene: tall pastel witch-hatted forest mage + tentacle hair cloak
        s += [
            f'<polygon points="256,58 136,396 376,396" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="256,58 176,204 336,204" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="232" r="46" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="236" cy="232" r="10" fill="{eye}"/><circle cx="276" cy="232" r="10" fill="{eye}"/>',
        ]
    elif dex == 859:  # Impidimp: tiny mischievous pink imp + wide bat ears + upturned snout + devil tail
        s += [
            f'<path d="M296,368 Q376,386 382,318 L368,308" fill="none" stroke="{c1}" stroke-width="14" stroke-linecap="round"/>',
            f'<polygon points="362,300 392,294 384,324" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="184,186 88,128 164,234" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="328,186 424,128 348,234" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="332" rx="68" ry="64" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="202" r="72" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="242,202 256,166 270,202" fill="{c1}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<circle cx="222" cy="194" r="14" fill="{c3}" stroke="{S}" stroke-width="5"/><circle cx="290" cy="194" r="14" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="222" cy="194" r="6" fill="{eye}"/><circle cx="290" cy="194" r="6" fill="{eye}"/>',
            f'<path d="M220,236 Q256,262 292,236" fill="none" stroke="{S}" stroke-width="7" stroke-linecap="round"/>',
            f'<polygon points="246,246 256,264 266,246" fill="#fff" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 860:  # Morgrem: sly lanky goblin + swept bangs hiding one eye + razor back hair-blade
        s += [
            f'<polygon points="266,144 396,86 336,196" fill="{c3}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="186,174 114,116 176,208" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="316" rx="72" ry="92" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M196,268 L132,332 M316,268 L380,332" stroke="{c1}" stroke-width="22" stroke-linecap="round"/>',
            f'<path d="M214,296 L256,348 L298,296" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="186" r="60" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M192,158 Q266,110 318,176 L262,216 L204,196 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="284" cy="194" r="13" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            f'<path d="M236,222 Q264,238 290,220" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
        ]
    elif dex == 861:  # Grimmsnarl: hulking hair-muscled ogre + massive horned shoulders + fierce gauntlets
        s += [
            f'<path d="M168,142 Q126,64 212,118 M344,142 Q386,64 300,118" fill="none" stroke="{c1}" stroke-width="24" stroke-linecap="round"/>',
            f'<polygon points="122,226 68,296 112,374 186,316" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="390,226 444,296 400,374 326,316" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="164,218 348,218 326,396 186,396" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="212,248 256,316 300,248" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<rect x="224" y="338" width="64" height="22" rx="8" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<polygon points="196,136 316,136 302,228 210,228" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="212,166 244,182 216,192" fill="{eye}"/><polygon points="300,166 268,182 296,192" fill="{eye}"/>',
            f'<path d="M224,208 L288,208" stroke="{S}" stroke-width="7" stroke-linecap="round"/>',
        ]
    elif dex == 862:  # Obstagoon: towering punk-rock badger + X-crossed arms + star face paint + tongue
        s += [
            f'<ellipse cx="256" cy="306" rx="96" ry="96" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<line x1="176" y1="246" x2="336" y2="366" stroke="{c2}" stroke-width="24" stroke-linecap="round"/>',
            f'<line x1="336" y1="246" x2="176" y2="366" stroke="{c2}" stroke-width="24" stroke-linecap="round"/>',
            f'<circle cx="256" cy="176" r="64" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="228" cy="172" r="13" fill="{c3}"/><circle cx="284" cy="172" r="13" fill="{c3}"/>',
            f'<path d="M242,208 Q256,256 270,208 Z" fill="{eye}" stroke="{S}" stroke-width="5"/>',
        ]
    elif dex == 863:  # Perrserker: Viking bearded steel cat + horned iron helmet + gold coin + razor claws
        s += [
            f'<path d="M168,242 Q256,376 344,242 Z" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="196" r="76" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="148" r="18" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="224" cy="192" r="13" fill="{c3}"/><circle cx="288" cy="192" r="13" fill="{c3}"/>',
        ]
    elif dex == 864:  # Cursola: ghostly bleached coral shell + overflowing ectoplasm branches
        s += [
            f'<path d="M168,212 Q116,104 176,96 M256,196 L256,74 M344,212 Q396,104 336,96" stroke="{c1}" stroke-width="24" stroke-linecap="round" opacity="0.88"/>',
            f'<circle cx="256" cy="306" r="88" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="226" cy="292" r="12" fill="{eye}"/><circle cx="286" cy="292" r="12" fill="{eye}"/>',
        ]
    elif dex == 865:  # Sirfetch'd: chivalrous white duck knight + giant leek lance & leaf shield
        s += [
            f'<polygon points="78,246 216,204 216,264" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="376" cy="296" r="56" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="306" rx="84" ry="86" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="182" r="58" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="236,192 256,222 276,192" fill="{c3}" stroke="{S}" stroke-width="6"/>',
        ]
    elif dex == 866:  # Mr. Rime: tap-dancing ice gentleman + bowler hat + ice cane + belly face pattern
        s += [
            f'<rect x="196" y="84" width="120" height="58" rx="18" fill="{S}"/><rect x="168" y="132" width="176" height="18" rx="8" fill="{S}"/>',
            f'<ellipse cx="256" cy="316" rx="92" ry="88" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="192" r="58" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="232" cy="188" r="10" fill="{S}"/><circle cx="280" cy="188" r="10" fill="{S}"/>',
        ]
    elif dex == 867:  # Runerigus: floating cursed rune-slab mosaic dragon + glowing crimson rune carvings
        s += [
            f'<polygon points="146,136 366,136 396,356 116,356" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<path d="M186,212 L256,284 L326,212 M186,306 L326,306" fill="none" stroke="{c2}" stroke-width="18" stroke-linecap="round"/>',
            f'<circle cx="226" cy="196" r="13" fill="{eye}"/><circle cx="286" cy="196" r="13" fill="{eye}"/>',
        ]
    elif dex == 868:  # Milcery: floating whipped-cream dollop + swirl peak + orbiting cream droplets
        s += [
            f'<circle cx="136" cy="236" r="20" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="382" cy="248" r="18" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="356" cy="156" r="14" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<path d="M256,118 C288,162 346,216 342,298 C338,364 174,364 170,298 C166,216 224,162 256,118 Z" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="322" rx="74" ry="28" fill="{c2}"/>',
            f'<circle cx="206" cy="284" r="12" fill="{c3}"/><circle cx="306" cy="284" r="12" fill="{c3}"/>',
            f'<circle cx="228" cy="264" r="12" fill="{eye}"/><circle cx="284" cy="264" r="12" fill="{eye}"/>',
        ]
    elif dex == 869:  # Alcremie: tiered cake-dress cream fairy + fluffy side hair-puffs + twin berry garnishes
        s += [
            f'<path d="M138,396 C144,322 198,274 256,274 C314,274 368,322 374,396 Z" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<path d="M168,332 Q256,368 344,332" fill="none" stroke="{c2}" stroke-width="18" stroke-linecap="round"/>',
            f'<circle cx="164" cy="206" r="46" fill="{c1}" stroke="{S}" stroke-width="9"/><circle cx="348" cy="206" r="46" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="184" r="64" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="192" cy="128" r="24" fill="{c3}" stroke="{S}" stroke-width="7"/><circle cx="320" cy="128" r="24" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="224,256 256,282 288,256" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="230" cy="186" r="11" fill="{eye}"/><circle cx="282" cy="186" r="11" fill="{eye}"/>',
        ]
    elif dex == 870:  # Falinks: Roman phalanx troop of 6 shielded golden spheres lined up!
        s += [
            f'<circle cx="126" cy="306" r="46" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="192" cy="296" r="52" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="268" cy="284" r="64" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="246,222 268,148 290,222" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="356" cy="306" r="48" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="246" cy="282" r="11" fill="{eye}"/><circle cx="290" cy="282" r="11" fill="{eye}"/>',
        ]
    elif dex == 871:  # Pincurchin: spiky electric sea urchin + yellow electric spine tips + pouty yellow lips
        s += [
            f'<polygon points="256,96 226,186 286,186" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="108,246 186,216 186,276" fill="{c1}" stroke="{S}" stroke-width="7"/><polygon points="404,246 326,216 326,276" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="256" cy="284" rx="112" ry="92" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="224" cy="264" r="12" fill="{c2}"/><circle cx="288" cy="264" r="12" fill="{c2}"/>',
        ]
    elif dex == 872:  # Snom: squat frosted-crystal larva + spiky translucent ice-shell back + cute w-mouth
        s += [
            f'<polygon points="154,232 132,164 206,204" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="224,202 256,128 288,202" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="306,204 380,164 358,232" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M126,336 C126,214 386,214 386,336 C386,368 126,368 126,336 Z" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="312" rx="76" ry="54" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="228" cy="304" r="11" fill="{eye}"/><circle cx="284" cy="304" r="11" fill="{eye}"/>',
            f'<path d="M238,326 Q247,340 256,326 Q265,340 274,326" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
        ]
    elif dex == 873:  # Frosmoth: majestic crystalline ice moth + 4 sweeping diamond wings + frost-leaf antennae
        s += [
            f'<polygon points="226,244 58,124 88,274 222,286" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="286,244 454,124 424,274 290,286" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="226,284 96,294 128,392 232,336" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="286,284 416,294 384,392 280,336" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="118,186 154,212 118,238 82,212" fill="{c3}"/><polygon points="394,186 430,212 394,238 358,212" fill="{c3}"/>',
            f'<path d="M232,162 Q196,86 164,104 M280,162 Q316,86 348,104" fill="none" stroke="{c3}" stroke-width="14" stroke-linecap="round"/>',
            f'<ellipse cx="256" cy="276" rx="54" ry="86" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="196" r="46" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="236" cy="194" r="10" fill="{eye}"/><circle cx="276" cy="194" r="10" fill="{eye}"/>',
        ]
    elif dex == 874:  # Stonjourner: monumental Stonehenge megalith trilithon arch + tiny smiling stone face
        s += [
            f'<rect x="136" y="196" width="84" height="196" rx="14" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="292" y="196" width="84" height="196" rx="14" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="116" y="116" width="280" height="96" rx="18" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="226" cy="164" r="12" fill="{eye}"/><circle cx="286" cy="164" r="12" fill="{eye}"/>',
        ]
    elif dex == 875:  # Eiscue: cute penguin with gigantic translucent square ice-cube helmet + hair antenna
        s += [
            f'<ellipse cx="256" cy="336" rx="76" ry="68" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="156" y="116" width="200" height="176" rx="26" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="222" cy="196" r="11" fill="{S}"/><circle cx="290" cy="196" r="11" fill="{S}"/>',
            f'<polygon points="242,218 256,242 270,218" fill="{eye}"/>',
        ]
    elif dex == 876:  # Indeedee: polite butler/maid psychic sprite + curled violet horns + white apron
        s += [
            f'<ellipse cx="256" cy="316" rx="82" ry="82" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="186" r="64" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="228" cy="182" r="11" fill="{eye}"/><circle cx="284" cy="182" r="11" fill="{eye}"/>',
        ]
    elif dex == 877:  # Morpeko: two-tone half-yellow half-black hangry electric guinea pig
        s += [
            f'<ellipse cx="256" cy="276" rx="108" ry="102" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M256,174 A108,102 0 0,1 256,378 Z" fill="{c2}"/>',
            f'<circle cx="204" cy="264" r="16" fill="{c3}"/><circle cx="308" cy="264" r="16" fill="{c3}"/>',
            f'<circle cx="222" cy="236" r="12" fill="{eye}"/><circle cx="290" cy="236" r="12" fill="{eye}"/>',
        ]
    elif dex == 878:  # Cufant: compact baby copper elephant + floppy teal ears + upturned shovel trunk
        s += [
            f'<rect x="164" y="328" width="44" height="62" rx="14" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="304" y="328" width="44" height="62" rx="14" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="144" cy="236" rx="46" ry="62" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="368" cy="236" rx="46" ry="62" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="164" y="182" width="184" height="162" rx="48" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M256,262 Q256,342 308,324" fill="none" stroke="{c1}" stroke-width="34" stroke-linecap="round"/>',
            f'<circle cx="316" cy="318" r="22" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="216" cy="226" r="12" fill="{eye}"/><circle cx="296" cy="226" r="12" fill="{eye}"/>',
        ]
    elif dex == 879:  # Copperajah: towering oxidized-teal war elephant + flat armored ears + giant pincer trunk
        s += [
            f'<rect x="136" y="316" width="56" height="92" rx="12" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="320" y="316" width="56" height="92" rx="12" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="134,158 68,142 68,284 134,268" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="378,158 444,142 444,284 378,268" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<rect x="130" y="142" width="252" height="196" rx="24" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="144" y="142" width="224" height="34" rx="8" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<rect x="224" y="218" width="64" height="156" rx="18" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="218,372 256,412 294,372" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<circle cx="192" cy="204" r="12" fill="{eye}"/><circle cx="320" cy="204" r="12" fill="{eye}"/>',
        ]
    elif dex == 880:  # Dracozolt: tiny yellow electric raptor top perched on MASSIVE green spiked dino lower body
        s += [
            f'<polygon points="318,324 446,274 426,374 316,376" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="356,294 376,256 394,288" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="236" cy="322" rx="108" ry="82" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M174,316 L296,316" stroke="{c3}" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M214,244 L214,174" stroke="{c1}" stroke-width="34" stroke-linecap="round"/>',
            f'<circle cx="214" cy="152" r="52" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="184" cy="166" r="12" fill="{c3}"/><circle cx="244" cy="166" r="12" fill="{c3}"/>',
            f'<circle cx="196" cy="144" r="10" fill="{eye}"/><circle cx="232" cy="144" r="10" fill="{eye}"/>',
        ]
    elif dex == 881:  # Arctozolt: shivering yellow raptor top on wide icy blue plesiosaur flipper body + icicle snot
        s += [
            f'<polygon points="146,326 62,294 86,368 164,358" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="366,326 450,294 426,368 348,358" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="328" rx="116" ry="66" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M256,264 L256,188" stroke="{c1}" stroke-width="34" stroke-linecap="round"/>',
            f'<circle cx="256" cy="164" r="56" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="246,192 256,246 270,192" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<circle cx="234" cy="154" r="10" fill="{eye}"/><circle cx="278" cy="154" r="10" fill="{eye}"/>',
        ]
    elif dex == 882:  # Dracovish: massive green dino legs + sweeping arched tail with fierce blue fish-head on the TIP!
        s += [
            f'<rect x="128" y="316" width="54" height="86" rx="18" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="234" y="316" width="54" height="86" rx="18" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="206" cy="296" rx="92" ry="64" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M276,288 C362,286 382,202 332,158" fill="none" stroke="{c1}" stroke-width="46" stroke-linecap="round"/>',
            f'<circle cx="316" cy="148" r="64" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="256,158 316,184 268,196" fill="#fff" stroke="{S}" stroke-width="5"/>',
            f'<polygon points="354,104 398,128 364,162" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="294" cy="134" r="12" fill="{eye}"/>',
        ]
    elif dex == 883:  # Arctovish: icy blue plesiosaur flippers + UPSIDE-DOWN armored fish head (jaws on top!)
        s += [
            f'<polygon points="154,322 64,288 86,368 172,356" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="358,322 448,288 426,368 340,356" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="322" rx="112" ry="68" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M188,162 C188,248 324,248 324,162 L308,112 L256,144 L204,112 Z" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="214,122 232,148 248,126 264,148 282,126 298,122" fill="#fff" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="222" cy="204" r="14" fill="{c3}" stroke="{S}" stroke-width="4"/><circle cx="290" cy="204" r="14" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="222" cy="204" r="6" fill="{eye}"/><circle cx="290" cy="204" r="6" fill="{eye}"/>',
        ]
    elif dex == 884:  # Duraludon: skyscraper steel dragon + architectural glowing windows
        s += [
            f'<polygon points="168,386 184,116 328,116 344,386" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<rect x="206" y="156" width="100" height="44" rx="10" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="228" cy="178" r="10" fill="{c3}"/><circle cx="284" cy="178" r="10" fill="{c3}"/>',
        ]
    elif dex == 885:  # Dreepy: tiny dart-headed ghost tadpole + red cheek fins + wavy fading tail
        s += [
            f'<path d="M256,282 C256,348 318,346 312,398 C272,396 226,374 226,282 Z" fill="{c2}" stroke="{S}" stroke-width="8" opacity="0.85"/>',
            f'<polygon points="256,128 134,218 256,246 378,218" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="282" rx="46" ry="52" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="154,218 118,244 176,236" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<polygon points="358,218 394,244 336,236" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="224" cy="198" r="13" fill="{c3}" stroke="{S}" stroke-width="4"/><circle cx="288" cy="198" r="13" fill="{c3}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 886:  # Drakloak: caretaker stealth dragon with a tiny Dreepy perched right atop its wide head!
        s += [
            f'<path d="M222,346 C192,406 320,406 290,346 Z" fill="{c2}" stroke="{S}" stroke-width="8" opacity="0.88"/>',
            f'<ellipse cx="256" cy="306" rx="64" ry="74" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="256,144 106,226 256,254 406,226" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="256,82 192,136 256,154 320,136" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="236" cy="124" r="8" fill="{c3}"/><circle cx="276" cy="124" r="8" fill="{c3}"/>',
            f'<circle cx="216" cy="206" r="13" fill="{c3}" stroke="{S}" stroke-width="4"/><circle cx="296" cy="206" r="13" fill="{c3}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 887:  # Dragapult: supersonic B-2 stealth-bomber dragon + twin missile-launcher wing horns!
        s += [
            f'<polygon points="256,104 58,216 146,246 256,224 366,246 454,216" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<circle cx="114" cy="216" r="24" fill="{c2}" stroke="{S}" stroke-width="7"/><circle cx="398" cy="216" r="24" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<path d="M206,336 C174,412 338,412 306,336 Z" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="306" rx="74" ry="78" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="226,282 256,334 286,282" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="214" cy="184" r="14" fill="{c3}" stroke="{S}" stroke-width="4"/><circle cx="298" cy="184" r="14" fill="{c3}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 888:  # Zacian: lithe cyan sword-wolf + flowing pink braided ribbons + golden crown crest
        s += [
            f'<path d="M188,186 C112,216 74,284 108,356 M324,186 C400,216 438,284 404,356" fill="none" stroke="{c2}" stroke-width="26" stroke-linecap="round"/>',
            f'<polygon points="196,148 164,66 232,126" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="316,148 348,66 280,126" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="316" rx="84" ry="86" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="212,254 256,346 300,254" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="178" r="60" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="216,136 256,96 296,136" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<circle cx="230" cy="176" r="11" fill="{c3}"/><circle cx="282" cy="176" r="11" fill="{c3}"/>',
        ]
    elif dex == 889:  # Zamazenta: heavy armored fortress shield-wolf + broad hexagonal winged shield-mane
        s += [
            f'<polygon points="116,162 256,112 396,162 374,316 256,374 138,316" fill="{c2}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="146,184 256,144 366,184 348,296 256,342 164,296" fill="none" stroke="{c3}" stroke-width="10" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="336" rx="92" ry="66" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="198,162 178,94 234,146" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="314,162 334,94 278,146" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="204" r="62" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="228" cy="200" r="12" fill="{c3}"/><circle cx="284" cy="200" r="12" fill="{c3}"/>',
        ]
    elif dex == 890:  # Eternatus: skeletal cosmic dragon + glowing red energy ribs + jagged crystal wings
        s += [
            f'<polygon points="176,242 54,116 96,316 184,296" fill="{c1}" stroke="{S}" stroke-width="10"/><polygon points="336,242 458,116 416,316 328,296" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="264" r="76" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="256,88 184,176 328,176" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="228" cy="162" r="12" fill="{eye}"/><circle cx="284" cy="162" r="12" fill="{eye}"/>',
        ]
    elif dex == 891:  # Kubfu: compact martial-arts bear cub + fluttering white silk headband ribbons
        s += [
            f'<path d="M296,134 Q388,108 412,174 M296,154 Q374,156 394,218" fill="none" stroke="{c2}" stroke-width="20" stroke-linecap="round"/>',
            f'<circle cx="192" cy="134" r="28" fill="{c1}" stroke="{S}" stroke-width="8"/><circle cx="320" cy="134" r="28" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="322" rx="76" ry="74" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="326" rx="44" ry="48" fill="{c2}"/>',
            f'<circle cx="256" cy="196" r="66" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="192" y="148" width="128" height="22" rx="10" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="230" cy="198" r="11" fill="{eye}"/><circle cx="282" cy="198" r="11" fill="{eye}"/>',
        ]
    elif dex == 892:  # Urshifu: towering martial-arts master bear + spiked fur + clenched striking fists + karate chest
        s += [
            f'<circle cx="122" cy="276" r="46" fill="{c2}" stroke="{S}" stroke-width="10"/><circle cx="390" cy="276" r="46" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="164,226 348,226 326,402 186,402" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="204,226 256,336 308,226" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="186,152 216,84 256,126 296,84 326,152" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="186" r="62" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="196" y="146" width="120" height="20" rx="8" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="230" cy="186" r="12" fill="{eye}"/><circle cx="282" cy="186" r="12" fill="{eye}"/>',
        ]
    elif dex == 893:  # Zarude: agile dark jungle rogue-ape + pointed tufted ears + coiled green vine-wrappings
        s += [
            f'<path d="M316,356 C418,366 444,242 378,216" fill="none" stroke="{c2}" stroke-width="22" stroke-linecap="round"/>',
            f'<polygon points="184,158 118,108 176,198" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="328,158 394,108 336,198" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="316" rx="88" ry="86" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M174,264 Q256,314 338,264" fill="none" stroke="{c2}" stroke-width="24" stroke-linecap="round"/>',
            f'<circle cx="256" cy="182" r="62" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="228" cy="178" r="16" fill="{c3}" stroke="{S}" stroke-width="5"/><circle cx="284" cy="178" r="16" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="228" cy="178" r="7" fill="{eye}"/><circle cx="284" cy="178" r="7" fill="{eye}"/>',
        ]
    elif dex == 894:  # Regieleki: plasma-coil electric titan + jagged lightning-bolt arms + blue rubber rings + 7-dot Braille X
        s += [
            f'<polygon points="168,242 64,136 108,246 58,316 176,296" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="344,242 448,136 404,246 454,316 336,296" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="222,356 234,418 248,356" fill="{c1}" stroke="{S}" stroke-width="7"/><polygon points="264,356 278,418 290,356" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="264" r="96" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="158" y="196" width="196" height="24" rx="12" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<rect x="158" y="308" width="196" height="24" rx="12" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="222" cy="238" r="10" fill="{c2}"/><circle cx="290" cy="238" r="10" fill="{c2}"/>',
            f'<circle cx="256" cy="264" r="10" fill="{c2}"/><circle cx="222" cy="290" r="10" fill="{c2}"/><circle cx="290" cy="290" r="10" fill="{c2}"/>',
        ]
    elif dex == 895:  # Regidrago: colossal dragon-skull Regi + twin giant toothed dragon-jaw pincer arms + Braille Y-core
        s += [
            f'<path d="M174,174 C72,158 58,324 166,336 L146,282 L174,256 L146,230 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M338,174 C440,158 454,324 346,336 L366,282 L338,256 L366,230 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="154,234 176,246 154,258" fill="{eye}"/><polygon points="358,234 336,246 358,258" fill="{eye}"/>',
            f'<circle cx="256" cy="264" r="96" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="224" cy="230" r="10" fill="{c3}"/><circle cx="288" cy="230" r="10" fill="{c3}"/>',
            f'<circle cx="256" cy="256" r="10" fill="{c3}"/><circle cx="256" cy="292" r="10" fill="{c3}"/><circle cx="256" cy="322" r="10" fill="{c3}"/>',
        ]
    elif dex == 896:  # Glastrier: heavy armored ice warhorse + jagged cyan crystal mask + ice-block hooves
        s += [
            f'<rect x="164" y="344" width="46" height="64" rx="8" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="302" y="344" width="46" height="64" rx="8" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="184,196 256,88 328,196" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="306" rx="108" ry="74" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="196,174 316,174 294,258 218,258" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<circle cx="228" cy="204" r="11" fill="{eye}"/><circle cx="284" cy="204" r="11" fill="{eye}"/>',
        ]
    elif dex == 897:  # Spectrier: ethereal midnight ghost steed + flowing violet spectral smoke mane & tail
        s += [
            f'<path d="M326,316 C428,334 452,196 364,174 C396,232 368,266 318,274 Z" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M226,158 C176,84 268,68 312,134 L276,184 Z" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="242" cy="312" rx="92" ry="66" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M188,358 L168,414 M286,358 L306,414" stroke="{c1}" stroke-width="20" stroke-linecap="round"/>',
            f'<ellipse cx="242" cy="196" rx="54" ry="64" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="220" cy="192" r="12" fill="{eye}"/><circle cx="264" cy="192" r="12" fill="{eye}"/>',
        ]
    elif dex == 898:  # Calyrex: dainty white royal hare sage crowned by an ENORMOUS three-lobed green bud crown!
        s += [
            f'<circle cx="204" cy="128" r="54" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="308" cy="128" r="54" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="108" r="58" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="184" rx="74" ry="18" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="184,272 256,356 328,272" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="336" rx="46" ry="62" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="236" r="44" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="238" cy="232" r="9" fill="{eye}"/><circle cx="274" cy="232" r="9" fill="{eye}"/>',
        ]
    elif dex == 899:  # Wyrdeer: noble Hisuian elder stag + giant branching black antlers cradling glowing spirit-orbs + cloud beard
        s += [
            f'<path d="M216,162 C156,144 128,96 146,66 M162,124 L118,128 M296,162 C356,144 384,96 366,66 M350,124 L394,128" fill="none" stroke="{c3}" stroke-width="16" stroke-linecap="round"/>',
            f'<circle cx="152" cy="94" r="18" fill="{eye}" stroke="{S}" stroke-width="5"/><circle cx="360" cy="94" r="18" fill="{eye}" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="256" cy="326" rx="92" ry="74" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M188,244 C176,336 226,386 256,386 C286,386 336,336 324,244 Z" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="196" r="56" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="232" cy="192" r="11" fill="{c3}"/><circle cx="280" cy="192" r="11" fill="{c3}"/>',
        ]
    elif dex == 900:  # Kleavor: obsidian battle-axe mantis + twin jagged black stone-axe arms
        s += [
            f'<polygon points="168,264 58,196 88,336 176,306" fill="{c2}" stroke="{S}" stroke-width="10"/><polygon points="344,264 454,196 424,336 336,306" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="306" rx="92" ry="92" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="182" r="58" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="232" cy="178" r="12" fill="{eye}"/><circle cx="280" cy="178" r="12" fill="{eye}"/>',
        ]
    elif dex == 901:  # Ursaluna: massive peat-bog bear + crimson full-moon forehead crest + muddy cloud bands
        s += [
            f'<ellipse cx="256" cy="306" rx="126" ry="96" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="196" r="76" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="162" r="22" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="224" cy="202" r="12" fill="{eye}"/><circle cx="288" cy="202" r="12" fill="{eye}"/>',
        ]
    elif dex == 902:  # Basculegion: spectral armored river leviathan + ghostly crimson/white fin trails
        s += [
            f'<path d="M316,256 Q444,146 436,256 Q444,366 316,256 Z" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="222" cy="264" rx="116" ry="78" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="176" cy="242" r="16" fill="{c2}" stroke="{S}" stroke-width="5"/>',
        ]
    elif dex == 903:  # Sneasler: lanky purple-clawed climbing weasel + crimson ear-plume
        s += [
            f'<path d="M256,142 Q346,74 356,156 L296,172 Z" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="316" rx="74" ry="92" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="176" r="58" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="232" cy="172" r="12" fill="{eye}"/><circle cx="280" cy="172" r="12" fill="{eye}"/>',
        ]
    elif dex == 904:  # Overqwil: colossal spiked sea-mine puffer + huge purple venom needles + fierce glare
        s += [
            f'<polygon points="256,64 226,158 286,158" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="74,256 168,226 168,286" fill="{c2}" stroke="{S}" stroke-width="8"/><polygon points="438,256 344,226 344,286" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="264" r="108" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="222" cy="242" r="16" fill="{eye}"/><circle cx="290" cy="242" r="16" fill="{eye}"/>',
        ]
    elif dex == 905:  # Enamorus: spring love djinn + heart-shaped pink cloud cloak + coiled serpentine scarf
        s += [
            f'<circle cx="196" cy="356" r="52" fill="{c2}" stroke="{S}" stroke-width="8"/><circle cx="256" cy="368" r="58" fill="{c2}" stroke="{S}" stroke-width="8"/><circle cx="316" cy="356" r="52" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="264" rx="84" ry="82" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="162" r="58" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="232" cy="156" r="12" fill="{eye}"/><circle cx="280" cy="156" r="12" fill="{eye}"/>',
        ]

    return [x for x in s if x]
