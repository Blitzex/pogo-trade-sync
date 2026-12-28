"""Bespoke stylized-geometric SVG creature specs for Alola #767-#809 + Minior 7 cores, Necrozma 3 forms, Magearna 2 forms."""
from __future__ import annotations
from typing import Dict, List

SPECIES_BATCH_767_809: Dict[int, dict] = {
    767: {"n": "Wimpod",      "np": ("#292636","#cbd5e1","#a855f7","#94a3b8","#1e293b"), "sp": ("#382026","#e2e8f0","#ef4444","#94a3b8","#1e293b"), "sc": 0.91},
    768: {"n": "Golisopod",   "np": ("#262838","#cbd5e1","#a855f7","#334155","#facc15"), "sp": ("#2a2a36","#f8fafc","#dc2626","#334155","#facc15"), "sc": 1.00},
    769: {"n": "Sandygast",   "np": ("#382e1c","#d4a359","#ef4444","#1e293b","#f8fafc"), "sp": ("#22242c","#334155","#ef4444","#0f172a","#f8fafc"), "sc": 0.92},
    770: {"n": "Palossand",   "np": ("#382c1c","#d4a359","#ef4444","#38bdf8","#1e293b"), "sp": ("#22242c","#334155","#ef4444","#facc15","#1e293b"), "sc": 1.00},
    771: {"n": "Pyukumuku",   "np": ("#241c28","#1e293b","#ec4899","#f8fafc","#facc15"), "sp": ("#1c3824","#16a34a","#ec4899","#f8fafc","#facc15"), "sc": 0.90},
    772: {"n": "Código Cero", "np": ("#26262e","#94a3b8","#78350f","#22c55e","#facc15"), "sp": ("#362c1c","#d4a359","#78350f","#22c55e","#facc15"), "sc": 0.98},
    773: {"n": "Silvally",    "np": ("#262936","#f8fafc","#334155","#38bdf8","#facc15"), "sp": ("#3a3118","#fef08a","#334155","#38bdf8","#facc15"), "sc": 1.00},
    774: {"n": "Minior",      "np": ("#332620","#a8794b","#f472b6","#facc15","#1e293b"), "sp": ("#1e2029","#1e293b","#f472b6","#38bdf8","#facc15"), "sc": 0.92},
    775: {"n": "Komala",      "np": ("#242a38","#94a3b8","#a8794b","#f8fafc","#1e293b"), "sp": ("#382432","#94a3b8","#f472b6","#f8fafc","#1e293b"), "sc": 0.93},
    776: {"n": "Turtonator",  "np": ("#3d1c18","#dc2626","#facc15","#334155","#f97316"), "sp": ("#332820","#78716c","#facc15","#dc2626","#f97316"), "sc": 1.00},
    777: {"n": "Togedemaru",  "np": ("#282b36","#cbd5e1","#facc15","#94a3b8","#1e293b"), "sp": ("#362e22","#fef3c7","#facc15","#a8794b","#1e293b"), "sc": 0.91},
    778: {"n": "Mimikyu",     "np": ("#36301e","#fef08a","#1e293b","#ef4444","#78350f"), "sp": ("#282a34","#cbd5e1","#1e293b","#94a3b8","#475569"), "sc": 0.95},
    779: {"n": "Bruxish",     "np": ("#3d2034","#ec4899","#facc15","#38bdf8","#1e293b"), "sp": ("#3d1c1c","#dc2626","#22c55e","#facc15","#1e293b"), "sc": 0.96},
    780: {"n": "Drampa",      "np": ("#163834","#5eead4","#f8fafc","#facc15","#ef4444"), "sp": ("#3a3016","#eab308","#f8fafc","#f97316","#ef4444"), "sc": 1.00},
    781: {"n": "Dhelmise",    "np": ("#1a3828","#78350f","#22c55e","#facc15","#ef4444"), "sp": ("#3d1c1c","#dc2626","#22c55e","#facc15","#ef4444"), "sc": 1.00},
    782: {"n": "Jangmo-o",    "np": ("#262934","#cbd5e1","#facc15","#94a3b8","#1e293b"), "sp": ("#3a3018","#fef08a","#ec4899","#facc15","#1e293b"), "sc": 0.91},
    783: {"n": "Hakamo-o",    "np": ("#262834","#64748b","#facc15","#dc2626","#1e293b"), "sp": ("#3a2e18","#eab308","#ec4899","#f43f5e","#1e293b"), "sc": 0.96},
    784: {"n": "Kommo-o",     "np": ("#332e1c","#64748b","#facc15","#dc2626","#f8fafc"), "sp": ("#3a3016","#eab308","#ec4899","#f43f5e","#f8fafc"), "sc": 1.00},
    785: {"n": "Tapu Koko",   "np": ("#3a2c14","#facc15","#f97316","#1e293b","#38bdf8"), "sp": ("#1e2029","#1e293b","#facc15","#f97316","#38bdf8"), "sc": 1.00},
    786: {"n": "Tapu Lele",   "np": ("#3d2034","#f472b6","#1e293b","#f8fafc","#38bdf8"), "sp": ("#1e2029","#1e293b","#f472b6","#f8fafc","#38bdf8"), "sc": 1.00},
    787: {"n": "Tapu Bulu",   "np": ("#3d1c1c","#dc2626","#facc15","#1e293b","#f8fafc"), "sp": ("#1e2029","#1e293b","#facc15","#dc2626","#f8fafc"), "sc": 1.00},
    788: {"n": "Tapu Fini",   "np": ("#2b1e40","#a855f7","#38bdf8","#1e293b","#f8fafc"), "sp": ("#1e2029","#1e293b","#38bdf8","#a855f7","#f8fafc"), "sc": 1.00},
    789: {"n": "Cosmog",      "np": ("#1b2245","#3b82f6","#a855f7","#facc15","#f472b6"), "sp": ("#2b1e45","#6366f1","#ec4899","#facc15","#f472b6"), "sc": 0.91},
    790: {"n": "Cosmoem",     "np": ("#1b2245","#facc15","#3b82f6","#a855f7","#f8fafc"), "sp": ("#2b1e45","#f59e0b","#6366f1","#ec4899","#f8fafc"), "sc": 0.94},
    791: {"n": "Solgaleo",    "np": ("#382e18","#f8fafc","#facc15","#f97316","#38bdf8"), "sp": ("#3d181c","#dc2626","#facc15","#f97316","#38bdf8"), "sc": 1.00},
    792: {"n": "Lunala",      "np": ("#1b1e45","#312e81","#facc15","#a855f7","#38bdf8"), "sp": ("#3d1820","#dc2626","#facc15","#ec4899","#38bdf8"), "sc": 1.00},
    793: {"n": "Nihilego",    "np": ("#182d45","#f8fafc","#bae6fd","#38bdf8","#1e293b"), "sp": ("#3a3114","#fef08a","#facc15","#fde047","#1e293b"), "sc": 0.99},
    794: {"n": "Buzzwole",    "np": ("#3d181c","#dc2626","#ef4444","#1e293b","#facc15"), "sp": ("#1c3820","#dc2626","#22c55e","#1e293b","#facc15"), "sc": 1.00},
    795: {"n": "Pheromosa",   "np": ("#2a2b36","#f8fafc","#fef3c7","#facc15","#38bdf8"), "sp": ("#24242c","#f8fafc","#1e293b","#facc15","#38bdf8"), "sc": 1.00},
    796: {"n": "Xurkitree",   "np": ("#1e2430","#1e293b","#f8fafc","#38bdf8","#facc15"), "sp": ("#162a45","#2563eb","#f8fafc","#38bdf8","#facc15"), "sc": 1.00},
    797: {"n": "Celesteela",  "np": ("#1e3824","#86efac","#cbd5e1","#facc15","#1e293b"), "sp": ("#262c36","#f8fafc","#cbd5e1","#facc15","#1e293b"), "sc": 1.00},
    798: {"n": "Kartana",     "np": ("#2a2a36","#f8fafc","#f97316","#facc15","#1e293b"), "sp": ("#262b38","#f8fafc","#facc15","#38bdf8","#1e293b"), "sc": 0.96},
    799: {"n": "Guzzlord",    "np": ("#1b1d29","#1e293b","#facc15","#38bdf8","#ec4899"), "sp": ("#2a2a36","#f8fafc","#f97316","#facc15","#ec4899"), "sc": 1.00},
    800: {"n": "Necrozma",    "np": ("#1b1d29","#1e293b","#38bdf8","#facc15","#ec4899"), "sp": ("#182442","#1e3a8a","#38bdf8","#facc15","#ec4899"), "sc": 1.00},
    801: {"n": "Magearna",    "np": ("#2a2c36","#cbd5e1","#facc15","#f472b6","#dc2626"), "sp": ("#24262e","#e2e8f0","#facc15","#94a3b8","#dc2626"), "sc": 0.98},
    802: {"n": "Marshadow",   "np": ("#1f202c","#334155","#22c55e","#f97316","#ef4444"), "sp": ("#261e38","#475569","#a855f7","#22c55e","#ef4444"), "sc": 0.94},
    803: {"n": "Poipole",     "np": ("#2b1e40","#a855f7","#ec4899","#38bdf8","#facc15"), "sp": ("#3a3118","#f8fafc","#facc15","#38bdf8","#facc15"), "sc": 0.93},
    804: {"n": "Naganadel",   "np": ("#2b1a40","#9333ea","#ec4899","#facc15","#38bdf8"), "sp": ("#3a3014","#facc15","#1e293b","#f8fafc","#38bdf8"), "sc": 1.00},
    805: {"n": "Stakataka",   "np": ("#242834","#64748b","#38bdf8","#94a3b8","#1e293b"), "sp": ("#3a3016","#eab308","#38bdf8","#facc15","#1e293b"), "sc": 1.00},
    806: {"n": "Blacephalon", "np": ("#3d2236","#f8fafc","#ec4899","#38bdf8","#facc15"), "sp": ("#182245","#1e3a8a","#ec4899","#38bdf8","#facc15"), "sc": 0.99},
    807: {"n": "Zeraora",     "np": ("#3a3014","#facc15","#1e293b","#38bdf8","#22c55e"), "sp": ("#242b38","#f8fafc","#1e293b","#38bdf8","#22c55e"), "sc": 1.00},
    808: {"n": "Meltan",      "np": ("#362e18","#facc15","#cbd5e1","#ef4444","#1e293b"), "sp": ("#3a2a14","#f59e0b","#cbd5e1","#38bdf8","#1e293b"), "sc": 0.91},
    809: {"n": "Melmetal",    "np": ("#262b38","#cbd5e1","#facc15","#ef4444","#1e293b"), "sp": ("#262c38","#e2e8f0","#f59e0b","#38bdf8","#1e293b"), "sc": 1.00},
}

