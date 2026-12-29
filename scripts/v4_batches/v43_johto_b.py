"""
High-craft v4.3 cel-shaded SVG upgrades for Johto B Pokémon (#201–#251, skipping #211 Qwilfish & #248 Tyranitar):
  #201 Unown, #202 Wobbuffet, #203 Girafarig, #204 Pineco, #205 Forretress,
  #206 Dunsparce, #207 Gligar, #208 Steelix, #209 Snubbull, #210 Granbull,
  #212 Scizor, #213 Shuckle, #214 Heracross, #215 Sneasel, #216 Teddiursa,
  #217 Ursaring, #218 Slugma, #219 Magcargo, #220 Swinub, #221 Piloswine,
  #222 Corsola, #223 Remoraid, #224 Octillery, #225 Delibird, #226 Mantine,
  #227 Skarmory, #228 Houndour, #229 Houndoom, #230 Kingdra, #231 Phanpy,
  #232 Donphan, #233 Porygon2, #234 Stantler, #235 Smeargle, #236 Tyrogue,
  #237 Hitmontop, #238 Smoochum, #239 Elekid, #240 Magby, #241 Miltank,
  #242 Blissey, #243 Raikou, #244 Entei, #245 Suicune, #246 Larvitar,
  #247 Pupitar, #249 Lugia, #250 Ho-Oh, #251 Celebi.

Every species meets SVG_QUALITY_RULES.md: >= 14 rich anatomical primitives
(>= 12 for minimalist #201 Unown), >= 4 curved <path>/<polygon> silhouettes,
unified cel-shading highlights/shadows, expressive eyes, and 100% authentic
curated Normal & Shiny color palettes.
"""
from __future__ import annotations

from typing import Dict, List
from v4_batches.svg_primitives import OUTLINE, cel_highlight, cel_shadow, cute_eyes, fierce_eyes, dot_eyes

# Verified authentic Normal ("np") and Shiny ("sp") 5-tuples: (bg, c1, c2, c3, eye)
V43_PALETTE_OVERRIDES_JOHTO_B: Dict[int, dict] = {
    201: {"curated": True, "np": ("#1b1f2c","#1e293b","#f8fafc","#475569","#0f172a"), "sp": ("#142642","#2563eb","#f8fafc","#60a5fa","#0f172a")},
    202: {"curated": True, "np": ("#142d42","#38bdf8","#1e293b","#0284c7","#f8fafc"), "sp": ("#3b1c34","#ec4899","#1e293b","#be185d","#f8fafc")},
    203: {"curated": True, "np": ("#382e14","#facc15","#451a03","#f472b6","#f8fafc"), "sp": ("#242d40","#fde047","#451a03","#38bdf8","#f8fafc")},
    204: {"curated": True, "np": ("#173038","#3b828e","#1e4d5c","#7dd3d8","#ef4444"), "sp": ("#362c14","#d9a226","#854d0e","#fde68a","#ef4444")},
    205: {"curated": True, "np": ("#2b2134","#94a3b8","#b91c1c","#475569","#facc15"), "sp": ("#382c14","#eab308","#c2410c","#a16207","#fef08a")},
    206: {"curated": True, "np": ("#363018","#fef08a","#38bdf8","#f8fafc","#1e293b"), "sp": ("#382034","#fef08a","#f472b6","#f8fafc","#1e293b")},
    207: {"curated": True, "np": ("#381e36","#e85d9e","#7e22ce","#f9a8d4","#facc15"), "sp": ("#192445","#4f6df5","#312e81","#93c5fd","#facc15")},
    208: {"curated": True, "np": ("#222732","#94a3b8","#cbd5e1","#475569","#dc2626"), "sp": ("#3a2f14","#eab308","#fde047","#a16207","#dc2626")},
    209: {"curated": True, "np": ("#3d2234","#f9a8d4","#2563eb","#1e293b","#f8fafc"), "sp": ("#2a2042","#c4b5fd","#7e22ce","#1e293b","#f8fafc")},
    210: {"curated": True, "np": ("#2d1e3d","#c084fc","#1e293b","#f8fafc","#7e22ce"), "sp": ("#38281c","#fdba74","#1e293b","#f8fafc","#ea580c")},
    212: {"curated": True, "np": ("#3d1719","#dc2626","#1e293b","#e2e8f0","#facc15"), "sp": ("#1c361a","#65a30d","#1e293b","#e2e8f0","#facc15")},
    213: {"curated": True, "np": ("#3d1b1c","#dc2626","#facc15","#fef3c7","#1e293b"), "sp": ("#152645","#2563eb","#facc15","#fef3c7","#1e293b")},
    214: {"curated": True, "np": ("#152545","#2563eb","#1e3a8a","#facc15","#bfdbfe"), "sp": ("#3d1d34","#ec4899","#be185d","#facc15","#fbcfe8")},
    215: {"curated": True, "np": ("#1a2136","#334155","#ef4444","#facc15","#dc2626"), "sp": ("#3d1e34","#f472b6","#facc15","#fef08a","#dc2626")},
    216: {"curated": True, "np": ("#382718","#d98a3c","#fef3c7","#78350f","#1e293b"), "sp": ("#1b3822","#4ade80","#fef3c7","#15803d","#1e293b")},
    217: {"curated": True, "np": ("#332318","#8b522c","#facc15","#e6be94","#1e293b"), "sp": ("#19381e","#22c55e","#fef08a","#bbf7d0","#1e293b")},
    218: {"curated": True, "np": ("#3d1b14","#ef4444","#f97316","#facc15","#1e293b"), "sp": ("#242832","#cbd5e1","#94a3b8","#facc15","#1e293b")},
    219: {"curated": True, "np": ("#3d1a16","#ef4444","#94a3b8","#facc15","#1e293b"), "sp": ("#2c1a3d","#a855f7","#64748b","#facc15","#1e293b")},
    220: {"curated": True, "np": ("#36261a","#a86938","#5c3317","#f472b6","#1e293b"), "sp": ("#1b3822","#4ade80","#166534","#f472b6","#1e293b")},
    221: {"curated": True, "np": ("#332318","#9a5b32","#f8fafc","#5c3317","#f472b6"), "sp": ("#382f14","#eab308","#f8fafc","#854d0e","#f472b6")},
    222: {"curated": True, "np": ("#3d2232","#f472b6","#f8fafc","#fbcfe8","#1e293b"), "sp": ("#142e42","#38bdf8","#f8fafc","#bae6fd","#1e293b")},
    223: {"curated": True, "np": ("#1c2b3d","#7da8d6","#f8fafc","#475569","#1e293b"), "sp": ("#2c1c3d","#c084fc","#f8fafc","#7e22ce","#1e293b")},
    224: {"curated": True, "np": ("#3d181c","#dc2626","#facc15","#f87171","#1e293b"), "sp": ("#352f16","#b89b24","#fde047","#d4b445","#1e293b")},
    225: {"curated": True, "np": ("#3d181c","#dc2626","#f8fafc","#facc15","#1e293b"), "sp": ("#2d1a3d","#9333ea","#f8fafc","#facc15","#1e293b")},
    226: {"curated": True, "np": ("#182942","#4f7bb8","#e0f2fe","#1e3a8a","#1e293b"), "sp": ("#142e42","#0ea5e9","#f0f9ff","#0369a1","#1e293b")},
    227: {"curated": True, "np": ("#222733","#cbd5e1","#dc2626","#64748b","#facc15"), "sp": ("#332b1a","#d4b457","#22c55e","#854d0e","#facc15")},
    228: {"curated": True, "np": ("#1e1c24","#1e293b","#ea580c","#f1f5f9","#dc2626"), "sp": ("#152645","#2563eb","#ea580c","#f1f5f9","#dc2626")},
    229: {"curated": True, "np": ("#1c1a22","#1e293b","#ea580c","#e2e8f0","#dc2626"), "sp": ("#142442","#1d4ed8","#ea580c","#e2e8f0","#dc2626")},
    230: {"curated": True, "np": ("#142a45","#38bdf8","#fef3c7","#1d4ed8","#dc2626"), "sp": ("#2a1a42","#9333ea","#fef3c7","#6b21a8","#dc2626")},
    231: {"curated": True, "np": ("#162d42","#7dd3fc","#ef4444","#38bdf8","#1e293b"), "sp": ("#1c3242","#bae6fd","#f97316","#7dd3fc","#1e293b")},
    232: {"curated": True, "np": ("#202530","#94a3b8","#334155","#f8fafc","#1e293b"), "sp": ("#36261a","#c28e5c","#78350f","#f8fafc","#1e293b")},
    233: {"curated": True, "np": ("#381d2a","#f43f5e","#38bdf8","#fda4af","#fde047"), "sp": ("#1b2445","#3b82f6","#a855f7","#93c5fd","#fde047")},
    234: {"curated": True, "np": ("#36261a","#c48a54","#fef3c7","#78350f","#1e293b"), "sp": ("#1c3a1e","#4ade80","#fef3c7","#166534","#1e293b")},
    235: {"curated": True, "np": ("#332c20","#f5e6c8","#9a6b3e","#22c55e","#1e293b"), "sp": ("#38261e","#fef3c7","#b87943","#dc2626","#1e293b")},
    236: {"curated": True, "np": ("#332230","#d8a7b8","#78350f","#f472b6","#1e293b"), "sp": ("#202642","#d8b4fe","#2563eb","#38bdf8","#1e293b")},
    237: {"curated": True, "np": ("#202a3d","#60a5fa","#c48a54","#f8fafc","#1e293b"), "sp": ("#2e1c3d","#c084fc","#a855f7","#f8fafc","#1e293b")},
    238: {"curated": True, "np": ("#3d2234","#f472b6","#facc15","#fef08a","#1e293b"), "sp": ("#381e38","#f9a8d4","#fde047","#fbcfe8","#1e293b")},
    239: {"curated": True, "np": ("#3a3014","#facc15","#1e293b","#f59e0b","#0f172a"), "sp": ("#3a321a","#fef08a","#334155","#fde047","#0f172a")},
    240: {"curated": True, "np": ("#3d1b14","#ef4444","#facc15","#f97316","#1e293b"), "sp": ("#3a2814","#f59e0b","#fef08a","#fb923c","#1e293b")},
    241: {"curated": True, "np": ("#3d2232","#f9a8d4","#fef3c7","#1e293b","#38bdf8"), "sp": ("#142e42","#38bdf8","#fef3c7","#1e293b","#60a5fa")},
    242: {"curated": True, "np": ("#3d2232","#f9a8d4","#ffffff","#fef3c7","#1e293b"), "sp": ("#382438","#fbcfe8","#f5f3ff","#fed7aa","#1e293b")},
    243: {"curated": True, "np": ("#3a3014","#facc15","#7c3aed","#1e293b","#dc2626"), "sp": ("#3d2412","#f97316","#facc15","#1e293b","#dc2626")},
    244: {"curated": True, "np": ("#3b2016","#a86438","#dc2626","#cbd5e1","#facc15"), "sp": ("#2a2224","#6b554b","#475569","#e2e8f0","#facc15")},
    245: {"curated": True, "np": ("#142b45","#38bdf8","#9333ea","#e0f2fe","#dc2626"), "sp": ("#142245","#2563eb","#38bdf8","#e0f2fe","#dc2626")},
    246: {"curated": True, "np": ("#20381a","#84cc16","#dc2626","#1e293b","#facc15"), "sp": ("#1a381e","#4ade80","#a855f7","#1e293b","#facc15")},
    247: {"curated": True, "np": ("#1c2c42","#60a5fa","#334155","#93c5fd","#dc2626"), "sp": ("#2a1c42","#a855f7","#334155","#d8b4fe","#dc2626")},
    249: {"curated": True, "np": ("#162842","#f8fafc","#1d4ed8","#93c5fd","#1e293b"), "sp": ("#3b1a2a","#f8fafc","#e11d48","#fda4af","#1e293b")},
    250: {"curated": True, "np": ("#3d1a16","#dc2626","#facc15","#22c55e","#f8fafc"), "sp": ("#3a2f14","#eab308","#e2e8f0","#ea580c","#f8fafc")},
    251: {"curated": True, "np": ("#1b3a22","#86efac","#22c55e","#38bdf8","#1e293b"), "sp": ("#3d1e34","#f9a8d4","#ec4899","#38bdf8","#1e293b")},
}


