"""Bespoke stylized-geometric SVG creature specs for Sinnoh #441-#493 + Rotom/Origin/Shaymin/Hippo forms."""
from __future__ import annotations
from typing import Dict, List

SPECIES_BATCH_441_493: Dict[int, dict] = {
    441: {"n": "Chatot",     "np": ("#182d42","#1e293b","#38bdf8","#facc15","#22c55e"), "sp": ("#241d42","#312e81","#f472b6","#facc15","#ef4444"), "sc": 0.93},
    442: {"n": "Spiritomb",  "np": ("#2b1a3d","#a855f7","#22c55e","#78716c","#facc15"), "sp": ("#163242","#38bdf8","#c084fc","#78716c","#facc15"), "sc": 0.98},
    443: {"n": "Gible",      "np": ("#1a2b42","#3b82f6","#ef4444","#cbd5e1","#1e293b"), "sp": ("#162a42","#2563eb","#facc15","#cbd5e1","#1e293b"), "sc": 0.91},
    444: {"n": "Gabite",     "np": ("#182942","#2563eb","#ef4444","#facc15","#1e293b"), "sp": ("#162445","#1d4ed8","#ef4444","#facc15","#1e293b"), "sc": 0.96},
    445: {"n": "Garchomp",   "np": ("#182440","#1e3a8a","#dc2626","#facc15","#f8fafc"), "sp": ("#1f2336","#334155","#dc2626","#facc15","#f8fafc"), "sc": 1.00},
    446: {"n": "Munchlax",   "np": ("#15303d","#0f766e","#fef3c7","#0d9488","#1e293b"), "sp": ("#162a45","#2563eb","#fef3c7","#1d4ed8","#1e293b"), "sc": 0.92},
    447: {"n": "Riolu",      "np": ("#162a45","#3b82f6","#1e293b","#dc2626","#f8fafc"), "sp": ("#3a3114","#facc15","#1e293b","#dc2626","#f8fafc"), "sc": 0.92},
    448: {"n": "Lucario",    "np": ("#162945","#2563eb","#1e293b","#fef08a","#dc2626"), "sp": ("#3a3014","#eab308","#1e293b","#38bdf8","#dc2626"), "sc": 1.00},
    449: {"n": "Hippopotas", "np": ("#382e1c","#d4a359","#9a5b32","#fef3c7","#1e293b"), "sp": ("#333318","#a3a642","#787136","#fef3c7","#1e293b"), "sc": 0.92},
    450: {"n": "Hippowdon",  "np": ("#382c1a","#ca8a3e","#78350f","#fef3c7","#dc2626"), "sp": ("#2e331a","#849438","#4d5e24","#fef3c7","#dc2626"), "sc": 1.00},
    451: {"n": "Skorupi",    "np": ("#2b1e40","#7e22ce","#c084fc","#f8fafc","#1e293b"), "sp": ("#3d1c22","#dc2626","#f87171","#f8fafc","#1e293b"), "sc": 0.92},
    452: {"n": "Drapion",    "np": ("#291a40","#6b21a8","#a855f7","#38bdf8","#ef4444"), "sp": ("#3d1c26","#be123c","#fb7185","#38bdf8","#facc15"), "sc": 1.00},
    453: {"n": "Croagunk",   "np": ("#1a2a45","#3b82f6","#f97316","#1e293b","#facc15"), "sp": ("#163838","#2dd4bf","#f43f5e","#1e293b","#facc15"), "sc": 0.92},
    454: {"n": "Toxicroak",  "np": ("#182645","#2563eb","#dc2626","#1e293b","#facc15"), "sp": ("#163838","#14b8a6","#f43f5e","#1e293b","#facc15"), "sc": 0.99},
    455: {"n": "Carnivine",  "np": ("#1f381c","#84cc16","#ef4444","#facc15","#1e293b"), "sp": ("#2d381c","#a3e635","#f97316","#fde047","#1e293b"), "sc": 0.98},
    456: {"n": "Finneon",    "np": ("#182a45","#1e293b","#38bdf8","#f472b6","#f8fafc"), "sp": ("#33261c","#573b22","#facc15","#f472b6","#f8fafc"), "sc": 0.91},
    457: {"n": "Lumineon",   "np": ("#162642","#1e293b","#38bdf8","#f472b6","#f8fafc"), "sp": ("#33241c","#573b22","#facc15","#f472b6","#f8fafc"), "sc": 0.98},
    458: {"n": "Mantyke",    "np": ("#162c45","#38bdf8","#bae6fd","#2563eb","#1e293b"), "sp": ("#163442","#22d3ee","#e0f2fe","#0284c7","#1e293b"), "sc": 0.92},
    459: {"n": "Snover",     "np": ("#1e3824","#f8fafc","#22c55e","#9a5b32","#1e293b"), "sp": ("#162c42","#f8fafc","#3b82f6","#9a5b32","#1e293b"), "sc": 0.92},
    460: {"n": "Abomasnow",  "np": ("#1c3824","#f8fafc","#22c55e","#38bdf8","#facc15"), "sp": ("#162a45","#f8fafc","#3b82f6","#60a5fa","#facc15"), "sc": 1.00},
    461: {"n": "Weavile",    "np": ("#1c2236","#1e293b","#ef4444","#facc15","#f8fafc"), "sp": ("#3d2036","#ec4899","#facc15","#fef08a","#f8fafc"), "sc": 0.99},
    462: {"n": "Magnezone",  "np": ("#242936","#94a3b8","#ef4444","#3b82f6","#dc2626"), "sp": ("#242938","#cbd5e1","#3b82f6","#facc15","#38bdf8"), "sc": 1.00},
    463: {"n": "Lickilicky", "np": ("#3d2232","#f472b6","#fef3c7","#f43f5e","#1e293b"), "sp": ("#3a3114","#facc15","#fef9c3","#f472b6","#1e293b"), "sc": 0.99},
    464: {"n": "Rhyperior",  "np": ("#33241c","#475569","#f97316","#cbd5e1","#ef4444"), "sp": ("#382c16","#78716c","#facc15","#e2e8f0","#ef4444"), "sc": 1.00},
    465: {"n": "Tangrowth",  "np": ("#182845","#1d4ed8","#ef4444","#0f172a","#f8fafc"), "sp": ("#1c3820","#22c55e","#ef4444","#0f172a","#f8fafc"), "sc": 1.00},
    466: {"n": "Electivire", "np": ("#3a3014","#facc15","#1e293b","#ef4444","#38bdf8"), "sp": ("#3d2714","#f59e0b","#1e293b","#38bdf8","#60a5fa"), "sc": 1.00},
    467: {"n": "Magmortar",  "np": ("#3d1c1c","#ef4444","#facc15","#f472b6","#1e293b"), "sp": ("#3d1e32","#ec4899","#facc15","#f9a8d4","#1e293b"), "sc": 1.00},
    468: {"n": "Togekiss",   "np": ("#262c3d","#f8fafc","#ef4444","#2563eb","#1e293b"), "sp": ("#383124","#fef9c3","#ef4444","#2563eb","#1e293b"), "sc": 1.00},
    469: {"n": "Yanmega",    "np": ("#1a3824","#16a34a","#dc2626","#bae6fd","#facc15"), "sp": ("#162c45","#0ea5e9","#ef4444","#bae6fd","#facc15"), "sc": 1.00},
    470: {"n": "Leafeon",    "np": ("#24381e","#fef3c7","#22c55e","#9a5b32","#1e293b"), "sp": ("#2c381a","#fde68a","#4ade80","#78350f","#1e293b"), "sc": 0.98},
    471: {"n": "Glaceon",    "np": ("#162e42","#bae6fd","#38bdf8","#0284c7","#1e293b"), "sp": ("#182c45","#e0f2fe","#60a5fa","#1d4ed8","#1e293b"), "sc": 0.98},
    472: {"n": "Gliscor",    "np": ("#261e40","#5b21b6","#f43f5e","#facc15","#f8fafc"), "sp": ("#162c45","#2563eb","#facc15","#fef08a","#f8fafc"), "sc": 0.99},
    473: {"n": "Mamoswine",  "np": ("#36261c","#9a5b32","#f8fafc","#38bdf8","#1e293b"), "sp": ("#2a381a","#65a30d","#f8fafc","#38bdf8","#1e293b"), "sc": 1.00},
    474: {"n": "Porygon-Z",  "np": ("#3d1e2b","#f43f5e","#38bdf8","#facc15","#1e293b"), "sp": ("#1b2a47","#6366f1","#38bdf8","#facc15","#1e293b"), "sc": 0.98},
    475: {"n": "Gallade",    "np": ("#1c3828","#f8fafc","#22c55e","#ef4444","#38bdf8"), "sp": ("#182a45","#f8fafc","#3b82f6","#f97316","#60a5fa"), "sc": 1.00},
    476: {"n": "Probopass",  "np": ("#1c2a42","#3b82f6","#ef4444","#1e293b","#facc15"), "sp": ("#3a3014","#eab308","#ef4444","#1e293b","#fde047"), "sc": 0.99},
    477: {"n": "Dusknoir",   "np": ("#222430","#334155","#facc15","#dc2626","#cbd5e1"), "sp": ("#182640","#1e3a8a","#facc15","#dc2626","#cbd5e1"), "sc": 1.00},
    478: {"n": "Froslass",   "np": ("#222c42","#f8fafc","#ef4444","#a855f7","#38bdf8"), "sp": ("#262442","#f8fafc","#ec4899","#a855f7","#38bdf8"), "sc": 0.99},
    479: {"n": "Rotom",      "np": ("#3d2416","#f97316","#38bdf8","#facc15","#f8fafc"), "sp": ("#3d1c24","#ef4444","#67e8f9","#facc15","#f8fafc"), "sc": 0.94},
    480: {"n": "Uxie",       "np": ("#3a3116","#facc15","#cbd5e1","#dc2626","#1e293b"), "sp": ("#3b2b14","#f59e0b","#fef3c7","#dc2626","#1e293b"), "sc": 0.96},
    481: {"n": "Mesprit",    "np": ("#3d2232","#f472b6","#cbd5e1","#dc2626","#facc15"), "sp": ("#3d242a","#fb7185","#fef3c7","#dc2626","#facc15"), "sc": 0.96},
    482: {"n": "Azelf",      "np": ("#162c45","#38bdf8","#cbd5e1","#dc2626","#facc15"), "sp": ("#163442","#22d3ee","#fef3c7","#dc2626","#facc15"), "sc": 0.96},
    483: {"n": "Dialga",     "np": ("#162645","#1d4ed8","#cbd5e1","#38bdf8","#dc2626"), "sp": ("#163834","#0d9488","#cbd5e1","#5eead4","#dc2626"), "sc": 1.00},
    484: {"n": "Palkia",     "np": ("#33203d","#f1f5f9","#ec4899","#a855f7","#facc15"), "sp": ("#3d1e34","#fce7f3","#f43f5e","#ec4899","#facc15"), "sc": 1.00},
    485: {"n": "Heatran",    "np": ("#3d2018","#9a5b32","#94a3b8","#f97316","#ef4444"), "sp": ("#3d1c22","#b91c1c","#cbd5e1","#a855f7","#facc15"), "sc": 1.00},
    486: {"n": "Regigigas",  "np": ("#33301c","#f8fafc","#facc15","#22c55e","#1e293b"), "sp": ("#1c2845","#f8fafc","#3b82f6","#22c55e","#1e293b"), "sc": 1.00},
    487: {"n": "Giratina",   "np": ("#29202e","#cbd5e1","#facc15","#dc2626","#1e293b"), "sp": ("#1a2b3d","#fef3c7","#94a3b8","#38bdf8","#1e293b"), "sc": 1.00},
    488: {"n": "Cresselia",  "np": ("#332440","#facc15","#f472b6","#38bdf8","#f8fafc"), "sp": ("#261e45","#38bdf8","#a855f7","#c084fc","#f8fafc"), "sc": 1.00},
    489: {"n": "Phione",     "np": ("#162d45","#38bdf8","#ef4444","#facc15","#1e293b"), "sp": ("#163840","#22d3ee","#ef4444","#facc15","#1e293b"), "sc": 0.91},
    490: {"n": "Manaphy",    "np": ("#162c45","#38bdf8","#ef4444","#facc15","#2563eb"), "sp": ("#163840","#67e8f9","#ef4444","#facc15","#0284c7"), "sc": 0.92},
    491: {"n": "Darkrai",    "np": ("#1c1b29","#1e293b","#dc2626","#f8fafc","#38bdf8"), "sp": ("#2a1b3d","#312e81","#ec4899","#f8fafc","#22c55e"), "sc": 1.00},
    492: {"n": "Shaymin",    "np": ("#1e3820","#f8fafc","#22c55e","#f472b6","#1e293b"), "sp": ("#163834","#f8fafc","#2dd4bf","#f472b6","#1e293b"), "sc": 0.92},
    493: {"n": "Arceus",     "np": ("#333024","#f8fafc","#facc15","#22c55e","#dc2626"), "sp": ("#3a3118","#fef08a","#f59e0b","#22c55e","#dc2626"), "sc": 1.00},
}