REGIONAL_OVERRIDES_767_809: Dict[str, dict] = {
    "f-774-rojo":     {"np": ("#3d1c22","#ef4444","#fecaca","#f8fafc","#1e293b"), "sp": ("#1e2029","#1e293b","#ef4444","#f8fafc","#facc15")},
    "f-774-naranja":  {"np": ("#3d2416","#f97316","#fed7aa","#f8fafc","#1e293b"), "sp": ("#1e2029","#1e293b","#f97316","#f8fafc","#facc15")},
    "f-774-amarillo": {"np": ("#3a3114","#facc15","#fef08a","#f8fafc","#1e293b"), "sp": ("#1e2029","#1e293b","#facc15","#f8fafc","#facc15")},
    "f-774-verde":    {"np": ("#1c3820","#4ade80","#bbf7d0","#f8fafc","#1e293b"), "sp": ("#1e2029","#1e293b","#4ade80","#f8fafc","#facc15")},
    "f-774-azul":     {"np": ("#162f45","#38bdf8","#bae6fd","#f8fafc","#1e293b"), "sp": ("#1e2029","#1e293b","#38bdf8","#f8fafc","#facc15")},
    "f-774-anil":     {"np": ("#1b2245","#6366f1","#c7d2fe","#f8fafc","#1e293b"), "sp": ("#1e2029","#1e293b","#6366f1","#f8fafc","#facc15")},
    "f-774-violeta":  {"np": ("#2b1e40","#c084fc","#e9d5ff","#f8fafc","#1e293b"), "sp": ("#1e2029","#1e293b","#c084fc","#f8fafc","#facc15")},
    "f-800-melena":   {"np": ("#382c16","#1e293b","#facc15","#f97316","#38bdf8"), "sp": ("#3d1820","#dc2626","#facc15","#1e293b","#38bdf8")},
    "f-800-alas":     {"np": ("#1b1e45","#1e293b","#312e81","#facc15","#38bdf8"), "sp": ("#3d1820","#dc2626","#1e293b","#facc15","#38bdf8")},
    "f-801-normal":   {"np": ("#2a2c36","#cbd5e1","#facc15","#f472b6","#dc2626"), "sp": ("#24262e","#e2e8f0","#facc15","#94a3b8","#dc2626")},
    "f-801-vetusto":  {"np": ("#3d1c22","#dc2626","#facc15","#f8fafc","#2563eb"), "sp": ("#1e2029","#1e293b","#facc15","#f8fafc","#38bdf8")},
}


