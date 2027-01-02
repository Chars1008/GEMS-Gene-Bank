# -*- coding: utf-8 -*-
"""
Vector & Modular Toolkit Differentiation Engine for GEMS Gene Bank.
Provides tailored, non-templated bilingual descriptions, usage instructions,
complete technical specs, and practical lab caveats for:
  1. JUMP System (42 SEVA/Type IIS vectors)
  2. SubtiToolKit / STK (60 B. subtilis EcoFlex vectors, spacers, homology arms, secretion tags)
  3. Open Yeast Collection / OYC (171 S. cerevisiae & P. pastoris MoClo parts & vectors)
"""

import re

# =====================================================================
# 1. JUMP Vector Differentiation (SEVA Standard)
# =====================================================================
JUMP_ORI_INFO = {
    "1": ("R6K", "條件式 (pir+)", "Conditional (pir+)",
          "僅能於表達 pir 基因的菌株（如 PIR1、S17-1 λpir）中複製，在一般大腸桿菌為自殺載體，專用於染色體同源整合。",
          "Replicates only in pir+ host strains (e.g., PIR1, S17-1 λpir); acts as a suicide vector for chromosomal integration in standard E. coli.",
          "⚠️ 必須使用 pir+ 菌株保存與擴增此質體，轉形進一般 DH5α 無法複製！",
          "⚠️ Must be propagated in a pir+ strain; will not replicate in standard DH5α."),
    "2": ("RK2 (IncP)", "低拷貝 (~5–7)", "Low (~5–7)",
          "廣宿主域（Broad-host-range）低拷貝複製起點，可跨革蘭氏陰性菌（如 Pseudomonas、Cupriavidus、E. coli）穩定複製。",
          "Broad-host-range IncP low-copy origin replicating stably across diverse Gram-negative bacteria.",
          "💡 低拷貝且跨菌種相容，適合將大腸桿菌組裝好的迴路直接轉移至非模式革蘭氏陰性菌測試。",
          "💡 Low-copy broad-host-range; ideal for transferring circuits built in E. coli into non-model Gram-negative hosts."),
    "3": ("pBBR1", "中拷貝 (~15–30)", "Medium (~15–30)",
          "廣宿主域中拷貝複製起點，與 ColE1/p15A/IncP 等多種常見起點相容，廣泛用於大腸桿菌、假單胞菌與根瘤菌。",
          "Broad-host-range medium-copy origin compatible with ColE1, p15A, and IncP plasmids across E. coli, Pseudomonas, and Rhizobia.",
          "", ""),
    "4": ("pRO1600 / ColE1", "高拷貝", "High",
          "大腸桿菌（ColE1）與假單胞菌（pRO1600）雙宿主穿梭高拷貝複製起點，兩菌種皆可獲得高質體產量。",
          "Dual-origin E. coli (ColE1) – Pseudomonas (pRO1600) high-copy shuttle vector for high plasmid yield in both hosts.",
          "", ""),
    "5": ("RSF1010 (IncQ)", "低拷貝 (~10–12)", "Low (~10–12)",
          "極廣宿主域 IncQ 複製起點，可經接合作用（Conjugation）轉移至多數革蘭氏陰性菌甚至藍綠菌。",
          "Ultra-broad-host-range IncQ mobilizable origin functioning across Gram-negative bacteria and cyanobacteria.",
          "", ""),
    "6": ("p15A", "中低拷貝 (~10–15)", "Medium-Low (~10–15)",
          "與 ColE1 / pUC / pBR322 完全相容之中低拷貝複製起點，為雙質體共轉形實驗首選，可有效降低代謝負擔。",
          "Medium-low copy origin fully compatible with ColE1/pUC backbones—ideal for dual-plasmid co-transformation and reduced burden.",
          "💡 可與 pUC / pBR322 載體安全共轉形於同一大腸桿菌中（搭配不同抗藥性）。",
          "💡 Compatible for co-transformation with pUC/pBR322 plasmids carrying a different antibiotic marker."),
    "7ts": ("pSC101ts (溫敏型)", "極低拷貝 (~5)", "Very Low (~5)",
            "溫度敏感型極低拷貝起點：30°C 穩定複製、升溫至 37–42°C 即停止複製並自動清除質體，專為無痕基因編輯與溫控質體移除設計。",
            "Thermosensitive very-low-copy origin: replicates at 30°C and is cured at 37–42°C—ideal for markerless genome editing and transient expression.",
            "⚠️ 培養與篩選時務必維持 30°C；若於 37°C 培養質體將會遺失！",
            "⚠️ Always culture at 30°C to maintain plasmid; shifting to 37–42°C cures the plasmid."),
    "7": ("pSC101", "極低拷貝 (~5)", "Very Low (~5)",
          "極低拷貝且具主動分配系統（par）之高穩定起點，特別適合表現毒性蛋白、抑制子或要求極低漏表現的基因迴路。",
          "Very-low-copy (~5/cell) high-stability origin ideal for toxic proteins, repressors, and tight low-leak genetic circuits.",
          "💡 抽質體時產量較 pUC 低，建議加大菌液培養體積以確保足夠 DNA 濃度。",
          "💡 Lower miniprep yield than pUC; scale up culture volume when preparing DNA."),
    "8": ("pUC", "超高拷貝 (~500)", "Ultra-High (~500)",
          "超高拷貝複製起點，質體抽取產量極高，適合大量備料、體外轉錄模板製備與高強度蛋白表現。",
          "Ultra-high-copy (~500/cell) origin delivering maximum miniprep yield for DNA stocks and high-level expression.",
          "⚠️ 超高拷貝數可能放大毒性基因或強表現裝置的代謝負擔，若菌株生長緩慢請改選 p15A (pJUMP26/46) 或 pSC101 (pJUMP27/47)。",
          "⚠️ Ultra-high copy number can amplify metabolic burden; switch to p15A (pJUMP26/46) or pSC101 (pJUMP27/47) for toxic constructs."),
    "9": ("pBR322 / ROP", "中拷貝 (~15–20)", "Medium (~15–20)",
          "JUMP 系統標準預設中拷貝起點（帶 ROP 調控），在質體產量、表現穩定度與細胞負擔之間取得最佳平衡。",
          "Default JUMP medium-copy origin (pBR322 with ROP), balancing plasmid yield, stability, and low cellular burden.",
          "", ""),
}

JUMP_RES_MAP = {
    "1": ("Ampicillin", "AmpR"),
    "2": ("Kanamycin", "KanR"),
    "3": ("Chloramphenicol", "CmR"),
    "4": ("Spectinomycin", "SpecR"),
}

JUMP_SLOT_DESC = {
    "1A": ("Level 1 位置 1（TU1）", "Level 1 Position 1 (TU1)", "BsaI 接收 L0 元件 (GGAG–CGCT)，組裝後帶 BsmBI 末端 GGAG–AATG 對應 L2 第一槽位。", "Accepts L0 parts via BsaI (GGAG–CGCT); outputs BsmBI GGAG–AATG for L2 slot 1."),
    "1B": ("Level 1 位置 2（TU2）", "Level 1 Position 2 (TU2)", "BsaI 接收 L0 元件，組裝後帶 BsmBI 末端 AATG–AGCC 串接於 1A 下游（第二槽位）。", "Accepts L0 parts via BsaI; outputs BsmBI AATG–AGCC for L2 slot 2."),
    "1C": ("Level 1 位置 3（TU3）", "Level 1 Position 3 (TU3)", "BsaI 接收 L0 元件，組裝後帶 BsmBI 末端 AGCC–TTCG 串接於 1B 下游（第三槽位）。", "Accepts L0 parts via BsaI; outputs BsmBI AGCC–TTCG for L2 slot 3."),
    "1D": ("Level 1 位置 4（終端 / 4-TU 結尾）", "Level 1 Position 4 (4-TU End)", "BsaI 接收 L0 元件，組裝後帶 BsmBI 末端 TTCG–CGCT（直接閉合 4-TU 迴路尾端）。", "Accepts L0 parts via BsaI; outputs BsmBI TTCG–CGCT to close a 4-TU Level 2 assembly."),
    "1D'": ("Level 1 位置 4'（5-TU 串接用）", "Level 1 Position 4' (5-TU Bridge)", "BsaI 接收 L0 元件，帶 BsmBI 末端 TTCG–GCTT，專用於需再接第五槽位 1E 的 5-TU 組裝！", "Accepts L0 parts via BsaI; outputs BsmBI TTCG–GCTT to bridge into slot 1E in 5-TU assemblies."),
    "1E": ("Level 1 位置 5（5-TU 結尾）", "Level 1 Position 5 (5-TU End)", "BsaI 接收 L0 元件，帶 BsmBI 末端 GCTT–CGCT，搭配 1D' 閉合 5 轉錄單元串聯迴路。", "Accepts L0 parts via BsaI; outputs BsmBI GCTT–CGCT paired with 1D' to close 5-TU chains."),
    "2A": ("Level 2 位置 1（多基因接收載體）", "Level 2 Position 1 (Multi-TU Acceptor)", "以 BsmBI 一步串聯 1A–1D(或1E) 多個 Level 1 轉錄單元，並可進一步進入 Level 3 位置 A。", "Assembles L1 TUs (1A–1D/1E) via BsmBI; positioned for L3 slot A."),
    "2B": ("Level 2 位置 2（B 模組多基因載體）", "Level 2 Position 2 (B-Module Acceptor)", "以 BsmBI 組裝多基因模組，供進入 Level 3 串聯第二段多基因群組。", "Assembles multi-TU B-module via BsmBI for Level 3 slot B."),
    "2C": ("Level 2 位置 3（C 模組多基因載體）", "Level 2 Position 3 (C-Module Acceptor)", "以 BsmBI 組裝多基因模組，供進入 Level 3 串聯第三段多基因群組。", "Assembles multi-TU C-module via BsmBI for Level 3 slot C."),
    "2D": ("Level 2 位置 4（D 模組結尾）", "Level 2 Position 4 (D-Module End)", "以 BsmBI 組裝多基因模組，用於閉合 4 組 Level 2 串聯之 Level 3 大型迴路。", "Assembles multi-TU D-module via BsmBI to close a 4-module Level 3 circuit."),
    "2D'": ("Level 2 位置 4'（5 模組串接用）", "Level 2 Position 4' (5-Module Bridge)", "以 BsmBI 組裝多基因模組，專用於銜接 2E 構成 5 模組 Level 3 超大型迴路。", "Assembles multi-TU D'-module via BsmBI to bridge into 2E for 5-module L3 assemblies."),
    "2E": ("Level 2 位置 5（5 模組結尾）", "Level 2 Position 5 (5-Module End)", "以 BsmBI 組裝多基因模組，搭配 2D' 完成 5 模組 Level 3 串聯。", "Assembles multi-TU E-module via BsmBI paired with 2D' to close 5-module L3 chains."),
}