REGIONAL_OVERRIDES_441_493: Dict[str, dict] = {
    "f-449-macho":      {"np": ("#382e1c","#d4a359","#9a5b32","#fef3c7","#1e293b"), "sp": ("#333318","#a3a642","#787136","#fef3c7","#1e293b")},
    "f-449-hembra":     {"np": ("#33261a","#78350f","#d4a359","#fef3c7","#1e293b"), "sp": ("#2c2e1c","#575336","#a3a642","#fef3c7","#1e293b")},
    "f-450-macho":      {"np": ("#382c1a","#ca8a3e","#78350f","#fef3c7","#dc2626"), "sp": ("#2e331a","#849438","#4d5e24","#fef3c7","#dc2626")},
    "f-450-hembra":     {"np": ("#22242c","#334155","#1e293b","#cbd5e1","#dc2626"), "sp": ("#1f242c","#475569","#1e293b","#e2e8f0","#dc2626")},
    "f-479-calor":      {"np": ("#3d1c18","#ef4444","#f97316","#facc15","#f8fafc"), "sp": ("#3d1c26","#e11d48","#f472b6","#facc15","#f8fafc"), "extra_svg": '<rect x="164" y="196" width="184" height="154" rx="22" fill="#ef4444" stroke="#0f172a" stroke-width="9"/><rect x="192" y="236" width="128" height="76" rx="10" fill="#1e293b"/>'},
    "f-479-lavado":     {"np": ("#162a45","#3b82f6","#f97316","#38bdf8","#f8fafc"), "sp": ("#2b1c40","#a855f7","#f43f5e","#60a5fa","#f8fafc"), "extra_svg": '<rect x="168" y="182" width="176" height="176" rx="22" fill="#f97316" stroke="#0f172a" stroke-width="9"/><circle cx="256" cy="276" r="54" fill="#38bdf8" stroke="#0f172a" stroke-width="7"/>'},
    "f-479-frio":       {"np": ("#242442","#a78bfa","#38bdf8","#bae6fd","#f8fafc"), "sp": ("#3b2038","#f472b6","#67e8f9","#bae6fd","#f8fafc"), "extra_svg": '<rect x="182" y="148" width="148" height="226" rx="20" fill="#f97316" stroke="#0f172a" stroke-width="9"/><line x1="182" y1="246" x2="330" y2="246" stroke="#0f172a" stroke-width="8"/>'},
    "f-479-ventilador": {"np": ("#3a3014","#facc15","#f97316","#38bdf8","#f8fafc"), "sp": ("#3d241c","#fb923c","#ef4444","#67e8f9","#f8fafc"), "extra_svg": '<circle cx="256" cy="236" r="78" fill="#f97316" stroke="#0f172a" stroke-width="9"/><circle cx="256" cy="236" r="52" fill="#fef08a" stroke="#0f172a" stroke-width="6"/>'},
    "f-479-corte":      {"np": ("#1c3820","#22c55e","#f97316","#facc15","#f8fafc"), "sp": ("#25381c","#84cc16","#ef4444","#fde047","#f8fafc"), "extra_svg": '<rect x="176" y="212" width="160" height="136" rx="22" fill="#f97316" stroke="#0f172a" stroke-width="9"/><circle cx="176" cy="356" r="24" fill="#1e293b"/><circle cx="336" cy="356" r="24" fill="#1e293b"/>'},
    "f-483-origen":     {"np": ("#162645","#1d4ed8","#e2e8f0","#38bdf8","#dc2626"), "sp": ("#163834","#0d9488","#e2e8f0","#5eead4","#dc2626"), "extra_svg": '<ellipse cx="256" cy="186" rx="146" ry="26" fill="none" stroke="#38bdf8" stroke-width="10"/>'},
    "f-484-origen":     {"np": ("#33203d","#f8fafc","#ec4899","#a855f7","#facc15"), "sp": ("#3d1e34","#fce7f3","#f43f5e","#ec4899","#facc15"), "extra_svg": '<circle cx="154" cy="226" r="26" fill="#ec4899" stroke="#0f172a" stroke-width="7"/><circle cx="358" cy="226" r="26" fill="#ec4899" stroke="#0f172a" stroke-width="7"/>'},
    "f-487-modificada": {"np": ("#29202e","#cbd5e1","#facc15","#dc2626","#1e293b"), "sp": ("#1a2b3d","#fef3c7","#94a3b8","#38bdf8","#1e293b")},
    "f-487-origen":     {"np": ("#291e2e","#cbd5e1","#facc15","#dc2626","#1e293b"), "sp": ("#1a2b3d","#fef3c7","#94a3b8","#38bdf8","#1e293b"), "extra_svg": '<path d="M126,186 L68,126 M386,186 L444,126 M126,284 L68,348 M386,284 L444,348" stroke="#dc2626" stroke-width="14" stroke-linecap="round"/>'},
    "f-492-tierra":     {"np": ("#1e3820","#f8fafc","#22c55e","#f472b6","#1e293b"), "sp": ("#163834","#f8fafc","#2dd4bf","#f472b6","#1e293b")},
    "f-492-cielo":      {"np": ("#1c3820","#f8fafc","#22c55e","#ef4444","#1e293b"), "sp": ("#163834","#f8fafc","#2dd4bf","#f43f5e","#1e293b"), "extra_svg": '<polygon points="164,176 96,126 196,148" fill="#f8fafc" stroke="#0f172a" stroke-width="7"/><polygon points="348,176 416,126 316,148" fill="#f8fafc" stroke="#0f172a" stroke-width="7"/>'},
}


