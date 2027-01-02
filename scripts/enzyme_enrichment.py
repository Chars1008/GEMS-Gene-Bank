# -*- coding: utf-8 -*-
"""
Functional & Molecular Biology Enzyme Differentiation Engine for GEMS Gene Bank.
Covers all 252 enzymes across 8 subcategories with tailored bilingual descriptions,
specific experimental usage guidance, structured technical specs (temp, fidelity,
recognition site, cofactor, paired enzyme), and practical lab caveats.
"""

# =====================================================================
# 1. DNA Polymerases (52 parts)
# =====================================================================
DNA_POL_RULES = [
    ("terminat", "9°N-7 Therminator DNA 聚合酶", "9°N-7 Therminator DNA Polymerase",
     "嗜熱古菌 9°N-7 聚合酶突變體（A485L / exo-），經改造可高效摻入雙去氧核苷酸（ddNTP）、無環核苷酸與螢光標記核苷酸，專用於邊合成邊定序（SBS）與非天然核酸合成。",
     "Engineered 9°N-7 archaeal Pol mutant (A485L, exo-) that efficiently incorporates ddNTPs, acycloNTPs, and dye-labeled nucleotides for SBS sequencing and XNA synthesis.",
     "用於次世代定序化學開發、引子延伸（Primer Extension）或修飾核苷酸摻入；不適合一般高保真 PCR。",
     "Use for sequencing-by-synthesis, primer extension, and modified-nucleotide incorporation; not for high-fidelity PCR.",
     {"最適溫度": "72–75°C", "3'→5' 校正活性": "無 (exo-)", "核心特色": "可摻入修飾/終止核苷酸 (ddNTP)"},
     {"Opt. Temp": "72–75°C", "Proofreading": "None (exo-)", "Key Feature": "Incorporates modified / ddNTPs"}, "", ""),

    ("9°n", "9°N-7 DNA 聚合酶", "9°N-7 DNA Polymerase",
     "源自深海熱泉古菌 Thermococcus sp. 9°N-7 之嗜熱 Family B DNA 聚合酶，具 3'→5' 外切校正活性與高耐熱度。",
     "Thermostable Family B DNA polymerase from deep-sea Thermococcus sp. 9°N-7 with 3'→5' proofreading.",
     "適用於耐熱 PCR 擴增與高溫引子延伸，產生平末端（Blunt-end）產物。",
     "Suitable for thermostable proofreading PCR and primer extension, yielding blunt-ended amplicons.",
     {"最適溫度": "72–75°C", "3'→5' 校正活性": "有 (平末端產物)", "家族": "Family B 古菌聚合酶"},
     {"Opt. Temp": "72–75°C", "Proofreading": "Yes (Blunt ends)", "Family": "Archaeal Family B"}, "", ""),

    ("9¬∞n", "9°N-7 DNA 聚合酶", "9°N-7 DNA Polymerase",
     "源自深海熱泉古菌 Thermococcus sp. 9°N-7 之嗜熱 Family B DNA 聚合酶，具 3'→5' 外切校正活性與高耐熱度。",
     "Thermostable Family B DNA polymerase from deep-sea Thermococcus sp. 9°N-7 with 3'→5' proofreading.",
     "適用於耐熱 PCR 擴增與高溫引子延伸，產生平末端（Blunt-end）產物。",
     "Suitable for thermostable proofreading PCR and primer extension, yielding blunt-ended amplicons.",
     {"最適溫度": "72–75°C", "3'→5' 校正活性": "有 (平末端產物)", "家族": "Family B 古菌聚合酶"},
     {"Opt. Temp": "72–75°C", "Proofreading": "Yes (Blunt ends)", "Family": "Archaeal Family B"}, "", ""),

    ("dntt", "末端去氧核苷酸轉移酶 (TdT / DNTT)", "Terminal Deoxynucleotidyl Transferase (TdT)",
     "不需 DNA 模板（Template-independent）即可於單股或雙股 DNA 3'-OH 端隨機加上 dNTP 的獨特聚合酶，為無模板酵素法 DNA 合成（EDS）與 TUNEL 凋亡偵測核心酵素！",
     "Template-independent polymerase adding dNTPs directly to 3'-OH DNA ends—core enzyme of enzymatic DNA synthesis (EDS) and TUNEL assays.",
     "用於 3' 端同聚尾加尾（Homopolymer Tailing）、酵素法從頭合成寡核苷酸及 3' 螢光/生物素標記。",
     "Use for 3' homopolymer tailing, template-free enzymatic oligo synthesis, and 3'-end labeling.",
     {"最適溫度": "37°C", "模板需求": "無需模板 (Template-independent)", "輔因子": "Co²⁺ / Mg²⁺"},
     {"Opt. Temp": "37°C", "Template": "Template-independent", "Cofactor": "Co²⁺ / Mg²⁺"}, "", ""),

    ("bst hf", "高保真 Bst DNA 聚合酶 (Bst HF)", "High-Fidelity Bst DNA Polymerase",
     "具高保真度改良之嗜熱芽孢桿菌 Bst DNA 聚合酶，結合強效鏈置換能力與較低錯誤率，專為高準確度等溫擴增（LAMP）設計。",
     "Enhanced-fidelity Geobacillus stearothermophilus Bst polymerase combining strong strand displacement with reduced error rate for LAMP.",
     "於 60–65°C 進行免溫控循環儀之 LAMP 等溫快速病原/基因檢測。",
     "Run isothermal LAMP diagnostics at 60–65°C without a thermal cycler.",
     {"最適溫度": "60–65°C", "鏈置換活性": "極強 (適合 LAMP)", "核心特色": "高保真等溫擴增"},
     {"Opt. Temp": "60–65°C", "Strand Displacement": "Strong (LAMP)", "Key Feature": "Higher-fidelity isothermal"}, "", ""),

    ("bst polymerase, high", "高保真 Bst DNA 聚合酶 (Bst HF)", "High-Fidelity Bst DNA Polymerase",
     "具高保真度改良之嗜熱芽孢桿菌 Bst DNA 聚合酶，結合強效鏈置換能力與較低錯誤率，專為高準確度等溫擴增（LAMP）設計。",
     "Enhanced-fidelity Bst polymerase combining strong strand displacement with reduced error rate for isothermal LAMP.",
     "於 60–65°C 進行免溫控循環儀之 LAMP 等溫快速檢測。",
     "Run isothermal LAMP diagnostics at 60–65°C without a thermal cycler.",
     {"最適溫度": "60–65°C", "鏈置換活性": "極強 (適合 LAMP)", "核心特色": "高保真等溫擴增"},
     {"Opt. Temp": "60–65°C", "Strand Displacement": "Strong (LAMP)", "Key Feature": "Higher-fidelity isothermal"}, "", ""),

    ("bst", "Bst DNA 聚合酶（LAMP 等溫擴增主力）", "Bst DNA Polymerase (LAMP Workhorse)",
     "源自嗜熱脂肪地芽孢桿菌之強效鏈置換 DNA 聚合酶（Large Fragment 版本已去除 5'→3' 外切酶活性），可在 65°C 恆溫下於 30 分鐘內完成十億倍等溫 DNA 擴增（LAMP）！",
     "Strand-displacing Geobacillus stearothermophilus DNA polymerase (Large Fragment lacks 5'→3' exo) enabling billion-fold isothermal LAMP amplification at 65°C in 30 min.",
     "搭配 4–6 條 LAMP 引子於 65°C 恆溫水浴或加熱塊進行低成本快篩檢測；亦可搭配反轉錄酶做 RT-LAMP 偵測 RNA 病毒。",
     "Pair with 4–6 LAMP primers at 65°C for low-cost point-of-care diagnostics, or combine with RT for RT-LAMP.",
     {"最適溫度": "60–65°C", "鏈置換活性": "極強 (LAMP 核心酶)", "3'→5' 校正活性": "無"},
     {"Opt. Temp": "60–65°C", "Strand Displacement": "Strong (LAMP core)", "Proofreading": "None"},
     "⚠️ Bst 聚合酶於 80°C 以上即失活，不可用於 95°C 傳統 PCR 變性循環！",
     "⚠️ Inactivated above 80°C—cannot be used in standard 95°C thermal-cycling PCR!"),

    ("bsu", "Bsu DNA 聚合酶大片段 (常溫等溫擴增)", "Bsu DNA Polymerase I, Large Fragment",
     "源自枯草桿菌（B. subtilis）之常溫鏈置換 DNA 聚合酶（去除 5'→3' 與 3'→5' 外切酶活性），為 37°C 重組酶聚合酶等溫擴增（RPA）之關鍵聚合酶！",
     "Mesophilic B. subtilis strand-displacing DNA Pol I Large Fragment (lacking 5'→3' and 3'→5' exo)—core polymerase for 37°C RPA.",
     "搭配本庫 UvsX (BBa_J435367)、UvsY (BBa_J435357) 與 T4 gp32 (BBa_J435388) 即可自製 37°C 體溫驅動 RPA 等溫檢測試劑！",
     "Combine with UvsX, UvsY, and T4 gp32 from this kit to build DIY 37°C RPA isothermal amplification reactions.",
     {"最適溫度": "37°C", "鏈置換活性": "強 (RPA 核心酶)", "外切酶活性": "無 (5'→3' / 3'→5' 皆無)"},
     {"Opt. Temp": "37°C", "Strand Displacement": "Strong (RPA core)", "Exonuclease": "None"}, "", ""),

    ("phi29", "phi29 DNA 聚合酶（超長連續合成 / RCA）", "phi29 DNA Polymerase (Ultra-Processive RCA)",
     "源自枯草桿菌噬菌體 φ29 之極端連續合成能力（>70 kb 不脫落）與超強鏈置換聚合酶，且具高保真 3'→5' 校正活性，為滾環擴增（RCA）與單細胞全基因組擴增（MDA）首選！",
     "Extremely processive (>70 kb) strand-displacing polymerase with high-fidelity 3'→5' proofreading—gold standard for rolling-circle amplification (RCA) and single-cell MDA.",
     "於 30°C 恆溫進行環狀質體滾環擴增（免抽質體直接擴增測序模板）或微量檢體全基因組擴增。",
     "Use at 30°C for rolling-circle amplification (RCA) of plasmids or multiple displacement amplification (MDA) of trace genomes.",
     {"最適溫度": "30°C", "連續合成度": ">70,000 nt", "3'→5' 校正活性": "極高保真"},
     {"Opt. Temp": "30°C", "Processivity": ">70,000 nt", "Proofreading": "Ultra-high"},
     "⚠️ 需於 30°C 反應並於 65°C 10 分鐘失活；反應時建議加入耐硫代磷酸酯保護的隨機六聚體引子以抵抗其強 3'→5' 外切活性。",
     "⚠️ Run at 30°C and heat-inactivate at 65°C; use phosphorothioate-protected primers to resist its strong 3'→5' exonuclease."),

    ("kod", "KOD DNA 聚合酶（超高速高保真 PCR）", "KOD DNA Polymerase (Ultra-Fast High-Fidelity)",
     "源自嗜熱古菌 Thermococcus kodakarensis 之超高速、超高保真 Family B 聚合酶：延伸速率高達 100–130 nt/s（比 Pfu 快 5 倍），保真度為 Taq 的 50 倍以上！",
     "Ultra-fast (100–130 nt/s, 5× faster than Pfu), ultra-high-fidelity (>50× Taq) archaeal Family B polymerase from T. kodakarensis.",
     "用於長片段（>10 kb）或高精準度選殖 PCR、Gibson 片段擴增；產物為平末端（Blunt-end）。",
     "Ideal for rapid high-fidelity cloning PCR, long amplicons (>10 kb), and Gibson fragments; produces blunt ends.",
     {"最適溫度": "68–72°C", "保真度": ">50× Taq (極高)", "延伸速率": "~15 sec / kb (極快)"},
     {"Opt. Temp": "68–72°C", "Fidelity": ">50× Taq (Ultra-high)", "Extension": "~15 sec / kb"},
     "⚠️ 產生平末端且具強烈 3'→5' 校正外切活性，無法直接 TA 選殖；擴增含 dUTP 模板會停滯（可加本庫 P45 ArchaeMaxx 解決）。",
     "⚠️ Generates blunt ends (no TA cloning) and stalls on dUTP templates unless paired with P45 dUTPase."),

    ("pwo", "Pwo DNA 聚合酶（高保真平末端 PCR）", "Pwo DNA Polymerase (High-Fidelity Proofreading)",
     "源自超嗜熱古菌 Pyrococcus woesei 之高保真校正型 DNA 聚合酶，錯誤率低於 Taq 逾 10 倍，產生精準平末端 PCR 產物。",
     "High-fidelity proofreading DNA polymerase from Pyrococcus woesei (>10× fidelity over Taq), generating blunt-ended PCR products.",
     "用於基因選殖、點突變（SDM）與高精準度片段擴增。",
     "Use for high-accuracy cloning PCR, site-directed mutagenesis, and blunt-end amplification.",
     {"最適溫度": "72°C", "保真度": ">10× Taq (具校正)", "末端類型": "平末端 (Blunt)"},
     {"Opt. Temp": "72°C", "Fidelity": ">10× Taq (Proofreading)", "Ends": "Blunt"}, "", ""),

    ("deep vent", "Deep Vent (Pyrococcus) 超耐熱 DNA 聚合酶", "Deep Vent (Pyrococcus) DNA Polymerase",
     "源自深海熱泉 Pyrococcus sp. GB-D 之極端耐熱聚合酶（95°C 半衰期高達 23 小時！）；exo- 變體去除了 3'→5' 校正活性以提升高 GC 模板與長鏈擴增效率。",
     "Hyperthermostable Pyrococcus GB-D DNA polymerase (23 h half-life at 95°C); exo- variants trade proofreading for stronger strand displacement and high-GC read-through.",
     "適合高 GC 含量模板、需極高變性溫度之困難 PCR 或高溫引子延伸。",
     "Ideal for high-GC templates and difficult PCR requiring elevated denaturation temperatures.",
     {"95°C 半衰期": "~23 小時 (極耐熱)", "最適溫度": "72–75°C", "家族": "Family B 古菌聚合酶"},
     {"95°C Half-life": "~23 h (Extreme)", "Opt. Temp": "72–75°C", "Family": "Archaeal Family B"}, "", ""),

    ("openvent", "OpenVent 開源耐熱 DNA 聚合酶", "OpenVent Open-Source Thermostable Polymerase",
     "開源授權版 Vent (Tli) 嗜熱高保真 DNA 聚合酶（源自 Thermococcus litoralis），專為實驗室低成本自製高保真 PCR 試劑最佳化（CD 標準化編碼模組）。",
     "Open-source Vent (Tli) thermostable proofreading polymerase optimized for DIY lab production (E. coli Protein Expression Toolkit CD part).",
     "於大腸桿菌表現後經 75°C 熱處理即可快速去除多數宿主雜蛋白完成粗純化，極低成本替代市售高保真聚合酶！",
     "Express in E. coli and heat-denature host proteins at 75°C for ultra-low-cost DIY high-fidelity PCR reagent prep.",
     {"最適溫度": "72–75°C", "純化秘訣": "75°C 熱處理即可大幅純化", "保真度": "高 (Family B)"},
     {"Opt. Temp": "72–75°C", "Purification": "75°C heat-lysis enrichment", "Fidelity": "High (Family B)"}, "", ""),

    ("tli", "Tli / VentR (exo-) 耐熱 DNA 聚合酶", "Tli / VentR (exo-) DNA Polymerase",
     "源自 Thermococcus litoralis 之嗜熱聚合酶（去除 3'→5' 外切校正活性），具優異耐熱度（95°C 半衰期約 6.7 小時）與高溫鏈置換能力。",
     "Thermostable T. litoralis polymerase lacking 3'→5' exonuclease (VentR exo-) with 6.7 h half-life at 95°C and high-temperature strand displacement.",
     "適用於高溫 DNA 定序、高 GC 片段擴增與耐熱引子延伸。",
     "Use for high-temperature sequencing, GC-rich PCR, and thermostable primer extension.",
     {"最適溫度": "72–75°C", "3'→5' 校正活性": "無 (exo-)", "耐熱性": "95°C 半衰期 ~6.7 小時"},
     {"Opt. Temp": "72–75°C", "Proofreading": "None (exo-)", "Thermostability": "~6.7 h at 95°C"}, "", ""),

    ("klentaq", "KlenTaq1 截短型高穩健 Taq 聚合酶", "KlenTaq1 N-Truncated Taq Polymerase",
     "切除 N 端 278 胺基酸（去除 5'→3' 外切酶活性）之改良 Taq 聚合酶：耐熱性更高、保真度提升約 2 倍，且對血液/粗萃液中的 PCR 抑制劑具驚人耐受度！",
     "N-terminally truncated Taq lacking 5'→3' exonuclease: higher thermostability, ~2× higher fidelity than WT Taq, and strong resistance to blood/crude-lysate PCR inhibitors.",
     "專用於免抽 DNA 之直接菌落/血液粗萃 PCR（Direct PCR），但因缺乏 5'→3' 外切活性不可用於 TaqMan 探針 qPCR。",
     "Ideal for direct PCR from crude lysates or blood; cannot be used for TaqMan probe hydrolysis qPCR (no 5'→3' exo).",
     {"最適溫度": "72°C", "抑制劑耐受度": "極高 (適用直接 PCR)", "5'→3' 外切酶": "無"},
     {"Opt. Temp": "72°C", "Inhibitor Tolerance": "High (Direct PCR)", "5'→3' Exo": "None"}, "", ""),

    ("taq", "Taq DNA 聚合酶（標準 PCR / 3' A-tailing）", "Taq DNA Polymerase (Standard PCR / A-Tailing)",
     "最經典之嗜熱水生棲熱菌 DNA 聚合酶：延伸快速且會於產物 3' 端自動加上單一腺苷酸（3'-A overhang），適用常規菌落 PCR、TA 選殖與 TaqMan 探針 qPCR。",
     "Classic Thermus aquaticus DNA polymerase with 5'→3' exonuclease and 3'-A tailing—workhorse for colony PCR, TA cloning, and TaqMan qPCR.",
     "適合菌落篩選 PCR 與 TaqMan qPCR；高保真基因選殖建議改用 KOD / Pwo / OpenVent。",
     "Use for routine colony PCR, TA cloning, and TaqMan qPCR; use KOD/Pwo/OpenVent for high-fidelity cloning.",
     {"最適溫度": "72°C", "3'→5' 校正活性": "無 (會產生 3'-A 尾)", "5'→3' 外切酶": "有 (適用 TaqMan)"},
     {"Opt. Temp": "72°C", "Proofreading": "None (3' A-tailing)", "5'→3' Exo": "Yes (TaqMan compatible)"},
     "⚠️ 缺乏 3'→5' 校正活性（錯誤率約 10⁻⁴），擴增 >1.5 kb 選殖片段易引入點突變，建議選殖改用 KOD 或 Pwo。",
     "⚠️ Lacks 3'→5' proofreading (~10⁻⁴ error rate); use KOD or Pwo for cloning amplicons >1.5 kb."),

    ("tth", "Tth 雙功能耐熱 DNA 聚合酶 / 反轉錄酶", "Tth Bifunctional DNA Pol / Reverse Transcriptase",
     "源自嗜熱棲熱菌（Thermus thermophilus）之雙功能酵素：在 Mg²⁺ 存在下為標準耐熱 PCR 聚合酶，切換至 Mn²⁺ 緩衝液時立即展現高溫（60–70°C）反轉錄活性，單酶即可完成一步法 RT-PCR！",
     "Bifunctional Thermus thermophilus enzyme: standard PCR polymerase with Mg²⁺, and thermostable (60–70°C) reverse transcriptase with Mn²⁺ for single-enzyme one-step RT-PCR.",
     "特別適合含複雜二級結構之 RNA 一步法高溫 RT-PCR（60°C 反轉錄直接打開 RNA 髮夾）。",
     "Ideal for single-enzyme one-step RT-PCR of structured RNAs at 60–70°C using Mn²⁺ buffer.",
     {"最適溫度": "60–72°C", "輔因子切換": "Mg²⁺ (PCR) / Mn²⁺ (RT)", "核心特色": "單酶高溫一步法 RT-PCR"},
     {"Opt. Temp": "60–72°C", "Cofactor Switch": "Mg²⁺ (PCR) / Mn²⁺ (RT)", "Key Feature": "Single-enzyme hot RT-PCR"}, "", ""),

    ("klenow", "Klenow 大片段 DNA 聚合酶", "DNA Polymerase I, Large (Klenow) Fragment",
     "大腸桿菌 DNA Pol I 切除 5'→3' 外切酶域後之大片段：標準版保留 3'→5' 校正用於 5' 突出端補平與 3' 突出端削平；exo- 變體則專用於 3' 加 A 尾（A-tailing）與隨機引子標記。",
     "E. coli DNA Pol I lacking 5'→3' exo: standard Klenow blunts overhangs; Klenow (3'→5' exo-) is the standard enzyme for NGS library 3' A-tailing and random-prime labeling.",
     "37°C 進行 DNA 末端補平（標準版）或次世代定序建庫之 3' 端加 A 尾（exo- 版）。",
     "Use at 37°C for overhang blunting (standard) or NGS library 3' A-tailing and random priming (exo-).",
     {"最適溫度": "37°C", "5'→3' 外切酶": "無", "應用": "末端補平 / 3' A-tailing / 標記"},
     {"Opt. Temp": "37°C", "5'→3' Exo": "None", "Applications": "Blunting / 3' A-tailing / Labeling"}, "", ""),

    ("e. coli dna polymerase i", "大腸桿菌全長 DNA 聚合酶 I", "E. coli DNA Polymerase I (Full Length)",
     "同時具備 5'→3' 聚合、3'→5' 校正與 5'→3' 缺口平移（Nick Translation）外切活性的經典全能聚合酶，專用於 DNA 缺口平移探針標記與第二股 cDNA 合成。",
     "Full-length E. coli Pol I possessing 5'→3' synthesis, 3'→5' proofreading, and 5'→3' nick-translation exonuclease for probe labeling and second-strand cDNA synthesis.",
     "於 15–16°C 搭配微量 DNase I 進行 DNA 螢光/放射性探針缺口平移標記，或搭配 RNase H 合成第二股 cDNA。",
     "Pair with DNase I for nick-translation probe labeling, or with RNase H for second-strand cDNA synthesis.",
     {"最適溫度": "16–37°C", "三種活性": "聚合 + 3'→5' 校正 + 5'→3' 缺口平移", "應用": "Nick Translation / 第二股 cDNA"},
     {"Opt. Temp": "16–37°C", "Activities": "Synthesis + 3'→5' + 5'→3' exo", "Use": "Nick translation / 2nd-strand cDNA"}, "", ""),

    ("t4 dna polymerase", "T4 DNA 聚合酶（平末端修補 / SLIC 無縫組裝）", "T4 DNA Polymerase (Blunting / SLIC)",
     "具極強 3'→5' 外切酶活性（比 Klenow 強 200 倍！）：加入 dNTP 時能精準削平 3' 突出端並補平 5' 突出端；不加 dNTP 時則可由 3' 端回切露出長 5' 單股黏性末端，用於 SLIC 無縫選殖！",
     "Possesses 200× stronger 3'→5' exonuclease than Klenow: blunts both 5' and 3' overhangs with dNTPs, or chews back 3' ends without dNTPs for SLIC seamless cloning.",
     "用於精準 DNA 末端平化（12°C 反應防過度回切）或無酵素試劑組之低成本 SLIC 同源組裝。",
     "Use at 12°C with dNTPs for clean blunting, or without dNTPs for low-cost SLIC seamless assembly.",
     {"最適溫度": "12–37°C", "3'→5' 外切活性": "極強 (Klenow 之 200 倍)", "應用": "精準末端平化 / SLIC 組裝"},
     {"Opt. Temp": "12–37°C", "3'→5' Exo": "Very strong (200× Klenow)", "Use": "Blunting / SLIC assembly"}, "", ""),

    ("t7 dna polymerase", "T7 DNA 聚合酶（高連續性合成）", "T7 DNA Polymerase (Unmodified)",
     "T7 噬菌體高連續性 DNA 聚合酶（需與大腸桿菌內源硫氧化還原蛋白 Thioredoxin 形成 1:1 複合物才具超高連續性），延伸速度極快（~300 nt/s）且具強校正活性。",
     "Ultra-processive (~300 nt/s) bacteriophage T7 DNA polymerase requiring host E. coli thioredoxin as processivity factor, with strong 3'→5' proofreading.",
     "適用於長單股模板快速互補股合成、位點導向突變與 Sanger 定序。",
     "Use for rapid second-strand synthesis on long ssDNA templates and site-directed mutagenesis.",
     {"最適溫度": "37°C", "延伸速率": "~300 nt/s", "輔因子蛋白": "需 E. coli Thioredoxin"},
     {"Opt. Temp": "37°C", "Speed": "~300 nt/s", "Processivity Factor": "E. coli Thioredoxin"}, "", ""),

    ("t5 dna polymerase", "T5 DNA 聚合酶（強鏈置換）", "T5 DNA Polymerase",
     "T5 噬菌體高連續性、具強鏈置換與 3'→5' 校正活性的常溫 DNA 聚合酶，不需額外輔助蛋白即可連續合成超過數萬個鹼基。",
     "Highly processive, strand-displacing T5 phage DNA polymerase with 3'→5' proofreading requiring no accessory processivity subunits.",
     "用於等溫鏈置換擴增與長單股模板延伸反應。",
     "Use for mesophilic strand-displacement synthesis and long ssDNA primer extension.",
     {"最適溫度": "37°C", "鏈置換活性": "強", "3'→5' 校正活性": "有"},
     {"Opt. Temp": "37°C", "Strand Displacement": "Strong", "Proofreading": "Yes"}, "", ""),

    ("sulfolobus", "硫化葉菌跨損傷 DNA 聚合酶 IV (Dpo4)", "Sulfolobus DNA Polymerase IV (Dpo4)",
     "嗜熱古菌 Y-家族跨損傷合成（Translesion Synthesis）聚合酶：能跨過受損鹼基（如無鹼基位點、UV 二聚體）繼續合成，用於受損 DNA 修復研究與易錯突變庫建構。",
     "Thermostable Y-family translesion polymerase (Dpo4) capable of bypassing abasic sites and UV lesions for DNA repair assays and mutagenesis.",
     "用於受損古代/環境 DNA 修復預擴增或低保真隨機突變實驗。",
     "Use for damaged-DNA bypass assays or deliberate error-prone mutagenesis.",
     {"最適溫度": "65–70°C", "家族": "Family Y (跨損傷聚合酶)", "保真度": "低 (可跨越受損鹼基)"},
     {"Opt. Temp": "65–70°C", "Family": "Family Y (Translesion)", "Fidelity": "Low (lesion bypass)"}, "", ""),
]

