"""Bespoke stylized-geometric SVG creature specs for Hoenn #301-#350 + Spinda patterns."""
from __future__ import annotations
from typing import Dict, List

SPECIES_BATCH_301_350: Dict[int, dict] = {
    301: {"n": "Delcatty",   "np": ("#2e1e3d","#a855f7","#fef3c7","#c084fc","#1e293b"), "sp": ("#3d1e24","#f43f5e","#fef3c7","#fda4af","#1e293b"), "sc": 0.97},
    302: {"n": "Sableye",    "np": ("#271b3d","#7c3aed","#38bdf8","#dc2626","#e0f2fe"), "sp": ("#3a3014","#ca8a04","#4ade80","#dc2626","#fef08a"), "sc": 0.94},
    303: {"n": "Mawile",     "np": ("#24242c","#1e293b","#fef08a","#dc2626","#f8fafc"), "sp": ("#2e1e38","#7c3aed","#fef08a","#ec4899","#f8fafc"), "sc": 0.95},
    304: {"n": "Aron",       "np": ("#242933","#cbd5e1","#334155","#38bdf8","#0284c7"), "sp": ("#2c242e","#cbd5e1","#334155","#dc2626","#ef4444"), "sc": 0.90},
    305: {"n": "Lairon",     "np": ("#242933","#cbd5e1","#475569","#38bdf8","#0284c7"), "sp": ("#1e3338","#94a3b8","#14b8a6","#dc2626","#ef4444"), "sc": 0.96},
    306: {"n": "Aggron",     "np": ("#202630","#cbd5e1","#334155","#94a3b8","#38bdf8"), "sp": ("#163434","#cbd5e1","#0d9488","#5eead4","#dc2626"), "sc": 1.00},
    307: {"n": "Meditite",   "np": ("#162c42","#38bdf8","#f8fafc","#0284c7","#1e293b"), "sp": ("#3d1c26","#ef4444","#f8fafc","#dc2626","#1e293b"), "sc": 0.91},
    308: {"n": "Medicham",   "np": ("#3d1e2e","#ec4899","#cbd5e1","#facc15","#1e293b"), "sp": ("#162a45","#3b82f6","#cbd5e1","#facc15","#1e293b"), "sc": 0.98},
    309: {"n": "Electrike",  "np": ("#1d3822","#22c55e","#facc15","#15803d","#1e293b"), "sp": ("#162c45","#38bdf8","#facc15","#0284c7","#1e293b"), "sc": 0.92},
    310: {"n": "Manectric",  "np": ("#182a45","#38bdf8","#facc15","#1d4ed8","#dc2626"), "sp": ("#1c1e26","#1e293b","#facc15","#334155","#dc2626"), "sc": 0.99},
    311: {"n": "Plusle",     "np": ("#3d241c","#fef3c7","#ef4444","#dc2626","#1e293b"), "sp": ("#3d1e1c","#fef3c7","#b91c1c","#991b1b","#1e293b"), "sc": 0.90},
    312: {"n": "Minun",      "np": ("#182e42","#fef3c7","#38bdf8","#0284c7","#1e293b"), "sp": ("#1c3822","#fef3c7","#4ade80","#16a34a","#1e293b"), "sc": 0.90},
    313: {"n": "Volbeat",    "np": ("#242438","#334155","#ef4444","#facc15","#e0f2fe"), "sp": ("#2e1e3d","#6b21a8","#f97316","#facc15","#e0f2fe"), "sc": 0.93},
    314: {"n": "Illumise",   "np": ("#2b1e3d","#6366f1","#f472b6","#facc15","#e0f2fe"), "sp": ("#382038","#a855f7","#fde047","#facc15","#e0f2fe"), "sc": 0.93},
    315: {"n": "Roselia",    "np": ("#1c3822","#22c55e","#dc2626","#2563eb","#facc15"), "sp": ("#243822","#4ade80","#1e293b","#a855f7","#facc15"), "sc": 0.94},
    316: {"n": "Gulpin",     "np": ("#1d3a22","#4ade80","#1e293b","#facc15","#0f172a"), "sp": ("#162f42","#38bdf8","#1e293b","#facc15","#0f172a"), "sc": 0.91},
    317: {"n": "Swalot",     "np": ("#2c1c3d","#9333ea","#1e293b","#facc15","#dc2626"), "sp": ("#162c45","#38bdf8","#1e293b","#facc15","#dc2626"), "sc": 0.98},
    318: {"n": "Carvanha",   "np": ("#3d1c24","#dc2626","#2563eb","#facc15","#f8fafc"), "sp": ("#1d3822","#22c55e","#38bdf8","#facc15","#f8fafc"), "sc": 0.92},
    319: {"n": "Sharpedo",   "np": ("#152545","#1d4ed8","#f8fafc","#facc15","#dc2626"), "sp": ("#2e1a3d","#9333ea","#f8fafc","#facc15","#dc2626"), "sc": 0.99},
    320: {"n": "Wailmer",    "np": ("#162a45","#38bdf8","#fef3c7","#0284c7","#1e293b"), "sp": ("#2e1c3d","#a855f7","#fef3c7","#7e22ce","#1e293b"), "sc": 0.94},
    321: {"n": "Wailord",    "np": ("#152845","#2563eb","#fef3c7","#60a5fa","#1e293b"), "sp": ("#2d1a3d","#9333ea","#fef3c7","#c084fc","#1e293b"), "sc": 1.00},
    322: {"n": "Numel",      "np": ("#383116","#facc15","#22c55e","#fef08a","#1e293b"), "sp": ("#2c3322","#fde047","#38bdf8","#fef9c3","#1e293b"), "sc": 0.92},
    323: {"n": "Camerupt",   "np": ("#3d1e16","#dc2626","#64748b","#f97316","#facc15"), "sp": ("#1d1e26","#1e293b","#94a3b8","#f97316","#facc15"), "sc": 1.00},
    324: {"n": "Torkoal",    "np": ("#3b2218","#ea580c","#475569","#f8fafc","#facc15"), "sp": ("#3a3014","#eab308","#475569","#f8fafc","#fde047"), "sc": 0.97},
    325: {"n": "Spoink",     "np": ("#262832","#94a3b8","#f472b6","#64748b","#1e293b"), "sp": ("#38281c","#facc15","#94a3b8","#d97706","#1e293b"), "sc": 0.91},
    326: {"n": "Grumpig",    "np": ("#2b1d3d","#9333ea","#1e293b","#f8fafc","#f472b6"), "sp": ("#3a3014","#eab308","#1e293b","#f8fafc","#f472b6"), "sc": 0.98},
    327: {"n": "Spinda",     "np": ("#38291e","#fef3c7","#dc2626","#ef4444","#1e293b"), "sp": ("#24381c","#fef3c7","#65a30d","#84cc16","#1e293b"), "sc": 0.92},
    328: {"n": "Trapinch",   "np": ("#3d2414","#f97316","#fef3c7","#ea580c","#1e293b"), "sp": ("#163834","#14b8a6","#fef3c7","#0d9488","#1e293b"), "sc": 0.91},
    329: {"n": "Vibrava",    "np": ("#24381c","#bef264","#22c55e","#16a34a","#1e293b"), "sp": ("#3d2414","#f97316","#facc15","#ea580c","#1e293b"), "sc": 0.96},
    330: {"n": "Flygon",     "np": ("#1c3a22","#4ade80","#ef4444","#16a34a","#dc2626"), "sp": ("#163836","#2dd4bf","#f97316","#0ea5e9","#f97316"), "sc": 1.00},
    331: {"n": "Cacnea",     "np": ("#1e3a20","#22c55e","#facc15","#15803d","#1e293b"), "sp": ("#3d2216","#ea580c","#facc15","#9a3412","#1e293b"), "sc": 0.91},
    332: {"n": "Cacturne",   "np": ("#1a381e","#16a34a","#1e293b","#facc15","#dc2626"), "sp": ("#3d2016","#dc2626","#1e293b","#facc15","#fde047"), "sc": 0.99},
    333: {"n": "Swablu",     "np": ("#162f42","#38bdf8","#f8fafc","#e0f2fe","#1e293b"), "sp": ("#3a3114","#facc15","#f8fafc","#fef08a","#1e293b"), "sc": 0.92},
    334: {"n": "Altaria",    "np": ("#162e45","#38bdf8","#f8fafc","#bae6fd","#1e293b"), "sp": ("#3a3014","#facc15","#f8fafc","#fef08a","#1e293b"), "sc": 1.00},
    335: {"n": "Zangoose",   "np": ("#381f24","#f8fafc","#dc2626","#cbd5e1","#facc15"), "sp": ("#162c45","#f8fafc","#38bdf8","#cbd5e1","#facc15"), "sc": 0.98},
    336: {"n": "Seviper",    "np": ("#241b36","#1e293b","#a855f7","#facc15","#dc2626"), "sp": ("#1a2d36","#1e293b","#22c55e","#ec4899","#38bdf8"), "sc": 0.98},
    337: {"n": "Lunatone",   "np": ("#38311e","#fde68a","#d9b372","#dc2626","#ef4444"), "sp": ("#202d40","#fde68a","#d9b372","#38bdf8","#0284c7"), "sc": 0.95},
    338: {"n": "Solrock",    "np": ("#3d2414","#f97316","#facc15","#dc2626","#1e293b"), "sp": ("#3d1a1a","#dc2626","#facc15","#b91c1c","#1e293b"), "sc": 0.96},
    339: {"n": "Barboach",   "np": ("#1e2e3d","#cbd5e1","#38bdf8","#1e293b","#0f172a"), "sp": ("#332d1c","#fde68a","#facc15","#78350f","#0f172a"), "sc": 0.90},
    340: {"n": "Whiscash",   "np": ("#162642","#1e3a8a","#facc15","#38bdf8","#1e293b"), "sp": ("#1b1e36","#1e293b","#f97316","#38bdf8","#1e293b"), "sc": 0.98},
    341: {"n": "Corphish",   "np": ("#3d1c1c","#ef4444","#fef3c7","#dc2626","#1e293b"), "sp": ("#3d2224","#fb7185","#fef3c7","#f43f5e","#1e293b"), "sc": 0.92},
    342: {"n": "Crawdaunt",  "np": ("#3d181c","#dc2626","#facc15","#1e3a8a","#fef3c7"), "sp": ("#3d1c2e","#ec4899","#facc15","#1e3a8a","#fef3c7"), "sc": 0.99},
    343: {"n": "Baltoy",     "np": ("#382c1c","#d9b372","#dc2626","#1e293b","#ef4444"), "sp": ("#28331c","#d9c872","#22c55e","#1e293b","#ef4444"), "sc": 0.92},
    344: {"n": "Claydol",    "np": ("#24222b","#334155","#dc2626","#f8fafc","#38bdf8"), "sp": ("#2d2a1c","#475569","#facc15","#f8fafc","#38bdf8"), "sc": 0.99},
    345: {"n": "Lileep",     "np": ("#2b1e3d","#a855f7","#facc15","#f472b6","#1e293b"), "sp": ("#1c3824","#4ade80","#facc15","#f472b6","#1e293b"), "sc": 0.92},
    346: {"n": "Cradily",    "np": ("#1d3822","#22c55e","#f472b6","#facc15","#1e293b"), "sp": ("#362438","#c084fc","#f472b6","#facc15","#1e293b"), "sc": 0.99},
    347: {"n": "Anorith",    "np": ("#1e3336","#64748b","#ef4444","#f8fafc","#facc15"), "sp": ("#382c18","#b45309","#ef4444","#f8fafc","#facc15"), "sc": 0.92},
    348: {"n": "Armaldo",    "np": ("#1c2a42","#3b82f6","#facc15","#dc2626","#f8fafc"), "sp": ("#382422","#c2410c","#facc15","#ef4444","#f8fafc"), "sc": 1.00},
    349: {"n": "Feebas",     "np": ("#362c1c","#d9b372","#38bdf8","#92400e","#1e293b"), "sp": ("#2b1e3d","#a855f7","#c084fc","#581c87","#1e293b"), "sc": 0.90},
    350: {"n": "Milotic",    "np": ("#362432","#fef3c7","#ef4444","#38bdf8","#ec4899"), "sp": ("#222c40","#fef3c7","#38bdf8","#a855f7","#facc15"), "sc": 1.00},
}

