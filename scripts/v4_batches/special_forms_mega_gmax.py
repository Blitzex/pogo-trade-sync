"""Bespoke stylized-geometric SVG generators for all Mega Evolutions, Primal Reversions, Gigantamax & Special Battle Forms."""
from __future__ import annotations
from typing import Dict, List, Tuple

S = "#0f172a"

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
    "s-647-brio":            (647,  "Keldeo Forma Brío",         ("#162e42","#fef3c7","#ef4444","#38bdf8","#facc15"), ("#163834","#fef3c7","#22c55e","#2dd4bf","#facc15"), "horned"),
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
    if sid == "m-384-mega":  # Mega Rayquaza: golden jaw streamers + emerald sky serpent
        return mega_badge + [
            f'<path d="M96,174 Q256,56 416,174" fill="none" stroke="{c2}" stroke-width="18" stroke-linecap="round"/>',
            f'<path d="M126,232 Q256,144 386,232" fill="none" stroke="{c2}" stroke-width="11" stroke-linecap="round"/>',
            f'<polygon points="154,226 48,142 104,296" fill="{c1}" stroke="{S}" stroke-width="9"/><polygon points="358,226 464,142 408,296" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M256,412 C168,358 344,284 256,192" fill="none" stroke="{c1}" stroke-width="64" stroke-linecap="round"/>',
            f'<polygon points="256,96 318,174 286,238 226,238 194,174" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="256,118 274,152 256,174 238,152" fill="{c2}"/>',
            f'<circle cx="226" cy="180" r="12" fill="{c2}"/><circle cx="286" cy="180" r="12" fill="{c2}"/>',
        ]
    if sid == "m-383-primal":  # Primal Groudon: glowing magma Omega runes
        return [
            f'<ellipse cx="256" cy="296" rx="136" ry="104" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M182,262 Q256,184 330,262 M172,320 L340,320" fill="none" stroke="{c3}" stroke-width="16" stroke-linecap="round"/>',
            f'<polygon points="146,240 84,180 124,296" fill="{c1}" stroke="{S}" stroke-width="9"/><polygon points="366,240 428,180 388,296" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="178" r="64" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M222,146 L256,120 L290,146" fill="none" stroke="{c3}" stroke-width="9" stroke-linecap="round"/>',
            f'<circle cx="226" cy="178" r="13" fill="{c3}"/><circle cx="286" cy="178" r="13" fill="{c3}"/>',
        ]
    if sid == "m-382-primal":  # Primal Kyogre: luminescent Alpha fins
        return [
            f'<path d="M164,264 L48,208 L92,332 L184,318 Z" fill="{c1}" stroke="{S}" stroke-width="10"/><path d="M348,264 L464,208 L420,332 L328,318 Z" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="276" rx="128" ry="88" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M190,262 Q256,204 322,262" fill="none" stroke="{c2}" stroke-width="16" stroke-linecap="round"/>',
            f'<circle cx="256" cy="244" r="22" fill="none" stroke="{c3}" stroke-width="8"/>',
            f'<circle cx="220" cy="242" r="13" fill="{eye}"/><circle cx="292" cy="242" r="13" fill="{eye}"/>',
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
    if sid == "m-150-mega-x":  # Mega Mewtwo X: muscular martial-arts psychic titan + shoulder pauldrons
        return mega_badge + [
            f'<ellipse cx="164" cy="242" rx="42" ry="30" fill="{c2}" stroke="{S}" stroke-width="9"/><ellipse cx="348" cy="242" rx="42" ry="30" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<path d="M188,246 L324,246 L306,402 L206,402 Z" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="222,256 290,256 256,336" fill="{c2}"/>',
            f'<polygon points="212,134 196,86 236,124" fill="{c1}" stroke="{S}" stroke-width="8"/><polygon points="300,134 316,86 276,124" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="168" r="56" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="232" cy="166" r="12" fill="{eye}"/><circle cx="280" cy="166" r="12" fill="{eye}"/>',
        ]
    if sid == "m-150-mega-y":  # Mega Mewtwo Y: sleek levitating psychic + sweeping head-tail plume
        return mega_badge + [
            f'<path d="M256,118 C362,62 436,156 382,256 C356,304 388,356 432,374" fill="none" stroke="{c2}" stroke-width="26" stroke-linecap="round"/>',
            f'<ellipse cx="256" cy="112" rx="52" ry="18" fill="none" stroke="{c2}" stroke-width="12"/>',
            f'<ellipse cx="256" cy="306" rx="58" ry="84" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="316" rx="34" ry="52" fill="{c2}"/>',
            f'<circle cx="256" cy="176" r="54" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="232" cy="174" r="13" fill="{eye}"/><circle cx="280" cy="174" r="13" fill="{eye}"/>',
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
    if sid == "m-302-mega":  # Mega Sableye: colossal ruby crystal shield
        return mega_badge + [
            f'<polygon points="256,104 386,216 334,404 178,404 126,216" fill="{c2}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<polygon points="256,128 342,216 306,368 206,368 170,216" fill="{c3}" opacity="0.55"/>',
            f'<circle cx="256" cy="186" r="54" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<polygon points="222,176 244,186 222,196" fill="{eye}"/><polygon points="290,176 268,186 290,196" fill="{eye}"/>',
        ]
    if sid == "m-080-mega":  # Mega Slowbro: giant conical hermit-shell spinning top
        return mega_badge + [
            f'<polygon points="154,186 358,186 296,412 216,412" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<path d="M174,236 Q256,262 338,236 M192,296 Q256,318 320,296 M208,354 Q256,370 304,354" fill="none" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="166" r="56" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="184" rx="34" ry="22" fill="{c3}"/>',
            f'<circle cx="234" cy="156" r="10" fill="#fff" stroke="{S}" stroke-width="4"/><circle cx="278" cy="156" r="10" fill="#fff" stroke="{S}" stroke-width="4"/>',
        ]
    if sid == "m-373-mega":  # Mega Salamence: iconic razor-red crescent delta wing
        return mega_badge + [
            f'<path d="M64,284 C112,102 400,102 448,284 C372,228 140,228 64,284 Z" fill="{c1}" stroke="{S}" stroke-width="10" stroke-linejoin="round"/>',
            f'<ellipse cx="256" cy="306" rx="76" ry="74" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="330" rx="52" ry="44" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="212" r="48" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="234" cy="208" r="10" fill="{eye}"/><circle cx="278" cy="208" r="10" fill="{eye}"/>',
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
    if sid == "g-025-gmax":
        return clouds + [
            f'<polygon points="184,176 148,96 226,156" fill="{c1}" stroke="{S}" stroke-width="9"/><polygon points="328,176 364,96 286,156" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="296" rx="134" ry="122" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="192" cy="242" r="22" fill="{c2}"/><circle cx="320" cy="242" r="22" fill="{c2}"/>',
            f'<circle cx="222" cy="212" r="13" fill="{eye}"/><circle cx="290" cy="212" r="13" fill="{eye}"/>',
        ]
    if sid == "g-052-gmax":
        return clouds + [
            f'<rect x="206" y="136" width="100" height="276" rx="46" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="148" r="64" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="116" rx="18" ry="28" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="228" cy="152" r="12" fill="{c3}"/><circle cx="284" cy="152" r="12" fill="{c3}"/>',
        ]
    if sid == "g-094-gmax":
        return clouds + [
            f'<path d="M108,396 C108,162 404,162 404,396 Z" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="316" rx="108" ry="74" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="212" cy="216" r="16" fill="{eye}"/><circle cx="300" cy="216" r="16" fill="{eye}"/>',
        ]
    if sid == "g-143-gmax":
        return clouds + [
            f'<circle cx="256" cy="176" r="56" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="316" rx="146" ry="92" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="296" rx="108" ry="56" fill="{c3}"/>',
            f'<circle cx="216" cy="296" r="10" fill="{S}"/><circle cx="296" cy="296" r="10" fill="{S}"/>',
        ]
    if sid == "g-869-gmax":
        return clouds + [
            f'<rect x="126" y="316" width="260" height="82" rx="18" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="156" y="236" width="200" height="82" rx="18" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="188" y="162" width="136" height="76" rx="18" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="146" r="34" fill="{c3}" stroke="{S}" stroke-width="7"/>',
        ]
    if sid == "g-890-eternamax":
        return clouds + [
            f'<path d="M126,386 L156,162 M196,396 L216,126 M266,396 L276,126 M336,396 L356,162 M386,386 L416,226" stroke="{c1}" stroke-width="32" stroke-linecap="round"/>',
            f'<circle cx="256" cy="296" r="78" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="296" r="36" fill="{eye}"/>',
        ]
    if sid == "g-826-gmax":
        return clouds + [
            f'<ellipse cx="256" cy="236" rx="146" ry="78" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="196,306 316,306 356,416 156,416" fill="{c2}" opacity="0.65"/>',
            f'<circle cx="212" cy="226" r="16" fill="{c3}"/><circle cx="300" cy="226" r="16" fill="{c3}"/>',
        ]
    if sid == "g-841-gmax":  # Flapple G-Max: stretched apple neck + flying wing-peels
        return clouds + [
            f'<ellipse cx="256" cy="318" rx="116" ry="86" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="234" y="154" width="44" height="106" rx="16" fill="{c2}" stroke="{S}" stroke-width="8"/>',
            f'<polygon points="154,236 74,174 114,274" fill="{c1}" stroke="{S}" stroke-width="8"/><polygon points="358,236 438,174 398,274" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="256" cy="144" r="34" fill="{c2}" stroke="{S}" stroke-width="8"/>',
        ]
    if sid == "g-842-gmax":  # Appletun G-Max: dripping caramel cauldron apple
        return clouds + [
            f'<ellipse cx="256" cy="322" rx="126" ry="84" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M144,296 Q256,342 368,296 L354,256 Q256,288 158,256 Z" fill="{c3}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="212" r="46" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="234" cy="208" r="10" fill="{eye}"/><circle cx="278" cy="208" r="10" fill="{eye}"/>',
        ]
    if sid == "g-884-gmax":  # Duraludon G-Max: glowing steel skyscraper
        return clouds + [
            f'<rect x="174" y="128" width="164" height="282" rx="14" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="206" y="164" width="38" height="32" fill="{c2}"/><rect x="268" y="164" width="38" height="32" fill="{c2}"/>',
            f'<rect x="206" y="220" width="38" height="32" fill="{c2}"/><rect x="268" y="220" width="38" height="32" fill="{c2}"/>',
            f'<rect x="206" y="276" width="100" height="32" fill="{c3}"/>',
        ]
    if sid == "g-844-gmax":  # Sandaconda G-Max: towering coiled sandstorm tornado
        return clouds + [
            f'<ellipse cx="256" cy="368" rx="122" ry="36" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="306" rx="102" ry="34" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<ellipse cx="256" cy="244" rx="82" ry="30" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="176" r="44" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="238" cy="172" r="9" fill="{eye}"/><circle cx="274" cy="172" r="9" fill="{eye}"/>',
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
    if sid == "s-800-ultra":  # Ultra Necrozma: radiant blinding light dragon
        return [
            f'<polygon points="176,246 48,116 88,316 196,296" fill="{c1}" stroke="{S}" stroke-width="10"/><polygon points="336,246 464,116 424,316 316,296" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="256,64 338,216 256,406 174,216" fill="{c2}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="256,112 296,216 256,316 216,216" fill="#fff" opacity="0.7"/>',
            f'<circle cx="232" cy="186" r="13" fill="{eye}"/><circle cx="280" cy="186" r="13" fill="{eye}"/>',
        ]
    if sid == "s-718-completo":  # Zygarde Complete: towering hexagon mecha
        return [
            f'<polygon points="156,196 58,116 96,306 176,284" fill="{c1}" stroke="{S}" stroke-width="10"/><polygon points="356,196 454,116 416,306 336,284" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="168" y="186" width="176" height="206" rx="28" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="256,226 306,276 256,326 206,276" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<circle cx="256" cy="148" r="46" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="236" cy="146" r="10" fill="{c2}"/><circle cx="276" cy="146" r="10" fill="{c2}"/>',
        ]
    if sid == "s-718-10":  # Zygarde 10%: sleek emerald-scarf Doberman hound
        return [
            f'<path d="M162,254 L352,254 L374,384 L326,384 L316,314 L196,314 L186,384 L138,384 Z" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M214,234 L368,186 L346,236 Z" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="122,196 174,136 226,184 206,246 132,236" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="164" cy="196" r="11" fill="{c2}"/>',
        ]
    if sid == "s-746-banco":  # Wishiwashi School: colossal ocean leviathan made of fish
        return [
            f'<polygon points="344,256 454,156 424,256 454,356" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="222" cy="264" rx="138" ry="96" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="164" cy="236" r="28" fill="{c2}" stroke="{S}" stroke-width="6"/><circle cx="164" cy="236" r="12" fill="#fff"/>',
        ]
    if sid == "s-1024-teracristal":  # Terapagos Terastal: jeweled 18-type hexagonal crystal shell
        return [
            f'<polygon points="256,112 376,184 376,328 256,400 136,328 136,184" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<polygon points="256,148 338,198 338,314 256,364 174,314 174,198" fill="{c2}" stroke="{S}" stroke-width="7"/>',
            f'<polygon points="256,186 302,216 302,296 256,326 210,296 210,216" fill="{c3}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="256" cy="136" r="36" fill="{c1}" stroke="{S}" stroke-width="8"/>',
            f'<circle cx="242" cy="134" r="7" fill="#fff"/><circle cx="270" cy="134" r="7" fill="#fff"/>',
        ]
    if sid == "s-1024-astral":  # Terapagos Stellar: cosmic world globe + floating jeweled crown
        return [
            f'<circle cx="256" cy="306" r="118" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="306" rx="146" ry="38" fill="none" stroke="{c3}" stroke-width="10"/>',
            f'<polygon points="184,158 214,96 256,142 298,96 328,158" fill="{c2}" stroke="{S}" stroke-width="9" stroke-linejoin="round"/>',
            f'<circle cx="256" cy="176" r="42" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="240" cy="174" r="8" fill="{c3}"/><circle cx="272" cy="174" r="8" fill="{c3}"/>',
        ]
    if sid == "s-658-ash":  # Ash-Greninja: massive translucent water shuriken strapped on back
        return [
            '<polygon points="256,56 292,164 402,200 292,236 256,344 220,236 110,200 220,164" fill="#38bdf8" stroke="#0f172a" stroke-width="8" opacity="0.88"/>',
        ] + _wrap_base(base_shapes, 0.86, 22)
    if sid == "s-681-filo":  # Aegislash Blade: vertical drawn broadsword stance
        return [
            f'<polygon points="256,64 294,148 282,366 230,366 218,148" fill="{c3}" stroke="{S}" stroke-width="10"/>',
            f'<rect x="164" y="296" width="184" height="30" rx="12" fill="{c1}" stroke="{S}" stroke-width="9"/>',
            f'<circle cx="256" cy="216" r="24" fill="{c2}" stroke="{S}" stroke-width="7"/><circle cx="256" cy="216" r="9" fill="#fff"/>',
        ]
    if sid == "s-901-luna-carmesi":  # Bloodmoon Ursaluna: glowing crimson full moon on forehead
        return _wrap_base(base_shapes, 0.90, 14) + [
            '<circle cx="256" cy="158" r="28" fill="#dc2626" stroke="#0f172a" stroke-width="6"/>',
            '<circle cx="256" cy="158" r="14" fill="#facc15"/>',
        ]
    if sid == "s-964-heroico":  # Palafin Hero: heroic broad-shouldered dolphin with glowing heart emblem
        return [
            f'<path d="M138,244 L374,244 L334,404 L178,404 Z" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="256" cy="166" r="56" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<path d="M256,318 C222,286 218,256 242,256 C252,256 256,268 256,268 C256,268 260,256 270,256 C294,256 290,286 256,318 Z" fill="{c3}" stroke="{S}" stroke-width="5"/>',
            f'<circle cx="234" cy="162" r="10" fill="{c2}"/><circle cx="278" cy="162" r="10" fill="{c2}"/>',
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
    if sid == "s-555-daruma":
        return [
            f'<ellipse cx="256" cy="276" rx="126" ry="118" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<ellipse cx="256" cy="286" rx="78" ry="64" fill="{c2}" stroke="{S}" stroke-width="6"/>',
            f'<circle cx="222" cy="242" r="14" fill="{c3}"/><circle cx="290" cy="242" r="14" fill="{c3}"/>',
        ]
    if sid == "s-555-galar-daruma":
        return [
            f'<polygon points="196,174 256,64 316,174" fill="{c2}" stroke="{S}" stroke-width="9"/>',
            f'<rect x="136" y="186" width="240" height="206" rx="54" fill="{c1}" stroke="{S}" stroke-width="10"/>',
            f'<circle cx="218" cy="256" r="16" fill="{c3}"/><circle cx="294" cy="256" r="16" fill="{c3}"/>',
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
    special_overlays = {
        "s-647-brio": f'<polygon points="256,56 278,154 234,154" fill="{c3}" stroke="{S}" stroke-width="7"/>',
        "s-648-danza": f'<path d="M124,256 Q256,144 388,256" fill="none" stroke="{c1}" stroke-width="14" stroke-linecap="round"/>',
        "s-875-deshielo": f'<circle cx="256" cy="148" r="44" fill="{c1}" stroke="{S}" stroke-width="8"/><path d="M256,104 L256,74" stroke="{c3}" stroke-width="8"/>',
        "s-877-voraz": f'<polygon points="154,186 196,216 164,256" fill="{c3}"/><polygon points="358,186 316,216 348,256" fill="{c3}"/>',
        "s-670-eterna": f'<circle cx="348" cy="184" r="44" fill="{c3}" stroke="{S}" stroke-width="8"/><circle cx="348" cy="184" r="18" fill="{c2}"/>',
        "s-774-meteorito": f'<polygon points="256,92 384,184 352,356 160,356 128,184" fill="{c1}" stroke="{S}" stroke-width="10"/>',
        "s-778-descubierto": '<g transform="rotate(34 256 256)"><circle cx="256" cy="166" r="46" fill="#fef08a" stroke="#0f172a" stroke-width="8"/></g>',
    }
    if sid == "s-774-meteorito":
        return [special_overlays[sid], f'<polygon points="256,154 316,236 256,316 196,236" fill="{c2}"/>']
    return _wrap_base(base_shapes, 0.88, 12) + ([special_overlays[sid]] if sid in special_overlays else [])
