"""Bespoke stylized-geometric SVG creature specs for Alola #722-#766 + Hisui Decidueye, Oricorio 4 styles, Lycanroc 3 forms."""
from __future__ import annotations
from typing import Dict, List

SPECIES_BATCH_722_766: Dict[int, dict] = {
    722: {"n": "Rowlet",       "np": ("#33281c","#d4a359","#f8fafc","#22c55e","#1e293b"), "sp": ("#163834","#2dd4bf","#f8fafc","#22c55e","#1e293b"), "sc": 0.90},
    723: {"n": "Dartrix",      "np": ("#243820","#f8fafc","#22c55e","#a8794b","#1e293b"), "sp": ("#163834","#e2e8f0","#14b8a6","#dc2626","#1e293b"), "sc": 0.95},
    724: {"n": "Decidueye",    "np": ("#1c3822","#22c55e","#f8fafc","#f97316","#dc2626"), "sp": ("#163834","#14b8a6","#1e293b","#dc2626","#facc15"), "sc": 1.00},
    725: {"n": "Litten",       "np": ("#241c24","#1e293b","#ef4444","#facc15","#f8fafc"), "sp": ("#382024","#f8fafc","#ef4444","#facc15","#1e293b"), "sc": 0.90},
    726: {"n": "Torracat",     "np": ("#3d1c1c","#dc2626","#1e293b","#facc15","#f8fafc"), "sp": ("#3d2024","#f8fafc","#dc2626","#facc15","#1e293b"), "sc": 0.95},
    727: {"n": "Incineroar",   "np": ("#3d1a1c","#dc2626","#1e293b","#f97316","#22c55e"), "sp": ("#3d1e22","#f8fafc","#dc2626","#f97316","#22c55e"), "sc": 1.00},
    728: {"n": "Popplio",      "np": ("#162c45","#3b82f6","#7dd3fc","#f472b6","#1e293b"), "sp": ("#182645","#2563eb","#bae6fd","#f472b6","#1e293b"), "sc": 0.90},
    729: {"n": "Brionne",      "np": ("#162f45","#38bdf8","#f8fafc","#f472b6","#1e293b"), "sp": ("#242445","#6366f1","#f8fafc","#f472b6","#1e293b"), "sc": 0.95},
    730: {"n": "Primarina",    "np": ("#162d45","#f8fafc","#38bdf8","#f472b6","#facc15"), "sp": ("#292045","#f8fafc","#facc15","#f472b6","#a855f7"), "sc": 1.00},
    731: {"n": "Pikipek",      "np": ("#242228","#1e293b","#dc2626","#f8fafc","#38bdf8"), "sp": ("#301e2e","#334155","#ec4899","#f8fafc","#38bdf8"), "sc": 0.90},
    732: {"n": "Trumbeak",     "np": ("#242228","#1e293b","#f97316","#dc2626","#f8fafc"), "sp": ("#301e2e","#334155","#ec4899","#f97316","#f8fafc"), "sc": 0.95},
    733: {"n": "Toucannon",    "np": ("#262024","#1e293b","#f97316","#dc2626","#facc15"), "sp": ("#2c1c36","#1e293b","#ec4899","#a855f7","#38bdf8"), "sc": 1.00},
    734: {"n": "Yungoos",      "np": ("#36281c","#b4733c","#facc15","#fef3c7","#1e293b"), "sp": ("#382032","#b4733c","#ec4899","#fef3c7","#1e293b"), "sc": 0.91},
    735: {"n": "Gumshoos",     "np": ("#36281c","#b4733c","#facc15","#fef3c7","#1e293b"), "sp": ("#382032","#b4733c","#ec4899","#fef3c7","#1e293b"), "sc": 0.98},
    736: {"n": "Grubbin",      "np": ("#36281c","#f8fafc","#f97316","#facc15","#1e293b"), "sp": ("#3d1c22","#f8fafc","#dc2626","#facc15","#1e293b"), "sc": 0.90},
    737: {"n": "Charjabug",    "np": ("#1f381c","#4ade80","#22c55e","#facc15","#38bdf8"), "sp": ("#3d1c1c","#dc2626","#ef4444","#facc15","#38bdf8"), "sc": 0.94},
    738: {"n": "Vikavolt",     "np": ("#182a45","#1e3a8a","#facc15","#38bdf8","#ef4444"), "sp": ("#262b38","#cbd5e1","#22c55e","#38bdf8","#ef4444"), "sc": 1.00},
    739: {"n": "Crabrawler",   "np": ("#2b1e40","#7e22ce","#38bdf8","#facc15","#1e293b"), "sp": ("#3d1c22","#dc2626","#38bdf8","#facc15","#1e293b"), "sc": 0.92},
    740: {"n": "Crabominable", "np": ("#222c42","#f8fafc","#bae6fd","#a855f7","#1e293b"), "sp": ("#3d2028","#f8fafc","#fda4af","#dc2626","#1e293b"), "sc": 1.00},
    741: {"n": "Oricorio",     "np": ("#3d1c1c","#dc2626","#1e293b","#f8fafc","#facc15"), "sp": ("#221c24","#1e293b","#dc2626","#f8fafc","#facc15"), "sc": 0.96},
    742: {"n": "Cutiefly",     "np": ("#3a3114","#fef08a","#facc15","#9a5b32","#1e293b"), "sp": ("#3d2434","#f9a8d4","#f472b6","#9a5b32","#1e293b"), "sc": 0.89},
    743: {"n": "Ribombee",     "np": ("#3a3014","#facc15","#9a5b32","#fef9c3","#1e293b"), "sp": ("#3d2232","#f472b6","#dc2626","#fce7f3","#1e293b"), "sc": 0.94},
    744: {"n": "Rockruff",     "np": ("#36281c","#c48a54","#fef3c7","#78350f","#38bdf8"), "sp": ("#162c45","#38bdf8","#f8fafc","#1e3a8a","#22c55e"), "sc": 0.91},
    745: {"n": "Lycanroc",     "np": ("#36281c","#c48a54","#f8fafc","#78350f","#38bdf8"), "sp": ("#162a45","#3b82f6","#f8fafc","#1e3a8a","#22c55e"), "sc": 0.99},
    746: {"n": "Wishiwashi",   "np": ("#162d45","#f8fafc","#38bdf8","#1e3a8a","#38bdf8"), "sp": ("#183242","#f8fafc","#facc15","#0284c7","#facc15"), "sc": 0.91},
    747: {"n": "Mareanie",     "np": ("#1a2d45","#38bdf8","#a855f7","#facc15","#1e293b"), "sp": ("#3d202e","#f43f5e","#f472b6","#facc15","#1e293b"), "sc": 0.92},
    748: {"n": "Toxapex",      "np": ("#182845","#38bdf8","#a855f7","#ec4899","#facc15"), "sp": ("#3d1e2e","#f43f5e","#f472b6","#facc15","#1e293b"), "sc": 1.00},
    749: {"n": "Mudbray",      "np": ("#33251a","#9a5b32","#573b22","#78350f","#1e293b"), "sp": ("#3a2c18","#d4a359","#9a5b32","#78350f","#1e293b"), "sc": 0.92},
    750: {"n": "Mudsdale",     "np": ("#36241a","#9a5b32","#dc2626","#573b22","#1e293b"), "sp": ("#3a2c16","#ca8a3e","#ea580c","#78350f","#1e293b"), "sc": 1.00},
    751: {"n": "Dewpider",     "np": ("#163242","#7dd3fc","#22c55e","#1e3a8a","#facc15"), "sp": ("#2b1e40","#a855f7","#22c55e","#ef4444","#facc15"), "sc": 0.91},
    752: {"n": "Araquanid",    "np": ("#163042","#7dd3fc","#22c55e","#1e293b","#facc15"), "sp": ("#2b1c40","#a855f7","#ef4444","#1e293b","#facc15"), "sc": 1.00},
    753: {"n": "Fomantis",     "np": ("#3d2432","#f9a8d4","#22c55e","#4ade80","#1e293b"), "sp": ("#24381c","#86efac","#84cc16","#22c55e","#1e293b"), "sc": 0.91},
    754: {"n": "Lurantis",     "np": ("#3d2232","#f472b6","#f8fafc","#22c55e","#ec4899"), "sp": ("#24381c","#a3e635","#fef08a","#22c55e","#facc15"), "sc": 0.99},
    755: {"n": "Morelull",     "np": ("#35223d","#f472b6","#f8fafc","#c084fc","#1e293b"), "sp": ("#3d2418","#ea580c","#fef3c7","#facc15","#1e293b"), "sc": 0.90},
    756: {"n": "Shiinotic",    "np": ("#33203d","#f472b6","#f8fafc","#facc15","#1e293b"), "sp": ("#3d2418","#ea580c","#fef3c7","#facc15","#1e293b"), "sc": 0.97},
    757: {"n": "Salandit",     "np": ("#24202c","#334155","#f97316","#ef4444","#facc15"), "sp": ("#262834","#f8fafc","#ef4444","#f97316","#facc15"), "sc": 0.91},
    758: {"n": "Salazzle",     "np": ("#241e2e","#1e293b","#ec4899","#a855f7","#facc15"), "sp": ("#2a2834","#f8fafc","#ec4899","#a855f7","#facc15"), "sc": 0.99},
    759: {"n": "Stufful",      "np": ("#3d2232","#f472b6","#f8fafc","#1e293b","#1e293b"), "sp": ("#3a3014","#facc15","#f8fafc","#1e293b","#1e293b"), "sc": 0.91},
    760: {"n": "Bewear",       "np": ("#3d2032","#f472b6","#1e293b","#f8fafc","#1e293b"), "sp": ("#3a2e14","#facc15","#1e293b","#f8fafc","#1e293b"), "sc": 1.00},
    761: {"n": "Bounsweet",    "np": ("#3d2032","#ec4899","#22c55e","#f8fafc","#facc15"), "sp": ("#2e1e40","#a855f7","#4ade80","#f8fafc","#facc15"), "sc": 0.89},
    762: {"n": "Steenee",      "np": ("#3d2232","#f8fafc","#ec4899","#22c55e","#facc15"), "sp": ("#2e1e40","#f8fafc","#a855f7","#4ade80","#facc15"), "sc": 0.95},
    763: {"n": "Tsareena",     "np": ("#3d2032","#22c55e","#ec4899","#f8fafc","#facc15"), "sp": ("#2e1c40","#a855f7","#ec4899","#f8fafc","#facc15"), "sc": 1.00},
    764: {"n": "Comfey",       "np": ("#1f3822","#22c55e","#f472b6","#facc15","#1e293b"), "sp": ("#162e45","#38bdf8","#f472b6","#facc15","#1e293b"), "sc": 0.94},
    765: {"n": "Oranguru",     "np": ("#262436","#f8fafc","#a855f7","#22c55e","#facc15"), "sp": ("#382038","#f8fafc","#ec4899","#22c55e","#facc15"), "sc": 0.99},
    766: {"n": "Passimian",    "np": ("#24282c","#f8fafc","#1e293b","#22c55e","#f97316"), "sp": ("#182c42","#f8fafc","#2563eb","#22c55e","#f97316"), "sc": 0.99},
}

