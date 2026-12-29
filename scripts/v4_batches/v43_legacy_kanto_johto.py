"""
High-craft v4.3 cel-shaded SVG upgrades for the 36 remaining legacy-style Kanto & Johto Pokémon:
  #001 Bulbasaur, #002 Ivysaur, #003 Venusaur, #005 Charmeleon, #006 Charizard,
  #012 Butterfree, #016 Pidgey, #018 Pidgeot, #019 Rattata, #020 Raticate,
  #025 Pikachu, #026 Raichu, #029 Nidoran♀, #030 Nidorina, #034 Nidoking,
  #035 Clefairy, #036 Clefable, #037 Vulpix, #038 Ninetales, #039 Jigglypuff,
  #041 Zubat, #042 Golbat, #052 Meowth, #053 Persian, #056 Mankey, #057 Primeape,
  #058 Growlithe, #065 Alakazam, #067 Machoke, #068 Machamp, #092 Gastly,
  #104 Cubone, #128 Tauros, #133 Eevee, #172 Pichu, #211 Qwilfish.

Every species strictly follows SVG_QUALITY_RULES.md:
  - >= 14 rich anatomical SVG primitives (>= 5 curved <path>/<polygon> silhouettes)
  - Unified TradeSync PG v4.3 cel-shaded anime-chibi studio style
  - OUTLINE="#0f172a" stroke hierarchy, cel_highlight(), cel_shadow(), expressive eyes
  - Verified canonical Normal & Shiny 5-tuples with curated=True
"""
from __future__ import annotations

from typing import Dict, List
from v4_batches.svg_primitives import (
    OUTLINE,
    cel_highlight,
    cel_shadow,
    cute_eyes,
    dot_eyes,
    fierce_eyes,
)

# Verified authentic Normal & Shiny palette overrides (bg, c1, c2, c3, eye)
V43_PALETTE_OVERRIDES_KJ_LEGACY: Dict[int, dict] = {
    1:   {"curated": True, "np": ("#1b382d", "#5ec2a6", "#26785e", "#4ca848", "#dc2626"), "sp": ("#263b1e", "#8cd977", "#438a36", "#9ad134", "#dc2626")},
    2:   {"curated": True, "np": ("#193638", "#48b3b0", "#226c73", "#ec4899", "#dc2626"), "sp": ("#2b381e", "#7dd468", "#448a3e", "#facc15", "#dc2626")},
    3:   {"curated": True, "np": ("#163438", "#399e9a", "#216166", "#e11d48", "#dc2626"), "sp": ("#29381d", "#6bc45e", "#3d7a36", "#facc15", "#dc2626")},
    5:   {"curated": True, "np": ("#3d1919", "#dc2626", "#fde68a", "#f97316", "#0284c7"), "sp": ("#3a2e14", "#eab308", "#fef3c7", "#f97316", "#0284c7")},
    6:   {"curated": True, "np": ("#3d2014", "#ea580c", "#fde68a", "#0d9488", "#0284c7"), "sp": ("#1c1f29", "#2c3240", "#fde68a", "#dc2626", "#ef4444")},
    12:  {"curated": True, "np": ("#272047", "#5b5ce6", "#f8fafc", "#ef4444", "#93c5fd"), "sp": ("#362040", "#7e22ce", "#fce7f3", "#22c55e", "#f472b6")},
    16:  {"curated": True, "np": ("#36291c", "#c48a54", "#fef3c7", "#92400e", "#f59e0b"), "sp": ("#383118", "#d4b44a", "#fefce8", "#a16207", "#f59e0b")},
    18:  {"curated": True, "np": ("#382419", "#b4733c", "#fef3c7", "#e11d48", "#facc15"), "sp": ("#3b3316", "#d9b438", "#fef9c3", "#f59e0b", "#fde047")},
    19:  {"curated": True, "np": ("#2e1f3d", "#9333ea", "#fef3c7", "#c084fc", "#dc2626"), "sp": ("#2b331c", "#84a942", "#fef9c3", "#bef264", "#dc2626")},
    20:  {"curated": True, "np": ("#38291a", "#b87d4b", "#fef3c7", "#78350f", "#1e293b"), "sp": ("#3d211c", "#c84b28", "#fed7aa", "#7c2d12", "#1e293b")},
    25:  {"curated": True, "np": ("#3a3214", "#facc15", "#ef4444", "#78350f", "#1e293b"), "sp": ("#3d2914", "#f59e0b", "#ef4444", "#78350f", "#1e293b")},
    26:  {"curated": True, "np": ("#3d2714", "#f97316", "#fef3c7", "#facc15", "#78350f"), "sp": ("#402014", "#ea580c", "#fde68a", "#fde047", "#5c240c")},
    29:  {"curated": True, "np": ("#1d2e42", "#7dd3fc", "#2563eb", "#e0f2fe", "#dc2626"), "sp": ("#351e3d", "#c084fc", "#7e22ce", "#f3e8ff", "#dc2626")},
    30:  {"curated": True, "np": ("#1a3040", "#38bdf8", "#0369a1", "#e0f2fe", "#dc2626"), "sp": ("#381e3b", "#c084fc", "#6b21a8", "#f3e8ff", "#dc2626")},
    34:  {"curated": True, "np": ("#2e183d", "#7e22ce", "#e2e8f0", "#14b8a6", "#dc2626"), "sp": ("#172c47", "#2563eb", "#e2e8f0", "#0d9488", "#dc2626")},
    35:  {"curated": True, "np": ("#3d2433", "#f9a8d4", "#78350f", "#f43f5e", "#1e293b"), "sp": ("#273828", "#fbcfe8", "#22c55e", "#f472b6", "#1e293b")},
    36:  {"curated": True, "np": ("#3b2232", "#f472b6", "#78350f", "#fce7f3", "#1e293b"), "sp": ("#253827", "#f9a8d4", "#4ade80", "#dcfce7", "#1e293b")},
    37:  {"curated": True, "np": ("#3b2218", "#c25824", "#f97316", "#fde68a", "#451a03"), "sp": ("#383118", "#ca8a04", "#facc15", "#fef9c3", "#78350f")},
    38:  {"curated": True, "np": ("#38311c", "#fef3c7", "#f59e0b", "#ef4444", "#dc2626"), "sp": ("#242938", "#e2e8f0", "#94a3b8", "#38bdf8", "#dc2626")},
    39:  {"curated": True, "np": ("#3d2434", "#f9a8d4", "#fdf2f8", "#0d9488", "#06b6d4"), "sp": ("#2b223d", "#f5c2e7", "#f3e8ff", "#16a34a", "#22c55e")},
    41:  {"curated": True, "np": ("#1b2542", "#3b82f6", "#a855f7", "#93c5fd", "#f8fafc"), "sp": ("#1f3822", "#4ade80", "#84cc16", "#bbf7d0", "#f8fafc")},
    42:  {"curated": True, "np": ("#192342", "#2563eb", "#7e22ce", "#f43f5e", "#fef08a"), "sp": ("#1e3820", "#22c55e", "#ec4899", "#be185d", "#fef08a")},
    52:  {"curated": True, "np": ("#3a3220", "#fef3c7", "#92400e", "#facc15", "#1e293b"), "sp": ("#3d2f24", "#fde6d0", "#be185d", "#facc15", "#1e293b")},
    53:  {"curated": True, "np": ("#383124", "#fef3c7", "#dc2626", "#1e293b", "#dc2626"), "sp": ("#3b2f2a", "#fce8d5", "#ef4444", "#f472b6", "#dc2626")},
    56:  {"curated": True, "np": ("#382f22", "#fef3c7", "#92400e", "#f472b6", "#dc2626"), "sp": ("#28361c", "#bef264", "#65a30d", "#f472b6", "#dc2626")},
    57:  {"curated": True, "np": ("#382e22", "#f5ede0", "#78350f", "#1e293b", "#dc2626"), "sp": ("#2b361e", "#d9e89a", "#65a30d", "#334155", "#dc2626")},
    58:  {"curated": True, "np": ("#3d2214", "#f97316", "#fef3c7", "#1e293b", "#78350f"), "sp": ("#3a3014", "#facc15", "#fefce8", "#1e293b", "#78350f")},
    65:  {"curated": True, "np": ("#3a2e14", "#facc15", "#92400e", "#cbd5e1", "#1e293b"), "sp": ("#33223b", "#fde047", "#a855f7", "#e2e8f0", "#1e293b")},
    67:  {"curated": True, "np": ("#24243d", "#818cf8", "#1e293b", "#dc2626", "#ef4444"), "sp": ("#1d3622", "#4ade80", "#1e293b", "#dc2626", "#ef4444")},
    68:  {"curated": True, "np": ("#1f2c3d", "#7c98b6", "#1e293b", "#facc15", "#dc2626"), "sp": ("#1c3820", "#4ade80", "#1e293b", "#facc15", "#dc2626")},
    92:  {"curated": True, "np": ("#231838", "#1e1b2e", "#9333ea", "#c084fc", "#f8fafc"), "sp": ("#172840", "#1e293b", "#38bdf8", "#a855f7", "#f8fafc")},
    104: {"curated": True, "np": ("#36291e", "#b5835a", "#f8fafc", "#fef3c7", "#78350f"), "sp": ("#21381e", "#65a30d", "#f8fafc", "#fef9c3", "#3f6212")},
    128: {"curated": True, "np": ("#38281a", "#c2864c", "#5c3a21", "#e2e8f0", "#1e293b"), "sp": ("#26361a", "#84a942", "#5c5318", "#e2e8f0", "#1e293b")},
    133: {"curated": True, "np": ("#38291a", "#b87a46", "#fef3c7", "#5c3419", "#5c3419"), "sp": ("#2b2e38", "#d8dce6", "#f8fafc", "#64748b", "#475569")},
    172: {"curated": True, "np": ("#3a3418", "#fef08a", "#1e293b", "#f472b6", "#1e293b"), "sp": ("#3d2e14", "#facc15", "#1e293b", "#f43f5e", "#1e293b")},
    211: {"curated": True, "np": ("#183238", "#2d9da6", "#fef3c7", "#f43f5e", "#0f172a"), "sp": ("#331e3d", "#e879f9", "#fef3c7", "#f43f5e", "#0f172a")},
}


