"""
TradeSync PG v4.3+ studio cel-shaded SVG upgrades for custom / alternate Forms:
  Castform (Rainy, Snowy, Sunny), Cherrim (Sunshine),
  Rotom (Heat, Wash, Frost, Fan, Mow), Shaymin (Sky),
  Tornadus / Thundurus / Landorus / Enamorus (Therian),
  Kyurem (White, Black), Hoopa (Unbound),
  Necrozma (Dawn Wings, Dusk Mane), Magearna (Original Color),
  Gimmighoul (Chest Form).

Every form strictly adheres to SVG_QUALITY_RULES.md:
  - >= 14 rich anatomical SVG primitives
  - >= 4 curved <path>/<polygon> silhouettes
  - Unified outline hierarchy (OUTLINE = "#0f172a")
  - Cel-shading shadows + specular highlights
  - Expressive species-accurate eyes & authentic Normal/Shiny colors.
"""
from __future__ import annotations

from typing import Dict, List
from v4_batches.svg_primitives import (
    OUTLINE,
    cel_highlight,
    cel_shadow,
    cute_eyes,
    fierce_eyes,
    dot_eyes,
)

V43_FORM_OVERRIDES_POLISH: Dict[str, dict] = {
    "f-647-habitual": {
        "curated": True,
        "np": ("#162e42", "#fef3c7", "#ef4444", "#38bdf8", "#0284c7"),
        "sp": ("#163834", "#fefce8", "#22c55e", "#2dd4bf", "#0d9488"),
    },
    "f-647-brio": {
        "curated": True,
        "np": ("#162e42", "#fef3c7", "#ef4444", "#1d4ed8", "#0284c7"),
        "sp": ("#163834", "#fefce8", "#22c55e", "#0f766e", "#0d9488"),
    },
    "f-718-10": {
        "curated": True,
        "np": ("#1a3820", "#1e293b", "#4ade80", "#dc2626", "#f8fafc"),
        "sp": ("#163838", "#f8fafc", "#2dd4bf", "#dc2626", "#1e293b"),
    },
    "f-718-50": {
        "curated": True,
        "np": ("#1a3820", "#1e293b", "#4ade80", "#16a34a", "#f8fafc"),
        "sp": ("#143838", "#f8fafc", "#2dd4bf", "#0d9488", "#14b8a6"),
    },
    "f-718-completo": {
        "curated": True,
        "np": ("#1a3820", "#1e293b", "#4ade80", "#dc2626", "#38bdf8"),
        "sp": ("#163838", "#f8fafc", "#2dd4bf", "#dc2626", "#38bdf8"),
    },
    "f-800-ultra": {
        "curated": True,
        "np": ("#3a3014", "#facc15", "#fef08a", "#f8fafc", "#38bdf8"),
        "sp": ("#3a3118", "#fef08a", "#f8fafc", "#38bdf8", "#ec4899"),
    },
}


