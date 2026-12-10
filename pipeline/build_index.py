#!/usr/bin/env python3
"""Build the static data the website reads.

    python pipeline/build_index.py [--site-url https://example.com]

Writes:
  public/data/index.json      every known problem (generated or "coming soon")
  public/data/topics.json     the roadmap stations with counts
  public/data/problems/<slug>/ a copy of content/problems/<slug>/
  public/sitemap.xml, public/robots.txt

Sources, merged in this order:
  raw/index.json          (if you ran fetch.py) - the full problem list
  pipeline/core_set.json  committed metadata for the core interview set
  content/problems/*/meta.json - generated content (wins)
Only metadata (number, title, slug, difficulty, tags, URL) from raw/ is used;
raw problem text is never copied.
"""

from __future__ import annotations

import argparse
import os
import shutil
from datetime import date

from common import (
    CONTENT,
    PUBLIC_DATA,
    RAW,
    RAW_PROBLEMS,
    ROOT,
    STATIONS,
    is_complete,
    load_core_set,
    load_json,
    stations_for_tags,
    write_json,
)

DIFF_ORDER = {"Easy": 0, "Medium": 1, "Hard": 2}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--site-url", default=os.environ.get("SITE_URL", "https://ashoknaik112233.github.io/DSA_Animation_problem_solving"))
    args = ap.parse_args()
    site = args.site_url.rstrip("/")

    problems: dict[str, dict] = {}

    for row in load_json(RAW / "index.json", []) or []:
        raw_detail = load_json(RAW_PROBLEMS / f"{row['slug']}.json", {}) or {}
        tags = [t["slug"] for t in raw_detail.get("topicTags") or []]
        problems[row["slug"]] = {
            "id": row["id"],
            "title": row["title"],
            "slug": row["slug"],
            "difficulty": row["difficulty"],
            "topics": stations_for_tags(tags),
            "pattern": None,
            "hasContent": False,
            "hasAnimation": False,
            "paidOnly": row.get("paidOnly", False),
            "acRate": row.get("acRate"),
            "core": False,
        }

    for row in load_core_set():
        entry = problems.setdefault(row["slug"], {
            "id": row["id"], "title": row["title"], "slug": row["slug"], "difficulty": row["difficulty"],
            "topics": [], "pattern": None, "hasContent": False, "hasAnimation": False,
            "paidOnly": row.get("paidOnly", False), "acRate": None,
        })
        entry["core"] = True
        entry["topics"] = [row["topic"]] + [t for t in entry["topics"] if t != row["topic"]]

    dest_root = PUBLIC_DATA / "problems"
    if dest_root.exists():
        shutil.rmtree(dest_root)
    dest_root.mkdir(parents=True)
    generated = 0
    for folder in sorted(p for p in CONTENT.iterdir() if p.is_dir()) if CONTENT.exists() else []:
        meta = load_json(folder / "meta.json")
        if not meta or not is_complete(folder.name):
            continue
        generated += 1
        entry = problems.get(meta["slug"], {"acRate": None, "paidOnly": False, "core": False})
        entry.update({
            "id": meta["id"], "title": meta["title"], "slug": meta["slug"], "difficulty": meta["difficulty"],
            "topics": meta["topics"], "pattern": meta.get("pattern"), "hasContent": True,
            "hasAnimation": bool(meta.get("hasAnimation", True)),
        })
        problems[meta["slug"]] = entry
        shutil.copytree(folder, dest_root / folder.name)

    rows = sorted(problems.values(), key=lambda p: p["id"])
    # compact keys keep index.json small even with 3,500+ problems
    compact = []
    for p in rows:
        item = {"id": p["id"], "title": p["title"], "slug": p["slug"], "difficulty": p["difficulty"], "topics": p["topics"]}
        if p.get("pattern"):
            item["pattern"] = p["pattern"]
        item["hasContent"] = p["hasContent"]
        item["hasAnimation"] = p["hasAnimation"]
        if p.get("paidOnly"):
            item["paidOnly"] = True
        if p.get("core"):
            item["core"] = True
        if p.get("acRate") is not None:
            item["acRate"] = p["acRate"]
        compact.append(item)
    write_json(PUBLIC_DATA / "index.json", compact, indent=None)

    topics = []
    for order, (slug, name, blurb) in enumerate(STATIONS):
        members = [p for p in rows if slug in p["topics"]]
        topics.append({
            "slug": slug, "name": name, "blurb": blurb, "order": order,
            "count": len(members), "contentCount": sum(1 for p in members if p["hasContent"]),
            "coreCount": sum(1 for p in members if p.get("core")),
        })
    write_json(PUBLIC_DATA / "topics.json", topics)

    today = date.today().isoformat()
    urls = ["/", "/problems", "/about"] + [f"/topic/{t[0]}" for t in STATIONS]
    urls += [f"/problem/{p['slug']}" for p in rows if p["hasContent"]]
    xml = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in urls:
        xml.append(f"  <url><loc>{site}{u}</loc><lastmod>{today}</lastmod></url>")
    xml.append("</urlset>")
    (ROOT / "public" / "sitemap.xml").write_text("\n".join(xml) + "\n", encoding="utf-8")
    (ROOT / "public" / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {site}/sitemap.xml\n", encoding="utf-8")

    print(f"index.json: {len(compact)} problems ({generated} with content) · topics.json: {len(topics)} stations · sitemap: {len(urls)} urls")


if __name__ == "__main__":
    main()
