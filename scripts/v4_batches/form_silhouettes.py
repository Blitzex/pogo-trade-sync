"""Full-body bespoke SVG silhouette builders for forms whose anatomy/glyph radically differs from base."""
from __future__ import annotations
from typing import Callable, Dict, List, Tuple

S = "#0f172a"

# ---------------------------------------------------------------------------
# 1. ALL 28 UNOWN LETTERS (A-Z, !, ?) — True geometric glyphs + iconic eye
# ---------------------------------------------------------------------------
def build_unown_glyph(letter_id: str, c1: str, c2: str, c3: str, eye: str) -> List[str]:
    """Builds a crisp, distinct geometric Unown rune for each of the 28 official forms."""
    # Core stroke style for Unown body
    st = f'fill="none" stroke="{c1}" stroke-width="26" stroke-linecap="round" stroke-linejoin="round"'
    ey_x, ey_y = 256, 256
    g: List[str] = []

    if letter_id == "A":
        g += [f'<path d="M168,386 L256,118 L344,386 M196,296 L316,296" {st}/>', f'<line x1="256" y1="86" x2="256" y2="128" {st}/>']
        ey_y = 226
    elif letter_id == "B":
        g += [f'<path d="M188,128 L188,386 M188,136 C318,128 318,242 188,248 C332,248 332,386 188,386" {st}/>']
        ey_x, ey_y = 238, 192
    elif letter_id == "C":
        g += [f'<path d="M336,156 C256,96 146,146 146,256 C146,366 256,416 336,356" {st}/>']
        ey_x, ey_y = 248, 256
    elif letter_id == "D":
        g += [f'<path d="M184,126 L184,386 C348,386 356,126 184,126 Z" {st}/>']
        ey_x, ey_y = 246, 256
    elif letter_id == "E":
        g += [f'<path d="M326,136 L188,136 L188,376 L326,376 M188,256 L306,256" {st}/>']
        ey_x, ey_y = 244, 256
    elif letter_id == "F":
        g += [f'<path d="M336,136 L196,136 L196,386 M196,256 L308,256" {st}/>']
        ey_x, ey_y = 256, 196
    elif letter_id == "G":
        g += [f'<path d="M336,156 C256,96 146,146 146,256 C146,366 266,406 346,346 L346,256 L266,256" {st}/>']
        ey_x, ey_y = 238, 256
    elif letter_id == "H":
        g += [f'<path d="M174,126 L174,386 M338,126 L338,386 M174,256 L338,256" {st}/>']
    elif letter_id == "I":
        g += [f'<path d="M214,126 L298,126 M256,126 L256,386 M214,386 L298,386" {st}/>']
    elif letter_id == "J":
        g += [f'<path d="M204,136 L324,136 M284,136 L284,326 C284,396 176,396 168,326" {st}/>']
        ey_x, ey_y = 248, 246
    elif letter_id == "K":
        g += [f'<path d="M186,126 L186,386 M336,136 L196,256 L338,386" {st}/>']
        ey_x, ey_y = 242, 256
    elif letter_id == "L":
        g += [f'<path d="M188,126 L188,376 L344,376" {st}/>']
        ey_x, ey_y = 236, 266
    elif letter_id == "M":
        g += [f'<path d="M148,386 L148,146 L256,284 L364,146 L364,386" {st}/>']
        ey_y = 224
    elif letter_id == "N":
        g += [f'<path d="M168,386 L168,136 L344,386 L344,136" {st}/>']
    elif letter_id == "O":
        g += [f'<circle cx="256" cy="256" r="126" {st}/>']
    elif letter_id == "P":
        g += [f'<path d="M196,386 L196,136 C348,126 348,266 196,266" {st}/>']
        ey_x, ey_y = 248, 202
    elif letter_id == "Q":
        g += [f'<circle cx="256" cy="242" r="112" {st}/>', f'<path d="M296,316 L364,396" {st}/>']
        ey_y = 242
    elif letter_id == "R":
        g += [f'<path d="M188,386 L188,136 C336,126 336,256 188,256 L338,386" {st}/>']
        ey_x, ey_y = 246, 198
    elif letter_id == "S":
        g += [f'<path d="M326,156 C276,104 168,126 176,196 C186,256 336,246 336,326 C336,396 206,406 168,356" {st}/>']
    elif letter_id == "T":
        g += [f'<path d="M146,146 L366,146 M256,146 L256,386" {st}/>']
        ey_y = 236
    elif letter_id == "U":
        g += [f'<path d="M168,136 L168,306 C168,396 344,396 344,306 L344,136" {st}/>']
        ey_y = 266
    elif letter_id == "V":
        g += [f'<path d="M156,136 L256,386 L356,136" {st}/>']
        ey_y = 226
    elif letter_id == "W":
        g += [f'<path d="M132,146 L184,386 L256,226 L328,386 L380,146" {st}/>']
        ey_y = 242
    elif letter_id == "X":
        g += [f'<path d="M156,136 L356,386 M356,136 L156,386" {st}/>']
    elif letter_id == "Y":
        g += [f'<path d="M156,136 L256,256 L356,136 M256,256 L256,386" {st}/>']
        ey_y = 232
    elif letter_id == "Z":
        g += [f'<path d="M164,146 L348,146 L164,376 L348,376" {st}/>']
    elif letter_id == "EXCLAMATION":
        g += [f'<path d="M256,96 L256,284" {st}/>', f'<circle cx="256" cy="366" r="22" fill="{c1}" stroke="{S}" stroke-width="6"/>']
        ey_y = 192
    elif letter_id == "QUESTION":
        g += [
            f'<path d="M176,176 C176,96 336,96 336,176 C336,242 256,246 256,296" {st}/>',
            f'<circle cx="256" cy="376" r="22" fill="{c1}" stroke="{S}" stroke-width="6"/>',
        ]
        ey_y = 196
    else:
        g += [f'<circle cx="256" cy="256" r="112" {st}/>']

    # Iconic circular Unown eye centerpiece
    g += [
        f'<circle cx="{ey_x}" cy="{ey_y}" r="52" fill="{c1}" stroke="{S}" stroke-width="8"/>',
        f'<circle cx="{ey_x}" cy="{ey_y}" r="36" fill="{c2}" stroke="{S}" stroke-width="6"/>',
        f'<circle cx="{ey_x}" cy="{ey_y}" r="14" fill="{c3}"/>',
        f'<circle cx="{ey_x - 6}" cy="{ey_y - 6}" r="5" fill="#ffffff"/>',
    ]
    return g


