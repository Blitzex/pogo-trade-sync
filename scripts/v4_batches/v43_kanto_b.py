"""
High-craft v4.3 cel-shaded SVG upgrades for Kanto B Pokémon (#076–#151).

Upgrades all 69 failing Kanto B species (skipping #083 Farfetch'd, #114 Tangela,
and #131 Lapras which are already curated in v43_priority.py, plus #092 Gastly,
#104 Cubone, #128 Tauros, and #133 Eevee which already pass):
  #076 Golem, #077 Ponyta, #078 Rapidash, #079 Slowpoke, #080 Slowbro,
  #081 Magnemite, #082 Magneton, #084 Doduo, #085 Dodrio, #086 Seel,
  #087 Dewgong, #088 Grimer, #089 Muk, #090 Shellder, #091 Cloyster,
  #093 Haunter, #094 Gengar, #095 Onix, #096 Drowzee, #097 Hypno,
  #098 Krabby, #099 Kingler, #100 Voltorb, #101 Electrode, #102 Exeggcute,
  #103 Exeggutor, #105 Marowak, #106 Hitmonlee, #107 Hitmonchan, #108 Lickitung,
  #109 Koffing, #110 Weezing, #111 Rhyhorn, #112 Rhydon, #113 Chansey,
  #115 Kangaskhan, #116 Horsea, #117 Seadra, #118 Goldeen, #119 Seaking,
  #120 Staryu, #121 Starmie, #122 Mr. Mime, #123 Scyther, #124 Jynx,
  #125 Electabuzz, #126 Magmar, #127 Pinsir, #129 Magikarp, #130 Gyarados,
  #132 Ditto, #134 Vaporeon, #135 Jolteon, #136 Flareon, #137 Porygon,
  #138 Omanyte, #139 Omastar, #140 Kabuto, #141 Kabutops, #142 Aerodactyl,
  #143 Snorlax, #144 Articuno, #145 Zapdos, #146 Moltres, #147 Dratini,
  #148 Dragonair, #149 Dragonite, #150 Mewtwo, #151 Mew.
"""
from __future__ import annotations

from typing import Dict, List
from v4_batches.svg_primitives import OUTLINE, cel_highlight, cel_shadow, cute_eyes, fierce_eyes, dot_eyes

# Verified authentic Normal ("np") and Shiny ("sp") 5-tuples: (bg, c1, c2, c3, eye)
V43_PALETTE_OVERRIDES_KANTO_B: Dict[int, dict] = {
    76:  {"np": ("#29261e", "#78716c", "#a8a29e", "#57534e", "#dc2626"), "sp": ("#3a2716", "#ca8a04", "#d97706", "#78350f", "#dc2626"), "curated": True},
    77:  {"np": ("#3d2416", "#fef3c7", "#f97316", "#ef4444", "#78350f"), "sp": ("#152a45", "#fef9c3", "#38bdf8", "#0284c7", "#1e3a8a"), "curated": True},
    78:  {"np": ("#3d2116", "#fef3c7", "#f97316", "#dc2626", "#eab308"), "sp": ("#252736", "#f8fafc", "#94a3b8", "#64748b", "#cbd5e1"), "curated": True},
    79:  {"np": ("#3d2432", "#f472b6", "#fef3c7", "#ec4899", "#1e293b"), "sp": ("#362438", "#f9a8d4", "#fef9c3", "#e879f9", "#1e293b"), "curated": True},
    80:  {"np": ("#3b2232", "#f472b6", "#fef3c7", "#94a3b8", "#1e293b"), "sp": ("#2c1f42", "#a855f7", "#fef3c7", "#cbd5e1", "#1e293b"), "curated": True},
    81:  {"np": ("#212b38", "#cbd5e1", "#ef4444", "#3b82f6", "#64748b"), "sp": ("#362e16", "#facc15", "#1e293b", "#475569", "#a16207"), "curated": True},
    82:  {"np": ("#212b38", "#cbd5e1", "#ef4444", "#3b82f6", "#64748b"), "sp": ("#362e16", "#eab308", "#1e293b", "#475569", "#a16207"), "curated": True},
    84:  {"np": ("#38291a", "#b87943", "#fde68a", "#92400e", "#1e293b"), "sp": ("#25381c", "#84cc16", "#fde047", "#4d7c0f", "#1e293b"), "curated": True},
    85:  {"np": ("#36261a", "#a86938", "#1e293b", "#f59e0b", "#fef3c7"), "sp": ("#24381a", "#84cc16", "#365314", "#facc15", "#ecfccb"), "curated": True},
    86:  {"np": ("#1e2e3d", "#f1f5f9", "#cbd5e1", "#f43f5e", "#1e293b"), "sp": ("#333022", "#fef3c7", "#e5d5a7", "#f43f5e", "#1e293b"), "curated": True},
    87:  {"np": ("#1c2e3f", "#f8fafc", "#bae6fd", "#cbd5e1", "#1e293b"), "sp": ("#363222", "#fef9c3", "#fde68a", "#d6d3d1", "#1e293b"), "curated": True},
    88:  {"np": ("#2e1c3d", "#9333ea", "#c084fc", "#581c87", "#fef08a"), "sp": ("#1c3822", "#22c55e", "#86efac", "#14532d", "#fef08a"), "curated": True},
    89:  {"np": ("#2a183b", "#7e22ce", "#a855f7", "#3b0764", "#fef08a"), "sp": ("#1a3820", "#16a34a", "#4ade80", "#14532d", "#fef08a"), "curated": True},
    90:  {"np": ("#2b1e3d", "#7e22ce", "#1e293b", "#f43f5e", "#ffffff"), "sp": ("#3d2414", "#f97316", "#1e293b", "#f43f5e", "#ffffff"), "curated": True},
    91:  {"np": ("#261c3d", "#6b21a8", "#1e293b", "#cbd5e1", "#ffffff"), "sp": ("#172845", "#2563eb", "#1e293b", "#bae6fd", "#ffffff"), "curated": True},
    93:  {"np": ("#29163d", "#6b21a8", "#ec4899", "#c084fc", "#ffffff"), "sp": ("#201a42", "#581c87", "#38bdf8", "#93c5fd", "#ffffff"), "curated": True},
    94:  {"np": ("#251838", "#581c87", "#dc2626", "#ffffff", "#3b0764"), "sp": ("#1f222b", "#475569", "#ef4444", "#ffffff", "#334155"), "curated": True},
    95:  {"np": ("#262930", "#94a3b8", "#64748b", "#cbd5e1", "#1e293b"), "sp": ("#2e331c", "#84a942", "#4d7c0f", "#bef264", "#1e293b"), "curated": True},
    96:  {"np": ("#3a2e16", "#facc15", "#78350f", "#fef08a", "#1e293b"), "sp": ("#381e36", "#f472b6", "#7e22ce", "#fbcfe8", "#1e293b"), "curated": True},
    97:  {"np": ("#3a3016", "#eab308", "#f8fafc", "#cbd5e1", "#1e293b"), "sp": ("#3a1f36", "#ec4899", "#fce7f3", "#e2e8f0", "#1e293b"), "curated": True},
    98:  {"np": ("#3d2216", "#ea580c", "#fef3c7", "#dc2626", "#1e293b"), "sp": ("#383116", "#eab308", "#fef9c3", "#ca8a04", "#1e293b"), "curated": True},
    99:  {"np": ("#3d1f16", "#ea580c", "#fef3c7", "#b91c1c", "#1e293b"), "sp": ("#26381c", "#84cc16", "#fef9c3", "#4d7c0f", "#1e293b"), "curated": True},
    100: {"np": ("#3d1a1c", "#dc2626", "#f8fafc", "#1e293b", "#fef08a"), "sp": ("#172845", "#2563eb", "#f8fafc", "#1e293b", "#bae6fd"), "curated": True},
    101: {"np": ("#3d1a1c", "#f8fafc", "#dc2626", "#1e293b", "#fef08a"), "sp": ("#172845", "#f8fafc", "#2563eb", "#1e293b", "#bae6fd"), "curated": True},
    102: {"np": ("#3d2432", "#fbcfe8", "#f472b6", "#facc15", "#1e293b"), "sp": ("#3a3114", "#fef08a", "#eab308", "#f59e0b", "#1e293b"), "curated": True},
    103: {"np": ("#26381c", "#d9b372", "#22c55e", "#fef3c7", "#1e293b"), "sp": ("#382618", "#c28742", "#f97316", "#fef3c7", "#1e293b"), "curated": True},
    105: {"np": ("#36281c", "#a86938", "#f8fafc", "#fef3c7", "#1e293b"), "sp": ("#1f381e", "#65a30d", "#f8fafc", "#fef9c3", "#1e293b"), "curated": True},
    106: {"np": ("#38291c", "#b88456", "#fef3c7", "#1e293b", "#ef4444"), "sp": ("#26381c", "#65a30d", "#fef9c3", "#1e293b", "#ef4444"), "curated": True},
    107: {"np": ("#362426", "#b88456", "#f472b6", "#dc2626", "#1e293b"), "sp": ("#1e3338", "#a8794b", "#60a5fa", "#2563eb", "#1e293b"), "curated": True},
    108: {"np": ("#3d2232", "#f9a8d4", "#fef08a", "#f43f5e", "#1e293b"), "sp": ("#3a3116", "#facc15", "#fef9c3", "#f43f5e", "#1e293b"), "curated": True},
    109: {"np": ("#2e1e3d", "#9333ea", "#fef08a", "#c084fc", "#1e293b"), "sp": ("#163834", "#14b8a6", "#f9a8d4", "#5eead4", "#1e293b"), "curated": True},
    110: {"np": ("#2b1a3d", "#7e22ce", "#fef08a", "#c084fc", "#1e293b"), "sp": ("#163834", "#0d9488", "#f472b6", "#5eead4", "#1e293b"), "curated": True},
    111: {"np": ("#262930", "#94a3b8", "#64748b", "#e2e8f0", "#dc2626"), "sp": ("#382419", "#c26a32", "#9a3412", "#fed7aa", "#dc2626"), "curated": True},
    112: {"np": ("#242830", "#94a3b8", "#fef3c7", "#cbd5e1", "#dc2626"), "sp": ("#333020", "#d6c496", "#fef9c3", "#e7e5e4", "#dc2626"), "curated": True},
    113: {"np": ("#3d2433", "#f9a8d4", "#ec4899", "#fffbeb", "#1e293b"), "sp": ("#1c3824", "#86efac", "#22c55e", "#fefce8", "#1e293b"), "curated": True},
    115: {"np": ("#36281c", "#a8794b", "#fef3c7", "#818cf8", "#dc2626"), "sp": ("#2d2e28", "#94a398", "#fef9c3", "#a3e635", "#dc2626"), "curated": True},
    116: {"np": ("#152f42", "#38bdf8", "#fef3c7", "#0284c7", "#dc2626"), "sp": ("#163836", "#2dd4bf", "#fef3c7", "#0d9488", "#dc2626"), "curated": True},
    117: {"np": ("#162a42", "#2563eb", "#fef3c7", "#0ea5e9", "#dc2626"), "sp": ("#271e42", "#7c3aed", "#fef3c7", "#a855f7", "#dc2626"), "curated": True},
    118: {"np": ("#3d2218", "#f8fafc", "#f97316", "#dc2626", "#38bdf8"), "sp": ("#3a2e16", "#f8fafc", "#facc15", "#f97316", "#38bdf8"), "curated": True},
    119: {"np": ("#3d2116", "#ea580c", "#f8fafc", "#1e293b", "#facc15"), "sp": ("#3a2d14", "#f59e0b", "#f8fafc", "#1e293b", "#fef08a"), "curated": True},
    120: {"np": ("#382918", "#b87943", "#facc15", "#dc2626", "#fde047"), "sp": ("#24332a", "#a3b899", "#facc15", "#38bdf8", "#fde047"), "curated": True},
    121: {"np": ("#291c40", "#7e22ce", "#facc15", "#ef4444", "#c084fc"), "sp": ("#182945", "#1d4ed8", "#facc15", "#ec4899", "#38bdf8"), "curated": True},
    122: {"np": ("#3b2232", "#f8fafc", "#ec4899", "#2563eb", "#1e293b"), "sp": ("#1f3824", "#f8fafc", "#22c55e", "#16a34a", "#1e293b"), "curated": True},
    123: {"np": ("#1c3a20", "#22c55e", "#fef3c7", "#f8fafc", "#1e293b"), "sp": ("#243a1c", "#4ade80", "#f43f5e", "#f8fafc", "#1e293b"), "curated": True},
    124: {"np": ("#3d1a26", "#dc2626", "#facc15", "#7e22ce", "#f8fafc"), "sp": ("#3b1c36", "#ec4899", "#fef08a", "#a855f7", "#f8fafc"), "curated": True},
    125: {"np": ("#3a3114", "#facc15", "#1e293b", "#fef08a", "#dc2626"), "sp": ("#3d2414", "#f97316", "#1e293b", "#fdba74", "#dc2626"), "curated": True},
    126: {"np": ("#3d1c16", "#dc2626", "#facc15", "#f97316", "#1e293b"), "sp": ("#3b1e36", "#ec4899", "#fde047", "#f472b6", "#1e293b"), "curated": True},
    127: {"np": ("#33261c", "#a8794b", "#f8fafc", "#fef3c7", "#1e293b"), "sp": ("#291e3d", "#7c3aed", "#f8fafc", "#e9d5ff", "#1e293b"), "curated": True},
    129: {"np": ("#3d2016", "#ea580c", "#facc15", "#f8fafc", "#1e293b"), "sp": ("#3b3214", "#facc15", "#fef08a", "#f8fafc", "#1e293b"), "curated": True},
    130: {"np": ("#152a45", "#2563eb", "#fef3c7", "#f8fafc", "#dc2626"), "sp": ("#3d1919", "#dc2626", "#fef3c7", "#f8fafc", "#facc15"), "curated": True},
    132: {"np": ("#2e1e3d", "#c084fc", "#a855f7", "#e9d5ff", "#0f172a"), "sp": ("#162f42", "#38bdf8", "#0284c7", "#bae6fd", "#0f172a"), "curated": True},
    134: {"np": ("#152f42", "#38bdf8", "#fef3c7", "#1d4ed8", "#1e293b"), "sp": ("#2e1c3d", "#a855f7", "#fef3c7", "#7e22ce", "#1e293b"), "curated": True},
    135: {"np": ("#3a3214", "#facc15", "#f8fafc", "#fef08a", "#1e293b"), "sp": ("#243a1a", "#84cc16", "#f8fafc", "#bef264", "#1e293b"), "curated": True},
    136: {"np": ("#3d2214", "#ea580c", "#fde68a", "#f97316", "#1e293b"), "sp": ("#3a2e14", "#eab308", "#fef9c3", "#facc15", "#1e293b"), "curated": True},
    137: {"np": ("#381f2c", "#f43f5e", "#38bdf8", "#fda4af", "#1e293b"), "sp": ("#222442", "#6366f1", "#a855f7", "#38bdf8", "#1e293b"), "curated": True},
    138: {"np": ("#182d40", "#fef3c7", "#38bdf8", "#d9b372", "#1e293b"), "sp": ("#2b1e3d", "#fef3c7", "#a855f7", "#d9b372", "#1e293b"), "curated": True},
    139: {"np": ("#162a42", "#fef3c7", "#0ea5e9", "#d97706", "#dc2626"), "sp": ("#2b1d40", "#fef3c7", "#9333ea", "#d97706", "#dc2626"), "curated": True},
    140: {"np": ("#332519", "#a86938", "#1e293b", "#78350f", "#ef4444"), "sp": ("#22381c", "#65a30d", "#1e293b", "#365314", "#ef4444"), "curated": True},
    141: {"np": ("#332519", "#a86938", "#f8fafc", "#78350f", "#ef4444"), "sp": ("#21381c", "#65a30d", "#f8fafc", "#365314", "#ef4444"), "curated": True},
    142: {"np": ("#282636", "#94a3b8", "#7c3aed", "#cbd5e1", "#f8fafc"), "sp": ("#362238", "#c084fc", "#38bdf8", "#e9d5ff", "#f8fafc"), "curated": True},
    143: {"np": ("#172d38", "#1e586e", "#fef3c7", "#0f3d4f", "#1e293b"), "sp": ("#152542", "#1d4ed8", "#fef3c7", "#1e3a8a", "#1e293b"), "curated": True},
    144: {"np": ("#152c45", "#38bdf8", "#bae6fd", "#1d4ed8", "#dc2626"), "sp": ("#1a3347", "#7dd3fc", "#f0f9ff", "#38bdf8", "#dc2626"), "curated": True},
    145: {"np": ("#3a3114", "#facc15", "#1e293b", "#f97316", "#fef08a"), "sp": ("#3d2b14", "#f59e0b", "#1e293b", "#ea580c", "#fde047"), "curated": True},
    146: {"np": ("#3d2114", "#f59e0b", "#ef4444", "#f97316", "#fde047"), "sp": ("#3d1d2e", "#f472b6", "#ef4444", "#f97316", "#fde047"), "curated": True},
    147: {"np": ("#1a2a47", "#60a5fa", "#f8fafc", "#3b82f6", "#1e293b"), "sp": ("#381e38", "#f472b6", "#f8fafc", "#ec4899", "#1e293b"), "curated": True},
    148: {"np": ("#182947", "#3b82f6", "#f8fafc", "#38bdf8", "#1e293b"), "sp": ("#381d38", "#ec4899", "#f8fafc", "#facc15", "#1e293b"), "curated": True},
    149: {"np": ("#3d2814", "#f59e0b", "#fef3c7", "#0d9488", "#1e293b"), "sp": ("#1d3820", "#4ade80", "#fef3c7", "#7e22ce", "#1e293b"), "curated": True},
    150: {"np": ("#291d3d", "#e2e8f0", "#9333ea", "#cbd5e1", "#7c3aed"), "sp": ("#1d3824", "#e2e8f0", "#22c55e", "#cbd5e1", "#16a34a"), "curated": True},
    151: {"np": ("#3d2434", "#f9a8d4", "#fce7f3", "#38bdf8", "#0284c7"), "sp": ("#162f42", "#7dd3fc", "#e0f2fe", "#2563eb", "#1d4ed8"), "curated": True},
}


