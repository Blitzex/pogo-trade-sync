"""Bespoke stylized-geometric SVG creature specs for Unova #600-#649 + Galar Stunfisk, Hisui Braviary, Forces of Nature, Kyurem & Genesect forms."""
from __future__ import annotations
from typing import Dict, List

SPECIES_BATCH_600_649: Dict[int, dict] = {
    600: {"n": "Klang",      "np": ("#242936","#94a3b8","#cbd5e1","#38bdf8","#1e293b"), "sp": ("#383018","#facc15","#cbd5e1","#22c55e","#1e293b"), "sc": 0.96},
    601: {"n": "Klinklang",  "np": ("#242836","#94a3b8","#ef4444","#38bdf8","#1e293b"), "sp": ("#383018","#facc15","#22c55e","#38bdf8","#1e293b"), "sc": 1.00},
    602: {"n": "Tynamo",     "np": ("#1c2e3d","#f8fafc","#facc15","#38bdf8","#1e293b"), "sp": ("#1c3838","#f8fafc","#2dd4bf","#facc15","#1e293b"), "sc": 0.90},
    603: {"n": "Eelektrik",  "np": ("#162c3d","#1e3a8a","#facc15","#ef4444","#f8fafc"), "sp": ("#163834","#0f766e","#a3e635","#ef4444","#f8fafc"), "sc": 0.96},
    604: {"n": "Eelektross", "np": ("#15283d","#1e3a8a","#facc15","#dc2626","#38bdf8"), "sp": ("#1a3824","#166534","#a3e635","#dc2626","#38bdf8"), "sc": 1.00},
    605: {"n": "Elgyem",     "np": ("#163834","#2dd4bf","#facc15","#ef4444","#1e293b"), "sp": ("#163242","#38bdf8","#facc15","#ef4444","#1e293b"), "sc": 0.91},
    606: {"n": "Beheeyem",   "np": ("#332820","#a8794b","#22c55e","#ef4444","#facc15"), "sp": ("#362426","#9a5b32","#a855f7","#ef4444","#facc15"), "sc": 0.98},
    607: {"n": "Litwick",    "np": ("#242038","#f8fafc","#a855f7","#facc15","#1e293b"), "sp": ("#163240","#f8fafc","#22d3ee","#facc15","#1e293b"), "sc": 0.91},
    608: {"n": "Lampent",    "np": ("#221c38","#1e293b","#a855f7","#facc15","#f8fafc"), "sp": ("#182640","#1e293b","#38bdf8","#facc15","#f8fafc"), "sc": 0.96},
    609: {"n": "Chandelure", "np": ("#241a3d","#1e293b","#a855f7","#c084fc","#facc15"), "sp": ("#3d2416","#1e293b","#f97316","#facc15","#ef4444"), "sc": 1.00},
    610: {"n": "Axew",       "np": ("#1e3822","#4ade80","#1e293b","#f8fafc","#ef4444"), "sp": ("#2b381c","#84cc16","#78350f","#f8fafc","#ef4444"), "sc": 0.91},
    611: {"n": "Fraxure",    "np": ("#1c3822","#22c55e","#dc2626","#f8fafc","#1e293b"), "sp": ("#222836","#475569","#dc2626","#f8fafc","#1e293b"), "sc": 0.96},
    612: {"n": "Haxorus",    "np": ("#333218","#eab308","#1e293b","#dc2626","#f8fafc"), "sp": ("#1b1d26","#1e293b","#dc2626","#ef4444","#f8fafc"), "sc": 1.00},
    613: {"n": "Cubchoo",    "np": ("#162f45","#f8fafc","#7dd3fc","#38bdf8","#1e293b"), "sp": ("#292040","#f8fafc","#c084fc","#a855f7","#1e293b"), "sc": 0.91},
    614: {"n": "Beartic",    "np": ("#182d45","#f8fafc","#bae6fd","#38bdf8","#1e293b"), "sp": ("#242442","#f8fafc","#c4b5fd","#818cf8","#1e293b"), "sc": 1.00},
    615: {"n": "Cryogonal",  "np": ("#152e45","#7dd3fc","#38bdf8","#f8fafc","#0284c7"), "sp": ("#182845","#93c5fd","#ef4444","#f8fafc","#f97316"), "sc": 0.98},
    616: {"n": "Shelmet",    "np": ("#282a34","#cbd5e1","#f472b6","#22c55e","#1e293b"), "sp": ("#3a3118","#facc15","#f472b6","#22c55e","#1e293b"), "sc": 0.91},
    617: {"n": "Accelgor",   "np": ("#2b2038","#334155","#f472b6","#facc15","#1e293b"), "sp": ("#3a3016","#eab308","#a855f7","#38bdf8","#1e293b"), "sc": 0.98},
    618: {"n": "Stunfisk",   "np": ("#382c1c","#a8794b","#facc15","#78350f","#1e293b"), "sp": ("#182d42","#a8794b","#38bdf8","#78350f","#1e293b"), "sc": 0.94},
    619: {"n": "Mienfoo",    "np": ("#3a3018","#facc15","#dc2626","#fef3c7","#1e293b"), "sp": ("#182c45","#38bdf8","#dc2626","#fef3c7","#1e293b"), "sc": 0.91},
    620: {"n": "Mienshao",   "np": ("#2e1e40","#f8fafc","#a855f7","#facc15","#1e293b"), "sp": ("#3d2034","#f8fafc","#ec4899","#facc15","#1e293b"), "sc": 0.99},
    621: {"n": "Druddigon",  "np": ("#182845","#2563eb","#dc2626","#facc15","#f8fafc"), "sp": ("#1d3820","#22c55e","#f97316","#facc15","#f8fafc"), "sc": 1.00},
    622: {"n": "Golett",     "np": ("#16323d","#38bdf8","#facc15","#0f766e","#fef08a"), "sp": ("#242436","#475569","#22c55e","#1e293b","#4ade80"), "sc": 0.93},
    623: {"n": "Golurk",     "np": ("#16303d","#0ea5e9","#facc15","#0f766e","#fef08a"), "sp": ("#222436","#475569","#22c55e","#1e293b","#4ade80"), "sc": 1.00},
    624: {"n": "Pawniard",   "np": ("#3d1c1c","#dc2626","#1e293b","#cbd5e1","#facc15"), "sp": ("#162a45","#2563eb","#1e293b","#cbd5e1","#facc15"), "sc": 0.92},
    625: {"n": "Bisharp",    "np": ("#3d1a1c","#dc2626","#1e293b","#e2e8f0","#facc15"), "sp": ("#162845","#2563eb","#1e293b","#e2e8f0","#facc15"), "sc": 1.00},
    626: {"n": "Bouffalant", "np": ("#33251a","#78350f","#573b22","#facc15","#1e293b"), "sp": ("#3d2218","#9a3412","#7c2d12","#facc15","#1e293b"), "sc": 1.00},
    627: {"n": "Rufflet",    "np": ("#182b45","#f8fafc","#3b82f6","#ef4444","#facc15"), "sp": ("#332620","#f8fafc","#9a5b32","#ef4444","#facc15"), "sc": 0.92},
    628: {"n": "Braviary",   "np": ("#3d1c22","#dc2626","#1d4ed8","#f8fafc","#facc15"), "sp": ("#162a45","#2563eb","#1e3a8a","#f8fafc","#facc15"), "sc": 1.00},
    629: {"n": "Vullaby",    "np": ("#2c2224","#57534e","#f8fafc","#f472b6","#facc15"), "sp": ("#3d2028","#dc2626","#f8fafc","#f472b6","#facc15"), "sc": 0.91},
    630: {"n": "Mandibuzz",  "np": ("#292024","#475569","#f8fafc","#f472b6","#facc15"), "sp": ("#381e2c","#9333ea","#f8fafc","#f472b6","#facc15"), "sc": 1.00},
    631: {"n": "Heatmor",    "np": ("#3d2016","#ea580c","#78350f","#facc15","#ef4444"), "sp": ("#261e26","#334155","#dc2626","#facc15","#ef4444"), "sc": 0.99},
    632: {"n": "Durant",     "np": ("#242833","#94a3b8","#cbd5e1","#dc2626","#1e293b"), "sp": ("#36281c","#b4733c","#cbd5e1","#22c55e","#1e293b"), "sc": 0.96},
    633: {"n": "Deino",      "np": ("#182645","#2563eb","#1e293b","#ec4899","#f8fafc"), "sp": ("#1c3820","#22c55e","#1e293b","#ec4899","#f8fafc"), "sc": 0.91},
    634: {"n": "Zweilous",   "np": ("#182445","#2563eb","#1e293b","#ec4899","#f8fafc"), "sp": ("#1c3820","#22c55e","#1e293b","#ec4899","#f8fafc"), "sc": 0.97},
    635: {"n": "Hydreigon",  "np": ("#1a2245","#1d4ed8","#1e293b","#ec4899","#f8fafc"), "sp": ("#1d3820","#22c55e","#1e293b","#a855f7","#f8fafc"), "sc": 1.00},
    636: {"n": "Larvesta",   "np": ("#3d2016","#f8fafc","#ef4444","#1e293b","#38bdf8"), "sp": ("#3a3014","#f8fafc","#facc15","#1e293b","#38bdf8"), "sc": 0.92},
    637: {"n": "Volcarona",  "np": ("#3d2014","#f97316","#f8fafc","#1e293b","#38bdf8"), "sp": ("#3a3114","#facc15","#f8fafc","#7e22ce","#22c55e"), "sc": 1.00},
    638: {"n": "Cobalion",   "np": ("#162d45","#38bdf8","#facc15","#1e293b","#f8fafc"), "sp": ("#162645","#1d4ed8","#facc15","#1e293b","#f8fafc"), "sc": 1.00},
    639: {"n": "Terrakion",  "np": ("#332820","#a8a29e","#78350f","#f97316","#dc2626"), "sp": ("#292426","#94a3b8","#dc2626","#facc15","#ef4444"), "sc": 1.00},
    640: {"n": "Virizion",   "np": ("#1c3820","#4ade80","#f472b6","#f8fafc","#ef4444"), "sp": ("#3d2034","#ec4899","#f43f5e","#f8fafc","#ef4444"), "sc": 1.00},
    641: {"n": "Tornadus",   "np": ("#1c3824","#22c55e","#a855f7","#f8fafc","#facc15"), "sp": ("#163834","#14b8a6","#9333ea","#f8fafc","#facc15"), "sc": 1.00},
    642: {"n": "Thundurus",  "np": ("#162c45","#38bdf8","#a855f7","#f8fafc","#facc15"), "sp": ("#242245","#6366f1","#a855f7","#f8fafc","#facc15"), "sc": 1.00},
    643: {"n": "Reshiram",   "np": ("#262b38","#f8fafc","#e2e8f0","#f97316","#38bdf8"), "sp": ("#383126","#fef9c3","#facc15","#a855f7","#ef4444"), "sc": 1.00},
    644: {"n": "Zekrom",     "np": ("#181c29","#1e293b","#334155","#38bdf8","#dc2626"), "sp": ("#16292e","#1e293b","#334155","#22c55e","#dc2626"), "sc": 1.00},
    645: {"n": "Landorus",   "np": ("#3d2416","#f97316","#f8fafc","#a855f7","#facc15"), "sp": ("#3a3014","#eab308","#f8fafc","#a855f7","#fde047"), "sc": 1.00},
    646: {"n": "Kyurem",     "np": ("#1c2a40","#94a3b8","#7dd3fc","#facc15","#1e293b"), "sp": ("#22243d","#94a3b8","#c4b5fd","#ec4899","#1e293b"), "sc": 1.00},
    647: {"n": "Keldeo",     "np": ("#162e42","#fef3c7","#ef4444","#38bdf8","#1e293b"), "sp": ("#163834","#fef3c7","#22c55e","#2dd4bf","#1e293b"), "sc": 0.98},
    648: {"n": "Meloetta",   "np": ("#1c3828","#4ade80","#f8fafc","#1e293b","#38bdf8"), "sp": ("#163838","#2dd4bf","#f8fafc","#1e293b","#38bdf8"), "sc": 0.98},
    649: {"n": "Genesect",   "np": ("#2b1e40","#7e22ce","#94a3b8","#dc2626","#facc15"), "sp": ("#3d181c","#dc2626","#cbd5e1","#facc15","#38bdf8"), "sc": 1.00},
}