# ---------------------------------------------------------------------------
# 2. DEOXYS 4 FORMS — Completely distinct silhouettes (Attack / Defense / Speed)
# ---------------------------------------------------------------------------
def build_deoxys_attack(c1: str, c2: str, c3: str, eye: str) -> List[str]:
    """Deoxys Attack: razor-thin predatory V-torso, swept blade shoulders, 4 whip-spear arms, fierce visor."""
    return [
        # Four razor-sharp whip tentacles lashing outward
        f'<path d="M196,216 L76,136 L146,236 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
        f'<path d="M316,216 L436,136 L366,236 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
        f'<path d="M188,264 L64,296 L156,316 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
        f'<path d="M324,264 L448,296 L356,316 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
        # Slender spiked legs
        f'<polygon points="222,336 184,418 228,418 248,348" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
        f'<polygon points="290,336 328,418 284,418 264,348" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
        # Sharp inverted-triangle battle torso
        f'<polygon points="184,212 328,212 284,352 228,352" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
        f'<polygon points="172,196 256,246 340,196 312,176 256,212 200,176" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
        # Radiant faceted chest crystal
        f'<polygon points="256,236 282,272 256,312 230,272" fill="{c3}" stroke="{S}" stroke-width="7"/>',
        # Sharp swept-spike head crest (Attack signature: aggressive narrow triangular mask)
        f'<polygon points="256,64 176,162 214,204 298,204 336,162" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
        f'<polygon points="204,148 308,148 288,186 224,186" fill="{c2}" stroke="{S}" stroke-width="6"/>',
        f'<polygon points="214,158 246,168 220,178" fill="{eye}"/><polygon points="298,158 266,168 292,178" fill="{eye}"/>',
    ]


def build_deoxys_defense(c1: str, c2: str, c3: str, eye: str) -> List[str]:
    """Deoxys Defense: wide heavy armored dome helmet, massive broad shield arms, bulky pillar legs."""
    return [
        # Heavy bulky shield-arms curving wide like riot shields
        f'<path d="M168,212 C76,204 68,356 146,368 L188,332 C156,306 164,256 188,236 Z" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
        f'<path d="M344,212 C436,204 444,356 366,368 L324,332 C356,306 348,256 324,236 Z" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
        f'<path d="M98,256 C88,296 98,336 132,348" fill="none" stroke="{c2}" stroke-width="16" stroke-linecap="round"/>',
        f'<path d="M414,256 C424,296 414,336 380,348" fill="none" stroke="{c2}" stroke-width="16" stroke-linecap="round"/>',
        # Heavy pillar legs
        f'<rect x="184" y="346" width="54" height="68" rx="18" fill="{c1}" stroke="{S}" stroke-width="9"/>',
        f'<rect x="274" y="346" width="54" height="68" rx="18" fill="{c1}" stroke="{S}" stroke-width="9"/>',
        # Thick armored fortress torso
        f'<rect x="156" y="196" width="200" height="168" rx="48" fill="{c1}" stroke="{S}" stroke-width="10"/>',
        f'<rect x="184" y="218" width="144" height="122" rx="34" fill="{c2}" stroke="{S}" stroke-width="8"/>',
        # Wide sunken hexagonal crystal core
        f'<circle cx="256" cy="276" r="34" fill="{c3}" stroke="{S}" stroke-width="7"/>',
        # Wide smooth dome helmet (Defense signature: broad rounded carapace, zero spikes)
        f'<path d="M156,196 C156,96 356,96 356,196 Z" fill="{c1}" stroke="{S}" stroke-width="10"/>',
        f'<rect x="196" y="148" width="120" height="38" rx="14" fill="{c2}" stroke="{S}" stroke-width="6"/>',
        f'<circle cx="228" cy="168" r="10" fill="{eye}"/><circle cx="284" cy="168" r="10" fill="{eye}"/>',
    ]


def build_deoxys_speed(c1: str, c2: str, c3: str, eye: str) -> List[str]:
    """Deoxys Speed: aerodynamic swept fin-head, ultra-sleek sprinting torso, twin single-strand whip arms."""
    return [
        # Swept aerodynamic back fin on head (Speed signature!)
        f'<polygon points="256,52 196,172 316,172" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
        f'<polygon points="256,74 232,162 280,162" fill="{c2}" stroke="{S}" stroke-width="6"/>',
        # Single-strand sleek whip arms streaming diagonally for velocity
        f'<path d="M204,232 Q108,216 74,274" fill="none" stroke="{c1}" stroke-width="20" stroke-linecap="round"/>',
        f'<path d="M308,232 Q404,216 438,274" fill="none" stroke="{c2}" stroke-width="20" stroke-linecap="round"/>',
        # Long athletic sprinter legs
        f'<path d="M236,336 L196,418 M276,336 L316,418" stroke="{c1}" stroke-width="24" stroke-linecap="round"/>',
        # Ultra-slim hourglass aero torso
        f'<polygon points="204,212 308,212 284,346 228,346" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
        f'<path d="M214,226 L298,226 L278,332 L234,332 Z" fill="{c2}"/>',
        f'<circle cx="256" cy="268" r="24" fill="{c3}" stroke="{S}" stroke-width="6"/>',
        # Sleek narrow visor face
        f'<ellipse cx="256" cy="176" rx="54" ry="38" fill="{c2}" stroke="{S}" stroke-width="8"/>',
        f'<polygon points="218,168 248,176 224,186" fill="{eye}"/><polygon points="294,168 264,176 288,186" fill="{eye}"/>',
    ]


# ---------------------------------------------------------------------------
# 3. CASTFORM WEATHER FORMS — Distinct Sun / Rain / Hail silhouettes
# ---------------------------------------------------------------------------
def build_castform_sun(c1: str, c2: str, c3: str, eye: str) -> List[str]:
    petals = []
    for cx, cy in [(256,112),(336,144),(368,224),(336,304),(256,336),(176,304),(144,224),(176,144)]:
        petals.append(f'<circle cx="{cx}" cy="{cy}" r="40" fill="{c1}" stroke="{S}" stroke-width="8"/>')
    return petals + [
        f'<circle cx="256" cy="224" r="82" fill="{c2}" stroke="{S}" stroke-width="10"/>',
        f'<circle cx="222" cy="218" r="14" fill="#fff" stroke="{S}" stroke-width="5"/><circle cx="290" cy="218" r="14" fill="#fff" stroke="{S}" stroke-width="5"/>',
        f'<circle cx="222" cy="218" r="5" fill="{eye}"/><circle cx="290" cy="218" r="5" fill="{eye}"/>',
    ]


