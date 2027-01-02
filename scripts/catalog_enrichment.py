# -*- coding: utf-8 -*-
"""
Comprehensive Catalog Enrichment Engine for GEMS Gene Bank.
Eliminates remaining missing specs and generic boilerplate across:
  1. Remaining Cloning subcategories:
     - E. coli Protein Expression Toolkit (113 parts + SBOL diagrams for multi-domain modules!)
     - Asimov Mammalian Cloning Parts (21 parts)
     - Loop Assembly & Plant Binary Vectors (10 parts)
     - pOSIP Chromosomal Integration & Universal Acceptors (10 parts)
  2. Reporters (122 parts): class-specific usage, filter/substrate tips, missing specs (iRFP720, etc.)
  3. Regulatory (111 parts): STK B. subtilis promoters/RBS, Plant promoters (AtU6 Pol III, etc.), RBS caveats
  4. Inducible (McbR/TarA/Orf2) & Other (Plant UTRs, CcdA/B tags, MetJ/metbox, EEBD-RBS0)
"""

import re


def _sc(role, name, role_zh, role_en, desc_zh, desc_en, note_zh="", note_en=""):
    d = {"role": role, "name": name, "roleZh": role_zh, "roleEn": role_en, "descZh": desc_zh, "descEn": desc_en}
    if note_zh:
        d["noteZh"] = note_zh
    if note_en:
        d["noteEn"] = note_en
    return d


# =====================================================================
# 1. Multi-Domain SBOL Builder for E. coli & Yeast Expression Modules
# =====================================================================
def _build_toolkit_sbol(part):
    """Build an interactive SBOL architecture for multi-domain E. coli / Yeast expression modules."""
    if part.get("composition"):
        return
    name = part["name"]
    low = name.lower()
    # Skip single-element parts
    tokens_found = []

    if "riboj" in low:
        tokens_found.append(_sc("insulator", "RiboJ", "核酶絕緣子", "RiboJ Insulator",
            "sTRSV 自切割核酶絕緣子，切除啟動子變異 5' UTR 消除脈絡干擾。",
            "Self-cleaving sTRSV ribozyme removing variable 5' UTR promoter context.",
            "自切割 5' 絕緣", "5' UTR insulation"))
    if "bcd2" in low or "bcd12" in low or "bcd23" in low:
        bname = "BCD23" if "bcd23" in low else ("BCD12" if "bcd12" in low else "BCD2")
        tokens_found.append(_sc("rbs", bname, "雙順反子絕緣 RBS", "Bicistronic RBS",
            f"Mutalik 雙順反子絕緣 RBS ({bname})，透過前導短肽解開 mRNA 二級結構穩定轉譯。",
            f"Bicistronic insulated RBS ({bname}) eliminating 5' UTR–CDS folding interference.",
            "雙順反子穩定轉譯", "Bicistronic translation"))
    elif "b34" in low or "b0034" in low:
        tokens_found.append(_sc("rbs", "B0034", "標準強 RBS", "Strong RBS B0034",
            "經典強效單順反子核糖體結合位（AAAGAGGAGAAA）。",
            "Classic strong monocistronic RBS (AAAGAGGAGAAA).",
            "強效轉譯起始", "Strong translation"))
    elif "rbs64" in low:
        tokens_found.append(_sc("rbs", "RBS64", "高強度合成 RBS", "Synthetic RBS64",
            "高強度原核合成核糖體結合位。", "High-strength synthetic prokaryotic RBS.",
            "高強度轉譯", "High-strength RBS"))

    # Signal peptides
    for sp_k, sp_name, sp_zh, sp_en in [
        ("pre_ost1_pro_mf", "preOst1-proMFα", "共轉譯雜合分泌訊號肽", "Co-translational Hybrid SP"),
        ("wci_mf_signal", "Wci-MFα SP", "W. ciferrii 酵母分泌訊號肽", "W. ciferrii MFα SP"),
        ("pelb", "pelB SP", "大腸桿菌周質分泌訊號肽 (Sec)", "Periplasmic Sec SP (pelB)"),
        ("dsba", "DsbA SP", "大腸桿菌 SRP 共轉譯周質訊號肽", "SRP Co-translational SP (DsbA)"),
        ("ompt", "OmpT SP", "大腸桿菌外膜/周質分泌訊號肽", "Periplasmic SP (OmpT)"),
    ]:
        if sp_k in low:
            tokens_found.append(_sc("signal", sp_name, sp_zh, sp_en,
                f"N 端分泌導引訊號肽 {sp_name}，將融合蛋白送入周質或胞外空間以利雙硫鍵正確摺疊與簡化純化。",
                f"N-terminal secretion leader {sp_name} directing export for proper disulfide folding and cleaner purification.",
                sp_zh, sp_en))

    # C-terminal order vs N-terminal order
    is_c_term = low.startswith(("df_", "dn", "dt"))
    if is_c_term:
        if "tev" in low:
            tokens_found.append(_sc("linker", "TEV Cut", "TEV 蛋白酶切位", "TEV Cleavage Site",
                "ENLYFQ↓(G/S) 高專一性蛋白酶切位，純化後可切除 C 端標籤。",
                "ENLYFQ↓(G/S) protease site for clean C-terminal tag removal.",
                "ENLYFQ↓(G/S)", "ENLYFQ↓(G/S)"))
        if "fugfp" in low:
            tokens_found.append(_sc("cds", "fuGFP", "融合最佳化超摺疊 GFP", "Fusion-Optimized GFP",
                "專為 C 端融合最佳化之綠色螢光蛋白，用於即時追蹤目標蛋白可溶性表現與純化回收率。",
                "Fusion-optimized GFP reporting soluble expression and purification recovery.",
                "即時追蹤表現量", "Soluble expression tracker"))
        if "his" in low:
            tokens_found.append(_sc("tag", "6×His", "C 端親和純化標籤", "C-terminal 6×His Tag",
                "六組胺酸親和標籤，供 Ni-NTA 管柱純化與 anti-His Western Blot 偵測。",
                "Hexahistidine tag for Ni-NTA affinity purification and anti-His Western Blot.",
                "Ni-NTA 純化標籤", "Ni-NTA affinity tag"))
        if "tz" in low or "stop_tz" in low:
            tokens_found.append(_sc("terminator", "Stop + TZ", "終止密碼＋轉錄終止子", "Stop Codon + Terminator",
                "內含轉譯終止密碼子與高效轉錄終止子，完整結束 C 端融合轉錄單元。",
                "Combines translational stop codon and transcriptional terminator.",
                "翻譯＋轉錄雙重收尾", "Translation + transcription stop"))
    else:
        if "his" in low:
            tokens_found.append(_sc("tag", "6×His", "N 端親和純化標籤", "N-terminal 6×His Tag",
                "N 端六組胺酸親和標籤，供 Ni-NTA 親和層析純化與 Western Blot 偵測。",
                "N-terminal hexahistidine tag for Ni-NTA purification and WB detection.",
                "Ni-NTA 純化標籤", "Ni-NTA affinity tag"))
        if "fugfp" in low:
            tokens_found.append(_sc("cds", "fuGFP", "融合助溶螢光追蹤蛋白", "Fusion-Optimized GFP",
                "融合於 N 端之綠色螢光蛋白，同時提升溶解度並可視化追蹤目標蛋白表現。",
                "N-terminal fusion GFP enhancing solubility and visually reporting expression.",
                "助溶＋螢光追蹤", "Solubility + fluorescence"))
        if "tev" in low:
            tokens_found.append(_sc("linker", "TEV Cut", "TEV 蛋白酶切位", "TEV Cleavage Site",
                "ENLYFQ↓(G/S) 蛋白酶辨識切位，純化後加入 TEV 蛋白酶即可完整切離上游標籤與訊號肽！",
                "ENLYFQ↓(G/S) protease site enabling clean removal of all upstream tags after affinity capture.",
                "ENLYFQ↓(G/S)", "ENLYFQ↓(G/S)"))

    if len(tokens_found) >= 2:
        part["composition"] = {
            "components": tokens_found,
            "mechanismZh": f"此為預先整合之多結構域表現模組（共 {len(tokens_found)} 段），於 Golden Gate 一步組裝時可直接賦予目標蛋白「{' ＋ '.join(t['name'] for t in tokens_found)}」複合功能，大幅減少片段數量並提升組裝效率。",
            "mechanismEn": f"Pre-assembled {len(tokens_found)}-domain expression module combining {' + '.join(t['name'] for t in tokens_found)} into a single Golden Gate part to simplify cloning.",
            "overhangs": [part["oh5"], part["oh3"]] if part.get("oh5") and part.get("oh3") else [],
        }


