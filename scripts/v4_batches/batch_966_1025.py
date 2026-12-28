"""Bespoke stylized-geometric SVG creature specs for Paldea #966-#1025 + Tatsugiri/Dudunsparce/Gimmighoul forms."""
from __future__ import annotations
from typing import Dict, List

SPECIES_BATCH_966_1025: Dict[int, dict] = {
    966:  {"n": "Revavroom",    "np": ("#242834","#94a3b8","#facc15","#38bdf8","#1e293b"), "sp": ("#3a3014","#facc15","#f59e0b","#38bdf8","#1e293b"), "sc": 1.00},
    967:  {"n": "Cyclizar",     "np": ("#1c3820","#22c55e","#f8fafc","#1e293b","#38bdf8"), "sp": ("#262b36","#cbd5e1","#4ade80","#1e293b","#38bdf8"), "sc": 0.99},
    968:  {"n": "Orthworm",     "np": ("#3d2028","#f472b6","#cbd5e1","#38bdf8","#1e293b"), "sp": ("#162f45","#38bdf8","#cbd5e1","#facc15","#1e293b"), "sc": 0.98},
    969:  {"n": "Glimmet",      "np": ("#162c45","#38bdf8","#a855f7","#facc15","#1e293b"), "sp": ("#163838","#5eead4","#38bdf8","#facc15","#1e293b"), "sc": 0.92},
    970:  {"n": "Glimmora",     "np": ("#162a45","#38bdf8","#7e22ce","#facc15","#f8fafc"), "sp": ("#163838","#2dd4bf","#38bdf8","#facc15","#f8fafc"), "sc": 1.00},
    971:  {"n": "Greavard",     "np": ("#2a2a36","#f8fafc","#a855f7","#facc15","#1e293b"), "sp": ("#3a3114","#fef08a","#a855f7","#facc15","#1e293b"), "sc": 0.92},
    972:  {"n": "Houndstone",   "np": ("#282834","#e2e8f0","#a855f7","#facc15","#1e293b"), "sp": ("#3a3016","#fde047","#a855f7","#facc15","#1e293b"), "sc": 1.00},
    973:  {"n": "Flamigo",      "np": ("#3d2232","#f472b6","#f8fafc","#1e293b","#facc15"), "sp": ("#3d2834","#fbcfe8","#f8fafc","#1e293b","#facc15"), "sc": 0.98},
    974:  {"n": "Cetoddle",     "np": ("#242c38","#f8fafc","#f472b6","#38bdf8","#1e293b"), "sp": ("#22242c","#334155","#f97316","#f8fafc","#1e293b"), "sc": 0.93},
    975:  {"n": "Cetitan",      "np": ("#242c38","#f8fafc","#f472b6","#38bdf8","#1e293b"), "sp": ("#1e2028","#1e293b","#f97316","#f8fafc","#facc15"), "sc": 1.00},
    976:  {"n": "Veluza",       "np": ("#242838","#cbd5e1","#7e22ce","#38bdf8","#ef4444"), "sp": ("#1c3824","#4ade80","#7e22ce","#38bdf8","#ef4444"), "sc": 0.98},
    977:  {"n": "Dondozo",      "np": ("#162a45","#1f528a","#e1e1ea","#0da9f7","#1e293b"), "sp": ("#2b2e3b","#d4d4e1","#dfdfe9","#dccc3a","#1e293b"), "sc": 1.00},
    978:  {"n": "Tatsugiri",    "np": ("#3d2416","#f97316","#f8fafc","#facc15","#1e293b"), "sp": ("#33241c","#9a5b32","#f8fafc","#facc15","#1e293b"), "sc": 0.91},
    979:  {"n": "Annihilape",   "np": ("#262436","#64748b","#cbd5e1","#dc2626","#ef4444"), "sp": ("#18283d","#38bdf8","#cbd5e1","#dc2626","#ef4444"), "sc": 1.00},
    980:  {"n": "Clodsire",     "np": ("#33261c","#78350f","#9a5b32","#fef3c7","#1e293b"), "sp": ("#262238","#4c1d95","#7e22ce","#e2e8f0","#1e293b"), "sc": 0.99},
    981:  {"n": "Farigiraf",    "np": ("#3a3014","#facc15","#78350f","#f472b6","#1e293b"), "sp": ("#182c42","#facc15","#3b82f6","#f472b6","#1e293b"), "sc": 1.00},
    982:  {"n": "Dudunsparce",  "np": ("#3a3116","#facc15","#38bdf8","#f8fafc","#1e293b"), "sp": ("#3d2432","#facc15","#ec4899","#f8fafc","#1e293b"), "sc": 0.98},
    983:  {"n": "Kingambit",    "np": ("#3d1a1c","#1e293b","#dc2626","#facc15","#f8fafc"), "sp": ("#162845","#1e293b","#2563eb","#facc15","#f8fafc"), "sc": 1.00},
    984:  {"n": "Colmilargo",   "np": ("#242430","#475569","#dc2626","#facc15","#f8fafc"), "sp": ("#26381c","#84cc16","#dc2626","#facc15","#f8fafc"), "sc": 1.00},
    985:  {"n": "Colagrito",    "np": ("#3d2434","#f9a8d4","#f472b6","#facc15","#ef4444"), "sp": ("#3d2036","#f472b6","#ec4899","#dc2626","#facc15"), "sc": 0.98},
    986:  {"n": "Furioseta",    "np": ("#1c3820","#22c55e","#dc2626","#f8fafc","#facc15"), "sp": ("#162c45","#22c55e","#3b82f6","#f8fafc","#facc15"), "sc": 0.99},
    987:  {"n": "Melenaleteo",  "np": ("#24243d","#312e81","#ec4899","#facc15","#f8fafc"), "sp": ("#2a381c","#84cc16","#ec4899","#facc15","#f8fafc"), "sc": 0.98},
    988:  {"n": "Reptalada",    "np": ("#3d2016","#f97316","#f8fafc","#1e293b","#38bdf8"), "sp": ("#3a3014","#facc15","#f8fafc","#1e293b","#38bdf8"), "sc": 1.00},
    989:  {"n": "Pelarena",     "np": ("#242834","#94a3b8","#ef4444","#3b82f6","#facc15"), "sp": ("#3a3014","#facc15","#ef4444","#3b82f6","#f8fafc"), "sc": 0.99},
    990:  {"n": "Ferrodada",    "np": ("#242836","#cbd5e1","#ef4444","#38bdf8","#1e293b"), "sp": ("#282b38","#e2e8f0","#94a3b8","#38bdf8","#1e293b"), "sc": 0.99},
    991:  {"n": "Ferrosaco",    "np": ("#3d1c1c","#dc2626","#f8fafc","#38bdf8","#facc15"), "sp": ("#282b36","#cbd5e1","#f8fafc","#38bdf8","#facc15"), "sc": 0.96},
    992:  {"n": "Ferropalmas",  "np": ("#242634","#334155","#facc15","#f97316","#38bdf8"), "sp": ("#282b36","#cbd5e1","#facc15","#f97316","#38bdf8"), "sc": 1.00},
    993:  {"n": "Ferrocuello",  "np": ("#242438","#334155","#a855f7","#ec4899","#38bdf8"), "sp": ("#282b36","#cbd5e1","#a855f7","#ec4899","#38bdf8"), "sc": 1.00},
    994:  {"n": "Ferropolilla", "np": ("#3d2016","#f8fafc","#f97316","#a855f7","#38bdf8"), "sp": ("#282b36","#e2e8f0","#cbd5e1","#a855f7","#38bdf8"), "sc": 1.00},
    995:  {"n": "Ferropúas",    "np": ("#1c3822","#22c55e","#334155","#facc15","#38bdf8"), "sp": ("#282b36","#cbd5e1","#64748b","#facc15","#38bdf8"), "sc": 1.00},
    996:  {"n": "Frigibax",     "np": ("#1e283a","#98a1ac","#3b566c","#fde301","#ef4444"), "sp": ("#163238","#91b0b2","#67acab","#fbd578","#ef4444"), "sc": 0.91},
    997:  {"n": "Arctibax",     "np": ("#1e2638","#59829b","#cefcfd","#fdac0c","#ef4444"), "sp": ("#163238","#6ab3b0","#cefdfd","#eb97be","#ef4444"), "sc": 0.96},
    998:  {"n": "Baxcalibur",   "np": ("#1c2438","#3a556c","#d62828","#b6dee0","#facc15"), "sp": ("#162d38","#39636a","#f472b6","#b6dee0","#facc15"), "sc": 1.00},
    999:  {"n": "Gimmighoul",   "np": ("#3a3016","#cbd5e1","#facc15","#dc2626","#1e293b"), "sp": ("#3a3218","#f8fafc","#facc15","#dc2626","#1e293b"), "sc": 0.91},
    1000: {"n": "Gholdengo",    "np": ("#3a3014","#facc15","#eab308","#ef4444","#1e293b"), "sp": ("#3a3116","#fde047","#cbd5e1","#ef4444","#1e293b"), "sc": 1.00},
    1001: {"n": "Wo-Chien",     "np": ("#1c3820","#22c55e","#78350f","#facc15","#dc2626"), "sp": ("#33261a","#d97706","#78350f","#facc15","#dc2626"), "sc": 1.00},
    1002: {"n": "Chien-Pao",    "np": ("#162f45","#f8fafc","#7dd3fc","#38bdf8","#facc15"), "sp": ("#332820","#a8794b","#f8fafc","#38bdf8","#facc15"), "sc": 1.00},
    1003: {"n": "Ting-Lu",      "np": ("#33261c","#57534e","#16a34a","#f97316","#facc15"), "sp": ("#1c3824","#475569","#22c55e","#f97316","#facc15"), "sc": 1.00},
    1004: {"n": "Chi-Yu",       "np": ("#3d1c16","#f97316","#dc2626","#facc15","#f8fafc"), "sp": ("#162c45","#38bdf8","#2563eb","#facc15","#f8fafc"), "sc": 0.99},
    1005: {"n": "Bramaluna",    "np": ("#162845","#1d4ed8","#dc2626","#facc15","#38bdf8"), "sp": ("#1c3820","#22c55e","#facc15","#ef4444","#38bdf8"), "sc": 1.00},
    1006: {"n": "Ferropaladín", "np": ("#3d2032","#f8fafc","#ec4899","#22c55e","#38bdf8"), "sp": ("#282b36","#e2e8f0","#cbd5e1","#22c55e","#38bdf8"), "sc": 1.00},
    1007: {"n": "Koraidon",     "np": ("#3d181c","#dc2626","#facc15","#f8fafc","#38bdf8"), "sp": ("#1b1d26","#1e293b","#dc2626","#facc15","#38bdf8"), "sc": 1.00},
    1008: {"n": "Miraidon",     "np": ("#241c45","#4f46e5","#a855f7","#38bdf8","#facc15"), "sp": ("#262936","#cbd5e1","#a855f7","#38bdf8","#facc15"), "sc": 1.00},
    1009: {"n": "Ondulagua",    "np": ("#162d45","#38bdf8","#a855f7","#f8fafc","#dc2626"), "sp": ("#163838","#2dd4bf","#38bdf8","#f8fafc","#dc2626"), "sc": 1.00},
    1010: {"n": "Ferroverdor",  "np": ("#1c3824","#4ade80","#ec4899","#f8fafc","#38bdf8"), "sp": ("#282b36","#cbd5e1","#ec4899","#4ade80","#38bdf8"), "sc": 1.00},
    1011: {"n": "Dipplin",      "np": ("#3d1c1c","#dc2626","#facc15","#22c55e","#1e293b"), "sp": ("#3a3014","#facc15","#eab308","#22c55e","#1e293b"), "sc": 0.95},
    1012: {"n": "Poltchageist", "np": ("#1c3820","#22c55e","#f8fafc","#facc15","#1e293b"), "sp": ("#1a3824","#16a34a","#e2e8f0","#facc15","#1e293b"), "sc": 0.92},
    1013: {"n": "Sinistcha",    "np": ("#1c3820","#22c55e","#f8fafc","#facc15","#1e293b"), "sp": ("#1a3824","#16a34a","#e2e8f0","#facc15","#1e293b"), "sc": 0.98},
    1014: {"n": "Okidogi",      "np": ("#22262c","#1e293b","#a855f7","#22c55e","#facc15"), "sp": ("#262436","#334155","#c084fc","#4ade80","#facc15"), "sc": 1.00},
    1015: {"n": "Munkidori",    "np": ("#242438","#1e293b","#a855f7","#38bdf8","#facc15"), "sp": ("#262238","#334155","#c084fc","#67e8f9","#facc15"), "sc": 0.98},
    1016: {"n": "Fezandipiti",  "np": ("#2a2234","#1e293b","#a855f7","#ec4899","#facc15"), "sp": ("#2c2036","#334155","#c084fc","#f472b6","#facc15"), "sc": 0.99},
    1017: {"n": "Ogerpon",      "np": ("#1c3820","#22c55e","#f97316","#facc15","#38bdf8"), "sp": ("#1f3824","#4ade80","#f97316","#fde047","#38bdf8"), "sc": 0.99},
    1018: {"n": "Archaludon",   "np": ("#242938","#cbd5e1","#2563eb","#ef4444","#facc15"), "sp": ("#282c38","#e2e8f0","#64748b","#ef4444","#facc15"), "sc": 1.00},
    1019: {"n": "Hydrapple",    "np": ("#3d1c1c","#dc2626","#facc15","#22c55e","#1e293b"), "sp": ("#3a3014","#facc15","#eab308","#4ade80","#1e293b"), "sc": 1.00},
    1020: {"n": "Flamariete",   "np": ("#3d2018","#dc2626","#f97316","#facc15","#f8fafc"), "sp": ("#382418","#ea580c","#facc15","#f8fafc","#38bdf8"), "sc": 1.00},
    1021: {"n": "Electrofuria", "np": ("#3a3014","#facc15","#1e293b","#a855f7","#38bdf8"), "sp": ("#3d2814","#f59e0b","#1e293b","#c084fc","#38bdf8"), "sc": 1.00},
    1022: {"n": "Ferromole",    "np": ("#332820","#cbd5e1","#a8794b","#f97316","#38bdf8"), "sp": ("#282b36","#e2e8f0","#94a3b8","#f97316","#38bdf8"), "sc": 1.00},
    1023: {"n": "Ferrotesta",   "np": ("#162c45","#38bdf8","#facc15","#cbd5e1","#38bdf8"), "sp": ("#282b36","#e2e8f0","#facc15","#38bdf8","#67e8f9"), "sc": 1.00},
    1024: {"n": "Terapagos",    "np": ("#162d45","#38bdf8","#7dd3fc","#facc15","#ec4899"), "sp": ("#163838","#2dd4bf","#67e8f9","#facc15","#ec4899"), "sc": 1.00},
    1025: {"n": "Pecharunt",    "np": ("#2b1a40","#a855f7","#ec4899","#1e293b","#facc15"), "sp": ("#2e1c42","#c084fc","#f472b6","#1e293b","#facc15"), "sc": 0.96},
}

