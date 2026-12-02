#!/usr/bin/env python3
"""
Extracts official Pokémon GO base height (m), weight (kg), XXL scale multiplier,
and primary/secondary types for all 1,025 Pokémon from PokeMiners Game Master (/tmp/gm.json).
"""
import json
import re
from pathlib import Path

TYPE_MAP = {
    "POKEMON_TYPE_NORMAL": "normal",
    "POKEMON_TYPE_FIRE": "fire",
    "POKEMON_TYPE_WATER": "water",
    "POKEMON_TYPE_ELECTRIC": "electric",
    "POKEMON_TYPE_GRASS": "grass",
    "POKEMON_TYPE_ICE": "ice",
    "POKEMON_TYPE_FIGHTING": "fighting",
    "POKEMON_TYPE_POISON": "poison",
    "POKEMON_TYPE_GROUND": "ground",
    "POKEMON_TYPE_FLYING": "flying",
    "POKEMON_TYPE_PSYCHIC": "psychic",
    "POKEMON_TYPE_BUG": "bug",
    "POKEMON_TYPE_ROCK": "rock",
    "POKEMON_TYPE_GHOST": "ghost",
    "POKEMON_TYPE_DRAGON": "dragon",
    "POKEMON_TYPE_DARK": "dark",
    "POKEMON_TYPE_STEEL": "steel",
    "POKEMON_TYPE_FAIRY": "fairy",
}

def main():
    gm = json.load(open("/tmp/gm.json"))
    by_dex = {}

    for item in gm:
        tid = item.get("templateId", "")
        ps = item.get("data", {}).get("pokemonSettings")
        if not ps:
            continue
        m = re.match(r"^V(\d{4})_POKEMON_", tid)
        if not m:
            continue
        dex = int(m.group(1))
        if dex < 1 or dex > 1025:
            continue

        # Prefer base form (no `form` or ends with _NORMAL)
        form = ps.get("form")
        is_base = (not form) or str(form).endswith("_NORMAL")
        if dex in by_dex and not is_base:
            continue

        h = ps.get("pokedexHeightM")
        w = ps.get("pokedexWeightKg")
        if not h or not w:
            continue

        t1 = TYPE_MAP.get(ps.get("type", ""), "normal")
        t2 = TYPE_MAP.get(ps.get("type2", ""), None)

        # Standard Pokémon GO XXL upper scale is 1.75 (some species like Pumpkaboo have custom obSizeSettings)
        ob = ps.get("obSizeSettings") or {}
        xxl_mult = float(ob.get("obHugeMultiplier") or 1.75)

        entry = {
            "h": round(float(h), 4),
            "w": round(float(w), 4),
            "t1": t1,
        }
        if t2:
            entry["t2"] = t2
        if abs(xxl_mult - 1.75) > 0.001:
            entry["m"] = round(xxl_mult, 3)

        by_dex[dex] = entry

    out_path = Path("/home/Blitzex/.gemini/antigravity/scratch/pogo-trade-sync/src/data/showcaseSizes.ts")
    ts = (
        "// Auto-generated from official Pokémon GO Game Master (heights, weights, types for 1–1025)\n"
        "export type PokemonTypeId =\n"
        "  | 'normal' | 'fire' | 'water' | 'electric' | 'grass' | 'ice'\n"
        "  | 'fighting' | 'poison' | 'ground' | 'flying' | 'psychic' | 'bug'\n"
        "  | 'rock' | 'ghost' | 'dragon' | 'dark' | 'steel' | 'fairy';\n\n"
        "export interface PokemonSizeData {\n"
        "  heightM: number;\n"
        "  weightKg: number;\n"
        "  xxlMultiplier: number;\n"
        "  type1: PokemonTypeId;\n"
        "  type2?: PokemonTypeId;\n"
        "}\n\n"
        "interface RawSize {\n"
        "  h: number;\n"
        "  w: number;\n"
        "  t1: PokemonTypeId;\n"
        "  t2?: PokemonTypeId;\n"
        "  m?: number;\n"
        "}\n\n"
        f"const RAW_SIZES: Record<number, RawSize> = {json.dumps(by_dex, separators=(',', ':'))};\n\n"
        "export function getPokemonSizeData(dexId: number): PokemonSizeData {\n"
        "  const raw = RAW_SIZES[dexId];\n"
        "  if (!raw) {\n"
        "    return { heightM: 1.0, weightKg: 20.0, xxlMultiplier: 1.75, type1: 'normal' };\n"
        "  }\n"
        "  return {\n"
        "    heightM: raw.h,\n"
        "    weightKg: raw.w,\n"
        "    xxlMultiplier: raw.m ?? 1.75,\n"
        "    type1: raw.t1,\n"
        "    type2: raw.t2,\n"
        "  };\n"
        "}\n\n"
        "export function getDexIdsByType(typeId: PokemonTypeId): number[] {\n"
        "  const out: number[] = [];\n"
        "  for (const [dexStr, raw] of Object.entries(RAW_SIZES)) {\n"
        "    if (raw.t1 === typeId || raw.t2 === typeId) {\n"
        "      out.push(Number(dexStr));\n"
        "    }\n"
        "  }\n"
        "  return out.sort((a, b) => a - b);\n"
        "}\n"
    )
    out_path.write_text(ts, encoding="utf-8")
    print(f"Generated showcase sizes for {len(by_dex)} species into {out_path}")

if __name__ == "__main__":
    main()
