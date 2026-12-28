"""Bespoke stylized-geometric SVG creature specs for Galar #810-#857 + Toxtricity/Sinistea/Polteageist forms."""
from __future__ import annotations
from typing import Dict, List

SPECIES_BATCH_810_857: Dict[int, dict] = {
    810: {"n": "Grookey",      "np": ("#1f381c","#84cc16","#f97316","#9a5b32","#1e293b"), "sp": ("#2c381c","#bef264","#facc15","#9a5b32","#1e293b"), "sc": 0.90},
    811: {"n": "Thwackey",     "np": ("#1d381c","#4ade80","#22c55e","#f97316","#1e293b"), "sp": ("#29381c","#a3e635","#4ade80","#facc15","#1e293b"), "sc": 0.95},
    812: {"n": "Rillaboom",    "np": ("#1c381c","#22c55e","#78350f","#9a5b32","#dc2626"), "sp": ("#24381c","#84cc16","#78350f","#ca8a3e","#dc2626"), "sc": 1.00},
    813: {"n": "Scorbunny",    "np": ("#3d2418","#f8fafc","#f97316","#facc15","#dc2626"), "sp": ("#3a2e18","#fef9c3","#facc15","#f97316","#dc2626"), "sc": 0.90},
    814: {"n": "Raboot",       "np": ("#2c2024","#334155","#dc2626","#f8fafc","#facc15"), "sp": ("#332624","#78716c","#f97316","#f8fafc","#facc15"), "sc": 0.95},
    815: {"n": "Cinderace",    "np": ("#3d1e1c","#f8fafc","#dc2626","#1e3a8a","#facc15"), "sp": ("#2c262a","#cbd5e1","#f97316","#334155","#facc15"), "sc": 1.00},
    816: {"n": "Sobble",       "np": ("#162f45","#38bdf8","#facc15","#0284c7","#1e293b"), "sp": ("#2b1e40","#c084fc","#f472b6","#7e22ce","#1e293b"), "sc": 0.90},
    817: {"n": "Drizzile",     "np": ("#162c45","#38bdf8","#22c55e","#a855f7","#1e293b"), "sp": ("#2b1e40","#a855f7","#f472b6","#22c55e","#1e293b"), "sc": 0.95},
    818: {"n": "Inteleon",     "np": ("#162845","#2563eb","#38bdf8","#facc15","#1e293b"), "sp": ("#2b1e40","#f8fafc","#ec4899","#38bdf8","#1e293b"), "sc": 1.00},
    819: {"n": "Skwovet",      "np": ("#36281c","#b4733c","#fef3c7","#78350f","#1e293b"), "sp": ("#3d2024","#dc2626","#fef3c7","#991b1b","#1e293b"), "sc": 0.90},
    820: {"n": "Greedent",     "np": ("#36261c","#9a5b32","#fef3c7","#78350f","#1e293b"), "sp": ("#3d1e22","#b91c1c","#fef3c7","#7f1d1d","#1e293b"), "sc": 0.98},
    821: {"n": "Rookidee",     "np": ("#162a45","#2563eb","#facc15","#1e293b","#dc2626"), "sp": ("#3a3014","#facc15","#f8fafc","#1e293b","#dc2626"), "sc": 0.90},
    822: {"n": "Corvisquire",  "np": ("#162645","#1d4ed8","#1e293b","#cbd5e1","#dc2626"), "sp": ("#2a2c34","#94a3b8","#1e293b","#f8fafc","#dc2626"), "sc": 0.95},
    823: {"n": "Corviknight",  "np": ("#1a1e2e","#1e293b","#334155","#dc2626","#ef4444"), "sp": ("#262934","#cbd5e1","#64748b","#dc2626","#ef4444"), "sc": 1.00},
    824: {"n": "Blipbug",      "np": ("#182a45","#3b82f6","#f97316","#facc15","#1e293b"), "sp": ("#2b1e40","#a855f7","#f97316","#facc15","#1e293b"), "sc": 0.89},
    825: {"n": "Dottler",      "np": ("#382818","#f97316","#facc15","#38bdf8","#1e293b"), "sp": ("#2b1e40","#a855f7","#facc15","#38bdf8","#1e293b"), "sc": 0.94},
    826: {"n": "Orbeetle",     "np": ("#3d1a1c","#dc2626","#1e293b","#facc15","#38bdf8"), "sp": ("#2b1a40","#7e22ce","#1e293b","#38bdf8","#facc15"), "sc": 0.99},
    827: {"n": "Nickit",       "np": ("#3d2416","#ea580c","#fef3c7","#1e293b","#22c55e"), "sp": ("#242834","#64748b","#f8fafc","#1e293b","#38bdf8"), "sc": 0.91},
    828: {"n": "Thievul",      "np": ("#3d2216","#dc2626","#1e293b","#fef3c7","#facc15"), "sp": ("#242834","#64748b","#1e293b","#f8fafc","#38bdf8"), "sc": 0.98},
    829: {"n": "Gossifleur",   "np": ("#24381c","#facc15","#22c55e","#ef4444","#1e293b"), "sp": ("#33203d","#f472b6","#22c55e","#a855f7","#1e293b"), "sc": 0.91},
    830: {"n": "Eldegoss",     "np": ("#243820","#f8fafc","#22c55e","#facc15","#1e293b"), "sp": ("#38301c","#fef08a","#4ade80","#f97316","#1e293b"), "sc": 0.96},
    831: {"n": "Wooloo",       "np": ("#2a2a32","#f8fafc","#1e293b","#cbd5e1","#facc15"), "sp": ("#1e2029","#1e293b","#f8fafc","#facc15","#fde047"), "sc": 0.92},
    832: {"n": "Dubwool",      "np": ("#2a2a32","#f8fafc","#1e293b","#94a3b8","#facc15"), "sp": ("#1e2029","#1e293b","#f8fafc","#facc15","#fde047"), "sc": 0.99},
    833: {"n": "Chewtle",      "np": ("#163242","#38bdf8","#facc15","#22c55e","#1e293b"), "sp": ("#1f381c","#4ade80","#facc15","#16a34a","#1e293b"), "sc": 0.91},
    834: {"n": "Drednaw",      "np": ("#162c42","#0284c7","#78716c","#f97316","#1e293b"), "sp": ("#1c3820","#22c55e","#78716c","#f97316","#1e293b"), "sc": 1.00},
    835: {"n": "Yamper",       "np": ("#3a3014","#facc15","#fef3c7","#9a5b32","#22c55e"), "sp": ("#3d2432","#f472b6","#fef3c7","#c48a54","#22c55e"), "sc": 0.91},
    836: {"n": "Boltund",      "np": ("#3a3014","#facc15","#1e293b","#4ade80","#22c55e"), "sp": ("#3d2614","#f59e0b","#1e293b","#4ade80","#22c55e"), "sc": 0.99},
    837: {"n": "Rolycoly",     "np": ("#1e2026","#334155","#ef4444","#1e293b","#f97316"), "sp": ("#182640","#1e3a8a","#ef4444","#1e293b","#f97316"), "sc": 0.91},
    838: {"n": "Carkol",       "np": ("#1e2026","#334155","#f97316","#ef4444","#facc15"), "sp": ("#182640","#1e3a8a","#f97316","#ef4444","#facc15"), "sc": 0.96},
    839: {"n": "Coalossal",    "np": ("#261c1c","#1e293b","#ef4444","#f97316","#facc15"), "sp": ("#18243d","#1e3a8a","#ef4444","#f97316","#facc15"), "sc": 1.00},
    840: {"n": "Applin",       "np": ("#3d1c1c","#ef4444","#22c55e","#facc15","#1e293b"), "sp": ("#1f381c","#84cc16","#22c55e","#facc15","#1e293b"), "sc": 0.90},
    841: {"n": "Flapple",      "np": ("#3d1c1c","#ef4444","#84cc16","#facc15","#1e293b"), "sp": ("#1f381c","#4ade80","#84cc16","#facc15","#1e293b"), "sc": 0.96},
    842: {"n": "Appletun",     "np": ("#22381c","#4ade80","#ef4444","#a8794b","#1e293b"), "sp": ("#2a381c","#84cc16","#4ade80","#a8794b","#1e293b"), "sc": 0.99},
    843: {"n": "Silicobra",    "np": ("#332e22","#a8a29e","#fef3c7","#78716c","#1e293b"), "sp": ("#36281c","#d4a359","#fef3c7","#9a5b32","#1e293b"), "sc": 0.92},
    844: {"n": "Sandaconda",   "np": ("#332d22","#a8a29e","#fef3c7","#57534e","#1e293b"), "sp": ("#2a3322","#84a942","#fef3c7","#57534e","#1e293b"), "sc": 0.99},
    845: {"n": "Cramorant",    "np": ("#162c45","#2563eb","#f8fafc","#facc15","#22c55e"), "sp": ("#3d2416","#f97316","#f8fafc","#facc15","#22c55e"), "sc": 0.97},
    846: {"n": "Arrokuda",     "np": ("#33261c","#9a5b32","#cbd5e1","#facc15","#ef4444"), "sp": ("#262438","#6366f1","#cbd5e1","#facc15","#ef4444"), "sc": 0.91},
    847: {"n": "Barraskewda",  "np": ("#33261c","#9a5b32","#38bdf8","#cbd5e1","#ef4444"), "sp": ("#242442","#4f46e5","#38bdf8","#cbd5e1","#ef4444"), "sc": 0.99},
    848: {"n": "Toxel",        "np": ("#2b1e40","#a855f7","#facc15","#f8fafc","#1e293b"), "sp": ("#3d1e32","#ec4899","#facc15","#f8fafc","#1e293b"), "sc": 0.91},
    849: {"n": "Toxtricity",   "np": ("#2b1c40","#7e22ce","#facc15","#38bdf8","#f8fafc"), "sp": ("#3d1c2e","#ec4899","#facc15","#38bdf8","#f8fafc"), "sc": 1.00},
    850: {"n": "Sizzlipede",   "np": ("#3d1c1c","#dc2626","#facc15","#f97316","#1e293b"), "sp": ("#3d1c26","#b91c1c","#38bdf8","#f97316","#1e293b"), "sc": 0.92},
    851: {"n": "Centiskorch",  "np": ("#3d1a1c","#dc2626","#facc15","#f97316","#1e293b"), "sp": ("#242042","#dc2626","#38bdf8","#f97316","#1e293b"), "sc": 1.00},
    852: {"n": "Clobbopus",    "np": ("#3d2416","#f97316","#f8fafc","#38bdf8","#1e293b"), "sp": ("#162c45","#38bdf8","#f8fafc","#ef4444","#1e293b"), "sc": 0.91},
    853: {"n": "Grapploct",    "np": ("#182845","#2563eb","#facc15","#f8fafc","#1e293b"), "sp": ("#3d1c1c","#dc2626","#f8fafc","#facc15","#1e293b"), "sc": 0.99},
    854: {"n": "Sinistea",     "np": ("#24223d","#7e22ce","#f8fafc","#38bdf8","#facc15"), "sp": ("#3d2236","#ec4899","#f8fafc","#a855f7","#facc15"), "sc": 0.91},
    855: {"n": "Polteageist",  "np": ("#24203d","#7e22ce","#f8fafc","#38bdf8","#facc15"), "sp": ("#3d2036","#ec4899","#f8fafc","#a855f7","#facc15"), "sc": 0.97},
    856: {"n": "Hatenna",      "np": ("#3d2434","#bae6fd","#f472b6","#f8fafc","#1e293b"), "sp": ("#3d2638","#f8fafc","#f9a8d4","#e0f2fe","#1e293b"), "sc": 0.90},
    857: {"n": "Hattrem",      "np": ("#3d2434","#bae6fd","#f472b6","#f8fafc","#1e293b"), "sp": ("#3d2638","#f8fafc","#f9a8d4","#e0f2fe","#1e293b"), "sc": 0.95},
}

