"""
Studio-grade, copyright-free cel-shaded anime SVG portraits for all 57 trainer
avatars in TradeSync PG.

Art direction (v4.2 — High-Detail Collector Portrait Badges):
  1. Character-themed atmospheric backdrops (Mystic ice crystal, Valor flames,
     Instinct lightning, Rocket tactical stripes, Champion starburst, Hisui
     clouds, Paldea Terastal facets, Alola sunburst, Galar stadium beams,
     Psychic mystic rings, Poké Ball emblem) with radial lighting and metallic
     bezel highlight.
  2. Three distinct age/build silhouettes (`youth`, `teen`, `adult`) with
     proportioned jawlines, necks, and shoulders so professors, champions,
     executives, and young protagonists feel genuinely distinct.
  3. Rich multi-layer cel-shaded outfits with fabric folds, lapels, zippers,
     buttons, collar shadows, shoulder rim-lights, and signature accessories
     (brooches, fur trim, fangs, ribbons, badges, scarves, backpacks).
  4. Expressive Pokémon-anime faces with shaded sclera, multi-stop deep iris
     gradients, luminous lower iris crescents, dual specular catches, tailored
     eyelashes/brows, subtle nose/lip shading, and character marks/glasses.
  5. Multi-tone gradient hair with layered back volume, framing side locks,
     sculpted bangs, internal shadow strand lines, and segmented anime gloss,
     paired with detailed shaded headwear (brim shadows, seams, emblems).
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List

OUTLINE = "#0f172a"


@dataclass(frozen=True)
class TrainerSpec:
    bg_inner: str
    bg_outer: str
    aura_color: str
    bg_motif: str                 # mystic, valor, instinct, rocket, champion, psychic, hisui, paldea, alola, galar, lab, pokeball
    skin: str
    skin_shadow: str
    hair: str
    hair_dark: str
    hair_light: str
    eye_color: str
    eye_glow: str
    outfit_main: str
    outfit_dark: str
    outfit_inner: str
    accent: str
    hair_style: str
    build: str = "teen"           # youth, teen, adult, broad
    hat_style: str = "none"
    hat_color: str = "#dc2626"
    hat_accent: str = "#f8fafc"
    hat_trim: str = "#0f172a"
    eye_style: str = "anime"      # anime, determined, calm, cheerful, fierce, smug, brock, hex, gentle
    lashes: str = "neutral"       # neutral, fem, sharp
    mouth_style: str = "smile"    # smile, grin, smirk, calm, confident, small, stern, happy
    eyewear: str = "none"         # none, glasses_round, glasses_thin, visor_red, sunglasses
    facial_hair: str = "none"     # none, beard_full, goatee, stubble_turo
    outfit_style: str = "jacket"  # jacket, labcoat, rocket, suit, cape, scarf_coat, fur_coat, high_collar, kimono, uniform, vest, hoodie, dress, jersey, open_labcoat, prehistoric, future_lab, tracksuit
    blush: bool = False
    extra: str = ""


TRAINER_AVATAR_SPECS: Dict[str, TrainerSpec] = {
    # ═══════════════════════════════════════════════════════════════════════════
    # POKÉMON GO (7)
    # ═══════════════════════════════════════════════════════════════════════════
    "blanche": TrainerSpec(
        bg_inner="#1b4d80", bg_outer="#091a33", aura_color="#38bdf8", bg_motif="mystic",
        skin="#fde8da", skin_shadow="#dfb89c",
        hair="#e0f2fe", hair_dark="#7dd3fc", hair_light="#ffffff",
        eye_color="#1d4ed8", eye_glow="#93c5fd",
        outfit_main="#f8fafc", outfit_dark="#cbd5e1", outfit_inner="#1d4ed8", accent="#38bdf8",
        hair_style="blanche_sleek", build="adult", eye_style="calm", lashes="fem", mouth_style="calm",
        outfit_style="high_collar", extra="mystic_brooch",
    ),
    "candela": TrainerSpec(
        bg_inner="#7a1d22", bg_outer="#26080b", aura_color="#fb923c", bg_motif="valor",
        skin="#b87d56", skin_shadow="#8f5b38",
        hair="#5c281b", hair_dark="#33120a", hair_light="#9c4a32",
        eye_color="#b45309", eye_glow="#fde047",
        outfit_main="#f8fafc", outfit_dark="#cbd5e1", outfit_inner="#dc2626", accent="#ef4444",
        hair_style="candela_spiky", build="adult", eye_style="fierce", lashes="fem", mouth_style="confident",
        outfit_style="high_collar", extra="valor_brooch",
    ),
    "spark": TrainerSpec(
        bg_inner="#6b5212", bg_outer="#211805", aura_color="#facc15", bg_motif="instinct",
        skin="#f7d5b5", skin_shadow="#d9a67d",
        hair="#facc15", hair_dark="#ca8a04", hair_light="#fef9c3",
        eye_color="#b45309", eye_glow="#fde047",
        outfit_main="#1e293b", outfit_dark="#0f172a", outfit_inner="#facc15", accent="#fde047",
        hair_style="spark_wild", build="teen", eye_style="cheerful", lashes="sharp", mouth_style="grin",
        outfit_style="hoodie", extra="instinct_brooch",
    ),
    "willow": TrainerSpec(
        bg_inner="#18524a", bg_outer="#09211e", aura_color="#2dd4bf", bg_motif="lab",
        skin="#eec19a", skin_shadow="#c7956a",
        hair="#cbd5e1", hair_dark="#64748b", hair_light="#f8fafc",
        eye_color="#0f766e", eye_glow="#5eead4",
        outfit_main="#f8fafc", outfit_dark="#cbd5e1", outfit_inner="#0f766e", accent="#38bdf8",
        hair_style="willow_swept", build="adult", eye_style="gentle", lashes="neutral", mouth_style="smile",
        eyewear="glasses_thin", outfit_style="labcoat", extra="willow_badge",
    ),
    "arlo": TrainerSpec(
        bg_inner="#5c1836", bg_outer="#1c0814", aura_color="#f43f5e", bg_motif="rocket",
        skin="#f5d0b3", skin_shadow="#d1a07c",
        hair="#dc2626", hair_dark="#881337", hair_light="#fca5a5",
        eye_color="#ef4444", eye_glow="#fca5a5",
        outfit_main="#27272a", outfit_dark="#18181b", outfit_inner="#0f172a", accent="#ef4444",
        hair_style="arlo_swept", build="adult", eye_style="smug", lashes="sharp", mouth_style="smirk",
        eyewear="visor_red", outfit_style="rocket", extra="rocket_shoulders",
    ),
    "cliff": TrainerSpec(
        bg_inner="#452c28", bg_outer="#181012", aura_color="#ef4444", bg_motif="rocket",
        skin="#ad7145", skin_shadow="#82502c",
        hair="#4f2d16", hair_dark="#2e180a", hair_light="#7d4a26",
        eye_color="#78350f", eye_glow="#d97706",
        outfit_main="#27272a", outfit_dark="#18181b", outfit_inner="#3f3f46", accent="#dc2626",
        hair_style="short_crop", build="broad", eye_style="fierce", lashes="sharp", mouth_style="stern",
        facial_hair="beard_full", outfit_style="rocket", extra="rocket_shoulders",
    ),
    "sierra": TrainerSpec(
        bg_inner="#521d6b", bg_outer="#1a0926", aura_color="#e879f9", bg_motif="rocket",
        skin="#f2c8a8", skin_shadow="#ce9d78",
        hair="#9333ea", hair_dark="#581c87", hair_light="#d8b4fe",
        eye_color="#a21caf", eye_glow="#f0abfc",
        outfit_main="#27272a", outfit_dark="#18181b", outfit_inner="#a21caf", accent="#f472b6",
        hair_style="sierra_wave", build="adult", eye_style="smug", lashes="fem", mouth_style="smirk",
        outfit_style="rocket", extra="gold_earrings",
    ),

    # ═══════════════════════════════════════════════════════════════════════════
    # PROTAGONISTS (25)
    # ═══════════════════════════════════════════════════════════════════════════
    "red": TrainerSpec(
        bg_inner="#701c22", bg_outer="#24080b", aura_color="#f87171", bg_motif="champion",
        skin="#f6d2b4", skin_shadow="#d4a580",
        hair="#1f2937", hair_dark="#090d14", hair_light="#4b5563",
        eye_color="#dc2626", eye_glow="#fca5a5",
        outfit_main="#dc2626", outfit_dark="#991b1b", outfit_inner="#1e293b", accent="#f8fafc",
        hair_style="cap_spiky", build="teen", hat_style="red_cap", hat_color="#dc2626", hat_accent="#f8fafc",
        eye_style="determined", lashes="sharp", mouth_style="confident", outfit_style="jacket",
    ),
    "blue": TrainerSpec(
        bg_inner="#1f4173", bg_outer="#0a162b", aura_color="#60a5fa", bg_motif="champion",
        skin="#f5d1b4", skin_shadow="#d3a37e",
        hair="#9a5b32", hair_dark="#633619", hair_light="#d49363",
        eye_color="#15803d", eye_glow="#86efac",
        outfit_main="#433470", outfit_dark="#261d45", outfit_inner="#111827", accent="#facc15",
        hair_style="blue_spiky", build="teen", eye_style="smug", lashes="sharp", mouth_style="smirk",
        outfit_style="jacket", extra="blue_pendant",
    ),
    "leaf": TrainerSpec(
        bg_inner="#1c5936", bg_outer="#0a2415", aura_color="#4ade80", bg_motif="pokeball",
        skin="#fde3d0", skin_shadow="#ddb292",
        hair="#92542d", hair_dark="#5e3216", hair_light="#c78556",
        eye_color="#92400e", eye_glow="#fbbf24",
        outfit_main="#38bdf8", outfit_dark="#0284c7", outfit_inner="#f8fafc", accent="#ef4444",
        hair_style="long_straight", build="youth", hat_style="leaf_sunhat", hat_color="#f8fafc", hat_accent="#ef4444",
        eye_style="cheerful", lashes="fem", mouth_style="smile", outfit_style="vest", blush=True,
    ),
    "ash": TrainerSpec(
        bg_inner="#1a4478", bg_outer="#0a1a33", aura_color="#38bdf8", bg_motif="pokeball",
        skin="#f1c59e", skin_shadow="#cc976c",
        hair="#18202c", hair_dark="#090d14", hair_light="#475569",
        eye_color="#78350f", eye_glow="#f59e0b",
        outfit_main="#2563eb", outfit_dark="#1e40af", outfit_inner="#111827", accent="#f8fafc",
        hair_style="cap_spiky", build="youth", hat_style="ash_cap", hat_color="#dc2626", hat_accent="#f8fafc", hat_trim="#22c55e",
        eye_style="determined", lashes="sharp", mouth_style="grin", outfit_style="jacket", extra="ash_cheeks",
    ),
    "ethan": TrainerSpec(
        bg_inner="#664414", bg_outer="#241706", aura_color="#facc15", bg_motif="pokeball",
        skin="#f5d0b1", skin_shadow="#d3a37e",
        hair="#1f2937", hair_dark="#090d14", hair_light="#4b5563",
        eye_color="#b45309", eye_glow="#fde047",
        outfit_main="#dc2626", outfit_dark="#991b1b", outfit_inner="#1e293b", accent="#facc15",
        hair_style="cap_spiky", build="youth", hat_style="ethan_cap", hat_color="#facc15", hat_accent="#1e293b",
        eye_style="cheerful", lashes="sharp", mouth_style="grin", outfit_style="jacket",
    ),
    "lyra": TrainerSpec(
        bg_inner="#6e2646", bg_outer="#260d1b", aura_color="#fb7185", bg_motif="pokeball",
        skin="#fde3d0", skin_shadow="#ddb292",
        hair="#8c4e2a", hair_dark="#592e14", hair_light="#bf7a50",
        eye_color="#92400e", eye_glow="#fbbf24",
        outfit_main="#2563eb", outfit_dark="#1d4ed8", outfit_inner="#ef4444", accent="#f8fafc",
        hair_style="twin_puffs", build="youth", hat_style="lyra_hat", hat_color="#f8fafc", hat_accent="#ef4444",
        eye_style="cheerful", lashes="fem", mouth_style="happy", outfit_style="vest", blush=True,
    ),
    "silver": TrainerSpec(
        bg_inner="#631826", bg_outer="#21070d", aura_color="#f43f5e", bg_motif="pokeball",
        skin="#fce1ce", skin_shadow="#d9b292",
        hair="#dc2626", hair_dark="#881337", hair_light="#fca5a5",
        eye_color="#475569", eye_glow="#cbd5e1",
        outfit_main="#1e293b", outfit_dark="#0f172a", outfit_inner="#0f172a", accent="#dc2626",
        hair_style="silver_long", build="teen", eye_style="fierce", lashes="sharp", mouth_style="stern",
        outfit_style="high_collar",
    ),
    "brendan": TrainerSpec(
        bg_inner="#1b5938", bg_outer="#0a2216", aura_color="#4ade80", bg_motif="pokeball",
        skin="#f4ceb0", skin_shadow="#d1a07c",
        hair="#27272a", hair_dark="#0f172a", hair_light="#52525b",
        eye_color="#dc2626", eye_glow="#fca5a5",
        outfit_main="#dc2626", outfit_dark="#991b1b", outfit_inner="#1e293b", accent="#22c55e",
        hair_style="short_sides", build="youth", hat_style="brendan_hat", hat_color="#f8fafc", hat_accent="#22c55e", hat_trim="#111827",
        eye_style="determined", lashes="sharp", mouth_style="confident", outfit_style="jacket",
    ),
    "may": TrainerSpec(
        bg_inner="#6e1f30", bg_outer="#260a12", aura_color="#fb7185", bg_motif="pokeball",
        skin="#fde3d0", skin_shadow="#ddb292",
        hair="#8c4f2b", hair_dark="#592e14", hair_light="#c47e54",
        eye_color="#2563eb", eye_glow="#93c5fd",
        outfit_main="#ef4444", outfit_dark="#b91c1c", outfit_inner="#f8fafc", accent="#22c55e",
        hair_style="may_flared", build="youth", hat_style="may_bandana", hat_color="#ef4444", hat_accent="#f8fafc",
        eye_style="cheerful", lashes="fem", mouth_style="happy", outfit_style="jacket", blush=True,
    ),
    "lucas": TrainerSpec(
        bg_inner="#1c4073", bg_outer="#0a162b", aura_color="#60a5fa", bg_motif="pokeball",
        skin="#f5d0b3", skin_shadow="#d3a37e",
        hair="#1e293b", hair_dark="#090d14", hair_light="#475569",
        eye_color="#334155", eye_glow="#94a3b8",
        outfit_main="#1e3a8a", outfit_dark="#172554", outfit_inner="#f8fafc", accent="#dc2626",
        hair_style="short_sides", build="youth", hat_style="lucas_beret", hat_color="#dc2626", hat_accent="#f8fafc",
        eye_style="determined", lashes="neutral", mouth_style="smile", outfit_style="scarf_coat",
    ),
    "dawn": TrainerSpec(
        bg_inner="#66244b", bg_outer="#240c1c", aura_color="#f472b6", bg_motif="pokeball",
        skin="#fde4d2", skin_shadow="#ddb292",
        hair="#1e3a8a", hair_dark="#0f1e4d", hair_light="#60a5fa",
        eye_color="#2563eb", eye_glow="#93c5fd",
        outfit_main="#1e293b", outfit_dark="#0f172a", outfit_inner="#f8fafc", accent="#f472b6",
        hair_style="dawn_long", build="youth", hat_style="dawn_beanie", hat_color="#f8fafc", hat_accent="#ec4899",
        eye_style="cheerful", lashes="fem", mouth_style="happy", outfit_style="scarf_coat", blush=True, extra="dawn_clips",
    ),
    "hilbert": TrainerSpec(
        bg_inner="#1c3f70", bg_outer="#0a162b", aura_color="#60a5fa", bg_motif="pokeball",
        skin="#f5d1b4", skin_shadow="#d3a37e",
        hair="#6e4226", hair_dark="#422410", hair_light="#a66c47",
        eye_color="#78350f", eye_glow="#f59e0b",
        outfit_main="#2563eb", outfit_dark="#1d4ed8", outfit_inner="#1e293b", accent="#f8fafc",
        hair_style="cap_spiky", build="teen", hat_style="hilbert_cap", hat_color="#dc2626", hat_accent="#f8fafc", hat_trim="#2563eb",
        eye_style="determined", lashes="sharp", mouth_style="confident", outfit_style="hoodie",
    ),
    "hilda": TrainerSpec(
        bg_inner="#6b2546", bg_outer="#240b18", aura_color="#f472b6", bg_motif="pokeball",
        skin="#fde3d0", skin_shadow="#ddb292",
        hair="#8a5230", hair_dark="#573018", hair_light="#c28056",
        eye_color="#2563eb", eye_glow="#93c5fd",
        outfit_main="#1e293b", outfit_dark="#0f172a", outfit_inner="#f8fafc", accent="#ec4899",
        hair_style="high_ponytail", build="teen", hat_style="hilda_cap", hat_color="#f8fafc", hat_accent="#ec4899",
        eye_style="determined", lashes="fem", mouth_style="confident", outfit_style="vest", blush=True,
    ),
    "rosa": TrainerSpec(
        bg_inner="#174873", bg_outer="#091a2e", aura_color="#38bdf8", bg_motif="pokeball",
        skin="#fde3d0", skin_shadow="#ddb292",
        hair="#754424", hair_dark="#472711", hair_light="#ad6f47",
        eye_color="#2563eb", eye_glow="#93c5fd",
        outfit_main="#38bdf8", outfit_dark="#0284c7", outfit_inner="#f8fafc", accent="#facc15",
        hair_style="rosa_buns", build="teen", hat_style="rosa_visor", hat_color="#f8fafc", hat_accent="#facc15",
        eye_style="cheerful", lashes="fem", mouth_style="happy", outfit_style="vest", blush=True,
    ),
    "nate": TrainerSpec(
        bg_inner="#1c4073", bg_outer="#0a162b", aura_color="#38bdf8", bg_motif="pokeball",
        skin="#f4ceb0", skin_shadow="#d1a07c",
        hair="#6e4124", hair_dark="#422410", hair_light="#a66c47",
        eye_color="#92400e", eye_glow="#fbbf24",
        outfit_main="#1e3a8a", outfit_dark="#172554", outfit_inner="#facc15", accent="#dc2626",
        hair_style="nate_wild_visor", build="teen", hat_style="nate_visor", hat_color="#dc2626", hat_accent="#f8fafc",
        eye_style="determined", lashes="sharp", mouth_style="grin", outfit_style="jacket",
    ),
    "calem": TrainerSpec(
        bg_inner="#1c3f70", bg_outer="#0a162b", aura_color="#60a5fa", bg_motif="pokeball",
        skin="#f5d2b5", skin_shadow="#d3a37e",
        hair="#1f2937", hair_dark="#090d14", hair_light="#4b5563",
        eye_color="#2563eb", eye_glow="#93c5fd",
        outfit_main="#2563eb", outfit_dark="#1d4ed8", outfit_inner="#f8fafc", accent="#dc2626",
        hair_style="short_sides", build="teen", hat_style="calem_cap", hat_color="#dc2626", hat_accent="#111827",
        eye_style="calm", lashes="sharp", mouth_style="confident", outfit_style="jacket",
    ),
    "serena": TrainerSpec(
        bg_inner="#6e2240", bg_outer="#260a17", aura_color="#f472b6", bg_motif="pokeball",
        skin="#fde4d2", skin_shadow="#ddb292",
        hair="#d9a13b", hair_dark="#9e6d18", hair_light="#fde08d",
        eye_color="#2563eb", eye_glow="#93c5fd",
        outfit_main="#1e293b", outfit_dark="#0f172a", outfit_inner="#f8fafc", accent="#e11d48",
        hair_style="serena_long", build="teen", hat_style="serena_hat", hat_color="#e11d48", hat_accent="#111827",
        eye_style="cheerful", lashes="fem", mouth_style="smile", outfit_style="dress", blush=True,
    ),
    "elio": TrainerSpec(
        bg_inner="#164a70", bg_outer="#081a2b", aura_color="#38bdf8", bg_motif="alola",
        skin="#f0c59e", skin_shadow="#cc976c",
        hair="#1e293b", hair_dark="#090d14", hair_light="#475569",
        eye_color="#334155", eye_glow="#94a3b8",
        outfit_main="#38bdf8", outfit_dark="#0284c7", outfit_inner="#f8fafc", accent="#ef4444",
        hair_style="cap_spiky", build="youth", hat_style="elio_cap", hat_color="#1d4ed8", hat_accent="#f8fafc", hat_trim="#ef4444",
        eye_style="cheerful", lashes="neutral", mouth_style="grin", outfit_style="jersey",
    ),
    "selene": TrainerSpec(
        bg_inner="#6e2238", bg_outer="#260a15", aura_color="#fb7185", bg_motif="alola",
        skin="#f1c7a2", skin_shadow="#cc9870",
        hair="#1e293b", hair_dark="#090d14", hair_light="#475569",
        eye_color="#334155", eye_glow="#94a3b8",
        outfit_main="#f43f5e", outfit_dark="#be123c", outfit_inner="#f8fafc", accent="#facc15",
        hair_style="bob_cut", build="youth", hat_style="selene_hat", hat_color="#e11d48", hat_accent="#f8fafc", hat_trim="#facc15",
        eye_style="cheerful", lashes="fem", mouth_style="happy", outfit_style="dress", blush=True,
    ),
    "victor": TrainerSpec(
        bg_inner="#66202e", bg_outer="#240a11", aura_color="#f87171", bg_motif="galar",
        skin="#f6d2b4", skin_shadow="#d3a37e",
        hair="#5e3a22", hair_dark="#382010", hair_light="#94603d",
        eye_color="#78350f", eye_glow="#f59e0b",
        outfit_main="#b91c1c", outfit_dark="#7f1d1d", outfit_inner="#f8fafc", accent="#92400e",
        hair_style="short_sides", build="youth", hat_style="victor_beanie", hat_color="#64748b", hat_accent="#334155",
        eye_style="cheerful", lashes="neutral", mouth_style="smile", outfit_style="vest",
    ),
    "gloria": TrainerSpec(
        bg_inner="#662444", bg_outer="#240b19", aura_color="#f472b6", bg_motif="galar",
        skin="#fde3d0", skin_shadow="#ddb292",
        hair="#6e4226", hair_dark="#422410", hair_light="#a66c47",
        eye_color="#78350f", eye_glow="#f59e0b",
        outfit_main="#ec4899", outfit_dark="#be185d", outfit_inner="#fef3c7", accent="#16a34a",
        hair_style="bob_cut", build="youth", hat_style="gloria_beret", hat_color="#16a34a", hat_accent="#15803d",
        eye_style="cheerful", lashes="fem", mouth_style="happy", outfit_style="dress", blush=True,
    ),
    "florian": TrainerSpec(
        bg_inner="#6e3818", bg_outer="#261207", aura_color="#fb923c", bg_motif="paldea",
        skin="#f5d1b4", skin_shadow="#d3a37e",
        hair="#6e4226", hair_dark="#422410", hair_light="#a66c47",
        eye_color="#78350f", eye_glow="#f59e0b",
        outfit_main="#f8fafc", outfit_dark="#cbd5e1", outfit_inner="#f97316", accent="#facc15",
        hair_style="short_sides", build="youth", hat_style="paldea_cap", hat_color="#1e3a8a", hat_accent="#f97316",
        eye_style="cheerful", lashes="neutral", mouth_style="smile", outfit_style="uniform",
    ),
    "juliana": TrainerSpec(
        bg_inner="#482170", bg_outer="#180926", aura_color="#c084fc", bg_motif="paldea",
        skin="#fde3d0", skin_shadow="#ddb292",
        hair="#6e4226", hair_dark="#422410", hair_light="#a66c47",
        eye_color="#78350f", eye_glow="#f59e0b",
        outfit_main="#f8fafc", outfit_dark="#cbd5e1", outfit_inner="#7e22ce", accent="#facc15",
        hair_style="low_ponytail", build="youth", hat_style="paldea_cap", hat_color="#4c1d95", hat_accent="#a855f7",
        eye_style="cheerful", lashes="fem", mouth_style="happy", outfit_style="uniform", blush=True,
    ),
    "akari": TrainerSpec(
        bg_inner="#66202a", bg_outer="#240910", aura_color="#f87171", bg_motif="hisui",
        skin="#fde3d0", skin_shadow="#ddb292",
        hair="#1e293b", hair_dark="#090d14", hair_light="#475569",
        eye_color="#334155", eye_glow="#94a3b8",
        outfit_main="#1e3a8a", outfit_dark="#172554", outfit_inner="#f8fafc", accent="#dc2626",
        hair_style="bob_cut", build="teen", hat_style="hisui_kerchief", hat_color="#dc2626", hat_accent="#f8fafc",
        eye_style="determined", lashes="fem", mouth_style="smile", outfit_style="kimono", blush=True,
    ),
    "rei": TrainerSpec(
        bg_inner="#1c4073", bg_outer="#09152b", aura_color="#60a5fa", bg_motif="hisui",
        skin="#f5d0b3", skin_shadow="#d3a37e",
        hair="#1e293b", hair_dark="#090d14", hair_light="#475569",
        eye_color="#334155", eye_glow="#94a3b8",
        outfit_main="#1e3a8a", outfit_dark="#172554", outfit_inner="#dc2626", accent="#f8fafc",
        hair_style="short_sides", build="teen", hat_style="hisui_kerchief", hat_color="#f8fafc", hat_accent="#2563eb",
        eye_style="determined", lashes="sharp", mouth_style="confident", outfit_style="kimono",
    ),

    # ═══════════════════════════════════════════════════════════════════════════
    # CHAMPIONS, GYM LEADERS & RIVALS (15)
    # ═══════════════════════════════════════════════════════════════════════════
    "cynthia": TrainerSpec(
        bg_inner="#453d5c", bg_outer="#151220", aura_color="#facc15", bg_motif="champion",
        skin="#fde5d5", skin_shadow="#ddb496",
        hair="#f6d55c", hair_dark="#c4921c", hair_light="#fef9c3",
        eye_color="#475569", eye_glow="#cbd5e1",
        outfit_main="#18181b", outfit_dark="#09090b", outfit_inner="#27272a", accent="#52525b",
        hair_style="cynthia_long", build="adult", eye_style="calm", lashes="fem", mouth_style="calm",
        outfit_style="fur_coat", extra="cynthia_ornaments",
    ),
    "steven": TrainerSpec(
        bg_inner="#1c476e", bg_outer="#091829", aura_color="#7dd3fc", bg_motif="champion",
        skin="#fce4d4", skin_shadow="#dab294",
        hair="#94a3b8", hair_dark="#475569", hair_light="#f1f5f9",
        eye_color="#0284c7", eye_glow="#7dd3fc",
        outfit_main="#1e293b", outfit_dark="#0f172a", outfit_inner="#f8fafc", accent="#dc2626",
        hair_style="steven_swept", build="adult", eye_style="calm", lashes="sharp", mouth_style="confident",
        outfit_style="suit", extra="steven_gem",
    ),
    "lance": TrainerSpec(
        bg_inner="#701a22", bg_outer="#24070b", aura_color="#f87171", bg_motif="champion",
        skin="#f4ceb0", skin_shadow="#d1a07c",
        hair="#dc2626", hair_dark="#881337", hair_light="#fca5a5",
        eye_color="#dc2626", eye_glow="#fca5a5",
        outfit_main="#1e293b", outfit_dark="#0f172a", outfit_inner="#dc2626", accent="#facc15",
        hair_style="lance_spikes", build="adult", eye_style="fierce", lashes="sharp", mouth_style="confident",
        outfit_style="cape",
    ),
    "leon": TrainerSpec(
        bg_inner="#542078", bg_outer="#1c092c", aura_color="#facc15", bg_motif="champion",
        skin="#b4774c", skin_shadow="#8a5632",
        hair="#7e22ce", hair_dark="#4c1d95", hair_light="#c084fc",
        eye_color="#d97706", eye_glow="#fde047",
        outfit_main="#dc2626", outfit_dark="#991b1b", outfit_inner="#1e293b", accent="#facc15",
        hair_style="leon_long", build="adult", hat_style="leon_crown_cap", hat_color="#1e293b", hat_accent="#facc15",
        eye_style="cheerful", lashes="sharp", mouth_style="grin", facial_hair="goatee", outfit_style="cape",
    ),
    "n": TrainerSpec(
        bg_inner="#195736", bg_outer="#092115", aura_color="#4ade80", bg_motif="pokeball",
        skin="#fde4d2", skin_shadow="#dcb292",
        hair="#4ade80", hair_dark="#15803d", hair_light="#bbf7d0",
        eye_color="#16a34a", eye_glow="#86efac",
        outfit_main="#f8fafc", outfit_dark="#cbd5e1", outfit_inner="#1e293b", accent="#38bdf8",
        hair_style="n_long_green", build="teen", hat_style="n_cap", hat_color="#1e293b", hat_accent="#f8fafc",
        eye_style="calm", lashes="sharp", mouth_style="calm", outfit_style="jacket", extra="n_cube",
    ),
    "volo": TrainerSpec(
        bg_inner="#5c491a", bg_outer="#1f1808", aura_color="#fde047", bg_motif="hisui",
        skin="#fde3d0", skin_shadow="#ddb292",
        hair="#facc15", hair_dark="#ca8a04", hair_light="#fef9c3",
        eye_color="#475569", eye_glow="#cbd5e1",
        outfit_main="#f8fafc", outfit_dark="#cbd5e1", outfit_inner="#1e3a8a", accent="#38bdf8",
        hair_style="volo_bang", build="adult", hat_style="volo_cap", hat_color="#38bdf8", hat_accent="#f8fafc",
        eye_style="smug", lashes="sharp", mouth_style="smirk", outfit_style="kimono",
    ),
    "lillie": TrainerSpec(
        bg_inner="#2b4a6e", bg_outer="#101b2b", aura_color="#bae6fd", bg_motif="alola",
        skin="#fef0e4", skin_shadow="#e0bea2",
        hair="#fef08a", hair_dark="#eab308", hair_light="#ffffff",
        eye_color="#16a34a", eye_glow="#86efac",
        outfit_main="#f8fafc", outfit_dark="#dbeafe", outfit_inner="#bae6fd", accent="#38bdf8",
        hair_style="lillie_braids", build="youth", hat_style="lillie_sunhat", hat_color="#f8fafc", hat_accent="#38bdf8",
        eye_style="gentle", lashes="fem", mouth_style="small", outfit_style="dress", blush=True,
    ),
    "marnie": TrainerSpec(
        bg_inner="#5c2863", bg_outer="#1f0c24", aura_color="#f472b6", bg_motif="galar",
        skin="#fde5d6", skin_shadow="#ddb496",
        hair="#1f2937", hair_dark="#09090b", hair_light="#52525b",
        eye_color="#10b981", eye_glow="#6ee7b7",
        outfit_main="#27272a", outfit_dark="#09090b", outfit_inner="#ec4899", accent="#f472b6",
        hair_style="marnie_twintails", build="youth", eye_style="calm", lashes="fem", mouth_style="small",
        outfit_style="jacket", extra="marnie_clips",
    ),
    "nemona": TrainerSpec(
        bg_inner="#1e5936", bg_outer="#092214", aura_color="#4ade80", bg_motif="paldea",
        skin="#d4966c", skin_shadow="#ab7047",
        hair="#1f2937", hair_dark="#090d14", hair_light="#4b5563",
        eye_color="#d97706", eye_glow="#fde047",
        outfit_main="#f8fafc", outfit_dark="#cbd5e1", outfit_inner="#f97316", accent="#4ade80",
        hair_style="nemona_ponytail", build="teen", eye_style="cheerful", lashes="fem", mouth_style="grin",
        outfit_style="uniform", extra="nemona_streak",
    ),
    "arven": TrainerSpec(
        bg_inner="#614220", bg_outer="#22160a", aura_color="#fbbf24", bg_motif="paldea",
        skin="#f5d1b4", skin_shadow="#d3a37e",
        hair="#f3df9b", hair_dark="#c2a24a", hair_light="#fffbe6",
        eye_color="#16a34a", eye_glow="#86efac",
        outfit_main="#f8fafc", outfit_dark="#cbd5e1", outfit_inner="#dc2626", accent="#f97316",
        hair_style="arven_fluffy", build="teen", eye_style="determined", lashes="sharp", mouth_style="confident",
        outfit_style="vest",
    ),
    "penny": TrainerSpec(
        bg_inner="#1e3d73", bg_outer="#0b162d", aura_color="#f472b6", bg_motif="paldea",
        skin="#fde5d6", skin_shadow="#ddb496",
        hair="#dc2626", hair_dark="#2563eb", hair_light="#fca5a5",
        eye_color="#78350f", eye_glow="#f59e0b",
        outfit_main="#2563eb", outfit_dark="#1d4ed8", outfit_inner="#dc2626", accent="#f472b6",
        hair_style="penny_bicolor", build="youth", eye_style="gentle", lashes="fem", mouth_style="small",
        eyewear="glasses_round", outfit_style="hoodie", blush=True, extra="eevee_ears",
    ),
    "misty": TrainerSpec(
        bg_inner="#174d73", bg_outer="#091d2e", aura_color="#38bdf8", bg_motif="pokeball",
        skin="#fde2ce", skin_shadow="#dcb090",
        hair="#f97316", hair_dark="#c2410c", hair_light="#fed7aa",
        eye_color="#16a34a", eye_glow="#86efac",
        outfit_main="#facc15", outfit_dark="#ca8a04", outfit_inner="#facc15", accent="#dc2626",
        hair_style="misty_side_tail", build="youth", eye_style="cheerful", lashes="fem", mouth_style="happy",
        outfit_style="vest", blush=True, extra="misty_suspenders",
    ),
    "brock": TrainerSpec(
        bg_inner="#5c3f24", bg_outer="#1f150c", aura_color="#fb923c", bg_motif="pokeball",
        skin="#b87e52", skin_shadow="#8f5a34",
        hair="#4a2e19", hair_dark="#29170b", hair_light="#784d2c",
        eye_color="#111827", eye_glow="#334155",
        outfit_main="#15803d", outfit_dark="#166534", outfit_inner="#f97316", accent="#d97706",
        hair_style="brock_spikes", build="teen", eye_style="brock", lashes="neutral", mouth_style="grin",
        outfit_style="vest",
    ),
    "sabrina": TrainerSpec(
        bg_inner="#502275", bg_outer="#190929", aura_color="#c084fc", bg_motif="psychic",
        skin="#fde5d6", skin_shadow="#ddb496",
        hair="#1e293b", hair_dark="#090d14", hair_light="#475569",
        eye_color="#9333ea", eye_glow="#e9d5ff",
        outfit_main="#dc2626", outfit_dark="#991b1b", outfit_inner="#18181b", accent="#a855f7",
        hair_style="sabrina_long", build="adult", eye_style="calm", lashes="fem", mouth_style="calm",
        outfit_style="dress", extra="psychic_aura",
    ),
    "giovanni": TrainerSpec(
        bg_inner="#472d32", bg_outer="#160f16", aura_color="#f97316", bg_motif="rocket",
        skin="#eab992", skin_shadow="#c28e64",
        hair="#451a03", hair_dark="#240c02", hair_light="#854d0e",
        eye_color="#1e293b", eye_glow="#64748b",
        outfit_main="#27272a", outfit_dark="#09090b", outfit_inner="#f8fafc", accent="#ea580c",
        hair_style="slick_back", build="broad", eye_style="fierce", lashes="sharp", mouth_style="smirk",
        outfit_style="suit", extra="giovanni_r_pin",
    ),

    # ═══════════════════════════════════════════════════════════════════════════
    # PROFESSORS & NPCS (10)
    # ═══════════════════════════════════════════════════════════════════════════
    "oak": TrainerSpec(
        bg_inner="#574936", bg_outer="#1c1712", aura_color="#fbbf24", bg_motif="lab",
        skin="#edc099", skin_shadow="#c49066",
        hair="#94a3b8", hair_dark="#475569", hair_light="#e2e8f0",
        eye_color="#334155", eye_glow="#94a3b8",
        outfit_main="#f8fafc", outfit_dark="#cbd5e1", outfit_inner="#be123c", accent="#dc2626",
        hair_style="oak_hair", build="adult", eye_style="gentle", lashes="neutral", mouth_style="smile",
        outfit_style="labcoat", extra="oak_lines",
    ),
    "kukui": TrainerSpec(
        bg_inner="#17545c", bg_outer="#092026", aura_color="#4ade80", bg_motif="alola",
        skin="#c48656", skin_shadow="#996137",
        hair="#1e293b", hair_dark="#090d14", hair_light="#475569",
        eye_color="#111827", eye_glow="#334155",
        outfit_main="#f8fafc", outfit_dark="#cbd5e1", outfit_inner="#c48656", accent="#16a34a",
        hair_style="short_sides", build="broad", hat_style="kukui_cap", hat_color="#16a34a", hat_accent="#f8fafc",
        eye_style="cheerful", lashes="sharp", mouth_style="grin", eyewear="sunglasses",
        facial_hair="goatee", outfit_style="open_labcoat",
    ),
    "sada": TrainerSpec(
        bg_inner="#70281f", bg_outer="#240b09", aura_color="#fb923c", bg_motif="paldea",
        skin="#d18e64", skin_shadow="#a6643c",
        hair="#5c361c", hair_dark="#381e0c", hair_light="#945c36",
        eye_color="#d97706", eye_glow="#fde047",
        outfit_main="#f8fafc", outfit_dark="#cbd5e1", outfit_inner="#b91c1c", accent="#f8fafc",
        hair_style="sada_wild", build="adult", eye_style="fierce", lashes="fem", mouth_style="confident",
        outfit_style="prehistoric", extra="sada_fangs",
    ),
    "turo": TrainerSpec(
        bg_inner="#3a2370", bg_outer="#130a29", aura_color="#c084fc", bg_motif="paldea",
        skin="#edc099", skin_shadow="#c49066",
        hair="#334155", hair_dark="#0f172a", hair_light="#64748b",
        eye_color="#7c3aed", eye_glow="#c4b5fd",
        outfit_main="#f8fafc", outfit_dark="#cbd5e1", outfit_inner="#3b0764", accent="#a855f7",
        hair_style="turo_slick", build="broad", eye_style="calm", lashes="sharp", mouth_style="calm",
        facial_hair="stubble_turo", outfit_style="future_lab",
    ),
    "rocketgrunt": TrainerSpec(
        bg_inner="#4d242e", bg_outer="#190d14", aura_color="#ef4444", bg_motif="rocket",
        skin="#f5d0b3", skin_shadow="#d1a07c",
        hair="#1e293b", hair_dark="#090d14", hair_light="#475569",
        eye_color="#334155", eye_glow="#94a3b8",
        outfit_main="#27272a", outfit_dark="#09090b", outfit_inner="#18181b", accent="#dc2626",
        hair_style="short_sides", build="teen", hat_style="rocket_cap", hat_color="#27272a", hat_accent="#52525b",
        eye_style="smug", lashes="sharp", mouth_style="smirk", outfit_style="rocket",
    ),
    "rocketgruntf": TrainerSpec(
        bg_inner="#4d242e", bg_outer="#190d14", aura_color="#ef4444", bg_motif="rocket",
        skin="#fde3d0", skin_shadow="#ddb292",
        hair="#853d26", hair_dark="#4f2010", hair_light="#ba6347",
        eye_color="#dc2626", eye_glow="#fca5a5",
        outfit_main="#27272a", outfit_dark="#09090b", outfit_inner="#18181b", accent="#dc2626",
        hair_style="long_straight", build="teen", hat_style="rocket_cap", hat_color="#27272a", hat_accent="#52525b",
        eye_style="smug", lashes="fem", mouth_style="smirk", outfit_style="rocket", blush=True,
    ),
    "acetrainer": TrainerSpec(
        bg_inner="#1b4073", bg_outer="#09152b", aura_color="#38bdf8", bg_motif="pokeball",
        skin="#f5d0b3", skin_shadow="#d1a07c",
        hair="#2563eb", hair_dark="#1e3a8a", hair_light="#93c5fd",
        eye_color="#0284c7", eye_glow="#7dd3fc",
        outfit_main="#1e293b", outfit_dark="#0f172a", outfit_inner="#38bdf8", accent="#f8fafc",
        hair_style="ace_spiky", build="teen", eye_style="determined", lashes="sharp", mouth_style="confident",
        outfit_style="jacket", extra="ace_headset",
    ),
    "acetrainerf": TrainerSpec(
        bg_inner="#69214c", bg_outer="#240a1b", aura_color="#f472b6", bg_motif="pokeball",
        skin="#fde3d0", skin_shadow="#ddb292",
        hair="#db2777", hair_dark="#831843", hair_light="#f9a8d4",
        eye_color="#be185d", eye_glow="#f9a8d4",
        outfit_main="#1e293b", outfit_dark="#0f172a", outfit_inner="#f472b6", accent="#f8fafc",
        hair_style="sierra_wave", build="teen", eye_style="cheerful", lashes="fem", mouth_style="confident",
        outfit_style="jacket", blush=True, extra="ace_ribbon",
    ),
    "hexmaniac": TrainerSpec(
        bg_inner="#54227d", bg_outer="#19082b", aura_color="#d8b4fe", bg_motif="psychic",
        skin="#f5edf7", skin_shadow="#cfbadb",
        hair="#581c87", hair_dark="#2e064f", hair_light="#9333ea",
        eye_color="#9333ea", eye_glow="#f5d0fe",
        outfit_main="#18181b", outfit_dark="#09090b", outfit_inner="#f8fafc", accent="#c084fc",
        hair_style="hex_wild", build="teen", eye_style="hex", lashes="fem", mouth_style="small",
        outfit_style="dress", extra="psychic_aura",
    ),
    "ballguy": TrainerSpec(
        bg_inner="#701f24", bg_outer="#24090d", aura_color="#f87171", bg_motif="galar",
        skin="#f8fafc", skin_shadow="#cbd5e1",
        hair="#dc2626", hair_dark="#991b1b", hair_light="#fca5a5",
        eye_color="#111827", eye_glow="#64748b",
        outfit_main="#dc2626", outfit_dark="#991b1b", outfit_inner="#f8fafc", accent="#2563eb",
        hair_style="ballguy", build="broad", outfit_style="tracksuit",
    ),
}


def _render_backdrop_motif(spec: TrainerSpec) -> List[str]:
    a = spec.aura_color
    m = spec.bg_motif
    out: List[str] = [
        '<path d="M24,188 L272,0 L376,0 L24,296 Z" fill="#ffffff" opacity="0.045"/>',
        f'<circle cx="256" cy="256" r="204" fill="none" stroke="{a}" stroke-width="2.5" opacity="0.22"/>',
    ]

    if m == "mystic":
        # Stylized frost hexagon & ice crystal rays
        out += [
            f'<polygon points="256,64 384,138 384,286 256,360 128,286 128,138" fill="none" stroke="{a}" stroke-width="3" opacity="0.24"/>',
            f'<path d="M256,56 L256,120 M122,134 L176,166 M390,134 L336,166" stroke="{a}" stroke-width="3" stroke-linecap="round" opacity="0.28"/>',
            f'<polygon points="104,132 109,144 121,148 109,152 104,164 99,152 87,148 99,144" fill="#e0f2fe" opacity="0.72"/>',
            f'<polygon points="406,154 410,163 419,166 410,169 406,178 402,169 393,166 402,163" fill="{a}" opacity="0.65"/>',
        ]
    elif m == "valor":
        # Stylized flame plumes + glowing embers
        out += [
            f'<path d="M108,330 C82,250 122,172 154,138 C134,190 156,222 146,278" fill="none" stroke="{a}" stroke-width="6" stroke-linecap="round" opacity="0.22"/>',
            f'<path d="M404,330 C430,250 390,172 358,138 C378,190 356,222 366,278" fill="none" stroke="{a}" stroke-width="6" stroke-linecap="round" opacity="0.22"/>',
            f'<circle cx="116" cy="146" r="5" fill="#fde047" opacity="0.68"/>',
            f'<circle cx="404" cy="134" r="6" fill="{a}" opacity="0.65"/>',
            f'<circle cx="388" cy="196" r="3.5" fill="#fde047" opacity="0.55"/>',
        ]
    elif m == "instinct":
        # Dynamic electric bolts + sparks
        out += [
            f'<polyline points="96,178 134,136 122,136 152,96" fill="none" stroke="{a}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" opacity="0.34"/>',
            f'<polyline points="416,178 378,136 390,136 360,96" fill="none" stroke="{a}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" opacity="0.34"/>',
            f'<polygon points="104,116 109,126 119,130 109,134 104,144 99,134 89,130 99,126" fill="#fef08a" opacity="0.72"/>',
            f'<polygon points="408,208 412,216 420,219 412,222 408,230 404,222 396,219 404,216" fill="{a}" opacity="0.6"/>',
        ]
    elif m == "rocket":
        # Tactical diagonal stripes + dark security ring
        out += [
            f'<g opacity="0.14" stroke="{a}" stroke-width="10">',
            '<line x1="54" y1="184" x2="184" y2="54"/>',
            '<line x1="72" y1="226" x2="226" y2="72"/>',
            '<line x1="336" y1="450" x2="460" y2="326"/>',
            '</g>',
            f'<circle cx="256" cy="256" r="184" fill="none" stroke="{a}" stroke-width="3" stroke-dasharray="22 14" opacity="0.32"/>',
        ]
    elif m == "champion":
        # Radiant starburst rays behind the champion
        out.append(f'<g stroke="{a}" stroke-width="4" stroke-linecap="round" opacity="0.24">')
        for x1, y1, x2, y2 in (
            (256, 36, 256, 84), (112, 92, 146, 128), (400, 92, 366, 128),
            (64, 210, 110, 218), (448, 210, 402, 218), (94, 326, 134, 304), (418, 326, 378, 304),
        ):
            out.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"/>')
        out += [
            '</g>',
            f'<polygon points="106,144 112,158 126,162 112,166 106,180 100,166 86,162 100,158" fill="{a}" opacity="0.72"/>',
            f'<polygon points="404,132 409,143 420,147 409,151 404,162 399,151 388,147 399,143" fill="#fef9c3" opacity="0.68"/>',
        ]
    elif m == "psychic":
        out += [
            f'<circle cx="256" cy="242" r="182" fill="none" stroke="{a}" stroke-width="4" stroke-dasharray="14 10" opacity="0.46"/>',
            f'<circle cx="256" cy="242" r="154" fill="none" stroke="{a}" stroke-width="2" stroke-dasharray="6 10" opacity="0.34"/>',
            f'<circle cx="106" cy="148" r="11" fill="{a}" opacity="0.58"/>',
            f'<circle cx="106" cy="148" r="5" fill="#ffffff" opacity="0.72"/>',
            f'<circle cx="408" cy="170" r="8" fill="{a}" opacity="0.54"/>',
            f'<circle cx="114" cy="272" r="6" fill="{a}" opacity="0.45"/>',
        ]
    elif m == "hisui":
        # Traditional Hisui clouds + gold dust
        out += [
            f'<path d="M56,174 Q82,154 112,166 Q134,152 156,172" fill="none" stroke="{a}" stroke-width="6" stroke-linecap="round" opacity="0.28"/>',
            f'<path d="M356,166 Q380,148 408,162 Q430,152 454,170" fill="none" stroke="{a}" stroke-width="6" stroke-linecap="round" opacity="0.28"/>',
            f'<circle cx="110" cy="128" r="4.5" fill="#fef08a" opacity="0.6"/>',
            f'<circle cx="398" cy="126" r="4.5" fill="#fef08a" opacity="0.6"/>',
        ]
    elif m == "paldea":
        # Terastal crystal diamond facets
        out += [
            f'<polygon points="256,48 420,146 420,336 256,434 92,336 92,146" fill="none" stroke="{a}" stroke-width="3" opacity="0.24"/>',
            f'<polygon points="108,136 122,154 108,172 94,154" fill="{a}" opacity="0.42"/>',
            f'<polygon points="406,144 418,160 406,176 394,160" fill="#ffffff" opacity="0.32"/>',
        ]
    elif m == "alola":
        # Warm tropical rays + ocean horizon wave
        out += [
            f'<circle cx="256" cy="196" r="146" fill="{a}" opacity="0.09"/>',
            f'<path d="M50,336 Q104,316 158,336 T266,336 T374,336 T462,336" fill="none" stroke="{a}" stroke-width="5" opacity="0.22"/>',
            f'<polygon points="108,136 113,148 125,152 113,156 108,168 103,156 91,152 103,148" fill="#fef08a" opacity="0.65"/>',
        ]
    elif m == "galar":
        # Stadium spotlights
        out += [
            f'<polygon points="88,40 166,40 242,320 144,320" fill="{a}" opacity="0.08"/>',
            f'<polygon points="424,40 346,40 270,320 368,320" fill="{a}" opacity="0.08"/>',
            f'<polygon points="106,136 111,147 122,151 111,155 106,166 101,155 90,151 101,147" fill="{a}" opacity="0.62"/>',
            f'<polygon points="406,132 410,141 419,144 410,147 406,156 402,147 393,144 402,141" fill="#ffffff" opacity="0.5"/>',
        ]
    elif m == "lab":
        # Pokédex radar rings + grid ticks
        out += [
            f'<circle cx="256" cy="236" r="172" fill="none" stroke="{a}" stroke-width="2.5" opacity="0.22"/>',
            f'<line x1="60" y1="236" x2="112" y2="236" stroke="{a}" stroke-width="3" opacity="0.26"/>',
            f'<line x1="400" y1="236" x2="452" y2="236" stroke="{a}" stroke-width="3" opacity="0.26"/>',
            f'<circle cx="110" cy="144" r="6" fill="{a}" opacity="0.55"/>',
            f'<circle cx="404" cy="144" r="6" fill="{a}" opacity="0.55"/>',
        ]
    else:
        # Classic translucent Poké Ball ring backdrop + stars
        out += [
            f'<circle cx="256" cy="242" r="168" fill="none" stroke="{a}" stroke-width="5" opacity="0.16"/>',
            f'<line x1="88" y1="242" x2="178" y2="242" stroke="{a}" stroke-width="5" opacity="0.16"/>',
            f'<line x1="334" y1="242" x2="424" y2="242" stroke="{a}" stroke-width="5" opacity="0.16"/>',
            f'<polygon points="106,136 111,147 122,151 111,155 106,166 101,155 90,151 101,147" fill="{a}" opacity="0.62"/>',
            f'<polygon points="406,128 410,137 419,140 410,143 406,152 402,143 393,140 402,137" fill="#ffffff" opacity="0.52"/>',
        ]
    return out


def _render_back_hair(spec: TrainerSpec, uid: str) -> List[str]:
    h, hd, hl = spec.hair, spec.hair_dark, spec.hair_light
    st = spec.hair_style
    out: List[str] = []

    if st in ("long_straight", "dawn_long", "serena_long", "sabrina_long"):
        out += [
            f'<path d="M144,202 C126,274 124,362 146,432 L366,432 C388,362 386,274 368,202 Z" '
            f'fill="{hd}" stroke="{OUTLINE}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M158,214 C144,278 144,352 162,422 L350,422 C368,352 368,278 354,214 Z" fill="url(#{uid}_hair)"/>',
            f'<path d="M172,270 C166,320 166,374 176,416 M340,270 C346,320 346,374 336,416" fill="none" stroke="{hd}" stroke-width="4" opacity="0.55" stroke-linecap="round"/>',
        ]
    elif st == "blanche_sleek":
        out += [
            f'<path d="M148,198 C134,264 138,334 166,368 L348,358 C374,324 378,260 364,198 Z" '
            f'fill="{hd}" stroke="{OUTLINE}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M162,210 C152,268 156,324 178,354 L336,346 C358,316 362,262 350,210 Z" fill="url(#{uid}_hair)"/>',
        ]
    elif st == "candela_spiky":
        # Asymmetric wind-swept spiky dark-auburn locks matching Candela's Pokémon GO portrait
        out += [
            f'<path d="M160,236 C148,214 140,188 152,164 L134,154 L166,136 L160,114 L204,116 L236,92 L264,114 '
            f'L314,94 L318,128 L368,122 L352,158 L392,172 L356,204 L374,232 L344,248 Z" '
            f'fill="{hd}" stroke="{OUTLINE}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M168,224 C160,204 156,184 166,164 L154,156 L178,142 L176,124 L212,126 L238,106 L266,124 '
            f'L304,110 L308,138 L348,134 L336,164 L368,176 L342,202 Z" fill="url(#{uid}_hair)"/>',
            f'<path d="M266,118 Q304,126 334,144 M296,154 Q332,162 356,178" fill="none" stroke="{hl}" stroke-width="4" opacity="0.55" stroke-linecap="round"/>',
        ]
    elif st == "cynthia_long":
        out += [
            f'<path d="M138,188 C116,268 112,362 132,440 L380,440 C400,362 396,268 374,188 Z" '
            f'fill="{hd}" stroke="{OUTLINE}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M154,202 C134,274 132,354 148,430 L364,430 C380,354 378,274 358,202 Z" fill="url(#{uid}_hair)"/>',
            f'<path d="M152,276 C144,330 144,382 156,426 M360,276 C368,330 368,382 356,426" fill="none" stroke="{hd}" stroke-width="4.5" opacity="0.5" stroke-linecap="round"/>',
        ]
    elif st in ("sierra_wave", "sada_wild", "leon_long", "n_long_green"):
        out += [
            f'<path d="M138,198 C110,256 140,304 114,362 C108,396 140,428 182,434 L330,434 '
            f'C372,428 404,396 398,362 C372,304 402,256 374,198 Z" '
            f'fill="{hd}" stroke="{OUTLINE}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M154,210 C134,264 156,306 134,360 C132,390 160,414 194,420 L318,420 '
            f'C352,414 380,390 378,360 C356,306 378,264 358,210 Z" fill="url(#{uid}_hair)"/>',
            f'<path d="M148,286 Q164,322 146,368 M364,286 Q348,322 366,368" fill="none" stroke="{hl}" stroke-width="4" opacity="0.38" stroke-linecap="round"/>',
        ]
    elif st == "hex_wild":
        out += [
            f'<path d="M132,184 C100,242 122,296 98,362 C100,400 136,434 184,438 L328,438 '
            f'C376,434 412,400 414,362 C390,296 412,242 380,184 Z" '
            f'fill="{hd}" stroke="{OUTLINE}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M148,200 C124,252 142,300 124,360 C126,390 154,416 192,420 L320,420 '
            f'C358,416 386,390 388,360 C370,300 388,252 364,200 Z" fill="url(#{uid}_hair)"/>',
        ]
    elif st == "silver_long":
        out += [
            f'<path d="M146,204 L118,350 L162,338 L146,412 L366,412 L350,338 L394,350 L366,204 Z" '
            f'fill="{hd}" stroke="{OUTLINE}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M158,218 L136,336 L172,326 L160,398 L352,398 L340,326 L376,336 L354,218 Z" fill="url(#{uid}_hair)"/>',
        ]
    elif st == "may_flared":
        out += [
            f'<path d="M164,216 C138,270 124,308 102,320 C126,342 164,330 184,296 Z" '
            f'fill="url(#{uid}_hair)" stroke="{OUTLINE}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M348,216 C374,270 388,308 410,320 C386,342 348,330 328,296 Z" '
            f'fill="url(#{uid}_hair)" stroke="{OUTLINE}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M126,314 Q146,298 164,268 M386,314 Q366,298 348,268" fill="none" stroke="{hl}" stroke-width="3.5" opacity="0.5" stroke-linecap="round"/>',
        ]
    elif st == "bob_cut":
        out += [
            f'<path d="M148,200 C134,262 142,324 176,346 L336,346 C370,324 378,262 364,200 Z" '
            f'fill="{hd}" stroke="{OUTLINE}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M160,212 C148,266 154,316 182,334 L330,334 C358,316 364,266 352,212 Z" fill="url(#{uid}_hair)"/>',
        ]
    elif st == "rosa_buns":
        out += [
            f'<path d="M124,202 C100,264 102,340 124,398 C146,388 158,342 162,272 Z" fill="{hd}" stroke="{OUTLINE}" stroke-width="7"/>',
            f'<path d="M388,202 C412,264 410,340 388,398 C366,388 354,342 350,272 Z" fill="{hd}" stroke="{OUTLINE}" stroke-width="7"/>',
            f'<circle cx="134" cy="188" r="45" fill="url(#{uid}_hair)" stroke="{OUTLINE}" stroke-width="7"/>',
            f'<circle cx="378" cy="188" r="45" fill="url(#{uid}_hair)" stroke="{OUTLINE}" stroke-width="7"/>',
            f'<path d="M110,172 Q134,154 156,172 M356,172 Q378,154 402,172" fill="none" stroke="{hl}" stroke-width="5.5" stroke-linecap="round" opacity="0.72"/>',
            f'<circle cx="134" cy="188" r="18" fill="none" stroke="{hd}" stroke-width="3.5" opacity="0.55"/>',
            f'<circle cx="378" cy="188" r="18" fill="none" stroke="{hd}" stroke-width="3.5" opacity="0.55"/>',
        ]
    elif st == "twin_puffs":
        out += [
            f'<circle cx="142" cy="256" r="45" fill="url(#{uid}_hair)" stroke="{OUTLINE}" stroke-width="7"/>',
            f'<circle cx="370" cy="256" r="45" fill="url(#{uid}_hair)" stroke="{OUTLINE}" stroke-width="7"/>',
            f'<path d="M118,246 Q142,226 164,246 M348,246 Q370,226 394,246" fill="none" stroke="{hl}" stroke-width="5" stroke-linecap="round" opacity="0.65"/>',
        ]
    elif st == "marnie_twintails":
        out += [
            f'<path d="M162,190 C118,204 102,268 118,346 C144,334 162,284 172,226 Z" fill="url(#{uid}_hair)" stroke="{OUTLINE}" stroke-width="7"/>',
            f'<path d="M350,190 C394,204 410,268 394,346 C368,334 350,284 340,226 Z" fill="url(#{uid}_hair)" stroke="{OUTLINE}" stroke-width="7"/>',
            f'<path d="M128,236 Q122,276 130,312 M384,236 Q390,276 382,312" fill="none" stroke="{hl}" stroke-width="4.5" stroke-linecap="round" opacity="0.7"/>',
        ]
    elif st in ("high_ponytail", "nemona_ponytail"):
        out += [
            f'<path d="M294,136 C360,118 408,184 390,296 C366,282 350,246 346,210 C340,246 334,284 318,308 Z" '
            f'fill="url(#{uid}_hair)" stroke="{OUTLINE}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M332,162 C366,184 374,234 366,274" fill="none" stroke="{hl}" stroke-width="4.5" opacity="0.55" stroke-linecap="round"/>',
        ]
    elif st == "low_ponytail":
        out += [
            f'<path d="M326,244 C370,260 390,318 372,380 C348,364 334,328 328,288 Z" '
            f'fill="url(#{uid}_hair)" stroke="{OUTLINE}" stroke-width="7" stroke-linejoin="round"/>',
            f'<circle cx="336" cy="256" r="10" fill="{spec.outfit_inner}" stroke="{OUTLINE}" stroke-width="3.5"/>',
        ]
    elif st == "misty_side_tail":
        out += [
            f'<path d="M168,184 C112,148 82,162 96,210 C106,242 138,252 168,232 Z" '
            f'fill="url(#{uid}_hair)" stroke="{OUTLINE}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M110,180 Q134,178 158,198" fill="none" stroke="{hl}" stroke-width="5" stroke-linecap="round" opacity="0.75"/>',
            f'<ellipse cx="164" cy="202" rx="9" ry="16" fill="#22c55e" stroke="{OUTLINE}" stroke-width="4" transform="rotate(20 164 202)"/>',
        ]
    elif st == "lillie_braids":
        out += [
            f'<path d="M144,210 C128,278 130,352 152,422 L360,422 C382,352 384,278 368,210 Z" '
            f'fill="{hd}" stroke="{OUTLINE}" stroke-width="7"/>',
            f'<path d="M158,220 C146,280 148,346 164,412 L348,412 C364,346 366,280 354,220 Z" fill="url(#{uid}_hair)"/>',
        ]
    elif st == "penny_bicolor":
        out += [
            f'<path d="M146,204 C132,272 138,338 164,376 L256,376 L256,204 Z" fill="{h}" stroke="{OUTLINE}" stroke-width="7"/>',
            f'<path d="M256,204 L256,376 L348,376 C374,338 380,272 366,204 Z" fill="{hd}" stroke="{OUTLINE}" stroke-width="7"/>',
        ]
    elif st == "volo_bang":
        out += [
            f'<path d="M150,204 C134,274 138,346 160,398 L352,398 C374,346 378,274 362,204 Z" '
            f'fill="{hd}" stroke="{OUTLINE}" stroke-width="7"/>',
            f'<path d="M162,216 C148,278 152,340 170,388 L342,388 C360,340 364,278 350,216 Z" fill="url(#{uid}_hair)"/>',
        ]
    elif st == "arven_fluffy":
        out += [
            f'<path d="M146,210 C128,262 136,322 164,354 L348,354 C376,322 384,262 366,210 Z" '
            f'fill="{hd}" stroke="{OUTLINE}" stroke-width="7"/>',
            f'<path d="M158,220 C144,266 150,316 174,344 L338,344 C362,316 368,266 354,220 Z" fill="url(#{uid}_hair)"/>',
        ]
    return out


def _render_outfit(spec: TrainerSpec, uid: str) -> List[str]:
    m, md, inn, acc = spec.outfit_main, spec.outfit_dark, spec.outfit_inner, spec.accent
    st = spec.outfit_style
    out: List[str] = []

    # Shoulder widths tuned by character build
    if spec.build == "broad":
        sh_l, sh_r, sh_y = 104, 408, 314
    elif spec.build == "adult":
        sh_l, sh_r, sh_y = 114, 398, 316
    elif spec.build == "youth":
        sh_l, sh_r, sh_y = 130, 382, 322
    else:
        sh_l, sh_r, sh_y = 122, 390, 318

    if spec.extra == "eevee_ears":
        out += [
            f'<path d="M114,324 C90,262 112,222 146,262 L166,334 Z" fill="#b4733c" stroke="{OUTLINE}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M118,310 C106,274 116,250 136,272 L150,316 Z" fill="#5c361c"/>',
            f'<path d="M398,324 C422,262 400,222 366,262 L346,334 Z" fill="#b4733c" stroke="{OUTLINE}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M394,310 C406,274 396,250 376,272 L362,316 Z" fill="#5c361c"/>',
        ]

    if st == "cape":
        out += [
            f'<path d="M96,456 C102,334 152,282 206,312 L256,338 L306,312 C360,282 410,334 416,456 Z" '
            f'fill="url(#{uid}_outfit)" stroke="{OUTLINE}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Dramatic cape inner lining + folds
            f'<path d="M128,452 C136,360 172,320 214,332 L256,356 L298,332 C340,320 376,360 384,452 Z" fill="{inn}" stroke="{OUTLINE}" stroke-width="5"/>',
            f'<path d="M158,366 C152,398 148,426 146,450 M354,366 C360,398 364,426 366,450" fill="none" stroke="{OUTLINE}" stroke-width="4" opacity="0.32" stroke-linecap="round"/>',
            f'<path d="M142,336 L256,398 L370,336" fill="none" stroke="{acc}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<circle cx="196" cy="364" r="9" fill="{acc}" stroke="{OUTLINE}" stroke-width="4"/>',
            f'<circle cx="316" cy="364" r="9" fill="{acc}" stroke="{OUTLINE}" stroke-width="4"/>',
            f'<circle cx="256" cy="370" r="15" fill="{acc}" stroke="{OUTLINE}" stroke-width="4.5"/>',
            f'<circle cx="256" cy="370" r="7" fill="#fef9c3"/>',
        ]
        return out

    # Base sculpted torso + cel-shaded sides + top shoulder rim-light
    out += [
        f'<path d="M{sh_l},456 C{sh_l + 4},356 {sh_l + 48},{sh_y} 214,{sh_y} L298,{sh_y} C{sh_r - 48},{sh_y} {sh_r - 4},356 {sh_r},456 Z" '
        f'fill="url(#{uid}_outfit)" stroke="{OUTLINE}" stroke-width="7.5" stroke-linejoin="round"/>',
        # Side ambient shading & sleeve seam folds
        f'<path d="M{sh_l + 5},452 C{sh_l + 10},374 {sh_l + 42},338 196,326 L180,452 Z" fill="{md}" opacity="0.55"/>',
        f'<path d="M{sh_r - 5},452 C{sh_r - 10},374 {sh_r - 42},338 316,326 L332,452 Z" fill="{md}" opacity="0.55"/>',
        f'<path d="M{sh_l + 50},374 Q{sh_l + 58},408 {sh_l + 54},446 M{sh_r - 50},374 Q{sh_r - 58},408 {sh_r - 54},446" '
        f'fill="none" stroke="{OUTLINE}" stroke-width="3.5" opacity="0.28" stroke-linecap="round"/>',
        # Crisp shoulder rim-light so dark coats stand out sharply
        f'<path d="M{sh_l + 24},356 Q{sh_l + 54},324 202,320" fill="none" stroke="#ffffff" stroke-width="3.5" opacity="0.32" stroke-linecap="round"/>',
        f'<path d="M{sh_r - 24},356 Q{sh_r - 54},324 310,320" fill="none" stroke="#ffffff" stroke-width="2.5" opacity="0.2" stroke-linecap="round"/>',
    ]

    if st == "rocket":
        if spec.extra == "rocket_shoulders":
            out += [
                f'<path d="M{sh_l + 14},364 L188,328 L198,354 L{sh_l + 24},388 Z" fill="{acc}" stroke="{OUTLINE}" stroke-width="4.5" stroke-linejoin="round"/>',
                f'<path d="M{sh_r - 14},364 L324,328 L314,354 L{sh_r - 24},388 Z" fill="{acc}" stroke="{OUTLINE}" stroke-width="4.5" stroke-linejoin="round"/>',
                f'<path d="M{sh_l + 24},364 L186,338" stroke="#ffffff" stroke-width="2.5" opacity="0.45" stroke-linecap="round"/>',
            ]
        out += [
            f'<path d="M210,316 L256,360 L302,316 L290,342 L256,374 L222,342 Z" fill="{inn}" stroke="#52525b" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<text x="256" y="428" text-anchor="middle" font-family="Arial Black, sans-serif" font-weight="900" font-size="60" fill="#dc2626" stroke="{OUTLINE}" stroke-width="3">R</text>',
        ]
    elif st == "high_collar":
        # Sleek raised-collar coat (Blanche, Candela, Silver) with asymmetric piping
        out += [
            f'<path d="M192,306 L214,356 L256,400 L298,356 L320,306 L334,348 L256,422 L178,348 Z" '
            f'fill="{inn}" stroke="{OUTLINE}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<path d="M190,312 L256,398 L322,312" fill="none" stroke="{acc}" stroke-width="7" stroke-linejoin="round"/>',
            f'<line x1="256" y1="398" x2="256" y2="452" stroke="{OUTLINE}" stroke-width="4.5"/>',
            f'<circle cx="242" cy="422" r="4.5" fill="{acc}" stroke="{OUTLINE}" stroke-width="2"/>',
            f'<circle cx="270" cy="422" r="4.5" fill="{acc}" stroke="{OUTLINE}" stroke-width="2"/>',
        ]
    elif st == "fur_coat":
        # Cynthia's plush fluffy dark fur collar + golden teardrop clasp + tailored lapels
        out += [
            f'<path d="M174,328 C180,304 202,302 214,316 C228,302 246,304 256,320 C266,304 284,302 298,316 C310,302 332,304 338,328 '
            f'C350,350 336,372 316,376 C300,390 278,394 256,400 C234,394 212,390 196,376 C176,372 162,350 174,328 Z" '
            f'fill="{acc}" stroke="{OUTLINE}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Plush fur tuft highlights
            f'<path d="M192,336 Q208,352 224,344 M236,356 Q256,370 276,356 M288,344 Q304,352 320,336" '
            f'fill="none" stroke="#94a3b8" stroke-width="4" stroke-linecap="round" opacity="0.65"/>',
            f'<line x1="256" y1="400" x2="256" y2="452" stroke="#52525b" stroke-width="4.5"/>',
            f'<path d="M256,396 C248,408 248,422 256,428 C264,422 264,408 256,396 Z" fill="#facc15" stroke="{OUTLINE}" stroke-width="3.5"/>',
        ]
    elif st == "labcoat":
        out += [
            f'<polygon points="214,316 256,434 298,316" fill="{inn}" stroke="{OUTLINE}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Inner shirt detail: maroon polo collar for Oak, cyan zip trim for Willow
            (
                f'<path d="M224,318 L244,348 L256,336 L268,348 L288,318" fill="{inn}" stroke="{OUTLINE}" stroke-width="4" stroke-linejoin="round"/>'
                f'<line x1="256" y1="336" x2="256" y2="386" stroke="{OUTLINE}" stroke-width="4"/>'
                f'<circle cx="256" cy="356" r="3.5" fill="#f8fafc"/>'
                f'<circle cx="256" cy="374" r="3.5" fill="#f8fafc"/>'
                if spec.extra == "oak_lines"
                else f'<line x1="256" y1="322" x2="256" y2="424" stroke="{acc}" stroke-width="6" stroke-linecap="round"/>'
            ),
            # Left & right white coat lapels (two separate polygons so the shirt V-neck shows cleanly!)
            f'<polygon points="214,316 180,368 218,386 256,430 226,356" fill="#f8fafc" stroke="{OUTLINE}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="298,316 332,368 294,386 256,430 286,356" fill="#f8fafc" stroke="{OUTLINE}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Breast pocket + pens (skip pocket if Willow wears Poké Ball badge there)
            (
                f'<rect x="292" y="394" width="38" height="28" rx="4" fill="#e2e8f0" stroke="{OUTLINE}" stroke-width="3.5"/>'
                f'<line x1="302" y1="382" x2="302" y2="396" stroke="#2563eb" stroke-width="4" stroke-linecap="round"/>'
                f'<line x1="312" y1="384" x2="312" y2="396" stroke="#ef4444" stroke-width="4" stroke-linecap="round"/>'
                if spec.extra != "willow_badge"
                else ""
            ),
        ]
    elif st == "open_labcoat":
        # Prof. Kukui's open lab coat + muscular chest shadow + tropical pendant
        out += [
            f'<polygon points="204,316 256,454 308,316" fill="{spec.skin}" stroke="{OUTLINE}" stroke-width="5.5"/>',
            f'<path d="M222,354 Q256,374 290,354" fill="none" stroke="{spec.skin_shadow}" stroke-width="4.5" opacity="0.6" stroke-linecap="round"/>',
            f'<path d="M206,318 L184,374 L220,396 L234,454 M306,318 L328,374 L292,396 L278,454" fill="none" stroke="{OUTLINE}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<path d="M220,336 Q256,364 292,336" fill="none" stroke="{acc}" stroke-width="7" stroke-linecap="round"/>',
            f'<circle cx="256" cy="356" r="8" fill="#facc15" stroke="{OUTLINE}" stroke-width="3"/>',
        ]
    elif st == "prehistoric":
        out += [
            f'<polygon points="202,316 256,442 310,316" fill="{inn}" stroke="{OUTLINE}" stroke-width="5.5"/>',
            # Fur shoulder trim + fang necklace
            f'<path d="M202,318 L178,374 L220,392 L246,448 M310,318 L334,374 L292,392 L266,448" fill="none" stroke="{OUTLINE}" stroke-width="5.5"/>',
            f'<path d="M214,342 Q256,356 298,342" fill="none" stroke="#92400e" stroke-width="6" stroke-linecap="round"/>',
            f'<polygon points="220,344 230,378 240,344" fill="#fefce8" stroke="{OUTLINE}" stroke-width="3.5" stroke-linejoin="round"/>',
            f'<polygon points="246,350 256,390 266,350" fill="#fefce8" stroke="{OUTLINE}" stroke-width="3.5" stroke-linejoin="round"/>',
            f'<polygon points="272,344 282,378 292,344" fill="#fefce8" stroke="{OUTLINE}" stroke-width="3.5" stroke-linejoin="round"/>',
        ]
    elif st == "future_lab":
        out += [
            f'<polygon points="204,316 256,446 308,316" fill="{inn}" stroke="{OUTLINE}" stroke-width="5.5"/>',
            f'<path d="M206,318 L182,372 L222,392 L248,448 M306,318 L330,372 L290,392 L264,448" fill="none" stroke="{OUTLINE}" stroke-width="5.5"/>',
            # Glowing futuristic cyber circuits
            f'<path d="M220,348 L292,348 M232,374 L280,374" stroke="{acc}" stroke-width="6.5" stroke-linecap="round"/>',
            f'<path d="M224,348 L288,348 M236,374 L276,374" stroke="#f5d0fe" stroke-width="2.5" stroke-linecap="round"/>',
            f'<circle cx="256" cy="402" r="11" fill="{acc}" stroke="#f8fafc" stroke-width="3"/>',
            f'<circle cx="256" cy="402" r="5" fill="#ffffff"/>',
        ]
    elif st == "suit":
        out += [
            f'<polygon points="214,316 256,418 298,316" fill="{inn}" stroke="{OUTLINE}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Crisp shirt collar tips
            f'<polygon points="216,318 242,348 256,336 270,348 296,318" fill="#ffffff" stroke="{OUTLINE}" stroke-width="4" stroke-linejoin="round"/>',
            # Sculpted tie/cravat
            f'<polygon points="246,336 266,336 270,418 256,438 242,418" fill="{acc}" stroke="{OUTLINE}" stroke-width="4" stroke-linejoin="round"/>',
            f'<line x1="256" y1="346" x2="256" y2="418" stroke="#ffffff" stroke-width="2.5" opacity="0.28"/>',
            # Suit lapels + pocket square
            f'<path d="M210,318 L182,368 L222,384 L256,428 L290,384 L330,368 L302,318" fill="none" stroke="#64748b" stroke-width="5" stroke-linejoin="round"/>',
            f'<polygon points="296,396 322,390 326,404 298,408" fill="{acc}" stroke="{OUTLINE}" stroke-width="2.5"/>',
        ]
    elif st == "scarf_coat":
        out += [
            f'<polygon points="220,318 256,412 292,318" fill="{inn}" stroke="{OUTLINE}" stroke-width="5.5"/>',
            # Layered wrapped scarf with folds & trailing end
            f'<path d="M184,316 Q256,360 328,316 L338,358 Q256,392 174,358 Z" fill="{acc}" stroke="{OUTLINE}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M196,340 Q256,368 316,340" fill="none" stroke="{OUTLINE}" stroke-width="3.5" opacity="0.32" stroke-linecap="round"/>',
            f'<path d="M202,360 L190,432 L232,432 L238,366 Z" fill="{acc}" stroke="{OUTLINE}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<line x1="196" y1="418" x2="230" y2="418" stroke="#ffffff" stroke-width="4" opacity="0.55"/>',
        ]
    elif st == "uniform":
        # Paldea academy crisp shirt + striped tie + crest emblem
        out += [
            f'<polygon points="216,318 242,354 256,338 270,354 296,318" fill="#ffffff" stroke="{OUTLINE}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<polygon points="244,340 268,340 274,430 256,448 238,430" fill="{inn}" stroke="{OUTLINE}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<line x1="245" y1="372" x2="269" y2="362" stroke="{acc}" stroke-width="5"/>',
            f'<line x1="243" y1="398" x2="271" y2="388" stroke="{acc}" stroke-width="5"/>',
            f'<line x1="241" y1="422" x2="271" y2="412" stroke="{acc}" stroke-width="5"/>',
            f'<circle cx="316" cy="382" r="15" fill="{inn}" stroke="{acc}" stroke-width="4"/>',
            f'<polygon points="316,373 321,382 316,391 311,382" fill="{acc}"/>',
        ]
    elif st == "kimono":
        # Detailed Hisui kimono wrap with contrast trim & sash
        out += [
            f'<path d="M210,316 L286,448 M302,316 L246,398" stroke="{acc}" stroke-width="15" stroke-linecap="round"/>',
            f'<path d="M210,316 L286,448 M302,316 L246,398" stroke="{OUTLINE}" stroke-width="4.5" stroke-linecap="round"/>',
            f'<path d="M194,316 Q256,352 318,316" fill="none" stroke="{inn}" stroke-width="10" stroke-linecap="round"/>',
            f'<circle cx="294" cy="384" r="12" fill="none" stroke="{acc}" stroke-width="4" opacity="0.8"/>',
        ]
    elif st == "dress":
        # Scalloped lace collar + satin ribbon bow
        out += [
            f'<path d="M198,320 Q212,356 234,364 Q246,348 256,346 Q266,348 278,364 Q300,356 314,320 Z" '
            f'fill="{inn}" stroke="{OUTLINE}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="256,358 226,344 226,374" fill="{acc}" stroke="{OUTLINE}" stroke-width="4" stroke-linejoin="round"/>',
            f'<polygon points="256,358 286,344 286,374" fill="{acc}" stroke="{OUTLINE}" stroke-width="4" stroke-linejoin="round"/>',
            f'<path d="M248,364 L236,398 M264,364 L276,398" stroke="{acc}" stroke-width="7" stroke-linecap="round"/>',
            f'<circle cx="256" cy="359" r="9" fill="{acc}" stroke="{OUTLINE}" stroke-width="3.5"/>',
        ]
    elif st == "hoodie":
        out += [
            f'<path d="M180,322 Q256,374 332,322" fill="none" stroke="{OUTLINE}" stroke-width="6.5" stroke-linecap="round"/>',
            f'<polygon points="220,324 256,386 292,324" fill="{inn}" stroke="{OUTLINE}" stroke-width="5"/>',
            f'<line x1="234" y1="348" x2="228" y2="410" stroke="{acc}" stroke-width="6" stroke-linecap="round"/>',
            f'<line x1="278" y1="348" x2="284" y2="410" stroke="{acc}" stroke-width="6" stroke-linecap="round"/>',
            f'<circle cx="228" cy="410" r="5" fill="#f8fafc" stroke="{OUTLINE}" stroke-width="2.5"/>',
            f'<circle cx="284" cy="410" r="5" fill="#f8fafc" stroke="{OUTLINE}" stroke-width="2.5"/>',
        ]
    elif st == "jersey":
        out += [
            f'<path d="M144,376 L368,376 M134,412 L378,412" stroke="{inn}" stroke-width="14"/>',
            f'<path d="M210,318 Q256,358 302,318" fill="none" stroke="{acc}" stroke-width="11" stroke-linecap="round"/>',
            f'<path d="M214,322 Q256,356 298,322" fill="none" stroke="#ffffff" stroke-width="3" opacity="0.5" stroke-linecap="round"/>',
        ]
    elif st == "vest":
        out += [
            f'<polygon points="212,318 256,422 300,318" fill="{inn}" stroke="{OUTLINE}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<line x1="256" y1="376" x2="256" y2="450" stroke="{OUTLINE}" stroke-width="4.5"/>',
            f'<circle cx="244" cy="404" r="4.5" fill="{acc}" stroke="{OUTLINE}" stroke-width="2"/>',
            f'<circle cx="244" cy="428" r="4.5" fill="{acc}" stroke="{OUTLINE}" stroke-width="2"/>',
        ]
        if spec.extra == "misty_suspenders":
            out += [
                f'<rect x="188" y="328" width="16" height="122" rx="4" fill="{acc}" stroke="{OUTLINE}" stroke-width="4"/>',
                f'<rect x="308" y="328" width="16" height="122" rx="4" fill="{acc}" stroke="{OUTLINE}" stroke-width="4"/>',
                f'<circle cx="196" cy="404" r="5" fill="#facc15" stroke="{OUTLINE}" stroke-width="2.5"/>',
                f'<circle cx="316" cy="404" r="5" fill="#facc15" stroke="{OUTLINE}" stroke-width="2.5"/>',
            ]
    elif st == "tracksuit":
        out += [
            f'<path d="M190,320 L256,368 L322,320" fill="none" stroke="{acc}" stroke-width="16" stroke-linecap="round"/>',
            f'<rect x="246" y="348" width="20" height="108" fill="{inn}" stroke="{OUTLINE}" stroke-width="4"/>',
            f'<line x1="256" y1="350" x2="256" y2="454" stroke="{OUTLINE}" stroke-width="3" stroke-dasharray="6 5"/>',
            f'<path d="M132,356 L186,332 M380,356 L326,332" stroke="{inn}" stroke-width="11" stroke-linecap="round"/>',
        ]
    else:
        # Tailored trainer jacket with collar flaps, zipper, and metallic snaps
        out += [
            f'<polygon points="214,318 256,412 298,318" fill="{inn}" stroke="{OUTLINE}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<path d="M212,318 L188,354 L224,370 L256,412 L288,370 L324,354 L300,318" fill="none" stroke="{acc}" stroke-width="7" stroke-linejoin="round"/>',
            f'<line x1="256" y1="404" x2="256" y2="454" stroke="{OUTLINE}" stroke-width="4.5"/>',
            f'<rect x="251" y="408" width="10" height="14" rx="3" fill="{acc}" stroke="{OUTLINE}" stroke-width="2.5"/>',
        ]

    # Signature chest emblems & brooches
    if spec.extra == "mystic_brooch":
        out += [
            f'<polygon points="256,360 274,388 256,416 238,388" fill="#38bdf8" stroke="{OUTLINE}" stroke-width="4.5"/>',
            f'<polygon points="256,368 265,388 256,406 247,388" fill="#e0f2fe"/>',
        ]
    elif spec.extra == "valor_brooch":
        out += [
            f'<path d="M256,356 C236,378 238,406 256,418 C274,406 276,378 256,356 Z" fill="#facc15" stroke="{OUTLINE}" stroke-width="4.5"/>',
            f'<path d="M256,370 C246,384 248,400 256,408 C264,400 266,384 256,370 Z" fill="#ef4444"/>',
        ]
    elif spec.extra == "instinct_brooch":
        out.append(f'<polygon points="262,356 238,392 256,392 244,426 278,384 258,384" fill="#facc15" stroke="{OUTLINE}" stroke-width="4" stroke-linejoin="round"/>')
    elif spec.extra == "willow_badge":
        out += [
            f'<circle cx="312" cy="396" r="16" fill="#ef4444" stroke="{OUTLINE}" stroke-width="4"/>',
            f'<path d="M296,396 A16,16 0 0,0 328,396 Z" fill="#f8fafc" stroke="{OUTLINE}" stroke-width="4"/>',
            f'<circle cx="312" cy="396" r="5" fill="#f8fafc" stroke="{OUTLINE}" stroke-width="3"/>',
        ]
    elif spec.extra == "steven_gem":
        out += [
            f'<polygon points="256,346 272,364 256,382 240,364" fill="#38bdf8" stroke="{OUTLINE}" stroke-width="4"/>',
            f'<polygon points="256,353 264,364 256,375 248,364" fill="#e0f2fe"/>',
        ]
    elif spec.extra == "giovanni_r_pin":
        out.append(f'<text x="314" y="388" text-anchor="middle" font-family="Arial Black, sans-serif" font-weight="900" font-size="30" fill="#dc2626">R</text>')
    elif spec.extra == "blue_pendant":
        out += [
            f'<circle cx="256" cy="370" r="11" fill="#facc15" stroke="{OUTLINE}" stroke-width="3.5"/>',
            f'<circle cx="256" cy="370" r="5" fill="#38bdf8"/>',
        ]
    elif spec.extra == "n_cube":
        out += [
            f'<rect x="316" y="366" width="34" height="34" rx="6" fill="#38bdf8" stroke="{OUTLINE}" stroke-width="4.5" transform="rotate(14 333 383)"/>',
            f'<rect x="325" y="375" width="16" height="16" rx="3" fill="#e0f2fe" transform="rotate(14 333 383)"/>',
        ]
    return out


def _render_face_and_eyes(spec: TrainerSpec, uid: str) -> List[str]:
    out: List[str] = []

    # Neck width & jaw taper tuned by build
    neck_w = 48 if spec.build == "broad" else (42 if spec.build == "adult" else 36)
    neck_x = 256 - neck_w // 2
    chin_y = 318 if spec.build in ("adult", "broad") else 312

    # Neck + deep chin cast shadow
    out += [
        f'<rect x="{neck_x}" y="294" width="{neck_w}" height="46" rx="14" fill="{spec.skin}" stroke="{OUTLINE}" stroke-width="6.5"/>',
        f'<path d="M{neck_x + 3},298 Q256,326 {neck_x + neck_w - 3},298 L{neck_x + neck_w - 3},318 Q256,334 {neck_x + 3},318 Z" fill="{spec.skin_shadow}"/>',
    ]

    # Ears with inner ear contour
    out += [
        f'<ellipse cx="166" cy="242" rx="14" ry="20" fill="{spec.skin}" stroke="{OUTLINE}" stroke-width="6.5"/>',
        f'<path d="M161,234 Q168,242 162,250" fill="none" stroke="{spec.skin_shadow}" stroke-width="4" stroke-linecap="round"/>',
        f'<ellipse cx="346" cy="242" rx="14" ry="20" fill="{spec.skin}" stroke="{OUTLINE}" stroke-width="6.5"/>',
        f'<path d="M351,234 Q344,242 350,250" fill="none" stroke="{spec.skin_shadow}" stroke-width="4" stroke-linecap="round"/>',
    ]

    if spec.extra == "gold_earrings":
        out += [
            f'<circle cx="164" cy="265" r="7.5" fill="#facc15" stroke="{OUTLINE}" stroke-width="3"/>',
            f'<circle cx="348" cy="265" r="7.5" fill="#facc15" stroke="{OUTLINE}" stroke-width="3"/>',
        ]

    # Sculpted anime head shape per build
    if spec.build in ("adult", "broad"):
        face_d = (
            f"M172,212 C172,144 340,144 340,212 "
            f"C340,254 328,284 300,304 C282,316 268,{chin_y} 256,{chin_y} "
            f"C244,{chin_y} 230,316 212,304 C184,284 172,254 172,212 Z"
        )
    else:
        face_d = (
            f"M170,216 C170,146 342,146 342,216 "
            f"C342,262 316,306 256,{chin_y} C196,306 170,262 170,216 Z"
        )

    out += [
        f'<path d="{face_d}" fill="url(#{uid}_skin)" stroke="{OUTLINE}" stroke-width="7" stroke-linejoin="round"/>',
        # Forehead cast shadow under hair/hat
        f'<path d="M174,196 Q256,214 338,196 L338,214 Q256,226 174,214 Z" fill="{spec.skin_shadow}" opacity="0.34"/>',
        # Right cheek / jawline cel-shade
        f'<path d="M335,224 C332,268 306,302 260,312 C296,298 318,268 325,224 Z" fill="{spec.skin_shadow}" opacity="0.28"/>',
    ]

    # Rocket cap mysterious visor shadow across upper brow
    if spec.hat_style == "rocket_cap":
        out.append('<path d="M174,198 L338,198 L336,228 Q256,234 176,228 Z" fill="#0f172a" opacity="0.28"/>')

    # Mature character lines for Professor Oak
    if spec.extra == "oak_lines":
        out += [
            f'<path d="M194,264 Q198,274 206,278 M318,264 Q314,274 306,278" fill="none" stroke="{spec.skin_shadow}" stroke-width="3.5" stroke-linecap="round"/>',
            f'<path d="M236,192 Q256,188 276,192" fill="none" stroke="{spec.skin_shadow}" stroke-width="3" opacity="0.6" stroke-linecap="round"/>',
        ]

    if spec.blush:
        out += [
            '<ellipse cx="196" cy="266" rx="14" ry="6.5" fill="#fb7185" opacity="0.38"/>',
            '<ellipse cx="316" cy="266" rx="14" ry="6.5" fill="#fb7185" opacity="0.38"/>',
            '<line x1="191" y1="264" x2="195" y2="269" stroke="#f43f5e" stroke-width="2" opacity="0.45" stroke-linecap="round"/>',
            '<line x1="198" y1="264" x2="202" y2="269" stroke="#f43f5e" stroke-width="2" opacity="0.45" stroke-linecap="round"/>',
            '<line x1="311" y1="264" x2="315" y2="269" stroke="#f43f5e" stroke-width="2" opacity="0.45" stroke-linecap="round"/>',
            '<line x1="318" y1="264" x2="322" y2="269" stroke="#f43f5e" stroke-width="2" opacity="0.45" stroke-linecap="round"/>',
        ]

    if spec.extra == "ash_cheeks":
        out += [
            f'<path d="M186,258 L202,262 L190,270 L204,274" fill="none" stroke="{OUTLINE}" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M326,258 L310,262 L322,270 L308,274" fill="none" stroke="{OUTLINE}" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>',
        ]

    # Expressive Pokémon-anime eyes
    es = spec.eye_style
    if es == "brock":
        out += [
            f'<path d="M196,240 Q216,226 236,240" fill="none" stroke="{OUTLINE}" stroke-width="6.5" stroke-linecap="round"/>',
            f'<path d="M276,240 Q296,226 316,240" fill="none" stroke="{OUTLINE}" stroke-width="6.5" stroke-linecap="round"/>',
            f'<path d="M194,218 Q216,210 236,216" fill="none" stroke="{spec.hair_dark}" stroke-width="6" stroke-linecap="round"/>',
            f'<path d="M276,216 Q296,210 318,218" fill="none" stroke="{spec.hair_dark}" stroke-width="6" stroke-linecap="round"/>',
        ]
    elif spec.eyewear == "visor_red":
        out += [
            f'<path d="M180,214 L332,214 L324,256 Q256,268 188,256 Z" fill="#dc2626" stroke="{OUTLINE}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M192,222 L254,222 L226,248 L194,248 Z" fill="#fecaca" opacity="0.54"/>',
            f'<path d="M266,222 L284,222 L262,248 L244,248 Z" fill="#ffffff" opacity="0.34"/>',
        ]
    elif spec.eyewear == "sunglasses":
        out += [
            f'<path d="M182,220 L248,220 L242,256 Q215,264 188,254 Z" fill="#0f172a" stroke="{OUTLINE}" stroke-width="5.5"/>',
            f'<path d="M264,220 L330,220 L324,254 Q297,264 270,256 Z" fill="#0f172a" stroke="{OUTLINE}" stroke-width="5.5"/>',
            f'<line x1="248" y1="228" x2="264" y2="228" stroke="{OUTLINE}" stroke-width="5.5"/>',
            f'<path d="M194,228 L220,250 M274,228 L300,250" stroke="#4ade80" stroke-width="4.5" opacity="0.45" stroke-linecap="round"/>',
            f'<path d="M210,226 L228,242 M290,226 L308,242" stroke="#ffffff" stroke-width="3" opacity="0.52" stroke-linecap="round"/>',
        ]
    else:
        tall_eye = es in ("cheerful", "gentle", "hex") and spec.build == "youth"
        eye_ry = 18.5 if tall_eye else (16.5 if es in ("cheerful", "gentle", "hex") else 14.5)
        iris_ry = 15.2 if tall_eye else (13.8 if es in ("cheerful", "gentle", "hex") else 12.2)
        for idx, cx in enumerate((216, 296)):
            # Crisp almond sclera with subtle top shadow under lash
            out += [
                f'<ellipse cx="{cx}" cy="242" rx="18.5" ry="{eye_ry}" fill="#ffffff"/>',
                f'<path d="M{cx - 18},{242 - eye_ry + 4} Q{cx},{242 - eye_ry + 11} {cx + 18},{242 - eye_ry + 4} '
                f'L{cx + 18},{242 - eye_ry - 2} L{cx - 18},{242 - eye_ry - 2} Z" fill="#cbd5e1" opacity="0.55"/>',
            ]
            if es == "hex":
                out += [
                    f'<circle cx="{cx}" cy="242" r="14.5" fill="{spec.eye_color}"/>',
                    f'<circle cx="{cx}" cy="242" r="10.2" fill="none" stroke="#f5d0fe" stroke-width="2.5"/>',
                    f'<circle cx="{cx}" cy="242" r="6" fill="none" stroke="#e9d5ff" stroke-width="2"/>',
                    f'<circle cx="{cx}" cy="242" r="3.4" fill="{OUTLINE}"/>',
                    f'<circle cx="{cx - 5}" cy="236" r="3.6" fill="#ffffff"/>',
                ]
            else:
                out += [
                    f'<ellipse cx="{cx}" cy="243" rx="12.6" ry="{iris_ry}" fill="url(#{uid}_eye)"/>',
                    f'<ellipse cx="{cx}" cy="243" rx="6" ry="7" fill="{OUTLINE}"/>',
                    f'<path d="M{cx - 7.5},251 Q{cx},256.5 {cx + 7.5},251" fill="none" stroke="{spec.eye_glow}" stroke-width="3.2" stroke-linecap="round" opacity="0.9"/>',
                    f'<circle cx="{cx - 5.5}" cy="235" r="4.6" fill="#ffffff"/>',
                    f'<circle cx="{cx + 5.2}" cy="248" r="2.2" fill="#ffffff" opacity="0.92"/>',
                ]
            # Upper eyelid & expressive lash shape
            top_y = 228 if tall_eye else 230
            if es in ("fierce", "determined"):
                lash = (
                    f"M{cx - 21},{top_y + 2} Q{cx},{top_y - 7} {cx + 20},{top_y + 6}"
                    if idx == 0
                    else f"M{cx - 20},{top_y + 6} Q{cx},{top_y - 7} {cx + 21},{top_y + 2}"
                )
            elif es in ("calm", "smug"):
                lash = f"M{cx - 21},{top_y + 4} Q{cx},{top_y - 4} {cx + 21},{top_y + 4}"
            else:
                lash = f"M{cx - 20},{top_y + 6} Q{cx},{top_y - 9} {cx + 20},{top_y + 6}"
            out.append(f'<path d="{lash}" fill="none" stroke="{OUTLINE}" stroke-width="6" stroke-linecap="round"/>')
            # Double upper eyelid crease for anime depth
            out.append(f'<path d="M{cx - 12},{top_y - 5} Q{cx},{top_y - 10} {cx + 12},{top_y - 5}" fill="none" stroke="{spec.skin_shadow}" stroke-width="2.2" opacity="0.7" stroke-linecap="round"/>')
            if spec.lashes == "fem":
                wing = (
                    f"M{cx - 19},{top_y + 4} L{cx - 26},{top_y}"
                    if idx == 0
                    else f"M{cx + 19},{top_y + 4} L{cx + 26},{top_y}"
                )
                out.append(f'<path d="{wing}" stroke="{OUTLINE}" stroke-width="4.2" stroke-linecap="round"/>')
            out.append(f'<path d="M{cx - 10},{242 + eye_ry - 1} Q{cx},{242 + eye_ry + 2} {cx + 10},{242 + eye_ry - 1}" fill="none" stroke="{OUTLINE}" stroke-width="2.2" opacity="0.45" stroke-linecap="round"/>')

        # Eyebrows
        brow_c = "#64748b" if spec.extra == "oak_lines" else spec.hair_dark
        brow_w = "7.2" if spec.extra == "oak_lines" else "4.4"
        if es in ("fierce", "determined"):
            out += [
                f'<path d="M196,214 L235,222" stroke="{brow_c}" stroke-width="{brow_w}" stroke-linecap="round"/>',
                f'<path d="M316,214 L277,222" stroke="{brow_c}" stroke-width="{brow_w}" stroke-linecap="round"/>',
            ]
        elif es == "smug":
            out += [
                f'<path d="M196,218 Q216,212 235,220" fill="none" stroke="{brow_c}" stroke-width="{brow_w}" stroke-linecap="round"/>',
                f'<path d="M277,218 Q296,205 318,215" fill="none" stroke="{brow_c}" stroke-width="{brow_w}" stroke-linecap="round"/>',
            ]
        else:
            out += [
                f'<path d="M196,215 Q216,208 235,215" fill="none" stroke="{brow_c}" stroke-width="{brow_w}" stroke-linecap="round"/>',
                f'<path d="M277,215 Q296,208 316,215" fill="none" stroke="{brow_c}" stroke-width="{brow_w}" stroke-linecap="round"/>',
            ]

    # Glasses overlay with specular reflection
    if spec.eyewear == "glasses_round":
        out += [
            f'<circle cx="216" cy="242" r="26" fill="#ffffff" fill-opacity="0.16" stroke="{OUTLINE}" stroke-width="5.5"/>',
            f'<circle cx="296" cy="242" r="26" fill="#ffffff" fill-opacity="0.16" stroke="{OUTLINE}" stroke-width="5.5"/>',
            f'<line x1="242" y1="242" x2="270" y2="242" stroke="{OUTLINE}" stroke-width="5.5"/>',
            f'<line x1="170" y1="238" x2="190" y2="240" stroke="{OUTLINE}" stroke-width="5"/>',
            f'<line x1="322" y1="240" x2="342" y2="238" stroke="{OUTLINE}" stroke-width="5"/>',
            '<path d="M200,226 L210,236 M280,226 L290,236" stroke="#ffffff" stroke-width="3" opacity="0.6" stroke-linecap="round"/>',
        ]
    elif spec.eyewear == "glasses_thin":
        out += [
            f'<rect x="190" y="223" width="52" height="34" rx="11" fill="#38bdf8" fill-opacity="0.14" stroke="#475569" stroke-width="4"/>',
            f'<rect x="270" y="223" width="52" height="34" rx="11" fill="#38bdf8" fill-opacity="0.14" stroke="#475569" stroke-width="4"/>',
            f'<line x1="242" y1="238" x2="270" y2="238" stroke="#475569" stroke-width="4"/>',
            '<path d="M198,230 L210,242 M278,230 L290,242" stroke="#ffffff" stroke-width="2.8" opacity="0.55" stroke-linecap="round"/>',
        ]

    # Sculpted anime nose with soft drop shadow
    out += [
        f'<path d="M255,256 Q260,262 254,267" fill="none" stroke="{spec.skin_shadow}" stroke-width="3.6" stroke-linecap="round"/>',
    ]

    # Facial hair
    if spec.facial_hair == "beard_full":
        out += [
            f'<path d="M178,256 C180,308 218,332 256,332 C294,332 332,308 334,256 '
            f'C318,284 290,296 256,296 C222,296 194,284 178,256 Z" '
            f'fill="{spec.hair}" stroke="{OUTLINE}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<path d="M222,274 Q256,266 290,274" fill="none" stroke="{spec.hair}" stroke-width="11" stroke-linecap="round"/>',
            f'<path d="M236,304 Q256,314 276,304" fill="none" stroke="{spec.hair_light}" stroke-width="3" opacity="0.4" stroke-linecap="round"/>',
        ]
    elif spec.facial_hair == "goatee":
        out.append(f'<path d="M238,300 Q256,326 274,300 Q256,308 238,300 Z" fill="{spec.hair}" stroke="{OUTLINE}" stroke-width="3.8"/>')
    elif spec.facial_hair == "stubble_turo":
        out.append(f'<path d="M214,286 Q256,322 298,286 L286,312 Q256,326 226,312 Z" fill="{spec.hair}" opacity="0.74" stroke="{OUTLINE}" stroke-width="3.5"/>')

    # Mouth + subtle lower lip shadow
    ms = spec.mouth_style
    if ms == "grin":
        out.append(f'<path d="M234,280 Q256,300 278,280 Q256,284 234,280 Z" fill="#ffffff" stroke="{OUTLINE}" stroke-width="4.4" stroke-linejoin="round"/>')
    elif ms == "happy":
        out += [
            f'<path d="M238,280 Q256,302 274,280 Z" fill="#f43f5e" stroke="{OUTLINE}" stroke-width="4.2" stroke-linejoin="round"/>',
            f'<path d="M244,282 L268,282" stroke="#ffffff" stroke-width="3.6" stroke-linecap="round"/>',
            f'<ellipse cx="256" cy="293" rx="7" ry="3.5" fill="#fb7185"/>',
        ]
    elif ms == "smirk":
        out.append(f'<path d="M238,284 Q262,288 280,276" fill="none" stroke="{OUTLINE}" stroke-width="4.8" stroke-linecap="round"/>')
    elif ms == "confident":
        out.append(f'<path d="M238,282 Q256,294 274,280" fill="none" stroke="{OUTLINE}" stroke-width="4.8" stroke-linecap="round"/>')
    elif ms == "calm":
        out.append(f'<path d="M243,284 Q256,289 269,284" fill="none" stroke="{OUTLINE}" stroke-width="4.4" stroke-linecap="round"/>')
    elif ms == "small":
        out.append(f'<path d="M246,285 Q256,290 266,285" fill="none" stroke="{OUTLINE}" stroke-width="4.2" stroke-linecap="round"/>')
    elif ms == "stern":
        out.append(f'<path d="M238,286 Q256,280 274,286" fill="none" stroke="{OUTLINE}" stroke-width="4.8" stroke-linecap="round"/>')
    else:
        out.append(f'<path d="M238,280 Q256,295 274,280" fill="none" stroke="{OUTLINE}" stroke-width="4.8" stroke-linecap="round"/>')

    out.append(f'<path d="M249,297 Q256,300 263,297" fill="none" stroke="{spec.skin_shadow}" stroke-width="2.5" opacity="0.55" stroke-linecap="round"/>')
    return out


def _render_front_hair(spec: TrainerSpec, uid: str) -> List[str]:
    h, hd, hl = spec.hair, spec.hair_dark, spec.hair_light
    st = spec.hair_style
    hf = f"url(#{uid}_hair)"
    out: List[str] = []

    if st == "blue_spiky":
        out += [
            f'<path d="M164,226 L132,160 L174,164 L194,98 L238,142 L268,90 L294,146 L346,114 L342,166 L382,160 L348,226 '
            f'L324,188 L292,208 L266,180 L242,210 L206,182 L182,208 Z" fill="{hf}" stroke="{OUTLINE}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M204,132 L226,174 M270,122 L274,172 M324,142 L302,180" stroke="{hd}" stroke-width="3.5" opacity="0.5" stroke-linecap="round"/>',
        ]
    elif st in ("spark_wild", "ace_spiky"):
        out += [
            f'<path d="M162,226 L128,164 L170,156 L184,92 L232,136 L264,82 L296,134 L348,100 L346,160 L386,170 L350,226 '
            f'L324,186 L294,214 L262,182 L232,216 L196,184 Z" fill="{hf}" stroke="{OUTLINE}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M196,130 L216,178 M264,116 L266,170 M326,132 L304,178" stroke="{hd}" stroke-width="3.5" opacity="0.5" stroke-linecap="round"/>',
        ]
    elif st == "lance_spikes":
        out += [
            f'<path d="M160,224 L136,144 L176,152 L190,78 L236,128 L262,70 L292,128 L340,84 L344,152 L380,146 L352,224 '
            f'L326,180 L288,198 L256,172 L224,198 L186,180 Z" fill="{hf}" stroke="{OUTLINE}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M202,116 L220,168 M262,104 L260,162 M320,118 L300,168" stroke="{hd}" stroke-width="3.5" opacity="0.5" stroke-linecap="round"/>',
        ]
    elif st == "brock_spikes":
        out += [
            f'<path d="M160,218 L140,154 L172,150 L178,104 L212,130 L232,88 L256,124 L282,88 L302,130 L336,104 L342,150 L372,154 L352,218 '
            f'Q256,184 160,218 Z" fill="{hf}" stroke="{OUTLINE}" stroke-width="7" stroke-linejoin="round"/>',
        ]
    elif st == "candela_spiky":
        out += [
            f'<path d="M162,226 C158,142 204,116 256,116 C308,116 354,142 350,226 '
            f'L334,192 L308,214 L282,178 L254,212 L226,178 L194,212 L176,192 Z" '
            f'fill="{hf}" stroke="{OUTLINE}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M222,136 L234,174 M284,134 L274,174" stroke="{hd}" stroke-width="3.5" opacity="0.45" stroke-linecap="round"/>',
        ]
    elif st == "blanche_sleek":
        # Sleek asymmetric ice-blue fringe framing face without awkwardly poking the eye
        out += [
            f'<path d="M158,244 C156,132 356,132 354,244 L342,306 L326,204 L288,194 L250,212 L202,194 L182,254 L170,300 Z" '
            f'fill="{hf}" stroke="{OUTLINE}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M286,154 Q248,186 208,196" fill="none" stroke="{hd}" stroke-width="4" opacity="0.65" stroke-linecap="round"/>',
            f'<path d="M332,208 L338,284 M176,220 L172,282" stroke="{hd}" stroke-width="3" opacity="0.55" stroke-linecap="round"/>',
        ]
    elif st == "arlo_swept":
        out += [
            f'<path d="M162,216 C152,138 202,92 278,92 C336,92 366,136 352,216 '
            f'L334,176 L306,194 L278,158 L242,192 L208,166 L180,194 Z" fill="{hf}" stroke="{OUTLINE}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M210,126 Q258,108 312,132" fill="none" stroke="{hl}" stroke-width="5.5" opacity="0.65" stroke-linecap="round"/>',
        ]
    elif st == "steven_swept":
        out += [
            f'<path d="M160,228 C154,140 204,102 268,104 C328,106 360,148 352,228 '
            f'L334,192 L298,218 L272,182 L226,222 L188,188 Z" fill="{hf}" stroke="{OUTLINE}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M214,132 L248,186 M294,130 L282,186" stroke="{hd}" stroke-width="3.5" opacity="0.45" stroke-linecap="round"/>',
        ]
    elif st == "cynthia_long":
        # Iconic sweeping golden fringe veiling her right eye (viewer's left) cleanly like official art
        out += [
            f'<path d="M158,236 C158,130 354,130 354,236 L342,314 L322,202 L292,190 L264,202 '
            f'C244,232 232,262 200,278 L184,236 L172,314 Z" '
            f'fill="{hf}" stroke="{OUTLINE}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M262,156 C236,192 222,226 204,264" fill="none" stroke="{hd}" stroke-width="4" opacity="0.55" stroke-linecap="round"/>',
            f'<path d="M332,212 L336,296 M176,222 L174,296" stroke="{hd}" stroke-width="3.5" opacity="0.45" stroke-linecap="round"/>',
        ]
    elif st == "volo_bang":
        # Volo's iconic golden fringe cleanly veiling his left eye (viewer's right) + swept crown lock
        out += [
            f'<path d="M160,226 C158,136 354,136 352,226 L336,204 L318,242 C304,266 286,274 268,254 '
            f'L252,200 L212,194 L176,226 Z" '
            f'fill="{hf}" stroke="{OUTLINE}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M264,186 Q282,224 294,254" fill="none" stroke="{hd}" stroke-width="3.8" opacity="0.52" stroke-linecap="round"/>',
            f'<path d="M242,136 C288,84 358,110 342,174 C324,146 286,144 256,158 Z" '
            f'fill="{hf}" stroke="{OUTLINE}" stroke-width="6.5" stroke-linejoin="round"/>',
        ]
    elif st == "penny_bicolor":
        # Natural bicolor red/blue bangs with organic overlapping locks and smooth top crown
        out += [
            # Full base silhouette in royal blue (right)
            f'<path d="M158,236 C158,132 354,132 354,236 L340,256 L320,194 L298,224 L276,194 L252,224 L224,194 L196,222 L172,256 Z" '
            f'fill="{hd}" stroke="{OUTLINE}" stroke-width="7" stroke-linejoin="round"/>',
            # Crimson red overlapping left half + playful bangs strand
            f'<path d="M158,236 C158,136 244,130 264,138 C258,162 252,188 262,210 L246,196 L224,224 L196,194 L172,256 Z" '
            f'fill="{h}" stroke="{OUTLINE}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Re-stroke outer upper crown seamlessly
            f'<path d="M158,236 C158,132 354,132 354,236" fill="none" stroke="{OUTLINE}" stroke-width="7" stroke-linecap="round"/>',
            f'<path d="M204,162 Q224,150 244,158" fill="none" stroke="{hl}" stroke-width="5" opacity="0.7" stroke-linecap="round"/>',
            f'<path d="M276,158 Q296,150 316,162" fill="none" stroke="#93c5fd" stroke-width="5" opacity="0.7" stroke-linecap="round"/>',
        ]
    elif st == "lillie_braids":
        # Elegant swept bangs + detailed woven twin front braids with ribbons!
        out += [
            f'<path d="M160,236 C158,134 354,134 352,236 L336,204 L298,214 L268,188 L244,214 L208,188 L176,204 Z" '
            f'fill="{hf}" stroke="{OUTLINE}" stroke-width="7" stroke-linejoin="round"/>',
        ]
        for bx in (176, 336):
            for by in (242, 266, 290, 314):
                out.append(f'<ellipse cx="{bx}" cy="{by}" rx="12" ry="13" fill="{h}" stroke="{OUTLINE}" stroke-width="5"/>')
            out += [
                f'<polygon points="{bx},332 {bx - 16},322 {bx - 16},342" fill="#38bdf8" stroke="{OUTLINE}" stroke-width="3.5" stroke-linejoin="round"/>',
                f'<polygon points="{bx},332 {bx + 16},322 {bx + 16},342" fill="#38bdf8" stroke="{OUTLINE}" stroke-width="3.5" stroke-linejoin="round"/>',
                f'<circle cx="{bx}" cy="332" r="5.5" fill="#bae6fd" stroke="{OUTLINE}" stroke-width="3"/>',
            ]
    elif st == "arven_fluffy":
        out += [
            f'<path d="M156,232 C148,142 202,100 256,102 C310,100 364,142 356,232 '
            f'L334,200 L310,228 L284,194 L256,232 L228,194 L202,228 L178,200 Z" '
            f'fill="{hf}" stroke="{OUTLINE}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M210,136 L222,184 M256,124 L256,184 M302,136 L290,184" stroke="{hd}" stroke-width="3.5" opacity="0.45" stroke-linecap="round"/>',
        ]
    elif st == "oak_hair":
        # Feathered swept-back silver hair with temple waves & sideburns
        out += [
            f'<path d="M158,228 C150,152 184,116 226,126 C244,110 268,110 286,126 C328,116 362,152 354,228 '
            f'L340,248 L334,190 Q288,162 256,174 Q224,162 178,190 L172,248 Z" fill="{hf}" stroke="{OUTLINE}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M196,156 Q226,142 250,154 M262,154 Q286,142 316,156" fill="none" stroke="{hd}" stroke-width="4" opacity="0.55" stroke-linecap="round"/>',
        ]
    elif st in ("slick_back", "turo_slick"):
        out += [
            f'<path d="M162,218 C158,134 212,104 256,106 C300,104 354,134 350,218 '
            f'L336,184 Q282,166 256,178 Q230,166 176,184 Z" fill="{hf}" stroke="{OUTLINE}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M206,138 Q256,122 306,138" fill="none" stroke="{hl}" stroke-width="4.5" opacity="0.55" stroke-linecap="round"/>',
        ]
        if st == "turo_slick":
            out.append(f'<path d="M236,152 Q248,194 230,210" fill="none" stroke="{h}" stroke-width="10" stroke-linecap="round"/>')
            out.append(f'<path d="M236,152 Q248,194 230,210" fill="none" stroke="{OUTLINE}" stroke-width="3" opacity="0.5" stroke-linecap="round"/>')
    elif st == "willow_swept":
        out += [
            f'<path d="M160,220 C148,136 202,96 256,100 C310,96 364,136 352,220 '
            f'L336,184 L304,200 L274,170 L242,198 L206,174 L176,196 Z" fill="{hf}" stroke="{OUTLINE}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M198,144 Q238,126 274,142 M266,134 Q300,126 324,148" fill="none" stroke="{hd}" stroke-width="4" opacity="0.45" stroke-linecap="round"/>',
        ]
    elif st == "hex_wild":
        out += [
            f'<path d="M154,244 C154,130 358,130 358,244 L344,302 L326,204 L298,238 L274,196 L256,240 L236,196 L212,238 L186,204 L168,302 Z" '
            f'fill="{hf}" stroke="{OUTLINE}" stroke-width="7" stroke-linejoin="round"/>',
        ]
    elif st == "nate_wild_visor":
        out += [
            f'<path d="M154,218 L124,152 L168,144 L186,84 L234,124 L262,78 L294,126 L340,90 L344,146 L386,156 L354,218 Z" '
            f'fill="{hf}" stroke="{OUTLINE}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M198,120 L216,174 M264,110 L264,172 M324,122 L306,174" stroke="{hd}" stroke-width="3.5" opacity="0.5" stroke-linecap="round"/>',
        ]
    elif st == "cap_spiky":
        out.append(
            f'<path d="M160,228 L150,190 L362,190 L352,228 L332,202 L302,218 L276,194 L250,220 L218,194 L188,218 Z" '
            f'fill="{hf}" stroke="{OUTLINE}" stroke-width="6.5" stroke-linejoin="round"/>'
        )
    elif st == "short_crop":
        out += [
            f'<path d="M164,212 C164,134 348,134 348,212 Q256,182 164,212 Z" '
            f'fill="{hf}" stroke="{OUTLINE}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M188,166 Q256,144 324,166" fill="none" stroke="{hl}" stroke-width="5" opacity="0.45" stroke-linecap="round"/>',
        ]
    else:
        out += [
            f'<path d="M160,236 C158,132 354,132 352,236 L338,278 L326,200 L296,218 L272,188 L250,218 L220,188 L192,216 L174,278 Z" '
            f'fill="{hf}" stroke="{OUTLINE}" stroke-width="7" stroke-linejoin="round"/>',
        ]

    if spec.extra == "nemona_streak":
        out += [
            '<path d="M286,154 C318,196 320,248 306,294" fill="none" stroke="#4ade80" stroke-width="14" stroke-linecap="round"/>',
            '<path d="M288,162 C314,200 316,244 306,286" fill="none" stroke="#bbf7d0" stroke-width="4" stroke-linecap="round"/>',
        ]

    # Segmented anime hair halo sheen when crown is visible
    if spec.hat_style == "none" and st != "penny_bicolor":
        out += [
            f'<path d="M196,164 Q224,148 248,158" fill="none" stroke="{hl}" stroke-width="6.5" stroke-linecap="round" opacity="0.72"/>',
            f'<path d="M266,158 Q290,148 316,164" fill="none" stroke="{hl}" stroke-width="6.5" stroke-linecap="round" opacity="0.72"/>',
        ]

    # Hair ornaments & accessories
    if spec.extra == "cynthia_ornaments":
        for ox in (172, 340):
            out += [
                f'<ellipse cx="{ox}" cy="186" rx="18" ry="22" fill="#18181b" stroke="{OUTLINE}" stroke-width="4.5"/>',
                f'<ellipse cx="{ox}" cy="186" rx="10" ry="12" fill="none" stroke="#facc15" stroke-width="3.5"/>',
                f'<circle cx="{ox}" cy="186" r="4.5" fill="#fef08a"/>',
            ]
    elif spec.extra == "dawn_clips":
        out += [
            f'<rect x="174" y="218" width="20" height="7.5" rx="3.5" fill="#facc15" stroke="{OUTLINE}" stroke-width="2.5" transform="rotate(-14 184 222)"/>',
            f'<rect x="318" y="218" width="20" height="7.5" rx="3.5" fill="#facc15" stroke="{OUTLINE}" stroke-width="2.5" transform="rotate(14 328 222)"/>',
        ]
    elif spec.extra == "marnie_clips":
        out += [
            f'<polygon points="154,172 178,196 146,204" fill="#ec4899" stroke="{OUTLINE}" stroke-width="4" stroke-linejoin="round"/>',
            f'<polygon points="358,172 334,196 366,204" fill="#ec4899" stroke="{OUTLINE}" stroke-width="4" stroke-linejoin="round"/>',
            f'<circle cx="160" cy="190" r="3.5" fill="#f8fafc"/>',
            f'<circle cx="352" cy="190" r="3.5" fill="#f8fafc"/>',
        ]
    elif spec.extra == "sada_fangs":
        out += [
            f'<polygon points="164,174 140,130 184,154" fill="#fefce8" stroke="{OUTLINE}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<polygon points="348,174 372,130 328,154" fill="#fefce8" stroke="{OUTLINE}" stroke-width="4.5" stroke-linejoin="round"/>',
        ]
    elif spec.extra == "ace_ribbon":
        out += [
            f'<polygon points="326,158 362,134 356,174" fill="#18181b" stroke="{OUTLINE}" stroke-width="4" stroke-linejoin="round"/>',
            f'<polygon points="326,158 300,130 294,166" fill="#18181b" stroke="{OUTLINE}" stroke-width="4" stroke-linejoin="round"/>',
            f'<circle cx="326" cy="158" r="8.5" fill="#f472b6" stroke="{OUTLINE}" stroke-width="3.5"/>',
        ]
    elif spec.extra == "ace_headset":
        out += [
            f'<rect x="146" y="218" width="18" height="44" rx="8" fill="#38bdf8" stroke="{OUTLINE}" stroke-width="4.5"/>',
            f'<rect x="348" y="218" width="18" height="44" rx="8" fill="#38bdf8" stroke="{OUTLINE}" stroke-width="4.5"/>',
            '<circle cx="155" cy="240" r="4" fill="#e0f2fe"/>',
            '<circle cx="357" cy="240" r="4" fill="#e0f2fe"/>',
        ]

    return out


def _render_hat(spec: TrainerSpec) -> List[str]:
    hs = spec.hat_style
    if hs == "none":
        return []
    hc, ha, ht = spec.hat_color, spec.hat_accent, spec.hat_trim
    out: List[str] = []

    if hs in ("red_cap", "ash_cap", "hilbert_cap", "hilda_cap", "n_cap", "paldea_cap", "kukui_cap", "rocket_cap", "elio_cap"):
        out += [
            f'<path d="M158,196 C158,106 354,106 354,196 Z" fill="{hc}" stroke="{OUTLINE}" stroke-width="7" stroke-linejoin="round"/>',
            # Subtle crown top highlight & side seam
            '<path d="M192,136 Q256,114 320,136" fill="none" stroke="#ffffff" stroke-width="4" opacity="0.24" stroke-linecap="round"/>',
        ]
        if hs in ("red_cap", "ash_cap", "hilbert_cap", "hilda_cap", "n_cap", "kukui_cap"):
            out.append(
                f'<path d="M204,192 C206,124 306,124 308,192 Z" fill="{ha}" stroke="{OUTLINE}" stroke-width="4.5"/>'
            )
        if hs == "ash_cap":
            out += [
                f'<path d="M226,172 A30,26 0 0,1 286,172" fill="none" stroke="{ht}" stroke-width="9" stroke-linecap="round"/>',
                f'<line x1="256" y1="146" x2="256" y2="174" stroke="{ht}" stroke-width="7" stroke-linecap="round"/>',
            ]
        elif hs == "red_cap":
            out.append(f'<path d="M222,174 A34,24 0 0,1 290,174 Z" fill="{hc}" stroke="{OUTLINE}" stroke-width="3.5"/>')
        elif hs in ("hilbert_cap", "hilda_cap"):
            em_c = ht if hs == "hilbert_cap" else ha
            out += [
                f'<path d="M228,176 A28,24 0 0,1 284,176" fill="none" stroke="{em_c}" stroke-width="9" stroke-linecap="round"/>',
                f'<circle cx="256" cy="176" r="7" fill="{em_c}"/>',
            ]
        elif hs == "paldea_cap":
            out += [
                f'<polygon points="256,134 278,162 256,186 234,162" fill="{ha}" stroke="#facc15" stroke-width="4"/>',
                '<circle cx="256" cy="160" r="6" fill="#fef08a"/>',
            ]
        elif hs == "elio_cap":
            out += [
                f'<path d="M214,192 A42,34 0 0,1 298,192 Z" fill="{ha}" stroke="{OUTLINE}" stroke-width="4.5"/>',
                f'<path d="M228,192 A28,22 0 0,1 284,192" fill="none" stroke="{ht}" stroke-width="8"/>',
            ]
        elif hs == "n_cap":
            out.append(f'<rect x="242" y="148" width="28" height="24" rx="4" fill="{hc}"/>')
        elif hs == "rocket_cap":
            out.append('<path d="M192,150 Q256,134 320,150" fill="none" stroke="#52525b" stroke-width="4.5" stroke-linecap="round"/>')
        bill_c = hc if hs in ("red_cap", "ash_cap", "paldea_cap", "rocket_cap", "kukui_cap") else ha
        if hs == "hilbert_cap":
            bill_c = "#1e293b"
        elif hs == "n_cap":
            bill_c = "#18181b"
        out += [
            f'<path d="M142,196 Q256,168 382,200 Q256,216 142,196 Z" fill="{bill_c}" stroke="{OUTLINE}" stroke-width="7" stroke-linejoin="round"/>',
            '<path d="M168,192 Q256,176 350,196" fill="none" stroke="#ffffff" stroke-width="2.5" opacity="0.28" stroke-linecap="round"/>',
        ]
    elif hs == "ethan_cap":
        out += [
            f'<path d="M158,196 C158,106 354,106 354,196 Z" fill="{hc}" stroke="{OUTLINE}" stroke-width="7"/>',
            '<path d="M196,136 Q256,116 316,136" fill="none" stroke="#ffffff" stroke-width="4" opacity="0.3" stroke-linecap="round"/>',
            f'<path d="M158,186 Q256,166 354,186 L354,198 Q256,182 158,198 Z" fill="{ha}" stroke="{OUTLINE}" stroke-width="4.5"/>',
            f'<path d="M110,190 Q152,170 178,196 Q148,210 110,190 Z" fill="{ha}" stroke="{OUTLINE}" stroke-width="6.5"/>',
        ]
    elif hs == "calem_cap":
        out += [
            f'<path d="M158,196 C158,106 354,106 354,196 Z" fill="{hc}" stroke="{OUTLINE}" stroke-width="7"/>',
            f'<rect x="190" y="146" width="56" height="30" rx="10" fill="#111827" stroke="#f8fafc" stroke-width="4"/>',
            f'<rect x="266" y="146" width="56" height="30" rx="10" fill="#111827" stroke="#f8fafc" stroke-width="4"/>',
            f'<line x1="246" y1="159" x2="266" y2="159" stroke="#f8fafc" stroke-width="4"/>',
            '<path d="M200,154 L218,168 M276,154 L294,168" stroke="#38bdf8" stroke-width="3.5" opacity="0.55" stroke-linecap="round"/>',
            f'<path d="M142,196 Q256,170 376,198 Q256,214 142,196 Z" fill="{hc}" stroke="{OUTLINE}" stroke-width="7"/>',
        ]
    elif hs == "leon_crown_cap":
        out += [
            f'<path d="M160,196 C160,116 352,116 352,196 Z" fill="{hc}" stroke="{OUTLINE}" stroke-width="7"/>',
            f'<polygon points="182,150 198,90 230,128 256,78 282,128 314,90 330,150" fill="{ha}" stroke="{OUTLINE}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<polygon points="194,146 206,108 232,136 256,96 280,136 306,108 318,146" fill="#fef08a" opacity="0.45"/>',
            f'<circle cx="256" cy="126" r="8" fill="#dc2626" stroke="{OUTLINE}" stroke-width="3"/>',
            f'<circle cx="216" cy="134" r="5" fill="#38bdf8"/>',
            f'<circle cx="296" cy="134" r="5" fill="#38bdf8"/>',
            f'<path d="M144,196 Q256,174 376,198 Q256,214 144,196 Z" fill="{hc}" stroke="{OUTLINE}" stroke-width="7"/>',
        ]
    elif hs in ("leaf_sunhat", "lillie_sunhat", "serena_hat"):
        out += [
            f'<ellipse cx="256" cy="184" rx="142" ry="27" fill="{hc}" stroke="{OUTLINE}" stroke-width="7"/>',
            f'<path d="M174,182 C176,102 336,102 338,182 Z" fill="{hc}" stroke="{OUTLINE}" stroke-width="7"/>',
            '<path d="M202,126 Q256,110 310,126" fill="none" stroke="#ffffff" stroke-width="4" opacity="0.4" stroke-linecap="round"/>',
            f'<path d="M176,174 Q256,192 336,174" fill="none" stroke="{ha}" stroke-width="14" stroke-linecap="round"/>',
        ]
        if hs == "leaf_sunhat":
            out += [
                f'<circle cx="256" cy="154" r="14" fill="{ha}" stroke="{OUTLINE}" stroke-width="3.5"/>',
                '<circle cx="256" cy="154" r="6" fill="#f8fafc"/>',
            ]
        elif hs == "lillie_sunhat":
            out += [
                f'<polygon points="326,172 356,154 354,188" fill="{ha}" stroke="{OUTLINE}" stroke-width="3.5" stroke-linejoin="round"/>',
                f'<circle cx="326" cy="172" r="8" fill="#bae6fd" stroke="{OUTLINE}" stroke-width="3"/>',
            ]
        elif hs == "serena_hat":
            out += [
                f'<rect x="196" y="142" width="48" height="26" rx="8" fill="#111827" stroke="#f8fafc" stroke-width="3.5"/>',
                f'<rect x="268" y="142" width="48" height="26" rx="8" fill="#111827" stroke="#f8fafc" stroke-width="3.5"/>',
                f'<line x1="244" y1="154" x2="268" y2="154" stroke="#f8fafc" stroke-width="3.5"/>',
                '<path d="M206,148 L220,162 M278,148 L292,162" stroke="#f472b6" stroke-width="3" opacity="0.55" stroke-linecap="round"/>',
            ]
    elif hs == "lyra_hat":
        out += [
            f'<path d="M144,196 C130,100 382,100 368,196 Z" fill="{hc}" stroke="{OUTLINE}" stroke-width="7"/>',
            f'<path d="M162,188 Q256,170 350,188" fill="none" stroke="{ha}" stroke-width="14" stroke-linecap="round"/>',
            f'<polygon points="326,170 366,140 366,194" fill="{ha}" stroke="{OUTLINE}" stroke-width="4.5" stroke-linejoin="round"/>',
            f'<circle cx="326" cy="170" r="12" fill="{ha}" stroke="{OUTLINE}" stroke-width="4"/>',
        ]
    elif hs in ("lucas_beret", "gloria_beret", "volo_cap"):
        out += [
            f'<path d="M148,196 C134,106 360,94 366,186 C320,196 196,204 148,196 Z" fill="{hc}" stroke="{OUTLINE}" stroke-width="7" stroke-linejoin="round"/>',
            '<path d="M194,132 Q256,114 316,128" fill="none" stroke="#ffffff" stroke-width="4" opacity="0.25" stroke-linecap="round"/>',
        ]
        if hs != "volo_cap":
            out.append(f'<circle cx="256" cy="106" r="10" fill="{ha}" stroke="{OUTLINE}" stroke-width="4"/>')
        if hs == "lucas_beret":
            out.append(f'<path d="M226,174 A30,22 0 0,1 286,174" fill="none" stroke="{ha}" stroke-width="8" stroke-linecap="round"/>')
        elif hs == "volo_cap":
            out += [
                f'<path d="M160,184 Q256,166 352,180" fill="none" stroke="{ha}" stroke-width="10" stroke-linecap="round"/>',
                f'<path d="M236,158 Q256,136 276,158 Q256,166 236,158 Z" fill="#facc15" stroke="{OUTLINE}" stroke-width="3.5"/>',
            ]
    elif hs in ("dawn_beanie", "victor_beanie"):
        out += [
            f'<path d="M160,196 C160,102 352,102 352,196 Z" fill="{hc}" stroke="{OUTLINE}" stroke-width="7"/>',
            f'<rect x="152" y="176" width="208" height="24" rx="12" fill="{ha}" stroke="{OUTLINE}" stroke-width="5.5"/>',
        ]
        if hs == "dawn_beanie":
            out += [
                f'<path d="M224,174 A32,26 0 0,1 288,174" fill="none" stroke="{ha}" stroke-width="10" stroke-linecap="round"/>',
                f'<circle cx="256" cy="174" r="8" fill="{ha}"/>',
            ]
        else:
            out += [
                '<line x1="208" y1="178" x2="208" y2="198" stroke="#1e293b" stroke-width="3.5"/>',
                '<line x1="256" y1="178" x2="256" y2="198" stroke="#1e293b" stroke-width="3.5"/>',
                '<line x1="304" y1="178" x2="304" y2="198" stroke="#1e293b" stroke-width="3.5"/>',
            ]
    elif hs == "selene_hat":
        out += [
            f'<path d="M158,196 C158,106 354,106 354,196 Q318,174 288,196 Q256,174 224,196 Q192,174 158,196 Z" '
            f'fill="{hc}" stroke="{OUTLINE}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M174,174 Q256,162 338,174" fill="none" stroke="{ha}" stroke-width="8"/>',
            f'<circle cx="318" cy="170" r="14" fill="{ht}" stroke="{OUTLINE}" stroke-width="3.5"/>',
            '<circle cx="318" cy="170" r="5" fill="#f97316"/>',
        ]
    elif hs == "brendan_hat":
        out += [
            f'<path d="M154,196 C152,100 360,100 358,196 Z" fill="{hc}" stroke="{OUTLINE}" stroke-width="7"/>',
            f'<rect x="156" y="168" width="200" height="30" rx="12" fill="{ht}" stroke="{OUTLINE}" stroke-width="5.5"/>',
            f'<path d="M226,184 A30,18 0 0,1 286,184" fill="none" stroke="{ha}" stroke-width="9" stroke-linecap="round"/>',
        ]
    elif hs in ("may_bandana", "hisui_kerchief"):
        out += [
            f'<path d="M158,192 C164,124 348,124 354,192 Q256,174 158,192 Z" fill="{hc}" stroke="{OUTLINE}" stroke-width="7"/>',
            f'<path d="M188,172 Q256,158 324,172" fill="none" stroke="{ha}" stroke-width="9" stroke-linecap="round"/>',
            f'<path d="M242,134 L214,94 L256,120 L298,94 L270,134 Z" fill="{hc}" stroke="{OUTLINE}" stroke-width="6.5" stroke-linejoin="round"/>',
        ]
    elif hs in ("rosa_visor", "nate_visor"):
        out += [
            f'<path d="M146,196 Q256,164 366,196 L354,214 Q256,186 158,214 Z" fill="{hc}" stroke="{OUTLINE}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M188,186 Q256,172 324,186" fill="none" stroke="{ha}" stroke-width="8" stroke-linecap="round"/>',
        ]

    return out


def _render_ballguy(spec: TrainerSpec, uid: str) -> List[str]:
    out = _render_outfit(spec, uid)
    out += [
        f'<rect x="234" y="294" width="44" height="44" rx="14" fill="#2563eb" stroke="{OUTLINE}" stroke-width="6.5"/>',
        f'<circle cx="256" cy="206" r="108" fill="#f8fafc" stroke="{OUTLINE}" stroke-width="8"/>',
        f'<path d="M148,206 A108,108 0 0,1 364,206 Z" fill="url(#{uid}_outfit)" stroke="{OUTLINE}" stroke-width="7"/>',
        # Glossy 3D Poké Ball dome sheen + lower hemisphere cel shadow
        '<ellipse cx="212" cy="144" rx="38" ry="19" fill="#ffffff" opacity="0.38" transform="rotate(-24 212 144)"/>',
        '<circle cx="192" cy="166" r="7" fill="#ffffff" opacity="0.45"/>',
        '<path d="M162,252 A104,104 0 0,0 350,252 A108,82 0 0,1 162,252 Z" fill="#cbd5e1" opacity="0.68"/>',
        f'<rect x="146" y="194" width="220" height="24" fill="{OUTLINE}"/>',
        f'<circle cx="256" cy="206" r="34" fill="#f8fafc" stroke="{OUTLINE}" stroke-width="9"/>',
        f'<circle cx="256" cy="206" r="18" fill="#e2e8f0" stroke="{OUTLINE}" stroke-width="4.5"/>',
        '<circle cx="249" cy="199" r="5.5" fill="#ffffff"/>',
    ]
    return out


def render_trainer_svg(slug: str) -> str:
    spec = TRAINER_AVATAR_SPECS[slug]
    uid = f"tr_{slug}"
    parts: List[str] = []

    parts += _render_backdrop_motif(spec)

    if spec.hair_style == "ballguy":
        parts += _render_ballguy(spec, uid)
    else:
        parts += _render_back_hair(spec, uid)
        parts += _render_outfit(spec, uid)
        parts += _render_face_and_eyes(spec, uid)
        parts += _render_front_hair(spec, uid)
        parts += _render_hat(spec)

    # Subtle inner glass rim highlight for collectible portrait polish
    parts.append(
        '<path d="M74,162 A216,216 0 0,1 398,94" fill="none" stroke="#ffffff" stroke-width="4" opacity="0.22" stroke-linecap="round"/>'
    )

    body = "\n    ".join(parts)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512" '
        f'role="img" aria-label="Trainer {slug}">\n'
        f'  <defs>\n'
        f'    <radialGradient id="{uid}_bg" cx="50%" cy="34%" r="62%">\n'
        f'      <stop offset="0%" stop-color="{spec.bg_inner}"/>\n'
        f'      <stop offset="76%" stop-color="{spec.bg_outer}"/>\n'
        f'      <stop offset="100%" stop-color="#050811"/>\n'
        f'    </radialGradient>\n'
        f'    <linearGradient id="{uid}_skin" x1="25%" y1="0%" x2="85%" y2="100%">\n'
        f'      <stop offset="0%" stop-color="{spec.skin}"/>\n'
        f'      <stop offset="78%" stop-color="{spec.skin}"/>\n'
        f'      <stop offset="100%" stop-color="{spec.skin_shadow}"/>\n'
        f'    </linearGradient>\n'
        f'    <linearGradient id="{uid}_hair" x1="20%" y1="0%" x2="80%" y2="100%">\n'
        f'      <stop offset="0%" stop-color="{spec.hair_light}"/>\n'
        f'      <stop offset="32%" stop-color="{spec.hair}"/>\n'
        f'      <stop offset="100%" stop-color="{spec.hair_dark}"/>\n'
        f'    </linearGradient>\n'
        f'    <linearGradient id="{uid}_outfit" x1="20%" y1="0%" x2="80%" y2="100%">\n'
        f'      <stop offset="0%" stop-color="{spec.outfit_main}"/>\n'
        f'      <stop offset="100%" stop-color="{spec.outfit_dark}"/>\n'
        f'    </linearGradient>\n'
        f'    <linearGradient id="{uid}_eye" x1="0%" y1="0%" x2="0%" y2="100%">\n'
        f'      <stop offset="0%" stop-color="#0f172a"/>\n'
        f'      <stop offset="40%" stop-color="{spec.eye_color}"/>\n'
        f'      <stop offset="100%" stop-color="{spec.eye_glow}"/>\n'
        f'    </linearGradient>\n'
        f'    <clipPath id="{uid}_clip">\n'
        f'      <circle cx="256" cy="256" r="228"/>\n'
        f'    </clipPath>\n'
        f'  </defs>\n'
        f'  <circle cx="256" cy="256" r="228" fill="url(#{uid}_bg)" stroke="{spec.aura_color}" stroke-opacity="0.58" stroke-width="7"/>\n'
        f'  <g clip-path="url(#{uid}_clip)">\n    {body}\n  </g>\n'
        f'  <circle cx="256" cy="256" r="228" fill="none" stroke="{OUTLINE}" stroke-width="8"/>\n'
        f'</svg>\n'
    )
