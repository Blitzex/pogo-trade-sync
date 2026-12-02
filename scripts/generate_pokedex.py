#!/usr/bin/env python3
"""Generate compact TypeScript Pokédex data from PokeAPI CSVs."""
import csv
import json
from pathlib import Path

SPANISH_LANG_ID = "7"
ENGLISH_LANG_ID = "9"

REGION_BY_GEN = {
    1: "Kanto",
    2: "Johto",
    3: "Hoenn",
    4: "Sinnoh",
    5: "Teselia",
    6: "Kalos",
    7: "Alola",
    8: "Galar",
    9: "Paldea",
}

# Known special form / gender / regional note presets used in Pokémon GO trade filters
FORM_SUGGESTIONS = {
    19: ["kanto", "alola"],
    20: ["kanto", "alola"],
    26: ["kanto", "alola"],
    27: ["kanto", "alola"],
    28: ["kanto", "alola"],
    37: ["kanto", "alola"],
    38: ["kanto", "alola"],
    50: ["kanto", "alola"],
    51: ["kanto", "alola"],
    52: ["kanto", "alola", "galar"],
    53: ["kanto", "alola"],
    58: ["kanto", "hisui"],
    59: ["kanto", "hisui"],
    74: ["kanto", "alola"],
    75: ["kanto", "alola"],
    76: ["kanto", "alola"],
    77: ["kanto", "galar"],
    78: ["kanto", "galar"],
    79: ["kanto", "galar"],
    80: ["kanto", "galar"],
    83: ["kanto", "galar"],
    88: ["kanto", "alola"],
    89: ["kanto", "alola"],
    100: ["kanto", "hisui"],
    101: ["kanto", "hisui"],
    103: ["kanto", "alola"],
    105: ["kanto", "alola"],
    110: ["kanto", "galar"],
    122: ["kanto", "galar"],
    128: ["kanto", "paldea", "combate", "ardiente", "acuática"],
    144: ["kanto", "galar"],
    145: ["kanto", "galar"],
    146: ["kanto", "galar"],
    194: ["johto", "paldea"],
    199: ["johto", "galar"],
    211: ["johto", "hisui"],
    215: ["johto", "hisui", "macho", "hembra"],
    222: ["johto", "galar"],
    263: ["hoenn", "galar"],
    264: ["hoenn", "galar"],
    351: ["normal", "sol", "lluvia", "hielo"],
    386: ["normal", "ataque", "defensa", "velocidad"],
    412: ["planta", "arena", "basura", "macho", "hembra"],
    413: ["planta", "arena", "basura"],
    421: ["encapuchado", "soleado"],
    422: ["oeste", "este"],
    423: ["oeste", "este"],
    479: ["normal", "calor", "lavado", "frío", "ventilador", "corte"],
    550: ["roja", "azul", "blanca"],
    554: ["teselia", "galar"],
    555: ["teselia", "galar"],
    562: ["teselia", "galar"],
    570: ["teselia", "hisui"],
    571: ["teselia", "hisui"],
    585: ["primavera", "verano", "otoño", "invierno"],
    586: ["primavera", "verano", "otoño", "invierno"],
    592: ["macho", "hembra"],
    593: ["macho", "hembra"],
    618: ["teselia", "galar"],
    641: ["avatar", "tótem"],
    642: ["avatar", "tótem"],
    645: ["avatar", "tótem"],
    667: ["macho", "hembra"],
    668: ["macho", "hembra"],
    669: ["roja", "amarilla", "naranja", "azul", "blanca"],
    670: ["roja", "amarilla", "naranja", "azul", "blanca"],
    671: ["roja", "amarilla", "naranja", "azul", "blanca"],
    676: ["salvaje", "corazón", "estrella", "rombo", "señorita", "dama", "aristócrata", "kabuki", "faraón"],
    677: ["macho", "hembra"],
    678: ["macho", "hembra"],
    705: ["kalos", "hisui"],
    706: ["kalos", "hisui"],
    710: ["pequeño", "normal", "grande", "extragrande"],
    711: ["pequeño", "normal", "grande", "extragrande"],
    713: ["kalos", "hisui"],
    724: ["alola", "hisui"],
    741: ["apasionado", "animado", "plácido", "refinado"],
    745: ["diurno", "nocturno", "crepuscular"],
    876: ["macho", "hembra"],
    905: ["avatar", "tótem"],
    916: ["macho", "hembra"],
    931: ["verde", "azul", "amarillo", "blanco"],
    978: ["curvada", "lánguida", "recta"],
}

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

    species_list = []
    with open("/tmp/pokemon_species.csv", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            sid = int(row["id"])
            gen = int(row["generation_id"])
            region = "Hisui" if 899 <= sid <= 905 else REGION_BY_GEN.get(gen, "Otros")
            chain = int(row["evolution_chain_id"]) if row["evolution_chain_id"] else sid
            is_leg = row["is_legendary"] == "1"
            is_myth = row["is_mythical"] == "1"
            name = es_names.get(sid) or en_names.get(sid) or row["identifier"].title()
            item = {
                "id": sid,
                "n": name,
                "r": region,
                "c": chain,
            }
            if is_leg:
                item["l"] = 1
            if is_myth:
                item["m"] = 1
            if sid in FORM_SUGGESTIONS:
                item["f"] = FORM_SUGGESTIONS[sid]
            species_list.append(item)

    species_list.sort(key=lambda x: x["id"])

    out_path = Path("/home/Blitzex/.gemini/antigravity/scratch/pogo-trade-sync/src/data/pokedex.ts")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    ts_content = (
        "// Auto-generated from official PokéAPI species CSV (1–1025)\n"
        "export type RegionName =\n"
        "  | 'Kanto'\n"
        "  | 'Johto'\n"
        "  | 'Hoenn'\n"
        "  | 'Sinnoh'\n"
        "  | 'Teselia'\n"
        "  | 'Kalos'\n"
        "  | 'Alola'\n"
        "  | 'Galar'\n"
        "  | 'Hisui'\n"
        "  | 'Paldea';\n\n"
        "export interface PokemonSpecies {\n"
        "  id: number;\n"
        "  name: string;\n"
        "  region: RegionName;\n"
        "  chainId: number;\n"
        "  isLegendary?: boolean;\n"
        "  isMythical?: boolean;\n"
        "  formSuggestions?: string[];\n"
        "}\n\n"
        "export const REGIONS: RegionName[] = [\n"
        "  'Kanto', 'Johto', 'Hoenn', 'Sinnoh', 'Teselia',\n"
        "  'Kalos', 'Alola', 'Galar', 'Hisui', 'Paldea',\n"
        "];\n\n"
        "interface RawSpecies {\n"
        "  id: number;\n"
        "  n: string;\n"
        "  r: RegionName;\n"
        "  c: number;\n"
        "  l?: number;\n"
        "  m?: number;\n"
        "  f?: string[];\n"
        "}\n\n"
        f"const RAW_POKEDEX: RawSpecies[] = {json.dumps(species_list, ensure_ascii=False, separators=(',', ':'))};\n\n"
        "export const POKEDEX: PokemonSpecies[] = RAW_POKEDEX.map((p) => ({\n"
        "  id: p.id,\n"
        "  name: p.n,\n"
        "  region: p.r,\n"
        "  chainId: p.c,\n"
        "  isLegendary: p.l === 1,\n"
        "  isMythical: p.m === 1,\n"
        "  formSuggestions: p.f,\n"
        "}));\n\n"
        "export const POKEDEX_BY_ID: ReadonlyMap<number, PokemonSpecies> = new Map(\n"
        "  POKEDEX.map((p) => [p.id, p])\n"
        ");\n\n"
        "export const EVOLUTION_CHAINS: ReadonlyMap<number, number[]> = (() => {\n"
        "  const map = new Map<number, number[]>();\n"
        "  for (const p of POKEDEX) {\n"
        "    const list = map.get(p.chainId) ?? [];\n"
        "    list.push(p.id);\n"
        "    map.set(p.chainId, list);\n"
        "  }\n"
        "  return map;\n"
        "})();\n\n"
        "export function getPokemonSpriteUrl(dexId: number, shiny = false): string {\n"
        "  return shiny\n"
        "    ? `https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/shiny/${dexId}.png`\n"
        "    : `https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/${dexId}.png`;\n"
        "}\n\n"
        "export function formatDexNumber(dexId: number): string {\n"
        "  return dexId < 1000 ? String(dexId).padStart(3, '0') : String(dexId);\n"
        "}\n"
    )
    out_path.write_text(ts_content, encoding="utf-8")
    print(f"Generated {len(species_list)} species into {out_path}")

if __name__ == "__main__":
    main()