REGIONAL_OVERRIDES_966_1025: Dict[str, dict] = {
    "f-978-curvada":  {"np": ("#3d2416","#f97316","#f8fafc","#facc15","#1e293b"), "sp": ("#33241c","#9a5b32","#f8fafc","#facc15","#1e293b")},
    "f-978-languida": {"np": ("#3d202e","#f472b6","#f8fafc","#fbcfe8","#1e293b"), "sp": ("#282a34","#f8fafc","#f472b6","#e2e8f0","#1e293b")},
    "f-978-recta":    {"np": ("#3a3114","#facc15","#f8fafc","#fef08a","#1e293b"), "sp": ("#3d2416","#f97316","#f8fafc","#facc15","#1e293b")},
    "f-982-dos":      {"np": ("#3a3116","#facc15","#38bdf8","#f8fafc","#1e293b"), "sp": ("#3d2432","#facc15","#ec4899","#f8fafc","#1e293b")},
    "f-982-tres":     {"np": ("#3a3116","#facc15","#38bdf8","#f8fafc","#1e293b"), "sp": ("#3d2432","#facc15","#ec4899","#f8fafc","#1e293b"), "extra_svg": '<circle cx="366" cy="306" r="36" fill="#facc15" stroke="#0f172a" stroke-width="8"/>'},
    "f-999-andante":  {"np": ("#3a3016","#cbd5e1","#facc15","#dc2626","#1e293b"), "sp": ("#3a3218","#f8fafc","#facc15","#dc2626","#1e293b")},
    "f-999-cofre":    {"np": ("#3d1c1c","#dc2626","#facc15","#cbd5e1","#1e293b"), "sp": ("#3a2e14","#dc2626","#fde047","#f8fafc","#1e293b"), "extra_svg": '<rect x="136" y="236" width="240" height="146" rx="18" fill="#dc2626" stroke="#0f172a" stroke-width="10"/><rect x="236" y="264" width="40" height="44" rx="8" fill="#facc15" stroke="#0f172a" stroke-width="6"/>'},
}