# =====================================================================
# 2. Remaining Cloning Subcategories (E. coli Toolkit / Asimov / Loop / pOSIP)
# =====================================================================
ECOLI_SLOT_DESC = {
    "AB": ("啟動子槽位 (AB)", "Promoter Slot (AB)", "置於表現單元最前端，驅動下游 RBS 與蛋白編碼基因轉錄。"),
    "BC": ("RBS / N 端前導槽位 (BC)", "RBS / N-Leader Slot (BC)", "銜接啟動子 (AB) 與目標蛋白 CDS (CD)，同時決定轉譯強度與可選 N 端純化/切割標籤。"),
    "BN1": ("N 端第一延伸槽位 (BN1)", "N-Term Extension 1 (BN1)", "整合 RBS 與第一段 N 端標籤/分泌訊號，可串接 N1C 助溶標籤建構雙標籤融合蛋白。"),
    "BN2": ("N 端第二延伸槽位 (BN2)", "N-Term Extension 2 (BN2)", "整合 RBS 與 N 端標籤，銜接 N2C 助溶標籤進行多層級 N 端融合設計。"),
    "N1C": ("N 端助溶/親和標籤槽位 (N1C)", "N-Term Tag Slot (N1C)", "接於 BN1 下游、目標蛋白 CDS 上游，賦予助溶、純化或 TEV 切割功能。"),
    "N2C": ("N 端次級標籤槽位 (N2C)", "N-Term Tag Slot (N2C)", "接於 BN2 下游、目標蛋白 CDS 上游，提供彈性蛋白酶切位或融合標籤。"),
    "N3C": ("N 端第三標籤槽位 (N3C)", "N-Term Tag Slot (N3C)", "緊鄰目標蛋白 CDS 上游之末端切位/連接子模組。"),
    "DN5": ("C 端切位/標籤槽位 (DN5)", "C-Term Site/Tag Slot (DN5)", "接於目標蛋白 CDS 下游，提供 C 端蛋白酶切位或親和標籤。"),
    "DT4": ("C 端標籤槽位 (DT4)", "C-Term Tag Slot (DT4)", "接於目標蛋白 CDS 下游，於 C 端融合特定功能標籤或蛋白酶切位。"),
    "DF": ("C 端終端融合槽位 (DF)", "C-Term Terminal Fusion (DF)", "一站式整合 C 端標籤、終止密碼子與轉錄終止子（直接閉合至載體 F 端）。"),
    "EF": ("轉錄終止子槽位 (EF)", "Terminator Slot (EF)", "置於目標蛋白 CDS 與終止密碼子下游，高效終止原核轉錄。"),
    "AE": ("目的表現載體 (AE pDest)", "Destination Vector (AE pDest)", "接收 AB–BC–CD–DE 完整表現元件之大腸桿菌目的載體（LacZα 藍白篩選）。"),
    "AF": ("目的表現載體 (AF pDest)", "Destination Vector (AF pDest)", "接收 AB–BC–CD–DF/EF 全長表現單元之大腸桿菌目的載體（LacZα 藍白篩選）。"),
}


