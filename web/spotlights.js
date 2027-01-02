// Interactive Mechanism Spotlight & SVG Diagram Engine (Bilingual ZH / EN)
(function () {
  const TAXA_SVG_RE = /\b(Escherichia coli|Bacillus subtilis|Bacillus halodurans|Bacillus thuringiensis|Saccharomyces cerevisiae|Pichia pastoris|Komagataella phaffii|Pseudomonas aeruginosa|Pseudomonas putida|Ideonella sakaiensis|Thermobifida fusca|Streptococcus pyogenes|Leptotrichia wadei|Agrobacterium tumefaciens|Vibrio fischeri|Photinus pyralis|Photorhabdus luminescens|Renilla reniformis|Gaussia princeps|Aequorea victoria|Acropora fragilis|Acropora millepora|Anemonia sulcata|Anemonia majano|Stylophora pistillata|Arabidopsis thaliana|Nicotiana benthamiana|Aspergillus niger|Bradyrhizobium japonicum|Cellulomonas fimi|Clostridium thermocellum|Drosophila melanogaster|Echinophyllia echinata|Entacmaea quadricolor|Geobacillus stearothermophilus|Montipora efflorescens|Montipora millepora|Pyrococcus furiosus|Pyrococcus woesei|Rhizobium leguminosarum|Thermococcus kodakarensis|Thermococcus litoralis|Thermus aquaticus|Thermus thermophilus|[EBSKPACLNTVWIGMRH]\.\s+(?:coli|subtilis|amyloliquefaciens|cereus|japonicum|megaterium|cerevisiae|aureus|coelicolor|pyogenes|pastoris|aeruginosa|fluorescens|putida|phaffii|naganishii|tumefaciens|glutamicum|cruciata|fermentati|lactis|wadei|benthamiana|fusca|kodakarensis|litoralis|thermophilus|cholerae|fischeri|vulnificus|ciferrii|sakaiensis|thaliana|victoria|reniformis|princeps|pyralis|furiosus|aquaticus|sapiens|stearothermophilus)|Agrobacterium|Arabidopsis|Pichia|Pseudomonas|Bacillus|Escherichia|Drosophila|Aspergillus|Kluyveromyces|Lactococcus|Pyrococcus|Staphylococcus|Sulfolobus|Thermococcus|Cupriavidus|Renilla|Gaussia)\b/g;

  function italicizeTaxaSvg(svgInner) {
    return String(svgInner || "").replace(/(<text\b[^>]*>)([\s\S]*?)(<\/text>)/g, (_, open, body, close) => {
      if (body.includes("<tspan")) return open + body + close;
      return open + body.replace(TAXA_SVG_RE, '<tspan font-style="italic">$1</tspan>') + close;
    });
  }

  function svgWrap(inner, viewBox = "0 0 640 165") {
    return `<svg class="mech-svg" viewBox="${viewBox}" xmlns="http://www.w3.org/2000/svg">${italicizeTaxaSvg(inner)}</svg>`;
  }

  function compSeq(seq) {
    const map = { A: "T", T: "A", C: "G", G: "C", a: "t", t: "a", c: "g", g: "c" };
    return String(seq || "").split("").map((ch) => map[ch] || ch).join("");
  }

  // Draw a true double-stranded DNA fragment with staggered 5' protruding sticky ends!
  // Left end: top strand protrudes 5'-oh5; bottom strand is recessed.
  // Right end: top strand is recessed; bottom strand protrudes comp(oh3)-5'.
  function drawStickyFragment(x, y, bodyW, ohW, oh5, oh3, label, fill, separated) {
    const oh5c = compSeq(oh5);
    const oh3c = compSeq(oh3);
    const h = 36;
    const mid = y + h / 2;
    const xBody = x + ohW;
    const xEnd = xBody + bodyW;
    const xRight = xEnd + ohW;
    const lblSize = bodyW < 54 ? 8.5 : 10.5;
    const ohSize = ohW < 34 ? 8.5 : 9.5;

    if (separated) {
      // Stepped/notched dsDNA polygon showing authentic 5' 4-bp sticky overhangs
      return `
        <g>
          <!-- Double-stranded body -->
          <rect x="${xBody}" y="${y}" width="${bodyW}" height="${h}" rx="3" fill="${fill}" />
          <!-- Top strand protruding 5' sticky end (left) -->
          <path d="M ${x} ${y + 3} L ${xBody + 2} ${y + 3} L ${xBody + 2} ${mid - 2} L ${x} ${mid - 2} Z" fill="#1e293b" stroke="#38bdf8" stroke-width="1" />
          <text x="${x + ohW / 2}" y="${y + 13}" fill="#38bdf8" font-size="${ohSize}" font-weight="700" font-family="ui-monospace,monospace" text-anchor="middle">${oh5}</text>
          <!-- Bottom strand protruding 5' sticky end (right, complementary to oh3) -->
          <path d="M ${xEnd - 2} ${mid + 2} L ${xRight} ${mid + 2} L ${xRight} ${y + h - 3} L ${xEnd - 2} ${y + h - 3} Z" fill="#1e293b" stroke="#f59e0b" stroke-width="1" />
          <text x="${xEnd + ohW / 2}" y="${y + h - 6}" fill="#fbbf24" font-size="${ohSize}" font-weight="700" font-family="ui-monospace,monospace" text-anchor="middle">${oh3c}</text>
          <!-- Top & bottom strand lines -->
          <line x1="${x}" y1="${y + 2}" x2="${xEnd}" y2="${y + 2}" stroke="#38bdf8" stroke-width="2" />
          <line x1="${xBody}" y1="${y + h - 2}" x2="${xRight}" y2="${y + h - 2}" stroke="#fbbf24" stroke-width="2" />
          <!-- Part label -->
          <text x="${xBody + bodyW / 2}" y="${mid + 4}" fill="#fff" font-size="${lblSize}" font-weight="700" text-anchor="middle">${label}</text>
        </g>
      `;
    }
    // Annealed / Ligated dsDNA junction state
    return `
      <g>
        <!-- Left 4-bp base-paired junction -->
        <rect x="${x}" y="${y}" width="${ohW}" height="${h}" fill="#0f172a" stroke="#334155" stroke-width="1" />
        <text x="${x + ohW / 2}" y="${y + 12}" fill="#38bdf8" font-size="${ohSize}" font-weight="700" font-family="ui-monospace,monospace" text-anchor="middle">${oh5}</text>
        <text x="${x + ohW / 2}" y="${mid + 2.5}" fill="#64748b" font-size="7" text-anchor="middle">||||</text>
        <text x="${x + ohW / 2}" y="${y + h - 4}" fill="#fbbf24" font-size="${ohSize}" font-weight="700" font-family="ui-monospace,monospace" text-anchor="middle">${oh5c}</text>
        <!-- Part body -->
        <rect x="${xBody}" y="${y}" width="${bodyW}" height="${h}" fill="${fill}" />
        <text x="${xBody + bodyW / 2}" y="${mid + 4}" fill="#fff" font-size="${lblSize}" font-weight="700" text-anchor="middle">${label}</text>
      </g>
    `;
  }

  // Reusable interactive OFF / ON Inducible Switch SVG
  function buildInducibleSVG(opts, isOn, lang) {
    const zh = lang === "zh";
    const {
      regName, promName, inducerName, mode = "repressor", accent = "#8b5cf6",
    } = opts;
    const isAct = mode === "activator";

    const stateLabel = isOn
      ? (zh ? `ON：加入 ${inducerName} → 啟動轉錄` : `ON: + ${inducerName} → Transcription Active`)
      : (zh ? `OFF：無 ${inducerName} → 轉錄關閉` : `OFF: No ${inducerName} → Transcription Blocked`);

    const regX = isAct
      ? (isOn ? 180 : 120)
      : (isOn ? 250 : 250);
    const regY = isAct
      ? (isOn ? 74 : 26)
      : (isOn ? 26 : 78);

    const mrnaOpacity = isOn ? "1" : "0.15";
    const rnapX = isOn ? 410 : 175;
    const indVis = isOn ? "1" : "0";

    return svgWrap(`
      <rect x="8" y="8" width="624" height="149" rx="12" fill="var(--svg-bg)" stroke="var(--border)" />
      <text x="24" y="30" fill="${isOn ? "#10b981" : "#f43f5e"}" font-size="12.5" font-weight="700">${stateLabel}</text>

      <!-- DNA backbone -->
      <line x1="36" y1="108" x2="604" y2="108" stroke="var(--svg-dna)" stroke-width="5" stroke-linecap="round" />

      <!-- Promoter & Operator -->
      <rect x="130" y="96" width="88" height="24" rx="5" fill="#0ea5e9" />
      <text x="174" y="112" fill="#fff" font-size="11" font-weight="700" text-anchor="middle">${promName}</text>

      <rect x="224" y="96" width="54" height="24" rx="5" fill="${accent}" opacity="0.85" />
      <text x="251" y="112" fill="#fff" font-size="10.5" font-weight="700" text-anchor="middle">${isAct ? "UAS/Site" : "Operator"}</text>

      <!-- Target Gene -->
      <rect x="310" y="94" width="195" height="28" rx="6" fill="${isOn ? "#10b981" : "#64748b"}" />
      <text x="407" y="112" fill="#fff" font-size="11.5" font-weight="700" text-anchor="middle">${zh ? "目標基因 (GOI / Reporter)" : "Target Gene (GOI / Reporter)"}</text>

      <!-- Terminator -->
      <rect x="518" y="97" width="46" height="22" rx="4" fill="#f59e0b" />
      <text x="541" y="112" fill="#fff" font-size="10" font-weight="700" text-anchor="middle">Term</text>

      <!-- Regulator Protein -->
      <g transform="translate(${regX}, ${regY})">
        <rect x="-38" y="-14" width="76" height="28" rx="14" fill="${accent}" stroke="#fff" stroke-width="1.5" />
        <text x="0" y="4" fill="#fff" font-size="11" font-weight="700" text-anchor="middle">${regName}</text>
        <!-- Inducer ligand bound -->
        <g opacity="${indVis}">
          <circle cx="34" cy="-10" r="8" fill="#f59e0b" stroke="#fff" stroke-width="1.5" />
          <text x="34" y="-6.5" fill="#fff" font-size="9" font-weight="700" text-anchor="middle">✦</text>
        </g>
      </g>

      <!-- RNAP -->
      <g transform="translate(${rnapX}, 78)">
        <ellipse cx="0" cy="0" rx="26" ry="14" fill="#0284c7" stroke="#fff" stroke-width="1.5" />
        <text x="0" y="4" fill="#fff" font-size="10" font-weight="700" text-anchor="middle">RNAP</text>
      </g>

      <!-- mRNA wave when ON -->
      <g opacity="${mrnaOpacity}">
        <path d="M 436 74 Q 456 54, 476 74 T 516 74 T 556 74" fill="none" stroke="#10b981" stroke-width="3" stroke-linecap="round" />
        <text x="498" y="54" fill="#10b981" font-size="11" font-weight="700" text-anchor="middle">mRNA → Protein</text>
      </g>

      <!-- Bottom caption -->
      <text x="24" y="144" fill="var(--text-subtle)" font-size="11">
        ${isOn
          ? (isAct
              ? (zh ? `誘導分子 ${inducerName} 與 ${regName} 結合並招募 RNAP 啟動高強度轉錄。` : `${inducerName} binds ${regName}, recruiting RNAP to activate transcription.`)
              : (zh ? `${inducerName} 結合 ${regName} 引發構型改變，使其自操作子脫離，RNAP 順利轉錄。` : `${inducerName} triggers conformational release of ${regName} from the operator, freeing RNAP.`))
          : (isAct
              ? (zh ? `缺乏 ${inducerName} 時，${regName} 無法活化啟動子（或形成抑制性 DNA 環）。` : `Without ${inducerName}, ${regName} cannot recruit RNAP (or forms a repressing DNA loop).`)
              : (zh ? `缺乏 ${inducerName} 時，${regName} 緊密結合於操作子 (Operator) 阻擋 RNAP 前進。` : `Without ${inducerName}, ${regName} tightly occupies the operator, sterically blocking RNAP.`))}
      </text>
    `);
  }

  // Reusable Cloning Overhang Interactive SVG (authentic staggered 5' sticky ends!)
  function buildCloningSVG(subId, step, lang) {
    const zh = lang === "zh";
    const cut = step === 1;
    const configs = {
      jump: {
        enz: "JUMP / MoClo · BsaI (L0→L1)",
        col: "#6366f1",
        frags: [
          { oh5: "GGAG", oh3: "TACT", lbl: "Promoter", c: "#0ea5e9" },
          { oh5: "TACT", oh3: "AATG", lbl: "RBS", c: "#8b5cf6" },
          { oh5: "AATG", oh3: "GCTT", lbl: "CDS", c: "#10b981" },
          { oh5: "GCTT", oh3: "CGCT", lbl: "Term", c: "#f59e0b" },
        ],
      },
      oyc: {
        enz: "Open Yeast (OYC) · BsaI",
        col: "#8b5cf6",
        frags: [
          { oh5: "GGAG", oh3: "AATG", lbl: "Yeast Prom", c: "#6366f1" },
          { oh5: "AATG", oh3: "GCTT", lbl: "CDS / Tag", c: "#10b981" },
          { oh5: "GCTT", oh3: "CGCT", lbl: "Yeast Term", c: "#f59e0b" },
        ],
      },
      ecoli_toolkit: {
        enz: "E. coli Toolkit · BsaI (AF_lacZ pDest)",
        col: "#0ea5e9",
        frags: [
          { oh5: "GGAG", oh3: "TACT", lbl: "Prom", c: "#0ea5e9" },
          { oh5: "TACT", oh3: "CCAT", lbl: "RiboJ/BCD", c: "#8b5cf6" },
          { oh5: "CCAT", oh3: "AATG", lbl: "N-Tags", c: "#ec4899" },
          { oh5: "AATG", oh3: "AGGT", lbl: "CDS", c: "#10b981" },
          { oh5: "AGGT", oh3: "CGCT", lbl: "Term", c: "#f59e0b" },
        ],
      },
      loop_plant: {
        enz: "Loop Assembly · BsaI (4-bp) ↔ SapI (3-bp)",
        col: "#10b981",
        frags: [
          { oh5: "ATG", oh3: "GCA", lbl: "pOdd1 (TU1)", c: "#6366f1" },
          { oh5: "GCA", oh3: "TAC", lbl: "pOdd2 (TU2)", c: "#0ea5e9" },
          { oh5: "TAC", oh3: "CAG", lbl: "pOdd3 (TU3)", c: "#10b981" },
          { oh5: "CAG", oh3: "GGT", lbl: "pOdd4 (TU4)", c: "#f59e0b" },
        ],
      },
      mammalian_asimov: {
        enz: "Asimov Mammalian · Type IIS",
        col: "#ec4899",
        frags: [
          { oh5: "GCTT", oh3: "CAAC", lbl: "Prom", c: "#ec4899" },
          { oh5: "CAAC", oh3: "GCAA", lbl: "5'UTR", c: "#8b5cf6" },
          { oh5: "GCAA", oh3: "CCCA", lbl: "Kozak-CDS", c: "#10b981" },
          { oh5: "CCCA", oh3: "TACA", lbl: "3'UTR-pA", c: "#f59e0b" },
        ],
      },
      stk: {
        enz: "SubtiToolKit (STK / EcoFlex) · BsaI",
        col: "#f97316",
        frags: [
          { oh5: "AGAG", oh3: "ACAT", lbl: "0A Prom", c: "#f97316" },
          { oh5: "ACAT", oh3: "TATG", lbl: "0B RBS", c: "#8b5cf6" },
          { oh5: "TATG", oh3: "GACA", lbl: "0C CDS", c: "#10b981" },
          { oh5: "GACA", oh3: "ACGG", lbl: "0D Term", c: "#0ea5e9" },
        ],
      },
      integration_biobrick: {
        enz: "BioBrick RFC 10 (EcoRI/XbaI/SpeI/PstI) & pOSIP",
        col: "#f59e0b",
        frags: [
          { oh5: "AATT", oh3: "CTAG", lbl: "Part 1 (SpeI)", c: "#0ea5e9" },
          { oh5: "CTAG", oh3: "TGCA", lbl: "Part 2 (XbaI)", c: "#10b981" },
        ],
      },
    };
    const cfg = configs[subId] || configs.jump;
    const n = cfg.frags.length;
    const ohW = n >= 5 ? 30 : 36;
    const gap = cut ? (n >= 5 ? 6 : 10) : 0;
    const totalW = 590;
    const bodyW = cut
      ? Math.floor((totalW - n * (2 * ohW) - (n - 1) * gap) / n)
      : Math.floor((totalW - (n + 1) * ohW) / n);

    let x = 24;
    const y = 66;
    let blocks = "";
    cfg.frags.forEach((f, idx) => {
      blocks += drawStickyFragment(x, y, bodyW, ohW, f.oh5, f.oh3, f.lbl, f.c, cut);
      if (cut) {
        x += bodyW + 2 * ohW + gap;
      } else {
        x += bodyW + ohW;
        if (idx === n - 1) {
          const oh3c = compSeq(f.oh3);
          blocks += `
            <rect x="${x}" y="${y}" width="${ohW}" height="36" fill="#0f172a" stroke="#334155" stroke-width="1" />
            <text x="${x + ohW / 2}" y="${y + 12}" fill="#38bdf8" font-size="9" font-weight="700" font-family="ui-monospace,monospace" text-anchor="middle">${f.oh3}</text>
            <text x="${x + ohW / 2}" y="${y + 20.5}" fill="#64748b" font-size="7" text-anchor="middle">||||</text>
            <text x="${x + ohW / 2}" y="${y + 32}" fill="#fbbf24" font-size="9" font-weight="700" font-family="ui-monospace,monospace" text-anchor="middle">${oh3c}</text>
          `;
        }
      }
    });

    return svgWrap(`
      <rect x="8" y="8" width="624" height="149" rx="12" fill="var(--svg-bg)" stroke="var(--border)" />
      <text x="24" y="30" fill="${cfg.col}" font-size="12.5" font-weight="700">${cfg.enz} — ${cut ? (zh ? "步驟 1：切出錯位 5' 單股黏性末端 (Sticky Ends)" : "Step 1: Staggered 5' Single-Stranded Sticky Ends") : (zh ? "步驟 2：互補黏性末端如拼圖般精準配對並由 T4 連接酶封合" : "Step 2: Complementary Sticky Ends Anneal & Ligate Seamlessly")}</text>
      <text x="24" y="54" fill="#38bdf8" font-size="9.5" font-family="ui-monospace,monospace">5' → Top strand (藍色突出端)</text>
      <text x="220" y="54" fill="#fbbf24" font-size="9.5" font-family="ui-monospace,monospace">3' ← Bottom strand (黃色互補突出端)</text>
      ${blocks}
      <text x="24" y="142" fill="var(--text-subtle)" font-size="11">${cut ? (zh ? "每個元件左右兩側皆露出 4-bp（SapI 為 3-bp）單股突出黏性末端，僅能與唯一互補序列配對。" : "Each part exposes staggered 4-bp (3-bp for SapI) ssDNA overhangs that only anneal to their exact complement.") : (zh ? "互補鹼基形成氫鍵 (||||) 後由 T4 DNA Ligase 封合磷酸二酯鍵，無限制酶位點殘留。" : "Complementary bases anneal via H-bonds (||||) and T4 DNA Ligase seals the backbone with zero residual cut sites.")}</text>
    `);
  }

  // Spotlight definitions for ALL subcategories
  const SPOTLIGHTS = {
    // 1. Cloning
    gga_home: {
      title_zh: "Golden Gate Assembly (GGA) 單管無縫組裝原理",
      title_en: "Golden Gate Assembly (GGA) Principle",
      text_zh: "iGEM Distribution Kit 中絕大多數元件皆採用 Golden Gate Assembly：利用 Type IIS 限制酶（如 BsaI、BsmBI、SapI、BpiI）辨識非對稱序列並於辨識位「外部」切割，產生可自訂的 4-bp（SapI 為 3-bp）黏性末端。於同一反應管內交替進行 37°C 切割與 16°C T4 連接：錯誤自連會保留限制酶位點而被重新切開，唯獨正確組裝產物會完全消除限制酶位點，達成不可逆、高效率、零疤痕 (scarless) 多片段一步組裝！",
      text_en: "Most parts in the iGEM Distribution Kit use Golden Gate Assembly: Type IIS restriction enzymes (BsaI, BsmBI, SapI, BpiI) bind asymmetric sites and cut OUTSIDE them to expose custom 4-bp (3-bp for SapI) overhangs. Cycling 37°C digestion and 16°C T4 ligation in one pot re-cuts original/empty plasmids while correct assemblies lose all recognition sites—driving irreversible, high-efficiency, scarless multi-part assembly!",
      toggles: [
        { zh: "步驟 1：Type IIS 酶外部切割", en: "Step 1: Type IIS Offset Cut" },
        { zh: "步驟 2：單管熱循環 (37°C ↔ 16°C)", en: "Step 2: One-Pot Cycling" },
        { zh: "步驟 3：正確組裝 (辨識位消失・不可逆)", en: "Step 3: Site-Free Product" },
      ],
      stepNotes: [
        {
          title_zh: "Type IIS 非對稱外部切割（BsaI / BsmBI / SapI）",
          title_en: "Type IIS Asymmetric Offset Cleavage (BsaI / BsmBI / SapI)",
          desc_zh: "與傳統 EcoRI 在辨識序列內部切割不同，BsaI 辨識 5'-GGTCTC(N)₁↓ 並於外側錯位切出可自訂的 4-bp 黏性末端（SapI 為 3-bp），辨識位本身隨質體骨架被切棄。",
          desc_en: "Unlike classic EcoRI which cuts inside its palindrome, BsaI binds 5'-GGTCTC(N)₁↓ and cuts outside to expose programmable 4-bp sticky ends (3-bp for SapI) while discarding the recognition site.",
        },
        {
          title_zh: "37°C 切割 ↔ 16°C 連接單管熱循環（熱力學棘輪）",
          title_en: "37°C Digest ↔ 16°C Ligation One-Pot Ratchet",
          desc_zh: "空載體或原始元件若自連，會重新形成完整 BsaI 辨識位而在下一個 37°C 循環立即被切開；唯有依 4-bp 語法精準配對的正確產物不再含辨識位，隨循環數不可逆累積。",
          desc_en: "Self-ligated empty backbones recreate intact BsaI sites and get re-cut at 37°C; only correctly ordered assemblies eliminate the sites and accumulate irreversibly across 30 cycles.",
        },
        {
          title_zh: "L0 → L1 → L2 三重篩選階層（免跑膠純化・正確率 >95%）",
          title_en: "L0 → L1 → L2 Triple Selection (Gel-Free, >95% Accuracy)",
          desc_zh: "每往上一層同步切換「限制酶 (BsaI ↔ BsmBI) + 抗生素抗性 (Cam/Amp → Kan → Spec) + 視覺負篩選 Dropout (sfGFP/RFP/LacZα 消失)」，不需膠體電泳回收即可一步組裝多基因迴路。",
          desc_en: "Each tier swaps enzyme (BsaI ↔ BsmBI), antibiotic (Cam/Amp → Kan → Spec), and visual dropout (loss of sfGFP/RFP/LacZα), achieving >95% accuracy without gel extraction.",
        },
      ],
      tip_zh: "組裝前務必確認插入片段內部無相同 Type IIS 切位（需先 Domestication 靜默突變移除），且不同 MoClo 系統的 4-bp Overhang 語法切勿直接混拼（詳見下方比較表與警示卡）。",
      tip_en: "Ensure internal Type IIS sites are domesticated (removed by silent mutation) before assembly, and never mix incompatible MoClo 4-bp overhang grammars directly (see warning cards below).",
      renderSvg: (s, lang) => {
        const zh = lang === "zh";
        if (s === 0) {
          // Authentic staggered Type IIS BsaI cleavage diagram!
          return svgWrap(`
            <rect x="8" y="8" width="624" height="149" rx="12" fill="var(--svg-bg)" stroke="var(--border)" />
            <text x="24" y="29" fill="#6366f1" font-size="12.5" font-weight="700">${zh ? "BsaI 辨識 5'-GGTCTC(N)₁↓-3'，在辨識位外側錯位切割，露出 4-bp 單股黏性末端" : "BsaI recognizes 5'-GGTCTC(N)₁↓-3' and makes a staggered offset cut, exposing 4-bp ssDNA sticky ends"}</text>

            <!-- Left discarded BsaI donor end (top recessed, bottom protruding CCTC) -->
            <rect x="26" y="60" width="84" height="44" rx="4" fill="#ef4444" opacity="0.22" stroke="#ef4444" />
            <text x="68" y="76" fill="#ef4444" font-size="10.5" font-weight="700" font-family="ui-monospace,monospace" text-anchor="middle">5'-GGTCTCN</text>
            <text x="68" y="96" fill="#ef4444" font-size="10.5" font-weight="700" font-family="ui-monospace,monospace" text-anchor="middle">3'-CCAGAGN</text>
            <rect x="110" y="83" width="44" height="20" fill="#1e293b" stroke="#ef4444" stroke-dasharray="3 2" />
            <text x="132" y="97" fill="#fca5a5" font-size="10" font-weight="700" font-family="ui-monospace,monospace" text-anchor="middle">CCTC</text>

            <!-- Staggered scissor cut line (left) -->
            <path d="M 118 52 L 118 78 L 160 78 L 160 112" fill="none" stroke="#ef4444" stroke-width="2" stroke-dasharray="4 3" />
            <text x="138" y="51" fill="#ef4444" font-size="12" font-weight="700" text-anchor="middle">✂ BsaI</text>

            <!-- Excised Level 0 Part with authentic staggered 5' 4-bp sticky ends -->
            ${drawStickyFragment(168, 64, 212, 46, "GGAG", "TACT", "Level 0 Part (e.g. Promoter)", "#0ea5e9", true)}

            <!-- Staggered scissor cut line (right) -->
            <path d="M 432 52 L 432 78 L 474 78 L 474 112" fill="none" stroke="#ef4444" stroke-width="2" stroke-dasharray="4 3" />
            <text x="454" y="51" fill="#ef4444" font-size="12" font-weight="700" text-anchor="middle">✂ BsaI</text>

            <!-- Right discarded BsaI donor end (top protruding TACT, bottom recessed) -->
            <rect x="480" y="61" width="44" height="20" fill="#1e293b" stroke="#ef4444" stroke-dasharray="3 2" />
            <text x="502" y="75" fill="#fca5a5" font-size="10" font-weight="700" font-family="ui-monospace,monospace" text-anchor="middle">TACT</text>
            <rect x="524" y="60" width="88" height="44" rx="4" fill="#ef4444" opacity="0.22" stroke="#ef4444" />
            <text x="568" y="76" fill="#ef4444" font-size="10.5" font-weight="700" font-family="ui-monospace,monospace" text-anchor="middle">NGAGACC-3'</text>
            <text x="568" y="96" fill="#ef4444" font-size="10.5" font-weight="700" font-family="ui-monospace,monospace" text-anchor="middle">NCTCTGG-5'</text>

            <text x="24" y="138" fill="var(--text-subtle)" font-size="11">${zh ? "錯位切割（虛線路徑）使元件左側上股突出 5'-GGAG、右側下股突出 3'-ATGA，紅色 BsaI 辨識位則隨骨架被切棄。" : "Staggered cleavage (dashed path) leaves a 5'-GGAG top overhang on the left and 3'-ATGA bottom overhang on the right while discarding BsaI sites."}</text>
          `);
        }
        if (s === 1) {
          // Complementary sticky ends annealing via H-bonds during 37°C <-> 16°C cycling!
          return svgWrap(`
            <rect x="8" y="8" width="624" height="149" rx="12" fill="var(--svg-bg)" stroke="var(--border)" />
            <text x="24" y="29" fill="#0ea5e9" font-size="12.5" font-weight="700">${zh ? "單管熱循環 (37°C 切割 ↔ 16°C T4 連接)：互補 4-bp 黏性末端精準配對" : "One-Pot Cycling (37°C Digest ↔ 16°C T4 Ligation): Complementary 4-bp Sticky Ends Anneal"}</text>

            <!-- Left fragment (Promoter ending with bottom ATGA) -->
            <rect x="34" y="64" width="150" height="36" rx="4" fill="#0ea5e9" />
            <text x="109" y="86" fill="#fff" font-size="11.5" font-weight="700" text-anchor="middle">Promoter (dsDNA)</text>
            <rect x="184" y="84" width="52" height="16" fill="#1e293b" stroke="#fbbf24" />
            <text x="210" y="96" fill="#fbbf24" font-size="10.5" font-weight="700" font-family="ui-monospace,monospace" text-anchor="middle">ATGA</text>

            <!-- Hydrogen bond pairing zone -->
            <text x="246" y="79" fill="#10b981" font-size="10" font-weight="700" text-anchor="middle">⇄</text>

            <!-- Right fragment (RBS starting with top TACT) -->
            <rect x="256" y="64" width="52" height="16" fill="#1e293b" stroke="#38bdf8" />
            <text x="282" y="76" fill="#38bdf8" font-size="10.5" font-weight="700" font-family="ui-monospace,monospace" text-anchor="middle">TACT</text>
            <rect x="308" y="64" width="130" height="36" rx="4" fill="#8b5cf6" />
            <text x="373" y="86" fill="#fff" font-size="11.5" font-weight="700" text-anchor="middle">RBS (dsDNA)</text>

            <!-- Cycling badge on right -->
            <rect x="462" y="54" width="150" height="58" rx="10" fill="#10b981" opacity="0.16" stroke="#10b981" stroke-width="1.8" />
            <text x="537" y="74" fill="#059669" font-size="11.5" font-weight="700" text-anchor="middle">37°C BsaI ⇄ 16°C T4</text>
            <text x="537" y="92" fill="var(--text)" font-size="10.5" text-anchor="middle">${zh ? "30 循環 → 60°C 去活" : "30 cycles → 60°C"}</text>
            <text x="537" y="106" fill="#059669" font-size="10" font-weight="700" text-anchor="middle">TACT |||| ATGA</text>

            <text x="24" y="138" fill="var(--text-subtle)" font-size="11">${zh ? "Promoter 下股突出的 3'-ATGA 僅能與 RBS 上股突出的 5'-TACT 互補配對，T4 連接酶隨即封合磷酸二酯鍵。" : "The 3'-ATGA overhang on Promoter pairs exclusively with 5'-TACT on RBS, sealed permanently by T4 DNA Ligase."}</text>
          `);
        }
        // Step 3: Complete scarless base-paired dsDNA TU
        return buildCloningSVG("jump", 0, lang);
      },
    },
    jump: {
      title_zh: "JUMP (Joint Universal Modular Plasmids) 作用原理",
      title_en: "How JUMP Modular Cloning Works",
      text_zh: "JUMP 結合 SEVA 標準載體架構與 Type IIS Golden Gate 語法。Level 0 元件先以 BsaI 依固定 4-bp 黏性末端 (GGAG–TACT–AATG–GCTT–CGCT) 組裝入 Level 1 位置載體 (1A–1E)；再以 BsmBI 將多個轉錄單元串聯至 Level 2 載體，且可隨時抽換複製起點與抗性。",
      text_en: "JUMP combines SEVA vector modularity with Type IIS Golden Gate syntax. Level 0 parts assemble into positional Level 1 vectors (1A–1E) via BsaI, then combine into multi-TU Level 2 plasmids via BsmBI with swappable origins and markers.",
      toggles: [{ zh: "步驟 1：BsaI 切割露末端", en: "Step 1: BsaI Digest" }, { zh: "步驟 2：無縫定向連接", en: "Step 2: Scarless Ligation" }],
      renderSvg: (s, lang) => buildCloningSVG("jump", s === 0 ? 1 : 0, lang),
    },
    oyc: {
      title_zh: "Open Yeast Collection (OYC) 酵母模組化組裝原理",
      title_en: "Open Yeast Collection (OYC) Assembly Principle",
      text_zh: "真核酵母不需原核 RBS，因此 OYC 語法由 Promoter (GGAG–AATG) 直接銜接起始密碼子 ATG 與 CDS (AATG–GCTT)，並與酵母複製起點 (2μ 高拷貝 / CEN6 單拷貝)、營養缺陷型標記 (URA3/LEU2/HIS3) 或同源整合臂一步組裝。",
      text_en: "Because eukaryotic yeast lacks prokaryotic RBSs, OYC links Promoter (GGAG–AATG) directly to the start codon and CDS (AATG–GCTT), assembling alongside yeast origins (2μ / CEN6), auxotrophic markers, or chromosomal integration arms.",
      toggles: [{ zh: "步驟 1：元件切出末端", en: "Step 1: Expose Overhangs" }, { zh: "步驟 2：酵母載體組裝", en: "Step 2: Yeast TU Assembly" }],
      renderSvg: (s, lang) => buildCloningSVG("oyc", s === 0 ? 1 : 0, lang),
    },
    ecoli_toolkit: {
      title_zh: "E. coli 蛋白表現工具組：Intein 自切割純化與無層析標籤原理",
      title_en: "E. coli Protein Expression: Intein Self-Cleavage & Non-Chromatographic Tags",
      text_zh: "本工具組將表現卡匣細分為 A–B–N1–N2–N3–C–D–E–F 語法，不僅可自由拼接 RiboJ、pelB、SUMO/His 與 TEV 切位，更收錄 SaltS / ThiolS 自切割內含肽 (Intein) 與低成本非層析標籤 (CBD / CipA / R5)，實現免昂貴蛋白酶與免 Ni-NTA 管柱的高純度蛋白純化！",
      text_en: "Subdividing overhangs (A–B–N1–N2–N3–C–D–E–F) enables mixing RiboJ, pelB, SUMO/His, TEV sites, SaltS/ThiolS self-cleaving inteins, and low-cost non-chromatographic tags (CBD/CipA/R5) for protease-free, resin-free purification.",
      toggles: [
        { zh: "步驟 1：Intein 親和結合與洗滌", en: "Step 1: Intein Resin Binding" },
        { zh: "步驟 2：DTT/鹽度觸發自切割釋放", en: "Step 2: Triggered Self-Cleavage" },
        { zh: "步驟 3：非層析標籤 & 原核/酵母分泌對比", en: "Step 3: Low-Cost Tags & Secretion" },
      ],
      stepNotes: [
        {
          title_zh: "Intein 純化 Step 1：融合蛋白專一結合於親和基質並洗去雜蛋白",
          title_en: "Intein Purification Step 1: Affinity Capture & Host Protein Wash",
          desc_zh: "將「親和標籤（如 CBD 纖維素結合域或 His6）— Intein（SaltS / ThiolS）— 目標蛋白」融合表現。細胞裂解液流經管柱或纖維素微粒時，融合蛋白專一結合，宿主雜蛋白直接被緩衝液洗除。",
          desc_en: "Fuse [Affinity Tag (CBD/His6) — Intein (SaltS/ThiolS) — Target]. Upon loading lysate onto resin or cellulose, the fusion captures selectively while E. coli host proteins wash away.",
        },
        {
          title_zh: "Intein 純化 Step 2：加入 DTT 或改變鹽度/pH 觸發自切割，流洗無標籤天然蛋白",
          title_en: "Intein Purification Step 2: DTT / Salt Shift Triggers Self-Cleavage",
          desc_zh: "加入 40 mM DTT（ThiolS）或調整鹽度/pH（SaltS），Intein 發生 N→S 醯基轉移自我切斷胜肽鍵：目標蛋白以「零外加蛋白酶、零殘留標籤」的天然形式直接流出，親和標籤與 Intein 留在基質上！",
          desc_en: "Adding 40 mM DTT (ThiolS) or shifting salt/pH (SaltS) triggers intein self-cleavage: pure, tag-free native target elutes directly while the tag + intein remain bound—zero protease cost!",
        },
        {
          title_zh: "低成本非層析標籤（CBD/CipA/R5）與跨物種雙硫鍵分泌環境",
          title_en: "Low-Cost Non-Chromatographic Tags & Periplasmic vs. ER Secretion",
          desc_zh: "CBD 僅需廉價微晶纖維素即可純化；CipA 形成自組裝蛋白包涵體離心即可回收；R5 矽化胜肽可將酵素原位固定於二氧化矽奈米粒。若目標蛋白含雙硫鍵，原核需以 pelB/DsbA 導向氧化型周質空間（或去 OmpT 蛋白酶菌株），真核酵母則以 preOst1-proMFα 搭配 PDI1/ERO1/KAR2/HAC1 伴侶共表現。",
          desc_en: "CBD purifies on cheap cellulose; CipA forms centrifugable self-assembling particles; R5 immobilizes enzymes on silica. For disulfide-rich proteins, route to E. coli oxidizing periplasm (pelB/DsbA) or yeast ER (preOst1-proMFα + PDI1/ERO1/KAR2).",
        },
      ],
      tip_zh: "設計要訣：若需進行多段標籤拼接，請使用 E. coli Expression Toolkit 專屬細分末端（CCAT / GTCA / TCCA / AGGT / CGGC），切勿與標準 JUMP 4-bp 末端混用。",
      tip_en: "Design Tip: Multi-tag fusions rely on extended overhangs (CCAT/GTCA/TCCA/AGGT/CGGC) specific to the E. coli Expression Toolkit—do not mix directly with standard JUMP overhangs.",
      renderSvg: (s, lang) => {
        const zh = lang === "zh";
        if (s === 0) {
          return svgWrap(`
            <rect x="8" y="8" width="624" height="149" rx="12" fill="var(--svg-bg)" stroke="var(--border)" />
            <text x="24" y="29" fill="#0ea5e9" font-size="12.5" font-weight="700">${zh ? "Intein 自切割純化 Step 1：融合蛋白結合親和基質，宿主雜蛋白流出" : "Intein Purification Step 1: Fusion Binds Affinity Matrix, Host Proteins Wash Out"}</text>
            <rect x="34" y="54" width="110" height="66" rx="12" fill="#334155" stroke="#64748b" stroke-width="2" />
            <text x="89" y="84" fill="#e2e8f0" font-size="11" font-weight="700" text-anchor="middle">${zh ? "親和基質" : "Affinity Resin"}</text>
            <text x="89" y="101" fill="#94a3b8" font-size="9.5" text-anchor="middle">Cellulose / Ni-NTA</text>
            <rect x="148" y="68" width="90" height="38" rx="7" fill="#6366f1" />
            <text x="193" y="91" fill="#fff" font-size="11" font-weight="700" text-anchor="middle">CBD / His6</text>
            <rect x="242" y="68" width="110" height="38" rx="7" fill="#f59e0b" />
            <text x="297" y="91" fill="#fff" font-size="11" font-weight="700" text-anchor="middle">SaltS / ThiolS</text>
            <rect x="356" y="68" width="136" height="38" rx="7" fill="#10b981" />
            <text x="424" y="91" fill="#fff" font-size="11" font-weight="700" text-anchor="middle">${zh ? "目標蛋白 (POI)" : "Target POI"}</text>
            <circle cx="545" cy="70" r="10" fill="#94a3b8" opacity="0.6" />
            <circle cx="572" cy="92" r="12" fill="#94a3b8" opacity="0.5" />
            <text x="558" y="122" fill="var(--text-subtle)" font-size="10" text-anchor="middle">${zh ? "雜蛋白洗除 →" : "Wash away →"}</text>
            <text x="24" y="143" fill="var(--text-subtle)" font-size="11">${zh ? "融合蛋白透過 N 端親和標籤穩固固定於管柱，無需額外添加昂貴蛋白酶。" : "Fusion protein anchors cleanly to resin via N-terminal affinity tag before cleavage."}</text>
          `);
        }
        if (s === 1) {
          return svgWrap(`
            <rect x="8" y="8" width="624" height="149" rx="12" fill="var(--svg-bg)" stroke="var(--border)" />
            <text x="24" y="29" fill="#10b981" font-size="12.5" font-weight="700">${zh ? "Intein 自切割純化 Step 2：加入 DTT / 鹽度變化 → 自我切斷釋放無標籤天然蛋白" : "Intein Purification Step 2: DTT / Salt Shift → Self-Cleavage Elutes Tag-Free Native POI"}</text>
            <rect x="34" y="54" width="110" height="66" rx="12" fill="#334155" stroke="#64748b" stroke-width="2" />
            <text x="89" y="88" fill="#e2e8f0" font-size="11" font-weight="700" text-anchor="middle">${zh ? "留於基質上" : "Stays on Resin"}</text>
            <rect x="148" y="68" width="84" height="38" rx="7" fill="#6366f1" opacity="0.7" />
            <text x="190" y="91" fill="#fff" font-size="10.5" font-weight="700" text-anchor="middle">CBD/His6</text>
            <rect x="236" y="68" width="96" height="38" rx="7" fill="#f59e0b" opacity="0.75" />
            <text x="284" y="91" fill="#fff" font-size="10.5" font-weight="700" text-anchor="middle">Intein</text>
            <text x="366" y="74" fill="#ef4444" font-size="11" font-weight="700" text-anchor="middle">+DTT / Salt</text>
            <text x="366" y="96" fill="#ef4444" font-size="22" font-weight="700" text-anchor="middle">✂</text>
            <rect x="408" y="64" width="186" height="46" rx="10" fill="#10b981" stroke="#34d399" stroke-width="2" />
            <text x="501" y="86" fill="#fff" font-size="11.5" font-weight="700" text-anchor="middle">${zh ? "高純度天然目標蛋白" : "Pure Tag-Free POI"}</text>
            <text x="501" y="102" fill="#d1fae5" font-size="9.5" text-anchor="middle">${zh ? "免 TEV 蛋白酶・零疤痕流洗" : "Zero Protease · Scarless Elution"}</text>
            <text x="24" y="143" fill="var(--text-subtle)" font-size="11">${zh ? "一步管柱上自切割即獲得無標籤蛋白，大幅降低放大生產純化成本。" : "On-column self-cleavage yields tag-free protein in one step, slashing purification cost."}</text>
          `);
        }
        return svgWrap(`
          <rect x="8" y="8" width="624" height="149" rx="12" fill="var(--svg-bg)" stroke="var(--border)" />
          <text x="24" y="29" fill="#8b5cf6" font-size="12.5" font-weight="700">${zh ? "低成本非層析純化標籤（左）與雙硫鍵蛋白分泌路徑選擇（右）" : "Low-Cost Non-Chromatographic Tags (Left) & Disulfide Secretion Routes (Right)"}</text>
          <rect x="24" y="46" width="286" height="84" rx="10" fill="var(--surface-2)" stroke="var(--border)" />
          <text x="36" y="66" fill="#6366f1" font-size="11.5" font-weight="700">${zh ? "🏷 三大免管柱低成本標籤" : "🏷 3 Resin-Free Low-Cost Tags"}</text>
          <text x="36" y="85" fill="var(--text)" font-size="10.5">• CBD: ${zh ? "結合廉價微晶纖維素（免 Ni-NTA）" : "Binds cheap cellulose (no Ni-NTA)"}</text>
          <text x="36" y="102" fill="var(--text)" font-size="10.5">• CipA: ${zh ? "自組裝顆粒，低速離心直接沉澱純化" : "Self-assembling particles, spin-down"}</text>
          <text x="36" y="119" fill="var(--text)" font-size="10.5">• R5: ${zh ? "誘導二氧化矽沉澱，一步原位固定化" : "Silica biomineralization immobilization"}</text>
          <rect x="326" y="46" width="290" height="84" rx="10" fill="var(--surface-2)" stroke="var(--border)" />
          <text x="338" y="66" fill="#0ea5e9" font-size="11.5" font-weight="700">${zh ? "📤 含雙硫鍵蛋白分泌環境對比" : "📤 Oxidizing Secretion Pathways"}</text>
          <text x="338" y="85" fill="var(--text)" font-size="10.5">• E. coli: ${zh ? "pelB / DsbA → 氧化型周質空間 (S-S)" : "pelB/DsbA → Oxidizing periplasm"}</text>
          <text x="338" y="102" fill="var(--text)" font-size="10.5">• Yeast: ${zh ? "preOst1-proMFα → 內質網分泌" : "preOst1-proMFα → ER secretion"}</text>
          <text x="338" y="119" fill="#059669" font-size="10.5" font-weight="700">+ ${zh ? "共表現 PDI1 / ERO1 / KAR2 顯著提昇產率" : "Co-express PDI1/ERO1/KAR2 to boost yield"}</text>
        `);
      },
    },
    loop_plant: {
      title_zh: "Loop Assembly (uLoop) 遞迴無限層級與植物轉殖原理",
      title_en: "Loop Assembly (uLoop) Recursive Architecture & Plant Vectors",
      text_zh: "uLoop 僅需兩種 Type IIS 酵素（BsaI 與 SapI）交替使用，即可在 Odd (pOdd1–4) 與 Even (pEven1–4) 載體間無限遞迴擴充多基因迴路（4 → 16 → 64 基因）；搭配 pTi 農桿菌載體即可直接轉殖植物。",
      text_en: "uLoop alternates just two Type IIS enzymes—BsaI (Odd levels) and SapI (Even levels)—for unbounded recursive multi-gene assembly (4 → 16 → 64 TUs), directly compatible with Agrobacterium pTi plant transformation.",
      toggles: [{ zh: "遞迴組裝流程", en: "Recursive Flow" }, { zh: "組裝完成態", en: "Assembled State" }],
      renderSvg: (s, lang) => buildCloningSVG("loop_plant", s === 0 ? 1 : 0, lang),
    },
    mammalian_asimov: {
      title_zh: "Asimov 哺乳類模組化選殖：uORF 轉譯衰減與 IRES vs. 2A 共表現原理",
      title_en: "Asimov Mammalian MoClo: uORF Attenuation & IRES vs. 2A Co-Expression",
      text_zh: "哺乳動物細胞不具備原核 RBS，而是依靠 5'-cap 掃描至 Kozak 起始序列轉譯。Asimov 系統除了以獨立語法（GCTT–CAAC–GCAA–CCCA–GAGT–TACA）組裝 Promoter、5'UTR、Kozak-CDS、3'UTR 與 polyA 外，更提供 uORF 精準調降轉譯倍率，以及 IRES / 2A 胜肽實現單一 mRNA 多蛋白共表現。",
      text_en: "Mammalian cells scan from the 5'-cap to Kozak sequences instead of using RBSs. Asimov MoClo uses a dedicated grammar (GCTT–CAAC–GCAA–CCCA–GAGT–TACA) plus uORFs for graded translation attenuation and IRES/2A elements for polycistronic co-expression.",
      toggles: [
        { zh: "機制 1：uORF 轉譯衰減 (100% vs ~10%)", en: "1: uORF Translation Attenuation" },
        { zh: "機制 2：IRES vs. 2A 核糖體跳躍共表現", en: "2: IRES vs. 2A Ribosome Skipping" },
      ],
      stepNotes: [
        {
          title_zh: "上游開放閱讀框 (uORF)：在不改啟動子下精準調降蛋白質表現量",
          title_en: "Upstream ORFs (uORFs): Precision Translation Attenuation",
          desc_zh: "核糖體自 5'-cap 向 3' 掃描時，若在 5' UTR 插入 1–4 個短 uORF，多數核糖體會在 uORF 提前起始並解離，僅少數能「漏讀 (Leaky Scanning)」或重新起始到達主基因 Kozak-ATG，藉此將表現量由 100% 精準壓低至 ~10%，有效避免毒性蛋白過表現！",
          desc_en: "Scanning 40S ribosomes intercept short uORFs placed in the 5' UTR and dissociate before reaching the main Kozak-ATG. Stacking 4× uORFs reproducibly attenuates protein output from 100% down to ~10% without altering transcription.",
        },
        {
          title_zh: "單一啟動子共表現雙蛋白：IRES（不對稱）vs. P2A/T2A（等莫耳 1:1）",
          title_en: "Polycistronic Co-Expression: IRES vs. P2A/T2A Ribosome Skipping",
          desc_zh: "IRES（內部核糖體進入位點，~500 bp）可獨立招募核糖體，但下游蛋白表現量通常僅上游的 20–50%；2A 自切割胜肽（P2A / T2A，僅 ~60 bp）則在 Gly–Pro 處引發「核糖體跳躍 (Ribosome Skipping)」，不需蛋白酶即可產生近 1:1 等莫耳的兩個獨立蛋白（上游 C 端會保留短 2A 尾）。",
          desc_en: "IRES (~500 bp) recruits ribosomes independently but typically yields 20–50% lower downstream expression; 2A peptides (P2A/T2A, ~60 bp) trigger co-translational ribosome skipping at Gly–Pro for near 1:1 stoichiometric co-expression.",
        },
      ],
      tip_zh: "語法警告：Asimov 哺乳類系統使用專屬 4-bp Overhang（GCTT–CAAC–GCAA–CCCA–GAGT–TACA），與原核/酵母標準 GGAG–CGCT 完全不相容，請勿跨系統混拼！",
      tip_en: "Grammar Warning: Asimov uses mammalian-specific overhangs (GCTT–CAAC–GCAA–CCCA–GAGT–TACA) incompatible with prokaryotic/yeast GGAG–CGCT standards.",
      renderSvg: (s, lang) => {
        const zh = lang === "zh";
        if (s === 0) {
          return svgWrap(`
            <rect x="8" y="8" width="624" height="149" rx="12" fill="var(--svg-bg)" stroke="var(--border)" />
            <text x="24" y="28" fill="#6366f1" font-size="12" font-weight="700">${zh ? "真核 5'-cap 掃描轉譯：無 uORF（100% 全速）vs. 4× uORF 攔截（~10% 精準衰減）" : "Eukaryotic 5'-Cap Scanning: No uORF (100%) vs. 4× uORF Interception (~10%)"}</text>
            <!-- Top: No uORF -->
            <text x="24" y="58" fill="#10b981" font-size="10.5" font-weight="700">No uORF</text>
            <circle cx="96" cy="54" r="9" fill="#0ea5e9" /><text x="96" y="58" fill="#fff" font-size="7.5" font-weight="700" text-anchor="middle">cap</text>
            <line x1="106" y1="54" x2="290" y2="54" stroke="#64748b" stroke-width="3" />
            <text x="195" y="47" fill="#10b981" font-size="9.5" font-weight="700" text-anchor="middle">40S Ribosome ─────→</text>
            <rect x="290" y="42" width="190" height="24" rx="6" fill="#10b981" />
            <text x="385" y="58" fill="#fff" font-size="10.5" font-weight="700" text-anchor="middle">Kozak — Main CDS</text>
            <text x="500" y="58" fill="#10b981" font-size="11.5" font-weight="700">100% Output</text>
            <!-- Bottom: 4x uORF -->
            <text x="24" y="106" fill="#f59e0b" font-size="10.5" font-weight="700">4× uORF</text>
            <circle cx="96" cy="102" r="9" fill="#0ea5e9" /><text x="96" y="106" fill="#fff" font-size="7.5" font-weight="700" text-anchor="middle">cap</text>
            <line x1="106" y1="102" x2="290" y2="102" stroke="#64748b" stroke-width="3" />
            <rect x="116" y="93" width="34" height="18" rx="4" fill="#f59e0b" /><text x="133" y="105" fill="#fff" font-size="8" font-weight="700" text-anchor="middle">u1</text>
            <rect x="156" y="93" width="34" height="18" rx="4" fill="#f59e0b" /><text x="173" y="105" fill="#fff" font-size="8" font-weight="700" text-anchor="middle">u2</text>
            <rect x="196" y="93" width="34" height="18" rx="4" fill="#f59e0b" /><text x="213" y="105" fill="#fff" font-size="8" font-weight="700" text-anchor="middle">u3</text>
            <rect x="236" y="93" width="34" height="18" rx="4" fill="#f59e0b" /><text x="253" y="105" fill="#fff" font-size="8" font-weight="700" text-anchor="middle">u4</text>
            <text x="195" y="86" fill="#ef4444" font-size="9" font-weight="700" text-anchor="middle">${zh ? "多數核糖體提前終止脫落 ↗" : "Most ribosomes drop off ↗"}</text>
            <rect x="290" y="90" width="190" height="24" rx="6" fill="#10b981" opacity="0.45" />
            <text x="385" y="106" fill="#fff" font-size="10.5" font-weight="700" text-anchor="middle">Kozak — Main CDS</text>
            <text x="500" y="106" fill="#d97706" font-size="11.5" font-weight="700">~10% Output</text>
            <text x="24" y="143" fill="var(--text-subtle)" font-size="10.5">${zh ? "適用：微調轉錄因子/毒性蛋白劑量，避免哺乳類強啟動子 (EF1α/CMV) 過度表現造成細胞負擔。" : "Ideal for tuning transcription factor levels under strong mammalian promoters (EF1α/CMV)."}</text>
          `);
        }
        return svgWrap(`
          <rect x="8" y="8" width="624" height="149" rx="12" fill="var(--svg-bg)" stroke="var(--border)" />
          <text x="24" y="28" fill="#8b5cf6" font-size="12" font-weight="700">${zh ? "單一真核 mRNA 共表現雙蛋白：IRES 獨立招募 vs. P2A/T2A 核糖體跳躍" : "Bicisronic Mammalian Co-Expression: IRES Re-Initiation vs. P2A/T2A Skipping"}</text>
          <!-- IRES -->
          <text x="24" y="58" fill="#0ea5e9" font-size="10.5" font-weight="700">IRES</text>
          <rect x="82" y="42" width="136" height="24" rx="5" fill="#0ea5e9" /><text x="150" y="58" fill="#fff" font-size="10.5" font-weight="700" text-anchor="middle">Gene A (100%)</text>
          <rect x="224" y="42" width="110" height="24" rx="5" fill="#475569" /><text x="279" y="58" fill="#fff" font-size="10" font-weight="700" text-anchor="middle">IRES (~500 bp)</text>
          <rect x="340" y="42" width="136" height="24" rx="5" fill="#0ea5e9" opacity="0.55" /><text x="408" y="58" fill="#fff" font-size="10.5" font-weight="700" text-anchor="middle">Gene B (~30%)</text>
          <text x="490" y="58" fill="var(--text-subtle)" font-size="10">${zh ? "無尾端殘留・但下游較弱" : "No scar · Lower B"}</text>
          <!-- 2A -->
          <text x="24" y="106" fill="#ec4899" font-size="10.5" font-weight="700">P2A/T2A</text>
          <rect x="82" y="90" width="150" height="24" rx="5" fill="#ec4899" /><text x="157" y="106" fill="#fff" font-size="10.5" font-weight="700" text-anchor="middle">Gene A (100%)</text>
          <rect x="234" y="90" width="64" height="24" rx="5" fill="#f59e0b" /><text x="266" y="106" fill="#fff" font-size="10" font-weight="700" text-anchor="middle">2A ✂</text>
          <rect x="300" y="90" width="150" height="24" rx="5" fill="#ec4899" /><text x="375" y="106" fill="#fff" font-size="10.5" font-weight="700" text-anchor="middle">Gene B (~100%)</text>
          <text x="464" y="106" fill="#059669" font-size="10" font-weight="700">${zh ? "僅 60 bp・1:1 等莫耳" : "60 bp · ~1:1 Ratio"}</text>
          <text x="24" y="143" fill="var(--text-subtle)" font-size="10.5">${zh ? "註：2A 跳躍發生在 Gly↓Pro 處，上游蛋白 C 端會多出 ~18 aa 2A 殘留序列（若影響功能改用 IRES）。" : "Note: 2A skips at Gly↓Pro leaving ~18 aa on Gene A's C-terminus (use IRES if C-terminus is sensitive)."}</text>
        `);
      },
    },
    stk: {
      title_zh: "SubtiToolKit (STK) 枯草桿菌 EcoFlex Golden Gate 原理",
      title_en: "SubtiToolKit (STK) B. subtilis EcoFlex Assembly",
      text_zh: "SubtiToolKit 專為革蘭氏陽性模式菌「枯草桿菌 (Bacillus subtilis)」設計，承襲 EcoFlex Type IIS 語法：以 BpiI 建構 L0 元件、BsaI 組裝 0A(Prom)–0B(RBS)–0C(CDS)–0D(Term) 入 pSTK-1A–1D、再以 BsmBI 串聯入 pSTK-2 或 pSTK-EXP 穿梭載體，並支援 lacA/sacA/xynP 染色體雙交換整合！",
      text_en: "Built for Bacillus subtilis using EcoFlex Type IIS syntax: BpiI builds L0 parts, BsaI assembles 0A(Prom)–0B(RBS)–0C(CDS)–0D(Term) into pSTK-1A–1D, and BsmBI combines TUs into pSTK-2/pSTK-EXP shuttle vectors or lacA/sacA/xynP chromosomal integration cassettes.",
      toggles: [{ zh: "步驟 1：BsaI 切出 STK 末端", en: "Step 1: STK BsaI Digest" }, { zh: "步驟 2：組裝入 pSTK-1/EXP", en: "Step 2: Assemble pSTK-1/EXP" }],
      renderSvg: (s, lang) => buildCloningSVG("stk", s === 0 ? 1 : 0, lang),
    },
    integration_biobrick: {
      title_zh: "pOSIP 染色體整合、λ Red 同源重組與 BioBrick RFC 10 原理",
      title_en: "pOSIP Chromosomal Integration, λ Red Recombineering & BioBrick RFC 10",
      text_zh: "高拷貝質體常帶來代謝負擔與基因流失；pOSIP 利用噬菌體整合酶將單拷貝迴路一步寫入 E. coli 染色體 attB 位點，再以 pE-FLP 切除抗性骨架。若需精準替換任意染色體位點，則可使用 λ Red (Gam/Exo/Bet) 同源重組或 Cre/FLP 位點特異重組酶。",
      text_en: "High-copy plasmids impose metabolic burden and loss; pOSIP integrates single-copy circuits into E. coli attB sites via phage integrases and excises the backbone with pE-FLP, while λ Red (Gam/Exo/Bet) edits arbitrary chromosomal loci.",
      toggles: [
        { zh: "系統 1：pOSIP-CH (+pE-FLP 切除)", en: "1: pOSIP-CH + pE-FLP" },
        { zh: "系統 2：λ Red (Gam/Exo/Bet) & Cre/FLP", en: "2: λ Red & Cre/FLP" },
        { zh: "系統 3：經典 BioBrick RFC 10", en: "3: Classic BioBrick RFC 10" },
      ],
      stepNotes: [
        {
          title_zh: "pOSIP-CH 一步整合與 pE-FLP 無疤痕切除（⚠️ 含 ccdB 負篩選警示）",
          title_en: "pOSIP-CH One-Step Integration + pE-FLP Excision (⚠️ ccdB Warning)",
          desc_zh: "pOSIP-CH 含溫敏整合酶與 FRT 位點，轉形入宿主後自動整合至染色體 attB 位點；隨後轉入 pE-FLP 質體即可切除抗性與複製起點，留下純淨單拷貝基因迴路。⚠️ 注意：未插入目標片段的空 pOSIP 骨架帶有 ccdB 致死基因，平時保存與擴增必須使用 ccdB 抗性菌株（如 DB3.1 / ccdB Survival），切勿直接轉入 DH5α！",
          desc_en: "pOSIP-CH integrates into chromosomal attB sites and pE-FLP excises the marker/origin via FRT sites for a clean single-copy knock-in. ⚠️ Warning: Empty pOSIP carries toxic ccdB—propagate only in ccdB-resistant strains (e.g., DB3.1), NOT DH5α!",
        },
        {
          title_zh: "λ Red 三蛋白協同同源重組（Gam / Exo / Bet）vs. Cre / FLP",
          title_en: "λ Red Recombineering Trio (Gam / Exo / Bet) vs. Cre / FLP",
          desc_zh: "λ Red 利用僅 40–50 bp 短同源臂即可將線性 PCR 片段寫入 E. coli 染色體：Gam 抑制宿主 RecBCD 核酸酶避免線性 DNA 被切碎；Exo 自 5'→3' 回切露出 3' 單股同源臂；Bet 包覆單股並促進退火重組。Cre (辨識 loxP) 與 FLP (辨識 FRT) 則用於基因翻轉開關或切除抗性標記。",
          desc_en: "λ Red integrates PCR cassettes with 40–50 bp homology arms: Gam blocks host RecBCD degradation, Exo chews back 5'→3' to expose 3' overhangs, and Bet promotes ssDNA annealing. Cre (loxP) and FLP (FRT) mediate excision or inversion switches.",
        },
        {
          title_zh: "經典 BioBrick RFC 10（EcoRI / XbaI / SpeI / PstI 成對串聯）",
          title_en: "Classic BioBrick RFC 10 (EcoRI / XbaI / SpeI / PstI)",
          desc_zh: "利用 XbaI (T^CTAGA) 與 SpeI (A^CTAGT) 切割後具相同 CTAG 黏性末端但連接後形成不可再切之 8-bp 疤痕（TACTAGAG），可無限成對串聯。注意其限制酶切位與 Golden Gate 系統不同。",
          desc_en: "XbaI and SpeI share CTAG sticky ends that ligate into an uncuttable 8-bp scar (TACTAGAG), enabling idempotent pairwise assembly.",
        },
      ],
      tip_zh: "實戰提醒：使用 pOSIP-CH 建構時，空載體必須在 ccdB 抗性菌株擴增；組裝成功取代 ccdB 後即可正常轉入 DH5α / MG1655 進行染色體整合。",
      tip_en: "Lab Tip: Propagate empty pOSIP-CH only in ccdB-resistant strains; once your insert replaces ccdB, transform normally into DH5α/MG1655 for chromosomal integration.",
      renderSvg: (s, lang) => {
        const zh = lang === "zh";
        if (s === 0) {
          return svgWrap(`
            <rect x="8" y="8" width="624" height="149" rx="12" fill="var(--svg-bg)" stroke="var(--border)" />
            <text x="24" y="29" fill="#0ea5e9" font-size="12" font-weight="700">${zh ? "pOSIP 一步染色體整合 + pE-FLP 切除抗性骨架 → 穩定單拷貝（免抗生素）" : "pOSIP One-Step Integration + pE-FLP Excision → Stable Single-Copy (Antibiotic-Free)"}</text>
            <rect x="24" y="52" width="160" height="58" rx="10" fill="#6366f1" opacity="0.16" stroke="#6366f1" stroke-width="2" />
            <text x="104" y="76" fill="#6366f1" font-size="11" font-weight="700" text-anchor="middle">pOSIP-CH + Circuit</text>
            <text x="104" y="96" fill="#ef4444" font-size="9.5" font-weight="700" text-anchor="middle">${zh ? "⚠️ 空載體含 ccdB 致死" : "⚠️ Empty has ccdB"}</text>
            <text x="212" y="84" fill="#10b981" font-size="13" font-weight="700" text-anchor="middle">attP×attB →</text>
            <rect x="244" y="52" width="170" height="58" rx="10" fill="#10b981" opacity="0.16" stroke="#10b981" stroke-width="2" />
            <text x="329" y="76" fill="#059669" font-size="11" font-weight="700" text-anchor="middle">${zh ? "整合入染色體 attB" : "Integrated at attB"}</text>
            <text x="329" y="96" fill="var(--text-subtle)" font-size="9.5" text-anchor="middle">FRT — [Backbone] — FRT</text>
            <text x="444" y="84" fill="#f59e0b" font-size="11" font-weight="700" text-anchor="middle">+pE-FLP →</text>
            <rect x="476" y="52" width="140" height="58" rx="10" fill="#059669" />
            <text x="546" y="78" fill="#fff" font-size="11" font-weight="700" text-anchor="middle">${zh ? "純淨單拷貝迴路" : "Clean Single-Copy"}</text>
            <text x="546" y="96" fill="#d1fae5" font-size="9.5" text-anchor="middle">${zh ? "免抗生素・零流失" : "Markerless · Stable"}</text>
            <text x="24" y="140" fill="var(--text-subtle)" font-size="10.5">${zh ? "單拷貝染色體整合可徹底消除質體拷貝數波動，特別適合精密邏輯閘與長期發酵。" : "Single-copy integration eliminates plasmid copy-number noise for precision circuits and fermentation."}</text>
          `);
        }
        if (s === 1) {
          return svgWrap(`
            <rect x="8" y="8" width="624" height="149" rx="12" fill="var(--svg-bg)" stroke="var(--border)" />
            <text x="24" y="29" fill="#8b5cf6" font-size="12" font-weight="700">${zh ? "λ Red 三蛋白協同同源重組（40–50 bp 短同源臂精準編輯染色體）" : "λ Red Recombineering Trio (40–50 bp Short-Homology Chromosomal Editing)"}</text>
            <rect x="26" y="48" width="178" height="68" rx="10" fill="var(--surface-2)" stroke="#ef4444" stroke-width="1.8" />
            <text x="115" y="70" fill="#ef4444" font-size="12" font-weight="700" text-anchor="middle">1. Gam</text>
            <text x="115" y="89" fill="var(--text)" font-size="10" text-anchor="middle">${zh ? "抑制宿主 RecBCD" : "Inhibits host RecBCD"}</text>
            <text x="115" y="104" fill="var(--text-subtle)" font-size="9.5" text-anchor="middle">${zh ? "防止線性 PCR 被降解" : "Protects linear dsDNA"}</text>
            <rect x="228" y="48" width="178" height="68" rx="10" fill="var(--surface-2)" stroke="#0ea5e9" stroke-width="1.8" />
            <text x="317" y="70" fill="#0ea5e9" font-size="12" font-weight="700" text-anchor="middle">2. Exo (5'→3')</text>
            <text x="317" y="89" fill="var(--text)" font-size="10" text-anchor="middle">${zh ? "由 5' 端回切雙股" : "Chews back 5' strand"}</text>
            <text x="317" y="104" fill="var(--text-subtle)" font-size="9.5" text-anchor="middle">${zh ? "暴露 3' 單股同源臂" : "Exposes 3' ssDNA arm"}</text>
            <rect x="430" y="48" width="184" height="68" rx="10" fill="var(--surface-2)" stroke="#10b981" stroke-width="1.8" />
            <text x="522" y="70" fill="#10b981" font-size="12" font-weight="700" text-anchor="middle">3. Bet</text>
            <text x="522" y="89" fill="var(--text)" font-size="10" text-anchor="middle">${zh ? "包覆保護 3' 單股" : "Coats 3' ssDNA arm"}</text>
            <text x="522" y="104" fill="var(--text-subtle)" font-size="9.5" text-anchor="middle">${zh ? "促成染色體退火重組" : "Drives annealing knock-in"}</text>
            <text x="24" y="140" fill="var(--text-subtle)" font-size="10.5">${zh ? "Cre (loxP) / FLP (FRT) 則用於基因記憶翻轉開關（Recombinase Logic）或切除抗性卡匣。" : "Cre (loxP) and FLP (FRT) enable genetic memory inversion switches or antibiotic marker removal."}</text>
          `);
        }
        return buildCloningSVG("integration_biobrick", 0, lang);
      },
    },

    // 2. Regulatory
    promoter_constitutive: {
      title_zh: "組成型啟動子轉錄起始原理 (Promoter Initiation)",
      title_en: "Constitutive Promoter Transcription Initiation",
      text_zh: "在原核生物中，RNA 聚合酶 σ70 次單元辨識 -35 區 (TTGACA) 與 -10 區 (TATAAT) 共識序列的親和力直接決定轉錄頻率；真核啟動子則透過核心 TATA box 與上游增強子招募 Pol II。下方圖表嚴格依「同宿主、同條件」比較各啟動子強度。",
      text_en: "In bacteria, σ70 RNAP affinity for the -35 (TTGACA) and -10 (TATAAT) consensus motifs sets transcription rate; eukaryotic promoters recruit Pol II via core elements and upstream enhancers. Comparisons below are strictly grouped by host organism.",
      toggles: [{ zh: "強啟動子 (共識序列高親和力)", en: "Strong Promoter (High Affinity)" }, { zh: "弱啟動子 (突變序列低頻率)", en: "Weak Promoter (Low Affinity)" }],
      renderSvg: (s, lang) => {
        const strong = s === 0;
        const zh = lang === "zh";
        return svgWrap(`
          <rect x="8" y="8" width="624" height="149" rx="12" fill="var(--svg-bg)" stroke="var(--border)" />
          <text x="24" y="30" fill="#0ea5e9" font-size="12.5" font-weight="700">${strong ? (zh ? "強啟動子 (如 BBa_J23100 / pTDH3)：RNAP 高頻招募，大量產出 mRNA" : "Strong Promoter (e.g., J23100 / pTDH3): Frequent RNAP Recruitment") : (zh ? "弱啟動子 (如 BBa_J23109 / pREV1)：微調低表現量，避免代謝負擔" : "Weak Promoter (e.g., J23109 / pREV1): Low Basal Transcription")}</text>
          <line x1="36" y1="108" x2="604" y2="108" stroke="var(--svg-dna)" stroke-width="5" />
          <rect x="110" y="96" width="64" height="24" rx="5" fill="${strong ? "#0ea5e9" : "#94a3b8"}" />
          <text x="142" y="112" fill="#fff" font-size="10.5" font-weight="700" text-anchor="middle">-35 box</text>
          <rect x="200" y="96" width="64" height="24" rx="5" fill="${strong ? "#0284c7" : "#94a3b8"}" />
          <text x="232" y="112" fill="#fff" font-size="10.5" font-weight="700" text-anchor="middle">-10 box</text>
          <rect x="300" y="94" width="240" height="28" rx="6" fill="#10b981" opacity="${strong ? 1 : 0.45}" />
          <text x="420" y="112" fill="#fff" font-size="11.5" font-weight="700" text-anchor="middle">CDS</text>
          <ellipse cx="195" cy="76" rx="34" ry="15" fill="#0ea5e9" opacity="${strong ? 1 : 0.4}" />
          <text x="195" y="80" fill="#fff" font-size="10.5" font-weight="700" text-anchor="middle">RNAP σ70</text>
          ${strong
            ? `<path d="M 310 66 Q 330 48 350 66 T 390 66 T 430 66 T 470 66" fill="none" stroke="#10b981" stroke-width="3" /><path d="M 320 48 Q 340 34 360 48 T 400 48 T 440 48 T 480 48" fill="none" stroke="#10b981" stroke-width="2.5" opacity="0.7" />`
            : `<path d="M 310 68 Q 330 58 350 68 T 390 68" fill="none" stroke="#10b981" stroke-width="2" opacity="0.55" />`}
          <text x="24" y="144" fill="var(--text-subtle)" font-size="11">${zh ? "提示：不同生物的 RNA 聚合酶結構與啟動子語法完全不同，切勿跨物種直接比較相對強度。" : "Note: Always compare promoter strength strictly within the same host organism and assay condition."}</text>
        `);
      },
    },
    rbs: {
      title_zh: "RiboJ 核酶絕緣子與雙順反子 (BCD) 消除 5' UTR 結構干擾原理",
      title_en: "RiboJ Ribozyme Insulation & Bicistronic Design (BCD) Principle",
      text_zh: "更換啟動子或 CDS 時，轉錄起始點 (+1) 遺留的可變 5' UTR 常與 RBS 摺疊成抑制性 mRNA 髮夾，使表現量暴跌數十倍！合成生物學有兩大絕緣解法：① 在啟動子與 RBS 間加入 RiboJ 自切割核酶（切出標準化開放 5' 端），② 使用 BCD 雙順反子（利用上游核糖體解旋酶活性強行攤平髮夾）。",
      text_en: "Swapping promoters or CDSs leaves variable 5' UTRs that fold into inhibitory hairpins over the RBS, causing 10–100× unpredictability. Two gold-standard insulators solve this: (1) RiboJ self-cleaving ribozyme standardizes the 5' end, and (2) Bicistronic Designs (BCD) use a leader ribosome's helicase to melt downstream hairpins.",
      toggles: [
        { zh: "問題：無絕緣子（5' 髮夾遮蔽 RBS）", en: "Problem: Uninsulated Hairpin" },
        { zh: "解法 1：加入 RiboJ 自切割核酶", en: "Fix 1: RiboJ Self-Cleavage" },
        { zh: "解法 2：雙順反子 BCD 解旋交接", en: "Fix 2: Bicistronic BCD" },
      ],
      stepNotes: [
        {
          title_zh: "無絕緣子 RBS（上下文相依性 Context Effect）",
          title_en: "Uninsulated RBS (Context-Dependent Hairpin Trapping)",
          desc_zh: "不同啟動子的轉錄起始序列 (+1) 與下游 CDS 前 30 nt 易與 Shine-Dalgarno (SD) 序列互補配對成莖環髮夾，直接阻擋 30S 核糖體結合，導致同一個 RBS 搭配不同啟動子或基因時強度相差 10–100 倍。",
          desc_en: "Variable promoter +1 leaders and 5' CDS bases pair with the Shine-Dalgarno (SD) motif into an inhibitory hairpin, sterically blocking 30S ribosome binding and causing 10–100× expression variability.",
        },
        {
          title_zh: "RiboJ 鎚頭型自切割核酶（Lou et al., 2012 Nature Biotech）",
          title_en: "RiboJ Hammerhead Ribozyme Insulator (Lou et al., 2012)",
          desc_zh: "RiboJ 轉錄成 mRNA 後會自行摺疊並精準切斷上游所有來自啟動子的可變 5' 序列，永遠留下完全一致且開放的 23-nt 髮夾結構與暴露的 RBS，使啟動子與 RBS 強度完美解耦（可線性相乘預測）！",
          desc_en: "Upon transcription, RiboJ folds into a hammerhead ribozyme and self-cleaves off the entire variable upstream 5' leader, leaving an identical, exposed RBS regardless of which promoter drove transcription.",
        },
        {
          title_zh: "雙順反子 BCD（Mutalik et al., 2013 Nature Methods）",
          title_en: "Bicistronic Design BCD (Mutalik et al., 2013)",
          desc_zh: "上游強 SD1 啟動短前導胜肽轉譯，核糖體本身的 mRNA 解旋酶活性會一路強行拆開任何下游二級結構，並透過重疊終止/起始密碼子（TAATG）精準交接至 SD2 翻譯目標 CDS。",
          desc_en: "An upstream leader ribosome driven by SD1 uses its intrinsic helicase activity to unwind any downstream CDS hairpins, handing off cleanly to SD2 via an overlapping stop/start junction.",
        },
      ],
      tip_zh: "最佳實踐：精準定量迴路或 Cello 邏輯閘請使用「Promoter + RiboJ + RBS」或「BCD2 / BCD8 / BCD12」；若為簡單過表現則可選用經典 B0034。",
      tip_en: "Best Practice: Use Promoter + RiboJ + RBS or BCD2/BCD8/BCD12 for predictable quantitative circuits; classic B0034 works well for routine overexpression.",
      renderSvg: (s, lang) => {
        const zh = lang === "zh";
        if (s === 0) {
          return svgWrap(`
            <rect x="8" y="8" width="624" height="149" rx="12" fill="var(--svg-bg)" stroke="var(--border)" />
            <text x="24" y="29" fill="#f43f5e" font-size="12.5" font-weight="700">${zh ? "無絕緣子：啟動子 5' 可變序列與 RBS 摺疊成抑制性髮夾，30S 核糖體受阻" : "Uninsulated: Variable 5' Promoter Leader Folds into Hairpin, Blocking 30S Ribosome"}</text>
            <line x1="36" y1="104" x2="215" y2="104" stroke="#94a3b8" stroke-width="4" />
            <text x="120" y="94" fill="var(--text-subtle)" font-size="10" text-anchor="middle">${zh ? "5' 可變序列" : "Variable 5' UTR"}</text>
            <path d="M 215 104 L 215 58 C 215 38, 265 38, 265 58 L 265 104" fill="none" stroke="#f43f5e" stroke-width="4.5" />
            <line x1="224" y1="74" x2="256" y2="74" stroke="#f43f5e" stroke-width="2" stroke-dasharray="3 2" />
            <line x1="224" y1="88" x2="256" y2="88" stroke="#f43f5e" stroke-width="2" stroke-dasharray="3 2" />
            <text x="240" y="34" fill="#f43f5e" font-size="10.5" font-weight="700" text-anchor="middle">${zh ? "抑制性髮夾遮蔽 RBS" : "Hairpin Traps RBS"}</text>
            <ellipse cx="325" cy="64" rx="28" ry="14" fill="#64748b" opacity="0.6" />
            <text x="325" y="68" fill="#fff" font-size="9.5" font-weight="700" text-anchor="middle">30S ✕</text>
            <line x1="265" y1="104" x2="585" y2="104" stroke="#94a3b8" stroke-width="4" />
            <rect x="360" y="90" width="215" height="28" rx="6" fill="#64748b" />
            <text x="467" y="108" fill="#fff" font-size="11" font-weight="700" text-anchor="middle">${zh ? "Target CDS（表現低且不可測）" : "Target CDS (Unpredictable)"}</text>
            <text x="24" y="143" fill="var(--text-subtle)" font-size="10.5">${zh ? "切換上方「解法 1 (RiboJ)」或「解法 2 (BCD)」查看標準絕緣機制。" : "Click Fix 1 (RiboJ) or Fix 2 (BCD) above to see how synthetic biologists insulate translation."}</text>
          `);
        }
        if (s === 1) {
          return svgWrap(`
            <rect x="8" y="8" width="624" height="149" rx="12" fill="var(--svg-bg)" stroke="var(--border)" />
            <text x="24" y="29" fill="#0ea5e9" font-size="12.5" font-weight="700">${zh ? "加入 RiboJ 自切割核酶：精準切棄可變 5' 端，留下一致開放的 RBS！" : "RiboJ Self-Cleaving Ribozyme: Trims Variable 5' End → Consistent Open RBS!"}</text>
            <line x1="34" y1="98" x2="132" y2="98" stroke="#94a3b8" stroke-width="3.5" stroke-dasharray="5 3" />
            <text x="82" y="86" fill="#94a3b8" font-size="9.5" text-anchor="middle">${zh ? "被切棄 5' 端" : "Discarded 5'"}</text>
            <text x="152" y="104" fill="#ef4444" font-size="22" font-weight="700" text-anchor="middle">✂</text>
            <path d="M 174 102 L 174 68 C 174 52, 212 52, 212 68 L 212 102" fill="none" stroke="#0ea5e9" stroke-width="3.5" />
            <text x="193" y="47" fill="#0ea5e9" font-size="10" font-weight="700" text-anchor="middle">RiboJ (Self-Cut)</text>
            <line x1="212" y1="98" x2="585" y2="98" stroke="#10b981" stroke-width="4" />
            <rect x="242" y="86" width="76" height="24" rx="5" fill="#8b5cf6" />
            <text x="280" y="102" fill="#fff" font-size="10.5" font-weight="700" text-anchor="middle">Open RBS</text>
            <ellipse cx="280" cy="60" rx="28" ry="14" fill="#0ea5e9" />
            <text x="280" y="64" fill="#fff" font-size="9.5" font-weight="700" text-anchor="middle">30S ✓</text>
            <rect x="342" y="84" width="232" height="28" rx="6" fill="#10b981" />
            <text x="458" y="102" fill="#fff" font-size="11.5" font-weight="700" text-anchor="middle">${zh ? "Target CDS（表現高度可預測）" : "Target CDS (Predictable Output)"}</text>
            <text x="24" y="143" fill="var(--text-subtle)" font-size="10.5">${zh ? "RiboJ 讓啟動子強度與 RBS 強度完全解耦，更換上游啟動子不再干擾下游轉譯效率。" : "RiboJ decouples promoter identity from RBS translation efficiency across different contexts."}</text>
          `);
        }
        return svgWrap(`
          <rect x="8" y="8" width="624" height="149" rx="12" fill="var(--svg-bg)" stroke="var(--border)" />
          <text x="24" y="29" fill="#8b5cf6" font-size="12.5" font-weight="700">${zh ? "雙順反子 BCD：上游前導核糖體邊譯邊解開 mRNA 髮夾，精準交接至 SD2" : "Bicistronic BCD: Translating Leader Ribosome Melts Hairpins & Hands Off to SD2"}</text>
          <line x1="40" y1="98" x2="600" y2="98" stroke="#8b5cf6" stroke-width="4" />
          <rect x="70" y="86" width="54" height="24" rx="5" fill="#6366f1" /><text x="97" y="102" fill="#fff" font-size="10.5" font-weight="700" text-anchor="middle">SD1</text>
          <rect x="130" y="86" width="130" height="24" rx="5" fill="#a855f7" /><text x="195" y="102" fill="#fff" font-size="10.5" font-weight="700" text-anchor="middle">Leader Peptide</text>
          <rect x="266" y="86" width="54" height="24" rx="5" fill="#ec4899" /><text x="293" y="102" fill="#fff" font-size="10.5" font-weight="700" text-anchor="middle">SD2</text>
          <rect x="330" y="84" width="230" height="28" rx="6" fill="#10b981" /><text x="445" y="102" fill="#fff" font-size="11.5" font-weight="700" text-anchor="middle">${zh ? "Target CDS（穩定表現）" : "Target CDS (Insulated)"}</text>
          <ellipse cx="220" cy="64" rx="28" ry="13" fill="#0ea5e9" /><text x="220" y="68" fill="#fff" font-size="9.5" font-weight="700" text-anchor="middle">Ribosome →</text>
          <text x="24" y="143" fill="var(--text-subtle)" font-size="10.5">${zh ? "建議：高可靠度迴路優先選擇 BCD1/2/8/12/13；同時防禦上游 5' UTR 與下游 CDS 5' 端摺疊。" : "Tip: BCD1/2/8/12/13 protect against BOTH upstream 5' UTR and downstream 5' CDS folding."}</text>
        `);
      },
    },
    terminator: {
      title_zh: "Rho-Independent 內生轉錄終止子作用原理",
      title_en: "Rho-Independent Intrinsic Termination Mechanism",
      text_zh: "原核內生終止子由高 GC 含量迴文幹環 (Stem-Loop) 與緊接其後的 6–8 nt poly-U 尾端組成。當 RNAP 轉錄出髮夾結構時會暫停，而弱鍵結的 rU:dA 雜合鏈促使 mRNA 與 RNAP 脫離 DNA，防止轉錄通讀干擾下游基因。",
      text_en: "Bacterial intrinsic terminators form a GC-rich RNA stem-loop followed by a poly-U tract. The hairpin pauses RNAP while weak rU:dA base pairing triggers transcript release, insulating downstream transcriptional units.",
      toggles: [{ zh: "強效終止 (如 rpoC_T / B0015, >98%)", en: "Strong Termination (>98%)" }, { zh: "弱終止通讀 (Read-through 風險)", en: "Weak Termination (Read-through)" }],
      renderSvg: (s, lang) => {
        const strong = s === 0;
        const zh = lang === "zh";
        return svgWrap(`
          <rect x="8" y="8" width="624" height="149" rx="12" fill="var(--svg-bg)" stroke="var(--border)" />
          <text x="24" y="30" fill="#f59e0b" font-size="12.5" font-weight="700">${strong ? (zh ? "高效率終止：GC 髮夾 + Poly-U 促使 RNAP 立即解離，阻隔通讀" : "High Efficiency: GC Stem-Loop + Poly-U Releases RNAP Cleanly") : (zh ? "低效率終止：RNAP 穿透終止子繼續轉錄下游基因造成串擾" : "Low Efficiency: RNAP Reads Through into Downstream Circuit")}</text>
          <line x1="36" y1="112" x2="604" y2="112" stroke="var(--svg-dna)" stroke-width="5" />
          <rect x="80" y="98" width="160" height="28" rx="6" fill="#10b981" /><text x="160" y="116" fill="#fff" font-size="11" font-weight="700" text-anchor="middle">Upstream CDS</text>
          <rect x="260" y="98" width="110" height="28" rx="6" fill="#f59e0b" /><text x="315" y="116" fill="#fff" font-size="11" font-weight="700" text-anchor="middle">Terminator</text>
          <rect x="420" y="98" width="150" height="28" rx="6" fill="${strong ? "#64748b" : "#f43f5e"}" /><text x="495" y="116" fill="#fff" font-size="11" font-weight="700" text-anchor="middle">${strong ? (zh ? "下游基因 (安全絕緣)" : "Downstream (Insulated)") : (zh ? "下游基因 (誤活化!)" : "Downstream (Leakage!)")}</text>
          <path d="M 275 88 L 295 88 L 295 52 C 295 36, 330 36, 330 52 L 330 88 L 355 88" fill="none" stroke="#f59e0b" stroke-width="3.5" />
          <text x="312" y="34" fill="#f59e0b" font-size="10" font-weight="700" text-anchor="middle">GC Hairpin</text>
          <ellipse cx="${strong ? 360 : 495}" cy="${strong ? 58 : 80}" rx="26" ry="13" fill="#0284c7" />
          <text x="${strong ? 360 : 495}" y="${strong ? 62 : 84}" fill="#fff" font-size="9.5" font-weight="700" text-anchor="middle">${strong ? "RNAP ↗" : "RNAP →"}</text>
        `);
      },
    },

    // 3. Reporters (5 sub-tabs)
    reporter_fp: {
      title_zh: "螢光蛋白 (Fluorescent Proteins) 激發與放射原理",
      title_en: "Fluorescent Protein Excitation & Stokes Shift Principle",
      text_zh: "螢光蛋白 β-桶狀結構中心自動環化氧化形成發色團（需分子氧 O₂）。吸收短波長激發光 (Ex) 後，經內部振動弛豫釋放較長波長螢光 (Em，Stokes Shift)，適合流式細胞儀、螢光顯微鏡與多色定量分析。",
      text_en: "An autocatalytic chromophore inside a β-barrel absorbs shorter-wavelength excitation light (Ex) and emits longer-wavelength fluorescence (Em, Stokes shift). Ideal for flow cytometry, microscopy, and quantitative assays.",
      toggles: [{ zh: "藍/綠通道 (GFP/CFP)", en: "Blue/Green Channel" }, { zh: "黃/紅通道 (YFP/RFP)", en: "Yellow/Red Channel" }],
      renderSvg: (s, lang) => {
        const g = s === 0;
        const zh = lang === "zh";
        return svgWrap(`
          <rect x="8" y="8" width="624" height="149" rx="12" fill="var(--svg-bg)" stroke="var(--border)" />
          <text x="24" y="30" fill="${g ? "#10b981" : "#ef4444"}" font-size="12.5" font-weight="700">${g ? "Ex 488 nm (Blue) → β-Barrel Chromophore → Em 510 nm (Green)" : "Ex 584 nm (Yellow) → β-Barrel Chromophore → Em 607 nm (Red)"}</text>
          <path d="M 60 85 L 220 85" stroke="${g ? "#3b82f6" : "#eab308"}" stroke-width="5" stroke-dasharray="8 5" />
          <text x="140" y="72" fill="${g ? "#3b82f6" : "#eab308"}" font-size="11.5" font-weight="700" text-anchor="middle">${zh ? "激發光 (Excitation)" : "Excitation Light"}</text>
          <rect x="240" y="48" width="150" height="74" rx="22" fill="${g ? "#10b981" : "#ef4444"}" opacity="0.22" stroke="${g ? "#10b981" : "#ef4444"}" stroke-width="3" />
          <circle cx="315" cy="85" r="18" fill="${g ? "#22c55e" : "#ef4444"}" />
          <text x="315" y="89" fill="#fff" font-size="10.5" font-weight="700" text-anchor="middle">FP</text>
          <path d="M 410 85 L 580 85" stroke="${g ? "#22c55e" : "#ef4444"}" stroke-width="6" />
          <text x="495" y="72" fill="${g ? "#22c55e" : "#ef4444"}" font-size="11.5" font-weight="700" text-anchor="middle">${zh ? "放射螢光 (Emission)" : "Emitted Fluorescence"}</text>
          <text x="24" y="144" fill="var(--text-subtle)" font-size="11">${zh ? "注意：發色團成熟需氧氣 (厭氧環境不發光)，且無訊號放大倍率（1 分子蛋白 = 1 個發色團）。" : "Note: Chromophore maturation requires O₂ (incompatible with strict anaerobes) and has 1:1 stoichiometry (no enzymatic amplification)."}</text>
        `);
      },
    },
    reporter_cp: {
      title_zh: "色澤蛋白 (Chromoproteins) 自然光顯色原理",
      title_en: "Chromoprotein Ambient-Light Coloration Principle",
      text_zh: "色澤蛋白與 GFP 同源，但發色團結構使激發態能量以無輻射熱消散而非發射螢光，因此強烈吸收特定可見光波段並反射互補色。在一般日光下菌落即呈現鮮豔紫、粉、藍色，完全不需 UV 燈、螢光儀或外加受質！",
      text_en: "Structurally homologous to GFP, chromoproteins dissipate absorbed light non-radiatively, intensely absorbing specific visible wavelengths to display vivid purple, pink, or blue colonies under normal white light—zero instruments or substrates needed.",
      toggles: [{ zh: "紫/藍系 (tsPurple / aeBlue)", en: "Purple/Blue Palette" }, { zh: "粉紅系 (asPink / spisPink)", en: "Pink Palette" }],
      renderSvg: (s, lang) => {
        const pb = s === 0;
        const zh = lang === "zh";
        return svgWrap(`
          <rect x="8" y="8" width="624" height="149" rx="12" fill="var(--svg-bg)" stroke="var(--border)" />
          <text x="24" y="30" fill="${pb ? "#7e22ce" : "#ec4899"}" font-size="12.5" font-weight="700">${zh ? "自然白光照射 → 強烈吸收特定可見光 → 肉眼直接觀測鮮豔菌落" : "Ambient White Light → Strong Visible Absorption → Naked-Eye Colored Colonies"}</text>
          <circle cx="95" cy="84" r="24" fill="#fbbf24" /><text x="95" y="88" fill="#78350f" font-size="11" font-weight="700" text-anchor="middle">${zh ? "白光" : "White"}</text>
          <line x1="130" y1="84" x2="235" y2="84" stroke="#94a3b8" stroke-width="4" stroke-dasharray="6 4" />
          <circle cx="315" cy="84" r="36" fill="${pb ? "#7e22ce" : "#ec4899"}" stroke="#fff" stroke-width="3" />
          <text x="315" y="88" fill="#fff" font-size="11" font-weight="700" text-anchor="middle">${pb ? "tsPurple" : "asPink"}</text>
          <circle cx="388" cy="84" r="28" fill="${pb ? "#2563eb" : "#f472b6"}" stroke="#fff" stroke-width="3" />
          <text x="388" y="88" fill="#fff" font-size="10.5" font-weight="700" text-anchor="middle">${pb ? "aeBlue" : "spisPink"}</text>
          <text x="515" y="88" fill="var(--text)" font-size="13" font-weight="700" text-anchor="middle">👁 ${zh ? "免儀器直接判讀" : "Naked-Eye Readout"}</text>
          <text x="24" y="144" fill="var(--text-subtle)" font-size="11">${zh ? "適用場景：無儀器藍白篩選替代方案、野外/教學快篩、生物藝術；限制：需高表現量才明顯，較難精準定量。" : "Best for: Instrument-free screening, fieldwork, education. Limitation: Needs high expression for vivid eye contrast."}</text>
        `);
      },
    },
    reporter_dual: {
      title_zh: "螢光與色澤雙功能蛋白 (Dual FP + CP) 雙模切換原理",
      title_en: "Dual Fluorescent & Chromogenic Reporter Principle",
      text_zh: "amilGFP、amajLime、meffRed 與 eforRed 同時具備高消光係數（自然光下肉眼顯色）與可測量子產率（激發光下發射螢光），讓您在挑菌階段免儀器肉眼篩選，進階實驗時又可直接上盤式測讀儀定量！",
      text_en: "Proteins like amilGFP, amajLime, meffRed, and eforRed combine high extinction coefficients (naked-eye color) with usable fluorescence quantum yield—pick colonies by eye, then quantify on a plate reader.",
      toggles: [{ zh: "自然光模式 (肉眼色澤)", en: "Daylight Mode (Color)" }, { zh: "藍光/UV 模式 (螢光定量)", en: "Excitation Mode (Fluorescence)" }],
      renderSvg: (s, lang) => {
        const fl = s === 1;
        const zh = lang === "zh";
        return svgWrap(`
          <rect x="8" y="8" width="624" height="149" rx="12" fill="${fl ? "#0f172a" : "var(--svg-bg)"}" stroke="var(--border)" />
          <text x="24" y="30" fill="${fl ? "#a3e635" : "#65a30d"}" font-size="12.5" font-weight="700">${fl ? (zh ? "螢光模式：激發光下發出明亮螢光，可直接流式/盤式定量" : "Fluorescence Mode: Bright emission for plate-reader/FACS quantification") : (zh ? "自然光模式：無需儀器即可直接從培養皿挑出鮮豔陽性菌落" : "Ambient Light Mode: Pick vivid colored colonies straight off agar plates")}</text>
          <circle cx="155" cy="86" r="30" fill="#84cc16" ${fl ? 'stroke="#bef264" stroke-width="5"' : ''} /><text x="155" y="90" fill="#fff" font-size="10.5" font-weight="700" text-anchor="middle">amilGFP</text>
          <circle cx="275" cy="86" r="30" fill="#a3e635" ${fl ? 'stroke="#d9f99d" stroke-width="5"' : ''} /><text x="275" y="90" fill="#1a2e05" font-size="10.5" font-weight="700" text-anchor="middle">amajLime</text>
          <circle cx="395" cy="86" r="30" fill="#f43f5e" ${fl ? 'stroke="#fda4af" stroke-width="5"' : ''} /><text x="395" y="90" fill="#fff" font-size="10.5" font-weight="700" text-anchor="middle">meffRed</text>
          <circle cx="515" cy="86" r="30" fill="#e11d48" ${fl ? 'stroke="#fecdd3" stroke-width="5"' : ''} /><text x="515" y="90" fill="#fff" font-size="10.5" font-weight="700" text-anchor="middle">eforRed</text>
        `);
      },
    },
    reporter_luc: {
      title_zh: "冷光酵素 (Bioluminescent Luciferases) 與雙冷光正交校正原理",
      title_en: "Bioluminescent Luciferases & Dual-Luciferase Orthogonal Normalization",
      text_zh: "冷光酶催化螢光素 (Luciferin / Coelenterazine) 氧化直接產生光子，無需外部激發光而完全消除自發螢光背景，動態範圍達 6–8 個數量級！更可將 Fluc（560 nm，需 ATP + D-Luciferin）與 Rluc（480 nm，免 ATP + Coelenterazine）同管聯用，達成高精準「雙冷光正交標準化」。",
      text_en: "Luciferases oxidize luciferin/coelenterazine to emit photons directly without excitation light—eliminating autofluorescence with 6–8 logs dynamic range. Pairing Fluc (560 nm, ATP + D-Luciferin) and Rluc (480 nm, ATP-free + Coelenterazine) enables orthogonal Dual-Luciferase normalization in one well.",
      toggles: [{ zh: "Firefly (需 ATP, 560 nm)", en: "Firefly (ATP-dep, 560 nm)" }, { zh: "Renilla / Gaussia (免 ATP, 480 nm)", en: "Renilla / Gaussia (ATP-free, 480 nm)" }],
      stepNotes: [
        {
          title_zh: "Firefly Luciferase (Fluc)：目標啟動子高靈敏定量通道（560 nm 黃綠光）",
          title_en: "Firefly Luciferase (Fluc): Experimental Reporter Channel (560 nm)",
          desc_zh: "Fluc 催化 D-Luciferin + ATP + Mg²⁺ + O₂ 發射 560 nm 黃綠光，廣泛作為待測啟動子/調控迴路的實驗報導基因（亦可反映細胞內 ATP 活性）。",
          desc_en: "Fluc oxidizes D-Luciferin with ATP + Mg²⁺ + O₂ to emit 560 nm yellow-green light, serving as the primary experimental reporter for weak or inducible promoters.",
        },
        {
          title_zh: "Renilla / Gaussia (Rluc/Gluc)：免 ATP 內參通道（480 nm 藍光）",
          title_en: "Renilla / Gaussia (Rluc/Gluc): ATP-Independent Internal Control (480 nm)",
          desc_zh: "Rluc/Gluc 以 Coelenterazine + O₂ 發射 480 nm 藍光且不依賴 ATP（Gluc 更可分泌至培養液免裂解取樣）。以組成型啟動子驅動 Rluc 作為內參，計算 Fluc / Rluc 比值即可完全消除轉染效率與細胞數誤差！",
          desc_en: "Rluc/Gluc use Coelenterazine + O₂ without ATP to emit 480 nm blue light (Gluc is naturally secreted for live supernatant assays). Normalizing Fluc / Rluc cancels transfection and cell-count variance.",
        },
      ],
      tip_zh: "雙冷光實戰：於同一孔中先測 Fluc（加 D-Luciferin），再加入 Stop & Glo 淬滅 Fluc 並啟動 Rluc（Coelenterazine），即可取得零背景、跨孔可比的精準比值。",
      tip_en: "Dual-Luciferase Tip: Measure Fluc first with D-Luciferin, then quench Fluc and activate Rluc with Coelenterazine in the same well for ultra-precise normalized ratios.",
      renderSvg: (s, lang) => {
        const fluc = s === 0;
        const zh = lang === "zh";
        return svgWrap(`
          <rect x="8" y="8" width="624" height="149" rx="12" fill="var(--svg-bg)" stroke="var(--border)" />
          <text x="24" y="30" fill="${fluc ? "#f59e0b" : "#0ea5e9"}" font-size="12.5" font-weight="700">${fluc ? "D-Luciferin + ATP + Mg²⁺ + O₂ → Firefly Luciferase → Oxyluciferin + 560 nm Light" : "Coelenterazine + O₂ → Renilla / Gaussia Luciferase → Coelenteramide + 480 nm Light"}</text>
          <rect x="44" y="64" width="160" height="44" rx="10" fill="var(--surface-2)" stroke="var(--border)" />
          <text x="124" y="90" fill="var(--text)" font-size="11.5" font-weight="700" text-anchor="middle">${fluc ? "D-Luciferin + ATP" : "Coelenterazine + O₂"}</text>
          <text x="234" y="90" fill="var(--text-subtle)" font-size="18" font-weight="700">→</text>
          <rect x="264" y="58" width="130" height="56" rx="28" fill="${fluc ? "#f59e0b" : "#0ea5e9"}" />
          <text x="329" y="90" fill="#fff" font-size="12" font-weight="700" text-anchor="middle">${fluc ? "Fluc" : "Rluc / Gluc"}</text>
          <text x="420" y="90" fill="var(--text-subtle)" font-size="18" font-weight="700">→</text>
          <circle cx="515" cy="86" r="32" fill="${fluc ? "#fbbf24" : "#38bdf8"}" opacity="0.28" />
          <text x="515" y="90" fill="${fluc ? "#d97706" : "#0284c7"}" font-size="13" font-weight="700" text-anchor="middle">✨ ${fluc ? "560 nm" : "480 nm"}</text>
          <text x="24" y="144" fill="var(--text-subtle)" font-size="11">${zh ? "優勢：極高靈敏度、零自發螢光背景；限制：需外加昂貴受質，較難做單細胞流式分選。" : "Pros: Zero autofluorescence, ultra-high sensitivity. Cons: Requires exogenous substrate; not suited for FACS."}</text>
        `);
      },
    },
    reporter_chromo_enz: {
      title_zh: "呈色酵素放大原理 & 植物 RUBY 甜菜紅素三步免受質生合成",
      title_en: "Chromogenic Enzyme Amplification & RUBY 3-Step Betalain Pathway",
      text_zh: "單一呈色酵素分子可連續將數千至數百萬個無色受質轉化為有色產物（LacZα/X-gal、HRP/TMB）；植物 RUBY 系統則以單一 2A 串聯卡匣同時表現 CYP76AD1、DODA 與 GT 三種酵素，將細胞內源 L-酪胺酸直接轉化為鮮紅甜菜紅素（Betanin），免除葉綠素自發螢光干擾與破壞性 GUS 染色！",
      text_en: "A single enzyme turns over thousands of dye molecules (LacZα+X-gal, HRP+TMB); the plant RUBY cassette co-expresses CYP76AD1, DODA, and GT via 2A peptides to convert endogenous L-Tyrosine into vivid red Betanin—avoiding chlorophyll autofluorescence and destructive GUS staining!",
      toggles: [{ zh: "外加受質型 (LacZ / HRP / CIAP)", en: "Exogenous Substrate (LacZ/HRP)" }, { zh: "植物免受質三步路徑 (RUBY 甜菜紅素)", en: "Substrate-Free 3-Step (RUBY Betalain)" }],
      stepNotes: [
        {
          title_zh: "外加受質催化放大（LacZα + X-gal / HRP + TMB / CIAP）",
          title_en: "Exogenous Substrate Amplification (LacZα / HRP / CIAP)",
          desc_zh: "適合藍白篩選（LacZα）、ELISA 免疫比色（HRP）與試紙型低成本生物感測器。透過酵素週轉率可將微量訊號放大 10³–10⁶ 倍。",
          desc_en: "Ideal for blue-white cloning screens (LacZα), ELISA (HRP/TMB), and paper-based biosensors with 10³–10⁶× catalytic amplification.",
        },
        {
          title_zh: "RUBY 三步甜菜紅素生合成路徑（CYP76AD1 → DODA → GT）",
          title_en: "RUBY 3-Enzyme Betalain Synthesis (CYP76AD1 → DODA → GT)",
          desc_zh: "① 細胞色素 P450 CYP76AD1 將內源 L-Tyrosine 氧化為 L-DOPA 及 cyclo-DOPA；② DODA 裂解 L-DOPA 芳香環生成甜菜醛酸（Betalamic acid）並與 cyclo-DOPA 自發縮合；③ 葡萄糖基轉移酶（GT）糖基化穩定形成鮮紅水溶性 Betanin，活體植物肉眼即清晰可見！",
          desc_en: "(1) CYP76AD1 hydroxylates endogenous L-Tyrosine into L-DOPA & cyclo-DOPA; (2) DODA cleaves L-DOPA to betalamic acid which condenses with cyclo-DOPA; (3) Glucosyltransferase (GT) stabilizes it into vivid red Betanin visible in living plants!",
        },
      ],
      tip_zh: "植物轉殖優勢：GFP 在綠色植物組織常被葉綠素紅色自發螢光淹沒，而 GUS 染色會殺死樣本；RUBY 完全免受質、免儀器、且不破壞活體植株！",
      tip_en: "Plant Advantage: Unlike GFP (masked by chlorophyll autofluorescence) or GUS (destructive staining), RUBY is non-invasive, substrate-free, and visible by naked eye.",
      renderSvg: (s, lang) => {
        const ruby = s === 1;
        const zh = lang === "zh";
        if (ruby) {
          return svgWrap(`
            <rect x="8" y="8" width="624" height="149" rx="12" fill="var(--svg-bg)" stroke="var(--border)" />
            <text x="24" y="29" fill="#be123c" font-size="12" font-weight="700">${zh ? "RUBY 單一 2A 卡匣三步酵素路徑：內源 L-Tyrosine → 鮮紅甜菜紅素 (Betanin)" : "RUBY Single 2A Cassette 3-Step Pathway: Endogenous L-Tyrosine → Vivid Red Betanin"}</text>
            <rect x="20" y="62" width="102" height="44" rx="8" fill="var(--surface-2)" stroke="var(--border)" />
            <text x="71" y="82" fill="var(--text)" font-size="10.5" font-weight="700" text-anchor="middle">L-Tyrosine</text>
            <text x="71" y="97" fill="var(--text-subtle)" font-size="9" text-anchor="middle">${zh ? "(細胞內源)" : "(Endogenous)"}</text>
            <text x="155" y="76" fill="#be123c" font-size="9.5" font-weight="700" text-anchor="middle">CYP76AD1</text>
            <text x="155" y="92" fill="#be123c" font-size="13" font-weight="700" text-anchor="middle">──→</text>
            <rect x="188" y="62" width="108" height="44" rx="8" fill="#fda4af" opacity="0.3" stroke="#f43f5e" />
            <text x="242" y="81" fill="var(--text)" font-size="10" font-weight="700" text-anchor="middle">L-DOPA /</text>
            <text x="242" y="96" fill="var(--text)" font-size="10" font-weight="700" text-anchor="middle">cyclo-DOPA</text>
            <text x="326" y="76" fill="#be123c" font-size="9.5" font-weight="700" text-anchor="middle">DODA</text>
            <text x="326" y="92" fill="#be123c" font-size="13" font-weight="700" text-anchor="middle">──→</text>
            <rect x="356" y="62" width="106" height="44" rx="8" fill="#fb7185" opacity="0.35" stroke="#e11d48" />
            <text x="409" y="81" fill="var(--text)" font-size="10" font-weight="700" text-anchor="middle">Betalamic</text>
            <text x="409" y="96" fill="var(--text)" font-size="10" font-weight="700" text-anchor="middle">acid + cyclo</text>
            <text x="488" y="76" fill="#be123c" font-size="9.5" font-weight="700" text-anchor="middle">GT</text>
            <text x="488" y="92" fill="#be123c" font-size="13" font-weight="700" text-anchor="middle">──→</text>
            <rect x="514" y="60" width="104" height="48" rx="10" fill="#be123c" />
            <text x="566" y="82" fill="#fff" font-size="11" font-weight="700" text-anchor="middle">Betanin</text>
            <text x="566" y="98" fill="#ffe4e6" font-size="9.5" text-anchor="middle">${zh ? "鮮紅活體顯色" : "Vivid Red"}</text>
            <text x="24" y="140" fill="var(--text-subtle)" font-size="10.5">${zh ? "免外加受質、免螢光顯微鏡，完美避開植物葉綠素自發螢光與破壞性 GUS 染色。" : "Zero substrate, zero microscope—bypasses plant chlorophyll autofluorescence and destructive GUS."}</text>
          `);
        }
        return svgWrap(`
          <rect x="8" y="8" width="624" height="149" rx="12" fill="var(--svg-bg)" stroke="var(--border)" />
          <text x="24" y="30" fill="#0284c7" font-size="12.5" font-weight="700">${zh ? "催化放大：1 個酵素分子 → 轉化數千個無色受質 → 高靈敏度可見顯色" : "Catalytic Amplification: 1 Enzyme → Thousands of Dye Molecules"}</text>
          <rect x="44" y="64" width="145" height="44" rx="10" fill="var(--surface-2)" stroke="var(--border)" />
          <text x="116" y="90" fill="var(--text)" font-size="11.5" font-weight="700" text-anchor="middle">X-gal / TMB / Nitrocefin</text>
          <text x="215" y="90" fill="var(--text-subtle)" font-size="18">→</text>
          <rect x="245" y="58" width="150" height="56" rx="12" fill="#0284c7" />
          <text x="320" y="90" fill="#fff" font-size="11.5" font-weight="700" text-anchor="middle">LacZα / HRP / CIAP</text>
          <text x="422" y="90" fill="var(--text-subtle)" font-size="18">→</text>
          <rect x="452" y="64" width="148" height="44" rx="10" fill="#1d4ed8" />
          <text x="526" y="90" fill="#fff" font-size="11.5" font-weight="700" text-anchor="middle">${zh ? "放大呈色產物" : "Amplified Visible Dye"}</text>
        `);
      },
    },

    // 4. Enzymes (8 sub-tabs)
    enz_dna_pol: {
      title_zh: "DNA 聚合酶催化延伸與鏈置換原理",
      title_en: "DNA Polymerase Synthesis & Strand Displacement",
      text_zh: "DNA 聚合酶以 dNTP 為原料，沿模板鏈自引子 3'-OH 進行 5'→3' 延伸。套件涵蓋 PCR 耐熱高保真酶 (KOD/Pwo/Deep Vent)、等溫擴增強鏈置換酶 (Bst/phi29，免 PCR 儀) 與修補酶 (Klenow/T4)。",
      text_en: "DNA polymerases extend primers 5'→3' using dNTPs—spanning thermostable PCR enzymes (Taq, KOD, Pwo), isothermal strand-displacing enzymes (Bst, phi29), and repair/blunting polymerases (Klenow, T4).",
      toggles: [{ zh: "PCR 熱循環延伸 (Taq/KOD)", en: "PCR Thermal Cycling" }, { zh: "等溫鏈置換擴增 (Bst/phi29)", en: "Isothermal Strand Displacement" }],
      renderSvg: (s, lang) => {
        const iso = s === 1;
        return svgWrap(`
          <rect x="8" y="8" width="624" height="149" rx="12" fill="var(--svg-bg)" stroke="var(--border)" />
          <text x="24" y="30" fill="#14b8a6" font-size="12.5" font-weight="700">${iso ? "Isothermal (30–65°C): Bst / phi29 displaces downstream strand continuously" : "PCR (72°C): 5' → 3' dNTP incorporation along denatured template"}</text>
          <line x1="50" y1="104" x2="580" y2="104" stroke="var(--svg-dna)" stroke-width="5" />
          <line x1="80" y1="84" x2="310" y2="84" stroke="#14b8a6" stroke-width="5" />
          ${iso ? `<path d="M 330 84 Q 380 44, 480 48" fill="none" stroke="#f59e0b" stroke-width="4" />` : ""}
          <ellipse cx="320" cy="90" rx="34" ry="18" fill="#0d9488" />
          <text x="320" y="94" fill="#fff" font-size="11" font-weight="700" text-anchor="middle">${iso ? "Bst/phi29" : "DNA Pol"}</text>
          <text x="460" y="128" fill="var(--text-subtle)" font-size="11">3' ← Template ← 5'</text>
        `);
      },
    },
    enz_rna_pol_rt: {
      title_zh: "RNA 聚合酶 (IVT) 與反轉錄酶 (cDNA) 雙向轉換原理",
      title_en: "Phage RNA Polymerases (IVT) & Reverse Transcriptases",
      text_zh: "T7 / T3 / SP6 噬菌體 RNA 聚合酶專一辨識短啟動子並高速合成大量 mRNA/sgRNA；M-MLV (RNase H-) 與 Tth 反轉錄酶則以 RNA 為模板反轉錄合成 cDNA，為 RT-PCR 與診斷核心。",
      text_en: "T7/T3/SP6 RNAPs synthesize abundant mRNA/sgRNA from compact phage promoters; M-MLV (RNase H-) and Tth RTs convert RNA templates into cDNA for RT-PCR and diagnostics.",
      toggles: [{ zh: "體外轉錄 DNA → RNA (T7/T3/SP6)", en: "IVT: DNA → RNA" }, { zh: "反轉錄 RNA → cDNA (M-MLV/Tth)", en: "RT: RNA → cDNA" }],
      renderSvg: (s, lang) => {
        const rt = s === 1;
        return svgWrap(`
          <rect x="8" y="8" width="624" height="149" rx="12" fill="var(--svg-bg)" stroke="var(--border)" />
          <text x="24" y="30" fill="#0ea5e9" font-size="12.5" font-weight="700">${rt ? "RNA Template → M-MLV / Tth Reverse Transcriptase → Complementary DNA (cDNA)" : "T7/T3/SP6 Promoter DNA → Phage RNA Polymerase → High-Yield mRNA / sgRNA"}</text>
          <rect x="54" y="68" width="145" height="40" rx="8" fill="${rt ? "#ec4899" : "#334155"}" /><text x="126" y="92" fill="#fff" font-size="12" font-weight="700" text-anchor="middle">${rt ? "RNA Template" : "dsDNA Template"}</text>
          <text x="225" y="93" fill="var(--text-subtle)" font-size="20">→</text>
          <rect x="255" y="60" width="135" height="56" rx="28" fill="#0ea5e9" /><text x="322" y="92" fill="#fff" font-size="11.5" font-weight="700" text-anchor="middle">${rt ? "M-MLV / Tth RT" : "T7 / T3 / SP6"}</text>
          <text x="415" y="93" fill="var(--text-subtle)" font-size="20">→</text>
          <rect x="445" y="68" width="145" height="40" rx="8" fill="${rt ? "#10b981" : "#ec4899"}" /><text x="517" y="92" fill="#fff" font-size="12" font-weight="700" text-anchor="middle">${rt ? "cDNA" : "mRNA / sgRNA"}</text>
        `);
      },
    },
    enz_restriction_mtase: {
      title_zh: "限制-修飾系統 (Restriction-Modification)：切割與甲基化保護",
      title_en: "Restriction-Modification: DNA Cleavage & Methylation Protection",
      text_zh: "在細菌中重組生產限制酶 (如 Eco31I/BsaI, EcoRI, SapI) 若無保護，限制酶會切碎宿主自身染色體導致致死！因此套件同步收錄對應之保護性甲基轉移酶 (MTase)，預先將宿主 DNA 甲基化即可安全高量表達限制酶。",
      text_en: "Expressing a restriction enzyme (Eco31I/BsaI, EcoRI, SapI) in E. coli without protection cleaves the host chromosome! Co-expressing the cognate methyltransferase (MTase) methylates host DNA to enable safe enzyme production.",
      toggles: [{ zh: "未甲基化 DNA → 專一切割", en: "Unmethylated → Cleaved" }, { zh: "MTase 甲基化保護 → 宿主存活", en: "Methylated → Protected" }],
      renderSvg: (s, lang) => {
        const prot = s === 1;
        return svgWrap(`
          <rect x="8" y="8" width="624" height="149" rx="12" fill="var(--svg-bg)" stroke="var(--border)" />
          <text x="24" y="30" fill="${prot ? "#10b981" : "#ef4444"}" font-size="12.5" font-weight="700">${prot ? "Host DNA + Cognate MTase (CH₃) → Shielded from Restriction Endonuclease" : "Unmethylated Target DNA → Specific Cleavage into Sticky/Blunt Ends"}</text>
          <line x1="60" y1="98" x2="${prot ? 580 : 295}" y2="98" stroke="var(--svg-dna)" stroke-width="6" />
          ${!prot ? `<line x1="335" y1="98" x2="580" y2="98" stroke="var(--svg-dna)" stroke-width="6" /><text x="315" y="102" fill="#ef4444" font-size="22" text-anchor="middle">✂</text>` : `<circle cx="315" cy="78" r="14" fill="#10b981" /><text x="315" y="82" fill="#fff" font-size="9.5" font-weight="700" text-anchor="middle">CH₃</text><text x="315" y="132" fill="#10b981" font-size="11.5" font-weight="700" text-anchor="middle">✓ Protected Host Genome</text>`}
        `);
      },
    },
    enz_ligase_recomb: {
      title_zh: "DNA/RNA 連接酶與 Lambda Red 同源重組原理",
      title_en: "Nucleic Acid Ligases & Lambda Red Recombineering",
      text_zh: "DNA 連接酶 (T4, Taq, Tth, Pfu) 消耗 ATP 或 NAD⁺ 催化 5'-磷酸基與 3'-羥基形成磷酸二酯鍵，封合 Golden Gate / Gibson 切口；Lambda Red (Exo/Bet/Gam) 則可利用短同源臂直接編輯大腸桿菌染色體。",
      text_en: "Ligases (T4, Taq, Tth, Pfu) seal 5'-P to 3'-OH nicks in Golden Gate/Gibson assembly; Lambda Red (Exo/Bet/Gam) enables short-homology chromosomal recombineering in E. coli.",
      toggles: [{ zh: "切口狀態 (Nick)", en: "Nick / Sticky Ends" }, { zh: "連接完成 (Sealed)", en: "Phosphodiester Sealed" }],
      renderSvg: (s, lang) => {
        const sealed = s === 1;
        return svgWrap(`
          <rect x="8" y="8" width="624" height="149" rx="12" fill="var(--svg-bg)" stroke="var(--border)" />
          <text x="24" y="30" fill="#6366f1" font-size="12.5" font-weight="700">${sealed ? "Ligase + ATP/NAD⁺ → Seamless Phosphodiester Bond Formed" : "3'-OH & 5'-PO₄ Adjacent Nick Awaiting Ligation"}</text>
          <line x1="60" y1="96" x2="${sealed ? 580 : 300}" y2="96" stroke="#6366f1" stroke-width="6" />
          ${!sealed ? `<line x1="335" y1="96" x2="580" y2="96" stroke="#0ea5e9" stroke-width="6" /><text x="318" y="76" fill="#f59e0b" font-size="11" font-weight="700" text-anchor="middle">3'-OH | 5'-P</text>` : `<circle cx="318" cy="96" r="10" fill="#10b981" /><text x="318" y="68" fill="#10b981" font-size="12" font-weight="700" text-anchor="middle">✓ Covalently Sealed</text>`}
        `);
      },
    },
    enz_nuclease_mod: {
      title_zh: "核酸外切/內切修飾酶與 SSB 輔助蛋白原理",
      title_en: "Nucleases, End-Modifying Enzymes & SSBs",
      text_zh: "T5 外切酶自 5'→3' 回切產生單股重疊區，為 Gibson Assembly 三酵素核心之一；T7EI 專一辨識切割異源雙股錯配（檢測 CRISPR 編輯效率）；T4 PNK / CIP 負責 5' 端磷酸化與去磷酸化；ETSSB 保護單股模板提升擴增效率。",
      text_en: "T5 Exonuclease chews back 5'→3' for Gibson Assembly; T7EI cleaves heteroduplex mismatches to assay CRISPR editing; T4 PNK/CIP modify 5'-phosphates; ETSSB stabilizes ssDNA.",
      toggles: [{ zh: "T5 Exo 5'→3' 回切 (Gibson)", en: "T5 Exo Chew-Back (Gibson)" }, { zh: "T7EI 錯配偵測切割", en: "T7EI Mismatch Cleavage" }],
      renderSvg: (s, lang) => {
        const t7 = s === 1;
        return svgWrap(`
          <rect x="8" y="8" width="624" height="149" rx="12" fill="var(--svg-bg)" stroke="var(--border)" />
          <text x="24" y="30" fill="#14b8a6" font-size="12.5" font-weight="700">${t7 ? "T7 Endonuclease I: Recognizes & Cleaves Indel Mismatch Bulges" : "T5 Exonuclease: 5'→3' Chew-Back Exposes Complementary Overlaps"}</text>
          ${t7 ? `<path d="M 80 86 L 280 86 Q 315 58, 350 86 L 560 86" fill="none" stroke="#f43f5e" stroke-width="4" /><line x1="80" y1="106" x2="560" y2="106" stroke="var(--svg-dna)" stroke-width="4" /><text x="315" y="54" fill="#ef4444" font-size="12" font-weight="700" text-anchor="middle">✂ T7EI Cut</text>`
               : `<line x1="80" y1="84" x2="260" y2="84" stroke="#14b8a6" stroke-width="5" /><line x1="80" y1="104" x2="360" y2="104" stroke="#14b8a6" stroke-width="5" /><line x1="270" y1="84" x2="560" y2="84" stroke="#6366f1" stroke-width="5" stroke-dasharray="6 4" /><text x="315" y="132" fill="#14b8a6" font-size="11.5" font-weight="700" text-anchor="middle">Exposed 3' Single-Stranded Overlap Anneals Seamlessly</text>`}
        `);
      },
    },
    enz_protease: {
      title_zh: "特異性蛋白酶 (TEV / SUMO) 精準切除純化標籤原理",
      title_en: "Site-Specific Proteases (TEV / SUMO) Tag Removal",
      text_zh: "重組蛋白常融合 His / MBP / SUMO 標籤以利親和層析與助溶。純化後加入 TEV 蛋白酶（辨識 ENLYFQ↓S）或 SUMO 蛋白酶（辨識 SUMO 三級結構，不留任何多餘胺基酸），即可釋放天然目標蛋白。",
      text_en: "After affinity purification, TEV protease (ENLYFQ↓S) or SUMO protease (recognizing SUMO tertiary fold with zero N-terminal scar) cleanly cleaves off the fusion tag.",
      toggles: [{ zh: "切割前：融合標籤蛋白", en: "Before Cleavage (Tagged)" }, { zh: "切割後：釋放天然目標蛋白", en: "After Cleavage (Native)" }],
      renderSvg: (s, lang) => {
        const cut = s === 1;
        return svgWrap(`
          <rect x="8" y="8" width="624" height="149" rx="12" fill="var(--svg-bg)" stroke="var(--border)" />
          <text x="24" y="30" fill="#ec4899" font-size="12.5" font-weight="700">${cut ? "Cleaved: Pure Native Target Protein + Removed His/SUMO Tag" : "Fusion Protein: His/SUMO Tag — Cleavage Site — Target Protein"}</text>
          <rect x="${cut ? 65 : 130}" y="68" width="120" height="42" rx="10" fill="#8b5cf6" /><text x="${cut ? 125 : 190}" y="93" fill="#fff" font-size="11.5" font-weight="700" text-anchor="middle">His / SUMO Tag</text>
          <text x="285" y="96" fill="#ef4444" font-size="22" text-anchor="middle">${cut ? "✂" : "—"}</text>
          <rect x="${cut ? 345 : 310}" y="68" width="210" height="42" rx="10" fill="#10b981" /><text x="${cut ? 450 : 415}" y="93" fill="#fff" font-size="11.5" font-weight="700" text-anchor="middle">Native Target Protein</text>
        `);
      },
    },
    enz_plastic: {
      title_zh: "IsPETase / BHETase 塑膠雙酵素四步催化機轉",
      title_en: "4-Step Molecular Catalysis of PET Plastic Depolymerization (IsPETase + BHETase)",
      text_zh: "IsPETase 屬於絲胺酸水解酶家族，以較寬敞的疏水性活性裂縫（W185 擺動 + S238F）在溫和條件（30–50°C）下鎖定結晶態 PET 聚酯並以 Ser160–His237–Asp206 催化三聯體切斷酯鍵；套件中的 BHETase 1 再協同將中間產物完全單體化為對苯二甲酸 (TPA) 與乙二醇 (EG)。",
      text_en: "IsPETase is a serine hydrolase whose wide hydrophobic active cleft (wobbling W185 + S238F) binds crystalline PET at mild temperatures (30–50°C) and cleaves ester bonds via a Ser160–His237–Asp206 catalytic triad; BHETase 1 then depolymerizes intermediates completely into TPA + EG monomers.",
      toggles: [
        { zh: "步驟 1：疏水裂縫結合 PET", en: "Step 1: PET Binding" },
        { zh: "步驟 2：催化三聯體親核攻擊", en: "Step 2: Acyl-Enzyme" },
        { zh: "步驟 3：水分子去醯基化釋放", en: "Step 3: Deacylation" },
        { zh: "步驟 4：BHETase 完全單體化", en: "Step 4: BHETase Synergy" },
      ],
      stepNotes: [
        {
          title_zh: "Step 1：W185 擺動與疏水性活性裂縫鎖定結晶態 PET 鏈",
          title_en: "Step 1: Wobbling W185 & Wide Hydrophobic Cleft Bind Solid PET",
          desc_zh: "IsPETase 的活性裂縫比傳統角質酶寬 3 倍，高度靈活的 Trp185 透過 π–π 堆積與 PET 苯環貼合，工程突變 S238F / W159H 進一步縮小並最佳化受質結合口袋，顯著提升對結晶態 PET 薄膜的親和力。",
          desc_en: "IsPETase's active cleft is 3× wider than classic cutinases; flexible Trp185 π-stacks with PET aromatic rings, while engineered S238F/W159H mutations optimize substrate docking on crystalline PET.",
        },
        {
          title_zh: "Step 2：Ser160–His237–Asp206 催化三聯體親核攻擊形成醯基中間體",
          title_en: "Step 2: Ser160–His237–Asp206 Catalytic Triad Forms Acyl-Enzyme Intermediate",
          desc_zh: "Asp206 穩定 His237 並奪取 Ser160 羥基質子，活化的 Ser160-O⁻ 親核攻擊 PET 酯鍵羰基碳（氧陰離子洞穩定過渡態），切斷聚酯主鏈、釋放一段醇端短鏈並形成共價「醯基-酵素中間體」。",
          desc_en: "Asp206 polarizes His237 to deprotonate Ser160; activated Ser160-O⁻ attacks the PET ester carbonyl (stabilized by the oxyanion hole), cleaving the polymer chain into a covalent acyl-enzyme intermediate.",
        },
        {
          title_zh: "Step 3：水分子去醯基化釋放 MHET / BHET 並再生催化中心",
          title_en: "Step 3: Water-Mediated Deacylation Releases MHET / BHET",
          desc_zh: "His237 活化一個水分子進行第二次親核攻擊，切斷 Ser160 與對苯二甲醯基的共價鍵，釋放出單羥乙基對苯二甲酸酯 (MHET) 與雙羥乙基對苯二甲酸酯 (BHET)，同時再生游離 Ser160 進入下一輪催化。",
          desc_en: "His237 activates a water molecule to hydrolyze the acyl-enzyme bond, releasing soluble MHET/BHET oligomers and regenerating free Ser160 for the next turnover.",
        },
        {
          title_zh: "Step 4：BHETase 1 協同完全單體化（TPA + EG）解除產物抑制",
          title_en: "Step 4: BHETase 1 Complete Monomerization (TPA + EG) Relieves Product Inhibition",
          desc_zh: "大量累積的 BHET/MHET 會回饋抑制 IsPETase 活性。雙酵素共表現加入 BHETase 1，迅速將 BHET → MHET → 對苯二甲酸 (TPA) + 乙二醇 (EG) 單體，大幅加速降解速率並支援閉環再生或微生物轉化！",
          desc_en: "Accumulated BHET/MHET inhibits IsPETase. Co-expressing BHETase 1 rapidly converts BHET → MHET → TPA + EG monomers, relieving feedback inhibition and enabling circular upcycling.",
        },
      ],
      tip_zh: "突變體選用指南：野生型 IsPETase 最適溫 ~30–37°C；追求更高活性與耐熱度優先選 W159H/S238F 雙突變或 5× 熱穩定突變體；若於 55–65°C 高溫反應可選用嗜熱角質酶 TfCut2。",
      tip_en: "Mutant Selection: WT IsPETase peaks at 30–37°C; pick W159H/S238F or 5× thermostable mutants for higher crystallinity/stability, or thermophilic TfCut2 for 55–65°C reactions.",
      renderSvg: (s, lang) => {
        const zh = lang === "zh";
        if (s === 0) {
          return svgWrap(`
            <rect x="8" y="8" width="624" height="149" rx="12" fill="var(--svg-bg)" stroke="var(--border)" />
            <text x="24" y="29" fill="#10b981" font-size="12" font-weight="700">${zh ? "Step 1：IsPETase 寬闊疏水活性裂縫（W185 / S238F）π–π 堆積鎖定 PET 主鏈" : "Step 1: Wide Hydrophobic Cleft (W185 / S238F) Binds Crystalline PET Chain"}</text>
            <path d="M 36 74 L 150 74 L 185 58 L 245 58 L 280 74 L 385 74 L 420 58 L 480 58 L 515 74 L 604 74" fill="none" stroke="#64748b" stroke-width="4" />
            <rect x="188" y="48" width="54" height="22" rx="11" fill="#0ea5e9" /><text x="215" y="63" fill="#fff" font-size="9.5" font-weight="700" text-anchor="middle">TPA環</text>
            <rect x="292" y="63" width="84" height="22" rx="6" fill="#f59e0b" /><text x="334" y="78" fill="#fff" font-size="9.5" font-weight="700" text-anchor="middle">C(=O)–O 酯鍵</text>
            <rect x="423" y="48" width="54" height="22" rx="11" fill="#0ea5e9" /><text x="450" y="63" fill="#fff" font-size="9.5" font-weight="700" text-anchor="middle">TPA環</text>
            <path d="M 160 124 Q 334 86, 508 124" fill="none" stroke="#10b981" stroke-width="3" stroke-dasharray="5 3" />
            <rect x="195" y="102" width="86" height="24" rx="8" fill="#10b981" /><text x="238" y="118" fill="#fff" font-size="10" font-weight="700" text-anchor="middle">Trp185 (π-π)</text>
            <rect x="385" y="102" width="96" height="24" rx="8" fill="#059669" /><text x="433" y="118" fill="#fff" font-size="10" font-weight="700" text-anchor="middle">S238F Pocket</text>
            <text x="24" y="145" fill="var(--text-subtle)" font-size="10.5">${zh ? "PET 酯鍵精準對齊下方催化三聯體（Ser160–His237–Asp206）。" : "PET ester bond aligns directly above the Ser160–His237–Asp206 catalytic triad."}</text>
          `);
        }
        if (s === 1) {
          return svgWrap(`
            <rect x="8" y="8" width="624" height="149" rx="12" fill="var(--svg-bg)" stroke="var(--border)" />
            <text x="24" y="29" fill="#f59e0b" font-size="12" font-weight="700">${zh ? "Step 2：Ser160–His237–Asp206 親核攻擊酯鍵羰基 → 形成醯基-酵素中間體" : "Step 2: Ser160–His237–Asp206 Nucleophilic Attack → Acyl-Enzyme Intermediate"}</text>
            <rect x="52" y="50" width="166" height="36" rx="8" fill="#0ea5e9" /><text x="135" y="72" fill="#fff" font-size="10.5" font-weight="700" text-anchor="middle">PET–C(=O)– [Acyl]</text>
            <text x="248" y="74" fill="#ef4444" font-size="20" font-weight="700" text-anchor="middle">✂</text>
            <rect x="280" y="50" width="146" height="36" rx="8" fill="#94a3b8" /><text x="353" y="72" fill="#fff" font-size="10.5" font-weight="700" text-anchor="middle">HO–CH₂CH₂–PET ↗</text>
            <rect x="444" y="46" width="168" height="44" rx="8" fill="#f59e0b" opacity="0.18" stroke="#f59e0b" />
            <text x="528" y="65" fill="#d97706" font-size="10.5" font-weight="700" text-anchor="middle">${zh ? "氧陰離子洞穩定過渡態" : "Oxyanion Hole"}</text>
            <text x="528" y="81" fill="var(--text-subtle)" font-size="9.5" text-anchor="middle">Tyr87 / Met161 NH</text>
            <!-- Triad -->
            <rect x="92" y="102" width="100" height="26" rx="8" fill="#ef4444" /><text x="142" y="119" fill="#fff" font-size="10.5" font-weight="700" text-anchor="middle">Ser160–O⁻ ↑</text>
            <rect x="218" y="102" width="96" height="26" rx="8" fill="#8b5cf6" /><text x="266" y="119" fill="#fff" font-size="10.5" font-weight="700" text-anchor="middle">His237 (H⁺)</text>
            <rect x="340" y="102" width="96" height="26" rx="8" fill="#6366f1" /><text x="388" y="119" fill="#fff" font-size="10.5" font-weight="700" text-anchor="middle">Asp206 (−)</text>
            <text x="24" y="145" fill="var(--text-subtle)" font-size="10.5">${zh ? "Ser160 共價鍵結對苯二甲醯基，同時釋放下游醇端聚酯短鏈。" : "Ser160 forms a covalent acyl-enzyme bond while releasing the alcohol-terminated fragment."}</text>
          `);
        }
        if (s === 2) {
          return svgWrap(`
            <rect x="8" y="8" width="624" height="149" rx="12" fill="var(--svg-bg)" stroke="var(--border)" />
            <text x="24" y="29" fill="#0ea5e9" font-size="12" font-weight="700">${zh ? "Step 3：水分子去醯基化釋放水溶性 MHET / BHET 並再生催化三聯體" : "Step 3: Water-Mediated Deacylation Releases MHET / BHET & Regenerates Ser160"}</text>
            <rect x="36" y="58" width="150" height="44" rx="8" fill="#f59e0b" opacity="0.22" stroke="#f59e0b" stroke-width="2" />
            <text x="111" y="84" fill="#d97706" font-size="11" font-weight="700" text-anchor="middle">Acyl–Ser160</text>
            <circle cx="242" cy="80" r="24" fill="#0ea5e9" /><text x="242" y="84" fill="#fff" font-size="11" font-weight="700" text-anchor="middle">+ H₂O</text>
            <text x="298" y="86" fill="#0ea5e9" font-size="18" font-weight="700">→</text>
            <rect x="330" y="58" width="136" height="44" rx="8" fill="#0ea5e9" /><text x="398" y="84" fill="#fff" font-size="11.5" font-weight="700" text-anchor="middle">MHET / BHET</text>
            <rect x="482" y="58" width="132" height="44" rx="8" fill="#10b981" /><text x="548" y="84" fill="#fff" font-size="11" font-weight="700" text-anchor="middle">Ser160–OH ↻</text>
            <text x="24" y="140" fill="var(--text-subtle)" font-size="10.5">${zh ? "催化中心完全再生進入下一輪水解，但累積的 BHET/MHET 需交由步驟 4 的 BHETase 解除抑制。" : "Catalytic triad regenerates cleanly; next, BHETase 1 clears accumulated BHET/MHET."}</text>
          `);
        }
        return svgWrap(`
          <rect x="8" y="8" width="624" height="149" rx="12" fill="var(--svg-bg)" stroke="var(--border)" />
          <text x="24" y="29" fill="#10b981" font-size="12" font-weight="700">${zh ? "Step 4：IsPETase + BHETase 1 雙酵素協同 → 完全單體化為 TPA + EG（解除抑制）" : "Step 4: IsPETase + BHETase 1 Synergy → Complete Monomerization (TPA + EG)"}</text>
          <rect x="24" y="64" width="122" height="44" rx="8" fill="#475569" /><text x="85" y="90" fill="#fff" font-size="11.5" font-weight="700" text-anchor="middle">PET Polymer</text>
          <text x="196" y="80" fill="#10b981" font-size="10.5" font-weight="700" text-anchor="middle">IsPETase</text>
          <text x="196" y="96" fill="#10b981" font-size="13" font-weight="700" text-anchor="middle">──→</text>
          <rect x="246" y="64" width="126" height="44" rx="8" fill="#0ea5e9" /><text x="309" y="90" fill="#fff" font-size="11.5" font-weight="700" text-anchor="middle">BHET / MHET</text>
          <text x="422" y="80" fill="#10b981" font-size="10.5" font-weight="700" text-anchor="middle">BHETase 1</text>
          <text x="422" y="96" fill="#10b981" font-size="13" font-weight="700" text-anchor="middle">──→</text>
          <rect x="472" y="64" width="144" height="44" rx="8" fill="#10b981" /><text x="544" y="90" fill="#fff" font-size="11.5" font-weight="700" text-anchor="middle">TPA + EG Monomers</text>
          <text x="24" y="140" fill="var(--text-subtle)" font-size="10.5">${zh ? "產物 TPA 與 EG 可直接純化再聚合為新 PET，或接入微生物代謝路徑升級再造高值化學品。" : "TPA + EG monomers can be repolymerized into virgin PET or upcycled via microbial pathways."}</text>
        `);
      },
    },
    enz_other: {
      title_zh: "分子伴侶 (Kar2p / PDI1) 與功能輔助酵素原理",
      title_en: "ER Folding Chaperones (Kar2p / PDI1) & Functional Enzymes",
      text_zh: "在酵母 (P. pastoris / S. cerevisiae) 過量分泌異源蛋白時易引發內質網摺疊壓力；共同表現 Kar2p (BiP 伴侶) 與 PDI1 (雙硫鍵異構酶) 可顯著提升正確摺疊與分泌產率。",
      text_en: "Co-expressing ER chaperones Kar2p (BiP) and PDI1 (protein disulfide isomerase) alleviates folding stress and dramatically boosts heterologous protein secretion in yeast.",
      toggles: [{ zh: "無分子伴侶 (摺疊壓力)", en: "Without Chaperones" }, { zh: "+ Kar2p / PDI1 (正確摺疊分泌)", en: "+ Kar2p / PDI1 Folding" }],
      renderSvg: (s, lang) => {
        const ok = s === 1;
        return svgWrap(`
          <rect x="8" y="8" width="624" height="149" rx="12" fill="var(--svg-bg)" stroke="var(--border)" />
          <text x="24" y="30" fill="#14b8a6" font-size="12.5" font-weight="700">${ok ? "Kar2p + PDI1 catalyze correct disulfide bonds → High Secretion Yield" : "Misfolded nascent polypeptides trigger ER stress & low yield"}</text>
          <rect x="60" y="66" width="160" height="44" rx="10" fill="#64748b" /><text x="140" y="92" fill="#fff" font-size="11.5" font-weight="700" text-anchor="middle">Nascent Polypeptide</text>
          <text x="255" y="92" fill="var(--text-subtle)" font-size="18">→</text>
          <rect x="290" y="62" width="140" height="52" rx="12" fill="${ok ? "#14b8a6" : "#f43f5e"}" /><text x="360" y="92" fill="#fff" font-size="11.5" font-weight="700" text-anchor="middle">${ok ? "Kar2p + PDI1" : "ER Aggregation"}</text>
          <text x="458" y="92" fill="var(--text-subtle)" font-size="18">→</text>
          <circle cx="530" cy="88" r="28" fill="${ok ? "#10b981" : "#94a3b8"}" /><text x="530" y="92" fill="#fff" font-size="10.5" font-weight="700" text-anchor="middle">${ok ? "Secreted" : "Degraded"}</text>
        `);
      },
    },

    // 5. CRISPR (3 sub-tabs)
    cas_nuclease: {
      title_zh: "SpCas9 / Nickase / AcrIIA2 與 LwCas13a (SHERLOCK) 分子切割機轉",
      title_en: "SpCas9, Nickase, AcrIIA2 Off-Switch & LwCas13a (SHERLOCK) Mechanisms",
      text_zh: "hSpCas9 先掃描 5'-NGG-3' PAM 展開 R-loop，再以 RuvC 與 HNH 雙域產生雙股斷裂 (DSB)；突變單域的 D10A/H840A 切口酶大幅降低脫靶；AcrIIA2 模擬 dsDNA 封鎖 PAM 關閉活性；hLwCas13a 則專一辨識 ssRNA 並啟動 HEPN 附帶切割（Collateral Cleavage）放大診斷訊號！",
      text_en: "hSpCas9 scans 5'-NGG-3' PAMs to form an R-loop and cleaves both strands via RuvC + HNH; D10A/H840A nickases cut a single strand; AcrIIA2 mimics dsDNA to plug the PAM cleft; hLwCas13a targets ssRNA and unleashes HEPN collateral cleavage for SHERLOCK diagnostics!",
      toggles: [
        { zh: "步驟 1：PAM 掃描與 R-loop", en: "1: PAM Scan & R-loop" },
        { zh: "步驟 2：RuvC/HNH 切割 vs Nickase", en: "2: DSB vs. Nickase" },
        { zh: "步驟 3：AcrIIA2 封鎖關閉", en: "3: AcrIIA2 Off-Switch" },
        { zh: "步驟 4：Cas13a 附帶切割 (SHERLOCK)", en: "4: Cas13a SHERLOCK" },
      ],
      stepNotes: [
        {
          title_zh: "Step 1：SpCas9 辨識 5'-NGG-3' PAM 並展開目標 DNA 形成 R-loop",
          title_en: "Step 1: SpCas9 Scans 5'-NGG-3' PAM & Unwinds Target DNA into R-loop",
          desc_zh: "Cas9–sgRNA 複合體先以 PAM 交互作用域鎖定 5'-NGG-3'，隨即局部解旋雙股 DNA，由 20-nt sgRNA 種子區（Seed region）逐鹼基配對檢驗互補性，形成穩定的 RNA–DNA R-loop。",
          desc_en: "The Cas9–sgRNA ribonucleoprotein locks onto 5'-NGG-3' PAM, locally unwinds the duplex, and zippers the 20-nt sgRNA spacer from the PAM-proximal seed region to form an R-loop.",
        },
        {
          title_zh: "Step 2：RuvC + HNH 雙股切割 (DSB) vs. D10A / H840A 單股切口 (Nickase)",
          title_en: "Step 2: RuvC + HNH Blunt DSB vs. D10A / H840A Single-Strand Nickase",
          desc_zh: "野生型 SpCas9 的 HNH 域切目標股、RuvC 域切非目標股，於 PAM 上游 3 bp 產生平末端 DSB；突變 D10A（關 RuvC）或 H840A（關 HNH）則轉為單股切口酶，雙切口配對可降低 50–1,000× 脫靶！",
          desc_en: "WT SpCas9 uses HNH (target strand) and RuvC (non-target strand) to create a blunt DSB 3 bp upstream of PAM. Mutating D10A or H840A produces a nickase for paired-nicking (50–1,000× fewer off-targets) or base/prime editing.",
        },
        {
          title_zh: "Step 3：Anti-CRISPR (AcrIIA2) 模擬 dsDNA 封鎖 PAM 口袋",
          title_en: "Step 3: Anti-CRISPR (AcrIIA2) DNA Mimicry Plugs PAM Pocket",
          desc_zh: "噬菌體抑制蛋白 AcrIIA2 具備與雙股 DNA 相似的負電表面幾何結構，直接塞入 SpCas9 的 PAM 辨識裂縫，在完成編輯後立即關閉 Cas9 活性，大幅減少長期表達帶來的脫靶累積。",
          desc_en: "Phage AcrIIA2 mimics dsDNA negative-charge geometry to plug SpCas9's PAM recognition cleft, halting editing on demand to prevent prolonged off-target accumulation.",
        },
        {
          title_zh: "Step 4：LwCas13a (SHERLOCK) 靶向 ssRNA 與 HEPN 附帶切割訊號放大",
          title_en: "Step 4: LwCas13a (SHERLOCK) Target ssRNA & HEPN Collateral Cleavage",
          desc_zh: "LwCas13a 不切 DNA，而是以 crRNA 辨識特定病毒/病原體 ssRNA（不需 NGG PAM，僅偏好 3' 非 G PFS）。一旦結合目標 RNA，其雙 HEPN 催化域立刻構型活化，無差別瘋狂切碎周圍螢光淬滅 RNA 探針（FQ-Reporter），將極微量 RNA 放大為強烈螢光或側流試紙條訊號！",
          desc_en: "LwCas13a recognizes target ssRNA via crRNA (no NGG PAM required). Target binding allosterically activates its dual HEPN nuclease domains to indiscriminately cleave nearby quenched fluorescent RNA reporters (collateral cleavage), amplifying attomolar RNA into bright SHERLOCK readouts!",
        },
      ],
      tip_zh: "診斷與編輯選用：DNA 敲除/敲入選 hSpCas9；低脫靶或鹼基/引導編輯選 D10A/H840A Nickase；免 PCR 儀病原體 RNA 快篩（SHERLOCK）選 hLwCas13a。",
      tip_en: "Selection Guide: Use hSpCas9 for DNA knockouts, D10A/H840A Nickase for low-off-target/base editing, and hLwCas13a for SHERLOCK RNA diagnostics.",
      renderSvg: (s, lang) => {
        const zh = lang === "zh";
        if (s === 0) {
          return svgWrap(`
            <rect x="8" y="8" width="624" height="149" rx="12" fill="var(--svg-bg)" stroke="var(--border)" />
            <text x="24" y="29" fill="#0ea5e9" font-size="12" font-weight="700">${zh ? "Step 1：SpCas9–sgRNA 掃描 5'-NGG-3' PAM 並展開目標雙股形成 R-loop" : "Step 1: SpCas9–sgRNA Scans 5'-NGG-3' PAM & Unwinds Duplex into R-loop"}</text>
            <line x1="40" y1="84" x2="180" y2="84" stroke="var(--svg-dna)" stroke-width="4" />
            <line x1="40" y1="104" x2="180" y2="104" stroke="var(--svg-dna)" stroke-width="4" />
            <path d="M 180 84 Q 280 46, 380 84" fill="none" stroke="var(--svg-dna)" stroke-width="4" />
            <path d="M 180 104 Q 280 128, 380 104" fill="none" stroke="var(--svg-dna)" stroke-width="4" />
            <path d="M 192 92 Q 280 112, 368 92" fill="none" stroke="#10b981" stroke-width="4" />
            <text x="280" y="90" fill="#10b981" font-size="10.5" font-weight="700" text-anchor="middle">20-nt sgRNA (R-loop)</text>
            <line x1="380" y1="84" x2="585" y2="84" stroke="var(--svg-dna)" stroke-width="4" />
            <line x1="380" y1="104" x2="585" y2="104" stroke="var(--svg-dna)" stroke-width="4" />
            <rect x="394" y="74" width="64" height="40" rx="6" fill="#f59e0b" opacity="0.28" stroke="#f59e0b" stroke-width="2" />
            <text x="426" y="98" fill="#d97706" font-size="11" font-weight="700" text-anchor="middle">5'-NGG</text>
            <text x="24" y="143" fill="var(--text-subtle)" font-size="10.5">${zh ? "PAM 辨識是啟動解旋的必要前提，無 5'-NGG 序列則 Cas9 不會停留切割。" : "PAM recognition licenses duplex unwinding; without 5'-NGG, Cas9 rapidly dissociates."}</text>
          `);
        }
        if (s === 1) {
          return svgWrap(`
            <rect x="8" y="8" width="624" height="149" rx="12" fill="var(--svg-bg)" stroke="var(--border)" />
            <text x="24" y="29" fill="#f59e0b" font-size="12" font-weight="700">${zh ? "Step 2：RuvC + HNH 雙股平切 (DSB) vs. D10A / H840A 單股切口 (Nickase)" : "Step 2: RuvC + HNH Blunt DSB vs. D10A / H840A Single-Strand Nickase"}</text>
            <rect x="24" y="46" width="286" height="82" rx="10" fill="var(--surface-2)" stroke="var(--border)" />
            <text x="167" y="65" fill="#ef4444" font-size="11" font-weight="700" text-anchor="middle">WT SpCas9 (RuvC + HNH → DSB)</text>
            <line x1="42" y1="86" x2="152" y2="86" stroke="var(--svg-dna)" stroke-width="4" /><line x1="182" y1="86" x2="290" y2="86" stroke="var(--svg-dna)" stroke-width="4" />
            <line x1="42" y1="106" x2="152" y2="106" stroke="var(--svg-dna)" stroke-width="4" /><line x1="182" y1="106" x2="290" y2="106" stroke="var(--svg-dna)" stroke-width="4" />
            <text x="167" y="101" fill="#ef4444" font-size="18" text-anchor="middle">✂</text>
            <rect x="330" y="46" width="286" height="82" rx="10" fill="var(--surface-2)" stroke="#10b981" />
            <text x="473" y="65" fill="#10b981" font-size="11" font-weight="700" text-anchor="middle">Cas9n (D10A / H840A → Single Nick)</text>
            <line x1="348" y1="86" x2="458" y2="86" stroke="var(--svg-dna)" stroke-width="4" /><line x1="488" y1="86" x2="596" y2="86" stroke="var(--svg-dna)" stroke-width="4" />
            <line x1="348" y1="106" x2="596" y2="106" stroke="var(--svg-dna)" stroke-width="4" />
            <text x="473" y="88" fill="#10b981" font-size="16" text-anchor="middle">✂</text>
            <text x="473" y="121" fill="var(--text-subtle)" font-size="9.5" text-anchor="middle">${zh ? "雙切口配對降低 50–1000× 脫靶" : "Paired nicking cuts off-targets 50–1000×"}</text>
          `);
        }
        if (s === 2) {
          return svgWrap(`
            <rect x="8" y="8" width="624" height="149" rx="12" fill="var(--svg-bg)" stroke="var(--border)" />
            <text x="24" y="29" fill="#ef4444" font-size="12" font-weight="700">${zh ? "Step 3：AcrIIA2 模擬雙股 DNA 幾何與負電，直接塞入 SpCas9 PAM 口袋關閉活性" : "Step 3: AcrIIA2 Mimics dsDNA Shape & Charge to Plug SpCas9 PAM Cleft (OFF)"}</text>
            <line x1="50" y1="118" x2="590" y2="118" stroke="var(--svg-dna)" stroke-width="5" />
            <text x="320" y="138" fill="#10b981" font-size="11" font-weight="700" text-anchor="middle">✓ ${zh ? "宿主基因組受到保護，停止切割" : "Target DNA Protected — Editing Halted"}</text>
            <rect x="210" y="42" width="160" height="50" rx="16" fill="#f59e0b" />
            <text x="290" y="71" fill="#fff" font-size="12.5" font-weight="700" text-anchor="middle">SpCas9</text>
            <rect x="330" y="62" width="112" height="32" rx="12" fill="#ef4444" stroke="#fff" stroke-width="2" />
            <text x="386" y="82" fill="#fff" font-size="11" font-weight="700" text-anchor="middle">AcrIIA2 (Plug)</text>
          `);
        }
        return svgWrap(`
          <rect x="8" y="8" width="624" height="149" rx="12" fill="var(--svg-bg)" stroke="var(--border)" />
          <text x="24" y="29" fill="#ec4899" font-size="12" font-weight="700">${zh ? "Step 4：LwCas13a (SHERLOCK) 辨識目標 ssRNA → 活化 HEPN 附帶切割螢光探針" : "Step 4: LwCas13a (SHERLOCK) Binds Target ssRNA → HEPN Collateral Cleavage"}</text>
          <rect x="24" y="54" width="144" height="46" rx="10" fill="#ec4899" opacity="0.2" stroke="#ec4899" stroke-width="2" />
          <text x="96" y="75" fill="#db2777" font-size="11" font-weight="700" text-anchor="middle">Target ssRNA</text>
          <text x="96" y="92" fill="var(--text-subtle)" font-size="9.5" text-anchor="middle">${zh ? "+ crRNA 專一配對" : "+ crRNA match"}</text>
          <text x="192" y="82" fill="#ec4899" font-size="18" font-weight="700">→</text>
          <rect x="218" y="48" width="142" height="58" rx="16" fill="#ec4899" />
          <text x="289" y="74" fill="#fff" font-size="11.5" font-weight="700" text-anchor="middle">LwCas13a</text>
          <text x="289" y="92" fill="#fce7f3" font-size="9.5" font-weight="700" text-anchor="middle">HEPN Domains ON!</text>
          <text x="386" y="82" fill="#ec4899" font-size="18" font-weight="700">✂→</text>
          <rect x="424" y="52" width="188" height="50" rx="10" fill="#10b981" opacity="0.2" stroke="#10b981" stroke-width="2" />
          <text x="518" y="74" fill="#059669" font-size="11" font-weight="700" text-anchor="middle">✨ F–RNA–Q → F✨ + Q</text>
          <text x="518" y="92" fill="var(--text-subtle)" font-size="9.5" text-anchor="middle">${zh ? "切碎旁觀探針・超靈敏螢光放大" : "Collateral cleavage amplifies signal"}</text>
          <text x="24" y="140" fill="var(--text-subtle)" font-size="10.5">${zh ? "搭配 RPA/LAMP 等溫擴增，可於室溫在紙片上偵測飛莫耳 (aM) 級病毒 RNA。" : "Paired with RPA/LAMP, detects attomolar viral RNA on paper strips at room temperature."}</text>
        `);
      },
    },
    cas_dead_be: {
      title_zh: "ABE8e 不斷鏈 A·T → G·C 單鹼基編輯與 dCas9 (CRISPRi) 原理",
      title_en: "ABE8e DSB-Free A·T → G·C Base Editing & dCas9 (CRISPRi) Principle",
      text_zh: "傳統 Cas9 雙股斷裂常引發不可控插入/缺失 (Indels) 與染色體重排。ABE8e 將高演化腺嘌呤去胺酶 TadA-8e (V106W) 融合於 Cas9n (D10A)，在「不切斷雙股 DNA」的前提下精準將編輯窗內的 A·T 改寫為 G·C；去活化 dCas9 則保留定位能力，作為可逆轉錄路障 (CRISPRi)。",
      text_en: "Classic Cas9 DSBs trigger stochastic indels. ABE8e fuses evolved TadA-8e (V106W) adenine deaminase to Cas9n (D10A) to rewrite A·T → G·C cleanly without DSBs, while dead dCas9 serves as a reversible CRISPRi transcriptional roadblock.",
      toggles: [
        { zh: "ABE Step 1：R-loop 暴露單股窗", en: "ABE 1: R-loop Window" },
        { zh: "ABE Step 2：TadA-8e 去胺 A → I", en: "ABE 2: A → Inosine" },
        { zh: "ABE Step 3：切口引導修復為 G·C", en: "ABE 3: Nick → G·C" },
        { zh: "dCas9：CRISPRi 轉錄路障", en: "dCas9: CRISPRi Block" },
      ],
      stepNotes: [
        {
          title_zh: "ABE8e Step 1：Cas9n (D10A) 展開 R-loop，暴露非目標股第 4–8 nt 單股編輯窗",
          title_en: "ABE8e Step 1: Cas9n (D10A) Unwinds R-loop, Exposing Positions 4–8 ssDNA",
          desc_zh: "sgRNA 與目標股配對後，非目標股第 4–8 位鹼基（距 PAM 遠端算起）形成單股 DNA 氣泡，剛好伸入融合在 N 端的 TadA-8e 催化口袋。",
          desc_en: "sgRNA pairing displaces the non-target strand into a single-stranded bubble; positions 4–8 (counting from the PAM-distal 5' end) become accessible to the tethered TadA-8e deaminase.",
        },
        {
          title_zh: "ABE8e Step 2：TadA-8e (V106W) 將腺嘌呤 (A) 去胺為肌苷 (Inosine ≈ G)",
          title_en: "ABE8e Step 2: TadA-8e (V106W) Deaminates Adenine (A) to Inosine (I ≈ G)",
          desc_zh: "TadA-8e 移去腺嘌呤的胺基生成肌苷 (I)，細胞 DNA 聚合酶在複製與修復時會將肌苷判讀為鳥嘌呤 (G)！V106W 突變大幅降低了對細胞內 RNA 的脫靶去胺副作用。",
          desc_en: "TadA-8e hydrolytically deaminates A into inosine (I), which cellular polymerases read as guanine (G). The V106W mutation dramatically suppresses off-target RNA deamination.",
        },
        {
          title_zh: "ABE8e Step 3：Cas9n (D10A) 於對向股製造單股切口，引導錯配修復固定為 G·C",
          title_en: "ABE8e Step 3: Cas9n (D10A) Nicks Opposite Strand to Lock In G·C Pair",
          desc_zh: "此時形成 I·T 錯配；Cas9n (D10A) 刻意在未編輯的 T 股切開一個單股切口（Nick），誘騙細胞錯配修復系統以含 I 的股為模板重新合成，最終無痕固定為穩定的 G·C 鹼基對（全程無 DSB）！",
          desc_en: "Cas9n (D10A) nicks the unedited T-containing strand, biasing cellular mismatch repair to use the I-containing strand as template—permanently locking in a G·C base pair with zero DSBs!",
        },
        {
          title_zh: "dCas9 (D10A + H840A) CRISPRi：不切 DNA 的可逆轉錄抑制",
          title_en: "dCas9 (D10A + H840A) CRISPRi: Reversible Transcriptional Roadblock",
          desc_zh: "同時去活化 RuvC 與 HNH 的 dCas9 緊密結合於啟動子或基因前端非模板股，物理阻擋 RNA 聚合酶前進，可同時抑制多個基因且完全可逆。",
          desc_en: "Catalytically dead dCas9 binds tightly to a promoter or 5' coding strand, sterically blocking RNAP elongation for multiplexed, reversible gene knockdown.",
        },
      ],
      tip_zh: "設計注意：ABE8e 編輯窗約在 protospacer 第 4–8 nt，若窗口內有多個 A 可能產生「旁觀者編輯 (Bystander Editing)」，挑選 sgRNA 時請優先讓目標 A 獨佔第 5–7 位。",
      tip_en: "Design Note: ABE8e's activity window spans positions 4–8; to minimize bystander A edits, position your target A ideally at position 5–7 without adjacent A's.",
      renderSvg: (s, lang) => {
        const zh = lang === "zh";
        if (s === 0) {
          return svgWrap(`
            <rect x="8" y="8" width="624" height="149" rx="12" fill="var(--svg-bg)" stroke="var(--border)" />
            <text x="24" y="29" fill="#8b5cf6" font-size="12" font-weight="700">${zh ? "ABE8e Step 1：R-loop 展開，非目標股第 4–8 nt 單股腺嘌呤 (A) 暴露" : "ABE8e Step 1: R-loop Unwinds, Exposing Non-Target ssDNA Window (nt 4–8)"}</text>
            <line x1="40" y1="90" x2="180" y2="90" stroke="var(--svg-dna)" stroke-width="4" />
            <path d="M 180 90 Q 300 44, 420 90" fill="none" stroke="#8b5cf6" stroke-width="4" />
            <circle cx="295" cy="65" r="14" fill="#ef4444" /><text x="295" y="69" fill="#fff" font-size="12" font-weight="700" text-anchor="middle">A</text>
            <text x="295" y="44" fill="#8b5cf6" font-size="10" font-weight="700" text-anchor="middle">Editing Window (nt 4–8)</text>
            <line x1="40" y1="112" x2="585" y2="112" stroke="var(--svg-dna)" stroke-width="4" />
            <line x1="420" y1="90" x2="585" y2="90" stroke="var(--svg-dna)" stroke-width="4" />
            <text x="295" y="132" fill="var(--text-subtle)" font-size="11" font-weight="700" text-anchor="middle">T (Target strand paired with sgRNA)</text>
          `);
        }
        if (s === 1) {
          return svgWrap(`
            <rect x="8" y="8" width="624" height="149" rx="12" fill="var(--svg-bg)" stroke="var(--border)" />
            <text x="24" y="29" fill="#ec4899" font-size="12" font-weight="700">${zh ? "ABE8e Step 2：TadA-8e (V106W) 去胺反應 — 腺嘌呤 (A) → 肌苷 (I ≈ G)" : "ABE8e Step 2: TadA-8e (V106W) Deaminates Adenine (A) → Inosine (I ≈ G)"}</text>
            <circle cx="135" cy="84" r="26" fill="#ef4444" /><text x="135" y="89" fill="#fff" font-size="16" font-weight="700" text-anchor="middle">A</text>
            <text x="225" y="76" fill="#ec4899" font-size="11" font-weight="700" text-anchor="middle">TadA-8e (V106W)</text>
            <text x="225" y="94" fill="#ec4899" font-size="16" font-weight="700" text-anchor="middle">──(−NH₃)──→</text>
            <circle cx="320" cy="84" r="26" fill="#8b5cf6" /><text x="320" y="89" fill="#fff" font-size="16" font-weight="700" text-anchor="middle">I</text>
            <text x="468" y="78" fill="#8b5cf6" font-size="12" font-weight="700" text-anchor="middle">${zh ? "細胞聚合酶將 I 讀作 G！" : "Polymerases Read I as G!"}</text>
            <text x="468" y="98" fill="var(--text-subtle)" font-size="10.5" text-anchor="middle">${zh ? "V106W 突變大幅降低 RNA 脫靶" : "V106W minimizes RNA off-targets"}</text>
            <text x="24" y="140" fill="var(--text-subtle)" font-size="10.5">${zh ? "全程不切斷雙股 DNA，避免 NHEJ 隨機插入或缺失突變。" : "Zero double-strand breaks—avoids stochastic NHEJ indels and translocations."}</text>
          `);
        }
        if (s === 2) {
          return svgWrap(`
            <rect x="8" y="8" width="624" height="149" rx="12" fill="var(--svg-bg)" stroke="var(--border)" />
            <text x="24" y="29" fill="#10b981" font-size="12" font-weight="700">${zh ? "ABE8e Step 3：Cas9n (D10A) 切口對向 T 股 → 細胞錯配修復永久寫入 G·C" : "ABE8e Step 3: Cas9n (D10A) Nicks T Strand → Mismatch Repair Locks In G·C"}</text>
            <rect x="44" y="54" width="150" height="54" rx="10" fill="var(--surface-2)" stroke="#8b5cf6" stroke-width="2" />
            <text x="119" y="77" fill="#8b5cf6" font-size="13" font-weight="700" text-anchor="middle">5'— I —3'</text>
            <text x="119" y="97" fill="#ef4444" font-size="12" font-weight="700" text-anchor="middle">3'— ✂ T —5' (Nick)</text>
            <text x="255" y="76" fill="#10b981" font-size="10.5" font-weight="700" text-anchor="middle">${zh ? "DNA 修復 / 複製" : "MMR / Replication"}</text>
            <text x="255" y="94" fill="#10b981" font-size="16" font-weight="700" text-anchor="middle">─────→</text>
            <rect x="330" y="54" width="265" height="54" rx="10" fill="#10b981" />
            <text x="462" y="78" fill="#fff" font-size="14" font-weight="700" text-anchor="middle">5'— G —3'  /  3'— C —5'</text>
            <text x="462" y="98" fill="#d1fae5" font-size="10.5" text-anchor="middle">✓ ${zh ? "A·T → G·C 精準轉換完成（無 Indels）" : "Clean A·T → G·C Conversion (No Indels)"}</text>
          `);
        }
        return svgWrap(`
          <rect x="8" y="8" width="624" height="149" rx="12" fill="var(--svg-bg)" stroke="var(--border)" />
          <text x="24" y="29" fill="#8b5cf6" font-size="12" font-weight="700">${zh ? "dCas9 (D10A + H840A) CRISPRi：無切割活性，純物理阻擋 RNAP 轉錄" : "dCas9 (D10A + H840A) CRISPRi: Steric Transcriptional Roadblock"}</text>
          <line x1="50" y1="104" x2="590" y2="104" stroke="var(--svg-dna)" stroke-width="5" />
          <ellipse cx="145" cy="84" rx="34" ry="15" fill="#0ea5e9" /><text x="145" y="88" fill="#fff" font-size="10" font-weight="700" text-anchor="middle">RNAP →</text>
          <text x="206" y="88" fill="#ef4444" font-size="16" font-weight="700">✕</text>
          <rect x="234" y="64" width="166" height="52" rx="16" fill="#8b5cf6" opacity="0.25" stroke="#8b5cf6" stroke-width="2.5" />
          <text x="317" y="94" fill="#7c3aed" font-size="12" font-weight="700" text-anchor="middle">dCas9 Roadblock</text>
          <rect x="430" y="90" width="140" height="28" rx="6" fill="#64748b" /><text x="500" y="108" fill="#fff" font-size="11" font-weight="700" text-anchor="middle">Target Gene (OFF)</text>
        `);
      },
    },
    anti_crispr: {
      title_zh: "Anti-CRISPR (AcrIIA2) 基因編輯安全關閉開關原理",
      title_en: "Anti-CRISPR (AcrIIA2) Precision Off-Switch Principle",
      text_zh: "AcrIIA2 模擬雙股 DNA 幾何形狀與負電表面，直接塞入 SpCas9 的 PAM 辨識口袋，使其無法結合基因組 DNA，可精準限制 Cas9 作用時間窗並降低脫靶風險。",
      text_en: "AcrIIA2 mimics dsDNA shape and negative charge to plug SpCas9's PAM recognition cleft, halting DNA binding on demand to minimize off-target editing.",
      toggles: [{ zh: "未加 AcrIIA2 (Cas9 編輯開啟)", en: "Cas9 Active" }, { zh: "+ AcrIIA2 (立即封鎖 PAM 口袋)", en: "+ AcrIIA2 Off-Switch" }],
      renderSvg: (s, lang) => {
        const off = s === 1;
        return svgWrap(`
          <rect x="8" y="8" width="624" height="149" rx="12" fill="var(--svg-bg)" stroke="var(--border)" />
          <text x="24" y="30" fill="${off ? "#ef4444" : "#10b981"}" font-size="12.5" font-weight="700">${off ? "OFF: AcrIIA2 plugs SpCas9 PAM cleft → Target DNA Protected" : "ON: SpCas9 freely binds & edits target DNA"}</text>
          <line x1="60" y1="112" x2="580" y2="112" stroke="var(--svg-dna)" stroke-width="5" />
          <rect x="250" y="${off ? 44 : 78}" width="130" height="44" rx="16" fill="#f59e0b" />
          <text x="315" y="${off ? 70 : 104}" fill="#fff" font-size="12" font-weight="700" text-anchor="middle">SpCas9</text>
          ${off ? `<rect x="330" y="68" width="76" height="24" rx="10" fill="#ef4444" stroke="#fff" stroke-width="1.5" /><text x="368" y="84" fill="#fff" font-size="10.5" font-weight="700" text-anchor="middle">AcrIIA2</text>` : ""}
        `);
      },
    },

    // 6. QS (3 sub-tabs)
    qs_lux: {
      title_zh: "Lux 群體感應 (3OC6-HSL) 發送端與接收端通訊原理",
      title_en: "Lux Quorum Sensing (3OC6-HSL) Sender–Receiver Principle",
      text_zh: "發送端 (Sender) 表現 LuxI 合成可自由穿透細胞膜的 3OC6-HSL；當族群密度達閾值時，3OC6-HSL 進入接收端 (Receiver) 與 LuxR 結合二聚化，進而強力活化 pLux 啟動子。",
      text_en: "Sender cells express LuxI to synthesize diffusible 3OC6-HSL; above threshold density, 3OC6-HSL binds LuxR in Receiver cells to dimerize and activate pLux.",
      toggles: [{ zh: "低密度 (訊號未達閾值)", en: "Low Density (OFF)" }, { zh: "高密度 (達群體閾值活化)", en: "Quorum Reached (ON)" }],
      renderSvg: (s, lang) => buildQSSVG("LuxI", "3OC6-HSL", "LuxR → pLux", s === 1, "#ec4899"),
    },
    qs_las_rhl: {
      title_zh: "Las (3OC12-HSL) 與 Rhl (C4-HSL) 雙層群體感應原理",
      title_en: "Las (3OC12-HSL) & Rhl (C4-HSL) Hierarchical QS",
      text_zh: "綠膿桿菌具備兩套獨立醯基鏈長之通訊通道：Las 系統使用長鏈 3OC12-HSL (LasR/pLas)，Rhl 系統使用短鏈 C4-HSL (RhlI/Prhl_NM)。套件中的 Prhl_NM 經突變最佳化以降低與 LasR 串擾。",
      text_en: "P. aeruginosa employs long-chain 3OC12-HSL (LasR/pLas) and short-chain C4-HSL (RhlI/Prhl_NM). Prhl_NM is mutated to minimize crosstalk from LasR.",
      toggles: [{ zh: "低密度 (OFF)", en: "Low Density (OFF)" }, { zh: "高密度雙通道活化 (ON)", en: "High Density (ON)" }],
      renderSvg: (s, lang) => buildQSSVG("LasI / RhlI", "3OC12 / C4-HSL", "LasR / RhlR", s === 1, "#db2777"),
    },
    qs_cin_bja: {
      title_zh: "Cin (3OHC14:1-HSL) 與 Bja (支鏈 IV-HSL) 正交通訊原理",
      title_en: "Orthogonal Cin & Branched Bja Quorum Sensing",
      text_zh: "為在同一個菌群內建立互不干擾的多通道通訊，套件收錄 Marionette 演化版 CinR_AM 與 Nucleus bNext 支鏈異戊醯基-HSL 系統 (BjaI/BjaR)，與傳統 Lux/Las/Rhl 幾乎零串擾。",
      text_en: "For multi-channel bacterial communication without crosstalk, CinR_AM (3OHC14:1-HSL) and BjaI/BjaR (branched isovaleryl-HSL) operate orthogonally to Lux/Las/Rhl.",
      toggles: [{ zh: "低密度 (OFF)", en: "Low Density (OFF)" }, { zh: "正交訊號活化 (ON)", en: "Orthogonal Activation (ON)" }],
      renderSvg: (s, lang) => buildQSSVG("BjaI / CinI", "IV-HSL / 3OHC14", "BjaR / CinR_AM", s === 1, "#9333ea"),
    },

    // 7. Inducible (11 individual inducer-specific spotlights!)
    ind_iptg: {
      title_zh: "IPTG 誘導系統 (LacI / pLac / pTac) 作用原理",
      title_en: "IPTG-Inducible System (LacI / pLac / pTac)",
      text_zh: "無誘導劑時，LacI 四聚體緊密結合於 lacO 阻斷轉錄；加入非代謝型異乳糖類似物 IPTG (0.1–1 mM) 後，LacI 發生構型改變脫離 DNA，啟動 pLac/pTac/pT7-lacO 強表現。LacI-AM 為低滲漏演化版本。",
      text_en: "Without IPTG, LacI binds lacO to repress transcription. Adding 0.1–1 mM IPTG induces conformational release, activating pLac/pTac/pT7-lacO. LacI-AM minimizes basal leakage.",
      toggles: [{ zh: "無 IPTG (OFF)", en: "No IPTG (OFF)" }, { zh: "+ IPTG 0.5 mM (ON)", en: "+ IPTG (ON)" }],
      renderSvg: (s, lang) => buildInducibleSVG({ regName: "LacI-AM", promName: "pTac / pLac", inducerName: "IPTG", accent: "#3b82f6" }, s === 1, lang),
    },
    ind_atc: {
      title_zh: "aTc 誘導系統 (TetR / pTet) 作用原理",
      title_en: "aTc-Inducible System (TetR / pTet)",
      text_zh: "TetR 結合於 tetO 操作子抑制 pTet 轉錄；加入低毒性無水四環素 aTc (10–100 ng/mL，具光敏性請避光保存) 可高親和力結合 TetR 解除抑制，動態範圍寬且穩定。",
      text_en: "TetR represses pTet at tetO; low-toxicity anhydrotetracycline (10–100 ng/mL, light-sensitive) tightly binds TetR to derepress transcription.",
      toggles: [{ zh: "無 aTc (OFF)", en: "No aTc (OFF)" }, { zh: "+ aTc 50 ng/mL (ON)", en: "+ aTc (ON)" }],
      renderSvg: (s, lang) => buildInducibleSVG({ regName: "TetR", promName: "pTet", inducerName: "aTc", accent: "#8b5cf6" }, s === 1, lang),
    },
    ind_ara: {
      title_zh: "L-Arabinose 誘導系統 (AraC / AraE / pBAD) 作用原理",
      title_en: "L-Arabinose System (AraC / AraE / pBAD)",
      text_zh: "AraC 具雙重功能：無阿拉伯糖時形成 DNA 環緊密鎖死 pBAD；有阿拉伯糖時構型翻轉成為強轉錄活化子！搭配套件內之轉運蛋白 AraE 可消除雙穩態效應，達成線性劑量調控。",
      text_en: "AraC represses pBAD via DNA looping without arabinose and flips into an activator with arabinose. Co-expressing AraE eliminates all-or-none bimodality for linear dosing.",
      toggles: [{ zh: "無阿拉伯糖 (DNA 環關閉)", en: "No Arabinose (OFF)" }, { zh: "+ L-Arabinose (活化 ON)", en: "+ L-Arabinose (ON)" }],
      renderSvg: (s, lang) => buildInducibleSVG({ regName: "AraC", promName: "pBAD", inducerName: "L-Ara", mode: "activator", accent: "#f59e0b" }, s === 1, lang),
    },
    ind_cumate: {
      title_zh: "Cumate 枯茗酸感測系統 (CymR_AM / pCym) 作用原理",
      title_en: "Cumate Sensor System (CymR_AM / pCym)",
      text_zh: "Marionette 演化版 CymR_AM 是性價比最高的小分子感測器之一：僅需 10–100 μM 廉價無毒枯茗酸 (Cumate) 即可解除抑制，動態範圍突破 1,000 倍且與 IPTG/aTc 完全正交。",
      text_en: "Evolved Marionette CymR_AM responds to 10–100 μM inexpensive, non-toxic cumate with >1,000-fold dynamic range and full orthogonality.",
      toggles: [{ zh: "無 Cumate (OFF)", en: "No Cumate (OFF)" }, { zh: "+ Cumate 50 μM (ON)", en: "+ Cumate (ON)" }],
      renderSvg: (s, lang) => buildInducibleSVG({ regName: "CymR_AM", promName: "pCymRC", inducerName: "Cumate", accent: "#10b981" }, s === 1, lang),
    },
    ind_choline: {
      title_zh: "Choline 膽鹼感測系統 (BetI_AM / pBetI) 作用原理",
      title_en: "Choline Sensor System (BetI_AM / pBetI)",
      text_zh: "源自 E. coli 滲透壓調控蛋白 BetI 之 Marionette 演化版，加入 1–10 mM 膽鹼後解除對 pBetI 啟動子之抑制，滲漏極低且高度正交。",
      text_en: "Marionette-evolved BetI_AM senses 1–10 mM choline to derepress pBetI with ultra-low leakiness.",
      toggles: [{ zh: "無膽鹼 (OFF)", en: "No Choline (OFF)" }, { zh: "+ Choline 5 mM (ON)", en: "+ Choline (ON)" }],
      renderSvg: (s, lang) => buildInducibleSVG({ regName: "BetI_AM", promName: "pBetI", inducerName: "Choline", accent: "#06b6d4" }, s === 1, lang),
    },
    ind_vanillic: {
      title_zh: "Vanillic Acid 香草酸感測系統 (VanR_AM / pVanCC) 作用原理",
      title_en: "Vanillic Acid Sensor System (VanR_AM / pVanCC)",
      text_zh: "香草酸為天然食品級安全分子且價格極低。VanR_AM 結合香草酸 (50–500 μM) 後釋放對 pVanCC 的抑制，是工業放大與代謝工程極佳的誘導開關。",
      text_en: "Food-safe, low-cost vanillic acid (50–500 μM) binds VanR_AM to derepress pVanCC—ideal for scalable fermentation.",
      toggles: [{ zh: "無香草酸 (OFF)", en: "No Vanillic Acid (OFF)" }, { zh: "+ Vanillic Acid (ON)", en: "+ Vanillic Acid (ON)" }],
      renderSvg: (s, lang) => buildInducibleSVG({ regName: "VanR_AM", promName: "pVanCC", inducerName: "Vanillic", accent: "#d97706" }, s === 1, lang),
    },
    ind_naringenin: {
      title_zh: "Naringenin 柚皮素感測系統 (TtgR_AM / pTtg) 作用原理",
      title_en: "Naringenin Flavonoid Sensor (TtgR_AM / pTtg)",
      text_zh: "TtgR_AM 感測植物類黃酮柚皮素 (Naringenin, 50–500 μM) 或根皮素 (Phloretin) 解除對 pTtg 之抑制，廣泛應用於類黃酮生合成途徑的即時動態調控與高通量篩選。",
      text_en: "TtgR_AM senses plant flavonoids (naringenin/phloretin) to derepress pTtg, enabling dynamic pathway control and biosensor-guided screening.",
      toggles: [{ zh: "無柚皮素 (OFF)", en: "No Naringenin (OFF)" }, { zh: "+ Naringenin (ON)", en: "+ Naringenin (ON)" }],
      renderSvg: (s, lang) => buildInducibleSVG({ regName: "TtgR_AM", promName: "pTtg", inducerName: "Naringenin", accent: "#ea580c" }, s === 1, lang),
    },
    ind_erythro: {
      title_zh: "Erythromycin 紅黴素感測系統 (MphR_AM / EryR) 作用原理",
      title_en: "Erythromycin Macrolide Sensor (MphR_AM / EryR)",
      text_zh: "MphR_AM / EryR 在遠低於抑菌濃度的紅黴素 (10–100 μM) 存在下即發生構型改變解除抑制，適合用於多輸入基因迴路的獨立正交通道。",
      text_en: "MphR_AM and EryR detect sub-inhibitory erythromycin (10–100 μM) as an orthogonal transcriptional input.",
      toggles: [{ zh: "無紅黴素 (OFF)", en: "No Erythromycin (OFF)" }, { zh: "+ Erythromycin (ON)", en: "+ Erythromycin (ON)" }],
      renderSvg: (s, lang) => buildInducibleSVG({ regName: "MphR_AM", promName: "pMph", inducerName: "Erythro", accent: "#e11d48" }, s === 1, lang),
    },
    ind_pca_acu: {
      title_zh: "PCA 原兒茶酸 (PcaU_AM) & Acrylate 丙烯酸 (pAcu) 感測原理",
      title_en: "PCA (PcaU_AM) & Acrylate (pAcu) Biosensors",
      text_zh: "PcaU_AM 為轉錄活化子，偵測木質素降解物原兒茶酸 (PCA) 後活化下游啟動子；pAcu 則響應丙烯酸鹽，可用於環境/化工代謝物監測。",
      text_en: "PcaU_AM activates transcription upon sensing lignin-derived PCA, while pAcu responds to acrylate.",
      toggles: [{ zh: "無待測物 (OFF)", en: "No Ligand (OFF)" }, { zh: "+ PCA / Acrylate (ON)", en: "+ PCA / Acrylate (ON)" }],
      renderSvg: (s, lang) => buildInducibleSVG({ regName: "PcaU_AM", promName: "p3B5B / pAcu", inducerName: "PCA/Acu", mode: "activator", accent: "#0d9488" }, s === 1, lang),
    },
    ind_euk: {
      title_zh: "真核條件式誘導系統 (酵母 Cu²⁺ pCUP1 / 半乳糖 pGAL1 / 哺乳類 Gal4-UAS)",
      title_en: "Eukaryotic Inducible Systems (pCUP1 / pGAL1 / Gal4-UAS)",
      text_zh: "酵母中 Cu²⁺ 活化內源 Ace1 結合 pCUP1，半乳糖透過 Gal3/Gal80 釋放 Gal4 活化 pGAL1；哺乳動物細胞則利用人工 Gal4-VP16 結合 UAS 重複序列驅動 minCMV。",
      text_en: "In yeast, Cu²⁺ activates Ace1 on pCUP1 and galactose frees Gal4 on pGAL1; in mammalian cells, Gal4-transactivators bind UAS to drive minCMV.",
      toggles: [{ zh: "未誘導 (OFF)", en: "Uninduced (OFF)" }, { zh: "+ Cu²⁺ / Gal / Gal4 (ON)", en: "Induced (ON)" }],
      renderSvg: (s, lang) => buildInducibleSVG({ regName: "Ace1/Gal4", promName: "pCUP1/UAS", inducerName: "Cu²⁺/Gal", mode: "activator", accent: "#6366f1" }, s === 1, lang),
    },
    ind_bsub_sugar: {
      title_zh: "枯草桿菌糖類誘導系統 (Xylose / Mannitol / Glycerol / Mannose)",
      title_en: "B. subtilis Sugar-Inducible Systems (Xyl / Mtl / Gly / Man)",
      text_zh: "SubtiToolKit 收錄四套枯草桿菌原生糖類調控系統：木糖 (XylR-Pxyl, 1% xylose)、甘露醇 (MtlR-Pmtl)、甘油 (GlyR-Pgly) 與甘露糖 (ManR-Pman)。建議以果糖為碳源避免葡萄糖分解代謝抑制 (CcpA)。",
      text_en: "SubtiToolKit includes four native B. subtilis sugar-inducible promoters: XylR-Pxyl (1% xylose), MtlR-Pmtl (mannitol), GlyR-Pgly (glycerol), and ManR-Pman (mannose). Use fructose carbon source to avoid CcpA glucose repression.",
      toggles: [{ zh: "無誘導糖類 (OFF)", en: "No Sugar Inducer (OFF)" }, { zh: "+ 木糖/甘露醇/甘油/甘露糖 (ON)", en: "+ Sugar Inducer (ON)" }],
      renderSvg: (s, lang) => buildInducibleSVG({ regName: "XylR / MtlR", promName: "Pxyl / Pmtl", inducerName: "Xylose/Mtl", accent: "#f97316" }, s === 1, lang),
    },
    ind_tetr_ortho: {
      title_zh: "TetR 正交抑制子家族與 NOR 基因邏輯閘 (Cello, Stanton 2014)",
      title_en: "TetR Orthologs & Layered NOR Logic Gates (Cello)",
      text_zh: "17+ 組基因組探勘的 TetR 家族抑制子 (如 PhlF, SrpR, AmtR, HlyIIR, AmeR) 彼此間交叉抑制極低，將兩個輸入啟動子串聯驅動單一抑制子即構成通用「NOR 邏輯閘」，可串接成任意複雜數位邏輯迴路！",
      text_en: "17+ genome-mined TetR-family repressors (PhlF, SrpR, AmtR, HlyIIR, AmeR) exhibit minimal crosstalk. Driving a repressor with two tandem promoters builds a universal NOR gate for Cello digital circuits.",
      toggles: [{ zh: "輸入=0 → 輸出=1 (NOT Gate)", en: "Input=0 → Output=1" }, { zh: "輸入=1 → 抑制子關閉輸出=0", en: "Input=1 → Output=0" }],
      renderSvg: (s, lang) => buildInducibleSVG({ regName: "PhlF/AmtR", promName: "pPhlF/pAmtR", inducerName: "Input", accent: "#7c3aed" }, s === 0, lang),
    },

    // 8. Composite Parts (4 sub-tabs)
    comp_gems: {
      title_zh: "複合元件 (Composite Part) 與完整轉錄單元 (TU) 結構原理",
      title_en: "Composite Parts & Complete Transcriptional Units (TU)",
      text_zh: "不同於單一基礎元件（Basic Part），複合元件已將「啟動子 + RBS/EEBD + (分泌訊號) + CDS + 終止子」預先組裝成可直接運作的完整轉錄單元 (Level 1 TU) 或多基因功能裝置 (Level 2)，可直接轉形宿主表現測試！",
      text_en: "Unlike single Basic Parts, Composite Parts are pre-assembled functional Transcriptional Units (Promoter + RBS/EEBD + CDS + Terminator) or multi-gene devices ready for immediate transformation and testing.",
      toggles: [{ zh: "完整轉錄單元架構 (TU)", en: "Complete TU Architecture" }],
      renderSvg: (s, lang) => buildCloningSVG("jump", 0, lang),
    },
    comp_interlab: {
      title_zh: "iGEM InterLab 全球跨實驗室標準化校正流程 (MEFL / RPU)",
      title_en: "iGEM InterLab Standardization Pipeline (MEFL / RPU)",
      text_zh: "不同廠牌盤式測讀儀與流式細胞儀的「任意螢光單位 (a.u.)」無法跨實驗室比對。透過同步量測陽性對照 (I20270)、陰性對照 (J428100)、6 組梯度測試裝置與 Fluorescein/微球標準品，可換算為全球統一的 MEFL 與 RPU。",
      text_en: "Arbitrary fluorescence units (a.u.) cannot be compared across instruments. Co-measuring positive/negative controls and 6 graded test devices with calibrant beads converts readings to universal MEFL and RPU.",
      toggles: [{ zh: "標準化校正流程", en: "Calibration Workflow" }],
      renderSvg: (s, lang) => svgWrap(`
        <rect x="8" y="8" width="624" height="149" rx="12" fill="var(--svg-bg)" stroke="var(--border)" />
        <text x="24" y="30" fill="#0284c7" font-size="12.5" font-weight="700">Raw Fluorescence (a.u.) + Fluorescein / Silica Beads → Standardized MEFL &amp; RPU</text>
        <rect x="34" y="62" width="150" height="48" rx="10" fill="#0ea5e9" /><text x="109" y="90" fill="#fff" font-size="11" font-weight="700" text-anchor="middle">InterLab 6 Devices</text>
        <text x="208" y="91" fill="var(--text-subtle)" font-size="18">+</text>
        <rect x="234" y="62" width="150" height="48" rx="10" fill="#10b981" /><text x="309" y="90" fill="#fff" font-size="11" font-weight="700" text-anchor="middle">Fluorescein + OD600</text>
        <text x="408" y="91" fill="var(--text-subtle)" font-size="18">→</text>
        <rect x="434" y="62" width="170" height="48" rx="10" fill="#6366f1" /><text x="519" y="90" fill="#fff" font-size="11.5" font-weight="700" text-anchor="middle">Universal MEFL / RPU</text>
      `),
    },
    comp_cellfree_mam: {
      title_zh: "Nucleus bNext 無細胞雙操作子 AND 閘與 Asimov L1 哺乳類轉錄單元",
      title_en: "Nucleus bNext Dual-Operator AND Gate & Asimov L1 Mammalian TUs",
      text_zh: "Nucleus bNext 無細胞 (TX-TL) 完整轉錄單元可於數小時內測得表現，其雙操作子啟動子（pT7-lacO-tetO vs. pT7-tetO-lacO）更展示「操作子空間排列順序」對基礎滲漏與協同抑制的關鍵影響；Asimov L1 則為可直接轉染 HEK293/CHO 的真核完整轉錄單元。",
      text_en: "Nucleus bNext cell-free (TX-TL) TUs yield results in hours, featuring dual-operator AND gates (pT7-lacO-tetO vs. pT7-tetO-lacO) that reveal how operator ordering governs basal leakiness; Asimov L1 constructs are transfection-ready mammalian TUs.",
      toggles: [
        { zh: "Nucleus bNext：雙操作子 AND 閘順序效應", en: "Nucleus bNext: Dual-Operator AND Gate" },
        { zh: "Asimov L1：真核完整轉錄單元", en: "Asimov L1: Mammalian TU" },
      ],
      stepNotes: [
        {
          title_zh: "pT7-lacO-tetO vs. pT7-tetO-lacO：唯有 IPTG + aTc 同時存在才開啟（AND 閘）",
          title_en: "pT7-lacO-tetO vs. pT7-tetO-lacO: Dual-Input AND Logic & Operator Order",
          desc_zh: "在強 T7 啟動子下游串聯 lacO 與 tetO 兩個操作子，唯有同時加入 IPTG（解除 LacI）與 aTc（解除 TetR）才能完全開啟轉錄。值得注意的是，最靠近 T7 起始位點 (+1) 的操作子對阻擋高速 T7 RNAP 的「空間位阻效果」最強，因此 pT7-lacO-tetO 與 pT7-tetO-lacO 的基礎滲漏量與折數差異顯著，適合直接在無細胞系統做定量比較！",
          desc_en: "Placing lacO and tetO downstream of T7 creates an AND gate requiring BOTH IPTG and aTc. Because the operator closest to the +1 transcription start site sterically blocks fast T7 RNAP most effectively, pT7-lacO-tetO and pT7-tetO-lacO show distinct basal leakiness and fold-change profiles in TX-TL!",
        },
        {
          title_zh: "Asimov L1 哺乳類陽性對照轉錄單元（HEK293 / CHO 直接轉染）",
          title_en: "Asimov L1 Transfection-Ready Mammalian Positive Controls",
          desc_zh: "已依哺乳類專屬語法（GCTT–TACA）組裝好強啟動子 (EF1α/hPGK/CMV)、5' UTR、Kozak-螢光蛋白、3' UTR 與 bGH/SV40 polyA，可直接作為轉染效率校正與多基因 L2 組裝基準。",
          desc_en: "Pre-assembled with mammalian promoter, 5' UTR, Kozak-FP, 3' UTR, and polyA—ready for immediate HEK293/CHO transfection controls.",
        },
      ],
      tip_zh: "無細胞實戰：TX-TL 反應不需養菌轉形，加入線性 PCR 或質體 DNA 在 29–37°C 下 2–4 小時即可完成多組操作子排列與 RBS 強度快速篩選。",
      tip_en: "Cell-Free Tip: TX-TL needs no transformation—screen multiple operator orders and RBS variants directly from plasmid or linear PCR DNA in 2–4 hours.",
      renderSvg: (s, lang) => {
        const zh = lang === "zh";
        if (s === 0) {
          return svgWrap(`
            <rect x="8" y="8" width="624" height="149" rx="12" fill="var(--svg-bg)" stroke="var(--border)" />
            <text x="24" y="29" fill="#0ea5e9" font-size="12" font-weight="700">${zh ? "Nucleus bNext 無細胞 AND 閘：比較 pT7-lacO-tetO 與 pT7-tetO-lacO 操作子位置效應" : "Nucleus bNext Cell-Free AND Gate: Operator Order (pT7-lacO-tetO vs. pT7-tetO-lacO)"}</text>
            <rect x="34" y="64" width="76" height="36" rx="6" fill="#0ea5e9" /><text x="72" y="86" fill="#fff" font-size="11" font-weight="700" text-anchor="middle">pT7 (+1)</text>
            <rect x="122" y="64" width="84" height="36" rx="6" fill="#3b82f6" /><text x="164" y="86" fill="#fff" font-size="11" font-weight="700" text-anchor="middle">lacO (LacI)</text>
            <rect x="216" y="64" width="84" height="36" rx="6" fill="#8b5cf6" /><text x="258" y="86" fill="#fff" font-size="11" font-weight="700" text-anchor="middle">tetO (TetR)</text>
            <rect x="312" y="64" width="136" height="36" rx="6" fill="#10b981" /><text x="380" y="86" fill="#fff" font-size="11" font-weight="700" text-anchor="middle">Reporter CDS</text>
            <rect x="466" y="50" width="146" height="64" rx="10" fill="var(--surface-2)" stroke="#10b981" />
            <text x="539" y="70" fill="#059669" font-size="11" font-weight="700" text-anchor="middle">AND Gate Truth</text>
            <text x="539" y="88" fill="var(--text)" font-size="10" text-anchor="middle">IPTG=1 &amp; aTc=1 → ON</text>
            <text x="539" y="104" fill="var(--text-subtle)" font-size="9.5" text-anchor="middle">${zh ? "其餘皆抑制 (OFF)" : "Otherwise OFF"}</text>
            <text x="24" y="138" fill="var(--text-subtle)" font-size="10.5">${zh ? "緊鄰 +1 的第一位操作子對高速 T7 RNAP 阻斷力最強，對調順序可量化評估滲漏差異。" : "The +1-proximal operator blocks fast T7 RNAP most strongly—swapping order tunes basal leakiness."}</text>
          `);
        }
        return buildCloningSVG("mammalian_asimov", 0, lang);
      },
    },
    comp_biobrick: {
      title_zh: "經典 BioBrick RFC 10 複合表現裝置",
      title_en: "Classic BioBrick RFC 10 Composite Devices",
      text_zh: "以 EcoRI / XbaI / SpeI / PstI 經典標準串聯而成的完整表現單元（如 BBa_J04450 RFP Coding Device），可直接表現並作為多基因串聯起點。",
      text_en: "Pre-assembled RFC 10 composite expression units (such as BBa_J04450 RFP Coding Device) ready for direct expression or further BioBrick assembly.",
      toggles: [{ zh: "BioBrick 串聯示意", en: "BioBrick Assembly" }],
      renderSvg: (s, lang) => buildCloningSVG("integration_biobrick", 0, lang),
    },

    // 9. Other
    other_misc: {
      title_zh: "其他功能元件與歷年特色複合裝置",
      title_en: "Other Functional & Legacy Composite Parts",
      text_zh: "包含無細胞表現測試裝置、特殊 RNA 調控序列與 2022 套件收錄之歷史 BioBrick 複合裝置，點擊任一元件卡片可查閱完整盤位與配對建議。",
      text_en: "Includes cell-free test devices, specialized RNA regulators, and legacy 2022 BioBrick composite constructs.",
      toggles: [{ zh: "元件標準組裝檢視", en: "Standard Part View" }],
      renderSvg: (s, lang) => buildCloningSVG("jump", 0, lang),
    },
  };

  function buildQSSVG(synth, mol, rec, isOn, col) {
    return svgWrap(`
      <rect x="8" y="8" width="624" height="149" rx="12" fill="var(--svg-bg)" stroke="var(--border)" />
      <text x="24" y="30" fill="${col}" font-size="12.5" font-weight="700">${isOn ? `ON: High ${mol} Concentration Diffuses → ${rec} Activates Target Gene` : `OFF: Low ${mol} Concentration Below Threshold → Receiver Silent`}</text>
      <rect x="34" y="54" width="150" height="72" rx="18" fill="${col}" opacity="0.18" stroke="${col}" stroke-width="2" />
      <text x="109" y="84" fill="${col}" font-size="12" font-weight="700" text-anchor="middle">Sender Cell</text>
      <text x="109" y="104" fill="var(--text)" font-size="11" text-anchor="middle">${synth}</text>
      ${isOn
        ? `<circle cx="230" cy="78" r="6" fill="${col}" /><circle cx="265" cy="96" r="6" fill="${col}" /><circle cx="300" cy="74" r="6" fill="${col}" /><circle cx="335" cy="94" r="6" fill="${col}" /><circle cx="370" cy="80" r="6" fill="${col}" /><text x="300" y="124" fill="${col}" font-size="11" font-weight="700" text-anchor="middle">${mol} →→→</text>`
        : `<circle cx="235" cy="90" r="5" fill="${col}" opacity="0.45" /><text x="300" y="124" fill="var(--text-subtle)" font-size="11" text-anchor="middle">Low ${mol}</text>`}
      <rect x="414" y="54" width="190" height="72" rx="18" fill="${isOn ? "#10b981" : "#64748b"}" opacity="0.2" stroke="${isOn ? "#10b981" : "#64748b"}" stroke-width="2" />
      <text x="509" y="84" fill="${isOn ? "#10b981" : "var(--text-muted)"}" font-size="12" font-weight="700" text-anchor="middle">Receiver Cell (${isOn ? "ON" : "OFF"})</text>
      <text x="509" y="104" fill="var(--text)" font-size="11" text-anchor="middle">${rec}</text>
    `);
  }

  window.IGEM_SPOTLIGHTS = SPOTLIGHTS;

  // Interactive Circular Plasmid Map SVG generator for Plasmid Vectors (Requirement #3!)
  const BACKBONE_CATALOG = {
    "BBa_J435500": {
      short: "pOpen_v3 (BBa_J435500)",
      zh: "FreeGenes 開源高拷貝載體 (AmpR, ColE1/pMB1, 2,001 bp)",
      en: "FreeGenes open-source high-copy vector (AmpR, ColE1/pMB1, 2,001 bp)",
      ori: "ColE1 / pMB1 (High)",
      res: "Ampicillin (AmpR)",
    },
    "pOpen_build": {
      short: "pOpen_v3 (pOpen_build)",
      zh: "FreeGenes 開源高拷貝組裝載體 (AmpR, pMB1/ColE1, ~2.0 kb)",
      en: "FreeGenes open-source high-copy build vector (AmpR, pMB1/ColE1, ~2.0 kb)",
      ori: "pMB1 / ColE1 (High)",
      res: "Ampicillin (AmpR)",
    },
    "pOpen": {
      short: "pOpen (FreeGenes)",
      zh: "FreeGenes 開源高拷貝載體 (AmpR, pMB1/ColE1, ~2.0 kb)",
      en: "FreeGenes open-source high-copy vector (AmpR, pMB1/ColE1, ~2.0 kb)",
      ori: "pMB1 / ColE1 (High)",
      res: "Ampicillin (AmpR)",
    },
    "pET-28a(+)": {
      short: "pET-28a(+)",
      zh: "Novagen T7-lacO 原核表現載體 (KanR, pBR322, 5,369 bp)",
      en: "Novagen T7-lacO expression vector (KanR, pBR322, 5,369 bp)",
      ori: "pBR322 / f1 ori",
      res: "Kanamycin (KanR)",
    },
    "BBa_J433100": {
      short: "Asimov Base (BBa_J433100)",
      zh: "Asimov 哺乳類標準骨架 (KanR, ColE1, 1,755 bp)",
      en: "Asimov mammalian base backbone (KanR, ColE1, 1,755 bp)",
      ori: "ColE1 (High)",
      res: "Kanamycin (KanR)",
    },
  };

  function resolveBackboneInfo(rawBb, p) {
    const bb = String(rawBb || "").trim();
    const cleanBb = bb.replace(/\[\+\]/g, "").trim();
    for (const [k, info] of Object.entries(BACKBONE_CATALOG)) {
      if (cleanBb === k || bb.includes(k)) return info;
    }
    if (/^pSB1C[35]/i.test(cleanBb)) {
      const isTypeIIS = /C5/i.test(cleanBb) || /SA|SB|SC|SD|C$/i.test(cleanBb);
      return {
        short: cleanBb,
        zh: isTypeIIS ? "iGEM 標準 Type IIS 運送/儲存骨架 (CmR, pMB1 高拷貝, ~2.1 kb)" : "iGEM 經典 BioBrick RFC 10 標準骨架 (CmR, pMB1 高拷貝, ~2.1 kb)",
        en: isTypeIIS ? "iGEM standard Type IIS shipping backbone (CmR, pMB1 high-copy, ~2.1 kb)" : "Classic iGEM BioBrick RFC 10 backbone (CmR, pMB1 high-copy, ~2.1 kb)",
        ori: "pMB1 / pUC (High)",
        res: "Chloramphenicol (CmR)",
      };
    }
    if (/^pSTK/i.test(cleanBb)) {
      return {
        short: cleanBb,
        zh: "SubtiToolKit EcoFlex 枯草桿菌模組骨架 (ColE1 高拷貝)",
        en: "SubtiToolKit EcoFlex B. subtilis modular backbone (ColE1 high-copy)",
        ori: "ColE1 (High)",
        res: p.resistance || "Chloramphenicol",
      };
    }
    if (/^BBa_J433/i.test(cleanBb)) {
      return {
        short: `Asimov (${cleanBb})`,
        zh: "Asimov 哺乳動物模組化選殖骨架 (ColE1)",
        en: "Asimov mammalian modular cloning backbone (ColE1)",
        ori: "ColE1 (High)",
        res: p.resistance || "Kanamycin / Ampicillin",
      };
    }
    return {
      short: cleanBb || (p.name || "").slice(0, 20),
      zh: cleanBb ? `標準承載質體骨架 (${cleanBb})` : "標準環狀質體骨架",
      en: cleanBb ? `Carrier plasmid backbone (${cleanBb})` : "Circular plasmid backbone",
      ori: p.origin || "ColE1 / pMB1",
      res: p.resistance || "AntibioticR",
    };
  }

  window.RENDER_PLASMID_MAP = function (p, lang) {
    const zh = lang === "zh";
    const cx = 210, cy = 128, r = 76;
    const polar = (deg, rad = r) => {
      const a = ((deg - 90) * Math.PI) / 180;
      return [cx + rad * Math.cos(a), cy + rad * Math.sin(a)];
    };
    const arcPath = (startDeg, endDeg, rad = r) => {
      const [x1, y1] = polar(startDeg, rad);
      const [x2, y2] = polar(endDeg, rad);
      const large = endDeg - startDeg > 180 ? 1 : 0;
      return `M ${x1.toFixed(1)} ${y1.toFixed(1)} A ${rad} ${rad} 0 ${large} 1 ${x2.toFixed(1)} ${y2.toFixed(1)}`;
    };

    const isInsertMode = !p.isVector && Boolean(p.backbone);
    const bbInfo = resolveBackboneInfo(p.backbone, p);

    let topLabel, topCol;
    if (isInsertMode) {
      topLabel = `${zh ? "嵌入元件" : "Insert"}: ${p.name.length > 24 ? p.name.slice(0, 23) + "…" : p.name}`;
      const catColors = { regulatory: "#16a34a", reporters: "#0ea5e9", enzymes: "#7c3aed", inducible: "#f59e0b", qs: "#0d9488", crispr: "#dc2626", composite: "#6366f1", cloning: "#4f46e5" };
      topCol = p.swatch || catColors[p.category] || "#6366f1";
    } else {
      topLabel = p.dropout || "MCS / Cloning Site";
      topCol = topLabel.includes("GFP") ? "#10b981" : (topLabel.includes("LacZ") ? "#3b82f6" : (topLabel.includes("RFP") ? "#ef4444" : "#8b5cf6"));
    }

    const rawOri = p.origin && !/^OriginOfRepl/i.test(p.origin) ? p.origin : bbInfo.ori;
    const oriLabel = rawOri || "OriV";
    const resLabel = p.resistance || bbInfo.res || "AntibioticR";
    const enz = (isInsertMode ? (p.flankSite || p.cutEnzyme) : (p.asmSite || p.cutEnzyme)) || "BsaI";
    const fs5 = (isInsertMode ? (p.flank5 || p.oh5) : (p.asm5 || p.oh5)) || "5' FS";
    const fs3 = (isInsertMode ? (p.flank3 || p.oh3) : (p.asm3 || p.oh3)) || "3' FS";
    const partLenStr = p.partLen ? `${p.partLenEst ? "~" : ""}${p.partLen} bp` : "";
    const fullLenStr = p.seqLen && String(p.seqLen) !== String(p.partLen) ? `${p.seqLen} bp` : "";
    const sizeText = isInsertMode
      ? (partLenStr && fullLenStr ? `Insert ${partLenStr} · ${zh ? "全長" : "Total"} ${fullLenStr}` : (partLenStr ? `Insert ${partLenStr}` : (p.seqLen ? `${p.seqLen} bp` : "Circular")))
      : (p.seqLen ? `${p.seqLen} bp` : (p.copyNumber && !/^CopyNu/i.test(p.copyNumber) ? p.copyNumber : "Circular"));
    const centerTitle = isInsertMode ? bbInfo.short : p.name;

    const [sx5, sy5] = polar(312, r + 14);
    const [sx3, sy3] = polar(48, r + 14);
    const [ax, ay] = polar(42, r);

    return `
      <div class="plasmid-map-box">
        <svg class="plasmid-svg" viewBox="0 0 420 262" xmlns="http://www.w3.org/2000/svg">
          <rect x="4" y="4" width="412" height="254" rx="12" fill="var(--svg-bg)" stroke="var(--border)" />
          <!-- Backbone Circle -->
          <circle cx="${cx}" cy="${cy}" r="${r}" fill="none" stroke="var(--svg-dna)" stroke-width="5" opacity="0.45" />

          <!-- Insert / Dropout Cassette (top arc: 318° to 42°) -->
          <path d="${arcPath(318, 42, r)}" fill="none" stroke="${topCol}" stroke-width="13" stroke-linecap="round" />
          ${isInsertMode ? `<circle cx="${ax.toFixed(1)}" cy="${ay.toFixed(1)}" r="4" fill="#ffffff" stroke="${topCol}" stroke-width="2" />` : ""}
          <text x="${cx}" y="28" fill="${topCol}" font-size="11.2" font-weight="700" text-anchor="middle">${escSbol(topLabel)}</text>

          <!-- 5' and 3' Type IIS / Cloning Cut Sites -->
          <circle cx="${polar(314)[0].toFixed(1)}" cy="${polar(314)[1].toFixed(1)}" r="4.5" fill="#f59e0b" />
          <text x="${(sx5 - 6).toFixed(1)}" y="${sy5.toFixed(1)}" fill="#d97706" font-size="9.8" font-weight="700" text-anchor="end">✂ ${escSbol(enz.slice(0, 14))} (${escSbol(fs5)})</text>
          <circle cx="${polar(46)[0].toFixed(1)}" cy="${polar(46)[1].toFixed(1)}" r="4.5" fill="#f59e0b" />
          <text x="${(sx3 + 6).toFixed(1)}" y="${sy3.toFixed(1)}" fill="#d97706" font-size="9.8" font-weight="700" text-anchor="start">✂ ${escSbol(enz.slice(0, 14))} (${escSbol(fs3)})</text>

          <!-- Resistance Marker (right-bottom arc: 102° to 165°) -->
          <path d="${arcPath(102, 165, r)}" fill="none" stroke="#ec4899" stroke-width="12" stroke-linecap="round" />
          <text x="320" y="232" fill="#ec4899" font-size="10.5" font-weight="700" text-anchor="middle">${escSbol(resLabel.slice(0, 22))}</text>

          <!-- Replication Origin (left-bottom arc: 198° to 260°) -->
          <path d="${arcPath(198, 260, r)}" fill="none" stroke="#0ea5e9" stroke-width="12" stroke-linecap="round" />
          <text x="102" y="232" fill="#0ea5e9" font-size="10.5" font-weight="700" text-anchor="middle">${escSbol(oriLabel.slice(0, 22))}</text>

          <!-- Center Title -->
          <text x="${cx}" y="${cy - 8}" fill="var(--text)" font-size="11.5" font-weight="700" text-anchor="middle">${escSbol(centerTitle.slice(0, 23))}</text>
          <text x="${cx}" y="${cy + 10}" fill="var(--text-subtle)" font-size="11" text-anchor="middle">${escSbol(sizeText)}</text>
          <text x="${cx}" y="${cy + 26}" fill="var(--primary)" font-size="10" font-weight="600" text-anchor="middle">${escSbol(p.id)}</text>
        </svg>
        <div class="plasmid-map-legend">
          ${isInsertMode
            ? `<div><span class="pm-dot" style="background:${topCol}"></span><strong>${zh ? "嵌入元件 (Insert)" : "Cloned Insert"}:</strong> ${escSbol(p.name)} ${partLenStr ? `<strong>(${escSbol(partLenStr)})</strong>` : ""} ${p.role ? `· ${escSbol(p.role)}` : ""}</div>
               <div><span class="pm-dot" style="background:#64748b"></span><strong>${zh ? "承載骨架 (Backbone)" : "Plasmid Backbone"}:</strong> <code>${escSbol(bbInfo.short)}</code> — ${escSbol(zh ? bbInfo.zh : bbInfo.en)}</div>`
            : `<div><span class="pm-dot" style="background:${topCol}"></span><strong>${zh ? "選殖/篩選區" : "Cloning/Dropout"}:</strong> ${escSbol(topLabel)}</div>`}
          <div><span class="pm-dot" style="background:#f59e0b"></span><strong>${zh ? "限制酶與黏性末端" : "Cut Enzyme & Overhangs"}:</strong> ${escSbol(enz)} (5' <code>${escSbol(fs5)}</code> ··· 3' <code>${escSbol(fs3)}</code>)</div>
          <div><span class="pm-dot" style="background:#ec4899"></span><strong>${zh ? "抗藥性篩選" : "Resistance"}:</strong> ${escSbol(resLabel)}</div>
          <div><span class="pm-dot" style="background:#0ea5e9"></span><strong>${zh ? "複製起點 / 拷貝數" : "Origin / Copy #"}:</strong> ${escSbol(oriLabel)} ${p.copyNumber && !/^CopyNu/i.test(p.copyNumber) ? `(${escSbol(p.copyNumber)})` : ""}</div>
        </div>
      </div>
    `;
  };

  // Interactive Hill Equation Dose-Response Simulator & Curve Plotter!
  window.EVAL_HILL = function (h, x) {
    const xn = Math.pow(Math.max(0, x), h.n);
    const Kn = Math.pow(h.K, h.n);
    const frac = h.type === "repression" ? Kn / (Kn + xn) : xn / (Kn + xn);
    return h.ymin + (h.ymax - h.ymin) * frac;
  };

  window.RENDER_HILL_CURVE_SVG = function (h, curX, lang) {
    const zh = lang === "zh";
    const W = 420, H = 190;
    const padL = 52, padR = 18, padT = 18, padB = 34;
    const pw = W - padL - padR;
    const ph = H - padT - padB;
    const logMin = Math.log10(h.K) - 2.5;
    const logMax = Math.log10(h.K) + 2.5;

    const xToPx = (x) => {
      const lx = Math.log10(Math.max(Math.pow(10, logMin), x));
      return padL + ((lx - logMin) / (logMax - logMin)) * pw;
    };
    const yToPx = (y) => {
      const frac = Math.min(1, Math.max(0, y / (h.ymax * 1.08)));
      return padT + (1 - frac) * ph;
    };

    let pts = [];
    for (let i = 0; i <= 80; i++) {
      const lx = logMin + (i / 80) * (logMax - logMin);
      const xv = Math.pow(10, lx);
      const yv = window.EVAL_HILL(h, xv);
      pts.push(`${xToPx(xv).toFixed(1)},${yToPx(yv).toFixed(1)}`);
    }

    const kx = xToPx(h.K);
    const ky = yToPx(window.EVAL_HILL(h, h.K));
    const cx = xToPx(curX);
    const cy = yToPx(window.EVAL_HILL(h, curX));
    const col = h.type === "repression" ? "#ec4899" : "#8b5cf6";

    const fmtConc = (v) => (v >= 1000 ? `${(v / 1000).toFixed(1)}k` : v >= 1 ? v.toFixed(1) : v.toPrecision(2));

    return `
      <svg class="hill-svg" viewBox="0 0 ${W} ${H}" xmlns="http://www.w3.org/2000/svg">
        <rect x="2" y="2" width="${W - 4}" height="${H - 4}" rx="10" fill="var(--svg-bg)" stroke="var(--border)" />
        <!-- Axes -->
        <line x1="${padL}" y1="${padT}" x2="${padL}" y2="${H - padB}" stroke="var(--svg-dna)" stroke-width="1.5" />
        <line x1="${padL}" y1="${H - padB}" x2="${W - padR}" y2="${H - padB}" stroke="var(--svg-dna)" stroke-width="1.5" />
        <!-- Y ticks -->
        <text x="${padL - 6}" y="${padT + 4}" fill="var(--text-subtle)" font-size="9.5" text-anchor="end">${h.ymax.toFixed(2)}</text>
        <text x="${padL - 6}" y="${(padT + H - padB) / 2 + 3}" fill="var(--text-subtle)" font-size="9.5" text-anchor="end">${(h.ymax / 2).toFixed(2)}</text>
        <text x="${padL - 6}" y="${H - padB + 3}" fill="var(--text-subtle)" font-size="9.5" text-anchor="end">0</text>
        <text x="14" y="${H / 2}" fill="var(--text-subtle)" font-size="9.5" font-weight="700" text-anchor="middle" transform="rotate(-90 14 ${H / 2})">Output (RPU)</text>
        <!-- X ticks -->
        <text x="${padL}" y="${H - 18}" fill="var(--text-subtle)" font-size="9" text-anchor="start">${fmtConc(Math.pow(10, logMin))}</text>
        <text x="${kx}" y="${H - 18}" fill="${col}" font-size="9.5" font-weight="700" text-anchor="middle">K=${h.K}</text>
        <text x="${W - padR}" y="${H - 18}" fill="var(--text-subtle)" font-size="9" text-anchor="end">${fmtConc(Math.pow(10, logMax))}</text>
        <text x="${(padL + W - padR) / 2}" y="${H - 6}" fill="var(--text-subtle)" font-size="9.5" font-weight="700" text-anchor="middle">${h.inducer} (${h.unit}, log scale)</text>
        <!-- K dashed guide -->
        <line x1="${kx}" y1="${padT}" x2="${kx}" y2="${H - padB}" stroke="${col}" stroke-width="1.2" stroke-dasharray="4 3" opacity="0.6" />
        <line x1="${padL}" y1="${ky}" x2="${kx}" y2="${ky}" stroke="${col}" stroke-width="1" stroke-dasharray="3 3" opacity="0.45" />
        <!-- Hill Curve -->
        <polyline fill="none" stroke="${col}" stroke-width="3" points="${pts.join(" ")}" />
        <!-- Current point -->
        <line x1="${cx}" y1="${cy}" x2="${cx}" y2="${H - padB}" stroke="#f59e0b" stroke-width="1.5" stroke-dasharray="3 2" />
        <circle cx="${cx}" cy="${cy}" r="6" fill="#f59e0b" stroke="#fff" stroke-width="2" />
      </svg>
    `;
  };

  window.MOUNT_HILL_SIMULATOR = function (container, h, lang) {
    if (!container || !h) return;
    const zh = lang === "zh";
    const logMin = Math.log10(h.K) - 2.5;
    const logMax = Math.log10(h.K) + 2.5;
    const initLog = Math.log10(h.K);
    const eqText = h.type === "repression"
      ? `y(x) = ${h.ymin} + (${h.ymax} − ${h.ymin}) · Kⁿ / (Kⁿ + xⁿ)`
      : `y(x) = ${h.ymin} + (${h.ymax} − ${h.ymin}) · xⁿ / (Kⁿ + xⁿ)`;

    container.innerHTML = `
      <div class="hill-sim-box">
        <div class="hill-left">
          <div class="hill-eq">${eqText}</div>
          <div class="hill-curve-slot"></div>
        </div>
        <div class="hill-right">
          <div class="hill-params-mini">
            <span><strong>y_max:</strong> ${h.ymax} RPU</span>
            <span><strong>y_min:</strong> ${h.ymin} RPU</span>
            <span><strong>K (EC50):</strong> ${h.K} ${h.unit}</span>
            <span><strong>Hill n:</strong> ${h.n}</span>
            <span><strong>${zh ? "動態範圍" : "Dynamic Range"}:</strong> ~${h.fold}×</span>
          </div>
          <label class="hill-slider-lbl">
            ${zh ? `調整 ${h.inducer} 濃度 (${h.unit})：` : `Adjust ${h.inducer} (${h.unit}):`}
            <input type="number" class="hill-num-input" step="any" min="0" value="${h.K}" />
          </label>
          <input type="range" class="hill-slider" min="${logMin.toFixed(2)}" max="${logMax.toFixed(2)}" step="0.02" value="${initLog.toFixed(2)}" />
          <div class="hill-readout"></div>
          <div class="hill-ref">📚 ${h.ref}</div>
        </div>
      </div>
    `;

    const slot = container.querySelector(".hill-curve-slot");
    const slider = container.querySelector(".hill-slider");
    const numIn = container.querySelector(".hill-num-input");
    const readout = container.querySelector(".hill-readout");

    function update(valX) {
      const y = window.EVAL_HILL(h, valX);
      const pct = ((y - h.ymin) / Math.max(1e-9, h.ymax - h.ymin)) * 100;
      const foldOverBasal = y / Math.max(1e-9, h.ymin);
      slot.innerHTML = window.RENDER_HILL_CURVE_SVG(h, valX, lang);
      readout.innerHTML = `
        <div><strong>${zh ? "預估表現量" : "Predicted Output"}:</strong> <span class="hill-rpu">${y.toFixed(3)} RPU</span></div>
        <div>${zh ? "達最大強度比例" : "% of Max"}: <strong>${pct.toFixed(1)}%</strong> · ${zh ? "相較基礎值倍率" : "Fold vs Basal"}: <strong>${foldOverBasal.toFixed(1)}×</strong></div>
      `;
    }

    slider.addEventListener("input", () => {
      const x = Math.pow(10, parseFloat(slider.value));
      numIn.value = x >= 10 ? x.toFixed(1) : Number(x.toPrecision(3));
      update(x);
    });
    numIn.addEventListener("input", () => {
      const x = Math.max(0, parseFloat(numIn.value) || 0);
      if (x > 0) slider.value = Math.min(logMax, Math.max(logMin, Math.log10(x))).toFixed(2);
      update(x);
    });

    update(h.K);
  };

  // =========================================================================
  // Interactive SBOL Composite Architecture + Dual-Column Inspector (Option 3B)
  // =========================================================================
  const SBOL_META = {
    promoter:   { badge: "Prom",   labelZh: "啟動子 (Promoter)",         labelEn: "Promoter",            color: "#4ade80", text: "#86efac", cls: "sbol-r-prom", w: 112 },
    operator:   { badge: "Op",     labelZh: "操縱子位點 (Operator)",     labelEn: "Operator Site",       color: "#2dd4bf", text: "#99f6e4", cls: "sbol-r-op",   w: 96  },
    rbs:        { badge: "RBS",    labelZh: "核糖體結合位 (RBS)",        labelEn: "RBS",                 color: "#fbbf24", text: "#fde68a", cls: "sbol-r-rbs",  w: 102 },
    insulator:  { badge: "Ins",    labelZh: "絕緣 / 空白框架",           labelEn: "Insulator / Frame",   color: "#fb923c", text: "#fed7aa", cls: "sbol-r-ins",  w: 112 },
    signal:     { badge: "SP",     labelZh: "分泌訊號肽 (Signal)",       labelEn: "Signal Peptide",      color: "#38bdf8", text: "#7dd3fc", cls: "sbol-r-sig",  w: 108 },
    cds:        { badge: "CDS",    labelZh: "核心編碼序列 (CDS)",        labelEn: "Coding Sequence",     color: "#8b5cf6", text: "#ddd6fe", cls: "sbol-r-cds",  w: 158 },
    linker:     { badge: "Link",   labelZh: "連接肽 (Linker)",           labelEn: "Linker",              color: "#22d3ee", text: "#a5f3fc", cls: "sbol-r-link", w: 94  },
    tag:        { badge: "Tag",    labelZh: "親和 / 偵測標籤 (Tag)",     labelEn: "Affinity Tag",        color: "#ec4899", text: "#f9a8d4", cls: "sbol-r-tag",  w: 92  },
    ires:       { badge: "IRES",   labelZh: "內部核糖體進入位點 (IRES)", labelEn: "IRES",                color: "#818cf8", text: "#c7d2fe", cls: "sbol-r-ires", w: 104 },
    terminator: { badge: "Term",   labelZh: "轉錄終止子 (Terminator)",   labelEn: "Terminator",          color: "#f87171", text: "#fca5a5", cls: "sbol-r-term", w: 104 },
    module:     { badge: "TU",     labelZh: "複合功能次模組 (Module)",   labelEn: "Sub-Module (TU)",     color: "#6366f1", text: "#c7d2fe", cls: "sbol-r-mod",  w: 162 },
  };

  function escSbol(s) {
    return String(s || "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function truncSbol(s, maxLen) {
    const str = String(s || "");
    return str.length > maxLen ? str.slice(0, maxLen - 1) + "…" : str;
  }

  function renderSbolSvg(comp, activeIdx, lang) {
    const zh = lang === "zh";
    const items = comp.components || [];
    const gap = 16;
    const padX = 40;
    let cursor = padX;
    const layout = items.map((c) => {
      const m = SBOL_META[c.role] || SBOL_META.cds;
      const x = cursor;
      cursor += m.w + gap;
      return { c, m, x, w: m.w };
    });
    const totalW = Math.max(760, cursor - gap + padX);
    const yLine = 76;
    const hasOh = Array.isArray(comp.overhangs) && comp.overhangs.length > 0;
    const svgH = hasOh ? 156 : 140;

    // Center content if totalW > used width
    const usedW = cursor - gap - padX;
    const offsetX = Math.max(0, Math.floor((totalW - usedW - padX * 2) / 2));

    let glyphs = "";
    layout.forEach((item, idx) => {
      const { c, m, w } = item;
      const x = item.x + offsetX;
      const cx = x + w / 2;
      const isSel = idx === activeIdx;
      const strokeSel = isSel ? ' stroke="#fde047" stroke-width="2.5" filter="url(#sbolGlow)"' : "";
      const selFrame = isSel
        ? `<rect x="${x - 6}" y="12" width="${w + 12}" height="118" rx="11" fill="rgba(139,92,246,0.18)" stroke="#a78bfa" stroke-dasharray="4 3" stroke-width="1.5"/>
           <rect x="${cx - 34}" y="17" width="68" height="17" rx="8.5" fill="#fde047"/>
           <text x="${cx}" y="29" text-anchor="middle" font-size="9.5" font-weight="800" fill="#422006">${zh ? "★ 檢視中" : "★ Selected"}</text>`
        : "";

      let shape = "";
      const shortName = escSbol(truncSbol(c.name, 14));
      const shortRole = escSbol(truncSbol(zh ? c.roleZh : c.roleEn, 11));

      if (c.role === "promoter") {
        shape = `
          <path d="M ${cx - 26} ${yLine} L ${cx - 26} 40 L ${cx + 22} 40" fill="none" stroke="${isSel ? "#fde047" : "#4ade80"}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"${isSel ? ' filter="url(#sbolGlow)"' : ""}/>
          <polygon points="${cx + 18},32 ${cx + 34},40 ${cx + 18},48" fill="${isSel ? "#fde047" : "#4ade80"}"/>
          <rect x="${x + 2}" y="${yLine + 11}" width="${w - 4}" height="35" rx="7" fill="#1e293b" stroke="${isSel ? "#fde047" : "#334155"}"/>
          <text x="${cx}" y="${yLine + 26}" text-anchor="middle" font-size="10.5" font-weight="700" fill="#86efac">${shortName}</text>
          <text x="${cx}" y="${yLine + 40}" text-anchor="middle" font-size="9" fill="#94a3b8">${shortRole}</text>
        `;
      } else if (c.role === "rbs") {
        shape = `
          <path d="M ${cx - 22} ${yLine} A 22 22 0 0 1 ${cx + 22} ${yLine} Z" fill="#fbbf24" stroke="${isSel ? "#fde047" : "#d97706"}" stroke-width="2"${isSel ? ' filter="url(#sbolGlow)"' : ""}/>
          <rect x="${x + 2}" y="${yLine + 11}" width="${w - 4}" height="35" rx="7" fill="#1e293b" stroke="${isSel ? "#fde047" : "#334155"}"/>
          <text x="${cx}" y="${yLine + 26}" text-anchor="middle" font-size="10.5" font-weight="700" fill="#fde68a">${shortName}</text>
          <text x="${cx}" y="${yLine + 40}" text-anchor="middle" font-size="9" fill="#94a3b8">${shortRole}</text>
        `;
      } else if (c.role === "terminator") {
        shape = `
          <line x1="${cx}" y1="${yLine}" x2="${cx}" y2="40" stroke="${isSel ? "#fde047" : "#f87171"}" stroke-width="4.5" stroke-linecap="round"${isSel ? ' filter="url(#sbolGlow)"' : ""}/>
          <line x1="${cx - 22}" y1="40" x2="${cx + 22}" y2="40" stroke="${isSel ? "#fde047" : "#f87171"}" stroke-width="4.5" stroke-linecap="round"/>
          <rect x="${x + 2}" y="${yLine + 11}" width="${w - 4}" height="35" rx="7" fill="#1e293b" stroke="${isSel ? "#fde047" : "#334155"}"/>
          <text x="${cx}" y="${yLine + 26}" text-anchor="middle" font-size="10.5" font-weight="700" fill="#fca5a5">${shortName}</text>
          <text x="${cx}" y="${yLine + 40}" text-anchor="middle" font-size="9" fill="#94a3b8">${shortRole}</text>
        `;
      } else if (c.role === "signal") {
        shape = `
          <rect x="${x + 4}" y="${yLine - 20}" width="${w - 8}" height="40" rx="6" fill="#0284c7" stroke="${isSel ? "#fde047" : "#38bdf8"}" stroke-width="2"${isSel ? ' filter="url(#sbolGlow)"' : ""}/>
          <line x1="${x + 20}" y1="${yLine - 20}" x2="${x + 12}" y2="${yLine + 20}" stroke="#bae6fd" stroke-width="2" opacity="0.4"/>
          <line x1="${x + 40}" y1="${yLine - 20}" x2="${x + 32}" y2="${yLine + 20}" stroke="#bae6fd" stroke-width="2" opacity="0.4"/>
          <line x1="${x + 60}" y1="${yLine - 20}" x2="${x + 52}" y2="${yLine + 20}" stroke="#bae6fd" stroke-width="2" opacity="0.4"/>
          <line x1="${x + 80}" y1="${yLine - 20}" x2="${x + 72}" y2="${yLine + 20}" stroke="#bae6fd" stroke-width="2" opacity="0.4"/>
          <text x="${cx}" y="${yLine + 4}" text-anchor="middle" font-size="11.5" font-weight="800" fill="#fff">${shortName}</text>
          <text x="${cx}" y="${yLine + 38}" text-anchor="middle" font-size="9.5" font-weight="700" fill="#7dd3fc">${shortRole}</text>
        `;
      } else if (c.role === "cds") {
        shape = `
          <polygon points="${x + 4},${yLine - 22} ${x + w - 26},${yLine - 22} ${x + w - 4},${yLine} ${x + w - 26},${yLine + 22} ${x + 4},${yLine + 22}" fill="#8b5cf6" stroke="${isSel ? "#fde047" : "#a78bfa"}" stroke-width="${isSel ? "2.5" : "2"}"${isSel ? ' filter="url(#sbolGlow)"' : ""}/>
          <text x="${cx - 6}" y="${yLine + 5}" text-anchor="middle" font-size="12" font-weight="800" fill="#ffffff">${shortName}</text>
          <text x="${cx}" y="${yLine + 39}" text-anchor="middle" font-size="9.5" font-weight="700" fill="#ddd6fe">${shortRole}</text>
        `;
      } else if (c.role === "tag") {
        shape = `
          <rect x="${x + 6}" y="${yLine - 15}" width="${w - 12}" height="30" rx="15" fill="#ec4899" stroke="${isSel ? "#fde047" : "#f472b6"}" stroke-width="2"${isSel ? ' filter="url(#sbolGlow)"' : ""}/>
          <text x="${cx}" y="${yLine + 4}" text-anchor="middle" font-size="11" font-weight="800" fill="#fff">${shortName}</text>
          <text x="${cx}" y="${yLine + 38}" text-anchor="middle" font-size="9.5" font-weight="700" fill="#f9a8d4">${shortRole}</text>
        `;
      } else if (c.role === "operator") {
        shape = `
          <rect x="${x + 12}" y="${yLine - 17}" width="${w - 24}" height="34" rx="5" fill="#0d9488" stroke="${isSel ? "#fde047" : "#2dd4bf"}" stroke-width="2"${isSel ? ' filter="url(#sbolGlow)"' : ""}/>
          <text x="${cx}" y="${yLine + 4}" text-anchor="middle" font-size="11" font-weight="800" fill="#fff">${shortName}</text>
          <text x="${cx}" y="${yLine + 38}" text-anchor="middle" font-size="9.5" font-weight="700" fill="#99f6e4">${shortRole}</text>
        `;
      } else if (c.role === "linker") {
        shape = `
          <rect x="${x + 6}" y="${yLine - 11}" width="${w - 12}" height="22" rx="11" fill="#0891b2" stroke="${isSel ? "#fde047" : "#22d3ee"}" stroke-width="2"${isSel ? ' filter="url(#sbolGlow)"' : ""}/>
          <text x="${cx}" y="${yLine + 4}" text-anchor="middle" font-size="10.5" font-weight="800" fill="#fff">${shortName}</text>
          <text x="${cx}" y="${yLine + 38}" text-anchor="middle" font-size="9.5" font-weight="700" fill="#a5f3fc">${shortRole}</text>
        `;
      } else if (c.role === "ires") {
        shape = `
          <path d="M ${x + 10} ${yLine} Q ${cx - 14} ${yLine - 34}, ${cx} ${yLine - 14} Q ${cx + 14} ${yLine - 34}, ${x + w - 10} ${yLine} Z" fill="#6366f1" stroke="${isSel ? "#fde047" : "#a5b4fc"}" stroke-width="2"${isSel ? ' filter="url(#sbolGlow)"' : ""}/>
          <rect x="${x + 4}" y="${yLine + 11}" width="${w - 8}" height="35" rx="7" fill="#1e293b" stroke="${isSel ? "#fde047" : "#334155"}"/>
          <text x="${cx}" y="${yLine + 26}" text-anchor="middle" font-size="10.5" font-weight="700" fill="#c7d2fe">${shortName}</text>
          <text x="${cx}" y="${yLine + 40}" text-anchor="middle" font-size="9" fill="#94a3b8">${shortRole}</text>
        `;
      } else if (c.role === "insulator") {
        shape = `
          <rect x="${x + 8}" y="${yLine - 18}" width="${w - 16}" height="36" rx="6" fill="#334155" stroke="${isSel ? "#fde047" : "#fb923c"}" stroke-width="2" stroke-dasharray="5 3"${isSel ? ' filter="url(#sbolGlow)"' : ""}/>
          <text x="${cx}" y="${yLine + 4}" text-anchor="middle" font-size="10.5" font-weight="700" fill="#fed7aa">${shortName}</text>
          <text x="${cx}" y="${yLine + 38}" text-anchor="middle" font-size="9.5" font-weight="700" fill="#fdba74">${shortRole}</text>
        `;
      } else {
        // module (Level 2 / composite sub-TU block)
        shape = `
          <rect x="${x + 4}" y="${yLine - 24}" width="${w - 8}" height="48" rx="9" fill="#312e81" stroke="${isSel ? "#fde047" : "#818cf8"}" stroke-width="2"${isSel ? ' filter="url(#sbolGlow)"' : ""}/>
          <text x="${cx}" y="${yLine - 2}" text-anchor="middle" font-size="11.5" font-weight="800" fill="#fff">${shortName}</text>
          <text x="${cx}" y="${yLine + 14}" text-anchor="middle" font-size="9.5" fill="#c7d2fe">TU Module</text>
          <text x="${cx}" y="${yLine + 41}" text-anchor="middle" font-size="9.5" font-weight="700" fill="#a5b4fc">${shortRole}</text>
        `;
      }

      glyphs += `<g class="sbol-node" data-sbol-idx="${idx}" style="cursor:pointer">${selFrame}${shape}</g>`;
    });

    // Optional overhangs along bottom
    let ohSvg = "";
    if (hasOh) {
      const ohs = comp.overhangs;
      const startX = offsetX + padX - 4;
      const endX = offsetX + padX + usedW + 4;
      ohs.forEach((oh, i) => {
        const px = ohs.length > 1 ? startX + ((endX - startX) * i) / (ohs.length - 1) : (startX + endX) / 2;
        ohSvg += `<text x="${px.toFixed(0)}" y="148" text-anchor="middle" font-family="Consolas,monospace" font-size="9.5" fill="#38bdf8" opacity="0.88">${escSbol(oh)}</text>`;
      });
    }

    return `
      <svg class="sbol-svg" viewBox="0 0 ${totalW} ${svgH}" width="100%" style="min-width:${Math.min(totalW, 640)}px;height:auto;display:block" xmlns="http://www.w3.org/2000/svg">
        <defs>
          <filter id="sbolGlow" x="-20%" y="-20%" width="140%" height="140%">
            <feDropShadow dx="0" dy="0" stdDeviation="4" flood-color="#fde047" flood-opacity="0.72"/>
          </filter>
        </defs>
        <line x1="26" y1="${yLine}" x2="${totalW - 26}" y2="${yLine}" stroke="#64748b" stroke-width="3.5" stroke-linecap="round"/>
        <text x="12" y="${yLine + 4}" font-size="11" font-weight="700" fill="#94a3b8">5'</text>
        <text x="${totalW - 20}" y="${yLine + 4}" font-size="11" font-weight="700" fill="#94a3b8">3'</text>
        ${glyphs}
        ${ohSvg}
      </svg>
    `;
  }

  window.MOUNT_COMPOSITE_INSPECTOR = function (container, part, lang, onJumpPart) {
    if (!container || !part || !part.composition) return;
    const comp = part.composition;
    const items = comp.components || [];
    if (!items.length) return;
    const zh = lang === "zh";

    // Default to first CDS or module so user immediately sees core payload
    let activeIdx = items.findIndex((c) => c.role === "cds" || c.role === "module");
    if (activeIdx < 0) activeIdx = 0;

    function render() {
      const sel = items[activeIdx] || items[0];
      const meta = SBOL_META[sel.role] || SBOL_META.cds;
      const prevName = activeIdx > 0 ? items[activeIdx - 1].name : "5'";
      const nextName = activeIdx < items.length - 1 ? items[activeIdx + 1].name : "3'";

      const listHtml = items.map((c, idx) => {
        const m = SBOL_META[c.role] || SBOL_META.cds;
        const idTag = c.partId
          ? `<span class="sbol-id-tag">${escSbol(c.partId)}${idx === activeIdx ? " ◀" : ""}</span>`
          : `<span class="sbol-id-tag muted">${zh ? "內嵌" : "Inline"}${idx === activeIdx ? " ◀" : ""}</span>`;
        return `
          <button type="button" class="sbol-list-item ${idx === activeIdx ? "active" : ""}" data-sbol-idx="${idx}">
            <span class="sbol-idx-dot">${idx + 1}</span>
            <span class="sbol-role-pill ${m.cls}">${escSbol(m.badge)}</span>
            <span class="sbol-item-name">${escSbol(c.name)}</span>
            ${idTag}
          </button>
        `;
      }).join("");

      const jumpBtn = sel.partId
        ? `<button type="button" class="sbol-jump-btn" data-jump-subpart="${escSbol(sel.partId)}">🔗 ${zh ? "跳轉至" : "Open"} ${escSbol(sel.partId)} ↗</button>`
        : `<span class="sbol-inline-tag">${zh ? "內嵌序列元件" : "Inline sequence element"}</span>`;

      container.innerHTML = `
        <div class="sbol-stage">
          <div class="sbol-stage-head">
            <span>🧬 <strong>${zh ? "SBOL 複合元件架構圖" : "SBOL Composite Architecture"}</strong> · 5' → 3' (${items.length} ${zh ? "個次單元" : "subparts"})</span>
            <span class="sbol-stage-hint">👆 ${zh ? "點擊圖上任一符號或下方清單可切換檢視" : "Click any SBOL glyph or row below to inspect"}</span>
          </div>
          <div class="sbol-svg-scroll">
            ${renderSbolSvg(comp, activeIdx, lang)}
          </div>
        </div>

        <div class="sbol-split-grid">
          <div class="sbol-panel">
            <div class="sbol-panel-title">📋 ${zh ? "組成次單元清單 (5' → 3')" : "Subparts List (5' → 3')"}</div>
            <div class="sbol-list">${listHtml}</div>
          </div>

          <div class="sbol-panel">
            <div class="sbol-panel-title">🔎 ${zh ? `次單元詳情檢視（第 ${activeIdx + 1} / ${items.length} 段）` : `Subpart Inspector (#${activeIdx + 1} of ${items.length})`}</div>
            <div class="sbol-inspector-card">
              <div class="sbol-inspector-top">
                <span class="sbol-role-pill ${meta.cls}">${escSbol(zh ? meta.labelZh : meta.labelEn)}</span>
                ${jumpBtn}
              </div>
              <div class="sbol-inspector-name">${escSbol(sel.name)}</div>
              <p class="sbol-inspector-desc">${escSbol(zh ? sel.descZh : sel.descEn)}</p>
              <div class="sbol-kv-row">
                <div class="sbol-kv">
                  <span>${zh ? "上下游銜接" : "Flanking Context"}</span>
                  <strong>${escSbol(prevName)} ➔ [${escSbol(sel.name)}] ➔ ${escSbol(nextName)}</strong>
                </div>
                <div class="sbol-kv">
                  <span>${zh ? "於裝置中之角色" : "Role in Device"}</span>
                  <strong>${escSbol(zh ? (sel.noteZh || sel.roleZh) : (sel.noteEn || sel.roleEn))}</strong>
                </div>
              </div>
            </div>

            <div class="sbol-mech-box">
              <strong>⚡ ${zh ? "整體運作機制與搭配條件：" : "Overall Mechanism & Dependencies:"}</strong>
              ${escSbol(zh ? comp.mechanismZh : comp.mechanismEn)}
            </div>
          </div>
        </div>
      `;

      container.querySelectorAll("[data-sbol-idx]").forEach((el) => {
        el.addEventListener("click", () => {
          const next = parseInt(el.dataset.sbolIdx, 10);
          if (!isNaN(next) && next !== activeIdx) {
            activeIdx = next;
            render();
          }
        });
      });

      const jBtn = container.querySelector("[data-jump-subpart]");
      if (jBtn && typeof onJumpPart === "function") {
        jBtn.addEventListener("click", () => onJumpPart(jBtn.dataset.jumpSubpart));
      }
    }

    render();
  };
})();