def build_castform_rain(c1: str, c2: str, c3: str, eye: str) -> List[str]:
    return [
        f'<circle cx="196" cy="336" r="46" fill="{c2}" stroke="{S}" stroke-width="8"/><circle cx="256" cy="346" r="52" fill="{c2}" stroke="{S}" stroke-width="8"/><circle cx="316" cy="336" r="46" fill="{c2}" stroke="{S}" stroke-width="8"/>',
        f'<path d="M256,82 C164,186 164,296 256,312 C348,296 348,186 256,82 Z" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
        f'<ellipse cx="256" cy="232" rx="58" ry="42" fill="{c2}" stroke="{S}" stroke-width="6"/>',
        f'<circle cx="232" cy="228" r="13" fill="#fff" stroke="{S}" stroke-width="5"/><circle cx="280" cy="228" r="13" fill="#fff" stroke="{S}" stroke-width="5"/>',
        f'<circle cx="232" cy="228" r="5" fill="{eye}"/><circle cx="280" cy="228" r="5" fill="{eye}"/>',
    ]


def build_castform_hail(c1: str, c2: str, c3: str, eye: str) -> List[str]:
    return [
        f'<path d="M256,92 C376,92 406,246 316,326 C256,376 166,356 146,276 C126,186 196,126 256,126" fill="{c1}" stroke="{S}" stroke-width="10"/>',
        f'<circle cx="256" cy="242" r="72" fill="{c2}" stroke="{S}" stroke-width="9"/>',
        f'<circle cx="228" cy="236" r="14" fill="#fff" stroke="{S}" stroke-width="5"/><circle cx="284" cy="236" r="14" fill="#fff" stroke="{S}" stroke-width="5"/>',
        f'<circle cx="228" cy="236" r="5" fill="{eye}"/><circle cx="284" cy="236" r="5" fill="{eye}"/>',
    ]


# ---------------------------------------------------------------------------
# 4. ROTOM 5 APPLIANCES, CHERRIM SUNSHINE, GIRATINA ORIGIN, SHAYMIN SKY, THERIANS
# ---------------------------------------------------------------------------
def build_cherrim_sunshine(c1: str, c2: str, c3: str, eye: str) -> List[str]:
    return [
        f'<circle cx="256" cy="136" r="52" fill="{c1}" stroke="{S}" stroke-width="8"/>',
        f'<circle cx="156" cy="204" r="52" fill="{c1}" stroke="{S}" stroke-width="8"/>',
        f'<circle cx="356" cy="204" r="52" fill="{c1}" stroke="{S}" stroke-width="8"/>',
        f'<circle cx="186" cy="306" r="52" fill="{c1}" stroke="{S}" stroke-width="8"/>',
        f'<circle cx="326" cy="306" r="52" fill="{c1}" stroke="{S}" stroke-width="8"/>',
        f'<polygon points="212,316 300,316 284,396 228,396" fill="{c3}" stroke="{S}" stroke-width="8"/>',
        f'<circle cx="256" cy="226" r="68" fill="{c2}" stroke="{S}" stroke-width="9"/>',
        f'<circle cx="232" cy="222" r="11" fill="{eye}"/><circle cx="280" cy="222" r="11" fill="{eye}"/>',
    ]


def build_rotom_appliance(kind: str, c1: str, c2: str, c3: str, eye: str) -> List[str]:
    aura = [
        f'<path d="M108,246 L156,196 L126,284 L168,264" fill="none" stroke="{c3}" stroke-width="14" stroke-linecap="round"/>',
        f'<path d="M404,246 L356,196 L386,284 L344,264" fill="none" stroke="{c3}" stroke-width="14" stroke-linecap="round"/>',
    ]
    if kind == "heat":
        return aura + [
            f'<rect x="148" y="156" width="216" height="204" rx="34" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="182" y="216" width="148" height="106" rx="16" fill="#1e293b" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="222" cy="188" r="16" fill="{eye}" stroke="{S}" stroke-width="4"/><circle cx="290" cy="188" r="16" fill="{eye}" stroke="{S}" stroke-width="4"/>',
        ]
    if kind == "wash":
        return aura + [
            f'<rect x="156" y="136" width="200" height="244" rx="28" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="284" r="66" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="222" cy="182" r="16" fill="{eye}" stroke="{S}" stroke-width="4"/><circle cx="290" cy="182" r="16" fill="{eye}" stroke="{S}" stroke-width="4"/>',
        ]
    if kind == "frost":
        return aura + [
            f'<rect x="168" y="108" width="176" height="284" rx="26" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<line x1="168" y1="256" x2="344" y2="256" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="222" cy="182" r="16" fill="{eye}" stroke="{S}" stroke-width="4"/><circle cx="290" cy="182" r="16" fill="{eye}" stroke="{S}" stroke-width="4"/>',
        ]
    if kind == "fan":
        return aura + [
            f'<rect x="206" y="346" width="100" height="44" rx="16" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="226" r="106" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="226" r="76" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="226" cy="216" r="16" fill="{eye}" stroke="{S}" stroke-width="4"/><circle cx="286" cy="216" r="16" fill="{eye}" stroke="{S}" stroke-width="4"/>',
        ]
    # mow
    return aura + [
        f'<path d="M168,186 L136,112 L376,112 L344,186" fill="none" stroke="{c1}" stroke-width="14" stroke-linecap="round"/>',
        f'<rect x="156" y="186" width="200" height="156" rx="28" fill="{c2}" stroke="{S}" stroke-width="10"/>',
        f'<circle cx="176" cy="356" r="28" fill="{S}"/><circle cx="336" cy="356" r="28" fill="{S}"/>',
        f'<circle cx="222" cy="242" r="16" fill="{eye}" stroke="{S}" stroke-width="4"/><circle cx="290" cy="242" r="16" fill="{eye}" stroke="{S}" stroke-width="4"/>',
    ]


