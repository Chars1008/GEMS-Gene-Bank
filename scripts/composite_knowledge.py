# -*- coding: utf-8 -*-
"""
Curated Composite Parts & Multi-Part Constructs Knowledge Base for GEMS Gene Bank.
Verified against iGEM Registry API (/v1/parts/{uuid}/composition), plasmid DNA
sequence motif/ORF analysis, and GEMS-Taiwan experimental assembly records:
  - GEMS-Taiwan 2026 (ReLEAF): Type IIS Golden Gate (SubtiToolKit EcoFlex)
  - GEMS-Taiwan 2025 TPA circuit: Type IIS Golden Gate Assembly
  - GEMS-Taiwan 2024 (Mosquito Biocontrol): Gibson Assembly into pET-28a(+)
  - GEMS-Taiwan 2022–2023: Historical team constructs (2022 uses pET28a RBS / B1006)

Total curated SBOL architectures: 78 parts
  - 67 full Composite Parts / TUs (category = 'composite')
  - 11 fusion cassettes / multi-gene operons (keep original category + SBOL diagram)
"""


def _c(role, name, role_zh, role_en, desc_zh, desc_en, part_id="", note_zh="", note_en=""):
    item = {
        "role": role,
        "name": name,
        "roleZh": role_zh,
        "roleEn": role_en,
        "descZh": desc_zh,
        "descEn": desc_en,
    }
    if part_id:
        item["partId"] = part_id
    if note_zh:
        item["noteZh"] = note_zh
    if note_en:
        item["noteEn"] = note_en
    return item


# =====================================================================
# Reusable Verified Sub-Components
# =====================================================================
def _pcpcG2_veg():
    return _c(
        "promoter", "PcpcG2-veg", "綠光誘導啟動子", "Green-light inducible promoter",
        "改良型綠光誘導啟動子（BBa_26GJIT8W），結合藍綠菌 cpcG2 操縱區與枯草桿菌 Pveg 核心區，受磷酸化 CcaR 活化啟動轉錄。",
        "Engineered green-light inducible promoter (BBa_26GJIT8W) combining cyanobacterial cpcG2 operator with B. subtilis Pveg core, activated by phospho-CcaR.",
        part_id="BBa_26GJIT8W", note_zh="綠光 (535 nm) 啟動開關", note_en="Green-light (535 nm) ON switch"
    )


def _pveg():
    return _c(
        "promoter", "Pveg (K143012)", "枯草桿菌組成型強啟動子", "B. subtilis strong constitutive promoter",
        "枯草桿菌經典 σA 依賴型組成型強啟動子（BBa_K143012 / STK028），於對數生長期穩定驅動高量轉錄。",
        "Classic B. subtilis σA-dependent strong constitutive promoter (BBa_K143012 / STK028) driving high steady transcription.",
        part_id="STK028", note_zh="持續開啟 (Constitutive)", note_en="Always-ON constitutive drive"
    )


def _eebd_rbs0():
    return _c(
        "rbs", "EEBD-RBS0", "雙順反子絕緣 RBS", "Bicistronic insulated RBS",
        "SubtiToolKit / EcoFlex 雙順反子絕緣型核糖體結合位（BBa_26V6CPEV），消除啟動子 5' UTR 序列脈絡干擾，確保枯草桿菌穩定高效率轉譯。",
        "Bicistronic insulated RBS (BBa_26V6CPEV, EcoFlex standard) eliminating 5' UTR context effects for reliable high translation in B. subtilis.",
        part_id="BBa_26V6CPEV", note_zh="絕緣高強度轉譯", note_en="Context-insulated translation"
    )


def _rbs0():
    return _c(
        "rbs", "RBS0 (26OSLRE4)", "標準枯草桿菌 RBS", "Standard B. subtilis RBS",
        "枯草桿菌標準單順反子核糖體結合位（BBa_26OSLRE4，EcoFlex 0B 模組），提供穩定中等至高強度轉譯起始。",
        "Standard monocistronic B. subtilis RBS (BBa_26OSLRE4, EcoFlex 0B) for reliable translation initiation.",
        note_zh="標準轉譯起始", note_en="Standard translation initiation"
    )


def _csn_sp():
    return _c(
        "signal", "Csn SP", "幾丁聚醣酶分泌訊號肽", "Chitosanase secretion signal peptide",
        "源自枯草桿菌幾丁聚醣酶（Csn）之 Sec 路徑 N 端分泌訊號肽（STK331），引導融合蛋白穿膜分泌至胞外培養液。",
        "Sec-pathway N-terminal signal peptide from B. subtilis chitosanase (STK331), directing extracellular secretion.",
        part_id="STK331", note_zh="Sec 路徑胞外分泌導引", note_en="Sec-pathway extracellular export"
    )


def _samyq_sp():
    return _c(
        "signal", "SamyQ SP", "澱粉酶分泌訊號肽", "AmyQ secretion signal peptide",
        "源自解澱粉芽孢桿菌 α-澱粉酶（AmyQ）之高效 Sec 分泌訊號肽（STK330），為枯草桿菌常用強效胞外分泌導引標籤。",
        "High-efficiency Sec-pathway signal peptide from B. amyloliquefaciens α-amylase (STK330) for robust extracellular secretion.",
        part_id="STK330", note_zh="高效 AmyQ 胞外分泌導引", note_en="High-yield AmyQ secretion"
    )


def _histag():
    return _c(
        "tag", "6×His-tag", "C 端親和純化標籤", "C-terminal affinity tag",
        "接於目標蛋白 C 端之六組胺酸標籤，供 Western Blot（anti-His）定量與 Ni-NTA 親和層析純化。",
        "C-terminal hexahistidine tag enabling anti-His Western Blot detection and Ni-NTA affinity purification.",
        note_zh="WB 偵測與 Ni-NTA 純化", note_en="WB detection & Ni-NTA purification"
    )


def _myctag():
    return _c(
        "tag", "Myc-tag", "C 端抗原決定基標籤", "C-terminal epitope tag",
        "源自人類 c-Myc 之 10 胺基酸短標籤（EQKLISEEDL），專供 anti-Myc 抗體進行 Western Blot 與免疫偵測。",
        "10-aa epitope tag (EQKLISEEDL) for specific anti-Myc Western Blot and immunoassay detection.",
        note_zh="anti-Myc 免疫偵測標籤", note_en="anti-Myc immunoassay tag"
    )


def _b0015():
    return _c(
        "terminator", "BBa_B0015", "雙重轉錄終止子", "Double transcriptional terminator",
        "經典雙重轉錄終止子（BBa_B0010 + BBa_B0012），具 >98% 終止效率，防止 RNA 聚合酶通讀干擾下游轉錄單元。",
        "Classic double terminator (BBa_B0010 + BBa_B0012) providing >98% termination efficiency against read-through.",
        part_id="BBa_J428092", note_zh="高效率雙重終止 (>98%)", note_en="High-efficiency double terminator"
    )


def _b1006():
    return _c(
        "terminator", "BBa_B1006", "合成內在終止子", "Synthetic intrinsic terminator",
        "高效率大腸桿菌內在型轉錄終止子（約 99% 終止效率，40 bp），用於表現裝置尾端乾淨截斷 mRNA。",
        "Compact 40-bp synthetic E. coli intrinsic terminator (~99% efficiency) for clean transcription termination.",
        note_zh="高效內在轉錄終止", note_en="Intrinsic E. coli terminator"
    )


def _l3s2p21():
    return _c(
        "terminator", "L3S2P21", "超強合成終止子", "Ultra-strong synthetic terminator",
        "Chen et al. (2013) 篩選之頂尖合成轉錄終止子（BBa_K2486008 / STK077），於大腸桿菌與枯草桿菌皆具極高終止強度。",
        "Top-performing synthetic terminator from Chen et al. (2013) (BBa_K2486008 / STK077) with ultra-strong termination.",
        part_id="STK077", note_zh="超強合成終止子", note_en="Ultra-strong terminator"
    )


def _b0034():
    return _c(
        "rbs", "BBa_B0034", "標準強 RBS", "Standard strong RBS",
        "iGEM 最經典單順反子強效 RBS（AAAGAGGAGAAA，源自 Elowitz repressilator），廣泛作為原核基準轉譯強度參考。",
        "Classic monocistronic strong RBS (AAAGAGGAGAAA) from the Elowitz repressilator, standard prokaryotic translation benchmark.",
        part_id="BBa_J435364", note_zh="經典強效核糖體結合位", note_en="Classic strong RBS"
    )


def _b0032():
    return _c(
        "rbs", "BBa_B0032", "中等強度 RBS", "Medium-strength RBS",
        "iGEM 標準中等強度 RBS（TCACACAGGAAAG，約為 B0034 強度之 30%），用於微調蛋白表現量避免代謝負擔。",
        "Standard medium-strength RBS (TCACACAGGAAAG, ~30% of B0034), tuning expression to avoid metabolic burden.",
        part_id="BBa_J435374", note_zh="中強度轉譯調控", note_en="Medium-strength translation"
    )


def _b0030():
    return _c(
        "rbs", "BBa_B0030", "強效 RBS (B0030)", "Strong RBS (BBa_B0030)",
        "經典強效單順反子 RBS（ATTAAAGAGGAGAAA），用於雙順反子操作子中驅動第二基因高效轉譯。",
        "Classic strong monocistronic RBS (ATTAAAGAGGAGAAA), driving efficient translation of the downstream ORF in bicistronic operons.",
        note_zh="雙順反子強效 RBS", note_en="Strong bicistronic RBS"
    )


def _pet28a_rbs():
    return _c(
        "rbs", "pET28a RBS", "pET-28a(+) RBS + 5' UTR", "pET-28a(+) RBS + 5' UTR",
        "源自 pET-28a(+) 表現載體之 T7 gene 10 強效 RBS 與 5' UTR（BBa_K4137015），於大腸桿菌提供極高轉譯起始效率。",
        "High-efficiency T7 gene 10 RBS + 5' UTR from pET-28a(+) (BBa_K4137015) for robust E. coli translation.",
        part_id="BBa_K4137015", note_zh="pET-28a(+) 強效轉譯起始", note_en="pET-28a(+) strong RBS"
    )


def _riboj():
    return _c(
        "insulator", "RiboJ", "核酶 mRNA 絕緣子", "RiboJ Ribozyme Insulator",
        "sTRSV 錘頭狀核酶＋23-nt 髮夾絕緣子：轉錄後自動切除上游啟動子變異 5' UTR，消除啟動子與 RBS 間之脈絡干擾。",
        "Self-cleaving sTRSV hammerhead ribozyme + 23-nt hairpin insulator that removes variable 5' UTR context between promoter and RBS.",
        part_id="BBF10K_003413", note_zh="自切割 5' UTR 絕緣子", note_en="Self-cleaving 5' insulator"
    )


# Helper for GEMS-Taiwan 2026 ReLEAF Protectant TU variants
def _make_releaf_tu(prom_kind, sp_kind, cds_name, cds_id, fusion_id, cds_zh, cds_en, cds_note_zh, cds_note_en):
    prom = _pcpcG2_veg() if prom_kind == "green" else _pveg()
    sp = _csn_sp() if sp_kind == "Csn" else _samyq_sp()
    cds = _c("cds", cds_name, "植物抗逆境功能蛋白", "Plant stress-protectant CDS", cds_zh, cds_en, part_id=cds_id, note_zh=cds_note_zh, note_en=cds_note_en)
    if prom_kind == "green":
        sum_zh = f"GEMS-Taiwan 2026 (ReLEAF) 綠光誘導分泌型植物保護轉錄單元：以 PcpcG2-veg 搭配 EEBD-RBS0 與 {sp_kind} 分泌訊號，於綠光照射下在枯草桿菌胞外分泌 {cds_name}（融合卡匣 {fusion_id}）。"
        sum_en = f"GEMS-Taiwan 2026 (ReLEAF) green-light inducible secretion TU: drives extracellular secretion of {cds_name} ({fusion_id}) in B. subtilis via PcpcG2-veg, EEBD-RBS0, and {sp_kind} signal peptide."
        mech_zh = f"照綠光 (~535 nm) 活化 CcaS/CcaR → 啟動 PcpcG2-veg → 經 EEBD-RBS0 絕緣轉譯與 {sp_kind} 分泌 {cds_name}-6×His 至胞外。須與 PCB 模組 (BBa_26XZYM10) 及 CcaS/CcaR 光受體共同表現。"
        mech_en = f"Green light (~535 nm) activates CcaS/CcaR → triggers PcpcG2-veg → exports {cds_name}-6×His via {sp_kind}. Requires co-expression of PCB (BBa_26XZYM10) and CcaS/CcaR modules."
        use_zh = "採 SubtiToolKit EcoFlex Golden Gate (BsaI/BsmBI) 組裝；作為 ReLEAF 光遺傳迴路 Level 1 輸出模組，需與 CcaS (BBa_261XH2RS)、CcaR (BBa_26BDO8AQ) 及 PCB (BBa_26XZYM10) 串聯測試。"
        use_en = "Assembled via SubtiToolKit EcoFlex Golden Gate (BsaI/BsmBI); pair as a Level 1 output TU with CcaS (BBa_261XH2RS), CcaR (BBa_26BDO8AQ), and PCB (BBa_26XZYM10)."
    else:
        sum_zh = f"GEMS-Taiwan 2026 (ReLEAF) 組成型分泌保護蛋白轉錄單元：以強啟動子 Pveg 搭配 EEBD-RBS0 與 {sp_kind} 訊號肽，於枯草桿菌持續分泌 {cds_name}（融合卡匣 {fusion_id}）。"
        sum_en = f"GEMS-Taiwan 2026 (ReLEAF) constitutive protectant secretion TU: continuously secretes {cds_name} ({fusion_id}) in B. subtilis using Pveg, EEBD-RBS0, and {sp_kind} signal peptide."
        mech_zh = f"無須光照誘導，由 Pveg (BBa_K143012) 持續驅動轉錄，經 EEBD-RBS0 (BBa_26V6CPEV) 與 {sp_kind} 將 {cds_name}-6×His 分泌至胞外，作為分泌產率與抗逆境活性對照基準。"
        mech_en = f"Constitutively transcribed by Pveg (BBa_K143012), translated via EEBD-RBS0 (BBa_26V6CPEV), and exported via {sp_kind} as {cds_name}-6×His for secretion and functional benchmarks."
        use_zh = "採 EcoFlex Golden Gate 組裝；可直接轉形至枯草桿菌（如 WB800N 蛋白酶缺陷株）進行 anti-His Western Blot 胞外分泌量定量與活體植物保護效能評估。"
        use_en = "Assembled via EcoFlex Golden Gate; transform into B. subtilis (e.g., WB800N) for anti-His Western Blot quantification and plant protection benchmarks."
    return {
        "summaryZh": sum_zh,
        "summaryEn": sum_en,
        "mechanismZh": mech_zh,
        "mechanismEn": mech_en,
        "usageZh": use_zh,
        "usageEn": use_en,
        "overhangs": ["GGAG", "TACT", "AATG", "GCTT", "CGCT"],
        "components": [prom, _eebd_rbs0(), sp, cds, _histag(), _b0015()],
    }


# Helper for GEMS-Taiwan 2026 Secretion Fusion Cassettes (keep in 'enzymes' + add SBOL!)
def _make_releaf_fusion(sp_kind, cds_name, cds_id, cds_zh, cds_en, cds_note_zh, cds_note_en):
    sp = _csn_sp() if sp_kind == "Csn" else _samyq_sp()
    return {
        "forceCategory": False,
        "summaryZh": f"GEMS-Taiwan 2026 (ReLEAF) 分泌型保護蛋白融合卡匣（{sp_kind}-{cds_name}-6×His）：將枯草桿菌 {sp_kind} 分泌訊號肽、植物保護蛋白 {cds_name} 與 C 端 6×His 標籤預先融合，可直接與 Pveg / PcpcG2-veg 啟動子及 EEBD-RBS0 進行 EcoFlex Golden Gate 組裝。",
        "summaryEn": f"GEMS-Taiwan 2026 (ReLEAF) secreted protectant fusion cassette ({sp_kind}-{cds_name}-6×His): fuses B. subtilis {sp_kind} signal peptide, {cds_name}, and C-terminal 6×His tag for EcoFlex Golden Gate TU assembly.",
        "mechanismZh": f"此元件為無啟動子之 CDS 融合模組（Signal Peptide + {cds_name} + 6×His），須裝入含啟動子（如 Pveg 或 PcpcG2-veg）、EEBD-RBS0 (BBa_26V6CPEV) 與 B0015 終止子之 Level 1 轉錄單元方可表現與分泌。",
        "mechanismEn": f"Promoterless secreted-CDS fusion module (Signal Peptide + {cds_name} + 6×His); assemble with a promoter (Pveg or PcpcG2-veg), EEBD-RBS0 (BBa_26V6CPEV), and B0015 into a Level 1 TU for expression.",
        "usageZh": "作為 EcoFlex Type IIS (BsaI) 0C 編碼模組，與 0A 啟動子、0B RBS (EEBD-RBS0) 及 0D 終止子一步組裝成完整分泌轉錄單元。",
        "usageEn": "Assemble as an EcoFlex Type IIS (BsaI) 0C CDS part with 0A promoter, 0B EEBD-RBS0, and 0D terminator.",
        "components": [
            sp,
            _c("cds", cds_name, "植物抗逆境功能蛋白", "Plant stress-protectant CDS", cds_zh, cds_en, part_id=cds_id, note_zh=cds_note_zh, note_en=cds_note_en),
            _histag(),
        ],
    }


# Helper for 2018 InterLab Test Devices (100% Registry + DNA verified!)
def _make_interlab_2018(dev_label, prom_id, prom_name, prom_rel, rbs_type, is_pos=False):
    tag_zh = "陽性校正基準（RPU = 1.0）" if is_pos else f"測試裝置 {dev_label}"
    tag_en = "Positive Reference Control (RPU = 1.0)" if is_pos else f"Test Device {dev_label}"
    rbs_comp = _b0032() if rbs_type == "B0032" else _b0034()
    rbs_label = "BBa_B0032" if rbs_type == "B0032" else "BBa_B0034"
    return {
        "summaryZh": f"iGEM 2018 InterLab 國際校正標準{tag_zh}：官方組成為 Anderson 啟動子 {prom_name}（相對強度 {prom_rel}）＋ {rbs_label} ＋ GFPmut3b (BBa_E0040) ＋ BBa_B0015 雙終止子，用於跨實驗室 MEFL/RPU 螢光定量校正。",
        "summaryEn": f"iGEM 2018 InterLab {tag_en}: Registry-verified composition {prom_name} (rel. strength {prom_rel}) + {rbs_label} + GFPmut3b (BBa_E0040) + BBa_B0015 for cross-lab MEFL/RPU calibration.",
        "mechanismZh": f"由組成型啟動子 {prom_name} 持續轉錄 GFPmut3b mRNA，經 {rbs_label} 調控轉譯強度並由 B0015 (B0010+B0012) 終止；將其螢光值與標準螢光素（Fluorescein）曲線及 BBa_I20270 對照，即可換算為 MEFL 單位。",
        "mechanismEn": f"Constitutive {prom_name} transcribes GFPmut3b, translated via {rbs_label} and terminated by B0015 (B0010+B0012); normalize against fluorescein standards and BBa_I20270 to obtain MEFL/RPU.",
        "usageZh": "於大腸桿菌 DH5α / MG1655 中與陰性對照及另外 5 組 InterLab 裝置同步培養，量測 OD600 與綠色螢光（Ex 485 / Em 510 nm）建立標準校正曲線。",
        "usageEn": "Culture in E. coli DH5α/MG1655 alongside negative control and sibling InterLab devices; measure OD600 and green fluorescence (Ex 485 / Em 510 nm).",
        "components": [
            _c("promoter", prom_name, "組成型 Anderson 啟動子", "Constitutive Anderson promoter",
               f"Anderson 啟動子庫成員（相對強度約 {prom_rel}），決定此校正裝置的轉錄起始速率。",
               f"Anderson library constitutive promoter (relative strength ~{prom_rel}), setting the transcription rate of this calibration device.",
               part_id=prom_id, note_zh=f"相對強度 {prom_rel}", note_en=f"Rel. strength {prom_rel}"),
            rbs_comp,
            _c("cds", "GFPmut3b (E0040)", "綠色螢光報導蛋白", "Green fluorescent reporter",
               "快速成熟綠色螢光蛋白（Ex 501 / Em 511 nm），為 iGEM InterLab 國際標準化定量指定報導基因。",
               "Fast-maturing green fluorescent protein (Ex 501 / Em 511 nm), the standard reporter for iGEM InterLab calibration.",
               part_id="BBa_J119040", note_zh="Ex 501 / Em 511 nm", note_en="Ex 501 / Em 511 nm"),
            _b0015(),
        ],
    }


