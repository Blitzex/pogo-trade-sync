"""
High-craft v4.3 cel-shaded SVG upgrades for ALL 60 Paldea A Pokémon (#906–#965):

  #906 Sprigatito, #907 Floragato, #908 Meowscarada, #909 Fuecoco, #910 Crocalor,
  #911 Skeledirge, #912 Quaxly, #913 Quaxwell, #914 Quaquaval, #915 Lechonk,
  #916 Oinkologne, #917 Tarountula, #918 Spidops, #919 Nymble, #920 Lokix,
  #921 Pawmi, #922 Pawmo, #923 Pawmot, #924 Tandemaus, #925 Maushold,
  #926 Fidough, #927 Dachsbun, #928 Smoliv, #929 Dolliv, #930 Arboliva,
  #931 Squawkabilly, #932 Nacli, #933 Naclstack, #934 Garganacl, #935 Charcadet,
  #936 Armarouge, #937 Ceruledge, #938 Tadbulb, #939 Bellibolt, #940 Wattrel,
  #941 Kilowattrel, #942 Maschiff, #943 Mabosstiff, #944 Shroodle, #945 Grafaiai,
  #946 Bramblin, #947 Brambleghast, #948 Toedscool, #949 Toedscruel, #950 Klawf,
  #951 Capsakid, #952 Scovillain, #953 Rellor, #954 Rabsca, #955 Flittle,
  #956 Espathra, #957 Tinkatink, #958 Tinkatuff, #959 Tinkaton, #960 Wiglett,
  #961 Wugtrio, #962 Bombirdier, #963 Finizen, #964 Palafin, #965 Varoom.

Every species satisfies SVG_QUALITY_RULES.md: >= 16 anatomical primitives,
>= 5 curved paths/polygons, cel-shading shadows + specular highlights,
expressive species-accurate eyes, and verified authentic Normal & Shiny palettes.
"""
from __future__ import annotations

from typing import Dict, List
from v4_batches.svg_primitives import OUTLINE, cel_highlight, cel_shadow, cute_eyes, fierce_eyes, dot_eyes

# Verified authentic Normal ("np") and Shiny ("sp") 5-tuples: (bg, c1, c2, c3, eye)
V43_PALETTE_OVERRIDES_PALDEA_A: Dict[int, dict] = {
    906: {"curated": True, "np": ("#1b3822", "#a7f3bc", "#22c55e", "#f472b6", "#db2777"), "sp": ("#143834", "#99f6e4", "#0d9488", "#c084fc", "#7e22ce")},
    907: {"curated": True, "np": ("#193820", "#a7f3bc", "#15803d", "#ec4899", "#db2777"), "sp": ("#143634", "#99f6e4", "#0f766e", "#a855f7", "#7e22ce")},
    908: {"curated": True, "np": ("#183620", "#bbf7d0", "#166534", "#ec4899", "#dc2626"), "sp": ("#143236", "#a7f3d0", "#134e4a", "#a855f7", "#9333ea")},
    909: {"curated": True, "np": ("#3d1c1c", "#ef4444", "#fef3c7", "#facc15", "#1e293b"), "sp": ("#3d1e32", "#ec4899", "#fef3c7", "#facc15", "#1e293b")},
    910: {"curated": True, "np": ("#3d1e18", "#ea580c", "#facc15", "#fef9c3", "#1e293b"), "sp": ("#3d1e32", "#ec4899", "#facc15", "#fef9c3", "#1e293b")},
    911: {"curated": True, "np": ("#3d1a1c", "#dc2626", "#f8fafc", "#f97316", "#facc15"), "sp": ("#3d1a32", "#db2777", "#f8fafc", "#f97316", "#facc15")},
    912: {"curated": True, "np": ("#162f45", "#f8fafc", "#38bdf8", "#facc15", "#1d4ed8"), "sp": ("#163838", "#f8fafc", "#5eead4", "#facc15", "#0f766e")},
    913: {"curated": True, "np": ("#162c45", "#f8fafc", "#2563eb", "#38bdf8", "#facc15"), "sp": ("#163838", "#f8fafc", "#2dd4bf", "#99f6e4", "#facc15")},
    914: {"curated": True, "np": ("#162645", "#2563eb", "#dc2626", "#38bdf8", "#facc15"), "sp": ("#163838", "#14b8a6", "#f472b6", "#5eead4", "#facc15")},
    915: {"curated": True, "np": ("#242228", "#475569", "#f472b6", "#facc15", "#1e293b"), "sp": ("#3d2232", "#f472b6", "#fbcfe8", "#facc15", "#1e293b")},
    916: {"curated": True, "np": ("#22202a", "#334155", "#f472b6", "#facc15", "#1e293b"), "sp": ("#3d2032", "#f472b6", "#fbcfe8", "#fef08a", "#1e293b")},
    917: {"curated": True, "np": ("#263022", "#f8fafc", "#84cc16", "#fde047", "#1e293b"), "sp": ("#3d1c22", "#dc2626", "#475569", "#f8fafc", "#1e293b")},
    918: {"curated": True, "np": ("#1f381c", "#65a30d", "#fef08a", "#15803d", "#ef4444"), "sp": ("#3d1c26", "#be123c", "#fecdd3", "#334155", "#38bdf8")},
    919: {"curated": True, "np": ("#222630", "#475569", "#94a3b8", "#84cc16", "#facc15"), "sp": ("#383016", "#ca8a04", "#fde68a", "#a3a635", "#f97316")},
    920: {"curated": True, "np": ("#1e2028", "#1e293b", "#475569", "#dc2626", "#f97316"), "sp": ("#333018", "#a19432", "#6b6324", "#ea580c", "#fde047")},
    921: {"curated": True, "np": ("#3d2616", "#f97316", "#fef3c7", "#facc15", "#1e293b"), "sp": ("#3d2030", "#fb7185", "#fef3c7", "#facc15", "#1e293b")},
    922: {"curated": True, "np": ("#3d2416", "#fb923c", "#fef3c7", "#facc15", "#1e293b"), "sp": ("#3d2030", "#f43f5e", "#fef3c7", "#facc15", "#1e293b")},
    923: {"curated": True, "np": ("#3d2416", "#f97316", "#fef3c7", "#facc15", "#1e293b"), "sp": ("#3d1e30", "#f43f5e", "#fef3c7", "#facc15", "#1e293b")},
    924: {"curated": True, "np": ("#2a2c34", "#f8fafc", "#bae6fd", "#f9a8d4", "#1e293b"), "sp": ("#383024", "#f8fafc", "#fde68a", "#f9a8d4", "#1e293b")},
    925: {"curated": True, "np": ("#2a2c34", "#f8fafc", "#bae6fd", "#f9a8d4", "#1e293b"), "sp": ("#383024", "#f8fafc", "#fde68a", "#f9a8d4", "#1e293b")},
    926: {"curated": True, "np": ("#3a3018", "#fef08a", "#fde68a", "#eab308", "#1e293b"), "sp": ("#382618", "#d98a42", "#f6d5a8", "#b45309", "#1e293b")},
    927: {"curated": True, "np": ("#382418", "#d97706", "#fef3c7", "#f59e0b", "#1e293b"), "sp": ("#301e14", "#8c4a27", "#e6c39c", "#b45309", "#1e293b")},
    928: {"curated": True, "np": ("#22381c", "#a3e635", "#22c55e", "#facc15", "#1e293b"), "sp": ("#242824", "#a3e635", "#16a34a", "#1e293b", "#1e293b")},
    929: {"curated": True, "np": ("#20381c", "#86efac", "#22c55e", "#fde047", "#15803d"), "sp": ("#222826", "#86efac", "#16a34a", "#1e293b", "#1e293b")},
    930: {"curated": True, "np": ("#1c3820", "#4ade80", "#f0fdf4", "#15803d", "#dc2626"), "sp": ("#222628", "#4ade80", "#f0fdf4", "#1e293b", "#dc2626")},
    931: {"curated": True, "np": ("#1c3820", "#22c55e", "#334155", "#facc15", "#f8fafc"), "sp": ("#223824", "#4ade80", "#f9a8d4", "#fbcfe8", "#f8fafc")},
    932: {"curated": True, "np": ("#332a24", "#a8794b", "#f8fafc", "#d6d3d1", "#f97316"), "sp": ("#382a1c", "#b47b3a", "#fde68a", "#d97706", "#f97316")},
    933: {"curated": True, "np": ("#332a24", "#a8794b", "#f8fafc", "#d6d3d1", "#f97316"), "sp": ("#382a1c", "#b47b3a", "#fde68a", "#d97706", "#f97316")},
    934: {"curated": True, "np": ("#332a24", "#a8794b", "#f8fafc", "#d6d3d1", "#f97316"), "sp": ("#382a1c", "#b47b3a", "#fde047", "#d97706", "#f97316")},
    935: {"curated": True, "np": ("#3d1c1c", "#dc2626", "#1e293b", "#f97316", "#facc15"), "sp": ("#1c243d", "#dc2626", "#1e293b", "#38bdf8", "#38bdf8")},
    936: {"curated": True, "np": ("#3d2016", "#dc2626", "#facc15", "#f97316", "#f59e0b"), "sp": ("#1c263d", "#dc2626", "#facc15", "#38bdf8", "#38bdf8")},
    937: {"curated": True, "np": ("#241c40", "#1e1b4b", "#9333ea", "#60a5fa", "#fde047"), "sp": ("#381c2e", "#1e1b4b", "#9333ea", "#ef4444", "#ef4444")},
    938: {"curated": True, "np": ("#3a3114", "#facc15", "#fef9c3", "#475569", "#1e293b"), "sp": ("#3d2216", "#f97316", "#fef08a", "#7c2d12", "#1e293b")},
    939: {"curated": True, "np": ("#143828", "#10b981", "#f59e0b", "#f8fafc", "#1e293b"), "sp": ("#3a3114", "#eab308", "#ef4444", "#f8fafc", "#1e293b")},
    940: {"curated": True, "np": ("#24262e", "#1e293b", "#facc15", "#f8fafc", "#f97316"), "sp": ("#36241e", "#78350f", "#facc15", "#f8fafc", "#f97316")},
    941: {"curated": True, "np": ("#24262e", "#1e293b", "#facc15", "#f8fafc", "#f97316"), "sp": ("#38221a", "#9a3412", "#facc15", "#f8fafc", "#f97316")},
    942: {"curated": True, "np": ("#36261c", "#b87454", "#1e293b", "#facc15", "#f8fafc"), "sp": ("#2c203d", "#8b6fa8", "#1e293b", "#64748b", "#f8fafc")},
    943: {"curated": True, "np": ("#24242c", "#475569", "#f8fafc", "#1e293b", "#dc2626"), "sp": ("#2b1e3d", "#6b21a8", "#f8fafc", "#312e81", "#dc2626")},
    944: {"curated": True, "np": ("#262632", "#475569", "#86efac", "#a855f7", "#facc15"), "sp": ("#2e2238", "#64748b", "#e9d5ff", "#ec4899", "#facc15")},
    945: {"curated": True, "np": ("#242430", "#334155", "#22c55e", "#ec4899", "#facc15"), "sp": ("#332428", "#64748b", "#f97316", "#f43f5e", "#facc15")},
    946: {"curated": True, "np": ("#33261c", "#9a5b32", "#d4a359", "#facc15", "#1e293b"), "sp": ("#36342a", "#cbd5e1", "#a8986b", "#facc15", "#1e293b")},
    947: {"curated": True, "np": ("#33261c", "#8c4a24", "#e2a65c", "#facc15", "#ef4444"), "sp": ("#36342c", "#e2e8f0", "#b8a878", "#facc15", "#ef4444")},
    948: {"curated": True, "np": ("#36281e", "#eab393", "#334155", "#f8fafc", "#1e293b"), "sp": ("#342c38", "#f8fafc", "#7e22ce", "#fbcfe8", "#1e293b")},
    949: {"curated": True, "np": ("#2e2c20", "#1e293b", "#eae24d", "#f472b6", "#facc15"), "sp": ("#3d1e34", "#1e293b", "#ec4899", "#f8fafc", "#facc15")},
    950: {"curated": True, "np": ("#3d2216", "#f97316", "#fef3c7", "#dc2626", "#1e293b"), "sp": ("#162f45", "#38bdf8", "#fef3c7", "#0284c7", "#1e293b")},
    951: {"curated": True, "np": ("#1f381c", "#4ade80", "#16a34a", "#facc15", "#1e293b"), "sp": ("#363618", "#e2de5c", "#84cc16", "#f97316", "#1e293b")},
    952: {"curated": True, "np": ("#381c1c", "#dc2626", "#22c55e", "#15803d", "#facc15"), "sp": ("#1c2a3d", "#dc2626", "#22c55e", "#2563eb", "#facc15")},
    953: {"curated": True, "np": ("#36261a", "#78350f", "#b45309", "#facc15", "#1e293b"), "sp": ("#3a3014", "#ca8a04", "#facc15", "#fef08a", "#1e293b")},
    954: {"curated": True, "np": ("#2e1e40", "#9333ea", "#cbd5e1", "#ec4899", "#38bdf8"), "sp": ("#3d241c", "#a855f7", "#facc15", "#dc2626", "#38bdf8")},
    955: {"curated": True, "np": ("#3a3114", "#fef08a", "#f472b6", "#d97706", "#1e293b"), "sp": ("#1c3824", "#fef08a", "#4ade80", "#654e47", "#1e293b")},
    956: {"curated": True, "np": ("#3a3014", "#facc15", "#fef08a", "#a855f7", "#1e293b"), "sp": ("#33241c", "#78584e", "#c2a486", "#a855f7", "#1e293b")},
    957: {"curated": True, "np": ("#3d2434", "#f472b6", "#94a3b8", "#fbcfe8", "#1e293b"), "sp": ("#382622", "#f472b6", "#a86754", "#fbcfe8", "#1e293b")},
    958: {"curated": True, "np": ("#3d2234", "#f472b6", "#94a3b8", "#e2e8f0", "#1e293b"), "sp": ("#382420", "#f472b6", "#b45309", "#d99074", "#1e293b")},
    959: {"curated": True, "np": ("#3d2034", "#f472b6", "#94a3b8", "#cbd5e1", "#1e293b"), "sp": ("#38221e", "#f472b6", "#a85838", "#d99074", "#1e293b")},
    960: {"curated": True, "np": ("#2a2c34", "#f8fafc", "#f472b6", "#64748b", "#1e293b"), "sp": ("#3a3114", "#facc15", "#6366f1", "#64748b", "#1e293b")},
    961: {"curated": True, "np": ("#3d1c22", "#ef4444", "#f8fafc", "#475569", "#1e293b"), "sp": ("#162a45", "#3b82f6", "#facc15", "#475569", "#1e293b")},
    962: {"curated": True, "np": ("#262832", "#f8fafc", "#1e293b", "#dc2626", "#38bdf8"), "sp": ("#262832", "#f8fafc", "#334155", "#64748b", "#38bdf8")},
    963: {"curated": True, "np": ("#162f45", "#38bdf8", "#f8fafc", "#7dd3fc", "#1e293b"), "sp": ("#2b1e42", "#8b5cf6", "#f8fafc", "#c4b5fd", "#1e293b")},
    964: {"curated": True, "np": ("#162a45", "#2563eb", "#f8fafc", "#ec4899", "#38bdf8"), "sp": ("#281c45", "#7c3aed", "#f8fafc", "#ec4899", "#facc15")},
    965: {"curated": True, "np": ("#242834", "#cbd5e1", "#334155", "#facc15", "#38bdf8"), "sp": ("#3a3014", "#facc15", "#334155", "#fef08a", "#38bdf8")},
}


