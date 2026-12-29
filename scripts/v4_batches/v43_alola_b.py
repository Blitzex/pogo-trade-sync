"""
High-craft v4.3 cel-shaded SVG upgrades for ALL 43 Alola B Pokémon (#767–#809):

  #767 Wimpod, #768 Golisopod, #769 Sandygast, #770 Palossand, #771 Pyukumuku,
  #772 Código Cero, #773 Silvally, #774 Minior, #775 Komala, #776 Turtonator,
  #777 Togedemaru, #778 Mimikyu, #779 Bruxish, #780 Drampa, #781 Dhelmise,
  #782 Jangmo-o, #783 Hakamo-o, #784 Kommo-o, #785 Tapu Koko, #786 Tapu Lele,
  #787 Tapu Bulu, #788 Tapu Fini, #789 Cosmog, #790 Cosmoem, #791 Solgaleo,
  #792 Lunala, #793 Nihilego, #794 Buzzwole, #795 Pheromosa, #796 Xurkitree,
  #797 Celesteela, #798 Kartana, #799 Guzzlord, #800 Necrozma, #801 Magearna,
  #802 Marshadow, #803 Poipole, #804 Naganadel, #805 Stakataka, #806 Blacephalon,
  #807 Zeraora, #808 Meltan, #809 Melmetal.

Every species satisfies SVG_QUALITY_RULES.md: >= 14 anatomical primitives,
>= 5 curved paths/polygons, cel-shading shadows + specular highlights,
expressive species-accurate eyes, and verified authentic Normal & Shiny palettes.
"""
from __future__ import annotations

from typing import Dict, List
from v4_batches.svg_primitives import OUTLINE, cel_highlight, cel_shadow, cute_eyes, fierce_eyes, dot_eyes

# Verified authentic Normal ("np") and Shiny ("sp") 5-tuples: (bg, c1, c2, c3, eye)
V43_PALETTE_OVERRIDES_ALOLA_B: Dict[int, dict] = {
    767: {"curated": True, "np": ("#292638", "#cbd5e1", "#a78bfa", "#64748b", "#1e293b"), "sp": ("#3a1f26", "#f1f5f9", "#ef4444", "#94a3b8", "#1e293b")},
    768: {"curated": True, "np": ("#25273a", "#cbd5e1", "#9333ea", "#334155", "#facc15"), "sp": ("#2c242c", "#f8fafc", "#dc2626", "#334155", "#facc15")},
    769: {"curated": True, "np": ("#382e1c", "#e2b866", "#ef4444", "#1e293b", "#fef3c7"), "sp": ("#22242e", "#3f3f46", "#ef4444", "#09090b", "#facc15")},
    770: {"curated": True, "np": ("#382c1a", "#dfb25c", "#ef4444", "#38bdf8", "#1e293b"), "sp": ("#22242e", "#3f3f46", "#ef4444", "#facc15", "#09090b")},
    771: {"curated": True, "np": ("#251b2b", "#1e293b", "#ec4899", "#f8fafc", "#ec4899"), "sp": ("#193622", "#16a34a", "#facc15", "#f8fafc", "#facc15")},
    772: {"curated": True, "np": ("#242830", "#64748b", "#a16207", "#10b981", "#e2e8f0"), "sp": ("#362c1c", "#b89e64", "#d97706", "#2dd4bf", "#fef08a")},
    773: {"curated": True, "np": ("#242836", "#f8fafc", "#334155", "#38bdf8", "#facc15"), "sp": ("#38311a", "#fef08a", "#334155", "#38bdf8", "#f59e0b")},
    774: {"curated": True, "np": ("#33251e", "#a67c52", "#f472b6", "#e2c799", "#fde047"), "sp": ("#1b1d28", "#1e293b", "#f472b6", "#38bdf8", "#fde047")},
    775: {"curated": True, "np": ("#242b38", "#94a3b8", "#9a5b32", "#f8fafc", "#1e293b"), "sp": ("#382232", "#94a3b8", "#f472b6", "#f8fafc", "#1e293b")},
    776: {"curated": True, "np": ("#3d1c18", "#dc2626", "#facc15", "#334155", "#f97316"), "sp": ("#342622", "#57534e", "#facc15", "#b91c1c", "#fb923c")},
    777: {"curated": True, "np": ("#272b36", "#cbd5e1", "#f8fafc", "#facc15", "#64748b"), "sp": ("#362e20", "#f5e6c8", "#ffffff", "#d97706", "#78716c")},
    778: {"curated": True, "np": ("#36301e", "#f5e9a0", "#1e293b", "#ef4444", "#8b5a2b"), "sp": ("#26272e", "#d4d4d8", "#18181b", "#71717a", "#52525b")},
    779: {"curated": True, "np": ("#3d1e34", "#ec4899", "#facc15", "#0ea5e9", "#a855f7"), "sp": ("#3d1c1c", "#dc2626", "#facc15", "#22c55e", "#f8fafc")},
    780: {"curated": True, "np": ("#163834", "#5eead4", "#f8fafc", "#facc15", "#ef4444"), "sp": ("#3a2e16", "#d99b38", "#f8fafc", "#f97316", "#ef4444")},
    781: {"curated": True, "np": ("#183624", "#15803d", "#7c4a26", "#facc15", "#38bdf8"), "sp": ("#3b1c1e", "#b91c1c", "#475569", "#facc15", "#38bdf8")},
    782: {"curated": True, "np": ("#262a36", "#94a3b8", "#facc15", "#e2e8f0", "#1e293b"), "sp": ("#3a3016", "#fde047", "#ec4899", "#fef9c3", "#1e293b")},
    783: {"curated": True, "np": ("#252834", "#64748b", "#facc15", "#dc2626", "#f8fafc"), "sp": ("#3a2f16", "#eab308", "#ec4899", "#f43f5e", "#fef08a")},
    784: {"curated": True, "np": ("#302c1e", "#64748b", "#facc15", "#dc2626", "#fef08a"), "sp": ("#2e3818", "#a3e635", "#ec4899", "#facc15", "#f43f5e")},
    785: {"curated": True, "np": ("#3a2c14", "#facc15", "#f97316", "#1e293b", "#38bdf8"), "sp": ("#1b1d26", "#1e293b", "#facc15", "#f97316", "#38bdf8")},
    786: {"curated": True, "np": ("#3d1e34", "#f472b6", "#1e293b", "#f8fafc", "#38bdf8"), "sp": ("#1c1e28", "#1e293b", "#f472b6", "#f8fafc", "#38bdf8")},
    787: {"curated": True, "np": ("#3d1a1c", "#dc2626", "#facc15", "#1e293b", "#f8fafc"), "sp": ("#1b1d26", "#1e293b", "#facc15", "#dc2626", "#f8fafc")},
    788: {"curated": True, "np": ("#2a1d42", "#9333ea", "#38bdf8", "#1e293b", "#e9d5ff"), "sp": ("#1b1e2a", "#1e293b", "#38bdf8", "#c084fc", "#f8fafc")},
    789: {"curated": True, "np": ("#1a2245", "#3b82f6", "#a855f7", "#facc15", "#38bdf8"), "sp": ("#2c1c45", "#4f46e5", "#ec4899", "#facc15", "#fde047")},
    790: {"curated": True, "np": ("#1b2245", "#facc15", "#1d4ed8", "#818cf8", "#38bdf8"), "sp": ("#2d1c45", "#f59e0b", "#7e22ce", "#ec4899", "#38bdf8")},
    791: {"curated": True, "np": ("#382e18", "#f8fafc", "#facc15", "#f97316", "#38bdf8"), "sp": ("#3d161a", "#dc2626", "#facc15", "#f97316", "#38bdf8")},
    792: {"curated": True, "np": ("#191c42", "#312e81", "#facc15", "#6366f1", "#38bdf8"), "sp": ("#3d161e", "#b91c1c", "#facc15", "#ec4899", "#38bdf8")},
    793: {"curated": True, "np": ("#162d45", "#f8fafc", "#7dd3fc", "#38bdf8", "#1e3a5f"), "sp": ("#3a3114", "#fef9c3", "#facc15", "#f59e0b", "#713f12")},
    794: {"curated": True, "np": ("#3d181c", "#dc2626", "#fca5a5", "#1e293b", "#e2e8f0"), "sp": ("#1a3820", "#dc2626", "#4ade80", "#1e293b", "#e2e8f0")},
    795: {"curated": True, "np": ("#2a2c38", "#f8fafc", "#fef3c7", "#facc15", "#38bdf8"), "sp": ("#1f2029", "#f8fafc", "#1e293b", "#facc15", "#38bdf8")},
    796: {"curated": True, "np": ("#1b2230", "#1e293b", "#f8fafc", "#38bdf8", "#facc15"), "sp": ("#162a48", "#2563eb", "#f8fafc", "#38bdf8", "#facc15")},
    797: {"curated": True, "np": ("#1d3824", "#86efac", "#cbd5e1", "#16a34a", "#facc15"), "sp": ("#262c38", "#f8fafc", "#cbd5e1", "#eab308", "#38bdf8")},
    798: {"curated": True, "np": ("#2a2a36", "#f8fafc", "#f97316", "#facc15", "#334155"), "sp": ("#202b3d", "#f8fafc", "#facc15", "#38bdf8", "#1e293b")},
    799: {"curated": True, "np": ("#1a1c28", "#1e293b", "#facc15", "#38bdf8", "#ec4899"), "sp": ("#2c2a34", "#f8fafc", "#f97316", "#38bdf8", "#facc15")},
    800: {"curated": True, "np": ("#1a1c28", "#1e293b", "#38bdf8", "#facc15", "#ec4899"), "sp": ("#162448", "#1d4ed8", "#38bdf8", "#facc15", "#f472b6")},
    801: {"curated": True, "np": ("#2a2c36", "#cbd5e1", "#facc15", "#f472b6", "#dc2626"), "sp": ("#232732", "#e2e8f0", "#fde047", "#64748b", "#dc2626")},
    802: {"curated": True, "np": ("#1e212e", "#334155", "#22c55e", "#f97316", "#ef4444"), "sp": ("#2a1b40", "#4c1d95", "#c084fc", "#a855f7", "#f97316")},
    803: {"curated": True, "np": ("#2b1c42", "#9333ea", "#ec4899", "#38bdf8", "#581c87"), "sp": ("#3a3118", "#f8fafc", "#facc15", "#38bdf8", "#334155")},
    804: {"curated": True, "np": ("#291840", "#7e22ce", "#ec4899", "#38bdf8", "#facc15"), "sp": ("#3a3014", "#facc15", "#1e293b", "#38bdf8", "#f8fafc")},
    805: {"curated": True, "np": ("#232834", "#64748b", "#94a3b8", "#38bdf8", "#1e293b"), "sp": ("#3a2f14", "#eab308", "#fef08a", "#38bdf8", "#451a03")},
    806: {"curated": True, "np": ("#3d2036", "#f8fafc", "#ec4899", "#38bdf8", "#facc15"), "sp": ("#162045", "#1e3a8a", "#ec4899", "#38bdf8", "#facc15")},
    807: {"curated": True, "np": ("#3a2f14", "#facc15", "#1e293b", "#38bdf8", "#22c55e"), "sp": ("#222b38", "#f8fafc", "#1e293b", "#22d3ee", "#22c55e")},
    808: {"curated": True, "np": ("#362e16", "#facc15", "#cbd5e1", "#ef4444", "#1e293b"), "sp": ("#3a2814", "#f59e0b", "#e2e8f0", "#38bdf8", "#1e293b")},
    809: {"curated": True, "np": ("#252a38", "#cbd5e1", "#facc15", "#ef4444", "#1e293b"), "sp": ("#282a36", "#e2e8f0", "#f59e0b", "#38bdf8", "#1e293b")},
}