def build_v43_kanto_b_body(dex: int, c1: str, c2: str, c3: str, eye: str) -> List[str] | None:
    S = OUTLINE
    s: List[str] = []

    if dex == 76:  # Golem: massive faceted boulder shell, reptilian head with underbite, muscular clawed arms & stomping feet
        s += [
            # Heavy stomping legs + white toe claws
            f'<path d="M168,354 C148,370 144,406 172,414 L224,414 C236,396 232,366 214,354 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M344,354 C364,370 368,406 340,414 L288,414 C276,396 280,366 298,354 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="154,412 164,394 176,412" fill="#f8fafc" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<polygon points="184,414 196,396 208,414" fill="#f8fafc" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<polygon points="304,414 316,396 328,414" fill="#f8fafc" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<polygon points="336,412 348,394 358,412" fill="#f8fafc" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            # Huge hexagonal-plated boulder shell
            f'<path d="M128,256 C122,166 184,112 256,112 C328,112 390,166 384,256 C380,336 326,382 256,382 C186,382 132,336 128,256 Z" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            # Geometric rock plate facets across boulder shell
            f'<polygon points="198,136 256,118 314,136 294,196 218,196" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="140,214 196,174 218,196 196,266 136,264" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="372,214 316,174 294,196 316,266 376,264" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="154,324 202,290 256,318 232,374 176,360" fill="{c3}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<polygon points="358,324 310,290 256,318 280,374 336,360" fill="{c3}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            cel_highlight(218, 152, 34, 16, -24, 0.24),
            cel_shadow("M376,232 C384,316 328,380 256,380 C316,366 360,312 366,232 Z", 0.22),
            # Muscular arms protruding from shell sides with 3-claw fists
            f'<path d="M148,258 C108,266 84,302 98,334 C112,354 148,346 164,318 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M364,258 C404,266 428,302 414,334 C400,354 364,346 348,318 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="94,334 86,354 108,348" fill="#f8fafc" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            f'<polygon points="418,334 426,354 404,348" fill="#f8fafc" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            # Reptilian tortoise-like head jutting from front of boulder
            f'<path d="M206,236 C210,196 302,196 306,236 C312,268 292,294 256,294 C220,294 200,268 206,236 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            *fierce_eyes(230, 282, 238, w=28, h=16, iris=eye, sclera="#ffffff"),
            # Jawline + twin small upward fangs
            f'<path d="M222,268 Q256,282 290,268" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
            f'<polygon points="232,272 238,258 244,274" fill="#f8fafc" stroke="{S}" stroke-width="3.5" stroke-linejoin="round"/>',
            f'<polygon points="268,274 274,258 280,272" fill="#f8fafc" stroke="{S}" stroke-width="3.5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 77:  # Ponyta: graceful cream pony with blazing flame mane, tail, fetlocks & dark hooves
        s += [
            # Flowing blazing flame tail behind rump
            f'<path d="M326,288 C382,256 424,202 394,154 C382,188 366,196 368,162 C336,198 332,248 312,276 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M324,284 C368,258 396,218 378,184 C356,216 342,248 316,274 Z" fill="{c2}" stroke="none"/>',
            # Back legs + hooves
            f'<path d="M294,322 L318,402 L342,398 L318,314 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="318,396 342,392 346,414 318,414" fill="{eye}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<path d="M266,326 L278,404 L302,404 L290,322 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="278,396 302,396 304,416 276,416" fill="{eye}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Front legs (one prancing slightly forward)
            f'<path d="M188,320 L166,400 L190,404 L212,320 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="164,394 190,398 186,416 160,412" fill="{eye}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<path d="M214,324 L212,406 L236,406 L238,324 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="212,396 236,396 238,416 210,416" fill="{eye}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Fetlock ankle flames
            f'<polygon points="186,374 206,356 202,388" fill="{c2}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<polygon points="326,370 350,352 344,386" fill="{c2}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            # Sleek equine torso + arched neck
            f'<path d="M178,274 C182,232 238,236 292,246 C332,254 344,296 322,326 C296,348 214,348 186,324 C172,310 174,290 178,274 Z" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            cel_shadow("M332,286 C330,324 294,346 218,342 C276,338 312,320 322,284 Z", 0.16),
            # Fiery blazing mane streaming up from neck & crown
            f'<path d="M204,248 C222,196 266,144 252,88 C236,118 220,124 218,92 C192,126 178,162 184,202 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M202,240 C216,198 244,162 234,122 C214,152 198,176 196,214 Z" fill="{c2}" stroke="none"/>',
            # Slender arched neck & equine head + pointed ears
            f'<path d="M180,276 C176,226 184,186 196,162 L232,188 C224,222 222,256 226,282 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="184,162 174,116 206,146" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<polygon points="212,158 224,114 236,154" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M142,208 C144,174 176,146 212,152 C238,158 244,192 226,216 C206,232 162,238 146,226 C140,220 140,214 142,208 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_highlight(192, 170, 18, 9, -20, 0.30),
            # Expressive dark equine eye & nostril
            *cute_eyes(184, 184, 190, r=11.5, iris=eye, sclera="#ffffff"),
            f'<circle cx="154" cy="212" r="3.5" fill="{S}"/>',
            f'<path d="M150,222 Q164,228 176,222" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 78:  # Rapidash: tall regal unicorn with spiral forehead horn, sweeping flame mane & tail, galloping stance
        s += [
            # Massive billowing flame tail
            f'<path d="M332,270 C392,238 440,180 414,126 C398,162 380,174 384,132 C348,168 336,220 318,262 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M328,266 C378,238 410,192 394,158 C368,192 348,224 322,258 Z" fill="{c2}" stroke="none"/>',
            # Long powerful galloping legs + hooves
            f'<path d="M300,308 L342,398 L366,390 L324,298 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="342,390 366,382 372,406 344,412" fill="{S}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M276,314 L298,406 L322,404 L300,310 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="298,398 322,396 324,416 296,416" fill="{S}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M188,308 L142,386 L166,396 L212,314 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="140,380 164,390 156,410 132,398" fill="{S}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M214,316 L204,406 L228,406 L236,316 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="204,398 228,398 228,416 202,416" fill="{S}" stroke="{S}" stroke-width="5"/>',
            # Fetlock flames
            f'<polygon points="164,364 188,342 184,378" fill="{c2}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<polygon points="338,358 368,334 360,374" fill="{c2}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            # Sweeping fiery mane flowing back from crown down neck
            f'<path d="M212,248 C242,196 298,144 294,76 C266,112 246,120 250,80 C216,114 192,158 194,212 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M210,238 C236,196 276,154 270,112 C242,144 218,176 208,214 Z" fill="{c2}" stroke="none"/>',
            # Sleek muscular body & tall regal neck
            f'<path d="M174,268 C184,228 248,230 302,242 C340,250 350,290 326,318 C298,340 212,340 184,316 C168,302 168,284 174,268 Z" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            cel_shadow("M336,280 C334,314 294,338 214,334 C278,330 314,312 326,278 Z", 0.16),
            f'<path d="M178,272 C176,214 184,166 200,136 L236,164 C224,202 222,244 226,278 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Pointed ears + sculpted unicorn head + iconic SPIRAL HORN
            f'<polygon points="188,138 182,92 212,126" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<polygon points="214,136 228,94 238,134" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M132,190 C138,154 174,126 212,134 C238,142 242,174 222,198 C200,214 152,222 136,208 C130,202 130,196 132,190 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Signature Rapidash unicorn horn!
            f'<polygon points="164,148 98,86 184,132" fill="{eye}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M148,132 L162,124 M130,116 L144,108 M114,102 L126,96" stroke="{S}" stroke-width="3.5" stroke-linecap="round"/>',
            cel_highlight(192, 152, 18, 8, -20, 0.28),
            # Sharp proud eye
            f'<polygon points="166,170 198,162 194,182 168,184" fill="#ffffff" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<circle cx="182" cy="174" r="6" fill="{c3}"/>',
            f'<circle cx="180" cy="172" r="2.2" fill="#ffffff"/>',
        ]
        return s

    if dex == 79:  # Slowpoke: lounging dopey pink hippo-salamander with curled cream-tipped tail & big tan snout
        s += [
            # Curled pink tail with iconic cream tip!
            f'<path d="M318,326 C388,334 426,282 404,232 C392,206 362,216 364,244 C366,274 344,296 314,298 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M404,232 C392,206 362,216 364,244 C368,256 388,258 400,248 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Four stubby clawed feet
            f'<ellipse cx="164" cy="378" rx="34" ry="22" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="242" cy="386" rx="32" ry="20" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="326" cy="376" rx="34" ry="22" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="142,386 152,374 162,388" fill="#f8fafc" stroke="{S}" stroke-width="3.5" stroke-linejoin="round"/>',
            f'<polygon points="224,394 234,382 244,396" fill="#f8fafc" stroke="{S}" stroke-width="3.5" stroke-linejoin="round"/>',
            f'<polygon points="310,384 320,372 330,386" fill="#f8fafc" stroke="{S}" stroke-width="3.5" stroke-linejoin="round"/>',
            # Plump lounging body + cream belly
            f'<path d="M138,314 C138,242 204,218 268,224 C332,230 364,274 352,330 C340,374 282,384 226,380 C168,376 138,354 138,314 Z" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M174,342 Q248,378 320,342 Q296,374 244,376 Q194,374 174,342 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            cel_shadow("M348,280 C354,334 316,376 238,378 C294,368 332,334 340,280 Z", 0.16),
            # Curled stubby ears + round dopey head
            f'<path d="M150,202 C126,184 134,148 164,158 C176,164 176,186 168,200 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M266,184 C284,156 312,164 302,194 C296,208 278,210 266,204 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M142,232 C142,166 206,144 256,158 C296,170 304,224 280,266 C256,294 182,296 154,272 C144,262 142,248 142,232 Z" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_highlight(212, 174, 28, 12, -16, 0.28),
            # Wide cream snout & vacant happy smile
            f'<ellipse cx="196" cy="256" rx="64" ry="38" fill="{c2}" stroke="{S}" stroke-width="7.5"/>',
            f'<path d="M152,258 Q196,278 240,256" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
            f'<circle cx="174" cy="240" r="3.5" fill="{S}"/><circle cx="212" cy="240" r="3.5" fill="{S}"/>',
            # Signature huge blank wide-set Slowpoke eyes with tiny centered pupils!
            f'<ellipse cx="174" cy="204" rx="19" ry="16" fill="#ffffff" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="242" cy="208" rx="19" ry="16" fill="#ffffff" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="174" cy="204" r="5" fill="{eye}"/><circle cx="242" cy="208" r="5" fill="{eye}"/>',
            f'<circle cx="170" cy="198" r="2.5" fill="#ffffff"/><circle cx="238" cy="202" r="2.5" fill="#ffffff"/>',
        ]
        return s

    if dex == 80:  # Slowbro: bipedal pink Slowpoke with striped cream belly & giant spiral-spiked Shellder clamped on tail!
        s += [
            # Giant spiral Shellder shell clamped onto tail on right side!
            f'<path d="M306,336 C332,292 384,266 422,298 C444,324 434,376 390,394 C352,406 310,382 306,336 Z" fill="{c3}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Spiral ridges & white horn spikes on Shellder tail shell
            f'<path d="M332,332 Q368,308 402,326 M326,360 Q368,342 410,358" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
            f'<polygon points="364,284 378,256 392,288" fill="#f8fafc" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<polygon points="416,316 446,310 426,338" fill="#f8fafc" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<polygon points="410,368 438,382 398,388" fill="#f8fafc" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            # Shellder's grumpy eyes peeking from the base of the shell
            f'<circle cx="332" cy="340" r="8" fill="#ffffff" stroke="{S}" stroke-width="4"/><circle cx="332" cy="340" r="3.5" fill="{S}"/>',
            f'<circle cx="354" cy="346" r="8" fill="#ffffff" stroke="{S}" stroke-width="4"/><circle cx="354" cy="346" r="3.5" fill="{S}"/>',
            # Heavy bipedal feet with white claws
            f'<ellipse cx="176" cy="392" rx="38" ry="22" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="272" cy="392" rx="38" ry="22" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="150,400 162,386 172,402" fill="#f8fafc" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            f'<polygon points="274,402 286,386 296,400" fill="#f8fafc" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            # Plump upright Slowbro torso + horizontal-striped cream belly
            f'<path d="M138,294 C138,224 186,196 226,196 C272,196 318,228 318,298 C318,364 282,394 226,394 C170,394 138,360 138,294 Z" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<ellipse cx="224" cy="316" rx="64" ry="62" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<path d="M170,296 Q224,312 278,296 M164,324 Q224,340 284,324 M174,350 Q224,364 274,350" fill="none" stroke="{S}" stroke-width="4.5" opacity="0.65" stroke-linecap="round"/>',
            cel_shadow("M312,262 C320,324 290,384 226,392 C274,380 302,334 304,262 Z", 0.16),
            # Short stubby arms
            f'<path d="M148,266 C116,272 104,296 122,314 C138,324 156,312 162,296 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M300,266 C330,272 342,294 326,312 C310,322 294,312 288,296 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Curled ears + dopey Slowbro head + cream muzzle
            f'<path d="M168,144 C146,126 154,96 182,110 C192,118 190,136 184,146 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M276,144 C298,126 290,96 262,110 C252,118 254,136 260,146 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<ellipse cx="222" cy="176" rx="68" ry="56" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            cel_highlight(202, 144, 24, 10, -18, 0.28),
            f'<ellipse cx="222" cy="204" rx="54" ry="30" fill="{c2}" stroke="{S}" stroke-width="6.5"/>',
            f'<path d="M188,206 Q222,222 256,206" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
            f'<ellipse cx="196" cy="166" rx="16" ry="14" fill="#ffffff" stroke="{S}" stroke-width="5"/><circle cx="196" cy="166" r="4.5" fill="{eye}"/>',
            f'<ellipse cx="248" cy="166" rx="16" ry="14" fill="#ffffff" stroke="{S}" stroke-width="5"/><circle cx="248" cy="166" r="4.5" fill="{eye}"/>',
        ]
        return s

    if dex == 81:  # Magnemite: gleaming metallic sphere, top & side Philips screws, twin U-shaped red/blue magnets & huge central eye
        s += [
            # Left U-shaped horseshoe magnet (red top tip, blue bottom tip)
            f'<path d="M182,222 L116,208 C92,208 86,232 104,242 L152,250 L152,282 L104,290 C86,300 92,324 116,324 L182,310 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="96,214 130,218 128,244 96,238" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="96,294 128,288 130,314 96,318" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Right U-shaped horseshoe magnet (blue top tip, red bottom tip)
            f'<path d="M330,222 L396,208 C420,208 426,232 408,242 L360,250 L360,282 L408,290 C426,300 420,324 396,324 L330,310 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="416,214 382,218 384,244 416,238" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="416,294 384,288 382,314 416,318" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Top vertical screw bolt
            f'<rect x="242" y="138" width="28" height="44" rx="4" fill="{eye}" stroke="{S}" stroke-width="7"/>',
            f'<path d="M222,138 C222,112 290,112 290,138 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<line x1="256" y1="116" x2="256" y2="136" stroke="{S}" stroke-width="5"/>',
            # Lower pair of small Philips screw heads
            f'<circle cx="212" cy="348" r="18" fill="{c1}" stroke="{S}" stroke-width="6.5"/>',
            f'<path d="M202,348 L222,348 M212,338 L212,358" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
            f'<circle cx="300" cy="348" r="18" fill="{c1}" stroke="{S}" stroke-width="6.5"/>',
            f'<path d="M290,348 L310,348 M300,338 L300,358" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
            # Metallic spherical core + cel-shading sheen
            f'<circle cx="256" cy="264" r="88" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            cel_highlight(218, 214, 30, 16, -30, 0.36),
            cel_shadow("M336,226 C352,282 318,348 248,350 C298,338 330,292 332,226 Z", 0.20),
            # Huge iconic central mechanical eye
            f'<circle cx="256" cy="264" r="46" fill="#ffffff" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="264" r="16" fill="{S}"/>',
            f'<circle cx="246" cy="252" r="7" fill="#ffffff"/>',
            # Subtle electric spark arcs
            f'<path d="M112,172 L126,184 L118,194" fill="none" stroke="#fde047" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M400,172 L386,184 L394,194" fill="none" stroke="#fde047" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 82:  # Magneton: triad of 3 interlocked Magnemites (1 top + 2 lower), 6 horseshoe magnets & electric arcs
        s += [
            # Electric arcs crackling between the 3 spheres
            f'<path d="M204,196 L186,228 L206,242" fill="none" stroke="#fde047" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M308,196 L326,228 L306,242" fill="none" stroke="#fde047" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>',
            # Left outer horseshoe magnet (bottom-left unit)
            f'<path d="M138,284 L90,276 C72,276 70,296 86,302 L118,308 L118,334 L86,340 C70,348 72,366 90,366 L138,358 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="78,280 104,284 102,302 78,298" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<polygon points="78,342 102,338 104,356 78,360" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            # Right outer horseshoe magnet (bottom-right unit)
            f'<path d="M374,284 L422,276 C440,276 442,296 426,302 L394,308 L394,334 L426,340 C442,348 440,366 422,366 L374,358 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="434,280 408,284 410,302 434,298" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<polygon points="434,342 410,338 408,356 434,360" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            # Top unit left & right angled magnets
            f'<path d="M202,148 L156,126 C138,120 130,138 144,148 L174,162 L166,184 L136,178 C120,178 118,196 134,202 L184,208 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="140,126 164,136 158,152 134,142" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<path d="M310,148 L356,126 C374,120 382,138 368,148 L338,162 L346,184 L376,178 C392,178 394,196 378,202 L328,208 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="372,126 348,136 354,152 378,142" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            # Top crown screw
            f'<rect x="244" y="88" width="24" height="34" fill="{eye}" stroke="{S}" stroke-width="6"/>',
            f'<path d="M226,90 C226,68 286,68 286,90 Z" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            # Bottom-left & bottom-right Magneton orbs
            f'<circle cx="192" cy="318" r="64" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<circle cx="320" cy="318" r="64" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            # Top center Magneton orb
            f'<circle cx="256" cy="186" r="68" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_highlight(230, 148, 22, 12, -26, 0.34),
            cel_highlight(168, 286, 18, 10, -26, 0.30),
            cel_highlight(296, 286, 18, 10, -26, 0.30),
            # Three expressive mechanical eyes
            f'<circle cx="256" cy="186" r="32" fill="#ffffff" stroke="{S}" stroke-width="6"/><circle cx="256" cy="186" r="11" fill="{S}"/><circle cx="249" cy="179" r="4.5" fill="#ffffff"/>',
            f'<circle cx="192" cy="318" r="28" fill="#ffffff" stroke="{S}" stroke-width="6"/><circle cx="192" cy="318" r="10" fill="{S}"/><circle cx="186" cy="312" r="4" fill="#ffffff"/>',
            f'<circle cx="320" cy="318" r="28" fill="#ffffff" stroke="{S}" stroke-width="6"/><circle cx="320" cy="318" r="10" fill="{S}"/><circle cx="314" cy="312" r="4" fill="#ffffff"/>',
        ]
        return s

    if dex == 84:  # Doduo: fluffy round kiwi-ostrich body, two long diverging necks, two fierce feathered heads & running legs
        s += [
            # Tall slender running ostrich legs + 3-toed feet
            f'<path d="M226,334 L208,402 L176,412 M208,402 L206,418 M208,402 L232,412" fill="none" stroke="{S}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M226,334 L208,402 L176,412 M208,402 L206,418 M208,402 L232,412" fill="none" stroke="{c2}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M286,334 L306,402 L282,412 M306,402 L308,418 M306,402 L338,412" fill="none" stroke="{S}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M286,334 L306,402 L282,412 M306,402 L308,418 M306,402 L338,412" fill="none" stroke="{c2}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>',
            # Fluffy feathered round body
            f'<path d="M168,292 C164,234 206,204 256,204 C306,204 348,234 344,292 C340,342 302,366 256,366 C210,366 172,342 168,292 Z" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M196,282 Q226,298 256,282 Q286,298 316,282" fill="none" stroke="{c3}" stroke-width="5" stroke-linecap="round" opacity="0.65"/>',
            cel_shadow("M340,264 C346,318 308,364 256,364 C302,354 330,316 332,264 Z", 0.18),
            # Twin diverging slender necks
            f'<path d="M214,230 C196,192 178,162 176,144 L204,146 C206,168 224,196 240,224 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M298,230 C316,192 334,162 336,144 L308,146 C306,168 288,196 272,224 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Left head + spiky crest + pointed beak
            f'<polygon points="168,108 158,76 184,100 194,74 200,106" fill="{c1}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<circle cx="182" cy="136" r="40" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="146,134 98,146 148,158" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            cel_highlight(176, 114, 14, 7, -18, 0.25),
            f'<circle cx="170" cy="132" r="9" fill="#ffffff" stroke="{S}" stroke-width="4"/><circle cx="168" cy="132" r="4.5" fill="{eye}"/><circle cx="166" cy="129" r="2" fill="#ffffff"/>',
            # Right head + spiky crest + pointed beak
            f'<polygon points="312,106 318,74 328,100 354,76 344,108" fill="{c1}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<circle cx="330" cy="136" r="40" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="366,134 414,146 364,158" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            cel_highlight(324, 114, 14, 7, -18, 0.25),
            f'<circle cx="342" cy="132" r="9" fill="#ffffff" stroke="{S}" stroke-width="4"/><circle cx="344" cy="132" r="4.5" fill="{eye}"/><circle cx="342" cy="129" r="2" fill="#ffffff"/>',
        ]
        return s

    if dex == 85:  # Dodrio: three fierce crested heads with black-and-tan necks, fanned tail plumes & powerful runner legs
        s += [
            # Iconic 3-plume fan tail rising behind body
            f'<path d="M222,226 L194,166 L236,196 L256,148 L276,196 L318,166 L290,226 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Powerful muscular legs + talons
            f'<path d="M222,340 L198,402 L166,412 M198,402 L198,418 M198,402 L222,412" fill="none" stroke="{S}" stroke-width="15" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M222,340 L198,402 L166,412 M198,402 L198,418 M198,402 L222,412" fill="none" stroke="{eye}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M290,340 L314,402 L290,412 M314,402 L314,418 M314,402 L346,412" fill="none" stroke="{S}" stroke-width="15" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M290,340 L314,402 L290,412 M314,402 L314,418 M314,402 L346,412" fill="none" stroke="{eye}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>',
            # Broad shaggy plumage body
            f'<path d="M164,296 C158,236 202,208 256,208 C310,208 354,236 348,296 C344,344 304,368 256,368 C208,368 168,344 164,296 Z" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_shadow("M342,268 C348,320 310,366 256,366 C302,356 332,318 334,268 Z", 0.18),
            # Three sleek black necks fanning out (left, center-tall, right)
            f'<path d="M206,236 C174,202 150,174 146,154 L170,152 C176,172 198,198 226,226 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M244,226 L244,126 L268,126 L268,226 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M306,236 C338,202 362,174 366,154 L342,152 C336,172 314,198 286,226 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Left head with black V-crest & sharp beak
            f'<polygon points="134,118 118,86 150,112 164,86 168,118" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<circle cx="152" cy="144" r="34" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            f'<polygon points="122,140 78,150 124,162" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="134,134 156,140 152,150 134,146" fill="#ffffff" stroke="{S}" stroke-width="3.5"/><circle cx="144" cy="142" r="3.5" fill="{S}"/>',
            # Center head (tallest, fiercest)
            f'<polygon points="238,88 232,52 256,82 280,52 274,88" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="112" r="35" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            f'<polygon points="242,118 256,154 270,118" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            *fierce_eyes(240, 272, 108, w=18, h=11, iris="#1e293b", sclera="#ffffff"),
            # Right head with black V-crest & sharp beak
            f'<polygon points="344,118 348,86 362,112 394,86 378,118" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<circle cx="360" cy="144" r="34" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            f'<polygon points="390,140 434,150 388,162" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="378,134 356,140 360,150 378,146" fill="#ffffff" stroke="{S}" stroke-width="3.5"/><circle cx="368" cy="142" r="3.5" fill="{S}"/>',
        ]
        return s

    if dex == 86:  # Seel: playful white sea lion with forehead ice horn, twin flippers, split tail, fangs & sticking-out pink tongue
        s += [
            # Split mermaid-like tail fins curling up right
            f'<path d="M318,324 C368,318 408,286 420,248 C398,256 382,272 374,284 C392,280 416,292 426,314 C394,326 358,348 318,354 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M332,334 Q376,316 404,274" fill="none" stroke="{c2}" stroke-width="5" stroke-linecap="round"/>',
            # Sleek curving sea-lion torso
            f'<path d="M148,310 C148,246 190,214 248,228 C306,242 346,294 340,342 C334,376 280,388 222,382 C170,376 148,348 148,310 Z" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_shadow("M336,304 C344,348 308,382 224,380 C282,374 322,346 330,304 Z", 0.14),
            # Front flipper tucked out left + right flipper
            f'<path d="M162,324 C116,336 96,368 124,386 C152,396 184,374 196,348 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M254,344 C264,378 294,394 316,378 C324,364 304,336 280,328 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Cute round head + iconic forehead horn
            f'<polygon points="198,154 214,104 234,154" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<circle cx="218" cy="212" r="68" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_highlight(192, 174, 24, 12, -24, 0.45),
            # Expressive eyes + nose + smiling snout with twin tiny fangs & playful pink tongue!
            *cute_eyes(188, 244, 200, r=12, iris=eye, sclera="#ffffff"),
            f'<path d="M168,236 C168,216 206,216 216,232 C226,216 264,216 264,236 C264,254 242,260 216,252 C190,260 168,254 168,236 Z" fill="{c1}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="216" cy="224" rx="10" ry="7" fill="{S}"/>',
            # Cheeky pink tongue sticking out!
            f'<path d="M202,250 C200,282 232,282 230,250 Z" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<line x1="216" y1="252" x2="216" y2="270" stroke="{S}" stroke-width="3.5" stroke-linecap="round"/>',
            # Twin cute white tusks on upper lip
            f'<polygon points="184,250 190,264 198,252" fill="#ffffff" stroke="{S}" stroke-width="3.5" stroke-linejoin="round"/>',
            f'<polygon points="234,252 242,264 248,250" fill="#ffffff" stroke="{S}" stroke-width="3.5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 87:  # Dewgong: graceful long snow-white seal mermaid with sweeping ribbon tail, tall brow horn & gentle smile
        s += [
            # Flowing split ribbon-like tail fins arcing gracefully up right
            f'<path d="M312,324 C368,312 418,266 430,208 C402,226 382,252 372,272 C398,268 424,288 432,324 C394,344 352,366 306,368 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M324,336 C364,322 396,288 412,240" fill="none" stroke="{c2}" stroke-width="7" stroke-linecap="round"/>',
            # Long graceful S-curved body
            f'<path d="M142,328 C132,278 164,234 192,194 C216,162 252,190 256,238 C262,286 304,306 340,322 C350,358 310,388 236,386 C176,384 148,362 142,328 Z" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_shadow("M336,326 C334,368 286,386 210,382 C272,374 316,356 328,324 Z", 0.14),
            # Graceful long front flippers
            f'<path d="M168,326 C114,342 88,378 118,396 C152,406 196,380 212,348 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M254,348 C272,386 310,404 334,386 C342,368 314,336 282,330 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Regal head + sharp forehead horn + small side fins/ears
            f'<polygon points="200,136 218,80 236,136" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="154,186 130,174 156,204" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="282,186 306,174 280,204" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<ellipse cx="218" cy="186" rx="62" ry="54" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_highlight(196, 154, 22, 10, -24, 0.45),
            # Serene eyes, snout & subtle tusks
            *cute_eyes(190, 246, 178, r=11, iris=eye, sclera="#ffffff"),
            f'<path d="M180,208 Q218,224 256,208" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
            f'<ellipse cx="218" cy="198" rx="8" ry="5.5" fill="{S}"/>',
            f'<polygon points="196,214 202,226 208,214" fill="#ffffff" stroke="{S}" stroke-width="3.5" stroke-linejoin="round"/>',
            f'<polygon points="228,214 234,226 240,214" fill="#ffffff" stroke="{S}" stroke-width="3.5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 88:  # Grimer: bubbling purple toxic sludge mound with raised dripping arms, wide gaping mouth & crazy eyes
        s += [
            # Melting puddle base spreading across ground
            f'<path d="M96,386 C90,360 132,344 176,348 C222,340 292,340 338,348 C384,344 422,362 414,388 C404,412 346,416 256,414 C166,416 106,410 96,386 Z" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            # Raised dripping left & right sludge arms
            f'<path d="M158,284 C112,262 94,216 122,192 C142,182 158,204 162,226 C170,212 184,222 184,244 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M354,284 C400,262 418,216 390,192 C370,182 354,204 350,226 C342,212 328,222 328,244 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Main lumpy ooze mound body
            f'<path d="M138,376 C126,312 146,236 184,186 C206,154 236,138 258,154 C282,136 314,158 332,192 C366,242 384,312 374,376 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Glossy toxic slime highlight blobs & drips
            f'<path d="M188,196 C204,166 238,158 248,184 C236,196 206,204 188,196 Z" fill="{c2}" opacity="0.72"/>',
            f'<circle cx="130" cy="378" r="14" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="384" cy="380" r="12" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="322" cy="348" r="10" fill="{c2}" opacity="0.65"/>',
            cel_shadow("M366,274 C380,328 364,394 256,410 C318,396 354,344 358,274 Z", 0.22),
            # Huge drooping toothless grin + deep purple inner throat
            f'<path d="M182,282 Q256,310 330,282 C336,334 298,358 256,358 C214,358 176,334 182,282 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M214,344 Q256,316 298,344 Q256,358 214,344 Z" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            # Dripping slime strand inside mouth
            f'<path d="M236,294 L240,322 M278,294 L274,316" stroke="{c1}" stroke-width="7" stroke-linecap="round"/>',
            # Wild asymmetrical wide Grimer eyes
            f'<ellipse cx="216" cy="236" rx="26" ry="22" fill="#ffffff" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="294" cy="240" rx="22" ry="18" fill="#ffffff" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="220" cy="238" r="8" fill="{S}"/><circle cx="290" cy="242" r="7" fill="{S}"/>',
            f'<circle cx="216" cy="232" r="3" fill="{eye}"/><circle cx="286" cy="236" r="3" fill="{eye}"/>',
        ]
        return s

    if dex == 89:  # Muk: towering hulking toxic ooze wave with massive reaching clawed sludge arm, fierce scowl & wide drooling maw
        s += [
            # Wide spreading toxic sludge pool
            f'<path d="M84,392 C82,358 136,336 256,340 C376,336 430,358 428,392 C424,418 352,422 256,420 C160,422 88,418 84,392 Z" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            # Hulking hunched wave-like sludge torso
            f'<path d="M124,384 C110,308 130,206 188,148 C222,114 282,114 316,148 C374,206 398,308 386,384 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Massive reaching left sludge claw arm + right resting sludge arm
            f'<path d="M158,274 C104,254 68,202 88,162 C102,146 126,158 132,184 C144,162 164,174 164,202 C176,188 192,202 186,230 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M352,292 C398,292 426,326 408,362 C390,382 354,376 342,350 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Dripping toxic crest folds & bubbles
            f'<path d="M186,168 C212,134 268,128 292,158 C264,172 216,178 186,168 Z" fill="{c2}" opacity="0.68"/>',
            f'<circle cx="116" cy="390" r="14" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="398" cy="394" r="12" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            cel_shadow("M376,262 C394,324 374,404 256,418 C326,404 366,342 368,262 Z", 0.22),
            # Massive cavernous roaring mouth with hanging ooze strands
            f'<path d="M172,272 Q256,300 340,272 C348,334 306,368 256,368 C206,368 164,334 172,272 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M206,352 Q256,318 306,352 Q256,368 206,352 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M214,284 L218,324 M256,292 L256,334 M298,284 L294,320" stroke="{c1}" stroke-width="8" stroke-linecap="round"/>',
            # Heavy scowling fierce eyes beneath overhanging sludge brow
            *fierce_eyes(214, 298, 224, w=40, h=22, iris="#0f172a", sclera="#ffffff"),
            f'<path d="M176,196 Q216,216 256,210 Q296,216 336,196" fill="none" stroke="{S}" stroke-width="7" stroke-linecap="round"/>',
        ]
        return s

    if dex == 90:  # Shellder: hinged purple bivalve clam with spiked shell ridges, black pearl head, wide eyes & long pink tongue
        s += [
            # Lower hinged scalloped shell half
            f'<path d="M124,274 C118,342 178,386 256,386 C334,386 394,342 388,274 L350,256 L162,256 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Shell corner spikes (lower)
            f'<polygon points="134,324 98,342 146,352" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<polygon points="378,324 414,342 366,352" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Pitch-black pearl body inside open shell mouth
            f'<ellipse cx="256" cy="276" rx="92" ry="62" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            # Iconic big playful pink tongue lolling out over bottom shell!
            f'<path d="M226,304 C216,356 236,410 264,406 C294,402 296,348 282,304 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M256,310 Q254,352 260,384" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
            # Wide expressive Shellder eyes inside dark pearl
            f'<ellipse cx="218" cy="264" rx="22" ry="26" fill="{eye}" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="294" cy="264" rx="22" ry="26" fill="{eye}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="222" cy="266" r="8" fill="{S}"/><circle cx="290" cy="266" r="8" fill="{S}"/>',
            f'<circle cx="214" cy="254" r="4.5" fill="#ffffff"/><circle cx="284" cy="254" r="4.5" fill="#ffffff"/>',
            # Upper domed scalloped shell lid with twin side horns
            f'<polygon points="154,174 114,140 184,146" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="358,174 398,140 328,146" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M116,256 C118,162 182,126 256,126 C330,126 394,162 396,256 Q326,222 256,232 Q186,222 116,256 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Scallop shell grooves + cel highlight
            f'<path d="M196,144 Q188,192 178,236 M256,130 L256,230 M316,144 Q324,192 334,236" fill="none" stroke="{S}" stroke-width="5" opacity="0.65" stroke-linecap="round"/>',
            cel_highlight(218, 162, 34, 14, -18, 0.30),
        ]
        return s

    if dex == 91:  # Cloyster: tall armored spiky vertical oyster shell, grey layered inner shell, dark grinning pearl & crown spike
        s += [
            # Radiating outer heavy shell spikes (6 iconic spikes)
            f'<polygon points="150,186 92,148 168,144" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="362,186 420,148 344,144" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="122,262 66,258 128,292" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="390,262 446,258 384,292" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="154,352 104,386 178,378" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="358,352 408,386 334,378" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Tall top crown horn
            f'<polygon points="222,126 256,64 290,126" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Outer vertical armored oyster carapace
            f'<path d="M122,262 C122,154 184,104 256,104 C328,104 390,154 390,262 C390,362 330,414 256,414 C182,414 122,362 122,262 Z" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            cel_highlight(192, 160, 26, 12, -32, 0.26),
            # Layered pale grey-blue inner vertical clam shell
            f'<path d="M158,262 C158,176 202,134 256,134 C310,134 354,176 354,262 C354,344 310,388 256,388 C202,388 158,344 158,262 Z" fill="{c3}" stroke="{S}" stroke-width="7.5"/>',
            f'<path d="M180,262 C180,192 214,158 256,158 C298,158 332,192 332,262 C332,330 298,366 256,366 C214,366 180,330 180,262 Z" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            # Pitch-black Cloyster pearl head inside shell + tiny forehead horn
            f'<circle cx="256" cy="264" r="66" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="246,204 256,174 266,204" fill="{c3}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            # Menacing angled eyes + wicked toothy smirk
            *fierce_eyes(228, 284, 256, w=32, h=18, iris="#0f172a", sclera=eye),
            f'<path d="M222,296 Q256,318 290,296 Q256,304 222,296 Z" fill="#ffffff" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 93:  # Haunter: floating jagged spectral head with 6 trailing spikes, detached 3-fingered hands & huge jagged grin
        s += [
            # Spectral glowing aura mist behind body
            f'<path d="M152,272 C122,216 146,126 218,112 C258,92 332,114 356,174 C382,232 346,324 264,376 C212,354 172,318 152,272 Z" fill="{c3}" opacity="0.22"/>',
            # Detached floating left ghostly clawed hand
            f'<path d="M84,296 C78,266 102,250 116,272 L126,246 C136,242 146,256 140,276 L158,260 C168,264 166,284 152,298 L162,334 C138,348 98,334 84,296 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Detached floating right ghostly clawed hand
            f'<path d="M428,296 C434,266 410,250 396,272 L386,246 C376,242 366,256 372,276 L354,260 C344,264 346,284 360,298 L350,334 C374,348 414,334 428,296 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Iconic jagged triangular Haunter body with 3 swept spikes on each side & pointed tail
            f'<path d="M256,118 L294,136 L342,96 L332,162 L388,148 L348,214 L384,234 L334,274 L302,344 L256,406 L210,344 L178,274 L128,234 L164,214 L124,148 L180,162 L170,96 L218,136 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(232, 162, 26, 12, -20, 0.24),
            cel_shadow("M342,216 L330,274 L300,342 L256,402 C288,354 316,294 328,224 Z", 0.22),
            # Wide jagged gaping ghostly mouth (pink normal / BLUE shiny!)
            f'<path d="M188,264 L212,282 L228,264 L244,284 L256,264 L268,284 L284,264 L300,282 L324,264 C324,318 294,346 256,346 C218,346 188,318 188,264 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M214,322 Q256,302 298,322 Q256,344 214,322 Z" fill="{c3}" opacity="0.45"/>',
            # Sharp menacing triangular white Haunter eyes
            f'<polygon points="184,200 246,232 232,254 190,246" fill="{eye}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="328,200 266,232 280,254 322,246" fill="{eye}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<circle cx="222" cy="232" r="7" fill="{S}"/><circle cx="290" cy="232" r="7" fill="{S}"/>',
            f'<circle cx="218" cy="228" r="2.8" fill="#ffffff"/><circle cx="286" cy="228" r="2.8" fill="#ffffff"/>',
        ]
        return s

    if dex == 94:  # Gengar: chunky shadowy imp with twin tall pointed ears, spiky head crest, wide crescent white grin & crimson eyes
        s += [
            # Pointed stubby shadow tail peeking right
            f'<polygon points="334,332 406,356 352,388" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Short chunky clawed feet
            f'<path d="M158,364 C144,394 164,414 206,412 L222,374 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M354,364 C368,394 348,414 306,412 L290,374 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Outstretched stubby shadow arms with 3 claws
            f'<path d="M148,262 C102,258 84,284 102,312 C118,328 148,326 164,308 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M364,262 C410,258 428,284 410,312 C394,328 364,326 348,308 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Iconic silhouette: tall swept pointed ears + jagged hair-like spikes between ears + round menacing body
            f'<path d="M138,292 C134,234 156,184 176,162 L144,86 L216,136 L236,104 L256,132 L276,104 L296,136 L368,86 L336,162 C356,184 378,234 374,292 C370,362 320,394 256,394 C192,394 142,362 138,292 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_highlight(218, 174, 30, 14, -22, 0.22),
            cel_shadow("M366,246 C378,320 330,390 256,392 C314,378 352,324 358,246 Z", 0.24),
            # Back spine ridges hinting through silhouette
            f'<path d="M236,134 L256,144 L276,134" fill="none" stroke="{eye}" stroke-width="5" stroke-linecap="round"/>',
            # Piercing slanted crimson eyes with tiny dark pupils
            f'<polygon points="172,216 244,244 232,266 184,256" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<polygon points="340,216 268,244 280,266 328,256" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<circle cx="218" cy="244" r="6.5" fill="{S}"/><circle cx="294" cy="244" r="6.5" fill="{S}"/>',
            f'<circle cx="214" cy="240" r="2.8" fill="#ffffff"/><circle cx="290" cy="240" r="2.8" fill="#ffffff"/>',
            # Signature massive segmented Cheshire-cat white grin!
            f'<path d="M166,282 Q256,332 346,282 C336,342 296,364 256,364 C216,364 176,342 166,282 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M204,298 L204,344 M238,308 L238,360 M274,308 L274,360 M308,298 L308,344" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 95:  # Onix: towering coiled giant rock-serpent chain of faceted boulders + horned stone head
        s += [
            # Coiled diminishing boulder segments from tail tip up to neck
            f'<polygon points="364,394 396,374 416,396 392,418 362,414" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="322,366 362,346 394,376 368,412 324,404" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="270,348 318,326 352,360 330,404 274,398" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="204,348 256,320 296,356 276,406 212,404" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="136,324 194,296 238,334 218,392 152,386" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="108,260 166,232 212,268 196,332 126,326" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="134,196 196,174 238,214 216,274 148,266" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Facet highlights on boulder coils
            f'<polygon points="138,258 172,244 188,274 152,286" fill="{c3}" opacity="0.55"/>',
            f'<polygon points="222,346 258,332 276,360 238,372" fill="{c3}" opacity="0.55"/>',
            # Neck boulder rising to towering head
            f'<polygon points="196,162 256,142 302,178 282,238 214,232" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Towering fierce rock-serpent head + iconic giant forehead horn!
            f'<polygon points="258,128 288,62 306,136" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M214,158 L244,108 L322,118 L376,162 L364,204 L288,218 L220,202 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="244,108 322,118 306,154 240,148" fill="{c3}" opacity="0.55"/>',
            # Lower jutting stone jaw + roaring mouth
            f'<polygon points="264,206 364,196 350,236 272,238" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M278,204 L356,196" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
            # Fierce slanted eyes
            *fierce_eyes(274, 326, 162, w=30, h=18, iris=eye, sclera="#ffffff"),
        ]
        return s

    if dex == 96:  # Drowzee: plump yellow-and-brown psychic tapir with curled trunk, wavy hands & sleepy hypnotic eyes
        s += [
            # Brown stubby tapir feet
            f'<ellipse cx="204" cy="390" rx="34" ry="20" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="308" cy="390" rx="34" ry="20" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            # Two-tone plump tapir torso (yellow top, wavy jagged chocolate-brown bottom!)
            f'<path d="M158,284 C156,220 202,196 256,196 C310,196 356,220 354,284 C354,354 316,388 256,388 C196,388 158,354 158,284 Z" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            # Wavy brown lower-body pattern (iconic Drowzee split!)
            f'<path d="M158,296 L184,278 L212,302 L242,278 L272,302 L302,278 L330,300 L354,288 C354,354 316,388 256,388 C196,388 158,354 158,296 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            cel_shadow("M348,266 C356,326 320,384 256,386 C306,374 338,328 340,266 Z", 0.18),
            # Hypnotic outstretched arms wiggling fingers forward
            f'<path d="M168,248 C118,242 94,264 106,294 C122,310 156,298 176,282 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M344,248 C394,242 418,264 406,294 C390,310 356,298 336,282 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M100,278 L86,272 M98,290 L84,292 M412,278 L426,272 M414,290 L428,292" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
            # Triangular tapir ears + round yellow head
            f'<polygon points="184,158 156,118 206,134" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="328,158 356,118 306,134" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="184,148 168,128 198,136" fill="{c2}"/>',
            f'<polygon points="328,148 344,128 314,136" fill="{c2}"/>',
            f'<ellipse cx="256" cy="186" rx="74" ry="62" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_highlight(228, 150, 26, 11, -18, 0.30),
            # Sleepy half-lidded hypnotic eyes
            f'<ellipse cx="222" cy="182" rx="16" ry="12" fill="#ffffff" stroke="{S}" stroke-width="4.5"/>',
            f'<ellipse cx="290" cy="182" rx="16" ry="12" fill="#ffffff" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="224" cy="184" r="5" fill="{eye}"/><circle cx="288" cy="184" r="5" fill="{eye}"/>',
            f'<path d="M204,174 L240,180 M308,174 L272,180" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
            # Iconic curving droopy tapir trunk snout!
            f'<path d="M236,198 C224,234 236,266 258,266 C280,266 286,232 276,198 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M244,244 Q256,252 268,244" fill="none" stroke="{c3}" stroke-width="4" stroke-linecap="round"/>',
        ]
        return s

    if dex == 97:  # Hypno: sleek yellow psychic humanoid with fluffy white neck ruff, pointed fox ears, curved nose & swinging pendulum!
        s += [
            # Legs & feet
            f'<path d="M202,340 L186,406 L224,408 L236,346 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M310,340 L326,406 L288,408 L276,346 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Sleek pear-shaped golden torso
            f'<path d="M188,274 C186,226 218,210 256,210 C294,210 326,226 324,274 C324,334 296,364 256,364 C216,364 188,334 188,274 Z" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_shadow("M320,262 C326,318 298,360 256,362 C292,350 312,312 314,262 Z", 0.18),
            # Left arm reaching out holding the iconic SWINGING PENDULUM!
            f'<path d="M196,240 C150,240 120,218 118,194 C132,182 152,196 154,212 C172,216 188,214 202,216 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Pendulum string + shiny silver ring coin + hypnosis ripple arcs!
            f'<line x1="126" y1="208" x2="126" y2="322" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
            f'<circle cx="126" cy="342" r="24" fill="{c3}" stroke="{S}" stroke-width="6.5"/>',
            f'<circle cx="126" cy="342" r="10" fill="#ffffff" stroke="{S}" stroke-width="4"/>',
            f'<path d="M88,342 Q96,326 88,312 M164,342 Q156,326 164,312" fill="none" stroke="#fde047" stroke-width="4.5" stroke-linecap="round" opacity="0.85"/>',
            # Right arm resting at hip
            f'<path d="M316,244 C354,254 374,284 356,306 C340,316 320,302 312,282 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Iconic fluffy snowy-white fur neck collar ruff!
            f'<path d="M174,226 L192,200 L216,214 L236,196 L256,214 L276,196 L296,214 L320,200 L338,226 C322,256 290,262 256,258 C222,262 190,256 174,226 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Tall pointed cat/fox ears + sharp psychic head
            f'<polygon points="198,142 184,78 230,122" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="314,142 328,78 282,122" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="162" rx="64" ry="54" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            cel_highlight(232, 130, 22, 10, -18, 0.28),
            # Sharp calculating eyes + long curved Hypno nose
            *fierce_eyes(228, 284, 158, w=28, h=14, iris=eye, sclera="#ffffff"),
            f'<path d="M244,168 C236,198 248,226 266,222 C278,218 276,192 268,168 Z" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 98:  # Krabby: bright orange-red two-tone crab with twin giant pincers, stalk eyes & 4 spiky legs
        s += [
            # 4 segmented spiky crab legs on bottom sides
            f'<path d="M180,336 L124,358 L106,396" fill="none" stroke="{S}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M180,336 L124,358 L106,396" fill="none" stroke="{c2}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M208,354 L166,386 L154,414" fill="none" stroke="{S}" stroke-width="15" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M208,354 L166,386 L154,414" fill="none" stroke="{c2}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M332,336 L388,358 L406,396" fill="none" stroke="{S}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M332,336 L388,358 L406,396" fill="none" stroke="{c2}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M304,354 L346,386 L358,414" fill="none" stroke="{S}" stroke-width="15" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M304,354 L346,386 L358,414" fill="none" stroke="{c2}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>',
            # Raised claw arms + iconic twin snapping orange crab pincers!
            f'<path d="M168,266 L126,226" stroke="{S}" stroke-width="18" stroke-linecap="round"/>',
            f'<path d="M168,266 L126,226" stroke="{c2}" stroke-width="10" stroke-linecap="round"/>',
            f'<path d="M132,232 C84,218 68,162 104,124 C122,148 124,166 116,184 C138,164 152,138 142,118 C176,144 176,204 132,232 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M344,266 L386,226" stroke="{S}" stroke-width="18" stroke-linecap="round"/>',
            f'<path d="M344,266 L386,226" stroke="{c2}" stroke-width="10" stroke-linecap="round"/>',
            f'<path d="M380,232 C428,218 444,162 408,124 C390,148 388,166 396,184 C374,164 360,138 370,118 C336,144 336,204 380,232 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Spiky orange-top & cream-bottom carapace shell
            f'<path d="M164,296 C164,224 206,192 256,192 C306,192 348,224 348,296 C348,348 308,368 256,368 C204,368 164,348 164,296 Z" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            # Iconic jagged cream lower face & jaw split!
            f'<path d="M164,292 L196,274 L224,298 L256,274 L288,298 L316,274 L348,292 C348,348 308,368 256,368 C204,368 164,348 164,292 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            cel_highlight(232, 220, 26, 11, -16, 0.28),
            # Twin orange top head spikes + wide stalk eyes
            f'<polygon points="210,198 194,158 232,192" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<polygon points="302,198 318,158 280,192" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            *cute_eyes(226, 286, 242, r=14, iris=eye, sclera="#ffffff"),
            f'<path d="M236,318 Q256,330 276,318" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 99:  # Kingler: asymmetrical crab king with 4-point crown crest & ONE MASSIVE oversized left crusher claw!
        s += [
            # 4 heavy crab legs
            f'<path d="M196,348 L142,374 L126,412" fill="none" stroke="{S}" stroke-width="17" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M196,348 L142,374 L126,412" fill="none" stroke="{c2}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M224,364 L190,396 L180,418" fill="none" stroke="{S}" stroke-width="15" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M224,364 L190,396 L180,418" fill="none" stroke="{c2}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M324,348 L378,374 L394,412" fill="none" stroke="{S}" stroke-width="17" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M324,348 L378,374 L394,412" fill="none" stroke="{c2}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M296,364 L330,396 L340,418" fill="none" stroke="{S}" stroke-width="15" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M296,364 L330,396 L340,418" fill="none" stroke="{c2}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>',
            # Smaller right pincer
            f'<path d="M342,276 L388,244" stroke="{S}" stroke-width="16" stroke-linecap="round"/>',
            f'<path d="M342,276 L388,244" stroke="{c2}" stroke-width="8" stroke-linecap="round"/>',
            f'<path d="M382,250 C424,238 438,194 408,162 C394,182 392,196 396,210 C378,194 368,176 376,158 C348,180 348,228 382,250 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Crown-spiked orange carapace + cream armored lower jaw
            f'<polygon points="186,214 176,152 218,194 242,138 266,192 292,138 314,194 348,154 334,218" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M174,296 C174,226 212,194 264,194 C316,194 352,226 352,296 C352,354 316,374 264,374 C212,374 174,354 174,296 Z" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M174,296 L206,274 L236,304 L264,274 L292,304 L322,274 L352,296 C352,354 316,374 264,374 C212,374 174,354 174,296 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Signature MASSIVE oversized Kingler crusher claw on left!
            f'<path d="M182,278 C118,274 74,228 74,166 C74,114 114,82 154,96 C166,128 158,158 134,176 C162,158 188,136 184,104 C218,138 224,228 182,278 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M104,132 L120,162 M132,120 L142,152" stroke="{c3}" stroke-width="6" stroke-linecap="round"/>',
            cel_highlight(108, 174, 24, 12, -32, 0.28),
            # Fierce eyes on carapace + serrated mouth line
            *fierce_eyes(236, 294, 244, w=28, h=15, iris=eye, sclera="#ffffff"),
            f'<path d="M236,326 L250,318 L264,328 L278,318 L292,326" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 100:  # Voltorb: glossy red-over-white Poké Ball electric orb with fierce scowling triangular eyes & crackling sparks
        s += [
            # Crackling electric aura sparks behind sphere
            f'<polygon points="104,176 134,190 116,204 144,218 110,214 124,198 96,192" fill="{eye}" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            f'<polygon points="408,176 378,190 396,204 368,218 402,214 388,198 416,192" fill="{eye}" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            # Upper red (or blue shiny!) glossy hemisphere
            f'<path d="M126,264 A130,130 0 0,1 386,264 Z" fill="{c1}" stroke="{S}" stroke-width="9.5" stroke-linejoin="round"/>',
            # Lower pure white glossy hemisphere
            f'<path d="M126,264 A130,130 0 0,0 386,264 Z" fill="{c2}" stroke="{S}" stroke-width="9.5" stroke-linejoin="round"/>',
            # Equator seam curve with subtle 3D spherical dip
            f'<path d="M126,264 Q256,282 386,264" fill="none" stroke="{c3}" stroke-width="11" stroke-linecap="round"/>',
            # Rich cel-shaded specular sheen + curved bottom-right sphere shadow
            cel_highlight(204, 184, 38, 18, -32, 0.36),
            f'<circle cx="174" cy="212" r="9" fill="#ffffff" opacity="0.40"/>',
            cel_shadow("M378,224 C396,304 342,390 250,394 C314,380 364,320 370,224 Z", 0.20),
            # Iconic fierce angled Voltorb eyes sitting right above equator seam!
            f'<polygon points="174,202 242,232 232,256 184,248" fill="#ffffff" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<polygon points="338,202 270,232 280,256 328,248" fill="#ffffff" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<circle cx="216" cy="236" r="8" fill="{S}"/><circle cx="296" cy="236" r="8" fill="{S}"/>',
            f'<circle cx="212" cy="232" r="3" fill="#ffffff"/><circle cx="292" cy="232" r="3" fill="#ffffff"/>',
            # Sharp angry brow creases
            f'<path d="M168,194 L244,226 M344,194 L268,226" stroke="{S}" stroke-width="7" stroke-linecap="round"/>',
        ]
        return s

    if dex == 101:  # Electrode: inverted white-over-red glossy sphere with smug raised brows, huge cheeky grin & electric sparks
        s += [
            # Dynamic crackling lightning bolts around orb
            f'<polygon points="94,196 128,208 108,224 138,238 102,232 118,216 86,208" fill="{eye}" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            f'<polygon points="418,196 384,208 404,224 374,238 410,232 394,216 426,208" fill="{eye}" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            # Upper glossy white hemisphere
            f'<path d="M122,264 A134,134 0 0,1 390,264 Z" fill="{c1}" stroke="{S}" stroke-width="9.5" stroke-linejoin="round"/>',
            # Lower glossy red (or blue shiny!) hemisphere
            f'<path d="M122,264 A134,134 0 0,0 390,264 Z" fill="{c2}" stroke="{S}" stroke-width="9.5" stroke-linejoin="round"/>',
            # Equator seam line
            f'<path d="M122,264 Q256,252 390,264" fill="none" stroke="{c3}" stroke-width="10" stroke-linecap="round"/>',
            # Glossy 3D sphere sheen + shadow
            cel_highlight(202, 180, 40, 18, -32, 0.55),
            cel_shadow("M382,226 C400,308 344,394 252,398 C318,384 368,322 374,226 Z", 0.20),
            # Signature smug raised Electrode brows & narrow cunning eyes
            f'<path d="M180,206 Q210,192 238,214 M332,206 Q302,192 274,214" fill="none" stroke="{S}" stroke-width="7.5" stroke-linecap="round"/>',
            f'<path d="M192,226 Q214,218 232,228" fill="none" stroke="{S}" stroke-width="6.5" stroke-linecap="round"/>',
            f'<path d="M320,226 Q298,218 280,228" fill="none" stroke="{S}" stroke-width="6.5" stroke-linecap="round"/>',
            f'<circle cx="214" cy="232" r="7" fill="{S}"/><circle cx="298" cy="232" r="7" fill="{S}"/>',
            f'<circle cx="211" cy="229" r="2.5" fill="#ffffff"/><circle cx="295" cy="229" r="2.5" fill="#ffffff"/>',
            # Huge iconic crescent smug white toothy grin spanning across red lower half!
            f'<path d="M172,278 Q256,310 340,278 C332,338 294,358 256,358 C218,358 180,338 172,278 Z" fill="#ffffff" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M214,294 L214,344 M256,300 L256,356 M298,294 L298,344" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 102:  # Exeggcute: lively cluster of 6 pink (or gold shiny) eggs with cracks, peeking yellow yolk & 6 unique expressive faces!
        s += [
            # Back-left egg
            f'<ellipse cx="186" cy="214" rx="46" ry="58" transform="rotate(-14 186 214)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M164,198 L178,206 L172,216 M198,200 L186,208" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
            f'<path d="M170,232 Q186,242 200,230" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
            # Back-right egg
            f'<ellipse cx="326" cy="214" rx="46" ry="58" transform="rotate(14 326 214)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M312,172 L322,190 L338,184" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
            *dot_eyes(312, 340, 212, r=5.5, color=eye),
            # Top-center cracked yolk egg!
            f'<path d="M214,196 C214,146 234,124 256,124 C278,124 298,146 298,196 C298,234 278,252 256,252 C234,252 214,234 214,196 Z" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="222,158 238,142 256,158 274,140 290,158 282,130 256,118 230,130" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<path d="M236,192 L248,198 M276,192 L264,198" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
            f'<circle cx="242" cy="202" r="4.5" fill="{eye}"/><circle cx="270" cy="202" r="4.5" fill="{eye}"/>',
            # Front-left sleepy egg
            f'<ellipse cx="144" cy="322" rx="48" ry="60" transform="rotate(-12 144 322)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M120,308 L138,314 M168,308 L150,314" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
            f'<circle cx="130" cy="320" r="5" fill="{eye}"/><circle cx="158" cy="320" r="5" fill="{eye}"/>',
            f'<path d="M132,344 Q144,334 156,344" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
            # Front-right cheerful egg
            f'<ellipse cx="364" cy="322" rx="48" ry="60" transform="rotate(12 364 322)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M332,294 L348,304 L340,318" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
            *cute_eyes(348, 380, 316, r=7.5, iris=eye, sclera="#ffffff"),
            f'<path d="M350,342 Q364,354 378,342" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
            # Front-center leader egg with prominent jagged crack & confident grin!
            f'<ellipse cx="256" cy="326" rx="54" ry="68" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_highlight(234, 286, 18, 10, -24, 0.36),
            f'<path d="M222,286 L240,298 L234,312 M276,274 L268,292 L286,298" fill="none" stroke="{c2}" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round"/>',
            *fierce_eyes(236, 276, 320, w=24, h=14, iris=eye, sclera="#ffffff"),
            f'<path d="M236,350 Q256,366 276,350" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 103:  # Exeggutor: stout walking palm tree with lush sweeping frond canopy & 3 expressive coconut heads!
        s += [
            # Lush radiating tropical palm fronds fanning wide across top!
            f'<path d="M256,162 C214,116 146,96 92,126 C136,144 176,162 214,186 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M256,162 C298,116 366,96 420,126 C376,144 336,162 298,186 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M256,158 C226,102 186,66 138,68 C176,98 206,128 232,166 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M256,158 C286,102 326,66 374,68 C336,98 306,128 280,166 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M256,154 C244,96 248,54 256,46 C264,54 268,96 256,154 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Sturdy walking palm-trunk feet with 2 stubby toes each
            f'<path d="M188,366 C168,384 166,412 198,414 L240,414 L242,370 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M324,366 C344,384 346,412 314,414 L272,414 L270,370 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Thick ringed palm tree trunk body
            f'<path d="M192,248 C184,298 184,352 198,384 L314,384 C328,352 328,298 320,248 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M194,294 Q256,312 318,294 M192,332 Q256,350 320,332 M198,364 Q256,378 314,364" fill="none" stroke="{S}" stroke-width="5" opacity="0.55" stroke-linecap="round"/>',
            cel_shadow("M318,256 C326,306 324,354 312,382 L266,382 C292,356 306,312 310,256 Z", 0.20),
            # Left coconut head (happy goofy grin)
            f'<ellipse cx="182" cy="212" rx="44" ry="48" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="166" cy="204" r="6" fill="{eye}"/><circle cx="196" cy="204" r="6" fill="{eye}"/>',
            f'<path d="M164,228 Q182,244 200,228" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
            # Right coconut head (grumpy/surprised expression)
            f'<ellipse cx="330" cy="212" rx="44" ry="48" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="316" cy="204" r="6" fill="{eye}"/><circle cx="346" cy="204" r="6" fill="{eye}"/>',
            f'<ellipse cx="330" cy="232" rx="10" ry="8" fill="{S}"/>',
            # Center coconut head (front and center, cheerful wide smile!)
            f'<ellipse cx="256" cy="222" rx="48" ry="52" fill="{c3}" stroke="{S}" stroke-width="8.5"/>',
            cel_highlight(238, 190, 16, 8, -22, 0.35),
            *cute_eyes(236, 276, 212, r=9.5, iris=eye, sclera="#ffffff"),
            f'<path d="M232,240 Q256,260 280,240 Q256,246 232,240 Z" fill="#f43f5e" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 105:  # Marowak: fierce lizard-dinosaur warrior wearing fused white skull helm, cream belly & wielding a large bone club!
        s += [
            # Strong reptilian tail curling behind right
            f'<path d="M292,352 C348,358 394,324 388,284 C368,308 338,322 296,322 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Sturdy bipedal legs & clawed feet
            f'<path d="M188,354 L176,406 L224,408 L228,360 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M284,354 L288,408 L336,406 L324,354 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Muscular warrior torso + pale cream belly patch
            f'<path d="M182,296 C178,236 212,216 256,216 C300,216 334,236 330,296 C328,354 298,380 256,380 C214,380 184,354 182,296 Z" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<ellipse cx="256" cy="316" rx="46" ry="52" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            cel_shadow("M324,274 C332,326 304,376 256,378 C296,366 318,328 320,274 Z", 0.18),
            # Left arm braced defensively
            f'<path d="M192,254 C150,256 134,282 148,308 C164,320 188,308 196,292 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Right arm raised wielding Marowak's iconic LARGE BONE CLUB!
            f'<path d="M358,282 L412,138" stroke="{S}" stroke-width="26" stroke-linecap="round"/>',
            f'<path d="M358,282 L412,138" stroke="{c2}" stroke-width="14" stroke-linecap="round"/>',
            f'<circle cx="404" cy="126" r="14" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="424" cy="140" r="14" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="348" cy="290" r="13" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="368" cy="296" r="13" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<path d="M318,252 C354,244 382,256 376,282 C366,298 340,296 320,284 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Fused angular white skull helmet with swept horn ridges & flared snout!
            f'<polygon points="184,158 158,108 214,136" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="328,158 354,108 298,136" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M178,196 C176,144 212,122 256,122 C300,122 336,144 334,196 C332,232 302,252 256,252 C210,252 180,232 178,196 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(232, 148, 26, 11, -18, 0.45),
            # Skull snout nostrils + sharp fierce eyes peeking from shadowed sockets!
            f'<path d="M196,178 L242,194 L232,216 L196,208 Z" fill="{S}"/>',
            f'<path d="M316,178 L270,194 L280,216 L316,208 Z" fill="{S}"/>',
            f'<polygon points="204,186 234,198 228,210 206,204" fill="#ffffff"/>',
            f'<polygon points="308,186 278,198 284,210 306,204" fill="#ffffff"/>',
            f'<circle cx="222" cy="199" r="5" fill="{eye}"/><circle cx="290" cy="199" r="5" fill="{eye}"/>',
            f'<circle cx="242" cy="232" r="4" fill="{S}"/><circle cx="270" cy="232" r="4" fill="{S}"/>',
        ]
        return s

    if dex == 106:  # Hitmonlee: headless kicking fiend with almond brown torso, coiled spring legs & arms, dark eye band & high kick pose!
        s += [
            # Supporting left coiled spring leg + 3-toed foot
            f'<path d="M214,316 L192,402" stroke="{S}" stroke-width="32" stroke-linecap="round"/>',
            f'<path d="M214,316 L192,402" stroke="{c2}" stroke-width="20" stroke-linecap="round"/>',
            f'<path d="M194,338 L224,344 M188,358 L218,364 M182,378 L212,384" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
            f'<ellipse cx="186" cy="408" rx="34" ry="16" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            # Dynamic high-kicking right coiled spring leg extended upward-right!
            f'<path d="M294,314 L394,258" stroke="{S}" stroke-width="32" stroke-linecap="round"/>',
            f'<path d="M294,314 L394,258" stroke="{c2}" stroke-width="20" stroke-linecap="round"/>',
            f'<path d="M318,284 L334,312 M340,272 L356,300 M362,260 L378,288" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
            f'<ellipse cx="404" cy="252" rx="22" ry="30" transform="rotate(-28 404 252)" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            # Coiled spring arms raised in martial-arts guard
            f'<path d="M188,244 L126,204" stroke="{S}" stroke-width="26" stroke-linecap="round"/>',
            f'<path d="M188,244 L126,204" stroke="{c2}" stroke-width="16" stroke-linecap="round"/>',
            f'<circle cx="118" cy="198" r="18" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<path d="M316,226 L364,174" stroke="{S}" stroke-width="26" stroke-linecap="round"/>',
            f'<path d="M316,226 L364,174" stroke="{c2}" stroke-width="16" stroke-linecap="round"/>',
            f'<circle cx="372" cy="166" r="18" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            # Iconic almond/teardrop headless Hitmonlee torso with shoulder ridges & chest creases
            f'<path d="M256,112 C298,118 334,174 332,248 C330,310 298,348 256,348 C214,348 182,310 180,248 C178,174 214,118 256,112 Z" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            cel_highlight(232, 152, 20, 12, -26, 0.24),
            cel_shadow("M324,202 C336,274 306,344 256,346 C296,332 318,280 318,202 Z", 0.20),
            # Signature recessed black eye mask band + intense angled white eyes!
            f'<path d="M198,214 C216,192 296,192 314,214 C314,242 292,256 256,256 C220,256 198,242 198,214 Z" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<polygon points="208,212 248,224 242,240 212,236" fill="#ffffff" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            f'<polygon points="304,212 264,224 270,240 300,236" fill="#ffffff" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            f'<circle cx="232" cy="226" r="5" fill="{eye}"/><circle cx="280" cy="226" r="5" fill="{eye}"/>',
            f'<path d="M226,286 Q256,300 286,286" fill="none" stroke="{S}" stroke-width="5" opacity="0.55" stroke-linecap="round"/>',
        ]
        return s

    if dex == 107:  # Hitmonchan: boxer fighter with crowned spiky head, lilac-pink boxing tunic/kilt, shoulder pads & big crimson boxing gloves!
        s += [
            # Athletic boxer legs + boxing boots
            f'<path d="M206,342 L192,402 L226,406 L236,346 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M306,342 L320,402 L286,406 L276,346 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="204" cy="408" rx="28" ry="14" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="308" cy="408" rx="28" ry="14" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            # Flared boxer tunic/kilt + dark championship waist belt
            f'<path d="M196,232 L316,232 L338,352 L174,352 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<rect x="192" y="294" width="128" height="22" rx="6" fill="{S}"/>',
            f'<path d="M214,316 L204,350 M256,316 L256,350 M298,316 L308,350" stroke="{S}" stroke-width="4.5" opacity="0.5"/>',
            # Iconic flaring shoulder armor pads!
            f'<polygon points="196,234 150,214 166,258 200,262" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="316,234 362,214 346,258 312,262" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Arms raised in classic boxing guard + HUGE crimson (or blue shiny) BOXING GLOVES!
            f'<path d="M176,256 C142,272 132,296 154,308 L184,292 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M336,256 C370,272 380,296 358,308 L328,292 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Left boxing glove punched forward
            f'<path d="M104,242 C96,204 134,184 166,206 C184,224 182,262 156,274 C126,282 108,266 104,242 Z" fill="{c3}" stroke="{S}" stroke-width="8.5"/>',
            cel_highlight(132, 214, 16, 9, -24, 0.34),
            # Right boxing glove guarding chin
            f'<path d="M408,242 C416,204 378,184 346,206 C328,224 330,262 356,274 C386,282 404,266 408,242 Z" fill="{c3}" stroke="{S}" stroke-width="8.5"/>',
            cel_highlight(374, 214, 16, 9, -24, 0.34),
            # Crown-like 5-point spiky boxer head
            f'<polygon points="204,158 192,110 226,136 256,96 286,136 320,110 308,158" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="182" rx="58" ry="52" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_highlight(236, 152, 18, 9, -20, 0.24),
            *fierce_eyes(232, 280, 178, w=26, h=14, iris=eye, sclera="#ffffff"),
            f'<path d="M238,208 L274,208" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 108:  # Lickitung: plump rosy pink chameleon-dinosaur with thick curved tail, yellow belly chevrons & MASSIVE curled tongue!
        s += [
            # Thick curving pink tail sweeping right
            f'<path d="M312,336 C374,344 416,304 402,256 C384,266 368,288 352,302 C338,312 322,314 306,314 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Chunky clawed feet
            f'<ellipse cx="196" cy="388" rx="38" ry="22" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="308" cy="388" rx="38" ry="22" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            # Plump round Lickitung torso + iconic pale yellow belly chevron stripes!
            f'<path d="M150,296 C148,224 196,194 254,194 C312,194 358,226 356,298 C354,364 312,394 254,394 C196,394 152,364 150,296 Z" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M188,286 Q254,314 320,286" fill="none" stroke="{c2}" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M196,322 Q254,350 312,322" fill="none" stroke="{c2}" stroke-width="14" stroke-linecap="round"/>',
            f'<circle cx="254" cy="364" r="14" fill="{c2}"/>',
            cel_shadow("M350,264 C360,326 322,388 254,392 C304,378 338,330 342,264 Z", 0.16),
            # Short chubby outstretched arms
            f'<path d="M164,254 C122,254 102,276 118,302 C134,316 158,304 170,288 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M342,254 C384,254 404,276 388,302 C372,316 348,304 336,288 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Round head with small top tuft + cheerful bead eyes
            f'<path d="M238,128 Q254,96 270,128" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<ellipse cx="254" cy="186" rx="76" ry="62" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_highlight(224, 150, 26, 12, -20, 0.34),
            *cute_eyes(220, 288, 174, r=12, iris=eye, sclera="#ffffff"),
            # Open mouth + ICONIC MASSIVE CURLED PINK-RED TONGUE hanging far down!
            f'<path d="M214,212 Q254,228 294,212 C292,238 274,250 254,250 C234,250 216,238 214,212 Z" fill="#9f1239" stroke="{S}" stroke-width="6"/>',
            f'<path d="M226,222 C214,282 194,358 242,366 C284,374 316,326 286,286 C272,272 264,296 266,316 C256,312 270,256 280,222 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M252,232 C244,278 232,324 248,342" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 109:  # Koffing: floating spiky cratered gas mine orb with toxic smoke puffs, skull-and-crossbones badge & cheerful buck-toothed grin!
        s += [
            # Billowing toxic smoke clouds puffing from craters
            f'<circle cx="114" cy="170" r="24" fill="{c2}" stroke="{S}" stroke-width="5.5" opacity="0.88"/>',
            f'<circle cx="94" cy="144" r="16" fill="{c2}" stroke="{S}" stroke-width="4.5" opacity="0.78"/>',
            f'<circle cx="396" cy="166" r="24" fill="{c2}" stroke="{S}" stroke-width="5.5" opacity="0.88"/>',
            f'<circle cx="418" cy="140" r="16" fill="{c2}" stroke="{S}" stroke-width="4.5" opacity="0.78"/>',
            f'<circle cx="256" cy="94" r="20" fill="{c2}" stroke="{S}" stroke-width="5" opacity="0.84"/>',
            # Radiating sea-mine gas vent nozzles protruding from sphere
            f'<polygon points="154,202 118,176 140,152 178,180" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="358,202 394,176 372,152 334,180" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="238,152 242,112 270,112 274,152" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="148,314 114,334 132,358 170,336" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="364,314 398,334 380,358 342,336" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Lumpy round gas-mine body
            f'<circle cx="256" cy="264" r="114" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            cel_highlight(210, 198, 34, 16, -28, 0.28),
            cel_shadow("M362,226 C378,298 332,374 248,376 C308,364 352,310 356,226 Z", 0.22),
            # Surface gas craters
            f'<ellipse cx="172" cy="282" rx="16" ry="12" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<ellipse cx="340" cy="280" rx="16" ry="12" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            # Iconic yellow SKULL-AND-CROSSBONES belly emblem!
            f'<path d="M226,338 L286,312 M226,312 L286,338" stroke="{c2}" stroke-width="9" stroke-linecap="round"/>',
            f'<circle cx="256" cy="316" r="17" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="250" cy="314" r="3.5" fill="{S}"/><circle cx="262" cy="314" r="3.5" fill="{S}"/>',
            # Goofy happy Koffing eyes + wide smiling mouth with twin fangs!
            *cute_eyes(214, 298, 224, r=15, iris=eye, sclera="#ffffff"),
            f'<path d="M206,256 Q256,288 306,256 Q256,272 206,256 Z" fill="#f43f5e" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="224,264 232,278 240,266" fill="#ffffff" stroke="{S}" stroke-width="3.5" stroke-linejoin="round"/>',
            f'<polygon points="272,266 280,278 288,264" fill="#ffffff" stroke="{S}" stroke-width="3.5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 110:  # Weezing: conjoined twin gas-mine orbs (large grumpy main + smaller grimacing side + tiny 3rd bud) connected by fume tube!
        s += [
            # Toxic smoke clouds rising from twin heads
            f'<circle cx="152" cy="116" r="24" fill="{c2}" stroke="{S}" stroke-width="5" opacity="0.86"/>',
            f'<circle cx="128" cy="92" r="16" fill="{c2}" stroke="{S}" stroke-width="4.5" opacity="0.75"/>',
            f'<circle cx="364" cy="154" r="22" fill="{c2}" stroke="{S}" stroke-width="5" opacity="0.86"/>',
            f'<circle cx="388" cy="132" r="14" fill="{c2}" stroke="{S}" stroke-width="4.5" opacity="0.75"/>',
            # Connecting gas pipe bridge + tiny 3rd back bud
            f'<path d="M266,246 L316,266" stroke="{S}" stroke-width="38" stroke-linecap="round"/>',
            f'<path d="M266,246 L316,266" stroke="{c1}" stroke-width="22" stroke-linecap="round"/>',
            f'<circle cx="288" cy="348" r="36" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            # Sea-mine vent nozzles on both orbs
            f'<polygon points="154,158 144,122 174,120 182,154" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="104,242 68,244 72,272 108,268" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="364,202 384,168 408,184 388,218" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="402,296 436,308 426,334 392,320" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Large primary left Weezing orb
            f'<circle cx="188" cy="242" r="98" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            cel_highlight(150, 188, 28, 13, -28, 0.26),
            # Skull-and-crossbones on primary orb
            f'<path d="M164,310 L212,292 M164,292 L212,310" stroke="{c2}" stroke-width="7" stroke-linecap="round"/>',
            f'<circle cx="188" cy="294" r="13" fill="{c2}" stroke="{S}" stroke-width="3.5"/>',
            # Grumpy tired Weezing eyes + downturned fanged frown
            f'<path d="M138,214 L178,224 M238,214 L198,224" stroke="{S}" stroke-width="7" stroke-linecap="round"/>',
            f'<ellipse cx="158" cy="228" rx="15" ry="12" fill="#ffffff" stroke="{S}" stroke-width="4.5"/><circle cx="160" cy="228" r="4.5" fill="{eye}"/>',
            f'<ellipse cx="218" cy="228" rx="15" ry="12" fill="#ffffff" stroke="{S}" stroke-width="4.5"/><circle cx="216" cy="228" r="4.5" fill="{eye}"/>',
            f'<path d="M148,268 Q188,248 228,268" fill="none" stroke="{S}" stroke-width="6.5" stroke-linecap="round"/>',
            f'<polygon points="164,262 170,276 176,260" fill="#ffffff" stroke="{S}" stroke-width="3.5"/>',
            f'<polygon points="200,260 206,276 212,262" fill="#ffffff" stroke="{S}" stroke-width="3.5"/>',
            # Smaller secondary right Weezing orb
            f'<circle cx="352" cy="278" r="68" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_highlight(328, 240, 20, 9, -24, 0.26),
            f'<path d="M316,260 L344,268 M388,260 L360,268" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
            f'<circle cx="332" cy="272" r="10" fill="#ffffff" stroke="{S}" stroke-width="4"/><circle cx="332" cy="272" r="4" fill="{eye}"/>',
            f'<circle cx="372" cy="272" r="10" fill="#ffffff" stroke="{S}" stroke-width="4"/><circle cx="372" cy="272" r="4" fill="{eye}"/>',
            f'<path d="M326,304 Q352,290 378,304" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 111:  # Rhyhorn: heavy quadrupedal stone rhino with interlocking geometric armor plates, broad snout horn & armored legs
        s += [
            # Short stubby rhino tail
            f'<polygon points="366,294 410,282 396,314 364,316" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # 4 heavy boxy stone rhino legs with white toenails
            f'<polygon points="154,332 146,406 196,408 206,336" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="222,340 218,410 264,410 268,342" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="292,336 286,408 334,408 340,336" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="334,328 338,402 384,402 378,326" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Hulking faceted stone armor torso plates!
            f'<path d="M148,264 L198,202 L322,202 L386,256 L382,336 L306,352 L192,352 L144,326 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="204,210 268,204 282,276 218,284" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="274,208 330,218 352,282 288,282" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="216,288 304,286 312,344 214,344" fill="{c3}" opacity="0.45"/>',
            cel_highlight(248, 224, 30, 12, -12, 0.24),
            # Massive blocky armored rhino head lowered to charge!
            f'<polygon points="154,196 144,148 184,178" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="212,188 228,142 238,184" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M98,274 L126,204 L216,184 L244,244 L224,316 L136,326 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Iconic large conical stone nose horn + lower brow ridge!
            f'<polygon points="118,224 72,162 154,200" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M132,286 L216,274 L208,312 L138,318 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Fierce crimson rhino eyes
            f'<polygon points="146,238 186,232 182,254 148,254" fill="#ffffff" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<circle cx="166" cy="244" r="6" fill="{eye}"/><circle cx="164" cy="242" r="2.2" fill="#ffffff"/>',
        ]
        return s

    if dex == 112:  # Rhydon: towering bipedal armored dino-rhino with drill horn, spiky dorsal ridge, cream ridged belly & thick ringed tail
        s += [
            # Heavy spiked dino tail sweeping right
            f'<path d="M306,348 C366,356 414,322 422,282 C394,296 364,310 314,310 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M342,318 L348,342 M372,306 L378,328" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
            # Massive stomping legs + white claws
            f'<path d="M174,344 L158,412 L222,414 L232,354 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M280,354 L290,414 L354,412 L338,344 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="160,412 172,394 184,412" fill="#f8fafc" stroke="{S}" stroke-width="4"/>',
            f'<polygon points="328,412 340,394 352,412" fill="#f8fafc" stroke="{S}" stroke-width="4"/>',
            # Hulking armored chest + iconic ribbed cream belly armor!
            f'<path d="M156,286 C154,210 198,184 256,184 C314,184 358,210 356,286 C354,358 312,386 256,386 C200,386 158,358 156,286 Z" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M198,252 C194,314 214,376 256,376 C298,376 318,314 314,252 Z" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<path d="M202,284 Q256,298 310,284 M200,316 Q256,330 312,316 M208,348 Q256,360 304,348" fill="none" stroke="{S}" stroke-width="4.5" opacity="0.6" stroke-linecap="round"/>',
            cel_shadow("M350,252 C358,318 320,382 256,384 C308,370 340,322 344,252 Z", 0.20),
            # Muscular plated arms with 3 claws
            f'<path d="M168,236 C118,236 96,266 112,298 C128,314 158,304 174,282 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M344,236 C394,236 416,266 400,298 C384,314 354,304 338,282 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Armored dinosaur head with pointed ear-fins, dorsal crest & iconic SPIRAL DRILL HORN!
            f'<polygon points="196,144 174,98 220,126" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="316,144 338,98 292,126" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M192,184 C192,134 220,114 256,114 C292,114 320,134 320,184 C320,224 294,244 256,244 C218,244 192,224 192,184 Z" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            # Iconic spiral white DRILL HORN jutting up from snout!
            f'<polygon points="236,162 256,64 276,162" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M242,134 L270,126 M246,110 L266,104 M250,88 L262,84" stroke="{S}" stroke-width="4" stroke-linecap="round"/>',
            # Fierce red eyes + fanged jaw
            *fierce_eyes(222, 290, 174, w=28, h=15, iris=eye, sclera="#ffffff"),
            f'<path d="M214,214 Q256,228 298,214" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
            f'<polygon points="224,218 232,232 240,218" fill="#ffffff" stroke="{S}" stroke-width="3.5"/>',
            f'<polygon points="272,218 280,232 288,218" fill="#ffffff" stroke="{S}" stroke-width="3.5"/>',
        ]
        return s

    if dex == 113:  # Chansey: plump egg-shaped pink nurse creature with 3 wavy ear-frills per side, front belly pouch & cradled white egg!
        s += [
            # Short stubby tail peeking right
            f'<path d="M352,326 C388,332 406,356 382,374 C362,380 344,368 338,354 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # 3 wavy ear-frills fanning out on left & right of head (iconic Chansey silhouette!)
            f'<path d="M174,174 C126,154 102,174 128,196 C104,202 106,228 142,226 C122,242 136,262 168,248 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M126,174 C112,176 116,188 130,192 M116,210 C112,218 122,224 134,220" stroke="{c2}" stroke-width="7" stroke-linecap="round"/>',
            f'<path d="M338,174 C386,154 410,174 384,196 C408,202 406,228 370,226 C390,242 376,262 344,248 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M386,174 C400,176 396,188 382,192 M396,210 C400,218 390,224 378,220" stroke="{c2}" stroke-width="7" stroke-linecap="round"/>',
            # Cute pink oval feet
            f'<ellipse cx="196" cy="390" rx="34" ry="20" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="316" cy="390" rx="34" ry="20" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            # Plump egg-shaped pink Chansey body
            f'<path d="M138,296 C138,194 188,128 256,128 C324,128 374,194 374,296 C374,368 326,396 256,396 C186,396 138,368 138,296 Z" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            cel_highlight(214, 174, 30, 14, -28, 0.36),
            cel_shadow("M368,248 C382,324 338,392 256,394 C316,380 356,324 360,248 Z", 0.16),
            # Front belly pouch cradling her prized gleaming WHITE EGG!
            f'<ellipse cx="256" cy="306" rx="44" ry="52" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            cel_highlight(240, 282, 12, 7, -24, 0.55),
            f'<path d="M192,312 Q256,348 320,312 C320,368 292,388 256,388 C220,388 192,368 192,312 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Stubby happy arms hugging near the egg
            f'<path d="M158,274 C132,286 136,316 168,318 C184,316 194,302 188,288 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M354,274 C380,286 376,316 344,318 C328,316 318,302 324,288 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Sweet gentle bead eyes, rosy cheeks & joyful smile
            *dot_eyes(222, 290, 206, r=8.5, color=eye),
            f'<ellipse cx="198" cy="222" rx="14" ry="8" fill="{c2}" opacity="0.55"/>',
            f'<ellipse cx="314" cy="222" rx="14" ry="8" fill="{c2}" opacity="0.55"/>',
            f'<path d="M234,226 Q256,244 278,226" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 115:  # Kangaskhan: armored kangaroo mother with big ears, shoulder pads, pouch & adorable purple baby joey peeking out!
        s += [
            # Thick powerful kangaroo tail sweeping behind right
            f'<path d="M312,350 C376,356 420,322 414,278 C388,296 356,314 316,314 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Strong bipedal kangaroo legs & clawed feet
            f'<path d="M174,344 L156,410 L224,412 L234,356 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M278,356 L288,412 L356,410 L338,344 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Broad maternal torso + cream belly + armored cream shoulder plates
            f'<path d="M156,294 C152,216 196,188 256,188 C316,188 360,216 356,294 C354,364 314,394 256,394 C198,394 158,364 156,294 Z" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="316" rx="68" ry="68" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            # Iconic pale armored shoulder pauldrons
            f'<path d="M154,224 C144,196 178,182 204,202 L192,238 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M358,224 C368,196 334,182 308,202 L320,238 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Protective muscular arms
            f'<path d="M168,236 C122,246 106,278 124,308 C142,320 166,306 176,288 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M344,236 C390,246 406,278 388,308 C370,320 346,306 336,288 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # ADORABLE PURPLE (or lime shiny) BABY JOEY peeking happily out of front pouch!
            f'<polygon points="228,282 216,256 244,272" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="284,282 296,256 268,272" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="298" r="34" fill="{c3}" stroke="{S}" stroke-width="6.5"/>',
            *dot_eyes(242, 270, 294, r=4.5, color=S),
            f'<path d="M246,308 Q256,316 266,308" fill="none" stroke="{S}" stroke-width="4" stroke-linecap="round"/>',
            # Pouch rim overlapping lower half of baby joey
            f'<path d="M192,318 Q256,340 320,318 C316,368 288,386 256,386 C224,386 196,368 192,318 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Mother's large rounded ears, armored brow cap & fierce caring face
            f'<path d="M196,144 C162,118 172,82 210,104 L222,138 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M316,144 C350,118 340,82 302,104 L290,138 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="170" rx="66" ry="52" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M214,132 Q256,112 298,132 Q278,150 256,146 Q234,150 214,132 Z" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            cel_highlight(232, 140, 20, 9, -18, 0.28),
            *fierce_eyes(226, 286, 168, w=28, h=15, iris=eye, sclera="#ffffff"),
            f'<path d="M230,198 Q256,214 282,198" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 116:  # Horsea: adorable sky-blue seahorse with tightly curled spiral tail, trumpet snout, spiked cheek fins & dorsal fin
        s += [
            # Wing-like ocean-blue dorsal fin fluttering off back right
            f'<path d="M294,242 C348,216 392,238 386,282 C368,298 334,296 296,284 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M308,260 L368,248 M308,272 L366,274" stroke="{S}" stroke-width="4" opacity="0.55" stroke-linecap="round"/>',
            # Tightly curled spiral seahorse tail
            f'<path d="M254,322 C244,376 286,414 334,398 C374,382 378,334 342,320 C312,312 294,336 306,356 C314,368 334,364 334,350 C334,342 324,338 318,344" '
            f'fill="none" stroke="{S}" stroke-width="34" stroke-linecap="round"/>',
            f'<path d="M254,322 C244,376 286,414 334,398 C374,382 378,334 342,320 C312,312 294,336 306,356 C314,368 334,364 334,350 C334,342 324,338 318,344" '
            f'fill="none" stroke="{c1}" stroke-width="18" stroke-linecap="round"/>',
            # Curved seahorse belly & arched chest with ribbed cream belly plates!
            f'<path d="M196,266 C192,216 236,196 280,214 C316,232 322,292 294,334 C264,362 212,354 198,318 C192,300 194,282 196,266 Z" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M198,256 C228,260 250,296 244,342 C216,342 196,318 196,286 Z" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<path d="M200,282 L240,288 M200,304 L242,310 M208,324 L238,328" stroke="{S}" stroke-width="4" opacity="0.55" stroke-linecap="round"/>',
            # Iconic 3-spiked crown/cheek fin behind head
            f'<polygon points="274,142 322,108 308,158 352,148 316,188 344,202 292,208" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Round seahorse head + iconic long trumpet ink-spitting snout pointing left!
            f'<path d="M196,174 L112,188 L112,216 L196,222 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="112" cy="202" rx="10" ry="18" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="240" cy="184" r="58" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_highlight(222, 150, 22, 10, -24, 0.34),
            # Big sparkling crimson Horsea eye
            *cute_eyes(218, 218, 178, r=15, iris=eye, sclera="#ffffff"),
            f'<path d="M196,158 Q218,148 238,160" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 117:  # Seadra: fierce spiky sea dragon with jagged dorsal spines, long sharp snout, curled armored tail & crimson eyes!
        s += [
            # Jagged spiky fan dorsal wing fins shooting out right!
            f'<polygon points="292,218 394,158 368,224 422,226 364,268 408,298 332,300 296,276" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M306,242 L386,192 M308,262 L396,240" stroke="{S}" stroke-width="4.5" opacity="0.55" stroke-linecap="round"/>',
            # Tightly coiled armored sea-dragon tail
            f'<path d="M258,326 C248,378 292,418 342,398 C382,380 386,332 348,320 C318,312 300,338 314,358 C324,370 342,364 340,350" '
            f'fill="none" stroke="{S}" stroke-width="34" stroke-linecap="round"/>',
            f'<path d="M258,326 C248,378 292,418 342,398 C382,380 386,332 348,320 C318,312 300,338 314,358 C324,370 342,364 340,350" '
            f'fill="none" stroke="{c1}" stroke-width="18" stroke-linecap="round"/>',
            # Curved torso + spiked cream dragon chest scales!
            f'<path d="M194,266 C192,214 238,196 284,214 C322,232 326,294 298,336 C266,366 212,358 196,320 Z" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M196,252 L176,266 L196,280 L176,296 L198,310 L182,326 L216,342 C246,342 254,296 238,256 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Swept fierce jagged head spikes radiating back
            f'<polygon points="256,124 316,74 294,132 356,104 314,164 364,166 302,198" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Long narrow sharp dragon snout + armored head
            f'<path d="M196,174 L94,188 L96,216 L196,222 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="96" cy="202" rx="9" ry="16" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="242" cy="178" r="56" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_highlight(224, 146, 20, 9, -24, 0.30),
            # Sharp angry crimson predator eye
            f'<polygon points="200,162 254,174 242,196 206,192" fill="#ffffff" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<circle cx="226" cy="180" r="8" fill="{eye}"/><circle cx="224" cy="177" r="3" fill="#ffffff"/>',
        ]
        return s

    if dex == 118:  # Goldeen: elegant white-and-orange princess koi fish with flowing silk ribbon tail, ruffled pectoral fins & ivory horn
        s += [
            # Huge flowing translucent-style ribbon tail fin billowing gracefully behind right!
            f'<path d="M312,262 C366,186 436,154 446,204 C448,236 408,266 376,276 C414,284 448,312 438,354 C422,396 356,368 312,306 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M324,268 Q382,216 426,204 M324,294 Q382,334 422,346" fill="none" stroke="{c1}" stroke-width="6" opacity="0.72" stroke-linecap="round"/>',
            # Flowing dorsal silk fin cresting top
            f'<path d="M214,202 C238,136 306,124 324,186 C294,196 264,202 232,212 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Plump pearlescent white koi body with iconic vibrant orange-red dorsal & tail patches!
            f'<path d="M120,276 C126,214 188,184 252,194 C310,204 338,244 334,282 C330,326 286,356 224,354 C164,352 116,324 120,276 Z" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            # Koi orange-red saddle markings across back & cheek
            f'<path d="M196,196 C236,188 286,200 312,232 C282,256 232,256 196,232 Z" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<path d="M268,274 C294,266 322,276 326,298 C306,318 278,314 268,294 Z" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            cel_highlight(196, 224, 28, 12, -18, 0.48),
            # Flowing ruffled side pectoral fin draping down like a ballroom sleeve!
            f'<path d="M204,286 C168,312 152,364 188,386 C226,396 254,356 244,306 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M210,308 Q196,348 192,370" fill="none" stroke="{c1}" stroke-width="5" opacity="0.7" stroke-linecap="round"/>',
            # Iconic ivory unicorn forehead horn!
            f'<polygon points="148,224 94,162 178,202" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Big sparkling ocean-blue princess fish eye + plump rosy lips!
            *cute_eyes(172, 172, 256, r=17, iris=eye, sclera="#ffffff"),
            f'<ellipse cx="122" cy="288" rx="16" ry="11" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            f'<path d="M110,288 Q122,296 134,288" fill="none" stroke="{S}" stroke-width="4" stroke-linecap="round"/>',
        ]
        return s

    if dex == 119:  # Seaking: regal large orange-black-white warrior koi with broad serrated horn, bold koi bands & sweeping split tail
        s += [
            # Massive billowing snowy-white & orange koi tail fin
            f'<path d="M312,260 C366,174 440,144 448,204 C448,242 406,270 374,282 C412,294 446,326 436,368 C416,408 352,374 312,306 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M326,266 Q388,204 432,198 M326,298 Q386,342 424,356" fill="none" stroke="{c1}" stroke-width="7" stroke-linecap="round"/>',
            # Bold dorsal fin with black accent stripes
            f'<path d="M204,196 C236,120 318,116 336,184 C298,196 258,204 222,212 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M244,148 L258,192 M282,146 L290,188" stroke="{c3}" stroke-width="7" stroke-linecap="round"/>',
            # Sturdy muscular koi body (burnt orange + bold black & white calico patches!)
            f'<path d="M114,274 C118,204 186,176 254,188 C316,198 344,244 338,286 C332,336 286,366 220,364 C156,362 110,328 114,274 Z" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            # Bold calico black & snowy-white koi bands
            f'<path d="M222,188 C258,188 294,204 310,236 C282,256 244,252 222,226 Z" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M148,322 C188,354 256,360 302,334 C282,360 226,366 174,352 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M276,282 C302,274 328,286 328,310 C306,326 282,320 276,298 Z" fill="{c3}"/>',
            cel_highlight(192, 218, 28, 12, -18, 0.28),
            # Large sweeping white pectoral fin
            f'<path d="M200,286 C162,318 152,374 192,394 C232,400 258,358 246,306 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M206,312 L192,372" stroke="{c3}" stroke-width="6" stroke-linecap="round"/>',
            # Large fierce ivory-yellow drill horn!
            f'<polygon points="146,216 80,142 184,192" fill="{eye}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M124,182 L144,174 M106,164 L124,158" stroke="{S}" stroke-width="4" stroke-linecap="round"/>',
            # Fierce royal eye + tusks/mouth
            f'<polygon points="144,242 192,252 182,276 146,270" fill="#ffffff" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<circle cx="168" cy="258" r="8" fill="{S}"/><circle cx="165" cy="255" r="3" fill="#ffffff"/>',
            f'<path d="M116,296 Q142,308 164,296" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
        ]
        return s

    if dex == 120:  # Staryu: crisp 5-pointed brown sea star with sculpted central ridges, gold mechanical bezel & glowing faceted ruby core!
        s += [
            # Bold 5-pointed sculpted starfish silhouette
            f'<polygon points="256,74 300,196 428,200 326,278 362,404 256,330 150,404 186,278 84,200 212,196" '
            f'fill="{c1}" stroke="{S}" stroke-width="9.5" stroke-linejoin="round"/>',
            # Sculpted 3D central star ridge creases & cel-shading facets along all 5 arms
            f'<polygon points="256,74 256,256 300,196" fill="#000000" opacity="0.16"/>',
            f'<polygon points="428,200 256,256 326,278" fill="#000000" opacity="0.18"/>',
            f'<polygon points="362,404 256,256 256,330" fill="#000000" opacity="0.20"/>',
            f'<polygon points="150,404 256,256 186,278" fill="#000000" opacity="0.14"/>',
            f'<polygon points="84,200 256,256 212,196" fill="#ffffff" opacity="0.16"/>',
            f'<path d="M256,82 L256,214 M418,202 L298,244 M356,396 L282,294 M156,396 L230,294 M94,202 L214,244" '
            f'stroke="{S}" stroke-width="4.5" opacity="0.45" stroke-linecap="round"/>',
            # Iconic golden clasp band wrapping around the top-left arm!
            f'<path d="M188,200 L226,182 L240,218 L200,236 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Ornate gleaming gold central bezel ring + 6 rivet notches
            f'<circle cx="256" cy="258" r="64" fill="{c2}" stroke="{S}" stroke-width="8.5"/>',
            f'<circle cx="256" cy="258" r="52" fill="none" stroke="{eye}" stroke-width="4" opacity="0.7"/>',
            # Luminous faceted ruby (or sapphire shiny!) central crystal core!
            f'<circle cx="256" cy="258" r="42" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="256,222 286,258 256,294 226,258" fill="#ffffff" opacity="0.24"/>',
            cel_highlight(240, 240, 14, 8, -32, 0.58),
            f'<circle cx="272" cy="274" r="5" fill="#ffffff" opacity="0.65"/>',
        ]
        return s

    if dex == 121:  # Starmie: dazzling 10-point double-layered purple (or deep navy shiny) cosmic star with ornate gold halo & glowing faceted ruby core!
        s += [
            # Rear offset 5-point star rotated 36° (creating Starmie's iconic 10-pointed double star silhouette!)
            f'<polygon points="256,436 214,322 96,318 190,246 156,130 256,198 356,130 322,246 416,318 298,322" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="256,436 256,260 298,322" fill="#000000" opacity="0.24"/>',
            f'<polygon points="416,318 256,260 322,246" fill="#000000" opacity="0.22"/>',
            # Front 5-point star layered sharply in front
            f'<polygon points="256,74 298,194 426,198 324,274 360,398 256,326 152,398 188,274 86,198 214,194" '
            f'fill="{c1}" stroke="{S}" stroke-width="9.5" stroke-linejoin="round"/>',
            # 3D beveled purple/blue facets on front star
            f'<polygon points="256,74 256,256 298,194" fill="#000000" opacity="0.20"/>',
            f'<polygon points="426,198 256,256 324,274" fill="#000000" opacity="0.22"/>',
            f'<polygon points="360,398 256,256 256,326" fill="#000000" opacity="0.24"/>',
            f'<polygon points="86,198 256,256 214,194" fill="{eye}" opacity="0.32"/>',
            f'<polygon points="256,74 256,256 214,194" fill="{eye}" opacity="0.28"/>',
            # Ornate spiked 8-point golden sunburst mounting ring around central gem!
            f'<polygon points="256,178 278,208 314,198 304,234 334,256 304,278 314,314 278,304 256,334 234,304 198,314 208,278 178,256 208,234 198,198 234,208" '
            f'fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Radiant cut cosmic crimson-ruby (or magenta shiny) crystal core!
            f'<polygon points="256,204 296,232 296,280 256,308 216,280 216,232" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="256,216 284,238 284,274 256,296 228,274 228,238" fill="#ffffff" opacity="0.22"/>',
            cel_highlight(242, 236, 14, 8, -30, 0.62),
            f'<circle cx="272" cy="272" r="5" fill="#ffffff" opacity="0.72"/>',
        ]
        return s

    if dex == 122:  # Mr. Mime: theatrical pantomime jester with curved blue hair-horns, pink shoulder/knee orbs, wide gloves pressing invisible wall & clown shoes!
        s += [
            # Curled jester blue shoes + thin legs with pink knee balls
            f'<path d="M224,332 L214,386 M288,332 L298,386" stroke="{S}" stroke-width="18" stroke-linecap="round"/>',
            f'<path d="M224,332 L214,386 M288,332 L298,386" stroke="{c1}" stroke-width="10" stroke-linecap="round"/>',
            f'<circle cx="220" cy="364" r="14" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="292" cy="364" r="14" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            f'<path d="M224,394 C200,394 172,390 164,376 C158,396 176,416 218,414 C232,412 234,398 224,394 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M288,394 C312,394 340,390 348,376 C354,396 336,416 294,414 C280,412 278,398 288,394 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Slender mime torso + iconic pink belly orb + oversized pink shoulder pauldrons!
            f'<ellipse cx="256" cy="296" rx="52" ry="56" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<circle cx="256" cy="292" r="24" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="192" cy="252" r="26" fill="{c2}" stroke="{S}" stroke-width="7.5"/>',
            f'<circle cx="320" cy="252" r="26" fill="{c2}" stroke="{S}" stroke-width="7.5"/>',
            # Mime arms & HUGE 5-fingered white gloves pressed forward against an invisible barrier!
            f'<path d="M174,264 L132,276" stroke="{S}" stroke-width="18" stroke-linecap="round"/>',
            f'<path d="M174,264 L132,276" stroke="{c1}" stroke-width="10" stroke-linecap="round"/>',
            f'<path d="M98,244 C92,226 112,216 120,234 L126,220 C136,216 144,228 138,244 L150,240 C160,248 152,278 134,296 C112,302 92,282 98,244 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M338,264 L380,276" stroke="{S}" stroke-width="18" stroke-linecap="round"/>',
            f'<path d="M338,264 L380,276" stroke="{c1}" stroke-width="10" stroke-linecap="round"/>',
            f'<path d="M414,244 C420,226 400,216 392,234 L386,220 C376,216 368,228 374,244 L362,240 C352,248 360,278 378,296 C400,302 420,282 414,244 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Iconic curved blue jester hair-tufts flaring out from sides of head!
            f'<path d="M204,166 C158,154 134,126 154,96 C168,118 192,126 218,136 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M308,166 C354,154 378,126 358,96 C344,118 320,126 294,136 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Round white mime head + rosy pink clown cheeks + joyful theatrical grin
            f'<circle cx="256" cy="180" r="58" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_highlight(236, 148, 20, 9, -22, 0.45),
            f'<circle cx="208" cy="196" r="16" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="304" cy="196" r="16" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            *cute_eyes(232, 280, 174, r=11, iris=eye, sclera="#ffffff"),
            f'<path d="M232,208 Q256,228 280,208" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 123:  # Scyther: razor-sharp mantis warrior with twin huge curved white scythe blades, 4 gossamer wings & 3-crest dragon-mantis head!
        s += [
            # 4 swept translucent-cream insect wings fanning behind back!
            f'<path d="M242,226 C186,158 112,134 94,174 C116,214 176,244 234,254 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round" opacity="0.92"/>',
            f'<path d="M270,226 C326,158 400,134 418,174 C396,214 336,244 278,254 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round" opacity="0.92"/>',
            f'<path d="M238,266 C180,256 126,272 134,306 C166,316 206,304 240,290 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round" opacity="0.88"/>',
            f'<path d="M274,266 C332,256 386,272 378,306 C346,316 306,304 272,290 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round" opacity="0.88"/>',
            # Agile armored raptor-mantis legs & 3-claw talons
            f'<path d="M214,334 L178,376 L196,412 L226,412 L212,374 L236,342 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M298,334 L334,376 L316,412 L286,412 L300,374 L276,342 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Segmented wasp-waisted green thorax + cream-striped abdomen
            f'<path d="M222,226 L290,226 L278,284 L302,334 C290,362 222,362 210,334 L234,284 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M224,296 L288,296 M218,322 L294,322" stroke="{c2}" stroke-width="9" stroke-linecap="round"/>',
            f'<ellipse cx="256" cy="244" rx="22" ry="14" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            # Iconic TWIN GIANT CURVED WHITE SCYTHE BLADES sweeping forward on both arms!
            f'<path d="M218,236 L158,256 L174,278 L224,256 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M168,266 C116,242 74,174 86,104 C112,148 134,186 184,242 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M294,236 L354,256 L338,278 L288,256 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M344,266 C396,242 438,174 426,104 C400,148 378,186 328,242 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Sharp blade bevel gleams
            f'<path d="M104,148 Q128,196 168,244" fill="none" stroke="#cbd5e1" stroke-width="5" stroke-linecap="round"/>',
            f'<path d="M408,148 Q384,196 344,244" fill="none" stroke="#cbd5e1" stroke-width="5" stroke-linecap="round"/>',
            # Sharp reptilian-mantis head + iconic 3-point sweeping crown crest!
            f'<polygon points="214,158 182,92 236,136 256,82 276,136 330,92 298,158" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M210,164 L256,132 L302,164 L282,216 L256,226 L230,216 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            *fierce_eyes(232, 280, 174, w=28, h=15, iris=eye, sclera="#ffffff"),
            f'<path d="M240,204 L256,214 L272,204" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 124:  # Jynx: glamorous operatic ice-psychic diva with billowing crimson gown, sweeping golden hair, purple face/hands & bright pink lips
        s += [
            # Flowing long platinum-blonde hair fanning luxuriously behind shoulders!
            f'<path d="M174,146 C116,162 94,238 118,314 C144,328 176,316 190,282 L322,282 C336,316 368,328 394,314 C418,238 396,162 338,146 C312,92 200,92 174,146 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M142,204 C128,244 132,276 144,302 M370,204 C384,244 380,276 368,302" fill="none" stroke="{S}" stroke-width="4.5" opacity="0.4" stroke-linecap="round"/>',
            # Billowing regal crimson (or magenta shiny) ballroom dress skirt with scalloped white hem!
            f'<path d="M196,246 L316,246 C354,302 374,364 366,408 Q312,390 256,410 Q200,390 146,408 C138,364 158,302 196,246 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M150,394 Q202,374 256,396 Q310,374 362,394" fill="none" stroke="#ffffff" stroke-width="10" stroke-linecap="round"/>',
            cel_shadow("M312,256 C348,306 368,362 362,404 L288,402 C318,364 328,312 308,256 Z", 0.22),
            # Ornate golden bodice trim & hourglass waist sash
            f'<path d="M198,254 Q256,282 314,254 L302,298 Q256,314 210,298 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Elegant expressive purple hands posed gracefully at sides
            f'<path d="M196,260 C158,274 140,298 158,316 C174,322 194,306 202,290 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M316,260 C354,274 372,298 354,316 C338,322 318,306 310,290 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Purple diva face framed by sweeping golden bangs
            f'<ellipse cx="256" cy="184" rx="58" ry="56" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M196,174 C202,126 244,116 256,144 C268,116 310,126 316,174 C294,154 274,152 256,162 C238,152 218,154 196,174 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            cel_highlight(236, 126, 22, 10, -18, 0.35),
            # Large glamorous eyes + signature full rosy diva lips!
            f'<ellipse cx="232" cy="180" rx="16" ry="18" fill="{eye}" stroke="{S}" stroke-width="4.5"/><circle cx="232" cy="182" r="7" fill="{S}"/><circle cx="228" cy="176" r="3" fill="#ffffff"/>',
            f'<ellipse cx="280" cy="180" rx="16" ry="18" fill="{eye}" stroke="{S}" stroke-width="4.5"/><circle cx="280" cy="182" r="7" fill="{S}"/><circle cx="276" cy="176" r="3" fill="#ffffff"/>',
            f'<path d="M230,214 Q244,202 256,210 Q268,202 282,214 Q256,236 230,214 Z" fill="#f472b6" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 125:  # Electabuzz: ferocious electric oni-tiger with twin knobbed antennae, bold black lightning stripes, tufted tail & crackling fists!
        s += [
            # Long striped curving tail with fluffy yellow lightning-tuft tip!
            f'<path d="M312,334 C374,334 416,288 408,224 C404,196 382,190 374,212 C384,254 362,294 316,304 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="396,212 372,166 402,178 418,144 426,188 446,182 414,220" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M364,296 L382,310 M386,262 L406,272" stroke="{c2}" stroke-width="7" stroke-linecap="round"/>',
            # Muscular tiger legs & clawed feet
            f'<path d="M188,348 L172,408 L222,410 L232,354 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M324,348 L340,408 L290,410 L280,354 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Broad athletic electric-yellow torso with iconic BLACK LIGHTNING BOLT chest mark!
            f'<path d="M168,288 C164,224 202,198 256,198 C310,198 348,224 344,288 C340,352 308,380 256,380 C204,380 172,352 168,288 Z" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            # Iconic jagged black thunderbolt chest emblem + flank tiger stripes
            f'<polygon points="244,234 282,234 256,282 284,282 232,346 248,296 222,296" fill="{c2}" stroke="{S}" stroke-width="3.5" stroke-linejoin="round"/>',
            f'<polygon points="170,276 208,284 174,304" fill="{c2}"/><polygon points="342,276 304,284 338,304" fill="{c2}"/>',
            cel_shadow("M338,256 C348,318 316,374 256,378 C302,366 330,322 332,256 Z", 0.18),
            # Muscular striped arms raised with crackling electric fists
            f'<path d="M174,244 C122,244 96,216 112,184 C128,166 154,182 152,208 L184,218 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M338,244 C390,244 416,216 400,184 C384,166 358,182 360,208 L328,218 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M132,216 L154,234 M380,216 L358,234" stroke="{c2}" stroke-width="7" stroke-linecap="round"/>',
            # Twin iconic knobbed black-tipped antennae + spiky tiger head
            f'<line x1="226" y1="138" x2="206" y2="86" stroke="{S}" stroke-width="11" stroke-linecap="round"/>',
            f'<circle cx="204" cy="82" r="13" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            f'<line x1="286" y1="138" x2="306" y2="86" stroke="{S}" stroke-width="11" stroke-linecap="round"/>',
            f'<circle cx="308" cy="82" r="13" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            f'<path d="M188,176 C188,128 218,116 256,116 C294,116 324,128 324,176 C324,216 294,234 256,234 C218,234 188,216 188,176 Z" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<polygon points="244,120 256,144 268,120" fill="{c2}"/>',
            *fierce_eyes(226, 286, 170, w=30, h=16, iris=eye, sclera="#ffffff"),
            # Fanged electric snarl
            f'<path d="M222,204 Q256,222 290,204 Q256,212 222,204 Z" fill="#ffffff" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 126:  # Magmar: blazing volcanic duck-salamander with twin bumpy forehead globes, fiery neck ruff, yellow duck-beak & flaming tail!
        s += [
            # Blazing flame-tipped tail curving up right
            f'<path d="M310,336 C366,342 406,304 402,256 C384,274 364,296 316,306 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M398,266 C428,236 436,192 406,162 C400,192 384,202 382,174 C362,204 364,242 388,268 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Sturdy crimson clawed legs with yellow flame bands
            f'<path d="M190,348 L174,408 L224,410 L234,354 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M322,348 L338,408 L288,410 L278,354 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M180,378 L224,378 M288,378 L332,378" stroke="{c2}" stroke-width="8" stroke-linecap="round"/>',
            # Plump fiery body with iconic jagged YELLOW FLAME BELLY pattern!
            f'<path d="M164,292 C160,224 202,198 256,198 C310,198 352,224 348,292 C346,356 310,386 256,386 C202,386 166,356 164,292 Z" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M188,294 L208,260 L226,286 L256,248 L286,286 L304,260 L324,294 C324,350 294,378 256,378 C218,378 188,350 188,294 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Spiked fiery orange neck collar ruff + iron shackles on arms
            f'<polygon points="178,232 204,204 226,226 256,198 286,226 308,204 334,232 312,256 256,244 200,256" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M174,254 C126,256 102,282 118,314 C136,326 166,312 180,292 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M338,254 C386,256 410,282 394,314 C376,326 346,312 332,292 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Iconic twin fiery forehead bumps (classic Magmar silhouette!) + fiery crown mane
            f'<path d="M214,126 C214,82 256,80 256,118 C256,80 298,82 298,126 C318,144 316,194 294,214 L218,214 C196,194 194,144 214,126 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(232, 110, 12, 8, -18, 0.30),
            cel_highlight(280, 110, 12, 8, -18, 0.24),
            # Fierce burning eyes + iconic curved yellow Magmar duck-bill beak!
            *fierce_eyes(228, 284, 162, w=28, h=15, iris=eye, sclera="#fef08a"),
            f'<path d="M222,190 Q256,174 290,190 Q296,216 256,226 Q216,216 222,190 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M228,202 Q256,214 284,202" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 127:  # Pinsir: hulking stag-beetle juggernaut with HUGE vertical serrated white horns, vertical tooth-lined mouth & muscular clawed arms!
        s += [
            # Sturdy spiked beetle legs
            f'<path d="M188,354 L172,410 L224,412 L234,360 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M324,354 L340,410 L288,412 L278,360 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Muscular arms flexed outward with sharp white knuckle spikes
            f'<path d="M168,266 C116,264 92,296 110,332 C128,348 162,334 176,308 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M344,266 C396,264 420,296 402,332 C384,348 350,334 336,308 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # ICONIC MASSIVE SERRATED WHITE STAG-BEETLE PINCERS towering above head!
            f'<path d="M204,196 C158,158 144,102 184,64 C198,84 196,104 186,118 L208,118 L194,138 L216,138 L202,158 L224,158 L224,192 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M308,196 C354,158 368,102 328,64 C314,84 316,104 326,118 L304,118 L318,138 L296,138 L310,158 L288,158 L288,192 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Heavy oval segmented carapace body (beetle armor seams!)
            f'<path d="M164,274 C162,196 202,174 256,174 C310,174 350,196 348,274 C346,352 312,386 256,386 C200,386 166,352 164,274 Z" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            cel_highlight(218, 206, 26, 12, -24, 0.24),
            cel_shadow("M342,246 C350,316 318,380 256,384 C306,370 334,318 336,246 Z", 0.22),
            # Horizontal armor segmentation lines across abdomen
            f'<path d="M174,330 Q256,348 338,330 M184,358 Q256,372 328,358" fill="none" stroke="{S}" stroke-width="5" opacity="0.55" stroke-linecap="round"/>',
            # Menacing angled fierce eyes flanking iconic VERTICAL ZIGZAG-TOOTHED MOUTH!
            *fierce_eyes(202, 310, 242, w=32, h=17, iris=eye, sclera="#ffffff"),
            # Iconic vertical pincer-toothed oval mouth!
            f'<ellipse cx="256" cy="276" rx="22" ry="44" fill="{c3}" stroke="{S}" stroke-width="6.5"/>',
            f'<path d="M236,248 L254,256 L236,266 L254,276 L236,286 L254,296 L238,306" fill="none" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<path d="M276,248 L258,256 L276,266 L258,276 L276,286 L258,296 L274,306" fill="none" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 129:  # Magikarp: iconic splashing orange (or SOLID GOLD shiny!) koi fish with 3-point yellow crown fin, long whiskers, gaping O-mouth & derpy eyes!
        s += [
            # Tall white flapping caudal tail fin sweeping up right
            f'<path d="M324,256 C366,204 422,188 432,238 C432,262 406,276 382,282 C408,290 434,312 426,348 C406,376 356,346 322,298 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M336,264 L414,228 M336,288 L410,334" stroke="{S}" stroke-width="4.5" opacity="0.45" stroke-linecap="round"/>',
            # Iconic 3-pointed GOLDEN CROWN dorsal fin on top & smaller crown ventral fin below!
            f'<polygon points="196,204 188,128 234,174 260,114 282,174 320,136 306,208" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="218,342 214,394 246,362 266,398 286,356 298,342" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Plump curving carp fish body with scale crescents!
            f'<path d="M116,274 C124,202 192,178 260,192 C320,204 348,244 342,284 C336,332 288,360 220,356 C158,352 110,322 116,274 Z" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            cel_highlight(202, 222, 28, 12, -18, 0.34),
            cel_shadow("M336,256 C344,308 302,354 214,354 C276,346 320,312 328,256 Z", 0.18),
            # Curved fish scales + gill arc
            f'<path d="M214,228 Q232,276 210,326" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
            f'<path d="M254,244 Q268,262 254,280 M286,256 Q300,274 286,292 M258,292 Q272,310 258,324" fill="none" stroke="{S}" stroke-width="4.5" opacity="0.5" stroke-linecap="round"/>',
            # Flapping white side pectoral fin
            f'<path d="M216,288 C184,318 186,368 228,366 C256,358 260,318 240,294 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Iconic gaping thick pink-white O-lips + long curving golden carp barbels/whiskers!
            f'<ellipse cx="122" cy="288" rx="22" ry="26" fill="#fda4af" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="120" cy="288" rx="10" ry="14" fill="#9f1239"/>',
            f'<path d="M138,298 C124,344 82,366 64,342" fill="none" stroke="{S}" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M138,298 C124,344 82,366 64,342" fill="none" stroke="{c2}" stroke-width="7" stroke-linecap="round"/>',
            # Iconic huge blank derpy wide Magikarp eye!
            f'<circle cx="174" cy="248" r="24" fill="#ffffff" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="172" cy="248" r="7.5" fill="{eye}"/>',
            f'<circle cx="166" cy="240" r="4" fill="#ffffff"/>',
        ]
        return s

    if dex == 130:  # Gyarados: ferocious coiled ocean sea-serpent (blue normal / LAKE OF RAGE RED shiny!) with 3-point crown crest, long whiskers & roaring fanged jaws!
        s += [
            # Massive S-coiled serpentine dragon body looping dynamically behind & below!
            f'<path d="M120,382 C96,330 132,272 198,274 C266,276 346,310 388,264 C418,224 406,158 358,136 C322,126 306,162 326,188 C354,218 338,262 276,276" '
            f'fill="none" stroke="{S}" stroke-width="76" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M120,382 C96,330 132,272 198,274 C266,276 346,310 388,264 C418,224 406,158 358,136 C322,126 306,162 326,188 C354,218 338,262 276,276" '
            f'fill="none" stroke="{c1}" stroke-width="58" stroke-linecap="round" stroke-linejoin="round"/>',
            # Segmented cream underbelly plates curving along serpent coils!
            f'<path d="M136,368 C134,322 172,296 226,300 C282,304 344,316 382,278" fill="none" stroke="{c2}" stroke-width="22" stroke-linecap="round"/>',
            f'<path d="M168,308 L178,328 M218,292 L222,314 M276,294 L274,316 M336,288 L328,308" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
            # Dorsal spiny ridge fins along coils & tail fan
            f'<polygon points="366,132 396,94 402,148" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<polygon points="402,216 446,204 416,248" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<polygon points="104,374 62,364 90,406 68,426 126,412" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Iconic 3-horned flaring crown crest & twin side cheek fins on roaring dragon head!
            f'<polygon points="168,144 134,74 196,120 218,64 238,120 288,78 260,148" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="154,196 106,178 148,224" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="278,196 326,178 284,224" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Fierce armored sea-dragon head + gaping roaring fanged maw!
            f'<path d="M150,186 C152,136 184,120 218,120 C252,120 284,136 286,186 L278,246 C256,266 180,266 158,246 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Huge roaring open mouth with crimson throat & 4 sharp white fangs!
            f'<path d="M168,202 Q218,186 268,202 L262,250 Q218,268 174,250 Z" fill="#991b1b" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="178,200 186,226 196,200" fill="{c3}" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            f'<polygon points="240,200 250,226 258,200" fill="{c3}" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            f'<polygon points="184,250 192,228 200,252" fill="{c3}" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            f'<polygon points="236,252 244,228 252,250" fill="{c3}" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            # Flowing long dragon whiskers streaming off cheeks
            f'<path d="M156,214 C116,224 88,256 76,232" fill="none" stroke="{S}" stroke-width="12" stroke-linecap="round"/>',
            f'<path d="M156,214 C116,224 88,256 76,232" fill="none" stroke="{c1}" stroke-width="6" stroke-linecap="round"/>',
            f'<path d="M280,214 C318,224 344,254 358,232" fill="none" stroke="{S}" stroke-width="12" stroke-linecap="round"/>',
            f'<path d="M280,214 C318,224 344,254 358,232" fill="none" stroke="{c1}" stroke-width="6" stroke-linecap="round"/>',
            # Glowing furious Gyarados eyes
            *fierce_eyes(190, 246, 168, w=28, h=16, iris=eye, sclera="#fef08a"),
        ]
        return s

    if dex == 132:  # Ditto: glossy wavy lilac (or sky-blue shiny!) jelly transform blob with bumpy arms, cel-sheen, bead eyes & iconic wide smile!
        s += [
            # Soft squishy glossy puddle shadow beneath Ditto
            f'<ellipse cx="256" cy="396" rx="146" ry="24" fill="{c2}" opacity="0.38"/>',
            # Iconic wavy multi-lobed bumpy Ditto jelly silhouette (2 head bumps, 2 stubby raised arms, scalloped wavy base!)
            f'<path d="M108,358 C88,332 104,296 130,282 C102,262 94,224 122,208 C144,198 164,218 176,230 '
            f'C172,184 192,148 224,152 C242,154 248,170 258,170 C268,170 278,144 304,152 C334,162 340,198 336,232 '
            f'C352,216 376,200 396,214 C420,232 406,268 380,284 C408,302 422,338 398,364 '
            f'C376,388 338,382 308,390 C280,398 232,398 202,388 C166,380 128,384 108,358 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Layered cel-shading volume & translucent jelly sheen!
            f'<path d="M388,292 C410,322 408,358 380,374 C346,388 290,394 218,388 C294,380 358,364 382,318 Z" fill="{c2}" opacity="0.62"/>',
            f'<path d="M188,188 C196,164 222,158 234,174 C222,182 204,192 188,188 Z" fill="{c3}" opacity="0.72"/>',
            cel_highlight(298, 174, 22, 10, 18, 0.55),
            cel_highlight(136, 232, 14, 8, -28, 0.45),
            f'<circle cx="152" cy="342" r="10" fill="{c3}" opacity="0.52"/>',
            f'<circle cx="352" cy="342" r="12" fill="{c2}" opacity="0.48"/>',
            # Iconic minimalist Ditto face: widely spaced crisp bead eyes + wide gentle happy curved smile!
            f'<circle cx="212" cy="244" r="9.5" fill="{eye}"/>',
            f'<circle cx="300" cy="244" r="9.5" fill="{eye}"/>',
            f'<circle cx="209" cy="240" r="3" fill="#ffffff"/>',
            f'<circle cx="297" cy="240" r="3" fill="#ffffff"/>',
            f'<path d="M184,274 Q256,312 328,274" fill="none" stroke="{S}" stroke-width="7.5" stroke-linecap="round"/>',
            f'<path d="M178,268 Q186,278 192,276 M334,268 Q326,278 320,276" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 134:  # Vaporeon: sleek aquatic mermaid-fox with wide cream ear-fins, ruffled white neck collar, dark blue dorsal spine ridge & sweeping mermaid tail!
        s += [
            # Long sweeping aquatic mermaid-fox tail with bifurcated caudal fin!
            f'<path d="M300,342 C368,348 424,296 426,228 C426,184 398,158 372,174 C396,204 386,266 346,296 C328,308 310,312 296,312 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Mermaid split tail fin tip
            f'<path d="M398,176 C378,136 342,116 320,136 C344,154 366,174 378,192 C398,172 426,154 446,162 C438,192 414,208 394,210 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Dark blue dorsal fin spines curving along back & tail
            f'<polygon points="368,268 396,258 378,292" fill="{c3}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<polygon points="396,224 426,218 404,248" fill="{c3}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            # Graceful seated fox paws & haunches
            f'<path d="M174,344 C156,374 166,408 204,408 L224,386 L216,342 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M276,344 L294,408 L334,406 C348,386 336,356 312,340 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Sleek aquatic torso
            f'<path d="M180,296 C176,238 208,218 248,218 C292,218 326,246 322,306 C318,360 286,386 244,386 C202,386 182,356 180,296 Z" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_shadow("M316,272 C324,324 294,380 244,384 C286,372 310,330 312,272 Z", 0.16),
            # Front legs planted neatly forward
            f'<path d="M204,296 L196,404 L228,406 L236,304 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M256,296 L264,406 L296,404 L288,304 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Iconic snowy ruffled white mermaid neck collar!
            f'<path d="M172,248 C164,218 194,202 222,224 C236,204 260,204 274,224 C302,202 332,218 324,248 C306,274 274,272 248,260 C222,272 190,274 172,248 Z" fill="#f8fafc" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Iconic wide webbed cream ear-fins + tall blue central head crest!
            f'<path d="M196,162 C142,140 108,158 118,196 C142,208 176,206 200,192 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M132,174 L184,178 M136,190 L186,188" stroke="{S}" stroke-width="4" opacity="0.55" stroke-linecap="round"/>',
            f'<path d="M300,162 C354,140 388,158 378,196 C354,208 320,206 296,192 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M364,174 L312,178 M360,190 L310,188" stroke="{S}" stroke-width="4" opacity="0.55" stroke-linecap="round"/>',
            f'<path d="M236,136 C236,92 260,86 266,136 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Sleek elegant fox-mermaid head + big expressive eyes
            f'<ellipse cx="248" cy="182" rx="58" ry="50" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_highlight(228, 150, 20, 9, -22, 0.34),
            *cute_eyes(224, 272, 180, r=12, iris=eye, sclera="#ffffff"),
            f'<polygon points="242,196 254,196 248,202" fill="{S}"/>',
            f'<path d="M234,208 Q248,218 262,208" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 135:  # Jolteon: jagged electric-fox with tall pointed ears, needle-spiky white lightning ruff, bristling spiky rump & fierce posture!
        s += [
            # Bristling jagged lightning-spike rump/tail fanning behind right!
            f'<polygon points="298,274 374,234 352,276 412,268 364,310 404,334 334,344 294,330" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Agile crouching lightning-fox hind & front legs
            f'<path d="M294,324 L318,402 L348,404 L326,318 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M180,320 L166,404 L198,406 L210,324 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M224,326 L218,408 L248,408 L254,326 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M266,326 L278,406 L306,404 L294,324 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Lean electrified torso
            f'<path d="M174,282 C178,236 226,226 286,242 C328,254 342,296 322,330 C296,354 206,354 182,326 Z" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_shadow("M332,286 C330,326 292,350 212,346 C276,340 314,320 322,284 Z", 0.16),
            # Iconic RAZOR-SPIKY WHITE LIGHTNING NECK COLLAR!
            f'<polygon points="154,244 128,272 170,276 154,316 198,292 216,328 242,292 272,318 278,278 314,274 286,242 256,224 196,224" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Tall swept angular jackrabbit-fox ears with dark inner wedges!
            f'<polygon points="178,162 128,72 214,134" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="182,150 148,96 204,136" fill="{S}"/>',
            f'<polygon points="246,158 296,74 274,162" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="252,148 282,98 268,150" fill="{S}"/>',
            # Angular spiky-cheeked fox head + bold tuft + sharp sparkling eyes!
            f'<path d="M158,194 C162,144 198,130 232,134 C264,138 284,168 278,208 L294,220 L264,230 C240,248 188,248 164,228 L144,218 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(206, 152, 20, 9, -20, 0.34),
            *fierce_eyes(190, 242, 192, w=26, h=16, iris=eye, sclera="#ffffff"),
            f'<polygon points="208,210 220,210 214,216" fill="{S}"/>',
            f'<path d="M200,224 Q214,234 228,224" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
            # Crackling yellow spark accent
            f'<polygon points="396,152 374,174 390,178 368,204 402,180 388,174 410,154" fill="{c3}" stroke="{S}" stroke-width="3.5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 136:  # Flareon: plush fiery-orange fox with HUGE billowing golden-cream flame-fluff tail, luxurious fluffy collar mane & head crest!
        s += [
            # ICONIC MASSIVE FLUFFY GOLDEN-CREAM CLOUD TAIL billowing high behind right!
            f'<path d="M300,322 C354,328 422,294 426,232 C428,186 392,158 360,178 C374,148 346,124 316,144 C296,162 292,196 306,222 C286,252 294,288 300,322 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M324,254 Q362,226 394,234 M336,192 Q364,174 388,196" fill="none" stroke="{S}" stroke-width="4.5" opacity="0.35" stroke-linecap="round"/>',
            # Seated cozy orange fox legs & paws
            f'<path d="M180,324 L168,404 L202,406 L212,328 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M222,328 L220,408 L254,408 L256,328 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M288,324 L306,404 L340,402 L322,320 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Plump plush flame-fox body
            f'<path d="M168,288 C168,236 218,224 282,238 C326,248 340,292 320,334 C296,362 204,362 178,332 Z" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_shadow("M330,286 C330,332 292,358 212,354 C276,348 312,326 322,284 Z", 0.16),
            # Luxurious huge billowing golden-cream FLUFFY MANE COLLAR!
            f'<path d="M148,256 C134,278 152,306 182,304 C188,330 222,338 242,318 C264,338 298,324 298,296 C320,288 322,256 296,242 C266,222 184,222 148,256 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_highlight(192, 266, 22, 10, -18, 0.35),
            # Long soft rabbit-fox ears with dark interiors
            f'<path d="M174,168 C144,122 132,76 164,86 C188,96 204,132 206,158 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M176,152 C158,122 152,98 168,102 C182,110 192,132 194,148 Z" fill="{S}"/>',
            f'<path d="M244,158 C262,116 288,82 308,96 C318,118 296,152 272,172 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M254,152 C268,124 284,104 294,112 C298,124 282,144 268,158 Z" fill="{S}"/>',
            # Cute flame-fox head + iconic golden-cream curl head tuft!
            f'<ellipse cx="222" cy="196" rx="64" ry="52" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M206,154 C196,122 222,102 246,118 C258,108 272,126 254,148 C242,158 218,162 206,154 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            cel_highlight(198, 168, 18, 9, -20, 0.30),
            *cute_eyes(194, 248, 196, r=12.5, iris=eye, sclera="#ffffff"),
            f'<polygon points="216,214 228,214 222,220" fill="{S}"/>',
            f'<path d="M208,228 Q222,238 236,228" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 137:  # Porygon: iconic low-poly origami cyber-duck made of crisp razor-sharp pink & cyan geometric polygons!
        s += [
            # Sharp low-poly cyan tail fin angling up right
            f'<polygon points="322,262 426,184 410,238 334,306" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="322,262 426,184 378,244" fill="#ffffff" opacity="0.22"/>',
            # Blocky triangular low-poly cyan feet flanking body
            f'<polygon points="134,368 178,322 238,348 228,402 126,396" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="378,368 334,322 274,348 284,402 386,396" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="134,368 178,322 184,376" fill="#ffffff" opacity="0.24"/>',
            # Faceted geometric torso (coral-pink upper shell + sharp cyan chest wedge!)
            f'<polygon points="178,244 268,224 352,264 334,342 256,374 176,342" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="178,244 256,274 256,374 176,342" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="256,274 352,264 334,342 256,374" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<polygon points="268,224 352,264 256,274" fill="{c3}" opacity="0.65"/>',
            # Faceted cyber-duck head & long flat geometric prism bill!
            f'<polygon points="154,162 224,108 308,128 318,214 256,254 174,232" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Top-left bright geometric head facet + dark shading facet
            f'<polygon points="154,162 224,108 264,158 192,188" fill="{c3}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<polygon points="264,158 308,128 318,214 256,254" fill="#000000" opacity="0.16"/>',
            # Sharp origami prism duck beak jutting left!
            f'<polygon points="174,174 88,202 104,244 196,238" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="174,174 88,202 182,208" fill="{c3}" opacity="0.65"/>',
            f'<line x1="94" y1="224" x2="188" y2="216" stroke="{S}" stroke-width="5"/>',
            # Iconic hexagonal low-poly Porygon eyes!
            f'<polygon points="184,162 206,150 226,162 226,188 206,200 184,188" fill="#ffffff" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="196,168 206,162 216,168 216,182 206,188 196,182" fill="{eye}"/>',
            f'<polygon points="258,156 278,146 296,158 296,184 278,196 258,184" fill="#ffffff" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="270,164 278,158 286,164 286,178 278,184 270,178" fill="{eye}"/>',
        ]
        return s

    if dex == 138:  # Omanyte: adorable prehistoric ammonite with large spiral tan-cream shell, 10 wriggling sky-blue tentacles & huge sparkling eyes!
        s += [
            # Iconic large coiled ammonite nautilus shell curving above & behind!
            f'<path d="M126,246 C114,158 176,94 260,94 C344,94 402,158 394,244 C386,322 326,356 256,350 C186,344 134,308 126,246 Z" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            # Spiral ammonite chamber ribs & swirl!
            f'<path d="M256,220 C222,220 202,192 214,162 C226,132 268,124 300,142 C338,164 348,220 326,268" fill="none" stroke="{S}" stroke-width="7.5" stroke-linecap="round"/>',
            f'<path d="M168,148 L216,174 M218,104 L242,146 M288,100 L282,142 M352,134 L318,168 M384,200 L338,212 M376,268 L334,256" stroke="{c3}" stroke-width="6.5" stroke-linecap="round"/>',
            cel_highlight(206, 134, 30, 13, -24, 0.36),
            # Front shell opening lip framing Omanyte's blue face
            f'<path d="M150,248 C156,204 204,194 256,198 C308,194 356,204 362,248 L352,324 C322,354 190,354 160,324 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Shell visor overhang casting cute shadow over forehead
            f'<path d="M142,244 Q256,204 370,244 Q316,232 256,236 Q196,232 142,244 Z" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Wriggling cluster of sky-blue ammonite tentacles below face!
            f'<path d="M174,316 C144,344 124,376 144,394 C164,404 186,374 198,342 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M206,330 C190,368 184,404 208,412 C228,414 236,378 238,344 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M244,336 C240,378 246,412 268,412 C288,410 286,372 280,338 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M286,330 C300,368 314,404 338,402 C356,396 346,360 326,330 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M326,314 C356,340 384,368 370,388 C354,400 328,374 312,340 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Iconic HUGE sparkling cute Omanyte eyes!
            *cute_eyes(214, 298, 282, r=22, iris=eye, sclera="#ffffff"),
        ]
        return s

    if dex == 139:  # Omastar: ferocious spiked fossil nautilus with towering horned spiral shell, snapping beak fangs & swirling blue tentacles!
        s += [
            # Giant spiked nautilus shell towering high behind!
            f'<polygon points="154,158 104,116 178,128" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="214,106 196,52 246,96" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="286,102 318,52 324,114" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="354,156 410,124 374,192" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M126,242 C116,154 176,94 258,94 C340,94 398,154 390,242 C382,318 324,352 256,348 C188,344 134,306 126,242 Z" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M256,214 C224,214 206,188 218,160 C230,132 270,126 300,144 C336,166 344,218 322,264" fill="none" stroke="{S}" stroke-width="7.5" stroke-linecap="round"/>',
            f'<path d="M174,148 L220,174 M276,102 L274,144 M352,146 L316,174" stroke="{c3}" stroke-width="6.5" stroke-linecap="round"/>',
            # Fierce blue cephalopod face peeking under spiked visor rim
            f'<path d="M150,244 C156,204 206,196 256,200 C306,196 356,204 362,244 L348,326 C318,354 194,354 164,326 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M140,238 L194,216 L256,232 L318,216 L372,238 Q316,226 256,242 Q196,226 140,238 Z" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Dynamic writhing spiked blue tentacles splaying wildly!
            f'<path d="M168,308 C118,326 92,368 118,396 C144,408 176,374 194,338 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M202,332 C178,374 176,412 204,416 C228,414 236,378 238,342 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M248,338 C246,382 256,416 278,414 C298,408 292,370 284,336 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M294,330 C316,370 334,406 360,400 C376,388 358,352 332,324 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M336,306 C380,326 414,358 394,386 C374,400 344,370 322,336 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Fierce predatory eyes + razor-sharp interlocking white beak fangs!
            *fierce_eyes(212, 300, 266, w=34, h=20, iris=eye, sclera="#fef08a"),
            f'<path d="M214,306 L232,324 L246,304 L256,328 L266,304 L280,324 L298,306 C286,336 226,336 214,306 Z" fill="#ffffff" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 140:  # Kabuto: domed ancient chestnut horseshoe-crab trilobite shell, glowing red shadow eyes & 4 scuttling under-legs!
        s += [
            # 4 tiny scuttling dark claws peeking beneath the domed carapace
            f'<path d="M164,344 L144,394 L172,398 L192,350 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M216,356 L208,406 L234,406 L242,358 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M296,356 L304,406 L278,406 L270,358 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M348,344 L368,394 L340,398 L320,350 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Recessed dark shadow underbelly cavity where Kabuto's glowing red eyes peer out!
            f'<ellipse cx="256" cy="336" rx="134" ry="44" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            # Iconic domed ribbed horseshoe-crab trilobite shell!
            f'<path d="M98,324 C96,192 162,126 256,126 C350,126 416,192 414,324 Q336,286 256,294 Q176,286 98,324 Z" fill="{c1}" stroke="{S}" stroke-width="9.5" stroke-linejoin="round"/>',
            # Trilobite shell dorsal keel & armor flange lines
            f'<path d="M256,128 L256,292 M156,174 Q198,224 186,296 M356,174 Q314,224 326,296" fill="none" stroke="{c3}" stroke-width="6.5" stroke-linecap="round"/>',
            f'<path d="M114,306 Q256,266 398,306" fill="none" stroke="{c3}" stroke-width="7" stroke-linecap="round"/>',
            cel_highlight(202, 178, 38, 16, -24, 0.30),
            cel_shadow("M404,224 C418,266 416,304 410,322 Q336,288 256,292 C332,276 382,256 404,224 Z", 0.22),
            # Iconic two small black dorsal decoy eye-spots on top of shell!
            f'<ellipse cx="204" cy="212" rx="11" ry="15" fill="{S}"/>',
            f'<ellipse cx="308" cy="212" rx="11" ry="15" fill="{S}"/>',
            f'<circle cx="201" cy="206" r="3.5" fill="#ffffff" opacity="0.6"/>',
            f'<circle cx="305" cy="206" r="3.5" fill="#ffffff" opacity="0.6"/>',
            # Real glowing crimson eyes peeking mysteriously from pitch-black underside!
            f'<ellipse cx="212" cy="336" rx="14" ry="10" fill="{eye}" stroke="{S}" stroke-width="3.5"/>',
            f'<ellipse cx="300" cy="336" rx="14" ry="10" fill="{eye}" stroke="{S}" stroke-width="3.5"/>',
            f'<circle cx="209" cy="333" r="3.5" fill="#fef08a"/>',
            f'<circle cx="297" cy="333" r="3.5" fill="#fef08a"/>',
        ]
        return s

    if dex == 141:  # Kabutops: sleek prehistoric apex scythe-predator with crescent boomerang head-plate, segmented armor & twin MASSIVE curved bone scythes!
        s += [
            # Pointed whip-like prehistoric armored tail behind right
            f'<path d="M276,348 C328,366 386,346 414,306 C382,326 338,334 282,326 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Agile armored raptor legs & sharp double claws
            f'<path d="M214,332 L182,374 L196,412 L228,412 L214,376 L240,342 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M298,332 L330,374 L316,412 L284,412 L298,376 L272,342 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Sleek ribbed brown exoskeleton torso + overlapping gill plates
            f'<path d="M212,216 L300,216 L312,282 L288,354 L224,354 L200,282 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M210,256 Q256,272 302,256 M206,288 Q256,304 306,288 M216,320 Q256,334 296,320" fill="none" stroke="{c3}" stroke-width="6" stroke-linecap="round"/>',
            cel_shadow("M298,220 L310,282 L286,352 L256,352 C278,318 288,274 290,220 Z", 0.22),
            # ICONIC TWIN MASSIVE CURVED BONE-WHITE SCYTHE BLADE ARMS!
            f'<path d="M210,226 L146,244 L164,268 L216,248 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M158,256 C104,284 74,344 96,404 C118,356 144,322 184,274 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M302,226 L366,244 L348,268 L296,248 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M354,256 C408,284 438,344 416,404 C394,356 368,322 328,274 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Sharp blade bevel gleams
            f'<path d="M110,364 Q134,322 164,278 M402,364 Q378,322 348,278" fill="none" stroke="#cbd5e1" stroke-width="4.5" stroke-linecap="round"/>',
            # ICONIC WIDE CRESCENT-BOOMERANG PREHISTORIC SHIELD HEAD!
            f'<path d="M104,202 C108,116 176,84 256,84 C336,84 404,116 408,202 L348,176 C318,218 194,218 164,176 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_highlight(214, 114, 34, 12, -16, 0.28),
            f'<path d="M256,88 L256,144" stroke="{c3}" stroke-width="6" stroke-linecap="round"/>',
            # Fierce glowing crimson predator eyes set beneath crescent visor!
            *fierce_eyes(214, 298, 174, w=32, h=16, iris=eye, sclera="#fef08a"),
        ]
        return s

    if dex == 142:  # Aerodactyl: fierce soaring pterodactyl dragon with giant bat-like violet wings, horned crest head, serrated jaw & arrow-tipped tail!
        s += [
            # Long whip-like prehistoric tail with iconic spear-arrow tip!
            f'<path d="M266,336 C308,366 362,384 398,362" fill="none" stroke="{S}" stroke-width="18" stroke-linecap="round"/>',
            f'<path d="M266,336 C308,366 362,384 398,362" fill="none" stroke="{c1}" stroke-width="10" stroke-linecap="round"/>',
            f'<polygon points="392,364 438,334 422,384 388,376" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # MASSIVE wide bat-like pterodactyl wings with vibrant purple (or blue shiny!) membranes!
            f'<path d="M222,232 C164,158 96,104 48,134 C66,196 86,256 122,298 C154,274 188,274 218,284 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M290,232 C348,158 416,104 464,134 C446,196 426,256 390,298 C358,274 324,274 294,284 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Stone-grey wing-arm struts & claw hooks on wingtips!
            f'<path d="M224,234 L132,126 L48,134" fill="none" stroke="{S}" stroke-width="20" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M224,234 L132,126 L48,134" fill="none" stroke="{c1}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M288,234 L380,126 L464,134" fill="none" stroke="{S}" stroke-width="20" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M288,234 L380,126 L464,134" fill="none" stroke="{c1}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<polygon points="122,124 108,94 142,116" fill="{c3}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<polygon points="390,124 404,94 370,116" fill="{c3}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            # Taloned raptor feet dangling in flight
            f'<path d="M226,336 L204,394 L182,404 M204,394 L218,410" fill="none" stroke="{S}" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M226,336 L204,394 L182,404 M204,394 L218,410" fill="none" stroke="{c1}" stroke-width="7" stroke-linecap="round"/>',
            f'<path d="M286,336 L308,394 L330,404 M308,394 L294,410" fill="none" stroke="{S}" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M286,336 L308,394 L330,404 M308,394 L294,410" fill="none" stroke="{c1}" stroke-width="7" stroke-linecap="round"/>',
            # Lean muscular pterosaur chest & ribbed neck
            f'<path d="M214,244 C210,206 232,196 256,196 C280,196 302,206 298,244 C296,304 282,350 256,350 C230,350 216,304 214,244 Z" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_shadow("M292,238 C300,288 282,344 256,348 C276,334 286,292 286,238 Z", 0.20),
            # Iconic swept twin head-crest horns + fierce toothed pterosaur jaws!
            f'<polygon points="224,142 182,76 248,124" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="288,142 330,76 264,124" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M198,162 C202,118 232,112 256,112 C280,112 310,118 314,162 L292,228 L256,248 L220,228 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Open roaring serrated jaw with sharp white fangs!
            f'<path d="M214,196 L256,184 L298,196 L284,234 L256,246 L228,234 Z" fill="#991b1b" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="222,194 232,216 240,192" fill="{eye}" stroke="{S}" stroke-width="3.5"/>',
            f'<polygon points="272,192 280,216 290,194" fill="{eye}" stroke="{S}" stroke-width="3.5"/>',
            f'<polygon points="244,238 256,218 268,238" fill="{eye}" stroke="{S}" stroke-width="3.5"/>',
            *fierce_eyes(228, 284, 158, w=28, h=15, iris="#dc2626", sclera=eye),
        ]
        return s

    if dex == 143:  # Snorlax: colossal cozy napping teal (or royal blue shiny!) giant with huge round cream belly, pointed bear ears, big cream foot pads & peaceful closed eyes!
        s += [
            # Huge round cozy reclining Snorlax body
            f'<path d="M108,302 C106,204 166,162 256,162 C346,162 406,204 404,302 C402,382 346,412 256,412 C166,412 110,382 108,302 Z" fill="{c1}" stroke="{S}" stroke-width="9.5"/>',
            # ICONIC MASSIVE CREAM BELLY taking up center of silhouette!
            f'<ellipse cx="256" cy="306" rx="112" ry="92" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            cel_shadow("M396,246 C412,332 356,406 256,410 C328,396 382,334 388,246 Z", 0.20),
            # Chunky cuddly bear arms hugging belly sides with white claws
            f'<path d="M138,240 C86,250 74,296 102,326 C126,342 158,324 168,296 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M374,240 C426,250 438,296 410,326 C386,342 354,324 344,296 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # ICONIC HUGE CREAM-SOLES FEET planted forward with 3 sharp white toes & brown paw pads!
            f'<ellipse cx="164" cy="384" rx="54" ry="40" transform="rotate(-14 164 384)" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="164" cy="390" rx="28" ry="20" fill="#a8794b" stroke="{S}" stroke-width="4.5"/>',
            f'<polygon points="132,350 144,332 156,348" fill="#ffffff" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<polygon points="160,344 172,326 184,344" fill="#ffffff" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<polygon points="186,352 198,334 206,354" fill="#ffffff" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<ellipse cx="348" cy="384" rx="54" ry="40" transform="rotate(14 348 384)" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="348" cy="390" rx="28" ry="20" fill="#a8794b" stroke="{S}" stroke-width="4.5"/>',
            f'<polygon points="306,354 314,334 326,352" fill="#ffffff" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<polygon points="328,344 340,326 352,344" fill="#ffffff" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<polygon points="356,348 368,332 380,350" fill="#ffffff" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            # Pointed bear ears + round head + iconic widow's-peak cream face!
            f'<polygon points="196,134 178,76 232,112" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="316,134 334,76 280,112" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="158" rx="76" ry="62" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            # Cream heart/widow's-peak face mask
            f'<path d="M192,166 C194,126 236,120 256,144 C276,120 318,126 320,166 C322,202 292,216 256,216 C220,216 190,202 192,166 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            cel_highlight(224, 118, 22, 9, -18, 0.24),
            # Iconic peaceful sleeping closed line eyes + gentle contented smile with 2 tiny bottom fangs!
            f'<path d="M210,162 Q226,154 242,162 M270,162 Q286,154 302,162" fill="none" stroke="{eye}" stroke-width="6.5" stroke-linecap="round"/>',
            f'<path d="M226,192 Q256,204 286,192" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
            f'<polygon points="234,194 240,180 246,196" fill="#ffffff" stroke="{S}" stroke-width="3.5" stroke-linejoin="round"/>',
            f'<polygon points="266,196 272,180 278,194" fill="#ffffff" stroke="{S}" stroke-width="3.5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 144:  # Articuno: majestic legendary ice-bird with wide crystalline azure wings, 3-feathered royal cobalt crest, icy chest plumage & long flowing ribbon tail!
        s += [
            # Iconic LONG FLOWING ROYAL-BLUE RIBBON STREAMER TAIL curving gracefully below!
            f'<path d="M248,324 C216,374 152,402 104,376 C144,418 224,432 288,392 C336,364 388,376 416,356 C378,348 332,338 286,318 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M138,390 Q222,408 286,368 Q340,348 394,358" fill="none" stroke="{c2}" stroke-width="5" opacity="0.72" stroke-linecap="round"/>',
            # MASSIVE majestic frost-feathered wings spread wide in flight!
            f'<path d="M226,232 C164,148 82,116 48,158 C68,202 88,242 120,268 L98,284 C138,298 184,292 222,276 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M286,232 C348,148 430,116 464,158 C444,202 424,242 392,268 L414,284 C374,298 328,292 290,276 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Crystalline feather layer accents on wings
            f'<path d="M84,164 L196,238 M96,212 L196,258 M428,164 L316,238 M416,212 L316,258" stroke="{c3}" stroke-width="5.5" opacity="0.65" stroke-linecap="round"/>',
            f'<polygon points="74,156 122,174 104,204" fill="{c2}" opacity="0.75"/>',
            f'<polygon points="438,156 390,174 408,204" fill="{c2}" opacity="0.75"/>',
            # Talons tucked gracefully under frost-plumage torso
            f'<path d="M234,330 L220,370 M278,330 L292,370" stroke="{S}" stroke-width="12" stroke-linecap="round"/>',
            f'<path d="M234,330 L220,370 M278,330 L292,370" stroke="{c2}" stroke-width="5.5" stroke-linecap="round"/>',
            # Sleek avian chest + iconic DIAMOND-SHAPED ICY-WHITE CHEST PLUMAGE!
            f'<path d="M214,254 C210,206 232,190 256,190 C280,190 302,206 298,254 C296,310 280,344 256,344 C232,344 216,310 214,254 Z" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<polygon points="256,218 292,268 256,328 220,268" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Iconic 3-plumed royal cobalt HEAD CREST fanning upward!
            f'<polygon points="234,132 206,62 246,116 256,48 266,116 306,62 278,132" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Noble frost-bird head, sharp grey-silver beak & fierce crimson eyes!
            f'<ellipse cx="256" cy="166" rx="46" ry="42" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_highlight(238, 140, 16, 8, -22, 0.36),
            *fierce_eyes(234, 278, 162, w=22, h=13, iris=eye, sclera="#ffffff"),
            f'<polygon points="244,174 256,204 268,174" fill="#94a3b8" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 145:  # Zapdos: jagged legendary thunderbird with razor-spiked double yellow/black wings, spiky electric head crest & long needle beak!
        s += [
            # Jagged spiky lightning tail feathers pointing down-back
            f'<polygon points="222,326 192,398 238,366 256,422 274,366 320,398 290,326" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="234,334 218,378 248,354 256,392 264,354 294,378 278,334" fill="{c2}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            # MASSIVE RAZOR-JAGGED ELECTRIC WINGS (outer yellow lightning layer + inner jet-black spiked layer!)
            f'<polygon points="224,224 148,132 146,178 44,138 104,218 54,248 134,274 96,312 184,296 226,282" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="218,244 152,188 156,220 96,204 142,248 106,272 178,274 218,272" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="288,224 364,132 366,178 468,138 408,218 458,248 378,274 416,312 328,296 286,282" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="294,244 360,188 356,220 416,204 370,248 406,272 334,274 294,272" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Sharp orange thunderbird talons
            f'<path d="M228,332 L208,382 L192,390 M208,382 L222,396" fill="none" stroke="{S}" stroke-width="13" stroke-linecap="round"/>',
            f'<path d="M228,332 L208,382 L192,390 M208,382 L222,396" fill="none" stroke="{c3}" stroke-width="6.5" stroke-linecap="round"/>',
            f'<path d="M284,332 L304,382 L320,390 M304,382 L290,396" fill="none" stroke="{S}" stroke-width="13" stroke-linecap="round"/>',
            f'<path d="M284,332 L304,382 L320,390 M304,382 L290,396" fill="none" stroke="{c3}" stroke-width="6.5" stroke-linecap="round"/>',
            # Spiky jagged electric chest body
            f'<polygon points="212,216 256,196 300,216 314,276 284,344 256,356 228,344 198,276" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_shadow("M296,218 L312,276 L284,342 L256,354 C280,322 292,278 294,218 Z", 0.18),
            # Iconic WILD SPIKY LIGHTNING-CROWN HEAD!
            f'<polygon points="214,158 174,108 220,126 218,68 248,114 256,56 264,114 294,68 292,126 338,108 298,158 312,196 256,216 200,196" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Sharp black-rimmed predator eyes + iconic long sharp orange needle beak!
            *fierce_eyes(232, 280, 166, w=24, h=14, iris="#0f172a", sclera="#ffffff"),
            f'<polygon points="242,178 256,246 270,178" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 146:  # Moltres: radiant legendary fire phoenix with sweeping blazing wings, fiery head crest, golden (or BERRY-PINK shiny!) slender body & flaming tail!
        s += [
            # Flowing blazing phoenix flame tail plumes streaming below!
            f'<path d="M236,326 C198,376 154,394 128,424 C178,412 216,406 252,434 C284,404 328,414 378,422 C348,384 310,368 276,326 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M246,334 C218,374 192,394 252,412 C308,392 288,370 266,334 Z" fill="{eye}" stroke="none"/>',
            # MASSIVE BLAZING PHOENIX WINGS made of layered crimson, orange & bright yellow flames!
            f'<path d="M226,236 C174,168 118,98 62,124 C86,158 84,186 52,188 C82,226 94,254 74,274 C124,296 184,292 224,276 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M220,248 C172,196 132,148 92,162 C112,196 106,226 118,256 C154,272 192,272 220,264 Z" fill="{c3}" stroke="none"/>',
            f'<path d="M214,256 C178,222 148,194 128,208 C142,232 174,254 214,256 Z" fill="{eye}" stroke="none"/>',
            f'<path d="M286,236 C338,168 394,98 450,124 C426,158 428,186 460,188 C430,226 418,254 438,274 C388,296 328,292 288,276 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M292,248 C340,196 380,148 420,162 C400,196 406,226 394,256 C358,272 320,272 292,264 Z" fill="{c3}" stroke="none"/>',
            f'<path d="M298,256 C334,222 364,194 384,208 C370,232 338,254 298,256 Z" fill="{eye}" stroke="none"/>',
            # Slender swan-like golden (or BERRY-PINK shiny!) phoenix body & long neck!
            f'<path d="M218,266 C214,218 232,196 256,196 C280,196 298,218 294,266 C290,322 278,354 256,354 C234,354 222,322 218,266 Z" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_highlight(240, 246, 16, 22, -12, 0.28),
            # Blazing phoenix flame crest erupting from crown of head!
            f'<path d="M226,144 C202,94 224,52 256,44 C288,52 310,94 286,144 L274,116 L256,136 L238,116 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M238,130 C230,96 244,72 256,68 C268,72 282,96 274,130 Z" fill="{eye}" stroke="none"/>',
            # Regal slender phoenix head, long pointed beak & fiery fierce eyes!
            f'<ellipse cx="256" cy="166" rx="44" ry="42" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            *fierce_eyes(236, 276, 162, w=22, h=13, iris="#0f172a", sclera="#ffffff"),
            f'<polygon points="244,176 256,222 268,176" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 147:  # Dratini: adorable coiled baby blue (or pink shiny!) dragon-serpent with white feathered ear-fins, round white snout & white belly!
        s += [
            # Smoothly coiled graceful serpent tail loop resting around base!
            f'<path d="M132,354 C112,304 152,256 224,256 C296,256 376,274 394,328 C406,368 358,408 268,408 C186,408 148,386 132,354 Z" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            # Tail tip curling playfully up right
            f'<path d="M368,368 C406,364 432,326 420,286 C400,308 386,326 364,334 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Snowy white underbelly curving smoothly along coils!
            f'<path d="M148,348 C156,382 214,398 282,396 C340,394 378,368 378,342 C348,368 294,376 232,374 C186,372 158,362 148,348 Z" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            # Graceful upright arched baby dragon neck + snowy white chest strip!
            f'<path d="M188,284 C178,224 192,164 236,154 C280,144 302,196 294,258 C288,302 276,336 244,344 C208,350 194,322 188,284 Z" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M214,226 C210,276 218,324 246,340 C268,326 276,276 268,226 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            # Iconic twin winged white EAR-FINS flaring symmetrically from head!
            f'<path d="M194,162 C146,128 118,144 134,178 C122,192 142,216 176,204 L196,192 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M294,162 C342,128 370,144 354,178 C366,192 346,216 312,204 L292,192 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Cute smooth baby-dragon head + white forehead gem-oval + round white button snout!
            f'<circle cx="244" cy="176" r="58" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<ellipse cx="244" cy="144" rx="11" ry="15" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            cel_highlight(220, 144, 18, 8, -24, 0.34),
            # Large glossy expressive anime dragon eyes + big cute round white muzzle!
            *cute_eyes(214, 274, 174, r=14, iris=eye, sclera="#ffffff"),
            f'<ellipse cx="244" cy="206" rx="34" ry="24" fill="{c2}" stroke="{S}" stroke-width="6.5"/>',
            f'<path d="M228,208 Q244,218 260,208" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 148:  # Dragonair: ethereal long serpentine blue (or pink shiny!) celestial dragon with feathered wing-ears, forehead horn & glowing crystalline neck/tail ORBS!
        s += [
            # Flowing S-shaped ethereal celestial dragon coils with glowing twin TAIL ORBS!
            f'<path d="M118,378 C98,324 148,268 228,274 C308,280 396,304 412,250 C424,206 376,162 328,184 C298,200 304,242 336,262" '
            f'fill="none" stroke="{S}" stroke-width="58" stroke-linecap="round"/>',
            f'<path d="M118,378 C98,324 148,268 228,274 C308,280 396,304 412,250 C424,206 376,162 328,184 C298,200 304,242 336,262" '
            f'fill="none" stroke="{c1}" stroke-width="42" stroke-linecap="round"/>',
            # Pearly white underbelly flowing along curves
            f'<path d="M126,380 C122,332 164,294 232,296 C300,298 378,312 404,268" fill="none" stroke="{c2}" stroke-width="16" stroke-linecap="round"/>',
            # Iconic glowing crystalline TAIL ORBS (cyan normal / GOLD shiny!)
            f'<circle cx="118" cy="378" r="22" fill="{c3}" stroke="{S}" stroke-width="6.5"/>',
            cel_highlight(111, 370, 7, 4, -24, 0.72),
            f'<circle cx="152" cy="396" r="18" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            cel_highlight(146, 390, 5, 3, -24, 0.72),
            # Tall regal arched neck rising gracefully
            f'<path d="M196,282 C192,226 196,174 222,150 L272,162 C258,206 264,258 268,298 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M214,204 C214,244 222,276 244,292 C256,274 256,238 250,204 Z" fill="{c2}"/>',
            # Iconic glowing crystalline NECK ORB pendant!
            f'<circle cx="228" cy="238" r="22" fill="{c3}" stroke="{S}" stroke-width="6.5"/>',
            cel_highlight(220, 230, 8, 4.5, -24, 0.78),
            # Graceful feathered angelic white EAR-WINGS sweeping upward!
            f'<path d="M198,136 C138,94 98,108 114,154 C96,170 116,198 158,186 C174,178 192,168 202,162 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M286,136 C346,94 386,108 370,154 C388,170 368,198 326,186 C310,178 292,168 282,162 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Slender mystical dragon head + small pearl forehead horn!
            f'<polygon points="234,116 242,74 254,116" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<ellipse cx="242" cy="152" rx="52" ry="44" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_highlight(222, 124, 18, 8, -22, 0.36),
            *cute_eyes(216, 268, 152, r=12.5, iris=eye, sclera="#ffffff"),
            f'<path d="M226,178 Q242,188 258,178" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 149:  # Dragonite: lovable stout honey-orange (or OLIVE-GREEN shiny!) dragon with small teal bat-wings, curly antennae, striped cream belly & big friendly snout!
        s += [
            # Iconic compact teal (or purple shiny!) bat-like dragon wings behind shoulders!
            f'<path d="M198,216 C134,146 74,144 64,198 C92,224 114,254 134,274 C156,256 178,256 196,262 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M314,216 C378,146 438,144 448,198 C420,224 398,254 378,274 C356,256 334,256 316,262 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M196,218 C144,162 96,154 64,198 M316,218 C368,162 416,154 448,198" fill="none" stroke="{c1}" stroke-width="11" stroke-linecap="round"/>',
            # Thick friendly curving tail sweeping right
            f'<path d="M314,344 C378,354 428,314 422,268 C394,288 362,308 318,312 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Sturdy dragon feet with white claws
            f'<path d="M178,352 C158,374 162,408 206,410 L234,398 L228,354 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M334,352 C354,374 350,408 306,410 L278,398 L284,354 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Plump huggable orange dragon body + horizontal-striped pale cream belly!
            f'<path d="M158,298 C156,222 198,196 256,196 C314,196 356,222 354,298 C352,366 312,394 256,394 C200,394 160,366 158,298 Z" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="316" rx="66" ry="68" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<path d="M198,292 Q256,306 314,292 M192,320 Q256,334 320,320 M200,348 Q256,362 312,348" fill="none" stroke="{S}" stroke-width="4.5" opacity="0.55" stroke-linecap="round"/>',
            cel_shadow("M348,264 C358,328 320,388 256,392 C306,378 338,328 340,264 Z", 0.16),
            # Friendly plump arms outstretched
            f'<path d="M172,246 C128,252 108,280 124,308 C142,320 168,306 180,286 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M340,246 C384,252 404,280 388,308 C370,320 344,306 332,286 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Iconic tiny horn + TWIN LONG CURLY ANTENNAE streaming off head!
            f'<path d="M226,126 C204,88 168,86 156,112" fill="none" stroke="{S}" stroke-width="12" stroke-linecap="round"/>',
            f'<path d="M226,126 C204,88 168,86 156,112" fill="none" stroke="{c2}" stroke-width="6" stroke-linecap="round"/>',
            f'<path d="M286,126 C308,88 344,86 356,112" fill="none" stroke="{S}" stroke-width="12" stroke-linecap="round"/>',
            f'<path d="M286,126 C308,88 344,86 356,112" fill="none" stroke="{c2}" stroke-width="6" stroke-linecap="round"/>',
            f'<polygon points="246,124 256,92 266,124" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Warm friendly dragon head + broad smiling snout + kind eyes!
            f'<ellipse cx="256" cy="168" rx="64" ry="52" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_highlight(232, 138, 22, 10, -20, 0.30),
            *cute_eyes(226, 286, 158, r=12.5, iris=eye, sclera="#ffffff"),
            f'<ellipse cx="256" cy="196" rx="46" ry="26" fill="{c1}" stroke="{S}" stroke-width="6.5"/>',
            f'<circle cx="238" cy="186" r="3.5" fill="{S}"/><circle cx="274" cy="186" r="3.5" fill="{S}"/>',
            f'<path d="M228,202 Q256,220 284,202" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 150:  # Mewtwo: iconic sleek psychic clone legendary with twin blunt cat-ears, neck cable, muscular thighs, purple (or GREEN shiny!) belly & massive sweeping whip tail!
        s += [
            # Psychic energy aura glow behind Mewtwo
            f'<circle cx="256" cy="248" r="168" fill="{c2}" opacity="0.14"/>',
            # ICONIC MASSIVE SWEEPING PURPLE (OR EMERALD-GREEN SHINY!) TAIL looping powerfully around right!
            f'<path d="M274,344 C354,368 426,326 426,252 C426,188 386,144 352,158 C374,186 382,238 354,274 C332,300 302,312 272,314 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(392, 208, 16, 8, 28, 0.30),
            # Iconic bio-engineered curved neck-to-spine cable tube!
            f'<path d="M276,178 C312,184 316,214 288,224" fill="none" stroke="{S}" stroke-width="18" stroke-linecap="round"/>',
            f'<path d="M276,178 C312,184 316,214 288,224" fill="none" stroke="{c1}" stroke-width="9" stroke-linecap="round"/>',
            # Iconic sculpted powerful thighs & long feline digitigrade legs!
            f'<path d="M196,294 C166,312 164,354 196,368 L184,412 L222,414 L232,354 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M316,294 C346,312 348,354 316,368 L328,412 L290,414 L280,354 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Sleek humanoid armored chest + iconic PURPLE (or GREEN shiny!) belly & lower abdomen!
            f'<path d="M214,224 C212,200 232,192 256,192 C280,192 300,200 298,224 L288,274 C312,300 308,356 256,362 C204,356 200,300 224,274 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M214,296 C214,272 234,264 256,264 C278,264 298,272 298,296 C300,336 282,360 256,360 C230,360 212,336 214,296 Z" fill="{c2}" stroke="{S}" stroke-width="6.5"/>',
            # Sculpted pectoral armor rib plate
            f'<path d="M214,226 Q256,256 298,226 Q282,262 256,264 Q230,262 214,226 Z" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Slender psychic arms with iconic 3-orb finger tips (left hand glowing with psychic sphere!)
            f'<path d="M216,226 C172,226 142,208 134,186 L154,174 C166,194 188,202 220,202 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<circle cx="132" cy="176" r="18" fill="{c2}" opacity="0.65"/>',
            f'<circle cx="132" cy="176" r="9" fill="#ffffff" opacity="0.85"/>',
            f'<path d="M296,226 C334,238 352,268 338,294 L318,284 C324,266 312,250 292,244 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Iconic twin blunt rectangular feline horns + piercing psychic Mewtwo head!
            f'<polygon points="214,126 196,76 232,82 240,122" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="298,126 316,76 280,82 272,122" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M206,158 C206,118 228,108 256,108 C284,108 306,118 306,158 C306,188 286,204 256,206 C226,204 206,188 206,158 Z" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_highlight(236, 128, 18, 8, -20, 0.45),
            # Piercing fierce glowing violet (or emerald shiny!) Mewtwo eyes + serious brow!
            *fierce_eyes(230, 282, 158, w=28, h=16, iris=eye, sclera="#ffffff"),
            f'<path d="M240,186 Q256,192 272,186" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 151:  # Mew: adorable floating mythical pink (or SKY-BLUE shiny!) kitten sprite with huge sparkling blue eyes, long floating bunny-paws & looping ribbon tail!
        s += [
            # Soft glowing mythical psychic halo ring behind Mew
            f'<circle cx="256" cy="250" r="154" fill="{c2}" opacity="0.22"/>',
            # ICONIC EXTRA-LONG GRACEFUL LOOPING RIBBON TAIL with teardrop oval tip!
            f'<path d="M286,322 C356,338 416,294 416,222 C416,152 368,94 316,106 C284,114 282,154 314,164 C354,176 382,128 408,102" '
            f'fill="none" stroke="{S}" stroke-width="20" stroke-linecap="round"/>',
            f'<path d="M286,322 C356,338 416,294 416,222 C416,152 368,94 316,106 C284,114 282,154 314,164 C354,176 382,128 408,102" '
            f'fill="none" stroke="{c1}" stroke-width="11" stroke-linecap="round"/>',
            f'<ellipse cx="416" cy="96" rx="22" ry="14" transform="rotate(-32 416 96)" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            # Iconic large long floating kangaroo-kitten hind feet tucked joyfully!
            f'<path d="M188,308 C154,332 146,374 176,396 C206,412 232,386 226,348 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M276,308 C310,332 318,374 288,396 C258,412 232,386 238,348 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="184" cy="376" rx="14" ry="18" transform="rotate(-16 184 376)" fill="{c2}" opacity="0.7"/>',
            f'<ellipse cx="280" cy="376" rx="14" ry="18" transform="rotate(16 280 376)" fill="{c2}" opacity="0.7"/>',
            # Slender playful floating mythical kitten torso
            f'<path d="M192,276 C190,224 214,208 238,208 C266,208 290,228 286,282 C282,332 262,354 236,354 C208,354 194,328 192,276 Z" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_shadow("M282,260 C288,308 268,350 234,352 C262,340 276,304 278,260 Z", 0.14),
            # Tiny cute kitten forepaws tucked happily near chest
            f'<path d="M196,246 C168,256 164,282 184,292 C198,296 210,282 212,268 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M272,246 C300,256 304,282 284,292 C270,296 258,282 256,268 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Cute triangular feline ears + smooth sculpted kitten head!
            f'<path d="M188,154 C166,118 176,88 214,116 L224,140 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M286,154 C308,118 298,88 260,116 L250,140 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<ellipse cx="237" cy="176" rx="64" ry="54" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_highlight(212, 144, 22, 10, -22, 0.42),
            # Iconic HUGE luminous sparkling ocean-blue anime eyes!
            *cute_eyes(208, 266, 174, r=17, iris=c3, sclera="#ffffff"),
            f'<ellipse cx="208" cy="178" rx="8" ry="10" fill="{eye}" opacity="0.7"/>',
            f'<ellipse cx="266" cy="178" rx="8" ry="10" fill="{eye}" opacity="0.7"/>',
            f'<circle cx="203" cy="166" r="5" fill="#ffffff"/><circle cx="261" cy="166" r="5" fill="#ffffff"/>',
            # Sweet tiny cat smile
            f'<path d="M226,204 Q237,214 248,204" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    return None
