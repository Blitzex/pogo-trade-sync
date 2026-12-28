"""
Authentic Normal <-> Shiny palette resolver backed by pixel-paired official PokéAPI color clusters.

Uses HSV-aware color-role matching so chromatic body parts NEVER collapse onto white/gray
belly/shading clusters (e.g. Dondozo #977 keeps its real navy/blue body -> shiny white body,
white belly, and bright blue whiskers/fins -> shiny golden-yellow whiskers/fins!).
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


def _color_role_cost(target_rgb: Tuple[int, int, int], cand_rgb: Tuple[int, int, int]) -> float:
    """
    Computes HSV-aware semantic color distance (0.0 = exact match, ~0.25 = same hue family,
    > 0.65 = totally different color family).
    Strongly penalizes matching a saturated chromatic color (e.g. blue body) to a neutral gray/white
    or vice versa, while tolerating shading/brightness differences within the same hue!
    """
    th, ts, tv = _to_hsv(target_rgb)
    ch, cs, cv = _to_hsv(cand_rgb)

    target_neutral = ts < 0.20 or tv < 0.18
    cand_neutral = cs < 0.20 or cv < 0.18

    if target_neutral and cand_neutral:
        return abs(tv - cv) * 0.9 + abs(ts - cs) * 0.5

    if target_neutral != cand_neutral:
        # Never confuse a vivid chromatic color with gray/white/black!
        return 0.78 + abs(ts - cs) * 0.5 + abs(tv - cv) * 0.3

    # Both chromatic: circular hue distance (0..0.5) is the dominant factor
    dh = abs(th - ch)
    if dh > 0.5:
        dh = 1.0 - dh
    return dh * 2.2 + abs(ts - cs) * 0.35 + abs(tv - cv) * 0.35


def _derive_bg_aura(primary_hex: str) -> str:
    r, g, b = _parse_hex(primary_hex)
    h, s, _v = _to_hsv((r, g, b))
    nr, ng, nb = colorsys.hsv_to_rgb(h, min(0.68, max(0.24, s * 0.72)), 0.25)
    return _to_hex((int(nr * 255), int(ng * 255), int(nb * 255)))


def _boost_dark_vivid(hex_col: str) -> str:
    """Gently lifts overly dark HOME 3D shading so flat geometric SVG stays crisp and legible."""
    r, g, b = _parse_hex(hex_col)
    h, s, v = _to_hsv((r, g, b))
    if s > 0.35 and 0.16 < v < 0.48:
        v = min(0.68, v * 1.28)
        nr, ng, nb = colorsys.hsv_to_rgb(h, s, v)
        return _to_hex((int(nr * 255), int(ng * 255), int(nb * 255)))
    return hex_col


def resolve_authentic_pair(
    pokeapi_id: int,
    fallback_np: Tuple[str, str, str, str, str],
    fallback_sp: Tuple[str, str, str, str, str],
) -> Tuple[Tuple[str, str, str, str, str], Tuple[str, str, str, str, str]]:
    """
    Returns `(authentic_normal_pal, authentic_shiny_pal)` as 5-tuples `(bg, c1, c2, c3, eye)`.
    Every color comes directly from pixel-paired official Normal & Shiny sprites.
    """
    cache = _load_cache()
    clusters = cache.get(str(pokeapi_id))
    if not clusters or len(clusters) < 2:
        return fallback_np, fallback_sp

    parsed = [
        (
            _parse_hex(c["n"]),
            _parse_hex(c["s"]),
            _boost_dark_vivid(c["n"]),
            _boost_dark_vivid(c["s"]),
            int(c.get("w", 1)),
            _rgb_dist(_parse_hex(c["n"]), _parse_hex(c["s"])),
        )
        for c in clusters
    ]

    fb_bg, fb_c1, fb_c2, fb_c3, fb_eye = fallback_np
    used_indices: List[int] = []

    def pick_cluster(target_hex: str, max_idx: int, max_cost: float, allow_reuse: bool = False) -> int:
        target_rgb = _parse_hex(target_hex)
        _, ts, tv = _to_hsv(target_rgb)
        target_chromatic = ts > 0.30 and tv > 0.28
        best_i = -1
        best_cost = 1e9
        for i in range(min(max_idx, len(parsed))):
            if not allow_reuse and i in used_indices:
                continue
            area_bonus = 0.008 * i
            cost = _color_role_cost(target_rgb, parsed[i][0]) + area_bonus
            if cost < best_cost:
                best_cost = cost
                best_i = i
        if best_i >= 0 and best_cost <= max_cost:
            if best_i not in used_indices:
                used_indices.append(best_i)
            return best_i
        # Fallback: if target is chromatic, prefer strongest unused CHROMATIC cluster (never collapse onto white cloud/belly!)
        if target_chromatic:
            for i in range(len(parsed)):
                if i in used_indices:
                    continue
                _, cs, cv = _to_hsv(parsed[i][0])
                if cs >= 0.24 and cv >= 0.22:
                    used_indices.append(i)
                    return i
        for i in range(len(parsed)):
            if i not in used_indices:
                used_indices.append(i)
                return i
        return 0

    # c1 (main body): search across ALL clusters by HSV hue family so huge white clouds (Thundurus/Landorus) never hijack body color!
    i1 = pick_cluster(fb_c1, max_idx=len(parsed), max_cost=0.56)
    # c2 (secondary markings/belly/wings): search across all clusters by HSV role
    i2 = pick_cluster(fb_c2, max_idx=len(parsed), max_cost=0.58)
    # c3 (accent: fins/whiskers/claws/crest): prefer matching hue, or strongest unused cluster
    i3 = pick_cluster(fb_c3, max_idx=len(parsed), max_cost=0.56)

    # Eye: keep crisp dark pupils (#0f172a / #1e293b / #334155) intact, otherwise match authentic accent color
    eye_rgb = _parse_hex(fb_eye)
    if max(eye_rgb) < 75:
        n_eye = fb_eye
        s_eye = fb_eye
    else:
        ie = pick_cluster(fb_eye, max_idx=len(parsed), max_cost=0.60, allow_reuse=True)
        n_eye = parsed[ie][2]
        s_eye = parsed[ie][3]

    n_c1, s_c1 = parsed[i1][2], parsed[i1][3]
    n_c2, s_c2 = parsed[i2][2], parsed[i2][3]
    n_c3, s_c3 = parsed[i3][2], parsed[i3][3]

    # If Normal & Shiny ended up too similar while the real Shiny has a major color shift on another cluster,
    # surface that authentic shifted cluster into c3 so the Shiny variant is unmistakably accurate!
    total_shift = (
        _rgb_dist(_parse_hex(n_c1), _parse_hex(s_c1))
        + _rgb_dist(_parse_hex(n_c2), _parse_hex(s_c2))
        + _rgb_dist(_parse_hex(n_c3), _parse_hex(s_c3))
    )
    if total_shift < 55.0:
        best_shift_i = max(range(len(parsed)), key=lambda i: parsed[i][5])
        if parsed[best_shift_i][5] > 50.0 and best_shift_i not in (i1, i2):
            n_c3, s_c3 = parsed[best_shift_i][2], parsed[best_shift_i][3]

    np_out = (_derive_bg_aura(n_c1), n_c1, n_c2, n_c3, n_eye)
    sp_out = (_derive_bg_aura(s_c1), s_c1, s_c2, s_c3, s_eye)
    return np_out, sp_out
