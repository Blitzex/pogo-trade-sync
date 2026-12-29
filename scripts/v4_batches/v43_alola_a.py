"""
High-craft v4.3 cel-shaded SVG upgrades for ALL 45 Alola A Pokémon (#722–#766):

  #722 Rowlet, #723 Dartrix, #724 Decidueye, #725 Litten, #726 Torracat,
  #727 Incineroar, #728 Popplio, #729 Brionne, #730 Primarina, #731 Pikipek,
  #732 Trumbeak, #733 Toucannon, #734 Yungoos, #735 Gumshoos, #736 Grubbin,
  #737 Charjabug, #738 Vikavolt, #739 Crabrawler, #740 Crabominable,
  #741 Oricorio, #742 Cutiefly, #743 Ribombee, #744 Rockruff, #745 Lycanroc,
  #746 Wishiwashi, #747 Mareanie, #748 Toxapex, #749 Mudbray, #750 Mudsdale,
  #751 Dewpider, #752 Araquanid, #753 Fomantis, #754 Lurantis, #755 Morelull,
  #756 Shiinotic, #757 Salandit, #758 Salazzle, #759 Stufful, #760 Bewear,
  #761 Bounsweet, #762 Steenee, #763 Tsareena, #764 Comfey, #765 Oranguru,
  #766 Passimian.

Every species satisfies SVG_QUALITY_RULES.md: >= 16 anatomical primitives,
>= 5 curved paths/polygons, cel-shading shadows + specular highlights,
expressive species-accurate eyes, and verified authentic Normal & Shiny palettes.
"""
from __future__ import annotations

from typing import Dict, List
from v4_batches.svg_primitives import OUTLINE, cel_highlight, cel_shadow, cute_eyes, fierce_eyes, dot_eyes

# Verified authentic Normal ("np") and Shiny ("sp") 5-tuples: (bg, c1, c2, c3, eye)
V43_PALETTE_OVERRIDES_ALOLA_A: Dict[int, dict] = {
    722: {"curated": True, "np": ("#33281c", "#c89b66", "#f8fafc", "#22c55e", "#f97316"), "sp": ("#143834", "#2dd4bf", "#f8fafc", "#15803d", "#ea580c")},
    723: {"curated": True, "np": ("#20381e", "#f8fafc", "#22c55e", "#b47e48", "#ea580c"), "sp": ("#143634", "#f1f5f9", "#14b8a6", "#b91c1c", "#f97316")},
    724: {"curated": True, "np": ("#193820", "#16a34a", "#f8fafc", "#9a6539", "#ea580c"), "sp": ("#143234", "#14b8a6", "#1e293b", "#dc2626", "#facc15")},
    725: {"curated": True, "np": ("#241b22", "#1e293b", "#ef4444", "#facc15", "#facc15"), "sp": ("#381e24", "#f8fafc", "#ef4444", "#facc15", "#facc15")},
    726: {"curated": True, "np": ("#3d1c1c", "#dc2626", "#1e293b", "#facc15", "#a3e635"), "sp": ("#3d1e24", "#f8fafc", "#dc2626", "#facc15", "#facc15")},
    727: {"curated": True, "np": ("#3a191c", "#1e293b", "#dc2626", "#f97316", "#22c55e"), "sp": ("#3d1d22", "#f8fafc", "#dc2626", "#f97316", "#22c55e")},
    728: {"curated": True, "np": ("#152c45", "#2563eb", "#7dd3fc", "#f472b6", "#1e293b"), "sp": ("#1b2447", "#1d4ed8", "#a5b4fc", "#ec4899", "#1e1b4b")},
    729: {"curated": True, "np": ("#162f45", "#38bdf8", "#f8fafc", "#0284c7", "#f472b6"), "sp": ("#232347", "#6366f1", "#f8fafc", "#4338ca", "#ec4899")},
    730: {"curated": True, "np": ("#162d45", "#f8fafc", "#38bdf8", "#f472b6", "#facc15"), "sp": ("#242445", "#f8fafc", "#fde047", "#38bdf8", "#f472b6")},
    731: {"curated": True, "np": ("#242228", "#1e293b", "#dc2626", "#f8fafc", "#38bdf8"), "sp": ("#301e2e", "#334155", "#ec4899", "#f8fafc", "#818cf8")},
    732: {"curated": True, "np": ("#242228", "#1e293b", "#f97316", "#dc2626", "#f8fafc"), "sp": ("#301e2e", "#334155", "#ec4899", "#f97316", "#f8fafc")},
    733: {"curated": True, "np": ("#262024", "#1e293b", "#f97316", "#dc2626", "#facc15"), "sp": ("#2c1c36", "#1e293b", "#a855f7", "#ec4899", "#3b82f6")},
    734: {"curated": True, "np": ("#36281c", "#a86e3b", "#facc15", "#fef3c7", "#1e293b"), "sp": ("#382032", "#a86e3b", "#ec4899", "#fef3c7", "#1e293b")},
    735: {"curated": True, "np": ("#36281c", "#9c6438", "#facc15", "#fef3c7", "#1e293b"), "sp": ("#382032", "#9c6438", "#ec4899", "#fef3c7", "#1e293b")},
    736: {"curated": True, "np": ("#36281c", "#f8fafc", "#f97316", "#facc15", "#1e293b"), "sp": ("#3d1c22", "#f8fafc", "#dc2626", "#f59e0b", "#1e293b")},
    737: {"curated": True, "np": ("#1d381c", "#4ade80", "#16a34a", "#facc15", "#38bdf8"), "sp": ("#3d1c1c", "#dc2626", "#991b1b", "#facc15", "#38bdf8")},
    738: {"curated": True, "np": ("#182a45", "#1e3a8a", "#facc15", "#38bdf8", "#ef4444"), "sp": ("#242d38", "#e2e8f0", "#22c55e", "#38bdf8", "#ef4444")},
    739: {"curated": True, "np": ("#2b1e40", "#7e22ce", "#38bdf8", "#facc15", "#1e293b"), "sp": ("#381e30", "#6d28d9", "#ef4444", "#facc15", "#1e293b")},
    740: {"curated": True, "np": ("#222c42", "#f8fafc", "#7dd3fc", "#9333ea", "#facc15"), "sp": ("#3d2028", "#f8fafc", "#f43f5e", "#dc2626", "#facc15")},
    741: {"curated": True, "np": ("#3d1c1c", "#dc2626", "#1e293b", "#f8fafc", "#facc15"), "sp": ("#221c24", "#1e293b", "#dc2626", "#f8fafc", "#facc15")},
    742: {"curated": True, "np": ("#3a3114", "#fef08a", "#facc15", "#92400e", "#1e293b"), "sp": ("#3d2434", "#fbcfe8", "#f472b6", "#92400e", "#1e293b")},
    743: {"curated": True, "np": ("#3a3014", "#facc15", "#92400e", "#fef9c3", "#1e293b"), "sp": ("#3d2232", "#f472b6", "#dc2626", "#fce7f3", "#1e293b")},
    744: {"curated": True, "np": ("#36281c", "#c68b53", "#fef3c7", "#78350f", "#38bdf8"), "sp": ("#162c45", "#38bdf8", "#f8fafc", "#1e3a8a", "#22c55e")},
    745: {"curated": True, "np": ("#36281c", "#c48a54", "#f8fafc", "#78350f", "#38bdf8"), "sp": ("#162a45", "#3b82f6", "#f8fafc", "#1e3a8a", "#22c55e")},
    746: {"curated": True, "np": ("#162d45", "#f8fafc", "#38bdf8", "#1e3a8a", "#0ea5e9"), "sp": ("#183242", "#f8fafc", "#facc15", "#0284c7", "#eab308")},
    747: {"curated": True, "np": ("#1a2d45", "#38bdf8", "#a855f7", "#fde047", "#facc15"), "sp": ("#3d202e", "#f43f5e", "#f472b6", "#fef08a", "#facc15")},
    748: {"curated": True, "np": ("#182845", "#38bdf8", "#9333ea", "#ec4899", "#facc15"), "sp": ("#3d1e2e", "#f43f5e", "#f472b6", "#facc15", "#a3e635")},
    749: {"curated": True, "np": ("#33251a", "#a06035", "#4a2f1d", "#e2b887", "#1e293b"), "sp": ("#3a2c18", "#d99b43", "#784421", "#fef3c7", "#1e293b")},
    750: {"curated": True, "np": ("#36241a", "#8c4f2b", "#dc2626", "#4a2f1d", "#f59e0b"), "sp": ("#3a2c16", "#ca8a3e", "#ea580c", "#6b3d1e", "#facc15")},
    751: {"curated": True, "np": ("#163242", "#7dd3fc", "#22c55e", "#1e3a8a", "#facc15"), "sp": ("#2b1e40", "#c084fc", "#ef4444", "#312e81", "#facc15")},
    752: {"curated": True, "np": ("#163042", "#38bdf8", "#22c55e", "#1e293b", "#facc15"), "sp": ("#2b1c40", "#a855f7", "#ef4444", "#1e293b", "#facc15")},
    753: {"curated": True, "np": ("#3d2432", "#f9a8d4", "#22c55e", "#86efac", "#1e293b"), "sp": ("#24381c", "#bef264", "#16a34a", "#fde047", "#1e293b")},
    754: {"curated": True, "np": ("#3d2232", "#f472b6", "#f8fafc", "#22c55e", "#ec4899"), "sp": ("#24381c", "#a3e635", "#fef08a", "#16a34a", "#facc15")},
    755: {"curated": True, "np": ("#35223d", "#f472b6", "#f8fafc", "#c084fc", "#1e293b"), "sp": ("#3d2418", "#ea580c", "#fef3c7", "#facc15", "#1e293b")},
    756: {"curated": True, "np": ("#33203d", "#f472b6", "#f8fafc", "#facc15", "#1e293b"), "sp": ("#3d2418", "#ea580c", "#fef3c7", "#facc15", "#1e293b")},
    757: {"curated": True, "np": ("#24202c", "#334155", "#f97316", "#ef4444", "#facc15"), "sp": ("#262834", "#f8fafc", "#ef4444", "#f97316", "#facc15")},
    758: {"curated": True, "np": ("#241e2e", "#1e293b", "#ec4899", "#a855f7", "#facc15"), "sp": ("#2a2834", "#f8fafc", "#ec4899", "#a855f7", "#facc15")},
    759: {"curated": True, "np": ("#3d2232", "#f472b6", "#f8fafc", "#1e293b", "#0f172a"), "sp": ("#3a3014", "#facc15", "#f8fafc", "#1e293b", "#0f172a")},
    760: {"curated": True, "np": ("#3d2032", "#f472b6", "#1e293b", "#f8fafc", "#0f172a"), "sp": ("#3a2e14", "#facc15", "#1e293b", "#f8fafc", "#0f172a")},
    761: {"curated": True, "np": ("#3d2032", "#ec4899", "#22c55e", "#f8fafc", "#facc15"), "sp": ("#2e1e40", "#a855f7", "#4ade80", "#f8fafc", "#facc15")},
    762: {"curated": True, "np": ("#3d2232", "#f8fafc", "#ec4899", "#22c55e", "#facc15"), "sp": ("#2e1e40", "#f8fafc", "#a855f7", "#4ade80", "#facc15")},
    763: {"curated": True, "np": ("#3d2032", "#22c55e", "#ec4899", "#f8fafc", "#facc15"), "sp": ("#2e1c40", "#a855f7", "#7e22ce", "#f8fafc", "#facc15")},
    764: {"curated": True, "np": ("#1f3822", "#22c55e", "#f472b6", "#facc15", "#1e293b"), "sp": ("#162e45", "#38bdf8", "#f472b6", "#facc15", "#1e293b")},
    765: {"curated": True, "np": ("#262436", "#f8fafc", "#9333ea", "#22c55e", "#facc15"), "sp": ("#382038", "#f8fafc", "#ec4899", "#22c55e", "#facc15")},
    766: {"curated": True, "np": ("#24282c", "#f8fafc", "#1e293b", "#22c55e", "#f97316"), "sp": ("#162e45", "#f8fafc", "#0284c7", "#84cc16", "#f97316")},
}


