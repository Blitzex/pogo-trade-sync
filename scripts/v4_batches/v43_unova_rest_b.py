"""
High-craft v4.3 cel-shaded SVG upgrades for ALL 48 remaining Unova C species (#600–#649;
skipping #642 Thundurus and #645 Landorus which are upgraded in v43_priority.py):
  #600 Klang, #601 Klinklang, #602 Tynamo, #603 Eelektrik, #604 Eelektross,
  #605 Elgyem, #606 Beheeyem, #607 Litwick, #608 Lampent, #609 Chandelure,
  #610 Axew, #611 Fraxure, #612 Haxorus, #613 Cubchoo, #614 Beartic,
  #615 Cryogonal, #616 Shelmet, #617 Accelgor, #618 Stunfisk, #619 Mienfoo,
  #620 Mienshao, #621 Druddigon, #622 Golett, #623 Golurk, #624 Pawniard,
  #625 Bisharp, #626 Bouffalant, #627 Rufflet, #628 Braviary, #629 Vullaby,
  #630 Mandibuzz, #631 Heatmor, #632 Durant, #633 Deino, #634 Zweilous,
  #635 Hydreigon, #636 Larvesta, #637 Volcarona, #638 Cobalion, #639 Terrakion,
  #640 Virizion, #641 Tornadus, #643 Reshiram, #644 Zekrom, #646 Kyurem,
  #647 Keldeo, #648 Meloetta, #649 Genesect.

Every species strictly follows SVG_QUALITY_RULES.md:
  - >= 14 rich anatomical SVG primitives (>= 5 curved <path>/<polygon> silhouettes)
  - Unified cel-shaded anime-chibi style with OUTLINE="#0f172a" stroke hierarchy
  - cel_highlight() + cel_shadow() + expressive species-accurate eyes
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
V43_PALETTE_OVERRIDES_UNOVA_RB: Dict[int, dict] = {
    600: {"curated": True, "np": ("#222836", "#94a3b8", "#64748b", "#38bdf8", "#0f172a"), "sp": ("#362f18", "#eab308", "#a16207", "#22c55e", "#0f172a")},
    601: {"curated": True, "np": ("#222736", "#94a3b8", "#dc2626", "#38bdf8", "#0f172a"), "sp": ("#362e16", "#eab308", "#f97316", "#22c55e", "#0f172a")},
    602: {"curated": True, "np": ("#182c40", "#f8fafc", "#facc15", "#7dd3fc", "#0f172a"), "sp": ("#163638", "#f8fafc", "#2dd4bf", "#fde047", "#0f172a")},
    603: {"curated": True, "np": ("#162a42", "#1e3a5f", "#facc15", "#dc2626", "#f8fafc"), "sp": ("#18362a", "#115e59", "#a3e635", "#dc2626", "#f8fafc")},
    604: {"curated": True, "np": ("#152740", "#1d3557", "#facc15", "#dc2626", "#f8fafc"), "sp": ("#183622", "#3f6212", "#bef264", "#dc2626", "#f8fafc")},
    605: {"curated": True, "np": ("#163632", "#5eead4", "#facc15", "#ef4444", "#facc15"), "sp": ("#183242", "#38bdf8", "#fde047", "#f43f5e", "#c084fc")},
    606: {"curated": True, "np": ("#33281e", "#c49a6c", "#22c55e", "#ef4444", "#22c55e"), "sp": ("#362224", "#b57c58", "#ec4899", "#ef4444", "#f472b6")},
    607: {"curated": True, "np": ("#241e38", "#f8fafc", "#9333ea", "#c084fc", "#facc15"), "sp": ("#163240", "#f8fafc", "#22d3ee", "#67e8f9", "#4ade80")},
    608: {"curated": True, "np": ("#221c38", "#1e293b", "#a855f7", "#e0f2fe", "#facc15"), "sp": ("#1c2440", "#334155", "#38bdf8", "#e0f2fe", "#c084fc")},
    609: {"curated": True, "np": ("#241a3d", "#1e293b", "#a855f7", "#c084fc", "#facc15"), "sp": ("#3d2214", "#1e293b", "#f97316", "#fde047", "#ef4444")},
    610: {"curated": True, "np": ("#1f3820", "#65a30d", "#1e293b", "#f8fafc", "#dc2626"), "sp": ("#332c18", "#9ea33b", "#78350f", "#f8fafc", "#dc2626")},
    611: {"curated": True, "np": ("#1d3822", "#65a30d", "#334155", "#dc2626", "#dc2626"), "sp": ("#222634", "#475569", "#1e293b", "#ef4444", "#ef4444")},
    612: {"curated": True, "np": ("#333216", "#eab308", "#1e293b", "#dc2626", "#dc2626"), "sp": ("#161822", "#1e293b", "#334155", "#dc2626", "#ef4444")},
    613: {"curated": True, "np": ("#162f45", "#f8fafc", "#7dd3fc", "#38bdf8", "#0f172a"), "sp": ("#2b2042", "#f8fafc", "#c084fc", "#a855f7", "#0f172a")},
    614: {"curated": True, "np": ("#182d45", "#f8fafc", "#bae6fd", "#38bdf8", "#0f172a"), "sp": ("#242442", "#f8fafc", "#c4b5fd", "#6366f1", "#0f172a")},
    615: {"curated": True, "np": ("#152e45", "#7dd3fc", "#38bdf8", "#f8fafc", "#0ea5e9"), "sp": ("#182a45", "#93c5fd", "#3b82f6", "#f8fafc", "#f97316")},
    616: {"curated": True, "np": ("#262a34", "#cbd5e1", "#f472b6", "#64748b", "#a3e635"), "sp": ("#3a3016", "#facc15", "#f472b6", "#a16207", "#a3e635")},
    617: {"curated": True, "np": ("#291e36", "#334155", "#ec4899", "#facc15", "#fde047"), "sp": ("#3a3016", "#eab308", "#9333ea", "#38bdf8", "#38bdf8")},
    618: {"curated": True, "np": ("#382b1c", "#b07d4f", "#facc15", "#78492a", "#0f172a"), "sp": ("#182d42", "#b07d4f", "#38bdf8", "#78492a", "#0f172a")},
    619: {"curated": True, "np": ("#3a3016", "#facc15", "#dc2626", "#fef3c7", "#0f172a"), "sp": ("#182c45", "#60a5fa", "#dc2626", "#fef3c7", "#0f172a")},
    620: {"curated": True, "np": ("#2e1e40", "#f8fafc", "#a855f7", "#facc15", "#facc15"), "sp": ("#3d1e34", "#f8fafc", "#ec4899", "#facc15", "#facc15")},
    621: {"curated": True, "np": ("#182845", "#2563eb", "#dc2626", "#facc15", "#fde047"), "sp": ("#1c3820", "#16a34a", "#f97316", "#facc15", "#fde047")},
    622: {"curated": True, "np": ("#16323d", "#2dd4bf", "#facc15", "#0f766e", "#fef08a"), "sp": ("#202436", "#475569", "#22c55e", "#1e293b", "#4ade80")},
    623: {"curated": True, "np": ("#16303d", "#0ea5e9", "#facc15", "#0f766e", "#fef08a"), "sp": ("#1e2436", "#475569", "#22c55e", "#1e293b", "#4ade80")},
    624: {"curated": True, "np": ("#3d1c1c", "#dc2626", "#1e293b", "#e2e8f0", "#facc15"), "sp": ("#162a45", "#2563eb", "#1e293b", "#e2e8f0", "#facc15")},
    625: {"curated": True, "np": ("#3d1a1c", "#dc2626", "#1e293b", "#e2e8f0", "#facc15"), "sp": ("#162845", "#2563eb", "#1e293b", "#e2e8f0", "#facc15")},
    626: {"curated": True, "np": ("#33251a", "#78350f", "#451a03", "#facc15", "#facc15"), "sp": ("#3d2218", "#b45309", "#7c2d12", "#fde047", "#facc15")},
    627: {"curated": True, "np": ("#182b45", "#f8fafc", "#3b82f6", "#dc2626", "#facc15"), "sp": ("#332620", "#f8fafc", "#9a5b32", "#dc2626", "#facc15")},
    628: {"curated": True, "np": ("#3d1c22", "#dc2626", "#1d4ed8", "#f8fafc", "#facc15"), "sp": ("#162a45", "#2563eb", "#1e3a8a", "#f8fafc", "#facc15")},
    629: {"curated": True, "np": ("#2c2224", "#475569", "#f8fafc", "#f472b6", "#facc15"), "sp": ("#3d2028", "#991b1b", "#f8fafc", "#fb7185", "#facc15")},
    630: {"curated": True, "np": ("#292024", "#3f3f46", "#f8fafc", "#f472b6", "#facc15"), "sp": ("#381e2c", "#7e22ce", "#f8fafc", "#fb7185", "#facc15")},
    631: {"curated": True, "np": ("#3d2016", "#ea580c", "#fde68a", "#7c2d12", "#ef4444"), "sp": ("#221c24", "#334155", "#dc2626", "#1e293b", "#facc15")},
    632: {"curated": True, "np": ("#242833", "#94a3b8", "#cbd5e1", "#dc2626", "#dc2626"), "sp": ("#36281c", "#b4733c", "#d6b892", "#22c55e", "#22c55e")},
    633: {"curated": True, "np": ("#182645", "#2563eb", "#1e293b", "#ec4899", "#f8fafc"), "sp": ("#1c3820", "#16a34a", "#1e293b", "#ec4899", "#f8fafc")},
    634: {"curated": True, "np": ("#182445", "#2563eb", "#1e293b", "#ec4899", "#f8fafc"), "sp": ("#1c3820", "#16a34a", "#1e293b", "#a855f7", "#f8fafc")},
    635: {"curated": True, "np": ("#1a2245", "#1d4ed8", "#1e293b", "#ec4899", "#ef4444"), "sp": ("#1c3820", "#16a34a", "#1e293b", "#a855f7", "#ef4444")},
    636: {"curated": True, "np": ("#3d2016", "#f8fafc", "#ef4444", "#451a03", "#38bdf8"), "sp": ("#3a3014", "#f8fafc", "#facc15", "#78350f", "#22c55e")},
    637: {"curated": True, "np": ("#3d2014", "#f97316", "#f8fafc", "#1e293b", "#38bdf8"), "sp": ("#3a3114", "#facc15", "#f8fafc", "#7e22ce", "#22c55e")},
    638: {"curated": True, "np": ("#162d45", "#38bdf8", "#facc15", "#f8fafc", "#ef4444"), "sp": ("#162445", "#1d4ed8", "#fde047", "#f8fafc", "#22c55e")},
    639: {"curated": True, "np": ("#332820", "#a8a29e", "#573b22", "#f97316", "#dc2626"), "sp": ("#292026", "#94a3b8", "#b91c1c", "#facc15", "#ef4444")},
    640: {"curated": True, "np": ("#1c3820", "#4ade80", "#f472b6", "#f8fafc", "#ef4444"), "sp": ("#3d1e34", "#ec4899", "#fb7185", "#f8fafc", "#ef4444")},
    641: {"curated": True, "np": ("#1c3824", "#22c55e", "#a855f7", "#f8fafc", "#facc15"), "sp": ("#163834", "#10b981", "#7c3aed", "#f8fafc", "#fde047")},
    643: {"curated": True, "np": ("#242a38", "#f8fafc", "#cbd5e1", "#f97316", "#38bdf8"), "sp": ("#362c22", "#fefce8", "#eab308", "#a855f7", "#ef4444")},
    644: {"curated": True, "np": ("#162238", "#263244", "#475569", "#38bdf8", "#dc2626"), "sp": ("#142e30", "#1f2e35", "#3f555c", "#22c55e", "#dc2626")},
    646: {"curated": True, "np": ("#1a2a40", "#94a3b8", "#7dd3fc", "#facc15", "#facc15"), "sp": ("#261f3d", "#94a3b8", "#c4b5fd", "#ec4899", "#facc15")},
    647: {"curated": True, "np": ("#162e42", "#fef3c7", "#ef4444", "#38bdf8", "#0284c7"), "sp": ("#163834", "#fefce8", "#22c55e", "#2dd4bf", "#0d9488")},
    648: {"curated": True, "np": ("#1c3828", "#4ade80", "#f8fafc", "#1e293b", "#38bdf8"), "sp": ("#163838", "#2dd4bf", "#f8fafc", "#1e293b", "#a855f7")},
    649: {"curated": True, "np": ("#2b1e40", "#7e22ce", "#94a3b8", "#ef4444", "#ef4444"), "sp": ("#3d161c", "#dc2626", "#cbd5e1", "#facc15", "#facc15")},
}


def build_v43_unova_rb_body(dex: int, c1: str, c2: str, c3: str, eye: str) -> List[str] | None:
    S = OUTLINE
    s: List[str] = []

    if dex == 600:  # Klang: triple interlocking precision steel gears + cyan inner plate + X/O eyes
        s += [
            # Large dark rear toothed cog behind main gear
            f'<polygon points="304,132 336,132 346,162 374,152 396,174 386,204 416,214 416,246 386,256 396,286 374,308 346,298 336,328 304,328 294,298 266,308 244,286 254,256 224,246 224,214 254,204 244,174 266,152 294,162" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="320" cy="230" r="64" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            # Main lower-right toothed gear
            f'<polygon points="264,196 300,196 308,224 334,212 360,238 348,264 376,272 376,308 348,316 360,342 334,368 308,356 300,384 264,384 256,356 230,368 204,342 216,316 188,308 188,272 216,264 204,238 230,212 256,224" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="282" cy="290" r="70" fill="{c1}" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="282" cy="290" r="54" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            cel_highlight(258, 258, 22, 10, -28, 0.34),
            cel_shadow("M334,274 C338,318 308,348 264,342 C298,334 324,310 328,274 Z", 0.20),
            # Main gear face: left X-eye, right O-eye, bolt nose, frown mouth
            f'<path d="M244,268 L266,290 M266,268 L244,290" stroke="#ffffff" stroke-width="9" stroke-linecap="round"/>',
            f'<path d="M244,268 L266,290 M266,268 L244,290" stroke="{eye}" stroke-width="4" stroke-linecap="round"/>',
            f'<circle cx="308" cy="279" r="14" fill="#ffffff" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="308" cy="279" r="6" fill="{eye}"/>',
            f'<circle cx="282" cy="296" r="10" fill="{c1}" stroke="{S}" stroke-width="4.5"/>',
            f'<path d="M262,324 Q282,312 302,324 Q282,334 262,324 Z" fill="{S}"/>',
            # Smaller interlocked upper-left gear
            f'<polygon points="154,132 182,132 188,154 210,144 230,164 220,186 242,192 242,220 220,226 230,248 210,268 188,258 182,280 154,280 148,258 126,268 106,248 116,226 94,220 94,192 116,186 106,164 126,144 148,154" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="168" cy="206" r="46" fill="{c1}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="168" cy="206" r="32" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            cel_highlight(152, 188, 14, 7, -24, 0.30),
            # Mini gear X-left eye, O-right eye, bolt nose
            f'<path d="M144,194 L160,210 M160,194 L144,210" stroke="#ffffff" stroke-width="7" stroke-linecap="round"/>',
            f'<circle cx="186" cy="202" r="10" fill="#ffffff" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="186" cy="202" r="4.5" fill="{eye}"/>',
            f'<circle cx="168" cy="214" r="7" fill="{c3}" stroke="{S}" stroke-width="3.5"/>',
        ]
        return s

    if dex == 601:  # Klinklang: triple gears + glowing red energy core + floating lower spiked metallic ring
        s += [
            # Rear heavy dark toothed gear
            f'<polygon points="274,104 306,104 316,134 344,124 366,146 356,174 386,184 386,216 356,226 366,254 344,276 316,266 306,296 274,296 264,266 236,276 214,254 224,226 194,216 194,184 224,174 214,146 236,124 264,134" fill="#475569" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Floating lower spiked iron ring + spikes
            f'<ellipse cx="256" cy="368" rx="126" ry="38" fill="none" stroke="{S}" stroke-width="24"/>',
            f'<ellipse cx="256" cy="368" rx="126" ry="38" fill="none" stroke="{c1}" stroke-width="12"/>',
            f'<polygon points="122,364 96,386 142,386" fill="{c1}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="390,364 416,386 370,386" fill="{c1}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="242,400 256,434 270,400" fill="{c1}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="178,392 172,422 204,404" fill="{c1}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="334,392 340,422 308,404" fill="{c1}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Main center-right gear housing the glowing red energy core
            f'<polygon points="266,172 302,172 310,200 338,188 362,212 350,240 378,248 378,284 350,292 362,320 338,344 310,332 302,360 266,360 258,332 230,344 206,320 218,292 190,284 190,248 218,240 206,212 230,188 258,200" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="284" cy="266" r="64" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            # Glowing crimson/amber core orb with metallic cage bars
            f'<circle cx="284" cy="266" r="36" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            cel_highlight(270, 250, 14, 8, -28, 0.44),
            cel_shadow("M318,256 C322,286 296,304 268,298 C294,292 310,276 314,256 Z", 0.24),
            f'<path d="M250,266 L318,266 M284,232 L284,300" stroke="{S}" stroke-width="4" opacity="0.35"/>',
            # Upper-left interlocking face gear
            f'<polygon points="146,120 174,120 180,142 202,132 222,152 212,174 234,180 234,208 212,214 222,236 202,256 180,246 174,268 146,268 140,246 118,256 98,236 108,214 86,208 86,180 108,174 98,152 118,132 140,142" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="160" cy="194" r="42" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            cel_highlight(144, 174, 14, 7, -24, 0.32),
            f'<path d="M136,182 L152,198 M152,182 L136,198" stroke="#ffffff" stroke-width="7.5" stroke-linecap="round"/>',
            f'<circle cx="178" cy="190" r="10.5" fill="#ffffff" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="178" cy="190" r="4.5" fill="{eye}"/>',
            f'<circle cx="160" cy="204" r="8" fill="{c2}" stroke="{S}" stroke-width="4"/>',
        ]
        return s

    if dex == 602:  # Tynamo: sleek S-curving white larval electric eel + lightning-bolt stripe + translucent fins
        s += [
            # Translucent dorsal & ventral fin membranes
            f'<path d="M174,206 C220,164 294,174 338,216 C302,220 250,226 196,232 Z" fill="{c3}" opacity="0.72" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<path d="M210,308 C256,348 326,336 364,296 C328,292 274,288 228,284 Z" fill="{c3}" opacity="0.72" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Forked tail fin sweeping right
            f'<path d="M366,246 C408,208 438,214 422,256 C440,288 412,312 368,274 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M376,258 L412,236 M376,262 L412,282" stroke="{c2}" stroke-width="5" stroke-linecap="round"/>',
            # Main undulating white larval eel body
            f'<path d="M88,242 C100,196 168,188 226,214 C276,236 322,216 382,248 C392,258 386,274 374,282 C320,310 264,312 204,292 C148,274 96,294 88,242 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(158, 212, 34, 11, -12, 0.36),
            cel_shadow("M110,270 C168,298 258,312 366,278 C312,298 224,296 146,274 Z", 0.16),
            # Iconic yellow lightning-bolt cardiogram lateral line
            f'<polyline points="148,248 182,248 198,224 220,276 242,232 262,268 282,246 314,264 334,244 366,258" fill="none" stroke="{S}" stroke-width="14" stroke-linejoin="round" stroke-linecap="round"/>',
            f'<polyline points="148,248 182,248 198,224 220,276 242,232 262,268 282,246 314,264 334,244 366,258" fill="none" stroke="{c2}" stroke-width="7.5" stroke-linejoin="round" stroke-linecap="round"/>',
            # Cute pectoral side finlet
            f'<path d="M158,280 C138,312 162,326 184,296 Z" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Tiny electric mouth + shiny bead eyes on head
            f'<path d="M88,242 L106,236 L106,254 Z" fill="{c2}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            *cute_eyes(122, 152, 234, r=10.5, iris=eye, sclera="#ffffff"),
            # Little electric sparks floating around body
            f'<polygon points="212,146 218,162 234,166 218,170 212,186 206,170 190,166 206,162" fill="{c2}" stroke="{S}" stroke-width="3.5"/>',
            f'<polygon points="348,168 352,180 364,183 352,186 348,198 344,186 332,183 344,180" fill="{c2}" stroke="{S}" stroke-width="3"/>',
        ]
        return s

    if dex == 603:  # Eelektrik: coiled navy lamprey eel + golden dorsal fin + yellow electric spots + toothed sucker jaw
        s += [
            # Spiky golden dorsal fin crest along upper back
            f'<path d="M188,166 C236,116 322,124 368,176 L342,202 L308,178 L270,196 L232,176 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Tail fin sweeping around bottom right
            f'<path d="M356,312 C406,294 426,332 404,370 C382,396 338,386 324,352 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Coiled sinuous S-body
            f'<path d="M164,174 C216,134 328,144 358,208 C384,264 334,316 276,326 C228,334 214,354 256,368 C298,382 346,366 364,334 C382,358 364,404 294,408 C210,412 146,374 156,324 C166,274 234,274 276,262 C304,254 306,220 278,206 C248,192 204,218 176,246 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Pale white underbelly stripe following lower curve
            f'<path d="M174,328 C184,368 240,394 316,386 C264,376 208,358 192,324 Z" fill="{eye}" stroke="{S}" stroke-width="5"/>',
            cel_highlight(264, 166, 36, 12, 8, 0.24),
            cel_shadow("M346,204 C368,254 334,300 282,316 C320,294 344,254 334,208 Z", 0.22),
            # Signature glowing yellow lateral electric spots
            f'<circle cx="294" cy="186" r="14" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="332" cy="236" r="14" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="288" cy="288" r="13" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="204" cy="316" r="13" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="264" cy="382" r="12" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            # Swept-back head crest + eel head
            f'<path d="M188,162 L226,112 L228,166 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<ellipse cx="164" cy="212" rx="64" ry="52" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            # Circular gaping crimson lamprey suction mouth with sharp white teeth!
            f'<ellipse cx="122" cy="226" rx="28" ry="34" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="104,206 118,216 106,226 118,236 104,248 122,242 136,248 128,234 140,224 128,214 136,204 120,210" fill="{eye}" stroke="{S}" stroke-width="3" stroke-linejoin="round"/>',
            # Fierce electric eye + cheek fin
            f'<polygon points="154,186 196,192 184,214 152,208" fill="{c2}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<circle cx="172" cy="199" r="6" fill="{S}"/>',
            f'<circle cx="168" cy="196" r="2.5" fill="#ffffff"/>',
        ]
        return s

    if dex == 604:  # Eelektross: towering floating clawed electric lamprey + fanned wing-fins + huge red toothed jaw
        s += [
            # Three huge yellow-bordered tail/back fins fanning out behind
            f'<path d="M196,294 C112,286 78,334 102,384 C142,404 198,378 228,342 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M114,344 C132,374 168,382 198,360" fill="none" stroke="{c2}" stroke-width="8" stroke-linecap="round"/>',
            f'<path d="M316,294 C400,286 434,334 410,384 C370,404 314,378 284,342 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M398,344 C380,374 344,382 314,360" fill="none" stroke="{c2}" stroke-width="8" stroke-linecap="round"/>',
            f'<path d="M226,356 C236,420 276,420 286,356 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Massive clawed webbed arms sweeping out left & right
            f'<path d="M190,236 C126,214 82,232 76,268 C88,292 134,296 184,282 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="78,248 54,234 74,264 52,276 80,282" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<path d="M322,236 C386,214 430,232 436,268 C424,292 378,296 328,282 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="434,248 458,234 438,264 460,276 432,282" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Swept-back golden-edged twin head fins
            f'<path d="M214,136 C168,84 128,96 146,154 L204,174 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M158,118 L194,154" stroke="{c2}" stroke-width="7" stroke-linecap="round"/>',
            f'<path d="M298,136 C344,84 384,96 366,154 L308,174 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M354,118 L318,154" stroke="{c2}" stroke-width="7" stroke-linecap="round"/>',
            # Thick floating lamprey torso + cream belly + yellow electric organ spots
            f'<path d="M188,166 C204,116 308,116 324,166 C344,236 336,326 292,374 C268,390 244,390 220,374 C176,326 168,236 188,166 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M216,246 C236,238 276,238 296,246 C302,304 286,356 256,368 C226,356 210,304 216,246 Z" fill="{eye}" stroke="{S}" stroke-width="5"/>',
            cel_highlight(232, 154, 24, 11, -18, 0.24),
            cel_shadow("M312,184 C330,248 318,324 278,368 C306,334 316,262 302,190 Z", 0.22),
            f'<circle cx="196" cy="264" r="12" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="316" cy="264" r="12" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="204" cy="316" r="11" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="308" cy="316" r="11" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            # Huge circular crimson lamprey mouth ringed with sharp white fangs
            f'<ellipse cx="256" cy="216" rx="44" ry="36" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="222,198 236,210 248,192 256,208 264,192 276,210 290,198 282,216 292,232 274,226 266,242 256,228 246,242 238,226 220,232 230,216" fill="{eye}" stroke="{S}" stroke-width="3" stroke-linejoin="round"/>',
            *fierce_eyes(220, 292, 166, w=32, h=18, iris=c3, sclera=c2),
        ]
        return s

    if dex == 605:  # Elgyem: big-headed turquoise alien + almond yellow eyes + RGB glowing fingertips
        s += [
            # Tiny pointed tail behind torso
            f'<path d="M286,338 C328,354 342,334 324,316 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Stubby floating alien legs
            f'<path d="M214,344 C208,386 222,406 240,396 C248,386 244,358 242,344 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M298,344 C304,386 290,406 272,396 C264,386 268,358 270,344 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Slender alien torso with central chest line
            f'<path d="M212,268 C206,312 216,354 256,358 C296,354 306,312 300,268 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<line x1="256" y1="274" x2="256" y2="352" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
            # Left & right arms held out flashing iconic 3-color glowing finger lights (red, yellow, green)
            f'<path d="M212,282 C164,284 134,264 120,248 C114,264 130,296 172,306 L214,306 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<circle cx="112" cy="242" r="11" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="104" cy="264" r="11" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="118" cy="284" r="11" fill="#22c55e" stroke="{S}" stroke-width="4.5"/>',
            f'<path d="M300,282 C348,284 378,264 392,248 C398,264 382,296 340,306 L298,306 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<circle cx="400" cy="242" r="11" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="408" cy="264" r="11" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="394" cy="284" r="11" fill="#22c55e" stroke="{S}" stroke-width="4.5"/>',
            # Iconic large domed alien cranium with sculpted ear-flaps & brow suture
            f'<path d="M168,176 C158,108 206,78 256,78 C306,78 354,108 344,176 C356,196 346,232 324,244 C306,272 284,282 256,282 C228,282 206,272 188,244 C166,232 156,196 168,176 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(224, 118, 32, 16, -18, 0.34),
            cel_shadow("M334,158 C346,210 318,262 268,278 C306,258 328,214 324,162 Z", 0.18),
            # Cranial vertical & horizontal alien sutures
            f'<path d="M256,82 L256,278 M172,174 Q256,158 340,174" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
            # Big glowing almond alien eyes
            f'<ellipse cx="218" cy="212" rx="22" ry="14" transform="rotate(24 218 212)" fill="{eye}" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="294" cy="212" rx="22" ry="14" transform="rotate(-24 294 212)" fill="{eye}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="212" cy="208" r="5" fill="#ffffff" opacity="0.9"/>',
            f'<circle cx="288" cy="208" r="5" fill="#ffffff" opacity="0.9"/>',
        ]
        return s

    if dex == 606:  # Beheeyem: tall tan trench-coat alien + flared hat dome + emerald eyes + RGB glowing fingers
        s += [
            # Slender dark-brown legs beneath trench-coat hem
            f'<path d="M214,358 L206,408 L234,408 L238,362 Z" fill="#451a03" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M298,358 L306,408 L278,408 L274,362 Z" fill="#451a03" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Flared trench-coat torso with high collar and lower split flaps
            f'<path d="M200,224 L312,224 L334,368 L280,380 L256,358 L232,380 L178,368 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Dark central vertical coat panel & collar trim
            f'<path d="M238,226 L274,226 L270,360 L256,352 L242,360 Z" fill="#451a03" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<path d="M196,246 L238,266 M316,246 L274,266" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
            cel_shadow("M304,232 L328,364 L288,374 L298,236 Z", 0.20),
            # Trench-coat sleeved arms raised forward with iconic RGB fingertip lights
            f'<path d="M200,248 C150,242 120,256 106,278 C118,298 156,300 194,284 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="98" cy="264" r="10.5" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="94" cy="286" r="10.5" fill="#facc15" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="110" cy="302" r="10.5" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<path d="M312,248 C362,242 392,256 406,278 C394,298 356,300 318,284 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="414" cy="264" r="10.5" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="418" cy="286" r="10.5" fill="#facc15" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="402" cy="302" r="10.5" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            # Wide flared hat-shaped alien head with dark central suture & sculpted ridge
            f'<path d="M138,154 C146,102 204,84 256,84 C308,84 366,102 374,154 C350,174 334,196 318,224 C294,242 218,242 194,224 C178,196 162,174 138,154 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(222, 114, 34, 14, -14, 0.28),
            f'<path d="M256,86 L256,236 M152,150 Q256,134 360,150" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
            # Piercing glowing green (or shiny pink) almond alien eyes
            f'<ellipse cx="218" cy="186" rx="22" ry="12" transform="rotate(20 218 186)" fill="{eye}" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="294" cy="186" rx="22" ry="12" transform="rotate(-20 294 186)" fill="{eye}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="212" cy="182" r="4.5" fill="#ffffff" opacity="0.9"/>',
            f'<circle cx="288" cy="182" r="4.5" fill="#ffffff" opacity="0.9"/>',
        ]
        return s

    if dex == 607:  # Litwick: cute melted-wax candle ghost + dripping wax bangs covering one eye + spirit flame
        s += [
            # Glowing purple/cyan ghost flame flickering atop candle wick
            f'<path d="M256,82 C294,116 314,166 286,204 C268,220 244,220 226,204 C198,166 220,126 242,108 C236,128 248,136 256,82 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M256,126 C276,148 282,180 266,200 C254,208 246,204 240,192 C232,174 242,148 256,126 Z" fill="{c3}" opacity="0.88"/>',
            f'<circle cx="256" cy="184" r="10" fill="#ffffff" opacity="0.65"/>',
            # Cute stubby melted-wax arms extending from sides
            f'<path d="M180,310 C142,306 130,334 152,350 C168,358 184,344 190,332 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M332,310 C370,306 382,334 360,350 C344,358 328,344 322,332 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Main rounded white wax candle cylinder body
            f'<path d="M186,230 C186,202 326,202 326,230 L334,376 C334,404 178,404 178,376 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_shadow("M314,234 L326,374 C324,394 282,400 248,398 C286,392 310,378 310,352 L306,238 Z", 0.16),
            # Glowing bright yellow right eye peeking cleanly out from beneath wax bangs
            f'<ellipse cx="290" cy="296" rx="18" ry="22" fill="{eye}" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="288" cy="296" rx="8" ry="11" fill="{S}"/>',
            f'<circle cx="282" cy="288" r="5" fill="#ffffff"/>',
            # Cute little smiling mouth below wax fringe
            f'<path d="M242,332 Q256,344 270,332" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
            # Signature dripping melted-wax hair bangs cascading over the left eye!
            f'<path d="M174,238 C178,196 334,196 338,238 C340,262 324,274 310,256 C298,274 280,268 274,254 C264,296 244,322 224,316 C206,310 202,284 198,268 C184,278 172,262 174,238 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_highlight(222, 224, 28, 10, -14, 0.45),
            # Subtle melted wax puddle base
            f'<path d="M170,384 C194,408 318,408 342,384 C324,396 188,396 170,384 Z" fill="{c3}" opacity="0.4"/>',
        ]
        return s

    if dex == 608:  # Lampent: Victorian black iron street-lamp ghost + glass globe + glowing inner flame + pointed hat
        s += [
            # Pointed black iron base finial & slim lamp torso
            f'<path d="M234,300 L278,300 L270,384 L256,416 L242,384 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="306" rx="34" ry="12" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            # Delicate curving ghostly wrought-iron arms floating outward
            f'<path d="M236,316 C180,312 136,282 114,244 C124,234 142,248 158,266 C180,288 210,294 238,298 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M276,316 C332,312 376,282 398,244 C388,234 370,248 354,266 C332,288 302,294 274,298 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Translucent icy-blue glass lantern globe head
            f'<circle cx="256" cy="236" r="76" fill="{c3}" stroke="{S}" stroke-width="8.5"/>',
            # Billowing inner purple/blue spirit flame burning inside the glass globe
            f'<path d="M256,166 C288,194 300,244 278,278 C264,294 248,294 234,278 C212,244 224,194 256,166 Z" fill="{c2}" opacity="0.92"/>',
            f'<path d="M256,196 C272,216 276,248 264,268 C256,274 248,274 242,262 C234,244 242,216 256,196 Z" fill="#ffffff" opacity="0.45"/>',
            cel_highlight(214, 206, 20, 12, -32, 0.55),
            cel_shadow("M324,218 C332,266 296,308 248,308 C288,298 318,264 320,218 Z", 0.16),
            # Glowing bright yellow circular lamp eyes
            f'<circle cx="226" cy="242" r="14" fill="{eye}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="286" cy="242" r="14" fill="{eye}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="222" cy="238" r="4" fill="#ffffff"/>',
            f'<circle cx="282" cy="238" r="4" fill="#ffffff"/>',
            # Iconic wide black domed Victorian street-lamp hat + pointed spire finial
            f'<path d="M134,186 C158,136 206,118 256,118 C306,118 354,136 378,186 C334,174 178,174 134,186 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M242,122 L256,64 L270,122 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="116" r="14" fill="{c1}" stroke="{S}" stroke-width="6"/>',
            cel_highlight(212, 146, 26, 8, -18, 0.24),
        ]
        return s

    if dex == 609:  # Chandelure: gothic wrought-iron chandelier + 5 blazing violet (or shiny orange!) flames + golden eyes
        s += [
            # Curved wrought-iron candelabra arms sweeping gracefully left & right
            f'<path d="M198,258 C144,262 112,298 92,256 C80,232 96,214 114,226 C128,236 122,258 148,256 C168,254 182,238 196,242 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M192,282 C154,306 132,344 106,334 C94,328 96,312 112,312 C128,312 146,294 184,272 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M314,258 C368,262 400,298 420,256 C432,232 416,214 398,226 C384,236 390,258 364,256 C344,254 330,238 316,242 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M320,282 C358,306 380,344 406,334 C418,328 416,312 400,312 C384,312 366,294 328,272 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Four blazing side-arm spirit flames (2 left, 2 right)
            f'<path d="M98,218 C76,184 94,142 110,124 C112,150 132,164 126,196 C122,212 110,222 98,218 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M106,204 C98,186 106,164 112,154 C116,172 122,190 112,206 Z" fill="{c3}"/>',
            f'<path d="M108,312 C90,286 102,256 116,244 C122,266 134,282 126,304 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M414,218 C436,184 418,142 402,124 C400,150 380,164 386,196 C390,212 402,222 414,218 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M406,204 C414,186 406,164 400,154 C396,172 390,190 400,206 Z" fill="{c3}"/>',
            f'<path d="M404,312 C422,286 410,256 396,244 C390,266 378,282 386,304 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Massive billowing central crown flame atop head
            f'<path d="M256,64 C298,104 324,158 292,200 C272,214 240,214 220,200 C188,158 214,104 256,64 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M256,104 C282,132 290,168 272,192 C260,200 252,200 240,192 C222,168 230,132 256,104 Z" fill="{c3}"/>',
            # Gothic finial base beneath orb
            f'<path d="M226,322 L286,322 L268,376 L256,412 L244,376 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Central ribbed glass orb head + black gothic iron cage stripes
            f'<circle cx="256" cy="264" r="66" fill="#e0f2fe" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M256,198 L256,330 M214,208 C196,248 196,282 214,320 M298,208 C316,248 316,282 298,320" fill="none" stroke="{c1}" stroke-width="8"/>',
            f'<path d="M206,198 L306,198 L294,180 L218,180 Z" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            cel_highlight(224, 232, 18, 10, -28, 0.50),
            # Iconic glowing golden eyes
            f'<circle cx="228" cy="264" r="15" fill="{eye}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="284" cy="264" r="15" fill="{eye}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="224" cy="259" r="4.5" fill="#ffffff"/>',
            f'<circle cx="280" cy="259" r="4.5" fill="#ffffff"/>',
        ]
        return s

    if dex == 610:  # Axew: adorable olive-green tusk dragon + dark neck collar + ivory tusks + head crest
        s += [
            # Sturdy pointed dragon tail behind
            f'<path d="M300,342 C348,348 386,326 394,294 C368,308 338,312 296,312 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Chunky clawed hind legs
            f'<path d="M196,356 C188,392 206,408 236,404 C246,396 242,374 234,358 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M316,356 C324,392 306,408 276,404 C266,396 270,374 278,358 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="196,400 206,412 214,402" fill="{c3}" stroke="{S}" stroke-width="3.5"/>',
            f'<polygon points="316,400 306,412 298,402" fill="{c3}" stroke="{S}" stroke-width="3.5"/>',
            # Chubby green torso + dark armored neck collar
            f'<ellipse cx="256" cy="316" rx="64" ry="66" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_shadow("M314,290 C324,334 296,374 248,378 C286,368 308,334 306,292 Z", 0.18),
            f'<path d="M196,258 C218,284 294,284 316,258 L322,286 C294,312 218,312 190,286 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Cute little clawed fore-arms
            f'<path d="M196,294 C162,306 154,328 172,340 C186,342 200,328 208,316 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M316,294 C350,306 358,328 340,340 C326,342 312,328 304,316 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Swept helmet-like crested dragon head
            f'<path d="M198,162 C214,104 256,88 268,94 C284,102 296,124 314,162 C332,194 328,244 296,262 C272,274 240,274 216,262 C184,244 180,194 198,162 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M256,94 L256,154" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
            cel_highlight(232, 148, 22, 12, -24, 0.28),
            # Signature big ivory-white tusks curving out from both cheeks!
            f'<path d="M198,226 C158,230 132,216 122,194 C138,238 164,258 206,250 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M314,226 C354,230 380,216 390,194 C374,238 348,258 306,250 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Cute expressive red dragon eyes + snout grin
            *cute_eyes(224, 288, 206, r=13.5, iris=eye, sclera="#ffffff"),
            f'<path d="M236,242 Q256,254 276,242" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 611:  # Fraxure: fierce bipedal armored tusk-dragon + double crimson-edged jaw blades + spiked crest
        s += [
            # Muscular banded dragon tail curving right
            f'<path d="M298,334 C358,342 406,312 420,262 C392,286 352,296 302,296 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="376,312 422,260 398,316" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Heavy clawed legs with slate knee plates
            f'<path d="M188,334 C172,374 186,408 224,408 C240,400 238,370 232,344 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M324,334 C340,374 326,408 288,408 C272,400 274,370 280,344 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="206" cy="368" rx="18" ry="12" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<ellipse cx="306" cy="368" rx="18" ry="12" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            # Armored slate-gray torso & crimson belly bands
            f'<path d="M192,232 C178,290 192,354 256,362 C320,354 334,290 320,232 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M214,254 L298,254 L292,334 L256,348 L220,334 Z" fill="{c1}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<path d="M222,280 L290,280 M226,308 L286,308" stroke="{c3}" stroke-width="7" stroke-linecap="round"/>',
            cel_shadow("M312,240 C328,292 312,346 266,358 C298,342 312,296 304,244 Z", 0.22),
            # Sharp clawed gauntlets raised in battle pose
            f'<path d="M192,256 C148,266 132,298 152,320 C172,326 190,308 200,292 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="146,308 124,322 152,324 138,342 164,324" fill="{c3}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<path d="M320,256 C364,266 380,298 360,320 C340,326 322,308 312,292 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="366,308 388,322 360,324 374,342 348,324" fill="{c3}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            # Helmeted crested dragon head with swept-back ear spines
            f'<polygon points="212,138 176,94 234,126 256,82 278,126 336,94 300,138" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M196,154 C202,118 310,118 316,154 C324,196 312,238 256,246 C200,238 188,196 196,154 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(234, 146, 22, 10, -20, 0.28),
            # Iconic massive crimson-edged battle tusks jutting horizontally from jaw!
            f'<path d="M206,204 C154,196 114,206 96,232 C128,246 170,240 214,228 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M114,226 C144,234 174,230 206,220" fill="none" stroke="#ffffff" stroke-width="4" opacity="0.55" stroke-linecap="round"/>',
            f'<path d="M306,204 C358,196 398,206 416,232 C384,246 342,240 298,228 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M398,226 C368,234 338,230 306,220" fill="none" stroke="#ffffff" stroke-width="4" opacity="0.55" stroke-linecap="round"/>',
            *fierce_eyes(224, 288, 178, w=30, h=16, iris=eye, sclera="#fef08a"),
        ]
        return s

    if dex == 612:  # Haxorus: iconic armored golden (or shiny jet-black!) axe-jaw dragon + twin crimson battle-axes
        s += [
            # Heavy armored tail sweeping right with crimson axe-blade tip
            f'<path d="M304,334 C364,344 416,312 434,254 C402,282 362,296 306,294 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="392,298 446,242 426,312" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Armored muscular legs + heavy 3-clawed feet
            f'<path d="M182,324 C162,368 176,412 222,412 C238,402 238,368 232,338 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M330,324 C350,368 336,412 290,412 C274,402 274,368 280,338 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="184,404 196,422 208,408 220,420 226,406" fill="{c3}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<polygon points="328,404 316,422 304,408 292,420 286,406" fill="{c3}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            # Broad plated dragon torso + segmented dark chest & abdomen armor
            f'<path d="M188,224 C170,282 186,356 256,366 C326,356 342,282 324,224 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M214,234 L298,234 L292,344 L256,358 L220,344 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M222,264 L290,264 M224,292 L288,292 M228,320 L284,320" stroke="{c1}" stroke-width="6" stroke-linecap="round"/>',
            cel_shadow("M314,232 C336,288 320,346 272,362 C304,344 320,294 308,238 Z", 0.24),
            # Spiked armored shoulder pauldrons & sharp clawed forearms
            f'<polygon points="188,232 140,214 156,268 188,266" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="324,232 372,214 356,268 324,266" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M180,264 C144,284 140,316 164,332 C180,334 194,316 202,296 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M332,264 C368,284 372,316 348,332 C332,334 318,316 310,296 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Tall armored neck + crested helmet head
            f'<polygon points="222,126 256,66 290,126 276,144 236,144" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M204,142 C214,114 298,114 308,142 C318,184 304,226 256,236 C208,226 194,184 204,142 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M242,102 L256,82 L270,102 L262,138 L250,138 Z" fill="{c3}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            cel_highlight(236, 146, 18, 9, -22, 0.30),
            # SIGNATURE MASSIVE CRIMSON DOUBLE-EDGED BATTLE-AXE TUSKS!
            f'<path d="M214,192 C164,174 102,166 64,198 C76,238 118,256 164,238 C186,230 204,222 218,216 Z" fill="{c3}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M78,200 C104,226 144,234 186,216" fill="none" stroke="#ffffff" stroke-width="4.5" opacity="0.52" stroke-linecap="round"/>',
            f'<path d="M298,192 C348,174 410,166 448,198 C436,238 394,256 348,238 C326,230 308,222 294,216 Z" fill="{c3}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M434,200 C408,226 368,234 326,216" fill="none" stroke="#ffffff" stroke-width="4.5" opacity="0.52" stroke-linecap="round"/>',
            *fierce_eyes(228, 284, 166, w=28, h=15, iris=eye, sclera="#fef08a"),
        ]
        return s

    if dex == 613:  # Cubchoo: adorable polar-bear cub + baby-blue torso + huge iconic sky-blue dripping snot-drop
        s += [
            # Cute round baby-blue cub hind feet
            f'<ellipse cx="204" cy="388" rx="34" ry="22" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="308" cy="388" rx="34" ry="22" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="204" cy="390" r="10" fill="{c3}" opacity="0.65"/>',
            f'<circle cx="308" cy="390" r="10" fill="{c3}" opacity="0.65"/>',
            # Plump baby-blue furry lower torso
            f'<path d="M180,282 C168,342 194,394 256,396 C318,394 344,342 332,282 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_shadow("M324,290 C336,342 310,388 260,394 C296,382 320,342 316,292 Z", 0.16),
            # Cute outstretched cub arms
            f'<path d="M186,294 C144,296 130,322 146,342 C162,350 184,338 194,324 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M326,294 C368,296 382,322 366,342 C350,350 328,338 318,324 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Fluffy round polar-bear ears + big snowy white head
            f'<circle cx="176" cy="146" r="32" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="176" cy="146" r="16" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="336" cy="146" r="32" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="336" cy="146" r="16" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            f'<path d="M160,214 C160,148 206,120 256,120 C306,120 352,148 352,214 C352,268 314,298 256,298 C198,298 160,268 160,214 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Fluffy cheek-fur spikes along bottom of white head
            f'<path d="M174,264 L196,296 L224,284 L256,304 L288,284 L316,296 L338,264" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            cel_highlight(222, 154, 30, 14, -20, 0.45),
            # Expressive shivering cute eyes + button bear nose
            *cute_eyes(212, 300, 212, r=14, iris=eye, sclera="#ffffff"),
            f'<ellipse cx="256" cy="236" rx="18" ry="13" fill="{S}"/>',
            f'<ellipse cx="250" cy="232" rx="6" ry="3.5" fill="#ffffff" opacity="0.45"/>',
            # ICONIC HUGE SHINY TRANSLUCENT SKY-BLUE SNOT-DROP!
            f'<path d="M262,244 C284,268 292,312 270,334 C252,348 230,336 234,308 C238,284 252,264 262,244 Z" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            cel_highlight(252, 304, 7, 16, 12, 0.55),
        ]
        return s

    if dex == 614:  # Beartic: massive snowy polar bear + jagged translucent icicle beard + icy blue claws
        s += [
            # Massive hunched frosty back-shoulder hump
            f'<path d="M148,186 C176,120 336,120 364,186 C394,250 384,334 344,376 L168,376 C128,334 118,250 148,186 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_highlight(208, 158, 38, 16, -22, 0.44),
            cel_shadow("M356,196 C386,258 374,332 336,374 L298,374 C338,334 358,262 344,196 Z", 0.16),
            # Icy-blue lower furred pelvis & stout polar bear hind legs
            f'<path d="M174,334 L338,334 L330,404 L274,404 L268,368 L244,368 L238,404 L182,404 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="184,402 194,418 206,404 218,418 228,404" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<polygon points="284,404 294,418 306,404 318,418 328,402" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            # Huge muscular polar-bear forearms with razor ice-blue claws
            f'<path d="M158,214 C104,236 86,294 114,340 C138,354 170,340 184,310 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="110,334 92,366 126,348 120,378 148,350 156,376 168,340" fill="{c3}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<path d="M354,214 C408,236 426,294 398,340 C374,354 342,340 328,310 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="402,334 420,366 386,348 392,378 364,350 356,376 344,340" fill="{c3}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            # Polar bear ears + sculpted white head + icy forehead ridges
            f'<circle cx="198" cy="128" r="24" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="314" cy="128" r="24" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M194,148 C206,108 306,108 318,148 C326,188 310,224 256,232 C202,224 186,188 194,148 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Sleek bear muzzle & dark nose
            f'<ellipse cx="256" cy="204" rx="34" ry="24" fill="{c1}" stroke="{S}" stroke-width="6"/>',
            f'<polygon points="240,188 272,188 256,206" fill="{S}" stroke="{S}" stroke-width="3" stroke-linejoin="round"/>',
            # ICONIC JAGGED TRANSLUCENT ICICLE BEARD hanging sharply from chin!
            f'<polygon points="204,214 218,274 236,246 256,314 276,246 294,274 308,214 282,228 256,222 230,228" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="236,236 256,296 276,236 256,248" fill="{c3}" opacity="0.65"/>',
            *fierce_eyes(224, 288, 166, w=30, h=15, iris=eye, sclera="#ffffff"),
        ]
        return s

    if dex == 615:  # Cryogonal: ornate 6-pointed crystalline snowflake + glowing cyan/orange eyes + icy chains
        s += [
            # Floating crystalline ice-chain tendrils on lower left & right
            f'<path d="M164,336 L112,374 L132,396 L184,358 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M348,336 L400,374 L380,396 L328,358 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Six symmetrical faceted snowflake crystal spikes radiating from center
            f'<polygon points="256,56 280,108 266,136 246,136 232,108" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="256,456 280,404 266,376 246,376 232,404" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="84,158 142,158 164,186 154,204 124,202" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="428,158 370,158 348,186 358,204 388,202" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="84,354 124,310 154,308 164,326 142,354" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="428,354 388,310 358,308 348,326 370,354" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Outer hexagonal ice-crystal rim
            f'<polygon points="256,120 374,188 374,324 256,392 138,324 138,188" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Inner darker-blue faceted crystal ring
            f'<polygon points="256,148 348,202 348,310 256,364 164,310 164,202" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Pale frosty inner hexagon face plate
            f'<polygon points="256,174 322,212 322,298 256,336 190,298 190,212" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            cel_highlight(224, 198, 26, 10, -28, 0.55),
            cel_shadow("M320,212 L320,298 L256,336 L296,294 L304,218 Z", 0.18),
            # Sharp angry crystalline brow + glowing cyan (or shiny fiery orange!) eyes
            f'<path d="M196,226 L246,246 L256,236 L266,246 L316,226" fill="none" stroke="{S}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<polygon points="204,242 244,254 236,274 206,266" fill="{eye}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<polygon points="308,242 268,254 276,274 306,266" fill="{eye}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<circle cx="218" cy="254" r="4" fill="#ffffff"/>',
            f'<circle cx="294" cy="254" r="4" fill="#ffffff"/>',
            # Jagged icy crystal frown mouth
            f'<polygon points="214,296 234,284 256,298 278,284 298,296 278,314 256,304 234,314" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 616:  # Shelmet: spiral knight-visor helmet shell + dark visor slit + lime eyes + puffy pink lips
        s += [
            # Rear coiled spiral turret of knight-helmet shell
            f'<path d="M294,164 C368,176 410,236 394,306 C380,354 334,380 282,374 Z" fill="{c3}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M332,202 C368,224 374,274 348,308 C332,324 308,320 302,300 C298,282 316,272 328,284" fill="none" stroke="{S}" stroke-width="6.5" stroke-linecap="round"/>',
            # Main domed metallic knight-helmet shell
            f'<path d="M126,282 C122,188 184,126 264,132 C340,138 380,204 366,286 C356,348 306,386 232,384 C164,382 130,342 126,282 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Sculpted central armor ridge crest atop helmet
            f'<path d="M206,142 C242,116 292,126 322,162 L298,184 C272,158 236,154 206,168 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            cel_highlight(212, 186, 36, 14, -24, 0.42),
            cel_shadow("M358,244 C362,318 312,376 238,380 C294,368 338,320 344,248 Z", 0.20),
            # Horizontal knight-visor cavity revealing face inside
            f'<path d="M128,256 C168,236 276,236 312,262 C308,304 282,326 226,326 C168,326 134,302 128,256 Z" fill="{S}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Armored rivet trim along visor brow
            f'<path d="M132,250 C174,228 276,228 314,254" fill="none" stroke="{c3}" stroke-width="8" stroke-linecap="round"/>',
            # Wide glowing yellow-green snail eyes peering out from inside the helmet
            f'<ellipse cx="186" cy="278" rx="18" ry="20" fill="{eye}" stroke="{S}" stroke-width="4.5"/>',
            f'<ellipse cx="256" cy="278" rx="18" ry="20" fill="{eye}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="184" cy="278" r="7.5" fill="{S}"/>',
            f'<circle cx="254" cy="278" r="7.5" fill="{S}"/>',
            f'<circle cx="179" cy="272" r="4" fill="#ffffff"/>',
            f'<circle cx="249" cy="272" r="4" fill="#ffffff"/>',
            # Signature big puffy pink Shelmet lips peeking out of the lower visor!
            f'<path d="M174,320 C196,302 246,302 268,320 C276,338 254,358 221,358 C188,358 166,338 174,320 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M182,330 Q221,342 260,330" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
            cel_highlight(206, 320, 12, 5, -10, 0.42),
        ]
        return s

    if dex == 617:  # Accelgor: sleek ninja-bug + swept helmet hood + crossed pink bandage-wraps & flowing scarf ribbons
        s += [
            # Flowing twin magenta-pink ninja scarf ribbons whipping out to the right
            f'<path d="M294,206 C356,184 416,192 442,226 C406,232 374,224 316,238 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M292,232 C352,240 404,274 422,314 C384,304 352,276 298,262 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Swept-back pointed shinobi helmet crest curling high behind head
            f'<path d="M204,174 C194,104 246,66 322,74 C298,108 314,142 292,184 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M242,108 C264,96 286,96 300,104" fill="none" stroke="{c3}" stroke-width="6" stroke-linecap="round"/>',
            # Tapered agile ninja body wrapped tightly in crossed pink bandages
            f'<path d="M196,214 L306,214 L294,354 L256,418 L218,354 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Bold crisscrossed magenta-pink shinobi torso bandages
            f'<path d="M196,236 L304,264 L300,288 L198,260 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M302,292 L202,324 L208,348 L296,318 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M214,356 L292,374 L276,396 L228,382 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Crossed ninja arms tucked coolly across chest
            f'<path d="M192,224 C156,248 164,296 218,302 L262,282 C226,274 202,256 206,236 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M312,224 C348,248 340,296 286,302 L242,282 C278,274 302,256 298,236 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Dark ninja head + high pink neck wrap
            f'<path d="M194,162 C200,118 302,118 308,162 C312,202 290,228 252,232 C214,228 190,202 194,162 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M190,210 Q252,234 314,210 L308,236 Q252,258 196,236 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            cel_highlight(224, 146, 20, 9, -24, 0.28),
            # Sharp golden-yellow ninja visor-eyes + star-shaped yellow shuriken forehead emblem
            f'<polygon points="252,132 258,144 270,148 258,152 252,164 246,152 234,148 246,144" fill="{c3}" stroke="{S}" stroke-width="3.5"/>',
            *fierce_eyes(224, 280, 182, w=32, h=16, iris=eye, sclera="#ffffff"),
        ]
        return s

    if dex == 618:  # Stunfisk: flat undulating mud-flounder trap fish + yellow exclamation back marks + cheeky smirk
        s += [
            # Flat undulating mud-fish diamond silhouette spreading wide
            f'<path d="M68,266 C108,208 188,184 268,188 C332,192 384,214 424,254 C446,276 426,314 388,330 C324,358 214,366 138,334 C92,314 54,288 68,266 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Darker mud-brown wavy perimeter ruffle & rim shading
            f'<path d="M98,274 C144,218 228,208 312,220 C366,228 402,252 414,274 C382,316 306,338 216,334 C154,330 114,306 98,274 Z" fill="{c1}" stroke="{c3}" stroke-width="6"/>',
            cel_highlight(192, 224, 46, 14, -8, 0.22),
            cel_shadow("M120,316 C206,356 328,354 416,294 C368,336 244,352 146,326 Z", 0.20),
            # Iconic upturned yellow (or shiny sky-blue!) tail fin on left
            f'<path d="M74,264 C46,232 54,196 86,204 C102,214 108,238 100,260 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M68,224 L92,246" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
            # Signature yellow exclamation-mark / electric organ pattern across flat back!
            f'<path d="M148,256 L224,244 L232,268 L156,280 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="252" r="14" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M188,298 L256,290 L262,310 L194,318 Z" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            # Dark brown mud-camo blotches
            f'<ellipse cx="142" cy="226" rx="18" ry="10" fill="{c3}" opacity="0.8"/>',
            f'<ellipse cx="308" cy="212" rx="22" ry="11" fill="{c3}" opacity="0.8"/>',
            f'<ellipse cx="304" cy="318" rx="20" ry="10" fill="{c3}" opacity="0.8"/>',
            # Comical wide-set flat flounder eyes perched near the right/front edge
            f'<ellipse cx="328" cy="256" rx="20" ry="14" fill="#ffffff" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="332" cy="256" r="6" fill="{eye}"/>',
            f'<ellipse cx="378" cy="242" rx="17" ry="12" fill="#ffffff" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="382" cy="242" r="5.5" fill="{eye}"/>',
            # Signature cheeky yellow-rimmed Stunfisk smirk!
            f'<path d="M322,292 C348,308 394,302 414,282 C398,314 352,322 322,292 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<path d="M330,296 Q374,308 408,286" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 619:  # Mienfoo: nimble kung-fu weasel + yellow coat + crimson forearms/legs/tail-tip + martial stance
        s += [
            # Flowing tail sweeping up right with crimson tip
            f'<path d="M294,328 C356,336 398,296 390,248 C372,262 346,292 296,304 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M358,284 C382,272 396,258 390,244 C374,250 360,264 348,276 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Agile crimson martial-arts hind legs in balanced fighting stance
            f'<path d="M214,330 C190,362 184,394 202,410 L230,406 C228,382 238,360 246,340 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M294,330 C324,358 334,392 316,410 L286,406 C288,382 276,358 266,340 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Slender yellow torso with cream belly patch
            f'<path d="M212,248 C202,292 212,340 256,346 C300,340 310,292 300,248 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="298" rx="28" ry="38" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            cel_shadow("M296,254 C306,296 294,334 264,344 C286,330 294,296 288,256 Z", 0.18),
            # Kung-fu arms with crimson cuffs/sleeves (left palm raised high, right arm striking forward!)
            f'<path d="M214,264 C168,246 138,214 148,186 C164,186 184,218 214,242 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="152" cy="186" r="14" fill="{c1}" stroke="{S}" stroke-width="5.5"/>',
            f'<path d="M298,266 C344,262 376,274 386,294 C370,308 336,304 298,292 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="384" cy="292" r="14" fill="{c1}" stroke="{S}" stroke-width="5.5"/>',
            # Pointed weasel ears with crimson tips + whiskered martial head
            f'<path d="M206,166 C180,122 186,96 218,124 L230,154 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="190,116 208,118 200,136" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            f'<path d="M306,166 C332,122 326,96 294,124 L282,154 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="322,116 304,118 312,136" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            f'<path d="M196,192 C196,144 316,144 316,192 C316,236 286,256 256,256 C226,256 196,236 196,192 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Whisker cheek tufts + cream snout + red forehead mark
            f'<path d="M196,216 L166,226 L198,232 M316,216 L346,226 L314,232" fill="{c1}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="222" rx="22" ry="14" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<ellipse cx="256" cy="214" rx="8" ry="5" fill="{c2}"/>',
            cel_highlight(232, 166, 22, 10, -18, 0.34),
            *fierce_eyes(228, 284, 194, w=28, h=16, iris=eye, sclera="#ffffff"),
            f'<path d="M244,234 Q256,242 268,234" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 620:  # Mienshao: graceful white martial-arts ermine + flowing royal-purple ribbon whip-sleeves
        s += [
            # Long sweeping purple-tufted tail curving gracefully right
            f'<path d="M286,334 C346,356 410,336 426,282 C398,306 352,320 292,310 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Slender graceful purple martial-arts legs
            f'<path d="M222,334 C208,370 206,400 222,414 L244,410 C240,384 246,360 250,342 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M290,334 C306,370 310,400 294,414 L270,410 C274,384 268,360 264,342 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Sleek snowy-white torso + golden-yellow collar scarf
            f'<path d="M218,228 C206,278 214,336 256,348 C298,336 306,278 294,228 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M214,228 Q256,256 298,228 L294,250 Q256,276 218,250 Z" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            cel_shadow("M292,238 C302,284 292,332 264,346 C284,332 292,286 286,242 Z", 0.16),
            # SIGNATURE LONG FLOWING PURPLE SILK WHIP-SLEEVES billowing outward!
            f'<path d="M218,246 C158,236 106,246 84,294 C72,324 94,358 118,370 C104,332 122,298 164,292 C188,288 206,278 218,270 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M120,262 C154,256 184,260 206,258" fill="none" stroke="{c3}" stroke-width="6.5" stroke-linecap="round"/>',
            f'<path d="M294,246 C354,236 406,246 428,294 C440,324 418,358 394,370 C408,332 390,298 348,292 C324,288 306,278 294,270 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M392,262 C358,256 328,260 306,258" fill="none" stroke="{c3}" stroke-width="6.5" stroke-linecap="round"/>',
            # Sweeping long cheek/ear whiskers + sleek white head
            f'<path d="M216,158 C174,116 146,112 136,136 C164,142 186,162 210,180 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M296,158 C338,116 366,112 376,136 C348,142 326,162 302,180 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M208,180 C210,136 302,136 304,180 C304,218 282,238 256,238 C230,238 208,218 208,180 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Long drooping mustache/cheek whiskers + forehead gold gem
            f'<path d="M214,204 C178,212 152,226 140,248 M298,204 C334,212 360,226 372,248" fill="none" stroke="{S}" stroke-width="7" stroke-linecap="round"/>',
            f'<path d="M214,204 C178,212 152,226 140,248 M298,204 C334,212 360,226 372,248" fill="none" stroke="{c1}" stroke-width="3.5" stroke-linecap="round"/>',
            f'<polygon points="256,144 264,158 256,172 248,158" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            cel_highlight(236, 162, 18, 8, -22, 0.42),
            *fierce_eyes(232, 280, 188, w=26, h=14, iris=eye, sclera="#ffffff"),
            f'<path d="M246,214 Q256,222 266,214" fill="none" stroke="{S}" stroke-width="4" stroke-linecap="round"/>',
        ]
        return s

    if dex == 621:  # Druddigon: jagged cave gargoyle dragon + cobalt blue body + fiery crimson rocky head & spiked wings
        s += [
            # Jagged spiked gargoyle wings spreading wide left & right
            f'<polygon points="196,236 86,154 74,234 114,248 92,294 148,288 188,302" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="86,154 114,198 158,216 146,184" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="316,236 426,154 438,234 398,248 420,294 364,288 324,302" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="426,154 398,198 354,216 366,184" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Spiked dragon tail curving right with red dorsal spikes
            f'<path d="M306,338 C362,354 410,334 426,294 C394,312 356,314 310,308 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="366,320 384,296 394,316" fill="{c2}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            # Heavy blue legs + crimson clawed feet
            f'<path d="M188,334 C174,372 186,408 224,408 C240,398 238,370 232,344 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M324,334 C338,372 326,408 288,408 C272,398 274,370 280,344 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="184,400 198,420 212,404 224,418 230,402" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<polygon points="328,400 314,420 300,404 288,418 282,402" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            # Rugged blue torso + segmented golden-yellow belly armor
            f'<path d="M192,226 C176,282 190,356 256,364 C322,356 336,282 320,226 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M220,248 L292,248 L286,342 L256,356 L226,342 Z" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<path d="M224,278 L288,278 M226,306 L286,306 M230,332 L282,332" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
            cel_shadow("M312,236 C330,288 316,346 272,360 C302,344 316,294 306,242 Z", 0.22),
            # Spiked forearms with crimson claws
            f'<path d="M192,256 C154,274 146,308 168,326 C184,328 196,312 204,292 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M320,256 C358,274 366,308 344,326 C328,328 316,312 308,292 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # ICONIC JAGGED CRIMSON (OR SHINY ORANGE!) ROCK-SPIKED DRAGON HEAD!
            f'<polygon points="184,158 158,112 208,132 228,84 256,120 284,84 304,132 354,112 328,158 342,196 312,216 256,238 200,216 170,196" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(232, 146, 22, 10, -20, 0.30),
            *fierce_eyes(224, 288, 174, w=32, h=17, iris="#0f172a", sclera=eye),
            # Jagged fanged dragon snarl
            f'<path d="M222,208 L236,220 L248,208 L264,208 L276,220 L290,208" fill="none" stroke="#ffffff" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 622:  # Golett: cute sculpted clay-automaton golem + glowing golden spiral chest seal + crested helm
        s += [
            # Chunky terracotta clay boots
            f'<path d="M192,350 L244,350 L240,408 L184,408 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M268,350 L320,350 L328,408 L272,408 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<line x1="188" y1="382" x2="242" y2="382" stroke="{c2}" stroke-width="6"/>',
            f'<line x1="270" y1="382" x2="324" y2="382" stroke="{c2}" stroke-width="6"/>',
            # Broad armored terracotta torso with recessed dark-teal core joints
            f'<path d="M180,224 L332,224 L318,354 L194,354 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Glowing energy crack peeking beneath chest seal
            f'<polygon points="244,234 268,234 260,312 248,312" fill="{eye}" opacity="0.9"/>',
            # Iconic golden spiral energy-seal strap across chest!
            f'<path d="M188,244 L324,294 L318,320 L182,270 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="282" r="24" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<path d="M256,268 C268,268 270,286 256,288 C244,290 242,276 252,274" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
            cel_shadow("M314,230 L306,348 L274,348 L296,232 Z", 0.20),
            # Chunky cylindrical golem fists with golden cuffs
            f'<path d="M180,236 C138,244 120,282 128,328 C144,342 172,334 182,306 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<line x1="130" y1="296" x2="176" y2="306" stroke="{c2}" stroke-width="6.5"/>',
            f'<path d="M332,236 C374,244 392,282 384,328 C368,342 340,334 330,306 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<line x1="382" y1="296" x2="336" y2="306" stroke="{c2}" stroke-width="6.5"/>',
            # Crested automaton helmet head + glowing circular eyes
            f'<path d="M244,124 L256,88 L268,124 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M196,174 C196,126 316,126 316,174 L310,224 L202,224 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<rect x="206" y="168" width="100" height="36" rx="14" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            cel_highlight(224, 146, 20, 8, -18, 0.34),
            f'<circle cx="232" cy="186" r="11" fill="{eye}" stroke="{S}" stroke-width="3.5"/>',
            f'<circle cx="280" cy="186" r="11" fill="{eye}" stroke="{S}" stroke-width="3.5"/>',
            f'<circle cx="229" cy="183" r="3.5" fill="#ffffff"/>',
            f'<circle cx="277" cy="183" r="3.5" fill="#ffffff"/>',
        ]
        return s

    if dex == 623:  # Golurk: colossal ancient mecha-golem + broad spiked shoulders + diagonal chest seal + pleated skirt
        s += [
            # Heavy rocket-boot armored legs
            f'<path d="M174,334 L240,334 L236,416 L162,416 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M272,334 L338,334 L350,416 L276,416 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<line x1="168" y1="384" x2="238" y2="384" stroke="{c2}" stroke-width="7"/>',
            f'<line x1="274" y1="384" x2="344" y2="384" stroke="{c2}" stroke-width="7"/>',
            # Armored pleated waist-skirt (gladiator tassets)
            f'<polygon points="178,308 334,308 352,360 284,352 256,374 228,352 160,360" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M176,320 L336,320" stroke="{c2}" stroke-width="8" stroke-linecap="round"/>',
            # Massive broad armored mecha-torso + shoulder pauldrons with golden spikes
            f'<path d="M140,188 L372,188 L334,316 L178,316 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="154,188 124,142 186,168" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="358,188 388,142 326,168" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Glowing energy core fissure behind golden chest seal!
            f'<polygon points="244,200 268,200 262,304 250,304" fill="{eye}"/>',
            f'<path d="M168,206 L344,274 L334,298 L158,230 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="256,226 280,252 256,278 232,252" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="252" r="10" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            cel_shadow("M352,194 L326,312 L292,312 L322,196 Z", 0.22),
            # Enormous armored fists with golden gauntlets
            f'<path d="M144,204 C98,218 82,270 96,330 C118,348 152,338 164,300 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<line x1="94" y1="292" x2="156" y2="302" stroke="{c2}" stroke-width="7.5"/>',
            f'<path d="M368,204 C414,218 430,270 416,330 C394,348 360,338 348,300 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<line x1="418" y1="292" x2="356" y2="302" stroke="{c2}" stroke-width="7.5"/>',
            # Knight-automaton crested helmet head + blazing glowing eyes
            f'<polygon points="244,126 256,74 268,126" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M206,154 C208,118 304,118 306,154 L300,196 L212,196 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<rect x="216" y="150" width="80" height="30" rx="10" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            cel_highlight(232, 134, 18, 7, -18, 0.36),
            f'<circle cx="238" cy="165" r="9.5" fill="{eye}"/>',
            f'<circle cx="274" cy="165" r="9.5" fill="{eye}"/>',
            f'<circle cx="236" cy="162" r="3" fill="#ffffff"/>',
            f'<circle cx="272" cy="162" r="3" fill="#ffffff"/>',
        ]
        return s

    if dex == 624:  # Pawniard: blade-soldier + crimson (or shiny cobalt!) armor + silver helmet axe & wrist blades
        s += [
            # Pointed armored black-and-red legs
            f'<path d="M214,340 L204,412 L234,406 L242,346 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M298,340 L308,412 L278,406 L270,346 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Segmented crimson (or shiny blue) armored torso with silver horizontal rib-blades
            f'<path d="M206,238 L306,238 L296,348 L256,364 L216,348 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<rect x="226" y="246" width="60" height="92" rx="12" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            # Twin razor silver rib-blades jutting from sides of torso
            f'<polygon points="214,274 168,266 212,292" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="216,312 174,308 216,328" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="298,274 344,266 300,292" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="296,312 338,308 296,328" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Sharp black arms equipped with gleaming silver twin wrist-blades!
            f'<path d="M208,248 L150,280 L166,298 L214,272 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="154,284 94,328 168,302" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M304,248 L362,280 L346,298 L298,272 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="358,284 418,328 344,302" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Iconic vertical silver axe-blade crest atop domed crimson helmet
            f'<path d="M244,132 L256,64 L276,104 L268,136 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M196,176 C196,120 316,120 316,176 C316,220 288,244 256,244 C224,244 196,220 196,176 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(224, 150, 22, 10, -24, 0.34),
            cel_shadow("M310,168 C316,208 292,238 258,242 C286,232 304,206 304,170 Z", 0.20),
            # Dark triangular face visor + piercing golden eyes
            f'<polygon points="208,184 304,184 286,232 256,242 226,232" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            *fierce_eyes(232, 280, 204, w=28, h=15, iris="#0f172a", sclera=eye),
        ]
        return s

    if dex == 625:  # Bisharp: commanding samurai-blade general + golden-silver crescent axe crest + huge arm & chest blades
        s += [
            # Tall armored greaves with shin blades
            f'<path d="M206,334 L188,416 L224,412 L240,344 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="196,358 166,374 196,386" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<path d="M306,334 L324,416 L288,412 L272,344 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="316,358 346,374 316,386" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Armored crimson (or shiny cobalt!) chest & spiked shoulder pauldrons
            f'<path d="M196,216 L316,216 L300,342 L256,360 L212,342 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<rect x="224" y="224" width="64" height="114" rx="10" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            f'<polygon points="196,216 146,196 168,246 202,244" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="316,216 366,196 344,246 310,244" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Iconic double-layered gleaming silver rib-blades wrapping front chest!
            f'<polygon points="192,258 144,248 256,282 368,248 320,258 256,266" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="198,298 156,292 256,322 356,292 314,298 256,306" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Razor-bladed warrior arms striking outward
            f'<path d="M188,242 L134,284 L154,302 L202,268 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="140,286 68,342 158,306" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M324,242 L378,284 L358,302 L310,268 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="372,286 444,342 354,306" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # ICONIC GOLDEN-AND-SILVER DOUBLE CRESCENT AXE HELMET CREST!
            f'<path d="M256,126 L210,72 C242,54 270,54 302,72 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M230,96 C246,84 266,84 282,96 L268,128 L244,128 Z" fill="{eye}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Samurai crimson helmet + menacing black visor & yellow eyes
            f'<path d="M204,164 C206,118 306,118 308,164 C308,204 284,226 256,226 C228,226 204,204 204,164 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="214,170 298,170 284,216 256,226 228,216" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            cel_highlight(232, 140, 20, 8, -20, 0.34),
            *fierce_eyes(234, 278, 190, w=28, h=14, iris="#0f172a", sclera=eye),
        ]
        return s

    if dex == 626:  # Bouffalant: mighty afro-bison + huge dark fluffy afro + curved horns adorned with golden rings
        s += [
            # Tufted bison tail swishing right
            f'<path d="M352,292 C398,292 414,254 406,232" fill="none" stroke="{S}" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M352,292 C398,292 414,254 406,232" fill="none" stroke="{c1}" stroke-width="7" stroke-linecap="round"/>',
            f'<ellipse cx="408" cy="224" rx="18" ry="14" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            # Sturdy quadruped bison legs with dark hooves
            f'<path d="M162,332 L156,408 L194,408 L202,336 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M226,336 L224,404 L256,404 L260,336 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M306,334 L310,408 L348,408 L344,330 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<rect x="156" y="390" width="38" height="18" rx="4" fill="{S}"/>',
            f'<rect x="224" y="388" width="32" height="16" rx="4" fill="{S}"/>',
            f'<rect x="310" y="390" width="38" height="18" rx="4" fill="{S}"/>',
            # Massive muscular brown bison body & thick shaggy shoulder coat
            f'<path d="M148,244 C156,192 264,186 346,216 C378,242 380,318 344,344 L162,344 C132,324 134,274 148,244 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_shadow("M358,236 C378,274 370,322 336,342 L288,342 C332,322 354,282 346,238 Z", 0.20),
            # Curved massive ivory bull horns with ICONIC TWIN GOLDEN RINGS on each horn!
            f'<path d="M156,184 C98,176 74,140 84,104 C98,128 124,146 170,152 Z" fill="#e2e8f0" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M108,144 L126,164 M130,152 L144,174" stroke="{c3}" stroke-width="11" stroke-linecap="round"/>',
            f'<path d="M276,184 C334,176 358,140 348,104 C334,128 308,146 262,152 Z" fill="#e2e8f0" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M324,144 L306,164 M302,152 L288,174" stroke="{c3}" stroke-width="11" stroke-linecap="round"/>',
            # ICONIC HUGE PUFFY SCULPTED AFRO MANE!
            f'<path d="M132,216 C106,184 124,132 162,120 C176,88 242,84 268,116 C306,122 326,174 304,212 C320,248 292,286 254,282 C230,302 184,296 168,278 C128,280 112,246 132,216 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_highlight(192, 134, 30, 14, -22, 0.22),
            # Bison snout & fierce golden eyes peering out beneath the afro
            f'<path d="M168,224 C174,196 258,196 264,224 C268,266 248,292 216,292 C184,292 164,266 168,224 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="216" cy="264" rx="34" ry="20" fill="#451a03" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="202" cy="262" r="5.5" fill="{S}"/>',
            f'<circle cx="230" cy="262" r="5.5" fill="{S}"/>',
            *fierce_eyes(190, 242, 224, w=26, h=15, iris="#0f172a", sclera=eye),
        ]
        return s

    if dex == 627:  # Rufflet: plucky eagle chick + snowy fluffy head + single tall upright plume + blue wings & yellow talons
        s += [
            # Tail feathers fanning behind
            f'<polygon points="214,344 190,384 256,372 322,384 298,344" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Gripping golden-yellow eagle talons
            f'<path d="M214,368 L206,406 M206,406 L186,414 M206,406 L210,418 M206,406 L226,412" fill="none" stroke="{S}" stroke-width="13" stroke-linecap="round"/>',
            f'<path d="M214,368 L206,406 M206,406 L186,414 M206,406 L210,418 M206,406 L226,412" fill="none" stroke="{eye}" stroke-width="6.5" stroke-linecap="round"/>',
            f'<path d="M298,368 L306,406 M306,406 L286,412 M306,406 L302,418 M306,406 L326,414" fill="none" stroke="{S}" stroke-width="13" stroke-linecap="round"/>',
            f'<path d="M298,368 L306,406 M306,406 L286,412 M306,406 L302,418 M306,406 L326,414" fill="none" stroke="{eye}" stroke-width="6.5" stroke-linecap="round"/>',
            # Spread blue-slate eaglet wings
            f'<path d="M188,266 C122,250 90,282 108,326 C134,342 168,334 194,316 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M324,266 C390,250 422,282 404,326 C378,342 344,334 318,316 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Plump feathered eaglet body + fluffy white belly scallops
            f'<ellipse cx="256" cy="316" rx="70" ry="62" fill="{c2}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M210,296 Q256,284 302,296 C306,334 284,362 256,366 C228,362 206,334 210,296 Z" fill="{c1}" stroke="{S}" stroke-width="5"/>',
            cel_shadow("M320,288 C328,334 300,372 256,376 C292,366 314,334 312,292 Z", 0.18),
            # Iconic single tall upright white-and-black head plume + bright red crest feathers
            f'<path d="M244,126 C236,74 264,60 278,86 C284,104 274,126 266,134 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M248,80 C258,68 272,72 276,88 L254,96 Z" fill="{S}"/>',
            f'<polygon points="220,140 206,104 242,126 256,100 270,126 306,104 292,140" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Big fluffy snowy-white round eaglet head
            f'<path d="M174,204 C174,136 338,136 338,204 C338,256 304,284 256,284 C208,284 174,256 174,204 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(224, 158, 26, 12, -22, 0.42),
            # Fierce bold eaglet eyes + hooked golden beak
            *fierce_eyes(222, 290, 206, w=32, h=18, iris="#0f172a", sclera="#ffffff"),
            f'<path d="M234,226 Q256,210 278,226 L256,262 Z" fill="{eye}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M240,236 Q256,246 272,236" fill="none" stroke="{S}" stroke-width="4" stroke-linecap="round"/>',
        ]
        return s

    if dex == 628:  # Braviary: majestic war-bonnet eagle + huge sweeping red/blue wings + 3-plume head crest + banded tail
        s += [
            # Fanned golden-and-red banded eagle tail feathers
            f'<polygon points="204,332 162,402 214,394 256,416 298,394 350,402 308,332" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M178,386 Q256,404 334,386" fill="none" stroke="{eye}" stroke-width="10" stroke-linecap="round"/>',
            # HUGE sweeping crimson (or shiny royal-blue!) eagle wings with cobalt primary tips
            f'<path d="M214,232 C152,156 82,130 50,152 C68,202 88,248 112,282 C146,294 182,292 212,276 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="50,152 84,226 112,282 146,274 114,210 92,162" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M298,232 C360,156 430,130 462,152 C444,202 424,248 400,282 C366,294 330,292 300,276 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="462,152 428,226 400,282 366,274 398,210 420,162" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Broad cobalt-blue chest & belly + fierce golden gripping talons
            f'<path d="M202,228 C188,284 202,350 256,362 C310,350 324,284 310,228 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M218,240 L294,240 L282,294 L256,312 L230,294 Z" fill="{c1}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            cel_shadow("M304,236 C318,286 306,342 266,358 C294,342 306,292 298,242 Z", 0.22),
            f'<path d="M214,344 L196,386 M196,386 L176,384 M196,386 L192,404 M196,386 L216,396" fill="none" stroke="{S}" stroke-width="13" stroke-linecap="round"/>',
            f'<path d="M214,344 L196,386 M196,386 L176,384 M196,386 L192,404 M196,386 L216,396" fill="none" stroke="{eye}" stroke-width="6.5" stroke-linecap="round"/>',
            f'<path d="M298,344 L316,386 M316,386 L336,384 M316,386 L320,404 M316,386 L296,396" fill="none" stroke="{S}" stroke-width="13" stroke-linecap="round"/>',
            f'<path d="M298,344 L316,386 M316,386 L336,384 M316,386 L320,404 M316,386 L296,396" fill="none" stroke="{eye}" stroke-width="6.5" stroke-linecap="round"/>',
            # ICONIC THREE-PLUME WAR-BONNET CREST + proud snowy white bald-eagle head!
            f'<path d="M226,136 C204,84 216,66 244,104 L256,64 L268,104 C296,66 308,84 286,136 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="244,104 256,64 268,104 256,112" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M206,154 L232,122 L256,138 L280,122 L306,154 Z" fill="{c1}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M196,192 C196,138 316,138 316,192 C316,236 288,256 256,256 C224,256 196,236 196,192 Z" fill="{c3}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(232, 162, 20, 9, -22, 0.42),
            *fierce_eyes(228, 284, 192, w=30, h=16, iris="#0f172a", sclera=eye),
            # Sharp hooked golden eagle beak
            f'<path d="M234,212 Q256,194 278,212 L256,256 Z" fill="{eye}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 629:  # Vullaby: cheeky vulture chick + cracked ivory skull diaper shell + bald pink head + tiny dark wings
        s += [
            # Little yellow-gray bird feet peeking beneath skull shell
            f'<path d="M220,378 L212,410 M212,410 L194,414 M212,410 L226,416" fill="none" stroke="{S}" stroke-width="12" stroke-linecap="round"/>',
            f'<path d="M220,378 L212,410 M212,410 L194,414 M212,410 L226,416" fill="none" stroke="{eye}" stroke-width="6" stroke-linecap="round"/>',
            f'<path d="M292,378 L300,410 M300,410 L318,414 M300,410 L286,416" fill="none" stroke="{S}" stroke-width="12" stroke-linecap="round"/>',
            f'<path d="M292,378 L300,410 M300,410 L318,414 M300,410 L286,416" fill="none" stroke="{eye}" stroke-width="6" stroke-linecap="round"/>',
            # Small dark feathered vulture chick wings
            f'<path d="M188,256 C136,244 114,274 134,308 C154,318 178,308 194,292 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M324,256 C376,244 398,274 378,308 C358,318 334,308 318,292 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Dark charcoal-brown fluffy feather collar/shoulders
            f'<ellipse cx="256" cy="284" rx="70" ry="52" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            # ICONIC CRACKED IVORY SKULL-DIAPER SHELL wrapping lower torso!
            f'<path d="M174,304 C172,286 340,286 338,304 C346,356 312,394 256,396 C200,394 166,356 174,304 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Skull eye-sockets & cracked fracture lines etched on the diaper shell!
            f'<ellipse cx="226" cy="340" rx="18" ry="15" fill="{S}"/>',
            f'<ellipse cx="286" cy="340" rx="18" ry="15" fill="{S}"/>',
            f'<polygon points="250,362 256,350 262,362" fill="{S}"/>',
            f'<path d="M182,312 L206,322 L198,334 M330,312 L308,324 L318,336" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
            cel_shadow("M332,306 C338,352 308,388 260,394 C298,382 324,352 322,308 Z", 0.16),
            # Bald pink-red vulture head + tiny dark scalp feather tufts
            f'<path d="M242,130 L234,98 L256,120 L274,94 L270,130 Z" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M188,194 C188,136 324,136 324,194 C324,242 292,268 256,268 C220,268 188,242 188,194 Z" fill="{c3}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(228, 158, 22, 10, -22, 0.34),
            # Cheeky playful eyes + hooked cream-yellow chick beak
            *cute_eyes(224, 288, 198, r=13.5, iris="#0f172a", sclera="#ffffff"),
            f'<path d="M236,220 Q256,204 276,220 L256,248 Z" fill="{eye}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 630:  # Mandibuzz: regal fierce bone-queen vulture + huge dark wings + fluffy cream collar + crossed bone hairpin
        s += [
            # Wide dark vulture wings sweeping dramatically outward
            f'<path d="M210,240 C138,166 72,158 50,192 C66,246 92,286 124,310 C158,314 190,304 214,284 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M84,218 L146,244 M94,254 L156,272 M110,286 L166,294" stroke="{S}" stroke-width="4.5" opacity="0.55" stroke-linecap="round"/>',
            f'<path d="M302,240 C374,166 440,158 462,192 C446,246 420,286 388,310 C354,314 322,304 298,284 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M428,218 L366,244 M418,254 L356,272 M402,286 L346,294" stroke="{S}" stroke-width="4.5" opacity="0.55" stroke-linecap="round"/>',
            # Dark vulture tail feathers + gripping talons
            f'<polygon points="214,354 192,410 256,396 320,410 298,354" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M222,364 L212,404 M212,404 L192,412 M212,404 L224,416" fill="none" stroke="{S}" stroke-width="12" stroke-linecap="round"/>',
            f'<path d="M222,364 L212,404 M212,404 L192,412 M212,404 L224,416" fill="none" stroke="{c3}" stroke-width="5.5" stroke-linecap="round"/>',
            f'<path d="M290,364 L300,404 M300,404 L320,412 M300,404 L288,416" fill="none" stroke="{S}" stroke-width="12" stroke-linecap="round"/>',
            f'<path d="M290,364 L300,404 M300,404 L320,412 M300,404 L288,416" fill="none" stroke="{c3}" stroke-width="5.5" stroke-linecap="round"/>',
            # Dark feathered torso + iconic cream bone-rib waist apron!
            f'<path d="M200,248 C186,304 202,366 256,374 C310,366 326,304 312,248 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M204,312 L308,312 L296,356 L274,344 L256,368 L238,344 L216,356 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Lush fluffy snowy-white vulture neck ruff collar
            f'<path d="M180,236 C192,208 320,208 332,236 C344,264 318,284 294,274 C276,294 236,294 218,274 C194,284 168,264 180,236 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # ICONIC BONE HAIRPIN piercing Mandibuzz's dark topknot ponytail!
            f'<path d="M202,118 L310,118" stroke="{S}" stroke-width="18" stroke-linecap="round"/>',
            f'<path d="M202,118 L310,118" stroke="{c2}" stroke-width="9" stroke-linecap="round"/>',
            f'<circle cx="198" cy="112" r="9" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="198" cy="124" r="9" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="314" cy="112" r="9" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="314" cy="124" r="9" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<path d="M236,142 C228,100 248,74 256,74 C264,74 284,100 276,142 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Bald pink-red vulture head + fierce golden eyes + sharp hooked beak
            f'<path d="M206,184 C206,136 306,136 306,184 C306,226 282,244 256,244 C230,244 206,226 206,184 Z" fill="{c3}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(234, 156, 18, 8, -20, 0.34),
            *fierce_eyes(232, 280, 184, w=28, h=15, iris="#0f172a", sclera=eye),
            f'<path d="M238,204 Q256,190 274,204 L256,244 Z" fill="{eye}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 631:  # Heatmor: armored fire-anteater + long tubular snout + flame-whip tongue + vented tan armor + exhaust tail
        s += [
            # Bulky exhaust-pipe armored tail curling right with puff of fire
            f'<path d="M312,334 C374,344 416,312 422,262 C398,256 382,268 378,284 C368,302 344,306 314,302 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="404" cy="264" rx="18" ry="12" fill="{S}"/>',
            f'<path d="M402,258 C416,226 440,224 434,254 C426,266 410,268 402,258 Z" fill="{eye}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            # Heavy maroon clawed hind legs
            f'<path d="M188,342 C176,378 188,408 228,408 C242,398 238,370 232,346 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M324,342 C336,378 324,408 284,408 C270,398 274,370 280,346 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Heavy orange-and-tan armored anteater torso with signature exhaust vent holes
            f'<path d="M186,214 C166,276 184,354 256,364 C328,354 346,276 326,214 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M196,232 C224,258 288,258 316,232 L306,336 C278,354 234,354 206,336 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Exhaust-pipe vent ports down armored chest
            f'<circle cx="234" cy="278" r="9" fill="{S}"/>',
            f'<circle cx="278" cy="278" r="9" fill="{S}"/>',
            f'<circle cx="238" cy="314" r="9" fill="{S}"/>',
            f'<circle cx="274" cy="314" r="9" fill="{S}"/>',
            cel_shadow("M314,224 C338,280 324,344 272,360 C306,342 322,292 310,232 Z", 0.22),
            # Massive clawed anteater forearms with tan armored wrist cuffs
            f'<path d="M186,236 C132,250 112,294 134,332 C156,342 184,324 196,296 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M126,312 L176,318" stroke="{c2}" stroke-width="10" stroke-linecap="round"/>',
            f'<polygon points="124,326 102,356 138,340 132,368 158,338" fill="{c3}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<path d="M326,236 C380,250 400,294 378,332 C356,342 328,324 316,296 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M386,312 L336,318" stroke="{c2}" stroke-width="10" stroke-linecap="round"/>',
            f'<polygon points="388,326 410,356 374,340 380,368 354,338" fill="{c3}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            # Long curved tubular anteater head + blazing flame-whip tongue!
            f'<path d="M210,164 C216,118 296,118 302,164 C304,202 288,228 256,234 C224,228 208,202 210,164 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M236,192 C214,220 184,238 156,238 L166,258 C206,258 242,242 268,216 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<circle cx="158" cy="248" r="10" fill="{S}"/>',
            # Blazing fiery tongue flickering out from tubular snout!
            f'<path d="M154,248 C118,244 96,266 74,252 C92,286 124,282 154,256 Z" fill="{eye}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            cel_highlight(238, 144, 20, 8, -20, 0.30),
            *fierce_eyes(230, 282, 168, w=26, h=14, iris=eye, sclera="#fef08a"),
        ]
        return s

    if dex == 632:  # Durant: armored steel-plated iron ant + serrated pincers + crimson compound eyes + 6 metal legs
        s += [
            # Six articulated steel insect legs gripping outward
            f'<path d="M204,292 L134,264 L106,314 M222,316 L146,314 L120,372 M242,334 L178,358 L164,404" fill="none" stroke="{S}" stroke-width="15" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M204,292 L134,264 L106,314 M222,316 L146,314 L120,372 M242,334 L178,358 L164,404" fill="none" stroke="{c1}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M308,292 L378,264 L406,314 M290,316 L366,314 L392,372 M270,334 L334,358 L348,404" fill="none" stroke="{S}" stroke-width="15" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M308,292 L378,264 L406,314 M290,316 L366,314 L392,372 M270,334 L334,358 L348,404" fill="none" stroke="{c1}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>',
            # Segmented bulbous metallic iron ant abdomen behind
            f'<path d="M276,204 C342,188 410,224 414,282 C416,326 368,354 314,334 C284,322 266,284 276,204 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M316,204 C338,242 338,292 314,332 M360,214 C380,248 380,294 358,328" fill="none" stroke="{S}" stroke-width="6.5"/>',
            cel_highlight(344, 232, 26, 12, 18, 0.40),
            # Armored middle steel thorax
            f'<ellipse cx="256" cy="284" rx="54" ry="44" fill="{c2}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M214,274 Q256,256 298,274" fill="none" stroke="{S}" stroke-width="5.5"/>',
            cel_shadow("M302,268 C310,302 284,326 244,326 C276,318 298,296 298,268 Z", 0.20),
            # Sweeping metallic antennae
            f'<path d="M168,186 C140,136 106,120 82,134 M206,174 C198,122 222,98 250,104" fill="none" stroke="{S}" stroke-width="11" stroke-linecap="round"/>',
            f'<path d="M168,186 C140,136 106,120 82,134 M206,174 C198,122 222,98 250,104" fill="none" stroke="{c2}" stroke-width="5" stroke-linecap="round"/>',
            # Riveted steel ant head + massive serrated steel pincer mandibles!
            f'<path d="M126,222 C128,168 228,164 236,222 C240,266 212,296 178,296 C144,296 124,266 126,222 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M142,276 L92,312 L120,322 L114,344 L162,302 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M210,276 L244,322 L216,326 L214,346 L184,300 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            cel_highlight(164, 194, 22, 10, -24, 0.42),
            # Iconic gleaming crimson (or shiny emerald!) compound eyes
            f'<ellipse cx="152" cy="238" rx="18" ry="22" transform="rotate(-14 152 238)" fill="{eye}" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="206" cy="238" rx="18" ry="22" transform="rotate(14 206 238)" fill="{eye}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="146" cy="230" r="5" fill="#ffffff" opacity="0.88"/>',
            f'<circle cx="200" cy="230" r="5" fill="#ffffff" opacity="0.88"/>',
        ]
        return s

    if dex == 633:  # Deino: blind biting dragon pup + shaggy jet-black mop hair hood covering eyes + pink collar spots
        s += [
            # Stubby pointed blue dragon tail
            f'<path d="M324,316 C374,316 404,284 402,256 C378,274 352,286 322,286 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Sturdy blue quadruped dragon pup legs
            f'<path d="M180,336 L174,404 L210,404 L216,342 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M236,342 L234,398 L266,398 L270,342 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M294,336 L298,404 L334,404 L330,334 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Plump cobalt-blue (or shiny emerald!) dragon torso + black shaggy fur cape
            f'<path d="M172,262 C180,218 296,214 340,256 C362,288 354,344 316,356 L192,356 C160,340 160,296 172,262 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M166,246 C198,214 274,212 314,244 L298,284 L268,266 L246,288 L216,266 L186,286 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            cel_shadow("M344,268 C360,304 344,342 308,354 L266,354 C310,338 338,306 334,268 Z", 0.20),
            # Signature magenta-pink neck/collar markings
            f'<ellipse cx="212" cy="252" rx="14" ry="8" fill="{c3}" stroke="{S}" stroke-width="3.5"/>',
            f'<ellipse cx="264" cy="252" rx="14" ry="8" fill="{c3}" stroke="{S}" stroke-width="3.5"/>',
            # Chubby blue snout & open biting jaw peeking below shaggy black hair!
            f'<path d="M150,204 C156,166 248,166 256,204 C260,240 236,264 202,264 C168,264 146,240 150,204 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M168,224 Q202,256 236,224 Z" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="178,226 186,240 194,226 M210,226 218,240 226,226" fill="{eye}" stroke="{S}" stroke-width="3" stroke-linejoin="round"/>',
            # ICONIC SHAGGY JET-BLACK MOP HAIR HOOD completely covering eyes + spiky top tuft!
            f'<path d="M138,188 C134,126 174,104 202,102 L192,72 L222,100 L240,76 L244,108 C276,120 282,166 266,206 L246,192 L234,218 L214,196 L196,222 L176,196 L156,216 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(190, 134, 24, 10, -22, 0.24),
            # Magenta hair-ribbon stripe peeking on crest
            f'<path d="M174,142 Q204,132 234,142" fill="none" stroke="{c3}" stroke-width="7" stroke-linecap="round"/>',
        ]
        return s

    if dex == 634:  # Zweilous: twin-headed dark dragon + two bickering shaggy black heads + magenta chevron cape + mini wings
        s += [
            # Tiny sprouting jet-black dragon wing buds on back + stubby tail
            f'<polygon points="246,254 208,200 256,232 268,200 290,254" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M332,334 C382,340 412,310 414,276 C388,296 360,306 328,306 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Sturdy blue quadruped legs
            f'<path d="M178,342 L172,410 L208,410 L214,346 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M236,348 L234,404 L264,404 L268,348 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M298,342 L302,410 L338,410 L334,340 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Solid blue body + dark ragged feather-cape with vivid magenta chevron bars
            f'<path d="M170,276 C182,232 308,232 344,274 C364,306 354,354 316,364 L194,364 C162,348 158,308 170,276 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M168,256 C206,230 306,230 340,258 L324,306 L292,286 L256,312 L220,286 L186,306 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M204,268 L234,284 M278,284 L308,268" stroke="{c3}" stroke-width="8" stroke-linecap="round"/>',
            # Two arched blue dragon necks sprouting left and right!
            f'<path d="M214,256 C188,224 166,200 156,174 L192,168 C202,196 220,218 242,248 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M298,256 C324,224 346,200 356,174 L320,168 C310,196 292,218 270,248 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # LEFT DRAGON HEAD (snarling lower jaw below shaggy black bangs covering eyes!)
            f'<ellipse cx="150" cy="176" rx="44" ry="38" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M116,188 Q148,220 180,188 Z" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<polygon points="128,190 135,204 142,190 M154,190 161,204 168,190" fill="{eye}" stroke="{S}" stroke-width="2.5"/>',
            f'<path d="M104,154 C104,104 148,88 170,96 L168,66 L192,98 C210,114 208,150 192,172 L176,156 L160,174 L144,156 L124,174 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M132,126 L176,126" stroke="{c3}" stroke-width="6.5" stroke-linecap="round"/>',
            cel_highlight(146, 114, 16, 7, -20, 0.24),
            # RIGHT DRAGON HEAD (snarling lower jaw below shaggy black bangs covering eyes!)
            f'<ellipse cx="362" cy="176" rx="44" ry="38" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M332,188 Q364,220 396,188 Z" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<polygon points="344,190 351,204 358,190 M370,190 377,204 384,190" fill="{eye}" stroke="{S}" stroke-width="2.5"/>',
            f'<path d="M408,154 C408,104 364,88 342,96 L344,66 L320,98 C302,114 304,150 320,172 L336,156 L352,174 L368,156 L388,174 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M336,126 L380,126" stroke="{c3}" stroke-width="6.5" stroke-linecap="round"/>',
            cel_highlight(356, 114, 16, 7, 20, 0.24),
        ]
        return s

    if dex == 635:  # Hydreigon: terrifying 3-headed hydra-dragon + 6 jagged jet-black wings + magenta collar frill & puppet arms
        s += [
            # ICONIC SIX JAGGED JET-BLACK TATTERED HYDRA WINGS fanning behind!
            f'<polygon points="222,226 112,92 64,142 152,216" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="214,252 62,194 48,256 164,274" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="216,282 78,296 86,348 192,312" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="290,226 400,92 448,142 360,216" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="298,252 450,194 464,256 348,274" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="296,282 434,296 426,348 320,312" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Suspended forked lower hydra tail + dark torso with twin magenta belly bars
            f'<path d="M236,344 C224,394 242,424 256,436 C270,424 288,394 276,344 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M206,232 C192,286 206,354 256,370 C306,354 320,286 306,232 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M214,254 L298,254 L290,342 L256,356 L222,342 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<path d="M224,284 L288,284 M228,314 L284,314" stroke="{c3}" stroke-width="9" stroke-linecap="round"/>',
            cel_shadow("M302,242 C316,290 304,346 266,366 C294,346 304,294 296,246 Z", 0.22),
            # TWO SNARLING PUPPET-DRAGON ARM HEADS extending left & right!
            f'<path d="M208,266 L156,284 L168,308 L216,292 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<ellipse cx="134" cy="296" rx="34" ry="28" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M104,296 L150,296 L136,318 L112,312 Z" fill="{c3}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<path d="M160,276 L170,314" stroke="{c3}" stroke-width="8" stroke-linecap="round"/>',
            f'<path d="M304,266 L356,284 L344,308 L296,292 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<ellipse cx="378" cy="296" rx="34" ry="28" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M408,296 L362,296 L376,318 L400,312 Z" fill="{c3}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<path d="M352,276 L342,314" stroke="{c3}" stroke-width="8" stroke-linecap="round"/>',
            # CENTRAL CROWNED HYDRA HEAD + 6-PETAL HOT-MAGENTA COLLAR FRILL!
            f'<polygon points="256,88 232,126 184,116 206,162 174,198 220,204 256,234 292,204 338,198 306,162 328,116 280,126" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M208,158 C214,116 298,116 304,158 C308,198 286,222 256,226 C226,222 204,198 208,158 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="234,126 256,84 278,126" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            cel_highlight(236, 144, 18, 8, -20, 0.30),
            *fierce_eyes(232, 280, 174, w=28, h=15, iris=eye, sclera="#fef08a"),
            f'<path d="M228,202 L242,214 L256,202 L270,214 L284,202" fill="none" stroke="#ffffff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 636:  # Larvesta: fluffy snowy-white torch-moth larva + 5 iconic fiery-red horn-spikes + sky-blue eyes
        s += [
            # Dark segmented lower larva abdomen + cute tiny dark caterpillar feet
            f'<path d="M256,260 C330,256 384,296 382,344 C380,382 328,402 256,396 C210,392 176,368 174,332 Z" fill="{c3}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M294,274 C314,312 314,358 292,394 M336,286 C352,318 350,356 334,386" fill="none" stroke="{S}" stroke-width="5.5"/>',
            f'<ellipse cx="218" cy="396" rx="18" ry="12" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="272" cy="400" rx="18" ry="12" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="326" cy="394" rx="18" ry="12" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            # ICONIC FIVE FIERY-RED (OR SHINY GOLDEN!) SOLAR HORN-SPIKES radiating around head!
            f'<path d="M214,162 C194,104 206,74 234,94 L244,148 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M298,162 C318,104 306,74 278,94 L268,148 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M168,204 C112,174 88,192 110,224 L164,234 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M344,204 C400,174 424,192 402,224 L348,234 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M164,254 C112,262 104,294 134,306 L176,286 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Big fluffy snowy-white fuzzy caterpillar collar & hood
            f'<path d="M148,248 C142,164 200,136 256,136 C312,136 370,164 364,248 C362,306 322,344 256,348 C190,344 150,306 148,248 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M164,316 L194,344 L224,328 L256,352 L288,328 L318,344 L348,316" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            cel_highlight(222, 174, 30, 14, -20, 0.45),
            cel_shadow("M352,226 C362,286 322,336 266,346 C306,332 340,288 342,230 Z", 0.16),
            # Dark snout plate + bright electric-blue Larvesta eyes!
            f'<path d="M230,276 L256,294 L282,276 L272,308 L240,308 Z" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            *cute_eyes(216, 296, 244, r=18, iris=eye, sclera="#ffffff"),
        ]
        return s

    if dex == 637:  # Volcarona: Radiant Sun-Moth deity + 6 huge spotted fiery-orange (or shiny golden!) wings + white fuzzy collar
        s += [
            # ICONIC SIX LEAF-SHAPED BLAZING SUN-MOTH WINGS (3 per side) with bold jet-black spots!
            # Upper wings
            f'<path d="M226,216 C166,112 78,76 58,118 C64,174 128,224 216,246 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<ellipse cx="122" cy="144" rx="22" ry="14" transform="rotate(28 122 144)" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<path d="M286,216 C346,112 434,76 454,118 C448,174 384,224 296,246 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<ellipse cx="390" cy="144" rx="22" ry="14" transform="rotate(-28 390 144)" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            # Middle wings
            f'<path d="M214,248 C124,218 52,238 56,282 C84,316 156,306 218,284 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<ellipse cx="112" cy="272" rx="20" ry="12" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<path d="M298,248 C388,218 460,238 456,282 C428,316 356,306 294,284 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<ellipse cx="400" cy="272" rx="20" ry="12" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            # Lower wings
            f'<path d="M222,286 C148,312 106,368 134,398 C176,396 218,358 238,316 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="164" cy="358" r="14" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<path d="M290,286 C364,312 406,368 378,398 C336,396 294,358 274,316 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="348" cy="358" r="14" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            # Dark segmented moth abdomen with glowing cyan/green lower rim
            f'<path d="M214,288 C210,352 228,408 256,416 C284,408 302,352 298,288 Z" fill="{c3}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M222,366 Q256,386 290,366" fill="none" stroke="{eye}" stroke-width="9" stroke-linecap="round"/>',
            f'<path d="M222,332 Q256,348 290,332" fill="none" stroke="{S}" stroke-width="5"/>',
            # Lush snowy-white fluffy fuzzy moth thorax mane!
            f'<path d="M196,232 C192,188 320,188 316,232 C328,274 304,314 256,318 C208,314 184,274 196,232 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(234, 232, 24, 12, -20, 0.45),
            cel_shadow("M312,240 C320,278 294,312 256,316 C288,304 306,276 304,242 Z", 0.16),
            # Twin fiery red feathered moth horn-antennae + crowned head + luminous blue/green eyes
            f'<path d="M224,186 C192,146 196,112 226,132 L242,174 Z" fill="#ef4444" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M288,186 C320,146 316,112 286,132 L270,174 Z" fill="#ef4444" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="198" rx="44" ry="38" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="234" cy="198" rx="14" ry="18" fill="{eye}" stroke="{S}" stroke-width="4.5"/>',
            f'<ellipse cx="278" cy="198" rx="14" ry="18" fill="{eye}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="230" cy="192" r="4.5" fill="#ffffff"/>',
            f'<circle cx="274" cy="192" r="4.5" fill="#ffffff"/>',
        ]
        return s

    if dex == 638:  # Cobalion: noble cerulean-blue iron-will stag + curved golden lightning antlers + white jabot fur
        s += [
            # Short pointed stag tail
            f'<polygon points="348,284 398,256 382,302 346,306" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Slender armored quadruped stag legs + dark charcoal iron boots + yellow knee guards
            f'<path d="M188,318 L178,414 L208,414 L216,322 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M234,322 L230,406 L256,406 L260,322 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M312,318 L322,414 L352,414 L344,316 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<rect x="178" y="376" width="30" height="38" rx="4" fill="#1e293b" stroke="{S}" stroke-width="5"/>',
            f'<rect x="322" y="376" width="30" height="38" rx="4" fill="#1e293b" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="194" cy="364" rx="14" ry="9" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            f'<ellipse cx="336" cy="364" rx="14" ry="9" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            # Sleek cerulean-blue stag torso + golden shoulder armor collar
            f'<path d="M174,256 C188,214 316,216 354,258 C372,286 364,332 326,336 L194,336 C166,322 162,284 174,256 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M186,232 L254,232 L268,266 L194,274 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            cel_shadow("M350,262 C368,292 356,326 320,334 L274,334 C318,322 346,294 342,262 Z", 0.18),
            # Noble upright neck + fluffy snowy-white musketeer chest cravat/jabot fur!
            f'<path d="M180,256 L176,174 L236,174 L240,256 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M168,234 C150,264 166,306 196,316 C224,306 238,274 226,244 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # ICONIC CURVED GOLDEN LIGHTNING-BOLT STAG ANTLERS!
            f'<path d="M196,138 C166,94 120,80 96,106 C126,110 148,128 174,158 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M226,138 C258,90 310,76 336,104 C304,108 278,128 248,158 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Regal armored stag head + fierce stoic eyes
            f'<path d="M164,166 C172,126 248,126 254,166 C256,204 234,226 206,228 C178,226 160,204 164,166 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="164,196 140,214 180,224 196,204" fill="#1e293b" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            cel_highlight(196, 146, 18, 8, -20, 0.34),
            *fierce_eyes(184, 228, 178, w=26, h=14, iris=eye, sclera="#ffffff"),
        ]
        return s

    if dex == 639:  # Terrakion: massive cavern-bull musketeer + boulder shoulders + orange stripes + huge curved stone bull horns
        s += [
            # Heavy pillar-like rocky quadruped bull legs
            f'<path d="M166,330 L158,412 L202,412 L210,336 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M228,336 L226,406 L264,406 L268,336 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M312,330 L318,412 L362,412 L354,328 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<rect x="158" y="388" width="44" height="24" rx="4" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<rect x="318" y="388" width="44" height="24" rx="4" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            # Colossal armored boulder torso + jagged dark-brown rocky shoulder plates
            f'<path d="M148,242 C164,186 294,186 356,224 C386,256 384,326 348,348 L166,348 C134,328 134,276 148,242 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Huge dark-brown boulder armor collar & shoulder plates with iconic bright orange stripes!
            f'<polygon points="154,234 198,176 286,184 316,246 274,284 184,284" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M188,216 L246,216 M192,248 L266,248" stroke="{c3}" stroke-width="11" stroke-linecap="round"/>',
            cel_shadow("M362,236 C384,276 376,326 340,346 L290,346 C336,324 358,284 350,238 Z", 0.22),
            # ICONIC MASSIVE CURVED STONE BULL HORNS arching forward!
            f'<path d="M168,184 C112,172 78,136 86,96 C106,120 134,136 184,148 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M270,184 C326,172 360,136 352,96 C332,120 304,136 254,148 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M114,138 L138,160 M324,138 L300,160" stroke="{c3}" stroke-width="8" stroke-linecap="round"/>',
            # Rugged stone bull head + armored brow + blazing red eyes
            f'<path d="M162,202 C164,148 274,148 276,202 C278,252 252,282 219,284 C186,282 160,252 162,202 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="172,174 266,174 252,202 219,212 186,202" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            cel_highlight(196, 162, 20, 8, -18, 0.28),
            *fierce_eyes(194, 244, 212, w=28, h=15, iris=eye, sclera="#fef08a"),
            f'<ellipse cx="219" cy="252" rx="34" ry="18" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="204" cy="250" r="5" fill="{S}"/>',
            f'<circle cx="234" cy="250" r="5" fill="{S}"/>',
        ]
        return s

    if dex == 640:  # Virizion: graceful emerald (or shiny hot-pink!) leaf-gazelle + pink-tipped leafy shoulder curls + white legs
        s += [
            # Slender graceful white gazelle legs with leaf-green knee-boot cuffs
            f'<path d="M194,322 L184,414 L210,414 L218,326 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M236,326 L232,406 L256,406 L260,326 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M312,322 L322,414 L348,414 L340,320 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M184,366 L214,366 L210,414 L184,414 Z" fill="{c1}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M318,366 L346,366 L348,414 L322,414 Z" fill="{c1}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Leafy gazelle tail tuft
            f'<path d="M344,274 C388,258 412,276 394,306 C374,312 354,302 342,294 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Slender emerald-green (or shiny pink!) gazelle body + white belly
            f'<path d="M182,258 C196,220 312,222 348,262 C366,288 358,328 322,334 L198,334 C172,320 170,286 182,258 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M208,308 Q266,324 328,308 C322,332 288,338 256,338 C224,338 210,326 208,308 Z" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            cel_shadow("M346,268 C362,294 352,324 318,332 L274,332 C316,320 340,296 338,268 Z", 0.18),
            # Graceful arched neck + ICONIC PINK-TIPPED LEAFY COLLAR CURLS fanning from shoulders!
            f'<path d="M184,258 L182,174 L234,174 L238,258 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M182,248 C134,234 114,264 134,292 C156,302 184,284 198,268 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M124,262 C116,276 126,292 144,292 L154,274 Z" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<path d="M234,248 C286,232 308,260 288,288 C264,300 236,282 222,268 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M298,260 C306,274 294,290 276,290 L268,272 Z" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            # Sweeping curved leaf-blade gazelle horns!
            f'<path d="M196,136 C168,82 132,74 126,104 C150,112 168,130 184,154 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M224,136 C252,82 288,74 294,104 C270,112 252,130 236,154 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Elegant pointed gazelle head with white muzzle + expressive crimson eyes
            f'<path d="M170,168 C174,126 246,126 250,168 C252,204 232,226 210,228 C188,226 168,204 170,168 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M178,196 L242,196 C238,218 224,228 210,228 C196,228 182,218 178,196 Z" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            cel_highlight(198, 148, 16, 7, -20, 0.34),
            *fierce_eyes(188, 232, 178, w=24, h=14, iris=eye, sclera="#ffffff"),
        ]
        return s

    if dex == 641:  # Tornadus: emerald wind-genie atop white storm cloud + purple twin horns, mustache & curling beaded tornado tail!
        s += [
            # Long curling purple-beaded tornado tail sweeping dramatically behind & up right!
            f'<path d="M296,356 C378,364 434,296 420,214 C412,174 378,158 362,182" fill="none" stroke="{S}" stroke-width="24" stroke-linecap="round"/>',
            f'<path d="M296,356 C378,364 434,296 420,214 C412,174 378,158 362,182" fill="none" stroke="{c2}" stroke-width="14" stroke-linecap="round"/>',
            f'<circle cx="408" cy="296" r="14" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="418" cy="232" r="14" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="378" cy="176" r="15" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            # Billowing snowy-white cumulus storm cloud pedestal
            f'<path d="M138,364 C112,344 126,304 164,306 C182,282 232,284 256,300 C282,284 332,282 350,306 C388,304 402,344 376,364 C394,394 358,424 316,414 C288,430 224,430 196,414 C154,424 118,394 138,364 Z" fill="{c3}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_shadow("M376,364 C390,392 354,420 314,412 C286,426 226,426 198,412 C248,414 326,410 368,364 Z", 0.16),
            # Muscular emerald-green genie torso with distinct purple chest chevron plates
            f'<path d="M186,204 L326,204 L304,316 L208,316 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="204,224 246,240 238,264 202,248" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<polygon points="308,224 266,240 274,264 310,248" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="284" r="12" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            # Crossed muscular genie arms with purple wrist bands!
            f'<path d="M186,216 C140,234 136,276 184,296 L246,288 C216,274 196,258 202,238 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M326,216 C372,234 376,276 328,296 L266,288 C296,274 316,258 310,238 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<line x1="214" y1="274" x2="226" y2="298" stroke="{c2}" stroke-width="9" stroke-linecap="round"/>',
            f'<line x1="298" y1="274" x2="286" y2="298" stroke="{c2}" stroke-width="9" stroke-linecap="round"/>',
            # Wind-swept snowy white pompadour hair + TWIN CURVED PURPLE HORNS (distinct from Thundurus's 1 horn!)
            f'<path d="M210,128 C202,76 256,64 282,80 C306,94 312,126 298,148 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M214,132 C196,94 176,84 166,104 C178,120 192,134 206,148 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M298,132 C316,94 336,84 346,104 C334,120 320,134 306,148 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Fierce emerald wind-genie head + lush sweeping white handlebar mustache!
            f'<path d="M204,166 C204,120 308,120 308,166 C308,208 284,228 256,228 C228,228 204,208 204,166 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(234, 144, 18, 8, -20, 0.30),
            *fierce_eyes(230, 282, 168, w=28, h=15, iris="#0f172a", sclera=eye),
            f'<path d="M256,196 C230,186 196,198 182,226 C210,224 236,216 256,208 C276,216 302,224 330,226 C316,198 282,186 256,196 Z" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 643:  # Reshiram: Pure-White Vast-White Dragon + sweeping feathered angel wings + silver/gold rings + blazing turbine tail!
        s += [
            # ICONIC HUGE BLAZING JET-TURBINE TAIL ringed with silver (or shiny gold!) bands!
            f'<path d="M296,316 C352,320 404,296 426,258 L442,324 C400,368 342,374 288,354 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M332,312 L344,364 M368,300 L384,352" stroke="{c2}" stroke-width="11" stroke-linecap="round"/>',
            f'<path d="M418,266 C446,244 470,270 460,302 C450,324 434,324 426,312 Z" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # GRAND MULTI-PLUMED PURE-WHITE ANGEL DRAGON WINGS spreading majestically!
            f'<path d="M216,226 C154,132 76,94 46,126 C56,184 80,236 108,274 L144,256 L126,296 L176,282 L214,274 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M76,162 L152,208 M84,212 L158,242" stroke="{c2}" stroke-width="6" stroke-linecap="round"/>',
            f'<path d="M296,226 C358,132 436,94 466,126 C456,184 432,236 404,274 L368,256 L386,296 L336,282 L298,274 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M436,162 L360,208 M428,212 L354,242" stroke="{c2}" stroke-width="6" stroke-linecap="round"/>',
            # Regal clawed white dragon legs
            f'<path d="M204,332 L188,408 L226,408 L240,342 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M308,332 L324,408 L286,408 L272,342 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Sleek feathered pure-white dragon torso + twin metallic chest/neck rings
            f'<path d="M208,224 C194,280 206,348 256,360 C306,348 318,280 304,224 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M214,244 Q256,262 298,244 M218,278 Q256,296 294,278" fill="none" stroke="{c2}" stroke-width="10" stroke-linecap="round"/>',
            cel_shadow("M300,234 C314,284 302,340 264,356 C292,340 304,290 294,240 Z", 0.14),
            # Tall swan-like dragon neck with metallic rings + flowing white head-plumes
            f'<path d="M232,226 L234,154 L278,154 L280,226 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<line x1="230" y1="184" x2="282" y2="184" stroke="{c2}" stroke-width="10" stroke-linecap="round"/>',
            f'<line x1="230" y1="208" x2="282" y2="208" stroke="{c2}" stroke-width="10" stroke-linecap="round"/>',
            f'<path d="M236,118 C210,74 176,66 158,86 C188,96 212,118 228,142 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M276,118 C302,74 336,66 354,86 C324,96 300,118 284,142 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Noble white wolf-dragon head + luminous cerulean-blue (or shiny crimson!) eyes
            f'<path d="M214,136 C220,100 292,100 298,136 C302,168 280,188 256,192 C232,188 210,168 214,136 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(238, 122, 18, 7, -18, 0.45),
            *fierce_eyes(234, 278, 146, w=26, h=14, iris=eye, sclera="#ffffff"),
        ]
        return s

    if dex == 644:  # Zekrom: Deep-Black Ideals Dragon + angular black blade-wings + electric-cyan (or shiny green!) generator tail
        s += [
            # ICONIC COLOSSAL ELECTRIC GENERATOR TURBINE TAIL crackling with cyan/emerald energy!
            f'<path d="M294,312 L384,274 L434,296 L422,356 L364,370 L286,348 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M342,292 L352,366 M378,284 L388,358" stroke="{c2}" stroke-width="10" stroke-linecap="round"/>',
            f'<polygon points="416,296 456,282 444,324 466,342 420,352" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # HUGE ANGULAR JET-BLACK BLADE WINGS with spiked elbows
            f'<polygon points="214,224 134,116 54,134 78,224 114,278 158,266 208,278" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="134,116 114,158 164,196 184,174" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<polygon points="298,224 378,116 458,134 434,224 398,278 354,266 304,278" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="378,116 398,158 348,196 328,174" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            # Heavy armored jet-black dragon legs + sharp white claws
            f'<path d="M192,326 L174,412 L222,412 L236,338 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M320,326 L338,412 L290,412 L276,338 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="174,404 186,420 198,406 212,420 220,406" fill="#e2e8f0" stroke="{S}" stroke-width="4"/>',
            f'<polygon points="338,404 326,420 314,406 300,420 292,406" fill="#e2e8f0" stroke="{S}" stroke-width="4"/>',
            # Armored black dragon torso with slate pectoral plates
            f'<path d="M196,216 C182,276 196,352 256,364 C316,352 330,276 316,216 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="212,232 256,254 300,232 292,334 256,352 220,334" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M226,274 L286,274 M230,308 L282,308" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
            # Spiked black forearms
            f'<path d="M198,238 L146,274 L166,304 L210,274 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M314,238 L366,274 L346,304 L302,274 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Sharp crested black dragon head topped with glowing ELECTRIC-CYAN (or shiny GREEN!) lightning crest!
            f'<polygon points="236,126 256,64 276,126" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="246,98 256,64 266,98 256,110" fill="{c3}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<path d="M206,154 C212,114 300,114 306,154 C310,192 288,218 256,224 C224,218 202,192 206,154 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(234, 138, 18, 8, -22, 0.24),
            *fierce_eyes(232, 280, 166, w=28, h=15, iris=eye, sclera="#fef08a"),
        ]
        return s

    if dex == 646:  # Kyurem: Boundary Ice-Dragon + jagged asymmetric glacier-blue (or shiny purple!) ice wing-blades & golden gem
        s += [
            # Asymmetric jagged frozen ice-blade wings (iconic crooked Kyurem silhouette!)
            f'<polygon points="212,232 114,132 58,162 96,218 68,256 144,274 204,268" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="300,232 396,112 454,148 416,204 446,246 372,272 308,268" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Frozen jagged ice-encrusted tail tip curving right
            f'<path d="M302,326 C356,334 398,314 426,282 L442,326 L388,364 L300,354 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="376,304 434,278 446,326 392,356" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Heavy slate-gray dragon legs
            f'<path d="M192,332 L176,412 L222,412 L236,342 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M320,332 L336,412 L290,412 L276,342 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Hunched slate-gray dragon torso with jagged icy shoulder armor
            f'<path d="M196,224 C180,280 194,352 256,362 C318,352 332,280 316,224 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="184,224 236,246 218,286 174,262" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="328,224 276,246 294,286 338,262" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            cel_shadow("M310,236 C326,286 312,344 268,358 C298,342 312,292 302,242 Z", 0.22),
            # Slender clawed gray arms tucked under chest
            f'<path d="M204,272 L166,306 L186,324 L220,296 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M308,272 L346,306 L326,324 L292,296 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Curved neck + JAGGED FROZEN ICE HELMET MASK & ICED LOWER JAW!
            f'<path d="M204,162 C210,118 302,118 308,162 C312,202 288,228 256,232 C224,228 200,202 204,162 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="196,158 220,104 256,82 292,104 316,158 292,148 256,164 220,148" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="216,204 256,242 296,204 274,224 256,216 238,224" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Signature bright golden-yellow (or shiny hot-pink!) forehead diamond gem!
            f'<polygon points="256,104 270,126 256,148 242,126" fill="{c3}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            cel_highlight(232, 128, 16, 7, -22, 0.40),
            *fierce_eyes(232, 280, 174, w=28, h=15, iris="#0f172a", sclera=eye),
        ]
        return s

    if dex == 647:  # Keldeo: Mythical Colt of Justice + cream pony body + oversized spiky crimson mane + blue tail, hooves & brows
        s += [
            # Flowing feathery cerulean-blue (or shiny teal!) pony tail
            f'<path d="M332,272 C394,244 438,266 424,316 C406,338 370,334 334,306 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M358,282 C384,274 404,282 408,298" fill="none" stroke="#ffffff" stroke-width="4.5" opacity="0.5" stroke-linecap="round"/>',
            # Nimble cream pony legs with bold cerulean-blue hooves!
            f'<path d="M192,324 L182,410 L212,410 L220,328 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M236,328 L232,404 L258,404 L262,328 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M310,324 L320,410 L350,410 L342,322 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<rect x="182" y="382" width="30" height="28" rx="4" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<rect x="232" y="378" width="26" height="26" rx="4" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<rect x="320" y="382" width="30" height="28" rx="4" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            # Cream pony torso
            f'<path d="M182,262 C194,224 312,226 346,264 C362,290 354,332 318,338 L198,338 C170,324 170,290 182,262 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_shadow("M342,270 C358,296 346,328 314,336 L270,336 C312,324 336,298 334,270 Z", 0.16),
            # ICONIC OVERSIZED FLUFFY SPIKY CRIMSON (OR SHINY EMERALD!) MANE RUFF!
            f'<path d="M150,248 C134,218 152,188 184,186 C198,154 254,156 276,188 C306,198 314,238 286,264 C264,290 218,298 186,282 C156,286 140,268 150,248 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Sweeping pointed blue ears + gleaming cream unicorn horn + dramatic blue eyebrow crests!
            f'<path d="M184,136 C162,92 174,78 202,108 L214,134 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M242,136 C264,92 252,78 224,108 L212,134 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M204,136 L213,70 L224,136 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Cute determined cream colt head + sweeping blue eyebrows + expressive bright eyes
            f'<path d="M168,176 C172,126 254,126 258,176 C260,214 238,236 213,238 C188,236 166,214 168,176 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M168,156 C182,136 202,140 212,158 C224,140 244,136 258,156" fill="none" stroke="{c3}" stroke-width="11" stroke-linecap="round"/>',
            cel_highlight(198, 152, 16, 7, -18, 0.40),
            *cute_eyes(190, 236, 184, r=13.5, iris=eye, sclera="#ffffff"),
            f'<path d="M202,216 Q213,224 224,216" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 648:  # Meloetta (Aria Forme): Musical Muse + cascading emerald-green musical-staff hair + treble-clef headset + piano dress
        s += [
            # Flowing, cascading musical-staff emerald-green (or shiny teal!) hair sweeping down right!
            f'<path d="M214,116 C272,88 358,126 382,208 C406,288 378,368 326,396 C312,356 322,312 310,264 C296,216 254,196 214,196 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Delicate musical-staff groove lines sweeping through hair!
            f'<path d="M294,144 C338,184 358,256 336,348 M316,152 C358,196 376,268 354,358 M336,166 C374,212 388,280 368,366" fill="none" stroke="{S}" stroke-width="3.5" opacity="0.45" stroke-linecap="round"/>',
            # Flowing black-and-white piano-key gown dress + dainty white legs
            f'<path d="M222,256 L278,256 L306,376 L276,364 L250,388 L224,364 L194,376 Z" fill="{c3}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M218,334 L282,334 M232,334 L232,374 M250,334 L250,384 M268,334 L268,374" stroke="{c2}" stroke-width="5.5" stroke-linecap="round"/>',
            f'<path d="M234,378 L230,414 M266,378 L270,414" fill="none" stroke="{S}" stroke-width="11" stroke-linecap="round"/>',
            f'<path d="M234,378 L230,414 M266,378 L270,414" fill="none" stroke="{c2}" stroke-width="5" stroke-linecap="round"/>',
            # Graceful white songstress arms poised in singing gesture
            f'<path d="M222,266 C186,274 162,254 150,234" fill="none" stroke="{S}" stroke-width="15" stroke-linecap="round"/>',
            f'<path d="M222,266 C186,274 162,254 150,234" fill="none" stroke="{c2}" stroke-width="7.5" stroke-linecap="round"/>',
            f'<path d="M278,266 C312,280 332,302 342,322" fill="none" stroke="{S}" stroke-width="15" stroke-linecap="round"/>',
            f'<path d="M278,266 C312,280 332,302 342,322" fill="none" stroke="{c2}" stroke-width="7.5" stroke-linecap="round"/>',
            # Petite porcelain-white songstress head + sculpted side bangs
            f'<ellipse cx="250" cy="186" rx="58" ry="56" fill="{c2}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M188,184 C186,118 242,96 286,116 C310,128 314,158 304,184 C284,156 264,148 244,154 C224,148 206,162 188,184 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_highlight(232, 128, 22, 9, -18, 0.36),
            # ICONIC GLOSSY BLACK TREBLE-CLEF HEADPIECE + curved microphone arm by cheek!
            f'<path d="M196,126 C214,88 266,84 294,116" fill="none" stroke="{S}" stroke-width="14" stroke-linecap="round"/>',
            f'<circle cx="192" cy="186" r="14" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            f'<path d="M196,196 Q216,222 238,218" fill="none" stroke="{S}" stroke-width="6.5" stroke-linecap="round"/>',
            f'<circle cx="240" cy="218" r="5.5" fill="{c3}" stroke="{S}" stroke-width="3"/>',
            # Forehead music gem + huge luminous aqua (or shiny violet!) singing eyes
            f'<polygon points="250,136 258,148 250,160 242,148" fill="{c3}" stroke="{S}" stroke-width="3.5"/>',
            *cute_eyes(228, 274, 188, r=14, iris=eye, sclera="#ffffff", blush="#f472b6"),
            f'<path d="M242,216 Q250,224 258,216" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 649:  # Genesect: Ancient Cyborg-Insect Hunter + purple (or shiny crimson!) armor + colossal silver back laser cannon + glowing visor eyes
        s += [
            # ICONIC COLOSSAL SILVER BACK LASER CANNON mounted above shoulders + colored Drive cartridge!
            f'<path d="M168,94 L356,94 L368,136 L156,136 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<rect x="140" y="102" width="28" height="26" rx="5" fill="#1e293b" stroke="{S}" stroke-width="6"/>',
            f'<rect x="230" y="76" width="52" height="26" rx="6" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            cel_highlight(256, 108, 42, 7, 0, 0.42),
            # Segmented mechanical cyborg-insect legs
            f'<path d="M214,322 L192,412 L226,412 L242,334 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M298,322 L320,412 L286,412 L270,334 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="212" cy="364" rx="14" ry="9" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<ellipse cx="300" cy="364" rx="14" ry="9" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            # Sleek angular royal-purple (or shiny blazing crimson!) armored exoskeleton torso
            f'<path d="M204,220 L308,220 L292,334 L256,354 L220,334 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="224,232 288,232 276,312 256,326 236,312" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="244,248 268,248 264,284 248,284" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            cel_shadow("M300,226 L286,330 L262,348 L284,230 Z", 0.22),
            # Slender metallic scythe-claw cyborg arms sweeping outward
            f'<path d="M204,232 L134,256 L112,306 L140,316 L160,276 L210,262 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="114,302 88,334 128,318" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<path d="M308,232 L378,256 L400,306 L372,316 L352,276 L302,262 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="398,302 424,334 384,318" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            # Triangular armored cyborg-mantis head + sweeping antennae + HUGE GLOWING VISOR EYES!
            f'<path d="M226,154 L182,116 M286,154 L330,116" fill="none" stroke="{S}" stroke-width="11" stroke-linecap="round"/>',
            f'<path d="M226,154 L182,116 M286,154 L330,116" fill="none" stroke="{c1}" stroke-width="5" stroke-linecap="round"/>',
            f'<polygon points="194,168 256,136 318,168 296,222 256,236 216,222" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(242, 154, 18, 7, -18, 0.34),
            # Iconic oversized glowing crimson (or shiny golden!) compound visor eyes!
            f'<polygon points="204,174 248,186 242,212 212,202" fill="{eye}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<polygon points="308,174 264,186 270,212 300,202" fill="{eye}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<line x1="214" y1="184" x2="238" y2="192" stroke="#ffffff" stroke-width="4" opacity="0.72" stroke-linecap="round"/>',
            f'<line x1="298" y1="184" x2="274" y2="192" stroke="#ffffff" stroke-width="4" opacity="0.72" stroke-linecap="round"/>',
        ]
        return s

    return None

