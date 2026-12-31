# -*- coding: utf-8 -*-
"""
Crawl GEMS-Taiwan (2022, 2023, 2024, 2025) unique parts from team wikis
and fetch their official metadata from the iGEM Registry API.
Saves to: scripts/gems_taiwan_parts.json
"""
import json
import os
import re
import time
import urllib.error
import urllib.request

OUT_PATH = os.path.join(os.path.dirname(__file__), "gems_taiwan_parts.json")

WIKI_PAGES = [
    ("2022", "https://2022.igem.wiki/gems-taiwan/parts"),
    ("2023", "https://2023.igem.wiki/gems-taiwan/parts"),
    ("2024", "https://2024.igem.wiki/gems-taiwan/part"),
    ("2024", "https://2024.igem.wiki/gems-taiwan/contribution"),
    ("2024", "https://2024.igem.wiki/gems-taiwan/design"),
    ("2024", "https://2024.igem.wiki/gems-taiwan/parts-collection"),
    ("2025", "https://2025.igem.wiki/gems-taiwan/parts"),
    ("2026", "https://2026.igem.wiki/gems-taiwan/parts"),
]

# Known GEMS-Taiwan prefixes / year-specific unique IDs
GEMS_PREFIXES = ("BBa_K4137", "BBa_K4852", "BBa_K5066", "BBa_25", "BBa_26")


def fetch_text(url):
    req = urllib.request.Request(url, headers={"User-Agent": "GEMS-Gene-Bank/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=10) as r:
            return r.read().decode("utf-8", errors="replace")
    except Exception:
        return ""


def fetch_registry_part(pid):
    slug = pid.lower().replace("_", "-")
    url = f"https://api.registry.igem.org/v1/parts/slugs/{slug}"
    req = urllib.request.Request(url, headers={"User-Agent": "GEMS-Gene-Bank/1.0"})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=10) as r:
                d = json.loads(r.read().decode("utf-8"))
                return {
                    "id": d.get("name") or pid,
                    "slug": d.get("slug") or slug,
                    "title": (d.get("title") or "").strip(),
                    "description": (d.get("description") or "").strip(),
                    "source": (d.get("source") or "").strip(),
                    "role": (d.get("role") or {}).get("label", ""),
                    "seqLen": len(d.get("sequence") or ""),
                    "usageCount": d.get("usageCount", 0),
                    "url": f"https://registry.igem.org/parts/{d.get('slug') or slug}",
                }
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            if e.code == 429:
                time.sleep(2.5 * (attempt + 1))
                continue
            return None
        except Exception:
            time.sleep(0.8)
    return None


def main():
    existing = {}
    if os.path.exists(OUT_PATH):
        with open(OUT_PATH, encoding="utf-8") as f:
            for item in json.load(f):
                existing[item["id"]] = item

    found = {}  # pid -> year
    for yr, url in WIKI_PAGES:
        html = fetch_text(url)
        if not html:
            continue
        bbas = sorted(set(re.findall(r"BBa_[A-Za-z0-9]+", html)))
        print(f"[{yr}] {url} -> {len(bbas)} BBa IDs", flush=True)
        for pid in bbas:
            if pid.startswith(GEMS_PREFIXES) or (yr == "2025" and pid.startswith("BBa_K5117")):
                found.setdefault(pid, yr)

    for i in range(16):
        pid = f"BBa_K5066{i:03d}"
        if pid not in found:
            found[pid] = "2024"

    results = list(existing.values())
    todo = [(pid, yr) for pid, yr in sorted(found.items(), key=lambda x: (x[1], x[0])) if pid not in existing]
    print(f"\nExisting cached: {len(existing)} | New GEMS-Taiwan parts to fetch: {len(todo)}", flush=True)
    for pid, yr in todo:
        info = fetch_registry_part(pid)
        time.sleep(0.25)
        if info:
            info["gemsYear"] = yr
            results.append(info)
            print(f"  OK [{yr}] {pid:14s} | {info['role']:18s} | {info['title'][:60]}", flush=True)
        else:
            if not pid.startswith("BBa_K5066"):
                print(f"  MISS [{yr}] {pid}", flush=True)

    with open(OUT_PATH, "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=2)
    print(f"\nSaved {len(results)} verified GEMS-Taiwan parts to {OUT_PATH}", flush=True)


if __name__ == "__main__":
    main()