def build_giratina_origin(c1: str, c2: str, c3: str, eye: str) -> List[str]:
    """Giratina Origin: floating serpentine ghost-wyrm + 6 crimson-tipped black shadow tendrils."""
    return [
        f'<path d="M188,216 L68,116 M176,276 L58,246 M196,336 L88,376" stroke="{eye}" stroke-width="18" stroke-linecap="round"/>',
        f'<path d="M324,216 L444,116 M336,276 L454,246 M316,336 L424,376" stroke="{eye}" stroke-width="18" stroke-linecap="round"/>',
        f'<circle cx="68" cy="116" r="16" fill="{c3}"/><circle cx="444" cy="116" r="16" fill="{c3}"/>',
        f'<circle cx="58" cy="246" r="16" fill="{c3}"/><circle cx="454" cy="246" r="16" fill="{c3}"/>',
        f'<path d="M256,176 C196,236 316,296 256,406" fill="none" stroke="{c1}" stroke-width="64" stroke-linecap="round"/>',
        f'<path d="M226,236 L286,236 M226,284 L286,284 M226,332 L286,332" stroke="{c2}" stroke-width="16" stroke-linecap="round"/>',
        f'<polygon points="196,156 256,88 316,156 286,204 226,204" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
        f'<circle cx="232" cy="162" r="11" fill="{c3}"/><circle cx="280" cy="162" r="11" fill="{c3}"/>',
    ]


def build_shaymin_sky(c1: str, c2: str, c3: str, eye: str) -> List[str]:
    """Shaymin Sky: winged forest-deer sprite + bold white wing-ears + crimson petal scarf."""
    return [
        f'<polygon points="196,162 84,88 156,196" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
        f'<polygon points="316,162 428,88 356,196" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
        f'<ellipse cx="256" cy="316" rx="74" ry="82" fill="{c1}" stroke="{S}" stroke-width="9"/>',
        f'<polygon points="212,242 300,242 256,316" fill="{c3}" stroke="{S}" stroke-width="7"/>',
        f'<circle cx="256" cy="182" r="62" fill="{c2}" stroke="{S}" stroke-width="9"/>',
        f'<ellipse cx="256" cy="204" rx="46" ry="34" fill="{c1}"/>',
        f'<circle cx="232" cy="192" r="11" fill="{eye}"/><circle cx="280" cy="192" r="11" fill="{eye}"/>',
    ]


def build_therian_bird(c1: str, c2: str, c3: str, eye: str) -> List[str]:
    """Tornadus Therian: soaring emerald wind raptor."""
    return [
        f'<polygon points="184,242 54,116 96,306 196,284" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
        f'<polygon points="328,242 458,116 416,306 316,284" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
        f'<ellipse cx="256" cy="296" rx="76" ry="88" fill="{c1}" stroke="{S}" stroke-width="10"/>',
        f'<circle cx="256" cy="176" r="56" fill="{c1}" stroke="{S}" stroke-width="9"/>',
        f'<polygon points="236,188 256,226 276,188" fill="{eye}" stroke="{S}" stroke-width="6"/>',
        f'<circle cx="232" cy="172" r="11" fill="{eye}"/><circle cx="280" cy="172" r="11" fill="{eye}"/>',
    ]


def build_therian_beast(c1: str, c2: str, c3: str, eye: str) -> List[str]:
    """Landorus Therian: winged storm tiger quadruped."""
    return [
        f'<polygon points="174,156 136,84 218,136" fill="{c1}" stroke="{S}" stroke-width="8"/><polygon points="338,156 376,84 294,136" fill="{c1}" stroke="{S}" stroke-width="8"/>',
        f'<ellipse cx="256" cy="316" rx="116" ry="74" fill="{c1}" stroke="{S}" stroke-width="10"/>',
        f'<circle cx="256" cy="196" r="68" fill="{c1}" stroke="{S}" stroke-width="10"/>',
        f'<path d="M184,222 Q256,264 328,222" fill="none" stroke="{c2}" stroke-width="20" stroke-linecap="round"/>',
        f'<circle cx="226" cy="192" r="12" fill="{eye}"/><circle cx="286" cy="192" r="12" fill="{eye}"/>',
    ]


# ---------------------------------------------------------------------------
# 5. VIVILLON 20 PATTERNS — True mosaic butterfly wings with regional colors
# ---------------------------------------------------------------------------
VIVILLON_PATTERN_PALETTES: Dict[str, Tuple[str, str, str, str]] = {
    # pattern_id: (wing_primary, wing_secondary, wing_accent, label_es)
    "icy-snow":    ("#f8fafc", "#cbd5e1", "#94a3b8", "Polar"),
    "polar":       ("#1e3a8a", "#38bdf8", "#f8fafc", "Taiga"),
    "tundra":      ("#bae6fd", "#38bdf8", "#f8fafc", "Tundra"),
    "continental": ("#facc15", "#dc2626", "#1e293b", "Continental"),
    "garden":      ("#22c55e", "#86efac", "#166534", "Vergel"),
    "elegant":     ("#7e22ce", "#c084fc", "#facc15", "Oriental"),
    "meadow":      ("#f472b6", "#fbcfe8", "#ec4899", "Floral"),
    "modern":      ("#dc2626", "#3b82f6", "#f8fafc", "Moderno"),
    "marine":      ("#0284c7", "#7dd3fc", "#1e3a8a", "Marino"),
    "archipelago": ("#ea580c", "#fb923c", "#facc15", "Isleño"),
    "high-plains": ("#d97706", "#f59e0b", "#78350f", "Estepa"),
    "sandstorm":   ("#eab308", "#fef3c7", "#a16207", "Oasis"),
    "river":       ("#ca8a04", "#38bdf8", "#78350f", "Fluvial"),
    "monsoon":     ("#475569", "#cbd5e1", "#38bdf8", "Monzón"),
    "savanna":     ("#0ea5e9", "#facc15", "#22c55e", "Pantano"),
    "sun":         ("#ef4444", "#facc15", "#f97316", "Solar"),
    "ocean":       ("#ef4444", "#38bdf8", "#facc15", "Océano"),
    "jungle":      ("#15803d", "#4ade80", "#facc15", "Jungla"),
    "fancy":       ("#ec4899", "#84cc16", "#facc15", "Fantasía"),
    "pokeball":    ("#dc2626", "#f8fafc", "#1e293b", "Poké Ball"),
}


