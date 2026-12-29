"""
Joint Normal <-> Shiny authentic palette verifier & auto-corrector backed by pixel-paired
official PokéAPI color clusters.

Design principles (v4.3):
  1. Never muddy or corrupt an already-accurate, vivid curated vector palette (e.g. never
     turn Shiny Wooper muddy gray, Shiny Mewtwo's green tail dark gray, Shiny Steelix white,
     or Snorlax's cream belly mud brown).
  2. Dark charcoal/slate tones (`v < 0.30`) are classified as dark/neutral rather than vivid
     chromatic colors so `#1e293b` / `#2f3442` correctly match dark/black Pokémon bodies.
  3. Only override a curated slot when that slot's Normal OR Shiny color genuinely disagrees
     with EVERY official cluster in the PokéAPI sprite (e.g. invented/placeholder colors or
     missing Shiny swaps), and only substitute with a high-confidence lit official cluster.
"""
from __future__ import annotations

import colorsys
import json
from pathlib import Path
from typing import Dict, List, Optional, Tuple

CACHE_PATH = Path(__file__).resolve().parent / "authentic_palettes_cache.json"

_CACHE: Optional[Dict[str, List[dict]]] = None


def _load_cache() -> Dict[str, List[dict]]:
    global _CACHE
    if _CACHE is None:
        if CACHE_PATH.exists():
            try:
                _CACHE = json.loads(CACHE_PATH.read_text(encoding="utf-8"))
            except Exception:
                _CACHE = {}
        else:
            _CACHE = {}
    return _CACHE


def _parse_hex(h: str) -> Tuple[int, int, int]:
    h = h.lstrip("#")
    if len(h) == 3:
        h = "".join(ch * 2 for ch in h)
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))


def _to_hex(rgb: Tuple[int, int, int]) -> str:
    return f"#{max(0, min(255, rgb[0])):02x}{max(0, min(255, rgb[1])):02x}{max(0, min(255, rgb[2])):02x}"


def _to_hsv(rgb: Tuple[int, int, int]) -> Tuple[float, float, float]:
    return colorsys.rgb_to_hsv(rgb[0] / 255.0, rgb[1] / 255.0, rgb[2] / 255.0)


def _rgb_dist(a: Tuple[int, int, int], b: Tuple[int, int, int]) -> float:
    rm = (a[0] + b[0]) * 0.5
    dr = a[0] - b[0]
    dg = a[1] - b[1]
    db = a[2] - b[2]
    return ((2.0 + rm / 256.0) * dr * dr + 4.0 * dg * dg + (2.0 + (255.0 - rm) / 256.0) * db * db) ** 0.5


def _classify_color(rgb: Tuple[int, int, int]) -> str:
    """Broad semantic bucket: dark, light, mid_neutral, or chromatic."""
    _h, s, v = _to_hsv(rgb)
    if v < 0.36:
        return "dark"
    if s < 0.16:
        return "light" if v > 0.72 else "mid_neutral"
    return "chromatic"


def _color_role_cost(target_rgb: Tuple[int, int, int], cand_rgb: Tuple[int, int, int]) -> float:
    """
    Computes semantic color distance (0.0 = exact match, <= 0.35 = same color family,
    >= 0.65 = clearly different color family).
    Correctly treats dark charcoal/slate (`#1e293b`, `#2f3442`) as dark neutral rather than blue.
    """
    th, ts, tv = _to_hsv(target_rgb)
    ch, cs, cv = _to_hsv(cand_rgb)
    tb = _classify_color(target_rgb)
    cb = _classify_color(cand_rgb)

    if tb == "dark" and cb == "dark":
        return abs(tv - cv) * 0.6
    if tb == "dark" and cb == "mid_neutral" and cv < 0.52:
        return abs(tv - cv) * 0.9
    if cb == "dark" and tb == "mid_neutral" and tv < 0.52:
        return abs(tv - cv) * 0.9

    if tb in ("light", "mid_neutral") and cb in ("light", "mid_neutral"):
        return abs(tv - cv) * 0.85 + abs(ts - cs) * 0.4

    # Cream/off-white (#fef3c7, #fde68a) vs pure/warm white (#f9f7f0)
    if tb == "chromatic" and tv > 0.88 and ts < 0.28 and cb == "light":
        return 0.18 + abs(tv - cv) * 0.4
    if cb == "chromatic" and cv > 0.88 and cs < 0.28 and tb == "light":
        return 0.18 + abs(tv - cv) * 0.4

    if (tb == "chromatic") != (cb == "chromatic"):
        # Allow soft pastel/muted HOME colors (s 0.12..0.28) to match curated chromatic colors moderately
        if max(ts, cs) < 0.35 and abs(tv - cv) < 0.25:
            return 0.42
        return 0.78 + abs(ts - cs) * 0.35 + abs(tv - cv) * 0.3

    dh = abs(th - ch)
    if dh > 0.5:
        dh = 1.0 - dh
    return dh * 2.1 + abs(ts - cs) * 0.32 + abs(tv - cv) * 0.32


def _derive_bg_aura(primary_hex: str) -> str:
    r, g, b = _parse_hex(primary_hex)
    h, s, _v = _to_hsv((r, g, b))
    nr, ng, nb = colorsys.hsv_to_rgb(h, min(0.68, max(0.24, s * 0.72)), 0.25)
    return _to_hex((int(nr * 255), int(ng * 255), int(nb * 255)))