def enrich_remaining_cloning(part):
    sub = part.get("subcategory")
    name = part["name"]
    low = name.lower()
    sp_zh = dict(part.get("specsZh") or {})
    sp_en = dict(part.get("specsEn") or {})
    oh5, oh3 = part.get("oh5") or "", part.get("oh3") or ""
    oh_str = f"{oh5}–{oh3}" if oh5 and oh3 else "Type IIS BsaI"

    # Build SBOL for any multi-domain E. coli or Yeast module first!
    if sub in ("ecoli_toolkit", "oyc"):
        _build_toolkit_sbol(part)

    # 1. E. coli Protein Expression Toolkit
    if sub == "ecoli_toolkit":
        prefix = name.split("_")[0].upper() if "_" in name else ("AE" if "ae_" in low else ("AF" if "af_" in low else ""))
        slot_zh, slot_en, slot_note = ECOLI_SLOT_DESC.get(prefix, ("E. coli 蛋白表現模組", "E. coli Expression Module", "支援 Type IIS BsaI 一步組裝原核重組蛋白表現載體。"))
        sp_zh.setdefault("Toolkit 槽位", slot_zh)
        sp_en.setdefault("Toolkit Slot", slot_en)
        sp_zh.setdefault("黏性末端", oh_str)
        sp_en.setdefault("Overhangs", oh_str)

        if "pdest" in low:
            part["summaryZh"] = f"E. coli Protein Expression Toolkit 目的表現載體 {name}（{slot_zh}，LacZα 藍白篩選）：以 BsaI 一步接收啟動子、RBS/標籤、目標酵素 CDS 與終止子，快速建構高產量大腸桿菌重組蛋白表現質體！"
            part["summaryEn"] = f"E. coli Protein Expression Toolkit destination vector {name} ({slot_en}, LacZα blue/white screening) for one-pot BsaI assembly of recombinant protein expression plasmids."
            part["usageZh"] = f"將各槽位 L0 元件（如 AB_T7 + BC_BCD2_His_TEVcut + 目標 CDS + EF_T7term）與此載體混合進行 BsaI Golden Gate，於 X-gal 平板挑選白色陽性菌落。"
            part["usageEn"] = "Mix L0 parts (promoter + RBS/tag + target CDS + terminator) with this pDest in a BsaI Golden Gate reaction and pick white colonies on X-gal plates."
        elif part.get("composition"):
            n_dom = len(part["composition"]["components"])
            dom_str = " → ".join(c["name"] for c in part["composition"]["components"])
            part["summaryZh"] = f"E. coli 蛋白表現複合功能模組 {name}（{slot_zh}，內含 {n_dom} 段：{dom_str}）：{slot_note}"
            part["summaryEn"] = f"Multi-domain E. coli expression module {name} ({slot_en}, {n_dom} elements: {dom_str}) for streamlined BsaI protein-expression assembly."
            part["usageZh"] = f"於 BsaI Golden Gate 反應中直接置入 {prefix} 槽位（末端 {oh_str}），一次引入多項轉譯/純化/切割功能。"
            part["usageEn"] = f"Drop into the {prefix} slot ({oh_str}) in BsaI Golden Gate assembly to add all {n_dom} domains in one fragment."
        elif not part.get("specialBadgeZh"):
            if "t7" in low and prefix == "AB":
                part["summaryZh"] = "E. coli Protein Expression Toolkit 專用 T7 強啟動子（AB_T7）：於 BL21(DE3) 受 IPTG 誘導 T7 RNA 聚合酶驅動極高量重組酵素表現。"
                part["summaryEn"] = "Strong T7 promoter (AB_T7) for IPTG-inducible high-yield recombinant protein expression in BL21(DE3)."
                part["usageZh"] = "置於 AB 槽位並搭配 BC/BN1 RBS 模組、目標蛋白 CDS 與 EF_T7term 組裝；表現時須轉形至 BL21(DE3) 菌株。"
                part["usageEn"] = "Assemble in the AB slot with BC/BN1 RBS, target CDS, and EF_T7term; express in BL21(DE3)."
                part["caveatZh"] = "⚠️ T7 啟動子僅於含 DE3 溶原之菌株（如 BL21(DE3)）可表現；一般 DH5α 僅供選殖保存質體。"
                part["caveatEn"] = "⚠️ Requires a DE3 host strain (e.g., BL21(DE3)) for expression; use DH5α for cloning/storage only."
            elif "t7term" in low or prefix == "EF":
                part["summaryZh"] = f"E. coli Protein Expression Toolkit 轉錄終止子模組 {name}（{slot_zh}，末端 {oh_str}）：高效截斷重組蛋白轉錄，防止通讀干擾載體穩定性。"
                part["summaryEn"] = f"E. coli Protein Expression Toolkit terminator module {name} ({slot_en}, {oh_str}) cleanly terminating recombinant protein transcription."
                part["usageZh"] = f"置於 EF 終止子槽位（末端 {oh_str}），搭配 AB 啟動子與目標 CDS 完成表現單元閉環。"
                part["usageEn"] = f"Place in the EF terminator slot ({oh_str}) downstream of the target CDS."
            elif "tev" in low:
                part["summaryZh"] = f"E. coli Protein Expression Toolkit TEV 蛋白酶切位模組 {name}（{slot_zh}，辨識序列 ENLYFQ↓G/S）：純化後加入 TEV 蛋白酶即可高專一性切除融合標籤。"
                part["summaryEn"] = f"TEV protease cleavage module {name} ({slot_en}, motif ENLYFQ↓G/S) for high-specificity tag removal after purification."
                part["usageZh"] = f"置於 {prefix} 槽位銜接純化標籤與目標蛋白，純化後以 TEV 蛋白酶 (BBa_J435001) 於 4°C 過夜切割。"
                part["usageEn"] = f"Place in the {prefix} slot between tag and CDS; cleave overnight at 4°C with TEV protease (BBa_J435001)."
            else:
                part["summaryZh"] = f"E. coli Protein Expression Toolkit 模組 {name}（{slot_zh}，末端 {oh_str}）：{slot_note}"
                part["summaryEn"] = f"E. coli Protein Expression Toolkit part {name} ({slot_en}, overhangs {oh_str}) for modular BsaI protein-expression cloning."
                part["usageZh"] = f"於 BsaI Golden Gate 組裝中置入 {prefix or '對應'} 槽位，搭配 pDest 載體與目標蛋白 CDS 建構表現質體。"
                part["usageEn"] = f"Assemble in the {prefix or 'matching'} slot with a pDest vector and target CDS via BsaI."
        part["specsZh"], part["specsEn"] = sp_zh, sp_en
        return True

    # 2. Asimov Mammalian Cloning Parts
    if sub == "mammalian_asimov":
        if "l1 tu" in low:
            m = re.search(r"tu(\d)", low)
            pos = m.group(1) if m else "1"
            sp_zh.update({"Asimov 層級": f"Level 1 哺乳類 TU 接收載體 (位置 {pos})", "篩選標記": "LacZα 藍白篩選", "組裝酵素": "BsaI (L0→L1) / BsmBI (L1→L2)"})
            sp_en.update({"Asimov Level": f"Level 1 Mammalian TU Acceptor (Pos {pos})", "Dropout": "LacZα blue/white", "Enzymes": "BsaI / BsmBI"})
            part["summaryZh"] = f"Asimov 哺乳動物細胞 Level 1 轉錄單元接收載體（槽位 TU{pos}，LacZα 藍白篩選）：以 BsaI 接收真核啟動子、5'UTR、Kozak-CDS、3'UTR 與 polyA，組裝後可依序進入 L2 多基因載體第 {pos} 位！"
            part["summaryEn"] = f"Asimov mammalian Level 1 TU acceptor (slot TU{pos}, LacZα dropout): assembles promoter + 5'UTR + CDS + 3'UTR + polyA via BsaI for L2 position {pos}."
            part["usageZh"] = f"以 BsaI 一步組裝單一哺乳類轉錄單元（X-gal 挑白菌落），再與其他 TU1–TU4 以 BsmBI 串聯進 L2 2x/3x/4xTU 載體。"
            part["usageEn"] = "Assemble a mammalian TU via BsaI (pick white colonies), then chain TU1–TU4 into L2 acceptors via BsmBI."
        elif "l2 " in low:
            m = re.search(r"(\d)xtu", low)
            n = m.group(1) if m else "2"
            sp_zh.update({"Asimov 層級": f"Level 2 多基因接收載體 ({n} 個 TU)", "篩選標記": "LacZα 藍白篩選", "組裝酵素": "BsmBI (L1→L2)"})
            sp_en.update({"Asimov Level": f"Level 2 Multi-TU Acceptor ({n} TUs)", "Dropout": "LacZα blue/white", "Enzyme": "BsmBI"})
            part["summaryZh"] = f"Asimov 哺乳動物細胞 Level 2 多基因串聯載體（容納 {n} 組完整轉錄單元，LacZα 藍白篩選）：以 BsmBI 一步將 TU1–TU{n} 串聯成單一哺乳類多基因迴路質體。"
            part["summaryEn"] = f"Asimov mammalian Level 2 multi-TU acceptor ({n} TUs, LacZα dropout) chaining TU1–TU{n} via BsmBI into a single mammalian circuit plasmid."
            part["usageZh"] = f"混合對應的 L1 TU1 至 TU{n} 質體進行 BsmBI Golden Gate 組裝，於 HEK293T / CHO 細胞共轉染測試。"
            part["usageEn"] = f"Combine L1 TU1 through TU{n} plasmids in a BsmBI Golden Gate reaction for HEK293T/CHO transfection."
        elif "bgh" in low or "rb glob" in low:
            is_bgh = "bgh" in low
            pname = "bGH polyA (牛生長激素)" if is_bgh else "rBG polyA (兔 β-球蛋白)"
            sp_zh.update({"元件類型": "哺乳類聚腺苷酸化終止訊號 (polyA)", "來源": pname})
            sp_en.update({"Part Type": "Mammalian polyA Terminator", "Source": "bGH polyA" if is_bgh else "Rabbit β-globin polyA"})
            part["summaryZh"] = f"Asimov 哺乳動物細胞高效 polyA 終止訊號 {pname}：提供真核 mRNA 3' 端切割與聚腺苷酸化，穩定 mRNA 壽命並提升蛋白表現量。"
            part["summaryEn"] = f"High-efficiency mammalian polyA signal ({'bovine growth hormone' if is_bgh else 'rabbit β-globin'}) for 3' mRNA stabilization and nuclear export."
            part["usageZh"] = "置於 Asimov Level 1 轉錄單元 3'UTR 下游終止位點；多基因迴路中可交替使用 bGH 與 rb glob 避免重複序列重組。"
            part["usageEn"] = "Place at the 3' terminator slot of Asimov L1 TUs; alternate bGH and rb glob across multi-TU plasmids."
        elif "3utr" in low or "5utr" in low or "5'utr" in low:
            is_5 = "5utr" in low or "5'utr" in low
            sp_zh.update({"元件類型": "哺乳類 5' UTR 轉譯調控區" if is_5 else "哺乳類 3' UTR 惰性穩定區", "宿主": "HEK293 / CHO"})
            sp_en.update({"Part Type": "Mammalian 5' UTR" if is_5 else "Mammalian 3' UTR", "Host": "HEK293 / CHO"})
            utr_zh = "5' UTR 轉譯前導序列" if is_5 else "惰性合成 3' UTR 區段"
            utr_en = "5' UTR leader" if is_5 else "inert synthetic 3' UTR"
            part["summaryZh"] = f"Asimov 哺乳類 {utr_zh}（{name}），用於標準化真核轉錄單元架構並維持穩定 mRNA 轉譯與半衰期。"
            part["summaryEn"] = f"Asimov mammalian {utr_en} ({name}) for standardized eukaryotic TU assembly."
            part["usageZh"] = f"於 Asimov BsaI Level 1 組裝置於 {'啟動子與 CDS 之間' if is_5 else 'CDS 與 polyA 之間'}。"
            part["usageEn"] = f"Assemble via BsaI {'between promoter and CDS' if is_5 else 'between CDS and polyA'} in Asimov L1 TUs."
        elif "scaffold" in low:
            sp_zh.update({"元件類型": "Asimov 預組裝骨架/測試支架", "宿主": "HEK293 / CHO"})
            sp_en.update({"Part Type": "Asimov Pre-Assembled Scaffold", "Host": "HEK293 / CHO"})
            part["summaryZh"] = f"Asimov 哺乳動物預組裝支架載體 {name}：預留標準 Type IIS 接收位點，供快速插入待測哺乳類啟動子、轉錄因子或 3'UTR 進行定量表徵。"
            part["summaryEn"] = f"Asimov mammalian pre-assembled scaffold vector ({name}) for rapid Type IIS insertion and characterization of mammalian parts."
            part["usageZh"] = "將待測目標元件以 Type IIS 選殖入預留插槽，直接轉染 HEK293 / CHO 進行流式細胞儀定量。"
            part["usageEn"] = "Insert target parts via Type IIS into the scaffold slot and transfect HEK293/CHO for cytometry assays."
        part["specsZh"], part["specsEn"] = sp_zh, sp_en
        return True

    # 3. Loop Assembly & Plant Binary Vectors
    if sub == "loop_plant":
        if "alpha" in low or "omega" in low:
            is_alpha = "alpha" in low
            sp_zh.update({"載體類型": "植物農桿菌二元載體 (uLoop Binary Vector)", "組裝層級": "Level 1 Odd (BsaI)" if is_alpha else "Level 2 Even (SapI)", "適用宿主": "植物 / 農桿菌 (Agrobacterium)"})
            sp_en.update({"Vector Type": "Plant Binary Vector (uLoop)", "Level": "Level 1 Odd (BsaI)" if is_alpha else "Level 2 Even (SapI)", "Host": "Plants / Agrobacterium"})
            part["summaryZh"] = f"極簡植物農桿菌轉殖二元載體 {name}（{'Odd 層級，BsaI 組裝' if is_alpha else 'Even 層級，SapI 串聯'}）：含 T-DNA 左右邊界（LB/RB），大幅縮小質體體積以提升農桿菌轉形與植物瞬時/穩定表現效率。"
            part["summaryEn"] = f"Minimal Agrobacterium binary vector {name} ({'Odd/BsaI' if is_alpha else 'Even/SapI'}) with compact backbone and T-DNA borders for high-efficiency plant transformation."
            part["usageZh"] = f"先於大腸桿菌以 {'BsaI' if is_alpha else 'SapI'} 完成 uLoop 組裝，再電穿孔轉形至農桿菌（如 GV3101）進行菸草葉浸潤或擬南芥花浸轉殖。"
            part["usageEn"] = f"Assemble in E. coli via {'BsaI' if is_alpha else 'SapI'}, then electroporate into Agrobacterium (e.g., GV3101) for plant transformation."
        elif "podd" in low:
            m = re.search(r"podd(\d)", low)
            pos = m.group(1) if m else ""
            sp_zh.update({"載體類型": f"Loop Assembly Odd 接收載體 (位置 {pos})", "組裝酵素": "BsaI (接收 L0) / SapI (進入 Even)"})
            sp_en.update({"Vector Type": f"Loop Odd Acceptor (Pos {pos})", "Enzymes": "BsaI (in) / SapI (out)"})
            part["summaryZh"] = f"uLoop Assembly Odd 層級接收載體 {name}（位置 {pos} / 4）：以 BsaI 接收 L0 元件組裝單一轉錄單元，再與其餘 pOdd1–4 以 SapI 一步串聯進入 Even 載體。"
            part["summaryEn"] = f"uLoop Odd-level acceptor vector {name} (position {pos}/4): accepts L0 parts via BsaI and chains with pOdd1–4 into Even vectors via SapI."
            part["usageZh"] = "與 L0 啟動子/CDS/終止子進行 BsaI 組裝，後續以 SapI 遞迴擴充至 4–16 基因多單元迴路。"
            part["usageEn"] = "Assemble L0 parts via BsaI, then recursively chain 4–16 TUs via SapI into Even vectors."
        else:
            color = "LacZα 藍白篩選" if "lacz" in low else "RFP 紅轉白篩選"
            sp_zh.update({"元件類型": "pTi 農桿菌載體 Dropout 卡匣", "篩選方式": color})
            sp_en.update({"Part Type": "pTi Agrobacterium Dropout Cassette", "Screening": "LacZα" if "lacz" in low else "RFP"})
            part["summaryZh"] = f"植物農桿菌 pTi 載體專用負篩選卡匣 {name}（{color}），讓植物二元載體在選殖階段可一眼分辨成功插入目標基因之菌落。"
            part["summaryEn"] = f"Dropout screening cassette ({name}) for Agrobacterium pTi binary vectors enabling visual colony selection."
            part["usageZh"] = "建構客製化植物轉殖載體時置入接收位點作為 Dropout 篩選標記。"
            part["usageEn"] = "Insert into custom plant binary vector cloning sites as a visual dropout marker."
        part["specsZh"], part["specsEn"] = sp_zh, sp_en
        return True

    # 4. pOSIP Chromosomal Integration & Universal Acceptors
    if sub == "integration_biobrick":
        if "posip" in low:
            site_map = {
                "ch": ("HK022 attB", "Chloramphenicol (CmR)"),
                "ko": ("186 attB", "Kanamycin (KanR)"),
                "tt": ("P21 attB", "Tetracycline (TetR)"),
            }
            code = "ch" if "ch" in low else ("ko" if "ko" in low else "tt")
            attb, res = site_map[code]
            has_ccdb = "ccdb" in low
            sp_zh.update({"整合系統": "pOSIP 單步染色體整合 (Clonetegration)", "目標染色體位點": attb, "篩選抗藥性": res, "反篩選": "ccdB 毒性反篩選" if has_ccdb else "標準 MCS"})
            sp_en.update({"System": "pOSIP Clonetegration", "Chromosomal Site": attb, "Resistance": res, "Counter-selection": "ccdB" if has_ccdb else "MCS"})
            part["summaryZh"] = f"pOSIP 大腸桿菌單步染色體整合載體 {name}（目標位點 {attb}、{res}）：內建溫控整合酶（Integrase）與條件式 R6K 起點，轉形大腸桿菌即可一步將基因單拷貝穩定整合至染色體，後續可用 pE-FLP 切除骨架實現無抗藥性殘留！"
            part["summaryEn"] = f"pOSIP one-step E. coli chromosomal integration plasmid {name} (targets {attb}, {res}): integrates single-copy constructs directly into the genome; excise backbone cleanly with pE-FLP."
            part["usageZh"] = f"先於 pir+ 菌株完成選殖並轉形至一般目標大腸桿菌（{res} 平板 30°C 篩選整合株），再轉形 pE-FLP (BBa_J435116) 切除骨架與抗藥性基因。"
            part["usageEn"] = f"Clone in a pir+ host, transform target E. coli on {res} at 30°C for integration, then cure the backbone with pE-FLP."
            part["caveatZh"] = "⚠️ pOSIP 採 R6K 條件起點，擴增載體本身需使用 pir+ 菌株（含 ccdB 版本需同時具 ccdB 抗性）；整合後需以菌落 PCR 確認單拷貝插入。"
            part["caveatEn"] = "⚠️ Uses pir-dependent R6K origin for propagation (ccdB version also requires ccdB-resistant host); verify single-copy integration by colony PCR."
        elif "pe-flp" in low:
            sp_zh.update({"功能": "溫敏型 FLP 重組酶切除質體", "培養溫度": "30°C 維持 / 37–42°C 清除質體", "搭檔系統": "pOSIP 染色體整合"})
            sp_en.update({"Function": "Thermosensitive FLP Excision Plasmid", "Temp": "30°C maintain / 37–42°C cure", "Partner": "pOSIP Integration"})
            part["summaryZh"] = "pE-FLP 溫敏型輔助質體：表現 FLP 重組酶切除 pOSIP 染色體整合後殘留的 FRT 骨架與抗藥性標記，隨後僅需升溫至 37–42°C 即可自動清除 pE-FLP 本身，獲得 100% 無抗藥性標記的工程菌株！"
            part["summaryEn"] = "Thermosensitive helper plasmid expressing FLP recombinase to excise FRT-flanked pOSIP backbones/markers, then self-cured at 37–42°C for markerless genome engineering."
            part["usageZh"] = "轉形至已完成 pOSIP 整合的菌株於 30°C 培養表現 FLP 切除抗藥性標記，再移至 37–42°C 過夜清除 pE-FLP 質體。"
            part["usageEn"] = "Transform into pOSIP integrants at 30°C to excise FRT markers, then shift to 37–42°C overnight to cure pE-FLP."
            part["caveatZh"] = "⚠️ 保存與誘導切除期間務必維持 30°C，超過 37°C 質體即停止複製並自動清除。"
            part["caveatEn"] = "⚠️ Maintain at 30°C during propagation and excision; shifting above 37°C cures the plasmid."
        elif "universal acceptor" in low:
            sp_zh.update({"載體類型": "萬用 Level 0 接收載體", "相容標準": "MoClo / Loop / BioBrick 通用"})
            sp_en.update({"Vector Type": "Universal Level 0 Acceptor", "Compatibility": "MoClo / Loop / BioBrick"})
            part["summaryZh"] = "MoClo / uLoop / BioBrick 三標準萬用 Level 0 接收載體，可將任何來源的基礎元件標準化建庫以跨系統共用。"
            part["summaryEn"] = "Universal Level 0 acceptor vector bridging MoClo, uLoop, and BioBrick RFC 10 standards."
            part["usageZh"] = "用於標準化收錄自訂 L0 基礎元件，後續可無縫銜接 JUMP / uLoop / MoClo Level 1 組裝。"
            part["usageEn"] = "Use to domesticate custom L0 parts for downstream JUMP, uLoop, or MoClo L1 assembly."
        elif "nptii" in low:
            sp_zh.update({"抗藥性基因": "NPTII (新黴素磷酸轉移酶 II)", "篩選抗生素": "Kanamycin / G418 (植物轉殖首選)"})
            sp_en.update({"Resistance Gene": "NPTII (Neomycin Phosphotransferase II)", "Antibiotic": "Kanamycin / G418 (Plants)"})
            part["summaryZh"] = "植物轉殖最經典之卡那黴素抗性標記基因 NPTII，透過磷酸化失活 Kanamycin / G418 以篩選成功轉殖之植物癒傷組織與幼苗。"
            part["summaryEn"] = "Classic plant transformation marker NPTII conferring Kanamycin/G418 resistance via aminoglycoside phosphorylation."
            part["usageZh"] = "於植物二元載體中搭配 Pnos 等植物啟動子作為轉殖株篩選標記。"
            part["usageEn"] = "Pair with a plant promoter (e.g., Pnos) in binary vectors for Kanamycin selection."
        else:
            sp_zh.setdefault("元件類型", "選殖/反轉錄輔助元件")
            sp_en.setdefault("Part Type", "Cloning / RT Auxiliary Part")
        part["specsZh"], part["specsEn"] = sp_zh, sp_en
        return True

    return False