def build_v43_forms_polish_form(
    form_id: str,
    c1: str,
    c2: str,
    c3: str,
    eye: str,
    shiny: bool = False,
) -> List[str] | None:
    S = OUTLINE

    if form_id == "f-351-hielo":
        # Castform Snowy Form: swirling icy cloud cowl spiral, frost puffs, cute goggle-masked face & snow sparkles
        return [
            # Frost sparkle crystals around cloud aura
            f'<polygon points="108,154 114,168 128,174 114,180 108,194 102,180 88,174 102,168" fill="{c2}" opacity="0.9"/>',
            f'<polygon points="402,168 407,178 417,183 407,188 402,198 397,188 387,183 397,178" fill="{c3}" opacity="0.88"/>',
            # Lower swirling frost-cloud tail base
            f'<path d="M168,318 C132,332 140,392 198,392 C218,408 278,412 314,386 C362,380 378,324 338,304 Z" '
            f'fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Iconic swirling cyclone hail-cloud cowl curling upward on the left/top
            f'<path d="M276,82 C194,74 122,148 134,244 C144,322 214,370 296,356 C366,342 396,266 376,196 '
            f'C360,140 318,118 282,126 C298,104 318,92 276,82 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Sweeping upper spiral curl tip
            f'<path d="M268,84 C326,82 352,124 314,154 C288,170 250,154 256,126" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linecap="round"/>',
            cel_shadow("M368,204 C382,276 346,342 268,354 C318,342 356,288 358,214 Z", 0.18),
            cel_highlight(206, 134, 34, 15, -30, 0.34),
            # Inner swirl groove curves
            f'<path d="M156,214 C158,158 206,120 264,122" fill="none" stroke="{c2}" stroke-width="6" stroke-linecap="round" opacity="0.7"/>',
            f'<path d="M162,286 C186,334 254,352 316,332" fill="none" stroke="{S}" stroke-width="5" opacity="0.32" stroke-linecap="round"/>',
            # Sculpted pale face medallion + Castform goggle-band eye mask
            f'<ellipse cx="256" cy="242" rx="76" ry="64" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M192,238 C192,208 242,206 256,226 C270,206 320,208 320,238 C320,264 276,268 256,252 C236,268 192,264 192,238 Z" '
            f'fill="{c3}" stroke="{S}" stroke-width="5" opacity="0.55"/>',
            cel_highlight(230, 200, 24, 10, -16, 0.36),
            *cute_eyes(226, 286, 238, r=13.5, iris=eye, sclera="#ffffff"),
            f'<path d="M242,272 Q256,284 270,272" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]

    if form_id == "f-351-lluvia":
        # Castform Rainy Form: glossy water-droplet head perched on puffy 3-lobe raincloud cushion + raindrop accents
        return [
            # Falling crystalline raindrop accents
            f'<path d="M116,174 C104,196 104,212 116,212 C128,212 128,196 116,174 Z" fill="{c1}" stroke="{S}" stroke-width="4.5"/>',
            f'<path d="M398,192 C388,212 388,226 398,226 C408,226 408,212 398,192 Z" fill="{c1}" stroke="{S}" stroke-width="4.5"/>',
            # Puffy sculpted raincloud cushion underneath
            f'<path d="M148,342 C124,334 128,292 162,286 C176,262 214,258 234,274 C248,256 264,256 278,274 '
            f'C298,258 336,262 350,286 C384,292 388,334 364,342 C372,382 328,404 290,388 C272,404 240,404 222,388 C184,404 140,382 148,342 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_shadow("M358,314 C372,356 332,394 256,396 C306,386 344,358 350,318 Z", 0.16),
            # Iconic glossy teardrop water-head rising to a curved droplet apex
            f'<path d="M256,76 C214,132 166,192 168,254 C170,308 212,334 256,334 C300,334 342,308 344,254 C346,192 298,132 256,76 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_shadow("M336,226 C346,282 308,328 256,332 C294,322 324,284 328,228 Z", 0.18),
            cel_highlight(222, 162, 22, 34, 18, 0.36),
            # Droplet forehead crest wave
            f'<path d="M220,174 Q256,158 292,174" fill="none" stroke="{c3}" stroke-width="5.5" stroke-linecap="round" opacity="0.65"/>',
            # Pale cloud-foam facial mask + goggle outline
            f'<path d="M188,248 C188,208 240,202 256,224 C272,202 324,208 324,248 C324,294 288,314 256,314 C224,314 188,294 188,248 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            *cute_eyes(226, 286, 250, r=13.5, iris=eye, sclera="#ffffff"),
            f'<path d="M242,282 Q256,294 270,282" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]

    if form_id == "f-351-sol":
        # Castform Sunny Form: radiant 8-lobe solar flare halo + sculpted warm-orange face + glowing cheeks
        petals: List[str] = []
        # 8 curved teardrop solar corona lobes arranged around (256, 248)
        for angle in range(0, 360, 45):
            fill_p = c1 if (angle // 45) % 2 == 0 else c3
            petals.append(
                f'<path d="M256,96 C284,116 286,162 256,174 C226,162 228,116 256,96 Z" '
                f'fill="{fill_p}" stroke="{S}" stroke-width="8" stroke-linejoin="round" '
                f'transform="rotate({angle} 256 248)"/>'
            )
        return petals + [
            # Small fluffy cloud tail underneath
            f'<path d="M222,348 C216,386 242,408 256,408 C270,408 296,386 290,348 Z" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            # Warm radiant central sun-body
            f'<circle cx="256" cy="248" r="88" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            cel_shadow("M338,218 C346,274 312,328 256,334 C298,324 328,284 330,226 Z", 0.16),
            # Sunny pale-yellow face mask
            f'<path d="M188,248 C188,202 238,196 256,220 C274,196 324,202 324,248 C324,296 288,314 256,314 C224,314 188,296 188,248 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            cel_highlight(224, 198, 28, 12, -22, 0.34),
            *cute_eyes(226, 286, 246, r=13.5, iris=eye, sclera="#ffffff", blush=c3),
            f'<path d="M240,278 Q256,294 272,278" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
        ]

    if form_id == "f-421-soleado":
        # Cherrim Sunshine Form: joyful blooming 5-petal sakura crown, golden smile, green petal-skirt & cheering arms
        petals = []
        for angle in (0, 72, 144, 216, 288):
            petals.append(
                f'<path d="M256,96 C302,94 322,148 294,186 C276,204 236,204 218,186 C190,148 210,94 256,96 Z" '
                f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round" '
                f'transform="rotate({angle} 256 226)"/>'
            )
            petals.append(
                f'<path d="M256,120 L256,164" stroke="#ffffff" stroke-width="4" opacity="0.35" stroke-linecap="round" '
                f'transform="rotate({angle} 256 226)"/>'
            )
        return petals + [
            # Cute cheering raised arms + green sepal-dress + stubby feet
            f'<path d="M196,314 C162,298 156,268 178,266 C194,268 206,288 216,304 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M316,314 C350,298 356,268 334,266 C318,268 306,288 296,304 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<ellipse cx="226" cy="402" rx="22" ry="14" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="286" cy="402" rx="22" ry="14" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<path d="M214,300 L298,300 L318,388 Q286,374 256,396 Q226,374 194,388 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Sunny central face + rosy blush + joyful smile
            f'<circle cx="256" cy="228" r="68" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            cel_highlight(232, 190, 22, 11, -20, 0.34),
            cel_shadow("M318,204 C326,248 296,290 256,294 C288,284 312,254 314,208 Z", 0.16),
            *cute_eyes(232, 280, 224, r=12.5, iris=eye, sclera="#ffffff", blush=c1),
            f'<path d="M238,252 Q256,270 274,252" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]

    if form_id == "f-479-calor":
        # Heat Rotom: retro convection microwave-oven with crackling plasma oven-mitts, glowing coil window & dials
        return [
            # Top lightning-rod spire
            f'<polygon points="256,64 276,124 260,124 274,158 238,158 252,124 236,124" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Twin crackling plasma oven-mitt arms
            f'<path d="M148,242 C104,226 78,254 90,294 C102,324 134,316 148,292 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M112,248 C98,228 118,214 132,232" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M364,242 C408,226 434,254 422,294 C410,324 378,316 364,292 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M400,248 C414,228 394,214 380,232" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Sturdy rubber oven feet
            f'<rect x="166" y="362" width="44" height="32" rx="12" fill="{S}"/>',
            f'<rect x="302" y="362" width="44" height="32" rx="12" fill="{S}"/>',
            # Chunky rounded convection-oven chassis
            f'<path d="M146,184 C146,154 366,154 366,184 L374,352 C374,376 138,376 138,352 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_highlight(212, 174, 42, 12, -8, 0.28),
            cel_shadow("M358,184 L368,350 C366,368 318,372 288,372 C328,364 352,344 352,186 Z", 0.20),
            # Top bezel bar & heat dials
            f'<rect x="162" y="176" width="188" height="44" rx="14" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="186" cy="198" r="10" fill="{c3}" stroke="{S}" stroke-width="3.5"/>',
            f'<circle cx="326" cy="198" r="10" fill="{c3}" stroke="{S}" stroke-width="3.5"/>',
            # Recessed oven door + glowing heating coils inside
            f'<rect x="172" y="232" width="168" height="114" rx="18" fill="#1e293b" stroke="{S}" stroke-width="7"/>',
            f'<path d="M192,318 Q214,296 236,318 Q256,296 276,318 Q298,296 320,318" fill="none" stroke="{c2}" stroke-width="7" stroke-linecap="round"/>',
            f'<rect x="210" y="242" width="92" height="10" rx="5" fill="{c3}" opacity="0.85"/>',
            # Mischievous glowing Rotom eyes + wide jagged grin inside glass
            *fierce_eyes(224, 288, 274, w=34, h=20, iris=c1, sclera=eye),
            f'<path d="M214,306 L232,316 L246,304 L256,316 L266,304 L280,316 L298,306" fill="none" stroke="{eye}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>',
        ]

    if form_id == "f-479-frio":
        # Frost Rotom: tall frosty two-door refrigerator with crackling ice-plasma arms & jagged grin
        return [
            # Top lightning spire
            f'<polygon points="256,54 274,104 258,104 272,134 240,134 254,104 238,104" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Crackling icy-plasma zigzag arms
            f'<path d="M164,218 L112,174 L132,236 L88,256 L164,274 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M348,218 L400,174 L380,236 L424,256 L348,274 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Base feet
            f'<rect x="178" y="384" width="42" height="24" rx="8" fill="{S}"/>',
            f'<rect x="292" y="384" width="42" height="24" rx="8" fill="{S}"/>',
            # Tall beveled refrigerator body
            f'<path d="M166,138 C166,118 346,118 346,138 L352,374 C352,394 160,394 160,374 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_highlight(206, 162, 22, 36, -6, 0.30),
            cel_shadow("M338,142 L346,372 C344,386 306,390 282,390 C318,382 332,360 332,144 Z", 0.20),
            # Freezer / fridge horizontal split seam + inner frosted trim
            f'<line x1="164" y1="262" x2="348" y2="262" stroke="{S}" stroke-width="9"/>',
            f'<rect x="178" y="276" width="156" height="94" rx="14" fill="{c2}" opacity="0.35" stroke="{S}" stroke-width="4.5"/>',
            # Sleek vertical fridge handles
            f'<rect x="316" y="168" width="16" height="62" rx="7" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<rect x="316" y="288" width="16" height="62" rx="7" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            # Glowing eyes on upper freezer + icy toothy smile
            *fierce_eyes(222, 282, 186, w=34, h=20, iris=c2, sclera=eye),
            f'<path d="M206,226 L224,242 L240,224 L256,242 L272,224 L288,242 L302,226" fill="none" stroke="{eye}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>',
            # Floating snowflakes
            f'<polygon points="104,132 109,144 121,149 109,154 104,166 99,154 87,149 99,144" fill="{c3}" opacity="0.9"/>',
            f'<polygon points="408,136 413,148 425,153 413,158 408,170 403,158 391,153 403,148" fill="{c3}" opacity="0.9"/>',
        ]

    if form_id == "f-479-lavado":
        # Wash Rotom: sculpted front-load washing machine with crackling water-plasma arms & swirling porthole!
        return [
            # Top lightning spire
            f'<polygon points="256,58 274,108 258,108 272,140 240,140 254,108 238,108" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Twin crackling plasma hose-arms
            f'<path d="M154,228 C102,196 76,242 96,288 L128,266 L108,308 L156,286 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M358,228 C410,196 436,242 416,288 L384,266 L404,308 L356,286 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Washer feet
            f'<rect x="172" y="376" width="44" height="28" rx="10" fill="{S}"/>',
            f'<rect x="296" y="376" width="44" height="28" rx="10" fill="{S}"/>',
            # Front-load washer body
            f'<path d="M156,154 C156,134 356,134 356,154 L362,366 C362,386 150,386 150,366 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_shadow("M348,156 L356,364 C354,378 312,384 282,384 C322,374 342,352 342,158 Z", 0.18),
            # Upper control strip + buttons
            f'<rect x="168" y="152" width="176" height="58" rx="14" fill="{c1}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="186" cy="176" r="8" fill="{c3}" stroke="{S}" stroke-width="3"/>',
            f'<circle cx="326" cy="176" r="8" fill="{c3}" stroke="{S}" stroke-width="3"/>',
            # Large circular washing-drum porthole with swirling water inside!
            f'<circle cx="256" cy="294" r="76" fill="#cbd5e1" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="294" r="58" fill="{c1}" stroke="{S}" stroke-width="6"/>',
            f'<path d="M202,294 Q228,274 256,294 Q284,314 310,294 C306,332 284,350 256,350 C228,350 206,332 202,294 Z" fill="{c3}" opacity="0.82"/>',
            f'<circle cx="234" cy="282" r="9" fill="#ffffff" opacity="0.72"/>',
            f'<circle cx="278" cy="316" r="7" fill="#ffffff" opacity="0.72"/>',
            cel_highlight(230, 260, 20, 10, -28, 0.36),
            # Cheeky Rotom eyes in top control panel
            *fierce_eyes(228, 284, 182, w=32, h=18, iris=c2, sclera=eye),
        ]

    if form_id == "f-479-ventilador":
        # Fan Rotom: oscillating desk fan with 4 curved golden propeller blades, wire cage, plasma wings & sturdy stand
        blades = []
        for angle in (20, 110, 200, 290):
            blades.append(
                f'<path d="M256,222 C288,162 326,166 312,210 C302,232 276,232 256,222 Z" '
                f'fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round" '
                f'transform="rotate({angle} 256 222)"/>'
            )
        return [
            # Top lightning crest
            f'<polygon points="256,66 274,114 258,114 270,136 242,136 254,114 238,114" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Crackling plasma wind-wings
            f'<path d="M148,224 L82,172 L114,236 L76,272 L154,268 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M364,224 L430,172 L398,236 L436,272 L358,268 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Neck stem + flared weighted desk-fan base
            f'<rect x="234" y="316" width="44" height="48" rx="12" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M174,394 C178,354 334,354 338,394 C338,408 174,408 174,394 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<circle cx="232" cy="382" r="7" fill="{c1}" stroke="{S}" stroke-width="3"/><circle cx="256" cy="382" r="7" fill="{c3}" stroke="{S}" stroke-width="3"/><circle cx="280" cy="382" r="7" fill="{c1}" stroke="{S}" stroke-width="3"/>',
            # Outer fan cage rim + dark interior
            f'<circle cx="256" cy="222" r="108" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="222" r="90" fill="#1e293b" stroke="{S}" stroke-width="6"/>',
            *blades,
            # Central fan hub + cheeky eyes & smirk
            f'<circle cx="256" cy="222" r="46" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            cel_highlight(236, 198, 16, 8, -24, 0.34),
            *fierce_eyes(234, 278, 218, w=26, h=16, iris=c1, sclera=eye),
            f'<path d="M238,242 Q256,254 274,242" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]

    if form_id == "f-479-corte":
        # Mow Rotom: mischievous push-lawnmower with swept handlebar, rubber wheels & spinning blade grin!
        return [
            # Crackling plasma side sparks
            f'<path d="M148,256 L84,218 L112,272 L80,304 L154,296 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M364,256 L428,218 L400,272 L432,304 L358,296 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Swept lawnmower push handlebar frame
            f'<path d="M178,204 L146,112 L366,112 L334,204" fill="none" stroke="{S}" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M178,204 L146,112 L366,112 L334,204" fill="none" stroke="{c1}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<rect x="196" y="98" width="120" height="24" rx="10" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            # Rugged treaded wheels
            f'<circle cx="164" cy="364" r="34" fill="#1e293b" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="164" cy="364" r="14" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="348" cy="364" r="34" fill="#1e293b" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="348" cy="364" r="14" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            # Sculpted orange-red mower engine deck + green bumpers
            f'<path d="M150,236 C154,186 358,186 362,236 L372,344 C372,366 140,366 140,344 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M150,236 L176,204 L336,204 L362,236 Z" fill="{c1}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            cel_highlight(224, 218, 36, 10, -10, 0.28),
            # Menacing jagged mower-teeth grin along lower deck mouth!
            f'<path d="M174,306 L338,306 L326,348 L186,348 Z" fill="#1e293b" stroke="{S}" stroke-width="6"/>',
            f'<polygon points="188,306 206,336 224,306 242,336 256,306 270,336 288,306 306,336 324,306" fill="{eye}" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            # Mischievous wide Rotom eyes
            *fierce_eyes(220, 292, 266, w=36, h=22, iris=c1, sclera=eye),
        ]

    if form_id == "f-492-cielo":
        # Shaymin Sky Forme: agile winged forest-deer sprite with sweeping wing-ears, emerald crest & crimson petal scarf!
        return [
            # Iconic large white wing-like ears sweeping upward left & right
            f'<path d="M214,158 C154,104 82,78 72,116 C86,158 134,192 198,196 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M298,158 C358,104 430,78 440,116 C426,158 378,192 314,196 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M114,124 L178,164 M398,124 L334,164" stroke="{S}" stroke-width="4.5" opacity="0.35" stroke-linecap="round"/>',
            # Agile four-legged white deer body + emerald moss back saddle
            f'<path d="M196,334 L182,404 L214,404 L224,344 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M316,334 L330,404 L298,404 L288,344 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M226,342 L218,410 L248,410 L254,348 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M286,342 L294,410 L264,410 L258,348 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="316" rx="68" ry="54" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M196,294 Q256,256 316,294 C308,324 204,324 196,294 Z" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            # Fluttering crimson Gracidea petal scarf at throat!
            f'<path d="M204,244 Q256,274 308,244 L296,286 L256,318 L216,286 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M294,256 C338,252 368,266 360,294 C336,304 306,292 288,274 Z" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Sleek face + spiky emerald-green hair crest
            f'<ellipse cx="256" cy="196" rx="60" ry="54" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M194,186 C194,126 318,126 318,186 L292,162 L274,182 L256,144 L238,182 L220,162 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_highlight(244, 142, 22, 9, -12, 0.32),
            *cute_eyes(232, 280, 204, r=12, iris=c2, sclera="#ffffff"),
            f'<polygon points="250,220 262,220 256,228" fill="{S}"/>',
            f'<path d="M244,234 Q256,242 268,234" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]

    if form_id == "f-641-totem":
        # Tornadus Therian Forme: soaring emerald wind raptor with purple wing-undersides, crimson jewels & beaded tail!
        return [
            # Long serpentine purple-beaded wind tail curling behind
            f'<path d="M256,356 C318,376 378,348 394,394 C372,418 308,412 264,386 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="336" cy="378" r="14" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="378" cy="392" r="12" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            # Huge soaring scalloped emerald raptor wings with purple feather tips
            f'<path d="M206,246 C142,166 78,108 48,144 C46,204 82,276 122,312 L148,284 L164,316 L208,286 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M306,246 C370,166 434,108 464,144 C466,204 430,276 390,312 L364,284 L348,316 L304,286 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M74,162 C88,214 114,258 148,278 L186,264 C144,226 106,184 74,162 Z" fill="{c2}" opacity="0.82"/>',
            f'<path d="M438,162 C424,214 398,258 364,278 L326,264 C368,226 406,184 438,162 Z" fill="{c2}" opacity="0.82"/>',
            # Crimson wing-shoulder jewels
            f'<circle cx="146" cy="212" r="15" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="366" cy="212" r="15" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            # Powerful talon feet
            f'<path d="M214,358 L194,404 L218,396 L228,412 L242,364 Z" fill="{eye}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M298,358 L318,404 L294,396 L284,412 L270,364 Z" fill="{eye}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Muscular feathered bird torso + purple chest plate + crimson core gems
            f'<ellipse cx="256" cy="298" rx="68" ry="74" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M206,262 Q256,242 306,262 L292,338 Q256,356 220,338 Z" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="232" cy="288" r="12" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="280" cy="288" r="12" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            # Crested raptor head + purple horn + sweeping white brows/mustache + hooked beak
            f'<polygon points="256,64 236,136 276,136" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="176" rx="58" ry="52" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M186,154 Q224,132 256,156 Q288,132 326,154" fill="none" stroke="#f8fafc" stroke-width="11" stroke-linecap="round"/>',
            *fierce_eyes(228, 284, 174, w=30, h=17, iris=eye, sclera="#ffffff"),
            f'<polygon points="236,192 276,192 256,226" fill="{eye}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M204,202 Q178,224 198,236 M308,202 Q334,224 314,236" fill="none" stroke="#f8fafc" stroke-width="8" stroke-linecap="round"/>',
        ]

    if form_id == "f-642-totem":
        # Thundurus Therian Forme: agile bipedal storm-dragon genie with beaded lightning tail & cloud shoulders!
        return [
            # Long crackling beaded lightning tail sweeping dramatically behind
            f'<path d="M286,336 C366,356 426,288 408,216 C394,174 358,186 356,226" fill="none" stroke="{S}" stroke-width="24" stroke-linecap="round"/>',
            f'<path d="M286,336 C366,356 426,288 408,216 C394,174 358,186 356,226" fill="none" stroke="{c2}" stroke-width="13" stroke-linecap="round"/>',
            f'<circle cx="386" cy="322" r="14" fill="{c1}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="408" cy="248" r="14" fill="{c1}" stroke="{S}" stroke-width="5"/>',
            f'<polygon points="356,226 334,196 376,202" fill="{eye}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            # Fluffed white thundercloud shoulder pauldrons
            f'<ellipse cx="166" cy="242" rx="44" ry="30" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="346" cy="242" rx="44" ry="30" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            # Clawed athletic arms & digitigrade raptor legs
            f'<path d="M162,256 C120,276 106,314 128,334 L164,316 L186,284 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M350,256 C392,276 406,314 384,334 L348,316 L326,284 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M196,342 L176,408 L228,408 L236,356 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M316,342 L336,408 L284,408 L276,356 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Sleek storm-dragon torso + jagged purple lightning-bolt belly markings
            f'<path d="M182,238 C184,202 328,202 330,238 C336,314 316,368 256,374 C196,368 176,314 182,238 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="214,244 256,274 298,244 282,318 256,348 230,318" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="256,268 272,296 256,322 240,296" fill="{eye}"/>',
            # Swept white hair-mane, sharp forehead lightning horn & fierce face
            f'<path d="M206,154 C192,102 320,102 306,154 Z" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="256,64 238,136 274,136" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="176" rx="56" ry="50" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            cel_highlight(232, 148, 20, 9, -18, 0.30),
            *fierce_eyes(228, 284, 174, w=30, h=17, iris=eye, sclera="#ffffff"),
            f'<path d="M214,200 Q256,220 298,200" fill="none" stroke="{c3}" stroke-width="9" stroke-linecap="round"/>',
        ]

    if form_id == "f-645-totem":
        # Landorus Therian Forme: regal quadrupedal harvest-guardian tiger with cloud mane, bold paws & spiked rope-tail!
        return [
            # Heavy knotted rope-tail with harvest spikes curving high behind
            f'<path d="M316,324 C396,334 438,242 406,164 C384,126 350,144 358,184" fill="none" stroke="{S}" stroke-width="26" stroke-linecap="round"/>',
            f'<path d="M316,324 C396,334 438,242 406,164 C384,126 350,144 358,184" fill="none" stroke="{c1}" stroke-width="14" stroke-linecap="round"/>',
            f'<circle cx="406" cy="242" r="15" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="402" cy="166" r="16" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            # Muscular tiger hind legs + broad clawed forepaws planted boldly
            f'<path d="M134,306 C106,332 108,396 146,404 L184,404 L186,336 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M378,306 C406,332 404,396 366,404 L328,404 L326,336 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M174,316 L168,412 L226,412 L228,326 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M338,316 L344,412 L286,412 L284,326 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # White paw claws
            f'<polygon points="174,412 184,394 196,412 208,394 220,412" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            f'<polygon points="292,412 304,394 316,412 328,394 338,412" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            # Broad feline torso + spotted flank markings
            f'<ellipse cx="256" cy="312" rx="108" ry="70" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            cel_shadow("M356,288 C366,342 324,380 256,380 C306,372 342,340 348,292 Z", 0.18),
            # Regal billowing white cloud-mane collar around chest & shoulders
            f'<path d="M144,248 C132,204 188,184 218,208 C240,186 272,186 294,208 C324,184 380,204 368,248 '
            f'C384,284 338,314 300,296 C276,322 236,322 212,296 C174,314 128,284 144,248 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Crowned tiger head + swept purple-pink forehead horn & pointed feline ears
            f'<polygon points="184,158 158,104 214,136" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="328,158 354,104 298,136" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="256,64 234,132 278,132" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="182" rx="66" ry="56" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            cel_highlight(232, 148, 22, 10, -16, 0.28),
            # Sweeping white eyebrows & grand mustache
            f'<path d="M196,162 Q226,144 252,164 M316,162 Q286,144 260,164" fill="none" stroke="{c2}" stroke-width="10" stroke-linecap="round"/>',
            *fierce_eyes(226, 286, 180, w=30, h=17, iris=eye, sclera="#ffffff"),
            f'<path d="M188,214 Q224,196 256,214 Q288,196 324,214 Q296,238 256,226 Q216,238 188,214 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
        ]

    if form_id == "f-646-blanco":
        # White Kyurem: majestic asymmetrical Reshiram-fused white dragon with blazing orange-red jets & crystalline ice armor!
        return [
            # Massive blazing jet-turbine tail sweeping behind right
            f'<path d="M312,334 L416,304 L438,348 L398,386 L306,368 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="416,304 468,286 446,336 474,364 416,368" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Huge feathered white dragon wings with glowing flare tips
            f'<path d="M204,244 C132,162 66,112 46,166 C48,224 94,274 136,296 L154,264 L182,294 L208,274 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M308,244 C380,162 446,112 466,166 C464,224 418,274 376,296 L358,264 L330,294 L304,274 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="58,154 96,174 72,216" fill="{c2}"/><polygon points="454,154 416,174 440,216" fill="{c2}"/>',
            # Twin glowing overdrive power conduits linking wings to back
            f'<path d="M142,216 Q188,246 226,262 M370,216 Q324,246 286,262" fill="none" stroke="{c2}" stroke-width="8" stroke-linecap="round"/>',
            # Armored dragon legs & claws
            f'<path d="M188,334 L168,408 L224,408 L234,348 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M324,334 L344,408 L288,408 L278,348 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Sleek draconic torso + jagged glacial ice shoulder plates
            f'<path d="M184,236 C188,196 324,196 328,236 C334,316 312,374 256,378 C200,374 178,316 184,236 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="172,232 222,208 214,274 166,268" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<polygon points="340,232 290,208 298,274 346,268" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Blazing orange chest core rings
            f'<path d="M214,264 Q256,282 298,264 M222,296 Q256,314 290,296" fill="none" stroke="{c2}" stroke-width="9" stroke-linecap="round"/>',
            cel_shadow("M318,246 C324,314 296,368 256,374 C290,362 312,318 312,248 Z", 0.16),
            # Sculpted white dragon head + asymmetrical crystalline ice helmet-crest & blazing plume
            f'<polygon points="256,64 218,144 294,144" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="256,82 242,134 270,134" fill="{c2}"/>',
            f'<path d="M196,164 C202,118 310,118 316,164 L298,218 L256,232 L214,218 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(234, 144, 22, 9, -14, 0.34),
            *fierce_eyes(228, 284, 174, w=30, h=17, iris=eye, sclera="#ffffff"),
            f'<path d="M222,206 L238,218 L256,208 L274,218 L290,206" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]

    if form_id == "f-646-negro":
        # Black Kyurem: colossal asymmetrical Zekrom-fused obsidian dragon with electric-blue overdrive conduits & glacial ice armor!
        return [
            # Massive crackling electric generator tail
            f'<path d="M312,334 L420,296 L444,344 L402,390 L306,368 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="402,314 458,298 442,344 466,370 404,372" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Broad armored obsidian Zekrom-wings with surging cyan lightning blades
            f'<path d="M204,238 C134,158 68,110 48,166 C56,232 102,282 146,304 L208,278 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M308,238 C378,158 444,110 464,166 C456,232 410,282 366,304 L304,278 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M72,166 L142,216 L112,256 M440,166 L370,216 L400,256" fill="none" stroke="{c2}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>',
            # Heavy muscular dragon legs + claws
            f'<path d="M184,334 L164,408 L224,408 L234,348 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M328,334 L348,408 L288,408 L278,348 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Heavy armored obsidian torso + surging cyan voltage tubes
            f'<path d="M178,236 C182,194 330,194 334,236 C340,316 314,376 256,380 C198,376 172,316 178,236 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Iconic asymmetrical glacial-ice shoulder carapace on left & surging black-blue arm on right
            f'<polygon points="154,226 220,198 214,284 156,288" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M326,226 C372,226 396,264 380,308 L342,304 L322,268 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M342,248 L374,274 M336,276 L368,296" stroke="{c2}" stroke-width="7" stroke-linecap="round"/>',
            # Glowing overdrive chest core
            f'<polygon points="256,246 292,286 256,334 220,286" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="256,264 274,286 256,312 238,286" fill="#ffffff" opacity="0.55"/>',
            # Armored dragon head + jagged ice crown & thunder-crest
            f'<polygon points="256,64 220,142 292,142" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="256,78 242,130 270,130" fill="{c2}"/>',
            f'<path d="M194,164 C200,118 312,118 318,164 L300,218 L256,234 L212,218 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(232, 144, 22, 9, -14, 0.24),
            *fierce_eyes(228, 284, 174, w=30, h=17, iris=eye, sclera="#ffffff"),
            f'<path d="M222,206 L238,218 L256,208 L274,218 L290,206" fill="none" stroke="{c3}" stroke-width="5.5" stroke-linecap="round"/>',
        ]

    if form_id == "f-720-desatado":
        # Hoopa Unbound: colossal 6-armed djinn titan floating through golden hyperspace rings!
        return [
            # Six floating dimensional golden portals + six muscular djinn arms!
            f'<ellipse cx="114" cy="176" rx="22" ry="34" fill="none" stroke="{c2}" stroke-width="10"/>',
            f'<path d="M114,176 L58,136 L78,194 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<ellipse cx="398" cy="176" rx="22" ry="34" fill="none" stroke="{c2}" stroke-width="10"/>',
            f'<path d="M398,176 L454,136 L434,194 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<ellipse cx="102" cy="276" rx="22" ry="34" fill="none" stroke="{c2}" stroke-width="10"/>',
            f'<path d="M102,276 L48,266 L76,314 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<ellipse cx="410" cy="276" rx="22" ry="34" fill="none" stroke="{c2}" stroke-width="10"/>',
            f'<path d="M410,276 L464,266 L436,314 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Floating spectral djinn lower tail-wisp + waist hoop
            f'<path d="M204,334 C208,386 244,412 256,418 C268,412 304,386 308,334 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="346" rx="76" ry="18" fill="none" stroke="{c2}" stroke-width="10"/>',
            # Broad muscular djinn chest + glowing magenta belly portal core
            f'<path d="M174,218 C178,186 334,186 338,218 L322,344 L190,344 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_shadow("M326,222 L316,342 L268,342 C298,332 314,296 318,224 Z", 0.20),
            f'<circle cx="256" cy="278" r="34" fill="{c3}" stroke="{c2}" stroke-width="9"/>',
            f'<circle cx="256" cy="278" r="14" fill="#1e293b"/>',
            # Wild magenta hair plume + giant curved golden-tipped horns
            f'<path d="M214,132 C214,68 298,68 298,132 Z" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M208,144 C156,96 138,148 182,172" fill="none" stroke="{S}" stroke-width="20" stroke-linecap="round"/>',
            f'<path d="M208,144 C156,96 138,148 182,172" fill="none" stroke="{c2}" stroke-width="11" stroke-linecap="round"/>',
            f'<path d="M304,144 C356,96 374,148 330,172" fill="none" stroke="{S}" stroke-width="20" stroke-linecap="round"/>',
            f'<path d="M304,144 C356,96 374,148 330,172" fill="none" stroke="{c2}" stroke-width="11" stroke-linecap="round"/>',
            # Fierce djinn head + glowing third-eye jewel + menacing grin
            f'<ellipse cx="256" cy="176" rx="58" ry="50" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="256,138 268,154 256,166 244,154" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            *fierce_eyes(228, 284, 178, w=30, h=17, iris=eye, sclera="#ffffff"),
            f'<path d="M218,204 Q256,226 294,204" fill="none" stroke="{c2}" stroke-width="6.5" stroke-linecap="round"/>',
        ]

    if form_id == "f-800-alas":
        # Dawn Wings Necrozma: Lunala's starry bat-crescent wings fused with Necrozma's black prism claws & prismatic visor!
        return [
            # Sweeping golden lunar crescent aura behind wings
            f'<path d="M78,128 C142,66 370,66 434,128" fill="none" stroke="{c3}" stroke-width="10" stroke-linecap="round" opacity="0.85"/>',
            # Giant starry Lunala bat-wings with scalloped crescent bays
            f'<path d="M224,252 C164,162 96,102 44,144 C42,238 82,324 144,368 C154,324 184,306 226,312 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M288,252 C348,162 416,102 468,144 C470,238 430,324 368,368 C358,324 328,306 286,312 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Golden lunar wing-edge rims
            f'<path d="M54,152 C56,232 90,308 140,352" fill="none" stroke="{c3}" stroke-width="8" stroke-linecap="round"/>',
            f'<path d="M458,152 C456,232 422,308 372,352" fill="none" stroke="{c3}" stroke-width="8" stroke-linecap="round"/>',
            # Sharp black Necrozma prism-claw armor clamped onto both wings!
            f'<polygon points="108,168 188,214 148,274 88,242" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="404,168 324,214 364,274 424,242" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Sweeping lunar tail-crescent
            f'<path d="M214,334 L256,422 L298,334 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="236,348 256,400 276,348" fill="{c3}"/>',
            # Central black prism ribcage torso + blazing cyan prism heart
            f'<polygon points="204,216 308,216 322,316 256,356 190,316" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="256,238 286,282 256,326 226,282" fill="{eye}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="256,254 270,282 256,308 242,282" fill="#ffffff" opacity="0.65"/>',
            # Iconic angular Necrozma prism crown-mask over Lunala's head + prismatic mosaic eyes!
            f'<polygon points="184,136 224,84 256,122 288,84 328,136 306,214 206,214" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_highlight(244, 126, 22, 9, -12, 0.25),
            f'<polygon points="212,158 248,166 238,186 216,182" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            f'<polygon points="300,158 264,166 274,186 296,182" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<polygon points="222,190 250,196 244,206" fill="#ec4899"/>',
            f'<polygon points="290,190 262,196 268,206" fill="{eye}"/>',
        ]

    if form_id == "f-800-melena":
        # Dusk Mane Necrozma: Solgaleo solar-lion fused with Necrozma's jagged black prism armor & golden sunburst mane!
        return [
            # Barbed prism lion-tail arcing behind right
            f'<path d="M324,316 C394,312 436,246 416,184" fill="none" stroke="{S}" stroke-width="22" stroke-linecap="round"/>',
            f'<path d="M324,316 C394,312 436,246 416,184" fill="none" stroke="{c1}" stroke-width="12" stroke-linecap="round"/>',
            f'<polygon points="416,184 390,148 432,148 448,184 416,204" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Radiant golden-orange sunburst lion mane flaring behind head!
            f'<polygon points="256,64 292,126 362,102 346,174 410,204 352,252 386,312 316,304 256,348 196,304 126,312 160,252 102,204 166,174 150,102 220,126" '
            f'fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="256,88 286,144 342,134 334,196 376,222 326,258 256,296 186,258 136,222 178,196 170,134 226,144" '
            f'fill="{c3}" opacity="0.72"/>',
            # Heavy lion limbs clad in angular black Necrozma prism gauntlets
            f'<path d="M164,312 L144,406 L208,406 L218,324 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M348,312 L368,406 L304,406 L294,324 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="154,386 198,386 190,414 162,414" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<polygon points="314,386 358,386 350,414 322,414" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            # Armored lion chest + jagged black Necrozma back-claws + glowing cyan core
            f'<path d="M174,256 C182,216 330,216 338,256 L326,356 L186,356 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="256,256 292,296 256,342 220,296" fill="{eye}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="256,272 272,296 256,320 240,296" fill="#ffffff" opacity="0.65"/>',
            # Black angular prism lion-visor head + glowing prismatic eyes!
            f'<polygon points="188,162 224,116 256,144 288,116 324,162 308,232 256,248 204,232" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_highlight(236, 152, 22, 9, -12, 0.24),
            f'<polygon points="212,174 248,184 238,204 216,198" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            f'<polygon points="300,174 264,184 274,204 296,198" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            f'<path d="M222,222 L240,234 L256,222 L272,234 L290,222" fill="none" stroke="{c2}" stroke-width="5.5" stroke-linecap="round"/>',
        ]

    if form_id == "f-801-vetusto":
        # Magearna Original Color: antique Poké-Ball crimson/gold/white clockwork princess with gear halo!
        gear_teeth = []
        for angle in range(0, 360, 45):
            gear_teeth.append(
                f'<rect x="242" y="88" width="28" height="32" rx="6" fill="{c2}" stroke="{S}" stroke-width="6" '
                f'transform="rotate({angle} 256 176)"/>'
            )
        return gear_teeth + [
            # Clockwork gear halo ring behind head
            f'<circle cx="256" cy="176" r="76" fill="none" stroke="{c2}" stroke-width="14"/>',
            # Mechanical bunny-ear antennae
            f'<path d="M214,132 L182,66 L222,102 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M298,132 L330,66 L290,102 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Delicate clockwork arms
            f'<path d="M204,254 C156,264 134,302 152,326 L186,312 L212,282 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M308,254 C356,264 378,302 360,326 L326,312 L300,282 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Iconic Poké-Ball hoop-skirt (crimson upper dome, white lower half, golden center band + clasp!)
            f'<path d="M168,326 C168,246 344,246 344,326 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M168,326 C168,408 344,408 344,326 Z" fill="{c3}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<rect x="164" y="314" width="184" height="24" rx="8" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="326" r="22" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="326" r="10" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            # Antique metallic torso & rounded head
            f'<path d="M226,222 L286,222 L294,274 L218,274 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="180" r="54" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M204,186 C206,218 228,234 256,234 C284,234 306,218 308,186 Z" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            cel_highlight(234, 148, 20, 10, -18, 0.32),
            *cute_eyes(234, 278, 182, r=12.5, iris=eye, sclera="#ffffff"),
            f'<circle cx="256" cy="206" r="5" fill="{c2}" stroke="{S}" stroke-width="2.5"/>',
        ]

    if form_id == "f-905-totem":
        # Enamorus Therian Forme: mythical soft-shelled love-turtle with emerald jewel-shell, coiled pink serpent tail & cloud ruff!
        return [
            # Coiled pink serpent-tail looping gracefully over and around the emerald shell!
            f'<path d="M336,336 C414,332 436,214 374,158 C342,130 314,156 326,192" fill="none" stroke="{S}" stroke-width="26" stroke-linecap="round"/>',
            f'<path d="M336,336 C414,332 436,214 374,158 C342,130 314,156 326,192" fill="none" stroke="{c1}" stroke-width="14" stroke-linecap="round"/>',
            f'<circle cx="388" cy="236" r="12" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="372" cy="162" r="13" fill="{eye}" stroke="{S}" stroke-width="4.5"/>',
            # Sturdy pink clawed turtle limbs
            f'<path d="M142,334 L122,396 L176,396 L186,342 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M370,334 L390,396 L336,396 L326,342 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M204,352 L196,408 L242,408 L244,356 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M308,352 L316,408 L270,408 L268,356 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Sculpted domed emerald-green carapace inlaid with pink heart-plates!
            f'<path d="M126,336 C126,184 386,184 386,336 C386,368 126,368 126,336 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="256,212 314,254 294,322 218,322 198,254" fill="{c1}" opacity="0.45" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<path d="M256,304 C232,282 228,258 246,258 C254,258 256,268 256,268 C256,268 258,258 266,258 C284,258 280,282 256,304 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="5"/>',
            cel_highlight(212, 232, 34, 14, -26, 0.30),
            # Soft white cloud-ruff collar around turtle neck
            f'<path d="M168,266 C158,236 196,222 220,238 C240,222 272,222 292,238 C316,222 354,236 344,266 '
            f'C350,294 314,310 288,296 C268,312 244,312 224,296 C198,310 162,294 168,266 Z" '
            f'fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Crowned pink turtle head + coiled heart-crest horn & glowing yellow eyes
            f'<path d="M256,82 C232,96 234,132 256,144 C278,132 280,96 256,82 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="186" rx="58" ry="50" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_highlight(232, 158, 20, 9, -18, 0.30),
            *fierce_eyes(230, 282, 186, w=28, h=16, iris=eye, sclera="#ffffff"),
            f'<path d="M236,214 Q256,224 276,214" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]

    if form_id == "f-999-cofre":
        # Gimmighoul Chest Form: ornate crimson-and-gold treasure chest overflowing with glittering gold coins & ghostly Gimmighoul peeking out!
        return [
            # Hinged open crimson treasure-chest lid tilted upward behind coins
            f'<path d="M126,196 L150,104 C196,82 316,82 362,104 L386,196 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M168,100 L152,196 M344,100 L360,196" stroke="{c2}" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M142,138 Q256,118 370,138" fill="none" stroke="{c2}" stroke-width="10"/>',
            # Dark interior cavity of open chest
            f'<path d="M132,196 L380,196 L364,252 L148,252 Z" fill="#1e293b" stroke="{S}" stroke-width="7"/>',
            # Mound of glittering gold coins brimming out of chest!
            f'<ellipse cx="182" cy="224" rx="28" ry="18" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="330" cy="224" rx="28" ry="18" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="216" cy="236" rx="30" ry="18" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="296" cy="236" rx="30" ry="18" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="256" cy="242" rx="32" ry="18" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            # Tiny ghostly silver-white Gimmighoul popping proudly out of the coin pile!
            f'<path d="M236,158 C216,114 176,118 186,144" fill="none" stroke="{S}" stroke-width="12" stroke-linecap="round"/>',
            f'<path d="M236,158 C216,114 176,118 186,144" fill="none" stroke="{c2}" stroke-width="6" stroke-linecap="round"/>',
            f'<path d="M276,158 C296,114 336,118 326,144" fill="none" stroke="{S}" stroke-width="12" stroke-linecap="round"/>',
            f'<path d="M276,158 C296,114 336,118 326,144" fill="none" stroke="{c2}" stroke-width="6" stroke-linecap="round"/>',
            f'<ellipse cx="256" cy="196" rx="44" ry="44" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            cel_highlight(238, 170, 16, 8, -20, 0.36),
            # Iconic concentric ring eyes of Gimmighoul
            f'<circle cx="238" cy="192" r="14" fill="#ffffff" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="238" cy="192" r="7" fill="{c2}" stroke="{S}" stroke-width="3"/>',
            f'<circle cx="238" cy="192" r="3" fill="{eye}"/>',
            f'<circle cx="274" cy="192" r="14" fill="#ffffff" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="274" cy="192" r="7" fill="{c2}" stroke="{S}" stroke-width="3"/>',
            f'<circle cx="274" cy="192" r="3" fill="{eye}"/>',
            f'<path d="M244,218 Q256,226 268,218" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
            # Lower crimson treasure-chest base + golden trim straps & ornate keyhole lockplate
            f'<path d="M124,244 L388,244 L368,392 C366,406 146,406 144,392 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M160,244 L172,398 M352,244 L340,398" stroke="{c2}" stroke-width="16"/>',
            f'<rect x="122" y="240" width="268" height="24" rx="8" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            cel_shadow("M362,266 L354,394 L302,398 C332,386 350,348 352,266 Z", 0.20),
            f'<polygon points="234,252 278,252 284,302 256,318 228,302" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="278" r="8" fill="{eye}"/>',
            f'<polygon points="252,282 260,282 262,298 250,298" fill="{eye}"/>',
        ]

    if form_id == "f-647-brio":
        # Keldeo Resolute Form: dynamic rearing Mythical Sword-Colt with towering ridged dark-blue sword-horn,
        # iconic 3 Swords-of-Justice head plumes (cyan, orange-gold, bright green), windswept mane & fierce eyes!
        hoof_col = "#38bdf8" if not shiny else "#2dd4bf"
        plume_1 = "#38bdf8"  # Cobalion teal-cyan plume
        plume_2 = "#f59e0b"  # Terrakion amber-orange plume
        plume_3 = "#22c55e"  # Virizion emerald-green plume
        return [
            # Dynamic billowing feathery cerulean/teal tail sweeping high behind!
            f'<path d="M326,266 C394,218 456,244 438,308 C416,336 376,332 332,302 Z" fill="{hoof_col}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M356,272 C390,256 416,266 420,288" fill="none" stroke="#ffffff" stroke-width="5" opacity="0.55" stroke-linecap="round"/>',
            # Prancing energetic colt legs (front left hoof raised in battle stance + aqua hooves!)
            f'<path d="M188,318 L146,368 L172,386 L216,326 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M224,328 L216,412 L248,412 L254,328 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M308,322 L322,412 L354,412 L340,318 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="146,368 172,386 156,404 132,386" fill="{hoof_col}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<rect x="216" y="384" width="32" height="28" rx="4" fill="{hoof_col}" stroke="{S}" stroke-width="5"/>',
            f'<rect x="322" y="384" width="32" height="28" rx="4" fill="{hoof_col}" stroke="{S}" stroke-width="5"/>',
            # Athletic cream colt body + cel-shadow
            f'<path d="M180,264 C194,224 314,224 348,264 C364,292 354,334 316,338 L198,338 C168,324 168,292 180,264 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_shadow("M342,272 C358,298 344,330 312,336 L268,336 C312,324 334,298 332,272 Z", 0.16),
            # Fierce swept spiky crimson (or shiny emerald) mane ruff!
            f'<path d="M144,248 C126,214 148,180 184,180 C198,148 258,150 282,184 C316,192 324,234 292,262 C268,290 218,298 184,282 C154,288 134,268 144,248 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # ICONIC THREE COLORFUL HEAD PLUMES (Cobalion blue, Terrakion orange, Virizion green) flanking the horn!
            f'<path d="M236,156 C272,118 326,110 342,138 C312,158 274,166 244,174 Z" fill="{plume_1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M244,170 C288,144 342,148 346,176 C312,186 276,184 246,186 Z" fill="{plume_2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M242,182 C284,174 330,188 324,212 C292,212 264,202 242,196 Z" fill="{plume_3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Pointed aqua ears
            f'<path d="M174,144 C150,104 162,88 192,116 L204,142 Z" fill="{hoof_col}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # ICONIC GIANT CURVED DARK-BLUE RIDGED SWORD-HORN (Resolute Form signature!)
            f'<path d="M196,144 C192,102 204,54 222,44 C236,68 238,112 228,146 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M202,126 L230,118 M204,104 L232,96 M208,82 L228,76" stroke="#ffffff" stroke-width="4.5" opacity="0.65" stroke-linecap="round"/>',
            # Determined sculpted cream head + bold sweeping eyebrows + fierce battle eyes!
            f'<path d="M164,180 C168,132 250,132 254,180 C256,216 234,238 209,240 C184,238 162,216 164,180 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M164,160 C178,138 198,144 209,162 C220,144 240,138 254,160" fill="none" stroke="{hoof_col}" stroke-width="11" stroke-linecap="round"/>',
            cel_highlight(192, 156, 15, 7, -18, 0.38),
            *fierce_eyes(188, 232, 186, w=26, h=15, iris=eye, sclera="#ffffff"),
            f'<path d="M198,218 Q209,224 220,218" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]

    if form_id == "f-718-10":
        # Zygarde 10% Forme: sleek obsidian/shiny-white cyber-Doberman hound with flowing emerald/teal scarf!
        return [
            # Flowing emerald energy-scarf streaming dramatically backward from neck!
            f'<path d="M196,226 C272,188 358,158 432,178 C398,214 336,238 256,256 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M242,226 L388,188" stroke="#ffffff" stroke-width="4.5" opacity="0.45" stroke-linecap="round"/>',
            # Sleek sprinting canine hindquarters & slender legs with glowing hex-armor!
            f'<path d="M154,284 L132,404 L172,404 L196,316 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M204,296 L192,408 L228,408 L238,318 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M312,286 L344,404 L384,404 L348,304 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M282,296 L296,408 L330,408 L316,314 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Glowing emerald hex-plates on foreleg & flank
            f'<polygon points="148,334 176,334 172,364 144,364" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            f'<polygon points="326,334 354,334 360,364 332,364" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            # Athletic streamlined Doberman hound body + glowing crimson chest core!
            f'<path d="M148,256 C158,214 342,216 364,258 C374,296 346,326 296,322 L198,322 C164,322 142,296 148,256 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_shadow("M356,262 C368,294 344,322 294,320 L248,320 C298,314 344,292 348,262 Z", 0.18),
            f'<polygon points="164,262 198,278 186,312 156,294" fill="{c3}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<polygon points="248,248 294,248 308,278 286,304 242,304 232,278" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            # Sharp pointed Doberman ears + angular cyber-hound head & snout!
            f'<polygon points="144,186 122,102 178,154" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="184,174 186,96 220,158" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M98,212 L148,166 L216,174 L222,226 L168,242 L98,228 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(156, 184, 18, 7, -18, 0.28),
            f'<polygon points="134,192 172,188 164,208 136,206" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="152" cy="198" r="4" fill="#ffffff"/>',
            f'<path d="M108,222 L152,228" stroke="{c2}" stroke-width="5" stroke-linecap="round"/>',
        ]

    if form_id == "f-718-completo":
        # Zygarde Complete Forme (100%): colossal ecosystem guardian mecha-titan with 4-wing hexagonal cape!
        return [
            # Iconic 4-tendril hexagonal prism wing-cape flaring outward with emerald/cyan/crimson energy cells!
            f'<path d="M174,216 L54,104 L88,236 L176,262 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M338,216 L458,104 L424,236 L336,262 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M174,268 L62,272 L96,368 L184,322 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M338,268 L450,272 L416,368 L328,322 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Glowing hexagonal Zygarde cells on all four wing-tendrils!
            f'<polygon points="104,158 134,174 128,204 98,188" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            f'<polygon points="408,158 378,174 384,204 414,188" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            f'<polygon points="108,298 138,298 134,328 104,328" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<polygon points="404,298 374,298 378,328 408,328" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            # Towering armored obsidian mecha legs & heavy waist
            f'<path d="M188,342 L172,414 L232,414 L242,356 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M324,342 L340,414 L280,414 L270,356 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Broad armored mecha torso + iconic chest face-mouth glowing with white-gold teeth & multi-core gems!
            f'<path d="M164,196 L348,196 L332,358 L180,358 Z" fill="{c1}" stroke="{S}" stroke-width="9.5" stroke-linejoin="round"/>',
            cel_shadow("M342,202 L328,354 L278,354 C308,334 328,284 334,202 Z", 0.18),
            f'<polygon points="196,216 316,216 296,312 256,336 216,312" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<polygon points="214,244 256,282 298,244 288,288 256,314 224,288" fill="#ffffff" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="212" cy="232" r="10" fill="{c3}" stroke="{S}" stroke-width="3.5"/>',
            f'<circle cx="300" cy="232" r="10" fill="{eye}" stroke="{S}" stroke-width="3.5"/>',
            # Crested mecha-knight head + glowing emerald hexagon visor!
            f'<polygon points="212,138 192,76 244,118 256,82 268,118 320,76 300,138" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="214,126 298,126 306,184 256,200 206,184" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(234, 138, 16, 6, -12, 0.28),
            f'<polygon points="222,152 290,152 282,174 230,174" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="240" cy="162" r="5" fill="#ffffff"/><circle cx="272" cy="162" r="5" fill="#ffffff"/>',
        ]

    if form_id == "f-800-ultra":
        # Ultra Necrozma: blinding radiant golden light-dragon god with 4 colossal X-prism wings!
        return [
            # Radiant golden sun-halo behind light-dragon
            f'<circle cx="256" cy="242" r="168" fill="none" stroke="{c2}" stroke-width="7" stroke-dasharray="16 12" opacity="0.8"/>',
            # Upper colossal serrated golden prism-wings!
            f'<polygon points="222,226 48,88 78,196 146,232 214,256" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="290,226 464,88 434,196 366,232 298,256" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="196,226 84,126 112,194 186,236" fill="{c3}" opacity="0.72"/>',
            f'<polygon points="316,226 428,126 400,194 326,236" fill="{c3}" opacity="0.72"/>',
            # Lower sweeping golden X-wings!
            f'<polygon points="218,268 74,312 108,386 196,336 226,296" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="294,268 438,312 404,386 316,336 286,296" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Luminous crystalline dragon tail & legs
            f'<polygon points="232,334 256,426 280,334" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="218,318 184,394 224,386 244,334" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="294,318 328,394 288,386 268,334" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Slender luminous prism torso + blinding white light-core
            f'<polygon points="216,216 296,216 306,298 256,352 206,298" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="256,228 282,276 256,326 230,276" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            cel_highlight(242, 244, 14, 22, -12, 0.34),
            # Iconic radiant star-crest dragon head + glowing prismatic cyan/gold eyes!
            f'<polygon points="256,56 288,126 346,118 306,174 288,218 224,218 206,174 166,118 224,126" '
            f'fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="256,82 274,132 256,162 238,132" fill="{c3}"/>',
            f'<polygon points="218,166 248,176 238,194 222,188" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            f'<polygon points="294,166 264,176 274,194 290,188" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="232" cy="176" r="4" fill="#ffffff"/><circle cx="280" cy="176" r="4" fill="#ffffff"/>',
        ]

    return None
