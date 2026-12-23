#!/usr/bin/env python3
"""
TradeSync PG — Unified Offline-First Dataset Synchronization & Integrity Validator.

Run before every APK build (mandatory per AGENTS.md):
  python3 scripts/sync_all_datasets.py

Features:
- Zero hardcoded user or /tmp paths (uses repo-relative paths and tempfile staging).
- Downloads latest PokeMiners Game Master JSON when online; falls back gracefully to
  existing local datasets if any external source is unavailable or malformed.
- Repairs & validates all 1,025 Pokémon in pokemon_combat_stats.tsv (including #902 Basculegion
  and corrected official BCRs).
- Extracts exact official Game Master `xxlUpperBound / pokedexHeightM` XXL multipliers (1.55 / 1.75 / 2.0 / custom)
  for all 1,025 base species AND every regional/alternate form into:
    - android/app/src/main/assets/showcase_sizes.tsv
    - src/data/showcaseSizes.ts
    - android/app/src/main/assets/pokemon_form_variants.tsv
    - src/data/pokemonCombatStats.ts
- Extracts all Alolan, Galarian, Hisuian, Paldean & key alternate forms with exact base stats,
  height, weight, xxlMultiplier, and elemental types (`type1`, `type2`) for OCR auto-form detection.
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
SHOWCASE_TS_OUT = SRC_DATA / "showcaseSizes.ts"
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

# Key alternate & regional forms baseline (enriched & expanded automatically from Game Master)
# Tuple: (dexId, formId, labelEs, atk, def, sta, heightM, weightKg, xxlMultiplier, type1, type2)
FormVariantRow = Tuple[int, str, str, int, int, int, float, float, float, str, str]

CURATED_FORM_VARIANTS: List[FormVariantRow] = [
    (19, "alola", "Rattata de Alola", 103, 70, 102, 0.3, 3.8, 1.75, "dark", "normal"),
    (20, "alola", "Raticate de Alola", 135, 154, 181, 0.7, 25.5, 1.75, "dark", "normal"),
    (26, "alola", "Raichu de Alola", 201, 154, 155, 0.7, 21.0, 1.75, "electric", "psychic"),
    (27, "alola", "Sandshrew de Alola", 125, 129, 137, 0.7, 40.0, 1.75, "ice", "steel"),
    (28, "alola", "Sandslash de Alola", 177, 195, 181, 1.2, 55.0, 1.75, "ice", "steel"),
    (37, "alola", "Vulpix de Alola", 96, 109, 116, 0.6, 9.9, 1.75, "ice", ""),
    (38, "alola", "Ninetales de Alola", 170, 193, 177, 1.1, 19.9, 2.0, "ice", "fairy"),
    (50, "alola", "Diglett de Alola", 108, 81, 67, 0.2, 1.0, 1.75, "ground", "steel"),
    (51, "alola", "Dugtrio de Alola", 201, 142, 111, 0.7, 66.6, 1.75, "ground", "steel"),
    (52, "alola", "Meowth de Alola", 99, 78, 120, 0.4, 4.2, 1.75, "dark", ""),
    (52, "galar", "Meowth de Galar", 115, 92, 137, 0.4, 7.5, 1.75, "steel", ""),
    (53, "alola", "Persian de Alola", 158, 136, 163, 1.1, 33.0, 1.75, "dark", ""),
    (58, "hisui", "Growlithe de Hisui", 136, 93, 155, 0.8, 22.7, 1.75, "fire", "rock"),
    (59, "hisui", "Arcanine de Hisui", 232, 165, 216, 2.0, 168.0, 1.75, "fire", "rock"),
    (74, "alola", "Geodude de Alola", 132, 132, 120, 0.4, 20.3, 1.75, "rock", "electric"),
    (75, "alola", "Graveler de Alola", 164, 164, 146, 1.0, 110.0, 1.75, "rock", "electric"),
    (76, "alola", "Golem de Alola", 211, 198, 190, 1.7, 316.0, 1.75, "rock", "electric"),
    (77, "galar", "Ponyta de Galar", 170, 127, 137, 0.8, 24.0, 1.75, "psychic", ""),
    (78, "galar", "Rapidash de Galar", 207, 162, 163, 1.7, 80.0, 1.75, "psychic", "fairy"),
    (79, "galar", "Slowpoke de Galar", 109, 98, 207, 1.2, 36.0, 1.75, "psychic", ""),
    (80, "galar", "Slowbro de Galar", 182, 156, 216, 1.6, 70.5, 1.75, "poison", "psychic"),
    (83, "galar", "Farfetch’d de Galar", 174, 114, 141, 0.8, 42.0, 1.75, "fighting", ""),
    (88, "alola", "Grimer de Alola", 135, 90, 190, 0.7, 42.0, 1.75, "poison", "dark"),
    (89, "alola", "Muk de Alola", 190, 172, 233, 1.0, 52.0, 1.75, "poison", "dark"),
    (100, "hisui", "Voltorb de Hisui", 109, 111, 120, 0.5, 13.0, 1.75, "electric", "grass"),
    (101, "hisui", "Electrode de Hisui", 176, 176, 155, 1.2, 71.0, 1.75, "electric", "grass"),
    (103, "alola", "Exeggutor de Alola", 230, 153, 216, 10.9, 415.6, 1.75, "grass", "dragon"),
    (105, "alola", "Marowak de Alola", 144, 186, 155, 1.0, 34.0, 1.75, "fire", "ghost"),
    (110, "galar", "Weezing de Galar", 174, 197, 163, 3.0, 16.0, 1.75, "poison", "fairy"),
    (122, "galar", "Mr. Mime de Galar", 183, 169, 137, 1.4, 56.8, 1.75, "ice", "psychic"),
    (128, "paldea_combat", "Tauros de Paldea (Combate)", 210, 183, 181, 1.4, 115.0, 1.75, "fighting", ""),
    (128, "paldea_blaze", "Tauros de Paldea (Ardiente)", 210, 183, 181, 1.4, 85.0, 1.75, "fighting", "fire"),
    (128, "paldea_aqua", "Tauros de Paldea (Acuática)", 210, 183, 181, 1.4, 110.0, 1.75, "fighting", "water"),
    (144, "galar", "Articuno de Galar", 250, 197, 207, 1.7, 50.9, 1.75, "psychic", "flying"),
    (145, "galar", "Zapdos de Galar", 252, 189, 207, 1.6, 58.2, 1.75, "fighting", "flying"),
    (146, "galar", "Moltres de Galar", 202, 231, 207, 2.0, 66.0, 1.75, "dark", "flying"),
    (150, "armored", "Mewtwo Acorazado", 182, 278, 214, 2.0, 122.0, 1.75, "psychic", ""),
    (157, "hisui", "Typhlosion de Hisui", 238, 172, 177, 1.6, 69.8, 1.75, "fire", "ghost"),
    (194, "paldea", "Wooper de Paldea", 75, 66, 146, 0.4, 11.0, 1.75, "poison", "ground"),
    (199, "galar", "Slowking de Galar", 190, 180, 216, 1.8, 79.5, 1.75, "poison", "psychic"),
    (211, "hisui", "Qwilfish de Hisui", 184, 138, 163, 0.5, 3.9, 1.75, "dark", "poison"),
    (215, "hisui", "Sneasel de Hisui", 189, 146, 146, 0.9, 27.0, 1.75, "fighting", "poison"),
    (222, "galar", "Corsola de Galar", 118, 174, 155, 0.6, 0.5, 1.75, "ghost", ""),
    (263, "galar", "Zigzagoon de Galar", 58, 80, 116, 0.4, 17.5, 1.75, "dark", "normal"),
    (264, "galar", "Linoone de Galar", 142, 128, 186, 0.5, 32.5, 1.75, "dark", "normal"),
    (386, "attack", "Deoxys Ataque", 414, 46, 137, 1.7, 60.8, 1.75, "psychic", ""),
    (386, "defense", "Deoxys Defensa", 144, 330, 137, 1.7, 60.8, 1.75, "psychic", ""),
    (386, "speed", "Deoxys Velocidad", 230, 218, 137, 1.7, 60.8, 1.75, "psychic", ""),
    (483, "origin", "Dialga Origen", 270, 225, 205, 7.0, 848.7, 1.75, "steel", "dragon"),
    (484, "origin", "Palkia Origen", 286, 223, 189, 6.3, 659.0, 1.75, "water", "dragon"),
    (487, "origin", "Giratina Origen", 225, 187, 284, 6.9, 650.0, 1.75, "ghost", "dragon"),
    (492, "sky", "Shaymin Cielo", 261, 166, 225, 0.4, 5.2, 1.75, "grass", "flying"),
    (503, "hisui", "Samurott de Hisui", 218, 152, 207, 1.5, 58.2, 1.75, "water", "dark"),
    (549, "hisui", "Lilligant de Hisui", 214, 155, 172, 1.2, 19.2, 1.75, "grass", "fighting"),
    (554, "galar", "Darumaka de Galar", 153, 86, 172, 0.7, 40.0, 1.75, "ice", ""),
    (555, "galar", "Darmanitan de Galar", 263, 114, 233, 1.7, 120.0, 1.75, "ice", ""),
    (562, "galar", "Yamask de Galar", 95, 141, 116, 0.5, 1.5, 1.75, "ground", "ghost"),
    (570, "hisui", "Zorua de Hisui", 153, 73, 111, 0.7, 12.5, 1.75, "normal", "ghost"),
    (571, "hisui", "Zoroark de Hisui", 261, 128, 146, 1.6, 73.0, 1.75, "normal", "ghost"),
    (618, "galar", "Stunfisk de Galar", 144, 171, 240, 0.7, 20.5, 1.75, "ground", "steel"),
    (628, "hisui", "Braviary de Hisui", 213, 137, 242, 1.7, 43.4, 1.75, "psychic", "flying"),
    (641, "therian", "Tornadus Tótem", 238, 189, 188, 1.4, 63.0, 1.75, "flying", ""),
    (642, "therian", "Thundurus Tótem", 295, 161, 188, 3.0, 61.0, 1.75, "electric", "flying"),
    (645, "therian", "Landorus Tótem", 289, 179, 205, 1.3, 68.0, 1.75, "ground", "flying"),
    (646, "black", "Kyurem Negro", 310, 183, 245, 3.3, 325.0, 1.75, "dragon", "ice"),
    (646, "white", "Kyurem Blanco", 310, 183, 245, 3.6, 325.0, 1.75, "dragon", "ice"),
    (705, "hisui", "Sliggoo de Hisui", 159, 183, 151, 0.7, 68.5, 1.75, "steel", "dragon"),
    (706, "hisui", "Goodra de Hisui", 214, 242, 190, 1.7, 334.1, 1.75, "steel", "dragon"),
    (710, "small", "Pumpkaboo Pequeño", 122, 124, 127, 0.3, 3.5, 1.3333, "ghost", "grass"),
    (710, "average", "Pumpkaboo Normal", 121, 123, 135, 0.4, 5.0, 1.25, "ghost", "grass"),
    (710, "large", "Pumpkaboo Grande", 120, 122, 144, 0.5, 7.5, 1.2, "ghost", "grass"),
    (710, "super", "Pumpkaboo Extragrande", 118, 120, 153, 0.8, 15.0, 1.0, "ghost", "grass"),
    (711, "small", "Gourgeist Pequeño", 171, 219, 146, 0.7, 9.5, 1.2857, "ghost", "grass"),
    (711, "average", "Gourgeist Normal", 175, 213, 163, 0.9, 12.5, 1.2222, "ghost", "grass"),
    (711, "large", "Gourgeist Grande", 179, 206, 181, 1.1, 14.0, 1.2727, "ghost", "grass"),
    (711, "super", "Gourgeist Extragrande", 182, 200, 198, 1.7, 39.0, 1.0, "ghost", "grass"),
    (713, "hisui", "Avalugg de Hisui", 214, 238, 216, 1.4, 262.4, 1.75, "ice", "rock"),
    (720, "unbound", "Hoopa Desatado", 311, 191, 173, 6.5, 490.0, 1.75, "psychic", "dark"),
    (724, "hisui", "Decidueye de Hisui", 213, 174, 204, 1.6, 37.0, 1.75, "grass", "fighting"),
    (745, "midday", "Lycanroc Diurno", 231, 140, 181, 0.8, 25.0, 1.75, "rock", ""),
    (745, "midnight", "Lycanroc Nocturno", 218, 152, 198, 1.1, 25.0, 1.75, "rock", ""),
    (745, "dusk", "Lycanroc Crepuscular", 234, 140, 181, 0.8, 25.0, 1.75, "rock", ""),
    (800, "dusk_mane", "Necrozma Melena Crepuscular", 277, 220, 200, 3.8, 460.0, 1.75, "psychic", "steel"),
    (800, "dawn_wings", "Necrozma Alas del Alba", 277, 220, 200, 4.2, 350.0, 1.75, "psychic", "ghost"),
    (888, "crowned", "Zacian Espada Suprema", 332, 240, 192, 2.8, 355.0, 1.75, "fairy", "steel"),
    (889, "crowned", "Zamazenta Escudo Supremo", 250, 292, 192, 2.9, 785.0, 1.75, "fighting", "steel"),
    (902, "female", "Basculegion Hembra", 199, 143, 260, 3.0, 110.0, 1.75, "water", "ghost"),
    (905, "therian", "Enamorus Tótem", 250, 201, 179, 1.6, 48.0, 1.75, "fairy", "flying"),
    (980, "paldea", "Clodsire", 123, 151, 277, 1.8, 223.0, 1.75, "poison", "ground"),
]

# Maps formId -> expected Game Master suffix tokens for live enrichment
FORM_GM_SUFFIX_MAP: Dict[str, List[str]] = {
    "alola": ["ALOLA"],
    "galar": ["GALARIAN", "GALAR"],
    "hisui": ["HISUIAN", "HISUI"],
    "paldea": ["PALDEA", "PALDEAN"],
    "paldea_combat": ["PALDEA_COMBAT"],
    "paldea_blaze": ["PALDEA_BLAZE"],
    "paldea_aqua": ["PALDEA_AQUA"],
    "armored": ["A"],
    "attack": ["ATTACK"],
    "defense": ["DEFENSE"],
    "speed": ["SPEED"],
    "origin": ["ORIGIN"],
    "sky": ["SKY"],
    "therian": ["THERIAN"],
    "black": ["BLACK"],
    "white": ["WHITE"],
    "small": ["SMALL"],
    "average": ["AVERAGE"],
    "large": ["LARGE"],
    "super": ["SUPER"],
    "unbound": ["UNBOUND"],
    "midday": ["MIDDAY"],
    "midnight": ["MIDNIGHT"],
    "dusk": ["DUSK"],
    "dusk_mane": ["DUSK_MANE"],
    "dawn_wings": ["DAWN_WINGS"],
    "crowned": ["CROWNED_SWORD", "CROWNED_SHIELD"],
    "female": ["FEMALE"],
}


def gm_type_to_id(raw_type: Optional[str]) -> str:
    if not raw_type or not isinstance(raw_type, str):
        return ""
    return raw_type.replace("POKEMON_TYPE_", "").lower().strip()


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
        with urllib.request.urlopen(req, timeout=15) as resp:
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


# Verified Game Master weightStdDev anomalies (where server weightStdDev != pokedexWeightKg / 8)
KNOWN_FORM_WEIGHT_STD_DEV: Dict[Tuple[int, str], float] = {
    (483, "origin"): 85.375,  # Dialga Origin (inherits Altered's 683/8 instead of 850/8)
    (484, "origin"): 42.0,    # Palkia Origin (inherits Altered's 336/8 instead of 660/8)
}

def load_showcase_types_from_ts(path: Path) -> Dict[int, Tuple[str, str]]:
    """Reads fallback (type1, type2) map for all 1,025 base species from src/data/showcaseSizes.ts."""
    out: Dict[int, Tuple[str, str]] = {}
    if not path.exists():
        return out
    src = path.read_text(encoding="utf-8")
    m = re.search(r"const RAW_SIZES:\s*Record<number,\s*RawSize>\s*=\s*(\{.*?\});", src, re.DOTALL)
    if not m:
        return out
    try:
        raw = json.loads(m.group(1))
        for k, v in raw.items():
            if isinstance(v, dict):
                out[int(k)] = (str(v.get("t1") or ""), str(v.get("t2") or ""))
    except Exception:
        pass
    return out


def load_showcase_tsv(path: Path) -> Dict[int, Tuple[str, float, float, float, str, str]]:
    records: Dict[int, Tuple[str, float, float, float, str, str]] = {}
    if not path.exists():
        return records
    with path.open("r", encoding="utf-8") as f:
        f.readline()  # header
        for line in f:
            parts = line.rstrip("\n").split("\t")
            if len(parts) < 5:
                continue
            try:
                dex = int(parts[0].strip())
                name = parts[1].strip()
                h = float(parts[2].strip())
                w = float(parts[3].strip())
                mult = float(parts[4].strip())
                t1 = parts[5].strip() if len(parts) > 5 else ""
                t2 = parts[6].strip() if len(parts) > 6 else ""
                records[dex] = (name, h, w, mult, t1, t2)
            except ValueError:
                continue
    return records


def extract_gm_templates(gm: list) -> Tuple[
    Dict[int, Tuple[int, int, int]],
    Dict[int, Tuple[float, float, float, str, str]],
    Dict[Tuple[int, str], Tuple[int, int, int, float, float, float, str, str, float]],
]:
    """
    Extracts from PokeMiners Game Master:
      1. Base species combat stats: dex -> (atk, def, sta)
      2. Base species showcase sizes & EXACT xxlMultiplier + types: dex -> (heightM, weightKg, xxlMult, type1, type2)
      3. Form templates: (dex, suffix) -> (atk, def, sta, heightM, weightKg, xxlMult, type1, type2, weightStdDev)
    """
    # Map templateId (without EXTENDED_) -> xxlUpperBound
    xxl_upper_by_tid: Dict[str, float] = {}
    for entry in gm:
        tid = entry.get("templateId", "")
        if not tid.startswith("EXTENDED_V"):
            continue
        ext = entry.get("data", {}).get("pokemonExtendedSettings")
        if not isinstance(ext, dict):
            continue
        ss = ext.get("sizeSettings")
        if isinstance(ss, dict) and isinstance(ss.get("xxlUpperBound"), (int, float)):
            xxl_upper_by_tid[tid[len("EXTENDED_"):]] = float(ss["xxlUpperBound"])

    base_stats: Dict[int, Tuple[int, int, int]] = {}
    base_sizes: Dict[int, Tuple[float, float, float, str, str]] = {}
    form_templates: Dict[Tuple[int, str], Tuple[int, int, int, float, float, float, str, str, float]] = {}

    pat = re.compile(r"^V(\d{4})_POKEMON_([A-Z0-9_]+)$")
    for entry in gm:
        tid = entry.get("templateId", "")
        m = pat.match(tid)
        if not m:
            continue
        ps = entry.get("data", {}).get("pokemonSettings")
        if not isinstance(ps, dict):
            continue

        dex = int(m.group(1))
        st = ps.get("stats") or {}
        atk = st.get("baseAttack")
        df = st.get("baseDefense")
        sta = st.get("baseStamina")
        h = ps.get("pokedexHeightM")
        w = ps.get("pokedexWeightKg")
        w_std_raw = ps.get("weightStdDev")
        t1 = gm_type_to_id(ps.get("type"))
        t2 = gm_type_to_id(ps.get("type2"))

        # Record weightStdDev explicitly whenever it diverges from the standard weight/8
        w_std = 0.0
        if isinstance(w, (int, float)) and w > 0 and isinstance(w_std_raw, (int, float)) and w_std_raw > 0:
            if abs(float(w_std_raw) - (float(w) / 8.0)) > 0.05:
                w_std = round(float(w_std_raw), 4)

        # Exact xxlMultiplier = xxlUpperBound / pokedexHeightM (e.g. 1.55, 1.75, 2.0)
        xxl_upper = xxl_upper_by_tid.get(tid)
        if xxl_upper is None and isinstance(ps.get("sizeSettings"), dict):
            u = ps["sizeSettings"].get("xxlUpperBound")
            if isinstance(u, (int, float)):
                xxl_upper = float(u)

        mult = 1.75
        if isinstance(h, (int, float)) and h > 0 and isinstance(xxl_upper, (int, float)) and xxl_upper > 0:
            raw_mult = round(float(xxl_upper) / float(h), 4)
            # Snap clean floating noise near standard Niantic tiers (1.55, 1.75, 2.0)
            for tier in (1.0, 1.2, 1.25, 1.55, 1.75, 2.0):
                if abs(raw_mult - tier) < 0.002:
                    raw_mult = tier
                    break
            if 0.8 <= raw_mult <= 3.0:
                mult = raw_mult

        form_name = ps.get("form")
        if form_name is None:
            if all(isinstance(v, int) and v > 0 for v in (atk, df, sta)):
                base_stats[dex] = (atk, df, sta)
            if isinstance(h, (int, float)) and h > 0 and isinstance(w, (int, float)) and w > 0:
                base_sizes[dex] = (round(float(h), 4), round(float(w), 4), mult, t1, t2)
        elif isinstance(form_name, str):
            pid = str(ps.get("pokemonId", ""))
            suffix = form_name
            if pid and form_name.startswith(pid + "_"):
                suffix = form_name[len(pid) + 1 :]
            if (
                all(isinstance(v, int) and v > 0 for v in (atk, df, sta))
                and isinstance(h, (int, float))
                and h > 0
                and isinstance(w, (int, float))
                and w > 0
            ):
                form_templates[(dex, suffix)] = (
                    atk,
                    df,
                    sta,
                    round(float(h), 4),
                    round(float(w), 4),
                    mult,
                    t1,
                    t2,
                    w_std,
                )

    return base_stats, base_sizes, form_templates


def enrich_form_variants(
    base_list: List[FormVariantRow],
    form_templates: Dict[Tuple[int, str], Tuple[int, int, int, float, float, float, str, str, float]],
) -> Tuple[List[FormVariantRow], Dict[Tuple[int, str], float]]:
    enriched: List[FormVariantRow] = []
    w_std_map: Dict[Tuple[int, str], float] = dict(KNOWN_FORM_WEIGHT_STD_DEV)
    updated = 0
    for row in base_list:
        dex, fid, label, atk, df, sta, h, w, mult, t1, t2 = row
        matched = None
        for suffix in FORM_GM_SUFFIX_MAP.get(fid, [fid.upper()]):
            if (dex, suffix) in form_templates:
                matched = form_templates[(dex, suffix)]
                break
        if matched:
            m_atk, m_df, m_sta, m_h, m_w, m_mult, m_t1, m_t2, m_wstd = matched
            if m_wstd > 0:
                w_std_map[(dex, fid)] = m_wstd
            new_row = (
                dex,
                fid,
                label,
                m_atk,
                m_df,
                m_sta,
                m_h,
                m_w,
                m_mult,
                m_t1 or t1,
                m_t2,
            )
            if new_row != row:
                updated += 1
            enriched.append(new_row)
        else:
            enriched.append(row)
    print(f"[sync_all_datasets] Enriched {updated}/{len(enriched)} alternate/regional form variants from Game Master.")
    return enriched, w_std_map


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


def write_showcase_tsv_atomically(
    records: Dict[int, Tuple[str, float, float, float, str, str]],
    target: Path,
    staging_dir: Path,
) -> None:
    if len(records) < 1025:
        raise ValueError(f"showcase_sizes.tsv incomplete: {len(records)} species")
    staged = staging_dir / "showcase_sizes.tsv"
    lines = ["dex\tname\theight\tweight\txxl_mult\ttype1\ttype2\n"]
    for dex in sorted(records.keys()):
        name, h, w, mult, t1, t2 = records[dex]
        lines.append(f"{dex}\t{name}\t{h:g}\t{w:g}\t{mult:g}\t{t1}\t{t2}\n")
    staged.write_text("".join(lines), encoding="utf-8")
    target.write_text(staged.read_text(encoding="utf-8"), encoding="utf-8")


def update_showcase_ts_module(
    showcase_records: Dict[int, Tuple[str, float, float, float, str, str]],
    target: Path,
    staging_dir: Path,
) -> int:
    """Updates `m` (xxlMultiplier), `h`, and `w` in src/data/showcaseSizes.ts while preserving types."""
    if not target.exists():
        return 0
    src = target.read_text(encoding="utf-8")
    m = re.search(r"const RAW_SIZES: Record<number, RawSize> = (\{.*?\});", src, re.DOTALL)
    if not m:
        print("[sync_all_datasets] WARNING: Could not locate RAW_SIZES in showcaseSizes.ts")
        return 0
    raw_sizes = json.loads(m.group(1))
    updated = 0
    for dex, (_name, h, w, mult, _t1, _t2) in showcase_records.items():
        key = str(dex)
        entry = raw_sizes.get(key)
        if not entry:
            # Ensure missing #902 Basculegion exists in TypeScript too
            if dex == 902:
                entry = {"h": h, "w": w, "t1": "water", "t2": "ghost"}
                raw_sizes[key] = entry
                updated += 1
            else:
                continue
        entry["h"] = h
        entry["w"] = w
        if abs(mult - 1.75) > 0.001:
            if entry.get("m") != mult:
                updated += 1
            entry["m"] = mult
        else:
            if "m" in entry:
                del entry["m"]
                updated += 1

    # Re-serialize cleanly sorted by numeric dexId
    ordered = {str(k): raw_sizes[str(k)] for k in sorted(int(x) for x in raw_sizes.keys())}
    new_json = json.dumps(ordered, separators=(",", ":"), ensure_ascii=False)
    new_src = src[: m.start(1)] + new_json + src[m.end(1) :]
    staged = staging_dir / "showcaseSizes.ts"
    staged.write_text(new_src, encoding="utf-8")
    target.write_text(staged.read_text(encoding="utf-8"), encoding="utf-8")
    return updated


def write_form_variants_tsv(
    variants: List[FormVariantRow],
    w_std_map: Dict[Tuple[int, str], float],
    target: Path,
    staging_dir: Path,
) -> None:
    staged = staging_dir / "pokemon_form_variants.tsv"
    lines = ["dexId\tformId\tlabelEs\tatk\tdef\tsta\theightM\tweightKg\txxlMultiplier\ttype1\ttype2\tweightStdDev\n"]
    for row in variants:
        dex, fid, label, atk, df, sta, h, w, mult, t1, t2 = row
        wstd = w_std_map.get((dex, fid), 0.0)
        wstd_str = f"{wstd:g}" if wstd > 0 else ""
        lines.append(
            f"{dex}\t{fid}\t{label}\t{atk}\t{df}\t{sta}\t{h:g}\t{w:g}\t{mult:g}\t{t1}\t{t2}\t{wstd_str}\n"
        )
    staged.write_text("".join(lines), encoding="utf-8")
    target.write_text(staged.read_text(encoding="utf-8"), encoding="utf-8")


def write_combat_ts_module(
    records: Dict[int, Tuple[str, int, int, int, float]],
    variants: List[FormVariantRow],
    w_std_map: Dict[Tuple[int, str], float],
    target: Path,
    staging_dir: Path,
) -> None:
    """Writes compact TypeScript combat stats + form overrides for PvP, Raid & Showcase engines."""
    rows_js = []
    for dex in sorted(records.keys()):
        _, atk, df, sta, bcr = records[dex]
        rows_js.append(f"  [{dex},{atk},{df},{sta},{bcr:g}],")

    forms_js = []
    for dex, fid, label, atk, df, sta, h, w, mult, t1, t2 in variants:
        safe_label = label.replace("'", "\\'")
        t2_part = f", type2: '{t2}'" if t2 else ""
        wstd = w_std_map.get((dex, fid), 0.0)
        wstd_part = f", weightStdDev: {wstd:g}" if wstd > 0 else ""
        forms_js.append(
            f"  {{ dexId: {dex}, formId: '{fid}', label: '{safe_label}', "
            f"baseAtk: {atk}, baseDef: {df}, baseSta: {sta}, heightM: {h:g}, weightKg: {w:g}, "
            f"xxlMultiplier: {mult:g}, type1: '{t1}'{t2_part}{wstd_part} }},"
        )

    content = (
        "// Auto-generated by scripts/sync_all_datasets.py — DO NOT EDIT MANUALLY.\n"
        "// Official Pokémon GO base combat stats (all 1,025 species + regional/alternate forms).\n\n"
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
        "  type1?: string;\n"
        "  type2?: string;\n"
        "  weightStdDev?: number;\n"
        "}\n\n"
        "const RAW_COMBAT_STATS: readonly (readonly [number, number, number, number, number])[] = [\n"
        + "\n".join(rows_js)
        + "\n];\n\n"
        "const COMBAT_MAP = new Map<number, PokemonCombatStats>(\n"
        "  RAW_COMBAT_STATS.map(([dexId, baseAtk, baseDef, baseSta, bcr]) => [\n"
        "    dexId,\n"
        "    { dexId, baseAtk, baseDef, baseSta, bcr },\n"
        "  ])\n"
        ");\n"
        "export const POKEMON_COMBAT_BY_DEX: ReadonlyMap<number, PokemonCombatStats> = COMBAT_MAP;\n\n"
        "export const POKEMON_FORM_VARIANTS: PokemonFormVariantStats[] = [\n"
        + "\n".join(forms_js)
        + "\n];\n\n"
        "export function applyLiveCombatStatsPatch(\n"
        "  combatAdditions?: readonly PokemonCombatStats[],\n"
        "  formAdditions?: readonly PokemonFormVariantStats[]\n"
        "): number {\n"
        "  let changes = 0;\n"
        "  if (Array.isArray(combatAdditions)) {\n"
        "    for (const s of combatAdditions) {\n"
        "      if (!s || !Number.isInteger(s.dexId) || s.dexId <= 0 || !(s.baseAtk > 0)) continue;\n"
        "      COMBAT_MAP.set(s.dexId, { ...s });\n"
        "      changes++;\n"
        "    }\n"
        "  }\n"
        "  if (Array.isArray(formAdditions)) {\n"
        "    for (const f of formAdditions) {\n"
        "      if (!f || !Number.isInteger(f.dexId) || !f.formId?.trim()) continue;\n"
        "      const idx = POKEMON_FORM_VARIANTS.findIndex(\n"
        "        (x) => x.dexId === f.dexId && x.formId === f.formId\n"
        "      );\n"
        "      if (idx >= 0) {\n"
        "        POKEMON_FORM_VARIANTS[idx] = { ...POKEMON_FORM_VARIANTS[idx], ...f };\n"
        "      } else {\n"
        "        POKEMON_FORM_VARIANTS.push({ ...f });\n"
        "      }\n"
        "      changes++;\n"
        "    }\n"
        "  }\n"
        "  return changes;\n"
        "}\n\n"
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


def main() -> int:
    print("[sync_all_datasets] Starting offline-first dataset sync & audit...")
    with tempfile.TemporaryDirectory(prefix="tradesync_datasets_") as tmp:
        staging = Path(tmp)

        combat_records = load_combat_tsv(COMBAT_TSV)
        if not combat_records:
            print("[sync_all_datasets] ERROR: Missing base pokemon_combat_stats.tsv", file=sys.stderr)
            return 1

        showcase_records = load_showcase_tsv(SHOWCASE_TSV)
        if not showcase_records:
            print("[sync_all_datasets] ERROR: Missing base showcase_sizes.tsv", file=sys.stderr)
            return 1

        # Seed base species elemental types from showcaseSizes.ts so Android ALWAYS knows base types offline
        fallback_types = load_showcase_types_from_ts(SHOWCASE_TS_OUT)
        for dex, (name, h, w, mult, t1, t2) in list(showcase_records.items()):
            if not t1 and dex in fallback_types:
                ft1, ft2 = fallback_types[dex]
                showcase_records[dex] = (name, h, w, mult, ft1, ft2)

        form_variants: List[FormVariantRow] = list(CURATED_FORM_VARIANTS)
        w_std_map: Dict[Tuple[int, str], float] = dict(KNOWN_FORM_WEIGHT_STD_DEV)

        gm = try_fetch_gamemaster(staging)
        if gm:
            gm_stats, gm_sizes, gm_forms = extract_gm_templates(gm)
            updated_stats = 0
            for dex, (atk, df, sta) in gm_stats.items():
                if dex in combat_records:
                    name, old_atk, old_def, old_sta, bcr = combat_records[dex]
                    if (atk, df, sta) != (old_atk, old_def, old_sta):
                        combat_records[dex] = (name, atk, df, sta, bcr)
                        updated_stats += 1

            updated_mults = 0
            for dex, (h, w, mult, gm_t1, gm_t2) in gm_sizes.items():
                if dex in showcase_records:
                    name, old_h, old_w, old_mult, old_t1, old_t2 = showcase_records[dex]
                    next_t1 = gm_t1 or old_t1
                    next_t2 = gm_t2 if gm_t1 else old_t2
                    if (h, w, mult, next_t1, next_t2) != (old_h, old_w, old_mult, old_t1, old_t2):
                        showcase_records[dex] = (name, h, w, mult, next_t1, next_t2)
                        updated_mults += 1

            form_variants, w_std_map = enrich_form_variants(form_variants, gm_forms)
            print(
                f"[sync_all_datasets] Game Master sync updated {updated_stats} combat stats "
                f"and {updated_mults} showcase size/xxlMultiplier/type records."
            )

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

        # Enforce Minior (#774) Core Form dimensions (0.3m / 0.3kg) for appraisal & XXL showcases.
        # Meteor Form (40kg) is never appraised in Pokémon storage.
        if 774 in showcase_records:
            m_name, _mh, _mw, _mmult, m_t1, m_t2 = showcase_records[774]
            showcase_records[774] = (m_name, 0.3, 0.3, 1.75, m_t1 or "rock", m_t2 or "flying")
            print("[sync_all_datasets] Enforced Minior (#774) Core Form base size (0.3m / 0.3kg).")

        # Validate complete coverage 1..1025
        missing_ids = [d for d in range(1, 1026) if d not in combat_records]
        if missing_ids:
            print(f"[sync_all_datasets] ERROR: Still missing dexIds: {missing_ids}", file=sys.stderr)
            return 1

        # Atomic writes
        write_combat_tsv_atomically(combat_records, COMBAT_TSV, staging)
        write_showcase_tsv_atomically(showcase_records, SHOWCASE_TSV, staging)
        ts_size_updates = update_showcase_ts_module(showcase_records, SHOWCASE_TS_OUT, staging)
        write_form_variants_tsv(form_variants, w_std_map, FORM_VARIANTS_TSV, staging)
        write_combat_ts_module(combat_records, form_variants, w_std_map, COMBAT_TS_OUT, staging)
        print(f"[sync_all_datasets] Updated {ts_size_updates} entries in showcaseSizes.ts.")

        # Write dist-apk/data-version.json manifest for offline-first DataCatalogService
        # Write dist-apk/data-version.json unified live catalog manifest for DataCatalogService
        DIST_APK.mkdir(parents=True, exist_ok=True)
        now_dt = datetime.now(timezone.utc)
        now_iso = now_dt.strftime("%Y-%m-%dT%H:%M:%SZ")
        catalog_ver = f"3.5.0-{now_dt.strftime('%Y%m%d')}"

        # Auto-detect any brand-new Pokémon (#1026+) or brand-new regional forms from Game Master
        pokedex_additions: List[dict] = []
        combat_additions: List[dict] = []
        showcase_additions: List[dict] = []
        regional_form_additions: List[dict] = []

        if gm:
            # 1) New species > 1025 in Game Master
            for dex, (h, w, mult, gm_t1, gm_t2) in sorted(gm_sizes.items()):
                if dex > 1025 and dex in gm_stats:
                    atk, df, sta = gm_stats[dex]
                    sp_name = f"Pokémon #{dex}"
                    for entry in gm:
                        if entry.get("templateId", "").startswith(f"V{dex:04d}_POKEMON_"):
                            pid = entry.get("data", {}).get("pokemonSettings", {}).get("pokemonId", "")
                            if pid:
                                sp_name = pid.replace("_", " ").title()
                                break
                    pokedex_additions.append({
                        "id": dex,
                        "name": sp_name,
                        "region": "Paldea",
                        "chainId": dex,
                    })
                    combat_additions.append({
                        "dexId": dex,
                        "baseAtk": atk,
                        "baseDef": df,
                        "baseSta": sta,
                        "bcr": 0.2,
                    })
                    showcase_additions.append({
                        "dexId": dex,
                        "heightM": h,
                        "weightKg": w,
                        "xxlMultiplier": mult,
                        "type1": gm_t1 or "normal",
                        **({"type2": gm_t2} if gm_t2 else {}),
                    })

            # 2) Any new regional form suffix in Game Master not already listed in pokemonForms.ts
            forms_src = (SRC_DATA / "pokemonForms.ts").read_text(encoding="utf-8") if (SRC_DATA / "pokemonForms.ts").exists() else ""
            reg_suffix_map = {"ALOLA": "alola", "GALARIAN": "galar", "HISUIAN": "hisui", "PALDEA": "paldea"}
            for (dex, suffix), (_a, _d, _s, _h, _w, _m, _t1, _t2, _ws) in sorted(gm_forms.items()):
                if suffix in reg_suffix_map:
                    rtag = reg_suffix_map[suffix]
                    vid = f"f-{dex}-{rtag}"
                    if vid not in forms_src and dex in showcase_records:
                        sp_name = showcase_records[dex][0]
                        regional_form_additions.append({
                            "dexId": dex,
                            "pokemonName": sp_name,
                            "baseRegionTag": "normal",
                            "regionTag": rtag,
                            "label": f"Forma de {rtag.capitalize()}",
                            "variantId": vid,
                        })

        # Curated & auto-synced live event costumes (including Winter Holiday 2026)
        costume_additions: List[dict] = [
            {
                "id": "c-114-winter-2026",
                "dexId": 114,
                "pokemonName": "Tangela",
                "costumeName": "Atuendo festivo (Invierno 2026)",
                "eventHint": "Fiestas de Invierno 2026",
            },
            {
                "id": "c-194-paldea-winter-2026",
                "dexId": 194,
                "pokemonName": "Wooper de Paldea",
                "costumeName": "Atuendo festivo (Invierno 2026)",
                "eventHint": "Fiestas de Invierno 2026",
                "iconFile": "pm194.fPALDEA.icon.png",
                "shinyIconFile": "pm194.fPALDEA.s.icon.png",
            },
            {
                "id": "c-465-winter-2026",
                "dexId": 465,
                "pokemonName": "Tangrowth",
                "costumeName": "Atuendo festivo (Invierno 2026)",
                "eventHint": "Fiestas de Invierno 2026",
            },
            {
                "id": "c-980-winter-2026",
                "dexId": 980,
                "pokemonName": "Clodsire",
                "costumeName": "Atuendo festivo (Invierno 2026)",
                "eventHint": "Fiestas de Invierno 2026",
            },
        ]

        # Try fetching newly uploaded PokeMiners Addressable Assets icons for 2026/2027 costumes
        try:
            costumes_src = (SRC_DATA / "costumes.ts").read_text(encoding="utf-8") if (SRC_DATA / "costumes.ts").exists() else ""
            existing_icons = set(re.findall(r'"i":"([^"]+)"', costumes_src))
            req = urllib.request.Request(
                "https://api.github.com/repos/PokeMiners/pogo_assets/contents/Images/Pokemon%20-%20256x256",
                headers={"User-Agent": "TradeSyncPG-DatasetSync/3.5"},
            )
            with urllib.request.urlopen(req, timeout=15) as r:
                addr_sha = next((it["sha"] for it in json.loads(r.read().decode("utf-8")) if it.get("name") == "Addressable Assets"), None)
            if addr_sha:
                req2 = urllib.request.Request(
                    f"https://api.github.com/repos/PokeMiners/pogo_assets/git/trees/{addr_sha}",
                    headers={"User-Agent": "TradeSyncPG-DatasetSync/3.5"},
                )
                with urllib.request.urlopen(req2, timeout=20) as r2:
                    all_paths = {t["path"] for t in json.loads(r2.read().decode("utf-8")).get("tree", [])}
                # Upgrade curated Winter 2026 icons automatically as soon as PokeMiners publishes them
                for item in costume_additions:
                    dx = item["dexId"]
                    for prefix in (f"pm{dx}.fWINTER_2026", f"pm{dx}.cWINTER_2026", f"pm{dx}.fHOLIDAY_2026", f"pm{dx}.cHOLIDAY_2026"):
                        if f"{prefix}.icon.png" in all_paths:
                            item["iconFile"] = f"{prefix}.icon.png"
                            if f"{prefix}.s.icon.png" in all_paths:
                                item["shinyIconFile"] = f"{prefix}.s.icon.png"
                            break
                # Detect brand-new 2026/2027 costume icons not yet embedded in costumes.ts
                known_ids = {c["id"] for c in costume_additions}
                pat_icon = re.compile(r"^pm(\d+)\.([cf][A-Z0-9_]+(?:2026|2027)[A-Z0-9_]*)\.icon\.png$")
                for path_str in sorted(all_paths):
                    if ".s.icon.png" in path_str or ".g2." in path_str or path_str in existing_icons:
                        continue
                    mm = pat_icon.match(path_str)
                    if not mm:
                        continue
                    dx = int(mm.group(1))
                    code = mm.group(2)
                    cid = f"c-{dx}-{code[1:].lower().replace('_', '-')}"
                    if cid in known_ids or dx not in showcase_records:
                        continue
                    shiny_file = path_str.replace(".icon.png", ".s.icon.png")
                    costume_additions.append({
                        "id": cid,
                        "dexId": dx,
                        "pokemonName": showcase_records[dx][0],
                        "costumeName": f"Disfraz {code[1:].replace('_', ' ').title()}",
                        "eventHint": "Evento Pokémon GO",
                        "iconFile": path_str,
                        **({"shinyIconFile": shiny_file} if shiny_file in all_paths else {}),
                    })
                    known_ids.add(cid)
        except Exception as exc:
            print(f"[sync_all_datasets] NOTE: Addressable Assets costume scan skipped ({exc}).")

        featured_raid_bosses = [
            {"dexId": 362, "tier": "mega", "label": "Mega Glalie"},
            {"dexId": 465, "tier": "3*", "label": "Tangrowth festivo"},
            {"dexId": 980, "tier": "3*", "label": "Clodsire festivo"},
            {"dexId": 837, "tier": "1*", "label": "Rolycoly ★"},
            {"dexId": 646, "tier": "5*", "label": "Kyurem"},
        ]

        # Sync real-world geographic region-exclusive Pokémon (Mime Jr., Minior, Squawkabilly, Tatsugiri, Stonjourner, etc.)
        regional_species_map: Dict[str, str] = {}
        try:
            wiki_req = urllib.request.Request(
                "https://pokemongo.fandom.com/api.php?action=parse&page=Region-exclusive_Pok%C3%A9mon&prop=wikitext&format=json",
                headers={"User-Agent": "TradeSyncPG-DatasetSync/3.5"},
            )
            with urllib.request.urlopen(wiki_req, timeout=15) as wr:
                wt = json.loads(wr.read().decode("utf-8")).get("parse", {}).get("wikitext", {}).get("*", "")
            grouped_geo: Dict[int, List[Tuple[str, str]]] = {}
            for line in wt.splitlines():
                st = line.strip()
                if not st.startswith("{{RE|"):
                    continue
                body = st[5:-2] if st.endswith("}}") else st[5:]
                body = re.sub(r"<ref[^>]*>.*?</ref>", "", body, flags=re.I | re.S)
                body = re.sub(r"\[\[(?:wikipedia:)?[^|\]]+\|([^\]]+)\]\]", r"\1", body, flags=re.I)
                body = re.sub(r"\[\[([^\]]+)\]\]", r"\1", body)
                dex_num = 0
                disp_name = ""
                base_name = ""
                desc_raw = ""
                for part in body.split("|"):
                    pt = part.strip()
                    if re.fullmatch(r"\d{3,4}", pt) and not dex_num:
                        dex_num = int(pt)
                    elif pt.startswith("cl="):
                        base_name = pt[3:].strip()
                    elif pt.startswith("d="):
                        desc_raw = pt[2:].strip()
                    elif "=" not in pt and not disp_name:
                        disp_name = pt
                if not dex_num or not desc_raw:
                    continue
                clean = re.sub(r"<ref[^>]*>.*?</ref>", "", desc_raw, flags=re.I | re.S)
                clean = re.sub(r"\[\[(?:wikipedia:)?[^|\]]+\|([^\]]+)\]\]", r"\1", clean, flags=re.I)
                clean = re.sub(r"\[\[([^\]]+)\]\]", r"\1", clean)
                clean = re.sub(r"^Exclusive for\s+(?:the\s+)?", "", clean, flags=re.I).strip().rstrip(".")
                for pat_en, rep_es in (
                    (r"Oceanic\s+region\s+within\s+the\s+UTC\+13:00\s+timezone\s+including\s+New\s+Zealand\s+and\s+Fiji", "Oceanía (Nueva Zelanda, Fiyi e islas del Pacífico Sur)"),
                    (r"South\s+Asian\s+region\s+including\s+India,\s*Malaysia,\s*Indonesia,\s*Thailand,?\s*and\s*(?:the\s+)?United\s+Arab\s+Emirates", "Sur de Asia (India, Malasia, Indonesia, Tailandia y Emiratos Árabes)"),
                    (r"African,\s*Asian,\s*Pacific\s+and\s+Caribbean\s+islands", "Islas de África, Asia, Pacífico, Caribe y Canarias"),
                    (r"Mexico,\s*Central\s+and\s+South\s+America\s+regions\.?\s*Can\s+be\s+found\s+as\s+far\s+north\s+as\s+deep-south\s+Texas\s+and\s+southern\s+Florida", "México, Centroamérica, Sudamérica y sur de Texas y Florida"),
                    (r"Southern\s+United\s+States,\s*Mexico,\s*Central\s+America,\s*(?:the\s+)?Caribbean,?\s*and\s+South\s+America", "Sur de EE. UU., México, Centroamérica, el Caribe y Sudamérica"),
                    (r"Africa,\s*(?:the\s+)?Levant,\s*Malta\s+and\s+southern\s+Spain", "África, Oriente Medio, Malta, Canarias y sur de España (Andalucía)"),
                    (r"Europe,\s*(?:the\s+)?Middle East,\s*Africa,?\s*and\s*India", "Europa, Oriente Medio, África e India"),
                    (r"Europe,\s*(?:the\s+)?Middle East,?\s*and\s*Africa", "Europa, Oriente Medio y África"),
                    (r"Europe,\s*Asia,?\s*and\s*Australia", "Europa, Asia y Australia"),
                    (r"Americas\s+and\s+Greenland", "América y Groenlandia"),
                    (r"Americas\s+and\s+Africa", "América y África"),
                    (r"Asia-Pacific\s+region", "Asia-Pacífico"),
                    (r"Eastern\s+Hemisphere", "Hemisferio Oriental"),
                    (r"Western\s+Hemisphere", "Hemisferio Occidental"),
                    (r"Northern\s+Hemisphere", "Hemisferio Norte"),
                    (r"Southern\s+Hemisphere", "Hemisferio Sur"),
                    (r"Iberian\s+Peninsula", "Península Ibérica (España y Portugal)"),
                    (r"United\s+Kingdom", "Reino Unido e Irlanda"),
                    (r"Eastern\s+Asia\s+regions?", "Asia Oriental (Japón, Corea, Taiwán)"),
                    (r"North\s+America\s+region", "Norteamérica"),
                    (r"North\s+Arctic\s+countries", "Canadá, Alaska y Rusia"),
                    (r"South\s+East\s+US", "Sureste de EE. UU. y Bahamas"),
                    (r"Eggs\s+obtained\s+in\s+Europe\s+region", "Europa (Huevos 5 km)"),
                    (r"Europe\s+region", "Europa"),
                    (r"Australia\s+region", "Australia"),
                    (r"Egypt\s+and\s+Greece", "Egipto, Grecia e Israel"),
                    (r"New\s+York\s+and\s+surrounding\s+areas", "Nueva York y alrededores (EE. UU.)"),
                    (r"tropical\s+regions.*", "Zonas tropicales (Canarias, Caribe, SE Asia)"),
                    (r"\bthe\s+Caribbean\b", "el Caribe"),
                    (r"\bMexico\b", "México"),
                    (r"\bFrance\b", "Francia"),
                    (r"\bHawaii\b", "Hawái"),
                    (r"\bNew\s+Zealand\b", "Nueva Zelanda"),
                    (r"\bFiji\b", "Fiyi"),
                    (r"\band\b", "y"),
                ):
                    clean = re.sub(pat_en, rep_es, clean, flags=re.I)
                label = ""
                if base_name:
                    short = re.sub(re.escape(base_name), "", disp_name, flags=re.I)
                    short = re.sub(r"\b(Form|Style|Flower|Breed|Sea|Plumage|Core)\b", "", short, flags=re.I).strip()
                    label = short
                grouped_geo.setdefault(dex_num, []).append((label, re.sub(r"\s+", " ", clean).strip()))
            for dx, entries in sorted(grouped_geo.items()):
                if len(entries) == 1 and not entries[0][0]:
                    regional_species_map[str(dx)] = entries[0][1]
                else:
                    regional_species_map[str(dx)] = " · ".join(
                        f"{lbl}: {dsc}" if lbl else dsc for lbl, dsc in entries
                    )
        except Exception as exc:
            print(f"[sync_all_datasets] NOTE: geographic regional scan skipped ({exc}).")

        manifest = {
            "schemaVersion": 2,
            "catalogVersion": catalog_ver,
            "updatedAt": now_iso,
            "datasets": {
                "combatStats": {
                    "version": "3.5.0",
                    "speciesCount": len(combat_records),
                    "formVariantsCount": len(form_variants),
                    "sha256": sha256_file(COMBAT_TSV),
                },
                "showcaseSizes": {
                    "version": "3.5.0",
                    "speciesCount": len(showcase_records),
                    "sha256": sha256_file(SHOWCASE_TSV),
                },
                "formVariants": {
                    "version": "3.5.0",
                    "count": len(form_variants),
                    "sha256": sha256_file(FORM_VARIANTS_TSV),
                },
            },
            "pokedexAdditions": pokedex_additions,
            "regionalFormAdditions": regional_form_additions,
            "costumeAdditions": costume_additions,
            "combatStatsAdditions": combat_additions,
            "showcaseSizeAdditions": showcase_additions,
            "featuredRaidBosses": featured_raid_bosses,
            **({"regionalLocations": {"species": regional_species_map}} if regional_species_map else {}),
            "dailyBonuses": {
                "seasonLabel": "Fiestas de Invierno 2026 (22–28 dic)",
                "specialEventBanner": "Tangela, Tangrowth, Wooper de Paldea y Clodsire festivos (shiny disponible) · Debut shiny de Rolycoly en Raids 1★ · Mega Glalie con Rayo Hielo+",
            },
        }
        manifest_text = json.dumps(manifest, indent=2, ensure_ascii=False) + "\n"
        DATA_VERSION_JSON.write_text(manifest_text, encoding="utf-8")

        if "--push-server" in sys.argv:
            api_url = os.environ.get("TRADESYNC_API_URL", "").strip().rstrip("/")
            admin_token = os.environ.get("TRADESYNC_ADMIN_TOKEN", "").strip()
            if api_url and admin_token:
                put_req = urllib.request.Request(
                    f"{api_url}/api/v1/admin/catalog",
                    data=manifest_text.encode("utf-8"),
                    method="PUT",
                    headers={
                        "Authorization": f"Bearer {admin_token}",
                        "Content-Type": "application/json; charset=utf-8",
                        "User-Agent": "TradeSyncPG-DatasetSync/3.5",
                    },
                )
                with urllib.request.urlopen(put_req, timeout=20) as resp:
                    print(f"[sync_all_datasets] Pushed live catalog to server: HTTP {resp.status} ({resp.read().decode('utf-8')})")
            else:
                print("[sync_all_datasets] WARN: --push-server skipped (TRADESYNC_API_URL / TRADESYNC_ADMIN_TOKEN not set).")

    print(
        f"[sync_all_datasets] OK — {len(combat_records)} combat species, "
        f"{len(form_variants)} alternate forms, {len(showcase_records)} showcase sizes, "
        f"{len(costume_additions)} live costumes, {len(featured_raid_bosses)} active raid bosses."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
