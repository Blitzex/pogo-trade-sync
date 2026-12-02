#!/usr/bin/env python3
"""
Generates src/data/costumes.ts from official PokeMiners Game Master + Addressable Assets.
Includes every costumed Pokémon in Pokémon GO (up to 2026) with natural Spanish names
and real in-game normal + shiny costume icons.
"""
import csv
import json
import re
from pathlib import Path

SPANISH_LANG_ID = "7"
ENGLISH_LANG_ID = "9"

IGNORED_TOKENS = {
    "A",
    "CROWNED_SHIELD",
    "CROWNED_SWORD",
}

# Unreleased placeholders or non-costume elemental forms in PokeMiners Addressable Assets
IGNORED_DEX_CODES = {
    (150, "ONE_YEAR_ANNIVERSARY"),  # Unreleased Mewtwo placeholder
    (249, "ONE_YEAR_ANNIVERSARY"),  # Unreleased Lugia placeholder
    (493, "FLYING"),                # Arceus Flying-type plate form (not a balloon costume)
}

SIZE_LABELS = {
    "SMALL": "Pequeño",
    "AVERAGE": "Normal",
    "LARGE": "Grande",
    "SUPER": "Extragrande",
}

# Species-specific overrides: (dex, CODE) -> (costumeName, eventHint)
SPECIES_OVERRIDES = {
    (1, "FALL_2019"): ("Disfraz de Shedinja", "Halloween 2019"),
    (4, "FALL_2019"): ("Disfraz de Cubone", "Halloween 2019"),
    (7, "FALL_2019"): ("Disfraz de Yamask", "Halloween 2019"),
    (7, "SUMMER_2018"): ("Gafas de sol", "Día de la Comunidad / Verano"),
    (8, "SUMMER_2018"): ("Gafas de sol", "Día de la Comunidad / Verano"),
    (9, "SUMMER_2018"): ("Gafas de sol", "Día de la Comunidad / Verano"),
    (3, "COPY_2019"): ("Venusaur Clon (Película)", "Película Mewtwo Contraataca · Clones"),
    (6, "COPY_2019"): ("Charizard Clon (Película)", "Película Mewtwo Contraataca · Clones"),
    (9, "COPY_2019"): ("Blastoise Clon (Película)", "Película Mewtwo Contraataca · Clones"),
    (25, "COPY_2019"): ("Pikachu Clon (Película)", "Película Mewtwo Contraataca · Clones"),
    (150, "A"): ("Mewtwo Acorazado (Película)", "Película Mewtwo Contraataca · Clones"),
    (249, "S"): ("Lugia Oscuro Apex", "Tour de Johto · Apex"),
    (250, "S"): ("Ho-Oh Oscuro Apex", "Tour de Johto · Apex"),
    (25, "FALL_2019"): ("Disfraz de Mimikyu", "Halloween 2019"),
    (25, "VS_2019"): ("Pikachu Libre", "Liga Combates GO"),
    (25, "MAY_2019_NOEVOLVE"): ("Detective Pikachu", "Detective Pikachu"),
    (25, "ONE_YEAR_ANNIVERSARY"): ("Gorra de Ash", "1.er Aniversario"),
    (26, "ONE_YEAR_ANNIVERSARY"): ("Gorra de Ash", "1.er Aniversario"),
    (172, "ONE_YEAR_ANNIVERSARY"): ("Gorra de Ash", "1.er Aniversario"),
    (26, "FEB_2019"): ("Corona de flores", "Día de Pokémon 2019"),
    (25, "HOLIDAY_2016"): ("Gorro de Navidad (2016)", "Fiestas de Invierno"),
    (25, "HALLOWEEN_2017"): ("Sombrero de bruja", "Halloween 2017"),
    (25, "ANNIVERSARY"): ("Gorro de fiesta", "Aniversario"),
    (25, "SUMMER_2018"): ("Sombrero de paja y gafas", "Verano 2018"),
    (25, "FALL_2018"): ("Gorra Fragment", "Colaboración Fragment"),
    (25, "WINTER_2018"): ("Gorro navideño (2018)", "Invierno 2018"),
    (25, "FEB_2019"): ("Gorra de flores / Fiesta", "Día de Pokémon 2019"),
    (25, "KANTO_2020_NOEVOLVE"): ("Gorra de Charizard", "Reto Retorno Kanto 2020"),
    (25, "JOHTO_2020_NOEVOLVE"): ("Gorra de Umbreon", "Reto Retorno Johto 2020"),
    (25, "HOENN_2020_NOEVOLVE"): ("Gorra de Rayquaza", "Reto Retorno Hoenn 2020"),
    (25, "SINNOH_2020_NOEVOLVE"): ("Gorra de Lucario", "Reto Retorno Sinnoh 2020"),
    (25, "APRIL_2020_NOEVOLVE"): ("Sombrero floral de primavera", "Primavera 2020"),
    (25, "COSTUME_2020"): ("Volador con globos (4.º Aniv.)", "4.º Aniversario"),
    (25, "ADVENTURE_HAT_2020"): ("Sombrero de explorador", "Película Zarude 2020"),
    (25, "SAFARI_2020_NOEVOLVE"): ("Gorro Safari", "Zona Safari"),
    (25, "POP_STAR"): ("Estrella del Pop", "GO Fest 2021"),
    (25, "ROCK_STAR"): ("Estrella del Rock", "GO Fest 2021"),
    (25, "DOCTOR"): ("Pikachu Doctora", "Exhibiciones Poképarada"),
    (25, "HORIZONS"): ("Pikachu Capitán", "Horizontes Pokémon"),
    (25, "HORIZONS_2025_NOEVOLVE"): ("Pikachu Capitán (2025)", "Horizontes Pokémon"),
    (25, "KARIYUSHI"): ("Camisa Kariyushi (Okinawa)", "Pokémon Air Adventures"),
    (25, "JEJU"): ("Camisa de cítricos (Jeju)", "Pokémon Air Adventures"),
    (25, "DIWALI_2024"): ("Traje Sari (Diwali)", "Festival de las Luces"),
    (25, "KURTA"): ("Traje Kurta", "Evento India"),
    (25, "INDONESIA_2025_NOEVOLVE"): ("Camisa Batik (Indonesia)", "Evento Indonesia"),
    (25, "TCG_2022_NOEVOLVE"): ("Gorra JCC Pokémon", "Colaboración TCG 2022"),
    (25, "GOTOUR_2023_HAT"): ("Gorro de Bruno (Hoenn)", "GO Tour Hoenn 2023"),
    (25, "GOTOUR_2023_BANDANA"): ("Pañuelo de Aura (Hoenn)", "GO Tour Hoenn 2023"),
    (25, "GOTOUR_2024_A"): ("Gorra de León (Sinnoh)", "GO Tour Sinnoh 2024"),
    (25, "GOTOUR_2024_A_02"): ("Gorra de Maya (Sinnoh)", "GO Tour Sinnoh 2024"),
    (25, "GOTOUR_2024_B"): ("Pañuelo de Hisui (Chico)", "GO Tour Sinnoh 2024"),
    (25, "GOTOUR_2024_B_02"): ("Pañuelo de Hisui (Chica)", "GO Tour Sinnoh 2024"),
    (25, "GOTOUR_2025_A"): ("Gorra de Lucho (Teselia)", "GO Tour Teselia 2025"),
    (25, "GOTOUR_2025_A_02"): ("Gorra de Liza (Teselia)", "GO Tour Teselia 2025"),
    (25, "GOTOUR_2025_B"): ("Visera de Rizzo (Teselia)", "GO Tour Teselia 2025"),
    (25, "GOTOUR_2025_B_02"): ("Visera de Nanci (Teselia)", "GO Tour Teselia 2025"),
    (25, "GOFEST_2025_GOGGLES_RED"): ("Gafas elegantes (Rojo)", "GO Fest 2025"),
    (25, "GOFEST_2025_GOGGLES_BLUE"): ("Gafas elegantes (Azul)", "GO Fest 2025"),
    (25, "GOFEST_2025_GOGGLES_YELLOW"): ("Gafas elegantes (Amarillo)", "GO Fest 2025"),
    (25, "GOFEST_2025_MONOCLE_RED"): ("Monóculo elegante (Rojo)", "GO Fest 2025"),
    (25, "GOFEST_2025_MONOCLE_BLUE"): ("Monóculo elegante (Azul)", "GO Fest 2025"),
    (25, "GOFEST_2025_MONOCLE_YELLOW"): ("Monóculo elegante (Amarillo)", "GO Fest 2025"),
    (25, "WCS_2022"): ("Mundial Pokémon 2022", "Mundial Londres 2022"),
    (25, "WCS_2023"): ("Mundial Pokémon 2023", "Mundial Yokohama 2023"),
    (25, "WCS_2024"): ("Traje de buceo (Mundial 2024)", "Mundial Hawái 2024"),
    (25, "WCS_2025"): ("Chaqueta Universitaria (Mundial 2025)", "Mundial Anaheim 2025"),
    (25, "WCS_2026"): ("Mundial Pokémon 2026", "Mundial 2026"),
    (54, "SWIM_2025"): ("Flotador de verano", "Evento Verano 2025"),
    (77, "SPRING_2023_VALOR"): ("Collar de Candela (Valor)", "Evento Equipo Valor"),
    (78, "SPRING_2023_VALOR"): ("Collar de Candela (Valor)", "Evento Equipo Valor"),
    (79, "2020"): ("Gafas 2020", "Año Nuevo"),
    (80, "2021"): ("Gafas 2021", "Año Nuevo"),
    (199, "2022"): ("Gafas 2022", "Año Nuevo"),
    (79, "MAY_2019_NOEVOLVE"): ("Sombrero de Detective", "Evento Detective Pikachu"),
    (94, "COSTUME_2020"): ("Disfraz de Banette (Mega/Halloween)", "Halloween 2020"),
    (94, "FALL_2022_NOEVOLVE"): ("Disfraz Fiesta / Sushi", "Halloween 2022"),
    (94, "FALL_2023_NOEVOLVE"): ("Disfraz Halloween 2023", "Halloween 2023"),
    (131, "SPRING_2023_MYSTIC"): ("Lazo de Blanche (Sabiduría)", "Evento Equipo Sabiduría"),
    (131, "COSTUME_2020"): ("Lazo festivo (2020)", "Evento 2020"),
    (143, "WILDAREA_2024"): ("Chaqueta de cuero", "GO Wild Area 2024"),
    (143, "GOFEST_2022_NOEVOLVE"): ("Sombrero de cowboy", "GO Fest / Evento"),
    (143, "NIGHTCAP"): ("Gorro de dormir", "Pokémon GO Plus+"),
    (149, "FALL_2023"): ("Semana de la Moda (Gafas y pajarita)", "Fashion Week 2023"),
    (239, "SPRING_2023_INSTINCT"): ("Brazalete de Spark (Instinto)", "Evento Equipo Instinto"),
    (125, "SPRING_2023_INSTINCT"): ("Brazalete de Spark (Instinto)", "Evento Equipo Instinto"),
    (466, "SPRING_2023_INSTINCT"): ("Brazalete de Spark (Instinto)", "Evento Equipo Instinto"),
    (302, "COSTUME_2020"): ("Disfraz de Litwick", "Halloween 2020"),
    (302, "FALL_2020_NOEVOLVE"): ("Disfraz de Litwick", "Halloween 2020"),
    (870, "GOFEST_2025_TRAIN_CONDUCTOR"): ("Disfraz de revisor de tren", "GO Fest 2025"),
}

