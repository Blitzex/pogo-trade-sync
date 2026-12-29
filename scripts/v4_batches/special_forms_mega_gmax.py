"""Bespoke stylized-geometric SVG generators for all Mega Evolutions, Primal Reversions, Gigantamax & Special Battle Forms."""
from __future__ import annotations
from typing import Dict, List, Tuple
from v4_batches.svg_primitives import (
    OUTLINE,
    cel_highlight,
    cel_shadow,
    cute_eyes,
    fierce_eyes,
    dot_eyes,
)

S = OUTLINE

# ---------------------------------------------------------------------------
# 1. ALL 52 MEGA EVOLUTIONS & PRIMAL REVERSIONS (Normal + Shiny palettes)
# ---------------------------------------------------------------------------
# Format: id -> (dexId, label, normal_pal, shiny_pal, arch_tag)
MEGA_FORMS: Dict[str, Tuple[int, str, Tuple[str,str,str,str,str], Tuple[str,str,str,str,str], str]] = {
    "m-003-mega":      (3,   "Mega Venusaur",       ("#163830","#399d99","#e11d48","#22c55e","#facc15"), ("#24381c","#6bc45e","#facc15","#4ade80","#fef08a"), "bloom"),
    "m-006-mega-x":    (6,   "Mega Charizard X",    ("#142238","#1e293b","#38bdf8","#0ea5e9","#ef4444"), ("#163834","#0f766e","#38bdf8","#ef4444","#facc15"), "dragon_flame"),
    "m-006-mega-y":    (6,   "Mega Charizard Y",    ("#3d2014","#ea580c","#fde68a","#0d9488","#facc15"), ("#1f202c","#334155","#fde68a","#dc2626","#facc15"), "dragon_wing"),
    "m-009-mega":      (9,   "Mega Blastoise",      ("#162845","#2563eb","#92400e","#e2e8f0","#ef4444"), ("#2b1c45","#7e22ce","#15803d","#e2e8f0","#ef4444"), "cannon"),
    "m-015-mega":      (15,  "Mega Beedrill",       ("#382e14","#facc15","#1e293b","#bae6fd","#ef4444"), ("#1f3a23","#84cc16","#1e293b","#dcfce7","#38bdf8"), "lancer"),
    "m-018-mega":      (18,  "Mega Pidgeot",        ("#382419","#c48a54","#dc2626","#38bdf8","#facc15"), ("#3b3316","#eab308","#ef4444","#38bdf8","#fde047"), "raptor"),
    "m-026-mega-x":    (26,  "Mega Raichu X",       ("#3d2714","#f97316","#facc15","#1e293b","#38bdf8"), ("#3d1e14","#ea580c","#fde047","#1e293b","#38bdf8"), "volt"),
    "m-026-mega-y":    (26,  "Mega Raichu Y",       ("#3a3014","#facc15","#fef3c7","#f97316","#38bdf8"), ("#3d2414","#f59e0b","#fef9c3","#ef4444","#38bdf8"), "volt"),
    "m-065-mega":      (65,  "Mega Alakazam",       ("#3a3014","#facc15","#f8fafc","#94a3b8","#ef4444"), ("#352040","#facc15","#ec4899","#f8fafc","#ef4444"), "psychic_orb"),
    "m-080-mega":      (80,  "Mega Slowbro",        ("#3d2232","#cbd5e1","#f472b6","#fef3c7","#1e293b"), ("#2b1e40","#cbd5e1","#a855f7","#fef3c7","#1e293b"), "shell_spiral"),
    "m-094-mega":      (94,  "Mega Gengar",         ("#2b1a40","#6b21a8","#ec4899","#facc15","#ef4444"), ("#2a2c38","#f8fafc","#f472b6","#facc15","#ef4444"), "phantom"),
    "m-115-mega":      (115, "Mega Kangaskhan",     ("#33261c","#a8794b","#fef3c7","#a855f7","#1e293b"), ("#282e24","#84a942","#fef3c7","#a855f7","#1e293b"), "duo"),
    "m-127-mega":      (127, "Mega Pinsir",         ("#36281c","#a8794b","#f8fafc","#facc15","#ef4444"), ("#26243d","#6366f1","#f8fafc","#facc15","#ef4444"), "winged_horn"),
    "m-130-mega":      (130, "Mega Gyarados",       ("#162845","#2563eb","#dc2626","#fef3c7","#facc15"), ("#3d181c","#dc2626","#facc15","#fef3c7","#ef4444"), "leviathan"),
    "m-142-mega":      (142, "Mega Aerodactyl",     ("#282436","#94a3b8","#1e293b","#a855f7","#facc15"), ("#33203d","#c084fc","#1e293b","#38bdf8","#facc15"), "dragon_wing"),
    "m-150-mega-x":    (150, "Mega Mewtwo X",       ("#2b1e40","#e2e8f0","#a855f7","#7e22ce","#38bdf8"), ("#1c3824","#e2e8f0","#4ade80","#16a34a","#38bdf8"), "brawler"),
    "m-150-mega-y":    (150, "Mega Mewtwo Y",       ("#2e1e40","#f1f5f9","#a855f7","#c084fc","#dc2626"), ("#1c3824","#f1f5f9","#4ade80","#86efac","#dc2626"), "psychic_orb"),
    "m-181-mega":      (181, "Mega Ampharos",       ("#3a3014","#facc15","#f8fafc","#dc2626","#1e293b"), ("#3d2034","#f472b6","#f8fafc","#38bdf8","#1e293b"), "volt"),
    "m-208-mega":      (208, "Mega Steelix",        ("#242936","#94a3b8","#38bdf8","#22c55e","#ef4444"), ("#3a3014","#eab308","#38bdf8","#22c55e","#ef4444"), "crystal_ring"),
    "m-212-mega":      (212, "Mega Scizor",         ("#3d181c","#dc2626","#1e293b","#cbd5e1","#facc15"), ("#1f381c","#4ade80","#1e293b","#cbd5e1","#facc15"), "claw_mech"),
    "m-214-mega":      (214, "Mega Heracross",      ("#162845","#2563eb","#facc15","#dc2626","#f8fafc"), ("#3d2034","#ec4899","#facc15","#dc2626","#f8fafc"), "winged_horn"),
    "m-229-mega":      (229, "Mega Houndoom",       ("#241a22","#1e293b","#dc2626","#f8fafc","#f97316"), ("#182640","#1e3a8a","#f97316","#f8fafc","#dc2626"), "horned_beast"),
    "m-248-mega":      (248, "Mega Tyranitar",      ("#1c3820","#4ade80","#dc2626","#1e293b","#facc15"), ("#332e1c","#d4a359","#dc2626","#7e22ce","#facc15"), "kaiju"),
    "m-254-mega":      (254, "Mega Sceptile",       ("#1c3820","#22c55e","#dc2626","#facc15","#1e293b"), ("#163834","#14b8a6","#dc2626","#facc15","#1e293b"), "blade_tail"),
    "m-257-mega":      (257, "Mega Blaziken",       ("#3d1c18","#dc2626","#f97316","#facc15","#1e293b"), ("#3d181c","#b91c1c","#facc15","#f97316","#1e293b"), "brawler"),
    "m-260-mega":      (260, "Mega Swampert",       ("#162a45","#2563eb","#f97316","#cbd5e1","#1e293b"), ("#2e1e40","#a855f7","#f97316","#cbd5e1","#1e293b"), "brawler"),
    "m-282-mega":      (282, "Mega Gardevoir",      ("#1c3824","#f8fafc","#4ade80","#dc2626","#1e293b"), ("#1b1d29","#1e293b","#38bdf8","#f97316","#f8fafc"), "gown"),
    "m-302-mega":      (302, "Mega Sableye",        ("#2b1e40","#7e22ce","#dc2626","#ef4444","#38bdf8"), ("#3a3014","#eab308","#22c55e","#dc2626","#38bdf8"), "gem_shield"),
    "m-303-mega":      (303, "Mega Mawile",         ("#2b1c2e","#1e293b","#ec4899","#facc15","#dc2626"), ("#33203d","#7e22ce","#f472b6","#facc15","#dc2626"), "twin_jaw"),
    "m-306-mega":      (306, "Mega Aggron",         ("#242934","#cbd5e1","#475569","#38bdf8","#1e293b"), ("#163834","#cbd5e1","#0f766e","#dc2626","#1e293b"), "kaiju"),
    "m-308-mega":      (308, "Mega Medicham",       ("#3d2032","#f472b6","#f8fafc","#facc15","#1e293b"), ("#162c45","#38bdf8","#f8fafc","#facc15","#1e293b"), "psychic_orb"),
    "m-310-mega":      (310, "Mega Manectric",      ("#162a45","#facc15","#2563eb","#fde047","#dc2626"), ("#24242c","#facc15","#1e293b","#fde047","#dc2626"), "volt"),
    "m-319-mega":      (319, "Mega Sharpedo",       ("#162845","#1d4ed8","#facc15","#f8fafc","#dc2626"), ("#2e1c40","#9333ea","#facc15","#f8fafc","#dc2626"), "leviathan"),
    "m-323-mega":      (323, "Mega Camerupt",       ("#3d2016","#dc2626","#475569","#f97316","#facc15"), ("#1e2029","#1e293b","#475569","#f97316","#facc15"), "volcano"),
    "m-334-mega":      (334, "Mega Altaria",        ("#162f45","#f8fafc","#38bdf8","#facc15","#1e293b"), ("#3a3114","#f8fafc","#facc15","#fde047","#1e293b"), "cloud_bird"),
    "m-354-mega":      (354, "Mega Banette",        ("#20202e","#334155","#facc15","#ec4899","#f8fafc"), ("#182640","#1e3a8a","#facc15","#ec4899","#f8fafc"), "phantom"),
    "m-359-mega":      (359, "Mega Absol",          ("#262936","#f8fafc","#1e293b","#dc2626","#cbd5e1"), ("#3d2024","#f8fafc","#dc2626","#f97316","#fecaca"), "angel_beast"),
    "m-362-mega":      (362, "Mega Glalie",         ("#222838","#cbd5e1","#1e293b","#38bdf8","#f8fafc"), ("#262433","#cbd5e1","#1e293b","#dc2626","#f8fafc"), "twin_jaw"),
    "m-373-mega":      (373, "Mega Salamence",      ("#162a45","#dc2626","#2563eb","#f8fafc","#facc15"), ("#1d3a20","#f97316","#22c55e","#f8fafc","#facc15"), "crescent_jet"),
    "m-376-mega":      (376, "Mega Metagross",      ("#162845","#2563eb","#e2e8f0","#dc2626","#facc15"), ("#2a2d36","#e2e8f0","#facc15","#dc2626","#94a3b8"), "claw_mech"),
    "m-380-mega":      (380, "Mega Latias",         ("#2e1e40","#a855f7","#f8fafc","#facc15","#ef4444"), ("#223820","#84cc16","#f8fafc","#facc15","#ef4444"), "crescent_jet"),
    "m-381-mega":      (381, "Mega Latios",         ("#2b1e40","#9333ea","#f8fafc","#dc2626","#38bdf8"), ("#163834","#14b8a6","#f8fafc","#facc15","#38bdf8"), "crescent_jet"),
    "m-382-primal":    (382, "Kyogre Primigenio",   ("#142445","#1d4ed8","#38bdf8","#f8fafc","#facc15"), ("#1b1d29","#1e293b","#38bdf8","#facc15","#ef4444"), "primal_alpha"),
    "m-383-primal":    (383, "Groudon Primigenio",  ("#3d1818","#dc2626","#f97316","#facc15","#1e293b"), ("#1b1d26","#1e293b","#f97316","#facc15","#ef4444"), "primal_omega"),
    "m-384-mega":      (384, "Mega Rayquaza",       ("#183820","#22c55e","#facc15","#ef4444","#1e293b"), ("#1b1d26","#1e293b","#facc15","#ef4444","#38bdf8"), "mega_ray"),
    "m-428-mega":      (428, "Mega Lopunny",        ("#36261c","#9a5b32","#1e293b","#fef3c7","#dc2626"), ("#3b222e","#9a5b32","#1e293b","#f472b6","#dc2626"), "brawler"),
    "m-445-mega":      (445, "Mega Garchomp",       ("#182440","#1e3a8a","#dc2626","#facc15","#f8fafc"), ("#3d1e34","#ec4899","#dc2626","#facc15","#f8fafc"), "claw_mech"),
    "m-448-mega":      (448, "Mega Lucario",        ("#162845","#2563eb","#dc2626","#facc15","#1e293b"), ("#3a3014","#eab308","#dc2626","#38bdf8","#1e293b"), "brawler"),
    "m-460-mega":      (460, "Mega Abomasnow",      ("#1c3824","#f8fafc","#22c55e","#7dd3fc","#facc15"), ("#162a45","#f8fafc","#3b82f6","#7dd3fc","#facc15"), "kaiju"),
    "m-475-mega":      (475, "Mega Gallade",        ("#1c3828","#f8fafc","#22c55e","#dc2626","#38bdf8"), ("#182a45","#1e293b","#3b82f6","#f97316","#38bdf8"), "angel_beast"),
    "m-531-mega":      (531, "Mega Audino",         ("#3d2434","#f8fafc","#f9a8d4","#38bdf8","#1e293b"), ("#352040","#f8fafc","#c084fc","#38bdf8","#1e293b"), "gown"),
    "m-036-mega":      (36,  "Mega Clefable",       ("#3d2434","#f472b6","#f8fafc","#facc15","#1e293b"), ("#243828","#f9a8d4","#4ade80","#facc15","#1e293b"), "angel_beast"),
    "m-071-mega":      (71,  "Mega Victreebel",     ("#24381c","#84cc16","#22c55e","#facc15","#ef4444"), ("#163830","#4ade80","#38bdf8","#facc15","#ef4444"), "bloom"),
    "m-121-mega":      (121, "Mega Starmie",        ("#2b1e40","#a855f7","#facc15","#dc2626","#38bdf8"), ("#162c45","#38bdf8","#facc15","#ec4899","#f8fafc"), "psychic_orb"),
    "m-149-mega":      (149, "Mega Dragonite",      ("#3d2616","#f97316","#fef3c7","#14b8a6","#38bdf8"), ("#1c3820","#22c55e","#a855f7","#facc15","#38bdf8"), "dragon_wing"),
    "m-154-mega":      (154, "Mega Meganium",       ("#1c3820","#4ade80","#ec4899","#facc15","#ef4444"), ("#383018","#eab308","#ef4444","#facc15","#38bdf8"), "bloom"),
    "m-160-mega":      (160, "Mega Feraligatr",     ("#162a45","#2563eb","#dc2626","#fef08a","#facc15"), ("#163834","#14b8a6","#3b82f6","#fef08a","#facc15"), "kaiju"),
    "m-227-mega":      (227, "Mega Skarmory",       ("#262b38","#cbd5e1","#dc2626","#facc15","#ef4444"), ("#2b3820","#d4a359","#22c55e","#facc15","#ef4444"), "raptor"),
    "m-358-mega":      (358, "Mega Chimecho",       ("#182e42","#bae6fd","#cbd5e1","#ef4444","#facc15"), ("#1d3826","#86efac","#cbd5e1","#f97316","#facc15"), "psychic_orb"),
    "m-359-mega-z":    (359, "Mega Absol Z",        ("#221c36","#1e293b","#f8fafc","#a855f7","#dc2626"), ("#3d1c28","#1e293b","#dc2626","#f97316","#facc15"), "phantom"),
    "m-398-mega":      (398, "Mega Staraptor",      ("#22242c","#334155","#f8fafc","#ef4444","#facc15"), ("#332620","#78350f","#f8fafc","#3b82f6","#facc15"), "raptor"),
    "m-445-mega-z":    (445, "Mega Garchomp Z",     ("#18203d","#1e3a8a","#dc2626","#facc15","#38bdf8"), ("#241c38","#334155","#ec4899","#facc15","#38bdf8"), "crescent_jet"),
    "m-448-mega-z":    (448, "Mega Lucario Z",      ("#162845","#2563eb","#1e293b","#38bdf8","#dc2626"), ("#3a3014","#eab308","#1e293b","#38bdf8","#dc2626"), "lancer"),
    "m-478-mega":      (478, "Mega Froslass",       ("#222c42","#f8fafc","#ef4444","#a855f7","#38bdf8"), ("#262442","#f8fafc","#ec4899","#a855f7","#38bdf8"), "gown"),
    "m-485-mega":      (485, "Mega Heatran",        ("#3d2018","#9a5b32","#94a3b8","#f97316","#ef4444"), ("#3d1c22","#b91c1c","#cbd5e1","#a855f7","#facc15"), "volcano"),
    "m-491-mega":      (491, "Mega Darkrai",        ("#1c1b29","#1e293b","#dc2626","#f8fafc","#38bdf8"), ("#2a1b3d","#312e81","#ec4899","#f8fafc","#22c55e"), "phantom"),
    "m-500-mega":      (500, "Mega Emboar",         ("#3d1a16","#dc2626","#f97316","#facc15","#1e293b"), ("#182845","#2563eb","#38bdf8","#facc15","#1e293b"), "kaiju"),
    "m-530-mega":      (530, "Mega Excadrill",      ("#2c2224","#57534e","#dc2626","#cbd5e1","#facc15"), ("#362038","#7e22ce","#f43f5e","#e2e8f0","#facc15"), "claw_mech"),
    "m-545-mega":      (545, "Mega Scolipede",      ("#3b1a28","#be123c","#312e81","#1e293b","#facc15"), ("#163834","#dc2626","#0ea5e9","#1e293b","#facc15"), "horned_beast"),
    "m-560-mega":      (560, "Mega Scrafty",        ("#3d2216","#f97316","#ef4444","#facc15","#1e293b"), ("#26381c","#84cc16","#22c55e","#facc15","#1e293b"), "brawler"),
    "m-604-mega":      (604, "Mega Eelektross",     ("#15283d","#1e3a8a","#facc15","#dc2626","#38bdf8"), ("#1a3824","#166534","#a3e635","#dc2626","#38bdf8"), "leviathan"),
    "m-609-mega":      (609, "Mega Chandelure",     ("#241a3d","#1e293b","#a855f7","#c084fc","#facc15"), ("#3d2416","#1e293b","#f97316","#facc15","#ef4444"), "phantom"),
    "m-623-mega":      (623, "Mega Golurk",         ("#16303d","#0ea5e9","#facc15","#0f766e","#fef08a"), ("#222436","#475569","#22c55e","#1e293b","#4ade80"), "cannon"),
    "m-652-mega":      (652, "Mega Chesnaught",     ("#223820","#f8fafc","#22c55e","#ef4444","#facc15"), ("#2c361e","#65a30d","#b91c1c","#f97316","#facc15"), "kaiju"),
    "m-655-mega":      (655, "Mega Delphox",        ("#3d2018","#dc2626","#facc15","#f8fafc","#f97316"), ("#2b1c40","#7e22ce","#cbd5e1","#ef4444","#f97316"), "gown"),
    "m-658-mega":      (658, "Mega Greninja",       ("#162645","#1d4ed8","#f472b6","#38bdf8","#dc2626"), ("#1b1d29","#1e293b","#dc2626","#38bdf8","#ef4444"), "brawler"),
    "m-668-mega":      (668, "Mega Pyroar",         ("#3d2216","#a8794b","#dc2626","#facc15","#38bdf8"), ("#3a3018","#eab308","#f97316","#fef08a","#38bdf8"), "horned_beast"),
    "m-670-mega":      (670, "Mega Floette Eterna", ("#2b1c40","#f8fafc","#1e293b","#dc2626","#facc15"), ("#241c42","#f8fafc","#312e81","#dc2626","#facc15"), "bloom"),
    "m-678-mega":      (678, "Mega Meowstic",       ("#182a45","#1e3a8a","#f8fafc","#38bdf8","#22c55e"), ("#3a3016","#facc15","#f8fafc","#fde047","#22c55e"), "psychic_orb"),
    "m-678-mega-m":    (678, "Mega Meowstic ♂",     ("#182a45","#1e3a8a","#f8fafc","#38bdf8","#22c55e"), ("#3a3016","#facc15","#f8fafc","#fde047","#22c55e"), "psychic_orb"),
    "m-678-mega-f":    (678, "Mega Meowstic ♀",     ("#242838","#f8fafc","#1e3a8a","#38bdf8","#facc15"), ("#3a3118","#f8fafc","#facc15","#fde047","#22c55e"), "psychic_orb"),
    "m-687-mega":      (687, "Mega Malamar",        ("#261e40","#4c1d95","#facc15","#f472b6","#38bdf8"), ("#363018","#84a942","#facc15","#f472b6","#38bdf8"), "psychic_orb"),
    "m-689-mega":      (689, "Mega Barbaracle",     ("#332820","#78716c","#38bdf8","#f97316","#f8fafc"), ("#1c3824","#78716c","#22c55e","#f472b6","#f8fafc"), "claw_mech"),
    "m-691-mega":      (691, "Mega Dragalge",       ("#2c1e36","#7e22ce","#9a5b32","#ef4444","#facc15"), ("#1c3828","#a855f7","#2dd4bf","#ef4444","#facc15"), "leviathan"),
    "m-701-mega":      (701, "Mega Hawlucha",       ("#1c3824","#f8fafc","#dc2626","#22c55e","#facc15"), ("#261e36","#334155","#ec4899","#22c55e","#facc15"), "raptor"),
    "m-718-mega":      (718, "Mega Zygarde",        ("#1a3820","#1e293b","#4ade80","#22c55e","#38bdf8"), ("#163838","#f8fafc","#2dd4bf","#14b8a6","#38bdf8"), "cannon"),
    "m-719-mega":      (719, "Mega Diancie",        ("#3d2236","#f472b6","#f8fafc","#facc15","#dc2626"), ("#3b1c36","#ec4899","#1e293b","#facc15","#dc2626"), "gown"),
    "m-740-mega":      (740, "Mega Crabominable",   ("#222c42","#f8fafc","#bae6fd","#a855f7","#1e293b"), ("#3d2028","#f8fafc","#fda4af","#dc2626","#1e293b"), "brawler"),
    "m-768-mega":      (768, "Mega Golisopod",      ("#262838","#cbd5e1","#a855f7","#334155","#facc15"), ("#2a2a36","#f8fafc","#dc2626","#334155","#facc15"), "claw_mech"),
    "m-780-mega":      (780, "Mega Drampa",         ("#163834","#5eead4","#f8fafc","#facc15","#ef4444"), ("#3a3016","#eab308","#f8fafc","#f97316","#ef4444"), "cloud_bird"),
    "m-801-mega":      (801, "Mega Magearna",       ("#2a2c36","#cbd5e1","#facc15","#f472b6","#dc2626"), ("#24262e","#e2e8f0","#facc15","#94a3b8","#dc2626"), "gown"),
    "m-801-mega-vetusto":(801,"Mega Magearna Vetusto",("#3d1c22","#dc2626","#facc15","#f8fafc","#2563eb"), ("#1e2029","#1e293b","#facc15","#f8fafc","#38bdf8"), "gown"),
    "m-807-mega":      (807, "Mega Zeraora",        ("#3a3014","#facc15","#1e293b","#38bdf8","#22c55e"), ("#242b38","#f8fafc","#1e293b","#38bdf8","#22c55e"), "volt"),
    "m-870-mega":      (870, "Mega Falinks",        ("#3a2c14","#facc15","#dc2626","#f8fafc","#38bdf8"), ("#332418","#9a5b32","#facc15","#f8fafc","#38bdf8"), "brawler"),
    "m-952-mega":      (952, "Mega Scovillain",     ("#3d1c1c","#dc2626","#22c55e","#facc15","#1e293b"), ("#262c38","#dc2626","#3b82f6","#facc15","#1e293b"), "twin_jaw"),
    "m-970-mega":      (970, "Mega Glimmora",       ("#162a45","#38bdf8","#7e22ce","#facc15","#f8fafc"), ("#163838","#2dd4bf","#38bdf8","#facc15","#f8fafc"), "crystal_ring"),
    "m-978-mega":         (978,"Mega Tatsugiri",         ("#3d2416","#f97316","#f8fafc","#facc15","#1e293b"), ("#33241c","#9a5b32","#f8fafc","#facc15","#1e293b"), "leviathan"),
    "m-978-mega-curvada": (978,"Mega Tatsugiri Curvada", ("#3d2416","#f97316","#f8fafc","#facc15","#1e293b"), ("#33241c","#9a5b32","#f8fafc","#facc15","#1e293b"), "leviathan"),
    "m-978-mega-languida":(978,"Mega Tatsugiri Lánguida",("#3d202e","#f472b6","#f8fafc","#fbcfe8","#1e293b"), ("#282a34","#f8fafc","#f472b6","#e2e8f0","#1e293b"), "leviathan"),
    "m-978-mega-recta":   (978,"Mega Tatsugiri Recta",   ("#3a3114","#facc15","#f8fafc","#fef08a","#1e293b"), ("#3d2416","#f97316","#f8fafc","#facc15","#1e293b"), "leviathan"),
    "m-998-mega":      (998, "Mega Baxcalibur",     ("#1c2438","#475569","#dc2626","#7dd3fc","#facc15"), ("#162a45","#3b82f6","#dc2626","#bae6fd","#facc15"), "blade_tail"),
}