def build_body_767_809(dex: int, c1: str, c2: str, c3: str, eye: str) -> List[str]:
    S = "#0f172a"
    s: List[str] = []

    if dex == 767:  # Wimpod: low skittering oval trilobite isopod + sweeping ribbon whiskers + skittering legs
        s += [
            f'<path d="M184,218 Q98,176 74,232 M328,218 Q414,176 438,232" fill="none" stroke="{c2}" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M164,344 L132,396 M212,356 L192,406 M300,356 L320,406 M348,344 L380,396" stroke="{c3}" stroke-width="14" stroke-linecap="round"/>',
            f'<ellipse cx="256" cy="284" rx="126" ry="76" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M156,264 Q256,226 356,264" fill="none" stroke="{c2}" stroke-width="16" stroke-linecap="round"/>',
            f'<path d="M174,306 Q256,276 338,306" fill="none" stroke="{c3}" stroke-width="12" stroke-linecap="round"/>',
            f'<circle cx="212" cy="296" r="12" fill="{eye}"/><circle cx="300" cy="296" r="12" fill="{eye}"/>',
        ]
    elif dex == 768:  # Golisopod: towering samurai isopod warrior + layered armor plates + colossal battle claws
        s += [
            f'<polygon points="164,226 64,176 78,334 166,306" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="348,226 448,176 434,334 346,306" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="154,284 196,396 316,396 358,284 326,184 186,184" fill="{c3}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<rect x="174" y="216" width="164" height="36" rx="12" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="184" y="268" width="144" height="34" rx="12" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="196" y="318" width="120" height="32" rx="12" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="204,176 168,86 244,142 256,96 268,142 344,86 308,176" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="212,168 244,182 218,190" fill="{eye}"/><polygon points="300,168 268,182 294,190" fill="{eye}"/>',
        ]
    elif dex == 769:  # Sandygast: conical haunted sand mound + tilted red beach shovel + gaping tunnel mouth
        s += [
            f'<g transform="rotate(18 276 136)"><rect x="262" y="68" width="24" height="106" rx="8" fill="{c2}" stroke="{S}" stroke-width="7"/><rect x="242" y="62" width="64" height="24" rx="10" fill="{c2}" stroke="{S}" stroke-width="7"/></g>',
            f'<path d="M112,386 Q138,246 256,162 Q374,246 400,386 Z" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="336" rx="74" ry="42" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="218" cy="256" r="18" fill="{c3}"/><circle cx="218" cy="256" r="7" fill="{eye}"/>',
            f'<circle cx="294" cy="256" r="18" fill="{c3}"/><circle cx="294" cy="256" r="7" fill="{eye}"/>',
        ]
    elif dex == 770:  # Palossand: sprawling multi-tower haunted sandcastle fortress + twin turrets + red shovel spire
        s += [
            f'<rect x="244" y="64" width="24" height="82" rx="6" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<rect x="224" y="58" width="64" height="22" rx="8" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<rect x="108" y="182" width="68" height="204" rx="10" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="336" y="182" width="68" height="204" rx="10" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="164" y="142" width="184" height="244" rx="12" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="104" y="156" width="28" height="32" fill="{c1}" stroke="{S}" stroke-width="7"/><rect x="148" y="156" width="28" height="32" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<rect x="336" y="156" width="28" height="32" fill="{c1}" stroke="{S}" stroke-width="7"/><rect x="380" y="156" width="28" height="32" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<path d="M188,386 L188,308 A68,68 0 0,1 324,308 L324,386 Z" fill="{S}"/>',
            f'<circle cx="142" cy="264" r="14" fill="{c3}" stroke="{S}" stroke-width="5"/><circle cx="370" cy="264" r="14" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<polygon points="204,218 242,232 212,242" fill="#facc15"/><polygon points="308,218 270,232 300,242" fill="#facc15"/>',
        ]
    elif dex == 771:  # Pyukumuku: round dark sea cucumber + 6 bright pink spikes + white X-mouth
        s += [
            f'<circle cx="196" cy="168" r="24" fill="{c2}" stroke="{S}" stroke-width="7"/><circle cx="256" cy="148" r="24" fill="{c2}" stroke="{S}" stroke-width="7"/><circle cx="316" cy="168" r="24" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="256" cy="284" rx="116" ry="92" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="222" cy="264" r="12" fill="{c2}"/><circle cx="290" cy="264" r="12" fill="{c2}"/>',
            f'<path d="M236,296 L276,326 M276,296 L236,326" stroke="{c3}" stroke-width="10" stroke-linecap="round"/>',
        ]
    elif dex == 772:  # Type: Null: heavy bolted chimera beast wearing boxy brown/silver restraint helmet + green side bolts
        s += [
            f'<path d="M336,306 L422,256 L402,326 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="268" cy="316" rx="98" ry="68" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="192" y="352" width="32" height="62" rx="10" fill="{c1}" stroke="{S}" stroke-width="8"/><rect x="312" y="352" width="32" height="62" rx="10" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="184" y="226" width="84" height="42" rx="12" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="212,136 226,68 256,136" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="152" y="132" width="136" height="106" rx="18" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="152" cy="184" r="20" fill="{c3}" stroke="{S}" stroke-width="6"/><circle cx="288" cy="184" r="20" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<rect x="176" y="168" width="88" height="26" rx="6" fill="{S}"/>',
            f'<circle cx="204" cy="181" r="9" fill="{eye}"/><circle cx="236" cy="181" r="9" fill="{eye}"/>',
        ]
    elif dex == 773:  # Silvally: liberated radiant chimera + tall sweeping white crescent plume + glowing cyan RKS disc
        s += [
            f'<path d="M336,312 Q428,274 434,204 Q388,242 356,286" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="262" cy="318" rx="94" ry="64" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="192" y="352" width="28" height="64" rx="10" fill="{c2}" stroke="{S}" stroke-width="8"/><rect x="304" y="352" width="28" height="64" rx="10" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M216,156 Q246,64 318,96 Q278,146 276,184 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="222" cy="192" rx="64" ry="54" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="204" r="18" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<polygon points="184,182 214,194 188,202" fill="{eye}"/>',
            f'<path d="M188,248 Q228,274 274,248" fill="none" stroke="{c1}" stroke-width="22" stroke-linecap="round"/>',
        ]
    elif dex == 774:  # Minior: 5-pointed pastel star-meteorite core
        s += [
            f'<polygon points="256,112 292,204 392,204 312,264 342,364 256,304 170,364 200,264 120,204 220,204" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<circle cx="226" cy="242" r="12" fill="{eye}"/><circle cx="286" cy="242" r="12" fill="{eye}"/>',
        ]
    elif dex == 775:  # Komala: sleepy gray koala clinging to wooden log pillow + big fluffy ears
        s += [
            f'<circle cx="156" cy="182" r="46" fill="{c1}" stroke="{S}" stroke-width="9"/><circle cx="356" cy="182" r="46" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="136" y="296" width="240" height="78" rx="34" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="216" r="78" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="232" rx="22" ry="28" fill="{S}"/>',
        ]
    elif dex == 776:  # Turtonator: explosive volcano tortoise + spiked crimson-yellow mine carapace
        s += [
            f'<polygon points="256,96 368,162 386,316 256,396 126,316 144,162" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="246" r="56" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="228" cy="242" r="12" fill="{c3}"/><circle cx="284" cy="242" r="12" fill="{c3}"/>',
        ]
    elif dex == 777:  # Togedemaru: round silver hedgehog ball + yellow triangle fur marks + lightning tail
        s += [
            f'<circle cx="256" cy="264" r="116" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="156,226 196,246 156,266" fill="{c2}"/><polygon points="356,226 316,246 356,266" fill="{c2}"/>',
            f'<circle cx="222" cy="242" r="12" fill="{eye}"/><circle cx="290" cy="242" r="12" fill="{eye}"/>',
        ]
    elif dex == 778:  # Mimikyu: crooked rag-cloth Pikachu disguise + bent ear + scrawled crayon eyes + glowing eyes under hem
        s += [
            f'<polygon points="212,172 174,84 242,158" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="290,158 376,126 312,186" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M164,256 L146,386 L204,364 L256,396 L308,364 L366,386 L348,256 Z" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="204" r="68" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="226" cy="204" r="12" fill="{c2}"/><circle cx="286" cy="204" r="12" fill="{c2}"/>',
            f'<circle cx="198" cy="226" r="14" fill="{c3}"/><circle cx="314" cy="226" r="14" fill="{c3}"/>',
            f'<circle cx="236" cy="316" r="9" fill="#facc15"/><circle cx="276" cy="316" r="9" fill="#facc15"/>',
        ]
    elif dex == 779:  # Bruxish: psychedelic tropical triggerfish + huge gnashing teeth + floral head orb
        s += [
            f'<ellipse cx="256" cy="264" rx="136" ry="92" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M184,212 Q256,162 328,212" fill="none" stroke="{c2}" stroke-width="24"/>',
            f'<rect x="136" y="276" width="76" height="32" rx="8" fill="#fff" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="196" cy="236" r="14" fill="{c3}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 780:  # Drampa: kindly cloud-bearded grandpa dragon + fluffy white brows + seafoam neck
        s += [
            f'<ellipse cx="256" cy="316" rx="108" ry="86" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="186" r="74" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M188,162 Q226,136 248,168 M324,162 Q286,136 264,168" fill="none" stroke="{c3}" stroke-width="16" stroke-linecap="round"/>',
            f'<circle cx="226" cy="186" r="12" fill="{eye}"/><circle cx="286" cy="186" r="12" fill="{eye}"/>',
        ]
    elif dex == 781:  # Dhelmise: ghost-kelp haunted ship anchor + wooden helm wheel + glowing compass eye
        s += [
            f'<circle cx="256" cy="236" r="108" fill="none" stroke="{c1}" stroke-width="24"/>',
            f'<path d="M148,336 Q256,426 364,336" fill="none" stroke="{c2}" stroke-width="26" stroke-linecap="round"/>',
            f'<circle cx="256" cy="236" r="46" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="236" r="18" fill="{eye}"/>',
        ]
    elif dex == 782:  # Jangmo-o: small quadrupedal baby dragon + oversized golden heart forehead plate + curled tail
        s += [
            f'<path d="M332,332 C406,326 416,264 374,246" fill="none" stroke="{c1}" stroke-width="22" stroke-linecap="round"/>',
            f'<ellipse cx="268" cy="322" rx="86" ry="58" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="196" y="352" width="28" height="58" rx="12" fill="{c1}" stroke="{S}" stroke-width="8"/><rect x="308" y="352" width="28" height="58" rx="12" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="204" cy="222" r="58" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M196,184 C162,138 118,156 132,196 C144,226 184,234 196,246 C208,234 248,226 260,196 C274,156 230,138 196,184 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="176" cy="232" r="10" fill="{eye}"/><circle cx="222" cy="232" r="10" fill="{eye}"/>',
        ]
    elif dex == 783:  # Hakamo-o: agile bipedal fighting dragon + layered golden-red armored forearm gauntlets + crest
        s += [
            f'<polygon points="184,264 96,216 116,306 188,308" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="328,264 416,216 396,306 324,308" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="104,236 146,256 122,292" fill="{c3}"/><polygon points="408,236 366,256 390,292" fill="{c3}"/>',
            f'<ellipse cx="256" cy="316" rx="76" ry="84" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="256,84 298,142 256,196 214,142" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="186" r="56" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="222,176 248,188 228,196" fill="{c3}"/><polygon points="290,176 264,188 284,196" fill="{c3}"/>',
            f'<rect x="206" y="376" width="32" height="44" rx="12" fill="{c1}" stroke="{S}" stroke-width="8"/><rect x="274" y="376" width="32" height="44" rx="12" fill="{c1}" stroke="{S}" stroke-width="8"/>',
        ]
    elif dex == 784:  # Kommo-o: towering armored war-chief dragon + cascading golden shield-scale headdress + spiked gauntlets
        s += [
            f'<polygon points="256,64 134,142 152,256 256,226 360,256 378,142" fill="{c2}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="256,88 164,152 178,224 256,204 334,224 348,152" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<circle cx="102" cy="284" r="46" fill="{c2}" stroke="{S}" stroke-width="9"/><circle cx="410" cy="284" r="46" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="322" rx="96" ry="88" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="196,266 316,266 296,356 216,356" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<line x1="206" y1="308" x2="306" y2="308" stroke="{c3}" stroke-width="12"/>',
            f'<circle cx="256" cy="186" r="54" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="222,178 248,190 228,198" fill="{eye}"/><polygon points="290,178 264,190 284,198" fill="{eye}"/>',
        ]
    elif dex == 785:  # Tapu Koko: electric rooster-totem guardian + tall spiky mohawk + triangular bird-beak arm shields
        s += [
            f'<polygon points="256,58 212,118 176,94 202,162 310,162 336,94 300,118" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="184,186 58,256 174,358" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="328,186 454,256 338,358" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polyline points="98,256 132,238 124,274 156,258" fill="none" stroke="{c2}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<polyline points="414,256 380,238 388,274 356,258" fill="none" stroke="{c2}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<polygon points="256,158 318,222 288,364 256,406 224,364 194,222" fill="{c3}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="218,216 248,232 222,242" fill="{eye}"/><polygon points="294,216 264,232 290,242" fill="{eye}"/>',
            f'<path d="M226,282 L256,304 L286,282" fill="none" stroke="{c1}" stroke-width="9" stroke-linecap="round"/>',
        ]
    elif dex == 786:  # Tapu Lele: butterfly-chrysalis guardian + curled antennae + scalloped pink seashell-wing cocoon gown
        s += [
            f'<path d="M236,126 Q204,66 176,96 M276,126 Q308,66 336,96" fill="none" stroke="{c1}" stroke-width="12" stroke-linecap="round"/>',
            f'<path d="M212,246 C108,216 74,344 166,402 L256,386 Z" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<path d="M300,246 C404,216 438,344 346,402 L256,386 Z" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<circle cx="154" cy="316" r="22" fill="{c3}" stroke="{S}" stroke-width="6"/><circle cx="358" cy="316" r="22" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="256" cy="242" rx="64" ry="86" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M188,196 C188,118 324,118 324,196 Z" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="228" cy="216" r="15" fill="{eye}" stroke="{S}" stroke-width="4"/><circle cx="284" cy="216" r="15" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="256" cy="296" r="16" fill="{c3}"/>',
        ]
    elif dex == 787:  # Tapu Bulu: hulking bull-totem guardian + sweeping golden horns + nose-ring + wooden bull shields + cowbell tail
        s += [
            f'<path d="M196,158 C126,144 98,92 146,66 C158,108 186,122 216,126" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M316,158 C386,144 414,92 366,66 C354,108 326,122 296,126" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<rect x="74" y="196" width="94" height="156" rx="22" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="344" y="196" width="94" height="156" rx="22" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<line x1="94" y1="246" x2="148" y2="246" stroke="{c2}" stroke-width="12"/><line x1="364" y1="246" x2="418" y2="246" stroke="{c2}" stroke-width="12"/>',
            f'<ellipse cx="256" cy="242" rx="84" ry="96" fill="{c3}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="284" r="24" fill="none" stroke="{c2}" stroke-width="12"/>',
            f'<polygon points="240,348 272,348 286,406 226,406" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="226" cy="222" r="13" fill="{eye}"/><circle cx="286" cy="222" r="13" fill="{eye}"/>',
        ]
    elif dex == 788:  # Tapu Fini: serene swordfish-mermaid guardian + swept hair fin + twin curved swordfish prow shells
        s += [
            f'<path d="M216,136 C116,146 68,266 138,376 L216,356 C168,286 176,204 226,176 Z" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<path d="M296,136 C396,146 444,266 374,376 L296,356 C344,286 336,204 286,176 Z" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<path d="M126,256 Q146,296 168,332 M386,256 Q366,296 344,332" fill="none" stroke="{c2}" stroke-width="14" stroke-linecap="round"/>',
            f'<polygon points="256,64 216,156 296,156" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M204,196 C204,156 308,156 308,196 L286,396 L226,396 Z" fill="{c3}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<path d="M222,276 L256,304 L290,276 M226,326 L256,352 L286,326" fill="none" stroke="{c2}" stroke-width="10" stroke-linecap="round"/>',
            f'<polygon points="222,208 248,218 228,226" fill="{eye}"/><polygon points="290,208 264,218 284,226" fill="{eye}"/>',
        ]
    elif dex == 789:  # Cosmog: fluffy buoyant nebula-gas cloud puff + golden crescent ears + starry face
        s += [
            f'<circle cx="144" cy="242" r="68" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="368" cy="242" r="68" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="196" cy="186" r="56" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="316" cy="186" r="56" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="264" r="88" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="264" rx="58" ry="44" fill="{S}"/>',
            f'<path d="M188,222 Q204,186 226,216 M324,222 Q308,186 286,216" fill="none" stroke="{c3}" stroke-width="12" stroke-linecap="round"/>',
            f'<circle cx="232" cy="256" r="11" fill="{c3}"/><circle cx="280" cy="256" r="11" fill="{c3}"/>',
            f'<circle cx="212" cy="276" r="8" fill="{eye}"/><circle cx="300" cy="276" r="8" fill="{eye}"/>',
        ]
    elif dex == 790:  # Cosmoem: dense geometric golden celestial cocoon + 4 compass fins + faceted blue-purple star core
        s += [
            f'<polygon points="164,164 84,84 196,136" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="348,164 428,84 316,136" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="164,348 84,428 196,376" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="348,348 428,428 316,376" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="256" r="116" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="256,158 344,256 256,354 168,256" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="256,196 306,256 256,316 206,256" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<rect x="224" y="246" width="22" height="16" rx="4" fill="{eye}"/><rect x="266" y="246" width="22" height="16" rx="4" fill="{eye}"/>',
        ]
    elif dex == 791:  # Solgaleo: radiant white solar lion + blazing starburst compass mane + starry visor
        s += [
            f'<polygon points="256,64 296,142 386,126 346,204 406,264 326,296 256,336 186,296 106,264 166,204 126,126 216,142" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="326" rx="92" ry="74" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="196" r="64" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="206" y="162" width="100" height="36" rx="14" fill="#1e293b"/>',
            f'<circle cx="232" cy="180" r="10" fill="{eye}"/><circle cx="280" cy="180" r="10" fill="{eye}"/>',
        ]
    elif dex == 792:  # Lunala: cosmic crescent-moon bat + vast starry night-sky wings + golden moon halo
        s += [
            f'<path d="M256,116 C116,116 58,246 118,356 C176,306 222,316 256,356 C290,316 336,306 394,356 C454,246 396,116 256,116 Z" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M136,156 Q256,74 376,156" fill="none" stroke="{c2}" stroke-width="20" stroke-linecap="round"/>',
            f'<circle cx="256" cy="226" r="56" fill="{c3}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="232" cy="222" r="12" fill="{eye}"/><circle cx="280" cy="222" r="12" fill="{eye}"/>',
        ]
    elif dex == 793:  # Nihilego: glass jellyfish parasite + wide translucent bell hat + flowing lacy tentacles
        s += [
            f'<path d="M168,264 Q148,376 176,416 M226,276 L216,422 M286,276 L296,422 M344,264 Q364,376 336,416" fill="none" stroke="{c2}" stroke-width="18" stroke-linecap="round"/>',
            f'<path d="M98,256 C98,108 414,108 414,256 Q256,296 98,256 Z" fill="{c1}" stroke="{S}" stroke-width="10" opacity="0.92"/>',
            f'<path d="M126,226 Q256,256 386,226" fill="none" stroke="{c3}" stroke-width="12"/>',
            f'<circle cx="222" cy="186" r="10" fill="{c3}"/><circle cx="290" cy="186" r="10" fill="{c3}"/>',
        ]
    elif dex == 794:  # Buzzwole: hyper-muscular crimson mosquito titan + colossal flexed biceps + needle proboscis
        s += [
            f'<circle cx="116" cy="242" r="64" fill="{c1}" stroke="{S}" stroke-width="10"/><circle cx="396" cy="242" r="64" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="116" cy="242" rx="34" ry="22" fill="{c2}"/><ellipse cx="396" cy="242" rx="34" ry="22" fill="{c2}"/>',
            f'<ellipse cx="256" cy="296" rx="96" ry="96" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="168" r="52" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="246,192 256,264 266,192" fill="#e2e8f0" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="232" cy="162" r="12" fill="{eye}"/><circle cx="280" cy="162" r="12" fill="{eye}"/>',
        ]
    elif dex == 795:  # Pheromosa: slender pearlescent cockroach beauty + sweeping gossamer veil + long golden antennae
        s += [
            f'<path d="M236,136 Q146,54 96,104 M276,136 Q366,54 416,104" fill="none" stroke="{c3}" stroke-width="10" stroke-linecap="round"/>',
            f'<path d="M188,162 C116,246 116,386 196,416 L256,368 L316,416 C396,386 396,246 324,162 Z" fill="{c1}" stroke="{S}" stroke-width="9" opacity="0.9"/>',
            f'<ellipse cx="256" cy="296" rx="38" ry="86" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="158" r="46" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="236" cy="158" r="11" fill="{eye}"/><circle cx="276" cy="158" r="11" fill="{eye}"/>',
        ]
    elif dex == 796:  # Xurkitree: bundled black electrical-cable creature + glowing white spiky starburst head + zip-tie bands
        s += [
            f'<path d="M188,246 L96,196 M188,296 L88,336 M324,246 L416,196 M324,296 L424,336" stroke="{c1}" stroke-width="22" stroke-linecap="round"/>',
            f'<rect x="216" y="216" width="80" height="176" rx="34" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="210" y="264" width="92" height="18" rx="6" fill="{c3}"/><rect x="210" y="316" width="92" height="18" rx="6" fill="{c3}"/>',
            f'<polygon points="256,64 286,126 356,116 306,168 346,222 276,204 256,246 236,204 166,222 206,168 156,116 226,126" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
        ]
    elif dex == 797:  # Celesteela: bamboo princess rocket-ship colossus + twin floating thruster arms + wide layered gown
        s += [
            f'<rect x="74" y="136" width="64" height="236" rx="28" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="374" y="136" width="64" height="236" rx="28" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="256,176 154,406 358,406" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="256,64 212,176 300,176" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="148" r="24" fill="{c3}" stroke="{S}" stroke-width="6"/>',
        ]
    elif dex == 798:  # Kartana: razor-sharp folded white origami samurai + orange inner blade facets
        s += [
            f'<polygon points="256,68 336,168 256,246 176,168" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="176,226 68,264 176,306" fill="{c1}" stroke="{S}" stroke-width="9"/><polygon points="336,226 444,264 336,306" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="256,226 326,386 256,336 186,386" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="256,146 286,186 256,226 226,186" fill="{c3}"/>',
        ]
    elif dex == 799:  # Guzzlord: colossal abyssal glutton + giant cavernous toothed belly-maw + pincer tongues
        s += [
            f'<ellipse cx="256" cy="284" rx="146" ry="126" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="306" rx="108" ry="74" fill="{eye}" stroke="{c2}" stroke-width="14"/>',
            f'<polygon points="184,264 206,306 228,264" fill="{c2}"/><polygon points="284,264 306,306 328,264" fill="{c2}"/>',
            f'<circle cx="256" cy="148" r="46" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="236" cy="146" r="12" fill="{c3}"/><circle cx="276" cy="146" r="12" fill="{c3}"/>',
        ]
    elif dex == 800:  # Necrozma: jagged obsidian prism creature + huge crystalline claw arms + multicolor prism visor
        s += [
            f'<polygon points="168,246 58,156 96,336 184,306" fill="{c1}" stroke="{S}" stroke-width="10"/><polygon points="344,246 454,156 416,336 328,306" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="256,74 356,186 316,386 196,386 156,186" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="196,176 236,156 236,216 196,196" fill="{c2}"/><polygon points="242,156 270,156 270,216 242,216" fill="{c3}"/><polygon points="276,156 316,176 316,196 276,216" fill="{eye}"/>',
        ]
    elif dex == 803:  # Poipole: cheeky purple alien dragon-sprite + tall venom-needle head crest + bright cyan eyes
        s += [
            f'<polygon points="222,148 256,58 290,148" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="316" rx="68" ry="74" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="196" r="72" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="222" cy="192" r="18" fill="{c3}" stroke="{S}" stroke-width="5"/><circle cx="290" cy="192" r="18" fill="{c3}" stroke="{S}" stroke-width="5"/>',
        ]
    elif dex == 804:  # Naganadel: winged neon-venom wyvern wasp + huge magenta stinger abdomen + swept purple wings
        s += [
            f'<polygon points="176,226 58,126 108,296 196,264" fill="{c2}" stroke="{S}" stroke-width="9"/><polygon points="336,226 454,126 404,296 316,264" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="336" rx="86" ry="74" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="236,148 256,74 276,148" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="186" r="56" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="232" cy="182" r="13" fill="{eye}"/><circle cx="280" cy="182" r="13" fill="{eye}"/>',
        ]
    elif dex == 805:  # Stakataka: living stone-brick fortress cube studded with glowing cyan eyes
        s += [
            f'<rect x="126" y="136" width="260" height="236" rx="16" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<line x1="126" y1="212" x2="386" y2="212" stroke="{S}" stroke-width="8"/><line x1="126" y1="292" x2="386" y2="292" stroke="{S}" stroke-width="8"/>',
            f'<line x1="212" y1="136" x2="212" y2="372" stroke="{S}" stroke-width="8"/><line x1="300" y1="136" x2="300" y2="372" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="168" cy="174" r="12" fill="{c2}"/><circle cx="256" cy="174" r="14" fill="{c2}"/><circle cx="344" cy="174" r="12" fill="{c2}"/>',
            f'<circle cx="168" cy="252" r="14" fill="{c2}"/><circle cx="256" cy="252" r="16" fill="{c2}"/><circle cx="344" cy="252" r="14" fill="{c2}"/>',
        ]
    elif dex == 806:  # Blacephalon: firework jester + floating spotted exploding lollipop head + ruffled collar
        s += [
            f'<polygon points="256,246 156,396 356,396" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="184,256 256,284 328,256 256,226" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="148" r="82" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="212" cy="116" r="18" fill="{c2}"/><circle cx="300" cy="116" r="18" fill="{c3}"/>',
            f'<circle cx="222" cy="168" r="16" fill="{c3}"/><circle cx="290" cy="168" r="16" fill="{c2}"/>',
            f'<circle cx="256" cy="148" r="14" fill="{eye}"/>',
        ]
    elif dex == 801:  # Magearna: clockwork Poké-Ball dress automaton + golden gear crown + bunny ears
        s += [
            f'<ellipse cx="196" cy="112" rx="22" ry="56" transform="rotate(-18 196 112)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="316" cy="112" rx="22" ry="56" transform="rotate(18 316 112)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="316" r="96" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<line x1="160" y1="316" x2="352" y2="316" stroke="{c2}" stroke-width="16"/>',
            f'<circle cx="256" cy="316" r="22" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="256" cy="176" r="56" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="232" cy="176" r="12" fill="{eye}"/><circle cx="280" cy="176" r="12" fill="{eye}"/>',
        ]
    elif dex == 802:  # Marshadow: compact shadow martial-arts wraith + glowing green/orange fighting aura eyes
        s += [
            f'<ellipse cx="256" cy="316" rx="76" ry="78" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="196" r="74" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="224" cy="196" r="18" fill="{c3}" stroke="{S}" stroke-width="4"/><circle cx="288" cy="196" r="18" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="224" cy="196" r="8" fill="{c2}"/><circle cx="288" cy="196" r="8" fill="{c2}"/>',
        ]
    elif dex == 807:  # Zeraora: electric thunder-cat warrior + cyan lightning tufts + spiky golden fur
        s += [
            f'<polygon points="184,158 148,74 226,136" fill="{c1}" stroke="{S}" stroke-width="8"/><polygon points="328,158 364,74 286,136" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="316" rx="84" ry="88" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="212,246 300,246 256,336" fill="{c1}"/>',
            f'<circle cx="256" cy="182" r="62" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="228" cy="178" r="13" fill="{c3}"/><circle cx="284" cy="178" r="13" fill="{c3}"/>',
        ]
    elif dex == 808:  # Meltan: whimsical tiny liquid-mercury blob + red wire tail + oversized golden hex-nut head
        s += [
            f'<path d="M312,356 C386,368 416,312 378,286" fill="none" stroke="{c3}" stroke-width="16" stroke-linecap="round"/>',
            f'<path d="M174,386 C168,306 206,276 256,276 C306,276 344,306 338,386 Q296,406 256,392 Q216,406 174,386 Z" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="256,88 352,144 352,248 256,304 160,248 160,144" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="196" r="52" fill="{S}"/><circle cx="256" cy="196" r="24" fill="#f8fafc"/><circle cx="256" cy="196" r="11" fill="{eye}"/>',
        ]
    elif dex == 809:  # Melmetal: colossal liquid-metal golem + massive golden hex-nut fists + chest nut core + red waist cables
        s += [
            f'<polygon points="104,242 152,270 152,326 104,354 56,326 56,270" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="408,242 456,270 456,326 408,354 360,326 360,270" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M148,226 C148,162 364,162 364,226 L342,396 L170,396 Z" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<path d="M174,342 Q256,368 338,342" fill="none" stroke="{c3}" stroke-width="18" stroke-linecap="round"/>',
            f'<polygon points="256,242 296,264 296,308 256,330 216,308 216,264" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="256,78 318,114 318,186 256,222 194,186 194,114" fill="{c2}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="150" r="34" fill="{S}"/><circle cx="256" cy="150" r="16" fill="#f8fafc"/><circle cx="256" cy="150" r="7" fill="{eye}"/>',
        ]

    return [x for x in s if x]