# General code dictionary -> (Spanish label, event hint)
GENERIC_MAP = {
    "NOVEMBER_2018": ("Corona de flores", "Primavera / Evento"),
    "APRIL_2020_NOEVOLVE": ("Corona de flores (Primavera)", "Primavera 2020"),
    "HORIZONS_2025_NOEVOLVE": ("Sombrero Horizontes (2025)", "Horizontes Pokémon"),
    "SPRING_2023": ("Flores de cerezo", "Primavera 2023"),
    "SPRING_2024": ("Disfraz de Primavera 2024", "Primavera 2024"),
    "SPRING_2020_NOEVOLVE": ("Gorro de Pikachu / Primavera", "Primavera 2020"),
    "SPRING_2026": ("Disfraz de Primavera 2026", "Primavera 2026"),
    "SPRING_2026_A": ("Primavera 2026 (Estilo A)", "Primavera 2026"),
    "SPRING_2026_B": ("Primavera 2026 (Estilo B)", "Primavera 2026"),
    "JAN_2020_NOEVOLVE": ("Gorro de fiesta", "Año Nuevo / Aniversario"),
    "JAN_2022_NOEVOLVE": ("Gorro / Gafas Año Nuevo 2022", "Año Nuevo 2022"),
    "JAN_2023_NOEVOLVE": ("Gorro Año Nuevo 2023", "Año Nuevo 2023"),
    "JAN_2024": ("Lazo Año Nuevo 2024", "Año Nuevo 2024"),
    "HOLIDAY_2016": ("Gorro de Navidad", "Fiestas de Invierno"),
    "HOLIDAY_2021_NOEVOLVE": ("Traje navideño (2021)", "Fiestas de Invierno 2021"),
    "HOLIDAY_2022": ("Gorro navideño (2022)", "Fiestas de Invierno 2022"),
    "HOLIDAY_2023": ("Traje navideño (2023)", "Fiestas de Invierno 2023"),
    "WINTER_2018": ("Gorro de invierno (2018)", "Invierno 2018"),
    "WINTER_2020": ("Traje de invierno (2020)", "Invierno 2020"),
    "WINTER_2024": ("Traje festivo (Invierno 2024)", "Fiestas de Invierno 2024"),
    "WINTER_2025": ("Traje festivo (Invierno 2025)", "Fiestas de Invierno 2025"),
    "HALLOWEEN_2017": ("Sombrero de bruja", "Halloween 2017"),
    "HALLOWEEN_2021_NOEVOLVE": ("Disfraz de Halloween 2021", "Halloween 2021"),
    "HALLOWEEN_2025": ("Disfraz de Halloween 2025", "Halloween 2025"),
    "HALLOWEEN_2026": ("Disfraz de Halloween 2026", "Halloween 2026"),
    "HALLOWEEN_2026_01": ("Disfraz de Halloween 2026 (Var. 1)", "Halloween 2026"),
    "A_HALLOWEEN_2026_01": ("Halloween 2026 (Var. A)", "Halloween 2026"),
    "P_HALLOWEEN_2026_01": ("Halloween 2026 (Var. P)", "Halloween 2026"),
    "FALL_2018": ("Gorra especial (2018)", "Otoño 2018"),
    "FALL_2019": ("Disfraz de Halloween 2019", "Halloween 2019"),
    "FALL_2020_NOEVOLVE": ("Disfraz de Halloween 2020", "Halloween 2020"),
    "FALL_2022": ("Disfraz de Halloween 2022", "Halloween 2022"),
    "FALL_2022_NOEVOLVE": ("Disfraz de Halloween 2022", "Halloween 2022"),
    "FALL_2023": ("Semana de la Moda 2023", "Fashion Week 2023"),
    "FALL_2023_NOEVOLVE": ("Disfraz Otoño 2023", "Otoño 2023"),
    "FALL_2024": ("Disfraz de Halloween", "Halloween 2024"),
    "FASHION_2021_NOEVOLVE": ("Semana de la Moda", "Fashion Week"),
    "FASHION_2025": ("Semana de la Moda 2025", "Fashion Week 2025"),
    "MAY_2023": ("Sombrero de explorador", "City Safari"),
    "GOFEST_2021_NOEVOLVE": ("Gorro Meloetta (GO Fest 2021)", "GO Fest 2021"),
    "GOFEST_2022": ("Bufanda de Gracidea (GO Fest 2022)", "GO Fest 2022"),
    "GOFEST_2022_NOEVOLVE": ("Disfraz GO Fest 2022", "GO Fest 2022"),
    "GOFEST_2024_STIARA": ("Corona de Sol", "GO Fest 2024"),
    "GOFEST_2024_MTIARA": ("Corona de Luna", "GO Fest 2024"),
    "GOFEST_2024_SSCARF": ("Bufanda solar", "GO Fest 2024"),
    "GOFEST_2024_MSCARF": ("Bufanda lunar", "GO Fest 2024"),
    "GOFEST_2026": ("Disfraz GO Fest 2026", "GO Fest 2026"),
    "GOFEST_2026_CAP_RED": ("Gorra GO Fest 2026 (Roja)", "GO Fest 2026"),
    "GOFEST_2026_CAP_BLUE": ("Gorra GO Fest 2026 (Azul)", "GO Fest 2026"),
    "GOFEST_2026_CAP_YELLOW": ("Gorra GO Fest 2026 (Amarilla)", "GO Fest 2026"),
    "GEMS_1_2021_NOEVOLVE": ("Corona de amatista / Diamante", "GO Fest / Tour"),
    "GEMS_2_2021_NOEVOLVE": ("Corona de perla / Zafiro", "GO Fest / Tour"),
    "ANNIVERSARY": ("Gorro de fiesta", "Aniversario"),
    "ANNIVERSARY_2022_NOEVOLVE": ("Sombrero tarta (6.º Aniv.)", "6.º Aniversario"),
    "ANNIVERSARY_2024": ("Sombrero tarta (8.º Aniv.)", "8.º Aniversario"),
    "ANNIVERSARY_2026": ("Disfraz 10.º Aniversario", "10.º Aniversario"),
    "ANNIVERSARY_2026_MALAYSIA_01": ("Aniversario 2026 (Malasia)", "Evento Regional"),
    "ANNIVERSARY_2026_PHILIPPINE_01": ("Aniversario 2026 (Filipinas)", "Evento Regional"),
    "ANNIVERSARY_2026_SINGAPORE_01": ("Aniversario 2026 (Singapur)", "Evento Regional"),
    "ANNIVERSARY_2026_TAIWAN_01": ("Aniversario 2026 (Taiwán)", "Evento Regional"),
    "ANNIVERSARY_2026_THAILAND_01": ("Aniversario 2026 (Tailandia)", "Evento Regional"),
    "FLYING": ("Volador con globos", "Pokémon Air Adventures"),
    "FLYING_01": ("Volador globos (Estilo 1)", "Pokémon Air Adventures"),
    "FLYING_02": ("Volador globos (Estilo 2)", "Pokémon Air Adventures"),
    "FLYING_03": ("Volador globos (Estilo 3)", "Pokémon Air Adventures"),
    "FLYING_04": ("Volador globos (Estilo 4)", "Pokémon Air Adventures"),
    "FLYING_5TH_ANNIV": ("Volador globo 5 (5.º Aniv.)", "5.º Aniversario"),
    "FLYING_OKINAWA": ("Volador globos (Okinawa)", "Pokémon Air Adventures"),
    "TSHIRT_01": ("Camiseta verde (Safari)", "Pokémon Air Adventures"),
    "TSHIRT_02": ("Camiseta azul (Safari)", "Pokémon Air Adventures"),
    "TSHIRT_03": ("Camiseta especial 3", "Pokémon Air Adventures"),
    "SUMMER_2018": ("Sombrero de verano", "Verano 2018"),
    "SUMMER_2023": ("Disfraz de Verano 2023", "Verano 2023"),
    "SUMMER_2023_A": ("Corona de flores (Roja)", "GO Fest 2023"),
    "SUMMER_2023_B": ("Corona de flores (Verde)", "GO Fest 2023"),
    "SUMMER_2023_C": ("Corona de flores (Azul)", "GO Fest 2023"),
    "SUMMER_2023_D": ("Corona de flores (Amarilla)", "GO Fest 2023"),
    "SUMMER_2023_E": ("Corona de flores (Rosa)", "GO Fest 2023"),
    "SUMMER_2024": ("Visera de Verano 2024", "Verano 2024"),
    "WILDAREA_2024": ("Disfraz Wild Area 2024", "GO Wild Area 2024"),
    "WILDAREA_2025": ("Disfraz Wild Area 2025", "GO Wild Area 2025"),
    "WILDAREA_2026_01": ("Disfraz Wild Area 2026", "GO Wild Area 2026"),
    "ROYAL_NOEVOLVE": ("Corona real", "Evento especial"),
    "PI": ("Gorro de Pikachu", "Evento especial"),
    "COSTUME_1": ("Gorro festivo (Clásico 1)", "Evento clásico"),
    "COSTUME_2": ("Gorro de fiesta (Clásico 2)", "Evento clásico"),
    "COPY_2019": ("Pokémon Clon", "Evento Mewtwo Acorazado"),
    "GOGGLES_2026": ("Gafas de aviador (2026)", "Evento 2026"),
    "VISOR_2026": ("Visera especial (2026)", "Evento 2026"),
    "GLASS_HELMET_2026": ("Casco espacial (2026)", "Evento 2026"),
    "FOSSIL_2026": ("Disfraz Fósil (2026)", "Evento Fósiles 2026"),
    "BB_2026": ("Uniforme Béisbol (2026)", "Colaboración 2026"),
    "COIN_A1": ("Moneda / Tesoro (Var. 1)", "Evento especial"),
    "COIN_A2_2026": ("Moneda / Tesoro (2026)", "Evento 2026"),
    "GOTOUR_2026_A": ("GO Tour 2026 (Estilo A1)", "GO Tour 2026"),
    "GOTOUR_2026_A_02": ("GO Tour 2026 (Estilo A2)", "GO Tour 2026"),
    "GOTOUR_2026_B": ("GO Tour 2026 (Estilo B1)", "GO Tour 2026"),
    "GOTOUR_2026_B_02": ("GO Tour 2026 (Estilo B2)", "GO Tour 2026"),
    "GOTOUR_2026_C": ("GO Tour 2026 (Estilo C1)", "GO Tour 2026"),
    "GOTOUR_2026_C_02": ("GO Tour 2026 (Estilo C2)", "GO Tour 2026"),
    "PXP_2026": ("Evento Especial 2026", "Evento 2026"),
    "K_2026_A_01": ("Disfraz Especial 2026", "Evento 2026"),
}