def enrich_jump(part):
    name = part["name"]
    low = name.lower()
    sp_zh = dict(part.get("specsZh") or {})
    sp_en = dict(part.get("specsEn") or {})
    caveat_zh, caveat_en = "", ""

    # Case 1: Loop pOdd-1..4 based on pJUMP26
    m_odd = re.search(r"podd-(\d)", low)
    if m_odd:
        pos = m_odd.group(1)
        ori_name, cp_zh, cp_en, ori_zh, ori_en, cav_zh, cav_en = JUMP_ORI_INFO["6"]
        part["origin"] = part.get("origin") or "p15A"
        part["copyNumber"] = part.get("copyNumber") or "medium"
        part["resistance"] = part.get("resistance") or "Kanamycin"
        part["cutEnzyme"] = "BsaI (Odd) / SapI (Even)"
        sp_zh.update({"載體層級": f"Loop Odd 槽位 {pos}", "複製起點": f"{ori_name} ({cp_zh})", "篩選抗藥性": "Kanamycin"})
        sp_en.update({"Vector Level": f"Loop Odd Slot {pos}", "Origin": f"{ori_name} ({cp_en})", "Resistance": "Kanamycin"})
        part["summaryZh"] = f"基於 pJUMP26 (p15A 中低拷貝、KanR) 打造的 Loop Assembly Odd 接收載體（位置 {pos} / 4）。以 BsaI 接收 L0 元件組裝為 Odd-level 轉錄單元，再與其餘 Odd-1~4 以 SapI 遞迴串聯入 Even 載體。"
        part["summaryEn"] = f"pJUMP26-based (p15A medium-low copy, KanR) Loop Assembly Odd acceptor (position {pos}/4). Assembles L0 parts via BsaI and chains with Odd-1..4 into Even vectors via SapI."
        part["usageZh"] = f"將 L0 Promoter/RBS/CDS/Terminator 以 BsaI 組裝至此 Odd-{pos} 載體，完成後再與 Odd-1~4 共同以 SapI 組裝進 pEven 載體實現遞迴擴充。"
        part["usageEn"] = f"Assemble L0 parts into this Odd-{pos} acceptor using BsaI, then combine Odd-1..4 into a pEven vector using SapI."
        part["specsZh"], part["specsEn"] = sp_zh, sp_en
        if cav_zh:
            part["caveatZh"], part["caveatEn"] = cav_zh, cav_en
        return True

    # Case 2: pJUMP19 Level 0 specialized vectors (min2, Pac, Tac)
    if "pjump19" in low:
        part["origin"] = part.get("origin") or "pBR322/ROP"
        part["copyNumber"] = part.get("copyNumber") or "medium"
        part["resistance"] = part.get("resistance") or "Ampicillin"
        part["cutEnzyme"] = "BsmBI / BsaI (L0 Entry)"
        if "pac" in low:
            sp_zh.update({"載體層級": "Level 0 啟動子測試接收載體", "內建測試元件": "下游 eGFP 報導基因", "篩選抗藥性": "Ampicillin (AmpR)"})
            sp_en.update({"Vector Level": "Level 0 Promoter Acceptor", "Built-in Assay": "Downstream eGFP reporter", "Resistance": "Ampicillin (AmpR)"})
            part["summaryZh"] = "pJUMP19-Pac Level 0 啟動子專屬接收與定量載體（AmpR）：選殖位點下游直接內建 eGFP 報導基因，插入待測啟動子後免再二次組裝即可立即量測啟動子強度！"
            part["summaryEn"] = "pJUMP19-Pac Level 0 promoter acceptor vector (AmpR) with a built-in downstream eGFP reporter for immediate promoter-strength quantification upon cloning."
            part["usageZh"] = "將待測啟動子選殖入此載體即可直接以綠光螢光量測強度，同時相容 JUMP Type IIS Level 0→1 標準組裝。"
            part["usageEn"] = "Clone candidate promoters here for direct green fluorescence strength assays while remaining compatible with JUMP L0→L1 assembly."
        elif "tac" in low:
            sp_zh.update({"載體層級": "Level 0 終止子測試接收載體", "內建測試元件": "上游 J23100 ＋ 下游 eGFP", "篩選抗藥性": "Ampicillin (AmpR)"})
            sp_en.update({"Vector Level": "Level 0 Terminator Acceptor", "Built-in Assay": "Upstream J23100 + downstream eGFP", "Resistance": "Ampicillin (AmpR)"})
            part["summaryZh"] = "pJUMP19-Tac Level 0 終止子專屬接收與效能測試載體（AmpR）：上游內建強啟動子 J23100、下游內建 eGFP，插入待測終止子後可由 eGFP 螢光下降幅度直接算出終止效率！"
            part["summaryEn"] = "pJUMP19-Tac Level 0 terminator acceptor vector (AmpR) flanking the cloning site with upstream J23100 and downstream eGFP to directly measure termination efficiency."
            part["usageZh"] = "將待測終止子選殖於 J23100 與 eGFP 之間，終止效率越高則下游 eGFP 螢光越低，可直接量化通讀率。"
            part["usageEn"] = "Insert candidate terminators between J23100 and eGFP; lower eGFP fluorescence directly indicates higher termination efficiency."
        else:
            sp_zh.update({"載體層級": "Level 0 極簡 Cargo 儲存載體", "複製起點": "pBR322/ROP (中拷貝)", "篩選抗藥性": "Ampicillin (AmpR)"})
            sp_en.update({"Vector Level": "Level 0 Minimal Cargo Entry", "Origin": "pBR322/ROP (Medium)", "Resistance": "Ampicillin (AmpR)"})
            part["summaryZh"] = "pJUMP19-min2 Level 0 極簡標準元件儲存載體（AmpR）：去除多餘序列縮小質體體積，適合儲存自訂 L0 元件並透過 BsaI 進入 Level 1 JUMP 載體。"
            part["summaryEn"] = "pJUMP19-min2 minimal Level 0 cargo entry vector (AmpR) with minimized backbone for compact L0 part storage and BsaI transfer into Level 1."
            part["usageZh"] = "用於存放自訂 Level 0 元件（Promoter/RBS/CDS/Terminator），後續與 KanR Level 1 載體進行 BsaI 一步組裝。"
            part["usageEn"] = "Store custom L0 parts here and assemble into KanR Level 1 acceptors via BsaI Golden Gate."
        part["specsZh"], part["specsEn"] = sp_zh, sp_en
        return True

    # Case 3: Standard pJUMP[Res][Ori][ts|x]-[Slot](dropout)
    m = re.search(r"pjump(\d)(\d)(ts|x)?-([12][a-e]'?)", low)
    if m:
        res_d, ori_d, ori_mod, slot_raw = m.group(1), m.group(2), (m.group(3) or ""), m.group(4).upper()
        ori_key = "7ts" if (ori_d == "7" and ori_mod == "ts") else ori_d
        res_full, res_short = JUMP_RES_MAP.get(res_d, ("Kanamycin", "KanR"))
        ori_name, cp_zh, cp_en, ori_zh, ori_en, cav_zh, cav_en = JUMP_ORI_INFO.get(ori_key, JUMP_ORI_INFO["9"])
        slot_zh, slot_en, slot_use_zh, slot_use_en = JUMP_SLOT_DESC.get(slot_raw, (f"Slot {slot_raw}", f"Slot {slot_raw}", "", ""))

        drop = part.get("dropout") or ("LacZα Dropout" if "lacz" in low else "sfGFP Dropout" if "sfgfp" in low else "標準接收位點")
        drop_zh = "LacZα 藍白篩選（X-gal/IPTG 藍轉白）" if "LacZ" in drop else ("sfGFP 綠光負篩選（成功插入時菌落不發綠光）" if "sfGFP" in drop else "標準 Type IIS 接收位點")
        drop_en = "LacZα blue/white screening" if "LacZ" in drop else ("sfGFP green-to-dark dropout screening" if "sfGFP" in drop else "Standard Type IIS acceptor site")

        part["origin"] = ori_name
        part["resistance"] = res_full
        part["copyNumber"] = cp_en
        is_l2 = slot_raw.startswith("2")
        part["cutEnzyme"] = "BsmBI (L1→L2) / BsaI (L2→L3)" if is_l2 else "BsaI (L0→L1) / BsmBI (L1→L2)"

        sp_zh.update({
            "JUMP 層級與槽位": slot_zh,
            "複製起點 / 拷貝數": f"{ori_name} · {cp_zh}",
            "篩選抗藥性": f"{res_full} ({res_short})",
            "負篩選標記": drop_zh.split("（")[0],
        })
        sp_en.update({
            "JUMP Level & Slot": slot_en,
            "Origin & Copy Number": f"{ori_name} · {cp_en}",
            "Resistance": f"{res_full} ({res_short})",
            "Dropout Marker": drop_en,
        })
        part["summaryZh"] = f"JUMP {slot_zh} 模組化載體（{res_short}、{ori_name} {cp_zh}），搭載 {drop_zh}。{ori_zh}"
        part["summaryEn"] = f"JUMP {slot_en} modular vector ({res_short}, {ori_name} {cp_en} copy) with {drop_en}. {ori_en}"
        part["usageZh"] = f"{slot_use_zh} 篩選時使用 {res_full} 抗生素平板並依 {drop_zh.split('（')[0]} 挑選出正確重組菌落。"
        part["usageEn"] = f"{slot_use_en} Select transformants on {res_full} plates using {drop_en}."
        part["specsZh"], part["specsEn"] = sp_zh, sp_en
        if cav_zh:
            part["caveatZh"], part["caveatEn"] = cav_zh, cav_en
        return True
    return False