def build_v43_kj_legacy_body(dex: int, c1: str, c2: str, c3: str, eye: str) -> List[str] | None:
    S = OUTLINE
    s: List[str] = []

    if dex == 1:  # Bulbasaur: chunky quadruped seed dinosaur with sculpted layered bulb, teal patches & fanged grin
        s += [
            # Iconic onion-shaped seed bulb mounted on back with folded leaf ridges
            f'<path d="M168,242 C164,162 224,104 268,94 C314,104 378,162 370,242 C348,274 202,276 168,242 Z" '
            f'fill="{c3}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M268,96 C246,144 234,196 242,248 M268,96 C296,144 312,196 306,248" '
            f'fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
            f'<path d="M268,96 L252,118 L268,112 L284,118 Z" fill="{c3}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            cel_highlight(232, 152, 26, 13, -36, 0.30),
            cel_shadow("M358,176 C374,218 356,258 292,264 C332,252 350,222 352,182 Z", 0.20),
            # Back sturdy legs
            f'<path d="M294,328 L352,324 C366,356 364,394 344,404 L302,404 C290,388 290,356 294,328 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="310,404 316,392 324,404" fill="#f8fafc" stroke="{S}" stroke-width="3.5"/>',
            f'<polygon points="334,404 340,392 348,404" fill="#f8fafc" stroke="{S}" stroke-width="3.5"/>',
            # Squat rounded quadruped torso + dark patches
            f'<path d="M148,276 C158,224 220,214 296,222 C352,228 386,274 374,332 C356,374 282,386 202,380 C156,374 138,328 148,276 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<ellipse cx="326" cy="284" rx="22" ry="15" transform="rotate(-14 326 284)" fill="{c2}"/>',
            f'<ellipse cx="294" cy="322" rx="14" ry="10" fill="{c2}"/>',
            cel_shadow("M368,288 C374,344 334,376 254,380 C308,370 348,342 360,294 Z", 0.18),
            # Front sturdy legs with white claws
            f'<path d="M146,322 L198,324 C202,362 198,396 184,408 L142,408 C134,386 136,350 146,322 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M232,332 L284,332 C288,368 282,400 268,410 L226,410 C220,388 222,356 232,332 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="148,408 154,394 162,408" fill="#f8fafc" stroke="{S}" stroke-width="3.5"/>',
            f'<polygon points="170,408 176,394 184,408" fill="#f8fafc" stroke="{S}" stroke-width="3.5"/>',
            f'<polygon points="234,410 240,396 248,410" fill="#f8fafc" stroke="{S}" stroke-width="3.5"/>',
            f'<polygon points="256,410 262,396 270,410" fill="#f8fafc" stroke="{S}" stroke-width="3.5"/>',
            # Broad expressive head + triangular ears
            f'<path d="M148,224 L132,174 L182,202 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M268,216 L288,168 L236,196 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M126,266 C126,214 168,192 214,192 C264,192 298,220 296,268 C294,316 254,338 206,338 C154,338 126,312 126,266 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Forehead & cheek teal spots
            f'<polygon points="196,204 222,202 214,226 190,222" fill="{c2}"/>',
            f'<ellipse cx="144" cy="242" rx="10" ry="7" fill="{c2}"/>',
            f'<ellipse cx="276" cy="252" rx="11" ry="8" fill="{c2}"/>',
            cel_highlight(178, 214, 24, 10, -18, 0.28),
            # Expressive red eyes + wide cheerful fanged smile
            *cute_eyes(170, 246, 260, r=14, iris=eye, sclera="#ffffff"),
            f'<path d="M158,296 Q206,322 256,296" fill="none" stroke="{S}" stroke-width="6.5" stroke-linecap="round"/>',
            f'<polygon points="174,302 182,316 190,305" fill="#ffffff" stroke="{S}" stroke-width="3" stroke-linejoin="round"/>',
            f'<polygon points="224,305 232,316 240,302" fill="#ffffff" stroke="{S}" stroke-width="3" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 2:  # Ivysaur: quadruped with broad dark-green palm leaves & plump blossoming pink/gold bud
        s += [
            # Four spreading broad ribbed leaves fanning beneath the bud
            f'<path d="M256,220 C206,182 142,158 108,192 C146,218 196,240 248,242 Z" fill="#22c55e" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M256,220 C316,178 378,154 410,188 C372,216 320,238 264,242 Z" fill="#22c55e" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M244,214 C210,164 176,122 146,136 C168,176 200,214 238,228 Z" fill="#16a34a" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M272,214 C312,164 348,120 376,134 C354,174 320,212 278,228 Z" fill="#16a34a" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Plump layered flower bud on back
            f'<path d="M204,214 C194,154 228,106 264,88 C302,106 336,154 324,214 C300,236 228,236 204,214 Z" '
            f'fill="{c3}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M264,90 C244,134 236,178 242,220 M264,90 C286,134 294,178 288,220" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
            cel_highlight(242, 142, 22, 12, -32, 0.34),
            # Back leg
            f'<path d="M300,322 L356,320 C368,354 366,396 346,408 L304,408 C294,386 294,352 300,322 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Muscular quadruped torso + dark patches
            f'<path d="M142,276 C154,224 226,216 306,226 C358,234 388,280 372,338 C354,378 278,388 196,382 C150,376 134,328 142,276 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<ellipse cx="328" cy="288" rx="22" ry="15" transform="rotate(-14 328 288)" fill="{c2}"/>',
            f'<ellipse cx="294" cy="328" rx="15" ry="10" fill="{c2}"/>',
            cel_shadow("M366,290 C372,344 334,378 254,382 C308,372 346,344 358,296 Z", 0.18),
            # Front legs with claws
            f'<path d="M142,324 L196,326 C200,364 196,398 182,412 L138,412 C130,388 132,352 142,324 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M232,334 L286,334 C290,370 284,402 270,414 L226,414 C220,390 222,358 232,334 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="144,412 150,398 158,412" fill="#f8fafc" stroke="{S}" stroke-width="3.5"/>',
            f'<polygon points="168,412 174,398 182,412" fill="#f8fafc" stroke="{S}" stroke-width="3.5"/>',
            f'<polygon points="234,414 240,400 248,414" fill="#f8fafc" stroke="{S}" stroke-width="3.5"/>',
            f'<polygon points="258,414 264,400 272,414" fill="#f8fafc" stroke="{S}" stroke-width="3.5"/>',
            # Sharper pointed ears with dark inner shadows + determined head
            f'<path d="M144,230 L122,166 L180,204 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="142,216 134,184 166,204" fill="#1e293b"/>',
            f'<path d="M266,220 L292,164 L234,198 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="264,208 278,180 246,198" fill="#1e293b"/>',
            f'<path d="M124,270 C124,218 166,194 214,194 C264,194 298,224 296,272 C294,320 252,342 204,342 C152,342 124,316 124,270 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="196,204 224,202 216,226 192,222" fill="{c2}"/>',
            cel_highlight(178, 214, 24, 10, -16, 0.26),
            # Fierce-determined red eyes + wide fanged mouth
            *fierce_eyes(170, 248, 264, w=32, h=18, iris=eye, sclera="#ffffff"),
            f'<path d="M156,300 Q206,324 258,300" fill="none" stroke="{S}" stroke-width="6.5" stroke-linecap="round"/>',
            f'<polygon points="170,305 178,322 188,308" fill="#ffffff" stroke="{S}" stroke-width="3.5" stroke-linejoin="round"/>',
            f'<polygon points="224,308 234,322 242,305" fill="#ffffff" stroke="{S}" stroke-width="3.5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 3:  # Venusaur: massive quadruped frog-dino with palm trunk, lush fronds & huge spotted bloom
        s += [
            # Thick woody palm trunk rising from back
            f'<path d="M234,244 L242,162 L288,162 L296,244 Z" fill="#92400e" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M244,186 L286,186 M240,210 L290,210" stroke="{S}" stroke-width="4" opacity="0.45"/>',
            # Lush broad palm fronds arching left & right
            f'<path d="M250,192 C186,162 116,174 88,218 C134,218 194,216 248,224 Z" fill="#16a34a" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M280,192 C344,162 414,174 440,218 C394,218 334,216 282,224 Z" fill="#16a34a" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M244,182 C192,132 134,122 104,152 C148,166 198,184 244,202 Z" fill="#22c55e" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M286,182 C338,132 396,122 426,152 C382,166 332,184 286,202 Z" fill="#22c55e" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Massive 5-petaled spotted rafflesia flower crowning the trunk!
            f'<ellipse cx="204" cy="144" rx="54" ry="30" transform="rotate(-18 204 144)" fill="{c3}" stroke="{S}" stroke-width="7.5"/>',
            f'<ellipse cx="326" cy="144" rx="54" ry="30" transform="rotate(18 326 144)" fill="{c3}" stroke="{S}" stroke-width="7.5"/>',
            f'<ellipse cx="265" cy="112" rx="54" ry="32" fill="{c3}" stroke="{S}" stroke-width="7.5"/>',
            f'<ellipse cx="222" cy="166" rx="48" ry="26" transform="rotate(12 222 166)" fill="{c3}" stroke="{S}" stroke-width="7.5"/>',
            f'<ellipse cx="308" cy="166" rx="48" ry="26" transform="rotate(-12 308 166)" fill="{c3}" stroke="{S}" stroke-width="7.5"/>',
            # Characteristic pale flower spots + golden stamen dome
            f'<circle cx="192" cy="140" r="8" fill="#fef3c7"/><circle cx="338" cy="140" r="8" fill="#fef3c7"/>',
            f'<circle cx="265" cy="100" r="9" fill="#fef3c7"/><circle cx="222" cy="166" r="7" fill="#fef3c7"/><circle cx="308" cy="166" r="7" fill="#fef3c7"/>',
            f'<ellipse cx="265" cy="142" rx="32" ry="22" fill="#facc15" stroke="{S}" stroke-width="6.5"/>',
            cel_highlight(256, 134, 14, 7, -14, 0.36),
            # Heavy pillar hind legs + broad squat body
            f'<path d="M312,320 L376,320 C388,358 384,400 362,412 L314,412 C304,386 306,350 312,320 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M126,296 C138,228 220,214 316,226 C376,234 404,284 386,346 C366,386 286,396 192,388 C138,382 118,342 126,296 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="340" cy="296" rx="18" ry="13" fill="{c2}"/><ellipse cx="308" cy="336" rx="14" ry="9" fill="{c2}"/>',
            cel_shadow("M380,296 C386,350 342,386 254,390 C316,380 358,348 370,300 Z", 0.20),
            # Thick front legs with broad white claws
            f'<path d="M124,330 L188,332 C192,370 186,404 170,416 L122,416 C114,392 116,356 124,330 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M236,338 L298,338 C302,374 294,406 278,418 L230,418 C222,394 226,362 236,338 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="130,416 138,400 148,416" fill="#f8fafc" stroke="{S}" stroke-width="3.5"/>',
            f'<polygon points="154,416 162,400 170,416" fill="#f8fafc" stroke="{S}" stroke-width="3.5"/>',
            f'<polygon points="240,418 248,402 258,418" fill="#f8fafc" stroke="{S}" stroke-width="3.5"/>',
            f'<polygon points="264,418 272,402 280,418" fill="#f8fafc" stroke="{S}" stroke-width="3.5"/>',
            # Broad powerful frog-dinosaur head + pink-lined ears
            f'<path d="M132,248 L112,202 L166,222 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="134,240 124,214 156,226" fill="#f472b6"/>',
            f'<path d="M278,242 L302,200 L248,220 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="274,236 288,212 256,224" fill="#f472b6"/>',
            f'<path d="M112,292 C112,238 162,216 212,216 C268,216 306,244 304,292 C302,338 258,358 206,358 C148,358 112,336 112,292 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_highlight(176, 238, 28, 11, -14, 0.24),
            # Heavy brow + fierce red eyes + wide roaring jaw with fangs
            *fierce_eyes(164, 250, 274, w=36, h=18, iris=eye, sclera="#ffffff"),
            f'<path d="M142,312 Q206,348 270,312 Q264,338 206,344 Q148,338 142,312 Z" fill="#9f1239" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="160,316 170,334 180,319" fill="#ffffff" stroke="{S}" stroke-width="3.5"/>',
            f'<polygon points="232,319 242,334 252,316" fill="#ffffff" stroke="{S}" stroke-width="3.5"/>',
        ]
        return s

    if dex == 5:  # Charmeleon: lean fierce crimson lizard with swept head horn, claws & blazing tail flame
        s += [
            # Long muscular sweeping tail with cream underside & blazing layered flame
            f'<path d="M290,348 C356,356 406,316 414,254 C416,236 394,238 386,264 C374,302 342,322 294,318 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M306,342 C354,344 388,314 398,274 C384,304 352,328 306,330 Z" fill="{c2}"/>',
            f'<path d="M402,256 C378,228 384,186 410,152 C424,184 446,204 434,244 C426,258 412,262 402,256 Z" '
            f'fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M408,248 C396,226 400,202 414,180 C424,202 432,218 424,244 Z" fill="#fef08a"/>',
            # Athletic clawed hind legs
            f'<path d="M188,338 C174,368 176,396 196,412 L236,412 C238,390 228,364 222,340 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M276,338 C288,368 286,396 270,412 L316,412 C320,390 310,362 298,338 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="184,412 194,396 202,412" fill="#f8fafc" stroke="{S}" stroke-width="3.5"/>',
            f'<polygon points="212,412 222,396 230,412" fill="#f8fafc" stroke="{S}" stroke-width="3.5"/>',
            f'<polygon points="282,412 292,396 300,412" fill="#f8fafc" stroke="{S}" stroke-width="3.5"/>',
            f'<polygon points="304,412 312,396 320,412" fill="#f8fafc" stroke="{S}" stroke-width="3.5"/>',
            # Lean upright lizard torso + cream belly
            f'<path d="M196,238 C184,284 186,348 220,372 C250,388 284,384 304,358 C320,324 316,272 296,234 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M214,258 C210,304 218,354 252,374 C276,368 292,334 290,276 C284,252 232,248 214,258 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            cel_shadow("M302,250 C316,296 312,350 264,376 C294,358 304,312 296,256 Z", 0.18),
            # Connected slashing clawed arms
            f'<path d="M204,256 C168,262 146,282 148,308 C162,318 184,306 208,288 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M294,256 C332,262 354,282 352,308 C338,318 316,306 292,288 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="146,306 132,316 154,316" fill="#f8fafc" stroke="{S}" stroke-width="3.5"/>',
            f'<polygon points="354,306 368,316 346,316" fill="#f8fafc" stroke="{S}" stroke-width="3.5"/>',
            # Swept-back signature Charmeleon head horn + sculpted fierce snout
            f'<path d="M258,144 L318,92 L292,162 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M182,196 C182,146 218,124 260,128 C298,132 316,162 310,198 C306,232 276,248 232,248 C196,248 176,228 182,196 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(224, 152, 22, 10, -24, 0.28),
            # Sharp fierce eyes + cocky fanged grin
            *fierce_eyes(214, 276, 184, w=34, h=18, iris=eye, sclera="#ffffff"),
            f'<path d="M198,218 Q242,238 286,216" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
            f'<polygon points="212,222 220,236 228,225" fill="#ffffff" stroke="{S}" stroke-width="3"/>',
            f'<polygon points="260,224 268,236 276,220" fill="#ffffff" stroke="{S}" stroke-width="3"/>',
        ]
        return s

    if dex == 6:  # Charizard: flagship fire dragon with sweeping cel-shaded wings, S-neck, horned head & tail flame!
        s += [
            # Left & Right sweeping cel-shaded dragon wings with outer rim, inner membrane (c3) & wing-claw tips!
            f'<path d="M214,238 C164,158 100,114 48,132 C68,184 56,234 72,282 C104,264 134,274 156,294 C178,274 198,266 218,268 Z" '
            f'fill="{c3}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M214,238 C166,158 100,114 48,132 C84,136 138,176 206,246 Z" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M126,154 L94,258 M168,190 L144,278" stroke="{S}" stroke-width="4.5" opacity="0.45" stroke-linecap="round"/>',
            f'<polygon points="94,122 86,98 112,126" fill="#f8fafc" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<path d="M298,238 C348,158 412,114 464,132 C444,184 456,234 440,282 C408,264 378,274 356,294 C334,274 314,266 294,268 Z" '
            f'fill="{c3}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M298,238 C346,158 412,114 464,132 C428,136 374,176 306,246 Z" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M386,154 L418,258 M344,190 L368,278" stroke="{S}" stroke-width="4.5" opacity="0.45" stroke-linecap="round"/>',
            f'<polygon points="418,122 426,98 400,126" fill="#f8fafc" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            # Sweeping dragon tail with cream underside & blazing flame
            f'<path d="M296,368 C364,378 420,342 432,280 C434,264 412,266 404,290 C390,324 354,344 298,342 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M312,364 C362,366 402,338 414,296 C398,326 362,350 312,352 Z" fill="{c2}"/>',
            f'<path d="M418,282 C394,254 402,214 428,182 C442,214 462,234 450,272 C442,286 428,288 418,282 Z" '
            f'fill="#f97316" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M424,274 C412,254 418,230 430,210 C440,232 446,246 438,270 Z" fill="#fef08a"/>',
            # Powerful clawed hind legs
            f'<path d="M180,342 C164,372 168,402 188,418 L234,418 C236,396 226,366 218,344 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M294,342 C310,372 306,402 286,418 L332,418 C334,396 324,366 314,344 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="178,418 188,402 198,418" fill="#f8fafc" stroke="{S}" stroke-width="3.5"/>',
            f'<polygon points="208,418 218,402 228,418" fill="#f8fafc" stroke="{S}" stroke-width="3.5"/>',
            f'<polygon points="292,418 302,402 312,418" fill="#f8fafc" stroke="{S}" stroke-width="3.5"/>',
            f'<polygon points="316,418 324,402 334,418" fill="#f8fafc" stroke="{S}" stroke-width="3.5"/>',
            # Broad muscular dragon torso + curving neck + cream belly
            f'<path d="M224,196 C214,226 190,256 186,304 C182,356 210,394 256,394 C302,394 330,356 326,304 C322,256 298,226 288,196 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M226,222 C214,274 206,336 224,374 C244,392 268,392 288,374 C306,336 298,274 286,222 C270,214 242,214 226,222 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            cel_shadow("M318,266 C330,320 314,372 266,392 C300,374 316,330 312,272 Z", 0.18),
            # Connected clawed forelimbs
            f'<path d="M204,254 C168,264 148,286 154,312 C170,322 192,306 212,286 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M308,254 C344,264 364,286 358,312 C342,322 320,306 300,286 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="152,310 138,322 162,320" fill="#f8fafc" stroke="{S}" stroke-width="3.5"/>',
            f'<polygon points="360,310 374,322 350,320" fill="#f8fafc" stroke="{S}" stroke-width="3.5"/>',
            # Sculpted twin-horned dragon head + expressive fierce snout
            f'<path d="M228,128 L206,74 L248,116 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M284,128 L306,74 L264,116 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M202,162 C204,122 232,108 256,108 C280,108 308,122 310,162 C312,196 286,214 256,214 C226,214 200,196 202,162 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(238, 128, 20, 9, -22, 0.28),
            *fierce_eyes(230, 282, 152, w=30, h=16, iris=eye, sclera="#ffffff"),
            f'<path d="M220,182 Q256,204 292,182" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
            f'<polygon points="232,186 238,200 246,189" fill="#ffffff" stroke="{S}" stroke-width="3"/>',
            f'<polygon points="266,189 274,200 280,186" fill="#ffffff" stroke="{S}" stroke-width="3"/>',
            f'<circle cx="244" cy="170" r="3" fill="{S}"/><circle cx="268" cy="170" r="3" fill="{S}"/>',
        ]
        return s

    if dex == 12:  # Butterfree: delicate veined butterfly wings, violet body, huge ruby/green compound eyes & blue/pink paws
        s += [
            # Upper left & right butterfly wings with crisp dark venation cells
            f'<path d="M236,238 C184,128 84,88 54,142 C36,184 68,248 134,268 C176,278 214,274 236,262 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M276,238 C328,128 428,88 458,142 C476,184 444,248 378,268 C336,278 298,274 276,262 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Lower left & right butterfly wings
            f'<path d="M234,276 C172,272 104,296 96,348 C96,386 146,396 190,368 C218,348 232,318 238,296 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M278,276 C340,272 408,296 416,348 C416,386 366,396 322,368 C294,348 280,318 274,296 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Wing venation & dark butterfly cell outlines
            f'<path d="M188,224 C144,174 96,144 62,152 M186,244 C136,222 86,214 68,222 M192,256 C152,258 118,262 98,256" '
            f'fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
            f'<path d="M324,224 C368,174 416,144 450,152 M326,244 C376,222 426,214 444,222 M320,256 C360,258 394,262 414,256" '
            f'fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
            f'<path d="M188,306 C150,318 120,336 108,358 M194,322 C164,346 146,368 142,380" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
            f'<path d="M324,306 C362,318 392,336 404,358 M318,322 C348,346 366,368 370,380" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
            # Cute pale-blue/pink feet
            f'<ellipse cx="228" cy="368" rx="18" ry="26" transform="rotate(-14 228 368)" fill="{eye}" stroke="{S}" stroke-width="6.5"/>',
            f'<ellipse cx="284" cy="368" rx="18" ry="26" transform="rotate(14 284 368)" fill="{eye}" stroke="{S}" stroke-width="6.5"/>',
            # Compact plump violet butterfly torso + little paws
            f'<ellipse cx="256" cy="306" rx="46" ry="56" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_shadow("M298,284 C306,322 288,354 256,360 C278,352 292,324 294,288 Z", 0.20),
            f'<ellipse cx="212" cy="296" rx="16" ry="12" transform="rotate(-22 212 296)" fill="{eye}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="300" cy="296" rx="16" ry="12" transform="rotate(22 300 296)" fill="{eye}" stroke="{S}" stroke-width="6"/>',
            # Twin curved clubbed antennae
            f'<path d="M234,174 C218,130 192,108 176,118" fill="none" stroke="{S}" stroke-width="8" stroke-linecap="round"/>',
            f'<path d="M278,174 C294,130 320,108 336,118" fill="none" stroke="{S}" stroke-width="8" stroke-linecap="round"/>',
            f'<circle cx="176" cy="118" r="8" fill="{c1}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="336" cy="118" r="8" fill="{c1}" stroke="{S}" stroke-width="5"/>',
            # Round violet head + giant shimmering compound eyes + cute fang muzzle
            f'<circle cx="256" cy="218" r="54" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_highlight(236, 184, 20, 10, -24, 0.28),
            f'<ellipse cx="222" cy="218" rx="22" ry="28" transform="rotate(-12 222 218)" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="290" cy="218" rx="22" ry="28" transform="rotate(12 290 218)" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="214" cy="206" r="7" fill="#ffffff" opacity="0.9"/><circle cx="282" cy="206" r="7" fill="#ffffff" opacity="0.9"/>',
            f'<circle cx="228" cy="228" r="3.5" fill="#ffffff" opacity="0.7"/><circle cx="296" cy="228" r="3.5" fill="#ffffff" opacity="0.7"/>',
            f'<path d="M238,246 Q256,238 274,246 Q272,268 256,268 Q240,268 238,246 Z" fill="{eye}" stroke="{S}" stroke-width="5.5"/>',
            f'<polygon points="244,258 249,268 254,258" fill="#ffffff"/><polygon points="258,258 263,268 268,258" fill="#ffffff"/>',
        ]
        return s

    if dex == 16:  # Pidgey: plump songbird with spiky crest, dark eye-mask, layered folded wings & talons
        s += [
            # Fanned brown tail feathers behind
            f'<path d="M294,334 L388,314 L366,348 L392,366 L296,368 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Perching bird legs & three-toed talons
            f'<path d="M216,374 L214,406 M214,406 L192,414 M214,406 L214,418 M214,406 L234,414" fill="none" stroke="{S}" stroke-width="11" stroke-linecap="round"/>',
            f'<path d="M216,374 L214,406 M214,406 L192,414 M214,406 L214,418 M214,406 L234,414" fill="none" stroke="{eye}" stroke-width="5.5" stroke-linecap="round"/>',
            f'<path d="M280,374 L282,406 M282,406 L262,414 M282,406 L282,418 M282,406 L304,414" fill="none" stroke="{S}" stroke-width="11" stroke-linecap="round"/>',
            f'<path d="M280,374 L282,406 M282,406 L262,414 M282,406 L282,418 M282,406 L304,414" fill="none" stroke="{eye}" stroke-width="5.5" stroke-linecap="round"/>',
            # Plump bird body with warm cream chest
            f'<path d="M168,284 C166,226 218,202 276,216 C332,230 356,284 336,340 C316,380 256,392 204,378 C174,366 164,328 168,284 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M174,276 C174,332 202,374 252,378 C278,366 286,326 276,274 C252,250 198,252 174,276 Z" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            cel_shadow("M334,278 C346,324 322,368 262,380 C302,368 324,334 326,284 Z", 0.18),
            # Layered folded feathered wing with flight-feather tips
            f'<path d="M244,264 C296,246 352,272 356,324 C334,344 300,348 264,336 C244,324 234,292 244,264 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M268,286 C302,284 326,298 342,316 M262,308 C294,312 316,322 332,332" fill="none" stroke="{c2}" stroke-width="6" stroke-linecap="round"/>',
            # Spiky dual-tone head crest (brown + cream central plume)
            f'<path d="M210,152 L242,96 L256,136 L296,102 L286,154 L322,138 L292,180 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M226,154 L254,114 L268,154 Z" fill="{c2}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            # Bird head + iconic dark brown mask + cream cheeks
            f'<circle cx="228" cy="204" r="62" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M168,214 C178,248 214,266 254,258 C272,244 272,222 256,214 C230,224 196,222 168,214 Z" fill="{c2}"/>',
            f'<path d="M174,188 L224,202 L268,188 L272,208 L224,220 L176,208 Z" fill="{c3}" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            cel_highlight(206, 168, 22, 10, -22, 0.28),
            *cute_eyes(196, 246, 200, r=12.5, iris="#1e293b", sclera="#ffffff"),
            # Hooked cream-orange bird beak
            f'<path d="M202,216 Q216,206 230,216 L216,244 Z" fill="{eye}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 18:  # Pidgeot: majestic eagle-raptor with soaring spread wings & flowing crimson/gold ribbon crest!
        s += [
            # Grand spread left & right layered raptor wings
            f'<path d="M222,262 C164,196 86,146 38,176 C48,226 68,266 106,294 C86,304 114,326 146,320 C174,334 204,320 226,300 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M290,262 C348,196 426,146 474,176 C464,226 444,266 406,294 C426,304 398,326 366,320 C338,334 308,320 286,300 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M84,218 C132,226 174,244 210,270 M94,254 C142,260 176,274 206,290" fill="none" stroke="{c2}" stroke-width="7" stroke-linecap="round"/>',
            f'<path d="M428,218 C380,226 338,244 302,270 M418,254 C370,260 336,274 306,290" fill="none" stroke="{c2}" stroke-width="7" stroke-linecap="round"/>',
            # Fanned crimson/gold raptor tail
            f'<path d="M214,352 L192,430 L236,412 L256,436 L276,412 L320,430 L298,352 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Majestic flowing ribbon-like bi-color crest sweeping dramatically behind head!
            f'<path d="M242,146 C268,78 358,56 426,96 C378,108 332,126 296,158 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M236,142 C258,92 332,84 394,122 C352,126 314,136 284,162 Z" fill="{eye}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M224,152 C202,96 154,84 126,110 C162,122 194,142 218,166 Z" fill="{eye}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Broad cream chest & aerodynamic raptor body
            f'<path d="M204,244 C194,296 206,358 256,372 C306,358 318,296 308,244 C290,220 222,220 204,244 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_shadow("M304,254 C316,302 302,354 256,370 C288,356 302,312 298,260 Z", 0.16),
            # Strong golden curved raptor talons
            f'<path d="M226,356 L220,396 M220,396 L202,408 M220,396 L222,412 M220,396 L238,406" fill="none" stroke="{S}" stroke-width="11" stroke-linecap="round"/>',
            f'<path d="M226,356 L220,396 M220,396 L202,408 M220,396 L222,412 M220,396 L238,406" fill="none" stroke="{eye}" stroke-width="5.5" stroke-linecap="round"/>',
            f'<path d="M286,356 L292,396 M292,396 L274,406 M292,396 L290,412 M292,396 L310,408" fill="none" stroke="{S}" stroke-width="11" stroke-linecap="round"/>',
            f'<path d="M286,356 L292,396 M292,396 L274,406 M292,396 L290,412 M292,396 L310,408" fill="none" stroke="{eye}" stroke-width="5.5" stroke-linecap="round"/>',
            # Noble raptor head + bold black eye-stripes + hooked beak
            f'<circle cx="256" cy="188" r="54" fill="{c2}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M204,178 C218,140 294,140 308,178 C286,162 226,162 204,178 Z" fill="{c1}"/>',
            f'<path d="M208,184 L236,196 L210,208 Z M304,184 L276,196 L302,208 Z" fill="{S}"/>',
            cel_highlight(240, 156, 18, 8, -18, 0.28),
            *fierce_eyes(232, 280, 188, w=28, h=15, iris="#1e293b", sclera="#ffffff"),
            f'<path d="M240,204 Q256,192 272,204 L256,236 Z" fill="{eye}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 19:  # Rattata: alert scurrying mouse with curled spiral tail, whiskers, large ears & buck teeth
        s += [
            # Signature big curled spiral mouse tail
            f'<path d="M312,332 C374,332 414,274 402,206 C392,158 348,144 334,178 C326,198 346,216 364,202" '
            f'fill="none" stroke="{S}" stroke-width="24" stroke-linecap="round"/>',
            f'<path d="M312,332 C374,332 414,274 402,206 C392,158 348,144 334,178 C326,198 346,216 364,202" '
            f'fill="none" stroke="{c1}" stroke-width="11" stroke-linecap="round"/>',
            f'<circle cx="364" cy="202" r="8" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            # Scurrying hind & front paws
            f'<ellipse cx="302" cy="390" rx="34" ry="18" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="182" cy="392" rx="28" ry="16" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            # Rounded arched mouse body + cream underside
            f'<path d="M162,312 C164,252 222,226 286,242 C336,256 358,308 338,358 C318,390 248,396 190,384 C164,374 160,342 162,312 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M174,334 C198,376 266,386 322,366 C298,342 228,334 174,334 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            cel_shadow("M334,284 C350,326 332,364 282,378 C312,362 328,332 328,288 Z", 0.18),
            # Large rounded mouse ears with dark insides + spiky head tuft
            f'<ellipse cx="164" cy="184" rx="36" ry="42" transform="rotate(-28 164 184)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="166" cy="186" rx="20" ry="24" transform="rotate(-28 166 186)" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            f'<ellipse cx="266" cy="182" rx="36" ry="42" transform="rotate(26 266 182)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="264" cy="184" rx="20" ry="24" transform="rotate(26 264 184)" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            f'<polygon points="196,174 214,132 226,168 242,144 238,178" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Pointed mouse head with cream lower jaw & cute whiskers
            f'<path d="M140,258 C142,202 180,176 218,176 C258,176 286,208 282,258 C278,302 240,322 198,322 C158,322 138,296 140,258 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M144,268 C154,306 184,322 214,320 C248,318 274,298 278,268 C252,256 176,256 144,268 Z" fill="{c2}"/>',
            cel_highlight(192, 198, 22, 10, -20, 0.28),
            *fierce_eyes(184, 240, 236, w=28, h=16, iris=eye, sclera="#ffffff"),
            # Pink nose + big prominent buck tooth + whiskers
            f'<ellipse cx="206" cy="264" rx="8" ry="6" fill="#f472b6" stroke="{S}" stroke-width="4"/>',
            f'<rect x="196" y="276" width="22" height="24" rx="4" fill="#ffffff" stroke="{S}" stroke-width="5"/>',
            f'<line x1="207" y1="276" x2="207" y2="300" stroke="{S}" stroke-width="3.5"/>',
            f'<path d="M154,274 L106,262 M152,286 L108,294 M268,274 L314,262 M268,286 L312,294" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 20:  # Raticate: stout fierce rat sitting upright with long scaly tail, triple whiskers & giant incisors
        s += [
            # Thick long cream scaly tail arching behind
            f'<path d="M312,354 C378,358 424,306 420,226 C418,194 400,192 394,218 C388,282 356,320 304,324 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Webbed sturdy hind feet
            f'<path d="M168,386 L232,386 L238,414 L152,414 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M276,386 L340,386 L356,414 L270,414 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Stout muscular upright body with shaggy cheek/hip fur & cream belly
            f'<path d="M158,282 C154,216 202,190 256,190 C310,190 358,216 354,282 C352,350 324,394 256,396 C188,394 160,350 158,282 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M188,276 C184,334 206,382 256,386 C306,382 328,334 324,276 C302,256 210,256 188,276 Z" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            cel_shadow("M346,256 C358,314 334,376 266,392 C308,374 336,326 338,264 Z", 0.20),
            # Front clawed rat paws held near chest
            f'<path d="M172,294 C150,308 152,334 178,340 C196,342 208,324 204,304 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M340,294 C362,308 360,334 334,340 C316,342 304,324 308,304 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Ragged spiky ears
            f'<path d="M174,174 L144,114 L186,136 L196,118 L216,160 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M338,174 L368,114 L326,136 L316,118 L296,160 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="178,162 162,132 198,154" fill="{c3}"/><polygon points="334,162 350,132 314,154" fill="{c3}"/>',
            # Broad fierce rat head with cream muzzle
            f'<path d="M160,214 C164,158 206,136 256,136 C306,136 348,158 352,214 C354,264 314,290 256,290 C198,290 158,264 160,214 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M178,242 C194,278 224,288 256,288 C288,288 318,278 334,242 C300,224 212,224 178,242 Z" fill="{c2}"/>',
            cel_highlight(224, 162, 26, 11, -18, 0.25),
            *fierce_eyes(218, 294, 202, w=34, h=18, iris=eye, sclera="#ffffff"),
            # Wide pink-brown nose + OVERSIZED twin buck incisors + sweeping triple whiskers!
            f'<ellipse cx="256" cy="232" rx="12" ry="8" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<rect x="234" y="246" width="44" height="36" rx="5" fill="#ffffff" stroke="{S}" stroke-width="6"/>',
            f'<line x1="256" y1="246" x2="256" y2="282" stroke="{S}" stroke-width="4.5"/>',
            f'<path d="M168,236 L98,216 M164,250 L94,250 M168,264 L104,284" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
            f'<path d="M344,236 L414,216 M348,250 L418,250 M344,264 L408,284" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 25:  # Pikachu: flagship studio cel-shaded anime-chibi icon!
        s += [
            # Iconic jagged lightning-bolt tail with brown base (c3) sweeping dynamically behind!
            f'<polygon points="298,350 334,314 322,296 368,252 350,236 426,154 446,216 394,256 410,276 356,318 366,334 316,368" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="298,350 334,314 344,328 316,368" fill="{c3}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            # Long expressive rabbit-mouse ears with crisp black tips!
            f'<path d="M196,178 C164,130 136,78 122,54 C154,66 192,102 224,158 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M150,104 C136,78 126,64 122,54 C146,64 166,80 182,100 Z" fill="{S}"/>',
            f'<path d="M306,174 C344,130 380,92 406,72 C394,110 362,154 318,192 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M362,110 C382,90 396,80 406,72 C398,96 386,118 372,136 Z" fill="{S}"/>',
            # Cute pointed hind feet
            f'<ellipse cx="196" cy="404" rx="34" ry="16" transform="rotate(-10 196 404)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="308" cy="404" rx="34" ry="16" transform="rotate(10 308 404)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            # Pear-shaped plump cel-shaded Pikachu body
            f'<path d="M174,274 C162,326 174,394 252,398 C330,394 342,326 330,274 C316,238 188,238 174,274 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_shadow("M326,282 C340,336 318,386 254,396 C296,384 318,342 318,288 Z", 0.16),
            # Subtle brown back-stripe peeks on side
            f'<path d="M312,306 Q326,304 330,318 M314,332 Q328,330 330,342" fill="none" stroke="{c3}" stroke-width="8" stroke-linecap="round"/>',
            # Adorable round head with chubby electric cheeks
            f'<path d="M162,216 C162,158 202,134 252,134 C302,134 342,158 342,216 C342,262 312,286 252,286 C192,286 162,262 162,216 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(218, 160, 28, 12, -22, 0.34),
            cel_shadow("M336,204 C342,248 312,280 256,284 C298,274 326,246 330,206 Z", 0.14),
            # Big sparkling flagship anime eyes + rosy glowing red electric cheeks!
            f'<circle cx="212" cy="214" r="17" fill="{eye}"/><circle cx="292" cy="214" r="17" fill="{eye}"/>',
            f'<circle cx="206" cy="207" r="6.5" fill="#ffffff"/><circle cx="286" cy="207" r="6.5" fill="#ffffff"/>',
            f'<circle cx="217" cy="221" r="2.8" fill="#ffffff" opacity="0.85"/><circle cx="297" cy="221" r="2.8" fill="#ffffff" opacity="0.85"/>',
            f'<circle cx="184" cy="246" r="21" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="320" cy="246" r="21" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="178" cy="239" rx="6" ry="3.5" fill="#ffffff" opacity="0.45"/>',
            f'<ellipse cx="314" cy="239" rx="6" ry="3.5" fill="#ffffff" opacity="0.45"/>',
            # Cute triangular nose + cheerful ':3' smile
            f'<polygon points="246,226 258,226 252,234" fill="{S}"/>',
            f'<path d="M232,246 Q242,256 252,246 Q262,256 272,246" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round"/>',
            # Raised cheerful front paws cleanly anchored to torso
            f'<path d="M188,292 C164,306 164,332 188,338 C206,340 218,322 212,300 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M316,292 C340,306 340,332 316,338 C298,340 286,322 292,300 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 26:  # Raichu: sleek orange electric mouse with curled spiral ears, cream belly & long whip lightning tail!
        s += [
            # Long dark-brown/black whip-cord tail looping gracefully into a bold yellow lightning blade!
            f'<path d="M300,358 C362,366 404,324 398,256 C394,218 410,192 424,180" fill="none" stroke="{S}" stroke-width="18" stroke-linecap="round"/>',
            f'<path d="M300,358 C362,366 404,324 398,256 C394,218 410,192 424,180" fill="none" stroke="{eye}" stroke-width="8" stroke-linecap="round"/>',
            f'<polygon points="392,198 414,106 468,152 432,168 456,216 386,208" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Iconic curled brown ears with yellow inner spiral curve
            f'<path d="M192,162 C152,130 124,96 138,70 C156,58 192,86 218,144 Z" fill="{eye}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M150,86 C140,104 162,124 184,116" fill="none" stroke="{c3}" stroke-width="9" stroke-linecap="round"/>',
            f'<path d="M312,162 C352,130 380,96 366,70 C348,58 312,86 286,144 Z" fill="{eye}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M354,86 C364,104 342,124 320,116" fill="none" stroke="{c3}" stroke-width="9" stroke-linecap="round"/>',
            # Long brown-and-cream hind feet
            f'<ellipse cx="192" cy="404" rx="44" ry="18" transform="rotate(-12 192 404)" fill="{eye}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="176" cy="402" rx="18" ry="10" fill="{c2}"/>',
            f'<ellipse cx="312" cy="404" rx="44" ry="18" transform="rotate(12 312 404)" fill="{eye}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="328" cy="402" rx="18" ry="10" fill="{c2}"/>',
            # Sleek pear-shaped orange torso + big cream belly
            f'<path d="M174,256 C158,314 174,394 252,398 C330,394 346,314 330,256 C312,226 192,226 174,256 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<ellipse cx="252" cy="332" rx="54" ry="56" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            cel_shadow("M328,274 C344,330 322,384 258,396 C298,382 322,336 320,280 Z", 0.18),
            # Connected paws with dark brown tips
            f'<path d="M188,276 C156,292 152,322 178,330 C198,332 212,312 208,288 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<ellipse cx="168" cy="316" rx="14" ry="12" fill="{eye}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M316,276 C348,292 352,322 326,330 C306,332 292,312 296,288 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<ellipse cx="336" cy="316" rx="14" ry="12" fill="{eye}" stroke="{S}" stroke-width="5"/>',
            # Expressive orange head + yellow cheek pouches + happy grin
            f'<path d="M168,200 C168,144 206,124 252,124 C298,124 336,144 336,200 C336,246 306,268 252,268 C198,268 168,246 168,200 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(222, 148, 24, 11, -20, 0.30),
            *cute_eyes(214, 290, 194, r=14, iris="#1e293b", sclera="#ffffff"),
            f'<circle cx="188" cy="228" r="20" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="316" cy="228" r="20" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<polygon points="246,210 258,210 252,218" fill="{S}"/>',
            f'<path d="M234,230 Q252,246 270,230" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 29:  # Nidoran♀: cute blue/lavender quadruped rabbit with broad ears, whiskers, horn & back spots
        s += [
            # Small dorsal poison spines along back
            f'<polygon points="282,226 304,196 312,232" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="312,242 338,220 338,256" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Back sturdy legs
            f'<path d="M294,332 L346,332 C354,364 348,396 330,404 L294,404 C286,384 288,356 294,332 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Plump rabbit-like quadruped body + darker patches
            f'<path d="M164,292 C170,236 226,218 292,228 C344,238 372,284 358,342 C340,382 268,390 198,384 C164,376 156,334 164,292 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<ellipse cx="314" cy="292" rx="22" ry="15" transform="rotate(-14 314 292)" fill="{c2}"/>',
            f'<ellipse cx="278" cy="332" rx="14" ry="10" fill="{c2}"/>',
            cel_shadow("M352,292 C358,344 324,378 250,384 C298,374 334,344 344,298 Z", 0.18),
            # Front legs
            f'<path d="M164,332 L212,334 C216,368 210,398 196,408 L158,408 C150,386 154,356 164,332 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M238,338 L284,338 C288,372 282,400 268,410 L232,410 C226,388 228,360 238,338 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Large broad rounded Nidoran♀ ears tilted back with dark insides
            f'<path d="M158,214 C124,158 118,108 152,96 C188,92 206,144 206,192 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M156,194 C138,156 136,124 156,116 C176,114 188,148 188,184 Z" fill="{c2}"/>',
            f'<path d="M254,206 C284,148 308,104 338,112 C358,128 336,180 288,216 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M266,196 C286,154 306,126 324,132 C336,144 318,178 282,202 Z" fill="{c2}"/>',
            # Rounded head + small horn + twin whiskers + cute buck tooth
            f'<path d="M132,268 C134,212 174,188 218,188 C264,188 296,218 294,268 C292,312 254,332 208,332 C160,332 130,308 132,268 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="198,194 210,164 224,194" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            cel_highlight(182, 210, 22, 10, -18, 0.28),
            *cute_eyes(174, 248, 256, r=14, iris=eye, sclera="#ffffff"),
            f'<path d="M142,282 L106,274 M142,294 L108,302 M282,282 L316,274 M282,294 L314,302" fill="none" stroke="{c3}" stroke-width="6" stroke-linecap="round"/>',
            f'<path d="M188,296 Q210,308 232,296" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
            f'<rect x="202" y="300" width="16" height="14" rx="3" fill="#ffffff" stroke="{S}" stroke-width="4"/>',
        ]
        return s

    if dex == 30:  # Nidorina: stockier semi-bipedal armored rabbit-rhino with broad notched ears, cream belly & dorsal spines
        s += [
            # Dorsal row of back spines
            f'<polygon points="292,196 330,174 322,220" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<polygon points="316,242 356,228 342,272" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<polygon points="326,294 364,288 344,324" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Broad notched ears with dark teal/purple insides
            f'<path d="M188,162 C142,118 124,78 158,68 C194,68 220,116 226,158 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M182,148 C156,118 148,92 166,86 C188,88 206,120 210,148 Z" fill="{c2}"/>',
            f'<path d="M294,162 C338,118 358,78 324,68 C288,68 262,116 256,158 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M300,148 C326,118 334,92 316,86 C294,88 276,120 272,148 Z" fill="{c2}"/>',
            # Sturdy clawed legs
            f'<path d="M174,344 C162,374 166,404 188,416 L236,416 C238,392 228,364 218,344 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M284,344 C296,374 292,404 270,416 L320,416 C324,392 314,364 302,344 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="178,416 186,400 196,416" fill="#f8fafc" stroke="{S}" stroke-width="3.5"/>',
            f'<polygon points="208,416 216,400 226,416" fill="#f8fafc" stroke="{S}" stroke-width="3.5"/>',
            f'<polygon points="278,416 286,400 296,416" fill="#f8fafc" stroke="{S}" stroke-width="3.5"/>',
            f'<polygon points="302,416 310,400 320,416" fill="#f8fafc" stroke="{S}" stroke-width="3.5"/>',
            # Stocky upright torso + pale cream belly + dark shoulder patches
            f'<path d="M168,254 C158,316 178,386 248,390 C318,386 338,316 328,254 C312,216 184,216 168,254 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<ellipse cx="248" cy="322" rx="54" ry="56" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            f'<ellipse cx="184" cy="276" rx="16" ry="12" fill="{c2}"/><ellipse cx="312" cy="276" rx="16" ry="12" fill="{c2}"/>',
            cel_shadow("M322,268 C338,324 316,378 256,388 C294,376 318,332 316,274 Z", 0.18),
            # Connected sturdy arms
            f'<path d="M180,268 C144,282 138,312 162,324 C180,328 198,310 200,286 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M316,268 C352,282 358,312 334,324 C316,328 298,310 296,286 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Rounded armored head + cheek whiskers + red eyes + fangs
            f'<path d="M174,198 C174,148 206,128 248,128 C290,128 322,148 322,198 C322,240 292,260 248,260 C204,260 174,240 174,198 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(222, 152, 22, 10, -18, 0.28),
            *fierce_eyes(214, 282, 194, w=30, h=16, iris=eye, sclera="#ffffff"),
            f'<path d="M180,218 L144,212 M180,230 L146,238 M316,218 L352,212 M316,230 L350,238" fill="none" stroke="{c3}" stroke-width="5.5" stroke-linecap="round"/>',
            f'<path d="M220,228 Q248,244 276,228" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
            f'<polygon points="232,232 238,244 244,234" fill="#ffffff" stroke="{S}" stroke-width="3"/>',
            f'<polygon points="252,234 258,244 264,232" fill="#ffffff" stroke="{S}" stroke-width="3"/>',
        ]
        return s

    if dex == 34:  # Nidoking: towering armored kaiju-rhino with huge horn, spiked ears, ribbed plate chest & heavy tail
        s += [
            # Massive heavy sweeping spiked tail
            f'<path d="M308,354 C378,366 432,332 444,274 C446,258 424,262 412,286 C394,318 358,334 308,326 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Dorsal back spikes
            f'<polygon points="292,162 342,142 324,192" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="318,214 366,204 342,248" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Giant pillar legs with single big white toe-claw
            f'<path d="M164,334 C150,368 154,404 178,420 L234,420 C238,392 226,358 214,336 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M286,334 C300,368 296,404 272,420 L330,420 C334,392 322,358 310,336 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="176,420 194,396 212,420" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<polygon points="288,420 306,396 324,420" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            # Powerful kaiju torso + segmented pale-cream armored chest/belly plates
            f'<path d="M162,248 C152,314 176,390 250,394 C324,390 348,314 338,248 C320,204 180,204 162,248 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M196,246 C192,312 206,374 250,384 C294,374 308,312 304,246 C284,232 216,232 196,246 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M204,282 Q250,296 296,282 M204,316 Q250,330 296,316 M214,350 Q250,362 286,350" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
            cel_shadow("M332,262 C348,324 322,382 260,392 C302,378 326,330 324,268 Z", 0.20),
            # Muscular spiked arms with clawed hands
            f'<path d="M174,250 C128,256 106,286 116,322 C136,332 162,314 186,286 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M326,250 C372,256 394,286 384,322 C364,332 338,314 314,286 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="116,320 98,334 128,332" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            f'<polygon points="384,320 402,334 372,332" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            # Large jagged ears with teal insides (c3) + armored head crest
            f'<path d="M192,158 L130,86 L196,112 L222,142 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="188,148 152,106 202,126" fill="{c3}"/>',
            f'<path d="M308,158 L370,86 L304,112 L278,142 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="312,148 348,106 298,126" fill="{c3}"/>',
            # Fierce armored rhino head + HUGE signature silver horn + fanged roaring mouth
            f'<path d="M178,192 C178,136 212,114 250,114 C288,114 322,136 322,192 C322,236 292,254 250,254 C208,254 178,236 178,192 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="236,150 250,64 264,150" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            cel_highlight(224, 138, 18, 8, -20, 0.28),
            *fierce_eyes(214, 286, 184, w=34, h=18, iris=eye, sclera="#ffffff"),
            f'<path d="M208,216 Q250,244 292,216 Q286,238 250,242 Q214,238 208,216 Z" fill="#9f1239" stroke="{S}" stroke-width="5.5"/>',
            f'<polygon points="222,218 230,234 238,221" fill="#ffffff" stroke="{S}" stroke-width="3"/>',
            f'<polygon points="262,221 270,234 278,218" fill="#ffffff" stroke="{S}" stroke-width="3"/>',
        ]
        return s

    if dex == 35:  # Clefairy: plump pink star-fairy with spiral curl, brown/green ear tips, small wings & spiral tail
        s += [
            # Small cute fairy wings peeking behind shoulders
            f'<path d="M176,250 C136,216 110,234 128,274 C118,292 146,304 178,292 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M336,250 C376,216 402,234 384,274 C394,292 366,304 334,292 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Curled spiral fairy tail behind hip
            f'<path d="M324,334 C378,334 402,286 382,256 C366,238 342,254 348,274 C354,286 368,284 368,274" '
            f'fill="none" stroke="{S}" stroke-width="26" stroke-linecap="round"/>',
            f'<path d="M324,334 C378,334 402,286 382,256 C366,238 342,254 348,274 C354,286 368,284 368,274" '
            f'fill="none" stroke="{c1}" stroke-width="13" stroke-linecap="round"/>',
            # Stubby pointed fairy ears with brown/green tips (c2)
            f'<path d="M178,198 L134,126 L216,164 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="154,158 134,126 178,146" fill="{c2}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<path d="M334,198 L378,126 L296,164 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="358,158 378,126 334,146" fill="{c2}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            # Cute round stubby feet
            f'<ellipse cx="206" cy="396" rx="34" ry="20" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="306" cy="396" rx="34" ry="20" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            # Plump star-shaped round fairy body
            f'<path d="M160,278 C154,202 198,156 256,156 C314,156 358,202 352,278 C346,356 312,392 256,392 C200,392 166,356 160,278 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(218, 198, 28, 14, -22, 0.32),
            cel_shadow("M346,256 C356,326 324,382 258,390 C304,376 334,328 338,262 Z", 0.16),
            # Signature big spiral forehead hair curl
            f'<path d="M238,164 C236,122 284,114 290,148 C294,174 266,184 256,168 C250,158 262,148 270,156" '
            f'fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linecap="round"/>',
            # Chubby raised fairy arms
            f'<path d="M172,276 C132,268 122,294 146,314 C164,322 184,310 186,292 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M340,276 C380,268 390,294 366,314 C348,322 328,310 326,292 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Sweet expressive eyes, rosy cheeks & joyful smile
            *cute_eyes(218, 294, 242, r=12.5, iris=eye, sclera="#ffffff", blush=c3),
            f'<path d="M238,274 Q256,294 274,274" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
        ]
        return s

    if dex == 36:  # Clefable: taller graceful pink fairy with scalloped 3-point wings, tall ears & big spiral curl
        s += [
            # Large scalloped 3-point fairy wings sweeping behind!
            f'<path d="M190,248 C130,178 72,188 86,246 C70,272 94,306 126,298 C134,324 166,324 194,296 Z" '
            f'fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M322,248 C382,178 440,188 426,246 C442,272 418,306 386,298 C378,324 346,324 318,296 Z" '
            f'fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Large curled spiral tail
            f'<path d="M316,348 C376,352 412,302 394,264 C378,240 348,258 356,282 C362,296 378,294 378,282" '
            f'fill="none" stroke="{S}" stroke-width="26" stroke-linecap="round"/>',
            f'<path d="M316,348 C376,352 412,302 394,264 C378,240 348,258 356,282 C362,296 378,294 378,282" '
            f'fill="none" stroke="{c1}" stroke-width="13" stroke-linecap="round"/>',
            # Taller pointed fairy ears with brown/green tips (c2)
            f'<path d="M188,184 L132,90 L224,148 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="158,134 132,90 184,122" fill="{c2}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<path d="M324,184 L380,90 L288,148 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="354,134 380,90 328,122" fill="{c2}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            # Slender poised fairy legs & feet
            f'<path d="M196,354 C188,382 192,408 214,416 L242,416 C244,394 238,370 232,354 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M316,354 C324,382 320,408 298,416 L270,416 C268,394 274,370 280,354 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Graceful pear-ovoid fairy body
            f'<path d="M174,254 C172,180 208,144 256,144 C304,144 340,180 338,254 C336,336 308,384 256,384 C204,384 176,336 174,254 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(222, 186, 26, 13, -22, 0.30),
            cel_shadow("M332,244 C342,314 316,374 258,382 C300,368 324,316 326,250 Z", 0.16),
            # Prominent spiral forehead curl
            f'<path d="M236,154 C234,106 288,100 294,138 C298,166 268,176 258,158 C252,148 264,138 272,146" '
            f'fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linecap="round"/>',
            # Graceful poised fairy arms
            f'<path d="M180,256 C142,268 134,298 158,312 C176,316 194,298 196,276 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M332,256 C370,268 378,298 354,312 C336,316 318,298 316,276 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Gentle serene eyes + blush + smile
            *cute_eyes(220, 292, 224, r=12.5, iris=eye, sclera="#ffffff", blush="#fb7185"),
            f'<path d="M236,256 Q256,272 276,256" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 37:  # Vulpix: adorable sitting fox with fan of 6 curled orange/gold tails & 3 curled head tufts!
        s += [
            # Fan of 6 lush curled tails arching behind like a peacock fan!
            f'<path d="M284,324 C324,264 338,176 300,148 C274,142 268,176 288,186" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M294,326 C356,270 390,192 356,162 C332,152 320,182 340,196" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M300,334 C378,290 426,226 398,194 C374,182 358,208 378,224" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M304,344 C386,322 440,274 422,238 C402,222 380,244 398,262" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M302,354 C380,352 430,324 418,288 C402,272 380,288 394,306" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M296,364 C362,380 410,368 402,334 C390,318 368,330 378,346" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linecap="round" stroke-linejoin="round"/>',
            # Slender seated fox torso & cream belly
            f'<path d="M174,306 C176,262 214,242 262,256 C306,270 326,316 312,366 C294,394 236,396 190,384 C170,372 170,338 174,306 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<ellipse cx="216" cy="322" rx="30" ry="38" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            cel_shadow("M306,294 C322,334 306,374 260,388 C288,372 304,340 302,298 Z", 0.18),
            # Delicate front & back fox paws
            f'<path d="M180,338 L174,408 L204,408 L208,342 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M220,342 L218,410 L248,410 L246,342 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<ellipse cx="288" cy="396" rx="28" ry="15" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            # Pointed fox ears with dark insides
            f'<path d="M168,200 L144,126 L208,168 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="170,188 156,144 196,170" fill="{eye}"/>',
            f'<path d="M258,194 L292,126 L226,166 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="256,184 276,144 238,168" fill="{eye}"/>',
            # Cute fox head + 3 iconic curled orange forehead tufts!
            f'<path d="M150,236 C152,184 186,164 218,164 C254,164 282,190 278,238 C274,276 244,294 212,294 C176,294 148,272 150,236 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M196,172 C178,136 206,118 220,144 C216,116 248,118 242,148 C264,130 278,158 250,174 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            cel_highlight(190, 192, 18, 9, -20, 0.28),
            *cute_eyes(188, 242, 232, r=14, iris=eye, sclera="#ffffff"),
            f'<polygon points="208,250 220,250 214,258" fill="{S}"/>',
            f'<path d="M198,266 Q214,278 230,266" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 38:  # Ninetales: ethereal majestic kitsune with 9 sweeping colored-tip tails, lush mane & ruby eyes!
        s += [
            # Grand radial fan of 9 undulating flowing kitsune tails with distinct colored tips (c3)!
            f'<path d="M262,318 C206,226 122,158 76,198 C98,246 154,294 244,328 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M108,184 C92,184 82,190 76,198 C86,216 100,232 118,246 C110,224 106,204 108,184 Z" fill="{c3}"/>',
            f'<path d="M262,312 C226,204 166,110 116,134 C122,192 170,262 248,320 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M150,126 C134,124 124,128 116,134 C120,154 128,174 142,192 C142,168 144,146 150,126 Z" fill="{c3}"/>',
            f'<path d="M264,308 C258,190 228,88 184,96 C178,158 206,242 254,316 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M214,96 C202,92 192,94 184,96 C182,118 186,140 196,160 C202,136 208,116 214,96 Z" fill="{c3}"/>',
            f'<path d="M268,308 C294,190 318,88 358,98 C354,162 324,244 276,316 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M328,98 C340,94 350,96 358,98 C358,120 354,142 344,162 C338,138 334,118 328,98 Z" fill="{c3}"/>',
            f'<path d="M274,314 C326,208 386,122 426,146 C418,204 368,270 286,322 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M394,136 C408,136 418,140 426,146 C424,166 416,184 402,202 C402,178 400,156 394,136 Z" fill="{c3}"/>',
            f'<path d="M278,324 C346,244 422,188 456,222 C438,274 378,318 290,336 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M424,208 C438,210 448,214 456,222 C448,242 436,258 420,272 C424,248 426,228 424,208 Z" fill="{c3}"/>',
            f'<path d="M280,338 C356,294 426,274 446,312 C422,354 358,368 286,356 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M416,294 C430,298 440,304 446,312 C436,330 422,342 404,350 C412,330 416,312 416,294 Z" fill="{c3}"/>',
            # Slender poised fox legs & seated body
            f'<path d="M188,328 L178,414 L208,414 L216,334 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M236,334 L232,416 L262,416 L264,334 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M174,316 C178,266 218,246 266,262 C308,278 320,330 300,378 C280,398 218,396 184,380 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Lush fluffy chest mane
            f'<path d="M168,262 C188,236 254,236 276,264 C284,296 264,324 222,334 C180,324 162,296 168,262 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            cel_shadow("M272,270 C282,302 260,326 222,332 C250,322 268,300 268,274 Z", 0.16),
            # Noble sweeping kitsune head crest, pointed ears & piercing ruby eyes!
            f'<path d="M196,174 C214,126 264,116 298,144 C272,148 250,162 238,184 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M182,192 L156,128 L212,168 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M254,190 L282,128 L228,168 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M166,220 C168,176 196,158 220,158 C246,158 272,178 270,222 C266,256 242,272 220,276 C196,272 166,254 166,220 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(204, 180, 18, 8, -22, 0.34),
            *fierce_eyes(196, 244, 214, w=26, h=14, iris=eye, sclera="#ffffff"),
            f'<polygon points="214,244 226,244 220,252" fill="{S}"/>',
        ]
        return s

    if dex == 39:  # Jigglypuff: iconic round singing balloon-puff with big spiral tuft, pointed ears & huge turquoise/green eyes!
        s += [
            # Pointed cat-like ears with dark interiors
            f'<path d="M168,188 L128,112 L214,148 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="168,176 144,132 200,154" fill="#1e293b"/>',
            f'<path d="M344,188 L384,112 L298,148 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="344,176 368,132 312,154" fill="#1e293b"/>',
            # Cute flat pink feet
            f'<ellipse cx="198" cy="400" rx="40" ry="18" transform="rotate(-10 198 400)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="314" cy="400" rx="40" ry="18" transform="rotate(10 314 400)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            # Plush spherical cel-shaded balloon body
            f'<path d="M132,270 C132,188 186,140 256,140 C326,140 380,188 380,270 C380,348 326,396 256,396 C186,396 132,348 132,270 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_highlight(204, 192, 34, 16, -26, 0.36),
            cel_shadow("M372,248 C382,326 334,386 258,394 C312,382 356,330 364,254 Z", 0.16),
            # Signature big bouncy curled forehead tuft!
            f'<path d="M224,158 C214,108 278,96 296,136 C308,166 276,196 244,186 C228,178 238,154 258,158" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linecap="round"/>',
            # Little stubby outstretched singing arms
            f'<path d="M148,290 C108,284 98,314 126,332 C146,338 164,322 164,302 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M364,290 C404,284 414,314 386,332 C366,338 348,322 348,302 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # HUGE shimmering iconic Jigglypuff eyes (turquoise Normal / emerald Shiny!)
            f'<circle cx="204" cy="264" r="38" fill="#ffffff" stroke="{S}" stroke-width="6.5"/>',
            f'<circle cx="206" cy="264" r="27" fill="{eye}" stroke="{S}" stroke-width="3.5"/>',
            f'<circle cx="208" cy="266" r="14" fill="{c3}"/>',
            f'<circle cx="194" cy="250" r="10" fill="#ffffff"/><circle cx="218" cy="276" r="4.5" fill="#ffffff" opacity="0.9"/>',
            f'<circle cx="308" cy="264" r="38" fill="#ffffff" stroke="{S}" stroke-width="6.5"/>',
            f'<circle cx="306" cy="264" r="27" fill="{eye}" stroke="{S}" stroke-width="3.5"/>',
            f'<circle cx="304" cy="266" r="14" fill="{c3}"/>',
            f'<circle cx="294" cy="250" r="10" fill="#ffffff"/><circle cx="318" cy="276" r="4.5" fill="#ffffff" opacity="0.9"/>',
            # Sweet cheerful singing smile
            f'<path d="M238,314 Q256,334 274,314" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
        ]
        return s

    if dex == 41:  # Zubat: dynamic swooping eyeless bat with scalloped purple/lime wings, radar ears & twin tail ribbons
        s += [
            # Wide scalloped bat wings spread dynamically in flight!
            f'<path d="M230,246 C174,142 94,104 42,148 C56,198 76,242 96,294 C124,264 152,272 172,300 C192,278 214,272 232,276 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M230,246 C174,142 94,104 42,148 C90,140 156,174 222,256 Z" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M126,154 L98,278 M174,196 L168,288" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
            f'<path d="M282,246 C338,142 418,104 470,148 C456,198 436,242 416,294 C388,264 360,272 340,300 C320,278 298,272 280,276 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M282,246 C338,142 418,104 470,148 C422,140 356,174 290,256 Z" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M386,154 L414,278 M338,196 L344,288" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
            # Twin streaming ribbon-like bat tail-legs
            f'<path d="M242,318 C228,368 206,402 184,424 C216,412 240,380 254,328 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M270,318 C284,368 306,402 328,424 C296,412 272,380 258,328 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Large pointed radar ears with purple/lime insides
            f'<path d="M226,196 L192,102 L248,176 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="224,184 204,126 240,174" fill="{c2}"/>',
            f'<path d="M286,196 L320,102 L264,176 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="288,184 308,126 272,174" fill="{c2}"/>',
            # Compact aerodynamic eyeless bat body + wide fanged open mouth!
            f'<path d="M214,242 C214,196 234,174 256,174 C278,174 298,196 298,242 C298,298 282,334 256,334 C230,334 214,298 214,242 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(242, 202, 16, 9, -20, 0.30),
            cel_shadow("M294,234 C300,282 284,324 256,332 C276,322 288,284 290,238 Z", 0.20),
            # Canonical eyeless brow ridge + wide open crimson mouth with 4 sharp fangs
            f'<path d="M228,224 Q256,236 284,224" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
            f'<path d="M224,252 Q256,238 288,252 Q284,296 256,298 Q228,296 224,252 Z" fill="#9f1239" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<polygon points="234,252 240,272 248,252" fill="{eye}" stroke="{S}" stroke-width="3"/>',
            f'<polygon points="264,252 272,272 278,252" fill="{eye}" stroke="{S}" stroke-width="3"/>',
            f'<polygon points="238,292 244,278 250,294" fill="{eye}" stroke="{S}" stroke-width="3"/>',
            f'<polygon points="262,294 268,278 274,292" fill="{eye}" stroke="{S}" stroke-width="3"/>',
        ]
        return s

    if dex == 42:  # Golbat: menacing giant-jawed bat with huge jagged wings, fierce eyes, gaping fanged mouth & feet
        s += [
            # Huge jagged bat wings spread wide
            f'<path d="M196,226 C140,126 70,96 32,148 C48,202 68,248 82,306 C114,274 142,282 164,314 C180,290 194,282 206,282 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M196,226 C140,126 70,96 32,148 C82,136 138,168 190,236 Z" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M110,148 L86,288 M152,190 L156,298" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
            f'<path d="M316,226 C372,126 442,96 480,148 C464,202 444,248 430,306 C398,274 370,282 348,314 C332,290 318,282 306,282 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M316,226 C372,126 442,96 480,148 C430,136 374,168 322,236 Z" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M402,148 L426,288 M360,190 L356,298" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
            # Dangling clawed bat feet below body
            f'<path d="M222,364 L204,414 M204,414 L188,424 M204,414 L214,426" fill="none" stroke="{S}" stroke-width="11" stroke-linecap="round"/>',
            f'<path d="M222,364 L204,414 M204,414 L188,424 M204,414 L214,426" fill="none" stroke="{c1}" stroke-width="5.5" stroke-linecap="round"/>',
            f'<path d="M290,364 L308,414 M308,414 L298,426 M308,414 L324,424" fill="none" stroke="{S}" stroke-width="11" stroke-linecap="round"/>',
            f'<path d="M290,364 L308,414 M308,414 L298,426 M308,414 L324,424" fill="none" stroke="{c1}" stroke-width="5.5" stroke-linecap="round"/>',
            # Sharp small bat ears
            f'<polygon points="210,164 190,114 234,150" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="302,164 322,114 278,150" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Chunky round bat torso-head dominated by giant gaping mouth!
            f'<path d="M182,256 C182,180 212,144 256,144 C300,144 330,180 330,256 C330,334 300,376 256,376 C212,376 182,334 182,256 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_highlight(232, 168, 22, 10, -20, 0.28),
            # Fierce narrow angled eyes above the giant mouth
            *fierce_eyes(224, 288, 198, w=34, h=16, iris="#0f172a", sclera=eye),
            # Giant gaping crimson mouth with tongue & 4 massive white fangs!
            f'<path d="M198,236 Q256,216 314,236 C322,310 302,356 256,358 C210,356 190,310 198,236 Z" '
            f'fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M224,334 Q256,304 288,334 Q256,356 224,334 Z" fill="#fb7185" stroke="{S}" stroke-width="4.5"/>',
            f'<polygon points="210,236 222,276 238,236" fill="#ffffff" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<polygon points="274,236 290,276 302,236" fill="#ffffff" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<polygon points="214,344 226,306 238,348" fill="#ffffff" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<polygon points="274,348 286,306 298,344" fill="#ffffff" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 52:  # Meowth: mischievous bipedal alley-cat with golden Koban coin, big ears, whiskers & curled tail!
        s += [
            # Long curled spiral cat tail with dark brown/rose tip (c2)
            f'<path d="M294,352 C356,356 402,306 394,244 C388,202 350,192 342,222 C338,238 356,250 368,238" '
            f'fill="none" stroke="{S}" stroke-width="22" stroke-linecap="round"/>',
            f'<path d="M294,352 C356,356 402,306 394,244 C388,202 350,192 342,222 C338,238 356,250 368,238" '
            f'fill="none" stroke="{c1}" stroke-width="10" stroke-linecap="round"/>',
            f'<path d="M394,244 C388,202 350,192 342,222 C338,238 356,250 368,238" fill="none" stroke="{c2}" stroke-width="10" stroke-linecap="round"/>',
            # Hind legs with dark brown/rose tipped paws
            f'<path d="M204,354 L196,408 L234,408 L236,358 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="212" cy="406" rx="22" ry="12" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<path d="M276,358 L278,408 L316,408 L308,354 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="300" cy="406" rx="22" ry="12" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            # Sleek cream feline torso
            f'<path d="M206,274 C194,316 202,366 256,370 C310,366 318,316 306,274 C290,256 222,256 206,274 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_shadow("M302,282 C314,322 302,358 258,368 C286,358 298,326 298,286 Z", 0.16),
            # Scheming raised front paws
            f'<path d="M208,286 C170,294 160,320 182,332 C198,336 216,318 216,298 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M304,286 C342,294 352,320 330,332 C314,336 296,318 296,298 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Big triangular black/brown-backed cat ears with pink insides
            f'<path d="M180,194 L144,104 L224,154 Z" fill="{S}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="184,180 162,126 212,158" fill="#f472b6"/>',
            f'<path d="M332,194 L368,104 L288,154 Z" fill="{S}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="328,180 350,126 300,158" fill="#f472b6"/>',
            # Round mischievous cat head
            f'<ellipse cx="256" cy="212" rx="82" ry="66" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_highlight(222, 174, 24, 11, -18, 0.30),
            # Gleaming golden oval Koban forehead coin!
            f'<ellipse cx="256" cy="166" rx="18" ry="26" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<line x1="256" y1="152" x2="256" y2="180" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
            # Double long whiskers on cheeks & forehead
            f'<path d="M174,212 L116,200 M176,228 L120,238 M338,212 L396,200 M336,228 L392,238" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
            f'<path d="M230,152 L212,118 M282,152 L300,118" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
            # Sly cat eyes + wide grinning fanged mouth
            f'<ellipse cx="218" cy="214" rx="16" ry="20" fill="#ffffff" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="220" cy="214" rx="5.5" ry="15" fill="{eye}"/>',
            f'<ellipse cx="294" cy="214" rx="16" ry="20" fill="#ffffff" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="292" cy="214" rx="5.5" ry="15" fill="{eye}"/>',
            f'<circle cx="214" cy="206" r="4" fill="#ffffff"/><circle cx="288" cy="206" r="4" fill="#ffffff"/>',
            f'<path d="M216,244 Q256,268 296,244" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
            f'<polygon points="228,249 235,262 242,253" fill="#ffffff" stroke="{S}" stroke-width="3"/>',
            f'<polygon points="270,253 277,262 284,249" fill="#ffffff" stroke="{S}" stroke-width="3"/>',
        ]
        return s

    if dex == 53:  # Persian: regal haughty panther-cat seated gracefully with ruby forehead jewel & arched tail!
        s += [
            # Long graceful curling panther tail
            f'<path d="M306,368 C374,366 420,308 412,232 C406,184 374,174 366,204 C362,220 380,232 392,220" '
            f'fill="none" stroke="{S}" stroke-width="22" stroke-linecap="round"/>',
            f'<path d="M306,368 C374,366 420,308 412,232 C406,184 374,174 366,204 C362,220 380,232 392,220" '
            f'fill="none" stroke="{c1}" stroke-width="10" stroke-linecap="round"/>',
            # Seated muscular feline haunches & elegant slender torso
            f'<path d="M188,314 C194,256 232,236 278,252 C318,266 336,322 316,384 C296,406 232,406 196,392 C180,378 182,344 188,314 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_shadow("M310,286 C328,332 314,380 264,398 C294,380 310,342 308,294 Z", 0.16),
            # Long poised front panther legs with delicate paws
            f'<path d="M196,294 L188,412 L220,412 L228,298 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M244,298 L244,414 L276,414 L274,298 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="200" cy="412" rx="22" ry="10" fill="{c1}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="258" cy="414" rx="22" ry="10" fill="{c1}" stroke="{S}" stroke-width="6"/>',
            # Sharp black/pink-rimmed panther ears
            f'<path d="M182,186 L154,112 L218,154 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="184,176 168,132 208,158" fill="{c1}"/>',
            f'<path d="M286,186 L314,112 L250,154 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="284,176 300,132 260,158" fill="{c1}"/>',
            # Regal triangular cat head + glowing ruby-red forehead jewel (c2)!
            f'<path d="M168,208 C170,158 202,142 234,142 C266,142 298,158 300,208 C296,252 266,268 234,272 C202,268 172,252 168,208 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(208, 166, 20, 9, -18, 0.34),
            f'<ellipse cx="234" cy="176" rx="11" ry="14" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="230" cy="171" r="3.5" fill="#ffffff" opacity="0.8"/>',
            # Triple sweeping feline whiskers
            f'<path d="M172,216 L112,202 M170,228 L110,228 M174,240 L118,256" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
            f'<path d="M296,216 L356,202 M298,228 L358,228 M294,240 L350,256" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
            # Haughty half-lidded feline crimson-slit eyes + proud smug smile
            *fierce_eyes(202, 266, 208, w=30, h=14, iris=eye, sclera="#ffffff"),
            f'<polygon points="228,232 240,232 234,240" fill="#f472b6" stroke="{S}" stroke-width="3"/>',
            f'<path d="M214,248 Q224,256 234,248 Q244,256 254,248" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 56:  # Mankey: shaggy furious pig-monkey with spiky furball body, pink snout, angry brow & curling tail
        s += [
            # Long curling monkey tail with dark tip
            f'<path d="M322,318 C386,314 422,252 406,192 C394,158 358,158 354,186 C352,202 370,210 378,198" '
            f'fill="none" stroke="{S}" stroke-width="22" stroke-linecap="round"/>',
            f'<path d="M322,318 C386,314 422,252 406,192 C394,158 358,158 354,186 C352,202 370,210 378,198" '
            f'fill="none" stroke="{c1}" stroke-width="10" stroke-linecap="round"/>',
            f'<path d="M406,192 C394,158 358,158 354,186 C352,202 370,210 378,198" fill="none" stroke="{c2}" stroke-width="10" stroke-linecap="round"/>',
            # Agile monkey legs & feet
            f'<path d="M212,340 C200,368 192,394 176,408 L224,408 C228,386 232,362 234,344 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M292,340 C304,368 312,394 328,408 L280,408 C276,386 272,362 270,344 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Triangular pig ears with pink insides
            f'<path d="M180,192 L148,128 L216,162 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="182,180 164,144 204,164" fill="{c3}"/>',
            f'<path d="M324,192 L356,128 L288,162 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="322,180 340,144 300,164" fill="{c3}"/>',
            # Shaggy spiky furball body (distinct spiky silhouette — NOT a circle!)
            f'<path d="M168,236 L148,220 L164,264 L144,284 L168,308 L162,334 L198,342 L220,364 L252,352 L284,364 L306,342 L342,334 '
            f'L336,308 L360,284 L340,264 L356,220 L336,236 L326,184 L292,166 L268,144 L252,164 L236,144 L212,166 L178,184 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(222, 186, 26, 12, -20, 0.30),
            cel_shadow("M336,256 C348,308 320,350 256,356 C296,344 324,310 328,262 Z", 0.16),
            # Connected fighting arms with clenched boxing fists
            f'<path d="M174,270 C134,268 112,244 114,218 C130,210 150,228 176,250 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<circle cx="116" cy="222" r="20" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<path d="M330,270 C370,268 392,244 390,218 C374,210 354,228 328,250 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<circle cx="388" cy="222" r="20" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            # Iconic forehead anger-vein mark + fierce red eyes + upturned pink pig snout!
            f'<path d="M276,184 L286,192 L296,184 M276,204 L286,196 L296,204" fill="none" stroke="#dc2626" stroke-width="4.5" stroke-linecap="round"/>',
            *fierce_eyes(216, 288, 240, w=34, h=18, iris=eye, sclera="#ffffff"),
            f'<ellipse cx="252" cy="272" rx="22" ry="15" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="244" cy="272" rx="4" ry="6" fill="{S}"/><ellipse cx="260" cy="272" rx="4" ry="6" fill="{S}"/>',
        ]
        return s

    if dex == 57:  # Primeape: explosive shaggy fighting ape with iron wrist/ankle shackles, pulsing vein & huge fists!
        s += [
            # Muscular fighting legs with black iron ankle shackles (c3)
            f'<path d="M188,334 L174,394 L224,412 L236,348 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<rect x="172" y="370" width="46" height="16" rx="5" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="192" cy="406" rx="28" ry="14" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<path d="M324,334 L338,394 L288,412 L276,348 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<rect x="294" y="370" width="46" height="16" rx="5" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="320" cy="406" rx="28" ry="14" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            # Pointed pig ears
            f'<path d="M186,178 L156,112 L222,150 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="188,168 172,130 210,152" fill="#f472b6"/>',
            f'<path d="M326,178 L356,112 L290,150 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="324,168 340,130 302,152" fill="#f472b6"/>',
            # Larger jagged spiky shaggy ape torso-head
            f'<path d="M162,226 L138,208 L156,258 L134,284 L162,312 L156,342 L198,350 L224,372 L256,358 L288,372 L314,350 L356,342 '
            f'L350,312 L378,284 L356,258 L374,208 L350,226 L338,168 L296,152 L272,126 L256,150 L240,126 L216,152 L174,168 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_highlight(224, 174, 28, 12, -20, 0.28),
            cel_shadow("M346,248 C360,304 330,354 260,362 C304,348 334,312 338,254 Z", 0.18),
            # Powerful connected boxing arms with iron wrist cuffs & OVERSIZED brown/green fists!
            f'<path d="M168,266 C126,256 102,228 104,194 L138,202 C140,222 156,236 178,244 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<rect x="96" y="198" width="46" height="16" rx="5" transform="rotate(14 119 206)" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="114" cy="176" r="30" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M344,266 C386,256 410,228 408,194 L374,202 C372,222 356,236 334,244 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<rect x="370" y="198" width="46" height="16" rx="5" transform="rotate(-14 393 206)" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="398" cy="176" r="30" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            # Prominent pulsing anime anger vein + ferocious crimson eyes + pink snout!
            f'<path d="M278,166 L292,178 L306,166 M278,194 L292,182 L306,194" fill="none" stroke="#dc2626" stroke-width="6" stroke-linecap="round"/>',
            *fierce_eyes(216, 296, 232, w=38, h=20, iris=eye, sclera="#ffffff"),
            f'<ellipse cx="256" cy="268" rx="26" ry="17" fill="#f472b6" stroke="{S}" stroke-width="6.5"/>',
            f'<ellipse cx="246" cy="268" rx="5" ry="7" fill="{S}"/><ellipse cx="266" cy="268" rx="5" ry="7" fill="{S}"/>',
        ]
        return s

    if dex == 58:  # Growlithe: loyal spirited tiger-puppy with fluffy cream mane/tuft/tail & bold black tiger stripes!
        s += [
            # Fluffy wagging cream tail arching high behind
            f'<path d="M322,314 C368,288 406,234 390,192 C370,180 342,204 334,238 C324,258 312,276 306,294 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Back puppy leg
            f'<path d="M294,334 L344,334 C350,368 344,398 326,408 L294,408 C288,386 288,358 294,334 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Sturdy tiger-puppy body + bold black tiger stripes (c3)
            f'<path d="M162,286 C170,238 230,224 298,238 C346,250 368,296 352,348 C334,382 264,388 194,380 C164,372 156,332 162,286 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M268,242 L284,290 M302,248 L314,296 M332,264 L334,308" fill="none" stroke="{c3}" stroke-width="11" stroke-linecap="round"/>',
            cel_shadow("M346,296 C352,344 322,376 254,382 C298,372 330,344 338,302 Z", 0.16),
            # Front sturdy puppy legs
            f'<path d="M160,334 L204,336 C206,370 202,400 188,410 L156,410 C150,388 152,358 160,334 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M226,340 L270,340 C272,374 268,402 254,412 L222,412 C216,390 218,362 226,340 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Iconic fluffy spiky cream chest mane!
            f'<path d="M150,278 C176,252 246,254 270,284 C264,320 242,348 206,354 C168,348 148,318 150,278 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Rounded puppy ears + head stripes
            f'<ellipse cx="148" cy="196" rx="28" ry="36" transform="rotate(-24 148 196)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="150" cy="198" rx="14" ry="20" transform="rotate(-24 150 198)" fill="#5c240c"/>',
            f'<ellipse cx="268" cy="194" rx="28" ry="36" transform="rotate(24 268 194)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="266" cy="196" rx="14" ry="20" transform="rotate(24 266 196)" fill="#5c240c"/>',
            # Expressive puppy head + fluffy cream forehead tuft!
            f'<path d="M140,238 C142,184 176,162 210,162 C248,162 278,188 276,238 C274,280 242,298 206,298 C168,298 138,276 140,238 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M178,176 C174,132 204,116 218,144 C228,116 254,132 244,174 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M148,230 L170,234 M248,234 L270,230" stroke="{c3}" stroke-width="8" stroke-linecap="round"/>',
            cel_highlight(182, 194, 18, 8, -18, 0.28),
            *cute_eyes(180, 238, 228, r=13, iris=eye, sclera="#ffffff"),
            f'<ellipse cx="208" cy="252" rx="10" ry="7" fill="{S}"/>',
            f'<path d="M188,266 Q208,284 228,266" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
            f'<ellipse cx="208" cy="278" rx="8" ry="6" fill="#fb7185" stroke="{S}" stroke-width="3"/>',
        ]
        return s

    if dex == 65:  # Alakazam: mastermind psychic fox with CONNECTED arms holding gleaming spoons, armor plates & huge mustache!
        s += [
            # Digitigrade psychic legs with brown/purple knee armor plates (c2)
            f'<path d="M214,322 L192,368 L210,414 L236,414 L224,368 L244,332 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M298,322 L320,368 L302,414 L276,414 L288,368 L268,332 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="202" cy="368" rx="18" ry="14" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            f'<ellipse cx="310" cy="368" rx="18" ry="14" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            # Slender torso with iconic brown/purple segmented breastplate & shoulder pauldrons!
            f'<path d="M212,240 C206,282 216,326 256,336 C296,326 306,282 300,240 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M216,244 C216,280 230,304 256,310 C282,304 296,280 296,244 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M224,268 Q256,280 288,268 M230,290 Q256,300 282,290" fill="none" stroke="{S}" stroke-width="4" stroke-linecap="round"/>',
            # CONNECTED slender psychic arms (shoulder -> elbow -> forearm -> hand!) with armor cuffs!
            f'<path d="M214,252 L152,286 L118,228 L146,212 L166,252 L210,228 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="204" cy="244" rx="24" ry="17" transform="rotate(-18 204 244)" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="144" cy="248" rx="15" ry="11" transform="rotate(34 144 248)" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<path d="M298,252 L360,286 L394,228 L366,212 L346,252 L302,228 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="308" cy="244" rx="24" ry="17" transform="rotate(18 308 244)" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="368" cy="248" rx="15" ry="11" transform="rotate(-34 368 248)" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            # TWO gleaming silver psychic spoons firmly gripped in left & right hands!
            f'<path d="M138,244 L104,158" stroke="{S}" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M138,244 L104,158" stroke="{c3}" stroke-width="7" stroke-linecap="round"/>',
            f'<ellipse cx="98" cy="140" rx="17" ry="25" transform="rotate(-22 98 140)" fill="{c3}" stroke="{S}" stroke-width="6.5"/>',
            f'<ellipse cx="94" cy="134" rx="6" ry="10" transform="rotate(-22 94 134)" fill="#ffffff" opacity="0.65"/>',
            f'<circle cx="132" cy="224" r="15" fill="{c1}" stroke="{S}" stroke-width="6"/>',
            f'<path d="M374,244 L408,158" stroke="{S}" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M374,244 L408,158" stroke="{c3}" stroke-width="7" stroke-linecap="round"/>',
            f'<ellipse cx="414" cy="140" rx="17" ry="25" transform="rotate(22 414 140)" fill="{c3}" stroke="{S}" stroke-width="6.5"/>',
            f'<ellipse cx="410" cy="134" rx="6" ry="10" transform="rotate(22 410 134)" fill="#ffffff" opacity="0.65"/>',
            f'<circle cx="380" cy="224" r="15" fill="{c1}" stroke="{S}" stroke-width="6"/>',
            # Distinct angular fox head with BOTH tall ears AND upper ear-horns!
            f'<polygon points="214,152 174,78 238,132" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="298,152 338,78 274,132" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="202,174 148,136 208,154" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="310,174 364,136 304,154" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M198,176 C202,132 230,120 256,120 C282,120 310,132 314,176 L284,226 L256,238 L228,226 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(236, 144, 18, 8, -18, 0.30),
            # Intense narrow psychic eyes + chin goatee
            f'<polygon points="212,176 244,186 220,192" fill="{eye}"/>',
            f'<polygon points="300,176 268,186 292,192" fill="{eye}"/>',
            f'<circle cx="226" cy="184" r="3" fill="#ffffff"/><circle cx="286" cy="184" r="3" fill="#ffffff"/>',
            # Iconic magnificent flowing dual handlebar mustache sweeping wide!
            f'<path d="M254,208 C212,202 154,230 122,282 C160,276 208,260 250,238 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M258,208 C300,202 358,230 390,282 C352,276 304,260 262,238 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="242,232 256,262 270,232" fill="{c1}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 67:  # Machoke: ripped wrestler with 3 head crests, flexing crimson-striped arms & gold-buckled power-save belt!
        s += [
            # Heavy muscular wrestler legs
            f'<path d="M188,332 C176,368 180,400 198,418 L244,418 C246,392 242,362 238,336 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M324,332 C336,368 332,400 314,418 L268,418 C266,392 270,362 274,336 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Connected flexing muscular biceps & forearms with bold crimson muscle stripes (c3)!
            f'<path d="M120,248 C100,248 96,274 118,284 L188,266 L188,218 L124,222 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M104,258 L114,186 L152,190 L144,256 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M138,248 L174,244 M126,204 L126,244" stroke="{c3}" stroke-width="7.5" stroke-linecap="round"/>',
            f'<circle cx="132" cy="176" r="25" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M392,248 C412,248 416,274 394,284 L324,266 L324,218 L388,222 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M408,258 L398,186 L360,190 L368,256 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M374,248 L338,244 M386,204 L386,244" stroke="{c3}" stroke-width="7.5" stroke-linecap="round"/>',
            f'<circle cx="380" cy="176" r="25" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            # Broad sculpted torso + pecs + abs
            f'<path d="M180,210 C180,256 188,312 198,348 L314,348 C324,312 332,256 332,210 C306,192 206,192 180,210 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M204,242 Q232,258 256,244 Q280,258 308,242 M256,244 L256,306 M228,278 L284,278" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
            cel_shadow("M324,224 C332,272 324,318 286,344 C308,322 318,278 318,228 Z", 0.18),
            # Black wrestling briefs + iconic gold-buckled power-save belt!
            f'<path d="M196,314 L316,314 L304,358 L256,374 L208,358 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<rect x="194" y="302" width="124" height="22" rx="6" fill="{c2}" stroke="{S}" stroke-width="6.5"/>',
            f'<ellipse cx="256" cy="313" rx="22" ry="16" fill="#facc15" stroke="{S}" stroke-width="5.5"/>',
            f'<text x="256" y="319" text-anchor="middle" font-family="sans-serif" font-weight="900" font-size="18" fill="{S}">P</text>',
            # 3-crested lizard-fighter head + fierce red eyes + fanged grin
            f'<polygon points="244,126 256,82 268,126" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="218,136 220,96 244,128" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<polygon points="294,136 292,96 268,128" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M206,164 C206,126 230,114 256,114 C282,114 306,126 306,164 C306,196 286,214 256,214 C226,214 206,196 206,164 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(236, 136, 18, 8, -20, 0.28),
            *fierce_eyes(232, 280, 158, w=28, h=15, iris=eye, sclera="#ffffff"),
            f'<path d="M226,186 Q256,204 286,186" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
            f'<polygon points="236,190 242,202 248,192" fill="#ffffff" stroke="{S}" stroke-width="3"/>',
            f'<polygon points="264,192 270,202 276,190" fill="#ffffff" stroke="{S}" stroke-width="3"/>',
        ]
        return s

    if dex == 68:  # Machamp: iconic 4-armed martial arts titan with ALL 4 CONNECTED muscular arms & championship belt!
        s += [
            # UPPER PAIR OF MUSCULAR ARMS (thick deltoids + flexing biceps & fists overhead!)
            f'<path d="M198,224 C150,214 114,174 114,114 L156,114 C156,154 178,178 212,194 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<circle cx="134" cy="106" r="27" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M314,224 C362,214 398,174 398,114 L356,114 C356,154 334,178 300,194 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<circle cx="378" cy="106" r="27" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            # LOWER PAIR OF MUSCULAR ARMS (thick biceps & forearms cocked outward ready to strike!)
            f'<path d="M196,246 C144,252 100,280 90,324 L132,336 C142,306 168,288 202,282 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<circle cx="106" cy="336" r="26" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M316,246 C368,252 412,280 422,324 L380,336 C370,306 344,288 310,282 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<circle cx="406" cy="336" r="26" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            # Heavy pillar wrestler legs & broad feet
            f'<path d="M188,332 C174,368 178,402 198,420 L244,420 C246,392 242,362 238,336 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M324,332 C338,368 334,402 314,420 L268,420 C266,392 270,362 274,336 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Broad sculpted champion torso + defined pecs & abs
            f'<path d="M180,204 C178,252 188,310 198,348 L314,348 C324,310 334,252 332,204 C304,186 208,186 180,204 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M202,238 Q230,254 256,240 Q282,254 310,238 M256,240 L256,304 M228,274 L284,274" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
            cel_shadow("M324,220 C334,268 324,318 286,344 C308,322 318,276 318,224 Z", 0.18),
            # Iconic black wrestling trunks + gleaming golden championship belt (c3)!
            f'<path d="M196,314 L316,314 L304,358 L256,374 L208,358 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<rect x="192" y="300" width="128" height="24" rx="6" fill="{c3}" stroke="{S}" stroke-width="6.5"/>',
            f'<ellipse cx="256" cy="312" rx="22" ry="16" fill="#fef08a" stroke="{S}" stroke-width="5.5"/>',
            f'<line x1="214" y1="304" x2="214" y2="320" stroke="{S}" stroke-width="4"/><line x1="298" y1="304" x2="298" y2="320" stroke="{S}" stroke-width="4"/>',
            # Signature 3-crested golden-accented head + fierce red eyes + bold broad lips!
            f'<polygon points="242,126 256,74 270,126" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="214,136 218,90 244,126" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<polygon points="298,136 294,90 268,126" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M204,162 C204,124 230,110 256,110 C282,110 308,124 308,162 C308,196 286,214 256,214 C226,214 204,196 204,162 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(236, 132, 18, 8, -20, 0.28),
            *fierce_eyes(230, 282, 154, w=30, h=16, iris=eye, sclera="#ffffff"),
            f'<path d="M224,186 Q256,174 288,186 Q284,208 256,208 Q228,208 224,186 Z" fill="#fef3c7" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<path d="M234,194 Q256,200 278,194" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 92:  # Gastly: eerie obsidian spectral sphere wrapped in billowing swirling purple/blue toxic gas cloud!
        s += [
            # Outer billowing swirling spectral poison gas cloud (c2)
            f'<path d="M126,274 C82,250 74,186 122,158 C124,104 184,78 232,102 C264,62 332,76 346,126 '
            f'C404,128 438,186 406,242 C436,292 404,364 344,368 C326,416 254,428 214,392 '
            f'C156,412 100,372 114,316 C92,302 98,284 126,274 Z" fill="{c2}" opacity="0.62"/>',
            # Mid layered swirling ghost flame wisps (c3)
            f'<path d="M148,266 C116,232 128,176 168,158 C184,114 246,102 284,128 C332,112 384,154 374,210 '
            f'C406,254 384,328 332,344 C308,386 238,394 202,364 C148,370 116,322 148,266 Z" fill="{c3}" opacity="0.52"/>',
            # Floating detached gas droplets for dynamic ethereal silhouette
            f'<circle cx="96" cy="144" r="16" fill="{c2}" opacity="0.72"/>',
            f'<circle cx="414" cy="134" r="18" fill="{c3}" opacity="0.68"/>',
            f'<circle cx="426" cy="348" r="14" fill="{c2}" opacity="0.70"/>',
            f'<circle cx="102" cy="364" r="13" fill="{c3}" opacity="0.65"/>',
            f'<path d="M158,130 C138,100 158,76 184,96 M362,116 C392,94 416,112 390,142" fill="none" stroke="{c3}" stroke-width="11" stroke-linecap="round" opacity="0.75"/>',
            # Core obsidian-dark spectral sphere (c1)
            f'<circle cx="256" cy="258" r="108" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            cel_highlight(214, 198, 32, 16, -30, 0.24),
            cel_shadow("M358,236 C366,304 322,360 256,364 C304,352 344,306 350,242 Z", 0.28),
            # Dramatic huge slanted stark-white eyes peering intensely out of the darkness!
            f'<path d="M174,218 L244,248 C236,278 202,290 178,274 C164,262 164,236 174,218 Z" fill="{eye}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M338,218 L268,248 C276,278 310,290 334,274 C348,262 348,236 338,218 Z" fill="{eye}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<circle cx="208" cy="254" r="9" fill="{S}"/><circle cx="304" cy="254" r="9" fill="{S}"/>',
            f'<circle cx="204" cy="249" r="3.2" fill="#ffffff"/><circle cx="300" cy="249" r="3.2" fill="#ffffff"/>',
            # Wide mischievous ghostly fanged grin + pink tongue!
            f'<path d="M196,294 Q256,336 316,294 Q306,338 256,342 Q206,338 196,294 Z" fill="#9f1239" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="212,298 222,320 232,304" fill="#ffffff" stroke="{S}" stroke-width="3"/>',
            f'<polygon points="280,304 290,320 300,298" fill="#ffffff" stroke="{S}" stroke-width="3"/>',
        ]
        return s

    if dex == 104:  # Cubone: beloved bone-keeper wearing ivory skull helmet, cream belly & gripping upright bone club!
        s += [
            # Small pointed dinosaur tail peeking behind
            f'<path d="M294,350 C338,356 368,334 374,306 C352,312 328,322 296,322 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Iconic bone club gripped firmly upright in right hand (with dual bone-knobs on each end!)
            f'<line x1="354" y1="306" x2="394" y2="146" stroke="{S}" stroke-width="26" stroke-linecap="round"/>',
            f'<line x1="354" y1="306" x2="394" y2="146" stroke="{c2}" stroke-width="14" stroke-linecap="round"/>',
            f'<circle cx="384" cy="140" r="14" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="406" cy="148" r="14" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="344" cy="312" r="11" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="362" cy="318" r="11" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            # Cute clawed dinosaur legs
            f'<path d="M188,352 C178,378 182,402 198,414 L238,414 C240,394 234,370 226,352 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M276,352 C286,378 282,402 266,414 L308,414 C312,394 304,370 294,352 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="188,414 196,400 206,414" fill="{c2}" stroke="{S}" stroke-width="3.5"/>',
            f'<polygon points="292,414 300,400 310,414" fill="{c2}" stroke="{S}" stroke-width="3.5"/>',
            # Plump tan/green bipedal body + warm cream belly (c3)
            f'<path d="M178,266 C168,318 186,380 248,384 C310,380 328,318 318,266 C300,242 196,242 178,266 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<ellipse cx="248" cy="328" rx="46" ry="48" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            cel_shadow("M314,276 C328,324 308,372 256,382 C290,370 310,330 308,282 Z", 0.18),
            # Connected arms (right arm wrapping cleanly around the bone club!)
            f'<path d="M190,278 C154,288 144,316 168,328 C184,332 200,316 202,296 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M306,274 C338,266 368,268 378,288 C368,308 338,306 306,298 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Sculpted dinosaur-like ivory mother's SKULL HELMET (c2) with twin back horns & forehead crack!
            f'<polygon points="204,148 182,88 234,132" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="282,148 310,90 256,132" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M168,214 C166,154 202,126 248,126 C294,126 326,156 322,212 C320,248 294,264 248,268 C210,272 162,258 150,236 C144,224 156,214 168,214 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Iconic forehead skull crack + cel highlight
            f'<path d="M242,130 L236,156 L252,170 L246,188" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>',
            cel_highlight(212, 152, 22, 10, -24, 0.36),
            # Skull eye socket + determined dark glossy eye + nostril
            f'<path d="M196,192 C202,178 232,180 238,200 C236,220 210,224 198,214 Z" fill="#1e293b" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="218" cy="202" rx="10" ry="12" fill="{eye}"/>',
            f'<circle cx="214" cy="197" r="4" fill="#ffffff"/>',
            f'<path d="M264,192 C270,180 298,180 304,200 C302,218 278,224 266,214 Z" fill="#1e293b" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="282" cy="202" rx="10" ry="12" fill="{eye}"/>',
            f'<circle cx="278" cy="197" r="4" fill="#ffffff"/>',
            f'<ellipse cx="176" cy="232" rx="6" ry="4" fill="{S}"/>',
        ]
        return s

    if dex == 128:  # Tauros: charging wild bull with shaggy dark mane, curved horns, 3 forehead studs & TRIPLE whipping tails!
        s += [
            # Iconic TRIPLE whipping tails with dark fluffy tufts fanning dynamically!
            f'<path d="M352,294 C394,256 426,204 410,164" fill="none" stroke="{S}" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M352,294 C394,256 426,204 410,164" fill="none" stroke="{c1}" stroke-width="6.5" stroke-linecap="round"/>',
            f'<ellipse cx="408" cy="158" rx="14" ry="10" transform="rotate(-24 408 158)" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M356,308 C406,294 446,258 446,222" fill="none" stroke="{S}" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M356,308 C406,294 446,258 446,222" fill="none" stroke="{c1}" stroke-width="6.5" stroke-linecap="round"/>',
            f'<ellipse cx="446" cy="216" rx="14" ry="10" transform="rotate(14 446 216)" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M352,324 C398,334 434,322 444,292" fill="none" stroke="{S}" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M352,324 C398,334 434,322 444,292" fill="none" stroke="{c1}" stroke-width="6.5" stroke-linecap="round"/>',
            f'<ellipse cx="446" cy="286" rx="14" ry="10" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            # Sturdy hooved charging bull legs
            f'<path d="M164,330 L146,412 L182,412 L198,338 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<rect x="146" y="394" width="36" height="18" rx="4" fill="#1e293b" stroke="{S}" stroke-width="5"/>',
            f'<path d="M222,338 L224,416 L258,416 L258,338 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<rect x="224" y="398" width="34" height="18" rx="4" fill="#1e293b" stroke="{S}" stroke-width="5"/>',
            f'<path d="M306,334 L318,412 L352,412 L344,332 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<rect x="318" y="394" width="34" height="18" rx="4" fill="#1e293b" stroke="{S}" stroke-width="5"/>',
            # Muscular bull body
            f'<path d="M156,264 C168,216 254,216 336,240 C370,256 376,306 358,348 C332,366 226,368 172,354 C146,336 146,296 156,264 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_shadow("M356,274 C368,314 352,348 286,362 C324,348 346,318 350,278 Z", 0.18),
            # HUGE shaggy jagged dark-brown mane framing powerful shoulders!
            f'<path d="M116,240 L100,214 L134,192 L126,158 L174,158 L206,136 L242,162 L274,154 L276,196 L302,226 L278,266 '
            f'L294,308 L254,326 L236,362 L198,342 L156,356 L142,318 L112,296 L128,264 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Sweeping curved silver bull horns (c3)!
            f'<path d="M150,196 C106,184 82,148 98,110 C110,136 130,158 164,174 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M242,196 C286,184 310,148 294,110 C282,136 262,158 228,174 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Broad charging bull head + 3 iconic vertical metallic forehead studs!
            f'<path d="M140,248 C142,196 168,176 196,176 C224,176 250,196 252,248 C252,294 228,318 196,318 C164,318 140,294 140,248 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(176, 198, 18, 8, -18, 0.28),
            f'<circle cx="196" cy="196" r="6.5" fill="{c3}" stroke="{S}" stroke-width="3.5"/>',
            f'<circle cx="196" cy="214" r="6.5" fill="{c3}" stroke="{S}" stroke-width="3.5"/>',
            f'<circle cx="196" cy="232" r="6.5" fill="{c3}" stroke="{S}" stroke-width="3.5"/>',
            *fierce_eyes(166, 226, 250, w=28, h=14, iris=eye, sclera="#ffffff"),
            f'<ellipse cx="196" cy="288" rx="36" ry="22" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="182" cy="286" rx="5.5" ry="7" fill="{S}"/><ellipse cx="210" cy="286" rx="5.5" ry="7" fill="{S}"/>',
        ]
        return s

    if dex == 133:  # Eevee: flagship studio cel-shaded anime-chibi icon with plush ruff, giant tail & long ears!
        s += [
            # Giant luxuriously plush fox tail arching high behind with zigzag cream/white tip (c2)!
            f'<path d="M294,352 C376,348 438,284 426,192 C416,136 370,126 346,164 C324,202 332,258 296,304 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M358,150 C376,126 416,136 426,192 C428,214 424,234 416,252 L392,232 L384,252 L362,226 L346,242 C340,204 344,174 358,150 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            cel_highlight(388, 170, 18, 9, 28, 0.36),
            # Long expressive rabbit-fox ears angled gracefully with dark brown/slate insides (c3)!
            f'<path d="M196,184 C156,142 120,86 128,62 C164,62 204,104 228,162 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M196,174 C166,138 142,98 144,82 C168,86 196,118 214,160 Z" fill="{c3}"/>',
            f'<path d="M294,184 C334,142 370,86 362,62 C326,62 286,104 262,162 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M294,174 C324,138 348,98 346,82 C322,86 294,118 276,160 Z" fill="{c3}"/>',
            # Seated fox haunches & delicate paws
            f'<path d="M180,314 C184,268 220,252 268,262 C314,274 334,322 316,378 C298,402 224,404 188,386 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_shadow("M310,294 C326,334 310,378 264,394 C294,378 310,342 308,298 Z", 0.16),
            f'<path d="M196,338 L188,412 L222,412 L228,342 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M244,342 L242,414 L276,414 L274,342 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="204" cy="410" rx="20" ry="11" fill="{c1}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="258" cy="412" rx="20" ry="11" fill="{c1}" stroke="{S}" stroke-width="6"/>',
            # ICONIC ultra-fluffy cream/snow-white neck ruff collar framing chest!
            f'<path d="M158,284 C166,246 210,236 246,236 C282,236 324,246 332,284 C324,316 306,334 284,334 '
            f'L272,356 L246,340 L220,356 L208,334 C184,334 166,316 158,284 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_highlight(212, 274, 22, 10, -16, 0.38),
            # Sweet round Eevee head with forehead fur tuft!
            f'<path d="M166,216 C166,158 202,138 246,138 C290,138 326,158 326,216 C326,260 294,282 246,282 C198,282 166,260 166,216 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="222,148 238,116 250,142 266,122 270,150" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            cel_highlight(214, 166, 24, 11, -22, 0.30),
            cel_shadow("M320,206 C326,248 298,276 248,280 C288,270 312,244 316,208 Z", 0.14),
            # HUGE sparkling anime-chibi flagship Eevee eyes + dainty nose + happy ':3' smile!
            *cute_eyes(210, 282, 214, r=16.5, iris=eye, sclera="#ffffff", blush="#f472b6"),
            f'<polygon points="240,236 252,236 246,244" fill="{S}"/>',
            f'<path d="M226,252 Q236,262 246,252 Q256,262 266,252" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 172:  # Pichu: adorable tiny electric baby mouse with giant black diamond ears, collar & pink cheeks!
        s += [
            # Tiny jagged black lightning tail peeking behind (with crisp slate highlight so it pops on dark cards)
            f'<polygon points="300,354 340,318 328,304 382,258 372,306 346,326 356,340 308,368" '
            f'fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="338,304 374,270 368,300 344,318" fill="#475569" opacity="0.65"/>',
            # Oversized angular diamond-shaped ears with thick black rims (c2) & yellow inner diamonds!
            f'<polygon points="196,176 114,88 158,76 226,144" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="190,158 140,104 164,98 206,142" fill="{c1}"/>',
            f'<polygon points="316,176 398,88 354,76 286,144" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="322,158 372,104 348,98 306,142" fill="{c1}"/>',
            # Cute little baby feet
            f'<ellipse cx="212" cy="404" rx="28" ry="15" transform="rotate(-10 212 404)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="300" cy="404" rx="28" ry="15" transform="rotate(10 300 404)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            # Small chibi baby torso
            f'<path d="M196,294 C188,342 204,394 256,396 C308,394 324,342 316,294 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_shadow("M312,304 C322,348 304,386 258,394 C290,384 308,350 308,308 Z", 0.16),
            # Iconic spiky black zig-zag neck ruff collar (c2)!
            f'<polygon points="194,284 216,322 242,298 256,332 270,298 296,322 318,284 294,274 218,274" '
            f'fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Cute raised stubby baby arms
            f'<path d="M202,304 C168,312 162,336 184,344 C198,346 212,332 212,314 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M310,304 C344,312 350,336 328,344 C314,346 300,332 300,314 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Oversized round baby chibi head
            f'<path d="M168,214 C168,156 206,134 256,134 C306,134 344,156 344,214 C344,262 312,286 256,286 C200,286 168,262 168,214 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(222, 160, 26, 12, -22, 0.34),
            # Sparkling big dark baby eyes + rosy pink cheeks (c3) + happy open baby smile!
            f'<circle cx="218" cy="214" r="16" fill="{eye}"/><circle cx="294" cy="214" r="16" fill="{eye}"/>',
            f'<circle cx="212" cy="208" r="6" fill="#ffffff"/><circle cx="288" cy="208" r="6" fill="#ffffff"/>',
            f'<circle cx="192" cy="246" r="20" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="320" cy="246" r="20" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<polygon points="250,224 262,224 256,232" fill="{S}"/>',
            f'<path d="M238,244 Q256,268 274,244 Z" fill="#f43f5e" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 211:  # Qwilfish: spiky puffer-mine balloon fish with radiating poison spines, big pink lips & spotted tail!
        s += [
            # Wide flattened spotted rudder tail fin curving behind right!
            f'<path d="M344,248 C392,224 446,214 468,256 C474,284 442,316 392,312 C370,308 352,296 340,286 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="408" cy="252" r="11" fill="{c1}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="438" cy="272" r="10" fill="{c1}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="394" cy="286" r="9" fill="{c1}" stroke="{S}" stroke-width="4"/>',
            # 8 sharp conical poison spikes radiating symmetrically around the puffed body!
            f'<polygon points="222,148 238,76 266,144" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="154,186 112,118 194,158" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="296,158 348,110 330,188" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="122,258 58,248 128,296" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="146,338 96,386 184,364" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="222,380 242,442 268,382" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="304,364 358,396 340,334" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Spherical puffed balloon-mine body divided horizontally between teal/magenta top (c1) & cream belly (c2)!
            f'<circle cx="242" cy="264" r="122" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M122,274 Q182,292 242,276 Q302,292 362,274 C356,342 304,386 242,386 C180,386 128,342 122,274 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Side poison-mine spikes protruding in foreground & cute pectoral fins
            f'<polygon points="282,216 322,196 306,244" fill="{c1}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="294,306 334,328 286,340" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<ellipse cx="268" cy="300" rx="22" ry="13" transform="rotate(18 268 300)" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            cel_highlight(198, 198, 30, 14, -26, 0.34),
            cel_shadow("M356,246 C366,314 316,376 244,384 C298,372 342,324 348,252 Z", 0.18),
            # Cute grumpy furrowed pufferfish eyes + iconic oversized plump rosy-pink lips (c3)!
            *fierce_eyes(172, 240, 232, w=32, h=18, iris=eye, sclera="#ffffff"),
            f'<ellipse cx="192" cy="284" rx="28" ry="18" fill="{c3}" stroke="{S}" stroke-width="6.5"/>',
            f'<path d="M168,284 Q192,292 216,284" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
            f'<ellipse cx="184" cy="276" rx="8" ry="3.5" fill="#ffffff" opacity="0.45"/>',
        ]
        return s

    return None
