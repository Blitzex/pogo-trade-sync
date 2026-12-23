#!/usr/bin/env python3
"""Pulls diagnostic OCR telemetry logs from the TradeSync PG Cloudflare Worker and summarizes failures."""

import argparse
import json
import os
import sys
import urllib.request
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main() -> int:
    parser = argparse.ArgumentParser(description="Pull OCR telemetry from TradeSync PG backend")
    parser.add_argument("--url", default=os.environ.get("TRADESYNC_API_URL", ""), help="Base URL of Cloudflare Worker")
    parser.add_argument("--token", default=os.environ.get("TRADESYNC_ADMIN_TOKEN", ""), help="Admin Bearer token")
    parser.add_argument("--errors-only", action="store_true", help="Fetch only failed OCR scans")
    parser.add_argument("--limit", type=int, default=200, help="Max entries to fetch (1-500)")
    parser.add_argument("--save", default="", help="Optional output path relative to repo root")
    parser.add_argument(
        "--purge-up-to",
        type=int,
        default=0,
        help="Delete already-analyzed telemetry entries with id <= N on the server",
    )
    parser.add_argument(
        "--feedback",
        action="store_true",
        help="Also fetch developer feedback mailbox comments from the server",
    )
    args = parser.parse_args()

    if not args.url or not args.token:
        print("Error: proporciona --url y --token (o variables TRADESYNC_API_URL y TRADESYNC_ADMIN_TOKEN).", file=sys.stderr)
        return 1

    base = args.url.rstrip("/")
    headers = {
        "Authorization": f"Bearer {args.token}",
        "User-Agent": "TradeSyncPG-CLI/1.0",
        "Accept": "application/json",
    }

    if args.purge_up_to > 0:
        del_req = urllib.request.Request(
            f"{base}/api/v1/admin/telemetry?upToId={args.purge_up_to}",
            method="DELETE",
            headers=headers,
        )
        with urllib.request.urlopen(del_req, timeout=15) as resp:
            result = json.loads(resp.read().decode("utf-8"))
        print(f"Eliminados {result.get('deleted', 0)} registros analizados (id <= {args.purge_up_to}).")
        return 0

    query = f"?limit={args.limit}" + ("&onlyErrors=1" if args.errors_only else "")
    req = urllib.request.Request(f"{base}/api/v1/admin/telemetry{query}", headers=headers)
    with urllib.request.urlopen(req, timeout=15) as resp:
        data = json.loads(resp.read().decode("utf-8"))

    items = data.get("items", [])
    max_id = max((int(r.get("id") or 0) for r in items), default=0)
    print(f"Recibidos {len(items)} registros de telemetría (max_id={max_id}).")

    modes = Counter()
    errors_by_species = Counter()
    for row in items:
        modes[row.get("mode") or "unknown"] += 1
        if not row.get("ok"):
            errors_by_species[row.get("species") or "(desconocido)"] += 1

    print("Por modo:", dict(modes))
    if errors_by_species:
        print("Fallos OCR por especie:", dict(errors_by_species.most_common(15)))

    if args.save:
        out_path = ROOT / args.save
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(json.dumps(items, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"Guardado en {out_path}")

    if args.feedback or not args.errors_only:
        try:
            fb_req = urllib.request.Request(f"{base}/api/v1/admin/feedback?limit=100", headers=headers)
            with urllib.request.urlopen(fb_req, timeout=15) as fb_resp:
                fb_data = json.loads(fb_resp.read().decode("utf-8"))
            fb_items = fb_data.get("items", [])
            unread = [f for f in fb_items if not f.get("isRead")]
            print(f"\nBuzón del desarrollador: {len(fb_items)} mensajes ({len(unread)} sin leer).")
            for f in fb_items[:15]:
                tag = "[NUEVO] " if not f.get("isRead") else ""
                print(
                    f"  - {tag}[{f.get('category')}] @{f.get('senderUsername')} (v{f.get('appVersion')}): {f.get('message')}"
                )
        except Exception as exc:
            if args.feedback:
                print(f"No se pudo consultar el buzón del desarrollador: {exc}", file=sys.stderr)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