def translate_costume(dex: int, form: str, code: str) -> tuple[str, str]:
    base_code = code
    if (dex, base_code) in SPECIES_OVERRIDES:
        name, event = SPECIES_OVERRIDES[(dex, base_code)]
    elif base_code.endswith("_NOEVOLVE") and (dex, base_code[:-9]) in SPECIES_OVERRIDES:
        name, event = SPECIES_OVERRIDES[(dex, base_code[:-9])]
    elif base_code in GENERIC_MAP:
        name, event = GENERIC_MAP[base_code]
    elif base_code.endswith("_NOEVOLVE") and base_code[:-9] in GENERIC_MAP:
        name, event = GENERIC_MAP[base_code[:-9]]
    else:
        pretty = base_code.replace("_NOEVOLVE", "").replace("_", " ").title()
        name, event = (f"Disfraz {pretty}", "Evento Pokémon GO")

    if form in SIZE_LABELS:
        name = f"{name} ({SIZE_LABELS[form]})"
    elif form and form not in ("NORMAL", "ALOLA", "GALARIAN", "HISUIAN"):
        pass
    elif form == "ALOLA":
        name = f"{name} (Alola)"
    elif form == "GALARIAN":
        name = f"{name} (Galar)"
    elif form == "HISUIAN":
        name = f"{name} (Hisui)"

    return name, event

