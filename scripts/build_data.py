# -*- coding: utf-8 -*-
"""
Build unified bilingual (ZH/EN) multi-year iGEM Distribution Kit dataset (2022–2026)
for the interactive static web application.
Outputs: web/data/kit_data.js
"""

import csv
import json
import os
import re
import xml.etree.ElementTree as ET
import zipfile
from collections import defaultdict

from catalog_enrichment import apply_catalog_enrichment
from composite_knowledge import COMPOSITE_DB
from enzyme_enrichment import apply_enzyme_enrichment
from vector_enrichment import apply_vector_enrichment
from curated_knowledge import (
    ANDERSON_PROMOTERS,
    APP_CATEGORIES,
    CATEGORIES,
    COMPARISONS,
    CRISPR_DB,
    HILL_CELLO_REPRESSORS,
    HILL_MARIONETTE,
    INDUCER_SYSTEMS,
    QS_DB,
    RBS_DATA,
    REPORTER_DB,
    SPECIAL_FUNCTIONS_DB,
    TERMINATOR_DATA,
    TETR_ORTHOLOGS,
    YEAST_PROMOTERS,
)

ROOT = os.path.dirname(os.path.dirname(__file__))
CACHE_PATH = os.path.join(os.path.dirname(__file__), "registry_cache.json")
OUT_DIR = os.path.join(ROOT, "web", "data")
OUT_JS = os.path.join(OUT_DIR, "kit_data.js")


def load_registry_cache():
    if os.path.exists(CACHE_PATH):
        with open(CACHE_PATH, encoding="utf-8") as f:
            raw = json.load(f)
        return {k: v for k, v in raw.items() if not v.get("_not_found") and not v.get("_error")}
    return {}


def normalize_well(w):
    if not w:
        return ""
    w = w.strip().upper()
    m = re.match(r"^(\d+)([A-P])$", w)
    if m:
        return f"{m.group(2)}{int(m.group(1))}"
    m2 = re.match(r"^([A-P])0*(\d+)$", w)
    if m2:
        return f"{m2.group(1)}{int(m2.group(2))}"
    return w


def clean_role(role_str):
    if not role_str:
        return ""
    if "]" in role_str:
        return role_str.split("]")[-1].strip()
    return role_str.strip()


def make_registry_url(part_id, existing_url=""):
    if existing_url and existing_url.startswith("http"):
        return existing_url
    if part_id.startswith("BBa_"):
        slug = part_id.lower().replace("_", "-")
        return f"https://registry.igem.org/parts/{slug}"
    if part_id.startswith("BBF10K_"):
        return f"https://freegenes.github.io/genes/{part_id}.html"
    return ""


def extract_insert_len(seq, flank_site="", f5="", f3=""):
    """Extract exact insert length (bp) from circular Full Plasmid Seq via Type IIS or BioBrick cut sites."""
    if not seq:
        return ""
    s = seq.strip().lower()
    n = len(s)
    if n < 200:
        return ""
    s2 = s + s
    fs = (flank_site or "").lower()

    # 1. Type IIS BsaI / BsmBI
    if "bsai" in fs or (not fs and "ggtctc" in s and "gagacc" in s):
        p5 = f5.strip().lower() if f5 and len(f5.strip()) == 4 else ""
        p3 = f3.strip().lower() if f3 and len(f3.strip()) == 4 else ""
        starts = [m.start() + 7 for m in re.finditer("ggtctc", s2) if m.start() < n]
        ends = [m.start() - 1 for m in re.finditer("gagacc", s2) if m.start() < n]
        if p5:
            starts = [p for p in starts if s2[p : p + 4] == p5] or starts
        if p3:
            ends = [p for p in ends if s2[p - 4 : p] == p3] or ends
        best = None
        for st in starts:
            for en in ends:
                d = (en - st) % n
                if 10 <= d <= n - 1200:
                    if best is None or d < best:
                        best = d
        if best is not None:
            return str(best)

    if "bsmbi" in fs or ("cgtctc" in s and "gagacg" in s):
        starts = [m.start() + 7 for m in re.finditer("cgtctc", s2) if m.start() < n]
        ends = [m.start() - 1 for m in re.finditer("gagacg", s2) if m.start() < n]
        best = None
        for st in starts:
            for en in ends:
                d = (en - st) % n
                if 10 <= d <= n - 1200:
                    if best is None or d < best:
                        best = d
        if best is not None:
            return str(best)

    # 2. BioBrick RFC 10 prefix/suffix
    m_pre = re.search(r"gaattcgcggccgcttctaga?", s2)
    m_suf = re.search(r"tactagtagcggccgctgcag", s2)
    if m_pre and m_suf:
        d = (m_suf.start() - m_pre.end()) % n
        if 10 <= d <= n - 1200:
            return str(d)
    return ""


def parse_modern_csv(fname, year, is_vectors=False):
    path = os.path.join(ROOT, fname)
    if not os.path.exists(path):
        return []
    entries = []
    with open(path, encoding="utf-8-sig", errors="replace") as f:
        for row in csv.DictReader(f):
            pid = (row.get("Part Name") or "").strip()
            name = (row.get("Short Desc / Name") or "").strip()
            if not pid and not name:
                continue
            if not pid:
                pid = re.sub(r"[^A-Za-z0-9_]+", "_", name)[:32]
            kp = (row.get("KP") or "").strip()
            well = normalize_well(row.get("Well") or "")
            plate_label = f"Kit Plate {kp}" if kp else "Kit Plate 1"
            role = clean_role(row.get("Part Role") or row.get("Part Type (unified)") or ("Plasmid Vector" if is_vectors else ""))
            entries.append({
                "year": year,
                "id": pid,
                "name": name or pid,
                "url": make_registry_url(pid, (row.get("Part URL") or "").strip()),
                "role": role,
                "collection": (row.get("Collection") or "").strip(),
                "assembly": (row.get("Assembly Format") or "").strip(),
                "flankSite": (row.get("Flanking restriction site") or "").strip(),
                "flank5": (row.get("Flanking 5' FS") or "").strip(),
                "flank3": (row.get("Flanking 3' FS") or "").strip(),
                "asmSite": (row.get("Assembly restriction site") or "").strip(),
                "asm5": (row.get("Assembly 5' FS") or "").strip(),
                "asm3": (row.get("Assembly 3' FS") or "").strip(),
                "backbone": (row.get("Plasmid Backbone") or "").strip(),
                "copyNumber": (row.get("Copy Number") or "").strip(),
                "resistance": (row.get("Resistance Marker") or "").strip(),
                "origin": (row.get("Replication Origin") or "").strip(),
                "seqLen": (row.get("Full Plasmid Seq Length") or "").strip(),
                "partLen": "" if is_vectors else extract_insert_len(
                    row.get("Full Plasmid Seq") or "",
                    row.get("Flanking restriction site") or "",
                    row.get("Flanking 5' FS") or "",
                    row.get("Flanking 3' FS") or "",
                ),
                "seqStatus": (row.get("Sequencing Status") or row.get("2025 Status") or "").strip(),
                "plate": plate_label,
                "well": well,
            })
    return entries


def parse_gems_taiwan_json():
    path = os.path.join(os.path.dirname(__file__), "gems_taiwan_parts.json")
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8") as f:
        items = json.load(f)
    entries = []
    for it in items:
        yr = it.get("gemsYear", "")
        pid = it["id"]
        title = it.get("title") or pid
        role = it.get("role") or "Engineered Region"
        entries.append({
            "year": f"GEMS_{yr}",
            "id": pid,
            "name": title,
            "url": it.get("url") or make_registry_url(pid),
            "role": role,
            "collection": f"GEMS-Taiwan {yr}",
            "assembly": "Type IIS / BioBrick (GEMS-Taiwan)",
            "flankSite": "BsaI / RFC 10",
            "flank5": "",
            "flank3": "",
            "asmSite": "",
            "asm5": "",
            "asm3": "",
            "backbone": "",
            "copyNumber": "",
            "resistance": "",
            "origin": "",
            "seqLen": str(it.get("seqLen") or ""),
            "partLen": str(it.get("seqLen") or ""),
            "seqStatus": f"iGEM Registry ({yr})",
            "plate": f"GEMS-Taiwan {yr} Registry",
            "well": "",
            "gemsDesc": it.get("description") or "",
            "gemsSource": it.get("source") or "",
            "gemsYear": yr,
        })
    return entries


# Exact SubtiToolKit (STK, EcoFlex-derived) 4-bp overhangs from Sheet 5 "Primer design"
STK_LEVEL_SYNTAX = {
    "0":   ("BpiI",  "",     "",     "BsaI",  "AGAG", "ACGG"),
    "0A":  ("BsaI",  "AGAG", "ACAT", "",      "",     ""),
    "0B":  ("BsaI",  "ACAT", "TATG", "",      "",     ""),
    "0AB": ("BsaI",  "AGAG", "TATG", "",      "",     ""),
    "0C":  ("BsaI",  "TATG", "GACA", "",      "",     ""),
    "0Cx": ("BsaI",  "TATG", "CGAA", "",      "",     ""),
    "0Cy": ("BsaI",  "CGAA", "GGTA", "",      "",     ""),
    "0Cz": ("BsaI",  "GGTA", "GACA", "",      "",     ""),
    "0D":  ("BsaI",  "GACA", "ACGG", "",      "",     ""),
    "1A":  ("BsmBI", "TGCA", "CTAT", "BsaI",  "AGAG", "ACGG"),
    "1B":  ("BsmBI", "CTAT", "GCTA", "BsaI",  "AGAG", "ACGG"),
    "1C":  ("BsmBI", "GCTA", "GTAC", "BsaI",  "AGAG", "ACGG"),
    "1D":  ("BsmBI", "GTAC", "TCCA", "BsaI",  "AGAG", "ACGG"),
    "2A":  ("BsaI",  "TGCA", "CTAT", "BsmBI", "TGCA", "TCCA"),
    "2B":  ("BsaI",  "CTAT", "GCTA", "BsmBI", "TGCA", "TCCA"),
    "2C":  ("BsaI",  "GCTA", "GTAC", "BsmBI", "TGCA", "TCCA"),
    "2D":  ("BsaI",  "GTAC", "TCCA", "BsmBI", "TGCA", "TCCA"),
    "SE1": ("BsaI",  "AGAG", "ACGG", "BsaI",  "AGAG", "ACGG"),
    "SE2": ("BsmBI", "TGCA", "TCCA", "BsmBI", "TGCA", "TCCA"),
}


