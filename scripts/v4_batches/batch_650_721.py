"""Bespoke stylized-geometric SVG creature specs for Kalos #650-#721 + Hisui/Furfrou/Flabebe/Hoopa/Meowstic forms."""
from __future__ import annotations
from typing import Dict, List

SPECIES_BATCH_650_721: Dict[int, dict] = {
    650: {"n": "Chespin",    "np": ("#1c3820","#22c55e","#a8794b","#f97316","#1e293b"), "sp": ("#3d1e1c","#b91c1c","#a8794b","#f97316","#1e293b"), "sc": 0.90},
    651: {"n": "Quilladin",  "np": ("#1f381c","#84cc16","#22c55e","#a8794b","#1e293b"), "sp": ("#3d201c","#b91c1c","#ef4444","#a8794b","#1e293b"), "sc": 0.95},
    652: {"n": "Chesnaught", "np": ("#223820","#f8fafc","#22c55e","#ef4444","#1e293b"), "sp": ("#2c361e","#65a30d","#b91c1c","#f97316","#1e293b"), "sc": 1.00},
    653: {"n": "Fennekin",   "np": ("#3a3014","#facc15","#ef4444","#fef3c7","#f97316"), "sp": ("#262836","#cbd5e1","#dc2626","#f8fafc","#f97316"), "sc": 0.90},
    654: {"n": "Braixen",    "np": ("#3a2d16","#facc15","#f8fafc","#ef4444","#1e293b"), "sp": ("#2e1e40","#9333ea","#cbd5e1","#ef4444","#1e293b"), "sc": 0.95},
    655: {"n": "Delphox",    "np": ("#3d2018","#dc2626","#facc15","#f8fafc","#f97316"), "sp": ("#2b1c40","#7e22ce","#cbd5e1","#ef4444","#f97316"), "sc": 1.00},
    656: {"n": "Froakie",    "np": ("#162f45","#38bdf8","#f8fafc","#facc15","#1e293b"), "sp": ("#163842","#7dd3fc","#f8fafc","#facc15","#1e293b"), "sc": 0.90},
    657: {"n": "Frogadier",  "np": ("#162a45","#38bdf8","#1e3a8a","#f8fafc","#facc15"), "sp": ("#163445","#67e8f9","#0284c7","#f8fafc","#facc15"), "sc": 0.95},
    658: {"n": "Greninja",   "np": ("#162645","#1d4ed8","#f472b6","#facc15","#dc2626"), "sp": ("#1b1d29","#1e293b","#dc2626","#facc15","#ef4444"), "sc": 1.00},
    659: {"n": "Bunnelby",   "np": ("#2a282c","#94a3b8","#78350f","#f472b6","#1e293b"), "sp": ("#26262c","#cbd5e1","#1e293b","#ef4444","#1e293b"), "sc": 0.90},
    660: {"n": "Diggersby",  "np": ("#332820","#a8a29e","#78350f","#facc15","#1e293b"), "sp": ("#2a2a32","#e2e8f0","#57534e","#facc15","#1e293b"), "sc": 0.98},
    661: {"n": "Fletchling", "np": ("#3d2018","#ef4444","#94a3b8","#f8fafc","#1e293b"), "sp": ("#3d2616","#f97316","#a8a29e","#f8fafc","#1e293b"), "sc": 0.90},
    662: {"n": "Fletchinder","np": ("#3d1e18","#ea580c","#334155","#facc15","#1e293b"), "sp": ("#3d2216","#f97316","#78350f","#facc15","#1e293b"), "sc": 0.95},
    663: {"n": "Talonflame", "np": ("#3d1a18","#dc2626","#334155","#facc15","#f8fafc"), "sp": ("#3d2016","#ea580c","#78350f","#facc15","#f8fafc"), "sc": 1.00},
    664: {"n": "Scatterbug", "np": ("#24242c","#334155","#f8fafc","#cbd5e1","#1e293b"), "sp": ("#2a2c36","#e2e8f0","#f8fafc","#94a3b8","#1e293b"), "sc": 0.89},
    665: {"n": "Spewpa",     "np": ("#24262e","#e2e8f0","#334155","#f8fafc","#1e293b"), "sp": ("#2a242c","#475569","#f8fafc","#94a3b8","#1e293b"), "sc": 0.92},
    666: {"n": "Vivillon",   "np": ("#3d2232","#334155","#f472b6","#fbcfe8","#facc15"), "sp": ("#3d2434","#f8fafc","#f472b6","#fbcfe8","#facc15"), "sc": 0.99},
    667: {"n": "Litleo",     "np": ("#38261a","#78350f","#ef4444","#facc15","#1e293b"), "sp": ("#3a301a","#d4a359","#f97316","#fef08a","#1e293b"), "sc": 0.91},
    668: {"n": "Pyroar",     "np": ("#3d2216","#a8794b","#dc2626","#facc15","#38bdf8"), "sp": ("#3a3018","#eab308","#f97316","#fef08a","#38bdf8"), "sc": 1.00},
    669: {"n": "Flabébé",    "np": ("#3d2026","#f8fafc","#ef4444","#22c55e","#1e293b"), "sp": ("#2b1e40","#f8fafc","#ef4444","#9333ea","#1e293b"), "sc": 0.90},
    670: {"n": "Floette",    "np": ("#3d2026","#f8fafc","#ef4444","#22c55e","#1e293b"), "sp": ("#2b1e40","#f8fafc","#ef4444","#9333ea","#1e293b"), "sc": 0.94},
    671: {"n": "Florges",    "np": ("#3d1e26","#f8fafc","#ef4444","#22c55e","#1e293b"), "sp": ("#2b1c40","#f8fafc","#ef4444","#7e22ce","#1e293b"), "sc": 0.99},
    672: {"n": "Skiddo",     "np": ("#24381c","#9a5b32","#22c55e","#fef3c7","#1e293b"), "sp": ("#2e381c","#ca8a3e","#84cc16","#fef9c3","#1e293b"), "sc": 0.92},
    673: {"n": "Gogoat",     "np": ("#1f381c","#78350f","#22c55e","#1e293b","#dc2626"), "sp": ("#29381c","#a16236","#4ade80","#facc15","#dc2626"), "sc": 1.00},
    674: {"n": "Pancham",    "np": ("#24262c","#f8fafc","#1e293b","#22c55e","#1e293b"), "sp": ("#332620","#f8fafc","#78350f","#22c55e","#1e293b"), "sc": 0.91},
    675: {"n": "Pangoro",    "np": ("#22242c","#1e293b","#f8fafc","#22c55e","#facc15"), "sp": ("#332420","#78350f","#f8fafc","#22c55e","#facc15"), "sc": 1.00},
    676: {"n": "Furfrou",    "np": ("#262832","#f8fafc","#1e293b","#94a3b8","#dc2626"), "sp": ("#1e2029","#1e293b","#f8fafc","#94a3b8","#dc2626"), "sc": 0.98},
    677: {"n": "Espurr",     "np": ("#2a2838","#cbd5e1","#a855f7","#e2e8f0","#7e22ce"), "sp": ("#3d2434","#f9a8d4","#f472b6","#fce7f3","#facc15"), "sc": 0.91},
    678: {"n": "Meowstic",   "np": ("#182a45","#1e3a8a","#f8fafc","#38bdf8","#22c55e"), "sp": ("#3a3016","#facc15","#f8fafc","#fde047","#22c55e"), "sc": 0.97},
    679: {"n": "Honedge",    "np": ("#242838","#cbd5e1","#2563eb","#facc15","#38bdf8"), "sp": ("#3d1c22","#cbd5e1","#dc2626","#facc15","#ef4444"), "sc": 0.94},
    680: {"n": "Doublade",   "np": ("#292238","#cbd5e1","#ec4899","#facc15","#38bdf8"), "sp": ("#3d1c22","#cbd5e1","#dc2626","#facc15","#ef4444"), "sc": 0.98},
    681: {"n": "Aegislash",  "np": ("#362c18","#facc15","#7e22ce","#cbd5e1","#f8fafc"), "sp": ("#221c26","#1e293b","#dc2626","#facc15","#f8fafc"), "sc": 1.00},
    682: {"n": "Spritzee",   "np": ("#3d2232","#f472b6","#f8fafc","#ec4899","#dc2626"), "sp": ("#2e1e40","#c084fc","#f8fafc","#a855f7","#dc2626"), "sc": 0.90},
    683: {"n": "Aromatisse", "np": ("#3d2032","#f472b6","#a855f7","#facc15","#dc2626"), "sp": ("#2b1c40","#a855f7","#f472b6","#facc15","#dc2626"), "sc": 0.97},
    684: {"n": "Swirlix",    "np": ("#3d2432","#fbcfe8","#f472b6","#f8fafc","#1e293b"), "sp": ("#38281c","#fde68a","#ca8a3e","#fef9c3","#1e293b"), "sc": 0.90},
    685: {"n": "Slurpuff",   "np": ("#3d2432","#f8fafc","#f472b6","#ef4444","#1e293b"), "sp": ("#38261a","#fde68a","#9a5b32","#dc2626","#1e293b"), "sc": 0.97},
    686: {"n": "Inkay",      "np": ("#182c45","#38bdf8","#f8fafc","#facc15","#1e293b"), "sp": ("#382e18","#d4a359","#fef3c7","#facc15","#1e293b"), "sc": 0.92},
    687: {"n": "Malamar",    "np": ("#261e40","#4c1d95","#facc15","#f472b6","#f8fafc"), "sp": ("#363018","#84a942","#facc15","#f472b6","#f8fafc"), "sc": 1.00},
    688: {"n": "Binacle",    "np": ("#36281c","#c48a54","#38bdf8","#f97316","#f8fafc"), "sp": ("#1c3828","#c48a54","#22c55e","#f472b6","#f8fafc"), "sc": 0.92},
    689: {"n": "Barbaracle", "np": ("#332820","#78716c","#38bdf8","#f97316","#f8fafc"), "sp": ("#1c3824","#78716c","#22c55e","#f472b6","#f8fafc"), "sc": 1.00},
    690: {"n": "Skrelp",     "np": ("#2c2036","#a855f7","#9a5b32","#f472b6","#ef4444"), "sp": ("#2b1e40","#c084fc","#7e22ce","#facc15","#ef4444"), "sc": 0.92},
    691: {"n": "Dragalge",   "np": ("#2c1e36","#7e22ce","#9a5b32","#ef4444","#facc15"), "sp": ("#1c3828","#a855f7","#2dd4bf","#ef4444","#facc15"), "sc": 1.00},
    692: {"n": "Clauncher",  "np": ("#162e45","#38bdf8","#1e3a8a","#facc15","#1e293b"), "sp": ("#3d1c1c","#ef4444","#b91c1c","#facc15","#1e293b"), "sc": 0.91},
    693: {"n": "Clawitzer",  "np": ("#162a45","#2563eb","#1e293b","#facc15","#38bdf8"), "sp": ("#3d1a1c","#dc2626","#1e293b","#facc15","#f97316"), "sc": 0.99},
    694: {"n": "Helioptile", "np": ("#3a3014","#facc15","#1e293b","#f97316","#38bdf8"), "sp": ("#3d1c1c","#ef4444","#1e293b","#facc15","#38bdf8"), "sc": 0.91},
    695: {"n": "Heliolisk",  "np": ("#3a2e14","#facc15","#1e293b","#f97316","#38bdf8"), "sp": ("#3d1c1c","#dc2626","#1e293b","#facc15","#38bdf8"), "sc": 0.98},
    696: {"n": "Tyrunt",     "np": ("#36241c","#9a5b32","#f97316","#f8fafc","#dc2626"), "sp": ("#162c45","#38bdf8","#1e3a8a","#f8fafc","#dc2626"), "sc": 0.92},
    697: {"n": "Tyrantrum",  "np": ("#3d1a1c","#dc2626","#facc15","#f8fafc","#f97316"), "sp": ("#162845","#2563eb","#facc15","#f8fafc","#38bdf8"), "sc": 1.00},
    698: {"n": "Amaura",     "np": ("#162f45","#7dd3fc","#f472b6","#facc15","#1e293b"), "sp": ("#242938","#f8fafc","#38bdf8","#facc15","#1e293b"), "sc": 0.92},
    699: {"n": "Aurorus",    "np": ("#162d45","#38bdf8","#f472b6","#facc15","#bae6fd"), "sp": ("#242938","#f8fafc","#38bdf8","#facc15","#bae6fd"), "sc": 1.00},
    700: {"n": "Sylveon",    "np": ("#3d2434","#f8fafc","#f472b6","#38bdf8","#1e293b"), "sp": ("#162f45","#f8fafc","#38bdf8","#f472b6","#1e293b"), "sc": 0.98},
    701: {"n": "Hawlucha",   "np": ("#1c3824","#f8fafc","#dc2626","#22c55e","#facc15"), "sp": ("#261e36","#334155","#ec4899","#22c55e","#facc15"), "sc": 0.99},
    702: {"n": "Dedenne",    "np": ("#3d2416","#f97316","#fef3c7","#ef4444","#1e293b"), "sp": ("#33241c","#78350f","#fef3c7","#ef4444","#1e293b"), "sc": 0.90},
    703: {"n": "Carbink",    "np": ("#182d45","#94a3b8","#38bdf8","#f8fafc","#1e293b"), "sp": ("#182645","#64748b","#2563eb","#f8fafc","#1e293b"), "sc": 0.91},
    704: {"n": "Goomy",      "np": ("#2e2040","#d8b4fe","#a855f7","#22c55e","#1e293b"), "sp": ("#3a3118","#fef08a","#f472b6","#22c55e","#1e293b"), "sc": 0.90},
    705: {"n": "Sliggoo",    "np": ("#2c1e40","#c084fc","#a855f7","#22c55e","#1e293b"), "sp": ("#3a3016","#fde047","#f472b6","#22c55e","#1e293b"), "sc": 0.95},
    706: {"n": "Goodra",     "np": ("#2b1e40","#d8b4fe","#a855f7","#22c55e","#1e293b"), "sp": ("#3a3016","#fef08a","#f97316","#22c55e","#1e293b"), "sc": 1.00},
    707: {"n": "Klefki",     "np": ("#262b38","#cbd5e1","#f472b6","#facc15","#1e293b"), "sp": ("#3a3016","#facc15","#38bdf8","#f8fafc","#1e293b"), "sc": 0.93},
    708: {"n": "Phantump",   "np": ("#2b2620","#78350f","#1e293b","#22c55e","#ef4444"), "sp": ("#2c2a32","#e2e8f0","#1e293b","#ef4444","#dc2626"), "sc": 0.91},
    709: {"n": "Trevenant",  "np": ("#262620","#78350f","#22c55e","#1e293b","#ef4444"), "sp": ("#2c2a32","#e2e8f0","#dc2626","#1e293b","#ef4444"), "sc": 1.00},
    710: {"n": "Pumpkaboo",  "np": ("#3d2416","#f97316","#78350f","#facc15","#1e293b"), "sp": ("#2b1c40","#7e22ce","#1e293b","#facc15","#ef4444"), "sc": 0.92},
    711: {"n": "Gourgeist",  "np": ("#3d2216","#f97316","#78350f","#facc15","#1e293b"), "sp": ("#291a40","#7e22ce","#1e293b","#facc15","#ef4444"), "sc": 0.98},
    712: {"n": "Bergmite",   "np": ("#152e45","#7dd3fc","#bae6fd","#facc15","#0284c7"), "sp": ("#163245","#bae6fd","#facc15","#f59e0b","#0284c7"), "sc": 0.92},
    713: {"n": "Avalugg",    "np": ("#152c45","#7dd3fc","#bae6fd","#38bdf8","#facc15"), "sp": ("#183245","#bae6fd","#facc15","#38bdf8","#f59e0b"), "sc": 1.00},
    714: {"n": "Noibat",     "np": ("#291e40","#7e22ce","#1e293b","#facc15","#f8fafc"), "sp": ("#163834","#2dd4bf","#1e293b","#facc15","#f8fafc"), "sc": 0.92},
    715: {"n": "Noivern",    "np": ("#241c3d","#1e293b","#7e22ce","#2dd4bf","#facc15"), "sp": ("#163834","#14b8a6","#1e293b","#ef4444","#facc15"), "sc": 1.00},
    716: {"n": "Xerneas",    "np": ("#162a45","#2563eb","#1e293b","#facc15","#ec4899"), "sp": ("#163245","#38bdf8","#f8fafc","#facc15","#ec4899"), "sc": 1.00},
    717: {"n": "Yveltal",    "np": ("#3d181c","#dc2626","#1e293b","#94a3b8","#38bdf8"), "sp": ("#3d1c22","#dc2626","#f8fafc","#cbd5e1","#38bdf8"), "sc": 1.00},
    718: {"n": "Zygarde",    "np": ("#1a3820","#1e293b","#4ade80","#22c55e","#f8fafc"), "sp": ("#163838","#f8fafc","#2dd4bf","#14b8a6","#1e293b"), "sc": 1.00},
    719: {"n": "Diancie",    "np": ("#3d2236","#f472b6","#f8fafc","#facc15","#dc2626"), "sp": ("#3b1c36","#ec4899","#1e293b","#facc15","#dc2626"), "sc": 0.98},
    720: {"n": "Hoopa",      "np": ("#351e40","#c084fc","#facc15","#ec4899","#22c55e"), "sp": ("#3a3014","#facc15","#f59e0b","#ec4899","#22c55e"), "sc": 0.98},
    721: {"n": "Volcanion",  "np": ("#3d1c1c","#dc2626","#facc15","#38bdf8","#f8fafc"), "sp": ("#3a3014","#eab308","#a855f7","#38bdf8","#f8fafc"), "sc": 1.00},
}

