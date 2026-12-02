#!/usr/bin/env python3
"""
TradeSync PG — Original Copyright-Free SVG Creature Generator (v4.0 Preparation).

Generates clean, high-definition (512x512 viewBox, razor-sharp at 720p/1080p)
100% original stylized vector SVG sprites for both `normal` and `shiny` palettes,
stored in `assets/v4-sprites/svg/` WITHOUT applying them to the app yet.

Usage:
  python3 scripts/generate_v4_sprites.py --start 1 --end 50
"""

from __future__ import annotations

import argparse
import json
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, List, Optional, Tuple

REPO_ROOT = Path(__file__).resolve().parent.parent
OUT_ROOT = REPO_ROOT / "assets" / "v4-sprites"
SVG_DIR = OUT_ROOT / "svg"
MANIFEST_PATH = OUT_ROOT / "manifest.json"

# Archetype visual blueprints: each species (#001..#050) has bespoke silhouette,
# anatomy accent, primary/secondary/accent colors (normal & shiny), and scale.
# Format:
# dexId: (name, archetype, normalPalette(bg, primary, secondary, accent, eye),
#         shinyPalette(bg, primary, secondary, accent, eye), stageScale, extras)
SPECIES_BATCH_1: Dict[int, dict] = {
    1:  {"n": "Bulbasaur",  "a": "bulb_quad",   "np": ("#1f3a2e","#62c3a4","#3a8f6e","#4da65b","#e11d48"), "sp": ("#293b1f","#8cd977","#59a845","#94c93d","#f43f5e"), "sc": 0.86, "ex": "seed_bulb"},
    2:  {"n": "Ivysaur",    "a": "bulb_quad",   "np": ("#1d3538","#4ab3b0","#2e7d82","#f472b6","#e11d48"), "sp": ("#2c3820","#7fd46b","#4d9c48","#fbbf24","#ef4444"), "sc": 0.94, "ex": "flower_bud"},
    3:  {"n": "Venusaur",   "a": "bulb_quad",   "np": ("#1b3436","#3ea19c","#286e70","#f43f5e","#dc2626"), "sp": ("#2c361e","#6fc763","#448a3e","#facc15","#ef4444"), "sc": 1.04, "ex": "full_bloom"},
    4:  {"n": "Charmander", "a": "flame_biped", "np": ("#3a2318","#f97316","#fde08d","#ef4444","#0ea5e9"), "sp": ("#3a3016","#facc15","#fef3c7","#f97316","#0284c7"), "sc": 0.86, "ex": "tail_flame"},
    5:  {"n": "Charmeleon", "a": "flame_biped", "np": ("#3d1c1a","#dc2626","#fca5a5","#f97316","#0284c7"), "sp": ("#3b2e16","#eab308","#fde68a","#fb923c","#0369a1"), "sc": 0.95, "ex": "horn_flame"},
    6:  {"n": "Charizard",  "a": "winged_drake","np": ("#3d2116","#ea580c","#fde68a","#0d9488","#0ea5e9"), "sp": ("#1e2029","#2e3240","#fca5a5","#dc2626","#ef4444"), "sc": 1.05, "ex": "dragon_wings"},
    7:  {"n": "Squirtle",   "a": "shell_biped", "np": ("#162f3d","#60a5fa","#b45309","#fef3c7","#7c2d12"), "sp": ("#1a3638","#67e8f9","#16a34a","#fef3c7","#7c2d12"), "sc": 0.86, "ex": "curl_tail"},
    8:  {"n": "Wartortle",  "a": "shell_biped", "np": ("#1b2a47","#6366f1","#92400e","#e0e7ff","#7c2d12"), "sp": ("#2b1e44","#9333ea","#15803d","#dcfce7","#7c2d12"), "sc": 0.95, "ex": "feather_ears"},
    9:  {"n": "Blastoise",  "a": "shell_biped", "np": ("#172945","#2563eb","#92400e","#cbd5e1","#991b1b"), "sp": ("#2b1d45","#7e22ce","#15803d","#e2e8f0","#991b1b"), "sc": 1.05, "ex": "hydro_cannons"},
    10: {"n": "Caterpie",   "a": "larva",       "np": ("#1f3820","#4ade80","#fef08a","#ef4444","#1e293b"), "sp": ("#3b3216","#facc15","#fef9c3","#f97316","#1e293b"), "sc": 0.84, "ex": "y_antenna"},
    11: {"n": "Metapod",    "a": "cocoon",      "np": ("#1e3a24","#22c55e","#15803d","#86efac","#1e293b"), "sp": ("#3b2216","#ea580c","#9a3412","#fdba74","#1e293b"), "sc": 0.90, "ex": "crescent_shell"},
    12: {"n": "Butterfree", "a": "butterfly",   "np": ("#272245","#6366f1","#f8fafc","#ef4444","#dc2626"), "sp": ("#362140","#9333ea","#fce7f3","#22c55e","#16a34a"), "sc": 0.98, "ex": "broad_wings"},
    13: {"n": "Weedle",     "a": "larva",       "np": ("#382819","#d97706","#fde68a","#f472b6","#1e293b"), "sp": ("#3b3519","#eab308","#fef9c3","#fb7185","#1e293b"), "sc": 0.84, "ex": "nose_horn"},
    14: {"n": "Kakuna",     "a": "cocoon",      "np": ("#3a2f16","#eab308","#a16207","#fef08a","#1e293b"), "sp": ("#1e3a24","#4ade80","#166534","#bbf7d0","#1e293b"), "sc": 0.90, "ex": "shield_pupa"},
    15: {"n": "Beedrill",   "a": "wasp",        "np": ("#382e14","#facc15","#1e293b","#e0f2fe","#ef4444"), "sp": ("#1f3a23","#84cc16","#1e293b","#dcfce7","#0ea5e9"), "sc": 1.00, "ex": "twin_lances"},
    16: {"n": "Pidgey",     "a": "avian",       "np": ("#36291c","#c28750","#fef3c7","#92400e","#1e293b"), "sp": ("#383118","#d4b04c","#fefce8","#a16207","#1e293b"), "sc": 0.85, "ex": "crest_tuft"},
    17: {"n": "Pidgeotto",  "a": "avian",       "np": ("#36271c","#b87a44","#fef3c7","#ef4444","#1e293b"), "sp": ("#3a3118","#d9b648","#fef9c3","#f59e0b","#1e293b"), "sc": 0.95, "ex": "long_crest"},
    18: {"n": "Pidgeot",    "a": "avian",       "np": ("#38251a","#b4733c","#fef3c7","#f43f5e","#1e293b"), "sp": ("#3b3316","#eab308","#fef9c3","#f59e0b","#1e293b"), "sc": 1.04, "ex": "royal_plume"},
    19: {"n": "Rattata",    "a": "rodent",      "np": ("#2e1f3d","#9333ea","#fef3c7","#c084fc","#dc2626"), "sp": ("#2b331c","#84a942","#fef9c3","#bef264","#dc2626"), "sc": 0.84, "ex": "whiskers"},
    20: {"n": "Raticate",   "a": "rodent",      "np": ("#38291a","#b87d4b","#fef3c7","#78350f","#1e293b"), "sp": ("#3d211c","#c2410c","#fed7aa","#9a3412","#1e293b"), "sc": 0.96, "ex": "big_fangs"},
    21: {"n": "Spearow",    "a": "avian",       "np": ("#38221c","#a16236","#f43f5e","#fef3c7","#1e293b"), "sp": ("#353016","#bfa636","#eab308","#fef9c3","#1e293b"), "sc": 0.86, "ex": "hook_beak"},
    22: {"n": "Fearow",     "a": "avian",       "np": ("#382419","#9a5b32","#ef4444","#fde68a","#1e293b"), "sp": ("#333318","#9ea63a","#d97706","#fef08a","#1e293b"), "sc": 1.03, "ex": "crown_beak"},
    23: {"n": "Ekans",      "a": "serpent",     "np": ("#2e1c3b","#9333ea","#facc15","#c084fc","#eab308"), "sp": ("#25361b","#65a30d","#fde047","#a3e635","#f59e0b"), "sc": 0.88, "ex": "rattle_coil"},
    24: {"n": "Arbok",      "a": "serpent",     "np": ("#2b1a3d","#7e22ce","#f43f5e","#facc15","#fef08a"), "sp": ("#383016","#ca8a04","#ef4444","#fde047","#ef4444"), "sc": 1.02, "ex": "cobra_hood"},
    25: {"n": "Pikachu",    "a": "elec_mouse",  "np": ("#3a3214","#facc15","#ef4444","#78350f","#1e293b"), "sp": ("#3d2914","#f59e0b","#ef4444","#78350f","#1e293b"), "sc": 0.90, "ex": "bolt_tail"},
    26: {"n": "Raichu",     "a": "elec_mouse",  "np": ("#3d2714","#f97316","#facc15","#78350f","#1e293b"), "sp": ("#402014","#ea580c","#fde047","#7c2d12","#1e293b"), "sc": 0.98, "ex": "long_bolt"},
    27: {"n": "Sandshrew",  "a": "pangolin",    "np": ("#3a3118","#e6c453","#fef3c7","#b45309","#1e293b"), "sp": ("#1f3822","#65c466","#ecfccb","#3f6212","#1e293b"), "sc": 0.86, "ex": "brick_scales"},
    28: {"n": "Sandslash",  "a": "pangolin",    "np": ("#3a2d16","#d9b44a","#92400e","#fef3c7","#1e293b"), "sp": ("#3a1d1c","#c8a951","#b91c1c","#fef3c7","#1e293b"), "sc": 0.98, "ex": "back_quills"},
    29: {"n": "Nidoran♀",   "a": "spiked_quad", "np": ("#1d2e42","#7dd3fc","#38bdf8","#e0f2fe","#dc2626"), "sp": ("#351e3d","#c084fc","#9333ea","#f3e8ff","#16a34a"), "sc": 0.84, "ex": "rabbit_ears"},
    30: {"n": "Nidorina",   "a": "spiked_quad", "np": ("#1a3040","#5bb6e8","#0284c7","#e0f2fe","#dc2626"), "sp": ("#381e3b","#b57be6","#7e22ce","#f3e8ff","#16a34a"), "sc": 0.93, "ex": "dorsal_spines"},
    31: {"n": "Nidoqueen",  "a": "armored_biped","np": ("#172c42","#3b82f6","#fef3c7","#1d4ed8","#dc2626"), "sp": ("#1c3825","#4ade80","#f472b6","#15803d","#dc2626"), "sc": 1.04, "ex": "armor_plates"},
    32: {"n": "Nidoran♂",   "a": "spiked_quad", "np": ("#331d3d","#a855f7","#7e22ce","#f3e8ff","#dc2626"), "sp": ("#1a3240","#38bdf8","#0284c7","#e0f2fe","#dc2626"), "sc": 0.84, "ex": "forehead_horn"},
    33: {"n": "Nidorino",   "a": "spiked_quad", "np": ("#301b3d","#9333ea","#6b21a8","#e9d5ff","#dc2626"), "sp": ("#183042","#0ea5e9","#0369a1","#bae6fd","#dc2626"), "sc": 0.94, "ex": "tall_horn"},
    34: {"n": "Nidoking",   "a": "armored_biped","np": ("#2e183d","#7e22ce","#e2e8f0","#581c87","#dc2626"), "sp": ("#172c47","#2563eb","#e2e8f0","#1e40af","#dc2626"), "sc": 1.05, "ex": "king_horn"},
    35: {"n": "Clefairy",   "a": "star_puff",   "np": ("#3d2433","#f9a8d4","#9d174d","#fdf2f8","#1e293b"), "sp": ("#273828","#fbcfe8","#22c55e","#ecfdf5","#1e293b"), "sc": 0.88, "ex": "curl_wings"},
    36: {"n": "Clefable",   "a": "star_puff",   "np": ("#3b2232","#f472b6","#831843","#fce7f3","#1e293b"), "sp": ("#253827","#f9a8d4","#4ade80","#dcfce7","#1e293b"), "sc": 0.98, "ex": "fairy_wings"},
    37: {"n": "Vulpix",     "a": "fox",         "np": ("#3b2218","#ea580c","#f97316","#fde68a","#7c2d12"), "sp": ("#383118","#eab308","#facc15","#fef9c3","#92400e"), "sc": 0.88, "ex": "six_tails"},
    38: {"n": "Ninetales",  "a": "fox",         "np": ("#38311c","#fde68a","#f59e0b","#ef4444","#dc2626"), "sp": ("#242938","#cbd5e1","#94a3b8","#60a5fa","#ef4444"), "sc": 1.02, "ex": "nine_tails"},
    39: {"n": "Jigglypuff", "a": "round_singer","np": ("#3d2434","#f9a8d4","#fbcfe8","#38bdf8","#0284c7"), "sp": ("#2b223d","#f5c2e7","#e9d5ff","#22c55e","#16a34a"), "sc": 0.88, "ex": "forehead_curl"},
    40: {"n": "Wigglytuff", "a": "round_singer","np": ("#3b2234","#f472b6","#fdf2f8","#38bdf8","#0284c7"), "sp": ("#2f203d","#e879f9","#fae8ff","#22c55e","#16a34a"), "sc": 0.98, "ex": "tall_bunny"},
    41: {"n": "Zubat",      "a": "bat",         "np": ("#1b2542","#3b82f6","#a855f7","#93c5fd","#1e293b"), "sp": ("#1f3822","#4ade80","#84cc16","#bbf7d0","#1e293b"), "sc": 0.88, "ex": "sonic_ears"},
    42: {"n": "Golbat",     "a": "bat",         "np": ("#192342","#2563eb","#7e22ce","#f8fafc","#1e293b"), "sp": ("#1e3820","#22c55e","#ec4899","#f8fafc","#1e293b"), "sc": 0.99, "ex": "wide_fangs"},
    43: {"n": "Oddish",     "a": "plant_orb",   "np": ("#1b2b3d","#3b82f6","#22c55e","#15803d","#ef4444"), "sp": ("#1f3822","#4ade80","#16a34a","#bbf7d0","#ef4444"), "sc": 0.85, "ex": "leaf_crown"},
    44: {"n": "Gloom",      "a": "plant_orb",   "np": ("#1e293d","#3b82f6","#b91c1c","#f97316","#1e293b"), "sp": ("#273820","#65a30d","#eab308","#fde047","#1e293b"), "sc": 0.93, "ex": "nectar_bud"},
    45: {"n": "Vileplume",  "a": "plant_orb",   "np": ("#242440","#4f46e5","#dc2626","#fef3c7","#ef4444"), "sp": ("#253820","#65a30d","#ea580c","#fde047","#ef4444"), "sc": 1.02, "ex": "giant_petal"},
    46: {"n": "Paras",      "a": "mushroom_bug","np": ("#3b2516","#f97316","#ef4444","#fde047","#1e293b"), "sp": ("#3b1c18","#dc2626","#f59e0b","#fef08a","#1e293b"), "sc": 0.86, "ex": "twin_caps"},
    47: {"n": "Parasect",   "a": "mushroom_bug","np": ("#3d2116","#ea580c","#dc2626","#fde047","#f8fafc"), "sp": ("#3b1c18","#c2410c","#eab308","#fef9c3","#f8fafc"), "sc": 0.98, "ex": "mega_cap"},
    48: {"n": "Venonat",    "a": "fluff_moth",  "np": ("#2a1d3d","#6b21a8","#ef4444","#f8fafc","#dc2626"), "sp": ("#241e42","#581c87","#38bdf8","#e0f2fe","#0ea5e9"), "sc": 0.88, "ex": "radar_eyes"},
    49: {"n": "Venomoth",   "a": "butterfly",   "np": ("#2e2040","#a855f7","#d8b4fe","#fef08a","#7e22ce"), "sp": ("#1b2a47","#38bdf8","#bae6fd","#fde047","#0284c7"), "sc": 1.00, "ex": "moth_wings"},
    50: {"n": "Diglett",    "a": "mole",        "np": ("#332519","#92400e","#f472b6","#78350f","#1e293b"), "sp": ("#2b2233","#92400e","#60a5fa","#78350f","#1e293b"), "sc": 0.88, "ex": "earth_mound"},
}


