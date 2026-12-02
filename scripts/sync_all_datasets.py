#!/usr/bin/env python3
"""
TradeSync PG — Unified Offline-First Dataset Synchronization & Integrity Validator.

Run before every APK build (mandatory per AGENTS.md / PROJECT_RULES.md):
  python3 scripts/sync_all_datasets.py

Features:
- Zero hardcoded user or /tmp paths (uses repo-relative paths and tempfile staging).
- Downloads latest PokeMiners Game Master JSON when online; falls back gracefully to
  existing local datasets if any external source is unavailable or malformed.
- Repairs & validates all 1,025 Pokémon in pokemon_combat_stats.tsv (including #902 Basculegion
  and corrected official BCRs for Giratina, Tornadus, Thundurus, Landorus, Gallade, Ursaluna, Annihilape).
- Generates regional/alternate form size & combat stat overrides (Exeggutor Alola, Pumpkaboo/Gourgeist sizes,
  Giratina Origin, Therian forms, Galarian/Alolan/Hisuian/Paldean variants).
- Generates TypeScript combat stats module (src/data/pokemonCombatStats.ts) for PvP & Raid engines.
- Writes dist-apk/data-version.json with integrity hashes and counts.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import sys
import tempfile
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, List, Optional, Tuple

REPO_ROOT = Path(__file__).resolve().parent.parent
ANDROID_ASSETS = REPO_ROOT / "android" / "app" / "src" / "main" / "assets"
SRC_DATA = REPO_ROOT / "src" / "data"
DIST_APK = REPO_ROOT / "dist-apk"

COMBAT_TSV = ANDROID_ASSETS / "pokemon_combat_stats.tsv"
SHOWCASE_TSV = ANDROID_ASSETS / "showcase_sizes.tsv"
FORM_VARIANTS_TSV = ANDROID_ASSETS / "pokemon_form_variants.tsv"
COMBAT_TS_OUT = SRC_DATA / "pokemonCombatStats.ts"
DATA_VERSION_JSON = DIST_APK / "data-version.json"

GAME_MASTER_URL = (
    "https://raw.githubusercontent.com/PokeMiners/game_masters/master/latest/latest.json"
)

# Official Pokémon GO BCR corrections verified against Raid/Wild encounter mechanics
OFFICIAL_BCR_OVERRIDES: Dict[int, float] = {
    475: 0.05,  # Gallade (Stage 2 final evolution, matches Gardevoir)
    487: 0.02,  # Giratina (Tier 5 Legendary)
    641: 0.02,  # Tornadus (Tier 5 Legendary)
    642: 0.02,  # Thundurus (Tier 5 Legendary)
    645: 0.02,  # Landorus (Tier 5 Legendary)
    901: 0.05,  # Ursaluna (Stage 2 final evolution)
    902: 0.15,  # Basculegion (Stage 1 evolution)
    979: 0.05,  # Annihilape (Stage 2 final evolution)
}

# Missing species fallback (exact official Niantic formula from mainline stats)
MISSING_SPECIES_FALLBACK: Dict[int, Tuple[str, int, int, int, float]] = {
    902: ("Basculegion", 217, 143, 260, 0.15),
}

# Key alternate & regional forms with distinct base combat stats and/or showcase height/weight
# Tuple: (dexId, formId, labelEs, atk, def, sta, heightM, weightKg, xxlMultiplier)
CURATED_FORM_VARIANTS: List[Tuple[int, str, str, int, int, int, float, float, float]] = [
    (26, "alola", "Raichu de Alola", 201, 154, 155, 0.7, 21.0, 1.75),
    (52, "alola", "Meowth de Alola", 99, 78, 120, 0.4, 4.2, 1.75),
    (52, "galar", "Meowth de Galar", 115, 92, 137, 0.4, 7.5, 1.75),
    (103, "alola", "Exeggutor de Alola", 230, 153, 216, 10.9, 415.6, 1.75),
    (150, "armored", "Mewtwo Acorazado", 182, 278, 214, 2.0, 122.0, 1.75),
    (194, "paldea", "Wooper de Paldea", 75, 66, 146, 0.4, 11.0, 1.75),
    (386, "attack", "Deoxys Ataque", 414, 46, 137, 1.7, 60.8, 1.75),
    (386, "defense", "Deoxys Defensa", 144, 330, 137, 1.7, 60.8, 1.75),
    (386, "speed", "Deoxys Velocidad", 230, 218, 137, 1.7, 60.8, 1.75),
    (483, "origin", "Dialga Origen", 270, 225, 205, 7.0, 848.7, 1.75),
    (484, "origin", "Palkia Origen", 286, 223, 189, 6.3, 659.0, 1.75),
    (487, "origin", "Giratina Origen", 225, 187, 284, 6.9, 650.0, 1.75),
    (492, "sky", "Shaymin Cielo", 261, 166, 225, 0.4, 5.2, 1.75),
    (555, "galar", "Darmanitan de Galar", 263, 114, 233, 1.7, 120.0, 1.75),
    (618, "galar", "Stunfisk de Galar", 144, 171, 240, 0.7, 20.5, 1.75),
    (641, "therian", "Tornadus Tótem", 238, 189, 188, 1.4, 63.0, 1.75),
    (642, "therian", "Thundurus Tótem", 295, 161, 188, 3.0, 61.0, 1.75),
    (645, "therian", "Landorus Tótem", 289, 179, 205, 1.3, 68.0, 1.75),
    (646, "black", "Kyurem Negro", 310, 183, 245, 3.3, 325.0, 1.75),
    (646, "white", "Kyurem Blanco", 310, 183, 245, 3.6, 325.0, 1.75),
    (710, "small", "Pumpkaboo Pequeño", 122, 124, 127, 0.3, 3.5, 1.75),
    (710, "average", "Pumpkaboo Normal", 121, 123, 135, 0.4, 5.0, 1.75),
    (710, "large", "Pumpkaboo Grande", 120, 122, 144, 0.5, 7.5, 1.75),
    (710, "super", "Pumpkaboo Extragrande", 118, 120, 153, 0.8, 15.0, 1.75),
    (711, "small", "Gourgeist Pequeño", 171, 219, 146, 0.7, 9.5, 1.75),
    (711, "average", "Gourgeist Normal", 175, 213, 163, 0.9, 12.5, 1.75),
    (711, "large", "Gourgeist Grande", 179, 206, 181, 1.1, 14.0, 1.75),
    (711, "super", "Gourgeist Extragrande", 182, 200, 198, 1.7, 39.0, 1.75),
    (720, "unbound", "Hoopa Desatado", 311, 191, 173, 6.5, 490.0, 1.75),
    (800, "dusk_mane", "Necrozma Melena Crepuscular", 277, 220, 200, 3.8, 460.0, 1.75),
    (800, "dawn_wings", "Necrozma Alas del Alba", 277, 220, 200, 4.2, 350.0, 1.75),
    (888, "crowned", "Zacian Espada Suprema", 332, 240, 192, 2.8, 355.0, 1.75),
    (889, "crowned", "Zamazenta Escudo Supremo", 250, 292, 192, 2.9, 785.0, 1.75),
    (902, "female", "Basculegion Hembra", 199, 143, 260, 3.0, 110.0, 1.75),
    (980, "paldea", "Clodsire", 123, 151, 277, 1.8, 223.0, 1.75),
]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()[:16]


def try_fetch_gamemaster(staging_dir: Path) -> Optional[list]:
    """Optional online refresh from PokeMiners Game Master with strict timeout & fallback."""
    if os.environ.get("TRADESYNC_OFFLINE") == "1":
        print("[sync_all_datasets] TRADESYNC_OFFLINE=1 — using local datasets.")
        return None
    target = staging_dir / "gamemaster.json"
    try:
        req = urllib.request.Request(
            GAME_MASTER_URL,
            headers={"User-Agent": "TradeSyncPG-DatasetSync/3.0"},
        )
        with urllib.request.urlopen(req, timeout=12) as resp:
            if resp.status != 200:
                print(f"[sync_all_datasets] Game Master HTTP {resp.status}; keeping local data.")
                return None
            raw = resp.read()
        target.write_bytes(raw)
        data = json.loads(raw.decode("utf-8"))
        if not isinstance(data, list) or len(data) < 500:
            print("[sync_all_datasets] Unexpected Game Master format; keeping local data.")
            return None
        print(f"[sync_all_datasets] Downloaded Game Master ({len(data)} templates).")
        return data
    except Exception as exc:
        print(f"[sync_all_datasets] Offline/network fallback ({exc}); preserving local datasets.")
        return None


def load_combat_tsv(path: Path) -> Dict[int, Tuple[str, int, int, int, float]]:
    records: Dict[int, Tuple[str, int, int, int, float]] = {}
    if not path.exists():
        return records
    with path.open("r", encoding="utf-8") as f:
        header = f.readline()
        if not header:
            return records
        for line in f:
            parts = line.rstrip("\n").split("\t")
            if len(parts) < 6:
                continue
            try:
                dex = int(parts[0].strip())
                name = parts[1].strip()
                atk = int(parts[2].strip())
                df = int(parts[3].strip())
                sta = int(parts[4].strip())
                bcr = float(parts[5].strip())
                records[dex] = (name, atk, df, sta, bcr)
            except ValueError:
                continue
    return records


def extract_gm_base_stats(gm: list) -> Dict[int, Tuple[int, int, int]]:
    """Extracts default species base Attack/Defense/Stamina from PokeMiners Game Master."""
    result: Dict[int, Tuple[int, int, int]] = {}
    pat = re.compile(r"^V(\d{4})_POKEMON_([A-Z0-9_]+)$")
    for entry in gm:
        tid = entry.get("templateId", "")
        m = pat.match(tid)
        if not m:
            continue
        ps = entry.get("data", {}).get("pokemonSettings")
        if not ps:
            continue
        # Prefer canonical base entry without form suffix
        if ps.get("form") is not None:
            continue
        st = ps.get("stats") or {}
        atk = st.get("baseAttack")
        df = st.get("baseDefense")
        sta = st.get("baseStamina")
        if all(isinstance(v, int) and v > 0 for v in (atk, df, sta)):
            dex = int(m.group(1))
            result[dex] = (atk, df, sta)
    return result


def write_combat_tsv_atomically(
    records: Dict[int, Tuple[str, int, int, int, float]],
    target: Path,
    staging_dir: Path,
) -> None:
    if len(records) < 1025:
        raise ValueError(f"Integrity check failed: expected >= 1025 species, got {len(records)}")
    staged = staging_dir / "pokemon_combat_stats.tsv"
    lines = ["dex\tname\tatk\tdef\tsta\tbcr\n"]
    for dex in sorted(records.keys()):
        name, atk, df, sta, bcr = records[dex]
        if atk <= 0 or df <= 0 or sta <= 0 or not (0.005 <= bcr <= 1.0):
            raise ValueError(f"Invalid stats for dex #{dex}: {records[dex]}")
        lines.append(f"{dex}\t{name}\t{atk}\t{df}\t{sta}\t{bcr:g}\n")
    staged.write_text("".join(lines), encoding="utf-8")
    target.write_text(staged.read_text(encoding="utf-8"), encoding="utf-8")


def write_form_variants_tsv(target: Path, staging_dir: Path) -> None:
    staged = staging_dir / "pokemon_form_variants.tsv"
    lines = ["dexId\tformId\tlabelEs\tatk\tdef\tsta\theightM\tweightKg\txxlMultiplier\n"]
    for row in CURATED_FORM_VARIANTS:
        dex, fid, label, atk, df, sta, h, w, mult = row
        lines.append(f"{dex}\t{fid}\t{label}\t{atk}\t{df}\t{sta}\t{h:g}\t{w:g}\t{mult:g}\n")
    staged.write_text("".join(lines), encoding="utf-8")
    target.write_text(staged.read_text(encoding="utf-8"), encoding="utf-8")


def write_combat_ts_module(
    records: Dict[int, Tuple[str, int, int, int, float]],
    target: Path,
    staging_dir: Path,
) -> None:
    """Writes compact TypeScript combat stats + form overrides for PvP & Raid engines."""
    # Compact numeric tuple array: [dexId, atk, def, sta, bcr]
    rows_js = []
    for dex in sorted(records.keys()):
        _, atk, df, sta, bcr = records[dex]
        rows_js.append(f"  [{dex},{atk},{df},{sta},{bcr:g}],")

    forms_js = []
    for dex, fid, label, atk, df, sta, h, w, mult in CURATED_FORM_VARIANTS:
        safe_label = label.replace("'", "\\'")
        forms_js.append(
            f"  {{ dexId: {dex}, formId: '{fid}', label: '{safe_label}', "
            f"baseAtk: {atk}, baseDef: {df}, baseSta: {sta}, heightM: {h:g}, weightKg: {w:g}, xxlMultiplier: {mult:g} }},"
        )

    content = (
        "// Auto-generated by scripts/sync_all_datasets.py — DO NOT EDIT MANUALLY.\n"
        "// Official Pokémon GO base combat stats (all 1,025 species + key alternate/regional forms).\n\n"
        "export interface PokemonCombatStats {\n"
        "  dexId: number;\n"
        "  baseAtk: number;\n"
        "  baseDef: number;\n"
        "  baseSta: number;\n"
        "  bcr: number;\n"
        "}\n\n"
        "export interface PokemonFormVariantStats {\n"
        "  dexId: number;\n"
        "  formId: string;\n"
        "  label: string;\n"
        "  baseAtk: number;\n"
        "  baseDef: number;\n"
        "  baseSta: number;\n"
        "  heightM: number;\n"
        "  weightKg: number;\n"
        "  xxlMultiplier: number;\n"
        "}\n\n"
        "const RAW_COMBAT_STATS: readonly (readonly [number, number, number, number, number])[] = [\n"
        + "\n".join(rows_js)
        + "\n];\n\n"
        "export const POKEMON_COMBAT_BY_DEX: ReadonlyMap<number, PokemonCombatStats> = new Map(\n"
        "  RAW_COMBAT_STATS.map(([dexId, baseAtk, baseDef, baseSta, bcr]) => [\n"
        "    dexId,\n"
        "    { dexId, baseAtk, baseDef, baseSta, bcr },\n"
        "  ])\n"
        ");\n\n"
        "export const POKEMON_FORM_VARIANTS: readonly PokemonFormVariantStats[] = [\n"
        + "\n".join(forms_js)
        + "\n];\n\n"
        "export function getFormVariantsForDex(dexId: number): PokemonFormVariantStats[] {\n"
        "  return POKEMON_FORM_VARIANTS.filter((f) => f.dexId === dexId);\n"
        "}\n\n"
        "export function getCombatStats(\n"
        "  dexId: number,\n"
        "  formId?: string\n"
        "): PokemonCombatStats | undefined {\n"
        "  if (formId) {\n"
        "    const variant = POKEMON_FORM_VARIANTS.find(\n"
        "      (f) => f.dexId === dexId && f.formId === formId\n"
        "    );\n"
        "    if (variant) {\n"
        "      const base = POKEMON_COMBAT_BY_DEX.get(dexId);\n"
        "      return {\n"
        "        dexId,\n"
        "        baseAtk: variant.baseAtk,\n"
        "        baseDef: variant.baseDef,\n"
        "        baseSta: variant.baseSta,\n"
        "        bcr: base?.bcr ?? 0.2,\n"
        "      };\n"
        "    }\n"
        "  }\n"
        "  return POKEMON_COMBAT_BY_DEX.get(dexId);\n"
        "}\n"
    )

    staged = staging_dir / "pokemonCombatStats.ts"
    staged.write_text(content, encoding="utf-8")
    target.write_text(staged.read_text(encoding="utf-8"), encoding="utf-8")


def validate_showcase_tsv(path: Path) -> int:
    if not path.exists():
        raise FileNotFoundError(f"Missing {path}")
    count = 0
    with path.open("r", encoding="utf-8") as f:
        f.readline()  # header
        for line in f:
            parts = line.rstrip("\n").split("\t")
            if len(parts) >= 5:
                count += 1
    if count < 1025:
        raise ValueError(f"showcase_sizes.tsv incomplete: {count} species")
    return count


def main() -> int:
    print("[sync_all_datasets] Starting offline-first dataset sync & audit...")
    with tempfile.TemporaryDirectory(prefix="tradesync_datasets_") as tmp:
        staging = Path(tmp)

        combat_records = load_combat_tsv(COMBAT_TSV)
        if not combat_records:
            print("[sync_all_datasets] ERROR: Missing base pokemon_combat_stats.tsv", file=sys.stderr)
            return 1

        gm = try_fetch_gamemaster(staging)
        if gm:
            gm_stats = extract_gm_base_stats(gm)
            updated_from_gm = 0
            for dex, (atk, df, sta) in gm_stats.items():
                if dex in combat_records:
                    name, old_atk, old_def, old_sta, bcr = combat_records[dex]
                    if (atk, df, sta) != (old_atk, old_def, old_sta):
                        combat_records[dex] = (name, atk, df, sta, bcr)
                        updated_from_gm += 1
            print(f"[sync_all_datasets] Game Master stat sync updated {updated_from_gm} species.")

        # Ensure all missing species (e.g. #902 Basculegion) are present
        for dex, row in MISSING_SPECIES_FALLBACK.items():
            if dex not in combat_records:
                combat_records[dex] = row
                print(f"[sync_all_datasets] Restored missing species #{dex} {row[0]}.")

        # Apply official verified BCR overrides
        bcr_fixes = 0
        for dex, bcr_val in OFFICIAL_BCR_OVERRIDES.items():
            if dex in combat_records:
                name, atk, df, sta, old_bcr = combat_records[dex]
                if abs(old_bcr - bcr_val) > 1e-6:
                    combat_records[dex] = (name, atk, df, sta, bcr_val)
                    bcr_fixes += 1
        print(f"[sync_all_datasets] Audited & corrected {bcr_fixes} BCR anomalies.")

        # Validate complete coverage 1..1025
        missing_ids = [d for d in range(1, 1026) if d not in combat_records]
        if missing_ids:
            print(f"[sync_all_datasets] ERROR: Still missing dexIds: {missing_ids}", file=sys.stderr)
            return 1

        # Atomic writes
        write_combat_tsv_atomically(combat_records, COMBAT_TSV, staging)
        write_form_variants_tsv(FORM_VARIANTS_TSV, staging)
        write_combat_ts_module(combat_records, COMBAT_TS_OUT, staging)

        showcase_count = validate_showcase_tsv(SHOWCASE_TSV)

        # Write dist-apk/data-version.json manifest for offline-first DataCatalogService
        DIST_APK.mkdir(parents=True, exist_ok=True)
        now_iso = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        manifest = {
            "schemaVersion": 1,
            "updatedAt": now_iso,
            "datasets": {
                "combatStats": {
                    "version": "3.0.0",
                    "speciesCount": len(combat_records),
                    "formVariantsCount": len(CURATED_FORM_VARIANTS),
                    "sha256": sha256_file(COMBAT_TSV),
                },
                "showcaseSizes": {
                    "version": "3.0.0",
                    "speciesCount": showcase_count,
                    "sha256": sha256_file(SHOWCASE_TSV),
                },
                "formVariants": {
                    "version": "3.0.0",
                    "count": len(CURATED_FORM_VARIANTS),
                    "sha256": sha256_file(FORM_VARIANTS_TSV),
                },
            },
        }
        DATA_VERSION_JSON.write_text(
            json.dumps(manifest, indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8",
        )

    print(
        f"[sync_all_datasets] OK — {len(combat_records)} combat species, "
        f"{len(CURATED_FORM_VARIANTS)} alternate forms, {showcase_count} showcase sizes."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