def _lift_vivid(hex_col: str) -> str:
    """Lifts muddy 3D HOME shading slightly so auto-corrected colors stay clean in flat vector SVG."""
    r, g, b = _parse_hex(hex_col)
    h, s, v = _to_hsv((r, g, b))
    if s > 0.22 and 0.18 < v < 0.58:
        v = min(0.76, v * 1.24)
        s = min(0.92, s * 1.12)
        nr, ng, nb = colorsys.hsv_to_rgb(h, s, v)
        return _to_hex((int(nr * 255), int(ng * 255), int(nb * 255)))
    return hex_col


def _best_cluster_cost(hex_col: str, clusters: List[dict], key: str) -> Tuple[float, int]:
    rgb = _parse_hex(hex_col)
    best_cost = 9.9
    best_idx = 0
    for idx, cl in enumerate(clusters):
        c = _color_role_cost(rgb, _parse_hex(cl[key]))
        if c < best_cost:
            best_cost = c
            best_idx = idx
    return best_cost, best_idx


def resolve_authentic_pair(
    pokeapi_id: int,
    fallback_np: Tuple[str, str, str, str, str],
    fallback_sp: Tuple[str, str, str, str, str],
) -> Tuple[Tuple[str, str, str, str, str], Tuple[str, str, str, str, str]]:
    """
    Verifies a curated `(fallback_np, fallback_sp)` pair against official PokéAPI pixel-paired
    Normal & Shiny clusters.
    - Preserves crisp curated colors whenever they match the official Normal & Shiny color families.
    - Auto-corrects ONLY slots that genuinely contradict the official sprite (invented/wrong hues
      or missing Shiny color swaps).
    """
    cache = _load_cache()
    clusters = cache.get(str(pokeapi_id))
    if not clusters or len(clusters) < 2:
        return fallback_np, fallback_sp

    # Filter out near-black 3D ambient shadow noise when picking replacement clusters
    lit_clusters = [c for c in clusters if _to_hsv(_parse_hex(c["n"]))[2] >= 0.20] or clusters

    out_n = list(fallback_np)
    out_s = list(fallback_sp)
    used_replacements: List[int] = []

    for slot in (1, 2):
        fn_hex = fallback_np[slot]
        fs_hex = fallback_sp[slot]

        # Never overwrite intentional dark/black inner-face, stripe, or hair-tuft accents in slot 2
        if slot == 2 and _classify_color(_parse_hex(fn_hex)) == "dark":
            continue

        n_cost, n_idx = _best_cluster_cost(fn_hex, clusters, "n")
        s_cost, _s_idx = _best_cluster_cost(fs_hex, clusters, "s")

        # Case 1: Curated Normal primary/secondary color is completely absent from official Normal sprite -> replace pair
        if n_cost > 0.58:
            chosen = -1
            for idx, cl in enumerate(lit_clusters):
                if idx in used_replacements:
                    continue
                chosen = idx
                break
            if chosen >= 0:
                used_replacements.append(chosen)
                out_n[slot] = _lift_vivid(lit_clusters[chosen]["n"])
                out_s[slot] = _lift_vivid(lit_clusters[chosen]["s"])
            continue

        # Case 2: Curated Normal color IS valid, check if curated Shiny color is completely wrong
        paired_s_hex = clusters[n_idx]["s"]
        paired_s_cost = _color_role_cost(_parse_hex(fs_hex), _parse_hex(paired_s_hex))
        if s_cost > 0.60 and paired_s_cost > 0.55:
            ps_hsv = _to_hsv(_parse_hex(paired_s_hex))
            if ps_hsv[2] >= 0.24 or _to_hsv(_parse_hex(clusters[n_idx]["n"]))[2] < 0.25:
                out_s[slot] = _lift_vivid(paired_s_hex)

    # Case 3: Ensure Shiny isn't accidentally identical to Normal when the real Shiny clearly changes!
    cur_shift = sum(
        _rgb_dist(_parse_hex(out_n[i]), _parse_hex(out_s[i])) for i in (1, 2, 3)
    )
    if cur_shift < 36.0:
        # Find the strongest real shiny shift among lit clusters
        best_cl = max(
            lit_clusters,
            key=lambda cl: _rgb_dist(_parse_hex(cl["n"]), _parse_hex(cl["s"])),
        )
        real_shift = _rgb_dist(_parse_hex(best_cl["n"]), _parse_hex(best_cl["s"]))
        if real_shift >= 65.0:
            # Apply the real shift to whichever curated slot best matches best_cl["n"]
            best_slot = min((1, 2, 3), key=lambda i: _color_role_cost(_parse_hex(out_n[i]), _parse_hex(best_cl["n"])))
            out_s[best_slot] = _lift_vivid(best_cl["s"])

    # Keep crisp bg aura aligned with primary body color
    out_n[0] = _derive_bg_aura(out_n[1])
    out_s[0] = _derive_bg_aura(out_s[1])
    return (out_n[0], out_n[1], out_n[2], out_n[3], out_n[4]), (out_s[0], out_s[1], out_s[2], out_s[3], out_s[4])