REGIONAL_OVERRIDES_600_649: Dict[str, dict] = {
    "f-618-galar":   {"np": ("#1f3028","#475569","#22c55e","#ef4444","#f8fafc"), "sp": ("#382c24","#78716c","#4ade80","#ef4444","#f8fafc")},
    "f-628-hisui":   {"np": ("#2b1e40","#f8fafc","#a855f7","#38bdf8","#facc15"), "sp": ("#1e2438","#1e293b","#38bdf8","#c084fc","#facc15")},
    "f-641-avatar":  {"np": ("#1c3824","#22c55e","#a855f7","#f8fafc","#facc15"), "sp": ("#163834","#14b8a6","#9333ea","#f8fafc","#facc15")},
    "f-641-totem":   {"np": ("#1c3824","#22c55e","#a855f7","#ef4444","#facc15"), "sp": ("#163834","#14b8a6","#9333ea","#ef4444","#facc15"), "extra_svg": '<polygon points="154,242 58,156 96,306" fill="#22c55e" stroke="#0f172a" stroke-width="8"/><polygon points="358,242 454,156 416,306" fill="#22c55e" stroke="#0f172a" stroke-width="8"/>'},
    "f-642-avatar":  {"np": ("#162c45","#38bdf8","#a855f7","#f8fafc","#facc15"), "sp": ("#242245","#6366f1","#a855f7","#f8fafc","#facc15")},
    "f-642-totem":   {"np": ("#162c45","#38bdf8","#a855f7","#f8fafc","#facc15"), "sp": ("#242245","#6366f1","#a855f7","#f8fafc","#facc15"), "extra_svg": '<path d="M256,368 Q366,376 416,284" fill="none" stroke="#38bdf8" stroke-width="18" stroke-linecap="round"/>'},
    "f-645-avatar":  {"np": ("#3d2416","#f97316","#f8fafc","#a855f7","#facc15"), "sp": ("#3a3014","#eab308","#f8fafc","#a855f7","#fde047")},
    "f-645-totem":   {"np": ("#3d2416","#f97316","#f8fafc","#a855f7","#facc15"), "sp": ("#3a3014","#eab308","#f8fafc","#a855f7","#fde047"), "extra_svg": '<polygon points="168,148 136,84 216,136" fill="#f97316" stroke="#0f172a" stroke-width="7"/><polygon points="344,148 376,84 296,136" fill="#f97316" stroke="#0f172a" stroke-width="7"/>'},
    "f-646-negro":   {"np": ("#182038","#1e293b","#38bdf8","#7dd3fc","#facc15"), "sp": ("#162d36","#1e293b","#22c55e","#7dd3fc","#facc15")},
    "f-646-blanco":  {"np": ("#2c2638","#f8fafc","#f97316","#7dd3fc","#38bdf8"), "sp": ("#332438","#fef9c3","#a855f7","#7dd3fc","#ef4444")},
    "f-649-piro":    {"np": ("#2b1e40","#7e22ce","#94a3b8","#ef4444","#facc15"), "sp": ("#3d181c","#dc2626","#cbd5e1","#f97316","#38bdf8"), "extra_svg": '<rect x="216" y="108" width="80" height="28" rx="8" fill="#ef4444" stroke="#0f172a" stroke-width="6"/>'},
    "f-649-hidro":   {"np": ("#2b1e40","#7e22ce","#94a3b8","#38bdf8","#facc15"), "sp": ("#3d181c","#dc2626","#cbd5e1","#38bdf8","#facc15"), "extra_svg": '<rect x="216" y="108" width="80" height="28" rx="8" fill="#38bdf8" stroke="#0f172a" stroke-width="6"/>'},
    "f-649-electro": {"np": ("#2b1e40","#7e22ce","#94a3b8","#facc15","#f8fafc"), "sp": ("#3d181c","#dc2626","#cbd5e1","#facc15","#38bdf8"), "extra_svg": '<rect x="216" y="108" width="80" height="28" rx="8" fill="#facc15" stroke="#0f172a" stroke-width="6"/>'},
    "f-649-crio":    {"np": ("#2b1e40","#7e22ce","#94a3b8","#bae6fd","#facc15"), "sp": ("#3d181c","#dc2626","#cbd5e1","#bae6fd","#38bdf8"), "extra_svg": '<rect x="216" y="108" width="80" height="28" rx="8" fill="#bae6fd" stroke="#0f172a" stroke-width="6"/>'},
}