def build_vivillon_pattern(
    pattern_id: str, c1: str, c2: str, c3: str, eye: str, shiny: bool = False
) -> List[str]:
    wp, ws, wa, _ = VIVILLON_PATTERN_PALETTES.get(pattern_id, (c1, c2, c3, ""))
    # Authentic Vivillon body color: dark slate-gray in Normal, crisp pure white in Shiny!
    body_col = "#f8fafc" if shiny else "#475569"
    head_col = "#ffffff" if shiny else "#334155"
    eye_col = "#0f172a" if shiny else "#facc15"
    return [
        # Upper broad mosaic wings
        f'<path d="M242,242 C164,96 52,116 68,226 C78,274 156,284 242,276 Z" fill="{wp}" stroke="{S}" stroke-width="10"/>',
        f'<path d="M270,242 C348,96 460,116 444,226 C434,274 356,284 270,276 Z" fill="{wp}" stroke="{S}" stroke-width="10"/>',
        # Lower rounded wings
        f'<path d="M242,284 C146,276 84,356 146,396 C196,416 236,356 242,316 Z" fill="{ws}" stroke="{S}" stroke-width="9"/>',
        f'<path d="M270,284 C366,276 428,356 366,396 C316,416 276,356 270,316 Z" fill="{ws}" stroke="{S}" stroke-width="9"/>',
        # Signature pixelated mosaic squares on wings
        f'<rect x="114" y="168" width="38" height="38" rx="6" fill="{ws}" stroke="{S}" stroke-width="5"/>',
        f'<rect x="158" y="196" width="32" height="32" rx="6" fill="{wa}" stroke="{S}" stroke-width="5"/>',
        f'<rect x="360" y="168" width="38" height="38" rx="6" fill="{ws}" stroke="{S}" stroke-width="5"/>',
        f'<rect x="322" y="196" width="32" height="32" rx="6" fill="{wa}" stroke="{S}" stroke-width="5"/>',
        # Vivillon body & head: crisp pure WHITE in Shiny, dark GRAY in Normal
        f'<ellipse cx="256" cy="296" rx="28" ry="74" fill="{body_col}" stroke="{S}" stroke-width="9"/>',
        f'<circle cx="256" cy="196" r="36" fill="{head_col}" stroke="{S}" stroke-width="9"/>',
        f'<circle cx="242" cy="192" r="9" fill="{eye_col}"/><circle cx="270" cy="192" r="9" fill="{eye_col}"/>',
    ]


# ---------------------------------------------------------------------------
# 6. ALCREMIE 63 COMBINATIONS (9 Creams x 7 Sweets)
# ---------------------------------------------------------------------------
ALCREMIE_CREAM_COLORS: Dict[str, Tuple[str, str, str]] = {
    "vainilla":        ("#fef9c3", "#fef08a", "#f43f5e"),
    "rosa":            ("#fbcfe8", "#f9a8d4", "#ec4899"),
    "te":              ("#bbf7d0", "#86efac", "#16a34a"),
    "menta":           ("#bae6fd", "#7dd3fc", "#0284c7"),
    "limon":           ("#fef08a", "#fde047", "#ca8a04"),
    "salada":          ("#f1f5f9", "#cbd5e1", "#64748b"),
    "mezcla-rosa":     ("#f9a8d4", "#fef08a", "#ec4899"),
    "mezcla-caramelo": ("#fed7aa", "#f59e0b", "#b45309"),
    "tres-sabores":    ("#fbcfe8", "#bae6fd", "#fef08a"),
}

ALCREMIE_SWEET_COLORS: Dict[str, str] = {
    "fresa": "#ef4444", "baya": "#3b82f6", "corazon": "#ec4899",
    "estrella": "#facc15", "trebol": "#22c55e", "flor": "#f97316", "lazo": "#a855f7",
}


def build_alcremie_variant(cream_slug: str, sweet_slug: str, c1: str, c2: str, c3: str, eye: str, shiny: bool = False) -> List[str]:
    cr1, cr2, _ = ALCREMIE_CREAM_COLORS.get(cream_slug, (c1, c2, c3))
    if shiny:
        cr1, cr2 = "#475569", "#94a3b8"
    sw = ALCREMIE_SWEET_COLORS.get(sweet_slug, "#ef4444")
    return [
        # Whipped cream dress swirl
        f'<path d="M156,376 C146,276 206,226 256,226 C306,226 366,276 356,376 Z" fill="{cr1}" stroke="{S}" stroke-width="10"/>',
        f'<path d="M174,326 Q256,368 338,326" fill="none" stroke="{cr2}" stroke-width="16" stroke-linecap="round"/>',
        # Cream head + fluffy ear curls
        f'<circle cx="176" cy="186" r="42" fill="{cr1}" stroke="{S}" stroke-width="8"/><circle cx="336" cy="186" r="42" fill="{cr1}" stroke="{S}" stroke-width="8"/>',
        f'<circle cx="256" cy="186" r="68" fill="{cr1}" stroke="{S}" stroke-width="10"/>',
        # Specific Sweet garnish on both sides of head
        f'<circle cx="182" cy="146" r="22" fill="{sw}" stroke="{S}" stroke-width="6"/><circle cx="330" cy="146" r="22" fill="{sw}" stroke="{S}" stroke-width="6"/>',
        f'<circle cx="228" cy="192" r="12" fill="{sw}"/><circle cx="284" cy="192" r="12" fill="{sw}"/>',
    ]


def build_galar_zigzagoon(c1: str, c2: str, c3: str, eye: str) -> List[str]:
    """Galarian Zigzagoon: punk black/white jagged raccoon + star eye-paint + sticking-out pink tongue."""
    return [
        f'<polygon points="326,312 422,220 398,274 438,274 374,336 392,356 322,356" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
        f'<ellipse cx="268" cy="316" rx="94" ry="64" fill="{c2}" stroke="{S}" stroke-width="10"/>',
        f'<polygon points="212,262 248,308 282,256 318,306 344,274 344,344 310,362 278,318 244,362 204,340" fill="{c1}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
        f'<rect x="190" y="352" width="32" height="44" rx="14" fill="{c1}" stroke="{S}" stroke-width="7"/>',
        f'<rect x="296" y="352" width="32" height="44" rx="14" fill="{c1}" stroke="{S}" stroke-width="7"/>',
        f'<polygon points="146,204 112,126 186,166" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
        f'<polygon points="244,174 270,114 278,194" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
        f'<polygon points="104,256 146,192 206,168 270,196 284,264 236,304 156,304" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
        # Iconic rockstar jagged eye-star patches
        f'<polygon points="164,202 182,226 204,228 182,246 186,272 164,254 136,266 146,242 128,224 152,224" fill="{c1}"/>',
        f'<polygon points="232,202 250,226 270,228 248,246 252,270 232,254 208,266 216,242 200,224 222,224" fill="{c1}"/>',
        f'<circle cx="164" cy="238" r="10" fill="{c3}"/><circle cx="232" cy="238" r="10" fill="{c3}"/>',
        # Sticking-out punk tongue!
        f'<path d="M126,278 Q102,324 138,324 Q158,324 152,286 Z" fill="{eye}" stroke="{S}" stroke-width="6"/>',
        f'<circle cx="116" cy="260" r="10" fill="{S}"/>',
    ]