# ---------------------------------------------------------------------------
# 2. ALL 34 GIGANTAMAX FORMS (+ Eternatus Eternamax)
# ---------------------------------------------------------------------------
GIGAMAX_FORMS: Dict[str, Tuple[int, str, Tuple[str,str,str,str,str], Tuple[str,str,str,str,str], str]] = {
    "g-003-gmax":        (3,   "Venusaur Gigamax",      ("#163830","#399d99","#e11d48","#22c55e","#facc15"), ("#24381c","#6bc45e","#facc15","#4ade80","#fef08a"), "canopy"),
    "g-006-gmax":        (6,   "Charizard Gigamax",     ("#3d1c14","#ea580c","#facc15","#ef4444","#fde047"), ("#1c1f29","#1e293b","#f97316","#dc2626","#facc15"), "flame_wings"),
    "g-009-gmax":        (9,   "Blastoise Gigamax",     ("#162845","#2563eb","#92400e","#e2e8f0","#ef4444"), ("#2b1c45","#7e22ce","#15803d","#e2e8f0","#ef4444"), "fortress"),
    "g-012-gmax":        (12,  "Butterfree Gigamax",    ("#163834","#5eead4","#2dd4bf","#5b5ce6","#ef4444"), ("#263820","#4ade80","#f472b6","#9333ea","#22c55e"), "giant_wings"),
    "g-025-gmax":        (25,  "Pikachu Gigamax",       ("#3a3214","#facc15","#ef4444","#f8fafc","#1e293b"), ("#3d2914","#f59e0b","#ef4444","#f8fafc","#1e293b"), "chonky_pika"),
    "g-052-gmax":        (52,  "Meowth Gigamax",        ("#38311e","#fef3c7","#facc15","#ef4444","#1e293b"), ("#3a2e1a","#fde68a","#facc15","#ef4444","#1e293b"), "long_cat"),
    "g-068-gmax":        (68,  "Machamp Gigamax",       ("#3d1e18","#94a3b8","#f97316","#ef4444","#facc15"), ("#1f3820","#4ade80","#f97316","#ef4444","#facc15"), "titan_arms"),
    "g-094-gmax":        (94,  "Gengar Gigamax",        ("#2b1a40","#6b21a8","#ec4899","#f8fafc","#ef4444"), ("#2a2c38","#f8fafc","#ec4899","#cbd5e1","#ef4444"), "portal_maw"),
    "g-099-gmax":        (99,  "Kingler Gigamax",       ("#3d2216","#f97316","#f8fafc","#ef4444","#1e293b"), ("#2b381c","#84cc16","#f8fafc","#facc15","#1e293b"), "foam_beard"),
    "g-131-gmax":        (131, "Lapras Gigamax",        ("#162c45","#38bdf8","#e0f2fe","#a855f7","#facc15"), ("#2b1e40","#a855f7","#e0f2fe","#38bdf8","#facc15"), "music_ring"),
    "g-133-gmax":        (133, "Eevee Gigamax",         ("#36281c","#b4733c","#fef3c7","#f472b6","#1e293b"), ("#2a2c36","#e2e8f0","#f8fafc","#f472b6","#1e293b"), "mega_fluff"),
    "g-143-gmax":        (143, "Snorlax Gigamax",       ("#16323d","#0f766e","#22c55e","#fef3c7","#ef4444"), ("#162a45","#2563eb","#22c55e","#fef3c7","#ef4444"), "island_belly"),
    "g-569-gmax":        (569, "Garbodor Gigamax",      ("#243326","#4d7c0f","#38bdf8","#f472b6","#facc15"), ("#163438","#0d9488","#38bdf8","#f472b6","#facc15"), "fortress"),
    "g-809-gmax":        (809, "Melmetal Gigamax",      ("#262b38","#cbd5e1","#facc15","#ef4444","#1e293b"), ("#262c38","#e2e8f0","#f59e0b","#38bdf8","#1e293b"), "titan_arms"),
    "g-812-gmax":        (812, "Rillaboom Gigamax",     ("#1c381c","#22c55e","#78350f","#9a5b32","#dc2626"), ("#24381c","#84cc16","#78350f","#ca8a3e","#dc2626"), "fortress"),
    "g-815-gmax":        (815, "Cinderace Gigamax",     ("#3d1e1c","#f97316","#f8fafc","#dc2626","#facc15"), ("#2c262a","#f97316","#cbd5e1","#ef4444","#facc15"), "fire_orb"),
    "g-818-gmax":        (818, "Inteleon Gigamax",      ("#162845","#2563eb","#38bdf8","#facc15","#1e293b"), ("#2b1e40","#f8fafc","#ec4899","#38bdf8","#1e293b"), "tower"),
    "g-823-gmax":        (823, "Corviknight Gigamax",   ("#1a1e2e","#1e293b","#dc2626","#334155","#ef4444"), ("#262934","#cbd5e1","#dc2626","#64748b","#ef4444"), "giant_wings"),
    "g-826-gmax":        (826, "Orbeetle Gigamax",      ("#3d1a1c","#dc2626","#38bdf8","#facc15","#1e293b"), ("#2b1a40","#7e22ce","#38bdf8","#facc15","#1e293b"), "ufo"),
    "g-834-gmax":        (834, "Drednaw Gigamax",       ("#162c42","#0284c7","#78716c","#f97316","#1e293b"), ("#1c3820","#22c55e","#78716c","#f97316","#1e293b"), "fortress"),
    "g-839-gmax":        (839, "Coalossal Gigamax",     ("#261c1c","#1e293b","#ef4444","#f97316","#facc15"), ("#18243d","#1e3a8a","#ef4444","#f97316","#facc15"), "fortress"),
    "g-841-gmax":        (841, "Flapple Gigamax",       ("#3d1c1c","#ef4444","#84cc16","#facc15","#1e293b"), ("#1f381c","#4ade80","#84cc16","#facc15","#1e293b"), "apple_tower"),
    "g-842-gmax":        (842, "Appletun Gigamax",      ("#3d1c1c","#ef4444","#4ade80","#facc15","#1e293b"), ("#1f381c","#84cc16","#4ade80","#facc15","#1e293b"), "apple_tower"),
    "g-844-gmax":        (844, "Sandaconda Gigamax",    ("#332d22","#a8a29e","#fef3c7","#57534e","#1e293b"), ("#2a3322","#84a942","#fef3c7","#57534e","#1e293b"), "tornado"),
    "g-849-gmax":        (849, "Toxtricity Gigamax",    ("#2b1c40","#7e22ce","#facc15","#38bdf8","#f8fafc"), ("#3d1c2e","#ec4899","#facc15","#38bdf8","#f8fafc"), "titan_arms"),
    "g-851-gmax":        (851, "Centiskorch Gigamax",   ("#3d1a1c","#dc2626","#facc15","#f97316","#1e293b"), ("#242042","#dc2626","#38bdf8","#f97316","#1e293b"), "flame_wings"),
    "g-858-gmax":        (858, "Hatterene Gigamax",     ("#35223d","#bae6fd","#f472b6","#f8fafc","#1e293b"), ("#3d2438","#f8fafc","#f9a8d4","#e0f2fe","#1e293b"), "tower"),
    "g-861-gmax":        (861, "Grimmsnarl Gigamax",    ("#1c3824","#1e293b","#22c55e","#ec4899","#facc15"), ("#242c38","#f8fafc","#22c55e","#ec4899","#facc15"), "titan_arms"),
    "g-869-gmax":        (869, "Alcremie Gigamax",      ("#3d2432","#fef9c3","#f472b6","#ef4444","#ec4899"), ("#24262e","#475569","#f472b6","#ef4444","#f8fafc"), "cake_tower"),
    "g-879-gmax":        (879, "Copperajah Gigamax",    ("#163834","#14b8a6","#ea580c","#facc15","#1e293b"), ("#1c3824","#22c55e","#facc15","#fde047","#1e293b"), "fortress"),
    "g-884-gmax":        (884, "Duraludon Gigamax",     ("#242938","#cbd5e1","#3b82f6","#ef4444","#facc15"), ("#282c38","#e2e8f0","#64748b","#ef4444","#facc15"), "tower"),
    "g-892-gmax":        (892, "Urshifu Gigamax",       ("#3d1a1c","#334155","#dc2626","#f8fafc","#facc15"), ("#3d1c24","#475569","#ef4444","#f8fafc","#facc15"), "titan_arms"),
    "g-892-gmax-brusco": (892, "Urshifu Brusco Gigamax",("#3d1a1c","#334155","#dc2626","#f8fafc","#facc15"), ("#3d1c24","#475569","#ef4444","#f8fafc","#facc15"), "titan_arms"),
    "g-892-gmax-fluido": (892, "Urshifu Fluido Gigamax",("#162a45","#334155","#38bdf8","#f8fafc","#facc15"), ("#182d45","#475569","#67e8f9","#f8fafc","#facc15"), "titan_arms"),
    "g-890-eternamax":   (890, "Eternatus Eternamax",   ("#291836","#4c1d95","#ef4444","#ec4899","#facc15"), ("#3d1822","#dc2626","#f43f5e","#1e293b","#facc15"), "eternamax"),
}