# =====================================================================
# 2. RNA Polymerases & Reverse Transcriptases (16 parts)
# =====================================================================
RNA_POL_RULES = [
    ("t7", "T7 RNA 聚合酶（體外轉錄 / 無細胞主力）", "T7 RNA Polymerase (IVT / TX-TL Workhorse)",
     "最經典噬菌體單次單元 RNA 聚合酶，專一辨識 17-bp T7 啟動子（TAATACGACTCACTATAG），於 37°C 高產量合成 mRNA、sgRNA（CRISPR 導向 RNA）與無細胞表現轉錄本！",
     "Gold-standard single-subunit phage RNAP recognizing the 17-bp T7 promoter (TAATACGACTCACTATAG) for high-yield IVT of mRNA, CRISPR sgRNAs, and TX-TL.",
     "搭配含 T7 啟動子之線性 DNA 模板、rNTP 與本庫 RNase Inhibitor (BBa_J435337) 進行體外轉錄（IVT），或加入無細胞系統驅動蛋白表現。",
     "Pair with T7-promoter linear DNA, rNTPs, and RNase Inhibitor (BBa_J435337) for high-yield IVT or TX-TL.",
     {"辨識啟動子": "5'-TAATACGACTCACTATAG-3'", "最適溫度": "37°C", "主要應用": "IVT 合成 mRNA / sgRNA / TX-TL"},
     {"Promoter": "5'-TAATACGACTCACTATAG-3'", "Opt. Temp": "37°C", "Primary Use": "IVT mRNA / sgRNA / TX-TL"},
     "💡 DNA 模板轉錄起點 +1 建議為 G（如 GGG）以大幅提高體外轉錄產量，並務必加入 RNase Inhibitor 防止 RNA 降解。",
     "💡 Start the transcript with +1 G (ideally GGG) for maximal IVT yield, and supplement with RNase Inhibitor."),

    ("t3", "T3 RNA 聚合酶（正交體外轉錄）", "T3 RNA Polymerase (Orthogonal IVT)",
     "專一辨識 T3 啟動子（AATTAACCCTCACTAAAG）之噬菌體 RNA 聚合酶，與 T7 / SP6 啟動子完全正交，可於雙向載體中專一轉錄正義股或反義股 RNA 探針。",
     "Phage RNAP strictly specific to the T3 promoter (AATTAACCCTCACTAAAG), orthogonal to T7 and SP6 for strand-specific RNA synthesis.",
     "用於與 T7 啟動子反向配置之質體，分別合成正義與反義原位雜交 RNA 探針或雙股 RNA（dsRNA）。",
     "Use on dual-promoter vectors (opposite T7/SP6) to synthesize strand-specific antisense probes or dsRNA.",
     {"辨識啟動子": "5'-AATTAACCCTCACTAAAG-3'", "最適溫度": "37°C", "正交性": "與 T7 / SP6 完全正交"},
     {"Promoter": "5'-AATTAACCCTCACTAAAG-3'", "Opt. Temp": "37°C", "Orthogonality": "Orthogonal to T7 / SP6"}, "", ""),

    ("sp6", "SP6 RNA 聚合酶（高帽化效率 IVT）", "SP6 RNA Polymerase (Orthogonal IVT)",
     "源自沙門氏菌噬菌體 SP6，專一辨識 SP6 啟動子（ATTTAGGTGACACTATAG），與 T7 / T3 完全正交且對 5'-Cap 類似物（如 ARCA）具極佳共轉錄加帽相容性。",
     "Phage RNAP specific to the SP6 promoter (ATTTAGGTGACACTATAG), orthogonal to T7/T3 with strong compatibility for co-transcriptional 5' capping.",
     "用於體外轉錄真核加帽 mRNA（特別是與 T7 反向雙啟動子質體）及反義 RNA 探針合成。",
     "Use for capped mRNA IVT and strand-specific RNA synthesis orthogonal to T7/T3.",
     {"辨識啟動子": "5'-ATTTAGGTGACACTATAG-3'", "最適溫度": "37–40°C", "正交性": "與 T7 / T3 完全正交"},
     {"Promoter": "5'-ATTTAGGTGACACTATAG-3'", "Opt. Temp": "37–40°C", "Orthogonality": "Orthogonal to T7 / T3"}, "", ""),

    ("mmlv", "MMLV 反轉錄酶 (RNase H- 突變高產版)", "MMLV Reverse Transcriptase (RNase H-)",
     "莫洛尼鼠白血病病毒反轉錄酶（已引入三點突變失活 RNase H 活性）：防止反轉錄過程中降解 RNA 模板，大幅提升長片段全長 cDNA（>10 kb）合成產量與 RT-qPCR 靈敏度！",
     "RNase H-deficient (triple-mutant) MMLV reverse transcriptase preventing RNA template degradation during cDNA synthesis for full-length (>10 kb) cDNA and RT-qPCR.",
     "於 42–50°C 搭配 Oligo(dT) 或基因專一引子將 mRNA 反轉錄為 cDNA，亦可與 Bst 聯用做 RT-LAMP 檢測。",
     "Synthesize cDNA at 42–50°C with oligo(dT) or gene-specific primers, or pair with Bst for RT-LAMP.",
     {"最適溫度": "42–50°C", "RNase H 活性": "已突變失活 (高全長產率)", "主要應用": "cDNA 合成 / RT-qPCR / RT-LAMP"},
     {"Opt. Temp": "42–50°C", "RNase H": "Inactivated (full-length cDNA)", "Use": "cDNA / RT-qPCR / RT-LAMP"}, "", ""),

    ("hivrt", "HIV-1 反轉錄酶 (Open RT)", "HIV-1 Reverse Transcriptase",
     "開源版 HIV-1 反轉錄酶編碼模組，具高過程性與耐溫特性，用於實驗室自製反轉錄試劑與抗病毒抑制劑篩選研究。",
     "Open-source HIV-1 reverse transcriptase module for DIY cDNA synthesis and RT biochemical/inhibitor studies.",
     "於大腸桿菌表現純化後進行 RNA 反轉錄 cDNA 合成實驗。",
     "Express in E. coli for in vitro reverse transcription assays.",
     {"最適溫度": "37–45°C", "酵素類別": "反轉錄酶 (RNA 依賴 DNA 聚合酶)"},
     {"Opt. Temp": "37–45°C", "Enzyme Class": "RNA-dependent DNA polymerase"}, "", ""),

    ("tth", "Tth 耐熱反轉錄酶（高溫破除 RNA 二級結構）", "Thermus thermophilus (Tth) RT",
     "超耐熱棲熱菌反轉錄酶：於 Mn²⁺ 緩衝液中可在 60–70°C 高溫直接進行反轉錄，徹底打開高 GC 或強髮夾二級結構 RNA，並於同管接續進行 PCR！",
     "Thermostable T. thermophilus RT active at 60–70°C in Mn²⁺ buffer—melts stubborn RNA secondary structures and enables single-tube RT-PCR.",
     "專用於高 GC 病毒 RNA 或強二級結構非編碼 RNA 的高溫反轉錄與一步法 RT-PCR。",
     "Ideal for high-GC viral RNAs and structured ncRNAs via 60–70°C one-step RT-PCR.",
     {"最適溫度": "60–70°C", "必備輔因子": "Mn²⁺ (開啟 RT 活性)", "核心特色": "高溫打開 RNA 髮夾結構"},
     {"Opt. Temp": "60–70°C", "Required Cofactor": "Mn²⁺ (for RT mode)", "Key Feature": "Melts RNA secondary structures"}, "", ""),
]

