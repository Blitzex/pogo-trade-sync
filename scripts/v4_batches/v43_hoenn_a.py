"""
High-craft v4.3 cel-shaded SVG upgrades for Hoenn A Pokémon (#252–#318,
skipping #263 Zigzagoon, #264 Linoone [already passing], and #282 Gardevoir [in v43_priority.py]):

  #252 Treecko, #253 Grovyle, #254 Sceptile, #255 Torchic, #256 Combusken,
  #257 Blaziken, #258 Mudkip, #259 Marshtomp, #260 Swampert, #261 Poochyena,
  #262 Mightyena, #265 Wurmple, #266 Silcoon, #267 Beautifly, #268 Cascoon,
  #269 Dustox, #270 Lotad, #271 Lombre, #272 Ludicolo, #273 Seedot,
  #274 Nuzleaf, #275 Shiftry, #276 Taillow, #277 Swellow, #278 Wingull,
  #279 Pelipper, #280 Ralts, #281 Kirlia, #283 Surskit, #284 Masquerain,
  #285 Shroomish, #286 Breloom, #287 Slakoth, #288 Vigoroth, #289 Slaking,
  #290 Nincada, #291 Ninjask, #292 Shedinja, #293 Whismur, #294 Loudred,
  #295 Exploud, #296 Makuhita, #297 Hariyama, #298 Azurill, #299 Nosepass,
  #300 Skitty, #301 Delcatty, #302 Sableye, #303 Mawile, #304 Aron,
  #305 Lairon, #306 Aggron, #307 Meditite, #308 Medicham, #309 Electrike,
  #310 Manectric, #311 Plusle, #312 Minun, #313 Volbeat, #314 Illumise,
  #315 Roselia, #316 Gulpin, #317 Swalot, #318 Carvanha.

Every species satisfies SVG_QUALITY_RULES.md: >= 14 anatomical primitives,
>= 4 curved paths/polygons, cel-shading shadows + specular highlights,
expressive species-accurate eyes, and verified authentic Normal & Shiny palettes.
"""
from __future__ import annotations

from typing import Dict, List
from v4_batches.svg_primitives import OUTLINE, cel_highlight, cel_shadow, cute_eyes, fierce_eyes, dot_eyes

# Verified authentic Normal ("np") and Shiny ("sp") 5-tuples: (bg, c1, c2, c3, eye)
V43_PALETTE_OVERRIDES_HOENN_A: Dict[int, dict] = {
    252: {"curated": True, "np": ("#1d3a22", "#52c967", "#ef4444", "#15803d", "#facc15"), "sp": ("#143838", "#2dd4bf", "#f97316", "#dc2626", "#facc15")},
    253: {"curated": True, "np": ("#1a3820", "#22c55e", "#ef4444", "#86efac", "#facc15"), "sp": ("#143838", "#14b8a6", "#f97316", "#ef4444", "#fde047")},
    254: {"curated": True, "np": ("#163820", "#16a34a", "#ef4444", "#facc15", "#fde047"), "sp": ("#123838", "#0d9488", "#dc2626", "#f59e0b", "#fde047")},
    255: {"curated": True, "np": ("#3d2414", "#f97316", "#facc15", "#fde68a", "#1e293b"), "sp": ("#3a3114", "#facc15", "#f97316", "#fed7aa", "#1e293b")},
    256: {"curated": True, "np": ("#3d2214", "#f97316", "#facc15", "#dc2626", "#1e293b"), "sp": ("#3d1d16", "#ea580c", "#fde047", "#b91c1c", "#1e293b")},
    257: {"curated": True, "np": ("#3d1a18", "#dc2626", "#fef3c7", "#facc15", "#38bdf8"), "sp": ("#381418", "#991b1b", "#fef9c3", "#facc15", "#38bdf8")},
    258: {"curated": True, "np": ("#162f42", "#38bdf8", "#f97316", "#bae6fd", "#1e293b"), "sp": ("#2e1e3d", "#a855f7", "#f97316", "#e9d5ff", "#1e293b")},
    259: {"curated": True, "np": ("#162c42", "#38bdf8", "#f97316", "#1e293b", "#e0f2fe"), "sp": ("#2c1e3d", "#a855f7", "#f97316", "#1e293b", "#f3e8ff")},
    260: {"curated": True, "np": ("#152842", "#2563eb", "#f97316", "#1e293b", "#f59e0b"), "sp": ("#2a1c3d", "#9333ea", "#f97316", "#1e293b", "#fbbf24")},
    261: {"curated": True, "np": ("#24262e", "#94a3b8", "#1e293b", "#f43f5e", "#facc15"), "sp": ("#3a3016", "#eab308", "#78350f", "#f43f5e", "#38bdf8")},
    262: {"curated": True, "np": ("#1e2028", "#64748b", "#1e293b", "#dc2626", "#facc15"), "sp": ("#382c16", "#d97706", "#78350f", "#ef4444", "#38bdf8")},
    265: {"curated": True, "np": ("#3d1c22", "#ef4444", "#fef3c7", "#facc15", "#1e293b"), "sp": ("#2e1c3d", "#a855f7", "#fef3c7", "#facc15", "#1e293b")},
    266: {"curated": True, "np": ("#2c2e38", "#f8fafc", "#cbd5e1", "#e2e8f0", "#dc2626"), "sp": ("#363420", "#fef08a", "#eab308", "#fde047", "#dc2626")},
    267: {"curated": True, "np": ("#382d16", "#facc15", "#ef4444", "#38bdf8", "#334155"), "sp": ("#3b2818", "#fde047", "#f97316", "#ec4899", "#581c87")},
    268: {"curated": True, "np": ("#2e1e3d", "#c084fc", "#9333ea", "#e9d5ff", "#dc2626"), "sp": ("#1e3a20", "#4ade80", "#16a34a", "#bbf7d0", "#dc2626")},
    269: {"curated": True, "np": ("#263820", "#4ade80", "#ef4444", "#facc15", "#9333ea"), "sp": ("#383018", "#ca8a04", "#f97316", "#fde047", "#a855f7")},
    270: {"curated": True, "np": ("#1c3824", "#22c55e", "#2563eb", "#facc15", "#1e293b"), "sp": ("#1c3834", "#14b8a6", "#5b21b6", "#facc15", "#1e293b")},
    271: {"curated": True, "np": ("#1c3822", "#14b8a6", "#22c55e", "#ef4444", "#1e293b"), "sp": ("#26243d", "#0f766e", "#4ade80", "#ef4444", "#7c3aed")},
    272: {"curated": True, "np": ("#26381c", "#facc15", "#22c55e", "#78350f", "#f97316"), "sp": ("#1a3832", "#fde047", "#14b8a6", "#1e3a8a", "#f97316")},
    273: {"curated": True, "np": ("#332518", "#9a5b32", "#d6c3a5", "#5c3317", "#facc15"), "sp": ("#3d1f18", "#b91c1c", "#cbd5e1", "#7f1d1d", "#facc15")},
    274: {"curated": True, "np": ("#332518", "#b87943", "#22c55e", "#fef3c7", "#facc15"), "sp": ("#3d1f18", "#dc2626", "#22c55e", "#fef3c7", "#facc15")},
    275: {"curated": True, "np": ("#2e241b", "#8c522c", "#f8fafc", "#22c55e", "#facc15"), "sp": ("#3d1e1c", "#dc2626", "#f8fafc", "#22c55e", "#fde047")},
    276: {"curated": True, "np": ("#182640", "#1e3a8a", "#dc2626", "#f8fafc", "#facc15"), "sp": ("#1b3824", "#16a34a", "#f97316", "#f8fafc", "#facc15")},
    277: {"curated": True, "np": ("#172540", "#1e3a8a", "#dc2626", "#f8fafc", "#facc15"), "sp": ("#1a3822", "#16a34a", "#ea580c", "#f8fafc", "#fde047")},
    278: {"curated": True, "np": ("#182f42", "#f8fafc", "#38bdf8", "#facc15", "#1e293b"), "sp": ("#1c3824", "#f8fafc", "#22c55e", "#facc15", "#1e293b")},
    279: {"curated": True, "np": ("#1a2e42", "#f8fafc", "#facc15", "#38bdf8", "#1e293b"), "sp": ("#1c3824", "#f8fafc", "#facc15", "#22c55e", "#1e293b")},
    280: {"curated": True, "np": ("#1c3a24", "#f8fafc", "#4ade80", "#ef4444", "#dc2626"), "sp": ("#162f42", "#f8fafc", "#38bdf8", "#f97316", "#f97316")},
    281: {"curated": True, "np": ("#1c3a24", "#f8fafc", "#4ade80", "#ef4444", "#dc2626"), "sp": ("#162f42", "#f8fafc", "#38bdf8", "#f97316", "#f97316")},
    283: {"curated": True, "np": ("#162f42", "#38bdf8", "#facc15", "#f472b6", "#1e293b"), "sp": ("#1f202c", "#334155", "#facc15", "#f472b6", "#1e293b")},
    284: {"curated": True, "np": ("#22283a", "#93c5fd", "#f97316", "#1e293b", "#f8fafc"), "sp": ("#1c3824", "#4ade80", "#f97316", "#1e293b", "#fef9c3")},
    285: {"curated": True, "np": ("#28381c", "#fef3c7", "#22c55e", "#15803d", "#1e293b"), "sp": ("#3d2018", "#fef3c7", "#f97316", "#c2410c", "#1e293b")},
    286: {"curated": True, "np": ("#1d3a20", "#22c55e", "#fef3c7", "#15803d", "#dc2626"), "sp": ("#3d1d18", "#ef4444", "#fef3c7", "#f97316", "#facc15")},
    287: {"curated": True, "np": ("#36291c", "#d9b382", "#78350f", "#f472b6", "#1e293b"), "sp": ("#3b2232", "#f9a8d4", "#7e22ce", "#ec4899", "#1e293b")},
    288: {"curated": True, "np": ("#332422", "#f8fafc", "#dc2626", "#9a5b32", "#1e293b"), "sp": ("#38281c", "#fef3c7", "#f97316", "#b45309", "#1e293b")},
    289: {"curated": True, "np": ("#33261c", "#b88456", "#fef3c7", "#f472b6", "#78350f"), "sp": ("#36281c", "#c49a6c", "#fef9c3", "#f97316", "#9a3412")},
    290: {"curated": True, "np": ("#283424", "#e2e8f0", "#84cc16", "#78350f", "#1e293b"), "sp": ("#383018", "#fef08a", "#eab308", "#78350f", "#1e293b")},
    291: {"curated": True, "np": ("#382e14", "#1e293b", "#facc15", "#e0f2fe", "#dc2626"), "sp": ("#382614", "#92400e", "#fde047", "#e0f2fe", "#dc2626")},
    292: {"curated": True, "np": ("#382c1c", "#d9a86c", "#f8fafc", "#facc15", "#1e293b"), "sp": ("#38321c", "#facc15", "#f8fafc", "#fef08a", "#1e293b")},
    293: {"curated": True, "np": ("#3d2434", "#f9a8d4", "#facc15", "#f472b6", "#1e293b"), "sp": ("#382236", "#f472b6", "#4ade80", "#db2777", "#1e293b")},
    294: {"curated": True, "np": ("#242442", "#6366f1", "#facc15", "#f472b6", "#1e293b"), "sp": ("#2e1e42", "#9333ea", "#facc15", "#4ade80", "#1e293b")},
    295: {"curated": True, "np": ("#242042", "#6366f1", "#facc15", "#dc2626", "#ef4444"), "sp": ("#2b1d42", "#9333ea", "#facc15", "#ec4899", "#f43f5e")},
    296: {"curated": True, "np": ("#3a3014", "#facc15", "#1e293b", "#ef4444", "#0f172a"), "sp": ("#382418", "#facc15", "#dc2626", "#f97316", "#0f172a")},
    297: {"curated": True, "np": ("#36281c", "#fed7aa", "#1e3a8a", "#facc15", "#f97316"), "sp": ("#2e1e3d", "#fed7aa", "#7e22ce", "#facc15", "#ec4899")},
    298: {"curated": True, "np": ("#162a45", "#3b82f6", "#f8fafc", "#f472b6", "#1e293b"), "sp": ("#1e3a22", "#22c55e", "#f8fafc", "#f472b6", "#1e293b")},
    299: {"curated": True, "np": ("#1e2942", "#60a5fa", "#dc2626", "#334155", "#1e293b"), "sp": ("#3a3014", "#facc15", "#dc2626", "#a16207", "#1e293b")},
    300: {"curated": True, "np": ("#3d2433", "#f472b6", "#fef3c7", "#facc15", "#1e293b"), "sp": ("#3d241c", "#fb7185", "#fef3c7", "#facc15", "#1e293b")},
    301: {"curated": True, "np": ("#2e1e3d", "#a855f7", "#fef3c7", "#c084fc", "#1e293b"), "sp": ("#3d1e24", "#e11d48", "#fef3c7", "#fb7185", "#1e293b")},
    302: {"curated": True, "np": ("#271b3d", "#7c3aed", "#38bdf8", "#dc2626", "#e0f2fe"), "sp": ("#3a3014", "#eab308", "#4ade80", "#dc2626", "#dcfce7")},
    303: {"curated": True, "np": ("#24242c", "#1e293b", "#fef08a", "#dc2626", "#ef4444"), "sp": ("#2e1e38", "#7c3aed", "#fef08a", "#ec4899", "#f43f5e")},
    304: {"curated": True, "np": ("#242933", "#cbd5e1", "#334155", "#38bdf8", "#0ea5e9"), "sp": ("#2c242e", "#cbd5e1", "#334155", "#ef4444", "#dc2626")},
    305: {"curated": True, "np": ("#242933", "#cbd5e1", "#475569", "#38bdf8", "#0ea5e9"), "sp": ("#1a3338", "#94a3b8", "#0f766e", "#ef4444", "#dc2626")},
    306: {"curated": True, "np": ("#202630", "#cbd5e1", "#334155", "#94a3b8", "#38bdf8"), "sp": ("#143636", "#99f6e4", "#0f766e", "#5eead4", "#dc2626")},
    307: {"curated": True, "np": ("#162c42", "#38bdf8", "#f8fafc", "#0284c7", "#1e293b"), "sp": ("#3d1c26", "#ef4444", "#f8fafc", "#b91c1c", "#1e293b")},
    308: {"curated": True, "np": ("#3d1e2e", "#ec4899", "#cbd5e1", "#facc15", "#1e293b"), "sp": ("#162a45", "#3b82f6", "#cbd5e1", "#facc15", "#1e293b")},
    309: {"curated": True, "np": ("#1d3822", "#22c55e", "#facc15", "#15803d", "#dc2626"), "sp": ("#162c45", "#38bdf8", "#facc15", "#0284c7", "#dc2626")},
    310: {"curated": True, "np": ("#182a45", "#38bdf8", "#facc15", "#1d4ed8", "#dc2626"), "sp": ("#1c1e26", "#1e293b", "#facc15", "#334155", "#dc2626")},
    311: {"curated": True, "np": ("#3d241c", "#fef3c7", "#ef4444", "#dc2626", "#1e293b"), "sp": ("#3d1c1c", "#fde68a", "#b91c1c", "#7f1d1d", "#1e293b")},
    312: {"curated": True, "np": ("#182e42", "#fef3c7", "#38bdf8", "#0284c7", "#1e293b"), "sp": ("#1c3822", "#fef3c7", "#4ade80", "#16a34a", "#1e293b")},
    313: {"curated": True, "np": ("#242438", "#334155", "#ef4444", "#facc15", "#e0f2fe"), "sp": ("#2e1e3d", "#6b21a8", "#f97316", "#facc15", "#e0f2fe")},
    314: {"curated": True, "np": ("#2b1e3d", "#6366f1", "#f472b6", "#facc15", "#e0f2fe"), "sp": ("#382038", "#a855f7", "#fde047", "#facc15", "#e0f2fe")},
    315: {"curated": True, "np": ("#1c3822", "#22c55e", "#dc2626", "#2563eb", "#facc15"), "sp": ("#243822", "#4ade80", "#1e293b", "#a855f7", "#facc15")},
    316: {"curated": True, "np": ("#1d3a22", "#4ade80", "#1e293b", "#facc15", "#0f172a"), "sp": ("#162f42", "#38bdf8", "#1e293b", "#facc15", "#0f172a")},
    317: {"curated": True, "np": ("#2c1c3d", "#9333ea", "#1e293b", "#facc15", "#dc2626"), "sp": ("#162c45", "#38bdf8", "#1e293b", "#facc15", "#dc2626")},
    318: {"curated": True, "np": ("#3d1c24", "#2563eb", "#dc2626", "#facc15", "#f8fafc"), "sp": ("#1d3822", "#22c55e", "#06b6d4", "#facc15", "#f8fafc")},
}