def build_body_441_493(dex: int, c1: str, c2: str, c3: str, eye: str) -> List[str]:
    S = "#0f172a"
    s: List[str] = []

    if dex == 441:  # Chatot: musical-note head parrot + blue/green plumage + yellow collar
        s += [
            f'<path d="M256,162 L256,74 L326,96 L326,126 L278,112 L278,162 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="316" rx="76" ry="78" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="242" rx="72" ry="26" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="186" r="56" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="238,196 256,226 274,196" fill="#f472b6" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="232" cy="178" r="10" fill="#fff"/>',
        ]
    elif dex == 442:  # Spiritomb: swirling spectral vortex emerging from cracked keystone + neon green spiral eyes
        s += [
            f'<path d="M138,246 C116,136 226,84 256,112 C286,84 396,136 374,246 C364,316 148,316 138,246 Z" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="176" cy="162" r="22" fill="{c2}" stroke="{S}" stroke-width="5"/><circle cx="336" cy="162" r="22" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<polygon points="184,316 328,316 306,402 206,402" fill="{c3}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<circle cx="222" cy="212" r="18" fill="{c2}" stroke="{S}" stroke-width="5"/><circle cx="290" cy="212" r="18" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M204,264 L224,252 L244,268 L268,252 L288,268 L308,254" fill="none" stroke="{c2}" stroke-width="10" stroke-linecap="round"/>',
        ]
    elif dex == 443:  # Gible: chunky blue land-shark pup + huge crimson belly/jaw + dorsal fin
        s += [
            f'<polygon points="236,142 256,74 284,142" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="264" r="112" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M156,284 Q256,376 356,284 Z" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="212" cy="222" r="13" fill="{eye}"/><circle cx="300" cy="222" r="13" fill="{eye}"/>',
        ]
    elif dex == 444:  # Gabite: sleek shark-raptor + wing-fin forearms + crimson chest + twin head-pods
        s += [
            f'<polygon points="168,264 88,216 148,326" fill="{c1}" stroke="{S}" stroke-width="8"/><polygon points="344,264 424,216 364,326" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="306" rx="86" ry="88" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="316" rx="54" ry="62" fill="{c2}"/>',
            f'<circle cx="256" cy="176" r="58" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="182" cy="162" rx="34" ry="18" fill="{c1}" stroke="{S}" stroke-width="7"/><ellipse cx="330" cy="162" rx="34" ry="18" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="232" cy="176" r="10" fill="{c3}"/><circle cx="280" cy="176" r="10" fill="{c3}"/>',
        ]
    elif dex == 445:  # Garchomp: apex jet-shark dragon + hammerhead pods + gold chest star + scythe fins
        s += [
            f'<polygon points="164,256 64,196 142,326" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="348,256 448,196 370,326" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="306" rx="92" ry="96" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="204,242 308,242 288,376 224,376" fill="{c2}"/>',
            f'<polygon points="256,246 272,276 256,306 240,276" fill="{c3}"/>',
            f'<rect x="148" y="138" width="216" height="44" rx="22" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="172" r="54" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="232" cy="168" r="10" fill="{c3}"/><circle cx="280" cy="168" r="10" fill="{c3}"/>',
        ]
    elif dex == 446:  # Munchlax: chubby teal bear cub + flared fur skirt + pointed ears + cream face
        s += [
            f'<polygon points="184,162 168,96 226,142" fill="{c1}" stroke="{S}" stroke-width="8"/><polygon points="328,162 344,96 286,142" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="256,216 146,386 366,386" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="204" r="68" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="226" rx="52" ry="38" fill="{c2}"/>',
            f'<circle cx="228" cy="204" r="10" fill="{eye}"/><circle cx="284" cy="204" r="10" fill="{eye}"/>',
        ]
    elif dex == 447:  # Riolu: energetic aura jackal pup + black eye-mask + yellow neck band
        s += [
            f'<ellipse cx="256" cy="316" rx="74" ry="78" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="196" r="66" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="196" y="176" width="120" height="32" rx="14" fill="{c2}"/>',
            f'<circle cx="228" cy="192" r="11" fill="{c3}"/><circle cx="284" cy="192" r="11" fill="{c3}"/>',
        ]
    elif dex == 448:  # Lucario: aura guardian jackal + tall ears + aura sensors + cream chest + paw spike
        s += [
            f'<polygon points="204,158 188,68 238,142" fill="{c1}" stroke="{S}" stroke-width="8"/><polygon points="308,158 324,68 274,142" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="316" rx="76" ry="92" fill="{c3}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="276" r="18" fill="#fff" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="256" cy="182" r="60" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="198" y="164" width="116" height="30" rx="12" fill="{c2}"/>',
            f'<circle cx="228" cy="178" r="10" fill="{eye}"/><circle cx="284" cy="178" r="10" fill="{eye}"/>',
        ]
    elif dex == 449:  # Hippopotas: sand-swimming hippo + big twin nostrils + spotted hide
        s += [
            f'<ellipse cx="256" cy="296" rx="116" ry="88" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="316" rx="92" ry="52" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="218" cy="306" r="14" fill="{S}"/><circle cx="294" cy="306" r="14" fill="{S}"/>',
            f'<circle cx="212" cy="226" r="12" fill="{eye}"/><circle cx="300" cy="226" r="12" fill="{eye}"/>',
        ]
    elif dex == 450:  # Hippowdon: massive sandstorm hippo + gaping tusked maw + glowing crimson eyes
        s += [
            f'<ellipse cx="256" cy="284" rx="134" ry="104" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M148,296 Q256,396 364,296 Z" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="184,296 198,336 212,296" fill="{c3}" stroke="{S}" stroke-width="5"/><polygon points="300,296 314,336 328,296" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="204" cy="226" r="14" fill="{eye}"/><circle cx="308" cy="226" r="14" fill="{eye}"/>',
        ]
    elif dex == 451:  # Skorupi: segmented purple scorpion + oversized raised tail stinger + pincers
        s += [
            f'<path d="M296,316 C406,296 406,112 296,112" fill="none" stroke="{c1}" stroke-width="26" stroke-linecap="round"/>',
            f'<polygon points="296,88 264,112 296,136" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="226" cy="296" rx="86" ry="74" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="204" cy="264" r="14" fill="{c3}" stroke="{S}" stroke-width="4"/><circle cx="248" cy="264" r="14" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="204" cy="264" r="6" fill="{eye}"/><circle cx="248" cy="264" r="6" fill="{eye}"/>',
        ]
    elif dex == 452:  # Drapion: armored titan scorpion + twin towering pincer arms + glowing eyes
        s += [
            f'<path d="M176,276 L96,176 L136,136 L176,196" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M336,276 L416,176 L376,136 L336,196" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="316" rx="102" ry="86" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="206" y="164" width="100" height="86" rx="26" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="232" cy="204" r="12" fill="{c3}"/><circle cx="280" cy="204" r="12" fill="{c3}"/>',
        ]
    elif dex == 453:  # Croagunk: mischievous blue poison frog + puffed orange cheeks + wide toothy grin
        s += [
            f'<ellipse cx="256" cy="316" rx="76" ry="78" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="188" y="296" width="136" height="22" fill="#f8fafc" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="256" cy="196" r="72" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="192" cy="212" r="26" fill="{c2}" stroke="{S}" stroke-width="6"/><circle cx="320" cy="212" r="26" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="226" cy="176" r="14" fill="{eye}" stroke="{S}" stroke-width="4"/><circle cx="286" cy="176" r="14" fill="{eye}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 454:  # Toxicroak: lithe poison-dart warrior frog + puffed crimson vocal sac + fist claws
        s += [
            f'<ellipse cx="256" cy="316" rx="82" ry="88" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="242" r="42" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="172" r="56" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="242,126 256,78 270,126" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="232" cy="168" r="12" fill="{eye}"/><circle cx="280" cy="168" r="12" fill="{eye}"/>',
        ]
    elif dex == 455:  # Carnivine: floating Venus flytrap monster + gaping red-rimmed toothed jaws + leafy arms
        s += [
            f'<path d="M168,284 Q96,264 108,336 M344,284 Q416,264 404,336" fill="none" stroke="{c1}" stroke-width="20" stroke-linecap="round"/>',
            f'<circle cx="256" cy="226" r="102" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M168,226 Q256,316 344,226 Q256,196 168,226 Z" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="222" cy="182" r="12" fill="{c3}"/><circle cx="290" cy="182" r="12" fill="{c3}"/>',
        ]
    elif dex == 456:  # Finneon: butterfly-tailed neon fish + dark/cyan split + pink stripe
        s += [
            f'<polygon points="306,256 426,156 406,256 426,356" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="222" cy="256" rx="96" ry="64" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M132,276 Q222,316 312,276 Z" fill="{c2}"/>',
            f'<line x1="142" y1="264" x2="302" y2="264" stroke="{c3}" stroke-width="10"/>',
            f'<circle cx="176" cy="242" r="12" fill="{eye}"/>',
        ]
    elif dex == 457:  # Lumineon: graceful glowing butterfly-fin fish + sweeping ribbon fins
        s += [
            f'<path d="M256,226 C154,104 68,146 118,246 C88,336 176,386 256,296 Z" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M256,226 C358,104 444,146 394,246 C424,336 336,386 256,296 Z" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="264" rx="54" ry="82" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="168" cy="212" r="18" fill="{c3}"/><circle cx="344" cy="212" r="18" fill="{c3}"/>',
            f'<circle cx="236" cy="232" r="10" fill="{eye}"/><circle cx="276" cy="232" r="10" fill="{eye}"/>',
        ]
    elif dex == 458:  # Mantyke: cheerful baby manta ray + wide sky-blue wings + twin antennae
        s += [
            f'<path d="M256,176 C126,162 68,246 118,306 C176,326 216,346 256,346 C296,346 336,326 394,306 C444,246 386,162 256,176 Z" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="196" cy="236" r="18" fill="{c2}"/><circle cx="316" cy="236" r="18" fill="{c2}"/>',
            f'<circle cx="226" cy="284" r="10" fill="{eye}"/><circle cx="286" cy="284" r="10" fill="{eye}"/>',
        ]
    elif dex == 459:  # Snover: snow-capped little pine sprite + brown trunk feet + green skirt
        s += [
            f'<polygon points="256,96 168,264 344,264" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="154,264 358,264 378,356 134,356" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<rect x="196" y="356" width="44" height="44" rx="12" fill="{c3}" stroke="{S}" stroke-width="7"/><rect x="272" y="356" width="44" height="44" rx="12" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="232" cy="222" r="11" fill="{eye}"/><circle cx="280" cy="222" r="11" fill="{eye}"/>',
        ]
    elif dex == 460:  # Abomasnow: towering snow-yeti pine giant + shaggy white fur + emerald brow/tail
        s += [
            f'<path d="M138,246 L96,368 L176,368 M374,246 L416,368 L336,368" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="306" rx="116" ry="102" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="176,176 256,96 336,176" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="196" r="64" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="228" cy="192" r="12" fill="{eye}"/><circle cx="284" cy="192" r="12" fill="{eye}"/>',
        ]
    elif dex == 461:  # Weavile: razor-clawed dark weasel + iconic crimson feathered fan crest + gold forehead gem
        s += [
            f'<path d="M174,148 C196,68 316,68 338,148 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="316" rx="76" ry="86" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M188,246 L256,284 L324,246 L296,226 L256,246 L216,226 Z" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="186" r="60" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="156" r="12" fill="{c3}"/>',
            f'<circle cx="228" cy="186" r="11" fill="{c2}"/><circle cx="284" cy="186" r="11" fill="{c2}"/>',
        ]
    elif dex == 462:  # Magnezone: UFO metallic saucer + triple red eyes + twin flank horseshoe magnets
        s += [
            f'<path d="M126,226 L84,226 L84,296 L126,296" fill="none" stroke="{c2}" stroke-width="20" stroke-linejoin="round"/>',
            f'<path d="M386,226 L428,226 L428,296 L386,296" fill="none" stroke="{c3}" stroke-width="20" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="264" rx="132" ry="78" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<line x1="256" y1="186" x2="256" y2="104" stroke="{S}" stroke-width="10"/><circle cx="256" cy="96" r="16" fill="#facc15" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="256" cy="264" r="24" fill="{eye}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="176" cy="264" r="16" fill="#fff" stroke="{S}" stroke-width="5"/><circle cx="336" cy="264" r="16" fill="#fff" stroke="{S}" stroke-width="5"/>',
        ]
    elif dex == 463:  # Lickilicky: rotund pink gourmand + giant cream belly bib + curled head tuft + big tongue
        s += [
            f'<circle cx="256" cy="276" r="126" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="316" rx="88" ry="56" fill="{c2}"/>',
            f'<path d="M236,246 Q256,316 276,246 Z" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="218" cy="204" r="12" fill="{eye}"/><circle cx="294" cy="204" r="12" fill="{eye}"/>',
        ]
    elif dex == 464:  # Rhyperior: armored siege titan + bright orange carapace plates + arm cannons
        s += [
            f'<ellipse cx="256" cy="306" rx="116" ry="98" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="164" y="236" width="184" height="106" rx="24" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="182" r="64" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="236,142 256,84 276,142" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="228" cy="182" r="11" fill="{eye}"/><circle cx="284" cy="182" r="11" fill="{eye}"/>',
        ]
    elif dex == 465:  # Tangrowth: colossal tangled vine-bush giant + twin long red-tipped vine arms
        s += [
            f'<circle cx="116" cy="306" r="34" fill="{c2}" stroke="{S}" stroke-width="8"/><circle cx="396" cy="306" r="34" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="264" r="126" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="192" y="216" width="128" height="44" rx="18" fill="{c3}"/>',
            f'<circle cx="226" cy="238" r="14" fill="{eye}"/><circle cx="286" cy="238" r="14" fill="{eye}"/>',
        ]
    elif dex == 466:  # Electivire: massive thunder-gorilla + twin red-tipped voltage cable tails + black stripes
        s += [
            f'<path d="M168,264 Q96,196 116,136 M344,264 Q416,196 396,136" fill="none" stroke="{c2}" stroke-width="16" stroke-linecap="round"/>',
            f'<circle cx="116" cy="136" r="18" fill="{c3}" stroke="{S}" stroke-width="6"/><circle cx="396" cy="136" r="18" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="256" cy="306" rx="116" ry="96" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M188,276 L324,276 M188,326 L324,326" stroke="{c2}" stroke-width="18"/>',
            f'<circle cx="256" cy="182" r="64" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="228" cy="182" r="12" fill="{c3}"/><circle cx="284" cy="182" r="12" fill="{c3}"/>',
        ]
    elif dex == 467:  # Magmortar: flame-armored furnace titan + twin cannon-barrel arms + blazing crest
        s += [
            f'<rect x="84" y="246" width="84" height="58" rx="18" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="344" y="246" width="84" height="58" rx="18" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="296" rx="108" ry="102" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="316" rx="68" ry="56" fill="{c2}"/>',
            f'<circle cx="256" cy="176" r="58" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="232" cy="172" r="11" fill="{c2}"/><circle cx="280" cy="172" r="11" fill="{c2}"/>',
        ]
    elif dex == 468:  # Togekiss: jubilant snow-white jet-dove + wide crescent wings + red/blue triangles
        s += [
            f'<path d="M256,196 C126,112 58,216 118,284 C168,316 216,326 256,326 C296,326 344,316 394,284 C454,216 386,112 256,196 Z" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="196,264 218,296 174,296" fill="{c2}"/><polygon points="316,264 338,296 294,296" fill="{c3}"/>',
            f'<polygon points="222,158 236,112 250,158" fill="{c2}" stroke="{S}" stroke-width="6"/><polygon points="262,158 276,112 290,158" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="232" cy="222" r="10" fill="{eye}"/><circle cx="280" cy="222" r="10" fill="{eye}"/>',
        ]
    elif dex == 469:  # Yanmega: giant emerald ancient dragonfly + 4 translucent glass wings + crimson eyes
        s += [
            f'<ellipse cx="136" cy="204" rx="96" ry="30" transform="rotate(-18 136 204)" fill="{c3}" stroke="{S}" stroke-width="7" opacity="0.88"/>',
            f'<ellipse cx="376" cy="204" rx="96" ry="30" transform="rotate(18 376 204)" fill="{c3}" stroke="{S}" stroke-width="7" opacity="0.88"/>',
            f'<ellipse cx="146" cy="284" rx="88" ry="26" transform="rotate(16 146 284)" fill="{c3}" stroke="{S}" stroke-width="7" opacity="0.88"/>',
            f'<ellipse cx="366" cy="284" rx="88" ry="26" transform="rotate(-16 366 284)" fill="{c3}" stroke="{S}" stroke-width="7" opacity="0.88"/>',
            f'<ellipse cx="256" cy="276" rx="44" ry="116" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="226" cy="176" r="22" fill="{c2}" stroke="{S}" stroke-width="6"/><circle cx="286" cy="176" r="22" fill="{c2}" stroke="{S}" stroke-width="6"/>',
        ]
    elif dex == 470:  # Leafeon: cream-furred botanical fox + long emerald leaf ears & leafy blade tail
        s += [
            f'<ellipse cx="188" cy="116" rx="24" ry="68" transform="rotate(-18 188 116)" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="324" cy="116" rx="24" ry="68" transform="rotate(18 324 116)" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="376" cy="316" rx="58" ry="28" transform="rotate(-24 376 316)" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="242" cy="316" rx="82" ry="74" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="242" cy="204" r="64" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="216" cy="202" r="11" fill="{c3}"/><circle cx="268" cy="202" r="11" fill="{c3}"/>',
        ]
    elif dex == 471:  # Glaceon: frost-crowned ice fox + twin diamond-shaped bangs + icy blue coat
        s += [
            f'<polygon points="184,162 154,84 226,142" fill="{c2}" stroke="{S}" stroke-width="8"/><polygon points="328,162 358,84 286,142" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="316" rx="82" ry="74" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="204" r="64" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="184,186 164,284 204,264" fill="{c3}" stroke="{S}" stroke-width="7"/><polygon points="328,186 348,284 308,264" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="232" cy="204" r="11" fill="{c3}"/><circle cx="280" cy="204" r="11" fill="{c3}"/>',
        ]
    elif dex == 472:  # Gliscor: nocturnal vampire-scorpion glider + dark indigo wings + fanged grin
        s += [
            f'<polygon points="174,256 58,156 96,326 196,306" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="338,256 454,156 416,326 316,306" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="284" rx="76" ry="88" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="242" rx="46" ry="26" fill="{c2}"/>',
            f'<circle cx="228" cy="212" r="12" fill="{c3}"/><circle cx="284" cy="212" r="12" fill="{c3}"/>',
        ]
    elif dex == 473:  # Mamoswine: colossal woolly mammoth + sweeping ivory tusks + icy blue eye mask
        s += [
            f'<ellipse cx="256" cy="284" rx="134" ry="104" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M168,316 Q116,256 146,196" fill="none" stroke="{c2}" stroke-width="24" stroke-linecap="round"/>',
            f'<path d="M344,316 Q396,256 366,196" fill="none" stroke="{c2}" stroke-width="24" stroke-linecap="round"/>',
            f'<rect x="176" y="216" width="160" height="44" rx="16" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="216" cy="238" r="11" fill="{eye}"/><circle cx="296" cy="238" r="11" fill="{eye}"/>',
        ]
    elif dex == 474:  # Porygon-Z: glitched hovering polygonal bird + detached floating head + yellow hypnotic eyes
        s += [
            f'<polygon points="154,284 84,242 164,336" fill="{c2}" stroke="{S}" stroke-width="8"/><polygon points="358,284 428,242 348,336" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="316" rx="76" ry="74" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="176" r="64" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="224" cy="172" r="18" fill="{c3}" stroke="{S}" stroke-width="5"/><circle cx="288" cy="172" r="18" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="224" cy="172" r="6" fill="{eye}"/><circle cx="288" cy="172" r="6" fill="{eye}"/>',
        ]
    elif dex == 475:  # Gallade: knightly blade-armed swordsman + crested gladiator helm + crimson chest fin
        s += [
            f'<polygon points="184,284 74,236 164,336" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="328,284 438,236 348,336" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="316" rx="74" ry="86" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="256,236 238,284 274,284" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="256" cy="172" r="56" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M236,126 C236,74 286,74 296,126 Z" fill="{eye}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="234" cy="172" r="10" fill="{c3}"/><circle cx="278" cy="172" r="10" fill="{c3}"/>',
        ]
    elif dex == 476:  # Probopass: Easter-Island compass-nose head + iron filings mustache + crimson cap
        s += [
            f'<rect x="176" y="108" width="160" height="48" rx="18" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="154" y="156" width="204" height="226" rx="38" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="236,212 276,212 296,296 216,296" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M168,316 Q256,368 344,316 L326,356 Q256,396 186,356 Z" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="204" cy="216" r="12" fill="#fff"/><circle cx="308" cy="216" r="12" fill="#fff"/>',
        ]
    elif dex == 477:  # Dusknoir: grim spectral reaper + yellow belly-mouth ribs + antenna + single crimson eye
        s += [
            f'<ellipse cx="256" cy="296" rx="116" ry="108" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M168,284 L206,316 L242,284 L270,316 L306,284 L344,316" fill="none" stroke="{c2}" stroke-width="18" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="176" r="56" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="176" r="24" fill="{S}"/><circle cx="256" cy="176" r="12" fill="{c3}"/>',
        ]
    elif dex == 478:  # Froslass: graceful frost-kimono spirit + crimson obi sash + twin ice crystal horns
        s += [
            f'<polygon points="256,176 146,396 366,396" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<rect x="196" y="256" width="120" height="32" rx="10" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<polygon points="184,162 154,96 226,142" fill="{eye}" stroke="{S}" stroke-width="7"/><polygon points="328,162 358,96 286,142" fill="{eye}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="176" r="56" fill="{c3}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="234" cy="172" r="11" fill="#facc15"/><circle cx="278" cy="172" r="11" fill="#facc15"/>',
        ]
    elif dex == 479:  # Rotom: electric plasma poltergeist + glowing cyan lightning aura + pointy lightning crest
        s += [
            f'<path d="M126,246 L176,204 L146,284 L196,264" fill="none" stroke="{c2}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M386,246 L336,204 L366,284 L316,264" fill="none" stroke="{c2}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<polygon points="242,162 256,84 278,162" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="256" r="84" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="222" cy="242" r="18" fill="{c2}" stroke="{S}" stroke-width="5"/><circle cx="290" cy="242" r="18" fill="{c2}" stroke="{S}" stroke-width="5"/>',
        ]
    elif dex == 480:  # Uxie: Knowledge guardian + wide domed yellow helmet-head + serene closed eyes + twin ruby-tipped tails
        s += [
            f'<path d="M222,336 C168,368 158,412 204,408 M290,336 C344,368 354,412 308,408" fill="none" stroke="{c2}" stroke-width="14" stroke-linecap="round"/>',
            f'<circle cx="204" cy="408" r="10" fill="{c3}" stroke="{S}" stroke-width="4"/><circle cx="308" cy="408" r="10" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<ellipse cx="256" cy="306" rx="44" ry="60" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M214,284 Q174,306 184,328 M298,284 Q338,306 328,328" fill="none" stroke="{c2}" stroke-width="14" stroke-linecap="round"/>',
            f'<ellipse cx="256" cy="198" rx="60" ry="52" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M164,196 C158,104 354,104 348,196 C334,218 296,184 256,184 C216,184 178,218 164,196 Z" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="256,126 242,154 256,174 270,154" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M212,212 Q226,226 240,212 M272,212 Q286,226 300,212" fill="none" stroke="{eye}" stroke-width="7" stroke-linecap="round"/>',
        ]
    elif dex == 481:  # Mesprit: Emotion guardian + 4 flowing pink hair-plumes + open golden eyes + twin curling tails
        s += [
            f'<path d="M228,342 C182,386 196,422 232,404 M284,342 C330,386 316,422 280,404" fill="none" stroke="{c2}" stroke-width="13" stroke-linecap="round"/>',
            f'<circle cx="232" cy="404" r="10" fill="{c3}" stroke="{S}" stroke-width="4"/><circle cx="280" cy="404" r="10" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<ellipse cx="256" cy="306" rx="42" ry="62" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M216,282 Q168,266 154,296 M296,282 Q344,266 358,296" fill="none" stroke="{c2}" stroke-width="13" stroke-linecap="round"/>',
            f'<path d="M196,172 C126,112 92,162 142,204 C104,232 138,268 192,232 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M316,172 C386,112 420,162 370,204 C408,232 374,268 320,232 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="190" r="64" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="204" rx="48" ry="38" fill="{c2}"/>',
            f'<polygon points="256,136 242,162 256,182 270,162" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="228" cy="202" r="11" fill="{eye}" stroke="{S}" stroke-width="4"/><circle cx="284" cy="202" r="11" fill="{eye}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 482:  # Azelf: Willpower guardian + sharp cyan side-cones & peaked crown + fierce eyes + wide twin tails
        s += [
            f'<path d="M230,336 L168,408 L196,416 M282,336 L344,408 L316,416" fill="none" stroke="{c2}" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<circle cx="176" cy="404" r="10" fill="{c3}" stroke="{S}" stroke-width="4"/><circle cx="336" cy="404" r="10" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<ellipse cx="256" cy="306" rx="46" ry="62" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M214,284 L168,248 M298,284 L344,248" fill="none" stroke="{c2}" stroke-width="13" stroke-linecap="round"/>',
            f'<polygon points="256,96 202,158 104,174 196,222 256,244 316,222 408,174 310,158" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="204" rx="50" ry="42" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="256,134 242,160 256,180 270,160" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="228" cy="202" r="11" fill="{eye}" stroke="{S}" stroke-width="4"/><circle cx="284" cy="202" r="11" fill="{eye}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 483:  # Dialga: time-ruling steel dragon + chest diamond core + fan back-crest + silver stripes
        s += [
            f'<polygon points="296,216 406,126 386,264" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="306" rx="108" ry="88" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="256,236 286,284 256,332 226,284" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="196" y="138" width="58" height="106" rx="24" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="222" cy="156" r="46" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="206" cy="152" r="11" fill="{eye}"/>',
        ]
    elif dex == 484:  # Palkia: space-ruling pearl dragon + shoulder pearl shields + magenta wing fins
        s += [
            f'<polygon points="164,236 74,146 138,296" fill="{c2}" stroke="{S}" stroke-width="9"/><polygon points="348,236 438,146 374,296" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="306" rx="96" ry="96" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="168" cy="242" r="34" fill="{c2}" stroke="{S}" stroke-width="7"/><circle cx="344" cy="242" r="34" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="168" r="56" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="232" cy="164" r="11" fill="{eye}"/><circle cx="280" cy="164" r="11" fill="{eye}"/>',
        ]
    elif dex == 485:  # Heatran: magma-core steel beast + iron visor mask + orange ember spots
        s += [
            f'<ellipse cx="256" cy="296" rx="126" ry="92" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="196" cy="284" r="22" fill="{c3}"/><circle cx="316" cy="284" r="22" fill="{c3}"/>',
            f'<rect x="176" y="164" width="160" height="102" rx="28" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="218" cy="212" r="14" fill="{eye}"/><circle cx="294" cy="212" r="14" fill="{eye}"/>',
        ]
    elif dex == 486:  # Regigigas: continent-towing colossus + moss shoulders + 6 glowing vertical eyes + gold chest
        s += [
            f'<ellipse cx="146" cy="212" rx="54" ry="42" fill="{c3}" stroke="{S}" stroke-width="8"/><ellipse cx="366" cy="212" rx="54" ry="42" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="284" rx="126" ry="116" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="184,186 328,186 296,356 216,356" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="216" r="12" fill="#ef4444"/><circle cx="256" cy="252" r="12" fill="#38bdf8"/><circle cx="256" cy="288" r="12" fill="#22c55e"/>',
        ]
    elif dex == 487:  # Giratina: antimatter dragon + iconic golden horned helmet + crimson-tipped shadow wings
        s += [
            f'<polygon points="164,256 58,136 96,316 184,296" fill="{eye}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="348,256 454,136 416,316 328,296" fill="{eye}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="316" rx="98" ry="86" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="196" y="256" width="120" height="24" fill="{c3}"/><rect x="196" y="306" width="120" height="24" fill="{c2}"/>',
            f'<circle cx="256" cy="176" r="62" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="228" cy="176" r="12" fill="{c3}"/><circle cx="284" cy="176" r="12" fill="{c3}"/>',
        ]
    elif dex == 488:  # Cresselia: lunar swan spirit + radiant golden crescent-moon crest + pink aura rings
        s += [
            f'<path d="M136,158 C176,74 336,74 376,158 C326,112 186,112 136,158 Z" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="284" rx="126" ry="52" fill="none" stroke="{c2}" stroke-width="16"/>',
            f'<ellipse cx="256" cy="284" rx="74" ry="88" fill="{c3}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="196" r="52" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="234" cy="192" r="10" fill="{c2}"/><circle cx="278" cy="192" r="10" fill="{c2}"/>',
        ]
    elif dex == 489:  # Phione: single curling ribbon-antenna crest + long flipper-wing arms + oval red chest gem
        s += [
            f'<path d="M256,144 C264,78 338,76 346,126 C352,158 312,162 296,142" fill="none" stroke="{c1}" stroke-width="16" stroke-linecap="round"/>',
            f'<circle cx="338" cy="130" r="16" fill="{c1}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="144" cy="288" rx="64" ry="22" transform="rotate(-24 144 288)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="368" cy="288" rx="64" ry="22" transform="rotate(24 368 288)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M204,256 C188,336 214,394 256,398 C298,394 324,336 308,256 Z" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="312" rx="26" ry="18" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<path d="M256,132 C202,144 190,206 206,246 C230,262 282,262 306,246 C322,206 310,144 256,132 Z" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="228" cy="204" r="13" fill="{eye}" stroke="{S}" stroke-width="4"/><circle cx="284" cy="204" r="13" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="228" cy="200" r="5" fill="#fff"/><circle cx="284" cy="200" r="5" fill="#fff"/>',
        ]
    elif dex == 490:  # Manaphy: sea prince with twin bulb-tipped antennae + gold collar band + red chest jewel + yellow eye dots
        s += [
            f'<path d="M232,146 C182,82 126,90 112,136 M280,146 C330,82 386,90 400,136" fill="none" stroke="{c1}" stroke-width="15" stroke-linecap="round"/>',
            f'<circle cx="112" cy="136" r="18" fill="{c1}" stroke="{S}" stroke-width="7"/><circle cx="400" cy="136" r="18" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="164" cy="304" rx="46" ry="20" transform="rotate(-34 164 304)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="348" cy="304" rx="46" ry="20" transform="rotate(34 348 304)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="322" rx="68" ry="78" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M204,268 Q256,294 308,268" fill="none" stroke="{c3}" stroke-width="14" stroke-linecap="round"/>',
            f'<circle cx="256" cy="316" r="24" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<path d="M256,124 L234,154 A66,64 0 1,0 278,154 Z" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<circle cx="226" cy="198" r="16" fill="{eye}" stroke="{S}" stroke-width="4"/><circle cx="286" cy="198" r="16" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="224" cy="176" r="6" fill="{c3}"/><circle cx="288" cy="176" r="6" fill="{c3}"/>',
        ]
    elif dex == 491:  # Darkrai: nightmare shadow wraith + billowing white hair plume + jagged crimson collar + icy eye
        s += [
            f'<path d="M164,236 L136,406 L196,368 L256,416 L316,368 L376,406 L348,236 Z" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="184,226 226,276 256,246 286,276 328,226 256,216" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="182" r="56" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M196,172 Q256,64 346,126 Q286,162 246,196 Z" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="232" cy="192" r="13" fill="{eye}"/>',
        ]
    elif dex == 492:  # Shaymin: adorable snow-white hedgehog + lush emerald grass back + pink Gracidea flowers
        s += [
            f'<ellipse cx="256" cy="242" rx="116" ry="82" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="176" cy="204" r="26" fill="{c3}" stroke="{S}" stroke-width="6"/><circle cx="336" cy="204" r="26" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="256" cy="316" rx="108" ry="64" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="224" cy="304" r="11" fill="{eye}"/><circle cx="288" cy="304" r="11" fill="{eye}"/>',
        ]
    elif dex == 493:  # Arceus: cosmic white creator steed + iconic golden 4-point wheel of creation + emerald jewels
        s += [
            f'<circle cx="256" cy="264" r="136" fill="none" stroke="{c2}" stroke-width="22"/>',
            f'<circle cx="256" cy="128" r="18" fill="{c3}" stroke="{S}" stroke-width="5"/><circle cx="256" cy="400" r="18" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="120" cy="264" r="18" fill="{c3}" stroke="{S}" stroke-width="5"/><circle cx="392" cy="264" r="18" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="256" cy="296" rx="76" ry="74" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="234" y="156" width="44" height="96" rx="18" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="148" r="46" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="238" cy="148" r="10" fill="{eye}"/><circle cx="274" cy="148" r="10" fill="{eye}"/>',
        ]

    return s