# =====================================================================
# 2. SubtiToolKit (STK) Differentiation — B. subtilis EcoFlex
# =====================================================================
STK_LOCUS_INFO = {
    "amye": ("amyE (α-澱粉酶基因位點)", "amyE (α-amylase locus)",
             "枯草桿菌最經典之中性染色體整合位點：雙交換整合後破壞澱粉酶活性，可在澱粉平板滴加碘液以「無透明圈」快速確認成功整合！",
             "Classic neutral B. subtilis chromosomal integration locus: double-crossover disrupts α-amylase, verifiable by lack of starch-iodine clearing halos."),
    "laca": ("lacA (β-半乳糖苷酶位點)", "lacA (β-galactosidase locus)",
             "枯草桿菌常用第二中性整合位點，不影響生長速率，適合與 amyE 位點同時進行多套基因迴路之雙位點染色體穩定整合。",
             "Secondary neutral integration locus orthogonal to amyE, enabling stable multi-locus chromosomal integration."),
    "thrc": ("thrC (蘇胺酸合成位點)", "thrC (threonine biosynthesis locus)",
             "枯草桿菌第三中性整合位點：整合後菌株轉為蘇胺酸營養缺陷型（於基本培養基需補 Thr，但在 LB 完整培養基生長正常），可作為表型驗證指標。",
             "Third chromosomal integration locus creating threonine auxotrophy on minimal media (normal growth in LB) for phenotypic verification."),
    "saca": ("sacA (蔗糖酶位點)", "sacA (sucrase locus)",
             "枯草桿菌中性染色體整合位點，專用於多拷貝或多模組染色體整合時避免與 amyE / lacA 發生同源重組。",
             "Neutral B. subtilis integration locus orthogonal to amyE/lacA for multi-locus chromosomal engineering."),
    "gana": ("ganA (半乳聚醣酶位點)", "ganA (β-galactosidase/galactanase locus)",
             "枯草桿菌額外中性染色體整合與分泌測試位點，可與其餘整合位點正交疊加使用。",
             "Additional neutral B. subtilis integration/expression locus orthogonal to amyE/lacA/thrC."),
}

STK_SEC_INFO = {
    "amyq": ("AmyQ (α-澱粉酶)", "AmyQ (α-amylase)", "源自解澱粉芽孢桿菌之經典強效 Sec 分泌訊號肽，為枯草桿菌胞外表現首選基準之一（GEMS 2026 ReLEAF 實測主力）。", "Classic high-yield Sec-pathway signal peptide from B. amyloliquefaciens α-amylase (benchmark SP in GEMS 2026 ReLEAF)."),
    "csn": ("Csn (幾丁聚醣酶)", "Csn (chitosanase)", "源自枯草桿菌幾丁聚醣酶之高效 Sec 分泌訊號肽，對多種異源酵素具優異胞外分泌產率（GEMS 2026 ReLEAF 主力）。", "High-efficiency B. subtilis chitosanase Sec signal peptide delivering strong extracellular yield across heterologous enzymes."),
    "sacb": ("SacB (果聚醣蔗糖酶)", "SacB (levansucrase)", "源自枯草桿菌果聚醣蔗糖酶之 Sec 分泌訊號肽，適合篩選最適分泌標籤庫時平行比較。", "Sec-pathway signal peptide from B. subtilis levansucrase, useful for parallel secretion-tag screening."),
    "lipa": ("LipA (胞外脂肪酶)", "LipA (lipase A)", "源自枯草桿菌脂肪酶 LipA 之 Sec 分泌訊號肽，常對疏水性較高之目標酵素表現較佳分泌相容性。", "Sec-pathway signal peptide from B. subtilis LipA, often favorable for hydrophobic passenger enzymes."),
    "ylqb": ("YlqB (分泌蛋白)", "YlqB", "枯草桿菌內源高表現 Sec 訊號肽之一，適合與 AmyQ / Csn 並列測試以針對特定蛋白找出最高分泌率標籤。", "Native B. subtilis Sec signal peptide included for combinatorial secretion-efficiency screening."),
    "apr": ("AprE (枯草桿菌蛋白酶)", "AprE (subtilisin)", "源自枯草桿菌絲胺酸蛋白酶 AprE（Subtilisin）之強效分泌訊號肽，工業發酵常與蛋白酶缺陷株 WB800N 搭配。", "Strong Sec signal peptide from B. subtilis subtilisin (AprE), widely used in industrial secretion strains like WB800N."),
}