def build_v43_paldea_a_body(dex: int, c1: str, c2: str, c3: str, eye: str) -> List[str] | None:
    S = OUTLINE
    s: List[str] = []

    if dex == 906:  # Sprigatito: mint grass kitten + big pointed notched ears + leafy 4-point mask + fluffy collar + leaf tail
        s += [
            # Curled leafy cat tail behind right
            f'<path d="M312,344 C370,336 404,284 388,244 C374,224 344,242 350,276 C356,300 336,318 308,320 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M388,244 C406,220 426,232 414,258 C402,272 386,264 388,244 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Four petite kitten paws
            f'<ellipse cx="204" cy="392" rx="22" ry="16" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="244" cy="396" rx="20" ry="15" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="288" cy="394" rx="22" ry="16" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            # Seated kitten torso
            f'<path d="M196,294 C188,342 194,386 256,388 C318,386 326,340 314,294 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_shadow("M310,302 C318,346 298,382 256,386 C288,376 302,344 302,304 Z", 0.16),
            # Fluffy leaf neck ruff collar
            f'<path d="M198,274 L214,316 L238,298 L256,326 L274,298 L298,316 L314,274 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Large pointed cat ears with inner ear blush
            f'<path d="M180,178 L130,86 L224,134 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="180,164 148,106 208,136" fill="{c3}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<path d="M332,178 L382,86 L288,134 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="332,164 364,106 304,136" fill="{c3}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            # Kitten head + cheek fur tufts
            f'<path d="M168,202 C164,144 206,120 256,120 C306,120 348,144 344,202 C356,220 346,244 324,252 C304,274 282,282 256,282 C230,282 208,274 188,252 C166,244 156,220 168,202 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_highlight(224, 144, 28, 12, -18, 0.30),
            # Signature dark-green leaf clover mask around eyes
            f'<path d="M256,144 C268,166 286,184 316,192 C292,216 276,226 256,214 C236,226 220,216 196,192 C226,184 244,166 256,144 Z" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            # Expressive pink/purple anime cat eyes + tiny pink nose + cute W smile
            *cute_eyes(216, 296, 206, r=14.5, iris=eye, sclera="#ffffff"),
            f'<polygon points="256,226 248,218 264,218" fill="{c3}" stroke="{S}" stroke-width="3.5" stroke-linejoin="round"/>',
            f'<path d="M238,242 Q247,252 256,242 Q265,252 274,242" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 907:  # Floragato: agile bipedal rogue cat + dramatic leaf poncho + dangling flower-bud yo-yo
        s += [
            # Sleek curled tail behind left
            f'<path d="M214,344 C150,348 118,302 134,264 C146,242 170,258 164,288 C160,308 184,322 214,322 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Agile legs & dark-green furred boots
            f'<path d="M214,334 L198,412 L236,412 L244,344 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M268,344 L276,412 L314,412 L298,334 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Slender pale torso
            f'<path d="M212,268 L206,350 Q256,368 306,350 L300,268 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Dramatic jagged emerald leaf poncho cape
            f'<path d="M180,236 L142,302 L198,292 L222,324 L256,294 L290,324 L314,292 L370,302 L332,236 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            cel_shadow("M324,246 L362,298 L314,292 L290,318 L272,294 L322,262 Z", 0.20),
            # Outstretched right arm swinging its signature vine yo-yo!
            f'<path d="M308,266 L366,246 L378,266 L316,288 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M374,258 Q404,294 388,340" fill="none" stroke="{c2}" stroke-width="6.5" stroke-linecap="round"/>',
            f'<circle cx="384" cy="356" r="24" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<path d="M366,344 L384,330 L402,344 L384,358 Z" fill="{c2}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            cel_highlight(376, 350, 7, 4, -20, 0.35),
            # Pointed rogue cat ears
            f'<path d="M196,158 L156,74 L236,120 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="198,146 172,94 224,122" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<path d="M316,158 L356,74 L276,120 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="314,146 340,94 288,122" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            # Head + cheek fur tufts + green face mask
            f'<path d="M186,184 C182,134 214,112 256,112 C298,112 330,134 326,184 C338,198 326,222 308,228 C292,248 274,254 256,254 C238,254 220,248 204,228 C186,222 174,198 186,184 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M256,126 L296,174 L256,192 L216,174 Z" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            cel_highlight(232, 134, 22, 10, -20, 0.28),
            *fierce_eyes(222, 290, 188, w=28, h=17, iris=eye, sclera="#ffffff"),
            f'<path d="M242,224 Q256,236 270,224" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 908:  # Meowscarada: tall masked magician feline + long flared cape + floating 4-petal flower bomb!
        s += [
            # Flowing dark-green magician twin-tail cape sweeping behind
            f'<path d="M210,240 L120,398 L194,378 L216,408 L256,368 L296,408 L318,378 L392,398 L302,240 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_shadow("M296,252 L380,392 L318,378 L296,404 L274,368 L292,262 Z", 0.22),
            # Tall slender pale-mint legs & dark-green thighs
            f'<path d="M222,318 L212,416 L242,416 L248,324 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M264,324 L270,416 L300,416 L290,318 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Sleek magician torso + dramatic pink/purple flower scarf collar
            f'<path d="M218,236 L214,328 Q256,342 298,328 L294,236 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M204,234 L256,274 L308,234 L288,284 L256,262 L224,284 Z" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Outstretched magician arms
            f'<path d="M214,254 L154,228 L162,250 L218,274 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M298,254 L358,218 L366,240 L296,274 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Iconic FLOATING 4-petal flower bomb hovering above right hand!
            f'<g transform="translate(384 174)">'
            f'<ellipse cx="0" cy="-24" rx="14" ry="22" fill="{c3}" stroke="{S}" stroke-width="5.5"/>'
            f'<ellipse cx="0" cy="24" rx="14" ry="22" fill="{c3}" stroke="{S}" stroke-width="5.5"/>'
            f'<ellipse cx="-24" cy="0" rx="22" ry="14" fill="{c3}" stroke="{S}" stroke-width="5.5"/>'
            f'<ellipse cx="24" cy="0" rx="22" ry="14" fill="{c3}" stroke="{S}" stroke-width="5.5"/>'
            f'<circle cx="0" cy="0" r="11" fill="#fde047" stroke="{S}" stroke-width="4.5"/>'
            f'</g>',
            # Tall pointed masquerade ears
            f'<path d="M202,148 L166,64 L240,114 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M310,148 L346,64 L272,114 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Sculpted head + iconic dark masquerade domino mask
            f'<path d="M192,174 C190,126 220,106 256,106 C292,106 322,126 320,174 C318,216 290,242 256,242 C222,242 194,216 192,174 Z" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M188,164 L224,148 L256,168 L288,148 L324,164 L312,202 L276,198 L256,210 L236,198 L200,202 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            cel_highlight(236, 126, 20, 9, -20, 0.28),
            *fierce_eyes(224, 288, 178, w=28, h=15, iris=eye, sclera="#fef08a"),
            f'<path d="M242,218 Q256,228 270,218" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 909:  # Fuecoco: chubby round apple-croc + huge grinning jaw + yellow head cowlick + square chest scale
        s += [
            # Stubby upturned croc tail behind right
            f'<path d="M318,332 C376,336 404,296 382,272 C364,264 344,290 318,298 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<rect x="352" y="286" width="16" height="14" rx="3" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            # Chunky baby dino feet
            f'<ellipse cx="204" cy="396" rx="32" ry="20" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="304" cy="396" rx="32" ry="20" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            # Plump pear/apple croc body
            f'<path d="M174,230 C160,304 176,388 256,390 C336,388 352,304 338,230 C328,154 294,132 256,132 C218,132 184,154 174,230 Z" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_shadow("M334,232 C346,304 328,382 256,388 C298,376 322,324 324,238 Z", 0.18),
            # Iconic yellow two-pronged flame cowlick on top of head!
            f'<path d="M236,136 C214,94 236,70 256,106 C272,68 304,88 278,136 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Cream skull/apple-slice face mask & belly
            f'<path d="M188,204 C188,162 222,150 256,164 C290,150 324,162 324,204 C328,256 302,296 256,296 C210,296 184,256 188,204 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="336" rx="54" ry="44" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            # Iconic yellow square belly scale!
            f'<rect x="234" y="316" width="44" height="36" rx="6" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            # Cute stubby arms
            f'<path d="M174,294 C144,302 140,330 166,336 L186,326 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M338,294 C368,302 372,330 346,336 L326,326 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Huge cheerful open croc grin with two little square teeth!
            f'<path d="M204,236 Q256,288 308,236 Q256,248 204,236 Z" fill="#991b1b" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<rect x="232" y="242" width="16" height="14" rx="2" fill="#ffffff" stroke="{S}" stroke-width="3.5"/>',
            f'<rect x="264" y="242" width="16" height="14" rx="2" fill="#ffffff" stroke="{S}" stroke-width="3.5"/>',
            cel_highlight(224, 174, 24, 11, -18, 0.30),
            *cute_eyes(214, 298, 200, r=13.5, iris=eye, sclera="#ffffff"),
        ]
        return s

    if dex == 910:  # Crocalor: stocky fire croc wearing blazing yellow flame-sombrero with cream fire-egg on top!
        s += [
            # Chunky jagged tail behind right
            f'<path d="M324,336 C384,344 416,294 396,262 C372,256 352,292 322,302 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="354,284 374,264 382,292" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            # Sturdy bipedal legs
            f'<path d="M188,354 L178,412 L232,412 L236,362 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M276,362 L280,412 L334,412 L324,354 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Stocky croc body + cream belly & square chest plates
            f'<ellipse cx="256" cy="316" rx="84" ry="74" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<ellipse cx="256" cy="330" rx="56" ry="52" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            f'<rect x="234" y="302" width="44" height="24" rx="4" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<rect x="238" y="334" width="36" height="22" rx="4" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            cel_shadow("M336,288 C344,338 314,382 256,388 C298,376 322,340 326,290 Z", 0.18),
            # Short muscular arms
            f'<path d="M174,288 C138,292 134,328 164,336 L186,320 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M338,288 C374,292 378,328 348,336 L326,320 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Croc head with wide snout
            f'<path d="M182,216 C182,162 214,148 256,148 C298,148 330,162 330,216 C334,258 302,282 256,282 C210,282 178,258 182,216 Z" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M196,216 Q256,192 316,216 Q312,268 256,274 Q200,268 196,216 Z" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            # Iconic BLAZING YELLOW FLAME SOMBRERO NEST on head + glowing fire egg!
            f'<path d="M138,162 C164,132 210,122 256,122 C302,122 348,132 374,162 C346,180 302,186 256,186 C210,186 166,180 138,162 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M178,144 L166,104 L208,128 L236,86 L256,118 L276,86 L304,128 L346,104 L334,144 Z" fill="#f97316" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="116" rx="34" ry="42" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            cel_highlight(244, 98, 12, 7, -22, 0.40),
            # Happy toothy grin & eyes
            *cute_eyes(218, 294, 212, r=12.5, iris=eye, sclera="#ffffff"),
            f'<path d="M210,244 Q256,266 302,244" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
            f'<polygon points="228,248 238,262 248,250" fill="#ffffff" stroke="{S}" stroke-width="3.5"/>',
            f'<polygon points="264,250 274,262 284,248" fill="#ffffff" stroke="{S}" stroke-width="3.5"/>',
        ]
        return s

    if dex == 911:  # Skeledirge: Día de los Muertos fire crocodile + white calavera skull jaw + blazing mane + FIRE BIRD on snout!
        s += [
            # Long powerful patterned croc tail sweeping back right
            f'<path d="M310,334 C382,344 438,296 426,252 C402,244 374,284 316,294 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="348,284 364,262 378,286" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<polygon points="384,272 400,248 412,272" fill="{c3}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            # Heavy quadrupedal croc legs
            f'<path d="M168,354 L154,414 L208,414 L216,360 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M294,360 L302,414 L356,414 L344,354 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Broad low-slung crocodile body with decorative calavera stripes
            f'<path d="M162,286 C158,354 198,388 264,388 C332,388 366,350 356,286 C348,238 308,220 258,220 C208,220 166,240 162,286 Z" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M188,334 Q256,374 328,334 L318,368 Q256,390 198,368 Z" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            f'<rect x="220" y="316" width="22" height="18" rx="3" fill="{eye}" stroke="{S}" stroke-width="3.5"/>',
            f'<rect x="272" y="316" width="22" height="18" rx="3" fill="{eye}" stroke="{S}" stroke-width="3.5"/>',
            cel_shadow("M346,272 C360,324 334,376 266,386 C312,374 338,332 338,278 Z", 0.20),
            # Blazing orange ghost-flame mane flaring out from both cheeks!
            f'<path d="M166,216 C112,204 94,162 126,136 C138,162 162,158 178,176 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M342,216 C396,204 414,162 382,136 C370,162 346,158 330,176 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Stark white skull/calavera armored crocodile head & snout!
            f'<path d="M166,222 C164,154 202,132 254,132 C306,132 344,154 342,222 C340,264 304,284 254,284 C204,284 168,264 166,222 Z" fill="{c2}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M186,154 Q254,138 322,154 L310,184 Q254,174 198,184 Z" fill="{c1}" stroke="{S}" stroke-width="5.5"/>',
            # Bold jagged skull teeth grin
            f'<path d="M196,244 L214,264 L232,246 L254,268 L276,246 L294,264 L312,244" fill="none" stroke="{S}" stroke-width="6.5" stroke-linejoin="round" stroke-linecap="round"/>',
            # Fierce glowing eyes
            *fierce_eyes(214, 294, 206, w=32, h=18, iris=eye, sclera="#1e293b"),
            # ICONIC GLOWING FIRE-BIRD perched right atop Skeledirge's snout/forehead!
            f'<path d="M226,118 C218,86 248,68 272,82 C292,72 308,94 288,118 C274,132 238,132 226,118 Z" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<polygon points="286,98 308,92 292,108" fill="{eye}" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            f'<circle cx="270" cy="96" r="4.5" fill="{S}"/>',
            cel_highlight(248, 92, 12, 6, -20, 0.36),
        ]
        return s

    if dex == 912:  # Quaxly: snow-white duckling + glossy sky-blue/aqua swept pompadour + golden bill & webbed feet
        s += [
            # Cute tail feathers peeking left
            f'<polygon points="184,334 134,316 154,352 138,368 192,366" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Flat golden-yellow webbed duckling feet
            f'<path d="M202,382 L176,412 L238,412 L232,382 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M280,382 L274,412 L336,412 L310,382 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Plump white duckling body
            f'<ellipse cx="256" cy="322" rx="68" ry="68" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_shadow("M320,296 C326,342 298,384 256,388 C292,376 310,344 312,298 Z", 0.14),
            # Neat folded wings
            f'<path d="M188,284 C150,294 148,342 184,356 L204,334 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M324,284 C362,294 364,342 328,356 L308,334 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Round white duckling head
            f'<circle cx="256" cy="208" r="68" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            # Iconic GLOSSY COIFFED POMPADOUR SAILOR CREST!
            f'<path d="M186,184 C178,118 228,74 304,88 C346,96 364,132 342,166 C322,188 282,172 254,174 C224,176 202,192 186,184 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M214,136 Q268,112 322,134" fill="none" stroke="#ffffff" stroke-width="6" opacity="0.45" stroke-linecap="round"/>',
            f'<path d="M204,158 Q256,144 310,156" fill="none" stroke="{S}" stroke-width="4.5" opacity="0.35" stroke-linecap="round"/>',
            # Expressive confident duckling eyes with long eyelashes
            *cute_eyes(224, 288, 212, r=13.0, iris=eye, sclera="#ffffff"),
            f'<path d="M204,196 L216,200 M308,196 L296,200" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
            # Rounded yellow duck bill
            f'<path d="M222,238 Q256,222 290,238 Q292,262 256,266 Q220,262 222,238 Z" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M230,248 Q256,256 282,248" fill="none" stroke="{S}" stroke-width="4" stroke-linecap="round"/>',
        ]
        return s

    if dex == 913:  # Quaxwell: sleek dancer duck + sweeping parted blue/aqua hair + long blue dancer legs
        s += [
            # Flared blue-and-cyan tail plume sweeping right
            f'<path d="M294,324 C362,334 402,286 382,250 C362,244 344,274 298,288 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M326,304 C368,308 394,278 384,256" fill="none" stroke="{c3}" stroke-width="7" stroke-linecap="round"/>',
            # Long sleek dancer legs (one poised!)
            f'<path d="M224,332 L212,418 L244,418 L248,338 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M266,338 L292,388 L332,374 L320,398 L280,408 L254,352 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Slender white torso + blue sash waist
            f'<path d="M214,244 C206,294 214,344 256,348 C298,344 306,294 298,244 Z" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M212,308 Q256,326 300,308 L296,338 Q256,352 216,338 Z" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            # Expressive dancer wings extended gracefully
            f'<path d="M214,256 C158,236 126,262 146,294 C166,306 196,298 214,284 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M298,256 C352,226 384,248 366,282 C348,298 316,296 298,284 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Slender neck & sculpted head
            f'<circle cx="256" cy="186" r="56" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            # Sweeping parted blue hair crest with bright cyan highlights!
            f'<path d="M196,174 C180,114 216,74 260,82 C296,72 346,98 336,162 C320,174 302,158 292,146 C268,158 232,158 196,174 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M216,134 Q256,108 308,132" fill="none" stroke="{c3}" stroke-width="9" stroke-linecap="round"/>',
            cel_highlight(244, 110, 20, 8, -18, 0.35),
            *fierce_eyes(228, 284, 188, w=26, h=15, iris=c2, sclera="#ffffff"),
            # Pointed yellow duck bill
            f'<path d="M228,214 Q256,198 284,214 Q282,236 256,240 Q230,236 228,214 Z" fill="{eye}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 914:  # Quaquaval: flamboyant carnival peacock-duck + HUGE water-fan tail plume + red crest & belt
        s += [
            # MASSIVE DAZZLING WATER-FAN PEACOCK TAIL spread behind!
            f'<path d="M256,312 L88,162 C118,128 164,132 192,162 L256,264 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round" opacity="0.92"/>',
            f'<path d="M256,312 L424,162 C394,128 348,132 320,162 L256,264 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round" opacity="0.92"/>',
            f'<path d="M256,312 L144,104 C190,82 232,96 256,134 C280,96 322,82 368,104 L256,312 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round" opacity="0.88"/>',
            # Peacock eye-spots on water fan
            f'<circle cx="144" cy="176" r="14" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="368" cy="176" r="14" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="204" cy="128" r="12" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="308" cy="128" r="12" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            # Long powerful carnival dancing legs
            f'<path d="M226,332 L204,424 L240,424 L250,340 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M264,340 L286,424 L322,424 L294,332 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Royal blue carnival torso + red sash & yellow trim
            f'<path d="M214,234 C202,286 210,338 256,348 C302,338 310,286 298,234 Z" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M206,294 Q256,320 306,294 L300,322 Q256,344 212,322 Z" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="256" cy="316" r="11" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            # Splayed expressive carnival wing-arms with red cuffs
            f'<path d="M212,248 L134,218 L124,244 L208,274 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M300,248 L378,218 L388,244 L304,274 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Sculpted head + dramatic sweeping pompadour crown with red gem!
            f'<circle cx="256" cy="184" r="50" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M208,166 C206,112 248,88 308,108 C328,116 322,148 298,158 C272,150 238,152 208,166 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="256,118 242,146 256,162 270,146" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            cel_highlight(242, 114, 18, 7, -18, 0.32),
            *fierce_eyes(230, 282, 186, w=26, h=14, iris=c2, sclera="#ffffff"),
            f'<polygon points="234,208 256,232 278,208 256,198" fill="{eye}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 915:  # Lechonk: rotund chubby truffle hog + floppy ears + drowsy yellow-teardrop eyes + big pink snout
        s += [
            # Short curly pig tail behind right
            f'<path d="M360,294 C394,284 402,256 382,252 C368,250 368,268 380,272" fill="none" stroke="{S}" stroke-width="12" stroke-linecap="round"/>',
            f'<path d="M360,294 C394,284 402,256 382,252 C368,250 368,268 380,272" fill="none" stroke="{c1}" stroke-width="6" stroke-linecap="round"/>',
            # Four tiny cute trotter hooves
            f'<rect x="172" y="356" width="28" height="44" rx="10" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            f'<rect x="220" y="366" width="28" height="40" rx="10" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            f'<rect x="278" y="366" width="28" height="40" rx="10" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            f'<rect x="322" y="356" width="28" height="44" rx="10" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            # Rotund chubby oval truffle-pig body
            f'<ellipse cx="260" cy="288" rx="116" ry="92" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_highlight(236, 224, 42, 18, -12, 0.22),
            cel_shadow("M372,276 C376,336 326,378 260,378 C312,366 350,334 360,278 Z", 0.20),
            # Light tan/pink face mask patch
            f'<path d="M148,268 C154,218 202,206 236,226 C252,256 244,316 206,336 C168,334 146,304 148,268 Z" fill="#b8987e" stroke="{S}" stroke-width="5.5"/>',
            # Iconic big floppy pig ears folding right over the eyes!
            f'<path d="M168,214 C132,188 112,216 138,244 C156,248 176,238 188,224 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M236,210 C268,176 300,204 274,238 C258,244 238,236 226,222 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Signature yellow eye-droplets under drowsy eyes!
            f'<path d="M164,256 C158,274 164,294 174,292 C182,290 180,272 174,256 Z" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<path d="M226,256 C220,274 226,294 236,292 C244,290 242,272 236,256 Z" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            # Drowsy sleepy eyes
            f'<path d="M156,254 Q170,264 184,254" fill="none" stroke="{S}" stroke-width="6.5" stroke-linecap="round"/>',
            f'<path d="M218,254 Q232,264 246,254" fill="none" stroke="{S}" stroke-width="6.5" stroke-linecap="round"/>',
            # Big round flat pink pig snout with nostrils!
            f'<ellipse cx="198" cy="296" rx="40" ry="30" fill="{c2}" stroke="{S}" stroke-width="7.5"/>',
            f'<ellipse cx="186" cy="296" rx="7" ry="11" fill="{S}"/>',
            f'<ellipse cx="210" cy="296" rx="7" ry="11" fill="{S}"/>',
            cel_highlight(188, 280, 12, 5, -15, 0.34),
        ]
        return s

    if dex == 916:  # Oinkologne: proud groomed hog + swept mane crest + smug golden-lashed eyes + big flat snout + tasseled tail
        s += [
            # Fancy tasseled tail behind right
            f'<path d="M362,276 C402,266 420,236 406,216" fill="none" stroke="{S}" stroke-width="10" stroke-linecap="round"/>',
            f'<polygon points="404,218 394,186 422,198 434,184 426,222" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Sturdy groomed legs with pink hoof tips
            f'<path d="M168,334 L158,412 L196,412 L204,344 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<rect x="160" y="394" width="34" height="18" rx="5" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M294,344 L302,412 L340,412 L330,334 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<rect x="304" y="394" width="34" height="18" rx="5" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            # Proud arched hog body
            f'<path d="M148,274 C146,204 206,184 268,188 C334,192 374,230 370,294 C366,350 322,368 256,368 C192,368 150,338 148,274 Z" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_shadow("M364,258 C374,316 336,362 256,366 C308,354 346,322 356,262 Z", 0.22),
            # Pink saddle/flank shine stripe
            f'<path d="M226,204 Q282,226 332,208 Q312,248 242,244 Z" fill="{c2}" opacity="0.55"/>',
            # Swept-back suave ear-mane crest!
            f'<path d="M168,196 C158,136 218,108 278,134 C252,158 248,182 262,204 L186,214 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M190,152 Q232,134 268,144" fill="none" stroke="{c2}" stroke-width="7" stroke-linecap="round"/>',
            # Dramatic golden-cream swept brow markings & smug half-lidded eyes
            f'<path d="M148,224 Q174,206 196,226" fill="none" stroke="{c3}" stroke-width="9" stroke-linecap="round"/>',
            f'<path d="M214,226 Q240,206 262,224" fill="none" stroke="{c3}" stroke-width="9" stroke-linecap="round"/>',
            f'<path d="M156,238 L188,242 L176,254 L158,250 Z" fill="#ffffff" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<circle cx="174" cy="245" r="5" fill="{eye}"/>',
            f'<path d="M220,242 L252,238 L248,250 L230,254 Z" fill="#ffffff" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<circle cx="234" cy="245" r="5" fill="{eye}"/>',
            # Proud large flat pink pig snout + curled smile
            f'<ellipse cx="192" cy="296" rx="46" ry="34" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="176" cy="294" rx="8" ry="13" fill="{S}"/>',
            f'<ellipse cx="206" cy="294" rx="8" ry="13" fill="{S}"/>',
            cel_highlight(180, 276, 14, 6, -15, 0.34),
            f'<path d="M174,336 Q198,350 222,334" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 917:  # Tarountula: round ball of tangled white/red silk yarn + tiny green spider peeking out + 6 splayed legs
        s += [
            # Six splayed tiny spider legs poking out left & right
            f'<path d="M168,266 L108,244 L96,274" fill="none" stroke="{S}" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M168,266 L108,244 L96,274" fill="none" stroke="{c2}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M166,304 L106,308 L98,342" fill="none" stroke="{S}" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M166,304 L106,308 L98,342" fill="none" stroke="{c2}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M178,344 L134,376 L144,406" fill="none" stroke="{S}" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M178,344 L134,376 L144,406" fill="none" stroke="{c2}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M344,266 L404,244 L416,274" fill="none" stroke="{S}" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M344,266 L404,244 L416,274" fill="none" stroke="{c2}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M346,304 L406,308 L414,342" fill="none" stroke="{S}" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M346,304 L406,308 L414,342" fill="none" stroke="{c2}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M334,344 L378,376 L368,406" fill="none" stroke="{S}" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M334,344 L378,376 L368,406" fill="none" stroke="{c2}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>',
            # Huge spherical ball of tangled silk yarn on back!
            f'<circle cx="256" cy="244" r="118" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            # Crisscrossed wound yarn-thread ridges across the silk orb!
            f'<path d="M150,206 Q256,162 362,214 M144,256 Q256,210 368,262 M162,304 Q256,268 350,304" fill="none" stroke="{S}" stroke-width="5.5" opacity="0.55" stroke-linecap="round"/>',
            f'<path d="M204,138 Q228,244 196,348 M268,128 Q292,244 264,358 M322,152 Q336,244 316,336" fill="none" stroke="{S}" stroke-width="5" opacity="0.45" stroke-linecap="round"/>',
            cel_highlight(218, 178, 36, 18, -24, 0.36),
            cel_shadow("M368,214 C380,282 332,356 256,360 C310,348 350,302 360,220 Z", 0.18),
            # Cute spider head peeking out from bottom-front of yarn ball
            f'<ellipse cx="256" cy="340" rx="64" ry="48" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="228,372 240,398 252,374" fill="{c3}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<polygon points="260,374 272,398 284,372" fill="{c3}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            *cute_eyes(228, 284, 336, r=12.5, iris=eye, sclera="#ffffff"),
            f'<circle cx="256" cy="316" r="5" fill="{c3}" stroke="{S}" stroke-width="3"/>',
        ]
        return s

    if dex == 918:  # Spidops: lanky tactical ninja-spider + 4 long splayed spider limbs + bulbous abdomen + taut web threads
        s += [
            # Bulbous spiked spider abdomen behind
            f'<ellipse cx="256" cy="340" rx="64" ry="54" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M206,336 Q256,364 306,336" fill="none" stroke="{c2}" stroke-width="9" stroke-linecap="round"/>',
            # Taut glowing silk tripwire threads strung between claws!
            f'<line x1="94" y1="184" x2="128" y2="372" stroke="#f8fafc" stroke-width="4" stroke-dasharray="8 6" opacity="0.85"/>',
            f'<line x1="418" y1="184" x2="384" y2="372" stroke="#f8fafc" stroke-width="4" stroke-dasharray="8 6" opacity="0.85"/>',
            # Four long angular ninja-spider limbs (upper arms + lower legs)
            f'<path d="M214,228 L138,162 L94,186" fill="none" stroke="{S}" stroke-width="24" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M214,228 L138,162 L94,186" fill="none" stroke="{c3}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M298,228 L374,162 L418,186" fill="none" stroke="{S}" stroke-width="24" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M298,228 L374,162 L418,186" fill="none" stroke="{c3}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M222,306 L154,328 L128,408" fill="none" stroke="{S}" stroke-width="24" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M222,306 L154,328 L128,408" fill="none" stroke="{c3}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M290,306 L358,328 L384,408" fill="none" stroke="{S}" stroke-width="24" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M290,306 L358,328 L384,408" fill="none" stroke="{c3}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>',
            # Slender armored ninja torso + pale tactical web-vest X-straps
            f'<path d="M216,204 L204,316 L256,336 L308,316 L296,204 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M218,224 L294,300 M294,224 L218,300" stroke="{c2}" stroke-width="11" stroke-linecap="round"/>',
            # Angular spider helmet head with twin pointed horn crests
            f'<path d="M204,174 L196,114 L232,138 L256,98 L280,138 L316,114 L308,174 C304,206 282,222 256,222 C230,222 208,206 204,174 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_highlight(242, 134, 18, 8, -20, 0.28),
            # Multiple gleaming spider eyes!
            *fierce_eyes(228, 284, 174, w=26, h=14, iris=eye, sclera="#fef08a"),
            f'<circle cx="244" cy="154" r="5.5" fill="{eye}" stroke="{S}" stroke-width="3"/>',
            f'<circle cx="268" cy="154" r="5.5" fill="{eye}" stroke="{S}" stroke-width="3"/>',
            f'<path d="M238,202 L256,214 L274,202" fill="none" stroke="{c2}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 919:  # Nymble: compact armored grasshopper + HUGE coiled spring third legs folded behind back + curved antennae
        s += [
            # Curved sweeping locust antennae
            f'<path d="M220,164 C182,112 134,104 114,130" fill="none" stroke="{S}" stroke-width="12" stroke-linecap="round"/>',
            f'<path d="M220,164 C182,112 134,104 114,130" fill="none" stroke="{c3}" stroke-width="5.5" stroke-linecap="round"/>',
            f'<path d="M276,160 C298,104 344,90 368,116" fill="none" stroke="{S}" stroke-width="12" stroke-linecap="round"/>',
            f'<path d="M276,160 C298,104 344,90 368,116" fill="none" stroke="{c3}" stroke-width="5.5" stroke-linecap="round"/>',
            # ICONIC HUGE FOLDED SPRING-LEGS tucked tightly behind back!
            f'<path d="M294,254 L374,172 L408,218 L342,334 L388,354 L366,376 L308,342 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M326,266 L372,216 L386,236 L342,310" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
            # Four nimble front/mid insect legs
            f'<path d="M188,332 L144,376 L132,404" fill="none" stroke="{S}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M188,332 L144,376 L132,404" fill="none" stroke="{c1}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M236,348 L216,396 L204,412" fill="none" stroke="{S}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M236,348 L216,396 L204,412" fill="none" stroke="{c1}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M286,348 L302,396 L318,412" fill="none" stroke="{S}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M286,348 L302,396 L318,412" fill="none" stroke="{c1}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>',
            # Compact armored carapace torso
            f'<ellipse cx="254" cy="296" rx="84" ry="64" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M182,314 Q254,354 326,314 Q298,356 254,358 Q210,356 182,314 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M214,244 Q256,264 298,244" fill="none" stroke="{S}" stroke-width="5" opacity="0.5"/>',
            # Angular armored visor head
            f'<path d="M162,238 C162,174 202,150 248,150 C294,150 320,180 314,238 C306,278 278,292 238,292 C194,292 162,272 162,238 Z" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_highlight(218, 174, 26, 11, -20, 0.28),
            *fierce_eyes(196, 262, 218, w=32, h=18, iris=eye, sclera="#fef9c3"),
            # Pointed grasshopper mandibles
            f'<polygon points="204,274 220,302 232,278" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<polygon points="244,278 256,302 272,274" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 920:  # Lokix: Kamen Rider armored locust hero + sweeping V-antennae + chainsaw folded rear legs + glowing compound visor eyes
        s += [
            # HUGE SERRATED CHAINSAW FOLDED LEGS mounted behind shoulders like Kamen Rider jet-wings!
            f'<path d="M216,246 L112,164 L96,216 L154,334 L196,294 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M296,246 L400,164 L416,216 L358,334 L316,294 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M116,226 L138,238 L124,258 L146,270 L134,290" fill="none" stroke="{c3}" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M396,226 L374,238 L388,258 L366,270 L378,290" fill="none" stroke="{c3}" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"/>',
            # Long swept V-antennae hero crest!
            f'<path d="M236,128 L164,62 L198,124 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M276,128 L348,62 L314,124 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Sleek bipedal armored legs
            f'<path d="M224,322 L202,422 L236,422 L250,336 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M262,336 L276,422 L310,422 L288,322 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Armored segmented Kamen Rider torso + crimson chest belt
            f'<path d="M214,218 L206,326 L256,348 L306,326 L298,218 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="222,238 256,266 290,238 282,284 256,298 230,284" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<rect x="224" y="302" width="64" height="16" rx="4" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            # Sharp combat mantis arms
            f'<path d="M214,236 L160,262 L176,304 L214,282 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M298,236 L352,262 L336,304 L298,282 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Iconic angular Kamen Rider locust helmet!
            f'<path d="M204,162 C202,116 226,100 256,100 C286,100 310,116 308,162 L292,216 L256,228 L220,216 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(244, 122, 18, 8, -18, 0.30),
            # Glowing compound helmet eyes
            f'<polygon points="208,154 248,172 240,196 210,186" fill="{eye}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<polygon points="304,154 264,172 272,196 302,186" fill="{eye}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<circle cx="222" cy="168" r="4.5" fill="#ffffff"/>',
            f'<circle cx="290" cy="168" r="4.5" fill="#ffffff"/>',
            f'<path d="M236,208 L256,218 L276,208" fill="none" stroke="{c3}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 921:  # Pawmi: plump round electric mouse + huge round ears + spiky head cowlick + yellow cheek sacs + fluffy cream tail
        s += [
            # Fluffy lightning-tuft cream tail peeking behind right
            f'<path d="M326,338 C378,334 406,288 386,258 C368,248 352,272 328,296 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Cute cream paws (four pudgy paws)
            f'<ellipse cx="196" cy="390" rx="26" ry="18" fill="{c2}" stroke="{S}" stroke-width="7.5"/>',
            f'<ellipse cx="256" cy="396" rx="24" ry="16" fill="{c2}" stroke="{S}" stroke-width="7.5"/>',
            f'<ellipse cx="316" cy="390" rx="26" ry="18" fill="{c2}" stroke="{S}" stroke-width="7.5"/>',
            # Plump round chubby mouse body
            f'<ellipse cx="256" cy="316" rx="86" ry="74" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<ellipse cx="256" cy="330" rx="54" ry="48" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            cel_shadow("M338,292 C346,342 314,386 256,388 C298,376 324,342 328,296 Z", 0.16),
            # Big round mouse ears with dark/cream inner tufts
            f'<circle cx="170" cy="152" r="46" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="172" cy="154" r="24" fill="#334155" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="342" cy="152" r="46" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="340" cy="154" r="24" fill="#334155" stroke="{S}" stroke-width="4.5"/>',
            # Round fluffy head + spiky forehead hair tuft
            f'<circle cx="256" cy="212" r="78" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M230,138 L244,104 L260,130 L278,108 L286,140 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            cel_highlight(224, 174, 28, 12, -20, 0.28),
            # Cream muzzle patch + bright yellow electric cheek pouches!
            f'<ellipse cx="256" cy="242" rx="44" ry="30" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="192" cy="236" r="18" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="320" cy="236" r="18" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            *cute_eyes(222, 290, 206, r=13.0, iris=eye, sclera="#ffffff"),
            f'<polygon points="256,232 248,224 264,224" fill="#f472b6" stroke="{S}" stroke-width="3.5" stroke-linejoin="round"/>',
            f'<path d="M240,248 Q248,256 256,248 Q264,256 272,248" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 922:  # Pawmo: upright electric marmot + oversized cream boxing-mitt forepaws + taller spiky tuft
        s += [
            # Bushy upright cream tail behind right
            f'<path d="M312,334 C374,328 408,274 388,236 C366,226 346,262 316,294 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Sturdy bipedal feet
            f'<ellipse cx="212" cy="396" rx="30" ry="18" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="300" cy="396" rx="30" ry="18" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            # Upright pear torso + cream chest tuft
            f'<path d="M188,264 C178,324 190,388 256,390 C322,388 334,324 324,264 Z" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M214,272 L234,344 L256,326 L278,344 L298,272 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            cel_shadow("M320,276 C332,332 308,382 256,388 C294,376 312,336 314,280 Z", 0.16),
            # Oversized cream electric shock-mitt forepaws held ready!
            f'<ellipse cx="166" cy="306" rx="32" ry="26" fill="{c2}" stroke="{S}" stroke-width="7.5"/>',
            f'<circle cx="164" cy="308" r="10" fill="{c3}" stroke="{S}" stroke-width="3.5"/>',
            f'<ellipse cx="346" cy="306" rx="32" ry="26" fill="{c2}" stroke="{S}" stroke-width="7.5"/>',
            f'<circle cx="348" cy="308" r="10" fill="{c3}" stroke="{S}" stroke-width="3.5"/>',
            # Big round ears
            f'<circle cx="176" cy="140" r="42" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="178" cy="142" r="20" fill="#334155" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="336" cy="140" r="42" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="334" cy="142" r="20" fill="#334155" stroke="{S}" stroke-width="4.5"/>',
            # Head + tall spiky swept hair tuft
            f'<circle cx="256" cy="198" r="70" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M222,134 L236,86 L258,120 L282,90 L292,136 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            cel_highlight(228, 162, 24, 11, -20, 0.28),
            # Muzzle + yellow electric cheeks + eyes
            f'<ellipse cx="256" cy="226" rx="38" ry="24" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="198" cy="220" r="16" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="314" cy="220" r="16" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            *cute_eyes(226, 286, 194, r=12.5, iris=eye, sclera="#ffffff"),
            f'<path d="M240,232 Q256,246 272,232" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 923:  # Pawmot: fluffy electric brawler + HUGE shaggy cream-orange hair mane + big shock-mitts + bushy tail
        s += [
            # Big fluffy tail flaring right
            f'<path d="M318,326 C388,318 424,262 400,220 C376,210 356,250 322,288 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Wide brawler feet with cream toes
            f'<ellipse cx="204" cy="402" rx="36" ry="20" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="308" cy="402" rx="36" ry="20" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            # Sturdy muscular furry torso + shaggy cream chest mane
            f'<path d="M178,248 C166,318 184,394 256,396 C328,394 346,318 334,248 Z" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M202,256 L220,342 L240,322 L256,352 L272,322 L292,342 L310,256 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            cel_shadow("M330,264 C344,328 318,388 256,394 C298,382 320,336 322,268 Z", 0.18),
            # Large brawler boxing-mitt arms with glowing electric pads!
            f'<path d="M180,266 L124,296 C116,326 144,348 174,334 L196,304 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="146" cy="316" r="12" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<path d="M332,266 L388,296 C396,326 368,348 338,334 L316,304 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="366" cy="316" r="12" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            # Big fluffy ears
            f'<circle cx="168" cy="144" r="44" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="170" cy="146" r="22" fill="#334155" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="344" cy="144" r="44" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="342" cy="146" r="22" fill="#334155" stroke="{S}" stroke-width="4.5"/>',
            # Round head + HUGE iconic shaggy rockstar hair tuft swept across top!
            f'<circle cx="256" cy="196" r="72" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M186,154 L198,92 L236,120 L262,74 L288,118 L322,94 L326,154 C298,136 214,136 186,154 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M214,126 L236,104 L256,124 L276,104 L296,126" fill="none" stroke="{c2}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>',
            cel_highlight(232, 152, 24, 10, -18, 0.28),
            # Yellow cheek sacs + expressive determined brawler eyes + cream muzzle
            f'<ellipse cx="256" cy="226" rx="40" ry="26" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="194" cy="222" r="17" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="318" cy="222" r="17" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            *cute_eyes(224, 288, 194, r=13.0, iris=eye, sclera="#ffffff"),
            f'<path d="M238,234 Q256,248 274,234" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 924:  # Tandemaus: TWO adorable identical white mice holding paws side-by-side (shirt + shorts markings)!
        s += [
            # Twin curled mouse tails behind
            f'<path d="M140,342 C100,330 92,292 118,284" fill="none" stroke="{S}" stroke-width="9" stroke-linecap="round"/>',
            f'<path d="M372,342 C412,330 420,292 394,284" fill="none" stroke="{S}" stroke-width="9" stroke-linecap="round"/>',
            # LEFT MOUSE (with blue/cream "shirt" top!)
            f'<circle cx="144" cy="182" r="34" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            f'<circle cx="144" cy="182" r="18" fill="{c3}" stroke="{S}" stroke-width="3.5"/>',
            f'<circle cx="224" cy="182" r="34" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            f'<circle cx="224" cy="182" r="18" fill="{c3}" stroke="{S}" stroke-width="3.5"/>',
            f'<path d="M138,290 C134,344 148,392 184,394 C220,392 234,344 230,290 Z" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M138,290 L230,290 L232,344 L136,344 Z" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="184" cy="242" r="56" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            cel_highlight(166, 212, 18, 9, -20, 0.34),
            *dot_eyes(164, 204, 240, r=7.5, color=eye),
            f'<path d="M174,258 Q184,268 194,258" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
            # RIGHT MOUSE (with blue/cream "shorts" bottom!)
            f'<circle cx="288" cy="182" r="34" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            f'<circle cx="288" cy="182" r="18" fill="{c3}" stroke="{S}" stroke-width="3.5"/>',
            f'<circle cx="368" cy="182" r="34" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            f'<circle cx="368" cy="182" r="18" fill="{c3}" stroke="{S}" stroke-width="3.5"/>',
            f'<path d="M282,290 C278,344 292,392 328,394 C364,392 378,344 374,290 Z" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M282,340 L374,340 C372,374 358,392 328,394 C298,392 284,374 282,340 Z" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="328" cy="242" r="56" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            cel_highlight(310, 212, 18, 9, -20, 0.34),
            *dot_eyes(308, 348, 240, r=7.5, color=eye),
            f'<path d="M318,258 Q328,268 338,258" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
            # Holding paws right in the center!
            f'<ellipse cx="256" cy="330" rx="28" ry="14" fill="{c1}" stroke="{S}" stroke-width="6.5"/>',
        ]
        return s

    if dex == 925:  # Maushold (Family of Four): TWO larger parent mice flanking TWO tiny adorable baby mice!
        s += [
            # Parent tails
            f'<path d="M118,334 C82,320 76,282 102,276" fill="none" stroke="{S}" stroke-width="8.5" stroke-linecap="round"/>',
            f'<path d="M394,334 C430,320 436,282 410,276" fill="none" stroke="{S}" stroke-width="8.5" stroke-linecap="round"/>',
            # LEFT PARENT MOUSE
            f'<circle cx="126" cy="164" r="32" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            f'<circle cx="126" cy="164" r="16" fill="{c3}" stroke="{S}" stroke-width="3"/>',
            f'<circle cx="202" cy="164" r="32" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            f'<circle cx="202" cy="164" r="16" fill="{c3}" stroke="{S}" stroke-width="3"/>',
            f'<path d="M118,274 C114,336 130,384 164,386 C198,384 214,336 210,274 Z" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M118,276 L210,276 L212,332 L116,332 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="164" cy="224" r="52" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            *dot_eyes(146, 182, 222, r=7.0, color=eye),
            f'<path d="M154,238 Q164,248 174,238" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
            # RIGHT PARENT MOUSE
            f'<circle cx="310" cy="164" r="32" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            f'<circle cx="310" cy="164" r="16" fill="{c3}" stroke="{S}" stroke-width="3"/>',
            f'<circle cx="386" cy="164" r="32" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            f'<circle cx="386" cy="164" r="16" fill="{c3}" stroke="{S}" stroke-width="3"/>',
            f'<path d="M302,274 C298,336 314,384 348,386 C382,384 398,336 394,274 Z" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M302,332 L394,332 C392,366 376,384 348,386 C320,384 304,366 302,332 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="348" cy="224" r="52" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            *dot_eyes(330, 366, 222, r=7.0, color=eye),
            f'<path d="M338,238 Q348,248 358,238" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
            # BABY MOUSE #1 (center-left foreground!)
            f'<circle cx="198" cy="296" r="18" fill="{c1}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="242" cy="296" r="18" fill="{c1}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="220" cy="378" rx="28" ry="30" fill="{c2}" stroke="{S}" stroke-width="6.5"/>',
            f'<circle cx="220" cy="332" r="32" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            *dot_eyes(209, 231, 330, r=5.0, color=eye),
            # BABY MOUSE #2 (center-right foreground!)
            f'<circle cx="270" cy="296" r="18" fill="{c1}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="314" cy="296" r="18" fill="{c1}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="292" cy="378" rx="28" ry="30" fill="{c1}" stroke="{S}" stroke-width="6.5"/>',
            f'<circle cx="292" cy="332" r="32" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            *dot_eyes(281, 303, 330, r=5.0, color=eye),
            cel_highlight(256, 200, 34, 12, -10, 0.25),
        ]
        return s

    if dex == 926:  # Fidough: chubby yeast-dough puppy + coiled cinnamon-roll ears + puffed bun tail + rosy cheeks
        s += [
            # Puffed brioche-bun tail peeking right
            f'<circle cx="358" cy="294" r="32" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M342,294 Q358,274 374,294" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
            # Pudgy squat puppy paws
            f'<ellipse cx="184" cy="382" rx="28" ry="20" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            f'<ellipse cx="242" cy="390" rx="26" ry="18" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            f'<ellipse cx="308" cy="386" rx="28" ry="20" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            # Round puffy dough-loaf body
            f'<ellipse cx="264" cy="320" rx="94" ry="66" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_shadow("M354,300 C360,348 320,382 264,384 C308,374 338,346 344,304 Z", 0.16),
            # Iconic COILED CINNAMON-ROLL / BRAIDED BUN EARS!
            f'<circle cx="136" cy="204" r="46" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M136,174 C156,174 164,196 152,212 C140,224 120,218 122,202 C124,192 136,190 142,198" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
            f'<circle cx="332" cy="204" r="46" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M332,174 C312,174 304,196 316,212 C328,224 348,218 346,202 C344,192 332,190 326,198" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
            # Chubby dough puppy head + cream snout
            f'<ellipse cx="234" cy="212" rx="84" ry="70" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<ellipse cx="234" cy="242" rx="46" ry="28" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            cel_highlight(206, 170, 28, 12, -20, 0.34),
            # Cute bright puppy eyes + happy rosy cheeks + little tongue
            *cute_eyes(198, 270, 206, r=14.0, iris=eye, sclera="#ffffff", blush="#f472b6"),
            f'<ellipse cx="234" cy="230" rx="10" ry="7" fill="{S}"/>',
            f'<path d="M214,244 Q224,256 234,244 Q244,256 254,244" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
            f'<path d="M226,250 C226,268 242,268 242,250 Z" fill="#f472b6" stroke="{S}" stroke-width="4"/>',
        ]
        return s

    if dex == 927:  # Dachsbun: golden-baked brioche dachshund + braided challah neck collar + cinnamon-roll ears + croissant tail
        s += [
            # Curled croissant pastry tail on right
            f'<path d="M362,286 C408,274 426,232 396,216 C374,210 364,234 378,248 C386,254 372,272 354,274 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M380,236 L396,246 M374,256 L392,262" stroke="{S}" stroke-width="4" stroke-linecap="round"/>',
            # Short sturdy baked dachshund legs
            f'<rect x="164" y="346" width="32" height="54" rx="14" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="214" y="352" width="30" height="48" rx="14" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="294" y="352" width="30" height="48" rx="14" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="334" y="346" width="32" height="54" rx="14" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            # Long golden-baked dachshund brioche-loaf body!
            f'<path d="M168,262 C154,262 146,348 196,356 L336,356 C380,350 386,272 340,262 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M188,324 Q264,352 342,324 L334,354 L196,354 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            cel_highlight(282, 278, 36, 11, -6, 0.26),
            cel_shadow("M366,282 C376,322 356,352 316,354 C346,344 362,320 362,286 Z", 0.20),
            # Iconic BRAIDED CHALLAH BREAD NECK RING COLLAR!
            f'<ellipse cx="198" cy="264" rx="56" ry="30" fill="{c3}" stroke="{S}" stroke-width="7.5"/>',
            f'<path d="M158,256 Q178,278 198,256 Q218,278 238,256" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
            # Huge swirled cinnamon-bun ears flanking the head!
            f'<circle cx="122" cy="182" r="44" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M122,154 C140,154 148,176 136,192 C124,202 106,196 110,182" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
            f'<circle cx="274" cy="182" r="44" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M274,154 C256,154 248,176 260,192 C272,202 290,196 286,182" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
            # Rounded brioche head + cream snout
            f'<ellipse cx="198" cy="188" rx="66" ry="58" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<ellipse cx="198" cy="214" rx="42" ry="26" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            cel_highlight(176, 152, 22, 9, -18, 0.30),
            *cute_eyes(170, 226, 184, r=12.0, iris=eye, sclera="#ffffff"),
            f'<ellipse cx="198" cy="204" rx="10" ry="7" fill="{S}"/>',
            f'<path d="M180,222 Q198,236 216,222" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 928:  # Smoliv: tiny plump olive body + leafy crown collar + shiny yellow/black olive fruit on head + worried eyes
        s += [
            # Tiny stubby feet below plump olive body
            f'<ellipse cx="220" cy="398" rx="22" ry="15" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            f'<ellipse cx="292" cy="398" rx="22" ry="15" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            # Plump teardrop/olive green body
            f'<path d="M160,294 C156,214 200,174 256,174 C312,174 356,214 352,294 C350,358 310,396 256,396 C202,396 162,358 160,294 Z" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_highlight(212, 228, 30, 14, -26, 0.30),
            cel_shadow("M346,268 C356,334 318,390 256,394 C304,382 334,340 338,274 Z", 0.16),
            # Sprouting crown of 4 lush olive leaves framing top of head!
            f'<path d="M236,182 C176,176 146,136 168,112 C196,112 222,140 242,168 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M276,182 C336,176 366,136 344,112 C316,112 290,140 270,168 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M224,186 C188,202 162,184 176,162 C196,158 214,168 232,178 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M288,186 C324,202 350,184 336,162 C316,158 298,168 280,178 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # ICONIC GLOSSY OLIVE FRUIT perched right atop head (gold Normal, BLACK OLIVE Shiny!)
            f'<ellipse cx="256" cy="134" rx="44" ry="48" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="240" cy="116" rx="14" ry="8" fill="#ffffff" opacity="0.48" transform="rotate(-24 240 116)"/>',
            # Expressive wide worried anime eyes + little nervous wavy mouth
            *cute_eyes(214, 298, 286, r=15.0, iris=eye, sclera="#ffffff"),
            f'<path d="M196,262 Q212,252 228,260 M316,262 Q300,252 284,260" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
            f'<path d="M242,318 Q250,310 256,318 Q262,326 270,318" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 929:  # Dolliv: graceful olive maiden + tiered leaf skirt + twin olives dangling from head + serene smile
        s += [
            # Slender pale-green legs peeking under dress
            f'<ellipse cx="234" cy="404" rx="18" ry="14" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="278" cy="404" rx="18" ry="14" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            # Flowing tiered emerald leaf-skirt dress!
            f'<path d="M214,254 L148,376 Q204,404 256,382 Q308,404 364,376 L298,254 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M174,328 Q216,356 256,334 Q296,356 338,328" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
            cel_shadow("M296,264 L356,372 Q314,394 268,380 L284,270 Z", 0.20),
            # Graceful curved leafy arms
            f'<path d="M214,258 C170,250 144,274 156,304 C174,308 198,294 218,280 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M298,258 C342,250 368,274 356,304 C338,308 314,294 294,280 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # TWIN DANGLING OLIVES nestled in leaf-cups on both sides of head!
            f'<path d="M206,154 C162,134 128,158 142,202 L192,204 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<circle cx="164" cy="186" r="28" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="154" cy="176" r="7" fill="#ffffff" opacity="0.45"/>',
            f'<path d="M306,154 C350,134 384,158 370,202 L320,204 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<circle cx="348" cy="186" r="28" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="338" cy="176" r="7" fill="#ffffff" opacity="0.45"/>',
            # Leafy crown sprout on top of head
            f'<path d="M240,124 C228,88 256,74 256,112 C256,74 284,88 272,124 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Slender pale head + serene eyes + gentle smile
            f'<ellipse cx="256" cy="190" rx="58" ry="62" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            cel_highlight(234, 156, 20, 9, -22, 0.30),
            *cute_eyes(232, 280, 194, r=11.5, iris=eye, sclera="#ffffff"),
            f'<path d="M242,224 Q256,236 270,224" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 930:  # Arboliva: majestic olive-tree goddess + HUGE arched olive-wreath canopy studded with glossy olives + flowing gown
        s += [
            # MASSIVE ARCHED OLIVE-BRANCH WREATH CANOPY framing head & shoulders!
            f'<path d="M126,284 C94,202 126,104 204,84 C236,74 276,74 308,84 C386,104 418,202 386,284 C362,256 350,200 326,162 C294,126 218,126 186,162 C162,200 150,256 126,284 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Scalloped inner canopy foliage detail
            f'<path d="M138,186 Q162,136 206,114 M374,186 Q350,136 306,114" fill="none" stroke="{S}" stroke-width="5" opacity="0.4" stroke-linecap="round"/>',
            # Glossy round olives studded all around the wreath!
            f'<circle cx="144" cy="212" r="18" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="176" cy="136" r="18" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="256" cy="96" r="20" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="336" cy="136" r="18" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="368" cy="212" r="18" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="250" cy="89" r="5" fill="#ffffff" opacity="0.45"/>',
            # Flowing layered goddess leaf-gown skirt
            f'<path d="M214,248 L156,412 Q206,424 256,406 Q306,424 356,412 L298,248 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M226,254 L200,408 Q256,422 312,408 L286,254 Z" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            cel_shadow("M288,260 L346,406 Q314,418 286,408 L278,264 Z", 0.20),
            # Graceful leaf-sleeve arms folded calmly
            f'<path d="M214,254 C166,272 154,324 196,336 L226,306 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M298,254 C346,272 358,324 316,336 L286,306 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Slender serene pale face & crimson crown-gem
            f'<ellipse cx="256" cy="202" rx="52" ry="56" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="256,154 246,174 256,184 266,174" fill="{eye}" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            cel_highlight(236, 174, 16, 8, -20, 0.30),
            *cute_eyes(234, 278, 206, r=10.5, iris=eye, sclera="#ffffff"),
            f'<path d="M244,232 Q256,242 268,232" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 931:  # Squawkabilly: cocky rockabilly parakeet + HUGE Elvis pompadour crest + hooked parrot beak + long tail
        s += [
            # Long pointed parakeet tail sweeping down-right
            f'<path d="M306,334 L416,402 L386,416 L284,364 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M358,368 L414,402 L386,414 L344,386 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            # Gripping bird talons
            f'<path d="M218,380 L204,414 M218,380 L226,414 M282,380 L272,414 M282,380 L296,414" stroke="{c3}" stroke-width="12" stroke-linecap="round"/>',
            f'<path d="M218,380 L204,414 M218,380 L226,414 M282,380 L272,414 M282,380 L296,414" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
            # Plump puffed parrot chest & green body
            f'<ellipse cx="250" cy="306" rx="74" ry="82" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<ellipse cx="238" cy="316" rx="48" ry="60" fill="{eye}" stroke="{S}" stroke-width="5"/>',
            # Folded sleek green wing
            f'<path d="M278,256 C332,262 356,312 324,358 C296,368 272,344 270,308 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M294,296 L326,328 M288,318 L314,344" stroke="{S}" stroke-width="4.5" opacity="0.45" stroke-linecap="round"/>',
            cel_shadow("M318,280 C334,322 316,366 266,384 C298,368 314,334 314,288 Z", 0.16),
            # Parrot head + bold dark collar ring
            f'<circle cx="246" cy="196" r="62" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M192,226 Q246,252 300,226" fill="none" stroke="{c2}" stroke-width="11" stroke-linecap="round"/>',
            # ICONIC HUGE ELVIS ROCKABILLY POMPADOUR CREST!
            f'<path d="M178,166 C142,126 168,78 232,80 C288,82 346,112 346,160 C324,174 294,158 264,158 C230,158 198,176 178,166 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M192,118 Q254,98 312,124" fill="none" stroke="#ffffff" stroke-width="6" opacity="0.38" stroke-linecap="round"/>',
            # Cocky parakeet eyes + curved hooked parrot beak!
            *fierce_eyes(214, 274, 192, w=28, h=16, iris="#1e293b", sclera="#ffffff"),
            f'<path d="M214,210 Q242,196 266,214 C264,242 238,262 216,246 C224,234 224,220 214,210 Z" fill="{c3}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M220,226 Q242,232 260,224" fill="none" stroke="{S}" stroke-width="4" stroke-linecap="round"/>',
        ]
        return s

    if dex == 932:  # Nacli: blocky mushroom-like rock-salt cube + stepped white/gold salt cap + glowing orange pixel eye
        s += [
            # Chunky rock-salt stubby feet with faceted bevels
            f'<path d="M184,368 L186,410 L238,410 L238,368 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M274,368 L274,410 L326,410 L328,368 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Blocky rounded-voxel brown mineral lower body
            f'<path d="M164,254 L176,374 L336,374 L348,254 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_shadow("M314,262 L344,262 L334,370 L300,370 Z", 0.20),
            # Pale sandstone rim collar around midsection
            f'<path d="M152,238 L360,238 L362,276 L150,276 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # ICONIC STEPPED WHITE/GOLD SALT-CRYSTAL MUSHROOM CAP!
            f'<path d="M126,246 L142,158 L194,158 L206,110 L306,110 L318,158 L370,158 L386,246 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Cubic crystalline bevel facets on salt cap
            f'<path d="M206,110 L206,244 M306,110 L306,244 M142,158 L370,158" stroke="{S}" stroke-width="4.5" opacity="0.32"/>',
            f'<polygon points="206,112 306,112 294,148 218,148" fill="#ffffff" opacity="0.28"/>',
            cel_highlight(236, 134, 34, 12, -8, 0.42),
            # Recessed dark eye-slit with single glowing rectangular orange-amber voxel eye!
            f'<rect x="196" y="288" width="120" height="40" rx="8" fill="#1e293b" stroke="{S}" stroke-width="6.5"/>',
            f'<rect x="234" y="298" width="44" height="20" rx="4" fill="{eye}" stroke="{S}" stroke-width="3.5"/>',
            f'<rect x="242" y="302" width="14" height="7" rx="2" fill="#fef08a"/>',
            # Faceted salt crystal crumbs floating beside it
            f'<polygon points="104,334 118,322 132,336 118,350" fill="{c2}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<polygon points="382,324 396,312 410,326 396,340" fill="{c2}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 933:  # Naclstack: four-legged blocky salt-crystal boar/bull + stepped salt-pyramid back ridge + twin glowing eyes
        s += [
            # Four chunky cubic pillar legs with white salt-crystal hooves!
            f'<path d="M148,336 L146,410 L192,410 L192,336 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="146,384 192,384 192,410 146,410" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M208,346 L208,410 L248,410 L248,346 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M276,346 L276,410 L316,410 L316,346 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M328,336 L328,410 L374,410 L372,336 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="328,384 374,384 374,410 328,410" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Stepped pyramid of salt cubes stacked along its back!
            f'<path d="M178,202 L188,138 L224,138 L230,96 L296,96 L302,138 L338,138 L348,202 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M188,138 L338,138 M230,138 L230,200 M296,138 L296,200" stroke="{S}" stroke-width="4.5" opacity="0.32"/>',
            cel_highlight(252, 114, 24, 9, -8, 0.42),
            # Massive blocky sandstone body
            f'<path d="M138,210 C138,198 148,194 162,194 L362,194 C376,194 384,202 384,214 L382,340 C382,350 374,354 362,354 L158,354 C146,354 138,348 138,338 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="150,196 370,196 368,232 152,232" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            cel_shadow("M346,204 L378,204 L378,348 L336,348 Z", 0.22),
            # Blocky front bull-head block protruding forward-left
            f'<path d="M108,224 L252,224 L250,336 L110,336 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="114,220 246,220 244,250 116,250" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Recessed dark visor + twin glowing orange-amber square eyes + jagged salt teeth!
            f'<rect x="124" y="256" width="112" height="34" rx="6" fill="#1e293b" stroke="{S}" stroke-width="5.5"/>',
            f'<rect x="138" y="264" width="26" height="18" rx="3" fill="{eye}"/>',
            f'<rect x="196" y="264" width="26" height="18" rx="3" fill="{eye}"/>',
            f'<polygon points="134,306 150,326 166,306 182,326 198,306 214,326 226,306" fill="{c2}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 934:  # Garganacl: towering stepped-pyramid salt titan + colossal flat white/gold crystal shoulder shelves + huge gauntlets
        s += [
            # Massive stepped block legs
            f'<rect x="180" y="346" width="60" height="72" rx="10" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<rect x="272" y="346" width="60" height="72" rx="10" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<rect x="176" y="388" width="68" height="30" rx="6" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<rect x="268" y="388" width="68" height="30" rx="6" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            # Huge blocky boulder arms & giant salt gauntlets!
            f'<path d="M168,202 L92,238 L86,348 L152,356 L168,266 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<rect x="82" y="294" width="74" height="62" rx="10" fill="{c2}" stroke="{S}" stroke-width="7.5"/>',
            f'<path d="M344,202 L420,238 L426,348 L360,356 L344,266 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<rect x="356" y="294" width="74" height="62" rx="10" fill="{c2}" stroke="{S}" stroke-width="7.5"/>',
            # Towering sandstone-brown stepped torso
            f'<path d="M162,188 L178,358 L334,358 L350,188 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<rect x="184" y="264" width="144" height="44" rx="8" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            cel_shadow("M314,196 L346,196 L332,354 L298,354 Z", 0.22),
            # ICONIC COLOSSAL STEPPED SALT-CRYSTAL SHOULDER SHELVES & PYRAMID CROWN!
            f'<path d="M84,212 L84,154 L164,154 L178,108 L216,108 L228,74 L284,74 L296,108 L334,108 L348,154 L428,154 L428,212 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Geometric crystal shelf lines
            f'<path d="M164,154 L348,154 M178,108 L334,108 M216,108 L216,210 M296,108 L296,210" stroke="{S}" stroke-width="4.5" opacity="0.32"/>',
            cel_highlight(246, 94, 30, 10, -8, 0.45),
            # Recessed dark face visor with glowing twin orange eyes!
            f'<rect x="198" y="210" width="116" height="40" rx="8" fill="#1e293b" stroke="{S}" stroke-width="6.5"/>',
            f'<rect x="214" y="220" width="28" height="20" rx="4" fill="{eye}"/>',
            f'<rect x="270" y="220" width="28" height="20" rx="4" fill="{eye}"/>',
            f'<rect x="218" y="224" width="10" height="7" rx="2" fill="#fef08a"/>',
            f'<rect x="274" y="224" width="10" height="7" rx="2" fill="#fef08a"/>',
        ]
        return s

    if dex == 935:  # Charcadet: fiery little knight squire + blazing helmet plume + armored tunic + glowing yellow/BLUE eyes!
        s += [
            # Blazing flame-plume erupting from top of helmet!
            f'<path d="M214,132 C192,84 226,48 248,88 C260,52 296,62 288,106 C308,92 320,122 296,144 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M236,128 C230,96 254,82 266,108 C276,94 288,112 276,132 Z" fill="{eye}" opacity="0.85"/>',
            # Heroic armored charcoal legs & boots
            f'<path d="M218,332 L202,414 L240,414 L248,340 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M264,340 L272,414 L310,414 L294,332 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Scarlet armored knight tunic & belt
            f'<path d="M206,244 L188,342 L256,356 L324,342 L306,244 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<rect x="206" y="286" width="100" height="18" rx="6" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="256" cy="295" r="10" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            # Valiant armored pauldrons & gauntlets
            f'<path d="M206,248 L152,272 L162,312 L202,292 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<ellipse cx="192" cy="254" rx="26" ry="20" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<path d="M306,248 L360,272 L350,312 L310,292 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<ellipse cx="320" cy="254" rx="26" ry="20" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            # Dark face inside crimson flame-knight helmet!
            f'<circle cx="256" cy="186" r="62" fill="{c2}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M190,174 C190,126 220,114 256,114 C292,114 322,126 322,174 L308,218 L292,176 L256,158 L220,176 L204,218 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_highlight(234, 134, 22, 9, -20, 0.30),
            # Iconic GLOWING EYES (fiery yellow Normal, SAPPHIRE BLUE Shiny!)
            f'<polygon points="216,184 246,192 240,210 214,204" fill="{eye}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<polygon points="296,184 266,192 272,210 298,204" fill="{eye}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<circle cx="226" cy="194" r="4" fill="#ffffff"/>',
            f'<circle cx="286" cy="194" r="4" fill="#ffffff"/>',
        ]
        return s

    if dex == 936:  # Armarouge: heroic crimson/gold cannon-knight + HUGE round shoulder pauldrons + blazing plume + fiery/BLUE eyes!
        s += [
            # Tall blazing fire-crest plume behind helmet
            f'<path d="M222,120 C200,70 236,36 256,74 C276,36 312,70 290,120 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M238,116 C234,84 256,72 268,96 C276,84 284,104 272,118 Z" fill="{eye}" opacity="0.9"/>',
            # Slender armored greaves & crimson sabatons
            f'<path d="M222,332 L200,420 L238,420 L250,340 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M262,340 L274,420 L312,420 L290,332 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<rect x="210" y="362" width="32" height="16" rx="4" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<rect x="270" y="362" width="32" height="16" rx="4" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            # Armored torso with burnished gold breastplate & glowing core!
            f'<path d="M210,224 L200,336 L256,358 L312,336 L302,224 Z" fill="#1e293b" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="210,224 256,246 302,224 294,298 256,318 218,298" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="272" r="14" fill="{eye}" stroke="{S}" stroke-width="4.5"/>',
            # MASSIVE ICONIC ROUND CANNON-PAULDRONS on both shoulders!
            f'<circle cx="152" cy="242" r="52" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<circle cx="152" cy="242" r="30" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="152" cy="242" r="14" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="360" cy="242" r="52" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<circle cx="360" cy="242" r="30" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="360" cy="242" r="14" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            # Armored forearm cannons below pauldrons
            f'<path d="M132,286 L124,352 L166,356 L176,294 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M380,286 L388,352 L346,356 L336,294 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Regal knight helmet + visor + glowing amber/BLUE eyes!
            f'<circle cx="256" cy="176" r="52" fill="#1e293b" stroke="{S}" stroke-width="8"/>',
            f'<path d="M202,164 C202,118 228,108 256,108 C284,108 310,118 310,164 L298,208 L286,168 L256,154 L226,168 L214,208 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="236,118 256,144 276,118" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<polygon points="222,176 248,184 242,200 220,194" fill="{eye}" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            f'<polygon points="290,176 264,184 270,200 292,194" fill="{eye}" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            cel_highlight(136, 224, 16, 8, -24, 0.35),
        ]
        return s

    if dex == 937:  # Ceruledge: phantom indigo swordsman + TWIN GIANT SPECTRAL FLAME-BLADES + horned plume + yellow/CRIMSON eyes!
        s += [
            # Tall blazing spectral ghost-fire helmet plume!
            f'<path d="M220,118 C194,64 234,32 256,70 C278,32 318,64 292,118 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M236,114 C232,78 256,64 268,94 C276,82 284,100 272,116 Z" fill="{c3}" opacity="0.88"/>',
            # ICONIC TWIN HUGE CURVED SPECTRAL FLAME-BLADES extending from both forearms!
            f'<path d="M196,262 L78,334 L58,314 L144,228 L194,234 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M180,256 L84,322 L144,242 Z" fill="{c3}" opacity="0.72"/>',
            f'<path d="M316,262 L434,334 L454,314 L368,228 L318,234 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M332,256 L428,322 L368,242 Z" fill="{c3}" opacity="0.72"/>',
            # Slender dark-indigo armored greaves
            f'<path d="M224,326 L204,424 L238,424 L250,338 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M262,338 L274,424 L308,424 L288,326 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Sleek horned midnight-indigo breastplate + spectral chest slit
            f'<path d="M214,220 L204,332 L256,356 L308,332 L298,220 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="240,248 256,304 272,248 256,262" fill="{c2}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            # Sharp spiked shoulder pauldrons
            f'<polygon points="214,224 156,192 178,250 214,254" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<polygon points="298,224 356,192 334,250 298,254" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Horned phantom knight helmet + glowing eyes (yellow Normal, BLAZING CRIMSON Shiny!)
            f'<circle cx="256" cy="172" r="50" fill="#0f172a" stroke="{S}" stroke-width="8"/>',
            f'<path d="M204,162 L188,108 L228,124 L256,112 L284,124 L324,108 L308,162 L294,206 L282,166 L256,154 L230,166 L218,206 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_highlight(242, 130, 18, 7, -18, 0.30),
            f'<polygon points="222,174 248,184 242,198 220,192" fill="{eye}" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            f'<polygon points="290,174 264,184 270,198 292,192" fill="{eye}" stroke="{S}" stroke-width="4" stroke-linejoin="round"/>',
            f'<circle cx="230" cy="184" r="3.5" fill="#ffffff"/>',
            f'<circle cx="282" cy="184" r="3.5" fill="#ffffff"/>',
        ]
        return s

    if dex == 938:  # Tadbulb: floating electric lightbulb tadpole + screw-base crown cap + wiggly striped tail + glowing aura
        s += [
            # Wiggly dark-and-yellow striped tadpole tail trailing behind right!
            f'<path d="M318,292 C376,282 424,316 406,356 C388,382 350,362 344,332 C338,314 322,312 308,314 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M342,298 L354,332 M368,302 L374,344 M394,318 L392,356" stroke="{c3}" stroke-width="8" stroke-linecap="round"/>',
            # Soft glowing bulb aura ring
            f'<circle cx="236" cy="272" r="118" fill="{c2}" opacity="0.22"/>',
            # Metallic screw-base lightbulb cap perched on top of head!
            f'<path d="M196,174 L208,118 L264,118 L276,174 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<line x1="204" y1="138" x2="268" y2="138" stroke="{S}" stroke-width="6"/>',
            f'<line x1="200" y1="156" x2="272" y2="156" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="236" cy="116" rx="22" ry="12" fill="{c1}" stroke="{S}" stroke-width="6.5"/>',
            # Round glowing lightbulb tadpole body
            f'<circle cx="236" cy="272" r="98" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<ellipse cx="236" cy="306" rx="68" ry="52" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            cel_highlight(198, 224, 34, 16, -24, 0.42),
            cel_shadow("M328,246 C340,308 298,364 236,368 C286,356 318,316 322,252 Z", 0.16),
            # Cheeky wide frog-tadpole eyes & tiny smiling mouth
            *cute_eyes(198, 274, 254, r=14.0, iris=eye, sclera="#ffffff"),
            f'<path d="M214,294 Q236,314 258,294" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
            # Spark lightning bolts zapping near cap
            f'<polygon points="154,148 176,136 168,158 188,152 162,178 168,158" fill="#fef08a" stroke="{S}" stroke-width="3.5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 939:  # Bellibolt: colossal squishy dynamo-frog + GIANT WHITE FALSE-EYE BUMPS on head sides + tiny real face center + yellow belly!
        s += [
            # Stubby frog feet
            f'<ellipse cx="182" cy="396" rx="38" ry="20" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="330" cy="396" rx="38" ry="20" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            # Huge round squishy avocado-frog body!
            f'<path d="M138,292 C132,196 184,132 256,132 C328,132 380,196 374,292 C370,368 320,402 256,402 C192,402 142,368 138,292 Z" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            # Signature elastic yellow/orange rimmed DYNAMO BELLY!
            f'<ellipse cx="256" cy="316" rx="86" ry="64" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="256" cy="318" rx="52" ry="38" fill="#fef08a" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="256" cy="318" r="14" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            cel_shadow("M366,264 C380,334 334,394 256,400 C312,386 350,342 358,270 Z", 0.18),
            # Stubby cute waving frog hands
            f'<path d="M142,296 C106,294 98,328 128,342 L152,330 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M370,296 C406,294 414,328 384,342 L360,330 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # ICONIC MASSIVE WHITE FALSE-EYE BUMPS bulging off the left & right sides of head!
            f'<circle cx="142" cy="182" r="52" fill="{c2}" stroke="{S}" stroke-width="8.5"/>',
            f'<circle cx="142" cy="182" r="36" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="144" cy="182" r="16" fill="{S}"/>',
            f'<circle cx="136" cy="174" r="6" fill="#ffffff"/>',
            f'<circle cx="370" cy="182" r="52" fill="{c2}" stroke="{S}" stroke-width="8.5"/>',
            f'<circle cx="370" cy="182" r="36" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="368" cy="182" r="16" fill="{S}"/>',
            f'<circle cx="360" cy="174" r="6" fill="#ffffff"/>',
            cel_highlight(232, 162, 30, 12, -16, 0.28),
            # REAL TINY ADORABLE EYES & BIG SMILE right between the false eyes!
            *dot_eyes(236, 276, 198, r=6.5, color=eye),
            f'<path d="M214,220 Q256,248 298,220" fill="none" stroke="{S}" stroke-width="6.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 940:  # Wattrel: agile storm-petrel seabird + swept dark wings with bright yellow lightning bands + hooked beak
        s += [
            # Forked tail feathers peeking behind
            f'<polygon points="222,344 176,406 256,374 336,406 290,344" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Swept pointed seabird wings with bright yellow thunder-stripes!
            f'<path d="M206,246 C140,188 76,200 66,242 C108,266 154,284 206,294 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="104,230 156,222 142,250 184,256 128,266" fill="{c2}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<path d="M306,246 C372,188 436,200 446,242 C404,266 358,284 306,294 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="408,230 356,222 370,250 328,256 384,266" fill="{c2}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            # Webbed seabird feet
            f'<polygon points="222,366 206,402 246,402" fill="{eye}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="290,366 266,402 306,402" fill="{eye}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Sleek storm-petrel oval body + white chest
            f'<ellipse cx="256" cy="296" rx="64" ry="74" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<ellipse cx="256" cy="312" rx="44" ry="52" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            # Sleek hooded bird head + yellow forehead flash
            f'<circle cx="256" cy="186" r="56" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<polygon points="236,144 256,120 276,144 256,164" fill="{c2}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            cel_highlight(232, 154, 18, 8, -22, 0.28),
            *cute_eyes(228, 284, 188, r=12.0, iris="#0f172a", sclera="#ffffff"),
            # Hooked yellow-orange seabird beak
            f'<path d="M232,210 Q256,196 280,210 L256,242 Z" fill="{eye}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 941:  # Kilowattrel: majestic frigatebird + huge M-shaped jagged thunder wings + puffed yellow throat-sac + forked tail
        s += [
            # Deeply forked frigatebird swallowtail!
            f'<polygon points="224,330 162,428 242,370 256,386 270,370 350,428 288,330" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # MASSIVE M-SHAPED ANGULAR FRIGATEBIRD WINGS with jagged lightning bolts!
            f'<path d="M214,234 L120,124 L48,208 L108,218 L82,262 L152,256 L212,286 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="122,158 172,208 142,218 182,248 110,238 134,204" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<path d="M298,234 L392,124 L464,208 L404,218 L430,262 L360,256 L300,286 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="390,158 340,208 370,218 330,248 402,238 378,204" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            # Sleek soaring frigatebird body
            f'<ellipse cx="256" cy="292" rx="58" ry="70" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            # ICONIC PUFFED GLOWING YELLOW THROAT-POUCH!
            f'<ellipse cx="256" cy="264" rx="56" ry="44" fill="{c2}" stroke="{S}" stroke-width="7.5"/>',
            cel_highlight(236, 248, 22, 10, -18, 0.36),
            # Sharp swept-crest frigatebird head + fierce eyes + long hooked beak!
            f'<path d="M208,184 C206,138 230,118 256,118 C282,118 306,138 304,184 C300,214 278,228 256,228 C234,228 212,214 208,184 Z" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="222,128 256,92 290,128 256,144" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            *fierce_eyes(228, 284, 174, w=28, h=15, iris="#facc15", sclera="#ffffff"),
            f'<path d="M230,196 Q256,184 282,196 L256,246 Z" fill="{eye}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 942:  # Maschiff: scowling mastiff puppy + massive drooping dark jowls + twin protruding lower tusks + floppy ears
        s += [
            # Stubby curled dark tail behind right
            f'<path d="M334,332 C374,324 390,286 368,266 C350,262 344,284 328,302 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Stout sturdy bulldog paws
            f'<rect x="170" y="346" width="38" height="62" rx="14" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="220" y="354" width="34" height="54" rx="14" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="278" y="354" width="34" height="54" rx="14" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="316" y="346" width="38" height="62" rx="14" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            # Stocky bulldog torso + cream chest
            f'<ellipse cx="256" cy="310" rx="94" ry="70" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<ellipse cx="256" cy="322" rx="52" ry="44" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            cel_shadow("M346,288 C354,338 318,376 256,378 C302,368 332,336 336,292 Z", 0.18),
            # Folded floppy dark mastiff ears!
            f'<path d="M174,174 C132,162 118,214 148,236 L186,216 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M338,174 C380,162 394,214 364,236 L326,216 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Wide scowling puppy head
            f'<ellipse cx="256" cy="202" rx="84" ry="68" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_highlight(224, 158, 28, 11, -18, 0.26),
            # ICONIC HUGE DROOPING DARK JOWLS & UNDERBITE FANGS!
            f'<path d="M174,224 C162,258 188,286 226,274 L256,262 L286,274 C324,286 350,258 338,224 C314,210 198,210 174,224 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="200,254 212,216 228,256" fill="{eye}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<polygon points="284,256 300,216 312,254" fill="{eye}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="222" rx="16" ry="11" fill="#0f172a"/>',
            # Scowling tough-guy eyes!
            *fierce_eyes(216, 296, 188, w=30, h=16, iris="#0f172a", sclera="#ffffff"),
        ]
        return s

    if dex == 943:  # Mabosstiff: imposing godfather mastiff + HUGE spiky white beard/chest ruff + bushy brows + fierce crimson eyes
        s += [
            # Muscular dark-coated body & arched mantle
            f'<path d="M150,282 C148,204 204,186 266,188 C334,190 374,232 370,302 C366,356 322,374 256,374 C190,374 152,344 150,282 Z" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            # Thick sturdy mastiff legs
            f'<rect x="166" y="346" width="44" height="68" rx="14" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="304" y="346" width="44" height="68" rx="14" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            cel_shadow("M362,258 C374,316 336,368 256,372 C310,360 348,324 354,264 Z", 0.22),
            # Dark sleek mob-boss fur mantle draped over shoulders
            f'<path d="M156,226 C188,188 324,188 356,226 L342,294 L256,274 L170,294 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Big drooping mastiff ears
            f'<path d="M168,158 C120,160 112,228 148,244 L182,212 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M344,158 C392,160 400,228 364,244 L330,212 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Broad intimidating godfather mastiff head
            f'<ellipse cx="256" cy="186" rx="84" ry="70" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_highlight(224, 142, 26, 10, -18, 0.24),
            # ICONIC HUGE SPIKY SILVER-WHITE CHIN-BEARD & CHEST RUFF!
            f'<path d="M168,214 L184,296 L216,282 L236,332 L256,306 L276,332 L296,282 L328,296 L344,214 Q256,238 168,214 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Prominent sharp fangs poking from underbite
            f'<polygon points="204,238 214,206 228,240" fill="#ffffff" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<polygon points="284,240 298,206 308,238" fill="#ffffff" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="212" rx="18" ry="12" fill="#0f172a"/>',
            # Fierce crimson eyes beneath dramatic bushy white eyebrows!
            *fierce_eyes(216, 296, 178, w=32, h=16, iris=eye, sclera="#fef08a"),
            f'<path d="M182,152 L240,168 L232,150 L186,136 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<path d="M330,152 L272,168 L280,150 L326,136 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 944:  # Shroodle: tiny round toxic shrew + HUGE saucer yellow eyes + purple/pink spiky forehead crown + pointed venom snout
        s += [
            # Curled ringed toxic shrew tail sweeping right
            f'<path d="M326,336 C384,332 414,284 394,246 C374,234 358,256 368,278 C374,294 352,312 322,312 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M356,304 L374,316 M378,274 L398,280" stroke="{c2}" stroke-width="6" stroke-linecap="round"/>',
            # Tiny shrew paws
            f'<ellipse cx="204" cy="388" rx="24" ry="15" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="308" cy="388" rx="24" ry="15" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            # Plump round shrew body + vivid toxic belly band
            f'<ellipse cx="256" cy="306" rx="88" ry="82" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<ellipse cx="256" cy="326" rx="58" ry="44" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            cel_shadow("M340,282 C348,338 314,384 256,386 C300,374 328,338 332,286 Z", 0.18),
            # Big notched mouse-shrew ears
            f'<circle cx="174" cy="176" r="38" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="176" cy="178" r="18" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="338" cy="176" r="38" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="336" cy="178" r="18" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            # Round shrew head + vivid spiky purple/pink tuft crown!
            f'<circle cx="256" cy="226" r="74" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M196,174 L216,118 L244,154 L264,108 L286,154 L314,126 L316,178 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            cel_highlight(224, 186, 22, 10, -20, 0.28),
            # HUGE HYPNOTIC BRIGHT YELLOW SAUCER EYES!
            f'<circle cx="218" cy="224" r="26" fill="{eye}" stroke="{S}" stroke-width="6.5"/>',
            f'<circle cx="220" cy="224" r="11" fill="{S}"/>',
            f'<circle cx="212" cy="216" r="5" fill="#ffffff"/>',
            f'<circle cx="294" cy="224" r="26" fill="{eye}" stroke="{S}" stroke-width="6.5"/>',
            f'<circle cx="292" cy="224" r="11" fill="{S}"/>',
            f'<circle cx="284" cy="216" r="5" fill="#ffffff"/>',
            # Pointed shrew snout with glowing venom-tipped buck tooth!
            f'<path d="M236,246 L256,282 L276,246 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="276" r="9" fill="{c3}" stroke="{S}" stroke-width="4"/>',
        ]
        return s

    if dex == 945:  # Grafaiai: crouching graffiti aye-aye lemur + huge pointed ears + painted neon mask + elongated paint-dripping finger!
        s += [
            # Long striped curled lemur tail sweeping behind right
            f'<path d="M322,344 C394,344 432,282 406,226 C382,208 358,236 372,268 C382,292 356,314 320,316 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M362,306 L380,322 M386,266 L410,272 M384,234 L402,226" stroke="{c2}" stroke-width="7.5" stroke-linecap="round"/>',
            # Crouched agile aye-aye legs
            f'<path d="M204,334 L170,404 L216,408 L234,352 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M308,334 L342,404 L296,408 L278,352 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Slender graffiti-hoodie torso with neon stripes
            f'<path d="M204,244 C192,304 204,362 256,366 C308,362 320,304 308,244 Z" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M212,284 Q256,312 300,284 M214,316 Q256,342 298,316" fill="none" stroke="{c3}" stroke-width="7" stroke-linecap="round"/>',
            # ICONIC ELONGATED MIDDLE FINGER raised up dripping NEON PAINT!
            f'<path d="M204,264 L132,276 L112,232 L134,224 L152,256 L204,244 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M118,228 L88,162 L106,154 L134,222 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<circle cx="94" cy="148" r="14" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="76" cy="176" r="7" fill="{c2}" stroke="{S}" stroke-width="3"/>',
            # Right arm braced forward
            f'<path d="M308,264 L356,304 L334,324 L298,288 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Oversized spiky-tipped lemur ears with neon paint stripes!
            f'<path d="M196,174 L134,88 L230,136 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M162,126 L192,150" stroke="{c3}" stroke-width="8" stroke-linecap="round"/>',
            f'<path d="M316,174 L378,88 L282,136 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M350,126 L320,150" stroke="{c3}" stroke-width="8" stroke-linecap="round"/>',
            # Hooded aye-aye head + neon painted face-mask + HUGE glowing yellow eyes!
            f'<ellipse cx="256" cy="196" rx="68" ry="60" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M198,196 Q256,162 314,196 Q304,246 256,252 Q208,246 198,196 Z" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            cel_highlight(232, 154, 22, 9, -18, 0.28),
            f'<circle cx="224" cy="198" r="23" fill="{eye}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="224" cy="198" r="10" fill="{S}"/>',
            f'<circle cx="217" cy="191" r="4.5" fill="#ffffff"/>',
            f'<circle cx="288" cy="198" r="23" fill="{eye}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="288" cy="198" r="10" fill="{S}"/>',
            f'<circle cx="281" cy="191" r="4.5" fill="#ffffff"/>',
            f'<path d="M236,232 Q256,246 276,232" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 946:  # Bramblin: rolling thorny tumbleweed orb + crisscrossed dry branches + glowing spectral yellow eyes inside dark hollow
        s += [
            # Outer jagged thorny tumbleweed silhouette branches radiating around orb!
            f'<path d="M126,232 L92,188 L142,196 L136,140 L186,164 L220,108 L254,146 L296,104 L318,158 L374,136 L364,192 L416,184 L384,234 L424,274 L378,298 L406,350 L352,348 L354,398 L302,374 L276,418 L244,380 L198,414 L188,364 L132,378 L148,326 L94,322 L128,278 L88,256 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Lighter dried-twig inner tangle web
            f'<circle cx="256" cy="264" r="108" fill="{c2}" stroke="{S}" stroke-width="7.5"/>',
            # Dark spectral hollow center cavity!
            f'<ellipse cx="256" cy="268" rx="64" ry="54" fill="#1e1b24" stroke="{S}" stroke-width="6"/>',
            # Crisscrossed overlapping thorny tumbleweed vines wrapping around face!
            f'<path d="M150,214 Q256,166 362,218" fill="none" stroke="{c1}" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M150,214 Q256,166 362,218" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
            f'<path d="M148,316 Q256,364 364,312" fill="none" stroke="{c1}" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M148,316 Q256,364 364,312" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
            f'<path d="M188,162 Q158,266 196,366" fill="none" stroke="{c2}" stroke-width="11" stroke-linecap="round"/>',
            f'<path d="M324,162 Q354,266 316,366" fill="none" stroke="{c2}" stroke-width="11" stroke-linecap="round"/>',
            cel_highlight(218, 194, 30, 11, -20, 0.28),
            # Eerie glowing yellow-gold ghost eyes peering from the dark bramble hollow!
            f'<circle cx="228" cy="266" r="18" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="230" cy="266" r="7" fill="{eye}"/>',
            f'<circle cx="222" cy="260" r="4" fill="#ffffff"/>',
            f'<circle cx="284" cy="266" r="18" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="282" cy="266" r="7" fill="{eye}"/>',
            f'<circle cx="276" cy="260" r="4" fill="#ffffff"/>',
            # Spiky dry thorns accent
            f'<polygon points="168,144 192,124 196,154" fill="{c2}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<polygon points="344,144 320,124 316,154" fill="{c2}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 947:  # Brambleghast: massive sinister floating tumbleweed specter + arched thorny crown + gaping dark maw + fiery fierce eyes
        s += [
            # Trailing gnarled ghost-twig tendrils dangling below
            f'<path d="M182,344 L154,422 L196,386 L224,428 L256,388 L288,428 L316,386 L358,422 L330,344 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # MASSIVE JAGGED ARCHED THORNY BRAMBLE BODY & CROWN!
            f'<path d="M108,296 L74,234 L120,214 L88,150 L152,154 L148,96 L208,128 L256,68 L304,128 L364,96 L360,154 L424,150 L392,214 L438,234 L404,296 L422,354 L356,364 L256,392 L156,364 L90,354 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Twisted lighter driftwood inner arch ribs
            f'<path d="M144,292 C126,204 176,128 256,128 C336,128 386,204 368,292 C356,348 312,374 256,374 C200,374 156,348 144,292 Z" fill="{c2}" stroke="{S}" stroke-width="7.5"/>',
            # Gaping haunted dark hollow face cavity with jagged twig teeth!
            f'<path d="M174,244 C172,188 210,164 256,164 C302,164 340,188 338,244 C336,304 298,340 256,340 C214,340 176,304 174,244 Z" fill="#18141e" stroke="{S}" stroke-width="7"/>',
            # Jagged wooden bramble teeth across jaw!
            f'<polygon points="184,284 206,314 226,286 256,322 286,286 306,314 328,284 316,326 256,344 196,326" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Arched thorny brow twigs crisscrossing forehead
            f'<path d="M156,192 Q256,144 356,192" fill="none" stroke="{c1}" stroke-width="16" stroke-linecap="round"/>',
            f'<path d="M156,192 Q256,144 356,192" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
            cel_highlight(218, 152, 28, 10, -20, 0.28),
            # Blazing sinister fiery-red & gold spectral eyes!
            *fierce_eyes(218, 294, 232, w=38, h=22, iris=eye, sclera=c3),
            # Floating ghostly ember wisps
            f'<circle cx="114" cy="122" r="10" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="398" cy="122" r="10" fill="{c3}" stroke="{S}" stroke-width="4"/>',
        ]
        return s

    if dex == 948:  # Toedscool: tall dome woodear mushroom + wavy collar flaps + staring wide eyes + TWO LONG NOODLE RUNNING LEGS!
        s += [
            # ICONIC OUTRAGEOUSLY LONG CURVED NOODLE RUNNING LEGS mid-stride!
            f'<path d="M222,286 C204,344 160,368 122,406 L154,416 C188,382 228,354 246,296 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M290,286 C312,344 354,364 394,398 L364,414 C326,384 284,356 266,296 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Dark mushroom gill underside & wavy collar flaps
            f'<path d="M144,242 C136,288 166,316 204,302 C224,318 256,322 256,322 C256,322 288,318 308,302 C346,316 376,288 368,242 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Pale center mushroom stem face
            f'<ellipse cx="256" cy="252" rx="64" ry="44" fill="{c3}" stroke="{S}" stroke-width="6.5"/>',
            # Tall rounded woodear-mushroom dome cap with wavy brim!
            f'<path d="M146,232 C142,138 190,82 256,82 C322,82 370,138 366,232 C344,248 318,224 294,238 C272,220 240,220 218,238 C194,224 168,248 146,232 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Iconic side-flap gill ear-folds on mushroom cap
            f'<ellipse cx="168" cy="182" rx="22" ry="34" fill="{c3}" stroke="{S}" stroke-width="5.5" opacity="0.88"/>',
            f'<ellipse cx="344" cy="182" rx="22" ry="34" fill="{c3}" stroke="{S}" stroke-width="5.5" opacity="0.88"/>',
            cel_highlight(224, 124, 30, 14, -22, 0.34),
            cel_shadow("M358,166 C372,206 364,234 334,236 C352,216 356,192 352,168 Z", 0.16),
            # Comical wide startled eyes peeking right under mushroom brim!
            *cute_eyes(224, 288, 250, r=14.0, iris=eye, sclera="#ffffff"),
            f'<path d="M242,276 Q256,284 270,276" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 949:  # Toedscruel: towering woodear-jellyfish mushroom + broad yellow/pink flared cap + dual side orbs + 10 splayed dark tentacles!
        s += [
            # Six prominent splayed dark walking mushroom-tentacles rooted below!
            f'<path d="M188,274 C146,322 106,368 88,408 L120,414 C142,374 176,334 210,290 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M214,284 C190,342 166,378 158,418 L190,418 C202,380 222,344 236,294 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M242,290 C236,348 230,384 228,420 L256,420 L262,292 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M270,290 C276,348 282,384 284,420 L256,420 L250,292 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M298,284 C322,342 346,378 354,418 L322,418 C310,380 290,344 276,294 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M324,274 C366,322 406,368 424,408 L392,414 C370,374 336,334 302,290 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Pale frilled gill collar under cap
            f'<path d="M150,248 Q256,312 362,248 L346,282 Q256,330 166,282 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Central dark head-stem cavity
            f'<ellipse cx="256" cy="248" rx="64" ry="44" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            # ICONIC BROAD FLARED TIERED WOOD-EAR MUSHROOM CAP (bright yellow Normal, VIVID MAGENTA Shiny!)
            f'<path d="M112,232 C106,144 170,84 256,84 C342,84 406,144 400,232 C370,256 322,226 256,238 C190,226 142,256 112,232 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Dark inner cap ridge + signature glowing side orbs!
            f'<path d="M188,108 Q256,146 324,108" fill="none" stroke="{c1}" stroke-width="10" stroke-linecap="round"/>',
            f'<circle cx="164" cy="176" r="28" fill="{c3}" stroke="{S}" stroke-width="6.5"/>',
            f'<circle cx="348" cy="176" r="28" fill="{c3}" stroke="{S}" stroke-width="6.5"/>',
            cel_highlight(236, 122, 34, 12, -16, 0.36),
            # Sharp menacing eyes beneath cap brim!
            *fierce_eyes(226, 286, 250, w=28, h=15, iris=eye, sclera="#ffffff"),
            f'<polygon points="244,274 256,294 268,274" fill="{c3}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 950:  # Klawf: wide rocky ambush crab + TWO HUGE JAGGED PINCERS raised high + fuzzy hair tufts + googly stalk-eyes!
        s += [
            # Six splayed spiky crab legs on left & right!
            f'<path d="M168,314 L102,324 L76,374" fill="none" stroke="{S}" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M168,314 L102,324 L76,374" fill="none" stroke="{c1}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M182,344 L124,368 L112,414" fill="none" stroke="{S}" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M182,344 L124,368 L112,414" fill="none" stroke="{c1}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M344,314 L410,324 L436,374" fill="none" stroke="{S}" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M344,314 L410,324 L436,374" fill="none" stroke="{c1}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M330,344 L388,368 L400,414" fill="none" stroke="{S}" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M330,344 L388,368 L400,414" fill="none" stroke="{c1}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>',
            # ICONIC HUGE JAGGED CRAB PINCERS raised high on both sides!
            f'<path d="M174,254 L124,202 C82,196 68,142 104,104 L132,146 L160,112 C188,146 178,196 156,214 L196,244 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M338,254 L388,202 C430,196 444,142 408,104 L380,146 L352,112 C324,146 334,196 356,214 L316,244 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Cream fuzzy hair tufts at claw wrists!
            f'<path d="M134,218 L118,236 L144,238 L138,254 L164,242 Z" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<path d="M378,218 L394,236 L368,238 L374,254 L348,242 Z" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            # Wide rocky jagged crab shell carapace!
            f'<path d="M148,292 C142,216 192,174 256,174 C320,174 370,216 364,292 C358,354 314,376 256,376 C198,376 154,354 148,292 Z" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M180,322 Q256,364 332,322 L322,358 Q256,384 190,358 Z" fill="{c2}" stroke="{S}" stroke-width="5.5"/>',
            cel_highlight(224, 212, 34, 14, -18, 0.28),
            cel_shadow("M356,262 C368,318 326,370 256,374 C308,362 342,324 350,266 Z", 0.18),
            # ICONIC PROTRUDING GOOGLY STALK-EYES perched atop crab head!
            f'<circle cx="216" cy="176" r="28" fill="#ffffff" stroke="{S}" stroke-width="7.5"/>',
            f'<circle cx="216" cy="176" r="12" fill="{eye}"/>',
            f'<circle cx="210" cy="170" r="4.5" fill="#ffffff"/>',
            f'<circle cx="296" cy="176" r="28" fill="#ffffff" stroke="{S}" stroke-width="7.5"/>',
            f'<circle cx="296" cy="176" r="12" fill="{eye}"/>',
            f'<circle cx="290" cy="170" r="4.5" fill="#ffffff"/>',
            # Grumpy zigzag rock-crab mouth!
            f'<path d="M206,274 L224,262 L242,276 L256,262 L270,276 L288,262 L306,274" fill="none" stroke="{S}" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 951:  # Capsakid: tiny chili-pepper hatchling + curved pepper-stem beanie cap + single prominent buck tooth!
        s += [
            # Little stubby pepper tail behind right
            f'<path d="M312,344 C354,344 374,316 356,298 C340,294 330,316 312,324 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Cute stubby lizard feet
            f'<ellipse cx="214" cy="396" rx="28" ry="18" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="298" cy="396" rx="28" ry="18" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            # Plump round pepper hatchling belly
            f'<ellipse cx="256" cy="330" rx="68" ry="62" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<ellipse cx="256" cy="340" rx="44" ry="42" fill="{c3}" opacity="0.55"/>',
            cel_shadow("M320,308 C326,352 296,388 256,390 C290,380 310,348 312,312 Z", 0.16),
            # Tiny waving hatchling arms
            f'<path d="M192,302 C156,296 146,326 172,338 L198,326 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M320,302 C356,296 366,326 340,338 L314,326 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Big round lizard head
            f'<circle cx="256" cy="212" r="76" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_highlight(224, 178, 24, 10, -20, 0.28),
            # ICONIC PEPPER-STEM BEANIE CAP with curved stalk perched atop head!
            f'<path d="M174,186 C174,132 212,114 256,114 C300,114 338,132 338,186 L312,170 L284,188 L256,166 L228,188 L200,170 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M256,116 C256,82 284,66 308,78 C312,92 294,100 278,100 C272,108 268,116 266,120 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Expressive mischievous eyes + wide grin + SINGLE ICONIC BUCK TOOTH!
            *cute_eyes(220, 292, 214, r=14.0, iris=eye, sclera="#ffffff"),
            f'<path d="M214,244 Q256,274 298,244" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
            f'<rect x="246" y="250" width="20" height="22" rx="4" fill="#ffffff" stroke="{S}" stroke-width="4.5"/>',
        ]
        return s

    if dex == 952:  # Scovillain: UNMISTAKABLE TWO-HEADED PEPPER MONSTER (RED left head + GREEN right head + leafy/blue skirt)!
        s += [
            # Sturdy bipedal legs
            f'<path d="M204,344 L188,414 L232,414 L242,354 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M270,354 L280,414 L324,414 L308,344 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Leafy waist skirt (deep green Normal, ELECTRIC BLUE Shiny!)
            f'<path d="M188,284 L152,366 L206,352 L256,374 L306,352 L360,366 L324,284 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Central pepper torso with clawed arms
            f'<path d="M204,224 L196,304 Q256,322 316,304 L308,224 Z" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M198,256 L138,282 L152,306 L202,286 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M314,256 L374,282 L360,306 L310,286 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # LEFT HEAD: FIERY HABANERO-RED PEPPER DRAGON HEAD!
            f'<path d="M236,240 C196,246 132,232 110,186 C94,144 134,102 184,114 C220,122 246,158 244,202 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M148,118 L128,84 L168,108 L184,82 L194,116 Z" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Red head fierce eye + snarling toothy jaw
            f'<polygon points="146,158 192,166 184,186 146,178" fill="{eye}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<circle cx="168" cy="172" r="5" fill="{S}"/>',
            f'<path d="M126,196 L146,214 L164,198 L184,214 L204,198" fill="none" stroke="#ffffff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>',
            # RIGHT HEAD: SPICY JALAPEÑO-GREEN PEPPER DRAGON HEAD!
            f'<path d="M276,240 C316,246 380,232 402,186 C418,144 378,102 328,114 C292,122 266,158 268,202 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M364,118 L384,84 L344,108 L328,82 L318,116 Z" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Green head fierce eye + snarling toothy jaw
            f'<polygon points="366,158 320,166 328,186 366,178" fill="{eye}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<circle cx="344" cy="172" r="5" fill="{S}"/>',
            f'<path d="M386,196 L366,214 L348,198 L328,214 L308,198" fill="none" stroke="#ffffff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>',
            cel_highlight(156, 134, 20, 8, -24, 0.28),
            cel_highlight(344, 134, 20, 8, 24, 0.28),
        ]
        return s

    if dex == 953:  # Rellor: adorable little scarab beetle pushing a HUGE spherical mud/SOLID-GOLD ball larger than itself!
        s += [
            # HUGE SPHERICAL MUD / SOLID-GOLD BALL rolled in foreground-right!
            f'<circle cx="304" cy="274" r="118" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            # Sculpted packed earth / gleaming gold facets on the giant sphere
            f'<path d="M224,224 Q264,196 314,214 M246,326 Q304,352 368,314 M336,192 Q378,224 388,274" fill="none" stroke="{S}" stroke-width="5.5" opacity="0.45" stroke-linecap="round"/>',
            f'<ellipse cx="268" cy="232" rx="28" ry="18" fill="{c3}" opacity="0.55" transform="rotate(-24 268 232)"/>',
            cel_highlight(256, 212, 34, 14, -24, 0.40),
            cel_shadow("M414,242 C426,314 378,386 304,390 C356,376 396,328 404,248 Z", 0.20),
            # Little Rellor scarab beetle pushing enthusiastically from left!
            f'<path d="M168,314 L198,290 M176,342 L206,332 M132,374 L106,406 M158,382 L152,414" stroke="{S}" stroke-width="15" stroke-linecap="round"/>',
            f'<path d="M168,314 L198,290 M176,342 L206,332 M132,374 L106,406 M158,382 L152,414" stroke="{c1}" stroke-width="7.5" stroke-linecap="round"/>',
            # Compact armored scarab abdomen & head
            f'<ellipse cx="144" cy="342" rx="46" ry="38" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="156" cy="288" r="36" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            # Cute golden scarab horn crest
            f'<polygon points="140,256 156,226 172,256" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            cel_highlight(144, 274, 12, 6, -20, 0.30),
            *cute_eyes(142, 174, 288, r=9.5, iris=eye, sclera="#ffffff"),
            f'<path d="M148,308 Q158,316 168,308" fill="none" stroke="{S}" stroke-width="4" stroke-linecap="round"/>',
        ]
        return s

    if dex == 954:  # Rabsca: levitating Egyptian winged sacred scarab floating ABOVE a glowing purple cosmic orb with inner star-embryo!
        s += [
            # Glowing cosmic psychic aura behind orb
            f'<circle cx="256" cy="316" r="118" fill="{c1}" opacity="0.22"/>',
            # ICONIC MYSTICAL COSMIC PSYCHIC ORB cradled below!
            f'<circle cx="256" cy="316" r="96" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            # Swirling cosmic energy rings & curled glowing embryo silhouette inside sphere!
            f'<path d="M174,296 Q256,256 338,296 Q256,344 174,296 Z" fill="{c3}" opacity="0.35"/>',
            f'<path d="M226,304 C222,272 268,266 280,294 C290,318 268,348 242,344 C224,340 228,318 244,316" fill="none" stroke="{eye}" stroke-width="9" stroke-linecap="round"/>',
            f'<circle cx="252" cy="296" r="12" fill="#f8fafc" opacity="0.88"/>',
            cel_highlight(218, 266, 28, 12, -24, 0.42),
            cel_shadow("M346,292 C356,348 314,408 256,410 C302,398 336,356 340,296 Z", 0.22),
            # ORNATE SPREAD EGYPTIAN SCARAB WINGS flanking the floating scarab above!
            f'<path d="M214,178 C156,118 82,126 68,178 C98,208 158,218 214,204 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M108,174 L178,176 M124,192 L184,190" stroke="{c3}" stroke-width="5.5" stroke-linecap="round"/>',
            f'<path d="M298,178 C356,118 430,126 444,178 C414,208 354,218 298,204 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M404,174 L334,176 M388,192 L328,190" stroke="{c3}" stroke-width="5.5" stroke-linecap="round"/>',
            # Levitating sacred scarab beetle perched majestically atop the orb!
            f'<ellipse cx="256" cy="186" rx="54" ry="44" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            # Ornate golden horned pharaoh headdress
            f'<path d="M218,154 L204,104 L238,136 L256,96 L274,136 L308,104 L294,154 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="134" r="10" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            # Glowing cyan psychic scarab eyes
            f'<ellipse cx="232" cy="188" rx="12" ry="8" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            f'<ellipse cx="280" cy="188" rx="12" ry="8" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            # Scarab legs cradling top of cosmic sphere
            f'<path d="M216,218 L206,252 M296,218 L306,252" stroke="{S}" stroke-width="10" stroke-linecap="round"/>',
        ]
        return s

    if dex == 955:  # Flittle: tiny floating frilled chick + flared pink/mint petal-skirt + tufted head + wide blinking eyes!
        s += [
            # Soft psychic levitation glow below
            f'<ellipse cx="256" cy="396" rx="68" ry="14" fill="{c2}" opacity="0.35"/>',
            # Lower brown/amber frill tips & tiny dangling chick feet
            f'<path d="M168,314 L184,358 L218,338 L256,368 L294,338 L328,358 L344,314 Z" fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<circle cx="234" cy="378" r="11" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="278" cy="378" r="11" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            # ICONIC FLARED RUFFLED PETAL SKIRT (pink Normal, MINT GREEN Shiny!)
            f'<path d="M164,254 C128,284 128,324 166,334 C194,344 224,330 256,344 C288,330 318,344 346,334 C384,324 384,284 348,254 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M166,302 Q212,326 256,308 Q300,326 346,302" fill="none" stroke="#ffffff" stroke-width="5" opacity="0.45" stroke-linecap="round"/>',
            # Cute pale-yellow floating chick upper body & tufted bob head!
            f'<path d="M174,244 C170,174 206,136 256,136 C306,136 342,174 338,244 C334,284 298,302 256,302 C214,302 178,284 174,244 Z" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            # Curly crown feather tuft on top!
            f'<path d="M236,138 C222,98 254,82 266,116 C280,92 304,114 282,140 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            cel_highlight(222, 174, 26, 12, -20, 0.36),
            cel_shadow("M332,208 C342,258 308,296 256,300 C296,290 322,258 326,214 Z", 0.14),
            # Tiny wide cute eyes + little orange beak + rosy cheeks
            *cute_eyes(222, 290, 224, r=12.5, iris=eye, sclera="#ffffff", blush="#fb7185"),
            f'<polygon points="244,244 256,262 268,244" fill="{c3}" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 956:  # Espathra: regal Cleopatra psychic ostrich + sculpted geometric bob-wig crest + dramatic ruffled frill-wings + long legs!
        s += [
            # Tall slender ostrich legs
            f'<path d="M232,332 L212,422 M280,332 L300,422" stroke="{S}" stroke-width="18" stroke-linecap="round"/>',
            f'<path d="M232,332 L212,422 M280,332 L300,422" stroke="{c1}" stroke-width="9" stroke-linecap="round"/>',
            f'<polygon points="196,420 226,420 212,406" fill="{c1}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<polygon points="286,420 316,420 300,406" fill="{c1}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            # EXTRAVAGANT LAYERED RUFFLED CAPE-WINGS flared majestically on both sides!
            f'<path d="M214,234 C132,206 78,244 96,314 C128,344 176,344 218,324 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M108,284 Q152,318 206,296" fill="none" stroke="{c3}" stroke-width="11" stroke-linecap="round"/>',
            f'<path d="M122,256 Q164,282 210,268" fill="none" stroke="{c2}" stroke-width="9" stroke-linecap="round"/>',
            f'<path d="M298,234 C380,206 434,244 416,314 C384,344 336,344 294,324 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M404,284 Q360,318 306,296" fill="none" stroke="{c3}" stroke-width="11" stroke-linecap="round"/>',
            f'<path d="M390,256 Q348,282 302,268" fill="none" stroke="{c2}" stroke-width="9" stroke-linecap="round"/>',
            # Regal ostrich chest & crisp white neckline
            f'<ellipse cx="256" cy="296" rx="64" ry="62" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<ellipse cx="256" cy="298" rx="40" ry="44" fill="#f8fafc" stroke="{S}" stroke-width="5"/>',
            # ICONIC CLEOPATRA GEOMETRIC BOB-CUT HEADDRESS CREST!
            f'<path d="M168,204 C156,122 198,74 256,74 C314,74 356,122 344,204 L318,224 L298,176 L214,176 L194,224 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M188,128 Q256,102 324,128" fill="none" stroke="{c3}" stroke-width="10" stroke-linecap="round"/>',
            cel_highlight(232, 102, 26, 9, -14, 0.34),
            # Graceful white ostrich face + haughty glamorous eyes + sleek yellow beak!
            f'<ellipse cx="256" cy="184" rx="46" ry="48" fill="#f8fafc" stroke="{S}" stroke-width="7.5"/>',
            *fierce_eyes(232, 280, 178, w=26, h=14, iris=c3, sclera="#ffffff"),
            f'<polygon points="238,204 256,232 274,204 256,196" fill="{c1}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 957:  # Tinkatink: tiny energetic pink fairy gremlin + swirled hair tuft + oversized handmade rattle-hammer!
        s += [
            # Oversized handmade metal RATTLE-HAMMER swung enthusiastically on right!
            f'<line x1="296" y1="306" x2="386" y2="174" stroke="{S}" stroke-width="20" stroke-linecap="round"/>',
            f'<line x1="296" y1="306" x2="386" y2="174" stroke="{c2}" stroke-width="10" stroke-linecap="round"/>',
            f'<rect x="334" y="108" width="106" height="68" rx="18" transform="rotate(-32 387 142)" fill="{c2}" stroke="{S}" stroke-width="8.5"/>',
            f'<circle cx="386" cy="142" r="14" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            cel_highlight(368, 122, 18, 7, -32, 0.38),
            # Cute tiny fairy legs & flared baby tunic
            f'<ellipse cx="192" cy="398" rx="22" ry="15" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            f'<ellipse cx="258" cy="398" rx="22" ry="15" fill="{c1}" stroke="{S}" stroke-width="7.5"/>',
            f'<path d="M180,296 L158,384 Q225,404 292,384 L270,296 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Energetic pink arms reaching out to hold hammer handle
            f'<path d="M184,306 L142,286 L152,268 L194,286 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M266,306 L312,292 L308,314 L264,324 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Swirled oversized pink-and-lavender hair tuft crest!
            f'<path d="M168,186 C140,126 198,84 246,118 C272,92 316,120 288,176 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Cute round pink gremlin head + fierce-cute bright eyes + cheeky tooth!
            f'<circle cx="224" cy="226" r="68" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M164,196 Q196,174 224,198 Q252,174 284,196 L278,168 Q224,142 170,168 Z" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            cel_highlight(200, 182, 22, 10, -20, 0.32),
            *cute_eyes(196, 252, 228, r=13.5, iris=eye, sclera="#ffffff"),
            f'<path d="M206,258 Q224,274 242,258" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
            f'<polygon points="214,262 222,274 230,264" fill="#ffffff" stroke="{S}" stroke-width="3.5"/>',
        ]
        return s

    if dex == 958:  # Tinkatuff: feisty pink fairy smith + long twin pigtails + hefty bolted forged hammer resting over shoulder!
        s += [
            # HEFTY BOLTED FORGED WAR-HAMMER hoisted dramatically across back/shoulder!
            f'<line x1="162" y1="324" x2="368" y2="162" stroke="{S}" stroke-width="24" stroke-linecap="round"/>',
            f'<line x1="162" y1="324" x2="368" y2="162" stroke="{c2}" stroke-width="13" stroke-linecap="round"/>',
            f'<path d="M308,92 L426,118 L404,224 L286,198 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<rect x="328" y="128" width="66" height="58" rx="8" transform="rotate(13 361 157)" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="322" cy="112" r="7" fill="#f8fafc" stroke="{S}" stroke-width="3.5"/>',
            f'<circle cx="404" cy="130" r="7" fill="#f8fafc" stroke="{S}" stroke-width="3.5"/>',
            cel_highlight(348, 122, 20, 8, 12, 0.36),
            # Long twin swept fairy pigtails!
            f'<path d="M168,196 C110,204 86,258 118,308 C140,294 156,262 178,242 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M268,196 C318,214 334,262 308,306 C288,290 274,262 258,242 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Feisty legs & flared smith tunic
            f'<path d="M192,346 L178,414 L212,414 L220,352 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M236,352 L244,414 L278,414 L264,346 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M188,266 L164,358 Q228,382 292,358 L268,266 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<rect x="188" y="302" width="80" height="18" rx="6" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            # Confident arms gripping hammer shaft
            f'<path d="M192,280 L144,308 L160,330 L204,306 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M264,280 L302,248 L314,270 L272,302 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Head + bangs + mischievous smirk!
            f'<circle cx="228" cy="204" r="60" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M168,184 L198,162 L228,186 L258,162 L288,184 C282,138 174,138 168,184 Z" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            *fierce_eyes(202, 254, 206, w=26, h=16, iris=eye, sclera="#ffffff"),
            f'<path d="M210,236 Q228,252 246,234" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 959:  # Tinkaton: small badass pink gremlin + COLOSSAL RIVETED SCRAP-METAL WAR-HAMMER towering across the entire canvas!
        s += [
            # MASSIVE ICONIC SCRAP-METAL COLOSSAL WAR-HAMMER spanning behind/above Tinkaton!
            f'<line x1="126" y1="364" x2="364" y2="188" stroke="{S}" stroke-width="28" stroke-linecap="round"/>',
            f'<line x1="126" y1="364" x2="364" y2="188" stroke="{c2}" stroke-width="16" stroke-linecap="round"/>',
            # Colossal riveted iron hammer-head with scrap armor plates!
            f'<path d="M242,74 L436,116 L402,272 L208,230 Z" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="274,98 408,128 386,232 252,202" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Scrap-metal bolts & Corviknight-steel plates!
            f'<circle cx="268" cy="106" r="8" fill="#f8fafc" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="408" cy="136" r="8" fill="#f8fafc" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="238" cy="212" r="8" fill="#f8fafc" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="382" cy="242" r="8" fill="#f8fafc" stroke="{S}" stroke-width="4"/>',
            f'<path d="M306,120 L356,216 M358,132 L302,202" stroke="{S}" stroke-width="5.5" opacity="0.45" stroke-linecap="round"/>',
            cel_highlight(324, 126, 36, 12, 12, 0.36),
            # Flowing grand twin pink hair tails!
            f'<path d="M138,242 C82,256 64,322 104,376 C128,354 140,318 156,288 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M244,242 C292,262 308,322 276,374 C254,352 246,318 234,288 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Tinkaton's small triumphant stance in front-left!
            f'<path d="M158,360 L146,420 L180,420 L186,366 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M202,366 L208,420 L242,420 L230,360 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M156,294 L136,374 Q194,394 252,374 L232,294 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M156,314 L106,336 L118,360 L166,338 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M232,314 L274,286 L286,308 L242,336 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Badass cheeky pink gremlin head + jagged bangs + wicked grin!
            f'<circle cx="194" cy="246" r="56" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M138,228 L166,204 L194,230 L222,204 L250,228 C246,184 142,184 138,228 Z" fill="#fbcfe8" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            *fierce_eyes(170, 218, 248, w=25, h=15, iris=eye, sclera="#ffffff"),
            f'<path d="M174,274 Q194,292 214,274 Z" fill="#991b1b" stroke="{S}" stroke-width="4.5" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 960:  # Wiglett: long slender S-curved garden eel poking from rocky coastal mound + huge bulbous pink/purple nose!
        s += [
            # Coastal rocky burrow mound base with sculpted rock facets!
            f'<path d="M116,406 C112,356 154,328 206,334 C236,310 296,312 324,338 C374,334 404,362 396,406 Z" fill="{c3}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="134,398 164,354 202,398" fill="#475569" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<polygon points="314,398 344,356 378,398" fill="#475569" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="348" rx="54" ry="18" fill="#1e293b" stroke="{S}" stroke-width="5"/>',
            # ICONIC LONG SLENDER GRACEFULLY S-CURVED GARDEN EEL BODY!
            f'<path d="M214,354 C202,296 276,258 286,204 C296,154 274,102 232,106 C192,110 182,154 198,196 C214,238 164,288 176,354 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M174,348 Q210,334 246,352 L240,368 Q204,354 176,368 Z" fill="{c3}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            cel_highlight(218, 134, 18, 9, -22, 0.40),
            cel_shadow("M274,142 C292,188 264,242 224,292 C254,252 280,204 270,148 Z", 0.16),
            # Cute little attentive bead eyes perched near top of eel head
            *dot_eyes(212, 250, 146, r=7.5, color=eye),
            # ICONIC HUGE BULBOUS ROUND PINK/PURPLE GARDEN-EEL NOSE!
            f'<ellipse cx="232" cy="182" rx="36" ry="24" fill="{c2}" stroke="{S}" stroke-width="7.5"/>',
            cel_highlight(218, 172, 12, 5, -18, 0.42),
            # Splash wave arcs & coastal pebbles near burrow
            f'<path d="M108,322 Q132,306 154,326" fill="none" stroke="#bae6fd" stroke-width="6" stroke-linecap="round"/>',
            f'<path d="M358,326 Q380,308 402,324" fill="none" stroke="#bae6fd" stroke-width="6" stroke-linecap="round"/>',
            f'<circle cx="146" cy="340" r="10" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="366" cy="344" r="12" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
        ]
        return s

    if dex == 961:  # Wugtrio: THREE long twisting red/blue garden eels emerging dynamically from coastal rock cluster + white/gold bulbous noses!
        s += [
            # Coastal jagged rock cluster base!
            f'<path d="M98,408 C98,354 148,320 206,326 C244,298 308,302 338,332 C384,332 418,362 412,408 Z" fill="{c3}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="132,396 158,348 192,396" fill="#334155" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<polygon points="326,396 356,352 388,396" fill="#334155" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            # LEFT TWISTING EEL curving out left!
            f'<path d="M174,344 C156,288 104,242 120,188 C134,152 178,158 184,194 C190,234 214,284 216,342 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="146" cy="206" rx="26" ry="18" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            *dot_eyes(134, 162, 180, r=5.5, color=eye),
            # RIGHT TWISTING EEL curving out right!
            f'<path d="M338,344 C356,288 408,242 392,188 C378,152 334,158 328,194 C322,234 298,284 296,342 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="366" cy="206" rx="26" ry="18" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            *dot_eyes(350, 378, 180, r=5.5, color=eye),
            # CENTER TALLEST EEL rising majestically in the middle!
            f'<path d="M226,348 C218,266 232,184 228,128 C226,90 286,90 284,128 C280,184 294,266 286,348 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(244, 114, 16, 7, -18, 0.36),
            f'<ellipse cx="256" cy="158" rx="30" ry="20" fill="{c2}" stroke="{S}" stroke-width="6.5"/>',
            *dot_eyes(240, 272, 128, r=6.5, color=eye),
            # Foreground rock rim hiding burrow holes
            f'<path d="M138,358 Q256,330 374,358 L364,398 Q256,386 148,398 Z" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
        ]
        return s

    if dex == 962:  # Bombirdier: menacing black-and-white stork + huge spread wings + long crimson/gray spear beak gripping white ROCK-FILLED APRON POUCH!
        s += [
            # Huge spread black-and-white stork wings!
            f'<path d="M214,226 C138,144 64,154 48,224 C86,258 148,274 214,264 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M214,226 C164,178 118,182 104,218 C136,236 174,242 214,240 Z" fill="{c1}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M298,226 C374,144 448,154 464,224 C426,258 364,274 298,264 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M298,226 C348,178 394,182 408,218 C376,236 338,242 298,240 Z" fill="{c1}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Long slender stork legs dangling below
            f'<path d="M230,334 L214,424 M282,334 L298,424" stroke="{c3}" stroke-width="12" stroke-linecap="round"/>',
            f'<path d="M230,334 L214,424 M282,334 L298,424" stroke="{S}" stroke-width="4" stroke-linecap="round"/>',
            # White stork torso
            f'<ellipse cx="256" cy="276" rx="58" ry="64" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            # ICONIC WHITE FEATHER-APRON POUCH bulging with heavy boulders held in front!
            f'<path d="M204,274 C194,344 212,394 256,396 C300,394 318,344 308,274 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="240" cy="356" r="20" fill="#64748b" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="274" cy="362" r="18" fill="#475569" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="256" cy="338" r="16" fill="#94a3b8" stroke="{S}" stroke-width="4.5"/>',
            # Sleek white stork head with menacing dark hood & sharp eyes!
            f'<circle cx="256" cy="172" r="52" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M206,162 C210,122 238,114 256,114 C274,114 302,122 306,162 L288,154 L256,140 L224,154 Z" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            *fierce_eyes(232, 280, 174, w=24, h=13, iris=eye, sclera="#ffffff"),
            # Long sharp spear-like stork beak pinching the top of the rock apron!
            f'<polygon points="234,194 256,284 278,194 256,184" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            cel_highlight(248, 214, 6, 18, -6, 0.30),
        ]
        return s

    if dex == 963:  # Finizen: playful leaping chibi ocean dolphin + curved dorsal fin + LUMINOUS WATER-RING HALO around its tail!
        s += [
            # ICONIC LUMINOUS WATER-RING HALO encircling the leaping dolphin's tail!
            f'<ellipse cx="364" cy="316" rx="48" ry="26" transform="rotate(-32 364 316)" fill="none" stroke="{c3}" stroke-width="14" opacity="0.88"/>',
            f'<ellipse cx="364" cy="316" rx="48" ry="26" transform="rotate(-32 364 316)" fill="none" stroke="#ffffff" stroke-width="4.5" opacity="0.65"/>',
            # Crescent dolphin tail flukes bursting through water ring!
            f'<path d="M352,312 L416,282 C412,310 398,324 378,330 C398,348 408,368 402,390 L342,344 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Curved dorsal fin on back
            f'<path d="M236,164 C244,104 294,102 308,152 C292,164 268,176 248,184 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Sleek arched leaping chibi dolphin body!
            f'<path d="M126,258 C122,196 178,154 252,164 C324,174 368,236 370,312 C340,334 304,334 268,314 C226,294 176,304 126,258 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Crisp white dolphin belly curve
            f'<path d="M138,262 C188,282 246,274 312,318 C274,332 222,320 176,302 C152,292 140,278 138,262 Z" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Rounded bottlenose dolphin snout!
            f'<path d="M136,244 C96,246 84,268 106,282 C126,292 152,284 166,272 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Cute pectoral dolphin flippers
            f'<path d="M214,284 C194,332 214,364 242,350 C252,334 250,308 244,290 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            cel_highlight(206, 194, 34, 13, -18, 0.36),
            cel_shadow("M312,216 C350,248 364,286 362,312 C346,284 328,252 302,226 Z", 0.16),
            # Happy bright dolphin eyes + rosy cheek blush + playful smile!
            *cute_eyes(164, 212, 232, r=13.0, iris=eye, sclera="#ffffff", blush="#f472b6"),
            f'<path d="M126,272 Q154,282 178,268" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
            # Sparkling water droplets
            f'<circle cx="408" cy="248" r="9" fill="{c3}" stroke="{S}" stroke-width="3.5"/>',
            f'<circle cx="332" cy="368" r="8" fill="{c3}" stroke="{S}" stroke-width="3.5"/>',
        ]
        return s

    if dex == 964:  # Palafin: heroic superhero dolphin + ICONIC BRIGHT PINK HEART ON CHEST + stylized fin-crest + glowing water-ring halo!
        s += [
            # Shimmering heroic water-ring halo around tail flukes!
            f'<ellipse cx="364" cy="322" rx="52" ry="28" transform="rotate(-28 364 322)" fill="none" stroke="{eye}" stroke-width="15" opacity="0.90"/>',
            f'<ellipse cx="364" cy="322" rx="52" ry="28" transform="rotate(-28 364 322)" fill="none" stroke="#ffffff" stroke-width="4.5" opacity="0.72"/>',
            # Swept heroic crescent tail flukes
            f'<path d="M348,318 L424,280 C418,314 402,332 378,338 C402,358 412,382 404,404 L336,348 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Bold swept hero dorsal fin with light stripe
            f'<path d="M236,158 C246,92 308,90 322,148 C302,164 274,174 252,182 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M264,126 Q288,124 302,148" fill="none" stroke="{eye}" stroke-width="7" stroke-linecap="round"/>',
            # Dynamic upright heroic leaping dolphin body!
            f'<path d="M132,236 C126,164 188,136 258,154 C332,174 374,242 368,320 C334,344 294,344 256,322 C206,294 148,294 132,236 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Crisp white superhero chest/belly!
            f'<path d="M144,242 C192,268 248,266 306,326 C262,344 206,332 166,300 C148,284 140,262 144,242 Z" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # ICONIC BRIGHT MAGENTA-PINK HEART EMBLEM right on Palafin's chest!
            f'<path d="M216,282 C204,264 178,270 182,292 C186,308 216,326 216,326 C216,326 246,308 250,292 C254,270 228,264 216,282 Z" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Heroic dolphin snout + confident smirk!
            f'<path d="M140,222 C96,226 84,250 108,266 C130,276 156,266 170,254 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Sleek heroic pectoral flippers
            f'<path d="M244,284 C232,338 258,370 286,352 C294,334 286,306 274,288 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            cel_highlight(208, 174, 34, 13, -18, 0.36),
            # Confident superhero dolphin eyes!
            *fierce_eyes(168, 222, 214, w=28, h=15, iris=eye, sclera="#ffffff"),
            f'<path d="M126,254 Q156,266 184,250" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
        return s

    if dex == 965:  # Varoom: floating single-cylinder metallic/GOLD engine monster + twin exhaust tailpipes + glowing cyan flames + big single headlight eye!
        s += [
            # Glowing toxic cyan-blue exhaust flames blasting from twin tailpipes!
            f'<path d="M352,204 C404,166 444,186 426,224 C452,226 446,262 406,258 L356,248 Z" fill="{eye}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M352,294 C404,282 444,306 422,340 C442,354 422,382 384,364 L348,334 Z" fill="{eye}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Twin heavy curved iron exhaust tailpipes on right!
            f'<path d="M304,228 L374,200 L386,238 L314,264 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M304,296 L376,304 L370,342 L298,330 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Rocky/metallic intake manifold & top piston cylinder head!
            f'<path d="M168,176 L184,114 L298,114 L314,176 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<line x1="184" y1="138" x2="298" y2="138" stroke="{c1}" stroke-width="7"/>',
            f'<line x1="178" y1="158" x2="304" y2="158" stroke="{c1}" stroke-width="7"/>',
            # Main metallic silver / SOLID GOLD engine-block body!
            f'<path d="M138,244 C134,184 182,162 248,162 C314,162 346,196 344,268 C342,338 302,374 236,374 C168,374 140,322 138,244 Z" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            # Metallic engine grill plates & bolts
            f'<rect x="164" y="308" width="144" height="44" rx="10" fill="{c2}" stroke="{S}" stroke-width="6.5"/>',
            f'<path d="M180,314 L194,344 L212,314 L232,344 L252,314 L272,344 L292,314" fill="none" stroke="{c1}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>',
            cel_highlight(202, 192, 32, 13, -18, 0.42),
            cel_shadow("M334,236 C346,298 312,366 238,372 C288,360 322,316 328,242 Z", 0.20),
            # ICONIC MENACING SINGLE HEADLIGHT-EYE ringed in bright yellow!
            f'<circle cx="222" cy="248" r="44" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="222" cy="248" r="28" fill="#ffffff" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="218" cy="248" r="14" fill="{S}"/>',
            f'<circle cx="210" cy="238" r="6" fill="#ffffff"/>',
            # Front metallic bumper nose-cone on left!
            f'<path d="M142,248 L96,266 L96,304 L148,312 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="118" cy="282" r="9" fill="{c3}" stroke="{S}" stroke-width="4"/>',
        ]
        return s

    return None