REGIONAL_OVERRIDES_722_766: Dict[str, dict] = {
    "f-724-hisui":        {"np": ("#3d2018","#dc2626","#facc15","#1e293b","#f8fafc"), "sp": ("#1c3824","#22c55e","#facc15","#1e293b","#f8fafc")},
    "f-741-apasionado":   {"np": ("#3d1c1c","#dc2626","#1e293b","#f8fafc","#facc15"), "sp": ("#221c24","#1e293b","#dc2626","#f8fafc","#facc15")},
    "f-741-animado":      {"np": ("#3a3114","#facc15","#fef08a","#f8fafc","#1e293b"), "sp": ("#3d2416","#f97316","#fde047","#f8fafc","#1e293b")},
    "f-741-placido":      {"np": ("#3d2432","#f472b6","#fbcfe8","#f8fafc","#1e293b"), "sp": ("#282834","#f8fafc","#f472b6","#fbcfe8","#1e293b")},
    "f-741-refinado":     {"np": ("#2b1e40","#7e22ce","#38bdf8","#c084fc","#facc15"), "sp": ("#221c38","#1e293b","#a855f7","#38bdf8","#facc15")},
    "f-744-crepuscular":  {"np": ("#38261a","#c48a54","#fef3c7","#22c55e","#22c55e"), "sp": ("#162c45","#38bdf8","#f8fafc","#22c55e","#22c55e")},
    "f-745-diurno":       {"np": ("#36281c","#c48a54","#f8fafc","#78350f","#38bdf8"), "sp": ("#162a45","#3b82f6","#f8fafc","#1e3a8a","#22c55e")},
    "f-745-nocturno":     {"np": ("#3d1a1c","#dc2626","#f8fafc","#1e293b","#ef4444"), "sp": ("#162845","#2563eb","#f8fafc","#1e293b","#38bdf8")},
    "f-745-crepuscular":  {"np": ("#3d2216","#f97316","#f8fafc","#22c55e","#22c55e"), "sp": ("#162a45","#2563eb","#f8fafc","#22c55e","#22c55e")},
}