# =====================================================================
# 3. Restriction Enzymes & Cognate Methyltransferases (46 parts)
# =====================================================================
RESTRICTION_CATALOG = {
    "eco31i": ("Eco31I (BsaI 同裂酶)", "Eco31I (BsaI Isoschizomer)", "GGTCTC (1/5)", "Type IIS (4-bp 任意黏性末端)",
               "BBa_J435019 (Eco31IA) + BBa_J435029 (Eco31IB)",
               "Golden Gate / MoClo / JUMP / EcoFlex 最核心之 Type IIS 限制酶（與 BsaI 切位完全相同）！可於辨識序列外切割產生任意 4-bp 黏性末端，實現無縫多片段一步組裝。"),
    "sapi": ("SapI (Type IIS 7-bp 稀有切位)", "SapI (Type IIS 7-bp Cutter)", "GCTCTTC (1/4)", "Type IIS (3-bp 任意黏性末端)",
             "BBa_J435049 (M1.SapI) + BBa_J435059 (M2.SapI)",
             "uLoop Assembly（Even 層級）與無縫蛋白融合專用 Type IIS 限制酶：7-bp 辨識序列在基因中極罕見，切割產生 3-bp（單一密碼子）黏性末端！"),
    "dpni": ("DpnI (甲基化依賴型限制酶)", "DpnI (Methylation-Dependent)", "G(m6A)↓TC", "平末端 (僅切甲基化 DNA)",
             "無需甲基轉移酶（相反！須於 dam- 菌株表現！）",
             "專一辨識並切碎 Dam 甲基化之親代質體 DNA（保留未甲基化 PCR 產物），為定點突變（SDM）與 Gibson/PCR 模板清除必備酵素！"),
    "ecori": ("EcoRI", "EcoRI", "G↓AATTC", "5' 黏性末端 (AATT)", "BBa_J435017 (EcoRI MTase)",
              "最經典 6-bp 限制酶，亦為 BioBrick RFC 10 前綴與 pET-28a(+) 選殖核心切位。"),
    "ecorv": ("EcoRV", "EcoRV", "GAT↓ATC", "平末端 (Blunt)", "BBa_J435060 (M.EcoRV)",
              "經典 6-bp 平末端限制酶，切割效率極高且常用於平末端選殖與診斷性酶切驗證。"),
    "hindiii": ("HindIII", "HindIII", "A↓AGCTT", "5' 黏性末端 (AGCT)", "BBa_J435021 (M.HindIII)",
                "經典 6-bp 限制酶，廣泛用於傳統選殖與質體酶切指紋圖譜鑑定。"),
    "ncoi": ("NcoI", "NcoI", "C↓CATGG", "5' 黏性末端 (CATG，含起始密碼 ATG)", "BBa_J435079 (M.NcoI)",
             "辨識序列內建真核 Kozak 與原核起始密碼子 ATG，為 pET 系列表現載體 N 端選殖最常用切位之一。"),
    "noti": ("NotI (8-bp 高 GC 稀有切位)", "NotI (8-bp GC-Rich Rare Cutter)", "GC↓GGCCGC", "5' 黏性末端 (GGCC)", "BBa_J435020 (M.NotI)",
             "8-bp 超稀有 GC-rich 切位限制酶，幾乎不會切斷一般基因內部，專用於大型質體線性化、酵母整合片段切出與多基因組裝。"),
    "psti": ("PstI", "PstI", "CTGCA↓G", "3' 黏性末端 (TGCA)", "BBa_J435038 (PstI MTase)",
             "經典 3' 突出端限制酶，為 BioBrick RFC 10 標準後綴切位之一。"),
    "sfii": ("SfiI (13-bp 非對稱稀有切位)", "SfiI (13-bp Asymmetric Cutter)", "GGCCNNNN↓NGGCC", "3' 3-bp 可設計非對稱黏性末端", "BBa_J435040 (M.SfiI)",
             "13-bp 極稀有切位且中間 NNNNN 可自訂，能以單一限制酶實現「定向選殖」（Directional Cloning），廣泛用於 cDNA 基因庫建構。"),
    "xbai": ("XbaI", "XbaI", "T↓CTAGA", "5' 黏性末端 (CTAG，與 SpeI 同尾)", "BBa_J435078 (M.XbaI)",
             "BioBrick RFC 10 核心切位之一（與 SpeI 產生相容 CTAG 黏性末端，接合後形成無效疤痕實現遞迴組裝）。"),
}

