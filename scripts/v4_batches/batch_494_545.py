"""Bespoke stylized-geometric SVG creature specs for Unova #494-#545 + Hisui Samurott / Unfezant forms."""
from __future__ import annotations
from typing import Dict, List

SPECIES_BATCH_494_545: Dict[int, dict] = {
    494: {"n": "Victini",    "np": ("#3d2414","#fef3c7","#f97316","#ef4444","#38bdf8"), "sp": ("#3d1e20","#f8fafc","#ef4444","#f97316","#38bdf8"), "sc": 0.91},
    495: {"n": "Snivy",      "np": ("#1c3820","#22c55e","#fef08a","#facc15","#dc2626"), "sp": ("#163834","#14b8a6","#fef08a","#facc15","#dc2626"), "sc": 0.90},
    496: {"n": "Servine",    "np": ("#1c3820","#22c55e","#fef08a","#facc15","#dc2626"), "sp": ("#163834","#0d9488","#fef08a","#facc15","#dc2626"), "sc": 0.95},
    497: {"n": "Serperior",  "np": ("#1a3820","#16a34a","#fef3c7","#facc15","#dc2626"), "sp": ("#163834","#0f766e","#fef3c7","#facc15","#dc2626"), "sc": 1.00},
    498: {"n": "Tepig",      "np": ("#3d2216","#f97316","#1e293b","#facc15","#ef4444"), "sp": ("#3a3014","#facc15","#1e293b","#f97316","#ef4444"), "sc": 0.90},
    499: {"n": "Pignite",    "np": ("#3d2016","#ea580c","#1e293b","#facc15","#ef4444"), "sp": ("#3a2c14","#eab308","#1e293b","#f97316","#ef4444"), "sc": 0.96},
    500: {"n": "Emboar",     "np": ("#3d1a16","#dc2626","#f97316","#facc15","#1e293b"), "sp": ("#182845","#2563eb","#38bdf8","#facc15","#1e293b"), "sc": 1.00},
    501: {"n": "Oshawott",   "np": ("#162d42","#f8fafc","#38bdf8","#facc15","#1e293b"), "sp": ("#163642","#f8fafc","#22d3ee","#facc15","#1e293b"), "sc": 0.90},
    502: {"n": "Dewott",     "np": ("#162a45","#38bdf8","#1e3a8a","#fef3c7","#1e293b"), "sp": ("#241f45","#6366f1","#312e81","#fef3c7","#1e293b"), "sc": 0.95},
    503: {"n": "Samurott",   "np": ("#162645","#1d4ed8","#f8fafc","#fef3c7","#1e293b"), "sp": ("#222045","#4338ca","#f8fafc","#fef3c7","#1e293b"), "sc": 1.00},
    504: {"n": "Patrat",     "np": ("#36281c","#b4733c","#fef3c7","#ef4444","#facc15"), "sp": ("#382c1c","#ca8a3e","#fef3c7","#38bdf8","#facc15"), "sc": 0.90},
    505: {"n": "Watchog",    "np": ("#38221c","#b91c1c","#facc15","#1e293b","#ef4444"), "sp": ("#351e38","#a855f7","#facc15","#1e293b","#38bdf8"), "sc": 0.97},
    506: {"n": "Lillipup",   "np": ("#36281c","#c48a54","#fef3c7","#334155","#1e293b"), "sp": ("#3a301a","#eab308","#fef9c3","#475569","#1e293b"), "sc": 0.90},
    507: {"n": "Herdier",    "np": ("#332820","#c48a54","#334155","#fef3c7","#1e293b"), "sp": ("#382e1a","#d4a359","#1e3a8a","#fef3c7","#1e293b"), "sc": 0.95},
    508: {"n": "Stoutland",  "np": ("#332820","#fef3c7","#c48a54","#334155","#1e293b"), "sp": ("#382f1a","#fef08a","#ca8a3e","#1e3a8a","#1e293b"), "sc": 1.00},
    509: {"n": "Purrloin",   "np": ("#2d1e40","#7e22ce","#fef3c7","#22c55e","#1e293b"), "sp": ("#1a2645","#2563eb","#fef3c7","#facc15","#1e293b"), "sc": 0.91},
    510: {"n": "Liepard",    "np": ("#2b1c40","#7e22ce","#facc15","#ec4899","#22c55e"), "sp": ("#3d1c26","#be123c","#facc15","#f472b6","#22c55e"), "sc": 0.98},
    511: {"n": "Pansage",    "np": ("#1c3820","#22c55e","#fef3c7","#4ade80","#1e293b"), "sp": ("#1f3822","#84cc16","#fef3c7","#bbf7d0","#1e293b"), "sc": 0.91},
    512: {"n": "Simisage",   "np": ("#1b3820","#16a34a","#fef3c7","#4ade80","#1e293b"), "sp": ("#1f3822","#65a30d","#fef3c7","#86efac","#1e293b"), "sc": 0.98},
    513: {"n": "Pansear",    "np": ("#3d1c1c","#ef4444","#fef3c7","#f97316","#1e293b"), "sp": ("#3d1e28","#f43f5e","#fef3c7","#fb923c","#1e293b"), "sc": 0.91},
    514: {"n": "Simisear",   "np": ("#3d1a1c","#dc2626","#fef3c7","#f97316","#1e293b"), "sp": ("#3d1c28","#e11d48","#fef3c7","#fb923c","#1e293b"), "sc": 0.98},
    515: {"n": "Panpour",    "np": ("#162e42","#38bdf8","#fef3c7","#bae6fd","#1e293b"), "sp": ("#163642","#22d3ee","#fef3c7","#e0f2fe","#1e293b"), "sc": 0.91},
    516: {"n": "Simipour",   "np": ("#162c45","#0ea5e9","#fef3c7","#7dd3fc","#1e293b"), "sp": ("#163642","#06b6d4","#fef3c7","#bae6fd","#1e293b"), "sc": 0.98},
    517: {"n": "Munna",      "np": ("#3d2434","#f9a8d4","#f43f5e","#a855f7","#dc2626"), "sp": ("#3a3118","#fde047","#22c55e","#84cc16","#dc2626"), "sc": 0.91},
    518: {"n": "Musharna",   "np": ("#38203a","#f472b6","#c084fc","#f8fafc","#1e293b"), "sp": ("#261e45","#a855f7","#60a5fa","#f8fafc","#1e293b"), "sc": 0.98},
    519: {"n": "Pidove",     "np": ("#242833","#94a3b8","#f8fafc","#f472b6","#facc15"), "sp": ("#24332a","#86efac","#f8fafc","#f472b6","#facc15"), "sc": 0.90},
    520: {"n": "Tranquill",  "np": ("#242936","#64748b","#f8fafc","#22c55e","#facc15"), "sp": ("#22362a","#4ade80","#f8fafc","#a855f7","#facc15"), "sc": 0.95},
    521: {"n": "Unfezant",   "np": ("#222933","#475569","#22c55e","#ec4899","#facc15"), "sp": ("#263322","#65a30d","#facc15","#ec4899","#f8fafc"), "sc": 1.00},
    522: {"n": "Blitzle",    "np": ("#1e222e","#1e293b","#f8fafc","#38bdf8","#facc15"), "sp": ("#222042","#312e81","#f8fafc","#38bdf8","#facc15"), "sc": 0.92},
    523: {"n": "Zebstrika",  "np": ("#1c202e","#1e293b","#f8fafc","#facc15","#38bdf8"), "sp": ("#241d42","#312e81","#f8fafc","#facc15","#38bdf8"), "sc": 0.99},
    524: {"n": "Roggenrola", "np": ("#1e2840","#334155","#f97316","#facc15","#1e293b"), "sp": ("#2c1e40","#581c87","#facc15","#fde047","#1e293b"), "sc": 0.91},
    525: {"n": "Boldore",    "np": ("#1c2640","#1e3a8a","#f97316","#fb923c","#1e293b"), "sp": ("#261c42","#312e81","#38bdf8","#67e8f9","#1e293b"), "sc": 0.96},
    526: {"n": "Gigalith",   "np": ("#1a2442","#1e3a8a","#ef4444","#f97316","#facc15"), "sp": ("#182d45","#0f766e","#38bdf8","#67e8f9","#facc15"), "sc": 1.00},
    527: {"n": "Woobat",     "np": ("#182d45","#38bdf8","#1e293b","#f472b6","#f8fafc"), "sp": ("#1f3820","#4ade80","#1e293b","#f472b6","#f8fafc"), "sc": 0.91},
    528: {"n": "Swoobat",    "np": ("#182c45","#38bdf8","#facc15","#f472b6","#1e293b"), "sp": ("#2b3818","#a3e635","#facc15","#f472b6","#1e293b"), "sc": 0.97},
    529: {"n": "Drilbur",    "np": ("#242836","#334155","#38bdf8","#cbd5e1","#1e293b"), "sp": ("#2e1e3d","#6b21a8","#f472b6","#cbd5e1","#1e293b"), "sc": 0.91},
    530: {"n": "Excadrill",  "np": ("#2c2224","#57534e","#dc2626","#cbd5e1","#1e293b"), "sp": ("#362038","#7e22ce","#f43f5e","#e2e8f0","#1e293b"), "sc": 1.00},
    531: {"n": "Audino",     "np": ("#3d2432","#f9a8d4","#fef3c7","#38bdf8","#1e293b"), "sp": ("#352040","#c084fc","#fef3c7","#38bdf8","#1e293b"), "sc": 0.96},
    532: {"n": "Timburr",    "np": ("#332820","#cbd5e1","#a16236","#f472b6","#1e293b"), "sp": ("#382c1c","#fde68a","#92400e","#f472b6","#1e293b"), "sc": 0.91},
    533: {"n": "Gurdurr",    "np": ("#302626","#cbd5e1","#94a3b8","#f43f5e","#1e293b"), "sp": ("#382c1c","#fde68a","#94a3b8","#f43f5e","#1e293b"), "sc": 0.96},
    534: {"n": "Conkeldurr", "np": ("#332620","#a8794b","#94a3b8","#f43f5e","#1e293b"), "sp": ("#3d241c","#ea580c","#94a3b8","#f472b6","#1e293b"), "sc": 1.00},
    535: {"n": "Tympole",    "np": ("#182d42","#fef3c7","#38bdf8","#1e293b","#facc15"), "sp": ("#383118","#fef08a","#f59e0b","#1e293b","#f97316"), "sc": 0.90},
    536: {"n": "Palpitoad",  "np": ("#162c45","#38bdf8","#1e3a8a","#fef3c7","#facc15"), "sp": ("#163834","#2dd4bf","#0f766e","#fef08a","#f97316"), "sc": 0.95},
    537: {"n": "Seismitoad", "np": ("#162845","#2563eb","#38bdf8","#1e293b","#ef4444"), "sp": ("#163834","#14b8a6","#facc15","#1e293b","#ef4444"), "sc": 1.00},
    538: {"n": "Throh",      "np": ("#3d1c1c","#dc2626","#f8fafc","#1e293b","#facc15"), "sp": ("#3d2418","#ea580c","#f8fafc","#1e293b","#facc15"), "sc": 0.98},
    539: {"n": "Sawk",       "np": ("#162a45","#2563eb","#f8fafc","#1e293b","#facc15"), "sp": ("#242045","#4f46e5","#f8fafc","#1e293b","#facc15"), "sc": 0.98},
    540: {"n": "Sewaddle",   "np": ("#24381c","#84cc16","#facc15","#f97316","#1e293b"), "sp": ("#1c3824","#4ade80","#fde047","#f97316","#1e293b"), "sc": 0.90},
    541: {"n": "Swadloon",   "np": ("#1f381c","#22c55e","#fef08a","#15803d","#1e293b"), "sp": ("#26381c","#65a30d","#fef08a","#166534","#1e293b"), "sc": 0.94},
    542: {"n": "Leavanny",   "np": ("#23381c","#84cc16","#facc15","#22c55e","#ef4444"), "sp": ("#2d381c","#a3e635","#fde047","#4ade80","#ef4444"), "sc": 0.99},
    543: {"n": "Venipede",   "np": ("#3b1c26","#be123c","#22c55e","#1e293b","#facc15"), "sp": ("#3d221c","#dc2626","#4ade80","#1e293b","#facc15"), "sc": 0.91},
    544: {"n": "Whirlipede", "np": ("#2b1e3d","#6d28d9","#be123c","#1e293b","#facc15"), "sp": ("#162c45","#2563eb","#dc2626","#1e293b","#facc15"), "sc": 0.96},
    545: {"n": "Scolipede",  "np": ("#3b1a28","#be123c","#312e81","#1e293b","#facc15"), "sp": ("#163834","#dc2626","#0ea5e9","#1e293b","#facc15"), "sc": 1.00},
}