def build_body_600_649(dex: int, c1: str, c2: str, c3: str, eye: str) -> List[str]:
    S = "#0f172a"
    s: List[str] = []

    if dex == 600:  # Klang: large main gear with X/O eyes interlocked with upper-left secondary cog & back cog
        s += [
            f'<circle cx="176" cy="176" r="68" fill="none" stroke="{c2}" stroke-width="20" stroke-dasharray="22 14"/>',
            f'<circle cx="176" cy="176" r="52" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="176" cy="176" r="22" fill="{c1}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="294" cy="286" r="118" fill="none" stroke="{c1}" stroke-width="24" stroke-dasharray="30 16"/>',
            f'<circle cx="294" cy="286" r="94" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="294" cy="286" r="46" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="294" cy="286" r="18" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M250,256 L272,278 M272,256 L250,278" stroke="{eye}" stroke-width="7" stroke-linecap="round"/>',
            f'<circle cx="326" cy="268" r="13" fill="#fff" stroke="{S}" stroke-width="5"/><circle cx="326" cy="268" r="5" fill="{eye}"/>',
            f'<path d="M276,336 Q294,322 312,336" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
        ]
    elif dex == 601:  # Klinklang: heavy central red-core gear + spiked outer rotation ring + dual mini-gears
        s += [
            f'<circle cx="256" cy="248" r="140" fill="none" stroke="{c1}" stroke-width="18"/>',
            f'<polygon points="256,76 276,112 236,112" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="256,420 276,384 236,384" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="84,248 120,228 120,268" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="428,248 392,228 392,268" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="158" cy="150" r="44" fill="none" stroke="{c1}" stroke-width="14" stroke-dasharray="16 10"/>',
            f'<circle cx="158" cy="150" r="32" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="354" cy="346" r="42" fill="none" stroke="{c1}" stroke-width="14" stroke-dasharray="16 10"/>',
            f'<circle cx="354" cy="346" r="30" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="248" r="102" fill="none" stroke="{c1}" stroke-width="22" stroke-dasharray="28 16"/>',
            f'<circle cx="256" cy="248" r="82" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="248" r="42" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="248" r="16" fill="{c3}"/>',
        ]
    elif dex == 602:  # Tynamo: small streamlined horizontal white tadpole fish + yellow zigzag electric stripe
        s += [
            f'<polygon points="344,256 442,206 418,256 442,306" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="242,206 284,158 314,206" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="242" cy="256" rx="134" ry="62" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polyline points="178,256 218,232 252,276 292,232 332,262" fill="none" stroke="{c2}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<circle cx="156" cy="242" r="13" fill="{eye}"/><circle cx="152" cy="238" r="4" fill="#fff"/>',
            f'<path d="M114,264 L132,256 L114,248" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
        ]
    elif dex == 603:  # Eelektrik: long undulating S-curved blue lamprey eel + yellow oval spots + red dorsal fin
        s += [
            f'<path d="M138,378 C86,282 396,294 374,174 C354,96 224,96 206,184" fill="none" stroke="{S}" stroke-width="64" stroke-linecap="round"/>',
            f'<path d="M138,378 C86,282 396,294 374,174 C354,96 224,96 206,184" fill="none" stroke="{c1}" stroke-width="46" stroke-linecap="round"/>',
            f'<polygon points="184,148 214,96 248,144" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<circle cx="206" cy="184" r="54" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="196" cy="204" r="22" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="288" cy="144" rx="16" ry="10" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            f'<ellipse cx="364" cy="204" rx="16" ry="10" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            f'<ellipse cx="256" cy="272" rx="16" ry="10" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            f'<ellipse cx="148" cy="336" rx="16" ry="10" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="182" cy="166" r="10" fill="{c2}"/><circle cx="228" cy="166" r="10" fill="{c2}"/>',
            f'<circle cx="182" cy="166" r="4" fill="{eye}"/><circle cx="228" cy="166" r="4" fill="{eye}"/>',
        ]
    elif dex == 604:  # Eelektross: muscular rearing clawed giant electric eel + fanned head crest + wide toothed maw
        s += [
            f'<path d="M116,386 Q256,432 396,386 L364,326 L148,326 Z" fill="{c3}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M174,256 Q96,236 72,306 L112,326 Q142,286 184,296 Z" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M338,256 Q416,236 440,306 L400,326 Q370,286 328,296 Z" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="196,126 256,64 316,126 286,162 226,162" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="306" rx="92" ry="96" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="176" r="66" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="212" rx="36" ry="26" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="236,192 246,210 256,192 266,210 276,192" fill="#fff"/>',
            f'<circle cx="218" cy="296" r="14" fill="{c2}" stroke="{S}" stroke-width="4"/><circle cx="294" cy="296" r="14" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="222" cy="162" r="12" fill="{c2}"/><circle cx="290" cy="162" r="12" fill="{c2}"/>',
            f'<circle cx="222" cy="162" r="5" fill="{eye}"/><circle cx="290" cy="162" r="5" fill="{eye}"/>',
        ]
    elif dex == 605:  # Elgyem: compact retro teal alien + oversized horizontal capsule head + tri-color finger lights
        s += [
            f'<ellipse cx="256" cy="322" rx="64" ry="74" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<line x1="196" y1="296" x2="132" y2="336" stroke="{c1}" stroke-width="22" stroke-linecap="round"/>',
            f'<line x1="316" y1="296" x2="380" y2="336" stroke="{c1}" stroke-width="22" stroke-linecap="round"/>',
            f'<circle cx="122" cy="336" r="10" fill="{c3}"/><circle cx="136" cy="352" r="10" fill="{c2}"/>',
            f'<circle cx="390" cy="336" r="10" fill="{c3}"/><circle cx="376" cy="352" r="10" fill="{c2}"/>',
            f'<ellipse cx="256" cy="178" rx="104" ry="72" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<line x1="256" y1="108" x2="256" y2="152" stroke="{S}" stroke-width="8" stroke-linecap="round"/>',
            f'<ellipse cx="216" cy="188" rx="18" ry="26" fill="{eye}"/><ellipse cx="296" cy="188" rx="18" ry="26" fill="{eye}"/>',
            f'<circle cx="216" cy="182" r="6" fill="{c2}"/><circle cx="296" cy="182" r="6" fill="{c2}"/>',
        ]
    elif dex == 606:  # Beheeyem: tall slender trench-coat alien + wide brimmed fedora cranium + glowing tri-finger pads
        s += [
            f'<polygon points="256,222 152,412 360,412" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<line x1="256" y1="238" x2="256" y2="410" stroke="{S}" stroke-width="8"/>',
            f'<line x1="196" y1="322" x2="316" y2="322" stroke="{S}" stroke-width="10"/>',
            f'<path d="M196,262 L114,296 M316,262 L398,296" stroke="{c1}" stroke-width="20" stroke-linecap="round"/>',
            f'<circle cx="100" cy="288" r="10" fill="{c3}"/><circle cx="106" cy="306" r="10" fill="{eye}"/><circle cx="122" cy="314" r="10" fill="{c2}"/>',
            f'<circle cx="412" cy="288" r="10" fill="{c3}"/><circle cx="406" cy="306" r="10" fill="{eye}"/><circle cx="390" cy="314" r="10" fill="{c2}"/>',
            f'<ellipse cx="256" cy="166" rx="126" ry="34" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M174,162 C174,82 338,82 338,162 Z" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="196" y="182" width="44" height="22" rx="10" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<rect x="272" y="182" width="44" height="22" rx="10" fill="{c2}" stroke="{S}" stroke-width="5"/>',
        ]
    elif dex == 607:  # Litwick: squat melting white wax candle + drooping wax bang over left eye + single top violet flame
        s += [
            f'<path d="M256,184 Q206,102 256,64 Q306,102 256,184 Z" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M256,174 Q232,126 256,102 Q280,126 256,174 Z" fill="#e9d5ff"/>',
            f'<rect x="172" y="196" width="168" height="196" rx="44" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M172,226 Q192,316 246,276 Q266,246 286,262 Q316,284 340,226 Q340,186 256,186 Q172,186 172,226 Z" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="294" cy="292" r="20" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="294" cy="292" r="7" fill="{eye}"/>',
            f'<path d="M244,332 Q256,346 268,332" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
        ]
    elif dex == 608:  # Lampent: floating iron streetlamp ghost + wide witch-hat dome + glowing glass orb + curling iron arms
        s += [
            f'<path d="M174,276 Q104,256 96,316 Q128,332 146,296" fill="none" stroke="{c1}" stroke-width="16" stroke-linecap="round"/>',
            f'<path d="M338,276 Q408,256 416,316 Q384,332 366,296" fill="none" stroke="{c1}" stroke-width="16" stroke-linecap="round"/>',
            f'<polygon points="236,348 256,420 276,348" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="276" r="82" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<line x1="256" y1="194" x2="256" y2="358" stroke="{c1}" stroke-width="8"/>',
            f'<path d="M132,202 Q256,112 380,202 Z" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="244,142 256,76 268,142" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="222" cy="272" r="18" fill="{c3}" stroke="{S}" stroke-width="5"/><circle cx="290" cy="272" r="18" fill="{c3}" stroke="{S}" stroke-width="5"/>',
        ]
    elif dex == 609:  # Chandelure: ornate gothic chandelier + 4 wrought-iron flame arms + striped glass head orb
        s += [
            f'<path d="M176,246 Q108,202 88,246 M336,246 Q404,202 424,246" fill="none" stroke="{c1}" stroke-width="16" stroke-linecap="round"/>',
            f'<path d="M188,296 Q124,338 116,306 M324,296 Q388,338 396,306" fill="none" stroke="{c1}" stroke-width="16" stroke-linecap="round"/>',
            f'<path d="M88,242 Q58,176 88,152 Q118,176 88,242 Z" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<path d="M424,242 Q394,176 424,152 Q454,176 424,242 Z" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<path d="M116,304 Q92,256 116,236 Q140,256 116,304 Z" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<path d="M396,304 Q372,256 396,236 Q420,256 396,304 Z" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<path d="M256,166 Q204,84 256,58 Q308,84 256,166 Z" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="222,346 256,418 290,346" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="256" r="88" fill="{c3}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M214,178 Q196,256 214,334 M298,178 Q316,256 298,334" fill="none" stroke="{c1}" stroke-width="10"/>',
            f'<circle cx="226" cy="254" r="18" fill="{eye}" stroke="{S}" stroke-width="5"/><circle cx="286" cy="254" r="18" fill="{eye}" stroke="{S}" stroke-width="5"/>',
        ]
    elif dex == 610:  # Axew: chubby baby tusk dragon + small curved white baby tusks + dark neck band + crested head
        s += [
            f'<polygon points="236,124 256,68 276,124" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="326" rx="78" ry="76" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="196" y="256" width="120" height="28" rx="12" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="256" cy="186" r="68" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="196,214 142,204 162,246 206,236" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="316,214 370,204 350,246 306,236" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<circle cx="228" cy="182" r="13" fill="{eye}" stroke="{S}" stroke-width="4"/><circle cx="284" cy="182" r="13" fill="{eye}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 611:  # Fraxure: agile armored mid-stage dragon + crimson-edged curved tusks + tall crested head
        s += [
            f'<polygon points="228,128 256,64 284,128" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="316" rx="88" ry="92" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="204,264 256,356 308,264" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="186,204 106,184 124,252 198,236" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="106,184 124,252 146,244 134,194" fill="{c2}"/>',
            f'<polygon points="326,204 406,184 388,252 314,236" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="406,184 388,252 366,244 378,194" fill="{c2}"/>',
            f'<circle cx="256" cy="176" r="62" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="228" cy="172" r="11" fill="{c2}"/><circle cx="284" cy="172" r="11" fill="{c2}"/>',
        ]
    elif dex == 612:  # Haxorus: imposing gold-armored dragon + huge crimson double-edged battle-axe tusks + dark breastplate
        s += [
            f'<polygon points="196,202 68,144 58,248 128,278 206,232" fill="{c3}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="316,202 444,144 454,248 384,278 306,232" fill="{c3}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="196,206 116,176 134,246 206,228" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="316,206 396,176 378,246 306,228" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="256" cy="316" rx="102" ry="96" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="184,248 328,248 296,368 216,368" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="222,126 256,60 290,126" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="196,176 256,112 316,176 296,232 216,232" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<circle cx="228" cy="178" r="12" fill="{c3}"/><circle cx="284" cy="178" r="12" fill="{c3}"/>',
        ]
    elif dex == 613:  # Cubchoo: adorable sitting polar cub + sky-blue tiny torso + huge dripping cyan snot teardrop
        s += [
            f'<circle cx="176" cy="146" r="30" fill="{c1}" stroke="{S}" stroke-width="8"/><circle cx="336" cy="146" r="30" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="336" rx="82" ry="74" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="192" cy="384" r="28" fill="{c2}" stroke="{S}" stroke-width="8"/><circle cx="320" cy="384" r="28" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="204" r="82" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="222" rx="18" ry="12" fill="{S}"/>',
            f'<path d="M256,228 C294,256 306,306 274,322 C248,332 240,292 256,228 Z" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="220" cy="196" r="11" fill="{eye}"/><circle cx="292" cy="196" r="11" fill="{eye}"/>',
        ]
    elif dex == 614:  # Beartic: towering broad-shouldered hulking polar bear + jagged multi-spike icicle beard + ice claws
        s += [
            f'<circle cx="196" cy="112" r="24" fill="{c1}" stroke="{S}" stroke-width="8"/><circle cx="316" cy="112" r="24" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="122" cy="286" rx="52" ry="96" transform="rotate(14 122 286)" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="390" cy="286" rx="52" ry="96" transform="rotate(-14 390 286)" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="88,358 106,406 122,366 138,406 154,358" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<polygon points="358,358 374,406 390,366 406,406 424,358" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="256" cy="306" rx="116" ry="104" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="156" r="64" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="196,196 218,284 238,242 256,312 274,242 294,284 316,196" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="218,152 246,162 222,168" fill="{eye}"/><polygon points="294,152 266,162 290,168" fill="{eye}"/>',
        ]
    elif dex == 615:  # Cryogonal: razor-sharp hexagonal snowflake crystal + glowing blue grim eyes
        s += [
            f'<polygon points="256,74 376,162 376,348 256,436 136,348 136,162" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="256,126 336,186 336,324 256,384 176,324 176,186" fill="none" stroke="{c2}" stroke-width="10"/>',
            f'<polygon points="196,216 242,242 204,256" fill="{c2}"/><polygon points="316,216 270,242 308,256" fill="{c2}"/>',
            f'<path d="M196,306 L226,284 L256,316 L286,284 L316,306" fill="none" stroke="{S}" stroke-width="10"/>',
        ]
    elif dex == 616:  # Shelmet: bulky coiled silver knight-visor snail shell + peering green face + big pink pouty lips
        s += [
            f'<path d="M116,296 C96,156 226,84 344,126 C426,156 436,276 376,346 L146,356 Z" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<path d="M316,168 C374,176 388,248 342,276 C306,296 278,262 302,226" fill="none" stroke="{S}" stroke-width="9" stroke-linecap="round"/>',
            f'<rect x="128" y="216" width="136" height="82" rx="34" fill="{c3}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="176" cy="276" rx="44" ry="20" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="164" cy="242" r="11" fill="#facc15" stroke="{S}" stroke-width="4"/><circle cx="218" cy="242" r="11" fill="#facc15" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 617:  # Accelgor: sleek shinobi ninja bug + swept pink hood & twin streaming scarf ribbons + gold star crest
        s += [
            f'<path d="M256,126 C348,68 446,118 442,226 L364,206 C386,246 426,276 416,336 L316,256 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="256,226 178,396 256,422 334,396" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<path d="M196,276 L316,326 M316,276 L196,326" stroke="{c2}" stroke-width="16" stroke-linecap="round"/>',
            f'<polygon points="184,186 256,102 328,186 296,246 216,246" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<rect x="206" y="172" width="100" height="36" rx="14" fill="{c1}" stroke="{S}" stroke-width="6"/>',
            f'<polygon points="256,128 268,148 256,162 244,148" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="232" cy="190" r="10" fill="{c3}"/><circle cx="280" cy="190" r="10" fill="{c3}"/>',
        ]
    elif dex == 618:  # Stunfisk: flat mud-camouflage flounder + yellow zig-zag smile + startled top eyes
        s += [
            f'<ellipse cx="256" cy="276" rx="146" ry="74" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="276" rx="92" ry="44" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="222" cy="242" r="14" fill="#fff" stroke="{S}" stroke-width="5"/><circle cx="290" cy="242" r="14" fill="#fff" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="222" cy="242" r="5" fill="{eye}"/><circle cx="290" cy="242" r="5" fill="{eye}"/>',
        ]
    elif dex == 619:  # Mienfoo: nimble yellow martial-arts weasel in kung-fu guard pose + red shorts & red fists + curled tail
        s += [
            f'<path d="M316,346 Q414,336 406,236 Q398,196 368,216" fill="none" stroke="{c1}" stroke-width="26" stroke-linecap="round"/>',
            f'<circle cx="368" cy="216" r="18" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<polygon points="204,148 164,92 232,126" fill="{c1}" stroke="{S}" stroke-width="8"/><polygon points="308,148 348,92 280,126" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="316" rx="68" ry="76" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="352" rx="76" ry="42" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M196,268 L138,246 M316,268 L362,296" stroke="{c1}" stroke-width="22" stroke-linecap="round"/>',
            f'<circle cx="134" cy="244" r="18" fill="{c2}" stroke="{S}" stroke-width="6"/><circle cx="366" cy="298" r="18" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="256" cy="186" r="58" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="244,128 256,104 268,128" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="232" cy="182" r="10" fill="{eye}"/><circle cx="280" cy="182" r="10" fill="{eye}"/>',
        ]
    elif dex == 620:  # Mienshao: tall graceful white kung-fu ermine + huge flowing violet whip-sleeves + drooping gold whiskers
        s += [
            f'<path d="M192,256 C106,236 62,306 72,402 C112,396 146,348 188,296 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M320,256 C406,236 450,306 440,402 C400,396 366,348 324,296 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="212,346 196,422 246,422 256,356 266,422 316,422 300,346" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="296" rx="56" ry="74" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="176" r="54" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M214,196 Q174,236 168,286 M298,196 Q338,236 344,286" fill="none" stroke="{c3}" stroke-width="12" stroke-linecap="round"/>',
            f'<circle cx="256" cy="126" r="18" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="234" cy="174" r="10" fill="{eye}"/><circle cx="278" cy="174" r="10" fill="{eye}"/>',
        ]
    elif dex == 621:  # Druddigon: jagged gargoyle cave dragon + iconic crimson horned head + jagged blue body
        s += [
            f'<polygon points="168,264 78,166 118,316 196,296" fill="{c2}" stroke="{S}" stroke-width="9"/><polygon points="344,264 434,166 394,316 316,296" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="316" rx="96" ry="88" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="184,186 256,104 328,186 296,246 216,246" fill="{c2}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<circle cx="228" cy="192" r="12" fill="{c3}"/><circle cx="284" cy="192" r="12" fill="{c3}"/>',
        ]
    elif dex == 622:  # Golett: compact stocky clay figurine + domed crested head + golden chest spiral + blocky boots
        s += [
            f'<rect x="176" y="348" width="58" height="62" rx="14" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="278" y="348" width="58" height="62" rx="14" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="172,226 340,226 356,356 156,356" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<rect x="116" y="236" width="52" height="104" rx="18" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="344" y="236" width="52" height="104" rx="18" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="288" r="28" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<path d="M244,288 A12,12 0 1,1 268,288" fill="none" stroke="{S}" stroke-width="5"/>',
            f'<path d="M188,218 C188,126 324,126 324,218 Z" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="244,132 256,92 268,132" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="228" cy="184" r="13" fill="{eye}"/><circle cx="284" cy="184" r="13" fill="{eye}"/>',
        ]
    elif dex == 623:  # Golurk: towering colossal mecha-golem + massive angled shoulder pauldrons + golden bandolier seal + gauntlets
        s += [
            f'<polygon points="104,196 188,166 196,266 86,256" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="408,196 324,166 316,266 426,256" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<rect x="76" y="256" width="68" height="118" rx="16" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="368" y="256" width="68" height="118" rx="16" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="156" y="196" width="200" height="156" rx="22" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="162,346 350,346 376,418 136,418" fill="{c3}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<line x1="168" y1="212" x2="344" y2="332" stroke="{c2}" stroke-width="24" stroke-linecap="round"/>',
            f'<rect x="156" y="328" width="200" height="28" rx="8" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="272" r="24" fill="{eye}" stroke="{S}" stroke-width="6"/>',
            f'<rect x="208" y="102" width="96" height="92" rx="20" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="242,102 256,64 270,102" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="234" cy="148" r="11" fill="{eye}"/><circle cx="278" cy="148" r="11" fill="{eye}"/>',
        ]
    elif dex == 624:  # Pawniard: petite agile blade-pawn + oversized crimson helmet + upright steel forehead blade + arm blades
        s += [
            f'<polygon points="244,124 256,62 268,124" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="184,296 106,336 138,356 204,316" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="328,296 406,336 374,356 308,316" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="256" cy="336" rx="58" ry="68" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<line x1="202" y1="316" x2="310" y2="316" stroke="{c3}" stroke-width="10"/>',
            f'<line x1="208" y1="346" x2="304" y2="346" stroke="{c3}" stroke-width="10"/>',
            f'<circle cx="256" cy="196" r="72" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="196" y="182" width="120" height="36" rx="12" fill="{c2}"/>',
            f'<circle cx="228" cy="200" r="12" fill="{eye}"/><circle cx="284" cy="200" r="12" fill="{eye}"/>',
        ]
    elif dex == 625:  # Bisharp: tall armored samurai-bishop + golden double-axe crown + jutting silver rib-blades + wrist guillotines
        s += [
            f'<polygon points="218,128 256,58 294,128 256,144" fill="{eye}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="164,264 68,296 96,356 184,316" fill="{c3}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="348,264 444,296 416,356 328,316" fill="{c3}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="178,246 334,246 312,412 200,412" fill="{c2}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="296" rx="76" ry="58" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="146,278 366,278 346,298 166,298" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<polygon points="154,316 358,316 338,336 174,336" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<polygon points="204,176 256,126 308,176 292,232 220,232" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<rect x="212" y="172" width="88" height="26" rx="8" fill="{c2}"/>',
            f'<circle cx="234" cy="185" r="10" fill="{eye}"/><circle cx="278" cy="185" r="10" fill="{eye}"/>',
        ]
    elif dex == 626:  # Bouffalant: charging bison + massive round fluffy afro + twin gold-ringed horns
        s += [
            f'<path d="M156,196 Q96,156 116,104 M356,196 Q416,156 396,104" fill="none" stroke="{c3}" stroke-width="24" stroke-linecap="round"/>',
            f'<circle cx="256" cy="216" r="112" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="326" rx="92" ry="72" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="222" cy="242" r="12" fill="#fff"/><circle cx="290" cy="242" r="12" fill="#fff"/>',
        ]
    elif dex == 627:  # Rufflet: plump fluffy eaglet chick + single red-tipped top plume + tucked little wings + sturdy talons
        s += [
            f'<polygon points="244,126 256,64 268,126" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="248,92 256,64 264,92" fill="{c3}"/>',
            f'<ellipse cx="164" cy="316" rx="34" ry="56" transform="rotate(18 164 316)" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="348" cy="316" rx="34" ry="56" transform="rotate(-18 348 316)" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="316" rx="84" ry="78" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M216,386 L204,418 M232,386 L232,418 M280,386 L280,418 M296,386 L308,418" stroke="{eye}" stroke-width="12" stroke-linecap="round"/>',
            f'<circle cx="256" cy="196" r="76" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="236,204 256,242 276,204" fill="{eye}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<circle cx="222" cy="188" r="11" fill="{S}"/><circle cx="290" cy="188" r="11" fill="{S}"/>',
        ]
    elif dex == 628:  # Braviary: majestic soaring war-eagle + huge layered crimson wings + 3-feather war-bonnet crest
        s += [
            f'<polygon points="172,246 48,124 72,242 108,332 198,296" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="340,246 464,124 440,242 404,332 314,296" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="196,356 256,426 316,356" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="306" rx="84" ry="82" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="214,142 184,74 236,122" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="242,126 256,60 270,126" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="298,142 328,74 276,122" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="176" r="58" fill="{c3}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="236,184 256,228 276,184" fill="{eye}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="216,162 244,174 220,178" fill="{S}"/><polygon points="296,162 268,174 292,178" fill="{S}"/>',
        ]
    elif dex == 629:  # Vullaby: plump little vulture chick wearing cracked white skull-shell diaper + pink bald head
        s += [
            f'<ellipse cx="164" cy="286" rx="34" ry="44" transform="rotate(24 164 286)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="348" cy="286" rx="34" ry="44" transform="rotate(-24 348 286)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="312" rx="86" ry="76" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M168,306 L196,284 L226,306 L256,284 L286,306 L316,284 L344,306 C344,378 304,404 256,404 C208,404 168,378 168,306 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<circle cx="228" cy="346" r="14" fill="{S}"/><circle cx="284" cy="346" r="14" fill="{S}"/>',
            f'<circle cx="256" cy="192" r="64" fill="{c3}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="238,202 256,236 274,202" fill="{eye}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="228" cy="184" r="10" fill="{S}"/><circle cx="284" cy="184" r="10" fill="{S}"/>',
        ]
    elif dex == 630:  # Mandibuzz: wide-winged menacing vulture + bone hairpin crest + shaggy white neck ruff + rib-bone apron
        s += [
            f'<polygon points="172,256 54,142 84,326 196,296" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="340,256 458,142 428,326 316,296" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="322" rx="84" ry="82" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="196,342 316,342 296,402 216,402" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="248" rx="92" ry="38" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<line x1="184" y1="112" x2="328" y2="112" stroke="{c2}" stroke-width="16" stroke-linecap="round"/>',
            f'<circle cx="182" cy="112" r="12" fill="{c2}" stroke="{S}" stroke-width="5"/><circle cx="330" cy="112" r="12" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="256" cy="172" r="54" fill="{c3}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="236,184 256,222 276,184" fill="{eye}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="232" cy="168" r="9" fill="{S}"/><circle cx="280" cy="168" r="9" fill="{S}"/>',
        ]
    elif dex == 631:  # Heatmor: fiery furnace anteater + long snout pipe + roaring flame tongue
        s += [
            f'<ellipse cx="256" cy="306" rx="108" ry="92" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="196" y="256" width="120" height="44" rx="14" fill="{c2}"/>',
            f'<circle cx="256" cy="182" r="58" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M256,204 Q326,226 376,186" fill="none" stroke="{c3}" stroke-width="18" stroke-linecap="round"/>',
            f'<circle cx="226" cy="176" r="11" fill="{eye}"/><circle cx="286" cy="176" r="11" fill="{eye}"/>',
        ]
    elif dex == 632:  # Durant: steel-plated iron ant + crimson glowing eyes + twin metallic mandibles
        s += [
            f'<ellipse cx="256" cy="284" rx="126" ry="82" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="256" r="68" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="222" cy="242" r="16" fill="{c3}" stroke="{S}" stroke-width="5"/><circle cx="290" cy="242" r="16" fill="{c3}" stroke="{S}" stroke-width="5"/>',
        ]
    elif dex == 633:  # Deino: small quadrupedal blind baby dragon + thick shaggy black fur hood covering eyes
        s += [
            f'<rect x="184" y="346" width="38" height="58" rx="14" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="290" y="346" width="38" height="58" rx="14" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="316" rx="86" ry="68" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="312" r="14" fill="{c3}"/>',
            f'<circle cx="256" cy="202" r="68" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M178,226 C176,112 336,112 334,226 L306,204 L282,226 L256,204 L230,226 L204,204 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="242,126 256,82 270,126" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="236,248 246,262 256,248 266,262 276,248" fill="{eye}"/>',
        ]
    elif dex == 634:  # Zweilous: twin-headed quadrupedal dark dragon + two diverging shaggy hooded heads + little magenta wing buds
        s += [
            f'<polygon points="184,266 132,226 164,296" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="328,266 380,226 348,296" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<rect x="176" y="352" width="42" height="58" rx="14" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="294" y="352" width="42" height="58" rx="14" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="316" rx="94" ry="74" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M222,262 L176,176 M290,262 L336,176" stroke="{c1}" stroke-width="38" stroke-linecap="round"/>',
            f'<circle cx="172" cy="166" r="52" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M118,176 C120,98 224,98 226,176 L196,158 L172,176 L146,158 Z" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="340" cy="166" r="52" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M286,176 C288,98 392,98 394,176 L364,158 L340,176 L314,158 Z" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="154,202 172,216 190,202" fill="{eye}"/><polygon points="322,202 340,216 358,202" fill="{eye}"/>',
        ]
    elif dex == 635:  # Hydreigon: floating 3-headed dark hydra + 6 jagged shadow wings + magenta petal collar + two hand-puppet heads
        s += [
            f'<polygon points="172,216 56,102 108,236" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="168,266 48,226 112,306" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="184,316 82,346 156,376" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="340,216 456,102 404,236" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="344,266 464,226 400,306" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="328,316 430,346 356,376" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="212,356 256,426 300,356" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="306" rx="76" ry="86" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<line x1="212" y1="306" x2="300" y2="306" stroke="{c3}" stroke-width="14" stroke-linecap="round"/>',
            f'<line x1="222" y1="338" x2="290" y2="338" stroke="{c3}" stroke-width="14" stroke-linecap="round"/>',
            f'<circle cx="122" cy="256" r="40" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="390" cy="256" r="40" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="114" cy="252" r="8" fill="{c3}"/><circle cx="398" cy="252" r="8" fill="{c3}"/>',
            f'<circle cx="256" cy="176" r="76" fill="none" stroke="{c3}" stroke-width="18" stroke-dasharray="20 12"/>',
            f'<circle cx="256" cy="176" r="56" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="234" cy="172" r="11" fill="{c3}"/><circle cx="278" cy="172" r="11" fill="{c3}"/>',
        ]
    elif dex == 636:  # Larvesta: fuzzy crawling white caterpillar + 5 crimson flame horns radiating around head + dark segmented tail
        s += [
            f'<ellipse cx="326" cy="326" rx="88" ry="52" fill="{c3}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="154,196 86,142 172,162" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="196,154 166,76 226,136" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="246,142 256,64 266,142" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="286,136 346,76 316,154" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="340,162 426,142 358,196" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="242" cy="276" rx="102" ry="88" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="204" cy="256" r="18" fill="{eye}" stroke="{S}" stroke-width="5"/><circle cx="272" cy="256" r="18" fill="{eye}" stroke="{S}" stroke-width="5"/>',
        ]
    elif dex == 637:  # Volcarona: radiant 6-winged solar seraph moth + bold dark sun-spots + fluffy white collar + cyan eyes
        s += [
            f'<ellipse cx="128" cy="162" rx="92" ry="44" transform="rotate(-32 128 162)" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="384" cy="162" rx="92" ry="44" transform="rotate(32 384 162)" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="116" cy="256" rx="88" ry="40" transform="rotate(-4 116 256)" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="396" cy="256" rx="88" ry="40" transform="rotate(4 396 256)" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="146" cy="342" rx="78" ry="34" transform="rotate(28 146 342)" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="366" cy="342" rx="78" ry="34" transform="rotate(-28 366 342)" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="118" cy="158" r="16" fill="{c3}"/><circle cx="394" cy="158" r="16" fill="{c3}"/>',
            f'<circle cx="106" cy="256" r="14" fill="{c3}"/><circle cx="406" cy="256" r="14" fill="{c3}"/>',
            f'<ellipse cx="256" cy="336" rx="48" ry="72" fill="{c3}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="236" rx="68" ry="62" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="176" r="42" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="236" cy="174" r="13" fill="{eye}" stroke="{S}" stroke-width="4"/><circle cx="276" cy="174" r="13" fill="{eye}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 638:  # Cobalion: noble tall armored steel-blue stag-knight + sweeping golden lightning horns + goatee + dark greaves
        s += [
            f'<path d="M224,136 L176,84 L198,64 M288,136 L336,84 L314,64" fill="none" stroke="{c2}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<rect x="184" y="346" width="32" height="72" rx="10" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="296" y="346" width="32" height="72" rx="10" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="312" rx="88" ry="68" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="172,262 256,288 340,262 326,226 186,226" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<rect x="232" y="162" width="48" height="96" rx="20" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="212,158 256,116 300,158 276,204 236,204" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="244,202 256,246 268,202" fill="{eye}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="234" cy="164" r="9" fill="{c2}"/><circle cx="278" cy="164" r="9" fill="{c2}"/>',
        ]
    elif dex == 639:  # Terrakion: massive heavy rocky bull-ox juggernaut + wide curving orange-tipped horns + broad boulder hump
        s += [
            f'<path d="M192,164 Q102,148 92,88 M320,164 Q410,148 420,88" fill="none" stroke="{c3}" stroke-width="24" stroke-linecap="round"/>',
            f'<rect x="156" y="346" width="52" height="68" rx="14" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="304" y="346" width="52" height="68" rx="14" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="296" rx="126" ry="96" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="154,242 358,242 332,316 180,316" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<rect x="192" y="142" width="128" height="96" rx="26" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="206" y="142" width="100" height="28" rx="8" fill="{c3}"/>',
            f'<circle cx="226" cy="192" r="12" fill="{eye}"/><circle cx="286" cy="192" r="12" fill="{eye}"/>',
        ]
    elif dex == 640:  # Virizion: slender graceful emerald gazelle + curved sweeping leaf-antlers + pink-edged leaf collar
        s += [
            f'<path d="M236,128 Q174,62 126,96 M276,128 Q338,62 386,96" fill="none" stroke="{c1}" stroke-width="16" stroke-linecap="round"/>',
            f'<rect x="196" y="346" width="26" height="74" rx="10" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<rect x="290" y="346" width="26" height="74" rx="10" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="256" cy="316" rx="74" ry="62" fill="{c3}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="196,256 122,206 184,284" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="316,256 390,206 328,284" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M188,248 Q256,286 324,248" fill="none" stroke="{c2}" stroke-width="14" stroke-linecap="round"/>',
            f'<rect x="236" y="152" width="40" height="106" rx="18" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="148" rx="46" ry="42" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="236" cy="146" r="9" fill="{eye}"/><circle cx="276" cy="146" r="9" fill="{eye}"/>',
        ]
    elif dex == 641:  # Tornadus: green wind genie rising from billowing white cloud + twin sharp devil horns + coiled purple vortex tail
        s += [
            f'<path d="M326,348 C436,346 446,204 374,176" fill="none" stroke="{c2}" stroke-width="22" stroke-linecap="round"/>',
            f'<circle cx="418" cy="276" r="14" fill="{c1}" stroke="{S}" stroke-width="5"/><circle cx="386" cy="186" r="14" fill="{c1}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="192" cy="362" r="48" fill="{c3}" stroke="{S}" stroke-width="8"/><circle cx="256" cy="374" r="56" fill="{c3}" stroke="{S}" stroke-width="8"/><circle cx="320" cy="362" r="48" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="272" rx="88" ry="74" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="222,256 238,274 222,292 206,274" fill="{c2}"/><polygon points="290,256 306,274 290,292 274,274" fill="{c2}"/>',
            f'<polygon points="204,136 176,74 228,118" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="308,136 336,74 284,118" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="112" r="28" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="168" r="54" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M188,186 Q222,222 256,196 Q290,222 324,186" fill="none" stroke="{c3}" stroke-width="18" stroke-linecap="round"/>',
            f'<circle cx="234" cy="162" r="10" fill="{eye}"/><circle cx="278" cy="162" r="10" fill="{eye}"/>',
        ]
    elif dex == 642:  # Thundurus: sky-blue lightning genie + single tall central thunder-horn + zigzag lightning mustache + spiked orb tail
        s += [
            f'<path d="M186,348 C82,336 74,204 136,162" fill="none" stroke="{c2}" stroke-width="16" stroke-linecap="round"/>',
            f'<circle cx="96" cy="276" r="20" fill="{c2}" stroke="{S}" stroke-width="6"/><circle cx="122" cy="176" r="20" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="192" cy="362" r="48" fill="{c3}" stroke="{S}" stroke-width="8"/><circle cx="256" cy="374" r="56" fill="{c3}" stroke="{S}" stroke-width="8"/><circle cx="320" cy="362" r="48" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="272" rx="88" ry="74" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="218" cy="274" r="16" fill="{c2}"/><circle cx="294" cy="274" r="16" fill="{c2}"/>',
            f'<polygon points="242,126 256,58 270,126" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="168" r="54" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polyline points="178,196 208,180 232,204 256,188 280,204 304,180 334,196" fill="none" stroke="{c3}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<circle cx="234" cy="160" r="10" fill="{eye}"/><circle cx="278" cy="160" r="10" fill="{eye}"/>',
        ]
    elif dex == 643:  # Reshiram: angelic pure-white fire dragon + long ringed neck + feathered angel-wings + blazing orange jet-turbine tail
        s += [
            f'<polygon points="184,256 48,118 76,256 124,336 204,296" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="328,256 464,118 436,256 388,336 308,296" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="216,356 296,356 314,424 198,424" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="406" rx="44" ry="18" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="256" cy="306" rx="76" ry="82" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="234" y="168" width="44" height="92" rx="18" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<line x1="228" y1="202" x2="284" y2="202" stroke="{c2}" stroke-width="12"/><line x1="228" y1="228" x2="284" y2="228" stroke="{c2}" stroke-width="12"/>',
            f'<polygon points="218,146 154,92 232,126" fill="{c1}" stroke="{S}" stroke-width="8"/><polygon points="294,146 358,92 280,126" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="148" r="46" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="236" cy="146" r="11" fill="{eye}"/><circle cx="276" cy="146" r="11" fill="{eye}"/>',
        ]
    elif dex == 644:  # Zekrom: armored obsidian thunder-dragon + jagged bat-wings + glowing cyan lightning crest & ribbed generator tail
        s += [
            f'<polygon points="172,246 52,136 86,284 134,264 116,336 196,296" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="340,246 460,136 426,284 378,264 396,336 316,296" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="212,346 300,346 276,426 236,426" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<line x1="222" y1="376" x2="290" y2="376" stroke="{c3}" stroke-width="12"/><line x1="230" y1="402" x2="282" y2="402" stroke="{c3}" stroke-width="12"/>',
            f'<ellipse cx="256" cy="296" rx="92" ry="86" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="204,256 308,256 284,336 228,336" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="238,128 256,58 274,128" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="196,172 256,118 316,172 296,226 216,226" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<circle cx="230" cy="174" r="12" fill="{eye}"/><circle cx="282" cy="174" r="12" fill="{eye}"/>',
        ]
    elif dex == 645:  # Landorus: broad orange harvest genie + flat terraced brow-crown + swirling white mustache + gnarled pod tail
        s += [
            f'<path d="M186,356 Q106,368 88,286 Q116,264 134,296" fill="none" stroke="{c1}" stroke-width="24" stroke-linecap="round"/>',
            f'<circle cx="96" cy="296" r="14" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="192" cy="362" r="48" fill="{c2}" stroke="{S}" stroke-width="8"/><circle cx="256" cy="374" r="56" fill="{c2}" stroke="{S}" stroke-width="8"/><circle cx="320" cy="362" r="48" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="272" rx="96" ry="76" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="196" y="256" width="120" height="34" rx="14" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="222" cy="242" r="12" fill="{c3}"/><circle cx="290" cy="242" r="12" fill="{c3}"/>',
            f'<rect x="182" y="96" width="148" height="36" rx="14" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="212,96 256,64 300,96" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="168" r="56" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M182,196 Q256,232 330,196" fill="none" stroke="{c2}" stroke-width="22" stroke-linecap="round"/>',
            f'<circle cx="232" cy="162" r="10" fill="{eye}"/><circle cx="280" cy="162" r="10" fill="{eye}"/>',
        ]
    elif dex == 646:  # Kyurem: hunched jagged slate-grey dragon + asymmetric frozen ice glacier wings + sharp icy mask + yellow eyes
        s += [
            f'<polygon points="178,246 56,148 92,248 64,306 184,296" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="334,246 446,118 424,232 454,284 328,296" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="208,356 256,424 304,356" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="306" rx="88" ry="82" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="184,204 256,108 328,204 294,252 218,252" fill="{c2}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="222,132 256,74 290,132" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="214,186 244,198 218,206" fill="{c3}"/><polygon points="298,186 268,198 294,206" fill="{c3}"/>',
        ]
    elif dex == 647:  # Keldeo: spirited young unicorn colt + bold upright horn + lush crimson mane + 3 cyan brow feathers + blue hooves
        s += [
            f'<path d="M296,296 Q396,266 406,356 Q364,376 316,336 Z" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="192" y="348" width="32" height="68" rx="10" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="288" y="348" width="32" height="68" rx="10" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="192" y="388" width="32" height="28" rx="6" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<rect x="288" y="388" width="32" height="28" rx="6" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="256" cy="316" rx="82" ry="64" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="212" r="76" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="236,136 256,58 276,136" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="196,158 148,112 222,142" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="316,158 364,112 290,142" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="186" r="52" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="234" cy="182" r="11" fill="{eye}"/><circle cx="278" cy="182" r="11" fill="{eye}"/>',
        ]
    elif dex == 648:  # Meloetta: musical muse diva + staff-lined emerald hair + treble-clef headset
        s += [
            f'<path d="M168,176 C146,356 226,386 256,356 C286,386 366,356 344,176 Z" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="316" rx="58" ry="74" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="182" r="58" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="232" cy="182" r="12" fill="{eye}"/><circle cx="280" cy="182" r="12" fill="{eye}"/>',
        ]
    elif dex == 649:  # Genesect: cybernetic armored prehistoric insect + iconic shoulder plasma cannon + red visor eyes
        s += [
            f'<rect x="176" y="88" width="160" height="58" rx="18" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="306" rx="92" ry="92" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="186" r="60" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="206" y="168" width="100" height="28" rx="8" fill="{c3}"/>',
            f'<circle cx="232" cy="182" r="10" fill="{eye}"/><circle cx="280" cy="182" r="10" fill="{eye}"/>',
        ]

    return [x for x in s if x]