# =====================================================================
# 4. Ligases, Topoisomerases & Recombinases (28 parts)
# =====================================================================
LIGASE_RULES = [
    ("t4-dna ligase", "T4 DNA 連接酶（Golden Gate / 萬用連接主力）", "T4 DNA Ligase (Golden Gate / Universal)",
     "ATP 依賴型萬用 DNA 連接酶：同時催化黏性末端（Sticky）與平末端（Blunt）雙股 DNA 接合，為 Golden Gate Assembly 與傳統限制酶選殖必備核心酵素！",
     "ATP-dependent universal DNA ligase joining both sticky and blunt dsDNA ends—essential for Golden Gate Assembly and standard cloning.",
     "與 BsaI / BsmBI 於含 ATP 緩衝液中進行 37°C/16°C 循環 Golden Gate 反應，或 16°C/室溫進行常規載體接合。",
     "Pair with BsaI/BsmBI in ATP buffer for Golden Gate cycling, or ligate cohesive/blunt ends at 16–25°C.",
     {"輔因子": "ATP (1 mM)", "接合類型": "黏性末端 ＋ 平末端皆可", "主要應用": "Golden Gate / 傳統選殖"},
     {"Cofactor": "ATP (1 mM)", "Ends": "Sticky & Blunt", "Use": "Golden Gate / Cloning"}, "", ""),

    ("taq dna ligase", "Taq 耐熱 DNA 連接酶（Gibson Assembly 核心酶）", "Taq DNA Ligase (Gibson Assembly Core)",
     "NAD⁺ 依賴型耐熱缺口（Nick）連接酶：於 45–65°C 高溫專一封合雙股 DNA 上之單股缺口（不接合游離平末端），為 50°C Gibson Assembly 三酶黃金組合的核心成員！",
     "NAD⁺-dependent thermostable nick ligase sealing dsDNA nicks at 45–65°C—one of the three core enzymes in 50°C Gibson Assembly.",
     "與本庫 T5 Exonuclease (BBa_J435061) 及高保真聚合酶（如 KOD/Phusion）於 50°C 配製自製超低成本 Gibson Assembly Master Mix！",
     "Combine with T5 Exonuclease (BBa_J435061) and a high-fidelity polymerase at 50°C to make DIY Gibson Assembly Master Mix.",
     {"最適溫度": "45–65°C (Gibson 50°C)", "輔因子": "NAD⁺ (非 ATP!)", "主要應用": "Gibson Assembly / LCR"},
     {"Opt. Temp": "45–65°C (50°C Gibson)", "Cofactor": "NAD⁺ (NOT ATP)", "Use": "Gibson Assembly / LCR"},
     "⚠️ 必須使用 NAD⁺ 作為輔因子（使用一般 T4 Ligase 的 ATP 緩衝液將完全無活性！）。",
     "⚠️ Strictly requires NAD⁺ as cofactor—will NOT work in standard ATP-based T4 ligase buffer!"),

    ("e. coli dna ligase", "大腸桿菌 DNA 連接酶（僅接黏性末端）", "E. coli DNA Ligase (Cohesive Ends Only)",
     "NAD⁺ 依賴型連接酶：高效率接合黏性末端與雙股缺口，但**幾乎不接合平末端**，因此在 cDNA 第二股合成與特定選殖中可避免非特異性平末端自連！",
     "NAD⁺-dependent ligase efficiently sealing cohesive ends and nicks while refusing blunt ends—prevents unwanted blunt self-ligation in cDNA synthesis.",
     "用於第二股 cDNA 合成（搭配 DNA Pol I 與 RNase H）及需要杜絕平末端假陽性接合的選殖反應。",
     "Use in second-strand cDNA synthesis (with Pol I + RNase H) and cohesive-only cloning.",
     {"輔因子": "NAD⁺", "接合類型": "僅黏性末端與缺口 (不接平末端)", "最適溫度": "16–37°C"},
     {"Cofactor": "NAD⁺", "Ends": "Sticky & nicks only (no blunt)", "Opt. Temp": "16–37°C"}, "", ""),

    ("pbcv-1", "PBCV-1 / SplintR DNA 連接酶（RNA 夾板連接）", "PBCV-1 / SplintR Ligase (RNA-Splinted)",
     "源自小球藻病毒 PBCV-1 之獨特連接酶（市售名 SplintR）：專精於以**單股 RNA 作為互補夾板**高效率連接兩段相鄰單股 DNA（效率比 T4 DNA Ligase 高 100 倍！）",
     "Chlorella virus PBCV-1 ligase (SplintR) joining two DNA probes hybridized to an RNA splint ~100× faster than T4 DNA Ligase.",
     "用於高靈敏度 miRNA / 病原體 RNA 夾板連接偵測（RASL-seq / 核酸快篩）與鎖式探針（Padlock Probe）環化。",
     "Ideal for miRNA/viral RNA detection via splint ligation (RASL-seq) and padlock probe circularization.",
     {"輔因子": "ATP", "核心特色": "RNA 夾板導引 DNA 連接 (比 T4 快 100×)", "應用": "RNA 偵測 / 鎖式探針"},
     {"Cofactor": "ATP", "Key Feature": "RNA-splinted DNA ligation (100× T4)", "Use": "RNA detection / Padlock"}, "", ""),

    ("circligase", "TS2126 RNA 連接酶 1 / CircLigase（無模板單股環化）", "TS2126 / CircLigase (ssDNA Circularization)",
     "嗜熱噬菌體 TS2126 單股核酸連接酶（市售名 CircLigase）：**不需互補夾板**即可於 60°C 直接將單股 DNA 頭尾相接成環狀，為滾環擴增（RCA）與 NGS 單股建庫神器！",
     "Thermostable phage TS2126 ligase (CircLigase) catalyzing template-free intramolecular circularization of ssDNA at 60°C for RCA and ssDNA NGS libraries.",
     "用於單股 DNA 寡核苷酸環化（製備 RCA 模板）及單股 DNA 次世代定序建庫。",
     "Use at 60°C for template-free ssDNA circularization (RCA templates) and ssDNA NGS library prep.",
     {"最適溫度": "60°C", "核心特色": "無需夾板直接環化單股 DNA", "應用": "RCA 模板 / 單股 NGS 建庫"},
     {"Opt. Temp": "60°C", "Key Feature": "Template-free ssDNA circularization", "Use": "RCA / ssDNA NGS"}, "", ""),

    ("t4 rna ligase", "T4 RNA 連接酶 1（單股 RNA 連接）", "T4 RNA Ligase 1 (ssRNA Ligation)",
     "催化單股 RNA（或單股 DNA）之 5'-磷酸與 3'-羥基連接，廣泛用於 small RNA / miRNA 定序接頭接合與 RNA 3' 端螢光標記。",
     "Catalyzes ATP-dependent ligation of 5'-P to 3'-OH single-stranded RNA (or ssDNA) for small RNA sequencing adaptors and 3'-end RNA labeling.",
     "用於小分子 RNA（miRNA）定序接頭接合與單股 RNA 環化。",
     "Use for small RNA/miRNA adapter ligation and ssRNA circularization.",
     {"輔因子": "ATP", "受質": "單股 RNA / 單股 DNA", "應用": "miRNA 建庫 / RNA 標記"},
     {"Cofactor": "ATP", "Substrate": "ssRNA / ssDNA", "Use": "miRNA-seq / RNA labeling"}, "", ""),

    ("pfu dna ligase", "Pfu 超耐熱 DNA 連接酶", "Pfu Thermostable DNA Ligase",
     "源自超嗜熱古菌 Pyrococcus furiosus 之超耐熱缺口連接酶，可耐受 95°C 反覆變性循環不失活，專用於高特異性連接酶鏈反應（LCR）與耐熱點突變偵測。",
     "Hyperthermostable Pyrococcus furiosus nick ligase surviving 95°C thermal cycles for high-specificity ligase chain reaction (LCR).",
     "於 45–75°C 進行耐熱缺口連接、LCR 單點突變偵測或高溫基因組裝。",
     "Use at 45–75°C for thermal-cycled LCR SNP detection and thermostable assembly.",
     {"最適溫度": "45–75°C", "耐熱性": "可耐受 95°C 循環", "應用": "LCR / 高溫缺口封合"},
     {"Opt. Temp": "45–75°C", "Thermostability": "Survives 95°C cycles", "Use": "LCR / Hot nick sealing"}, "", ""),

    ("9 degrees north", "9°N 耐熱 DNA 連接酶", "9°N Thermostable DNA Ligase",
     "源自深海古菌 Thermococcus sp. 9°N 之耐熱缺口連接酶，對 3' 端鹼基錯配極度敏感，專用於高特異性單核苷酸多態性（SNP）鑑別與高溫連接。",
     "Thermostable archaeal nick ligase with high mismatch discrimination at the 3' junction for accurate SNP detection and hot-start ligation.",
     "用於 LCR、LDR 點突變鑑別或高溫 DNA 缺口封合。",
     "Use for LCR/LDR SNP discrimination and high-temperature nick sealing.",
     {"最適溫度": "45–65°C", "錯配辨別度": "極高 (適用 SNP 偵測)", "輔因子": "ATP"},
     {"Opt. Temp": "45–65°C", "Mismatch Specificity": "Very high (SNP assays)", "Cofactor": "ATP"}, "", ""),

    ("tth dna ligase", "Tth DNA 連接酶 K294R（超高保真 SNP 偵測）", "Tth DNA Ligase K294R (High-Fidelity SNP)",
     "經 K294R 定點突變大幅提升鹼基錯配辨識度之耐熱 Tth 連接酶：單一鹼基不配對即拒絕連接，為點突變診斷（LDR）之高精準工具！",
     "K294R mutant of thermostable Tth DNA ligase with dramatically enhanced mismatch discrimination for precision SNP diagnostics (LDR).",
     "於 60–65°C 進行臨床/環境樣本單核苷酸突變（SNP）高專一性連接偵測。",
     "Run ligase detection reactions (LDR) at 60–65°C for high-specificity SNP genotyping.",
     {"最適溫度": "60–65°C", "突變特色": "K294R 超高錯配辨識度", "輔因子": "NAD⁺"},
     {"Opt. Temp": "60–65°C", "Mutation": "K294R ultra-high fidelity", "Cofactor": "NAD⁺"}, "", ""),

    ("topoisomerase", "痘苗病毒拓樸異構酶 1B（TOPO 免連接酶選殖）", "Vaccinia DNA Topoisomerase 1B (TOPO Cloning)",
     "專一辨識 5'-CCCTT↓ 序列切開並以共價鍵暫存能量，遇到帶 5'-OH 之 PCR 產物時於室溫 5 分鐘內完成無連接酶接合——正是經典 TOPO Cloning 的核心酵素！",
     "Cleaves 5'-CCCTT↓ and covalently stores bond energy to ligate 5'-OH PCR inserts in 5 min at room temperature—the core enzyme of TOPO Cloning!",
     "用於自製超快速 TOPO 選殖載體（免 T4 DNA Ligase、免限制酶切，5 分鐘完成選殖）。",
     "Use to prepare rapid 5-minute ligase-free TOPO cloning vectors.",
     {"辨識切位": "5'-CCCTT↓-3'", "反應時間": "室溫 5 分鐘", "核心應用": "TOPO 免連接酶快選殖"},
     {"Recognition": "5'-CCCTT↓-3'", "Reaction": "5 min at RT", "Use": "Ligase-free TOPO cloning"}, "", ""),

    ("cre", "Cre 位點特異性重組酶（Cre-loxP 系統）", "Cre Site-Specific Recombinase (Cre-loxP)",
     "源自 P1 噬菌體之酪胺酸重組酶，專一辨識 34-bp loxP 位點：依兩個 loxP 方向實現目標基因之精準切除（同向）或反轉開關（反向），不需額外輔助因子！",
     "Bacteriophage P1 tyrosine recombinase recognizing 34-bp loxP sites for cofactor-free gene excision (direct repeats) or inversion switches (inverted repeats).",
     "用於酵母/哺乳類/細菌之條件式基因剔除、抗藥性標記回收（Marker Recycling）與 DNA 記憶邏輯開關。",
     "Use for conditional gene knockout, antibiotic marker recycling, and DNA-state memory switches.",
     {"辨識位點": "34-bp loxP", "輔因子需求": "無 (單酶即可運作)", "功能": "精準切除 / 反轉 / 整合"},
     {"Target Site": "34-bp loxP", "Cofactors": "None required", "Function": "Excision / Inversion / Integration"}, "", ""),

    ("flp", "FLP 位點特異性重組酶（FLP-FRT 系統）", "FLP Site-Specific Recombinase (FLP-FRT)",
     "源自釀酒酵母 2μ 質體之重組酶，專一辨識 34-bp FRT 位點，與 Cre-loxP 完全正交，廣泛用於多基因刪除與抗藥性標記循環回收。",
     "S. cerevisiae 2μ plasmid recombinase recognizing 34-bp FRT sites, fully orthogonal to Cre-loxP for marker recycling and multi-state DNA switches.",
     "用於大腸桿菌（搭配 λ Red 敲除後移除 FRT 抗藥性卡匣）、酵母與真核細胞基因組重組。",
     "Pair with λ Red recombineering to excise FRT-flanked resistance markers, or combine orthogonally with Cre-loxP.",
     {"辨識位點": "34-bp FRT", "正交性": "與 Cre-loxP 完全正交", "功能": "標記回收 / 基因反轉"},
     {"Target Site": "34-bp FRT", "Orthogonality": "Orthogonal to Cre-loxP", "Function": "Marker excision / Inversion"}, "", ""),

    ("ligase iii", "DNA 連接酶 III（高活性平末端與黏性末端接合）", "DNA Ligase III",
     "真核線粒體與鹼基切除修復用 DNA 連接酶，具優異的平末端與雙股缺口接合活性，可作為 T4 DNA Ligase 之替代方案。",
     "Eukaryotic DNA repair ligase exhibiting strong blunt-end and nick ligation activity as an alternative to T4 DNA ligase.",
     "用於平末端片段接合與分子生物學 DNA 修復反應。",
     "Use for blunt-end ligation and in vitro DNA repair assays.",
     {"輔因子": "ATP", "活性": "平末端 / 缺口接合"}, {"Cofactor": "ATP", "Activity": "Blunt & nick ligation"}, "", ""),

    ("ligase iv", "DNA 連接酶 IV（NHEJ 非同源末端接合）", "DNA Ligase IV (NHEJ)",
     "真核非同源末端接合（NHEJ）雙股斷裂修復核心連接酶，可接合不完全互補之微同源雙股末端。",
     "Core eukaryotic NHEJ ligase capable of joining incompatible or microhomology-mediated double-strand break ends.",
     "用於體外 NHEJ 雙股斷裂修復研究與特殊末端接合測試。",
     "Use for in vitro NHEJ double-strand break repair studies.",
     {"輔因子": "ATP", "路徑": "NHEJ 雙股斷裂修復"}, {"Cofactor": "ATP", "Pathway": "NHEJ DSB repair"}, "", ""),
]