# Helper for 2022 InterLab Double Constructs (Registry verified: TU1 + J428205 + CDS2 + J428208)
def _make_interlab_dc(tu1_id, tu1_name, c1_color_zh, c1_color_en, c2_name, c2_id, c2_color_zh, c2_color_en):
    return {
        "summaryZh": f"iGEM 2022 InterLab 雙色串聯校正裝置（Double Construct）：官方組成為上游單色 TU1（{tu1_id}，{tu1_name}，含 J23101+RiboJ+B0032）串聯下游絕緣啟動子 J428205、{c2_name}（{c2_color_zh}）與終止子 J428208，用於量化雙基因負擔與雙色光譜補償。",
        "summaryEn": f"iGEM 2022 InterLab Dual-Color Construct: Registry-verified tandem assembly of TU1 ({tu1_id}, {tu1_name} with J23101+RiboJ+B0032) followed by insulated promoter J428205, {c2_name} ({c2_color_en}), and terminator J428208.",
        "mechanismZh": f"上游 TU1（{tu1_id}）以 J23101+RiboJ+B0032 表現 {tu1_name}（{c1_color_zh}）並由 J428207 終止；下游 TU2 以 J428205（含絕緣子）驅動 {c2_name}（{c2_color_zh}）並由 J428208 終止，可精準評估多基因資源競爭與螢光串擾。",
        "mechanismEn": f"Upstream TU1 ({tu1_id}) expresses {tu1_name} ({c1_color_en}) via J23101+RiboJ+B0032 and terminator J428207; downstream TU2 drives {c2_name} ({c2_color_en}) via J428205 and terminator J428208.",
        "usageZh": "搭配單色陽性對照（BBa_J428101 mCherry、BBa_J428102 GFPmut3b）與陰性對照（BBa_J428100）同步於流式細胞儀或盤式測讀儀量測雙通道螢光。",
        "usageEn": "Measure alongside single-color positive controls (BBa_J428101, BBa_J428102) and negative control (BBa_J428100) on a flow cytometer or plate reader.",
        "components": [
            _c("module", f"{tu1_name} TU1", f"上游完整報導 TU1 ({c1_color_zh})", f"Upstream Reporter TU1 ({c1_color_en})",
               f"官方次模組 {tu1_id}：內含 BBa_J23101 + RiboJ 絕緣子 + BBa_B0032 + {tu1_name} + 終止子 BBa_J428207。",
               f"Official sub-module {tu1_id} containing BBa_J23101 + RiboJ + BBa_B0032 + {tu1_name} + terminator BBa_J428207.",
               part_id=tu1_id if tu1_id != "BBa_J428103" else "", note_zh=f"TU1 · {c1_color_zh}", note_en=f"TU1 · {c1_color_en}"),
            _c("promoter", "BBa_J428205", "TU2 絕緣啟動子＋RBS", "TU2 Insulated Promoter + RBS",
               "InterLab 2022 下游專用絕緣啟動子—核酶—RBS 複合模組（BBa_J428205），確保 TU2 轉錄與轉譯不受上游序列干擾。",
               "InterLab 2022 insulated promoter–ribozyme–RBS module (BBa_J428205) for independent TU2 expression.",
               note_zh="TU2 絕緣啟動與轉譯", note_en="TU2 insulated drive"),
            _c("cds", c2_name, f"下游報導蛋白 ({c2_color_zh})", f"Downstream Reporter ({c2_color_en})",
               f"位於下游 TU2 之{c2_color_zh}螢光報導基因，與上游 {tu1_name} 同步表現以校正雙色光譜與細胞負擔。",
               f"Downstream TU2 {c2_color_en} fluorescent reporter co-expressed with {tu1_name} for dual-color calibration.",
               part_id=c2_id, note_zh=f"TU2 · {c2_color_zh}", note_en=f"TU2 · {c2_color_en}"),
            _c("terminator", "BBa_J428208", "TU2 專用合成終止子", "TU2 Synthetic Terminator",
               "InterLab 2022 下游專用高效終止子（BBa_J428208），與上游 J428207 正交避免同源重組缺失。",
               "Orthogonal InterLab 2022 terminator (BBa_J428208) preventing homologous recombination with upstream J428207.",
               note_zh="正交尾端終止子", note_en="Orthogonal terminal stop"),
        ],
    }


# Helper for Asimov P1 Dual-TU Mammalian Reference / Process Control Plasmids (ORF-verified!)
def _make_asimov_p1(prom_name, prom_id, prom_zh, prom_en, prom_note_zh, prom_note_en, is_ref=False):
    kind_zh = "參考標準質體 (Reference)" if is_ref else "製程對照質體 (Process Control)"
    kind_en = "Reference Plasmid" if is_ref else "Process Control Plasmid"
    return {
        "summaryZh": f"Asimov 哺乳動物細胞 P1 {kind_zh}（{prom_name}）：經 DNA 序列驗證為雙轉錄單元質體，同時攜帶「{prom_name} → EYFP/mVenus」與「PGK → TagBFP → bGH polyA」兩套完整表現單元，用於跨批次轉染效率與啟動子強度歸一化。",
        "summaryEn": f"Asimov mammalian P1 {kind_en} ({prom_name}): sequence-verified dual-TU plasmid carrying [{prom_name} → EYFP/mVenus] plus an internal [PGK → TagBFP → bGH polyA] transfection reference.",
        "mechanismZh": f"TU1 以 {prom_name} 啟動子表現黃色螢光 EYFP/mVenus（量測目標啟動子強度）；同一質體上的 TU2 以中強度管家啟動子 PGK 表現藍色螢光 TagBFP（bGH polyA 終止），作為單細胞質體拷貝數與轉染效率內參。",
        "mechanismEn": f"TU1 expresses EYFP/mVenus under {prom_name} to benchmark promoter strength, while TU2 on the same plasmid expresses TagBFP under PGK + bGH polyA as an internal transfection-copy reference.",
        "usageZh": "於 HEK293T / CHO 哺乳動物細胞迴路實驗中作為 P1 標準內控質體，以 YFP/BFP 比值校正轉染效率差異與儀器漂移。",
        "usageEn": "Include as the P1 control in HEK293T/CHO assays; normalize YFP/BFP ratios to correct for transfection efficiency and instrument drift.",
        "components": [
            _c("promoter", prom_name, prom_zh, prom_en,
               f"驅動 TU1 黃色螢光報導蛋白之哺乳動物啟動子（{prom_name}）。",
               f"Mammalian promoter ({prom_name}) driving the TU1 yellow fluorescent reporter.",
               part_id=prom_id, note_zh=prom_note_zh, note_en=prom_note_en),
            _c("cds", "EYFP / mVenus", "黃色螢光報導蛋白 (TU1)", "Yellow Fluorescent Protein (TU1)",
               "經 DNA 序列翻譯確認之 Kozak–EYFP/mVenus（Ex 514 / Em 527 nm），反映上游啟動子轉錄強度。",
               "Sequence-verified Kozak–EYFP/mVenus (Ex 514 / Em 527 nm) reporting TU1 promoter activity.",
               part_id="BBa_J433012", note_zh="TU1 · Ex 514 / Em 527 nm", note_en="TU1 · Ex 514 / Em 527 nm"),
            _c("terminator", "polyA (TU1)", "TU1 真核終止訊號", "TU1 Eukaryotic polyA",
               "穩定 TU1 黃光報導 mRNA 並阻隔與下游 TU2 之間的轉錄通讀。",
               "Stabilizes TU1 YFP mRNA and insulates against read-through into TU2.",
               note_zh="TU1 mRNA 加尾終止", note_en="TU1 polyA termination"),
            _c("promoter", "PGK", "磷酸甘油酸激酶啟動子 (TU2)", "PGK Housekeeping Promoter (TU2)",
               "中強度低負擔管家啟動子，穩定驅動第二轉錄單元之轉染內參標記。",
               "Moderate housekeeping promoter driving the internal transfection marker.",
               note_zh="低負擔內參啟動子", note_en="Low-burden reference drive"),
            _c("cds", "TagBFP", "藍色螢光轉染內參 (TU2)", "Blue Transfection Marker (TU2)",
               "經 DNA 序列翻譯確認之 230 aa 單體藍螢光蛋白 TagBFP（Ex 402 / Em 457 nm），標記成功轉染之細胞群。",
               "Sequence-verified 230-aa monomeric TagBFP (Ex 402 / Em 457 nm) gating transfected cells.",
               part_id="BBa_J433011", note_zh="TU2 · Ex 402 / Em 457 nm", note_en="TU2 · Ex 402 / Em 457 nm"),
            _c("terminator", "bGH polyA", "牛生長激素聚腺苷酸訊號", "Bovine Growth Hormone polyA",
               "經 DNA 序列驗證之高效哺乳動物 bGH polyA 訊號，確保高穩定性 mRNA 與強訊號輸出。",
               "Sequence-verified high-efficiency bovine growth hormone (bGH) polyA signal.",
               note_zh="高效 bGH polyA 終止", note_en="High-efficiency bGH polyA"),
        ],
    }