def enrich_stk(part):
    name = part["name"]
    low = name.lower()
    lvl = (part.get("stkLevel") or "").strip()
    stk_desc = (part.get("stkDesc") or "").strip()
    sp_zh = dict(part.get("specsZh") or {})
    sp_en = dict(part.get("specsEn") or {})
    oh5, oh3 = part.get("oh5") or "", part.get("oh3") or ""
    oh_str = f"{oh5}–{oh3}" if oh5 and oh3 else "EcoFlex 標準"

    # 1. Spacers
    if "spacer" in low:
        slot = lvl or (re.search(r"pstk-([012][a-z]+)", low).group(1).upper() if re.search(r"pstk-([012][a-z]+)", low) else "")
        is_l1 = slot.startswith("1")
        is_l2 = slot.startswith("2")
        sp_zh.update({"STK 層級": f"Level {slot} 佔位 Spacer", "橋接 Overhang": oh_str, "用途": "補齊未使用槽位以閉合環狀質體"})
        sp_en.update({"STK Level": f"Level {slot} Cloning Spacer", "Bridged Overhangs": oh_str, "Purpose": "Closes unused EcoFlex assembly slots"})
        if is_l1:
            part["summaryZh"] = f"SubtiToolKit Level {slot} 空槽橋接 Spacer（末端 {oh_str}）：當你只需要組裝 1–3 個轉錄單元進入 pSTK-2（4 槽位載體）時，用此元件填補未使用的 {slot} 槽位，讓 BsmBI 順利閉合質體。"
            part["summaryEn"] = f"SubtiToolKit Level {slot} bridging spacer ({oh_str}): fills unused slot {slot} when assembling fewer than 4 TUs into pSTK-2 via BsmBI."
            part["usageZh"] = f"進行 Level 1→Level 2 (BsmBI) 組裝時，若位置 {slot} 不放基因，直接加入此 Spacer 即可完成閉環。"
            part["usageEn"] = f"Include in BsmBI L1→L2 reactions whenever slot {slot} is unused to close the circular plasmid."
        elif is_l2:
            part["summaryZh"] = f"SubtiToolKit Level 2 槽位 {slot} 橋接 Spacer（末端 {oh_str}）：用於多基因高階組裝時填補未使用的 Level 2 位置。"
            part["summaryEn"] = f"SubtiToolKit Level 2 bridging spacer for slot {slot} ({oh_str}), closing unused positions in multi-TU assemblies."
            part["usageZh"] = f"於高階多基因組裝中位置 {slot} 留空時使用，維持正確的黏性末端銜接。"
            part["usageEn"] = f"Use to bridge empty slot {slot} in higher-order multi-TU assemblies."
        else:
            part["summaryZh"] = f"SubtiToolKit Level {slot} 元件佔位 Spacer（末端 {oh_str}）：在 Level 0→Level 1 (BsaI) 組裝時略過 {slot} 槽位（例如不需分泌訊號 0Cx 或不需 C 端標籤 0Cz 時直接橋接）。"
            part["summaryEn"] = f"SubtiToolKit Level {slot} part spacer ({oh_str}): bridges skipped slot {slot} during BsaI L0→L1 TU assembly (e.g., when omitting a secretion tag 0Cx or C-tag 0Cz)."
            part["usageZh"] = f"以 BsaI 組裝單一轉錄單元時，若該設計不需要 {slot} 模組，以此 Spacer 補位即可維持標準 4-bp Overhang 語法。"
            part["usageEn"] = f"Drop into BsaI L0→L1 TU reactions whenever module {slot} is omitted."
        part["specsZh"], part["specsEn"] = sp_zh, sp_en
        return True

    # 2. Shuttle Expression Vectors (pSTK-EXP-1 / EXP-2)
    if "pstk-exp" in low:
        drop = "sfGFP 綠光負篩選" if "sfgfp" in low else "LacZα 藍白篩選"
        drop_en = "sfGFP green-to-dark dropout" if "sfgfp" in low else "LacZα blue/white dropout"
        is_exp2 = "exp-2" in low
        enz = "BsmBI (接收多個 L1 TU)" if is_exp2 else "BsaI (接收 L0 元件組裝單一 TU)"
        enz_en = "BsmBI (multi-TU from L1)" if is_exp2 else "BsaI (single TU from L0)"
        sp_zh.update({"載體類型": "大腸桿菌–枯草桿菌雙宿主穿梭載體 (pNW33N 骨架)", "接收層級與酵素": enz, "篩選標記": drop, "枯草桿菌抗藥性": "Chloramphenicol (CmR)"})
        sp_en.update({"Vector Type": "E. coli – B. subtilis Shuttle Vector (pNW33N)", "Assembly Input": enz_en, "Dropout Marker": drop_en, "B. subtilis Marker": "Chloramphenicol (CmR)"})
        part["summaryZh"] = f"SubtiToolKit 雙宿主游離質體穿梭載體（{name.split('_')[-1]}，衍生自 pNW33N）：同時具大腸桿菌與枯草桿菌複製起點，可直接以 {enz} 組裝並搭載 {drop}，無需染色體整合即可在枯草桿菌穩定複製表現！"
        part["summaryEn"] = f"SubtiToolKit E. coli–B. subtilis replicative shuttle vector (pNW33N-derived) with {drop_en}; accepts {enz_en} for episomal expression in B. subtilis without chromosomal integration."
        part["usageZh"] = f"先於大腸桿菌以 {enz} 完成選殖並依 {drop} 篩選，抽質體後直接轉形至枯草桿菌（CmR 平板篩選）進行快速原型測試。"
        part["usageEn"] = f"Assemble in E. coli via {enz_en} using {drop_en}, miniprep, and transform directly into B. subtilis (CmR) for rapid prototyping."
        part["caveatZh"] = "💡 穿梭載體為游離質體（多拷貝、表現量高但需加抗生素維持）；若需無抗生素長期穩定表現，請改用染色體整合載體（如 amyE/lacA 同源臂）。"
        part["caveatEn"] = "💡 Episomal shuttle plasmid gives high copy/expression but requires antibiotic maintenance; use chromosomal integration (amyE/lacA) for antibiotic-free stability."
        part["specsZh"], part["specsEn"] = sp_zh, sp_en
        return True

    # 3. Standard Destination / Entry Vectors (pSTK-0, pSTK-1A..1D, pSTK-2)
    m_vec = re.search(r"pstk-([012][a-d]?)-(sfgfp|lacz)", low)
    if m_vec:
        slot, drop_k = m_vec.group(1).upper(), m_vec.group(2)
        drop_zh = "sfGFP 綠光負篩選（成功插入不發綠光）" if drop_k == "sfgfp" else "LacZα 藍白篩選（X-gal 藍轉白）"
        drop_en = "sfGFP green-to-dark dropout" if drop_k == "sfgfp" else "LacZα blue/white dropout"
        if slot == "0":
            role_zh, role_en = "Level 0 元件建庫入門載體", "Level 0 Part Entry Vector"
            use_zh = "將自訂 Promoter/RBS/CDS/Terminator 選殖至此 L0 載體（BsmBI/PCR 建庫），後續再以 BsaI 進入 pSTK-1A–1D。"
            use_en = "Domesticate custom L0 parts here for downstream BsaI assembly into pSTK-1A–1D."
        elif slot.startswith("1"):
            pos_num = {"1A": "1", "1B": "2", "1C": "3", "1D": "4"}.get(slot, slot)
            role_zh = f"Level 1 轉錄單元接收載體（槽位 {slot}，對應多基因第 {pos_num} 位）"
            role_en = f"Level 1 TU Acceptor (Slot {slot}, Multi-TU Position {pos_num})"
            use_zh = f"以 BsaI 將 0A(Prom)–0B(RBS)–0C(CDS)–0D(Term) 一步組裝至此 {slot} 載體；完成後可與其餘 1A–1D 以 BsmBI 串聯入 pSTK-2 或 pSTK-EXP-2。"
            use_en = f"Assemble 0A–0B–0C–0D via BsaI into slot {slot}, then chain with sibling L1 plasmids into pSTK-2 or pSTK-EXP-2 via BsmBI."
        else:
            role_zh, role_en = "Level 2 多基因串聯接收載體（可容納 1A–1D 共 4 組 TU）", "Level 2 Multi-TU Acceptor (4 TUs: 1A–1D)"
            use_zh = "以 BsmBI 一步串聯 1A、1B、1C、1D（未使用的槽位以對應 Spacer 補齊），也可納入染色體同源臂與抗藥性卡匣建構整合型質體。"
            use_en = "Assemble 1A–1D via BsmBI (fill unused slots with spacers), including optional chromosomal homology arms + resistance cassettes."
        sp_zh.update({"STK 層級": role_zh.split("（")[0], "負篩選標記": drop_zh.split("（")[0], "黏性末端": oh_str})
        sp_en.update({"STK Level": role_en.split("(")[0].strip(), "Dropout Marker": drop_en, "Overhangs": oh_str})
        part["summaryZh"] = f"SubtiToolKit {role_zh}，搭載 {drop_zh}（EcoFlex Type IIS 語法，末端 {oh_str}）。"
        part["summaryEn"] = f"SubtiToolKit {role_en} featuring {drop_en} (EcoFlex Type IIS overhangs: {oh_str})."
        part["usageZh"], part["usageEn"] = use_zh, use_en
        part["specsZh"], part["specsEn"] = sp_zh, sp_en
        return True

    # 4. Resistance Cassettes for B. subtilis chromosomal integration
    if "cassette" in low and any(k in low for k in ("chloramphenicol", "kanamycin", "spectinomycin")):
        ab = "Chloramphenicol (CmR)" if "chloramphenicol" in low else ("Kanamycin (KanR)" if "kanamycin" in low else "Spectinomycin (SpecR)")
        sp_zh.update({"STK 槽位": f"Level {lvl or '1C'} 枯草桿菌抗藥性篩選卡匣", "篩選抗生素": ab, "用途": "染色體同源整合篩選標記"})
        sp_en.update({"STK Slot": f"Level {lvl or '1C'} Resistance Cassette", "Antibiotic": ab, "Purpose": "Chromosomal integration marker"})
        part["summaryZh"] = f"SubtiToolKit 枯草桿菌染色體整合專用 {ab} 抗藥性篩選卡匣（槽位 {lvl or '1C'}）：內含枯草桿菌可辨識之啟動子與抗藥基因，用於在雙交換整合後篩選成功插入染色體之菌落。"
        part["summaryEn"] = f"SubtiToolKit B. subtilis chromosomal integration {ab} resistance cassette (slot {lvl or '1C'}), enabling selection of double-crossover integrants."
        part["usageZh"] = f"於 Level 2 (BsmBI) 組裝時，將此卡匣與目標基因 TU 及上下游同源臂（如 amyE/lacA）串聯；轉形枯草桿菌後於 {ab} 平板篩選。"
        part["usageEn"] = f"Assemble with target TUs and flanking homology arms (amyE/lacA) in BsmBI L2 reactions, then select B. subtilis integrants on {ab} plates."
        part["specsZh"], part["specsEn"] = sp_zh, sp_en
        return True

    # 5. Secretion Signal Peptides (0Cx)
    for skey, (sname_zh, sname_en, sdesc_zh, sdesc_en) in STK_SEC_INFO.items():
        if skey in low and ("secretion" in low or "sectag" in low or lvl == "0Cx"):
            sp_zh.update({"STK 槽位": "Level 0Cx N 端分泌訊號肽", "訊號肽來源": sname_zh, "分泌路徑": "Sec 路徑胞外分泌", "黏性末端": oh_str})
            sp_en.update({"STK Slot": "Level 0Cx N-terminal Signal Peptide", "Native Source": sname_en, "Pathway": "Sec extracellular secretion", "Overhangs": oh_str})
            part["summaryZh"] = f"SubtiToolKit 枯草桿菌 Sec 分泌訊號肽 {sname_zh}（槽位 0Cx，末端 {oh_str}）：{sdesc_zh}"
            part["summaryEn"] = f"SubtiToolKit B. subtilis Sec signal peptide {sname_en} (slot 0Cx, {oh_str}): {sdesc_en}"
            part["usageZh"] = "於 BsaI 組裝中置於 0B(RBS) 與 0Cy(無起始密碼子 CDS) 之間，穿膜後訊號肽會被細胞膜訊號肽酶自動切除，釋放成熟蛋白至培養液。"
            part["usageEn"] = "Assemble via BsaI between 0B (RBS) and 0Cy (CDS); cleaved by signal peptidase upon translocation to release mature secreted protein."
            part["caveatZh"] = "💡 強烈建議於蛋白酶缺陷株（如 B. subtilis WB800N）中測試分泌產量，避免胞外蛋白酶降解目標蛋白。"
            part["caveatEn"] = "💡 Express in a protease-deficient host (e.g., B. subtilis WB800N) to prevent extracellular proteolysis of secreted targets."
            part["specsZh"], part["specsEn"] = sp_zh, sp_en
            return True

    # 6. Chromosomal Integration Homology Arms (amyE, lacA, thrC, sacA, ganA)
    for lkey, (lname_zh, lname_en, ldesc_zh, ldesc_en) in STK_LOCUS_INFO.items():
        if lkey in low and any(w in low for w in ("homolog", "arm", "up", "down", "5'", "3'", "int", "flank", "1a", "1d", "0a", "0d")) or (lkey in low and "homology" in stk_desc.lower()):
            side = "上游 5' 同源臂" if any(w in low for w in ("up", "5'", "1a")) else ("下游 3' 同源臂" if any(w in low for w in ("down", "3'", "1d")) else "同源整合區段")
            side_en = "Upstream 5' Homology Arm" if "5'" in side else ("Downstream 3' Homology Arm" if "3'" in side else "Homology Region")
            sp_zh.update({"整合位點": lname_zh, "同源臂方向": side, "STK 槽位": lvl or "整合模組"})
            sp_en.update({"Integration Locus": lname_en, "Arm Orientation": side_en, "STK Slot": lvl or "Integration"})
            part["summaryZh"] = f"SubtiToolKit 枯草桿菌染色體整合 {side}（目標位點：{lname_zh}）。{ldesc_zh}"
            part["summaryEn"] = f"SubtiToolKit B. subtilis chromosomal integration {side_en} targeting {lname_en}. {ldesc_en}"
            part["usageZh"] = f"須與同一位點之配對另一側同源臂、枯草桿菌抗藥性卡匣（STK101/271/285）及目標 TU 共同以 BsmBI 組裝，線性化後轉形枯草桿菌進行雙交換整合。"
            part["usageEn"] = f"Pair with the matching opposite homology arm, a resistance cassette (STK101/271/285), and target TU via BsmBI; linearize before B. subtilis transformation."
            part["specsZh"], part["specsEn"] = sp_zh, sp_en
            return True

    return False


# =====================================================================
# 3. Open Yeast Collection (OYC) Differentiation — S. cerevisiae & P. pastoris
# =====================================================================
OYC_MARKER_INFO = {
    "ura3": ("ScURA3 (尿嘧啶營養缺陷型)", "ScURA3 (Uracil auxotrophy)", "補救 ura3Δ0 營養缺陷型釀酒酵母（如 BY4741），於 SD-Ura 缺尿嘧啶培養基篩選，亦可用 5-FOA 進行反篩選去除質體！", "Complements ura3Δ0 auxotrophic S. cerevisiae on SD-Ura media; also supports 5-FOA counter-selection for plasmid curing."),
    "his3": ("ScHIS3 (組胺酸營養缺陷型)", "ScHIS3 (Histidine auxotrophy)", "補救 his3Δ1 營養缺陷型酵母，於 SD-His 缺組胺酸平板篩選。", "Complements his3Δ1 auxotrophic yeast on SD-His drop-out media."),
    "trp1": ("ScTRP1 (色胺酸營養缺陷型)", "ScTRP1 (Tryptophan auxotrophy)", "補救 trp1 營養缺陷型酵母，於 SD-Trp 缺色胺酸平板篩選。", "Complements trp1 auxotrophic yeast on SD-Trp drop-out media."),
    "ade2": ("ScADE2 (腺嘌呤營養缺陷型)", "ScADE2 (Adenine auxotrophy)", "補救 ade2 營養缺陷型酵母：未補救菌株呈粉紅色、成功補救後轉為白色，兼具肉眼紅白篩選功能！", "Complements ade2 auxotrophy, turning pink ade2 mutant colonies white for visual confirmation."),
    "leu2": ("ScLEU2 (白胺酸營養缺陷型)", "ScLEU2 (Leucine auxotrophy)", "補救 leu2Δ0 營養缺陷型酵母，於 SD-Leu 缺白胺酸平板篩選。", "Complements leu2Δ0 auxotrophic yeast on SD-Leu drop-out media."),
    "kanr": ("KanMX / G418 (顯性抗生素標記)", "KanMX / G418 (Dominant antibiotic)", "提供遺傳黴素 G418（200 μg/mL）抗性，可直接用於野生型與工業酵母菌株（不需營養缺陷型背景）！", "Confers G418 (200 μg/mL) resistance in both lab and prototrophic/industrial yeast strains."),
    "hygro": ("HphMX / Hygromycin B (顯性抗生素標記)", "HphMX / Hygromycin B (Dominant)", "提供潮黴素 Hygromycin B（200–300 μg/mL）抗性，與 G418 / NAT 完全正交，適合多輪酵母基因工程篩選。", "Confers Hygromycin B resistance orthogonal to G418 and NAT for multi-step yeast engineering."),
    "nat": ("NatMX / Nourseothricin (顯性抗生素標記)", "NatMX / Nourseothricin (Dominant)", "提供諾爾絲菌素（ClonNAT，100 μg/mL）抗性，背景極乾淨且與 G418 / Hygromycin 正交。", "Confers Nourseothricin (ClonNAT, 100 μg/mL) resistance with minimal background, orthogonal to G418/Hygro."),
    "zeo": ("Sh ble / Zeocin (雙酵母通用顯性標記)", "Sh ble / Zeocin (Dominant)", "同時適用於畢赤酵母（P. pastoris）與釀酒酵母之博萊黴素 Zeocin 抗性標記，為 Pichia 整合首選。", "Confers Zeocin resistance in both Pichia pastoris and S. cerevisiae—standard marker for Pichia integration."),
    "camr": ("OYC-CamR (大腸桿菌選殖抗藥性)", "OYC-CamR (E. coli Chloramphenicol)", "供 OYC 載體於大腸桿菌內組裝與擴增使用的 Chloramphenicol 抗藥性標記模組。", "Chloramphenicol resistance module for E. coli propagation of assembled OYC plasmids."),
    "specr": ("OYC-SpecR (大腸桿菌選殖抗藥性)", "OYC-SpecR (E. coli Spectinomycin)", "供 OYC 高階載體於大腸桿菌內組裝使用的 Spectinomycin 抗藥性標記模組。", "Spectinomycin resistance module for E. coli propagation of higher-level OYC assemblies."),
}

