// Interactive Mechanism Spotlight & SVG Diagram Engine (Bilingual ZH / EN)
(function () {
  function svgWrap(inner, viewBox = "0 0 640 165") {
    return `<svg class="mech-svg" viewBox="${viewBox}" xmlns="http://www.w3.org/2000/svg">${inner}</svg>`;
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
      title_zh: "E. coli 蛋白表現工具組細分融合標籤語法",
      title_en: "E. coli Protein Expression Sub-Part Tagging Syntax",
      text_zh: "為解決重組蛋白不溶或難純化問題，本系統將表現卡匣細分為 A–B–N1–N2–N3–C–D–E–F 多段 4-bp 末端，可自由拼接 RiboJ 核酶絕緣子、BCD、pelB 分泌訊號、His/CBD/SUMO/fuGFP 助溶標籤與 TEV/SUMO 蛋白酶切位。",
      text_en: "To optimize recombinant protein solubility and purification, this toolkit subdivides overhangs (A–B–N1–N2–N3–C–D–E–F) to mix-and-match RiboJ insulators, pelB signals, His/CBD/SUMO/fuGFP tags, and TEV/SUMO cleavage sites.",
      toggles: [{ zh: "步驟 1：多段標籤元件", en: "Step 1: Modular Tag Parts" }, { zh: "步驟 2：組裝至 pDest", en: "Step 2: Assemble in pDest" }],
      renderSvg: (s, lang) => buildCloningSVG("ecoli_toolkit", s === 0 ? 1 : 0, lang),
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
      title_zh: "Asimov 哺乳類模組化選殖架構",
      title_en: "Asimov Mammalian Modular Cloning Architecture",
      text_zh: "專為哺乳動物細胞設計，將轉錄單元切分為 Promoter、5' UTR、Kozak-CDS、3' UTR 與 polyA 尾端，再依位置組裝入 L1 TU1–TU4 載體以建構多基因調控迴路。",
      text_en: "Designed for mammalian cells, separating Promoter, 5' UTR, Kozak-CDS, 3' UTR, and polyA modules into L1 TU1–TU4 destination vectors.",
      toggles: [{ zh: "步驟 1：L0 模組切出", en: "Step 1: L0 Modules" }, { zh: "步驟 2：組裝至 L1 TU", en: "Step 2: L1 TU Assembly" }],
      renderSvg: (s, lang) => buildCloningSVG("mammalian_asimov", s === 0 ? 1 : 0, lang),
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
      title_zh: "pOSIP 一步式染色體整合與 BioBrick RFC 10 原理",
      title_en: "pOSIP Chromosomal Integration & BioBrick RFC 10",
      text_zh: "pOSIP 利用噬菌體整合酶將基因迴路以單拷貝方式直接寫入大腸桿菌染色體 attB 位點，免除質體流失與抗生素需求；BioBrick RFC 10 則使用 EcoRI/XbaI/SpeI/PstI 進行經典成對串聯選殖。",
      text_en: "pOSIP uses phage integrases to stably integrate single-copy circuits into E. coli attB chromosomal loci without antibiotics; BioBrick RFC 10 uses classic EcoRI/XbaI/SpeI/PstI idempotent assembly.",
      toggles: [{ zh: "整合前 (質體態)", en: "Before Integration" }, { zh: "整合後 (染色體單拷貝)", en: "Integrated Single-Copy" }],
      renderSvg: (s, lang) => buildCloningSVG("integration_biobrick", s === 0 ? 1 : 0, lang),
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
      title_zh: "單順反子 RBS vs 雙順反子絕緣設計 (BCD) 作用原理",
      title_en: "Monocistronic RBS vs. Bicistronic Design (BCD) Principle",
      text_zh: "傳統單順反子 RBS (如 B0034) 易與下游基因 5' 端摺疊成抑制性 mRNA 髮夾，導致表現量難以預測；Mutalik et al. (2013) 開發的雙順反子設計 (BCD) 利用上游前導核糖體的解旋酶活性強行攤平 mRNA 二級結構，讓第二組 SD2 穩定起始目標基因轉譯。",
      text_en: "Classic monocistronic RBSs (e.g., B0034) can fold with the 5' CDS into inhibitory hairpins. Mutalik et al. (2013) Bicistronic Designs (BCDs) use an upstream leader ribosome's helicase activity to unwind secondary structures, guaranteeing context-independent translation.",
      toggles: [{ zh: "雙順反子 BCD (抗二級結構干擾)", en: "Bicistronic BCD (Insulated)" }, { zh: "傳統單順反子 RBS (易受髮夾影響)", en: "Monocistronic RBS (Context-Sensitive)" }],
      renderSvg: (s, lang) => {
        const bcd = s === 0;
        const zh = lang === "zh";
        return svgWrap(`
          <rect x="8" y="8" width="624" height="149" rx="12" fill="var(--svg-bg)" stroke="var(--border)" />
          <text x="24" y="30" fill="#8b5cf6" font-size="12.5" font-weight="700">${bcd ? (zh ? "雙順反子 BCD：上游核糖體邊譯邊解開 mRNA 摺疊，精準交接至 SD2" : "BCD: Translating leader ribosome melts mRNA hairpins, exposing SD2 reliably") : (zh ? "單順反子 RBS：5' UTR 與 CDS 前端可能互補形成髮夾，遮蔽核糖體結合" : "Monocistronic RBS: 5' UTR–CDS base pairing can sequester the Shine-Dalgarno site")}</text>
          ${bcd ? `
            <line x1="40" y1="98" x2="600" y2="98" stroke="#8b5cf6" stroke-width="4" />
            <rect x="70" y="86" width="54" height="24" rx="5" fill="#6366f1" /><text x="97" y="102" fill="#fff" font-size="10.5" font-weight="700" text-anchor="middle">SD1</text>
            <rect x="130" y="86" width="130" height="24" rx="5" fill="#a855f7" /><text x="195" y="102" fill="#fff" font-size="10.5" font-weight="700" text-anchor="middle">Leader Peptide</text>
            <rect x="266" y="86" width="54" height="24" rx="5" fill="#ec4899" /><text x="293" y="102" fill="#fff" font-size="10.5" font-weight="700" text-anchor="middle">SD2</text>
            <rect x="330" y="84" width="230" height="28" rx="6" fill="#10b981" /><text x="445" y="102" fill="#fff" font-size="11.5" font-weight="700" text-anchor="middle">Target CDS (穩定表現)</text>
            <ellipse cx="220" cy="64" rx="26" ry="13" fill="#0ea5e9" /><text x="220" y="68" fill="#fff" font-size="9.5" font-weight="700" text-anchor="middle">Ribosome →</text>
          ` : `
            <line x1="40" y1="104" x2="220" y2="104" stroke="#94a3b8" stroke-width="4" />
            <path d="M 220 104 L 220 62 C 220 44, 260 44, 260 62 L 260 104" fill="none" stroke="#f43f5e" stroke-width="4" />
            <line x1="260" y1="104" x2="580" y2="104" stroke="#94a3b8" stroke-width="4" />
            <text x="240" y="38" fill="#f43f5e" font-size="11" font-weight="700" text-anchor="middle">${zh ? "抑制性髮夾遮蔽 SD" : "Hairpin traps SD"}</text>
            <rect x="310" y="92" width="230" height="26" rx="6" fill="#64748b" /><text x="425" y="109" fill="#fff" font-size="11" font-weight="700" text-anchor="middle">Target CDS (表現受序列影響)</text>
          `}
          <text x="24" y="144" fill="var(--text-subtle)" font-size="11">${zh ? "建議：高可靠度迴路優先選擇 BCD1/2/8/12/13；經典裝置與簡單表現可選 B0034/B0030/B0032。" : "Tip: Prefer BCD1/2/8/12/13 for predictable circuits; B0034/B0030/B0032 for classic builds."}</text>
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
      title_zh: "冷光酵素 (Bioluminescent Luciferases) 催化發光原理",
      title_en: "Bioluminescent Luciferase Catalysis Principle",
      text_zh: "冷光酶催化螢光素 (Luciferin / Coelenterazine) 氧化直接產生光子，完全不需外部激發光，因此沒有細胞自發螢光背景！單一酵素分子可持續催化訊號放大，靈敏度與動態範圍遠勝螢光蛋白（高達 6–8 個數量級）。",
      text_en: "Luciferases oxidize luciferin/coelenterazine to emit photons directly without external excitation—eliminating autofluorescence background and delivering 6–8 orders of magnitude dynamic range.",
      toggles: [{ zh: "Firefly (需 ATP, 560 nm)", en: "Firefly (ATP-dep, 560 nm)" }, { zh: "Renilla / Gaussia (免 ATP, 480 nm)", en: "Renilla / Gaussia (ATP-free, 480 nm)" }],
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
      title_zh: "呈色酵素 (Chromogenic Enzymes) 催化放大顯色原理",
      title_en: "Chromogenic Enzyme Catalytic Amplification Principle",
      text_zh: "單一呈色酵素分子可連續將數千至數百萬個無色受質轉化為有色產物（如 LacZα 水解 X-gal 呈藍色、HRP 氧化 TMB 呈藍色、RUBY 三酵素將內源酪胺酸轉為鮮紅甜菜紅素），具極高肉眼靈敏度與訊號放大效應。",
      text_en: "A single enzyme turns over thousands of colorless substrate molecules into vivid visible dye (LacZα+X-gal, HRP+TMB, or substrate-free RUBY betalain synthesis), providing strong catalytic amplification.",
      toggles: [{ zh: "外加受質型 (LacZ / HRP / CIAP)", en: "Exogenous Substrate (LacZ/HRP)" }, { zh: "免受質代謝路徑 (RUBY 甜菜紅素)", en: "Substrate-Free (RUBY Betalain)" }],
      renderSvg: (s, lang) => {
        const ruby = s === 1;
        const zh = lang === "zh";
        return svgWrap(`
          <rect x="8" y="8" width="624" height="149" rx="12" fill="var(--svg-bg)" stroke="var(--border)" />
          <text x="24" y="30" fill="${ruby ? "#be123c" : "#0284c7"}" font-size="12.5" font-weight="700">${ruby ? (zh ? "RUBY 途徑：內源 L-Tyrosine → CYP76AD1 → DODA → GT → 鮮紅甜菜紅素" : "RUBY Pathway: Endogenous L-Tyrosine → 3 Enzymes → Vivid Red Betalain") : (zh ? "催化放大：1 個酵素分子 → 轉化數千個無色受質 → 高靈敏度可見顯色" : "Catalytic Amplification: 1 Enzyme → Thousands of Dye Molecules")}</text>
          <rect x="44" y="64" width="145" height="44" rx="10" fill="var(--surface-2)" stroke="var(--border)" />
          <text x="116" y="90" fill="var(--text)" font-size="11.5" font-weight="700" text-anchor="middle">${ruby ? "L-Tyrosine (內源)" : "X-gal / TMB / Nitrocefin"}</text>
          <text x="215" y="90" fill="var(--text-subtle)" font-size="18">→</text>
          <rect x="245" y="58" width="150" height="56" rx="12" fill="${ruby ? "#be123c" : "#0284c7"}" />
          <text x="320" y="90" fill="#fff" font-size="11.5" font-weight="700" text-anchor="middle">${ruby ? "RUBY (3 Enzymes)" : "LacZα / HRP / CIAP"}</text>
          <text x="422" y="90" fill="var(--text-subtle)" font-size="18">→</text>
          <rect x="452" y="64" width="148" height="44" rx="10" fill="${ruby ? "#e11d48" : "#1d4ed8"}" />
          <text x="526" y="90" fill="#fff" font-size="11.5" font-weight="700" text-anchor="middle">${ruby ? "Betalain (鮮紅)" : (zh ? "放大呈色產物" : "Amplified Visible Dye")}</text>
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
      title_zh: "PET 塑膠雙酵素串聯降解路徑 (IsPETase + BHETase)",
      title_en: "Two-Step PET Plastic Depolymerization (IsPETase + BHETase)",
      text_zh: "IsPETase（含野生型及 W159H/S238F 等耐熱高活性工程突變體）將固態 PET 聚酯水解為 MHET 與 BHET；套件中的 BHETase 1 再將 BHET 進一步分解為對苯二甲酸 (TPA) 與乙二醇 (EG) 單體，解除中間產物抑制並達成閉環回收。",
      text_en: "IsPETase (WT and thermostable engineered mutants) depolymerizes solid PET into MHET/BHET; BHETase 1 hydrolyzes BHET into monomers (TPA + EG), relieving product inhibition for circular upcycling.",
      toggles: [{ zh: "步驟 1：IsPETase 水解 PET", en: "Step 1: IsPETase Hydrolysis" }, { zh: "步驟 2：BHETase 釋放單體", en: "Step 2: BHETase Monomer Release" }],
      renderSvg: (s, lang) => {
        const s2 = s === 1;
        return svgWrap(`
          <rect x="8" y="8" width="624" height="149" rx="12" fill="var(--svg-bg)" stroke="var(--border)" />
          <text x="24" y="30" fill="#10b981" font-size="12.5" font-weight="700">${s2 ? "Step 2: BHETase 1 converts BHET → MHET → TPA + Ethylene Glycol (EG)" : "Step 1: IsPETase attacks ester bonds of solid PET plastic → BHET + MHET"}</text>
          <rect x="24" y="66" width="122" height="44" rx="8" fill="#475569" /><text x="85" y="92" fill="#fff" font-size="11.5" font-weight="700" text-anchor="middle">PET Polymer</text>
          <text x="196" y="84" fill="#10b981" font-size="10.5" font-weight="700" text-anchor="middle">IsPETase</text>
          <text x="196" y="99" fill="#10b981" font-size="13" font-weight="700" text-anchor="middle">──→</text>
          <rect x="246" y="66" width="126" height="44" rx="8" fill="${s2 ? "#94a3b8" : "#0ea5e9"}" /><text x="309" y="92" fill="#fff" font-size="11.5" font-weight="700" text-anchor="middle">BHET / MHET</text>
          <text x="422" y="84" fill="#10b981" font-size="10.5" font-weight="700" text-anchor="middle">BHETase 1</text>
          <text x="422" y="99" fill="#10b981" font-size="13" font-weight="700" text-anchor="middle">──→</text>
          <rect x="472" y="66" width="144" height="44" rx="8" fill="${s2 ? "#10b981" : "#94a3b8"}" /><text x="544" y="92" fill="#fff" font-size="11.5" font-weight="700" text-anchor="middle">TPA + EG Monomers</text>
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
      title_zh: "Cas9 雙股切割、Cas9n 單股切口與 Cas13a RNA 靶向原理",
      title_en: "Cas9 DSB, Cas9n Nicking & Cas13a RNA Targeting",
      text_zh: "hSpCas9 透過 RuvC 與 HNH 雙域於 5'-NGG PAM 上游產生雙股斷裂 (DSB)；突變單一催化域的 D10A/H840A 切口酶 (Nickase) 僅切單股大幅降低脫靶；hLwCas13a 則專一靶向 ssRNA 並啟動 SHERLOCK 旁系切割。",
      text_en: "hSpCas9 induces blunt DSBs upstream of 5'-NGG PAMs; D10A/H840A nickases cut a single strand for safer paired-nicking; hLwCas13a cleaves target ssRNA and triggers SHERLOCK collateral cleavage.",
      toggles: [{ zh: "SpCas9 (雙股斷裂 DSB)", en: "SpCas9 (DSB)" }, { zh: "Cas9n (單股切口 Nick)", en: "Cas9n (Single Nick)" }],
      renderSvg: (s, lang) => {
        const nick = s === 1;
        return svgWrap(`
          <rect x="8" y="8" width="624" height="149" rx="12" fill="var(--svg-bg)" stroke="var(--border)" />
          <text x="24" y="30" fill="#f59e0b" font-size="12.5" font-weight="700">${nick ? "Cas9n (D10A or H840A): Single-Strand Nick → Low Off-Target / Prime Editing" : "Wild-Type SpCas9 (RuvC + HNH): Blunt Double-Strand Break at 5'-NGG PAM"}</text>
          <line x1="60" y1="84" x2="305" y2="84" stroke="var(--svg-dna)" stroke-width="5" />
          <line x1="335" y1="84" x2="580" y2="84" stroke="var(--svg-dna)" stroke-width="5" />
          <line x1="60" y1="106" x2="${nick ? 580 : 305}" y2="106" stroke="var(--svg-dna)" stroke-width="5" />
          ${!nick ? `<line x1="335" y1="106" x2="580" y2="106" stroke="var(--svg-dna)" stroke-width="5" />` : ""}
          <rect x="370" y="74" width="54" height="42" rx="6" fill="#f59e0b" opacity="0.25" stroke="#f59e0b" />
          <text x="397" y="99" fill="#d97706" font-size="11" font-weight="700" text-anchor="middle">NGG</text>
          <text x="320" y="96" fill="#ef4444" font-size="20" text-anchor="middle">✂</text>
        `);
      },
    },
    cas_dead_be: {
      title_zh: "dCas (CRISPRi/a) 與 ABE8e 腺嘌呤鹼基編輯原理",
      title_en: "dCas9 (CRISPRi/a) & ABE8e Adenine Base Editing",
      text_zh: "去活化 dCas9 保留精準結合能力，可作為可程式化轉錄路障 (CRISPRi)；ABE8e 則將 TadA-8e 腺嘌呤去胺酶融合於 Cas9n，不需造成雙股斷裂即可直接將 A·T 鹼基對精準改寫為 G·C！",
      text_en: "Catalytically dead dCas9 acts as a programmable transcriptional roadblock (CRISPRi), while ABE8e fuses TadA-8e deaminase to Cas9n for DSB-free A·T → G·C single-base conversion.",
      toggles: [{ zh: "ABE8e (A·T → G·C 鹼基編輯)", en: "ABE8e Base Editing" }, { zh: "dCas9 (CRISPRi 轉錄阻斷)", en: "dCas9 CRISPRi Block" }],
      renderSvg: (s, lang) => {
        const i = s === 1;
        return svgWrap(`
          <rect x="8" y="8" width="624" height="149" rx="12" fill="var(--svg-bg)" stroke="var(--border)" />
          <text x="24" y="30" fill="#8b5cf6" font-size="12.5" font-weight="700">${i ? "dhSpCas9 + sgRNA binds promoter/CDS → Sterically blocks RNAP (CRISPRi)" : "ABE8e (TadA-8e V106W + Cas9n): Deaminates A → Inosine → Read as G (No DSB!)"}</text>
          <line x1="50" y1="104" x2="590" y2="104" stroke="var(--svg-dna)" stroke-width="5" />
          <rect x="230" y="64" width="160" height="52" rx="16" fill="#8b5cf6" opacity="0.25" stroke="#8b5cf6" stroke-width="2.5" />
          <text x="310" y="94" fill="#7c3aed" font-size="12" font-weight="700" text-anchor="middle">${i ? "dCas9 Roadblock" : "ABE8e: A → I → G"}</text>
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
      title_zh: "無細胞 (Nucleus bNext) 與哺乳類 (Asimov L1) 完整轉錄單元",
      title_en: "Cell-Free (Nucleus bNext) & Mammalian (Asimov L1) TUs",
      text_zh: "Nucleus bNext 完整轉錄單元可直接投入 TX-TL 無細胞反應於數小時內測得結果；Asimov L1 陽性對照則已組裝完整真核啟動子、5'UTR、螢光 CDS 與 polyA，可直接轉染 HEK293/CHO 細胞。",
      text_en: "Nucleus bNext TUs run directly in TX-TL cell-free extracts within hours; Asimov L1 controls are complete mammalian TUs ready for HEK293/CHO transfection.",
      toggles: [{ zh: "完整 TU 示意", en: "Complete TU View" }],
      renderSvg: (s, lang) => buildCloningSVG("mammalian_asimov", 0, lang),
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

    const dropout = p.dropout || "MCS / Cloning Site";
    const dropCol = dropout.includes("GFP") ? "#10b981" : (dropout.includes("LacZ") ? "#3b82f6" : (dropout.includes("RFP") ? "#ef4444" : "#8b5cf6"));
    const oriLabel = p.origin || (p.backbone && p.backbone.includes("pSB1") ? "pMB1 (High)" : "OriV");
    const resLabel = p.resistance || "AntibioticR";
    const enz = p.asmSite || p.cutEnzyme || "BsaI";
    const fs5 = p.asm5 || p.oh5 || "5' FS";
    const fs3 = p.asm3 || p.oh3 || "3' FS";
    const sizeText = p.seqLen ? `${p.seqLen} bp` : (p.copyNumber || "Circular");

    const [sx5, sy5] = polar(312, r + 14);
    const [sx3, sy3] = polar(48, r + 14);

    return `
      <div class="plasmid-map-box">
        <svg class="plasmid-svg" viewBox="0 0 420 262" xmlns="http://www.w3.org/2000/svg">
          <rect x="4" y="4" width="412" height="254" rx="12" fill="var(--svg-bg)" stroke="var(--border)" />
          <!-- Backbone Circle -->
          <circle cx="${cx}" cy="${cy}" r="${r}" fill="none" stroke="var(--svg-dna)" stroke-width="5" opacity="0.45" />

          <!-- Dropout / Cloning Cassette (top arc: 318° to 42°) -->
          <path d="${arcPath(318, 42, r)}" fill="none" stroke="${dropCol}" stroke-width="13" stroke-linecap="round" />
          <text x="${cx}" y="28" fill="${dropCol}" font-size="11.5" font-weight="700" text-anchor="middle">${dropout}</text>

          <!-- 5' and 3' Type IIS / Cloning Cut Sites -->
          <circle cx="${polar(314)[0].toFixed(1)}" cy="${polar(314)[1].toFixed(1)}" r="4.5" fill="#f59e0b" />
          <text x="${(sx5 - 6).toFixed(1)}" y="${sy5.toFixed(1)}" fill="#d97706" font-size="10" font-weight="700" text-anchor="end">✂ ${enz} (${fs5})</text>
          <circle cx="${polar(46)[0].toFixed(1)}" cy="${polar(46)[1].toFixed(1)}" r="4.5" fill="#f59e0b" />
          <text x="${(sx3 + 6).toFixed(1)}" y="${sy3.toFixed(1)}" fill="#d97706" font-size="10" font-weight="700" text-anchor="start">✂ ${enz} (${fs3})</text>

          <!-- Resistance Marker (right-bottom arc: 102° to 165°) -->
          <path d="${arcPath(102, 165, r)}" fill="none" stroke="#ec4899" stroke-width="12" stroke-linecap="round" />
          <text x="320" y="232" fill="#ec4899" font-size="10.5" font-weight="700" text-anchor="middle">${resLabel.slice(0, 22)}</text>

          <!-- Replication Origin (left-bottom arc: 198° to 260°) -->
          <path d="${arcPath(198, 260, r)}" fill="none" stroke="#0ea5e9" stroke-width="12" stroke-linecap="round" />
          <text x="102" y="232" fill="#0ea5e9" font-size="10.5" font-weight="700" text-anchor="middle">${oriLabel.slice(0, 22)}</text>

          <!-- Center Title -->
          <text x="${cx}" y="${cy - 6}" fill="var(--text)" font-size="12" font-weight="700" text-anchor="middle">${p.name.slice(0, 20)}</text>
          <text x="${cx}" y="${cy + 12}" fill="var(--text-subtle)" font-size="11" text-anchor="middle">${sizeText}</text>
          <text x="${cx}" y="${cy + 28}" fill="var(--primary)" font-size="10" font-weight="600" text-anchor="middle">${p.id}</text>
        </svg>
        <div class="plasmid-map-legend">
          <div><span class="pm-dot" style="background:${dropCol}"></span><strong>${zh ? "選殖/篩選區" : "Cloning/Dropout"}:</strong> ${dropout}</div>
          <div><span class="pm-dot" style="background:#f59e0b"></span><strong>${zh ? "限制酶與黏性末端" : "Cut Enzyme & Overhangs"}:</strong> ${enz} (5' <code>${fs5}</code> ··· 3' <code>${fs3}</code>)</div>
          <div><span class="pm-dot" style="background:#ec4899"></span><strong>${zh ? "抗藥性篩選" : "Resistance"}:</strong> ${resLabel}</div>
          <div><span class="pm-dot" style="background:#0ea5e9"></span><strong>${zh ? "複製起點 / 拷貝數" : "Origin / Copy #"}:</strong> ${oriLabel} ${p.copyNumber ? `(${p.copyNumber})` : ""}</div>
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
})();