# =====================================================================
# 3. Reporters Differentiation (122 parts)
# =====================================================================
MISSING_FP_SPECS = {
    "irfp720": ("近紅外線 (NIR)", "Near-Infrared (702 / 720 nm)", 702, 720,
                "近紅外線螢光蛋白 iRFP720（Ex 702 / Em 720 nm）：穿透生物組織深度極佳、細胞自體螢光背景趨近於零，適合活體動物成像與多色正交光譜擴充！",
                "Near-infrared fluorescent protein iRFP720 (Ex 702 / Em 720 nm) with deep tissue penetration and near-zero autofluorescence.",
                "⚠️ iRFP720 需結合膽綠素（Biliverdin IXα）生色團才會發光！於大腸桿菌或酵母表現時必須共表現血基質加氧酶 Ho1 或於培養基額外添加 Biliverdin。",
                "⚠️ Requires biliverdin IXα chromophore to fluoresce—co-express heme oxygenase (Ho1) or supplement biliverdin in bacteria/yeast."),
    "tagbfp": ("藍色螢光", "Blue (402 / 457 nm)", 402, 457,
               "高亮度單體藍色螢光蛋白 TagBFP v2（Ex 402 / Em 457 nm），成熟快速且與 GFP/YFP/RFP 光譜分離度極佳，為哺乳類與原核多色流式首選藍光報導子。",
               "Bright monomeric blue fluorescent protein TagBFP v2 (Ex 402 / Em 457 nm), spectrally orthogonal to GFP/YFP/RFP.", "", ""),
    "efascfp": ("青色螢光", "Cyan (433 / 475 nm)", 433, 475,
                "開放授權青色螢光蛋白 efasCFP（Ex ~433 / Em ~475 nm），適合與黃/紅螢光蛋白組成三色或多色流式分析。",
                "Open-source cyan fluorescent protein efasCFP (Ex ~433 / Em ~475 nm) for multi-color flow cytometry.", "", ""),
    "aacugfp1": ("綠色螢光", "Green (488 / 509 nm)", 488, 509,
                 "開放授權綠色螢光蛋白 aacuGFP1（源自管水母，Ex ~488 / Em ~509 nm），免專利限制且亮度穩定，適合日常基因迴路定量。",
                 "Open-source green fluorescent protein aacuGFP1 (Ex ~488 / Em ~509 nm) for freedom-to-operate circuit quantification.", "", ""),
    "aacugfp2": ("綠色螢光", "Green (488 / 509 nm)", 488, 509,
                 "開放授權綠色螢光蛋白變體 aacuGFP2，具高光穩定性與良好原核可溶性表現。",
                 "Open-source green fluorescent protein variant aacuGFP2 with strong photostability and soluble expression.", "", ""),
    "sarcgfp": ("綠色螢光", "Green (488 / 510 nm)", 488, 510,
                "開放授權綠色螢光蛋白 sarcGFP（源自肉質軟珊瑚），適合作為免專利綠光報導基因或與 sfGFP 平行對照。",
                "Open-source green fluorescent protein sarcGFP (from Sarcophyton) for patent-free green fluorescence assays.", "", ""),
}


