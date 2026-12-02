#!/usr/bin/env python3
"""
Exports all 1,025 Pokémon Pokédex names and official Pokémon GO height/weight/xxlMultiplier
into android/app/src/main/assets/showcase_sizes.tsv for the native Android floating XXL overlay.
"""
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
POKEDEX_TS = os.path.join(ROOT, "src", "data", "pokedex.ts")
SIZES_TS = os.path.join(ROOT, "src", "data", "showcaseSizes.ts")
OUT_TSV = os.path.join(ROOT, "android", "app", "src", "main", "assets", "showcase_sizes.tsv")


def main():
    with open(POKEDEX_TS, "r", encoding="utf-8") as f:
        pokedex_src = f.read()
    with open(SIZES_TS, "r", encoding="utf-8") as f:
        sizes_src = f.read()

    m_dex = re.search(r"const\s+RAW_POKEDEX[^=]*=\s*(\[[\s\S]*?\]);", pokedex_src)
    if not m_dex:
        raise RuntimeError("Could not find RAW_POKEDEX JSON array")
    raw_pokedex = json.loads(m_dex.group(1))

    m_sizes = re.search(r"const\s+RAW_SIZES[^=]*=\s*(\{[\s\S]*?\});", sizes_src)
    if not m_sizes:
        raise RuntimeError("Could not find RAW_SIZES JSON object")
    raw_sizes = json.loads(m_sizes.group(1))

    os.makedirs(os.path.dirname(OUT_TSV), exist_ok=True)
    lines = ["dexId\tname\theightM\tweightKg\txxlMultiplier"]
    matched = 0
    for entry in raw_pokedex:
        dex_id = int(entry["id"])
        name = str(entry["n"])
        sz = raw_sizes.get(str(dex_id))
        if sz:
            matched += 1
            h = float(sz["h"])
            w = float(sz["w"])
            mult = float(sz.get("m", 1.75))
        else:
            h, w, mult = 1.0, 20.0, 1.75
        lines.append(f"{dex_id}\t{name}\t{h}\t{w}\t{mult}")

    with open(OUT_TSV, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

    print(f"Exported {len(raw_pokedex)} species ({matched} with official size data) to {OUT_TSV}")


if __name__ == "__main__":
    main()