# =====================================================================
# 5. Nucleases, Kinases, RPA Proteins & Modifiers (46 parts)
# =====================================================================
NUC_MOD_RULES = [
    ("t5 exonuclease", "T5 外切酶（Gibson Assembly 關鍵酶）", "T5 Exonuclease (Gibson Assembly Core)",
     "沿 5'→3' 方向消化雙股 DNA 露出 3' 單股同源黏性末端，並會同步切除線性殘片但不切完整環狀質體——正是 **Gibson Assembly** 的第一個核心步驟酵素！",
     "5'→3' dsDNA exonuclease chewing back 5' ends to expose 3' homology overhangs while sparing closed circular plasmids—key enzyme #1 of Gibson Assembly!",
     "與本庫 Taq DNA Ligase (BBa_J435037) 及高保真聚合酶配製 50°C 自製 Gibson Mix；亦可單獨用於快速去除線性雜 DNA 純化環狀質體。",
     "Combine with Taq DNA Ligase (BBa_J435037) and high-fidelity Pol for DIY 50°C Gibson Assembly, or digest linear DNA away from circular plasmids.",
     {"切割方向": "5'→3' 雙股 DNA 外切", "主要應用": "Gibson Assembly / 環狀質體純化", "反應溫度": "37–50°C"},
     {"Direction": "5'→3' dsDNA exonuclease", "Use": "Gibson Assembly / Linear cleanup", "Temp": "37–50°C"},
     "⚠️ 於 50°C Gibson 反應中 T5 外切酶會逐漸熱失活（刻意設計以避免過度回切吃掉整個片段），切勿過量添加！",
     "⚠️ Heat-inactivates during 50°C Gibson assembly by design; excess enzyme can over-chew short fragments."),

    ("t7ei", "T7 內切酶 I（CRISPR 編輯效率偵測）", "T7 Endonuclease I (CRISPR Indel Assay)",
     "專一辨識並切斷雙股 DNA 中的**鹼基錯配（Mismatch）、凸環（Bulge）與十字交叉結構**，為驗證 CRISPR-Cas9 基因編輯是否成功產生 Indel 突變的黃金標準酵素！",
     "Structure-selective endonuclease cleaving heteroduplex mismatches and bulges—the standard enzyme for CRISPR-Cas9 indel mutation detection.",
     "將編輯後 PCR 產物變性後緩慢降溫退火形成異源雙股，加入 T7EI 於 37°C 作用 15–30 分鐘後跑電泳，依切割條帶比例即可算出基因編輯效率。",
     "Denature and re-anneal CRISPR-edited PCR amplicons, digest with T7EI at 37°C for 15–30 min, and quantify indel cleavage bands on a gel.",
     {"辨識目標": "異源雙股錯配 / Indel 凸環", "最適溫度": "37°C", "主要應用": "CRISPR 編輯驗證 (T7EI Assay)"},
     {"Target": "Heteroduplex mismatches / indels", "Opt. Temp": "37°C", "Use": "CRISPR T7EI indel assay"}, "", ""),

    ("uvsx", "T4 UvsX 重組酶（RPA 等溫擴增核心 1/3）", "T4 UvsX Recombinase (RPA Core 1/3)",
     "T4 噬菌體 RecA 同源重組酶：在 ATP 存在下與引子形成核蛋白絲，於 37°C 恆溫下直接侵入雙股模板尋找同源序列，免 95°C 熱變性——為 **RPA 等溫擴增**三大核心蛋白之一！",
     "T4 phage RecA-like recombinase forming nucleoprotein filaments with primers to invade dsDNA isothermally at 37°C—core protein 1/3 of RPA!",
     "與本庫 UvsY (BBa_J435357)、T4 gp32 (BBa_J435388) 及 Bsu LF 聚合酶 (BBa_J435347) 組合，即可自製 37°C 體溫快篩 RPA 試劑！",
     "Combine with UvsY (BBa_J435357), T4 gp32 (BBa_J435388), and Bsu LF (BBa_J435347) to assemble DIY 37°C RPA kits.",
     {"所屬系統": "RPA 等溫擴增 (37°C)", "功能": "引子—雙股 DNA 同源侵入", "必備搭檔": "UvsY + gp32 + Bsu LF"},
     {"System": "37°C RPA Isothermal", "Role": "ATP-driven strand invasion", "Partners": "UvsY + gp32 + Bsu LF"}, "", ""),

    ("uvsy", "T4 UvsY 重組輔助載入蛋白（RPA 核心 2/3）", "T4 UvsY Recombinase Loading Factor (RPA Core 2/3)",
     "協助 UvsX 重組酶置換掉引子上的 gp32 並穩定 UvsX–單股引子核蛋白絲，為 **37°C RPA 等溫擴增**不可或缺之第二核心輔助蛋白！",
     "Mediator protein loading UvsX recombinase onto gp32-coated primers—essential core factor 2/3 of 37°C RPA!",
     "搭配本庫 UvsX (BBa_J435367)、T4 gp32 (BBa_J435388) 與 Bsu LF (BBa_J435347) 建構 RPA 反應。",
     "Pair with UvsX (BBa_J435367), T4 gp32 (BBa_J435388), and Bsu LF (BBa_J435347) for RPA reactions.",
     {"所屬系統": "RPA 等溫擴增 (37°C)", "功能": "協助 UvsX 載入引子並穩定核蛋白絲", "必備搭檔": "UvsX + gp32 + Bsu LF"},
     {"System": "37°C RPA Isothermal", "Role": "Loads UvsX onto primers", "Partners": "UvsX + gp32 + Bsu LF"}, "", ""),

    ("gp32", "T4 gp32 單股 DNA 結合蛋白（RPA 核心 3/3）", "T4 gp32 Single-Stranded DNA Binding Protein (RPA 3/3)",
     "高親和力結合被置換開的單股 DNA 防止重新退火並保護引子不被降解，為 **37°C RPA 等溫擴增**第三核心蛋白，同時也能顯著提升長片段 PCR 與反轉錄產量！",
     "High-affinity ssDNA-binding protein stabilizing displaced DNA strands—core protein 3/3 of RPA and potent enhancer for RT and PCR.",
     "與 UvsX + UvsY + Bsu LF 組成 RPA 試劑，或直接添加於反轉錄/常規 PCR 減少引子二聚體。",
     "Combine with UvsX + UvsY + Bsu LF for RPA, or add to RT/PCR to boost yield and reduce primer dimers.",
     {"所屬系統": "RPA 等溫擴增 (37°C) / PCR 增效", "功能": "穩定單股 DNA 防止回火", "必備搭檔": "UvsX + UvsY + Bsu LF"},
     {"System": "37°C RPA / PCR Enhancer", "Role": "Stabilizes displaced ssDNA", "Partners": "UvsX + UvsY + Bsu LF"}, "", ""),

    ("g32", "T4 gp32 單股 DNA 結合蛋白（RPA 核心 3/3）", "T4 gp32 Single-Stranded DNA Binding Protein",
     "T4 噬菌體單股 DNA 結合蛋白（gp32）：穩定被打開之單股 DNA 防止重新配對，為 37°C RPA 等溫擴增核心蛋白與 PCR/反轉錄增效劑。",
     "T4 phage ssDNA-binding protein (gp32) stabilizing displaced ssDNA for RPA isothermal amplification and PCR/RT enhancement.",
     "與 UvsX、UvsY、Bsu LF 組合建構 RPA 反應，或作為反轉錄增效添加劑。",
     "Pair with UvsX, UvsY, and Bsu LF for RPA, or supplement into RT reactions.",
     {"所屬系統": "RPA 等溫擴增 / 反轉錄增效", "功能": "結合並保護單股 DNA"},
     {"System": "RPA / RT Enhancer", "Role": "Binds & stabilizes ssDNA"}, "", ""),

    ("gene 32", "T4 gp32 單股 DNA 結合蛋白（RPA 核心 3/3）", "T4 gp32 Single-Stranded DNA Binding Protein",
     "T4 噬菌體單股 DNA 結合蛋白（gp32）：穩定單股 DNA 防止回火，為 37°C RPA 核心蛋白與反轉錄/PCR 增效劑。",
     "T4 phage ssDNA-binding protein stabilizing ssDNA for 37°C RPA and RT/PCR yield enhancement.",
     "與 UvsX、UvsY、Bsu LF 組合建構 RPA 反應，或作為反轉錄增效劑。",
     "Pair with UvsX, UvsY, and Bsu LF for RPA, or add to RT/PCR.",
     {"所屬系統": "RPA 等溫擴增 / 反轉錄增效", "功能": "結合並保護單股 DNA"},
     {"System": "RPA / RT Enhancer", "Role": "Binds & stabilizes ssDNA"}, "", ""),

    ("etssb", "超耐熱單股 DNA 結合蛋白 (ETSSB)", "Extreme Thermostable SSB (ETSSB)",
     "於 95°C 仍維持穩定的超耐熱單股 DNA 結合蛋白：加入高 GC 含量或難擴增 PCR 反應中可有效解開模板二級結構、顯著提高 PCR 特異性與產量！",
     "Hyperthermostable ssDNA-binding protein active through 95°C PCR cycles—melts secondary structures to dramatically boost high-GC PCR yield and specificity.",
     "直接以微量（0.5–2 μg）加入困難 PCR、高溫 LAMP 或重組酶反應中提升擴增效率。",
     "Add directly to difficult/GC-rich PCR or isothermal reactions to eliminate secondary structure and boost yield.",
     {"耐熱性": "95°C 穩定不失活", "主要應用": "高 GC PCR 增效 / 降低非特異條帶"},
     {"Thermostability": "Active through 95°C", "Use": "High-GC PCR enhancer"}, "", ""),

    ("extreme thermostable", "超耐熱單股 DNA 結合蛋白 (ETSSB)", "Extreme Thermostable SSB (ETSSB)",
     "於 95°C 仍維持穩定的超耐熱單股 DNA 結合蛋白：加入高 GC 含量或難擴增 PCR 反應中可有效解開模板二級結構、顯著提高 PCR 特異性與產量！",
     "Hyperthermostable ssDNA-binding protein active through 95°C PCR cycles to boost high-GC PCR yield and specificity.",
     "直接加入困難 PCR 或等溫擴增反應中提升特異性與產率。",
     "Add to GC-rich PCR or isothermal reactions to boost yield and specificity.",
     {"耐熱性": "95°C 穩定不失活", "主要應用": "高 GC PCR 增效"},
     {"Thermostability": "Active through 95°C", "Use": "High-GC PCR enhancer"}, "", ""),

    ("pnk", "T4 多核苷酸激酶 (T4 PNK)", "T4 Polynucleotide Kinase (T4 PNK)",
     "催化 ATP 上之 γ-磷酸基轉移至 DNA/RNA 5'-OH 端（5' 磷酸化），使未修飾之化學合成寡核苷酸或 PCR 產物能順利被 T4 DNA Ligase 接合！",
     "Transfers the γ-phosphate of ATP to 5'-OH ends of DNA/RNA, enabling ligation of synthetic oligos and PCR products (e.g., KLD mutagenesis).",
     "用於寡核苷酸退火選殖（如 CRISPR gRNA 建構）與 PCR 平末端自連前之 5' 磷酸化（搭配含 ATP 之 T4 Ligase Buffer 即可同步作用）。",
     "Use for 5' phosphorylation of annealed oligos (e.g., CRISPR gRNA cloning) and PCR products in ATP-containing T4 ligase buffer.",
     {"催化反應": "5'-OH → 5'-PO₄ (需 ATP)", "最適溫度": "37°C", "應用": "gRNA 寡核苷酸選殖 / KLD 突變"},
     {"Reaction": "5'-OH → 5'-PO₄ (ATP)", "Opt. Temp": "37°C", "Use": "gRNA cloning / KLD"}, "", ""),

    ("polynucleotide kinase", "T4 多核苷酸激酶 (T4 PNK)", "T4 Polynucleotide Kinase (T4 PNK)",
     "催化 DNA/RNA 5'-OH 端磷酸化，使未帶 5' 磷酸之寡核苷酸或 PCR 產物得以進行 DNA 接合。",
     "Catalyzes 5' phosphorylation of DNA/RNA oligos and PCR amplicons for downstream ligation.",
     "用於 CRISPR gRNA 退火選殖、平末端 PCR 自連（KLD）與 5' 標記。",
     "Use for 5' phosphorylation in gRNA cloning and KLD site-directed mutagenesis.",
     {"催化反應": "5'-OH → 5'-PO₄ (需 ATP)", "最適溫度": "37°C"},
     {"Reaction": "5'-OH → 5'-PO₄ (ATP)", "Opt. Temp": "37°C"}, "", ""),

    ("cip", "小牛腸鹼性磷酸酶 (CIP)", "Calf Intestinal Alkaline Phosphatase (CIP)",
     "移除線性化載體 5' 端之磷酸基，徹底防止單一限制酶切開之載體發生「空載體自連（Self-ligation）」，大幅降低選殖假陽性背景！",
     "Removes 5' phosphate groups from linearized vectors to prevent empty-vector self-ligation and cut cloning background.",
     "單切位載體酵素切開後加入 CIP 於 37°C 作用 30 分鐘，純化後再與帶 5'-P 之插入片段接合。",
     "Treat single-cut vectors with CIP at 37°C for 30 min before cleanup and ligation with phosphorylated inserts.",
     {"催化反應": "移除 5'-PO₄ → 5'-OH", "最適溫度": "37°C", "應用": "防止載體自連 / 降低選殖背景"},
     {"Reaction": "5'-PO₄ → 5'-OH", "Opt. Temp": "37°C", "Use": "Prevents vector self-ligation"}, "", ""),

    ("rnaseinhibitor", "RNase 抑制蛋白（mRNA / IVT / 無細胞保護）", "Murine/Human RNase Inhibitor",
     "高親和力專一結合並抑制環境中無所不在的 RNase A/B/C，保護體外轉錄（IVT）mRNA、反轉錄樣本與無細胞（TX-TL）反應中的 RNA 不被降解！",
     "Tightly binds and inhibits contaminating RNase A/B/C to protect RNA during IVT, cDNA synthesis, RT-LAMP, and cell-free TX-TL.",
     "於所有涉及 RNA 的反應（IVT、RT-PCR、無細胞系統）中直接添加以維持 RNA 完整度。",
     "Supplement into all IVT, RT-PCR, and cell-free TX-TL reactions to safeguard RNA integrity.",
     {"保護目標": "抑制 RNase A / B / C", "主要應用": "IVT / RT-PCR / TX-TL 無細胞保護"},
     {"Target": "Inhibits RNase A / B / C", "Use": "IVT / RT / TX-TL RNA protection"}, "", ""),

    ("rnase a", "核糖核酸酶 A (RNase A)", "RNase A (RNA Removal in Miniprep)",
     "極端穩定之單股 RNA 內切酶（於嘧啶 C/U 之後切割），專用於質體抽取（Miniprep）與基因組 DNA 萃取時徹底清除汙染 RNA！",
     "Extremely stable ssRNA endonuclease cleaving after C/U residues—standard reagent for removing contaminating RNA during plasmid minipreps.",
     "配製質體抽取 Buffer P1（100 μg/mL RNase A）或直接加入 DNA 樣本中於 37°C 去除 RNA 雜訊。",
     "Add to plasmid miniprep resuspension buffer (P1) to eliminate RNA contamination cleanly.",
     {"受質": "單股 RNA (C/U 後切割)", "穩定性": "極耐高溫 (煮沸不失活)", "應用": "質體抽取去除 RNA"},
     {"Substrate": "ssRNA (after C/U)", "Stability": "Heat-resistant", "Use": "Miniprep RNA removal"},
     "⚠️ RNase A 極度耐高溫且極難清除，操作時務必與 RNA/IVT 實驗區及微量吸管嚴格隔離！",
     "⚠️ Extremely heat-stable and persistent—strictly isolate from RNA/IVT benches and pipettes!"),

    ("tthrnaseh", "Tth 耐熱核糖核酸酶 H (Tth RNase H)", "Thermostable Tth RNase H",
     "於 65°C 高溫專一水解 RNA:DNA 雜合雙股中之 RNA 股（保留單股 RNA 與 DNA 完整），用於高溫反轉錄後清除模板 RNA 與等溫核酸偵測。",
     "Thermostable RNase H (65°C) specifically hydrolyzing RNA in RNA:DNA hybrids while sparing ssRNA and DNA.",
     "用於 cDNA 合成後高溫移除互補 RNA 模板或等溫訊號放大檢測。",
     "Use at 65°C to clear RNA templates from RNA:DNA hybrids after RT or in isothermal assays.",
     {"最適溫度": "65°C (耐熱)", "受質": "僅切 RNA:DNA 雜合股中的 RNA"},
     {"Opt. Temp": "65°C (Thermostable)", "Substrate": "RNA in RNA:DNA hybrids only"}, "", ""),

    ("rnase h", "核糖核酸酶 H (RNase H)", "RNase H (RNA:DNA Hybrid Cleavage)",
     "專一降解 RNA:DNA 雜合雙股中之 RNA 股而不傷害單股 RNA 或 DNA，廣泛用於反轉錄後去除 RNA 模板、第二股 cDNA 合成與去除核糖體 RNA（rRNA Depletion）。",
     "Specifically digests the RNA strand in RNA:DNA hybrids while leaving ssRNA and DNA intact—key for second-strand cDNA synthesis and rRNA depletion.",
     "於 37°C 移除 cDNA 第一股上的 RNA 模板，或搭配 DNA Pol I 與 E. coli Ligase 進行第二股 cDNA 合成。",
     "Use at 37°C to digest RNA in RNA:DNA hybrids for second-strand cDNA synthesis or rRNA depletion.",
     {"最適溫度": "37°C", "受質": "僅切 RNA:DNA 雜合股中的 RNA", "應用": "第二股 cDNA / rRNA 去除"},
     {"Opt. Temp": "37°C", "Substrate": "RNA in RNA:DNA hybrids", "Use": "2nd-strand cDNA / rRNA depletion"}, "", ""),

    ("rnaseh", "大腸桿菌核糖核酸酶 H (Ec RNase H)", "E. coli RNase H",
     "專一水解 RNA:DNA 雜合雙股中之 RNA 股，為第二股 cDNA 合成與 rRNA 去除的標準工具酶。",
     "Specifically hydrolyzes RNA in RNA:DNA hybrids for second-strand cDNA synthesis and rRNA depletion.",
     "於 37°C 清除 cDNA 反應中之 RNA 模板。",
     "Use at 37°C to remove RNA templates from RNA:DNA hybrids.",
     {"最適溫度": "37°C", "受質": "RNA:DNA 雜合股中的 RNA"},
     {"Opt. Temp": "37°C", "Substrate": "RNA in RNA:DNA hybrids"}, "", ""),

    ("exonuclease iii", "大腸桿菌外切酶 III (Exo III)", "E. coli Exonuclease III (3'→5' Exo)",
     "從雙股 DNA 之平末端、5' 突出端或內部缺口沿 3'→5' 方向逐步切除單股（不切 3' 突出端 ≥4 nt），用於製作單向巢式缺失（Nested Deletions）與特定核酸感測訊號放大。",
     "3'→5' dsDNA exonuclease acting on blunt/5'-overhang/nicked DNA while sparing ≥4-nt 3' overhangs—used for nested deletions and Exo III signal amplification.",
     "於 37°C 製備單股 DNA 模板、巢式缺失突變庫或 Exo III 輔助核酸生物感測器。",
     "Use at 37°C for nested deletions, ssDNA template prep, or Exo III-assisted biosensors.",
     {"切割方向": "3'→5' 雙股 DNA 外切", "不切割": "≥4 nt 之 3' 突出端", "最適溫度": "37°C"},
     {"Direction": "3'→5' dsDNA exo", "Spares": "≥4-nt 3' overhangs", "Opt. Temp": "37°C"}, "", ""),

    ("udg", "尿嘧啶 DNA 糖基化酶 (UDG / UNG)", "Uracil-DNA Glycosylase (UDG)",
     "專一辨識並切除 DNA 中的尿嘧啶（dU）產生無鹼基位點：搭配 Endonuclease VIII 即組成無縫選殖 **USER Enzyme**，亦用於 PCR 交叉汙染防範（Carryover Prevention）！",
     "Excises uracil (dU) from DNA to create abasic sites: pairs with Endonuclease VIII to form USER seamless cloning enzyme, and prevents PCR carryover contamination.",
     "與本庫 Endonuclease VIII (BBa_J435054) 聯用即可自製 USER 選殖試劑（使用含 dU 引子進行無縫組裝）！",
     "Combine with Endonuclease VIII (BBa_J435054) to create DIY USER cloning mix for uracil-primer seamless assembly.",
     {"作用目標": "切除 DNA 中之尿嘧啶 (dU)", "主要應用": "USER 無縫選殖 / PCR 防汙染"},
     {"Target": "Excises dU from DNA", "Use": "USER cloning / Carryover prevention"}, "", ""),

    ("uracil dna", "尿嘧啶 DNA 糖基化酶 (UDG / UNG)", "Uracil-DNA Glycosylase (UDG)",
     "專一辨識並切除 DNA 中的尿嘧啶（dU）產生無鹼基位點：與 Endonuclease VIII 聯用即為 **USER 無縫選殖酵素**，亦用於 qPCR/PCR 防交叉汙染！",
     "Excises uracil (dU) from DNA: pairs with Endonuclease VIII for USER seamless cloning and prevents PCR carryover contamination.",
     "與 Endonuclease VIII (BBa_J435054) 共同用於 USER 無縫組裝，或於 PCR 前處理清除含 dUTP 之舊擴增產物。",
     "Pair with Endonuclease VIII (BBa_J435054) for USER seamless cloning or pre-treat PCR mixes to eliminate dU carryover.",
     {"作用目標": "切除 DNA 中之尿嘧啶 (dU)", "主要應用": "USER 無縫選殖 / PCR 防汙染"},
     {"Target": "Excises dU from DNA", "Use": "USER cloning / Carryover prevention"}, "", ""),

    ("endonuclease viii", "大腸桿菌內切酶 VIII（USER 選殖搭檔酶）", "E. coli Endonuclease VIII (USER Partner)",
     "雙功能 DNA 糖基化酶 / AP 裂解酶：專一於無鹼基位點（AP site）雙側切斷磷酸二酯鍵並釋放單鹼基缺口，與 **UDG (BBa_J435024)** 組合即為經典 **USER 無縫選殖酵素**！",
     "Bifunctional glycosylase/AP-lyase cleaving abasic sites cleanly—combines with UDG (BBa_J435024) to form the USER seamless cloning system!",
     "與 UDG 共同作用於含 dU 引子擴增之 PCR 片段，產生自訂長度 3' 黏性末端實現免限制酶無縫組裝。",
     "Pair with UDG on dU-primer PCR fragments to generate custom 3' overhangs for USER seamless cloning.",
     {"功能": "AP 位點裂解 / 受損嘧啶切除", "必備搭檔": "UDG (組成 USER 選殖酶)"},
     {"Function": "AP-lyase / damaged pyrimidine", "Partner": "UDG (forms USER enzyme)"}, "", ""),

    ("endonuclease iv", "大腸桿菌內切酶 IV (AP 內切酶)", "E. coli Endonuclease IV (AP Endonuclease)",
     "辨識無鹼基位點（AP site）並於 5' 端切開產生可延伸之 3'-OH，用於 DNA 鹼基切除修復（BER）重組反應與古 DNA/FFPE 樣本修復（PreCR）。",
     "AP endonuclease cleaving 5' to abasic sites to leave extendable 3'-OH ends for DNA repair mixes (PreCR) and BER assays.",
     "搭配 UDG、Fpg 與 DNA 聚合酶/連接酶修復受損 DNA 模板以提升困難檢體 PCR 成功率。",
     "Combine with UDG, Fpg, Pol, and ligase to repair damaged/FFPE DNA templates prior to PCR.",
     {"辨識目標": "無鹼基位點 (AP site)", "應用": "DNA 損傷修復 (PreCR) / BER"},
     {"Target": "Abasic (AP) sites", "Use": "DNA repair (PreCR) / BER"}, "", ""),

    ("fpg", "甲醯胺嘧啶 DNA 糖基化酶 (Fpg)", "Formamidopyrimidine DNA Glycosylase (Fpg)",
     "專一辨識並切除氧化損傷鹼基（如 8-oxoG），用於氧化 DNA 損傷定量、受損 DNA 修復混合液及彗星試驗。",
     "Excises oxidatively damaged purines (e.g., 8-oxoG) for oxidative damage assays and DNA repair mixes.",
     "用於 DNA 氧化損傷檢定或受損模板修復反應。",
     "Use for 8-oxoG oxidative damage assays or template repair cocktails.",
     {"作用目標": "氧化損傷嘌呤 (8-oxoG)", "應用": "DNA 氧化損傷偵測 / 修復"},
     {"Target": "Oxidized purines (8-oxoG)", "Use": "Oxidative damage assay / Repair"}, "", ""),

    ("formamidopyrimidine", "甲醯胺嘧啶 DNA 糖基化酶 (Fpg)", "Formamidopyrimidine DNA Glycosylase (Fpg)",
     "專一辨識並切除氧化損傷鹼基（如 8-oxoG），用於氧化 DNA 損傷定量與受損模板修復。",
     "Excises oxidatively damaged purines (8-oxoG) for oxidative damage assays and DNA repair.",
     "用於 DNA 氧化損傷檢定或受損模板修復反應。",
     "Use for 8-oxoG oxidative damage assays or template repair.",
     {"作用目標": "氧化損傷嘌呤 (8-oxoG)", "應用": "DNA 氧化損傷偵測 / 修復"},
     {"Target": "Oxidized purines (8-oxoG)", "Use": "Oxidative damage assay / Repair"}, "", ""),

    ("t4 pgd", "T4 嘧啶二聚體糖基化酶 (T4 Endonuclease V)", "T4 Pyrimidine Dimer Glycosylase (Endo V)",
     "專一辨識並切除紫外線（UV）照射造成之嘧啶二聚體損傷，用於 UV 損傷定量與 DNA 修復研究。",
     "Specifically recognizes and cleaves UV-induced cyclobutane pyrimidine dimers for UV damage assays and repair.",
     "用於偵測或修復經 UV 照射受損之 DNA 樣本。",
     "Use to detect or repair UV-damaged DNA samples.",
     {"作用目標": "UV 嘧啶二聚體", "應用": "UV 損傷偵測 / DNA 修復"},
     {"Target": "UV pyrimidine dimers", "Use": "UV damage assay / Repair"}, "", ""),

    ("bgt", "T4 β-葡萄糖基轉移酶 (T4-BGT)", "T4 β-Glucosyltransferase (T4-BGT)",
     "專一將葡萄糖基轉移至 DNA 中 5-羥甲基胞嘧啶（5-hmC）上形成 5-ghmC，阻斷特定限制酶切割，專用於表觀遺傳 5-hmC 定位分析！",
     "Specifically transfers glucose onto 5-hydroxymethylcytosine (5-hmC) to form 5-ghmC for epigenetic 5-hmC mapping and protection.",
     "搭配 UDP-glucose 標記基因組中的 5-hmC 位點以區分 5-mC 與 5-hmC 表觀修飾。",
     "Use with UDP-glucose to distinguish epigenetic 5-hmC from 5-mC in genomic DNA.",
     {"作用目標": "5-羥甲基胞嘧啶 (5-hmC)", "應用": "表觀遺傳 5-hmC 分析"},
     {"Target": "5-hydroxymethylcytosine (5-hmC)", "Use": "Epigenetic 5-hmC mapping"}, "", ""),

    ("glucosyltransferase", "T4 β-葡萄糖基轉移酶 (T4-BGT)", "T4 β-Glucosyltransferase (T4-BGT)",
     "專一將葡萄糖基轉移至 DNA 中 5-羥甲基胞嘧啶（5-hmC），用於表觀遺傳 5-hmC 區分與分析。",
     "Transfers glucose specifically to 5-hmC for epigenetic 5-hmC vs 5-mC discrimination.",
     "搭配 UDP-glucose 進行表觀遺傳 5-hmC 標記分析。",
     "Use with UDP-glucose for epigenetic 5-hmC analysis.",
     {"作用目標": "5-羥甲基胞嘧啶 (5-hmC)", "應用": "表觀遺傳 5-hmC 分析"},
     {"Target": "5-hmC", "Use": "Epigenetic 5-hmC mapping"}, "", ""),

    ("p45", "P45 / ArchaeMaxx dUTPase（古菌高保真 PCR 增效因子）", "P45 / ArchaeMaxx dUTPase (Archaeal PCR Enhancer)",
     "超耐熱 dUTP 焦磷酸酶：專門分解高溫 PCR 過程中由 dCTP 脫胺產生的毒物 dUTP（dUTP 會鎖死 KOD/Pfu/Pwo 等古菌聚合酶），加入後可大幅提升長片段高保真 PCR 產量！",
     "Thermostable dUTPase that eliminates dUTP generated by dCTP deamination during PCR—prevents dUTP poisoning of archaeal Pol B (KOD/Pfu/Pwo) to dramatically boost long PCR yield!",
     "搭配本庫 KOD (BBa_J435052)、Pwo (BBa_J435062) 或 OpenVent 進行 >5 kb 長片段 PCR 時加入，防止聚合酶停滯。",
     "Supplement into long (>5 kb) PCR reactions using archaeal KOD, Pwo, or OpenVent polymerases to prevent dUTP stalling.",
     {"催化反應": "分解 dUTP → dUMP + PPi", "搭檔酵素": "KOD / Pwo / OpenVent (古菌聚合酶)", "效果": "顯著提升長片段 PCR 產率"},
     {"Reaction": "Hydrolyzes dUTP → dUMP", "Partners": "KOD / Pwo / OpenVent", "Effect": "Boosts long-amplicon yield"}, "", ""),

    ("dnk", "果蠅廣譜去氧核苷激酶 (Dm-dNK)", "Drosophila Deoxynucleoside Kinase (Dm-dNK)",
     "罕見能同時磷酸化全部四種去氧核苷（dA、dC、dG、dT）與多種核苷類似物的高活性激酶，用於低成本酵素法 dNTP 合成與自殺基因前藥活化研究。",
     "Unusually broad-specificity kinase phosphorylating all four deoxynucleosides (dA, dC, dG, dT) and nucleoside analogs for DIY dNTP synthesis and prodrug activation.",
     "用於細胞外核苷酸再生系統、非天然核苷酸磷酸化與生醫前藥活化研究。",
     "Use for enzymatic dNTP biosynthesis, analog phosphorylation, and prodrug activation.",
     {"受質譜": "dA / dC / dG / dT 全廣譜", "來源": "Drosophila melanogaster"},
     {"Substrates": "Broad (dA, dC, dG, dT)", "Source": "Drosophila melanogaster"}, "", ""),
]