def build_body_722_766(dex: int, c1: str, c2: str, c3: str, eye: str) -> List[str]:
    S = "#0f172a"
    s: List[str] = []

    if dex == 722:  # Rowlet: plump round orb owl + figure-8 white facial disc + green twin-leaf bow tie
        s += [
            f'<ellipse cx="146" cy="284" rx="34" ry="58" transform="rotate(14 146 284)" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="366" cy="284" rx="34" ry="58" transform="rotate(-14 366 284)" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="264" r="112" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="312" rx="82" ry="62" fill="{c2}"/>',
            f'<circle cx="216" cy="218" r="46" fill="{c2}" stroke="{S}" stroke-width="6"/><circle cx="296" cy="218" r="46" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="256" cy="218" rx="34" ry="30" fill="{c2}"/>',
            f'<polygon points="242,226 270,226 256,256" fill="#f97316" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="204,284 256,304 204,328" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="308,284 256,304 308,328" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="304" r="12" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="216" cy="216" r="14" fill="{eye}"/><circle cx="212" cy="211" r="5" fill="#fff"/>',
            f'<circle cx="296" cy="216" r="14" fill="{eye}"/><circle cx="292" cy="211" r="5" fill="#fff"/>',
            f'<path d="M216,374 L204,404 M228,376 L228,406 M284,376 L284,406 M296,374 L308,404" stroke="#f97316" stroke-width="10" stroke-linecap="round"/>',
        ]
    elif dex == 723:  # Dartrix: dapper slender owl + sweeping green fringe crest + folded cape wings + dart bow
        s += [
            f'<polygon points="256,222 132,336 186,368 256,312 326,368 380,336" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="308" rx="68" ry="86" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="186" rx="64" ry="60" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M188,162 Q246,72 346,136 Q296,192 222,196 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="242,202 270,202 256,228" fill="#f97316" stroke="{S}" stroke-width="6"/>',
            f'<polygon points="212,248 256,268 300,248 286,286 256,274 226,286" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M206,184 L236,194" stroke="{S}" stroke-width="7" stroke-linecap="round"/>',
            f'<circle cx="222" cy="196" r="10" fill="{eye}"/><circle cx="292" cy="194" r="10" fill="{eye}"/>',
            f'<path d="M226,392 L222,420 M286,392 L290,420" stroke="{c3}" stroke-width="12" stroke-linecap="round"/>',
        ]
    elif dex == 724:  # Decidueye: tall hooded archer owl + pointed cowl + wide cape wings + orange drawstrings
        s += [
            f'<polygon points="204,218 62,194 94,358 192,344" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="308,218 450,194 418,358 320,344" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="256,212 184,386 328,386" fill="{c2}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<path d="M184,216 C184,104 256,66 256,66 C256,66 328,104 328,216 L296,246 L216,246 Z" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="178" rx="48" ry="38" fill="{S}"/>',
            f'<polygon points="244,186 268,186 256,212" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M234,236 Q226,306 238,348 M278,236 Q286,306 274,348" fill="none" stroke="{c3}" stroke-width="9" stroke-linecap="round"/>',
            f'<polygon points="222,346 238,332 250,352 234,364" fill="{c1}" stroke="{S}" stroke-width="5"/>',
            f'<polygon points="290,346 274,332 262,352 278,364" fill="{c1}" stroke="{S}" stroke-width="5"/>',
            f'<polygon points="218,168 246,178 224,186" fill="{eye}"/><polygon points="294,168 266,178 288,186" fill="{eye}"/>',
            f'<path d="M226,386 L220,422 M286,386 L292,422" stroke="{c3}" stroke-width="12" stroke-linecap="round"/>',
        ]
    elif dex == 725:  # Litten: compact sitting kitten + spiky cheek fur + red forehead bars + curved flame-tip tail
        s += [
            f'<path d="M326,356 C418,346 436,246 392,196" fill="none" stroke="{c1}" stroke-width="22" stroke-linecap="round"/>',
            f'<polygon points="392,196 368,162 418,158 408,204" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="186,162 162,92 228,136" fill="{c1}" stroke="{S}" stroke-width="9"/><polygon points="326,162 350,92 284,136" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="322" rx="78" ry="68" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="206" y="348" width="28" height="62" rx="12" fill="{c1}" stroke="{S}" stroke-width="8"/><rect x="278" y="348" width="28" height="62" rx="12" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="206" y="374" width="28" height="12" fill="{c2}"/><rect x="278" y="374" width="28" height="12" fill="{c2}"/>',
            f'<circle cx="256" cy="204" r="68" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M188,204 L152,196 L186,222 L158,236 L194,238" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<path d="M324,204 L360,196 L326,222 L354,236 L318,238" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<path d="M214,244 Q256,276 298,244 L286,266 Q256,282 226,266 Z" fill="{c2}"/>',
            f'<line x1="234" y1="158" x2="278" y2="158" stroke="{c2}" stroke-width="8" stroke-linecap="round"/>',
            f'<line x1="242" y1="176" x2="270" y2="176" stroke="{c2}" stroke-width="8" stroke-linecap="round"/>',
            f'<circle cx="226" cy="208" r="16" fill="{c3}" stroke="{S}" stroke-width="5"/><circle cx="226" cy="208" r="7" fill="{S}"/>',
            f'<circle cx="286" cy="208" r="16" fill="{c3}" stroke="{S}" stroke-width="5"/><circle cx="286" cy="208" r="7" fill="{S}"/>',
        ]
    elif dex == 726:  # Torracat: crouched predatory feline + glowing golden neck flame-bell + dark tiger stripes
        s += [
            f'<path d="M342,316 C428,306 436,216 382,172" fill="none" stroke="{c1}" stroke-width="24" stroke-linecap="round"/>',
            f'<polygon points="382,172 356,142 406,138 396,184" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="268" cy="316" rx="108" ry="64" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M226,264 L244,306 M276,258 L286,306 M324,268 L314,308" stroke="{c2}" stroke-width="14" stroke-linecap="round"/>',
            f'<rect x="176" y="346" width="34" height="68" rx="14" fill="{c1}" stroke="{S}" stroke-width="9"/><rect x="306" y="346" width="34" height="68" rx="14" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="154,154 134,82 198,132" fill="{c1}" stroke="{S}" stroke-width="9"/><polygon points="274,154 294,82 230,132" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="214" cy="192" r="64" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="214" cy="264" r="26" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="214" cy="264" r="10" fill="{c1}"/>',
            f'<polygon points="180,182 206,194 184,204" fill="{c3}" stroke="{S}" stroke-width="4"/><polygon points="248,182 222,194 244,204" fill="{c3}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 727:  # Incineroar: broad-shouldered wrestling tiger + raised fists + blazing flame championship belt
        s += [
            f'<polygon points="164,226 76,176 96,268 176,274" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="348,226 436,176 416,268 336,274" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<circle cx="88" cy="186" r="34" fill="{c2}" stroke="{S}" stroke-width="9"/><circle cx="424" cy="186" r="34" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="164,218 348,218 318,374 194,374" fill="{c2}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="196,218 316,218 296,312 216,312" fill="{c1}"/>',
            f'<path d="M174,316 L196,292 L222,316 L256,284 L290,316 L316,292 L338,316 L328,354 L184,354 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="332" r="18" fill="#facc15" stroke="{S}" stroke-width="6"/>',
            f'<polygon points="194,144 174,76 232,126" fill="{c1}" stroke="{S}" stroke-width="8"/><polygon points="318,144 338,76 280,126" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="166" r="58" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M196,176 L152,166 L196,196 M316,176 L360,166 L316,196" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="222,158 248,170 226,178" fill="{eye}"/><polygon points="290,158 264,170 286,178" fill="{eye}"/>',
            f'<rect x="204" y="372" width="38" height="48" rx="14" fill="{c2}" stroke="{S}" stroke-width="8"/><rect x="270" y="372" width="38" height="48" rx="14" fill="{c2}" stroke="{S}" stroke-width="8"/>',
        ]
    elif dex == 728:  # Popplio: playful sea lion + clown pink nose balancing bubble + ruffled light-blue collar + curved tail
        s += [
            f'<circle cx="256" cy="96" r="34" fill="#e0f2fe" stroke="{c2}" stroke-width="7" opacity="0.9"/>',
            f'<path d="M312,354 C394,356 426,312 406,274 L366,308" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="242" cy="322" rx="76" ry="74" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M156,256 Q192,232 222,256 Q256,232 290,256 Q320,232 346,256 L326,284 Q256,296 176,284 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="182" cy="186" rx="22" ry="44" transform="rotate(24 182 186)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="320" cy="186" rx="22" ry="44" transform="rotate(-24 320 186)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="252" cy="188" r="62" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="252" cy="212" rx="34" ry="22" fill="#f8fafc"/>',
            f'<circle cx="252" cy="196" r="16" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="222" cy="176" r="12" fill="{eye}"/><circle cx="282" cy="176" r="12" fill="{eye}"/>',
            f'<ellipse cx="174" cy="368" rx="44" ry="20" transform="rotate(-18 174 368)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
        ]
    elif dex == 729:  # Brionne: pop-star dancer sea lion + two-tier flared ballet tutu skirt + twin ribbon ear-tails
        s += [
            f'<path d="M204,158 Q126,142 106,204 Q146,226 196,192" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M308,158 Q386,142 406,204 Q366,226 316,192" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="152" cy="176" r="16" fill="{c3}" stroke="{S}" stroke-width="5"/><circle cx="360" cy="176" r="16" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<polygon points="256,282 132,396 380,396" fill="{c2}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="256,238 156,332 356,332" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="242" rx="68" ry="24" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="176" r="56" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="192" r="13" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="230" cy="172" r="11" fill="{eye}"/><circle cx="282" cy="172" r="11" fill="{eye}"/>',
        ]
    elif dex == 730:  # Primarina: regal mermaid siren + flowing blue pearl hair + pink crown + sweeping mermaid tail
        s += [
            f'<path d="M226,126 C116,116 84,226 126,336 C168,316 192,268 212,216 Z" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="142" cy="222" r="14" fill="{c3}" stroke="{S}" stroke-width="5"/><circle cx="128" cy="276" r="12" fill="{c1}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M256,346 C276,412 376,406 426,326 L388,284 C362,332 318,342 292,318 Z" fill="{c2}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<path d="M406,312 L456,272 L438,334 L452,374 L402,346 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="246" cy="296" rx="62" ry="74" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M178,282 Q246,326 314,282 L304,316 Q246,348 188,316 Z" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="212,126 246,72 280,126" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<circle cx="246" cy="168" r="54" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="222" cy="166" r="11" fill="{eye}"/><circle cx="270" cy="166" r="11" fill="{eye}"/>',
            f'<circle cx="246" cy="184" r="10" fill="{c3}"/>',
        ]
    elif dex == 731:  # Pikipek: small round woodpecker + red spiky crest + crisp white cheek/breast + sharp little beak
        s += [
            f'<polygon points="184,142 152,86 218,122 238,76 264,132" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="284,186 356,204 284,224" fill="#94a3b8" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="226" cy="306" rx="72" ry="78" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="242" cy="316" rx="46" ry="56" fill="{c3}"/>',
            f'<circle cx="232" cy="196" r="58" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="246" cy="208" rx="38" ry="34" fill="{c3}"/>',
            f'<circle cx="246" cy="194" r="14" fill="{eye}" stroke="{S}" stroke-width="4"/><circle cx="246" cy="194" r="6" fill="{S}"/>',
            f'<polygon points="154,322 104,382 178,364" fill="{c1}" stroke="{S}" stroke-width="8"/>',
        ]
    elif dex == 732:  # Trumbeak: slender bird + long curved hooked trumpet beak + swept red crest + flared wings
        s += [
            f'<polygon points="274,162 418,176 402,226 274,218" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="194,136 132,96 178,162 126,144 188,186" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="168,266 78,224 114,344 196,334" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="228" cy="304" rx="68" ry="86" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M182,256 Q228,284 274,256 L266,288 Q228,308 190,288 Z" fill="#f8fafc"/>',
            f'<circle cx="228" cy="186" r="56" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="238" cy="178" r="16" fill="{eye}" stroke="{S}" stroke-width="5"/><circle cx="240" cy="178" r="7" fill="{S}"/>',
        ]
    elif dex == 733:  # Toucannon: heavy grumpy toucan + colossal heated rainbow-banded beak + stern flat brow
        s += [
            f'<polygon points="256,144 452,188 434,244 256,258" fill="{c2}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="366,168 452,188 434,244 366,248" fill="{c3}"/>',
            f'<polygon points="256,144 316,158 316,252 256,258" fill="{eye}"/>',
            f'<polygon points="256,144 452,188 434,244 256,258" fill="none" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<ellipse cx="204" cy="312" rx="86" ry="92" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="236" cy="296" rx="44" ry="56" fill="#f8fafc"/>',
            f'<circle cx="206" cy="196" r="66" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="218" cy="192" r="20" fill="#38bdf8" stroke="{S}" stroke-width="6"/><circle cx="220" cy="192" r="9" fill="{S}"/>',
            f'<line x1="186" y1="172" x2="246" y2="178" stroke="{c1}" stroke-width="14" stroke-linecap="round"/>',
        ]
    elif dex == 734:  # Yungoos: low crawling quadrupedal mongoose + wide toothy jaw + yellow dorsal racing stripe
        s += [
            f'<path d="M342,306 C408,292 438,242 418,202" fill="none" stroke="{c1}" stroke-width="28" stroke-linecap="round"/>',
            f'<ellipse cx="268" cy="306" rx="116" ry="62" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M188,256 Q276,228 366,268" fill="none" stroke="{c2}" stroke-width="26" stroke-linecap="round"/>',
            f'<rect x="176" y="346" width="32" height="58" rx="12" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="316" y="346" width="32" height="58" rx="12" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="164" cy="242" rx="68" ry="54" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M112,216 Q164,158 232,196 L196,226 Z" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="96,264 166,256 154,296 108,284" fill="#fff" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="152" cy="232" r="11" fill="{eye}"/>',
        ]
    elif dex == 735:  # Gumshoos: upright detective stakeout mongoose + huge sweeping golden pompadour + trench coat belly
        s += [
            f'<ellipse cx="256" cy="316" rx="84" ry="96" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="326" rx="48" ry="68" fill="{c3}"/>',
            f'<circle cx="256" cy="186" r="64" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M174,166 Q246,66 368,136 Q336,184 268,176 Q216,164 174,166 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="212" rx="46" ry="26" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<line x1="212" y1="184" x2="244" y2="188" stroke="{eye}" stroke-width="9" stroke-linecap="round"/>',
            f'<line x1="300" y1="184" x2="268" y2="188" stroke="{eye}" stroke-width="9" stroke-linecap="round"/>',
            f'<path d="M172,296 Q142,326 178,354 M340,296 Q370,326 334,354" fill="none" stroke="{c1}" stroke-width="24" stroke-linecap="round"/>',
        ]
    elif dex == 736:  # Grubbin: segmented plump white larva grub + orange head carapace + twin forward mandibles
        s += [
            f'<circle cx="354" cy="284" r="56" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="294" cy="272" r="66" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="224" cy="264" r="72" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="164" cy="264" rx="58" ry="62" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="118,242 54,218 112,268" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="118,284 54,308 112,262" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="152" cy="242" r="13" fill="{eye}"/><circle cx="152" cy="284" r="13" fill="{eye}"/>',
            f'<path d="M214,334 L214,364 M264,336 L264,364 M314,334 L314,364" stroke="{c3}" stroke-width="14" stroke-linecap="round"/>',
        ]
    elif dex == 737:  # Charjabug: iconic blocky green battery-bus cube + yellow terminal mandibles + square blue eyes
        s += [
            f'<rect x="108" y="186" width="296" height="176" rx="28" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="108" y="256" width="296" height="44" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<line x1="206" y1="186" x2="206" y2="362" stroke="{S}" stroke-width="8"/>',
            f'<line x1="306" y1="186" x2="306" y2="362" stroke="{S}" stroke-width="8"/>',
            f'<rect x="76" y="232" width="44" height="28" rx="8" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<rect x="76" y="292" width="44" height="28" rx="8" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<rect x="132" y="218" width="28" height="28" rx="5" fill="{eye}" stroke="{S}" stroke-width="5"/>',
            f'<rect x="132" y="304" width="28" height="28" rx="5" fill="{eye}" stroke="{S}" stroke-width="5"/>',
            f'<rect x="148" y="362" width="38" height="22" rx="8" fill="{S}"/><rect x="326" y="362" width="38" height="22" rx="8" fill="{S}"/>',
        ]
    elif dex == 738:  # Vikavolt: sleek railgun stag beetle + twin colossal mandibles + glowing cyan arc + delta wings
        s += [
            f'<polygon points="188,254 58,214 96,326 206,304" fill="#e0f2fe" stroke="{S}" stroke-width="8" opacity="0.88"/>',
            f'<polygon points="324,254 454,214 416,326 306,304" fill="#e0f2fe" stroke="{S}" stroke-width="8" opacity="0.88"/>',
            f'<polygon points="214,226 146,66 238,186" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="298,226 366,66 274,186" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M186,126 L236,142 L222,158 L294,142 L326,126" fill="none" stroke="{c3}" stroke-width="10" stroke-linecap="round"/>',
            f'<polygon points="256,184 334,256 304,394 208,394 178,256" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="216,256 256,288 296,256 286,316 256,336 226,316" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<polygon points="208,216 244,234 214,244" fill="{eye}"/><polygon points="304,216 268,234 298,244" fill="{eye}"/>',
        ]
    elif dex == 739:  # Crabrawler: feisty purple boxing crab + raised padded blue gloves + yellow tuft + wink/bruised eye
        s += [
            f'<path d="M186,332 L116,374 M196,356 L146,406 M326,332 L396,374 M316,356 L366,406" stroke="{c1}" stroke-width="18" stroke-linecap="round"/>',
            f'<circle cx="112" cy="212" r="58" fill="{c2}" stroke="{S}" stroke-width="10"/><circle cx="400" cy="212" r="58" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="92" y="256" width="44" height="36" rx="10" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<rect x="376" y="256" width="44" height="36" rx="10" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="222,162 256,96 290,162" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="276" rx="88" ry="92" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="222" cy="236" r="18" fill="#fff" stroke="{S}" stroke-width="6"/><circle cx="224" cy="236" r="7" fill="{eye}"/>',
            f'<ellipse cx="292" cy="238" rx="20" ry="12" fill="{c3}" stroke="{S}" stroke-width="6"/><line x1="276" y1="238" x2="308" y2="238" stroke="{S}" stroke-width="5"/>',
        ]
    elif dex == 740:  # Crabominable: hulking shaggy white yeti-crab + massive icy knuckle-claws + purple punches
        s += [
            f'<ellipse cx="106" cy="264" rx="58" ry="82" transform="rotate(-14 106 264)" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="406" cy="264" rx="58" ry="82" transform="rotate(14 406 264)" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="96" cy="316" r="26" fill="{c3}" stroke="{S}" stroke-width="7"/><circle cx="416" cy="316" r="26" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<path d="M156,374 C138,246 164,126 256,112 C348,126 374,246 356,374 L314,404 L256,376 L198,404 Z" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="206" rx="64" ry="44" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="228" cy="204" r="12" fill="#facc15" stroke="{S}" stroke-width="4"/><circle cx="284" cy="204" r="12" fill="#facc15" stroke="{S}" stroke-width="4"/>',
            f'<path d="M226,232 L242,222 L256,234 L270,222 L286,232" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round"/>',
        ]
    elif dex == 741:  # Oricorio: dancing tropical bird + flared skirt feathers
        s += [
            f'<polygon points="256,226 136,386 376,386" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="176" r="58" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="236,186 256,218 276,186" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="232" cy="168" r="10" fill="{eye}"/><circle cx="280" cy="168" r="10" fill="{eye}"/>',
        ]
    elif dex == 742:  # Cutiefly: tiny round hovering bee-fly puff + needle proboscis + high flutter wings + thread legs
        s += [
            f'<ellipse cx="152" cy="172" rx="74" ry="34" transform="rotate(-32 152 172)" fill="#e0f2fe" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="360" cy="172" rx="74" ry="34" transform="rotate(32 360 172)" fill="#e0f2fe" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="252" r="82" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="264" r="58" fill="{c2}" opacity="0.45"/>',
            f'<polygon points="248,266 264,266 256,318" fill="{c3}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<circle cx="222" cy="238" r="14" fill="{eye}"/><circle cx="218" cy="234" r="5" fill="#fff"/>',
            f'<circle cx="290" cy="238" r="14" fill="{eye}"/><circle cx="286" cy="234" r="5" fill="#fff"/>',
            f'<path d="M226,332 L212,388 M286,332 L300,388" stroke="{c3}" stroke-width="8" stroke-linecap="round"/>',
        ]
    elif dex == 743:  # Ribombee: petite upright fairy bee + cozy draped brown scarf + twin curled antennae + 4 fairy wings
        s += [
            f'<ellipse cx="144" cy="212" rx="72" ry="28" transform="rotate(-20 144 212)" fill="#e0f2fe" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="368" cy="212" rx="72" ry="28" transform="rotate(20 368 212)" fill="#e0f2fe" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="156" cy="276" rx="54" ry="22" transform="rotate(14 156 276)" fill="#e0f2fe" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="356" cy="276" rx="54" ry="22" transform="rotate(-14 356 276)" fill="#e0f2fe" stroke="{S}" stroke-width="6"/>',
            f'<path d="M232,126 Q206,72 176,94 M280,126 Q306,72 336,94" fill="none" stroke="{c2}" stroke-width="10" stroke-linecap="round"/>',
            f'<ellipse cx="256" cy="316" rx="54" ry="72" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="182" r="58" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="184" y="226" width="144" height="38" rx="16" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="274,256 322,256 336,348 286,336" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<circle cx="232" cy="176" r="11" fill="{eye}"/><circle cx="280" cy="176" r="11" fill="{eye}"/>',
        ]
    elif dex == 744:  # Rockruff: compact sitting puppy + pebble-studded fluffy neck ruff + curled fluffy tail
        s += [
            f'<path d="M326,336 C408,332 426,256 376,226" fill="none" stroke="{c2}" stroke-width="34" stroke-linecap="round"/>',
            f'<polygon points="188,162 162,96 226,138" fill="{c1}" stroke="{S}" stroke-width="9"/><polygon points="324,162 350,96 286,138" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="252" cy="326" rx="78" ry="66" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="252" cy="256" rx="84" ry="34" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="186,256 200,236 214,256 200,276" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<polygon points="238,266 252,246 266,266 252,286" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<polygon points="290,256 304,236 318,256 304,276" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="252" cy="192" r="58" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="252" cy="212" rx="32" ry="20" fill="{c2}"/>',
            f'<circle cx="226" cy="186" r="12" fill="{eye}"/><circle cx="278" cy="186" r="12" fill="{eye}"/>',
            f'<rect x="206" y="366" width="28" height="46" rx="12" fill="{c1}" stroke="{S}" stroke-width="8"/><rect x="272" y="366" width="28" height="46" rx="12" fill="{c1}" stroke="{S}" stroke-width="8"/>',
        ]
    elif dex == 745:  # Lycanroc: fierce sleek adult wolf + dramatic jagged rock-shard mane + lean athletic legs
        s += [
            f'<polygon points="178,154 148,66 222,126" fill="{c1}" stroke="{S}" stroke-width="9"/><polygon points="334,154 364,66 290,126" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="164,236 106,204 148,284 114,322 196,312 256,342 316,312 398,322 364,284 406,204 348,236" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="122,226 154,252 134,274" fill="{c3}"/><polygon points="390,226 358,252 378,274" fill="{c3}"/>',
            f'<ellipse cx="256" cy="336" rx="74" ry="62" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="256,118 322,174 294,242 218,242 190,174" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="218,176 248,190 222,198" fill="{eye}"/><polygon points="294,176 264,190 290,198" fill="{eye}"/>',
            f'<rect x="204" y="368" width="32" height="54" rx="12" fill="{c1}" stroke="{S}" stroke-width="8"/><rect x="276" y="368" width="32" height="54" rx="12" fill="{c1}" stroke="{S}" stroke-width="8"/>',
        ]
    elif dex == 746:  # Wishiwashi: shimmering tiny blue-eyed sardine
        s += [
            f'<polygon points="326,256 426,186 406,256 426,326" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="226" cy="256" rx="108" ry="64" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="176" cy="246" r="24" fill="{eye}" stroke="{S}" stroke-width="6"/><circle cx="176" cy="246" r="10" fill="#fff"/>',
        ]
    elif dex == 747:  # Mareanie: cute floating urchin sprite + floppy spiky blue hair-fringe + yellow star crown
        s += [
            f'<polygon points="256,88 274,142 326,126 286,164 226,164 186,126 238,142" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M138,348 C118,226 164,148 256,148 C348,148 394,226 374,348 L334,316 L306,368 L256,326 L206,368 L178,316 Z" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="272" r="62" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="232" cy="268" r="14" fill="{c3}" stroke="{S}" stroke-width="4"/><circle cx="232" cy="268" r="6" fill="{eye}"/>',
            f'<circle cx="280" cy="268" r="14" fill="{c3}" stroke="{S}" stroke-width="4"/><circle cx="280" cy="268" r="6" fill="{eye}"/>',
        ]
    elif dex == 748:  # Toxapex: towering cathedral-dome sea fortress + arched armored legs lined with pink barbs + stalk core
        s += [
            f'<path d="M188,186 C76,204 66,356 106,412 L152,396 C132,332 146,246 206,226 Z" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<path d="M324,186 C436,204 446,356 406,412 L360,396 C380,332 366,246 306,226 Z" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<path d="M214,196 C158,242 156,352 176,414 L214,404 C202,344 206,266 234,226 Z" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M298,196 C354,242 356,352 336,414 L298,404 C310,344 306,266 278,226 Z" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="256,74 306,166 206,166" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<circle cx="118" cy="312" r="14" fill="{c3}"/><circle cx="394" cy="312" r="14" fill="{c3}"/><circle cx="256" cy="134" r="14" fill="{c3}"/>',
            f'<ellipse cx="256" cy="296" rx="52" ry="74" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="222,276 250,288 228,296" fill="{eye}"/><polygon points="290,276 262,288 284,296" fill="{eye}"/>',
        ]
    elif dex == 749:  # Mudbray: sturdy donkey foal + long upright donkey ears + spiky mohawk + muddy hooves
        s += [
            f'<ellipse cx="272" cy="306" rx="94" ry="62" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="196" y="344" width="30" height="72" rx="10" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="312" y="344" width="30" height="72" rx="10" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="194" y="388" width="34" height="28" rx="8" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<rect x="310" y="388" width="34" height="28" rx="8" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="164" cy="118" rx="18" ry="56" transform="rotate(-16 164 118)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="228" cy="118" rx="18" ry="56" transform="rotate(14 228 118)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="184,158 206,112 224,158" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="192" cy="206" rx="58" ry="52" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="162" cy="222" rx="34" ry="26" fill="{c2}"/>',
            f'<circle cx="192" cy="196" r="11" fill="{eye}"/>',
        ]
    elif dex == 750:  # Mudsdale: colossal Clydesdale draft horse + red braided dreadlocks + heavy mud-caked boots
        s += [
            f'<path d="M356,284 Q428,286 436,368" fill="none" stroke="{c2}" stroke-width="28" stroke-linecap="round"/>',
            f'<ellipse cx="268" cy="286" rx="116" ry="76" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="166" y="332" width="48" height="84" rx="14" fill="{c3}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="308" y="332" width="48" height="84" rx="14" fill="{c3}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="156" y="376" width="68" height="42" rx="12" fill="#d97706" stroke="{S}" stroke-width="8"/>',
            f'<rect x="298" y="376" width="68" height="42" rx="12" fill="#d97706" stroke="{S}" stroke-width="8"/>',
            f'<rect x="166" y="168" width="68" height="102" rx="28" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M196,126 Q256,84 294,162 Q266,226 232,248" fill="none" stroke="{c2}" stroke-width="32" stroke-linecap="round"/>',
            f'<ellipse cx="176" cy="166" rx="56" ry="48" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="164" cy="158" r="11" fill="{eye}"/>',
        ]
    elif dex == 751:  # Dewpider: petite spider balancing huge spherical aqua bubble over tiny green head
        s += [
            f'<path d="M198,326 L114,296 L96,356 M206,348 L128,386 M314,326 L398,296 L416,356 M306,348 L384,386" fill="none" stroke="{c2}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="346" rx="64" ry="48" fill="{c3}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="196" r="106" fill="{c1}" stroke="{S}" stroke-width="10" opacity="0.88"/>',
            f'<circle cx="256" cy="212" r="52" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="234" cy="206" r="11" fill="{eye}"/><circle cx="278" cy="206" r="11" fill="{eye}"/>',
            f'<circle cx="216" cy="138" r="16" fill="#fff" opacity="0.55"/>',
        ]
    elif dex == 752:  # Araquanid: towering stilt-legged spider + ridged helmet water dome + twin yellow horns + visor eyes
        s += [
            f'<path d="M192,296 L84,186 L62,386 M192,326 L108,266 L96,412 M320,296 L428,186 L450,386 M320,326 L404,266 L416,412" fill="none" stroke="{c2}" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="336" rx="74" ry="62" fill="{c3}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M168,246 C158,118 206,82 256,82 C306,82 354,118 344,246 Z" fill="{c1}" stroke="{S}" stroke-width="10" opacity="0.9"/>',
            f'<polygon points="212,118 192,68 236,104" fill="{eye}" stroke="{S}" stroke-width="7"/><polygon points="300,118 320,68 276,104" fill="{eye}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="204,196 246,214 214,226" fill="{eye}" stroke="{S}" stroke-width="5"/><polygon points="308,196 266,214 298,226" fill="{eye}" stroke="{S}" stroke-width="5"/>',
        ]
    elif dex == 753:  # Fomantis: cute petite leaf-bud mantis + twin upturned head-leaves + leaf mittens + bulb skirt
        s += [
            f'<ellipse cx="218" cy="108" rx="18" ry="48" transform="rotate(-24 218 108)" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="294" cy="108" rx="18" ry="48" transform="rotate(24 294 108)" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="164" cy="276" rx="34" ry="22" transform="rotate(-26 164 276)" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="348" cy="276" rx="34" ry="22" transform="rotate(26 348 276)" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="322" rx="68" ry="74" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M196,296 Q256,336 316,296 L336,368 Q256,396 176,368 Z" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="196" r="62" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="230" cy="192" r="13" fill="{eye}"/><circle cx="282" cy="192" r="13" fill="{eye}"/>',
        ]
    elif dex == 754:  # Lurantis: regal orchid-mantis duelist + colossal curved petal scythes + striped culotte trousers
        s += [
            f'<path d="M236,136 Q164,64 114,116" fill="none" stroke="{c1}" stroke-width="20" stroke-linecap="round"/>',
            f'<path d="M276,136 Q348,64 398,116" fill="none" stroke="{c1}" stroke-width="20" stroke-linecap="round"/>',
            f'<path d="M192,256 C106,184 54,236 86,336 L168,296 Z" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<path d="M320,256 C406,184 458,236 426,336 L344,296 Z" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="256,226 166,406 244,406 256,356 268,406 346,406" fill="{c2}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<line x1="184" y1="366" x2="238" y2="366" stroke="{c1}" stroke-width="14"/><line x1="274" y1="366" x2="328" y2="366" stroke="{c1}" stroke-width="14"/>',
            f'<ellipse cx="256" cy="256" rx="44" ry="26" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="176" r="52" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="224,166 248,180 226,188" fill="{eye}"/><polygon points="288,166 264,180 286,188" fill="{eye}"/>',
        ]
    elif dex == 755:  # Morelull: trio of staggered glowing baby mushroom caps + slender root-legs
        s += [
            f'<path d="M214,336 L176,406 M256,342 L256,412 M298,336 L336,406" stroke="{c2}" stroke-width="16" stroke-linecap="round"/>',
            f'<rect x="224" y="236" width="64" height="122" rx="28" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M126,232 C126,156 226,156 226,232 Z" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M286,232 C286,156 386,156 386,232 Z" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M182,196 C182,92 330,92 330,196 Z" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="142" r="18" fill="{c3}"/><circle cx="176" cy="196" r="14" fill="{c3}"/><circle cx="336" cy="196" r="14" fill="{c3}"/>',
            f'<circle cx="242" cy="278" r="8" fill="{eye}"/><circle cx="270" cy="278" r="8" fill="{eye}"/>',
        ]
    elif dex == 756:  # Shiinotic: wide eerie fairy parasol-mushroom + pleated white ruff skirt + glowing spores
        s += [
            f'<circle cx="96" cy="316" r="14" fill="{c3}"/><circle cx="416" cy="316" r="14" fill="{c3}"/>',
            f'<path d="M196,296 L112,266 M316,296 L400,266" stroke="{c2}" stroke-width="20" stroke-linecap="round"/>',
            f'<polygon points="256,236 162,402 350,402" fill="{c2}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<path d="M84,242 C84,96 428,96 428,242 Q256,274 84,242 Z" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="172" cy="176" r="22" fill="{c3}"/><circle cx="256" cy="144" r="26" fill="{c3}"/><circle cx="340" cy="176" r="22" fill="{c3}"/>',
            f'<circle cx="232" cy="292" r="10" fill="{eye}"/><circle cx="280" cy="292" r="10" fill="{eye}"/>',
            f'<path d="M236,322 Q256,338 276,322" fill="none" stroke="{eye}" stroke-width="6" stroke-linecap="round"/>',
        ]
    elif dex == 757:  # Salandit: low crouched quadrupedal bandit-lizard + fiery triangle back mark + curled tail
        s += [
            f'<path d="M342,326 C428,326 436,236 382,216" fill="none" stroke="{c1}" stroke-width="22" stroke-linecap="round"/>',
            f'<ellipse cx="268" cy="316" rx="106" ry="58" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="256,266 346,292 276,334" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<polygon points="282,282 326,296 292,316" fill="{c3}"/>',
            f'<rect x="182" y="348" width="28" height="58" rx="12" fill="{c1}" stroke="{S}" stroke-width="8"/><rect x="306" y="348" width="28" height="58" rx="12" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="164" cy="242" rx="64" ry="50" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M108,236 L146,222 L146,252 Z" fill="{S}"/>',
            f'<circle cx="148" cy="232" r="12" fill="{eye}"/>',
        ]
    elif dex == 758:  # Salazzle: tall lithe bipedal serpentine lizard + glowing neon-pink chest streaks + coiling purple tail
        s += [
            f'<path d="M286,356 C398,376 438,266 376,204" fill="none" stroke="{c1}" stroke-width="26" stroke-linecap="round"/>',
            f'<circle cx="376" cy="204" r="22" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="212,162 152,126 196,192" fill="{c1}" stroke="{S}" stroke-width="8"/><polygon points="300,162 360,126 316,192" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M206,232 Q256,216 306,232 L322,396 L190,396 Z" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="222,256 290,256 256,358" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<polygon points="236,282 276,282 256,334" fill="{c3}"/>',
            f'<ellipse cx="256" cy="176" rx="54" ry="48" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="220,168 248,180 226,188" fill="{eye}"/><polygon points="292,168 264,180 286,188" fill="{eye}"/>',
        ]
    elif dex == 759:  # Stufful: adorable quadrupedal plush red-panda cub + white face ring + white rump price-tag
        s += [
            f'<rect x="366" y="292" width="38" height="22" rx="4" transform="rotate(-14 366 292)" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="272" cy="316" rx="98" ry="66" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="192" y="352" width="34" height="58" rx="14" fill="{c3}" stroke="{S}" stroke-width="8"/><rect x="308" y="352" width="34" height="58" rx="14" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="146" cy="156" r="30" fill="{c2}" stroke="{S}" stroke-width="8"/><circle cx="242" cy="156" r="30" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="194" cy="212" r="64" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="194" cy="222" rx="44" ry="34" fill="{c2}"/>',
            f'<circle cx="172" cy="214" r="10" fill="{eye}"/><circle cx="216" cy="214" r="10" fill="{eye}"/>',
            f'<ellipse cx="194" cy="232" rx="12" ry="8" fill="{c3}"/>',
        ]
    elif dex == 760:  # Bewear: towering bipedal plush bear + huge raised hugging arms + white sports headband
        s += [
            f'<ellipse cx="116" cy="242" rx="42" ry="88" transform="rotate(28 116 242)" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="396" cy="242" rx="42" ry="88" transform="rotate(-28 396 242)" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="176" cy="126" r="34" fill="{c1}" stroke="{S}" stroke-width="9"/><circle cx="336" cy="126" r="34" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="322" rx="104" ry="96" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="186" r="76" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M188,156 Q256,126 324,156 L324,182 Q256,156 188,182 Z" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="256" cy="218" rx="44" ry="28" fill="{c3}"/>',
            f'<circle cx="226" cy="196" r="11" fill="{eye}"/><circle cx="286" cy="196" r="11" fill="{eye}"/>',
        ]
    elif dex == 761:  # Bounsweet: round glossy mangosteen berry + scalloped white base + twin bouncing leaf-stem
        s += [
            f'<ellipse cx="218" cy="108" rx="46" ry="22" transform="rotate(-24 218 108)" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="294" cy="108" rx="46" ry="22" transform="rotate(24 294 108)" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="276" r="108" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M158,316 Q188,292 216,316 Q256,292 296,316 Q324,292 354,316 A108,108 0 0,1 158,316 Z" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="196,178 256,144 316,178 286,204 256,184 226,204" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<circle cx="222" cy="254" r="14" fill="{eye}" stroke="{S}" stroke-width="4"/><circle cx="290" cy="254" r="14" fill="{eye}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 762:  # Steenee: energetic twirling fruit dancer + twin bouncy green leaf pigtails + flared pleated skirt
        s += [
            f'<ellipse cx="144" cy="186" rx="64" ry="28" transform="rotate(-18 144 186)" fill="{c3}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="368" cy="186" rx="64" ry="28" transform="rotate(18 368 186)" fill="{c3}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="256,246 154,368 358,368" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="256,246 176,334 336,334" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="192" r="56" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M196,176 Q256,126 316,176 Z" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="232" cy="196" r="12" fill="{eye}" stroke="{S}" stroke-width="4"/><circle cx="280" cy="196" r="12" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            f'<path d="M226,368 L206,416 M286,368 L306,416" stroke="{c2}" stroke-width="18" stroke-linecap="round"/>',
        ]
    elif dex == 763:  # Tsareena: tall regal fruit queen + golden 4-point crown + cascading green leaf-hair + puffed calyx hips
        s += [
            f'<path d="M174,176 C126,246 126,356 174,396 L256,356 L338,396 C386,356 386,246 338,176 Z" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="316" rx="88" ry="52" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="242" rx="46" ry="54" fill="{c3}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="176" r="52" fill="{c3}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="212,132 224,78 246,116 256,68 266,116 288,78 300,132" fill="{eye}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="226,172 248,184 228,190" fill="{eye}"/><polygon points="286,172 264,184 284,190" fill="{eye}"/>',
            f'<path d="M232,366 L216,422 M280,366 L296,422" stroke="{c2}" stroke-width="20" stroke-linecap="round"/>',
        ]
    elif dex == 764:  # Comfey: floating Hawaiian floral lei garland ring + tiny golden fairy face
        s += [
            f'<circle cx="256" cy="264" r="118" fill="none" stroke="{c1}" stroke-width="24"/>',
            f'<circle cx="156" cy="204" r="24" fill="{c2}" stroke="{S}" stroke-width="6"/><circle cx="356" cy="204" r="24" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="176" cy="346" r="24" fill="{c3}" stroke="{S}" stroke-width="6"/><circle cx="336" cy="346" r="24" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="256" cy="162" r="46" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="238" cy="158" r="9" fill="{eye}"/><circle cx="274" cy="158" r="9" fill="{eye}"/>',
        ]
    elif dex == 765:  # Oranguru: broad seated meditative sage orangutan + shaggy white fur cloak + large jungle leaf fan
        s += [
            f'<ellipse cx="384" cy="266" rx="58" ry="86" transform="rotate(24 384 266)" fill="{c3}" stroke="{S}" stroke-width="9"/>',
            f'<line x1="384" y1="204" x2="366" y2="366" stroke="{S}" stroke-width="8" stroke-linecap="round"/>',
            f'<path d="M116,386 C106,246 146,166 236,166 C326,166 346,246 336,386 Z" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<ellipse cx="228" cy="316" rx="68" ry="74" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="228" cy="186" r="64" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="228,136 242,158 228,176 214,158" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="204" cy="186" r="12" fill="{eye}"/><circle cx="252" cy="186" r="12" fill="{eye}"/>',
        ]
    elif dex == 766:  # Passimian: athletic rugby lemur + green half-melon helmet + arched striped tail + berry rugby ball
        s += [
            f'<path d="M174,346 C86,336 74,216 126,156" fill="none" stroke="{c1}" stroke-width="26" stroke-linecap="round"/>',
            f'<path d="M112,186 L132,196 M96,232 L118,236 M96,278 L118,274" stroke="{c2}" stroke-width="14"/>',
            f'<ellipse cx="256" cy="316" rx="88" ry="82" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="196" y="276" width="120" height="44" rx="14" fill="{c2}"/>',
            f'<circle cx="256" cy="188" r="58" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M192,176 C192,102 320,102 320,176 Z" fill="{c3}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="378" cy="296" rx="52" ry="38" transform="rotate(-18 378 296)" fill="{c3}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="232" cy="188" r="12" fill="{eye}" stroke="{S}" stroke-width="4"/><circle cx="280" cy="188" r="12" fill="{eye}" stroke="{S}" stroke-width="4"/>',
        ]

    return [x for x in s if x]