def build_v43_johto_b_body(dex: int, c1: str, c2: str, c3: str, eye: str) -> List[str] | None:
    S = OUTLINE
    s: List[str] = []

    if dex == 201:  # Unown: sculpted ancient A-rune glyph with beveled stone limbs, subtle psychic aura & expressive central eye
        s += [
            # Subtle ancient psychic ring aura behind rune
            f'<circle cx="256" cy="242" r="142" fill="none" stroke="{c3}" stroke-width="4" stroke-dasharray="14 14" opacity="0.45"/>',
            # Sculpted A-glyph frame (outer beveled silhouette)
            f'<path d="M242,84 L270,84 L276,144 L366,380 C370,394 358,404 344,398 L328,386 L298,308 L214,308 L184,386 L168,398 C154,404 142,394 146,380 L236,144 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Carved inner crossbar hollow
            f'<polygon points="256,246 286,286 226,286" fill="{c3}" opacity="0.45"/>',
            # Dimensional stone bevel highlights along left legs
            f'<path d="M246,96 L158,376 M298,296 L214,296" fill="none" stroke="{c3}" stroke-width="6" stroke-linecap="round" opacity="0.72"/>',
            # Subtle carved glyph notches
            f'<path d="M242,108 L270,108 M172,344 L196,352 M340,344 L316,352" fill="none" stroke="{S}" stroke-width="4" opacity="0.5"/>',
            # Central round sculpted eye-housing
            f'<circle cx="256" cy="212" r="78" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M196,174 A72,72 0 0,1 316,174" fill="none" stroke="{c3}" stroke-width="6" stroke-linecap="round" opacity="0.75"/>',
            cel_shadow("M332,202 A78,78 0 0,1 212,276 A68,68 0 0,0 322,196 Z", 0.24),
            # Expressive wide white eye with depth shadow & dual catchlights
            f'<circle cx="256" cy="212" r="54" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<path d="M206,204 A50,50 0 0,1 306,204 A52,32 0 0,0 206,204 Z" fill="#94a3b8" opacity="0.30"/>',
            f'<circle cx="256" cy="214" r="24" fill="{c3}"/>',
            f'<circle cx="256" cy="214" r="15" fill="{eye}"/>',
            '<circle cx="244" cy="198" r="8" fill="#ffffff"/>',
            '<circle cx="268" cy="224" r="4" fill="#ffffff" opacity="0.88"/>',
            # Floating ancient dust motes
            f'<polygon points="124,186 130,196 140,202 130,208 124,218 118,208 108,202 118,196" fill="{c3}" opacity="0.75"/>',
            f'<polygon points="388,186 394,196 404,202 394,208 388,218 382,208 372,202 382,196" fill="{c3}" opacity="0.75"/>',
        ]
        return s

    if dex == 202:  # Wobbuffet: tall expressive cyan/pink punching bag saluting forehead + sneaky black tail with staring eyes!
        s += [
            # Sneaky black bulbous tail peeking from bottom-right with twin wide eyes
            f'<path d="M310,330 C354,314 408,324 414,358 C418,386 382,402 336,392 C314,386 300,370 302,348 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_highlight(368, 336, 18, 7, -14, 0.22),
            f'<circle cx="356" cy="358" r="10" fill="{eye}" stroke="{S}" stroke-width="3.5"/>',
            f'<circle cx="386" cy="358" r="10" fill="{eye}" stroke="{S}" stroke-width="3.5"/>',
            f'<circle cx="354" cy="358" r="4" fill="{S}"/><circle cx="384" cy="358" r="4" fill="{S}"/>',
            # Left dangling floppy arm
            f'<path d="M174,242 C134,256 116,304 128,334 C140,352 162,334 176,298 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Wide flared base with 4 flat stubby feet
            f'<path d="M188,376 C168,396 172,414 202,414 L238,408 L274,408 L310,414 C340,414 344,396 324,376 Z" '
            f'fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Main curvy punching-bag torso & rounded top head (organic curve, NOT a pill!)
            f'<path d="M256,102 C318,102 334,162 326,232 C320,282 344,344 328,384 C312,404 200,404 184,384 C168,344 192,282 186,232 C178,162 194,102 256,102 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_highlight(224, 152, 26, 44, -14, 0.30),
            cel_shadow("M324,186 C322,262 342,340 326,384 C308,402 246,404 218,398 C286,392 316,342 314,224 Z", 0.18),
            # Right arm raised in signature Wobbuffet forehead salute!
            f'<path d="M322,254 C368,236 378,176 346,144 C324,126 298,136 286,158 C278,174 294,190 314,182 C332,174 338,204 316,226 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Scrunched >< anime eyes
            f'<path d="M206,184 L232,198 L206,212" fill="none" stroke="{S}" stroke-width="7.5" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M306,184 L280,198 L306,212" fill="none" stroke="{S}" stroke-width="7.5" stroke-linecap="round" stroke-linejoin="round"/>',
            # Iconic wavy scrunched grin
            f'<path d="M214,244 Q228,228 242,244 Q256,260 270,244 Q284,228 298,244 Q298,266 256,268 Q214,266 214,244 Z" '
            f'fill="#1e293b" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M222,246 Q256,256 290,246" fill="none" stroke="#f8fafc" stroke-width="5" stroke-linecap="round"/>',
            # Subtle belly fold lines
            f'<path d="M222,318 Q256,332 290,318" fill="none" stroke="{c3}" stroke-width="5" opacity="0.65" stroke-linecap="round"/>',
        ]
        return s

    if dex == 203:  # Girafarig: yellow giraffe forehalf + dark brown hindhalf + pink/blue muzzle + chomping tail-head!
        s += [
            # Rear brown legs + hooves
            f'<path d="M286,314 L276,406 L300,406 L310,322 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M336,304 L348,406 L372,406 L360,310 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Front yellow legs + dark hooves
            f'<path d="M168,312 L158,406 L184,406 L194,316 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M214,316 L218,406 L242,406 L240,316 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<rect x="156" y="388" width="28" height="18" rx="4" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<rect x="216" y="388" width="26" height="18" rx="4" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            # Signature chomping dark-brown tail-head snapping to the right!
            f'<path d="M356,282 C384,264 402,232 412,214" fill="none" stroke="{c2}" stroke-width="16" stroke-linecap="round"/>',
            f'<path d="M380,192 C398,166 438,170 444,202 C448,228 424,250 398,244 C378,240 368,214 380,192 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M394,224 L436,216 L408,240 Z" fill="#dc2626" stroke="{S}" stroke-width="4"/>',
            '<polygon points="402,222 410,234 416,220 424,232 430,218" fill="#f8fafc"/>',
            f'<circle cx="404" cy="198" r="8" fill="{eye}" stroke="{S}" stroke-width="3.5"/><circle cx="406" cy="198" r="3.5" fill="{S}"/>',
            f'<circle cx="426" cy="194" r="7" fill="{eye}" stroke="{S}" stroke-width="3.5"/><circle cx="428" cy="194" r="3" fill="{S}"/>',
            # Torso: yellow front + dark brown rear split cleanly
            f'<path d="M160,282 C164,234 224,228 268,236 L264,334 C222,340 162,326 160,282 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M266,236 C322,234 370,256 368,296 C366,330 322,342 264,334 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Giraffe brown spots on yellow front & yellow spots on brown rear
            f'<circle cx="204" cy="276" r="14" fill="{c2}"/><circle cx="238" cy="306" r="10" fill="{c2}"/>',
            f'<circle cx="318" cy="272" r="12" fill="{c1}"/><circle cx="342" cy="300" r="8" fill="{c1}"/>',
            # Spiky mane running down the back of the neck
            f'<polygon points="212,138 242,148 220,174 248,184 222,208 252,222 214,242 200,152" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Long graceful yellow neck + giraffe head
            f'<path d="M168,266 C166,204 166,154 176,124 L218,128 C216,174 220,224 226,262 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Twin ossicone horns + cute ears
            f'<path d="M174,116 L160,84 M206,116 L220,84" stroke="{S}" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M174,116 L160,84 M206,116 L220,84" stroke="{c2}" stroke-width="6" stroke-linecap="round"/>',
            f'<circle cx="158" cy="82" r="9" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="222" cy="82" r="9" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<ellipse cx="146" cy="126" rx="20" ry="10" transform="rotate(-22 146 126)" fill="{c1}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="234" cy="126" rx="20" ry="10" transform="rotate(22 234 126)" fill="{c1}" stroke="{S}" stroke-width="6"/>',
            # Giraffe head + iconic pink/blue muzzle
            f'<ellipse cx="190" cy="144" rx="46" ry="38" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="154" cy="158" rx="34" ry="22" fill="{c3}" stroke="{S}" stroke-width="6.5"/>',
            cel_highlight(190, 122, 18, 8, -14, 0.30),
            f'<circle cx="140" cy="154" r="3.5" fill="{S}"/><circle cx="156" cy="154" r="3.5" fill="{S}"/>',
            f'<path d="M144,168 Q160,176 174,166" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
            *cute_eyes(178, 212, 138, r=10, iris="#1e293b", sclera=eye),
        ]
        return s

    if dex == 204:  # Pineco: sculpted overlapping-scale pine cone bug with top stem & fierce glowing red eyes!
        s += [
            # Top pine-stem peg
            f'<path d="M242,108 L248,74 C252,66 264,66 268,74 L272,108 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Outer layered pinecone body contour
            f'<path d="M256,102 C318,108 378,176 382,258 C386,338 334,398 256,406 C178,398 126,338 130,258 C134,176 194,108 256,102 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Bottom tier overlapping pine scales
            f'<path d="M160,336 Q204,404 256,408 Q308,404 352,336 Q306,360 256,354 Q206,360 160,336 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M132,276 Q170,356 226,356 L256,326 L286,356 Q342,356 380,276 Q334,306 256,302 Q178,306 132,276 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Middle-lower flared wing-like scales
            f'<polygon points="122,248 164,294 218,268 188,216" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="390,248 348,294 294,268 324,216" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="212,262 256,318 300,262 256,238" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Dark recessed visor slit housing Pineco's intense eyes
            f'<path d="M168,224 Q256,204 344,224 Q332,264 256,266 Q180,264 168,224 Z" fill="#0f172a" stroke="{S}" stroke-width="6"/>',
            *fierce_eyes(214, 298, 236, w=38, h=22, iris=eye, sclera="#ffffff"),
            # Upper crown overlapping scales casting a brow shadow
            f'<polygon points="146,184 188,226 244,202 204,136" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="366,184 324,226 268,202 308,136" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M214,132 L256,102 L298,132 L284,210 L256,226 L228,210 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Crisp specular rim highlights on upper pine scales
            f'<path d="M236,128 L256,114 L276,128 M174,178 L206,154 M228,274 L256,298 L284,274" fill="none" stroke="{c3}" stroke-width="5.5" stroke-linecap="round" opacity="0.82"/>',
            cel_shadow("M374,234 C384,322 336,392 256,404 C318,386 358,330 362,240 Z", 0.22),
        ]
        return s

    if dex == 205:  # Forretress: heavy armored double-shell fortress with 4 jutting turret cannons & crimson core!
        s += [
            # 4 protruding tubular steel turret cannons (upper-left, upper-right, lower-left, lower-right)
            f'<path d="M162,172 L96,136 L112,110 L178,146 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<ellipse cx="104" cy="123" rx="10" ry="16" transform="rotate(28 104 123)" fill="#0f172a" stroke="{S}" stroke-width="4"/>',
            f'<path d="M350,172 L416,136 L400,110 L334,146 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<ellipse cx="408" cy="123" rx="10" ry="16" transform="rotate(-28 408 123)" fill="#0f172a" stroke="{S}" stroke-width="4"/>',
            f'<path d="M158,342 L98,378 L114,402 L174,366 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<ellipse cx="106" cy="390" rx="10" ry="15" transform="rotate(-30 106 390)" fill="#0f172a" stroke="{S}" stroke-width="4"/>',
            f'<path d="M354,342 L414,378 L398,402 L338,366 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<ellipse cx="406" cy="390" rx="10" ry="15" transform="rotate(30 406 390)" fill="#0f172a" stroke="{S}" stroke-width="4"/>',
            # Crimson inner fleshy core visible between the upper & lower armor shells
            f'<ellipse cx="256" cy="256" rx="146" ry="118" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            # Recessed dark eye-visor shadow inside core
            f'<path d="M158,244 Q256,222 354,244 L344,282 Q256,296 168,282 Z" fill="#0f172a" opacity="0.88"/>',
            # Lower scalloped metallic shell
            f'<path d="M114,288 C134,374 196,406 256,406 C316,406 378,374 398,288 C362,318 308,308 256,318 C204,308 150,318 114,288 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M188,314 L196,386 M256,318 L256,402 M324,314 L316,386" fill="none" stroke="{c3}" stroke-width="6" stroke-linecap="round"/>',
            # Upper scalloped metallic shell dome
            f'<path d="M114,224 C134,132 196,104 256,104 C316,104 378,132 398,224 C362,196 308,208 256,196 C204,208 150,196 114,224 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M188,200 L198,122 M256,196 L256,108 M324,200 L314,122" fill="none" stroke="{c3}" stroke-width="6" stroke-linecap="round"/>',
            cel_highlight(218, 148, 46, 18, -18, 0.34),
            cel_shadow("M386,296 C370,370 314,404 256,404 C310,392 356,356 376,298 Z", 0.22),
            # Fierce glowing yellow eyes peeking out of the dark armored slit!
            *fierce_eyes(212, 300, 260, w=40, h=20, iris="#dc2626", sclera=eye),
        ]
        return s

    if dex == 206:  # Dunsparce: plump butter-yellow land snake with sky-blue/pink belly, tiny white wings & drill tail!
        s += [
            # Iconic conical ivory drill-tail spiraling right
            f'<path d="M352,294 L438,266 L372,334 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M376,288 L392,316 M398,280 L410,300" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
            # Tiny scalloped white back wings
            f'<path d="M238,202 C214,154 248,136 276,162 C288,176 286,198 274,210 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M276,204 C296,154 334,148 338,178 C340,196 320,214 298,218 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Plump curving yellow serpent body
            f'<path d="M114,296 C116,226 178,194 256,200 C330,206 382,248 378,308 C374,358 318,378 242,374 C164,370 112,350 114,296 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Iconic sky-blue / pink belly & dorsal stripes
            f'<path d="M158,348 C210,378 308,378 354,342 C318,324 202,324 158,348 Z" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<path d="M214,202 C226,238 228,274 218,306 L248,308 C258,274 256,238 244,200 Z" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            f'<path d="M286,208 C298,242 298,276 288,306 L316,306 C326,274 326,242 312,214 Z" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            cel_highlight(206, 226, 36, 14, -14, 0.32),
            cel_shadow("M376,294 C374,354 316,374 242,372 C304,366 354,344 368,296 Z", 0.18),
            # Broad cheerful Dunsparce head & wide sky-blue/pink lower jaw
            f'<path d="M98,288 C102,226 154,202 204,224 C226,248 222,306 198,334 C158,354 96,342 98,288 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M104,310 C124,352 178,356 202,332 C176,322 134,322 104,310 Z" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            # Signature twin white chin fangs/spikes
            f'<polygon points="122,334 114,370 144,346" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="154,342 154,378 176,346" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Sleepy half-closed curved eyes + cute smile
            f'<path d="M126,270 Q146,284 166,270" fill="none" stroke="{eye}" stroke-width="7" stroke-linecap="round"/>',
            f'<path d="M128,266 L166,266" fill="none" stroke="{c2}" stroke-width="7" stroke-linecap="round"/>',
            f'<path d="M174,274 Q190,284 204,274" fill="none" stroke="{eye}" stroke-width="6.5" stroke-linecap="round"/>',
            f'<path d="M108,306 Q142,324 176,308" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 207:  # Gligar: magenta/blue gliding scorpion-bat with purple wing membranes, crab pincers & overhead stinger tail!
        s += [
            # Arched segmented scorpion tail curving overhead with gleaming barb
            f'<path d="M294,326 C386,318 424,224 390,148 C372,110 326,96 290,118" fill="none" stroke="{S}" stroke-width="28" stroke-linecap="round"/>',
            f'<path d="M294,326 C386,318 424,224 390,148 C372,110 326,96 290,118" fill="none" stroke="{c1}" stroke-width="14" stroke-linecap="round"/>',
            f'<polygon points="292,118 258,100 264,132 288,128" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Broad violet patagium gliding wing membranes spanning arms to legs
            f'<path d="M124,202 C108,268 122,334 174,352 L226,318 L206,236 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M388,202 C404,268 390,334 338,352 L286,318 L306,236 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Raised armored arms + massive crab-like pincers
            f'<path d="M196,246 L138,208 L92,172 C84,196 102,226 130,224 L112,188 L142,182 C136,158 106,148 92,172 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M316,246 L374,208 L420,172 C428,196 410,226 382,224 L400,188 L370,182 C376,158 406,148 420,172 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Splayed clawed bat feet
            f'<path d="M204,336 L176,396 L202,404 L224,350 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M308,336 L336,396 L310,404 L288,350 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Sleek torso + armored chest plate
            f'<ellipse cx="256" cy="296" rx="58" ry="60" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M214,282 Q256,266 298,282 Q290,336 256,342 Q222,336 214,282 Z" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            cel_shadow("M310,278 C314,326 286,354 256,356 C284,344 300,318 302,278 Z", 0.20),
            # Large pointed bat ears
            f'<polygon points="204,188 156,112 232,162" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="202,178 174,132 222,162" fill="{c2}"/>',
            f'<polygon points="308,188 356,112 280,162" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="310,178 338,132 290,162" fill="{c2}"/>',
            # Expressive scorpion-bat head with fierce yellow eyes, fangs & cheeky pink tongue!
            f'<ellipse cx="256" cy="204" rx="64" ry="52" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            cel_highlight(234, 170, 22, 10, -20, 0.28),
            *fierce_eyes(224, 288, 198, w=32, h=18, iris="#1e293b", sclera=eye),
            f'<path d="M220,228 Q256,252 292,228" fill="#1e293b" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            '<polygon points="228,228 234,242 242,228" fill="#f8fafc"/><polygon points="270,228 278,242 284,228" fill="#f8fafc"/>',
            f'<path d="M248,236 C248,256 264,264 268,248 C270,240 260,234 248,236 Z" fill="#fb7185" stroke="{S}" stroke-width="4"/>',
        ]
        return s

    if dex == 208:  # Steelix: towering coiled iron/gold serpent with spiked boulders, armored jaw & fierce red eyes!
        s += [
            # Tapering pointed steel tail behind
            f'<polygon points="380,356 446,318 408,386" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Sweeping segmented steel boulder body coiling in an imposing S-arc
            f'<ellipse cx="372" cy="364" rx="44" ry="38" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="322" cy="378" rx="48" ry="42" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="304,344 294,306 334,340" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="368" rx="54" ry="48" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="186" cy="340" rx="54" ry="48" fill="{c3}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="140,342 96,354 142,374" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<ellipse cx="144" cy="274" rx="52" ry="48" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="164" cy="204" rx="50" ry="44" fill="{c3}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="122,190 78,166 130,162" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Massive armored Steelix head facing forward-right with heavy lower jaw
            f'<path d="M188,168 L224,104 L322,102 L384,158 L372,226 L310,256 L210,248 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Iconic silver/gold jaw plate & beveled brow ridges
            f'<path d="M214,204 L374,196 L362,250 L294,274 L218,256 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="222,134 294,116 356,144 334,162 246,158" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Open metallic maw with square iron block teeth
            f'<polygon points="236,196 364,190 352,228 244,228" fill="#0f172a" stroke="{S}" stroke-width="5"/>',
            f'<rect x="250" y="196" width="22" height="16" fill="{c2}" stroke="{S}" stroke-width="3.5"/>',
            f'<rect x="282" y="194" width="22" height="16" fill="{c2}" stroke="{S}" stroke-width="3.5"/>',
            f'<rect x="314" y="192" width="22" height="16" fill="{c2}" stroke="{S}" stroke-width="3.5"/>',
            f'<rect x="266" y="214" width="20" height="14" fill="{c2}" stroke="{S}" stroke-width="3.5"/>',
            f'<rect x="300" y="212" width="20" height="14" fill="{c2}" stroke="{S}" stroke-width="3.5"/>',
            # Fierce glowing crimson eyes + chrome specular bands
            *fierce_eyes(258, 326, 166, w=38, h=20, iris=eye, sclera="#fef08a"),
            cel_highlight(264, 126, 32, 10, -10, 0.36),
            cel_highlight(244, 344, 24, 12, -20, 0.30),
        ]
        return s

    if dex == 209:  # Snubbull: grumpy pink fairy bulldog in blue polka-dot dress with lower fangs & droopy ears!
        s += [
            # Stubby pink paws
            f'<ellipse cx="204" cy="392" rx="28" ry="18" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="308" cy="392" rx="28" ry="18" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            # Flared blue/purple polka-dot fairy dress
            f'<path d="M188,272 L324,272 L354,376 Q326,396 296,380 Q256,398 216,380 Q186,396 158,376 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Dark polka dots on dress
            f'<circle cx="212" cy="336" r="14" fill="{c3}"/><circle cx="256" cy="356" r="15" fill="{c3}"/><circle cx="304" cy="336" r="14" fill="{c3}"/>',
            cel_shadow("M324,276 L350,374 Q324,392 296,378 C318,354 320,312 316,276 Z", 0.22),
            # Short chubby arms
            f'<ellipse cx="164" cy="316" rx="24" ry="34" transform="rotate(24 164 316)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="348" cy="316" rx="24" ry="34" transform="rotate(-24 348 316)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            # Black neck ruff collar
            f'<path d="M184,264 Q256,296 328,264 L322,286 Q256,316 190,286 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Floppy ruffled bulldog ears
            f'<path d="M182,162 C136,126 112,174 134,218 C148,236 174,228 186,204 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M330,162 C376,126 400,174 378,218 C364,236 338,228 326,204 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Wide jowly bulldog head
            f'<path d="M174,198 C174,142 214,122 256,122 C298,122 338,142 338,198 C354,242 332,278 256,278 C180,278 158,242 174,198 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_highlight(232, 148, 28, 12, -16, 0.30),
            # Grumpy brow + eyes + dark pug snout
            *fierce_eyes(222, 290, 194, w=30, h=18, iris="#1e293b", sclera=eye),
            f'<ellipse cx="256" cy="222" rx="24" ry="15" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            # Iconic upturned bulldog underbite with two prominent white fangs!
            f'<path d="M202,250 Q256,226 310,250" fill="none" stroke="{S}" stroke-width="7" stroke-linecap="round"/>',
            f'<polygon points="210,248 220,218 234,244" fill="{eye}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="302,248 292,218 278,244" fill="{eye}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 210:  # Granbull: stocky muscular lilac/peach bulldog with huge lower tusks & black studded collar/cuffs!
        s += [
            # Sturdy muscular legs & paws
            f'<path d="M182,332 L170,404 L216,406 L226,342 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M330,332 L342,404 L296,406 L286,342 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Heavy hunched muscular torso
            f'<path d="M164,264 C164,218 208,198 256,198 C304,198 348,218 348,264 C354,328 326,368 256,368 C186,368 158,328 164,264 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_shadow("M344,256 C352,324 322,366 256,366 C302,354 332,322 334,258 Z", 0.20),
            # Muscular arms with thick black spiked wrist cuffs
            f'<path d="M174,246 C128,264 114,316 130,352 L168,342 L182,286 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<rect x="118" y="310" width="44" height="22" rx="8" transform="rotate(-16 140 321)" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            f'<path d="M338,246 C384,264 398,316 382,352 L344,342 L330,286 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<rect x="350" y="310" width="44" height="22" rx="8" transform="rotate(16 372 321)" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            # Iconic thick black studded collar
            f'<path d="M180,224 Q256,260 332,224 L328,256 Q256,290 184,256 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<circle cx="212" cy="254" r="6" fill="{c3}"/><circle cx="256" cy="264" r="7" fill="{c3}"/><circle cx="300" cy="254" r="6" fill="{c3}"/>',
            # Large folded hound ears
            f'<path d="M188,136 C136,118 122,172 152,206 L186,184 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M324,136 C376,118 390,172 360,206 L326,184 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Heavy bulldog head + prominent lower jaw
            f'<path d="M182,162 C184,114 220,100 256,100 C292,100 328,114 330,162 C346,204 332,246 256,246 C180,246 166,204 182,162 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_highlight(234, 126, 26, 12, -16, 0.28),
            # Fierce scowl eyes + dark pug nose
            *fierce_eyes(222, 290, 162, w=32, h=18, iris="#1e293b", sclera=c3),
            f'<ellipse cx="256" cy="186" rx="22" ry="13" fill="{c2}"/>',
            # Massive iconic Granbull lower ivory tusks jutting skyward!
            f'<path d="M196,216 Q256,194 316,216" fill="none" stroke="{S}" stroke-width="7.5" stroke-linecap="round"/>',
            f'<path d="M196,220 C184,180 198,150 212,158 C216,178 216,204 224,218 Z" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M316,220 C328,180 314,150 300,158 C296,178 296,204 288,218 Z" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 212:  # Scizor: sleek crimson/lime armored mantis with silver wings, triple-crest head & HUGE eye-spot pincers!
        s += [
            # Sleek sweeping translucent silver wings behind shoulders
            f'<polygon points="228,226 116,118 128,196 206,244" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="284,226 396,118 384,196 306,244" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="218,248 134,214 152,262 214,268" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="294,248 378,214 360,262 298,268" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Armored insectoid legs + pointed steel feet
            f'<path d="M222,316 L186,360 L198,410 L224,410 L220,362 L242,326 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M290,316 L326,360 L314,410 L288,410 L292,362 L270,326 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Segmented black waist + crimson-plated abdomen
            f'<ellipse cx="256" cy="322" rx="34" ry="32" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M228,318 L284,318" stroke="{c2}" stroke-width="8"/>',
            f'<rect x="236" y="270" width="40" height="32" rx="10" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            # Broad armored chest + metallic shoulder pauldrons
            f'<polygon points="204,218 256,198 308,218 292,276 220,276" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_highlight(244, 224, 22, 10, -16, 0.30),
            # Sleek black upper arms leading to MASSIVE iconic Scizor eye-spot pincers!
            f'<path d="M206,228 L146,246" stroke="{S}" stroke-width="20" stroke-linecap="round"/>',
            f'<path d="M206,228 L146,246" stroke="{c2}" stroke-width="10" stroke-linecap="round"/>',
            f'<path d="M306,228 L366,246" stroke="{S}" stroke-width="20" stroke-linecap="round"/>',
            f'<path d="M306,228 L366,246" stroke="{c2}" stroke-width="10" stroke-linecap="round"/>',
            # Left giant pincer claw with black/yellow eye-spot
            f'<path d="M158,244 C138,208 82,210 74,254 C68,294 106,332 146,318 C166,308 168,274 158,244 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M74,264 L118,270 L78,286" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<circle cx="122" cy="248" r="14" fill="{c2}" stroke="{S}" stroke-width="4"/><circle cx="122" cy="248" r="7" fill="{eye}"/>',
            # Right giant pincer claw with black/yellow eye-spot
            f'<path d="M354,244 C374,208 430,210 438,254 C444,294 406,332 366,318 C346,308 344,274 354,244 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M438,264 L394,270 L434,286" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<circle cx="390" cy="248" r="14" fill="{c2}" stroke="{S}" stroke-width="4"/><circle cx="390" cy="248" r="7" fill="{eye}"/>',
            # Aerodynamic triple-crested mantis head + fierce golden eyes
            f'<polygon points="220,148 198,86 244,126 256,78 268,126 314,86 292,148" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M214,152 Q256,124 298,152 L288,198 Q256,216 224,198 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            *fierce_eyes(232, 280, 166, w=30, h=16, iris="#1e293b", sclera=eye),
        ]
        return s

    if dex == 213:  # Shuckle: domed scarlet/blue perforated shell + cute yellow noodle head & 4 floppy limbs!
        s += [
            # Rear yellow noodle legs emerging from shell
            f'<path d="M188,342 C164,368 148,392 162,404 C178,412 198,394 214,362 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M324,342 C348,368 364,392 350,404 C334,412 314,394 298,362 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Plump domed perforated rock shell
            f'<path d="M142,276 C140,174 196,126 266,126 C340,126 390,180 386,278 C382,348 334,378 262,378 C192,378 144,346 142,276 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_highlight(244, 168, 42, 20, -18, 0.28),
            cel_shadow("M382,248 C384,334 334,376 262,376 C318,366 364,328 372,252 Z", 0.22),
            # Iconic cream-rimmed shell openings
            f'<circle cx="268" cy="176" r="24" fill="{c3}" stroke="{S}" stroke-width="6"/><circle cx="268" cy="176" r="14" fill="#1e293b"/>',
            f'<circle cx="336" cy="236" r="22" fill="{c3}" stroke="{S}" stroke-width="6"/><circle cx="336" cy="236" r="12" fill="#1e293b"/>',
            f'<circle cx="256" cy="264" r="26" fill="{c3}" stroke="{S}" stroke-width="6"/><circle cx="256" cy="264" r="15" fill="#1e293b"/>',
            f'<circle cx="326" cy="318" r="20" fill="{c3}" stroke="{S}" stroke-width="6"/><circle cx="326" cy="318" r="11" fill="#1e293b"/>',
            # Front opening rim + extending yellow noodle neck & head!
            f'<ellipse cx="168" cy="252" rx="22" ry="28" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<path d="M168,256 C132,256 106,226 112,188 C118,158 156,154 166,184 C172,202 152,226 172,236 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Front noodle arms poking out lower holes
            f'<ellipse cx="196" cy="336" rx="20" ry="18" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            f'<path d="M192,338 C156,348 122,360 112,344 C104,330 132,318 186,324 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M332,320 C368,336 400,348 408,332 C414,318 386,304 338,308 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Cute sleepy Shuckle bead eyes & gentle little smile
            *dot_eyes(126, 152, 186, r=6.5, color=eye),
            f'<path d="M126,204 Q138,212 150,204" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 214:  # Heracross: mighty blue/pink rhinoceros beetle with huge Y-forked horn, armored carapace & golden eyes!
        s += [
            # Sturdy spiked beetle legs
            f'<path d="M196,336 L168,384 L182,412 L212,404 L214,352 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M316,336 L344,384 L330,412 L300,404 L298,352 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Muscular arms with beetle fore-claws
            f'<path d="M180,256 C134,264 106,308 118,342 L152,334 L178,288 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="118,342 104,364 134,358 148,336" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<path d="M332,256 C378,264 406,308 394,342 L360,334 L334,288 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="394,342 408,364 378,358 364,336" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Broad glossy armored carapace torso
            f'<path d="M174,262 C174,204 212,188 256,188 C300,188 338,204 338,262 C340,330 310,368 256,368 C202,368 172,330 174,262 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Darker armored abdomen plates + vertical carapace ridge
            f'<path d="M196,306 Q256,326 316,306 L306,354 Q256,374 206,354 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<line x1="256" y1="226" x2="256" y2="314" stroke="{c2}" stroke-width="6" stroke-linecap="round"/>',
            cel_highlight(224, 242, 24, 34, -14, 0.28),
            cel_shadow("M334,254 C338,324 308,364 256,366 C298,354 322,320 326,256 Z", 0.22),
            # Curved antennae flanking head
            f'<path d="M214,174 Q174,158 158,176 M298,174 Q338,158 354,176" fill="none" stroke="{S}" stroke-width="11" stroke-linecap="round"/>',
            f'<path d="M214,174 Q174,158 158,176 M298,174 Q338,158 354,176" fill="none" stroke="{c1}" stroke-width="5" stroke-linecap="round"/>',
            # Beetle head dome
            f'<ellipse cx="256" cy="196" rx="58" ry="44" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            # Iconic towering Y-forked Heracross rhinoceros horn!
            f'<path d="M238,162 C236,126 238,94 210,72 C226,64 244,76 256,92 C268,76 286,64 302,72 C274,94 276,126 274,162 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M236,126 L276,126 M240,144 L272,144" fill="none" stroke="{c2}" stroke-width="5.5" stroke-linecap="round"/>',
            cel_highlight(248, 108, 10, 22, -8, 0.30),
            # Bright golden beetle eyes + mandible line
            *fierce_eyes(224, 288, 198, w=32, h=18, iris="#1e293b", sclera=c3),
            f'<path d="M236,222 Q256,232 276,222" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 215:  # Sneasel: sleek slate/pink ice-weasel with long asymmetrical ear-feather, golden gems, white claws & feathered tail!
        s += [
            # Fanned triple feather tail behind right
            f'<path d="M294,322 L386,262 L354,316 L412,304 L362,346 L402,368 L314,352 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Agile digitigrade legs + twin gleaming white toe claws
            f'<path d="M214,328 L184,386 L216,404 L238,348 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M298,328 L328,386 L296,404 L274,348 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            '<polygon points="184,394 166,406 196,406" fill="#f8fafc" stroke="#0f172a" stroke-width="4.5"/>',
            '<polygon points="328,394 346,406 316,406" fill="#f8fafc" stroke="#0f172a" stroke-width="4.5"/>',
            # Sleek weasel torso + golden chest gem
            f'<path d="M212,248 C210,224 302,224 300,248 L312,334 C306,356 206,356 200,334 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="276" rx="14" ry="18" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            cel_shadow("M298,256 L308,334 C302,350 264,354 248,352 C280,342 294,316 294,258 Z", 0.22),
            # Slashing arms with iconic long twin curved white ice-claws!
            f'<path d="M214,254 L152,278 L164,306 L218,284 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M154,282 C122,278 102,294 98,314 C118,308 138,302 156,298 Z" fill="#f8fafc" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<path d="M162,296 C134,308 118,326 120,344 C138,332 154,320 166,308 Z" fill="#f8fafc" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<path d="M298,254 L360,278 L348,306 L294,284 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M358,282 C390,278 410,294 414,314 C394,308 374,302 356,298 Z" fill="#f8fafc" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<path d="M350,296 C378,308 394,326 392,344 C374,332 358,320 346,308 Z" fill="#f8fafc" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Iconic asymmetrical LONG scarlet/yellow ear-feather streaming left!
            f'<path d="M216,158 C176,104 114,96 92,138 C124,142 154,158 188,184 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Pointed dark cat ears
            f'<polygon points="212,162 192,114 238,144" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="300,162 324,114 274,144" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Sharp weasel head + golden forehead gem + sly crimson eyes + cheeky smirk
            f'<path d="M196,192 C196,144 226,132 256,132 C286,132 316,144 316,192 C316,226 286,244 256,244 C226,244 196,226 196,192 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="158" rx="10" ry="13" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            *fierce_eyes(228, 284, 194, w=30, h=17, iris=eye, sclera="#ffffff"),
            f'<path d="M236,222 Q256,232 278,218" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 216:  # Teddiursa: adorable honey-brown/mint bear cub with glowing cream forehead crescent & paw raised to mouth!
        s += [
            # Fluffy round tail puff behind
            f'<path d="M312,334 C334,316 364,334 352,360 C340,378 312,370 308,348 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Cute seated bear paws with light foot pads
            f'<path d="M174,382 C174,358 214,354 236,374 C240,398 212,412 186,404 C174,398 172,390 174,382 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="204" cy="384" rx="18" ry="13" fill="{c2}"/>',
            f'<path d="M338,382 C338,358 298,354 276,374 C272,398 300,412 326,404 C338,398 340,390 338,382 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="308" cy="384" rx="18" ry="13" fill="{c2}"/>',
            # Plump organic bear cub body
            f'<path d="M184,318 C184,264 214,244 256,244 C298,244 328,264 328,318 C328,366 298,388 256,388 C214,388 184,366 184,318 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_shadow("M324,288 C330,340 302,382 256,386 C294,376 316,342 318,292 Z", 0.18),
            # Left arm down cutely
            f'<path d="M196,276 C164,282 148,318 168,338 C186,346 202,324 206,298 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Big round teddy ears with dark inner hollows
            f'<circle cx="178" cy="146" r="34" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="178" cy="148" r="18" fill="{c3}"/>',
            f'<circle cx="334" cy="146" r="34" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="334" cy="148" r="18" fill="{c3}"/>',
            # Round bear head with cute top fur tuft
            f'<path d="M174,204 C174,154 206,134 246,134 L256,120 L266,134 C306,134 338,154 338,204 C338,252 302,274 256,274 C210,274 174,252 174,204 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_highlight(224, 162, 26, 12, -20, 0.28),
            # Iconic bright cream CRESCENT MOON right on forehead!
            f'<path d="M234,152 A28,28 0 1,0 278,152 A22,22 0 1,1 234,152 Z" fill="{c2}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            # Creamy teddy muzzle + button nose + happy smile
            f'<ellipse cx="256" cy="236" rx="44" ry="30" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="256" cy="224" rx="13" ry="9" fill="{eye}"/>',
            f'<path d="M238,242 Q256,256 274,242" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
            # Sparkling big cute eyes
            *cute_eyes(214, 298, 206, r=14, iris=eye, sclera="#ffffff"),
            # Right paw raised sweetly toward mouth (classic Teddiursa pose!)
            f'<path d="M312,296 C322,266 306,238 282,244 C264,250 264,278 286,298 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="288" cy="260" rx="10" ry="12" transform="rotate(-26 288 260)" fill="{c2}"/>',
        ]
        return s

    if dex == 217:  # Ursaring: towering fierce grizzly bear with spiky shoulder ruff, golden chest ring & long white claws!
        s += [
            # Heavy powerful bear legs + white claws
            f'<path d="M180,334 L166,406 L224,406 L232,344 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M332,334 L346,406 L288,406 L280,344 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            '<polygon points="172,406 164,422 184,412" fill="#f8fafc" stroke="#0f172a" stroke-width="4"/>',
            '<polygon points="340,406 348,422 328,412" fill="#f8fafc" stroke="#0f172a" stroke-width="4"/>',
            # Broad muscular grizzly torso with spiky shoulder fur flares
            f'<path d="M158,256 L134,218 L178,214 C194,186 318,186 334,214 L378,218 L354,256 C362,328 326,372 256,372 C186,372 150,328 158,256 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_shadow("M350,256 C358,326 322,368 256,370 C306,358 336,324 340,256 Z", 0.22),
            # Iconic bright GOLDEN-YELLOW CHEST RING!
            f'<circle cx="256" cy="288" r="44" fill="none" stroke="{S}" stroke-width="26"/>',
            f'<circle cx="256" cy="288" r="44" fill="none" stroke="{c2}" stroke-width="15"/>',
            # Massive slashing bear arms + 3 long sharp white claws each
            f'<path d="M168,246 C122,262 96,304 108,342 L152,338 L176,288 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            '<polygon points="108,340 84,364 120,350 112,374 138,348 148,368 154,336" fill="#f8fafc" stroke="#0f172a" stroke-width="5" stroke-linejoin="round"/>',
            f'<path d="M344,246 C390,262 416,304 404,342 L360,338 L336,288 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            '<polygon points="404,340 428,364 392,350 400,374 374,348 364,368 358,336" fill="#f8fafc" stroke="#0f172a" stroke-width="5" stroke-linejoin="round"/>',
            # Round bear ears + fierce wide grizzly head
            f'<circle cx="192" cy="126" r="26" fill="{c1}" stroke="{S}" stroke-width="8"/><circle cx="192" cy="128" r="12" fill="{c3}"/>',
            f'<circle cx="320" cy="126" r="26" fill="{c1}" stroke="{S}" stroke-width="8"/><circle cx="320" cy="128" r="12" fill="{c3}"/>',
            f'<ellipse cx="256" cy="166" rx="70" ry="56" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            cel_highlight(234, 132, 24, 10, -18, 0.26),
            # Tan snout + roaring grizzly mouth with fangs
            f'<ellipse cx="256" cy="194" rx="40" ry="26" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="256" cy="180" rx="12" ry="8" fill="{eye}"/>',
            f'<path d="M228,198 Q256,222 284,198 Z" fill="#7f1d1d" stroke="{S}" stroke-width="5"/>',
            '<polygon points="234,198 240,210 246,198" fill="#f8fafc"/><polygon points="266,198 272,210 278,198" fill="#f8fafc"/>',
            *fierce_eyes(222, 290, 158, w=32, h=17, iris="#1e293b", sclera="#ffffff"),
        ]
        return s

    if dex == 218:  # Slugma: bubbling molten magma/silver slug with flame head crests & huge protruding yellow eyes!
        s += [
            # Melted magma puddle base with glowing wave contour
            f'<path d="M98,358 C94,322 146,304 202,312 L338,312 C384,306 420,330 414,364 C408,396 348,408 256,408 C164,408 102,394 98,358 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Bubbling molten ripples on puddle
            f'<ellipse cx="356" cy="356" rx="26" ry="12" fill="{c2}" opacity="0.85"/>',
            f'<ellipse cx="146" cy="364" rx="22" ry="10" fill="{c2}" opacity="0.85"/>',
            # Flowing arched slug body rising up from lava pool with back flame-crests
            f'<path d="M138,358 C126,274 156,184 218,166 C236,128 268,118 282,158 C316,136 346,162 328,204 '
            f'C362,212 374,252 346,282 C376,296 382,340 356,368 C312,390 184,394 138,358 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Molten inner lava glow streaks + cel-shading
            f'<path d="M174,344 C170,278 196,216 248,196 C232,240 238,302 268,348 Z" fill="{c2}" opacity="0.72"/>',
            cel_highlight(202, 232, 22, 36, -16, 0.34),
            cel_shadow("M346,282 C374,304 378,348 354,370 C320,388 262,396 226,392 C304,382 344,346 336,288 Z", 0.20),
            # Twin magma cheek-drops + wavy smile
            f'<path d="M188,286 Q216,304 246,296 Q274,304 300,286" fill="none" stroke="{S}" stroke-width="6.5" stroke-linecap="round"/>',
            # Huge iconic protruding round YELLOW eyes on magma stalks!
            f'<circle cx="206" cy="212" r="34" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="282" cy="212" r="34" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="208" cy="214" r="14" fill="{eye}"/>',
            f'<circle cx="280" cy="214" r="14" fill="{eye}"/>',
            '<circle cx="196" cy="198" r="8" fill="#ffffff"/><circle cx="268" cy="198" r="8" fill="#ffffff"/>',
            # Glowing lava bubbles floating around
            f'<circle cx="144" cy="206" r="10" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="378" cy="214" r="12" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
        ]
        return s

    if dex == 219:  # Magcargo: lava/purple snail carrying a huge spiraled volcanic rock shell with erupting flame wisps!
        s += [
            # Erupting flame wisps leaping off the volcanic shell!
            f'<path d="M236,136 C228,96 262,84 274,116 C294,88 326,102 314,142 Z" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M358,196 C392,174 422,194 398,232 Z" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Huge spiraled cooled volcanic rock shell on back
            f'<path d="M212,262 C210,164 276,120 344,142 C406,162 426,238 396,304 C372,354 294,376 232,344 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Volcanic spiral swirl + glowing magma fissure cracks in shell
            f'<path d="M324,186 C366,192 380,240 356,278 C332,312 282,306 270,268 C262,238 288,214 316,222 C336,228 338,254 318,262" '
            f'fill="none" stroke="{S}" stroke-width="8" stroke-linecap="round"/>',
            f'<path d="M276,166 L296,196 M366,296 L386,312" fill="none" stroke="{c3}" stroke-width="6" stroke-linecap="round"/>',
            cel_shadow("M394,202 C416,254 396,322 332,354 C370,322 388,272 384,210 Z", 0.24),
            # Flowing lava snail body + puddle base
            f'<path d="M106,368 C104,330 144,316 184,318 C142,272 138,202 184,180 C216,164 252,188 258,228 '
            f'C266,274 288,318 352,336 C394,348 408,382 370,398 C312,412 146,412 106,368 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_highlight(178, 224, 20, 26, -18, 0.30),
            # Magma brow crest + intense glowing yellow snail eyes
            f'<path d="M148,196 Q188,162 232,196" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<circle cx="174" cy="236" r="24" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="228" cy="236" r="24" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="176" cy="238" r="10" fill="{eye}"/><circle cx="226" cy="238" r="10" fill="{eye}"/>',
            '<circle cx="168" cy="226" r="6" fill="#ffffff"/><circle cx="220" cy="226" r="6" fill="#ffffff"/>',
            # Wavy molten mouth
            f'<path d="M154,284 Q194,306 238,284" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
        ]
        return s

    if dex == 220:  # Swinub: ultra-cute shaggy striped pig-loaf with scalloped fur fringe & bright pink pig snout!
        s += [
            # Tiny tucked hooves peeking beneath fur fringe
            f'<ellipse cx="174" cy="366" rx="22" ry="14" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="338" cy="366" rx="22" ry="14" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            # Shaggy rounded pig-loaf silhouette with scalloped bottom fur tufts (NOT a plain oval!)
            f'<path d="M104,316 C98,214 166,154 256,154 C346,154 414,214 408,316 '
            f'C406,348 384,368 358,360 Q332,380 306,362 Q280,382 256,364 Q232,382 206,362 Q180,380 154,360 C128,368 106,348 104,316 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Iconic dark chocolate/forest-green vertical back stripes
            f'<path d="M192,164 C180,214 176,274 182,344 L212,346 C208,274 210,214 220,158 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M292,158 C302,214 304,274 300,346 L330,344 C336,274 332,214 320,164 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M242,156 L256,222 L270,156 Z" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            cel_highlight(218, 198, 42, 18, -16, 0.28),
            cel_shadow("M404,268 C412,326 382,366 346,362 C376,342 394,308 396,268 Z", 0.20),
            # Cute dark face mask + happy closed curved eyes
            f'<path d="M162,286 Q190,266 214,288" fill="none" stroke="{eye}" stroke-width="8" stroke-linecap="round"/>',
            f'<path d="M298,288 Q322,266 350,286" fill="none" stroke="{eye}" stroke-width="8" stroke-linecap="round"/>',
            # Adorable protruding pink pig snout with oval nostrils!
            f'<ellipse cx="256" cy="306" rx="44" ry="30" fill="{c3}" stroke="{S}" stroke-width="7.5"/>',
            f'<ellipse cx="240" cy="304" rx="7" ry="11" fill="{eye}"/>',
            f'<ellipse cx="272" cy="304" rx="7" ry="11" fill="{eye}"/>',
            cel_highlight(244, 290, 14, 6, -12, 0.36),
        ]
        return s

    if dex == 221:  # Piloswine: shaggy wooly mammoth-boar with cascading fur fringe, massive ivory tusks & pink snout!
        s += [
            # Sturdy hooves peeking out under shaggy fur skirt
            f'<rect x="148" y="362" width="38" height="32" rx="10" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<rect x="210" y="370" width="38" height="30" rx="10" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<rect x="282" y="370" width="38" height="30" rx="10" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<rect x="336" y="362" width="38" height="32" rx="10" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            # Huge humped shaggy brown/gold coat with dramatic scalloped fur fringe!
            f'<path d="M104,296 C94,186 168,120 264,126 C360,132 418,200 412,306 '
            f'L392,368 L362,344 L334,376 L300,348 L266,378 L230,348 L196,376 L164,344 L134,368 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Secondary shaggy hair-curtain layers & fur line strokes
            f'<path d="M126,246 Q174,274 220,248 Q266,274 316,248 Q362,272 396,244" fill="none" stroke="{c3}" stroke-width="7" stroke-linecap="round"/>',
            f'<path d="M168,176 L154,242 M236,154 L232,232 M310,162 L322,234 M366,198 L382,254" fill="none" stroke="{c3}" stroke-width="5.5" opacity="0.6" stroke-linecap="round"/>',
            cel_highlight(234, 166, 48, 22, -16, 0.26),
            cel_shadow("M408,248 C414,310 396,356 364,362 C384,330 396,294 398,252 Z", 0.22),
            # Shaggy hair bangs hanging over eyes (signature Piloswine look!)
            f'<path d="M148,224 C172,184 268,184 294,224 L274,274 L244,250 L218,278 L192,250 L166,274 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Pink pig snout peeking under shaggy bangs
            f'<ellipse cx="218" cy="296" rx="34" ry="22" fill="{eye}" stroke="{S}" stroke-width="6.5"/>',
            f'<ellipse cx="206" cy="294" rx="5.5" ry="9" fill="{S}"/><ellipse cx="230" cy="294" rx="5.5" ry="9" fill="{S}"/>',
            # Iconic MASSIVE curved ivory mammoth tusks jutting boldly forward!
            f'<path d="M162,306 C116,304 92,268 106,226 C118,256 140,276 178,284 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M270,306 C318,304 342,268 326,226 C314,256 292,276 254,284 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 222:  # Corsola: cheerful coral-pink/aqua reef creature with 4 branching coral horns & pearl-white scalloped belly!
        s += [
            # Iconic branching coral antlers sprouting upward from crown & back
            f'<path d="M214,196 C194,154 174,114 196,98 C214,88 228,118 232,146 C236,118 250,92 266,104 C282,118 268,158 264,194 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M174,234 C138,204 114,168 136,152 C154,142 174,174 192,202 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M294,196 C320,152 344,108 364,124 C380,140 356,178 336,204 C358,186 384,186 384,206 C384,226 346,240 314,242 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Cute stubby pearl-white feet & little coral nub arms
            f'<ellipse cx="196" cy="382" rx="28" ry="18" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="316" cy="382" rx="28" ry="18" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="144" cy="294" rx="24" ry="16" transform="rotate(-24 144 294)" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            f'<ellipse cx="368" cy="294" rx="24" ry="16" transform="rotate(24 368 294)" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            # Plump rounded coral body
            f'<path d="M150,288 C150,214 198,178 256,178 C314,178 362,214 362,288 C362,354 316,386 256,386 C196,386 150,354 150,288 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Scalloped pearl-white lower belly
            f'<path d="M154,306 Q184,284 214,308 Q256,282 298,308 Q328,284 358,306 C352,360 310,386 256,386 C202,386 160,360 154,306 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            cel_highlight(224, 212, 34, 16, -16, 0.32),
            cel_shadow("M358,274 C362,340 318,382 256,384 C308,374 344,340 350,278 Z", 0.18),
            # Sweet Corsola eyes, blush & happy smile
            *cute_eyes(214, 298, 252, r=14, iris=eye, sclera="#ffffff", blush=c3),
            f'<path d="M232,278 Q256,298 280,278" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
        ]
        return s

    if dex == 223:  # Remoraid: sleek aerodynamic revolver-fish with twin dorsal/pelvic fins, dark stripes & big tail fin!
        s += [
            # Large flared two-lobed fish tail fin to the right
            f'<path d="M332,262 L426,184 C438,214 424,244 398,262 C424,280 438,310 426,340 L332,262 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M358,242 L416,214 M358,282 L416,310" fill="none" stroke="{c3}" stroke-width="5" stroke-linecap="round"/>',
            # Dorsal fin + ventral trigger-like pelvic fin
            f'<path d="M222,196 L284,132 L308,202 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M230,322 L276,388 L296,316 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Sleek aerodynamic torpedo fish body + cylindrical water-cannon snout
            f'<path d="M84,262 C88,236 126,228 158,216 C198,192 268,186 322,222 L352,250 L352,276 L322,304 C268,340 198,334 158,310 C126,298 88,290 84,262 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # White underbelly & side fin
            f'<path d="M134,296 C196,332 272,332 326,296 C276,304 194,304 134,296 Z" fill="{c2}" opacity="0.92"/>',
            # Signature dark revolver-cylinder stripes across body
            f'<path d="M236,196 Q248,262 236,326" fill="none" stroke="{c3}" stroke-width="11" stroke-linecap="round"/>',
            f'<path d="M276,204 Q288,262 276,320" fill="none" stroke="{c3}" stroke-width="11" stroke-linecap="round"/>',
            f'<path d="M204,262 L248,248 L244,284 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            cel_highlight(214, 218, 44, 14, -10, 0.34),
            cel_shadow("M346,274 C312,324 226,336 154,308 C224,324 298,316 340,272 Z", 0.20),
            # Large alert fish eye + open water-gun mouth rim
            f'<ellipse cx="90" cy="262" rx="8" ry="18" fill="#1e293b" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="176" cy="248" r="22" fill="#ffffff" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="172" cy="248" r="12" fill="{eye}"/>',
            '<circle cx="166" cy="240" r="5.5" fill="#ffffff"/>',
        ]
        return s

    if dex == 224:  # Octillery: chunky scarlet/gold artillery octopus with golden head bumps, cannon-snout & curling suction tentacles!
        s += [
            # 6 curling expressive tentacles arrayed below with golden suction cups!
            f'<path d="M168,312 C112,310 86,348 106,378 C126,402 162,382 184,344 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M344,312 C400,310 426,348 406,378 C386,402 350,382 328,344 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M196,336 C168,380 156,412 186,416 C214,418 228,386 232,348 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M316,336 C344,380 356,412 326,416 C298,418 284,386 280,348 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M236,346 C234,394 244,418 256,418 C268,418 278,394 276,346 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Golden suction cups along tentacles
            f'<circle cx="122" cy="364" r="9" fill="{c2}" stroke="{S}" stroke-width="3.5"/>',
            f'<circle cx="186" cy="396" r="9" fill="{c2}" stroke="{S}" stroke-width="3.5"/>',
            f'<circle cx="256" cy="398" r="9" fill="{c2}" stroke="{S}" stroke-width="3.5"/>',
            f'<circle cx="326" cy="396" r="9" fill="{c2}" stroke="{S}" stroke-width="3.5"/>',
            f'<circle cx="390" cy="364" r="9" fill="{c2}" stroke="{S}" stroke-width="3.5"/>',
            # Bulbous artillery octopus head dome
            f'<path d="M158,266 C150,174 196,112 256,112 C316,112 362,174 354,266 C348,326 312,356 256,356 C200,356 164,326 158,266 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_highlight(222, 162, 34, 18, -22, 0.30),
            cel_shadow("M350,236 C356,306 318,354 256,354 C306,342 338,304 344,240 Z", 0.22),
            # Iconic golden bumps crowning forehead
            f'<ellipse cx="222" cy="144" rx="18" ry="12" transform="rotate(-18 222 144)" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="290" cy="144" rx="18" ry="12" transform="rotate(18 290 144)" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="256" cy="126" rx="15" ry="11" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            # Intense brow + bright yellow octopus eyes
            *fierce_eyes(214, 298, 224, w=36, h=20, iris=eye, sclera=c2),
            # Signature protruding cylindrical artillery cannon-mouth!
            f'<path d="M226,264 C226,248 286,248 286,264 L292,306 C292,324 220,324 220,306 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="304" rx="28" ry="18" fill="#1e293b" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="256" cy="304" rx="16" ry="10" fill="#7f1d1d"/>',
        ]
        return s

    if dex == 225:  # Delibird: festive red/purple Santa-penguin with triple head crest, white beard-face & fluffy gift-sack tail!
        s += [
            # Iconic fluffy snowy-white GIFT-SACK TAIL slung over its right back!
            f'<path d="M294,256 C334,202 414,218 420,288 C426,348 378,390 322,374 C296,364 282,320 294,256 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M312,248 Q354,264 388,248" fill="none" stroke="{c1}" stroke-width="8" stroke-linecap="round"/>',
            cel_shadow("M416,282 C422,344 376,386 322,372 C368,366 402,336 408,284 Z", 0.18),
            # Golden-yellow webbed penguin feet
            f'<polygon points="184,386 226,386 238,414 170,414" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<polygon points="274,386 316,386 330,414 262,414" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Left flipper wing gesturing warmly
            f'<path d="M184,256 C132,244 104,282 126,314 C144,328 176,316 196,294 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Plump festive penguin body
            f'<ellipse cx="246" cy="308" rx="76" ry="84" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            # Snowy white oval belly
            f'<ellipse cx="244" cy="322" rx="52" ry="62" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            cel_shadow("M318,284 C324,338 294,386 246,390 C282,378 304,344 308,288 Z", 0.18),
            # Right flipper holding its gift sack!
            f'<path d="M304,258 C342,256 364,282 348,310 C332,326 306,314 294,292 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Signature triple Santa-hood crest feathers on crown
            f'<path d="M214,144 L196,94 L234,126 L246,84 L260,126 L296,96 L278,144 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Penguin head + fluffy scalloped Santa-beard white mask!
            f'<circle cx="246" cy="196" r="64" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M190,192 C192,164 226,162 246,182 C266,162 300,164 302,192 C304,238 282,268 246,268 C210,268 188,238 190,192 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            cel_highlight(228, 152, 20, 9, -20, 0.28),
            # Cheerful eyes + golden beak
            *cute_eyes(220, 272, 198, r=11, iris=eye, sclera="#ffffff"),
            f'<polygon points="232,214 260,214 246,240" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 226:  # Mantine: majestic wide-winged manta ray with curved head-fins, pale belly, back spots & whip tail!
        s += [
            # Long trailing whip tail curving below-right
            f'<path d="M276,348 C312,388 378,402 426,384" fill="none" stroke="{S}" stroke-width="18" stroke-linecap="round"/>',
            f'<path d="M276,348 C312,388 378,402 426,384" fill="none" stroke="{c1}" stroke-width="9" stroke-linecap="round"/>',
            # Iconic colossal gracefully arched Manta Ray wings spanning across the canvas!
            f'<path d="M256,166 C206,158 144,124 72,158 C108,214 148,266 196,296 C218,342 238,368 256,368 '
            f'C274,368 294,342 316,296 C364,266 404,214 440,158 C368,124 306,158 256,166 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Pale icy-cream swept underbelly & wing undersides
            f'<path d="M106,174 C156,192 204,226 256,226 C308,226 356,192 406,174 C368,236 318,286 256,350 C194,286 144,236 106,174 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Signature darker blue ring spots on upper back wings
            f'<circle cx="164" cy="176" r="14" fill="{c3}" opacity="0.82"/><circle cx="198" cy="196" r="10" fill="{c3}" opacity="0.82"/>',
            f'<circle cx="348" cy="176" r="14" fill="{c3}" opacity="0.82"/><circle cx="314" cy="196" r="10" fill="{c3}" opacity="0.82"/>',
            cel_highlight(202, 166, 36, 12, -16, 0.28),
            cel_shadow("M392,196 C356,256 306,306 256,356 C296,318 344,274 378,212 Z", 0.18),
            # Twin curved cephalic head antennae fins
            f'<path d="M214,174 C194,142 198,108 218,102 C226,124 226,150 234,170 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M298,174 C318,142 314,108 294,102 C286,124 286,150 278,170 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Cute wide-set manta eyes & broad joyful smiling mouth!
            *cute_eyes(208, 304, 224, r=12, iris=eye, sclera="#ffffff"),
            f'<path d="M218,256 Q256,282 294,256" fill="none" stroke="{S}" stroke-width="6.5" stroke-linecap="round"/>',
            # Subtle belly gill lines
            f'<path d="M226,294 L244,294 M268,294 L286,294 M232,312 L246,312 M266,312 L280,312" stroke="{c3}" stroke-width="4.5" stroke-linecap="round" opacity="0.6"/>',
        ]
        return s

    if dex == 227:  # Skarmory: razor-sharp silver/gold armored steel bird with crimson/emerald serrated blade wings & crescent tail!
        s += [
            # Long steel tail ending in iconic crescent blade!
            f'<path d="M256,336 L256,406" stroke="{S}" stroke-width="18" stroke-linecap="round"/>',
            f'<path d="M256,336 L256,406" stroke="{c3}" stroke-width="9" stroke-linecap="round"/>',
            f'<path d="M214,394 Q256,434 298,394 Q256,412 214,394 Z" fill="{c1}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Splayed razor-blade steel wings with crimson/emerald inner serrated feathers!
            f'<polygon points="222,248 64,132 108,224 78,248 134,274 106,304 204,296" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="204,256 106,174 134,228 106,248 152,268 132,292 204,284" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<polygon points="290,248 448,132 404,224 434,248 378,274 406,304 308,296" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="308,256 406,174 378,228 406,248 360,268 380,292 308,284" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            # Sharp armored talons
            f'<path d="M222,334 L196,396 L180,410 M196,396 L214,412" fill="none" stroke="{S}" stroke-width="10" stroke-linecap="round"/>',
            f'<path d="M290,334 L316,396 L332,410 M316,396 L298,412" fill="none" stroke="{S}" stroke-width="10" stroke-linecap="round"/>',
            # Sleek armored metallic avian chest & dark slate neck
            f'<path d="M214,248 C216,214 296,214 298,248 C302,310 282,350 256,350 C230,350 210,310 214,248 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M236,222 L242,158 L270,158 L276,222 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            cel_highlight(240, 266, 16, 30, -10, 0.36),
            cel_shadow("M294,254 C298,308 280,348 256,348 C276,334 288,302 288,256 Z", 0.22),
            # Sleek iron bird head with sharp swept crest & serrated hooked steel beak!
            f'<polygon points="244,126 218,74 268,116 296,86 280,136" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="148" rx="38" ry="30" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="242,154 270,154 256,204" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            *fierce_eyes(236, 276, 144, w=26, h=14, iris="#dc2626", sclera=eye),
        ]
        return s

    if dex == 228:  # Houndour: fierce charcoal/blue hellhound pup with bone skull-cap, rib-bands, orange muzzle & crimson eyes!
        s += [
            # Pointed stubby hound tail
            f'<path d="M336,304 C368,284 384,262 396,246 L378,298 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Agile quadruped legs with white bone anklets
            f'<path d="M186,320 L176,402 L206,404 L216,328 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M230,324 L230,402 L256,404 L256,328 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M294,320 L294,402 L322,404 L320,326 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M332,316 L348,402 L374,404 L356,320 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<rect x="174" y="366" width="32" height="14" rx="5" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<rect x="228" y="366" width="28" height="14" rx="5" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<rect x="294" y="366" width="28" height="14" rx="5" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            # Compact muscular body + fiery orange belly + bone rib bands!
            f'<path d="M174,284 C178,244 236,238 294,244 C344,250 364,278 358,314 C350,342 298,346 244,344 C194,342 170,322 174,284 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M206,334 Q264,352 322,332 Q264,316 206,334 Z" fill="{c2}"/>',
            f'<path d="M254,244 Q268,284 256,314 M294,248 Q308,284 296,314" fill="none" stroke="{c3}" stroke-width="11" stroke-linecap="round"/>',
            # Pointed upright hound ears
            f'<polygon points="168,166 146,104 202,144" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="246,162 272,104 220,144" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Fierce puppy head + iconic BONE SKULL-CAP helmet!
            f'<ellipse cx="204" cy="204" rx="62" ry="52" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M156,178 C166,142 242,142 252,178 C236,192 220,180 204,196 C188,180 172,192 156,178 Z" '
            f'fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Orange muzzle + sharp puppy fangs + fierce crimson eyes
            f'<ellipse cx="174" cy="224" rx="34" ry="22" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="152" cy="214" rx="9" ry="7" fill="{S}"/>',
            f'<path d="M150,232 Q178,244 202,230" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
            '<polygon points="160,234 166,246 172,234" fill="#f8fafc"/>',
            *fierce_eyes(184, 232, 198, w=28, h=16, iris=eye, sclera="#ffffff"),
        ]
        return s

    if dex == 229:  # Houndoom: regal sinister hellhound with HUGE sweeping curved ribbed horns, skull-pendant, rib-bands & arrow tail!
        s += [
            # Long devil-arrow tail whipping behind right
            f'<path d="M342,292 C398,274 422,226 408,186" fill="none" stroke="{S}" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M342,292 C398,274 422,226 408,186" fill="none" stroke="{c1}" stroke-width="7" stroke-linecap="round"/>',
            f'<polygon points="408,186 388,166 424,158 426,196" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Tall sleek muscular legs + bone anklets
            f'<path d="M180,308 L164,408 L194,408 L210,318 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M226,316 L224,408 L250,408 L252,320 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M294,312 L292,408 L320,408 L320,318 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M334,306 L354,408 L382,408 L358,312 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<rect x="164" y="366" width="32" height="14" rx="5" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<rect x="292" y="366" width="28" height="14" rx="5" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            # Lean powerful hellhound torso + orange belly + triple bone rib-bands
            f'<path d="M168,266 C174,226 238,224 304,234 C350,242 368,272 360,308 C350,336 296,338 238,334 C184,330 164,304 168,266 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M196,322 Q262,344 328,322 Q262,306 196,322 Z" fill="{c2}"/>',
            f'<path d="M244,230 Q260,276 248,308 M280,234 Q296,276 284,308 M314,240 Q328,276 318,306" fill="none" stroke="{c3}" stroke-width="10" stroke-linecap="round"/>',
            # White bone collar + chest skull pendant
            f'<circle cx="196" cy="256" r="18" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            # Iconic MASSIVE sweeping backward-curved ribbed devil horns!
            f'<path d="M192,152 C178,94 238,76 296,104 C252,110 226,128 214,158 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M222,156 C228,104 294,94 352,134 C304,132 266,144 242,168 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Sleek predator head + fiery orange snout + snarling fangs + fierce crimson eyes
            f'<path d="M148,188 C154,144 218,136 248,174 C256,204 234,236 198,236 C162,236 144,218 148,188 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M126,206 C128,186 168,184 186,204 C186,228 156,236 132,226 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<ellipse cx="136" cy="200" rx="8" ry="6" fill="{S}"/>',
            '<polygon points="146,224 152,238 158,224" fill="#f8fafc"/><polygon points="168,224 174,236 180,224" fill="#f8fafc"/>',
            *fierce_eyes(176, 222, 180, w=30, h=16, iris=eye, sclera="#fef08a"),
        ]
        return s

    if dex == 230:  # Kingdra: majestic blue/violet sea dragon with twin angular head-crests, spiny wing-fins & coiled seahorse tail!
        s += [
            # Fanned spiny dragon back-fins behind shoulders
            f'<polygon points="274,226 392,162 356,222 396,246 334,274 282,272" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M294,234 L368,194 M296,252 L364,244" fill="none" stroke="{c2}" stroke-width="4.5" opacity="0.7"/>',
            # Graceful S-curving seahorse body coiling into a tight spiral tail!
            f'<path d="M214,194 C192,248 190,320 246,356 C296,388 364,376 376,332 C386,294 344,276 318,302 C304,316 322,336 336,326 '
            f'C314,352 264,344 260,296 C258,256 286,224 276,188 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Ribbed cream seahorse dragon belly plates
            f'<path d="M198,256 C192,306 218,348 264,360 L276,334 C242,324 226,294 232,256 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M202,276 L230,278 M206,298 L236,298 M218,320 L248,316 M236,340 L264,332" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
            cel_highlight(244, 232, 16, 28, -14, 0.30),
            # Twin sweeping angular royal coral head-crests!
            f'<polygon points="256,146 312,78 326,118 286,154" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="274,166 346,118 342,158 292,184" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Sleek seahorse dragon head + long protruding cylindrical dragon snout!
            f'<path d="M188,162 C192,118 256,112 284,148 C294,180 272,212 232,212 C198,212 184,192 188,162 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M196,174 L106,184 L108,212 L202,208 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="107" cy="198" rx="8" ry="15" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            # Sharp crimson dragon eye + cheek fin
            f'<polygon points="246,192 276,204 252,216" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            *fierce_eyes(214, 254, 164, w=28, h=16, iris=eye, sclera="#fef08a"),
        ]
        return s

    if dex == 231:  # Phanpy: adorable chubby sky-blue baby elephant with red-rimmed floppy ears & playful curled trunk!
        s += [
            # Cute little tail behind right
            f'<path d="M358,286 Q390,278 394,300" fill="none" stroke="{S}" stroke-width="12" stroke-linecap="round"/>',
            f'<path d="M358,286 Q390,278 394,300" fill="none" stroke="{c1}" stroke-width="6" stroke-linecap="round"/>',
            # Chubby stubby baby elephant legs + cute toe pads
            f'<rect x="166" y="330" width="44" height="68" rx="18" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="224" y="336" width="44" height="66" rx="18" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="284" y="336" width="44" height="66" rx="18" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="322" y="328" width="42" height="64" rx="18" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            # Plump baby elephant body
            f'<ellipse cx="268" cy="296" rx="98" ry="74" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            cel_highlight(246, 246, 44, 18, -12, 0.32),
            cel_shadow("M362,278 C366,334 322,368 268,368 C314,358 348,328 354,280 Z", 0.18),
            # Large floppy elephant ears with iconic bright red scalloped rims!
            f'<path d="M188,214 C122,174 88,236 122,286 C148,312 184,296 198,264 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M114,232 C104,258 118,284 144,292" fill="none" stroke="{c2}" stroke-width="12" stroke-linecap="round"/>',
            f'<path d="M276,204 C332,166 376,216 352,272 C332,302 292,294 274,264 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M356,224 C362,254 344,282 318,288" fill="none" stroke="{c2}" stroke-width="12" stroke-linecap="round"/>',
            # Round baby elephant head
            f'<circle cx="222" cy="236" r="64" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            # Playful curled-up baby elephant trunk with iconic red stripe!
            f'<path d="M180,248 C132,256 98,234 102,196 C106,174 134,174 136,196 C138,210 156,214 184,210 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M118,200 C118,224 142,232 174,226" fill="none" stroke="{c2}" stroke-width="10" stroke-linecap="round"/>',
            # Cute sparkling eyes + joyful smile
            *cute_eyes(196, 250, 224, r=12, iris=eye, sclera="#ffffff"),
            f'<path d="M196,262 Q216,274 234,262" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 232:  # Donphan: armored tire-tread elephant with notched dark tread spine, thick ivory tusks & heavy slate legs!
        s += [
            # Sturdy armored pillar legs
            f'<path d="M156,318 L148,402 L200,402 L206,326 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M220,324 L220,402 L266,402 L266,326 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M294,324 L294,402 L340,402 L340,326 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M342,316 L354,400 L392,400 L378,318 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Thick rounded armored elephant body
            f'<ellipse cx="268" cy="276" rx="116" ry="90" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            cel_shadow("M376,246 C384,316 336,364 268,364 C324,352 362,314 370,250 Z", 0.22),
            # Iconic heavy dark TIRE-TREAD armor band arching over entire back & down its curled trunk!
            f'<path d="M382,292 C394,202 332,126 244,128 C166,130 112,188 106,278 C102,324 128,358 158,354 '
            f'C172,350 170,326 156,316 C142,306 144,264 160,236 C192,188 264,174 316,204 C346,222 356,262 354,296 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Notched tire-tread grooves along spine & trunk
            f'<path d="M242,130 L246,162 M296,142 L286,174 M344,178 L322,202 M186,144 L198,174 M136,192 L162,210 M110,256 L142,262" '
            f'fill="none" stroke="{c1}" stroke-width="7" stroke-linecap="round"/>',
            # Floppy armored ears
            f'<path d="M238,208 C274,186 306,214 294,258 C278,282 246,274 234,244 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Massive bold ivory tusks jutting forward from sides of trunk!
            f'<path d="M164,294 C112,308 76,282 78,242 C96,266 132,272 174,268 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M214,296 C178,332 138,340 124,314 C150,316 184,302 214,274 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Fierce armored eye
            f'<polygon points="184,228 220,236 208,254 182,248" fill="#ffffff" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<circle cx="198" cy="242" r="7" fill="{eye}"/><circle cx="195" cy="239" r="2.5" fill="#ffffff"/>',
        ]
        return s

    if dex == 233:  # Porygon2: smooth glossy virtual drinking-bird duck with blue/purple chest, curved neck, flat bill & tail!
        s += [
            # Raised smooth blue/purple virtual tail
            f'<path d="M316,286 C356,264 396,214 402,166 C374,184 342,216 306,256 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Smooth rounded blue/purple hover-feet
            f'<ellipse cx="194" cy="356" rx="46" ry="22" transform="rotate(-14 194 356)" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="308" cy="356" rx="46" ry="22" transform="rotate(14 308 356)" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            # Glossy smooth coral/blue teardrop body
            f'<path d="M158,284 C162,226 218,210 282,222 C338,234 362,276 346,322 C328,364 252,374 196,354 C166,342 154,316 158,284 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Signature rounded blue/purple chest band
            f'<path d="M162,286 C176,248 224,242 256,268 C264,306 236,348 192,344 C168,334 156,312 162,286 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            cel_highlight(282, 256, 32, 16, -18, 0.36),
            cel_shadow("M344,284 C346,336 292,366 226,362 C282,354 326,328 336,284 Z", 0.18),
            # Smooth curved arching duck neck + spherical head
            f'<path d="M186,262 C180,214 192,168 220,152 L262,168 C242,194 242,228 248,260 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Glossy rose/cyan shoulder sheen panel
            f'<ellipse cx="294" cy="274" rx="28" ry="18" transform="rotate(-14 294 274)" fill="{c3}" opacity="0.62"/>',
            # Rounded blue/purple head crest fin
            f'<path d="M254,122 C284,96 318,108 312,138 C306,154 278,156 258,148 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<circle cx="228" cy="158" r="52" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_highlight(234, 128, 22, 11, -18, 0.36),
            # Iconic smooth flat blue/purple virtual duck bill
            f'<path d="M186,162 L110,174 C102,188 112,204 134,202 L194,196 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Crisp glowing wide digital eyes with golden iris ring!
            f'<ellipse cx="198" cy="154" rx="16" ry="20" fill="#ffffff" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="196" cy="154" rx="11" ry="14" fill="{eye}"/>',
            f'<circle cx="194" cy="154" r="6.5" fill="{S}"/><circle cx="190" cy="148" r="3.8" fill="#ffffff"/>',
            f'<ellipse cx="244" cy="154" rx="13" ry="18" fill="#ffffff" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="242" cy="154" rx="9" ry="12" fill="{eye}"/>',
            f'<circle cx="240" cy="154" r="5.5" fill="{S}"/><circle cx="237" cy="149" r="3.2" fill="#ffffff"/>',
        ]
        return s

    if dex == 234:  # Stantler: graceful Johto reindeer with iconic hypnotic eye-shaped antlers, cream chin/tail & slender legs!
        s += [
            # Fluffy cream tail puff
            f'<circle cx="364" cy="272" r="24" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            # Slender graceful deer legs + dark hooves
            f'<path d="M188,312 L174,408 L198,408 L212,316 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M226,316 L228,408 L250,408 L250,318 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M298,312 L294,408 L318,408 L322,316 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M332,306 L346,408 L368,408 L354,310 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<rect x="172" y="390" width="26" height="18" rx="4" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<rect x="292" y="390" width="26" height="18" rx="4" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            # Graceful fawn torso + cream underbelly + rump spots
            f'<path d="M174,274 C178,236 244,232 308,238 C354,244 372,272 362,304 C350,332 292,336 234,332 C186,328 170,304 174,274 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M204,324 Q264,344 324,320 Q264,306 204,324 Z" fill="{c2}"/>',
            f'<circle cx="328" cy="264" r="10" fill="{c2}" opacity="0.88"/><circle cx="342" cy="284" r="7" fill="{c2}" opacity="0.88"/>',
            # Slender neck + fluffy cream chin tuft
            f'<path d="M180,264 L188,184 L224,188 L226,262 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M178,218 Q192,262 214,232 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            # Iconic HYPNOTIC EYE-SHAPED ANTLERS curving grandly upward with dark orbs!
            f'<path d="M190,152 C154,116 146,72 178,66 C198,64 214,96 206,136" fill="none" stroke="{S}" stroke-width="18" stroke-linecap="round"/>',
            f'<path d="M190,152 C154,116 146,72 178,66 C198,64 214,96 206,136" fill="none" stroke="{c3}" stroke-width="9" stroke-linecap="round"/>',
            f'<circle cx="176" cy="96" r="14" fill="{c3}" stroke="{S}" stroke-width="5"/><circle cx="176" cy="96" r="6" fill="{c2}"/>',
            f'<path d="M224,152 C260,116 268,72 236,66 C216,64 200,96 208,136" fill="none" stroke="{S}" stroke-width="18" stroke-linecap="round"/>',
            f'<path d="M224,152 C260,116 268,72 236,66 C216,64 200,96 208,136" fill="none" stroke="{c3}" stroke-width="9" stroke-linecap="round"/>',
            f'<circle cx="238" cy="96" r="14" fill="{c3}" stroke="{S}" stroke-width="5"/><circle cx="238" cy="96" r="6" fill="{c2}"/>',
            # Deer ears + head + iconic large oval dark reindeer nose!
            f'<ellipse cx="242" cy="166" rx="22" ry="10" transform="rotate(-18 242 166)" fill="{c1}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="198" cy="184" rx="44" ry="34" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="152" cy="192" rx="18" ry="14" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            *cute_eyes(184, 218, 178, r=9.5, iris=eye, sclera="#ffffff"),
        ]
        return s

    if dex == 235:  # Smeargle: cream artist beagle wearing beret cap, sepia collar & long paintbrush tail dripping green/red paint!
        s += [
            # Iconic curving PAINTBRUSH TAIL sweeping up to the right with dripping green/red paint!
            f'<path d="M294,344 C368,348 408,292 396,226 C392,204 378,192 368,186" fill="none" stroke="{S}" stroke-width="20" stroke-linecap="round"/>',
            f'<path d="M294,344 C368,348 408,292 396,226 C392,204 378,192 368,186" fill="none" stroke="{c1}" stroke-width="11" stroke-linecap="round"/>',
            f'<path d="M366,192 C352,158 378,128 402,146 C418,162 406,198 380,204 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<circle cx="408" cy="196" r="7" fill="{c3}" stroke="{S}" stroke-width="3.5"/>',
            # Standing beagle hind legs + brown ankle rings
            f'<path d="M204,342 L192,404 L228,406 L236,348 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M276,342 L288,404 L252,406 L244,348 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<rect x="194" y="368" width="32" height="14" rx="5" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<rect x="254" y="368" width="32" height="14" rx="5" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            # Beagle body + brown painter's cross-strap collar
            f'<ellipse cx="242" cy="306" rx="64" ry="68" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M188,266 Q242,298 296,266 L290,290 Q242,320 194,290 Z" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            cel_shadow("M302,282 C306,334 280,372 242,374 C274,362 292,332 294,284 Z", 0.18),
            # Expressive artist arms
            f'<path d="M186,274 C144,282 132,318 154,334 L188,308 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M298,274 C334,264 352,240 342,224 L302,256 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Long floppy sepia beagle ears
            f'<path d="M182,184 C146,198 136,248 164,262 C182,266 196,238 196,204 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M302,184 C338,198 348,248 320,262 C302,266 288,238 288,204 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Cheerful hound head + iconic artist beret cap!
            f'<ellipse cx="242" cy="202" rx="60" ry="52" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M174,174 C178,120 264,108 308,154 C284,176 202,178 174,174 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M242,126 L250,104" stroke="{S}" stroke-width="8" stroke-linecap="round"/>',
            # Hound snout + dot nose + happy eyes
            f'<ellipse cx="242" cy="224" rx="28" ry="18" fill="{c1}" stroke="{S}" stroke-width="5.5"/>',
            f'<ellipse cx="242" cy="216" rx="9" ry="6" fill="{eye}"/>',
            f'<path d="M226,232 Q242,242 258,232" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
            *cute_eyes(216, 268, 196, r=10.5, iris=eye, sclera="#ffffff"),
        ]
        return s

    if dex == 236:  # Tyrogue: spirited little martial artist with triple head-crest, fighting fists & brown/blue shorts!
        s += [
            # Dynamic martial arts stance legs + brown/blue fighter boots
            f'<path d="M224,324 L188,398 L224,404 L248,338 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M288,324 L324,398 L288,404 L264,338 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="200" cy="402" rx="26" ry="14" fill="{c2}" stroke="{S}" stroke-width="6.5"/>',
            f'<ellipse cx="312" cy="402" rx="26" ry="14" fill="{c2}" stroke="{S}" stroke-width="6.5"/>',
            # Fighter torso + brown/blue belted martial-arts shorts
            f'<path d="M214,244 L298,244 L308,334 L204,334 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M206,294 L306,294 L314,344 L262,344 L256,326 L250,344 L198,344 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<rect x="204" y="286" width="104" height="14" rx="5" fill="#f8fafc" stroke="{S}" stroke-width="4.5"/>',
            # Raised boxing/karate arms + clenched fists!
            f'<path d="M216,256 L154,246 L142,208" fill="none" stroke="{S}" stroke-width="26" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M216,256 L154,246 L142,208" fill="none" stroke="{c1}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<circle cx="142" cy="202" r="22" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<path d="M296,256 L358,246 L370,208" fill="none" stroke="{S}" stroke-width="26" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M296,256 L358,246 L370,208" fill="none" stroke="{c1}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<circle cx="370" cy="202" r="22" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            # Iconic spiky triple-crest mohawk head!
            f'<polygon points="214,154 202,102 238,136 256,88 274,136 310,102 298,154" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="190" rx="58" ry="54" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_highlight(236, 156, 20, 10, -20, 0.28),
            # Fierce determined fighter eyes + confident grin
            *fierce_eyes(228, 284, 192, w=30, h=18, iris=eye, sclera="#ffffff"),
            f'<path d="M236,222 Q256,232 276,220" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 237:  # Hitmontop: iconic inverted spinning-top capoeira fighter balancing on head-spike with kicked-up blue/purple V-legs!
        s += [
            # Dynamic spinning-top motion rings under head-spike!
            f'<ellipse cx="256" cy="396" rx="88" ry="16" fill="none" stroke="{c1}" stroke-width="6" stroke-dasharray="18 10" opacity="0.82"/>',
            f'<ellipse cx="256" cy="408" rx="54" ry="10" fill="none" stroke="{c3}" stroke-width="5" opacity="0.72"/>',
            # Coiled third-appendage ball tail curving behind right
            f'<path d="M286,234 C346,224 388,256 382,298" fill="none" stroke="{S}" stroke-width="18" stroke-linecap="round"/>',
            f'<path d="M286,234 C346,224 388,256 382,298" fill="none" stroke="{c1}" stroke-width="9" stroke-linecap="round"/>',
            f'<circle cx="384" cy="304" r="18" fill="{c3}" stroke="{S}" stroke-width="6.5"/>',
            # Kicked-up flaring capoeira V-legs in the air!
            f'<path d="M226,216 L142,116 L176,94 L256,188 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M286,216 L370,116 L336,94 L256,188 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # White ankle wraps + sharp fighter feet
            f'<rect x="148" y="114" width="38" height="16" rx="6" transform="rotate(-38 167 122)" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<rect x="326" y="114" width="38" height="16" rx="6" transform="rotate(38 345 122)" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            # Inverted central spinning torso + white waist band
            f'<ellipse cx="256" cy="236" rx="56" ry="52" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<rect x="204" y="252" width="104" height="20" rx="8" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            # Balancing tan arms extended out to sides
            f'<path d="M206,274 L126,294 L116,274 L198,252 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M306,274 L386,294 L396,274 L314,252 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Inverted spinning-top head + iconic pointed balancing spike!
            f'<path d="M204,284 C204,334 228,364 256,372 C284,364 308,334 308,284 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="242,364 270,364 256,408" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            cel_highlight(232, 314, 18, 10, -14, 0.28),
            # Sharp inverted fighter eyes!
            *fierce_eyes(232, 280, 318, w=28, h=15, iris=eye, sclera="#ffffff"),
            f'<path d="M240,298 Q256,290 272,298" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 238:  # Smoochum: adorable pink baby diva with huge wavy golden-blonde hair, big sparkling eyes & plump puckered lips!
        s += [
            # Billowing huge wavy golden-blonde hair silhouette behind head
            f'<path d="M256,92 C336,92 384,158 378,248 C374,296 346,326 312,314 C294,306 286,282 256,282 '
            f'C226,282 218,306 200,314 C166,326 138,296 134,248 C128,158 176,92 256,92 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_highlight(218, 134, 42, 18, -22, 0.34),
            cel_shadow("M374,198 C382,262 356,318 312,312 C344,296 364,254 366,202 Z", 0.18),
            # Cute little pink feet
            f'<ellipse cx="222" cy="396" rx="22" ry="14" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="290" cy="396" rx="22" ry="14" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            # Flared pink baby dress-body + delicate little arms
            f'<path d="M214,294 L298,294 L320,382 Q288,396 256,386 Q224,396 192,382 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M216,304 C182,312 166,336 180,350 L214,328 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M296,304 C330,312 346,336 332,350 L298,328 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Round pink baby face framed by golden wavy bangs
            f'<ellipse cx="256" cy="236" rx="64" ry="56" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M188,216 C206,174 244,166 256,192 C268,166 306,174 324,216 C298,198 274,198 256,214 C238,198 214,198 188,216 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Huge sparkling diva eyes
            *cute_eyes(222, 290, 232, r=16, iris="#38bdf8", sclera="#ffffff"),
            # Iconic plump puckered pale-yellow Smoochum lips!
            f'<ellipse cx="256" cy="272" rx="26" ry="16" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<path d="M236,272 Q256,278 276,272" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 239:  # Elekid: energetic yellow electric-plug imp with twin black plug prongs, spark arc & zigzag belly stripe!
        s += [
            # Iconic electric spark crackling between its twin plug prongs!
            f'<path d="M214,96 L246,112 L238,94 L274,108 L266,92 L298,96" fill="none" stroke="{c3}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>',
            # Twin thick black electric-plug prong horns sprouting straight up!
            f'<rect x="196" y="76" width="24" height="74" rx="10" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<rect x="292" y="76" width="24" height="74" rx="10" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            # Stubby striped feet
            f'<ellipse cx="206" cy="388" rx="30" ry="18" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="306" cy="388" rx="30" ry="18" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            # Chubby energetic striped arms raised happily
            f'<path d="M168,266 C118,248 102,210 124,192 C142,182 162,212 184,236 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M132,214 L158,242" stroke="{c2}" stroke-width="11" stroke-linecap="round"/>',
            f'<path d="M344,266 C394,248 410,210 388,192 C370,182 350,212 328,236 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M380,214 L354,242" stroke="{c2}" stroke-width="11" stroke-linecap="round"/>',
            # Plump egg-shaped yellow imp body
            f'<path d="M164,262 C164,174 202,138 256,138 C310,138 348,174 348,262 C348,346 312,386 256,386 C200,386 164,346 164,262 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_highlight(224, 174, 30, 16, -20, 0.32),
            cel_shadow("M344,244 C350,322 314,382 256,384 C304,372 334,328 338,248 Z", 0.18),
            # Iconic bold black lightning-bolt stripe across chest!
            f'<polygon points="172,276 232,276 218,308 266,294 248,342 296,316 340,316 336,342 288,342 232,366 244,324 196,334 212,298 174,298" '
            f'fill="{c2}" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            # Determined fierce cute eyes + mischievous wide grin!
            *fierce_eyes(218, 294, 212, w=32, h=18, iris=eye, sclera="#ffffff"),
            f'<path d="M222,248 Q256,266 290,248" fill="none" stroke="{S}" stroke-width="6.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 240:  # Magby: fiery little ember duckling with bumpy crown crests, yellow duck-beak, sunny belly & flame tail!
        s += [
            # Curling fiery tail behind right
            f'<path d="M312,336 C362,334 398,300 388,268 C374,284 358,284 348,272 C346,298 332,314 306,316 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Stubby red feet with twin claws
            f'<ellipse cx="204" cy="390" rx="28" ry="18" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="308" cy="390" rx="28" ry="18" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            # Cute little arms waving outward
            f'<path d="M188,284 C146,278 130,308 152,326 L192,312 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M324,284 C366,278 382,308 360,326 L320,312 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Plump fiery torso + sunny yellow flame-scalloped belly
            f'<ellipse cx="256" cy="316" rx="70" ry="70" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M204,316 Q226,286 244,312 Q256,280 268,312 Q286,286 308,316 C306,364 282,384 256,384 C230,384 206,364 204,316 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            cel_shadow("M322,288 C328,340 298,382 256,384 C292,374 312,342 316,292 Z", 0.20),
            # Iconic bumpy triple-bump Magmar/Magby head crests!
            f'<circle cx="218" cy="134" r="24" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="116" r="26" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="294" cy="134" r="24" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            # Rounded ember head
            f'<ellipse cx="256" cy="196" rx="68" ry="58" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            cel_highlight(232, 162, 24, 10, -18, 0.30),
            # Cute big eyes + warm orange cheek blushes + protruding yellow duck-beak!
            *cute_eyes(220, 292, 192, r=13, iris=eye, sclera="#ffffff", blush=c3),
            f'<path d="M222,222 Q256,204 290,222 Q296,248 256,252 Q216,248 222,222 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M228,234 Q256,244 284,234" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 241:  # Miltank: plump pink/sky-blue dairy cow with black hood, curved horns, wide cream muzzle, udder & orb tail!
        s += [
            # Curved tail with dark orb tip behind right
            f'<path d="M332,334 C378,334 406,298 398,266" fill="none" stroke="{S}" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M332,334 C378,334 406,298 398,266" fill="none" stroke="{c1}" stroke-width="7" stroke-linecap="round"/>',
            f'<circle cx="398" cy="256" r="14" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            # Sturdy legs + black cow hooves
            f'<path d="M188,342 L176,404 L218,404 L224,350 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M324,342 L336,404 L294,404 L288,350 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<rect x="174" y="384" width="44" height="20" rx="6" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<rect x="294" y="384" width="44" height="20" rx="6" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            # Plump cheerful cow body + big creamy-yellow belly patch + pink/blue udder!
            f'<ellipse cx="256" cy="304" rx="88" ry="82" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="316" rx="62" ry="62" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            # Iconic Miltank udder details
            f'<ellipse cx="236" cy="340" rx="10" ry="12" fill="{c1}" stroke="{S}" stroke-width="4"/>',
            f'<ellipse cx="276" cy="340" rx="10" ry="12" fill="{c1}" stroke="{S}" stroke-width="4"/>',
            f'<ellipse cx="244" cy="360" rx="9" ry="11" fill="{c1}" stroke="{S}" stroke-width="4"/>',
            f'<ellipse cx="268" cy="360" rx="9" ry="11" fill="{c1}" stroke="{S}" stroke-width="4"/>',
            cel_shadow("M340,278 C346,338 308,382 256,384 C300,374 330,336 334,282 Z", 0.18),
            # Happy arms with black hooves
            f'<path d="M178,266 C134,274 116,304 134,326 L176,304 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="132" cy="314" r="14" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M334,266 C378,274 396,304 378,326 L336,304 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="380" cy="314" r="14" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            # Floppy black cow ears + twin cute curved cream horns
            f'<path d="M188,154 C142,158 134,198 164,206 L192,184 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M324,154 C370,158 378,198 348,206 L320,184 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M214,126 C204,96 220,86 232,114 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M298,126 C308,96 292,86 280,114 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Iconic black hooded cow head + wide cheerful cream muzzle!
            f'<ellipse cx="256" cy="176" rx="68" ry="56" fill="{c3}" stroke="{S}" stroke-width="8.5"/>',
            f'<ellipse cx="256" cy="204" rx="58" ry="36" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            cel_highlight(236, 138, 22, 9, -16, 0.24),
            # Cheerful blue cow eyes + nostrils + big warm smile
            *cute_eyes(226, 286, 166, r=11, iris=eye, sclera="#ffffff"),
            f'<ellipse cx="238" cy="198" rx="6" ry="9" fill="{S}"/><ellipse cx="274" cy="198" rx="6" ry="9" fill="{S}"/>',
            f'<path d="M226,218 Q256,236 286,218" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 242:  # Blissey: radiant angelic pink egg-fairy with curled hair, snowy feathered angel-wings, ruffled apron & egg pouch!
        s += [
            # Iconic snowy-white feathered ANGEL WINGS flaring from shoulders!
            f'<path d="M188,214 C122,164 80,206 104,258 C88,274 106,304 146,294 C156,314 184,306 198,284 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M324,214 C390,164 432,206 408,258 C424,274 406,304 366,294 C356,314 328,306 314,284 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Cute little pink feet peeking under ruffled skirt
            f'<ellipse cx="206" cy="396" rx="28" ry="16" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            f'<ellipse cx="306" cy="396" rx="28" ry="16" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            # Curled pastel-pink nurse hair-curls flanking crown!
            f'<path d="M188,154 C144,118 118,164 152,192 C164,196 176,186 184,174 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M324,154 C368,118 394,164 360,192 C348,196 336,186 328,174 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="154" cy="168" r="10" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="358" cy="168" r="10" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            # Plump egg-shaped angelic Blissey body
            f'<path d="M142,274 C142,162 192,108 256,108 C320,108 370,162 370,274 C370,356 322,394 256,394 C190,394 142,356 142,274 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Fluffy scalloped snowy-white nurse apron & collar!
            f'<path d="M146,294 Q176,266 206,296 Q256,266 306,296 Q336,266 366,294 C364,358 318,394 256,394 C194,394 148,358 146,294 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M192,226 Q224,252 256,232 Q288,252 320,226" fill="none" stroke="{c2}" stroke-width="14" stroke-linecap="round"/>',
            # Cozy front pouch cradling a smooth golden-cream Blissey egg!
            f'<ellipse cx="256" cy="316" rx="34" ry="44" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<path d="M208,322 Q256,348 304,322 C300,368 278,382 256,382 C234,382 212,368 208,322 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            cel_highlight(224, 146, 30, 14, -20, 0.30),
            cel_shadow("M366,264 C372,338 324,390 256,392 C308,380 350,336 358,268 Z", 0.16),
            # Happy warm nurse eyes + sweet smile + rosy cheeks
            *cute_eyes(218, 294, 184, r=12, iris=eye, sclera="#ffffff", blush="#fb7185"),
            f'<path d="M236,208 Q256,226 276,208" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 243:  # Raikou: legendary thunder sabertooth tiger with jagged purple/yellow thundercloud cape, X-crest & saber fangs!
        s += [
            # Jagged electric lightning-bolt tail snapping behind right!
            f'<path d="M352,296 L404,264 L384,234 L442,196" fill="none" stroke="{S}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M352,296 L404,264 L384,234 L442,196" fill="none" stroke="#38bdf8" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<polygon points="442,196 424,174 456,184 446,214" fill="#38bdf8" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            # Towering billowing PURPLE/YELLOW THUNDERCLOUD CAPE across its back!
            f'<path d="M188,208 C176,144 234,116 284,136 C322,102 388,128 386,184 C422,194 426,252 384,274 L214,270 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_highlight(296, 152, 34, 14, -14, 0.28),
            # Powerful muscular tiger legs with black lightning stripes!
            f'<path d="M170,312 L154,408 L192,408 L206,320 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M222,316 L220,408 L254,408 L256,322 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M294,312 L292,408 L326,408 L324,318 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M336,306 L354,408 L386,408 L364,312 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Muscular golden/orange sabertooth torso + bold black jagged thunder-stripes!
            f'<path d="M158,274 C164,228 242,222 316,232 C362,240 378,274 368,312 C356,342 294,344 234,340 C178,336 154,310 158,274 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="244,230 264,232 252,272 270,276 244,322 250,282 234,278" fill="{c3}"/>',
            f'<polygon points="298,234 318,238 306,276 324,280 298,320 304,284 288,280" fill="{c3}"/>',
            f'<path d="M164,364 L196,356 M294,364 L326,356" stroke="{c3}" stroke-width="8" stroke-linecap="round"/>',
            # Fluffy white chin mane + fierce sabertooth tiger head!
            f'<polygon points="122,226 144,264 178,248 206,276 232,248 256,262 248,214 146,204" fill="#f8fafc" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<ellipse cx="188" cy="196" rx="58" ry="48" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            # Iconic metallic X-shaped star face-crest helmet!
            f'<polygon points="188,176 146,120 176,144 188,108 200,144 230,120 202,176 242,196 196,196 188,216 180,196 134,196" '
            f'fill="#334155" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Twin long gleaming white SABER-TOOTH FANGS + fierce crimson eyes!
            '<polygon points="154,224 146,268 172,228" fill="#f8fafc" stroke="#0f172a" stroke-width="5" stroke-linejoin="round"/>',
            '<polygon points="222,224 230,268 204,228" fill="#f8fafc" stroke="#0f172a" stroke-width="5" stroke-linejoin="round"/>',
            *fierce_eyes(164, 212, 186, w=28, h=16, iris=eye, sclera="#fef08a"),
        ]
        return s

    if dex == 244:  # Entei: legendary volcano lion with massive silver smoke-cloud mane, golden tricorn crown & crimson face-plates!
        s += [
            # Massive billowing SILVER SMOKE-CLOUD MANE & back crest!
            f'<path d="M174,218 C154,146 218,104 282,126 C334,94 402,132 396,196 C434,214 426,276 378,290 L196,282 Z" '
            f'fill="{c3}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_highlight(298, 144, 38, 16, -14, 0.36),
            # Thick powerful lion legs with dark steel ring cuffs!
            f'<path d="M162,312 L148,408 L192,408 L206,320 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M218,318 L216,408 L254,408 L256,322 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M294,314 L292,408 L330,408 L328,320 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M338,308 L356,408 L392,408 L368,314 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<rect x="148" y="366" width="44" height="16" rx="6" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<rect x="292" y="366" width="38" height="16" rx="6" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            # Broad volcanic lion body + dark spiked flank plates
            f'<path d="M154,274 C160,226 244,220 322,232 C368,242 384,276 372,314 C360,344 294,348 232,342 C174,336 150,310 154,274 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="224,256 266,246 284,284 238,296" fill="#334155" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            # Thick shaggy crimson-brown neck mane ruff
            f'<polygon points="118,224 148,284 188,266 218,294 248,262 276,274 260,214 142,196" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Proud volcanic lion head + iconic GOLDEN TRICORN CROWN!
            f'<ellipse cx="192" cy="192" rx="60" ry="52" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<polygon points="154,154 140,104 176,136 192,88 208,136 244,104 230,154" fill="{eye}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Iconic wing-shaped steel mustache face-plates + crimson forehead plate!
            f'<polygon points="168,154 216,154 204,186 180,186" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="180,206 112,188 122,226 176,226" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<polygon points="204,206 272,188 262,226 208,226" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Roaring lion jaw + fierce golden eyes
            f'<ellipse cx="192" cy="226" rx="22" ry="14" fill="#7f1d1d" stroke="{S}" stroke-width="5"/>',
            *fierce_eyes(166, 218, 184, w=28, h=16, iris="#dc2626", sclera=eye),
        ]
        return s

    if dex == 245:  # Suicune: legendary aurora wolf with tall crystal head-crest, huge flowing purple/blue mane & twin white ribbon tails!
        s += [
            # Twin graceful swirling WHITE AURORA RIBBON TAILS!
            f'<path d="M350,278 C416,246 446,192 414,154 C394,132 368,156 382,184" fill="none" stroke="{S}" stroke-width="22" stroke-linecap="round"/>',
            f'<path d="M350,278 C416,246 446,192 414,154 C394,132 368,156 382,184" fill="none" stroke="{c3}" stroke-width="12" stroke-linecap="round"/>',
            f'<path d="M342,306 C406,304 446,274 438,236" fill="none" stroke="{S}" stroke-width="20" stroke-linecap="round"/>',
            f'<path d="M342,306 C406,304 446,274 438,236" fill="none" stroke="{c3}" stroke-width="10" stroke-linecap="round"/>',
            # Huge flowing northern-lights PURPLE/BRIGHT-BLUE MANE cascading dramatically back!
            f'<path d="M188,164 C226,104 334,94 398,142 C368,162 356,184 392,208 C354,234 294,256 220,256 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_highlight(292, 134, 42, 14, -14, 0.28),
            # Slender agile aurora-wolf legs
            f'<path d="M174,308 L156,410 L186,410 L204,316 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M220,316 L218,410 L244,410 L246,320 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M294,312 L290,410 L318,410 L320,318 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M330,304 L350,410 L376,410 L354,310 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Sleek cyan/cobalt quadruped body + pale underbelly + white diamond spots!
            f'<path d="M164,274 C170,232 240,226 310,234 C354,242 368,272 358,306 C346,334 290,338 232,334 C180,330 160,304 164,274 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M192,324 Q256,344 322,320 Q256,306 192,324 Z" fill="{c3}"/>',
            f'<polygon points="248,256 262,272 248,288 234,272" fill="{c3}" stroke="{S}" stroke-width="3.5"/>',
            f'<polygon points="304,262 316,276 304,290 292,276" fill="{c3}" stroke="{S}" stroke-width="3.5"/>',
            # Graceful wolf neck + sleek white chest bib
            f'<path d="M170,264 L178,194 L218,198 L224,264 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="174,238 196,282 218,242" fill="{c3}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            # Iconic tall translucent CRYSTAL HEXAGONAL HEAD-CREST!
            f'<polygon points="170,156 146,102 184,74 222,102 206,156" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="184,96 202,114 184,138 166,114" fill="{c1}" opacity="0.65"/>',
            # Regal wolf head + sharp ruby eyes + refined snout
            f'<path d="M134,196 C140,156 202,148 228,178 C236,204 216,228 182,228 C148,228 130,214 134,196 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M134,202 Q168,218 206,204 C196,226 154,230 134,202 Z" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            *fierce_eyes(164, 206, 184, w=26, h=14, iris=eye, sclera="#ffffff"),
        ]
        return s

    if dex == 246:  # Larvitar: tough olive/mint rock-skin baby dino with tall head-horn, dark eye-masks & crimson/purple diamond belly!
        s += [
            # Notched little rock-dino tail behind right
            f'<path d="M312,332 L392,318 L368,354 L394,370 L310,368 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Sturdy little dino legs + toe claws
            f'<path d="M196,348 L184,404 L228,406 L236,356 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M316,348 L328,404 L284,406 L276,356 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Stubby little dino arms
            f'<path d="M188,284 C148,278 136,306 156,322 L192,308 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M324,284 C364,278 376,306 356,322 L320,308 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Chunky baby dinosaur torso + iconic CRIMSON/PURPLE DIAMOND BELLY PATCH!
            f'<ellipse cx="256" cy="316" rx="70" ry="70" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="256,268 296,318 256,368 216,318" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            cel_shadow("M322,290 C328,342 298,382 256,384 C292,374 314,344 316,294 Z", 0.18),
            # Iconic tall pointed Larvitar head-horn & back spikes!
            f'<polygon points="228,152 256,74 284,152" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="188,184 156,144 206,164" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="324,184 356,144 306,164" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Broad determined baby dino head + dark eye-mask patches!
            f'<path d="M182,196 C184,148 218,136 256,136 C294,136 328,148 330,196 C332,238 300,262 256,262 C212,262 180,238 182,196 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="186,184 242,202 222,234 190,222" fill="{c3}"/>',
            f'<polygon points="326,184 270,202 290,234 322,222" fill="{c3}"/>',
            cel_highlight(236, 152, 22, 10, -18, 0.28),
            # Fierce crimson/gold dino eyes + determined toothy smile
            *fierce_eyes(220, 292, 198, w=30, h=18, iris="#dc2626", sclera=eye),
            f'<path d="M226,236 Q256,252 286,236" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
            '<polygon points="236,238 242,248 248,238" fill="#f8fafc"/><polygon points="264,238 270,248 276,238" fill="#f8fafc"/>',
        ]
        return s

    if dex == 247:  # Pupitar: faceted armored blue/purple jet-chrysalis with recessed exhaust vents & glowing red visor eyes!
        s += [
            # Subtle pressurized jet-exhaust puffs below chrysalis
            f'<path d="M214,394 Q202,416 184,414 M298,394 Q310,416 328,414" fill="none" stroke="{c3}" stroke-width="7" stroke-linecap="round" opacity="0.7"/>',
            # Iconic faceted angular diamond-oval chrysalis shell silhouette!
            f'<path d="M256,82 L322,134 L364,226 L346,328 L292,402 L256,414 L220,402 L166,328 L148,226 L190,134 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Layered armored chrysalis plate seams & beveled light facets
            f'<polygon points="256,82 294,144 256,174 218,144" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M154,232 L212,262 L256,246 L300,262 L358,232" fill="none" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M168,322 L222,344 L256,328 L290,344 L344,322" fill="none" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<line x1="256" y1="246" x2="256" y2="410" stroke="{S}" stroke-width="6" opacity="0.55"/>',
            cel_highlight(212, 168, 22, 34, 18, 0.30),
            cel_shadow("M362,226 L344,328 L292,400 L256,412 L286,374 L334,306 L348,226 Z", 0.22),
            # Dark recessed armor vents along sides & belly!
            f'<polygon points="168,266 202,282 196,314 166,298" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="344,266 310,282 316,314 346,298" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="222,356 246,364 242,390 218,380" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<polygon points="290,356 266,364 270,390 294,380" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            # Dark triangular eye-slit cavities with fierce glowing red Pupitar eyes!
            f'<polygon points="184,196 242,216 232,238 186,222" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="328,196 270,216 280,238 326,222" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<circle cx="218" cy="218" r="9" fill="{eye}"/><circle cx="294" cy="218" r="9" fill="{eye}"/>',
            '<circle cx="215" cy="215" r="3.5" fill="#ffffff"/><circle cx="291" cy="215" r="3.5" fill="#ffffff"/>',
        ]
        return s

    if dex == 249:  # Lugia: majestic pearl-white sea guardian with colossal finger-tipped wings, blue/red eye-masks, belly plates & back fins!
        s += [
            # Sweeping long dragon tail with twin iconic blue/crimson tail-fins!
            f'<path d="M294,334 C346,358 388,378 418,364" fill="none" stroke="{S}" stroke-width="24" stroke-linecap="round"/>',
            f'<path d="M294,334 C346,358 388,378 418,364" fill="none" stroke="{c1}" stroke-width="14" stroke-linecap="round"/>',
            f'<polygon points="402,360 444,336 426,374 446,396 394,376" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Iconic colossal pearl-white Lugia wings with splayed finger-like wingtips!
            f'<path d="M214,256 C168,196 112,138 64,132 L106,192 L62,196 L112,236 L74,254 L132,272 L108,298 L208,298 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M298,256 C344,196 400,138 448,132 L406,192 L450,196 L400,236 L438,254 L380,272 L404,298 L304,298 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Subtle wing-shading creases
            f'<path d="M126,184 L196,256 M386,184 L316,256" fill="none" stroke="{c3}" stroke-width="7" stroke-linecap="round" opacity="0.72"/>',
            # Pointed dorsal back-fin ridges peeking behind shoulders
            f'<polygon points="222,226 204,186 244,214" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="290,226 308,186 268,214" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Strong webbed dragon-bird feet
            f'<path d="M216,356 L194,406 L232,406 L242,362 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M296,356 L318,406 L280,406 L270,362 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Sleek pearlescent avian-dragon torso + iconic BLUE/CRIMSON armored belly!
            f'<ellipse cx="256" cy="306" rx="64" ry="74" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M208,284 Q256,266 304,284 C308,342 284,376 256,378 C228,376 204,342 208,284 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M216,314 Q256,328 296,314 M222,344 Q256,356 290,344" fill="none" stroke="{c3}" stroke-width="4.5" opacity="0.75"/>',
            # Graceful long curved pearl-white neck + fierce sleek head!
            f'<path d="M230,248 C228,196 232,148 242,126 L270,126 C280,148 284,196 282,248 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M204,132 C214,96 298,96 308,132 C314,162 288,186 256,188 C224,186 198,162 204,132 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Iconic swept pointed BLUE/CRIMSON EYE-MASKS flaring past Lugia's head!
            f'<polygon points="212,138 170,104 226,122 240,148 214,154" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="300,138 342,104 286,122 272,148 298,154" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            *fierce_eyes(232, 280, 142, w=24, h=14, iris=eye, sclera="#ffffff"),
            f'<path d="M236,166 Q256,178 276,166" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 250:  # Ho-Oh: majestic rainbow phoenix with spread crimson/gold layered wings, emerald tips, golden crest & blazing peacock tail!
        s += [
            # Blazing multi-plume GOLDEN/SILVER PHOENIX TAIL fanning behind!
            f'<path d="M224,334 L164,412 L218,384 L224,424 L256,386 L288,424 L294,384 L348,412 L288,334 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Majestic wide-spread layered crimson/gold PHOENIX WINGS with emerald/orange flight feathers!
            f'<path d="M224,244 C172,158 104,116 58,136 L98,188 L56,204 L108,242 L74,264 L138,284 L124,312 L214,296 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M96,188 L56,204 L108,242 L74,264 L138,284 L124,312 L192,286 L168,236 Z" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<path d="M126,154 L204,248" fill="none" stroke="{c2}" stroke-width="8" stroke-linecap="round"/>',
            f'<path d="M288,244 C340,158 408,116 454,136 L414,188 L456,204 L404,242 L438,264 L374,284 L388,312 L298,296 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M416,188 L456,204 L404,242 L438,264 L374,284 L388,312 L320,286 L344,236 Z" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<path d="M386,154 L308,248" fill="none" stroke="{c2}" stroke-width="8" stroke-linecap="round"/>',
            # Regal avian torso + snowy-white belly feathers + golden collar ring!
            f'<ellipse cx="256" cy="296" rx="58" ry="68" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="316" rx="38" ry="44" fill="{eye}" stroke="{S}" stroke-width="5.5"/>',
            # Strong golden phoenix talons
            f'<path d="M226,358 L210,398 M286,358 L302,398" stroke="{S}" stroke-width="12" stroke-linecap="round"/>',
            f'<path d="M226,358 L210,398 M286,358 L302,398" stroke="{c2}" stroke-width="6" stroke-linecap="round"/>',
            # Proud long phoenix neck with crisp white ruff + emerald ring
            f'<path d="M234,242 C232,196 234,156 244,136 L268,136 C278,156 280,196 278,242 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M224,234 Q256,256 288,234" fill="none" stroke="{c3}" stroke-width="11" stroke-linecap="round"/>',
            # Radiant golden multi-plume phoenix head crest streaming upward!
            f'<path d="M234,126 L212,68 L248,108 L266,62 L276,108 L308,76 L282,130 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Noble phoenix head + hooked golden beak + fierce red-ringed eyes!
            f'<ellipse cx="256" cy="144" rx="40" ry="32" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M238,154 L274,154 L256,194 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            *fierce_eyes(236, 276, 138, w=24, h=14, iris="#dc2626", sclera=c2),
        ]
        return s

    if dex == 251:  # Celebi: ethereal lime/blossom-pink onion-fairy guardian with teardrop head, glowing blue antennae & gossamer wings!
        s += [
            # Delicate translucent gossamer butterfly fairy wings fluttering behind!
            f'<path d="M224,264 C156,214 102,248 124,296 C142,324 188,322 224,296 Z" fill="#e0f2fe" opacity="0.88" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M288,264 C356,214 410,248 388,296 C370,324 324,322 288,296 Z" fill="#e0f2fe" opacity="0.88" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M226,306 C176,306 146,342 172,366 C194,378 218,354 234,326 Z" fill="#bae6fd" opacity="0.85" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M286,306 C336,306 366,342 340,366 C318,378 294,354 278,326 Z" fill="#bae6fd" opacity="0.85" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Dainty floating fairy feet & slim pixie torso!
            f'<path d="M238,342 C226,374 218,396 232,404 C244,406 254,386 254,354 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M274,342 C286,374 294,396 280,404 C268,406 258,386 258,354 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M228,274 C224,254 288,254 284,274 C290,322 276,356 256,356 C236,356 222,322 228,274 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Delicate raised fairy arms with emerald leaf-tips
            f'<path d="M230,278 C196,274 176,294 188,312 L228,300 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M282,278 C316,274 336,294 324,312 L284,300 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Twin graceful curved antennae with glowing AQUA-BLUE tips!
            f'<path d="M222,174 C196,124 154,106 136,128" fill="none" stroke="{S}" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M222,174 C196,124 154,106 136,128" fill="none" stroke="{c1}" stroke-width="7" stroke-linecap="round"/>',
            f'<circle cx="132" cy="130" r="11" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<path d="M290,174 C316,124 358,106 376,128" fill="none" stroke="{S}" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M290,174 C316,124 358,106 376,128" fill="none" stroke="{c1}" stroke-width="7" stroke-linecap="round"/>',
            f'<circle cx="380" cy="130" r="11" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            # Iconic teardrop / onion-bud sculpted Celebi pixie head sweeping to a point at top!
            f'<path d="M256,82 C298,128 332,168 326,222 C320,264 290,282 256,282 C222,282 192,264 186,222 C180,168 214,128 256,82 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Lush emerald/magenta leaf-hair sweep along lower rim of head
            f'<path d="M188,208 C170,224 176,256 206,262 C214,244 212,226 198,214 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M324,208 C342,224 336,256 306,262 C298,244 300,226 314,214 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            cel_highlight(238, 148, 20, 26, 16, 0.34),
            cel_shadow("M322,198 C326,248 296,278 256,280 C290,268 314,240 316,202 Z", 0.18),
            # Huge iconic thick-rimmed sparkling AQUA-BLUE Celebi fairy eyes + sweet tiny smile!
            f'<ellipse cx="224" cy="218" rx="22" ry="26" fill="{eye}" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="288" cy="218" rx="22" ry="26" fill="{eye}" stroke="{S}" stroke-width="5"/>',
            f'<ellipse cx="224" cy="220" rx="16" ry="20" fill="{c3}"/>',
            f'<ellipse cx="288" cy="220" rx="16" ry="20" fill="{c3}"/>',
            f'<circle cx="224" cy="220" r="8" fill="{eye}"/><circle cx="288" cy="220" r="8" fill="{eye}"/>',
            '<circle cx="218" cy="208" r="6.5" fill="#ffffff"/><circle cx="282" cy="208" r="6.5" fill="#ffffff"/>',
            '<circle cx="230" cy="228" r="3.2" fill="#ffffff" opacity="0.9"/><circle cx="294" cy="228" r="3.2" fill="#ffffff" opacity="0.9"/>',
            f'<path d="M244,254 Q256,266 268,254" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    return None