# =====================================================================
# 6. Proteases, Plastic Degradation & Specialized Functional Enzymes
# =====================================================================
OTHER_ENZ_RULES = [
    ("sumo_protease", "SUMO 蛋白酶 / Ulp1（零殘留精準切標籤）", "SUMO Protease / Ulp1 (Zero-Scar Tag Cleavage)",
     "辨識 SUMO 標籤完整三級結構並於雙甘胺酸（GG↓）尾端精準切割，使純化後的目標蛋白 N 端**零多餘胺基酸殘留**（優於需留 Gly/Ser 的 TEV）！",
     "Recognizes the folded SUMO tertiary structure and cleaves after the C-terminal GG↓ motif, leaving a 100% native N-terminus with ZERO extra scar residues!",
     "搭配含 SUMO 助溶標籤之融合蛋白使用，4°C 過夜或 30°C 1–2 小時即可完全切除標籤並保留目標蛋白原始 N 端。",
     "Cleave SUMO-tagged fusion proteins at 4°C overnight or 30°C for 1–2 h to release native, scar-free target protein.",
     {"辨識機制": "辨識 SUMO 完整三級結構", "N 端殘留": "零胺基酸殘留 (Native N-term)", "反應溫度": "4–30°C"},
     {"Recognition": "SUMO 3D tertiary fold", "N-Term Scar": "Zero (100% native)", "Temp": "4–30°C"}, "", ""),

    ("tev", "TEV 蛋白酶（高專一性純化標籤切除）", "TEV Protease (High-Specificity Tag Removal)",
     "菸草蝕紋病毒（TEV）半胱胺酸蛋白酶，高專一性辨識 7 胺基酸序列 ENLYFQ↓(G/S)，極少發生非特異性亂切，為自製重組酵素移除 His/MBP/GST 標籤首選！",
     "Highly specific Tobacco Etch Virus protease cleaving ENLYFQ↓(G/S) with minimal off-target proteolysis—standard tool for removing His/MBP/GST tags.",
     "搭配含 TEV 切位之融合蛋白（如本庫 E. coli/Yeast Toolkit 標籤模組）於 4°C 過夜切割；建議使用自帶 6×His 標籤之 TEV 以便二次過 Ni-NTA 反向純化去除蛋白酶！",
     "Digest TEV-site fusions at 4°C overnight; use His-tagged TEV to subtract both cleaved tag and protease via reverse Ni-NTA.",
     {"辨識切位": "ENLYFQ↓(G/S)", "反應溫度": "4–30°C (需含 DTT/β-ME)", "純化技巧": "可反向 Ni-NTA 去除蛋白酶"},
     {"Cleavage Site": "ENLYFQ↓(G/S)", "Temp": "4–30°C (needs DTT)", "Tip": "Reverse Ni-NTA removable"}, "", ""),

    ("tfcut2", "嗜熱放線菌 PET 降解角質酶 (TfCut2)", "Thermobifida fusca PET-Degrading Cutinase (TfCut2)",
     "源自嗜熱放線菌 Thermobifida fusca 之高耐熱 PET 塑膠水解角質酶（最適反應溫度 60–70°C，貼近 PET 玻璃轉化溫度 Tg），GEMS-Taiwan 2025 透過 MutCompute AI 設計系列點突變提升熱穩定與降解活性！",
     "Thermostable T. fusca cutinase operating at 60–70°C (near PET Tg) for efficient PET depolymerization; GEMS-Taiwan 2025 engineered MutCompute variants for enhanced activity.",
     "經 EcoRI / XhoI 選殖於 pET-28a(+) 在 BL21(DE3) 表現純化後，於 60–65°C 水解 PET 薄膜並可以本庫 TPA 感測系統（BBa_25YDEAL1 / BBa_25R563SV）定量降解產物！",
     "Cloned via EcoRI/XhoI into pET-28a(+) for BL21(DE3) expression; assay PET hydrolysis at 60–65°C and quantify TPA via BBa_25YDEAL1/BBa_25R563SV.",
     {"最適溫度": "60–70°C (貼近 PET Tg)", "催化反應": "PET 塑膠 → MHET / TPA + EG", "設計來源": "GEMS-Taiwan 2025 (MutCompute)"},
     {"Opt. Temp": "60–70°C (near PET Tg)", "Reaction": "PET → MHET / TPA + EG", "Source": "GEMS-Taiwan 2025"},
     "💡 PET 水解中間產物 MHET 會回饋抑制 TfCut2，建議搭配 MHETase / BHETase 或控制受質緩衝液 pH 8.0 以維持長效活性。",
     "💡 Intermediate MHET inhibits TfCut2; maintain pH ~8.0 or co-incubate with MHETase/BHETase to relieve product inhibition."),

    ("bhetase", "BHET 水解酶 (BHETase 1)", "BHET Hydrolase (BHETase 1)",
     "PET 塑膠降解路徑第二步專一水解酶：將 PETase 產生的中間產物 BHET 進一步水解為 MHET 與乙二醇（EG），有效解除 BHET 累積造成的產物抑制！",
     "Second-step PET depolymerization hydrolase converting intermediate BHET into MHET + ethylene glycol to relieve product inhibition on PETase.",
     "與 IsPETase (BBa_K2910000 / BBa_K2910003) 共同反應以加速 PET 塑膠完全降解為單體。",
     "Co-incubate with IsPETase (BBa_K2910000 / BBa_K2910003) to accelerate complete PET monomerization.",
     {"催化反應": "BHET → MHET + 乙二醇 (EG)", "協同搭檔": "IsPETase 變體"},
     {"Reaction": "BHET → MHET + EG", "Partner": "IsPETase variants"}, "", ""),

    ("petase", "大阪堺菌 PET 塑膠降解酶 (IsPETase)", "Ideonella sakaiensis PETase (IsPETase)",
     "源自塑膠分解菌 Ideonella sakaiensis 之溫和條件 PET 水解酶（含 W159H/S238F 與多點耐熱突變強化版），於 30–40°C 即能分解非晶態 PET 薄膜為 MHET 與 BHET。",
     "Ambient-temperature PET hydrolase from Ideonella sakaiensis (including enhanced W159H/S238F and thermostable multi-mutants) depolymerizing PET into MHET/BHET at 30–40°C.",
     "於大腸桿菌表現純化後於 30–40°C、pH 8–9 測試 PET 薄膜失重與 HPLC/TPA 產物生成；建議搭配 BHETase 1 (BBa_K3039005) 解除產物抑制。",
     "Assay PET depolymerization at 30–40°C (pH 8–9); pair with BHETase 1 (BBa_K3039005) to relieve intermediate inhibition.",
     {"最適溫度": "30–40°C (溫和條件)", "催化反應": "PET → MHET / BHET", "協同搭檔": "BHETase 1 (BBa_K3039005)"},
     {"Opt. Temp": "30–40°C (Ambient)", "Reaction": "PET → MHET / BHET", "Partner": "BHETase 1 (BBa_K3039005)"}, "", ""),

    ("bhbgla", "β-葡萄糖苷酶 (BhBglA，纖維素降解第 3 步)", "β-Glucosidase (BhBglA, Cellulase Step 3)",
     "GEMS-Taiwan 2025 纖維素生質轉化路徑第三步關鍵酵素：將纖維二糖（Cellobiose）水解為可直接發酵利用的單體葡萄糖，同時解除纖維二糖對外切纖維素酶的回饋抑制！",
     "Step-3 cellulolytic enzyme from GEMS-Taiwan 2025 hydrolyzing cellobiose into fermentable glucose while relieving feedback inhibition on cellobiohydrolases.",
     "經 EcoRI/XhoI 選殖於 pET-28a(+) 表現，與內切酶 BsEglS (BBa_K5117001) 及外切酶 CfCbhA (BBa_25XGLK8T) 組成三酶協同纖維素糖化雞尾酒！",
     "Express from pET-28a(+) (EcoRI/XhoI) and combine with BsEglS (BBa_K5117001) + CfCbhA (BBa_25XGLK8T) for complete cellulose-to-glucose saccharification.",
     {"催化反應": "纖維二糖 (Cellobiose) → 2 葡萄糖", "路徑位置": "纖維素降解第 3 步 (解除抑制)", "協同搭檔": "BsEglS + CfCbhA"},
     {"Reaction": "Cellobiose → 2 Glucose", "Pathway Step": "Step 3 (relieves inhibition)", "Partners": "BsEglS + CfCbhA"}, "", ""),

    ("bsegls", "內切 β-1,4-葡聚醣酶 (BsEglS，纖維素降解第 1 步)", "Endoglucanase (BsEglS, Cellulase Step 1)",
     "GEMS-Taiwan 2025 纖維素生質轉化第一步酵素（源自枯草桿菌）：隨機切斷纖維素長鏈內部的 β-1,4 糖苷鍵，產生大量新鏈末端供外切纖維素酶接力水解！",
     "Step-1 B. subtilis endoglucanase randomly cleaving internal β-1,4 bonds in cellulose to expose new chain ends for exoglucanases.",
     "經 EcoRI/XhoI 選殖於 pET-28a(+) 表現，搭配 CfCbhA (BBa_25XGLK8T) 與 BhBglA (BBa_K5117007) 實現完整纖維素分解。",
     "Express from pET-28a(+) (EcoRI/XhoI) alongside CfCbhA (BBa_25XGLK8T) and BhBglA (BBa_K5117007) for synergistic cellulose breakdown.",
     {"催化反應": "長鏈纖維素 → 寡醣與新鏈端", "路徑位置": "纖維素降解第 1 步 (內切)", "協同搭檔": "CfCbhA + BhBglA"},
     {"Reaction": "Cellulose → Oligosaccharides", "Pathway Step": "Step 1 (Endo-cleavage)", "Partners": "CfCbhA + BhBglA"}, "", ""),

    ("cfcbha", "外切纖維二糖水解酶 (CfCbhA，纖維素降解第 2 步)", "Exoglucanase / Cellobiohydrolase (CfCbhA, Step 2)",
     "GEMS-Taiwan 2025 纖維素生質轉化第二步酵素：從纖維素結晶鏈末端連續切下雙醣單位「纖維二糖（Cellobiose）」，是分解結晶纖維素的主力酵素。",
     "Step-2 exoglucanase processively releasing cellobiose dimers from cellulose chain ends to break down crystalline cellulose.",
     "經 EcoRI/XhoI 選殖於 pET-28a(+) 表現，搭配 BsEglS (第 1 步) 與 BhBglA (第 3 步) 避免纖維二糖累積抑制。",
     "Express from pET-28a(+) (EcoRI/XhoI) with BsEglS (Step 1) and BhBglA (Step 3) for full saccharification.",
     {"催化反應": "纖維素鏈端 → 纖維二糖 (Cellobiose)", "路徑位置": "纖維素降解第 2 步 (外切)", "協同搭檔": "BsEglS + BhBglA"},
     {"Reaction": "Cellulose ends → Cellobiose", "Pathway Step": "Step 2 (Exo-cleavage)", "Partners": "BsEglS + BhBglA"}, "", ""),

    ("gpp synthase", "牻牛兒基焦磷酸合成酶 (GPPS，單萜前驅物)", "GPP Synthase (Monoterpene Precursor)",
     "縮合 IPP 與 DMAPP 生成 C10 單萜前驅物 GPP（牻牛兒基焦磷酸），為合成檸檬烯（Limonene）、芳樟醇（Linalool）等高價值天然香料與生質燃料的關鍵上游酵素。",
     "Condenses IPP + DMAPP into C10 geranyl pyrophosphate (GPP), the universal precursor for monoterpenes like limonene and linalool.",
     "於酵母或大腸桿菌中與下游單萜合成酶（如 4S-limonene-synthase 或 S-linalool synthase）共表現以提升單萜產量。",
     "Co-express in yeast/E. coli with monoterpene synthases (4S-limonene or S-linalool synthase) to boost titer.",
     {"催化反應": "IPP + DMAPP → GPP (C10)", "代謝路徑": "單萜類生合成上游"},
     {"Reaction": "IPP + DMAPP → GPP (C10)", "Pathway": "Monoterpene biosynthesis"}, "", ""),

    ("fpp synthase", "法呢基焦磷酸合成酶 (FPPS，倍半萜前驅物)", "FPP Synthase (Sesquiterpene Precursor)",
     "催化生成 C15 倍半萜前驅物 FPP（法呢基焦磷酸），為青蒿素前驅物、角鯊烯與多種天然倍半萜香料生合成的樞紐酵素。",
     "Synthesizes C15 farnesyl pyrophosphate (FPP), the central hub for sesquiterpenes, artemisinin precursors, and squalene.",
     "於代謝工程菌株中與倍半萜環化酶共表現。",
     "Co-express with sesquiterpene synthases in engineered yeast/E. coli.",
     {"催化反應": "GPP + IPP → FPP (C15)", "代謝路徑": "倍半萜生合成上游"},
     {"Reaction": "GPP + IPP → FPP (C15)", "Pathway": "Sesquiterpene biosynthesis"}, "", ""),

    ("ggpp synthase", "牻牛兒基牻牛兒基焦磷酸合成酶 (GGPPS，二萜/類胡蘿蔔素)", "GGPP Synthase (Diterpene / Carotenoid Precursor)",
     "催化生成 C20 前驅物 GGPP，為紫杉醇前驅物、番茄紅素、β-胡蘿蔔素與蝦紅素等高價值類胡蘿蔔素生合成之關鍵限速酵素！",
     "Synthesizes C20 geranylgeranyl pyrophosphate (GGPP), the key rate-limiting precursor for diterpenes and carotenoids (lycopene, β-carotene, astaxanthin).",
     "過量表現以打通類胡蘿蔔素或二萜類代謝瓶頸。",
     "Overexpress to relieve precursor bottlenecks in carotenoid or diterpene pathways.",
     {"催化反應": "FPP + IPP → GGPP (C20)", "代謝路徑": "二萜與類胡蘿蔔素生合成"},
     {"Reaction": "FPP + IPP → GGPP (C20)", "Pathway": "Diterpene / Carotenoid"}, "", ""),

    ("limonene-synthase", "4S-檸檬烯合成酶 (單萜環化酶)", "4S-Limonene Synthase",
     "將 C10 前驅物 GPP 環化為具柑橘香氣之 4S-檸檬烯（Limonene），可作為天然香料、綠色溶劑或進一步經羥化酶轉化為薄荷醇/香芹醇。",
     "Cyclizes C10 GPP into citrus-scented 4S-limonene for fragrances, bio-solvents, or downstream hydroxylation to carveol/menthol.",
     "搭配本庫 GPP synthase (BBa_J435219) 與 limonene-3-hydroxylase (BBa_J435284) 建構酵母單萜合成路徑。",
     "Pair with GPP synthase (BBa_J435219) and limonene-3-hydroxylase (BBa_J435284) in yeast.",
     {"催化反應": "GPP → (4S)-Limonene", "代謝路徑": "單萜類生合成"},
     {"Reaction": "GPP → (4S)-Limonene", "Pathway": "Monoterpene biosynthesis"}, "", ""),

    ("limonene-3-hydroxylase", "檸檬烯-3-羥化酶 (細胞色素 P450)", "Limonene-3-Hydroxylase (CYP450)",
     "將 4S-檸檬烯專一羥基化為反式異胡椒醇 / 香芹醇前驅物，為薄荷油與單萜酮類生合成之核心 P450 氧化步驟。",
     "Cytochrome P450 hydroxylating 4S-limonene in the mint/carvone monoterpene tailoring pathway.",
     "於真核酵母內質網膜上與 4S-limonene-synthase 及 P450 還原酶共同表現。",
     "Express on yeast ER membranes with 4S-limonene synthase and a P450 reductase.",
     {"催化反應": "Limonene → 羥基化單萜醇", "酵素家族": "細胞色素 P450 單加氧酶"},
     {"Reaction": "Limonene hydroxylation", "Family": "Cytochrome P450"}, "", ""),

    ("carveol dehydrogenase", "香芹醇去氫酶 (Carveol Dehydrogenase)", "Carveol Dehydrogenase",
     "催化香芹醇（Carveol）氧化為具留蘭香風味之香芹酮（Carvone），完成檸檬烯→香芹醇→香芹酮三步香料生合成路徑。",
     "Oxidizes carveol into spearmint-flavored carvone, completing the limonene → carveol → carvone aroma pathway.",
     "與檸檬烯合成酶及羥化酶串聯於酵母中生產天然香芹酮。",
     "Chain downstream of limonene synthase and hydroxylase in yeast for carvone production.",
     {"催化反應": "Carveol → Carvone (香芹酮)", "代謝路徑": "單萜香料修飾"},
     {"Reaction": "Carveol → Carvone", "Pathway": "Monoterpene tailoring"}, "", ""),

    ("linalool synthase", "S-芳樟醇合成酶 (花香單萜)", "S-Linalool Synthase",
     "將 GPP 轉化為具薰衣草/花香之非環狀單萜 S-芳樟醇（Linalool），廣泛用於天然香精與化妝品生合成。",
     "Converts GPP into floral-scented acyclic monoterpene (S)-linalool for natural fragrance biosynthesis.",
     "搭配本庫 GPP synthase (BBa_J435219) 於釀酒酵母中表現生產芳樟醇。",
     "Co-express with GPP synthase (BBa_J435219) in S. cerevisiae.",
     {"催化反應": "GPP → (S)-Linalool (芳樟醇)", "代謝路徑": "單萜香料生合成"},
     {"Reaction": "GPP → (S)-Linalool", "Pathway": "Monoterpene fragrance"}, "", ""),

    ("kp_pdi1", "畢赤酵母雙硫鍵異構酶 (Kp-PDI1 助摺疊伴侶)", "Pichia Protein Disulfide Isomerase (Kp-PDI1)",
     "內質網關鍵分子伴侶：催化分泌蛋白正確形成雙硫鍵並修正錯誤配對，共表現可大幅提升酵母分泌抗體片段、酵素與含多組雙硫鍵蛋白的產量！",
     "Key ER chaperone catalyzing native disulfide bond formation and isomerization—co-expression dramatically boosts yeast secretion of disulfide-rich enzymes and antibodies.",
     "在畢赤酵母或釀酒酵母中與難分泌之雙硫鍵目標蛋白共表現，建議搭配 Kp-ERO1 (BBa_J434114) 協同氧化摺疊。",
     "Co-express in P. pastoris / S. cerevisiae with disulfide-rich secreted targets alongside Kp-ERO1 (BBa_J434114).",
     {"作用胞器": "酵母內質網 (ER)", "功能": "雙硫鍵正確配對與促摺疊", "協同搭檔": "Kp-ERO1 / Kp-Kar2p"},
     {"Organelle": "Yeast ER", "Function": "Disulfide bond folding", "Partners": "Kp-ERO1 / Kp-Kar2p"}, "", ""),

    ("kp_ero1", "畢赤酵母內質網氧化還原酶 (Kp-ERO1)", "Pichia ER Oxidoreductin (Kp-ERO1)",
     "負責將氧化態 PDI1 再生以維持內質網雙硫鍵形成循環，與 Kp-PDI1 共表現可顯著減輕高量分泌時之內質網氧化摺疊瓶頸。",
     "Re-oxidizes PDI1 to sustain the ER disulfide-bond relay; co-expression with Kp-PDI1 relieves secretion folding bottlenecks.",
     "與 Kp-PDI1 (BBa_J434117) 共同表現於高產量分泌酵母菌株。",
     "Co-express with Kp-PDI1 (BBa_J434117) in high-secretion yeast strains.",
     {"作用胞器": "酵母內質網 (ER)", "功能": "再生氧化態 PDI1", "協同搭檔": "Kp-PDI1 (BBa_J434117)"},
     {"Organelle": "Yeast ER", "Function": "Re-oxidizes PDI1", "Partner": "Kp-PDI1 (BBa_J434117)"}, "", ""),

    ("kp_kar2p", "畢赤酵母內質網 Hsp70 伴侶蛋白 (Kp-Kar2p / BiP)", "Pichia ER Hsp70 Chaperone (Kp-Kar2p / BiP)",
     "酵母內質網核心 Hsp70 伴侶蛋白（同源於人類 BiP），負責將新生多肽鏈拉入內質網腔並防止錯誤摺疊聚集，提升分泌產率。",
     "Major ER Hsp70 chaperone (BiP homolog) pulling nascent polypeptides into the ER lumen and preventing misfolded aggregation.",
     "於高分泌壓力酵母株中過量表現以提升難摺疊蛋白之胞外產量。",
     "Overexpress in yeast secretion strains to assist translocation and folding of difficult proteins.",
     {"作用胞器": "酵母內質網 (ER)", "功能": "Hsp70 伴侶促穿膜與防聚集"},
     {"Organelle": "Yeast ER", "Function": "Hsp70 translocation & folding"}, "", ""),

    ("kp_hac1p", "畢赤酵母未摺疊蛋白反應轉錄因子 (Kp-Hac1p)", "Pichia UPR Transcription Factor (Kp-Hac1p)",
     "預剪接活化態 UPR 主調控轉錄因子：一鍵全局上調內質網伴侶蛋白（PDI1/Kar2p）、脂膜擴張與分泌通道基因，是酵母分泌工程最強效的全局增產開關！",
     "Constitutively active UPR master transcription factor globally upregulating ER chaperones, ER membrane expansion, and secretory machinery for higher yield.",
     "單獨共表現即可全面強化酵母分泌工廠容量，注意使用中弱啟動子以免過度活化造成生長減緩。",
     "Co-express from a moderate promoter to globally expand yeast secretory capacity without growth penalty.",
     {"作用機制": "全局活化 UPR 分泌伴侶網路", "核心效果": "全面提升酵母胞外分泌容量"},
     {"Mechanism": "Global UPR activation", "Effect": "Expands secretory capacity"},
     "💡 建議以中弱啟動子表現 Hac1p，過度強表現可能引起內質網壓力反而降低菌體生長速率。",
     "💡 Express Hac1p from a moderate/weak promoter; excessive overexpression can slow yeast growth."),

    ("kp_rpp0", "畢赤酵母核糖體磷蛋白 P0 (Kp-RPP0)", "Pichia Ribosomal Stalk Protein (Kp-RPP0)",
     "60S 核糖體大次單元關鍵結構蛋白，過量表現可增強核糖體組裝效率與高負載條件下之蛋白質轉譯產率。",
     "60S ribosomal stalk protein whose co-expression can enhance translational capacity under high recombinant expression load.",
     "作為酵母高產量重組表現菌株的轉譯輔助因子共表現。",
     "Co-express as a translational helper in high-load yeast production strains.",
     {"作用機制": "增強 60S 核糖體轉譯產能", "適用宿主": "P. pastoris / S. cerevisiae"},
     {"Mechanism": "Boosts 60S translation load", "Host": "P. pastoris / S. cerevisiae"}, "", ""),

    ("bar", "草銨膦抗性酵素 (Bar / PAT)", "Phosphinothricin Acetyltransferase (Bar)",
     "乙醯化去毒除草劑草銨膦（Basta / Glufosinate），為植物轉殖與合成生物學最經典之除草劑抗性篩選標記基因。",
     "Acetylates and detoxifies herbicide phosphinothricin (Basta/glufosinate)—classic plant transformation selection marker.",
     "於植物轉殖載體中搭配組成型啟動子（如 pNOS / p35S）進行 Basta 篩選轉殖株。",
     "Express in plant transformation vectors for Basta/glufosinate selection.",
     {"催化反應": "乙醯化去毒草銨膦 (Basta)", "主要應用": "植物轉殖篩選標記"},
     {"Reaction": "Detoxifies Basta / glufosinate", "Use": "Plant selection marker"}, "", ""),

    ("hph", "潮黴素 B 磷酸轉移酶 (hph / HygR)", "Hygromycin B Phosphotransferase (hph)",
     "磷酸化失活廣譜抗生素潮黴素 B（Hygromycin B），可跨細菌、酵母、絲狀真菌、植物與哺乳動物細胞作為通用顯性抗性篩選標記！",
     "Phosphorylates and inactivates Hygromycin B—universal dominant selection marker functional across bacteria, yeast, fungi, plants, and mammalian cells.",
     "搭配宿主專屬啟動子使用於酵母（200–300 μg/mL）、植物或哺乳動物細胞抗性篩選。",
     "Pair with a host-appropriate promoter for Hygromycin B selection across yeast, plants, or mammalian cells.",
     {"催化反應": "磷酸化失活 Hygromycin B", "適用宿主": "細菌 / 酵母 / 植物 / 哺乳類通用"},
     {"Reaction": "Inactivates Hygromycin B", "Hosts": "Universal (prokaryote & eukaryote)"}, "", ""),
]