def enrich_reporters(part):
    sub = part.get("subcategory")
    name = part["name"]
    low = name.lower()
    sp_zh = dict(part.get("specsZh") or {})
    sp_en = dict(part.get("specsEn") or {})

    # Fill missing FP specs first
    for k, (col_zh, col_en, ex, em, s_zh, s_en, c_zh, c_en) in MISSING_FP_SPECS.items():
        if k in low and not sp_zh:
            sp_zh.update({"螢光色系": col_zh, "激發 / 放射波長": f"Ex {ex} nm / Em {em} nm"})
            sp_en.update({"Color": col_en, "Ex / Em": f"{ex} / {em} nm"})
            part["ex"], part["em"] = ex, em
            part["summaryZh"], part["summaryEn"] = s_zh, s_en
            if c_zh:
                part["caveatZh"], part["caveatEn"] = c_zh, c_en
            break
    if not sp_zh:
        sp_zh.update({"報導類型": "綠色螢光蛋白 (GFP)", "標準波長": "Ex ~488 / Em ~510 nm"})
        sp_en.update({"Reporter Type": "Green Fluorescent Protein", "Ex / Em": "~488 / 510 nm"})

    # Differentiate identical sfGFP/fuGFP variants by host/slot/fusion role
    if "fugfp" in low and not part.get("composition"):
        if low.startswith("bc_") or low.startswith("n1c_"):
            part["summaryZh"] = f"N 端融合專用超摺疊綠色螢光蛋白（{name}）：置於目標蛋白 N 端即時回報可溶性表現量與助溶效果。"
            part["summaryEn"] = f"N-terminal fusion-optimized superfolder GFP ({name}) reporting soluble expression and aiding folding."
        elif low.startswith("df_") or low.startswith("dt"):
            part["summaryZh"] = f"C 端融合專用超摺疊綠色螢光蛋白（{name}）：接於目標蛋白 C 端作為摺疊品質感測器（只有上游目標蛋白正確摺疊時 C 端 fuGFP 才會發亮！）。"
            part["summaryEn"] = f"C-terminal fusion-optimized superfolder GFP ({name}) acting as a folding reporter (fluoresces strongly only when upstream fusion partner folds properly)."
    elif "y" in low[:4] and "sfgfp" in low or "yeast" in (part.get("collection") or "").lower() and "gfp" in low:
        sp_zh.setdefault("密碼子最佳化", "酵母 (S. cerevisiae / P. pastoris)")
        sp_en.setdefault("Codon Optimization", "Yeast")

    # Replace single generic usageZh across all 122 reporters with class-specific actionable guidance!
    if sub == "reporter_fp":
        ex, em = part.get("ex"), part.get("em")
        wl_str = f"（Ex {ex} nm / Em {em} nm）" if ex and em else ""
        if "yeast" in (part.get("hostEn") or "").lower():
            part["usageZh"] = f"於酵母菌中以盤式測讀儀或流式細胞儀定量{wl_str}；多色實驗請避開激發/放射光譜重疊通道並搭配空白株扣除自體螢光。"
            part["usageEn"] = f"Quantify in yeast via plate reader or flow cytometry {wl_str}; subtract blank-strain autofluorescence and avoid spectral overlap."
        elif "mammalian" in (part.get("hostEn") or "").lower():
            part["usageZh"] = f"於 HEK293 / CHO 細胞轉染 24–48 小時後以流式細胞儀或螢光顯微鏡定量{wl_str}，建議搭配不同色系內參質體校正轉染效率。"
            part["usageEn"] = f"Assay 24–48 h post-transfection in HEK293/CHO by flow cytometry or microscopy {wl_str}, co-transfecting an orthogonal color reference."
        else:
            part["usageZh"] = f"搭配組成型或誘導型啟動子組裝於標準載體，以盤式測讀儀或流式細胞儀量測螢光{wl_str}並以 OD600 歸一化（Fluorescence/OD600）。"
            part["usageEn"] = f"Express from a constitutive or inducible promoter; measure fluorescence {wl_str} normalized by OD600 on a plate reader or cytometer."
    elif sub == "reporter_cp":
        part["usageZh"] = "免任何激發光源或螢光儀器，自然光下肉眼即可辨色！建議搭配強啟動子（如 J23100）並於 30–37°C 培養 24–48 小時讓色澤蛋白充分熟成顯色。"
        part["usageEn"] = "Instrument-free naked-eye readout! Express from a strong promoter (e.g., J23100) and incubate 24–48 h at 30–37°C for full chromophore maturation."
        part.setdefault("caveatZh", "💡 色澤蛋白成熟速度較 GFP 慢且需高表現量才明顯，建議使用高拷貝載體並延長培養時間至 24–48 小時觀察菌落呈色。")
        part.setdefault("caveatEn", "💡 Chromoproteins mature slower than GFP and require high expression; use high-copy backbones and incubate 24–48 h for vivid colonies.")
    elif sub == "reporter_dual":
        part["usageZh"] = "同時兼具自然光目視辨色與儀器螢光定量雙重優勢：平板挑菌時肉眼直接篩選，液體培養時以螢光測讀儀精準定量！"
        part["usageEn"] = "Dual visual + quantitative readout: screen colonies by naked eye on agar plates and quantify fluorescence accurately in liquid culture."
    elif sub == "reporter_luc":
        part["usageZh"] = "生物冷光免激發光、背景訊號近乎零（動態範圍遠勝螢光蛋白）！量測前須加入對應受質（螢火蟲系加 D-Luciferin；海洋系 NanoLuc/Renilla 加 Furimazine/Coelenterazine），於冷光測讀儀讀取 RLU。"
        part["usageEn"] = "Zero-excitation bioluminescence with ultra-low background! Add cognate substrate (D-luciferin for beetle; furimazine/coelenterazine for marine/NanoLuc) and read RLU on a luminometer."
        part.setdefault("caveatZh", "⚠️ 冷光酵素反應需要氧氣與對應冷光受質（Luciferin / Coelenterazine），受質易氧化請避光分裝冷凍保存。")
        part.setdefault("caveatEn", "⚠️ Requires oxygen and cognate luciferin/coelenterazine substrate; store substrates aliquoted at -20°C protected from light.")
    elif sub == "reporter_chromo_enz":
        part["usageZh"] = "透過酵素催化放大訊號：於培養基或反應液加入對應呈色受質（LacZ 加 X-gal/ONPG；GUS 加 X-Gluc；鹼性磷酸酶加 pNPP/BCIP）即可產生高靈敏度肉眼/比色訊號。"
        part["usageEn"] = "Enzymatic signal amplification: add cognate chromogenic substrate (X-gal/ONPG for LacZ, X-Gluc for GUS, pNPP/BCIP for AP) for sensitive colorimetric readout."

    part["specsZh"], part["specsEn"] = sp_zh, sp_en
    return True