def build_body_966_1025(dex: int, c1: str, c2: str, c3: str, eye: str) -> List[str]:
    S = "#0f172a"
    s: List[str] = []

    if dex == 966:  # Revavroom: multi-cylinder hot-rod engine monster + twin exhaust stacks + golden wheels
        s += [
            f'<circle cx="156" cy="366" r="42" fill="{S}"/><circle cx="356" cy="366" r="42" fill="{S}"/>',
            f'<rect x="126" y="186" width="260" height="176" rx="34" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="264" r="46" fill="{c2}" stroke="{S}" stroke-width="8"/><circle cx="256" cy="264" r="18" fill="{c3}"/>',
        ]
    elif dex == 967:  # Cyclizar: nimble emerald bike-lizard + white curled handlebar crests + black tire throat & curled tail
        s += [
            f'<path d="M312,336 C406,356 426,256 356,246 C324,242 324,292 362,292" fill="none" stroke="{c3}" stroke-width="26" stroke-linecap="round"/>',
            f'<path d="M214,154 Q142,84 112,138 M298,154 Q370,84 400,138" fill="none" stroke="{c2}" stroke-width="20" stroke-linecap="round"/>',
            f'<rect x="176" y="346" width="38" height="62" rx="14" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="298" y="346" width="38" height="62" rx="14" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="306" rx="88" ry="68" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="306" r="44" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="306" r="18" fill="{c2}"/>',
            f'<polygon points="196,174 256,128 316,174 294,234 218,234" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<circle cx="228" cy="184" r="11" fill="{eye}"/><circle cx="284" cy="184" r="11" fill="{eye}"/>',
        ]
    elif dex == 1007:  # Koraidon: majestic primal feathered scarlet Winged King + sweeping Mayan white/gold head plumes + wheel chest
        s += [
            f'<polygon points="212,158 62,72 114,196 196,196" fill="{c3}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="300,158 450,72 398,196 316,196" fill="{c3}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="192,158 96,104 134,182" fill="{c2}"/><polygon points="320,158 416,104 378,182" fill="{c2}"/>',
            f'<path d="M168,356 L128,418 M344,356 L384,418" stroke="{c1}" stroke-width="26" stroke-linecap="round"/>',
            f'<ellipse cx="256" cy="306" rx="108" ry="88" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="316" r="56" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="316" r="24" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="198,164 256,122 314,164 296,232 216,232" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<circle cx="228" cy="182" r="12" fill="{eye}"/><circle cx="284" cy="182" r="12" fill="{eye}"/>',
        ]
    elif dex == 1008:  # Miraidon: sleek futuristic cyber-jet dragon + twin neon-cyan lightning antennae + jet thrusters + digital visor
        s += [
            f'<polygon points="208,144 82,66 136,158 76,188 188,188" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="304,144 430,66 376,158 436,188 324,188" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="148,326 88,376 168,392" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="364,326 424,376 344,392" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="306" rx="88" ry="96" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="306" r="44" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="306" r="22" fill="{c3}"/>',
            f'<polygon points="192,158 256,118 320,158 298,224 214,224" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<rect x="204" y="164" width="104" height="30" rx="12" fill="{S}"/>',
            f'<rect x="218" y="172" width="24" height="14" rx="4" fill="{eye}"/><rect x="270" y="172" width="24" height="14" rx="4" fill="{eye}"/>',
        ]
    elif dex == 968:  # Orthworm: segmented pink-steel earthworm + goofy wide smile + side metal handles
        s += [
            f'<rect x="168" y="136" width="176" height="246" rx="76" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="126" y="216" width="48" height="44" rx="12" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<rect x="338" y="216" width="48" height="44" rx="12" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="222" cy="196" r="14" fill="{c3}"/><circle cx="290" cy="196" r="14" fill="{c3}"/>',
        ]
    elif dex == 969:  # Glimmet: floating crystalline cyan bell-bud + hanging violet mineral tassels + golden eyes
        s += [
            f'<polygon points="212,286 196,406 236,346" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="256,296 256,422 282,346" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="300,286 316,406 276,346" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="256,92 366,246 334,306 178,306 146,246" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="242" r="54" fill="{S}"/>',
            f'<circle cx="234" cy="242" r="13" fill="{c3}"/><circle cx="278" cy="242" r="13" fill="{c3}"/>',
        ]
    elif dex == 970:  # Glimmora: full-bloomed 6-petal toxic crystal lotus star + violet faceted core + glowing golden eyes
        s += [
            f'<polygon points="256,58 296,174 422,146 346,256 422,366 296,338 256,426 216,338 90,366 166,256 90,146 216,174" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="256,178 322,216 322,296 256,334 190,296 190,216" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<circle cx="232" cy="256" r="14" fill="{c3}" stroke="{S}" stroke-width="4"/><circle cx="280" cy="256" r="14" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="232" cy="256" r="5" fill="{eye}"/><circle cx="280" cy="256" r="5" fill="{eye}"/>',
        ]
    elif dex == 971:  # Greavard: shaggy buried snowy ghost pup + slender purple wax candle burning with yellow flame on head!
        s += [
            f'<rect x="240" y="114" width="32" height="84" rx="10" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M256,58 Q284,88 256,118 Q228,88 256,58 Z" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<path d="M126,386 C126,232 184,186 256,186 C328,186 386,232 386,386 L346,404 L302,382 L256,406 L210,382 L166,404 Z" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="316" rx="52" ry="32" fill="{S}"/>',
            f'<path d="M236,326 Q256,358 276,326 Z" fill="{c2}"/>',
            f'<circle cx="218" cy="272" r="12" fill="{c3}"/><circle cx="294" cy="272" r="12" fill="{c3}"/>',
        ]
    elif dex == 972:  # Houndstone: tall skeletal shrouded mastiff + HUGE carved stone gravestone fused upright on forehead!
        s += [
            f'<path d="M204,196 L204,88 C204,58 308,58 308,88 L308,196 Z" fill="{c2}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<path d="M256,98 L256,158 M234,122 L278,122" stroke="{c3}" stroke-width="12" stroke-linecap="round"/>',
            f'<rect x="164" y="346" width="44" height="66" rx="14" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="304" y="346" width="44" height="66" rx="14" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M138,366 C138,236 188,192 256,192 C324,192 374,236 374,366 Z" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M196,296 L316,296 M206,326 L306,326" stroke="{S}" stroke-width="10" stroke-linecap="round"/>',
            f'<circle cx="222" cy="248" r="13" fill="{c3}" stroke="{S}" stroke-width="4"/><circle cx="290" cy="248" r="13" fill="{c3}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 973:  # Flamigo: knotted-neck lawn-ornament pink flamingo!
        s += [
            f'<ellipse cx="276" cy="316" rx="92" ry="68" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M236,264 C186,216 266,186 216,136" fill="none" stroke="{c1}" stroke-width="32" stroke-linecap="round"/>',
            f'<circle cx="216" cy="136" r="44" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="176,136 126,162 182,166" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="206" cy="128" r="10" fill="{eye}"/>',
        ]
    elif dex == 974:  # Cetoddle: adorable chubby baby land-whale + stubby feet + pink cheeks + happy wide grin
        s += [
            f'<rect x="176" y="348" width="44" height="48" rx="16" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="292" y="348" width="44" height="48" rx="16" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="142" cy="296" rx="34" ry="20" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="370" cy="296" rx="34" ry="20" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="272" r="108" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="176" r="18" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="192" cy="264" r="16" fill="{c2}"/><circle cx="320" cy="264" r="16" fill="{c2}"/>',
            f'<circle cx="218" cy="242" r="11" fill="{eye}"/><circle cx="294" cy="242" r="11" fill="{eye}"/>',
            f'<path d="M214,296 Q256,336 298,296 Z" fill="{c2}" stroke="{S}" stroke-width="6"/>',
        ]
    elif dex == 975:  # Cetitan: colossal horned ice-whale titan + giant crimson brow horn + twin cheek horns + armored jaw
        s += [
            f'<polygon points="224,182 256,66 288,182" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="146,232 68,182 126,284" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="366,232 444,182 386,284" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<rect x="148" y="348" width="56" height="62" rx="16" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="308" y="348" width="56" height="62" rx="16" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="284" rx="138" ry="102" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M168,312 L344,312 L316,362 L196,362 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="188,312 204,338 220,312 256,342 292,312 308,338 324,312" fill="#fff" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="204" cy="238" r="13" fill="{eye}"/><circle cx="308" cy="238" r="13" fill="{eye}"/>',
        ]
    elif dex == 976:  # Veluza: sleek razor-blade psychic hake fish + jagged violet fins + translucent fillet rib-cuts + needle jaw
        s += [
            f'<polygon points="348,256 456,168 424,256 456,344" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="204,204 268,128 318,204" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="214,308 268,376 318,308" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="62,256 176,192 368,218 368,294 176,320" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<path d="M224,224 L224,288 M262,222 L262,290 M300,226 L300,286" stroke="{c3}" stroke-width="12" stroke-linecap="round"/>',
            f'<circle cx="156" cy="244" r="14" fill="{eye}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 977:  # Dondozo: colossal round navy catfish + wide white belly + cyan whiskers/crest/fins (Shiny: white body + golden-yellow fins & whiskers!)
        s += [
            f'<polygon points="354,256 454,174 432,256 454,338" fill="{c3}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="184,174 236,104 296,174" fill="{c3}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="236" cy="264" rx="154" ry="104" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M104,296 Q236,368 364,296 A154,104 0 0,1 104,296 Z" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M126,284 Q74,234 64,174 M144,306 Q72,334 68,386" fill="none" stroke="{c3}" stroke-width="16" stroke-linecap="round"/>',
            f'<circle cx="154" cy="226" r="15" fill="{eye}" stroke="#fff" stroke-width="4"/>',
        ]
    elif dex == 978:  # Tatsugiri: adorable curved nigiri-sushi dragon perched atop plump white sushi-rice throat pouch!
        s += [
            f'<polygon points="338,246 432,192 406,262 432,326" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="236" cy="316" rx="108" ry="58" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M108,284 C112,174 294,158 354,252 C324,302 154,306 108,284 Z" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<path d="M174,196 L194,274 M236,188 L254,276 M298,204 L306,274" stroke="{c3}" stroke-width="10" stroke-linecap="round" opacity="0.7"/>',
            f'<circle cx="162" cy="242" r="14" fill="#fff" stroke="{S}" stroke-width="5"/><circle cx="162" cy="242" r="6" fill="{eye}"/>',
        ]
    elif dex == 979:  # Annihilape: spectral rage-ape + billowing silver ghost-flame mane + glowing crimson eyes
        s += [
            f'<path d="M146,196 Q256,48 366,196 Z" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="284" r="112" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="222" cy="256" r="16" fill="{c3}"/><circle cx="290" cy="256" r="16" fill="{c3}"/>',
        ]
    elif dex == 980:  # Clodsire: adorable giant chocolate-eclair mud salamander + round belly + pale spots
        s += [
            f'<ellipse cx="256" cy="306" rx="146" ry="86" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="196" cy="264" r="22" fill="{c2}"/><circle cx="316" cy="264" r="22" fill="{c2}"/>',
            f'<circle cx="216" cy="306" r="12" fill="{eye}"/><circle cx="296" cy="306" r="12" fill="{eye}"/>',
        ]
    elif dex == 981:  # Farigiraf: armored-hood giraffe + tail-head cowl enveloping neck!
        s += [
            f'<ellipse cx="256" cy="326" rx="92" ry="74" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="182" r="76" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="182" r="46" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="234" cy="178" r="10" fill="{eye}"/><circle cx="278" cy="178" r="10" fill="{eye}"/>',
        ]
    elif dex == 982:  # Dudunsparce: multi-segmented chubby yellow land-serpent + tiny white wings + drill tail
        s += [
            f'<circle cx="316" cy="306" r="56" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="216" cy="276" r="78" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="216" cy="226" rx="52" ry="22" fill="{c2}"/>',
            f'<circle cx="188" cy="268" r="11" fill="{eye}"/><circle cx="242" cy="268" r="11" fill="{eye}"/>',
        ]
    elif dex == 983:  # Kingambit: shogun steel overlord + colossal golden crescent-blade helmet + hair-throne
        s += [
            f'<path d="M126,148 Q256,48 386,148 L336,176 Q256,112 176,176 Z" fill="{c3}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="316" rx="108" ry="92" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="196" r="62" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="232" cy="192" r="12" fill="{c3}"/><circle cx="280" cy="192" r="12" fill="{c3}"/>',
        ]
    elif dex == 984:  # Great Tusk / Colmilargo: primal spiked Donphan + huge curved ivory tusks + crimson back crest
        s += [
            f'<polygon points="176,176 256,88 336,176" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="284" r="118" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M168,316 Q96,246 136,162 M344,316 Q416,246 376,162" fill="none" stroke="{eye}" stroke-width="26" stroke-linecap="round"/>',
            f'<circle cx="216" cy="236" r="14" fill="{c3}"/><circle cx="296" cy="236" r="14" fill="{c3}"/>',
        ]
    elif dex == 985:  # Scream Tail / Colagrito: primal fanged Jigglypuff + giant wild flowing pink ponytail + fierce yellow eyes
        s += [
            f'<path d="M256,156 C356,74 446,186 396,368 L316,326 Z" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="236" cy="264" r="106" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="198" cy="242" r="18" fill="{c3}" stroke="{S}" stroke-width="5"/><circle cx="274" cy="242" r="18" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<polygon points="212,296 222,324 232,296" fill="#fff"/><polygon points="242,296 252,324 262,296" fill="#fff"/>',
        ]
    elif dex == 986:  # Brute Bonnet / Furioseta: prehistoric quadrupedal dinosaur-mushroom + jagged Poké-Ball cap
        s += [
            f'<rect x="176" y="256" width="160" height="126" rx="34" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M108,264 C108,112 404,112 404,264 Z" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="226" r="24" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="216" cy="316" r="13" fill="{eye}"/><circle cx="296" cy="316" r="13" fill="{eye}"/>',
        ]
    elif dex == 987:  # Flutter Mane / Melenaleteo: ancient spectral ghost + billowing long magenta-tipped trailing mane
        s += [
            f'<path d="M148,196 C88,284 116,406 206,396 L256,348 L306,396 C396,406 424,284 364,196 Z" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="212" r="78" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="222" cy="204" r="16" fill="{c3}"/><circle cx="290" cy="204" r="16" fill="{c3}"/>',
        ]
    elif dex == 988:  # Slither Wing / Reptalada: fuzzy prehistoric moth-dinosaur standing upright + blazing orange wings
        s += [
            f'<ellipse cx="136" cy="212" rx="88" ry="52" transform="rotate(-32 136 212)" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="376" cy="212" rx="88" ry="52" transform="rotate(32 376 212)" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="296" rx="84" ry="102" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="226" cy="216" r="14" fill="{eye}"/><circle cx="286" cy="216" r="14" fill="{eye}"/>',
        ]
    elif dex == 989:  # Sandy Shocks / Pelarena: bipedal iron-sand Magneton walking on giant horseshoe magnet legs!
        s += [
            f'<path d="M176,276 L146,406 L196,406 M336,276 L366,406 L316,406" fill="none" stroke="{c2}" stroke-width="24" stroke-linecap="round"/>',
            f'<circle cx="256" cy="186" r="74" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="176" cy="264" r="46" fill="{c1}" stroke="{S}" stroke-width="9"/><circle cx="336" cy="264" r="46" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="186" r="22" fill="#fff" stroke="{S}" stroke-width="6"/><circle cx="256" cy="186" r="9" fill="{S}"/>',
        ]
    elif dex == 1005:  # Roaring Moon / Bramaluna: apex primal dragon + colossal crescent-moon crimson wings
        s += [
            f'<path d="M256,236 C126,74 44,176 96,316 C156,264 216,276 256,296 C296,276 356,264 416,316 C468,176 386,74 256,236 Z" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="316" rx="84" ry="78" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="182" r="56" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="232" cy="178" r="12" fill="{c3}"/><circle cx="280" cy="178" r="12" fill="{c3}"/>',
        ]
    elif dex == 1009:  # Walking Wake / Ondulagua: bipedal water velociraptor Suicune + purple flowing mane + horned crest
        s += [
            f'<path d="M216,136 Q256,58 346,112 L316,186 Z" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="212,136 256,74 300,136" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="316" rx="88" ry="86" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="182" r="58" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="232" cy="178" r="12" fill="{eye}"/><circle cx="280" cy="178" r="12" fill="{eye}"/>',
        ]
    elif dex == 1020:  # Gouging Fire / Flamariete: fiery triceratops Entei + blazing sun-frill shield around head
        s += [
            f'<polygon points="256,64 368,142 356,256 156,256 144,142" fill="{c2}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="326" rx="108" ry="74" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="186" r="62" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="228" cy="182" r="13" fill="{c3}"/><circle cx="284" cy="182" r="13" fill="{c3}"/>',
        ]
    elif dex == 1021:  # Raging Bolt / Electrofuria: towering long-necked thunder-sauropod Raikou + storm-cloud crown!
        s += [
            f'<ellipse cx="256" cy="356" rx="106" ry="56" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="232" y="136" width="48" height="196" rx="22" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="196" cy="116" r="38" fill="{c3}" stroke="{S}" stroke-width="8"/><circle cx="316" cy="116" r="38" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="126" r="52" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="236" cy="122" r="11" fill="{eye}"/><circle cx="276" cy="122" r="11" fill="{eye}"/>',
        ]
    elif dex == 990:  # Iron Treads / Ferrodada: metallic robotic wheel-elephant + glowing neon visor track
        s += [
            f'<circle cx="256" cy="264" r="126" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="264" r="88" fill="none" stroke="{c2}" stroke-width="18" stroke-dasharray="28 16"/>',
            f'<rect x="186" y="226" width="140" height="44" rx="16" fill="{S}"/>',
            f'<circle cx="226" cy="248" r="12" fill="{c3}"/><circle cx="286" cy="248" r="12" fill="{c3}"/>',
        ]
    elif dex == 991:  # Iron Bundle / Ferrosaco: cute cybernetic Delibird penguin + glowing aqua ski-jet orb sack
        s += [
            f'<circle cx="366" cy="306" r="56" fill="{c3}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="226" cy="306" rx="84" ry="88" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="226" cy="182" r="58" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="204" cy="176" r="12" fill="{eye}"/><circle cx="248" cy="176" r="12" fill="{eye}"/>',
        ]
    elif dex == 992:  # Iron Hands / Ferropalmas: heavy mecha sumo cyborg + giant detached floating yellow energy palms!
        s += [
            f'<circle cx="96" cy="264" r="52" fill="{c2}" stroke="{S}" stroke-width="9"/><circle cx="416" cy="264" r="52" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="306" rx="112" ry="96" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="196" y="136" width="120" height="96" rx="26" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="228" cy="182" r="12" fill="{c2}"/><circle cx="284" cy="182" r="12" fill="{c2}"/>',
        ]
    elif dex == 993:  # Iron Jugulis / Ferrocuello: 3-headed cybernetic Hydreigon + glowing holographic wings
        s += [
            f'<polygon points="154,236 58,126 96,306 184,284" fill="{c2}" stroke="{S}" stroke-width="9"/><polygon points="358,236 454,126 416,306 328,284" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="146" cy="212" r="42" fill="{c1}" stroke="{S}" stroke-width="9"/><circle cx="366" cy="212" r="42" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="316" rx="88" ry="86" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="168" r="56" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="232" cy="164" r="11" fill="{c3}"/><circle cx="280" cy="164" r="11" fill="{c3}"/>',
        ]
    elif dex == 994:  # Iron Moth / Ferropolilla: robotic solar-panel satellite moth + 6 detached glowing solar hexagons
        s += [
            f'<polygon points="116,136 186,186 156,256 86,206" fill="{c2}" stroke="{S}" stroke-width="8"/><polygon points="396,136 326,186 356,256 426,206" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="108,284 186,276 168,356 88,356" fill="{c2}" stroke="{S}" stroke-width="8"/><polygon points="404,284 326,276 344,356 424,356" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="264" rx="58" ry="96" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="232" cy="204" r="12" fill="{eye}"/><circle cx="280" cy="204" r="12" fill="{eye}"/>',
        ]
    elif dex == 995:  # Iron Thorns / Ferropúas: armored chrome-green Mecha-Tyranitar + glowing yellow shoulder spikes
        s += [
            f'<polygon points="168,216 116,148 196,176" fill="{c3}" stroke="{S}" stroke-width="8"/><polygon points="344,216 396,148 316,176" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="306" rx="112" ry="96" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="196" y="136" width="120" height="106" rx="24" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="206" y="164" width="100" height="32" rx="10" fill="{S}"/>',
            f'<circle cx="228" cy="180" r="11" fill="{eye}"/><circle cx="284" cy="180" r="11" fill="{eye}"/>',
        ]
    elif dex == 1006:  # Iron Valiant / Ferropaladín: sleek dual-blade fairy-fighter android + glowing pink laser glaive
        s += [
            f'<line x1="74" y1="368" x2="438" y2="112" stroke="{c2}" stroke-width="16" stroke-linecap="round"/>',
            f'<polygon points="256,226 168,396 344,396" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="176" r="56" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="236,126 256,64 276,126" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="232" cy="172" r="11" fill="{c3}"/><circle cx="280" cy="172" r="11" fill="{c3}"/>',
        ]
    elif dex == 1010:  # Iron Leaves / Ferroverdor: sleek futuristic emerald mecha-Virizion + sweeping neon-pink holographic leaf-blades
        s += [
            f'<path d="M226,136 Q152,58 106,104 M286,136 Q360,58 406,104" fill="none" stroke="{c2}" stroke-width="20" stroke-linecap="round"/>',
            f'<polygon points="184,232 96,176 134,274" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="328,232 416,176 378,274" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M204,344 L176,418 M308,344 L336,418" stroke="{c1}" stroke-width="22" stroke-linecap="round"/>',
            f'<ellipse cx="256" cy="306" rx="84" ry="66" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="232" y="168" width="48" height="92" rx="20" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="212,136 300,136 286,196 226,196" fill="{c3}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<rect x="220" y="152" width="72" height="22" rx="8" fill="{S}"/>',
            f'<circle cx="238" cy="163" r="8" fill="{eye}"/><circle cx="274" cy="163" r="8" fill="{eye}"/>',
        ]
    elif dex == 1022:  # Iron Boulder / Ferromole: bulky armored mecha-Terrakion bison + MASSIVE curved neon-orange plasma bull-horns!
        s += [
            f'<path d="M188,164 C92,164 66,86 128,68 M324,164 C420,164 446,86 384,68" fill="none" stroke="{c3}" stroke-width="26" stroke-linecap="round"/>',
            f'<rect x="148" y="346" width="54" height="68" rx="14" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="310" y="346" width="54" height="68" rx="14" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="128" y="218" width="256" height="148" rx="44" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="184" y="138" width="144" height="106" rx="26" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="202" y="166" width="108" height="30" rx="10" fill="{S}"/>',
            f'<circle cx="228" cy="181" r="10" fill="{eye}"/><circle cx="284" cy="181" r="10" fill="{eye}"/>',
        ]
    elif dex == 1023:  # Iron Crown / Ferrotesta: regal cobalt-cyan cyber-knight mecha-Cobalion + tall golden laser crown-horns!
        s += [
            f'<polygon points="216,136 168,56 236,118" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="296,136 344,56 276,118" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="236,126 256,66 276,126" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M196,348 L184,422 M316,348 L328,422" stroke="{c1}" stroke-width="24" stroke-linecap="round"/>',
            f'<ellipse cx="256" cy="312" rx="92" ry="72" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="204,242 256,336 308,242" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="204,132 308,132 292,212 220,212" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<rect x="216" y="154" width="80" height="26" rx="8" fill="{S}"/>',
            f'<circle cx="236" cy="167" r="9" fill="{eye}"/><circle cx="276" cy="167" r="9" fill="{eye}"/>',
        ]
    elif dex == 996:  # Frigibax: cute small bipedal baby ice-dino + big rounded snout + yellow belly/hands + stubby dorsal ice fin + short tail
        s += [
            # Short dino tail & stubby triangular dorsal ice fin on back
            f'<polygon points="316,324 416,356 324,382" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="284,218 362,196 318,284" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Sturdy little bipedal dino legs
            f'<rect x="176" y="352" width="46" height="56" rx="16" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="268" y="352" width="46" height="56" rx="16" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            # Compact baby theropod torso + yellow chest plate + tiny yellow-tipped arms
            f'<ellipse cx="246" cy="306" rx="82" ry="74" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="212" cy="316" rx="42" ry="48" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<path d="M188,284 L132,306" stroke="{c1}" stroke-width="24" stroke-linecap="round"/>',
            f'<circle cx="128" cy="308" r="14" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            # Distinct baby dino head with big rounded protruding snout & yellow snout band
            f'<path d="M116,184 C116,136 276,126 286,186 C294,232 246,246 196,242 L126,232 C108,228 106,198 116,184 Z" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<rect x="122" y="198" width="52" height="22" rx="8" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="188" cy="178" r="15" fill="{eye}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="184" cy="176" r="5" fill="#fff"/>',
        ]
    elif dex == 997:  # Arctibax: hunched armored mid-evo ice theropod + icy jaw mask + jagged dorsal ice ridge + claws + thick tail
        s += [
            # Thicker sweeping dino tail & jagged multi-spike icy dorsal ridge along arched back
            f'<polygon points="316,306 452,338 398,386 296,374" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="276,196 368,136 336,216 392,188 338,286" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Muscular bent theropod legs & clawed feet
            f'<polygon points="178,342 156,414 218,414 224,342" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="266,342 256,414 318,414 312,342" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Hunched forward armored theropod torso + clawed forelimbs
            f'<ellipse cx="246" cy="296" rx="92" ry="76" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M188,282 L116,312 L134,332" fill="none" stroke="{c1}" stroke-width="24" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<polygon points="104,312 128,332 114,344" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            # Fierce armored theropod snout with icy jaw-guard & crest
            f'<polygon points="94,186 184,126 286,154 274,234 114,236" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="104,204 206,204 192,244 114,238" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="164,162 204,174 172,188" fill="{eye}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 998:  # Baxcalibur: towering fierce Godzilla-like ice kaiju + COLOSSAL diamond glaive sword jutting steeply from back!
        s += [
            # COLOSSAL crystalline diamond-edged ice greatsword jutting steeply out of its back!
            f'<polygon points="274,234 388,56 436,92 332,296" fill="{c3}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<line x1="304" y1="242" x2="398" y2="86" stroke="#fff" stroke-width="8" stroke-linecap="round" opacity="0.8"/>',
            # Massive muscular Godzilla tail sweeping right-low
            f'<polygon points="312,336 456,368 416,416 292,396" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            # Heavy kaiju pillar legs
            f'<rect x="156" y="346" width="58" height="72" rx="14" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="262" y="346" width="58" height="72" rx="14" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            # Broad towering kaiju torso + armored belly plates
            f'<polygon points="168,214 316,226 326,374 156,374" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="176,262 238,262 232,356 172,356" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            # Muscular forelimb with iconic red/ice wrist-blade gauntlet!
            f'<path d="M174,256 L104,294" stroke="{c1}" stroke-width="28" stroke-linecap="round"/>',
            f'<polygon points="62,286 122,262 114,324" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Fierce armored kaiju head + crested brow + toothed jaws + glowing yellow eye
            f'<polygon points="84,158 176,104 282,136 274,218 106,216" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="164,116 226,84 236,132" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="94,186 186,186 174,218 104,214" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="154,146 196,158 164,172" fill="{eye}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 999:  # Gimmighoul: tiny sneaky silver ghost-imp + curling golden coin-antennae + huge gold coin strapped to back
        s += [
            f'<circle cx="296" cy="276" r="78" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="296" cy="276" r="46" fill="none" stroke="{S}" stroke-width="7"/>',
            f'<path d="M188,164 Q146,84 108,112 M224,164 Q256,84 294,112" fill="none" stroke="{c2}" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M188,342 L176,408 M234,342 L246,408" stroke="{c1}" stroke-width="18" stroke-linecap="round"/>',
            f'<ellipse cx="212" cy="306" rx="44" ry="56" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="212" cy="204" r="52" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="176" y="246" width="72" height="18" rx="8" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="192" cy="198" r="10" fill="{eye}"/><circle cx="232" cy="198" r="10" fill="{eye}"/>',
        ]
    elif dex == 1000:  # Gholdengo: radical golden coin surfer + stacked coin stripes + red treasure belt + golden surfboard!
        s += [
            f'<ellipse cx="256" cy="402" rx="164" ry="28" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M214,336 L192,394 M298,336 L320,394" stroke="{c1}" stroke-width="24" stroke-linecap="round"/>',
            f'<path d="M184,256 L108,292 M328,256 L404,224" stroke="{c1}" stroke-width="24" stroke-linecap="round"/>',
            f'<polygon points="204,132 164,74 226,112 256,64 286,112 348,74 308,132" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<rect x="192" y="218" width="128" height="128" rx="28" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M202,256 L310,256 M202,286 L310,286" stroke="{S}" stroke-width="6" opacity="0.55"/>',
            f'<rect x="184" y="308" width="144" height="36" rx="12" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="326" r="14" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="256" cy="172" r="56" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="232" cy="168" r="11" fill="{eye}"/><circle cx="280" cy="168" r="11" fill="{eye}"/>',
            f'<path d="M232,196 Q256,214 280,196" fill="none" stroke="{S}" stroke-width="7" stroke-linecap="round"/>',
        ]
    elif dex == 1001:  # Wo-Chien: mossy wooden-tablet snail + curling leafy vine shell + twin leaf antennae
        s += [
            f'<path d="M212,186 Q182,102 152,126 M262,182 Q278,96 312,118" fill="none" stroke="{c1}" stroke-width="16" stroke-linecap="round"/>',
            f'<circle cx="308" cy="276" r="102" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M242,226 L374,226 M236,276 L380,276 M248,326 L368,326" stroke="{c3}" stroke-width="10" stroke-linecap="round"/>',
            f'<path d="M108,356 C108,266 248,256 328,346 L356,386 L126,386 Z" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<circle cx="176" cy="276" r="14" fill="{c3}" stroke="{S}" stroke-width="4"/><circle cx="222" cy="276" r="14" fill="{c3}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 1002:  # Chien-Pao: sleek snow-leopard sabertooth + twin broken-sword ice fangs + long frosty tail
        s += [
            f'<path d="M316,326 C416,336 446,216 376,186" fill="none" stroke="{c1}" stroke-width="28" stroke-linecap="round"/>',
            f'<ellipse cx="256" cy="316" rx="108" ry="66" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="212" cy="196" r="68" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="154,158 134,92 192,142" fill="{c1}" stroke="{S}" stroke-width="8"/><polygon points="270,158 290,92 232,142" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            # Iconic colossal twin broken-sword ice saber fangs
            f'<polygon points="168,236 146,356 196,246" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="256,236 278,356 228,246" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="186" cy="192" r="12" fill="{eye}"/><circle cx="238" cy="192" r="12" fill="{eye}"/>',
        ]
    elif dex == 1003:  # Ting-Lu: towering stone-deer vessel beast + giant ancient bronze cauldron crowned on antlers
        s += [
            f'<path d="M156,112 L356,112 L332,206 L180,206 Z" fill="{c2}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<rect x="142" y="96" width="228" height="28" rx="10" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="316" rx="126" ry="86" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="242" r="64" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="224" cy="236" r="14" fill="{c3}"/><circle cx="288" cy="236" r="14" fill="{c3}"/>',
        ]
    elif dex == 1004:  # Chi-Yu: blazing goldfish spirit + swirling flame tail fins + oversized glowing magatama bead eyes
        s += [
            f'<path d="M296,256 C386,126 456,166 436,256 C456,346 386,386 296,256 Z" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M316,256 C376,186 416,206 396,256 C416,306 376,326 316,256 Z" fill="{c3}"/>',
            f'<ellipse cx="212" cy="256" rx="106" ry="82" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="166" cy="232" r="28" fill="{c3}" stroke="{S}" stroke-width="7"/><circle cx="242" cy="232" r="28" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="166" cy="232" r="11" fill="{eye}"/><circle cx="242" cy="232" r="11" fill="{eye}"/>',
        ]
    elif dex == 1011:  # Dipplin: glossy syrupy candied red apple + golden syrup glaze + single green wyrm head & tail peeking from top
        s += [
            f'<path d="M214,196 Q196,126 164,126 M298,196 Q326,146 346,158" fill="none" stroke="{c3}" stroke-width="22" stroke-linecap="round"/>',
            f'<circle cx="164" cy="126" r="32" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="154" cy="122" r="8" fill="{eye}"/>',
            f'<circle cx="256" cy="296" r="108" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M158,266 C168,186 344,186 354,266 C334,296 304,256 276,296 C248,256 218,306 192,266 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
        ]
    elif dex == 1019:  # Hydrapple: colossal FIVE-HEADED candied-apple HYDRA bursting from a syrupy apple cauldron!
        s += [
            # Five curving hydra necks + distinct dragon heads fanning into a grand crown!
            f'<path d="M188,246 Q112,202 88,156 M218,224 Q174,142 154,108 M256,216 L256,88 M294,224 Q338,142 358,108 M324,246 Q400,202 424,156" fill="none" stroke="{c1}" stroke-width="26" stroke-linecap="round"/>',
            f'<circle cx="88" cy="156" r="28" fill="{c3}" stroke="{S}" stroke-width="8"/><circle cx="424" cy="156" r="28" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="154" cy="108" r="30" fill="{c3}" stroke="{S}" stroke-width="8"/><circle cx="358" cy="108" r="30" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="88" r="38" fill="{c3}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="242" cy="84" r="8" fill="{eye}"/><circle cx="270" cy="84" r="8" fill="{eye}"/>',
            # Glossy syrupy apple cauldron base
            f'<ellipse cx="256" cy="316" rx="126" ry="92" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M142,292 Q196,346 256,292 Q316,346 370,292" fill="none" stroke="{c2}" stroke-width="20" stroke-linecap="round"/>',
        ]
    elif dex == 1012:  # Poltchageist: cute cylindrical white-and-gold lacquer matcha tea-caddy + lifted lid + swirling green ghost face!
        s += [
            f'<path d="M196,126 L316,96 L326,126 L206,156 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<rect x="174" y="216" width="164" height="176" rx="24" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M184,264 L328,264 M184,336 L328,336" stroke="{c3}" stroke-width="12" stroke-linecap="round"/>',
            f'<circle cx="256" cy="186" r="64" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="232" cy="182" r="11" fill="{eye}"/><circle cx="280" cy="182" r="11" fill="{eye}"/>',
            f'<path d="M238,208 Q256,222 274,208" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
        ]
    elif dex == 1013:  # Sinistcha: wide ceremonial matcha chawan tea bowl with gold kintsugi cracks + frothy swirling tea-whisk spirit!
        s += [
            f'<path d="M214,174 Q256,64 316,126 Q286,162 296,196" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="212" rx="116" ry="58" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M116,224 L396,224 C392,354 336,396 256,396 C176,396 120,354 116,224 Z" fill="{c2}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<path d="M174,234 L208,296 L186,356 M326,234 L298,312 L322,364" fill="none" stroke="{c3}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<circle cx="224" cy="202" r="13" fill="{eye}"/><circle cx="288" cy="202" r="13" fill="{eye}"/>',
        ]
    elif dex == 1014:  # Okidogi: burly muscular mastiff-bulldog brawler + massive purple toxic neck chain + green hair-crest
        s += [
            # Huge broad muscular shoulders & fists
            f'<circle cx="126" cy="276" r="56" fill="{c1}" stroke="{S}" stroke-width="10"/><circle cx="386" cy="276" r="56" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="316" rx="112" ry="92" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            # Iconic heavy purple toxic chain draped across massive chest
            f'<path d="M148,256 Q256,336 364,256" fill="none" stroke="{c2}" stroke-width="28" stroke-linecap="round"/>',
            f'<path d="M148,256 Q256,336 364,256" fill="none" stroke="{S}" stroke-width="8" stroke-dasharray="18 14"/>',
            # Wide bulldog head + pointed ears + lime-green brow crest
            f'<polygon points="184,158 156,96 226,136" fill="{c1}" stroke="{S}" stroke-width="8"/><polygon points="328,158 356,96 286,136" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="182" y="138" width="148" height="106" rx="36" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="212,138 256,98 300,138" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="224" cy="182" r="13" fill="{eye}"/><circle cx="288" cy="182" r="13" fill="{eye}"/>',
            f'<polygon points="222,226 232,208 242,226" fill="#fff"/><polygon points="270,226 280,208 290,226" fill="#fff"/>',
        ]
    elif dex == 1015:  # Munkidori: slender psychic monkey + iconic purple toxic chain headband + big round ears + curly tail
        s += [
            f'<path d="M306,356 C396,366 426,266 366,246 C336,236 336,276 366,276" fill="none" stroke="{c1}" stroke-width="20" stroke-linecap="round"/>',
            f'<circle cx="158" cy="186" r="38" fill="{c1}" stroke="{S}" stroke-width="9"/><circle cx="158" cy="186" r="18" fill="{c3}"/>',
            f'<circle cx="354" cy="186" r="38" fill="{c1}" stroke="{S}" stroke-width="9"/><circle cx="354" cy="186" r="18" fill="{c3}"/>',
            # Slim agile monkey torso
            f'<ellipse cx="256" cy="326" rx="64" ry="78" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="326" rx="38" ry="52" fill="{c3}"/>',
            # Monkey head + signature purple toxic chain wrapped around forehead as a psychic headband!
            f'<circle cx="256" cy="196" r="72" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="216" rx="52" ry="38" fill="#cbd5e1"/>',
            f'<rect x="176" y="138" width="160" height="32" rx="14" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="228" cy="202" r="13" fill="{eye}"/><circle cx="284" cy="202" r="13" fill="{eye}"/>',
        ]
    elif dex == 1016:  # Fezandipiti: elegant dark-plumage pheasant + outstretched pink-edged wings + toxic chain sash + sharp beak
        s += [
            # Long trailing ornate pheasant tail feathers
            f'<path d="M226,356 L176,436 L256,412 L336,436 L286,356 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Sweeping outstretched elegant wings
            f'<polygon points="184,256 54,146 92,316 196,296" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="328,256 458,146 420,316 316,296" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="148,246 78,186 112,286" fill="{c3}"/><polygon points="364,246 434,186 400,286" fill="{c3}"/>',
            # Sleek bird torso + diagonal purple toxic chain sash
            f'<ellipse cx="256" cy="306" rx="68" ry="82" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M204,246 L308,346" stroke="{c2}" stroke-width="22" stroke-linecap="round"/>',
            # Crested pheasant head + bright pink feather crown + golden beak
            f'<polygon points="222,136 256,64 290,136" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="172" r="52" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="238,182 256,222 274,182" fill="{eye}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<circle cx="234" cy="166" r="10" fill="{eye}"/><circle cx="278" cy="166" r="10" fill="{eye}"/>',
        ]
    elif dex == 1017:  # Ogerpon: beloved teal-masked ogre sprite + horned oni festival mask + leafy cloak
        s += [
            f'<polygon points="256,216 146,396 366,396" fill="{c2}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="168,148 256,74 344,148 326,242 186,242" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<circle cx="224" cy="186" r="16" fill="{c3}" stroke="{S}" stroke-width="5"/><circle cx="288" cy="186" r="16" fill="{c3}" stroke="{S}" stroke-width="5"/>',
        ]
    elif dex == 1018:  # Archaludon: suspension-bridge steel dragon + arched blue bridge span
        s += [
            f'<path d="M108,356 C108,126 404,126 404,356" fill="none" stroke="{c1}" stroke-width="48" stroke-linecap="round"/>',
            f'<rect x="196" y="136" width="120" height="68" rx="18" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="232" cy="172" r="12" fill="{c3}"/><circle cx="280" cy="172" r="12" fill="{c3}"/>',
        ]
    elif dex == 1024:  # Terapagos: glittering crystalline tera turtle + hexagonal prism shell + starry eyes
        s += [
            f'<polygon points="256,112 376,182 376,336 256,406 136,336 136,182" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="256,162 326,204 326,312 256,356 186,312 186,204" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="226" cy="252" r="14" fill="{c3}"/><circle cx="286" cy="252" r="14" fill="{c3}"/>',
        ]
    elif dex == 1025:  # Pecharunt: mischievous peach-shell mythical + purple sphere core inside split pink peach halves
        s += [
            f'<path d="M168,264 C96,176 146,116 216,176 Z" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M344,264 C416,176 366,116 296,176 Z" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="264" r="92" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="224" cy="252" r="14" fill="{eye}"/><circle cx="288" cy="252" r="14" fill="{eye}"/>',
        ]

    return [x for x in s if x]