def _enrich_restriction_mtase(part):
    low = part["name"].lower()
    is_mtase = ("methyltransferase" in low) or low.startswith(("m.", "m1.", "m2.")) or ("eco31ia" in low) or ("eco31ib" in low)
    sp_zh = dict(part.get("specsZh") or {})
    sp_en = dict(part.get("specsEn") or {})

    for key, (name_zh, name_en, site, oh_type, mtase_pair, desc_zh) in RESTRICTION_CATALOG.items():
        if key in low:
            if is_mtase:
                sp_zh.update({"酵素類型": "保護性 DNA 甲基轉移酶", "保護辨識切位": site, "保護對象": name_zh})
                sp_en.update({"Enzyme Class": "Protective DNA Methyltransferase", "Protected Site": site, "Protects Against": name_en})
                part["summaryZh"] = f"專一甲基化保護 {site} 切位之甲基轉移酶（{part['name']}）：在大腸桿菌重組表現毒性限制酶 {name_zh} 前，必須先共同表現此甲基轉移酶以保護宿主基因組不被切碎！"
                part["summaryEn"] = f"Protective DNA methyltransferase ({part['name']}) methylating {site} to shield E. coli genomic DNA before expressing toxic restriction enzyme {name_en}."
                part["usageZh"] = f"先將此甲基轉移酶轉形並表現於宿主大腸桿菌中（完成染色體甲基化保護），再轉形對應的 {name_zh} 表現質體。"
                part["usageEn"] = f"Pre-transform and express this methyltransferase in the host strain before introducing the cognate {name_en} expression plasmid."
            else:
                sp_zh.update({"酵素類型": "限制性內切酶", "辨識與切割位點": site, "末端類型": oh_type, "必備保護配對": mtase_pair})
                sp_en.update({"Enzyme Class": "Restriction Endonuclease", "Recognition Site": site, "Overhang Type": oh_type, "Required MTase": mtase_pair})
                part["summaryZh"] = f"開放授權限制酶 {name_zh}（切位 {site}，{oh_type}）：{desc_zh}"
                part["summaryEn"] = f"Open-source restriction endonuclease {name_en} (cuts {site}, {oh_type}) for DIY molecular cloning and Golden Gate/BioBrick assembly."
                if key == "dpni":
                    part["usageZh"] = "表現時須使用 dam⁻ 菌株（如 JM110 / ER2925，染色體無 Dam 甲基化故不會自切）；純化後用於 37°C 切碎 PCR 殘留之親代質體模板。"
                    part["usageEn"] = "Express in a dam⁻ E. coli strain (e.g., JM110/ER2925) so host DNA is unmethylated; use purified DpnI to digest methylated parental templates after PCR."
                    part["caveatZh"] = "⚠️ 切勿將 DpnI 表現質體轉形至一般 dam⁺ 菌株（如 DH5α / BL21），否則會直接切碎宿主染色體導致死亡！務必改用 dam⁻ 菌株。"
                    part["caveatEn"] = "⚠️ Never express DpnI in standard dam+ hosts (DH5α/BL21)—it will shred host chromosomes! Must use a dam⁻ host."
                else:
                    part["usageZh"] = f"表現前須先於宿主菌共表現對應甲基轉移酶（{mtase_pair}）保護染色體；純化後可用於 37°C 專一性 DNA 切割。"
                    part["usageEn"] = f"Pre-protect the E. coli host with cognate methyltransferase ({mtase_pair}) before expressing {name_en} for 37°C DNA digestion."
                    part["caveatZh"] = f"⚠️ 毒性限制酶警告：直接單獨表現會切碎宿主基因組致死！務必先共表現 {mtase_pair} 完成甲基化保護。"
                    part["caveatEn"] = f"⚠️ Toxic restriction enzyme: pre-express {mtase_pair} in the host strain to methylate and protect chromosomal DNA."
            part["specsZh"], part["specsEn"] = sp_zh, sp_en
            return True
    return False