COMPOSITE_DB = {
    # =====================================================================
    # 1. GEMS-Taiwan 2026 (ReLEAF — EcoFlex Golden Gate) — 17 Full TUs
    # =====================================================================
    "BBa_260MVA1K": {
        "summaryZh": "GEMS-Taiwan 2026 (ReLEAF) 完整 Level 2 綠光調控分泌系統：官方整合 PCB 合成模組 (BBa_26XZYM10)、CcaS-m3 光受體模組 (BBa_261XH2RS)、CcaR 模組 (BBa_26BDO8AQ) 與 Csn-AcdS 分泌輸出模組 (BBa_26PGPSGK)，實現枯草桿菌綠光開啟 / 紅光關閉植物保護蛋白分泌。",
        "summaryEn": "GEMS-Taiwan 2026 (ReLEAF) complete Level 2 optogenetic secretion system integrating PCB biosynthesis (BBa_26XZYM10), CcaS-m3 (BBa_261XH2RS), CcaR (BBa_26BDO8AQ), and Csn-AcdS output (BBa_26PGPSGK).",
        "mechanismZh": "① PCB 模組 (Ho1:pcyA) 將血基質轉為生色團 PCB；② CcaS-m3 結合 PCB 後於綠光 (~535 nm) 自磷酸化並磷酸化 CcaR（紅光 ~670 nm 去磷酸化關閉）；③ 活化態 CcaR 結合 PcpcG2-veg 啟動胞外分泌 AcdS-6×His。",
        "mechanismEn": "① PCB module (Ho1:pcyA) synthesizes phycocyanobilin; ② CcaS-m3 binds PCB, autophosphorylates under green light (~535 nm) to activate CcaR (red light ~670 nm resets OFF); ③ Active CcaR drives PcpcG2-veg to secrete AcdS-6×His.",
        "usageZh": "採 SubtiToolKit EcoFlex Level 2 (BsmBI) 組裝之四模組一體化系統，轉形至枯草桿菌後可直接以 535 nm 綠光誘導分泌 AcdS、670 nm 紅光抑制背景表現。",
        "usageEn": "All-in-one 4-module Level 2 EcoFlex (BsmBI) system; transform directly into B. subtilis and toggle AcdS secretion with 535 nm green (ON) vs 670 nm red (OFF) light.",
        "components": [
            _c("module", "PCB Module", "生色團合成模組 (TU1)", "PCB Biosynthesis Module (TU1)",
               "PtagC+RBS-Ho1:pcyA-L3S2P21：將內源性血基質（Heme）依序催化轉化為藻藍膽素（PCB），供應光受體 CcaS 所需發色團。",
               "PtagC+RBS-Ho1:pcyA-L3S2P21: converts endogenous heme into phycocyanobilin (PCB) chromophore required for CcaS light sensing.",
               part_id="BBa_26XZYM10", note_zh="供應光感生色團 PCB", note_en="Supplies PCB chromophore"),
            _c("module", "CcaS-m3 Module", "光受體激酶模組 (TU2)", "Light-Sensing Kinase Module (TU2)",
               "PliaG-RBS0-ccaS-m3-B0015：組成型表現工程化綠/紅光組胺酸激酶 CcaS-m3，偵測綠光並傳遞磷酸訊號。",
               "PliaG-RBS0-ccaS-m3-B0015: constitutively expresses engineered green/red photoreceptor kinase CcaS-m3.",
               part_id="BBa_261XH2RS", note_zh="綠光激酶 / 紅光磷酸酶", note_en="Green kinase / Red phosphatase"),
            _c("module", "CcaR Module", "反應調節蛋白模組 (TU3)", "Response Regulator Module (TU3)",
               "Pveg-RBS0-ccaR-B0015：表現 CcaR 轉錄調節因子，接收來自 CcaS-m3 的磷酸基後結合 PcpcG2-veg 啟動輸出。",
               "Pveg-RBS0-ccaR-B0015: expresses CcaR response regulator that activates PcpcG2-veg upon phosphorylation by CcaS-m3.",
               part_id="BBa_26BDO8AQ", note_zh="磷酸化活化轉錄因子", note_en="Phospho-activated regulator"),
            _c("module", "Csn-AcdS Output", "綠光分泌輸出模組 (TU4)", "Green-Light Output Module (TU4)",
               "PcpcG2-veg-EEBD-RBS0-Csn-AcdS-Histag-B0015：受活化 CcaR 驅動，將抗逆境酵素 AcdS 透過 Csn 訊號肽分泌至胞外。",
               "PcpcG2-veg-EEBD-RBS0-Csn-AcdS-Histag-B0015: driven by active CcaR to secrete plant-protective AcdS via Csn signal peptide.",
               part_id="BBa_26PGPSGK", note_zh="綠光誘導分泌 AcdS", note_en="Green-light AcdS secretion"),
        ],
    },
    "BBa_26VTO4DX": {
        "summaryZh": "GEMS-Taiwan 2026 (ReLEAF) 可替換式綠光輸出卡匣（mScarlet-I Dropout 版）：官方於 PcpcG2-veg 與 EEBD-RBS0 下游嵌入由 J23100 驅動之 mScarlet-I 紅色 Dropout 卡匣，方便 Golden Gate 抽換任意保護蛋白 CDS 並以「紅轉白」快速篩選。",
        "summaryEn": "GEMS-Taiwan 2026 (ReLEAF) customizable Level 1 optogenetic output cassette placing a J23100-driven mScarlet-I red/white dropout cassette between PcpcG2-veg + EEBD-RBS0 and B0015.",
        "mechanismZh": "未抽換時內建 J23100 驅動紅色螢光 mScarlet-I（BBa_K5119033 / BBa_K4321004）使菌落呈粉紅色；以 Type IIS 限制酶切除 Dropout 並插入目標分泌蛋白 CDS 後，即受上游 PcpcG2-veg 綠光調控且菌落由紅轉白。",
        "mechanismEn": "Before swapping, the internal J23100–mScarlet-I cassette yields pink/red colonies; replacing it with a target CDS via Type IIS cloning puts the new CDS under PcpcG2-veg green-light control with red-to-white screening.",
        "usageZh": "作為 ReLEAF 光遺傳系統的通用接收卡匣，可一步以 Golden Gate 將 mScarlet-I 替換為任意植物抗逆境蛋白 CDS。",
        "usageEn": "Universal Level 1 optogenetic receiver cassette; swap mScarlet-I for any protectant CDS via Golden Gate with red/white colony screening.",
        "overhangs": ["GGAG", "TACT", "AATG", "GCTT", "CGCT"],
        "components": [
            _pcpcG2_veg(),
            _eebd_rbs0(),
            _c("promoter", "J23100 (Dropout)", "Dropout 篩選啟動子", "Dropout Screening Promoter",
               "位於可替換區內部之強啟動子（BBa_J23100），使尚未插入目標基因之空載體呈現鮮明紅色。",
               "Strong constitutive promoter (BBa_J23100) inside the replaceable slot driving red dropout screening.",
               part_id="BBa_J23100", note_zh="空載體顯紅篩選", note_en="Red dropout screening"),
            _c("cds", "mScarlet-I (Dropout)", "高亮度紅螢光篩選基因", "mScarlet-I Dropout Reporter",
               "高亮度單體紅螢光蛋白（BBa_K5119033 / BBa_K4321004），成功置換為目標 CDS 時菌落即由紅轉白。",
               "Bright monomeric RFP (BBa_K5119033 / BBa_K4321004) enabling visual red-to-white swap verification.",
               part_id="STK054", note_zh="紅轉白篩選標記", note_en="Red-to-white dropout"),
            _b0015(),
        ],
    },
    "BBa_254UKC9E": {
        "summaryZh": "GEMS-Taiwan 2026 (ReLEAF) 綠光誘導 sfGFP 報導裝置：官方組成為 172 bp 截短型 PcpcG2 啟動子（BBa_K2012015）＋ BBa_B0034 ＋ 去 SapI 切位 sfGFP（BBa_K1170001）＋ BBa_B0015，用於驗證 CcaS/CcaR 綠光開啟效能。",
        "summaryEn": "GEMS-Taiwan 2026 (ReLEAF) green-light inducible sfGFP reporter: Registry-verified BBa_K2012015 (172-bp PcpcG2) + BBa_B0034 + BBa_K1170001 (SapI-free sfGFP) + BBa_B0015.",
        "mechanismZh": "在表現 CcaS/CcaR 與 PCB 之菌株中，綠光 (~535 nm) 促使磷酸化 CcaR 結合截短型 PcpcG2（K2012015），經 B0034 高效轉譯 sfGFP（Ex 485 / Em 510 nm）供流式細胞儀或盤式測讀儀定量。",
        "mechanismEn": "In CcaS/CcaR + PCB hosts, green light (~535 nm) activates truncated PcpcG2 (K2012015) and B0034 to express sfGFP (Ex 485 / Em 510 nm) for optogenetic characterization.",
        "usageZh": "用於光控條件最佳化（光強度、照射時間、紅綠光切換動力學）；sfGFP 已去除原生 SapI 切位以相容 Type IIS 組裝。",
        "usageEn": "Use to optimize illumination parameters and switching kinetics; sfGFP is domesticated to remove internal SapI sites.",
        "components": [
            _c("promoter", "PcpcG2 (K2012015)", "172 bp 截短型綠光啟動子", "172-bp Truncated PcpcG2",
               "最佳化截短版 PcpcG2 啟動子（BBa_K2012015），降低暗態漏表現並保留對磷酸化 CcaR 之高倍數綠光響應。",
               "172-bp truncated PcpcG2 promoter (BBa_K2012015) with low dark leakiness and strong green-light induction.",
               note_zh="低漏表現綠光啟動子", note_en="Low-leak green-light promoter"),
            _b0034(),
            _c("cds", "sfGFP (K1170001)", "無 SapI 切位超摺疊 GFP", "SapI-domesticated sfGFP",
               "移除內部原生 SapI 限制酶切位之超摺疊綠色螢光蛋白（BBa_K1170001，Ex 485 / Em 510 nm）。",
               "Superfolder GFP domesticated to remove an internal SapI site (BBa_K1170001, Ex 485 / Em 510 nm).",
               note_zh="Ex 485 / Em 510 nm · ΔSapI", note_en="Ex 485 / Em 510 nm · ΔSapI"),
            _b0015(),
        ],
    },
    "BBa_26PGPSGK": _make_releaf_tu(
        "green", "Csn", "AcdS", "BBa_26MA70QI", "BBa_26NXOP7S",
        "ACC 去胺酶（1-aminocyclopropane-1-carboxylate deaminase），將植物逆境乙烯前驅物 ACC 水解為 α-酮丁酸與氨，緩解逆境引發之植物老化。",
        "1-aminocyclopropane-1-carboxylate (ACC) deaminase hydrolyzing the plant stress-ethylene precursor ACC into α-ketobutyrate and ammonia.",
        "降解植物逆境乙烯前驅物 ACC", "Degrades plant ethylene precursor ACC"
    ),
    "BBa_263IW021": _make_releaf_tu(
        "green", "SamyQ", "AcdS 2.1", "BBa_262YYNPV", "BBa_26TOGLX3",
        "針對枯草桿菌密碼子最佳化之改良版 ACC 去胺酶（AcdS 2.1），分解植物逆境乙烯前驅物 ACC，搭配高效 SamyQ 訊號肽提升胞外產率。",
        "Codon-optimized enhanced ACC deaminase variant (AcdS 2.1) paired with SamyQ signal peptide for improved extracellular yield.",
        "改良版 ACC 去胺酶 (AcdS 2.1)", "Enhanced ACC deaminase (AcdS 2.1)"
    ),
    "BBa_261XH2RS": {
        "summaryZh": "GEMS-Taiwan 2026 (ReLEAF) 綠/紅光受體激酶模組：官方組成為 PliaG (BBa_K823000) ＋ RBS0 (BBa_26OSLRE4) ＋ ccaS-m3 (BBa_K3317069) ＋ BBa_B0015，負責偵測綠光/紅光波長切換。",
        "summaryEn": "GEMS-Taiwan 2026 (ReLEAF) photoreceptor kinase module: Registry-verified PliaG (BBa_K823000) + RBS0 (BBa_26OSLRE4) + ccaS-m3 (BBa_K3317069) + BBa_B0015.",
        "mechanismZh": "CcaS-m3 結合 BBa_26XZYM10 合成之生色團 PCB 後具感光活性：受 535 nm 綠光激發時自磷酸化並將磷酸基轉移給 CcaR；受 670 nm 紅光照射時轉為磷酸酶活性使系統迅速關閉。",
        "mechanismEn": "CcaS-m3 binds PCB (from BBa_26XZYM10): 535 nm green light triggers kinase activity toward CcaR, whereas 670 nm red light switches it to phosphatase mode to turn OFF.",
        "usageZh": "採 EcoFlex Golden Gate 組裝；須與 PCB 模組（BBa_26XZYM10）、CcaR 模組（BBa_26BDO8AQ）及 PcpcG2 輸出模組共同運作於枯草桿菌。",
        "usageEn": "EcoFlex Golden Gate module; pair with PCB (BBa_26XZYM10), CcaR (BBa_26BDO8AQ), and a PcpcG2 output TU in B. subtilis.",
        "overhangs": ["GGAG", "TACT", "AATG", "GCTT", "CGCT"],
        "components": [
            _c("promoter", "PliaG (K823000)", "組成型中強度啟動子", "Constitutive medium promoter",
               "枯草桿菌組成型啟動子 PliaG（BBa_K823000），提供適中且穩定的 CcaS-m3 表現量，避免過量膜蛋白毒性。",
               "B. subtilis constitutive promoter PliaG (BBa_K823000) balancing CcaS-m3 expression to avoid membrane toxicity.",
               note_zh="平衡膜蛋白表現量", note_en="Balanced membrane expression"),
            _rbs0(),
            _c("cds", "ccaS-m3 (K3317069)", "綠/紅光感測組胺酸激酶", "Green/red light sensor kinase",
               "源自藍綠菌 Synechocystis 之工程化截短變體 CcaS-m3（BBa_K3317069），具高綠/紅光開關對比度。",
               "Engineered Synechocystis CcaS-m3 sensor histidine kinase (BBa_K3317069) with high green/red dynamic range.",
               note_zh="535 nm ON / 670 nm OFF", note_en="535 nm ON / 670 nm OFF"),
            _b0015(),
        ],
    },
    "BBa_26A4MT29": {
        "summaryZh": "GEMS-Taiwan 2026 (ReLEAF) 標準化啟動子＋RBS 複合調控模組（PtagC+RBS），將枯草桿菌 PtagC 啟動子與配對 RBS 預先整合，作為 PCB 生色團合成操作子（BBa_26XZYM10）之上游驅動端。",
        "summaryEn": "GEMS-Taiwan 2026 (ReLEAF) standardized PtagC promoter + RBS composite regulatory part driving the Ho1:pcyA PCB biosynthesis operon (BBa_26XZYM10).",
        "mechanismZh": "整合轉錄起始（PtagC）與轉譯起始（RBS）為單一 100 bp 模組，提供穩定中強度表現以維持枯草桿菌內源 PCB 供應。",
        "mechanismEn": "Combines transcriptional (PtagC) and translational (RBS) initiation in a compact 100-bp part for steady PCB operon expression.",
        "usageZh": "可直接接於原核 CDS 或雙基因操作子上游，快速建構枯草桿菌穩定表現轉錄單元。",
        "usageEn": "Place directly upstream of a prokaryotic CDS or operon for steady B. subtilis expression.",
        "components": [
            _c("promoter", "PtagC", "枯草桿菌 PtagC 啟動子", "B. subtilis PtagC promoter",
               "源自枯草桿菌細胞壁磷壁酸合成基因 tagC 之啟動子，提供穩定中強度組成型轉錄。",
               "Promoter from B. subtilis teichoic acid gene tagC providing steady moderate constitutive transcription.",
               note_zh="穩定中強度轉錄", note_en="Steady moderate transcription"),
            _c("rbs", "RBS", "配對核糖體結合位", "Matched RBS",
               "與 PtagC 緊密配對之 Shine-Dalgarno 核糖體結合序列，確保下游基因穩定轉譯。",
               "Matched Shine-Dalgarno sequence paired with PtagC for consistent translation.",
               note_zh="配對轉譯起始", note_en="Matched translation start"),
        ],
    },
    "BBa_26XZYM10": {
        "summaryZh": "GEMS-Taiwan 2026 (ReLEAF) PCB 生色團合成模組：官方組成為 PtagC+RBS (BBa_26A4MT29) ＋ Ho1 (BBa_K4354012) ＋ pcyA (BBa_K2675031) ＋ L3S2P21 (BBa_K2486008)，使枯草桿菌自給合成光敏生色團藻藍膽素（PCB）。",
        "summaryEn": "GEMS-Taiwan 2026 (ReLEAF) PCB Production Module: Registry-verified PtagC+RBS (BBa_26A4MT29) + Ho1 (BBa_K4354012) + pcyA (BBa_K2675031) + L3S2P21 (BBa_K2486008).",
        "mechanismZh": "Ho1（BBa_K4354012）將細胞內血基質氧化裂解為膽綠素 IXα，再由 PcyA（BBa_K2675031）還原為藻藍膽素（PCB）；PCB 與 CcaS-m3 共價結合後，整個光遺傳系統才能感應綠/紅光。",
        "mechanismEn": "Ho1 (BBa_K4354012) cleaves endogenous heme to biliverdin IXα, which PcyA (BBa_K2675031) reduces to phycocyanobilin (PCB) for CcaS-m3 light sensing.",
        "usageZh": "為所有 CcaS/CcaR 綠光光遺傳系統的必備前置模組，無須於培養基添加昂貴外源 PCB 試劑即可自給自足。",
        "usageEn": "Essential companion module for CcaS/CcaR optogenetic circuits, eliminating exogenous PCB supplementation.",
        "overhangs": ["GGAG", "TACT", "AATG", "GCTT", "CGCT"],
        "components": [
            _c("promoter", "PtagC+RBS", "PtagC 啟動子與 RBS", "PtagC Promoter + RBS",
               "預組裝之枯草桿菌 PtagC 啟動子與 RBS 模組（BBa_26A4MT29），驅動 Ho1:pcyA 操作子穩定表現。",
               "Pre-assembled B. subtilis PtagC promoter + RBS (BBa_26A4MT29) driving the Ho1:pcyA operon.",
               part_id="BBa_26A4MT29", note_zh="驅動 PCB 合成操作子", note_en="Drives PCB operon"),
            _c("cds", "Ho1 (K4354012)", "血基質加氧酶 (Heme Oxygenase 1)", "Heme Oxygenase 1",
               "催化第一步反應（BBa_K4354012）：將枯草桿菌內源性血基質開環轉化為膽綠素 IXα。",
               "Catalyzes step 1 (BBa_K4354012): oxidative ring-opening of endogenous heme into biliverdin IXα.",
               note_zh="Heme → Biliverdin", note_en="Heme → Biliverdin"),
            _c("cds", "pcyA (K2675031)", "藻藍膽素還原酶", "Phycocyanobilin:ferredoxin oxidoreductase",
               "催化第二步反應（BBa_K2675031）：將膽綠素 IXα 還原為藻藍膽素（PCB）供 CcaS 結合。",
               "Catalyzes step 2 (BBa_K2675031): reduces biliverdin IXα into phycocyanobilin (PCB) for CcaS.",
               note_zh="Biliverdin → PCB", note_en="Biliverdin → PCB"),
            _l3s2p21(),
        ],
    },
    "BBa_26BDO8AQ": {
        "summaryZh": "GEMS-Taiwan 2026 (ReLEAF) CcaR 反應調節蛋白模組：官方組成為 Pveg (BBa_K143012) ＋ RBS0 (BBa_26OSLRE4) ＋ ccaR (BBa_K5431017) ＋ BBa_B0015，負責將 CcaS-m3 的綠光磷酸化訊號轉化為基因表現。",
        "summaryEn": "GEMS-Taiwan 2026 (ReLEAF) CcaR response regulator module: Registry-verified Pveg (BBa_K143012) + RBS0 (BBa_26OSLRE4) + ccaR (BBa_K5431017) + BBa_B0015.",
        "mechanismZh": "Pveg 持續供應充足之未磷酸化 CcaR；當綠光活化 CcaS-m3 並磷酸化 CcaR 後，磷酸化 CcaR 二聚化並結合 PcpcG2-veg 啟動下游保護蛋白分泌。",
        "mechanismEn": "Pveg maintains a steady pool of CcaR; upon green-light phosphorylation by CcaS-m3, phospho-CcaR dimerizes and activates PcpcG2-veg.",
        "usageZh": "與 CcaS-m3 模組（BBa_261XH2RS）及 PCB 模組（BBa_26XZYM10）共同構成完整的綠光雙組分訊號接收端。",
        "usageEn": "Combine with CcaS-m3 (BBa_261XH2RS) and PCB (BBa_26XZYM10) to complete the green-light signaling core.",
        "overhangs": ["GGAG", "TACT", "AATG", "GCTT", "CGCT"],
        "components": [
            _pveg(),
            _rbs0(),
            _c("cds", "ccaR (K5431017)", "光遺傳反應調節蛋白", "Optogenetic response regulator",
               "OmpR 家族轉錄調節蛋白 CcaR（BBa_K5431017），經 CcaS-m3 磷酸化後專一結合 PcpcG2 啟動轉錄。",
               "OmpR-family response regulator CcaR (BBa_K5431017); binds PcpcG2 upon phosphorylation by CcaS-m3.",
               note_zh="結合 PcpcG2 啟動輸出", note_en="Activates PcpcG2 output"),
            _b0015(),
        ],
    },
    "BBa_26CXI09X": _make_releaf_tu(
        "const", "Csn", "AcdS", "BBa_26MA70QI", "BBa_26NXOP7S",
        "ACC 去胺酶（AcdS），降解植物逆境乙烯前驅物 ACC 以減緩乾旱/鹽害造成之植物老化。",
        "ACC deaminase (AcdS) degrading plant stress-ethylene precursor ACC to mitigate drought/salinity senescence.",
        "ACC 去胺酶 (AcdS)", "ACC deaminase (AcdS)"
    ),
    "BBa_26SG0NQQ": _make_releaf_tu(
        "const", "Csn", "LEA14", "BBa_26LTB0W1", "BBa_26ZQ1T72",
        "植物晚期胚胎發生豐富蛋白 LEA14，具高度親水性與分子伴侶特性，於脫水與滲透逆境下保護植物細胞膜與酵素不變性。",
        "Late Embryogenesis Abundant protein LEA14 protecting plant membranes and enzymes against dehydration and osmotic stress.",
        "抗脫水保護蛋白 LEA14", "Desiccation protectant LEA14"
    ),
    "BBa_26XVQ3FS": _make_releaf_tu(
        "const", "SamyQ", "AcdS 2.1", "BBa_262YYNPV", "BBa_26TOGLX3",
        "枯草桿菌最佳化版 ACC 去胺酶（AcdS 2.1），搭配 SamyQ 分泌訊號肽提供高效胞外分泌與 ACC 水解活性。",
        "B. subtilis-optimized ACC deaminase (AcdS 2.1) paired with SamyQ signal peptide for high-titer secretion.",
        "最佳化 ACC 去胺酶 (AcdS 2.1)", "Optimized ACC deaminase"
    ),
    "BBa_26Z8FHTR": _make_releaf_tu(
        "const", "SamyQ", "BoPep4 (15–23)", "BBa_26YHOQCL", "BBa_26O00QVC",
        "植物內源性防禦訊號胜肽 BoPep4 之核心活性片段（第 15–23 胺基酸），活化植物免疫受體（PEPR）誘導抗逆境反應。",
        "Core active fragment (aa 15–23) of plant elicitor peptide BoPep4 triggering PEPR-mediated immunity and stress tolerance.",
        "植物免疫誘導短肽 15–23", "Plant elicitor peptide (15–23)"
    ),
    "BBa_269A97I7": _make_releaf_tu(
        "const", "SamyQ", "BoPep4 2.1", "BBa_26LYCBW0", "BBa_26PX0UGH",
        "改良設計版植物防禦誘導胜肽 BoPep4 2.1，最佳化枯草桿菌分泌穩定度與植物受體親和力。",
        "Engineered plant elicitor peptide variant BoPep4 2.1 optimized for B. subtilis secretion and receptor binding.",
        "改良免疫誘導肽 BoPep4 2.1", "Engineered BoPep4 2.1"
    ),
    "BBa_26IA55UY": _make_releaf_tu(
        "const", "SamyQ", "BoPep4 2.2", "BBa_26ERHWWI", "BBa_267B69E3",
        "第二組改良版植物防禦誘導胜肽 BoPep4 2.2，用於與 BoPep4 2.1 平行比較胞外產率與植物免疫誘導效率。",
        "Second engineered BoPep4 variant (2.2) benchmarked against BoPep4 2.1 for secretion yield and plant defense elicitation.",
        "改良免疫誘導肽 BoPep4 2.2", "Engineered BoPep4 2.2"
    ),
    "BBa_26FSZTWM": _make_releaf_tu(
        "const", "SamyQ", "BoPep4", "BBa_265CD14Z", "BBa_26ILD3SO",
        "野生型植物防禦誘導胜肽 BoPep4（Plant Elicitor Peptide），分泌至葉面/根際啟動植物防禦基因表現。",
        "Wild-type plant elicitor peptide BoPep4 priming plant defense gene expression and stress resilience.",
        "野生型植物防禦肽 BoPep4", "Wild-type BoPep4 elicitor"
    ),
    "BBa_26D5AX7S": _make_releaf_tu(
        "const", "SamyQ", "LEA14 2.1", "BBa_26IN6G1D", "BBa_26J0GJGZ",
        "枯草桿菌密碼子最佳化版抗旱保護蛋白 LEA14 2.1，搭配高效 SamyQ 訊號肽提升胞外分泌產量。",
        "Codon-optimized LEA14 2.1 desiccation-protectant protein paired with SamyQ signal peptide for high-yield secretion.",
        "最佳化抗脫水蛋白 LEA14 2.1", "Optimized LEA14 2.1"
    ),

    # GEMS-Taiwan 2026 — 8 Secretion Fusion Cassettes (keep in 'enzymes' + SBOL!)
    "BBa_26NXOP7S": _make_releaf_fusion("Csn", "AcdS", "BBa_26MA70QI", "ACC 去胺酶（BBa_26MA70QI），分解植物逆境乙烯前驅物 ACC。", "ACC deaminase (BBa_26MA70QI) degrading plant ethylene precursor ACC.", "降解 ACC 酵素", "ACC deaminase"),
    "BBa_26ZQ1T72": _make_releaf_fusion("Csn", "LEA14", "BBa_26LTB0W1", "抗脫水保護蛋白 LEA14（BBa_26LTB0W1），保護植物細胞膜與酵素。", "Desiccation protectant LEA14 (BBa_26LTB0W1) stabilizing plant membranes.", "抗脫水保護蛋白", "Desiccation shield"),
    "BBa_26TOGLX3": _make_releaf_fusion("SamyQ", "AcdS 2.1", "BBa_262YYNPV", "最佳化 ACC 去胺酶 AcdS 2.1（BBa_262YYNPV）。", "Optimized ACC deaminase AcdS 2.1 (BBa_262YYNPV).", "最佳化 ACC 去胺酶", "Optimized AcdS 2.1"),
    "BBa_26O00QVC": _make_releaf_fusion("SamyQ", "BoPep4 (15–23)", "BBa_26YHOQCL", "植物防禦訊號核心短肽 BoPep4 15–23（BBa_26YHOQCL）。", "Core active plant elicitor peptide BoPep4 15–23 (BBa_26YHOQCL).", "植物免疫誘導短肽", "Plant elicitor peptide"),
    "BBa_26PX0UGH": _make_releaf_fusion("SamyQ", "BoPep4 2.1", "BBa_26LYCBW0", "改良植物防禦誘導肽 BoPep4 2.1（BBa_26LYCBW0）。", "Engineered plant elicitor peptide BoPep4 2.1 (BBa_26LYCBW0).", "改良免疫誘導肽 2.1", "Engineered BoPep4 2.1"),
    "BBa_267B69E3": _make_releaf_fusion("SamyQ", "BoPep4 2.2", "BBa_26ERHWWI", "改良植物防禦誘導肽 BoPep4 2.2（BBa_26ERHWWI）。", "Engineered plant elicitor peptide BoPep4 2.2 (BBa_26ERHWWI).", "改良免疫誘導肽 2.2", "Engineered BoPep4 2.2"),
    "BBa_26ILD3SO": _make_releaf_fusion("SamyQ", "BoPep4", "BBa_265CD14Z", "野生型植物防禦誘導肽 BoPep4（BBa_265CD14Z）。", "Wild-type plant elicitor peptide BoPep4 (BBa_265CD14Z).", "野生型防禦誘導肽", "Wild-type BoPep4"),
    "BBa_26J0GJGZ": _make_releaf_fusion("SamyQ", "LEA14 2.1", "BBa_26IN6G1D", "最佳化抗脫水保護蛋白 LEA14 2.1（BBa_26IN6G1D）。", "Optimized desiccation protectant LEA14 2.1 (BBa_26IN6G1D).", "最佳化抗脫水蛋白", "Optimized LEA14 2.1"),

    # =====================================================================
    # 2. GEMS-Taiwan 2025 (TPA Circuit = Golden Gate Assembly!) — 2 Parts
    # =====================================================================
    "BBa_25YDEAL1": {
        "summaryZh": "GEMS-Taiwan 2025 對苯二甲酸（TPA）誘導呈色感測系統（Golden Gate 組裝）：以受 TphR 調控之 Ptph 啟動子搭配強效 RBS（B0030/B0034 序列）驅動小牛腸鹼性磷酸酶（CIAP），偵測 PET 塑膠降解產物 TPA 並產生比色訊號。",
        "summaryEn": "GEMS-Taiwan 2025 Golden Gate-assembled TPA-inducible colorimetric biosensor: drives calf intestinal alkaline phosphatase (CIAP) under Ptph and strong RBS to detect PET degradation product TPA.",
        "mechanismZh": "當 PET 降解產物 TPA 進入細胞後，結合 TphR 活化 Ptph 啟動子驅動 CIAP 表現；CIAP 水解受質（pNPP 或 BCIP/NBT）產生顯色變化。此 TPA 迴路為 GEMS-Taiwan 2026 前唯一採用 Golden Gate Assembly 建構之系統。",
        "mechanismEn": "Intracellular TPA binds TphR to activate Ptph and express CIAP, which hydrolyzes pNPP or BCIP/NBT for colorimetric TPA quantification. Built via Golden Gate Assembly.",
        "usageZh": "需搭配 TPA 轉運與 TphR 調節模組（BBa_25R563SV）於大腸桿菌中測試，加入 pNPP/BCIP 受質即可比色定量 TPA 濃度。",
        "usageEn": "Pair with the TPA uptake/TphR module (BBa_25R563SV) in E. coli and add pNPP or BCIP/NBT substrate for colorimetric TPA readout.",
        "components": [
            _c("promoter", "Ptph", "TPA 誘導啟動子", "TPA-inducible promoter",
               "源自 Comamonas 屬 TPA 降解路徑之誘導啟動子，受 TPA–TphR 複合物專一活化。",
               "Terephthalate-responsive promoter from Comamonas TPA catabolism, activated by TPA–TphR.",
               note_zh="受 TPA + TphR 活化", note_en="Activated by TPA + TphR"),
            _b0034(),
            _c("cds", "CIAP", "小牛腸鹼性磷酸酶", "Calf Intestinal Alkaline Phosphatase",
               "高活性鹼性磷酸酶報導酵素，催化 pNPP（黃色）或 BCIP/NBT（藍紫色）產生高靈敏度比色訊號。",
               "High-activity alkaline phosphatase reporter hydrolyzing pNPP or BCIP/NBT for colorimetric detection.",
               part_id="BBa_J435100", note_zh="比色酵素報導輸出", note_en="Colorimetric enzyme output"),
        ],
    },
    "BBa_25R563SV": {
        "summaryZh": "GEMS-Taiwan 2025 TPA 轉運—感測整合模組（Golden Gate 組裝）：官方以強啟動子 BBa_J23100 搭配 4 組 Type IIS RBS（BBa_J428032）驅動 TPA 膜轉運系統（TphC-TpiB-TpiA）、調節蛋白 TphR 與組成型 β-內醯胺酶報導單元。",
        "summaryEn": "GEMS-Taiwan 2025 Golden Gate-assembled TPA uptake and reporting module using BBa_J23100 and four BBa_J428032 Type IIS RBS elements to drive TphC-TpiB-TpiA, TphR, and β-lactamase.",
        "mechanismZh": "① 由 BBa_J23100 與 BBa_J428032 RBS 驅動 TphC-TpiB-TpiA（BBa_K4728019）將胞外 TPA 運入細胞質；② TPA 結合 TphR（BBa_K4728001）活化下游 Ptph 啟動子；③ 同步表現 β-lactamase 作為細胞活性與比色基準。",
        "mechanismEn": "① BBa_J23100 + BBa_J428032 RBS drive TphC-TpiB-TpiA (BBa_K4728019) to import TPA; ② TPA binds TphR (BBa_K4728001) to activate Ptph; ③ Co-expressed β-lactamase provides a reference readout.",
        "usageZh": "採 Golden Gate Assembly 建構；與 Ptph-CIAP（BBa_25YDEAL1）共表現即可組成完整全細胞 TPA 生物感測器。",
        "usageEn": "Built via Golden Gate Assembly; co-express with Ptph-CIAP (BBa_25YDEAL1) to form a complete whole-cell TPA biosensor.",
        "components": [
            _c("promoter", "BBa_J23100", "強組成型啟動子", "Strong Constitutive Promoter",
               "官方登錄之 Anderson 最強組成型啟動子（BBa_J23100），驅動 TPA 轉運與調節操作子。",
               "Registry-verified strong Anderson promoter (BBa_J23100) driving the TPA uptake and regulator operon.",
               part_id="BBa_J23100", note_zh="強組成型驅動", note_en="Strong constitutive drive"),
            _c("rbs", "BBa_J428032 (×4)", "Type IIS 多順反子 RBS", "Type IIS Operon RBS (×4)",
               "iGEM Distribution Kit 標準 Type IIS RBS（BBa_J428032），分別置於操作子各基因上游以獨立調控轉譯。",
               "Standard Type IIS RBS (BBa_J428032) placed upstream of each operon ORF for balanced polycistronic translation.",
               note_zh="4 組 Golden Gate RBS", note_en="4× Golden Gate RBS"),
            _c("module", "TphC-TpiB-TpiA", "TPA 膜轉運複合體", "TPA Transport System",
               "TPA 專一性轉運操作子（BBa_K4728019），將胞外對苯二甲酸運入大腸桿菌細胞質。",
               "Specific TPA uptake operon (BBa_K4728019) importing extracellular terephthalate into E. coli.",
               note_zh="跨膜輸入 TPA", note_en="Imports extracellular TPA"),
            _c("cds", "TphR", "TPA 轉錄活化調節蛋白", "TPA Transcriptional Activator",
               "IclR 家族轉錄調控蛋白（BBa_K4728001），結合胞內 TPA 後活化 Ptph 啟動子。",
               "IclR-family regulator (BBa_K4728001) binding intracellular TPA to activate Ptph.",
               note_zh="結合 TPA 活化 Ptph", note_en="Binds TPA to activate Ptph"),
            _c("cds", "β-Lactamase", "組成型 β-內醯胺酶報導子", "Constitutive β-lactamase reporter",
               "提供抗藥性篩選與 Nitrocefin 顯色基準對照。",
               "Provides selection and a nitrocefin colorimetric reference readout.",
               note_zh="基準報導 / 抗藥性", note_en="Reference reporter / selection"),
        ],
    },

    # =====================================================================
    # 3. GEMS-Taiwan 2024 (World Champion — Gibson Assembly -> pET-28a(+))
    # =====================================================================
    "BBa_K5066005": {
        "summaryZh": "GEMS-Taiwan 2024（世界冠軍）雙順反子殺蚊毒素操作子（Xpp81Aa1 + B0030 + BmK IT1）：官方確認為無啟動子雙基因卡匣，透過 Gibson Assembly 接入 pET-28a(+)（由載體提供 T7-lacO 啟動子與 T7 終止子），於 IPTG 誘導下協同表現兩種殺蚊毒素。",
        "summaryEn": "GEMS-Taiwan 2024 (Grand Prize) bicistronic larvicide operon (Xpp81Aa1 + K4223005 + B0030 + BmK IT1): Gibson-assembled into pET-28a(+) (host vector supplies T7-lacO promoter and T7 terminator).",
        "mechanismZh": "接入 pET-28a(+) 後由 T7-lacO 驅動轉錄雙順反子 mRNA：上游翻譯 Xpp81Aa1（附 K4223005 標籤/終止），下游由強效 RBS BBa_B0030 啟動 BmK IT1 翻譯；蚊幼蟲攝食後 Xpp81Aa1 破膜協助神經毒素 BmK IT1 進入血腔致死。",
        "mechanismEn": "In pET-28a(+), T7-lacO transcribes a bicistronic mRNA translating Xpp81Aa1 followed by B0030-driven BmK IT1; Xpp81Aa1 permeabilizes larval midgut to accelerate BmK IT1 neurotoxicity.",
        "usageZh": "以 Gibson Assembly 選殖入 pET-28a(+)（KanR）並轉形至 BL21(DE3)，以 IPTG 誘導表現後進行病媒蚊幼蟲餵食致死試驗。",
        "usageEn": "Clone via Gibson Assembly into pET-28a(+) (KanR) in BL21(DE3); induce with IPTG for mosquito larval bioassays.",
        "components": [
            _c("cds", "Xpp81Aa1", "蘇力菌殺蚊結晶毒素", "Bt Larvicidal Toxin",
               "第一基因（BBa_K5066001）：源自蘇力菌以色列亞種（Bti）之殺蚊毒素，破壞蚊幼蟲中腸上皮細胞膜。",
               "First ORF (BBa_K5066001): mosquito-specific Bti toxin disrupting larval midgut epithelium.",
               part_id="BBa_K5066001", note_zh="第一 ORF · 破壞中腸膜", note_en="ORF 1 · Midgut disruption"),
            _c("tag", "K4223005 (His)", "6×His 標籤與終止密碼", "6×His Tag + Stop",
               "官方登錄之第一基因尾端親和標籤與終止序列（BBa_K4223005），分隔雙順反子前後兩顆獨立蛋白。",
               "Registry-verified C-terminal tag + stop (BBa_K4223005) terminating ORF 1 before the internal RBS.",
               note_zh="ORF 1 純化標籤與終止", note_en="ORF 1 tag & stop"),
            _b0030(),
            _c("cds", "BmK IT1", "昆蟲專一性蠍毒神經肽", "Insect-specific scorpion neurotoxin",
               "第二基因（BBa_K5066002）：由內部 BBa_B0030 啟動翻譯，阻斷蚊幼蟲鈉離子通道造成快速麻痺且對哺乳類安全。",
               "Second ORF (BBa_K5066002) translated via internal BBa_B0030; insect-selective Na+ channel neurotoxin.",
               part_id="BBa_K5066002", note_zh="第二 ORF · 協同神經毒", note_en="ORF 2 · Synergistic neurotoxin"),
        ],
    },
    "BBa_K5066006": {
        "summaryZh": "GEMS-Taiwan 2024（世界冠軍）雙順反子協同殺蚊操作子（BmK IT1 + B0030 + Cyt2Ba）：官方確認由 BmK IT1、K4223005、強 RBS BBa_B0030 與溶細胞毒素 Cyt2Ba 組成，以 Gibson Assembly 接入 pET-28a(+) 由 T7-lacO 誘導表現。",
        "summaryEn": "GEMS-Taiwan 2024 (Grand Prize) bicistronic synergistic operon (BmK IT1 + K4223005 + B0030 + Cyt2Ba), Gibson-assembled into pET-28a(+) for T7-lacO/IPTG expression.",
        "mechanismZh": "於 pET-28a(+) 中以 IPTG 誘導轉錄雙順反子 mRNA，分別獨立翻譯 BmK IT1 與 Cyt2Ba；Cyt2Ba 直接結合中腸磷脂質穿孔（抗耐藥），大幅促進 BmK IT1 進入血腔放大殺蚊效能。",
        "mechanismEn": "IPTG induction in pET-28a(+) co-translates BmK IT1 and Cyt2Ba; Cyt2Ba forms phospholipid pores (resisting receptor mutations) and accelerates BmK IT1 hemocoel entry.",
        "usageZh": "以 Gibson Assembly 接入 pET-28a(+)（KanR）於 BL21(DE3) 誘導表現，評估 Cyt2Ba 對神經毒素之破膜協同增效倍數。",
        "usageEn": "Gibson-assemble into pET-28a(+) (KanR) in BL21(DE3) to measure Cyt2Ba + BmK IT1 synergistic larvicidal potency.",
        "components": [
            _c("cds", "BmK IT1", "昆蟲專一性蠍毒神經肽", "Insect-specific scorpion neurotoxin",
               "第一基因（BBa_K5066002）：專一作用於昆蟲電壓門控鈉離子通道之興奮型神經毒素。",
               "First ORF (BBa_K5066002): insect-selective excitatory neurotoxin targeting Na+ channels.",
               part_id="BBa_K5066002", note_zh="第一 ORF · 昆蟲神經毒", note_en="ORF 1 · Insect neurotoxin"),
            _c("tag", "K4223005 (His)", "6×His 標籤與終止密碼", "6×His Tag + Stop",
               "官方登錄之 ORF 1 尾端 6×His 標籤與終止區（BBa_K4223005）。",
               "Registry-verified C-terminal 6×His tag and stop (BBa_K4223005) terminating ORF 1.",
               note_zh="ORF 1 純化標籤與終止", note_en="ORF 1 tag & stop"),
            _b0030(),
            _c("cds", "Cyt2Ba", "蘇力菌溶細胞毒素", "Bt Cytolytic Toxin",
               "第二基因（BBa_K5066000）：非受體依賴型磷脂質破膜溶細胞毒素，打破蚊蟲抗藥性並放大協同毒殺效果。",
               "Second ORF (BBa_K5066000): receptor-independent phospholipid pore-forming toxin suppressing resistance.",
               part_id="BBa_K5066000", note_zh="第二 ORF · 磷脂質破膜", note_en="ORF 2 · Pore-forming synergy"),
        ],
    },
    "BBa_K5066007": {
        "summaryZh": "GEMS-Taiwan 2024（世界冠軍）三元協同殺蚊裝置（Cyt2Ba + P20 + Xpp81Aa1，2,827 bp）：以 Gibson Assembly 建構於 pET-28a(+)，DNA 序列實測包含 T7-lacO 啟動子與 pET T7g10 RBS，同步表現 Cyt2Ba、輔助伴侶蛋白 P20 與結晶毒素 Xpp81Aa1。",
        "summaryEn": "GEMS-Taiwan 2024 (Grand Prize) ternary larvicide construct (Cyt2Ba + P20 + Xpp81Aa1, 2,827 bp) Gibson-assembled in pET-28a(+) with sequence-verified T7-lacO promoter and pET T7g10 RBS.",
        "mechanismZh": "pET-28a(+) 之 T7-lacO 系統受 IPTG 誘導表現三基因操作子：P20 分子伴侶保護大腸桿菌免受 Cyt2Ba 內毒傷害並促進結晶摺疊；蚊幼蟲攝食後 Cyt2Ba 與 Xpp81Aa1 產生強烈協同穿孔致死。",
        "mechanismEn": "IPTG activates T7-lacO in pET-28a(+) to co-express Cyt2Ba, chaperone P20 (protecting the E. coli host), and Xpp81Aa1 for maximum synergistic larval midgut lysis.",
        "usageZh": "為 GEMS-Taiwan 2024 核心高效三元殺蚊構築，於 BL21(DE3) 搭配 Kanamycin 篩選並以 IPTG 誘導表現進行幼蟲致死測試。",
        "usageEn": "Core high-potency ternary larvicide from GEMS-Taiwan 2024; induce with IPTG in BL21(DE3) (KanR) for larval bioassays.",
        "components": [
            _c("promoter", "T7-lacO (pET28a)", "pET-28a(+) T7-lacO 誘導啟動子", "pET-28a(+) T7-lacO Promoter",
               "經 DNA 序列實測確認之 pET-28a(+) T7 啟動子與 lacO 操縱位，於 BL21(DE3) 受 IPTG 嚴密誘導。",
               "Sequence-verified T7 promoter + lacO operator from pET-28a(+), tightly IPTG-inducible in BL21(DE3).",
               part_id="BBF10K_003378", note_zh="IPTG 嚴密誘導 (pET28a)", note_en="Tight IPTG drive (pET28a)"),
            _pet28a_rbs(),
            _c("cds", "Cyt2Ba", "蘇力菌溶細胞毒素", "Bt Cytolytic Toxin",
               "破壞蚊幼蟲中腸磷脂質雙層並作為受體橋樑，顯著延緩抗藥性產生。",
               "Permeabilizes larval midgut membranes and acts as a synergistic receptor bridge.",
               part_id="BBa_K5066000", note_zh="溶細胞破膜增效", note_en="Cytolytic synergy"),
            _c("cds", "P20", "蘇力菌輔助伴侶蛋白", "Bt Helper Chaperone P20",
               "20 kDa Bti 輔助蛋白，穩定 Cyt2Ba 摺疊、提升產量並降低其對大腸桿菌宿主之自毒效應。",
               "20 kDa Bti helper protein stabilizing Cyt2Ba folding and protecting the E. coli host.",
               note_zh="穩定摺疊並保護宿主", note_en="Stabilizes Cyt2Ba & host"),
            _c("cds", "Xpp81Aa1", "蘇力菌殺蚊結晶毒素", "Bt Larvicidal Toxin",
               "與 Cyt2Ba 高度協同之專一性殺蚊毒素，共同加速蚊幼蟲中腸崩解。",
               "Mosquito-specific Bt toxin synergizing with Cyt2Ba to rapidly lyse larval midgut.",
               part_id="BBa_K5066001", note_zh="協同殺蚊結晶毒", note_en="Synergistic Bt toxin"),
            _histag(),
        ],
    },
    "BBa_K5066008": {
        "summaryZh": "GEMS-Taiwan 2024（世界冠軍）P20 輔助型 Cyt2Ba 表現卡匣（1,432 bp）：以 Gibson Assembly 接入 pET-28a(+)，DNA 序列實測帶有 pET T7g10 RBS，透過輔助蛋白 P20 解決 Cyt2Ba 單獨表現之宿主毒性。",
        "summaryEn": "GEMS-Taiwan 2024 (Grand Prize) P20-assisted Cyt2Ba cassette (1,432 bp) Gibson-assembled into pET-28a(+) with sequence-verified pET T7g10 RBS to rescue host viability.",
        "mechanismZh": "由 pET-28a(+) T7-lacO 誘導表現 P20 與 Cyt2Ba；P20 伴侶蛋白阻止新生 Cyt2Ba 攻擊宿主細胞膜並促進穩定包涵體累積，使大腸桿菌能高產量累積活性 Cyt2Ba。",
        "mechanismEn": "Driven by pET-28a(+) T7-lacO, P20 chaperones nascent Cyt2Ba to prevent host-membrane lysis and promote high-yield crystal accumulation.",
        "usageZh": "於 BL21(DE3) (pET-28a(+), KanR) 以 IPTG 誘導表現，作為 Cyt2Ba 高產量單毒素基準並驗證 P20 護菌效能。",
        "usageEn": "Induce with IPTG in BL21(DE3) (pET-28a(+), KanR) as a high-yield Cyt2Ba control and P20 host-rescue benchmark.",
        "components": [
            _pet28a_rbs(),
            _c("cds", "P20", "蘇力菌輔助伴侶蛋白", "Bt Helper Chaperone P20",
               "協助 Cyt2Ba 正確摺疊並保護大腸桿菌宿主免於溶細胞毒素自毒。",
               "Chaperones Cyt2Ba folding while shielding E. coli from cytolytic self-toxicity.",
               note_zh="促摺疊 / 降宿主毒性", note_en="Folding & host protection"),
            _c("cds", "Cyt2Ba", "蘇力菌溶細胞毒素", "Bt Cytolytic Toxin",
               "病媒蚊幼蟲中腸破膜毒素，具廣譜協同殺蚊與抗耐藥潛力。",
               "Mosquito larval midgut pore-forming toxin with strong synergistic potential.",
               part_id="BBa_K5066000", note_zh="核心破膜殺蚊毒素", note_en="Core cytolytic toxin"),
            _histag(),
        ],
    },
    "BBa_K5066011": {
        "summaryZh": "GEMS-Taiwan 2024（世界冠軍）雙順反子殺蚊毒素操作子（Xpp81Aa1 + B0030 + Cyt2Ba，2,029 bp）：DNA 序列實測以 BBa_B0030 連接兩種不同作用機制之蘇力菌毒素，透過 Gibson Assembly 接入 pET-28a(+) 誘導表現。",
        "summaryEn": "GEMS-Taiwan 2024 (Grand Prize) bicistronic Bt larvicide operon (Xpp81Aa1 + B0030 + Cyt2Ba, 2,029 bp) Gibson-assembled into pET-28a(+) for complementary midgut lysis.",
        "mechanismZh": "於 pET-28a(+) 中由 T7-lacO 誘導轉錄雙順反子 mRNA，內部 BBa_B0030 啟動下游 Cyt2Ba 翻譯；受體依賴型 Xpp81Aa1 與磷脂質結合型 Cyt2Ba 形成互補穿孔協同毒性。",
        "mechanismEn": "Transcribed as a bicistronic mRNA in pET-28a(+) with internal B0030 driving Cyt2Ba; receptor-binding Xpp81Aa1 and lipid-binding Cyt2Ba act synergistically.",
        "usageZh": "以 Gibson Assembly 選殖入 pET-28a(+) (KanR) 於 BL21(DE3) 誘導表現，與含 P20 三元版（BBa_K5066007）比較產率與殺蟲協同指數。",
        "usageEn": "Clone into pET-28a(+) (KanR) in BL21(DE3) and benchmark synergism against the P20-assisted ternary construct (BBa_K5066007).",
        "components": [
            _c("cds", "Xpp81Aa1", "蘇力菌殺蚊結晶毒素", "Bt Larvicidal Toxin",
               "第一基因（BBa_K5066001）：鎖定蚊幼蟲中腸上皮細胞造成滲透壓崩解。",
               "First ORF (BBa_K5066001): mosquito-specific Bt toxin lysing larval midgut epithelium.",
               part_id="BBa_K5066001", note_zh="第一 ORF · 受體專一毒素", note_en="ORF 1 · Receptor-specific toxin"),
            _b0030(),
            _c("cds", "Cyt2Ba", "蘇力菌溶細胞毒素", "Bt Cytolytic Toxin",
               "第二基因（BBa_K5066000）：由 B0030 啟動翻譯，磷脂質破膜放大殺蚊致死率並抑制抗藥性。",
               "Second ORF (BBa_K5066000) driven by B0030: phospholipid pore-forming toxin amplifying lethality.",
               part_id="BBa_K5066000", note_zh="第二 ORF · 破膜協同增效", note_en="ORF 2 · Membrane-lytic synergy"),
            _histag(),
        ],
    },

    # =====================================================================
    # 4. GEMS-Taiwan 2023 (Biofilm / Curli Control) — 2 Full + 2 Operons
    # =====================================================================
    "BBa_K4852045": {
        "summaryZh": "GEMS-Taiwan 2023 生物膜（Curli 纖維）生成裝置（3,131 bp）：整合大腸桿菌 MG1655 來源之 csg 操作子核心基因（CsgBAC 結構次單元、BBa_B0034 與 CsgEFG 分泌組裝複合體），驅動胞外澱粉樣 Curli 奈米纖維與生物膜形成。",
        "summaryEn": "GEMS-Taiwan 2023 biofilm-producing construct (3,131 bp) assembling E. coli MG1655 curli operons (CsgBAC structural subunits, BBa_B0034, and CsgEFG secretion machinery) to synthesize extracellular curli biofilm.",
        "mechanismZh": "CsgA/CsgB 為胞外 Curli 澱粉樣纖維主結構與成核蛋白，由外膜通道複合體 CsgEFG 精準分泌並於細胞表面聚合形成緻密生物膜基質，可與 MetJ 負回饋裝置（BBa_K4852048）配對調控厚度。",
        "mechanismEn": "CsgA/CsgB structural/nucleator subunits are exported across the outer membrane by CsgEFG and polymerize into extracellular curli amyloid biofilm.",
        "usageZh": "轉形於大腸桿菌後以剛果紅（Congo Red）平板或結晶紫（Crystal Violet）染色定量生物膜生成量；可搭配 BBa_K4852048（MetJ 調控裝置）限制過度生成。",
        "usageEn": "Quantify biofilm formation via Congo Red agar or Crystal Violet staining in E. coli; pair with MetJ construct (BBa_K4852048) to cap thickness.",
        "components": [
            _c("module", "CsgBAC (K4852043)", "Curli 纖維結構操作子", "Curli Structural Operon",
               "1,368 bp 操作子（BBa_K4852043）：包含纖維主體 CsgA、表面成核蛋白 CsgB 與周質伴侶 CsgC。",
               "1,368-bp operon (BBa_K4852043) encoding major subunit CsgA, surface nucleator CsgB, and chaperone CsgC.",
               part_id="BBa_K4852043", note_zh="Curli 澱粉樣纖維主體", note_en="Curli amyloid subunits"),
            _b0034(),
            _c("module", "CsgEFG (K4852042)", "Curli 胞外分泌組裝複合體", "Curli Secretion Machinery",
               "1,641 bp 操作子（BBa_K4852042）：外膜孔道蛋白 CsgG 與輔助組裝因子 CsgE/CsgF。",
               "1,641-bp operon (BBa_K4852042) encoding outer-membrane channel CsgG and assembly factors CsgE/CsgF.",
               part_id="BBa_K4852042", note_zh="外膜分泌與表面組裝", note_en="Outer-membrane export"),
        ],
    },
    "BBa_K4852048": {
        "summaryZh": "GEMS-Taiwan 2023 生物膜負回饋調控迴路（MetJ 抑制系統，5,474 bp）：DNA 序列實測整合 pLac/lacO、J23100、B0034、tetO、MetJ 抑制蛋白與 B0010 終止子，於高細胞密度時結合 metbox 操縱位動態抑制生物膜過度增生。",
        "summaryEn": "GEMS-Taiwan 2023 biofilm negative-feedback regulatory circuit (5,474 bp): sequence-verified multi-unit circuit carrying pLac/lacO, J23100, B0034, tetO, MetJ repressor, and B0010 terminator to throttle curli biofilm.",
        "mechanismZh": "多模組負回饋迴路：感測群體感應/調控訊號後表現 MetJ 轉錄抑制蛋白（BBa_K4852002），與輔抑制子 SAM 結合並鎖定目標啟動子上的 metbox（BBa_K4852005），阻斷 Curli 基因表現防止生物膜堵塞。",
        "mechanismEn": "Multi-module negative feedback circuit expressing MetJ repressor (BBa_K4852002), which binds SAM and locks metbox operators (BBa_K4852005) to cap biofilm thickness.",
        "usageZh": "與含 metbox 操縱位之 csg 生物膜生成裝置（BBa_K4852045）共表現，建立具自我限幅能力的工程生物膜。",
        "usageEn": "Co-express with the metbox-regulated csg biofilm construct (BBa_K4852045) for self-limiting biofilm control.",
        "components": [
            _c("promoter", "pLac / J23100", "多層調控啟動子組", "Multi-layer Regulatory Promoters",
               "經 DNA 序列實測包含 pLac/lacO 與 J23100 啟動子元件，驅動群體感應與 MetJ 抑制支路。",
               "Sequence-verified pLac/lacO and J23100 promoter elements driving the quorum-sensing and MetJ branches.",
               part_id="BBa_J23100", note_zh="序列實測含 pLac + J23100", note_en="Verified pLac + J23100"),
            _b0034(),
            _c("cds", "MetJ (K4852002)", "甲硫胺酸轉錄抑制蛋白", "MetJ Transcriptional Repressor",
               "大腸桿菌抑制子 MetJ（BBa_K4852002），結合 SAM 後高親和力辨識 metbox 抑制下游生物膜基因。",
               "E. coli MetJ repressor (BBa_K4852002) binding SAM and metbox operators to repress biofilm genes.",
               part_id="BBa_K4852002", note_zh="結合 metbox 抑制生物膜", note_en="Binds metbox to repress"),
            _c("operator", "metbox / tetO", "負回饋操縱位點", "Feedback Operator Sites",
               "含 metbox 靶點（BBa_K4852005）與序列實測之 tetO 調控位點，實現生物膜雙重負回饋閘控。",
               "Includes metbox target (BBa_K4852005) and sequence-verified tetO operator for feedback gating.",
               part_id="BBa_K4852005", note_zh="MetJ 負回饋靶點", note_en="MetJ feedback target"),
            _c("terminator", "BBa_B0010", "rrnB T1 轉錄終止子", "rrnB T1 Terminator",
               "經 DNA 序列實測確認之內在型轉錄終止子 BBa_B0010。",
               "Sequence-verified intrinsic terminator BBa_B0010.",
               part_id="BBa_J428092", note_zh="序列實測 B0010 終止子", note_en="Verified B0010 terminator"),
        ],
    },
    # GEMS-Taiwan 2023 Multi-gene operons (keep in 'other' + SBOL!)
    "BBa_K4852043": {
        "forceCategory": False,
        "summaryZh": "GEMS-Taiwan 2023 Curli 生物膜結構操作子（CsgBAC，1,368 bp）：依序編碼表面成核蛋白 CsgB、主要澱粉樣纖維次單元 CsgA 與周質防提前聚集伴侶 CsgC。",
        "summaryEn": "GEMS-Taiwan 2023 curli structural operon (CsgBAC, 1,368 bp) encoding surface nucleator CsgB, major amyloid subunit CsgA, and periplasmic chaperone CsgC.",
        "mechanismZh": "三基因操作子共同負責澱粉樣纖維材料本身：CsgC 防止 CsgA 在胞內誤聚，分泌出外膜後由固定於細胞表面的 CsgB 成核引導 CsgA 聚合成 Curli 奈米纖維（須搭配 CsgEFG BBa_K4852042 分泌）。",
        "mechanismEn": "CsgC prevents premature intracellular aggregation of CsgA; after export via CsgEFG (BBa_K4852042), surface-anchored CsgB nucleates CsgA polymerization into curli fibers.",
        "usageZh": "與 CsgEFG 分泌操作子（BBa_K4852042）共同組裝為完整生物膜裝置（見 BBa_K4852045）。",
        "usageEn": "Assemble alongside the CsgEFG export operon (BBa_K4852042) to form the complete biofilm device (BBa_K4852045).",
        "components": [
            _c("cds", "CsgB", "表面成核蛋白", "Surface Nucleator CsgB", "錨定於大腸桿菌外膜表面，作為模板啟動 CsgA 聚合形成 Curli 纖維。", "Anchored on the outer membrane to nucleate CsgA polymerization.", note_zh="Curli 聚合起點", note_en="Curli nucleator"),
            _c("cds", "CsgA", "Curli 主要纖維次單元", "Major Curli Subunit CsgA", "澱粉樣奈米纖維主要結構蛋白，聚合後構成堅固生物膜基質。", "Major amyloid subunit polymerizing into the biofilm matrix.", note_zh="生物膜纖維主體", note_en="Main fiber subunit"),
            _c("cds", "CsgC", "周質伴侶保護蛋白", "Periplasmic Chaperone CsgC", "抑制 CsgA 於周質空間提前聚集，保護宿主細胞免受澱粉樣毒性。", "Prevents premature CsgA amyloid aggregation inside the periplasm.", note_zh="防止胞內提前聚集", note_en="Anti-aggregation chaperone"),
        ],
    },
    "BBa_K4852042": {
        "forceCategory": False,
        "summaryZh": "GEMS-Taiwan 2023 Curli 生物膜分泌組裝操作子（CsgEFG，1,641 bp）：依序編碼分泌專一性因子 CsgE、外膜成核輔助蛋白 CsgF 與外膜九聚體分泌孔道 CsgG。",
        "summaryEn": "GEMS-Taiwan 2023 curli secretion operon (CsgEFG, 1,641 bp) encoding specificity factor CsgE, surface assembly factor CsgF, and outer-membrane pore CsgG.",
        "mechanismZh": "CsgG 於外膜形成跨膜孔道，CsgE 負責於周質端將 CsgA/B 遞送至孔道，CsgF 則位於胞外端協助 CsgB 錨定並啟動纖維組裝（須搭配 CsgBAC BBa_K4852043）。",
        "mechanismEn": "CsgG forms the outer-membrane secretion pore, CsgE delivers CsgA/B from the periplasm, and CsgF tethers CsgB on the cell surface (pair with CsgBAC BBa_K4852043).",
        "usageZh": "與 CsgBAC 結構操作子（BBa_K4852043）共同組裝為完整生物膜生成系統（見 BBa_K4852045）。",
        "usageEn": "Pair with CsgBAC (BBa_K4852043) to assemble the complete curli biofilm system (BBa_K4852045).",
        "components": [
            _c("cds", "CsgE", "周質分泌專一性因子", "Periplasmic Specificity Factor", "於周質空間辨識 CsgA/CsgB 並引導其通過 CsgG 孔道。", "Recruits CsgA/CsgB in the periplasm and directs them to the CsgG pore.", note_zh="遞送 CsgA/B 至孔道", note_en="Delivers CsgA/B to pore"),
            _c("cds", "CsgF", "外膜表面組裝輔助蛋白", "Surface Assembly Factor", "結合於 CsgG 胞外開口，負責固定 CsgB 並啟動 Curli 纖維延伸。", "Binds extracellular CsgG to anchor CsgB for fiber nucleation.", note_zh="協助 CsgB 外膜錨定", note_en="Anchors CsgB on surface"),
            _c("cds", "CsgG", "外膜分泌孔道蛋白", "Outer-Membrane Secretion Pore", "九聚體 β-桶狀跨外膜通道，負責將未摺疊之 CsgA/CsgB 分泌至胞外。", "Nonameric β-barrel outer-membrane channel exporting CsgA/CsgB.", note_zh="外膜跨膜分泌通道", note_en="Outer-membrane pore"),
        ],
    },

    # =====================================================================
    # 5. GEMS-Taiwan 2022 (All 7 Registry /composition verified!)
    # =====================================================================
    "BBa_K4137006": {
        "summaryZh": "GEMS-Taiwan 2022 解毒蛋白 CcdA-6×His 表現裝置：官方組成為 P_mles 啟動子+RBS（BBa_K4137005）＋ CcdA-6×His（BBa_K4137000）＋ BBa_B1006 終止子（與 Myc 標籤版 BBa_K4137012 互為配對版本）。",
        "summaryEn": "GEMS-Taiwan 2022 CcdA-6×His antitoxin construct: Registry-verified BBa_K4137005 (P_mles + RBS) + BBa_K4137000 (CcdA-6×His) + BBa_B1006 (6×His-tagged counterpart of BBa_K4137012).",
        "mechanismZh": "於實驗室培養基添加 L-蘋果酸時，MleR（BBa_K4137008）活化 P_mles 表現 CcdA-6×His 抗毒素中和 CcdB；一旦工程菌逸散至無蘋果酸環境則停止表現 CcdA 而觸發自殺開關。",
        "mechanismEn": "In malate-supplemented lab media, MleR (BBa_K4137008) activates P_mles to express CcdA-6×His and neutralize CcdB; escaping to malate-free environments triggers cell death.",
        "usageZh": "與 Myc 標籤版 CcdB 毒素裝置（BBa_K4137007）及 MleR 感測裝置（BBa_K4137008）搭配，可利用 His vs Myc 標籤分別定量抗毒素與毒素表現量。",
        "usageEn": "Pair with Myc-tagged CcdB (BBa_K4137007) and MleR (BBa_K4137008) for orthogonal anti-His / anti-Myc kill-switch verification.",
        "components": [
            _c("promoter", "P_mles+RBS (K4137005)", "蘋果酸誘導啟動子＋RBS", "Malate-inducible P_mles + RBS",
               "官方登錄之複合啟動子與 RBS（BBa_K4137005），於 L-蘋果酸與 MleR 同時存在時啟動下游表現。",
               "Registry-verified P_mles promoter + RBS (BBa_K4137005), activated by L-malate + MleR.",
               note_zh="蘋果酸 + MleR 誘導", note_en="Malate + MleR inducible"),
            _c("cds", "CcdA-6×His (K4137000)", "6×His 標籤 CcdA 抗毒素", "6×His-tagged CcdA Antitoxin",
               "CcdA 抗毒素融合 C 端 6×His 標籤（BBa_K4137000），緊密結合 CcdB 保護宿主 DNA 旋轉酶。",
               "CcdA antitoxin fused to 6×His tag (BBa_K4137000), neutralizing CcdB to protect DNA gyrase.",
               part_id="BBa_K4137000", note_zh="6×His 版解毒蛋白", note_en="6×His antitoxin variant"),
            _b1006(),
        ],
    },
    "BBa_K4137007": {
        "summaryZh": "GEMS-Taiwan 2022 殺傷開關毒素裝置（pLac+pET28a RBS+CcdB-Myc+B1006）：官方組成為 pLac（BBa_K4137004）＋ pET-28a(+) RBS（BBa_K4137015）＋ CcdB-Myc（BBa_K4137001）＋ BBa_B1006，作為生物安全自殺開關之致死端。",
        "summaryEn": "GEMS-Taiwan 2022 kill-switch toxin device: Registry-verified BBa_K4137004 (pLac) + BBa_K4137015 (pET28a RBS) + BBa_K4137001 (CcdB-Myc) + BBa_B1006.",
        "mechanismZh": "pLac 搭配 pET28a 強效 RBS 持續表現 CcdB-Myc 毒素，鎖死 DNA 旋轉酶 GyrA 次單元導致 DNA 斷裂與細菌死亡；僅在 CcdA 抗毒素同步表現時細胞方能存活。",
        "mechanismEn": "pLac + pET28a RBS drives CcdB-Myc to poison DNA gyrase GyrA, enforcing lethal biocontainment unless neutralized by CcdA antitoxin.",
        "usageZh": "構築與保存時須使用 ccdB 抗性菌株（DB3.1 / ccdB Survival）或同步共轉形 CcdA 抗毒素質體（BBa_K4137006）。",
        "usageEn": "Propagate in a ccdB-resistant host (DB3.1 / ccdB Survival) or co-transform with CcdA (BBa_K4137006).",
        "components": [
            _c("promoter", "pLac (K4137004)", "Lac 啟動子", "Lac Promoter",
               "官方登錄之 pLac 啟動子（BBa_K4137004），於 LB 培養基持續驅動 CcdB 毒素表現。",
               "Registry-verified pLac promoter (BBa_K4137004) driving baseline/IPTG-inducible CcdB expression.",
               note_zh="驅動 CcdB 毒素", note_en="Drives CcdB toxin"),
            _pet28a_rbs(),
            _c("cds", "CcdB-Myc (K4137001)", "Myc 標籤 DNA 旋轉酶毒素", "Myc-tagged CcdB Toxin",
               "CcdB 毒素融合 C 端 Myc 標籤（BBa_K4137001），抑制 GyrA 阻斷負超螺旋誘發細胞死亡。",
               "CcdB toxin fused to Myc tag (BBa_K4137001), poisoning GyrA to enforce biocontainment.",
               part_id="BBa_K4137001", note_zh="Myc 版致死毒素", note_en="Myc-tagged lethal toxin"),
            _b1006(),
        ],
    },
    "BBa_K4137008": {
        "summaryZh": "GEMS-Taiwan 2022 蘋果酸感測調節蛋白裝置（T7+pET28a RBS+MleR-6×His+B1006）：官方組成為 T7 啟動子（BBa_J64997）＋ pET-28a(+) RBS（BBa_K4137015）＋ MleR-6×His（BBa_K4137002）＋ BBa_B1006，感測 L-蘋果酸存活訊號。",
        "summaryEn": "GEMS-Taiwan 2022 malate-sensing regulator construct: Registry-verified BBa_J64997 (T7) + BBa_K4137015 (pET28a RBS) + BBa_K4137002 (MleR-6×His) + BBa_B1006.",
        "mechanismZh": "T7 啟動子搭配 pET28a RBS 表現 MleR-6×His 調節蛋白；當環境存在 L-蘋果酸時，MleR 結合蘋果酸並活化 CcdA 裝置上的 P_mles 啟動子，開啟抗毒素保護實驗室內工程菌。",
        "mechanismEn": "T7 + pET28a RBS expresses MleR-6×His; upon binding exogenous L-malate, MleR activates P_mles on the CcdA construct to keep engineered bacteria alive.",
        "usageZh": "於 BL21(DE3) 中與 P_mles-CcdA（BBa_K4137006 或 BBa_K4137012）共表現，並以 anti-His WB 確認 MleR 表現。",
        "usageEn": "Express in BL21(DE3) alongside P_mles-CcdA (BBa_K4137006 or BBa_K4137012); confirm expression via anti-His WB.",
        "components": [
            _c("promoter", "T7 (J64997)", "T7 噬菌體強啟動子", "T7 Bacteriophage Promoter",
               "官方登錄之 T7 強啟動子（BBa_J64997），由 T7 RNA 聚合酶專一驅動。",
               "Registry-verified strong T7 promoter (BBa_J64997) driven by T7 RNAP.",
               part_id="BBF10K_003378", note_zh="T7 RNAP 專一驅動", note_en="T7 RNAP driven"),
            _pet28a_rbs(),
            _c("cds", "MleR-6×His (K4137002)", "6×His 標籤蘋果酸活化子", "6×His-tagged Malate Activator",
               "LysR 家族轉錄活化蛋白 MleR 融合 6×His 標籤（BBa_K4137002），結合 L-蘋果酸後活化 P_mles。",
               "LysR-family activator MleR fused to 6×His (BBa_K4137002), binding L-malate to activate P_mles.",
               part_id="BBa_K4137002", note_zh="6×His 蘋果酸感測器", note_en="6×His malate sensor"),
            _b1006(),
        ],
    },
    "BBa_K4137009": {
        "summaryZh": "GEMS-Taiwan 2022 分泌型幾丁質酶表現裝置：官方組成為 T7（BBa_J64997）＋ pET-28a(+) RBS（BBa_K4137015）＋ YebF-GS-Chi18h8-6×His 融合蛋白（BBa_K4137003）＋ BBa_B1006，將幾丁質酶直接分泌至胞外分解真菌細胞壁。",
        "summaryEn": "GEMS-Taiwan 2022 secreted chitinase construct: Registry-verified BBa_J64997 (T7) + BBa_K4137015 (pET28a RBS) + BBa_K4137003 (YebF-GS-Chi18h8-6×His) + BBa_B1006.",
        "mechanismZh": "T7 強啟動子與 pET28a RBS 驅動 YebF–GS–Chi18h8–6×His 表現；YebF 載體蛋白自動攜帶 Chi18h8 穿過大腸桿菌內外膜分泌至培養液，直接水解病原真菌幾丁質細胞壁。",
        "mechanismEn": "T7 + pET28a RBS drives YebF–GS–Chi18h8–6×His; the YebF carrier exports Chi18h8 across both E. coli membranes to hydrolyze fungal chitin cell walls.",
        "usageZh": "於 BL21(DE3) 以 IPTG 誘導表現，收集上清液即可以 anti-His WB 與膠體幾丁質平板透明圈測試胞外酵素活性。",
        "usageEn": "Induce with IPTG in BL21(DE3); assay culture supernatant by anti-His WB and colloidal chitin clearance halos.",
        "components": [
            _c("promoter", "T7 (J64997)", "T7 噬菌體強啟動子", "T7 Bacteriophage Promoter",
               "官方登錄之 T7 強啟動子（BBa_J64997），於 BL21(DE3) 大量轉錄幾丁質酶融合蛋白。",
               "Registry-verified strong T7 promoter (BBa_J64997) driving high-level chitinase fusion expression.",
               part_id="BBF10K_003378", note_zh="IPTG / T7 強效驅動", note_en="IPTG / T7 high drive"),
            _pet28a_rbs(),
            _c("signal", "YebF", "大腸桿菌胞外分泌載體", "E. coli Extracellular Carrier",
               "小型可溶性分泌蛋白（BBa_K2922002），作為 N 端載體將融合酵素直接分泌至培養液。",
               "Small soluble carrier (BBa_K2922002) exporting fused passenger enzymes into E. coli media.",
               note_zh="跨雙層膜胞外分泌載體", note_en="Extracellular export carrier"),
            _c("linker", "GS Linker", "甘胺酸-絲胺酸柔性連接子", "Flexible GS Linker",
               "柔性連接肽（BBa_J18921），分隔 YebF 與 Chi18h8 催化域避免空間干擾。",
               "Flexible Gly-Ser linker (BBa_J18921) preventing steric hindrance between YebF and Chi18h8.",
               note_zh="避免融合域立體阻礙", note_en="Prevents steric hindrance"),
            _c("cds", "Chi18h8-6×His", "廣譜耐鹽幾丁質酶", "Broad-spectrum Chitinase Chi18h8",
               "GH18 家族幾丁質水解酶（整合於融合模組 BBa_K4137003，附 C 端 6×His），降解病原真菌 β-1,4 幾丁質。",
               "GH18-family chitinase (in fusion BBa_K4137003, with 6×His) hydrolyzing fungal β-1,4 chitin.",
               part_id="BBa_K4137003", note_zh="降解病原真菌幾丁質", note_en="Degrades fungal chitin"),
            _b1006(),
        ],
    },
    "BBa_K4137012": {
        "summaryZh": "GEMS-Taiwan 2022 解毒蛋白 CcdA-Myc 表現裝置：官方組成為 P_mles+RBS（BBa_K4137005）＋ CcdA-Myc（BBa_K4137010）＋ BBa_B1006，為 6×His 版（BBa_K4137006）之 Myc 標籤配對版本。",
        "summaryEn": "GEMS-Taiwan 2022 CcdA-Myc antitoxin construct: Registry-verified BBa_K4137005 (P_mles + RBS) + BBa_K4137010 (CcdA-Myc) + BBa_B1006 (Myc-tagged counterpart of BBa_K4137006).",
        "mechanismZh": "在有 L-蘋果酸與 MleR 存在的條件下，P_mles 啟動 CcdA-Myc 表現以中和胞內 CcdB 毒素；改用 Myc 標籤便於與 6×His 標記之 CcdB（BBa_K4137013）同步進行正交 Western Blot 定量。",
        "mechanismEn": "L-malate + MleR activates P_mles to express CcdA-Myc, neutralizing CcdB; the Myc tag pairs orthogonally with 6×His-tagged CcdB (BBa_K4137013).",
        "usageZh": "與 CcdB-6×His 毒素裝置（BBa_K4137013）及 MleR 裝置（BBa_K4137008）搭配，亦已整合於雙 TU 裝置 BBa_K4137014 中。",
        "usageEn": "Pair with CcdB-6×His (BBa_K4137013) and MleR (BBa_K4137008); also integrated into the dual-TU device BBa_K4137014.",
        "components": [
            _c("promoter", "P_mles+RBS (K4137005)", "蘋果酸誘導啟動子＋RBS", "Malate-inducible P_mles + RBS",
               "官方登錄之 P_mles 啟動子與 RBS 複合模組（BBa_K4137005），受蘋果酸與 MleR 閘控。",
               "Registry-verified P_mles promoter + RBS (BBa_K4137005) gated by malate and MleR.",
               note_zh="蘋果酸開啟存活路徑", note_en="Malate-gated survival"),
            _c("cds", "CcdA-Myc (K4137010)", "Myc 標籤 CcdA 抗毒素", "Myc-tagged CcdA Antitoxin",
               "CcdA 抗毒素融合 C 端 Myc 標籤（BBa_K4137010），中和 CcdB 並支援 anti-Myc 偵測。",
               "CcdA antitoxin fused to Myc tag (BBa_K4137010), neutralizing CcdB with anti-Myc tracking.",
               part_id="BBa_K4137010", note_zh="Myc 版解毒蛋白", note_en="Myc antitoxin variant"),
            _b1006(),
        ],
    },
    "BBa_K4137013": {
        "summaryZh": "GEMS-Taiwan 2022 殺傷開關毒素裝置（CcdB-6×His 版）：官方組成為 pLac（BBa_K4137004）＋ pET-28a(+) RBS（BBa_K4137015）＋ CcdB-6×His（BBa_K4137011）＋ BBa_B1006，供與 Myc 標記之 CcdA（BBa_K4137012）正交配對。",
        "summaryEn": "GEMS-Taiwan 2022 CcdB-6×His toxin pathway: Registry-verified BBa_K4137004 (pLac) + BBa_K4137015 (pET28a RBS) + BBa_K4137011 (CcdB-6×His) + BBa_B1006.",
        "mechanismZh": "pLac 搭配 pET28a RBS 持續表現 CcdB-6×His 毒害 DNA 旋轉酶 GyrA；因採用 6×His 標籤，可與 Myc 標記之 CcdA（BBa_K4137012）於同一樣本中分別定量毒素/抗毒素比例。",
        "mechanismEn": "pLac + pET28a RBS drives CcdB-6×His to poison GyrA; the 6×His tag pairs orthogonally with Myc-tagged CcdA (BBa_K4137012).",
        "usageZh": "需於 ccdB 抗性菌株保存，或在含蘋果酸培養基中與 P_mles-CcdA-Myc（BBa_K4137012 / BBa_K4137014）共表現。",
        "usageEn": "Maintain in a ccdB-resistant host or co-express with P_mles-CcdA-Myc (BBa_K4137012 / BBa_K4137014) in malate media.",
        "components": [
            _c("promoter", "pLac (K4137004)", "Lac 啟動子", "Lac Promoter",
               "官方登錄之 pLac 啟動子（BBa_K4137004），提供生物安全自殺開關之常駐致死表現。",
               "Registry-verified pLac promoter (BBa_K4137004) providing constitutive kill-switch lethality.",
               note_zh="常駐毒素驅動", note_en="Constitutive toxin drive"),
            _pet28a_rbs(),
            _c("cds", "CcdB-6×His (K4137011)", "6×His 標籤 DNA 旋轉酶毒素", "6×His-tagged CcdB Toxin",
               "CcdB 毒素融合 C 端 6×His 標籤（BBa_K4137011），鎖死 GyrA 阻斷 DNA 複製與超螺旋。",
               "CcdB toxin fused to 6×His tag (BBa_K4137011), poisoning GyrA unless neutralized by CcdA.",
               part_id="BBa_K4137011", note_zh="6×His 版 GyrA 毒素", note_en="6×His GyrA toxin"),
            _b1006(),
        ],
    },
    "BBa_K4137014": {
        "summaryZh": "GEMS-Taiwan 2022 雙 TU 整合抗毒素調控裝置（1,334 bp）：官方組成為 CcdA-Myc 表現模組（BBa_K4137012）串聯 MleR-6×His 蘋果酸感測模組（BBa_K4137008），單一質體即具備「感測蘋果酸 → 表現 CcdA 解毒」完整存活迴路。",
        "summaryEn": "GEMS-Taiwan 2022 dual-TU integrated antitoxin device (1,334 bp): Registry-verified tandem assembly of CcdA-Myc TU (BBa_K4137012) + MleR-6×His malate sensor TU (BBa_K4137008).",
        "mechanismZh": "TU2（BBa_K4137008）表現蘋果酸感測蛋白 MleR-6×His，當環境存在 L-蘋果酸時即反式活化同一質體上 TU1（BBa_K4137012）之 P_mles 啟動子表現 CcdA-Myc 抗毒素；移出無蘋果酸環境則自動關閉解毒。",
        "mechanismEn": "TU2 (BBa_K4137008) expresses MleR-6×His, which in L-malate media activates TU1 (BBa_K4137012) to express CcdA-Myc antitoxin; removing malate shuts off rescue.",
        "usageZh": "只需與任一 CcdB 毒素質體（BBa_K4137007 或 BBa_K4137013）雙質體共轉形於 BL21(DE3) 即可啟用完整蘋果酸依賴自殺開關。",
        "usageEn": "Co-transform with either CcdB plasmid (BBa_K4137007 or BBa_K4137013) in BL21(DE3) to deploy the complete malate kill switch.",
        "components": [
            _c("module", "CcdA-Myc TU", "蘋果酸誘導抗毒素模組 (TU1)", "Malate-Inducible Antitoxin TU (TU1)",
               "官方次模組 BBa_K4137012（P_mles+RBS → CcdA-Myc → B1006），受蘋果酸–MleR 活化產生 CcdA 解毒。",
               "Official sub-module BBa_K4137012 (P_mles+RBS → CcdA-Myc → B1006) producing antitoxin in malate.",
               part_id="BBa_K4137012", note_zh="TU1 · 抗毒素輸出端", note_en="TU1 · Antitoxin output"),
            _c("module", "MleR-6×His TU", "蘋果酸感測調節模組 (TU2)", "Malate Sensor Regulator TU (TU2)",
               "官方次模組 BBa_K4137008（T7 → pET28a RBS → MleR-6×His → B1006），偵測 L-蘋果酸並活化 TU1。",
               "Official sub-module BBa_K4137008 (T7 → pET28a RBS → MleR-6×His → B1006) sensing L-malate.",
               part_id="BBa_K4137008", note_zh="TU2 · 蘋果酸感測端", note_en="TU2 · Malate sensor"),
        ],
    },

    # =====================================================================
    # 6. 2018 InterLab Devices — 7 Parts (100% Registry + DNA verified!)
    # =====================================================================
    "BBa_I20270":  _make_interlab_2018("Positive Control", "", "BBa_J23151", "0.66 (RPU 基準)", "B0032", is_pos=True),
    "BBa_J364000": _make_interlab_2018("1 (高表現)", "BBa_J23101", "BBa_J23101", "1.00", "B0034"),
    "BBa_J364001": _make_interlab_2018("2 (中表現)", "BBa_J23106", "BBa_J23106", "0.47", "B0034"),
    "BBa_J364002": _make_interlab_2018("3 (極弱表現)", "BBa_J23117", "BBa_J23117", "0.06", "B0034"),
    "BBa_J364007": _make_interlab_2018("4 (極強表現)", "BBa_J23100", "BBa_J23100", "2.54", "B0034"),
    "BBa_J364008": _make_interlab_2018("5 (中高表現)", "BBa_J23104", "BBa_J23104", "0.72", "B0034"),
    "BBa_J364009": _make_interlab_2018("6 (弱表現)", "", "BBa_J23116", "0.16", "B0034"),

    # =====================================================================
    # 7. 2022 InterLab Devices + BioBrick Composite — 12 Parts (Verified!)
    # =====================================================================
    "BBa_J428100": {
        "summaryZh": "iGEM 2022 InterLab 陰性對照裝置（Interlab_NegC）：官方組成為 BBa_J428204（J23101 + RiboJ + B0032）＋ 非螢光佔位蛋白 LuxR（BBa_C0062）＋ 終止子 BBa_J428207，在維持相同轉錄/轉譯負擔下扣除大腸桿菌自體螢光背景。",
        "summaryEn": "iGEM 2022 InterLab Negative Control (Interlab_NegC): Registry-verified BBa_J428204 (J23101 + RiboJ + B0032) + non-fluorescent dummy CDS LuxR (BBa_C0062) + terminator BBa_J428207.",
        "mechanismZh": "刻意表現與螢光蛋白分子量相近但無螢光之 LuxR 蛋白（BBa_C0062），使陰性對照與測試組具有一致的代謝負擔與生長速率，同時提供藍/綠/紅三通道精確自體螢光零點基準。",
        "mechanismEn": "Expresses non-fluorescent LuxR (BBa_C0062) to match the translational burden of fluorescent reporters while providing a true autofluorescence zero baseline across B/G/R channels.",
        "usageZh": "每次 2022 InterLab 單色、雙色與三色量測必備之陰性對照組，扣除其各通道背景值後再換算 MEFL / MEPC / MEBFP。",
        "usageEn": "Mandatory blank control for 2022 InterLab 1-, 2-, and 3-color assays; subtract its background before unit calibration.",
        "components": [
            _c("promoter", "BBa_J23101", "組成型標準啟動子", "Constitutive Promoter",
               "位於官方複合前導模組 BBa_J428204 中之標準 Anderson 啟動子。",
               "Standard Anderson promoter inside the official BBa_J428204 leader module.",
               part_id="BBa_J23101", note_zh="RPU = 1.0 基準啟動子", note_en="RPU = 1.0 reference"),
            _riboj(),
            _b0032(),
            _c("cds", "LuxR (C0062)", "非螢光佔位蛋白 (Dummy CDS)", "Non-Fluorescent Dummy CDS",
               "官方登錄之無螢光蛋白 BBa_C0062，用來模擬螢光蛋白表現負擔而不產生螢光背景。",
               "Registry-verified non-fluorescent protein (BBa_C0062) matching reporter burden without fluorescence.",
               note_zh="模擬負擔 / 零螢光基準", note_en="Burden-matched blank"),
            _c("terminator", "BBa_J428207", "InterLab 專用終止子", "InterLab Synthetic Terminator",
               "2022 InterLab 標準合成終止子（BBa_J428207）。",
               "2022 InterLab standard synthetic terminator (BBa_J428207).",
               note_zh="標準轉錄終止子", note_en="Standard terminator"),
        ],
    },
    "BBa_J428101": {
        "summaryZh": "iGEM 2022 InterLab 單色紅色陽性對照（mCherry）：官方組成為 BBa_J428204（J23101 + RiboJ + B0032）＋ mCherry（BBa_J06504）＋ 終止子 BBa_J428207，作為雙色校正紅光通道 100% 單色基準。",
        "summaryEn": "iGEM 2022 InterLab single-color red positive control (DC_PC_ins_BBa_J06504): Registry-verified BBa_J428204 (J23101 + RiboJ + B0032) + mCherry (BBa_J06504) + BBa_J428207.",
        "mechanismZh": "J23101 經 RiboJ 核酶絕緣子與 B0032 穩定驅動 mCherry（Ex 587 / Em 610 nm），提供雙色串聯構築（BBa_J428104、BBa_J428105）之紅光單通道參照與光譜補償基準。",
        "mechanismEn": "J23101 + RiboJ + B0032 drives mCherry (Ex 587 / Em 610 nm) as the single-channel red benchmark for dual-construct compensation.",
        "usageZh": "與雙色構築同步培養量測紅光通道（Ex 587 / Em 610 nm），建立單色紅光基準值與跨通道滲漏矩陣。",
        "usageEn": "Measure alongside dual-color constructs in the red channel (Ex 587 / Em 610 nm) to build compensation matrices.",
        "components": [
            _c("promoter", "BBa_J23101", "組成型標準啟動子", "Constitutive Promoter", "位於 BBa_J428204 中之標準 Anderson 啟動子。", "Standard Anderson promoter in BBa_J428204.", part_id="BBa_J23101", note_zh="RPU = 1.0 基準", note_en="RPU = 1.0 drive"),
            _riboj(),
            _b0032(),
            _c("cds", "mCherry (J06504)", "紅色螢光報導蛋白", "Red Fluorescent Protein", "光穩定性極佳之單體紅色螢光蛋白（Ex 587 / Em 610 nm）。", "Photostable monomeric red fluorescent protein (Ex 587 / Em 610 nm).", note_zh="Ex 587 / Em 610 nm", note_en="Ex 587 / Em 610 nm"),
            _c("terminator", "BBa_J428207", "InterLab 專用終止子", "InterLab Terminator", "2022 InterLab TU1 標準終止子（BBa_J428207）。", "2022 InterLab TU1 standard terminator (BBa_J428207).", note_zh="TU1 終止子", note_en="TU1 terminator"),
        ],
    },
    "BBa_J428102": {
        "summaryZh": "iGEM 2022 InterLab 單色綠色陽性對照（GFPmut3b）：官方組成為 BBa_J428204（J23101 + RiboJ + B0032）＋ GFPmut3b（BBa_K2656022）＋ 終止子 BBa_J428207，作為雙色校正綠光通道與 MEFL 參照基準。",
        "summaryEn": "iGEM 2022 InterLab single-color green positive control (DC_PC_ins_K2656022): Registry-verified BBa_J428204 (J23101 + RiboJ + B0032) + GFPmut3b (BBa_K2656022) + BBa_J428207.",
        "mechanismZh": "J23101 經 RiboJ 絕緣子與 B0032 驅動 GFPmut3b（Ex 501 / Em 511 nm），提供雙色串聯構築（BBa_J428106、BBa_J428107）之綠光單通道參照與光譜補償基準。",
        "mechanismEn": "J23101 + RiboJ + B0032 drives GFPmut3b (Ex 501 / Em 511 nm) as the single-channel green reference for dual-construct calibration.",
        "usageZh": "與雙色構築及陰性對照同步量測綠光通道（Ex 485 / Em 510 nm），用於流式細胞儀螢光補償與表現量比對。",
        "usageEn": "Run alongside dual-color constructs and NegC in the green channel (Ex 485 / Em 510 nm).",
        "components": [
            _c("promoter", "BBa_J23101", "組成型標準啟動子", "Constitutive Promoter", "位於 BBa_J428204 中之標準 Anderson 啟動子。", "Standard Anderson promoter in BBa_J428204.", part_id="BBa_J23101", note_zh="RPU = 1.0 基準", note_en="RPU = 1.0 drive"),
            _riboj(),
            _b0032(),
            _c("cds", "GFPmut3b (K2656022)", "綠色螢光報導蛋白", "Green Fluorescent Protein", "快速成熟綠色螢光蛋白（Ex 501 / Em 511 nm）。", "Fast-maturing green fluorescent protein (Ex 501 / Em 511 nm).", part_id="BBa_J119040", note_zh="Ex 501 / Em 511 nm", note_en="Ex 501 / Em 511 nm"),
            _c("terminator", "BBa_J428207", "InterLab 專用終止子", "InterLab Terminator", "2022 InterLab TU1 標準終止子（BBa_J428207）。", "2022 InterLab TU1 standard terminator (BBa_J428207).", note_zh="TU1 終止子", note_en="TU1 terminator"),
        ],
    },
    "BBa_J428104": _make_interlab_dc("BBa_J428101", "mCherry", "紅光 610 nm", "Red 610 nm", "GFPmut3b", "BBa_J428102", "綠光 511 nm", "Green 511 nm"),
    "BBa_J428105": _make_interlab_dc("BBa_J428101", "mCherry", "紅光 610 nm", "Red 610 nm", "mTagBFP", "BBa_K592100", "藍光 457 nm", "Blue 457 nm"),
    "BBa_J428106": _make_interlab_dc("BBa_J428102", "GFPmut3b", "綠光 511 nm", "Green 511 nm", "mTagBFP", "BBa_K592100", "藍光 457 nm", "Blue 457 nm"),
    "BBa_J428107": _make_interlab_dc("BBa_J428102", "GFPmut3b", "綠光 511 nm", "Green 511 nm", "mCherry", "BBa_J428101", "紅光 610 nm", "Red 610 nm"),
    "BBa_J428108": _make_interlab_dc("BBa_J428103", "mTagBFP", "藍光 457 nm", "Blue 457 nm", "mCherry", "BBa_J428101", "紅光 610 nm", "Red 610 nm"),
    "BBa_J428109": _make_interlab_dc("BBa_J428103", "mTagBFP", "藍光 457 nm", "Blue 457 nm", "GFPmut3b", "BBa_J428102", "綠光 511 nm", "Green 511 nm"),
    "BBa_J428110": {
        "summaryZh": "iGEM 2022 InterLab 三色校正單色裝置（mRFP1）：經 DNA 序列確認組成為 BBa_J23101 ＋ BBa_B0032 ＋ mRFP1（BBa_E1010）＋ BBa_B0015，用於多色流式細胞儀紅光光譜校正。",
        "summaryEn": "iGEM 2022 InterLab Three-Colors calibration device: sequence-verified BBa_J23101 + BBa_B0032 + mRFP1 (BBa_E1010) + BBa_B0015.",
        "mechanismZh": "以 BBa_J23101 + BBa_B0032 穩定表現 mRFP1（Ex 584 / Em 607 nm）並由 B0015 終止，與 mCherry（BBa_J428111）及 GFPmut3b（BBa_J428112）建立三色校準基準。",
        "mechanismEn": "J23101 + B0032 expresses mRFP1 (Ex 584 / Em 607 nm) terminated by B0015 for three-color calibration alongside BBa_J428111 and BBa_J428112.",
        "usageZh": "搭配 BBa_J428111、BBa_J428112 與陰性對照 BBa_J428100 進行三色流式細胞儀雷射校正。",
        "usageEn": "Run with BBa_J428111, BBa_J428112, and NegC (BBa_J428100) for three-color cytometry calibration.",
        "components": [
            _c("promoter", "BBa_J23101", "組成型標準啟動子", "Constitutive Promoter", "序列實測為 Anderson 標準啟動子 BBa_J23101。", "Sequence-verified Anderson promoter BBa_J23101.", part_id="BBa_J23101", note_zh="RPU = 1.0 基準", note_en="RPU = 1.0 drive"),
            _b0032(),
            _c("cds", "mRFP1 (E1010)", "經典單體紅色螢光蛋白", "Monomeric Red Fluorescent Protein", "經典單體紅螢光蛋白（Ex 584 / Em 607 nm）。", "Classic monomeric RFP (Ex 584 / Em 607 nm).", note_zh="Ex 584 / Em 607 nm", note_en="Ex 584 / Em 607 nm"),
            _b0015(),
        ],
    },
    "BBa_J428111": {
        "summaryZh": "iGEM 2022 InterLab 三色校正單色裝置（mCherry）：經 DNA 序列確認組成為 BBa_J23101 ＋ BBa_B0032 ＋ mCherry（BBa_J06504）＋ BBa_B0015，提供高耐光性紅光校正通道。",
        "summaryEn": "iGEM 2022 InterLab Three-Colors calibration device: sequence-verified BBa_J23101 + BBa_B0032 + mCherry (BBa_J06504) + BBa_B0015.",
        "mechanismZh": "以 BBa_J23101 + BBa_B0032 表現 mCherry（Ex 587 / Em 610 nm）並由 B0015 終止，相較 mRFP1 成熟更快且光穩定性更高。",
        "mechanismEn": "J23101 + B0032 expresses photostable mCherry (Ex 587 / Em 610 nm) with B0015 termination.",
        "usageZh": "搭配 BBa_J428110、BBa_J428112 與 BBa_J428100 進行三色定量與微球校正。",
        "usageEn": "Use with BBa_J428110, BBa_J428112, and BBa_J428100 for multi-color bead calibration.",
        "components": [
            _c("promoter", "BBa_J23101", "組成型標準啟動子", "Constitutive Promoter", "序列實測為 Anderson 標準啟動子 BBa_J23101。", "Sequence-verified Anderson promoter BBa_J23101.", part_id="BBa_J23101", note_zh="RPU = 1.0 基準", note_en="RPU = 1.0 drive"),
            _b0032(),
            _c("cds", "mCherry (J06504)", "高耐光紅色螢光蛋白", "Photostable Red Fluorescent Protein", "單體紅色螢光蛋白（Ex 587 / Em 610 nm），成熟迅速且耐酸。", "Monomeric RFP (Ex 587 / Em 610 nm) with rapid maturation.", note_zh="Ex 587 / Em 610 nm", note_en="Ex 587 / Em 610 nm"),
            _b0015(),
        ],
    },
    "BBa_J428112": {
        "summaryZh": "iGEM 2022 InterLab 三色校正單色裝置（GFPmut3b）：經 DNA 序列確認組成為 BBa_J23101 ＋ BBa_B0032 ＋ GFPmut3b（BBa_K2656022）＋ BBa_B0015，作為三色校正之綠光 MEFL 標準通道。",
        "summaryEn": "iGEM 2022 InterLab Three-Colors calibration device: sequence-verified BBa_J23101 + BBa_B0032 + GFPmut3b (BBa_K2656022) + BBa_B0015.",
        "mechanismZh": "以 BBa_J23101 + BBa_B0032 表現 GFPmut3b（Ex 501 / Em 511 nm）並由 B0015 終止，將綠光螢光讀值對齊國際標準螢光素 MEFL 單位。",
        "mechanismEn": "J23101 + B0032 expresses GFPmut3b (Ex 501 / Em 511 nm) terminated by B0015 to anchor green fluorescence to MEFL units.",
        "usageZh": "搭配 BBa_J428110、BBa_J428111 與 BBa_J428100 進行三色流式細胞儀與盤式測讀儀校正。",
        "usageEn": "Run with BBa_J428110, BBa_J428111, and BBa_J428100 for three-color instrument calibration.",
        "components": [
            _c("promoter", "BBa_J23101", "組成型標準啟動子", "Constitutive Promoter", "序列實測為 Anderson 標準啟動子 BBa_J23101。", "Sequence-verified Anderson promoter BBa_J23101.", part_id="BBa_J23101", note_zh="RPU = 1.0 基準", note_en="RPU = 1.0 drive"),
            _b0032(),
            _c("cds", "GFPmut3b (K2656022)", "綠色螢光報導蛋白", "Green Fluorescent Protein", "快速成熟綠色螢光蛋白（Ex 501 / Em 511 nm）。", "Fast-maturing GFPmut3b (Ex 501 / Em 511 nm).", part_id="BBa_J119040", note_zh="Ex 501 / Em 511 nm", note_en="Ex 501 / Em 511 nm"),
            _b0015(),
        ],
    },

    # =====================================================================
    # 8. Asimov Mammalian Controls — 8 Parts (All ORF-verified! +048/049/051!)
    # =====================================================================
    "BBa_J433040": {
        "summaryZh": "Asimov 哺乳動物細胞 Level 1 陽性對照（hEF1a-EYFP/mVenus）：經 DNA 序列翻譯驗證以強啟動子 hEF1a 驅動 Kozak–EYFP/mVenus 與 polyA 尾，用於 HEK293 / CHO 轉染效率與黃光通道校正。",
        "summaryEn": "Asimov mammalian Level 1 positive control (hEF1a-EYFP/mVenus): ORF-verified human EF1α promoter driving Kozak–EYFP/mVenus with polyA terminator.",
        "mechanismZh": "抗沉默強啟動子 hEF1a 穩定驅動 EYFP/mVenus（Ex 514 / Em 527 nm）表現，提供高訊噪比黃色螢光陽性基準。",
        "mechanismEn": "Silencing-resistant hEF1α drives Kozak–EYFP/mVenus (Ex 514 / Em 527 nm) as a bright yellow transfection control.",
        "usageZh": "於 HEK293T / CHO 轉染實驗作為陽性對照與 FITC/YFP 通道電壓設定基準。",
        "usageEn": "Use as a transfection positive control and FITC/YFP cytometry reference in HEK293T/CHO cells.",
        "components": [
            _c("promoter", "hEF1a", "人類延長因子 1α 啟動子", "Human EF1α Promoter", "哺乳動物極強組成型啟動子（抗甲基化沉默）。", "Strong silencing-resistant constitutive mammalian promoter.", part_id="BBa_J433001", note_zh="哺乳類強組成型啟動子", note_en="Strong mammalian promoter"),
            _c("cds", "EYFP / mVenus", "黃色螢光報導蛋白", "Yellow Fluorescent Protein", "經序列翻譯驗證之 Kozak–EYFP/mVenus（Ex 514 / Em 527 nm）。", "ORF-verified Kozak–EYFP/mVenus (Ex 514 / Em 527 nm).", part_id="BBa_J433012", note_zh="Ex 514 / Em 527 nm", note_en="Ex 514 / Em 527 nm"),
            _c("terminator", "polyA", "真核聚腺苷酸化訊號", "Eukaryotic polyA Signal", "提供 mRNA 3' 端切割與 poly(A) 加尾穩定轉錄本。", "Directs 3' mRNA cleavage and polyadenylation.", note_zh="mRNA 穩定與核輸出", note_en="mRNA stability & export"),
        ],
    },
    "BBa_J433041": {
        "summaryZh": "Asimov 哺乳動物細胞 Level 1 陽性對照（PGK-TagBFP-bGH polyA）：經 DNA 序列驗證以中強度管家啟動子 PGK 驅動 TagBFP（230 aa）與 bGH polyA，適合作為低負擔轉染標記與藍光通道補償對照。",
        "summaryEn": "Asimov mammalian Level 1 positive control (PGK-TagBFP-bGH polyA): sequence-verified PGK promoter driving 230-aa TagBFP with bGH polyA terminator.",
        "mechanismZh": "PGK 啟動子資源消耗低，穩定表現單體藍螢光 TagBFP（Ex 402 / Em 457 nm）並由 bGH polyA 高效穩定 mRNA，不干擾共轉染迴路表現。",
        "mechanismEn": "Low-burden PGK steadily expresses monomeric TagBFP (Ex 402 / Em 457 nm) terminated by bGH polyA.",
        "usageZh": "常與待測哺乳類基因迴路共轉染，作為 Pacific Blue / BV421 通道內參對照。",
        "usageEn": "Co-transfect with test circuits in HEK293/CHO as a Pacific Blue / BV421 transfection marker.",
        "components": [
            _c("promoter", "PGK", "磷酸甘油酸激酶啟動子", "PGK Promoter", "哺乳動物中強度管家基因啟動子，資源消耗低。", "Moderate mammalian housekeeping promoter with low resource burden.", note_zh="中強度低負擔啟動子", note_en="Moderate low-burden drive"),
            _c("cds", "TagBFP", "藍色螢光報導蛋白", "Blue Fluorescent Protein", "經序列翻譯驗證之 230 aa 單體藍螢光蛋白（Ex 402 / Em 457 nm）。", "ORF-verified 230-aa monomeric TagBFP (Ex 402 / Em 457 nm).", part_id="BBa_J433011", note_zh="Ex 402 / Em 457 nm", note_en="Ex 402 / Em 457 nm"),
            _c("terminator", "bGH polyA", "牛生長激素聚腺苷酸訊號", "Bovine Growth Hormone polyA", "經 DNA 序列驗證之高效 bGH polyA 終止訊號。", "Sequence-verified high-efficiency bGH polyA signal.", note_zh="高效 bGH polyA 終止", note_en="High-efficiency bGH polyA"),
        ],
    },
    "BBa_J433042": {
        "summaryZh": "Asimov 哺乳動物細胞 Level 1 陽性對照（hEF1a-mRuby2）：經 DNA 序列翻譯驗證以強啟動子 hEF1a 驅動高亮度單體紅螢光蛋白 mRuby2，作為哺乳動物紅光通道補償基準。",
        "summaryEn": "Asimov mammalian Level 1 positive control (hEF1a-mRuby2): ORF-verified hEF1α promoter driving bright monomeric red fluorescent protein mRuby2.",
        "mechanismZh": "hEF1a 穩定驅動 mRuby2（Ex 559 / Em 600 nm）並由 polyA 終止，提供高訊噪比紅光單色補償基準。",
        "mechanismEn": "hEF1α drives mRuby2 (Ex 559 / Em 600 nm) with polyA termination for red-channel compensation.",
        "usageZh": "用於 HEK293 / CHO 轉染效率驗證及多色流式細胞儀紅光通道補償。",
        "usageEn": "Use in HEK293/CHO for transfection QC and red-channel cytometry compensation.",
        "components": [
            _c("promoter", "hEF1a", "人類延長因子 1α 啟動子", "Human EF1α Promoter", "哺乳動物強組成型啟動子，抗沉默且跨細胞株穩定。", "Strong silencing-resistant mammalian promoter.", part_id="BBa_J433001", note_zh="哺乳類強組成型啟動子", note_en="Strong mammalian promoter"),
            _c("cds", "mRuby2", "單體紅色螢光蛋白", "Monomeric Red Fluorescent Protein", "經序列翻譯驗證之 mRuby2（Ex 559 / Em 600 nm），光穩定性與亮度優異。", "ORF-verified mRuby2 (Ex 559 / Em 600 nm) with high brightness and photostability.", note_zh="Ex 559 / Em 600 nm", note_en="Ex 559 / Em 600 nm"),
            _c("terminator", "polyA", "真核聚腺苷酸化訊號", "Eukaryotic polyA Signal", "提供 mRNA 3' 端加尾與轉錄終止。", "Provides 3' mRNA polyadenylation and termination.", note_zh="真核 mRNA 終止加尾", note_en="Eukaryotic polyA stop"),
        ],
    },
    "BBa_J433043": {
        "summaryZh": "Asimov 哺乳動物細胞雙順反子陽性對照（hEF1a-EYFP/mVenus-IRES-mRuby2）：透過單一 hEF1a 啟動子與 EMCV IRES 內部核糖體進入位點，於同一條 mRNA 同步表現 EYFP/mVenus 與 mRuby2。",
        "summaryEn": "Asimov mammalian bicistronic positive control (hEF1a-EYFP/mVenus-IRES-mRuby2): co-translates EYFP/mVenus and mRuby2 from one mRNA via EMCV IRES.",
        "mechanismZh": "hEF1a 轉錄雙順反子 mRNA：上游 EYFP/mVenus 採 5'-Cap 依賴型轉譯，下游 mRuby2 由 EMCV IRES 直接招募核糖體起始轉譯，兩色訊號呈高度線性正相關。",
        "mechanismEn": "hEF1α transcribes one bicistronic mRNA: cap-dependent EYFP/mVenus plus EMCV IRES-driven mRuby2 for tightly correlated dual-color output.",
        "usageZh": "用於評估 IRES 下游轉譯效率比值及雙色流式細胞儀斜率校正。",
        "usageEn": "Benchmark IRES downstream translation efficiency and calibrate dual-color flow cytometry.",
        "components": [
            _c("promoter", "hEF1a", "人類延長因子 1α 啟動子", "Human EF1α Promoter", "驅動雙順反子 mRNA 高強度轉錄。", "Drives strong transcription of the bicistronic mRNA.", part_id="BBa_J433001", note_zh="單啟動子驅動雙基因", note_en="Single-promoter bicistronic"),
            _c("cds", "EYFP / mVenus", "上游 Cap 轉譯黃光蛋白", "Upstream Cap-translated YFP", "位於 5' 端以標準 Cap 掃描機制轉譯（Ex 514 / Em 527 nm）。", "5' cap-dependent yellow reporter (Ex 514 / Em 527 nm).", part_id="BBa_J433012", note_zh="Cap 依賴轉譯 (第 1 基因)", note_en="Cap-dependent (Gene 1)"),
            _c("ires", "EMCV IRES", "內部核糖體進入位點", "EMCV Internal Ribosome Entry Site", "經 DNA 序列驗證之 EMCV IRES，免 5'-Cap 直接招募核糖體轉譯第二基因。", "Sequence-verified EMCV IRES recruiting ribosomes internally for cap-independent translation.", note_zh="非 Cap 雙順反子橋樑", note_en="Cap-independent bridge"),
            _c("cds", "mRuby2", "下游 IRES 轉譯紅光蛋白", "Downstream IRES-translated mRuby2", "由 IRES 驅動轉譯之單體紅光蛋白 mRuby2（Ex 559 / Em 600 nm）。", "IRES-translated monomeric red reporter mRuby2 (Ex 559 / Em 600 nm).", note_zh="IRES 轉譯 (第 2 基因)", note_en="IRES-driven (Gene 2)"),
            _c("terminator", "polyA", "真核聚腺苷酸化訊號", "Eukaryotic polyA Signal", "穩定雙順反子 mRNA 並促進核輸出。", "Stabilizes the bicistronic mRNA for nuclear export.", note_zh="雙順反子 mRNA 終止", note_en="Bicistronic polyA stop"),
        ],
    },
    "BBa_J433048": _make_asimov_p1("hEF1a", "BBa_J433001", "人類延長因子 1α 啟動子", "Human EF1α Promoter", "強組成型基準啟動子", "Strong reference promoter", is_ref=True),
    "BBa_J433049": _make_asimov_p1("EFS", "", "精簡型延長因子 1α 短啟動子", "Short EF1α (EFS) Promoter", "精簡型短啟動子 (~212 bp)", "Compact short promoter"),
    "BBa_J433050": _make_asimov_p1("chEF1a", "", "倉鼠延長因子 1α 啟動子", "Chinese Hamster EF1α Promoter", "CHO 細胞專屬強啟動子", "CHO-optimized strong drive"),
    "BBa_J433051": _make_asimov_p1("hCMV", "", "人類巨細胞病毒極強啟動子", "Human CMV Strong Promoter", "超高強度病毒啟動子", "Ultra-strong viral promoter"),

    # =====================================================================
    # 9. Nucleus bNext Cell-Free TUs — 6 Parts (All DNA-verified!)
    # =====================================================================
    "BBa_265EUI8Z": {
        "summaryZh": "Nucleus bNext 無細胞表現基準裝置（pT7-plamGFP，2,953 bp）：以無操縱位阻礙之 T7 啟動子直接驅動高亮度無細胞綠螢光蛋白 plamGFP 與 T7 終止子，作為 TX-TL 無細胞系統最高表現陽性對照。",
        "summaryEn": "Nucleus bNext cell-free benchmark TU (pT7-plamGFP, 2,953 bp): unrepressed T7 promoter driving bright cell-free plamGFP + T7 terminator as the TX-TL positive control.",
        "mechanismZh": "加入大腸桿菌 TX-TL / PURE 無細胞反應液後立即無延遲合成 plamGFP，2–4 小時達螢光峰值，用於驗證無細胞試劑活性與作為 100% 基準。",
        "mechanismEn": "Immediately transcribes and translates plamGFP in TX-TL / PURE extracts (peaking in 2–4 h) to benchmark extract activity.",
        "usageZh": "以 5–10 nM 質體或線性 PCR 產物加入 TX-TL 反應液作為陽性對照。",
        "usageEn": "Add at 5–10 nM (plasmid or linear PCR DNA) to TX-TL reactions as a 100% positive control.",
        "components": [
            _c("promoter", "pT7", "T7 噬菌體強啟動子", "T7 Bacteriophage Promoter", "無細胞系統標準高速轉錄啟動子。", "Standard high-speed cell-free T7 promoter.", part_id="BBF10K_003378", note_zh="無抑制 T7 全速啟動", note_en="Unrepressed T7 drive"),
            _c("rbs", "RBS (TX-TL)", "無細胞最佳化 RBS", "Cell-Free Optimized RBS", "針對無細胞核糖體最佳化之 5' UTR 與 RBS。", "5' UTR and RBS tuned for rapid TX-TL translation.", note_zh="高效體外轉譯", note_en="Fast in vitro translation"),
            _c("cds", "plamGFP", "快速成熟無細胞 GFP", "Fast-Maturing Cell-Free GFP", "專為無細胞反應選用之高亮度快速成熟綠螢光蛋白。", "Bright, fast-maturing GFP tailored for TX-TL readouts.", note_zh="無細胞標準綠光報導", note_en="Cell-free GFP benchmark"),
            _c("terminator", "T7 Term", "T7 轉錄終止子", "T7 Terminator", "經 DNA 序列實測確認之 T7 專用莖環終止子。", "Sequence-verified T7 hairpin terminator conserving NTPs.", part_id="BBa_J435361", note_zh="T7 專用終止子", note_en="T7-specific terminator"),
        ],
    },
    "BBa_26166PXG": {
        "summaryZh": "Nucleus bNext 無細胞 IPTG 誘導裝置（pT7-lacO-plamGFP，2,958 bp）：於 T7 啟動子下游嵌入 lacO 操縱位，使 plamGFP 於無細胞系統中受 LacI 抑制並由 IPTG 精準誘導開啟。",
        "summaryEn": "Nucleus bNext cell-free IPTG-inducible TU (pT7-lacO-plamGFP, 2,958 bp): places lacO downstream of pT7 so plamGFP is repressed by LacI and induced by IPTG in TX-TL.",
        "mechanismZh": "LacI 結合 pT7 下游之 lacO 阻擋 T7 RNA 聚合酶前進；加入 IPTG 後 LacI 脫離並釋放 plamGFP 綠光表現。",
        "mechanismEn": "LacI binds lacO downstream of pT7 to block T7 RNAP; adding IPTG releases LacI and switches on plamGFP fluorescence.",
        "usageZh": "於 TX-TL 中共加入 LacI 蛋白或模板（如 BBa_K2680537），滴定 IPTG（0–1 mM）量測體外劑量反應曲線。",
        "usageEn": "Co-incubate with LacI in TX-TL and titrate IPTG (0–1 mM) to measure cell-free dose-response curves.",
        "components": [
            _c("promoter", "pT7", "T7 噬菌體強啟動子", "T7 Promoter", "由 T7 RNA 聚合酶驅動高速體外轉錄。", "Driven by T7 RNAP for rapid in vitro transcription.", part_id="BBF10K_003378", note_zh="T7 高速轉錄", note_en="T7 fast transcription"),
            _c("operator", "lacO", "LacI 操縱子結合位", "LacI Operator Site", "序列實測位於 pT7 下游之 lacO 位點：LacI 抑制、IPTG 開啟。", "Sequence-verified lacO operator: LacI OFF / IPTG ON.", part_id="BBa_K2680537", note_zh="LacI 抑制 / IPTG 開啟", note_en="LacI OFF / IPTG ON"),
            _c("cds", "plamGFP", "快速成熟無細胞 GFP", "Fast-Maturing Cell-Free GFP", "綠光報導輸出，即時監測 IPTG 誘導動力學。", "Green reporter tracking real-time IPTG induction in TX-TL.", note_zh="綠光誘導輸出", note_en="Inducible GFP output"),
            _c("terminator", "T7 Term", "T7 轉錄終止子", "T7 Terminator", "序列實測確認之 T7 專用終止子。", "Sequence-verified T7 terminator.", part_id="BBa_J435361", note_zh="T7 專用終止子", note_en="T7-specific terminator"),
        ],
    },
    "BBa_260C41BM": {
        "summaryZh": "Nucleus bNext 無細胞 aTc 誘導裝置（pT7-tetO-plamGFP，2,954 bp）：於 T7 啟動子下游嵌入 tetO 操縱位，受 TetR（BBa_26CQQADN）抑制並可由 aTc 於無細胞系統開啟 plamGFP。",
        "summaryEn": "Nucleus bNext cell-free aTc-inducible TU (pT7-tetO-plamGFP, 2,954 bp): places tetO downstream of pT7 so plamGFP is repressed by TetR and induced by aTc in TX-TL.",
        "mechanismZh": "與 pT7-tetR（BBa_26CQQADN）共孵育時，合成的 TetR 結合 tetO 抑制 plamGFP；加入 aTc 後 TetR 脫離，迅速開啟綠光訊號。",
        "mechanismEn": "Co-expressed with pT7-tetR (BBa_26CQQADN), TetR binds tetO to silence plamGFP; adding aTc derepresses fluorescence.",
        "usageZh": "與 pT7-tetR（BBa_26CQQADN）混合於 TX-TL 測試 aTc 誘導倍數或建構無細胞 NOT 閘。",
        "usageEn": "Mix with pT7-tetR (BBa_26CQQADN) in TX-TL to characterize aTc induction or build a cell-free NOT gate.",
        "components": [
            _c("promoter", "pT7", "T7 噬菌體強啟動子", "T7 Promoter", "由 T7 RNA 聚合酶驅動體外轉錄。", "Driven by T7 RNAP for cell-free transcription.", part_id="BBF10K_003378", note_zh="T7 高速轉錄", note_en="T7 fast transcription"),
            _c("operator", "tetO", "TetR 操縱子結合位", "TetR Operator Site", "序列實測位於 pT7 下游之 tetO 位點：TetR 抑制、aTc 開啟。", "Sequence-verified tetO operator: TetR OFF / aTc ON.", part_id="BBa_26CQQADN", note_zh="TetR 抑制 / aTc 開啟", note_en="TetR OFF / aTc ON"),
            _c("cds", "plamGFP", "快速成熟無細胞 GFP", "Fast-Maturing Cell-Free GFP", "綠光報導蛋白，即時量測 aTc 誘導與 TetR 抑制強度。", "Green reporter measuring aTc induction and TetR repression.", note_zh="綠光誘導輸出", note_en="Inducible GFP output"),
            _c("terminator", "T7 Term", "T7 轉錄終止子", "T7 Terminator", "序列實測確認之 T7 專用終止子。", "Sequence-verified T7 terminator.", part_id="BBa_J435361", note_zh="T7 專用終止子", note_en="T7-specific terminator"),
        ],
    },
    "BBa_26CQQADN": {
        "summaryZh": "Nucleus bNext 無細胞抑制子表現裝置（pT7-tetR，2,877 bp）：以 T7 啟動子於無細胞反應液中現做（in situ）合成 TetR 轉錄抑制蛋白，即時調控含 tetO 之目標報導裝置。",
        "summaryEn": "Nucleus bNext cell-free repressor TU (pT7-tetR, 2,877 bp): synthesizes TetR in situ under pT7 in TX-TL to regulate tetO-controlled reporters.",
        "mechanismZh": "無須預先純化蛋白：與 pT7-tetO-plamGFP（BBa_260C41BM）或雙操縱位邏輯閘共加入 TX-TL 後，同步合成 TetR 反式結合 tetO 抑制綠光表現。",
        "mechanismEn": "Synthesizes TetR in situ in TX-TL to trans-repress tetO reporters (BBa_260C41BM, BBa_26RB6N3W, BBa_263JON0N) without protein purification.",
        "usageZh": "調整 pT7-tetR 與報導模板之莫耳比即可微調無細胞邏輯閘抑制閾值。",
        "usageEn": "Vary molar ratio against reporter templates to tune repression thresholds in cell-free logic gates.",
        "components": [
            _c("promoter", "pT7", "T7 噬菌體強啟動子", "T7 Promoter", "高速轉錄 TetR 抑制蛋白。", "Drives rapid cell-free transcription of TetR.", part_id="BBF10K_003378", note_zh="無細胞現做合成", note_en="In situ cell-free synthesis"),
            _c("rbs", "RBS (TX-TL)", "無細胞最佳化 RBS", "Cell-Free RBS", "快速轉譯高濃度活性 TetR 二聚體。", "Rapidly translates active TetR dimers in TX-TL.", note_zh="快速合成抑制子", note_en="Fast repressor synthesis"),
            _c("cds", "TetR", "四環素轉錄抑制蛋白", "Tetracycline Repressor TetR", "結合 tetO 阻斷轉錄，遇 aTc 釋放。", "Binds tetO to block transcription; released by aTc.", part_id="BBa_J428028", note_zh="反式抑制 tetO 啟動子", note_en="Trans-represses tetO"),
            _c("terminator", "T7 Term", "T7 轉錄終止子", "T7 Terminator", "序列實測確認之 T7 終止子。", "Sequence-verified T7 terminator.", part_id="BBa_J435361", note_zh="T7 專用終止子", note_en="T7-specific terminator"),
        ],
    },
    "BBa_26RB6N3W": {
        "summaryZh": "Nucleus bNext 無細胞雙輸入 AND 邏輯閘報導裝置（pT7-lacO-tetO-plamGFP，2,977 bp）：DNA 序列驗證為完整轉錄單元，於 T7 啟動子下游依序串聯 lacO 與 tetO 並驅動 plamGFP 與 T7 終止子。",
        "summaryEn": "Nucleus bNext cell-free 2-input AND gate reporter (pT7-lacO-tetO-plamGFP, 2,977 bp): sequence-verified full TU placing lacO then tetO upstream of plamGFP + T7 terminator.",
        "mechanismZh": "在同時含 LacI 與 TetR 的無細胞反應中，lacO 或 tetO 任一位點被佔據即阻斷 T7 RNAP；唯有同時加入 IPTG 與 aTc 解除兩個路障（AND 邏輯），下游 plamGFP 才會發出強烈綠光。",
        "mechanismEn": "With both LacI and TetR present, either lacO or tetO blocks T7 RNAP; only adding both IPTG AND aTc clears both roadblocks to express plamGFP.",
        "usageZh": "與反向排列版 pT7-tetO-lacO（BBa_263JON0N）平行測試，比較操縱位先後順序對 AND 邏輯閘洩漏與動態範圍之影響。",
        "usageEn": "Benchmark side-by-side against reversed pT7-tetO-lacO (BBa_263JON0N) to compare operator-order effects on AND-gate leakiness.",
        "components": [
            _c("promoter", "pT7", "T7 噬菌體強啟動子", "T7 Promoter", "提供雙輸入邏輯閘之高速轉錄起點。", "Provides high-speed transcription initiation for the 2-input gate.", part_id="BBF10K_003378", note_zh="邏輯閘轉錄起點", note_en="Logic gate start"),
            _c("operator", "lacO (上游)", "第一閘門 LacI 操縱位", "Upstream lacO Operator", "序列實測位於上游第一路障：LacI 阻斷、IPTG 解除。", "Sequence-verified upstream roadblock: LacI OFF, IPTG ON.", part_id="BBa_K2680537", note_zh="輸入 A：IPTG 解除", note_en="Input A: IPTG unlocks"),
            _c("operator", "tetO (下游)", "第二閘門 TetR 操縱位", "Downstream tetO Operator", "序列實測位於下游第二路障：TetR 阻斷、aTc 解除。", "Sequence-verified downstream roadblock: TetR OFF, aTc ON.", part_id="BBa_26CQQADN", note_zh="輸入 B：aTc 解除", note_en="Input B: aTc unlocks"),
            _c("cds", "plamGFP", "無細胞綠光報導蛋白", "Cell-Free GFP Reporter", "經 DNA 序列比對確認與 BBa_26166PXG 一致之 plamGFP 輸出。", "Sequence-verified plamGFP reporter matching BBa_26166PXG.", note_zh="AND 閘綠光輸出", note_en="AND-gate GFP output"),
            _c("terminator", "T7 Term", "T7 轉錄終止子", "T7 Terminator", "序列實測確認之 T7 專用終止子。", "Sequence-verified T7 terminator.", part_id="BBa_J435361", note_zh="T7 專用終止子", note_en="T7-specific terminator"),
        ],
    },
    "BBa_263JON0N": {
        "summaryZh": "Nucleus bNext 無細胞反向雙輸入 AND 邏輯閘報導裝置（pT7-tetO-lacO-plamGFP，2,977 bp）：DNA 序列驗證為完整轉錄單元，將 tetO 置於上游、lacO 置於下游驅動 plamGFP，供與 BBa_26RB6N3W 對照操縱位排列順序效應。",
        "summaryEn": "Nucleus bNext cell-free reversed 2-input AND gate reporter (pT7-tetO-lacO-plamGFP, 2,977 bp): sequence-verified full TU placing tetO upstream of lacO to drive plamGFP + T7 terminator.",
        "mechanismZh": "同樣需同時加入 aTc 與 IPTG 才能解除 TetR 與 LacI 雙重阻斷（AND 邏輯）表現 plamGFP，但將 tetO 移至緊鄰 T7 轉錄起始處可改變空間位阻與基礎漏表現。",
        "mechanismEn": "Requires both aTc AND IPTG to express plamGFP, while placing tetO immediately after pT7 tests steric-hindrance and basal-leak differences vs BBa_26RB6N3W.",
        "usageZh": "與 pT7-lacO-tetO（BBa_26RB6N3W）平行測試於含 TetR + LacI 之無細胞系統，篩選動態範圍最佳之 AND 邏輯閘。",
        "usageEn": "Compare alongside pT7-lacO-tetO (BBa_26RB6N3W) in TX-TL with TetR + LacI to pick the cleanest AND gate.",
        "components": [
            _c("promoter", "pT7", "T7 噬菌體強啟動子", "T7 Promoter", "提供雙輸入邏輯閘之高速轉錄起點。", "High-speed transcription start for the 2-input gate.", part_id="BBF10K_003378", note_zh="邏輯閘轉錄起點", note_en="Logic gate start"),
            _c("operator", "tetO (上游)", "第一閘門 TetR 操縱位", "Upstream tetO Operator", "序列實測緊鄰 pT7 之第一路障：TetR 阻斷、aTc 解除。", "Sequence-verified upstream roadblock next to pT7: TetR OFF, aTc ON.", part_id="BBa_26CQQADN", note_zh="輸入 A：aTc 解除", note_en="Input A: aTc unlocks"),
            _c("operator", "lacO (下游)", "第二閘門 LacI 操縱位", "Downstream lacO Operator", "序列實測位於下游第二路障：LacI 阻斷、IPTG 解除。", "Sequence-verified downstream roadblock: LacI OFF, IPTG ON.", part_id="BBa_K2680537", note_zh="輸入 B：IPTG 解除", note_en="Input B: IPTG unlocks"),
            _c("cds", "plamGFP", "無細胞綠光報導蛋白", "Cell-Free GFP Reporter", "經 DNA 序列比對確認之 plamGFP 綠光輸出。", "Sequence-verified plamGFP green reporter.", note_zh="AND 閘綠光輸出", note_en="AND-gate GFP output"),
            _c("terminator", "T7 Term", "T7 轉錄終止子", "T7 Terminator", "序列實測確認之 T7 專用終止子。", "Sequence-verified T7 terminator.", part_id="BBa_J435361", note_zh="T7 專用終止子", note_en="T7-specific terminator"),
        ],
    },

    # =====================================================================
    # 10. Classic BioBrick Composite Device & Open Enzymes Operon
    # =====================================================================
    "BBa_J04450": {
        "summaryZh": "iGEM 史上最經典的紅光測試與轉形陽性對照裝置（RFP Coding Device）：官方組成為 BBa_R0010（pLac）＋ BBa_B0034 ＋ mRFP1（BBa_E1010）＋ BBa_B0015，於 DH5α 肉眼即可見鮮紅菌落。",
        "summaryEn": "Iconic iGEM RFP Coding Device (BBa_J04450): Registry-verified BBa_R0010 (pLac) + BBa_B0034 + mRFP1 (BBa_E1010) + BBa_B0015 producing daylight-visible red colonies.",
        "mechanismZh": "在常見 DH5α（無過量 LacI）菌株中 R0010 呈組成型高表現，經 B0034 大量轉譯 mRFP1 使菌落呈現鮮明桃紅色；在 LacIq 菌株中則可受 IPTG 誘導，常作為轉形對照與紅白 Dropout 負篩選指標。",
        "mechanismEn": "Constitutively active in DH5α for vivid red colonies, or IPTG-inducible in LacIq hosts; widely used as a transformation control and red/white dropout marker.",
        "usageZh": "可直接作為大腸桿菌勝任細胞轉形陽性對照，或作為選殖載體中之紅色 Dropout 篩選卡匣。",
        "usageEn": "Use as a competent-cell transformation control or red/white cloning dropout cassette.",
        "components": [
            _c("promoter", "BBa_R0010", "LacI 調控啟動子", "LacI-regulated Promoter", "經典大腸桿菌 lac 啟動子；於 DH5α 常開、於 LacIq 菌株受 IPTG 誘導。", "Classic E. coli lac promoter; ON in DH5α, IPTG-inducible in LacIq.", note_zh="DH5α 常開 / IPTG 誘導", note_en="ON in DH5α / IPTG-inducible"),
            _b0034(),
            _c("cds", "mRFP1 (E1010)", "單體紅色螢光蛋白", "Monomeric Red Fluorescent Protein", "經典單體紅螢光蛋白（Ex 584 / Em 607 nm），自然光下菌落呈鮮紅色。", "Classic monomeric RFP (Ex 584 / Em 607 nm) yielding bright red colonies.", note_zh="肉眼可見鮮紅菌落", note_en="Daylight-visible red colonies"),
            _b0015(),
        ],
    },
    "BBa_J435013": {
        "forceCategory": False,
        "summaryZh": "λ Red 噬菌體同源重組操作子（gam–bet–exo，2,153 bp）：串聯抑制宿主核酸酶之 Gam、單股 DNA 退火蛋白 Bet 與 5'→3' 外切酶 Exo，使大腸桿菌能以短短 35–50 bp 同源臂完成染色體基因敲除與編輯（Recombineering）。",
        "summaryEn": "Lambda Red recombineering operon (gam–bet–exo, 2,153 bp): co-expresses RecBCD inhibitor Gam, ssDNA annealing protein Bet, and 5'→3' exonuclease Exo for E. coli chromosomal editing with 35–50 bp homology arms.",
        "mechanismZh": "① Gam 抑制宿主 RecBCD 避免外源線性 PCR 片段被降解；② Exo 從 5' 端切除雙股線性 DNA 露出 3' 單股同源臂；③ Bet 結合該單股同源臂並導引其退火至複製叉處完成精準同源重組。",
        "mechanismEn": "① Gam inhibits host RecBCD to protect linear donor DNA; ② Exo resects 5' ends to expose 3' ssDNA homology arms; ③ Bet anneals ssDNA to the replication fork for precise recombineering.",
        "usageZh": "搭配誘導型啟動子（如 pBAD 阿拉伯糖誘導，避免長期表現造成染色體不穩定）與線性 PCR 修復模板進行大腸桿菌基因組編輯。",
        "usageEn": "Express transiently from an inducible promoter (e.g., pBAD) with linear PCR donor DNA for E. coli genome engineering.",
        "components": [
            _c("cds", "Gam", "RecBCD 核酸酶抑制蛋白", "RecBCD Inhibitor Gam", "結合並抑制大腸桿菌 RecBCD/SbcCD 外切酶，保護送入細胞的線性同源重組 DNA 不被分解。", "Inhibits host RecBCD/SbcCD nucleases to protect linear dsDNA donor templates.", note_zh="保護線性 DNA 不被降解", note_en="Protects linear donor DNA"),
            _c("cds", "Bet", "單股 DNA 退火重組蛋白", "ssDNA Annealing Protein Bet", "保護由 Exo 產生的 3' 單股 DNA 並催化其與染色體目標位點退火配對。", "Binds Exo-generated 3' ssDNA overhangs and promotes annealing to chromosomal targets.", note_zh="催化單股同源臂配對", note_en="Anneals ssDNA to genome"),
            _c("cds", "Exo", "5'→3' 雙股 DNA 外切酶", "5'→3' dsDNA Exonuclease Exo", "從線性雙股修復模板之 5' 端往 3' 端切除，產生可供 Bet 結合之 3' 單股同源臂。", "Resects linear dsDNA from 5' to 3' to generate 3' ssDNA overhangs for Bet.", note_zh="切除 5' 端露出同源臂", note_en="Resects 5' ends for Bet"),
        ],
    },
}

# Alias FreeGenes twin of lambda red operon so both IDs share the SBOL architecture
COMPOSITE_DB["BBF10K_003325"] = COMPOSITE_DB["BBa_J435013"]