def build_galar_linoone(c1: str, c2: str, c3: str, eye: str) -> List[str]:
    """Galarian Linoone: punk rock black/white sprinting badger + jagged star eye-mask + long hanging pink tongue."""
    return [
        f'<path d="M326,326 C386,326 426,274 446,242 C416,286 392,354 322,358 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
        f'<path d="M126,316 C126,246 216,232 346,262 C386,272 396,348 336,364 L172,368 C134,368 126,344 126,316 Z" fill="{c2}" stroke="{S}" stroke-width="10"/>',
        f'<path d="M164,274 L356,282 L374,316 L154,312 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
        f'<rect x="164" y="348" width="38" height="44" rx="16" fill="{c1}" stroke="{S}" stroke-width="7"/>',
        f'<rect x="292" y="346" width="40" height="46" rx="16" fill="{c1}" stroke="{S}" stroke-width="7"/>',
        f'<polygon points="184,196 254,142 244,212" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
        f'<polygon points="146,186 196,134 202,196" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
        f'<polygon points="82,256 146,184 234,192 252,254 196,292 124,284" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
        f'<polygon points="116,216 218,196 226,226 112,240" fill="{c1}"/>',
        f'<polygon points="142,244 176,236 168,258" fill="{c3}" stroke="{S}" stroke-width="4"/>',
        f'<polygon points="204,244 234,238 224,260" fill="{c3}" stroke="{S}" stroke-width="4"/>',
        # Iconic long punk pink tongue hanging out!
        f'<path d="M106,276 Q74,332 114,338 Q138,340 138,284 Z" fill="{eye}" stroke="{S}" stroke-width="6"/>',
        f'<circle cx="88" cy="258" r="10" fill="{S}"/>',
    ]


def build_dialga_origin(c1: str, c2: str, c3: str, eye: str) -> List[str]:
    """Dialga Origin: tall Arceus-like armored temporal steed — massive throat prism, radial dorsal ring, swept twin horns, four metallic hooves."""
    return [
        # Swept back metallic crescent halo/arc behind torso (Origin Dialga iconic wheel-like back crest)
        f'<path d="M116,256 C106,126 396,126 396,256" fill="none" stroke="{c2}" stroke-width="22" stroke-linecap="round"/>',
        f'<polygon points="108,216 74,176 132,192" fill="{c3}" stroke="{S}" stroke-width="6"/>',
        f'<polygon points="404,216 438,176 380,192" fill="{c3}" stroke="{S}" stroke-width="6"/>',
        # Four tall slender armored steed legs
        f'<path d="M192,332 L176,418 M232,336 L224,418 M280,336 L288,418 M320,332 L336,418" stroke="{c1}" stroke-width="22" stroke-linecap="round"/>',
        f'<path d="M172,406 L184,418 M220,406 L232,418 M280,406 L292,418 M328,406 L340,418" stroke="{c2}" stroke-width="14" stroke-linecap="round"/>',
        # Elevated sleek equine torso
        f'<ellipse cx="256" cy="306" rx="92" ry="56" fill="{c1}" stroke="{S}" stroke-width="10"/>',
        # Iconic huge bulky metallic throat-block & glowing hexagonal diamond core lodged in the neck
        f'<polygon points="196,216 316,216 332,292 256,332 180,292" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
        f'<polygon points="256,226 292,268 256,314 220,268" fill="{c3}" stroke="{S}" stroke-width="7"/>',
        # Swept-back horned dragon head perched atop the throat prism
        f'<polygon points="218,162 152,88 242,142" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
        f'<polygon points="294,162 360,88 270,142" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
        f'<polygon points="256,96 296,154 278,214 234,214 216,154" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
        f'<circle cx="236" cy="166" r="10" fill="{eye}"/><circle cx="276" cy="166" r="10" fill="{eye}"/>',
    ]


def build_palkia_origin(c1: str, c2: str, c3: str, eye: str) -> List[str]:
    """Palkia Origin: armless cosmic centaur steed — four white stallion legs, armored pearl pauldrons, sweeping space-halo back arch, tall crested head."""
    return [
        # Sweeping cosmic halo rings & ethereal fins arching behind shoulders
        f'<path d="M96,236 C86,116 426,116 416,236" fill="none" stroke="{c2}" stroke-width="18" stroke-linecap="round"/>',
        f'<polygon points="154,236 68,168 124,274" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
        f'<polygon points="358,236 444,168 388,274" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
        # Tall four-legged centaur lower body (distinctly equine, NO arms!)
        f'<path d="M188,332 L166,418 M232,338 L224,418 M280,338 L288,418 M324,332 L346,418" stroke="{c1}" stroke-width="22" stroke-linecap="round"/>',
        f'<ellipse cx="256" cy="316" rx="96" ry="56" fill="{c1}" stroke="{S}" stroke-width="10"/>',
        f'<line x1="176" y1="316" x2="336" y2="316" stroke="{c2}" stroke-width="12"/>',
        # Upright armless centaur upper torso + colossal glowing shoulder pearls
        f'<polygon points="204,212 308,212 292,306 220,306" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
        f'<circle cx="176" cy="236" r="40" fill="{c2}" stroke="{S}" stroke-width="9"/><circle cx="176" cy="236" r="20" fill="#fce7f3"/>',
        f'<circle cx="336" cy="236" r="40" fill="{c2}" stroke="{S}" stroke-width="9"/><circle cx="336" cy="236" r="20" fill="#fce7f3"/>',
        # Tall crested spatial dragon helm
        f'<polygon points="256,64 294,132 284,206 228,206 218,132" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
        f'<path d="M226,126 L256,92 L286,126" fill="none" stroke="{c2}" stroke-width="12" stroke-linecap="round"/>',
        f'<circle cx="236" cy="162" r="10" fill="{eye}"/><circle cx="276" cy="162" r="10" fill="{eye}"/>',
    ]


