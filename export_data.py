#!/usr/bin/env python3
"""
Tipografi Bülteni Arşivi — Statik Veri Dışa Aktarma Aracı (export_data.py)
SQLite veritabanındaki tüm haberleri ve bulten_urls.json içindeki URL eşleştirmelerini
GitHub Pages için 'arsiv.json' dosyasına aktarır.
"""

import json
import sqlite3
from datetime import datetime, timezone
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "tipografi_arsivi.db"
URLS_PATH = BASE_DIR / "bulten_urls.json"
OUTPUT_PATH = BASE_DIR / "arsiv.json"


def get_bulten_urls(urls_path: Path = URLS_PATH) -> dict[str, str]:
    if not urls_path.is_file():
        return {}
    try:
        data = json.loads(urls_path.read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else {}
    except (OSError, json.JSONDecodeError):
        return {}


def issue_name(full_name: str) -> str:
    return full_name.split(":", 1)[-1].strip() if ":" in full_name else full_name.strip()


def get_issue_url(name: str, bulten_urls: dict[str, str]) -> str:
    clean_name = issue_name(name)
    if clean_name in bulten_urls:
        return bulten_urls[clean_name]
    tr_map = str.maketrans("çğıöşüÇĞİÖŞÜ", "cgiosuCGIOSU")
    slug = clean_name.lower().translate(tr_map).replace(" ", "-")
    return f"https://tipografi.substack.com/p/tipografi-bulteni-{slug}"


def export_json(db_path: Path = DB_PATH, urls_path: Path = URLS_PATH, output_path: Path = OUTPUT_PATH) -> int:
    bulten_urls = get_bulten_urls(urls_path)

    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()

    rows = cur.execute(
        "SELECT id, dosya_adi, bulten_adi, yil, ay, baslik, icerik FROM haberler ORDER BY yil DESC, id DESC"
    ).fetchall()

    distinct_issues = set()
    years = set()
    items = []

    for r in rows:
        clean_issue = issue_name(r["bulten_adi"] or "")
        distinct_issues.add(clean_issue)
        if r["yil"]:
            years.add(int(r["yil"]))

        url = get_issue_url(clean_issue, bulten_urls)
        items.append({
            "id": r["id"],
            "bulten": clean_issue,
            "yil": int(r["yil"]) if r["yil"] else None,
            "ay": r["ay"] or "",
            "baslik": r["baslik"] or "",
            "icerik": r["icerik"] or "",
            "url": url,
        })

    conn.close()

    sorted_years = sorted(list(years), reverse=True)
    min_year = min(years) if years else 2019
    max_year = max(years) if years else 2026

    data = {
        "updated_at": datetime.now(timezone.utc).isoformat(),
        "stats": {
            "total_issues": len(distinct_issues),
            "total_articles": len(items),
            "min_year": min_year,
            "max_year": max_year,
            "years": sorted_years,
        },
        "items": items,
    }

    output_path.write_text(json.dumps(data, ensure_ascii=False, indent=None), encoding="utf-8")
    print(f"✅ {len(items)} haber ve {len(distinct_issues)} bülten '{output_path.name}' dosyasına aktarıldı.")
    return len(items)


if __name__ == "__main__":
    export_json()
