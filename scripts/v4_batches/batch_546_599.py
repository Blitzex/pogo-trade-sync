"""Bespoke stylized-geometric SVG creature specs for Unova #546-#599 + Hisui/Galar/Season/Basculin/Frillish forms."""
from __future__ import annotations
from typing import Dict, List

SPECIES_BATCH_546_599: Dict[int, dict] = {
    546: {"n": "Cottonee",   "np": ("#1f3822","#f8fafc","#22c55e","#f97316","#1e293b"), "sp": ("#3a3016","#f8fafc","#facc15","#f97316","#1e293b"), "sc": 0.90},
    547: {"n": "Whimsicott", "np": ("#243820","#f8fafc","#9a5b32","#22c55e","#f97316"), "sp": ("#222638","#f8fafc","#334155","#38bdf8","#f97316"), "sc": 0.96},
    548: {"n": "Petilil",    "np": ("#22381c","#84cc16","#22c55e","#fef3c7","#ef4444"), "sp": ("#28381c","#a3e635","#4ade80","#fef9c3","#38bdf8"), "sc": 0.90},
    549: {"n": "Lilligant",  "np": ("#1e3820","#4ade80","#ef4444","#facc15","#1e293b"), "sp": ("#243824","#86efac","#f472b6","#facc15","#1e293b"), "sc": 0.98},
    550: {"n": "Basculin",   "np": ("#1c3824","#22c55e","#ef4444","#1e293b","#facc15"), "sp": ("#24381c","#84cc16","#ef4444","#1e293b","#facc15"), "sc": 0.95},
    551: {"n": "Sandile",    "np": ("#382c1c","#c48a54","#1e293b","#f472b6","#facc15"), "sp": ("#3a3118","#eab308","#78350f","#f472b6","#38bdf8"), "sc": 0.91},
    552: {"n": "Krokorok",   "np": ("#382a1c","#b4733c","#1e293b","#fef3c7","#facc15"), "sp": ("#3a3016","#ca8a04","#78350f","#fef3c7","#38bdf8"), "sc": 0.96},
    553: {"n": "Krookodile", "np": ("#3d1a1c","#dc2626","#1e293b","#fef3c7","#facc15"), "sp": ("#3a2e16","#ca8a04","#78350f","#fef3c7","#38bdf8"), "sc": 1.00},
    554: {"n": "Darumaka",   "np": ("#3d1c1c","#ef4444","#facc15","#fef3c7","#1e293b"), "sp": ("#3d1e2b","#f43f5e","#facc15","#fef3c7","#1e293b"), "sc": 0.91},
    555: {"n": "Darmanitan", "np": ("#3d1a18","#dc2626","#f97316","#facc15","#1e293b"), "sp": ("#381a38","#c026d3","#f472b6","#facc15","#1e293b"), "sc": 1.00},
    556: {"n": "Maractus",   "np": ("#1f381e","#22c55e","#f472b6","#facc15","#1e293b"), "sp": ("#223828","#14b8a6","#a855f7","#facc15","#1e293b"), "sc": 0.96},
    557: {"n": "Dwebble",    "np": ("#38261a","#f97316","#a8794b","#78350f","#1e293b"), "sp": ("#3d221c","#dc2626","#a8794b","#78350f","#1e293b"), "sc": 0.91},
    558: {"n": "Crustle",    "np": ("#38251a","#ea580c","#a8794b","#78350f","#1e293b"), "sp": ("#2c381c","#84cc16","#78716c","#57534e","#1e293b"), "sc": 0.99},
    559: {"n": "Scraggy",    "np": ("#3a3016","#facc15","#fef3c7","#ef4444","#1e293b"), "sp": ("#383118","#eab308","#fde68a","#f97316","#1e293b"), "sc": 0.91},
    560: {"n": "Scrafty",    "np": ("#3d2216","#f97316","#ef4444","#facc15","#1e293b"), "sp": ("#26381c","#84cc16","#22c55e","#facc15","#1e293b"), "sc": 0.98},
    561: {"n": "Sigilyph",   "np": ("#1e2636","#1e293b","#facc15","#22c55e","#38bdf8"), "sp": ("#36241c","#78350f","#facc15","#f472b6","#38bdf8"), "sc": 0.98},
    562: {"n": "Yamask",     "np": ("#24222c","#334155","#facc15","#ef4444","#f8fafc"), "sp": ("#222638","#64748b","#cbd5e1","#ef4444","#f8fafc"), "sc": 0.92},
    563: {"n": "Cofagrigus", "np": ("#362c16","#facc15","#1e3a8a","#1e293b","#ef4444"), "sp": ("#262936","#cbd5e1","#a855f7","#1e293b","#ef4444"), "sc": 1.00},
    564: {"n": "Tirtouga",   "np": ("#162c45","#38bdf8","#1e3a8a","#0284c7","#1e293b"), "sp": ("#163642","#22d3ee","#0369a1","#06b6d4","#1e293b"), "sc": 0.92},
    565: {"n": "Carracosta", "np": ("#162845","#2563eb","#1e293b","#38bdf8","#ef4444"), "sp": ("#163045","#0ea5e9","#1e293b","#67e8f9","#ef4444"), "sc": 1.00},
    566: {"n": "Archen",     "np": ("#3a2818","#facc15","#ef4444","#38bdf8","#1e293b"), "sp": ("#3a3016","#fde047","#f97316","#22c55e","#1e293b"), "sc": 0.92},
    567: {"n": "Archeops",   "np": ("#3a2818","#facc15","#dc2626","#22c55e","#38bdf8"), "sp": ("#3d2418","#fb923c","#dc2626","#38bdf8","#facc15"), "sc": 1.00},
    568: {"n": "Trubbish",   "np": ("#1e3628","#22c55e","#166534","#f472b6","#f8fafc"), "sp": ("#16323d","#0ea5e9","#0f766e","#f472b6","#f8fafc"), "sc": 0.91},
    569: {"n": "Garbodor",   "np": ("#243326","#4d7c0f","#1e3a8a","#f472b6","#facc15"), "sp": ("#163438","#0d9488","#1e3a8a","#f472b6","#facc15"), "sc": 1.00},
    570: {"n": "Zorua",      "np": ("#24222c","#334155","#dc2626","#1e293b","#22c55e"), "sp": ("#1e2638","#334155","#38bdf8","#1e293b","#facc15"), "sc": 0.91},
    571: {"n": "Zoroark",    "np": ("#291e28","#334155","#dc2626","#1e293b","#38bdf8"), "sp": ("#2b1e3d","#334155","#a855f7","#1e293b","#facc15"), "sc": 1.00},
    572: {"n": "Minccino",   "np": ("#282b36","#cbd5e1","#f8fafc","#f472b6","#1e293b"), "sp": ("#3d2632","#fda4af","#f8fafc","#f43f5e","#1e293b"), "sc": 0.90},
    573: {"n": "Cinccino",   "np": ("#2a2d36","#f8fafc","#cbd5e1","#f472b6","#1e293b"), "sp": ("#3a2c24","#fef3c7","#fda4af","#f43f5e","#1e293b"), "sc": 0.96},
    574: {"n": "Gothita",    "np": ("#242030","#1e293b","#f8fafc","#c084fc","#38bdf8"), "sp": ("#2c1e38","#312e81","#f8fafc","#f472b6","#38bdf8"), "sc": 0.90},
    575: {"n": "Gothorita",  "np": ("#221e2e","#1e293b","#f8fafc","#a855f7","#38bdf8"), "sp": ("#2a1c38","#312e81","#f8fafc","#f472b6","#38bdf8"), "sc": 0.95},
    576: {"n": "Gothitelle", "np": ("#1e1c2b","#1e293b","#f8fafc","#a855f7","#38bdf8"), "sp": ("#261a38","#312e81","#f8fafc","#c084fc","#38bdf8"), "sc": 1.00},
    577: {"n": "Solosis",    "np": ("#1e3824","#86efac","#4ade80","#facc15","#1e293b"), "sp": ("#163838","#5eead4","#2dd4bf","#facc15","#1e293b"), "sc": 0.90},
    578: {"n": "Duosion",    "np": ("#1c3824","#86efac","#22c55e","#facc15","#1e293b"), "sp": ("#163640","#67e8f9","#06b6d4","#facc15","#1e293b"), "sc": 0.95},
    579: {"n": "Reuniclus",  "np": ("#1a3824","#86efac","#22c55e","#facc15","#dc2626"), "sp": ("#163245","#60a5fa","#2563eb","#facc15","#dc2626"), "sc": 0.99},
    580: {"n": "Ducklett",   "np": ("#162f42","#7dd3fc","#38bdf8","#facc15","#1e293b"), "sp": ("#35203d","#f0abfc","#c084fc","#facc15","#1e293b"), "sc": 0.91},
    581: {"n": "Swanna",     "np": ("#192d42","#f8fafc","#38bdf8","#facc15","#1e293b"), "sp": ("#2b203d","#f8fafc","#c084fc","#facc15","#1e293b"), "sc": 0.98},
    582: {"n": "Vanillite",  "np": ("#182f45","#f8fafc","#bae6fd","#38bdf8","#1e293b"), "sp": ("#33203d","#f8fafc","#f5d0fe","#a855f7","#1e293b"), "sc": 0.90},
    583: {"n": "Vanillish",  "np": ("#182d45","#f8fafc","#7dd3fc","#38bdf8","#1e293b"), "sp": ("#311e3d","#f8fafc","#e9d5ff","#9333ea","#1e293b"), "sc": 0.95},
    584: {"n": "Vanilluxe",  "np": ("#162c45","#f8fafc","#7dd3fc","#0284c7","#1e293b"), "sp": ("#2e1c3d","#f8fafc","#d8b4fe","#7e22ce","#1e293b"), "sc": 0.99},
    585: {"n": "Deerling",   "np": ("#3d2432","#f472b6","#fef3c7","#facc15","#1e293b"), "sp": ("#3d2838","#f9a8d4","#fef9c3","#fde047","#1e293b"), "sc": 0.92},
    586: {"n": "Sawsbuck",   "np": ("#36281c","#9a5b32","#f472b6","#fef3c7","#1e293b"), "sp": ("#3a2e1c","#b4733c","#f9a8d4","#fef9c3","#1e293b"), "sc": 1.00},
    587: {"n": "Emolga",     "np": ("#33301c","#f8fafc","#1e293b","#facc15","#1e293b"), "sp": ("#382c1c","#f8fafc","#9a5b32","#facc15","#1e293b"), "sc": 0.93},
    588: {"n": "Karrablast", "np": ("#162a45","#2563eb","#facc15","#1e293b","#f8fafc"), "sp": ("#163834","#14b8a6","#facc15","#1e293b","#f8fafc"), "sc": 0.91},
    589: {"n": "Escavalier", "np": ("#242836","#cbd5e1","#dc2626","#2563eb","#facc15"), "sp": ("#2a2438","#e2e8f0","#ec4899","#6366f1","#facc15"), "sc": 1.00},
    590: {"n": "Foongus",    "np": ("#3d1c1c","#ef4444","#f8fafc","#1e293b","#fef3c7"), "sp": ("#291e40","#7e22ce","#f8fafc","#1e293b","#fef3c7"), "sc": 0.90},
    591: {"n": "Amoonguss",  "np": ("#3d1a1c","#dc2626","#f8fafc","#1e293b","#cbd5e1"), "sp": ("#291c40","#7e22ce","#f8fafc","#1e293b","#cbd5e1"), "sc": 0.98},
    592: {"n": "Frillish",   "np": ("#162f42","#38bdf8","#f8fafc","#0284c7","#ef4444"), "sp": ("#163834","#2dd4bf","#f8fafc","#0d9488","#ef4444"), "sc": 0.92},
    593: {"n": "Jellicent",  "np": ("#162c45","#38bdf8","#f8fafc","#ef4444","#facc15"), "sp": ("#163832","#14b8a6","#f8fafc","#ef4444","#facc15"), "sc": 0.99},
    594: {"n": "Alomomola",  "np": ("#3d2232","#f472b6","#fbcfe8","#f43f5e","#1e293b"), "sp": ("#311e3d","#c084fc","#f5d0fe","#a855f7","#1e293b"), "sc": 0.98},
    595: {"n": "Joltik",     "np": ("#3a3114","#facc15","#38bdf8","#1e293b","#0284c7"), "sp": ("#3d2b14","#f59e0b","#a855f7","#1e293b","#7c3aed"), "sc": 0.89},
    596: {"n": "Galvantula", "np": ("#3a3014","#facc15","#a855f7","#38bdf8","#1e293b"), "sp": ("#3d2814","#f59e0b","#7e22ce","#38bdf8","#1e293b"), "sc": 0.98},
    597: {"n": "Ferroseed",  "np": ("#222926","#94a3b8","#22c55e","#facc15","#1e293b"), "sp": ("#1c2a38","#cbd5e1","#38bdf8","#facc15","#1e293b"), "sc": 0.91},
    598: {"n": "Ferrothorn", "np": ("#202b24","#94a3b8","#22c55e","#facc15","#1e293b"), "sp": ("#36281c","#d4a359","#dc2626","#facc15","#1e293b"), "sc": 1.00},
    599: {"n": "Klink",      "np": ("#242936","#94a3b8","#cbd5e1","#38bdf8","#1e293b"), "sp": ("#383018","#facc15","#cbd5e1","#22c55e","#1e293b"), "sc": 0.92},
}