REGIONAL_OVERRIDES_650_721: Dict[str, dict] = {
    "f-668-macho":       {"np": ("#3d2216","#a8794b","#dc2626","#facc15","#38bdf8"), "sp": ("#3a3018","#eab308","#f97316","#fef08a","#38bdf8")},
    "f-668-hembra":      {"np": ("#38261a","#a8794b","#f97316","#fef3c7","#38bdf8"), "sp": ("#3a3018","#eab308","#fb923c","#fef9c3","#38bdf8")},
    "f-669-roja":        {"np": ("#3d2026","#f8fafc","#ef4444","#22c55e","#1e293b"), "sp": ("#2b1e40","#f8fafc","#ef4444","#9333ea","#1e293b")},
    "f-669-amarilla":    {"np": ("#3a3114","#f8fafc","#facc15","#22c55e","#1e293b"), "sp": ("#2b1e40","#f8fafc","#facc15","#9333ea","#1e293b")},
    "f-669-naranja":     {"np": ("#3d2416","#f8fafc","#f97316","#22c55e","#1e293b"), "sp": ("#2b1e40","#f8fafc","#f97316","#9333ea","#1e293b")},
    "f-669-azul":        {"np": ("#162c45","#f8fafc","#3b82f6","#22c55e","#1e293b"), "sp": ("#2b1e40","#f8fafc","#3b82f6","#9333ea","#1e293b")},
    "f-669-blanca":      {"np": ("#282b36","#f8fafc","#e2e8f0","#22c55e","#1e293b"), "sp": ("#2b1e40","#f8fafc","#e2e8f0","#9333ea","#1e293b")},
    "f-670-roja":        {"np": ("#3d2026","#f8fafc","#ef4444","#22c55e","#1e293b"), "sp": ("#2b1e40","#f8fafc","#ef4444","#9333ea","#1e293b")},
    "f-670-amarilla":    {"np": ("#3a3114","#f8fafc","#facc15","#22c55e","#1e293b"), "sp": ("#2b1e40","#f8fafc","#facc15","#9333ea","#1e293b")},
    "f-670-naranja":     {"np": ("#3d2416","#f8fafc","#f97316","#22c55e","#1e293b"), "sp": ("#2b1e40","#f8fafc","#f97316","#9333ea","#1e293b")},
    "f-670-azul":        {"np": ("#162c45","#f8fafc","#3b82f6","#22c55e","#1e293b"), "sp": ("#2b1e40","#f8fafc","#3b82f6","#9333ea","#1e293b")},
    "f-670-blanca":      {"np": ("#282b36","#f8fafc","#e2e8f0","#22c55e","#1e293b"), "sp": ("#2b1e40","#f8fafc","#e2e8f0","#9333ea","#1e293b")},
    "f-671-roja":        {"np": ("#3d1e26","#f8fafc","#ef4444","#22c55e","#1e293b"), "sp": ("#2b1c40","#f8fafc","#ef4444","#7e22ce","#1e293b")},
    "f-671-amarilla":    {"np": ("#3a3014","#f8fafc","#facc15","#22c55e","#1e293b"), "sp": ("#2b1c40","#f8fafc","#facc15","#7e22ce","#1e293b")},
    "f-671-naranja":     {"np": ("#3d2216","#f8fafc","#f97316","#22c55e","#1e293b"), "sp": ("#2b1c40","#f8fafc","#f97316","#7e22ce","#1e293b")},
    "f-671-azul":        {"np": ("#162a45","#f8fafc","#3b82f6","#22c55e","#1e293b"), "sp": ("#2b1c40","#f8fafc","#3b82f6","#7e22ce","#1e293b")},
    "f-671-blanca":      {"np": ("#282b36","#f8fafc","#e2e8f0","#22c55e","#1e293b"), "sp": ("#2b1c40","#f8fafc","#e2e8f0","#7e22ce","#1e293b")},
    "f-676-corazon":     {"np": ("#3d2232","#f472b6","#1e293b","#fbcfe8","#dc2626"), "sp": ("#3d1c2e","#ec4899","#f8fafc","#f9a8d4","#dc2626")},
    "f-676-estrella":    {"np": ("#162c45","#38bdf8","#1e293b","#facc15","#dc2626"), "sp": ("#162845","#0ea5e9","#f8fafc","#facc15","#dc2626")},
    "f-676-rombo":       {"np": ("#3a3014","#f97316","#1e293b","#facc15","#dc2626"), "sp": ("#3d2414","#ea580c","#f8fafc","#facc15","#dc2626")},
    "f-676-senorita":    {"np": ("#3a3114","#facc15","#1e293b","#fef08a","#dc2626"), "sp": ("#382e14","#eab308","#f8fafc","#fef08a","#dc2626")},
    "f-676-dama":        {"np": ("#2e1e40","#a855f7","#1e293b","#d8b4fe","#dc2626"), "sp": ("#2b1a40","#9333ea","#f8fafc","#d8b4fe","#dc2626")},
    "f-676-caballero":   {"np": ("#1c3820","#22c55e","#1e293b","#86efac","#dc2626"), "sp": ("#1a3820","#16a34a","#f8fafc","#86efac","#dc2626")},
    "f-676-aristocrata": {"np": ("#182845","#2563eb","#1e293b","#f8fafc","#dc2626"), "sp": ("#162645","#1d4ed8","#f8fafc","#bae6fd","#dc2626")},
    "f-676-kabuki":      {"np": ("#3d1c1c","#dc2626","#1e293b","#f8fafc","#facc15"), "sp": ("#3d1a1c","#b91c1c","#f8fafc","#facc15","#ef4444")},
    "f-676-faraon":      {"np": ("#162c45","#2563eb","#facc15","#38bdf8","#dc2626"), "sp": ("#162845","#1d4ed8","#fde047","#38bdf8","#dc2626")},
    "f-678-macho":       {"np": ("#182a45","#1e3a8a","#f8fafc","#38bdf8","#22c55e"), "sp": ("#3a3016","#facc15","#f8fafc","#fde047","#22c55e")},
    "f-678-hembra":      {"np": ("#242838","#f8fafc","#1e3a8a","#38bdf8","#facc15"), "sp": ("#3a3118","#f8fafc","#facc15","#fde047","#22c55e")},
    "f-705-hisui":       {"np": ("#2a2a36","#94a3b8","#d8b4fe","#cbd5e1","#1e293b"), "sp": ("#36281c","#b4733c","#fef08a","#d4a359","#1e293b")},
    "f-706-hisui":       {"np": ("#2a2a36","#94a3b8","#d8b4fe","#e2e8f0","#1e293b"), "sp": ("#36281c","#b4733c","#fef08a","#d4a359","#1e293b")},
    "f-713-hisui":       {"np": ("#242a38","#7dd3fc","#64748b","#334155","#facc15"), "sp": ("#283038","#bae6fd","#78716c","#facc15","#f59e0b")},
    "f-720-desatado":    {"np": ("#2b1a3d","#7e22ce","#facc15","#ec4899","#facc15"), "sp": ("#3a2e14","#eab308","#facc15","#ec4899","#22c55e"), "extra_svg": '<circle cx="116" cy="212" r="34" fill="none" stroke="#facc15" stroke-width="12"/><circle cx="396" cy="212" r="34" fill="none" stroke="#facc15" stroke-width="12"/>'},
}