# ---------------------------------------------------------------------------
# 3. 24 SPECIAL BATTLE / MODE FORMS (Zygarde 10%/100%, Ultra Necrozma, Ogerpon, etc.)
# ---------------------------------------------------------------------------
SPECIAL_FORMS: Dict[str, Tuple[int, str, Tuple[str,str,str,str,str], Tuple[str,str,str,str,str], str]] = {
    "s-555-daruma":          (555,  "Darmanitan Daruma",         ("#162c45","#38bdf8","#60a5fa","#facc15","#f8fafc"), ("#242442","#6366f1","#818cf8","#facc15","#f8fafc"), "statue"),
    "s-555-galar-daruma":    (555,  "Darmanitan Galar Daruma",   ("#3d1c1c","#f8fafc","#f97316","#dc2626","#facc15"), ("#24381c","#f8fafc","#4ade80","#f97316","#facc15"), "statue"),
    "s-647-brio":            (647,  "Keldeo Forma Brío",         ("#162e42","#fef3c7","#ef4444","#1d4ed8","#0284c7"), ("#163834","#fefce8","#22c55e","#0f766e","#0d9488"), "horned"),
    "s-648-danza":           (648,  "Meloetta Forma Danza",      ("#3d201c","#f97316","#f8fafc","#1e293b","#dc2626"), ("#3d241c","#fb923c","#f8fafc","#1e293b","#ef4444"), "dancer"),
    "s-658-ash":             (658,  "Greninja Ash",              ("#162645","#1d4ed8","#dc2626","#38bdf8","#facc15"), ("#1b1d29","#1e293b","#dc2626","#38bdf8","#facc15"), "shuriken"),
    "s-681-filo":            (681,  "Aegislash Filo",            ("#362c18","#facc15","#7e22ce","#cbd5e1","#f8fafc"), ("#221c26","#1e293b","#dc2626","#facc15","#f8fafc"), "blade"),
    "s-718-10":              (718,  "Zygarde 10%",               ("#1a3820","#1e293b","#4ade80","#dc2626","#f8fafc"), ("#163838","#f8fafc","#2dd4bf","#dc2626","#1e293b"), "hound"),
    "s-718-completo":        (718,  "Zygarde Completo",          ("#1a3820","#1e293b","#4ade80","#dc2626","#38bdf8"), ("#163838","#f8fafc","#2dd4bf","#dc2626","#38bdf8"), "mecha"),
    "s-746-banco":           (746,  "Wishiwashi Banco",          ("#162845","#1d4ed8","#38bdf8","#f8fafc","#67e8f9"), ("#163245","#0284c7","#facc15","#f8fafc","#67e8f9"), "school"),
    "s-800-ultra":           (800,  "Ultra Necrozma",            ("#3a3014","#facc15","#fef08a","#f8fafc","#38bdf8"), ("#3a3118","#fef08a","#f8fafc","#38bdf8","#ec4899"), "light_dragon"),
    "s-875-deshielo":        (875,  "Eiscue Cara Deshielo",      ("#162f45","#1e293b","#f8fafc","#38bdf8","#f97316"), ("#3d2434","#1e293b","#f8fafc","#f472b6","#f97316"), "penguin"),
    "s-877-voraz":           (877,  "Morpeko Voraz",             ("#2b1a40","#7e22ce","#1e293b","#ef4444","#dc2626"), ("#2e1e3d","#a855f7","#334155","#ef4444","#dc2626"), "hangry"),
    "s-898-glacial":         (898,  "Calyrex Jinete Glacial",    ("#162f45","#f8fafc","#7dd3fc","#22c55e","#38bdf8"), ("#1c3824","#f8fafc","#bae6fd","#84cc16","#38bdf8"), "rider"),
    "s-898-espectral":       (898,  "Calyrex Jinete Espectral",  ("#241a3d","#1e293b","#a855f7","#22c55e","#f8fafc"), ("#2e1a40","#312e81","#c084fc","#84cc16","#f8fafc"), "rider"),
    "s-901-luna-carmesi":    (901,  "Ursaluna Luna Carmesí",     ("#3d181c","#57534e","#dc2626","#facc15","#f8fafc"), ("#2c2428","#475569","#f97316","#facc15","#f8fafc"), "bloodmoon"),
    "s-964-heroico":         (964,  "Palafin Heroico",           ("#162845","#1d4ed8","#f8fafc","#ec4899","#facc15"), ("#261c42","#4c1d95","#f8fafc","#ec4899","#facc15"), "hero"),
    "s-1017-fuente":         (1017, "Ogerpon Máscara Fuente",    ("#162f45","#38bdf8","#22c55e","#facc15","#f8fafc"), ("#163445","#67e8f9","#4ade80","#facc15","#f8fafc"), "mask"),
    "s-1017-horno":          (1017, "Ogerpon Máscara Horno",     ("#3d1c18","#dc2626","#f97316","#facc15","#f8fafc"), ("#3d201c","#ef4444","#fb923c","#fde047","#f8fafc"), "mask"),
    "s-1017-cimiento":       (1017, "Ogerpon Máscara Cimiento",  ("#332820","#a8a29e","#78716c","#facc15","#f8fafc"), ("#2c2824","#cbd5e1","#94a3b8","#facc15","#f8fafc"), "mask"),
    "s-1024-teracristal":    (1024, "Terapagos Teracristal",     ("#162d45","#38bdf8","#ec4899","#facc15","#22c55e"), ("#163838","#2dd4bf","#ec4899","#facc15","#38bdf8"), "tera"),
    "s-1024-astral":         (1024, "Terapagos Astral",          ("#182445","#38bdf8","#a855f7","#facc15","#ec4899"), ("#163838","#2dd4bf","#c084fc","#facc15","#ec4899"), "tera"),
    "s-025-coqueta":         (25,   "Pikachu Coqueta",           ("#3a3214","#facc15","#f472b6","#ef4444","#1e293b"), ("#3d2914","#f59e0b","#f472b6","#ef4444","#1e293b"), "pika_cos"),
    "s-025-rockera":         (25,   "Pikachu Rockera",           ("#3a3214","#facc15","#dc2626","#1e293b","#38bdf8"), ("#3d2914","#f59e0b","#dc2626","#1e293b","#38bdf8"), "pika_cos"),
    "s-025-erudita":         (25,   "Pikachu Erudita",           ("#3a3214","#facc15","#f8fafc","#38bdf8","#1e293b"), ("#3d2914","#f59e0b","#f8fafc","#38bdf8","#1e293b"), "pika_cos"),
    "s-025-estrella-pop":    (25,   "Pikachu Estrella Pop",      ("#3d2232","#facc15","#ec4899","#f8fafc","#1e293b"), ("#3d2032","#f59e0b","#ec4899","#f8fafc","#1e293b"), "pika_cos"),
    "s-025-aristocrata":     (25,   "Pikachu Aristócrata",       ("#38281c","#facc15","#f8fafc","#f472b6","#1e293b"), ("#38261a","#f59e0b","#f8fafc","#f472b6","#1e293b"), "pika_cos"),
    "s-025-enmascarada":     (25,   "Pikachu Enmascarada",       ("#3d1c1c","#facc15","#dc2626","#22c55e","#1e293b"), ("#3d1a1c","#f59e0b","#dc2626","#22c55e","#1e293b"), "pika_cos"),
    "s-172-oreja":           (172,  "Pichu Oreja Despeinada",    ("#3a3116","#fef08a","#1e293b","#f472b6","#1e293b"), ("#3a2c14","#facc15","#1e293b","#f472b6","#1e293b"), "pika_cos"),
    "s-670-eterna":          (670,  "Floette Flor Eterna",       ("#2b1c40","#f8fafc","#1e293b","#dc2626","#facc15"), ("#241c42","#f8fafc","#312e81","#dc2626","#facc15"), "mask"),
    "s-774-meteorito":       (774,  "Minior Forma Meteorito",    ("#332620","#a8794b","#78350f","#d4a359","#1e293b"), ("#22242c","#475569","#1e293b","#94a3b8","#facc15"), "statue"),
    "s-778-descubierto":     (778,  "Mimikyu Descubierto",       ("#36301e","#fef08a","#1e293b","#ef4444","#78350f"), ("#282a34","#cbd5e1","#1e293b","#94a3b8","#475569"), "hangry"),
    "s-845-tragon":          (845,  "Cramorant Tragón",          ("#162c45","#2563eb","#f8fafc","#facc15","#22c55e"), ("#3d2416","#f97316","#f8fafc","#facc15","#22c55e"), "hero"),
    "s-845-engullidor":      (845,  "Cramorant Engullidor",      ("#162c45","#2563eb","#facc15","#ef4444","#22c55e"), ("#3d2416","#f97316","#facc15","#ef4444","#22c55e"), "hero"),
    "s-1007-montura":        (1007, "Koraidon Forma Montura",    ("#3d181c","#dc2626","#facc15","#f8fafc","#38bdf8"), ("#1b1d26","#1e293b","#dc2626","#facc15","#38bdf8"), "hound"),
    "s-1008-conduccion":     (1008, "Miraidon Forma Conducción", ("#241c45","#4f46e5","#a855f7","#38bdf8","#facc15"), ("#262936","#cbd5e1","#a855f7","#38bdf8","#facc15"), "hound"),
}


def _wrap_base(base_shapes: List[str] | None, scale: float = 0.90, dy: float = 12) -> List[str]:
    """Wraps a species' unique bespoke base silhouette cleanly inside a Mega/Gmax/Special transform."""
    if not base_shapes:
        return []
    inner = "".join(base_shapes)
    return [f'<g transform="translate(256,{256 + dy}) scale({scale}) translate(-256,-256)">{inner}</g>']