REGIONAL_OVERRIDES_810_857: Dict[str, dict] = {
    "f-849-aguda":       {"np": ("#2b1c40","#7e22ce","#facc15","#f97316","#f8fafc"), "sp": ("#3d1c2e","#ec4899","#facc15","#f97316","#f8fafc")},
    "f-849-grave":       {"np": ("#1b2242","#7e22ce","#38bdf8","#0284c7","#f8fafc"), "sp": ("#331c3d","#ec4899","#38bdf8","#0284c7","#f8fafc")},
    "f-854-falsificada": {"np": ("#24223d","#7e22ce","#f8fafc","#38bdf8","#facc15"), "sp": ("#3d2236","#ec4899","#f8fafc","#a855f7","#facc15")},
    "f-854-genuina":     {"np": ("#24223d","#7e22ce","#f8fafc","#facc15","#ef4444"), "sp": ("#3d2236","#ec4899","#f8fafc","#facc15","#ef4444"), "extra_svg": '<circle cx="256" cy="368" r="14" fill="#facc15" stroke="#0f172a" stroke-width="5"/>'},
    "f-855-falsificada": {"np": ("#24203d","#7e22ce","#f8fafc","#38bdf8","#facc15"), "sp": ("#3d2036","#ec4899","#f8fafc","#a855f7","#facc15")},
    "f-855-genuina":     {"np": ("#24203d","#7e22ce","#f8fafc","#facc15","#ef4444"), "sp": ("#3d2036","#ec4899","#f8fafc","#facc15","#ef4444"), "extra_svg": '<circle cx="256" cy="368" r="14" fill="#facc15" stroke="#0f172a" stroke-width="5"/>'},
}