def build_thundurus_therian(c1: str, c2: str, c3: str, eye: str) -> List[str]:
    """Thundurus Therian: bipedal storm-dragon with electric orb tail and jagged shoulder spikes."""
    return [
        f'<path d="M296,356 Q416,356 426,226" fill="none" stroke="{c1}" stroke-width="20" stroke-linecap="round"/>',
        f'<circle cx="426" cy="226" r="22" fill="{c2}" stroke="{S}" stroke-width="6"/><circle cx="396" cy="316" r="18" fill="{c2}" stroke="{S}" stroke-width="6"/>',
        f'<polygon points="176,226 96,176 146,276" fill="{c1}" stroke="{S}" stroke-width="8"/><polygon points="336,226 416,176 366,276" fill="{c1}" stroke="{S}" stroke-width="8"/>',
        f'<ellipse cx="256" cy="306" rx="84" ry="92" fill="{c1}" stroke="{S}" stroke-width="10"/>',
        f'<polygon points="236,126 256,56 276,126" fill="{c2}" stroke="{S}" stroke-width="8"/>',
        f'<circle cx="256" cy="176" r="56" fill="{c1}" stroke="{S}" stroke-width="10"/>',
        f'<circle cx="232" cy="172" r="11" fill="{eye}"/><circle cx="280" cy="172" r="11" fill="{eye}"/>',
    ]


def build_kyurem_fused(mode: str, c1: str, c2: str, c3: str, eye: str) -> List[str]:
    """Kyurem Black (Zekrom right generator arm + dark overdrive) / Kyurem White (Reshiram left flare wing + blaze turbine)."""
    if mode == "black":
        return [
            f'<polygon points="154,236 58,126 88,306 184,284" fill="#1e293b" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="358,236 454,126 424,306 328,284" fill="{c3}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="306" rx="102" ry="96" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="176" cy="276" r="46" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="168" r="60" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M204,136 L256,84 L308,136" fill="none" stroke="{c2}" stroke-width="14"/>',
            f'<circle cx="232" cy="164" r="12" fill="{eye}"/><circle cx="280" cy="164" r="12" fill="{eye}"/>',
        ]
    return [
        f'<polygon points="154,236 58,126 88,306 184,284" fill="{c3}" stroke="{S}" stroke-width="10"/>',
        f'<polygon points="358,236 454,126 424,306 328,284" fill="{c2}" stroke="{S}" stroke-width="10"/>',
        f'<ellipse cx="256" cy="306" rx="102" ry="96" fill="{c1}" stroke="{S}" stroke-width="10"/>',
        f'<circle cx="336" cy="276" r="46" fill="{c2}" stroke="{S}" stroke-width="8"/>',
        f'<circle cx="256" cy="168" r="60" fill="{c1}" stroke="{S}" stroke-width="10"/>',
        f'<path d="M196,126 Q256,64 316,126" fill="none" stroke="{c2}" stroke-width="16" stroke-linecap="round"/>',
        f'<circle cx="232" cy="164" r="12" fill="{eye}"/><circle cx="280" cy="164" r="12" fill="{eye}"/>',
    ]


def build_hoopa_unbound(c1: str, c2: str, c3: str, eye: str) -> List[str]:
    """Hoopa Unbound: colossal six-armed dimensional djinn with floating golden rings and horned crown."""
    return [
        f'<circle cx="96" cy="168" r="34" fill="none" stroke="{c2}" stroke-width="12"/><circle cx="416" cy="168" r="34" fill="none" stroke="{c2}" stroke-width="12"/>',
        f'<circle cx="84" cy="284" r="34" fill="none" stroke="{c2}" stroke-width="12"/><circle cx="428" cy="284" r="34" fill="none" stroke="{c2}" stroke-width="12"/>',
        f'<ellipse cx="256" cy="306" rx="108" ry="98" fill="{c1}" stroke="{S}" stroke-width="10"/>',
        f'<circle cx="256" cy="306" r="44" fill="#0f172a" stroke="{c2}" stroke-width="10"/>',
        f'<polygon points="184,158 148,74 226,136" fill="{c3}" stroke="{S}" stroke-width="8"/><polygon points="328,158 364,74 286,136" fill="{c3}" stroke="{S}" stroke-width="8"/>',
        f'<circle cx="256" cy="176" r="62" fill="{c1}" stroke="{S}" stroke-width="10"/>',
        f'<circle cx="228" cy="172" r="14" fill="{c2}"/><circle cx="284" cy="172" r="14" fill="{c2}"/>',
    ]


def build_necrozma_fused(mode: str, c1: str, c2: str, c3: str, eye: str) -> List[str]:
    """Dusk Mane (armored lion) vs Dawn Wings (armored moon bat)."""
    if mode == "mane":
        return [
            f'<polygon points="256,64 306,136 396,126 356,204 416,264 336,296 256,336 176,296 96,264 156,204 116,126 206,136" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="316" rx="96" ry="78" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="196,148 316,148 296,236 216,236" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="232" cy="186" r="12" fill="{eye}"/><circle cx="280" cy="186" r="12" fill="{eye}"/>',
        ]
    return [
        f'<path d="M256,116 C116,116 58,246 118,356 C176,306 222,316 256,356 C290,316 336,306 394,356 C454,246 396,116 256,116 Z" fill="{c2}" stroke="{S}" stroke-width="10"/>',
        f'<polygon points="256,126 344,216 256,326 168,216" fill="{c1}" stroke="{S}" stroke-width="10"/>',
        f'<circle cx="232" cy="212" r="12" fill="{eye}"/><circle cx="280" cy="212" r="12" fill="{eye}"/>',
    ]


def build_enamorus_therian(c1: str, c2: str, c3: str, eye: str) -> List[str]:
    """Enamorus Therian: softshell love-turtle encircled by floating serpent scarf."""
    return [
        f'<ellipse cx="256" cy="296" rx="136" ry="86" fill="{c1}" stroke="{S}" stroke-width="10"/>',
        f'<ellipse cx="256" cy="276" rx="108" ry="62" fill="{c2}" stroke="{S}" stroke-width="8"/>',
        f'<circle cx="156" cy="236" r="56" fill="{c1}" stroke="{S}" stroke-width="10"/>',
        f'<circle cx="136" cy="228" r="12" fill="{eye}"/><circle cx="176" cy="228" r="12" fill="{eye}"/>',
    ]


def build_gimmighoul_chest(c1: str, c2: str, c3: str, eye: str) -> List[str]:
    """Gimmighoul Chest: ornate treasure chest overflowing with gold coins + peeking sprite antennae."""
    return [
        f'<rect x="126" y="196" width="260" height="186" rx="22" fill="{c1}" stroke="{S}" stroke-width="10"/>',
        f'<ellipse cx="256" cy="196" rx="116" ry="38" fill="{c2}" stroke="{S}" stroke-width="8"/>',
        f'<circle cx="256" cy="162" r="46" fill="{c3}" stroke="{S}" stroke-width="9"/>',
        f'<rect x="234" y="256" width="44" height="54" rx="10" fill="{c2}" stroke="{S}" stroke-width="7"/>',
        f'<circle cx="236" cy="158" r="10" fill="{eye}"/><circle cx="276" cy="158" r="10" fill="{eye}"/>',
    ]