OYC_PROM_INFO = {
    "paox1": ("Pichia pastoris", "甲醇誘導極強啟動子", "Methanol-inducible ultra-strong", "畢赤酵母最著名之醇氧化酶 1 誘導啟動子：於甘油生長期完全關閉、切換至甲醇（0.5–1%）後誘導表現量可達總蛋白 30% 以上！", "Flagship P. pastoris alcohol oxidase 1 promoter: tightly repressed in glycerol/glucose and massively induced (>30% total protein) by 0.5–1% methanol."),
    "pgap": ("Pichia pastoris", "組成型強啟動子", "Constitutive strong", "畢赤酵母甘油醛-3-磷酸脫氫酶組成型強啟動子：無需添加易燃甲醇，於葡萄糖培養基中持續穩定高量表現。", "Strong constitutive P. pastoris GAP promoter driving continuous high expression on glucose without flammable methanol."),
    "pccw12": ("S. cerevisiae", "組成型極強啟動子", "Constitutive very strong", "釀酒酵母細胞壁蛋白 CCW12 極強組成型啟動子（酵母最強組成型啟動子之一），於葡萄糖生長期表現極高。", "One of the strongest constitutive S. cerevisiae promoters (CCW12), driving maximal expression during glucose growth."),
    "pcyc1": ("S. cerevisiae", "組成型弱/基礎啟動子", "Constitutive weak/basal", "釀酒酵母細胞色素 c 弱啟動子，常用於表現低劑量調節蛋白、毒性酵素或作為建構雜合誘導啟動子的核心啟動子。", "Weak constitutive S. cerevisiae CYC1 promoter ideal for low-level regulators, toxic proteins, or minimal-core hybrid promoters."),
}

OYC_SP_INFO = {
    "preost1_promf": ("preOst1–proMFα 雜合訊號肽", "preOst1–proMFα Hybrid Signal", "結合共轉譯進入內質網之 Ost1 前導肽與 MFα 原肽（pro-region），大幅減少快速摺疊蛋白（如 GFP/抗體片段）卡在胞質的問題，分泌產量常為傳統 α-factor 的 2–10 倍！", "Co-translational Ost1 pre-region fused to MFα pro-region; dramatically increases secretion (2–10× over classic α-factor) for fast-folding proteins."),
    "sce_mf": ("釀酒酵母原生 MFα 訊號肽", "S. cerevisiae Native MFα Signal", "酵母最經典交配因子 α（Mating Factor α）分泌訊號肽，廣泛用於釀酒酵母與畢赤酵母胞外分泌基準。", "Classic S. cerevisiae mating factor α secretion leader, standard benchmark in both S. cerevisiae and P. pastoris."),
    "wci_mf": ("Wickerhamomyces ciferrii MFα 訊號肽", "W. ciferrii MFα Signal", "源自異源酵母 W. ciferrii 之工程化交配因子分泌訊號肽，常於特定重組酵素展現高於原生 MFα 之分泌效率。", "Heterologous mating factor α signal from W. ciferrii often outperforming native MFα for select recombinant enzymes."),
    "kna_mf": ("Kazachstania naganishii MFα 訊號肽", "K. naganishii MFα Signal", "源自異源酵母 K. naganishii 之 MFα 分泌訊號肽，供分泌標籤庫平行篩選最佳化產率。", "Heterologous MFα signal peptide from K. naganishii for combinatorial yeast secretion optimization."),
    "lfe_mf": ("Lachancea fermentati MFα 訊號肽", "L. fermentati MFα Signal", "源自異源酵母 L. fermentati 之 MFα 分泌訊號肽，供多樣化分泌訊號篩選以突破分泌瓶頸。", "Heterologous MFα signal peptide from L. fermentati for screening optimal ER translocation."),
    "alpha_amylase": ("α-澱粉酶分泌訊號肽", "α-Amylase Signal Peptide", "源自真菌 α-澱粉酶之短型高效分泌訊號肽，無須 Kex2 切割原肽即可直接引導蛋白分泌。", "Compact fungal α-amylase signal peptide directing efficient secretion without a pro-region."),
    "glucoamylase": ("葡萄糖澱粉酶分泌訊號肽", "Glucoamylase Signal Peptide", "源自黑麴菌（Aspergillus niger）葡萄糖澱粉酶之分泌訊號肽，適用於高產量工業酵素分泌。", "Signal peptide from Aspergillus glucoamylase tailored for high-yield industrial enzyme secretion."),
    "inulinase": ("菊糖酶分泌訊號肽", "Inulinase Signal Peptide", "源自克魯維酵母菊糖酶（Inulinase）之高效分泌訊號肽，於畢赤與釀酒酵母均具良好表現。", "High-efficiency signal peptide from Kluyveromyces inulinase functional in both S. cerevisiae and P. pastoris."),
    "invertase": ("蔗糖轉化酶 SUC2 訊號肽", "Invertase (SUC2) Signal Peptide", "源自釀酒酵母原生 SUC2 轉化酶之分泌訊號肽，簡短且不需 Kex2 二次加工。", "Native S. cerevisiae SUC2 invertase signal peptide—compact and Kex2-independent."),
    "killer_protein": ("殺手毒素蛋白分泌訊號肽", "Killer Toxin Signal Peptide", "源自酵母 K1 殺手毒素之強效胞外分泌訊號肽，適合中小型抗體片段與胜肽分泌。", "Strong extracellular secretion leader from yeast K1 killer toxin, well suited for nanobodies and peptides."),
    "serum_albumin": ("人類血清白蛋白 (HSA) 訊號肽", "Human Serum Albumin Signal", "源自人類血清白蛋白前導肽，廣泛用於酵母分泌人源治療蛋白與重組白蛋白融合體。", "Human serum albumin pre-pro leader widely used for secreting therapeutic human proteins in yeast."),
    "sv40_nls": ("SV40 核定位訊號 (NLS)", "SV40 Nuclear Localization Signal", "經典帶正電七胺基酸核定位訊號（PKKKRKV），將表現之轉錄因子、Cas9 或報導蛋白精準導引進入真核細胞核！", "Classic basic heptapeptide (PKKKRKV) targeting transcription factors, Cas9, or reporters directly into the yeast nucleus."),
}

OYC_PROTEASE_INFO = {
    "tev": ("TEV 蛋白酶切位", "TEV Protease Site", "ENLYFQ↓G/S", "高專一性菸草蝕紋病毒蛋白酶切位，溫和條件（4–30°C）精準切除融合標籤且幾乎無非特異性切割。"),
    "sumo": ("SUMO / Ulp1 切位", "SUMO / Ulp1 Cleavage Site", "辨識 SUMO 三級結構 (雙 Gly 後)", "經 Ulp1 蛋白酶辨識 SUMO 摺疊結構於尾端精準切割，目標蛋白 N 端零多餘胺基酸殘留！"),
    "thrombin": ("凝血酶 (Thrombin) 切位", "Thrombin Cleavage Site", "LVPR↓GS", "經典凝血酶辨識切位，切割快速且對常見緩衝液耐受度佳。"),
    "enterokinase": ("腸激酶 (Enterokinase) 切位", "Enterokinase Cleavage Site", "DDDDK↓", "於天門冬胺酸序列尾端切割，目標蛋白 N 端可保留原始胺基酸起點（無殘留）。"),
}