def apply_enzyme_enrichment(part):
    """Apply differentiated enzyme descriptions, specs, usage, and caveats."""
    # Never overwrite curated SBOL composite/fusion entries (e.g. lambda red operon, GEMS 2026 fusion cassettes)
    if part.get("composition"):
        return False
    sub = part.get("subcategory")
    low = part["name"].lower()

    if sub == "enz_restriction_mtase":
        return _enrich_restriction_mtase(part)

    rule_sets = {
        "enz_dna_pol": DNA_POL_RULES,
        "enz_rna_pol_rt": RNA_POL_RULES,
        "enz_ligase_recomb": LIGASE_RULES,
        "enz_nuclease_mod": NUC_MOD_RULES,
        "enz_protease": OTHER_ENZ_RULES,
        "enz_plastic": OTHER_ENZ_RULES,
        "enz_other": OTHER_ENZ_RULES,
    }
    rules = rule_sets.get(sub)
    if not rules:
        return False

    for kw, t_zh, t_en, s_zh, s_en, u_zh, u_en, sp_zh, sp_en, c_zh, c_en in rules:
        if kw in low:
            cur_sp_zh = dict(part.get("specsZh") or {})
            cur_sp_en = dict(part.get("specsEn") or {})
            cur_sp_zh.update(sp_zh)
            cur_sp_en.update(sp_en)
            part["summaryZh"] = f"{t_zh}（{part['name']}）：{s_zh}"
            part["summaryEn"] = f"{t_en} ({part['name']}): {s_en}"
            part["usageZh"] = u_zh
            part["usageEn"] = u_en
            part["specsZh"] = cur_sp_zh
            part["specsEn"] = cur_sp_en
            if c_zh:
                part["caveatZh"] = c_zh
                part["caveatEn"] = c_en
            return True
    return False