def build_v43_hoenn_a_body(dex: int, c1: str, c2: str, c3: str, eye: str) -> List[str] | None:
    S = OUTLINE
    s: List[str] = []

    if dex == 252:  # Treecko: wood gecko with giant forked bulbous leaf-tail, red belly, yellow slit eyes
        s += [
            # Iconic bulbous forked tail sweeping right (dark green normal / crimson shiny!)
            f'<path d="M294,344 C354,352 424,312 436,246 C444,202 406,184 378,208 C362,188 326,208 326,256 C326,294 312,318 286,324 Z" '
            f'fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M378,208 C366,248 354,284 326,312" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
            cel_highlight(404, 232, 16, 8, -32, 0.25),
            # Gecko feet with sticky round toe pads
            f'<path d="M196,368 L178,402 L156,406 M178,402 L188,414 M178,402 L208,406" fill="none" stroke="{S}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M196,368 L178,402 L156,406 M178,402 L188,414 M178,402 L208,406" fill="none" stroke="{c1}" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M276,368 L294,402 L316,406 M294,402 L284,414 M294,402 L264,406" fill="none" stroke="{S}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M276,368 L294,402 L316,406 M294,402 L284,414 M294,402 L264,406" fill="none" stroke="{c1}" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"/>',
            # Slender gecko torso + crimson belly & throat band
            f'<path d="M196,262 C180,312 186,366 216,380 L264,380 C294,366 296,312 280,262 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M206,274 C202,324 210,368 240,376 C270,368 274,324 270,274 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M192,312 Q240,322 286,312" fill="none" stroke="{c1}" stroke-width="10" stroke-linecap="round"/>',
            f'<path d="M192,312 Q240,322 286,312" fill="none" stroke="{S}" stroke-width="4" stroke-linecap="round"/>',
            cel_shadow("M278,268 C294,314 290,364 260,378 C276,362 282,316 270,270 Z", 0.18),
            # Nimble gecko arms with 3-fingered pads
            f'<path d="M198,280 C162,278 144,296 140,320" fill="none" stroke="{S}" stroke-width="16" stroke-linecap="round"/>',
            f'<path d="M198,280 C162,278 144,296 140,320" fill="none" stroke="{c1}" stroke-width="8" stroke-linecap="round"/>',
            f'<circle cx="136" cy="322" r="8" fill="{c1}" stroke="{S}" stroke-width="4"/>',
            f'<path d="M278,280 C306,282 320,298 318,320" fill="none" stroke="{S}" stroke-width="16" stroke-linecap="round"/>',
            f'<path d="M278,280 C306,282 320,298 318,320" fill="none" stroke="{c1}" stroke-width="8" stroke-linecap="round"/>',
            # Sculpted angular gecko head + brow ridge + red chin
            f'<path d="M160,206 C154,154 196,120 242,126 C288,120 326,154 316,208 C312,244 278,266 238,266 C196,266 164,244 160,206 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M198,250 Q238,268 278,250 Q262,268 238,270 Q214,268 198,250 Z" fill="{c2}"/>',
            cel_highlight(212, 152, 26, 11, -20, 0.28),
            # Large golden gecko eyes with cool vertical slit pupils
            f'<ellipse cx="204" cy="196" rx="22" ry="26" fill="{eye}" stroke="{S}" stroke-width="5.5"/>',
            f'<ellipse cx="272" cy="196" rx="22" ry="26" fill="{eye}" stroke="{S}" stroke-width="5.5"/>',
            f'<ellipse cx="206" cy="198" rx="6" ry="18" fill="{S}"/>',
            f'<ellipse cx="270" cy="198" rx="6" ry="18" fill="{S}"/>',
            f'<circle cx="196" cy="184" r="5" fill="#ffffff"/>',
            f'<circle cx="262" cy="184" r="5" fill="#ffffff"/>',
            # Confident smirk
            f'<path d="M198,236 Q238,250 282,232" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 253:  # Grovyle: sleek raptor-gecko with sweeping head-leaf plume, wrist leaf blades & twin leaf tail
        s += [
            # Twin forked leaf tail sweeping right
            f'<path d="M290,342 C354,328 408,284 434,232 C402,248 378,266 364,282 C394,274 426,274 446,288 C406,334 344,364 286,358 Z" '
            f'fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Long sweeping dramatic head-leaf crest arching back right
            f'<path d="M242,134 C296,82 374,80 426,118 C374,126 326,144 282,174 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M266,148 Q334,114 398,118" fill="none" stroke="{S}" stroke-width="4" opacity="0.55" stroke-linecap="round"/>',
            # Muscular crouching raptor legs + sharp toes
            f'<path d="M204,344 C172,358 164,394 176,412 L212,412 L214,376 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M276,344 C308,358 318,394 304,412 L268,412 L268,376 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Sleek torso + crimson belly & waist stripe
            f'<path d="M194,248 C184,296 196,354 240,368 C284,354 296,296 284,248 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M208,260 C206,304 216,352 240,362 C264,352 272,304 270,260 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M194,298 Q240,310 284,298" fill="none" stroke="{c1}" stroke-width="11"/>',
            f'<path d="M194,298 Q240,310 284,298" fill="none" stroke="{S}" stroke-width="4"/>',
            cel_shadow("M280,254 C294,298 286,346 254,364 C272,344 278,300 272,256 Z", 0.20),
            # Left arm + triple wrist leaf-blades!
            f'<path d="M198,266 C160,266 136,288 122,306" fill="none" stroke="{S}" stroke-width="17" stroke-linecap="round"/>',
            f'<path d="M198,266 C160,266 136,288 122,306" fill="none" stroke="{c1}" stroke-width="9" stroke-linecap="round"/>',
            f'<path d="M148,286 L82,252 L116,296 L74,310 L132,314 Z" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Right arm + triple wrist leaf-blades!
            f'<path d="M280,266 C318,264 344,284 358,304" fill="none" stroke="{S}" stroke-width="17" stroke-linecap="round"/>',
            f'<path d="M280,266 C318,264 344,284 358,304" fill="none" stroke="{c1}" stroke-width="9" stroke-linecap="round"/>',
            f'<path d="M332,286 L396,252 L364,296 L402,312 L346,314 Z" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Sharp raptor-gecko head + crimson jaw + fierce yellow eyes
            f'<path d="M168,200 C166,154 202,126 242,130 C284,134 304,166 296,208 C288,242 256,258 220,256 C182,254 168,232 168,200 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M180,224 Q218,246 266,238 Q242,258 210,256 Q186,248 180,224 Z" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            cel_highlight(214, 152, 24, 10, -20, 0.28),
            *fierce_eyes(202, 260, 192, w=32, h=19, iris="#dc2626", sclera=eye),
            f'<path d="M186,226 Q220,236 262,224" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 254:  # Sceptile: forest dragon-gecko with huge pine-tree tail, yellow back seed orbs, wrist leaf-blades
        s += [
            # Massive jagged pine-tree tail fanning dramatically behind right!
            f'<path d="M284,336 L342,274 L322,262 L390,192 L366,184 L434,116 L438,196 L414,202 L448,266 L404,274 L424,334 L344,358 L280,362 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M312,332 L416,162" fill="none" stroke="{S}" stroke-width="5" opacity="0.45" stroke-linecap="round"/>',
            # Glowing yellow seed orbs on upper back!
            f'<circle cx="298" cy="240" r="14" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="316" cy="268" r="13" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="294" cy="236" r="4" fill="#ffffff" opacity="0.7"/>',
            # Muscular dino legs + white claws
            f'<path d="M188,334 C156,352 152,392 170,412 L214,412 L216,368 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M268,334 C298,352 304,392 286,412 L244,412 L244,368 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Powerful dragon-gecko torso + crimson belly & yellow waist sash
            f'<path d="M180,236 C168,292 182,356 228,370 C276,356 290,292 276,236 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M196,248 C192,298 202,350 228,362 C254,350 264,298 260,248 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M180,296 Q228,312 276,296" fill="none" stroke="{c3}" stroke-width="12" stroke-linecap="round"/>',
            f'<path d="M180,296 Q228,312 276,296" fill="none" stroke="{S}" stroke-width="4" stroke-linecap="round"/>',
            cel_shadow("M272,242 C288,294 278,348 242,366 C262,346 270,296 264,244 Z", 0.20),
            # Muscular arms + twin jagged green wrist leaf-blades
            f'<path d="M186,254 C146,260 124,282 114,308" fill="none" stroke="{S}" stroke-width="19" stroke-linecap="round"/>',
            f'<path d="M186,254 C146,260 124,282 114,308" fill="none" stroke="{c1}" stroke-width="11" stroke-linecap="round"/>',
            f'<path d="M138,274 L68,244 L106,292 L62,316 L128,314 Z" fill="#4ade80" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M270,254 C308,262 328,284 336,308" fill="none" stroke="{S}" stroke-width="19" stroke-linecap="round"/>',
            f'<path d="M270,254 C308,262 328,284 336,308" fill="none" stroke="{c1}" stroke-width="11" stroke-linecap="round"/>',
            f'<path d="M318,274 L388,246 L350,294 L392,316 L326,314 Z" fill="#4ade80" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Swept dual head-crests + sculpted reptile snout + fierce yellow eyes
            f'<path d="M214,132 L176,94 L228,118 L266,90 L264,138 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M164,192 C164,146 196,120 232,126 C272,130 294,160 286,204 C276,238 246,252 212,248 C178,244 164,222 164,192 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M178,220 Q222,246 270,224 Q252,250 220,250 Q190,246 178,220 Z" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            cel_highlight(206, 146, 22, 9, -20, 0.28),
            *fierce_eyes(196, 254, 186, w=32, h=19, iris="#dc2626", sclera=eye),
            f'<path d="M180,218 Q222,232 268,216" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 255:  # Torchic: plump fire chick with 3-plume flame crest, yellow neck-ruff, stubby wings & feet
        s += [
            # Cute bird feet
            f'<path d="M218,376 L210,410 M210,410 L188,412 M210,410 L214,420 M210,410 L232,412" fill="none" stroke="{S}" stroke-width="12" stroke-linecap="round"/>',
            f'<path d="M218,376 L210,410 M210,410 L188,412 M210,410 L214,420 M210,410 L232,412" fill="none" stroke="{c3}" stroke-width="5.5" stroke-linecap="round"/>',
            f'<path d="M294,376 L302,410 M302,410 L280,412 M302,410 L298,420 M302,410 L324,412" fill="none" stroke="{S}" stroke-width="12" stroke-linecap="round"/>',
            f'<path d="M294,376 L302,410 M302,410 L280,412 M302,410 L298,420 M302,410 L324,412" fill="none" stroke="{c3}" stroke-width="5.5" stroke-linecap="round"/>',
            # Small chick wing tufts
            f'<path d="M184,306 C148,298 144,334 176,348 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M328,306 C364,298 368,334 336,348 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Round plump chick torso
            f'<ellipse cx="256" cy="322" rx="74" ry="66" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            cel_shadow("M324,298 C334,344 304,386 256,388 C292,378 314,348 316,304 Z", 0.18),
            # Fluffy scalloped yellow neck-ruff collar!
            f'<path d="M182,280 Q198,318 226,294 Q256,326 286,294 Q314,318 330,280 Q306,258 256,262 Q206,258 182,280 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Iconic 3-plume flame crest on top of head!
            f'<path d="M236,142 C214,104 224,78 244,98 C246,66 266,64 268,98 C288,78 298,104 276,142 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Big round adorable chick head
            f'<circle cx="256" cy="204" r="74" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            cel_highlight(228, 162, 26, 12, -24, 0.30),
            cel_shadow("M324,186 C332,232 300,274 256,278 C292,268 314,236 316,192 Z", 0.16),
            # Big shiny anime chick eyes + cute triangular beak
            *cute_eyes(220, 292, 204, r=14, iris=eye, blush="#f43f5e"),
            f'<polygon points="244,218 268,218 256,244" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<line x1="246" y1="226" x2="266" y2="226" stroke="{S}" stroke-width="3.5"/>',
        ]
        return s

    if dex == 256:  # Combusken: martial-arts fire rooster with swept crest, flame shoulder-ruff, kicking stance
        s += [
            # Tail feathers jutting behind
            f'<polygon points="184,332 126,304 150,346 122,368 192,364" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Muscular kicking chicken legs with red-orange feathered thighs + taloned feet
            f'<path d="M220,346 C194,358 188,392 198,414 L232,414 L234,368 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M286,342 C328,342 364,362 376,390 L342,402 L308,370 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Upright fighter body + fluffy yellow flame-collar chest
            f'<path d="M204,246 C190,296 202,354 252,364 C302,354 310,296 294,246 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M196,248 Q220,298 252,276 Q284,298 304,248 Q276,226 252,232 Q226,226 196,248 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            cel_shadow("M292,262 C306,304 294,350 258,362 C278,346 286,308 282,268 Z", 0.18),
            # Clawed martial-arts arms
            f'<path d="M204,264 C164,262 138,278 128,298" fill="none" stroke="{S}" stroke-width="18" stroke-linecap="round"/>',
            f'<path d="M204,264 C164,262 138,278 128,298" fill="none" stroke="{c1}" stroke-width="10" stroke-linecap="round"/>',
            f'<polygon points="128,296 106,290 120,312 104,322 134,316" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<path d="M296,264 C332,256 356,240 374,226" fill="none" stroke="{S}" stroke-width="18" stroke-linecap="round"/>',
            f'<path d="M296,264 C332,256 356,240 374,226" fill="none" stroke="{c1}" stroke-width="10" stroke-linecap="round"/>',
            f'<polygon points="374,226 396,214 384,238 400,244 370,244" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            # Swept rooster head-crest (3 tall prongs)
            f'<path d="M230,148 L208,82 L248,128 L268,72 L278,128 L306,96 L286,154 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Fierce rooster head + sharp beak
            f'<circle cx="252" cy="192" r="56" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M204,196 Q252,174 300,196 Q298,236 252,246 Q206,236 204,196 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            cel_highlight(232, 158, 20, 9, -22, 0.28),
            *fierce_eyes(224, 280, 186, w=28, h=17, iris=eye, sclera="#ffffff"),
            f'<polygon points="236,204 268,204 252,236" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 257:  # Blaziken: martial-arts fire hawk-fighter with huge V-crest, cream flowing mane, flame wrist cuffs
        s += [
            # Flowing cream feathered mane billowing behind shoulders!
            f'<path d="M188,162 C136,192 122,258 148,312 L196,296 L316,296 L364,312 C390,258 376,192 324,162 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Powerful red-and-yellow flared martial-arts legs!
            f'<path d="M214,322 L176,408 L224,412 L242,350 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M298,322 L336,408 L288,412 L270,350 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M174,386 L196,368 L218,388 L228,410 L170,410 Z" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M338,386 L316,368 L294,388 L284,410 L342,410 Z" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Muscular crimson torso + V-shaped cream chest-plume
            f'<path d="M206,232 L306,232 L294,334 L218,334 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="218,236 294,236 256,312" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            cel_shadow("M296,240 L306,240 L294,330 L274,330 Z", 0.20),
            # Dynamic martial-arts arms with blazing yellow wrist-cuffs!
            f'<path d="M206,248 L138,274 L112,248" fill="none" stroke="{S}" stroke-width="20" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M206,248 L138,274 L112,248" fill="none" stroke="{c1}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<polygon points="104,232 132,240 124,268 94,254" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<path d="M306,248 L374,274 L400,248" fill="none" stroke="{S}" stroke-width="20" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M306,248 L374,274 L400,248" fill="none" stroke="{c1}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<polygon points="408,232 380,240 388,268 418,254" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Iconic tall sweeping yellow V-crest horns!
            f'<path d="M242,144 L194,68 L256,126 L318,68 L270,144 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Sculpted crimson hawk head + cream cheek-feathers + cyan fierce eyes + yellow beak
            f'<path d="M204,178 C202,138 228,122 256,122 C284,122 310,138 308,178 C306,214 282,232 256,232 C230,232 206,214 204,178 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M198,174 L172,216 L216,210 Z M314,174 L340,216 L296,210 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            *fierce_eyes(230, 282, 174, w=28, h=16, iris=eye, sclera="#ffffff"),
            f'<polygon points="242,190 270,190 256,222" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 258:  # Mudkip: iconic mud-fish axolotl with tall head-fin, star-spiked orange cheeks & big paddle tail
        s += [
            # Large translucent pale-blue caudal tail fin fanning up right!
            f'<path d="M312,334 C372,336 426,282 414,228 C392,226 376,240 364,256 C356,232 332,248 322,286 C316,304 306,314 294,316 Z" '
            f'fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M324,312 L396,256 M326,324 L394,292" stroke="{S}" stroke-width="4" opacity="0.4" stroke-linecap="round"/>',
            # Four sturdy quadrupedal mud-fish legs
            f'<ellipse cx="182" cy="382" rx="24" ry="20" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            f'<ellipse cx="232" cy="390" rx="24" ry="20" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            f'<ellipse cx="292" cy="384" rx="24" ry="20" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            # Compact quadruped torso + pale underside
            f'<ellipse cx="250" cy="336" rx="76" ry="52" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="242" cy="356" rx="54" ry="26" fill="{c3}"/>',
            cel_shadow("M320,318 C326,356 296,384 250,386 C284,376 308,354 312,322 Z", 0.18),
            # Iconic tall curved dorsal head-fin crest!
            f'<path d="M214,162 C206,104 242,72 264,86 C272,114 268,144 264,162 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_highlight(238, 114, 12, 6, -35, 0.30),
            # Big rounded Mudkip head + pale jaw
            f'<ellipse cx="238" cy="224" rx="84" ry="68" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M174,244 Q238,274 302,244 C296,276 268,292 238,292 C208,292 180,276 174,244 Z" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            cel_highlight(210, 184, 28, 12, -20, 0.30),
            # Signature 3-spiked orange cheek gills on both sides!
            f'<polygon points="164,218 112,196 144,228 106,244 148,246 124,274 176,256" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<polygon points="312,218 364,196 332,228 370,244 328,246 352,274 300,256" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Cute dark bead eyes + cheerful wide smile!
            *dot_eyes(202, 274, 214, r=10, color=eye),
            f'<path d="M204,246 Q238,266 272,246" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 259:  # Marshtomp: bipedal mud-skipper with dark dorsal head fins, orange cheek gills & rudder tail
        s += [
            # Tall dark rudder tail fin behind
            f'<path d="M308,334 C368,326 420,272 410,206 C384,216 362,240 344,272 L302,312 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Thick bipedal legs + webbed toes
            f'<path d="M204,358 C184,378 182,408 206,414 L238,414 L238,370 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M300,358 C320,378 322,408 298,414 L266,414 L266,370 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Sturdy torso + pale belly + orange belly spots
            f'<ellipse cx="252" cy="316" rx="76" ry="74" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="252" cy="332" rx="48" ry="50" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            cel_shadow("M322,286 C330,336 298,382 252,388 C288,376 312,342 314,292 Z", 0.18),
            # Muscular mud-arms raised cheerfully
            f'<path d="M188,284 C148,280 124,302 128,330 C138,344 166,342 186,322 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M316,284 C356,280 380,302 376,330 C366,344 338,342 318,322 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Tall dark-navy dorsal head-fin crest!
            f'<path d="M236,144 C228,84 268,66 286,98 C290,124 282,146 276,154 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Wide smiling Marshtomp head + pale lower jaw
            f'<ellipse cx="252" cy="204" rx="78" ry="62" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M190,224 Q252,256 314,224 C306,256 280,268 252,268 C224,268 198,256 190,224 Z" fill="{eye}" stroke="{S}" stroke-width="5"/>',
            cel_highlight(224, 166, 26, 10, -20, 0.28),
            # 3-prong orange cheek gills!
            f'<polygon points="182,196 132,178 164,208 128,224 168,226 146,250 194,234" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="322,196 372,178 340,208 376,224 336,226 358,250 310,234" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            *cute_eyes(222, 282, 194, r=12, iris="#1e293b"),
            f'<path d="M214,226 Q252,248 290,226" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
        ]
        return s

    if dex == 260:  # Swampert: hulking mud-fish juggernaut with twin dark head-crests, orange arm-pods & giant fan tail
        s += [
            # Colossal dark fan tail spreading behind!
            f'<path d="M318,324 C384,306 442,248 432,184 C394,196 364,224 338,266 L306,304 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M326,294 L416,216 M332,308 L412,264" stroke="{c1}" stroke-width="5" opacity="0.55" stroke-linecap="round"/>',
            # Massive heavy legs + dark armored thighs
            f'<path d="M180,342 C152,366 156,406 188,414 L232,414 L232,360 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M332,342 C360,366 356,406 324,414 L280,414 L280,360 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Broad powerful torso + pale belly
            f'<path d="M168,248 C156,312 184,376 256,380 C328,376 356,312 344,248 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="330" rx="58" ry="44" fill="#e2e8f0" stroke="{S}" stroke-width="5.5"/>',
            cel_shadow("M338,268 C354,322 324,372 256,378 C302,366 330,328 332,276 Z", 0.22),
            # Colossal gorilla-like forearms studded with orange gill-pods!
            f'<path d="M174,258 C120,270 96,318 112,368 C134,386 168,376 184,344 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<circle cx="132" cy="316" r="14" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="144" cy="350" r="12" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M338,258 C392,270 416,318 400,368 C378,386 344,376 328,344 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<circle cx="380" cy="316" r="14" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="368" cy="350" r="12" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            # Iconic twin swept dark head-crest fins!
            f'<path d="M222,158 C184,96 206,68 242,102 L250,152 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M290,158 C328,96 306,68 270,102 L262,152 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Wide ferocious Swampert head + triple orange cheek-spikes
            f'<ellipse cx="256" cy="204" rx="82" ry="60" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="180,192 126,174 162,206 122,224 166,226 142,250 194,234" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<polygon points="332,192 386,174 350,206 390,224 346,226 370,250 318,234" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            cel_highlight(232, 168, 26, 10, -18, 0.28),
            *fierce_eyes(222, 290, 194, w=32, h=18, iris=eye, sclera="#fef08a"),
            f'<path d="M210,234 Q256,254 302,234" fill="none" stroke="{S}" stroke-width="6.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 261:  # Poochyena: scrappy hyena pup with shaggy dark back-ruff, pointed ears, upturned fluffy tail & fangs
        s += [
            # Fluffy dark upturned hyena tail
            f'<path d="M320,312 C376,294 406,238 384,202 C362,216 346,242 332,268 L306,294 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Four dark-socked pup legs
            f'<rect x="176" y="344" width="28" height="66" rx="12" fill="{c2}" stroke="{S}" stroke-width="7.5"/>',
            f'<rect x="220" y="352" width="28" height="62" rx="12" fill="{c2}" stroke="{S}" stroke-width="7.5"/>',
            f'<rect x="296" y="348" width="28" height="64" rx="12" fill="{c2}" stroke="{S}" stroke-width="7.5"/>',
            # Compact gray pup body + shaggy jagged dark back-mane!
            f'<ellipse cx="256" cy="322" rx="82" ry="54" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M188,286 L216,262 L240,280 L268,258 L294,278 L324,264 L338,314 C308,324 274,316 244,322 C216,326 196,312 188,286 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            cel_shadow("M332,306 C340,342 308,372 256,374 C292,366 318,342 324,310 Z", 0.18),
            # Pointed hyena ears with pink insides!
            f'<polygon points="164,192 138,108 212,158" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="168,180 154,132 198,162" fill="{c3}"/>',
            f'<polygon points="274,162 316,104 316,192" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="282,164 304,130 306,180" fill="{c3}"/>',
            # Sculpted gray wolf-pup head + dark forehead fur-tuft + dark lower jaw mask
            f'<path d="M158,216 C158,166 196,144 236,148 C278,148 312,174 310,222 C308,264 270,282 224,280 C180,278 158,254 158,216 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M160,226 C188,222 214,228 232,246 L230,278 C186,278 160,256 160,226 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            cel_highlight(218, 168, 24, 10, -18, 0.28),
            # Fierce yellow sclera + red pupil eyes + pink nose + little fangs!
            *fierce_eyes(196, 258, 206, w=32, h=18, iris="#dc2626", sclera=eye),
            f'<ellipse cx="196" cy="240" rx="11" ry="8" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<path d="M174,256 Q204,270 240,256" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
            f'<polygon points="184,258 192,272 200,259" fill="#ffffff" stroke="{S}" stroke-width="3"/>',
            f'<polygon points="222,259 228,271 236,257" fill="#ffffff" stroke="{S}" stroke-width="3"/>',
        ]
        return s

    if dex == 262:  # Mightyena: regal shaggy dark-maned hyena wolf with flowing black coat, bushy tail & fierce glare
        s += [
            # Huge bushy sweeping black-fur tail!
            f'<path d="M316,296 C384,264 426,204 410,154 C382,174 360,204 342,242 L304,278 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Four strong lupine legs with dark fur-socks
            f'<path d="M176,326 L160,410 L194,410 L206,342 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M222,334 L214,414 L246,414 L250,342 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M300,326 L316,410 L350,410 L330,336 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Sleek gray wolf body + massive jagged layered shaggy black mane!
            f'<ellipse cx="256" cy="306" rx="88" ry="54" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M168,256 C198,224 268,218 338,256 L360,294 L322,298 L334,322 L288,314 L274,334 L240,316 L208,334 L182,306 L154,294 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_shadow("M340,294 C346,334 310,360 256,360 C296,352 326,328 332,296 Z", 0.20),
            # Sharp swept wolf ears with crimson insides
            f'<polygon points="164,174 128,88 208,142" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="166,164 146,114 194,146" fill="{c3}"/>',
            f'<polygon points="248,142 296,86 290,174" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="256,146 284,114 282,164" fill="{c3}"/>',
            # Sculpted regal wolf head + dark mask cheek-stripes + snarling muzzle
            f'<path d="M150,204 C152,150 190,126 230,132 C272,134 300,162 294,208 C286,246 244,264 194,262 C158,260 148,236 150,204 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M148,218 L206,216 L224,258 L168,256 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            cel_highlight(212, 152, 24, 9, -20, 0.26),
            *fierce_eyes(184, 244, 188, w=34, h=18, iris=c3, sclera=eye),
            f'<polygon points="154,226 174,222 164,238" fill="{S}"/>',
            f'<path d="M158,244 Q194,256 232,240" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
            f'<polygon points="170,246 178,262 186,248" fill="#ffffff" stroke="{S}" stroke-width="3"/>',
            f'<polygon points="210,246 218,260 224,244" fill="#ffffff" stroke="{S}" stroke-width="3"/>',
        ]
        return s

    if dex == 265:  # Wurmple: segmented red-and-cream caterpillar with yellow head/tail spikes & big innocent eyes
        s += [
            # Twin rear yellow tail-spikes
            f'<polygon points="366,310 420,278 386,334" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="374,334 426,338 384,362" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Segmented curling caterpillar body (rear to front!)
            f'<circle cx="348" cy="340" r="44" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M318,358 Q348,386 382,364" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="294" cy="352" r="48" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="294" cy="378" rx="34" ry="18" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="236" cy="336" r="52" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="236" cy="366" rx="36" ry="20" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            # Cute stubby prolegs
            f'<circle cx="218" cy="390" r="14" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="268" cy="396" r="14" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="324" cy="392" r="14" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            # Back dorsal spikes
            f'<polygon points="234,284 246,246 266,288" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="292,302 310,266 322,308" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Tall yellow forehead horn-spike!
            f'<polygon points="154,186 116,112 198,162" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Plump red caterpillar head + huge cream lower jaw/mouth
            f'<circle cx="182" cy="242" r="68" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M124,264 Q182,308 240,264 C234,298 208,314 182,314 C156,314 130,298 124,264 Z" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            cel_highlight(158, 198, 22, 11, -24, 0.30),
            # Large golden-yellow sclera eyes with dark pupils
            f'<circle cx="152" cy="236" r="20" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="212" cy="236" r="20" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="154" cy="238" r="9" fill="{eye}"/>',
            f'<circle cx="210" cy="238" r="9" fill="{eye}"/>',
            f'<circle cx="148" cy="230" r="4.5" fill="#ffffff"/>',
            f'<circle cx="204" cy="230" r="4.5" fill="#ffffff"/>',
        ]
        return s

    if dex == 266:  # Silcoon: plump white silk cocoon with radiating silk anchor spikes & fierce crimson eyes in shadow slit
        s += [
            # Radiating silk anchor spikes sticking out asymmetrically around cocoon!
            f'<polygon points="172,172 108,118 202,148" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="340,172 408,124 312,148" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="134,256 76,262 138,290" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="378,256 438,266 374,292" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="168,348 118,396 206,368" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="344,348 398,394 306,368" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Main plump oval silk-wrapped cocoon body
            f'<path d="M132,262 C132,174 188,132 256,132 C324,132 380,174 380,262 C380,348 324,386 256,386 C188,386 132,348 132,262 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9"/>',
            cel_shadow("M372,226 C384,306 332,380 256,384 C314,372 356,314 364,234 Z", 0.20),
            # Layered criss-cross spun-silk bands
            f'<path d="M148,204 Q256,162 364,204 M138,314 Q256,356 374,314 M168,162 Q256,214 344,162 M162,354 Q256,302 350,354" '
            f'fill="none" stroke="{c2}" stroke-width="10" stroke-linecap="round"/>',
            f'<path d="M148,204 Q256,162 364,204 M138,314 Q256,356 374,314" fill="none" stroke="{S}" stroke-width="4.5" opacity="0.55" stroke-linecap="round"/>',
            cel_highlight(218, 174, 34, 14, -18, 0.35),
            # Deep dark recessed viewing slit with glowing red Silcoon eyes!
            f'<path d="M174,254 Q256,222 338,254 Q256,294 174,254 Z" fill="#0f172a" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="222" cy="256" rx="18" ry="11" fill="{eye}" stroke="{S}" stroke-width="3.5"/>',
            f'<ellipse cx="290" cy="256" rx="18" ry="11" fill="{eye}" stroke="{S}" stroke-width="3.5"/>',
            f'<circle cx="222" cy="256" r="5" fill="#0f172a"/>',
            f'<circle cx="290" cy="256" r="5" fill="#0f172a"/>',
            f'<circle cx="216" cy="252" r="3.5" fill="#ffffff"/>',
            f'<circle cx="284" cy="252" r="3.5" fill="#ffffff"/>',
        ]
        return s

    if dex == 267:  # Beautifly: vibrant swallowtail butterfly with bold yellow/red/cyan scalloped wings & curled proboscis
        s += [
            # Giant upper scalloped wings (left & right) with thick black frames!
            f'<path d="M236,246 C188,128 84,96 72,166 C64,218 112,262 192,272 Z" fill="{S}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M226,242 C188,148 102,122 92,174 C86,214 128,248 196,258 Z" fill="{c1}" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="148" cy="186" rx="34" ry="20" transform="rotate(-24 148 186)" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="114" cy="222" r="14" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<path d="M276,246 C324,128 428,96 440,166 C448,218 400,262 320,272 Z" fill="{S}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M286,242 C324,148 410,122 420,174 C426,214 384,248 316,258 Z" fill="{c1}" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="364" cy="186" rx="34" ry="20" transform="rotate(24 364 186)" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="398" cy="222" r="14" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            # Lower swallowtail wings with long tapered tails!
            f'<path d="M232,276 C158,284 106,334 126,386 L112,420 L156,396 C198,398 232,360 242,306 Z" fill="{S}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M224,284 C168,292 128,334 142,374 C178,384 216,354 232,304 Z" fill="{c1}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="174" cy="342" r="16" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<path d="M280,276 C354,284 406,334 386,386 L400,420 L356,396 C314,398 280,360 270,306 Z" fill="{S}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M288,284 C344,292 384,334 370,374 C334,384 296,354 280,304 Z" fill="{c1}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="338" cy="342" r="16" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            # Slender dark-gray butterfly body + curled antennae
            f'<path d="M242,172 Q216,120 194,132 M270,172 Q296,120 318,132" fill="none" stroke="{S}" stroke-width="6.5" stroke-linecap="round"/>',
            f'<ellipse cx="256" cy="296" rx="22" ry="62" fill="{eye}" stroke="{S}" stroke-width="7.5"/>',
            f'<circle cx="256" cy="204" r="32" fill="{eye}" stroke="{S}" stroke-width="7.5"/>',
            # Bright cyan compound eyes + signature curled proboscis straw!
            *cute_eyes(240, 272, 200, r=11, iris=c3),
            f'<path d="M256,226 C256,256 278,266 274,250 C272,242 260,244 264,254" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 268:  # Cascoon: angular hexagonal-ovoid purple silk cocoon with thick barbs & glaring angled red eyes
        s += [
            # Thick angular silk spikes jutting sharply around rim (distinct silhouette from Silcoon!)
            f'<polygon points="154,196 86,156 178,162" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="358,196 426,156 334,162" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="222,138 200,82 252,132" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="290,138 312,82 260,132" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="146,322 92,364 176,348" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="366,322 420,364 336,348" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Flatter angular hexagonal-oval lavender silk body
            f'<path d="M124,258 L164,158 L256,134 L348,158 L388,258 L348,360 L256,384 L164,360 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_shadow("M348,158 L388,258 L348,360 L256,384 C310,362 346,314 358,256 Z", 0.22),
            # Tight concentric cocoon silk wrappings
            f'<path d="M144,218 Q256,184 368,218 M142,298 Q256,336 370,298 M174,174 Q256,154 338,174 M174,344 Q256,368 338,344" '
            f'fill="none" stroke="{c2}" stroke-width="11" stroke-linecap="round"/>',
            f'<path d="M144,218 Q256,184 368,218 M142,298 Q256,336 370,298" fill="none" stroke="{S}" stroke-width="4" opacity="0.5" stroke-linecap="round"/>',
            cel_highlight(224, 174, 30, 12, -16, 0.32),
            # Sharp V-shaped shadowed eye slit with glaring crimson Cascoon eyes!
            f'<polygon points="168,244 256,266 344,244 316,282 256,294 196,282" fill="#0f172a" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            *fierce_eyes(222, 290, 266, w=32, h=17, iris="#0f172a", sclera=eye),
        ]
        return s

    if dex == 269:  # Dustox: poison moth with four spotted olive wings, purple fuzzy body & feathery yellow antennae
        s += [
            # Upper broad scalloped moth wings + bold crimson/yellow eyespots!
            f'<path d="M238,242 C182,146 82,126 74,198 C68,248 122,276 208,274 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="142" cy="202" r="32" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="142" cy="202" r="14" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<path d="M274,242 C330,146 430,126 438,198 C444,248 390,276 304,274 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="370" cy="202" r="32" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="370" cy="202" r="14" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            # Lower scalloped wings + glowing spots
            f'<path d="M236,274 C156,280 94,328 118,378 C154,398 214,370 242,318 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="166" cy="336" r="22" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="166" cy="336" r="9" fill="{c3}"/>',
            f'<path d="M276,274 C356,280 418,328 394,378 C358,398 298,370 270,318 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="346" cy="336" r="22" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="346" cy="336" r="9" fill="{c3}"/>',
            # Large feathery yellow fern antennae!
            f'<path d="M234,174 C216,130 184,104 166,102 L182,134 L162,138 L194,160 Z" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M278,174 C296,130 328,104 346,102 L330,134 L350,138 L318,160 Z" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Plump fuzzy purple moth abdomen & head
            f'<ellipse cx="256" cy="306" rx="34" ry="62" fill="{eye}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M226,296 Q256,312 286,296 M228,324 Q256,340 284,324" fill="none" stroke="{c3}" stroke-width="6" stroke-linecap="round"/>',
            f'<circle cx="256" cy="212" r="42" fill="{eye}" stroke="{S}" stroke-width="8"/>',
            cel_highlight(240, 186, 16, 8, -20, 0.28),
            # Giant glowing yellow moth compound eyes
            f'<circle cx="234" cy="212" r="17" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="278" cy="212" r="17" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="234" cy="212" r="6" fill="{S}"/>',
            f'<circle cx="278" cy="212" r="6" fill="{S}"/>',
            f'<circle cx="228" cy="206" r="4" fill="#ffffff"/>',
            f'<circle cx="272" cy="206" r="4" fill="#ffffff"/>',
        ]
        return s

    if dex == 270:  # Lotad: 6-legged pond lily with giant notched green lily-pad back, blue body & wide yellow bill
        s += [
            # Six stubby blue pond-legs
            f'<ellipse cx="164" cy="378" rx="18" ry="22" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="212" cy="390" rx="18" ry="22" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="264" cy="392" rx="18" ry="22" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="316" cy="384" rx="18" ry="22" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="354" cy="368" rx="16" ry="20" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            # Plump oval blue Lotad body
            f'<ellipse cx="256" cy="316" rx="116" ry="74" fill="{c2}" stroke="{S}" stroke-width="8.5"/>',
            cel_shadow("M362,286 C376,338 334,386 256,388 C306,378 346,342 354,292 Z", 0.22),
            # Huge iconic notched green lily-pad resting across the entire back!
            f'<path d="M104,244 C104,166 174,132 256,132 C338,132 408,166 408,244 C408,284 342,306 256,306 C170,306 104,284 104,244 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Classic V-notch cutout on front of lily pad + leaf veins!
            f'<polygon points="256,132 232,188 280,188" fill="#0f172a" opacity="0.22"/>',
            f'<path d="M256,220 L256,134 M256,220 L142,196 M256,220 L370,196 M256,220 L162,272 M256,220 L350,272" '
            f'stroke="#14532d" stroke-width="4.5" opacity="0.45" stroke-linecap="round"/>',
            cel_highlight(204, 174, 42, 16, -14, 0.28),
            # Calm wide Lotad eyes + signature broad flat yellow duck-bill!
            *cute_eyes(206, 306, 304, r=13, iris=eye),
            f'<path d="M216,334 Q256,318 296,334 Q306,364 256,370 Q206,364 216,334 Z" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M224,346 Q256,356 288,346" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 271:  # Lombre: cheerful bipedal frog-kappa with wide lily-pad hat, red claws & mischievous grin
        s += [
            # Webbed teal feet with crimson toes
            f'<path d="M188,380 L170,414 L232,414 L228,380 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M284,380 L280,414 L342,414 L324,380 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Sturdy green-teal kappa body + lighter chest markings
            f'<ellipse cx="256" cy="316" rx="76" ry="74" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M214,294 Q256,318 298,294 Q290,360 256,368 Q222,360 214,294 Z" fill="#fef3c7" stroke="{S}" stroke-width="5"/>',
            cel_shadow("M324,284 C334,334 304,382 256,388 C292,376 314,340 316,292 Z", 0.20),
            # Playful arms with big red kappa claws!
            f'<path d="M186,288 C142,272 118,288 122,318 C134,330 162,328 184,316 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="124,298 98,288 114,312 100,326 128,320" fill="{c3}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<path d="M326,288 C370,272 394,288 390,318 C378,330 350,328 328,316 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="388,298 414,288 398,312 412,326 384,320" fill="{c3}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            # Rounded kappa head + red diamond markings
            f'<ellipse cx="256" cy="212" rx="74" ry="58" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="196,216 206,204 216,216 206,228" fill="{c3}"/>',
            f'<polygon points="296,216 306,204 316,216 306,228" fill="{c3}"/>',
            # Iconic wide green lily-pad hat sitting atop head!
            f'<path d="M126,162 C136,112 198,94 256,102 C314,94 376,112 386,162 C348,186 164,186 126,162 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M256,102 L256,162 M256,144 L172,148 M256,144 L340,148" stroke="#14532d" stroke-width="4" opacity="0.45" stroke-linecap="round"/>',
            cel_highlight(210, 128, 34, 11, -14, 0.28),
            # Expressive eyes + bold red beak-grin!
            *cute_eyes(224, 288, 204, r=13, iris=eye),
            f'<path d="M214,234 Q256,262 298,234 Q282,258 256,260 Q230,258 214,234 Z" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 272:  # Ludicolo: joyous dancing pineapple-poncho duck with huge bowl-shaped lily sombrero!
        s += [
            # Dancing feet
            f'<ellipse cx="204" cy="396" rx="34" ry="20" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="308" cy="396" rx="34" ry="20" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            # Cheerful raised dancing arms with webbed yellow-and-brown hands!
            f'<path d="M164,284 C114,252 94,210 116,186 C138,176 164,202 180,248 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M348,284 C398,252 418,210 396,186 C374,176 348,202 332,248 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Round festive golden-yellow pineapple poncho body!
            f'<path d="M148,286 C144,218 190,174 256,174 C322,174 368,218 364,286 C360,356 320,394 256,394 C192,394 152,356 148,286 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9"/>',
            # Signature festive green zigzag poncho stripes!
            f'<path d="M156,314 L184,284 L212,318 L240,284 L268,318 L296,284 L324,318 L354,288 L356,336 L324,364 L296,332 L268,366 L240,332 L212,366 L184,332 L156,342 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            cel_shadow("M356,256 C368,322 332,386 256,392 C308,380 344,332 348,266 Z", 0.18),
            # Brown face peeking happily through poncho!
            f'<ellipse cx="256" cy="236" rx="58" ry="44" fill="{c3}" stroke="{S}" stroke-width="6.5"/>',
            # Huge bowl-shaped green lily-pad sombrero hat!
            f'<path d="M110,148 C134,102 378,102 402,148 C382,192 324,202 256,202 C188,202 130,192 110,148 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="144" rx="116" ry="24" fill="#15803d" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="256" cy="144" rx="68" ry="12" fill="{c2}" opacity="0.65"/>',
            cel_highlight(204, 174, 34, 10, -10, 0.28),
            # Joyful eyes + wide smiling orange duck-bill!
            *cute_eyes(228, 284, 224, r=11, iris="#0f172a"),
            f'<path d="M222,250 Q256,238 290,250 Q294,274 256,278 Q218,274 222,250 Z" fill="{eye}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M230,260 Q256,268 282,260" fill="none" stroke="{S}" stroke-width="4" stroke-linecap="round"/>',
        ]
        return s

    if dex == 273:  # Seedot: classic textured acorn sprite with stem twig, stubby feet & fierce bandit-mask eyes
        s += [
            # Cute stubby acorn feet
            f'<ellipse cx="218" cy="396" rx="28" ry="18" fill="{c3}" stroke="{S}" stroke-width="7.5"/>',
            f'<ellipse cx="294" cy="396" rx="28" ry="18" fill="{c3}" stroke="{S}" stroke-width="7.5"/>',
            # Glossy plump tapered acorn nut body!
            f'<path d="M148,242 C146,322 188,386 256,396 C324,386 366,322 364,242 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_shadow("M356,246 C362,318 322,380 256,394 C306,376 342,324 348,250 Z", 0.22),
            cel_highlight(202, 318, 26, 14, -30, 0.24),
            # Curved acorn twig stem on top!
            f'<path d="M244,126 C244,90 272,72 288,82 C292,98 274,106 270,128 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Textured cross-hatched tan acorn cap dome!
            f'<path d="M132,240 C134,154 188,118 256,118 C324,118 378,154 380,240 Q256,264 132,240 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M162,180 L216,238 M208,144 L276,242 M268,136 L334,234 M332,166 L264,242 M288,138 L210,242 M224,140 L164,226" '
            f'stroke="{c3}" stroke-width="4" opacity="0.38" stroke-linecap="round"/>',
            cel_highlight(212, 160, 32, 14, -22, 0.30),
            # Pale beige oval bandit face-mask + staring dark-browed eyes!
            f'<path d="M178,274 Q256,250 334,274 Q326,324 256,328 Q186,324 178,274 Z" fill="{c2}" stroke="{S}" stroke-width="6.5"/>',
            *fierce_eyes(220, 292, 290, w=32, h=18, iris="#0f172a", sclera=eye),
        ]
        return s

    if dex == 274:  # Nuzleaf: mischievous forest tengu-imp with single head-leaf, long nose, cream mask & leaf shorts
        s += [
            # Athletic crouched legs + cream shorts
            f'<path d="M202,344 L182,410 L218,412 L234,358 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M310,344 L330,410 L294,412 L278,358 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Lean torso + cream loincloth shorts & chest-mark
            f'<path d="M198,250 L314,250 L306,356 L206,356 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M202,312 L310,312 L316,356 L278,346 L256,362 L234,346 L196,356 Z" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="284" rx="22" ry="12" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            cel_shadow("M304,254 L314,254 L306,352 L288,352 Z", 0.20),
            # Nimble imp arms raised in cheeky pose
            f'<path d="M198,266 C154,262 128,286 122,316" fill="none" stroke="{S}" stroke-width="18" stroke-linecap="round"/>',
            f'<path d="M198,266 C154,262 128,286 122,316" fill="none" stroke="{c1}" stroke-width="10" stroke-linecap="round"/>',
            f'<path d="M314,266 C358,262 384,286 390,316" fill="none" stroke="{S}" stroke-width="18" stroke-linecap="round"/>',
            f'<path d="M314,266 C358,262 384,286 390,316" fill="none" stroke="{c1}" stroke-width="10" stroke-linecap="round"/>',
            # Single jagged green head-leaf sprouting from top!
            f'<path d="M256,136 C248,88 286,62 328,74 C312,112 288,136 256,136 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M262,126 L310,84" stroke="#14532d" stroke-width="4" stroke-linecap="round"/>',
            # Large pointed goblin ears + tan acorn-like head + cream mask
            f'<polygon points="186,186 132,158 176,220" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="326,186 380,158 336,220" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="196" rx="72" ry="62" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M192,196 Q256,172 320,196 Q312,248 256,252 Q200,248 192,196 Z" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            cel_highlight(228, 154, 24, 10, -20, 0.28),
            # Sharp tengu eyes + iconic long pointed nose!
            *fierce_eyes(224, 288, 198, w=30, h=17, iris="#0f172a", sclera=eye),
            f'<polygon points="246,204 266,204 256,258" fill="{c1}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 275:  # Shiftry: majestic tengu spirit with huge flowing white mane, triple leaf-fan hands & wooden geta sandals
        s += [
            # Massive billowing white mane cascading dramatically behind!
            f'<path d="M188,128 C114,158 92,256 124,352 L192,332 L320,332 L388,352 C420,256 398,158 324,128 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_shadow("M374,174 C412,242 406,312 384,348 L338,334 C368,292 384,236 368,182 Z", 0.16),
            # Tall Japanese wooden geta-sandal feet!
            f'<rect x="192" y="378" width="44" height="36" rx="6" fill="#78350f" stroke="{S}" stroke-width="7"/>',
            f'<rect x="276" y="378" width="44" height="36" rx="6" fill="#78350f" stroke="{S}" stroke-width="7"/>',
            # Muscular dark-wood tengu torso & legs
            f'<path d="M204,232 L308,232 L304,378 L208,378 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<line x1="256" y1="312" x2="256" y2="378" stroke="{S}" stroke-width="7"/>',
            # Giant 3-fingered green leaf-fan hands raised dramatically left & right!
            f'<path d="M196,266 L112,248 L66,204 L116,222 L76,174 L132,208 L112,158 L156,226 L186,252 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M316,266 L400,248 L446,204 L396,222 L436,174 L380,208 L400,158 L356,226 L326,252 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Pointed crest + fierce dark tengu face peeking through sweeping white hair
            f'<polygon points="232,126 256,74 280,126" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="196" rx="60" ry="54" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M188,162 Q256,126 324,162 Q296,178 256,168 Q216,178 188,162 Z" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            # Glaring golden-yellow sclera + crimson eyes + long tengu nose + fierce grin
            *fierce_eyes(228, 284, 192, w=30, h=17, iris="#dc2626", sclera=eye),
            f'<polygon points="246,198 266,198 256,242" fill="{c1}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<path d="M222,226 Q256,240 290,226" fill="none" stroke="#ffffff" stroke-width="6" stroke-linecap="round"/>',
        ]
        return s

    if dex == 276:  # Taillow: plucky barn swallow with swept navy wings, crimson chest/forehead, white belly & forked tail
        s += [
            # Iconic deeply forked twin swallowtail plumes behind!
            f'<path d="M294,322 L408,354 L334,344 L388,396 L282,356 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Swept aerodynamic navy wings spread back!
            f'<path d="M204,256 C132,196 86,204 90,248 C96,284 148,304 202,302 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M298,256 C366,184 422,190 422,238 C422,276 368,302 308,302 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M112,248 L178,274 M400,238 L334,274" stroke="{S}" stroke-width="4" opacity="0.45" stroke-linecap="round"/>',
            # Tiny bird legs + claws
            f'<path d="M226,372 L218,408 M218,408 L200,410 M218,408 L236,412" fill="none" stroke="{S}" stroke-width="8" stroke-linecap="round"/>',
            f'<path d="M276,372 L284,408 M284,408 L266,412 M284,408 L302,410" fill="none" stroke="{S}" stroke-width="8" stroke-linecap="round"/>',
            # Sleek bird torso + crisp white belly + vivid crimson chest bib!
            f'<ellipse cx="252" cy="306" rx="68" ry="70" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="252" cy="322" rx="48" ry="52" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M206,274 Q252,324 298,274 Q282,250 252,254 Q222,250 206,274 Z" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            cel_shadow("M314,278 C324,324 296,368 252,374 C284,364 304,332 306,286 Z", 0.18),
            # Spiky head-crest + rounded navy swallow head + crimson forehead mask!
            f'<polygon points="234,142 222,102 254,132 276,104 274,144" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<circle cx="252" cy="198" r="60" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M200,210 Q252,180 304,210 C298,244 276,258 252,258 C228,258 206,244 200,210 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            cel_highlight(230, 162, 22, 9, -22, 0.28),
            *fierce_eyes(224, 280, 198, w=28, h=16, iris="#0f172a", sclera="#ffffff"),
            f'<polygon points="236,214 268,214 252,240" fill="{eye}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 277:  # Swellow: majestic high-speed swallow with wide dramatic swept wings, crest & scissor-forked twin tail
        s += [
            # Long twin forked scissor-tail plumes!
            f'<path d="M236,336 L154,424 L234,368 L256,356 L278,368 L358,424 L276,336 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Dramatic soaring swept-back pointed indigo wings!
            f'<path d="M214,234 C144,140 72,118 62,174 C56,222 114,274 202,292 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M298,234 C368,140 440,118 450,174 C456,222 398,274 310,292 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M98,176 L184,244 M84,212 L180,264 M414,176 L328,244 M428,212 L332,264" stroke="{c3}" stroke-width="5" opacity="0.55" stroke-linecap="round"/>',
            # Aerodynamic chest + crisp white belly + crimson bib
            f'<path d="M196,238 C184,296 206,358 256,368 C306,358 328,296 316,238 Z" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M208,268 C206,314 224,358 256,364 C288,358 306,314 304,268 Z" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M202,238 Q256,298 310,238 Q286,218 256,224 Q226,218 202,238 Z" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            # Dramatic swept crest feathers + sleek predator head + crimson forehead
            f'<path d="M236,136 L196,82 L252,118 L286,76 L282,136 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="182" rx="56" ry="52" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M210,188 Q256,162 302,188 Q294,224 256,230 Q218,224 210,188 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            cel_highlight(236, 150, 20, 8, -20, 0.28),
            *fierce_eyes(228, 284, 180, w=30, h=16, iris="#0f172a", sclera="#ffffff"),
            f'<polygon points="238,196 274,196 256,228" fill="{eye}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 278:  # Wingull: gliding seagull with huge angular M-shaped blue-banded wings & black-tipped yellow beak
        s += [
            # Long angular M-shaped soaring seagull wings (iconic silhouette!)
            f'<path d="M226,246 L146,162 L62,234 L126,248 L158,214 L214,296 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M146,162 L100,202 L124,224 L158,196 Z" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<path d="M286,246 L366,162 L450,234 L386,248 L354,214 L298,296 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M366,162 L412,202 L388,224 L354,196 Z" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            # Blue-tipped tail fan
            f'<polygon points="228,332 284,332 296,382 256,372 216,382" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="222,364 290,364 296,382 256,372 216,382" fill="{c2}"/>',
            # Compact white gull body + tucked feet
            f'<ellipse cx="256" cy="284" rx="56" ry="62" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            cel_shadow("M306,258 C316,304 292,340 256,346 C284,334 298,306 300,264 Z", 0.16),
            # Sleek rounded white gull head + blue eye-mask stripe
            f'<circle cx="256" cy="210" r="48" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M210,206 Q256,192 302,206 L300,224 Q256,214 212,224 Z" fill="{c2}" opacity="0.88"/>',
            cel_highlight(238, 178, 18, 8, -20, 0.35),
            *dot_eyes(232, 280, 212, r=8, color=eye),
            # Long pointed yellow seagull beak with iconic dark tip!
            f'<polygon points="236,222 276,222 256,274" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="246,250 266,250 256,274" fill="{eye}"/>',
        ]
        return s

    if dex == 279:  # Pelipper: big-billed pelican with huge yellow water-pouch beak, blue wing-tips & swept crest
        s += [
            # Outstretched curved white pelican wings with sky-blue outer tips!
            f'<path d="M188,246 C126,184 74,196 74,244 C76,288 126,312 186,306 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M114,206 C80,214 70,240 80,268 L128,274 Z" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<path d="M324,246 C386,184 438,196 438,244 C436,288 386,312 326,306 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M398,206 C432,214 442,240 432,268 L384,274 Z" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Webbed orange-yellow feet peeking underneath
            f'<polygon points="196,380 232,380 240,410 184,410" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="280,380 316,380 328,410 272,410" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Swept sky-blue pelican crest feathers atop head
            f'<path d="M234,132 L216,86 L256,118 L296,86 L278,132 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Plump white pelican body & head dome
            f'<ellipse cx="256" cy="264" rx="86" ry="118" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_highlight(224, 178, 28, 12, -20, 0.32),
            # Iconic GIGANTIC bright-yellow rounded pelican pouch-beak dominating the front!
            f'<path d="M168,236 Q256,214 344,236 C356,318 326,386 256,390 C186,386 156,318 168,236 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M170,254 Q256,284 342,254" fill="none" stroke="{S}" stroke-width="7" stroke-linecap="round"/>',
            cel_shadow("M336,256 C348,324 316,380 256,386 C302,374 330,328 330,262 Z", 0.18),
            cel_highlight(212, 304, 24, 14, -28, 0.30),
            # Cute sky-blue ringed pelican eyes above the giant bill!
            f'<circle cx="212" cy="196" r="19" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="300" cy="196" r="19" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            *dot_eyes(212, 300, 196, r=8.5, color=eye),
        ]
        return s

    if dex == 280:  # Ralts: shy psychic sprite with flowing white gown, green bowl-cut helmet & twin red empathy horns
        s += [
            # Rear empathy horn peeking slightly behind helmet
            f'<polygon points="244,126 268,94 276,142" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Flowing flared white robe-dress silhouette!
            f'<path d="M222,256 L166,394 Q212,414 256,398 Q300,414 346,394 L290,256 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_shadow("M288,262 L342,392 Q308,408 266,400 C296,382 308,334 282,268 Z", 0.14),
            # Dainty white sleeve-arms clasped gently
            f'<path d="M214,276 C188,288 182,316 196,328 C210,334 224,322 228,304 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M298,276 C324,288 330,316 316,328 C302,334 288,322 284,304 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Small serene white chin/face peeking below green bowl helmet
            f'<circle cx="256" cy="216" r="56" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            # Subtle shy red eye-glints & gentle blush peeking under hair bangs!
            f'<ellipse cx="234" cy="236" rx="9" ry="5" fill="{eye}" opacity="0.72"/>',
            f'<ellipse cx="278" cy="236" rx="9" ry="5" fill="{eye}" opacity="0.72"/>',
            f'<path d="M248,252 Q256,258 264,252" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
            # Iconic green bowl-cut helmet-hair curving smoothly over eyes!
            f'<path d="M174,218 C172,146 210,118 256,118 C302,118 340,146 338,218 Q312,248 286,232 Q256,246 226,232 Q200,248 174,218 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(224, 152, 28, 12, -24, 0.30),
            cel_shadow("M332,188 C340,214 328,236 300,238 C318,224 326,208 326,188 Z", 0.18),
            # Signature flat crimson empathy horn jutting prominently from front of helmet!
            f'<path d="M242,158 C236,110 250,82 264,82 C276,92 274,132 268,162 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 281:  # Kirlia: graceful psychic ballerina with flared white tutu, green twin-tails & crimson hair-horns
        s += [
            # Dainty green ballerina legs on tiptoe!
            f'<path d="M236,348 L224,412 L242,414 L252,352 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M276,348 L296,408 L278,414 L262,352 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Flared graceful layered white ballerina tutu skirt!
            f'<path d="M222,272 C178,296 154,344 166,368 Q212,352 256,366 Q300,352 346,368 C358,344 334,296 290,272 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_shadow("M288,278 C326,300 348,342 342,366 Q312,356 286,358 C312,340 318,310 284,282 Z", 0.14),
            # Slender white ballerina torso & raised graceful arms!
            f'<path d="M228,228 L284,228 L288,284 L224,284 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M228,244 C194,240 166,220 148,196" fill="none" stroke="{S}" stroke-width="15" stroke-linecap="round"/>',
            f'<path d="M228,244 C194,240 166,220 148,196" fill="none" stroke="{c1}" stroke-width="7" stroke-linecap="round"/>',
            f'<path d="M284,244 C318,248 346,274 360,298" fill="none" stroke="{S}" stroke-width="15" stroke-linecap="round"/>',
            f'<path d="M284,244 C318,248 346,274 360,298" fill="none" stroke="{c1}" stroke-width="7" stroke-linecap="round"/>',
            # Twin sculpted green hair-swoop pigtails framing face!
            f'<path d="M196,174 C156,192 146,244 176,264 C196,248 202,222 208,198 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M316,174 C356,192 366,244 336,264 C316,248 310,222 304,198 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Delicate white face + green parted bangs + twin fan-shaped crimson hair-clip horns!
            f'<circle cx="256" cy="186" r="52" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M196,174 C202,126 232,114 256,118 C280,114 310,126 316,174 Q284,158 256,172 Q228,158 196,174 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="204,162 162,130 182,184" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<polygon points="308,162 350,130 330,184" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            cel_highlight(236, 134, 18, 7, -18, 0.30),
            *cute_eyes(234, 278, 192, r=12, iris=eye, blush="#fb7185"),
            f'<path d="M246,214 Q256,222 266,214" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 283:  # Surskit: adorable water-strider bug with teardrop blue dome, yellow crown bulb & 4 long skating legs
        s += [
            # Water surface ripples beneath its four skating feet!
            f'<ellipse cx="122" cy="396" rx="28" ry="8" fill="none" stroke="#bae6fd" stroke-width="4" opacity="0.72"/>',
            f'<ellipse cx="390" cy="396" rx="28" ry="8" fill="none" stroke="#bae6fd" stroke-width="4" opacity="0.72"/>',
            f'<ellipse cx="190" cy="410" rx="24" ry="7" fill="none" stroke="#bae6fd" stroke-width="3.5" opacity="0.65"/>',
            f'<ellipse cx="322" cy="410" rx="24" ry="7" fill="none" stroke="#bae6fd" stroke-width="3.5" opacity="0.65"/>',
            # Four long spindly water-strider legs arching outward gracefully!
            f'<path d="M204,282 C154,288 128,334 122,394" fill="none" stroke="{S}" stroke-width="11" stroke-linecap="round"/>',
            f'<path d="M204,282 C154,288 128,334 122,394" fill="none" stroke="{c1}" stroke-width="4.5" stroke-linecap="round"/>',
            f'<path d="M308,282 C358,288 384,334 390,394" fill="none" stroke="{S}" stroke-width="11" stroke-linecap="round"/>',
            f'<path d="M308,282 C358,288 384,334 390,394" fill="none" stroke="{c1}" stroke-width="4.5" stroke-linecap="round"/>',
            f'<path d="M226,302 C202,332 192,368 190,408" fill="none" stroke="{S}" stroke-width="11" stroke-linecap="round"/>',
            f'<path d="M226,302 C202,332 192,368 190,408" fill="none" stroke="{c1}" stroke-width="4.5" stroke-linecap="round"/>',
            f'<path d="M286,302 C310,332 320,368 322,408" fill="none" stroke="{S}" stroke-width="11" stroke-linecap="round"/>',
            f'<path d="M286,302 C310,332 320,368 322,408" fill="none" stroke="{c1}" stroke-width="4.5" stroke-linecap="round"/>',
            # Signature tall yellow honey-drop crown bulb atop head!
            f'<path d="M244,174 C236,128 246,96 256,92 C266,96 276,128 268,174 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Smooth round sky-blue water-drop domed body!
            f'<path d="M174,254 C174,190 210,162 256,162 C302,162 338,190 338,254 C338,298 302,318 256,318 C210,318 174,298 174,254 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_highlight(222, 194, 24, 11, -24, 0.32),
            cel_shadow("M332,232 C340,278 306,314 256,316 C294,306 322,276 324,238 Z", 0.18),
            # Rosy pink oval cheek patches + dark oval bead eyes + tiny mouth!
            f'<ellipse cx="196" cy="266" rx="16" ry="10" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<ellipse cx="316" cy="266" rx="16" ry="10" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            *dot_eyes(228, 284, 246, r=10.5, color=eye),
            f'<path d="M248,274 Q256,282 264,274" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 284:  # Masquerain: intimidating eye-wing moth with colossal glaring fake-eye antennae & four flutter wings
        s += [
            # Four delicate lower fluttering wings beneath body!
            f'<path d="M234,312 C180,316 142,354 156,384 C182,396 218,376 240,342 Z" fill="{eye}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M278,312 C332,316 370,354 356,384 C330,396 294,376 272,342 Z" fill="{eye}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M242,334 C202,366 192,404 218,414 C238,412 248,386 250,352 Z" fill="{eye}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M270,334 C310,366 320,404 294,414 C274,412 264,386 262,352 Z" fill="{eye}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # GIGANTIC sweeping intimidating eye-pattern antennae/wings (iconic silhouette!)
            f'<path d="M238,236 C198,142 104,92 66,144 C46,196 92,272 192,278 Z" fill="{eye}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M274,236 C314,142 408,92 446,144 C466,196 420,272 320,278 Z" fill="{eye}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Bold glaring orange-and-black fake monster eyes on both antennae!
            f'<path d="M98,176 C122,148 186,164 202,214 C172,248 112,238 98,176 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<ellipse cx="152" cy="198" rx="22" ry="26" fill="{c3}"/>',
            f'<circle cx="158" cy="194" r="8" fill="#ffffff"/>',
            f'<path d="M414,176 C390,148 326,164 310,214 C340,248 400,238 414,176 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<ellipse cx="360" cy="198" rx="22" ry="26" fill="{c3}"/>',
            f'<circle cx="354" cy="194" r="8" fill="#ffffff"/>',
            # Diamond-shaped pale-blue Masquerain body & cute real face below!
            f'<path d="M214,268 C216,226 234,206 256,206 C278,206 296,226 298,268 C298,314 278,348 256,352 C234,348 214,314 214,268 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8"/>',
            cel_highlight(242, 232, 14, 7, -20, 0.32),
            *cute_eyes(236, 276, 274, r=10, iris=c3),
            f'<path d="M248,298 Q256,304 264,298" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 285:  # Shroomish: grumpy spotted mushroom puff with scalloped green ruffle skirt & iconic frown
        s += [
            # Stubby cream mushroom feet peeking underneath!
            f'<ellipse cx="212" cy="390" rx="26" ry="18" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            f'<ellipse cx="300" cy="390" rx="26" ry="18" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            # Lower cream face & belly base
            f'<ellipse cx="256" cy="322" rx="94" ry="70" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_shadow("M342,296 C352,344 316,386 256,390 C302,378 330,348 334,302 Z", 0.16),
            # Iconic wide domed cream mushroom cap with big green spots & top spore-hole!
            f'<path d="M126,264 C122,172 178,120 256,120 C334,120 390,172 386,264 Q356,308 320,282 Q288,312 256,286 Q224,312 192,282 Q156,308 126,264 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Wavy green mushroom skirt band around rim!
            f'<path d="M128,242 Q158,284 192,254 Q224,288 256,260 Q288,288 320,254 Q354,284 384,242 L386,266 Q356,308 320,282 Q288,312 256,286 Q224,312 192,282 Q156,308 126,266 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Signature circular green polka-dots across mushroom dome!
            f'<ellipse cx="256" cy="134" rx="28" ry="11" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="184" cy="196" r="24" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="328" cy="196" r="24" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="256" cy="212" r="26" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            cel_highlight(208, 152, 26, 11, -22, 0.30),
            # Grumpy bead eyes + iconic inverted-U pouty Shroomish frown!
            *dot_eyes(214, 298, 326, r=8.5, color=eye),
            f'<path d="M236,356 Q256,334 276,356" fill="none" stroke="{S}" stroke-width="7" stroke-linecap="round"/>',
        ]
        return s

    if dex == 286:  # Breloom: boxing kangaroo-mushroom with sombrero mushroom hat, seed-studded tail & punchy claws
        s += [
            # Long sweeping green kangaroo tail studded with pale cream spore-orbs!
            f'<path d="M286,344 C354,356 416,324 434,268 C406,274 374,296 346,312 L284,316 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="404" cy="282" r="14" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="426" cy="264" r="13" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="424" cy="296" r="12" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            # Muscular kicking kangaroo legs + clawed feet
            f'<path d="M204,336 C174,352 168,392 182,412 L222,412 L224,364 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M288,336 C318,352 324,392 310,412 L270,412 L268,364 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Upright cream-belly body + green lower half + scalloped leaf collar!
            f'<ellipse cx="246" cy="316" rx="64" ry="70" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M188,324 Q246,348 304,324 C300,366 276,386 246,386 C216,386 192,366 188,324 Z" fill="{c1}" stroke="{S}" stroke-width="6"/>',
            f'<path d="M192,262 Q218,292 246,272 Q274,292 300,262 Q274,244 246,250 Q218,244 192,262 Z" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            cel_shadow("M302,286 C312,332 288,376 246,384 C278,372 294,338 296,294 Z", 0.18),
            # Punching stretchy boxing arms with sharp claws!
            f'<path d="M194,274 C150,268 118,274 96,286" fill="none" stroke="{S}" stroke-width="22" stroke-linecap="round"/>',
            f'<path d="M194,274 C150,268 118,274 96,286" fill="none" stroke="{c1}" stroke-width="13" stroke-linecap="round"/>',
            f'<polygon points="96,276 72,272 86,294 74,308 104,298" fill="{eye}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<path d="M298,274 C336,258 358,242 374,228" fill="none" stroke="{S}" stroke-width="22" stroke-linecap="round"/>',
            f'<path d="M298,274 C336,258 358,242 374,228" fill="none" stroke="{c1}" stroke-width="13" stroke-linecap="round"/>',
            f'<polygon points="374,218 398,210 386,234 398,244 370,240" fill="{eye}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            # Cream head + fierce boxing glare + WIDE scalloped green mushroom-sombrero hat!
            f'<ellipse cx="246" cy="210" rx="58" ry="48" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M138,176 C144,114 194,88 246,88 C298,88 348,114 354,176 Q304,202 246,192 Q188,202 138,176 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<ellipse cx="246" cy="116" rx="28" ry="12" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            cel_highlight(206, 126, 26, 10, -22, 0.28),
            *fierce_eyes(220, 272, 212, w=28, h=16, iris=eye, sclera="#ffffff"),
            f'<path d="M230,238 Q246,248 262,238" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 287:  # Slakoth: lazy lounging sloth propped on elbow with brown back stripes, sleepy eye-mask & pink snout
        s += [
            # Lazy stretched-out lounging body lying horizontally!
            f'<path d="M104,316 C112,248 188,236 276,246 C352,256 410,290 406,348 C402,390 332,402 244,398 C154,394 98,374 104,316 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Dark brown horizontal sloth back stripes!
            f'<path d="M256,246 C276,274 282,312 276,344 M314,256 C332,284 338,320 330,352 M364,274 C378,298 380,328 372,356" '
            f'fill="none" stroke="{c2}" stroke-width="18" stroke-linecap="round"/>',
            cel_shadow("M398,322 C406,368 352,396 256,396 C322,386 376,364 390,328 Z", 0.20),
            # Front elbow propping up head + dangling curved sloth claws!
            f'<path d="M168,326 C126,336 106,368 124,394 C144,404 176,396 194,376 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M120,384 L96,392 M126,396 L104,408" stroke="{S}" stroke-width="8" stroke-linecap="round"/>',
            f'<path d="M356,356 C384,364 410,368 424,386 L402,398 L368,384 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Cute curly tuft + round sleepy Slakoth head
            f'<path d="M156,192 C142,162 174,150 184,174" fill="none" stroke="{S}" stroke-width="8" stroke-linecap="round"/>',
            f'<ellipse cx="184" cy="248" rx="76" ry="64" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_highlight(158, 208, 24, 10, -22, 0.28),
            # Signature dark brown oval eye-mask patches + half-closed sleepy eyes!
            f'<ellipse cx="148" cy="244" rx="24" ry="18" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<ellipse cx="216" cy="244" rx="24" ry="18" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<line x1="132" y1="244" x2="164" y2="244" stroke="{S}" stroke-width="6.5" stroke-linecap="round"/>',
            f'<line x1="200" y1="244" x2="232" y2="244" stroke="{S}" stroke-width="6.5" stroke-linecap="round"/>',
            # Cute round pink pig-snout + lazy contented smile!
            f'<ellipse cx="182" cy="264" rx="18" ry="13" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="176" cy="264" r="3" fill="{S}"/>',
            f'<circle cx="188" cy="264" r="3" fill="{S}"/>',
            f'<path d="M164,286 Q182,296 200,286" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 288:  # Vigoroth: hyperactive white ape-sloth with wild crimson hair tuft, brown stripes & manic claws
        s += [
            # Dynamic athletic ape legs
            f'<path d="M196,334 C166,354 162,394 184,412 L222,412 L228,360 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M316,334 C346,354 350,394 328,412 L290,412 L284,360 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Muscular shaggy white ape torso with brown wild stripes!
            f'<path d="M188,236 C172,296 190,362 256,370 C322,362 340,296 324,236 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M194,274 Q226,288 214,316 M318,274 Q286,288 298,316" fill="none" stroke="{c3}" stroke-width="14" stroke-linecap="round"/>',
            cel_shadow("M318,248 C336,298 318,354 264,368 C294,352 314,306 312,254 Z", 0.16),
            # Long hyperactive arms slashing outward with huge black claws!
            f'<path d="M192,252 C144,232 108,214 96,184" fill="none" stroke="{S}" stroke-width="24" stroke-linecap="round"/>',
            f'<path d="M192,252 C144,232 108,214 96,184" fill="none" stroke="{c1}" stroke-width="14" stroke-linecap="round"/>',
            f'<polygon points="94,180 68,154 88,194 64,204 104,198" fill="{S}" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            f'<path d="M320,252 C368,232 404,214 416,184" fill="none" stroke="{S}" stroke-width="24" stroke-linecap="round"/>',
            f'<path d="M320,252 C368,232 404,214 416,184" fill="none" stroke="{c1}" stroke-width="14" stroke-linecap="round"/>',
            f'<polygon points="418,180 444,154 424,194 448,204 408,198" fill="{S}" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            # Iconic WILD spiky crimson flame-like head hair tuft!
            f'<path d="M222,148 L194,86 L242,118 L256,64 L274,118 L318,86 L290,148 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Shaggy white head + manic wide-eyed expression + fanged grin!
            f'<ellipse cx="256" cy="196" rx="68" ry="56" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_highlight(232, 160, 22, 9, -20, 0.35),
            *cute_eyes(228, 284, 188, r=14, iris=eye),
            f'<ellipse cx="256" cy="208" rx="14" ry="10" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<path d="M214,224 Q256,254 298,224 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="224,226 232,240 240,226" fill="#ffffff"/>',
            f'<polygon points="272,226 280,240 288,226" fill="#ffffff"/>',
        ]
        return s

    if dex == 289:  # Slaking: colossal lounging gorilla-sloth king with cream collar-mane, pink nose & half-lidded bored gaze
        s += [
            # Massive lounging seated gorilla-sloth bulk!
            f'<path d="M108,324 C104,228 178,194 274,202 C362,210 420,264 416,348 C412,400 344,414 252,412 C158,410 112,384 108,324 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Broad pale cream belly
            f'<ellipse cx="268" cy="346" rx="92" ry="56" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            cel_shadow("M408,298 C422,358 372,408 268,412 C338,400 388,362 400,308 Z", 0.22),
            # Huge cream fluffy collar-mane around neck & shoulders!
            f'<path d="M138,244 Q168,296 206,268 Q236,304 274,268 Q304,290 326,244 Q282,202 224,204 Q168,204 138,244 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Heavy propped arm supporting its massive head + lazy curled legs!
            f'<path d="M136,284 C98,308 92,366 122,396 C152,406 184,394 196,368 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M356,334 C394,344 418,370 404,402 C382,414 344,404 334,378 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Big sculpted gorilla-sloth head + spiky brown forehead hair + cream face!
            f'<polygon points="184,142 198,104 220,134 242,100 256,142" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<ellipse cx="222" cy="200" rx="76" ry="64" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M164,196 Q222,168 280,196 C278,244 252,262 222,262 C192,262 166,244 164,196 Z" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            cel_highlight(194, 158, 24, 10, -22, 0.24),
            # Half-lidded bored royal eyes + big pink pig-nose + lazy smirk!
            f'<ellipse cx="192" cy="196" rx="18" ry="12" fill="{eye}" stroke="{S}" stroke-width="4.5"/>',
            f'<ellipse cx="252" cy="196" rx="18" ry="12" fill="{eye}" stroke="{S}" stroke-width="4.5"/>',
            f'<line x1="172" y1="194" x2="212" y2="194" stroke="{S}" stroke-width="7" stroke-linecap="round"/>',
            f'<line x1="232" y1="194" x2="272" y2="194" stroke="{S}" stroke-width="7" stroke-linecap="round"/>',
            f'<ellipse cx="222" cy="218" rx="18" ry="13" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="216" cy="218" r="3" fill="{S}"/>',
            f'<circle cx="228" cy="218" r="3" fill="{S}"/>',
            f'<path d="M196,242 Q222,254 250,240" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 290:  # Nincada: armored cicada nymph with pale shell, lime-green dorsal plates & big brown digging claws
        s += [
            # Six insect legs (rear 4 sturdy silver legs + front 2 huge brown mole-digging claws!)
            f'<path d="M188,334 L152,374 M222,344 L196,388 M316,334 L352,374 M282,344 L308,388" stroke="{S}" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M188,334 L152,374 M222,344 L196,388 M316,334 L352,374 M282,344 L308,388" stroke="{c1}" stroke-width="6.5" stroke-linecap="round"/>',
            # Segmented cicada abdomen + lime-green armored shell plates!
            f'<ellipse cx="288" cy="296" rx="108" ry="64" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M214,244 Q288,214 368,256 L362,304 Q288,284 214,302 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M276,238 L276,304 M324,244 L324,304" stroke="{S}" stroke-width="5" opacity="0.55"/>',
            cel_shadow("M386,280 C398,324 354,358 288,360 C338,348 372,324 380,286 Z", 0.18),
            # Massive blunt brown front digging claws!
            f'<path d="M168,310 L102,324 L84,368 L138,364 L166,342 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M226,326 L186,356 L176,396 L222,390 L242,354 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Wide armored cicada head + short antennae + green forehead shield
            f'<path d="M162,216 L132,172 M206,208 L194,162" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
            f'<ellipse cx="192" cy="264" rx="76" ry="56" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M138,236 Q192,208 246,236 Q226,258 192,256 Q158,258 138,236 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            cel_highlight(172, 226, 24, 9, -18, 0.34),
            # Wide-set glossy dark cicada compound eyes!
            *cute_eyes(148, 232, 268, r=14, iris=eye),
            f'<path d="M174,296 Q192,306 210,296" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 291:  # Ninjask: supersonic ninja cicada with jet-black armor, golden stripes, 4 X-speed wings & crimson eyes
        s += [
            # Four blurred translucent ice-white swept supersonic X-wings!
            f'<path d="M236,244 C178,154 88,128 70,174 C62,212 124,250 218,264 Z" fill="{c3}" opacity="0.88" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M276,244 C334,154 424,128 442,174 C450,212 388,250 294,264 Z" fill="{c3}" opacity="0.88" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M236,274 C162,286 92,324 106,364 C132,384 198,354 240,304 Z" fill="{c3}" opacity="0.82" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M276,274 C350,286 420,324 406,364 C380,384 314,354 272,304 Z" fill="{c3}" opacity="0.82" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Speed wing veins
            f'<path d="M104,184 L204,244 M408,184 L308,244 M134,344 L224,294 M378,344 L288,294" stroke="#94a3b8" stroke-width="4" stroke-linecap="round"/>',
            # Sleek jet-black tapered cicada abdomen with bold golden-yellow bands!
            f'<path d="M214,254 C208,322 230,386 256,404 C282,386 304,322 298,254 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M216,294 Q256,312 296,294 M222,332 Q256,348 290,332 M234,368 Q256,380 278,368" fill="none" stroke="{c2}" stroke-width="11" stroke-linecap="round"/>',
            # Sharp ninja-mantis forelegs
            f'<path d="M222,262 L182,304 L206,326 M290,262 L330,304 L306,326" fill="none" stroke="{S}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M222,262 L182,304 L206,326 M290,262 L330,304 L306,326" fill="none" stroke="{c2}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>',
            # Armored black ninja-visor cicada head with golden forehead chevron!
            f'<path d="M198,214 C198,162 224,142 256,142 C288,142 314,162 314,214 C312,252 286,270 256,270 C226,270 200,252 198,214 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<polygon points="224,158 256,196 288,158 274,146 256,172 238,146" fill="{c2}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            # Fierce glowing crimson compound eyes!
            *fierce_eyes(222, 290, 214, w=34, h=20, iris="#0f172a", sclera=eye),
        ]
        return s

    if dex == 292:  # Shedinja: eerie floating hollow cicada-husk angel with golden halo, ragged ghost wings & dark eye-slits
        s += [
            # Glowing golden angel halo floating cleanly above head!
            f'<ellipse cx="256" cy="96" rx="54" ry="18" fill="none" stroke="{S}" stroke-width="17"/>',
            f'<ellipse cx="256" cy="96" rx="54" ry="18" fill="none" stroke="{c3}" stroke-width="9"/>',
            # Tattered pale ghost-white split husk wings unfurling symmetrically!
            f'<path d="M222,232 C156,178 96,178 88,236 C84,284 126,338 196,356 L174,316 L214,318 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M290,232 C356,178 416,178 424,236 C428,284 386,338 316,356 L338,316 L298,318 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M114,242 L192,268 M398,242 L320,268" stroke="#cbd5e1" stroke-width="5" stroke-linecap="round"/>',
            # Floating hollow tan cicada-shell torso + folded lifeless claw-stubs
            f'<path d="M204,238 C196,314 218,382 256,404 C294,382 316,314 308,238 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M214,294 Q256,312 298,294 M222,334 Q256,350 290,334" fill="none" stroke="#92400e" stroke-width="5" opacity="0.55" stroke-linecap="round"/>',
            cel_shadow("M302,248 C312,312 292,374 256,400 C282,372 298,316 296,254 Z", 0.20),
            # Folded hollow husk arms
            f'<path d="M206,272 C178,282 174,312 204,322 Z" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M306,272 C334,282 338,312 308,322 Z" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Hollow shed-chitin cicada head + eerie dark empty eye-slits (no pupils!)
            f'<ellipse cx="256" cy="204" rx="68" ry="56" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M204,174 Q256,154 308,174 L298,196 Q256,184 214,196 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            cel_highlight(230, 166, 22, 8, -20, 0.28),
            f'<path d="M204,208 Q224,200 242,212 Q222,226 204,208 Z" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            f'<path d="M308,208 Q288,200 270,212 Q290,226 308,208 Z" fill="{eye}" stroke="{S}" stroke-width="4"/>',
        ]
        return s

    if dex == 293:  # Whismur: adorable pink sound-bunny with floppy yellow-lined speaker ears & cute X-shaped eyes
        s += [
            # Long floppy rounded rabbit ears with bright yellow inner speaker-pads!
            f'<path d="M188,186 C138,142 96,174 106,238 C116,282 162,276 184,242 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="140" cy="222" rx="18" ry="26" transform="rotate(-24 140 222)" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M324,186 C374,142 416,174 406,238 C396,282 350,276 328,242 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="372" cy="222" rx="18" ry="26" transform="rotate(24 372 222)" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            # Cute stubby pink feet with yellow foot-pads
            f'<ellipse cx="204" cy="384" rx="34" ry="22" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="204" cy="388" rx="14" ry="9" fill="{c2}"/>',
            f'<ellipse cx="308" cy="384" rx="34" ry="22" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="308" cy="388" rx="14" ry="9" fill="{c2}"/>',
            # Plump round sound-bunny body & head (one seamless chubby silhouette!)
            f'<path d="M158,284 C154,196 196,154 256,154 C316,154 358,196 354,284 C350,354 316,386 256,386 C196,386 162,354 158,284 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_highlight(220, 192, 28, 12, -22, 0.34),
            cel_shadow("M346,246 C358,314 324,376 256,384 C306,372 338,322 340,256 Z", 0.16),
            # Short stubby raised arms
            f'<ellipse cx="164" cy="306" rx="24" ry="16" transform="rotate(-24 164 306)" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="348" cy="306" rx="24" ry="16" transform="rotate(24 348 306)" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            # Yellow cheek triangles + signature X-shaped Whismur squinty eyes + open singing mouth!
            f'<polygon points="184,268 198,254 208,274" fill="{c2}" stroke="{S}" stroke-width="3.5"/>',
            f'<polygon points="328,268 314,254 304,274" fill="{c2}" stroke="{S}" stroke-width="3.5"/>',
            f'<path d="M206,232 L226,252 M226,232 L206,252 M286,232 L306,252 M306,232 L286,252" stroke="{eye}" stroke-width="7" stroke-linecap="round"/>',
            f'<ellipse cx="256" cy="284" rx="22" ry="18" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
        ]
        return s

    if dex == 294:  # Loudred: booming woofer-ogre with drum-shaped yellow speaker ears & giant roaring square-toothed mouth
        s += [
            # Huge drum-shaped yellow speaker-ears mounted atop head!
            f'<path d="M188,174 L132,102 C104,116 96,154 118,178 L174,214 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="122" cy="142" rx="22" ry="34" transform="rotate(-26 122 142)" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="122" cy="142" r="10" fill="{S}"/>',
            f'<path d="M324,174 L380,102 C408,116 416,154 394,178 L338,214 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="390" cy="142" rx="22" ry="34" transform="rotate(26 390 142)" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="390" cy="142" r="10" fill="{S}"/>',
            # Heavy stomping feet with yellow claws!
            f'<ellipse cx="196" cy="392" rx="44" ry="24" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="316" cy="392" rx="44" ry="24" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            # Chunky wide violet woofer-monster body!
            f'<path d="M150,248 C144,174 188,144 256,144 C324,144 368,174 362,248 C358,334 326,384 256,386 C186,384 154,334 150,248 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9"/>',
            # Yellow belly armor-plates!
            f'<rect x="210" y="338" width="92" height="32" rx="12" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            cel_shadow("M354,236 C366,312 332,378 256,384 C308,372 342,320 348,244 Z", 0.20),
            # Raised chunky fists!
            f'<path d="M156,286 C112,268 96,294 108,326 C122,340 148,336 164,316 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M356,286 C400,268 416,294 404,326 C390,340 364,336 348,316 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Fierce eyes + COLOSSAL open roaring pink/green mouth with square teeth!
            *fierce_eyes(212, 300, 198, w=32, h=18, iris=eye, sclera="#ffffff"),
            f'<path d="M174,240 Q256,222 338,240 C342,304 310,334 256,334 C202,334 170,304 174,240 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<rect x="206" y="238" width="24" height="18" rx="4" fill="#ffffff" stroke="{S}" stroke-width="4"/>',
            f'<rect x="282" y="238" width="24" height="18" rx="4" fill="#ffffff" stroke="{S}" stroke-width="4"/>',
            f'<rect x="206" y="310" width="24" height="18" rx="4" fill="#ffffff" stroke="{S}" stroke-width="4"/>',
            f'<rect x="282" y="310" width="24" height="18" rx="4" fill="#ffffff" stroke="{S}" stroke-width="4"/>',
        ]
        return s

    if dex == 295:  # Exploud: colossal pipe-organ monster with 7 golden organ pipes, twin forked tail & gigantic roaring maw
        s += [
            # Seven golden organ-pipe tubes sprouting dramatically behind head & shoulders!
            f'<path d="M214,148 L184,74 L216,66 L242,140 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M242,140 L242,58 L270,58 L270,140 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M270,140 L296,66 L328,74 L298,148 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M162,216 L90,152 L114,126 L184,192 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M350,216 L422,152 L398,126 L328,192 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Twin forked pipe-tail curving behind right!
            f'<path d="M342,338 C396,326 434,284 424,244 L402,262 L392,232 C384,274 362,304 334,316 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Heavy stomping monster legs
            f'<path d="M180,348 L156,412 L222,412 L228,358 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M332,348 L356,412 L290,412 L284,358 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Colossal indigo-purple beast torso & head!
            f'<path d="M144,242 C142,158 190,130 256,130 C322,130 370,158 368,242 C366,334 332,382 256,386 C180,382 146,334 144,242 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9"/>',
            cel_shadow("M358,218 C372,304 334,376 256,384 C312,370 348,312 352,226 Z", 0.22),
            # Massive raised clawed arms with golden pipe-holes!
            f'<path d="M150,264 C102,254 82,292 102,336 C122,352 152,344 166,316 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<circle cx="118" cy="300" r="12" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            f'<path d="M362,264 C410,254 430,292 410,336 C390,352 360,344 346,316 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<circle cx="394" cy="300" r="12" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            # Fierce glowing eyes + COLOSSAL crimson roaring cavern mouth lined with sharp fangs!
            *fierce_eyes(210, 302, 182, w=34, h=18, iris=eye, sclera="#fef08a"),
            f'<path d="M166,228 Q256,204 346,228 C354,314 316,356 256,358 C196,356 158,314 166,228 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="184,228 198,256 212,228 242,226 256,250 270,226 300,228 314,256 328,228" fill="#ffffff" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            f'<polygon points="196,342 212,312 228,348 284,348 300,312 316,342" fill="#ffffff" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 296:  # Makuhita: plump yellow punching-bag sumo with knotted topknot, black gloves/bib & spiral red cheeks
        s += [
            # Sturdy yellow sumo feet
            f'<ellipse cx="204" cy="390" rx="34" ry="20" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="308" cy="390" rx="34" ry="20" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            # Iconic knotted punching-bag topknot on top of head!
            f'<path d="M234,132 L212,84 L256,102 L300,84 L278,132 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<rect x="228" y="122" width="56" height="16" rx="8" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            # Plump pear-shaped punching-bag yellow sumo body!
            f'<path d="M148,292 C148,186 192,134 256,134 C320,134 364,186 364,292 C364,358 320,392 256,392 C192,392 148,358 148,292 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9"/>',
            # Signature black sumo chest-bib & triangular collar!
            f'<path d="M164,274 Q256,304 348,274 L336,338 Q256,368 176,338 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="316" r="14" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            cel_highlight(218, 174, 28, 12, -20, 0.30),
            cel_shadow("M356,246 C368,318 332,384 256,390 C308,378 342,324 348,256 Z", 0.16),
            # Chunky black boxing-glove fists raised in sumo stance!
            f'<circle cx="132" cy="294" r="34" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="380" cy="294" r="34" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="122" cy="282" rx="10" ry="6" fill="#ffffff" opacity="0.24"/>',
            f'<ellipse cx="370" cy="282" rx="10" ry="6" fill="#ffffff" opacity="0.24"/>',
            # Bright red bullseye rosy cheeks + happy arched closed eyes (^ ^) + smile!
            f'<circle cx="186" cy="236" r="22" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="186" cy="236" r="9" fill="none" stroke="{c1}" stroke-width="4"/>',
            f'<circle cx="326" cy="236" r="22" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="326" cy="236" r="9" fill="none" stroke="{c1}" stroke-width="4"/>',
            f'<path d="M206,204 Q224,186 242,204 M270,204 Q288,186 306,204" fill="none" stroke="{eye}" stroke-width="7.5" stroke-linecap="round"/>',
            f'<path d="M236,246 Q256,262 276,246" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
        ]
        return s

    if dex == 297:  # Hariyama: titanic sumo master with colossal open orange slapping palms & navy mawashi skirt
        s += [
            # Massive navy-blue sumo legs + yellow shin bands
            f'<path d="M174,344 L158,412 L226,412 L236,356 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M338,344 L354,412 L286,412 L276,356 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Enormous broad-shouldered peach-tan sumo torso!
            f'<path d="M138,246 C138,162 192,134 256,134 C320,134 374,162 374,246 C374,332 330,374 256,376 C182,374 138,332 138,246 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9"/>',
            # Iconic navy-blue sumo mawashi belt + hanging yellow shide-straps!
            f'<path d="M150,294 Q256,326 362,294 L354,358 Q256,386 158,358 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<rect x="184" y="314" width="24" height="62" rx="8" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            f'<rect x="244" y="320" width="24" height="64" rx="8" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            f'<rect x="304" y="314" width="24" height="62" rx="8" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            cel_shadow("M364,218 C378,294 342,358 264,374 C318,358 352,306 356,226 Z", 0.18),
            # COLOSSAL open orange-red slapping sumo palms thrust forward left & right!
            f'<path d="M144,248 L72,216 C56,246 66,294 104,310 L154,294 Z" fill="{eye}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M84,234 L122,256 M76,264 L118,274" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
            f'<path d="M368,248 L440,216 C456,246 446,294 408,310 L358,294 Z" fill="{eye}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M428,234 L390,256 M436,264 L394,274" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
            # Spiky yellow sumo topknot & ear-flaps + fierce determined face!
            f'<polygon points="222,138 256,74 290,138" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="184,166 146,144 176,204" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<polygon points="328,166 366,144 336,204" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="196" rx="64" ry="52" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            *fierce_eyes(228, 284, 192, w=30, h=16, iris="#0f172a", sclera="#ffffff"),
            f'<path d="M226,226 Q256,240 286,226" fill="none" stroke="{S}" stroke-width="6.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 298:  # Azurill: tiny blue mouse bouncing on a HUGE glossy blue tail-ball with zigzag black tail cord!
        s += [
            # Iconic HUGE bouncy blue tail-ball supporting Azurill below!
            f'<circle cx="288" cy="346" r="76" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_highlight(256, 304, 24, 12, -26, 0.34),
            cel_shadow("M356,318 C368,366 336,416 288,420 C328,408 352,370 350,326 Z", 0.20),
            # Springy zigzag black tail cord connecting body to giant tail-ball!
            f'<path d="M222,276 L266,262 L248,296 L284,284" fill="none" stroke="{S}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>',
            # Cute round blue ears with bright pink insides!
            f'<circle cx="146" cy="148" r="36" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="146" cy="148" r="20" fill="{c3}"/>',
            f'<circle cx="252" cy="148" r="36" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="252" cy="148" r="20" fill="{c3}"/>',
            # Tiny adorable perched blue mouse body + white polka-dot belly + tiny feet!
            f'<ellipse cx="170" cy="306" rx="20" ry="14" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="222" cy="306" rx="20" ry="14" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="198" cy="232" r="68" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<ellipse cx="198" cy="270" rx="34" ry="22" fill="{c2}"/>',
            f'<circle cx="164" cy="252" r="8" fill="{c2}"/>',
            f'<circle cx="232" cy="252" r="8" fill="{c2}"/>',
            cel_highlight(172, 188, 22, 10, -24, 0.32),
            cel_shadow("M258,214 C266,258 238,296 198,298 C230,288 250,256 250,220 Z", 0.16),
            # Big adorable shiny anime eyes + cute rosy blush + tiny worried/sweet mouth!
            *cute_eyes(174, 222, 224, r=13, iris=eye, blush="#f472b6"),
            f'<path d="M188,252 Q198,244 208,252" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    return None