def enrich_oyc(part):
    name = part["name"]
    low = name.lower()
    role = (part.get("role") or "").lower()
    sp_zh = dict(part.get("specsZh") or {})
    sp_en = dict(part.get("specsEn") or {})
    oh5, oh3 = part.get("oh5") or "", part.get("oh3") or ""
    oh_str = f"{oh5}–{oh3}" if oh5 and oh3 else "BsaI Type IIS"

    # 1. OYC Plasmid Vectors (pOYC19/29/39 s1s5/s3s4 GFP-DO/RFP-DO)
    m_vec = re.search(r"poyc(\d)(\d)(s1s5|s3s4)-(gfp|rfp)-do", low)
    if m_vec:
        res_d, ori_d, slot_k, do_k = m_vec.group(1), m_vec.group(2), m_vec.group(3), m_vec.group(4)
        res_map = {"1": ("Ampicillin", "AmpR"), "2": ("Kanamycin", "KanR"), "3": ("Chloramphenicol", "CmR")}
        res_full, res_short = res_map.get(res_d, (part.get("resistance") or "Ampicillin", "AmpR"))
        part["resistance"] = res_full
        is_full_tu = (slot_k == "s1s5")
        do_zh = "GFP 綠光負篩選（插入後不發綠光）" if do_k == "gfp" else "RFP 紅光負篩選（紅菌落轉白）"
        do_en = "GFP green-to-dark dropout" if do_k == "gfp" else "RFP red-to-white dropout"
        slot_zh = "全轉錄單元接收槽位 (s1–s5，接收啟動子至終止子完整 TU)" if is_full_tu else "編碼序列接收槽位 (s3–s4，接收 CDS / 融合標籤)"
        slot_en = "Full TU acceptor (s1–s5: promoter to terminator)" if is_full_tu else "CDS/module acceptor (s3–s4)"
        sp_zh.update({"OYC 載體層級": "s1–s5 完整 TU 載體" if is_full_tu else "s3–s4 元件接收載體", "大腸桿菌抗藥性": f"{res_full} ({res_short})", "Dropout 篩選": do_zh.split("（")[0]})
        sp_en.update({"OYC Vector Type": "s1–s5 Full TU Acceptor" if is_full_tu else "s3–s4 Part Acceptor", "E. coli Resistance": f"{res_full} ({res_short})", "Dropout": do_en})
        part["summaryZh"] = f"Open Yeast Collection (OYC) 模組化酵母選殖載體 {name}（大腸桿菌 {res_short}）：具備 {slot_zh}，並搭載 {do_zh} 加速大腸桿菌選殖篩選。"
        part["summaryEn"] = f"Open Yeast Collection (OYC) modular vector {name} ({res_short} in E. coli): {slot_en} equipped with {do_en}."
        part["usageZh"] = f"於大腸桿菌（{res_full}）以 BsaI 進行酵母 MoClo 一步組裝，依 {do_zh.split('（')[0]} 挑出陽性菌落，搭配酵母篩選標記與同源臂即可轉形酵母。"
        part["usageEn"] = f"Assemble yeast MoClo parts via BsaI in E. coli ({res_full}) using {do_en}, then pair with yeast marker & homology arms."
        part["specsZh"], part["specsEn"] = sp_zh, sp_en
        return True

    # 2. Multi-TU Assembly Connectors (AConL / AConR)
    m_con = re.match(r"acon([lr])(-start|-end|\d)(-rev)?$", low)
    if m_con:
        side, pos, rev = m_con.group(1), m_con.group(2), bool(m_con.group(3))
        side_zh = "左側 (5' 端) 連接子" if side == "l" else "右側 (3' 端) 連接子"
        side_en = "Left (5') Connector" if side == "l" else "Right (3') Connector"
        pos_zh = "起始邊界 (Start)" if pos == "-start" else ("結尾邊界 (End)" if pos == "-end" else f"多基因槽位 #{pos}")
        pos_en = "Start Boundary" if pos == "-start" else ("End Boundary" if pos == "-end" else f"Multi-TU Slot #{pos}")
        dir_zh = "反向 (Reverse，避免相鄰 TU 同向干擾)" if rev else "正向 (Forward)"
        dir_en = "Reverse orientation (avoids tandem interference)" if rev else "Forward orientation"
        sp_zh.update({"連接子位置": f"{side_zh} · {pos_zh}", "轉錄方向": dir_zh, "組裝酵素": "BsaI (L1) / BsmBI (L2 串聯)", "黏性末端": oh_str})
        sp_en.update({"Connector Slot": f"{side_en} · {pos_en}", "Orientation": dir_en, "Assembly": "BsaI (L1) / BsmBI (L2)", "Overhangs": oh_str})
        part["summaryZh"] = f"Open Yeast 多基因組裝連接子 {name}（{side_zh}，{pos_zh}，{dir_zh}）：負責在 Level 1 轉錄單元兩端加上專屬 BsmBI 黏性末端，決定該基因在 Level 2 多基因迴路中的排列順序與方向。"
        part["summaryEn"] = f"Open Yeast multi-TU assembly connector {name} ({side_en}, {pos_en}, {dir_en}): adds slot-specific BsmBI overhangs to define TU order and orientation in Level 2 yeast circuits."
        part["usageZh"] = f"於 Level 1 組裝時搭配對應的另一側連接子（{'AConR' if side=='l' else 'AConL'}），即可將此 TU 精準串聯至多基因質體第 {pos.replace('-','')} 位置。"
        part["usageEn"] = f"Pair with the matching {'AConR' if side=='l' else 'AConL'} connector in L1 assembly to place this TU at position {pos.replace('-','')} in L2."
        part["specsZh"], part["specsEn"] = sp_zh, sp_en
        return True

    # 3. Chromosomal Homology Arms (ScHR / PpHR)
    m_hr = re.match(r"(sc|pp)hr([53])'-([a-z0-9]+)", low)
    if m_hr:
        org_k, end_k, locus = m_hr.group(1), m_hr.group(2), m_hr.group(3).upper()
        org_zh = "釀酒酵母 (S. cerevisiae)" if org_k == "sc" else "畢赤酵母 (P. pastoris)"
        org_en = "S. cerevisiae" if org_k == "sc" else "P. pastoris"
        end_zh = "5' 上游同源臂" if end_k == "5" else "3' 下游同源臂"
        end_en = "5' Upstream Homology Arm" if end_k == "5" else "3' Downstream Homology Arm"
        sp_zh.update({"目標宿主": org_zh, "染色體整合位點": locus, "同源臂方向": end_zh})
        sp_en.update({"Host Organism": org_en, "Genomic Locus": locus, "Arm Side": end_en})
        opp_zh = "3' 下游" if end_k == "5" else "5' 上游"
        part["summaryZh"] = f"{org_zh} 染色體同源整合 {end_zh}（目標基因座：{locus}）：與配對之 {opp_zh} 同源臂共同夾住目標基因與酵母篩選標記，實現免游離質體之穩定單拷貝染色體整合。"
        part["summaryEn"] = f"{org_en} chromosomal integration {end_en} targeting the {locus} locus; pair with its opposite arm and a yeast marker for stable genomic integration."
        part["usageZh"] = f"將 {org_k.upper()}HR5'-{locus} 與 {org_k.upper()}HR3'-{locus} 置於目標 TU 兩端，線性化後以乙酸鋰法或電穿孔轉形至 {org_zh}。"
        part["usageEn"] = f"Flank your target TU + marker with {org_k.upper()}HR5'-{locus} and {org_k.upper()}HR3'-{locus}, linearize, and transform into {org_en}."
        part["specsZh"], part["specsEn"] = sp_zh, sp_en
        return True

    # 4. Yeast Selection Markers
    for mkey, (mtitle_zh, mtitle_en, mdesc_zh, mdesc_en) in OYC_MARKER_INFO.items():
        if mkey in low and ("marker" in low or "oyc-" in low or role == "selection marker"):
            is_aux = any(k in mkey for k in ("ura", "his", "trp", "ade", "leu"))
            sp_zh.update({"篩選標記類型": "營養缺陷互補標記" if is_aux else "顯性抗生素抗性標記", "標記基因": mtitle_zh})
            sp_en.update({"Marker Type": "Auxotrophic complementation" if is_aux else "Dominant antibiotic resistance", "Marker": mtitle_en})
            part["summaryZh"] = f"Open Yeast 篩選標記 {mtitle_zh}：{mdesc_zh}"
            part["summaryEn"] = f"Open Yeast selection marker {mtitle_en}: {mdesc_en}"
            part["usageZh"] = "於酵母 MoClo 組裝中放入篩選標記槽位；轉形後於對應缺胺基酸培養基（SD-drop-out）或抗生素 YPD 平板篩選。"
            part["usageEn"] = "Assemble into the yeast marker slot; select transformants on matching SD drop-out or antibiotic YPD plates."
            if is_aux:
                part["caveatZh"] = "⚠️ 營養缺陷型標記僅適用於具對應基因缺失的實驗室酵母菌株（如 BY4741）；若使用野生型或工業菌株請改選 KanMX / Hygro / NAT / Zeo。"
                part["caveatEn"] = "⚠️ Auxotrophic markers require matching mutant lab strains; use KanMX/Hygro/NAT/Zeo for wild-type or industrial yeast."
            part["specsZh"], part["specsEn"] = sp_zh, sp_en
            return True

    # 5. Yeast Origins of Replication
    if role == "origin of replication" or any(k in low for k in ("2micron", "pars", "pwv01")):
        if "2micron" in low:
            sp_zh.update({"複製起點": "2μ 質體起點", "拷貝數": "高拷貝 (~40–60 拷貝/細胞)", "適用宿主": "S. cerevisiae"})
            sp_en.update({"Origin": "2μ plasmid origin", "Copy Number": "High (~40–60/cell)", "Host": "S. cerevisiae"})
            part["summaryZh"] = "釀酒酵母高拷貝 2μ 游離質體複製起點（每細胞約 40–60 拷貝），大幅提升重組蛋白與代謝路徑酵素總表現量，無須染色體整合。"
            part["summaryEn"] = "High-copy (~40–60/cell) S. cerevisiae 2μ episomal origin maximizing recombinant protein and pathway yield without genomic integration."
        elif "pars" in low:
            sp_zh.update({"複製起點": "Pichia PARS1 自主複製序列", "適用宿主": "P. pastoris (Komagataella phaffii)"})
            sp_en.update({"Origin": "Pichia PARS1 ARS", "Host": "P. pastoris (K. phaffii)"})
            part["summaryZh"] = "畢赤酵母自主複製序列（PARS），使質體能以游離形式於 P. pastoris 複製，大幅提高轉形效率並加速高通量篩選（免線性化染色體整合）。"
            part["summaryEn"] = "Pichia pastoris autonomously replicating sequence (PARS) enabling episomal maintenance, high transformation efficiency, and rapid library screening."
        else:
            sp_zh.update({"複製起點": "pWV01 廣宿主域複製起點", "適用宿主": "革蘭氏陽性菌與大腸桿菌穿梭"})
            sp_en.update({"Origin": "pWV01 broad-host origin", "Host": "Gram-positive & E. coli shuttle"})
            part["summaryZh"] = "廣宿主域 pWV01 複製起點（滾環複製），可同時於乳酸菌、枯草桿菌與大腸桿菌中穩定複製。"
            part["summaryEn"] = "Broad-host-range rolling-circle pWV01 origin replicating across Lactococcus, Bacillus, and E. coli."
        part["usageZh"] = "於 OYC 載體組裝中置於複製起點槽位，搭配對應宿主篩選標記即可建構游離表現質體。"
        part["usageEn"] = "Assemble into the origin slot alongside a compatible selection marker to build an episomal expression plasmid."
        part["specsZh"], part["specsEn"] = sp_zh, sp_en
        return True

    # 6. Yeast Promoters in OYC (AB_Pp-* / AB_Sc-*)
    for pkey, (org, strength_zh, strength_en, pdesc_zh, pdesc_en) in OYC_PROM_INFO.items():
        if pkey in low:
            sp_zh.update({"適用宿主": org, "啟動子特性": strength_zh, "OYC 槽位": "AB (啟動子槽位)"})
            sp_en.update({"Host Organism": org, "Promoter Class": strength_en, "OYC Slot": "AB (Promoter)"})
            part["summaryZh"] = f"{org} 模組化啟動子 {name}（{strength_zh}）：{pdesc_zh}"
            part["summaryEn"] = f"{org} modular promoter {name} ({strength_en}): {pdesc_en}"
            part["usageZh"] = f"於 OYC MoClo 組裝置於 AB 啟動子槽位，下游連接分泌訊號肽（BT1）或目標蛋白 CDS。"
            part["usageEn"] = "Place in the OYC AB promoter slot upstream of a secretion signal (BT1) or target CDS."
            if pkey == "paox1":
                part["caveatZh"] = "⚠️ pAOX1 在葡萄糖或甘油中會被強烈抑制，誘導前須先洗去甘油再切換至 0.5–1% 甲醇培養基，並注意通氣量。"
                part["caveatEn"] = "⚠️ pAOX1 is strongly repressed by glucose/glycerol; deplete glycerol completely before inducing with 0.5–1% methanol with strong aeration."
            part["specsZh"], part["specsEn"] = sp_zh, sp_en
            return True

    # 7. Yeast Secretion Signal Peptides & NLS
    for skey, (stitle_zh, stitle_en, sdesc_zh, sdesc_en) in OYC_SP_INFO.items():
        if skey in low:
            is_combo = "his" in low and "tev" in low
            combo_note_zh = "（已整合 6×His 純化標籤與 TEV 蛋白酶切位！）" if is_combo else ""
            combo_note_en = " (pre-fused with 6×His tag and TEV protease cleavage site!)" if is_combo else ""
            sp_zh.update({"訊號類型": stitle_zh, "位置": "N 端導引前導序列", "適用宿主": "酵母 (S. cerevisiae / P. pastoris)"})
            sp_en.update({"Signal Type": stitle_en, "Position": "N-terminal leader", "Host": "Yeast (S. cerevisiae / P. pastoris)"})
            part["summaryZh"] = f"Open Yeast {stitle_zh}{combo_note_zh}：{sdesc_zh}"
            part["summaryEn"] = f"Open Yeast {stitle_en}{combo_note_en}: {sdesc_en}"
            part["usageZh"] = "於酵母 MoClo 組裝中置於啟動子下游、目標蛋白 CDS 上游，直接引導蛋白分泌至胞外培養液（或核定位）以簡化純化。"
            part["usageEn"] = "Assemble between yeast promoter and target CDS to direct extracellular secretion (or nuclear import) for streamlined purification."
            part["specsZh"], part["specsEn"] = sp_zh, sp_en
            return True

    # 8. Yeast Protease Cleavage Sites (T3C_y*)
    for prkey, (pr_zh, pr_en, seq_cut, pr_desc) in OYC_PROTEASE_INFO.items():
        if prkey in low and (role == "protease site" or "cut" in low):
            sp_zh.update({"蛋白酶切位": pr_zh, "辨識切割序列": seq_cut, "OYC 槽位": "T3C (標籤與 CDS 之間)"})
            sp_en.update({"Protease Site": pr_en, "Recognition Motif": seq_cut, "OYC Slot": "T3C (Tag–CDS junction)"})
            part["summaryZh"] = f"酵母密碼子最佳化 {pr_zh}（辨識序列 {seq_cut}）：{pr_desc}"
            part["summaryEn"] = f"Yeast-optimized {pr_en} (motif {seq_cut}) placed between N-terminal purification tags and target CDS for clean tag removal."
            part["usageZh"] = "接於 N 端親和/助溶標籤（如 His / SUMO / MBP / GST）與目標蛋白 CDS 之間，純化後加入對應蛋白酶即可切除標籤。"
            part["usageEn"] = "Place between N-terminal affinity/solubility tags and target CDS; cleave with the matching protease after affinity capture."
            part["specsZh"], part["specsEn"] = sp_zh, sp_en
            return True

    # 9. OYC Bridges / Yeast Fusion Tags (T1T2_y*)
    if "oyc-bridge" in low:
        sp_zh.update({"元件角色": "OYC Overhang 橋接轉接子", "黏性末端": oh_str})
        sp_en.update({"Role": "OYC Overhang Bridge Adaptor", "Overhangs": oh_str})
        part["summaryZh"] = f"Open Yeast 語法橋接轉接子 {name}（末端 {oh_str}）：用來串接不同黏性末端標準或略過選填區段，讓 OYC 多模組組裝維持無縫閉環。"
        part["summaryEn"] = f"Open Yeast overhang bridge adaptor {name} ({oh_str}) bridging non-adjacent overhang slots for seamless MoClo assembly."
        part["usageZh"] = "於需要跳過中間選填模組或銜接不同標準 Overhang 時加入 BsaI 反應。"
        part["usageEn"] = "Include in BsaI MoClo reactions when skipping optional slots or bridging overhang standards."
        part["specsZh"], part["specsEn"] = sp_zh, sp_en
        return True

    if name.startswith(("T1T2_y", "T3C_y", "BC_His")):
        tag_desc_map = {
            "gst": ("GST (穀胱甘肽轉移酶標籤)", "Glutathione S-Transferase (GST)", "兼具高助溶性與穀胱甘肽樹脂親和純化能力，適合拯救難溶真核蛋白。"),
            "mbp": ("MBP (麥芽糖結合蛋白標籤)", "Maltose-Binding Protein (MBP)", "極強促摺疊與助溶標籤，可搭配直鏈澱粉樹脂（Amylose Resin）溫和純化。"),
            "s_tag": ("S-Tag (15 aa 短親和標籤)", "S-Tag (15 aa)", "僅 15 胺基酸之高親和短標籤，供 S-protein 樹脂純化與高靈敏度免疫偵測。"),
            "cex": ("Cex 纖維素結合域", "Cex Cellulose-Binding Domain", "高親和力專一結合極廉價纖維素基質，適合低成本酵素純化與固定化。"),
            "xync": ("XynC 纖維素結合域", "XynC Cellulose-Binding Domain", "源自木聚醣酶之碳水化合物結合域，用於免樹脂纖維素親和純化。"),
            "his_tevcut": ("6×His ＋ TEV 切位複合模組", "6×His + TEV Cleavage Module", "將 Ni-NTA 親和純化標籤（6×His）與 TEV 蛋白酶切位整合為單一模組，純化後可切除標籤。"),
        }
        for tk, (tn_zh, tn_en, td_zh) in tag_desc_map.items():
            if tk in low:
                sp_zh.update({"標籤功能": tn_zh, "密碼子最佳化": "酵母 (S. cerevisiae / P. pastoris)", "槽位": name.split("_")[0]})
                sp_en.update({"Tag Function": tn_en, "Codon Optimization": "Yeast", "Slot": name.split("_")[0]})
                part["summaryZh"] = f"Open Yeast 酵母密碼子最佳化純化/助溶標籤 {tn_zh}（{name}）：{td_zh}"
                part["summaryEn"] = f"Yeast-optimized purification/solubility tag {tn_en} ({name}) for OYC N-terminal fusion expression."
                part["usageZh"] = "於 OYC MoClo 組裝置於 N 端標籤槽位（T1T2/BC），建議下游搭配蛋白酶切位（T3C）以便純化後移除標籤。"
                part["usageEn"] = "Assemble in the N-terminal tag slot (T1T2/BC), optionally paired with a T3C protease site for tag removal."
                part["specsZh"], part["specsEn"] = sp_zh, sp_en
                return True

    # 10. Remaining OYC specialized parts (Dropout, ScARS_CEN, High-copy ori, Pp_aMF, Yeast Promoters/Terminators, ScAUR1/LYS2/MET17, Kex2)
    if "dropout" in low:
        color_zh = "綠色螢光 (suGFP)" if "gfp" in low else "粉紅色色澤/螢光 (eforRed)"
        color_en = "green fluorescence (suGFP)" if "gfp" in low else "pink chromoprotein/RFP (eforRed)"
        sp_zh.update({"元件角色": "OYC Dropout 負篩選卡匣", "顯色標記": color_zh})
        sp_en.update({"Role": "OYC Dropout Cassette", "Marker": color_en})
        part["summaryZh"] = f"Open Yeast 自訂載體專用負篩選卡匣 {name}（{color_zh}）：插入自建載體後，大腸桿菌選殖時未置換空載體顯色、成功插入目標基因即轉白。"
        part["summaryEn"] = f"Open Yeast dropout cassette {name} ({color_en}) for building custom OYC acceptor vectors with visual negative screening."
        part["usageZh"] = "用於建構客製化 OYC 接收載體，提供免定序即可快速目視篩選陽性菌落的 Dropout 標記。"
        part["usageEn"] = "Assemble into custom OYC backbones to enable visual colony screening during Golden Gate cloning."
        part["specsZh"], part["specsEn"] = sp_zh, sp_en
        return True

    if "ars_cen" in low or "high-copy-origin" in low:
        if "ars_cen" in low:
            sp_zh.update({"複製起點": "CEN/ARS 著絲粒低拷貝起點", "拷貝數": "極低拷貝 (1–2 拷貝/細胞)", "適用宿主": "S. cerevisiae"})
            sp_en.update({"Origin": "CEN/ARS Centromeric Origin", "Copy Number": "Very Low (1–2/cell)", "Host": "S. cerevisiae"})
            part["summaryZh"] = "釀酒酵母 CEN/ARS 低拷貝游離質體複製起點（每細胞嚴格維持 1–2 拷貝），表現均一性遠高於 2μ 高拷貝起點，適合定量基因迴路與毒性基因測試。"
            part["summaryEn"] = "Low-copy (1–2/cell) S. cerevisiae CEN/ARS centromeric origin offering tight cell-to-cell uniformity over 2μ plasmids—ideal for quantitative circuits and toxic genes."
        else:
            sp_zh.update({"複製起點": "大腸桿菌高拷貝起點 (pUC/ColE1)", "拷貝數": "高拷貝 (~500)", "適用宿主": "E. coli (選殖備料端)"})
            sp_en.update({"Origin": "E. coli High-Copy Origin", "Copy Number": "High (~500)", "Host": "E. coli (cloning host)"})
            part["summaryZh"] = "Open Yeast 大腸桿菌端高拷貝複製起點模組，用於客製化組裝酵母—大腸桿菌穿梭質體以確保高質體抽取產量。"
            part["summaryEn"] = "E. coli high-copy origin module for assembling custom yeast–E. coli shuttle vectors with high miniprep yield."
        part["usageZh"] = "於 OYC 載體組裝中置於複製起點槽位，依需求選擇低拷貝均一表現（CEN/ARS）或高拷貝高產量（2μ）。"
        part["usageEn"] = "Place in the OYC origin slot; choose CEN/ARS for uniform 1–2 copy behavior or 2μ for high yield."
        part["specsZh"], part["specsEn"] = sp_zh, sp_en
        return True

    if "pp_amf" in low:
        no_eaea = "noeaea" in low
        sp_zh.update({"訊號肽類型": "Pichia α-Factor (無 EAEA 間隔)" if no_eaea else "Pichia α-Factor (含 EAEA 間隔)", "適用宿主": "P. pastoris / S. cerevisiae"})
        sp_en.update({"Signal Peptide": "Pichia α-Factor (ΔEAEA)" if no_eaea else "Pichia α-Factor (+EAEA)", "Host": "P. pastoris / S. cerevisiae"})
        if no_eaea:
            part["summaryZh"] = "畢赤酵母 α-Factor 分泌訊號肽（去除 EAEA 間隔版）：避免 Ste13 切割不完全造成目標蛋白 N 端殘留 Glu-Ala 二肽，大幅提升 N 端序列均一性！"
            part["summaryEn"] = "P. pastoris α-factor secretion leader without the EAEA Ste13 spacer, preventing N-terminal Glu-Ala heterogeneity from incomplete Ste13 processing."
        else:
            part["summaryZh"] = "畢赤酵母標準 α-Factor 分泌訊號肽（含 EAEA 間隔）：保留完整 Kex2 與 Ste13 切割位點，對多數異源蛋白提供穩定高效率胞外分泌。"
            part["summaryEn"] = "Standard P. pastoris α-factor secretion leader retaining the EAEA Ste13 spacer for reliable Kex2 cleavage and robust extracellular secretion."
        part["usageZh"] = "接於啟動子與目標 CDS 之間；若目標蛋白對 N 端殘留胺基酸敏感請選用 noEAEA 版本。"
        part["usageEn"] = "Place between promoter and CDS; choose the noEAEA variant when exact native N-termini are critical."
        part["specsZh"], part["specsEn"] = sp_zh, sp_en
        return True

    if "kex2" in low:
        sp_zh.update({"蛋白酶切位": "高基氏體 Kex2 / Ste13 切位", "辨識序列": "KR↓ / EAEA↓", "用途": "分泌路徑內自動切除前導訊號"})
        sp_en.update({"Protease Site": "Golgi Kex2 / Ste13 Cleavage", "Motif": "KR↓ / EAEA↓", "Role": "In vivo secretion leader processing"})
        part["summaryZh"] = "酵母高基氏體內源蛋白酶 Kex2 / Ste13 柔性切割連接子（T2C_flex_Kex2_Ste13cut）：蛋白分泌經高基氏體時自動切離上游前導肽，釋放無標籤成熟蛋白。"
        part["summaryEn"] = "Flexible linker with yeast Golgi Kex2/Ste13 cleavage sites for automatic in vivo removal of secretion leaders during export."
        part["usageZh"] = "置於分泌訊號肽與目標蛋白之間，利用酵母內源高基氏體蛋白酶在分泌同時完成切割。"
        part["usageEn"] = "Place between secretion leader and target CDS for automatic in vivo leader cleavage during Golgi transit."
        part["specsZh"], part["specsEn"] = sp_zh, sp_en
        return True

    if any(k in low for k in ("scaur1", "sclys2", "scmet17")):
        m_extra = {
            "scaur1": ("ScAUR1-C (金擔子素 A 抗性)", "ScAUR1-C (Aureobasidin A)", "顯性抗黴菌劑標記（Aureobasidin A），免營養缺陷背景且背景極低。", "Dominant Aureobasidin A resistance marker working in prototrophic yeast with ultra-low background."),
            "sclys2": ("ScLYS2 (離胺酸營養缺陷型)", "ScLYS2 (Lysine auxotrophy)", "補救 lys2Δ0 營養缺陷型釀酒酵母（SD-Lys 篩選），亦支援 α-胺基己二酸反篩選。", "Complements lys2Δ0 auxotrophy on SD-Lys media; also supports α-aminoadipate counter-selection."),
            "scmet17": ("ScMET17 (甲硫胺酸營養缺陷型)", "ScMET17 (Methionine auxotrophy)", "補救 met15Δ0 / met17Δ0 營養缺陷型釀酒酵母（如 BY4741 常用背景，SD-Met 篩選）。", "Complements met15Δ0/met17Δ0 auxotrophy (standard in BY4741) on SD-Met media."),
        }
        for mk, (mt_zh, mt_en, md_zh, md_en) in m_extra.items():
            if mk in low:
                sp_zh.update({"篩選標記": mt_zh, "適用宿主": "S. cerevisiae"})
                sp_en.update({"Selection Marker": mt_en, "Host": "S. cerevisiae"})
                part["summaryZh"] = f"Open Yeast 篩選標記 {mt_zh}：{md_zh}"
                part["summaryEn"] = f"Open Yeast selection marker {mt_en}: {md_en}"
                part["usageZh"] = "於酵母 MoClo 組裝中作為篩選標記使用，搭配對應缺陷或抗生素平板篩選轉形株。"
                part["usageEn"] = "Use as yeast selection marker on matching drop-out or Aureobasidin A plates."
                part["specsZh"], part["specsEn"] = sp_zh, sp_en
                return True

    if re.match(r"(sc|pp)-p[a-z0-9]+", low):
        prom_notes = {
            "ptdh3": ("極強組成型啟動子 (約 100% 基準)", "Ultra-strong constitutive (~100% benchmark)"),
            "padh1": ("強組成型啟動子 (乙醇脫氫酶)", "Strong constitutive (alcohol dehydrogenase)"),
            "prpl18b": ("中高強度核糖體蛋白組成型啟動子", "Medium-high constitutive ribosomal promoter"),
            "psac6": ("中等強度組成型啟動子", "Medium constitutive promoter"),
            "phis3": ("中弱強度管家啟動子 (HIS3)", "Medium-weak housekeeping promoter (HIS3)"),
            "pleu2": ("中等強度管家啟動子 (LEU2)", "Medium housekeeping promoter (LEU2)"),
            "ptrp1": ("弱強度管家啟動子 (TRP1)", "Weak housekeeping promoter (TRP1)"),
            "pura3": ("中弱強度管家啟動子 (URA3)", "Medium-weak housekeeping promoter (URA3)"),
            "pmfa1": ("交配型特異性啟動子 (MATa 特異)", "Mating-type specific promoter (MATa)"),
            "pmf2": ("交配訊息素相關啟動子 (MFα2)", "Mating pheromone promoter (MFα2)"),
            "pmfalpha2": ("交配型特異性啟動子 (MATα 特異)", "Mating-type specific promoter (MATα)"),
            "pste5": ("訊息素 MAPK 路徑支架蛋白啟動子", "Pheromone MAPK pathway promoter (STE5)"),
        }
        p_id = low.split("-", 1)[1]
        note_zh, note_en = prom_notes.get(p_id, ("釀酒酵母模組化啟動子", "S. cerevisiae modular promoter"))
        sp_zh.update({"適用宿主": "S. cerevisiae", "啟動子特性": note_zh})
        sp_en.update({"Host": "S. cerevisiae", "Promoter Profile": note_en})
        part["summaryZh"] = f"Open Yeast 釀酒酵母啟動子 {name}（{note_zh}），用於精準調控酵母單基因或多基因路徑表現強度。"
        part["summaryEn"] = f"Open Yeast S. cerevisiae promoter {name} ({note_en}) for tuning single-gene or metabolic pathway expression."
        part["usageZh"] = "於 OYC BsaI 組裝中置於啟動子槽位，依目標基因表現需求挑選合適強度階梯（如 pTDH3 最強 → pRPL18B → pSAC6 → pURA3/pTRP1）。"
        part["usageEn"] = "Assemble in the OYC promoter slot; choose along the expression ladder (pTDH3 strongest → pRPL18B → pSAC6 → pURA3/pTRP1)."
        part["specsZh"], part["specsEn"] = sp_zh, sp_en
        return True

    if re.match(r"(sc|pp)-t[a-z0-9]+", low):
        org = "P. pastoris (畢赤酵母)" if low.startswith("pp-") else "S. cerevisiae (釀酒酵母)"
        org_en = "P. pastoris" if low.startswith("pp-") else "S. cerevisiae"
        sp_zh.update({"適用宿主": org, "元件類型": "真核酵母轉錄終止子 (3' UTR + polyA)"})
        sp_en.update({"Host": org_en, "Part Type": "Yeast Terminator (3' UTR + polyA)"})
        part["summaryZh"] = f"Open Yeast {org} 轉錄終止子 {name}：提供 mRNA 3' 端聚腺苷酸化與穩定化訊號，不同酵母終止子（如 tENO2 / tTDH1 / tSSA1 / tPRM9）可進一步微調 mRNA 半衰期與蛋白產量。"
        part["summaryEn"] = f"Open Yeast {org_en} transcriptional terminator {name} providing 3' polyadenylation and mRNA stabilization to fine-tune expression."
        part["usageZh"] = "置於目標蛋白 CDS 下游（終止子槽位），多基因組裝時建議為各 TU 搭配不同酵母終止子以避免同源重組刪除。"
        part["usageEn"] = "Place downstream of target CDS; use distinct terminators across multi-TU constructs to prevent homologous recombination."
        part["specsZh"], part["specsEn"] = sp_zh, sp_en
        return True

    if "gs_flex" in low or "yr5" in low:
        sp_zh.update({"元件類型": "酵母密碼子最佳化融合標籤/連接子", "槽位": name.split("_")[0]})
        sp_en.update({"Part Type": "Yeast-Optimized Linker / Tag", "Slot": name.split("_")[0]})
        if "gs_flex" in low:
            part["summaryZh"] = f"Open Yeast 酵母密碼子最佳化甘胺酸-絲胺酸柔性連接子（{name}），分隔融合蛋白結構域避免立體阻礙。"
            part["summaryEn"] = f"Yeast-optimized flexible Gly-Ser linker ({name}) separating fusion protein domains to preserve folding."
        else:
            part["summaryZh"] = f"Open Yeast 酵母密碼子最佳化矽藻 R5 矽化自組裝胜肽（{name}），可於中性條件將融合酵素固定於二氧化矽奈米粒中。"
            part["summaryEn"] = f"Yeast-optimized diatom R5 silaffin peptide ({name}) enabling mild biosilica enzyme immobilization."
        part["usageZh"] = "於 OYC MoClo 組裝中置於融合標籤/連接子槽位。"
        part["usageEn"] = "Assemble in the OYC fusion tag/linker slot."
        part["specsZh"], part["specsEn"] = sp_zh, sp_en
        return True

    return False


def apply_vector_enrichment(part):
    """Apply tailored differentiation to JUMP, STK, and OYC cloning parts."""
    sub = part.get("subcategory")
    if sub == "jump":
        return enrich_jump(part)
    if sub == "stk":
        return enrich_stk(part)
    if sub == "oyc":
        return enrich_oyc(part)
    return False