def main():
    es_names = {}
    en_names = {}
    with open("/tmp/pokemon_species_names.csv", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            sid = int(row["pokemon_species_id"])
            if row["local_language_id"] == SPANISH_LANG_ID:
                es_names[sid] = row["name"]
            elif row["local_language_id"] == ENGLISH_LANG_ID:
                en_names[sid] = row["name"]

    files = json.load(open("/tmp/pogo_addr_files.json"))
    file_set = set(files)

    gm = json.load(open("/tmp/gm.json"))
    gm_costume_forms = {}
    for item in gm:
        d = item.get("data", {})
        if "formSettings" in d:
            tid = item.get("templateId", "")
            m_tid = re.match(r"^FORMS_V(\d+)_", tid)
            dex = int(m_tid.group(1)) if m_tid else None
            for f in d["formSettings"].get("forms", []):
                if f.get("isCostume") and dex:
                    gm_costume_forms.setdefault(dex, set()).add(f["form"].upper())

    c_pat = re.compile(r"^pm(\d+)(?:\.f([A-Za-z0-9_]+))?\.c([A-Za-z0-9_]+)\.icon\.png$")
    f_pat = re.compile(r"^pm(\d+)\.f([A-Za-z0-9_]+)\.icon\.png$")

    raw_items = []
    seen_keys = set()

    for fn in sorted(files):
        if ".g2." in fn or ".s." in fn:
            continue

        m = c_pat.match(fn)
        if m:
            dex = int(m.group(1))
            form = (m.group(2) or "").upper()
            code = m.group(3).upper()
            if code in IGNORED_TOKENS or (dex, code) in IGNORED_DEX_CODES:
                continue
            if code == "ONE_YEAR_ANNIVERSARY" and dex not in (25, 26, 172):
                continue
            # Deduplicate _NOEVOLVE if identical base exists for same dex+form
            base_no = code[:-9] if code.endswith("_NOEVOLVE") else code
            dedup_key = (dex, form, base_no)
            if dedup_key in seen_keys:
                continue
            seen_keys.add(dedup_key)
            shiny_fn = fn.replace(".icon.png", ".s.icon.png")
            raw_items.append((dex, form, code, fn, shiny_fn if shiny_fn in file_set else None))
            continue

        m2 = f_pat.match(fn)
        if m2:
            dex = int(m2.group(1))
            form = m2.group(2).upper()
            special_iconic = (dex, form) in ((150, "A"), (249, "S"), (250, "S"))
            if (form in IGNORED_TOKENS and not special_iconic) or (dex, form) in IGNORED_DEX_CODES:
                continue
            is_gm_c = any(gf == form or gf.endswith("_" + form) for gf in gm_costume_forms.get(dex, set()))
            event_kw = special_iconic or any(k in form for k in [
                "COSTUME","FALL_","WINTER_","SPRING_","SUMMER_","HOLIDAY","PARTY","ANNIV",
                "HALLOWEEN","FASHION","GOFEST","GOTOUR","WILDAREA","WCS_","FLYING","TSHIRT",
                "KARIYUSHI","POP_STAR","ROCK_STAR","DOCTOR","DIWALI","SARI","KURTA","SWIM_",
                "ADVENTURE_HAT","CLONE","COPY_","VS_","NIGHTCAP","HORIZON","CAPTAIN","SAFARI",
                "FOSSIL_20","BB_20","TIARA","CROWN","NOEVOLVE","GOGGLES_20","VISOR_20","GLASS_HELMET",
                "COIN_A","PXP_20","K_2026","2020","2021","2022"
            ])
            if is_gm_c or event_kw:
                base_no = form[:-9] if form.endswith("_NOEVOLVE") else form
                dedup_key = (dex, "", base_no)
                if dedup_key in seen_keys:
                    continue
                seen_keys.add(dedup_key)
                shiny_fn = fn.replace(".icon.png", ".s.icon.png")
                raw_items.append((dex, "", form, fn, shiny_fn if shiny_fn in file_set else None))

    # Build final compact items
    # Preserve backwards-compatible IDs for key iconic items
    LEGACY_ID_MAP = {
        (143, "", "WILDAREA_2024"): "snorlax-chaqueta",
        (143, "", "GOFEST_2022_NOEVOLVE"): "snorlax-cowboy",
        (143, "", "NIGHTCAP"): "snorlax-gorro-dormir",
        (724, "", "FALL_2024"): "decidueye-halloween",
        (722, "", "FALL_2024"): "rowlet-halloween",
        (25, "", "ONE_YEAR_ANNIVERSARY"): "pikachu-gorra-ash",
        (25, "", "HALLOWEEN_2017"): "pikachu-bruja",
    }

    catalog = []
    used_ids = set()
    raw_items.sort(key=lambda x: (x[0], x[1], x[2]))

    for dex, form, code, icon_fn, shiny_fn in raw_items:
        species_name = es_names.get(dex) or en_names.get(dex) or f"Pokémon #{dex}"
        costume_name, event_hint = translate_costume(dex, form, code)
        cid = LEGACY_ID_MAP.get((dex, form, code))
        if not cid:
            slug = f"c-{dex}-{form.lower() + '-' if form else ''}{code.lower()}"
            cid = re.sub(r"[^a-z0-9-]+", "-", slug)
        if cid in used_ids:
            cid = f"{cid}-{len(used_ids)}"
        used_ids.add(cid)

        entry = {
            "id": cid,
            "d": dex,
            "p": species_name,
            "c": costume_name,
            "e": event_hint,
            "i": icon_fn,
        }
        if shiny_fn:
            entry["s"] = shiny_fn
        catalog.append(entry)

    out_path = Path("/home/Blitzex/.gemini/antigravity/scratch/pogo-trade-sync/src/data/costumes.ts")
    ts = (
        "// Auto-generated from official Pokémon GO Game Master & PokeMiners Addressable Assets\n"
        "export type CostumeStatus = 'wanted' | 'obtained' | 'ignored';\n\n"
        "export interface CostumeItem {\n"
        "  id: string;\n"
        "  dexId: number;\n"
        "  pokemonName: string;\n"
        "  costumeName: string;\n"
        "  eventHint: string;\n"
        "  iconFile?: string;\n"
        "  shinyIconFile?: string;\n"
        "  isCustom?: boolean;\n"
        "}\n\n"
        "interface RawCostume {\n"
        "  id: string;\n"
        "  d: number;\n"
        "  p: string;\n"
        "  c: string;\n"
        "  e: string;\n"
        "  i?: string;\n"
        "  s?: string;\n"
        "}\n\n"
        "const POGO_ASSETS_BASE =\n"
        "  'https://raw.githubusercontent.com/PokeMiners/pogo_assets/master/Images/Pokemon%20-%20256x256/Addressable%20Assets/';\n\n"
        "export function getCostumeIconUrl(item: CostumeItem, shiny = false): string | null {\n"
        "  const file = shiny ? (item.shinyIconFile ?? item.iconFile) : item.iconFile;\n"
        "  return file ? `${POGO_ASSETS_BASE}${encodeURIComponent(file)}` : null;\n"
        "}\n\n"
        f"const RAW_COSTUMES: RawCostume[] = {json.dumps(catalog, ensure_ascii=False, separators=(',', ':'))};\n\n"
        "export const DEFAULT_COSTUMES: CostumeItem[] = RAW_COSTUMES.map((r) => ({\n"
        "  id: r.id,\n"
        "  dexId: r.d,\n"
        "  pokemonName: r.p,\n"
        "  costumeName: r.c,\n"
        "  eventHint: r.e,\n"
        "  iconFile: r.i,\n"
        "  shinyIconFile: r.s,\n"
        "}));\n"
    )
    out_path.write_text(ts, encoding="utf-8")
    species_count = len({c["d"] for c in catalog})
    print(f"Generated {len(catalog)} costumes across {species_count} species into {out_path}")

if __name__ == "__main__":
    main()
