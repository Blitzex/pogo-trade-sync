"""Bespoke stylized-geometric SVG creature specs for Johto #152-#200 + regional forms."""
from __future__ import annotations
from typing import Dict, List

SPECIES_BATCH_152_200: Dict[int, dict] = {
    152: {"n": "Chikorita",  "np": ("#1f3820","#bef264","#22c55e","#16a34a","#dc2626"), "sp": ("#383118","#fde047","#ea580c","#c2410c","#dc2626"), "sc": 0.90},
    153: {"n": "Bayleef",    "np": ("#26381c","#fde047","#22c55e","#16a34a","#dc2626"), "sp": ("#3a2d16","#facc15","#ea580c","#c2410c","#dc2626"), "sc": 0.95},
    154: {"n": "Meganium",   "np": ("#1f3822","#84cc16","#f472b6","#facc15","#eab308"), "sp": ("#382e18","#d9b64c","#ef4444","#fde047","#facc15"), "sc": 1.00},
    155: {"n": "Cyndaquil",  "np": ("#242b38","#1e586e","#fef3c7","#f97316","#dc2626"), "sp": ("#38241c","#9a4a2c","#fef3c7","#f97316","#dc2626"), "sc": 0.90},
    156: {"n": "Quilava",    "np": ("#222b38","#1e586e","#fef3c7","#f97316","#dc2626"), "sp": ("#38221c","#a8462c","#fef3c7","#f97316","#dc2626"), "sc": 0.95},
    157: {"n": "Typhlosion", "np": ("#202938","#1e4e6e","#fef3c7","#f97316","#dc2626"), "sp": ("#38201c","#993b24","#fef3c7","#f97316","#dc2626"), "sc": 1.00},
    158: {"n": "Totodile",   "np": ("#162f42","#38bdf8","#fef08a","#dc2626","#1e293b"), "sp": ("#163834","#2dd4bf","#fef08a","#2563eb","#1e293b"), "sc": 0.90},
    159: {"n": "Croconaw",   "np": ("#162d42","#0ea5e9","#fef08a","#dc2626","#1e293b"), "sp": ("#163834","#14b8a6","#fef08a","#2563eb","#1e293b"), "sc": 0.95},
    160: {"n": "Feraligatr", "np": ("#152842","#2563eb","#fef08a","#dc2626","#1e293b"), "sp": ("#153834","#0d9488","#fef08a","#3b82f6","#1e293b"), "sc": 1.00},
    161: {"n": "Sentret",    "np": ("#36281c","#b87943","#fef3c7","#78350f","#1e293b"), "sp": ("#382f1a","#eab308","#fef9c3","#ca8a04","#1e293b"), "sc": 0.90},
    162: {"n": "Furret",     "np": ("#382b1e","#fef3c7","#b87943","#78350f","#1e293b"), "sp": ("#3d2434","#fce7f3","#f472b6","#db2777","#1e293b"), "sc": 0.97},
    163: {"n": "Hoothoot",   "np": ("#36281a","#b87943","#fef3c7","#1e293b","#dc2626"), "sp": ("#3a3116","#eab308","#fef9c3","#78350f","#dc2626"), "sc": 0.91},
    164: {"n": "Noctowl",    "np": ("#36271a","#a86938","#fef3c7","#1e293b","#dc2626"), "sp": ("#3a3014","#eab308","#fef9c3","#78350f","#dc2626"), "sc": 0.98},
    165: {"n": "Ledyba",     "np": ("#3d1d1c","#ef4444","#fef3c7","#1e293b","#facc15"), "sp": ("#3d2514","#f97316","#fef3c7","#1e293b","#facc15"), "sc": 0.90},
    166: {"n": "Ledian",     "np": ("#3d1c1c","#dc2626","#fef3c7","#1e293b","#facc15"), "sp": ("#3d2414","#f97316","#fef3c7","#1e293b","#facc15"), "sc": 0.96},
    167: {"n": "Spinarak",   "np": ("#1e3820","#4ade80","#facc15","#1e293b","#dc2626"), "sp": ("#162f42","#38bdf8","#f472b6","#1e293b","#dc2626"), "sc": 0.90},
    168: {"n": "Ariados",    "np": ("#3d1e1c","#ef4444","#facc15","#7e22ce","#1e293b"), "sp": ("#2e1c3d","#a855f7","#f472b6","#38bdf8","#1e293b"), "sc": 0.97},
    169: {"n": "Crobat",     "np": ("#2a193d","#7e22ce","#38bdf8","#facc15","#dc2626"), "sp": ("#3d2034","#ec4899","#4ade80","#facc15","#dc2626"), "sc": 1.00},
    170: {"n": "Chinchou",   "np": ("#162845","#2563eb","#facc15","#fef08a","#1e293b"), "sp": ("#182d45","#38bdf8","#4ade80","#bef264","#1e293b"), "sc": 0.91},
    171: {"n": "Lanturn",    "np": ("#162a45","#2563eb","#fef08a","#facc15","#dc2626"), "sp": ("#242045","#6366f1","#fef08a","#facc15","#dc2626"), "sc": 0.98},
    172: {"n": "Pichu",      "np": ("#3a3216","#fef08a","#1e293b","#f472b6","#0f172a"), "sp": ("#3a2e14","#facc15","#1e293b","#f472b6","#0f172a"), "sc": 0.88},
    173: {"n": "Cleffa",     "np": ("#3d2433","#f9a8d4","#78350f","#fce7f3","#1e293b"), "sp": ("#263828","#fbcfe8","#22c55e","#dcfce7","#1e293b"), "sc": 0.88},
    174: {"n": "Igglybuff",  "np": ("#3d2434","#f9a8d4","#fdf2f8","#dc2626","#ef4444"), "sp": ("#36223d","#f5c2e7","#fae8ff","#dc2626","#ef4444"), "sc": 0.88},
    175: {"n": "Togepi",     "np": ("#383124","#f8fafc","#fef3c7","#dc2626","#2563eb"), "sp": ("#382e24","#f8fafc","#fde68a","#2563eb","#dc2626"), "sc": 0.88},
    176: {"n": "Togetic",    "np": ("#2e3038","#f8fafc","#dc2626","#2563eb","#1e293b"), "sp": ("#363024","#fef9c3","#2563eb","#dc2626","#1e293b"), "sc": 0.94},
    177: {"n": "Natu",       "np": ("#1c3822","#22c55e","#dc2626","#facc15","#1e293b"), "sp": ("#26381c","#84cc16","#f97316","#facc15","#1e293b"), "sc": 0.90},
    178: {"n": "Xatu",       "np": ("#1c3822","#22c55e","#facc15","#dc2626","#f8fafc"), "sp": ("#25381c","#84cc16","#f97316","#ef4444","#f8fafc"), "sc": 0.98},
    179: {"n": "Mareep",     "np": ("#38321c","#fef3c7","#2563eb","#f97316","#1e293b"), "sp": ("#3d2234","#f9a8d4","#2563eb","#f97316","#1e293b"), "sc": 0.91},
    180: {"n": "Flaaffy",    "np": ("#3d2434","#f472b6","#f8fafc","#38bdf8","#1e293b"), "sp": ("#3d2638","#f9a8d4","#f8fafc","#4ade80","#1e293b"), "sc": 0.95},
    181: {"n": "Ampharos",   "np": ("#3a3114","#facc15","#1e293b","#dc2626","#f8fafc"), "sp": ("#382038","#f472b6","#1e293b","#38bdf8","#f8fafc"), "sc": 1.00},
    182: {"n": "Bellossom",  "np": ("#1e3822","#4ade80","#dc2626","#facc15","#1e293b"), "sp": ("#2b1e3d","#a855f7","#ec4899","#facc15","#1e293b"), "sc": 0.94},
    183: {"n": "Marill",     "np": ("#162a45","#3b82f6","#f8fafc","#f472b6","#1e293b"), "sp": ("#1e3822","#22c55e","#f8fafc","#f472b6","#1e293b"), "sc": 0.91},
    184: {"n": "Azumarill",  "np": ("#162a45","#3b82f6","#f8fafc","#f472b6","#1e293b"), "sp": ("#3a3114","#facc15","#f8fafc","#f472b6","#1e293b"), "sc": 0.97},
    185: {"n": "Sudowoodo",  "np": ("#33281a","#9a5b32","#22c55e","#facc15","#1e293b"), "sp": ("#36301a","#ca8a04","#dc2626","#facc15","#1e293b"), "sc": 0.98},
    186: {"n": "Politoed",   "np": ("#1c3a22","#4ade80","#fef08a","#f472b6","#1e293b"), "sp": ("#162f42","#38bdf8","#f9a8d4","#f472b6","#1e293b"), "sc": 0.97},
    187: {"n": "Hoppip",     "np": ("#3d202e","#f472b6","#22c55e","#facc15","#1e293b"), "sp": ("#1e3822","#4ade80","#22c55e","#facc15","#1e293b"), "sc": 0.90},
    188: {"n": "Skiploom",   "np": ("#1e3a20","#4ade80","#facc15","#fef08a","#dc2626"), "sp": ("#3d2032","#f472b6","#fef08a","#facc15","#dc2626"), "sc": 0.93},
    189: {"n": "Jumpluff",   "np": ("#182a45","#3b82f6","#fef3c7","#facc15","#dc2626"), "sp": ("#3d2034","#f472b6","#fef3c7","#4ade80","#dc2626"), "sc": 0.97},
    190: {"n": "Aipom",      "np": ("#2b1e3d","#9333ea","#fef3c7","#c084fc","#1e293b"), "sp": ("#3d2034","#ec4899","#fef3c7","#f9a8d4","#1e293b"), "sc": 0.92},
    191: {"n": "Sunkern",    "np": ("#383116","#facc15","#78350f","#22c55e","#1e293b"), "sp": ("#3a2e16","#eab308","#92400e","#4ade80","#1e293b"), "sc": 0.88},
    192: {"n": "Sunflora",   "np": ("#383214","#facc15","#22c55e","#15803d","#1e293b"), "sp": ("#3a2a14","#f59e0b","#4ade80","#16a34a","#1e293b"), "sc": 0.96},
    193: {"n": "Yanma",      "np": ("#3d1d1c","#ef4444","#4ade80","#e0f2fe","#1e293b"), "sp": ("#162f42","#38bdf8","#4ade80","#e0f2fe","#1e293b"), "sc": 0.94},
    194: {"n": "Wooper",     "np": ("#162f42","#38bdf8","#a855f7","#1d4ed8","#1e293b"), "sp": ("#3d2434","#f472b6","#a855f7","#db2777","#1e293b"), "sc": 0.90},
    195: {"n": "Quagsire",   "np": ("#162f42","#38bdf8","#1d4ed8","#60a5fa","#1e293b"), "sp": ("#34203d","#c084fc","#7e22ce","#e9d5ff","#1e293b"), "sc": 0.98},
    196: {"n": "Espeon",     "np": ("#33203d","#c084fc","#e9d5ff","#dc2626","#7e22ce"), "sp": ("#1e3a20","#4ade80","#bbf7d0","#dc2626","#15803d"), "sc": 0.98},
    197: {"n": "Umbreon",    "np": ("#1b1d26","#1e293b","#facc15","#334155","#dc2626"), "sp": ("#182438","#1e293b","#38bdf8","#334155","#facc15"), "sc": 0.98},
    198: {"n": "Murkrow",    "np": ("#1b2236","#1e293b","#facc15","#dc2626","#f8fafc"), "sp": ("#2e1c3d","#7e22ce","#facc15","#ec4899","#f8fafc"), "sc": 0.93},
    199: {"n": "Slowking",   "np": ("#3b2232","#f472b6","#cbd5e1","#dc2626","#f8fafc"), "sp": ("#2e1e40","#a855f7","#cbd5e1","#38bdf8","#f8fafc"), "sc": 1.00},
    200: {"n": "Misdreavus", "np": ("#1c2a3b","#1e586e","#dc2626","#ec4899","#facc15"), "sp": ("#29381c","#84a942","#f97316","#a3e635","#facc15"), "sc": 0.94},
}