def build_v43_alola_b_body(dex: int, c1: str, c2: str, c3: str, eye: str) -> List[str] | None:
    S = OUTLINE
    s: List[str] = []

    if dex == 767:  # Wimpod: crouched armored trilobite isopod + sweeping ribbon antennae + skittering legs
        s += [
            # Fan-shaped segmented tail fins
            f'<polygon points="354,314 432,286 416,326 438,354 352,350" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M360,328 L412,318 M358,340 L416,342" stroke="{S}" stroke-width="4" stroke-linecap="round"/>',
            # Six skittering legs beneath underside
            f'<path d="M168,354 L142,396 M206,364 L188,404 M248,368 L238,406 M290,366 L300,404 M328,360 L348,396" fill="none" stroke="{S}" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M168,354 L142,396 M206,364 L188,404 M248,368 L238,406 M290,366 L300,404 M328,360 L348,396" fill="none" stroke="{c2}" stroke-width="6" stroke-linecap="round"/>',
            # Soft purple/crimson underside belly
            f'<path d="M120,342 Q256,386 382,340 L368,314 Q256,332 132,316 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Layered trilobite armored carapace plates (back to front)
            f'<path d="M294,244 C354,246 392,286 386,336 C350,348 310,348 280,336 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M222,226 C296,216 352,258 346,332 C300,346 244,348 206,336 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M116,326 C120,248 184,210 258,220 C276,258 272,312 246,342 C188,352 134,348 116,326 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Dark carapace stripes & plate dividers
            f'<path d="M254,224 C272,262 268,308 248,340 M312,240 C328,274 326,314 312,342" fill="none" stroke="{c3}" stroke-width="6" stroke-linecap="round"/>',
            f'<path d="M138,298 Q186,282 232,296 L222,330 Q176,336 132,320 Z" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            # Sweeping long ribbon-like feeler whiskers curving up and back
            f'<path d="M150,256 C106,204 114,132 192,126 C248,122 288,154 328,144" fill="none" stroke="{S}" stroke-width="16" stroke-linecap="round"/>',
            f'<path d="M150,256 C106,204 114,132 192,126 C248,122 288,154 328,144" fill="none" stroke="{c1}" stroke-width="8" stroke-linecap="round"/>',
            f'<path d="M180,244 C156,192 184,148 258,156 C302,162 342,188 378,176" fill="none" stroke="{S}" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M180,244 C156,192 184,148 258,156 C302,162 342,188 378,176" fill="none" stroke="{c2}" stroke-width="6" stroke-linecap="round"/>',
            cel_highlight(192, 246, 36, 14, -18, 0.34),
            cel_shadow("M376,294 C384,324 352,344 264,344 C318,334 354,316 364,290 Z", 0.18),
            # Nervous peering visor eyes
            f'<path d="M148,298 L178,286 L180,310 L150,314 Z" fill="{eye}" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            f'<circle cx="164" cy="298" r="5" fill="#ffffff"/>',
            f'<path d="M202,292 L228,298 L224,314 L198,312 Z" fill="{eye}" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            f'<circle cx="212" cy="300" r="4.5" fill="#ffffff"/>',
        ]
        return s

    if dex == 768:  # Golisopod: towering armored samurai-isopod warrior + giant scythe claws + secondary arms
        s += [
            # Towering layered armored hunchback shell plates
            f'<path d="M138,242 C142,138 202,94 256,94 C310,94 370,138 374,242 C376,312 332,366 256,374 C180,366 136,312 138,242 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M150,174 Q256,136 362,174 M142,226 Q256,192 370,226" fill="none" stroke="{S}" stroke-width="7" stroke-linecap="round"/>',
            # Heavy armored legs
            f'<path d="M174,344 L148,414 L198,414 L216,358 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M338,344 L364,414 L314,414 L296,358 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="154,394 196,394 188,416 146,416" fill="{c1}" stroke="{S}" stroke-width="5"/>',
            f'<polygon points="358,394 316,394 324,416 366,416" fill="{c1}" stroke="{S}" stroke-width="5"/>',
            # Segmented dark purple/crimson armored torso & belly plates
            f'<path d="M196,246 L316,246 L304,358 L256,378 L208,358 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M210,276 Q256,292 302,276 M214,314 Q256,330 298,314 M222,346 Q256,360 290,346" fill="none" stroke="{c2}" stroke-width="9" stroke-linecap="round"/>',
            # Secondary small inner raptorial forelimbs tucked on chest
            f'<path d="M212,262 L182,292 L212,318" fill="none" stroke="{S}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M212,262 L182,292 L212,318" fill="none" stroke="{c1}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M300,262 L330,292 L300,318" fill="none" stroke="{S}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M300,262 L330,292 L300,318" fill="none" stroke="{c1}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>',
            # Massive primary armored scythe-gauntlet arms!
            f'<path d="M162,216 C100,224 72,272 86,330 C98,366 138,378 164,344 C132,324 128,284 156,262 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="88,332 108,378 128,348 152,374 162,338" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M350,216 C412,224 440,272 426,330 C414,366 374,378 348,344 C380,324 384,284 356,262 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="424,332 404,378 384,348 360,374 350,338" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Samurai helmet head + trailing swept antennae
            f'<path d="M214,154 C166,118 118,124 88,158 M298,154 C346,118 394,124 424,158" fill="none" stroke="{S}" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M214,154 C166,118 118,124 88,158 M298,154 C346,118 394,124 424,158" fill="none" stroke="{c2}" stroke-width="6" stroke-linecap="round"/>',
            f'<path d="M188,186 C194,132 232,118 256,118 C280,118 318,132 324,186 L298,238 L256,250 L214,238 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="204,198 256,214 308,198 292,238 256,248 220,238" fill="{c3}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            cel_highlight(230, 146, 26, 10, -18, 0.34),
            cel_shadow("M358,186 C366,268 334,342 256,368 C306,348 344,292 346,196 Z", 0.18),
            # Fierce glowing yellow samurai visor eyes
            *fierce_eyes(228, 284, 212, w=32, h=16, iris=eye, sclera=eye),
            f'<path d="M234,234 L244,246 L256,236 L268,246 L278,234" fill="none" stroke="{c2}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 769:  # Sandygast: haunted beach sand mound + tilted red beach shovel + hollow gaping mouth
        s += [
            # Iconic tilted red plastic beach shovel planted in crown!
            f'<path d="M256,196 L284,96" stroke="{S}" stroke-width="24" stroke-linecap="round"/>',
            f'<path d="M256,196 L284,96" stroke="{c2}" stroke-width="13" stroke-linecap="round"/>',
            f'<path d="M252,102 C258,64 316,66 322,104 C324,122 250,120 252,102 Z" fill="none" stroke="{S}" stroke-width="18" stroke-linejoin="round"/>',
            f'<path d="M252,102 C258,64 316,66 322,104 C324,122 250,120 252,102 Z" fill="none" stroke="{c2}" stroke-width="9" stroke-linejoin="round"/>',
            # Swirling layered haunted sand mound base
            f'<path d="M108,386 C92,354 126,320 148,292 C144,244 180,210 214,196 C234,174 282,174 300,198 '
            f'C336,210 368,246 364,294 C390,320 420,354 402,388 C372,414 140,414 108,386 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Soft sand-dune contour ridges
            f'<path d="M126,356 Q190,336 256,348 Q322,360 386,344" fill="none" stroke="{S}" stroke-width="5" opacity="0.32" stroke-linecap="round"/>',
            f'<path d="M168,236 Q256,216 342,238" fill="none" stroke="{S}" stroke-width="5" opacity="0.28" stroke-linecap="round"/>',
            cel_highlight(212, 224, 34, 14, -22, 0.28),
            cel_shadow("M358,274 C386,326 408,376 366,396 C320,408 264,408 214,404 C308,396 368,366 352,282 Z", 0.22),
            # Giant dark hollow cave-mouth with jagged sandy drips
            f'<path d="M174,316 C180,282 332,282 338,316 C344,368 308,394 256,394 C204,394 168,368 174,316 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="196,292 214,318 232,290 256,316 280,290 298,318 316,292" fill="{c1}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<polygon points="204,388 222,364 244,388 268,388 290,364 308,388" fill="{c1}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            # Eerie hollowed eye pits with glowing phantom dots
            f'<circle cx="204" cy="252" r="20" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="308" cy="252" r="20" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="204" cy="252" r="6.5" fill="{eye}"/>',
            f'<circle cx="308" cy="252" r="6.5" fill="{eye}"/>',
            # Scattered sand grains / tiny beach pebbles around base
            f'<circle cx="144" cy="368" r="8" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="366" cy="364" r="7" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="348" cy="378" r="5.5" fill="{c2}" stroke="{S}" stroke-width="3.5"/>',
        ]
        return s

    if dex == 770:  # Palossand: haunted sandcastle fortress + spinning red shovel + twin turrets + shell gems
        s += [
            # Spinning red plastic beach shovel planted on central keep!
            f'<path d="M256,144 L256,74" stroke="{S}" stroke-width="20" stroke-linecap="round"/>',
            f'<path d="M256,144 L256,74" stroke="{c2}" stroke-width="10" stroke-linecap="round"/>',
            f'<path d="M226,74 C226,46 286,46 286,74 C286,90 226,90 226,74 Z" fill="none" stroke="{S}" stroke-width="15"/>',
            f'<path d="M226,74 C226,46 286,46 286,74 C286,90 226,90 226,74 Z" fill="none" stroke="{c2}" stroke-width="7"/>',
            # Left & Right flanking sandcastle battlement turrets
            f'<path d="M100,256 L100,196 L124,196 L124,214 L144,214 L144,196 L168,196 L168,214 L184,214 L184,264 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M328,264 L328,214 L344,214 L344,196 L368,196 L368,214 L388,214 L388,196 L412,196 L412,256 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Central tall castle keep with crenellations
            f'<path d="M188,242 L188,136 L216,136 L216,158 L240,158 L240,136 L272,136 L272,158 L296,158 L296,136 L324,136 L324,242 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Massive lower fortress wall & sandy mound skirt
            f'<path d="M100,252 L412,252 L426,386 C384,414 128,414 86,386 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Wall texture brick & sand lines
            f'<path d="M114,284 L398,284 M102,340 L160,340 M352,340 L410,340" stroke="{S}" stroke-width="5" opacity="0.30" stroke-linecap="round"/>',
            cel_highlight(218, 180, 26, 12, -14, 0.26),
            cel_shadow("M386,252 L422,384 C390,404 330,406 276,406 C348,396 382,366 376,252 Z", 0.22),
            # Colored beach shell / sea-glass gem studs along battlements!
            f'<circle cx="142" cy="242" r="11" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="370" cy="242" r="11" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="256" cy="252" r="12" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="204" cy="254" r="9" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="308" cy="254" r="9" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            # Giant gaping dungeon-gate mouth with jagged sandy fangs
            f'<path d="M168,312 C176,278 336,278 344,312 L350,392 C310,404 202,404 162,392 Z" fill="{eye}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="184,290 206,322 228,286 256,324 284,286 306,322 328,290" fill="{c1}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<polygon points="196,396 218,368 242,398 270,398 294,368 316,396" fill="{c1}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            # Eerie recessed castle-window eyes on central keep
            f'<rect x="206" y="178" width="28" height="38" rx="14" fill="{eye}" stroke="{S}" stroke-width="5.5"/>',
            f'<rect x="278" y="178" width="28" height="38" rx="14" fill="{eye}" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="220" cy="196" r="6" fill="#fef08a"/>',
            f'<circle cx="292" cy="196" r="6" fill="#fef08a"/>',
        ]
        return s

    if dex == 771:  # Pyukumuku: plump velvety sea cucumber + 6 bright dorsal spikes + fluffy pom tail + white 'w' mouth
        s += [
            # Fluffy pom-pom spiky tail tuft on the right
            f'<path d="M358,280 C392,248 432,260 416,292 C442,306 426,348 390,342 C396,368 358,368 346,338 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Back row of 3 pointed dorsal spikes
            f'<polygon points="194,186 214,126 236,184" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="248,176 270,118 292,178" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="300,192 326,142 340,202" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Tiny stubby sea-cucumber nub feet underneath
            f'<ellipse cx="182" cy="382" rx="26" ry="16" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="260" cy="388" rx="28" ry="16" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="330" cy="380" rx="24" ry="15" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            # Plump velvety bean-pear sea-cucumber main body
            f'<path d="M112,298 C108,214 176,174 256,174 C336,174 394,224 388,304 C382,368 326,388 252,388 C166,388 114,358 112,298 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Front row of 3 bright pointed dorsal spikes anchored on body
            f'<polygon points="168,204 178,148 206,196" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="222,196 238,138 264,192" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="278,206 302,154 320,210" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            cel_highlight(192, 232, 34, 14, -20, 0.24),
            cel_shadow("M380,264 C388,334 338,382 248,384 C312,374 358,342 368,272 Z", 0.24),
            # Iconic glossy white 'w' mouth (with cheeky little white inner-fist ridge!)
            f'<path d="M150,316 C150,298 176,294 190,312 C204,294 230,298 230,316 C230,336 206,342 190,328 C174,342 150,336 150,316 Z" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Expressive bright pink/yellow glossy eyes with crisp catchlights
            f'<ellipse cx="152" cy="272" rx="14" ry="16" fill="{eye}" stroke="{S}" stroke-width="4.5"/>',
            f'<ellipse cx="228" cy="272" rx="14" ry="16" fill="{eye}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="148" cy="266" r="5" fill="#ffffff"/>',
            f'<circle cx="224" cy="266" r="5" fill="#ffffff"/>',
            # Subtle cute sea-foam bubbles floating nearby
            f'<circle cx="96" cy="208" r="10" fill="{c3}" opacity="0.55" stroke="{S}" stroke-width="3"/>',
            f'<circle cx="116" cy="182" r="6" fill="{c3}" opacity="0.55" stroke="{S}" stroke-width="2.5"/>',
        ]
        return s

    if dex == 772:  # Código Cero (Type: Null): chimera beast + heavy bronze restraint helmet + silver axe crest + fish tail
        s += [
            # Bright emerald/teal fan-shaped fish tail sweeping up behind!
            f'<path d="M342,276 C394,242 432,190 416,144 C386,158 370,186 354,218 C362,172 346,138 318,136 C322,188 326,232 320,268 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M346,246 L396,174 M336,232 L340,156" stroke="{S}" stroke-width="4.5" stroke-linecap="round" opacity="0.5"/>',
            # Rear muscular beast legs + armored green knee cuffs
            f'<path d="M300,318 L322,408 L360,408 L348,308 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M254,322 L270,408 L302,408 L294,318 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<rect x="314" y="370" width="44" height="18" rx="6" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            # Chimera torso + shaggy fur ruff around neck
            f'<path d="M168,266 C198,238 292,238 346,274 C362,312 346,348 298,354 C244,358 186,348 168,314 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_shadow("M342,282 C356,316 336,348 264,350 C310,340 332,318 334,284 Z", 0.20),
            # Front clawed reptilian forelegs
            f'<path d="M180,308 L156,408 L194,408 L218,322 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M214,314 L208,408 L244,408 L248,322 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="152,408 164,394 176,408 188,394 198,408" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            # Silver mechanical neck collar & heavy mane tufts
            f'<path d="M150,248 L196,216 L246,246 L236,294 L172,296 Z" fill="{eye}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Iconic towering silver axe-blade crest mounted on restraint helmet!
            f'<path d="M196,144 L232,68 L286,96 L244,162 Z" fill="{eye}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M226,88 L266,104" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
            # Heavy bronze/brown bolted containment helmet encasing head
            f'<path d="M108,216 L138,142 L242,140 L254,216 L216,256 L124,248 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M108,216 L154,206 L150,248 L124,248 Z" fill="{eye}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<line x1="158" y1="144" x2="152" y2="246" stroke="{S}" stroke-width="6"/>',
            cel_highlight(192, 166, 26, 10, -14, 0.28),
            # Circular emerald-green restraint lock-bolt on side of mask
            f'<circle cx="212" cy="192" r="20" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="212" cy="192" r="7" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            # Glowing intense eye peering through the mask visor slit
            f'<polygon points="128,184 162,178 158,198 130,198" fill="{S}"/>',
            f'<circle cx="146" cy="188" r="6" fill="#fef08a"/>',
        ]
        return s

    if dex == 773:  # Silvally: liberated white-maned chimera + sleek silver RKS crest + feathered plumed tail
        s += [
            # Sweeping feathered white & cyan plumed chimera tail
            f'<path d="M336,280 C392,232 430,164 402,110 C376,126 364,164 346,204 C346,154 328,118 298,124 C308,182 318,228 312,272 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M342,248 C372,208 394,166 394,132" fill="none" stroke="{c3}" stroke-width="7" stroke-linecap="round"/>',
            # Hind athletic dark legs
            f'<path d="M300,318 L322,412 L358,412 L348,308 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M254,322 L270,412 L302,412 L292,318 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Sleek charcoal-slate muscular body
            f'<path d="M172,262 C208,236 294,238 344,274 C358,314 338,348 292,354 C242,358 192,346 172,312 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_shadow("M340,282 C352,316 332,348 262,350 C306,340 328,318 330,286 Z", 0.24),
            # Front clawed forelimbs
            f'<path d="M180,304 L152,412 L188,412 L214,318 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M214,312 L212,412 L246,412 L248,320 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="150,412 162,396 174,412 186,396 194,412" fill="{c1}" stroke="{S}" stroke-width="4"/>',
            # Dramatic jagged white feathered mane & neck ruff
            f'<path d="M148,256 L176,204 L258,214 L274,268 L236,306 L208,286 L186,314 L158,282 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Sweeping metallic cyan-trimmed RKS head crest fin!
            f'<path d="M176,144 C202,82 262,64 304,88 C272,116 254,142 238,166 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M196,136 C218,98 254,84 282,94" fill="none" stroke="{c3}" stroke-width="7" stroke-linecap="round"/>',
            # Sculpted lupine-avian white head + fierce beak-snout
            f'<path d="M104,194 C118,144 176,126 232,146 C254,174 246,220 212,238 C166,248 124,234 104,194 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M104,194 L148,198 L138,224 L112,216 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            cel_highlight(176, 152, 26, 10, -18, 0.36),
            # Iconic glowing circular RKS Drive disk on cheek!
            f'<circle cx="212" cy="196" r="19" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="212" cy="196" r="11" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="212" cy="196" r="4" fill="#ffffff"/>',
            # Sharp glowing golden-amber predator eye
            f'<polygon points="134,172 174,166 168,186 138,186" fill="{eye}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<circle cx="154" cy="176" r="5" fill="{S}"/>',
            f'<circle cx="151" cy="173" r="2.2" fill="#ffffff"/>',
        ]
        return s

    if dex == 774:  # Minior: faceted cracked meteoroid shell + glowing star core peeking through + orbiting shards
        s += [
            # Orbiting tiny meteor shards & star dust
            f'<polygon points="104,162 126,144 138,168 116,184" fill="{c1}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="384,148 412,136 416,166 390,174" fill="{c1}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="106,348 134,336 142,366 114,376" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="382,350 408,338 416,368 390,378" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Main jagged 10-sided polygonal faceted meteor shell (NOT a smooth circle!)
            f'<polygon points="256,112 328,136 378,194 388,266 356,344 294,386 218,386 156,344 124,266 134,194 184,136" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Faceted rocky plates & bevel planes
            f'<polygon points="256,112 328,136 302,196 256,174 210,196 184,136" fill="{c3}" opacity="0.45" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<polygon points="124,266 176,252 194,322 156,344" fill="{c3}" opacity="0.35" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            f'<polygon points="388,266 336,252 318,322 356,344" fill="#000000" opacity="0.18"/>',
            # Glowing jagged star-core fissures cracking across the shell!
            f'<path d="M184,136 L224,218 L134,266 M328,136 L288,218 L378,266 M224,296 L218,386 M288,296 L294,386" fill="none" stroke="{c2}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M184,136 L224,218 L134,266 M328,136 L288,218 L378,266 M224,296 L218,386 M288,296 L294,386" fill="none" stroke="{S}" stroke-width="3" stroke-linecap="round"/>',
            # Inner 5-pointed star core revealed cleanly at center!
            f'<polygon points="256,184 278,232 330,238 290,274 302,326 256,298 210,326 222,274 182,238 234,232" '
            f'fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            cel_highlight(232, 160, 26, 11, -18, 0.30),
            cel_shadow("M356,196 L384,266 L352,340 L292,382 C332,350 356,296 356,196 Z", 0.22),
            # Sparkling rock speckles / shiny rainbow confetti dots
            f'<circle cx="174" cy="186" r="8" fill="{eye}" stroke="{S}" stroke-width="3.5"/>',
            f'<circle cx="338" cy="196" r="7" fill="{c3}" stroke="{S}" stroke-width="3.5"/>',
            f'<circle cx="172" cy="316" r="7" fill="{c2}" stroke="{S}" stroke-width="3.5"/>',
            f'<circle cx="338" cy="316" r="8" fill="{eye}" stroke="{S}" stroke-width="3.5"/>',
            # Cute glowing star-core eyes peeking straight ahead
            f'<ellipse cx="234" cy="260" rx="8" ry="13" fill="{S}"/>',
            f'<ellipse cx="278" cy="260" rx="8" ry="13" fill="{S}"/>',
            f'<circle cx="232" cy="255" r="3.5" fill="#ffffff"/>',
            f'<circle cx="276" cy="255" r="3.5" fill="#ffffff"/>',
        ]
        return s

    if dex == 775:  # Komala: drowsy koala tightly hugging its textured wooden log pillow + fluffy white ears
        s += [
            # Huge fluffy koala ears with snowy white fur tufts
            f'<circle cx="164" cy="176" r="52" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M132,162 C136,136 176,132 192,158 C198,186 176,214 148,208 C126,202 124,180 132,162 Z" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="348" cy="176" r="52" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M380,162 C376,136 336,132 320,158 C314,186 336,214 364,208 C386,202 388,180 380,162 Z" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            # Plump sleepy koala torso behind log
            f'<ellipse cx="256" cy="306" rx="76" ry="74" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="316" rx="46" ry="48" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            # Round koala head with soft tuft
            f'<path d="M180,224 C178,162 216,138 256,138 C296,138 334,162 332,224 C330,270 296,292 256,292 C216,292 182,270 180,224 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_highlight(224, 168, 28, 12, -20, 0.30),
            cel_shadow("M326,204 C332,256 298,288 256,288 C292,280 314,254 318,206 Z", 0.16),
            # Peaceful closed sleeping koala eyes + oversized glossy black oval nose
            f'<path d="M202,224 Q216,238 230,224 M282,224 Q296,238 310,224" fill="none" stroke="{S}" stroke-width="6.5" stroke-linecap="round"/>',
            f'<ellipse cx="256" cy="236" rx="22" ry="30" fill="{eye}" stroke="{S}" stroke-width="5.5"/>',
            f'<ellipse cx="249" cy="224" rx="7" ry="10" fill="#ffffff" opacity="0.34"/>',
            # Signature big horizontal wooden log pillow hugged tightly!
            f'<rect x="106" y="302" width="300" height="84" rx="22" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="116" cy="344" rx="20" ry="40" fill="#fde68a" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="116" cy="344" rx="10" ry="20" fill="none" stroke="{S}" stroke-width="4" opacity="0.6"/>',
            f'<ellipse cx="396" cy="344" rx="20" ry="40" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<path d="M156,326 L236,326 M274,354 L364,354 M176,368 L244,368" stroke="{S}" stroke-width="5" opacity="0.38" stroke-linecap="round"/>',
            # Cute koala arms & stubby feet hugging around the log
            f'<path d="M180,294 C166,318 168,354 198,356 C220,356 226,330 218,298 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M332,294 C346,318 344,354 314,356 C292,356 286,330 294,298 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<ellipse cx="206" cy="388" rx="26" ry="18" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="306" cy="388" rx="26" ry="18" fill="{c1}" stroke="{S}" stroke-width="7"/>',
        ]
        return s

    if dex == 776:  # Turtonator: volcano mine-shell dragon turtle + conical explosive spikes + fluted tubular snout
        s += [
            # Massive spiky dark sea-mine back shell towering behind body!
            f'<path d="M174,242 C178,128 242,88 318,108 C384,126 420,206 402,298 C386,362 326,388 264,378 Z" fill="{c3}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Iconic fiery orange/yellow conical blast-mine spikes studding the shell!
            f'<polygon points="248,106 258,56 288,104" fill="{eye}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="326,118 370,82 362,140" fill="{eye}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="386,184 442,174 402,226" fill="{eye}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="396,274 448,296 392,316" fill="{eye}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Hexagonal explosive blast plates on shell face
            f'<polygon points="274,174 312,158 346,182 340,224 300,240 266,214" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="292,188 310,180 326,192 322,212 304,220 288,208" fill="{eye}" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            f'<polygon points="324,258 358,248 378,274 366,308 332,316 312,290" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Spiky volcano tail
            f'<path d="M352,356 L418,378 L398,402 L338,386 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Heavy red reptilian body + yellow ribbed armor belly
            f'<path d="M138,284 C144,232 198,214 256,226 C312,238 336,294 322,358 C302,394 202,396 156,368 C134,344 134,312 138,284 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M152,290 Q206,278 260,300 L254,376 Q200,384 156,362 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M158,318 Q206,312 256,326 M160,346 Q206,342 254,352" fill="none" stroke="{S}" stroke-width="4.5"/>',
            # Heavy clawed turtle-dragon limbs
            f'<path d="M154,348 L128,412 L176,412 L192,364 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M266,356 L264,414 L314,414 L308,358 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Star-spiked yellow collar framing neck
            f'<polygon points="140,248 168,218 206,244 238,220 248,262 198,274 148,272" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Iconic fluted tubular dragon snout & crested turtle head
            f'<path d="M148,214 C144,166 184,142 224,158 C246,174 248,216 220,236 C188,246 156,238 148,214 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M158,200 L86,210 L82,238 L158,236 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<ellipse cx="84" cy="224" rx="10" ry="15" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            cel_highlight(192, 168, 22, 9, -18, 0.30),
            cel_shadow("M376,176 C406,234 398,324 336,368 C366,334 384,268 374,186 Z", 0.22),
            # Fierce yellow reptile eye
            f'<polygon points="168,176 206,172 202,194 170,192" fill="{c2}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<circle cx="186" cy="184" r="5" fill="{S}"/>',
            f'<circle cx="184" cy="181" r="2.2" fill="#ffffff"/>',
        ]
        return s

    if dex == 777:  # Togedemaru: chubby round spiky hedgehog + triangular chevron stripes + lightning-rod tail
        s += [
            # Metallic lightning-rod zig-zag tail curling up behind right shoulder!
            f'<path d="M352,248 L398,196 L364,178 L414,124" fill="none" stroke="{S}" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M352,248 L398,196 L364,178 L414,124" fill="none" stroke="{eye}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>',
            # Cute rounded mouse-hedgehog ears
            f'<path d="M150,184 C124,132 164,104 204,142 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M152,168 C142,144 164,130 184,148 Z" fill="{eye}"/>',
            f'<path d="M362,184 C388,132 348,104 308,142 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M360,168 C370,144 348,130 328,148 Z" fill="{eye}"/>',
            # Chubby stubby feet underneath
            f'<ellipse cx="196" cy="388" rx="28" ry="18" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="316" cy="388" rx="28" ry="18" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            # Plump round hedgehog body with spiky side-tufts
            f'<path d="M122,276 C114,194 176,144 256,144 C336,144 398,194 390,276 C384,354 334,390 256,390 C178,390 128,354 122,276 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Iconic triangular golden-yellow & slate-gray geometric back/side spines!
            f'<polygon points="122,256 158,230 156,286" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="128,308 170,292 166,344" fill="{eye}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="390,256 354,230 356,286" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="384,308 342,292 346,344" fill="{eye}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="236,144 256,178 276,144" fill="{c3}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            # Crisp white scalloped belly & cheek mask
            f'<path d="M168,266 C172,226 340,226 344,266 C352,334 316,384 256,384 C196,384 160,334 168,266 Z" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            cel_highlight(218, 178, 30, 12, -18, 0.32),
            cel_shadow("M382,248 C392,326 344,384 256,386 C318,376 364,334 372,256 Z", 0.16),
            # Cute tiny paws tucked on white belly
            f'<ellipse cx="212" cy="322" rx="18" ry="12" fill="{c1}" stroke="{S}" stroke-width="5.5"/>',
            f'<ellipse cx="300" cy="322" rx="18" ry="12" fill="{c1}" stroke="{S}" stroke-width="5.5"/>',
            # Cheek electric sacs, happy mouse mouth & glossy bead eyes
            f'<circle cx="182" cy="278" r="15" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="330" cy="278" r="15" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            *dot_eyes(214, 298, 254, r=11.5, color=S),
            f'<path d="M242,272 Q249,282 256,272 Q263,282 270,272" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 778:  # Mimikyu: ICONIC droopy Pikachu rag disguise + wooden lightning stick tail + eerie chest peep-holes!
        s += [
            # Hand-carved brown wooden lightning-bolt stick tail propped behind!
            f'<polygon points="318,354 358,312 342,300 392,244 374,232 424,186 436,216 394,258 408,270 364,318 378,330 330,372" '
            f'fill="{eye}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M376,262 L404,232" stroke="{S}" stroke-width="3.5" opacity="0.45" stroke-linecap="round"/>',
            # Creepy dark shadow tendrils peeking under tattered cloth hem!
            f'<path d="M168,384 C156,412 184,418 202,398 C218,422 248,422 256,400 C272,422 302,420 314,398 C332,418 358,408 344,382 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Tattered conical rag cloak body with wavy stitched hem
            f'<path d="M196,264 L316,264 L350,374 C332,392 310,376 292,392 C274,376 238,376 220,392 C202,376 180,392 162,374 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_shadow("M312,266 L346,372 C328,386 300,382 268,384 C308,372 322,334 306,266 Z", 0.18),
            # EERIE REAL MIMIKYU PEEP-HOLE EYES glowing inside dark chest slit!
            f'<path d="M214,318 Q256,306 298,318 Q294,344 256,344 Q218,344 214,318 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="236" cy="328" r="7" fill="#fef08a"/>',
            f'<circle cx="276" cy="328" r="7" fill="#fef08a"/>',
            f'<circle cx="234" cy="326" r="2.5" fill="#ffffff"/>',
            f'<circle cx="274" cy="326" r="2.5" fill="#ffffff"/>',
            # Iconic lopsided bent Pikachu rag ears (left upright-bent, right flopped sharply sideways!)
            f'<path d="M204,166 C184,116 174,80 198,64 C224,78 232,120 236,162 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M188,106 C182,84 186,70 198,64 C214,74 220,90 222,108 Q206,100 188,106 Z" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<path d="M286,162 C322,118 372,116 394,148 C374,174 334,182 296,192 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M350,126 C370,126 384,134 394,148 C382,162 366,170 348,174 Q358,150 350,126 Z" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            # Droopy tilted Pikachu rag head
            f'<path d="M174,228 C166,172 204,142 254,144 C304,146 336,184 326,236 C318,274 282,288 244,286 C202,284 178,264 174,228 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_highlight(218, 174, 24, 10, -20, 0.28),
            # Hand-drawn scribbled black crayon eyes, red-orange crayon cheeks & jagged zigzag mouth!
            f'<path d="M206,204 C198,192 222,190 222,208 C222,222 202,222 204,208 C206,200 216,202 214,210" fill="none" stroke="{c2}" stroke-width="6.5" stroke-linecap="round"/>',
            f'<path d="M276,206 C268,194 292,192 292,210 C292,224 272,224 274,210 C276,202 286,204 284,212" fill="none" stroke="{c2}" stroke-width="6.5" stroke-linecap="round"/>',
            f'<circle cx="198" cy="240" r="14" fill="none" stroke="{c3}" stroke-width="7" stroke-dasharray="10 3"/>',
            f'<circle cx="198" cy="240" r="7" fill="{c3}" opacity="0.7"/>',
            f'<circle cx="298" cy="244" r="14" fill="none" stroke="{c3}" stroke-width="7" stroke-dasharray="10 3"/>',
            f'<circle cx="298" cy="244" r="7" fill="{c3}" opacity="0.7"/>',
            f'<polyline points="222,250 234,242 246,254 258,242 270,254 282,246" fill="none" stroke="{c2}" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 779:  # Bruxish: psychedelic diamond reef triggerfish + blooming head flower + lush lips & gnashing teeth
        s += [
            # Flowing wavy psychedelic dorsal & anal fins + forked tail fin
            f'<path d="M356,244 L430,192 L414,258 L434,322 L356,280 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M254,168 C294,126 350,136 372,184 L326,208 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M236,348 C286,396 346,386 368,334 L318,318 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Iconic blooming lotus/psychic flower antenna on forehead!
            f'<path d="M188,176 C174,142 184,116 206,104" fill="none" stroke="{S}" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M188,176 C174,142 184,116 206,104" fill="none" stroke="{c1}" stroke-width="6" stroke-linecap="round"/>',
            f'<path d="M206,104 C176,84 184,54 212,68 C222,42 254,48 250,76 C278,70 280,104 252,110 C258,136 226,138 216,118 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<circle cx="226" cy="92" r="10" fill="{c1}" stroke="{S}" stroke-width="4"/>',
            # Diamond-shaped vibrant tropical triggerfish body
            f'<path d="M98,266 C132,186 210,148 282,164 C344,178 386,222 388,266 C386,312 342,356 276,368 C202,380 128,336 98,266 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Psychedelic yellow, cyan & sunburst reef stripes!
            f'<path d="M188,162 C214,208 214,316 184,358 L224,366 C252,318 252,208 228,158 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M254,162 C276,208 276,316 250,366 L292,362 C318,314 318,214 294,168 Z" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="326" cy="264" r="24" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="326" cy="264" r="10" fill="{c1}"/>',
            cel_highlight(210, 194, 34, 12, -16, 0.30),
            cel_shadow("M376,240 C384,300 338,354 242,366 C308,354 358,314 368,244 Z", 0.18),
            # Fabulous pectoral fin
            f'<path d="M226,284 C258,274 282,296 272,324 C252,334 226,316 226,284 Z" fill="{c1}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Big glossy purple/white lips parted to show rectangular gnashing teeth!
            f'<path d="M92,262 C82,240 126,232 146,258 C126,286 82,286 92,262 Z" fill="{eye}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<rect x="100" y="252" width="32" height="18" rx="4" fill="#ffffff" stroke="{S}" stroke-width="4.5"/>',
            f'<line x1="112" y1="252" x2="112" y2="270" stroke="{S}" stroke-width="3.5"/>',
            f'<line x1="122" y1="252" x2="122" y2="270" stroke="{S}" stroke-width="3.5"/>',
            # Glamorous long-lashed side fish eye!
            f'<circle cx="170" cy="222" r="20" fill="#ffffff" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="166" cy="222" r="10" fill="{c3}"/>',
            f'<circle cx="166" cy="222" r="5" fill="{S}"/>',
            f'<circle cx="162" cy="217" r="3.5" fill="#ffffff"/>',
            f'<path d="M174,202 L192,190 M184,210 L204,204 M186,222 L206,222" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 780:  # Drampa: gentle serpentine cloud-dragon + billowy white cloud mane/arms/tail + yellow grandpa eyebrows
        s += [
            # Sweeping S-curved serpentine dragon body & cloud-puffed tail!
            f'<path d="M294,350 C366,358 416,304 402,236 C390,192 346,192 332,230 C322,262 340,294 316,312" fill="none" stroke="{S}" stroke-width="46" stroke-linecap="round"/>',
            f'<path d="M294,350 C366,358 416,304 402,236 C390,192 346,192 332,230 C322,262 340,294 316,312" fill="none" stroke="{c1}" stroke-width="30" stroke-linecap="round"/>',
            # Billowy white cumulus cloud-tail tuft
            f'<path d="M326,204 C312,172 346,144 374,162 C394,142 430,162 420,194 C442,212 422,248 390,240 C374,256 336,246 332,222 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Plump seafoam/gold dragon belly & yellow-striped scales
            f'<path d="M174,274 C168,214 218,186 266,202 C312,218 332,276 318,342 C304,386 226,396 184,366 C164,342 168,308 174,274 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M198,274 Q246,268 286,284 L276,374 Q236,386 196,366 Z" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<path d="M202,306 Q244,302 282,312 M200,338 Q240,336 278,344" fill="none" stroke="{S}" stroke-width="4.5"/>',
            # Big fluffy cumulus cloud wing-arms floating out on both sides!
            f'<path d="M188,266 C144,244 102,266 108,304 C88,326 112,366 148,354 C168,368 202,348 198,314 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M300,266 C340,254 374,278 364,316 C378,342 350,374 316,358 C298,368 278,344 288,314 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Gentle rounded dragon head + fluffy white cloud moustache/beard
            f'<path d="M176,174 C172,114 218,86 264,96 C306,106 326,148 312,196 C296,232 238,244 198,224 C176,212 176,192 176,174 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # White fluffy cloud neck-beard & cheek puffs
            f'<path d="M172,216 C158,244 194,264 218,246 C238,268 274,264 288,242 C316,254 334,224 312,202 C288,220 202,222 172,216 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Friendly big rounded snout
            f'<ellipse cx="212" cy="196" rx="44" ry="28" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="192" cy="190" r="5" fill="{S}"/>',
            f'<circle cx="218" cy="190" r="5" fill="{S}"/>',
            cel_highlight(246, 118, 28, 12, -16, 0.30),
            cel_shadow("M312,138 C320,184 294,224 244,230 C282,218 302,188 304,142 Z", 0.16),
            # Iconic thick drooping golden-yellow grandfather eyebrows & gentle crimson eyes!
            f'<path d="M172,146 C196,120 232,126 244,154 C220,162 192,162 172,146 Z" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M312,146 C288,120 256,126 246,154 C268,162 292,162 312,146 Z" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            *cute_eyes(214, 272, 168, r=13, iris=eye, sclera="#ffffff"),
        ]
        return s

    if dex == 781:  # Dhelmise: ghostly ship's helm wheel + rusty iron anchor scythe + spectral kelp cloak + compass eye!
        s += [
            # Heavy rusty iron anchor shaft & huge curved anchor fluke on the right!
            f'<path d="M294,168 C362,158 416,204 416,276 C416,356 352,412 268,408 C222,406 184,386 164,358 L202,336 C216,360 244,372 276,372 C332,372 374,330 374,276 C374,228 338,198 294,202 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="154,378 134,322 198,342" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="416,276 446,246 436,306" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # 8 wooden ship's wheel handles radiating out from helm!
            f'<path d="M226,102 L226,358 M98,230 L354,230 M136,140 L316,320 M316,140 L136,320" stroke="{S}" stroke-width="22" stroke-linecap="round"/>',
            f'<path d="M226,102 L226,358 M98,230 L354,230 M136,140 L316,320 M316,140 L136,320" stroke="{c2}" stroke-width="11" stroke-linecap="round"/>',
            # Outer wooden ship's helm ring
            f'<circle cx="226" cy="230" r="96" fill="none" stroke="{S}" stroke-width="26"/>',
            f'<circle cx="226" cy="230" r="96" fill="none" stroke="{c2}" stroke-width="14"/>',
            # Thick tattered spectral kelp / seaweed vines draped around wheel & anchor!
            f'<path d="M136,164 C164,124 234,116 284,144 C318,164 334,218 320,264 C308,302 270,328 242,366 C230,336 226,314 202,344 C186,316 164,332 146,312 C130,276 120,204 136,164 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M332,208 C362,226 382,262 368,312 C348,292 340,262 320,242 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            cel_highlight(188, 166, 26, 11, -24, 0.24),
            cel_shadow("M310,188 C326,244 302,308 248,354 C284,312 302,256 300,196 Z", 0.22),
            # Iconic glowing 8-point nautical compass-rose eye in wheel hub!
            f'<circle cx="226" cy="230" r="46" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="226" cy="230" r="34" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<polygon points="226,192 235,220 264,230 235,240 226,268 217,240 188,230 217,220" fill="{S}"/>',
            f'<polygon points="226,204 232,224 252,230 232,236 226,256 220,236 200,230 220,224" fill="{eye}"/>',
            f'<circle cx="226" cy="230" r="7" fill="#ffffff"/>',
        ]
        return s

    if dex == 782:  # Jangmo-o: plucky armored quadruped dragon + oversized golden heart forehead scale
        s += [
            # Curved armored dragon tail with golden scale tip
            f'<path d="M312,334 C378,330 416,284 402,232 C384,238 366,266 350,290 C336,304 320,308 304,308 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="396,216 420,232 406,258 384,242" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Sturdy quadruped legs & clawed feet
            f'<path d="M292,336 L306,406 L342,406 L332,326 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M182,330 L170,406 L208,406 L216,334 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M226,338 L224,406 L258,406 L260,338 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Compact armored dino torso + cream belly + back scale plates
            f'<path d="M168,286 C188,248 286,246 332,286 C348,322 332,358 284,364 C228,368 176,356 168,318 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M188,334 Q252,364 316,338 C306,360 220,368 188,334 Z" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<polygon points="244,252 268,230 288,254" fill="{c3}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<polygon points="282,258 308,242 322,268" fill="{c3}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            cel_shadow("M328,292 C342,326 322,356 254,360 C298,350 318,328 320,296 Z", 0.18),
            # Bold rounded dragon head with snout
            f'<path d="M112,248 C108,184 156,144 212,150 C258,156 280,196 272,246 C264,284 218,298 168,292 C130,286 114,270 112,248 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M114,252 Q156,280 202,272 L192,292 Q146,294 114,268 Z" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            # ICONIC oversized golden heart-shaped armored scale mounted on forehead!
            f'<path d="M174,174 C150,144 164,104 198,118 C214,96 252,108 244,146 C238,176 206,204 190,214 C178,198 180,184 174,174 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M188,136 C198,128 214,132 218,146" fill="none" stroke="#ffffff" stroke-width="5" opacity="0.45" stroke-linecap="round"/>',
            cel_highlight(158, 186, 22, 10, -22, 0.28),
            # Fierce determined dragon eye + cute snout smile
            *fierce_eyes(156, 222, 226, w=28, h=18, iris=eye, sclera="#ffffff"),
            f'<path d="M126,258 Q154,268 178,256" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 783:  # Hakamo-o: bipedal martial-arts scale dragon + clanging golden arm-shield scales + swept scale crest
        s += [
            # Heavy curved armored tail with rattling golden scales
            f'<path d="M294,344 C368,354 420,308 416,244 C394,250 374,282 350,304 C332,316 312,316 294,312 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="404" cy="246" r="18" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="384" cy="278" r="15" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            # Swept armored feathered crest of golden & crimson scales behind head!
            f'<polygon points="222,126 168,86 196,154" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="256,118 256,64 282,126" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="286,130 342,92 316,158" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Powerful bipedal clawed legs
            f'<path d="M190,342 L166,412 L214,412 L228,350 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M322,342 L346,412 L298,412 L284,350 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="164,412 178,396 192,412 206,396 216,412" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            f'<polygon points="296,412 310,396 324,412 338,396 348,412" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            # Upright armored torso + crimson chest plate + golden collar scales
            f'<path d="M188,242 C196,210 316,210 324,242 C336,304 316,364 256,370 C196,364 176,304 188,242 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="214,262 256,248 298,262 288,336 256,354 224,336" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M210,248 Q256,274 302,248" fill="none" stroke="{c2}" stroke-width="11" stroke-linecap="round"/>',
            cel_shadow("M318,248 C332,306 310,358 256,366 C294,354 314,316 312,254 Z", 0.20),
            # Raised martial forearms with overlapping clanging golden scale shields!
            f'<path d="M188,256 L124,274 L138,326 L194,306 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="136" cy="288" r="22" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="154" cy="306" r="18" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            f'<path d="M324,256 L388,274 L374,326 L318,306 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="376" cy="288" r="22" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="358" cy="306" r="18" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            # Armored fierce dragon head + red snout + forehead diamond scale
            f'<path d="M194,174 C196,126 230,114 256,114 C282,114 316,126 318,174 C316,216 286,236 256,236 C226,236 196,216 194,174 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="222,196 256,184 290,196 278,232 256,240 234,232" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="256,118 274,146 256,174 238,146" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            cel_highlight(224, 140, 20, 9, -20, 0.30),
            *fierce_eyes(226, 286, 178, w=30, h=17, iris="#dc2626", sclera="#fef08a"),
        ]
        return s

    if dex == 784:  # Kommo-o: majestic warlord scale dragon + huge cascading golden disc headdress + rattling cymbal tail
        s += [
            # Massive tail tipped with clanging golden disc cymbals!
            f'<path d="M306,348 C382,356 432,302 426,226 C400,234 380,276 356,302 C338,314 318,316 302,312 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<circle cx="418" cy="222" r="26" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="418" cy="222" r="12" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="394" cy="264" r="20" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            # ICONIC cascading golden/magenta ceremonial disc headdress mantle behind head & shoulders!
            f'<path d="M134,218 C126,128 184,74 256,74 C328,74 386,128 378,218 L342,256 L170,256 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="158" cy="186" r="26" fill="{c2}" stroke="{S}" stroke-width="6.5"/>',
            f'<circle cx="158" cy="186" r="12" fill="{c3}"/>',
            f'<circle cx="354" cy="186" r="26" fill="{c2}" stroke="{S}" stroke-width="6.5"/>',
            f'<circle cx="354" cy="186" r="12" fill="{c3}"/>',
            f'<circle cx="192" cy="118" r="24" fill="{c2}" stroke="{S}" stroke-width="6.5"/>',
            f'<circle cx="320" cy="118" r="24" fill="{c2}" stroke="{S}" stroke-width="6.5"/>',
            f'<circle cx="256" cy="96" r="26" fill="{c2}" stroke="{S}" stroke-width="6.5"/>',
            f'<circle cx="256" cy="96" r="12" fill="{c3}"/>',
            # Powerful clawed warlord legs
            f'<path d="M188,342 L162,414 L214,414 L228,350 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M324,342 L350,414 L298,414 L284,350 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Heavy armored torso + layered golden & crimson chest armor
            f'<path d="M180,238 C192,208 320,208 332,238 C346,306 322,368 256,374 C190,368 166,306 180,238 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="204,248 256,234 308,248 294,342 256,360 218,342" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="222,268 256,258 290,268 278,324 256,338 234,324" fill="{c3}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            cel_shadow("M324,244 C340,304 316,360 256,370 C296,356 320,316 318,252 Z", 0.20),
            # Spiked golden armored gauntlets raised in warrior stance!
            f'<path d="M182,250 L114,272 L130,332 L188,308 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="104,274 134,254 152,296 124,328 96,304" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M330,250 L398,272 L382,332 L324,308 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="408,274 378,254 360,296 388,328 416,304" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Fierce armored dragon head + red beak snout + golden forehead crest
            f'<path d="M196,174 C198,132 230,118 256,118 C282,118 314,132 316,174 C314,214 286,232 256,232 C226,232 198,214 196,174 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="256,118 276,148 256,176 236,148" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            cel_highlight(224, 140, 20, 9, -20, 0.30),
            *fierce_eyes(226, 286, 178, w=32, h=18, iris=eye, sclera=eye),
            f'<path d="M226,208 L256,222 L286,208" fill="none" stroke="{c3}" stroke-width="6" stroke-linecap="round"/>',
        ]
        return s

    if dex == 785:  # Tapu Koko: ICONIC electric totem deity + wild white mohawk + twin hinged rooster-shell arm shields!
        s += [
            # Tapered floating electric lightning-spine lower tail
            f'<polygon points="222,324 290,324 274,386 256,422 238,386" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="236,336 276,336 256,396" fill="{c1}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            # Wild jagged snow-white hair mohawk blazing above head!
            f'<polygon points="204,166 156,104 206,120 218,62 256,104 294,62 306,120 356,104 308,166" fill="#f8fafc" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Sleek dark inner guardian torso
            f'<path d="M208,236 L304,236 L292,332 L256,350 L220,332 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="228,266 256,252 284,266 256,312" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            # Iconic left & right HUGE hinged rooster-beak totem shell shields!
            f'<path d="M206,226 C152,196 92,226 84,284 C78,334 128,368 188,354 L206,304 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="104,260 156,246 144,288 176,302 122,328" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<path d="M114,228 L82,202 L128,214 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M306,226 C360,196 420,226 428,284 C434,334 384,368 324,354 L306,304 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="408,260 356,246 368,288 336,302 390,328" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<path d="M398,228 L430,202 L384,214 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Dark masked guardian head + orange/yellow tribal brow visor
            f'<path d="M198,176 C200,134 230,122 256,122 C282,122 312,134 314,176 C312,216 286,240 256,244 C226,240 200,216 198,176 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="198,162 256,136 314,162 296,178 256,158 216,178" fill="{c1}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="212,214 256,234 300,214 256,244" fill="{c2}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            cel_highlight(136, 250, 24, 10, -24, 0.30),
            cel_shadow("M416,264 C428,318 394,358 326,354 C368,342 400,312 408,268 Z", 0.20),
            # Piercing glowing sky-blue triangular totem eyes!
            *fierce_eyes(228, 284, 192, w=32, h=18, iris=eye, sclera=eye),
        ]
        return s

    if dex == 786:  # Tapu Lele: ICONIC psychic butterfly-totem deity + nautilus spiral shell skirt + fairy scale sparkles
        s += [
            # Floating glowing psychic fairy-scale sparkles orbiting around her
            f'<polygon points="104,174 114,192 132,198 114,204 104,222 94,204 76,198 94,192" fill="{c1}" stroke="{S}" stroke-width="4"/>',
            f'<polygon points="408,168 416,184 432,190 416,196 408,212 400,196 384,190 400,184" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="118" cy="340" r="10" fill="{c1}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="394" cy="336" r="10" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            # Twin curling pink/black butterfly-shell wing curls flaring behind head!
            f'<path d="M214,154 C166,112 114,126 118,176 C122,208 164,216 184,190 C168,184 156,172 166,158 C178,144 198,154 208,168 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M298,154 C346,112 398,126 394,176 C390,208 348,216 328,190 C344,184 356,172 346,158 C334,144 314,154 304,168 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Iconic curved spiral pink-and-black nautilus/butterfly shell gown!
            f'<path d="M174,274 C146,324 166,396 238,412 C314,424 374,376 364,306 C356,262 326,246 296,246 L216,246 C194,246 182,258 174,274 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M188,314 C194,364 242,394 294,386 C334,378 348,342 332,310 C316,286 278,292 272,320 C268,340 290,350 302,336" fill="none" stroke="{c3}" stroke-width="11" stroke-linecap="round"/>',
            f'<path d="M188,314 C194,364 242,394 294,386 C334,378 348,342 332,310" fill="none" stroke="{S}" stroke-width="4" stroke-linecap="round"/>',
            cel_shadow("M356,282 C368,342 334,404 252,412 C312,398 348,354 348,290 Z", 0.20),
            # Delicate black inner fairy torso & dainty outstretched arms
            f'<path d="M214,218 L298,218 L290,282 L222,282 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M216,232 C176,226 144,242 128,266 C148,274 176,268 214,258 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M296,232 C336,226 368,242 384,266 C364,274 336,268 298,258 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Cute dark fairy head topped with bright pink hair-shell bonnet!
            f'<circle cx="256" cy="176" r="54" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M196,174 C196,118 228,96 256,96 C284,96 316,118 316,174 C296,154 274,146 256,146 C238,146 216,154 196,174 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="126" r="14" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            cel_highlight(232, 118, 18, 8, -22, 0.34),
            # Sparkling expressive bright sky-blue fairy eyes & sweet smile!
            *cute_eyes(232, 280, 182, r=14, iris=eye, sclera="#ffffff"),
            f'<path d="M244,206 Q256,216 268,206" fill="none" stroke="{c3}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 787:  # Tapu Bulu: ICONIC crimson bull-totem deity + golden horns & nose ring + chiming bell tail!
        s += [
            # Tapered floating lower body ending in a golden chiming cowbell!
            f'<polygon points="222,318 290,318 272,374 240,374" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M236,374 L276,374 L288,414 L224,414 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="416" r="11" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            # Huge curved gleaming golden bull horns crowning head!
            f'<path d="M206,136 C150,124 114,88 128,54 C146,84 184,96 226,108 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M306,136 C362,124 398,88 384,54 C366,84 328,96 286,108 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Broad armored bull-guardian torso
            f'<path d="M196,214 L316,214 L302,326 L256,346 L210,326 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="222,248 256,232 290,248 256,306" fill="{c1}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Colossal twin crimson/black bull-hoof totem shoulder shields!
            f'<path d="M196,204 C132,190 86,232 90,296 C94,352 146,376 196,356 L204,284 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="108,266 158,248 168,318 118,328" fill="{eye}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<line x1="112" y1="294" x2="168" y2="286" stroke="{c2}" stroke-width="9" stroke-linecap="round"/>',
            f'<path d="M316,204 C380,190 426,232 422,296 C418,352 366,376 316,356 L308,284 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="404,266 354,248 344,318 394,328" fill="{eye}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<line x1="400" y1="294" x2="344" y2="286" stroke="{c2}" stroke-width="9" stroke-linecap="round"/>',
            # Fierce armored bull totem head + tribal crown + iconic golden nose ring!
            f'<path d="M190,174 C194,122 226,104 256,104 C286,104 318,122 322,174 C318,220 288,242 256,246 C224,242 194,220 190,174 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="196,154 256,120 316,154 294,174 256,152 218,174" fill="{c1}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="238" r="19" fill="none" stroke="{S}" stroke-width="13"/>',
            f'<circle cx="256" cy="238" r="19" fill="none" stroke="{c2}" stroke-width="6"/>',
            cel_highlight(138, 232, 22, 10, -24, 0.28),
            cel_shadow("M412,258 C422,318 384,364 318,356 C362,344 396,312 404,262 Z", 0.22),
            # Intense glowing pale-white/gold bull eyes
            *fierce_eyes(226, 286, 188, w=32, h=18, iris=c2, sclera=eye),
        ]
        return s

    if dex == 788:  # Tapu Fini: ICONIC ocean swordfish-totem deity + sweeping purple clam gown + aqua fin hair!
        s += [
            # Glowing mist rings behind ocean guardian
            f'<ellipse cx="256" cy="264" rx="154" ry="44" fill="none" stroke="{c2}" stroke-width="8" opacity="0.45" transform="rotate(-14 256 264)"/>',
            # Regal long spear-like swordfish dorsal crest rising high behind head!
            f'<path d="M236,140 L256,48 L276,140 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M256,64 L256,132" stroke="{c2}" stroke-width="6" stroke-linecap="round"/>',
            # Sweeping aqua-blue hair-fin curls framing face
            f'<path d="M206,156 C158,154 134,194 150,234 C166,222 184,218 202,226 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M306,156 C354,154 378,194 362,234 C346,222 328,218 310,226 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Iconic sleek twin clam / swordfish shell mermaid gown!
            f'<path d="M168,256 C126,274 114,344 158,384 C194,412 232,418 256,420 C280,418 318,412 354,384 C398,344 386,274 344,256 L296,266 L256,282 L216,266 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Graceful aqua dorsal fin-wings curving out from shell sides
            f'<path d="M138,298 C94,274 78,314 104,352 C122,366 144,362 154,346 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M374,298 C418,274 434,314 408,352 C390,366 368,362 358,346 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Tribal shell markings on clam gown
            f'<path d="M174,312 Q256,356 338,312 M186,356 Q256,396 326,356" fill="none" stroke="{eye}" stroke-width="7" stroke-linecap="round"/>',
            cel_shadow("M372,276 C392,334 360,398 256,418 C320,404 362,360 364,284 Z", 0.22),
            # Sleek dark inner mermaid torso & graceful outstretched fin-arms
            f'<path d="M214,224 L298,224 L288,292 L256,304 L224,292 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M216,238 C178,236 148,252 134,276 C158,280 184,272 214,262 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M296,238 C334,236 364,252 378,276 C354,280 328,272 298,262 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Serene dark head + purple crown-brow visor
            f'<circle cx="256" cy="180" r="52" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M202,168 C206,126 232,116 256,116 C280,116 306,126 310,168 C286,154 270,150 256,162 C242,150 226,154 202,168 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            cel_highlight(196, 306, 26, 11, -24, 0.28),
            # Serene radiant ocean eyes
            *cute_eyes(232, 280, 186, r=13, iris=c2, sclera="#ffffff"),
        ]
        return s

    if dex == 789:  # Cosmog: adorable swirling cosmic nebula cloud baby + twin cloud ear-puffs + golden cheek rings
        s += [
            # Swirling cosmic nebula outer gas halo & trailing star wisps
            f'<path d="M138,248 C96,214 102,148 154,132 C178,124 202,142 214,162 C232,126 280,126 298,162 C310,142 334,124 358,132 C410,148 416,214 374,248 '
            f'C408,290 388,358 332,366 C308,398 204,398 180,366 C124,358 104,290 138,248 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Vibrant violet/pink inner nebula puffs & twin iconic floating ear-clouds!
            f'<path d="M114,198 C86,164 108,118 152,126 C178,130 188,164 176,192 C158,216 126,216 114,198 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M398,198 C426,164 404,118 360,126 C334,130 324,164 336,192 C354,216 386,216 398,198 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M162,332 C146,374 198,402 232,374 C256,400 286,396 300,372 C338,396 380,362 356,326 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Golden collar/cheek geometric cosmic rings framing face!
            f'<ellipse cx="182" cy="256" rx="22" ry="30" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="330" cy="256" rx="22" ry="30" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            # Deep starry night-sky oval face center
            f'<ellipse cx="256" cy="256" rx="74" ry="62" fill="#0f172a" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="256" rx="64" ry="52" fill="#1e1b4b"/>',
            # Twinkling cosmic stars inside nebula & face
            f'<circle cx="144" cy="164" r="6" fill="{c3}"/>',
            f'<circle cx="368" cy="166" r="6" fill="{c3}"/>',
            f'<circle cx="256" cy="218" r="4.5" fill="#fef08a"/>',
            f'<circle cx="216" cy="290" r="3.5" fill="{eye}"/>',
            f'<circle cx="296" cy="288" r="3.5" fill="{eye}"/>',
            cel_highlight(218, 174, 24, 10, -18, 0.28),
            cel_shadow("M368,256 C394,306 368,364 256,386 C318,372 362,332 362,262 Z", 0.18),
            # Sparkling cheerful cyan/gold baby-nebula eyes & happy smile!
            *cute_eyes(228, 284, 250, r=14, iris=eye, sclera=eye),
            f'<path d="M242,276 Q256,288 270,276" fill="none" stroke="{c3}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 790:  # Cosmoem: mystical floating golden 8-point celestial star-cocoon + deep starry cosmic core
        s += [
            # Outer radiant cosmic aura ring
            f'<circle cx="256" cy="256" r="146" fill="none" stroke="{c3}" stroke-width="7" opacity="0.45" stroke-dasharray="18 12"/>',
            # 4 diagonal golden star-rays behind main frame
            f'<polygon points="154,154 204,174 174,204" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="358,154 338,204 308,174" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="154,358 174,308 204,338" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="358,358 308,338 338,308" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Iconic 4 cardinal compass-diamond golden star-cocoon extensions!
            f'<polygon points="256,74 294,148 256,174 218,148" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="256,438 294,364 256,338 218,364" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="74,256 148,218 174,256 148,294" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="438,256 364,218 338,256 364,294" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Glowing violet/pink crystal diamond inlays on cardinal points
            f'<polygon points="256,100 272,142 256,158 240,142" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<polygon points="256,412 272,370 256,354 240,370" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<polygon points="100,256 142,240 158,256 142,272" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<polygon points="412,256 370,240 354,256 370,272" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            # Heavy gleaming golden central celestial ring encasing cosmic core
            f'<circle cx="256" cy="256" r="102" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            cel_highlight(212, 198, 28, 12, -32, 0.34),
            cel_shadow("M346,214 C362,274 328,342 256,356 C306,342 342,296 340,224 Z", 0.22),
            # Deep cosmic starry core sphere
            f'<circle cx="256" cy="256" r="72" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="256" r="56" fill="#0f172a"/>',
            # Subtle constellation cross & twinkling stars inside core
            f'<path d="M214,256 L298,256 M256,214 L256,298" stroke="{c3}" stroke-width="3.5" opacity="0.5"/>',
            f'<circle cx="256" cy="222" r="4" fill="#fef08a"/>',
            f'<circle cx="256" cy="290" r="4" fill="#fef08a"/>',
            # Twin glowing cyan diamond cosmic eyes!
            f'<polygon points="228,242 242,256 228,270 214,256" fill="{eye}" stroke="{S}" stroke-width="3.5"/>',
            f'<polygon points="284,242 298,256 284,270 270,256" fill="{eye}" stroke="{S}" stroke-width="3.5"/>',
            f'<circle cx="226" cy="253" r="3" fill="#ffffff"/>',
            f'<circle cx="282" cy="253" r="3" fill="#ffffff"/>',
        ]
        return s

    if dex == 791:  # Solgaleo: ICONIC Radiant Sun Lion Legendary + blazing solar-ray mane + starry cosmic forehead visor!
        s += [
            # Long lion tail arcing high on right with blazing black-rimmed sun-tuft!
            f'<path d="M332,334 C394,320 426,264 412,204" fill="none" stroke="{S}" stroke-width="18" stroke-linecap="round"/>',
            f'<path d="M332,334 C394,320 426,264 412,204" fill="none" stroke="{c1}" stroke-width="8" stroke-linecap="round"/>',
            f'<polygon points="412,174 434,202 416,226 390,206" fill="#1e293b" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<circle cx="412" cy="202" r="8" fill="{c2}"/>',
            # Muscular royal lion torso & armored hind legs
            f'<path d="M188,284 C202,254 310,254 338,292 C356,334 342,368 296,374 C242,378 194,368 184,334 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M300,326 L318,414 L356,414 L344,316 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Powerful front armored lion forelegs with golden-orange solar bands!
            f'<path d="M174,312 L152,414 L196,414 L216,324 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M236,318 L244,414 L288,414 L284,320 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<rect x="156" y="366" width="42" height="16" rx="5" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<rect x="242" y="366" width="44" height="16" rx="5" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            # ENORMOUS ICONIC BLAZING SUN-BURST MANE of layered golden & orange solar spikes!
            f'<polygon points="256,56 286,126 352,82 338,154 416,150 364,208 424,250 356,276 388,332 318,314 294,358 256,320 218,358 194,314 124,332 156,276 88,250 148,208 96,150 174,154 160,82 226,126" '
            f'fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Inner fiery-orange sun-ray accent tips on mane
            f'<polygon points="256,78 278,136 334,104 322,166 388,166 342,214 388,248 332,266 256,304 180,266 124,248 170,214 124,166 190,166 178,104 234,136" '
            f'fill="{c3}" opacity="0.88" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            # Regal white/crimson sculpted lion head & jaw
            f'<path d="M180,206 C182,148 218,124 256,124 C294,124 330,148 332,206 C328,258 296,284 256,288 C216,284 184,258 180,206 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # ICONIC starry midnight-blue cosmic forehead visor!
            f'<path d="M192,194 C198,144 226,130 256,130 C286,130 314,144 320,194 C296,204 274,196 256,208 C238,196 216,204 192,194 Z" fill="#1e1b4b" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Glowing golden solar-crest cross & stars inside forehead visor
            f'<polygon points="256,142 266,164 288,170 266,176 256,198 246,176 224,170 246,164" fill="{c2}"/>',
            f'<circle cx="216" cy="162" r="4" fill="{eye}"/>',
            f'<circle cx="296" cy="162" r="4" fill="{eye}"/>',
            cel_highlight(224, 144, 22, 9, -20, 0.28),
            cel_shadow("M324,206 C326,252 296,282 256,286 C288,274 312,248 316,208 Z", 0.18),
            # Fierce radiant cyan-blue sun-lion eyes & royal roaring muzzle
            *fierce_eyes(222, 290, 212, w=34, h=18, iris=eye, sclera=eye),
            f'<polygon points="244,234 268,234 256,248" fill="{c3}" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            f'<path d="M220,256 Q256,274 292,256" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
        ]
        return s

    if dex == 792:  # Lunala: ICONIC Full-Moon Starry Bat Legendary + sweeping crescent wings + golden moon ribs!
        s += [
            # ENORMOUS sweeping midnight-indigo/crimson starry crescent bat wings!
            f'<path d="M256,226 C214,132 132,96 72,148 C48,228 84,332 170,384 C196,356 216,336 244,328 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M256,226 C298,132 380,96 440,148 C464,228 428,332 342,384 C316,356 296,336 268,328 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Inner glowing starry nebula wing panels
            f'<path d="M226,232 C192,162 136,136 96,174 C82,238 110,312 174,352 C196,332 214,316 232,306 Z" fill="{c3}" opacity="0.82" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<path d="M286,232 C320,162 376,136 416,174 C430,238 402,312 338,352 C316,332 298,316 280,306 Z" fill="{c3}" opacity="0.82" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            # ICONIC gleaming golden crescent-moon wing ribs & wing claws!
            f'<path d="M232,202 C188,124 124,104 74,148 C108,140 160,158 214,220 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M280,202 C324,124 388,104 438,148 C404,140 352,158 298,220 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M74,148 C56,228 92,334 170,384 C140,342 94,254 96,168 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M438,148 C456,228 420,334 342,384 C372,342 418,254 416,168 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Glowing starfield constellations twinkling across the wings!
            f'<circle cx="138" cy="214" r="6" fill="{eye}"/>',
            f'<circle cx="118" cy="264" r="4.5" fill="#fef08a"/>',
            f'<circle cx="164" cy="292" r="5" fill="{eye}"/>',
            f'<circle cx="374" cy="214" r="6" fill="{eye}"/>',
            f'<circle cx="394" cy="264" r="4.5" fill="#fef08a"/>',
            f'<circle cx="348" cy="292" r="5" fill="{eye}"/>',
            # Twin forked crescent tail streamers hanging below
            f'<path d="M236,324 L214,418 L248,386 L256,412 L264,386 L298,418 L276,324 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Sleek slender royal lunar torso + golden rib-cage rings
            f'<path d="M222,228 L290,228 L276,342 L256,360 L236,342 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M228,258 Q256,274 284,258 M232,292 Q256,308 280,292" fill="none" stroke="{c2}" stroke-width="7" stroke-linecap="round"/>',
            # Golden crescent moon crown & bat-ears atop head!
            f'<path d="M206,158 C184,110 202,74 232,96 C244,114 246,136 256,144 C266,136 268,114 280,96 C310,74 328,110 306,158 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Sculpted bat-head with deep starry cosmic forehead visor!
            f'<path d="M204,190 C206,144 232,128 256,128 C280,128 306,144 308,190 C304,228 282,244 256,248 C230,244 208,228 204,190 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="178" rx="40" ry="34" fill="#0f172a" stroke="{S}" stroke-width="5"/>',
            f'<polygon points="256,146 262,160 276,164 262,168 256,182 250,168 236,164 250,160" fill="{c2}"/>',
            cel_highlight(156, 174, 24, 9, -28, 0.24),
            cel_shadow("M420,180 C446,244 416,334 344,380 C384,334 416,258 412,188 Z", 0.20),
            # Radiant glowing cyan cosmic eyes!
            *fierce_eyes(232, 280, 198, w=28, h=15, iris=eye, sclera=eye),
        ]
        return s

    if dex == 793:  # Nihilego: ICONIC translucent glass jellyfish Ultra Beast + sun-hat star bell + flowing tentacles!
        s += [
            # Flowing delicate translucent glass tentacle dress cascading downward!
            f'<path d="M174,238 C142,292 128,358 148,408 C166,386 178,356 188,332 C188,370 198,402 222,422 C236,396 244,368 256,348 '
            f'C268,368 276,396 290,422 C314,402 324,370 324,332 C334,356 346,386 364,408 C384,358 370,292 338,238 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Luminous icy-cyan / golden glowing inner tentacle folds
            f'<path d="M196,246 C188,308 196,368 220,414 M256,248 L256,348 M316,246 C324,308 316,368 292,414" fill="none" stroke="{c2}" stroke-width="8" stroke-linecap="round"/>',
            # Sweeping translucent side-arm jellyfish ribbons
            f'<path d="M176,248 C126,252 92,288 88,334 C112,324 140,304 166,282 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M336,248 C386,252 420,288 424,334 C400,324 372,304 346,282 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Inner translucent shadowed bell-collar beneath brim
            f'<ellipse cx="256" cy="236" rx="116" ry="30" fill="{eye}" opacity="0.45" stroke="{S}" stroke-width="6"/>',
            # ICONIC wide wavy crystalline sun-hat jellyfish bell dome!
            f'<path d="M98,224 C104,186 146,174 168,148 C192,102 224,88 256,88 C288,88 320,102 344,148 C366,174 408,186 414,224 '
            f'C386,252 330,248 256,248 C182,248 126,252 98,224 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Glowing translucent cyan/gold wavy bell-brim rim!
            f'<path d="M104,224 Q146,242 184,228 Q220,246 256,232 Q292,246 328,228 Q366,242 408,224" fill="none" stroke="{c3}" stroke-width="11" stroke-linecap="round"/>',
            # Five radiant glowing crystalline star-spots ringing Nihilego's bell!
            f'<polygon points="256,118 266,138 286,144 266,150 256,170 246,150 226,144 246,138" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="186" cy="176" r="14" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="326" cy="176" r="14" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="144" cy="206" r="9" fill="{c2}" stroke="{S}" stroke-width="3.5"/>',
            f'<circle cx="368" cy="206" r="9" fill="{c2}" stroke="{S}" stroke-width="3.5"/>',
            cel_highlight(214, 130, 32, 13, -24, 0.42),
            cel_shadow("M346,152 C372,184 404,202 408,224 C378,242 322,244 264,244 C328,234 368,214 342,158 Z", 0.16),
            # Floating ethereal glass-bubble sparkles
            f'<circle cx="114" cy="134" r="9" fill="{c2}" opacity="0.7" stroke="{S}" stroke-width="3"/>',
            f'<circle cx="398" cy="128" r="11" fill="{c3}" opacity="0.7" stroke="{S}" stroke-width="3"/>',
        ]
        return s

    if dex == 794:  # Buzzwole: ICONIC hyper-muscular flexing mosquito Ultra Beast + bulging fluid sacs + needle proboscis!
        s += [
            # Buzzing translucent striped mosquito wings fanned behind massive shoulders!
            f'<path d="M214,194 C156,112 96,92 78,136 C74,174 128,214 198,224 Z" fill="{eye}" opacity="0.82" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M298,194 C356,112 416,92 434,136 C438,174 384,214 314,224 Z" fill="{eye}" opacity="0.82" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M112,136 L192,202 M400,136 L320,202" stroke="{S}" stroke-width="4" opacity="0.45"/>',
            # Massive bulging muscular legs planted wide
            f'<path d="M204,312 C164,328 148,374 166,414 L214,414 C224,380 232,348 238,322 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M308,312 C348,328 364,374 346,414 L298,414 C288,380 280,348 274,322 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="188" cy="366" rx="18" ry="28" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="324" cy="366" rx="18" ry="28" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            # Hulking black-striped torso + giant bulging fluid-filled pectoral sacs!
            f'<path d="M192,196 L320,196 L296,330 L256,348 L216,330 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="222" cy="236" rx="32" ry="30" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="290" cy="236" rx="32" ry="30" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<path d="M214,284 Q256,296 298,284 M222,312 Q256,322 290,312" fill="none" stroke="{c3}" stroke-width="9" stroke-linecap="round"/>',
            # HILARIOUSLY HUGE FLEXING BICEP ARMS raised in double-bicep bodybuilding pose!
            f'<path d="M192,208 C144,186 106,216 112,262 C116,288 156,296 186,266 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="144" cy="236" rx="28" ry="24" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            f'<path d="M118,244 C92,206 94,158 134,148 C156,154 162,188 144,214 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="132" cy="166" r="18" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<path d="M320,208 C368,186 406,216 400,262 C396,288 356,296 326,266 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="368" cy="236" rx="28" ry="24" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            f'<path d="M394,244 C420,206 418,158 378,148 C356,154 350,188 368,214 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="380" cy="166" r="18" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            cel_highlight(214, 224, 14, 8, -22, 0.36),
            cel_highlight(136, 226, 14, 8, -22, 0.36),
            cel_shadow("M312,204 L292,326 L256,344 C284,322 302,272 306,204 Z", 0.22),
            # Tiny armored mosquito head + angled antennae + long gleaming steel proboscis!
            f'<path d="M236,136 L210,88 M276,136 L302,88" fill="none" stroke="{S}" stroke-width="11" stroke-linecap="round"/>',
            f'<circle cx="256" cy="158" r="34" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="234" cy="158" r="14" fill="{c1}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="278" cy="158" r="14" fill="{c1}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="230" cy="154" r="4" fill="#ffffff"/>',
            f'<circle cx="274" cy="154" r="4" fill="#ffffff"/>',
            f'<polygon points="244,176 268,176 256,262" fill="{eye}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 795:  # Pheromosa: ICONIC ethereal supermodel cockroach Ultra Beast + flowing translucent bridal-veil wings!
        s += [
            # Long cascading translucent white bridal-veil wings flowing gracefully down both sides!
            f'<path d="M236,144 C156,162 110,248 118,366 C144,394 186,396 218,368 C222,292 232,216 244,158 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M276,144 C356,162 402,248 394,366 C368,394 326,396 294,368 C290,292 280,216 268,158 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M144,232 C136,288 144,344 166,374 M368,232 C376,288 368,344 346,374" fill="none" stroke="{c3}" stroke-width="5" opacity="0.65" stroke-linecap="round"/>',
            # Ultra-slender aristocratic legs (pale cream normal / ICONIC jet-black shiny!)
            f'<path d="M236,290 L214,422 L236,422 L254,300 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M276,290 L298,422 L276,422 L258,300 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Golden knee/thigh fashion accents
            f'<ellipse cx="228" cy="356" rx="11" ry="7" fill="{c3}" stroke="{S}" stroke-width="3.5"/>',
            f'<ellipse cx="284" cy="356" rx="11" ry="7" fill="{c3}" stroke="{S}" stroke-width="3.5"/>',
            # Hourglass slender sculpted bodice & translucent pleated hip skirt
            f'<path d="M234,196 L278,196 L268,254 L298,302 L256,316 L214,302 L244,254 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="222,294 256,282 290,294 256,314" fill="{c3}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            # Delicate slender posed arms held out gracefully
            f'<path d="M236,204 C194,218 164,254 148,292" fill="none" stroke="{S}" stroke-width="16" stroke-linecap="round"/>',
            f'<path d="M236,204 C194,218 164,254 148,292" fill="none" stroke="{c1}" stroke-width="7" stroke-linecap="round"/>',
            f'<path d="M276,204 C318,218 348,254 364,292" fill="none" stroke="{S}" stroke-width="16" stroke-linecap="round"/>',
            f'<path d="M276,204 C318,218 348,254 364,292" fill="none" stroke="{c1}" stroke-width="7" stroke-linecap="round"/>',
            # Long sweeping ribbon-like golden-tipped antennae curving high!
            f'<path d="M242,118 C206,66 140,68 106,112 M270,118 C306,66 372,68 406,112" fill="none" stroke="{S}" stroke-width="12" stroke-linecap="round"/>',
            f'<path d="M242,118 C206,66 140,68 106,112 M270,118 C306,66 372,68 406,112" fill="none" stroke="{c3}" stroke-width="5" stroke-linecap="round"/>',
            # Delicate white diamond-shaped head with sweeping hair-veil crown
            f'<path d="M214,152 C216,112 238,98 256,98 C274,98 296,112 298,152 L256,192 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="234,116 256,96 278,116 256,128" fill="{c3}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            cel_highlight(172, 212, 22, 10, -28, 0.36),
            cel_shadow("M376,214 C394,284 388,354 334,386 C362,348 378,284 370,220 Z", 0.16),
            # Sharp cool icy-blue fashion eyes
            *fierce_eyes(236, 276, 152, w=24, h=13, iris=eye, sclera=eye),
        ]
        return s

    if dex == 796:  # Xurkitree: ICONIC living bundled power-cable Ultra Beast + blinding starburst head + sparking plug hands!
        s += [
            # Crackling cyan-gold high-voltage arcs behind limbs!
            f'<polyline points="94,168 122,196 104,218 134,244" fill="none" stroke="{c3}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<polyline points="418,168 390,196 408,218 378,244" fill="none" stroke="{c3}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>',
            # Frayed power-cord tail arching behind right leg
            f'<path d="M276,304 C338,314 388,286 402,334" fill="none" stroke="{S}" stroke-width="20" stroke-linecap="round"/>',
            f'<path d="M276,304 C338,314 388,286 402,334" fill="none" stroke="{c1}" stroke-width="10" stroke-linecap="round"/>',
            f'<polygon points="396,330 426,320 412,346 432,362 396,356" fill="{eye}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            # Bundled electrical-cable tripod legs with bright zip-tie cuffs!
            f'<path d="M234,296 C198,328 178,368 164,414 M246,300 C222,336 204,376 196,414" fill="none" stroke="{S}" stroke-width="20" stroke-linecap="round"/>',
            f'<path d="M234,296 C198,328 178,368 164,414 M246,300 C222,336 204,376 196,414" fill="none" stroke="{c1}" stroke-width="9" stroke-linecap="round"/>',
            f'<path d="M278,296 C314,328 334,368 348,414 M266,300 C290,336 308,376 316,414" fill="none" stroke="{S}" stroke-width="20" stroke-linecap="round"/>',
            f'<path d="M278,296 C314,328 334,368 348,414 M266,300 C290,336 308,376 316,414" fill="none" stroke="{c1}" stroke-width="9" stroke-linecap="round"/>',
            # Dynamic dancing bundled cable torso cinched tightly with white/gold zip-ties!
            f'<path d="M230,192 C222,238 222,276 232,308 L280,308 C290,276 290,238 282,192 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<rect x="218" y="218" width="76" height="16" rx="7" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<rect x="220" y="256" width="72" height="16" rx="7" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<rect x="224" y="292" width="64" height="15" rx="7" fill="{eye}" stroke="{S}" stroke-width="5"/>',
            # Wild dancing cable arms with 3-pronged copper plug hands!
            f'<path d="M230,206 C174,196 138,224 114,274" fill="none" stroke="{S}" stroke-width="24" stroke-linecap="round"/>',
            f'<path d="M230,206 C174,196 138,224 114,274" fill="none" stroke="{c1}" stroke-width="12" stroke-linecap="round"/>',
            f'<rect x="148" y="202" width="16" height="34" rx="6" fill="{c2}" stroke="{S}" stroke-width="4.5" transform="rotate(-24 156 219)"/>',
            f'<polygon points="108,266 78,284 96,296 86,320 116,302 128,318 128,284" fill="{eye}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<path d="M282,206 C338,196 374,224 398,274" fill="none" stroke="{S}" stroke-width="24" stroke-linecap="round"/>',
            f'<path d="M282,206 C338,196 374,224 398,274" fill="none" stroke="{c1}" stroke-width="12" stroke-linecap="round"/>',
            f'<rect x="348" y="202" width="16" height="34" rx="6" fill="{c2}" stroke="{S}" stroke-width="4.5" transform="rotate(24 356 219)"/>',
            f'<polygon points="404,266 434,284 416,296 426,320 396,302 384,318 384,284" fill="{eye}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            # ICONIC blinding-white spiky 12-point starburst Christmas-light head!
            f'<polygon points="256,56 274,114 316,74 300,128 354,114 316,154 362,172 308,180 326,216 280,192 256,220 232,192 186,216 204,180 150,172 196,154 158,114 212,128 196,74 238,114" '
            f'fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="154" r="32" fill="{c3}" opacity="0.45"/>',
            cel_highlight(242, 134, 18, 9, -20, 0.55),
            cel_shadow("M276,204 L284,304 L256,304 C268,282 276,246 274,204 Z", 0.22),
        ]
        return s

    if dex == 797:  # Celesteela: ICONIC towering bamboo rocket-princess Ultra Beast + twin detached rocket-cannon arms!
        s += [
            # Fiery booster exhaust glow beneath twin detached rocket arms & skirt base!
            f'<polygon points="104,368 128,424 152,368" fill="{eye}" opacity="0.85" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            f'<polygon points="360,368 384,424 408,368" fill="{eye}" opacity="0.85" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            # Twin COLOSSAL detached bamboo-cannon rocket-arm thrusters floating beside her!
            f'<path d="M98,214 C98,170 158,170 158,214 L166,372 L90,372 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M96,246 L160,246 M94,294 L162,294 M92,340 L164,340" stroke="{S}" stroke-width="6"/>',
            f'<rect x="92" y="346" width="72" height="24" rx="6" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            f'<path d="M354,214 C354,170 414,170 414,214 L422,372 L346,372 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M352,246 L416,246 M350,294 L418,294 M348,340 L420,340" stroke="{S}" stroke-width="6"/>',
            f'<rect x="348" y="346" width="72" height="24" rx="6" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            # Iconic tall bell-shaped bamboo kimono-rocket dress body!
            f'<path d="M226,184 L286,184 L334,404 C296,422 216,422 178,404 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Layered bamboo kimono-obi bands & geometric green/gold panels
            f'<path d="M214,242 Q256,262 298,242 M200,308 Q256,332 312,308 M186,372 Q256,396 326,372" fill="none" stroke="{c2}" stroke-width="11" stroke-linecap="round"/>',
            f'<path d="M214,242 Q256,262 298,242 M200,308 Q256,332 312,308 M186,372 Q256,396 326,372" fill="none" stroke="{S}" stroke-width="4" stroke-linecap="round"/>',
            f'<polygon points="232,196 256,246 280,196" fill="{c3}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            cel_highlight(224, 286, 18, 42, -10, 0.28),
            cel_shadow("M282,188 L330,400 C306,412 276,416 250,416 C288,402 308,354 278,188 Z", 0.20),
            # Long slender neck & regal princess head with sweeping wing-like hair crests!
            f'<rect x="242" y="138" width="28" height="52" rx="10" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<path d="M228,116 L162,76 L192,134 L232,138 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M284,116 L350,76 L320,134 L280,138 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M224,116 C226,80 242,68 256,68 C270,68 286,80 288,116 C286,144 272,156 256,156 C240,156 226,144 224,116 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Serene dark princess eyes & forehead gem
            f'<polygon points="256,80 264,94 256,106 248,94" fill="{c3}" stroke="{S}" stroke-width="3.5"/>',
            f'<path d="M234,122 L248,126 M278,122 L264,126" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 798:  # Kartana: ICONIC razor-sharp origami samurai Ultra Beast + 4-point star helm + katana-blade arms!
        s += [
            # Sweeping diagonal razor-cut gleam behind origami warrior!
            f'<polygon points="88,124 424,394 410,404 78,138" fill="{c3}" opacity="0.28"/>',
            # Pointed folded origami paper legs
            f'<polygon points="236,314 192,418 238,382 252,324" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="276,314 320,418 274,382 260,324" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Inner orange/gold folded kimono paper backing
            f'<polygon points="256,184 316,294 256,348 196,294" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Razor-sharp folded katana-blade paper arms extended out like samurai swords!
            f'<polygon points="216,226 68,186 124,254 214,264" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="216,226 98,200 132,232 214,244" fill="{c2}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<polygon points="296,226 444,186 388,254 298,264" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="296,226 414,200 380,232 298,244" fill="{c2}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            # Crisp white folded triangular origami kimono body + crease lines
            f'<polygon points="256,196 306,298 256,336 206,298" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M256,196 L256,336 M206,298 L306,298" stroke="{S}" stroke-width="4.5" opacity="0.45"/>',
            f'<polygon points="256,226 280,278 256,304 232,278" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            # ICONIC 4-pointed golden origami star-helmet head!
            f'<polygon points="256,64 282,134 352,158 282,182 256,226 230,182 160,158 230,134" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="256,88 272,140 324,158 272,176 256,210 240,176 188,158 240,140" fill="{c1}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<path d="M256,88 L256,210 M188,158 L324,158" stroke="{S}" stroke-width="4" opacity="0.4"/>',
            # Inner dark diamond face slit & origami eye crease
            f'<polygon points="256,138 274,158 256,178 238,158" fill="{eye}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            cel_highlight(234, 134, 16, 8, -32, 0.35),
            cel_shadow("M256,196 L304,296 L256,334 Z", 0.14),
        ]
        return s

    if dex == 799:  # Guzzlord: ICONIC abyssal glutton Ultra Beast + colossal golden-toothed belly maw + twin tongue pincers!
        s += [
            # Jagged golden/orange wing-crest spikes flaring from massive shoulders!
            f'<polygon points="154,196 80,126 114,204 72,226 138,256" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="358,196 432,126 398,204 440,226 374,256" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Heavy stumpy clawed monster legs
            f'<path d="M160,362 L144,416 L208,416 L216,374 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M352,362 L368,416 L304,416 L296,374 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Enormous hulking round abyssal glutton body!
            f'<path d="M108,292 C104,194 174,154 256,154 C338,154 408,194 404,292 C398,378 340,404 256,404 C172,404 114,378 108,292 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Bold golden/orange hazard stripe bands across flanks
            f'<path d="M116,250 L156,262 L148,294 L110,282 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M396,250 L356,262 L364,294 L402,282 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            cel_shadow("M388,236 C406,312 368,396 256,402 C328,392 374,344 382,244 Z", 0.24),
            # COLOSSAL GAPING BELLY MAW with jagged golden teeth & glowing cyan throat!
            f'<path d="M148,266 C158,216 354,216 364,266 C372,344 328,386 256,386 C184,386 140,344 148,266 Z" fill="#0f172a" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="306" rx="76" ry="50" fill="{c3}" opacity="0.55"/>',
            # Upper & lower jagged golden/orange interlocking maw fangs!
            f'<polygon points="154,264 178,302 204,256 232,300 256,254 280,300 308,256 334,302 358,264 342,232 170,232" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="162,346 188,314 218,360 256,320 294,360 324,314 350,346 322,380 190,380" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # ICONIC twin pincer-like tongue-arms reaching out of the maw!
            f'<path d="M226,314 L182,326 L160,306 M182,326 L168,348" fill="none" stroke="{S}" stroke-width="15" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M226,314 L182,326 L160,306 M182,326 L168,348" fill="none" stroke="{eye}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M286,314 L330,326 L352,306 M330,326 L344,348" fill="none" stroke="{S}" stroke-width="15" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M286,314 L330,326 L352,306 M330,326 L344,348" fill="none" stroke="{eye}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>',
            # Small fierce golden-crowned head perched atop the giant maw!
            f'<path d="M206,154 L194,104 L232,126 L256,88 L280,126 L318,104 L306,154 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="170" rx="54" ry="38" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            cel_highlight(232, 150, 20, 8, -18, 0.28),
            *fierce_eyes(230, 282, 168, w=28, h=15, iris=c3, sclera=c3),
        ]
        return s

    if dex == 800:  # Necrozma: ICONIC jagged obsidian prism dragon + rainbow mosaic prism eyes + huge floating claw hands!
        s += [
            # Glowing white prism-spine crystal tail & back blades!
            f'<polygon points="236,304 276,304 294,394 256,422 218,394" fill="#f8fafc" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="256,320 274,384 256,408 238,384" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            # Jagged angular crystalline obsidian/sapphire torso & spike legs
            f'<polygon points="222,226 290,226 306,302 256,342 206,302" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="214,316 172,414 214,386 238,330" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="298,316 340,414 298,386 274,330" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Thin articulated crystalline arms supporting HUGE oversized jagged claw-hands!
            f'<path d="M214,254 L148,256 M298,254 L364,256" stroke="{S}" stroke-width="18" stroke-linecap="round"/>',
            f'<path d="M214,254 L148,256 M298,254 L364,256" stroke="{c1}" stroke-width="8" stroke-linecap="round"/>',
            f'<polygon points="154,218 82,212 66,262 104,284 74,334 128,314 148,342 162,272" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="104,244 142,248 128,288 94,274" fill="{c2}" opacity="0.65" stroke="{S}" stroke-width="4"/>',
            f'<polygon points="358,218 430,212 446,262 408,284 438,334 384,314 364,342 350,272" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="408,244 370,248 384,288 418,274" fill="{c2}" opacity="0.65" stroke="{S}" stroke-width="4"/>',
            # ICONIC towering jagged star-prism obsidian head crest!
            f'<polygon points="256,54 294,122 368,96 328,168 378,204 316,226 256,252 196,226 134,204 184,168 144,96 218,122" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Angular crystal facet highlights on head
            f'<polygon points="256,68 286,126 256,144 226,126" fill="#ffffff" opacity="0.18"/>',
            cel_shadow("M318,146 L372,202 L314,224 L256,250 C296,222 324,188 318,146 Z", 0.25),
            # UNMISTAKABLE IRIDESCENT RAINBOW PRISM MOSAIC EYES (cyan + gold + magenta tiles!)
            f'<polygon points="184,174 248,162 248,204 196,208" fill="#0f172a" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<polygon points="328,174 264,162 264,204 316,208" fill="#0f172a" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<polygon points="192,178 214,174 214,198 198,200" fill="{c2}"/>',
            f'<polygon points="218,172 242,168 242,188 218,190" fill="{c3}"/>',
            f'<polygon points="218,192 242,190 242,202 218,202" fill="{eye}"/>',
            f'<polygon points="320,178 298,174 298,198 314,200" fill="{c2}"/>',
            f'<polygon points="294,172 270,168 270,188 294,190" fill="{c3}"/>',
            f'<polygon points="294,192 270,190 270,202 294,202" fill="{eye}"/>',
            # Glowing white core diamond on chest
            f'<polygon points="256,254 274,280 256,306 238,280" fill="#f8fafc" stroke="{S}" stroke-width="4.5"/>',
        ]
        return s

    if dex == 801:  # Magearna: ICONIC clockwork Poké-Ball automaton Mythical + huge golden gear-ears + mechanical dress!
        s += [
            # Twin HUGE curving golden toothed-gear bunny ears crowning her head!
            f'<path d="M226,126 C182,70 120,76 114,132 C110,166 146,184 176,162 C156,154 148,134 162,120 C178,106 206,124 216,144 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M286,126 C330,70 392,76 398,132 C402,166 366,184 336,162 C356,154 364,134 350,120 C334,106 306,124 296,144 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Gear teeth notches on golden crown collar
            f'<circle cx="130" cy="96" r="10" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="382" cy="96" r="10" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            # ICONIC large hemispherical Poké-Ball metallic automaton dress skirt!
            f'<path d="M138,282 C134,370 184,418 256,418 C328,418 378,370 374,282 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Lower half / Poké-Ball color split + bold golden equator band & central clasp!
            f'<path d="M142,334 L370,334 C360,388 318,416 256,416 C194,416 152,388 142,334 Z" fill="{c3}" opacity="0.88" stroke="{S}" stroke-width="5"/>',
            f'<path d="M138,324 L374,324 L370,348 L142,348 Z" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="256" cy="336" r="22" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="256" cy="336" r="11" fill="#f8fafc" stroke="{S}" stroke-width="4"/>',
            cel_shadow("M362,284 C374,356 332,414 256,416 C314,404 354,362 356,284 Z", 0.20),
            # Slender metallic automaton torso + rosy/steel waist ribbon bow
            f'<path d="M222,226 L290,226 L300,286 L212,286 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="214,264 256,246 298,264 256,290" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="264" r="10" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            # Dainty articulated clockwork metallic arms with flared cuffs
            f'<path d="M222,238 C178,242 146,262 128,286 C144,300 172,292 216,268 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M290,238 C334,242 366,262 384,286 C368,300 340,292 296,268 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<circle cx="136" cy="284" r="10" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="376" cy="284" r="10" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            # Porcelain-metallic spherical automaton doll head + golden crown trim
            f'<circle cx="256" cy="176" r="58" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M200,162 Q256,130 312,162" fill="none" stroke="{c2}" stroke-width="10" stroke-linecap="round"/>',
            cel_highlight(232, 146, 22, 10, -24, 0.36),
            # Bright ruby-red clockwork eyes with star-like catchlights + cute doll smile
            *cute_eyes(232, 280, 180, r=14.5, iris=eye, sclera="#ffffff"),
            f'<path d="M244,206 Q256,216 268,206" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 802:  # Marshadow: ICONIC shadow-boxing ghost Mythical + zenith spirit-flame crest + glowing fiery eyes!
        s += [
            # Fiery zenith spirit-flame aura flaring dramatically from helmet crest!
            f'<path d="M188,154 C172,102 204,74 226,104 C236,62 276,62 286,104 C308,74 340,102 324,154 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M210,148 C206,112 226,96 240,118 C250,86 272,88 278,118 C294,100 308,118 302,148 Z" fill="{c3}" opacity="0.88" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            # Wispy floating shadow legs & martial stance feet
            f'<path d="M206,336 C188,368 186,404 218,412 C238,412 246,386 246,350 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M306,336 C324,368 326,404 294,412 C274,412 266,386 266,350 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Compact shadowy body + smoky scarf-like wisp collar!
            f'<path d="M196,262 C196,232 316,232 316,262 C322,324 302,366 256,370 C210,366 190,324 196,262 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M168,266 C184,242 224,252 256,266 C288,252 328,242 344,266 C324,296 286,296 256,286 C226,296 188,296 168,266 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            cel_shadow("M310,276 C318,324 296,362 256,368 C286,356 306,326 306,280 Z", 0.24),
            # Clenched shadow-boxing martial fists raised forward!
            f'<path d="M196,282 C156,274 130,294 134,324 C140,346 174,348 194,324 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="152" cy="316" r="14" fill="{c2}" opacity="0.65"/>',
            f'<path d="M316,282 C356,274 382,294 378,324 C372,346 338,348 318,324 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="360" cy="316" r="14" fill="{c2}" opacity="0.65"/>',
            # Iconic hooded helmet-shaped round shadow head with layered ear-wisps!
            f'<path d="M174,202 C170,144 210,116 256,116 C302,116 342,144 338,202 C336,246 302,266 256,266 C210,266 176,246 174,202 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M180,174 C156,158 148,194 176,214 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M332,174 C356,158 364,194 336,214 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            cel_highlight(224, 146, 24, 10, -22, 0.24),
            # Deep shadowed face cavity with INTENSE glowing fiery martial-arts eyes!
            f'<path d="M196,204 C202,174 310,174 316,204 C312,236 286,246 256,246 C226,246 200,236 196,204 Z" fill="#0f172a" stroke="{S}" stroke-width="5"/>',
            *fierce_eyes(226, 286, 206, w=32, h=19, iris=eye, sclera="#fde047"),
        ]
        return s

    if dex == 803:  # Poipole: ICONIC mischievous hovering poison-imp Ultra Beast + giant conical syringe-head + bright cyan eyes!
        s += [
            # Curled hovering dragon-imp needle tail sweeping up on right
            f'<path d="M294,358 C354,364 394,322 384,274 C368,284 350,308 326,326 C312,334 298,334 288,332 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="380,264 402,240 396,280" fill="{c3}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            # Bulbous floating lower imp abdomen + pink/gold belly patch
            f'<path d="M204,292 C194,344 218,396 256,404 C294,396 318,344 308,292 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="348" rx="34" ry="40" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            # Tiny playful stubby dragon-imp arms
            f'<path d="M208,298 C176,294 156,312 164,332 C178,338 198,330 212,318 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M304,298 C336,294 356,312 348,332 C334,338 314,330 300,318 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # ICONIC oversized conical syringe-like head with sharp top needle-horn & side cheek needles!
            f'<polygon points="240,126 256,56 272,126" fill="{eye}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="164,196 112,162 174,162" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="348,196 400,162 338,162" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M168,214 C166,142 208,108 256,108 C304,108 346,142 344,214 C342,272 302,302 256,302 C210,302 170,272 168,214 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Vibrant hot-pink/golden heart-shaped face mask & forehead diamond!
            f'<path d="M182,226 C184,186 226,180 256,204 C286,180 328,186 330,226 C326,274 294,298 256,298 C218,298 186,274 182,226 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<polygon points="256,126 272,154 256,178 240,154" fill="{c3}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            cel_highlight(214, 146, 24, 10, -24, 0.34),
            cel_shadow("M336,190 C344,250 308,296 256,300 C298,288 326,254 330,196 Z", 0.18),
            # Huge radiant glowing sky-blue/cyan eyes & mischievous grin!
            *cute_eyes(222, 290, 232, r=18, iris=c3, sclera=c3),
            f'<path d="M236,266 Q256,282 276,266" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 804:  # Naganadel: ICONIC sleek poison-wasp dragon Ultra Beast + 4 swept wings + giant stinger abdomen!
        s += [
            # Four sweeping iridescent dragon-wasp wings radiating dramatically behind!
            f'<path d="M234,214 C166,136 96,120 74,166 C94,206 154,234 224,244 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M278,214 C346,136 416,120 438,166 C418,206 358,234 288,244 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M226,246 C158,236 106,262 96,302 C132,312 184,296 230,276 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M286,246 C354,236 406,262 416,302 C380,312 328,296 282,276 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # ENORMOUS bulbous striped wasp-abdomen curving below + colossal stinger cannon!
            f'<path d="M214,290 C192,344 218,408 264,418 C316,422 356,374 342,316 C332,286 304,278 276,282 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M214,334 Q276,356 340,328 M224,376 Q278,396 326,372" fill="none" stroke="{c1}" stroke-width="11" stroke-linecap="round"/>',
            f'<polygon points="274,408 256,448 238,408" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Slender armored dragon-wasp torso & chest
            f'<path d="M224,204 L288,204 L276,294 L236,294 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="238,220 256,264 274,220" fill="{eye}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            # Twin sharp poison-needle forearms extended forward!
            f'<path d="M226,220 L162,262 L182,284 L232,250 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="164,262 124,288 182,284" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<path d="M286,220 L350,262 L330,284 L280,250 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="348,262 388,288 330,284" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Swept dragon-wasp horns & sleek regal horned head!
            f'<path d="M236,130 L182,66 L228,108 L256,56 L284,108 L330,66 L276,130 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M204,162 C206,120 232,106 256,106 C280,106 306,120 308,162 L286,208 L256,220 L226,208 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="222,184 256,174 290,184 256,216" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            cel_highlight(232, 132, 18, 8, -20, 0.34),
            cel_shadow("M334,306 C352,360 322,412 264,416 C308,404 334,366 332,312 Z", 0.22),
            # Sharp glowing electric-cyan dragon eyes!
            *fierce_eyes(232, 280, 166, w=28, h=16, iris=c3, sclera=c3),
        ]
        return s

    if dex == 805:  # Stakataka: ICONIC living stone-wall fortress Ultra Beast + crenellated tower + dozens of cyan brick eyes!
        s += [
            # Four sturdy chiseled architectural stone-pillar legs at base!
            f'<polygon points="122,346 176,346 170,418 118,418" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="194,352 240,352 238,418 192,418" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="272,352 318,352 320,418 274,418" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="336,346 390,346 394,418 342,418" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Main monumental stone fortress block body with crenellated battlements on top!
            f'<path d="M116,136 L116,94 L154,94 L154,122 L192,122 L192,94 L236,94 L236,122 L276,122 L276,94 L320,94 L320,122 L358,122 L358,94 L396,94 L396,136 '
            f'L408,356 L104,356 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Highlighted chiseled sunlit stone-brick blocks across the fortress façade!
            f'<polygon points="126,144 200,144 198,180 124,180" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<polygon points="208,144 304,144 304,180 208,180" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<polygon points="312,144 386,144 388,180 314,180" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<polygon points="118,210 176,210 174,248 116,248" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<polygon points="184,210 328,210 328,248 184,248" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<polygon points="336,210 394,210 396,248 338,248" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<polygon points="112,280 196,280 194,320 110,320" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<polygon points="204,280 308,280 308,320 204,320" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<polygon points="316,280 400,280 402,320 318,320" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            cel_shadow("M358,136 L396,136 L406,354 L344,354 Z", 0.24),
            cel_highlight(172, 162, 34, 8, 0, 0.30),
            # Dark horizontal mortar slits with ICONIC glowing electric-cyan Stakataka eyes!
            f'<path d="M116,182 L396,182 L398,206 L114,206 Z" fill="{eye}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<path d="M112,250 L400,250 L402,276 L110,276 Z" fill="{eye}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<path d="M108,322 L404,322 L406,346 L106,346 Z" fill="{eye}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            # Row 1 glowing cyan eyes
            f'<circle cx="152" cy="194" r="9" fill="{c3}"/>',
            f'<circle cx="212" cy="194" r="10" fill="{c3}"/>',
            f'<circle cx="256" cy="194" r="11" fill="{c3}"/>',
            f'<circle cx="300" cy="194" r="10" fill="{c3}"/>',
            f'<circle cx="360" cy="194" r="9" fill="{c3}"/>',
            # Row 2 glowing cyan eyes (larger central gaze)
            f'<circle cx="144" cy="263" r="9" fill="{c3}"/>',
            f'<circle cx="204" cy="263" r="11" fill="{c3}"/>',
            f'<circle cx="256" cy="263" r="12" fill="{c3}"/>',
            f'<circle cx="308" cy="263" r="11" fill="{c3}"/>',
            f'<circle cx="368" cy="263" r="9" fill="{c3}"/>',
            # Row 3 glowing cyan eyes + crisp eye glints
            f'<circle cx="168" cy="334" r="8" fill="{c3}"/>',
            f'<circle cx="256" cy="334" r="9" fill="{c3}"/>',
            f'<circle cx="344" cy="334" r="8" fill="{c3}"/>',
            f'<circle cx="256" cy="263" r="4.5" fill="#ffffff"/>',
            f'<circle cx="204" cy="263" r="4" fill="#ffffff"/>',
            f'<circle cx="308" cy="263" r="4" fill="#ffffff"/>',
        ]
        return s

    if dex == 806:  # Blacephalon: ICONIC firework-clown Ultra Beast + floating polka-dot dandelion head + ruffled jester collar!
        s += [
            # Sparkling golden firework bursts radiating around floating head!
            f'<polygon points="116,104 124,122 142,128 124,134 116,152 108,134 90,128 108,122" fill="{eye}" stroke="{S}" stroke-width="3.5"/>',
            f'<polygon points="396,96 404,114 422,120 404,126 396,144 388,126 370,120 388,114" fill="{eye}" stroke="{S}" stroke-width="3.5"/>',
            # Slender harlequin jester legs & pointed pom-pom clown shoes!
            f'<path d="M236,334 L214,410 L182,404 L208,422 L238,414 L252,338 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M276,334 L298,410 L330,404 L304,422 L274,414 L260,338 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<circle cx="182" cy="404" r="10" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="330" cy="404" r="10" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            # Striped theatrical harlequin torso & flaring diamond tunic skirt!
            f'<path d="M226,246 L286,246 L312,344 L256,364 L200,344 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="226,246 256,246 256,362 200,344" fill="{c2}" opacity="0.88" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<polygon points="256,246 286,246 312,344 256,362" fill="{c3}" opacity="0.88" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            # Playful theatrical outstretched jester arms!
            f'<path d="M224,254 C174,244 138,218 118,186" fill="none" stroke="{S}" stroke-width="18" stroke-linecap="round"/>',
            f'<path d="M224,254 C174,244 138,218 118,186" fill="none" stroke="{c1}" stroke-width="8" stroke-linecap="round"/>',
            f'<circle cx="116" cy="184" r="14" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M288,254 C338,244 374,218 394,186" fill="none" stroke="{S}" stroke-width="18" stroke-linecap="round"/>',
            f'<path d="M288,254 C338,244 374,218 394,186" fill="none" stroke="{c1}" stroke-width="8" stroke-linecap="round"/>',
            f'<circle cx="396" cy="184" r="14" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            # Iconic wide pleated cyan & pink clown ruff collar!
            f'<polygon points="164,246 206,226 256,238 306,226 348,246 314,274 256,264 198,274" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="196,248 256,238 316,248 286,266 256,258 226,266" fill="{c2}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            # ICONIC FLOATING SPHERICAL FIREWORK-DANDELION CLOWN HEAD!
            f'<circle cx="256" cy="144" r="76" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            # Raised colorful hot-pink & electric-cyan polka-dot firework nodes!
            f'<circle cx="206" cy="108" r="17" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="306" cy="108" r="17" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="256" cy="84" r="16" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="192" cy="166" r="16" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="320" cy="166" r="16" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="256" cy="198" r="15" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            cel_highlight(228, 114, 24, 11, -24, 0.34),
            cel_shadow("M324,116 C342,164 312,216 256,218 C298,208 326,174 322,122 Z", 0.18),
            # Twinkling golden star-shaped clown eyes!
            f'<polygon points="234,132 240,144 252,148 240,152 234,164 228,152 216,148 228,144" fill="{eye}" stroke="{S}" stroke-width="3.5"/>',
            f'<polygon points="278,132 284,144 296,148 284,152 278,164 272,152 260,148 272,144" fill="{eye}" stroke="{S}" stroke-width="3.5"/>',
        ]
        return s

    if dex == 807:  # Zeraora: ICONIC electric thunder-cat Mythical + jagged bolt tail + cyan paw pads + swept cat ears!
        s += [
            # Towering spiky high-voltage lightning-bolt tail arching dramatically behind!
            f'<path d="M294,316 C366,304 422,248 416,162 C398,176 382,192 368,214 C378,164 366,120 338,108 C346,162 340,218 308,266 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M356,214 L394,168 L368,242" fill="none" stroke="{c3}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>',
            # Muscular crouched martial-arts feline legs with black lightning stripes!
            f'<path d="M196,318 L162,414 L208,414 L232,334 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M316,318 L350,414 L304,414 L280,334 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="172,380 212,380 206,414 162,414" fill="{c1}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="340,380 300,380 306,414 350,414" fill="{c1}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Sleek athletic thunder-cat torso + iconic cyan-blue chest lightning tuft!
            f'<path d="M204,226 C214,202 298,202 308,226 C322,286 306,348 256,356 C206,348 190,286 204,226 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M204,254 L236,272 L206,294 M308,254 L276,272 L306,294" fill="none" stroke="{c2}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<polygon points="222,218 256,204 290,218 274,264 256,294 238,264" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Powerful clawed black-striped arms raised with GLOWING CYAN ELECTRIC PAW PADS!
            f'<path d="M204,234 L126,256 L114,316 L166,316 L194,274 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M114,296 L166,296 L160,324 L108,322 Z" fill="{c1}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<circle cx="136" cy="306" r="13" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<path d="M308,234 L386,256 L398,316 L346,316 L318,274 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M398,296 L346,296 L352,324 L404,322 Z" fill="{c1}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<circle cx="376" cy="306" r="13" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            # Swept jagged wildcat ears & spiky forehead lightning crest!
            f'<polygon points="206,154 146,72 198,108 228,128" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="166,94 196,118 190,144" fill="{c2}"/>',
            f'<polygon points="306,154 366,72 314,108 284,128" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="346,94 316,118 322,144" fill="{c2}"/>',
            # Sculpted fierce wildcat head + jagged cheek whiskers + emerald eyes!
            f'<path d="M188,176 C192,126 226,108 256,108 C286,108 320,126 324,176 L344,196 L306,216 L256,232 L206,216 L168,196 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="244,108 256,74 268,108 256,144" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<path d="M182,190 L212,198 M330,190 L300,198" stroke="{c2}" stroke-width="7" stroke-linecap="round"/>',
            cel_highlight(224, 134, 20, 9, -20, 0.32),
            cel_shadow("M314,170 C322,206 292,226 256,230 C286,218 306,198 310,172 Z", 0.16),
            *fierce_eyes(228, 284, 174, w=32, h=18, iris=eye, sclera="#ffffff"),
            f'<polygon points="248,196 264,196 256,204" fill="{c2}"/>',
        ]
        return s

    if dex == 808:  # Meltan: ICONIC golden/bronze hex-nut liquid-metal Mythical + floating dark-steel eye orb + red/blue wire tail!
        s += [
            # Signature curled electrical wire tail (crimson normal / sky-blue shiny!) with twin copper wire tips!
            f'<path d="M312,354 C372,360 404,312 372,276 C352,256 324,282 346,304 C362,318 394,306 410,282" fill="none" stroke="{S}" stroke-width="19" stroke-linecap="round"/>',
            f'<path d="M312,354 C372,360 404,312 372,276 C352,256 324,282 346,304 C362,318 394,306 410,282" fill="none" stroke="{c3}" stroke-width="10" stroke-linecap="round"/>',
            f'<path d="M408,282 L426,264 M412,286 L432,286" stroke="{c1}" stroke-width="6" stroke-linecap="round"/>',
            # Glossy liquid-mercury silver blob body melting smoothly at the base!
            f'<path d="M188,296 C172,334 152,368 172,392 C194,412 228,402 256,408 C286,412 324,412 342,388 C358,364 334,330 322,294 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Little stubby liquid-metal nub arms
            f'<path d="M184,316 C152,314 142,338 164,352 C176,356 186,348 190,336 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M326,316 C358,314 368,338 346,352 C334,356 324,348 320,336 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            cel_highlight(212, 336, 20, 10, -24, 0.48),
            cel_shadow("M328,314 C350,356 336,396 256,406 C308,396 334,368 324,318 Z", 0.20),
            # ICONIC 3D-beveled hexagonal steel nut head (gold normal / bronze-amber shiny!)
            f'<polygon points="256,82 362,142 362,262 256,322 150,262 150,142" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Crisp metallic top-left bevel sheen & lower-right depth facet on hex nut
            f'<polygon points="256,94 348,146 318,164 256,128 194,164 164,146" fill="#ffffff" opacity="0.34"/>',
            f'<polygon points="354,146 354,258 256,314 256,282 324,242 324,164" fill="#000000" opacity="0.18"/>',
            # Recessed hexagonal/circular inner nut hole
            f'<circle cx="256" cy="202" r="58" fill="#1e293b" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="202" r="48" fill="#334155"/>',
            f'<path d="M214,184 Q256,160 298,184" fill="none" stroke="#94a3b8" stroke-width="5" opacity="0.55" stroke-linecap="round"/>',
            # ICONIC floating glossy dark-steel pupil orb hovering inside the nut hole!
            f'<circle cx="256" cy="202" r="24" fill="{eye}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="247" cy="192" r="8" fill="#ffffff"/>',
            f'<circle cx="266" cy="212" r="3.5" fill="#ffffff" opacity="0.8"/>',
        ]
        return s

    if dex == 809:  # Melmetal: ICONIC colossal liquid-mercury hex-nut titan + giant swinging hammer-fists + wire tail!
        s += [
            # Signature coiled electrical wire tail behind titan (crimson normal / sky-blue shiny!)
            f'<path d="M324,334 C394,344 432,292 406,246 C388,224 364,252 382,272" fill="none" stroke="{S}" stroke-width="18" stroke-linecap="round"/>',
            f'<path d="M324,334 C394,344 432,292 406,246 C388,224 364,252 382,272" fill="none" stroke="{c3}" stroke-width="9" stroke-linecap="round"/>',
            # Massive heavy mercury titan legs
            f'<path d="M188,324 L168,414 L224,414 L236,336 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M324,324 L344,414 L288,414 L276,336 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Colossal broad-shouldered liquid-mercury torso
            f'<path d="M154,194 C166,144 346,144 358,194 C370,276 342,344 256,352 C170,344 142,276 154,194 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_shadow("M348,198 C362,274 334,340 256,348 C306,336 338,292 342,202 Z", 0.22),
            # Heavy golden/bronze hexagonal steel-nut chest plate & shoulder armor!
            f'<polygon points="256,192 308,222 308,282 256,312 204,282 204,222" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="252" r="24" fill="{c1}" stroke="{S}" stroke-width="6"/>',
            # Twin ENORMOUS swinging mercury hammer-arms armored with golden hex-nut knuckles!
            f'<path d="M164,196 C106,204 72,262 84,328 C96,368 144,378 170,344 C174,296 172,248 164,196 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="124,224 156,242 156,278 124,296 92,278 92,242" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<circle cx="124" cy="260" r="10" fill="{c1}" stroke="{S}" stroke-width="4"/>',
            f'<polygon points="122,312 156,328 156,362 122,378 88,362 88,328" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M348,196 C406,204 440,262 428,328 C416,368 368,378 342,344 C338,296 340,248 348,196 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="388,224 420,242 420,278 388,296 356,278 356,242" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<circle cx="388" cy="260" r="10" fill="{c1}" stroke="{S}" stroke-width="4"/>',
            f'<polygon points="390,312 424,328 424,362 390,378 356,362 356,328" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Armored hex-nut colossus head crowning broad shoulders!
            f'<polygon points="256,66 320,102 320,174 256,206 192,174 192,102" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_highlight(228, 102, 24, 10, -22, 0.34),
            # Dark recessed eye cavity + floating glossy dark-steel titan eye orb!
            f'<circle cx="256" cy="138" r="34" fill="#1e293b" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="138" r="16" fill="{eye}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="250" cy="132" r="5.5" fill="#ffffff"/>',
        ]
        return s

    return None
