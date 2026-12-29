#!/usr/bin/env python3
"""
TradeSync PG — Original Copyright-Free SVG Creature Generator (v4.0 Preparation).

Generates clean, high-definition (512x512 viewBox, razor-sharp at 720p/1080p)
100% original stylized-geometric vector SVG sprites for:
  1. Base species (`assets/v4-sprites/svg/{dex:04d}-{normal|shiny}.svg`)
  2. Regional & alternate forms (`assets/v4-sprites/forms/{formId}-{normal|shiny}.svg`)
  3. Costumes & Clones (`assets/v4-sprites/costumes/{costumeId}-{normal|shiny}.svg`)

Art direction (v2):
- Every species has its own bespoke stylized-geometric silhouette & signature anatomy
  (balanced stylized originality like Zubat & Charmander — clearly recognizable,
  never generic copy-paste circles and never a literal 1:1 trace).
- Every species visibly renders at least 3-4 authentic species colors (primary, secondary,
  accent, eye/detail) in Normal mode AND authentic Shiny palette swaps in Shiny mode.
- Stored outside `src/` and `public/` (`appliedToApp: false`) so they are NOT bundled
  or applied to the app until v4.0 is explicitly ordered.

Usage:
  python3 scripts/generate_v4_sprites.py --start 1 --end 50
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
import importlib
from pathlib import Path
from typing import Callable, Dict, List, Optional, Tuple

REPO_ROOT = Path(__file__).resolve().parent.parent
OUT_ROOT = REPO_ROOT / "assets" / "v4-sprites"
SVG_DIR = OUT_ROOT / "svg"
FORMS_DIR = OUT_ROOT / "forms"
COSTUMES_DIR = OUT_ROOT / "costumes"
MEGAS_DIR = OUT_ROOT / "megas"
GIGAMAX_DIR = OUT_ROOT / "gigamax"
SPECIAL_DIR = OUT_ROOT / "special"
TRAINERS_DIR = OUT_ROOT / "trainers"
MANIFEST_PATH = OUT_ROOT / "manifest.json"

FORMS_TS = REPO_ROOT / "src" / "data" / "pokemonForms.ts"
COSTUMES_TS = REPO_ROOT / "src" / "data" / "costumes.ts"
VIVILLON_TS = REPO_ROOT / "src" / "data" / "vivillon.ts"

# Palette tuple: (bg_aura, primary_body, secondary_color, accent_color, eye_or_detail_color)
# Every species uses >= 3 distinct authentic colors (+ matching shiny swap).
SPECIES_BATCH_1: Dict[int, dict] = {
    1:  {"n": "Bulbasaur",  "np": ("#1b382d","#5ec2a6","#2c7a62","#4ca848","#dc2626"), "sp": ("#263b1e","#8cd977","#4d943c","#a3cf38","#ef4444"), "sc": 0.90},
    2:  {"n": "Ivysaur",    "np": ("#193638","#46b0ad","#256c73","#ec4899","#22c55e"), "sp": ("#2b381e","#7dd468","#478c41","#facc15","#4ade80"), "sc": 0.95},
    3:  {"n": "Venusaur",   "np": ("#163438","#399d99","#236266","#e11d48","#facc15"), "sp": ("#29381d","#6bc45e","#3f7d38","#facc15","#fef08a"), "sc": 1.00},
    4:  {"n": "Charmander", "np": ("#3b2216","#f97316","#fde68a","#ef4444","#0284c7"), "sp": ("#3a3016","#facc15","#fef9c3","#f97316","#0284c7"), "sc": 0.90},
    5:  {"n": "Charmeleon", "np": ("#3d1919","#dc2626","#fde68a","#f97316","#0ea5e9"), "sp": ("#3a2e14","#eab308","#fef3c7","#fb923c","#0284c7"), "sc": 0.95},
    6:  {"n": "Charizard",  "np": ("#3d2014","#ea580c","#fde68a","#0d9488","#0ea5e9"), "sp": ("#1c1f29","#2f3442","#fde68a","#dc2626","#ef4444"), "sc": 1.00},
    7:  {"n": "Squirtle",   "np": ("#152f3f","#60a5fa","#b45309","#fef3c7","#7c2d12"), "sp": ("#183638","#67e8f9","#16a34a","#fef3c7","#7c2d12"), "sc": 0.90},
    8:  {"n": "Wartortle",  "np": ("#1b2847","#6366f1","#92400e","#e0e7ff","#7c2d12"), "sp": ("#2b1e44","#9333ea","#15803d","#dcfce7","#7c2d12"), "sc": 0.95},
    9:  {"n": "Blastoise",  "np": ("#162845","#2563eb","#92400e","#cbd5e1","#fef3c7"), "sp": ("#2b1c45","#7e22ce","#15803d","#e2e8f0","#fef3c7"), "sc": 1.00},
    10: {"n": "Caterpie",   "np": ("#1d3820","#4ade80","#fef08a","#ef4444","#1e293b"), "sp": ("#3b3216","#facc15","#fef9c3","#f97316","#1e293b"), "sc": 0.90},
    11: {"n": "Metapod",    "np": ("#1c3a23","#22c55e","#15803d","#86efac","#fef08a"), "sp": ("#3b2216","#ea580c","#9a3412","#fdba74","#fef08a"), "sc": 0.94},
    12: {"n": "Butterfree", "np": ("#272047","#5b5ce6","#f8fafc","#ef4444","#93c5fd"), "sp": ("#362040","#9333ea","#fce7f3","#22c55e","#f472b6"), "sc": 0.98},
    13: {"n": "Weedle",     "np": ("#382819","#d98a3c","#fde68a","#f472b6","#f8fafc"), "sp": ("#3b3519","#eab308","#fef9c3","#fb7185","#f8fafc"), "sc": 0.90},
    14: {"n": "Kakuna",     "np": ("#3a2f16","#eab308","#a16207","#334155","#ef4444"), "sp": ("#1e3a24","#4ade80","#166534","#1e293b","#ef4444"), "sc": 0.94},
    15: {"n": "Beedrill",   "np": ("#382e14","#facc15","#1e293b","#bae6fd","#ef4444"), "sp": ("#1f3a23","#84cc16","#1e293b","#dcfce7","#0284c7"), "sc": 0.98},
    16: {"n": "Pidgey",     "np": ("#36291c","#c48a54","#fef3c7","#92400e","#f59e0b"), "sp": ("#383118","#d9b64c","#fefce8","#a16207","#f59e0b"), "sc": 0.90},
    17: {"n": "Pidgeotto",  "np": ("#36261c","#b87943","#fef3c7","#ef4444","#f59e0b"), "sp": ("#3a3118","#d9b648","#fef9c3","#f59e0b","#fbbf24"), "sc": 0.95},
    18: {"n": "Pidgeot",    "np": ("#382419","#b4733c","#fef3c7","#e11d48","#facc15"), "sp": ("#3b3316","#eab308","#fef9c3","#f59e0b","#fde047"), "sc": 1.00},
    19: {"n": "Rattata",    "np": ("#2e1f3d","#9333ea","#fef3c7","#c084fc","#dc2626"), "sp": ("#2b331c","#84a942","#fef9c3","#bef264","#dc2626"), "sc": 0.90},
    20: {"n": "Raticate",   "np": ("#38291a","#b87d4b","#fef3c7","#78350f","#1e293b"), "sp": ("#3d211c","#c2410c","#fed7aa","#9a3412","#1e293b"), "sc": 0.96},
    21: {"n": "Spearow",    "np": ("#38221c","#a16236","#f43f5e","#fef3c7","#f59e0b"), "sp": ("#353016","#bfa636","#eab308","#fef9c3","#f59e0b"), "sc": 0.90},
    22: {"n": "Fearow",     "np": ("#382419","#9a5b32","#ef4444","#fde68a","#f59e0b"), "sp": ("#333318","#9ea63a","#d97706","#fef08a","#f59e0b"), "sc": 1.00},
    23: {"n": "Ekans",      "np": ("#2e1c3b","#9333ea","#facc15","#c084fc","#fde047"), "sp": ("#25361b","#65a30d","#fde047","#a3e635","#f59e0b"), "sc": 0.92},
    24: {"n": "Arbok",      "np": ("#2b1a3d","#7e22ce","#ef4444","#facc15","#fef08a"), "sp": ("#383016","#ca8a04","#dc2626","#fde047","#38bdf8"), "sc": 0.98},
    25: {"n": "Pikachu",    "np": ("#3a3214","#facc15","#ef4444","#78350f","#1e293b"), "sp": ("#3d2914","#f59e0b","#ef4444","#78350f","#1e293b"), "sc": 0.92},
    26: {"n": "Raichu",     "np": ("#3d2714","#f97316","#fef3c7","#facc15","#78350f"), "sp": ("#402014","#ea580c","#fde68a","#fde047","#7c2d12"), "sc": 0.97},
    27: {"n": "Sandshrew",  "np": ("#3a3118","#e6c453","#fef3c7","#b45309","#1e293b"), "sp": ("#1f3822","#65c466","#ecfccb","#3f6212","#1e293b"), "sc": 0.90},
    28: {"n": "Sandslash",  "np": ("#3a2d16","#e6c453","#9a4a1c","#fef3c7","#1e293b"), "sp": ("#3a1d1c","#d4b457","#b91c1c","#fef3c7","#1e293b"), "sc": 0.97},
    29: {"n": "Nidoran♀",   "np": ("#1d2e42","#7dd3fc","#2563eb","#e0f2fe","#dc2626"), "sp": ("#351e3d","#c084fc","#7e22ce","#f3e8ff","#16a34a"), "sc": 0.90},
    30: {"n": "Nidorina",   "np": ("#1a3040","#38bdf8","#0369a1","#e0f2fe","#dc2626"), "sp": ("#381e3b","#a855f7","#6b21a8","#f3e8ff","#16a34a"), "sc": 0.95},
    31: {"n": "Nidoqueen",  "np": ("#172c42","#2563eb","#fef3c7","#1d4ed8","#dc2626"), "sp": ("#1c3825","#4ade80","#f472b6","#15803d","#dc2626"), "sc": 1.00},
    32: {"n": "Nidoran♂",   "np": ("#331d3d","#a855f7","#14b8a6","#f8fafc","#dc2626"), "sp": ("#1a3240","#38bdf8","#0d9488","#f8fafc","#dc2626"), "sc": 0.90},
    33: {"n": "Nidorino",   "np": ("#301b3d","#9333ea","#0d9488","#f8fafc","#dc2626"), "sp": ("#183042","#0ea5e9","#0f766e","#f8fafc","#dc2626"), "sc": 0.95},
    34: {"n": "Nidoking",   "np": ("#2e183d","#7e22ce","#e2e8f0","#14b8a6","#dc2626"), "sp": ("#172c47","#2563eb","#e2e8f0","#0d9488","#dc2626"), "sc": 1.00},
    35: {"n": "Clefairy",   "np": ("#3d2433","#f9a8d4","#78350f","#f43f5e","#1e293b"), "sp": ("#273828","#fbcfe8","#22c55e","#f472b6","#1e293b"), "sc": 0.90},
    36: {"n": "Clefable",   "np": ("#3b2232","#f472b6","#78350f","#fce7f3","#1e293b"), "sp": ("#253827","#f9a8d4","#4ade80","#dcfce7","#1e293b"), "sc": 0.97},
    37: {"n": "Vulpix",     "np": ("#3b2218","#c25824","#f97316","#fde68a","#451a03"), "sp": ("#383118","#ca8a04","#facc15","#fef9c3","#78350f"), "sc": 0.91},
    38: {"n": "Ninetales",  "np": ("#38311c","#fef3c7","#f59e0b","#ef4444","#dc2626"), "sp": ("#242938","#e2e8f0","#94a3b8","#60a5fa","#ef4444"), "sc": 0.98},
    39: {"n": "Jigglypuff", "np": ("#3d2434","#f9a8d4","#fdf2f8","#0284c7","#38bdf8"), "sp": ("#2b223d","#f5c2e7","#e9d5ff","#16a34a","#4ade80"), "sc": 0.92},
    40: {"n": "Wigglytuff", "np": ("#3b2234","#f472b6","#ffffff","#0284c7","#38bdf8"), "sp": ("#2f203d","#e879f9","#fae8ff","#16a34a","#4ade80"), "sc": 0.97},
    41: {"n": "Zubat",      "np": ("#1b2542","#3b82f6","#a855f7","#93c5fd","#f8fafc"), "sp": ("#1f3822","#4ade80","#84cc16","#bbf7d0","#f8fafc"), "sc": 0.92},
    42: {"n": "Golbat",     "np": ("#192342","#2563eb","#7e22ce","#f43f5e","#fef08a"), "sp": ("#1e3820","#22c55e","#ec4899","#be185d","#fef08a"), "sc": 0.98},
    43: {"n": "Oddish",     "np": ("#1b2b3d","#2563eb","#22c55e","#15803d","#ef4444"), "sp": ("#1f3822","#4ade80","#16a34a","#bbf7d0","#ef4444"), "sc": 0.90},
    44: {"n": "Gloom",      "np": ("#1e293d","#3b5998","#b91c1c","#f97316","#facc15"), "sp": ("#273820","#65a30d","#eab308","#fde047","#f97316"), "sc": 0.94},
    45: {"n": "Vileplume",  "np": ("#242440","#3730a3","#dc2626","#fef3c7","#facc15"), "sp": ("#253820","#65a30d","#ea580c","#fde047","#facc15"), "sc": 0.98},
    46: {"n": "Paras",      "np": ("#3b2516","#f97316","#dc2626","#fde047","#fef3c7"), "sp": ("#3b1c18","#dc2626","#f59e0b","#fef08a","#fef3c7"), "sc": 0.90},
    47: {"n": "Parasect",   "np": ("#3d2116","#ea580c","#dc2626","#fde047","#f8fafc"), "sp": ("#3b1c18","#c2410c","#eab308","#fef9c3","#f8fafc"), "sc": 0.98},
    48: {"n": "Venonat",    "np": ("#2a1d3d","#6b21a8","#dc2626","#e9d5ff","#f8fafc"), "sp": ("#241e42","#581c87","#38bdf8","#bae6fd","#f8fafc"), "sc": 0.92},
    49: {"n": "Venomoth",   "np": ("#2e2040","#a855f7","#d8b4fe","#581c87","#facc15"), "sp": ("#1b2a47","#38bdf8","#bae6fd","#0369a1","#fde047"), "sc": 0.98},
    50: {"n": "Diglett",    "np": ("#332519","#9a5b32","#f472b6","#78350f","#d97706"), "sp": ("#262238","#8c5432","#38bdf8","#573b22","#60a5fa"), "sc": 0.92},
}

# Regional form elemental palette overrides for #001..#050 (Alola forms)
REGIONAL_FORM_OVERRIDES: Dict[str, dict] = {
    "f-19-alola": {"np": ("#1c1d26","#334155","#e2e8f0","#1e293b","#ef4444"), "sp": ("#3b1c24","#991b1b","#fecaca","#7f1d1d","#ef4444"), "extra_svg": '<path d="M208,290 Q164,274 150,298 M304,290 Q348,274 362,298" fill="none" stroke="#0f172a" stroke-width="8" stroke-linecap="round"/>'},
    "f-20-alola": {"np": ("#1a1b24","#1e293b","#e2e8f0","#0f172a","#ef4444"), "sp": ("#3d1d24","#b91c1c","#fee2e2","#7f1d1d","#facc15"), "extra_svg": '<path d="M196,296 Q152,276 138,304 M316,296 Q360,276 374,304" fill="none" stroke="#0f172a" stroke-width="9" stroke-linecap="round"/>'},
    "f-26-alola": {"np": ("#33261a","#b45309","#fef3c7","#facc15","#38bdf8"), "sp": ("#2e1f16","#78350f","#fde68a","#fde047","#67e8f9"), "extra_svg": '<ellipse cx="256" cy="408" rx="116" ry="18" fill="#facc15" stroke="#0f172a" stroke-width="7"/>'},
    "f-27-alola": {"np": ("#162c3d","#bae6fd","#f0f9ff","#0284c7","#1e293b"), "sp": ("#15283b","#7dd3fc","#e0f2fe","#1d4ed8","#1e293b"), "extra_svg": '<polygon points="256,112 224,158 288,158" fill="#e0f2fe" stroke="#0284c7" stroke-width="6"/>'},
    "f-28-alola": {"np": ("#152a3d","#38bdf8","#e0f2fe","#0284c7","#1e293b"), "sp": ("#192347","#60a5fa","#c7d2fe","#4f46e5","#1e293b"), "extra_svg": '<polygon points="208,116 256,74 304,116" fill="#bae6fd" stroke="#0284c7" stroke-width="6"/>'},
    "f-37-alola": {"np": ("#162b3d","#f8fafc","#bae6fd","#38bdf8","#0284c7"), "sp": ("#24223d","#f5f3ff","#c4b5fd","#a78bfa","#7c3aed"), "extra_svg": '<polygon points="132,140 138,152 150,156 138,160 132,172 126,160 114,156 126,152" fill="#bae6fd" opacity="0.9"/>'},
    "f-38-alola": {"np": ("#172940","#e0f2fe","#93c5fd","#38bdf8","#0284c7"), "sp": ("#292042","#ede9fe","#c4b5fd","#a855f7","#7c3aed"), "extra_svg": '<polygon points="256,64 266,86 288,92 266,98 256,120 246,98 224,92 246,86" fill="#bae6fd" opacity="0.9"/>'},
    "f-50-alola": {"np": ("#332519","#9a5b32","#f472b6","#78350f","#d97706"), "sp": ("#262238","#8c5432","#38bdf8","#573b22","#60a5fa"), "extra_svg": '<path d="M234,158 Q216,108 242,98 M256,152 Q258,96 278,96 M278,158 Q308,112 292,100" fill="none" stroke="#facc15" stroke-width="10" stroke-linecap="round"/>'},
}

ACCENT_WHEEL = [
    ("#ef4444", "#fde047"), ("#3b82f6", "#bae6fd"), ("#22c55e", "#fef08a"),
    ("#a855f7", "#f9a8d4"), ("#f97316", "#fef3c7"), ("#ec4899", "#fbcfe8"),
    ("#14b8a6", "#ccfbf1"), ("#eab308", "#1e293b"), ("#6366f1", "#e0e7ff"),
    ("#f43f5e", "#ffe4e6"),
]


def deterministic_colors(seed_str: str) -> Tuple[str, str]:
    h = int(hashlib.sha256(seed_str.encode("utf-8")).hexdigest()[:8], 16)
    return ACCENT_WHEEL[h % len(ACCENT_WHEEL)]


def build_costume_overlay_svg(costume_id: str, costume_label: str, event_label: str) -> str:
    """Builds a crisp, original vector costume/clone accessory overlay tailored to the costume theme."""
    text = f"{costume_id} {costume_label} {event_label}".lower()
    col_a, col_b = deterministic_colors(costume_id)

    if "copy" in text or "clon" in text:
        return (
            '<g opacity="0.9">'
            '<path d="M192,262 L236,274 L208,292 M320,262 L276,274 L304,292" '
            'fill="none" stroke="#0f172a" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>'
            '<path d="M226,332 L256,346 L286,332" fill="none" stroke="#0f172a" stroke-width="8" stroke-linecap="round"/>'
            '<circle cx="256" cy="264" r="206" fill="none" stroke="#a855f7" stroke-width="5" stroke-dasharray="14 10" opacity="0.72"/>'
            '</g>'
        )

    if "balloon" in text or "globo" in text or "flying" in text or "vuelo" in text:
        return (
            '<g>'
            '<line x1="256" y1="216" x2="184" y2="104" stroke="#cbd5e1" stroke-width="4"/>'
            '<line x1="256" y1="216" x2="256" y2="84" stroke="#cbd5e1" stroke-width="4"/>'
            '<line x1="256" y1="216" x2="328" y2="104" stroke="#cbd5e1" stroke-width="4"/>'
            f'<ellipse cx="182" cy="92" rx="28" ry="34" fill="{col_a}" stroke="#0f172a" stroke-width="6"/>'
            f'<ellipse cx="256" cy="72" rx="30" ry="36" fill="{col_b}" stroke="#0f172a" stroke-width="6"/>'
            '<ellipse cx="330" cy="92" rx="28" ry="34" fill="#38bdf8" stroke="#0f172a" stroke-width="6"/>'
            '</g>'
        )

    if "gafas" in text or "summer" in text or "goggles" in text or "aviador" in text or "sol" in text:
        return (
            '<g>'
            f'<rect x="196" y="176" width="52" height="28" rx="9" fill="#0f172a" stroke="{col_a}" stroke-width="5"/>'
            f'<rect x="264" y="176" width="52" height="28" rx="9" fill="#0f172a" stroke="{col_a}" stroke-width="5"/>'
            f'<line x1="248" y1="188" x2="264" y2="188" stroke="{col_a}" stroke-width="6"/>'
            '<line x1="206" y1="184" x2="222" y2="184" stroke="#fff" stroke-width="3" opacity="0.65"/>'
            '<line x1="274" y1="184" x2="290" y2="184" stroke="#fff" stroke-width="3" opacity="0.65"/>'
            '</g>'
        )

    if "corona" in text or "crown" in text or "tiara" in text or "luna" in text or "moon" in text or "sun" in text:
        return (
            '<g>'
            f'<polygon points="196,144 210,88 238,122 256,78 274,122 302,88 316,144" fill="{col_b}" stroke="#0f172a" stroke-width="7" stroke-linejoin="round"/>'
            f'<circle cx="256" cy="122" r="9" fill="{col_a}" stroke="#0f172a" stroke-width="4"/>'
            '</g>'
        )

    if "halloween" in text or "bruj" in text or "witch" in text or "fall" in text or "mimy" in text:
        return (
            '<g>'
            '<ellipse cx="256" cy="138" rx="82" ry="18" fill="#312e81" stroke="#0f172a" stroke-width="7"/>'
            '<polygon points="204,136 256,48 308,136" fill="#4338ca" stroke="#0f172a" stroke-width="7" stroke-linejoin="round"/>'
            '<rect x="216" y="114" width="80" height="16" rx="6" fill="#f97316" stroke="#0f172a" stroke-width="5"/>'
            '</g>'
        )

    if "navidad" in text or "winter" in text or "santa" in text or "holiday" in text or "invierno" in text or "festivo" in text:
        try:
            from v4_batches.svg_primitives import winter_attire_overlay
            # Tune hat/scarf height for low-slung vs tall species
            if any(k in text for k in ("clodsire", "c-980-", "charjabug", "c-737-")):
                return winter_attire_overlay(hat_y=154.0, hat_scale=0.92, scarf_y=None, accent="#dc2626", trim="#16a34a")
            if any(k in text for k in ("tangela", "c-114-", "wooloo", "c-831-")):
                return winter_attire_overlay(hat_y=116.0, hat_scale=0.95, scarf_y=328.0, accent="#dc2626", trim="#16a34a")
            if any(k in text for k in ("wooper", "c-194-")):
                return winter_attire_overlay(hat_y=112.0, hat_scale=0.90, scarf_y=276.0, accent="#dc2626", trim="#16a34a")
            if any(k in text for k in ("tangrowth", "c-465-", "dubwool", "c-832-")):
                return winter_attire_overlay(hat_y=102.0, hat_scale=0.98, scarf_y=316.0, accent="#dc2626", trim="#16a34a")
            return winter_attire_overlay(hat_y=124.0, hat_scale=0.94, scarf_y=None, accent="#dc2626", trim="#16a34a")
        except Exception:
            return (
                '<g>'
                '<path d="M196,136 Q252,58 318,124 L298,140 Z" fill="#dc2626" stroke="#0f172a" stroke-width="7" stroke-linejoin="round"/>'
                '<rect x="190" y="128" width="128" height="22" rx="11" fill="#f8fafc" stroke="#0f172a" stroke-width="6"/>'
                '<circle cx="322" cy="124" r="14" fill="#f8fafc" stroke="#0f172a" stroke-width="6"/>'
                '</g>'
            )

    if "fiesta" in text or "party" in text or "jan" in text or "cake" in text or "tarta" in text or "anniversary" in text:
        return (
            '<g>'
            f'<polygon points="212,138 256,52 300,138" fill="{col_a}" stroke="#0f172a" stroke-width="7" stroke-linejoin="round"/>'
            f'<line x1="226" y1="110" x2="286" y2="110" stroke="{col_b}" stroke-width="8"/>'
            f'<circle cx="256" cy="50" r="13" fill="{col_b}" stroke="#0f172a" stroke-width="5"/>'
            '</g>'
        )

    if "flor" in text or "flower" in text or "spring" in text or "lazo" in text or "bow" in text or "ribbon" in text or "sakura" in text:
        return (
            '<g>'
            f'<polygon points="256,126 204,96 204,154" fill="{col_a}" stroke="#0f172a" stroke-width="6" stroke-linejoin="round"/>'
            f'<polygon points="256,126 308,96 308,154" fill="{col_a}" stroke="#0f172a" stroke-width="6" stroke-linejoin="round"/>'
            f'<circle cx="256" cy="126" r="16" fill="{col_b}" stroke="#0f172a" stroke-width="6"/>'
            '</g>'
        )

    if "camis" in text or "shirt" in text or "kurta" in text or "saree" in text or "kariyushi" in text or "batik" in text or "pop" in text or "rock" in text or "libre" in text or "doctor" in text:
        return (
            '<g>'
            f'<path d="M196,268 L224,252 L256,266 L288,252 L316,268 L304,336 L208,336 Z" fill="{col_a}" stroke="#0f172a" stroke-width="7" stroke-linejoin="round"/>'
            f'<circle cx="256" cy="296" r="16" fill="{col_b}" stroke="#0f172a" stroke-width="5"/>'
            '</g>'
        )

    return (
        '<g>'
        f'<path d="M190,140 C190,82 322,82 322,140 Z" fill="{col_a}" stroke="#0f172a" stroke-width="7"/>'
        f'<path d="M180,140 L338,140 C338,156 180,156 180,140 Z" fill="{col_b}" stroke="#0f172a" stroke-width="6"/>'
        '<circle cx="256" cy="112" r="11" fill="#ffffff" stroke="#0f172a" stroke-width="4"/>'
        '</g>'
    )


def build_species_body_svg(dex: int, uid: str, c1: str, c2: str, c3: str, eye: str) -> List[str]:
    """
    Returns bespoke stylized-geometric SVG shapes uniquely tailored to each species (#001..#050).
    Uses crisp vector color-blocking across c1 (primary), c2 (secondary), c3 (accent), and eye/detail
    so every creature is unmistakably distinct, original, and shows >= 3 authentic species colors.
    """
    S = "#0f172a"
    s: List[str] = []

    if dex == 1:  # Bulbasaur: chunky mint quadruped + angular emerald seed bulb + coral eyes
        s += [
            f'<polygon points="256,88 186,196 326,196" fill="{c3}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="256,88 228,196 284,196" fill="{c2}" opacity="0.45"/>',
            f'<rect x="148" y="218" width="216" height="148" rx="64" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="164,224 140,174 202,202" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="348,224 372,174 310,202" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="186,254 214,236 226,266" fill="{c2}"/>',
            f'<polygon points="316,246 340,264 312,282" fill="{c2}"/>',
            f'<rect x="166" y="346" width="44" height="58" rx="16" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="302" y="346" width="44" height="58" rx="16" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="200,286 234,278 228,312 204,310" fill="{eye}" stroke="{S}" stroke-width="5"/>',
            f'<polygon points="312,286 278,278 284,312 308,310" fill="{eye}" stroke="{S}" stroke-width="5"/>',
            '<circle cx="214" cy="291" r="4.5" fill="#fff"/><circle cx="298" cy="291" r="4.5" fill="#fff"/>',
            f'<path d="M234,332 Q256,346 278,332" fill="none" stroke="{S}" stroke-width="7" stroke-linecap="round"/>',
        ]
    elif dex == 2:  # Ivysaur: deeper cyan quadruped + wide emerald leaf fans + blooming pink bud
        s += [
            f'<polygon points="256,196 138,142 184,216" fill="{eye}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="256,196 374,142 328,216" fill="{eye}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="256,82 208,184 304,184" fill="{c3}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="256,82 238,144 274,144" fill="#fde047" opacity="0.85"/>',
            f'<rect x="142" y="216" width="228" height="150" rx="58" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="160,224 132,168 198,198" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="352,224 380,168 314,198" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="180,256 212,240 218,276" fill="{c2}"/>',
            f'<polygon points="326,252 346,274 314,288" fill="{c2}"/>',
            f'<rect x="160" y="346" width="48" height="60" rx="16" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="304" y="346" width="48" height="60" rx="16" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="198,284 236,292 224,316 198,308" fill="#dc2626" stroke="{S}" stroke-width="5"/>',
            f'<polygon points="314,284 276,292 288,316 314,308" fill="#dc2626" stroke="{S}" stroke-width="5"/>',
            '<circle cx="214" cy="296" r="4" fill="#fff"/><circle cx="298" cy="296" r="4" fill="#fff"/>',
            f'<path d="M226,336 L242,328 L256,338 L270,328 L286,336" fill="none" stroke="{S}" stroke-width="7" stroke-linecap="round"/>',
        ]
    elif dex == 3:  # Venusaur: heavy turquoise body + palm trunk + giant 6-petal spotted flower
        s += [
            f'<rect x="236" y="148" width="40" height="72" rx="10" fill="#92400e" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="256,196 112,162 174,224" fill="#16a34a" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="256,196 400,162 338,224" fill="#16a34a" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="164,132 256,102 348,132 324,174 188,174" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="204" cy="144" r="9" fill="#ffffff" opacity="0.85"/><circle cx="308" cy="144" r="9" fill="#ffffff" opacity="0.85"/>',
            f'<circle cx="256" cy="134" r="24" fill="{eye}" stroke="{S}" stroke-width="7"/>',
            f'<rect x="134" y="226" width="244" height="148" rx="56" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="154,234 134,186 196,214" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="358,234 378,186 316,214" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<rect x="150" y="348" width="54" height="58" rx="16" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="308" y="348" width="54" height="58" rx="16" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="196,282 238,290 226,314 196,306" fill="#dc2626" stroke="{S}" stroke-width="5"/>',
            f'<polygon points="316,282 274,290 286,314 316,306" fill="#dc2626" stroke="{S}" stroke-width="5"/>',
            '<circle cx="212" cy="294" r="4" fill="#fff"/><circle cx="300" cy="294" r="4" fill="#fff"/>',
            f'<path d="M214,338 Q256,356 298,338" fill="none" stroke="{S}" stroke-width="8" stroke-linecap="round"/>',
        ]
    elif dex == 4:  # Charmander: upright orange lizard + cream belly + sky eyes + tail flame
        s += [
            f'<path d="M310,342 Q392,344 406,266" fill="none" stroke="{c1}" stroke-width="24" stroke-linecap="round"/>',
            f'<path d="M406,266 C382,234 408,188 416,184 C426,202 446,232 424,268 Z" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            '<circle cx="414" cy="240" r="12" fill="#fef08a"/>',
            f'<ellipse cx="256" cy="316" rx="82" ry="92" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="328" rx="48" ry="64" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="256" cy="196" r="68" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="228" cy="194" rx="12" ry="15" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            f'<ellipse cx="284" cy="194" rx="12" ry="15" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            '<circle cx="225" cy="188" r="4.5" fill="#fff"/><circle cx="281" cy="188" r="4.5" fill="#fff"/>',
            f'<path d="M236,226 Q256,240 276,226" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
        ]
    elif dex == 5:  # Charmeleon: angular crimson reptile + single swept back horn + hotter blaze
        s += [
            f'<path d="M310,336 Q398,332 414,248" fill="none" stroke="{c1}" stroke-width="26" stroke-linecap="round"/>',
            f'<polygon points="414,248 390,214 418,162 444,218" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            '<polygon points="416,238 404,218 418,188 430,218" fill="#fef08a"/>',
            f'<polygon points="244,136 286,74 294,146" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M180,264 L256,226 L332,264 L318,396 L194,396 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="216,274 256,258 296,274 286,386 226,386" fill="{c2}"/>',
            f'<polygon points="196,174 256,126 316,174 302,246 210,246" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="212,184 246,194 236,210 212,204" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            f'<polygon points="300,184 266,194 276,210 300,204" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            '<circle cx="226" cy="194" r="3.5" fill="#fff"/><circle cx="286" cy="194" r="3.5" fill="#fff"/>',
            f'<path d="M230,228 L256,222 L282,228" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
        ]
    elif dex == 6:  # Charizard: winged drake + twin horns + wide teal-lined faceted wings
        s += [
            f'<polygon points="218,244 74,104 96,246 184,292" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="204,252 104,144 118,236 180,276" fill="{c3}"/>',
            f'<polygon points="294,244 438,104 416,246 328,292" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="308,252 408,144 394,236 332,276" fill="{c3}"/>',
            f'<path d="M316,348 Q396,356 414,274" fill="none" stroke="{c1}" stroke-width="24" stroke-linecap="round"/>',
            f'<polygon points="414,274 394,240 418,194 440,242" fill="#ef4444" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            '<circle cx="416" cy="248" r="11" fill="#fef08a"/>',
            f'<ellipse cx="256" cy="318" rx="88" ry="92" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="332" rx="54" ry="64" fill="{c2}"/>',
            f'<polygon points="214,152 184,82 242,138" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="298,152 328,82 270,138" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="196,174 256,134 316,174 304,242 208,242" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="212,184 246,194 236,208 214,202" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            f'<polygon points="300,184 266,194 276,208 298,202" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            '<circle cx="226" cy="193" r="3.5" fill="#fff"/><circle cx="286" cy="193" r="3.5" fill="#fff"/>',
        ]
    elif dex == 7:  # Squirtle: sky-blue turtle + swirled wave tail + amber shell + cream plastron
        s += [
            f'<path d="M326,348 C404,350 426,274 374,250 C348,238 334,264 354,282" fill="none" stroke="{c1}" stroke-width="28" stroke-linecap="round"/>',
            f'<ellipse cx="256" cy="314" rx="102" ry="92" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="322" rx="70" ry="68" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<line x1="256" y1="254" x2="256" y2="390" stroke="{S}" stroke-width="5" opacity="0.35"/>',
            f'<line x1="188" y1="322" x2="324" y2="322" stroke="{S}" stroke-width="5" opacity="0.35"/>',
            f'<circle cx="256" cy="196" r="66" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="228" cy="194" rx="12" ry="15" fill="{eye}"/><ellipse cx="284" cy="194" rx="12" ry="15" fill="{eye}"/>',
            '<circle cx="225" cy="188" r="4.5" fill="#fff"/><circle cx="281" cy="188" r="4.5" fill="#fff"/>',
            f'<path d="M234,224 Q256,238 278,224" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
        ]
    elif dex == 8:  # Wartortle: indigo turtle + snowy feathered wing-ears & billowing foam tail
        s += [
            f'<path d="M332,354 C422,350 434,234 366,228 C338,226 332,262 358,274" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linecap="round"/>',
            f'<polygon points="196,174 114,126 138,204 196,202" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="316,174 398,126 374,204 316,202" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="316" rx="104" ry="92" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="322" rx="70" ry="66" fill="#fef3c7" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="256" cy="196" r="66" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="214,186 244,196 236,210 214,204" fill="{eye}"/><polygon points="298,186 268,196 276,210 298,204" fill="{eye}"/>',
            '<circle cx="226" cy="194" r="3.5" fill="#fff"/><circle cx="286" cy="194" r="3.5" fill="#fff"/>',
            f'<path d="M234,226 Q256,238 278,226" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
        ]
    elif dex == 9:  # Blastoise: heavy cobalt tortoise + twin angled steel cannons + bronze shell
        s += [
            f'<rect x="136" y="122" width="38" height="86" rx="12" transform="rotate(-28 155 165)" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<rect x="338" y="122" width="38" height="86" rx="12" transform="rotate(28 357 165)" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            '<circle cx="136" cy="130" r="10" fill="#38bdf8"/><circle cx="376" cy="130" r="10" fill="#38bdf8"/>',
            f'<ellipse cx="256" cy="314" rx="122" ry="102" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="176" y="254" width="160" height="130" rx="52" fill="{eye}" stroke="{S}" stroke-width="7"/>',
            f'<line x1="256" y1="254" x2="256" y2="384" stroke="{S}" stroke-width="6" opacity="0.35"/>',
            f'<line x1="178" y1="318" x2="334" y2="318" stroke="{S}" stroke-width="6" opacity="0.35"/>',
            f'<polygon points="196,174 256,136 316,174 310,248 202,248" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="212,188 244,196 238,210 212,204" fill="#991b1b"/><polygon points="300,188 268,196 274,210 300,204" fill="#991b1b"/>',
            '<circle cx="224" cy="195" r="3.5" fill="#fff"/><circle cx="288" cy="195" r="3.5" fill="#fff"/>',
        ]
    elif dex == 10:  # Caterpie: emerald segmented arc + sunny yellow spots + scarlet Y-antenna
        s += [
            f'<path d="M188,210 L188,166 M188,168 L154,128 M188,168 L222,128" fill="none" stroke="{c3}" stroke-width="14" stroke-linecap="round"/>',
            f'<circle cx="358" cy="348" r="34" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="314" cy="342" r="40" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="264" cy="322" r="46" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="212" cy="276" r="56" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="314" cy="356" r="14" fill="{c2}"/><circle cx="264" cy="340" r="18" fill="{c2}"/>',
            f'<circle cx="212" cy="306" r="24" fill="{c2}"/>',
            f'<circle cx="190" cy="260" r="14" fill="{c2}" stroke="{S}" stroke-width="5"/><circle cx="190" cy="260" r="6" fill="{eye}"/>',
            f'<circle cx="236" cy="260" r="14" fill="{c2}" stroke="{S}" stroke-width="5"/><circle cx="236" cy="260" r="6" fill="{eye}"/>',
        ]
    elif dex == 11:  # Metapod: sharp asymmetric leaning emerald blade-chrysalis
        s += [
            f'<polygon points="282,88 354,196 324,386 184,394 156,282 224,202" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="282,88 318,210 292,386 242,386 262,216" fill="{c2}" opacity="0.65"/>',
            f'<polygon points="184,316 254,284 328,314 254,344" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="196,238 242,254 202,268" fill="#ffffff" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<circle cx="216" cy="254" r="5" fill="{S}"/>',
        ]
    elif dex == 12:  # Butterfree: indigo fuzzy body + huge geometric stained-glass white wings + ruby eyes
        s += [
            f'<polygon points="244,244 82,114 96,262 224,286" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="268,244 430,114 416,262 288,286" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="236,294 114,296 146,386 238,342" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="276,294 398,296 366,386 274,342" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<line x1="230" y1="248" x2="112" y2="162" stroke="{S}" stroke-width="6"/><line x1="282" y1="248" x2="400" y2="162" stroke="{S}" stroke-width="6"/>',
            f'<line x1="226" y1="268" x2="116" y2="232" stroke="{S}" stroke-width="6"/><line x1="286" y1="268" x2="396" y2="232" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="256" cy="274" rx="52" ry="80" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="228" cy="340" r="18" fill="{eye}" stroke="{S}" stroke-width="6"/><circle cx="284" cy="340" r="18" fill="{eye}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="232" cy="236" rx="20" ry="24" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="280" cy="236" rx="20" ry="24" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            '<circle cx="226" cy="228" r="5" fill="#fff"/><circle cx="274" cy="228" r="5" fill="#fff"/>',
        ]
    elif dex == 13:  # Weedle: ochre segmented worm + white unicorn horn + pink button nose + tail stinger
        s += [
            f'<polygon points="372,334 424,312 384,364" fill="{eye}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<circle cx="354" cy="348" r="32" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="306" cy="336" r="38" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="254" cy="316" r="44" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="306" cy="356" r="11" fill="{c3}"/><circle cx="254" cy="340" r="12" fill="{c3}"/>',
            f'<polygon points="196,156 172,226 220,226" fill="{eye}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="196" cy="272" r="54" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="196" cy="288" rx="26" ry="18" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="172" cy="254" r="9" fill="{S}"/><circle cx="220" cy="254" r="9" fill="{S}"/>',
            '<circle cx="170" cy="251" r="3" fill="#fff"/><circle cx="218" cy="251" r="3" fill="#fff"/>',
        ]
    elif dex == 14:  # Kakuna: upright hexagonal golden armored pupa + dark tie chest + crimson eyes
        s += [
            f'<polygon points="256,88 336,158 344,296 256,408 168,296 176,158" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="192,224 256,262 320,224 304,364 256,396 208,364" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="256,226 232,272 256,348 280,272" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="200,180 242,196 208,208" fill="{eye}" stroke="{S}" stroke-width="5"/>',
            f'<polygon points="312,180 270,196 304,208" fill="{eye}" stroke="{S}" stroke-width="5"/>',
        ]
    elif dex == 15:  # Beedrill: striped black/gold wasp + ice-blue swept wings + twin silver lance drills
        s += [
            f'<polygon points="236,216 94,124 114,228 220,248" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round" opacity="0.88"/>',
            f'<polygon points="276,216 418,124 398,228 292,248" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round" opacity="0.88"/>',
            f'<polygon points="212,262 114,358 176,348 232,296" fill="#f8fafc" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="300,262 398,358 336,348 280,296" fill="#f8fafc" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="316" rx="54" ry="78" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="206" y="294" width="100" height="18" fill="{c2}"/><rect x="212" y="330" width="88" height="18" fill="{c2}"/>',
            f'<polygon points="212,172 256,136 300,172 288,242 224,242" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="218,186 248,202 224,218" fill="{eye}" stroke="{S}" stroke-width="5"/>',
            f'<polygon points="294,186 264,202 288,218" fill="{eye}" stroke="{S}" stroke-width="5"/>',
        ]
    elif dex == 16:  # Pidgey: plump tan songbird + cream belly & cheek mask + short 3-tuft crest
        s += [
            f'<polygon points="228,144 242,102 256,134 274,98 286,144" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="314" rx="84" ry="82" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="326" rx="56" ry="60" fill="{c2}"/>',
            f'<path d="M174,274 Q124,296 156,352 L192,334 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M338,274 Q388,296 356,352 L320,334 Z" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="196" r="62" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="212" rx="46" ry="30" fill="{c2}"/>',
            f'<polygon points="256,204 238,228 274,228" fill="{eye}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<circle cx="228" cy="192" r="10" fill="{S}"/><circle cx="284" cy="192" r="10" fill="{S}"/>',
            '<circle cx="225" cy="188" r="3.5" fill="#fff"/><circle cx="281" cy="188" r="3.5" fill="#fff"/>',
        ]
    elif dex == 17:  # Pidgeotto: sleeker raptor + swept crimson crest + red-gold tail fan
        s += [
            f'<polygon points="256,368 188,424 256,412 324,424" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="184,262 86,184 114,312 192,318" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="328,262 426,184 398,312 320,318" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="218,154 252,78 330,112 288,162" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="306" rx="74" ry="86" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="318" rx="48" ry="62" fill="{c2}"/>',
            f'<circle cx="256" cy="196" r="60" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="256,204 236,232 276,232" fill="{eye}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="214,182 242,192 222,202" fill="{S}"/><polygon points="298,182 270,192 290,202" fill="{S}"/>',
        ]
    elif dex == 18:  # Pidgeot: soaring royal falcon + flowing crimson-and-gold double mane
        s += [
            f'<polygon points="220,162 248,66 362,92 314,158" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="246,144 274,88 344,104 304,146" fill="{eye}"/>',
            f'<polygon points="186,256 64,142 96,300 192,318" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="326,256 448,142 416,300 320,318" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="104,194 148,258 108,284" fill="{c2}" opacity="0.8"/>',
            f'<polygon points="408,194 364,258 404,284" fill="{c2}" opacity="0.8"/>',
            f'<ellipse cx="256" cy="312" rx="78" ry="86" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="324" rx="52" ry="62" fill="{c2}"/>',
            f'<circle cx="256" cy="196" r="58" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="256,204 236,236 276,236" fill="#f59e0b" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="212,182 242,192 222,202" fill="{S}"/><polygon points="300,182 270,192 290,202" fill="{S}"/>',
        ]
    elif dex == 19:  # Rattata: nimble violet mouse + spiral tail + big ears + sharp incisors
        s += [
            f'<path d="M324,334 C414,332 426,222 368,214 C344,210 342,246 368,252" fill="none" stroke="{c1}" stroke-width="18" stroke-linecap="round"/>',
            f'<polygon points="196,196 138,118 228,166" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="316,196 374,118 284,166" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="192,184 158,142 214,170" fill="{c2}"/><polygon points="320,184 354,142 298,170" fill="{c2}"/>',
            f'<ellipse cx="256" cy="294" rx="98" ry="88" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="322" rx="74" ry="52" fill="{c2}"/>',
            f'<rect x="242" y="314" width="12" height="28" rx="4" fill="#ffffff" stroke="{S}" stroke-width="5"/>',
            f'<rect x="258" y="314" width="12" height="28" rx="4" fill="#ffffff" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="218" cy="264" r="13" fill="{eye}" stroke="{S}" stroke-width="4"/><circle cx="294" cy="264" r="13" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            '<circle cx="215" cy="260" r="4" fill="#fff"/><circle cx="291" cy="260" r="4" fill="#fff"/>',
        ]
    elif dex == 20:  # Raticate: chunky tawny muskrat + puffed cream cheek tufts + notched ears + long fangs
        s += [
            f'<polygon points="184,186 132,126 218,162" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="328,186 380,126 294,162" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="296" rx="114" ry="96" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="330" rx="80" ry="54" fill="{c2}"/>',
            f'<circle cx="192" cy="288" r="32" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="320" cy="288" r="32" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<line x1="168" y1="286" x2="118" y2="270" stroke="{c3}" stroke-width="7" stroke-linecap="round"/>',
            f'<line x1="344" y1="286" x2="394" y2="270" stroke="{c3}" stroke-width="7" stroke-linecap="round"/>',
            f'<rect x="238" y="302" width="16" height="38" rx="4" fill="#ffffff" stroke="{S}" stroke-width="5"/>',
            f'<rect x="258" y="302" width="16" height="38" rx="4" fill="#ffffff" stroke="{S}" stroke-width="5"/>',
            f'<polygon points="204,242 238,254 214,264" fill="{eye}"/><polygon points="308,242 274,254 298,264" fill="{eye}"/>',
        ]
    elif dex == 21:  # Spearow: fierce compact sparrow + jagged scarlet wings + hooked beak
        s += [
            f'<polygon points="190,268 88,204 128,268 96,314 196,322" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="322,268 424,204 384,268 416,314 316,322" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="316" rx="74" ry="76" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="328" rx="46" ry="50" fill="{c3}"/>',
            f'<polygon points="208,162 234,108 256,144 278,108 304,162 296,238 216,238" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="256,204 234,242 278,242" fill="{eye}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="214,186 244,198 220,206" fill="{S}"/><polygon points="298,186 268,198 292,206" fill="{S}"/>',
        ]
    elif dex == 22:  # Fearow: long-necked soaring crane + layered cream ruff + crimson comb + needle beak
        s += [
            f'<polygon points="196,260 66,136 106,274 188,312" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="316,260 446,136 406,274 324,312" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="322" rx="72" ry="76" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="192,262 256,294 320,262 300,232 212,232" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<rect x="234" y="168" width="44" height="72" rx="18" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="228,128 244,78 264,116 286,84 294,132" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="154" r="42" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="256,162 240,218 272,218" fill="{eye}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<circle cx="236" cy="148" r="8" fill="{S}"/><circle cx="276" cy="148" r="8" fill="{S}"/>',
        ]
    elif dex == 23:  # Ekans: coiled violet snake + bright gold collar + gold tail rattle
        s += [
            f'<path d="M160,362 C116,362 116,292 204,292 L318,292 C384,292 384,368 286,368 L188,368" fill="none" stroke="{c1}" stroke-width="46" stroke-linecap="round"/>',
            f'<rect x="216" y="242" width="80" height="24" rx="10" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="368,318 416,292 426,330 374,342" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="190" rx="64" ry="52" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="228" cy="184" rx="14" ry="11" fill="{eye}" stroke="{S}" stroke-width="4"/><line x1="228" y1="174" x2="228" y2="194" stroke="{S}" stroke-width="4"/>',
            f'<ellipse cx="284" cy="184" rx="14" ry="11" fill="{eye}" stroke="{S}" stroke-width="4"/><line x1="284" y1="174" x2="284" y2="194" stroke="{S}" stroke-width="4"/>',
            '<path d="M256,226 L256,254 L244,266 M256,254 L268,266" fill="none" stroke="#ef4444" stroke-width="6" stroke-linecap="round"/>',
        ]
    elif dex == 24:  # Arbok: towering flared cobra hood + crimson/gold/black intimidating crest
        s += [
            f'<path d="M158,374 C124,374 134,314 216,314 L306,314 C378,314 378,382 284,382 L192,382" fill="none" stroke="{c1}" stroke-width="42" stroke-linecap="round"/>',
            f'<polygon points="256,112 364,194 342,316 170,316 148,194" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="210,206 244,226 226,262 194,244" fill="{c2}" stroke="{c3}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="302,206 268,226 286,262 318,244" fill="{c2}" stroke="{c3}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M214,282 Q256,304 298,282" fill="none" stroke="{c3}" stroke-width="8" stroke-linecap="round"/>',
            f'<polygon points="204,164 256,122 308,164 292,216 220,216" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="218,166 246,178 224,186" fill="{eye}"/><polygon points="294,166 266,178 288,186" fill="{eye}"/>',
            '<path d="M256,214 L256,242 L244,254 M256,242 L268,254" fill="none" stroke="#ef4444" stroke-width="6" stroke-linecap="round"/>',
        ]
    elif dex == 25:  # Pikachu: crisp yellow electric mouse + black ear tips + red cheeks + bolt tail
        s += [
            f'<polygon points="318,324 390,274 364,250 430,178 344,216 366,242 306,296" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="204,164 148,72 238,142" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="308,164 364,72 274,142" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="148,72 174,104 196,92" fill="{S}"/><polygon points="364,72 338,104 316,92" fill="{S}"/>',
            f'<ellipse cx="256" cy="316" rx="76" ry="86" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="216" y="294" width="80" height="14" rx="7" fill="{c3}" opacity="0.85"/>',
            f'<circle cx="256" cy="198" r="68" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="204" cy="222" r="17" fill="{c2}" stroke="{S}" stroke-width="4"/><circle cx="308" cy="222" r="17" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="228" cy="192" r="12" fill="{eye}"/><circle cx="284" cy="192" r="12" fill="{eye}"/>',
            '<circle cx="224" cy="187" r="4" fill="#fff"/><circle cx="280" cy="187" r="4" fill="#fff"/>',
            f'<path d="M242,218 Q256,230 270,218" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
        ]
    elif dex == 26:  # Raichu: tangerine-orange body + cream belly + curled spiral ears + golden bolt blade tail
        s += [
            f'<path d="M324,352 Q408,342 396,244" fill="none" stroke="{eye}" stroke-width="10" stroke-linecap="round"/>',
            f'<polygon points="396,244 364,196 436,162 414,224 440,238" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M196,162 C136,120 144,76 186,96 C204,104 198,130 226,144" fill="{eye}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M316,162 C376,120 368,76 326,96 C308,104 314,130 286,144" fill="{eye}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="316" rx="84" ry="90" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="326" rx="54" ry="62" fill="{c2}"/>',
            f'<circle cx="256" cy="198" r="66" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="204" cy="222" r="17" fill="{c3}" stroke="{S}" stroke-width="4"/><circle cx="308" cy="222" r="17" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="228" cy="192" r="12" fill="{S}"/><circle cx="284" cy="192" r="12" fill="{S}"/>',
            '<circle cx="224" cy="187" r="4" fill="#fff"/><circle cx="280" cy="187" r="4" fill="#fff"/>',
        ]
    elif dex == 27:  # Sandshrew: brick-tiled armadillo dome + cream belly + triangular ears + stubby tail
        s += [
            f'<polygon points="336,336 414,306 382,368" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="276" r="112" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M174,218 L224,218 L224,244 L288,244 L288,218 L338,218" fill="none" stroke="{c3}" stroke-width="6" opacity="0.65"/>',
            f'<path d="M162,256 L210,256 M302,256 L350,256" fill="none" stroke="{c3}" stroke-width="6" opacity="0.65"/>',
            f'<polygon points="178,196 150,140 212,174" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="334,196 362,140 300,174" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="322" rx="74" ry="56" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="220" cy="252" rx="13" ry="16" fill="{eye}"/><ellipse cx="292" cy="252" rx="13" ry="16" fill="{eye}"/>',
            '<circle cx="216" cy="246" r="4.5" fill="#fff"/><circle cx="288" cy="246" r="4.5" fill="#fff"/>',
        ]
    elif dex == 28:  # Sandslash: bristling terracotta dorsal spikes + ochre body + long ivory claws
        s += [
            f'<polygon points="256,74 218,184 294,184" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="154,116 168,232 232,192" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="358,116 344,232 280,192" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="108,212 162,296 196,244" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="404,212 350,296 316,244" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="296" rx="92" ry="96" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="316" rx="58" ry="62" fill="{c3}"/>',
            f'<polygon points="184,322 128,370 166,380 202,346" fill="#ffffff" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="328,322 384,370 346,380 310,346" fill="#ffffff" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="212,244 244,256 220,268" fill="{eye}"/><polygon points="300,244 268,256 292,268" fill="{eye}"/>',
        ]
    elif dex == 29:  # Nidoran♀: powder-blue rabbit-eared quadruped + cobalt spots + whiskers + ruby eyes
        s += [
            f'<polygon points="196,196 140,104 234,162" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="316,196 372,104 278,162" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="192,184 162,132 216,166" fill="{c2}"/><polygon points="320,184 350,132 296,166" fill="{c2}"/>',
            f'<rect x="158" y="216" width="196" height="148" rx="68" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="184,250 212,238 214,268" fill="{c2}"/><polygon points="328,250 300,238 298,268" fill="{c2}"/>',
            f'<ellipse cx="256" cy="332" rx="54" ry="30" fill="{c3}"/>',
            f'<line x1="176" y1="300" x2="132" y2="294" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
            f'<line x1="336" y1="300" x2="380" y2="294" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
            f'<circle cx="218" cy="284" r="14" fill="{eye}" stroke="{S}" stroke-width="4"/><circle cx="294" cy="284" r="14" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            '<circle cx="214" cy="279" r="4.5" fill="#fff"/><circle cx="290" cy="279" r="4.5" fill="#fff"/>',
        ]
    elif dex == 30:  # Nidorina: cerulean quadruped + notched ears + cobalt diamond patches + dorsal crest
        s += [
            f'<polygon points="256,112 232,186 280,186" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="192,196 126,112 230,164" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="320,196 386,112 282,164" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="186,184 152,138 212,168" fill="{c2}"/><polygon points="326,184 360,138 300,168" fill="{c2}"/>',
            f'<polygon points="164,234 256,192 348,234 342,366 170,366" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="186,254 218,242 214,274" fill="{c2}"/><polygon points="326,254 294,242 298,274" fill="{c2}"/>',
            f'<ellipse cx="256" cy="328" rx="64" ry="38" fill="{c3}"/>',
            f'<polygon points="204,274 238,284 226,304 204,296" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            f'<polygon points="308,274 274,284 286,304 308,296" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            '<circle cx="218" cy="285" r="4" fill="#fff"/><circle cx="294" cy="285" r="4" fill="#fff"/>',
        ]
    elif dex == 31:  # Nidoqueen: armored cobalt biped + broad cream chest plates + forehead plate
        s += [
            f'<polygon points="256,96 230,164 282,164" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="192,182 134,116 226,158" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="320,182 378,116 286,158" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="160,256 256,226 352,256 336,404 176,404" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="196,268 256,256 316,268 304,386 208,386" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<line x1="202" y1="316" x2="310" y2="316" stroke="{S}" stroke-width="6"/>',
            f'<polygon points="196,174 256,136 316,174 304,244 208,244" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="212,186 244,196 234,210 212,204" fill="{eye}"/><polygon points="300,186 268,196 278,210 300,204" fill="{eye}"/>',
        ]
    elif dex == 32:  # Nidoran♂: amethyst quadruped + flared teal-inner ears + white forehead horn
        s += [
            f'<polygon points="192,196 124,108 232,164" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="320,196 388,108 280,164" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="188,184 152,134 214,168" fill="{c2}"/><polygon points="324,184 360,134 298,168" fill="{c2}"/>',
            f'<polygon points="256,112 238,198 274,198" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<rect x="160" y="214" width="192" height="150" rx="60" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="204,278 238,288 228,308 206,300" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            f'<polygon points="308,278 274,288 284,308 306,300" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            '<circle cx="218" cy="288" r="4" fill="#fff"/><circle cx="294" cy="288" r="4" fill="#fff"/>',
        ]
    elif dex == 33:  # Nidorino: aggressive violet quadruped + big curved ivory horn + jagged spiked crest
        s += [
            f'<polygon points="222,158 238,94 256,144 274,94 290,158" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="184,196 120,122 224,166" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="328,196 392,122 288,166" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="180,184 146,142 208,170" fill="{c2}"/><polygon points="332,184 366,142 304,170" fill="{c2}"/>',
            f'<polygon points="154,230 256,184 358,230 342,368 170,368" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="256,146 236,240 276,240" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="200,268 236,280 226,298 200,290" fill="{eye}"/><polygon points="312,268 276,280 286,298 312,290" fill="{eye}"/>',
        ]
    elif dex == 34:  # Nidoking: massive deep-purple armored king + tall ivory crown horn + ridged chest + teal ears
        s += [
            f'<polygon points="256,64 234,162 278,162" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="186,182 118,108 224,158" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="326,182 394,108 288,158" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="182,170 144,128 208,160" fill="{c3}"/><polygon points="330,170 368,128 304,160" fill="{c3}"/>',
            f'<polygon points="152,256 256,222 360,256 340,406 172,406" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="196,266 256,252 316,266 300,392 212,392" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<line x1="202" y1="304" x2="310" y2="304" stroke="{S}" stroke-width="6"/><line x1="208" y1="344" x2="304" y2="344" stroke="{S}" stroke-width="6"/>',
            f'<polygon points="194,174 256,138 318,174 304,244 208,244" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="212,188 244,198 232,212 212,206" fill="{eye}"/><polygon points="300,188 268,198 280,212 300,206" fill="{eye}"/>',
        ]
    elif dex == 35:  # Clefairy: blush-pink star puff + brown-tipped ears + forehead swirl + mini fairy wings
        s += [
            f'<polygon points="164,256 106,214 122,292 174,296" fill="{c1}" stroke="{c2}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="348,256 406,214 390,292 338,296" fill="{c1}" stroke="{c2}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="198,190 148,108 238,162" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="314,190 364,108 274,162" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="148,108 174,142 198,132" fill="{c2}"/><polygon points="364,108 338,142 314,132" fill="{c2}"/>',
            f'<circle cx="256" cy="276" r="102" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M232,174 C232,134 282,134 280,172 C278,192 252,190 256,172" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linecap="round"/>',
            f'<ellipse cx="200" cy="284" rx="18" ry="11" fill="{c3}" opacity="0.65"/><ellipse cx="312" cy="284" rx="18" ry="11" fill="{c3}" opacity="0.65"/>',
            f'<ellipse cx="222" cy="256" rx="10" ry="15" fill="{eye}"/><ellipse cx="290" cy="256" rx="10" ry="15" fill="{eye}"/>',
            '<circle cx="219" cy="250" r="3.5" fill="#fff"/><circle cx="287" cy="250" r="3.5" fill="#fff"/>',
            f'<path d="M242,292 Q256,306 270,292" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
        ]
    elif dex == 36:  # Clefable: taller graceful fairy + wide geometric fairy wings + long brown-tipped ears
        s += [
            f'<polygon points="194,256 76,162 114,264 88,332 194,322" fill="{c1}" stroke="{c2}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="318,256 436,162 398,264 424,332 318,322" fill="{c1}" stroke="{c2}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="204,174 148,74 242,148" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="308,174 364,74 270,148" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="148,74 176,114 200,104" fill="{c2}"/><polygon points="364,74 336,114 312,104" fill="{c2}"/>',
            f'<ellipse cx="256" cy="296" rx="86" ry="102" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="322" rx="54" ry="60" fill="{c3}" opacity="0.75"/>',
            f'<path d="M236,192 C236,154 278,154 278,190" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linecap="round"/>',
            f'<ellipse cx="226" cy="242" rx="10" ry="14" fill="{eye}"/><ellipse cx="286" cy="242" rx="10" ry="14" fill="{eye}"/>',
            '<circle cx="223" cy="237" r="3.5" fill="#fff"/><circle cx="283" cy="237" r="3.5" fill="#fff"/>',
        ]
    elif dex == 37:  # Vulpix: russet fox + 6 curled tangerine tails + curled orange forehead bangs + cream chest
        for ang in (-48, -28, -10, 10, 28, 48):
            s.append(f'<ellipse cx="256" cy="176" rx="22" ry="86" transform="rotate({ang} 256 306)" fill="{c2}" stroke="{S}" stroke-width="7"/>')
        s += [
            f'<ellipse cx="256" cy="324" rx="74" ry="72" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="336" rx="44" ry="44" fill="{c3}"/>',
            f'<polygon points="198,184 162,106 238,156" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="314,184 350,106 274,156" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="194,174 176,130 222,160" fill="{eye}"/><polygon points="318,174 336,130 290,160" fill="{eye}"/>',
            f'<circle cx="256" cy="216" r="62" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="236" cy="156" r="20" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="262" cy="148" r="22" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="284" cy="160" r="18" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="228" cy="218" rx="11" ry="13" fill="{eye}"/><ellipse cx="284" cy="218" rx="11" ry="13" fill="{eye}"/>',
            '<circle cx="225" cy="213" r="3.5" fill="#fff"/><circle cx="281" cy="213" r="3.5" fill="#fff"/>',
        ]
    elif dex == 38:  # Ninetales: regal ivory-gold fox + 9 fanned crimson-tipped tails + swept crest + crimson eyes
        for ang in (-56, -42, -28, -14, 0, 14, 28, 42, 56):
            s.append(f'<polygon points="256,82 232,164 256,304 280,164" transform="rotate({ang} 256 304)" fill="{c1}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>')
            s.append(f'<polygon points="256,82 240,136 272,136" transform="rotate({ang} 256 304)" fill="{c3}"/>')
        s += [
            f'<polygon points="200,300 256,246 312,300 292,398 220,398" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="204,186 174,114 238,162" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="308,186 338,114 274,162" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="236,158 256,96 286,158" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="206,194 256,156 306,194 282,258 230,258" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="218,200 246,210 226,218" fill="{eye}"/><polygon points="294,200 266,210 286,218" fill="{eye}"/>',
        ]
    elif dex == 39:  # Jigglypuff: plush pink singer + curled puff + HUGE luminous cyan-blue eyes + dark ear insides
        s += [
            f'<polygon points="184,196 144,110 232,164" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="328,196 368,110 280,164" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="182,184 160,138 214,168" fill="#4a1d3a"/><polygon points="330,184 352,138 298,168" fill="#4a1d3a"/>',
            f'<circle cx="256" cy="274" r="112" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M226,174 C226,120 296,122 292,172 C288,204 250,202 254,174" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linecap="round"/>',
            f'<circle cx="212" cy="264" r="32" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="300" cy="264" r="32" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="214" cy="264" r="22" fill="{c3}"/><circle cx="298" cy="264" r="22" fill="{c3}"/>',
            f'<circle cx="214" cy="268" r="12" fill="{eye}"/><circle cx="298" cy="268" r="12" fill="{eye}"/>',
            '<circle cx="206" cy="254" r="8" fill="#fff"/><circle cx="290" cy="254" r="8" fill="#fff"/>',
            f'<path d="M242,310 Q256,322 270,310" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
        ]
    elif dex == 40:  # Wigglytuff: tall rose-pink oval puff + long rabbit ears + big snowy white belly + huge blue eyes
        s += [
            f'<ellipse cx="198" cy="128" rx="28" ry="74" transform="rotate(-18 198 128)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="314" cy="128" rx="28" ry="74" transform="rotate(18 314 128)" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="198" cy="134" rx="14" ry="48" transform="rotate(-18 198 134)" fill="#4a1d3a"/>',
            f'<ellipse cx="314" cy="134" rx="14" ry="48" transform="rotate(18 314 134)" fill="#4a1d3a"/>',
            f'<ellipse cx="256" cy="292" rx="96" ry="114" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="332" rx="68" ry="66" fill="{c2}"/>',
            f'<path d="M234,186 C234,148 282,148 280,186" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linecap="round"/>',
            f'<circle cx="218" cy="248" r="26" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="294" cy="248" r="26" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="220" cy="248" r="18" fill="{c3}"/><circle cx="292" cy="248" r="18" fill="{c3}"/>',
            f'<circle cx="220" cy="252" r="9" fill="{eye}"/><circle cx="292" cy="252" r="9" fill="{eye}"/>',
            '<circle cx="214" cy="240" r="6.5" fill="#fff"/><circle cx="286" cy="240" r="6.5" fill="#fff"/>',
        ]
    elif dex == 41:  # Zubat: user's favorite original geometric bat! cobalt + violet wing membranes + fangs
        s += [
            f'<polygon points="236,244 68,128 106,248 148,292 186,258 218,292" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="222,252 104,166 126,242 156,274 186,248 212,276" fill="{c2}"/>',
            f'<polygon points="276,244 444,128 406,248 364,292 326,258 294,292" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="290,252 408,166 386,242 356,274 326,248 300,276" fill="{c2}"/>',
            f'<ellipse cx="256" cy="264" rx="58" ry="72" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="212,202 182,112 242,186" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="300,202 330,112 270,186" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="214,192 196,138 234,184" fill="{c2}"/><polygon points="298,192 316,138 278,184" fill="{c2}"/>',
            f'<ellipse cx="256" cy="276" rx="36" ry="26" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<polygon points="232,260 242,284 250,260" fill="{eye}"/><polygon points="262,260 270,284 280,260" fill="{eye}"/>',
            f'<path d="M236,334 L220,398 M276,334 L292,398" fill="none" stroke="{c1}" stroke-width="12" stroke-linecap="round"/>',
        ]
    elif dex == 42:  # Golbat: giant gaping crimson-violet maw with 4 sharp fangs + fierce eyes + wide wings
        s += [
            f'<polygon points="212,238 62,116 92,264 152,306 196,274" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="202,248 94,158 112,254 156,286 190,262" fill="{c2}"/>',
            f'<polygon points="300,238 450,116 420,264 360,306 316,274" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="310,248 418,158 400,254 356,286 322,262" fill="{c2}"/>',
            f'<polygon points="206,184 188,128 236,168" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="306,184 324,128 276,168" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="276" rx="84" ry="96" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="304" rx="64" ry="58" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            '<polygon points="208,262 222,294 236,262" fill="#fff"/><polygon points="276,262 290,294 304,262" fill="#fff"/>',
            '<polygon points="216,348 228,320 240,348" fill="#fff"/><polygon points="272,348 284,320 296,348" fill="#fff"/>',
            f'<polygon points="208,214 244,226 218,236" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            f'<polygon points="304,214 268,226 294,236" fill="{eye}" stroke="{S}" stroke-width="4"/>',
        ]
    elif dex == 43:  # Oddish: midnight-blue orb + 5 splayed geometric emerald leaves + ruby bead eyes
        for ang, rx, ry in [(-46, 22, 68), (-22, 24, 78), (0, 26, 86), (22, 24, 78), (46, 22, 68)]:
            s.append(f'<ellipse cx="256" cy="146" rx="{rx}" ry="{ry}" transform="rotate({ang} 256 226)" fill="{c2}" stroke="{S}" stroke-width="8"/>')
            s.append(f'<line x1="256" y1="214" x2="256" y2="96" transform="rotate({ang} 256 226)" stroke="{c3}" stroke-width="5"/>')
        s += [
            f'<ellipse cx="218" cy="382" rx="28" ry="18" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="294" cy="382" rx="28" ry="18" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="302" r="84" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="224" cy="292" r="14" fill="{eye}" stroke="{S}" stroke-width="4"/><circle cx="288" cy="292" r="14" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            '<circle cx="220" cy="288" r="4" fill="#fff"/><circle cx="284" cy="288" r="4" fill="#fff"/>',
            f'<path d="M242,324 Q256,334 270,324" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
        ]
    elif dex == 44:  # Gloom: slate-blue body + rust-red spotted bulb + orange petals + amber nectar droplet
        s += [
            f'<polygon points="154,196 112,158 182,164" fill="#16a34a" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="358,196 400,158 330,164" fill="#16a34a" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<circle cx="214" cy="166" r="44" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="298" cy="166" r="44" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="144" r="46" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="240" cy="134" r="8" fill="{eye}"/><circle cx="274" cy="146" r="8" fill="{eye}"/>',
            f'<circle cx="256" cy="296" r="88" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M206,282 Q226,296 244,282 M268,282 Q286,296 306,282" fill="none" stroke="{S}" stroke-width="7" stroke-linecap="round"/>',
            f'<path d="M276,322 C292,344 294,376 276,386 C258,376 260,344 276,322 Z" fill="{eye}" stroke="{S}" stroke-width="6"/>',
        ]
    elif dex == 45:  # Vileplume: massive 5-petal crimson spotted umbrella canopy + indigo body
        for ang in (0, 72, 144, 216, 288):
            s.append(f'<ellipse cx="256" cy="128" rx="52" ry="62" transform="rotate({ang} 256 178)" fill="{c2}" stroke="{S}" stroke-width="8"/>')
            s.append(f'<circle cx="256" cy="108" r="11" transform="rotate({ang} 256 178)" fill="{c3}"/>')
        s += [
            f'<circle cx="256" cy="178" r="34" fill="{eye}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="256" cy="312" rx="82" ry="78" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="224" cy="304" r="14" fill="{c2}" stroke="{S}" stroke-width="4"/><circle cx="288" cy="304" r="14" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            '<circle cx="220" cy="299" r="4" fill="#fff"/><circle cx="284" cy="299" r="4" fill="#fff"/>',
        ]
    elif dex == 46:  # Paras: orange crab-bug + twin red-and-yellow spotted mushrooms + cream pincers
        s += [
            f'<path d="M150,236 C150,152 246,152 246,236 Z" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M266,236 C266,152 362,152 362,236 Z" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="198" cy="196" r="14" fill="{c3}"/><circle cx="314" cy="196" r="14" fill="{c3}"/>',
            f'<polygon points="154,328 104,358 144,382 184,354" fill="{eye}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="358,328 408,358 368,382 328,354" fill="{eye}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="308" rx="108" ry="74" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="216" cy="298" r="22" fill="#ffffff" stroke="{S}" stroke-width="6"/><circle cx="216" cy="298" r="8" fill="{S}"/>',
            f'<circle cx="296" cy="298" r="22" fill="#ffffff" stroke="{S}" stroke-width="6"/><circle cx="296" cy="298" r="8" fill="{S}"/>',
        ]
    elif dex == 47:  # Parasect: giant scarlet spotted mushroom dome + orange claws + eerie pearl eyes
        s += [
            f'<path d="M114,270 C114,100 398,100 398,270 Z" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="188" cy="196" r="22" fill="{c3}"/><circle cx="268" cy="156" r="26" fill="{c3}"/><circle cx="332" cy="212" r="20" fill="{c3}"/>',
            f'<polygon points="154,326 94,368 144,394 192,356" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="358,326 418,368 368,394 320,356" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="322" rx="102" ry="68" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="218" cy="316" r="22" fill="{eye}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="294" cy="316" r="22" fill="{eye}" stroke="{S}" stroke-width="6"/>',
        ]
    elif dex == 48:  # Venonat: spiky deep-plum fur star-orb + HUGE faceted crimson/cyan radar eyes + pale antennae
        s += [
            f'<line x1="224" y1="162" x2="188" y2="90" stroke="{c3}" stroke-width="12" stroke-linecap="round"/>',
            f'<line x1="288" y1="162" x2="324" y2="90" stroke="{c3}" stroke-width="12" stroke-linecap="round"/>',
            f'<polygon points="256,144 294,172 344,162 350,214 390,256 356,298 364,348 312,354 276,390 236,390 200,354 148,348 156,298 122,256 162,214 168,162 218,172" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<circle cx="214" cy="256" r="34" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="298" cy="256" r="34" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<line x1="184" y1="256" x2="244" y2="256" stroke="{S}" stroke-width="4" opacity="0.45"/>',
            f'<line x1="268" y1="256" x2="328" y2="256" stroke="{S}" stroke-width="4" opacity="0.45"/>',
            f'<circle cx="204" cy="244" r="8" fill="{eye}"/><circle cx="288" cy="244" r="8" fill="{eye}"/>',
            f'<polygon points="244,316 256,336 268,316" fill="{c3}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
        ]
    elif dex == 49:  # Venomoth: sleek lavender moth + pointed geometric wings with dark chevrons + triple head crest
        s += [
            f'<polygon points="244,244 74,142 108,292 224,296" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="268,244 438,142 404,292 288,296" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="234,296 128,308 164,390 240,342" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="278,296 384,308 348,390 272,342" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M126,204 L182,226 L138,256 M386,204 L330,226 L374,256" fill="none" stroke="{c3}" stroke-width="9" stroke-linecap="round"/>',
            f'<polygon points="222,164 234,114 256,144 278,114 290,164" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="272" rx="46" ry="86" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<line x1="214" y1="292" x2="298" y2="292" stroke="{c3}" stroke-width="9"/><line x1="220" y1="322" x2="292" y2="322" stroke="{c3}" stroke-width="9"/>',
            f'<circle cx="236" cy="212" r="14" fill="{eye}" stroke="{S}" stroke-width="5"/><circle cx="276" cy="212" r="14" fill="{eye}" stroke="{S}" stroke-width="5"/>',
        ]
    else:  # 50 Diglett: REIMAGINED geometric-crystal earth spirit peeking from faceted rock slabs (NOT literal Diglett!)
        s += [
            f'<polygon points="108,390 156,336 226,350 256,328 294,348 362,334 404,390 364,418 148,418" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="156,336 206,368 176,412 126,396" fill="{eye}" opacity="0.55"/>',
            f'<polygon points="362,334 316,368 344,412 388,396" fill="{eye}" opacity="0.55"/>',
            f'<polygon points="178,358 186,202 256,154 326,202 334,358" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="256,154 326,202 334,358 256,358" fill="{eye}" opacity="0.32"/>',
            f'<polygon points="256,256 292,276 256,296 220,276" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="214,218 232,218 230,248 216,248" fill="{S}"/>',
            f'<polygon points="280,218 298,218 296,248 282,248" fill="{S}"/>',
            '<circle cx="222" cy="226" r="4" fill="#fff"/><circle cx="288" cy="226" r="4" fill="#fff"/>',
        ]

    return s


# Dynamically load modular batch packs from scripts/v4_batches/batch_*.py
# AND high-craft v4.3+ upgrade packs from scripts/v4_batches/v43_*.py
_EXTRA_BODY_BUILDERS: List[Tuple[int, int, Callable[[int, str, str, str, str], List[str]]]] = []
_V43_BODY_BUILDERS: List[Callable[[int, str, str, str, str], Optional[List[str]]]] = []
_V43_FORM_BUILDERS: List[Callable[[str, str, str, str, str, bool], Optional[List[str]]]] = []


def _load_modular_batches() -> None:
    batches_dir = Path(__file__).resolve().parent / "v4_batches"
    if not batches_dir.is_dir():
        return
    import sys
    scripts_dir = str(Path(__file__).resolve().parent)
    if scripts_dir not in sys.path:
        sys.path.insert(0, scripts_dir)
    for py in sorted(batches_dir.glob("batch_*.py")):
        m = re.match(r"batch_(\d+)_(\d+)$", py.stem)
        if not m:
            continue
        lo, hi = int(m.group(1)), int(m.group(2))
        mod = importlib.import_module(f"v4_batches.{py.stem}")
        for attr_name in dir(mod):
            if attr_name.startswith("SPECIES_BATCH_"):
                SPECIES_BATCH_1.update(getattr(mod, attr_name))
            elif attr_name.startswith("REGIONAL_OVERRIDES_"):
                REGIONAL_FORM_OVERRIDES.update(getattr(mod, attr_name))
            elif attr_name.startswith("build_body_"):
                _EXTRA_BODY_BUILDERS.append((lo, hi, getattr(mod, attr_name)))

    # Load v4.3+ curated quality upgrades (always take priority over legacy batch stubs)
    for py in sorted(batches_dir.glob("v43_*.py")):
        mod = importlib.import_module(f"v4_batches.{py.stem}")
        for attr_name in dir(mod):
            if attr_name.startswith("V43_PALETTE_OVERRIDES"):
                for dex_k, ov_pal in getattr(mod, attr_name).items():
                    if dex_k in SPECIES_BATCH_1:
                        SPECIES_BATCH_1[dex_k] = {**SPECIES_BATCH_1[dex_k], **ov_pal}
            elif attr_name.startswith("V43_FORM_OVERRIDES"):
                REGIONAL_FORM_OVERRIDES.update(getattr(mod, attr_name))
            elif attr_name.startswith("build_v43_") and attr_name.endswith("_body"):
                _V43_BODY_BUILDERS.append(getattr(mod, attr_name))
            elif attr_name.startswith("build_v43_") and attr_name.endswith("_form"):
                _V43_FORM_BUILDERS.append(getattr(mod, attr_name))


_load_modular_batches()


def build_species_body_svg_all(dex: int, uid: str, c1: str, c2: str, c3: str, eye: str) -> List[str]:
    for fn in _V43_BODY_BUILDERS:
        res = fn(dex, c1, c2, c3, eye)
        if res:
            return res
    if dex <= 50:
        return build_species_body_svg(dex, uid, c1, c2, c3, eye)
    for lo, hi, fn in _EXTRA_BODY_BUILDERS:
        if lo <= dex <= hi:
            return fn(dex, c1, c2, c3, eye)
    return []


def _load_pokeapi_id_maps() -> Tuple[Dict[str, int], Dict[str, int]]:
    form_map: Dict[str, int] = {}
    mega_giga_map: Dict[str, int] = {}
    if FORMS_TS.exists():
        txt = FORMS_TS.read_text(encoding="utf-8")
        for m in re.finditer(r"'(f-[^']+)'\s*:\s*'(\d+)'", txt):
            form_map[m.group(1)] = int(m.group(2))
    mg_ts = REPO_ROOT / "src" / "data" / "megaGigaDex.ts"
    if mg_ts.exists():
        txt = mg_ts.read_text(encoding="utf-8")
        for m in re.finditer(r"id:\s*'([mg]-[^']+)'[^}]*?pokeApiSpriteId:\s*(\d+)", txt):
            mega_giga_map[m.group(1)] = int(m.group(2))
    return form_map, mega_giga_map


_FORM_POKEAPI_IDS, _MEGA_GIGA_POKEAPI_IDS = _load_pokeapi_id_maps()

try:
    from v4_batches.authentic_palette_resolver import resolve_authentic_pair as _resolve_authentic_pair
except Exception:
    def _resolve_authentic_pair(pokeapi_id, fallback_np, fallback_sp):
        return fallback_np, fallback_sp


def render_svg(
    dex: int,
    spec: dict,
    shiny: bool,
    uid: str,
    label_text: str,
    palette_override: Optional[Tuple[str, str, str, str, str]] = None,
    extra_overlay_svg: str = "",
    form_id: Optional[str] = None,
) -> str:
    if palette_override is not None:
        # Preserve explicit bespoke palettes for Vivillon, Alcremie, Magearna Original (Ultra Ball shiny), Unown, and curated v4.3 forms
        if form_id and form_id in _FORM_POKEAPI_IDS and not form_id.startswith(("f-666-", "f-869-", "f-801-", "f-201-")) and not REGIONAL_FORM_OVERRIDES.get(form_id, {}).get("curated"):
            ov_full = REGIONAL_FORM_OVERRIDES.get(form_id, {})
            np_fb = ov_full.get("np", spec["np"])
            sp_fb = ov_full.get("sp", spec["sp"])
            np_auth, sp_auth = _resolve_authentic_pair(_FORM_POKEAPI_IDS[form_id], np_fb, sp_fb)
            pal = sp_auth if shiny else np_auth
        else:
            pal = palette_override
    else:
        if spec.get("curated") and not form_id:
            pal = spec["sp"] if shiny else spec["np"]
        elif form_id and form_id in _FORM_POKEAPI_IDS and not form_id.startswith(("f-666-", "f-869-", "f-801-", "f-201-")):
            np_auth, sp_auth = _resolve_authentic_pair(_FORM_POKEAPI_IDS[form_id], spec["np"], spec["sp"])
            pal = sp_auth if shiny else np_auth
        else:
            np_auth, sp_auth = _resolve_authentic_pair(dex, spec["np"], spec["sp"])
            pal = sp_auth if shiny else np_auth
    bg, c1, c2, c3, eye = pal
    sc = spec["sc"]

    shapes = None
    if form_id:
        for fn in _V43_FORM_BUILDERS:
            res = fn(form_id, c1, c2, c3, eye, shiny)
            if res:
                shapes = res
                break
        if shapes is None:
            try:
                from v4_batches.form_silhouettes import build_form_silhouette
                shapes = build_form_silhouette(form_id, c1, c2, c3, eye, shiny=shiny)
            except Exception:
                shapes = None
    if shapes is None:
        shapes = build_species_body_svg_all(dex, uid, c1, c2, c3, eye)
    else:
        shapes = list(shapes)
    if extra_overlay_svg:
        shapes.append(extra_overlay_svg)

    sparkle = (
        '<g fill="#fde047" opacity="0.92">'
        '<polygon points="424,78 432,98 452,106 432,114 424,134 416,114 396,106 416,98"/>'
        '<polygon points="94,112 99,124 111,129 99,134 94,146 89,134 77,129 89,124"/>'
        '</g>'
        if shiny
        else ""
    )

    safe_aria = label_text.replace('"', "'").replace("&", "y")
    body_svg = "\n    ".join(shapes)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512" '
        f'role="img" aria-label="{safe_aria}">\n'
        f'  <defs>\n'
        f'    <radialGradient id="{uid}_bg" cx="50%" cy="42%" r="55%">\n'
        f'      <stop offset="0%" stop-color="{bg}" stop-opacity="0.95"/>\n'
        f'      <stop offset="100%" stop-color="{bg}" stop-opacity="0.0"/>\n'
        f'    </radialGradient>\n'
        f'  </defs>\n'
        f'  <circle cx="256" cy="264" r="220" fill="url(#{uid}_bg)"/>\n'
        f'  <ellipse cx="256" cy="424" rx="124" ry="22" fill="#000000" opacity="0.28"/>\n'
        f'  <g transform="translate(256 264) scale({sc:.2f}) translate(-256 -264)">\n'
        f'    {body_svg}\n'
        f'  </g>\n'
        f'  {sparkle}\n'
        f'</svg>\n'
    )


def load_forms_in_range(start: int, end: int) -> List[dict]:
    src = FORMS_TS.read_text(encoding="utf-8")
    m = re.search(r"const RAW_FORM_GROUPS: RawFormGroup\[\] = (\[.*?\]);", src, re.S)
    if not m:
        return []
    groups = json.loads(m.group(1))
    out: List[dict] = []
    for g in groups:
        dex = int(g["d"])
        if not (start <= dex <= end):
            continue
        native_region = (
            "kanto" if dex <= 151 else
            "johto" if dex <= 251 else
            "hoenn" if dex <= 386 else
            "sinnoh" if dex <= 493 else
            "teselia" if dex <= 649 else
            "kalos" if dex <= 721 else
            "alola" if dex <= 809 else
            "galar" if dex <= 905 else
            "paldea"
        )
        for v in g["v"]:
            out.append({"dexId": dex, "pokemonName": g["p"], "formId": v["id"], "label": v["l"]})

    # Include all 28 Unown letters (#201)
    if start <= 201 <= end:
        mu = re.search(r"const RAW_UNOWN = (\[.*?\]);", src, re.S)
        if mu:
            for u in json.loads(mu.group(1)):
                out.append({
                    "dexId": 201,
                    "pokemonName": "Unown",
                    "formId": f"f-201-{u['id']}",
                    "label": f"Unown {u['label']}",
                })

    # Include all 20 Vivillon patterns (#666)
    if start <= 666 <= end and VIVILLON_TS.exists():
        vsrc = VIVILLON_TS.read_text(encoding="utf-8")
        for pid, pname in re.findall(r"id:\s*'([^']+)'[^\}]{0,120}name:\s*'([^']+)'", vsrc):
            out.append({
                "dexId": 666,
                "pokemonName": "Vivillon",
                "formId": f"f-666-{pid}",
                "label": pname,
            })

    # Include Magearna (#801) forms
    if start <= 801 <= end:
        out.append({"dexId": 801, "pokemonName": "Magearna", "formId": "f-801-normal", "label": "Forma Normal"})
        out.append({"dexId": 801, "pokemonName": "Magearna", "formId": "f-801-vetusto", "label": "Color Vetusto"})

    # Include all 63 Alcremie (#869) Cream x Sweet combinations
    if start <= 869 <= end:
        creams = [
            ("vainilla", "Crema Vainilla"), ("rosa", "Crema Rosa"), ("te", "Crema Té"),
            ("menta", "Crema Menta"), ("limon", "Crema Limón"), ("salada", "Crema Salada"),
            ("mezcla-rosa", "Mezcla Rosa"), ("mezcla-caramelo", "Mezcla Caramelo"),
            ("tres-sabores", "Mezcla Tres Sabores"),
        ]
        sweets = [
            ("fresa", "Fresa"), ("baya", "Baya"), ("corazon", "Corazón"),
            ("estrella", "Estrella"), ("trebol", "Trébol"), ("flor", "Flor"), ("lazo", "Lazo"),
        ]
        for cs, cl in creams:
            for ss, sl in sweets:
                out.append({
                    "dexId": 869,
                    "pokemonName": "Alcremie",
                    "formId": f"f-869-{cs}-{ss}",
                    "label": f"{cl} ({sl})",
                })

    return out


def load_costumes_in_range(start: int, end: int) -> List[dict]:
    src = COSTUMES_TS.read_text(encoding="utf-8")
    out: List[dict] = []
    seen_ids = set()

    m = re.search(r"const RAW_COSTUMES: RawCostume\[\] = (\[.*?\]);", src, re.S)
    if m:
        for c in json.loads(m.group(1)):
            dex = int(c["d"])
            cid = c["id"]
            if start <= dex <= end and cid not in seen_ids:
                seen_ids.add(cid)
                out.append({
                    "dexId": dex,
                    "pokemonName": c["p"],
                    "costumeId": cid,
                    "costumeName": c["c"],
                    "eventName": c.get("e", ""),
                })

    # Also load manually appended CostumeItem arrays (e.g. WINTER_2026_COSTUMES)
    for block in re.finditer(
        r"\{\s*id:\s*'([^']+)'\s*,\s*dexId:\s*(\d+)\s*,\s*pokemonName:\s*'([^']+)'\s*,\s*costumeName:\s*'([^']+)'\s*,\s*eventHint:\s*'([^']+)'",
        src,
        re.S,
    ):
        cid, dex_s, pname, cname, ev = block.groups()
        dex = int(dex_s)
        if start <= dex <= end and cid not in seen_ids:
            seen_ids.add(cid)
            out.append({
                "dexId": dex,
                "pokemonName": pname,
                "costumeId": cid,
                "costumeName": cname,
                "eventName": ev,
            })
    return out


def _detect_regional_form_for_costume(dex: int, costume_id: str, pokemon_name: str) -> Optional[str]:
    low = f"{costume_id} {pokemon_name}".lower()
    if "paldea" in low:
        return f"f-{dex}-paldea"
    if "galar" in low:
        return f"f-{dex}-galar"
    if "alola" in low:
        return f"f-{dex}-alola"
    if "hisui" in low:
        return f"f-{dex}-hisui"
    return None


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--start", type=int, default=1)
    parser.add_argument("--end", type=int, default=50)
    args = parser.parse_args()

    SVG_DIR.mkdir(parents=True, exist_ok=True)
    FORMS_DIR.mkdir(parents=True, exist_ok=True)
    COSTUMES_DIR.mkdir(parents=True, exist_ok=True)
    MEGAS_DIR.mkdir(parents=True, exist_ok=True)
    GIGAMAX_DIR.mkdir(parents=True, exist_ok=True)
    SPECIAL_DIR.mkdir(parents=True, exist_ok=True)
    TRAINERS_DIR.mkdir(parents=True, exist_ok=True)

    base_entries: List[dict] = []
    form_entries: List[dict] = []
    costume_entries: List[dict] = []
    mega_entries: List[dict] = []
    gigamax_entries: List[dict] = []
    special_entries: List[dict] = []
    trainer_entries: List[dict] = []
    total_files = 0

    for dex in range(args.start, args.end + 1):
        spec = SPECIES_BATCH_1.get(dex)
        if not spec:
            continue
        for shiny in (False, True):
            variant = "shiny" if shiny else "normal"
            uid = f"p{dex:04d}_{'s' if shiny else 'n'}"
            svg = render_svg(
                dex,
                spec,
                shiny=shiny,
                uid=uid,
                label_text=f"#{dex:03d} {spec['n']}{' Shiny' if shiny else ''}",
            )
            ET.fromstring(svg)
            (SVG_DIR / f"{dex:04d}-{variant}.svg").write_text(svg, encoding="utf-8")
            total_files += 1
        base_entries.append(
            {
                "dexId": dex,
                "name": spec["n"],
                "style": "bespoke_geometric_v2",
                "normal": f"svg/{dex:04d}-normal.svg",
                "shiny": f"svg/{dex:04d}-shiny.svg",
            }
        )

    for f in load_forms_in_range(args.start, args.end):
        dex = f["dexId"]
        spec = SPECIES_BATCH_1.get(dex)
        if not spec:
            continue
        fid = f["formId"]
        ov = REGIONAL_FORM_OVERRIDES.get(fid, {})
        for shiny in (False, True):
            variant = "shiny" if shiny else "normal"
            pal = ov.get("sp" if shiny else "np")
            uid = f"f_{fid.replace('-', '_')}_{'s' if shiny else 'n'}"
            svg = render_svg(
                dex,
                spec,
                shiny=shiny,
                uid=uid,
                label_text=f"#{dex:03d} {f['pokemonName']} ({f['label']}){' Shiny' if shiny else ''}",
                palette_override=pal,
                extra_overlay_svg=ov.get("extra_svg", ""),
                form_id=fid,
            )
            ET.fromstring(svg)
            (FORMS_DIR / f"{fid}-{variant}.svg").write_text(svg, encoding="utf-8")
            total_files += 1
        form_entries.append(
            {
                "dexId": dex,
                "formId": fid,
                "name": f["pokemonName"],
                "formLabel": f["label"],
                "normal": f"forms/{fid}-normal.svg",
                "shiny": f"forms/{fid}-shiny.svg",
            }
        )

    for c in load_costumes_in_range(args.start, args.end):
        dex = c["dexId"]
        spec = SPECIES_BATCH_1.get(dex)
        if not spec:
            continue
        cid = c["costumeId"]
        overlay = build_costume_overlay_svg(cid, c["costumeName"], c["eventName"])
        reg_fid = _detect_regional_form_for_costume(dex, cid, c["pokemonName"])
        reg_ov = REGIONAL_FORM_OVERRIDES.get(reg_fid, {}) if reg_fid else {}
        for shiny in (False, True):
            variant = "shiny" if shiny else "normal"
            uid = f"c_{cid.replace('-', '_')}_{'s' if shiny else 'n'}"
            reg_pal = reg_ov.get("sp" if shiny else "np") if reg_ov else None
            reg_extra = reg_ov.get("extra_svg", "") if reg_ov else ""
            svg = render_svg(
                dex,
                spec,
                shiny=shiny,
                uid=uid,
                label_text=f"#{dex:03d} {c['pokemonName']} - {c['costumeName']}{' Shiny' if shiny else ''}",
                palette_override=reg_pal,
                extra_overlay_svg=f"{reg_extra}{overlay}",
                form_id=reg_fid,
            )
            ET.fromstring(svg)
            (COSTUMES_DIR / f"{cid}-{variant}.svg").write_text(svg, encoding="utf-8")
            total_files += 1
        costume_entries.append(
            {
                "dexId": dex,
                "costumeId": cid,
                "name": c["pokemonName"],
                "costumeName": c["costumeName"],
                "eventName": c["eventName"],
                "normal": f"costumes/{cid}-normal.svg",
                "shiny": f"costumes/{cid}-shiny.svg",
            }
        )

    # Generate Mega Evolutions, Primal Reversions, Gigantamax & Special Battle Forms
    try:
        from v4_batches.special_forms_mega_gmax import (
            MEGA_FORMS, GIGAMAX_FORMS, SPECIAL_FORMS,
            build_mega_body, build_gigamax_body, build_special_body,
        )
        for catalog, target_dir, rel_dir, out_list, builder in (
            (MEGA_FORMS, MEGAS_DIR, "megas", mega_entries, build_mega_body),
            (GIGAMAX_FORMS, GIGAMAX_DIR, "gigamax", gigamax_entries, build_gigamax_body),
            (SPECIAL_FORMS, SPECIAL_DIR, "special", special_entries, build_special_body),
        ):
            for sid, (dex, label, npal, spal, arch) in catalog.items():
                if not (args.start <= dex <= args.end):
                    continue
                pid_for_pal = _MEGA_GIGA_POKEAPI_IDS.get(sid)
                if pid_for_pal and sid != "m-801-mega-vetusto":
                    np_auth, sp_auth = _resolve_authentic_pair(pid_for_pal, npal, spal)
                else:
                    np_auth, sp_auth = npal, spal
                for shiny in (False, True):
                    variant = "shiny" if shiny else "normal"
                    bg, c1, c2, c3, eye = sp_auth if shiny else np_auth
                    uid = f"{sid.replace('-', '_')}_{'s' if shiny else 'n'}"
                    base_shapes = build_species_body_svg_all(dex, uid, c1, c2, c3, eye)
                    shapes = builder(arch, c1, c2, c3, eye, sid=sid, dex=dex, base_shapes=base_shapes)
                    sparkle = (
                        '<g fill="#fde047" opacity="0.92">'
                        '<polygon points="424,78 432,98 452,106 432,114 424,134 416,114 396,106 416,98"/>'
                        '<polygon points="94,112 99,124 111,129 99,134 94,146 89,134 77,129 89,124"/>'
                        '</g>'
                        if shiny
                        else ""
                    )
                    safe_aria = f"#{dex:03d} {label}{' Shiny' if shiny else ''}".replace('"', "'").replace("&", "y")
                    body_svg = "\n    ".join(shapes)
                    svg = (
                        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512" '
                        f'role="img" aria-label="{safe_aria}">\n'
                        f'  <defs>\n'
                        f'    <radialGradient id="{uid}_bg" cx="50%" cy="42%" r="55%">\n'
                        f'      <stop offset="0%" stop-color="{bg}" stop-opacity="0.95"/>\n'
                        f'      <stop offset="100%" stop-color="{bg}" stop-opacity="0.0"/>\n'
                        f'    </radialGradient>\n'
                        f'  </defs>\n'
                        f'  <circle cx="256" cy="264" r="220" fill="url(#{uid}_bg)"/>\n'
                        f'  <ellipse cx="256" cy="424" rx="124" ry="22" fill="#000000" opacity="0.28"/>\n'
                        f'  <g>\n    {body_svg}\n  </g>\n'
                        f'  {sparkle}\n'
                        f'</svg>\n'
                    )
                    ET.fromstring(svg)
                    (target_dir / f"{sid}-{variant}.svg").write_text(svg, encoding="utf-8")
                    total_files += 1
                out_list.append({
                    "dexId": dex,
                    "formId": sid,
                    "name": label,
                    "normal": f"{rel_dir}/{sid}-normal.svg",
                    "shiny": f"{rel_dir}/{sid}-shiny.svg",
                })
    except Exception as exc:
        print(f"[v4-sprites] Warning loading mega/gmax pack: {exc}")

    # Generate all 57 original copyright-free Trainer Avatar SVGs
    try:
        from v4_batches.trainer_avatars_v4 import TRAINER_AVATAR_SPECS, render_trainer_svg
        for slug in sorted(TRAINER_AVATAR_SPECS):
            svg = render_trainer_svg(slug)
            ET.fromstring(svg)
            (TRAINERS_DIR / f"{slug}.svg").write_text(svg, encoding="utf-8")
            total_files += 1
            trainer_entries.append({"id": f"trainer:{slug}", "slug": slug, "file": f"trainers/{slug}.svg"})
    except Exception as exc:
        print(f"[v4-sprites] Warning loading trainer avatars pack: {exc}")

    manifest = {
        "schemaVersion": 4,
        "artStyle": "bespoke_geometric_v2_3plus_colors",
        "targetRelease": "4.0.0",
        "appliedToApp": False,
        "updatedAt": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "completedSpeciesCount": len(base_entries),
        "totalTargetSpecies": 1025,
        "completedFormsCount": len(form_entries),
        "completedCostumesAndClonesCount": len(costume_entries),
        "completedMegasAndPrimalsCount": len(mega_entries),
        "completedGigamaxCount": len(gigamax_entries),
        "completedSpecialBattleFormsCount": len(special_entries),
        "completedTrainerAvatarsCount": len(trainer_entries),
        "totalSvgFiles": total_files,
        "nextStartDexId": args.end + 1,
        "base": base_entries,
        "forms": form_entries,
        "costumes": costume_entries,
        "megas": mega_entries,
        "gigamax": gigamax_entries,
        "special": special_entries,
        "trainers": trainer_entries,
    }
    MANIFEST_PATH.write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    print(
        f"[v4-sprites] OK (v2 bespoke) — {len(base_entries)} base species, {len(form_entries)} forms, "
        f"{len(costume_entries)} costumes/clones, {len(mega_entries)} megas/primals, "
        f"{len(gigamax_entries)} gigamax, {len(special_entries)} special battle forms, "
        f"{len(trainer_entries)} trainer avatars ({total_files} validated SVGs total)."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