# =====================================================================
# 4. Regulatory, Inducible, QS & Other Remaining Gaps
# =====================================================================
REG_EXTRA = {
    "ab_pp-paox1": ("Pichia pastoris 甲醇誘導極強啟動子", "P. pastoris methanol-inducible promoter", "⚠️ 需先耗盡甘油再以 0.5–1% 甲醇誘導。", "⚠️ Deplete glycerol before inducing with 0.5–1% methanol."),
    "ab_pp-pgap": ("Pichia pastoris 組成型強啟動子 (免甲醇)", "P. pastoris constitutive strong promoter", "", ""),
    "sc-phis3": ("S. cerevisiae 中弱強度管家啟動子", "S. cerevisiae medium-weak promoter", "", ""),
    "sc-pste5": ("S. cerevisiae 訊息素路徑啟動子", "S. cerevisiae pheromone pathway promoter", "", ""),
    "sc-ptrp1": ("S. cerevisiae 弱強度管家啟動子", "S. cerevisiae weak housekeeping promoter", "", ""),
    "sc-pura3": ("S. cerevisiae 中弱強度管家啟動子", "S. cerevisiae medium-weak promoter", "", ""),
    "lhb1b2": ("擬南芥葉綠素結合蛋白光誘導葉片強啟動子", "Arabidopsis light-inducible leaf promoter", "", ""),
    "mas_pro": ("農桿菌甘露鹼合成酶植物組成型強啟動子", "Agrobacterium mannopine synthase plant promoter", "", ""),
    "pdf1_2": ("擬南芥茉莉酸 / 病原菌防禦誘導啟動子", "Arabidopsis jasmonate/defense-inducible promoter", "", ""),
    "atu6": ("擬南芥 RNA Pol III 啟動子（專用於植物 CRISPR sgRNA 轉錄！）", "Arabidopsis RNA Pol III promoter (for plant CRISPR sgRNA!)",
             "⚠️ AtU6 為 RNA Pol III 啟動子，專用於轉錄無 5'-Cap 之短非編碼 RNA（如 CRISPR sgRNA），不可用來表現蛋白質 CDS！",
             "⚠️ RNA Pol III promoter strictly for short non-coding RNAs (e.g., CRISPR sgRNAs)—do NOT use for protein-coding genes!"),
    "peps": ("枯草桿菌胞外多醣操作子啟動子 (生物膜相關)", "B. subtilis eps operon promoter", "", ""),
    "phag": ("枯草桿菌鞭毛蛋白 σD 依賴型極強啟動子", "B. subtilis flagellin σD-dependent strong promoter", "", ""),
    "pveg": ("枯草桿菌經典 σA 依賴型組成型強啟動子", "B. subtilis classic σA strong constitutive promoter", "", ""),
    "plepa": ("枯草桿菌中強度組成型啟動子 (lepA)", "B. subtilis medium constitutive promoter (lepA)", "", ""),
    "pliag": ("枯草桿菌低至中強度組成型啟動子 (適合膜蛋白/光受體)", "B. subtilis low-medium constitutive promoter (ideal for membrane sensors)", "", ""),
    "psspb": ("枯草桿菌產孢特異性啟動子 (σG 依賴，僅於產孢期開啟)", "B. subtilis sporulation-specific σG promoter", "", ""),
    "ptagc": ("枯草桿菌磷壁酸基因中強度啟動子＋RBS", "B. subtilis moderate teichoic-acid promoter + RBS", "", ""),
    "3p promoter": ("枯草桿菌三聯強化啟動子模組", "B. subtilis triple-stacked strong promoter", "", ""),
    "pet_rbs": ("枯草桿菌/大腸桿菌高強度 pET 來源 RBS", "High-strength pET-derived RBS", "", ""),
    "tm_rbs2": ("SubtiToolKit 合成梯度中強度 RBS (TM_RBS2)", "SubtiToolKit graded medium RBS (TM_RBS2)", "", ""),
    "tm_rbs4": ("SubtiToolKit 合成梯度高強度 RBS (TM_RBS4)", "SubtiToolKit graded strong RBS (TM_RBS4)", "", ""),
    "rbs0": ("枯草桿菌 EcoFlex 標準基準 RBS (RBS0)", "B. subtilis EcoFlex standard baseline RBS (RBS0)", "", ""),
    "rbs2": ("枯草桿菌 EcoFlex 梯度調控 RBS (RBS2)", "B. subtilis EcoFlex graded RBS (RBS2)", "", ""),
    "eck9600": ("Chen et al. 高效率合成大腸桿菌終止子 (ECK120029600)", "High-efficiency synthetic E. coli terminator (ECK120029600)", "", ""),
}