def build_body_810_857(dex: int, c1: str, c2: str, c3: str, eye: str) -> List[str]:
    S = "#0f172a"
    s: List[str] = []

    if dex == 810:  # Grookey: tiny cheerful monkey + orange muzzle + twin head leaves + tucked wooden stick + curled tail
        s += [
            f'<path d="M324,352 C406,348 424,274 374,244" fill="none" stroke="{c1}" stroke-width="20" stroke-linecap="round"/>',
            f'<line x1="176" y1="112" x2="336" y2="82" stroke="{c3}" stroke-width="16" stroke-linecap="round"/>',
            f'<ellipse cx="232" cy="108" rx="34" ry="18" transform="rotate(-24 232 108)" fill="#22c55e" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="282" cy="108" rx="34" ry="18" transform="rotate(24 282 108)" fill="#22c55e" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="256" cy="316" rx="72" ry="74" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="176" cy="182" r="24" fill="{c2}" stroke="{S}" stroke-width="8"/><circle cx="336" cy="182" r="24" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="196" r="64" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="218" rx="44" ry="30" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="228" cy="188" r="12" fill="{eye}"/><circle cx="284" cy="188" r="12" fill="{eye}"/>',
        ]
    elif dex == 811:  # Thwackey: energetic punk-rock chimp + spiky leafy mohawk + twin drumsticks raised in both hands
        s += [
            f'<line x1="146" y1="264" x2="84" y2="156" stroke="#9a5b32" stroke-width="16" stroke-linecap="round"/>',
            f'<line x1="366" y1="264" x2="428" y2="156" stroke="#9a5b32" stroke-width="16" stroke-linecap="round"/>',
            f'<polygon points="212,138 256,64 300,138 336,112 316,176 196,176 176,112" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="316" rx="76" ry="86" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="192" r="58" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="212" rx="38" ry="24" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="230" cy="184" r="11" fill="{eye}"/><circle cx="282" cy="184" r="11" fill="{eye}"/>',
            f'<path d="M182,286 L132,256 M330,286 L380,256" stroke="{c1}" stroke-width="24" stroke-linecap="round"/>',
        ]
    elif dex == 812:  # Rillaboom: colossal drummer gorilla + massive leafy afro mane + carved tree-stump tribal drum
        s += [
            f'<path d="M116,256 C106,104 176,68 256,68 C336,68 406,104 396,256 L362,336 L150,336 Z" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="286" rx="108" ry="88" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="176" r="58" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="222,166 248,178 228,186" fill="{eye}"/><polygon points="290,166 264,178 284,186" fill="{eye}"/>',
            f'<rect x="176" y="298" width="160" height="106" rx="20" fill="{c3}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="306" rx="78" ry="20" fill="#fef3c7" stroke="{S}" stroke-width="7"/>',
            f'<line x1="126" y1="226" x2="216" y2="302" stroke="{c3}" stroke-width="18" stroke-linecap="round"/>',
            f'<line x1="386" y1="226" x2="296" y2="302" stroke="{c3}" stroke-width="18" stroke-linecap="round"/>',
        ]
    elif dex == 813:  # Scorbunny: petite energetic white bunny + orange-tipped ears + yellow nose bandage + big kicking feet
        s += [
            f'<ellipse cx="206" cy="112" rx="22" ry="64" transform="rotate(-14 206 112)" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="306" cy="112" rx="22" ry="64" transform="rotate(14 306 112)" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="194" cy="68" r="16" fill="{c2}"/><circle cx="318" cy="68" r="16" fill="{c2}"/>',
            f'<ellipse cx="256" cy="312" rx="64" ry="74" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="256" rx="56" ry="22" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="192" r="58" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="234" y="198" width="44" height="16" rx="6" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="228" cy="184" r="12" fill="{eye}"/><circle cx="284" cy="184" r="12" fill="{eye}"/>',
            f'<ellipse cx="212" cy="396" rx="34" ry="20" fill="{c1}" stroke="{S}" stroke-width="8"/><ellipse cx="300" cy="396" rx="34" ry="20" fill="{c1}" stroke="{S}" stroke-width="8"/>',
        ]
    elif dex == 814:  # Raboot: moody ninja-hoodie rabbit + high red turtleneck collar + cool tucked hands + dark tracksuit
        s += [
            f'<ellipse cx="196" cy="116" rx="22" ry="62" transform="rotate(-24 196 116)" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="316" cy="116" rx="22" ry="62" transform="rotate(24 316 116)" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M188,246 L324,246 L342,396 L170,396 Z" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<path d="M174,232 Q256,214 338,232 L322,286 Q256,304 190,286 Z" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="196" y="322" width="120" height="32" rx="12" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="184" r="56" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="222,174 248,186 228,194" fill="{eye}"/><polygon points="290,174 264,186 284,194" fill="{eye}"/>',
            f'<rect x="234" y="142" width="44" height="14" rx="5" fill="{c2}"/>',
        ]
    elif dex == 815:  # Cinderace: sleek star-striker soccer rabbit + navy shorts + crimson jersey + blazing fireball at feet
        s += [
            f'<ellipse cx="212" cy="106" rx="20" ry="68" transform="rotate(-12 212 106)" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="300" cy="106" rx="20" ry="68" transform="rotate(12 300 106)" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="212,246 300,246 286,336 226,336" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="224,246 288,246 256,304" fill="{c2}"/>',
            f'<rect x="214" y="316" width="84" height="44" rx="14" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M232,360 L212,418 M280,360 L306,408" stroke="{c1}" stroke-width="20" stroke-linecap="round"/>',
            f'<circle cx="372" cy="382" r="34" fill="#f97316" stroke="{S}" stroke-width="8"/><circle cx="372" cy="382" r="18" fill="{eye}"/>',
            f'<circle cx="256" cy="182" r="54" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="224,142 256,118 288,142" fill="{eye}" stroke="{S}" stroke-width="6"/>',
            f'<polygon points="226,176 248,186 230,194" fill="{c2}"/><polygon points="286,176 264,186 282,194" fill="{c2}"/>',
        ]
    elif dex == 816:  # Sobble: shy tearful baby chameleon + tall upright yellow head-fin + spiral curled tail + teardrop cheeks
        s += [
            f'<path d="M312,356 C386,368 416,312 384,284 C362,268 346,296 364,312" fill="none" stroke="{c1}" stroke-width="20" stroke-linecap="round"/>',
            f'<polygon points="236,136 256,58 292,136" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="252" cy="322" rx="64" ry="66" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="252" cy="204" r="68" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="204" cy="222" r="18" fill="{c3}"/><circle cx="300" cy="222" r="18" fill="{c3}"/>',
            f'<circle cx="222" cy="196" r="16" fill="#fff" stroke="{S}" stroke-width="5"/><circle cx="222" cy="196" r="8" fill="{eye}"/>',
            f'<circle cx="282" cy="196" r="16" fill="#fff" stroke="{S}" stroke-width="5"/><circle cx="282" cy="196" r="8" fill="{eye}"/>',
        ]
    elif dex == 817:  # Drizzile: aloof emo chameleon + sweeping purple fringe crest + green glove-hands + floating water orb
        s += [
            f'<circle cx="386" cy="256" r="34" fill="{c1}" stroke="{S}" stroke-width="8" opacity="0.88"/>',
            f'<ellipse cx="246" cy="316" rx="64" ry="82" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M294,286 L346,266" stroke="{c2}" stroke-width="24" stroke-linecap="round"/>',
            f'<path d="M198,286 L154,326" stroke="{c2}" stroke-width="24" stroke-linecap="round"/>',
            f'<circle cx="246" cy="186" r="60" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M188,162 Q246,84 328,142 Q284,196 226,204 Z" fill="{c3}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<circle cx="218" cy="192" r="12" fill="{eye}"/><circle cx="276" cy="192" r="12" fill="{eye}"/>',
        ]
    elif dex == 818:  # Inteleon: tall ultra-slender spy chameleon + tuxedo cape-glider + sniper finger-gun pose + long tail
        s += [
            f'<path d="M266,368 C346,416 436,368 426,266" fill="none" stroke="{c1}" stroke-width="20" stroke-linecap="round"/>',
            f'<polygon points="212,232 132,336 206,356" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="246,126 276,58 308,136" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="256,216 206,386 306,386" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="234,232 278,232 256,356" fill="#f8fafc"/>',
            f'<path d="M292,256 L418,226" stroke="{c1}" stroke-width="18" stroke-linecap="round"/>',
            f'<circle cx="426" cy="224" r="14" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="256" cy="168" rx="46" ry="50" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="228,162 252,172 232,180" fill="{c3}"/><polygon points="284,162 260,172 280,180" fill="{c3}"/>',
        ]
    elif dex == 819:  # Skwovet: small perky squirrel + giant curled fluffy tail + stuffed cheeks
        s += [
            f'<path d="M306,348 C418,342 444,186 362,148 C312,126 304,196 342,226" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<ellipse cx="236" cy="316" rx="74" ry="72" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="236" cy="326" rx="44" ry="48" fill="{c2}"/>',
            f'<circle cx="192" cy="146" r="24" fill="{c1}" stroke="{S}" stroke-width="8"/><circle cx="280" cy="146" r="24" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="236" cy="204" r="62" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="188" cy="222" r="30" fill="{c2}" stroke="{S}" stroke-width="7"/><circle cx="284" cy="222" r="30" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="212" cy="192" r="11" fill="{eye}"/><circle cx="260" cy="192" r="11" fill="{eye}"/>',
        ]
    elif dex == 820:  # Greedent: rotund chubby greedy squirrel + pear belly + huge buck teeth + berry-stuffed bush tail
        s += [
            f'<circle cx="378" cy="242" r="76" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="386" cy="204" r="16" fill="#ef4444" stroke="{S}" stroke-width="5"/><circle cx="412" cy="246" r="16" fill="#facc15" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="236" cy="312" rx="108" ry="96" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="226" cy="322" rx="68" ry="66" fill="{c2}"/>',
            f'<circle cx="232" cy="186" r="68" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="176" cy="212" r="38" fill="{c2}" stroke="{S}" stroke-width="8"/><circle cx="288" cy="212" r="38" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="218" y="216" width="28" height="22" rx="4" fill="#fff" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="206" cy="178" r="11" fill="{eye}"/><circle cx="258" cy="178" r="11" fill="{eye}"/>',
        ]
    elif dex == 821:  # Rookidee: tiny plump chickadee + bright yellow belly + dark bandit eye-mask + fierce red eyes
        s += [
            f'<polygon points="316,326 396,356 326,368" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="252" cy="276" r="96" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M168,312 Q252,272 336,312 A96,96 0 0,1 168,312 Z" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<rect x="172" y="218" width="160" height="44" rx="20" fill="{c3}"/>',
            f'<polygon points="236,246 252,278 268,246" fill="#94a3b8" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="216" cy="238" r="13" fill="{eye}"/><circle cx="288" cy="238" r="13" fill="{eye}"/>',
        ]
    elif dex == 822:  # Corvisquire: sleek perched blue crow + swept dark head crest + spread blue wings + sharp talons
        s += [
            f'<polygon points="184,256 76,184 114,322 196,304" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="328,256 436,184 398,322 316,304" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="236,126 184,82 276,118" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="306" rx="72" ry="86" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="182" r="56" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="238,196 256,232 274,196" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<polygon points="218,172 246,184 222,192" fill="{eye}"/><polygon points="294,172 266,184 290,192" fill="{eye}"/>',
            f'<path d="M226,392 L214,420 M286,392 L298,420" stroke="{c3}" stroke-width="12" stroke-linecap="round"/>',
        ]
    elif dex == 823:  # Corviknight: towering gothic armored steel raven + massive jagged steel wings + plated breastplate
        s += [
            f'<polygon points="186,236 46,104 68,266 112,354 196,312" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="326,236 466,104 444,266 400,354 316,312" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="174,236 88,162 106,274 176,284" fill="{c2}"/>',
            f'<polygon points="338,236 424,162 406,274 336,284" fill="{c2}"/>',
            f'<polygon points="256,196 336,274 306,406 206,406 176,274" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="212,264 300,264 282,364 230,364" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="256,96 318,166 296,226 216,226 194,166" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="214,162 248,178 218,188" fill="{c3}"/><polygon points="298,162 264,178 294,188" fill="{c3}"/>',
        ]
    elif dex == 824:  # Blipbug: tiny nerdy bookworm larva + orange bow-tie collar + oversized yellow-rimmed glasses eyes
        s += [
            f'<path d="M232,126 Q204,76 176,98 M280,126 Q308,76 336,98" fill="none" stroke="{c1}" stroke-width="10" stroke-linecap="round"/>',
            f'<circle cx="316" cy="346" r="46" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="322" r="56" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="204,256 256,276 308,256 286,294 256,282 226,294" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="196" r="64" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="222" cy="196" r="26" fill="{c3}" stroke="{S}" stroke-width="7"/><circle cx="290" cy="196" r="26" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="222" cy="196" r="10" fill="{eye}"/><circle cx="290" cy="196" r="10" fill="{eye}"/>',
        ]
    elif dex == 825:  # Dottler: geometric faceted radar-cocoon pod + glowing cyan sensor lights + yellow trim edges
        s += [
            f'<polygon points="256,96 386,176 386,336 256,406 126,336 126,176" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="256,142 342,196 342,312 256,364 170,312 170,196" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<line x1="256" y1="96" x2="256" y2="406" stroke="{S}" stroke-width="8"/>',
            f'<line x1="126" y1="256" x2="386" y2="256" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="204" cy="204" r="14" fill="{c3}"/><circle cx="308" cy="204" r="14" fill="{c3}"/>',
            f'<circle cx="204" cy="308" r="14" fill="{c3}"/><circle cx="308" cy="308" r="14" fill="{c3}"/>',
            f'<rect x="218" y="242" width="76" height="28" rx="8" fill="{S}"/>',
            f'<circle cx="236" cy="256" r="8" fill="{c3}"/><circle cx="276" cy="256" r="8" fill="{c3}"/>',
        ]
    elif dex == 826:  # Orbeetle: floating UFO psychic ladybug + huge spotted crimson dome shell + sleek dark lower body
        s += [
            f'<ellipse cx="256" cy="342" rx="52" ry="68" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M108,266 C108,108 404,108 404,266 Q256,306 108,266 Z" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="176" cy="196" r="24" fill="{c3}" stroke="{S}" stroke-width="6"/><circle cx="256" cy="166" r="28" fill="{eye}" stroke="{S}" stroke-width="6"/><circle cx="336" cy="196" r="24" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<polygon points="222,292 248,304 228,312" fill="{eye}"/><polygon points="290,292 264,304 284,312" fill="{eye}"/>',
            f'<path d="M214,356 L176,336 M298,356 L336,336" stroke="{c2}" stroke-width="16" stroke-linecap="round"/>',
        ]
    elif dex == 827:  # Nickit: cute quadrupedal fox cub + dark bandit mask + huge low broom-sweeping tail
        s += [
            f'<path d="M326,346 C418,356 446,316 426,264 C396,284 366,296 336,312 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="262" cy="318" rx="88" ry="56" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="192" y="348" width="28" height="58" rx="12" fill="{c3}" stroke="{S}" stroke-width="8"/><rect x="304" y="348" width="28" height="58" rx="12" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="154,162 126,86 196,138" fill="{c1}" stroke="{S}" stroke-width="9"/><polygon points="266,162 294,86 224,138" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="210" cy="212" rx="62" ry="52" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="158" y="192" width="104" height="26" rx="12" fill="{c3}"/>',
            f'<circle cx="186" cy="205" r="10" fill="{eye}"/><circle cx="234" cy="205" r="10" fill="{eye}"/>',
            f'<ellipse cx="210" cy="242" rx="34" ry="18" fill="{c2}"/>',
        ]
    elif dex == 828:  # Thievul: tall sly gentleman-burglar fox + curling handlebar mustache + sweeping cloak-tail
        s += [
            f'<path d="M306,368 C416,386 448,266 386,184 C346,236 336,296 306,326 Z" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="196,144 166,64 236,122" fill="{c1}" stroke="{S}" stroke-width="9"/><polygon points="316,144 346,64 276,122" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="256,226 184,396 328,396" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="222,256 290,256 256,348" fill="{c3}"/>',
            f'<polygon points="256,118 318,176 284,242 228,242 194,176" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<path d="M192,216 Q226,196 256,216 Q286,196 320,216 Q296,242 256,226 Q216,242 192,216 Z" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<polygon points="220,174 246,184 226,192" fill="{eye}"/><polygon points="292,174 266,184 286,192" fill="{eye}"/>',
        ]
    elif dex == 829:  # Gossifleur: blooming 5-petal golden flower sprite + red petal skirt + curving green stem-tail
        s += [
            f'<path d="M266,356 Q348,406 388,336" fill="none" stroke="{c2}" stroke-width="20" stroke-linecap="round"/>',
            f'<circle cx="256" cy="116" r="46" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="176" cy="176" r="46" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="336" cy="176" r="46" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="204" cy="256" r="44" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="308" cy="256" r="44" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="256,266 176,374 336,374" fill="{c3}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="196" r="52" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="236" cy="192" r="10" fill="{eye}"/><circle cx="276" cy="192" r="10" fill="{eye}"/>',
        ]
    elif dex == 830:  # Eldegoss: floating giant scalloped white cotton-dandelion cloud + golden cotton seeds + emerald calyx
        s += [
            f'<circle cx="152" cy="196" r="64" fill="{c1}" stroke="{S}" stroke-width="9"/><circle cx="360" cy="196" r="64" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="204" cy="136" r="64" fill="{c1}" stroke="{S}" stroke-width="9"/><circle cx="308" cy="136" r="64" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="186" r="96" fill="{c1}"/>',
            f'<circle cx="186" cy="166" r="16" fill="{c3}"/><circle cx="256" cy="126" r="18" fill="{c3}"/><circle cx="326" cy="166" r="16" fill="{c3}"/>',
            f'<polygon points="256,264 186,396 326,396" fill="{c2}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="264" r="52" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="236" cy="262" r="10" fill="{eye}"/><circle cx="276" cy="262" r="10" fill="{eye}"/>',
        ]
    elif dex == 831:  # Wooloo: rolling wool-ball sheep + twin braided white pigtails + tiny hooves + yellow eyes
        s += [
            f'<circle cx="164" cy="236" r="58" fill="{c1}" stroke="{S}" stroke-width="9"/><circle cx="348" cy="236" r="58" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="204" cy="176" r="56" fill="{c1}" stroke="{S}" stroke-width="9"/><circle cx="308" cy="176" r="56" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="264" r="108" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="206" y="362" width="26" height="44" rx="10" fill="{c2}" stroke="{S}" stroke-width="7"/><rect x="280" y="362" width="26" height="44" rx="10" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="264" r="58" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="176" cy="296" rx="20" ry="38" transform="rotate(24 176 296)" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="336" cy="296" rx="20" ry="38" transform="rotate(-24 336 296)" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="232" cy="256" rx="13" ry="9" fill="{eye}"/><ellipse cx="280" cy="256" rx="13" ry="9" fill="{eye}"/>',
        ]
    elif dex == 832:  # Dubwool: majestic horned ram + sweeping double-curled spiral gray horns + proud dark fleece coat
        s += [
            f'<path d="M188,162 C96,104 64,216 126,256 C164,274 186,232 162,206" fill="none" stroke="{c3}" stroke-width="26" stroke-linecap="round"/>',
            f'<path d="M324,162 C416,104 448,216 386,256 C348,274 326,232 350,206" fill="none" stroke="{c3}" stroke-width="26" stroke-linecap="round"/>',
            f'<ellipse cx="256" cy="316" rx="108" ry="82" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M156,284 Q206,246 256,284 Q306,246 356,284 L344,344 Q256,374 168,344 Z" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="186" r="64" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="136" rx="52" ry="26" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="202" y="378" width="30" height="42" rx="10" fill="{c2}" stroke="{S}" stroke-width="8"/><rect x="280" y="378" width="30" height="42" rx="10" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="228" cy="186" rx="13" ry="9" fill="{eye}"/><ellipse cx="284" cy="186" rx="13" ry="9" fill="{eye}"/>',
        ]
    elif dex == 833:  # Chewtle: top-heavy baby snapping turtle + giant blue head + tall yellow rock-horn + protruding buck-tooth
        s += [
            f'<ellipse cx="322" cy="316" rx="74" ry="58" fill="{c3}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="186,142 204,76 232,142" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="204" cy="222" r="88" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M126,256 Q204,316 282,256 Z" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="188,256 204,228 220,256" fill="#fff" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="176" cy="196" r="14" fill="{eye}"/><circle cx="236" cy="196" r="14" fill="{eye}"/>',
            f'<rect x="242" y="356" width="32" height="52" rx="12" fill="{c1}" stroke="{S}" stroke-width="8"/><rect x="332" y="356" width="32" height="52" rx="12" fill="{c1}" stroke="{S}" stroke-width="8"/>',
        ]
    elif dex == 834:  # Drednaw: armored behemoth snapping turtle + craggy layered rock-fortress shell + serrated orange jaws
        s += [
            f'<polygon points="196,242 256,142 336,158 416,242 396,356 216,356" fill="{c2}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="246,162 296,196 356,184 374,264 236,264" fill="#57534e" stroke="{S}" stroke-width="7"/>',
            f'<rect x="216" y="346" width="44" height="68" rx="14" fill="{c1}" stroke="{S}" stroke-width="9"/><rect x="336" y="346" width="44" height="68" rx="14" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="164" cy="242" rx="76" ry="56" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="88,256 122,226 146,256 176,226 212,256 196,296 106,296" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="156,186 142,136 184,176" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="148" cy="218" r="12" fill="{eye}"/>',
        ]
    elif dex == 835:  # Yamper: chubby joyful corgi pup + oversized ears + yellow lightning-ruff + bolt tail + big green eyes
        s += [
            f'<polygon points="342,306 396,266 378,312 426,288 366,348" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="264" cy="316" rx="92" ry="62" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M226,256 Q278,242 332,276 L316,326 Q256,312 226,256 Z" fill="{c3}"/>',
            f'<polygon points="156,162 126,76 206,136" fill="{c1}" stroke="{S}" stroke-width="9"/><polygon points="274,162 304,76 224,136" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="216" cy="264" rx="76" ry="28" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="216" cy="196" r="64" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="216" cy="218" rx="44" ry="28" fill="{c2}"/>',
            f'<circle cx="192" cy="192" r="14" fill="{eye}" stroke="{S}" stroke-width="4"/><circle cx="240" cy="192" r="14" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            f'<rect x="196" y="356" width="28" height="48" rx="12" fill="{c2}" stroke="{S}" stroke-width="8"/><rect x="304" y="356" width="28" height="48" rx="12" fill="{c2}" stroke="{S}" stroke-width="8"/>',
        ]
    elif dex == 836:  # Boltund: sleek high-speed electric greyhound + glowing lime speed-stripes + streamlined sprinting hound
        s += [
            f'<polygon points="346,276 426,216 402,268 446,242 368,316" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="268" cy="296" rx="108" ry="52" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M206,284 L344,284" stroke="{c3}" stroke-width="18" stroke-linecap="round"/>',
            f'<path d="M196,336 L166,416 M236,336 L226,416 M324,336 L346,416 M356,332 L386,412" stroke="{c2}" stroke-width="20" stroke-linecap="round"/>',
            f'<polygon points="154,158 134,76 196,136" fill="{c2}" stroke="{S}" stroke-width="8"/><polygon points="226,158 248,76 196,136" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="116,204 196,148 256,196 226,256 146,242" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="156,188 186,198 162,208" fill="{eye}"/>',
        ]
    elif dex == 837:  # Rolycoly: jagged coal boulder balanced atop single spinning rocky wheel + blazing red cyclops eye
        s += [
            f'<circle cx="256" cy="364" r="52" fill="{c3}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="364" r="22" fill="{c1}" stroke="{S}" stroke-width="6"/>',
            f'<polygon points="256,96 356,156 382,276 316,342 196,342 130,276 156,156" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="236" r="44" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="236" r="22" fill="{eye}"/><circle cx="256" cy="236" r="9" fill="#fff"/>',
        ]
    elif dex == 838:  # Carkol: rolling minecart-coal monster + 4 stone wheels + blazing heaped coal pyramid on back
        s += [
            f'<polygon points="152,206 206,108 256,148 306,108 360,206" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="196,206 256,128 316,206" fill="{c3}"/>',
            f'<polygon points="108,204 404,204 374,344 138,344" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<circle cx="164" cy="368" r="38" fill="{c1}" stroke="{S}" stroke-width="9"/><circle cx="164" cy="368" r="14" fill="{c2}"/>',
            f'<circle cx="348" cy="368" r="38" fill="{c1}" stroke="{S}" stroke-width="9"/><circle cx="348" cy="368" r="14" fill="{c2}"/>',
            f'<polygon points="186,256 226,272 192,284" fill="{eye}"/><polygon points="326,256 286,272 320,284" fill="{eye}"/>',
        ]
    elif dex == 839:  # Coalossal: towering volcanic kaiju golem + glowing magma mountain on back + furnace chest + fists
        s += [
            f'<polygon points="146,184 206,68 256,118 306,68 366,184" fill="{c2}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="188,184 256,92 324,184" fill="{c3}"/>',
            f'<circle cx="96" cy="296" r="48" fill="{c1}" stroke="{S}" stroke-width="10"/><circle cx="416" cy="296" r="48" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="154,186 358,186 378,396 134,396" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="204,284 308,284 286,356 226,356" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<line x1="216" y1="308" x2="296" y2="308" stroke="{c1}" stroke-width="10"/><line x1="222" y1="332" x2="290" y2="332" stroke="{c1}" stroke-width="10"/>',
            f'<polygon points="204,222 246,238 212,248" fill="{eye}"/><polygon points="308,222 266,238 300,248" fill="{eye}"/>',
        ]
    elif dex == 840:  # Applin: glossy red apple + twin cute wyrm eyestalks peeking out top stem + leaf + worm tail
        s += [
            f'<path d="M236,162 L212,96 M276,162 L300,96" stroke="{c2}" stroke-width="16" stroke-linecap="round"/>',
            f'<circle cx="212" cy="94" r="22" fill="{c3}" stroke="{S}" stroke-width="7"/><circle cx="212" cy="94" r="9" fill="{eye}"/>',
            f'<circle cx="300" cy="94" r="22" fill="{c3}" stroke="{S}" stroke-width="7"/><circle cx="300" cy="94" r="9" fill="{eye}"/>',
            f'<ellipse cx="332" cy="144" rx="44" ry="20" transform="rotate(-22 332 144)" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M256,164 C172,144 128,218 148,306 C164,376 222,404 256,386 C290,404 348,376 364,306 C384,218 340,144 256,164 Z" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M276,386 Q326,418 358,386" fill="none" stroke="{c2}" stroke-width="18" stroke-linecap="round"/>',
            f'<ellipse cx="204" cy="236" rx="18" ry="34" transform="rotate(-14 204 236)" fill="#fff" opacity="0.35"/>',
        ]
    elif dex == 841:  # Flapple: winged sour-apple mini-dragon flying aloft with split red apple-peel wings + apple-skin cap
        s += [
            f'<path d="M214,256 C126,136 52,186 78,296 C108,354 176,342 214,288 Z" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<path d="M298,256 C386,136 460,186 434,296 C404,354 336,342 298,288 Z" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<ellipse cx="144" cy="256" rx="46" ry="36" fill="#fef3c7"/><ellipse cx="368" cy="256" rx="46" ry="36" fill="#fef3c7"/>',
            f'<path d="M256,168 C216,226 216,326 256,396 C296,326 296,226 256,168 Z" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M204,174 C204,104 308,104 308,174 Z" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="232" cy="196" r="14" fill="{c3}" stroke="{S}" stroke-width="5"/><circle cx="232" cy="196" r="6" fill="{eye}"/>',
            f'<circle cx="280" cy="196" r="14" fill="{c3}" stroke="{S}" stroke-width="5"/><circle cx="280" cy="196" r="6" fill="{eye}"/>',
        ]
    elif dex == 842:  # Appletun: plump cozy apple-pie tortoise-dragon + lattice crust dome + floppy red apple-peel ears
        s += [
            f'<ellipse cx="268" cy="264" rx="132" ry="96" fill="{c3}" stroke="{S}" stroke-width="10"/>',
            f'<line x1="168" y1="216" x2="368" y2="296" stroke="{S}" stroke-width="8"/><line x1="168" y1="296" x2="368" y2="216" stroke="{S}" stroke-width="8"/>',
            f'<line x1="216" y1="184" x2="316" y2="334" stroke="{S}" stroke-width="8"/><line x1="316" y1="184" x2="216" y2="334" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="268" cy="342" rx="116" ry="48" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="176" y="364" width="38" height="48" rx="14" fill="{c1}" stroke="{S}" stroke-width="8"/><rect x="322" y="364" width="38" height="48" rx="14" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="152" cy="276" r="56" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="116" cy="242" rx="34" ry="52" transform="rotate(24 116 242)" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="188" cy="242" rx="34" ry="52" transform="rotate(-24 188 242)" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="152" cy="288" r="10" fill="{eye}"/>',
        ]
    elif dex == 843:  # Silicobra: slender burrowing baby sand-snake + S-curved banded tail + puffed sand-pouch collar
        s += [
            f'<path d="M126,374 C126,316 246,356 268,312 C292,268 386,336 416,284" fill="none" stroke="{c1}" stroke-width="38" stroke-linecap="round"/>',
            f'<path d="M176,342 L188,368 M276,304 L298,322 M366,296 L384,316" stroke="{c3}" stroke-width="12"/>',
            f'<ellipse cx="222" cy="246" rx="76" ry="48" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="212" cy="186" rx="64" ry="46" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="212" cy="206" rx="46" ry="22" fill="{c2}"/>',
            f'<circle cx="176" cy="184" r="10" fill="{S}"/><circle cx="204" cy="184" r="10" fill="{S}"/>',
            f'<circle cx="238" cy="176" r="11" fill="{eye}"/>',
        ]
    elif dex == 844:  # Sandaconda: massive triple-coiled tornado-tyre cobra + chevron tread bands + cannon-vent hood
        s += [
            f'<circle cx="256" cy="264" r="142" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="264" r="102" fill="none" stroke="{c3}" stroke-width="24" stroke-dasharray="34 24"/>',
            f'<circle cx="256" cy="264" r="76" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="256,142 332,226 304,312 208,312 180,226" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<circle cx="226" cy="256" r="16" fill="{S}"/><circle cx="286" cy="256" r="16" fill="{S}"/>',
            f'<polygon points="212,212 246,226 218,236" fill="{eye}"/><polygon points="300,212 266,226 294,236" fill="{eye}"/>',
        ]
    elif dex == 845:  # Cramorant: goofy blue cormorant + wide yellow beak + derpy green eyes
        s += [
            f'<ellipse cx="256" cy="316" rx="88" ry="86" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="234" y="162" width="44" height="96" rx="20" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="156" r="54" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="276,148 396,176 276,196" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="242" cy="148" r="14" fill="{eye}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 846:  # Arrokuda: sleek slender dart-fish + pointed snout + silver belly + spinning yellow-trimmed tail
        s += [
            f'<polygon points="336,256 426,196 404,256 426,316" fill="{c3}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M94,256 Q204,186 356,246 L356,266 Q204,326 94,256 Z" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<path d="M126,264 Q226,304 336,266 L336,256 L126,256 Z" fill="{c2}"/>',
            f'<circle cx="176" cy="242" r="16" fill="{eye}" stroke="{S}" stroke-width="5"/><circle cx="176" cy="242" r="6" fill="{S}"/>',
        ]
    elif dex == 847:  # Barraskewda: razor-fast missile barracuda + serrated underbite jaw + cyan stripes + twin propeller tail
        s += [
            f'<ellipse cx="426" cy="216" rx="22" ry="54" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="426" cy="296" rx="22" ry="54" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="416" cy="256" r="20" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="56,256 176,184 404,226 404,286 176,328" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<path d="M196,216 L366,236 M196,256 L366,256" stroke="{c2}" stroke-width="16" stroke-linecap="round"/>',
            f'<polygon points="74,268 148,274 134,306 94,296" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="148,226 184,238 156,248" fill="{eye}"/>',
        ]
    elif dex == 848:  # Toxel: grumpy sitting baby punk-lizard + oversized purple head + yellow curl + white diaper body
        s += [
            f'<path d="M256,126 Q236,72 282,78 Q298,108 268,126" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="336" rx="84" ry="64" fill="{c3}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="196" y="368" width="34" height="44" rx="14" fill="{c1}" stroke="{S}" stroke-width="8"/><rect x="282" y="368" width="34" height="44" rx="14" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="206" r="76" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="222" cy="204" r="14" fill="{c2}" stroke="{S}" stroke-width="4"/><circle cx="222" cy="204" r="6" fill="{eye}"/>',
            f'<circle cx="290" cy="204" r="14" fill="{c2}" stroke="{S}" stroke-width="4"/><circle cx="290" cy="204" r="6" fill="{eye}"/>',
            f'<path d="M234,242 Q256,226 278,242" fill="none" stroke="{S}" stroke-width="7" stroke-linecap="round"/>',
        ]
    elif dex == 849:  # Toxtricity: rocking punk-guitarist lizard + tall jagged lightning mohawk + protruding chest bass spikes
        s += [
            f'<polygon points="222,148 206,74 246,118 256,58 274,118 312,82 290,148" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="184,264 96,216 126,304 196,308" fill="{c1}" stroke="{S}" stroke-width="9"/><polygon points="328,264 416,216 386,304 316,308" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="256,218 336,274 312,406 200,406 176,274" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<rect x="206" y="254" width="100" height="86" rx="14" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<line x1="206" y1="278" x2="306" y2="278" stroke="{S}" stroke-width="7"/><line x1="206" y1="302" x2="306" y2="302" stroke="{S}" stroke-width="7"/><line x1="206" y1="324" x2="306" y2="324" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="176" r="56" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="218,168 248,180 224,188" fill="{eye}"/><polygon points="294,168 264,180 288,188" fill="{eye}"/>',
        ]
    elif dex == 850:  # Sizzlipede: low undulating horizontal baby centipede + glowing yellow heat-vents + little orange legs
        s += [
            f'<path d="M96,316 Q176,246 256,316 Q336,386 416,306" fill="none" stroke="{c1}" stroke-width="64" stroke-linecap="round"/>',
            f'<circle cx="176" cy="284" r="18" fill="{c2}" stroke="{S}" stroke-width="6"/><circle cx="256" cy="316" r="18" fill="{c2}" stroke="{S}" stroke-width="6"/><circle cx="336" cy="336" r="18" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<path d="M164,336 L154,376 M244,356 L238,396 M326,368 L334,406" stroke="{c3}" stroke-width="14" stroke-linecap="round"/>',
            f'<circle cx="116" cy="296" r="46" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M74,284 Q56,262 68,242 M74,312 Q54,328 66,348" fill="none" stroke="{c2}" stroke-width="12" stroke-linecap="round"/>',
            f'<circle cx="106" cy="284" r="10" fill="{c2}"/>',
        ]
    elif dex == 851:  # Centiskorch: towering S-rearing radiator centipede + glowing yellow radiator plates + blazing mustache
        s += [
            f'<path d="M164,396 C96,344 126,246 256,246 C366,246 396,356 326,396" fill="none" stroke="{c1}" stroke-width="66" stroke-linecap="round"/>',
            f'<path d="M256,256 C256,196 256,176 256,156" stroke="{c1}" stroke-width="74" stroke-linecap="round"/>',
            f'<rect x="218" y="218" width="76" height="24" rx="10" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<rect x="218" y="264" width="76" height="24" rx="10" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<rect x="218" y="310" width="76" height="24" rx="10" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<path d="M256,176 Q146,226 76,176 Q146,156 256,166 Q366,156 436,176 Q366,226 256,176 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="142" r="56" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="218,134 248,146 226,154" fill="{c2}"/><polygon points="294,134 264,146 286,154" fill="{c2}"/>',
        ]
    elif dex == 852:  # Clobbopus: scrappy orange baby octopus + white bib + raised boxing-glove tentacles + pale blue suction pads
        s += [
            f'<path d="M196,296 C126,296 96,226 132,196" fill="none" stroke="{c1}" stroke-width="34" stroke-linecap="round"/>',
            f'<path d="M316,296 C386,296 416,226 380,196" fill="none" stroke="{c1}" stroke-width="34" stroke-linecap="round"/>',
            f'<circle cx="132" cy="196" r="24" fill="{c3}" stroke="{S}" stroke-width="7"/><circle cx="380" cy="196" r="24" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<path d="M214,322 Q186,386 156,396 M298,322 Q326,386 356,396" fill="none" stroke="{c1}" stroke-width="32" stroke-linecap="round"/>',
            f'<circle cx="256" cy="242" r="96" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M174,284 Q256,336 338,284 L316,326 Q256,356 196,326 Z" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="222" cy="222" r="20" fill="#fff" stroke="{S}" stroke-width="6"/><circle cx="222" cy="222" r="9" fill="{eye}"/>',
            f'<circle cx="290" cy="222" r="20" fill="#fff" stroke="{S}" stroke-width="6"/><circle cx="290" cy="222" r="9" fill="{eye}"/>',
        ]
    elif dex == 853:  # Grapploct: muscular jiu-jitsu warrior octopus + wrestling mask brow + crossed yellow judo-belt arms
        s += [
            f'<path d="M196,336 Q132,396 96,386 M316,336 Q380,396 416,386 M226,356 L206,418 M286,356 L306,418" fill="none" stroke="{c1}" stroke-width="34" stroke-linecap="round"/>',
            f'<ellipse cx="256" cy="296" rx="96" ry="74" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="164" y="274" width="184" height="36" rx="12" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="144" cy="284" r="36" fill="{c1}" stroke="{S}" stroke-width="9"/><circle cx="368" cy="284" r="36" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="176" rx="82" ry="76" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M182,162 L256,196 L330,162 L318,214 L256,226 L194,214 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="212,184 246,196 220,206" fill="{eye}"/><polygon points="300,184 266,196 292,206" fill="{eye}"/>',
        ]
    elif dex == 854:  # Sinistea: delicate antique porcelain teacup + cyan rim + playful purple ghost-tea head peeking out
        s += [
            f'<path d="M332,264 C404,264 404,336 322,336" fill="none" stroke="{c2}" stroke-width="22" stroke-linecap="round"/>',
            f'<path d="M256,216 C206,184 204,116 256,96 C308,116 306,184 256,216 Z" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M156,224 L356,224 L322,368 L190,368 Z" fill="{c2}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<rect x="166" y="246" width="180" height="26" rx="8" fill="{c3}"/>',
            f'<circle cx="234" cy="158" r="13" fill="{eye}" stroke="{S}" stroke-width="4"/><circle cx="278" cy="158" r="13" fill="{eye}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 855:  # Polteageist: plump haunted baroque teapot + curved spout + floating tilted lid + tall waving ghost
        s += [
            f'<path d="M156,316 Q92,306 78,242 L114,232 Q122,272 164,278" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M352,256 C428,246 428,348 348,344" fill="none" stroke="{c2}" stroke-width="22" stroke-linecap="round"/>',
            f'<path d="M256,226 C188,204 186,126 256,104 C326,126 324,204 256,226 Z" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M206,176 Q154,156 142,192 M306,176 Q358,156 370,192" fill="none" stroke="{c1}" stroke-width="20" stroke-linecap="round"/>',
            f'<g transform="rotate(-18 256 92)"><ellipse cx="256" cy="96" rx="68" ry="22" fill="{c2}" stroke="{S}" stroke-width="8"/><circle cx="256" cy="72" r="14" fill="{c3}" stroke="{S}" stroke-width="6"/></g>',
            f'<ellipse cx="256" cy="304" rx="108" ry="74" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M164,304 Q256,336 348,304" fill="none" stroke="{c3}" stroke-width="16"/>',
            f'<circle cx="232" cy="162" r="13" fill="{eye}" stroke="{S}" stroke-width="4"/><circle cx="280" cy="162" r="13" fill="{eye}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 856:  # Hatenna: tiny petite fairy-hat sprite + wide pastel-blue witch-cap dome + curled pink teardrop tip
        s += [
            f'<path d="M256,144 C226,96 266,58 316,74 C296,104 286,126 276,148 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="316" rx="66" ry="62" fill="{c3}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M126,286 C126,156 386,156 386,286 Q256,326 126,286 Z" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="232" cy="318" r="11" fill="{eye}"/><circle cx="280" cy="318" r="11" fill="{eye}"/>',
            f'<ellipse cx="222" cy="382" rx="22" ry="14" fill="{c2}" stroke="{S}" stroke-width="7"/><ellipse cx="290" cy="382" rx="22" ry="14" fill="{c2}" stroke="{S}" stroke-width="7"/>',
        ]
    elif dex == 857:  # Hattrem: graceful braided fairy-girl + rounded blue beret + twin long pink swinging braid-fists + white dress
        s += [
            f'<path d="M196,176 C126,196 86,276 112,336" fill="none" stroke="{c2}" stroke-width="28" stroke-linecap="round"/>',
            f'<path d="M316,176 C386,196 426,276 400,336" fill="none" stroke="{c2}" stroke-width="28" stroke-linecap="round"/>',
            f'<circle cx="112" cy="336" r="24" fill="{c2}" stroke="{S}" stroke-width="8"/><circle cx="400" cy="336" r="24" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="256,236 168,386 344,386" fill="{c3}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="186" rx="62" ry="54" fill="{c3}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M168,186 C168,98 344,98 344,186 Q256,214 168,186 Z" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="232" cy="212" r="11" fill="{eye}"/><circle cx="280" cy="212" r="11" fill="{eye}"/>',
            f'<path d="M232,386 L226,420 M280,386 L286,420" stroke="{c1}" stroke-width="16" stroke-linecap="round"/>',
        ]

    return [x for x in s if x]