def build_mega_body(
    arch: str,
    c1: str,
    c2: str,
    c3: str,
    eye: str,
    sid: str = "",
    dex: int = 0,
    base_shapes: List[str] | None = None,
) -> List[str]:
    """Builds 100% species-recognizable, geometrically unique Mega & Primal silhouettes."""
    mega_badge = [
        '<polygon points="256,30 274,58 256,86 238,58" fill="none" stroke="#ec4899" stroke-width="5" opacity="0.9"/>',
        '<circle cx="256" cy="58" r="7" fill="#38bdf8"/>',
    ]

    # Bespoke full-body silhouettes for the most iconic / split-form Megas & Primals
    if sid == "m-384-mega":  # Mega Rayquaza: sovereign emerald sky-serpent with golden jaw-streamers & delta rings
        return mega_badge + [
            # Sweeping radiant golden delta jaw-streamers curving dramatically left & right
            f'<path d="M214,194 C132,124 68,144 58,214 C78,204 114,206 146,232" fill="none" stroke="{S}" stroke-width="24" stroke-linecap="round"/>',
            f'<path d="M214,194 C132,124 68,144 58,214 C78,204 114,206 146,232" fill="none" stroke="{c2}" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M298,194 C380,124 444,144 454,214 C434,204 398,206 366,232" fill="none" stroke="{S}" stroke-width="24" stroke-linecap="round"/>',
            f'<path d="M298,194 C380,124 444,144 454,214 C434,204 398,206 366,232" fill="none" stroke="{c2}" stroke-width="14" stroke-linecap="round"/>',
            f'<circle cx="72" cy="206" r="14" fill="{c3}" stroke="{S}" stroke-width="5"/><circle cx="440" cy="206" r="14" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            # Crimson-edged emerald sky-fins flaring outward
            f'<polygon points="174,248 54,174 96,312 194,296" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="338,248 458,174 416,312 318,296" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M74,202 L106,294 M438,202 L406,294" stroke="{c3}" stroke-width="8" stroke-linecap="round"/>',
            # Coiled serpentine dragon torso + glowing golden delta glyphs
            f'<path d="M256,418 C154,376 176,296 256,282 C336,268 354,216 256,196" fill="none" stroke="{S}" stroke-width="78" stroke-linecap="round"/>',
            f'<path d="M256,418 C154,376 176,296 256,282 C336,268 354,216 256,196" fill="none" stroke="{c1}" stroke-width="62" stroke-linecap="round"/>',
            f'<path d="M214,328 Q256,348 298,328 M204,376 Q256,396 308,376" fill="none" stroke="{c2}" stroke-width="10" stroke-linecap="round"/>',
            # Angular Mega Rayquaza dragon head + long golden delta horn-crest
            f'<polygon points="256,64 218,144 294,144" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="184,158 256,102 328,158 304,234 256,248 208,234" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            cel_highlight(236, 134, 22, 9, -14, 0.28),
            f'<polygon points="256,118 274,148 256,168 238,148" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            *fierce_eyes(226, 286, 178, w=32, h=18, iris=c3, sclera=c2),
            f'<path d="M222,214 L238,226 L256,214 L274,226 L290,214" fill="none" stroke="{c3}" stroke-width="6" stroke-linecap="round"/>',
        ]
    if sid == "m-383-primal":  # Primal Groudon: colossal volcanic earth-titan with glowing magma Omega runes
        return [
            # Heavy obsidian-tipped volcanic dorsal spikes rising behind shoulders
            f'<polygon points="154,194 114,104 198,162" fill="#1e293b" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="358,194 398,104 314,162" fill="#1e293b" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="214,146 196,82 246,126" fill="#1e293b" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="298,146 316,82 266,126" fill="#1e293b" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Massive clawed magma arms with glowing golden Omega fissures
            f'<path d="M168,244 C104,226 68,274 86,332 L138,334 L172,292 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M344,244 C408,226 444,274 426,332 L374,334 L340,292 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M104,272 Q128,256 144,284 M408,272 Q384,256 368,284" fill="none" stroke="{c3}" stroke-width="9" stroke-linecap="round"/>',
            f'<polygon points="88,332 76,356 106,336 112,360 132,334" fill="#f8fafc" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<polygon points="424,332 436,356 406,336 400,360 380,334" fill="#f8fafc" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            # Colossal armored legs
            f'<path d="M166,348 L152,414 L224,414 L230,362 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M346,348 L360,414 L288,414 L282,362 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            # Heavy segmented lava-core torso + glowing Omega (Ω) chest emblem!
            f'<path d="M148,256 C152,196 360,196 364,256 C370,336 336,392 256,394 C176,392 142,336 148,256 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9.5" stroke-linejoin="round"/>',
            cel_shadow("M352,256 C362,328 326,386 256,390 C308,380 342,336 344,258 Z", 0.20),
            # Glowing molten magma Omega symbol on chest!
            f'<path d="M196,342 L222,342 C194,312 198,248 256,248 C314,248 318,312 290,342 L316,342" '
            f'fill="none" stroke="{c2}" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<path d="M196,342 L222,342 C194,312 198,248 256,248 C314,248 318,312 290,342 L316,342" '
            f'fill="none" stroke="{c3}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>',
            # Armored kaiju head + fiery crown fissures & fierce glowing eyes
            f'<path d="M188,166 C192,118 320,118 324,166 L312,226 L256,242 L200,226 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M214,148 L256,124 L298,148" fill="none" stroke="{c3}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>',
            cel_highlight(234, 144, 22, 9, -12, 0.25),
            *fierce_eyes(224, 288, 178, w=32, h=18, iris=c2, sclera=c3),
            f'<path d="M214,212 L232,226 L246,210 L256,222 L266,210 L280,226 L298,212" fill="none" stroke="#f8fafc" stroke-width="5.5" stroke-linecap="round"/>',
        ]
    if sid == "m-382-primal":  # Primal Kyogre: colossal luminescent ocean leviathan with glowing Alpha (α) runes
        return [
            # Flowing translucent multi-ribbon tail flukes fanning behind
            f'<path d="M214,336 L142,414 L208,386 L236,422 L256,374 L276,422 L304,386 L370,414 L298,336 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M186,386 L232,356 M326,386 L280,356" stroke="{c2}" stroke-width="7" stroke-linecap="round"/>',
            # Sweeping colossal sapphire pectoral wings glowing with cyan energy veins & Alpha marks!
            f'<path d="M188,242 C124,186 64,174 42,218 C44,284 82,344 134,352 L198,314 Z" fill="{c1}" stroke="{S}" stroke-width="9.5" stroke-linejoin="round"/>',
            f'<path d="M324,242 C388,186 448,174 470,218 C468,284 430,344 378,352 L314,314 Z" fill="{c1}" stroke="{S}" stroke-width="9.5" stroke-linejoin="round"/>',
            f'<path d="M64,224 C96,246 132,262 174,274 M78,296 L154,292" fill="none" stroke="{c2}" stroke-width="11" stroke-linecap="round"/>',
            f'<path d="M448,224 C416,246 380,262 338,274 M434,296 L358,292" fill="none" stroke="{c2}" stroke-width="11" stroke-linecap="round"/>',
            # Four glowing white flipper tips on each wing
            f'<circle cx="62" cy="242" r="10" fill="{c3}" stroke="{S}" stroke-width="3.5"/><circle cx="76" cy="284" r="10" fill="{c3}" stroke="{S}" stroke-width="3.5"/>',
            f'<circle cx="450" cy="242" r="10" fill="{c3}" stroke="{S}" stroke-width="3.5"/><circle cx="436" cy="284" r="10" fill="{c3}" stroke="{S}" stroke-width="3.5"/>',
            # Streamlined colossal oceanic whale body + crisp white underjaw
            f'<path d="M142,256 C142,158 370,158 370,256 C370,334 322,368 256,368 C190,368 142,334 142,256 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9.5" stroke-linejoin="round"/>',
            f'<path d="M168,296 Q256,336 344,296 C332,344 298,364 256,364 C214,364 180,344 168,296 Z" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            cel_highlight(214, 188, 36, 14, -18, 0.30),
            # Glowing luminescent Alpha (α) emblem etched across forehead!
            f'<path d="M296,192 C276,226 226,232 222,208 C218,184 268,186 296,224" fill="none" stroke="{c2}" stroke-width="15" stroke-linecap="round"/>',
            f'<path d="M296,192 C276,226 226,232 222,208 C218,184 268,186 296,224" fill="none" stroke="#ffffff" stroke-width="5.5" stroke-linecap="round"/>',
            # Luminous oceanic cheek runes & fierce golden predator eyes
            f'<path d="M164,234 Q188,214 212,234 M348,234 Q324,214 300,234" fill="none" stroke="{c2}" stroke-width="8" stroke-linecap="round"/>',
            *fierce_eyes(206, 306, 260, w=34, h=18, iris=eye, sclera="#ffffff"),
            f'<path d="M206,296 Q256,312 306,296" fill="none" stroke="{S}" stroke-width="6" stroke-linecap="round"/>',
        ]
    if sid == "m-006-mega-x":  # Mega Charizard X: obsidian drake + azure mouth flames + spiked shoulders
        return mega_badge + [
            f'<polygon points="184,244 48,108 82,298 192,286" fill="{c1}" stroke="{S}" stroke-width="10"/><polygon points="172,248 82,148 102,272 178,272" fill="{c2}"/>',
            f'<polygon points="328,244 464,108 430,298 320,286" fill="{c1}" stroke="{S}" stroke-width="10"/><polygon points="340,248 430,148 410,272 334,272" fill="{c2}"/>',
            f'<polygon points="186,256 142,216 174,284" fill="{c2}" stroke="{S}" stroke-width="6"/><polygon points="326,256 370,216 338,284" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<ellipse cx="256" cy="316" rx="88" ry="90" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="330" rx="52" ry="62" fill="{c2}"/>',
            f'<polygon points="200,174 256,126 312,174 302,242 210,242" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M196,216 Q152,196 142,232 Q178,236 206,226 Z" fill="{c2}"/><path d="M316,216 Q360,196 370,232 Q334,236 306,226 Z" fill="{c2}"/>',
            f'<circle cx="228" cy="186" r="12" fill="{eye}"/><circle cx="284" cy="186" r="12" fill="{eye}"/>',
        ]
    if sid == "m-006-mega-y":  # Mega Charizard Y: jagged orange sky-wings + central head crest
        return mega_badge + [
            f'<polygon points="184,238 42,96 78,216 58,284 192,286" fill="{c1}" stroke="{S}" stroke-width="10"/><polygon points="328,238 470,96 434,216 454,284 320,286" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="172,246 86,144 108,266 178,272" fill="{c3}"/><polygon points="340,246 426,144 404,266 334,272" fill="{c3}"/>',
            f'<polygon points="256,74 236,146 276,146" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="318" rx="82" ry="90" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="330" rx="48" ry="64" fill="{c2}"/>',
            f'<polygon points="202,176 256,134 310,176 298,242 214,242" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="230" cy="186" r="12" fill="{eye}"/><circle cx="282" cy="186" r="12" fill="{eye}"/>',
        ]
    if sid == "m-150-mega-x":  # Mega Mewtwo X: muscular psychic martial-arts titan with broad pauldrons & tail
        return mega_badge + [
            # Long curled purple tail arcing behind right
            f'<path d="M294,358 C374,368 418,298 386,236" fill="none" stroke="{S}" stroke-width="26" stroke-linecap="round"/>',
            f'<path d="M294,358 C374,368 418,298 386,236" fill="none" stroke="{c2}" stroke-width="14" stroke-linecap="round"/>',
            # Sculpted muscular fighting arms & clenched purple gauntlets
            f'<path d="M166,248 C116,258 98,302 122,336 L164,322 L188,282 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M346,248 C396,258 414,302 390,336 L348,322 L324,282 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<circle cx="128" cy="328" r="22" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="384" cy="328" r="22" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            # Athletic thighs & armored purple calves
            f'<path d="M194,334 L176,412 L228,412 L242,348 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M318,334 L336,412 L284,412 L270,348 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Broad armored shoulder pauldrons + athletic torso with Y-shaped purple chest plate
            f'<path d="M138,242 C142,202 198,202 206,242 C194,264 150,264 138,242 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M374,242 C370,202 314,202 306,242 C318,264 362,264 374,242 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M188,236 L324,236 L308,358 L204,358 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="204,236 308,236 282,318 256,348 230,318" fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            cel_shadow("M312,240 L300,356 L262,356 C290,344 304,306 306,242 Z", 0.16),
            # Sharp swept horn-ears + fierce psychic martial-artist head
            f'<polygon points="212,138 188,82 238,122" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="300,138 324,82 274,122" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M200,164 C202,116 310,116 312,164 C312,206 286,226 256,226 C226,226 200,206 200,164 Z" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_highlight(236, 138, 20, 9, -18, 0.30),
            *fierce_eyes(230, 282, 174, w=28, h=16, iris=eye, sclera="#ffffff"),
            f'<path d="M238,206 Q256,214 274,206" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
    if sid == "m-150-mega-y":  # Mega Mewtwo Y: sleek levitating psychic sage with sweeping head-tail plume!
        return mega_badge + [
            # Levitating psychic aura rings beneath feet
            f'<ellipse cx="256" cy="398" rx="92" ry="18" fill="none" stroke="{c3}" stroke-width="7" stroke-dasharray="16 10" opacity="0.8"/>',
            # Iconic colossal sweeping head-tail plume curving grandly from crown down the right side!
            f'<path d="M256,118 C354,54 448,136 408,242 C382,306 334,332 396,386 C428,408 446,374 424,352" '
            f'fill="none" stroke="{S}" stroke-width="36" stroke-linecap="round"/>',
            f'<path d="M256,118 C354,54 448,136 408,242 C382,306 334,332 396,386 C428,408 446,374 424,352" '
            f'fill="none" stroke="{c2}" stroke-width="22" stroke-linecap="round"/>',
            f'<path d="M276,104 C346,72 418,132 394,226" fill="none" stroke="#ffffff" stroke-width="5" opacity="0.30" stroke-linecap="round"/>',
            # Iconic curved purple psychic halo arching behind ears
            f'<path d="M174,146 C158,92 354,92 338,146" fill="none" stroke="{S}" stroke-width="20" stroke-linecap="round"/>',
            f'<path d="M174,146 C158,92 354,92 338,146" fill="none" stroke="{c2}" stroke-width="11" stroke-linecap="round"/>',
            # Slender poised levitating arms & glowing psychic fingertips
            f'<path d="M214,254 C168,266 138,298 152,320 L182,306 L218,278 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M298,254 C344,266 374,298 360,320 L330,306 L294,278 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<circle cx="148" cy="316" r="12" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="364" cy="316" r="12" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            # Sleek floating legs + streamlined aerodynamic pale torso with curved purple belly
            f'<path d="M226,346 L212,398 L244,394 L248,354 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M286,346 L300,398 L268,394 L264,354 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M206,256 C206,222 306,222 306,256 C312,318 292,366 256,370 C220,366 200,318 206,256 Z" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<ellipse cx="256" cy="318" rx="34" ry="44" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            # Sleek domed psychic head + piercing crimson eyes
            f'<path d="M202,174 C204,122 308,122 310,174 C310,214 286,232 256,232 C226,232 202,214 202,174 Z" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_highlight(236, 148, 20, 9, -18, 0.34),
            *fierce_eyes(230, 282, 182, w=30, h=18, iris=eye, sclera="#ffffff"),
            f'<path d="M242,212 Q256,218 270,212" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
    if sid == "m-026-mega-x":  # Mega Raichu X: twin crossed thunderbolt tails + fierce orange crest
        return mega_badge + [
            f'<polygon points="108,186 156,224 126,256 178,296 144,316 92,262 124,230 82,196" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="404,186 356,224 386,256 334,296 368,316 420,262 388,230 430,196" fill="{c2}" stroke="{S}" stroke-width="7"/>',
        ] + _wrap_base(base_shapes, 0.86, 16) + [
            f'<polygon points="256,112 238,148 274,148" fill="{c2}" stroke="{S}" stroke-width="6"/>',
        ]
    if sid == "m-026-mega-y":  # Mega Raichu Y: levitating golden Y-ear arcs + glowing static halo
        return mega_badge + [
            f'<path d="M148,142 Q256,64 364,142" fill="none" stroke="{c1}" stroke-width="14" stroke-linecap="round"/>',
            f'<ellipse cx="256" cy="376" rx="116" ry="20" fill="none" stroke="{eye}" stroke-width="8" stroke-dasharray="14 10"/>',
        ] + _wrap_base(base_shapes, 0.86, 6)
    if sid == "m-302-mega":  # Mega Sableye: mischievous gremlin peeking behind a colossal faceted ruby crystal shield!
        return mega_badge + [
            # Impish Sableye jagged goblin ears & shadowed body peeking over/behind the huge ruby
            f'<polygon points="184,162 114,98 164,196" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="328,162 398,98 348,196" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="154,132 132,114 166,162" fill="{c3}" opacity="0.7"/>',
            f'<polygon points="358,132 380,114 346,162" fill="{c3}" opacity="0.7"/>',
            f'<ellipse cx="256" cy="168" rx="68" ry="56" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            # Glowing diamond-faceted eyes + wide jagged goblin grin
            f'<polygon points="212,158 232,146 248,158 232,172" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            f'<polygon points="300,158 280,146 264,158 280,172" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="228" cy="154" r="3.5" fill="#ffffff"/><circle cx="276" cy="154" r="3.5" fill="#ffffff"/>',
            f'<path d="M214,190 L228,202 L242,190 L256,202 L270,190 L284,202 L298,190" fill="none" stroke="#ffffff" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round"/>',
            # Stubby feet peeking under crystal
            f'<ellipse cx="204" cy="404" rx="28" ry="16" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="308" cy="404" rx="28" ry="16" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            # COLOSSAL multi-faceted ruby crystal shield held front-and-center!
            f'<polygon points="256,196 382,254 344,398 168,398 130,254" fill="{c2}" stroke="{S}" stroke-width="9.5" stroke-linejoin="round"/>',
            f'<polygon points="256,196 318,266 256,374 194,266" fill="{c3}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<polygon points="256,196 194,266 130,254" fill="#ffffff" opacity="0.28"/>',
            f'<polygon points="382,254 344,398 256,374 318,266" fill="#000000" opacity="0.22"/>',
            f'<polygon points="256,222 294,268 256,342 218,268" fill="#ffffff" opacity="0.24"/>',
            # Clawed purple Sableye hands gripping both sides of the giant crystal!
            f'<path d="M126,256 C96,262 94,302 124,312 L152,296 L146,264 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M386,256 C416,262 418,302 388,312 L360,296 L366,264 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
        ]
    if sid == "m-080-mega":  # Mega Slowbro: giant tapered spiral Shellder-cone shell spinning like a top!
        return mega_badge + [
            # Pink Slowbro tail poking out bottom-left
            f'<path d="M214,376 C158,396 136,354 164,334 C182,324 198,342 218,354 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Giant conical spiral Shellder shell tapering downward to a spinning-top tip!
            f'<path d="M138,196 C144,168 368,168 374,196 L284,412 C274,424 238,424 228,412 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9.5" stroke-linejoin="round"/>',
            cel_shadow("M362,202 L282,410 C272,418 252,418 244,414 C282,394 334,308 352,204 Z", 0.20),
            cel_highlight(202, 242, 18, 42, 16, 0.30),
            # Sculpted spiral shell ridges & Shellder armor bumps
            f'<path d="M156,232 Q256,264 356,232" fill="none" stroke="{S}" stroke-width="8" stroke-linecap="round"/>',
            f'<path d="M178,288 Q256,318 334,288" fill="none" stroke="{S}" stroke-width="8" stroke-linecap="round"/>',
            f'<path d="M202,344 Q256,368 310,344" fill="none" stroke="{S}" stroke-width="7.5" stroke-linecap="round"/>',
            # Jagged Shellder bite-collar & glowing Shellder eyes on the shell!
            f'<polygon points="146,196 174,174 198,198 228,176 256,198 284,176 314,198 338,174 366,196" '
            f'fill="#94a3b8" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<circle cx="216" cy="272" r="11" fill="#1e293b" stroke="{S}" stroke-width="3.5"/><circle cx="214" cy="270" r="4" fill="#ffffff"/>',
            f'<circle cx="296" cy="272" r="11" fill="#1e293b" stroke="{S}" stroke-width="3.5"/><circle cx="294" cy="270" r="4" fill="#ffffff"/>',
            # Pink Slowbro stubby arms waving happily out of top rim!
            f'<path d="M196,178 C154,158 142,188 164,206 L198,198 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M316,178 C358,158 370,188 348,206 L314,198 Z" fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Curled Slowbro ears + cheerful pink head + cream muzzle + wide derpy eyes!
            f'<circle cx="204" cy="118" r="18" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="308" cy="118" r="18" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="256" cy="148" rx="62" ry="50" fill="{c2}" stroke="{S}" stroke-width="8.5"/>',
            cel_highlight(232, 118, 22, 10, -18, 0.30),
            f'<ellipse cx="256" cy="168" rx="40" ry="24" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            *cute_eyes(230, 282, 140, r=12, iris=eye, sclera="#ffffff"),
            f'<path d="M236,172 Q256,184 276,172" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
    if sid == "m-373-mega":  # Mega Salamence: supersonic crimson crescent delta-wing glider!
        return mega_badge + [
            # Twin forked tail-stabilizers extending behind
            f'<path d="M236,364 L204,424 L256,396 L308,424 L276,364 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Iconic colossal razor-red CRESCENT JET-WING sweeping cleanly across the entire canvas!
            f'<path d="M36,288 C82,92 430,92 476,288 C394,220 118,220 36,288 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9.5" stroke-linejoin="round"/>',
            # Inner supersonic red wing bevel planes & specular highlight
            f'<path d="M74,264 C118,136 394,136 438,264 C374,218 138,218 74,264 Z" fill="#ffffff" opacity="0.16"/>',
            f'<path d="M126,186 Q256,142 386,186" fill="none" stroke="{S}" stroke-width="5.5" opacity="0.45" stroke-linecap="round"/>',
            cel_highlight(196, 162, 42, 12, -24, 0.30),
            # Sleek blue dragon fuselage + armored cream-white belly harness (tucked forelegs!)
            f'<path d="M188,248 C188,214 324,214 324,248 C330,322 302,384 256,390 C210,384 182,322 188,248 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M204,284 C208,264 304,264 308,284 C306,342 284,376 256,378 C228,376 206,342 204,284 Z" '
            f'fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M214,316 Q256,332 298,316 M224,346 Q256,360 288,346" fill="none" stroke="{S}" stroke-width="5" opacity="0.45" stroke-linecap="round"/>',
            # Swept crimson cheek-fins on Salamence's aerodynamic dragon head
            f'<polygon points="204,196 146,174 196,222" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="308,196 366,174 316,222" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="204,224 162,238 206,246" fill="{c1}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="308,224 350,238 306,246" fill="{c1}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<path d="M202,196 C206,148 306,148 310,196 L296,252 L256,266 L216,252 Z" fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            *fierce_eyes(230, 282, 206, w=28, h=16, iris=eye, sclera="#ffffff"),
            f'<path d="M226,238 L242,248 L256,238 L270,248 L286,238" fill="none" stroke="#ffffff" stroke-width="5" stroke-linecap="round"/>',
        ]
    if sid in ("m-359-mega-z", "m-445-mega-z", "m-448-mega-z"):  # Legends Z-A "Z" Megas: distinct Z-prism crest + jagged shadow-energy blades
        return mega_badge + [
            f'<polygon points="136,136 86,264 166,288" fill="{c3}" stroke="{S}" stroke-width="8"/><polygon points="376,136 426,264 346,288" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M214,88 L298,88 L214,136 L298,136" fill="none" stroke="{c3}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>',
        ] + _wrap_base(base_shapes, 0.86, 20)
    if sid in ("m-678-mega-m", "m-678-mega-f"):  # Distinct male vs female Mega Meowstic psychic ribbons
        tilt = -16 if sid.endswith("-m") else 16
        return mega_badge + [
            f'<ellipse cx="256" cy="256" rx="156" ry="52" transform="rotate({tilt} 256 256)" fill="none" stroke="{c3}" stroke-width="10" opacity="0.85"/>',
        ] + _wrap_base(base_shapes, 0.88, 12) + (
            [f'<polygon points="186,120 226,154 198,176" fill="{c2}" stroke="{S}" stroke-width="6"/><polygon points="326,120 286,154 314,176" fill="{c2}" stroke="{S}" stroke-width="6"/>']
            if sid.endswith("-m")
            else [f'<circle cx="182" cy="146" r="24" fill="{c2}" stroke="{S}" stroke-width="6"/><circle cx="330" cy="146" r="24" fill="{c2}" stroke="{S}" stroke-width="6"/>']
        )
    if sid in ("m-801-mega", "m-801-mega-vetusto"):  # Distinct Mega Magearna vs Mega Magearna Original Color
        is_orig = sid.endswith("vetusto")
        return mega_badge + [
            f'<circle cx="256" cy="264" r="148" fill="none" stroke="{c2}" stroke-width="10" stroke-dasharray="20 12"/>',
        ] + _wrap_base(base_shapes, 0.86, 16) + (
            [f'<path d="M174,316 L338,316" stroke="{c2}" stroke-width="12"/><circle cx="256" cy="316" r="22" fill="#f8fafc" stroke="{S}" stroke-width="7"/>']
            if is_orig
            else [f'<polygon points="256,102 282,138 256,158 230,138" fill="{c3}" stroke="{S}" stroke-width="6"/>']
        )
    if sid.startswith("m-978-mega-"):  # Distinct Mega Tatsugiri Curvada / Lánguida / Recta
        if "curvada" in sid:
            pose = '<path d="M124,296 Q256,104 388,296" fill="none" stroke="#facc15" stroke-width="14" stroke-linecap="round"/>'
        elif "languida" in sid:
            pose = '<path d="M124,224 Q256,376 388,224" fill="none" stroke="#f472b6" stroke-width="14" stroke-linecap="round"/>'
        else:
            pose = '<line x1="114" y1="256" x2="398" y2="256" stroke="#facc15" stroke-width="14" stroke-linecap="round"/>'
        return mega_badge + [pose] + _wrap_base(base_shapes, 0.88, 12)

    # All other Megas: compose species' OWN unique base body + archetype-tailored Mega transformation framing!
    back_layer: List[str] = []
    front_layer: List[str] = []
    if arch == "bloom":
        back_layer = [
            f'<polygon points="256,74 176,164 336,164" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="104,224 196,174 176,274" fill="{c3}" stroke="{S}" stroke-width="7"/><polygon points="408,224 316,174 336,274" fill="{c3}" stroke="{S}" stroke-width="7"/>',
        ]
    elif arch in ("dragon_wing", "raptor", "crescent_jet"):
        back_layer = [
            f'<polygon points="196,236 48,104 92,296 198,284" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="316,236 464,104 420,296 314,284" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
        ]
    elif arch == "cannon":
        back_layer = [
            f'<rect x="206" y="76" width="100" height="104" rx="20" fill="{c3}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="112" r="24" fill="#38bdf8" stroke="{S}" stroke-width="6"/>',
        ]
    elif arch in ("lancer", "blade_tail", "claw_mech"):
        back_layer = [
            f'<polygon points="154,236 52,148 118,308" fill="{c3}" stroke="{S}" stroke-width="8"/><polygon points="358,236 460,148 394,308" fill="{c3}" stroke="{S}" stroke-width="8"/>',
        ]
        front_layer = [
            f'<polygon points="256,88 272,134 256,154 240,134" fill="{c2}" stroke="{S}" stroke-width="5"/>',
        ]
    elif arch == "psychic_orb":
        back_layer = [
            f'<circle cx="122" cy="186" r="24" fill="{c3}" stroke="{S}" stroke-width="6"/><circle cx="390" cy="186" r="24" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="256" cy="112" r="26" fill="{c2}" stroke="{S}" stroke-width="6"/>',
        ]
    elif arch == "volt":
        back_layer = [
            f'<polygon points="106,164 156,214 128,236 174,286 112,246 138,224" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<polygon points="406,164 356,214 384,236 338,286 400,246 374,224" fill="{c2}" stroke="{S}" stroke-width="6"/>',
        ]
    elif arch in ("phantom", "angel_beast"):
        back_layer = [
            f'<path d="M168,246 C76,126 62,256 122,336 Z" fill="{c2}" stroke="{S}" stroke-width="8"/><path d="M344,246 C436,126 450,256 390,336 Z" fill="{c2}" stroke="{S}" stroke-width="8"/>',
        ]
    elif arch == "crystal_ring":
        back_layer = [
            f'<ellipse cx="256" cy="256" rx="166" ry="62" fill="none" stroke="{c2}" stroke-width="10"/>',
            f'<polygon points="104,242 126,214 148,242 126,270" fill="{c3}" stroke="{S}" stroke-width="6"/><polygon points="364,242 386,214 408,242 386,270" fill="{c3}" stroke="{S}" stroke-width="6"/>',
        ]
    elif arch in ("gown", "cloud_bird"):
        back_layer = [
            f'<polygon points="256,184 96,412 416,412" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round" opacity="0.88"/>',
        ]
    elif arch in ("volcano", "kaiju"):
        back_layer = [
            f'<polygon points="146,196 196,92 256,162 316,92 366,196" fill="{c3}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
        ]
    elif arch in ("twin_jaw", "winged_horn", "horned_beast"):
        back_layer = [
            f'<path d="M196,174 Q112,86 84,186 Q132,208 188,214 Z" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M316,174 Q400,86 428,186 Q380,208 324,214 Z" fill="{c2}" stroke="{S}" stroke-width="8"/>',
        ]
    elif arch == "duo":  # Mega Kangaskhan: mother + leaping joey in front!
        front_layer = [
            f'<circle cx="332" cy="348" r="40" fill="{c1}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="332" cy="364" rx="22" ry="18" fill="{c2}"/>',
            f'<circle cx="318" cy="340" r="6" fill="{eye}"/><circle cx="346" cy="340" r="6" fill="{eye}"/>',
        ]
    elif arch == "leviathan":
        back_layer = [
            f'<path d="M96,316 Q256,96 416,316" fill="none" stroke="{c2}" stroke-width="24" stroke-linecap="round"/>',
        ]
    else:  # brawler & heroic Mega aura
        back_layer = [
            f'<polygon points="174,216 96,142 138,274" fill="{c2}" stroke="{S}" stroke-width="8"/><polygon points="338,216 416,142 374,274" fill="{c2}" stroke="{S}" stroke-width="8"/>',
        ]

    return mega_badge + back_layer + _wrap_base(base_shapes, 0.88, 16) + front_layer


def build_gigamax_body(
    arch: str,
    c1: str,
    c2: str,
    c3: str,
    eye: str,
    sid: str = "",
    dex: int = 0,
    base_shapes: List[str] | None = None,
) -> List[str]:
    """Builds 100% species-recognizable colossal Gigantamax silhouettes with signature crimson Dynamax clouds."""
    clouds = [
        '<ellipse cx="256" cy="76" rx="146" ry="22" fill="none" stroke="#ef4444" stroke-width="14" opacity="0.9"/>',
        '<circle cx="156" cy="72" r="22" fill="#f43f5e" stroke="#0f172a" stroke-width="5"/>',
        '<circle cx="256" cy="62" r="26" fill="#ef4444" stroke="#0f172a" stroke-width="5"/>',
        '<circle cx="356" cy="72" r="22" fill="#f43f5e" stroke="#0f172a" stroke-width="5"/>',
    ]

    # Bespoke full-body silhouettes for the most iconic drastic Gigantamax forms
    if sid == "g-025-gmax":  # G-Max Pikachu: colossal chonky retro Pikachu with glowing lightning tail!
        return clouds + [
            # Colossal glowing lightning-bolt tail surging behind right
            f'<polygon points="316,336 376,282 352,262 436,162 414,254 446,272 344,376" fill="{c3}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="334,334 382,286 364,268 424,196 406,256 428,270 350,358" fill="{c1}" opacity="0.78"/>',
            # Long upright black-tipped Pikachu ears
            f'<path d="M196,174 L142,88 L228,154 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="142,88 184,118 164,132" fill="{S}"/>',
            f'<path d="M316,174 L370,88 L284,154 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="370,88 328,118 348,132" fill="{S}"/>',
            # Stubby feet & joyful waving paws
            f'<ellipse cx="192" cy="406" rx="34" ry="18" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="320" cy="406" rx="34" ry="18" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            # Colossal chonky pear-shaped body + glowing white-gold G-Max belly band
            f'<path d="M134,296 C134,174 188,144 256,144 C324,144 378,174 378,296 C378,382 326,412 256,412 C186,412 134,382 134,296 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9.5" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="336" rx="84" ry="52" fill="{c3}" opacity="0.88"/>',
            cel_highlight(210, 190, 30, 14, -22, 0.34),
            cel_shadow("M368,264 C380,342 332,404 256,408 C312,398 356,348 360,268 Z", 0.16),
            # Stubby chubby arms
            f'<path d="M148,274 C112,262 104,296 132,312 L162,304 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M364,274 C400,262 408,296 380,312 L350,304 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Huge rosy electric cheeks, bright cute eyes & cheerful Pikachu mouth
            f'<circle cx="182" cy="242" r="24" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="330" cy="242" r="24" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            *cute_eyes(218, 294, 212, r=14, iris=eye, sclera="#ffffff"),
            f'<polygon points="250,226 262,226 256,234" fill="{S}"/>',
            f'<path d="M234,244 Q245,254 256,244 Q267,254 278,244" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
    if sid == "g-052-gmax":  # G-Max Meowth: hilariously long towering skyscraper-cat reaching the Dynamax clouds!
        return clouds + [
            # Curled brown-tipped cat tail spiraling behind lower base
            f'<path d="M294,382 C368,386 402,326 364,298 C338,282 320,308 338,326" fill="none" stroke="{S}" stroke-width="24" stroke-linecap="round"/>',
            f'<path d="M294,382 C368,386 402,326 364,298 C338,282 320,308 338,326" fill="none" stroke="#92400e" stroke-width="13" stroke-linecap="round"/>',
            # Long towering wavy cream torso stretching from paws all the way to the clouds!
            f'<path d="M214,398 C200,322 224,254 210,168 L302,168 C288,254 312,322 298,398 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9.5" stroke-linejoin="round"/>',
            cel_shadow("M296,174 C286,254 306,322 294,396 L262,396 C282,344 276,262 284,174 Z", 0.16),
            # Tall waving arms & grounded brown-tipped cat paws
            f'<path d="M212,216 C168,204 152,236 174,256 L216,248 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M300,216 C344,204 360,236 338,256 L296,248 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<ellipse cx="222" cy="404" rx="28" ry="16" fill="#92400e" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="290" cy="404" rx="28" ry="16" fill="#92400e" stroke="{S}" stroke-width="7"/>',
            # Pointed dark-rimmed cat ears + wide cat head
            f'<polygon points="196,128 164,74 226,108" fill="#1e293b" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="316,128 348,74 286,108" fill="#1e293b" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="152" rx="68" ry="54" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            cel_highlight(228, 126, 22, 10, -20, 0.30),
            # Long dramatic curling Meowth whiskers!
            f'<path d="M188,154 L132,142 M188,172 L130,178 M324,154 L380,142 M324,172 L382,178" fill="none" stroke="{S}" stroke-width="6.5" stroke-linecap="round"/>',
            # Giant glowing golden Koban coin with radiant red kanji mark on forehead!
            f'<ellipse cx="256" cy="112" rx="22" ry="34" fill="{c2}" stroke="{S}" stroke-width="6.5"/>',
            f'<path d="M244,104 L268,104 M256,92 L256,130 M246,122 L266,122" stroke="{c3}" stroke-width="5" stroke-linecap="round"/>',
            # Glowing intense golden-red G-Max eyes + cheeky wide cat grin!
            *fierce_eyes(226, 286, 158, w=30, h=18, iris=c3, sclera="#fef08a"),
            f'<path d="M226,184 Q242,196 256,184 Q270,196 286,184" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
    if sid == "g-094-gmax":  # G-Max Gengar: colossal haunted-house portal maw sinking into the earth!
        return clouds + [
            # Jagged phantom ears & spiky haunted crown rising out of shadow floor
            f'<polygon points="154,204 102,108 202,164" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="358,204 410,108 310,164" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<polygon points="212,158 232,106 256,144 280,106 300,158" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Giant sunken phantom dome body + stubby clawed hands pressed on the ground
            f'<path d="M96,392 C92,164 420,164 416,392 C416,412 96,412 96,392 Z" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            cel_shadow("M402,226 C422,298 416,374 398,402 L338,404 C378,380 398,308 394,230 Z", 0.22),
            f'<path d="M96,356 C62,356 58,398 98,404 L134,398 L124,364 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M416,356 C450,356 454,398 414,404 L378,398 L388,364 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Glowing yellow-crimson forehead rune + sinister glowing G-Max eyes
            f'<polygon points="256,158 270,180 256,196 242,180" fill="#facc15" stroke="{S}" stroke-width="4.5"/>',
            *fierce_eyes(206, 306, 214, w=46, h=24, iris=eye, sclera="#fef08a"),
            # ENORMOUS cavernous glowing magenta portal-maw to the afterlife!
            f'<path d="M138,396 C138,256 374,256 374,396 Z" fill="#1e1b4b" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M158,392 C164,282 348,282 354,392 Z" fill="{c2}" opacity="0.88"/>',
            # Iconic blocky white haunted-house teeth lining upper archway!
            f'<polygon points="168,312 198,288 206,336 172,336" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<polygon points="218,282 248,274 248,324 216,324" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<polygon points="264,274 294,282 296,324 264,324" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<polygon points="314,288 344,312 340,336 306,336" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            # Giant lolling magenta tongue unrolling forward out of the portal!
            f'<path d="M214,372 C214,418 298,418 298,372 C298,348 214,348 214,372 Z" fill="{c2}" stroke="{S}" stroke-width="7.5"/>',
            f'<path d="M256,356 L256,396" stroke="{S}" stroke-width="4.5" opacity="0.5" stroke-linecap="round"/>',
        ]
    if sid == "g-143-gmax":  # G-Max Snorlax: colossal sleeping titan with a lush berry-tree island growing on its belly!
        return clouds + [
            # Towering lush berry-tree growing directly out of Snorlax's belly island!
            f'<path d="M236,246 L242,164 L270,164 L276,246 Z" fill="#78350f" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M188,162 C172,118 218,92 244,114 C258,94 282,94 296,114 C322,92 368,118 352,162 '
            f'C362,196 324,216 296,202 C276,216 236,216 216,202 C188,216 178,196 188,162 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Glowing red berries dotting the canopy
            f'<circle cx="218" cy="146" r="10" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="294" cy="152" r="10" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="256" cy="126" r="9" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            # Giant reclining teal-navy Snorlax body + sleepy Snorlax head on left + massive clawed feet on right!
            f'<ellipse cx="256" cy="322" rx="164" ry="88" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            cel_shadow("M410,308 C418,368 352,408 256,408 C326,400 392,366 404,312 Z", 0.20),
            # Grassy mossy island & winding dirt path covering Snorlax's giant belly!
            f'<path d="M148,284 Q256,232 364,284 Q346,342 256,346 Q166,342 148,284 Z" fill="{c2}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M226,344 Q256,304 282,256" fill="none" stroke="{c3}" stroke-width="16" stroke-linecap="round"/>',
            # Sleepy Snorlax head peeking on left side with pointed ears & happy closed eyes
            f'<polygon points="118,248 104,212 146,234" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="178,242 186,206 154,232" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<circle cx="148" cy="274" r="46" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="148" cy="284" rx="34" ry="28" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M124,274 Q134,282 144,274 M154,274 Q164,282 174,274" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
            f'<path d="M134,296 Q148,306 162,296" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
            # Huge Snorlax paws/feet propped on right with cream pads & sharp white claws
            f'<ellipse cx="378" cy="356" rx="44" ry="52" fill="{c3}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="378" cy="364" rx="22" ry="24" fill="#92400e" opacity="0.72"/>',
            f'<polygon points="354,312 362,288 374,310 388,288 398,312" fill="#ffffff" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
        ]
    if sid == "g-869-gmax":  # G-Max Alcremie: colossal 3-tier royal strawberry wedding cake!
        return clouds + [
            # Base Cake Tier 3 (wide royal cream cake with pink frosting drips & strawberry pearls)
            f'<path d="M104,334 L408,334 L400,404 C398,414 114,414 112,404 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M104,334 Q134,368 164,338 Q194,368 224,338 Q256,368 288,338 Q318,368 348,338 Q378,368 408,334 L408,318 L104,318 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<circle cx="154" cy="378" r="11" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="256" cy="380" r="11" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="358" cy="378" r="11" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            # Middle Cake Tier 2
            f'<path d="M142,258 L370,258 L364,322 L148,322 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M142,258 Q170,288 198,262 Q226,288 256,262 Q286,288 314,262 Q342,288 370,258 L370,244 L142,244 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<circle cx="198" cy="298" r="10" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="314" cy="298" r="10" fill="{c3}" stroke="{S}" stroke-width="4"/>',
            # Top Cake Tier 1 + golden star sprinkles
            f'<path d="M182,196 L330,196 L326,248 L186,248 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M182,196 Q206,220 232,198 Q256,220 280,198 Q306,220 330,196 L330,184 L182,184 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Cute Alcremie rising gracefully from the summit of the wedding cake!
            f'<path d="M214,158 C192,134 218,98 256,104 C294,98 320,134 298,158 C312,184 200,184 214,158 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Twin glossy red strawberry hair-clips!
            f'<circle cx="212" cy="130" r="16" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            f'<circle cx="300" cy="130" r="16" fill="{c3}" stroke="{S}" stroke-width="5.5"/>',
            cel_highlight(246, 122, 16, 7, -14, 0.36),
            *cute_eyes(236, 276, 154, r=10, iris=eye, sclera="#ffffff"),
            f'<path d="M246,172 Q256,180 266,172" fill="none" stroke="{S}" stroke-width="4" stroke-linecap="round"/>',
        ]
    if sid == "g-890-eternamax":  # Eternamax Eternatus: cosmic eldritch skeletal dragon-hand looming around an Infinity Core!
        return clouds + [
            # Radiant cosmic energy rings pulsing behind the colossal dragon-claw
            f'<circle cx="256" cy="284" r="158" fill="none" stroke="{c3}" stroke-width="7" stroke-dasharray="18 12" opacity="0.72"/>',
            # Five massive segmented skeletal dragon-fingers arching upward like a cosmic grasping hand!
            f'<path d="M148,368 C108,308 82,232 94,168 L126,184 C122,236 146,294 176,342 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M196,368 C178,274 166,186 184,116 L218,136 C206,204 216,278 228,348 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M242,364 L240,104 L272,104 L270,364 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M316,368 C334,274 346,186 328,116 L294,136 C306,204 296,278 284,348 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M364,368 C404,308 430,232 418,168 L386,184 C390,236 366,294 336,342 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Glowing crimson skeletal veins running up every dragon-finger
            f'<path d="M108,196 L154,328 M198,144 L214,322 M256,124 L256,316 M314,144 L298,322 M404,196 L358,328" '
            f'fill="none" stroke="{c2}" stroke-width="7.5" stroke-linecap="round"/>',
            # Sharp crystalline magenta claw-tips on all 5 fingers
            f'<polygon points="94,168 78,136 122,162" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<polygon points="184,116 176,84 216,118" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<polygon points="240,104 256,72 272,104" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<polygon points="328,116 336,84 296,118" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<polygon points="418,168 434,136 390,162" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            # Blazing central Infinity Core reactor embedded in the palm!
            f'<polygon points="256,226 334,278 308,374 204,374 178,278" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="306" r="56" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="256,262 292,306 256,350 220,306" fill="{eye}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="256" cy="306" r="14" fill="#ffffff"/>',
        ]
    if sid == "g-826-gmax":  # G-Max Orbeetle: colossal flying-saucer UFO beaming a glowing psychic tractor cone!
        return clouds + [
            # Glowing cyan tractor-beam cone projecting downward with pulsing abduction rings
            f'<polygon points="178,284 334,284 388,418 124,418" fill="{c2}" opacity="0.48"/>',
            f'<ellipse cx="256" cy="336" rx="92" ry="16" fill="none" stroke="{c2}" stroke-width="7" opacity="0.88"/>',
            f'<ellipse cx="256" cy="382" rx="116" ry="20" fill="none" stroke="{c2}" stroke-width="7" opacity="0.88"/>',
            # Dark metallic UFO underbelly + tiny Orbeetle head & intense eyes peeking underneath!
            f'<ellipse cx="256" cy="276" rx="126" ry="38" fill="#1e293b" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="256" cy="304" rx="46" ry="34" fill="#334155" stroke="{S}" stroke-width="7"/>',
            *fierce_eyes(236, 276, 302, w=24, h=14, iris=c3, sclera="#ffffff"),
            # Wide gleaming crimson ladybug-saucer upper dome carapace!
            f'<path d="M84,242 C84,132 428,132 428,242 C428,288 84,288 84,242 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9.5" stroke-linejoin="round"/>',
            cel_shadow("M416,214 C430,256 382,284 256,286 C336,280 404,254 410,218 Z", 0.20),
            cel_highlight(204, 174, 44, 15, -18, 0.34),
            # Illuminated hexagonal psychic cockpit windows & gold trim pods around the UFO rim!
            f'<polygon points="256,158 286,184 274,218 238,218 226,184" fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<circle cx="154" cy="226" r="22" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="154" cy="226" r="10" fill="{c2}"/>',
            f'<circle cx="358" cy="226" r="22" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="358" cy="226" r="10" fill="{c2}"/>',
            f'<path d="M104,252 Q256,276 408,252" fill="none" stroke="{c2}" stroke-width="8" stroke-linecap="round"/>',
        ]
    if sid == "g-841-gmax":  # G-Max Flapple: giant caramel-oozing apple tower with soaring green wyrm neck & apple-peel wings!
        return clouds + [
            # Flared red apple-peel wings gliding out from upper apple rim
            f'<path d="M174,242 C112,186 58,196 66,248 C82,276 132,286 178,274 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M338,242 C400,186 454,196 446,248 C430,276 380,286 334,274 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Giant glossy red hollow apple-cauldron base!
            f'<path d="M126,318 C126,242 386,242 386,318 C386,388 332,414 256,414 C180,414 126,388 126,318 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9.5" stroke-linejoin="round"/>',
            cel_shadow("M374,292 C388,358 338,408 256,412 C314,402 362,364 368,296 Z", 0.18),
            cel_highlight(178, 306, 20, 34, -14, 0.30),
            # Thick golden caramel-nectar oozing over the apple rim!
            f'<path d="M138,284 Q174,334 212,294 Q256,348 300,294 Q338,334 374,284 C368,254 144,254 138,284 Z" '
            f'fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Tall curving emerald wyrm neck rising out of the nectar cauldron!
            f'<path d="M226,274 C216,222 238,184 232,148 L280,148 C274,184 296,222 286,274 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Floating apple-cap crown with stem & green leaf atop Flapple's head!
            f'<path d="M206,126 C214,92 298,92 306,126 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M256,96 L264,74" stroke="#78350f" stroke-width="8" stroke-linecap="round"/>',
            f'<path d="M262,84 C284,70 302,82 286,98 Z" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            # Cute horned wyrm head + expressive eyes
            f'<ellipse cx="256" cy="148" rx="46" ry="34" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            *cute_eyes(236, 276, 146, r=10, iris=eye, sclera="#ffffff"),
            f'<path d="M242,166 Q256,174 270,166" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
    if sid == "g-842-gmax":  # G-Max Appletun: colossal sweet apple-pie cauldron overflowing with golden nectar & droopy-eared wyrm!
        return clouds + [
            # Giant glossy red apple vessel base + cozy golden lattice pie-crust rim!
            f'<path d="M118,322 C118,244 394,244 394,322 C394,392 336,416 256,416 C176,416 118,392 118,322 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9.5" stroke-linejoin="round"/>',
            cel_shadow("M382,296 C394,362 342,410 256,414 C318,404 368,366 376,300 Z", 0.18),
            cel_highlight(174, 314, 20, 34, -14, 0.30),
            # Overflowing golden caramel-nectar wave + lattice crust stripes!
            f'<path d="M132,286 Q168,342 208,298 Q256,356 304,298 Q344,342 380,286 C372,250 140,250 132,286 Z" '
            f'fill="{c3}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M168,274 L344,274 M204,262 L236,294 M276,262 L308,294" stroke="#b45309" stroke-width="4.5" opacity="0.55" stroke-linecap="round"/>',
            # Sturdy green dragon neck & leafy ruff rising from pie cauldron
            f'<path d="M214,272 L222,196 L290,196 L298,272 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Iconic drooping apple-slice ear flaps hanging warmly on both sides of Appletun's head!
            f'<path d="M212,174 C166,184 152,232 178,244 C198,244 212,224 218,204 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M300,174 C346,184 360,232 334,244 C314,244 300,224 294,204 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Apple-cap helmet with stem + gentle broad green Appletun face
            f'<path d="M202,158 C212,114 300,114 310,158 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M256,120 L264,96" stroke="#78350f" stroke-width="8" stroke-linecap="round"/>',
            f'<ellipse cx="256" cy="184" rx="54" ry="40" fill="{c2}" stroke="{S}" stroke-width="8.5"/>',
            *cute_eyes(232, 280, 182, r=11, iris=eye, sclera="#ffffff"),
            f'<path d="M238,204 Q256,216 274,204" fill="none" stroke="{S}" stroke-width="5" stroke-linecap="round"/>',
        ]
    if sid == "g-884-gmax":  # G-Max Duraludon: towering illuminated metallic skyscraper dragon!
        return clouds + [
            # Stepped architectural metallic skyscraper wings / buttresses
            f'<path d="M126,396 L126,246 L174,226 L174,396 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M386,396 L386,246 L338,226 L338,396 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Main soaring steel skyscraper tower body
            f'<path d="M168,408 L178,128 L256,94 L334,128 L344,408 Z" fill="{c1}" stroke="{S}" stroke-width="9.5" stroke-linejoin="round"/>',
            cel_shadow("M324,132 L338,406 L284,406 C310,364 318,268 320,134 Z", 0.18),
            cel_highlight(204, 178, 16, 44, 0, 0.28),
            # Illuminated electric-blue & crimson skyscraper windows!
            f'<rect x="196" y="168" width="44" height="28" rx="4" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<rect x="272" y="168" width="44" height="28" rx="4" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<rect x="196" y="216" width="44" height="28" rx="4" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<rect x="272" y="216" width="44" height="28" rx="4" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<rect x="196" y="264" width="120" height="32" rx="6" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<rect x="206" y="316" width="100" height="32" rx="6" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<rect x="224" y="366" width="64" height="40" rx="6" fill="#1e293b" stroke="{S}" stroke-width="5"/>',
            # Mechanical dragon head crown jutting out near the skyscraper summit!
            f'<polygon points="212,144 256,104 300,144 290,174 222,174" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            *fierce_eyes(236, 276, 148, w=24, h=13, iris=eye, sclera="#ffffff"),
        ]
    if sid == "g-844-gmax":  # G-Max Sandaconda: colossal spiraling desert sandstorm tornado serpent!
        return clouds + [
            # Swirling sandstorm debris vortex arcs orbiting the tornado
            f'<path d="M98,278 Q256,246 414,278" fill="none" stroke="{c2}" stroke-width="10" stroke-dasharray="18 14" opacity="0.8"/>',
            f'<path d="M126,346 Q256,318 386,346" fill="none" stroke="{c2}" stroke-width="10" stroke-dasharray="18 14" opacity="0.8"/>',
            # Four tapered coiled sand-serpent tornado tiers narrowing gracefully to the base!
            f'<path d="M174,386 C174,352 338,352 338,386 C338,414 174,414 174,386 Z" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M142,332 C142,292 370,292 370,332 C370,368 142,368 142,332 Z" fill="{c2}" stroke="{S}" stroke-width="8.5"/>',
            f'<path d="M118,270 C118,224 394,224 394,270 C394,312 118,312 118,270 Z" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M146,208 C146,166 366,166 366,208 C366,244 146,244 146,208 Z" fill="{c2}" stroke="{S}" stroke-width="8.5"/>',
            # Dark diamond desert scale bands along coils
            f'<path d="M156,266 Q256,294 356,266 M174,328 Q256,352 338,328" fill="none" stroke="{c3}" stroke-width="9" stroke-linecap="round"/>',
            cel_shadow("M376,246 C394,278 362,306 298,312 C342,298 370,278 372,248 Z", 0.18),
            # Fierce desert cobra head emerging at the tornado summit!
            f'<path d="M204,174 C204,124 308,124 308,174 L296,216 L256,228 L216,216 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            cel_highlight(234, 146, 20, 8, -14, 0.28),
            *fierce_eyes(232, 280, 168, w=26, h=15, iris=eye, sclera="#fef08a"),
            # Signature huge Sandaconda nostril cannons!
            f'<circle cx="240" cy="198" r="9" fill="{S}"/><circle cx="272" cy="198" r="9" fill="{S}"/>',
        ]
    if sid in ("g-892-gmax-brusco", "g-892-gmax-fluido"):  # Distinct Single Strike vs Rapid Strike G-Max Urshifu!
        aura_color = "#dc2626" if "brusco" in sid else "#38bdf8"
        stance_svg = (
            f'<polygon points="104,216 176,176 154,306" fill="{aura_color}" stroke="{S}" stroke-width="8"/><polygon points="408,216 336,176 358,306" fill="{aura_color}" stroke="{S}" stroke-width="8"/>'
            if "brusco" in sid
            else f'<circle cx="256" cy="264" r="154" fill="none" stroke="{aura_color}" stroke-width="14" stroke-dasharray="28 16"/>'
        )
        return clouds + [stance_svg] + _wrap_base(base_shapes, 0.86, 28)

    # All other Gigantamax forms: wrap their OWN unique species silhouette with towering G-Max props!
    gmax_props: List[str] = []
    if arch == "canopy":
        gmax_props = [f'<ellipse cx="256" cy="166" rx="164" ry="52" fill="{c2}" stroke="{S}" stroke-width="9"/>']
    elif arch in ("flame_wings", "giant_wings"):
        gmax_props = [
            f'<polygon points="178,246 42,118 82,326 196,296" fill="{c2}" stroke="{S}" stroke-width="9"/><polygon points="334,246 470,118 430,326 316,296" fill="{c2}" stroke="{S}" stroke-width="9"/>',
        ]
    elif arch == "fire_orb":
        gmax_props = [f'<circle cx="256" cy="368" r="76" fill="{c1}" stroke="{S}" stroke-width="9"/><circle cx="256" cy="368" r="44" fill="{c3}"/>']
    elif arch == "music_ring":
        gmax_props = [f'<ellipse cx="256" cy="256" rx="168" ry="62" fill="none" stroke="{c3}" stroke-width="12"/>']
    elif arch == "foam_beard":
        gmax_props = [f'<ellipse cx="256" cy="348" rx="142" ry="56" fill="{c2}" stroke="{S}" stroke-width="8"/>']
    elif arch == "mega_fluff":
        gmax_props = [f'<ellipse cx="256" cy="296" rx="154" ry="92" fill="{c2}" stroke="{S}" stroke-width="9"/>']
    elif arch == "tower":
        gmax_props = [f'<polygon points="204,256 308,256 346,422 166,422" fill="{c2}" stroke="{S}" stroke-width="9"/>']
    else:  # fortress / titan_arms
        gmax_props = [
            f'<rect x="114" y="346" width="284" height="62" rx="18" fill="{c3}" stroke="{S}" stroke-width="8" opacity="0.85"/>',
        ]
    return clouds + gmax_props + _wrap_base(base_shapes, 0.84, 30)


def build_special_body(
    arch: str,
    c1: str,
    c2: str,
    c3: str,
    eye: str,
    sid: str = "",
    dex: int = 0,
    base_shapes: List[str] | None = None,
) -> List[str]:
    """Builds 100% unique silhouettes for all 35 Special Battle & Mode Forms."""
    if sid == "s-800-ultra":  # Ultra Necrozma: blinding radiant golden light-dragon god with 4 X-prism wings!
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
            # Iconic radiant star-crest dragon head + glowing prismatic cyan/gold eyes!
            f'<polygon points="256,56 288,126 346,118 306,174 288,218 224,218 206,174 166,118 224,126" '
            f'fill="{c2}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="256,82 274,132 256,162 238,132" fill="{c3}"/>',
            f'<polygon points="218,166 248,176 238,194 222,188" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            f'<polygon points="294,166 264,176 274,194 290,188" fill="{eye}" stroke="{S}" stroke-width="4"/>',
            f'<circle cx="232" cy="176" r="4" fill="#ffffff"/><circle cx="280" cy="176" r="4" fill="#ffffff"/>',
        ]
    if sid == "s-718-completo":  # Zygarde Complete: colossal 100% ecosystem guardian mecha-titan with 4-wing hexagonal cape!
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
            f'<polygon points="196,216 316,216 296,312 256,336 216,312" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<polygon points="214,244 256,282 298,244 288,288 256,314 224,288" fill="#ffffff" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="212" cy="232" r="10" fill="{c3}" stroke="{S}" stroke-width="3.5"/>',
            f'<circle cx="300" cy="232" r="10" fill="{eye}" stroke="{S}" stroke-width="3.5"/>',
            # Crested mecha-knight head + glowing emerald hexagon visor!
            f'<polygon points="212,138 192,76 244,118 256,82 268,118 320,76 300,138" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="214,126 298,126 306,184 256,200 206,184" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<polygon points="222,152 290,152 282,174 230,174" fill="{c2}" stroke="{S}" stroke-width="4.5"/>',
            f'<circle cx="240" cy="162" r="5" fill="#ffffff"/><circle cx="272" cy="162" r="5" fill="#ffffff"/>',
        ]
    if sid == "s-718-10":  # Zygarde 10%: sleek black-and-emerald cyber-Doberman hound with flowing green scarf!
        return [
            # Flowing emerald energy-scarf streaming dramatically backward from neck!
            f'<path d="M196,226 C272,188 358,158 432,178 C398,214 336,238 256,256 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M242,226 L388,188" stroke="#ffffff" stroke-width="4.5" opacity="0.45" stroke-linecap="round"/>',
            # Sleek sprinting canine hindquarters & slender legs with glowing green hex-armor!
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
    if sid == "s-746-banco":  # Wishiwashi School Form: colossal deep-sea leviathan assembled from schooling fish!
        return [
            # Massive forked ocean tail fluke & sweeping dorsal/ventral fins
            f'<path d="M332,256 L456,138 L428,256 L456,374 L332,286 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M214,174 C242,108 312,108 326,184 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M222,346 C248,402 312,396 324,334 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            # Colossal streamlined whale-fish leviathan body assembled from armored fish-plates!
            f'<path d="M58,266 C66,158 214,132 346,186 C382,226 382,306 346,346 C214,398 76,372 58,266 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9.5" stroke-linejoin="round"/>',
            cel_highlight(186, 182, 46, 16, -12, 0.28),
            cel_shadow("M364,242 C382,298 344,358 236,374 C298,358 354,312 358,248 Z", 0.20),
            # Layered schooling-fish silhouette plates & glowing cyan seams across flank!
            f'<path d="M218,222 L268,202 L256,246 Z M278,242 L334,222 L318,268 Z M228,288 L286,274 L274,316 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<path d="M168,186 Q236,214 314,196 M174,336 Q244,312 318,326" fill="none" stroke="{c3}" stroke-width="6.5" stroke-linecap="round" opacity="0.85"/>',
            # Huge gaping armored jaw with sharp luminous fish-teeth!
            f'<path d="M64,274 L178,296 L158,342 C112,340 76,314 64,274 Z" fill="#0f172a" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="78,280 96,308 112,286 128,316 144,292 162,318 172,296" fill="{c3}" stroke="{S}" stroke-width="3.5" stroke-linejoin="round"/>',
            # Sweeping pectoral fin on side
            f'<path d="M196,296 C158,348 164,394 218,386 L246,334 Z" fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Giant glowing bioluminescent ocean eye!
            f'<circle cx="144" cy="236" r="34" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="144" cy="236" r="20" fill="{eye}"/>',
            f'<circle cx="144" cy="236" r="9" fill="#ffffff"/>',
            f'<circle cx="132" cy="222" r="5" fill="#ffffff"/>',
        ]
    if sid == "s-1024-teracristal":  # Terapagos Terastal: jeweled crystalline turtle bearing an ornate hexagonal Tera-prism dome!
        return [
            # Sparkling crystal tail & four jeweled turtle flippers
            f'<polygon points="256,374 236,416 256,404 276,416" fill="{c1}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            f'<path d="M158,224 C104,204 82,244 108,284 L164,276 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M354,224 C408,204 430,244 404,284 L348,276 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M168,326 C116,336 106,378 142,396 L186,368 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M344,326 C396,336 406,378 370,396 L326,368 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Grand jeweled hexagonal crystal carapace tessellated with sparkling Tera-type facets!
            f'<polygon points="256,144 366,204 366,326 256,386 146,326 146,204" fill="{c1}" stroke="{S}" stroke-width="9.5" stroke-linejoin="round"/>',
            # Multi-colored prismatic hexagonal Tera-type mosaic plates!
            f'<polygon points="256,144 316,204 256,265 196,204" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<polygon points="366,204 366,326 312,296 312,234" fill="{c3}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<polygon points="146,204 146,326 200,296 200,234" fill="{eye}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<polygon points="256,265 316,326 256,386 196,326" fill="{c2}" opacity="0.72" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<polygon points="256,218 296,242 296,288 256,312 216,288 216,242" fill="#e0f2fe" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<polygon points="256,236 276,265 256,294 236,265" fill="#ffffff" opacity="0.85"/>',
            # Cute crystalline Terapagos head extending proudly at top with star-crest & bright cute eyes!
            f'<polygon points="256,64 274,104 256,118 238,104" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="142" rx="46" ry="38" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            cel_highlight(236, 120, 16, 7, -18, 0.36),
            *cute_eyes(236, 276, 142, r=10.5, iris=c2, sclera="#ffffff"),
            f'<path d="M246,162 Q256,170 266,162" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
    if sid == "s-1024-astral":  # Terapagos Stellar: cosmic world-turtle floating atop a luminous planet-sphere with Tera crown!
        return [
            # Tilted cosmic planetary ring orbiting the crystalline world-globe!
            f'<ellipse cx="256" cy="316" rx="174" ry="44" transform="rotate(-12 256 316)" fill="none" stroke="{c3}" stroke-width="11"/>',
            f'<ellipse cx="256" cy="316" rx="154" ry="34" transform="rotate(10 256 316)" fill="none" stroke="{eye}" stroke-width="6" stroke-dasharray="14 10"/>',
            # Luminous faceted Terastal world-sphere below!
            f'<circle cx="256" cy="316" r="106" fill="{c1}" stroke="{S}" stroke-width="9.5"/>',
            f'<polygon points="256,216 322,262 302,356 210,356 190,262" fill="{c2}" opacity="0.58" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<polygon points="256,246 296,316 256,386 216,316" fill="{c3}" opacity="0.65" stroke="{S}" stroke-width="4.5"/>',
            cel_highlight(212, 266, 28, 14, -28, 0.36),
            # Floating prismatic Tera-shards flanking the crown
            f'<polygon points="104,174 124,154 138,184 118,204" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<polygon points="408,174 388,154 374,184 394,204" fill="{eye}" stroke="{S}" stroke-width="5"/>',
            # Hovering jeweled Stellar Crown above Terapagos's head!
            f'<polygon points="178,136 206,68 238,112 256,58 274,112 306,68 334,136 312,158 200,158" '
            f'fill="{c2}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="256,78 270,118 256,142 242,118" fill="{c3}" stroke="{S}" stroke-width="4.5"/>',
            # Radiant crystalline Terapagos floating gracefully atop the world globe!
            f'<path d="M196,218 C162,208 152,238 176,256 L212,248 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<path d="M316,218 C350,208 360,238 336,256 L300,248 Z" fill="{c1}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="202" rx="52" ry="44" fill="{c1}" stroke="{S}" stroke-width="8.5"/>',
            cel_highlight(236, 178, 18, 8, -18, 0.36),
            *cute_eyes(234, 278, 200, r=11, iris=eye, sclera="#ffffff"),
            f'<path d="M244,222 Q256,232 268,222" fill="none" stroke="{S}" stroke-width="4.5" stroke-linecap="round"/>',
        ]
    if sid == "s-658-ash":  # Ash-Greninja: massive translucent water shuriken strapped on back
        return [
            '<polygon points="256,56 292,164 402,200 292,236 256,344 220,236 110,200 220,164" fill="#38bdf8" stroke="#0f172a" stroke-width="8" opacity="0.88"/>',
        ] + _wrap_base(base_shapes, 0.86, 22)
    if sid == "s-681-filo":  # Aegislash Blade: regal vertical broadsword ghost-knight with flowing purple ribbon-arms & detached shield!
        return [
            # Flowing royal-purple spectral cloth ribbon arms sweeping dynamically outward!
            f'<path d="M224,264 C156,246 96,268 78,314 C104,332 146,322 184,304" fill="none" stroke="{S}" stroke-width="26" stroke-linecap="round"/>',
            f'<path d="M224,264 C156,246 96,268 78,314 C104,332 146,322 184,304" fill="none" stroke="{c2}" stroke-width="14" stroke-linecap="round"/>',
            f'<path d="M288,264 C356,246 416,268 434,314 C408,332 366,322 328,304" fill="none" stroke="{S}" stroke-width="26" stroke-linecap="round"/>',
            f'<path d="M288,264 C356,246 416,268 434,314 C408,332 366,322 328,304" fill="none" stroke="{c2}" stroke-width="14" stroke-linecap="round"/>',
            # Detached ornate golden kite-shield held off to the right in Blade Forme!
            f'<polygon points="374,218 436,242 426,334 374,368 322,334 312,242" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<polygon points="374,240 412,256 404,318 374,342 344,318 336,256" fill="#475569" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<polygon points="374,258 392,292 374,324 356,292" fill="{c2}"/>',
            # Tall double-edged silver broadsword blade + center bevel ridge
            f'<polygon points="244,58 288,136 276,336 212,336 200,136" fill="{c3}" stroke="{S}" stroke-width="9.5" stroke-linejoin="round"/>',
            f'<polygon points="244,58 288,136 276,336 244,336" fill="#000000" opacity="0.14"/>',
            f'<line x1="244" y1="88" x2="244" y2="318" stroke="#ffffff" stroke-width="6" opacity="0.7" stroke-linecap="round"/>',
            # Ornate golden royal crossguard + pommel hilt
            f'<path d="M156,312 C178,284 310,284 332,312 L316,342 L172,342 Z" fill="{c1}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<rect x="228" y="342" width="32" height="54" rx="10" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="244" cy="404" r="18" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            # Single piercing mystical ghost-knight eye gleaming in the blade!
            f'<ellipse cx="244" cy="212" rx="34" ry="26" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<ellipse cx="244" cy="212" rx="22" ry="16" fill="{eye}"/>',
            f'<circle cx="244" cy="212" r="9" fill="{S}"/>',
            f'<circle cx="238" cy="206" r="4.5" fill="#ffffff"/>',
        ]
    if sid == "s-901-luna-carmesi":  # Bloodmoon Ursaluna: glowing crimson full moon on forehead
        return _wrap_base(base_shapes, 0.90, 14) + [
            '<circle cx="256" cy="158" r="28" fill="#dc2626" stroke="#0f172a" stroke-width="6"/>',
            '<circle cx="256" cy="158" r="14" fill="#facc15"/>',
        ]
    if sid == "s-964-heroico":  # Palafin Hero: muscular dolphin superhero striking a heroic power stance!
        return [
            # Flowing ocean-foam superhero scarf/fins + tail fin
            f'<path d="M214,358 L168,414 L234,398 L256,418 L278,398 L344,414 L298,358 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Muscular flexed superhero dolphin arms + glowing water-ring gauntlets!
            f'<path d="M174,228 C114,218 76,258 94,306 C110,332 148,322 178,288 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<path d="M338,228 C398,218 436,258 418,306 C402,332 364,322 334,288 Z" fill="{c1}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<ellipse cx="114" cy="296" rx="24" ry="18" fill="{c2}" stroke="{S}" stroke-width="6.5"/>',
            f'<ellipse cx="398" cy="296" rx="24" ry="18" fill="{c2}" stroke="{S}" stroke-width="6.5"/>',
            # Broad heroic V-tapered swimmer torso + crisp white superhero chest harness!
            f'<path d="M158,216 L354,216 L318,376 L194,376 Z" fill="{c1}" stroke="{S}" stroke-width="9.5" stroke-linejoin="round"/>',
            cel_shadow("M344,220 L312,374 L266,374 C298,354 326,306 334,222 Z", 0.18),
            f'<polygon points="180,216 332,216 306,336 256,362 206,336" fill="{c2}" stroke="{S}" stroke-width="6.5" stroke-linejoin="round"/>',
            # Iconic pulsing magenta heart emblem right on its superhero chest!
            f'<path d="M256,316 C214,282 212,244 238,244 C250,244 256,258 256,258 C256,258 262,244 274,244 C300,244 298,282 256,316 Z" '
            f'fill="{c3}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            f'<ellipse cx="238" cy="264" rx="8" ry="5" fill="#ffffff" opacity="0.45"/>',
            # Heroic dolphin head with dorsal crest fin + white hero-mask & confident golden eyes!
            f'<path d="M256,64 C284,84 286,122 256,134 C236,122 238,88 256,64 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="166" rx="60" ry="52" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M204,162 L308,162 L292,196 L256,184 L220,196 Z" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            cel_highlight(234, 138, 22, 9, -16, 0.30),
            *fierce_eyes(230, 282, 168, w=28, h=16, iris=eye, sclera="#ffffff"),
            f'<path d="M234,198 Q256,214 278,198" fill="none" stroke="{S}" stroke-width="5.5" stroke-linecap="round"/>',
        ]
    if sid.startswith("s-1017-"):  # Distinct Ogerpon Masks (Fuente/Horno/Cimiento)
        if "fuente" in sid:
            crest = f'<path d="M168,146 Q256,64 344,146" fill="none" stroke="{c1}" stroke-width="18" stroke-linecap="round"/>'
        elif "horno" in sid:
            crest = f'<polygon points="184,154 214,74 256,126 298,74 328,154" fill="{c2}" stroke="{S}" stroke-width="8"/>'
        else:
            crest = f'<polygon points="168,154 256,74 344,154" fill="{c1}" stroke="{S}" stroke-width="9"/>'
        return [crest] + _wrap_base(base_shapes, 0.88, 16)
    if sid == "s-898-glacial":  # Calyrex Ice Rider (Glastrier icy crystal mane & blocky armored hooves)
        return [
            f'<polygon points="122,256 176,184 226,256 286,184 336,256 388,214 374,394 138,394" fill="#7dd3fc" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="256,72 316,136 256,186 196,136" fill="{c3}" stroke="{S}" stroke-width="8"/>',
        ] + _wrap_base(base_shapes, 0.66, -26)
    if sid == "s-898-espectral":  # Calyrex Shadow Rider (Spectrier ghostly flowing mane & spectral tail wisps)
        return [
            f'<path d="M114,386 C104,256 196,214 256,246 C316,214 408,256 398,386 Q342,354 296,396 Q256,356 216,396 Q170,354 114,386 Z" fill="#4c1d95" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="128" r="52" fill="{c3}" stroke="{S}" stroke-width="8"/>',
        ] + _wrap_base(base_shapes, 0.66, -26)
    if sid.startswith("s-025-") or sid == "s-172-oreja":  # Distinct Cosplay Pikachus + Spiky-Eared Pichu
        prop_map = {
            "s-025-coqueta": f'<polygon points="154,316 358,316 388,408 124,408" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            "s-025-rockera": f'<polygon points="134,196 196,236 144,296" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            "s-025-erudita": f'<rect x="196" y="102" width="120" height="24" rx="8" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            "s-025-estrella-pop": f'<polygon points="256,78 272,118 314,118 280,142 292,182 256,158 220,182 232,142 198,118 240,118" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            "s-025-aristocrata": f'<ellipse cx="256" cy="112" rx="92" ry="26" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            "s-025-enmascarada": f'<path d="M192,184 L320,184 L298,224 L214,224 Z" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            "s-172-oreja": f'<polygon points="164,132 132,76 184,112 152,154" fill="{c2}" stroke="{S}" stroke-width="6"/>',
        }
        return _wrap_base(base_shapes, 0.88, 12) + [prop_map.get(sid, "")]
    if sid == "s-555-daruma":  # Zen Mode Darmanitan: serene floating blue-stone Daruma statue with psychic aura!
        return [
            # Psychic levitation halo rings beneath floating stone Daruma
            f'<ellipse cx="256" cy="404" rx="112" ry="18" fill="none" stroke="{c2}" stroke-width="7" stroke-dasharray="14 10" opacity="0.82"/>',
            # Sculpted heavy rounded blue-stone Daruma statue body
            f'<path d="M126,284 C124,148 184,116 256,116 C328,116 388,148 386,284 C386,368 334,398 256,398 C178,398 126,368 126,284 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9.5" stroke-linejoin="round"/>',
            cel_shadow("M374,232 C388,318 344,392 256,396 C318,386 364,332 368,236 Z", 0.20),
            cel_highlight(204, 162, 34, 15, -24, 0.30),
            # Ornate carved stone Daruma face medallion & tribal belly grooves!
            f'<path d="M168,266 C168,196 344,196 344,266 C344,332 308,358 256,358 C204,358 168,332 168,266 Z" '
            f'fill="{c2}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            # Folded meditating stone forearms tucked cleanly over belly
            f'<path d="M156,318 C174,284 226,292 246,326 L236,362 C194,362 162,344 156,318 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            f'<path d="M356,318 C338,284 286,292 266,326 L276,362 C318,362 350,344 356,318 Z" fill="{c1}" stroke="{S}" stroke-width="7.5" stroke-linejoin="round"/>',
            # Flaming golden-stone Daruma eyebrows sweeping upward!
            f'<path d="M174,202 C188,162 232,168 248,198 C222,192 196,196 174,202 Z" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<path d="M338,202 C324,162 280,168 264,198 C290,192 316,196 338,202 Z" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            # Serene glowing psychic Daruma eyes & carved grin
            f'<circle cx="218" cy="236" r="18" fill="{eye}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="218" cy="236" r="7" fill="{c1}"/>',
            f'<circle cx="294" cy="236" r="18" fill="{eye}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="294" cy="236" r="7" fill="{c1}"/>',
            f'<path d="M214,274 Q256,294 298,274" fill="none" stroke="{S}" stroke-width="6.5" stroke-linecap="round"/>',
            f'<circle cx="256" cy="158" r="10" fill="{c3}" stroke="{S}" stroke-width="4"/>',
        ]
    if sid == "s-555-galar-daruma":  # Galarian Zen Mode Darmanitan: flaming icy snowman-furnace!
        return [
            # Roaring blaze flame-crown erupting dramatically atop the icy snowman head!
            f'<path d="M168,186 C158,128 198,96 220,136 C234,82 268,62 284,118 C312,86 352,126 344,186 Z" '
            f'fill="{c3}" stroke="{S}" stroke-width="8.5" stroke-linejoin="round"/>',
            f'<path d="M196,184 C194,140 226,118 240,148 C254,104 276,104 286,144 C304,126 324,148 316,184 Z" fill="{c2}"/>',
            f'<path d="M226,184 C230,152 256,136 276,156 C284,166 286,176 284,184 Z" fill="{eye}"/>',
            # Heavy stubby snow-legs & fiery fist-arms
            f'<ellipse cx="188" cy="396" rx="38" ry="20" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<ellipse cx="324" cy="396" rx="38" ry="20" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<path d="M138,266 C94,256 84,302 114,322 L148,314 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            f'<path d="M374,266 C418,256 428,302 398,322 L364,314 Z" fill="{c1}" stroke="{S}" stroke-width="8" stroke-linejoin="round"/>',
            # Blocky frosty-white snowman body cracked with blazing orange-red furnace belly!
            f'<path d="M136,222 C136,176 376,176 376,222 L382,348 C382,394 130,394 130,348 Z" '
            f'fill="{c1}" stroke="{S}" stroke-width="9.5" stroke-linejoin="round"/>',
            cel_shadow("M368,218 L376,348 C374,382 326,392 292,392 C332,378 360,348 362,220 Z", 0.16),
            # Blazing open belly-furnace core & icy blue frost seams!
            f'<polygon points="256,282 324,322 304,376 208,376 188,322" fill="{c3}" stroke="{S}" stroke-width="7" stroke-linejoin="round"/>',
            f'<polygon points="256,298 296,326 282,364 230,364 216,326" fill="{c2}"/>',
            f'<polygon points="256,314 274,336 256,356 238,336" fill="{eye}"/>',
            # Fiery blazing snowman brow + fierce glowing eyes & jagged molten grin!
            f'<path d="M168,216 L242,232 L212,202 Z M344,216 L270,232 L300,202 Z" fill="{c2}" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            *fierce_eyes(216, 296, 242, w=34, h=20, iris=c3, sclera=eye),
            f'<path d="M206,274 L224,286 L240,272 L256,286 L272,272 L288,286 L306,274" fill="none" stroke="{c3}" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"/>',
        ]
    if sid in ("s-845-tragon", "s-845-engullidor"):
        prey = (
            '<ellipse cx="256" cy="226" rx="46" ry="18" fill="#94a3b8" stroke="#0f172a" stroke-width="6"/>'
            if "tragon" in sid
            else '<circle cx="256" cy="226" r="28" fill="#facc15" stroke="#0f172a" stroke-width="6"/>'
        )
        return _wrap_base(base_shapes, 0.88, 14) + [prey]
    if sid in ("s-1007-montura", "s-1008-conduccion"):
        wheel = (
            f'<circle cx="256" cy="346" r="68" fill="{c2}" stroke="{S}" stroke-width="9"/>'
            if "montura" in sid
            else f'<ellipse cx="256" cy="346" rx="116" ry="42" fill="{c3}" stroke="{S}" stroke-width="9"/>'
        )
        return [wheel] + _wrap_base(base_shapes, 0.84, -8)

    # All remaining special forms (Keldeo Resolute, Meloetta Pirouette, Eiscue Noice, Morpeko Hangry,
    # Eternal Floette, Minior Meteor, Mimikyu Busted): distinct overlay on top of species' unique base!
    if sid == "s-774-meteorito":  # Minior Meteor Form: chunky multi-faceted asteroid rock shell with glowing fissures & peeking eyes!
        return [
            # Subtle cosmic orbit ring & tiny floating meteor pebbles
            f'<circle cx="256" cy="256" r="174" fill="none" stroke="{c3}" stroke-width="4" stroke-dasharray="10 12" opacity="0.5"/>',
            f'<polygon points="94,162 114,152 122,174 102,182" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            f'<polygon points="402,324 422,318 428,342 406,348" fill="{c2}" stroke="{S}" stroke-width="5"/>',
            # Outer faceted jagged asteroid carapace with iconic beveled rocky horn-nubs!
            f'<polygon points="256,88 338,118 394,196 382,306 324,384 202,394 126,332 114,224 166,132" '
            f'fill="{c1}" stroke="{S}" stroke-width="9.5" stroke-linejoin="round"/>',
            # Layered chiseled stone facet planes (light top-left, shadowed bottom-right!)
            f'<polygon points="256,88 338,118 296,196 208,184 166,132" fill="{c3}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="394,196 382,306 324,384 282,316 312,216" fill="{c2}" stroke="{S}" stroke-width="5.5" stroke-linejoin="round"/>',
            f'<polygon points="114,224 208,184 222,298 126,332" fill="{c2}" opacity="0.62" stroke="{S}" stroke-width="5" stroke-linejoin="round"/>',
            f'<polygon points="208,184 296,196 312,288 256,334 198,288" fill="{c1}" stroke="{S}" stroke-width="6" stroke-linejoin="round"/>',
            # Beveled impact craters on rock shell
            f'<ellipse cx="182" cy="186" rx="16" ry="12" fill="{c2}" stroke="{S}" stroke-width="4"/>',
            f'<ellipse cx="332" cy="296" rx="18" ry="13" fill="{c1}" stroke="{S}" stroke-width="4"/>',
            cel_highlight(246, 134, 28, 11, -16, 0.30),
            # Subtle glowing star-cracks along shell seams
            f'<path d="M256,192 L256,224 M218,302 L256,334 L294,302" fill="none" stroke="#fef08a" stroke-width="4.5" stroke-linecap="round" opacity="0.72"/>',
            # Iconic dark eye-slits revealing Minior's cute bright peeking eyes inside the rocky shell!
            f'<path d="M188,246 Q216,232 242,248 Q216,268 188,246 Z" fill="{eye}" stroke="{S}" stroke-width="5"/>',
            f'<path d="M324,246 Q296,232 270,248 Q296,268 324,246 Z" fill="{eye}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="214" cy="248" r="6" fill="#fef08a"/><circle cx="298" cy="248" r="6" fill="#fef08a"/>',
            f'<circle cx="212" cy="246" r="2.5" fill="#ffffff"/><circle cx="296" cy="246" r="2.5" fill="#ffffff"/>',
        ]

    if sid == "s-647-brio":
        from v4_batches.v43_forms_polish import build_v43_forms_polish_form
        is_shiny = c2.lower() == "#22c55e"
        res = build_v43_forms_polish_form("f-647-brio", c1, c2, c3, eye, shiny=is_shiny)
        if res:
            return res

    special_overlays = {
        "s-648-danza": f'<path d="M124,256 Q256,144 388,256" fill="none" stroke="{c1}" stroke-width="14" stroke-linecap="round"/>',
        "s-875-deshielo": f'<circle cx="256" cy="148" r="44" fill="{c1}" stroke="{S}" stroke-width="8"/><path d="M256,104 L256,74" stroke="{c3}" stroke-width="8"/>',
        "s-877-voraz": f'<polygon points="154,186 196,216 164,256" fill="{c3}"/><polygon points="358,186 316,216 348,256" fill="{c3}"/>',
        "s-670-eterna": f'<circle cx="348" cy="184" r="44" fill="{c3}" stroke="{S}" stroke-width="8"/><circle cx="348" cy="184" r="18" fill="{c2}"/>',
        "s-778-descubierto": '<g transform="rotate(34 256 256)"><circle cx="256" cy="166" r="46" fill="#fef08a" stroke="#0f172a" stroke-width="8"/></g>',
    }
    return _wrap_base(base_shapes, 0.88, 12) + ([special_overlays[sid]] if sid in special_overlays else [])
