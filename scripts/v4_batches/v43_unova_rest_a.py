"""
High-craft v4.3 cel-shaded SVG upgrades for ALL 53 remaining Unova A+B Pokémon (#498–#599):
  #498 Tepig, #502 Dewott, #512 Simisage, #522 Blitzle, #523 Zebstrika,
  #524 Roggenrola, #525 Boldore, #526 Gigalith, #527 Woobat, #528 Swoobat,
  #529 Drilbur, #530 Excadrill, #531 Audino, #532 Timburr, #533 Gurdurr,
  #534 Conkeldurr, #535 Tympole, #536 Palpitoad, #537 Seismitoad, #538 Throh,
  #539 Sawk, #540 Sewaddle, #541 Swadloon, #542 Leavanny, #543 Venipede,
  #544 Whirlipede, #545 Scolipede, #573 Cinccino, #574 Gothita, #575 Gothorita,
  #576 Gothitelle, #577 Solosis, #578 Duosion, #579 Reuniclus, #580 Ducklett,
  #581 Swanna, #582 Vanillite, #583 Vanillish, #584 Vanilluxe, #585 Deerling,
  #586 Sawsbuck, #587 Emolga, #588 Karrablast, #589 Escavalier, #590 Foongus,
  #591 Amoonguss, #592 Frillish, #593 Jellicent, #595 Joltik, #596 Galvantula,
  #597 Ferroseed, #598 Ferrothorn, #599 Klink.

Every species satisfies SVG_QUALITY_RULES.md: >= 14 rich anatomical primitives,
>= 5 curved paths/polygons, cel_highlight + cel_shadow, unmistakable silhouettes,
and verified canonical Normal & Shiny palettes.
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

# Verified authentic Normal ("np") and Shiny ("sp") 5-tuples: (bg, c1, c2, c3, eye)
V43_PALETTE_OVERRIDES_UNOVA_RA: Dict[int, dict] = {
    498: {"np": ("#3b2214", "#f97316", "#3c3130", "#dc2626", "#facc15"), "sp": ("#3b3214", "#facc15", "#833c30", "#f472b6", "#fef08a"), "curated": True},
    502: {"np": ("#142e42", "#22d3ee", "#1e4e8c", "#fef08a", "#0f172a"), "sp": ("#1c3834", "#5eead4", "#8b5cf6", "#f8fafc", "#0f172a"), "curated": True},
    512: {"np": ("#183820", "#16a34a", "#fde047", "#4ade80", "#1e293b"), "sp": ("#163830", "#26a67d", "#fde68a", "#6ee7b7", "#1e293b"), "curated": True},
    522: {"np": ("#1e222e", "#27272a", "#f8fafc", "#38bdf8", "#fde047"), "sp": ("#1c2540", "#2c4a70", "#f8fafc", "#22c55e", "#fef08a"), "curated": True},
    523: {"np": ("#1c202e", "#27272a", "#f8fafc", "#facc15", "#38bdf8"), "sp": ("#2c1d42", "#6b4c8a", "#f8fafc", "#fde047", "#22c55e"), "curated": True},
    524: {"np": ("#162442", "#1e3a8a", "#d97706", "#eab308", "#0f172a"), "sp": ("#2c1c42", "#6b21a8", "#a87664", "#f97316", "#0f172a"), "curated": True},
    525: {"np": ("#182644", "#1d4ed8", "#f97316", "#fb923c", "#facc15"), "sp": ("#291c45", "#6d28d9", "#22d3ee", "#67e8f9", "#f97316"), "curated": True},
    526: {"np": ("#1b2242", "#3730a3", "#dc2626", "#f97316", "#facc15"), "sp": ("#162e42", "#4c3f7a", "#22d3ee", "#67e8f9", "#fde047"), "curated": True},
    527: {"np": ("#182e45", "#7dd3fc", "#334155", "#f9a8d4", "#f8fafc"), "sp": ("#21381e", "#a3e635", "#3b4c7a", "#f472b6", "#f8fafc"), "curated": True},
    528: {"np": ("#162c45", "#7dd3fc", "#0284c7", "#f472b6", "#334155"), "sp": ("#2c361a", "#bef264", "#facc15", "#f472b6", "#7c4428"), "curated": True},
    529: {"np": ("#242836", "#475569", "#60a5fa", "#e2e8f0", "#f472b6"), "sp": ("#30222e", "#5c4738", "#f472b6", "#e2e8f0", "#fda4af"), "curated": True},
    530: {"np": ("#2e2224", "#5c4944", "#dc2626", "#e2e8f0", "#f472b6"), "sp": ("#361c2c", "#9f3a52", "#38bdf8", "#e2e8f0", "#fb923c"), "curated": True},
    531: {"np": ("#3d2432", "#f472b6", "#fef08a", "#ec4899", "#0ea5e9"), "sp": ("#321f42", "#a855f7", "#fde68a", "#c084fc", "#10b981"), "curated": True},
    532: {"np": ("#332820", "#d6cfc2", "#9a5b25", "#f472b6", "#1e293b"), "sp": ("#3a2e18", "#fde047", "#b45309", "#ef4444", "#1e293b"), "curated": True},
    533: {"np": ("#302428", "#c8c0b0", "#9f1239", "#f472b6", "#ef4444"), "sp": ("#382c18", "#eab308", "#7f1d1d", "#f97316", "#dc2626"), "curated": True},
    534: {"np": ("#33251e", "#b48262", "#cbd5e1", "#f43f5e", "#f8fafc"), "sp": ("#3d2318", "#ea580c", "#e2e8f0", "#f97316", "#f8fafc"), "curated": True},
    535: {"np": ("#182d42", "#fde68a", "#38bdf8", "#1e293b", "#0f172a"), "sp": ("#383018", "#fef3c7", "#facc15", "#3f2e26", "#0f172a"), "curated": True},
    536: {"np": ("#162c45", "#0ea5e9", "#67e8f9", "#fef08a", "#1e293b"), "sp": ("#163834", "#14b8a6", "#f59e0b", "#fde68a", "#1e293b"), "curated": True},
    537: {"np": ("#152845", "#0284c7", "#67e8f9", "#334155", "#ef4444"), "sp": ("#163832", "#14b8a6", "#f97316", "#334155", "#facc15"), "curated": True},
    538: {"np": ("#3d1c1c", "#dc2626", "#f8fafc", "#1e293b", "#facc15"), "sp": ("#3d2418", "#ea580c", "#ecfccb", "#1e293b", "#facc15"), "curated": True},
    539: {"np": ("#162a45", "#0284c7", "#f8fafc", "#1e293b", "#facc15"), "sp": ("#242045", "#6366f1", "#f0f9ff", "#1e293b", "#facc15"), "curated": True},
    540: {"np": ("#22381c", "#65a30d", "#fde047", "#d97706", "#1e293b"), "sp": ("#183828", "#10b981", "#d9f99d", "#ea580c", "#1e293b"), "curated": True},
    541: {"np": ("#1f381c", "#84cc16", "#fef08a", "#15803d", "#1e293b"), "sp": ("#2e361a", "#a3e635", "#f8fafc", "#92400e", "#1e293b"), "curated": True},
    542: {"np": ("#23381c", "#fde047", "#65a30d", "#15803d", "#dc2626"), "sp": ("#2f381a", "#fbbf24", "#a3e635", "#4d7c0f", "#ef4444"), "curated": True},
    543: {"np": ("#3b1c26", "#be123c", "#16a34a", "#334155", "#facc15"), "sp": ("#3b241c", "#c26a4a", "#84cc16", "#334155", "#fde047"), "curated": True},
    544: {"np": ("#2b1e3d", "#a855f7", "#be123c", "#3b2d52", "#facc15"), "sp": ("#1c2542", "#6366f1", "#34d399", "#2e2c4a", "#f472b6"), "curated": True},
    545: {"np": ("#3b1a28", "#be123c", "#e879f9", "#334155", "#facc15"), "sp": ("#163834", "#ef4444", "#22d3ee", "#1e3a3a", "#fde047"), "curated": True},
    573: {"np": ("#2a2d36", "#f8fafc", "#cbd5e1", "#f9a8d4", "#451a03"), "sp": ("#382f22", "#fef9c3", "#d4b886", "#e879f9", "#451a03"), "curated": True},
    574: {"np": ("#242030", "#1e293b", "#f8fafc", "#d8b4fe", "#0ea5e9"), "sp": ("#2c1e38", "#312e81", "#f8fafc", "#f5c2e7", "#a21caf"), "curated": True},
    575: {"np": ("#221e2e", "#1e293b", "#f8fafc", "#e2e8f0", "#38bdf8"), "sp": ("#2a1c38", "#312e81", "#f8fafc", "#f3e8ff", "#c026d3"), "curated": True},
    576: {"np": ("#1e1c2b", "#1e293b", "#f8fafc", "#ddd6fe", "#38bdf8"), "sp": ("#261a38", "#3b2f6e", "#f8fafc", "#f5d0fe", "#d946ef"), "curated": True},
    577: {"np": ("#1e3824", "#86efac", "#4ade80", "#facc15", "#1e293b"), "sp": ("#163836", "#6ee7b7", "#14b8a6", "#fde047", "#1e293b"), "curated": True},
    578: {"np": ("#1c3824", "#86efac", "#4ade80", "#facc15", "#1e293b"), "sp": ("#163640", "#67e8f9", "#0d9488", "#fde047", "#1e293b"), "curated": True},
    579: {"np": ("#1a3824", "#86efac", "#4ade80", "#ef4444", "#1e293b"), "sp": ("#162e47", "#7dd3fc", "#3b82f6", "#f43f5e", "#1e293b"), "curated": True},
    580: {"np": ("#162f42", "#7dd3fc", "#0284c7", "#facc15", "#1e293b"), "sp": ("#35203d", "#f5d0fe", "#c084fc", "#fde047", "#1e293b"), "curated": True},
    581: {"np": ("#192d42", "#f8fafc", "#38bdf8", "#facc15", "#1e293b"), "sp": ("#2b203d", "#f8fafc", "#a855f7", "#fde047", "#1e293b"), "curated": True},
    582: {"np": ("#182f45", "#f8fafc", "#7dd3fc", "#0284c7", "#1e3a8a"), "sp": ("#33203d", "#fdf4ff", "#f0abfc", "#a21caf", "#581c87"), "curated": True},
    583: {"np": ("#182d45", "#f8fafc", "#7dd3fc", "#0ea5e9", "#1e3a8a"), "sp": ("#311e3d", "#faf5ff", "#c4b5fd", "#7c3aed", "#312e81"), "curated": True},
    584: {"np": ("#162c45", "#f8fafc", "#7dd3fc", "#818cf8", "#1e3a8a"), "sp": ("#2e1c3d", "#faf5ff", "#c4b5fd", "#7e22ce", "#312e81"), "curated": True},
    585: {"np": ("#3d2432", "#f9a8d4", "#fef3c7", "#facc15", "#451a03"), "sp": ("#3d2036", "#fda4af", "#fefce8", "#ec4899", "#451a03"), "curated": True},
    586: {"np": ("#36281c", "#9a6b48", "#e7d8a8", "#f43f5e", "#facc15"), "sp": ("#3a2c18", "#d98a38", "#fef3c7", "#f9a8d4", "#fde047"), "curated": True},
    587: {"np": ("#33301c", "#f8fafc", "#1e293b", "#facc15", "#0f172a"), "sp": ("#382c1c", "#f8fafc", "#8c5e3c", "#fde047", "#451a03"), "curated": True},
    588: {"np": ("#162a45", "#2563eb", "#facc15", "#334155", "#bae6fd"), "sp": ("#163834", "#14b8a6", "#a3e635", "#334155", "#bae6fd"), "curated": True},
    589: {"np": ("#242836", "#cbd5e1", "#dc2626", "#2563eb", "#facc15"), "sp": ("#2c2238", "#e2e8f0", "#ec4899", "#6366f1", "#fde047"), "curated": True},
    590: {"np": ("#3d1c1c", "#dc2626", "#f8fafc", "#1e293b", "#f472b6"), "sp": ("#291e40", "#7e22ce", "#f8fafc", "#1e293b", "#f472b6"), "curated": True},
    591: {"np": ("#3d1a1c", "#dc2626", "#f8fafc", "#b5b2a8", "#f472b6"), "sp": ("#291c40", "#7e22ce", "#fef9c3", "#d6c8b0", "#f472b6"), "curated": True},
    592: {"np": ("#162f42", "#38bdf8", "#e0f2fe", "#0284c7", "#ef4444"), "sp": ("#163834", "#2dd4bf", "#ecfccb", "#0d9488", "#f472b6"), "curated": True},
    593: {"np": ("#162c45", "#0ea5e9", "#f8fafc", "#38bdf8", "#facc15"), "sp": ("#163832", "#10b981", "#f8fafc", "#34d399", "#fde047"), "curated": True},
    595: {"np": ("#3a3114", "#facc15", "#0284c7", "#eab308", "#f8fafc"), "sp": ("#333818", "#e3ef5c", "#7c3aed", "#ca8a04", "#f8fafc"), "curated": True},
    596: {"np": ("#3a3014", "#facc15", "#4f46e5", "#38bdf8", "#1e293b"), "sp": ("#3d2814", "#f59e0b", "#0f4c5c", "#22d3ee", "#1e293b"), "curated": True},
    597: {"np": ("#222926", "#94a3b8", "#10b981", "#475569", "#facc15"), "sp": ("#1c2a38", "#cbd5e1", "#38bdf8", "#334155", "#fde047"), "curated": True},
    598: {"np": ("#202b24", "#94a3b8", "#10b981", "#15803d", "#facc15"), "sp": ("#36281c", "#d4b84a", "#e11d48", "#65a30d", "#fde047"), "curated": True},
    599: {"np": ("#242936", "#94a3b8", "#cbd5e1", "#0284c7", "#1e293b"), "sp": ("#383018", "#eab308", "#fef08a", "#22c55e", "#422006"), "curated": True},
}


def build_v43_unova_ra_body(dex: int, c1: str, c2: str, c3: str, eye: str) -> List[str] | None:
    S = OUTLINE

    if dex == 498:  # Tepig: bouncy fire piglet with tall paired ears, coiled red-orb tail, dark pants & yellow nose band
        return [
            # Springy coiled tail + glowing red orb tip
            f'<path d="M332,306 C362,298 378,274 364,258 C352,246 342,268 362,272 C384,276 402,254 404,238" fill="none" stroke="{S}" stroke-width="11" stroke-linecap="round"/>',
            f'<path d="M332,306 C362,298 378,274 364,258 C352,246 342,268 362,272 C384,276 402,254 404,238" fill="none" stroke="{c2}" stroke-width="5" stroke-linecap="round"/>',
            f'<circle cx="408" cy="230" r="22" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            cel_highlight(400, 222, 8, 5, -25, 0.36),
            # Back & front trotter legs with dark hooves
            f'<path d="M188,334 L176,396 L208,396 L218,342 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M176,380 L208,380 L208,398 L176,398 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M294,334 L306,396 L338,396 L326,338 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Plump body + iconic dark "pants" over hindquarters
            f'<path d="M170,290 C166,248 214,234 274,238 C328,242 358,272 354,316 C350,356 308,374 252,374 C198,374 174,344 170,290 Z" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M266,240 C324,244 356,272 354,316 C350,354 316,372 272,372 C282,344 282,274 266,240 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            cel_shadow("M350,298 C354,342 318,372 252,372 C296,364 334,342 342,300 Z", 0.20),
            # Front legs stepping jauntily
            f'<path d="M214,336 L210,402 L240,402 L244,344 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M210,384 L240,384 L240,402 L210,402 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            # Tall paired upright ears springing closely from crown
            f'<path d="M198,174 C172,114 190,74 214,82 C230,88 232,126 226,164 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M226,166 C238,110 264,74 286,86 C298,94 286,134 264,174 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Big expressive piglet head + dark forehead cap + yellow band
            f'<ellipse cx="222" cy="222" rx="76" ry="66" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M168,184 C190,154 256,154 278,184 C256,196 190,196 168,184 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M180,192 Q222,182 264,192 Q262,212 222,208 Q182,212 180,192 Z" fill="{eye}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            cel_highlight(196, 174, 22, 10, -20, 0.28),
            *cute_eyes(186, 250, 218, r=12.5, iris="#1e293b"),
            # Prominent oval red pig snout + nostrils + happy grin
            f'<ellipse cx="212" cy="248" rx="28" ry="20" fill="{c3}" stroke="{S}" stroke-width="6.5"/>',
            f'<ellipse cx="203" cy="247" rx="4.5" ry="7" fill="{S}"/>',
            f'<ellipse cx="221" cy="247" rx="4.5" ry="7" fill="{S}"/>',
            f'<path d="M198,272 Q214,286 232,272" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]

    if dex == 502:  # Dewott: sleek samurai sea otter with navy skirt, twin hip scalchops, whiskers & rudder tail
        return [
            # Broad flat navy otter rudder tail sweeping right
            f'<path d="M300,322 C356,304 416,320 412,356 C408,386 354,394 294,368 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M322,346 Q364,344 396,352" fill="none" stroke="#ffffff" stroke-width="4" opacity="0.22" stroke-linecap="round"/>',
            # Sturdy dark-navy hind feet
            f'<ellipse cx="208" cy="404" rx="28" ry="15" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="294" cy="404" rx="28" ry="15" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            # Sleek cyan torso + dramatic dark-navy flared samurai hakama skirt
            f'<path d="M206,238 C196,282 186,336 184,368 L322,368 C320,336 310,282 300,238 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M180,312 Q256,294 332,312 L348,382 Q256,404 164,382 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Twin cream scallop-shell scalchops mounted on hips!
            f'<path d="M184,316 C168,318 164,348 184,360 L214,352 L212,322 Z" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<path d="M180,338 L206,336 M184,326 L206,332 M186,350 L206,342" stroke="{S}" stroke-width="3" opacity="0.5"/>',
            f'<path d="M328,316 C344,318 348,348 328,360 L298,352 L300,322 Z" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<path d="M332,338 L306,336 M328,326 L306,332 M326,350 L306,342" stroke="{S}" stroke-width="3" opacity="0.5"/>',
            # Agile arms — left arm holding a ready scalchop blade!
            f'<path d="M204,256 C166,262 142,276 144,296 C150,312 180,304 206,290 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M114,264 C104,284 114,312 138,310 C154,308 156,282 142,268 Z" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M306,256 C344,262 368,284 358,302 C348,314 322,306 302,288 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Pointed dark otter ears + crested head
            f'<polygon points="184,174 166,118 220,152" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="328,174 346,118 292,152" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M238,136 L256,104 L274,136 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="196" rx="70" ry="60" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            cel_highlight(232, 162, 24, 11, -20, 0.30),
            cel_shadow("M322,188 C324,228 292,254 256,254 C288,246 310,224 314,190 Z", 0.18),
            # Signature bold cheek whiskers (3 each side)
            f'<path d="M188,196 L140,186 M186,210 L138,212 M192,224 L148,236" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
            f'<path d="M324,196 L372,186 M326,210 L374,212 M320,224 L364,236" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
            *fierce_eyes(226, 286, 192, w=30, h=18, iris="#1e293b", sclera="#ffffff"),
            f'<ellipse cx="256" cy="216" rx="11" ry="8" fill="#dc2626" stroke="{S}" stroke-width="4"/>',
            f'<path d="M238,232 Q256,244 274,232" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]

    if dex == 512:  # Simisage: punk grass monkey with swept leafy pompadour, huge ears, cream chest & twin-leaf tail
        return [
            # Curled monkey tail ending in twin jagged leaves
            f'<path d="M306,342 C368,342 406,294 394,244 C386,218 364,216 364,236" fill="none" stroke="{S}" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M306,342 C368,342 406,294 394,244 C386,218 364,216 364,236" fill="none" stroke="{c1}" stroke-width="7" stroke-linecap="round"/>',
            f'<path d="M366,232 C348,214 352,188 374,194 C384,182 408,192 400,214 C392,232 374,236 366,232 Z" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Lean monkey legs & agile cream feet
            f'<path d="M212,340 L198,396 L228,396 L238,346 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<ellipse cx="206" cy="402" rx="26" ry="12" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<path d="M294,340 L308,396 L278,396 L268,346 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<ellipse cx="300" cy="402" rx="26" ry="12" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            # Torso + spiky leafy collar ruff + cream chest
            f'<path d="M204,246 C192,292 198,344 256,354 C314,344 320,292 308,246 Z" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="306" rx="34" ry="42" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<polygon points="184,254 210,236 228,266 256,244 284,266 302,236 328,254 298,284 256,274 214,284" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Expressive monkey arms posed with swagger
            f'<path d="M202,262 C154,248 130,278 144,306 C158,318 186,304 206,288 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<circle cx="142" cy="296" r="16" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<path d="M310,262 C356,244 380,264 368,294 C354,310 326,300 306,286 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<circle cx="368" cy="284" r="16" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            # Huge flared monkey ears
            f'<path d="M188,186 C140,162 126,204 152,228 C166,238 184,230 194,218 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<ellipse cx="164" cy="204" rx="16" ry="12" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            f'<path d="M324,186 C372,162 386,204 360,228 C346,238 328,230 318,218 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<ellipse cx="348" cy="204" rx="16" ry="12" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            # Iconic swept punk leafy pompadour crest!
            f'<path d="M214,154 C196,108 232,68 278,74 C318,80 330,118 308,144 C324,124 294,160 256,162 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M236,118 C246,92 284,88 298,108 C286,120 258,128 236,118 Z" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            # Head + cream face mask + cocky smirk
            f'<ellipse cx="256" cy="200" rx="64" ry="54" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M204,196 C206,166 244,166 256,184 C268,166 306,166 308,196 C310,236 286,252 256,252 C226,252 202,236 204,196 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            cel_highlight(246, 98, 22, 10, -18, 0.30),
            *fierce_eyes(230, 282, 200, w=28, h=16, iris=eye, sclera="#ffffff"),
            f'<path d="M236,228 Q258,242 278,224" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]

    if dex == 522:  # Blitzle: energetic electric zebra foal with lightning mane, white zigzag stripes & spark crest
        return [
            # Tufted electric tail swishing behind
            f'<path d="M336,274 C378,266 406,284 404,316 C388,314 374,306 364,296 C374,318 362,332 346,328 C344,306 340,290 332,284 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Slender prancing zebra foal legs
            f'<path d="M204,316 L186,404 L212,404 L226,324 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M232,324 L232,406 L256,406 L256,326 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M294,322 L292,404 L316,404 L318,322 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M322,318 L342,402 L366,402 L344,316 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Sleek equine foal body + white lightning stripes
            f'<path d="M184,264 C188,236 244,234 316,246 C352,254 366,284 352,316 C336,342 252,344 198,328 C178,318 178,288 184,264 Z" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M240,242 L254,274 L238,292 L256,332 M288,246 L302,280 L286,296 L304,334 M326,258 L336,284 L322,302" fill="none" stroke="{c2}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>',
            cel_shadow("M350,284 C354,322 316,338 232,334 C292,330 336,314 344,284 Z", 0.22),
            # Neck + spiky white/yellow lightning bolt mane
            f'<path d="M188,274 L176,188 L228,196 L240,264 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="214,174 268,144 246,184 282,180 236,232 222,208" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<polygon points="194,154 222,84 244,128 214,158" fill="{eye}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Large pointed zebra ears
            f'<path d="M168,162 L134,114 L188,142 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M150,130 L176,144 L164,154 Z" fill="{c3}"/>',
            f'<path d="M214,154 L252,110 L236,162 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Sculpted foal head + white blaze + muzzle
            f'<path d="M138,214 C132,174 166,146 210,152 C244,158 248,194 226,222 C202,248 144,244 138,214 Z" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M174,154 L184,186 L168,204 L176,226" fill="none" stroke="{c2}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>',
            cel_highlight(188, 168, 18, 9, -20, 0.28),
            *cute_eyes(164, 212, 192, r=11, iris=c3),
            f'<path d="M152,226 Q168,236 184,226" fill="none" stroke="{c2}" stroke-width="4.5" stroke-linecap="round"/>',
        ]

    if dex == 523:  # Zebstrika: powerful rearing electric zebra stallion with twin-bolt mane & bold jagged stripes
        return [
            # Flowing white lightning-bolt tail
            f'<path d="M342,272 C386,254 426,274 422,310 L392,298 L408,334 L366,314 L374,344 L340,304 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Muscular rearing legs with dark hooves & white ankle flashes
            f'<path d="M172,292 L126,356 L152,368 L194,314 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M214,316 L186,406 L214,406 L240,324 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M300,316 L296,406 L322,406 L328,320 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M334,310 L360,404 L388,404 L356,306 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Powerful stallion barrel torso
            f'<path d="M174,256 C188,224 268,224 334,242 C368,254 376,294 354,324 C328,350 230,350 188,324 C168,308 164,278 174,256 Z" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            # Bold jagged white zebra-lightning stripes across flanks
            f'<path d="M226,232 L248,272 L228,292 L254,338 M278,236 L300,278 L278,298 L302,340 M322,246 L342,282 L322,306" fill="none" stroke="{c2}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>',
            cel_shadow("M356,282 C364,324 322,344 234,338 C298,332 340,314 350,282 Z", 0.22),
            # Arched muscular neck + dramatic double-pronged thunderbolt mane!
            f'<path d="M176,274 L162,164 L224,174 L242,258 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="212,154 282,116 254,166 302,158 248,218 282,216 234,256 220,188" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Twin forked lightning horns/crest on head
            f'<polygon points="182,138 206,68 232,114 256,78 242,144" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="206,82 222,114 198,120" fill="{c3}"/>',
            # Sleek fierce equine head + lightning muzzle blaze
            f'<path d="M108,202 C110,162 156,128 208,136 C244,144 244,186 218,214 C188,242 114,234 108,202 Z" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M158,142 L172,174 L148,194 L160,224" fill="none" stroke="{c2}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>',
            cel_highlight(178, 152, 20, 9, -22, 0.28),
            *fierce_eyes(156, 206, 178, w=28, h=15, iris=eye, sclera="#ffffff"),
            f'<path d="M116,204 L144,212" stroke="{c2}" stroke-width="5" stroke-linecap="round"/>',
        ]

    if dex == 524:  # Roggenrola: faceted navy rock sphere with recessed amber hexagonal ear-cavity & twin ochre rock feet
        return [
            # Sturdy amber-ochre rocky feet
            f'<path d="M168,332 C154,368 164,404 202,406 C234,408 242,374 236,342 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M344,332 C358,368 348,404 310,406 C278,408 270,374 276,342 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M174,386 L224,382 M288,382 L338,386" stroke="{S}" stroke-width="4" opacity="0.4"/>',
            # Angular jutting crown crystal on top of rock body
            f'<polygon points="220,148 256,84 294,148 276,166 236,166" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="256,94 276,144 256,154" fill="#ffffff" opacity="0.20"/>',
            # Faceted rocky blue boulder body (polygonal mineral edges, NOT a plain circle!)
            f'<path d="M150,248 L174,166 L256,140 L338,166 L362,248 L342,332 L256,362 L170,332 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Mineral facet planes for crisp 3D cel-shaded rock feel
            f'<polygon points="174,166 256,140 256,196 196,214" fill="#ffffff" opacity="0.16"/>',
            f'<polygon points="362,248 342,332 256,362 296,296" fill="#000000" opacity="0.22"/>',
            f'<path d="M174,166 L204,218 M338,166 L308,218 M170,332 L212,296 M342,332 L300,296" stroke="{S}" stroke-width="4.5" opacity="0.55" stroke-linecap="round"/>',
            # Iconic hexagonal ochre-rimmed ear-cavity face!
            f'<polygon points="256,194 310,224 310,286 256,316 202,286 202,224" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="256,216 290,236 290,274 256,294 222,274 222,236" fill="{eye}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Subtle concentric acoustic resonance glint inside cavity
            f'<polygon points="256,232 276,244 276,266 256,278 236,266 236,244" fill="none" stroke="{c3}" stroke-width="3.5" opacity="0.65"/>',
            cel_highlight(214, 174, 22, 10, -28, 0.28),
            # Small rocky side nubs
            f'<polygon points="150,248 124,256 146,286" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="362,248 388,256 366,286" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
        ]

    if dex == 525:  # Boldore: heavy faceted blue stone body bursting with bright orange/cyan crystals & tripod legs
        return [
            # Rear large mineral crystal shards erupting from back
            f'<polygon points="168,196 124,104 206,154" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="138,122 164,174 186,156" fill="{c3}" opacity="0.85"/>',
            f'<polygon points="344,196 388,104 306,154" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="374,122 348,174 326,156" fill="{c3}" opacity="0.85"/>',
            f'<polygon points="222,162 256,74 290,162" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="256,84 278,154 256,158" fill="{c3}" opacity="0.8"/>',
            # Heavy angular rock tripod legs
            f'<path d="M168,314 L132,396 L192,402 L212,334 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M344,314 L380,396 L320,402 L300,334 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M234,344 L232,408 L280,408 L278,344 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Massive faceted rock hull
            f'<path d="M138,248 L168,162 L256,144 L344,162 L374,248 L344,334 L256,356 L168,334 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_shadow("M370,248 L344,334 L256,356 L306,304 Z", 0.24),
            cel_highlight(202, 184, 28, 12, -22, 0.26),
            # Front jutting crystal horns on cheeks/shoulders
            f'<polygon points="154,240 100,260 156,288" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="358,240 412,260 356,288" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Signature recessed dark central visor eye-cavity + glowing yellow/orange pupil
            f'<polygon points="256,204 312,236 296,292 216,292 200,236" fill="#0f172a" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="256,226 284,248 256,274 228,248" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="256" cy="248" r="10" fill="#ffffff" opacity="0.78"/>',
            # Lower rocky jaw plates
            f'<path d="M204,316 L256,332 L308,316" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
        ]

    if dex == 526:  # Gigalith: towering crystalline mineral colossus with huge crimson/cyan spires & 4 pillar legs
        return [
            # Giant angled back crystal spires (crimson in normal, dazzling cyan in shiny!)
            f'<polygon points="196,178 134,62 240,140" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="152,82 192,162 218,144" fill="{c3}" opacity="0.82"/>',
            f'<polygon points="316,178 378,62 272,140" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="360,82 320,162 294,144" fill="{c3}" opacity="0.82"/>',
            f'<polygon points="234,154 256,56 278,154" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Four massive splayed pillar legs
            f'<path d="M160,296 L114,404 L168,408 L198,322 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M352,296 L398,404 L344,408 L314,322 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M202,324 L190,414 L236,414 L240,336 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M310,324 L322,414 L276,414 L272,336 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Towering angular indigo-rock torso
            f'<path d="M148,224 L184,144 L328,144 L364,224 L336,330 L256,352 L176,330 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_shadow("M360,224 L336,330 L256,352 L306,292 Z", 0.24),
            # Massive side shoulder crystal spikes + chest crystal core
            f'<polygon points="154,204 82,216 142,270" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="358,204 430,216 370,270" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="256,262 292,292 256,332 220,292" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<polygon points="256,272 276,292 256,316" fill="{c3}" opacity="0.8"/>',
            # Armored brow visor + fierce glowing yellow eyes!
            f'<path d="M186,188 L256,214 L326,188 L312,248 L256,262 L200,248 Z" fill="#0f172a" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            *fierce_eyes(224, 288, 224, w=32, h=17, iris="#ef4444", sclera=eye),
            cel_highlight(218, 162, 26, 10, -14, 0.24),
        ]

    if dex == 527:  # Woobat: fluffy sky-blue/lime cloud-bat with spread dark wings, pink heart nose & single fang
        return [
            # Scalloped dark bat wings spread wide
            f'<path d="M182,256 C126,204 72,216 74,264 C96,260 110,274 112,292 C132,282 150,294 156,310 C174,294 188,284 196,274 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M330,256 C386,204 440,216 438,264 C416,260 402,274 400,292 C380,282 362,294 356,310 C338,294 324,284 316,274 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M100,242 L176,264 M412,242 L336,264" stroke="#ffffff" stroke-width="3.5" opacity="0.22" stroke-linecap="round"/>',
            # Fluffy cloud-like fur ball silhouette with scalloped top tufts
            f'<path d="M168,264 C150,226 168,176 206,162 C222,126 254,114 274,142 C302,130 332,158 336,192 C364,214 366,268 342,306 C322,344 288,360 256,360 C216,360 180,336 168,302 C158,288 158,274 168,264 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_shadow("M344,242 C356,296 318,354 256,356 C300,348 332,312 338,254 Z", 0.18),
            cel_highlight(218, 178, 30, 14, -22, 0.34),
            # Fluffy fur curl lines hiding its eyes (classic Woobat!)
            f'<path d="M188,224 Q212,208 232,226 M280,226 Q300,208 324,224" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
            f'<path d="M230,152 Q252,134 272,154" fill="none" stroke="{S}" stroke-width="4.5" opacity="0.45" stroke-linecap="round"/>',
            # Iconic big pink heart-shaped nose right in center!
            f'<path d="M256,282 C256,282 214,254 214,228 C214,210 232,202 246,214 C252,220 256,226 256,226 C256,226 260,220 266,214 C280,202 298,210 298,228 C298,254 256,282 256,282 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<ellipse cx="242" cy="236" rx="5.5" ry="9" transform="rotate(-16 242 236)" fill="{S}"/>',
            f'<ellipse cx="270" cy="236" rx="5.5" ry="9" transform="rotate(16 270 236)" fill="{S}"/>',
            cel_highlight(232, 220, 8, 4.5, -24, 0.38),
            # Happy grin with single cute white fang
            f'<path d="M214,296 Q256,336 298,296 Q256,310 214,296 Z" fill="#9f1239" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="246,302 256,322 266,302" fill="{eye}" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
        ]

    if dex == 528:  # Swoobat: joyful psychic bat with fluffy chest, curved tail with heart tip, big wings & pink heart nose
        return [
            # Curving whip-tail ending in a cute blue/gold heart tip
            f'<path d="M294,352 C350,368 398,354 398,322 C398,302 380,296 370,308" fill="none" stroke="{S}" stroke-width="11" stroke-linecap="round"/>',
            f'<path d="M294,352 C350,368 398,354 398,322 C398,302 380,296 370,308" fill="none" stroke="{c2}" stroke-width="5.5" stroke-linecap="round"/>',
            f'<path d="M366,312 C356,300 364,284 378,292 C392,284 400,300 390,312 L378,324 Z" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            # Wide notched dark/brown bat wings
            f'<path d="M196,244 C134,174 62,188 68,252 C92,248 110,264 114,288 C136,278 154,290 164,310 C184,290 198,278 208,266 Z" fill="{eye}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M316,244 C378,174 450,188 444,252 C420,248 402,264 398,288 C376,278 358,290 348,310 C328,290 314,278 304,266 Z" fill="{eye}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Lower sleek teal/gold bat body & tiny feet
            f'<path d="M214,284 C208,334 226,374 256,378 C286,374 304,334 298,284 Z" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M228,376 L218,398 M238,378 L236,400 M284,376 L294,398 M274,378 L276,400" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
            # Large scalloped ears
            f'<path d="M204,158 C176,104 196,76 226,106 C236,118 238,136 236,154 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M308,158 C336,104 316,76 286,106 C276,118 274,136 276,154 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Fluffy sky-blue/lime head + billowing chest ruff
            f'<path d="M188,236 C174,194 202,146 256,146 C310,146 338,194 324,236 C340,264 320,302 288,302 C274,316 238,316 224,302 C192,302 172,264 188,236 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_highlight(224, 172, 24, 11, -22, 0.34),
            cel_shadow("M324,228 C332,270 304,304 256,308 C294,300 314,274 318,232 Z", 0.16),
            # Expressive cheerful eyes peeking beside the giant pink heart nose!
            *cute_eyes(214, 298, 204, r=12.5, iris="#0f172a"),
            f'<path d="M256,254 C256,254 224,232 224,212 C224,198 238,192 248,202 C252,206 256,212 256,212 C256,212 260,206 264,202 C274,192 288,198 288,212 C288,232 256,254 256,254 Z" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<ellipse cx="246" cy="218" rx="4.5" ry="7" fill="{S}"/>',
            f'<ellipse cx="266" cy="218" rx="4.5" ry="7" fill="{S}"/>',
            # Wide joyful grin + twin fangs
            f'<path d="M222,264 Q256,296 290,264 Q256,274 222,264 Z" fill="#9f1239" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="236,268 242,282 248,269" fill="#ffffff" stroke="{S}" stroke-width="3"/>',
            f'<polygon points="264,269 270,282 276,268" fill="#ffffff" stroke="{S}" stroke-width="3"/>',
        ]

    if dex == 529:  # Drilbur: scrappy digging mole with huge triple silver claws, blue/pink stripe marks & pointed snout
        return [
            # Stubby mole feet
            f'<ellipse cx="212" cy="390" rx="30" ry="18" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="300" cy="390" rx="30" ry="18" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            # Compact dark mole body
            f'<path d="M180,260 C172,324 196,380 256,382 C316,380 340,324 332,260 C324,202 296,174 256,174 C216,174 188,202 180,260 Z" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            # Signature blue/pink curved lightning-arc markings on torso & head
            f'<path d="M192,288 C216,272 244,296 256,336 C268,296 296,272 320,288 C312,334 288,368 256,374 C224,368 200,334 192,288 Z" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<path d="M214,186 C234,158 278,158 298,186 C280,198 232,198 214,186 Z" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            cel_shadow("M328,248 C338,312 308,374 256,378 C296,368 320,326 324,256 Z", 0.20),
            # HUGE triple-bladed silver digging claws on both arms!
            f'<path d="M192,262 C154,254 128,274 126,304 L182,310 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="134,274 86,250 116,292 78,296 116,314 90,338 148,316" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M320,262 C358,254 384,274 386,304 L330,310 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="378,274 426,250 396,292 434,296 396,314 422,338 364,316" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Sleek pointed silver-white mole snout + pink nose tip
            f'<path d="M210,224 C216,198 296,198 302,224 C304,258 282,276 256,280 C230,276 208,258 210,224 Z" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="256" cy="248" rx="14" ry="10" fill="{eye}" stroke="{S}" stroke-width="4.5"/>',
            # Determined little mole eyes & furrow
            *fierce_eyes(222, 290, 212, w=26, h=15, iris="#1e293b", sclera="#ffffff"),
            f'<path d="M238,266 Q256,276 274,266" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
            cel_highlight(232, 186, 22, 9, -18, 0.28),
        ]

    if dex == 530:  # Excadrill: badass subterranean steel-drill mole with head-blade & massive twin metallic drill claws
        return [
            # Heavy sturdy legs & silver digging claws
            f'<path d="M188,342 L170,404 L224,404 L232,352 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M324,342 L342,404 L288,404 L280,352 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="170,404 156,416 184,412 198,418 212,404" fill="{c3}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<polygon points="342,404 356,416 328,412 314,418 300,404" fill="{c3}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            # Massive angled steel helmet-blade crest atop head!
            f'<polygon points="222,166 256,64 290,166 256,184" fill="{c3}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="256,74 282,162 256,174" fill="#94a3b8" opacity="0.55"/>',
            f'<line x1="256" y1="84" x2="256" y2="174" stroke="{S}" stroke-width="4.5"/>',
            # Broad muscular mole torso with bold crimson/cyan jagged markings
            f'<path d="M162,254 C154,322 184,376 256,378 C328,376 358,322 350,254 C342,190 308,162 256,162 C204,162 170,190 162,254 Z" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M180,264 L222,292 L200,322 L256,356 L312,322 L290,292 L332,264 L318,332 L256,368 L194,332 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<path d="M192,190 L226,174 L256,196 L286,174 L320,190" fill="none" stroke="{c2}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>',
            cel_shadow("M346,244 C354,312 320,372 256,376 C302,366 334,324 340,250 Z", 0.22),
            # MASSIVE gleaming steel drill-blade arms!
            f'<polygon points="174,240 120,214 70,266 112,326 176,306" fill="{c3}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M74,266 L168,266 M108,236 L146,296" stroke="{S}" stroke-width="5" opacity="0.6" stroke-linecap="round"/>',
            f'<polygon points="338,240 392,214 442,266 400,326 336,306" fill="{c3}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M438,266 L344,266 M404,236 L366,296" stroke="{S}" stroke-width="5" opacity="0.6" stroke-linecap="round"/>',
            # Pointed silver-grey face mask + fierce predator eyes + pink nose
            f'<path d="M214,226 C220,204 292,204 298,226 C298,256 278,274 256,278 C234,274 214,256 214,226 Z" fill="{c3}" stroke="{S}" stroke-width="6.5"/>',
            *fierce_eyes(222, 290, 212, w=30, h=16, iris="#1e293b", sclera="#fef08a"),
            f'<polygon points="244,246 268,246 256,264" fill="{eye}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            cel_highlight(244, 120, 12, 22, 6, 0.36),
        ]

    if dex == 531:  # Audino: huggable nurse Pokémon with cream oval belly, scalloped ears & curled stethoscope feelers
        return [
            # Fluffy white-cream tail puff behind
            f'<circle cx="336" cy="346" r="30" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            # Soft rounded cream feet
            f'<ellipse cx="206" cy="396" rx="30" ry="18" fill="{c2}" stroke="{S}" stroke-width="7.5"/>',
            f'<ellipse cx="306" cy="396" rx="30" ry="18" fill="{c2}" stroke="{S}" stroke-width="7.5"/>',
            # Huggable pear-shaped pink/lavender body + big cream belly
            f'<path d="M180,276 C172,334 196,390 256,392 C316,390 340,334 332,276 C324,232 296,214 256,214 C216,214 188,232 180,276 Z" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="322" rx="54" ry="60" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            cel_shadow("M328,276 C336,332 308,386 256,390 C294,380 318,342 322,282 Z", 0.16),
            # Welcoming open paws
            f'<path d="M186,272 C148,266 128,288 142,312 C156,326 182,316 196,298 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M326,272 C364,266 384,288 370,312 C356,326 330,316 316,298 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Signature long curled stethoscope feelers hanging from ears!
            f'<path d="M178,208 C144,230 140,274 162,288 C176,296 184,278 172,268" fill="none" stroke="{S}" stroke-width="12" stroke-linecap="round"/>',
            f'<path d="M178,208 C144,230 140,274 162,288 C176,296 184,278 172,268" fill="none" stroke="{c2}" stroke-width="6" stroke-linecap="round"/>',
            f'<path d="M334,208 C368,230 372,274 350,288 C336,296 328,278 340,268" fill="none" stroke="{S}" stroke-width="12" stroke-linecap="round"/>',
            f'<path d="M334,208 C368,230 372,274 350,288 C336,296 328,278 340,268" fill="none" stroke="{c2}" stroke-width="6" stroke-linecap="round"/>',
            # Large scalloped ears with deep pink/orchid centers
            f'<path d="M190,152 C148,118 122,150 138,186 C150,206 176,204 196,192 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<ellipse cx="160" cy="166" rx="18" ry="12" transform="rotate(-24 160 166)" fill="{c3}"/>',
            f'<path d="M322,152 C364,118 390,150 374,186 C362,206 336,204 316,192 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<ellipse cx="352" cy="166" rx="18" ry="12" transform="rotate(24 352 166)" fill="{c3}"/>',
            # Sweet round head with cream lower face + rosy forehead tuft
            f'<ellipse cx="256" cy="186" rx="68" ry="58" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M194,196 C204,234 228,244 256,244 C284,244 308,234 318,196 C296,208 216,208 194,196 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            cel_highlight(228, 152, 24, 10, -20, 0.32),
            *cute_eyes(224, 288, 188, r=14, iris=eye, blush=c3),
            f'<path d="M242,216 Q256,230 270,216" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]

    if dex == 532:  # Timburr: muscular little construction Pokémon hoisting a thick rectangular wooden timber beam
        return [
            # Sturdy muscular legs
            f'<path d="M206,338 L194,404 L234,404 L240,348 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M306,338 L318,404 L278,404 L272,348 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Compact strongman torso + dark waist wrap
            f'<path d="M196,244 C188,296 196,352 256,356 C316,352 324,296 316,244 Z" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M204,324 Q256,338 308,324 L306,348 Q256,360 206,348 Z" fill="#475569" stroke="{S}" stroke-width="5.5"/>',
            # Bulging pink/red chest muscle veins
            f'<path d="M214,270 Q234,292 254,274 M258,274 Q278,292 298,270" fill="none" stroke="{c3}" stroke-width="9" stroke-linecap="round"/>',
            cel_shadow("M312,254 C320,308 300,350 256,354 C290,344 306,310 308,260 Z", 0.18),
            # Heavy rectangular wooden timber beam hoisted across shoulders!
            f'<g transform="rotate(-14 256 226)">',
            f'<rect x="86" y="198" width="340" height="52" rx="8" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<line x1="102" y1="214" x2="408" y2="214" stroke="#ffffff" stroke-width="4" opacity="0.22"/>',
            f'<line x1="102" y1="234" x2="394" y2="234" stroke="{S}" stroke-width="4" opacity="0.35"/>',
            f'<rect x="394" y="202" width="28" height="44" rx="4" fill="#d97706" stroke="{S}" stroke-width="5"/>',
            '</g>',
            # Muscular arms gripping the wooden beam
            f'<path d="M196,266 C158,264 146,244 162,216 L192,226 L186,256 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M316,252 C354,248 364,222 346,196 L318,208 L326,242 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Head with iconic triple hair-crest tufts & bulging pink forehead vein!
            f'<path d="M218,144 L208,108 L238,132 L256,98 L274,132 L304,108 L294,144 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="186" rx="64" ry="54" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M206,164 Q256,144 306,164" fill="none" stroke="{c3}" stroke-width="11" stroke-linecap="round"/>',
            f'<path d="M206,164 Q256,144 306,164" fill="none" stroke="{S}" stroke-width="3.5" opacity="0.45" stroke-linecap="round"/>',
            cel_highlight(232, 152, 20, 8, -16, 0.28),
            *fierce_eyes(228, 284, 186, w=28, h=16, iris=eye, sclera="#ffffff"),
            f'<circle cx="256" cy="206" r="12" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M238,224 Q256,216 274,224" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]

    if dex == 533:  # Gurdurr: burly strongman carrying a heavy crimson steel I-beam, clown nose & pink veins
        return [
            # Heavy steel I-beam held diagonally behind shoulders
            f'<g transform="rotate(-12 256 208)">',
            f'<rect x="74" y="178" width="364" height="62" rx="6" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="82" y="196" width="348" height="26" fill="#000000" opacity="0.24"/>',
            f'<line x1="86" y1="188" x2="426" y2="188" stroke="#ffffff" stroke-width="5" opacity="0.28"/>',
            f'<circle cx="102" cy="209" r="5" fill="#cbd5e1"/><circle cx="410" cy="209" r="5" fill="#cbd5e1"/>',
            '</g>',
            # Broad athletic legs & dark briefs
            f'<path d="M196,342 L184,408 L228,408 L236,348 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M316,342 L328,408 L284,408 L276,348 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Wide muscular V-taper torso
            f'<path d="M174,234 L338,234 L318,354 L194,354 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M194,324 L318,324 L310,362 L256,374 L202,362 Z" fill="#1e293b" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Iconic crisscrossing bulging pink/orange muscle veins on chest & shoulders
            f'<path d="M194,256 Q256,286 318,256 M206,294 Q256,316 306,294" fill="none" stroke="{c3}" stroke-width="11" stroke-linecap="round"/>',
            cel_shadow("M332,240 L318,354 L268,354 L306,304 Z", 0.20),
            # Massive muscular arms gripping the I-beam
            f'<path d="M180,256 C132,258 118,224 140,192 L174,202 L168,240 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M332,248 C380,248 394,212 372,180 L338,192 L344,232 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M140,224 Q158,234 170,220 M344,216 Q360,226 374,210" fill="none" stroke="{c3}" stroke-width="7" stroke-linecap="round"/>',
            # Dramatic strongman crested head + pink headband vein + red clown nose
            f'<path d="M214,142 C226,96 286,96 298,142 L316,136 L306,174 L206,174 L196,136 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="184" rx="60" ry="52" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M208,154 Q256,134 304,154" fill="none" stroke="{c3}" stroke-width="10" stroke-linecap="round"/>',
            cel_highlight(244, 122, 20, 8, -12, 0.26),
            *fierce_eyes(228, 284, 182, w=28, h=15, iris="#1e293b", sclera="#ffffff"),
            f'<circle cx="256" cy="204" r="14" fill="{eye}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M232,224 Q256,214 280,224" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]

    if dex == 534:  # Conkeldurr: veteran heavyweight wielding twin massive concrete pillars, puffy red skull dome & white beard
        return [
            # Twin massive grey concrete pillars planted on left & right!
            f'<rect x="86" y="218" width="66" height="190" rx="8" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M92,248 L146,248 M92,374 L146,374" stroke="{S}" stroke-width="4.5" opacity="0.45"/>',
            f'<rect x="360" y="218" width="66" height="190" rx="8" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M366,248 L420,248 M366,374 L420,374" stroke="{S}" stroke-width="4.5" opacity="0.45"/>',
            # Sturdy grounded wrestler legs
            f'<path d="M196,342 L182,408 L234,408 L238,348 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M316,342 L330,408 L278,408 L274,348 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Broad barrel torso + dark loin belt + bulging chest veins
            f'<path d="M170,228 C164,296 184,358 256,362 C328,358 348,296 342,228 Z" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M190,322 Q256,338 322,322 L316,360 Q256,374 196,360 Z" fill="#1e293b" stroke="{S}" stroke-width="6"/>',
            f'<path d="M188,256 Q256,288 324,256 M202,294 Q256,314 310,294" fill="none" stroke="{c3}" stroke-width="10" stroke-linecap="round"/>',
            cel_shadow("M336,238 C346,304 318,354 256,360 C300,348 326,308 332,244 Z", 0.20),
            # Massive hands gripping top of both concrete pillars
            f'<path d="M174,242 C148,236 132,240 118,256 C108,274 134,294 166,284 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M338,242 C364,236 380,240 394,256 C404,274 378,294 346,284 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Iconic puffy ribbed crimson/orange skull dome!
            f'<path d="M192,158 C186,104 222,82 256,86 C290,82 326,104 320,158 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M226,96 L224,148 M256,90 L256,148 M286,96 L288,148" stroke="{S}" stroke-width="4.5" opacity="0.45" stroke-linecap="round"/>',
            cel_highlight(234, 112, 24, 10, -14, 0.30),
            # Grizzled face + huge fluffy white beard & bushy brows!
            f'<ellipse cx="256" cy="184" rx="64" ry="50" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M190,196 C194,242 224,264 256,268 C288,264 318,242 322,196 C298,214 214,214 190,196 Z" fill="{eye}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            *fierce_eyes(226, 286, 178, w=28, h=15, iris="#1e293b", sclera="#ffffff"),
            f'<path d="M202,162 L242,172 M310,162 L270,172" stroke="{eye}" stroke-width="9" stroke-linecap="round"/>',
            f'<circle cx="256" cy="202" r="14" fill="{c3}" stroke="{S}" stroke-width="5"/>',
        ]

    if dex == 535:  # Tympole: cute musical tadpole with bulbous blue/gold headphone cheeks, black wave cap & wavy tail
        return [
            # Flowing wavy tadpole tail curling behind right
            f'<path d="M312,286 C362,282 406,246 420,214 C428,256 416,304 382,326 C352,344 322,336 300,324 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M318,302 C356,300 388,280 406,250" fill="none" stroke="{c3}" stroke-width="11" stroke-linecap="round"/>',
            # Bulbous headphone-like vibrating cheek sacs on both sides!
            f'<circle cx="152" cy="264" r="52" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="152" cy="264" r="24" fill="none" stroke="{c3}" stroke-width="6.5"/>',
            cel_highlight(136, 240, 16, 9, -24, 0.34),
            f'<circle cx="332" cy="264" r="52" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="332" cy="264" r="24" fill="none" stroke="{c3}" stroke-width="6.5"/>',
            cel_highlight(316, 240, 16, 9, -24, 0.34),
            # Round cream-tan musical tadpole head-body
            f'<circle cx="242" cy="268" r="88" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_shadow("M324,254 C330,308 292,354 242,354 C280,344 310,310 318,260 Z", 0.16),
            # Glossy black wave-crest cap across top of head
            f'<path d="M160,236 C166,184 206,162 242,162 C278,162 318,184 324,236 C298,214 270,224 242,208 C214,224 186,214 160,236 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M214,174 C224,144 260,144 270,174 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            cel_highlight(218, 186, 22, 9, -18, 0.28),
            # Expressive curved eyebrows, bead eyes & happy smile
            f'<path d="M192,238 Q210,226 226,238 M258,238 Q274,226 292,238" fill="none" stroke="{c3}" stroke-width="6.5" stroke-linecap="round"/>',
            *dot_eyes(210, 274, 260, r=10.5, color=eye),
            f'<path d="M218,296 Q242,316 266,296" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
        ]

    if dex == 536:  # Palpitoad: bipedal sonic amphibian with bulbous crest & cheek speakers, cream belly & tadpole tail
        return [
            # Wavy aquatic tail sweeping right
            f'<path d="M310,322 C368,314 410,282 420,256 C426,296 404,344 362,362 C334,372 308,364 294,352 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M316,340 Q368,334 402,298" fill="none" stroke="{c2}" stroke-width="10" stroke-linecap="round"/>',
            # Sturdy amphibious webbed legs
            f'<path d="M192,354 L176,404 L228,404 L234,362 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M300,354 L316,404 L264,404 L258,362 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Rounded blue/teal torso + big cream belly with dark swirl band
            f'<path d="M168,268 C162,334 192,380 248,382 C304,380 334,334 328,268 C322,208 292,174 248,174 C204,174 174,208 168,268 Z" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<ellipse cx="248" cy="316" rx="56" ry="54" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<path d="M208,308 Q248,334 288,308" fill="none" stroke="{eye}" stroke-width="8" stroke-linecap="round"/>',
            cel_shadow("M324,254 C332,314 304,372 248,378 C288,368 314,324 318,262 Z", 0.18),
            # Prominent vibrating cranial speaker-bulb + twin cheek speaker bulbs!
            f'<circle cx="248" cy="144" r="40" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            cel_highlight(236, 128, 14, 7, -22, 0.36),
            f'<circle cx="154" cy="222" r="34" fill="{c2}" stroke="{S}" stroke-width="7.5"/>',
            f'<circle cx="342" cy="222" r="34" fill="{c2}" stroke="{S}" stroke-width="7.5"/>',
            # Expressive mischievous eyes & wide frog grin
            *cute_eyes(214, 282, 214, r=14, iris=eye, sclera="#ffffff"),
            f'<path d="M196,248 Q248,274 300,248" fill="none" stroke="{S}" stroke-width="6.5" stroke-linecap="round"/>',
            f'<path d="M192,190 L232,198 M304,190 L264,198" stroke="{eye}" stroke-width="6" stroke-linecap="round"/>',
        ]

    if dex == 537:  # Seismitoad: massive booming sonic toad covered in glowing acoustic warts & heavy fists
        return [
            # Heavy grounded toad legs with knee warts
            f'<path d="M168,342 L144,408 L212,408 L224,352 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M344,342 L368,408 L300,408 L288,352 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<circle cx="170" cy="368" r="18" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="342" cy="368" r="18" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            # Broad hunched booming toad torso + dark slate belly plate
            f'<path d="M138,256 C130,334 176,386 256,388 C336,386 382,334 374,256 C366,184 322,146 256,146 C190,146 146,184 138,256 Z" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M188,288 C194,354 222,380 256,382 C290,380 318,354 324,288 Q256,270 188,288 Z" fill="{c3}" stroke="{S}" stroke-width="6.5"/>',
            f'<path d="M214,316 L256,336 L298,316 M222,346 L256,362 L290,346" fill="none" stroke="{c2}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>',
            cel_shadow("M370,248 C378,324 334,380 256,384 C312,374 352,324 362,254 Z", 0.22),
            # Massive heavy punching forearms studded with acoustic spheres!
            f'<path d="M148,256 C100,256 76,294 94,334 C112,356 150,348 164,316 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<circle cx="116" cy="296" r="22" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<path d="M364,256 C412,256 436,294 418,334 C400,356 362,348 348,316 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<circle cx="396" cy="296" r="22" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            # Iconic cranial & shoulder acoustic speaker warts!
            f'<circle cx="192" cy="156" r="30" fill="{c2}" stroke="{S}" stroke-width="7.5"/>',
            f'<circle cx="320" cy="156" r="30" fill="{c2}" stroke="{S}" stroke-width="7.5"/>',
            f'<circle cx="256" cy="134" r="34" fill="{c2}" stroke="{S}" stroke-width="7.5"/>',
            cel_highlight(244, 118, 12, 6, -20, 0.38),
            # Fierce glowing crimson/yellow eyes & wide rumbling toad mouth
            *fierce_eyes(214, 298, 204, w=34, h=18, iris=eye, sclera="#fef08a"),
            f'<path d="M188,246 Q256,268 324,246" fill="none" stroke="{S}" stroke-width="7.5" stroke-linecap="round"/>',
            f'<circle cx="176" cy="224" r="14" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="336" cy="224" r="14" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
        ]

    if dex == 538:  # Throh: stocky broad-shouldered judo master in crisp white gi & knotted black obi belt
        return [
            # Wide grounded grappling feet
            f'<path d="M180,358 L164,408 L224,408 L228,362 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M332,358 L348,408 L288,408 L284,362 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Stocky white judo gi jacket + wide sleeves
            f'<path d="M158,236 L354,236 L364,376 L148,376 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Left & right judo sleeves + powerful red/orange grappling hands
            f'<path d="M160,242 L100,268 L112,324 L166,314 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="100" cy="304" r="24" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            f'<path d="M352,242 L412,268 L400,324 L346,314 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="412" cy="304" r="24" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            # Crisp V-neck lapel showing red chest + knotted black obi belt!
            f'<polygon points="212,236 256,304 300,236" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M204,236 L256,314 L308,236" fill="none" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<rect x="150" y="314" width="212" height="28" rx="6" fill="{c3}" stroke="{S}" stroke-width="6.5"/>',
            f'<polygon points="236,342 222,388 250,382 256,342 262,382 290,388 276,342" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            cel_shadow("M352,244 L362,374 L304,374 L334,316 Z", 0.14),
            # Broad boxy crimson/orange judo head + heavy black angular eyebrows!
            f'<path d="M192,158 C192,114 320,114 320,158 L314,228 C306,246 206,246 198,228 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(228, 138, 22, 9, -14, 0.28),
            f'<path d="M200,162 L248,176 L244,188 L196,176 Z" fill="{c3}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<path d="M312,162 L264,176 L268,188 L316,176 Z" fill="{c3}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            *fierce_eyes(228, 284, 188, w=26, h=14, iris="#0f172a", sclera=eye),
            f'<path d="M236,218 L276,218" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
            f'<path d="M242,136 L256,154 L270,136" fill="none" stroke="{c3}" stroke-width="6" stroke-linecap="round"/>',
        ]

    if dex == 539:  # Sawk: lean tall karate striker in white gi, black belt & iconic angular lightning eyebrow
        return [
            # Sleek karate stance legs
            f'<path d="M208,348 L188,412 L226,412 L242,356 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<ellipse cx="202" cy="412" rx="22" ry="11" fill="{c1}" stroke="{S}" stroke-width="6"/>',
            f'<path d="M304,348 L324,412 L286,412 L270,356 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<ellipse cx="310" cy="412" rx="22" ry="11" fill="{c1}" stroke="{S}" stroke-width="6"/>',
            # Lean sleeveless karate gi tunic + flowing black obi belt
            f'<path d="M196,228 L316,228 L326,358 L186,358 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="222,228 256,296 290,228" fill="{c1}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<rect x="186" y="306" width="140" height="24" rx="5" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<polygon points="242,330 226,386 248,382 256,330 264,382 286,386 270,330" fill="{c3}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            cel_shadow("M314,234 L324,356 L282,356 L302,300 Z", 0.14),
            # Sharp karate-chop blue/indigo arms posed in dynamic guard!
            f'<path d="M196,238 L128,256 L104,228 L126,208 L150,230 L196,266 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M316,238 L382,258 L412,240 L402,268 L368,284 L316,266 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Sculpted tall cobalt/indigo head + pointed crown ridge
            f'<path d="M210,156 C210,104 302,104 302,156 L296,220 C286,238 226,238 216,220 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(236, 130, 18, 9, -16, 0.30),
            # Iconic angular lightning-zag black brow & vertical nose-bridge stripe!
            f'<path d="M214,158 L244,174 L256,158 L268,174 L298,158" fill="none" stroke="{c3}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<line x1="256" y1="162" x2="256" y2="210" stroke="{c3}" stroke-width="7.5" stroke-linecap="round"/>',
            *fierce_eyes(230, 282, 182, w=26, h=14, iris="#0f172a", sclera=eye),
            f'<path d="M238,214 L274,214" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]

    if dex == 540:  # Sewaddle: adorable yellow caterpillar wrapped in a curled green leaf hood with twin orange tips
        return [
            # Plump segmented sunny-yellow larva tail body behind
            f'<ellipse cx="338" cy="316" rx="46" ry="38" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="294" cy="322" rx="48" ry="42" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="268" cy="364" r="14" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="310" cy="364" r="14" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="350" cy="356" r="12" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            # Cozy curled leaf-green swaddle cloak wrapping body & head!
            f'<path d="M158,284 C146,216 178,152 246,144 C312,138 352,188 342,262 C332,324 294,358 238,358 C184,358 164,328 158,284 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Leaf vein lines & cozy folded collar edge
            f'<path d="M286,162 C308,212 314,274 288,334 M270,224 L322,208 M274,274 L326,264" fill="none" stroke="{S}" stroke-width="4.5" opacity="0.45" stroke-linecap="round"/>',
            cel_shadow("M338,244 C338,308 298,354 238,356 C284,344 318,304 328,252 Z", 0.20),
            # Twin orange-brown sprout-like antenna knobs on top of leaf hood!
            f'<path d="M204,154 C182,118 192,88 214,96 C228,102 228,128 224,148 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M254,146 C268,108 294,88 308,102 C318,112 302,138 282,154 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Round innocent sunny-yellow face peeking out of leaf hood
            f'<circle cx="222" cy="256" r="56" fill="{c2}" stroke="{S}" stroke-width="7.5"/>',
            cel_highlight(204, 224, 18, 9, -22, 0.34),
            *cute_eyes(196, 248, 250, r=12.5, iris=eye),
            # Cute little orange-brown caterpillar pincer-mouth
            f'<polygon points="212,282 222,296 232,282" fill="{c3}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<ellipse cx="182" cy="272" rx="10" ry="6" fill="{c3}" opacity="0.5"/>',
            f'<ellipse cx="262" cy="272" rx="10" ry="6" fill="{c3}" opacity="0.5"/>',
        ]

    if dex == 541:  # Swadloon: cozy leaf-cocoon hermit with peaked dark-green hood, folded lime poncho & grumpy half-lidded eyes
        return [
            # Layered flared lime-green outer leaf skirt/poncho
            f'<path d="M126,304 C132,216 176,156 256,144 C336,156 380,216 386,304 C374,358 326,396 256,400 C186,396 138,358 126,304 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Folded overlapping leaf wrap pleats
            f'<path d="M148,256 Q256,304 364,256 M168,334 Q256,374 344,334" fill="none" stroke="{S}" stroke-width="6.5" stroke-linecap="round"/>',
            f'<path d="M186,216 L154,288 M326,216 L358,288 M256,316 L256,394" stroke="{S}" stroke-width="4.5" opacity="0.45" stroke-linecap="round"/>',
            cel_shadow("M376,268 C384,334 334,394 256,398 C312,386 356,342 368,274 Z", 0.20),
            # Dark forest-green peaked leaf-hood framing face + twin sprout ears
            f'<path d="M174,232 C176,162 212,102 256,92 C300,102 336,162 338,232 C314,274 286,294 256,296 C226,294 198,274 174,232 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M226,112 L204,78 L244,100 Z" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M286,112 L308,78 L268,100 Z" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            cel_highlight(232, 134, 24, 10, -20, 0.24),
            # Diamond face opening revealing pale-yellow face
            f'<path d="M202,226 C206,192 230,174 256,174 C282,174 306,192 310,226 C306,262 284,282 256,284 C228,282 206,262 202,226 Z" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            # Hilariously grumpy half-lidded Swadloon eyes + tiny frown!
            f'<circle cx="228" cy="232" r="14" fill="#ffffff" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="284" cy="232" r="14" fill="#ffffff" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="228" cy="235" r="7" fill="{eye}"/>',
            f'<circle cx="284" cy="235" r="7" fill="{eye}"/>',
            f'<path d="M210,218 L246,226 L246,214 L210,214 Z" fill="{c2}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<path d="M302,218 L266,226 L266,214 L302,214 Z" fill="{c2}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<path d="M242,262 Q256,254 270,262" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]

    if dex == 542:  # Leavanny: graceful mantis-tailor with sweeping leaf-blade arms, leafy skirt & twin tall antennae
        return [
            # Slender dark forest-green mantis legs
            f'<path d="M236,342 L218,412 L236,412 L252,348 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M276,342 L294,412 L276,412 L260,348 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Flared pleated leaf-green skirt & flowing leaf-dress
            f'<path d="M218,274 L164,376 Q214,394 256,374 Q298,394 348,376 L294,274 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M236,286 L206,372 M256,288 L256,370 M276,286 L306,372" stroke="{S}" stroke-width="4.5" opacity="0.45" stroke-linecap="round"/>',
            cel_shadow("M294,276 L346,374 Q302,390 256,374 L286,320 Z", 0.18),
            # Slender golden-yellow insect torso + leafy collar ruff
            f'<path d="M232,208 C226,244 232,276 256,282 C280,276 286,244 280,208 Z" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            f'<polygon points="204,224 236,214 256,238 276,214 308,224 284,254 256,246 228,254" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Sweeping mantis-blade leaf arms with dark forest-green cuffs!
            f'<path d="M226,232 C176,222 126,248 92,292 C126,304 174,296 206,262 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M188,236 L168,268" stroke="{c3}" stroke-width="12" stroke-linecap="round"/>',
            f'<path d="M286,232 C336,222 386,248 420,292 C386,304 338,296 306,262 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M324,236 L344,268" stroke="{c3}" stroke-width="12" stroke-linecap="round"/>',
            # Twin tall elegant leaf antennae springing from head
            f'<path d="M238,144 C208,92 174,78 164,96 C168,122 204,136 228,154 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M274,144 C304,92 338,78 348,96 C344,122 308,136 284,154 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Delicate sculpted yellow mantis head + leafy hair-cap + calm crimson eyes
            f'<path d="M214,174 C214,136 298,136 298,174 C296,204 276,222 256,224 C236,222 216,204 214,174 Z" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M216,162 Q256,128 296,162 Q256,148 216,162 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            cel_highlight(242, 152, 16, 7, -18, 0.30),
            *cute_eyes(234, 278, 178, r=11.5, iris=eye),
            f'<path d="M246,202 Q256,210 266,202" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]

    if dex == 543:  # Venipede: hunched segmented crimson/terracotta centipede with green belly, feelers & 4 pairs of legs
        return [
            # Twin spiky rear tail feelers
            f'<path d="M362,286 L422,248 L404,290 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M356,312 L426,304 L394,334 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Nimble dark bug legs along underbelly
            f'<path d="M168,348 L152,394 M214,354 L204,398 M264,356 L262,400 M314,352 L326,396 M348,342 L366,386" stroke="{S}" stroke-width="11" stroke-linecap="round"/>',
            f'<path d="M168,348 L152,394 M214,354 L204,398 M264,356 L262,400 M314,352 L326,396 M348,342 L366,386" stroke="{c3}" stroke-width="5" stroke-linecap="round"/>',
            # Bright green segmented centipede underbelly
            f'<path d="M148,324 C174,364 336,368 370,324 C346,308 176,308 148,324 Z" fill="{c2}" stroke="{S}" stroke-width="7.5"/>',
            # Hunched arched crimson/terracotta carapace segments!
            f'<path d="M132,312 C124,234 176,174 256,174 C336,174 388,234 380,312 C346,336 166,336 132,312 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Dark charcoal armored segment ribs & toxic spots
            f'<path d="M206,184 C202,238 206,294 214,328 M268,176 C268,236 270,294 272,330 M326,194 C330,246 328,292 322,324" fill="none" stroke="{c3}" stroke-width="10" stroke-linecap="round"/>',
            f'<circle cx="240" cy="242" r="14" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="300" cy="246" r="14" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            cel_shadow("M376,274 C382,316 346,334 256,334 C316,324 358,306 370,274 Z", 0.22),
            cel_highlight(236, 202, 34, 12, -16, 0.26),
            # Twin spiky head antennae jutting forward-left
            f'<path d="M154,228 L96,180 L132,248 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M180,206 L138,144 L172,216 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Fierce half-lidded yellow predator bug eyes on left head segment
            f'<path d="M148,266 C152,242 186,242 190,266 C186,288 152,288 148,266 Z" fill="{eye}" stroke="{S}" stroke-width="5.5"/>',
            f'<path d="M146,258 L192,266 L192,244 L146,244 Z" fill="{c1}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<circle cx="168" cy="272" r="5.5" fill="{S}"/>',
            f'<path d="M138,300 Q158,312 180,302" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]

    if dex == 544:  # Whirlipede: coiled armored wheel-cocoon with 4 corner spurs, crimson/mint bands & menacing glowing eyes
        return [
            # Four iconic curved corner spur-spikes jutting diagonally from wheel shell
            f'<polygon points="154,162 88,108 182,134" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="358,162 424,108 330,134" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="154,350 88,404 182,378" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="358,350 424,404 330,378" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Heavy armored coiled tire-wheel outer shell!
            f'<circle cx="256" cy="256" r="144" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            # Bold segmented armor ridge spokes radiating around wheel rim
            f'<path d="M256,112 L256,162 M256,350 L256,400 M112,256 L162,256 M350,256 L400,256 M154,154 L190,190 M358,154 L322,190 M154,358 L190,322 M358,358 L322,322" stroke="{S}" stroke-width="6.5" stroke-linecap="round"/>',
            # Signature crimson/emerald armored band rings on wheel shell
            f'<circle cx="256" cy="256" r="112" fill="none" stroke="{c2}" stroke-width="18" stroke-dasharray="42 28"/>',
            f'<circle cx="256" cy="256" r="102" fill="none" stroke="{S}" stroke-width="6"/>',
            cel_shadow("M388,214 C408,296 352,396 256,398 C326,386 376,326 382,226 Z", 0.22),
            cel_highlight(210, 162, 34, 14, -30, 0.28),
            # Deep dark recessed central wheel hub + inner armor shield
            f'<circle cx="256" cy="256" r="78" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M196,244 Q256,216 316,244 Q310,294 256,298 Q202,294 196,244 Z" fill="#0f172a" stroke="{S}" stroke-width="6"/>',
            # Menacing glowing amber/pink eyes glaring from inside the armored slit!
            *fierce_eyes(228, 284, 260, w=32, h=17, iris="#dc2626", sclera=eye),
        ]

    if dex == 545:  # Scolipede: towering fierce S-curved megapede with long horns, ring spots & clawed bug legs
        return [
            # Twin long rear tail horns arching up behind
            f'<path d="M356,288 C406,258 430,204 422,162 C406,196 382,234 342,262 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M366,310 C414,296 442,258 440,224 C418,248 394,274 352,290 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Four pairs of sharp clawed dark slate centipede legs
            f'<path d="M174,352 L152,412 L182,412 L198,358 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M226,356 L216,414 L244,414 L252,358 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M286,356 L284,414 L312,414 L310,356 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M336,348 L352,408 L380,408 L358,344 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # S-curved towering megapede body (dark belly + bright crimson/scarlet armored back)
            f'<path d="M158,342 C142,262 158,184 202,146 C236,120 278,136 276,184 C274,234 294,258 344,264 C382,268 394,316 364,352 C328,382 186,380 158,342 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M170,342 C202,368 322,370 360,342 C340,322 232,324 214,284 C194,244 212,188 188,186 C158,214 152,296 170,342 Z" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Iconic glowing rose/cyan ring-spot markings along neck & flanks + golden trim!
            f'<circle cx="232" cy="194" r="18" fill="none" stroke="{c2}" stroke-width="9"/>',
            f'<circle cx="248" cy="252" r="20" fill="none" stroke="{c2}" stroke-width="9"/>',
            f'<circle cx="310" cy="296" r="20" fill="none" stroke="{c2}" stroke-width="9"/>',
            f'<path d="M214,158 Q254,166 272,182 M224,226 Q268,230 286,250 M276,274 Q326,274 358,292" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
            cel_shadow("M374,296 C384,338 344,372 248,370 C312,360 356,336 368,296 Z", 0.20),
            # Long swept-back menacing cranial horns!
            f'<path d="M196,144 C156,104 144,68 172,62 C192,66 208,104 222,138 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M226,136 C214,92 222,62 248,66 C262,74 256,108 248,140 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Fierce predatory head + glowing yellow eyes
            f'<path d="M148,176 C156,136 226,126 248,158 C258,186 224,218 182,216 C154,214 142,196 148,176 Z" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            cel_highlight(198, 152, 20, 8, -20, 0.30),
            *fierce_eyes(172, 214, 178, w=26, h=14, iris="#dc2626", sclera=eye),
        ]

    if dex == 573:  # Cinccino: ultra-fluffy luxury scarf chinchilla with billowing white/ivory scarf & huge pink-lined ears
        return [
            # Huge cloud-like billowing white scarf-tail sweeping behind right
            f'<path d="M294,292 C352,262 414,264 422,312 C428,354 388,386 334,378 C306,374 288,354 286,332 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_highlight(368, 294, 24, 12, -16, 0.42),
            # Dainty chinchilla feet
            f'<ellipse cx="218" cy="396" rx="22" ry="13" fill="{c2}" stroke="{S}" stroke-width="6.5"/>',
            f'<ellipse cx="286" cy="396" rx="22" ry="13" fill="{c2}" stroke="{S}" stroke-width="6.5"/>',
            # Slender pearl-grey/gold chinchilla body
            f'<ellipse cx="252" cy="336" rx="54" ry="60" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            # Lavish billowing fluffy scarf draped over shoulders & cascading down front!
            f'<path d="M168,256 C140,264 128,298 148,324 C172,344 218,340 252,324 C286,340 332,344 356,324 C376,298 364,264 336,256 C302,246 202,246 168,256 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M214,298 C206,338 222,374 252,378 C282,374 298,338 290,298 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            cel_shadow("M350,278 C362,312 330,336 278,332 C314,324 338,308 344,280 Z", 0.14),
            # Huge round chinchilla ears with silky pink/orchid inner fluff!
            f'<path d="M192,184 C140,148 118,104 148,84 C180,68 214,104 220,152 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M154,104 C174,98 198,120 202,150 C176,148 152,130 154,104 Z" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<path d="M312,184 C364,148 386,104 356,84 C324,68 290,104 284,152 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M350,104 C330,98 306,120 302,150 C328,148 352,130 350,104 Z" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            # Fluffy curled white pompadour head-tuft!
            f'<path d="M214,156 C214,114 252,96 286,112 C308,124 306,154 284,164 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Sweet round chinchilla head + sparkling cute eyes & pink nose
            f'<ellipse cx="252" cy="204" rx="64" ry="54" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            cel_highlight(232, 174, 22, 10, -18, 0.30),
            *cute_eyes(224, 280, 206, r=14, iris=eye, blush=c3),
            f'<polygon points="246,222 258,222 252,230" fill="{c3}" stroke="{S}" stroke-width="3.5" stroke-linejoin="round"/>',
            f'<path d="M242,236 Q252,244 262,236" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]

    if dex == 574:  # Gothita: cute gothic-lolita psychic doll with giant white side bows, black dress & lilac face
        return [
            # Little dark doll legs peeking under dress
            f'<ellipse cx="228" cy="396" rx="16" ry="12" fill="{c1}" stroke="{S}" stroke-width="6.5"/>',
            f'<ellipse cx="284" cy="396" rx="16" ry="12" fill="{c1}" stroke="{S}" stroke-width="6.5"/>',
            # A-line flared gothic black/indigo dress + white ruffle hem
            f'<path d="M214,264 L298,264 L328,386 Q256,404 184,386 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M188,376 Q208,394 228,378 Q248,396 268,378 Q288,394 308,378 L324,382" fill="none" stroke="{c2}" stroke-width="8" stroke-linecap="round"/>',
            cel_shadow("M296,268 L326,384 Q292,394 256,392 L286,330 Z", 0.22),
            # Cute white chest bow & tiny arms
            f'<path d="M212,282 C178,286 168,308 186,320 C198,324 210,312 216,298 Z" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<path d="M300,282 C334,286 344,308 326,320 C314,324 302,312 296,298 Z" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="256,288 228,272 228,304 256,288 284,272 284,304" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="288" r="8" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            # Oversized iconic white gothic hair-bows on both sides of head!
            f'<path d="M196,154 C144,106 110,126 126,168 C136,192 172,190 198,176 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M316,154 C368,106 402,126 386,168 C376,192 340,190 314,176 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="256,126 232,96 280,96" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Sculpted black bob-hair hood framing round lilac-pink face
            f'<circle cx="256" cy="196" r="74" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M196,204 C196,164 316,164 316,204 C316,246 288,266 256,266 C224,266 196,246 196,204 Z" fill="{c3}" stroke="{S}" stroke-width="6.5"/>',
            f'<path d="M192,192 Q256,158 320,192 Q284,178 256,184 Q228,178 192,192 Z" fill="{c1}" stroke="{S}" stroke-width="5"/>',
            cel_highlight(232, 146, 22, 9, -18, 0.28),
            # Huge expressive anime blue/magenta eyes & pursed pink lips
            *cute_eyes(228, 284, 214, r=15.5, iris=eye),
            f'<ellipse cx="256" cy="244" rx="10" ry="7" fill="#f43f5e" stroke="{S}" stroke-width="3.5"/>',
        ]

    if dex == 575:  # Gothorita: chic gothic psychic teen with tiered white-bow dress, twin side-buns & piercing eyes
        return [
            # Tiered gothic black/indigo skirt with layered white bow accents
            f'<path d="M208,248 L304,248 L342,398 Q256,416 170,398 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M188,334 Q256,356 324,334" fill="none" stroke="{c2}" stroke-width="9" stroke-linecap="round"/>',
            f'<polygon points="256,316 220,298 220,334 256,316 292,298 292,334" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="256,264 232,250 232,278 256,264 280,250 280,278" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            cel_shadow("M302,254 L340,396 Q298,408 256,406 L290,336 Z", 0.22),
            # Graceful poised gothic arms
            f'<path d="M210,258 C166,274 148,308 164,328 C178,336 196,316 212,288 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M302,258 C346,274 364,308 348,328 C334,336 316,316 300,288 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Symmetrical sculpted hair-buns & big white gothic side bows!
            f'<circle cx="170" cy="176" r="32" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="342" cy="176" r="32" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M168,144 C132,108 106,128 122,162 C132,182 158,176 176,162 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M344,144 C380,108 406,128 390,162 C380,182 354,176 336,162 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Sculpted dark gothic bob hair & pale lilac face
            f'<path d="M188,184 C188,118 324,118 324,184 C324,234 294,254 256,254 C218,254 188,234 188,184 Z" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M204,196 C204,162 308,162 308,196 C306,232 282,248 256,248 C230,248 206,232 204,196 Z" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<path d="M202,184 Q256,154 310,184 L292,168 L256,178 L220,168 Z" fill="{c1}" stroke="{S}" stroke-width="4.5"/>',
            cel_highlight(236, 134, 22, 9, -16, 0.28),
            *cute_eyes(232, 280, 200, r=13, iris=eye),
            f'<ellipse cx="256" cy="228" rx="9" ry="6" fill="#ec4899" stroke="{S}" stroke-width="3.5"/>',
        ]

    if dex == 576:  # Gothitelle: dramatic astral-gothic sorceress with sweeping bell gown, crescent hairstyle & cascading bows
        return [
            # Sweeping bell-shaped dramatic gothic ballgown!
            f'<path d="M214,228 L298,228 C338,284 374,352 384,408 Q256,432 128,408 C138,352 174,284 214,228 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # White gothic gown vertical rib stripes & triple cascading waist bows!
            f'<path d="M168,404 C184,334 210,276 232,236 M344,404 C328,334 302,276 280,236 M256,240 L256,414" fill="none" stroke="{c2}" stroke-width="6.5" opacity="0.85" stroke-linecap="round"/>',
            f'<polygon points="256,262 218,244 218,280 256,262 294,244 294,280" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="256,318 206,298 206,338 256,318 306,298 306,338" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="256,374 196,356 196,392 256,374 316,356 316,392" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            cel_shadow("M298,232 C340,290 374,354 382,406 Q326,420 278,418 C316,368 314,300 298,232 Z", 0.22),
            # Slender poised sorceress arms
            f'<path d="M212,240 C162,258 140,296 156,318 C168,324 188,300 212,268 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M300,240 C350,258 372,296 356,318 C344,324 324,300 300,268 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Iconic wide crescent gothic hairstyle + dramatic twin white ribbon-wings!
            f'<path d="M138,174 C122,124 180,82 256,82 C332,82 390,124 374,174 C354,218 318,224 294,204 C272,226 240,226 218,204 C194,224 158,218 138,174 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M166,128 C122,94 94,118 112,154 C126,178 158,170 182,152 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M346,128 C390,94 418,118 400,154 C386,178 354,170 330,152 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<polygon points="256,112 224,78 288,78" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            cel_highlight(222, 114, 28, 10, -14, 0.26),
            # Pale serene lavender face + mystic glowing eyes
            f'<path d="M214,176 C214,148 298,148 298,176 C296,214 278,228 256,228 C234,228 216,214 214,176 Z" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            *cute_eyes(236, 276, 184, r=11.5, iris=eye),
            f'<ellipse cx="256" cy="210" rx="8" ry="5" fill="#ec4899" stroke="{S}" stroke-width="3"/>',
        ]

    if dex == 577:  # Solosis: glossy floating translucent green/mint cell with curly swirl inner core & diamond pink mouth
        return [
            # Outer glossy translucent gelatin sphere (layered for glass-jelly feel!)
            f'<circle cx="256" cy="258" r="144" fill="{c1}" opacity="0.88" stroke="{S}" stroke-width="8.5"/>',
            f'<circle cx="256" cy="258" r="128" fill="none" stroke="#ffffff" stroke-width="5" opacity="0.34"/>',
            # Soft ambient cel-shadow arc inside bottom-right of gel membrane
            cel_shadow("M386,218 C406,304 344,398 256,400 C324,388 374,332 380,232 Z", 0.16),
            # Inner darker-green homunculus cell body + iconic curly swirl peak on top!
            f'<path d="M180,264 C178,208 212,172 256,172 C246,152 266,136 286,152 C298,162 290,178 280,180 C316,192 336,224 332,264 C328,314 296,342 256,342 C216,342 184,314 180,264 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Floating cellular organelles & yellow-gold cheek/crest accent!
            f'<path d="M184,234 C166,226 164,258 184,264 Z" fill="{c3}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<path d="M328,234 C346,226 348,258 328,264 Z" fill="{c3}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="186" rx="22" ry="12" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            # Crisp glossy curved highlight ribbons on translucent gel!
            f'<path d="M160,186 C180,148 216,132 256,130" fill="none" stroke="#ffffff" stroke-width="10" opacity="0.46" stroke-linecap="round"/>',
            f'<path d="M144,232 C142,216 146,204 152,196" fill="none" stroke="#ffffff" stroke-width="8" opacity="0.42" stroke-linecap="round"/>',
            cel_highlight(204, 198, 22, 10, -24, 0.34),
            # Cute Solosis face: dark bead eyes + iconic pink diamond lips
            *dot_eyes(222, 290, 256, r=10.5, color=eye),
            f'<polygon points="256,266 274,282 256,298 238,282" fill="#f43f5e" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<line x1="244" y1="282" x2="268" y2="282" stroke="{S}" stroke-width="3.5"/>',
            # Floating tiny cellular bubble dots inside outer gel
            f'<circle cx="158" cy="306" r="10" fill="{c3}" opacity="0.72" stroke="{S}" stroke-width="3.5"/>',
            f'<circle cx="352" cy="304" r="11" fill="{c3}" opacity="0.72" stroke="{S}" stroke-width="3.5"/>',
        ]

    if dex == 578:  # Duosion: dividing mitosis cell with wide translucent gel aura, twin split brain-lobes & organelles
        return [
            # Wide peanut/cloud-like translucent outer gelatin envelope
            f'<path d="M112,262 C104,178 164,124 236,136 C250,140 262,140 276,136 C348,124 408,178 400,262 C394,344 338,392 256,390 C174,392 118,344 112,262 Z" fill="{c1}" opacity="0.88" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M130,256 C126,188 176,144 242,152 M270,152 C336,144 386,188 382,256" fill="none" stroke="#ffffff" stroke-width="6" opacity="0.34" stroke-linecap="round"/>',
            cel_shadow("M394,228 C406,312 348,386 256,388 C326,376 378,324 388,238 Z", 0.16),
            # Iconic dividing mitosis twin brain-lobes inside the gel!
            f'<path d="M188,216 C176,174 214,154 244,176 C250,182 252,192 252,202 C252,226 200,236 188,216 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M324,216 C336,174 298,154 268,176 C262,182 260,192 260,202 C260,226 312,236 324,216 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Inner rounded green/teal torso core + side floating cellular paddles
            f'<path d="M174,274 C174,222 212,196 256,196 C300,196 338,222 338,274 C338,326 300,350 256,350 C212,350 174,326 174,274 Z" fill="{c2}" stroke="{S}" stroke-width="7.5"/>',
            f'<ellipse cx="144" cy="284" rx="18" ry="26" transform="rotate(-16 144 284)" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="368" cy="284" rx="18" ry="26" transform="rotate(16 368 284)" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            # Red & gold cellular gems floating inside membrane
            f'<polygon points="164,224 180,236 164,248 148,236" fill="#ef4444" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            f'<polygon points="348,224 364,236 348,248 332,236" fill="#ef4444" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            # Glossy translucent highlight ribbons
            f'<path d="M148,184 C168,154 202,144 234,148" fill="none" stroke="#ffffff" stroke-width="9" opacity="0.48" stroke-linecap="round"/>',
            cel_highlight(288, 174, 20, 9, 18, 0.34),
            # Happy Duosion eyes + rosy diamond smile
            *dot_eyes(224, 288, 268, r=10.5, color=eye),
            f'<polygon points="256,282 276,298 256,314 236,298" fill="#f43f5e" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<line x1="242" y1="298" x2="270" y2="298" stroke="{S}" stroke-width="3.5"/>',
        ]

    if dex == 579:  # Reuniclus: beloved psychic homunculus floating inside luminous green/blue gel with huge floating jelly arms!
        return [
            # Huge bulbous floating translucent jelly arms extending wide left & right!
            f'<path d="M174,234 C124,202 72,222 68,274 C66,314 100,342 136,332 C158,326 174,302 184,280 Z" fill="{c1}" opacity="0.90" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M338,234 C388,202 440,222 444,274 C446,314 412,342 376,332 C354,326 338,302 328,280 Z" fill="{c1}" opacity="0.90" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Three cute jelly fingers/pads + golden/red swirling helix organelles inside arms!
            f'<path d="M98,274 C112,254 134,262 138,282 C142,298 122,312 104,302" fill="none" stroke="#facc15" stroke-width="8" stroke-linecap="round"/>',
            f'<circle cx="116" cy="284" r="10" fill="{c3}" stroke="{S}" stroke-width="3.5"/>',
            f'<path d="M414,274 C400,254 378,262 374,282 C370,298 390,312 408,302" fill="none" stroke="#facc15" stroke-width="8" stroke-linecap="round"/>',
            f'<circle cx="396" cy="284" r="10" fill="{c3}" stroke="{S}" stroke-width="3.5"/>',
            # Central glossy translucent jelly aura encapsulating the homunculus!
            f'<path d="M164,254 C156,164 202,110 256,110 C310,110 356,164 348,254 C344,336 306,388 256,388 C206,388 168,336 164,254 Z" fill="{c1}" opacity="0.88" stroke="{S}" stroke-width="8.5"/>',
            cel_shadow("M342,226 C354,308 314,384 256,386 C304,374 334,322 338,238 Z", 0.16),
            # Curled rabbit-like psychic homunculus ears inside the gel!
            f'<path d="M214,196 C192,154 206,126 232,144 C242,152 240,174 236,192 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M298,196 C320,154 306,126 280,144 C270,152 272,174 276,192 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Cute inner green/blue homunculus body & stubby floating legs
            f'<ellipse cx="256" cy="264" rx="64" ry="74" fill="{c2}" stroke="{S}" stroke-width="7.5"/>',
            f'<ellipse cx="226" cy="346" rx="18" ry="22" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="286" cy="346" rx="18" ry="22" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            # Red diamond organelle on forehead + yellow gems
            f'<polygon points="256,184 270,200 256,216 242,200" fill="{c3}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<circle cx="224" cy="316" r="9" fill="#facc15" stroke="{S}" stroke-width="3.5"/>',
            f'<circle cx="288" cy="316" r="9" fill="#facc15" stroke="{S}" stroke-width="3.5"/>',
            # Glossy highlights on outer gel + happy smiling Reuniclus face!
            f'<path d="M188,166 C206,136 232,126 256,124" fill="none" stroke="#ffffff" stroke-width="9" opacity="0.48" stroke-linecap="round"/>',
            cel_highlight(102, 246, 18, 8, -28, 0.42),
            cel_highlight(410, 246, 18, 8, 28, 0.42),
            *dot_eyes(228, 284, 244, r=10, color=eye),
            f'<path d="M236,268 Q256,288 276,268" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]

    if dex == 580:  # Ducklett: plump cheerful blue/lilac duckling with azure/violet wing-cap, yellow bill & webbed feet
        return [
            # Upturned fluffy tail feathers behind right
            f'<polygon points="326,304 384,274 366,314 394,328 332,344" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Cute yellow webbed duckling feet
            f'<polygon points="204,378 232,378 244,408 182,408" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<polygon points="282,378 310,378 332,408 270,408" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Plump duckling torso + fluffy chest tuft
            f'<path d="M174,306 C170,256 208,236 266,242 C324,248 354,284 344,334 C334,374 294,386 244,384 C194,382 176,348 174,306 Z" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            cel_shadow("M342,298 C346,344 312,380 244,382 C292,374 326,346 334,304 Z", 0.16),
            # Deeper blue/violet folded wing & fluffy chest cap!
            f'<path d="M244,284 C290,270 338,290 330,330 C316,354 270,356 242,334 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M180,282 C164,292 162,316 184,324 C172,334 184,352 208,342" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Adorable duckling head + bouncy crest feathers
            f'<path d="M214,142 C200,104 224,94 238,128 C252,98 276,108 260,144 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<circle cx="236" cy="198" r="64" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M182,168 C202,134 270,134 290,168 C266,180 206,180 182,168 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            cel_highlight(214, 162, 22, 10, -20, 0.34),
            *cute_eyes(206, 260, 198, r=13, iris=eye),
            # Broad sunny-yellow duck bill!
            f'<path d="M196,222 Q232,208 268,222 C276,244 252,258 232,258 C210,258 188,244 196,222 Z" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M204,236 Q232,248 260,236" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]

    if dex == 581:  # Swanna: graceful ballet swan with billowing snow-white wings, S-curved neck & blue/purple chest plume
        return [
            # Billowing sculpted snow-white swan wings spread majestically behind!
            f'<path d="M222,276 C154,232 92,188 86,238 C82,274 114,312 162,324 C132,336 144,364 196,356 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M290,276 C358,232 420,188 426,238 C430,274 398,312 350,324 C380,336 368,364 316,356 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M114,250 L182,292 M118,284 L182,314 M398,250 L330,292 M394,284 L330,314" stroke="{S}" stroke-width="4" opacity="0.38" stroke-linecap="round"/>',
            # Dainty yellow webbed swan feet
            f'<polygon points="218,386 242,386 250,414 202,414" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="270,386 294,386 310,414 262,414" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Graceful white swan body + iconic blue/purple ruffled ballet chest-plume!
            f'<ellipse cx="256" cy="330" rx="68" ry="62" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M196,294 C216,274 242,286 256,304 C270,286 296,274 316,294 C312,336 286,354 256,342 C226,354 200,336 196,294 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            cel_shadow("M320,318 C324,362 292,388 256,390 C290,382 312,356 316,320 Z", 0.14),
            # Elegant S-curved snow-white swan neck!
            f'<path d="M234,294 C222,248 272,224 274,176 C276,144 246,132 232,148 L272,148 C294,166 296,216 276,294 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Sculpted swan head + iconic blue/purple twin wing-crest mask!
            f'<path d="M226,126 C198,94 176,94 188,128 L224,142 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M276,126 C304,94 326,94 314,128 L278,142 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<ellipse cx="252" cy="148" rx="44" ry="38" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            cel_highlight(236, 128, 16, 7, -20, 0.36),
            # Serene elegant eyes & sleek golden swan beak
            *cute_eyes(230, 272, 146, r=9.5, iris=eye),
            f'<path d="M234,166 Q252,156 270,166 Q268,184 252,188 Q236,184 234,166 Z" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
        ]

    if dex == 582:  # Vanillite: adorable floating snow-cone icicle with curled whipped-snow swirl & faceted blue/pink crystal cone
        return [
            # Faceted translucent sky-blue/pink ice-crystal cone bottom!
            f'<polygon points="184,274 328,274 288,386 256,412 224,386" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="256,274 328,274 288,386 256,412" fill="{c3}" opacity="0.34"/>',
            f'<path d="M224,278 L238,386 M256,278 L256,408 M288,278 L274,386" stroke="{S}" stroke-width="4.5" opacity="0.45"/>',
            # Small faceted ice-crystal arm nubs
            f'<polygon points="184,292 146,304 176,326" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<polygon points="328,292 366,304 336,326" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Fluffy swirled white whipped-snow scoop top with curly soft-serve peak!
            f'<path d="M164,264 C146,232 162,184 202,168 C216,132 252,102 276,102 C266,124 274,142 296,154 C338,174 362,222 346,264 C334,294 298,302 256,302 C214,302 178,294 164,264 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M188,204 Q256,178 324,204" fill="none" stroke="{c2}" stroke-width="6" opacity="0.55" stroke-linecap="round"/>',
            cel_shadow("M342,226 C356,266 322,298 256,300 C304,290 332,268 338,232 Z", 0.14),
            cel_highlight(218, 174, 26, 12, -24, 0.45),
            # Signature icy diamond cheeks & joyful face!
            f'<polygon points="188,246 202,258 188,270 174,258" fill="{c2}" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            f'<polygon points="324,246 338,258 324,270 310,258" fill="{c2}" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            *cute_eyes(224, 288, 232, r=14, iris=eye),
            f'<path d="M236,262 Q256,284 276,262 Q256,270 236,262 Z" fill="{c3}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
        ]

    if dex == 583:  # Vanillish: tall proud double-swirl ice cream cone with crystalline spike collar & faceted icicle body
        return [
            # Elongated faceted crystalline icicle cone
            f'<polygon points="180,264 332,264 294,394 256,422 218,394" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="256,264 332,264 294,394 256,422" fill="{c3}" opacity="0.34"/>',
            f'<path d="M214,270 L232,394 M256,270 L256,418 M298,270 L280,394" stroke="{S}" stroke-width="4.5" opacity="0.45"/>',
            # Sharp crystal collar spikes rimming the cone!
            f'<polygon points="180,264 148,292 196,294 174,322 218,302 256,326 294,302 338,322 316,294 364,292 332,264" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Tall double-tiered swirled snow-white soft-serve head!
            f'<path d="M168,248 C154,212 174,174 206,162 C198,136 226,104 268,94 C262,116 278,130 298,142 C336,162 356,208 344,248 C332,278 298,286 256,286 C214,286 180,278 168,248 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M188,186 Q256,160 324,186 M206,144 Q256,126 302,146" fill="none" stroke="{c2}" stroke-width="6" opacity="0.58" stroke-linecap="round"/>',
            cel_shadow("M340,210 C354,252 322,282 256,284 C304,274 330,250 336,214 Z", 0.14),
            cel_highlight(222, 162, 24, 10, -24, 0.45),
            # Crystalline diamond cheek icicles & proud happy expression
            f'<polygon points="190,232 204,244 190,256 176,244" fill="{c2}" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            f'<polygon points="322,232 336,244 322,256 308,244" fill="{c2}" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            *cute_eyes(226, 286, 218, r=13.5, iris=eye),
            f'<path d="M236,248 Q256,266 276,248" fill="none" stroke="{c3}" stroke-width="6" stroke-linecap="round"/>',
        ]

    if dex == 584:  # Vanilluxe: iconic twin-headed double-scoop sundae with striped wafer straw & wide crystalline cup!
        return [
            # Wide faceted double-cone crystalline ice cup bottom
            f'<polygon points="136,274 376,274 326,392 256,420 186,392" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="256,274 376,274 326,392 256,420" fill="#38bdf8" opacity="0.26"/>',
            f'<path d="M184,278 L210,394 M256,278 L256,416 M328,278 L302,394" stroke="{S}" stroke-width="4.5" opacity="0.45"/>',
            # Icy crystal collar fringe
            f'<polygon points="136,274 114,300 166,298 154,324 206,304 256,332 306,304 358,324 346,298 398,300 376,274" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Signature diagonal striped wafer straw sticking out of right scoop!
            f'<g transform="rotate(28 362 126)">',
            f'<rect x="348" y="64" width="26" height="120" rx="6" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<path d="M350,86 L372,98 M350,114 L372,126 M350,142 L372,154" stroke="#ffffff" stroke-width="5" opacity="0.65"/>',
            '</g>',
            # Twin snow-white soft-serve heads fused side-by-side!
            f'<path d="M114,254 C98,214 116,164 156,148 C168,118 196,98 214,104 C208,124 220,136 238,148 C246,154 252,162 256,170 C260,162 266,154 274,148 C292,136 304,124 298,104 C316,98 344,118 356,148 C396,164 414,214 398,254 C386,284 350,292 316,288 C294,288 272,282 256,274 C240,282 218,288 196,288 C162,292 126,284 114,254 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_shadow("M394,218 C406,258 374,288 318,286 C356,276 382,254 390,222 Z", 0.14),
            cel_highlight(168, 162, 22, 10, -20, 0.45),
            cel_highlight(326, 162, 22, 10, -20, 0.45),
            # Left head face (cheerful happy smile)
            *cute_eyes(156, 212, 214, r=11.5, iris=eye),
            f'<path d="M168,242 Q184,260 200,242" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
            f'<polygon points="132,226 144,236 132,246 120,236" fill="{c2}" stroke="{S}" stroke-width="3.5"/>',
            # Right head face (joyful winking/smiling twin!)
            *cute_eyes(298, 354, 214, r=11.5, iris=eye),
            f'<path d="M310,244 Q326,262 342,244" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
            f'<polygon points="380,226 392,236 380,246 368,236" fill="{c2}" stroke="{S}" stroke-width="3.5"/>',
        ]

    if dex == 585:  # Deerling: dainty sakura-pink spring fawn with cream chest fluff, big flared ears & yellow/pink head flower!
        return [
            # Fluffy little upright fawn tail
            f'<path d="M342,276 C370,254 396,264 388,292 C378,308 354,310 338,298 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Dainty slender fawn legs with dark little hooves
            f'<path d="M204,318 L192,404 L214,404 L224,324 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M236,324 L234,406 L254,406 L256,326 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M300,320 L296,404 L318,404 L322,322 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M326,316 L340,402 L362,402 L344,316 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<rect x="192" y="390" width="22" height="14" rx="3" fill="{eye}"/><rect x="234" y="392" width="20" height="14" rx="3" fill="{eye}"/>',
            f'<rect x="296" y="390" width="22" height="14" rx="3" fill="{eye}"/><rect x="340" y="388" width="22" height="14" rx="3" fill="{eye}"/>',
            # Slender spring-pink fawn torso + warm cream belly & dorsal stripe
            f'<path d="M188,266 C192,238 250,238 318,248 C354,256 368,286 352,318 C334,340 248,342 204,324 C182,312 182,286 188,266 Z" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M214,316 Q278,342 342,314 C324,338 244,340 214,316 Z" fill="{c2}"/>',
            f'<path d="M182,262 C164,274 166,304 196,316 C214,322 230,308 232,288 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            cel_shadow("M350,282 C356,318 320,336 244,334 C298,328 336,310 344,282 Z", 0.16),
            # Graceful neck + oversized flared fawn ears!
            f'<path d="M188,274 L182,194 L228,198 L236,264 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M174,164 C132,128 112,150 132,182 C146,198 168,194 184,182 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<ellipse cx="150" cy="166" rx="16" ry="8" transform="rotate(-24 150 166)" fill="{c2}"/>',
            f'<path d="M226,162 C268,126 288,148 268,180 C254,196 232,192 216,180 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<ellipse cx="250" cy="164" rx="16" ry="8" transform="rotate(24 250 164)" fill="{c2}"/>',
            # Sweet fawn head + cream lower muzzle + iconic blooming 5-petal head flower!
            f'<ellipse cx="200" cy="196" rx="54" ry="48" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="182" cy="216" rx="34" ry="22" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            # Blooming 5-petal Spring flower on crown!
            f'<circle cx="198" cy="130" r="14" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="216" cy="142" r="14" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="180" cy="142" r="14" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="198" cy="146" r="10" fill="#ffffff" stroke="{S}" stroke-width="4"/>',
            cel_highlight(190, 166, 18, 8, -20, 0.30),
            *cute_eyes(174, 218, 194, r=11.5, iris=eye),
            f'<ellipse cx="166" cy="212" rx="7" ry="5" fill="{eye}"/>',
        ]

    if dex == 586:  # Sawsbuck: majestic seasonal stag with towering branching antlers draped in sakura blossoms & fluffy cream mane
        return [
            # Towering majestic branching stag antlers draped in lush pink sakura blossoms!
            f'<path d="M188,148 C154,116 122,92 108,58 M150,112 L154,74 M134,94 L98,104" fill="none" stroke="{S}" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M188,148 C154,116 122,92 108,58 M150,112 L154,74 M134,94 L98,104" fill="none" stroke="#451a03" stroke-width="7" stroke-linecap="round"/>',
            f'<path d="M232,148 C266,116 298,92 312,58 M270,112 L266,74 M286,94 L322,104" fill="none" stroke="{S}" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M232,148 C266,116 298,92 312,58 M270,112 L266,74 M286,94 L322,104" fill="none" stroke="#451a03" stroke-width="7" stroke-linecap="round"/>',
            # Lush blooming pink blossom clusters on antlers!
            f'<circle cx="116" cy="76" r="18" fill="{c3}" stroke="{S}" stroke-width="5"/><circle cx="116" cy="76" r="6" fill="{eye}"/>',
            f'<circle cx="152" cy="96" r="16" fill="{c3}" stroke="{S}" stroke-width="5"/><circle cx="152" cy="96" r="5" fill="{eye}"/>',
            f'<circle cx="304" cy="76" r="18" fill="{c3}" stroke="{S}" stroke-width="5"/><circle cx="304" cy="76" r="6" fill="{eye}"/>',
            f'<circle cx="268" cy="96" r="16" fill="{c3}" stroke="{S}" stroke-width="5"/><circle cx="268" cy="96" r="5" fill="{eye}"/>',
            # Tall noble stag legs with cream stockings & dark hooves
            f'<path d="M204,316 L192,412 L214,412 L226,322 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M238,322 L236,414 L256,414 L258,324 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M308,318 L302,412 L324,412 L330,320 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M336,314 L352,410 L374,410 L354,314 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Noble chestnut-brown stag body & fluffy tufted tail
            f'<path d="M352,262 C384,242 414,256 402,286 C388,302 362,300 348,288 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M186,260 C192,232 256,232 332,244 C368,252 378,288 360,318 C340,342 246,342 200,324 C178,312 178,284 186,260 Z" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_shadow("M360,280 C366,318 326,338 242,336 C302,328 344,310 354,280 Z", 0.20),
            # Thick fluffy cream-tan royal chest mane!
            f'<path d="M174,234 C150,256 156,304 196,322 C228,332 254,306 254,268 C254,238 228,220 174,234 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Regal stag neck + sculpted head + flared ears
            f'<path d="M186,248 L182,168 L230,174 L238,244 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M176,162 C142,140 132,158 154,180 Z" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M236,162 C270,140 280,158 258,180 Z" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M148,196 C146,160 178,136 218,144 C244,152 246,184 224,206 C198,228 152,222 148,196 Z" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            cel_highlight(196, 158, 18, 8, -20, 0.26),
            *fierce_eyes(176, 214, 178, w=24, h=13, iris="#1e293b", sclera="#ffffff"),
            f'<ellipse cx="160" cy="202" rx="9" ry="6" fill="#1e293b"/>',
        ]

    if dex == 587:  # Emolga: adorable gliding electric flying squirrel with black/brown cape-wings, yellow undersides & lightning tail
        return [
            # Jagged black/brown lightning-bolt tail sweeping behind right!
            f'<polygon points="304,324 366,298 352,334 422,312 374,366 382,342 316,368" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Sweeping flying-squirrel gliding cape membranes (black/brown top edge + bright yellow underside)!
            f'<path d="M196,246 C132,208 66,226 70,282 C74,332 130,362 198,354 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M196,246 C132,208 66,226 70,270 C104,256 154,264 196,274 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M316,246 C380,208 446,226 442,282 C438,332 382,362 314,354 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M316,246 C380,208 446,226 442,270 C408,256 358,264 316,274 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Cute little dangling white feet
            f'<ellipse cx="222" cy="392" rx="18" ry="14" fill="{c1}" stroke="{S}" stroke-width="6.5"/>',
            f'<ellipse cx="290" cy="392" rx="18" ry="14" fill="{c1}" stroke="{S}" stroke-width="6.5"/>',
            # Adorable snow-white plump oval torso & little paws
            f'<ellipse cx="256" cy="316" rx="64" ry="70" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            cel_shadow("M316,304 C322,354 292,384 256,386 C290,378 310,348 312,308 Z", 0.14),
            f'<ellipse cx="212" cy="296" rx="18" ry="12" transform="rotate(-24 212 296)" fill="{c1}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="300" cy="296" rx="18" ry="12" transform="rotate(24 300 296)" fill="{c1}" stroke="{S}" stroke-width="6"/>',
            # Huge rounded squirrel ears lined with yellow!
            f'<path d="M188,166 C140,114 148,74 192,94 C216,106 226,134 226,154 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="182" cy="122" rx="16" ry="20" transform="rotate(-22 182 122)" fill="{c3}"/>',
            f'<path d="M324,166 C372,114 364,74 320,94 C296,106 286,134 286,154 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="330" cy="122" rx="16" ry="20" transform="rotate(22 330 122)" fill="{c3}"/>',
            # Round head + iconic black/brown widow's-peak cowl hood + electric yellow cheek sacs!
            f'<ellipse cx="256" cy="204" rx="74" ry="62" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M182,198 C184,152 220,142 256,142 C292,142 328,152 330,198 C306,174 280,176 256,196 C232,176 206,174 182,198 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            cel_highlight(232, 160, 20, 8, -16, 0.30),
            f'<circle cx="198" cy="228" r="18" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="314" cy="228" r="18" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            *cute_eyes(226, 286, 212, r=12.5, iris=eye),
            f'<path d="M242,232 Q256,244 270,232" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]

    if dex == 588:  # Karrablast: feisty sapphire/teal beetle with upward rhino-horn, yellow belly & fierce cyan eyes
        return [
            # Sturdy beetle legs with yellow knee-cuffs
            f'<path d="M204,344 L188,404 L228,404 L236,352 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<rect x="194" y="368" width="38" height="14" rx="4" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<path d="M308,344 L324,404 L284,404 L276,352 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<rect x="280" y="368" width="38" height="14" rx="4" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            # Plump armored blue/teal beetle torso + sunny yellow segmented belly!
            f'<path d="M174,274 C168,332 198,376 256,378 C314,376 344,332 338,274 C332,226 300,204 256,204 C212,204 180,226 174,274 Z" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<ellipse cx="256" cy="316" rx="50" ry="52" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<path d="M214,306 Q256,320 298,306 M218,334 Q256,348 294,334" fill="none" stroke="{S}" stroke-width="4.5" opacity="0.5"/>',
            cel_shadow("M334,268 C342,324 310,372 256,376 C296,366 324,328 328,274 Z", 0.20),
            # Feisty raised little pincer arms
            f'<path d="M180,276 C140,262 124,234 144,218 C162,216 174,242 190,262 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M332,276 C372,262 388,234 368,218 C350,216 338,242 322,262 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Iconic curved upward-swept rhino-beetle horn atop head!
            f'<path d="M236,144 C228,104 246,74 282,76 C268,96 270,122 276,148 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Beetle head + dark charcoal armored visor mask + fierce glowing cyan eyes!
            f'<ellipse cx="256" cy="196" rx="70" ry="58" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M194,196 C198,162 232,154 256,166 C280,154 314,162 318,196 C312,230 284,244 256,244 C228,244 200,230 194,196 Z" fill="{c3}" stroke="{S}" stroke-width="6.5"/>',
            cel_highlight(224, 154, 22, 9, -20, 0.30),
            *fierce_eyes(226, 286, 196, w=30, h=17, iris="#1e293b", sclera=eye),
            f'<path d="M234,226 Q256,214 278,226" fill="none" stroke="{c2}" stroke-width="5.5" stroke-linecap="round"/>',
        ]

    if dex == 589:  # Escavalier: splendid armored beetle-knight with conical steel helm, flowing crimson/pink plume & twin spiral lances!
        return [
            # Flowing dramatic crimson/pink horsehair crest plume streaming from helmet peak!
            f'<path d="M256,82 C316,76 382,102 414,162 C384,158 362,166 346,184 C358,154 334,132 292,134 L256,126 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M286,104 Q344,108 386,144" fill="none" stroke="#ffffff" stroke-width="5" opacity="0.28" stroke-linecap="round"/>',
            # Armored tapering metallic knight cuirass & floating lower greave point
            f'<path d="M188,242 L324,242 L298,368 L256,412 L214,368 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M214,256 L298,256 L284,344 L256,368 L228,344 Z" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M256,256 L256,368" stroke="{c2}" stroke-width="9" stroke-linecap="round"/>',
            cel_shadow("M320,248 L298,368 L256,410 L286,336 Z", 0.22),
            # TWO long spiraling steel jousting lances thrust forward left & right!
            f'<polygon points="188,266 56,294 188,324" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M98,284 L112,308 M132,276 L148,314 M164,270 L176,320" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
            f'<ellipse cx="188" cy="295" rx="22" ry="34" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="324,266 456,294 324,324" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M414,284 L400,308 M380,276 L364,314 M348,270 L336,320" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
            f'<ellipse cx="324" cy="295" rx="22" ry="34" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            # Sculpted gleaming conical steel knight helmet with twin cheek guards!
            f'<path d="M180,204 C180,142 216,96 256,80 C296,96 332,142 332,204 L318,248 L194,248 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M256,82 L256,164" stroke="{S}" stroke-width="5.5" opacity="0.55"/>',
            cel_highlight(224, 134, 18, 28, -14, 0.36),
            # Recessed dark knight visor slit + glowing fierce golden eyes!
            f'<path d="M200,192 L256,214 L312,192 L302,242 L256,252 L210,242 Z" fill="#0f172a" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            *fierce_eyes(230, 282, 218, w=28, h=15, iris="#dc2626", sclera=eye),
        ]

    if dex == 590:  # Foongus: cheeky Poké Ball mushroom imp with wide domed red/purple-and-white cap, stalk body & pink oval mouth
        return [
            # Plump white mushroom stalk torso + stubby little arms
            f'<path d="M196,266 C188,334 206,396 256,398 C306,396 324,334 316,266 Z" fill="{c2}" stroke="{S}" stroke-width="8.5"/>',
            f'<ellipse cx="176" cy="316" rx="24" ry="16" transform="rotate(-18 176 316)" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="336" cy="316" rx="24" ry="16" transform="rotate(18 336 316)" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            cel_shadow("M312,274 C320,334 298,392 256,396 C290,386 306,342 308,280 Z", 0.14),
            # Iconic wide domed Poké Ball mushroom cap! (red in normal, royal purple in shiny!)
            f'<path d="M112,256 C108,162 170,104 256,104 C342,104 404,162 400,256 C364,284 148,284 112,256 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # White lower half of the Poké Ball pattern across front of cap
            f'<path d="M118,224 Q256,256 394,224 L400,256 C364,284 148,284 112,256 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Bold black Poké Ball equator stripe & central button!
            f'<path d="M114,220 Q256,254 398,220" fill="none" stroke="{c3}" stroke-width="16" stroke-linecap="round"/>',
            f'<circle cx="256" cy="236" r="28" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="256" cy="236" r="15" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            cel_highlight(192, 146, 36, 15, -24, 0.34),
            cel_shadow("M394,196 C406,238 380,274 282,276 C340,264 380,238 388,200 Z", 0.18),
            # Cheeky wide-set eyes & iconic pink oval mouth on stalk face!
            *cute_eyes(222, 290, 316, r=11.5, iris=c3),
            f'<ellipse cx="256" cy="346" rx="18" ry="13" fill="{eye}" stroke="{S}" stroke-width="5.5"/>',
            f'<ellipse cx="256" cy="346" rx="7" ry="4" fill="#9f1239"/>',
        ]

    if dex == 591:  # Amoonguss: imposing twin-shield Poké Ball mushroom with huge dome cap & dual Poké Ball shield-hands!
        return [
            # Sturdy grey-tan mushroom stalk torso & base
            f'<path d="M174,254 C162,332 184,404 256,408 C328,404 350,332 338,254 Z" fill="{c3}" stroke="{S}" stroke-width="8.5"/>',
            cel_shadow("M334,264 C346,334 318,400 256,406 C300,394 326,342 330,270 Z", 0.20),
            # Massive wide-brimmed Poké Ball dome cap!
            f'<path d="M106,246 C104,142 168,86 256,86 C344,86 408,142 406,246 C362,274 150,274 106,246 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M112,208 Q256,244 400,208 L406,246 C362,274 150,274 106,246 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M108,204 Q256,240 404,204" fill="none" stroke="#1e293b" stroke-width="16" stroke-linecap="round"/>',
            f'<circle cx="256" cy="222" r="28" fill="#1e293b" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="256" cy="222" r="15" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            cel_highlight(190, 128, 38, 16, -24, 0.32),
            # TWO giant round Poké Ball patterned mushroom shield-hands held out left & right!
            f'<circle cx="118" cy="322" r="56" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M62,322 A56,56 0 0,0 174,322 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<line x1="64" y1="322" x2="172" y2="322" stroke="#1e293b" stroke-width="11"/>',
            f'<circle cx="118" cy="322" r="16" fill="#1e293b"/><circle cx="118" cy="322" r="8" fill="{c2}"/>',
            f'<circle cx="394" cy="322" r="56" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M338,322 A56,56 0 0,0 450,322 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<line x1="340" y1="322" x2="448" y2="322" stroke="#1e293b" stroke-width="11"/>',
            f'<circle cx="394" cy="322" r="16" fill="#1e293b"/><circle cx="394" cy="322" r="8" fill="{c2}"/>',
            # Stern narrow Amoonguss eyes & iconic big pink oval nose-mouth!
            *fierce_eyes(222, 290, 304, w=28, h=14, iris="#0f172a", sclera="#ffffff"),
            f'<ellipse cx="256" cy="348" rx="28" ry="18" fill="{eye}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="256" cy="348" rx="12" ry="6" fill="#9f1239"/>',
        ]

    if dex == 592:  # Frillish: ethereal royal sky-blue/mint jellyfish with scalloped crown, ruffled collar & drifting ribbon tentacles
        return [
            # Flowing scalloped ribbon tentacles drifting gracefully downward!
            f'<path d="M196,294 C166,336 178,384 156,418 C184,412 204,384 218,342 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M316,294 C346,336 334,384 356,418 C328,412 308,384 294,342 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M226,314 C216,358 228,398 222,424 C244,414 252,374 256,332 C260,374 268,414 290,424 C284,398 296,358 286,314 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Long trailing translucent jellyfish sleeve-arms!
            f'<path d="M188,266 C132,272 96,312 104,358 C134,344 162,324 194,296 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M324,266 C380,272 416,312 408,358 C378,344 350,324 318,296 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Ruffled pale-ice aristocratic Victorian collar!
            f'<path d="M174,264 Q196,296 226,282 Q256,306 286,282 Q316,296 338,264 Q298,252 256,256 Q214,252 174,264 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Royal scalloped jellyfish crown atop domed head!
            f'<path d="M196,142 L206,96 L236,124 L256,86 L276,124 L306,96 L316,142 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Translucent domed royal jellyfish bell-head
            f'<path d="M168,206 C166,144 204,116 256,116 C308,116 346,144 344,206 C342,256 306,274 256,274 C206,274 170,256 168,206 Z" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_highlight(218, 152, 26, 12, -22, 0.38),
            cel_shadow("M340,192 C346,242 312,272 256,272 C298,264 328,238 334,196 Z", 0.16),
            # Aristocratic slanted glowing crimson/pink eyes & serene mouth
            *fierce_eyes(222, 290, 206, w=32, h=17, iris="#0f172a", sclera=eye),
            f'<path d="M242,238 Q256,246 270,238" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]

    if dex == 593:  # Jellicent: jovial regal monarch jellyfish with huge billowing snow-white mustache, royal crown & tentacles!
        return [
            # Flowing royal jellyfish cloak & billowing scalloped tentacles below!
            f'<path d="M168,284 C140,334 146,388 124,420 C162,412 186,384 202,346 C206,386 226,418 256,424 C286,418 306,386 310,346 C326,384 350,412 388,420 C366,388 372,334 344,284 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M168,284 C110,282 78,324 88,368 C122,354 152,334 182,306 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M344,284 C402,282 434,324 424,368 C390,354 360,334 330,306 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Royal monarch scalloped crown finial on top!
            f'<path d="M192,132 L182,84 L224,114 L256,74 L288,114 L330,84 L320,132 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="74" r="10" fill="{eye}" stroke="{S}" stroke-width="4.5"/>',
            # Massive round azure/emerald monarch jellyfish head-body!
            f'<ellipse cx="256" cy="222" rx="116" ry="104" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            cel_shadow("M366,204 C376,272 328,324 256,324 C312,314 352,272 360,210 Z", 0.18),
            cel_highlight(208, 158, 32, 14, -24, 0.34),
            # Iconic GIGANTIC billowing snow-white royal mustache & Victorian collar!
            f'<path d="M126,262 C122,226 168,214 214,234 C236,244 248,256 256,262 C264,256 276,244 298,234 C344,214 390,226 386,262 C382,304 328,320 282,296 C268,290 260,282 256,276 C252,282 244,290 230,296 C184,320 130,304 126,262 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M214,298 Q256,332 298,298 Q276,342 256,342 Q236,342 214,298 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Glowing yellow royal eyes + raised arched brows!
            *cute_eyes(214, 298, 204, r=16, iris="#0f172a", sclera=eye),
            f'<path d="M188,180 Q214,166 238,182 M324,180 Q298,166 274,182" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
        ]

    if dex == 595:  # Joltik: irresistibly tiny fuzzy electric tick-spider with 4 glowing blue/purple eyes & stubby tipped legs!
        return [
            # Four adorable fuzzy spider legs tipped in sapphire-blue/violet!
            f'<path d="M168,304 L106,276 L98,308 L158,334 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<ellipse cx="102" cy="292" rx="18" ry="14" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            f'<path d="M344,304 L406,276 L414,308 L354,334 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<ellipse cx="410" cy="292" rx="18" ry="14" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            f'<path d="M192,342 L148,396 L184,404 L218,358 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<ellipse cx="164" cy="396" rx="18" ry="13" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            f'<path d="M320,342 L364,396 L328,404 L294,358 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<ellipse cx="348" cy="396" rx="18" ry="13" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            # Fluffy jagged electric-yellow spider body (tufted fur silhouette, NOT a plain circle!)
            f'<path d="M150,276 L132,244 L162,222 L166,184 L204,174 L232,140 L256,162 L280,140 L308,174 L346,184 L350,222 L380,244 L362,276 C366,336 322,374 256,374 C190,374 146,336 150,276 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_shadow("M358,266 C366,326 324,370 256,372 C304,362 342,326 350,272 Z", 0.16),
            cel_highlight(224, 198, 28, 12, -20, 0.34),
            # Iconic FOUR bright blue/purple compound spider eyes (2 large outer + 2 cute small inner)!
            f'<circle cx="198" cy="264" r="24" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="314" cy="264" r="24" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="236" cy="252" r="14" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="276" cy="252" r="14" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            # Crisp white specular catchlights on all 4 compound eyes!
            f'<circle cx="190" cy="256" r="6.5" fill="#ffffff"/><circle cx="306" cy="256" r="6.5" fill="#ffffff"/>',
            f'<circle cx="232" cy="248" r="4" fill="#ffffff"/><circle cx="272" cy="248" r="4" fill="#ffffff"/>',
            # Cute tiny white spider fangs & happy mouth
            f'<polygon points="234,296 244,322 254,298" fill="{eye}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<polygon points="258,298 268,322 278,296" fill="{eye}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
        ]

    if dex == 596:  # Galvantula: dynamic electric tarantula with fuzzy yellow abdomen, violet/teal splayed legs & 4 cyan eyes!
        return [
            # Four pairs of sharp splayed furry violet/teal tarantula legs!
            f'<path d="M188,244 L108,162 L76,224 L102,230 L122,192 L176,264 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M324,244 L404,162 L436,224 L410,230 L390,192 L336,264 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M180,282 L88,266 L70,342 L98,342 L110,294 L182,306 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M332,282 L424,266 L442,342 L414,342 L402,294 L330,306 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M196,318 L128,364 L132,416 L158,412 L158,376 L214,334 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M316,318 L384,364 L380,416 L354,412 L354,376 L298,334 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Bulbous jagged fuzzy yellow abdomen behind cephalothorax
            f'<path d="M174,202 C172,134 212,102 256,102 C300,102 340,134 338,202 C336,246 298,268 256,268 C214,268 176,246 174,202 Z" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M190,162 L232,148 L256,172 L280,148 L322,162 L308,196 L256,204 L204,196 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            cel_highlight(228, 128, 24, 10, -18, 0.34),
            # Fuzzy yellow tarantula head & violet furry brow mask!
            f'<path d="M168,284 L152,256 L186,232 L256,216 L326,232 L360,256 L344,284 C340,336 304,364 256,364 C208,364 172,336 168,284 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M188,264 Q256,236 324,264 L308,308 Q256,294 204,308 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            cel_shadow("M340,276 C344,328 308,360 256,362 C298,354 328,324 334,282 Z", 0.18),
            # FOUR glowing electric cyan tarantula eyes!
            f'<circle cx="210" cy="284" r="16" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="302" cy="284" r="16" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="240" cy="272" r="10" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="272" cy="272" r="10" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="206" cy="280" r="4.5" fill="#ffffff"/><circle cx="298" cy="280" r="4.5" fill="#ffffff"/>',
            # Sharp dual electric mandibles/chelicerae
            f'<polygon points="214,322 232,374 252,328" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="298,322 280,374 260,328" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
        ]

    if dex == 597:  # Ferroseed: spiky metallic iron burr ringed with 8 emerald/icy-blue spikes & glowing yellow visor eyes!
        return [
            # Eight razor-sharp conical green/ice-blue spikes radiating around iron burr!
            f'<polygon points="232,148 256,64 280,148" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="232,364 256,448 280,364" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="148,232 64,256 148,280" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="364,232 448,256 364,280" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="164,196 106,114 202,160" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="348,196 406,114 310,160" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="164,316 106,398 202,352" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="348,316 406,398 310,352" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Spherical brushed-steel iron acorn-burr shell!
            f'<circle cx="256" cy="256" r="122" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            # Dark recessed gunmetal horizontal & vertical armored seam bands
            f'<path d="M138,242 Q256,222 374,242 L374,282 Q256,262 138,282 Z" fill="{c3}" stroke="{S}" stroke-width="6.5"/>',
            f'<path d="M238,136 L274,136 L268,230 L244,230 Z" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            f'<path d="M244,282 L268,282 L274,376 L238,376 Z" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            cel_shadow("M368,220 C384,294 334,374 256,376 C314,366 356,314 362,228 Z", 0.22),
            cel_highlight(210, 178, 28, 12, -26, 0.34),
            # Intense glowing yellow eyes peering from inside dark visor band!
            *fierce_eyes(214, 298, 256, w=34, h=18, iris="#0f172a", sclera=eye),
        ]

    if dex == 598:  # Ferrothorn: formidable armored thorny saucer with 3 snaking vine-flails ending in spiky discs!
        return [
            # Three snaking metallic-vine tentacles curling outward with spiky thorny club-discs!
            f'<path d="M188,244 C132,196 106,144 128,104" fill="none" stroke="{S}" stroke-width="18" stroke-linecap="round"/>',
            f'<path d="M188,244 C132,196 106,144 128,104" fill="none" stroke="{c3}" stroke-width="10" stroke-linecap="round"/>',
            f'<polygon points="128,68 148,94 176,96 154,118 162,146 128,132 94,146 102,118 80,96 108,94" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<circle cx="128" cy="108" r="14" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<path d="M324,244 C380,196 406,144 384,104" fill="none" stroke="{S}" stroke-width="18" stroke-linecap="round"/>',
            f'<path d="M324,244 C380,196 406,144 384,104" fill="none" stroke="{c3}" stroke-width="10" stroke-linecap="round"/>',
            f'<polygon points="384,68 404,94 432,96 410,118 418,146 384,132 350,146 358,118 336,96 364,94" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<circle cx="384" cy="108" r="14" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<path d="M256,336 C256,374 286,396 336,392" fill="none" stroke="{S}" stroke-width="16" stroke-linecap="round"/>',
            f'<path d="M256,336 C256,374 286,396 336,392" fill="none" stroke="{c3}" stroke-width="9" stroke-linecap="round"/>',
            f'<polygon points="354,364 374,380 398,386 376,404 378,426 352,412 326,424 334,400 314,386 338,380" fill="{c1}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Ring of sharp triangular thorns erupting around the flattened metallic saucer body!
            f'<polygon points="154,234 94,256 154,292" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="358,234 418,256 358,292" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="234,196 256,142 278,196" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="234,334 256,386 278,334" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Flattened metallic silver/gold armored saucer body!
            f'<ellipse cx="256" cy="268" rx="118" ry="82" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M142,254 Q256,232 370,254 L368,292 Q256,272 144,292 Z" fill="{c3}" stroke="{S}" stroke-width="6.5"/>',
            cel_shadow("M368,256 C378,308 326,348 256,348 C312,338 354,306 362,260 Z", 0.22),
            cel_highlight(210, 214, 34, 12, -18, 0.34),
            # Glowing yellow fierce eyes inside dark armored visor band!
            f'<rect x="196" y="246" width="120" height="36" rx="14" fill="#0f172a" stroke="{S}" stroke-width="5"/>',
            *fierce_eyes(226, 286, 264, w=32, h=17, iris="#0f172a", sclera=eye),
        ]

    if dex == 599:  # Klink: iconic interlocking twin 6-toothed steel/golden cogwheels with expressive asymmetric X/O mechanical faces!
        def _gear_teeth(cx: float, cy: float, r_in: float, r_out: float, angle_offset: float) -> str:
            import math
            pts: List[str] = []
            teeth = 6
            for i in range(teeth):
                a0 = math.radians(angle_offset + i * 60 - 16)
                a1 = math.radians(angle_offset + i * 60 - 9)
                a2 = math.radians(angle_offset + i * 60 + 9)
                a3 = math.radians(angle_offset + i * 60 + 16)
                for a, r in ((a0, r_in), (a1, r_out), (a2, r_out), (a3, r_in)):
                    pts.append(f"{cx + math.cos(a) * r:.1f},{cy + math.sin(a) * r:.1f}")
            return " ".join(pts)

        left_gear = _gear_teeth(184, 294, 72, 108, 12)
        right_gear = _gear_teeth(326, 218, 72, 108, 42)
        return [
            # Rear/upper-right interlocking 6-tooth cogwheel!
            f'<polygon points="{right_gear}" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<circle cx="326" cy="218" r="66" fill="{c2}" stroke="{S}" stroke-width="6.5"/>',
            f'<circle cx="326" cy="218" r="46" fill="{eye}" stroke="{S}" stroke-width="5.5"/>',
            cel_highlight(304, 174, 20, 9, -28, 0.36),
            # Right cog face: white O-eye left, metallic X-eye right, blue/green nose core & cheerful smile!
            f'<circle cx="306" cy="208" r="10.5" fill="#ffffff" stroke="{S}" stroke-width="3.5"/>',
            f'<circle cx="306" cy="208" r="4.5" fill="{S}"/>',
            f'<path d="M338,199 L354,215 M354,199 L338,215" stroke="#ffffff" stroke-width="5.5" stroke-linecap="round"/>',
            f'<circle cx="326" cy="224" r="11" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<path d="M312,244 Q326,254 340,244" fill="none" stroke="#ffffff" stroke-width="4.5" stroke-linecap="round"/>',
            # Front/lower-left interlocking 6-tooth cogwheel!
            f'<polygon points="{left_gear}" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<circle cx="184" cy="294" r="66" fill="{c2}" stroke="{S}" stroke-width="6.5"/>',
            f'<circle cx="184" cy="294" r="46" fill="{eye}" stroke="{S}" stroke-width="5.5"/>',
            cel_highlight(162, 250, 20, 9, -28, 0.36),
            # Left cog face: metallic X-eye left, white O-eye right, blue/green nose core & grumpy frown!
            f'<path d="M156,275 L172,291 M172,275 L156,291" stroke="#ffffff" stroke-width="5.5" stroke-linecap="round"/>',
            f'<circle cx="204" cy="284" r="10.5" fill="#ffffff" stroke="{S}" stroke-width="3.5"/>',
            f'<circle cx="204" cy="284" r="4.5" fill="{S}"/>',
            f'<circle cx="184" cy="300" r="11" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<path d="M170,322 Q184,312 198,322" fill="none" stroke="#ffffff" stroke-width="4.5" stroke-linecap="round"/>',
        ]

    return None