def build_body_650_721(dex: int, c1: str, c2: str, c3: str, eye: str) -> List[str]:
    S = "#0f172a"
    s: List[str] = []

    if dex == 650:  # Chespin: cute agile chestnut-hood chipmunk + 4 orange-tipped green hood spikes + tan face
        s += [
            f'<polygon points="326,346 416,326 392,374 316,374" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="326" rx="74" ry="78" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M188,284 Q256,316 324,284 L314,356 Q256,376 198,356 Z" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="184,158 148,88 214,132" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="222,126 226,64 252,118" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="260,118 286,64 290,126" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="298,132 364,88 328,158" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="148" cy="88" r="10" fill="{c3}"/><circle cx="226" cy="64" r="10" fill="{c3}"/><circle cx="286" cy="64" r="10" fill="{c3}"/><circle cx="364" cy="88" r="10" fill="{c3}"/>',
            f'<circle cx="256" cy="196" r="74" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="212" rx="58" ry="48" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="246,208 266,208 256,222" fill="{c3}"/>',
            f'<circle cx="228" cy="196" r="11" fill="{eye}"/><circle cx="284" cy="196" r="11" fill="{eye}"/>',
        ]
    elif dex == 651:  # Quilladin: rotund spherical chestnut-shell armor ball + 4 jutting spikes + peeking happy face
        s += [
            f'<polygon points="146,196 74,148 164,158" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="366,196 438,148 348,158" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="212,136 184,68 242,126" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="300,136 328,68 270,126" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="192" y="366" width="44" height="48" rx="14" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="276" y="366" width="44" height="48" rx="14" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="256" r="132" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M126,256 Q256,296 386,256 M256,124 L256,388" fill="none" stroke="{c2}" stroke-width="12"/>',
            f'<ellipse cx="256" cy="236" rx="68" ry="54" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="244,234 268,234 256,252" fill="#f472b6" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="224" cy="222" r="12" fill="{eye}"/><circle cx="288" cy="222" r="12" fill="{eye}"/>',
        ]
    elif dex == 652:  # Chesnaught: hulking paladin knight + broad domed cream armor + huge green spiny shell cape + spiked gauntlets
        s += [
            f'<ellipse cx="256" cy="264" rx="154" ry="128" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="104,226 56,184 124,186" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="408,226 456,184 388,186" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="108" cy="316" rx="46" ry="74" transform="rotate(14 108 316)" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="404" cy="316" rx="46" ry="74" transform="rotate(-14 404 316)" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="306" rx="108" ry="96" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M168,264 Q256,306 344,264" fill="none" stroke="{c3}" stroke-width="14" stroke-linecap="round"/>',
            f'<polygon points="184,162 256,96 328,162 302,216 210,216" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="216,214 256,256 296,214" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<rect x="206" y="156" width="100" height="32" rx="10" fill="{c2}"/>',
            f'<circle cx="232" cy="172" r="10" fill="{c3}"/><circle cx="280" cy="172" r="10" fill="{c3}"/>',
        ]
    elif dex == 653:  # Fennekin: small cute sitting fennec fox + oversized fiery-red tufted ears + bushy golden tail
        s += [
            f'<path d="M312,346 C416,356 446,246 376,226 C348,256 346,306 306,316 Z" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="376,226 416,238 392,272" fill="{c2}"/>',
            f'<polygon points="196,178 68,72 228,136" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="316,178 444,72 284,136" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="184,166 108,108 166,178 134,196 206,162" fill="{c2}"/>',
            f'<polygon points="328,166 404,108 346,178 378,196 306,162" fill="{c2}"/>',
            f'<ellipse cx="256" cy="332" rx="68" ry="68" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="336" rx="42" ry="48" fill="{c3}"/>',
            f'<circle cx="256" cy="204" r="68" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="226" rx="46" ry="30" fill="{c3}"/>',
            f'<circle cx="228" cy="196" r="12" fill="{eye}"/><circle cx="284" cy="196" r="12" fill="{eye}"/>',
        ]
    elif dex == 654:  # Braixen: graceful bipedal witch-apprentice fox + puffy white skirt + flaming wand stick in bushy tail
        s += [
            f'<path d="M306,336 C416,336 436,236 374,212 C346,246 342,296 296,316 Z" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<line x1="354" y1="242" x2="436" y2="152" stroke="#78350f" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M436,154 Q416,104 446,96 Q466,126 436,154 Z" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<polygon points="204,162 114,74 232,126" fill="{c1}" stroke="{S}" stroke-width="9"/><polygon points="308,162 398,74 280,126" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="196,152 142,102 214,136" fill="{c3}"/><polygon points="316,152 370,102 298,136" fill="{c3}"/>',
            f'<rect x="214" y="366" width="24" height="52" rx="10" fill="{eye}" stroke="{S}" stroke-width="7"/>',
            f'<rect x="274" y="366" width="24" height="52" rx="10" fill="{eye}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="256,248 164,376 348,376" fill="{c2}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="256" rx="44" ry="42" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="176" r="56" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="232" cy="174" r="11" fill="{c3}"/><circle cx="280" cy="174" r="11" fill="{c3}"/>',
        ]
    elif dex == 655:  # Delphox: tall regal fire-mage fox + floor-length crimson wizard robe + blazing magic staff + swept gold ears
        s += [
            f'<line x1="112" y1="396" x2="112" y2="148" stroke="#78350f" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M112,156 Q72,96 112,68 Q152,96 112,156 Z" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="196,148 82,92 226,126" fill="{c2}" stroke="{S}" stroke-width="8"/><polygon points="316,148 430,92 286,126" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="256,216 142,418 370,418" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="204,236 126,284 176,316" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="308,236 386,284 336,316" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="216,226 256,316 296,226" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="178,418 212,356 246,418 256,376 266,418 300,356 334,418" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="256" cy="166" r="54" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="234" cy="164" r="10" fill="{eye}"/><circle cx="278" cy="164" r="10" fill="{eye}"/>',
        ]
    elif dex == 656:  # Froakie: cute squatting bubble-frog + bulging yellow top eyes + fluffy billowy white foam collar
        s += [
            f'<ellipse cx="176" cy="356" rx="46" ry="34" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="336" cy="356" rx="46" ry="34" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="322" rx="84" ry="74" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="178" cy="256" r="36" fill="{c2}" stroke="{S}" stroke-width="8"/><circle cx="216" cy="276" r="38" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="284" r="40" fill="{c2}" stroke="{S}" stroke-width="8"/><circle cx="296" cy="276" r="38" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="334" cy="256" r="36" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="196" rx="76" ry="62" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="216" cy="146" r="30" fill="{c3}" stroke="{S}" stroke-width="8"/><circle cx="296" cy="146" r="30" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="216" cy="146" r="11" fill="{eye}"/><circle cx="296" cy="146" r="11" fill="{eye}"/>',
        ]
    elif dex == 657:  # Frogadier: agile crouched ninja frog + swept dark-navy brow crest + billowing white bubble scarf
        s += [
            f'<path d="M168,248 Q256,296 344,248 Q416,236 426,284 Q346,316 256,304 Q166,316 138,274 Z" fill="{c3}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="184,346 146,412 214,412 232,346" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="328,346 366,412 298,412 280,346" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="316" rx="76" ry="74" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="196,158 134,104 228,136" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="316,158 378,104 284,136" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="116" r="26" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="186" r="62" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="228" cy="180" r="13" fill="{eye}" stroke="{S}" stroke-width="4"/><circle cx="284" cy="180" r="13" fill="{eye}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 658:  # Greninja: sleek shadow shinobi frog + iconic pink tongue scarf + sharp ear-fins + water shuriken
        s += [
            f'<polygon points="406,142 420,176 456,192 420,206 406,242 392,206 356,192 392,176" fill="#38bdf8" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="184,158 84,96 222,134" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="328,158 428,96 290,134" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="242,132 256,74 270,132" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="316" rx="74" ry="88" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="188,326 206,356 178,368" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<polygon points="324,326 306,356 334,368" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M168,218 Q256,276 344,218 L412,268 Q348,312 256,296 Q168,308 134,256 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="176" r="58" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="212,164 246,178 216,186" fill="{eye}"/><polygon points="300,164 266,178 296,186" fill="{eye}"/>',
        ]
    elif dex == 659:  # Bunnelby: cute small rabbit + upright shovel-paddle ears with brown tips + fluffy brown neck collar
        s += [
            f'<ellipse cx="184" cy="126" rx="34" ry="74" transform="rotate(-14 184 126)" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="328" cy="126" rx="34" ry="74" transform="rotate(14 328 126)" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="184" cy="128" rx="16" ry="44" transform="rotate(-14 184 128)" fill="{c3}"/>',
            f'<ellipse cx="328" cy="128" rx="16" ry="44" transform="rotate(14 328 128)" fill="{c3}"/>',
            f'<ellipse cx="256" cy="336" rx="74" ry="68" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="272" rx="86" ry="32" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="212" r="64" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="242" y="238" width="28" height="22" rx="4" fill="#fff" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="228" cy="204" r="11" fill="{eye}"/><circle cx="284" cy="204" r="11" fill="{eye}"/>',
        ]
    elif dex == 660:  # Diggersby: burly giant construction rabbit + colossal muscular fist-ears flexing wide + yellow waist belt
        s += [
            f'<path d="M196,158 Q96,126 68,216 Q88,278 136,264 Q158,216 206,192 Z" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<path d="M316,158 Q416,126 444,216 Q424,278 376,264 Q354,216 306,192 Z" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<circle cx="96" cy="242" r="34" fill="{c2}" stroke="{S}" stroke-width="8"/><circle cx="416" cy="242" r="34" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="316" rx="116" ry="96" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M156,276 Q256,316 356,276 L342,356 Q256,386 170,356 Z" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="148" y="326" width="216" height="32" rx="12" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="186" r="64" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="228" cy="182" r="11" fill="{eye}"/><circle cx="284" cy="182" r="11" fill="{eye}"/>',
        ]
    elif dex == 661:  # Fletchling: cute plump perched robin + red head + folded grey wings + forked tail
        s += [
            f'<polygon points="296,356 392,418 356,368 416,388 326,326" fill="{eye}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<ellipse cx="246" cy="306" rx="84" ry="74" fill="{c3}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="276" cy="296" rx="64" ry="44" transform="rotate(-14 276 296)" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="226" cy="196" r="62" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="236,136 276,104 262,148" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="168,196 134,212 174,224" fill="{eye}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="204" cy="192" r="11" fill="{eye}"/><circle cx="200" cy="188" r="4" fill="#fff"/>',
        ]
    elif dex == 662:  # Fletchinder: sleek diving ember hawk + mid-spread slate wings + fiery orange chest & swept crest
        s += [
            f'<polygon points="178,266 74,176 96,296 184,296" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="334,266 438,176 416,296 328,296" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="222,356 256,424 290,356" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="306" rx="76" ry="78" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="226,136 256,74 286,136" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="176" r="56" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="238,184 256,222 274,184" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="230" cy="172" r="11" fill="{c3}" stroke="{S}" stroke-width="4"/><circle cx="282" cy="172" r="11" fill="{c3}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 663:  # Talonflame: soaring peregrine fire-falcon + colossal swept crimson-charcoal flame wings + yellow talons
        s += [
            f'<polygon points="184,242 46,112 68,226 112,216 92,312 198,286" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="328,242 466,112 444,226 400,216 420,312 314,286" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="46,112 96,176 68,226" fill="{c2}"/><polygon points="466,112 416,176 444,226" fill="{c2}"/>',
            f'<polygon points="204,356 256,428 308,356" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<line x1="224" y1="386" x2="288" y2="386" stroke="{c3}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="296" rx="76" ry="82" fill="{eye}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M188,266 Q256,306 324,266" fill="none" stroke="{c1}" stroke-width="22"/>',
            f'<polygon points="222,126 256,64 290,126" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="166" r="52" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="236,178 256,216 276,178" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<polygon points="218,158 244,168 222,174" fill="{c3}"/><polygon points="294,158 268,168 290,174" fill="{c3}"/>',
        ]
    elif dex == 664:  # Scatterbug: tiny blocky-eyed caterpillar + 3 head hairs + fluffy white collar + dark grub tail
        s += [
            f'<ellipse cx="332" cy="336" rx="76" ry="48" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="236" cy="316" r="56" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<line x1="216" y1="156" x2="196" y2="108" stroke="{c3}" stroke-width="10" stroke-linecap="round"/>',
            f'<line x1="236" y1="148" x2="236" y2="96" stroke="{c3}" stroke-width="10" stroke-linecap="round"/>',
            f'<line x1="256" y1="156" x2="276" y2="108" stroke="{c3}" stroke-width="10" stroke-linecap="round"/>',
            f'<circle cx="236" cy="222" r="76" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="190" y="202" width="32" height="32" rx="4" fill="#fff" stroke="{S}" stroke-width="5"/>',
            f'<rect x="250" y="202" width="32" height="32" rx="4" fill="#fff" stroke="{S}" stroke-width="5"/>',
            f'<rect x="200" y="212" width="12" height="12" fill="{eye}"/><rect x="260" y="212" width="12" height="12" fill="{eye}"/>',
        ]
    elif dex == 665:  # Spewpa: shrouded puffy pleated cocoon + scattered confetti mosaic squares + dark face slit with wide eyes
        s += [
            f'<polygon points="184,148 214,96 256,136 298,96 328,148" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="276" rx="116" ry="126" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="176" y="286" width="22" height="22" fill="{c2}"/><rect x="314" y="296" width="22" height="22" fill="{c2}"/>',
            f'<rect x="244" y="336" width="24" height="24" fill="{c2}"/><rect x="196" y="346" width="18" height="18" fill="#f472b6"/>',
            f'<path d="M174,216 L256,256 L338,216 L322,276 L190,276 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="222" cy="242" r="18" fill="#fff" stroke="{S}" stroke-width="5"/><circle cx="290" cy="242" r="18" fill="#fff" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="222" cy="242" r="7" fill="{eye}"/><circle cx="290" cy="242" r="7" fill="{eye}"/>',
        ]
    elif dex == 666:  # Vivillon: stained-glass pixel-mosaic butterfly + 4 large patterned wings + gray (Normal) / white (Shiny) body + antennae
        s += [
            f'<path d="M242,246 C168,86 48,96 58,216 C64,264 148,278 242,268 Z" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M270,246 C344,86 464,96 454,216 C448,264 364,278 270,268 Z" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M242,272 C164,274 88,332 118,396 C158,418 226,368 246,316 Z" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M270,272 C348,274 424,332 394,396 C354,418 286,368 266,316 Z" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="108" y="158" width="38" height="38" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<rect x="366" y="158" width="38" height="38" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<rect x="148" y="316" width="32" height="32" fill="#f8fafc" stroke="{S}" stroke-width="5"/>',
            f'<rect x="332" y="316" width="32" height="32" fill="#f8fafc" stroke="{S}" stroke-width="5"/>',
            f'<path d="M242,166 Q206,104 186,116 M270,166 Q306,104 326,116" fill="none" stroke="{S}" stroke-width="8" stroke-linecap="round"/>',
            # Authentic body: gray in Normal (c3=#616364), pale/white in Shiny (c3=#f8fafc)
            f'<ellipse cx="256" cy="276" rx="28" ry="86" fill="{c3}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="186" r="34" fill="{c3}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="242" cy="182" r="9" fill="{eye}"/><circle cx="270" cy="182" r="9" fill="{eye}"/>',
        ]
    elif dex == 667:  # Litleo: adorable sitting dark-brown lion cub + spiked red flame mohawk tuft + tan snout & paws
        s += [
            f'<circle cx="176" cy="156" r="30" fill="{c1}" stroke="{S}" stroke-width="8"/><circle cx="336" cy="156" r="30" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="222,146 256,64 290,146" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="332" rx="82" ry="74" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="204" cy="384" r="24" fill="{c3}" stroke="{S}" stroke-width="7"/><circle cx="308" cy="384" r="24" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="208" r="72" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="232" rx="44" ry="28" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<polygon points="246,218 266,218 256,232" fill="{c2}"/>',
            f'<circle cx="224" cy="196" r="12" fill="{eye}"/><circle cx="288" cy="196" r="12" fill="{eye}"/>',
        ]
    elif dex == 668:  # Pyroar: regal full-grown fire lion + enormous sunburst crimson-gold royal mane + proud broad stance
        s += [
            f'<polygon points="256,62 296,118 364,86 356,158 424,186 372,238 408,302 336,296 256,336 176,296 104,302 140,238 88,186 156,158 148,86 216,118" fill="{c2}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="256,96 284,136 334,116 328,168 376,192 338,232 256,286 174,232 136,192 184,168 178,116 228,136" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<rect x="192" y="346" width="44" height="72" rx="14" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="276" y="346" width="44" height="72" rx="14" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="326" rx="88" ry="62" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="196" r="60" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="228" cy="188" r="12" fill="{eye}" stroke="{S}" stroke-width="4"/><circle cx="284" cy="188" r="12" fill="{eye}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 669:  # Flabébé: minuscule pixie perched atop a gigantic 5-petal floating flower cushion
        s += [
            f'<circle cx="256" cy="236" r="56" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="164" cy="284" r="56" fill="{c2}" stroke="{S}" stroke-width="8"/><circle cx="348" cy="284" r="56" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="196" cy="364" r="56" fill="{c2}" stroke="{S}" stroke-width="8"/><circle cx="316" cy="364" r="56" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="306" r="46" fill="#facc15" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="282" rx="26" ry="34" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="212" r="46" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="168" rx="34" ry="14" fill="#facc15" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="238" cy="210" r="9" fill="{eye}"/><circle cx="274" cy="210" r="9" fill="{eye}"/>',
        ]
    elif dex == 670:  # Floette: floating fairy holding a long-stemmed red blossom overhead like a parasol
        s += [
            f'<path d="M242,306 L342,148" stroke="{c3}" stroke-width="14" stroke-linecap="round"/>',
            f'<circle cx="342" cy="112" r="38" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="296" cy="146" r="38" fill="{c2}" stroke="{S}" stroke-width="7"/><circle cx="388" cy="146" r="38" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="342" cy="156" r="24" fill="#facc15" stroke="{S}" stroke-width="6"/>',
            f'<path d="M214,296 Q174,368 236,416 Q278,368 256,296 Z" fill="{c3}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="222" cy="276" rx="38" ry="44" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="178,204 128,162 192,184" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="266,204 316,162 252,184" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="222" cy="204" r="48" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="204" cy="202" r="9" fill="{eye}"/><circle cx="240" cy="202" r="9" fill="{eye}"/>',
        ]
    elif dex == 671:  # Florges: majestic floral queen + lush 6-flower wreath bouquet collar + sweeping emerald mermaid vine gown
        s += [
            f'<path d="M206,276 C146,346 196,422 336,418 C296,368 326,316 306,276 Z" fill="{c3}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<circle cx="136" cy="212" r="46" fill="{c2}" stroke="{S}" stroke-width="8"/><circle cx="376" cy="212" r="46" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="176" cy="268" r="46" fill="{c2}" stroke="{S}" stroke-width="8"/><circle cx="336" cy="268" r="46" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="176" cy="146" r="44" fill="{c2}" stroke="{S}" stroke-width="8"/><circle cx="336" cy="146" r="44" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="284" r="46" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="216,126 176,72 238,112" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="296,126 336,72 274,112" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="176" r="54" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="234" cy="174" r="10" fill="{eye}"/><circle cx="278" cy="174" r="10" fill="{eye}"/>',
        ]
    elif dex == 672:  # Skiddo: playful mountain-goat kid + small straight cream horns + green leafy saddle bush
        s += [
            f'<polygon points="212,146 192,84 234,136" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="300,146 320,84 278,136" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="188" y="352" width="34" height="62" rx="12" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="290" y="352" width="34" height="62" rx="12" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="316" rx="92" ry="66" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="206" cy="256" r="38" fill="{c2}" stroke="{S}" stroke-width="8"/><circle cx="256" cy="248" r="44" fill="{c2}" stroke="{S}" stroke-width="8"/><circle cx="306" cy="256" r="38" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="186" r="58" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="206" rx="24" ry="30" fill="{c3}"/>',
            f'<circle cx="228" cy="182" r="11" fill="{eye}"/><circle cx="284" cy="182" r="11" fill="{eye}"/>',
        ]
    elif dex == 673:  # Gogoat: sturdy rideable ram + massive curved black handlebar horns + lush dense emerald bush-mane
        s += [
            f'<path d="M208,142 Q122,56 76,126 Q116,146 146,126" fill="none" stroke="{c3}" stroke-width="24" stroke-linecap="round"/>',
            f'<path d="M304,142 Q390,56 436,126 Q396,146 366,126" fill="none" stroke="{c3}" stroke-width="24" stroke-linecap="round"/>',
            f'<rect x="172" y="346" width="44" height="72" rx="14" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="296" y="346" width="44" height="72" rx="14" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="316" rx="108" ry="74" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="176" cy="242" r="52" fill="{c2}" stroke="{S}" stroke-width="9"/><circle cx="256" cy="236" r="64" fill="{c2}" stroke="{S}" stroke-width="9"/><circle cx="336" cy="242" r="52" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="212,172 256,124 300,172 282,226 230,226" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<circle cx="232" cy="176" r="11" fill="{eye}"/><circle cx="280" cy="176" r="11" fill="{eye}"/>',
        ]
    elif dex == 674:  # Pancham: feisty little round panda cub + big white head + dark shorts + cheeky bamboo twig in mouth
        s += [
            f'<circle cx="176" cy="142" r="32" fill="{c2}" stroke="{S}" stroke-width="8"/><circle cx="336" cy="142" r="32" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="336" rx="76" ry="72" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="322" rx="46" ry="38" fill="{c1}"/>',
            f'<circle cx="164" cy="306" r="26" fill="{c2}" stroke="{S}" stroke-width="8"/><circle cx="348" cy="306" r="26" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="202" r="76" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="244,126 256,96 268,126" fill="{c1}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="222" cy="198" rx="22" ry="18" fill="{c2}"/><ellipse cx="290" cy="198" rx="22" ry="18" fill="{c2}"/>',
            f'<circle cx="222" cy="198" r="7" fill="#fff"/><circle cx="290" cy="198" r="7" fill="#fff"/>',
            f'<ellipse cx="308" cy="242" rx="28" ry="12" transform="rotate(-18 308 242)" fill="{c3}" stroke="{S}" stroke-width="5"/>',
        ]
    elif dex == 675:  # Pangoro: towering delinquent banchō bear + huge black coat-cape shoulders + massive brawling fists + bamboo shoot
        s += [
            f'<polygon points="154,212 72,276 92,396 184,366" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="358,212 440,276 420,396 328,366" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="306" rx="108" ry="102" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M136,216 Q256,284 376,216 L396,296 Q256,336 116,296 Z" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="192" cy="116" r="26" fill="{c1}" stroke="{S}" stroke-width="8"/><circle cx="320" cy="116" r="26" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="162" r="64" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="236,102 256,64 276,102" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="204,148 248,166 208,182" fill="{c1}"/><polygon points="308,148 264,166 304,182" fill="{c1}"/>',
            f'<circle cx="224" cy="166" r="8" fill="{eye}"/><circle cx="288" cy="166" r="8" fill="{eye}"/>',
            f'<line x1="276" y1="202" x2="366" y2="176" stroke="{c3}" stroke-width="12" stroke-linecap="round"/>',
        ]
    elif dex == 676:  # Furfrou: aristocratic poodle + sculpted plush crest & pom-pom fur trim
        s += [
            f'<circle cx="256" cy="126" r="56" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="176" cy="176" r="46" fill="{c1}" stroke="{S}" stroke-width="8"/><circle cx="336" cy="176" r="46" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="316" rx="84" ry="82" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="196" r="56" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="232" cy="192" r="11" fill="{eye}"/><circle cx="280" cy="192" r="11" fill="{eye}"/>',
        ]
    elif dex == 677:  # Espurr: haunted-stare little psychic kitten + folded-down flap ears + gigantic staring round lavender eyes
        s += [
            f'<ellipse cx="256" cy="336" rx="64" ry="66" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="312" rx="34" ry="26" fill="{c3}"/>',
            f'<ellipse cx="164" cy="178" rx="34" ry="52" transform="rotate(24 164 178)" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="348" cy="178" rx="34" ry="52" transform="rotate(-24 348 178)" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="202" r="78" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="220" cy="204" r="24" fill="{c2}" stroke="{S}" stroke-width="5"/><circle cx="292" cy="204" r="24" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="220" cy="204" r="11" fill="{eye}"/><circle cx="292" cy="204" r="11" fill="{eye}"/>',
            f'<circle cx="220" cy="204" r="4" fill="#fff"/><circle cx="292" cy="204" r="4" fill="#fff"/>',
        ]
    elif dex == 678:  # Meowstic: poised upright slender psychic cat + twin flared curled tails + upright swept ears + crisp white vest
        s += [
            f'<path d="M216,356 Q106,356 102,246 Q128,226 146,264" fill="none" stroke="{c1}" stroke-width="26" stroke-linecap="round"/>',
            f'<path d="M296,356 Q406,356 410,246 Q384,226 366,264" fill="none" stroke="{c1}" stroke-width="26" stroke-linecap="round"/>',
            f'<circle cx="116" cy="246" r="18" fill="{c2}"/><circle cx="396" cy="246" r="18" fill="{c2}"/>',
            f'<polygon points="196,158 148,74 236,132" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="316,158 364,74 276,132" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="196,144 168,98 220,132" fill="{c3}"/><polygon points="316,144 344,98 292,132" fill="{c3}"/>',
            f'<ellipse cx="256" cy="316" rx="64" ry="86" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="218,248 256,336 294,248" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="182" r="58" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="232" cy="182" rx="14" ry="12" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            f'<ellipse cx="280" cy="182" rx="14" ry="12" fill="{eye}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 679:  # Honedge: single vertical spectral broadsword + ornate hilt eye + long fluttering blue spirit cloth arm
        s += [
            f'<path d="M256,112 C346,84 426,156 396,264 C376,326 426,356 436,396" fill="none" stroke="{c2}" stroke-width="26" stroke-linecap="round"/>',
            f'<polygon points="228,176 284,176 278,392 256,428 234,392" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<line x1="256" y1="186" x2="256" y2="416" stroke="{S}" stroke-width="6"/>',
            f'<rect x="176" y="156" width="160" height="34" rx="12" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="242" y="84" width="28" height="72" rx="8" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="172" r="24" fill="{c2}" stroke="{S}" stroke-width="6"/><circle cx="256" cy="172" r="11" fill="{eye}"/>',
        ]
    elif dex == 680:  # Doublade: twin X-crossed spectral broadswords + dual ornate golden hilts & eyes + twin magenta sashes
        s += [
            f'<path d="M188,126 Q96,126 84,226 M324,126 Q416,126 428,226" fill="none" stroke="{c2}" stroke-width="22" stroke-linecap="round"/>',
            f'<g transform="rotate(-24 256 266)"><polygon points="234,116 278,116 272,404 256,432 240,404" fill="{c1}" stroke="{S}" stroke-width="8"/><rect x="196" y="148" width="120" height="28" rx="10" fill="{c3}" stroke="{S}" stroke-width="7"/><circle cx="256" cy="162" r="18" fill="{c2}" stroke="{S}" stroke-width="5"/><circle cx="256" cy="162" r="8" fill="{eye}"/></g>',
            f'<g transform="rotate(24 256 266)"><polygon points="234,116 278,116 272,404 256,432 240,404" fill="{c1}" stroke="{S}" stroke-width="8"/><rect x="196" y="148" width="120" height="28" rx="10" fill="{c3}" stroke="{S}" stroke-width="7"/><circle cx="256" cy="162" r="18" fill="{c2}" stroke="{S}" stroke-width="5"/><circle cx="256" cy="162" r="8" fill="{eye}"/></g>',
            f'<circle cx="256" cy="276" r="28" fill="{c3}" stroke="{S}" stroke-width="7"/>',
        ]
    elif dex == 681:  # Aegislash: royal sovereign sword-and-shield + ornate scalloped shield + crowned pommel + spectral purple ribbon arms
        s += [
            f'<path d="M196,216 C106,186 74,264 118,326 L166,306 M316,216 C406,186 438,264 394,326 L346,306" fill="none" stroke="{c2}" stroke-width="26" stroke-linecap="round"/>',
            f'<polygon points="224,136 288,136 282,402 256,432 230,402" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="216,126 236,68 256,104 276,68 296,126" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="162" r="26" fill="{S}"/><circle cx="256" cy="162" r="14" fill="{eye}"/>',
            f'<polygon points="156,226 256,196 356,226 336,346 256,402 176,346" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="184,242 256,222 328,242 312,332 256,374 200,332" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<line x1="256" y1="226" x2="256" y2="370" stroke="{c2}" stroke-width="14"/><line x1="196" y1="286" x2="316" y2="286" stroke="{c2}" stroke-width="14"/>',
        ]
    elif dex == 682:  # Spritzee: floating fluffy pink perfume bird + white plague-doctor curved beak mask + flapping side wings
        s += [
            f'<ellipse cx="122" cy="256" rx="48" ry="26" transform="rotate(-18 122 256)" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="390" cy="256" rx="48" ry="26" transform="rotate(18 390 256)" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M256,142 Q284,78 326,112 Q296,146 266,146 Z" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="264" r="106" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="196" cy="346" r="24" fill="{c1}" stroke="{S}" stroke-width="7"/><circle cx="316" cy="346" r="24" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<path d="M188,226 Q256,184 324,226 Q312,286 256,316 Q200,286 188,226 Z" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="222" cy="236" r="16" fill="{eye}" stroke="{S}" stroke-width="4"/><circle cx="290" cy="236" r="16" fill="{eye}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 683:  # Aromatisse: flamboyant can-can perfume dancer + layered deep-purple flamenco skirt + pink fur boa + gold cheek puffs
        s += [
            f'<path d="M196,264 L118,408 Q256,432 394,408 L316,264 Z" fill="{c2}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<path d="M148,356 Q256,386 364,356" fill="none" stroke="{c1}" stroke-width="14" stroke-linecap="round"/>',
            f'<circle cx="176" cy="256" r="46" fill="{c1}" stroke="{S}" stroke-width="9"/><circle cx="336" cy="256" r="46" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="256" rx="76" ry="52" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="196" cy="172" r="26" fill="{c3}" stroke="{S}" stroke-width="7"/><circle cx="316" cy="172" r="26" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<path d="M236,112 Q256,58 312,96 Q284,126 256,126 Z" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="168" r="56" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="240,182 256,216 272,182" fill="#f8fafc" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="232" cy="164" r="12" fill="{eye}"/><circle cx="280" cy="164" r="12" fill="{eye}"/>',
        ]
    elif dex == 684:  # Swirlix: bouncy scalloped cotton-candy cloud sphere + pink swirl stripes + dangling feet + sticking-out tongue
        s += [
            f'<circle cx="222" cy="392" r="22" fill="{c2}" stroke="{S}" stroke-width="7"/><circle cx="290" cy="392" r="22" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="156" r="56" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="164" cy="206" r="58" fill="{c1}" stroke="{S}" stroke-width="9"/><circle cx="348" cy="206" r="58" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="168" cy="306" r="58" fill="{c1}" stroke="{S}" stroke-width="9"/><circle cx="344" cy="306" r="58" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="346" r="56" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="256" r="102" fill="{c1}"/>',
            f'<path d="M188,186 Q256,148 324,186" fill="none" stroke="{c2}" stroke-width="12" stroke-linecap="round"/>',
            f'<ellipse cx="256" cy="256" rx="64" ry="52" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="256" cy="296" rx="18" ry="24" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="228" cy="244" r="12" fill="{eye}"/><circle cx="284" cy="244" r="12" fill="{eye}"/>',
        ]
    elif dex == 685:  # Slurpuff: upright whipped-cream meringue cupcake dog + red cherry on top + pink meringue skirt + floppy ears
        s += [
            f'<circle cx="256" cy="84" r="24" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="164" cy="176" rx="34" ry="54" transform="rotate(24 164 176)" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="348" cy="176" rx="34" ry="54" transform="rotate(-24 348 176)" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="184,264 328,264 358,396 154,396" fill="{c2}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<path d="M154,386 Q188,356 222,386 Q256,356 290,386 Q324,356 358,386" fill="none" stroke="{c1}" stroke-width="18" stroke-linecap="round"/>',
            f'<path d="M184,186 C184,104 328,104 328,186 C348,226 326,264 256,264 C186,264 164,226 184,186 Z" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="236" rx="16" ry="20" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="226" cy="196" r="12" fill="{eye}"/><circle cx="286" cy="196" r="12" fill="{eye}"/>',
        ]
    elif dex == 686:  # Inkay: cute hovering little blue squid + umbrella hood + twin yellow hypnosis spots + white ruffled skirt
        s += [
            f'<path d="M196,336 Q182,396 206,412 M236,342 L236,416 M276,342 L276,416 M316,336 Q330,396 306,412" stroke="{c1}" stroke-width="18" stroke-linecap="round"/>',
            f'<path d="M148,284 Q184,326 220,296 Q256,332 292,296 Q328,326 364,284 L336,246 L176,246 Z" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M142,248 C156,112 356,112 370,248 Z" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<circle cx="216" cy="182" r="18" fill="{c3}" stroke="{S}" stroke-width="5"/><circle cx="296" cy="182" r="18" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="228" cy="256" r="12" fill="{eye}"/><circle cx="284" cy="256" r="12" fill="{eye}"/>',
        ]
    elif dex == 687:  # Malamar: sinister towering upside-down squid mastermind + upright tentacle hair + glowing belly light-organs + fin arms
        s += [
            f'<path d="M172,276 L72,226 L108,336 L192,316 Z" fill="{c3}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M340,276 L440,226 L404,336 L320,316 Z" fill="{c3}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M216,148 Q168,72 126,96 M244,136 Q232,62 204,64 M268,136 Q280,62 308,64 M296,148 Q344,72 386,96" fill="none" stroke="{c1}" stroke-width="24" stroke-linecap="round"/>',
            f'<polygon points="184,186 328,186 296,418 216,418" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="284" r="20" fill="{c2}" stroke="{S}" stroke-width="5"/><circle cx="256" cy="346" r="18" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<polygon points="204,176 256,136 308,176 286,232 226,232" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="214,192 246,204 218,212" fill="{eye}"/><polygon points="298,192 266,204 294,212" fill="{eye}"/>',
        ]
    elif dex == 688:  # Binacle: jagged anchor rock base + TWO separate striped barnacle hand-heads glaring at each other
        s += [
            f'<polygon points="108,396 146,306 366,306 404,396" fill="#78716c" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<path d="M204,316 L176,204 M308,316 L336,204" stroke="{c1}" stroke-width="46" stroke-linecap="round"/>',
            f'<line x1="168" y1="264" x2="212" y2="254" stroke="{S}" stroke-width="10"/><line x1="300" y1="254" x2="344" y2="264" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="172" cy="186" r="48" fill="{c3}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="340" cy="186" r="48" fill="{c3}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="136,148 148,104 172,142 196,104 208,148" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<polygon points="304,148 316,104 340,142 364,104 376,148" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="176" cy="188" r="14" fill="{eye}" stroke="{S}" stroke-width="4"/><circle cx="176" cy="188" r="5" fill="{S}"/>',
            f'<circle cx="336" cy="188" r="14" fill="{eye}" stroke="{S}" stroke-width="4"/><circle cx="336" cy="188" r="5" fill="{S}"/>',
        ]
    elif dex == 689:  # Barbaracle: towering 7-barnacle rocky colossus + colossal splayed 5-finger palm head + clawed shoulders
        s += [
            f'<circle cx="118" cy="242" r="44" fill="{c3}" stroke="{S}" stroke-width="9"/><circle cx="394" cy="242" r="44" fill="{c3}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="172" y="348" width="52" height="68" rx="14" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="288" y="348" width="52" height="68" rx="14" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="156,226 356,226 332,356 180,356" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<line x1="168" y1="276" x2="344" y2="276" stroke="{c2}" stroke-width="18"/><line x1="176" y1="316" x2="336" y2="316" stroke="{c2}" stroke-width="14"/>',
            f'<polygon points="184,156 164,86 212,138 228,68 256,132 284,68 300,138 348,86 328,156" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<rect x="192" y="142" width="128" height="92" rx="28" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="188" r="24" fill="{eye}" stroke="{S}" stroke-width="6"/><circle cx="256" cy="188" r="10" fill="{S}"/>',
        ]
    elif dex == 690:  # Skrelp: small curled leafy seahorse + narrow tubular snout + ragged brown seaweed crown + coiled tail
        s += [
            f'<path d="M256,246 C276,326 356,346 346,396 C332,422 276,412 286,374" fill="none" stroke="{c1}" stroke-width="34" stroke-linecap="round"/>',
            f'<polygon points="216,136 168,78 242,126 276,72 292,136 346,96 312,156" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="246" cy="276" rx="54" ry="64" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="222" cy="284" rx="26" ry="42" fill="{c3}"/>',
            f'<polygon points="196,184 114,202 196,218" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="246" cy="186" r="56" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="222" cy="182" r="14" fill="{eye}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 691:  # Dragalge: regal towering leafy sea-dragon + sweeping crimson-brown kelp wing-fronds + tall crown + S-curved body
        s += [
            f'<polygon points="184,264 56,162 114,256 64,332 192,312" fill="{c3}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="328,264 456,162 398,256 448,332 320,312" fill="{c3}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M256,412 C188,376 316,326 256,236" fill="none" stroke="{c1}" stroke-width="64" stroke-linecap="round"/>',
            f'<polygon points="214,132 168,62 246,118 256,58 266,118 344,62 298,132" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="204,174 128,192 204,208" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="176" r="54" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="234" cy="172" r="12" fill="{eye}" stroke="{S}" stroke-width="4"/><circle cx="278" cy="172" r="12" fill="{eye}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 692:  # Clauncher: compact sky-blue pistol shrimp + long yellow antennae + chunky round right snapping claw
        s += [
            f'<path d="M184,186 Q126,104 78,126 M216,176 Q196,96 246,84" fill="none" stroke="{c3}" stroke-width="10" stroke-linecap="round"/>',
            f'<ellipse cx="196" cy="306" rx="82" ry="68" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M136,284 Q196,312 256,284" fill="none" stroke="{c2}" stroke-width="12"/>',
            f'<circle cx="196" cy="216" r="52" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="176" cy="212" r="12" fill="{c3}" stroke="{S}" stroke-width="4"/><circle cx="216" cy="212" r="12" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="176" cy="212" r="5" fill="{eye}"/><circle cx="216" cy="212" r="5" fill="{eye}"/>',
            f'<ellipse cx="352" cy="264" rx="84" ry="68" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M356,196 L356,256 L426,256" fill="none" stroke="{S}" stroke-width="10" stroke-linecap="round"/>',
            f'<circle cx="326" cy="264" r="18" fill="{c2}"/>',
        ]
    elif dex == 693:  # Clawitzer: sleek blue sniper shrimp dominated by a GIGANTIC streamlined right howitzer cannon-claw
        s += [
            f'<ellipse cx="148" cy="316" rx="64" ry="74" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="108,366 76,412 156,396" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="118,176 148,108 178,176" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="148" cy="216" r="48" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="132" cy="212" r="11" fill="{eye}"/><circle cx="166" cy="212" r="11" fill="{eye}"/>',
            f'<path d="M214,226 C264,148 416,148 462,246 C416,348 264,348 214,274 Z" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<line x1="276" y1="184" x2="276" y2="316" stroke="{c2}" stroke-width="18"/>',
            f'<line x1="336" y1="176" x2="336" y2="324" stroke="{c3}" stroke-width="18"/>',
            f'<circle cx="416" cy="248" r="28" fill="{c2}" stroke="{S}" stroke-width="7"/><circle cx="416" cy="248" r="14" fill="{eye}"/>',
        ]
    elif dex == 694:  # Helioptile: cute small yellow gecko-lizard + big floppy drooping black solar ear-flaps + curling striped tail
        s += [
            f'<path d="M326,346 Q418,336 416,256 Q396,232 374,256" fill="none" stroke="{c1}" stroke-width="24" stroke-linecap="round"/>',
            f'<circle cx="388" cy="252" r="16" fill="{c2}"/>',
            f'<ellipse cx="152" cy="226" rx="34" ry="78" transform="rotate(24 152 226)" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="360" cy="226" rx="34" ry="78" transform="rotate(-24 360 226)" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="152" cy="256" rx="18" ry="26" fill="{c3}"/><ellipse cx="360" cy="256" rx="18" ry="26" fill="{c3}"/>',
            f'<ellipse cx="256" cy="336" rx="74" ry="66" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="204" r="64" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M214,158 Q256,118 298,158 Z" fill="{c2}"/>',
            f'<circle cx="228" cy="204" r="14" fill="{eye}" stroke="{S}" stroke-width="4"/><circle cx="284" cy="204" r="14" fill="{eye}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 695:  # Heliolisk: tall slender bipedal frilled lizard + dramatic wide star-burst flared solar neck frill
        s += [
            f'<polygon points="256,64 288,128 364,96 346,166 422,196 356,236 392,302 316,276 256,312 196,276 120,302 156,236 90,196 166,166 148,96 224,128" fill="{c3}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="256,98 280,146 332,126 318,176 372,196 322,226 256,266 190,226 140,196 194,176 180,126 232,146" fill="{c1}" stroke="{S}" stroke-width="6"/>',
            f'<rect x="206" y="346" width="32" height="72" rx="12" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="274" y="346" width="32" height="72" rx="12" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="316" rx="64" ry="74" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="192" r="52" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="228" y="142" width="56" height="22" rx="8" fill="{c2}"/>',
            f'<circle cx="234" cy="188" r="11" fill="{eye}"/><circle cx="278" cy="188" r="11" fill="{eye}"/>',
        ]
    elif dex == 696:  # Tyrunt: chubby feisty baby T-Rex + oversized blocky head + jagged orange crest + fluffy white collar ruff
        s += [
            f'<polygon points="222,126 256,78 290,126" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="336" rx="76" ry="68" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="184,264 216,296 256,268 296,296 328,264 314,236 198,236" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<rect x="176" y="126" width="160" height="114" rx="30" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="212,236 226,216 240,236 272,236 286,216 300,236" fill="#fff"/>',
            f'<circle cx="222" cy="176" r="13" fill="{eye}" stroke="{S}" stroke-width="4"/><circle cx="290" cy="176" r="13" fill="{eye}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 697:  # Tyrantrum: towering colossal crimson T-Rex king + iconic golden jagged royal crown + grand white regal beard
        s += [
            f'<polygon points="184,126 206,62 238,108 256,56 274,108 306,62 328,126" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<rect x="176" y="348" width="54" height="72" rx="16" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="282" y="348" width="54" height="72" rx="16" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="316" rx="112" ry="88" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="148,242 204,316 256,284 308,316 364,242 336,204 176,204" fill="{c3}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<rect x="172" y="122" width="168" height="106" rx="24" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="214,226 232,198 250,226 262,226 280,198 298,226" fill="{c3}"/>',
            f'<circle cx="222" cy="166" r="13" fill="{eye}" stroke="{S}" stroke-width="4"/><circle cx="290" cy="166" r="13" fill="{eye}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 698:  # Amaura: sweet petite baby ice sauropod + waving pink-cyan aurora eyebrow ribbons + glowing flank crystal
        s += [
            f'<path d="M214,166 Q152,118 136,158 M298,166 Q360,118 376,158" fill="none" stroke="{c2}" stroke-width="20" stroke-linecap="round"/>',
            f'<rect x="192" y="352" width="36" height="62" rx="12" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="284" y="352" width="36" height="62" rx="12" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="322" rx="84" ry="64" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="256,296 276,322 256,348 236,322" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<rect x="234" y="216" width="44" height="68" rx="18" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="192" r="56" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="232" cy="188" r="12" fill="{c3}" stroke="{S}" stroke-width="4"/><circle cx="280" cy="188" r="12" fill="{c3}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 699:  # Aurorus: majestic long-necked ice brachiosaur + huge undulating aurora ribbon sails + diamond flank crystals
        s += [
            f'<path d="M226,142 C112,56 54,116 96,226 C138,176 186,196 226,232 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M286,142 C400,56 458,116 416,226 C374,176 326,196 286,232 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<rect x="176" y="352" width="42" height="68" rx="14" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="294" y="352" width="42" height="68" rx="14" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="326" rx="106" ry="68" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="204,306 222,326 204,346 186,326" fill="{eye}" stroke="{S}" stroke-width="5"/>',
            f'<polygon points="308,306 326,326 308,346 290,326" fill="{eye}" stroke="{S}" stroke-width="5"/>',
            f'<rect x="234" y="156" width="44" height="126" rx="18" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="146" r="46" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="236" cy="142" r="10" fill="{c3}"/><circle cx="276" cy="142" r="10" fill="{c3}"/>',
        ]
    elif dex == 700:  # Sylveon: fairy fox + twin pink-cyan fluttering ribbon feelers + big blue eyes
        s += [
            f'<path d="M184,232 Q88,176 96,264 M328,232 Q424,176 416,264" fill="none" stroke="{c2}" stroke-width="20" stroke-linecap="round"/>',
            f'<polygon points="184,162 154,74 226,142" fill="{c2}" stroke="{S}" stroke-width="8"/><polygon points="328,162 358,74 286,142" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="316" rx="82" ry="74" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="196" r="66" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="226" cy="196" r="14" fill="{c3}" stroke="{S}" stroke-width="4"/><circle cx="286" cy="196" r="14" fill="{c3}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 701:  # Hawlucha: masked wrestling eagle + dramatic emerald wing-cape + crimson wrestling mask
        s += [
            f'<polygon points="168,264 68,156 108,336 196,306" fill="{c3}" stroke="{S}" stroke-width="9"/><polygon points="344,264 444,156 404,336 316,306" fill="{c3}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="316" rx="78" ry="86" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="182" r="62" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="236,196 256,226 276,196" fill="{eye}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="228" cy="176" r="12" fill="{eye}"/><circle cx="284" cy="176" r="12" fill="{eye}"/>',
        ]
    elif dex == 702:  # Dedenne: chubby orange electric hamster + antenna whiskers + red cheeks + plug tail
        s += [
            f'<circle cx="168" cy="156" r="42" fill="{c1}" stroke="{S}" stroke-width="9"/><circle cx="344" cy="156" r="42" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="276" r="108" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="316" rx="68" ry="48" fill="{c2}"/>',
            f'<circle cx="196" cy="264" r="20" fill="{c3}" stroke="{S}" stroke-width="5"/><circle cx="316" cy="264" r="20" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="224" cy="236" r="12" fill="{eye}"/><circle cx="288" cy="236" r="12" fill="{eye}"/>',
        ]
    elif dex == 703:  # Carbink: hovering round rock-and-crystal sprite + fluffy white cotton ruff + azure diamond gems + rabbit rock ears
        s += [
            f'<polygon points="196,178 136,88 232,148" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="316,178 376,88 280,148" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="168,284 344,284 316,386 256,416 196,386" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="256,316 286,356 256,396 226,356" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<polygon points="184,316 208,348 184,376 160,348" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<polygon points="328,316 352,348 328,376 304,348" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="176" cy="272" r="44" fill="{c3}" stroke="{S}" stroke-width="8"/><circle cx="256" cy="284" r="52" fill="{c3}" stroke="{S}" stroke-width="8"/><circle cx="336" cy="272" r="44" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="204" r="64" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="256,152 272,174 256,192 240,174" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="226" cy="212" r="12" fill="{c2}" stroke="{S}" stroke-width="4"/><circle cx="286" cy="212" r="12" fill="{c2}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 704:  # Goomy: adorable tiny squishy lavender slug-blob + 4 soft wiggling antennae + wavy purple puddle skirt + green cheeks
        s += [
            f'<line x1="226" y1="212" x2="206" y2="122" stroke="{c1}" stroke-width="18" stroke-linecap="round"/>',
            f'<line x1="286" y1="212" x2="306" y2="122" stroke="{c1}" stroke-width="18" stroke-linecap="round"/>',
            f'<line x1="184" y1="242" x2="146" y2="178" stroke="{c1}" stroke-width="16" stroke-linecap="round"/>',
            f'<line x1="328" y1="242" x2="366" y2="178" stroke="{c1}" stroke-width="16" stroke-linecap="round"/>',
            f'<path d="M126,356 C126,204 386,204 386,356 Q344,396 300,368 Q256,404 212,368 Q168,396 126,356 Z" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<path d="M132,336 Q192,368 256,342 Q320,368 380,336 L378,364 Q320,396 256,372 Q192,396 134,364 Z" fill="{c2}"/>',
            f'<circle cx="182" cy="306" r="22" fill="{c3}" stroke="{S}" stroke-width="5"/><circle cx="330" cy="306" r="22" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="228" cy="284" r="11" fill="{eye}"/><circle cx="284" cy="284" r="11" fill="{eye}"/>',
            f'<path d="M236,312 Q246,326 256,312 Q266,326 276,312" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
        ]
    elif dex == 705:  # Sliggoo: gentle upright spiral-shelled lavender snail dragon + coiled glossy back shell + 4 drooping feelers
        s += [
            f'<circle cx="318" cy="306" r="96" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M318,246 C366,246 376,326 318,342 C276,352 268,296 306,288" fill="none" stroke="{S}" stroke-width="9" stroke-linecap="round"/>',
            f'<path d="M136,386 C156,306 256,316 336,386 Z" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M188,162 Q156,96 136,126 M228,156 Q256,88 278,118" fill="none" stroke="{c1}" stroke-width="16" stroke-linecap="round"/>',
            f'<rect x="168" y="186" width="68" height="162" rx="34" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="202" cy="186" r="54" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="174" cy="212" r="14" fill="{c3}"/><circle cx="232" cy="212" r="14" fill="{c3}"/>',
            f'<circle cx="186" cy="182" r="9" fill="{eye}"/><circle cx="220" cy="182" r="9" fill="{eye}"/>',
        ]
    elif dex == 706:  # Goodra: tall huggable gentle slime-dragon + sweeping curled twin antennae + huge green-spotted curled tail + dripping goo
        s += [
            f'<path d="M306,368 C436,386 456,226 364,212 C336,246 366,306 296,326 Z" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="394" cy="284" r="16" fill="{c3}" stroke="{S}" stroke-width="4"/><circle cx="372" cy="336" r="14" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<path d="M214,136 Q136,56 106,118 Q138,146 164,122" fill="none" stroke="{c1}" stroke-width="22" stroke-linecap="round"/>',
            f'<path d="M298,136 Q376,56 406,118 Q374,146 348,122" fill="none" stroke="{c1}" stroke-width="22" stroke-linecap="round"/>',
            f'<ellipse cx="246" cy="316" rx="92" ry="96" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="246" cy="336" rx="64" ry="62" fill="{c2}"/>',
            f'<circle cx="246" cy="176" r="58" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="204" cy="196" r="14" fill="{c3}"/><circle cx="288" cy="196" r="14" fill="{c3}"/>',
            f'<circle cx="226" cy="172" r="11" fill="{eye}"/><circle cx="266" cy="172" r="11" fill="{eye}"/>',
        ]
    elif dex == 707:  # Klefki: floating silver keyring sprite + dangling colorful keys + pink bow crest
        s += [
            f'<circle cx="256" cy="276" r="112" fill="none" stroke="{c1}" stroke-width="24"/>',
            f'<circle cx="256" cy="156" r="56" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="112" r="22" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<rect x="216" y="346" width="22" height="68" rx="6" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<rect x="274" y="346" width="22" height="68" rx="6" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="236" cy="156" r="10" fill="{eye}"/><circle cx="276" cy="156" r="10" fill="{eye}"/>',
        ]
    elif dex == 708:  # Phantump: cute floating haunted tree-stump spirit + two leafy twig horns + wispy dark ghost tail + twin glowing red eyes
        s += [
            f'<path d="M196,296 C156,368 236,396 256,422 C276,396 356,368 316,296 Z" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M196,158 L156,96 M316,158 L356,96" stroke="{c1}" stroke-width="18" stroke-linecap="round"/>',
            f'<ellipse cx="146" cy="92" rx="28" ry="16" transform="rotate(-24 146 92)" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="366" cy="92" rx="28" ry="16" transform="rotate(24 366 92)" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<rect x="172" y="152" width="168" height="164" rx="44" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="242" rx="58" ry="52" fill="{c2}"/>',
            f'<circle cx="232" cy="232" r="14" fill="{eye}"/><circle cx="280" cy="232" r="14" fill="{eye}"/>',
            f'<circle cx="256" cy="264" r="10" fill="{eye}"/>',
        ]
    elif dex == 709:  # Trevenant: towering terrifying haunted elder-tree + dense spooky leaf canopy + single blazing cyclops eye + spider roots
        s += [
            f'<path d="M176,368 L96,418 M216,376 L176,422 M296,376 L336,422 M336,368 L416,418" stroke="{c1}" stroke-width="22" stroke-linecap="round"/>',
            f'<path d="M168,264 L72,216 L96,264 M344,264 L440,216 L416,264" fill="none" stroke="{c1}" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<circle cx="176" cy="136" r="56" fill="{c2}" stroke="{S}" stroke-width="9"/><circle cx="256" cy="108" r="64" fill="{c2}" stroke="{S}" stroke-width="9"/><circle cx="336" cy="136" r="56" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="168,176 344,176 322,386 190,386" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="212,248 256,216 300,248 286,298 226,298" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="256" r="22" fill="{eye}" stroke="{S}" stroke-width="5"/><circle cx="256" cy="256" r="8" fill="#fef08a"/>',
        ]
    elif dex == 710:  # Pumpkaboo: plump floating jack-o-lantern pumpkin-cat + glowing belly lantern holes + brown cat-eared ghost top
        s += [
            f'<ellipse cx="256" cy="316" rx="118" ry="86" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M204,236 Q184,316 204,396 M308,236 Q328,316 308,396" fill="none" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="216" cy="316" r="20" fill="{c3}" stroke="{S}" stroke-width="5"/><circle cx="296" cy="316" r="20" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<polygon points="204,158 176,96 236,138" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="308,158 336,96 276,138" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="186" r="62" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="232" cy="182" r="12" fill="{c3}"/><circle cx="280" cy="182" r="12" fill="{c3}"/>',
        ]
    elif dex == 711:  # Gourgeist: tall eerie pumpkin-witch + wide scalloped jack-o-lantern skirt + slender candle torso + long curly hair-arms
        s += [
            f'<path d="M214,136 C126,76 58,156 88,264 C104,296 146,276 132,236" fill="none" stroke="{c2}" stroke-width="26" stroke-linecap="round"/>',
            f'<path d="M298,136 C386,76 454,156 424,264 C408,296 366,276 380,236" fill="none" stroke="{c2}" stroke-width="26" stroke-linecap="round"/>',
            f'<ellipse cx="256" cy="342" rx="116" ry="72" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="216" cy="342" r="18" fill="{c3}" stroke="{S}" stroke-width="5"/><circle cx="296" cy="342" r="18" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<polygon points="222,196 290,196 306,296 206,296" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="148" r="46" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="238" cy="146" r="10" fill="{c3}"/><circle cx="274" cy="146" r="10" fill="{c3}"/>',
        ]
    elif dex == 712:  # Bergmite: sharp pyramidal faceted ice-chunk carapace + recessed glowing yellow eyes + stubby ice feet
        s += [
            f'<rect x="176" y="346" width="44" height="44" rx="10" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="292" y="346" width="44" height="44" rx="10" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="256,88 402,296 356,364 156,364 110,296" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="256,88 332,276 180,276" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<rect x="176" y="284" width="160" height="44" rx="12" fill="{eye}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="216" cy="306" r="14" fill="{c3}"/><circle cx="296" cy="306" r="14" fill="{c3}"/>',
        ]
    elif dex == 713:  # Avalugg: colossal flat-top aircraft-carrier tabular iceberg tortoise + cracked icy flanks + 4 massive pillar legs
        s += [
            f'<rect x="108" y="342" width="56" height="68" rx="12" fill="{c3}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="348" y="342" width="56" height="68" rx="12" fill="{c3}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="206" y="348" width="100" height="58" rx="12" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="56,184 456,184 422,348 90,348" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="56,184 456,184 432,226 80,226" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polyline points="168,226 196,284 176,348" fill="none" stroke="{c3}" stroke-width="10"/>',
            f'<polyline points="344,226 316,284 336,348" fill="none" stroke="{c3}" stroke-width="10"/>',
            f'<circle cx="226" cy="296" r="14" fill="{eye}" stroke="{S}" stroke-width="5"/><circle cx="286" cy="296" r="14" fill="{eye}" stroke="{S}" stroke-width="5"/>',
        ]
    elif dex == 714:  # Noibat: cute little fuzzy purple fruit-bat + small dark spread wings + enormously oversized megaphone speaker ears
        s += [
            f'<polygon points="184,296 76,246 106,346 196,336" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="328,296 436,246 406,346 316,336" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="144" cy="148" rx="68" ry="82" transform="rotate(-24 144 148)" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="368" cy="148" rx="68" ry="82" transform="rotate(24 368 148)" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="144" cy="148" r="38" fill="{c2}" stroke="{c3}" stroke-width="6"/><circle cx="368" cy="148" r="38" fill="{c2}" stroke="{c3}" stroke-width="6"/>',
            f'<ellipse cx="256" cy="336" rx="58" ry="56" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="226" r="62" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="228" cy="222" r="14" fill="{c3}" stroke="{S}" stroke-width="4"/><circle cx="284" cy="222" r="14" fill="{c3}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 715:  # Noivern: fierce aerodynamic sonic wyvern + huge wide sweeping jagged bat-wings + fluffy teal mane + subwoofer ears
        s += [
            f'<polygon points="184,264 46,118 68,264 114,252 96,356 204,312" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="328,264 466,118 444,264 398,252 416,356 308,312" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="154,248 82,172 104,262" fill="{c2}"/><polygon points="358,248 430,172 408,262" fill="{c2}"/>',
            f'<polygon points="196,158 118,64 218,126" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="316,158 394,64 294,126" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<circle cx="156" cy="112" r="24" fill="{c3}" stroke="{S}" stroke-width="6"/><circle cx="356" cy="112" r="24" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="256" cy="322" rx="68" ry="86" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="242" rx="82" ry="38" fill="{c3}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="204,176 256,126 308,176 284,226 228,226" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="218,174 246,186 222,194" fill="{eye}"/><polygon points="294,174 266,186 290,194" fill="{eye}"/>',
        ]
    elif dex == 716:  # Xerneas: radiant life stag + towering golden prismatic X-antlers
        s += [
            f'<path d="M216,156 L126,58 M168,104 L118,126 M296,156 L386,58 M344,104 L394,126" stroke="{c3}" stroke-width="18" stroke-linecap="round"/>',
            f'<circle cx="126" cy="58" r="16" fill="{eye}"/><circle cx="386" cy="58" r="16" fill="#38bdf8"/>',
            f'<ellipse cx="256" cy="316" rx="88" ry="82" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="232" y="156" width="48" height="106" rx="20" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="156" r="48" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="236" cy="152" r="10" fill="{c3}"/><circle cx="276" cy="152" r="10" fill="{c3}"/>',
        ]
    elif dex == 717:  # Yveltal: destruction dark condor + dramatic crimson-black Y-wingspan + fluffy collar
        s += [
            f'<polygon points="236,246 58,96 96,264 216,284" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="276,246 454,96 416,264 296,284" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="216,284 256,422 296,284" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="186" r="56" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="232" cy="182" r="12" fill="{eye}"/><circle cx="280" cy="182" r="12" fill="{eye}"/>',
        ]
    elif dex == 718:  # Zygarde: emerald hexagonal-scale guardian serpent + glowing neon green chest hexagons
        s += [
            f'<path d="M168,216 L96,136 L146,284 M344,216 L416,136 L366,284" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M256,396 C176,368 336,306 256,216" fill="none" stroke="{c1}" stroke-width="76" stroke-linecap="round"/>',
            f'<polygon points="256,226 286,256 256,286 226,256" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<polygon points="256,306 286,336 256,366 226,336" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="256" cy="168" r="58" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="232" cy="164" r="12" fill="{c2}"/><circle cx="280" cy="164" r="12" fill="{c2}"/>',
        ]
    elif dex == 719:  # Diancie: radiant fairytale diamond princess + faceted pink crystal crown + white ballgown + hovering gem base
        s += [
            f'<polygon points="184,356 328,356 296,424 216,424" fill="#64748b" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="256,342 296,386 256,428 216,386" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="256,226 142,368 370,368" fill="{c2}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="184,156 126,112 162,216 204,196" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="328,156 386,112 350,216 308,196" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="204,136 256,58 308,136 284,162 228,162" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="256,112 274,136 256,156 238,136" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="256" cy="186" r="52" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="234" cy="186" r="12" fill="{eye}"/><circle cx="278" cy="186" r="12" fill="{eye}"/>',
        ]
    elif dex == 720:  # Hoopa: mischievous dimensional djinn + glowing golden portal hoop rings
        s += [
            f'<circle cx="256" cy="276" r="118" fill="none" stroke="{c2}" stroke-width="18"/>',
            f'<circle cx="256" cy="226" r="78" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="222" cy="222" r="16" fill="{c2}" stroke="{S}" stroke-width="4"/><circle cx="290" cy="222" r="16" fill="{c2}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 721:  # Volcanion: steam-ring crimson titan + massive arched back steam-cannon ring
        s += [
            f'<path d="M136,246 C136,74 376,74 376,246" fill="none" stroke="{c1}" stroke-width="34" stroke-linecap="round"/>',
            f'<ellipse cx="256" cy="306" rx="116" ry="92" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="196" y="256" width="120" height="44" rx="14" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="226" cy="212" r="14" fill="{c3}"/><circle cx="286" cy="212" r="14" fill="{c3}"/>',
        ]

    return [x for x in s if x]