def build_magearna_original(c1: str, c2: str, c3: str, eye: str, shiny: bool = False) -> List[str]:
    """Original Color Magearna: Poké Ball gown (red/white/gold) in Normal, Ultra Ball gown (charcoal black/yellow bands/white) in Shiny."""
    top_col = "#1e293b" if shiny else c1  # charcoal Ultra Ball top vs crimson Poké Ball top
    ultra_stripes = (
        '<path d="M188,252 L188,312 M324,252 L324,312 M188,266 Q256,242 324,266" '
        'fill="none" stroke="#facc15" stroke-width="18" stroke-linecap="round"/>'
        if shiny
        else ""
    )
    return [
        # Bunny-like golden gear ears
        f'<ellipse cx="196" cy="112" rx="22" ry="56" transform="rotate(-18 196 112)" fill="{c2}" stroke="{S}" stroke-width="8"/>',
        f'<ellipse cx="316" cy="112" rx="22" ry="56" transform="rotate(18 316 112)" fill="{c2}" stroke="{S}" stroke-width="8"/>',
        # Spherical Poké Ball / Ultra Ball dress: bottom white half + top red/charcoal half
        f'<circle cx="256" cy="316" r="98" fill="{c3}" stroke="{S}" stroke-width="10"/>',
        f'<path d="M158,316 A98,98 0 0,1 354,316 Z" fill="{top_col}" stroke="{S}" stroke-width="8"/>',
        ultra_stripes,
        f'<line x1="158" y1="316" x2="354" y2="316" stroke="{S}" stroke-width="16"/>',
        f'<circle cx="256" cy="316" r="24" fill="{c2}" stroke="{S}" stroke-width="7"/>',
        f'<circle cx="256" cy="316" r="10" fill="{c3}"/>',
        # Head & golden gear collar
        f'<circle cx="256" cy="176" r="56" fill="{top_col}" stroke="{S}" stroke-width="9"/>',
        f'<ellipse cx="256" cy="184" rx="44" ry="34" fill="{c3}"/>',
        f'<circle cx="232" cy="178" r="12" fill="{eye}"/><circle cx="280" cy="178" r="12" fill="{eye}"/>',
    ]


def build_form_silhouette(form_id: str, c1: str, c2: str, c3: str, eye: str, shiny: bool = False) -> List[str] | None:
    """Returns a complete replacement body SVG list for forms that have unique anatomy/glyphs, or None to use base."""
    if form_id == "f-801-vetusto":
        return [x for x in build_magearna_original(c1, c2, c3, eye, shiny=shiny) if x]
    if form_id == "f-263-galar":
        return build_galar_zigzagoon(c1, c2, c3, eye)
    if form_id == "f-264-galar":
        return build_galar_linoone(c1, c2, c3, eye)
    if form_id == "f-483-origen":
        return build_dialga_origin(c1, c2, c3, eye)
    if form_id == "f-484-origen":
        return build_palkia_origin(c1, c2, c3, eye)
    if form_id == "f-642-totem":
        return build_thundurus_therian(c1, c2, c3, eye)
    if form_id == "f-646-negro":
        return build_kyurem_fused("black", c1, c2, c3, eye)
    if form_id == "f-646-blanco":
        return build_kyurem_fused("white", c1, c2, c3, eye)
    if form_id == "f-720-desatado":
        return build_hoopa_unbound(c1, c2, c3, eye)
    if form_id == "f-800-melena":
        return build_necrozma_fused("mane", c1, c2, c3, eye)
    if form_id == "f-800-alas":
        return build_necrozma_fused("wings", c1, c2, c3, eye)
    if form_id == "f-905-totem":
        return build_enamorus_therian(c1, c2, c3, eye)
    if form_id == "f-999-cofre":
        return build_gimmighoul_chest(c1, c2, c3, eye)
    if form_id.startswith("f-201-"):
        return build_unown_glyph(form_id[6:], c1, c2, c3, eye)
    if form_id == "f-386-ataque":
        return build_deoxys_attack(c1, c2, c3, eye)
    if form_id == "f-386-defensa":
        return build_deoxys_defense(c1, c2, c3, eye)
    if form_id == "f-386-velocidad":
        return build_deoxys_speed(c1, c2, c3, eye)
    if form_id == "f-351-sol":
        return build_castform_sun(c1, c2, c3, eye)
    if form_id == "f-351-lluvia":
        return build_castform_rain(c1, c2, c3, eye)
    if form_id == "f-351-hielo":
        return build_castform_hail(c1, c2, c3, eye)
    if form_id == "f-421-soleado":
        return build_cherrim_sunshine(c1, c2, c3, eye)
    if form_id == "f-479-calor":
        return build_rotom_appliance("heat", c1, c2, c3, eye)
    if form_id == "f-479-lavado":
        return build_rotom_appliance("wash", c1, c2, c3, eye)
    if form_id == "f-479-frio":
        return build_rotom_appliance("frost", c1, c2, c3, eye)
    if form_id == "f-479-ventilador":
        return build_rotom_appliance("fan", c1, c2, c3, eye)
    if form_id == "f-479-corte":
        return build_rotom_appliance("mow", c1, c2, c3, eye)
    if form_id == "f-487-origen":
        return build_giratina_origin(c1, c2, c3, eye)
    if form_id == "f-492-cielo":
        return build_shaymin_sky(c1, c2, c3, eye)
    if form_id == "f-641-totem":
        return build_therian_bird(c1, c2, c3, eye)
    if form_id == "f-645-totem":
        return build_therian_beast(c1, c2, c3, eye)
    if form_id.startswith("f-666-"):
        return build_vivillon_pattern(form_id[6:], c1, c2, c3, eye, shiny=shiny)
    if form_id.startswith("f-869-"):
        rest = form_id[6:]
        for sweet in ALCREMIE_SWEET_COLORS:
            if rest.endswith(f"-{sweet}"):
                cream = rest[: -(len(sweet) + 1)]
                return build_alcremie_variant(cream, sweet, c1, c2, c3, eye, shiny=shiny)
    return None
