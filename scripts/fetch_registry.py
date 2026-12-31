import csv
import json
import os
import re
import time
import urllib.request
import urllib.error
from concurrent.futures import ThreadPoolExecutor, as_completed

CACHE_PATH = os.path.join(os.path.dirname(__file__), "registry_cache.json")
ROOT = os.path.dirname(os.path.dirname(__file__))

def collect_all_part_ids():
    ids = set()
    def add_id(val):
        if not val:
            return
        v = val.strip()
        if v.startswith("BBa_"):
            ids.add(v)

    for fname in ["iGEM_2026.csv", "iGEM 2025.csv", "2024 Parts List.csv", "2024 Cloning Vectors.csv"]:
        p = os.path.join(ROOT, fname)
        if not os.path.exists(p):
            continue
        with open(p, encoding="utf-8-sig", errors="replace") as f:
            for row in csv.DictReader(f):
                add_id(row.get("Part Name", ""))

    p22 = os.path.join(ROOT, "2022 Kit Plate 1.csv")
    if os.path.exists(p22):
        with open(p22, encoding="utf-8-sig", errors="replace") as f:
            reader = csv.reader(f, skipinitialspace=True)
            header = [h.strip() for h in next(reader)]
            part_idx = header.index("Part")
            for row in reader:
                if len(row) > part_idx:
                    add_id(row[part_idx])

    return sorted(ids)

def fetch_one(part_id):
    slug = part_id.lower().replace("_", "-")
    url = f"https://api.registry.igem.org/v1/parts/slugs/{slug}"
    req = urllib.request.Request(url, headers={"User-Agent": "iGEM-Kit-Explorer/1.0"})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=6) as resp:
                data = json.loads(resp.read().decode("utf-8"))
                return part_id, {
                    "title": data.get("title") or "",
                    "description": data.get("description") or "",
                    "source": data.get("source") or "",
                    "role": (data.get("role") or {}).get("label", ""),
                    "usageCount": data.get("usageCount", 0),
                    "seqLen": len(data.get("sequence") or ""),
                    "slug": data.get("slug") or slug,
                    "status": data.get("status") or "",
                }
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return part_id, {"_not_found": True}
            if e.code == 429:
                time.sleep(2.0 * (attempt + 1))
                continue
            return part_id, {"_error": f"HTTP {e.code}"}
        except Exception as e:
            if attempt < 1:
                time.sleep(0.5)
            else:
                return part_id, {"_error": str(e)}
    return part_id, {"_error": "max_retries"}

def main():
    cache = {}
    if os.path.exists(CACHE_PATH):
        with open(CACHE_PATH, encoding="utf-8") as f:
            cache = json.load(f)

    all_ids = collect_all_part_ids()
    todo = [pid for pid in all_ids if pid not in cache]
    print(f"Total unique BBa IDs across 2022-2026: {len(all_ids)} | Cached: {len(cache)} | To fetch: {len(todo)}", flush=True)

    if not todo:
        print("All parts already cached.", flush=True)
        return

    done = 0
    ok = 0
    err_429 = 0
    with ThreadPoolExecutor(max_workers=6) as ex:
        futs = {ex.submit(fetch_one, pid): pid for pid in todo}
        for fut in as_completed(futs):
            pid, res = fut.result()
            cache[pid] = res
            done += 1
            if not res.get("_not_found") and not res.get("_error"):
                ok += 1
            elif res.get("_error") == "max_retries":
                err_429 += 1
            if done % 25 == 0 or done == len(todo):
                print(f"Progress: {done}/{len(todo)} (found: {ok}, rate_limited: {err_429})", flush=True)
                with open(CACHE_PATH, "w", encoding="utf-8") as f:
                    json.dump(cache, f, ensure_ascii=False, indent=1)

    print(f"Done! Total cached: {len(cache)}", flush=True)

if __name__ == "__main__":
    main()