def build_archetype_svg(dex_id: int, spec: dict, shiny: bool) -> str:
    bg, c1, c2, c3, eye = spec["sp"] if shiny else spec["np"]
    arch = spec["a"]
    sc = spec["sc"]
    name = spec["n"]
    ex = spec["ex"]
    uid = f"g{dex_id}{'s' if shiny else 'n'}"

    shapes: List[str] = []

    if arch == "bulb_quad":
        # Back botanical element
        if ex == "seed_bulb":
            shapes.append(f'<path d="M200,210 C190,120 256,88 256,88 C256,88 322,120 312,210 Z" fill="{c3}" stroke="#0f172a" stroke-width="8" stroke-linejoin="round"/>')
            shapes.append(f'<path d="M256,94 C244,142 246,182 256,208" fill="none" stroke="{c2}" stroke-width="6" stroke-linecap="round"/>')
        elif ex == "flower_bud":
            shapes.append(f'<path d="M168,215 L256,145 L344,215 L256,232 Z" fill="{c2}" stroke="#0f172a" stroke-width="8" stroke-linejoin="round"/>')
            shapes.append(f'<path d="M214,180 C210,118 256,92 256,92 C256,92 302,118 298,180 Z" fill="{c3}" stroke="#0f172a" stroke-width="8" stroke-linejoin="round"/>')
        else:
            shapes.append(f'<path d="M138,225 L256,155 L374,225 L256,245 Z" fill="{c2}" stroke="#0f172a" stroke-width="8" stroke-linejoin="round"/>')
            shapes.append(f'<ellipse cx="256" cy="148" rx="92" ry="44" fill="{c3}" stroke="#0f172a" stroke-width="8"/>')
            shapes.append(f'<circle cx="256" cy="144" r="26" fill="#fde047" stroke="#0f172a" stroke-width="6"/>')
        # Quadruped body + ears + spots
        shapes.append(f'<ellipse cx="256" cy="296" rx="118" ry="86" fill="url(#{uid}_body)" stroke="#0f172a" stroke-width="9"/>')
        shapes.append(f'<polygon points="168,236 146,192 204,214" fill="{c1}" stroke="#0f172a" stroke-width="8" stroke-linejoin="round"/>')
        shapes.append(f'<polygon points="344,236 366,192 308,214" fill="{c1}" stroke="#0f172a" stroke-width="8" stroke-linejoin="round"/>')
        shapes.append(f'<rect x="166" y="346" width="44" height="58" rx="18" fill="{c2}" stroke="#0f172a" stroke-width="8"/>')
        shapes.append(f'<rect x="302" y="346" width="44" height="58" rx="18" fill="{c2}" stroke="#0f172a" stroke-width="8"/>')
        shapes.append(f'<circle cx="206" cy="276" r="16" fill="{c2}" opacity="0.65"/>')
        shapes.append(f'<circle cx="310" cy="284" r="12" fill="{c2}" opacity="0.65"/>')
        shapes.append(f'<circle cx="218" cy="296" r="14" fill="{eye}"/><circle cx="294" cy="296" r="14" fill="{eye}"/>')
        shapes.append('<circle cx="214" cy="291" r="4.5" fill="#fff"/><circle cx="290" cy="291" r="4.5" fill="#fff"/>')
        shapes.append('<path d="M236,330 Q256,346 276,330" fill="none" stroke="#0f172a" stroke-width="7" stroke-linecap="round"/>')

    elif arch in ("flame_biped", "winged_drake"):
        if arch == "winged_drake":
            shapes.append(f'<path d="M220,248 L88,128 C76,184 102,256 176,288 Z" fill="{c3}" stroke="#0f172a" stroke-width="8" stroke-linejoin="round"/>')
            shapes.append(f'<path d="M292,248 L424,128 C436,184 410,256 336,288 Z" fill="{c3}" stroke="#0f172a" stroke-width="8" stroke-linejoin="round"/>')
        # Tail + flame
        shapes.append(f'<path d="M312,340 Q390,342 404,268" fill="none" stroke="{c1}" stroke-width="22" stroke-linecap="round"/>')
        shapes.append(f'<path d="M404,268 C382,238 408,196 414,192 C422,206 444,234 422,268 Z" fill="{c3}" stroke="#0f172a" stroke-width="6"/>')
        shapes.append('<circle cx="412" cy="242" r="11" fill="#fef08a"/>')
        # Body + belly + head
        shapes.append(f'<ellipse cx="256" cy="316" rx="82" ry="92" fill="url(#{uid}_body)" stroke="#0f172a" stroke-width="9"/>')
        shapes.append(f'<ellipse cx="256" cy="328" rx="48" ry="62" fill="{c2}"/>')
        shapes.append(f'<circle cx="256" cy="196" r="68" fill="url(#{uid}_body)" stroke="#0f172a" stroke-width="9"/>')
        if ex in ("horn_flame", "dragon_wings"):
            shapes.append(f'<polygon points="214,142 190,94 238,132" fill="{c1}" stroke="#0f172a" stroke-width="7" stroke-linejoin="round"/>')
            shapes.append(f'<polygon points="298,142 322,94 274,132" fill="{c1}" stroke="#0f172a" stroke-width="7" stroke-linejoin="round"/>')
        shapes.append(f'<circle cx="228" cy="194" r="13" fill="{eye}"/><circle cx="284" cy="194" r="13" fill="{eye}"/>')
        shapes.append('<circle cx="225" cy="189" r="4" fill="#fff"/><circle cx="281" cy="189" r="4" fill="#fff"/>')
        shapes.append('<path d="M238,224 Q256,238 274,224" fill="none" stroke="#0f172a" stroke-width="6" stroke-linecap="round"/>')

    elif arch == "shell_biped":
        if ex == "hydro_cannons":
            shapes.append(f'<rect x="148" y="138" width="34" height="74" rx="12" transform="rotate(-24 165 175)" fill="{c3}" stroke="#0f172a" stroke-width="8"/>')
            shapes.append(f'<rect x="330" y="138" width="34" height="74" rx="12" transform="rotate(24 347 175)" fill="{c3}" stroke="#0f172a" stroke-width="8"/>')
        elif ex == "feather_ears":
            shapes.append(f'<path d="M196,170 Q138,140 144,198 Q170,206 196,192 Z" fill="{c3}" stroke="#0f172a" stroke-width="7"/>')
            shapes.append(f'<path d="M316,170 Q374,140 368,198 Q342,206 316,192 Z" fill="{c3}" stroke="#0f172a" stroke-width="7"/>')
        shapes.append(f'<ellipse cx="256" cy="312" rx="108" ry="96" fill="{c2}" stroke="#0f172a" stroke-width="9"/>')
        shapes.append(f'<ellipse cx="256" cy="318" rx="76" ry="72" fill="{c3}" stroke="#0f172a" stroke-width="7"/>')
        shapes.append(f'<line x1="256" y1="248" x2="256" y2="388" stroke="#0f172a" stroke-width="5" opacity="0.35"/>')
        shapes.append(f'<line x1="184" y1="318" x2="328" y2="318" stroke="#0f172a" stroke-width="5" opacity="0.35"/>')
        shapes.append(f'<circle cx="256" cy="196" r="66" fill="url(#{uid}_body)" stroke="#0f172a" stroke-width="9"/>')
        shapes.append(f'<circle cx="230" cy="194" r="13" fill="{eye}"/><circle cx="282" cy="194" r="13" fill="{eye}"/>')
        shapes.append('<circle cx="226" cy="189" r="4" fill="#fff"/><circle cx="278" cy="189" r="4" fill="#fff"/>')
        shapes.append('<path d="M236,222 Q256,236 276,222" fill="none" stroke="#0f172a" stroke-width="6" stroke-linecap="round"/>')

    elif arch == "larva":
        for cx, cy, r in [(340, 344, 38), (296, 336, 44), (244, 318, 48), (194, 272, 54)]:
            shapes.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#{uid}_body)" stroke="#0f172a" stroke-width="8"/>')
            shapes.append(f'<circle cx="{cx}" cy="{cy+10}" r="{int(r*0.42)}" fill="{c2}" opacity="0.85"/>')
        if ex == "y_antenna":
            shapes.append(f'<path d="M194,218 L194,180 M194,182 L166,148 M194,182 L222,148" fill="none" stroke="{c3}" stroke-width="11" stroke-linecap="round"/>')
        else:
            shapes.append(f'<polygon points="194,174 178,220 210,220" fill="#fef3c7" stroke="#0f172a" stroke-width="7"/>')
            shapes.append(f'<circle cx="194" cy="276" r="18" fill="{c3}" stroke="#0f172a" stroke-width="6"/>')
        shapes.append(f'<circle cx="174" cy="254" r="11" fill="{eye}"/><circle cx="214" cy="254" r="11" fill="{eye}"/>')
        shapes.append('<circle cx="171" cy="250" r="3.5" fill="#fff"/><circle cx="211" cy="250" r="3.5" fill="#fff"/>')

    elif arch == "cocoon":
        shapes.append(f'<path d="M256,104 C332,146 352,256 320,392 C276,412 236,412 192,392 C160,256 180,146 256,104 Z" fill="url(#{uid}_body)" stroke="#0f172a" stroke-width="9"/>')
        shapes.append(f'<path d="M206,204 L256,232 L306,204" fill="none" stroke="{c2}" stroke-width="8" stroke-linecap="round"/>')
        shapes.append(f'<path d="M198,284 L256,312 L314,284" fill="none" stroke="{c2}" stroke-width="8" stroke-linecap="round"/>')
        shapes.append(f'<polygon points="212,248 242,260 212,268" fill="#fff" stroke="#0f172a" stroke-width="5"/>')
        shapes.append(f'<polygon points="300,248 270,260 300,268" fill="#fff" stroke="#0f172a" stroke-width="5"/>')

    elif arch in ("butterfly", "wasp"):
        # Symmetrical stylized wings
        shapes.append(f'<ellipse cx="152" cy="216" rx="92" ry="72" transform="rotate(-18 152 216)" fill="{c2}" stroke="#0f172a" stroke-width="8"/>')
        shapes.append(f'<ellipse cx="360" cy="216" rx="92" ry="72" transform="rotate(18 360 216)" fill="{c2}" stroke="#0f172a" stroke-width="8"/>')
        shapes.append(f'<ellipse cx="176" cy="316" rx="68" ry="52" transform="rotate(14 176 316)" fill="{c2}" stroke="#0f172a" stroke-width="8"/>')
        shapes.append(f'<ellipse cx="336" cy="316" rx="68" ry="52" transform="rotate(-14 336 316)" fill="{c2}" stroke="#0f172a" stroke-width="8"/>')
        shapes.append(f'<circle cx="146" cy="210" r="24" fill="{c3}" opacity="0.7"/>')
        shapes.append(f'<circle cx="366" cy="210" r="24" fill="{c3}" opacity="0.7"/>')
        shapes.append(f'<ellipse cx="256" cy="272" rx="48" ry="86" fill="url(#{uid}_body)" stroke="#0f172a" stroke-width="9"/>')
        if arch == "wasp":
            shapes.append('<line x1="214" y1="264" x2="298" y2="264" stroke="#0f172a" stroke-width="12"/>')
            shapes.append('<line x1="220" y1="302" x2="292" y2="302" stroke="#0f172a" stroke-width="12"/>')
        shapes.append(f'<circle cx="236" cy="214" r="16" fill="{eye}" stroke="#0f172a" stroke-width="5"/>')
        shapes.append(f'<circle cx="276" cy="214" r="16" fill="{eye}" stroke="#0f172a" stroke-width="5"/>')

    elif arch == "avian":
        shapes.append(f'<path d="M180,264 Q92,190 112,298 Q138,324 186,312 Z" fill="{c1}" stroke="#0f172a" stroke-width="8"/>')
        shapes.append(f'<path d="M332,264 Q420,190 400,298 Q374,324 326,312 Z" fill="{c1}" stroke="#0f172a" stroke-width="8"/>')
        shapes.append(f'<ellipse cx="256" cy="306" rx="76" ry="84" fill="url(#{uid}_body)" stroke="#0f172a" stroke-width="9"/>')
        shapes.append(f'<ellipse cx="256" cy="316" rx="48" ry="56" fill="{c2}"/>')
        shapes.append(f'<circle cx="256" cy="196" r="62" fill="url(#{uid}_body)" stroke="#0f172a" stroke-width="9"/>')
        shapes.append(f'<path d="M236,138 Q256,88 308,118 Q284,154 268,144 Z" fill="{c3}" stroke="#0f172a" stroke-width="7"/>')
        shapes.append('<polygon points="256,204 238,224 274,224" fill="#f59e0b" stroke="#0f172a" stroke-width="6" stroke-linejoin="round"/>')
        shapes.append(f'<circle cx="230" cy="188" r="11" fill="{eye}"/><circle cx="282" cy="188" r="11" fill="{eye}"/>')
        shapes.append('<circle cx="227" cy="184" r="3.5" fill="#fff"/><circle cx="279" cy="184" r="3.5" fill="#fff"/>')

    elif arch == "serpent":
        shapes.append(f'<path d="M168,368 C132,368 132,300 206,300 L316,300 C376,300 376,374 282,374 L196,374" fill="none" stroke="{c1}" stroke-width="46" stroke-linecap="round"/>')
        shapes.append(f'<path d="M168,368 C132,368 132,300 206,300 L316,300 C376,300 376,374 282,374 L196,374" fill="none" stroke="#0f172a" stroke-width="54" stroke-linecap="round" opacity="0.22"/>')
        if ex == "cobra_hood":
            shapes.append(f'<ellipse cx="256" cy="218" rx="98" ry="82" fill="url(#{uid}_body)" stroke="#0f172a" stroke-width="9"/>')
            shapes.append(f'<ellipse cx="226" cy="222" rx="18" ry="24" fill="{c2}" stroke="{c3}" stroke-width="5"/>')
            shapes.append(f'<ellipse cx="286" cy="222" rx="18" ry="24" fill="{c2}" stroke="{c3}" stroke-width="5"/>')
        shapes.append(f'<ellipse cx="256" cy="188" rx="64" ry="52" fill="url(#{uid}_body)" stroke="#0f172a" stroke-width="9"/>')
        shapes.append(f'<circle cx="230" cy="182" r="11" fill="{eye}"/><circle cx="282" cy="182" r="11" fill="{eye}"/>')
        shapes.append('<path d="M256,228 L256,254 L246,266 M256,254 L266,266" fill="none" stroke="#ef4444" stroke-width="5" stroke-linecap="round"/>')

    elif arch == "elec_mouse":
        # Stylized lightning tail
        shapes.append(f'<polygon points="318,324 388,274 364,252 426,184 344,218 364,242 308,296" fill="{c1}" stroke="#0f172a" stroke-width="8" stroke-linejoin="round"/>')
        # Long pointed ears
        shapes.append(f'<polygon points="204,162 154,76 238,142" fill="{c1}" stroke="#0f172a" stroke-width="8" stroke-linejoin="round"/>')
        shapes.append(f'<polygon points="308,162 358,76 274,142" fill="{c1}" stroke="#0f172a" stroke-width="8" stroke-linejoin="round"/>')
        shapes.append(f'<polygon points="154,76 178,104 196,94" fill="{c3}"/>')
        shapes.append(f'<polygon points="358,76 334,104 316,94" fill="{c3}"/>')
        shapes.append(f'<ellipse cx="256" cy="316" rx="76" ry="86" fill="url(#{uid}_body)" stroke="#0f172a" stroke-width="9"/>')
        shapes.append(f'<circle cx="256" cy="198" r="68" fill="url(#{uid}_body)" stroke="#0f172a" stroke-width="9"/>')
        shapes.append(f'<circle cx="206" cy="222" r="16" fill="{c2}"/>')
        shapes.append(f'<circle cx="306" cy="222" r="16" fill="{c2}"/>')
        shapes.append(f'<circle cx="228" cy="194" r="12" fill="{eye}"/><circle cx="284" cy="194" r="12" fill="{eye}"/>')
        shapes.append('<circle cx="224" cy="189" r="4" fill="#fff"/><circle cx="280" cy="189" r="4" fill="#fff"/>')
        shapes.append('<path d="M242,218 Q256,230 270,218" fill="none" stroke="#0f172a" stroke-width="6" stroke-linecap="round"/>')

    elif arch == "fox":
        # Fan of stylized tails
        tail_angles = [-42, -22, 0, 22, 42] if ex == "nine_tails" else [-28, 0, 28]
        for ang in tail_angles:
            shapes.append(f'<ellipse cx="256" cy="176" rx="30" ry="88" transform="rotate({ang} 256 300)" fill="{c2}" stroke="#0f172a" stroke-width="7"/>')
        shapes.append(f'<ellipse cx="256" cy="318" rx="78" ry="74" fill="url(#{uid}_body)" stroke="#0f172a" stroke-width="9"/>')
        shapes.append(f'<polygon points="198,176 168,104 240,152" fill="{c1}" stroke="#0f172a" stroke-width="8" stroke-linejoin="round"/>')
        shapes.append(f'<polygon points="314,176 344,104 272,152" fill="{c1}" stroke="#0f172a" stroke-width="8" stroke-linejoin="round"/>')
        shapes.append(f'<circle cx="256" cy="212" r="64" fill="url(#{uid}_body)" stroke="#0f172a" stroke-width="9"/>')
        shapes.append(f'<circle cx="230" cy="210" r="11" fill="{eye}"/><circle cx="282" cy="210" r="11" fill="{eye}"/>')
        shapes.append('<circle cx="227" cy="206" r="3.5" fill="#fff"/><circle cx="279" cy="206" r="3.5" fill="#fff"/>')

    elif arch == "bat":
        shapes.append(f'<path d="M236,246 L78,136 C96,210 120,260 156,286 L186,258 L216,288 Z" fill="{c1}" stroke="#0f172a" stroke-width="8" stroke-linejoin="round"/>')
        shapes.append(f'<path d="M276,246 L434,136 C416,210 392,260 356,286 L326,258 L296,288 Z" fill="{c1}" stroke="#0f172a" stroke-width="8" stroke-linejoin="round"/>')
        shapes.append(f'<ellipse cx="256" cy="264" rx="64" ry="74" fill="url(#{uid}_body)" stroke="#0f172a" stroke-width="9"/>')
        shapes.append(f'<polygon points="212,202 186,124 242,188" fill="{c1}" stroke="#0f172a" stroke-width="8" stroke-linejoin="round"/>')
        shapes.append(f'<polygon points="300,202 326,124 270,188" fill="{c1}" stroke="#0f172a" stroke-width="8" stroke-linejoin="round"/>')
        shapes.append(f'<ellipse cx="256" cy="280" rx="38" ry="28" fill="{c2}" stroke="#0f172a" stroke-width="6"/>')
        shapes.append('<polygon points="234,264 242,286 250,264" fill="#fff"/><polygon points="262,264 270,286 278,264" fill="#fff"/>')

    elif arch == "plant_orb":
        if ex == "giant_petal":
            for ang in (0, 72, 144, 216, 288):
                shapes.append(f'<ellipse cx="256" cy="144" rx="48" ry="56" transform="rotate({ang} 256 184)" fill="{c2}" stroke="#0f172a" stroke-width="7"/>')
            shapes.append(f'<circle cx="256" cy="184" r="30" fill="{c3}" stroke="#0f172a" stroke-width="6"/>')
        else:
            shapes.append(f'<ellipse cx="212" cy="154" rx="28" ry="64" transform="rotate(-24 212 154)" fill="{c2}" stroke="#0f172a" stroke-width="8"/>')
            shapes.append(f'<ellipse cx="256" cy="138" rx="28" ry="72" fill="{c2}" stroke="#0f172a" stroke-width="8"/>')
            shapes.append(f'<ellipse cx="300" cy="154" rx="28" ry="64" transform="rotate(24 300 154)" fill="{c2}" stroke="#0f172a" stroke-width="8"/>')
        shapes.append(f'<circle cx="256" cy="296" r="88" fill="url(#{uid}_body)" stroke="#0f172a" stroke-width="9"/>')
        shapes.append(f'<circle cx="224" cy="288" r="13" fill="{eye}"/><circle cx="288" cy="288" r="13" fill="{eye}"/>')
        shapes.append('<path d="M240,322 Q256,336 272,322" fill="none" stroke="#0f172a" stroke-width="6" stroke-linecap="round"/>')

    elif arch == "mushroom_bug":
        if ex == "mega_cap":
            shapes.append(f'<path d="M134,258 C134,116 378,116 378,258 Z" fill="{c2}" stroke="#0f172a" stroke-width="9"/>')
            shapes.append(f'<circle cx="204" cy="188" r="18" fill="{c3}"/><circle cx="276" cy="166" r="22" fill="{c3}"/><circle cx="328" cy="210" r="16" fill="{c3}"/>')
        else:
            shapes.append(f'<path d="M162,226 C162,162 246,162 246,226 Z" fill="{c2}" stroke="#0f172a" stroke-width="8"/>')
            shapes.append(f'<path d="M266,226 C266,162 350,162 350,226 Z" fill="{c2}" stroke="#0f172a" stroke-width="8"/>')
            shapes.append(f'<circle cx="204" cy="196" r="10" fill="{c3}"/><circle cx="308" cy="196" r="10" fill="{c3}"/>')
        shapes.append(f'<ellipse cx="256" cy="316" rx="108" ry="74" fill="url(#{uid}_body)" stroke="#0f172a" stroke-width="9"/>')
        shapes.append(f'<circle cx="220" cy="308" r="15" fill="{eye}" stroke="#0f172a" stroke-width="5"/>')
        shapes.append(f'<circle cx="292" cy="308" r="15" fill="{eye}" stroke="#0f172a" stroke-width="5"/>')

    elif arch == "mole":
        shapes.append(f'<ellipse cx="256" cy="374" rx="134" ry="44" fill="{c3}" stroke="#0f172a" stroke-width="8"/>')
        shapes.append(f'<path d="M180,368 L180,220 C180,152 332,152 332,220 L332,368 Z" fill="url(#{uid}_body)" stroke="#0f172a" stroke-width="9"/>')
        shapes.append(f'<ellipse cx="256" cy="272" rx="34" ry="20" fill="{c2}" stroke="#0f172a" stroke-width="7"/>')
        shapes.append(f'<ellipse cx="222" cy="222" rx="10" ry="18" fill="{eye}"/><ellipse cx="290" cy="222" rx="10" ry="18" fill="{eye}"/>')
        shapes.append('<circle cx="220" cy="214" r="4" fill="#fff"/><circle cx="288" cy="214" r="4" fill="#fff"/>')

    else:
        # Clean stylized creature template for rodent, pangolin, spiked_quad, armored_biped, star_puff, round_singer, fluff_moth
        if arch in ("spiked_quad", "armored_biped", "pangolin"):
            shapes.append(f'<polygon points="256,102 226,176 286,176" fill="{c2}" stroke="#0f172a" stroke-width="8" stroke-linejoin="round"/>')
            shapes.append(f'<polygon points="184,192 146,120 220,164" fill="{c1}" stroke="#0f172a" stroke-width="8" stroke-linejoin="round"/>')
            shapes.append(f'<polygon points="328,192 366,120 292,164" fill="{c1}" stroke="#0f172a" stroke-width="8" stroke-linejoin="round"/>')
        elif arch in ("star_puff", "round_singer"):
            shapes.append(f'<polygon points="196,176 156,96 236,154" fill="{c1}" stroke="#0f172a" stroke-width="8" stroke-linejoin="round"/>')
            shapes.append(f'<polygon points="316,176 356,96 276,154" fill="{c1}" stroke="#0f172a" stroke-width="8" stroke-linejoin="round"/>')
        elif arch == "rodent":
            shapes.append(f'<circle cx="176" cy="176" r="42" fill="{c1}" stroke="#0f172a" stroke-width="8"/>')
            shapes.append(f'<circle cx="336" cy="176" r="42" fill="{c1}" stroke="#0f172a" stroke-width="8"/>')
            shapes.append(f'<circle cx="176" cy="176" r="22" fill="{c2}"/><circle cx="336" cy="176" r="22" fill="{c2}"/>')
        else:
            # fluff_moth antennae
            shapes.append(f'<line x1="224" y1="162" x2="196" y2="108" stroke="{c3}" stroke-width="10" stroke-linecap="round"/>')
            shapes.append(f'<line x1="288" y1="162" x2="316" y2="108" stroke="{c3}" stroke-width="10" stroke-linecap="round"/>')

        shapes.append(f'<circle cx="256" cy="276" r="108" fill="url(#{uid}_body)" stroke="#0f172a" stroke-width="9"/>')
        shapes.append(f'<ellipse cx="256" cy="316" rx="64" ry="44" fill="{c2}" opacity="0.72"/>')
        shapes.append(f'<circle cx="218" cy="256" r="16" fill="{eye}" stroke="#0f172a" stroke-width="5"/>')
        shapes.append(f'<circle cx="294" cy="256" r="16" fill="{eye}" stroke="#0f172a" stroke-width="5"/>')
        shapes.append('<circle cx="213" cy="250" r="5" fill="#fff"/><circle cx="289" cy="250" r="5" fill="#fff"/>')
        shapes.append('<path d="M236,304 Q256,322 276,304" fill="none" stroke="#0f172a" stroke-width="7" stroke-linecap="round"/>')

    sparkle = (
        '<g fill="#fde047" opacity="0.92">'
        '<polygon points="424,78 432,98 452,106 432,114 424,134 416,114 396,106 416,98"/>'
        '<polygon points="94,112 99,124 111,129 99,134 94,146 89,134 77,129 89,124"/>'
        '</g>'
        if shiny
        else ""
    )

    body_svg = "\n    ".join(shapes)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512" '
        f'role="img" aria-label="{name} {"Shiny" if shiny else "Normal"} (TradeSync PG Original v4)">\n'
        f'  <defs>\n'
        f'    <radialGradient id="{uid}_bg" cx="50%" cy="42%" r="55%">\n'
        f'      <stop offset="0%" stop-color="{bg}" stop-opacity="0.95"/>\n'
        f'      <stop offset="100%" stop-color="{bg}" stop-opacity="0.0"/>\n'
        f'    </radialGradient>\n'
        f'    <linearGradient id="{uid}_body" x1="20%" y1="0%" x2="80%" y2="100%">\n'
        f'      <stop offset="0%" stop-color="{c1}"/>\n'
        f'      <stop offset="100%" stop-color="{c2}" stop-opacity="0.92"/>\n'
        f'    </linearGradient>\n'
        f'  </defs>\n'
        f'  <circle cx="256" cy="264" r="220" fill="url(#{uid}_bg)"/>\n'
        f'  <ellipse cx="256" cy="424" rx="124" ry="22" fill="#000000" opacity="0.28"/>\n'
        f'  <g transform="translate(256 264) scale({sc:.2f}) translate(-256 -264)">\n'
        f'    {body_svg}\n'
        f'  </g>\n'
        f'  {sparkle}\n'
        f'</svg>\n'
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--start", type=int, default=1)
    parser.add_argument("--end", type=int, default=50)
    args = parser.parse_args()

    SVG_DIR.mkdir(parents=True, exist_ok=True)
    generated_entries = []

    for dex_id in range(args.start, args.end + 1):
        spec = SPECIES_BATCH_1.get(dex_id)
        if not spec:
            continue
        dex_str = f"{dex_id:04d}"
        for is_shiny in (False, True):
            variant = "shiny" if is_shiny else "normal"
            svg_text = build_archetype_svg(dex_id, spec, is_shiny)
            # Validate well-formed XML before writing
            ET.fromstring(svg_text)
            out_file = SVG_DIR / f"{dex_str}-{variant}.svg"
            out_file.write_text(svg_text, encoding="utf-8")

        generated_entries.append({
            "dexId": dex_id,
            "name": spec["n"],
            "archetype": spec["a"],
            "normal": f"svg/{dex_str}-normal.svg",
            "shiny": f"svg/{dex_str}-shiny.svg",
        })

    manifest = {
        "schemaVersion": 1,
        "targetRelease": "4.0.0",
        "appliedToApp": False,
        "updatedAt": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "completedSpeciesCount": len(generated_entries),
        "totalTargetSpecies": 1025,
        "totalSvgFiles": len(generated_entries) * 2,
        "nextStartDexId": (args.end + 1),
        "entries": generated_entries,
    }
    MANIFEST_PATH.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"[v4-sprites] Generated {len(generated_entries)} species ({len(generated_entries)*2} validated SVGs) in {SVG_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