REGIONAL_OVERRIDES_301_350: Dict[str, dict] = {
    f"f-327-p{i}": {
        "extra_svg": (
            f'<circle cx="{210 + (i*17)%76}" cy="{152 + (i*13)%44}" r="14" fill="#dc2626" opacity="0.88"/>'
            f'<circle cx="{258 + (i*19)%56}" cy="{148 + (i*11)%48}" r="13" fill="#dc2626" opacity="0.88"/>'
        )
    }
    for i in range(1, 10)
}


def build_body_301_350(dex: int, c1: str, c2: str, c3: str, eye: str) -> List[str]:
    S = "#0f172a"
    s: List[str] = []

    if dex == 301:  # Delcatty: chic purple-collared cat + cream face + graceful tail
        s += [
            f'<path d="M312,344 Q408,316 396,216" fill="none" stroke="{c1}" stroke-width="18" stroke-linecap="round"/>',
            f'<ellipse cx="256" cy="316" rx="68" ry="74" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="242" rx="88" ry="34" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="196,162 162,94 234,138" fill="{c1}" stroke="{S}" stroke-width="8"/><polygon points="316,162 350,94 278,138" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="186" r="56" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M216,188 Q232,176 246,188 M266,188 Q280,176 296,188" fill="none" stroke="{eye}" stroke-width="7" stroke-linecap="round"/>',
        ]
    elif dex == 302:  # Sableye: spooky purple cave gremlin + faceted diamond eyes + chest ruby
        s += [
            f'<polygon points="184,186 112,136 178,226" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="328,186 400,136 334,226" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="316" rx="74" ry="78" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="256,284 282,316 256,348 230,316" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="256" cy="196" rx="76" ry="62" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="222,174 246,196 222,218 198,196" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<polygon points="290,174 314,196 290,218 266,196" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M222,232 L238,244 L256,232 L274,244 L290,232" fill="none" stroke="{eye}" stroke-width="6" stroke-linejoin="round"/>',
        ]
    elif dex == 303:  # Mawile: cute yellow-skirted fairy with giant steel toothed jaws behind head
        s += [
            f'<path d="M266,186 C364,96 436,196 416,296 C384,344 312,316 292,262 Z" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="334,216 352,244 370,218 388,246 402,222" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            f'<path d="M168,386 L202,256 L282,256 L316,386 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<circle cx="242" cy="196" r="56" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="242" cy="204" r="42" fill="{c2}"/>',
            f'<circle cx="222" cy="198" r="10" fill="{c3}"/><circle cx="262" cy="198" r="10" fill="{c3}"/>',
        ]
    elif dex == 304:  # Aron: compact steel-plated calf + glowing sky-blue eyes + dark iron undercarriage
        s += [
            f'<ellipse cx="256" cy="306" rx="108" ry="74" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M154,284 C154,174 358,174 358,284 Z" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="212" cy="264" r="18" fill="{c3}" stroke="{S}" stroke-width="5"/><circle cx="300" cy="264" r="18" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="212" cy="264" r="6" fill="{S}"/><circle cx="300" cy="264" r="6" fill="{S}"/>',
            f'<circle cx="256" cy="212" r="12" fill="{c2}"/>',
        ]
    elif dex == 305:  # Lairon: armored silver quadruped + heavy riveted plates + blue eyes
        s += [
            f'<rect x="148" y="246" width="216" height="114" rx="44" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="154,246 256,164 358,246 336,306 176,306" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<circle cx="216" cy="242" r="14" fill="{c3}" stroke="{S}" stroke-width="5"/><circle cx="296" cy="242" r="14" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<rect x="172" y="348" width="42" height="54" rx="12" fill="{c2}" stroke="{S}" stroke-width="8"/><rect x="298" y="348" width="42" height="54" rx="12" fill="{c2}" stroke="{S}" stroke-width="8"/>',
        ]
    elif dex == 306:  # Aggron: colossal steel titan + twin silver brow horns + heavy armor torso
        s += [
            f'<polygon points="204,136 168,68 238,126" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="308,136 344,68 274,126" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="306" rx="112" ry="96" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="174,242 338,242 314,356 198,356" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="184,148 328,148 312,232 200,232" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="208,176 246,188 214,198" fill="{eye}"/><polygon points="304,176 266,188 298,198" fill="{eye}"/>',
        ]
    elif dex == 307:  # Meditite: meditating sky-blue yoga sprite + white onion-turban head + lotus legs
        s += [
            f'<ellipse cx="256" cy="356" rx="92" ry="42" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="296" rx="54" ry="56" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M188,196 C188,108 256,84 256,84 C256,84 324,108 324,196 C324,238 292,256 256,256 C220,256 188,238 188,196 Z" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="212" r="44" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="234" cy="212" r="9" fill="{eye}"/><circle cx="278" cy="212" r="9" fill="{eye}"/>',
        ]
    elif dex == 308:  # Medicham: crimson psychic monk + bulbous harem trousers + triple-lobe crest
        s += [
            f'<ellipse cx="204" cy="348" rx="48" ry="56" fill="{c1}" stroke="{S}" stroke-width="9"/><ellipse cx="308" cy="348" rx="48" ry="56" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="204" cy="348" r="14" fill="{c3}"/><circle cx="308" cy="348" r="14" fill="{c3}"/>',
            f'<ellipse cx="256" cy="264" rx="48" ry="58" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="184,166 154,96 232,144 256,74 280,144 358,96 328,166" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="186" r="46" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="236" cy="186" r="8" fill="{eye}"/><circle cx="276" cy="186" r="8" fill="{eye}"/>',
        ]
    elif dex == 309:  # Electrike: angular emerald lightning hound + bright yellow jaw & stripe
        s += [
            f'<rect x="164" y="252" width="184" height="106" rx="44" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="204,264 308,264 256,316" fill="{c2}"/>',
            f'<polygon points="184,186 256,116 328,186 306,246 206,246" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="212,216 300,216 256,252" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="226" cy="186" r="10" fill="{eye}"/><circle cx="286" cy="186" r="10" fill="{eye}"/>',
        ]
    elif dex == 310:  # Manectric: tall lightning-bolt mane wolf + blue/yellow geometric silhouette
        s += [
            f'<polygon points="174,174 214,64 256,116 298,64 338,174 308,262 204,262" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<rect x="174" y="256" width="164" height="114" rx="46" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="196" rx="52" ry="44" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="218,188 246,198 222,206" fill="{eye}"/><polygon points="294,188 266,198 290,206" fill="{eye}"/>',
            f'<rect x="188" y="356" width="34" height="52" rx="12" fill="{c1}" stroke="{S}" stroke-width="8"/><rect x="290" y="356" width="34" height="52" rx="12" fill="{c1}" stroke="{S}" stroke-width="8"/>',
        ]
    elif dex == 311:  # Plusle: cheering cream bunny + crimson ears + glowing "+" cheeks & tail
        s += [
            f'<ellipse cx="204" cy="112" rx="22" ry="64" transform="rotate(-18 204 112)" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="308" cy="112" rx="22" ry="64" transform="rotate(18 308 112)" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="316" rx="64" ry="72" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="196" r="62" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="206" cy="214" r="18" fill="{c2}"/><circle cx="306" cy="214" r="18" fill="{c2}"/>',
            f'<path d="M198,214 L214,214 M206,206 L206,222 M298,214 L314,214 M306,206 L306,222" stroke="#fff" stroke-width="5"/>',
            f'<circle cx="230" cy="190" r="10" fill="{eye}"/><circle cx="282" cy="190" r="10" fill="{eye}"/>',
        ]
    elif dex == 312:  # Minun: cheering cream bunny + sky-blue ears + glowing "-" cheeks & tail
        s += [
            f'<ellipse cx="204" cy="112" rx="22" ry="64" transform="rotate(-18 204 112)" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="308" cy="112" rx="22" ry="64" transform="rotate(18 308 112)" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="316" rx="64" ry="72" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="196" r="62" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="206" cy="214" r="18" fill="{c2}"/><circle cx="306" cy="214" r="18" fill="{c2}"/>',
            f'<path d="M198,214 L214,214 M298,214 L314,214" stroke="#fff" stroke-width="5"/>',
            f'<circle cx="230" cy="190" r="10" fill="{eye}"/><circle cx="282" cy="190" r="10" fill="{eye}"/>',
        ]
    elif dex == 313:  # Volbeat: glowing-tail firefly + red collar jacket + swept antennae
        s += [
            f'<ellipse cx="154" cy="242" rx="68" ry="28" transform="rotate(-18 154 242)" fill="{eye}" opacity="0.85" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="358" cy="242" rx="68" ry="28" transform="rotate(18 358 242)" fill="{eye}" opacity="0.85" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="364" r="36" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="296" rx="68" ry="72" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="196,242 316,242 296,284 216,284" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="256" cy="186" r="56" fill="#cbd5e1" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="232" cy="186" r="10" fill="{S}"/><circle cx="280" cy="186" r="10" fill="{S}"/>',
        ]
    elif dex == 314:  # Illumise: graceful indigo firefly + curled pink hair bangs + glowing yellow tail
        s += [
            f'<ellipse cx="154" cy="242" rx="68" ry="28" transform="rotate(-18 154 242)" fill="{eye}" opacity="0.85" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="358" cy="242" rx="68" ry="28" transform="rotate(18 358 242)" fill="{eye}" opacity="0.85" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="364" r="34" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="296" rx="66" ry="72" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="186" r="56" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="232" cy="192" r="10" fill="{S}"/><circle cx="280" cy="192" r="10" fill="{S}"/>',
        ]
    elif dex == 315:  # Roselia: elegant green rose-fairy holding twin red & blue roses
        s += [
            f'<circle cx="136" cy="276" r="46" fill="{c2}" stroke="{S}" stroke-width="8"/><circle cx="136" cy="276" r="20" fill="none" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="376" cy="276" r="46" fill="{c3}" stroke="{S}" stroke-width="8"/><circle cx="376" cy="276" r="20" fill="none" stroke="{S}" stroke-width="5"/>',
            f'<path d="M196,386 L222,256 L290,256 L316,386 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="184" r="58" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="222,136 256,88 290,136" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="232" cy="184" r="10" fill="{eye}"/><circle cx="280" cy="184" r="10" fill="{eye}"/>',
        ]
    elif dex == 316:  # Gulpin: squishy green stomach blob + black diamond marking + yellow feather crest
        s += [
            f'<ellipse cx="256" cy="116" rx="22" ry="44" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="276" r="112" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="256,296 296,336 256,376 216,336" fill="{c2}"/>',
            f'<path d="M204,232 L242,232 M270,232 L308,232" stroke="{eye}" stroke-width="8" stroke-linecap="round"/>',
            f'<circle cx="256" cy="264" r="16" fill="#f472b6" stroke="{S}" stroke-width="5"/>',
        ]
    elif dex == 317:  # Swalot: giant purple gulper + black diamond band + sweeping yellow mustaches
        s += [
            f'<ellipse cx="256" cy="276" rx="126" ry="118" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="164,316 210,276 256,316 302,276 348,316 302,356 256,316 210,356" fill="{c2}"/>',
            f'<path d="M226,242 Q146,216 122,256 M286,242 Q366,216 390,256" fill="none" stroke="{c3}" stroke-width="16" stroke-linecap="round"/>',
            f'<circle cx="222" cy="204" r="14" fill="{eye}"/><circle cx="290" cy="204" r="14" fill="{eye}"/>',
        ]
    elif dex == 318:  # Carvanha: spherical crimson-and-blue piranha + yellow fins + jagged fangs
        s += [
            f'<polygon points="242,148 276,84 304,158" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="264" r="112" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M148,256 C148,148 364,148 364,256 Z" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="204,274 308,274 286,326 226,326" fill="{eye}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="216" cy="222" r="14" fill="#ef4444" stroke="{S}" stroke-width="4"/><circle cx="296" cy="222" r="14" fill="#ef4444" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 319:  # Sharpedo: torpedo cobalt shark + golden forehead star + fierce white jaws
        s += [
            f'<polygon points="222,162 256,74 304,162" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="276" rx="126" ry="104" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M154,316 Q256,386 358,316 Z" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="256,196 266,218 290,222 272,236 276,260 256,248 236,260 240,236 222,222 246,218" fill="{c3}"/>',
            f'<polygon points="196,242 238,254 202,264" fill="{eye}"/><polygon points="316,242 274,254 310,264" fill="{eye}"/>',
        ]
    elif dex == 320:  # Wailmer: giant bouncy blue beach-ball whale + wide striped cream smile
        s += [
            f'<circle cx="256" cy="264" r="128" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M134,296 Q256,404 378,296 Z" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M154,284 Q256,336 358,284" fill="none" stroke="#fff" stroke-width="24" stroke-linecap="round"/>',
            f'<circle cx="196" cy="236" r="11" fill="{eye}"/><circle cx="316" cy="236" r="11" fill="{eye}"/>',
        ]
    elif dex == 321:  # Wailord: colossal blue blimp whale + 4 bright spots + ribbed cream underside
        s += [
            f'<ellipse cx="256" cy="264" rx="164" ry="96" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M104,286 Q256,374 408,286 Z" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="196" cy="212" r="12" fill="{c3}"/><circle cx="242" cy="204" r="12" fill="{c3}"/><circle cx="290" cy="204" r="12" fill="{c3}"/><circle cx="336" cy="212" r="12" fill="{c3}"/>',
            f'<circle cx="152" cy="264" r="10" fill="{eye}"/>',
        ]
    elif dex == 322:  # Numel: sleepy yellow desert camel + emerald crater hump
        s += [
            f'<ellipse cx="256" cy="212" rx="74" ry="48" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="148" y="232" width="216" height="126" rx="54" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="164" cy="242" r="54" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M142,236 L176,236" stroke="{eye}" stroke-width="8" stroke-linecap="round"/>',
            f'<rect x="174" y="346" width="38" height="54" rx="14" fill="{c1}" stroke="{S}" stroke-width="8"/><rect x="300" y="346" width="38" height="54" rx="14" fill="{c1}" stroke="{S}" stroke-width="8"/>',
        ]
    elif dex == 323:  # Camerupt: crimson volcano camel + twin smoking stone craters + blue rings
        s += [
            f'<polygon points="184,226 212,136 254,226" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="258,226 300,136 328,226" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="212" cy="138" rx="22" ry="10" fill="{c3}"/><ellipse cx="300" cy="138" rx="22" ry="10" fill="{c3}"/>',
            f'<rect x="144" y="226" width="224" height="134" rx="56" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="212" cy="296" r="18" fill="#38bdf8" stroke="{S}" stroke-width="5"/><circle cx="300" cy="296" r="18" fill="#38bdf8" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="154" cy="264" r="46" fill="{c1}" stroke="{S}" stroke-width="9"/>',
        ]
    elif dex == 324:  # Torkoal: coal-burning tortoise + glowing ember shell + billowing white steam
        s += [
            f'<circle cx="256" cy="116" r="32" fill="{c3}" opacity="0.85"/><circle cx="294" cy="96" r="24" fill="{c3}" opacity="0.75"/>',
            f'<path d="M138,326 C138,164 374,164 374,326 Z" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="212" cy="242" r="18" fill="{c1}"/><circle cx="298" cy="252" r="18" fill="{c1}"/>',
            f'<circle cx="144" cy="296" r="44" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="174" y="326" width="44" height="58" rx="14" fill="{c1}" stroke="{S}" stroke-width="8"/><rect x="294" y="326" width="44" height="58" rx="14" fill="{c1}" stroke="{S}" stroke-width="8"/>',
        ]
    elif dex == 325:  # Spoink: bouncy spring-tailed gray piglet balancing giant pink psychic pearl
        s += [
            f'<circle cx="256" cy="126" r="48" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="236" r="68" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M236,304 C216,326 296,326 276,348 C256,370 296,376 256,404" fill="none" stroke="{c3}" stroke-width="18" stroke-linecap="round"/>',
            f'<ellipse cx="256" cy="248" rx="26" ry="16" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="228" cy="222" r="9" fill="{eye}"/><circle cx="284" cy="222" r="9" fill="{eye}"/>',
        ]
    elif dex == 326:  # Grumpig: plump purple psychic boar + black pearl forehead & belly gems
        s += [
            f'<ellipse cx="256" cy="306" rx="98" ry="92" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="306" r="22" fill="{c2}" stroke="{S}" stroke-width="5"/><circle cx="212" cy="326" r="16" fill="{c2}"/><circle cx="300" cy="326" r="16" fill="{c2}"/>',
            f'<circle cx="256" cy="186" r="64" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="144" r="18" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="256" cy="212" rx="28" ry="16" fill="{eye}" stroke="{S}" stroke-width="5"/>',
        ]
    elif dex == 327:  # Spinda: dizzy spotted panda bunny + spiral eyes + red ears
        s += [
            f'<ellipse cx="192" cy="126" rx="28" ry="54" transform="rotate(-24 192 126)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="320" cy="126" rx="28" ry="54" transform="rotate(24 320 126)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="316" rx="68" ry="74" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="196" r="66" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="226" cy="196" r="18" fill="none" stroke="{eye}" stroke-width="6"/><circle cx="286" cy="196" r="18" fill="none" stroke="{eye}" stroke-width="6"/>',
            f'<circle cx="226" cy="196" r="5" fill="{eye}"/><circle cx="286" cy="196" r="5" fill="{eye}"/>',
        ]
    elif dex == 328:  # Trapinch: oversized orange crunching head + zig-zag jaw + stubby legs
        s += [
            f'<ellipse cx="256" cy="242" rx="116" ry="102" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M148,266 L192,296 L232,266 L274,296 L316,266 L364,266" fill="none" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<circle cx="204" cy="214" r="16" fill="#fff" stroke="{S}" stroke-width="5"/><circle cx="308" cy="214" r="16" fill="#fff" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="204" cy="214" r="6" fill="{eye}"/><circle cx="308" cy="214" r="6" fill="{eye}"/>',
            f'<rect x="192" y="340" width="38" height="54" rx="14" fill="{c1}" stroke="{S}" stroke-width="8"/><rect x="282" y="340" width="38" height="54" rx="14" fill="{c1}" stroke="{S}" stroke-width="8"/>',
        ]
    elif dex == 329:  # Vibrava: sleek lime antlion dragonfly + 4 emerald diamond wings
        s += [
            f'<polygon points="244,232 92,144 134,256 238,266" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="268,232 420,144 378,256 274,266" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="244,284 114,324 154,376 238,316" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="268,284 398,324 358,376 274,316" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="276" rx="34" ry="88" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="234" cy="204" r="14" fill="{eye}"/><circle cx="278" cy="204" r="14" fill="{eye}"/>',
        ]
    elif dex == 330:  # Flygon: desert dragon + crimson-rimmed diamond wings + iconic red goggles
        s += [
            f'<polygon points="222,246 82,144 122,296 208,306" fill="{c1}" stroke="{c2}" stroke-width="12" stroke-linejoin="round"/>',
            f'<polygon points="290,246 430,144 390,296 304,306" fill="{c1}" stroke="{c2}" stroke-width="12" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="306" rx="68" ry="82" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="184" r="56" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="222" cy="184" r="24" fill="{c2}" opacity="0.82" stroke="{S}" stroke-width="6"/><circle cx="290" cy="184" r="24" fill="{c2}" opacity="0.82" stroke="{S}" stroke-width="6"/>',
        ]
    elif dex == 331:  # Cacnea: round green cactus ball + bright yellow flower crown + spiked arms
        s += [
            f'<polygon points="216,144 236,92 256,126 276,92 296,144" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="268" r="108" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="136" cy="268" rx="44" ry="26" fill="{c1}" stroke="{S}" stroke-width="8"/><ellipse cx="376" cy="268" rx="44" ry="26" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="222" cy="252" r="12" fill="{eye}"/><circle cx="290" cy="252" r="12" fill="{eye}"/>',
            f'<polygon points="236,284 276,284 256,316" fill="{eye}"/>',
        ]
    elif dex == 332:  # Cacturne: shadowy scarecrow cactus + pointed dark brim hat + glowing yellow eyes
        s += [
            f'<ellipse cx="256" cy="158" rx="112" ry="24" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="196,154 256,64 316,154" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="306" rx="74" ry="96" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="196" r="54" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="222,186 248,196 226,204" fill="{c3}"/><polygon points="290,186 264,196 286,204" fill="{c3}"/>',
        ]
    elif dex == 333:  # Swablu: sweet sky-blue bird + giant fluffy white cloud wings + twin head plumes
        s += [
            f'<circle cx="134" cy="264" r="64" fill="{c2}" stroke="{S}" stroke-width="9"/><circle cx="378" cy="264" r="64" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="264" r="82" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M244,182 Q226,116 204,136 M268,182 Q286,116 308,136" fill="none" stroke="{c1}" stroke-width="14" stroke-linecap="round"/>',
            f'<circle cx="226" cy="252" r="10" fill="{eye}"/><circle cx="286" cy="252" r="10" fill="{eye}"/>',
            f'<polygon points="244,274 268,274 256,298" fill="#f8fafc" stroke="{S}" stroke-width="5"/>',
        ]
    elif dex == 334:  # Altaria: serene cloud dragon wrapped in billowy white cumulus plumage
        s += [
            f'<circle cx="154" cy="296" r="76" fill="{c2}" stroke="{S}" stroke-width="9"/><circle cx="358" cy="296" r="76" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="316" r="86" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M256,264 L256,162" stroke="{c1}" stroke-width="44" stroke-linecap="round"/>',
            f'<circle cx="256" cy="154" r="46" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M242,114 Q212,64 176,84 M270,114 Q300,64 336,84" fill="none" stroke="{c1}" stroke-width="12" stroke-linecap="round"/>',
            f'<circle cx="236" cy="150" r="8" fill="{eye}"/><circle cx="276" cy="150" r="8" fill="{eye}"/>',
        ]
    elif dex == 335:  # Zangoose: white cat-ferret brawler + iconic crimson Z-scar across chest & face
        s += [
            f'<ellipse cx="256" cy="316" rx="82" ry="84" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M214,264 L298,264 L214,326 L298,326" fill="none" stroke="{c2}" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="184" r="60" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="196,154 166,94 232,138" fill="{c1}" stroke="{S}" stroke-width="8"/><polygon points="316,154 346,94 280,138" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="216,174 246,184 220,194" fill="{c2}"/><polygon points="296,174 266,184 292,194" fill="{c2}"/>',
        ]
    elif dex == 336:  # Seviper: coiling black fang viper + purple scars + crimson blade tail + fangs
        s += [
            f'<path d="M138,366 C112,286 196,266 266,296 C348,332 396,266 364,204" fill="none" stroke="{c1}" stroke-width="52" stroke-linecap="round"/>',
            f'<polygon points="364,204 426,154 396,236" fill="{eye}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<ellipse cx="212" cy="186" rx="74" ry="52" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="178,224 190,264 202,224" fill="{eye}" stroke="{S}" stroke-width="4"/><polygon points="222,224 234,264 246,224" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            f'<polygon points="176,174 206,184 182,192" fill="{eye}"/><polygon points="248,174 218,184 242,192" fill="{eye}"/>',
        ]
    elif dex == 337:  # Lunatone: floating crescent stone moon + glowing ruby eye
        s += [
            f'<path d="M316,104 C174,116 116,256 184,366 C236,416 344,412 374,356 C284,368 232,296 246,216 C256,162 284,126 316,104 Z" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<circle cx="212" cy="256" r="24" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="212" cy="256" r="9" fill="{S}"/>',
        ]
    elif dex == 338:  # Solrock: radiant 8-ray orange stone sun + blazing triangular rays + crimson eyes
        for ang in range(0, 360, 45):
            s += [f'<polygon points="236,154 256,74 276,154" transform="rotate({ang} 256 264)" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>']
        s += [
            f'<circle cx="256" cy="264" r="102" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="222" cy="252" r="18" fill="{c3}" stroke="{S}" stroke-width="5"/><circle cx="290" cy="252" r="18" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="222" cy="252" r="7" fill="{eye}"/><circle cx="290" cy="252" r="7" fill="{eye}"/>',
        ]
    elif dex == 339:  # Barboach: sleek silver loach + blue zigzag stripe + long whiskered feelers
        s += [
            f'<ellipse cx="256" cy="264" rx="134" ry="56" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M156,264 L188,242 L220,286 L252,242 L284,286 L316,242 L348,264" fill="none" stroke="{c2}" stroke-width="12" stroke-linejoin="round"/>',
            f'<path d="M128,256 L84,226 M128,274 L84,304" stroke="{c2}" stroke-width="10" stroke-linecap="round"/>',
            f'<circle cx="164" cy="252" r="9" fill="{eye}"/>',
        ]
    elif dex == 340:  # Whiscash: jovial deep-navy catfish + yellow W-forehead emblem + huge whiskers
        s += [
            f'<path d="M154,284 Q92,256 84,316 M358,284 Q420,256 428,316" fill="none" stroke="{c2}" stroke-width="14" stroke-linecap="round"/>',
            f'<ellipse cx="256" cy="276" rx="126" ry="96" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M214,204 L232,236 L256,212 L280,236 L298,204" fill="none" stroke="{c2}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M188,296 Q256,342 324,296" fill="none" stroke="{c3}" stroke-width="12" stroke-linecap="round"/>',
            f'<circle cx="212" cy="264" r="10" fill="{eye}"/><circle cx="300" cy="264" r="10" fill="{eye}"/>',
        ]
    elif dex == 341:  # Corphish: spunky red crayfish + 3 head spikes + raised pincers
        s += [
            f'<circle cx="132" cy="212" r="42" fill="{c1}" stroke="{S}" stroke-width="9"/><circle cx="380" cy="212" r="42" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="222,162 232,96 256,144 280,96 290,162" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="284" rx="92" ry="96" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="316" rx="64" ry="52" fill="{c2}"/>',
            f'<circle cx="222" cy="242" r="14" fill="#fff" stroke="{S}" stroke-width="5"/><circle cx="290" cy="242" r="14" fill="#fff" stroke="{S}" stroke-width="5"/>',
        ]
    elif dex == 342:  # Crawdaunt: armored crimson lobster + golden forehead star + colossal pincers
        s += [
            f'<circle cx="116" cy="232" r="56" fill="{c1}" stroke="{S}" stroke-width="9"/><circle cx="396" cy="232" r="56" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="284" rx="92" ry="104" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="256,148 270,186 308,192 280,214 288,252 256,232 224,252 232,214 204,192 242,186" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<rect x="196" y="306" width="120" height="32" rx="10" fill="{c3}"/>',
        ]
    elif dex == 343:  # Baltoy: spinning clay doll top + crimson collar & wide red eyes
        s += [
            f'<polygon points="236,348 276,348 256,412" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="284" rx="68" ry="74" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="184" y="256" width="144" height="24" rx="10" fill="{c2}"/>',
            f'<circle cx="256" cy="176" r="58" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="232" cy="176" r="14" fill="{eye}" stroke="{S}" stroke-width="4"/><circle cx="280" cy="176" r="14" fill="{eye}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 344:  # Claydol: ancient floating clay statue + ring of glowing red eyes + detached arms
        s += [
            f'<ellipse cx="128" cy="276" rx="34" ry="54" fill="{c1}" stroke="{S}" stroke-width="8"/><ellipse cx="384" cy="276" rx="34" ry="54" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="306" rx="84" ry="96" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="176" r="68" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="212" cy="176" r="16" fill="{c2}" stroke="{S}" stroke-width="5"/><circle cx="256" cy="176" r="16" fill="{c2}" stroke="{S}" stroke-width="5"/><circle cx="300" cy="176" r="16" fill="{c2}" stroke="{S}" stroke-width="5"/>',
        ]
    elif dex == 345:  # Lileep: prehistoric violet sea-lily + waving pink petals + dark glowing yellow eyes
        for ang in range(-60, 75, 30):
            s += [f'<ellipse cx="256" cy="126" rx="18" ry="48" transform="rotate({ang} 256 212)" fill="{c3}" stroke="{S}" stroke-width="6"/>']
        s += [
            f'<ellipse cx="256" cy="316" rx="82" ry="74" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="212" rx="68" ry="52" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="216" rx="46" ry="30" fill="{S}"/>',
            f'<circle cx="234" cy="216" r="10" fill="{c2}"/><circle cx="278" cy="216" r="10" fill="{c2}"/>',
        ]
    elif dex == 346:  # Cradily: tall green crinoid fossil + crown of pink tentacles + yellow ring marks
        for ang in range(-70, 80, 28):
            s += [f'<ellipse cx="256" cy="108" rx="16" ry="52" transform="rotate({ang} 256 186)" fill="{c2}" stroke="{S}" stroke-width="6"/>']
        s += [
            f'<ellipse cx="256" cy="322" rx="92" ry="76" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="226" y="196" width="60" height="96" rx="26" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="186" r="56" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="192" rx="38" ry="24" fill="{S}"/>',
            f'<circle cx="236" cy="192" r="9" fill="{c3}"/><circle cx="276" cy="192" r="9" fill="{c3}"/>',
        ]
    elif dex == 347:  # Anorith: prehistoric armored shrimp + twin side-stalk eyes + feather fins
        s += [
            f'<ellipse cx="148" cy="264" rx="52" ry="22" fill="{c3}" stroke="{S}" stroke-width="6"/><ellipse cx="364" cy="264" rx="52" ry="22" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="256" cy="264" rx="94" ry="116" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="174" cy="176" r="24" fill="{c2}" stroke="{S}" stroke-width="7"/><circle cx="338" cy="176" r="24" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="174" cy="176" r="9" fill="{eye}"/><circle cx="338" cy="176" r="9" fill="{eye}"/>',
        ]
    elif dex == 348:  # Armaldo: armored cobalt prehistoric knight + yellow/red breastplate + twin claws
        s += [
            f'<polygon points="184,264 102,216 124,316 192,306" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="328,264 410,216 388,316 320,306" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="306" rx="88" ry="92" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="212,262 300,262 284,356 228,356" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="196" cy="176" r="22" fill="{c3}" stroke="{S}" stroke-width="6"/><circle cx="316" cy="176" r="22" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="256" cy="186" rx="56" ry="44" fill="{c1}" stroke="{S}" stroke-width="9"/>',
        ]
    elif dex == 349:  # Feebas: ragged tan bass + sky-blue tattered fins + wide derpy eyes
        s += [
            f'<polygon points="334,264 416,204 392,264 416,324" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="222,186 256,126 296,186" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="242" cy="264" rx="102" ry="76" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="186" cy="242" r="18" fill="#fff" stroke="{S}" stroke-width="5"/><circle cx="186" cy="242" r="6" fill="{eye}"/>',
        ]
    elif dex == 350:  # Milotic: majestic cream sea serpent + flowing crimson eyebrows + stained-glass fan tail
        s += [
            f'<path d="M138,376 C96,306 168,266 256,286 C348,306 396,246 364,174" fill="none" stroke="{c1}" stroke-width="46" stroke-linecap="round"/>',
            f'<polygon points="348,186 430,116 424,236 356,226" fill="{c3}" stroke="{c2}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M236,144 Q146,96 124,186 M276,144 Q336,96 346,162" fill="none" stroke="{c2}" stroke-width="18" stroke-linecap="round"/>',
            f'<circle cx="256" cy="166" r="46" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="236" cy="162" r="8" fill="{c2}"/><circle cx="276" cy="162" r="8" fill="{c2}"/>',
        ]
    return s