def enrich_regulatory_and_misc(part):
    cat = part.get("category")
    sub = part.get("subcategory")
    name = part["name"]
    low = name.lower()
    sp_zh = dict(part.get("specsZh") or {})
    sp_en = dict(part.get("specsEn") or {})

    # Fix BBa_J428385 (pJUMP18-Uac) misclassified into qs!
    if part["id"] == "BBa_J428385":
        part["category"] = "cloning"
        part["subcategory"] = "jump"
        part["isVector"] = True
        part["cloningRole"] = "vector"
        part["resistance"] = "Ampicillin"
        part["origin"] = "pUC (High)"
        part["cutEnzyme"] = "BsmBI / BsaI (Universal L0)"
        part["summaryZh"] = "pJUMP18-Uac Level 0 萬用標準元件接收載體（AmpR、pUC 高拷貝）：用於快速建構與擴增任意 Level 0 基礎元件並無縫進入 JUMP Level 1/2 組裝。"
        part["summaryEn"] = "pJUMP18-Uac Level 0 Universal Acceptor vector (AmpR, pUC high-copy) for domesticating L0 parts into JUMP L1/L2 assembly."
        part["usageZh"] = "將自訂 L0 元件選殖入此高拷貝載體保存備料，後續與 KanR Level 1 載體進行 BsaI 一步組裝。"
        part["usageEn"] = "Domesticate custom L0 parts here for high-yield storage and downstream BsaI L0→L1 JUMP assembly."
        part["specsZh"] = {"JUMP 層級": "Level 0 萬用接收載體 (Uac)", "複製起點": "pUC (超高拷貝)", "篩選抗藥性": "Ampicillin (AmpR)"}
        part["specsEn"] = {"JUMP Level": "Level 0 Universal Acceptor (Uac)", "Origin": "pUC (Ultra-high)", "Resistance": "Ampicillin (AmpR)"}
        return True

    if cat == "regulatory":
        for k, (d_zh, d_en, c_zh, c_en) in REG_EXTRA.items():
            if k in low:
                if not sp_zh:
                    sp_zh["調控特性"] = d_zh
                    sp_en["Regulatory Profile"] = d_en
                if len(part["summaryZh"]) < 55 or "組成型/組織特異性啟動子" in part["summaryZh"] or "核糖體結合位點" in part["summaryZh"] or "轉錄終止子 (" in part["summaryZh"]:
                    part["summaryZh"] = f"{name}：{d_zh}。"
                    part["summaryEn"] = f"{name}: {d_en}."
                if c_zh:
                    part["caveatZh"], part["caveatEn"] = c_zh, c_en
                break
        if not sp_zh:
            if sub == "promoter_constitutive":
                sp_zh["元件角色"], sp_en["Role"] = "組成型/組織特異性啟動子", "Constitutive / Tissue Promoter"
            elif sub == "rbs":
                sp_zh["元件角色"], sp_en["Role"] = "核糖體結合位點 (RBS)", "Ribosome Binding Site (RBS)"
            else:
                sp_zh["元件角色"], sp_en["Role"] = "轉錄終止子", "Transcriptional Terminator"
        # Add helpful insulation caveat for classic monocistronic RBSs
        if sub == "rbs" and any(k in low for k in ("b0034", "b0032", "b0030", "b0031", "b0033")) and "riboj" not in low and "bcd" not in low:
            part.setdefault("caveatZh", "💡 單順反子 RBS 轉譯強度易受上游啟動子與下游 CDS 前 30 bp 二級結構干擾；若需高度可預測表現，建議上游加裝 RiboJ 或改用雙順反子 BCD2 / EEBD。")
            part.setdefault("caveatEn", "💡 Monocistronic RBS strength varies with 5' UTR/CDS context; add RiboJ upstream or switch to bicistronic BCD2/EEBD for predictable expression.")
        part["specsZh"], part["specsEn"] = sp_zh, sp_en
        return True

    if cat == "inducible" and not sp_zh:
        is_prom = "promoter" in low or low.startswith("p")
        tf = "McbR" if "mcbr" in low else ("TarA" if "tara" in low else "Orf2")
        sp_zh.update({"調控家族": "正交轉錄抑制系統 (Cello / TetR 家族)", "角色": f"{tf} 對應被抑制啟動子" if is_prom else f"{tf} 正交轉錄抑制蛋白"})
        sp_en.update({"Family": "Orthogonal Repressor System (Cello)", "Role": f"{tf}-repressed promoter" if is_prom else f"{tf} orthogonal repressor"})
        part["summaryZh"] = f"正交基因邏輯閘元件 {name}（{tf} 系統）：{'受對應抑制蛋白 ' + tf + ' 專一結合關閉，可建構多層級 NOT / NOR 邏輯閘' if is_prom else '專一結合對應啟動子 p' + tf + ' 抑制轉錄，與其餘 TetR 家族正交不串擾'}。"
        part["summaryEn"] = f"Orthogonal logic-gate part {name} ({tf} system) for multi-layer NOT/NOR genetic circuits."
        part["specsZh"], part["specsEn"] = sp_zh, sp_en
        return True

    if cat == "other" and not sp_zh:
        if "ccda" in low:
            tag = "Myc" if "myc" in low else "6×His"
            sp_zh.update({"蛋白功能": "CcdB 專一性抗毒素 (CcdA)", "融合標籤": tag, "來源": "GEMS-Taiwan 2022 自殺開關"})
            sp_en.update({"Function": "CcdB Antitoxin (CcdA)", "Tag": tag, "Source": "GEMS-Taiwan 2022 Kill Switch"})
        elif "ccdb" in low:
            tag = "Myc" if "myc" in low else "6×His"
            sp_zh.update({"蛋白功能": "DNA 旋轉酶 GyrA 致死毒素 (CcdB)", "融合標籤": tag, "來源": "GEMS-Taiwan 2022 自殺開關"})
            sp_en.update({"Function": "DNA Gyrase Toxin (CcdB)", "Tag": tag, "Source": "GEMS-Taiwan 2022 Kill Switch"})
            part["caveatZh"] = "⚠️ CcdB 對一般大腸桿菌具致死毒性，保存與選殖須使用 ccdB 抗性菌株（如 DB3.1）或共表現 CcdA 抗毒素！"
            part["caveatEn"] = "⚠️ Lethal to standard E. coli—propagate in a ccdB-resistant host (e.g., DB3.1) or co-express CcdA!"
        elif "metj" in low and "binding" in low:
            sp_zh.update({"元件類型": "MetJ 抑制蛋白操縱位點 (metbox)", "來源": "GEMS-Taiwan 2023 生物膜調控"})
            sp_en.update({"Part Type": "MetJ Operator Site (metbox)", "Source": "GEMS-Taiwan 2023 Biofilm"})
        elif "metj" in low:
            sp_zh.update({"蛋白功能": "甲硫胺酸轉錄抑制蛋白 (MetJ)", "作用靶點": "metbox (BBa_K4852005)"})
            sp_en.update({"Function": "MetJ Transcriptional Repressor", "Target": "metbox (BBa_K4852005)"})
        elif "eebd" in low:
            sp_zh.update({"元件類型": "雙順反子絕緣 RBS (EEBD-RBS0)", "適用宿主": "B. subtilis (ReLEAF 2026)"})
            sp_en.update({"Part Type": "Bicistronic Insulated RBS (EEBD-RBS0)", "Host": "B. subtilis (ReLEAF 2026)"})
        elif any(k in low for k in ("plant", "ocs", "pnos", "camv35s", "rbcs", "cmv1", "tmv")):
            ptype = "植物轉錄終止子 / 3' UTR" if any(k in low for k in ("ocs", "3u", "threeutr")) else ("植物組成型啟動子" if "pnos" in low else "植物轉譯強化 5' UTR")
            ptype_en = "Plant Terminator / 3' UTR" if "終止" in ptype else ("Plant Constitutive Promoter" if "啟動" in ptype else "Plant Translational Enhancer 5' UTR")
            sp_zh.update({"適用宿主": "植物 (Arabidopsis / Tobacco)", "元件類型": ptype})
            sp_en.update({"Host": "Plants (Arabidopsis / Tobacco)", "Part Type": ptype_en})
            part["summaryZh"] = f"植物表現模組化元件 {name}（{ptype}）：用於強化植物細胞 mRNA 穩定性或轉譯效率（相容 Phytobrick / Loop 植物組裝）。"
            part["summaryEn"] = f"Plant modular expression part {name} ({ptype}) enhancing plant mRNA stability or translation in Phytobrick/Loop assemblies."
        else:
            sp_zh["元件角色"], sp_en["Role"] = part.get("role") or "輔助元件", part.get("role") or "Auxiliary Part"
        part["specsZh"], part["specsEn"] = sp_zh, sp_en
        return True

    return False


def apply_catalog_enrichment(part):
    cat = part.get("category")
    if cat == "cloning":
        return enrich_remaining_cloning(part)
    if cat == "reporters":
        return enrich_reporters(part)
    if cat in ("regulatory", "inducible", "qs", "other"):
        return enrich_regulatory_and_misc(part)
    return False