REGIONAL_OVERRIDES_546_599: Dict[str, dict] = {
    "f-549-hisui":       {"np": ("#26381c","#4ade80","#facc15","#ef4444","#1e293b"), "sp": ("#223828","#86efac","#f472b6","#facc15","#1e293b")},
    "f-550-roja":        {"np": ("#1c3824","#22c55e","#ef4444","#1e293b","#facc15"), "sp": ("#24381c","#84cc16","#ef4444","#1e293b","#facc15")},
    "f-550-azul":        {"np": ("#163240","#22c55e","#38bdf8","#1e293b","#facc15"), "sp": ("#183834","#4ade80","#60a5fa","#1e293b","#facc15")},
    "f-550-blanca":      {"np": ("#1c3832","#22c55e","#f8fafc","#1e293b","#facc15"), "sp": ("#203834","#4ade80","#e2e8f0","#1e293b","#facc15")},
    "f-554-galar":       {"np": ("#162f45","#f8fafc","#7dd3fc","#38bdf8","#1e293b"), "sp": ("#1c3824","#f8fafc","#86efac","#22c55e","#1e293b")},
    "f-555-galar":       {"np": ("#162d45","#f8fafc","#38bdf8","#bae6fd","#1e293b"), "sp": ("#1c3828","#f8fafc","#4ade80","#bbf7d0","#1e293b")},
    "f-562-galar":       {"np": ("#242430","#334155","#94a3b8","#a855f7","#f8fafc"), "sp": ("#292438","#475569","#cbd5e1","#38bdf8","#f8fafc")},
    "f-570-hisui":       {"np": ("#292433","#f8fafc","#dc2626","#94a3b8","#facc15"), "sp": ("#222638","#f8fafc","#a855f7","#94a3b8","#facc15")},
    "f-571-hisui":       {"np": ("#2c2030","#f8fafc","#dc2626","#cbd5e1","#facc15"), "sp": ("#241f3d","#f8fafc","#a855f7","#cbd5e1","#facc15")},
    "f-585-primavera":   {"np": ("#3d2432","#f472b6","#fef3c7","#facc15","#1e293b"), "sp": ("#3d2838","#f9a8d4","#fef9c3","#fde047","#1e293b")},
    "f-585-verano":      {"np": ("#1c3820","#22c55e","#fef3c7","#facc15","#1e293b"), "sp": ("#223820","#4ade80","#fef9c3","#fde047","#1e293b")},
    "f-585-otono":       {"np": ("#3d2216","#f97316","#fef3c7","#facc15","#1e293b"), "sp": ("#3d2618","#fb923c","#fef9c3","#fde047","#1e293b")},
    "f-585-invierno":    {"np": ("#2c2620","#9a5b32","#f8fafc","#facc15","#1e293b"), "sp": ("#332a24","#b4733c","#f8fafc","#fde047","#1e293b")},
    "f-586-primavera":   {"np": ("#36281c","#9a5b32","#f472b6","#fef3c7","#1e293b"), "sp": ("#3a2e1c","#b4733c","#f9a8d4","#fef9c3","#1e293b")},
    "f-586-verano":      {"np": ("#1f381c","#9a5b32","#22c55e","#fef3c7","#1e293b"), "sp": ("#24381c","#b4733c","#4ade80","#fef9c3","#1e293b")},
    "f-586-otono":       {"np": ("#3d2216","#9a5b32","#ef4444","#f97316","#1e293b"), "sp": ("#3d2618","#b4733c","#f97316","#facc15","#1e293b")},
    "f-586-invierno":    {"np": ("#242936","#78716c","#f8fafc","#bae6fd","#1e293b"), "sp": ("#282c38","#94a3b8","#f8fafc","#e0f2fe","#1e293b")},
    "f-592-macho":       {"np": ("#162f42","#38bdf8","#f8fafc","#0284c7","#ef4444"), "sp": ("#163834","#2dd4bf","#f8fafc","#0d9488","#ef4444")},
    "f-592-hembra":      {"np": ("#3d2232","#f472b6","#f8fafc","#ec4899","#ef4444"), "sp": ("#362040","#c084fc","#f8fafc","#a855f7","#ef4444")},
    "f-593-macho":       {"np": ("#162c45","#38bdf8","#f8fafc","#ef4444","#facc15"), "sp": ("#163832","#14b8a6","#f8fafc","#ef4444","#facc15")},
    "f-593-hembra":      {"np": ("#3d2032","#f472b6","#f8fafc","#ef4444","#facc15"), "sp": ("#331e40","#c084fc","#f8fafc","#ef4444","#facc15")},
}