REGIONAL_OVERRIDES_152_200: Dict[str, dict] = {
    "f-157-hisui": {"np": ("#251d38","#334155","#fef3c7","#a855f7","#f43f5e"), "sp": ("#38201e","#993b24","#fef3c7","#f97316","#facc15")},
    "f-194-paldea": {"np": ("#2e241c","#78553a","#a855f7","#334155","#1e293b"), "sp": ("#242438","#6366f1","#f472b6","#312e81","#1e293b")},
    "f-199-galar": {"np": ("#281838","#7e22ce","#cbd5e1","#a855f7","#38bdf8"), "sp": ("#22332c","#38bdf8","#cbd5e1","#facc15","#dc2626")},
}


def build_body_152_200(dex: int, c1: str, c2: str, c3: str, eye: str) -> List[str]:
    S = "#0f172a"
    s: List[str] = []

    if dex == 152:  # Chikorita: pear-shaped lime sprout + sweeping emerald head leaf + bud necklace
        s += [
            f'<path d="M256,144 C264,74 368,66 394,136 C332,148 292,162 256,144 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="296" rx="92" ry="96" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="196" r="64" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="204" cy="252" r="14" fill="{c3}" stroke="{S}" stroke-width="5"/><circle cx="238" cy="264" r="14" fill="{c3}" stroke="{S}" stroke-width="5"/><circle cx="274" cy="264" r="14" fill="{c3}" stroke="{S}" stroke-width="5"/><circle cx="308" cy="252" r="14" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="228" cy="192" rx="11" ry="18" fill="{eye}" stroke="{S}" stroke-width="4"/><ellipse cx="284" cy="192" rx="11" ry="18" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            '<circle cx="225" cy="186" r="4" fill="#fff"/><circle cx="281" cy="186" r="4" fill="#fff"/>',
        ]
    elif dex == 153:  # Bayleef: yellow sauropod + curling head leaf + collar of curled green buds
        s += [
            f'<path d="M256,126 C284,66 374,78 386,142 C332,146 286,148 256,126 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="316" rx="92" ry="78" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="218" y="182" width="76" height="92" rx="34" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="166" r="56" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="256" rx="76" ry="26" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="232" cy="162" r="11" fill="{eye}"/><circle cx="280" cy="162" r="11" fill="{eye}"/>',
            f'<rect x="184" y="366" width="38" height="44" rx="12" fill="{c1}" stroke="{S}" stroke-width="8"/><rect x="290" y="366" width="38" height="44" rx="12" fill="{c1}" stroke="{S}" stroke-width="8"/>',
        ]
    elif dex == 154:  # Meganium: stately green dinosaur + huge pink hibiscus blossom collar + yellow stamens
        s += [
            f'<path d="M234,116 Q216,74 188,82 M278,116 Q296,74 324,82" fill="none" stroke="{c3}" stroke-width="9" stroke-linecap="round"/>',
            f'<ellipse cx="256" cy="322" rx="94" ry="74" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="252" rx="124" ry="44" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="252" rx="66" ry="22" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<rect x="220" y="164" width="72" height="84" rx="32" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="154" rx="54" ry="44" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="234" cy="150" r="10" fill="{eye}"/><circle cx="278" cy="150" r="10" fill="{eye}"/>',
            f'<rect x="184" y="366" width="38" height="44" rx="12" fill="{c1}" stroke="{S}" stroke-width="8"/><rect x="290" y="366" width="38" height="44" rx="12" fill="{c1}" stroke="{S}" stroke-width="8"/>',
        ]
    elif dex == 155:  # Cyndaquil: teal-and-cream echidna + spiky orange flame burst on back + squinting eyes
        s += [
            f'<polygon points="274,236 334,126 326,204 402,166 364,242 422,256 344,306" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="292,232 332,166 336,222 378,204 344,264" fill="{eye}"/>',
            f'<ellipse cx="242" cy="316" rx="88" ry="82" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M168,256 C192,164 316,174 332,276 C296,246 218,246 168,256 Z" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="184,232 126,256 184,284" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M196,238 Q216,226 236,238" fill="none" stroke="{S}" stroke-width="7" stroke-linecap="round"/>',
        ]
    elif dex == 156:  # Quilava: agile flame badger + blazing head crest & tail flames
        s += [
            f'<polygon points="214,148 256,74 282,126 322,94 316,158" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="324,274 416,216 392,296 426,326 336,342" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<rect x="158" y="236" width="184" height="114" rx="52" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M164,256 C188,184 324,184 344,256 Z" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="172,216 118,238 176,262" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="188,212 222,222 194,232" fill="{eye}"/>',
        ]
    elif dex == 157:  # Typhlosion: towering volcano badger + roaring collar of fire
        s += [
            f'<polygon points="134,218 166,112 214,166 256,78 298,166 346,112 378,218 332,262 180,262" fill="{c3}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="166,218 192,148 228,188 256,124 284,188 320,148 346,218" fill="{eye}"/>',
            f'<ellipse cx="256" cy="316" rx="94" ry="88" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="326" rx="64" ry="68" fill="{c2}"/>',
            f'<ellipse cx="256" cy="196" rx="64" ry="52" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="218" rx="48" ry="26" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<polygon points="212,184 244,194 218,204" fill="{eye}"/><polygon points="300,184 268,194 294,204" fill="{eye}"/>',
        ]
    elif dex == 158:  # Totodile: snappy cyan croc + yellow V-chest + red dorsal spikes + big grin
        s += [
            f'<polygon points="292,146 336,120 318,178 354,182 322,226" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<ellipse cx="248" cy="316" rx="78" ry="82" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="204,274 248,326 292,274 280,308 248,348 216,308" fill="{c2}"/>',
            f'<ellipse cx="248" cy="186" rx="74" ry="58" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M182,204 L314,204 L298,236 L198,236 Z" fill="#fff" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="216" cy="166" r="14" fill="{c3}" stroke="{S}" stroke-width="5"/><circle cx="280" cy="166" r="14" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="216" cy="166" r="5" fill="{eye}"/><circle cx="280" cy="166" r="5" fill="{eye}"/>',
        ]
    elif dex == 159:  # Croconaw: caveman croc + spotted cream pelt + crimson mohawk crest
        s += [
            f'<polygon points="236,126 256,74 276,126" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="312" rx="92" ry="88" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="184,256 328,256 312,366 200,366" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<circle cx="232" cy="296" r="10" fill="{c1}"/><circle cx="284" cy="316" r="12" fill="{c1}"/>',
            f'<ellipse cx="256" cy="182" rx="74" ry="56" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M188,202 L324,202 L308,232 L204,232 Z" fill="#fff" stroke="{S}" stroke-width="6"/>',
            f'<polygon points="208,162 244,174 214,184" fill="{c3}"/><polygon points="304,162 268,174 298,184" fill="{c3}"/>',
        ]
    elif dex == 160:  # Feraligatr: powerhouse cobalt alligator + crimson armor plates + massive jaws
        s += [
            f'<polygon points="224,116 242,74 256,112 270,74 288,116" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="312" rx="104" ry="92" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="196" y="256" width="120" height="122" rx="34" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="174,178 338,178 316,246 196,246" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="196,214 316,214 298,248 214,248" fill="#fff" stroke="{S}" stroke-width="6"/>',
            f'<polygon points="204,158 244,174 212,186" fill="{c3}" stroke="{S}" stroke-width="4"/><polygon points="308,158 268,174 300,186" fill="{c3}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 161:  # Sentret: alert lookout scout standing on striped brown tail + tall bunny ears
        s += [
            f'<ellipse cx="256" cy="364" rx="48" ry="52" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="216" y="346" width="80" height="16" rx="6" fill="{c3}"/>',
            f'<ellipse cx="204" cy="128" rx="24" ry="54" transform="rotate(-14 204 128)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="308" cy="128" rx="24" ry="54" transform="rotate(14 308 128)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="242" r="88" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="272" r="46" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="226" cy="212" r="11" fill="{eye}"/><circle cx="286" cy="212" r="11" fill="{eye}"/>',
            '<circle cx="223" cy="208" r="4" fill="#fff"/><circle cx="283" cy="208" r="4" fill="#fff"/>',
        ]
    elif dex == 162:  # Furret: long sinuous striped ferret looping gracefully
        s += [
            f'<path d="M148,366 C148,296 364,296 364,356 C364,404 204,404 204,354" fill="none" stroke="{c1}" stroke-width="58" stroke-linecap="round"/>',
            f'<path d="M256,336 L256,174" stroke="{c1}" stroke-width="76" stroke-linecap="round"/>',
            f'<rect x="218" y="218" width="76" height="22" rx="8" fill="{c2}"/><rect x="218" y="264" width="76" height="22" rx="8" fill="{c2}"/>',
            f'<ellipse cx="218" cy="122" rx="18" ry="30" fill="{c2}" stroke="{S}" stroke-width="7"/><ellipse cx="294" cy="122" rx="18" ry="30" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="162" r="52" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="234" cy="158" r="9" fill="{eye}"/><circle cx="278" cy="158" r="9" fill="{eye}"/>',
            f'<ellipse cx="256" cy="176" rx="10" ry="7" fill="#f472b6"/>',
        ]
    elif dex == 163:  # Hoothoot: round clock-owl + bold black clock-hand eyebrows + single perched foot
        s += [
            f'<line x1="256" y1="356" x2="256" y2="404" stroke="{c3}" stroke-width="12" stroke-linecap="round"/>',
            f'<path d="M226,404 L286,404" stroke="{c3}" stroke-width="10" stroke-linecap="round"/>',
            f'<circle cx="256" cy="252" r="108" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="296" rx="68" ry="48" fill="{c2}"/>',
            f'<circle cx="216" cy="222" r="28" fill="{eye}" stroke="{S}" stroke-width="7"/><circle cx="296" cy="222" r="28" fill="{eye}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="216" cy="222" r="10" fill="{S}"/><circle cx="296" cy="222" r="10" fill="{S}"/>',
            f'<path d="M186,184 L244,202 L256,126 L268,202 L326,184" fill="none" stroke="{c3}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<polygon points="244,244 268,244 256,268" fill="#f59e0b" stroke="{S}" stroke-width="5"/>',
        ]
    elif dex == 164:  # Noctowl: tall regal owl + V-horned brow + cream patterned chest
        s += [
            f'<polygon points="196,144 136,76 238,136" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="316,144 376,76 274,136" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="296" rx="88" ry="104" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="316" rx="58" ry="74" fill="{c2}"/>',
            f'<circle cx="256" cy="176" r="64" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="228" cy="174" r="16" fill="{eye}" stroke="{S}" stroke-width="5"/><circle cx="284" cy="174" r="16" fill="{eye}" stroke="{S}" stroke-width="5"/>',
            f'<polygon points="244,196 268,196 256,224" fill="#f59e0b" stroke="{S}" stroke-width="5"/>',
        ]
    elif dex == 165:  # Ledyba: red ladybug shell with black spots + cream belly + 6 little arms
        s += [
            f'<path d="M234,136 Q216,86 196,104 M278,136 Q296,86 316,104" fill="none" stroke="{c3}" stroke-width="10" stroke-linecap="round"/>',
            f'<ellipse cx="256" cy="296" rx="92" ry="96" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="316" rx="58" ry="64" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="192" cy="284" r="16" fill="{c3}"/><circle cx="320" cy="284" r="16" fill="{c3}"/>',
            f'<circle cx="256" cy="178" r="56" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="232" cy="176" rx="14" ry="18" fill="#fff" stroke="{S}" stroke-width="5"/><ellipse cx="280" cy="176" rx="14" ry="18" fill="#fff" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="234" cy="176" r="6" fill="{S}"/><circle cx="278" cy="176" r="6" fill="{S}"/>',
        ]
    elif dex == 166:  # Ledian: heroic red-and-cream star ladybug + 4 punching gloves + spotted wings
        s += [
            f'<ellipse cx="148" cy="242" rx="64" ry="34" transform="rotate(-24 148 242)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="364" cy="242" rx="64" ry="34" transform="rotate(24 364 242)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="306" rx="64" ry="84" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="312" rx="44" ry="62" fill="{c2}"/>',
            f'<circle cx="256" cy="174" r="56" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="212,162 246,176 218,190" fill="#fff" stroke="{S}" stroke-width="5"/><polygon points="300,162 266,176 294,190" fill="#fff" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="164" cy="296" r="22" fill="{c2}" stroke="{S}" stroke-width="7"/><circle cx="348" cy="296" r="22" fill="{c2}" stroke="{S}" stroke-width="7"/>',
        ]
    elif dex == 167:  # Spinarak: bright green spider + smiling black back face + yellow/black legs
        s += [
            f'<path d="M168,266 L104,226 L96,296 M168,316 L108,356 M344,266 L408,226 L416,296 M344,316 L404,356" fill="none" stroke="{c2}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="276" rx="102" ry="86" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="222" cy="246" r="14" fill="{c3}"/><circle cx="290" cy="246" r="14" fill="{c3}"/>',
            f'<path d="M214,296 Q256,334 298,296" fill="none" stroke="{c3}" stroke-width="10" stroke-linecap="round"/>',
            f'<polygon points="256,144 242,192 270,192" fill="#fff" stroke="{S}" stroke-width="6"/>',
        ]
    elif dex == 168:  # Ariados: crimson-and-yellow banded arachnid + long striped legs + purple spinnerets
        s += [
            f'<path d="M174,242 L96,174 L86,284 M174,296 L104,376 M338,242 L416,174 L426,284 M338,296 L408,376" fill="none" stroke="{c1}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="276" rx="94" ry="88" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M174,256 Q256,226 338,256 M174,306 Q256,276 338,306" fill="none" stroke="{c2}" stroke-width="16"/>',
            f'<polygon points="214,204 246,216 220,226" fill="{c2}" stroke="{S}" stroke-width="4"/><polygon points="298,204 266,216 292,226" fill="{c2}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 169:  # Crobat: sleek purple X-winged speed bat + 4 cyan-lined wings + fierce yellow eyes
        s += [
            f'<polygon points="222,226 78,108 112,232 204,256" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="290,226 434,108 400,232 308,256" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="216,284 112,312 138,396 226,326" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="296,284 400,312 374,396 286,326" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="204,234 114,154 134,224" fill="{c2}"/><polygon points="308,234 398,154 378,224" fill="{c2}"/>',
            f'<circle cx="256" cy="264" r="72" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="208,238 246,256 216,266" fill="{c3}" stroke="{S}" stroke-width="4"/><polygon points="304,238 266,256 296,266" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<path d="M214,296 L298,296 L284,316 L228,316 Z" fill="#fff" stroke="{S}" stroke-width="5"/>',
        ]
    elif dex == 170:  # Chinchou: deep-sea blue anglerfish + twin glowing yellow bulb antennae + "+" eyes
        s += [
            f'<path d="M212,216 Q164,116 124,174 M300,216 Q348,116 388,174" fill="none" stroke="{c1}" stroke-width="14" stroke-linecap="round"/>',
            f'<circle cx="122" cy="182" r="24" fill="{c2}" stroke="{S}" stroke-width="7"/><circle cx="390" cy="182" r="24" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="256" cy="284" rx="102" ry="84" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="218" cy="264" r="18" fill="{c2}" stroke="{S}" stroke-width="5"/><circle cx="294" cy="264" r="18" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M210,264 L226,264 M218,256 L218,272 M286,264 L302,264 M294,256 L294,272" stroke="{S}" stroke-width="5"/>',
        ]
    elif dex == 171:  # Lanturn: glowing dolphin angler + bright twin head lanterns + yellow mask
        s += [
            f'<path d="M256,196 Q256,88 188,116" fill="none" stroke="{c1}" stroke-width="16" stroke-linecap="round"/>',
            f'<circle cx="174" cy="126" r="26" fill="{c2}" stroke="{S}" stroke-width="7"/><circle cx="214" cy="108" r="20" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="256" cy="286" rx="112" ry="82" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="172" y="246" width="168" height="46" rx="22" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="216" cy="268" r="13" fill="{eye}"/><circle cx="296" cy="268" r="13" fill="{eye}"/>',
        ]
    elif dex == 172:  # Pichu: tiny electric mouse + huge diamond black-rimmed ears + pink cheeks
        s += [
            f'<polygon points="204,174 114,82 184,188 232,148" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="308,174 398,82 328,188 280,148" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="152,114 202,158 184,176" fill="{c1}"/><polygon points="360,114 310,158 328,176" fill="{c1}"/>',
            f'<ellipse cx="256" cy="316" rx="58" ry="64" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="216,256 296,256 276,286 256,274 236,286" fill="{c2}"/>',
            f'<circle cx="256" cy="204" r="64" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="206" cy="224" r="14" fill="{c3}"/><circle cx="306" cy="224" r="14" fill="{c3}"/>',
            f'<circle cx="230" cy="198" r="11" fill="{eye}"/><circle cx="282" cy="198" r="11" fill="{eye}"/>',
            '<circle cx="227" cy="194" r="3.5" fill="#fff"/><circle cx="279" cy="194" r="3.5" fill="#fff"/>',
        ]
    elif dex == 173:  # Cleffa: tiny pink star-shaped fairy baby + brown-tipped ears + forehead curl
        s += [
            f'<polygon points="256,118 296,196 382,216 318,284 338,374 256,332 174,374 194,284 130,216 216,196" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="154,196 196,196 178,236" fill="{c2}"/><polygon points="358,196 316,196 334,236" fill="{c2}"/>',
            f'<circle cx="228" cy="242" r="9" fill="{eye}"/><circle cx="284" cy="242" r="9" fill="{eye}"/>',
            f'<path d="M238,266 Q256,280 274,266" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
        ]
    elif dex == 174:  # Igglybuff: bouncy pink puffball + triple forehead swirl + big ruby eyes
        s += [
            f'<circle cx="256" cy="146" r="24" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="224" cy="158" r="20" fill="{c1}" stroke="{S}" stroke-width="8"/><circle cx="288" cy="158" r="20" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="268" r="108" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="218" cy="252" r="24" fill="{c3}" stroke="{S}" stroke-width="5"/><circle cx="294" cy="252" r="24" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            '<circle cx="212" cy="244" r="8" fill="#fff"/><circle cx="288" cy="244" r="8" fill="#fff"/>',
            f'<path d="M240,296 Q256,312 272,296" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
        ]
    elif dex == 175:  # Togepi: adorable spiky-headed chick nestled in red/blue triangle eggshell
        s += [
            f'<polygon points="196,174 186,118 228,158 256,104 284,158 326,118 316,174" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="204" r="64" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M164,256 L196,226 L226,256 L256,226 L286,256 L316,226 L348,256 C356,354 316,396 256,396 C196,396 156,354 164,256 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="204,296 232,276 236,316" fill="{c3}"/><polygon points="308,296 280,276 276,316" fill="{eye}"/>',
            f'<circle cx="232" cy="196" r="8" fill="{S}"/><circle cx="280" cy="196" r="8" fill="{S}"/>',
        ]
    elif dex == 176:  # Togetic: winged fairy with white body + red & blue geometric chest triangles
        s += [
            f'<polygon points="204,264 108,196 136,316 204,316" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="308,264 404,196 376,316 308,316" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="306" rx="68" ry="84" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="218,284 246,274 236,306" fill="{c2}"/><polygon points="294,284 266,274 276,306" fill="{c3}"/>',
            f'<polygon points="206,154 214,106 244,142 256,96 268,142 298,106 306,154" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="186" r="54" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="236" cy="182" r="8" fill="{eye}"/><circle cx="276" cy="182" r="8" fill="{eye}"/>',
        ]
    elif dex == 177:  # Natu: round green totem chick + crimson crest & wing tips + yellow beak
        s += [
            f'<polygon points="244,148 256,98 278,148" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="264" r="98" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="164" cy="276" rx="28" ry="52" fill="{c2}" stroke="{S}" stroke-width="8"/><ellipse cx="348" cy="276" rx="28" ry="52" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="218" cy="242" r="18" fill="#fff" stroke="{S}" stroke-width="5"/><circle cx="294" cy="242" r="18" fill="#fff" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="218" cy="242" r="6" fill="{eye}"/><circle cx="294" cy="242" r="6" fill="{eye}"/>',
            f'<polygon points="236,274 276,274 256,304" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
        ]
    elif dex == 178:  # Xatu: mystical totem bird + geometric white/red/yellow chest eyes + twin plumes
        s += [
            f'<polygon points="244,126 226,74 256,116 286,74 268,126" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M174,218 L338,218 L314,394 L198,394 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<rect x="196" y="246" width="120" height="84" rx="16" fill="{eye}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="226" cy="284" r="14" fill="{c3}"/><circle cx="286" cy="284" r="14" fill="{c3}"/>',
            f'<ellipse cx="256" cy="166" rx="54" ry="48" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="236,184 276,184 256,214" fill="{c2}" stroke="{S}" stroke-width="6"/>',
        ]
    elif dex == 179:  # Mareep: fluffy cream wool cloud + navy face & striped ears + glowing orange tail orb
        s += [
            f'<circle cx="384" cy="256" r="24" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="184" cy="256" r="64" fill="{c1}" stroke="{S}" stroke-width="8"/><circle cx="328" cy="256" r="64" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="222" r="72" fill="{c1}" stroke="{S}" stroke-width="8"/><circle cx="256" cy="306" r="72" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="264" r="56" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="234" cy="256" r="9" fill="#fff"/><circle cx="278" cy="256" r="9" fill="#fff"/>',
            f'<circle cx="234" cy="256" r="4" fill="{eye}"/><circle cx="278" cy="256" r="4" fill="{eye}"/>',
        ]
    elif dex == 180:  # Flaaffy: bipedal pink electric sheep + white wool mane + glowing blue tail orb
        s += [
            f'<circle cx="378" cy="304" r="24" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="256" cy="316" rx="74" ry="82" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="212" cy="186" r="42" fill="{c2}" stroke="{S}" stroke-width="8"/><circle cx="300" cy="186" r="42" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="162" r="44" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="212" r="52" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="234" cy="208" r="9" fill="{eye}"/><circle cx="278" cy="208" r="9" fill="{eye}"/>',
        ]
    elif dex == 181:  # Ampharos: tall golden beacon sheep + black rings + crimson forehead & tail gems
        s += [
            f'<path d="M312,356 Q394,344 394,264" fill="none" stroke="{c1}" stroke-width="26" stroke-linecap="round"/>',
            f'<circle cx="394" cy="254" r="24" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="256" cy="316" rx="76" ry="86" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="322" rx="48" ry="62" fill="{eye}"/>',
            f'<rect x="224" y="182" width="64" height="72" rx="28" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="224" y="206" width="64" height="16" fill="{c2}"/>',
            f'<circle cx="256" cy="156" r="48" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="126" r="14" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="236" cy="158" r="8" fill="{S}"/><circle cx="276" cy="158" r="8" fill="{S}"/>',
        ]
    elif dex == 182:  # Bellossom: dancing grass sprite + twin crimson hair blossoms + layered leaf skirt
        s += [
            f'<circle cx="196" cy="144" r="28" fill="{c2}" stroke="{S}" stroke-width="7"/><circle cx="316" cy="144" r="28" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="196" cy="144" r="10" fill="{c3}"/><circle cx="316" cy="144" r="10" fill="{c3}"/>',
            f'<path d="M148,376 L212,246 L300,246 L364,376 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="184,368 220,276 256,368 292,276 328,368" fill="{c3}" opacity="0.8"/>',
            f'<circle cx="256" cy="196" r="56" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="232" cy="196" r="8" fill="{eye}"/><circle cx="280" cy="196" r="8" fill="{eye}"/>',
            f'<circle cx="212" cy="212" r="10" fill="{c2}" opacity="0.6"/><circle cx="300" cy="212" r="10" fill="{c2}" opacity="0.6"/>',
        ]
    elif dex == 183:  # Marill: round blue aqua mouse + big round pink-lined ears + zigzag buoy tail
        s += [
            f'<path d="M336,306 L372,274 L356,242 L396,216" fill="none" stroke="{S}" stroke-width="8" stroke-linecap="round"/>',
            f'<circle cx="404" cy="204" r="26" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="172" cy="154" r="46" fill="{c1}" stroke="{S}" stroke-width="9"/><circle cx="340" cy="154" r="46" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="172" cy="154" r="26" fill="{c3}"/><circle cx="340" cy="154" r="26" fill="{c3}"/>',
            f'<circle cx="256" cy="276" r="104" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M168,312 Q256,388 344,312 Z" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="222" cy="242" r="12" fill="{eye}"/><circle cx="290" cy="242" r="12" fill="{eye}"/>',
            '<circle cx="218" cy="238" r="4" fill="#fff"/><circle cx="286" cy="238" r="4" fill="#fff"/>',
        ]
    elif dex == 184:  # Azumarill: tall blue aqua bunny + bubble-spotted white belly + long pink ears
        s += [
            f'<ellipse cx="212" cy="112" rx="22" ry="64" transform="rotate(-14 212 112)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="300" cy="112" rx="22" ry="64" transform="rotate(14 300 112)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="212" cy="116" rx="10" ry="42" transform="rotate(-14 212 116)" fill="{c3}"/><ellipse cx="300" cy="116" rx="10" ry="42" transform="rotate(14 300 116)" fill="{c3}"/>',
            f'<ellipse cx="256" cy="276" rx="102" ry="116" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M164,302 Q256,396 348,302 Q308,274 256,302 Q204,274 164,302 Z" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="222" cy="222" r="11" fill="{eye}"/><circle cx="290" cy="222" r="11" fill="{eye}"/>',
            '<circle cx="219" cy="218" r="4" fill="#fff"/><circle cx="287" cy="218" r="4" fill="#fff"/>',
        ]
    elif dex == 185:  # Sudowoodo: quirky faux-tree rock trunk + Y-forked head + 3 green sphere hands
        s += [
            f'<path d="M256,162 L226,96 M256,162 L286,96" stroke="{c1}" stroke-width="26" stroke-linecap="round"/>',
            f'<rect x="212" y="156" width="88" height="224" rx="40" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="242" cy="276" r="14" fill="{c3}"/><circle cx="274" cy="316" r="16" fill="{c3}"/>',
            f'<circle cx="144" cy="212" r="24" fill="{c2}" stroke="{S}" stroke-width="7"/><circle cx="122" cy="242" r="24" fill="{c2}" stroke="{S}" stroke-width="7"/><circle cx="158" cy="252" r="24" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="368" cy="212" r="24" fill="{c2}" stroke="{S}" stroke-width="7"/><circle cx="390" cy="242" r="24" fill="{c2}" stroke="{S}" stroke-width="7"/><circle cx="354" cy="252" r="24" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="236" cy="204" r="9" fill="{eye}"/><circle cx="276" cy="204" r="9" fill="{eye}"/>',
        ]
    elif dex == 186:  # Politoed: cheerful emerald tree frog + curled head antenna + yellow belly spiral
        s += [
            f'<path d="M256,144 C256,88 308,88 296,128 C286,148 266,136 274,118" fill="none" stroke="{c1}" stroke-width="14" stroke-linecap="round"/>',
            f'<ellipse cx="256" cy="306" rx="96" ry="88" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="316" r="58" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="204" r="72" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="204" cy="218" r="16" fill="{c3}"/><circle cx="308" cy="218" r="16" fill="{c3}"/>',
            f'<circle cx="224" cy="176" r="18" fill="#fff" stroke="{S}" stroke-width="5"/><circle cx="288" cy="176" r="18" fill="#fff" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="226" cy="176" r="7" fill="{eye}"/><circle cx="286" cy="176" r="7" fill="{eye}"/>',
        ]
    elif dex == 187:  # Hoppip: floating pink dandelion sprite + twin spinning helicopter leaves
        s += [
            f'<ellipse cx="186" cy="156" rx="74" ry="26" transform="rotate(-18 186 156)" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="326" cy="156" rx="74" ry="26" transform="rotate(18 326 156)" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="276" r="88" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="222" cy="264" r="12" fill="{c3}" stroke="{S}" stroke-width="4"/><circle cx="290" cy="264" r="12" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<path d="M236,304 Q256,318 276,304" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
        ]
    elif dex == 188:  # Skiploom: bouncy green bud sprite + sunny yellow flower blooming on head
        s += [
            f'<circle cx="226" cy="136" r="28" fill="{c2}" stroke="{S}" stroke-width="6"/><circle cx="286" cy="136" r="28" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="256" cy="112" r="28" fill="{c2}" stroke="{S}" stroke-width="6"/><circle cx="256" cy="148" r="22" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="256" cy="274" r="92" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="224" cy="264" r="13" fill="{eye}"/><circle cx="288" cy="264" r="13" fill="{eye}"/>',
            '<circle cx="220" cy="260" r="4" fill="#fff"/><circle cx="284" cy="260" r="4" fill="#fff"/>',
        ]
    elif dex == 189:  # Jumpluff: drifting blue dandelion puff + 3 big fluffy white cotton pom-poms
        s += [
            f'<circle cx="256" cy="126" r="54" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="136" cy="256" r="56" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="376" cy="256" r="56" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="276" r="82" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="226" cy="264" r="13" fill="{eye}"/><circle cx="286" cy="264" r="13" fill="{eye}"/>',
            '<circle cx="222" cy="260" r="4" fill="#fff"/><circle cx="282" cy="260" r="4" fill="#fff"/>',
        ]
    elif dex == 190:  # Aipom: mischievous violet monkey + giant grinning face + hand-tipped tail
        s += [
            f'<path d="M312,336 Q408,308 394,186" fill="none" stroke="{c1}" stroke-width="18" stroke-linecap="round"/>',
            f'<circle cx="394" cy="172" r="28" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="182" cy="176" r="34" fill="{c1}" stroke="{S}" stroke-width="8"/><circle cx="330" cy="176" r="34" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="316" rx="64" ry="74" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="196" r="64" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="214" rx="46" ry="36" fill="{c2}"/>',
            f'<circle cx="234" cy="196" r="9" fill="{eye}"/><circle cx="278" cy="196" r="9" fill="{eye}"/>',
            f'<path d="M224,226 Q256,246 288,226" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
        ]
    elif dex == 191:  # Sunkern: striped golden sunflower seed + tiny green twin sprout leaves
        s += [
            f'<ellipse cx="226" cy="116" rx="34" ry="18" transform="rotate(-24 226 116)" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="286" cy="116" rx="34" ry="18" transform="rotate(24 286 116)" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="256" cy="272" rx="92" ry="112" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M196,192 Q184,272 196,356 M316,192 Q328,272 316,356" fill="none" stroke="{c2}" stroke-width="12"/>',
            f'<circle cx="226" cy="256" r="11" fill="{eye}"/><circle cx="286" cy="256" r="11" fill="{eye}"/>',
            '<circle cx="223" cy="252" r="4" fill="#fff"/><circle cx="283" cy="252" r="4" fill="#fff"/>',
        ]
    elif dex == 192:  # Sunflora: radiant sunflower head with 12 golden petals + joyful leafy body
        for angle in range(0, 360, 30):
            s += [f'<ellipse cx="256" cy="116" rx="22" ry="48" transform="rotate({angle} 256 204)" fill="{c1}" stroke="{S}" stroke-width="6"/>']
        s += [
            f'<ellipse cx="256" cy="336" rx="68" ry="68" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="204" r="68" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="232" cy="196" r="10" fill="{eye}"/><circle cx="280" cy="196" r="10" fill="{eye}"/>',
            f'<path d="M226,226 Q256,252 286,226" fill="none" stroke="{S}" stroke-width="7" stroke-linecap="round"/>',
        ]
    elif dex == 193:  # Yanma: crimson dragonfly + 4 translucent glass wings + huge compound green eyes
        s += [
            f'<ellipse cx="146" cy="212" rx="88" ry="26" transform="rotate(-16 146 212)" fill="{c3}" opacity="0.85" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="366" cy="212" rx="88" ry="26" transform="rotate(16 366 212)" fill="{c3}" opacity="0.85" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="152" cy="284" rx="76" ry="22" transform="rotate(14 152 284)" fill="{c3}" opacity="0.85" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="360" cy="284" rx="76" ry="22" transform="rotate(-14 360 284)" fill="{c3}" opacity="0.85" stroke="{S}" stroke-width="7"/>',
            f'<rect x="234" y="212" width="44" height="178" rx="20" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="222" cy="186" r="34" fill="{c2}" stroke="{S}" stroke-width="8"/><circle cx="290" cy="186" r="34" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="222" cy="186" r="12" fill="{eye}"/><circle cx="290" cy="186" r="12" fill="{eye}"/>',
        ]
    elif dex == 194:  # Wooper: blissful blue axolotl + purple branching antenna gills + striped belly
        s += [
            f'<path d="M168,216 L108,186 M136,202 L124,158 M136,202 L112,232 M344,216 L404,186 M376,202 L388,158 M376,202 L400,232" stroke="{c2}" stroke-width="14" stroke-linecap="round"/>',
            f'<ellipse cx="256" cy="322" rx="68" ry="64" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M214,306 Q256,326 298,306 M214,336 Q256,356 298,336" fill="none" stroke="{c3}" stroke-width="10" stroke-linecap="round"/>',
            f'<ellipse cx="256" cy="212" rx="88" ry="68" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="216" cy="204" r="11" fill="{eye}"/><circle cx="296" cy="204" r="11" fill="{eye}"/>',
            f'<path d="M216,236 Q256,262 296,236" fill="none" stroke="{S}" stroke-width="7" stroke-linecap="round"/>',
        ]
    elif dex == 195:  # Quagsire: big relaxed cyan salamander + wide goofy smile + cobalt back fin
        s += [
            f'<ellipse cx="256" cy="306" rx="108" ry="92" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="186" rx="88" ry="64" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="216" cy="176" r="10" fill="{eye}"/><circle cx="296" cy="176" r="10" fill="{eye}"/>',
            f'<path d="M196,214 Q256,244 316,214" fill="none" stroke="{S}" stroke-width="8" stroke-linecap="round"/>',
            f'<ellipse cx="144" cy="296" rx="34" ry="22" fill="{c1}" stroke="{S}" stroke-width="8"/><ellipse cx="368" cy="296" rx="34" ry="22" fill="{c1}" stroke="{S}" stroke-width="8"/>',
        ]
    elif dex == 196:  # Espeon: graceful lavender psychic cat + crimson forehead jewel + forked tail
        s += [
            f'<path d="M312,344 Q404,316 394,218 M394,218 L372,174 M394,218 L422,188" fill="none" stroke="{c1}" stroke-width="18" stroke-linecap="round"/>',
            f'<polygon points="196,174 134,82 232,146" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="316,174 378,82 280,146" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="316" rx="64" ry="74" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="196" r="58" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="166" r="13" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="230" cy="198" rx="11" ry="15" fill="{eye}"/><ellipse cx="282" cy="198" rx="11" ry="15" fill="{eye}"/>',
            '<circle cx="227" cy="192" r="4" fill="#fff"/><circle cx="279" cy="192" r="4" fill="#fff"/>',
        ]
    elif dex == 197:  # Umbreon: midnight-black moon fox + glowing golden rings + ruby eyes
        s += [
            f'<ellipse cx="204" cy="116" rx="22" ry="64" transform="rotate(-18 204 116)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="308" cy="116" rx="22" ry="64" transform="rotate(18 308 116)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="182" y="102" width="38" height="14" rx="6" transform="rotate(-18 201 109)" fill="{c2}"/>',
            f'<rect x="292" y="102" width="38" height="14" rx="6" transform="rotate(18 311 109)" fill="{c2}"/>',
            f'<ellipse cx="256" cy="316" rx="68" ry="74" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="316" r="24" fill="none" stroke="{c2}" stroke-width="10"/>',
            f'<circle cx="256" cy="196" r="58" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="164" r="14" fill="none" stroke="{c2}" stroke-width="8"/>',
            f'<ellipse cx="230" cy="198" rx="11" ry="14" fill="{eye}"/><ellipse cx="282" cy="198" rx="11" ry="14" fill="{eye}"/>',
        ]
    elif dex == 198:  # Murkrow: nocturnal crow wearing witch-hat feather crest + hooked yellow beak
        s += [
            f'<polygon points="154,174 256,82 358,174" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="296" rx="76" ry="84" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="196" r="54" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="236,214 276,214 256,252" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<circle cx="230" cy="192" r="13" fill="{eye}" stroke="{S}" stroke-width="4"/><circle cx="282" cy="192" r="13" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="232" cy="192" r="5" fill="{c3}"/><circle cx="280" cy="192" r="5" fill="{c3}"/>',
        ]
    elif dex == 199:  # Slowking: wise pink sage + tall Shellder crown with crimson jewel + royal ruff
        s += [
            f'<ellipse cx="256" cy="316" rx="92" ry="84" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="242" rx="92" ry="26" fill="{eye}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="256" cy="196" rx="64" ry="54" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="196,158 220,76 256,96 292,76 316,158" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="126" r="18" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="230" cy="196" r="11" fill="#fff" stroke="{S}" stroke-width="4"/><circle cx="282" cy="196" r="11" fill="#fff" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 200:  # Misdreavus: drifting teal banshee + ruby bead necklace + crimson-tipped hair wisps
        s += [
            f'<path d="M164,196 C128,136 174,88 214,136 C236,78 276,78 298,136 C338,88 384,136 348,196" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M164,344 C184,264 328,264 348,344 L318,396 L286,364 L256,404 L226,364 L194,396 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="214" r="72" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="212" cy="284" r="16" fill="{c2}" stroke="{S}" stroke-width="5"/><circle cx="242" cy="296" r="16" fill="{c2}" stroke="{S}" stroke-width="5"/><circle cx="270" cy="296" r="16" fill="{c2}" stroke="{S}" stroke-width="5"/><circle cx="300" cy="284" r="16" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<polygon points="212,202 246,216 218,226" fill="{eye}" stroke="{S}" stroke-width="4"/><polygon points="300,202 266,216 294,226" fill="{eye}" stroke="{S}" stroke-width="4"/>',
        ]
    return s