def build_v43_alola_a_body(dex: int, c1: str, c2: str, c3: str, eye: str) -> List[str] | None:
    S = OUTLINE
    s: List[str] = []

    if dex == 722:  # Rowlet: plump round barn-owl orb + figure-8 white facial disc + twin-leaf bow tie + leaf tail
        s += [
            # Leafy tail feathers peeking behind
            f'<path d="M226,356 L194,404 L236,386 L256,416 L276,386 L318,404 L286,356 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Tiny orange owl talons
            f'<path d="M214,376 L202,404 M222,378 L220,408 M230,376 L238,404" stroke="{eye}" stroke-width="10" stroke-linecap="round"/>',
            f'<path d="M214,376 L202,404 M222,378 L220,408 M230,376 L238,404" stroke="{S}" stroke-width="3.5" stroke-linecap="round" opacity="0.45"/>',
            f'<path d="M282,376 L274,404 M290,378 L292,408 M298,376 L310,404" stroke="{eye}" stroke-width="10" stroke-linecap="round"/>',
            f'<path d="M282,376 L274,404 M290,378 L292,408 M298,376 L310,404" stroke="{S}" stroke-width="3.5" stroke-linecap="round" opacity="0.45"/>',
            # Folded round owl wings with green inner leaf tips
            f'<path d="M156,232 C112,248 104,316 144,352 C164,344 176,318 176,282 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M126,312 C122,334 134,348 152,344 C154,328 144,316 126,312 Z" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M356,232 C400,248 408,316 368,352 C348,344 336,318 336,282 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M386,312 C390,334 378,348 360,344 C358,328 368,316 386,312 Z" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            # Plump round barn-owl orb torso
            f'<ellipse cx="256" cy="264" rx="112" ry="118" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            # Scalloped cream-white lower belly plumage
            f'<path d="M162,294 Q186,278 208,296 Q232,276 256,296 Q280,276 304,296 Q326,278 350,294 C344,354 304,380 256,380 C208,380 168,354 162,294 Z" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            cel_shadow("M362,238 C374,306 336,374 256,380 C310,366 346,316 350,238 Z", 0.16),
            cel_highlight(218, 174, 34, 15, -24, 0.28),
            # Iconic heart/figure-8 white facial disc
            f'<path d="M256,178 C228,154 172,168 170,214 C168,256 212,278 256,262 C300,278 344,256 342,214 C340,168 284,154 256,178 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Glossy big black owl eyes
            *dot_eyes(212, 300, 214, r=14.0, color=S),
            # Cute two-tone hooked owl beak (white upper + orange lower)
            f'<path d="M240,224 Q256,214 272,224 L256,248 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<path d="M244,234 Q256,240 268,234 L256,258 Z" fill="{eye}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Iconic twin-leaf green bow tie at chest
            f'<path d="M256,292 C226,274 196,278 190,302 C202,324 232,322 256,304 Z" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M256,292 C286,274 316,278 322,302 C310,324 280,322 256,304 Z" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M206,300 L246,298 M306,300 L266,298" stroke="{S}" stroke-width="3.5" stroke-linecap="round" opacity="0.5"/>',
            f'<circle cx="256" cy="298" r="10" fill="{c3}" stroke="{S}" stroke-width="5"/>',
        ]
        return s

    if dex == 723:  # Dartrix: dapper smug owl with sweeping green comb-over fringe, leaf cape & tuxedo breast
        s += [
            # Pointed leafy tail feathers behind
            f'<path d="M224,352 L198,412 L242,388 L256,422 L272,388 L314,412 L288,352 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Slender owl legs & orange talons
            f'<path d="M224,366 L218,402 L202,414 M218,402 L222,418 M218,402 L236,412" fill="none" stroke="{eye}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M288,366 L294,402 L276,412 M294,402 L290,418 M294,402 L310,414" fill="none" stroke="{eye}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>',
            # Dapper folded cape-wings with green blade-quill tips
            f'<path d="M174,232 C122,258 118,334 166,368 C184,354 192,318 194,274 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M138,314 L118,348 L156,348 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<path d="M338,232 C390,258 394,334 346,368 C328,354 320,318 318,274 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M374,314 L394,348 L356,348 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Slender crisp white tuxedo torso
            f'<path d="M192,248 C184,312 204,376 256,380 C308,376 328,312 320,248 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_shadow("M314,256 C322,316 304,370 256,378 C292,366 308,320 304,256 Z", 0.16),
            # Leafy green collar jacket + red-orange dapper bow-tie feathers
            f'<path d="M180,236 Q216,274 256,262 Q296,274 332,236 L316,278 Q256,296 196,278 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="222,262 256,276 226,292" fill="{eye}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<polygon points="290,262 256,276 286,292" fill="{eye}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="276" r="8" fill="{eye}" stroke="{S}" stroke-width="4.5"/>',
            # Owl head base
            f'<ellipse cx="256" cy="182" rx="76" ry="68" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            # Iconic swooping green comb-over hair-fringe covering right side of face!
            f'<path d="M178,186 C174,122 228,96 292,110 C338,120 356,166 340,218 C326,184 294,162 254,158 C236,186 206,204 178,186 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M254,158 C286,166 318,196 332,234 C312,226 284,210 264,186 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            cel_highlight(246, 124, 30, 11, -12, 0.28),
            # Smug half-lidded left eye + peeking right eye line + sleek beak
            f'<ellipse cx="222" cy="196" rx="15" ry="13" fill="#ffffff" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="224" cy="198" r="7" fill="{S}"/>',
            f'<circle cx="220" cy="194" r="3" fill="#ffffff"/>',
            f'<path d="M204,188 L242,192" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
            f'<path d="M276,196 Q292,190 306,198" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
            f'<polygon points="244,206 268,206 256,232" fill="{eye}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 724:  # Decidueye: hooded ghost-archer owl with leafy cloak, twin white vine drawstrings & crimson eyes
        s += [
            # Long leafy arrow-fletching tail
            f'<path d="M230,342 L192,420 L236,396 L256,434 L276,396 L320,420 L282,342 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Tall slender archer legs + talons
            f'<path d="M224,352 L214,412 L196,422 M214,412 L218,426 M214,412 L232,422" fill="none" stroke="{c3}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M288,352 L298,412 L280,422 M298,412 L294,426 M298,412 L316,422" fill="none" stroke="{c3}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>',
            # Dramatic swept leafy archer cloak wings
            f'<path d="M196,216 C126,238 92,318 112,374 L148,356 L154,382 L196,348 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M316,216 C386,238 420,318 400,374 L364,356 L358,382 L316,348 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Brown owl inner chest + white belly armor
            f'<path d="M196,228 L184,356 Q256,380 328,356 L316,228 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M214,254 L208,354 Q256,370 304,354 L298,254 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            cel_shadow("M312,238 L324,354 Q290,368 256,370 C292,356 306,304 304,238 Z", 0.2),
            # Pointed hooded forest cowl with white leaf-rimmed edges
            f'<path d="M168,224 C166,136 212,86 256,78 C300,86 346,136 344,224 L314,244 L256,222 L198,244 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(232, 112, 26, 12, -26, 0.26),
            # Dark shadowed hood face cavity + white owl-mask rim
            f'<path d="M194,196 C196,154 224,136 256,142 C288,136 316,154 318,196 C306,222 282,230 256,222 C230,230 206,222 194,196 Z" fill="#0f172a" stroke="{c2}" stroke-width="6" stroke-linejoin="round"/>',
            # Piercing archer eyes + sleek beak
            *fierce_eyes(226, 286, 182, w=30, h=15, iris=eye, sclera="#fef08a"),
            f'<polygon points="244,194 268,194 256,218" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            # Iconic twin white hood drawstring vines + red leaf tips hanging over chest!
            f'<path d="M226,226 C214,264 218,302 224,328" fill="none" stroke="{c2}" stroke-width="8" stroke-linecap="round"/>',
            f'<path d="M286,226 C298,264 294,302 288,328" fill="none" stroke="{c2}" stroke-width="8" stroke-linecap="round"/>',
            f'<path d="M224,328 L208,354 L224,366 L240,354 Z" fill="{eye}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<path d="M288,328 L272,354 L288,366 L304,354 Z" fill="{eye}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            # Leafy chest-clasp X knot
            f'<polygon points="236,228 256,248 276,228 256,218" fill="{eye}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 725:  # Litten: arched-back black fire kitten with red sulfur forehead mark, fluffy whiskers & bristled flame tail
        s += [
            # Dramatically bristled high-arching flame tail!
            f'<path d="M322,318 C382,306 416,246 394,186 C378,196 376,214 366,204 C358,224 362,258 320,288 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="394,186 416,158 386,166 372,144 364,184" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Slender feline legs with iconic twin red bands
            f'<path d="M188,334 L178,402 L206,406 L216,342 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M236,338 L230,404 L256,406 L262,344 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M294,334 L300,404 L328,402 L320,334 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M183,366 L210,368 M181,382 L208,384 M233,368 L258,370 M232,384 L256,386" stroke="{c2}" stroke-width="6" stroke-linecap="round"/>',
            # Arched sleek fire-kitten body with red dorsal stripe
            f'<path d="M186,274 C216,246 296,246 332,292 C344,322 326,356 286,354 L212,350 C182,344 174,302 186,274 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M242,262 Q284,262 316,286" fill="none" stroke="{c2}" stroke-width="9" stroke-linecap="round"/>',
            cel_shadow("M328,292 C342,324 322,352 284,352 C308,342 320,318 320,292 Z", 0.22),
            # Large pointed cat ears + red inner ears
            f'<polygon points="154,192 142,108 206,154" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="160,176 154,128 194,158" fill="{c2}"/>',
            f'<polygon points="274,192 286,108 222,154" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="268,176 274,128 234,158" fill="{c2}"/>',
            # Fluffy spiked cheek whiskers (2 tufts each side)
            f'<polygon points="146,214 106,204 136,228 104,244 150,242" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<polygon points="282,214 322,204 292,228 324,244 278,242" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Rounded cat head + red lower jaw/muzzle
            f'<ellipse cx="214" cy="206" rx="74" ry="64" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M164,224 Q214,212 264,224 C264,256 240,268 214,268 C188,268 164,256 164,224 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            cel_highlight(190, 166, 22, 10, -22, 0.25),
            # Iconic alchemical sulfur-like red forehead mark (vertical bar + 2 crossbars)
            f'<path d="M214,148 L214,194 M194,164 L234,164 M198,180 L230,180" stroke="{c2}" stroke-width="7.5" stroke-linecap="round"/>',
            # Stoic sharp yellow cat eyes + tiny nose & frown
            *fierce_eyes(184, 244, 208, w=28, h=17, iris=c3, sclera=eye),
            f'<polygon points="208,224 220,224 214,232" fill="{S}"/>',
            f'<path d="M200,242 Q214,236 228,242" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 726:  # Torracat: fierce striped tiger-cat with glowing golden flame-bell sac at collar!
        s += [
            # Flaming spiked tiger tail sweeping up behind
            f'<path d="M330,308 C392,286 420,222 396,164 C378,186 368,242 324,274 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="396,164 418,136 390,148 378,124 372,168" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Muscular tiger legs crouching ready to pounce
            f'<path d="M180,322 L154,398 L192,404 L212,340 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M236,330 L226,406 L262,406 L266,342 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M302,324 L322,400 L356,396 L336,320 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Black tiger leg bands
            f'<path d="M168,360 L198,366 M162,380 L192,384 M230,368 L260,368 M314,358 L344,356" stroke="{c2}" stroke-width="8" stroke-linecap="round"/>',
            # Lithe crimson tiger torso with dark dorsal coat & jagged black stripes
            f'<path d="M178,266 C214,232 308,238 344,288 C354,322 332,354 286,352 L208,348 C176,342 164,296 178,266 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M210,248 C252,238 308,246 336,276 L310,294 L292,272 L268,296 L246,270 L216,288 Z" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            cel_shadow("M340,288 C350,322 328,350 286,350 C312,338 328,314 330,288 Z", 0.18),
            # Spiky mane ruff & tall black-tipped tiger ears
            f'<polygon points="154,184 142,96 208,146" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="162,168 156,120 194,152" fill="{c1}"/>',
            f'<polygon points="274,184 286,96 220,146" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="266,168 272,120 234,152" fill="{c1}"/>',
            # Wide flared tiger cheek-tufts
            f'<polygon points="148,202 98,190 132,222 102,248 158,242" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="280,202 330,190 296,222 326,248 270,242" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Fierce tiger head + dark forehead crown & stripes
            f'<ellipse cx="214" cy="198" rx="72" ry="62" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M164,162 Q214,126 264,162 L248,176 L214,156 L180,176 Z" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            cel_highlight(190, 162, 20, 9, -20, 0.25),
            *fierce_eyes(184, 244, 198, w=30, h=17, iris=eye, sclera="#fef08a"),
            f'<polygon points="208,216 220,216 214,224" fill="{S}"/>',
            f'<path d="M196,232 Q214,244 232,232" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
            # Iconic glowing golden flame-bell sac hanging at throat!
            f'<circle cx="214" cy="276" r="24" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<path d="M198,274 Q214,284 230,274" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
            f'<circle cx="214" cy="278" r="6" fill="{S}"/>',
            cel_highlight(206, 266, 8, 5, -24, 0.42),
        ]
        return s

    if dex == 727:  # Incineroar: muscular heel-wrestler tiger with blazing flame championship belt & huge clawed fists
        s += [
            # Striped tiger tail curling behind
            f'<path d="M312,356 C382,364 422,312 406,258 C388,286 368,324 316,326 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M356,336 L364,316 M382,314 L388,294" stroke="{c2}" stroke-width="8" stroke-linecap="round"/>',
            # Powerful wrestler legs planted wide
            f'<path d="M194,344 L172,418 L224,420 L242,352 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M318,344 L340,418 L288,420 L270,352 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Broad muscular V-shaped heel-wrestler torso (charcoal/white base + crimson chest bands)
            f'<path d="M156,214 L356,214 L322,348 L190,348 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M174,226 L338,226 L326,262 L186,262 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M188,278 L324,278 L314,310 L198,310 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            cel_shadow("M346,218 L318,346 L278,346 L310,218 Z", 0.2),
            # Massive clawed wrestler arms & huge fists!
            f'<path d="M164,222 C110,236 88,288 108,334 L154,324 C150,294 158,266 176,252 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<circle cx="122" cy="336" r="32" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M98,344 L90,362 M116,352 L114,372 M136,350 L142,368" stroke="#f8fafc" stroke-width="7" stroke-linecap="round"/>',
            f'<path d="M348,222 C402,236 424,288 404,334 L358,324 C362,294 354,266 336,252 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<circle cx="390" cy="336" r="32" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M414,344 L422,362 M396,352 L398,372 M376,350 L370,368" stroke="#f8fafc" stroke-width="7" stroke-linecap="round"/>',
            # Iconic blazing championship FLAME BELT around waist!
            f'<path d="M180,322 L202,292 L222,320 L256,282 L290,320 L310,292 L332,322 L322,358 L256,374 L190,358 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="222,334 256,304 290,334 256,358" fill="#fef08a" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            # Fierce tiger head + spiked tufted whiskers + ears
            f'<polygon points="204,138 190,82 236,118" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="308,138 322,82 276,118" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="186,162 132,148 166,184 136,208 192,198" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="326,162 380,148 346,184 376,208 320,198" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="162" rx="68" ry="56" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M214,178 Q256,168 298,178 C296,208 276,216 256,216 C236,216 216,208 214,178 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            cel_highlight(234, 130, 20, 8, -18, 0.25),
            *fierce_eyes(228, 284, 158, w=30, h=16, iris=eye, sclera="#fef08a"),
            # Cocky fanged heel-wrestler smirk
            f'<path d="M228,194 Q256,212 284,194" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
            f'<polygon points="236,196 242,208 248,198" fill="#ffffff" stroke="{S}" stroke-width="2.5"/>',
            f'<polygon points="264,198 270,208 276,196" fill="#ffffff" stroke="{S}" stroke-width="2.5"/>',
        ]
        return s

    if dex == 728:  # Popplio: playful blue sea-lion pup with ruffled sky-blue clown collar & round pink nose
        s += [
            # Curled forked sea-lion tail flipper sweeping up right
            f'<path d="M294,352 C356,358 398,324 398,278 C382,292 364,292 356,280 C346,310 326,324 294,326 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M398,278 C416,262 426,284 406,304 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Streamlined glossy blue sea-lion body sitting up proudly
            f'<path d="M188,268 C178,334 198,390 256,392 C314,390 332,334 316,268 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_shadow("M310,276 C324,334 306,384 256,390 C292,378 308,334 302,276 Z", 0.18),
            # Wide propped front seal flippers
            f'<path d="M196,308 C142,320 118,366 136,394 C166,398 196,374 206,342 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M312,308 C356,320 374,362 356,392 C328,396 306,372 298,342 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Iconic scalloped pastel sky-blue clown ruff collar around neck!
            f'<path d="M162,256 Q178,294 206,278 Q232,306 256,284 Q280,306 306,278 Q334,294 350,256 Q312,238 256,242 Q200,238 162,256 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M206,278 L216,252 M256,284 L256,254 M306,278 L296,252" stroke="{S}" stroke-width="4" opacity="0.35" stroke-linecap="round"/>',
            # Floppy seal ears
            f'<path d="M186,182 C142,188 134,230 162,246 C180,238 190,214 192,194 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M326,182 C370,188 378,230 350,246 C332,238 322,214 320,194 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Round playful sea-lion head
            f'<ellipse cx="256" cy="186" rx="74" ry="68" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            cel_highlight(232, 146, 24, 11, -22, 0.3),
            # Cute puffy white muzzle cheeks + big round pink clown-ball nose!
            f'<ellipse cx="234" cy="218" rx="28" ry="20" fill="#f8fafc" stroke="{S}" stroke-width="5.5"/>',
            f'<ellipse cx="278" cy="218" rx="28" ry="20" fill="#f8fafc" stroke="{S}" stroke-width="5.5"/>',
            f'<path d="M238,232 Q256,244 274,232" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
            f'<circle cx="256" cy="204" r="17" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            cel_highlight(251, 198, 5, 3.5, -20, 0.55),
            # Big sparkling happy anime eyes
            *cute_eyes(220, 292, 178, r=14.0, iris=eye, sclera="#ffffff"),
        ]
        return s

    if dex == 729:  # Brionne: cheerful pop-idol sea-lion dancer with tiered ruffled frill-skirts & pearl ear-pigtails
        s += [
            # Flowing sea-lion tail behind lower skirt
            f'<path d="M294,366 C352,374 394,344 398,298 C374,316 352,324 316,326 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Lower deep-blue ruffled dancer skirt
            f'<path d="M168,322 Q188,386 218,368 Q256,404 294,368 Q324,386 344,322 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Upper sky-blue ruffled frill-skirt flaring playfully
            f'<path d="M162,286 Q190,342 222,324 Q256,356 290,324 Q322,342 350,286 Q304,268 256,272 Q208,268 162,286 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_shadow("M342,290 Q320,336 290,324 Q276,340 256,346 C296,334 324,312 336,290 Z", 0.16),
            # Slender white idol torso + joyful raised flippers
            f'<path d="M214,226 C204,258 206,284 218,296 L294,296 C306,284 308,258 298,226 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M214,242 C164,224 128,244 134,274 C156,280 186,274 214,268 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M298,242 C348,224 384,244 378,274 C356,280 326,274 298,268 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Sky-blue neck frill collar
            f'<path d="M206,232 Q230,256 256,244 Q282,256 306,232 Z" fill="{c1}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Iconic bubbly blue ear-pigtails banded with white pearls!
            f'<path d="M196,158 C144,154 114,194 124,238 C146,240 168,220 186,196 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<circle cx="152" cy="186" r="14" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M316,158 C368,154 398,194 388,238 C366,240 344,220 326,196 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<circle cx="360" cy="186" r="14" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            # Sleek white head with blue idol hair-crest
            f'<ellipse cx="256" cy="172" rx="64" ry="58" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M194,158 C202,110 256,96 318,158 Q284,132 256,144 Q228,132 194,158 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            cel_highlight(240, 124, 22, 8, -16, 0.3),
            # Sparkling starry anime eyes + pink nose & cheerful smile
            *cute_eyes(228, 284, 174, r=13.5, iris=c3, sclera="#ffffff", blush=eye),
            f'<circle cx="256" cy="192" r="9" fill="{eye}" stroke="{S}" stroke-width="4.5"/>',
            f'<path d="M242,208 Q256,220 270,208" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 730:  # Primarina: elegant siren mermaid-seal with flowing hair, ruffled collar/fins & star tiara
        s += [
            # Long cascading siren hair flowing gracefully behind body
            f'<path d="M196,142 C122,164 98,266 118,354 C146,348 168,314 184,264 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M316,142 C390,164 414,266 394,354 C366,348 344,314 328,264 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Graceful sweeping mermaid tail + translucent ruffled tail-fan
            f'<path d="M214,306 C204,366 254,406 328,396 C376,388 408,352 406,308 C380,334 342,346 302,334 L294,302 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M388,324 C422,306 436,338 412,368 C428,390 398,410 364,386 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round" opacity="0.92"/>',
            # Slender snow-white siren torso & graceful flippers
            f'<path d="M222,196 C214,242 208,284 214,312 L296,312 C302,284 296,242 288,196 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M218,228 C164,238 134,274 148,302 C174,300 202,280 218,256 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M294,228 C348,238 378,274 364,302 C338,300 310,280 294,256 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Iconic ruffled chest/waist siren frill-collar & pearl-star belt
            f'<path d="M188,292 Q222,336 256,316 Q290,336 324,292 Q290,276 256,282 Q222,276 188,292 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M206,216 Q232,244 256,232 Q280,244 306,216 Q280,206 256,212 Q232,206 206,216 Z" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Elegant elongated siren head + cascading hair bangs
            f'<ellipse cx="256" cy="156" rx="54" ry="50" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M198,144 C208,94 256,82 314,144 Q282,118 256,130 Q230,118 198,144 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            cel_highlight(242, 108, 22, 8, -16, 0.3),
            # Pearl tiara + twin 5-point sea-star hair clips!
            f'<polygon points="256,74 264,94 284,96 268,108 274,126 256,116 238,126 244,108 228,96 248,94" fill="{eye}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<circle cx="196" cy="146" r="11" fill="{c1}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="316" cy="146" r="11" fill="{c1}" stroke="{S}" stroke-width="4.5"/>',
            # Serene dreamy eyes + pink nose & gentle singing smile
            *cute_eyes(232, 280, 158, r=11.5, iris=c2, sclera="#ffffff"),
            f'<ellipse cx="256" cy="174" rx="8" ry="6" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<path d="M244,188 Q256,198 268,188" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 731:  # Pikipek: perky little black-and-white woodpecker with spiky red crown crest & sharp beak
        s += [
            # Forked dark woodpecker tail feathers
            f'<path d="M294,328 L374,368 L346,378 L382,402 L308,372 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Perky bird talons
            f'<path d="M226,370 L216,408 L198,414 M216,408 L228,416" fill="none" stroke="{S}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M276,370 L282,408 L268,416 M282,408 L298,414" fill="none" stroke="{S}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>',
            # Sleek perched bird torso + crisp white scalloped belly
            f'<path d="M188,248 C176,312 204,376 260,378 C314,376 336,318 320,256 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M196,264 C192,316 212,366 254,370 C282,368 294,324 282,270 Z" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            # Folded layered black wing with crisp white feather stripe
            f'<path d="M254,254 C308,248 354,284 344,334 C314,344 274,330 256,294 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M278,284 L334,296 M282,306 L332,316" stroke="{c3}" stroke-width="6.5" stroke-linecap="round"/>',
            cel_shadow("M336,288 C346,318 326,338 292,334 C314,324 328,308 332,288 Z", 0.2),
            # Iconic spiky swept-back crimson woodpecker head crest!
            f'<path d="M214,142 C236,96 296,86 346,118 L314,132 L348,154 L302,158 L322,180 L264,174 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            cel_highlight(264, 114, 24, 9, -12, 0.28),
            # Round woodpecker head + crisp white cheek-bib patch
            f'<circle cx="242" cy="196" r="64" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M186,204 C188,244 224,260 264,252 C288,242 296,216 280,198 C256,212 214,212 186,204 Z" fill="{c3}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            # Sharp conical wood-drilling beak pointing left!
            f'<path d="M186,188 L112,202 L188,224 Z" fill="#64748b" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M134,202 L186,208" stroke="{S}" stroke-width="4" stroke-linecap="round"/>',
            # Bright alert sky-blue woodpecker eyes
            *cute_eyes(218, 266, 188, r=12.5, iris=eye, sclera="#ffffff"),
        ]
        return s

    if dex == 732:  # Trumbeak: sassy mid-size toucan-woodpecker with curved banded orange beak & spiky red crest
        s += [
            # Forked dark tail feathers
            f'<path d="M304,324 L392,356 L362,374 L398,396 L316,374 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Sturdy talons gripping perch
            f'<path d="M228,370 L218,410 L200,416 M218,410 L232,418" fill="none" stroke="#64748b" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M282,370 L290,410 L274,418 M290,410 L306,416" fill="none" stroke="#64748b" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>',
            # Sleek black body + crisp white tuxedo belly
            f'<path d="M192,238 C178,308 206,376 264,378 C320,376 342,316 326,248 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M198,256 C192,312 214,366 258,370 C288,366 298,320 284,264 Z" fill="{eye}" stroke="{S}" stroke-width="5"/>',
            # Layered scalloped wing with pale feather bars
            f'<path d="M256,248 C318,242 366,282 356,338 C322,348 278,332 258,290 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M282,282 L344,296 M286,306 L340,318" stroke="#64748b" stroke-width="6" stroke-linecap="round"/>',
            # Swept spiky red crest
            f'<path d="M236,132 C264,88 320,86 364,122 L330,136 L354,158 L296,162 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Sleek bird head + white cheek bib
            f'<ellipse cx="256" cy="186" rx="64" ry="58" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M204,196 C206,232 238,246 274,238 C294,230 302,208 288,192 C266,204 226,204 204,196 Z" fill="{eye}" stroke="{S}" stroke-width="5"/>',
            cel_highlight(248, 144, 22, 9, -18, 0.25),
            # Iconic large curved banded toucan-horn beak!
            f'<path d="M198,162 C142,158 102,184 96,218 C134,224 172,222 204,212 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M148,166 C144,186 144,204 148,220" fill="none" stroke="{S}" stroke-width="8"/>',
            f'<path d="M114,190 C110,202 108,210 108,218" fill="none" stroke="{c3}" stroke-width="9" stroke-linecap="round"/>',
            f'<path d="M108,208 Q154,204 200,200" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
            # Sassy alert eyes with bright ring
            f'<circle cx="234" cy="182" r="17" fill="#facc15" stroke="{S}" stroke-width="4"/>',
            *cute_eyes(234, 276, 182, r=11.0, iris="#0f172a", sclera="#ffffff"),
        ]
        return s

    if dex == 733:  # Toucannon: grumpy majestic tropical toucan with huge heated multi-banded sunset beak!
        s += [
            # Long broad fanned black tail feathers
            f'<path d="M312,324 L404,352 L378,374 L412,398 L322,380 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Chunky blue-gray toucan feet gripping solidly
            f'<path d="M236,374 L224,414 L204,420 M224,414 L238,422" fill="none" stroke="#64748b" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M292,374 L300,414 L282,422 M300,414 L318,420" fill="none" stroke="#64748b" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>',
            # Sturdy black toucan body + bright white throat/chest
            f'<path d="M204,228 C186,304 214,380 274,382 C334,380 356,312 338,240 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M208,236 C202,292 222,334 264,334 C294,330 306,294 294,242 Z" fill="#f8fafc" stroke="{S}" stroke-width="5.5"/>',
            # Swept sculpted black wing with dark steel highlights
            f'<path d="M268,248 C334,240 384,284 374,344 C338,354 290,336 268,292 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M294,284 L360,298 M298,308 L356,320" stroke="#475569" stroke-width="6.5" stroke-linecap="round"/>',
            cel_shadow("M366,294 C374,324 352,344 316,342 C340,330 356,314 362,294 Z", 0.22),
            # Sleek scowling toucan head
            f'<ellipse cx="272" cy="184" rx="64" ry="56" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M222,196 C222,228 252,240 286,232 C308,224 314,202 298,188 C276,202 240,202 222,196 Z" fill="#f8fafc" stroke="{S}" stroke-width="5"/>',
            cel_highlight(274, 144, 24, 9, -12, 0.24),
            # MASSIVE iconic multi-banded heated toucan beak (3 vibrant color bands + dark tip)!
            f'<path d="M224,146 C152,138 90,166 78,224 C124,234 176,232 226,216 Z" fill="{eye}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M186,146 C140,148 92,174 78,224 C114,232 152,230 184,224 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<path d="M142,158 C110,172 86,194 78,224 C104,230 126,228 140,226 Z" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<path d="M100,192 C88,202 82,212 78,224 C90,226 100,226 108,224 Z" fill="{c1}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M90,210 Q158,202 222,198" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
            cel_highlight(164, 162, 34, 8, -14, 0.34),
            # Stern scowling grumpy toucan eye with cyan/blue eye-ring!
            f'<circle cx="256" cy="180" r="19" fill="#38bdf8" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="256" cy="180" r="11" fill="#ffffff" stroke="{S}" stroke-width="3.5"/>',
            f'<circle cx="254" cy="182" r="6" fill="{S}"/>',
            f'<circle cx="251" cy="179" r="2.5" fill="#ffffff"/>',
            f'<path d="M234,166 L278,176" stroke="{S}" stroke-width="8" stroke-linecap="round"/>',
        ]
        return s

    if dex == 734:  # Yungoos: low-slung ferocious patrolling mongoose with long yellow/pink dorsal stripe & fangs
        s += [
            # Long fluffy tail streaming back with bright dorsal stripe
            f'<path d="M324,302 C384,296 426,262 422,226 C394,242 362,258 318,270 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M332,276 C374,268 406,248 422,226 C400,234 368,248 326,264 Z" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            # Four crouched patrolling mongoose legs
            f'<path d="M162,334 L150,392 L182,394 L190,340 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M208,342 L202,396 L232,396 L236,346 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M286,340 L282,396 L312,396 L314,340 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M326,334 L336,392 L366,390 L352,334 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Long low-slung mongoose torso + cream belly
            f'<path d="M156,276 C192,246 312,246 356,282 C368,314 352,350 308,352 L192,350 C154,344 144,306 156,276 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M188,334 Q256,356 322,334 C312,352 284,358 256,358 C226,358 198,352 188,334 Z" fill="{c3}"/>',
            # Iconic spiky bright yellow/pink dorsal fur stripe running down back!
            f'<path d="M196,256 L228,236 L248,256 L280,238 L298,258 L334,250 L348,278 L210,276 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            cel_shadow("M352,286 C364,316 346,348 308,350 C332,338 344,314 344,286 Z", 0.18),
            # Rounded mongoose ears
            f'<circle cx="144" cy="212" r="20" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="222" cy="206" r="20" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            # Fierce lunging mongoose head + iconic swept-forward spiky pompadour!
            f'<ellipse cx="176" cy="252" rx="68" ry="52" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M116,232 C122,188 168,176 226,204 L204,218 L228,232 L176,226 L146,244 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            cel_highlight(164, 200, 22, 8, -16, 0.3),
            # Open snarling muzzle + sharp white fangs + angry eyes
            f'<path d="M112,262 Q156,250 198,266 C192,296 156,304 120,290 Z" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M124,274 Q158,288 188,274" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
            f'<polygon points="132,276 138,292 146,278" fill="#ffffff" stroke="{S}" stroke-width="3"/>',
            f'<polygon points="168,278 176,292 182,276" fill="#ffffff" stroke="{S}" stroke-width="3"/>',
            *fierce_eyes(148, 198, 246, w=26, h=14, iris=eye, sclera="#ffffff"),
            f'<ellipse cx="122" cy="262" rx="9" ry="7" fill="#f472b6" stroke="{S}" stroke-width="4"/>',
        ]
        return s

    if dex == 735:  # Gumshoos: upright stoic detective mongoose with voluminous swept pompadour & clasped paws
        s += [
            # Thick grounded detective mongoose tail behind
            f'<path d="M294,358 C356,368 402,344 408,302 C382,318 346,326 300,322 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Sturdy planted feet
            f'<ellipse cx="212" cy="402" rx="34" ry="18" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="300" cy="402" rx="34" ry="18" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            # Tall upright detective-trenchcoat torso + cream belly-coat
            f'<path d="M188,218 C168,286 178,386 226,396 L286,396 C334,386 344,286 324,218 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M214,238 C206,294 214,368 256,378 C298,368 306,294 298,238 Z" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            cel_shadow("M318,226 C338,290 326,378 286,392 C310,374 322,304 312,226 Z", 0.18),
            # Paws resting sternly on hips in detective stakeout pose!
            f'<path d="M190,248 C154,264 152,308 186,324 L208,308 C192,298 192,276 202,266 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M322,248 C358,264 360,308 326,324 L304,308 C320,298 320,276 310,266 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Fluffy detective collar ruff
            f'<path d="M192,216 Q226,244 256,232 Q286,244 320,216 L306,248 Q256,262 206,248 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Rounded ears peeking out
            f'<circle cx="186" cy="158" r="20" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="326" cy="158" r="20" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            # Stern detective head + voluminous iconic swept-over blonde/pink pompadour crest!
            f'<ellipse cx="256" cy="176" rx="68" ry="56" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M174,162 C164,104 226,76 306,96 C348,108 364,142 346,168 L314,154 L328,176 C284,158 228,156 174,162 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_highlight(248, 108, 34, 11, -10, 0.32),
            # Stoic stern squinting eyes + cream muzzle whiskers + serious frown
            *fierce_eyes(228, 284, 174, w=28, h=12, iris=eye, sclera="#ffffff"),
            f'<path d="M214,194 Q256,184 298,194 C294,222 276,230 256,230 C236,230 218,222 214,194 Z" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="196" rx="10" ry="7" fill="#f472b6" stroke="{S}" stroke-width="4"/>',
            f'<path d="M232,216 Q256,208 280,216" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 736:  # Grubbin: plump segmented grub larva with huge orange armored head & jagged scissor mandibles
        s += [
            # Rear yellow-tipped grub tail segment
            f'<ellipse cx="364" cy="316" rx="44" ry="38" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M358,284 C382,290 398,308 394,334" fill="none" stroke="{S}" stroke-width="5" opacity="0.35" stroke-linecap="round"/>',
            # Plump segmented white larva body segments (overlapping cleanly!)
            f'<ellipse cx="316" cy="306" rx="54" ry="52" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="258" cy="296" rx="58" ry="56" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            # Tiny stubby grub legs underneath
            f'<ellipse cx="236" cy="352" rx="14" ry="18" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="274" cy="356" rx="14" ry="18" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="312" cy="354" rx="14" ry="16" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            cel_shadow("M346,326 C332,350 288,358 240,348 C286,348 326,342 346,326 Z", 0.16),
            cel_highlight(264, 258, 28, 12, -16, 0.34),
            # Massive jagged yellow scissor-pincer mandibles jutting forward!
            f'<path d="M168,266 C116,252 84,268 78,298 L108,294 L100,312 L144,306 L166,294 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M166,304 C122,316 96,338 98,366 L128,352 L134,368 L168,342 L180,322 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Large armored orange beetle-larva head plate
            f'<path d="M156,238 C164,196 224,188 248,224 C264,258 258,318 228,342 C188,352 152,326 150,282 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M164,234 Q202,216 238,242" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
            cel_highlight(192, 220, 22, 10, -24, 0.32),
            # Cute dark glossy grub eyes + cheek armor ridge
            *cute_eyes(184, 226, 266, r=12.0, iris=eye, sclera="#ffffff"),
            f'<path d="M174,302 Q204,316 230,302" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 737:  # Charjabug: iconic rectangular battery-bus cocoon with accordion armor plates, glowing cyan square eyes & pincer chevrons
        s += [
            # Stubby dark battery-tread feet underneath
            f'<rect x="134" y="346" width="38" height="24" rx="10" fill="#1e293b" stroke="{S}" stroke-width="6.5"/>',
            f'<rect x="218" y="348" width="42" height="24" rx="10" fill="#1e293b" stroke="{S}" stroke-width="6.5"/>',
            f'<rect x="306" y="348" width="42" height="24" rx="10" fill="#1e293b" stroke="{S}" stroke-width="6.5"/>',
            f'<rect x="374" y="344" width="34" height="22" rx="10" fill="#1e293b" stroke="{S}" stroke-width="6.5"/>',
            # Main boxy battery-bus armored chassis (rear + middle + front layered accordion shells)
            f'<path d="M108,214 C108,186 132,168 166,168 L368,168 C402,168 422,188 422,222 L422,312 C422,340 400,356 368,356 L156,356 C122,356 108,336 108,308 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Accordion segmented armor bands across back
            f'<path d="M236,168 L236,356 M304,168 L304,356 M366,170 L366,354" stroke="{c2}" stroke-width="16"/>',
            f'<path d="M236,168 L236,356 M304,168 L304,356 M366,170 L366,354" stroke="{S}" stroke-width="6"/>',
            # Side glowing yellow battery-cell indicator vents
            f'<rect x="256" y="214" width="32" height="22" rx="6" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<rect x="322" y="214" width="30" height="22" rx="6" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<rect x="256" y="254" width="32" height="58" rx="8" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<rect x="322" y="254" width="30" height="58" rx="8" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            cel_shadow("M116,326 L416,326 C414,344 396,354 368,354 L156,354 C132,354 118,342 116,326 Z", 0.2),
            cel_highlight(248, 186, 86, 10, 0, 0.3),
            # Front dark recessed battery faceplate
            f'<rect x="116" y="198" width="106" height="132" rx="18" fill="#1e293b" stroke="{S}" stroke-width="7"/>',
            # Iconic glowing rectangular cyan pixel-visor eyes!
            f'<rect x="128" y="220" width="32" height="28" rx="5" fill="{eye}" stroke="{S}" stroke-width="4.5"/>',
            f'<rect x="176" y="220" width="32" height="28" rx="5" fill="{eye}" stroke="{S}" stroke-width="4.5"/>',
            f'<rect x="134" y="224" width="12" height="8" rx="2" fill="#ffffff" opacity="0.65"/>',
            f'<rect x="182" y="224" width="12" height="8" rx="2" fill="#ffffff" opacity="0.65"/>',
            # Iconic twin yellow jagged chevron pincer-jaws on front grill!
            f'<polygon points="120,264 156,288 120,318 148,318 168,288 148,264" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="216,264 180,288 216,318 188,318 168,288 188,264" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Top ridge plate
            f'<path d="M132,168 L152,146 L214,146 L230,168 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 738:  # Vikavolt: sleek railgun stag-beetle with massive forward-sweeping electric jaws & jet wings
        s += [
            # Twin swept-back translucent glowing cyan jet-insect wings
            f'<path d="M232,208 C176,128 96,106 86,158 C116,192 172,226 226,246 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round" opacity="0.9"/>',
            f'<path d="M280,208 C336,128 416,106 426,158 C396,192 340,226 286,246 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round" opacity="0.9"/>',
            f'<path d="M116,148 L216,218 M396,148 L296,218" stroke="#ffffff" stroke-width="5" opacity="0.45" stroke-linecap="round"/>',
            # Secondary lower angular carapace wings
            f'<path d="M214,254 L118,224 L144,284 L216,294 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M298,254 L394,224 L368,284 L296,294 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Pointed armored tail stinger-abdomen at back
            f'<path d="M220,256 L256,374 L292,256 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M234,296 L278,296 M242,328 L270,328" stroke="{c2}" stroke-width="7" stroke-linecap="round"/>',
            # Sleek angular armored railgun thorax
            f'<polygon points="256,142 322,196 306,274 256,304 206,274 190,196" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="256,162 292,198 256,246 220,198" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            cel_shadow("M318,198 L302,272 L256,300 L282,254 L296,198 Z", 0.2),
            cel_highlight(242, 184, 24, 9, -20, 0.3),
            # MASSIVE iconic forward-sweeping twin RAILGUN MANDIBLES with jagged inner electric conductors!
            f'<path d="M206,220 C142,248 112,324 146,418 L184,404 L168,366 L194,358 L178,322 L206,306 L220,256 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M306,220 C370,248 400,324 366,418 L328,404 L344,366 L318,358 L334,322 L306,306 L292,256 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Glowing electric conductor rails lining inner jaws!
            f'<path d="M168,396 L186,356 L176,320 L206,296" fill="none" stroke="{c2}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M344,396 L326,356 L336,320 L306,296" fill="none" stroke="{c2}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>',
            # Electric arc spark jumping between railgun jaws!
            f'<path d="M196,358 L228,348 L244,366 L268,346 L284,364 L316,358" fill="none" stroke="{c3}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>',
            # Fierce angular crimson cyber-beetle eyes!
            *fierce_eyes(228, 284, 232, w=32, h=16, iris=eye, sclera="#fef08a"),
        ]
        return s

    if dex == 739:  # Crabrawler: cocky purple boxing-crab with HUGE inflated boxing-glove pincers & black-eye scowl!
        s += [
            # Four planted crab legs in boxer stance
            f'<path d="M198,334 L144,376 L158,404 L208,362 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M222,346 L196,408 L222,414 L244,358 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M314,334 L368,376 L354,404 L304,362 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M290,346 L316,408 L290,414 L268,358 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Armored crab forearms holding boxing gloves up high
            f'<path d="M192,276 L138,256 L146,298 L200,312 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M320,276 L374,256 L366,298 L312,312 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Round spiky royal-purple crab body
            f'<ellipse cx="256" cy="290" rx="76" ry="72" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_shadow("M326,266 C336,312 308,358 256,360 C294,348 318,314 320,266 Z", 0.2),
            # Iconic jagged golden-yellow hair-crest spikes on top of head!
            f'<polygon points="204,228 192,174 232,208 256,156 280,208 320,174 308,228" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # HUGE iconic inflated boxing-glove crab pincers held in fighting guard!
            f'<path d="M138,162 C90,164 74,218 92,262 C110,294 162,292 178,254 C190,224 176,162 138,162 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M150,214 C168,202 184,218 176,242" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
            f'<path d="M104,244 Q138,262 170,248" fill="none" stroke="{c3}" stroke-width="8" stroke-linecap="round"/>',
            cel_highlight(122, 192, 18, 10, -28, 0.34),
            f'<path d="M374,162 C422,164 438,218 420,262 C402,294 350,292 334,254 C322,224 336,162 374,162 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M362,214 C344,202 328,218 336,242" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
            f'<path d="M408,244 Q374,262 342,248" fill="none" stroke="{c3}" stroke-width="8" stroke-linecap="round"/>',
            cel_highlight(368, 192, 18, 10, -24, 0.34),
            # Cocky boxer face: one swollen black-eye patch + one fierce glaring eye + toothy grin!
            f'<circle cx="226" cy="276" r="22" fill="#312e81" stroke="{S}" stroke-width="5"/>',
            f'<path d="M214,276 L238,278" stroke="#ffffff" stroke-width="6" stroke-linecap="round"/>',
            f'<ellipse cx="286" cy="276" rx="16" ry="18" fill="#ffffff" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="284" cy="278" r="8" fill="{eye}"/>',
            f'<circle cx="280" cy="274" r="3" fill="#ffffff"/>',
            f'<path d="M268,260 L306,268" stroke="{S}" stroke-width="6.5" stroke-linecap="round"/>',
            f'<path d="M226,316 Q256,336 286,314" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
            f'<polygon points="236,318 244,332 252,322" fill="#ffffff" stroke="{S}" stroke-width="3"/>',
            f'<polygon points="264,322 272,332 280,316" fill="#ffffff" stroke="{S}" stroke-width="3"/>',
        ]
        return s

    if dex == 740:  # Crabominable: hulking shaggy snow-white yeti-crab with massive spiked icy-claw boxing fists
        s += [
            # Heavy shaggy yeti legs planted wide
            f'<path d="M188,332 L166,412 L226,416 L240,348 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M324,332 L346,412 L286,416 L272,348 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M174,404 L218,408 M294,408 L338,404" stroke="{c2}" stroke-width="9" stroke-linecap="round"/>',
            # Hulking domed shaggy snow-white yeti fur coat torso + tall crown!
            f'<path d="M152,226 C158,128 202,92 256,92 C310,92 354,128 360,226 L372,318 L336,348 L296,332 L256,356 L216,332 L176,348 L140,318 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_shadow("M352,216 L368,314 L334,344 L296,328 C326,304 344,264 344,216 Z", 0.16),
            cel_highlight(232, 124, 30, 14, -22, 0.34),
            # MASSIVE hanging spiked crab-claw yeti boxing gauntlets!
            f'<path d="M162,214 C104,228 84,296 96,364 C114,394 166,396 184,356 C192,318 184,266 176,232 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M104,316 C92,354 114,392 152,388 C176,384 186,356 178,324 Z" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<polygon points="94,284 70,294 94,308" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<polygon points="92,334 68,348 96,358" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M350,214 C408,228 428,296 416,364 C398,394 346,396 328,356 C320,318 328,266 336,232 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M408,316 C420,354 398,392 360,388 C336,384 326,356 334,324 Z" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<polygon points="418,284 442,294 418,308" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<polygon points="420,334 444,348 416,358" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            # Iconic icy-blue armored yeti-crab face mask + tufted yellow eyebrows + goofy buck teeth!
            f'<path d="M196,192 C196,156 226,144 256,144 C286,144 316,156 316,192 C318,236 290,262 256,262 C222,262 194,236 196,192 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="196,170 182,138 228,158 256,126 284,158 330,138 316,170" fill="{eye}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            *cute_eyes(228, 284, 196, r=12.0, iris="#1e293b", sclera="#ffffff"),
            f'<path d="M214,228 Q256,248 298,228" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
            f'<rect x="234" y="232" width="16" height="18" rx="3" fill="#ffffff" stroke="{S}" stroke-width="4"/>',
            f'<rect x="262" y="232" width="16" height="18" rx="3" fill="#ffffff" stroke="{S}" stroke-width="4"/>',
        ]
        return s

    if dex == 741:  # Oricorio (Baile Style): flamboyant flamenco dancer bird with dramatic ruffled skirt & wing fans
        s += [
            # Dramatic layered flamenco ruffled tail-skirt fanning wide at bottom!
            f'<path d="M174,284 C118,318 104,376 144,398 Q182,374 208,402 Q256,376 304,402 Q330,374 368,398 C408,376 394,318 338,284 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M148,378 Q186,358 214,382 Q256,356 298,382 Q326,358 364,378" fill="none" stroke="{c3}" stroke-width="7" stroke-linecap="round"/>',
            # Graceful dancer legs poised en pointe
            f'<path d="M234,376 L224,424 M224,424 L208,432 M224,424 L236,434" fill="none" stroke="{c2}" stroke-width="8" stroke-linecap="round"/>',
            f'<path d="M278,376 L292,420 M292,420 L278,430 M292,420 L308,426" fill="none" stroke="{c2}" stroke-width="8" stroke-linecap="round"/>',
            # Sweeping flamenco fan-wings raised dramatically mid-twirl!
            f'<path d="M214,242 C142,202 86,232 94,288 C126,306 168,298 210,276 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M108,266 L186,262 M118,284 L192,274" stroke="{c2}" stroke-width="5.5" stroke-linecap="round"/>',
            f'<path d="M298,242 C370,202 426,232 418,288 C386,306 344,298 302,276 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M404,266 L326,262 M394,284 L320,274" stroke="{c2}" stroke-width="5.5" stroke-linecap="round"/>',
            # Slender arched dark dancer torso & ruffled crimson hip-peplum
            f'<path d="M224,202 C210,248 216,294 256,306 C296,294 302,248 288,202 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M196,286 Q226,326 256,308 Q286,326 316,286 Q286,272 256,278 Q226,272 196,286 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Flamboyant twin flamenco crown plumes sweeping back
            f'<path d="M242,126 C214,76 166,76 160,116 C188,126 218,136 242,148 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M270,126 C298,76 346,76 352,116 C324,126 294,136 270,148 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Elegant bird head + passionate eyes + sharp golden-curved beak
            f'<ellipse cx="256" cy="166" rx="52" ry="46" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            cel_highlight(242, 134, 18, 8, -18, 0.28),
            *fierce_eyes(232, 280, 164, w=26, h=14, iris=eye, sclera="#ffffff"),
            f'<path d="M246,178 L266,178 L256,204 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="236" r="10" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
        ]
        return s

    if dex == 742:  # Cutiefly: adorable hovering yellow bee-fly puffball with big fairy wings & long proboscis
        s += [
            # Twin oversized fluttering translucent teardrop fairy wings raised high!
            f'<path d="M226,222 C164,110 88,108 100,184 C112,238 176,258 226,254 Z" fill="#f8fafc" stroke="{S}" stroke-width="7.5" stroke-linejoin="round" opacity="0.92"/>',
            f'<path d="M286,222 C348,110 424,108 412,184 C400,238 336,258 286,254 Z" fill="#f8fafc" stroke="{S}" stroke-width="7.5" stroke-linejoin="round" opacity="0.92"/>',
            f'<path d="M132,164 Q174,186 214,228 M380,164 Q338,186 298,228" fill="none" stroke="{c2}" stroke-width="5" opacity="0.7" stroke-linecap="round"/>',
            # Cute dark brown tufted ear-antennae
            f'<path d="M214,212 C194,164 218,146 238,186 Z" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M298,212 C318,164 294,146 274,186 Z" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Four delicate dangling spider-like brown feet below body
            f'<path d="M218,334 L194,394 M238,342 L226,404 M274,342 L286,404 M294,334 L318,394" stroke="{c3}" stroke-width="9" stroke-linecap="round"/>',
            f'<path d="M218,334 L194,394 M238,342 L226,404 M274,342 L286,404 M294,334 L318,394" stroke="{S}" stroke-width="3.5" stroke-linecap="round" opacity="0.45"/>',
            # Plump fuzzy bee-fly puffball body with fluffy edge scallops!
            f'<path d="M174,274 C168,218 208,184 256,184 C304,184 344,218 338,274 C334,328 298,354 256,354 C214,354 178,328 174,274 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Soft honey shading crescent & specular fluff highlight
            f'<path d="M192,312 Q256,350 320,312 C308,340 284,352 256,352 C228,352 204,340 192,312 Z" fill="{c2}" opacity="0.72"/>',
            cel_shadow("M332,248 C342,304 308,350 256,352 C296,340 324,302 326,248 Z", 0.14),
            cel_highlight(224, 214, 28, 12, -22, 0.36),
            # Iconic delicate needle-like bee-fly proboscis snout!
            f'<path d="M244,274 L256,318 L268,274 Z" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Huge adorable glossy black bead eyes + rosy cheeks
            *dot_eyes(214, 298, 260, r=14.5, color=eye),
            f'<ellipse cx="192" cy="284" rx="14" ry="8" fill="#f472b6" opacity="0.45"/>',
            f'<ellipse cx="320" cy="284" rx="14" ry="8" fill="#f472b6" opacity="0.45"/>',
        ]
        return s

    if dex == 743:  # Ribombee: dainty fairy bee-fly wearing a cozy draped brown scarf & large scalloped fairy wings!
        s += [
            # Large ornate scalloped translucent fairy wings behind
            f'<path d="M228,218 C154,114 78,128 96,204 C76,244 108,288 162,282 C188,278 214,264 232,252 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M284,218 C358,114 434,128 416,204 C436,244 404,288 350,282 C324,278 298,264 280,252 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M126,184 Q176,202 220,234 M386,184 Q336,202 292,234" fill="none" stroke="{c1}" stroke-width="5" stroke-linecap="round"/>',
            # Dainty legs & cute pointed fairy boots
            f'<path d="M234,344 L224,404 L210,414 M278,344 L288,404 L302,414" fill="none" stroke="{c2}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>',
            # Petite sunny-yellow fairy torso
            f'<path d="M214,254 C204,302 216,356 256,362 C296,356 308,302 298,254 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_shadow("M294,262 C302,306 290,350 256,358 C280,346 290,310 288,262 Z", 0.16),
            # Iconic draped cozy wool SCARF wrapped around neck with two long flowing ends!
            f'<path d="M196,232 Q256,268 316,232 L322,268 Q256,298 190,268 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M196,262 C174,298 164,348 182,388 L216,374 C208,340 212,302 222,272 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M316,262 C338,298 348,348 330,388 L296,374 C304,340 300,302 290,272 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Fluffy tufted brown ear-antennae
            f'<path d="M214,158 C184,114 212,92 238,136 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M298,158 C328,114 300,92 274,136 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Round dainty yellow head + cute pointed nose + big sweet anime eyes
            f'<ellipse cx="256" cy="186" rx="64" ry="56" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            cel_highlight(236, 152, 22, 10, -22, 0.34),
            *cute_eyes(226, 286, 184, r=13.5, iris=eye, sclera="#ffffff", blush="#f472b6"),
            f'<polygon points="250,196 262,196 256,214" fill="{c2}" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            f'<path d="M244,220 Q256,228 268,220" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 744:  # Rockruff: adorable energetic rock-puppy with pebble-studded cream ruff & pointed ears
        s += [
            # Fluffy curled cream-tipped puppy tail wagging high!
            f'<path d="M318,308 C374,296 410,248 386,204 C362,216 350,246 312,276 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M360,236 C376,220 388,208 386,204 C402,226 394,254 374,270 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            # Four sturdy puppy paws with cream socks
            f'<path d="M174,332 L162,402 L196,404 L204,340 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M218,340 L214,406 L246,406 L248,344 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M286,338 L286,404 L318,404 L316,338 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M322,332 L334,400 L364,398 L348,332 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<ellipse cx="178" cy="396" rx="18" ry="10" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<ellipse cx="230" cy="398" rx="18" ry="10" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<ellipse cx="302" cy="396" rx="18" ry="10" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<ellipse cx="348" cy="392" rx="18" ry="10" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            # Compact puppy torso
            f'<path d="M176,266 C206,246 306,248 340,284 C354,316 334,352 290,354 L204,352 C172,344 162,298 176,266 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_shadow("M336,286 C350,318 330,350 288,352 C314,340 328,314 328,286 Z", 0.16),
            # Iconic fluffy cream neck ruff studded with sharp rocky pebbles!
            f'<path d="M148,248 Q174,296 212,286 Q248,308 278,274 Q264,234 212,232 Q166,232 148,248 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="168,266 154,290 182,288" fill="{c3}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<polygon points="204,274 196,302 222,294" fill="{c3}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<polygon points="242,272 244,298 266,284" fill="{c3}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            # Tall alert dark-tipped puppy ears!
            f'<path d="M156,178 L128,98 L194,142 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M142,138 L128,98 L164,122 Z" fill="{c3}"/>',
            f'<path d="M254,178 L284,98 L216,142 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M268,138 L284,98 L246,122 Z" fill="{c3}"/>',
            # Adorable round puppy head + cream muzzle + bright sky-blue eyes!
            f'<ellipse cx="206" cy="192" rx="68" ry="60" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M156,204 Q206,188 256,204 C254,238 232,250 206,250 C180,250 158,238 156,204 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            cel_highlight(184, 154, 22, 10, -22, 0.3),
            *cute_eyes(180, 232, 188, r=13.5, iris=eye, sclera="#ffffff"),
            f'<ellipse cx="206" cy="208" rx="9" ry="7" fill="#f472b6" stroke="{S}" stroke-width="4"/>',
            f'<path d="M192,222 Q206,234 220,222" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 745:  # Lycanroc (Midday Form): noble swift rock-wolf with jagged stone-spiked white mane!
        s += [
            # Bushy wolf tail streaming proudly behind
            f'<path d="M328,288 C394,274 426,216 404,166 C378,190 364,230 322,258 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Muscular agile canine legs planted proudly
            f'<path d="M174,316 L154,412 L188,414 L206,330 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M218,324 L212,416 L246,416 L248,334 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M292,320 L294,414 L328,414 L322,324 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M332,312 L352,410 L384,406 L356,310 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="170" cy="406" rx="20" ry="10" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<ellipse cx="228" cy="408" rx="20" ry="10" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<ellipse cx="310" cy="406" rx="20" ry="10" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<ellipse cx="368" cy="400" rx="20" ry="10" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            # Lithe noble wolf torso + white belly
            f'<path d="M174,252 C216,232 314,234 354,270 C366,302 346,338 302,340 L204,336 C172,328 160,286 174,252 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M196,318 Q258,342 322,318 C312,338 286,344 256,344 C226,344 204,338 196,318 Z" fill="{c2}"/>',
            cel_shadow("M348,274 C362,306 342,336 300,338 C326,326 340,302 340,274 Z", 0.18),
            # Iconic dramatic jagged snow-white stone-spiked WOLF MANE!
            f'<path d="M138,242 L116,210 L152,202 L144,166 L186,184 L224,162 L262,194 L296,214 L274,254 L292,282 L246,288 L226,316 L192,292 L152,296 L160,264 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Four protruding sharp rocky fang-spikes embedded in the white mane!
            f'<polygon points="154,218 118,196 144,242" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="244,216 286,192 262,240" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="172,268 144,306 190,288" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="236,268 272,302 222,294" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Tall sharp dark-tipped wolf ears + proud wolf head
            f'<path d="M158,158 L138,78 L194,126 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M242,158 L266,78 L206,126 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M148,162 C158,124 238,124 248,162 C254,198 228,224 198,224 C168,224 142,198 148,162 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M168,192 L198,224 L228,192 Z" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            cel_highlight(182, 142, 20, 8, -22, 0.28),
            *fierce_eyes(174, 222, 168, w=28, h=15, iris=eye, sclera="#ffffff"),
            f'<polygon points="192,196 204,196 198,204" fill="{S}"/>',
        ]
        return s

    if dex == 746:  # Wishiwashi (Solo Form): teeny wide-eyed glossy teardrop sardine fish with huge glistening eyes!
        s += [
            # Forked translucent sky-blue caudal tail fin sweeping gracefully right
            f'<path d="M324,256 C366,222 414,192 426,214 C412,242 402,256 382,264 C402,272 412,286 426,314 C414,336 366,306 324,272 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M342,264 L398,234 M342,264 L398,294" stroke="#ffffff" stroke-width="4.5" opacity="0.5" stroke-linecap="round"/>',
            # Delicate dorsal & ventral fish fins
            f'<path d="M226,196 C252,146 296,144 308,198 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M242,326 C264,366 304,364 310,322 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Sleek streamlined pearlescent teardrop sardine body
            f'<path d="M98,264 C118,200 184,182 264,196 C306,204 334,234 344,264 C334,294 306,324 264,332 C184,346 118,328 98,264 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Signature silver-blue dorsal saddle + dark navy tail-base stripes!
            f'<path d="M168,196 C214,186 276,192 318,224 C296,246 238,248 186,232 Z" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<path d="M294,218 C318,230 336,248 342,264 C336,280 318,298 294,310 C306,286 306,242 294,218 Z" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="268" cy="264" r="14" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            cel_shadow("M334,274 C314,312 264,336 184,334 C244,328 298,308 334,274 Z", 0.14),
            cel_highlight(196, 214, 34, 10, -14, 0.36),
            # Delicate side pectoral fin
            f'<path d="M214,284 C236,306 258,314 274,298 C258,284 238,278 214,284 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # HUGE glistening watery worried anime eye (signature Solo Wishiwashi charm!)
            f'<circle cx="164" cy="256" r="34" fill="#ffffff" stroke="{S}" stroke-width="6.5"/>',
            f'<circle cx="162" cy="258" r="24" fill="{eye}"/>',
            f'<circle cx="160" cy="260" r="11" fill="{S}"/>',
            f'<circle cx="148" cy="244" r="9" fill="#ffffff"/>',
            f'<circle cx="174" cy="272" r="5" fill="#ffffff" opacity="0.9"/>',
            # Cute tiny worried "o" fish mouth
            f'<ellipse cx="114" cy="280" rx="8" ry="6" fill="#f472b6" stroke="{S}" stroke-width="4.5"/>',
        ]
        return s

    if dex == 747:  # Mareanie: spiky crown-of-thorns sea-urchin jellyfish with draped purple tentacle-hood & fierce grin
        s += [
            # Rear spiky draping purple crown-of-thorns tentacles fanning wide!
            f'<path d="M168,266 C112,302 96,356 122,396 L158,366 L186,314 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M344,266 C400,302 416,356 390,396 L354,366 L326,314 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M206,306 L176,412 L214,386 L232,324 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M306,306 L336,412 L298,386 L280,324 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Inner cyan urchin body peeking from beneath the spiky jester hood
            f'<ellipse cx="256" cy="304" rx="76" ry="74" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_shadow("M328,284 C336,334 304,376 256,376 C294,366 320,330 322,284 Z", 0.18),
            # Iconic towering spiky crown-of-thorns hood + central crest spike!
            f'<path d="M236,162 L256,82 L276,162 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M166,222 C164,158 214,132 256,132 C298,132 348,158 346,222 L384,324 L334,308 L314,254 L286,274 L256,238 L226,274 L198,254 L178,308 L128,324 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Signature lemon-yellow toxic spine tips & spikes!
            f'<polygon points="248,112 256,82 264,112" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<polygon points="154,186 116,154 170,164" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="358,186 396,154 342,164" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="134,296 128,324 156,312" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<polygon points="378,296 384,324 356,312" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            cel_highlight(232, 166, 26, 10, -20, 0.3),
            # Mischievous dark-cyan eyes + jagged spiky grin peeking inside hood!
            *fierce_eyes(228, 284, 304, w=28, h=16, iris=eye, sclera="#ffffff"),
            f'<path d="M226,334 L240,344 L256,332 L272,344 L286,334" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 748:  # Toxapex: towering armored starfish-dome fortress studded with hot-pink spikes & eerie inner body!
        s += [
            # Rear armored starfish bunker-dome legs spreading wide
            f'<path d="M174,234 C94,258 76,348 92,412 L152,398 C154,344 166,296 196,262 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M338,234 C418,258 436,348 420,412 L360,398 C358,344 346,296 316,262 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Dark fortress interior recess housing Toxapex's eerie purple body
            f'<path d="M156,264 C156,336 172,392 256,396 C340,392 356,336 356,264 Z" fill="#1e1b4b" stroke="{S}" stroke-width="7"/>',
            # Eerie purple inner body perched inside the bunker
            f'<ellipse cx="256" cy="316" rx="58" ry="62" fill="{c2}" stroke="{S}" stroke-width="7.5"/>',
            # Front armored curved cyan fortress tentacle-arches framing the inner face!
            f'<path d="M224,202 C142,226 118,324 148,418 L202,414 C182,348 192,278 238,238 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M288,202 C370,226 394,324 364,418 L310,414 C330,348 320,278 274,238 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Towering three-pronged spiky purple crown atop the dome!
            f'<path d="M204,218 L184,126 L232,174 L256,88 L280,174 L328,126 L308,218 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(246, 134, 16, 8, -24, 0.3),
            # Iconic big hot-pink/yellow toxic armor spikes studding the legs!
            f'<polygon points="118,292 86,278 112,318" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="104,352 72,356 106,378" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="394,292 426,278 400,318" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="408,352 440,356 406,378" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="154,328 124,336 154,356" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<polygon points="358,328 388,336 358,356" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="170" cy="274" r="10" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="342" cy="274" r="10" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            # Glowing menacing eyes & jagged mouth inside fortress!
            *fierce_eyes(232, 280, 306, w=28, h=15, iris=eye, sclera="#ffffff"),
            f'<path d="M232,336 L244,344 L256,334 L268,344 L280,336" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 749:  # Mudbray: sturdy adorable mud-donkey foal with tall ears, spiky mane & thick dripping mud boots
        s += [
            # Tufted donkey tail swishing right
            f'<path d="M332,294 C374,296 400,324 396,358 L374,350 C376,328 358,314 330,312 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Four sturdy donkey legs coated in thick dripping DARK MUD BOOTS!
            f'<path d="M174,324 L164,404 L200,404 L208,328 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M222,330 L218,408 L252,408 L254,332 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M286,328 L286,406 L320,406 L318,328 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M324,322 L334,402 L368,402 L352,322 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Thick dripping mud cuffs coating all four hooves!
            f'<path d="M162,366 Q182,356 202,368 L202,408 L160,408 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M216,368 Q236,358 254,370 L254,412 L214,412 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M284,366 Q302,356 322,368 L322,410 L282,410 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M330,364 Q350,354 368,366 L370,406 L330,406 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Stocky chestnut donkey torso + pale belly patch
            f'<path d="M168,262 C202,240 314,242 350,276 C364,308 346,342 302,344 L196,342 C164,334 154,292 168,262 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_shadow("M346,280 C358,312 340,340 300,342 C324,330 338,308 338,280 Z", 0.16),
            # Spiky dark tufted mane along neck crest
            f'<polygon points="196,178 232,164 226,194 264,188 252,220 284,224 256,254 202,248" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Iconic HUGE tall donkey ears!
            f'<path d="M164,174 C132,116 146,72 174,84 C194,104 196,144 188,176 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M166,158 C152,126 156,98 172,102 C182,116 184,142 178,162 Z" fill="{c3}"/>',
            f'<path d="M214,172 C226,112 260,76 276,94 C280,122 256,158 232,182 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M224,158 C236,126 254,104 264,112 C264,130 248,152 232,168 Z" fill="{c3}"/>',
            # Cute stocky donkey head + tan muzzle + sweet gentle eyes
            f'<ellipse cx="182" cy="212" rx="64" ry="54" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M116,226 C116,204 148,196 176,208 C184,234 170,256 144,256 C122,256 114,242 116,226 Z" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            cel_highlight(182, 174, 22, 9, -20, 0.28),
            *cute_eyes(156, 206, 206, r=12.0, iris=eye, sclera="#ffffff"),
            f'<circle cx="134" cy="224" r="4.5" fill="{S}"/>',
            f'<path d="M126,242 Q146,252 166,242" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 750:  # Mudsdale: colossal Clydesdale draft horse with braided crimson dreads & massive mud-armored hooves!
        s += [
            # Massive heavy braided crimson dreadlock tail banded with mud!
            f'<path d="M334,264 C394,266 426,314 416,386 L372,382 C376,336 364,302 332,296 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M372,326 L416,322 M372,354 L416,352" stroke="{c3}" stroke-width="11" stroke-linecap="round"/>',
            # Four colossal Clydesdale legs encased in massive dripping mud armor!
            f'<path d="M168,308 L148,412 L202,414 L210,320 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M220,316 L214,418 L266,418 L264,324 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M294,312 L296,416 L346,416 L334,314 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Massive flared mud-armored Clydesdale fetlocks/hooves!
            f'<path d="M144,354 Q174,338 206,356 L212,418 L138,418 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M210,358 Q240,342 270,360 L274,422 L206,422 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M290,356 Q320,340 350,358 L354,420 L286,420 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Massive muscular draft-horse body & arched powerful neck
            f'<path d="M158,236 C200,214 318,216 358,256 C372,296 352,338 302,340 L196,338 C158,328 144,278 158,236 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M158,254 L144,158 C154,132 192,126 218,148 L244,242 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_shadow("M352,262 C366,298 346,336 300,338 C328,326 344,298 344,262 Z", 0.2),
            # Iconic dramatic braided crimson-red dreadlock mane cascading down neck!
            f'<path d="M196,126 C244,122 276,162 288,224 L254,234 L258,258 L226,246 L216,184 L184,154 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M222,164 L264,158 M234,196 L278,192 M242,224 L282,220" stroke="{c3}" stroke-width="9" stroke-linecap="round"/>',
            # Tall proud horse ears + noble angular draft-horse head & blaze!
            f'<polygon points="154,138 146,84 180,122" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="196,134 214,82 224,126" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M100,194 C104,152 146,124 198,136 C214,156 206,192 178,208 L116,216 C102,214 98,204 100,194 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M100,192 L134,182 L130,214 L106,214 Z" fill="#fef3c7" stroke="{S}" stroke-width="4.5"/>',
            f'<path d="M158,128 C178,112 204,116 214,136 L174,146 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            cel_highlight(158, 150, 20, 8, -22, 0.28),
            # Fierce resolute horse eye & strong jaw
            *fierce_eyes(156, 194, 166, w=24, h=13, iris=eye, sclera="#ffffff"),
        ]
        return s

    if dex == 751:  # Dewpider: quirky water-bubble spider with translucent bubble helmet & striped lime/navy body!
        s += [
            # Six delicate striped spider legs radiating cleanly on both sides!
            f'<path d="M206,294 L126,258 L96,312" fill="none" stroke="{c2}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M206,294 L126,258 L96,312" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round" opacity="0.45"/>',
            f'<path d="M208,318 L124,322 L106,386" fill="none" stroke="{c2}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M218,338 L158,368 L148,416" fill="none" stroke="{c3}" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M306,294 L386,258 L416,312" fill="none" stroke="{c2}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M306,294 L386,258 L416,312" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round" opacity="0.45"/>',
            f'<path d="M304,318 L388,322 L406,386" fill="none" stroke="{c2}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M294,338 L354,368 L364,416" fill="none" stroke="{c3}" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"/>',
            # Plump striped spider abdomen behind
            f'<ellipse cx="256" cy="322" rx="68" ry="58" fill="{c2}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M196,314 Q256,336 316,314 M206,342 Q256,360 306,342" fill="none" stroke="{c3}" stroke-width="9" stroke-linecap="round"/>',
            cel_shadow("M320,306 C328,346 296,378 256,378 C290,368 312,340 314,306 Z", 0.18),
            # Small spider head + glowing yellow cross-visor eyes INSIDE the water bubble!
            f'<ellipse cx="256" cy="216" rx="52" ry="44" fill="{c3}" stroke="{S}" stroke-width="7.5"/>',
            f'<path d="M234,244 L244,264 L256,248 L268,264 L278,244" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            # Bright glowing yellow spider visor-eyes + forehead bar
            f'<ellipse cx="234" cy="212" rx="13" ry="11" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            f'<ellipse cx="278" cy="212" rx="13" ry="11" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="231" cy="209" r="3.5" fill="#ffffff"/>',
            f'<circle cx="275" cy="209" r="3.5" fill="#ffffff"/>',
            f'<path d="M244,186 L268,186" stroke="{eye}" stroke-width="7" stroke-linecap="round"/>',
            # Iconic LARGE glossy translucent water-bubble helmet encasing the head!
            f'<circle cx="256" cy="204" r="88" fill="{c1}" fill-opacity="0.46" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="204" r="78" fill="none" stroke="#ffffff" stroke-width="5" opacity="0.55"/>',
            cel_highlight(218, 152, 28, 14, -30, 0.56),
            f'<circle cx="304" cy="158" r="9" fill="#ffffff" opacity="0.65"/>',
        ]
        return s

    if dex == 752:  # Araquanid: towering alien diving-bell arachnid with massive bubble helmet & 6 water-knuckle legs!
        s += [
            # Six towering angular alien spider legs with bulbous glowing water-knuckle joints!
            f'<path d="M204,254 L112,188 L82,318" fill="none" stroke="{c3}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M208,284 L114,274 L98,408" fill="none" stroke="{c3}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M220,312 L156,336 L146,426" fill="none" stroke="{c3}" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M308,254 L400,188 L430,318" fill="none" stroke="{c3}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M304,284 L398,274 L414,408" fill="none" stroke="{c3}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M292,312 L356,336 L366,426" fill="none" stroke="{c3}" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"/>',
            # Bulbous glowing water-droplet knuckle joints on every leg knee!
            f'<circle cx="112" cy="188" r="17" fill="{c1}" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="114" cy="274" r="16" fill="{c1}" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="156" cy="336" r="15" fill="{c1}" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="400" cy="188" r="17" fill="{c1}" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="398" cy="274" r="16" fill="{c1}" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="356" cy="336" r="15" fill="{c1}" stroke="{S}" stroke-width="5.5"/>',
            # Sleek striped dark armored alien thorax & glowing abdomen
            f'<path d="M202,254 C194,306 214,358 256,368 C298,358 318,306 310,254 Z" fill="{c3}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M214,292 Q256,316 298,292 M222,324 Q256,344 290,324" fill="none" stroke="{c2}" stroke-width="9" stroke-linecap="round"/>',
            # Narrow alien head + sharp green mandible fangs + triple glowing yellow visor-eyes inside bubble!
            f'<path d="M206,184 C208,136 256,120 306,184 C308,228 286,252 256,252 C226,252 204,228 206,184 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="222,238 236,274 250,244" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<polygon points="290,238 276,274 262,244" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            *fierce_eyes(232, 280, 198, w=28, h=14, iris=eye, sclera=eye),
            f'<polygon points="256,154 268,176 244,176" fill="{eye}" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            # MASSIVE glowing domed water-helmet encasing head & shoulders!
            f'<path d="M168,214 C164,122 206,84 256,84 C306,84 348,122 344,214 C338,256 298,274 256,274 C214,274 174,256 168,214 Z" fill="{c1}" fill-opacity="0.44" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(218, 128, 30, 14, -26, 0.54),
            f'<circle cx="306" cy="136" r="10" fill="#ffffff" opacity="0.65"/>',
        ]
        return s

    if dex == 753:  # Fomantis: cute pink-and-green orchid mantis with tall leafy antennae, poncho skirt & scythe arms
        s += [
            # Tall curved leafy green sickle-antennae crowning head!
            f'<path d="M226,144 C194,86 154,84 156,126 C178,136 202,150 222,166 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M286,144 C318,86 358,84 356,126 C334,136 310,150 290,166 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M174,114 Q202,126 218,148 M338,114 Q310,126 294,148" fill="none" stroke="{c3}" stroke-width="4.5" stroke-linecap="round"/>',
            # Cute tiny green mantis feet peeking beneath leaf poncho
            f'<ellipse cx="228" cy="396" rx="18" ry="12" fill="{c2}" stroke="{S}" stroke-width="6.5"/>',
            f'<ellipse cx="284" cy="396" rx="18" ry="12" fill="{c2}" stroke="{S}" stroke-width="6.5"/>',
            # Petite pink mantis torso + iconic flared leafy green poncho skirt!
            f'<path d="M224,254 L208,376 Q256,396 304,376 L288,254 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M196,294 Q224,368 256,348 Q288,368 316,294 L334,358 Q296,386 256,374 Q216,386 178,358 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M198,252 Q256,284 314,252 L322,286 Q256,314 190,286 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Raised emerald-green leafy praying-mantis scythe arms!
            f'<path d="M206,272 C154,264 120,236 116,194 C144,198 164,218 182,244 C194,250 206,256 216,262 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M306,272 C358,264 392,236 396,194 C368,198 348,218 330,244 C318,250 306,256 296,262 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M128,208 L166,242 M384,208 L346,242" stroke="{c3}" stroke-width="5" stroke-linecap="round"/>',
            # Adorable round pastel-pink head + leaf-bud tuft
            f'<ellipse cx="256" cy="198" rx="64" ry="58" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            cel_shadow("M316,184 C322,226 294,254 256,254 C288,244 308,218 310,184 Z", 0.14),
            cel_highlight(232, 162, 22, 10, -22, 0.34),
            # Big sweet glossy dark oval eyes + cute smile
            *cute_eyes(228, 284, 200, r=13.5, iris=eye, sclera="#ffffff", blush="#ec4899"),
            f'<path d="M244,224 Q256,236 268,224" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 754:  # Lurantis: elegant high-fashion orchid-mantis duelist with striped culottes & huge pink petal scythes!
        s += [
            # Twin sweeping striped petal-antennae streaming majestically behind crown!
            f'<path d="M236,126 C188,68 122,74 114,122 C148,136 196,144 232,154 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M276,126 C324,68 390,74 398,122 C364,136 316,144 280,154 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M144,104 L212,134 M368,104 L300,134" stroke="{c2}" stroke-width="6" stroke-linecap="round"/>',
            # Iconic puffed pink-and-white striped ruffled petal-trousers / culottes!
            f'<path d="M214,284 C172,306 164,376 192,418 L244,418 L250,336 L256,336 L262,336 L268,418 L320,418 C348,376 340,306 298,284 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Crisp orchid-pink vertical culotte stripes!
            f'<path d="M196,304 C184,344 192,384 206,416 M226,306 L224,416 M286,306 L288,416 M316,304 C328,344 320,384 306,416" fill="none" stroke="{c1}" stroke-width="11" stroke-linecap="round"/>',
            f'<path d="M196,304 C184,344 192,384 206,416 M226,306 L224,416 M286,306 L288,416 M316,304 C328,344 320,384 306,416" fill="none" stroke="{S}" stroke-width="3" opacity="0.35"/>',
            # Slender emerald-green waist sash & elegant white bodice
            f'<path d="M224,202 L212,286 L300,286 L288,202 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M206,272 Q256,302 306,272 L298,304 Q256,324 214,304 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M210,208 Q256,238 302,208 L292,238 Q256,256 220,238 Z" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # DRAMATIC HUGE curved orchid-pink PETAL SCYTHE BLADES held gracefully!
            f'<path d="M214,224 C146,196 92,234 78,308 C118,322 162,302 192,268 L216,248 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M98,290 C128,274 162,256 196,238" fill="none" stroke="{c2}" stroke-width="7" stroke-linecap="round"/>',
            f'<path d="M298,224 C366,196 420,234 434,308 C394,322 350,302 320,268 L296,248 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M414,290 C384,274 350,256 316,238" fill="none" stroke="{c2}" stroke-width="7" stroke-linecap="round"/>',
            cel_highlight(126, 248, 22, 8, -32, 0.34),
            cel_highlight(386, 248, 22, 8, 32, 0.34),
            # Regal sleek orchid head + fierce confident pink eyes!
            f'<ellipse cx="256" cy="164" rx="52" ry="48" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M212,172 Q256,196 300,172 C292,202 276,214 256,214 C236,214 220,202 212,172 Z" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            cel_highlight(242, 134, 18, 8, -18, 0.32),
            *fierce_eyes(232, 280, 166, w=26, h=14, iris=eye, sclera="#ffffff"),
            f'<path d="M246,190 Q256,198 266,190" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 755:  # Morelull: adorable glowing triple-mushroom forest sprite on slender white stalk!
        s += [
            # Slender curved side stems holding two glowing satellite mushroom caps!
            f'<path d="M232,268 C184,244 156,218 148,184" fill="none" stroke="{c2}" stroke-width="18" stroke-linecap="round"/>',
            f'<path d="M232,268 C184,244 156,218 148,184" fill="none" stroke="{S}" stroke-width="6.5" stroke-linecap="round" opacity="0.35"/>',
            f'<path d="M280,268 C328,244 356,218 364,184" fill="none" stroke="{c2}" stroke-width="18" stroke-linecap="round"/>',
            f'<path d="M280,268 C328,244 356,218 364,184" fill="none" stroke="{S}" stroke-width="6.5" stroke-linecap="round" opacity="0.35"/>',
            # Left & Right glowing satellite mushroom caps with bioluminescent spots!
            f'<path d="M98,196 C100,144 134,126 158,136 C188,148 202,178 192,204 Q146,218 98,196 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="136" cy="166" r="11" fill="{c3}" opacity="0.9"/>',
            f'<circle cx="168" cy="176" r="8" fill="{c3}" opacity="0.9"/>',
            f'<path d="M414,196 C412,144 378,126 354,136 C324,148 310,178 320,204 Q366,218 414,196 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="376" cy="166" r="11" fill="{c3}" opacity="0.9"/>',
            f'<circle cx="344" cy="176" r="8" fill="{c3}" opacity="0.9"/>',
            # Cute tiny white root-feet at base of stem
            f'<path d="M234,374 C216,396 200,404 218,412 C234,414 246,404 254,390 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M278,374 C296,396 312,404 294,412 C278,414 266,404 258,390 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Slender pale-white mushroom-stalk body with cute face
            f'<path d="M214,224 C202,286 208,358 232,386 L280,386 C304,358 310,286 298,224 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_shadow("M292,232 C304,288 298,352 278,382 C292,356 296,294 286,232 Z", 0.14),
            # Main central glowing mushroom cap perched high on head!
            f'<path d="M174,186 C176,108 218,86 256,86 C294,86 336,108 338,186 Q256,222 174,186 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M192,190 Q256,216 320,190 Q256,198 192,190 Z" fill="{c3}" opacity="0.85"/>',
            f'<circle cx="222" cy="134" r="14" fill="{c3}" stroke="{S}" stroke-width="3.5"/>',
            f'<circle cx="288" cy="130" r="16" fill="{c3}" stroke="{S}" stroke-width="3.5"/>',
            f'<circle cx="256" cy="162" r="11" fill="{c3}" stroke="{S}" stroke-width="3.5"/>',
            cel_highlight(232, 114, 24, 10, -20, 0.36),
            # Sweet shy dot eyes & tiny smile on the stalk!
            *dot_eyes(236, 276, 294, r=9.5, color=eye),
            f'<path d="M248,314 Q256,322 264,314" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 756:  # Shiinotic: whimsical eerie glowing mushroom-fairy with huge domed spotted umbrella cap!
        s += [
            # Slender white stalk legs & root-feet
            f'<path d="M232,352 L222,414 L204,422 M280,352 L290,414 L308,422" fill="none" stroke="{c2}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M232,352 L222,414 L204,422 M280,352 L290,414 L308,422" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round" opacity="0.4"/>',
            # Slender white fairy torso wearing ruffled pastel mushroom-gill skirt!
            f'<path d="M214,228 L194,358 Q226,382 256,368 Q286,382 318,358 L298,228 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M204,336 Q230,368 256,352 Q282,368 308,336" fill="none" stroke="{c1}" stroke-width="8" stroke-linecap="round"/>',
            # Long slender mystical spore-fingered arms gesturing outward!
            f'<path d="M216,258 C166,266 132,298 118,334 L144,344 C156,318 182,294 218,284 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M296,258 C346,266 380,298 394,334 L368,344 C356,318 330,294 294,284 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<circle cx="122" cy="342" r="10" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="390" cy="342" r="10" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            # Pleated glowing underside of the huge umbrella mushroom cap!
            f'<ellipse cx="256" cy="212" rx="146" ry="38" fill="{c3}" stroke="{S}" stroke-width="7.5"/>',
            f'<path d="M132,216 L256,204 L380,216 M168,234 L256,208 L344,234" stroke="{S}" stroke-width="3.5" opacity="0.35"/>',
            # HUGE iconic domed pastel-pink umbrella mushroom cap studded with luminous spots!
            f'<path d="M98,208 C104,104 176,74 256,74 C336,74 408,104 414,208 Q336,184 256,188 Q176,184 98,208 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<circle cx="174" cy="146" r="18" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="256" cy="116" r="22" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="338" cy="146" r="18" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="212" cy="170" r="12" fill="{c3}" stroke="{S}" stroke-width="3.5"/>',
            f'<circle cx="300" cy="170" r="12" fill="{c3}" stroke="{S}" stroke-width="3.5"/>',
            cel_highlight(214, 108, 32, 12, -22, 0.34),
            # Eerie hypnotizing face peeking beneath the glowing umbrella cap!
            f'<ellipse cx="256" cy="248" rx="46" ry="36" fill="{c2}" stroke="{S}" stroke-width="6.5"/>',
            *cute_eyes(236, 276, 246, r=10.5, iris=eye, sclera="#ffffff"),
            f'<path d="M236,266 Q256,280 276,266" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 757:  # Salandit: sneaky crouching bandit-salamander with bandana mask & glowing volcanic back markings!
        s += [
            # Long undulating salamander tail sweeping up right with volcanic base mark
            f'<path d="M322,316 C382,318 424,274 414,224 C392,248 370,278 320,288 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="326,294 358,278 348,308" fill="{c2}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            # Four low sneaky clawed lizard legs
            f'<path d="M174,326 L146,388 L178,392 L202,338 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M214,334 L198,396 L228,396 L240,340 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M294,332 L302,396 L332,394 L322,332 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M332,324 L356,386 L384,380 L356,320 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Sleek crouching charcoal/white salamander torso
            f'<path d="M168,266 C206,238 308,242 350,284 C362,314 342,348 296,350 L204,346 C172,338 158,298 168,266 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Iconic glowing volcanic orange-and-red triangle/band markings down its back!
            f'<polygon points="224,256 268,248 250,294" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="274,256 322,268 294,306" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            cel_shadow("M346,288 C358,318 338,346 296,348 C322,336 336,314 338,288 Z", 0.2),
            # Sleek horned bandit-salamander head with black bandana face-mask!
            f'<path d="M126,214 C140,164 214,158 242,196 C254,228 234,264 188,268 L128,256 C114,248 118,228 126,214 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Iconic dark bandit face-bandana mask + trailing bandana crest horns!
            f'<path d="M214,174 L268,148 L244,190 L276,184 L236,212 Z" fill="#1e293b" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M134,198 Q186,182 238,202 L228,236 Q184,224 132,232 Z" fill="#0f172a" stroke="{S}" stroke-width="5"/>',
            cel_highlight(176, 174, 20, 8, -22, 0.28),
            # Sharp mischievous glowing yellow eyes + cheeky fanged smirk!
            *fierce_eyes(156, 208, 214, w=28, h=15, iris=eye, sclera=eye),
            f'<path d="M138,246 Q172,260 206,246" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
            f'<polygon points="150,248 156,258 162,250" fill="#ffffff"/>',
        ]
        return s

    if dex == 758:  # Salazzle: lithe alluring venom-queen salamander with neon magenta chest markings & curling whip-tail!
        s += [
            # Long graceful curling whip-tail with neon toxic stripe sweeping high!
            f'<path d="M294,352 C376,368 432,306 414,226 C398,176 356,162 342,192 C368,198 384,226 376,268 C368,308 336,326 294,322 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M376,268 C386,234 380,208 358,194" fill="none" stroke="{c2}" stroke-width="8" stroke-linecap="round"/>',
            # Slender poised reptilian legs
            f'<path d="M216,328 L186,412 L218,416 L246,342 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M278,328 L302,412 L332,408 L300,334 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Lithe curvaceous venom-queen torso with iconic glowing MAGENTA & VIOLET jagged chest flame markings!
            f'<path d="M216,204 C202,248 202,312 224,356 L290,356 C312,312 312,248 298,204 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M226,224 L256,256 L286,224 L276,294 L256,268 L236,294 Z" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<path d="M232,304 L256,336 L280,304 L256,292 Z" fill="{c3}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            cel_shadow("M296,214 C310,256 306,314 286,352 C298,314 302,262 290,214 Z", 0.2),
            # Dainty clawed arms posed sassily on hip & raised!
            f'<path d="M218,224 C168,242 156,288 192,316 L212,298 C192,284 194,262 222,250 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M294,224 C338,214 366,184 358,154 L334,166 C334,186 318,202 292,208 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Swept-back twin royal salamander head-crests!
            f'<path d="M236,134 L182,92 L212,148 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M276,134 L330,92 L300,148 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Sleek angular viper-salamander head + seductive half-lidded eyes + purple accents!
            f'<path d="M204,162 C210,122 302,122 308,162 C308,196 284,218 256,218 C228,218 204,196 204,162 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M216,144 L256,162 L296,144" fill="none" stroke="{c2}" stroke-width="7" stroke-linecap="round"/>',
            cel_highlight(242, 134, 18, 7, -18, 0.28),
            *fierce_eyes(232, 280, 168, w=28, h=14, iris=c2, sclera=eye),
            f'<path d="M240,196 Q256,206 272,196" fill="none" stroke="{c2}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 759:  # Stufful: adorable plush red-panda cub with white headband tuft, striped tail & white plush toy TAG!
        s += [
            # Fluffy pink-and-black striped tail + iconic WHITE FABRIC PLUSH TOY TAG underneath!
            f'<path d="M326,304 C378,292 414,254 402,216 C378,224 354,252 318,274 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M356,258 L374,282 M380,234 L396,256" stroke="{c3}" stroke-width="9" stroke-linecap="round"/>',
            # Iconic tiny white stuffed-animal tag sticking out under tail!
            f'<polygon points="348,314 388,334 378,354 338,334" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<line x1="354" y1="330" x2="374" y2="340" stroke="{S}" stroke-width="3" opacity="0.45"/>',
            # Four stubby charcoal-black plush legs
            f'<path d="M174,334 L168,398 L204,398 L210,338 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M222,340 L220,402 L254,402 L256,342 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M286,338 L286,400 L320,400 L318,338 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M324,332 L332,396 L364,394 L350,330 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Plump two-tone plush body (pink top + black lower belly)
            f'<path d="M168,266 C196,240 314,242 350,278 C362,310 344,348 298,350 L200,348 C166,340 156,298 168,266 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M172,308 Q256,326 350,308 C346,336 324,350 298,350 L200,348 C178,342 170,326 172,308 Z" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            # Cute round white-inner bear ears
            f'<circle cx="144" cy="176" r="28" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="146" cy="178" r="15" fill="{c1}"/>',
            f'<circle cx="266" cy="176" r="28" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="264" cy="178" r="15" fill="{c1}"/>',
            # Adorable round plush cub head + iconic fluffy WHITE HEADBAND across forehead!
            f'<ellipse cx="206" cy="224" rx="74" ry="64" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M138,202 Q206,158 274,202 L268,224 Q206,184 144,224 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            cel_highlight(190, 184, 24, 9, -18, 0.36),
            # Cute plush white muzzle + tiny dark nose + button eyes!
            f'<ellipse cx="206" cy="252" rx="34" ry="24" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            f'<ellipse cx="206" cy="244" rx="10" ry="7" fill="{S}"/>',
            f'<path d="M192,262 Q206,272 220,262" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
            *dot_eyes(172, 240, 232, r=10.5, color=eye),
        ]
        return s

    if dex == 760:  # Bewear: towering deceptively-cute bone-crushing bear with wide hugging arms & white headband!
        s += [
            # Fluffy striped bear tail peeking behind
            f'<path d="M312,356 C366,368 408,342 406,304 C382,312 356,322 316,322 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M348,344 L362,318 M376,336 L388,312" stroke="{c2}" stroke-width="9" stroke-linecap="round"/>',
            # Thick sturdy charcoal-black bear legs with pink paw-pads
            f'<path d="M188,348 L178,418 L234,420 L242,354 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M324,348 L334,418 L278,420 L270,354 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Towering huge charcoal-black bear torso!
            f'<path d="M168,216 C152,286 164,376 218,386 L294,386 C348,376 360,286 344,216 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_shadow("M338,224 C354,292 342,368 294,382 C324,364 338,300 330,224 Z", 0.22),
            # Iconic WIDE OUTSTRETCHED HUGGING BEAR ARMS tipped with bright pink/gold paws!
            f'<path d="M174,234 C112,216 74,242 84,284 C98,310 144,308 178,284 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M84,248 C72,268 82,298 112,302 L126,246 C106,240 92,242 84,248 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M338,234 C400,216 438,242 428,284 C414,310 368,308 334,284 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M428,248 C440,268 430,298 400,302 L386,246 C406,240 420,242 428,248 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Round pink bear ears
            f'<circle cx="192" cy="122" r="28" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="194" cy="124" r="14" fill="{c2}"/>',
            f'<circle cx="320" cy="122" r="28" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="318" cy="124" r="14" fill="{c2}"/>',
            # Round bright pink bear head + iconic fluffy WHITE HEADBAND crest + blank cute stare!
            f'<ellipse cx="256" cy="176" rx="78" ry="66" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M180,158 Q256,110 332,158 L324,182 Q256,138 188,182 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            cel_highlight(236, 134, 24, 9, -16, 0.38),
            # Cute white snout + dark nose + deceptive blank bead eyes!
            f'<ellipse cx="256" cy="206" rx="34" ry="22" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            f'<ellipse cx="256" cy="198" rx="11" ry="7.5" fill="{S}"/>',
            f'<path d="M242,216 Q256,226 270,216" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
            *dot_eyes(218, 294, 186, r=10.5, color=eye),
        ]
        return s

    if dex == 761:  # Bounsweet: bouncy round mangosteen berry sprite with leafy 4-point calyx hat & golden stem!
        s += [
            # Cute tiny bouncing pink nub-feet at bottom
            f'<ellipse cx="222" cy="382" rx="22" ry="16" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            f'<ellipse cx="290" cy="382" rx="22" ry="16" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            # Plump spherical rosy-magenta mangosteen fruit body!
            f'<circle cx="256" cy="278" r="108" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            # Iconic creamy-white scalloped lower belly-petal rim!
            f'<path d="M158,312 Q184,294 208,318 Q232,296 256,320 Q280,296 304,318 Q328,294 354,312 C338,362 300,386 256,386 C212,386 174,362 158,312 Z" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            cel_shadow("M358,248 C370,312 332,378 256,384 C308,370 344,320 348,248 Z", 0.16),
            cel_highlight(214, 224, 28, 14, -26, 0.34),
            # Iconic bouncy golden stem-stalk + 4-pointed lush emerald-green CALYX LEAF CROWN!
            f'<path d="M256,168 C258,128 282,102 304,110 C292,126 276,144 274,170 Z" fill="{eye}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M256,176 C214,142 146,148 124,188 C164,202 204,204 238,194 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M256,176 C298,142 366,148 388,188 C348,202 308,204 274,194 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M256,174 C226,184 202,210 198,236 C226,226 244,212 256,196 C268,212 286,226 314,236 C310,210 286,184 256,174 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M156,178 L236,184 M356,178 L276,184" stroke="{S}" stroke-width="4" opacity="0.4" stroke-linecap="round"/>',
            # Cheerful big sunny-yellow eyes with cute eyelashes + sweet happy mouth!
            *cute_eyes(216, 296, 266, r=15.0, iris=eye, sclera="#ffffff"),
            f'<path d="M244,292 Q256,304 268,292" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 762:  # Steenee: peppy twirling mangosteen-dancer with puffed magenta bloomer skirt & twin green leaf pigtails!
        s += [
            # Twin long bouncing emerald-green leaf-pigtails sweeping out dramatically!
            f'<path d="M206,154 C140,148 94,198 96,262 C132,262 164,238 192,198 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M306,154 C372,148 418,198 416,262 C380,262 348,238 320,198 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M122,236 Q156,214 188,180 M390,236 Q356,214 324,180" fill="none" stroke="{S}" stroke-width="4.5" opacity="0.4" stroke-linecap="round"/>',
            # Dainty kicking dancer legs & magenta boots!
            f'<path d="M228,334 L214,406 L192,414 L234,418 L248,342 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M284,334 L318,396 L342,390 L310,414 L270,342 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Iconic puffed pleated magenta mangosteen bloomer-skirt!
            f'<path d="M188,284 C172,334 198,366 256,368 C314,366 340,334 324,284 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M214,296 L218,358 M256,296 L256,364 M298,296 L294,358" stroke="{S}" stroke-width="4.5" opacity="0.38" stroke-linecap="round"/>',
            # Petite crisp white dancer torso + playful arms
            f'<path d="M222,222 L212,292 L300,292 L290,222 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M218,238 C178,248 164,274 176,292 C192,290 210,276 220,262 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M294,238 C334,248 348,274 336,292 C320,290 302,276 292,262 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Scalloped white waist-petal frill
            f'<path d="M196,282 Q226,314 256,296 Q286,314 316,282 Q286,272 256,278 Q226,272 196,282 Z" fill="{c1}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Round white head + green calyx bangs + golden stem-button!
            f'<circle cx="256" cy="176" r="58" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M196,164 C204,114 256,104 316,164 Q282,140 256,156 Q230,140 196,164 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M248,118 C248,92 268,84 278,96 C272,108 264,114 264,122 Z" fill="{eye}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            cel_highlight(236, 134, 20, 8, -20, 0.34),
            # Cheerful sunny-yellow anime eyes + happy wink-smile!
            *cute_eyes(230, 282, 180, r=13.0, iris=eye, sclera="#ffffff", blush=c2),
            f'<path d="M242,204 Q256,216 270,204" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 763:  # Tsareena: regal kicking mangosteen-queen with floor-length leafy hair, royal crown & knee-high boots!
        s += [
            # Dramatic cascading floor-length leafy emerald/purple royal hair sweeping behind!
            f'<path d="M196,136 C122,164 102,282 118,386 L166,368 L174,398 L224,358 L256,386 L288,358 L338,398 L346,368 L394,386 C410,282 390,164 316,136 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M142,264 L164,356 M370,264 L348,356" stroke="{S}" stroke-width="4.5" opacity="0.35" stroke-linecap="round"/>',
            # Iconic tall knee-high regal magenta/purple boots in dynamic kicking queen stance!
            f'<path d="M222,306 L210,422 L248,424 L256,316 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M276,306 L338,392 L374,376 L310,298 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M214,344 L252,344 M296,342 L328,324" stroke="{c3}" stroke-width="6.5" stroke-linecap="round"/>',
            # Puffy scalloped regal magenta/purple hip-shorts + slender white bodice!
            f'<path d="M198,266 C186,312 212,334 256,334 C300,334 326,312 314,266 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M226,192 L218,274 L294,274 L286,192 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M216,262 Q236,294 256,278 Q276,294 296,262 Z" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Haughty arms resting on hips
            f'<path d="M224,206 C188,224 184,262 212,276 L224,262 C208,252 210,234 226,224 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M288,206 C324,224 328,262 300,276 L288,262 C304,252 302,234 286,224 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Regal head + sweeping leafy bangs covering one eye!
            f'<ellipse cx="256" cy="154" rx="50" ry="46" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M204,142 C214,98 298,98 308,142 C296,174 274,186 254,154 C236,164 216,158 204,142 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Iconic 4-pointed GOLDEN ROYAL CALYX CROWN perched atop head!
            f'<polygon points="222,114 214,70 242,96 256,58 270,96 298,70 290,114" fill="{eye}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            cel_highlight(248, 92, 16, 6, -14, 0.42),
            # Fierce haughty queen eye + confident smirk!
            *fierce_eyes(232, 276, 158, w=26, h=14, iris=eye, sclera="#ffffff"),
            f'<path d="M244,180 Q256,188 268,178" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 764:  # Comfey: floating Hawaiian tropical flower-lei sprite with circular vine ring packed with blossoms!
        s += [
            # Full sweeping circular tropical vine-lei loop!
            f'<circle cx="256" cy="274" r="126" fill="none" stroke="{S}" stroke-width="28"/>',
            f'<circle cx="256" cy="274" r="126" fill="none" stroke="{c1}" stroke-width="15"/>',
            # Lush leaves sprouting along the circular vine
            f'<ellipse cx="144" cy="222" rx="22" ry="11" transform="rotate(-38 144 222)" fill="{c1}" stroke="{S}" stroke-width="5.5"/>',
            f'<ellipse cx="368" cy="222" rx="22" ry="11" transform="rotate(38 368 222)" fill="{c1}" stroke="{S}" stroke-width="5.5"/>',
            f'<ellipse cx="176" cy="378" rx="22" ry="11" transform="rotate(36 176 378)" fill="{c1}" stroke="{S}" stroke-width="5.5"/>',
            f'<ellipse cx="336" cy="378" rx="22" ry="11" transform="rotate(-36 336 378)" fill="{c1}" stroke="{S}" stroke-width="5.5"/>',
            # Vibrant alternating Hawaiian plumeria & hibiscus blossoms ringing the entire lei!
            # Bottom center pink blossom
            f'<path d="M256,368 C272,354 294,370 280,392 C298,408 276,430 256,414 C236,430 214,408 232,392 C218,370 240,354 256,368 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="394" r="10" fill="{c3}" stroke="{S}" stroke-width="3.5"/>',
            # Left yellow blossom
            f'<path d="M134,252 C150,238 172,254 158,276 C176,292 154,314 134,298 C114,314 92,292 110,276 C96,254 118,238 134,252 Z" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<circle cx="134" cy="278" r="10" fill="#ffffff" stroke="{S}" stroke-width="3.5"/>',
            # Right yellow blossom
            f'<path d="M378,252 C394,238 416,254 402,276 C420,292 398,314 378,298 C358,314 336,292 354,276 C340,254 362,238 378,252 Z" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<circle cx="378" cy="278" r="10" fill="#ffffff" stroke="{S}" stroke-width="3.5"/>',
            # Lower-left crisp white plumeria blossom
            f'<path d="M168,334 C182,322 200,336 188,354 C202,368 184,386 168,374 C152,386 134,368 148,354 C136,336 154,322 168,334 Z" fill="#f8fafc" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<circle cx="168" cy="356" r="8" fill="{c2}" stroke="{S}" stroke-width="3"/>',
            # Lower-right crisp white plumeria blossom
            f'<path d="M344,334 C358,322 376,336 364,354 C378,368 360,386 344,374 C328,386 310,368 324,354 C312,336 330,322 344,334 Z" fill="#f8fafc" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<circle cx="344" cy="356" r="8" fill="{c2}" stroke="{S}" stroke-width="3"/>',
            # Upper-left & upper-right pink accent blossoms framing the sprite!
            f'<circle cx="174" cy="184" r="24" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="174" cy="184" r="9" fill="{c3}"/>',
            f'<circle cx="338" cy="184" r="24" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="338" cy="184" r="9" fill="{c3}"/>',
            # Adorable tiny floating forest-sprite body & head perched at top center of the lei!
            f'<ellipse cx="256" cy="206" rx="34" ry="30" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="156" r="52" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            # Signature cute pink crown flower atop Comfey's head!
            f'<path d="M256,88 C272,74 292,88 280,108 C296,120 276,138 256,126 C236,138 216,120 232,108 C220,88 240,74 256,88 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="108" r="9" fill="{c3}" stroke="{S}" stroke-width="3.5"/>',
            cel_highlight(236, 134, 18, 8, -22, 0.34),
            *cute_eyes(236, 276, 158, r=10.5, iris=eye, sclera="#ffffff", blush=c2),
            f'<path d="M246,178 Q256,186 266,178" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 765:  # Oranguru: wise meditating sage orangutan with shaggy white cloak, purple cape & woven green leaf fan!
        s += [
            # Broad meditative shaggy snow-white fur cloak draping around seated sage!
            f'<path d="M138,242 C112,306 116,386 168,406 L344,406 C396,386 400,306 374,242 C346,196 306,184 256,184 C206,184 166,196 138,242 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Iconic draped royal-purple/pink sage shoulder cape & mantle!
            f'<path d="M158,214 C194,254 318,254 354,214 L380,296 C324,328 188,328 132,296 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_shadow("M366,248 C392,308 386,378 342,402 C366,372 374,312 356,248 Z", 0.16),
            # Dark sage torso & crossed meditative legs peeking below cloak
            f'<ellipse cx="256" cy="356" rx="74" ry="44" fill="#334155" stroke="{S}" stroke-width="7.5"/>',
            # Wise orangutan head framed by huge shaggy white fur hood + purple starry headband!
            f'<circle cx="256" cy="176" r="76" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M190,148 Q256,112 322,148 L314,174 Q256,142 198,174 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Deep serene slate-indigo orangutan face + iconic GOLDEN FOREHEAD STAR GEM!
            f'<ellipse cx="256" cy="196" rx="52" ry="44" fill="#334155" stroke="{S}" stroke-width="6.5"/>',
            f'<polygon points="256,136 263,152 280,154 267,164 271,180 256,172 241,180 245,164 232,154 249,152" fill="{eye}" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            cel_highlight(228, 122, 24, 9, -20, 0.34),
            # Calm wise golden eyes + serene sage beard/smile
            *fierce_eyes(232, 280, 192, w=26, h=13, iris=eye, sclera="#fef08a"),
            f'<path d="M238,218 Q256,226 274,218" fill="none" stroke="#f8fafc" stroke-width="5" stroke-linecap="round"/>',
            # Left hand resting peacefully + Right hand holding its iconic OVERSIZED WOVEN GREEN LEAF FAN!
            f'<path d="M174,316 C144,324 134,358 162,374 L198,358 Z" fill="#334155" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Iconic woven tropical green leaf-fan accented with purple feathers!
            f'<path d="M332,334 C384,324 432,272 426,204 C378,200 330,240 314,306 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M326,318 L414,224 M346,274 L398,274 M368,246 L412,248" stroke="{S}" stroke-width="4.5" opacity="0.45" stroke-linecap="round"/>',
            f'<path d="M372,312 L424,332 L396,356 L354,326 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<circle cx="322" cy="332" r="22" fill="#334155" stroke="{S}" stroke-width="7"/>',
        ]
        return s

    if dex == 766:  # Passimian: agile quarterback rugby-lemur with melon-shell helmet, striped tail & berry-football!
        s += [
            # Long arched striped lemur tail sweeping high behind!
            f'<path d="M312,334 C388,326 426,246 404,162 C384,142 356,158 362,188 C374,234 358,290 308,304 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M366,184 L404,174 M372,222 L412,216 M362,262 L400,266 M336,298 L368,318" stroke="{c2}" stroke-width="11" stroke-linecap="round"/>',
            # Agile crouched quarterback lemur legs planted wide!
            f'<path d="M192,332 L156,412 L196,416 L226,348 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M294,332 L330,412 L290,416 L264,348 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Athletic black/blue & white lemur torso with green melon-pad shoulder armor!
            f'<path d="M188,224 C178,284 192,348 244,358 C296,348 310,284 300,224 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<ellipse cx="244" cy="296" rx="34" ry="44" fill="{c1}" stroke="{S}" stroke-width="5"/>',
            # Green melon-shell shoulder pads!
            f'<path d="M174,236 C164,206 196,196 222,222 L206,254 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M314,236 C324,206 292,196 266,222 L282,254 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Left arm reaching out for balance + Right arm clutching iconic BERRY-FOOTBALL!
            f'<path d="M192,242 C142,248 112,282 118,314 L148,314 C150,292 168,274 196,268 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M296,242 C334,254 352,292 330,324 L296,314 C308,296 306,276 290,266 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Iconic ripe green-and-orange BERRY-FOOTBALL tucked firmly under right arm!
            f'<ellipse cx="338" cy="316" rx="44" ry="32" transform="rotate(-18 338 316)" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M308,308 Q338,326 368,302 M318,334 Q346,344 372,320" fill="none" stroke="{eye}" stroke-width="6" stroke-linecap="round"/>',
            cel_highlight(326, 298, 16, 7, -20, 0.34),
            # Sharp white lemur ears + sleek white face + iconic dark bandit eye-mask!
            f'<polygon points="186,164 156,126 206,138" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="302,164 332,126 282,138" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<ellipse cx="244" cy="176" rx="64" ry="54" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M188,166 Q244,154 300,166 L292,196 Q244,186 196,196 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            # Iconic halved GREEN MELON-SHELL FOOTBALL HELMET perched proudly on head!
            f'<path d="M174,158 C178,96 214,82 244,82 C274,82 310,96 314,158 Q244,142 174,158 Z" fill="{c3}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M214,90 L204,150 M244,84 L244,148 M274,90 L284,150" stroke="{S}" stroke-width="5" opacity="0.45" stroke-linecap="round"/>',
            cel_highlight(224, 108, 22, 9, -18, 0.34),
            # Fierce focused quarterback orange eyes + determined grin!
            *fierce_eyes(218, 270, 178, w=28, h=15, iris=eye, sclera="#fef08a"),
            f'<path d="M226,208 Q244,218 262,208" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    return None