REGIONAL_OVERRIDES_494_545: Dict[str, dict] = {
    "f-503-hisui":   {"np": ("#1b1d29","#1e293b","#dc2626","#f8fafc","#facc15"), "sp": ("#262936","#e2e8f0","#dc2626","#1e293b","#facc15"), "extra_svg": '<path d="M168,148 L256,84 L344,148" fill="none" stroke="#dc2626" stroke-width="12" stroke-linejoin="round"/>'},
    "f-521-macho":   {"np": ("#222933","#475569","#22c55e","#ec4899","#facc15"), "sp": ("#263322","#65a30d","#facc15","#ec4899","#f8fafc")},
    "f-521-hembra":  {"np": ("#332820","#9a5b32","#cbd5e1","#fef3c7","#facc15"), "sp": ("#2c3322","#84a942","#cbd5e1","#fef3c7","#facc15")},
}


def build_body_494_545(dex: int, c1: str, c2: str, c3: str, eye: str) -> List[str]:
    S = "#0f172a"
    s: List[str] = []

    if dex == 494:  # Victini: victory myth fox-sprite + iconic giant orange V-ears + bright blue eyes
        s += [
            f'<polygon points="212,172 118,58 242,158" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="300,172 394,58 270,158" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="316" rx="68" ry="74" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="204" r="68" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="224" cy="204" r="18" fill="{eye}" stroke="{S}" stroke-width="4"/><circle cx="288" cy="204" r="18" fill="{eye}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 495:  # Snivy: compact bipedal grass snake + pointed smug snout + small gold collar curls + 3-point leaf tail
        s += [
            f'<path d="M296,336 Q378,316 392,248" fill="none" stroke="{c1}" stroke-width="20" stroke-linecap="round"/>',
            f'<polygon points="392,248 372,196 410,214 434,186 426,238 448,256 396,262" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M214,264 Q164,234 176,204 M298,264 Q348,234 336,204" fill="none" stroke="{c3}" stroke-width="16" stroke-linecap="round"/>',
            f'<ellipse cx="256" cy="322" rx="56" ry="74" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="330" rx="34" ry="56" fill="{c2}"/>',
            f'<polygon points="184,186 246,134 326,178 266,238 198,216" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<path d="M198,216 Q256,236 306,206" fill="none" stroke="{c2}" stroke-width="10" stroke-linecap="round"/>',
            f'<circle cx="232" cy="182" r="12" fill="{eye}" stroke="{S}" stroke-width="4"/><circle cx="280" cy="182" r="12" fill="{eye}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 496:  # Servine: sleek upright vine serpent + sweeping high golden collar + tall sinuous body + triple leaf fan
        s += [
            f'<path d="M296,356 Q392,336 404,226" fill="none" stroke="{c1}" stroke-width="24" stroke-linecap="round"/>',
            f'<ellipse cx="404" cy="196" rx="34" ry="20" transform="rotate(-30 404 196)" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<path d="M202,256 C132,206 138,136 188,162 M310,256 C380,206 374,136 324,162" fill="none" stroke="{c3}" stroke-width="20" stroke-linecap="round"/>',
            f'<path d="M224,398 C196,326 226,256 256,216 C286,256 316,326 288,398 Z" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<path d="M240,394 C228,336 242,276 256,238 C270,276 284,336 272,394 Z" fill="{c2}"/>',
            f'<polygon points="198,158 256,104 314,158 256,218" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<circle cx="232" cy="162" r="11" fill="{eye}"/><circle cx="280" cy="162" r="11" fill="{eye}"/>',
        ]
    elif dex == 497:  # Serperior: majestic coiled legless royal serpent + grand fleur-de-lis golden collar wings + crown crests
        s += [
            f'<path d="M126,376 C126,286 386,336 376,246 C366,186 256,216 256,156" fill="none" stroke="{c1}" stroke-width="58" stroke-linecap="round"/>',
            f'<path d="M126,376 C126,286 386,336 376,246" fill="none" stroke="{c2}" stroke-width="24" stroke-linecap="round"/>',
            f'<path d="M208,216 C116,184 92,104 166,126 C188,136 196,174 226,192 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M304,216 C396,184 420,104 346,126 C324,136 316,174 286,192 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="222,126 198,74 248,116 264,116 314,74 290,126" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="204,156 256,104 308,156 256,204" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="256,236 272,264 256,292 240,264" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="234" cy="154" r="10" fill="{eye}"/><circle cx="278" cy="154" r="10" fill="{eye}"/>',
        ]
    elif dex == 498:  # Tepig: cute quadruped fire piglet + tall rabbit-like ears + black shorts + coiled flame-orb tail
        s += [
            f'<path d="M342,296 C386,282 372,246 404,234" fill="none" stroke="{c2}" stroke-width="12" stroke-linecap="round"/>',
            f'<circle cx="412" cy="226" r="20" fill="{eye}" stroke="{S}" stroke-width="6"/>',
            f'<polygon points="196,172 178,78 236,148" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="274,172 292,78 234,148" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="268" cy="306" rx="94" ry="70" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M292,242 A94,70 0 0,1 292,370 L318,366 A94,70 0 0,0 318,246 Z" fill="{c2}"/>',
            f'<circle cx="212" cy="218" r="68" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="172" y="182" width="80" height="18" rx="8" fill="{c3}"/>',
            f'<ellipse cx="204" cy="232" rx="34" ry="22" fill="{eye}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="192" cy="232" r="5" fill="{S}"/><circle cx="216" cy="232" r="5" fill="{S}"/>',
            f'<circle cx="182" cy="200" r="10" fill="{S}"/><circle cx="242" cy="200" r="10" fill="{S}"/>',
        ]
    elif dex == 499:  # Pignite: rotund bipedal wrestler boar + black wrestling singlet + golden belly swirls + stout snout
        s += [
            f'<polygon points="184,162 156,104 222,144" fill="{c1}" stroke="{S}" stroke-width="8"/><polygon points="328,162 356,104 290,144" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="144" cy="288" rx="38" ry="24" transform="rotate(-24 144 288)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="368" cy="288" rx="38" ry="24" transform="rotate(24 368 288)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="306" r="104" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M160,296 Q256,336 352,296 L340,384 Q256,416 172,384 Z" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="216" cy="336" r="18" fill="none" stroke="{c3}" stroke-width="8"/><circle cx="296" cy="336" r="18" fill="none" stroke="{c3}" stroke-width="8"/>',
            f'<circle cx="256" cy="186" r="64" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="204" rx="32" ry="20" fill="{eye}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="244" cy="204" r="5" fill="{S}"/><circle cx="268" cy="204" r="5" fill="{S}"/>',
            f'<circle cx="222" cy="174" r="11" fill="{S}"/><circle cx="290" cy="174" r="11" fill="{S}"/>',
        ]
    elif dex == 500:  # Emboar: colossal flame-beard juggernaut boar + blazing fire mane + upturned tusks + gold swirl armor
        s += [
            f'<path d="M124,236 C96,154 156,124 176,154 C194,78 242,102 256,74 C270,102 318,78 336,154 C356,124 416,154 388,236 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M152,226 C142,164 186,144 202,166 C218,108 248,128 256,104 C264,128 294,108 310,166 C326,144 370,164 360,226 Z" fill="{c3}"/>',
            f'<ellipse cx="256" cy="312" rx="124" ry="100" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="148" y="294" width="216" height="62" rx="22" fill="{eye}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M178,325 Q216,300 256,325 Q296,350 334,325" fill="none" stroke="{c3}" stroke-width="11" stroke-linecap="round"/>',
            f'<circle cx="256" cy="196" r="64" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="196,216 178,176 218,204" fill="#fef3c7" stroke="{S}" stroke-width="6"/><polygon points="316,216 334,176 294,204" fill="#fef3c7" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="256" cy="212" rx="32" ry="18" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="222" cy="182" r="11" fill="{c3}" stroke="{S}" stroke-width="4"/><circle cx="290" cy="182" r="11" fill="{c3}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 501:  # Oshawott: cute round white-headed otter pup + tiny navy ears + belly scalchop + freckles
        s += [
            f'<polygon points="184,154 166,112 216,136" fill="{eye}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="328,154 346,112 296,136" fill="{eye}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="322" rx="74" ry="74" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M224,296 L288,296 L278,348 Q256,360 234,348 Z" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="192" r="76" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="208" rx="24" ry="15" fill="#9a5b32" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="220" cy="184" r="11" fill="{eye}"/><circle cx="292" cy="184" r="11" fill="{eye}"/>',
            f'<circle cx="200" cy="214" r="4" fill="{S}"/><circle cx="312" cy="214" r="4" fill="{S}"/>',
        ]
    elif dex == 502:  # Dewott: agile otter swordsman + navy hakama skirt + twin hip scalchops + sweeping tail
        s += [
            f'<path d="M316,348 Q404,356 416,276" fill="none" stroke="{c2}" stroke-width="26" stroke-linecap="round"/>',
            f'<polygon points="196,144 176,94 226,128" fill="{c2}" stroke="{S}" stroke-width="7"/><polygon points="316,144 336,94 286,128" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="196,246 316,246 352,366 160,366" fill="{c2}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="184,292 226,292 218,334 192,334" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<polygon points="286,292 328,292 320,334 294,334" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="256" cy="264" rx="56" ry="38" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="176" r="62" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="256,112 242,146 270,146" fill="{c1}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="256" cy="196" rx="18" ry="12" fill="#dc2626" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="228" cy="172" r="11" fill="{eye}"/><circle cx="284" cy="172" r="11" fill="{eye}"/>',
        ]
    elif dex == 503:  # Samurott: quadruped armored samurai sea lion + tall conch blade-horn helmet + sweeping white mustache
        s += [
            f'<polygon points="236,138 256,58 276,138" fill="{c3}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="178,162 212,118 300,118 334,162 308,186 204,186" fill="{c3}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="316" rx="124" ry="82" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="164" y="294" width="54" height="84" rx="18" fill="{c3}" stroke="{S}" stroke-width="8"/><rect x="294" y="294" width="54" height="84" rx="18" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="204" r="62" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M188,224 Q124,242 112,216 M324,224 Q388,242 400,216" fill="none" stroke="{c2}" stroke-width="20" stroke-linecap="round"/>',
            f'<path d="M214,226 Q256,264 298,226" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="226" cy="194" r="11" fill="{eye}"/><circle cx="286" cy="194" r="11" fill="{eye}"/>',
        ]
    elif dex == 504:  # Patrat: plump scout chipmunk + puffed cream cheeks + upright fluffy tail + big bullseye eyes
        s += [
            f'<path d="M324,336 C392,316 404,212 368,186" fill="none" stroke="{c1}" stroke-width="26" stroke-linecap="round"/>',
            f'<circle cx="368" cy="186" r="16" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="196" cy="144" rx="18" ry="38" transform="rotate(-18 196 144)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="316" cy="144" rx="18" ry="38" transform="rotate(18 316 144)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="316" rx="86" ry="74" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="216" rx="84" ry="64" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="242" rx="76" ry="36" fill="{c2}"/>',
            f'<circle cx="222" cy="196" r="20" fill="{c3}" stroke="{S}" stroke-width="5"/><circle cx="290" cy="196" r="20" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="222" cy="196" r="10" fill="{eye}"/><circle cx="290" cy="196" r="10" fill="{eye}"/>',
        ]
    elif dex == 505:  # Watchog: tall upright sentinel meerkat + hi-vis yellow safety-vest X stripes + tall alert tail
        s += [
            f'<path d="M312,356 Q396,316 382,146" fill="none" stroke="{c1}" stroke-width="22" stroke-linecap="round"/>',
            f'<ellipse cx="256" cy="306" rx="68" ry="104" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M196,248 L316,326 M316,248 L196,326 M192,354 L320,354" stroke="{c2}" stroke-width="20" stroke-linecap="round"/>',
            f'<path d="M196,248 L316,326 M316,248 L196,326" stroke="{c3}" stroke-width="6" stroke-linecap="round"/>',
            f'<ellipse cx="256" cy="166" rx="58" ry="52" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="226" cy="162" r="20" fill="{c2}" stroke="{S}" stroke-width="5"/><circle cx="286" cy="162" r="20" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="226" cy="162" r="10" fill="{eye}"/><circle cx="286" cy="162" r="10" fill="{eye}"/>',
        ]
    elif dex == 506:  # Lillipup: cute puppy + fluffy cream starburst face ruff + floppy dark-tipped ears + compact body
        s += [
            f'<ellipse cx="148" cy="212" rx="44" ry="26" transform="rotate(-38 148 212)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="364" cy="212" rx="44" ry="26" transform="rotate(38 364 212)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="322" rx="76" ry="64" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="302" rx="44" ry="28" fill="{c3}"/>',
            f'<polygon points="256,112 288,148 342,148 320,196 352,238 296,248 256,282 216,248 160,238 192,196 170,148 224,148" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<circle cx="228" cy="196" r="11" fill="{eye}"/><circle cx="284" cy="196" r="11" fill="{eye}"/>',
            f'<circle cx="256" cy="216" r="9" fill="#ef4444"/>',
        ]
    elif dex == 507:  # Herdier: sturdy terrier + thick dark slate cape-back + sculpted mustache + perky ears
        s += [
            f'<polygon points="184,158 158,92 226,136" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="328,158 354,92 286,136" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="316" rx="96" ry="76" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="192" r="68" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M168,218 Q212,274 256,232 Q300,274 344,218 Q256,204 168,218 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="228" cy="182" r="11" fill="{eye}"/><circle cx="284" cy="182" r="11" fill="{eye}"/>',
        ]
    elif dex == 508:  # Stoutland: colossal shaggy mastiff + waterfall mustache draping to floor + grand brow plume
        s += [
            f'<ellipse cx="256" cy="312" rx="122" ry="88" fill="{c3}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M214,136 C214,68 298,68 298,136 Z" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="182" r="74" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M174,196 C94,236 86,356 146,396 C192,384 226,316 256,256 C286,316 320,384 366,396 C426,356 418,236 338,196 Q256,232 174,196 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<circle cx="224" cy="174" r="11" fill="{eye}"/><circle cx="288" cy="174" r="11" fill="{eye}"/>',
        ]
    elif dex == 509:  # Purrloin: petite playful violet kitten + cream chest & cheek mask + hooked curl tail
        s += [
            f'<path d="M312,336 C386,326 404,226 356,208 C332,202 336,236 356,236" fill="none" stroke="{c1}" stroke-width="16" stroke-linecap="round"/>',
            f'<polygon points="186,168 158,94 232,146" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="326,168 354,94 280,146" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="318" rx="64" ry="74" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="306" rx="34" ry="42" fill="{c2}"/>',
            f'<circle cx="256" cy="202" r="64" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="224" rx="48" ry="26" fill="{c2}"/>',
            f'<ellipse cx="226" cy="198" rx="14" ry="11" fill="{c3}" stroke="{S}" stroke-width="4"/><ellipse cx="286" cy="198" rx="14" ry="11" fill="{c3}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 510:  # Liepard: lithe spotted leopard + long sickle-blade tail + golden leopard spots + sharp emerald eyes
        s += [
            f'<path d="M316,326 C426,306 436,136 356,96" fill="none" stroke="{c1}" stroke-width="18" stroke-linecap="round"/>',
            f'<polygon points="356,96 312,84 338,126" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="188,162 174,98 224,142" fill="{c1}" stroke="{S}" stroke-width="8"/><polygon points="296,162 310,98 260,142" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="242" cy="312" rx="92" ry="64" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="204" cy="308" rx="22" ry="14" fill="{c2}"/><ellipse cx="276" cy="322" rx="24" ry="14" fill="{c2}"/>',
            f'<ellipse cx="242" cy="192" rx="64" ry="52" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M188,204 Q242,248 296,204 Z" fill="{c2}"/>',
            f'<polygon points="204,186 234,196 208,202" fill="{eye}"/><polygon points="280,186 250,196 276,202" fill="{eye}"/>',
        ]
    elif dex == 511:  # Pansage: petite grass monkey + 3-floret broccoli bush tuft + big round ears + leaf-tip tail
        s += [
            f'<path d="M316,336 Q388,332 396,268" fill="none" stroke="{c1}" stroke-width="16" stroke-linecap="round"/>',
            f'<ellipse cx="404" cy="252" rx="18" ry="26" transform="rotate(24 404 252)" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="168" cy="192" r="34" fill="{c1}" stroke="{S}" stroke-width="8"/><circle cx="168" cy="192" r="18" fill="{c2}"/>',
            f'<circle cx="344" cy="192" r="34" fill="{c1}" stroke="{S}" stroke-width="8"/><circle cx="344" cy="192" r="18" fill="{c2}"/>',
            f'<circle cx="228" cy="118" r="28" fill="{c3}" stroke="{S}" stroke-width="7"/><circle cx="284" cy="118" r="28" fill="{c3}" stroke="{S}" stroke-width="7"/><circle cx="256" cy="96" r="30" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="322" rx="68" ry="72" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="326" rx="44" ry="48" fill="{c2}"/>',
            f'<circle cx="256" cy="204" r="64" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="222" rx="48" ry="34" fill="{c2}"/>',
            f'<circle cx="230" cy="198" r="10" fill="{eye}"/><circle cx="282" cy="198" r="10" fill="{eye}"/>',
        ]
    elif dex == 512:  # Simisage: tall punk-rock grass ape + huge spiky pompadour crest + thorny shoulder ruff + whip tail
        s += [
            f'<path d="M316,356 Q408,356 426,266" fill="none" stroke="{c1}" stroke-width="18" stroke-linecap="round"/>',
            f'<polygon points="426,266 406,222 446,244 452,208 438,274" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<polygon points="184,166 154,124 206,144" fill="{c1}" stroke="{S}" stroke-width="8"/><polygon points="328,166 358,124 306,144" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="212,158 198,84 238,108 256,58 282,104 328,74 312,158" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="316" rx="74" ry="90" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="178,248 216,288 256,266 296,288 334,248 294,234 218,234" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="336" rx="42" ry="52" fill="{c2}"/>',
            f'<ellipse cx="256" cy="192" rx="60" ry="54" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M214,174 L244,186 M298,174 L268,186" stroke="{S}" stroke-width="7" stroke-linecap="round"/>',
            f'<circle cx="230" cy="194" r="10" fill="{eye}"/><circle cx="282" cy="194" r="10" fill="{eye}"/>',
        ]
    elif dex == 513:  # Pansear: playful fire monkey + swirled flame-drop head tuft + oval ears + flame-bud tail
        s += [
            f'<path d="M316,336 Q388,332 396,272" fill="none" stroke="{c1}" stroke-width="16" stroke-linecap="round"/>',
            f'<path d="M396,272 C376,246 398,216 414,226 C428,246 416,276 396,272 Z" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="168" cy="196" rx="28" ry="38" transform="rotate(-14 168 196)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="344" cy="196" rx="28" ry="38" transform="rotate(14 344 196)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M214,154 C202,108 242,106 256,64 C272,106 310,108 298,154 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="322" rx="70" ry="72" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="324" rx="48" ry="44" fill="{c2}"/>',
            f'<circle cx="256" cy="204" r="64" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="222" rx="48" ry="34" fill="{c2}"/>',
            f'<circle cx="230" cy="198" r="11" fill="{eye}"/><circle cx="282" cy="198" r="11" fill="{eye}"/>',
        ]
    elif dex == 514:  # Simisear: burly fire ape + sweeping wavy flame-mane curls + fluffy ember collar & cuffs + broad belly
        s += [
            f'<path d="M162,174 C126,112 186,68 232,96 C262,64 316,74 334,116 C386,106 396,174 346,196 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<circle cx="144" cy="296" r="32" fill="{c2}" stroke="{S}" stroke-width="8"/><circle cx="368" cy="296" r="32" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="316" rx="94" ry="88" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="326" rx="64" ry="60" fill="{c2}"/>',
            f'<path d="M184,256 C204,296 244,296 256,268 C268,296 308,296 328,256 Z" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="194" r="62" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M214,186 Q230,176 246,186 M266,186 Q282,176 298,186" fill="none" stroke="{eye}" stroke-width="7" stroke-linecap="round"/>',
            f'<path d="M234,218 Q256,232 278,218" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
        ]
    elif dex == 515:  # Panpour: cute water monkey + fountain-splash triple droplet crest + serene closed happy eyes + droplet tail
        s += [
            f'<path d="M316,336 Q388,332 396,268" fill="none" stroke="{c1}" stroke-width="16" stroke-linecap="round"/>',
            f'<path d="M396,268 C382,238 418,224 416,256 C416,270 404,276 396,268 Z" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="168" cy="196" r="32" fill="{c1}" stroke="{S}" stroke-width="8"/><circle cx="344" cy="196" r="32" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M256,144 C228,112 184,112 192,148 C196,158 224,154 242,146 C236,96 276,96 270,146 C288,154 316,158 320,148 C328,112 284,112 256,144 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="322" rx="66" ry="72" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="322" rx="44" ry="48" fill="{c2}"/>',
            f'<circle cx="256" cy="204" r="64" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="222" rx="48" ry="34" fill="{c2}"/>',
            f'<path d="M214,202 Q228,186 242,202 M270,202 Q284,186 298,202" fill="none" stroke="{eye}" stroke-width="7" stroke-linecap="round"/>',
        ]
    elif dex == 516:  # Simipour: graceful water monkey + cascading waterfall braid locks + flared wave-skirt ruff + fountain tail
        s += [
            f'<path d="M308,354 Q396,356 416,268" fill="none" stroke="{c1}" stroke-width="18" stroke-linecap="round"/>',
            f'<path d="M416,268 C388,236 426,204 438,242 C452,222 464,262 426,276 Z" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<path d="M204,156 C138,144 108,216 132,276 C158,284 182,248 192,204 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M308,156 C374,144 404,216 380,276 C354,284 330,248 320,204 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M174,316 Q256,368 338,316 L354,376 Q256,412 158,376 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="304" rx="64" ry="74" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="184" r="62" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="202" rx="46" ry="34" fill="{c2}"/>',
            f'<circle cx="230" cy="192" r="10" fill="{eye}"/><circle cx="282" cy="192" r="10" fill="{eye}"/>',
        ]
    elif dex == 517:  # Munna: plump floating pink dream-piggy + floral blossom patterns + tiny stubby feet + wide red eyes
        s += [
            f'<ellipse cx="188" cy="346" rx="18" ry="26" fill="{c1}" stroke="{S}" stroke-width="7"/><ellipse cx="324" cy="346" rx="18" ry="26" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="256" cy="256" rx="122" ry="96" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="192" cy="264" r="22" fill="{c2}"/><circle cx="318" cy="242" r="26" fill="{c2}"/><circle cx="268" cy="306" r="18" fill="{c3}"/>',
            f'<circle cx="218" cy="214" r="14" fill="{eye}" stroke="{S}" stroke-width="4"/><circle cx="294" cy="214" r="14" fill="{eye}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 518:  # Musharna: curled sleeping dream tapir + huge billowing lavender dream-mist cloud + curved trunk
        s += [
            f'<path d="M236,162 C256,84 366,68 416,126 C446,166 404,226 356,214 C328,236 286,216 266,184 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<circle cx="366" cy="134" r="26" fill="{c3}" opacity="0.65"/>',
            f'<path d="M136,276 C126,186 226,146 296,196 C346,236 336,356 256,386 C186,406 144,346 136,276 Z" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="242" cy="306" rx="58" ry="44" fill="{c3}"/>',
            f'<path d="M188,242 Q206,256 224,242 M252,242 Q270,256 288,242" fill="none" stroke="{eye}" stroke-width="7" stroke-linecap="round"/>',
        ]
    elif dex == 519:  # Pidove: plump city pigeon + crisp white heart chest patch + bulbous pink cere + compact wing
        s += [
            f'<polygon points="318,322 396,304 378,354" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="312" rx="92" ry="76" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M256,356 L224,322 A18,18 0 0,1 256,306 A18,18 0 0,1 288,322 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="242" cy="192" r="62" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="242" cy="204" rx="22" ry="12" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<polygon points="228,210 242,236 256,210" fill="{eye}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="216" cy="182" r="10" fill="{eye}"/><circle cx="268" cy="182" r="10" fill="{eye}"/>',
        ]
    elif dex == 520:  # Tranquill: sleek upright dove-falcon + swept crest plumes + green neck sheen + barred wing
        s += [
            f'<polygon points="236,136 184,82 262,126 286,92 276,142" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="178,274 96,236 154,336" fill="{c1}" stroke="{S}" stroke-width="8"/><polygon points="334,274 416,236 358,336" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="312" rx="74" ry="88" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="322" rx="46" ry="58" fill="{c2}"/>',
            f'<ellipse cx="256" cy="242" rx="54" ry="22" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="256" cy="176" r="54" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="240,186 256,216 272,186" fill="{eye}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="232" cy="168" r="10" fill="{eye}"/><circle cx="280" cy="168" r="10" fill="{eye}"/>',
        ]
    elif dex == 521:  # Unfezant: grand pheasant + iconic sweeping magenta ribbon mask + emerald throat + wide wings
        s += [
            f'<polygon points="176,264 62,184 96,326 188,324" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="336,264 450,184 416,326 324,324" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="312" rx="84" ry="86" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="264" rx="64" ry="44" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="176" r="56" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M138,108 C176,174 226,184 256,164 C286,184 336,174 374,108" fill="none" stroke="{c3}" stroke-width="20" stroke-linecap="round"/>',
            f'<polygon points="240,192 256,224 272,192" fill="{eye}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="230" cy="168" r="10" fill="{eye}"/><circle cx="282" cy="168" r="10" fill="{eye}"/>',
        ]
    elif dex == 522:  # Blitzle: sprightly electric zebra foal + single glowing crest horn + crisp white stripes + big ears
        s += [
            f'<polygon points="188,162 158,96 226,144" fill="{c1}" stroke="{S}" stroke-width="8"/><polygon points="324,162 354,96 286,144" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="238,148 256,82 274,148" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="316" rx="88" ry="68" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M196,294 L224,336 L256,294 L288,336 L316,294" fill="none" stroke="{c2}" stroke-width="12" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="196" r="62" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="226" cy="192" r="12" fill="{c3}"/><circle cx="286" cy="192" r="12" fill="{c3}"/>',
        ]
    elif dex == 523:  # Zebstrika: fierce thunderbolt stallion + double jagged lightning mane + muscular striped body + icy eyes
        s += [
            f'<polygon points="214,144 236,64 264,116 296,68 302,148" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="178,242 126,204 166,276" fill="{c2}" stroke="{S}" stroke-width="6"/><polygon points="334,242 386,204 346,276" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="256" cy="312" rx="106" ry="82" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M168,284 L216,338 L256,278 L296,338 L344,284" fill="none" stroke="{c2}" stroke-width="16" stroke-linejoin="round"/>',
            f'<polygon points="196,174 256,126 316,174 294,238 218,238" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<circle cx="228" cy="182" r="12" fill="{eye}" stroke="{S}" stroke-width="4"/><circle cx="284" cy="182" r="12" fill="{eye}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 524:  # Roggenrola: round rocky ore pod + central hexagonal orange ear-hole + stubby golden feet + top nub
        s += [
            f'<ellipse cx="204" cy="376" rx="34" ry="22" fill="{c3}" stroke="{S}" stroke-width="8"/><ellipse cx="308" cy="376" rx="34" ry="22" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="236,154 256,104 276,154" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="256" r="106" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="256,202 304,228 304,284 256,310 208,284 208,228" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="256,222 284,238 284,274 256,290 228,274 228,238" fill="{eye}"/>',
        ]
    elif dex == 525:  # Boldore: broad tripod boulder crab-golem + twin chunky orange crystal horns + angry slit eyes
        s += [
            f'<polygon points="178,204 114,108 216,162" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="334,204 398,108 296,162" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<rect x="154" y="336" width="52" height="58" rx="14" fill="{c1}" stroke="{S}" stroke-width="8"/><rect x="306" y="336" width="52" height="58" rx="14" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="174,176 338,176 376,264 338,354 174,354 136,264" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="256,274 294,306 256,338 218,306" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<rect x="196" y="226" width="38" height="16" rx="4" fill="{c3}" stroke="{S}" stroke-width="4"/><rect x="278" y="226" width="38" height="16" rx="4" fill="{c3}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 526:  # Gigalith: colossal crystal-spire golem + sunburst array of crimson shards + armored indigo frame
        s += [
            f'<polygon points="232,164 256,62 280,164" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="178,196 102,94 216,168" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="334,196 410,94 296,168" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="148,264 68,224 148,306" fill="{c3}" stroke="{S}" stroke-width="8"/><polygon points="364,264 444,224 364,306" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="168,168 344,168 368,368 144,368" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="256,258 292,304 256,348 220,304" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="218" cy="218" r="14" fill="{eye}" stroke="{S}" stroke-width="4"/><circle cx="294" cy="218" r="14" fill="{eye}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 527:  # Woobat: fluffy round sky-blue puffball bat + hidden eyes + central pink heart-nose + dark bat wings
        s += [
            f'<polygon points="174,256 76,174 114,296 184,284" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="338,256 436,174 398,296 328,284" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="256" r="102" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="236,162 256,126 276,162" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<path d="M256,286 L218,248 A20,20 0 0,1 256,232 A20,20 0 0,1 294,248 Z" fill="{c3}" stroke="{S}" stroke-width="6"/>',
        ]
    elif dex == 528:  # Swoobat: wide-winged sonic bat + golden fluff crest + visible eyes & grin + curly heart-tipped tail
        s += [
            f'<path d="M256,356 Q316,422 368,386" fill="none" stroke="{c1}" stroke-width="14" stroke-linecap="round"/>',
            f'<polygon points="176,246 48,136 86,298 186,294" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="336,246 464,136 426,298 326,294" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="272" rx="74" ry="86" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="176" rx="52" ry="30" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<path d="M256,262 L230,236 A14,14 0 0,1 256,226 A14,14 0 0,1 282,236 Z" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="222" cy="212" r="10" fill="{eye}"/><circle cx="290" cy="212" r="10" fill="{eye}"/>',
            f'<path d="M226,296 Q256,322 286,296" fill="none" stroke="{S}" stroke-width="7" stroke-linecap="round"/>',
        ]
    elif dex == 529:  # Drilbur: compact crouching digger mole + cyan lightning chest bands + oversized 3-clawed silver paws
        s += [
            f'<polygon points="174,274 88,248 118,342 186,322" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="338,274 424,248 394,342 326,322" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="312" rx="84" ry="74" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M188,296 L256,332 L324,296" fill="none" stroke="{c2}" stroke-width="16" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="196" r="64" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="216" rx="28" ry="18" fill="#f9a8d4" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="226" cy="186" r="11" fill="#fff"/><circle cx="286" cy="186" r="11" fill="#fff"/>',
            f'<circle cx="226" cy="186" r="5" fill="{eye}"/><circle cx="286" cy="186" r="5" fill="{eye}"/>',
        ]
    elif dex == 530:  # Excadrill: armored drill-blade mole titan + tall metallic head-blade + crimson war-paint + mega claws
        s += [
            f'<polygon points="216,158 256,58 296,158" fill="{c3}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="164,256 54,206 108,348 184,316" fill="{c3}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="348,256 458,206 404,348 328,316" fill="{c3}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="306" rx="96" ry="90" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M174,284 L256,324 L338,284 M192,336 L256,368 L320,336" fill="none" stroke="{c2}" stroke-width="16" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="194" rx="68" ry="56" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="198" y="176" width="116" height="28" rx="8" fill="{c2}"/>',
            f'<circle cx="230" cy="190" r="10" fill="#fff"/><circle cx="282" cy="190" r="10" fill="#fff"/>',
        ]
    elif dex == 531:  # Audino: gentle pink healer + curly stethoscope feeler ears + bright cyan eyes
        s += [
            f'<ellipse cx="148" cy="212" rx="44" ry="26" transform="rotate(-24 148 212)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="364" cy="212" rx="44" ry="26" transform="rotate(24 364 212)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="316" rx="88" ry="82" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="326" rx="58" ry="52" fill="{c2}"/>',
            f'<circle cx="256" cy="196" r="68" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="226" cy="192" r="14" fill="{c3}" stroke="{S}" stroke-width="4"/><circle cx="286" cy="192" r="14" fill="{c3}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 532:  # Timburr: small stocky builder carrying horizontal timber plank across shoulders + 3 head ridges
        s += [
            f'<rect x="74" y="218" width="364" height="46" rx="10" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="322" rx="76" ry="72" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M214,132 Q232,96 246,132 Q256,92 266,132 Q280,96 298,132" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="186" r="62" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M188,284 Q204,264 222,284 M290,284 Q308,264 324,284" fill="none" stroke="{c3}" stroke-width="10" stroke-linecap="round"/>',
            f'<circle cx="228" cy="182" r="11" fill="{eye}"/><circle cx="284" cy="182" r="11" fill="{eye}"/>',
        ]
    elif dex == 533:  # Gurdurr: muscular strongman hoisting diagonal metallic steel I-beam girder + red clown nose
        s += [
            f'<rect x="92" y="196" width="328" height="44" rx="8" transform="rotate(-22 256 218)" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="312" rx="94" ry="86" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M174,274 Q216,256 238,292 M338,274 Q296,256 274,292" fill="none" stroke="{c3}" stroke-width="14" stroke-linecap="round"/>',
            f'<circle cx="192" cy="164" r="24" fill="{c1}" stroke="{S}" stroke-width="7"/><circle cx="320" cy="164" r="24" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="186" r="64" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="204" r="18" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="226" cy="176" r="11" fill="{eye}"/><circle cx="286" cy="176" r="11" fill="{eye}"/>',
        ]
    elif dex == 534:  # Conkeldurr: massive elder titan leaning on twin concrete pillars + stone dome crown + white beard
        s += [
            f'<rect x="64" y="176" width="66" height="222" rx="14" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="382" y="176" width="66" height="222" rx="14" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="306" rx="104" ry="92" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M176,276 Q216,246 244,284 M336,276 Q296,246 268,284" fill="none" stroke="{c3}" stroke-width="16" stroke-linecap="round"/>',
            f'<path d="M192,158 C192,92 320,92 320,158 Z" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="186" r="64" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M196,214 Q256,262 316,214 Z" fill="#f8fafc" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="256" cy="202" r="20" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="226" cy="174" r="11" fill="{eye}"/><circle cx="286" cy="174" r="11" fill="{eye}"/>',
        ]
    elif dex == 535:  # Tympole: cute floating tadpole + round cream face + blue headphone cheeks + wavy tail
        s += [
            f'<path d="M312,276 C378,296 392,226 436,248 C416,326 356,336 302,312 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="152" cy="248" r="38" fill="{c2}" stroke="{S}" stroke-width="8"/><circle cx="322" cy="248" r="38" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="236" cy="256" r="88" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M188,216 Q212,196 232,216 M244,216 Q264,196 288,216" fill="none" stroke="{c3}" stroke-width="10" stroke-linecap="round"/>',
            f'<circle cx="208" cy="248" r="12" fill="{c3}"/><circle cx="264" cy="248" r="12" fill="{c3}"/>',
        ]
    elif dex == 536:  # Palpitoad: bipedal armless vibrating toad + large navy head dome + flank sound sacs + cream belly
        s += [
            f'<ellipse cx="204" cy="382" rx="34" ry="20" fill="{c1}" stroke="{S}" stroke-width="8"/><ellipse cx="308" cy="382" rx="34" ry="20" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="156" cy="296" r="32" fill="{c2}" stroke="{S}" stroke-width="8"/><circle cx="356" cy="296" r="32" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="296" rx="96" ry="86" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="322" rx="58" ry="48" fill="{c3}"/>',
            f'<path d="M184,216 C184,116 328,116 328,216 Z" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="222" cy="236" r="14" fill="{eye}" stroke="{S}" stroke-width="4"/><circle cx="290" cy="236" r="14" fill="{eye}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 537:  # Seismitoad: hulking heavy-brawler giant frog + cluster of cyan acoustic speaker-bulbs + muscular fists
        s += [
            f'<circle cx="112" cy="296" r="44" fill="{c1}" stroke="{S}" stroke-width="9"/><circle cx="400" cy="296" r="44" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="112" cy="296" r="18" fill="{c2}"/><circle cx="400" cy="296" r="18" fill="{c2}"/>',
            f'<ellipse cx="256" cy="302" rx="116" ry="96" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="182" cy="264" r="24" fill="{c2}" stroke="{S}" stroke-width="6"/><circle cx="330" cy="264" r="24" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="212" cy="148" r="26" fill="{c2}" stroke="{S}" stroke-width="7"/><circle cx="300" cy="148" r="26" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="256" cy="196" rx="76" ry="54" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M196,336 L316,336" stroke="{c3}" stroke-width="16" stroke-linecap="round"/>',
            f'<circle cx="222" cy="196" r="14" fill="{eye}" stroke="{S}" stroke-width="4"/><circle cx="290" cy="196" r="14" fill="{eye}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 538:  # Throh: wide barrel-chested red judo heavyweight + boxy head + broad white gi & black belt
        s += [
            f'<rect x="136" y="232" width="240" height="162" rx="44" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="214,232 256,296 298,232" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<rect x="136" y="324" width="240" height="30" fill="{c3}"/>',
            f'<rect x="184" y="114" width="144" height="120" rx="34" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M198,154 L244,174 M314,154 L268,174" stroke="{c3}" stroke-width="14" stroke-linecap="round"/>',
            f'<circle cx="226" cy="186" r="12" fill="{eye}"/><circle cx="286" cy="186" r="12" fill="{eye}"/>',
        ]
    elif dex == 539:  # Sawk: tall lean angular blue karate master + V-tapered gi + diamond head + jagged lightning brow
        s += [
            f'<polygon points="184,264 96,226 116,274 184,306" fill="{c1}" stroke="{S}" stroke-width="8"/><polygon points="328,264 416,226 396,274 328,306" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="178,226 334,226 306,404 206,404" fill="{c2}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<rect x="194" y="316" width="124" height="24" fill="{c3}"/>',
            f'<polygon points="256,88 318,162 288,234 224,234 194,162" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<path d="M204,156 L242,172 L256,158 L270,172 L308,156" fill="none" stroke="{c3}" stroke-width="11" stroke-linejoin="round"/>',
            f'<circle cx="232" cy="184" r="11" fill="{eye}"/><circle cx="280" cy="184" r="11" fill="{eye}"/>',
        ]
    elif dex == 540:  # Sewaddle: crawling caterpillar tucked inside a single folded green leaf hood + orange cheek nubs
        s += [
            f'<ellipse cx="298" cy="316" rx="88" ry="52" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M138,248 C138,148 278,128 298,218 C278,288 184,296 138,248 Z" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="204" cy="224" r="50" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="176" cy="242" r="14" fill="{c3}"/><circle cx="232" cy="242" r="14" fill="{c3}"/>',
            f'<circle cx="188" cy="214" r="10" fill="{eye}"/><circle cx="220" cy="214" r="10" fill="{eye}"/>',
        ]
    elif dex == 541:  # Swadloon: round layered leaf-wrap cocoon pod + sleepy grumpy eyes peeking from central V-gap
        s += [
            f'<ellipse cx="222" cy="116" rx="18" ry="42" transform="rotate(-20 222 116)" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="290" cy="116" rx="18" ry="42" transform="rotate(20 290 116)" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="264" r="118" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M148,246 Q256,336 364,246 L354,326 Q256,396 158,326 Z" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="204,204 308,204 282,276 230,276" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M218,224 L244,234 M294,224 L268,234" stroke="{eye}" stroke-width="7" stroke-linecap="round"/>',
            f'<circle cx="232" cy="244" r="9" fill="{eye}"/><circle cx="280" cy="244" r="9" fill="{eye}"/>',
        ]
    elif dex == 542:  # Leavanny: tall graceful mantis seamstress + twin curved leaf-scythe arms + flowing leaf dress
        s += [
            f'<path d="M196,256 C106,204 72,268 122,334 L178,296 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M316,256 C406,204 440,268 390,334 L334,296 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="256,226 164,398 348,398" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<path d="M226,136 C194,74 156,74 154,114 M286,136 C318,74 356,74 358,114" fill="none" stroke="{c3}" stroke-width="14" stroke-linecap="round"/>',
            f'<ellipse cx="256" cy="176" rx="52" ry="58" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="234" cy="172" r="11" fill="{eye}"/><circle cx="278" cy="172" r="11" fill="{eye}"/>',
        ]
    elif dex == 543:  # Venipede: low hunched armored centipede + green carapace rings + front & back feelers + sleepy eyes
        s += [
            f'<path d="M168,224 L116,174 M344,224 L396,174" stroke="{c1}" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M126,316 C126,186 386,186 386,316 Z" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="136" y="308" width="240" height="44" rx="18" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="206" cy="248" r="20" fill="{c2}" stroke="{S}" stroke-width="6"/><circle cx="306" cy="248" r="20" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="222" cy="296" rx="14" ry="9" fill="{eye}"/><ellipse cx="290" cy="296" rx="14" ry="9" fill="{eye}"/>',
        ]
    elif dex == 544:  # Whirlipede: coiled armored wheel cocoon + 4 protruding rim spikes + glowing slit eyes
        s += [
            f'<polygon points="236,136 256,64 276,136" fill="{c2}" stroke="{S}" stroke-width="8"/><polygon points="236,376 256,428 276,376" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="136,236 64,256 136,276" fill="{c2}" stroke="{S}" stroke-width="8"/><polygon points="376,236 448,256 376,276" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="256" r="122" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="256" r="76" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="224" cy="246" r="14" fill="{eye}"/><circle cx="288" cy="246" r="14" fill="{eye}"/>',
        ]
    elif dex == 545:  # Scolipede: towering rearing horse-centipede + 4 sweeping horns + indigo neck rings + fierce eyes
        s += [
            f'<path d="M214,146 L156,64 M298,146 L356,64" stroke="{c1}" stroke-width="18" stroke-linecap="round"/>',
            f'<path d="M168,316 L104,264 M344,316 L408,264" stroke="{c1}" stroke-width="16" stroke-linecap="round"/>',
            f'<ellipse cx="256" cy="316" rx="112" ry="84" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="196" y="196" width="120" height="96" rx="34" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="188" y="236" width="136" height="24" rx="10" fill="{c2}"/><rect x="172" y="296" width="168" height="24" rx="10" fill="{c2}"/>',
            f'<circle cx="256" cy="166" r="56" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="212,158 242,172 216,180" fill="{eye}"/><polygon points="300,158 270,172 296,180" fill="{eye}"/>',
        ]

    return [x for x in s if x]