def build_body_546_599(dex: int, c1: str, c2: str, c3: str, eye: str) -> List[str]:
    S = "#0f172a"
    s: List[str] = []

    if dex == 546:  # Cottonee: plump white cotton boll + twin horizontal green leaf-wings + green calyx + orange oval eyes
        s += [
            f'<ellipse cx="116" cy="256" rx="56" ry="26" transform="rotate(-14 116 256)" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="396" cy="256" rx="56" ry="26" transform="rotate(14 396 256)" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="222,334 256,374 290,334" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="198" cy="236" r="64" fill="{c1}" stroke="{S}" stroke-width="9"/><circle cx="314" cy="236" r="64" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="256" rx="96" ry="84" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="220" cy="256" rx="12" ry="18" fill="{c3}" stroke="{S}" stroke-width="4"/><ellipse cx="292" cy="256" rx="12" ry="18" fill="{c3}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 547:  # Whimsicott: mischievous wind-elf + giant billowing cotton cloud-mane + curled brown ram horns + green ruff
        s += [
            f'<circle cx="152" cy="204" r="64" fill="{c1}" stroke="{S}" stroke-width="9"/><circle cx="360" cy="204" r="64" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="148" r="76" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="176" cy="296" r="56" fill="{c1}" stroke="{S}" stroke-width="9"/><circle cx="336" cy="296" r="56" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M188,214 C144,174 126,222 156,244 M324,214 C368,174 386,222 356,244" fill="none" stroke="{c2}" stroke-width="18" stroke-linecap="round"/>',
            f'<polygon points="184,316 226,356 256,332 286,356 328,316 256,296" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="256" rx="68" ry="56" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="228" cy="252" rx="14" ry="11" fill="{eye}" stroke="{S}" stroke-width="4"/><ellipse cx="284" cy="252" rx="14" ry="11" fill="{eye}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 548:  # Petilil: plump pear-bulb plant sprite + 3 sprouting crown leaves + pale cream oval face + red eyes
        s += [
            f'<ellipse cx="256" cy="108" rx="22" ry="48" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="196" cy="138" rx="18" ry="42" transform="rotate(-38 196 138)" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="316" cy="138" rx="18" ry="42" transform="rotate(38 316 138)" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M148,326 Q184,386 256,374 Q328,386 364,326 L342,276 L170,276 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="264" rx="92" ry="96" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="254" rx="60" ry="52" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="232" cy="248" rx="11" ry="15" fill="{eye}"/><ellipse cx="280" cy="248" rx="11" ry="15" fill="{eye}"/>',
        ]
    elif dex == 549:  # Lilligant: graceful floral lady + multi-petal crimson flower crown + layered leaf ballgown + flowing locks
        s += [
            f'<ellipse cx="176" cy="212" rx="24" ry="56" transform="rotate(24 176 212)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="336" cy="212" rx="24" ry="56" transform="rotate(-24 336 212)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="256,226 138,398 374,398" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<path d="M168,336 Q256,378 344,336" fill="none" stroke="#16a34a" stroke-width="14" stroke-linecap="round"/>',
            f'<circle cx="216" cy="108" r="28" fill="{c2}" stroke="{S}" stroke-width="7"/><circle cx="296" cy="108" r="28" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="92" r="32" fill="{c2}" stroke="{S}" stroke-width="8"/><circle cx="256" cy="112" r="16" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="256" cy="186" r="52" fill="#f8fafc" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="236" cy="186" r="10" fill="{c2}"/><circle cx="276" cy="186" r="10" fill="{c2}"/>',
        ]
    elif dex == 550:  # Basculin: fierce toothed river bass + bold lateral stripe + jagged fins
        s += [
            f'<polygon points="326,256 436,176 406,256 436,336" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="222" cy="256" rx="116" ry="74" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<line x1="126" y1="256" x2="316" y2="256" stroke="{c2}" stroke-width="20"/>',
            f'<circle cx="164" cy="232" r="14" fill="{c2}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 551:  # Sandile: low quadrupedal desert baby croc + striped horizontal body + binocular eyes + pink belly
        s += [
            f'<polygon points="326,296 432,268 416,326" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="278" cy="306" rx="106" ry="58" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M214,344 Q278,368 342,344" fill="none" stroke="{c3}" stroke-width="16" stroke-linecap="round"/>',
            f'<rect x="242" y="252" width="22" height="58" rx="6" fill="{c2}"/><rect x="292" y="252" width="22" height="58" rx="6" fill="{c2}"/>',
            f'<ellipse cx="164" cy="276" rx="74" ry="38" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="176" cy="234" r="24" fill="{c2}" stroke="{S}" stroke-width="6"/><circle cx="218" cy="234" r="24" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="176" cy="234" r="10" fill="{eye}"/><circle cx="218" cy="234" r="10" fill="{eye}"/>',
        ]
    elif dex == 552:  # Krokorok: upright bipedal bandit croc + wraparound dark sunglasses + striped belly + clawed arms
        s += [
            f'<polygon points="318,342 422,312 396,374" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="316" rx="84" ry="86" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="328" rx="48" ry="62" fill="{c3}"/>',
            f'<rect x="178" y="276" width="156" height="22" rx="8" fill="{c2}"/>',
            f'<ellipse cx="256" cy="192" rx="78" ry="52" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="182" y="166" width="148" height="32" rx="12" fill="{c2}"/>',
            f'<circle cx="222" cy="182" r="11" fill="{eye}"/><circle cx="290" cy="182" r="11" fill="{eye}"/>',
        ]
    elif dex == 553:  # Krookodile: towering crimson apex desert croc + jagged toothed snout + black stripes + clawed power arms
        s += [
            f'<polygon points="174,256 84,218 118,318 184,306" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="338,256 428,218 394,318 328,306" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="312" rx="102" ry="96" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="326" rx="58" ry="68" fill="{c3}"/>',
            f'<rect x="162" y="264" width="188" height="24" rx="8" fill="{c2}"/><rect x="174" y="318" width="164" height="24" rx="8" fill="{c2}"/>',
            f'<polygon points="176,176 256,112 336,176 312,248 200,248" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<rect x="184" y="162" width="144" height="32" rx="10" fill="{c2}"/>',
            f'<polygon points="208,172 242,186 212,188" fill="{eye}"/><polygon points="304,172 270,186 300,188" fill="{eye}"/>',
        ]
    elif dex == 554:  # Darumaka: plump oval red daruma doll + 3 glowing yellow belly spots + jagged brows + wide happy grin
        s += [
            f'<ellipse cx="256" cy="264" rx="102" ry="116" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="212" cy="326" r="14" fill="{c2}" stroke="{S}" stroke-width="4"/><circle cx="256" cy="338" r="14" fill="{c2}" stroke="{S}" stroke-width="4"/><circle cx="300" cy="326" r="14" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            f'<path d="M188,186 L218,162 L242,188 M324,186 L294,162 L270,188" fill="none" stroke="{c2}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="272" rx="56" ry="28" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="222" cy="218" r="14" fill="#fff" stroke="{S}" stroke-width="5"/><circle cx="290" cy="218" r="14" fill="#fff" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="222" cy="218" r="6" fill="{eye}"/><circle cx="290" cy="218" r="6" fill="{eye}"/>',
        ]
    elif dex == 555:  # Darmanitan: hulking flame-brawler ape + giant planted fists + roaring fiery brows + jagged teeth grin
        s += [
            f'<circle cx="104" cy="326" r="46" fill="{c1}" stroke="{S}" stroke-width="9"/><circle cx="408" cy="326" r="46" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M114,196 C118,106 206,84 256,158 C306,84 394,106 398,196 C356,162 296,174 256,196 C216,174 156,162 114,196 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="284" rx="124" ry="108" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="222,342 256,312 290,342 256,372" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<rect x="176" y="256" width="160" height="46" rx="16" fill="#fff" stroke="{S}" stroke-width="8"/>',
            f'<line x1="216" y1="256" x2="216" y2="302" stroke="{S}" stroke-width="5"/><line x1="256" y1="256" x2="256" y2="302" stroke="{S}" stroke-width="5"/><line x1="296" y1="256" x2="296" y2="302" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="212" cy="216" r="14" fill="{c3}" stroke="{S}" stroke-width="4"/><circle cx="300" cy="216" r="14" fill="{c3}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 556:  # Maractus: dancing cactus maraca sprite + pink ear flowers + yellow spots
        s += [
            f'<circle cx="196" cy="116" r="32" fill="{c2}" stroke="{S}" stroke-width="7"/><circle cx="316" cy="116" r="32" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<rect x="206" y="136" width="100" height="246" rx="48" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="232" cy="212" r="12" fill="{c3}"/><circle cx="280" cy="212" r="12" fill="{c3}"/>',
        ]
    elif dex == 557:  # Dwebble: small hermit crab peeking beneath a rounded cracked pebble-boulder shell + tiny pincers
        s += [
            f'<path d="M138,296 C138,146 374,146 374,296 Z" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M214,174 L242,226 L216,256" fill="none" stroke="{c3}" stroke-width="9" stroke-linecap="round"/>',
            f'<circle cx="164" cy="342" r="24" fill="{c1}" stroke="{S}" stroke-width="8"/><circle cx="348" cy="342" r="24" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="326" rx="84" ry="48" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="226" cy="316" r="12" fill="{eye}"/><circle cx="286" cy="316" r="12" fill="{eye}"/>',
        ]
    elif dex == 558:  # Crustle: giant armored crab carrying massive 3-layer rectangular sedimentary cliff block + 6 legs
        s += [
            f'<path d="M168,336 L104,386 M206,346 L168,406 M344,336 L408,386 M306,346 L344,406" stroke="{c1}" stroke-width="18" stroke-linecap="round"/>',
            f'<rect x="108" y="96" width="296" height="196" rx="18" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="112" y="156" width="288" height="34" fill="{c3}"/><rect x="112" y="226" width="288" height="34" fill="#d4a359"/>',
            f'<ellipse cx="256" cy="332" rx="108" ry="52" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="222" cy="322" r="13" fill="#fff" stroke="{S}" stroke-width="4"/><circle cx="290" cy="322" r="13" fill="#fff" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="222" cy="322" r="6" fill="{eye}"/><circle cx="290" cy="322" r="6" fill="{eye}"/>',
        ]
    elif dex == 559:  # Scraggy: petite yellow lizard hoisting oversized baggy cream shed-skin pants + small red hair-nub
        s += [
            f'<polygon points="242,134 256,96 270,134" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<path d="M162,276 Q256,316 350,276 L338,392 Q256,412 174,392 Z" fill="{c2}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="272" rx="64" ry="42" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="192" r="68" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M204,178 L244,186 M308,178 L268,186" stroke="{S}" stroke-width="8" stroke-linecap="round"/>',
            f'<circle cx="226" cy="194" r="11" fill="{eye}"/><circle cx="286" cy="194" r="11" fill="{eye}"/>',
        ]
    elif dex == 560:  # Scrafty: tall street-punk lizard + huge spiked crimson mohawk + yellow draped hoodie + low-slung pants
        s += [
            f'<polygon points="214,158 196,84 242,114 256,58 286,108 326,76 308,158" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M156,246 L256,288 L356,246 L336,304 L256,332 L176,304 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<rect x="174" y="308" width="164" height="92" rx="28" fill="{c3}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="284" rx="74" ry="62" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="188" rx="64" ry="56" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="208,176 244,190 212,196" fill="{eye}"/><polygon points="304,176 268,190 300,196" fill="{eye}"/>',
        ]
    elif dex == 561:  # Sigilyph: ancient Nazca-line hovering totem + tricolor geometric wings + single mystic eye
        s += [
            f'<polygon points="184,242 64,136 96,306 184,296" fill="{c2}" stroke="{S}" stroke-width="9"/><polygon points="328,242 448,136 416,306 328,296" fill="{c3}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="264" r="88" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="146" r="38" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="146" r="16" fill="{eye}"/>',
        ]
    elif dex == 562:  # Yamask: floating shadowy phantom holding a gleaming golden pharaoh mask below its weeping red eyes
        s += [
            f'<path d="M256,232 C226,286 286,336 256,396" fill="none" stroke="{c1}" stroke-width="28" stroke-linecap="round"/>',
            f'<circle cx="256" cy="176" r="64" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="228" cy="172" r="14" fill="{c3}" stroke="{S}" stroke-width="4"/><circle cx="284" cy="172" r="14" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="228" cy="172" r="5" fill="{eye}"/><circle cx="284" cy="172" r="5" fill="{eye}"/>',
            f'<polygon points="196,264 316,264 302,384 256,406 210,384" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<rect x="218" y="302" width="24" height="14" rx="4" fill="{S}"/><rect x="270" y="302" width="24" height="14" rx="4" fill="{S}"/>',
        ]
    elif dex == 563:  # Cofagrigus: towering striped Egyptian sarcophagus + 4 shadowy spectral hands + glowing red slit eyes
        s += [
            f'<path d="M168,218 C108,186 76,126 112,96 M344,218 C404,186 436,126 400,96" fill="none" stroke="{c3}" stroke-width="24" stroke-linecap="round"/>',
            f'<path d="M168,312 C96,316 74,368 106,396 M344,312 C416,316 438,368 406,396" fill="none" stroke="{c3}" stroke-width="24" stroke-linecap="round"/>',
            f'<polygon points="184,96 328,96 364,226 322,406 190,406 148,226" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<rect x="176" y="128" width="160" height="22" fill="{c2}"/><rect x="172" y="294" width="168" height="24" fill="{c2}"/><rect x="184" y="346" width="144" height="24" fill="{c2}"/>',
            f'<rect x="176" y="196" width="160" height="46" rx="8" fill="{c3}"/>',
            f'<circle cx="222" cy="218" r="14" fill="{eye}"/><circle cx="290" cy="218" r="14" fill="{eye}"/>',
        ]
    elif dex == 564:  # Tirtouga: swimming ancient sea turtle + domed ridged blue shell + 4 sweeping flippers + eye-mask head
        s += [
            f'<ellipse cx="116" cy="256" rx="62" ry="26" transform="rotate(-24 116 256)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="396" cy="256" rx="62" ry="26" transform="rotate(24 396 256)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="154" cy="356" rx="44" ry="20" transform="rotate(28 154 356)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="358" cy="356" rx="44" ry="20" transform="rotate(-28 358 356)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="296" rx="112" ry="82" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="256,226 324,284 256,356 188,284" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="256" cy="186" r="56" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="204" y="168" width="104" height="26" rx="8" fill="{c2}"/>',
            f'<circle cx="232" cy="182" r="10" fill="#fff"/><circle cx="280" cy="182" r="10" fill="#fff"/>',
        ]
    elif dex == 565:  # Carracosta: hulking upright armored snapping-turtle titan + dark armored carapace + massive clawed flippers
        s += [
            f'<polygon points="168,264 68,216 96,336 184,322" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="344,264 444,216 416,336 328,322" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="306" rx="108" ry="98" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="196,246 316,246 296,376 216,376" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="192,186 256,116 320,186 298,238 214,238" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<rect x="206" y="156" width="100" height="24" rx="8" fill="{c2}"/>',
            f'<circle cx="232" cy="176" r="11" fill="{eye}"/><circle cx="280" cy="176" r="11" fill="{eye}"/>',
        ]
    elif dex == 566:  # Archen: small feathered proto-bird dino + stubby clawed wings + blue dino snout + feathered tail plume
        s += [
            f'<polygon points="326,316 436,248 424,336" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="164" cy="276" rx="44" ry="24" transform="rotate(-24 164 276)" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="328" cy="276" rx="44" ry="24" transform="rotate(24 328 276)" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="246" cy="306" rx="76" ry="74" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="246" cy="316" rx="48" ry="52" fill="{c1}"/>',
            f'<ellipse cx="236" cy="186" rx="64" ry="48" fill="{c3}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M182,196 L278,196" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="212" cy="174" r="12" fill="{c1}" stroke="{S}" stroke-width="4"/><circle cx="264" cy="174" r="12" fill="{c1}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 567:  # Archeops: soaring giant rainbow-feathered archaeopteryx + huge span wings + emerald dino head + fan tail
        s += [
            f'<polygon points="184,264 46,118 76,274 176,306" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="328,264 466,118 436,274 336,306" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="184,264 96,174 114,264" fill="{c1}"/><polygon points="328,264 416,174 398,264" fill="{c1}"/>',
            f'<polygon points="212,356 256,422 300,356" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="296" rx="76" ry="78" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="202,166 256,112 310,166 286,216 226,216" fill="{c3}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<circle cx="230" cy="162" r="12" fill="{eye}" stroke="{S}" stroke-width="4"/><circle cx="282" cy="162" r="12" fill="{eye}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 568:  # Trubbish: petite knotted trash bag + tall bunny-ear bag ties + leaking pink chunks + big goofy eyes
        s += [
            f'<polygon points="212,172 158,82 248,144" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="300,172 354,82 264,144" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<rect x="218" y="138" width="76" height="24" rx="10" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<path d="M168,364 C142,264 176,162 256,162 C336,162 370,264 344,364 Z" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<circle cx="176" cy="316" r="24" fill="{c3}" stroke="{S}" stroke-width="6"/><circle cx="336" cy="316" r="24" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="224" cy="242" r="18" fill="{eye}" stroke="{S}" stroke-width="5"/><circle cx="288" cy="242" r="18" fill="{eye}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="224" cy="242" r="6" fill="{S}"/><circle cx="288" cy="242" r="6" fill="{S}"/>',
        ]
    elif dex == 569:  # Garbodor: towering overflowing trash mountain + twin industrial pipe-hose arms + embedded blue/pink debris
        s += [
            f'<path d="M164,264 L74,218 L64,274 L154,306" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<rect x="344" y="236" width="102" height="44" rx="12" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M126,392 C112,248 164,136 256,126 C348,136 400,248 386,392 Z" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<path d="M168,176 C206,104 306,104 344,176 L296,196 L256,166 L216,196 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="196" cy="326" r="28" fill="{c3}" stroke="{S}" stroke-width="6"/><rect x="286" y="302" width="46" height="42" rx="10" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="222" cy="232" r="18" fill="{eye}" stroke="{S}" stroke-width="5"/><circle cx="290" cy="232" r="18" fill="{eye}" stroke="{S}" stroke-width="5"/>',
        ]
    elif dex == 570:  # Zorua: petite dark fox kit + fluffy collar ruff + small red head-tuft + bushy fox tail + green eyes
        s += [
            f'<path d="M312,336 C392,326 426,236 376,204 C354,236 336,274 304,296 Z" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="184,168 158,86 226,144" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="328,168 354,86 286,144" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M236,138 C242,96 276,96 278,138 Z" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="256" cy="316" rx="74" ry="66" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="256" rx="78" ry="30" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="196" r="62" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="226" cy="194" r="12" fill="{eye}" stroke="{S}" stroke-width="4"/><circle cx="286" cy="194" r="12" fill="{eye}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 571:  # Zoroark: tall bipedal illusion werewolf-fox + colossal cascading crimson mane-ponytail + blue hair bead
        s += [
            f'<path d="M256,118 C368,62 456,162 416,348 C374,298 352,254 304,226 Z" fill="{c2}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<circle cx="388" cy="264" r="22" fill="{eye}" stroke="{S}" stroke-width="6"/>',
            f'<polygon points="184,154 162,74 226,134" fill="{c1}" stroke="{S}" stroke-width="8"/><polygon points="292,154 314,74 256,134" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="236" cy="312" rx="74" ry="88" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="164,236 236,274 308,236 286,214 186,214" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="178,176 236,126 294,176 268,232 204,232" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="196,174 226,186 202,192" fill="{eye}"/><polygon points="276,174 246,186 270,192" fill="{eye}"/>',
        ]
    elif dex == 572:  # Minccino: petite grey chinchilla + oversized round pink-lined ears + big sweeping fluffy white broom-tail
        s += [
            f'<path d="M308,332 C398,342 442,216 378,186 C356,232 342,276 302,296 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<circle cx="164" cy="148" r="46" fill="{c1}" stroke="{S}" stroke-width="9"/><circle cx="164" cy="148" r="24" fill="{c3}"/>',
            f'<circle cx="324" cy="148" r="46" fill="{c1}" stroke="{S}" stroke-width="9"/><circle cx="324" cy="148" r="24" fill="{c3}"/>',
            f'<ellipse cx="244" cy="322" rx="68" ry="66" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="244" cy="206" r="64" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="218" cy="202" r="11" fill="{eye}"/><circle cx="270" cy="202" r="11" fill="{eye}"/>',
        ]
    elif dex == 573:  # Cinccino: snow-white luxury chinchilla + thick billowing white fur scarf draping both shoulders + tall tuft
        s += [
            f'<circle cx="168" cy="148" r="42" fill="{c2}" stroke="{S}" stroke-width="9"/><circle cx="168" cy="148" r="22" fill="{c3}"/>',
            f'<circle cx="344" cy="148" r="42" fill="{c2}" stroke="{S}" stroke-width="9"/><circle cx="344" cy="148" r="22" fill="{c3}"/>',
            f'<path d="M226,142 C216,76 296,76 286,142 Z" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M168,256 C86,266 76,368 148,386 C192,368 212,332 256,316 C300,332 320,368 364,386 C436,368 426,266 344,256 Z" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="326" rx="68" ry="64" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="196" r="64" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="228" cy="194" r="11" fill="{eye}"/><circle cx="284" cy="194" r="11" fill="{eye}"/>',
        ]
    elif dex == 574:  # Gothita: tiny gothic doll toddler + big round lavender head + oversized crisp white side-bows
        s += [
            f'<polygon points="256,268 188,386 324,386" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="296" rx="28" ry="14" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="162" cy="182" rx="40" ry="24" fill="{c2}" stroke="{S}" stroke-width="7"/><ellipse cx="350" cy="182" rx="40" ry="24" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="196" r="68" fill="{c3}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="226" cy="196" r="15" fill="{eye}" stroke="{S}" stroke-width="4"/><circle cx="286" cy="196" r="15" fill="{eye}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 575:  # Gothorita: poised gothic maiden + twin hair-buns with paired white bows + tiered black skirt
        s += [
            f'<circle cx="182" cy="148" r="32" fill="{c1}" stroke="{S}" stroke-width="8"/><circle cx="330" cy="148" r="32" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="256,226 162,394 350,394" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="302" rx="52" ry="18" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="152" cy="156" rx="34" ry="18" fill="{c2}" stroke="{S}" stroke-width="6"/><ellipse cx="360" cy="156" rx="34" ry="18" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="256" cy="184" r="56" fill="{c3}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="232" cy="184" r="12" fill="{eye}"/><circle cx="280" cy="184" r="12" fill="{eye}"/>',
        ]
    elif dex == 576:  # Gothitelle: towering gothic psychic empress + wide striped hoop-skirt ballgown + tall bouffant hair + bows
        s += [
            f'<path d="M156,196 C156,76 356,76 356,196 Z" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M214,226 L112,404 L400,404 L298,226 Z" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<path d="M256,232 L256,400 M198,284 L164,400 M314,284 L348,400" stroke="{c2}" stroke-width="12"/>',
            f'<ellipse cx="164" cy="138" rx="36" ry="18" fill="{c2}" stroke="{S}" stroke-width="6"/><ellipse cx="348" cy="138" rx="36" ry="18" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="256" cy="256" rx="44" ry="16" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="256" cy="176" r="52" fill="{c3}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="234" cy="176" r="11" fill="{eye}"/><circle cx="278" cy="176" r="11" fill="{eye}"/>',
        ]
    elif dex == 577:  # Solosis: simple round translucent single-cell sphere + inner cell body + yellow top swirl
        s += [
            f'<circle cx="256" cy="256" r="118" fill="{c1}" stroke="{S}" stroke-width="10" opacity="0.9"/>',
            f'<circle cx="256" cy="264" r="68" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M236,192 Q256,158 282,188" fill="none" stroke="{c3}" stroke-width="16" stroke-linecap="round"/>',
            f'<ellipse cx="232" cy="256" rx="10" ry="14" fill="{eye}"/><ellipse cx="280" cy="256" rx="10" ry="14" fill="{eye}"/>',
            f'<polygon points="246,284 256,296 266,284 256,274" fill="#ef4444" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 578:  # Duosion: mitosis dividing twin-lobed cell + wide oval outer gel + split dual-brain hemispheres
        s += [
            f'<ellipse cx="256" cy="256" rx="146" ry="104" fill="{c1}" stroke="{S}" stroke-width="10" opacity="0.9"/>',
            f'<circle cx="212" cy="236" r="52" fill="{c2}" stroke="{S}" stroke-width="8"/><circle cx="300" cy="236" r="52" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<line x1="256" y1="184" x2="256" y2="286" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="154" cy="256" r="14" fill="{c3}"/><circle cx="358" cy="256" r="14" fill="{c3}"/>',
            f'<circle cx="216" cy="252" r="11" fill="{eye}"/><circle cx="296" cy="252" r="11" fill="{eye}"/>',
        ]
    elif dex == 579:  # Reuniclus: psychic cell homunculus + twin giant translucent gel arms with floating bone-segments + rabbit ears
        s += [
            f'<ellipse cx="104" cy="264" rx="64" ry="52" fill="{c1}" stroke="{S}" stroke-width="9" opacity="0.88"/>',
            f'<ellipse cx="408" cy="264" rx="64" ry="52" fill="{c1}" stroke="{S}" stroke-width="9" opacity="0.88"/>',
            f'<circle cx="104" cy="264" r="16" fill="{c3}" stroke="{S}" stroke-width="5"/><circle cx="408" cy="264" r="16" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="256" cy="256" r="114" fill="{c1}" stroke="{S}" stroke-width="10" opacity="0.9"/>',
            f'<ellipse cx="218" cy="148" rx="18" ry="44" transform="rotate(-18 218 148)" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="294" cy="148" rx="18" ry="44" transform="rotate(18 294 148)" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="256" cy="262" rx="64" ry="74" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="256,282 276,304 256,326 236,304" fill="{eye}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="232" cy="236" r="11" fill="{S}"/><circle cx="280" cy="236" r="11" fill="{S}"/>',
        ]
    elif dex == 580:  # Ducklett: plump sky-blue duckling + cute head tuft + flat yellow duckbill + webbed feet
        s += [
            f'<ellipse cx="212" cy="388" rx="28" ry="14" fill="{c3}" stroke="{S}" stroke-width="7"/><ellipse cx="300" cy="388" rx="28" ry="14" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="256" cy="312" rx="88" ry="72" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="182" cy="312" rx="28" ry="44" fill="{c2}" stroke="{S}" stroke-width="7"/><ellipse cx="330" cy="312" rx="28" ry="44" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="242,134 256,96 270,134" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="196" r="64" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="222" rx="34" ry="18" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="226" cy="186" r="11" fill="{eye}"/><circle cx="286" cy="186" r="11" fill="{eye}"/>',
        ]
    elif dex == 581:  # Swanna: graceful snow-white ballerina swan + huge sweeping wings + sky-blue shell chest crest + long S-neck
        s += [
            f'<path d="M196,264 C96,136 46,216 86,316 C126,356 176,348 206,316 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M316,264 C416,136 466,216 426,316 C386,356 336,348 306,316 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="322" rx="74" ry="74" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M192,286 Q226,256 256,284 Q286,256 320,286 L296,336 L216,336 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<rect x="234" y="164" width="44" height="106" rx="20" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="236,118 256,74 276,118" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="148" r="46" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="240,158 256,188 272,158" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="234" cy="142" r="9" fill="{eye}"/><circle cx="278" cy="142" r="9" fill="{eye}"/>',
        ]
    elif dex == 582:  # Vanillite: single-scoop soft-serve ice cream cone + curled snow peak + icy cheek crystals
        s += [
            f'<polygon points="196,268 316,268 256,398" fill="{c2}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<path d="M236,124 Q256,76 286,118" fill="none" stroke="{c1}" stroke-width="26" stroke-linecap="round"/>',
            f'<circle cx="256" cy="204" r="80" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="196,216 208,232 196,248 184,232" fill="{c3}"/><polygon points="316,216 328,232 316,248 304,232" fill="{c3}"/>',
            f'<circle cx="228" cy="204" r="11" fill="{eye}"/><circle cx="284" cy="204" r="11" fill="{eye}"/>',
        ]
    elif dex == 583:  # Vanillish: tall frosted icicle cone + faceted diamond ice collar + layered tall snow swirl dome
        s += [
            f'<polygon points="184,256 328,256 256,416" fill="{c2}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="172,256 204,296 236,256 276,256 308,296 340,256" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="186" rx="88" ry="74" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="126" rx="54" ry="38" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="226" cy="196" r="12" fill="{eye}"/><circle cx="286" cy="196" r="12" fill="{eye}"/>',
            f'<path d="M232,226 Q256,244 280,226" fill="none" stroke="{S}" stroke-width="7" stroke-linecap="round"/>',
        ]
    elif dex == 584:  # Vanilluxe: iconic double-headed twin-scoop blizzard cone + diagonal icy wafer straw
        s += [
            f'<rect x="316" y="74" width="24" height="106" rx="8" transform="rotate(26 328 126)" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="154,264 358,264 256,412" fill="{c2}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<circle cx="196" cy="202" r="68" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="316" cy="202" r="68" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="176" cy="202" r="10" fill="{eye}"/><circle cx="216" cy="202" r="10" fill="{eye}"/>',
            f'<circle cx="296" cy="202" r="10" fill="{eye}"/><circle cx="336" cy="202" r="10" fill="{eye}"/>',
        ]
    elif dex == 585:  # Deerling: adorable slender seasonal fawn + tall leafy ears + single yellow crown blossom (no antlers)
        s += [
            f'<ellipse cx="182" cy="144" rx="22" ry="52" transform="rotate(-32 182 144)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="330" cy="144" rx="22" ry="52" transform="rotate(32 330 144)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="122" r="24" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="256" cy="316" rx="86" ry="66" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="326" rx="54" ry="40" fill="{c2}"/>',
            f'<circle cx="256" cy="202" r="60" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="228" cy="198" r="11" fill="{eye}"/><circle cx="284" cy="198" r="11" fill="{eye}"/>',
        ]
    elif dex == 586:  # Sawsbuck: regal forest stag + massive branching tree-like antlers blooming with seasonal blossoms + cream ruff
        s += [
            f'<path d="M222,154 L148,74 M186,114 L186,68 M168,94 L124,104" stroke="{c1}" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M290,154 L364,74 M326,114 L326,68 M344,94 L388,104" stroke="{c1}" stroke-width="14" stroke-linecap="round"/>',
            f'<circle cx="148" cy="82" r="26" fill="{c2}" stroke="{S}" stroke-width="6"/><circle cx="364" cy="82" r="26" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="186" cy="76" r="20" fill="{c2}" stroke="{S}" stroke-width="5"/><circle cx="326" cy="76" r="20" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="256" cy="316" rx="92" ry="78" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="256" rx="68" ry="34" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="186" rx="54" ry="56" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="234" cy="182" r="11" fill="{eye}"/><circle cx="278" cy="182" r="11" fill="{eye}"/>',
        ]
    elif dex == 587:  # Emolga: adorable flying squirrel + outstretched black/yellow wing membrane + yellow cheeks
        s += [
            f'<path d="M184,242 L74,204 L118,348 L206,336 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M328,242 L438,204 L394,348 L306,336 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<circle cx="176" cy="148" r="36" fill="{c2}" stroke="{S}" stroke-width="8"/><circle cx="336" cy="148" r="36" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="284" rx="74" ry="88" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="212" cy="226" r="16" fill="{c3}"/><circle cx="300" cy="226" r="16" fill="{c3}"/>',
            f'<circle cx="228" cy="204" r="11" fill="{eye}"/><circle cx="284" cy="204" r="11" fill="{eye}"/>',
        ]
    elif dex == 588:  # Karrablast: small energetic blue beetle-grub + curved single head-horn + yellow chest plate + dark mask
        s += [
            f'<path d="M256,144 C244,82 288,68 308,96 C284,114 276,128 272,148 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="316" rx="78" ry="68" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="322" rx="52" ry="44" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="204" r="64" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="200" y="182" width="112" height="32" rx="12" fill="{c3}"/>',
            f'<circle cx="228" cy="198" r="11" fill="{eye}"/><circle cx="284" cy="198" r="11" fill="{eye}"/>',
        ]
    elif dex == 589:  # Escavalier: gleaming armored knight beetle + flowing crimson helmet plume + twin spiral jousting lances
        s += [
            f'<path d="M236,136 C256,56 368,64 388,158 C346,146 312,152 284,158 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="184,264 48,256 184,322" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="328,264 464,256 328,322" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="178,226 334,226 312,396 200,396" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="222,256 290,256 256,336" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<path d="M192,202 C192,116 320,116 320,202 L296,226 L216,226 Z" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<rect x="206" y="172" width="100" height="24" rx="8" fill="{S}"/>',
            f'<circle cx="232" cy="184" r="10" fill="{eye}"/><circle cx="280" cy="184" r="10" fill="{eye}"/>',
        ]
    elif dex == 590:  # Foongus: tiny Poké-Ball mushroom + short chubby cream stem + domed red/white Poké-Ball cap
        s += [
            f'<rect x="206" y="264" width="100" height="122" rx="34" fill="{eye}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M138,264 C138,136 374,136 374,264 Z" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M138,236 L374,236 L374,264 L138,264 Z" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<line x1="138" y1="234" x2="374" y2="234" stroke="{c3}" stroke-width="16"/>',
            f'<circle cx="256" cy="234" r="24" fill="{c2}" stroke="{c3}" stroke-width="8"/>',
            f'<circle cx="232" cy="322" r="10" fill="{c3}"/><circle cx="280" cy="322" r="10" fill="{c3}"/>',
        ]
    elif dex == 591:  # Amoonguss: wide hulking mushroom + broad Poké-Ball umbrella cap + twin Poké-Ball shield arms
        s += [
            f'<circle cx="106" cy="296" r="52" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<line x1="54" y1="296" x2="158" y2="296" stroke="{c3}" stroke-width="12"/><circle cx="106" cy="296" r="16" fill="{c2}" stroke="{c3}" stroke-width="6"/>',
            f'<circle cx="406" cy="296" r="52" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<line x1="354" y1="296" x2="458" y2="296" stroke="{c3}" stroke-width="12"/><circle cx="406" cy="296" r="16" fill="{c2}" stroke="{c3}" stroke-width="6"/>',
            f'<rect x="176" y="246" width="160" height="148" rx="44" fill="{eye}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M112,248 C112,108 400,108 400,248 Z" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<line x1="112" y1="214" x2="400" y2="214" stroke="{c3}" stroke-width="18"/>',
            f'<circle cx="256" cy="214" r="26" fill="{c2}" stroke="{c3}" stroke-width="8"/>',
            f'<circle cx="222" cy="306" r="12" fill="{c3}"/><circle cx="290" cy="306" r="12" fill="{c3}"/>',
        ]
    elif dex == 592:  # Frillish: petite floating royal jellyfish + scalloped ruffled neck collar + twin flowing veil arms
        s += [
            f'<path d="M188,264 C118,284 96,358 134,394 M324,264 C394,284 416,358 378,394" fill="none" stroke="{c1}" stroke-width="24" stroke-linecap="round"/>',
            f'<path d="M226,316 Q216,396 236,418 M286,316 Q296,396 276,418" fill="none" stroke="{c1}" stroke-width="16" stroke-linecap="round"/>',
            f'<ellipse cx="256" cy="292" rx="76" ry="30" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="204" r="88" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="224" cy="202" r="16" fill="{eye}" stroke="{S}" stroke-width="4"/><circle cx="288" cy="202" r="16" fill="{eye}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 593:  # Jellicent: colossal king-jellyfish + small royal crown + giant puffy white imperial mustache + thick tentacles
        s += [
            f'<path d="M156,316 Q136,406 176,422 M214,326 Q204,412 234,422 M298,326 Q308,412 278,422 M356,316 Q376,406 336,422" fill="none" stroke="{c1}" stroke-width="24" stroke-linecap="round"/>',
            f'<polygon points="214,132 226,76 256,108 286,76 298,132" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="236" r="118" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M138,268 C166,226 226,236 256,264 C286,236 346,226 374,268 C346,318 286,312 256,288 C226,312 166,318 138,268 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="216" cy="202" r="18" fill="{c3}" stroke="{S}" stroke-width="5"/><circle cx="296" cy="202" r="18" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="216" cy="202" r="8" fill="{eye}"/><circle cx="296" cy="202" r="8" fill="{eye}"/>',
        ]
    elif dex == 594:  # Alomomola: giant pink heart-shaped ocean sunfish + sweeping dorsal & ventral fins
        s += [
            f'<path d="M256,376 L146,246 A68,68 0 0,1 256,176 A68,68 0 0,1 366,246 Z" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="264" rx="58" ry="44" fill="{c2}"/>',
            f'<circle cx="206" cy="242" r="12" fill="{eye}"/>',
        ]
    elif dex == 595:  # Joltik: tiny adorable fuzzy yellow tick-spider + stubby legs + 4 bright blue eyes + crown fluff
        s += [
            f'<path d="M184,322 L154,368 M222,336 L208,382 M328,322 L358,368 M290,336 L304,382" stroke="{c3}" stroke-width="14" stroke-linecap="round"/>',
            f'<polygon points="232,196 256,154 280,196" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="256" cy="276" rx="92" ry="74" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="218" cy="262" r="18" fill="{c2}" stroke="{S}" stroke-width="5"/><circle cx="294" cy="262" r="18" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="242" cy="288" r="9" fill="{eye}"/><circle cx="270" cy="288" r="9" fill="{eye}"/>',
        ]
    elif dex == 596:  # Galvantula: large menacing electric tarantula + 4 long splayed jagged violet legs + striped abdomen + mandibles
        s += [
            f'<path d="M184,242 L96,174 L64,256 M184,296 L84,296 L64,376" fill="none" stroke="{c2}" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M328,242 L416,174 L448,256 M328,296 L428,296 L448,376" fill="none" stroke="{c2}" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="204" rx="88" ry="68" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M188,184 L324,184 M196,222 L316,222" stroke="{c1}" stroke-width="18"/>',
            f'<ellipse cx="256" cy="296" rx="84" ry="66" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="212,346 226,386 244,352" fill="{c3}" stroke="{S}" stroke-width="6"/><polygon points="300,346 286,386 268,352" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="222" cy="286" r="15" fill="{c3}" stroke="{S}" stroke-width="4"/><circle cx="290" cy="286" r="15" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="244" cy="306" r="9" fill="{c3}"/><circle cx="268" cy="306" r="9" fill="{c3}"/>',
        ]
    elif dex == 597:  # Ferroseed: compact round metallic acorn burr pod + 6 radial emerald spikes + dark eye-band
        s += [
            f'<polygon points="236,158 256,82 276,158" fill="{c2}" stroke="{S}" stroke-width="8"/><polygon points="236,354 256,422 276,354" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="158,236 82,256 158,276" fill="{c2}" stroke="{S}" stroke-width="8"/><polygon points="354,236 430,256 354,276" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="178,196 126,126 206,168" fill="{c2}" stroke="{S}" stroke-width="7"/><polygon points="334,196 386,126 306,168" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="256" r="102" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="174" y="232" width="164" height="44" rx="16" fill="{eye}"/>',
            f'<circle cx="222" cy="254" r="15" fill="{c3}"/><circle cx="290" cy="254" r="15" fill="{c3}"/>',
        ]
    elif dex == 598:  # Ferrothorn: menacing saucer-bodied iron thorn-beast + 3 curling vine tendrils with spiked metallic flails
        s += [
            f'<path d="M188,242 C126,204 106,126 112,116 M324,242 C386,204 406,126 400,116 M256,316 L256,396" fill="none" stroke="{c2}" stroke-width="16" stroke-linecap="round"/>',
            f'<circle cx="112" cy="116" r="34" fill="{c1}" stroke="{S}" stroke-width="8"/><circle cx="400" cy="116" r="34" fill="{c1}" stroke="{S}" stroke-width="8"/><circle cx="256" cy="392" r="32" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="112,72 98,96 126,96" fill="{c2}" stroke="{S}" stroke-width="5"/><polygon points="400,72 386,96 414,96" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="256" cy="256" rx="126" ry="74" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="148" y="236" width="216" height="40" rx="16" fill="{eye}"/>',
            f'<circle cx="218" cy="256" r="16" fill="{c3}"/><circle cx="294" cy="256" r="16" fill="{c3}"/>',
        ]
    elif dex == 599:  # Klink: twin interlocking metallic clockwork gears + X/O eyes
        s += [
            f'<circle cx="196" cy="232" r="76" fill="{c1}" stroke="{S}" stroke-width="10"/><circle cx="196" cy="232" r="32" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="316" cy="296" r="76" fill="{c1}" stroke="{S}" stroke-width="10"/><circle cx="316" cy="296" r="32" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="196" cy="232" r="14" fill="{c3}"/><circle cx="316" cy="296" r="14" fill="{c3}"/>',
        ]

    return [x for x in s if x]