def parse_subtitoolkit_xlsx():
    path = os.path.join(ROOT, "SubtiToolKit-Library.xlsx")
    if not os.path.exists(path):
        return []
    ns = {"x": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
    with zipfile.ZipFile(path) as zf:
        ss = []
        if "xl/sharedStrings.xml" in zf.namelist():
            root_ss = ET.fromstring(zf.read("xl/sharedStrings.xml"))
            for si in root_ss.findall("x:si", ns):
                ss.append("".join(t.text or "" for t in si.findall(".//x:t", ns)))
        root_sh = ET.fromstring(zf.read("xl/worksheets/sheet1.xml"))
        rows_raw = []
        for row in root_sh.findall(".//x:sheetData/x:row", ns):
            vals = {}
            for c in row.findall("x:c", ns):
                ref = c.attrib.get("r", "")
                col_letters = re.match(r"([A-Z]+)", ref).group(1)
                t = c.attrib.get("t")
                v_el = c.find("x:v", ns)
                if v_el is None or v_el.text is None:
                    val = ""
                elif t == "s":
                    val = ss[int(v_el.text)]
                else:
                    val = v_el.text
                vals[col_letters] = val.strip()
            rows_raw.append(vals)

    entries = []
    for r in rows_raw[1:]:
        well = normalize_well(r.get("A", ""))
        pid = r.get("C", "").strip()
        name = r.get("D", "").strip()
        if not pid or not name:
            continue
        size = r.get("B", "")
        level = r.get("E", "").strip()
        ptype = r.get("F", "").strip()
        cargo = r.get("G", "").strip()
        res_ec = r.get("H", "").strip().title()
        res_bs = r.get("I", "").strip()
        desc = r.get("K", "").strip()
        notes = r.get("L", "").strip()

        flank_site, f5, f3, asm_site, a5, a3 = STK_LEVEL_SYNTAX.get(level, ("BsaI", "", "", "", "", ""))
        res = res_ec
        if res_bs and res_bs.upper() != "X":
            res = f"{res_ec} (E. coli) / {res_bs.title()} (B. subtilis)"

        asm_fmt = f"Type IIS STK Level {level} (EcoFlex)" if level else "Type IIS STK (EcoFlex)"
        if ptype.upper() == "VECTOR":
            role = "Plasmid Vector"
        elif "PROMOTER" in ptype.upper():
            role = "Promoter"
        elif "RBS" in ptype.upper():
            role = "Ribosome Entry Site"
        elif "TERMINATOR" in ptype.upper():
            role = "Terminator"
        elif "CDS" in ptype.upper() or "GFP" in cargo.upper() or "RFP" in cargo.upper() or "YFP" in cargo.upper() or "CFP" in cargo.upper() or "SCARLET" in cargo.upper() or "CHERRY" in cargo.upper() or "ORANGE" in cargo.upper():
            role = "CDS"
        else:
            role = ptype.title() or "Engineered Region"

        entries.append({
            "year": "STK",
            "id": pid,
            "name": name,
            "url": notes if notes.startswith("http") else "https://github.com/diego-alvarez/SubtiToolKit",
            "role": role,
            "collection": "SubtiToolKit (B. subtilis)",
            "assembly": asm_fmt,
            "flankSite": flank_site,
            "flank5": f5,
            "flank3": f3,
            "asmSite": asm_site,
            "asm5": a5,
            "asm3": a3,
            "backbone": f"pSTK-{level}" if level else "pSTK",
            "copyNumber": "high (E. coli)" if "SE" not in level else "shuttle (pNW33N)",
            "resistance": res,
            "origin": "ColE1 / pNW33N" if "SE" in level else "ColE1",
            "seqLen": size,
            "seqStatus": "Verified (STK)",
            "plate": "SubtiToolKit 96-Well Plate",
            "well": well,
            "stkDesc": desc,
            "stkNotes": notes,
            "stkLevel": level,
        })
    return entries


def parse_gems_taiwan_json():
    path = os.path.join(os.path.dirname(__file__), "gems_taiwan_parts.json")
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8") as f:
        items = json.load(f)
    entries = []
    for it in items:
        yr = it.get("gemsYear", "")
        pid = it["id"]
        title = it.get("title") or pid
        role = it.get("role") or "Engineered Region"
        entries.append({
            "year": f"GEMS_{yr}",
            "id": pid,
            "name": title,
            "url": it.get("url") or make_registry_url(pid),
            "role": role,
            "collection": f"GEMS-Taiwan {yr}",
            "assembly": "Type IIS / BioBrick (GEMS-Taiwan)",
            "flankSite": "BsaI / RFC 10",
            "flank5": "",
            "flank3": "",
            "asmSite": "",
            "asm5": "",
            "asm3": "",
            "backbone": "",
            "copyNumber": "",
            "resistance": "",
            "origin": "",
            "seqLen": str(it.get("seqLen") or ""),
            "partLen": str(it.get("seqLen") or ""),
            "seqStatus": f"iGEM Registry ({yr})",
            "plate": f"GEMS-Taiwan {yr} Registry",
            "well": "",
            "gemsDesc": it.get("description") or "",
            "gemsSource": it.get("source") or "",
            "gemsYear": yr,
        })
    return entries


def parse_2022_plate1():
    path = os.path.join(ROOT, "2022 Kit Plate 1.csv")
    if not os.path.exists(path):
        return []
    entries = []
    with open(path, encoding="utf-8-sig", errors="replace") as f:
        reader = csv.reader(f, skipinitialspace=True)
        header = [h.strip() for h in next(reader)]
        idx = {h: i for i, h in enumerate(header)}

        def g(row, key):
            i = idx.get(key)
            if i is None or i >= len(row):
                return ""
            return row[i].strip()

        for row in reader:
            pid = g(row, "Part")
            if not pid:
                continue
            well = normalize_well(g(row, "Well"))
            desc = g(row, "Short Description")
            ptype = g(row, "Type")
            backbone = g(row, "Plasmid")
            res = g(row, "Resistance")
            if res == "--":
                res = "Chloramphenicol" if "C" in backbone else ("Ampicillin" if "A" in backbone else ("Kanamycin" if "K" in backbone else ""))
            entries.append({
                "year": "2022",
                "id": pid,
                "name": desc or pid,
                "url": make_registry_url(pid),
                "role": ptype,
                "collection": f"2022 BioBrick ({ptype})" if ptype else "2022 BioBrick",
                "assembly": "BioBrick RFC 10",
                "flankSite": "EcoRI/XbaI/SpeI/PstI",
                "flank5": "",
                "flank3": "",
                "asmSite": "",
                "asm5": "",
                "asm3": "",
                "backbone": backbone,
                "copyNumber": "high" if "pSB1" in backbone else ("low" if "pSB4" in backbone else ("medium" if "pSB3" in backbone else "")),
                "resistance": res,
                "origin": "",
                "seqLen": "",
                "seqStatus": g(row, "Well Status"),
                "plate": "Kit Plate 1 (BioBrick)",
                "well": well,
            })
    return entries


def parse_gems_taiwan_json():
    path = os.path.join(os.path.dirname(__file__), "gems_taiwan_parts.json")
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8") as f:
        items = json.load(f)
    entries = []
    for it in items:
        yr = it.get("gemsYear", "")
        pid = it["id"]
        title = it.get("title") or pid
        role = it.get("role") or "Engineered Region"
        entries.append({
            "year": f"GEMS_{yr}",
            "id": pid,
            "name": title,
            "url": it.get("url") or make_registry_url(pid),
            "role": role,
            "collection": f"GEMS-Taiwan {yr}",
            "assembly": "Type IIS / BioBrick (GEMS-Taiwan)",
            "flankSite": "BsaI / RFC 10",
            "flank5": "",
            "flank3": "",
            "asmSite": "",
            "asm5": "",
            "asm3": "",
            "backbone": "",
            "copyNumber": "",
            "resistance": "",
            "origin": "",
            "seqLen": str(it.get("seqLen") or ""),
            "partLen": str(it.get("seqLen") or ""),
            "seqStatus": f"iGEM Registry ({yr})",
            "plate": f"GEMS-Taiwan {yr} Registry",
            "well": "",
            "gemsDesc": it.get("description") or "",
            "gemsSource": it.get("source") or "",
            "gemsYear": yr,
        })
    return entries


# Exact SubtiToolKit (STK, EcoFlex-derived) 4-bp overhangs from Sheet 5 "Primer design"
STK_LEVEL_SYNTAX = {
    "0":   ("BpiI",  "",     "",     "BsaI",  "AGAG", "ACGG"),
    "0A":  ("BsaI",  "AGAG", "ACAT", "",      "",     ""),
    "0B":  ("BsaI",  "ACAT", "TATG", "",      "",     ""),
    "0AB": ("BsaI",  "AGAG", "TATG", "",      "",     ""),
    "0C":  ("BsaI",  "TATG", "GACA", "",      "",     ""),
    "0Cx": ("BsaI",  "TATG", "CGAA", "",      "",     ""),
    "0Cy": ("BsaI",  "CGAA", "GGTA", "",      "",     ""),
    "0Cz": ("BsaI",  "GGTA", "GACA", "",      "",     ""),
    "0D":  ("BsaI",  "GACA", "ACGG", "",      "",     ""),
    "1A":  ("BsmBI", "TGCA", "CTAT", "BsaI",  "AGAG", "ACGG"),
    "1B":  ("BsmBI", "CTAT", "GCTA", "BsaI",  "AGAG", "ACGG"),
    "1C":  ("BsmBI", "GCTA", "GTAC", "BsaI",  "AGAG", "ACGG"),
    "1D":  ("BsmBI", "GTAC", "TCCA", "BsaI",  "AGAG", "ACGG"),
    "2A":  ("BsaI",  "TGCA", "CTAT", "BsmBI", "TGCA", "TCCA"),
    "2B":  ("BsaI",  "CTAT", "GCTA", "BsmBI", "TGCA", "TCCA"),
    "2C":  ("BsaI",  "GCTA", "GTAC", "BsmBI", "TGCA", "TCCA"),
    "2D":  ("BsaI",  "GTAC", "TCCA", "BsmBI", "TGCA", "TCCA"),
    "SE1": ("BsaI",  "AGAG", "ACGG", "BsaI",  "AGAG", "ACGG"),
    "SE2": ("BsmBI", "TGCA", "TCCA", "BsmBI", "TGCA", "TCCA"),
}


def parse_subtitoolkit_xlsx():
    path = os.path.join(ROOT, "SubtiToolKit-Library.xlsx")
    if not os.path.exists(path):
        return []
    ns = {"x": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
    with zipfile.ZipFile(path) as zf:
        ss = []
        if "xl/sharedStrings.xml" in zf.namelist():
            root_ss = ET.fromstring(zf.read("xl/sharedStrings.xml"))
            for si in root_ss.findall("x:si", ns):
                ss.append("".join(t.text or "" for t in si.findall(".//x:t", ns)))
        root_sh = ET.fromstring(zf.read("xl/worksheets/sheet1.xml"))
        rows_raw = []
        for row in root_sh.findall(".//x:sheetData/x:row", ns):
            vals = {}
            for c in row.findall("x:c", ns):
                ref = c.attrib.get("r", "")
                col_letters = re.match(r"([A-Z]+)", ref).group(1)
                t = c.attrib.get("t")
                v_el = c.find("x:v", ns)
                if v_el is None or v_el.text is None:
                    val = ""
                elif t == "s":
                    val = ss[int(v_el.text)]
                else:
                    val = v_el.text
                vals[col_letters] = val.strip()
            rows_raw.append(vals)

    entries = []
    for r in rows_raw[1:]:
        well = normalize_well(r.get("A", ""))
        pid = r.get("C", "").strip()
        name = r.get("D", "").strip()
        if not pid or not name:
            continue
        size = r.get("B", "")
        level = r.get("E", "").strip()
        ptype = r.get("F", "").strip()
        cargo = r.get("G", "").strip()
        res_ec = r.get("H", "").strip().title()
        res_bs = r.get("I", "").strip()
        desc = r.get("K", "").strip()
        notes = r.get("L", "").strip()

        flank_site, f5, f3, asm_site, a5, a3 = STK_LEVEL_SYNTAX.get(level, ("BsaI", "", "", "", "", ""))
        res = res_ec
        if res_bs and res_bs.upper() != "X":
            res = f"{res_ec} (E. coli) / {res_bs.title()} (B. subtilis)"

        asm_fmt = f"Type IIS STK Level {level} (EcoFlex)" if level else "Type IIS STK (EcoFlex)"
        if ptype.upper() == "VECTOR":
            role = "Plasmid Vector"
        elif "PROMOTER" in ptype.upper():
            role = "Promoter"
        elif "RBS" in ptype.upper():
            role = "Ribosome Entry Site"
        elif "TERMINATOR" in ptype.upper():
            role = "Terminator"
        elif "CDS" in ptype.upper() or "GFP" in cargo.upper() or "RFP" in cargo.upper() or "YFP" in cargo.upper() or "CFP" in cargo.upper() or "SCARLET" in cargo.upper() or "CHERRY" in cargo.upper() or "ORANGE" in cargo.upper():
            role = "CDS"
        else:
            role = ptype.title() or "Engineered Region"

        entries.append({
            "year": "STK",
            "id": pid,
            "name": name,
            "url": notes if notes.startswith("http") else "https://github.com/diego-alvarez/SubtiToolKit",
            "role": role,
            "collection": "SubtiToolKit (B. subtilis)",
            "assembly": asm_fmt,
            "flankSite": flank_site,
            "flank5": f5,
            "flank3": f3,
            "asmSite": asm_site,
            "asm5": a5,
            "asm3": a3,
            "backbone": f"pSTK-{level}" if level else "pSTK",
            "copyNumber": "high (E. coli)" if "SE" not in level else "shuttle (pNW33N)",
            "resistance": res,
            "origin": "ColE1 / pNW33N" if "SE" in level else "ColE1",
            "seqLen": size,
            "seqStatus": "Verified (STK)",
            "plate": "SubtiToolKit 96-Well Plate",
            "well": well,
            "stkDesc": desc,
            "stkNotes": notes,
            "stkLevel": level,
        })
    return entries


def parse_gems_taiwan_json():
    path = os.path.join(os.path.dirname(__file__), "gems_taiwan_parts.json")
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8") as f:
        items = json.load(f)
    entries = []
    for it in items:
        yr = it.get("gemsYear", "")
        pid = it["id"]
        title = it.get("title") or pid
        role = it.get("role") or "Engineered Region"
        entries.append({
            "year": f"GEMS_{yr}",
            "id": pid,
            "name": title,
            "url": it.get("url") or make_registry_url(pid),
            "role": role,
            "collection": f"GEMS-Taiwan {yr}",
            "assembly": "Type IIS / BioBrick (GEMS-Taiwan)",
            "flankSite": "BsaI / RFC 10",
            "flank5": "",
            "flank3": "",
            "asmSite": "",
            "asm5": "",
            "asm3": "",
            "backbone": "",
            "copyNumber": "",
            "resistance": "",
            "origin": "",
            "seqLen": str(it.get("seqLen") or ""),
            "partLen": str(it.get("seqLen") or ""),
            "seqStatus": f"iGEM Registry ({yr})",
            "plate": f"GEMS-Taiwan {yr} Registry",
            "well": "",
            "gemsDesc": it.get("description") or "",
            "gemsSource": it.get("source") or "",
            "gemsYear": yr,
        })
    return entries


def parse_2022_plate2():
    path = os.path.join(ROOT, "iGEM_2022_distribution_kit_plate_2_FreeGenes_parts_plate_map.csv")
    if not os.path.exists(path):
        return []
    entries = []
    with open(path, encoding="utf-8-sig", errors="replace") as f:
        for row in csv.DictReader(f):
            col = (row.get("FreeGenes Collection") or "").strip()
            name = (row.get("Gene or Insert Name") or "").strip()
            bbf = (row.get("BBF ID") or "").strip()
            if col == "[BLANK WELL]" or not name or name == "[BLANK WELL]":
                continue
            pid = bbf or re.sub(r"[^A-Za-z0-9_]+", "_", name)[:32]
            well = normalize_well(row.get("Well Location") or "")
            entries.append({
                "year": "2022",
                "id": pid,
                "name": name,
                "url": make_registry_url(pid),
                "role": "CDS" if col in ("Open Enzymes", "Open Reporters") else "Engineered Region",
                "collection": col,
                "assembly": "Type IIS L0 Part (FreeGenes)",
                "flankSite": "BsaI",
                "flank5": "",
                "flank3": "",
                "asmSite": "",
                "asm5": "",
                "asm3": "",
                "backbone": (row.get("Backbone Name") or "").strip(),
                "copyNumber": (row.get("Copy Number") or "").strip(),
                "resistance": (row.get("Bacterial Resistance") or "").strip().capitalize(),
                "origin": (row.get("Replication Origin") or "").strip(),
                "seqLen": (row.get("Construct Length") or "").strip(),
                "partLen": (row.get("Insert Length") or "").strip(),
                "seqStatus": "OK",
                "plate": "Kit Plate 2 (FreeGenes)",
                "well": well,
            })
    return entries


def parse_gems_taiwan_json():
    path = os.path.join(os.path.dirname(__file__), "gems_taiwan_parts.json")
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8") as f:
        items = json.load(f)
    entries = []
    for it in items:
        yr = it.get("gemsYear", "")
        pid = it["id"]
        title = it.get("title") or pid
        role = it.get("role") or "Engineered Region"
        entries.append({
            "year": f"GEMS_{yr}",
            "id": pid,
            "name": title,
            "url": it.get("url") or make_registry_url(pid),
            "role": role,
            "collection": f"GEMS-Taiwan {yr}",
            "assembly": "Type IIS / BioBrick (GEMS-Taiwan)",
            "flankSite": "BsaI / RFC 10",
            "flank5": "",
            "flank3": "",
            "asmSite": "",
            "asm5": "",
            "asm3": "",
            "backbone": "",
            "copyNumber": "",
            "resistance": "",
            "origin": "",
            "seqLen": str(it.get("seqLen") or ""),
            "partLen": str(it.get("seqLen") or ""),
            "seqStatus": f"iGEM Registry ({yr})",
            "plate": f"GEMS-Taiwan {yr} Registry",
            "well": "",
            "gemsDesc": it.get("description") or "",
            "gemsSource": it.get("source") or "",
            "gemsYear": yr,
        })
    return entries


# Exact SubtiToolKit (STK, EcoFlex-derived) 4-bp overhangs from Sheet 5 "Primer design"
STK_LEVEL_SYNTAX = {
    "0":   ("BpiI",  "",     "",     "BsaI",  "AGAG", "ACGG"),
    "0A":  ("BsaI",  "AGAG", "ACAT", "",      "",     ""),
    "0B":  ("BsaI",  "ACAT", "TATG", "",      "",     ""),
    "0AB": ("BsaI",  "AGAG", "TATG", "",      "",     ""),
    "0C":  ("BsaI",  "TATG", "GACA", "",      "",     ""),
    "0Cx": ("BsaI",  "TATG", "CGAA", "",      "",     ""),
    "0Cy": ("BsaI",  "CGAA", "GGTA", "",      "",     ""),
    "0Cz": ("BsaI",  "GGTA", "GACA", "",      "",     ""),
    "0D":  ("BsaI",  "GACA", "ACGG", "",      "",     ""),
    "1A":  ("BsmBI", "TGCA", "CTAT", "BsaI",  "AGAG", "ACGG"),
    "1B":  ("BsmBI", "CTAT", "GCTA", "BsaI",  "AGAG", "ACGG"),
    "1C":  ("BsmBI", "GCTA", "GTAC", "BsaI",  "AGAG", "ACGG"),
    "1D":  ("BsmBI", "GTAC", "TCCA", "BsaI",  "AGAG", "ACGG"),
    "2A":  ("BsaI",  "TGCA", "CTAT", "BsmBI", "TGCA", "TCCA"),
    "2B":  ("BsaI",  "CTAT", "GCTA", "BsmBI", "TGCA", "TCCA"),
    "2C":  ("BsaI",  "GCTA", "GTAC", "BsmBI", "TGCA", "TCCA"),
    "2D":  ("BsaI",  "GTAC", "TCCA", "BsmBI", "TGCA", "TCCA"),
    "SE1": ("BsaI",  "AGAG", "ACGG", "BsaI",  "AGAG", "ACGG"),
    "SE2": ("BsmBI", "TGCA", "TCCA", "BsmBI", "TGCA", "TCCA"),
}


def parse_subtitoolkit_xlsx():
    path = os.path.join(ROOT, "SubtiToolKit-Library.xlsx")
    if not os.path.exists(path):
        return []
    ns = {"x": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
    with zipfile.ZipFile(path) as zf:
        ss = []
        if "xl/sharedStrings.xml" in zf.namelist():
            root_ss = ET.fromstring(zf.read("xl/sharedStrings.xml"))
            for si in root_ss.findall("x:si", ns):
                ss.append("".join(t.text or "" for t in si.findall(".//x:t", ns)))
        root_sh = ET.fromstring(zf.read("xl/worksheets/sheet1.xml"))
        rows_raw = []
        for row in root_sh.findall(".//x:sheetData/x:row", ns):
            vals = {}
            for c in row.findall("x:c", ns):
                ref = c.attrib.get("r", "")
                col_letters = re.match(r"([A-Z]+)", ref).group(1)
                t = c.attrib.get("t")
                v_el = c.find("x:v", ns)
                if v_el is None or v_el.text is None:
                    val = ""
                elif t == "s":
                    val = ss[int(v_el.text)]
                else:
                    val = v_el.text
                vals[col_letters] = val.strip()
            rows_raw.append(vals)

    entries = []
    for r in rows_raw[1:]:
        well = normalize_well(r.get("A", ""))
        pid = r.get("C", "").strip()
        name = r.get("D", "").strip()
        if not pid or not name:
            continue
        size = r.get("B", "")
        level = r.get("E", "").strip()
        ptype = r.get("F", "").strip()
        cargo = r.get("G", "").strip()
        res_ec = r.get("H", "").strip().title()
        res_bs = r.get("I", "").strip()
        desc = r.get("K", "").strip()
        notes = r.get("L", "").strip()

        flank_site, f5, f3, asm_site, a5, a3 = STK_LEVEL_SYNTAX.get(level, ("BsaI", "", "", "", "", ""))
        res = res_ec
        if res_bs and res_bs.upper() != "X":
            res = f"{res_ec} (E. coli) / {res_bs.title()} (B. subtilis)"

        asm_fmt = f"Type IIS STK Level {level} (EcoFlex)" if level else "Type IIS STK (EcoFlex)"
        if ptype.upper() == "VECTOR":
            role = "Plasmid Vector"
        elif "PROMOTER" in ptype.upper():
            role = "Promoter"
        elif "RBS" in ptype.upper():
            role = "Ribosome Entry Site"
        elif "TERMINATOR" in ptype.upper():
            role = "Terminator"
        elif "CDS" in ptype.upper() or "GFP" in cargo.upper() or "RFP" in cargo.upper() or "YFP" in cargo.upper() or "CFP" in cargo.upper() or "SCARLET" in cargo.upper() or "CHERRY" in cargo.upper() or "ORANGE" in cargo.upper():
            role = "CDS"
        else:
            role = ptype.title() or "Engineered Region"

        entries.append({
            "year": "STK",
            "id": pid,
            "name": name,
            "url": notes if notes.startswith("http") else "https://github.com/diego-alvarez/SubtiToolKit",
            "role": role,
            "collection": "SubtiToolKit (B. subtilis)",
            "assembly": asm_fmt,
            "flankSite": flank_site,
            "flank5": f5,
            "flank3": f3,
            "asmSite": asm_site,
            "asm5": a5,
            "asm3": a3,
            "backbone": f"pSTK-{level}" if level else "pSTK",
            "copyNumber": "high (E. coli)" if "SE" not in level else "shuttle (pNW33N)",
            "resistance": res,
            "origin": "ColE1 / pNW33N" if "SE" in level else "ColE1",
            "seqLen": size,
            "seqStatus": "Verified (STK)",
            "plate": "SubtiToolKit 96-Well Plate",
            "well": well,
            "stkDesc": desc,
            "stkNotes": notes,
            "stkLevel": level,
        })
    return entries


def parse_gems_taiwan_json():
    path = os.path.join(os.path.dirname(__file__), "gems_taiwan_parts.json")
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8") as f:
        items = json.load(f)
    entries = []
    for it in items:
        yr = it.get("gemsYear", "")
        pid = it["id"]
        title = it.get("title") or pid
        role = it.get("role") or "Engineered Region"
        entries.append({
            "year": f"GEMS_{yr}",
            "id": pid,
            "name": title,
            "url": it.get("url") or make_registry_url(pid),
            "role": role,
            "collection": f"GEMS-Taiwan {yr}",
            "assembly": "Type IIS / BioBrick (GEMS-Taiwan)",
            "flankSite": "BsaI / RFC 10",
            "flank5": "",
            "flank3": "",
            "asmSite": "",
            "asm5": "",
            "asm3": "",
            "backbone": "",
            "copyNumber": "",
            "resistance": "",
            "origin": "",
            "seqLen": str(it.get("seqLen") or ""),
            "partLen": str(it.get("seqLen") or ""),
            "seqStatus": f"iGEM Registry ({yr})",
            "plate": f"GEMS-Taiwan {yr} Registry",
            "well": "",
            "gemsDesc": it.get("description") or "",
            "gemsSource": it.get("source") or "",
            "gemsYear": yr,
        })
    return entries


def classify_enzyme_sub(low_name, low_col):
    if "plastic" in low_col or "petase" in low_name or "bhet" in low_name:
        return "enz_plastic"
    if any(k in low_name for k in ("protease", "cd_tev", "cd_sumo_protease")) and "cut" not in low_name:
        return "enz_protease"
    if any(k in low_name for k in ("rna polymerase", "t7rnapol", "reverse transcriptase", "hivrt", "ommlv", " rt", "tth) rt")):
        return "enz_rna_pol_rt"
    if any(k in low_name for k in ("dna polymerase", "klenow", "klentaq", "bst ", "bst-lf", "bsu ", "bsulf", "openvent", "phi29", "kod ", "pwo ", "taq dna pol", "tli dna", "tth dna pol", "dntt", "therminator")):
        return "enz_dna_pol"
    if any(k in low_name for k in ("restriction", "methyltransferase", "m.eco", "m.hind", "m.nco", "m.not", "m.pst", "m.sfi", "m.xba", "m1.sap", "m2.sap", "eco31i", "ecori", "ecorv", "hindiii", "ncoi", "noti", "psti", "sapi", "sfii", "xbai", "dpni")):
        return "enz_restriction_mtase"
    if any(k in low_name for k in ("ligase", "lligase", "topoisomerase", "lambda red", "recombinase", "pbcv-1")) or low_name in ("cre", "flp"):
        return "enz_ligase_recomb"
    if any(k in low_name for k in ("nuclease", "rnase", "kinase", "pnk", "phosphatase", "cip", "glycosylase", "udg", "fpg", "pgd", "t7ei", "etssb", "single-stranded", "gene 32", "g32", "gp32", "uvsx", "uvsy", "dnk", "glucosyltransferase", "t4-bgt", "p45")):
        return "enz_nuclease_mod"
    return "enz_other"


def classify_cloning_role(low_name, low_role, asm_low, is_vec):
    """Sub-classify Category 1 modular cloning parts into vector / linker / adaptor / tag / secretion."""
    if any(k in low_role for k in ("signal peptide", "transit peptide")) or any(k in low_name for k in ("signal", "secretion", "sectag", "sec_tag", "pelb", "ompa", "preost1", "pre_ost1", "amf_", "mf_signal", "chloroplast_transit")):
        return "secretion"
    if any(k in low_role for k in ("spacer", "junction", "homolog", "restriction enzyme region")) or any(k in low_name for k in ("spacer", "linker", "gs flexible", "conl", "conr", "homology", "ggggs", "gs_", "5'-laca", "3'-laca", "5'-saca", "3'-saca", "5'-xynp", "3'-xynp")):
        return "linker"
    if any(k in low_role for k in ("tag", "intein")) or any(k in low_name for k in ("_his", "his6", "flag", "strep", "cbd", "mbp", "gst", "sumo", "ssra", "spytag", "spycatcher", "int_", "yint_", "ymbp", "ygb1", "ycipa", "fugfp")):
        if "cut" not in low_name and "protease" not in low_name:
            return "tag"
    if is_vec or any(k in low_role for k in ("plasmid", "vector", "origin", "selection marker", "antibiotic resistance")) or any(k in low_name for k in ("pjump", "pdest", "podd", "peven", "posip", "poyc", "p-flp", "pe-flp", "l1 tu", "l2 ", "pti", "minimal_vector", "2u", "cen6", "ura3", "leu2", "his3", "kanmx", "natmx", "hygmx", "cassette")):
        return "vector"
    if any(k in low_role for k in ("ribozyme", "protease site", "utr", "polya", "stop codon", "uorf", "orit")) or any(k in low_name for k in ("riboj", "cut", "tev", "utr", "polya", "bgh", "scaffold", "dropout", "adaptor", "adapter", "stop", "bcd", "b003")):
        return "adaptor"
    if any(k in low_name for k in ("n1n2_", "n2n3_", "n1c_", "n2c_", "n3c_", "t1t2_", "t2t3_", "bc_", "bt1_", "dn4_", "dn5_", "dt4_", "df_")):
        return "tag"
    return "adaptor"


def classify_and_enrich(part, reg_cache):
    pid = part["id"]
    name = part["name"]
    col = part["collection"]
    role = part["role"]
    low_id = pid.lower()
    low_name = name.lower()
    low_col = col.lower()
    low_role = role.lower()

    reg = reg_cache.get(pid, {})
    reg_title = (reg.get("title") or "").strip()
    reg_desc = (reg.get("description") or "").strip()
    reg_source = (reg.get("source") or "").strip()
    if reg_desc.lower() in ("replace later", "none", "n/a"):
        reg_desc = ""

    specs_zh = {}
    specs_en = {}
    refs = []
    if reg_source:
        refs.append(reg_source[:180])

    cat = "other"
    sub = "other_misc"
    sum_zh = ""
    sum_en = ""
    use_zh = ""
    use_en = ""
    host_zh = "E. coli"
    host_en = "E. coli"

    if any(k in low_col for k in ("yeast", "oyc")) or low_name.startswith("sc-"):
        host_zh, host_en = "S. cerevisiae / P. pastoris (酵母)", "S. cerevisiae / P. pastoris (Yeast)"
    elif "subtitoolkit" in low_col or pid.startswith("STK"):
        host_zh, host_en = "B. subtilis / E. coli (枯草桿菌)", "B. subtilis / E. coli"
    elif any(k in low_col for k in ("plant", "pti")):
        host_zh, host_en = "Plants / Agrobacterium (植物)", "Plants / Agrobacterium"
    elif "mammalian" in low_col or "asimov" in low_col:
        host_zh, host_en = "Mammalian (哺乳動物細胞)", "Mammalian Cells"
    elif "bnext" in low_col:
        host_zh, host_en = "Cell-Free / E. coli (無細胞系統)", "Cell-Free / E. coli"
    elif "gems-taiwan" in low_col:
        host_zh, host_en = "E. coli (GEMS-Taiwan)", "E. coli (GEMS-Taiwan)"

    # ---------- GEMS-Taiwan Team Unique Parts Custom Classification ----------
    if "gems-taiwan" in low_col:
        gyr = part.get("gemsYear", "")
        gdesc = part.get("gemsDesc", "")
        gsource = part.get("gemsSource", "")
        if gsource:
            refs.append(gsource[:160])
        refs.append(f"GEMS-Taiwan iGEM {gyr} Team Wiki & Registry")
        if gdesc:
            part["registryDesc"] = gdesc[:450]

        # Check if this GEMS-Taiwan part is a pre-assembled Composite Part / Complete TU!
        is_gems_composite = (
            low_role in ("assembly", "device", "measurement", "miscellaneous", "reporter")
            or any(k in low_name for k in ("+rbs", "-b0015", "-l3s2p21", "construct", "device", "pathway", "operon", "expression system", "ccasr-", "cassette-mscarlet", "p20-", "-cyt2ba", "-bmk it1"))
        )
        if is_gems_composite:
            cat, sub = "composite", "comp_gems"
            specs_zh["複合層級"], specs_en["Part Level"] = "完整轉錄單元 / 複合裝置 (Composite TU)", "Complete Transcriptional Unit / Composite"
            if gyr == "2026":
                host_zh, host_en = "B. subtilis (枯草桿菌)", "B. subtilis"
                sum_zh = f"GEMS-Taiwan 2026 (ReLEAF) 已組裝完整轉錄單元 {name}。整合啟動子、RBS/EEBD、分泌訊號與功能蛋白或光遺傳模組，可直接於枯草桿菌表現。"
                sum_en = f"GEMS-Taiwan 2026 (ReLEAF) pre-assembled transcriptional unit {name}, integrating promoter, RBS/EEBD, secretion/effector module, and terminator for B. subtilis."
            elif gyr == "2025":
                sum_zh = f"GEMS-Taiwan 2025 複合生物感測裝置 {name}，整合 TPA 感測調控與報導輸出模組以定量 PET 塑膠降解效率。"
                sum_en = f"GEMS-Taiwan 2025 composite biosensing device {name} coupling TPA detection to reporter output for PET degradation assays."
            elif gyr == "2024":
                sum_zh = f"GEMS-Taiwan 2024（世界冠軍）複合病媒蚊防治毒素裝置 {name}，串聯協同毒素 (Cyt2Ba / Xpp81Aa1 / BmK IT1) 與輔助蛋白 P20。"
                sum_en = f"GEMS-Taiwan 2024 (Grand Prize) composite mosquito biocontrol device {name} combining synergistic toxins and P20 helper."
            elif gyr == "2023":
                sum_zh = f"GEMS-Taiwan 2023 複合生物膜調控裝置 {name}，整合 MetJ / Csg 系統控制細菌生物膜生成。"
                sum_en = f"GEMS-Taiwan 2023 composite biofilm device {name} integrating MetJ/Csg regulation."
            else:
                sum_zh = f"GEMS-Taiwan 2022 複合表現/殺傷開關裝置 {name}，整合啟動子、RBS、CcdA/CcdB 或 Chi18h8-YebF 與終止子。"
                sum_en = f"GEMS-Taiwan 2022 composite kill-switch/secretion construct {name} containing complete promoter–RBS–CDS–terminator."
            use_zh = "此為已組裝完成之複合轉錄單元 (Composite Part)，可直接轉形測試或作為 Level 1/2 多基因迴路之次單元。"
            use_en = "Pre-assembled composite transcriptional unit—ready for direct testing or multi-TU circuit assembly."
        elif "tfcut2" in low_name:
            cat, sub = "enzymes", "enz_plastic"
            specs_zh["催化反應"], specs_en["Reaction"] = "高溫水解 PET 聚酯纖維/塑膠 (TfCut2)", "Thermostable PET / Textile Hydrolysis (TfCut2)"
            sum_zh = f"GEMS-Taiwan 2025 團隊工程化角質酶 {name}（源自嗜熱放線菌 Thermobifida fusca TfCut2），專為快時尚聚酯紡織品與 PET 塑膠高效生物降解設計。"
            sum_en = f"GEMS-Taiwan 2025 engineered cutinase {name} (Thermobifida fusca TfCut2) optimized for fast-fashion polyester textile & PET depolymerization."
            use_zh = "可搭配纖維素降解酵素 (CfCbhA / BsEglS / BhBglA) 同步分解棉聚酯混紡廢棄衣物，並以 TPA 生物感測器 (BBa_25YDEAL1) 偵測降解產物。"
            use_en = "Combine with cellulases (CfCbhA/BsEglS/BhBglA) for poly-cotton textile recycling and monitor TPA output with BBa_25YDEAL1."
        elif gyr == "2026" and any(k in low_name for k in ("sfgfp", "mscarlet")):
            cat, sub = "reporters", "reporter_fp"
            part["swatch"] = "#10b981" if "sfgfp" in low_name else "#f43f5e"
            specs_zh["專案系統"], specs_en["Project"] = "ReLEAF 2026 (枯草桿菌光控/報導)", "ReLEAF 2026 (B. subtilis Optogenetic / Reporter)"
            sum_zh = f"GEMS-Taiwan 2026 (ReLEAF) 枯草桿菌螢光報導裝置 {name}。{gdesc[:180] if gdesc else ''}"
            sum_en = f"GEMS-Taiwan 2026 (ReLEAF) B. subtilis fluorescent reporter construct {name}. {gdesc[:180] if gdesc else ''}"
            use_zh = "用於驗證枯草桿菌綠光誘導 CcaSR 系統 (535 nm 綠光開 / 670 nm 紅光關) 或模組化 CDS 替換效率。"
            use_en = "Characterizes green-light CcaSR induction (535 nm ON / 670 nm OFF) or modular CDS replacement in B. subtilis."
        elif gyr == "2026" and any(k in low_name for k in ("ccas", "ccar", "pcpcg2", "ho1:pcya", "ccasr")):
            cat, sub = "inducible", "ind_bsub_sugar"
            host_zh, host_en = "B. subtilis (枯草桿菌)", "B. subtilis"
            specs_zh["誘導訊號"], specs_en["Inducer"] = "535 nm 綠光開啟 / 670 nm 紅光關閉 (CcaSR 光遺傳)", "535 nm Green Light ON / 670 nm Red OFF (CcaSR)"
            sum_zh = f"GEMS-Taiwan 2026 (ReLEAF) 枯草桿菌綠光光遺傳系統元件 {name}（CcaS 感測激酶、CcaR 調控子、Ho1:PcyA 藻藍膽素發色團合成酶或 PcpcG2-veg 雜合啟動子）。"
            sum_en = f"GEMS-Taiwan 2026 (ReLEAF) B. subtilis green-light optogenetic module {name} (CcaS sensor kinase, CcaR regulator, Ho1:PcyA phycocyanobilin biosynthesis, or PcpcG2-veg promoter)."
            use_zh = "於 B. subtilis 中共同表現 CcaS、CcaR 與 Ho1:PcyA 發色團途徑，即可用 535 nm 綠光精準開啟 PcpcG2-veg 下游植物保護蛋白分泌。"
            use_en = "Co-express CcaS, CcaR, and Ho1:PcyA chromophore pathway in B. subtilis to actuate PcpcG2-veg with 535 nm green light."
        elif gyr == "2026" and any(k in low_name for k in ("acds", "lea14", "bopep4")):
            cat, sub = "enzymes", "enz_other"
            host_zh, host_en = "B. subtilis (枯草桿菌)", "B. subtilis"
            if "acds" in low_name:
                specs_zh["功能機制"], specs_en["Function"] = "ACC 去胺酶 (分解乙烯前驅物緩解植物逆境)", "ACC Deaminase (Relieves Plant Ethylene Stress)"
            elif "lea14" in low_name:
                specs_zh["功能機制"], specs_en["Function"] = "LEA14 植物耐旱/抗滲透逆境保護蛋白", "LEA14 Drought/Osmotic Stress Protection Protein"
            else:
                specs_zh["功能機制"], specs_en["Function"] = "BoPep4 植物免疫誘導胜肽 (抗病防禦)", "BoPep4 Plant Elicitor Peptide (Immunity)"
            sum_zh = f"GEMS-Taiwan 2026 (ReLEAF) 植物逆境保護功能蛋白/分泌裝置 {name}，結合 SubtiToolKit 之 AmyQ/Csn 分泌訊號與 EEBD-RBS0 於枯草桿菌高量分泌。"
            sum_en = f"GEMS-Taiwan 2026 (ReLEAF) plant-protection effector/secretion construct {name}, engineered for B. subtilis secretion via AmyQ/Csn leaders and EEBD-RBS0."
            use_zh = "搭配 SubtiToolKit pSTK 載體與綠光 CcaSR 系統於枯草桿菌進行精準分泌表現。"
            use_en = "Express and secrete in B. subtilis using SubtiToolKit vectors and the ReLEAF green-light CcaSR circuit."
        elif any(k in low_name for k in ("cfcbha", "bsegls", "bhbgla", "chi18h8")):
            cat, sub = "enzymes", "enz_other"
            specs_zh["酵素功能"] = "纖維素 / 幾丁質降解酵素"
            specs_en["Enzyme Function"] = "Cellulose / Chitin Biodegradation Enzyme"
            sum_zh = f"GEMS-Taiwan {gyr} 團隊多醣水解酵素元件 {name}（{'外切/內切纖維素酶或 β-葡萄糖苷酶，用於棉紡織品分解' if gyr == '2025' else '幾丁質酶 Chi18h8 融合 YebF 分泌載體'}）。"
            sum_en = f"GEMS-Taiwan {gyr} polysaccharide hydrolase {name} ({'cellulase / β-glucosidase for cotton textile degradation' if gyr == '2025' else 'chitinase Chi18h8 fused to YebF secretion carrier'})."
            use_zh = "可與 TfCut2 塑膠降解酵素串聯構成混紡紡織品全生物降解系統。" if gyr == "2025" else "利用 YebF 攜帶蛋白分泌至胞外水解幾丁質。"
            use_en = "Combine with TfCut2 variants for poly-cotton biodegradation." if gyr == "2025" else "Exports Chi18h8 extracellularly via YebF carrier."
        elif any(k in low_name for k in ("cyt2ba", "xpp81aa", "bmk it1", "vip3aa", "p20-cyt2ba")):
            cat, sub = "enzymes", "enz_other"
            specs_zh["應用領域"], specs_en["Application"] = "登革熱病媒蚊生物防治毒素 (Bt / 蠍毒)", "Mosquito Biocontrol Toxin (Bt / BmK)"
            sum_zh = f"GEMS-Taiwan 2024（世界冠軍團隊）病媒蚊防治生物毒素元件 {name}。結合蘇力菌毒素 (Cyt2Ba / Xpp81Aa1 / Vip3Aa)、東亞鉗蠍昆蟲毒素 (BmK IT1) 與輔助蛋白 P20 產生協同殺幼蟲效應。"
            sum_en = f"GEMS-Taiwan 2024 (Grand Prize) mosquito biocontrol toxin part {name}, combining Bt toxins (Cyt2Ba/Xpp81Aa1/Vip3Aa), scorpion insect toxin (BmK IT1), and P20 helper."
            use_zh = "搭配輔助蛋白 P20 可大幅提升 Cyt2Ba 表現穩定性，並與 BmK IT1 協同增效防治病媒蚊幼蟲。"
            use_en = "Co-express with P20 helper to stabilize Cyt2Ba and synergize with BmK IT1 against mosquito larvae."
        elif "tph operon" in low_name or "lactamase" in low_name:
            cat, sub = "reporters", "reporter_chromo_enz"
            part["swatch"] = "#dc2626"
            specs_zh["感測與呈色"], specs_en["Readout"] = "TPA 感測 → β-lactamase 呈色 (Nitrocefin)", "TPA-Induced β-lactamase Colorimetric Reporter"
            sum_zh = f"GEMS-Taiwan 2025 對苯二甲酸 (TPA) 感測呈色報導裝置 {name}，偵測 PET 降解產物 TPA 後表現 β-lactamase 以進行快速比色定量。"
            sum_en = f"GEMS-Taiwan 2025 TPA-inducible β-lactamase colorimetric reporter device {name} for rapid quantification of PET hydrolysis."
            use_zh = "搭配 TfCut2 反應上清液與 Nitrocefin 受質進行快速比色篩選。"
            use_en = "Assay TfCut2 reaction supernatants with nitrocefin for rapid colorimetric screening."
        elif any(k in low_name for k in ("tpa-inducible", "mler", "pmles", "malate-binding")):
            cat = "inducible"
            sub = "ind_pca_acu" if "tpa" in low_name else "ind_euk"
            if "tpa" in low_name:
                specs_zh["誘導劑"], specs_en["Inducer"] = "TPA (對苯二甲酸, PET 降解產物)", "TPA (Terephthalic Acid)"
            else:
                specs_zh["誘導劑"], specs_en["Inducer"] = "L-Malate (蘋果酸)", "L-Malate"
            sum_zh = f"GEMS-Taiwan {gyr} 條件式誘導感測元件 {name}。{gdesc[:180] if gdesc else ''}"
            sum_en = f"GEMS-Taiwan {gyr} inducible biosensing part {name}. {gdesc[:180] if gdesc else ''}"
            use_zh = "用於偵測特定代謝物（蘋果酸或 PET 降解產物 TPA）以驅動下游殺傷開關或報導基因。"
            use_en = "Senses target metabolite (L-malate or PET-derived TPA) to actuate downstream kill-switches or reporters."
        elif any(k in low_name for k in ("cini", "cinr", "cins", "prar", "quorum")):
            cat, sub = "qs", "qs_cin_bja"
            specs_zh["訊號系統"], specs_en["Signaling"] = "Cin 群體感應 / PraR–CinS 調控網路", "Cin Quorum Sensing / PraR–CinS Network"
            sum_zh = f"GEMS-Taiwan 2023 群體感應與生物膜調控網路元件 {name}。{gdesc[:180] if gdesc else ''}"
            sum_en = f"GEMS-Taiwan 2023 quorum-sensing & biofilm regulatory network part {name}. {gdesc[:180] if gdesc else ''}"
            use_zh = "與 MetJ 抑制子及 CsgBAC/CsgEFG 生物膜表現模組搭配建構密度感測生物膜調控迴路。"
            use_en = "Pair with MetJ repressor and CsgBAC/CsgEFG curli modules for QS-regulated biofilm production."
        elif "rbs" in low_role or "ribosome" in low_role:
            cat, sub = "regulatory", "rbs"
            sum_zh = f"GEMS-Taiwan {gyr} 核糖體結合位點元件 {name}。"
            sum_en = f"GEMS-Taiwan {gyr} ribosome binding site {name}."
            use_zh = "作為高表現 T7 / pET28a 系統之 5' UTR 與 RBS。"
            use_en = "Use as strong 5' UTR + RBS for pET28a/T7 expression."
        elif "promoter" in low_name or "plac" in low_name:
            cat, sub = "regulatory", "promoter_constitutive"
            sum_zh = f"GEMS-Taiwan {gyr} 啟動子元件 {name}。"
            sum_en = f"GEMS-Taiwan {gyr} promoter part {name}."
            use_zh = "用於微調毒素/抗毒素系統 (CcdA/CcdB) 之基礎表現強度。"
            use_en = "Tuned promoter for balancing toxin-antitoxin (CcdA/CcdB) expression."
        else:
            cat, sub = "other", "other_misc"
            sum_zh = f"GEMS-Taiwan {gyr} 團隊特色元件 {name}（{'CcdA/CcdB 毒素-抗毒素殺傷開關' if gyr=='2022' else 'CsgBAC/EFG Curli 生物膜 / MetJ 調控系統' if gyr=='2023' else '團隊專用複合裝置'}）。"
            sum_en = f"GEMS-Taiwan {gyr} team-engineered part {name} ({'CcdA/CcdB toxin-antitoxin kill-switch' if gyr=='2022' else 'CsgBAC/EFG curli biofilm / MetJ module' if gyr=='2023' else 'composite functional device'})."
            use_zh = "請參考 iGEM Registry 頁面與 GEMS-Taiwan 歷年 Wiki 設計圖使用。"
            use_en = "Refer to the linked iGEM Registry entry and GEMS-Taiwan team wiki for circuit context."

        part["category"], part["subcategory"] = cat, sub
        part["hostZh"], part["hostEn"] = host_zh, host_en
        part["summaryZh"], part["summaryEn"] = sum_zh, sum_en
        part["usageZh"], part["usageEn"] = use_zh, use_en
        part["specsZh"], part["specsEn"] = specs_zh, specs_en
        part["refs"] = list(dict.fromkeys(refs))[:4]
        part["usageCount"] = reg.get("usageCount", 0)
        part["oh5"], part["oh3"] = "", ""
        if gyr == "2026":
            part["assembly"] = "Type IIS Golden Gate (SubtiToolKit EcoFlex)"
            part["cutEnzyme"] = "BsaI / BsmBI (Golden Gate)"
        elif gyr == "2025" and pid in ("BBa_25YDEAL1", "BBa_25R563SV"):
            part["assembly"] = "Golden Gate Assembly (Type IIS)"
            part["cutEnzyme"] = "BsaI (Golden Gate)"
        elif gyr == "2025":
            part["assembly"] = "EcoRI / XhoI 限制酶選殖 → pET-28a(+)"
            part["cutEnzyme"] = "EcoRI / XhoI"
            part["oh5"], part["oh3"] = "EcoRI", "XhoI"
            if not part.get("backbone"):
                part["backbone"] = "pET-28a(+)"
            if not part.get("resistance"):
                part["resistance"] = "Kanamycin"
        elif gyr == "2024":
            part["assembly"] = "Gibson Assembly → pET-28a(+)"
            part["cutEnzyme"] = "Gibson Assembly (無切位限制)"
            if not part.get("backbone"):
                part["backbone"] = "pET-28a(+)"
            if not part.get("resistance"):
                part["resistance"] = "Kanamycin"
        elif gyr == "2022":
            part["assembly"] = "GEMS-Taiwan 2022 構築 (含 pET-28a(+) 元件)"
            part["cutEnzyme"] = "Gibson / BioBrick (歷史構築)"
        else:
            part["assembly"] = f"GEMS-Taiwan {gyr} 團隊構築"
            part["cutEnzyme"] = "團隊構築 (組裝法待補)"
        part["isVector"], part["dropout"] = False, ""
        part["specialBadgeZh"] = f"🏆 GEMS-Taiwan {gyr}"
        part["specialBadgeEn"] = f"🏆 GEMS-Taiwan {gyr}"
        comp_info = COMPOSITE_DB.get(pid)
        if comp_info:
            if comp_info.get("forceCategory", True):
                part["category"] = "composite"
                if not str(part.get("subcategory", "")).startswith("comp_"):
                    part["subcategory"] = "comp_gems"
            part["summaryZh"] = comp_info["summaryZh"]
            part["summaryEn"] = comp_info["summaryEn"]
            part["usageZh"] = comp_info["usageZh"]
            part["usageEn"] = comp_info["usageEn"]
            part["composition"] = {
                "components": comp_info["components"],
                "mechanismZh": comp_info["mechanismZh"],
                "mechanismEn": comp_info["mechanismEn"],
                "overhangs": comp_info.get("overhangs", []),
            }
            part["specsZh"]["組成結構"] = f"{len(comp_info['components'])} 個次單元 (5' → 3')"
            part["specsEn"]["Architecture"] = f"{len(comp_info['components'])} subparts (5' → 3')"
        elif part.get("category") == "enzymes":
            apply_enzyme_enrichment(part)
        else:
            apply_catalog_enrichment(part)
        return part

    # ---------- 8. Composite Parts / Complete Transcriptional Units (Non-GEMS) ----------
    if (
        "interlab" in low_col
        or "interlab" in low_name
        or pid in ("BBa_I20270", "BBa_J364000", "BBa_J364001", "BBa_J364002", "BBa_J364007", "BBa_J364008", "BBa_J364009", "BBa_J428100", "BBa_J04450")
        or ("bnext" in low_col and low_name.startswith("pt7-"))
        or ("asimov" in low_col and "positive control" in low_name)
        or (col.startswith("2022 BioBrick") and low_role in ("composite", "measurement"))
    ):
        cat = "composite"
        specs_zh["複合層級"], specs_en["Part Level"] = "完整轉錄單元 / 複合裝置 (Composite TU)", "Complete Transcriptional Unit / Composite"
        if "interlab" in low_col or "interlab" in low_name or pid in ("BBa_I20270", "BBa_J364000", "BBa_J364001", "BBa_J364002", "BBa_J364007", "BBa_J364008", "BBa_J364009", "BBa_J428100"):
            sub = "comp_interlab"
            specs_zh["標準用途"], specs_en["Purpose"] = "MEFL / RPU 跨實驗室螢光校正", "MEFL / RPU Fluorescence Calibration"
            sum_zh = f"iGEM InterLab 完整校正轉錄單元 ({name})，含啟動子、RBS、GFP/三色報導基因與終止子，用於將螢光讀值換算為國際標準 MEFL 與 RPU。"
            sum_en = f"iGEM InterLab complete calibration TU ({name}) containing promoter, RBS, reporter, and terminator for MEFL/RPU standardization."
            refs.append("Beal et al. (2020) Communications Biology 3:512")
            use_zh = "將陽性對照 (I20270)、陰性對照 (J428100) 與 6 組梯度測試裝置同步培養量測。"
            use_en = "Measure positive (I20270), negative (J428100), and all 6 test devices alongside fluorescein/bead calibrants."
        elif "bnext" in low_col or "asimov" in low_col:
            sub = "comp_cellfree_mam"
            if "bnext" in low_col:
                part["specialBadgeZh"] = "⚡ Nucleus bNext (無細胞 TU)"
                part["specialBadgeEn"] = "⚡ Nucleus bNext (Cell-Free TU)"
                sum_zh = f"Nucleus bNext 無細胞完整轉錄單元 ({name})，已組裝 T7 啟動子、LacO/TetO 操作子與 plamGFP/TetR 基因，可直接投入無細胞反應 (TX-TL) 測試。"
                sum_en = f"Nucleus bNext complete cell-free TU ({name}) combining T7 promoter, lacO/tetO operators, and plamGFP/TetR for direct TX-TL assays."
                use_zh = "直接加入無細胞萃取液 (TX-TL) 搭配 IPTG / aTc 測試雙重邏輯表現。"
                use_en = "Add directly to TX-TL cell-free extract with IPTG/aTc to assay dual-operator logic."
            else:
                sum_zh = f"Asimov 哺乳動物細胞 Level 1 完整陽性對照轉錄單元 ({name})，已組裝 hEF1a/PGK 啟動子與 YFP/BFP/RFP 報導基因。"
                sum_en = f"Asimov mammalian Level 1 complete positive-control TU ({name}) with hEF1a/PGK promoter driving YFP/BFP/RFP."
                use_zh = "作為哺乳類轉染效率與流式細胞儀通道補償之標準陽性對照。"
                use_en = "Use as mammalian transfection efficiency and flow-cytometry compensation control."
        else:
            sub = "comp_biobrick"
            sum_zh = f"已完成組裝之 BioBrick 複合轉錄單元 ({name})，包含完整啟動子、RBS、編碼序列與終止子，可直接轉形表現。"
            sum_en = f"Pre-assembled BioBrick composite transcriptional unit ({name}) ready for direct transformation and expression."
            use_zh = "可直接於大腸桿菌表現測試，或以 BioBrick RFC 10 標準進行進一步串聯。"
            use_en = "Ready for direct E. coli expression or further BioBrick RFC 10 assembly."

    # ---------- 5. CRISPR ----------
    elif "crispr" in low_col or any(k in low_name for k in ("cas9", "cas13", "abe8e", "acriia")):
        cat = "crispr"
        sub = "cas_nuclease"
        matched = None
        for k, info in sorted(CRISPR_DB.items(), key=lambda x: -len(x[0])):
            if k in low_name or k in low_id:
                matched = info
                break
        if matched:
            sub = matched["sub"]
            specs_zh["PAM / 辨識"] = matched["pam"]
            specs_en["PAM / Target"] = matched["pam"]
            sum_zh, sum_en = matched["zh"], matched["en"]
            refs.append(matched["ref"])
        else:
            if "acr" in low_name:
                sub = "anti_crispr"
            elif ("d" in low_name and "cas" in low_name) or "abe" in low_name:
                sub = "cas_dead_be"
            sum_zh = f"CRISPR-Cas 系統元件 ({name})，適用於基因編輯、轉錄調控或核酸偵測。"
            sum_en = f"CRISPR-Cas component ({name}) for genome editing, transcriptional control, or nucleic acid detection."
        if any(k in low_name for k in ("mammalian", "hspcas9", "hlwcas13a", "abe8e")):
            host_zh, host_en = "Mammalian / E. coli", "Mammalian / E. coli"
        use_zh = "需搭配對應之 sgRNA / crRNA 表現卡匣使用；若為 SpCas9 可選配 AcrIIA2 作為活性關閉開關。"
        use_en = "Co-express with a cognate sgRNA/crRNA cassette; SpCas9 variants can be paired with AcrIIA2 as an off-switch."

    # ---------- 6. Quorum Sensing ----------
    elif (
        "cell-cell" in low_col
        or any(k in low_id for k in ("c0062", "c0070", "c0179", "k649000", "j428031", "c0061", "r0062", "k1529300", "j434002", "j428024", "26l3k8zs", "261n2vnw"))
        or any(k in low_name for k in ("luxr", "luxi", "plux", "lasr", "lasi", "plas", "rhli", "rhlr", "prhl", "cinr", "bjai", "bjar"))
    ):
        cat = "qs"
        sub = "qs_lux"
        matched = None
        for k, info in QS_DB.items():
            if k in low_id or k in low_name:
                matched = info
                break
        if matched:
            sub = matched["sub"]
            specs_zh["訊號分子"] = matched["sig"]
            specs_en["Signal Molecule"] = matched["sig"]
            sum_zh, sum_en = matched["zh"], matched["en"]
            refs.append(matched["ref"])
        else:
            if any(k in low_name for k in ("las", "rhl")):
                sub = "qs_las_rhl"
            elif any(k in low_name for k in ("cin", "bja")):
                sub = "qs_cin_bja"
            sum_zh = f"群體感應 (Quorum Sensing) 細胞間通訊元件 ({name})。"
            sum_en = f"Quorum sensing cell-cell communication part ({name})."
        use_zh = "將發送端（AHL 合成酶如 LuxI/RhlI/BjaI）與接收端（受體 LuxR/LasR/CinR/BjaR + 對應啟動子 + 報導基因）配對即可建構細胞通訊迴路。"
        use_en = "Pair Sender (AHL synthase: LuxI/RhlI/BjaI) with Receiver (regulator LuxR/LasR/CinR/BjaR + cognate promoter + reporter)."

    # ---------- 7. Inducible & Orthogonal Systems (Split by Inducer!) ----------
    elif (
        "tetr ortholog" in low_col
        or "small molecule inducer" in low_col
        or any(k in low_name for k in ("pcup1", "pgal1", "uas-gal4", "gal4-vp16", "scgal4-dna", "pt7-laco", "t7_laco", "pt7-teto", "pbad", "ptac", "plac", "ptet", "laci", "tetr", "arac", "arae", "phyperspank", "pxyl", "pmtl", "pgly", "pman"))
        or any(k in low_id for k in ("r0010", "r0011", "r0040", "i0500", "c0012", "c0040", "c0080"))
    ):
        cat = "inducible"
        if any(k in low_name for k in ("pxyl", "pmtl", "pgly", "pman")):
            sub = "ind_bsub_sugar"
            if "pxyl" in low_name:
                specs_zh["誘導劑"], specs_en["Inducer"] = "Xylose (1% 木糖)", "Xylose (1%)"
            elif "pmtl" in low_name:
                specs_zh["誘導劑"], specs_en["Inducer"] = "Mannitol (甘露醇)", "Mannitol"
            elif "pgly" in low_name:
                specs_zh["誘導劑"], specs_en["Inducer"] = "Glycerol (甘油)", "Glycerol"
            else:
                specs_zh["誘導劑"], specs_en["Inducer"] = "Mannose (甘露糖)", "Mannose"
            sum_zh = f"SubtiToolKit 枯草桿菌糖類誘導啟動子 ({name})。{part.get('stkDesc','')}"
            sum_en = f"SubtiToolKit B. subtilis sugar-inducible promoter ({name}). {part.get('stkDesc','')}"
            refs.append("SubtiToolKit (STK) / BioBrick Box 2.0")
            use_zh = "於枯草桿菌培養基中加入對應糖類誘導（建議使用果糖作為碳源避免葡萄糖分解代謝抑制）。"
            use_en = "Induce with cognate sugar in B. subtilis (use fructose as carbon source to avoid glucose catabolite repression)."
        elif "phyperspank" in low_name:
            sub = "ind_iptg"
            specs_zh["誘導劑"], specs_en["Inducer"] = "IPTG (需搭配 LacI)", "IPTG (requires LacI)"
            sum_zh = f"SubtiToolKit 枯草桿菌經典 IPTG 誘導強啟動子 Phyperspank ({name})，缺乏 LacI 時呈中等組成型表現。"
            sum_en = f"Classic B. subtilis IPTG-inducible promoter Phyperspank ({name}); constitutive without LacI."
            refs.append("SubtiToolKit (STK)")
            use_zh = "與 LacI 共同表現並加入 0.1–1 mM IPTG 誘導。"
            use_en = "Co-express with LacI and induce with 0.1–1 mM IPTG."
        elif "tetr ortholog" in low_col:
            sub = "ind_tetr_ortho"
            matched_tet = None
            for k, (rep, prom, dzh, den) in TETR_ORTHOLOGS.items():
                if k in low_name.replace("_", "").replace("-", ""):
                    matched_tet = (rep, prom, dzh, den)
                    break
            is_prom = "promoter" in low_role or low_name.startswith("p")
            if matched_tet:
                rep, prom, dzh, den = matched_tet
                specs_zh["配對系統"] = f"{rep} ⊣ {prom}"
                specs_en["Cognate Pair"] = f"{rep} ⊣ {prom}"
                specs_zh["類型"] = "正交抑制啟動子" if is_prom else "正交抑制子 CDS"
                specs_en["Type"] = "Orthogonal Promoter" if is_prom else "Orthogonal Repressor CDS"
                sum_zh = f"{dzh} {'此元件為受 ' + rep + ' 專一抑制之啟動子。' if is_prom else '此元件為抑制子編碼序列，可關閉 ' + prom + '。'}"
                sum_en = f"{den} {'Cognate promoter repressed by ' + rep + '.' if is_prom else 'Repressor CDS that specifically represses ' + prom + '.'}"
                refs.append("Stanton et al. (2014) Nat Chem Biol 10:99–105")
            else:
                sum_zh = f"TetR 家族正交轉錄調控元件 ({name})，用於建構低串擾 NOR 基因邏輯閘。"
                sum_en = f"TetR-family orthogonal regulator/promoter ({name}) for low-crosstalk NOR genetic logic gates."
                refs.append("Stanton et al. (2014) Nat Chem Biol 10:99–105")
            use_zh = "將抑制子 CDS 與對應名稱之啟動子 (pX) 配對使用，並以絕緣 BCD/終止子組成多層級邏輯閘。"
            use_en = "Pair each repressor CDS with its cognate promoter (pX) and insulated RBS/terminators to build layered logic gates."
        elif "pcup1" in low_name:
            sub = "ind_euk"
            specs_zh["誘導劑"], specs_en["Inducer"] = "Cu²⁺ (CuSO₄ 50–500 μM)", "Cu²⁺ (CuSO₄ 50–500 μM)"
            sum_zh = "釀酒酵母銅離子誘導啟動子 pCUP1，對 CuSO₄ 具高度劑量依賴性。"
            sum_en = "S. cerevisiae copper-inducible promoter pCUP1 with graded dose response to CuSO₄."
            refs.append("Macreadie et al. (1989) Plasmid")
            use_zh = "於酵母培養基加入 50–500 μM CuSO₄ 即可啟動表現。"
            use_en = "Add 50–500 μM CuSO₄ to yeast media to induce expression."
        elif "pgal1" in low_name:
            sub = "ind_euk"
            specs_zh["誘導劑"], specs_en["Inducer"] = "Galactose (2% 半乳糖)", "Galactose (2%)"
            sum_zh = "釀酒酵母極強半乳糖誘導啟動子 pGAL1（葡萄糖存在時完全關閉）。"
            sum_en = "Very strong S. cerevisiae galactose-inducible promoter (tightly repressed by glucose)."
            refs.append("Johnston & Davis (1984) MCB")
            use_zh = "以 Raffinose 預培養後切換至 2% Galactose 誘導表現。"
            use_en = "Pre-grow in raffinose and shift to 2% galactose for strong induction."
        elif "uas-gal4" in low_name or "gal4-vp16" in low_name or "scgal4-dna" in low_name:
            sub = "ind_euk"
            specs_zh["誘導劑"], specs_en["Inducer"] = "Gal4 轉錄活化融合蛋白", "Gal4 Transactivator"
            sum_zh = f"真核 Gal4-UAS 誘導調控元件 ({name})，用於酵母或哺乳動物細胞條件式基因活化。"
            sum_en = f"Eukaryotic Gal4-UAS inducible regulatory component ({name}) for yeast or mammalian transactivation."
            use_zh = "與對應之 UAS-minCMV / pGAL 啟動子及 Gal4-AD/BD/VP16 活化蛋白搭配使用。"
            use_en = "Pair Gal4 DNA-BD/AD/VP16 transactivators with cognate UAS-minCMV or pGAL promoters."
        elif "pt7-laco" in low_name or "t7_laco" in low_name or "pt7-teto" in low_name:
            sub = "ind_iptg" if "laco" in low_name else "ind_atc"
            specs_zh["誘導劑"] = "IPTG / aTc + T7 RNAP"
            specs_en["Inducer"] = "IPTG / aTc + T7 RNAP"
            sum_zh = f"Nucleus bNext 無細胞/細菌雙重控制 T7 啟動子裝置 ({name})，結合 T7 強轉錄與化學操作子開關。"
            sum_en = f"Nucleus bNext dual-gated T7 promoter device ({name}) combining T7 transcription with lacO/tetO operator control."
            use_zh = "於無細胞反應或 T7 RNAP 菌株中加入 IPTG / aTc 解除抑制。"
            use_en = "Add IPTG/aTc in cell-free extract or T7-expressing E. coli to derepress."
        else:
            matched_ind = None
            for k, info in INDUCER_SYSTEMS.items():
                if k in low_name or k in low_id:
                    matched_ind = info
                    break
            if matched_ind:
                sub = matched_ind["sub"]
                specs_zh["誘導系統"], specs_en["System"] = matched_ind["sys"], matched_ind["sys"]
                specs_zh["誘導劑"], specs_en["Inducer"] = matched_ind["ind_zh"], matched_ind["ind_en"]
                specs_zh["建議濃度"], specs_en["Working Conc."] = matched_ind["conc"], matched_ind["conc"]
                sum_zh, sum_en = matched_ind["zh"], matched_ind["en"]
                refs.append(matched_ind["ref"])
            else:
                if "r0040" in low_id or "c0040" in low_id or "ptet" in low_name:
                    sub = "ind_atc"
                    specs_zh["誘導劑"], specs_en["Inducer"] = "aTc (10–100 ng/mL)", "aTc (10–100 ng/mL)"
                elif "i0500" in low_id or "pbad" in low_name:
                    sub = "ind_ara"
                    specs_zh["誘導劑"], specs_en["Inducer"] = "L-Arabinose", "L-Arabinose"
                elif "r0011" in low_id or "c0012" in low_id or "plac" in low_name:
                    sub = "ind_iptg"
                    specs_zh["誘導劑"], specs_en["Inducer"] = "IPTG (0.1–1 mM)", "IPTG (0.1–1 mM)"
                elif "k3317004" in low_id or "k3317007" in low_id or "k2680520" in low_id:
                    sub = "ind_vanillic" if "3317" in low_id else "ind_cumate"
                else:
                    sub = "ind_pca_acu"
                sum_zh = f"條件式誘導調控元件 ({name})，屬於 {col} 套件。"
                sum_en = f"Conditional inducible regulatory part ({name}) from the {col} collection."
                if "small molecule" in low_col:
                    refs.append("Meyer et al. (2019) Nat Chem Biol 15:196–204")
            use_zh = "請將轉錄調控因子 (Repressor/Activator) 與對應誘導啟動子共同組裝，並於培養基加入指定濃度誘導小分子。"
            use_en = "Assemble the transcriptional regulator together with its cognate inducible promoter and add the specified inducer."

    # ---------- 2. Basic Regulatory: Promoters, RBS, Terminators ----------
    elif (
        "anderson" in low_col
        or pid in ANDERSON_PROMOTERS
        or "rbs" in low_col
        or "ribosome" in low_role
        or low_role == "rbs"
        or "terminator" in low_col
        or "terminator" in low_role
        or (low_role == "promoter" and col in ("Open Yeast", "Plants", "Asimov Mammalian Parts", "2022 BioBrick (Regulatory)", "SubtiToolKit (B. subtilis)"))
    ):
        cat = "regulatory"
        if "rbs" in low_col or "ribosome" in low_role or low_role == "rbs":
            sub = "rbs"
            matched_rbs = None
            for k, info in RBS_DATA.items():
                if k.lower() in low_name or k.lower() in low_id:
                    matched_rbs = (k, info)
                    break
            if matched_rbs:
                k, info = matched_rbs
                specs_zh["相對強度"], specs_en["Rel. Strength"] = f"{info['strength']:.2f}", f"{info['strength']:.2f}"
                specs_zh["比較群組"] = "雙順反子 (BCD)" if info["group"] == "bcd" else "單順反子 (BioBrick)"
                specs_en["Group"] = "Bicistronic (BCD)" if info["group"] == "bcd" else "Monocistronic (BioBrick)"
                part["strength"] = info["strength"]
                sum_zh, sum_en = info["zh"], info["en"]
                refs.append(info["ref"])
            else:
                sum_zh = f"核糖體結合位點 ({name})，負責招募核糖體起始轉譯。"
                sum_en = f"Ribosome binding site ({name}) recruiting ribosomes to initiate translation."
            use_zh = "位於 Type IIS 語法 Promoter (GGAG–TACT) 與 CDS (AATG–GCTT) 之間，具 TACT–AATG 黏性末端。"
            use_en = "Positioned between Promoter (GGAG–TACT) and CDS (AATG–GCTT) with TACT–AATG overhangs."
        elif "terminator" in low_col or "terminator" in low_role:
            sub = "terminator"
            matched_term = None
            for k, info in TERMINATOR_DATA.items():
                if k.lower() in low_name or k.lower() in low_id:
                    matched_term = (k, info)
                    break
            if matched_term:
                k, info = matched_term
                specs_zh["終止效率/相對強度"] = f"{info['eff']:.1f}%"
                specs_en["Efficiency / Rel."] = f"{info['eff']:.1f}%"
                part["efficiency"] = info["eff"]
                sum_zh, sum_en = info["zh"], info["en"]
                refs.append(info["ref"])
            else:
                sum_zh = f"轉錄終止子 ({name})，防止 RNA 聚合酶通讀干擾下游基因。"
                sum_en = f"Transcriptional terminator ({name}) preventing RNAP read-through into downstream genes."
            use_zh = "位於 Type IIS 語法 CDS (AATG–GCTT) 下游，具 GCTT–CGCT 黏性末端。"
            use_en = "Positioned downstream of CDS (AATG–GCTT) with GCTT–CGCT overhangs."
        else:
            sub = "promoter_constitutive"
            if pid in ANDERSON_PROMOTERS:
                info = ANDERSON_PROMOTERS[pid]
                specs_zh["相對強度 (E. coli)"] = info["rpu"]
                specs_en["Rel. Strength (E. coli)"] = info["rpu"]
                specs_zh["強度分級"], specs_en["Strength Tier"] = info["tier_zh"], info["tier_en"]
                specs_zh["核心序列"], specs_en["Core Sequence"] = info["seq"], info["seq"]
                part["strength"] = info["strength"]
                sum_zh = f"Anderson σ70 組成型啟動子，於 E. coli 中相對於 BBa_J23100 的強度為 {info['rpu']}，適合精準微調基因表現量。"
                sum_en = f"Anderson σ70 constitutive promoter with relative strength {info['rpu']} (vs BBa_J23100) in E. coli."
                refs.append("Kelly et al. (2009) J Biol Eng 3:4; Anderson Promoter Library")
            else:
                matched_yp = None
                for k, info in YEAST_PROMOTERS.items():
                    if k.lower() in low_name:
                        matched_yp = (k, info)
                        break
                if matched_yp:
                    k, info = matched_yp
                    specs_zh["相對強度 (酵母)"], specs_en["Rel. Strength (Yeast)"] = f"{info['strength']:.2f}", f"{info['strength']:.2f}"
                    part["strength"] = info["strength"]
                    sum_zh, sum_en = f"酵母啟動子 {k}：{info['zh']}。", f"Yeast promoter {k}: {info['en']}"
                    refs.append(info["ref"])
                elif "camv35s" in low_name:
                    specs_zh["相對強度 (植物)"], specs_en["Rel. Strength (Plant)"] = "1.00 (參考強啟動子)", "1.00 (Strong Reference)"
                    sum_zh = "植物基因工程最經典的強組成型啟動子 CaMV 35S，於雙子葉植物全組織高表現。"
                    sum_en = "Classic strong constitutive plant promoter CaMV 35S driving high ubiquitous expression in dicots."
                    refs.append("Odell et al. (1985) Nature; Patron et al. (2015)")
                elif "cmv" in low_name:
                    specs_zh["相對強度 (哺乳類)"], specs_en["Rel. Strength (Mammalian)"] = "1.00 (參考強啟動子)", "1.00 (Strong Reference)"
                    sum_zh = "哺乳類瞬時轉染最常用的極強組成型啟動子 CMV（長期穩定株可能發生靜默）。"
                    sum_en = "Ultra-strong CMV promoter for mammalian transient expression (may silence over prolonged culture)."
                    refs.append("Qin et al. (2010) PLoS ONE")
                elif "hef1a" in low_name or "efs" in low_name:
                    specs_zh["相對強度 (哺乳類)"], specs_en["Rel. Strength (Mammalian)"] = "0.85 / 0.45 (穩定不靜默)", "0.85 / 0.45 (Silencing-resistant)"
                    sum_zh = "源自人類延伸因子 EF-1α 之穩定組成型啟動子，抗甲基化靜默能力優於 CMV。"
                    sum_en = "Human EF-1α constitutive promoter highly resistant to epigenetic silencing in stable cell lines."
                    refs.append("Qin et al. (2010) PLoS ONE")
                else:
                    sum_zh = f"組成型/組織特異性啟動子 ({name})，適用於 {host_zh}。"
                    sum_en = f"Constitutive or tissue-specific promoter ({name}) for {host_en}."
            use_zh = "位於轉錄單元最前端（原核 GGAG–TACT；酵母 GGAG–AATG），下游連接 RBS/CDS 與終止子。"
            use_en = "Placed at the 5' start of a transcriptional unit (GGAG–TACT in bacteria; GGAG–AATG in yeast)."

    # ---------- 1. Modular Cloning Systems & Vectors (Exclude hidden Enzymes & Reporters!) ----------
    elif (
        (
            col in ("JUMP", "Loop Vectors", "pTi Vectors", "Plants Expansion II", "One-Step Integration", "One-Step Cloning and Chromosomal Integration")
            or ("subtitoolkit" in low_col and low_role not in ("cds", "promoter", "ribosome entry site", "terminator"))
            or "plasmid vector" in low_role
            or "plasmid_backbone" in low_role
            or ("cloning plasmid" in part["assembly"].lower())
            or col in ("Open Yeast", "Yeast Protein Expression Toolkit", "E. coli Protein Expression Tookit", "Ecoli Protein Expression Toolkit", "Asimov Mammalian Parts", "Asimov")
        )
        and not any(k in low_name for k in (
            "luciferase", "gfp", "rfp", "mcherry", "yfp", "bfp", "scarlet", "amilcp", "spispink", "beta-galactosidase", "cd_hrp",
            "pdi1", "kar2p", "ero1", "hac1p", "rpp0", "protease",
            "synthase", "dehydrogenase", "hydroxylase", "bst-lf", "bsulf", "openvent",
            "hivrt", "ommlv", "t7rnapol", "pbcv-1", "rnaseh", "rnaseinhibitor", "cd_gp32", "uvsx", "uvsy"
        ))
        and low_name not in ("cre", "flp")
        or any(v in low_name for v in ("pjump", "poyc", "pdest", "podd", "peven", "posip", "pstk-0-", "pstk-1a-sf", "pstk-1b-sf", "pstk-1c-sf", "pstk-1d-sf", "pstk-1a-la", "pstk-1b-la", "pstk-1c-la", "pstk-1d-la", "pstk-2a-sf", "pstk-2b-sf", "pstk-2c-sf", "pstk-2d-sf", "pstk-2a-la", "pstk-2b-la", "pstk-2c-la", "pstk-2d-la", "pstk-exp", "l1 tu", "l2 ", "pti", "oyc-dropout"))
    ):
        cat = "cloning"
        if "subtitoolkit" in low_col or pid.startswith("STK"):
            sub = "stk"
            lvl = part.get("stkLevel", "")
            if lvl:
                specs_zh["STK 層級"], specs_en["STK Level"] = f"Level {lvl}", f"Level {lvl}"
            sum_zh = f"SubtiToolKit 枯草桿菌模組化元件 ({name})。{part.get('stkDesc','')}（基於 EcoFlex Type IIS 語法，支援 BsaI L0→L1 與 BsmBI L1→L2 組裝及染色體同源整合）。"
            sum_en = f"SubtiToolKit B. subtilis modular part ({name}). {part.get('stkDesc','')} (EcoFlex Type IIS syntax supporting BsaI L0→L1, BsmBI L1→L2, and chromosomal integration)."
            refs.append("SubtiToolKit (STK) / EcoFlex (Moore et al., 2016 ACS Synth Biol)")
            use_zh = "使用 BsaI 將 0A(Prom)–0B(RBS)–0C(CDS)–0D(Term) 組裝入 pSTK-1A–1D，再以 BsmBI 串聯進 pSTK-2 或 pSTK-EXP 穿梭載體。"
            use_en = "Assemble 0A–0B–0C–0D into pSTK-1A–1D with BsaI, then combine into pSTK-2 or pSTK-EXP shuttle vectors with BsmBI."
        elif col == "JUMP" or "pjump" in low_name:
            sub = "jump"
            m_pos = re.search(r"-(\d[A-E]'?)", name)
            if m_pos:
                pos = m_pos.group(1)
                specs_zh["組裝位置"], specs_en["Assembly Position"] = f"Level {pos[0]} Position {pos[1:]}", f"Level {pos[0]} Position {pos[1:]}"
            if "sfgfp" in low_name:
                specs_zh["篩選 Dropout"], specs_en["Dropout Marker"] = "sfGFP 綠色螢光陰性篩選", "sfGFP green fluorescence dropout"
            elif "lacz" in low_name:
                specs_zh["篩選 Dropout"], specs_en["Dropout Marker"] = "LacZα 藍白篩選", "LacZα blue/white dropout"
            sum_zh = f"JUMP 模組化載體 {name}，採 SEVA 架構並相容 Type IIS Phytobrick/MoClo 語法，支援 L0→L1 (BsaI) 與 L1→L2 (BsmBI) 多基因組裝。"
            sum_en = f"JUMP modular vector {name} built on SEVA architecture, supporting Type IIS L0→L1 (BsaI) and multi-TU L1→L2 (BsmBI) assembly."
            refs.append("Valenzuela-Ortega & French (2021) Synthetic Biology 6(1):ysab003")
            use_zh = "Level 1 使用 BsaI 組裝 L0 元件 (GGAG–CGCT)；Level 2 使用 BsmBI 串聯 1A–1E。"
            use_en = "Use BsaI for L0→L1 assembly (GGAG–CGCT) and BsmBI to combine L1 positions 1A–1E into L2."
        elif col in ("Open Yeast", "Yeast Protein Expression Toolkit"):
            sub = "oyc"
            sum_zh = f"酵母模組化工具組元件 ({name}，{role or 'Part'})，採用開放授權 Golden Gate 語法，支援酵母表現、分泌導引與染色體整合。"
            sum_en = f"Yeast modular cloning part ({name}, {role or 'Part'}) from {col} for Golden Gate expression, secretion, or integration."
            refs.append("Open Yeast Collection; Lee et al. (2015) ACS Synth Biol")
            use_zh = "與酵母啟動子、CDS、終止子、酵母 Ori 與篩選標記依黏性末端以 BsaI 一步組裝。"
            use_en = "Assemble with yeast promoter, CDS, terminator, origin, and selection marker via BsaI Golden Gate."
        elif "e. coli protein expression" in low_col or "ecoli protein expression" in low_col:
            sub = "ecoli_toolkit"
            sum_zh = f"E. coli 蛋白表現工具組模組 ({name}，{role or 'Part'})，提供 N/C 端純化助溶標籤、蛋白酶切位、RiboJ 絕緣子或 pDest 表現載體。"
            sum_en = f"E. coli Protein Expression Toolkit module ({name}, {role or 'Part'}) providing affinity/solubility tags, protease sites, RiboJ, or pDest."
            refs.append("Open Bioeconomy Lab / FreeGenes E. coli Toolkit")
            use_zh = "依細分 4-bp Overhang (A–B–N1–N2–N3–C–D–E–F) 組裝至 AF_lacZ pDest。"
            use_en = "Assemble in modular order (A–B–N1–N2–N3–C–D–E–F) into AF_lacZ pDest."
        elif col in ("Loop Vectors", "pTi Vectors", "Plants Expansion II") or "podd" in low_name or "peven" in low_name:
            sub = "loop_plant"
            sum_zh = f"Loop Assembly / 植物轉殖模組化載體 ({name})。uLoop 交替使用 BsaI (Odd) 與 SapI (Even) 實現遞迴無限層級組裝。"
            sum_en = f"Loop Assembly / Plant transformation vector ({name}). uLoop alternates BsaI (Odd) and SapI (Even) for recursive multi-level assembly."
            refs.append("Pollak et al. (2019) New Phytologist 222:628–641")
            use_zh = "以 BsaI 組裝 L0 進入 pOdd1–4，再以 SapI 串聯四個 pOdd 進入 pEven 載體。"
            use_en = "Assemble L0 parts into pOdd1–4 with BsaI, then combine 4 pOdd TUs into pEven with SapI."
        elif "asimov" in low_col or "mammalian" in low_col:
            sub = "mammalian_asimov"
            sum_zh = f"Asimov 哺乳類模組化選殖系統元件 ({name}，{role or 'Part'})，用於組裝哺乳動物細胞多轉錄單元 (TU1–TU4) 迴路。"
            sum_en = f"Asimov mammalian modular cloning part ({name}, {role or 'Part'}) for multi-TU mammalian genetic circuits."
            refs.append("Asimov Mammalian Synthetic Biology Toolkit")
            use_zh = "依 L0 Promoter → 5'UTR → Kozak-CDS → 3'UTR → polyA 組裝入 L1 TU1–TU4。"
            use_en = "Assemble L0 Promoter → 5'UTR → Kozak-CDS → 3'UTR → polyA into L1 TU1–TU4."
        else:
            sub = "integration_biobrick"
            if "posip" in low_name:
                sum_zh = f"一步式染色體整合載體 {name} (pOSIP)，透過噬菌體整合酶將迴路單拷貝穩定整合至 E. coli 染色體 attB 位點。"
                sum_en = f"One-step chromosomal integration plasmid {name} (pOSIP) integrating single-copy constructs into E. coli attB sites."
                refs.append("St-Pierre et al. (2013) ACS Synth Biol 2:537–541")
            else:
                sum_zh = f"標準選殖載體骨架 ({name})，提供質體複製起點與抗生素篩選標記。"
                sum_en = f"Standard cloning plasmid backbone ({name}) providing replication origin and antibiotic resistance."
            use_zh = "作為組裝目的載體或標準 BioBrick RFC 10 選殖骨架。"
            use_en = "Use as destination vector or classic BioBrick RFC 10 cloning backbone."

    # ---------- 3. Reporters (Separated from Enzymes!) ----------
    elif (
        col in ("Open Reporters", "Fluorescent Reporter Proteins", "Chromoproteins")
        or any(k in low_name for k in REPORTER_DB.keys())
        or any(k in low_name for k in ("luciferase", "gfp", "rfp", "cfp", "yfp", "bfp", "mcherry", "scarlet", "amilcp", "cd_hrp", "purple", "pink", "blue", "lime", "ruby", "meffcp"))
    ):
        cat = "reporters"
        matched_rep = None
        for k, info in sorted(REPORTER_DB.items(), key=lambda x: -len(x[0])):
            if k in low_name or k in low_id:
                matched_rep = info
                break
        if matched_rep:
            sub = matched_rep["sub"]
            specs_zh["顯色 / 訊號"], specs_en["Signal / Color"] = matched_rep["czh"], matched_rep["cen"]
            if "ex" in matched_rep:
                specs_zh["激發 / 放射波長"] = f"Ex {matched_rep['ex']} nm / Em {matched_rep['em']} nm"
                specs_en["Ex / Em Wavelength"] = f"Ex {matched_rep['ex']} nm / Em {matched_rep['em']} nm"
                part["ex"], part["em"] = matched_rep["ex"], matched_rep["em"]
            elif "em" in matched_rep:
                specs_zh["發光波長"], specs_en["Emission Peak"] = f"{matched_rep['em']} nm", f"{matched_rep['em']} nm"
                part["em"] = matched_rep["em"]
            if "abs" in matched_rep:
                specs_zh["最大吸收峰"], specs_en["Absorbance Peak"] = f"{matched_rep['abs']} nm (自然光可見)", f"{matched_rep['abs']} nm (Visible)"
            if "sub_zh" in matched_rep:
                specs_zh["反應受質"], specs_en["Substrate"] = matched_rep["sub_zh"], matched_rep["sub_en"]
            part["swatch"] = matched_rep["color"]
            sum_zh, sum_en = matched_rep["zh"], matched_rep["en"]
            refs.append(matched_rep["ref"])
        elif col == "Chromoproteins":
            sub = "reporter_cp"
            sum_zh = f"非螢光色澤蛋白 ({name})，自然光下菌落即可呈現明顯顏色。"
            sum_en = f"Non-fluorescent chromoprotein ({name}) displaying vivid colony color under ambient light."
            refs.append("Liljeruhm et al. (2018) J Biol Eng 12:8")
        elif "luciferase" in low_name:
            sub = "reporter_luc"
            sum_zh = f"生物發光冷光酶 ({name})，具極高靈敏度與近乎零背景值。"
            sum_en = f"Bioluminescent luciferase ({name}) with ultra-high sensitivity and near-zero background."
        else:
            sub = "reporter_fp"
            sum_zh = f"螢光報導蛋白 ({name})，適用於流式細胞儀、顯微鏡與盤式測讀儀定量。"
            sum_en = f"Fluorescent reporter protein ({name}) for flow cytometry, microscopy, and plate-reader assays."
        use_zh = "標準 CDS (AATG–GCTT)，建議搭配強啟動子 (如 J23100) + BCD2/B0034 + B0015 終止子組裝於 JUMP/pOpen 載體。"
        use_en = "Standard CDS (AATG–GCTT); pair with a promoter (e.g., J23100), RBS/BCD, and terminator (B0015) in a JUMP/pOpen vector."

    # ---------- 4. Enzymes (Separated from Reporters + Sub-classified!) ----------
    elif (
        col in ("Open Enzymes", "Plastic Degradation")
        or "cds" in low_role
        or low_role == "coding"
        or low_name in ("cre", "flp")
        or any(k in low_name for k in ("polymerase", "ligase", "protease", "restriction", "methyltransferase", "topoisomerase", "nuclease", "kinase", "phosphatase", "petase", "bhetase", "rnase", "synthase", "dehydrogenase", "hydroxylase", "bst-lf", "bsulf", "openvent", "hivrt", "ommlv", "t7rnapol", "pbcv-1", "gp32", "uvsx", "uvsy", "ero1", "hac1p", "rpp0"))
    ):
        cat = "enzymes"
        sub = classify_enzyme_sub(low_name, low_col)
        if sub == "enz_dna_pol":
            specs_zh["酵素分類"], specs_en["Enzyme Class"] = "DNA 聚合酶", "DNA Polymerase"
            sum_zh = f"開放授權 DNA 聚合酶 ({name})，用於 PCR 擴增、等溫擴增 (LAMP/RPA) 或 DNA 補平修補，協助實驗室自製低成本分子生物試劑。"
            sum_en = f"Open-license DNA polymerase ({name}) for PCR, isothermal amplification (LAMP/RPA), or DNA repair/blunting."
            refs.append("FreeGenes / Open Bioeconomy Lab Open Enzymes")
        elif sub == "enz_rna_pol_rt":
            specs_zh["酵素分類"], specs_en["Enzyme Class"] = "RNA 聚合酶 / 反轉錄酶", "RNA Polymerase / Reverse Transcriptase"
            sum_zh = f"開放授權轉錄/反轉錄酵素 ({name})，用於體外轉錄 (IVT)、無細胞蛋白表現或 RNA 反轉錄合成 cDNA。"
            sum_en = f"Open-license transcriptional enzyme ({name}) for in vitro transcription (IVT), cell-free expression, or cDNA synthesis."
            refs.append("FreeGenes / Open Bioeconomy Lab Open Enzymes")
        elif sub == "enz_restriction_mtase":
            is_mt = "methyl" in low_name or low_name.startswith("m.") or low_name.startswith("m1.") or low_name.startswith("m2.") or "eco31ia" in low_name or "eco31ib" in low_name
            specs_zh["酵素分類"] = "保護性甲基轉移酶" if is_mt else "限制性內切酶"
            specs_en["Enzyme Class"] = "Protective Methyltransferase" if is_mt else "Restriction Endonuclease"
            if is_mt:
                sum_zh = f"對應限制酶之保護性甲基轉移酶 ({name})，於大腸桿菌重組表現毒性限制酶時，必須先共同表現以甲基化保護宿主基因組。"
                sum_en = f"Cognate protective methyltransferase ({name}); must be co-expressed to methylate host genomic DNA when producing the paired restriction enzyme."
            else:
                sum_zh = f"開放授權限制性內切酶 ({name})，用於 DNA 專一性切割與 Golden Gate / 傳統選殖。表現時需搭配對應甲基轉移酶保護宿主。"
                sum_en = f"Open-license restriction endonuclease ({name}) for DNA digestion and cloning. Co-express with its cognate methyltransferase."
            refs.append("FreeGenes / Open Bioeconomy Lab Open Enzymes")
        elif sub == "enz_ligase_recomb":
            specs_zh["酵素分類"], specs_en["Enzyme Class"] = "連接酶 / 拓樸異構酶 / 重組酶", "Ligase / Topoisomerase / Recombinase"
            sum_zh = f"核酸連接與重組工具酵素 ({name})，催化磷酸二酯鍵連接（Golden Gate / Gibson / 環化）或體內同源重組。"
            sum_en = f"Nucleic acid joining/recombination enzyme ({name}) for Golden Gate, Gibson assembly, circularization, or recombineering."
            refs.append("FreeGenes / Open Bioeconomy Lab Open Enzymes")
        elif sub == "enz_nuclease_mod":
            specs_zh["酵素分類"], specs_en["Enzyme Class"] = "核酸修飾酶 / 單股結合蛋白", "Nuclease / Kinase / Phosphatase / SSB"
            sum_zh = f"分子生物學核酸修飾工具 ({name})，適用於 Gibson 組裝（T5 Exo）、磷酸化/去磷酸化、錯配偵測（T7EI）或提升 PCR 擴增效率（ETSSB）。"
            sum_en = f"Nucleic acid modifying tool ({name}) for Gibson assembly (T5 Exo), end modification, mismatch cleavage (T7EI), or PCR enhancement (ETSSB)."
            refs.append("FreeGenes / Open Bioeconomy Lab Open Enzymes")
        elif sub == "enz_protease":
            specs_zh["酵素分類"], specs_en["Enzyme Class"] = "特異性蛋白酶", "Site-Specific Protease"
            sum_zh = f"高專一性標籤切除蛋白酶 ({name})，用於親和層析純化後精準移除 His/SUMO/MBP 融合標籤。"
            sum_en = f"Site-specific protease ({name}) for clean removal of affinity/solubility tags after recombinant protein purification."
            refs.append("Open Bioeconomy Lab / FreeGenes")
        elif sub == "enz_plastic":
            if "bhet" in low_name:
                specs_zh["催化反應"], specs_en["Reaction"] = "水解 BHET → MHET + 乙二醇 (EG)", "Hydrolyzes BHET → MHET + EG"
                sum_zh = "BHET 水解酶 (BHETase 1)，負責 PET 塑膠降解路徑第二步，將中間產物 BHET 進一步水解以解除產物抑制。"
                sum_en = "BHET hydrolase (BHETase 1) catalyzing the second step of PET depolymerization to relieve intermediate inhibition."
            else:
                specs_zh["催化反應"], specs_en["Reaction"] = "水解 PET 塑膠 → MHET / BHET", "Depolymerizes PET → MHET / BHET"
                sum_zh = f"PET 塑膠降解酵素變體 ({name})，源自大阪堺菌 IsPETase（含高活性與耐熱多點突變版本），可於溫和條件分解 PET。"
                sum_en = f"PET-degrading enzyme variant ({name}) derived from Ideonella sakaiensis IsPETase (including enhanced thermostable mutants)."
            refs.append("Yoshida et al. (2016) Science 351:1196; Austin et al. (2018) PNAS")
        else:
            specs_zh["酵素分類"], specs_en["Enzyme Class"] = "功能酵素 / 分子伴侶", "Functional Enzyme / Chaperone"
            sum_zh = f"功能性酵素或輔助蛋白 ({name})，來源套件：{col or 'iGEM Distribution Kit'}。"
            sum_en = f"Functional enzyme or chaperone ({name}) from {col or 'iGEM Distribution Kit'}."
        use_zh = "建議與 E. coli/Yeast Protein Expression Toolkit 之 His/SUMO 標籤與蛋白酶切位組裝，以利表現與純化。"
        use_en = "Pair with E. coli/Yeast Protein Expression Toolkit His/SUMO tags and protease sites for soluble expression and purification."

    # ---------- 9. Other ----------
    else:
        cat = "other"
        sub = "other_misc"
        sum_zh = f"其他功能與輔助元件 ({name}，角色：{role or 'Part'})，來源：{col or 'GEMS Gene Bank'}。"
        sum_en = f"Miscellaneous functional part ({name}, role: {role or 'Part'}) from {col or 'GEMS Gene Bank'}."
        use_zh = "請依其組裝格式與黏性末端選擇對應載體。"
        use_en = "Select compatible assembly vectors based on its assembly format and overhangs."

    if reg_desc and len(reg_desc) > 10:
        part["registryDesc"] = reg_desc[:420]
    elif reg_title and reg_title.lower() != name.lower():
        part["registryDesc"] = reg_title

    part["category"] = cat
    part["subcategory"] = sub
    part["hostZh"] = host_zh
    part["hostEn"] = host_en
    part["summaryZh"] = sum_zh
    part["summaryEn"] = sum_en
    part["usageZh"] = use_zh
    part["usageEn"] = use_en
    part["specsZh"] = specs_zh
    part["specsEn"] = specs_en
    part["refs"] = list(dict.fromkeys(refs))[:4]
    part["usageCount"] = reg.get("usageCount", 0)

    # ---------- Curated Composite Parts Enrichment (SBOL Composition + Mechanism) ----------
    comp_info = COMPOSITE_DB.get(pid)
    if comp_info:
        if comp_info.get("forceCategory", True):
            part["category"] = "composite"
            cat = "composite"
            if not str(part.get("subcategory", "")).startswith("comp_"):
                part["subcategory"] = "comp_cellfree_mam"
                sub = "comp_cellfree_mam"
        part["summaryZh"] = comp_info["summaryZh"]
        part["summaryEn"] = comp_info["summaryEn"]
        part["usageZh"] = comp_info["usageZh"]
        part["usageEn"] = comp_info["usageEn"]
        part["composition"] = {
            "components": comp_info["components"],
            "mechanismZh": comp_info["mechanismZh"],
            "mechanismEn": comp_info["mechanismEn"],
            "overhangs": comp_info.get("overhangs", []),
        }
        part["specsZh"]["組成結構"] = f"{len(comp_info['components'])} 個次單元 (5' → 3')"
        part["specsEn"]["Architecture"] = f"{len(comp_info['components'])} subparts (5' → 3')"

    if "bnext" in low_col:
        part["specialBadgeZh"] = "⚡ Nucleus bNext (無細胞)"
        part["specialBadgeEn"] = "⚡ Nucleus bNext (Cell-Free)"

    # ---------- Special-Function Bio-Engineering Enrichment (SpyTag/SpyCatcher, SsrA, Inteins, R5, CipA, CBD, EEBD, RiboJ, uORF, NLS, etc.) ----------
    for skey, sinfo in sorted(SPECIAL_FUNCTIONS_DB.items(), key=lambda x: -len(x[0])):
        if skey in low_name or (skey == "orit" and low_role == "orit"):
            # Avoid matching generic 'int_' on non-intein words like 'integration'
            if skey == "int_" and "intein" not in low_role and "_int_" not in low_name:
                continue
            part["specialBadgeZh"] = sinfo["badge_zh"]
            part["specialBadgeEn"] = sinfo["badge_en"]
            if not comp_info:
                part["summaryZh"] = sinfo["zh"]
                part["summaryEn"] = sinfo["en"]
                part["usageZh"] = sinfo["use_zh"]
                part["usageEn"] = sinfo["use_en"]
            part["specsZh"]["特殊功能"] = sinfo["badge_zh"]
            part["specsEn"]["Special Function"] = sinfo["badge_en"]
            if sinfo["ref"] not in part["refs"]:
                part["refs"].insert(0, sinfo["ref"])
            break

    # ---------- Explicit Enzyme & Overhangs for EVERY Part (Requirement #4) ----------
    cut_enz = part.get("flankSite") or part.get("asmSite") or ""
    oh5 = part.get("flank5") or part.get("asm5") or ""
    oh3 = part.get("flank3") or part.get("asm3") or ""
    asm_low = (part.get("assembly") or "").lower()
    if not cut_enz:
        if "biobrick" in asm_low or "rfc 10" in asm_low:
            cut_enz = "EcoRI / XbaI / SpeI / PstI"
        elif "type iis" in asm_low or "freegenes" in asm_low:
            cut_enz = "BsaI"
        elif "loop" in low_col:
            cut_enz = "BsaI / SapI"
        elif "bnext" in low_col or "interlab" in low_col:
            cut_enz = "BioBrick RFC 10 / PCR"
        else:
            cut_enz = "BsaI (Type IIS)"
    if not oh5 and not oh3:
        if "rfc 10" in asm_low or "biobrick" in asm_low:
            oh5, oh3 = "EcoRI/XbaI", "SpeI/PstI"
        elif "freegenes" in asm_low and cat in ("reporters", "enzymes"):
            oh5, oh3 = "AATG", "GCTT"
        elif "freegenes" in asm_low and "yeast" in low_col:
            oh5, oh3 = "GGAG/AATG", "GCTT/CGCT"
    part["cutEnzyme"] = cut_enz
    part["oh5"] = oh5
    part["oh3"] = oh3

    # ---------- Vector Flag & Dropout for Plasmid Map SVG (Requirement #3) ----------
    is_vec = (
        "plasmid vector" in low_role
        or "plasmid_backbone" in low_role
        or "cloning plasmid" in asm_low
        or any(k in low_name for k in ("pjump", "pdest", "podd", "peven", "posip", "pstk-0", "pstk-1", "pstk-2", "pstk-exp", "minimal_vector", "l1 tu", "pti"))
        and not any(k in low_name for k in ("spacer", "homology", "cassette"))
    )
    dropout = ""
    if is_vec:
        if "sfgfp" in low_name:
            dropout = "sfGFP Dropout"
        elif "lacz" in low_name:
            dropout = "LacZα Dropout"
        elif "rfp" in low_name:
            dropout = "mRFP1 Dropout"
        elif "ccdb" in low_name:
            dropout = "ccdB Counter-Selection"
        else:
            dropout = "MCS / Cloning Site"
    part["isVector"] = bool(is_vec)
    part["dropout"] = dropout
    if cat == "cloning":
        part["cloningRole"] = classify_cloning_role(low_name, low_role, asm_low, is_vec)

    # ---------- Differentiated Vector & Modular Toolkit Enrichment (JUMP / STK / OYC) ----------
    if not comp_info and not part.get("specialBadgeZh") and sub in ("jump", "stk", "oyc"):
        apply_vector_enrichment(part)

    # ---------- Differentiated Functional Enzyme Enrichment (252 Enzymes) ----------
    if not comp_info and cat == "enzymes":
        apply_enzyme_enrichment(part)

    # ---------- Comprehensive Catalog Enrichment (Remaining Cloning, Reporters, Regulatory, Inducible, Other) ----------
    if not comp_info:
        apply_catalog_enrichment(part)

    # ---------- Ensure Insert / Part Length (partLen) for non-vector parts ----------
    if not part.get("isVector") and not part.get("partLen"):
        reg_len = reg.get("seqLen")
        if reg_len and int(reg_len) > 0:
            part["partLen"] = str(reg_len)
        else:
            # Check STK description/notes for explicit bp length
            stk_txt = f"{part.get('stkDesc', '')} {part.get('stkNotes', '')}"
            m_bp = re.search(r"\b(\d{2,5})\s*bp\b", stk_txt, re.I)
            if m_bp:
                part["partLen"] = m_bp.group(1)
            else:
                # Estimate from known exact backbone size if Full Plasmid Seq Length is known
                try:
                    full_l = int(str(part.get("seqLen") or "").replace(",", "").strip())
                except ValueError:
                    full_l = 0
                bb_str = (part.get("backbone") or "").lower()
                bb_est = 0
                if "j435500" in bb_str or "popen" in bb_str:
                    bb_est = 2001
                elif "psb1c" in bb_str:
                    bb_est = 2070
                elif "j433100" in bb_str or "j43310" in bb_str:
                    bb_est = 1755
                elif "pstk" in bb_str:
                    bb_est = 2200
                if full_l > 0 and bb_est > 0 and full_l > bb_est + 12:
                    part["partLen"] = str(full_l - bb_est)
                    part["partLenEst"] = True

    # ---------- Attach Hill Equation Parameters (Meyer 2019 / Cello 2016) ----------
    hill = None
    if sub in HILL_MARIONETTE:
        hill = dict(HILL_MARIONETTE[sub])
    elif sub == "ind_tetr_ortho":
        norm_name = low_name.replace("_", "").replace("-", "")
        for k, hinfo in HILL_CELLO_REPRESSORS.items():
            if k in norm_name:
                hill = dict(hinfo)
                break
    if hill:
        hill["fold"] = round(hill["ymax"] / hill["ymin"])
        part["hill"] = hill
        specs_zh["Hill 參數 (K / n)"] = f"K = {hill['K']} {hill['unit']}, n = {hill['n']} (動態範圍 ~{hill['fold']}×)"
        specs_en["Hill Params (K / n)"] = f"K = {hill['K']} {hill['unit']}, n = {hill['n']} (~{hill['fold']}× dynamic range)"
    return part


def compute_companion_links(parts_by_id):
    all_parts = list(parts_by_id.values())
    by_sub = defaultdict(list)
    for p in all_parts:
        by_sub[p["subcategory"]].append(p)

    for pid, p in parts_by_id.items():
        rel = []
        seen = {pid}

        def add_rel(tid, rzh, ren):
            if tid and tid not in seen and tid in parts_by_id:
                seen.add(tid)
                rel.append({"id": tid, "zh": rzh, "en": ren})

        low_name = p["name"].lower()
        sub = p["subcategory"]

        if sub == "ind_tetr_ortho":
            for k, (rep, prom, _, _) in TETR_ORTHOLOGS.items():
                if k in low_name.replace("_", "").replace("-", ""):
                    for other in by_sub["ind_tetr_ortho"]:
                        if k in other["name"].lower().replace("_", "").replace("-", "") and other["id"] != pid:
                            add_rel(other["id"], f"配對正交元件 ({rep} ⊣ {prom})", f"Cognate orthogonal pair ({rep} ⊣ {prom})")
                    break
            add_rel("BBa_J428341", "推薦 Type IIS L1 載體 (pJUMP29-1A)", "Recommended Type IIS L1 vector (pJUMP29-1A)")
            add_rel("BBa_J428092", "搭配雙重終止子 (B0015)", "Pair with double terminator (B0015)")

        elif p["category"] == "inducible":
            for other in by_sub[sub]:
                if other["id"] != pid:
                    add_rel(other["id"], "同誘導系統配對元件", "Cognate component in same inducer system")
                    if len(rel) >= 3:
                        break
            add_rel("BBa_J428038", "搭配強 RBS (B0034)", "Pair with strong RBS (B0034)")
            add_rel("BBa_J428092", "搭配雙重終止子 (B0015)", "Pair with double terminator (B0015)")
            add_rel("BBa_J428341", "組裝用 L1 載體 (pJUMP29-1A)", "L1 destination vector (pJUMP29-1A)")

        elif p["category"] == "qs":
            for other in by_sub[sub]:
                if other["id"] != pid:
                    add_rel(other["id"], "同群體感應通道配對", "Cognate QS channel partner")
            add_rel("BBa_J119040", "下游螢光報導基因 (GFP)", "Downstream GFP reporter")
            add_rel("BBa_J428341", "Type IIS L1 組裝載體", "Type IIS L1 assembly vector")

        elif p["category"] == "crispr":
            if sub == "anti_crispr":
                for tid in ("BBa_J428062", "BBa_J428060", "BBa_J428063", "BBa_J428064"):
                    add_rel(tid, "AcrIIA2 可抑制之 SpCas9 變體", "SpCas9 variant inhibited by AcrIIA2")
            elif "cas13" in low_name:
                add_rel("BBa_J428061", "具切割活性 hLwCas13a", "Active hLwCas13a RNase")
                add_rel("BBa_J428059", "去活化 dhLwCas13a", "Catalytically dead dhLwCas13a")
            else:
                add_rel("BBa_J428066", "細菌用 Anti-CRISPR 開關 (AcrIIA2)", "Bacterial Anti-CRISPR off-switch (AcrIIA2)")
                add_rel("BBa_J428055", "哺乳類 Anti-CRISPR 開關 (AcrIIA2)", "Mammalian Anti-CRISPR off-switch (AcrIIA2)")

        elif sub == "enz_restriction_mtase":
            # Match restriction enzyme <-> its protective methyltransferase!
            for enz_key in ("eco31i", "ecori", "ecorv", "hindiii", "ncoi", "noti", "psti", "sapi", "sfii", "xbai"):
                if enz_key in low_name:
                    for other in by_sub["enz_restriction_mtase"]:
                        if enz_key in other["name"].lower() and other["id"] != pid:
                            add_rel(other["id"], f"對應限制酶/保護性甲基轉移酶配對 ({enz_key.upper()})", f"Cognate R-M enzyme/methyltransferase pair ({enz_key.upper()})")
                    break
            add_rel("BBa_J435300", "重組表現載體 (AF_lacZ pDest)", "Expression vector (AF_lacZ pDest)")

        elif sub == "enz_plastic":
            if "bhet" in low_name:
                add_rel("BBa_K2910000", "上游 PET 水解酵素 (IsPETase W159H/S238F)", "Upstream PETase (IsPETase W159H/S238F)")
                add_rel("BBa_K2910003", "耐熱型 PETase 突變體", "Thermostable PETase variant")
            else:
                add_rel("BBa_K3039005", "串聯降解第二步酵素 (BHETase 1)", "Downstream step-2 enzyme (BHETase 1)")
                add_rel("BBa_J435303", "周質分泌訊號胜肽 (pelB)", "Periplasmic secretion signal (pelB)")

        elif sub == "jump":
            if "-1" in p["name"]:
                for tid in ("BBa_J428341", "BBa_J428342", "BBa_J428343", "BBa_J428344", "BBa_J428356"):
                    add_rel(tid, "JUMP L1 串聯位置載體 (1A–1E)", "JUMP L1 positional vector (1A–1E)")
                add_rel("BBa_J428361", "下游 L2 目的載體 (pJUMP49-2A)", "Downstream L2 vector (pJUMP49-2A)")
            else:
                for tid in ("BBa_J428341", "BBa_J428342", "BBa_J428343", "BBa_J428344"):
                    add_rel(tid, "上游 L1 轉錄單元載體", "Upstream L1 donor vector")

        elif p["category"] == "reporters":
            if "ecfp" in low_name or "cerulean" in low_name:
                add_rel("BBa_E0030", "FRET 受體配對 (eYFP)", "FRET acceptor pair (eYFP)")
                add_rel("BBa_K864100", "高亮度黃螢光配對 (SYFP2)", "Bright yellow FP pair (SYFP2)")
            elif "firefly" in low_name or "luciola" in low_name:
                add_rel("BBa_J435092", "雙冷光系統內參照 (Renilla Luciferase)", "Dual-Luciferase internal control (Rluc)")
            elif "renilla" in low_name:
                add_rel("BBa_J435084", "雙冷光主報導酵素 (Firefly Luciferase)", "Dual-Luciferase primary reporter (Fluc)")
            add_rel("BBa_J23100", "驅動表現強啟動子 (J23100)", "Strong constitutive promoter (J23100)")
            add_rel("BBa_J428038", "強效 RBS (B0034)", "Strong RBS (B0034)")
            add_rel("BBa_J428092", "雙重終止子 (B0015)", "Double terminator (B0015)")
            add_rel("BBa_J428341", "Type IIS L1 載體 (pJUMP29-1A)", "Type IIS L1 vector (pJUMP29-1A)")

        elif p["category"] == "regulatory":
            add_rel("BBa_J23100", "標準強啟動子 (J23100)", "Standard strong promoter (J23100)")
            add_rel("BBa_J428038", "標準強 RBS (B0034)", "Standard strong RBS (B0034)")
            add_rel("BBa_J428034", "雙順反子絕緣 RBS (BCD1)", "Insulated bicistronic RBS (BCD1)")
            add_rel("BBa_J428092", "雙重終止子 (B0015)", "Double terminator (B0015)")
            add_rel("BBa_J428341", "JUMP L1 載體 (pJUMP29-1A)", "JUMP L1 vector (pJUMP29-1A)")

        elif p["category"] == "enzymes":
            add_rel("BBa_J435300", "蛋白表現目的載體 (AF_lacZ pDest)", "Protein expression vector (AF_lacZ pDest)")
            add_rel("BBa_J435001", "標籤切除蛋白酶 (TEV)", "Tag-cleavage TEV protease")
            add_rel("BBa_J435308", "無殘留標籤切除 (SUMO Protease)", "Scarless tag removal (SUMO Protease)")
            add_rel("BBa_J435305", "雙順反子 RBS (BC_BCD12)", "Bicistronic RBS (BC_BCD12)")

        elif sub == "interlab":
            for tid in ("BBa_I20270", "BBa_J428100", "BBa_J364000", "BBa_J364001", "BBa_J364002"):
                add_rel(tid, "同組 InterLab 校正裝置", "Companion InterLab calibration device")

        else:
            if "spytag" in low_name:
                add_rel("STK068", "共價異肽鍵配對蛋白 (SpyCatcher)", "Covalent isopeptide partner (SpyCatcher)")
            elif "spycatcher" in low_name:
                add_rel("STK067", "共價異肽鍵配對短肽 (SpyTag)", "Covalent isopeptide partner (SpyTag)")
            elif "sumo" in low_name and "protease" not in low_name:
                add_rel("BBa_J435308", "零殘留切除蛋白酶 (CD_SUMO_protease)", "Scarless cleavage enzyme (SUMO protease)")
            elif "cbd" in low_name or "n5e_r5" in low_name or "cipa" in low_name:
                add_rel("BBa_J435339", "搭配自切割內含肽 (Int_SaltS) 免蛋白酶純化", "Pair with self-cleaving intein (Int_SaltS)")
                add_rel("BBa_J435400", "搭配硫醇自切割內含肽 (Int_ThiolS)", "Pair with thiol-inducible intein (Int_ThiolS)")
            add_rel("BBa_J428341", "推薦組裝載體 (pJUMP29-1A)", "Recommended assembly vector (pJUMP29-1A)")
            add_rel("BBa_J428092", "雙重終止子 (B0015)", "Double terminator (B0015)")

        p["related"] = rel[:6]


def classify_application(p):
    """Assign primary application category/subcategory, secondary cross-cutting appTags, and normalized hostGroup."""
    pid = p["id"]
    name = (p.get("name") or "").lower()
    cat = p.get("category") or ""
    sub = p.get("subcategory") or ""
    col = (p.get("collection") or "").lower()
    role = (p.get("cloningRole") or "").lower()
    host = (p.get("hostEn") or "").lower()

    # Normalized chassis group for clean UI filtering
    if "cell-free" in host:
        host_group = "cellfree"
    elif "mammalian" in host:
        host_group = "mammalian"
    elif "yeast" in host or "cerevisiae" in host or "pastoris" in host:
        host_group = "yeast"
    elif "subtilis" in host:
        host_group = "bsub"
    elif "plant" in host or "agrobacterium" in host:
        host_group = "plant"
    else:
        host_group = "ecoli"

    tags = []
    is_dropout_vec = bool(p.get("dropout")) or "replacable cassette" in name or "replaceable cassette" in name

    # 0. Explicit cloning/integration backbone overrides (prevent dropout genes like sfGFP / mScarlet / CcdB / "plasmid" from misrouting!)
    if pid == "BBa_J428385" or "pjump18-uac" in name:
        app_cat = "app_dna_assembly"
        app_sub = "app_asm_ecoli"

    elif "integration" in col or "posip" in name:
        app_cat = "app_crispr_editing"
        app_sub = "app_edit_int"
        tags.append("app_dna_assembly")

    elif pid == "BBa_26VTO4DX" or "replacable cassette" in name or "replaceable cassette" in name:
        app_cat = "app_dna_assembly"
        app_sub = "app_asm_bsub"

    # 7. Plastic Degradation & Biomass Conversion
    elif sub == "enz_plastic" or any(k in name for k in ("petase", "bhetase", "tfcut", "egls", "cbha", "bgla", "chi18", "tph operon", "tpa-inducible")):
        app_cat = "app_bioremediation"
        if sub == "enz_plastic" or any(k in name for k in ("petase", "bhetase", "tfcut")):
            app_sub = "app_bio_pet"
        elif any(k in name for k in ("tph operon", "tpa-inducible")):
            app_sub = "app_bio_tpa"
            tags.append("app_biosensing")
        else:
            app_sub = "app_bio_poly"
            if "yebf" in name:
                tags.append("app_protein_prod")

    # 8. Agri-Biotech, Plant Engineering & Biocontrol (except genuine plant reporters -> app_readout with agri tag)
    elif cat != "reporters" and ("plant" in col or sub == "loop_plant" or "pti" in col or pid == "BBa_J428083" or any(k in name for k in ("acds", "lea14", "bopep4", "cyt2ba", "vip3aa", "bmk it1", "xpp81", "p20-cyt2ba"))):
        app_cat = "app_agri_plant"
        if any(k in name for k in ("acds", "lea14", "bopep4")):
            app_sub = "app_agri_releaf"
            if any(k in name for k in ("pcpcg2", "ccasr")):
                tags.append("app_biosensing")
            if any(k in name for k in ("samyq", "csn-")):
                tags.append("app_protein_prod")
        elif any(k in name for k in ("cyt2ba", "vip3aa", "bmk it1", "xpp81", "p20-cyt2ba")):
            app_sub = "app_agri_biocontrol"
        elif sub == "loop_plant" or "pti" in col or "loop" in col or role == "vector":
            app_sub = "app_agri_vec"
            tags.append("app_dna_assembly")
        else:
            app_sub = "app_agri_reg"

    # 9. Biosafety & Living Materials (exclude cloning vectors with CcdB dropout)
    elif cat != "cloning" and not is_dropout_vec and any(k in name for k in ("ccda", "ccdb", "csgbac", "csgefg", "csg construct", "biofilm", "metj")):
        app_cat = "app_biosafety_materials"
        if any(k in name for k in ("ccda", "ccdb")):
            app_sub = "app_safe_kill"
        else:
            app_sub = "app_safe_biofilm"
            if cat == "qs":
                tags.append("app_biosensing")

    # 10. Metabolic Engineering & Cell-Free
    elif any(k in name for k in ("limonene", "linalool", "carveol", "fpp synthase", "gpp synthase", "ggpp synthase", "ho1:pcya")) or "nucleus bnext" in col:
        app_cat = "app_metabolic_cellfree"
        if "nucleus bnext" in col:
            app_sub = "app_meta_txlt"
            if any(k in name for k in ("laco", "teto", "tetr", "bjai", "bjar")) or cat == "qs":
                tags.append("app_biosensing")
        else:
            app_sub = "app_meta_biosyn"
            if "ho1:pcya" in name:
                tags.append("app_biosensing")

    # 6. CRISPR & Genome Editing
    elif cat == "crispr":
        app_cat = "app_crispr_editing"
        if sub == "cas_nuclease":
            app_sub = "app_edit_cas"
        elif sub == "cas_dead_be":
            app_sub = "app_edit_be"
        else:
            app_sub = "app_edit_acr"

    # 5 (special fix). Asimov mammalian process/reference control plasmids
    elif pid in ("BBa_J433048", "BBa_J433049", "BBa_J433050", "BBa_J433051"):
        app_cat = "app_readout"
        app_sub = "app_read_cal"

    # 4. Biosensing, Optogenetics & Genetic Circuits
    elif cat in ("inducible", "qs") or any(k in name for k in ("ccas", "ccar", "pcpcg2", "mler")):
        app_cat = "app_biosensing"
        if any(k in name for k in ("ccas", "ccar", "pcpcg2")):
            app_sub = "app_sens_opto"
        elif cat == "qs":
            app_sub = "app_sens_qs"
        elif sub == "ind_tetr_ortho":
            app_sub = "app_sens_logic"
        else:
            app_sub = "app_sens_chem"

    # 5. Signal Readout, Visualization & Calibration (strictly exclude cloning / dropout vectors!)
    elif cat == "reporters" or sub == "comp_interlab" or pid == "BBa_J04450" or (cat != "cloning" and not is_dropout_vec and any(k in name for k in ("positive control", "mscarlet", "sfgfp"))):
        app_cat = "app_readout"
        if sub == "reporter_fp" or pid == "BBa_J04450" or (cat != "reporters" and ("mscarlet" in name or "sfgfp" in name)):
            app_sub = "app_read_fp"
        elif sub in ("reporter_cp", "reporter_chromo_enz"):
            app_sub = "app_read_vis"
        elif sub in ("reporter_luc", "reporter_dual"):
            app_sub = "app_read_luc"
        else:
            app_sub = "app_read_cal"
        if "plant" in col:
            tags.append("app_agri_plant")

    # 2. In-House Lab Reagents (Open Enzymes)
    elif sub in ("enz_dna_pol", "enz_rna_pol_rt", "enz_restriction_mtase", "enz_ligase_recomb", "enz_nuclease_mod"):
        app_cat = "app_lab_reagents"
        if sub == "enz_dna_pol":
            app_sub = "app_reag_pcr"
        elif sub == "enz_rna_pol_rt":
            app_sub = "app_reag_rna"
        elif sub == "enz_restriction_mtase":
            app_sub = "app_reag_re"
        elif sub == "enz_ligase_recomb":
            app_sub = "app_reag_lig"
        else:
            app_sub = "app_reag_mod"

    # 3. Protein Expression, Secretion & Purification
    elif role in ("secretion", "tag") or sub == "enz_protease" or cat == "regulatory" or sub == "ecoli_toolkit" or "protein expression" in col or any(k in name for k in ("ero1", "hac1p", "kar2p", "pdi1", "rpp0", "eebd-rbs0", "ptagc+rbs")):
        app_cat = "app_protein_prod"
        if role == "secretion":
            app_sub = "app_prot_sec"
        elif role == "tag" or sub == "enz_protease":
            app_sub = "app_prot_tag"
            if sub == "enz_protease":
                tags.append("app_lab_reagents")
        elif any(k in name for k in ("ero1", "hac1p", "kar2p", "pdi1", "rpp0")):
            app_sub = "app_prot_fold"
        elif cat == "regulatory" or any(k in name for k in ("eebd-rbs0", "ptagc+rbs")):
            app_sub = "app_prot_tune"
        else:
            app_sub = "app_prot_vec"
            tags.append("app_dna_assembly")

    # 1. DNA Assembly & Cloning (fallback for all remaining cloning parts)
    else:
        app_cat = "app_dna_assembly"
        if sub == "oyc":
            app_sub = "app_asm_yeast"
        elif sub == "stk":
            app_sub = "app_asm_bsub"
        elif sub == "mammalian_asimov":
            app_sub = "app_asm_mammalian"
        else:
            app_sub = "app_asm_ecoli"

    p["appCategory"] = app_cat
    p["appSubcategory"] = app_sub
    p["appTags"] = [t for t in dict.fromkeys(tags) if t != app_cat]
    p["hostGroup"] = host_group


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    reg_cache = load_registry_cache()

    raw_rows = []
    raw_rows.extend(parse_modern_csv("iGEM_2026.csv", "2026"))
    raw_rows.extend(parse_modern_csv("iGEM 2025.csv", "2025"))
    raw_rows.extend(parse_modern_csv("2024 Parts List.csv", "2024"))
    raw_rows.extend(parse_modern_csv("2024 Cloning Vectors.csv", "2024", is_vectors=True))
    raw_rows.extend(parse_2022_plate1())
    raw_rows.extend(parse_2022_plate2())
    raw_rows.extend(parse_subtitoolkit_xlsx())
    raw_rows.extend(parse_gems_taiwan_json())

    parts_by_id = {}
    plates_by_year = defaultdict(lambda: defaultdict(dict))

    for row in raw_rows:
        pid = row["id"]
        yr = row["year"]
        plate = row["plate"]
        well = row["well"]

        if pid not in parts_by_id:
            parts_by_id[pid] = {
                "id": pid,
                "name": row["name"],
                "url": row["url"],
                "role": row["role"],
                "collection": row["collection"],
                "assembly": row["assembly"],
                "flankSite": row["flankSite"],
                "flank5": row["flank5"],
                "flank3": row["flank3"],
                "asmSite": row["asmSite"],
                "asm5": row["asm5"],
                "asm3": row["asm3"],
                "backbone": row["backbone"],
                "copyNumber": row["copyNumber"],
                "resistance": row["resistance"],
                "origin": row["origin"],
                "seqLen": row["seqLen"],
                "partLen": row.get("partLen", ""),
                "stkDesc": row.get("stkDesc", ""),
                "stkNotes": row.get("stkNotes", ""),
                "stkLevel": row.get("stkLevel", ""),
                "gemsDesc": row.get("gemsDesc", ""),
                "gemsSource": row.get("gemsSource", ""),
                "gemsYear": row.get("gemsYear", ""),
                "years": [],
                "locations": [],
            }
        else:
            cur = parts_by_id[pid]
            for fld in ("role", "collection", "assembly", "flankSite", "flank5", "flank3", "asmSite", "asm5", "asm3", "backbone", "copyNumber", "resistance", "origin", "seqLen", "partLen", "url"):
                if not cur.get(fld) and row.get(fld):
                    cur[fld] = row.get(fld)

        cur = parts_by_id[pid]
        if yr not in cur["years"]:
            cur["years"].append(yr)
        loc_key = (yr, plate, well)
        if not any((l["year"], l["plate"], l["well"]) == loc_key for l in cur["locations"]):
            cur["locations"].append({
                "year": yr,
                "plate": plate,
                "well": well,
                "backbone": row["backbone"],
                "resistance": row["resistance"],
                "status": row["seqStatus"],
            })

        if well:
            plates_by_year[yr][plate][well] = {
                "id": pid,
                "name": row["name"],
                "resistance": row["resistance"],
                "backbone": row["backbone"],
                "collection": row["collection"],
            }

    cat_counts = defaultdict(int)
    sub_counts = defaultdict(int)
    app_cat_counts = defaultdict(int)
    app_sub_counts = defaultdict(int)
    for pid, p in parts_by_id.items():
        classify_and_enrich(p, reg_cache)
        classify_application(p)
        # Clean invalid placeholder references (e.g., "None", "nan", empty)
        if p.get("refs"):
            cleaned_refs = []
            for r in p["refs"]:
                rs = str(r or "").strip()
                if rs and rs.lower() not in ("none", "nan", "null", "n/a") and rs not in cleaned_refs:
                    cleaned_refs.append(rs)
            p["refs"] = cleaned_refs
        # Tag GEMS-Taiwan <= 2023 and other parts lacking key details as "待補充" (TBD)
        tbd_zh, tbd_en = [], []
        yrs = p.get("years", [])
        if any(y in ("GEMS_2022", "GEMS_2023") for y in yrs):
            tbd_zh.append("2023 年（含）以前 GEMS-Taiwan 元件之選殖方式與承載質體骨架待補充")
            tbd_en.append("Cloning method & plasmid backbone pending for pre-2024 GEMS-Taiwan part")
        if not p.get("isVector") and not p.get("partLen"):
            tbd_zh.append("元件本身 DNA 序列與精確長度 (Insert bp) 待補充")
            tbd_en.append("Exact insert DNA sequence & length (bp) pending")
        if len(str(p.get("summaryZh", "")).strip()) < 10:
            tbd_zh.append("元件功能說明待補充")
            tbd_en.append("Detailed functional description pending")
        if tbd_zh:
            p["needsDetail"] = True
            p["needsDetailZh"] = "；".join(tbd_zh)
            p["needsDetailEn"] = "; ".join(tbd_en)
        cat_counts[p["category"]] += 1
        sub_counts[p["subcategory"]] += 1
        app_cat_counts[p["appCategory"]] += 1
        app_sub_counts[p["appSubcategory"]] += 1

    compute_companion_links(parts_by_id)

    cat_order = {c["id"]: i for i, c in enumerate(CATEGORIES)}
    sub_order = {}
    for c in CATEGORIES:
        for j, s in enumerate(c["subcategories"]):
            sub_order[s["id"]] = j

    sorted_parts = sorted(
        parts_by_id.values(),
        key=lambda p: (
            cat_order.get(p["category"], 99),
            sub_order.get(p["subcategory"], 99),
            -(p.get("strength") or 0),
            -(p.get("efficiency") or 0),
            p["name"].lower(),
        ),
    )

    plates_out = {}
    for yr in sorted(plates_by_year.keys(), reverse=True):
        plates_out[yr] = {}
        for pl in sorted(plates_by_year[yr].keys()):
            wells = {}
            for w, info in plates_by_year[yr][pl].items():
                p = parts_by_id[info["id"]]
                wells[w] = {
                    "id": info["id"],
                    "name": p["name"],
                    "category": p["category"],
                    "subcategory": p["subcategory"],
                    "appCategory": p["appCategory"],
                    "appSubcategory": p["appSubcategory"],
                    "collection": p["collection"],
                    "resistance": info["resistance"] or p["resistance"],
                    "backbone": info["backbone"] or p["backbone"],
                    "swatch": p.get("swatch", ""),
                }
            plates_out[yr][pl] = wells

    dataset = {
        "meta": {
            "totalUniqueParts": len(sorted_parts),
            "years": ["2026", "2025", "2024", "2022", "STK", "GEMS_2026", "GEMS_2025", "GEMS_2024", "GEMS_2023", "GEMS_2022"],
            "yearCounts": {
                yr: sum(1 for p in sorted_parts if yr in p["years"])
                for yr in ["2026", "2025", "2024", "2022", "STK", "GEMS_2026", "GEMS_2025", "GEMS_2024", "GEMS_2023", "GEMS_2022"]
            },
            "registryEnrichedCount": len(reg_cache),
        },
        "categories": CATEGORIES,
        "appCategories": APP_CATEGORIES,
        "comparisons": COMPARISONS,
        "hillMarionette": HILL_MARIONETTE,
        "parts": sorted_parts,
        "plates": plates_out,
    }

    with open(OUT_JS, "w", encoding="utf-8") as f:
        f.write("window.IGEM_KIT_DATA = ")
        json.dump(dataset, f, ensure_ascii=False, separators=(",", ":"))
        f.write(";\n")

    print(f"Generated {OUT_JS} ({os.path.getsize(OUT_JS)/1024:.1f} KB), unique parts: {len(sorted_parts)}")
    for c in CATEGORIES:
        print(f"  {c['num']}. {c['title_zh']} ({c['id']}): {cat_counts[c['id']]}")
        for s in c["subcategories"]:
            print(f"     - {s['title_zh']} ({s['id']}): {sub_counts[s['id']]}")


    print("\nApplication-oriented categories:")
    for ac in APP_CATEGORIES:
        print(f"  {ac['num']}. {ac['title_zh']} ({ac['id']}): {app_cat_counts[ac['id']]}")
        for asub in ac["subcategories"]:
            print(f"     - {asub['title_zh']} ({asub['id']}): {app_sub_counts[asub['id']]}")


if __name__ == "__main__":
    main()
