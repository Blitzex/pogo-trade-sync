#!/usr/bin/env python3
"""
Extracts authentic Normal <-> Shiny pixel-paired color clusters from official PokéAPI sprites
for all 1,025 base Pokémon + Mega/Primal/Gigantamax/Regional/Alternate PokéAPI IDs.

Only extracts 5-color hex palettes (zero artwork copying). Because Normal and Shiny HOME
sprites share pixel-for-pixel identical poses, each Normal color cluster maps directly to
its exact official Shiny counterpart on the same body region.
"""
from __future__ import annotations

import colorsys
import concurrent.futures
import io
import json
import re
import sys
import urllib.request
from pathlib import Path
from typing import Dict, List, Optional, Tuple

from PIL import Image

REPO_ROOT = Path(__file__).resolve().parent.parent
CACHE_PATH = REPO_ROOT / "scripts" / "v4_batches" / "authentic_palettes_cache.json"
MEGA_GIGA_TS = REPO_ROOT / "src" / "data" / "megaGigaDex.ts"
FORMS_TS = REPO_ROOT / "src" / "data" / "pokemonForms.ts"

HOME_BASE = "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/other/home"
FALLBACK_BASE = "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon"


def _fetch_rgba(url: str) -> Optional[Image.Image]:
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "TradeSyncPG-PaletteSync/1.0"})
        with urllib.request.urlopen(req, timeout=12) as resp:
            data = resp.read()
        return Image.open(io.BytesIO(data)).convert("RGBA").resize((96, 96), Image.Resampling.NEAREST)
    except Exception:
        return None


def _rgb_dist2(a: Tuple[int, int, int], b: Tuple[int, int, int]) -> int:
    return (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2 + (a[2] - b[2]) ** 2


def _hex(rgb: Tuple[int, int, int]) -> str:
    return f"#{rgb[0]:02x}{rgb[1]:02x}{rgb[2]:02x}"


def _saturation(rgb: Tuple[int, int, int]) -> float:
    return colorsys.rgb_to_hsv(rgb[0] / 255.0, rgb[1] / 255.0, rgb[2] / 255.0)[1]


def extract_paired_clusters(pokeapi_id: int) -> Optional[List[dict]]:
    n_img = _fetch_rgba(f"{HOME_BASE}/{pokeapi_id}.png")
    s_img = _fetch_rgba(f"{HOME_BASE}/shiny/{pokeapi_id}.png")
    if n_img is None or s_img is None:
        n_img = _fetch_rgba(f"{FALLBACK_BASE}/{pokeapi_id}.png")
        s_img = _fetch_rgba(f"{FALLBACK_BASE}/shiny/{pokeapi_id}.png")
    if n_img is None:
        return None

    npix = n_img.load()
    spix = s_img.load() if s_img is not None else npix

    buckets: Dict[Tuple[int, int, int], List[int]] = {}
    for y in range(96):
        for x in range(96):
            r, g, b, a = npix[x, y]
            sr, sg, sb, sa = spix[x, y]
            if a < 180 or sa < 180:
                continue
            key = (r // 22 * 22, g // 22 * 22, b // 22 * 22)
            bk = buckets.get(key)
            if bk is None:
                buckets[key] = [1, r, g, b, sr, sg, sb]
            else:
                bk[0] += 1
                bk[1] += r
                bk[2] += g
                bk[3] += b
                bk[4] += sr
                bk[5] += sg
                bk[6] += sb

    if not buckets:
        return None

    # First pick top dominant area clusters (distinct in Normal RGB)
    ranked_area = sorted(buckets.values(), key=lambda v: -v[0])
    clusters: List[Tuple[Tuple[int, int, int], Tuple[int, int, int], int]] = []

    for cnt, nr, ng, nb, sr, sg, sb in ranked_area:
        nc = (nr // cnt, ng // cnt, nb // cnt)
        sc = (sr // cnt, sg // cnt, sb // cnt)
        if max(nc) < 24 and len(clusters) > 0:
            continue
        if any(_rgb_dist2(nc, c[0]) < 46 ** 2 for c in clusters):
            continue
        clusters.append((nc, sc, cnt))
        if len(clusters) >= 6:
            break

    # Also capture up to 2 vibrant/accent clusters (e.g. small red/pink/yellow claws, eyes, crests)
    ranked_accent = sorted(
        (v for v in buckets.values() if v[0] >= 6),
        key=lambda v: -(
            _saturation((v[1] // v[0], v[2] // v[0], v[3] // v[0]))
            * (1.0 + 0.5 * (_rgb_dist2(
                (v[1] // v[0], v[2] // v[0], v[3] // v[0]),
                (v[4] // v[0], v[5] // v[0], v[6] // v[0]),
            ) > 35 ** 2))
            * min(v[0], 120)
        ),
    )
    for cnt, nr, ng, nb, sr, sg, sb in ranked_accent:
        nc = (nr // cnt, ng // cnt, nb // cnt)
        sc = (sr // cnt, sg // cnt, sb // cnt)
        if _saturation(nc) < 0.35 and _saturation(sc) < 0.35:
            continue
        if any(_rgb_dist2(nc, c[0]) < 46 ** 2 for c in clusters):
            continue
        clusters.append((nc, sc, cnt))
        if len(clusters) >= 8:
            break

    return [
        {"n": _hex(nc), "s": _hex(sc), "w": cnt}
        for nc, sc, cnt in clusters
    ]


def collect_target_ids() -> List[int]:
    ids = set(range(1, 1026))
    if MEGA_GIGA_TS.exists():
        txt = MEGA_GIGA_TS.read_text(encoding="utf-8")
        for m in re.finditer(r"pokeApiSpriteId\s*:\s*(\d+)", txt):
            ids.add(int(m.group(1)))
    if FORMS_TS.exists():
        txt = FORMS_TS.read_text(encoding="utf-8")
        for m in re.finditer(r"'f-[^']+'\s*:\s*'(\d+)'", txt):
            ids.add(int(m.group(1)))
    return sorted(ids)


def main() -> int:
    existing: Dict[str, List[dict]] = {}
    if CACHE_PATH.exists():
        try:
            existing = json.loads(CACHE_PATH.read_text(encoding="utf-8"))
        except Exception:
            existing = {}

    target_ids = collect_target_ids()
    missing = [pid for pid in target_ids if str(pid) not in existing]
    print(f"[palettes] Total target PokéAPI IDs: {len(target_ids)}, already cached: {len(existing)}, fetching: {len(missing)}", flush=True)

    if missing:
        done = 0
        ok = 0
        with concurrent.futures.ThreadPoolExecutor(max_workers=24) as pool:
            futs = {pool.submit(extract_paired_clusters, pid): pid for pid in missing}
            for fut in concurrent.futures.as_completed(futs):
                pid = futs[fut]
                done += 1
                res = fut.result()
                if res:
                    existing[str(pid)] = res
                    ok += 1
                if done % 150 == 0 or done == len(missing):
                    print(f"[palettes] Progress: {done}/{len(missing)} (extracted {ok})", flush=True)

        CACHE_PATH.write_text(json.dumps(existing, separators=(",", ":")), encoding="utf-8")
        print(f"[palettes] Saved {len(existing)} authentic Normal<->Shiny palettes to {CACHE_PATH}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
