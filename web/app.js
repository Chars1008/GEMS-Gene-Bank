(function () {
  const DATA = window.IGEM_KIT_DATA;
  const SPOTLIGHTS = window.IGEM_SPOTLIGHTS || {};
  if (!DATA) {
    document.getElementById("mainContent").innerHTML =
      "<p style='padding:24px;color:red'>Failed to load kit data (data/kit_data.js).</p>";
    return;
  }

  const PARTS_BY_ID = {};
  DATA.parts.forEach((p) => (PARTS_BY_ID[p.id] = p));

  const CAT_BY_ID = {};
  const SUB_BY_ID = {};
  DATA.categories.forEach((c) => {
    CAT_BY_ID[c.id] = c;
    c.subcategories.forEach((s) => {
      SUB_BY_ID[s.id] = { ...s, catId: c.id, catColor: c.color };
    });
  });

  const APP_CATS = DATA.appCategories || [];
  const APP_CAT_BY_ID = {};
  const APP_SUB_BY_ID = {};
  APP_CATS.forEach((ac) => {
    APP_CAT_BY_ID[ac.id] = ac;
    ac.subcategories.forEach((s) => {
      APP_SUB_BY_ID[s.id] = { ...s, appCatId: ac.id, appCatColor: ac.color };
    });
  });

  const HOST_GROUPS = [
    { id: "all", zh: "全部底盤", en: "All Chassis" },
    { id: "ecoli", zh: "E. coli", en: "E. coli" },
    { id: "yeast", zh: "酵母 (Yeast)", en: "Yeast" },
    { id: "bsub", zh: "枯草桿菌 (B. subtilis)", en: "B. subtilis" },
    { id: "mammalian", zh: "哺乳類細胞", en: "Mammalian" },
    { id: "plant", zh: "植物 / 農桿菌", en: "Plants" },
    { id: "cellfree", zh: "無細胞 (Cell-Free)", en: "Cell-Free" },
  ];

  const RESISTANCE_COLORS = {
    chloramphenicol: "#10b981",
    ampicillin: "#3b82f6",
    kanamycin: "#f59e0b",
    spectinomycin: "#ec4899",
    tetracycline: "#8b5cf6",
    gentamicin: "#06b6d4",
  };

  const UI = {
    zh: {
      brandTitle: "GEMS Gene Bank",
      brandSub: "合成生物學元件與基因資料庫",
      searchPlaceholder: "搜尋元件編號 (BBa_...)、名稱、誘導劑、波長、bNext、孔位...",
      kitLabel: "來源：",
      allYears: "全部",
      sidebarLabel: "導覽與分類順序",
      sidebarAppLabel: "依應用場景導覽（10 大應用）",
      navModeType: "🧩 依元件性質",
      navModeApp: "🧭 依應用分類",
      sidebarNote: "整合 iGEM 2022–2026 Kits、SubtiToolKit、GEMS-Taiwan (2022–2026) 獨特元件與學術文獻。",
      overviewNav: "總覽與分類導引",
      appOverviewNav: "應用總覽導引",
      plateNav: "Plate Map 互動盤位圖",
      platesUnit: "盤",
      partsUnit: "個元件",
      catPrefix: "第",
      catSuffix: "類",
      appPrefix: "應用",
      heroBtnStart: "從 1. 模組化選殖系統開始瀏覽 →",
      heroBtnApp: "🧭 切換至「依應用分類」瀏覽（10 大應用）",
      heroBtnPlate: "🗺 直接檢視 Plate Map 盤位圖",
      appHeroTitle: "依應用場景導覽（10 大應用 × 34 子類）",
      appHeroDesc: "從「你想達成的實驗與工程目標」出發，將全部 1,100 個元件重新對應至 DNA 組裝、分生試劑自製、蛋白表現與純化、生物感測與光遺傳、訊號輸出、CRISPR 編輯、塑膠降解、農業生技、生物安全與代謝/無細胞平台，同時保留原本依分子性質的分類檢視。",
      appHeroBtnStart: "從 1. DNA 組裝與選殖建構開始 →",
      appHeroBtnType: "🧩 切換回「依元件性質」分類",
      appUseCaseLabel: "適用場景：",
      hostFilterLabel: "目標底盤篩選：",
      crossToggleLabel: (n) => `+ 含跨應用關聯元件 (+${n})`,
      crossBadge: "跨應用關聯",
      emptySwitchAll: (n) => `切換至「全部來源」查看此類全部 ${n} 個元件`,
      colorApp: "依 10 大應用場景著色",
      heroDesc: "依合成生物學設計邏輯分為八大類別：模組化選殖系統、同宿主基礎調控元件、獨立報導基因主頁與五大子類、細分分子生物工具與塑膠降解酵素、CRISPR、群體感應 (QS)、依誘導物分類之條件式誘導系統，以及完整互動 Plate Map。",
      allSubTab: "全部 / 主頁",
      showingParts: (n) => `顯示 <strong>${n}</strong> 個元件（點擊任一卡片檢視詳細文獻參數、關聯搭配元件與盤位）`,
      noParts: "目前選擇的 Kit 在此子分類下無元件，請切換右上角 Kit 標籤（如 SubtiToolKit 或 全部 Kit）。",
      searchTitle: (q) => `🔍 搜尋結果：「${q}」`,
      searchSummary: (kit, n) => `在 ${kit} 中共找到 <strong>${n}</strong> 個符合的元件。`,
      extRefBadge: "非本套件文獻基準",
      plateTitle: "🗺 互動式 Plate Map 盤位圖 (384-Well)",
      plateDesc: "滑鼠懸停於孔位預覽元件編號、名稱與抗性；點擊孔位開啟完整介紹、文獻參數與相關搭配元件。",
      lblPlateYear: "選擇 Kit：",
      lblPlateName: "盤號：",
      lblColorBy: "著色模式：",
      colorCat: "依 8 大分類著色",
      colorRes: "依抗藥性標記 (Resistance)",
      colorSwatch: "依報導蛋白顯色",
      modalDesc: "元件介紹與生物學特性",
      modalUsage: "實驗使用條件與組裝建議",
      modalSpecs: "技術規格與參數",
      modalRelated: "套件中相關 / 需搭配使用之元件（點擊跳轉）",
      modalLocs: "各 Kit 盤位對照（點擊於 Plate Map 標示位置）",
      modalRefs: "學術文獻與外部資源",
      modalExtBtn: "↗ 前往 iGEM Registry / FreeGenes 官方頁面",
      themeDark: "🌙 深色",
      themeLight: "☀️ 淺色",
      langBtn: "EN",
      statYearLbl: (y) => (y === "all" ? "全庫不重複元件" : y === "STK" ? "SubtiToolKit" : y === "GEMS" ? "GEMS-Taiwan" : `iGEM ${y} Kit`),
      statTotalLbl: "GEMS Gene Bank 總計",
    },
    en: {
      brandTitle: "GEMS Gene Bank",
      brandSub: "Interactive Synthetic Biology Gene & Parts Bank",
      searchPlaceholder: "Search Part ID (BBa_...), name, inducer, wavelength, bNext, well...",
      kitLabel: "Source:",
      allYears: "All",
      sidebarLabel: "Navigation & Categories",
      sidebarAppLabel: "Browse by Application (10 Domains)",
      navModeType: "🧩 By Part Type",
      navModeApp: "🧭 By Application",
      sidebarNote: "Integrated iGEM 2022–2026 Kits, SubtiToolKit, GEMS-Taiwan (2022–2026) & literature.",
      overviewNav: "Overview & Guide",
      appOverviewNav: "Applications Overview",
      plateNav: "Interactive Plate Map",
      platesUnit: "plates",
      partsUnit: "parts",
      catPrefix: "Cat.",
      catSuffix: "",
      appPrefix: "App",
      heroBtnStart: "Start with 1. Modular Cloning Systems →",
      heroBtnApp: "🧭 Browse by Application (10 Domains)",
      heroBtnPlate: "🗺 Jump to Interactive Plate Map",
      appHeroTitle: "Browse by Application (10 Domains × 34 Subcategories)",
      appHeroDesc: "Organized around what you want to build—DNA assembly, DIY lab enzymes, protein production & purification, biosensing & optogenetics, readout & calibration, CRISPR editing, plastic degradation, agri-biotech & biocontrol, biosafety/biofilms, and metabolic/cell-free platforms—while preserving the original part-type taxonomy.",
      appHeroBtnStart: "Start with 1. DNA Assembly & Cloning →",
      appHeroBtnType: "🧩 Switch to Part-Type View",
      appUseCaseLabel: "Use Case:",
      hostFilterLabel: "Target Chassis:",
      crossToggleLabel: (n) => `+ Include Cross-Cutting Parts (+${n})`,
      crossBadge: "Cross-App",
      emptySwitchAll: (n) => `Switch to "All Sources" to view all ${n} parts in this domain`,
      colorApp: "Application Domain (10 Groups)",
      heroDesc: "Structured into 8 categories: Modular Cloning Systems, Same-Host Regulatory Parts, Reporters (with dedicated comparison home page), Sub-classified Molecular & Plastic-Degrading Enzymes, CRISPR-Cas, Quorum Sensing, Inducer-Specific Inducible Systems, and interactive Plate Maps.",
      allSubTab: "Overview / All",
      showingParts: (n) => `Showing <strong>${n}</strong> parts (click any card for literature specs, companion parts & plate locations)`,
      noParts: "No parts in the currently selected Kit for this subcategory. Switch the Kit selector at top-right (e.g. SubtiToolKit or All Kits).",
      searchTitle: (q) => `🔍 Search Results: "${q}"`,
      searchSummary: (kit, n) => `Found <strong>${n}</strong> matching parts in ${kit}.`,
      extRefBadge: "External Lit. Ref",
      plateTitle: "🗺 Interactive 384-Well Plate Map",
      plateDesc: "Hover over any well to preview Part ID, name, and resistance; click to open full details and companion parts.",
      lblPlateYear: "Select Kit:",
      lblPlateName: "Plate:",
      lblColorBy: "Color By:",
      colorCat: "Category (8 Groups)",
      colorRes: "Antibiotic Resistance",
      colorSwatch: "Reporter Color Swatch",
      modalDesc: "Biological Description & Mechanism",
      modalUsage: "Experimental Conditions & Assembly Notes",
      modalSpecs: "Technical Specifications",
      modalRelated: "Related / Companion Parts in Kit (Click to Jump)",
      modalLocs: "Plate & Well Locations by Kit (Click to Highlight)",
      modalRefs: "Academic Literature & External Links",
      modalExtBtn: "↗ Open on iGEM Registry / FreeGenes",
      themeDark: "🌙 Dark",
      themeLight: "☀️ Light",
      langBtn: "中文",
      statYearLbl: (y) => (y === "all" ? "All Sources Unique" : y === "STK" ? "SubtiToolKit" : y === "GEMS" ? "GEMS-Taiwan" : `iGEM ${y} Kit`),
      statTotalLbl: "GEMS Gene Bank Total",
    },
  };

  // State
  const state = {
    lang: localStorage.getItem("igem_lang") || "zh",
    dark: localStorage.getItem("igem_dark") === "1",
    navMode: localStorage.getItem("igem_navmode") || "type", // 'type' | 'app'
    source: "igem", // 'igem' | 'stk' | 'gems' | 'all'
    igemYear: "2026", // '2026' | '2025' | '2024' | '2022' | 'all'
    gemsYear: "all",  // '2026' | '2025' | '2024' | '2023' | '2022' | 'all'
    view: localStorage.getItem("igem_navmode") === "app" ? "app_overview" : "overview",
    subcat: "all",
    appHost: "all",
    includeCrossApp: false,
    cloningRole: "all",
    search: "",
    plateYear: "2026",
    plateName: "",
    plateColorBy: "category",
    plateCatFilter: "all",
    highlightWell: null,
    spotlightState: {},
    compTab: { promoters: "ecoli_anderson", rbs: "ecoli_bcd", terminators: "ecoli_term", secretion: "yeast_sec" },
  };

  const mainEl = document.getElementById("mainContent");
  const navEl = document.getElementById("sidebarNav");
  const statsEl = document.getElementById("sidebarStats");
  const searchInput = document.getElementById("globalSearch");
  const clearSearchBtn = document.getElementById("clearSearch");
  const modalEl = document.getElementById("partModal");
  const tooltipEl = document.getElementById("plateTooltip");
  const sidebarEl = document.getElementById("sidebar");
  const themeBtn = document.getElementById("themeToggle");
  const langBtn = document.getElementById("langToggle");

  function t() { return UI[state.lang]; }
  function L(obj, key) { return obj[`${key}_${state.lang}`] ?? obj[`${key}_zh`] ?? ""; }
  function esc(str) {
    return String(str ?? "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
  }

  function applyThemeAndLangStatic() {
    document.body.classList.toggle("dark", state.dark);
    const ui = t();
    document.getElementById("brandTitle").textContent = ui.brandTitle;
    document.getElementById("brandSub").textContent = ui.brandSub;
    searchInput.placeholder = ui.searchPlaceholder;
    document.getElementById("sourceAllBtn").textContent = ui.allYears;
    const kl = document.getElementById("kitSwitcherLbl");
    if (kl) kl.textContent = ui.kitLabel;
    document.getElementById("sidebarLabel").textContent = state.navMode === "app" ? ui.sidebarAppLabel : ui.sidebarLabel;
    const typeBtn = document.getElementById("navModeTypeBtn");
    const appBtn = document.getElementById("navModeAppBtn");
    if (typeBtn) {
      typeBtn.textContent = ui.navModeType;
      typeBtn.classList.toggle("active", state.navMode === "type");
      typeBtn.setAttribute("aria-selected", String(state.navMode === "type"));
    }
    if (appBtn) {
      appBtn.textContent = ui.navModeApp;
      appBtn.classList.toggle("active", state.navMode === "app");
      appBtn.setAttribute("aria-selected", String(state.navMode === "app"));
    }
    document.getElementById("sidebarNote").textContent = ui.sidebarNote;
    themeBtn.textContent = state.dark ? ui.themeLight : ui.themeDark;
    langBtn.textContent = ui.langBtn;
  }

  function renderSubYearBar() {
    const bar = document.getElementById("subYearBar");
    if (!bar) return;
    const zh = state.lang === "zh";
    if (state.source === "igem") {
      bar.classList.remove("hidden");
      const opts = [
        { v: "2026", l: "2026" },
        { v: "2025", l: "2025" },
        { v: "2024", l: "2024" },
        { v: "2022", l: "2022" },
        { v: "all",  l: zh ? "全部年份" : "All Years" },
      ];
      bar.innerHTML = `
        <span class="sub-year-lbl">${zh ? "iGEM Distribution Kit 年份：" : "iGEM Distribution Kit Year:"}</span>
        <div class="sub-year-pills">
          ${opts.map((o) => `<button class="sub-yr-btn ${state.igemYear === o.v ? "active" : ""}" data-subyr="${o.v}">${esc(o.l)}</button>`).join("")}
        </div>
      `;
      bar.querySelectorAll("[data-subyr]").forEach((btn) => {
        btn.onclick = () => {
          state.igemYear = btn.dataset.subyr;
          if (state.igemYear !== "all") state.plateYear = state.igemYear;
          state.highlightWell = null;
          render();
        };
      });
    } else if (state.source === "gems") {
      bar.classList.remove("hidden");
      const opts = [
        { v: "2026", l: zh ? "2026 (ReLEAF)" : "2026 (ReLEAF)" },
        { v: "2025", l: zh ? "2025 (紡織/PET)" : "2025 (Textile/PET)" },
        { v: "2024", l: zh ? "2024 (病媒蚊)" : "2024 (Mosquito)" },
        { v: "2023", l: zh ? "2023 (QS/生物膜)" : "2023 (QS/Biofilm)" },
        { v: "2022", l: zh ? "2022 (殺傷開關)" : "2022 (Kill-Switch)" },
        { v: "all",  l: zh ? "全部年份" : "All Years" },
      ];
      bar.innerHTML = `
        <span class="sub-year-lbl">${zh ? "GEMS-Taiwan 參賽年份：" : "GEMS-Taiwan Year:"}</span>
        <div class="sub-year-pills">
          ${opts.map((o) => `<button class="sub-yr-btn ${state.gemsYear === o.v ? "active" : ""}" data-gemsyr="${o.v}">${esc(o.l)}</button>`).join("")}
        </div>
      `;
      bar.querySelectorAll("[data-gemsyr]").forEach((btn) => {
        btn.onclick = () => {
          state.gemsYear = btn.dataset.gemsyr;
          render();
        };
      });
    } else {
      bar.classList.add("hidden");
      bar.innerHTML = "";
    }
  }

  function getActiveSourceLabel() {
    const zh = state.lang === "zh";
    if (state.source === "all") return zh ? "全庫 (iGEM + STK + GEMS)" : "All Sources";
    if (state.source === "stk") return "SubtiToolKit";
    if (state.source === "gems") return state.gemsYear === "all" ? "GEMS-Taiwan (2022–2026)" : `GEMS-Taiwan ${state.gemsYear}`;
    return state.igemYear === "all" ? "iGEM Distribution Kit (2022–2026)" : `iGEM ${state.igemYear} Distribution Kit`;
  }

  function getFilteredParts() {
    if (state.source === "all") return DATA.parts;
    if (state.source === "stk") return DATA.parts.filter((p) => p.years.includes("STK"));
    if (state.source === "gems") {
      if (state.gemsYear === "all") return DATA.parts.filter((p) => p.years.some((y) => y.startsWith("GEMS_")));
      return DATA.parts.filter((p) => p.years.includes(`GEMS_${state.gemsYear}`));
    }
    // source === 'igem'
    if (state.igemYear === "all") return DATA.parts.filter((p) => p.years.some((y) => ["2026", "2025", "2024", "2022"].includes(y)));
    return DATA.parts.filter((p) => p.years.includes(state.igemYear));
  }

  function matchesSearch(p, q) {
    if (!q) return true;
    const ql = q.toLowerCase();
    if (p.id.toLowerCase().includes(ql) || p.name.toLowerCase().includes(ql)) return true;
    if ((p.collection || "").toLowerCase().includes(ql)) return true;
    if ((p.summaryZh || "").toLowerCase().includes(ql) || (p.summaryEn || "").toLowerCase().includes(ql)) return true;
    if ((p.hostZh || "").toLowerCase().includes(ql) || (p.hostEn || "").toLowerCase().includes(ql)) return true;
    const ac = APP_CAT_BY_ID[p.appCategory];
    const asub = APP_SUB_BY_ID[p.appSubcategory];
    if (ac && ((ac.title_zh || "").toLowerCase().includes(ql) || (ac.title_en || "").toLowerCase().includes(ql))) return true;
    if (asub && ((asub.title_zh || "").toLowerCase().includes(ql) || (asub.title_en || "").toLowerCase().includes(ql))) return true;
    const sp = state.lang === "zh" ? p.specsZh : p.specsEn;
    if (sp && Object.values(sp).some((v) => String(v).toLowerCase().includes(ql))) return true;
    if (p.locations && p.locations.some((l) => l.well.toLowerCase() === ql)) return true;
    if (p.needsDetail && (ql.includes("待補充") || ql === "tbd" || ql.includes("pending"))) return true;
    return false;
  }

  // ---------- Scientific Taxa Auto-Italicizer (ICN / ICNP Standard) ----------
  const TAXA_RE = /\b(Escherichia coli|Bacillus subtilis|Bacillus halodurans|Bacillus thuringiensis|Saccharomyces cerevisiae|Pichia pastoris|Komagataella phaffii|Pseudomonas aeruginosa|Pseudomonas putida|Ideonella sakaiensis|Thermobifida fusca|Streptococcus pyogenes|Leptotrichia wadei|Agrobacterium tumefaciens|Vibrio fischeri|Photinus pyralis|Photorhabdus luminescens|Renilla reniformis|Gaussia princeps|Aequorea victoria|Acropora fragilis|Acropora millepora|Anemonia sulcata|Anemonia majano|Stylophora pistillata|Arabidopsis thaliana|Nicotiana benthamiana|Aspergillus niger|Bradyrhizobium japonicum|Cellulomonas fimi|Clostridium thermocellum|Drosophila melanogaster|Echinophyllia echinata|Entacmaea quadricolor|Geobacillus stearothermophilus|Montipora efflorescens|Montipora millepora|Pyrococcus furiosus|Pyrococcus woesei|Rhizobium leguminosarum|Thermococcus kodakarensis|Thermococcus litoralis|Thermus aquaticus|Thermus thermophilus|[EBSKPACLNTVWIGMRH]\.\s+(?:coli|subtilis|amyloliquefaciens|cereus|japonicum|megaterium|cerevisiae|aureus|coelicolor|pyogenes|pastoris|aeruginosa|fluorescens|putida|phaffii|naganishii|tumefaciens|glutamicum|cruciata|fermentati|lactis|wadei|benthamiana|fusca|kodakarensis|litoralis|thermophilus|cholerae|fischeri|vulnificus|ciferrii|sakaiensis|thaliana|victoria|reniformis|princeps|pyralis|furiosus|aquaticus|sapiens|stearothermophilus)|Agrobacterium|Arabidopsis|Pichia|Pseudomonas|Bacillus|Escherichia|Drosophila|Aspergillus|Kluyveromyces|Lactococcus|Pyrococcus|Staphylococcus|Sulfolobus|Thermococcus|Cupriavidus|Renilla|Gaussia)\b/g;

  function italicizeTaxaInDOM(rootEl) {
    if (!rootEl) return;
    const SKIP_TAGS = new Set(["CODE", "PRE", "SCRIPT", "STYLE", "INPUT", "TEXTAREA", "SELECT", "OPTION", "EM", "I", "SVG"]);
    const walker = document.createTreeWalker(rootEl, NodeFilter.SHOW_TEXT, {
      acceptNode(node) {
        if (!node.nodeValue || !TAXA_RE.test(node.nodeValue)) return NodeFilter.FILTER_REJECT;
        TAXA_RE.lastIndex = 0;
        let cur = node.parentNode;
        while (cur && cur !== rootEl) {
          if (SKIP_TAGS.has(cur.tagName)) return NodeFilter.FILTER_REJECT;
          cur = cur.parentNode;
        }
        return NodeFilter.FILTER_ACCEPT;
      },
    });
    const targets = [];
    let n;
    while ((n = walker.nextNode())) targets.push(n);
    targets.forEach((textNode) => {
      const text = textNode.nodeValue;
      TAXA_RE.lastIndex = 0;
      const frag = document.createDocumentFragment();
      let lastIdx = 0;
      let m;
      while ((m = TAXA_RE.exec(text)) !== null) {
        if (m.index > lastIdx) frag.appendChild(document.createTextNode(text.slice(lastIdx, m.index)));
        const em = document.createElement("em");
        em.className = "taxon";
        em.textContent = m[0];
        frag.appendChild(em);
        lastIdx = m.index + m[0].length;
      }
      if (lastIdx < text.length) frag.appendChild(document.createTextNode(text.slice(lastIdx)));
      if (textNode.parentNode) textNode.parentNode.replaceChild(frag, textNode);
    });
  }

  function getResColor(res) {
    const r = (res || "").toLowerCase();
    for (const [k, col] of Object.entries(RESISTANCE_COLORS)) if (r.includes(k)) return col;
    return "#64748b";
  }

  // ---------- Sidebar ----------
  function renderSidebar() {
    const ui = t();
    const parts = getFilteredParts();
    const isApp = state.navMode === "app";
    const counts = {};
    parts.forEach((p) => {
      const k = isApp ? p.appCategory : p.category;
      counts[k] = (counts[k] || 0) + 1;
    });

    const ovView = isApp ? "app_overview" : "overview";
    const ovLabel = isApp ? ui.appOverviewNav : ui.overviewNav;
    let html = `
      <button class="nav-item ${state.view === ovView ? "active" : ""}" data-view="${ovView}">
        <span class="nav-num" style="background:${isApp ? "#0f766e" : "#334155"}">${isApp ? "🧭" : "🏠"}</span>
        <span class="nav-label">${esc(ovLabel)}</span>
        <span class="nav-count">${parts.length}</span>
      </button>
      <div class="nav-divider"></div>
    `;

    if (isApp) {
      APP_CATS.forEach((ac) => {
        html += `
          <button class="nav-item ${state.view === ac.id ? "active" : ""}" data-view="${ac.id}">
            <span class="nav-num" style="background:${ac.color}">${ac.num}</span>
            <span class="nav-label">${ac.icon} ${esc(L(ac, "title"))}</span>
            <span class="nav-count">${counts[ac.id] || 0}</span>
          </button>
        `;
      });
    } else {
      DATA.categories.forEach((cat) => {
        html += `
          <button class="nav-item ${state.view === cat.id ? "active" : ""}" data-view="${cat.id}">
            <span class="nav-num" style="background:${cat.color}">${cat.num}</span>
            <span class="nav-label">${esc(L(cat, "title"))}</span>
            <span class="nav-count">${counts[cat.id] || 0}</span>
          </button>
        `;
      });
    }

    const plateYr = state.source === "stk" ? "STK" : (state.source === "igem" && state.igemYear !== "all" ? state.igemYear : state.plateYear);
    const plateCount = Object.keys(DATA.plates[plateYr] || {}).length;
    html += `
      <div class="nav-divider"></div>
      <button class="nav-item ${state.view === "platemap" ? "active" : ""}" data-view="platemap">
        <span class="nav-num" style="background:#0f766e">🗺</span>
        <span class="nav-label">${esc(ui.plateNav)}</span>
        <span class="nav-count">${plateCount} ${ui.platesUnit}</span>
      </button>
    `;

    navEl.innerHTML = html;
    statsEl.innerHTML = `
      <div class="stat-mini-box"><div class="stat-mini-val">${parts.length}</div><div class="stat-mini-lbl">${esc(getActiveSourceLabel().slice(0, 18))}</div></div>
      <div class="stat-mini-box"><div class="stat-mini-val">${DATA.meta.totalUniqueParts}</div><div class="stat-mini-lbl">${esc(ui.statTotalLbl)}</div></div>
    `;

    navEl.querySelectorAll(".nav-item").forEach((btn) => {
      btn.onclick = () => {
        state.view = btn.dataset.view;
        state.subcat = "all";
        state.appHost = "all";
        state.includeCrossApp = false;
        state.cloningRole = "all";
        state.highlightWell = null;
        if (state.view === "platemap") {
          if (state.source === "stk") state.plateYear = "STK";
          else if (state.source === "igem" && state.igemYear !== "all") state.plateYear = state.igemYear;
        }
        sidebarEl.classList.remove("open");
        render();
        window.scrollTo({ top: 0, behavior: "smooth" });
      };
    });
  }

  // ---------- Overview ----------
  function renderOverview() {
    const ui = t();
    const parts = getFilteredParts();
    const counts = {};
    const subCounts = {};
    parts.forEach((p) => {
      counts[p.category] = (counts[p.category] || 0) + 1;
      subCounts[p.subcategory] = (subCounts[p.subcategory] || 0) + 1;
    });

    const yrTitle = `GEMS Gene Bank · ${getActiveSourceLabel()}`;

    let html = `
      <section class="hero-banner">
        <h1>${esc(yrTitle)}</h1>
        <p>${esc(ui.heroDesc)}</p>
        <div class="hero-actions">
          <button class="btn-primary" id="heroStartBtn">${esc(ui.heroBtnStart)}</button>
          <button class="btn-app-highlight" id="heroAppBtn">${esc(ui.heroBtnApp)}</button>
          <button class="btn-outline-light" id="heroPlateBtn">${esc(ui.heroBtnPlate)}</button>
        </div>
      </section>
      <div class="overview-grid">
    `;

    DATA.categories.forEach((cat) => {
      const subs = cat.subcategories.slice(0, 6)
        .map((s) => `<span class="sub-tag">${esc(L(s, "title").split("(")[0].trim())} (${subCounts[s.id] || 0})</span>`)
        .join("");
      const more = cat.subcategories.length > 6 ? `<span class="sub-tag">+${cat.subcategories.length - 6}</span>` : "";
      html += `
        <article class="cat-overview-card" data-goto="${cat.id}">
          <div class="cat-card-top">
            <span class="cat-pill-num" style="background:${cat.color}">${ui.catPrefix} ${cat.num} ${ui.catSuffix}</span>
            <span class="cat-card-count">${counts[cat.id] || 0} ${ui.partsUnit}</span>
          </div>
          <h3>${esc(L(cat, "title"))}</h3>
          <p>${esc(L(cat, "overview"))}</p>
          <div class="sub-tags">${subs}${more}</div>
        </article>
      `;
    });

    html += `
        <article class="cat-overview-card" data-goto="platemap" style="border-style:dashed">
          <div class="cat-card-top">
            <span class="cat-pill-num" style="background:#0f766e">Plate Map</span>
            <span class="cat-card-count">384-Well</span>
          </div>
          <h3>🗺 ${esc(ui.plateNav)}</h3>
          <p>${esc(ui.plateDesc)}</p>
          <div class="sub-tags"><span class="sub-tag">A1–P24</span><span class="sub-tag">2026 / 2025 / 2024 / 2022</span></div>
        </article>
      </div>
    `;

    mainEl.innerHTML = html;
    document.getElementById("heroStartBtn").onclick = () => { state.view = "cloning"; state.subcat = "all"; render(); };
    document.getElementById("heroAppBtn").onclick = () => { switchNavMode("app"); };
    document.getElementById("heroPlateBtn").onclick = () => { state.view = "platemap"; render(); };
    mainEl.querySelectorAll("[data-goto]").forEach((el) => {
      el.onclick = () => { state.view = el.dataset.goto; state.subcat = "all"; render(); window.scrollTo({ top: 0, behavior: "smooth" }); };
    });
  }

  // ---------- Application-Oriented Overview ----------
  function switchNavMode(mode, targetView, targetSub) {
    state.navMode = mode;
    localStorage.setItem("igem_navmode", mode);
    state.subcat = targetSub || "all";
    state.appHost = "all";
    state.includeCrossApp = false;
    state.cloningRole = "all";
    state.search = "";
    searchInput.value = "";
    clearSearchBtn.classList.add("hidden");
    if (targetView) {
      state.view = targetView;
    } else {
      state.view = mode === "app" ? "app_overview" : "overview";
    }
    render();
    window.scrollTo({ top: 0, behavior: "smooth" });
  }

  function renderAppOverview() {
    const ui = t();
    const parts = getFilteredParts();
    const counts = {};
    const subCounts = {};
    const allSourceCounts = {};
    DATA.parts.forEach((p) => {
      allSourceCounts[p.appCategory] = (allSourceCounts[p.appCategory] || 0) + 1;
    });
    parts.forEach((p) => {
      counts[p.appCategory] = (counts[p.appCategory] || 0) + 1;
      subCounts[p.appSubcategory] = (subCounts[p.appSubcategory] || 0) + 1;
    });

    const yrTitle = `${ui.appHeroTitle} · ${getActiveSourceLabel()}`;
    let html = `
      <section class="hero-banner app-hero">
        <h1>🧭 ${esc(yrTitle)}</h1>
        <p>${esc(ui.appHeroDesc)}</p>
        <div class="hero-actions">
          <button class="btn-primary" id="appHeroStartBtn">${esc(ui.appHeroBtnStart)}</button>
          <button class="btn-outline-light" id="appHeroTypeBtn">${esc(ui.appHeroBtnType)}</button>
          <button class="btn-outline-light" id="appHeroPlateBtn">${esc(ui.heroBtnPlate)}</button>
        </div>
      </section>
      <div class="overview-grid">
    `;

    APP_CATS.forEach((ac) => {
      const cnt = counts[ac.id] || 0;
      const totCnt = allSourceCounts[ac.id] || 0;
      const countText = cnt === totCnt || state.source === "all"
        ? `${cnt} ${ui.partsUnit}`
        : `${cnt} / ${totCnt} ${ui.partsUnit}`;
      const subs = ac.subcategories.map((s) => `
        <span class="sub-tag clickable" data-goto-app="${ac.id}" data-goto-sub="${s.id}">
          ${esc(L(s, "title").split("(")[0].trim())} (${subCounts[s.id] || 0})
        </span>
      `).join("");
      html += `
        <article class="cat-overview-card" data-goto-app="${ac.id}">
          <div class="cat-card-top">
            <span class="cat-pill-num" style="background:${ac.color}">${ac.icon} ${ui.appPrefix} ${ac.num}</span>
            <span class="cat-card-count">${esc(countText)}</span>
          </div>
          <h3>${esc(L(ac, "title"))}</h3>
          <div class="app-usecase-box" style="border-left-color:${ac.color}">
            <strong>${esc(ui.appUseCaseLabel)}</strong>${esc(L(ac, "useCase"))}
          </div>
          <div class="sub-tags">${subs}</div>
        </article>
      `;
    });

    html += `</div>`;
    mainEl.innerHTML = html;

    document.getElementById("appHeroStartBtn").onclick = () => {
      state.view = APP_CATS[0]?.id || "app_dna_assembly";
      state.subcat = "all";
      state.appHost = "all";
      render();
    };
    document.getElementById("appHeroTypeBtn").onclick = () => switchNavMode("type");
    document.getElementById("appHeroPlateBtn").onclick = () => { state.view = "platemap"; render(); };

    mainEl.querySelectorAll("[data-goto-sub]").forEach((el) => {
      el.onclick = (e) => {
        e.stopPropagation();
        state.view = el.dataset.gotoApp;
        state.subcat = el.dataset.gotoSub;
        state.appHost = "all";
        state.includeCrossApp = false;
        render();
        window.scrollTo({ top: 0, behavior: "smooth" });
      };
    });
    mainEl.querySelectorAll("article[data-goto-app]").forEach((el) => {
      el.onclick = () => {
        state.view = el.dataset.gotoApp;
        state.subcat = "all";
        state.appHost = "all";
        state.includeCrossApp = false;
        render();
        window.scrollTo({ top: 0, behavior: "smooth" });
      };
    });
  }

  // ---------- Application Category View ----------
  function renderAppCategoryView(appCatId) {
    const ui = t();
    const ac = APP_CAT_BY_ID[appCatId];
    if (!ac) return renderAppOverview();

    const filteredAll = getFilteredParts();
    const primaryParts = filteredAll.filter((p) => p.appCategory === appCatId);
    const crossParts = filteredAll.filter((p) => p.appCategory !== appCatId && (p.appTags || []).includes(appCatId));
    const allSourceTotal = DATA.parts.filter((p) => p.appCategory === appCatId).length;

    const subCounts = {};
    primaryParts.forEach((p) => (subCounts[p.appSubcategory] = (subCounts[p.appSubcategory] || 0) + 1));

    let baseList = state.subcat === "all"
      ? (state.includeCrossApp ? [...primaryParts, ...crossParts] : primaryParts)
      : primaryParts.filter((p) => p.appSubcategory === state.subcat);

    // Compute host counts on current baseList
    const hostCounts = {};
    baseList.forEach((p) => {
      const hg = p.hostGroup || "ecoli";
      hostCounts[hg] = (hostCounts[hg] || 0) + 1;
    });
    if (state.appHost !== "all" && !hostCounts[state.appHost]) {
      state.appHost = "all";
    }
    const displayed = state.appHost === "all"
      ? baseList
      : baseList.filter((p) => (p.hostGroup || "ecoli") === state.appHost);

    const activeSubObj = state.subcat !== "all" ? APP_SUB_BY_ID[state.subcat] : null;
    const hostPills = HOST_GROUPS
      .filter((h) => h.id === "all" || hostCounts[h.id])
      .map((h) => {
        const cnt = h.id === "all" ? baseList.length : hostCounts[h.id];
        const lbl = state.lang === "zh" ? h.zh : h.en;
        return `<button class="host-filter-pill ${state.appHost === h.id ? "active" : ""}" data-apphost="${h.id}">${esc(lbl)} (${cnt})</button>`;
      }).join("");

    let html = `
      <section class="section-header" style="border-left-color:${ac.color}">
        <h1><span class="cat-pill-num" style="background:${ac.color}">${ac.icon} ${ui.appPrefix} ${ac.num}</span> ${esc(L(ac, "title"))}</h1>
        <div class="section-subtitle">${esc(L(ac, "subtitle"))}</div>
        <p class="section-overview">${esc(L(ac, "overview"))}</p>
        <div class="usecase-callout">🎯 <strong>${esc(ui.appUseCaseLabel)}</strong>${esc(activeSubObj ? L(activeSubObj, "desc") : L(ac, "useCase"))}</div>
      </section>

      <div class="subcat-bar">
        <button class="subcat-pill ${state.subcat === "all" ? "active" : ""}" data-appsub="all">${esc(ui.allSubTab)} (${primaryParts.length})</button>
        ${ac.subcategories.map((s) => `
          <button class="subcat-pill ${state.subcat === s.id ? "active" : ""}" data-appsub="${s.id}">
            ${esc(L(s, "title").split("(")[0].trim())} (${subCounts[s.id] || 0})
          </button>
        `).join("")}
      </div>

      <div class="host-filter-bar">
        <span class="host-filter-lbl">🧫 ${esc(ui.hostFilterLabel)}</span>
        ${hostPills}
        ${state.subcat === "all" && crossParts.length ? `
          <button class="cross-toggle-btn ${state.includeCrossApp ? "active" : ""}" id="crossToggleBtn">
            ${esc(ui.crossToggleLabel(crossParts.length))}
          </button>
        ` : ""}
      </div>
    `;

    // Contextual interactive visualizers inside matching application views
    if (appCatId === "app_dna_assembly" && state.subcat === "all") {
      html += renderMoCloTableHTML();
    } else if (appCatId === "app_readout" && (state.subcat === "all" || state.subcat === "app_read_fp" || state.subcat === "app_read_luc")) {
      html += renderSpectrumHTML(displayed);
    } else if (appCatId === "app_protein_prod" && state.subcat === "app_prot_sec") {
      html += renderComparisonPanel("secretion");
    } else if (appCatId === "app_protein_prod" && state.subcat === "app_prot_tune") {
      html += renderComparisonPanel("promoters");
    }

    let gridHtml = "";
    if (displayed.length) {
      gridHtml = displayed.map((p) => {
        const card = renderPartCard(p);
        if (p.appCategory !== appCatId) {
          return card.replace('<div class="part-meta-row">', `<div class="part-meta-row"><span class="meta-chip cross-tag-chip">🔗 ${esc(ui.crossBadge)}</span>`);
        }
        return card;
      }).join("");
    } else {
      gridHtml = `
        <div class="empty-state-box">
          <p>${esc(ui.noParts)}</p>
          ${state.source !== "all" && allSourceTotal > 0 ? `<button class="empty-switch-btn" id="emptySwitchAllBtn">${esc(ui.emptySwitchAll(allSourceTotal))}</button>` : ""}
        </div>
      `;
    }

    html += `
      <div class="parts-toolbar"><span>${ui.showingParts(displayed.length)}</span></div>
      <div class="parts-grid">${gridHtml}</div>
    `;

    mainEl.innerHTML = html;

    mainEl.querySelectorAll("[data-appsub]").forEach((btn) => {
      btn.onclick = () => {
        state.subcat = btn.dataset.appsub;
        state.appHost = "all";
        renderAppCategoryView(appCatId);
      };
    });
    mainEl.querySelectorAll("[data-apphost]").forEach((btn) => {
      btn.onclick = () => {
        state.appHost = btn.dataset.apphost;
        renderAppCategoryView(appCatId);
      };
    });
    const crossBtn = document.getElementById("crossToggleBtn");
    if (crossBtn) {
      crossBtn.onclick = () => {
        state.includeCrossApp = !state.includeCrossApp;
        renderAppCategoryView(appCatId);
      };
    }
    const emptySwitchBtn = document.getElementById("emptySwitchAllBtn");
    if (emptySwitchBtn) {
      emptySwitchBtn.onclick = () => {
        state.source = "all";
        document.querySelectorAll("#sourceSwitcher .year-btn").forEach((b) => b.classList.toggle("active", b.dataset.source === "all"));
        render();
      };
    }
    mainEl.querySelectorAll("[data-comp-key]").forEach((btn) => {
      btn.onclick = () => {
        state.compTab[btn.dataset.compKey] = btn.dataset.compId;
        renderAppCategoryView(appCatId);
      };
    });
    mainEl.querySelectorAll("[data-jump-sub]").forEach((el) => {
      el.onclick = () => {
        switchNavMode("type", "cloning", el.dataset.jumpSub);
      };
    });
    bindPartOpeners(mainEl);
  }

  // ---------- Interactive Mechanism Spotlight ----------
  function renderSpotlightHTML(subId) {
    const sp = SPOTLIGHTS[subId];
    if (!sp) return "";
    const toggles = sp.toggles || [];
    const curState = Math.min(state.spotlightState[subId] ?? 0, Math.max(0, toggles.length - 1));
    const zh = state.lang === "zh";
    const togglesHtml = toggles.length > 1
      ? `<div class="spotlight-toggles">${toggles.map((tg, i) => `<button class="spot-btn ${i === curState ? "active" : ""}" data-spot-sub="${subId}" data-spot-idx="${i}">${esc(tg[state.lang] || tg.zh)}</button>`).join("")}</div>`
      : "";
    const stepNote = (sp.stepNotes && sp.stepNotes[curState]) ? sp.stepNotes[curState] : null;
    const stepHtml = stepNote ? `
      <div class="spot-step-box">
        <div class="spot-step-head">
          <span class="spot-step-badge">${zh ? `步驟 ${curState + 1} / ${toggles.length}` : `Step ${curState + 1} / ${toggles.length}`}</span>
          <strong>${esc(L(stepNote, "title"))}</strong>
          ${toggles.length >= 3 ? `
            <div class="spot-step-nav">
              <button class="spot-nav-btn" data-spot-sub="${subId}" data-spot-idx="${(curState - 1 + toggles.length) % toggles.length}" title="${zh ? "上一步" : "Previous"}">◀</button>
              <button class="spot-nav-btn" data-spot-sub="${subId}" data-spot-idx="${(curState + 1) % toggles.length}" title="${zh ? "下一步" : "Next"}">▶</button>
            </div>` : ""}
        </div>
        <p>${esc(L(stepNote, "desc"))}</p>
      </div>
    ` : "";
    const tipText = L(sp, "tip");
    const tipHtml = tipText ? `<div class="spot-tip-box"><strong>💡 ${zh ? "設計實戰重點：" : "Lab Design Tip:"}</strong> ${esc(tipText)}</div>` : "";
    return `
      <div class="spotlight-card" id="spotlightCard">
        <div class="spotlight-top">
          <h3>🔬 ${esc(L(sp, "title"))}</h3>
          ${togglesHtml}
        </div>
        <p class="spotlight-text">${esc(L(sp, "text"))}</p>
        <div class="spotlight-svg-wrap">${sp.renderSvg(curState, state.lang)}</div>
        ${stepHtml}
        ${tipHtml}
      </div>
    `;
  }

  // ---------- MoClo / Type IIS Syntax Comparison Table (Category 1 Panel 2!) ----------
  function renderMoCloTableHTML() {
    const zh = state.lang === "zh";
    const rows = [
      {
        sys: "JUMP / Phytobrick (Common Syntax)",
        host: zh ? "E. coli / 植物" : "E. coli / Plants",
        enz: "L0→L1: BsaI · L1→L2: BsmBI",
        prom: "GGAG – TACT",
        rbs: "TACT – AATG",
        cds: "AATG – GCTT",
        term: "GCTT – CGCT",
        drop: "sfGFP / LacZα",
        sub: "jump",
      },
      {
        sys: "Open Yeast Collection (OYC / YTK)",
        host: zh ? "S. cerevisiae / P. pastoris" : "Yeast (Sc / Pp)",
        enz: "L0→L1: BsaI · L1→L2: BsmBI",
        prom: "GGAG – AATG",
        rbs: zh ? "（真核免 RBS）" : "(N/A in yeast)",
        cds: "AATG – GCTT",
        term: "GCTT – CGCT",
        drop: "GFP / RFP / URA3",
        sub: "oyc",
      },
      {
        sys: "E. coli Protein Expression Toolkit",
        host: "E. coli (pDest)",
        enz: "L0→L1: BsaI (AF_lacZ pDest)",
        prom: "GGAG(A) – TACT(B)",
        rbs: "TACT(B) – CCAT(N1) / AATG(C)",
        cds: "CCAT–GTCA–TCCA–AATG–AGGT(D)",
        term: "AGGT(D) / GCTT(E) – CGCT(F)",
        drop: "LacZα",
        sub: "ecoli_toolkit",
      },
      {
        sys: "SubtiToolKit (STK / EcoFlex)",
        host: zh ? "B. subtilis (枯草桿菌)" : "B. subtilis",
        enz: "L0: BpiI · L1: BsaI · L2: BsmBI",
        prom: "AGAG – ACAT (0A)",
        rbs: "ACAT – TATG (0B)",
        cds: "TATG – GACA (0C) / Cx-Cy-Cz",
        term: "GACA – ACGG (0D)",
        drop: "sfGFP / LacZα",
        sub: "stk",
      },
      {
        sys: "Loop Assembly (uLoop)",
        host: zh ? "植物 / 細菌 (遞迴組裝)" : "Plants / Bacteria (Recursive)",
        enz: "Odd: BsaI (4-bp) · Even: SapI (3-bp)",
        prom: "GGAG – TACT",
        rbs: "TACT – AATG",
        cds: "AATG – GCTT",
        term: "GCTT – CGCT (pOdd: ATG/GCA/TAC/CAG/GGT)",
        drop: "RFP / LacZα",
        sub: "loop_plant",
      },
      {
        sys: "Asimov Mammalian MoClo",
        host: zh ? "哺乳動物細胞 (HEK293/CHO)" : "Mammalian Cells",
        enz: "Type IIS (L0 → L1 TU1–4)",
        prom: "GCTT – CAAC",
        rbs: "5'UTR: CAAC – GCAA",
        cds: "Kozak-CDS: GCAA – CCCA",
        term: "3'UTR: CCCA–GAGT · polyA: GAGT–TACA",
        drop: "LacZα",
        sub: "mammalian_asimov",
      },
    ];

    return `
      <div class="viz-panel">
        <h3>📋 ${zh ? "不同 MoClo / Type IIS 規格之限制酶與 Overhang 序列比較表" : "Comparison of MoClo / Type IIS Standards & Overhang Sequences"}</h3>
        <div class="viz-sub">${zh ? "組裝前請務必核對各系統的限制酶與 5' / 3' 黏性末端序列，避免跨系統誤接。點擊任一列可切換至該系統子分頁。" : "Verify restriction enzyme and 5'/3' overhang compatibility before mixing toolkits. Click any row to jump to its tab."}</div>
        <div class="compare-table-wrap">
          <table class="compare-table">
            <thead>
              <tr>
                <th>${zh ? "模組化系統" : "MoClo Standard"}</th>
                <th>${zh ? "適用宿主" : "Host"}</th>
                <th>${zh ? "使用限制酶" : "Enzymes"}</th>
                <th>Promoter</th>
                <th>RBS / 5'UTR</th>
                <th>CDS / Tags</th>
                <th>Terminator / polyA</th>
                <th>Dropout</th>
              </tr>
            </thead>
            <tbody>
              ${rows.map((r) => `
                <tr style="cursor:pointer" data-jump-sub="${r.sub}">
                  <td><strong>${esc(r.sys)}</strong></td>
                  <td>${esc(r.host)}</td>
                  <td><code>${esc(r.enz)}</code></td>
                  <td><span class="oh-code">${esc(r.prom)}</span></td>
                  <td><code>${esc(r.rbs)}</code></td>
                  <td><code>${esc(r.cds)}</code></td>
                  <td><code>${esc(r.term)}</code></td>
                  <td>${esc(r.drop)}</td>
                </tr>
              `).join("")}
            </tbody>
          </table>
        </div>
        <div class="principle-ref-grid">
          <div class="principle-ref-card warn">
            <h4>⚠️ ${zh ? "4 套不相容組裝語法警示（切勿直接混拼）" : "4 Incompatible Assembly Grammars (Do Not Mix Directly)"}</h4>
            <ul>
              <li><strong>${zh ? "標準原核 / 植物 / 酵母 BsaI" : "Standard Prokaryotic / Plant / Yeast"}</strong>：<code>GGAG–TACT–AATG–GCTT–CGCT</code>（JUMP / OYC / uLoop）</li>
              <li><strong>${zh ? "E. coli 蛋白表現細分語法" : "E. coli Expression Extended Syntax"}</strong>：<code>CCAT / GTCA / TCCA / AGGT / CGGC</code>（融合標籤專用）</li>
              <li><strong>${zh ? "Asimov 哺乳類專用語法" : "Asimov Mammalian MoClo"}</strong>：<code>GCTT–CAAC–GCAA–CCCA–GAGT–TACA</code></li>
              <li><strong>${zh ? "經典 BioBrick RFC 10" : "Classic BioBrick RFC 10"}</strong>：<code>EcoRI / XbaI / SpeI / PstI</code>（非 Type IIS，留下 8-bp 疤痕）</li>
            </ul>
          </div>
          <div class="principle-ref-card info">
            <h4>🔄 ${zh ? "雙質體共轉形：複製起點（Origin）相容性速查" : "Co-Transformation: Plasmid Origin Compatibility Groups"}</h4>
            <ul>
              <li><strong>Group A（高拷貝・彼此互斥）</strong>：<code>ColE1 / pUC / pMB1 / pBR322</code>（300–700 拷貝，同組兩質體會互相排擠流失）</li>
              <li><strong>Group B（中低拷貝・相容 A &amp; C）</strong>：<code>p15A</code>（10–20 拷貝，適合與 ColE1 共轉形表現輔助蛋白/調控子）</li>
              <li><strong>Group C（極低拷貝・相容 A &amp; B）</strong>：<code>pSC101 / pSC101-ts</code>（~5 拷貝；<code>27ts</code> 溫敏版 30°C 複製、42°C 自動清除）</li>
            </ul>
          </div>
        </div>
      </div>
    `;
  }

  // ---------- Reporters Overview Home Page (Requirement #6!) ----------
  function renderReportersHomeHTML() {
    const zh = state.lang === "zh";
    const rows = [
      {
        sub: "reporter_fp",
        type: zh ? "螢光蛋白 (Fluorescent Proteins)" : "Fluorescent Proteins (FPs)",
        mech: zh ? "吸收特定激發光 (Ex) → 發射較長波長螢光 (Em)" : "Absorb Ex photon → emit Stokes-shifted Em photon",
        equip: zh ? "藍光/UV 透射儀、盤式測讀儀、流式細胞儀、螢光顯微鏡" : "Blue/UV transilluminator, plate reader, FACS, fluorescence microscope",
        use: zh ? "單細胞定量 (FACS)、多色同步追蹤、活細胞動態成像、InterLab 校正" : "Single-cell FACS, multicolor multiplexing, live imaging, InterLab",
        pros: zh ? "免外加受質、可即時活細胞多色定量、支援單細胞分析" : "No substrate, real-time live-cell & single-cell multiplexed quantification",
        cons: zh ? "1:1 無酵素訊號放大、需 O₂ 成熟（厭氧不適用）、受細胞自發螢光干擾" : "No catalytic amplification, needs O₂ to mature, cellular autofluorescence",
      },
      {
        sub: "reporter_cp",
        type: zh ? "色澤蛋白 (Chromoproteins, 非螢光)" : "Chromoproteins (Non-Fluorescent)",
        mech: zh ? "自然白光下強烈吸收特定可見光，反射鮮豔互補色" : "Intense visible-light absorption under ambient white light (non-radiative)",
        equip: zh ? "完全免儀器（肉眼直接觀察）" : "None (naked-eye visual detection)",
        use: zh ? "無儀器選殖篩選（取代 X-gal）、教學/野外快篩、生物藝術" : "Instrument-free cloning screen (X-gal alternative), fieldwork, bio-art",
        pros: zh ? "零設備成本、免外加受質、低背景、自然光下即可直觀判讀" : "Zero equipment, no substrates, immediate visual colony readout",
        cons: zh ? "需較高表現量才明顯、難以精準定量低表現變化、同樣需 O₂" : "Requires strong expression for vivid contrast; poor low-level quantification",
      },
      {
        sub: "reporter_dual",
        type: zh ? "雙功能蛋白 (Dual FP + CP)" : "Dual-Mode (FP + Chromoprotein)",
        mech: zh ? "兼具高消光係數顯色與可偵測螢光放射（amilGFP/amajLime/meffRed/eforRed）" : "Combines high visible absorbance AND quantifiable fluorescence",
        equip: zh ? "平皿挑菌免儀器；定量時可用盤式測讀儀/流式" : "Naked eye on plates + plate reader/FACS for quantification",
        use: zh ? "快速肉眼篩選陽性株後直接上機量測表現強度" : "Visual colony picking followed by quantitative fluorescence assays",
        pros: zh ? "一次滿足目視篩選與儀器定量雙重需求" : "Best of both worlds: visual screening + instrument quantification",
        cons: zh ? "可選色系較純螢光蛋白少、部分品種成熟時間稍長" : "Smaller color palette than dedicated FPs; some mature more slowly",
      },
      {
        sub: "reporter_luc",
        type: zh ? "冷光酵素 (Bioluminescent Luciferases)" : "Bioluminescent Luciferases",
        mech: zh ? "酵素氧化螢光素 (Luciferin / Coelenterazine) 直接釋放光子" : "Enzymatic oxidation of luciferin/coelenterazine emits photons directly",
        equip: zh ? "冷光測讀儀 (Luminometer) 或高靈敏 CCD 相機" : "Luminometer or cooled CCD imaging system",
        use: zh ? "超低表現啟動子偵測、哺乳類雙冷光 (Fluc+Rluc)、活體/上清液即時追蹤" : "Weak promoter assays, Dual-Luciferase (Fluc+Rluc), secreted supernatant assays",
        pros: zh ? "零激發自發螢光背景、訊號放大動態範圍高達 6–8 個數量級" : "Zero excitation autofluorescence; 6–8 orders of magnitude dynamic range",
        cons: zh ? "需外加昂貴受質、多數不適合單細胞 FACS 分選、Fluc 依賴細胞內 ATP" : "Requires costly exogenous substrates; unsuitable for FACS; Fluc needs ATP",
      },
      {
        sub: "reporter_chromo_enz",
        type: zh ? "呈色酵素 (Chromogenic Enzymes)" : "Chromogenic Enzymes",
        mech: zh ? "酵素催化受質生成顯色沉澱或色素（LacZ/HRP/CIAP/RUBY）" : "Catalytic turnover of substrates into visible dyes (LacZ/HRP/CIAP/RUBY)",
        equip: zh ? "肉眼判讀或一般可見光吸光測讀儀 (Absorbance)" : "Naked eye or standard visible-light spectrophotometer",
        use: zh ? "藍白篩選 (X-gal)、ELISA 比色 (HRP/TMB)、植物轉殖免受質篩選 (RUBY)" : "Blue-white screening, ELISA (HRP/TMB), substrate-free plant screening (RUBY)",
        pros: zh ? "極強酵素訊號放大、比色靈敏度高；RUBY 更免除任何外加受質" : "Massive catalytic signal amplification; RUBY needs zero exogenous substrate",
        cons: zh ? "多數需額外添加受質 (X-gal/TMB)、部分受質具毒性或難以即時動態監測" : "Most require exogenous substrates; endpoint assays harder for real-time kinetics",
      },
    ];

    return `
      <div class="viz-panel">
        <h3>🧭 ${zh ? "報導基因主頁：五大報導系統應用比較與選用指南" : "Reporters Overview: Comparing All 5 Reporter Modalities"}</h3>
        <div class="viz-sub">${zh ? "點擊表格任一列可直接切換至該報導基因子分頁，瀏覽詳細作用原理互動圖與套件元件。" : "Click any row below to jump directly to its subcategory tab with interactive mechanism diagram and parts."}</div>
        <div class="compare-table-wrap">
          <table class="compare-table">
            <thead>
              <tr>
                <th>${zh ? "報導系統分類" : "Reporter Class"}</th>
                <th>${zh ? "發光/顯色原理" : "Mechanism"}</th>
                <th>${zh ? "所需設備" : "Equipment"}</th>
                <th>${zh ? "最佳使用場景" : "Best Use Cases"}</th>
                <th>${zh ? "核心優勢" : "Advantages"}</th>
                <th>${zh ? "主要局限" : "Limitations"}</th>
              </tr>
            </thead>
            <tbody>
              ${rows.map((r) => `
                <tr style="cursor:pointer" data-jump-sub="${r.sub}">
                  <td><strong>${esc(r.type)}</strong></td>
                  <td>${esc(r.mech)}</td>
                  <td>${esc(r.equip)}</td>
                  <td>${esc(r.use)}</td>
                  <td style="color:#059669">${esc(r.pros)}</td>
                  <td style="color:#d97706">${esc(r.cons)}</td>
                </tr>
              `).join("")}
            </tbody>
          </table>
        </div>
        <div class="errata-callout">
          <h4>⚠️ ${zh ? "iGEM 套件報導蛋白 3 大常見命名與分類勘誤提醒" : "3 Common Reporter Naming & Classification Errata in the iGEM Kit"}</h4>
          <ul>
            <li><strong>amajLime &amp; meffRed 屬雙功能蛋白</strong>：${zh ? "部分早期表格將其歸類為純色澤蛋白，但實測量子產率高達 QY = 0.24（amajLime）與 QY = 0.56（meffRed），在藍/綠光激發下具明顯螢光，可兼做目視與盤式定量。" : "Sometimes mislisted as non-fluorescent chromoproteins, both exhibit substantial fluorescence (QY 0.24 and 0.56) and work in dual daylight + plate-reader modes."}</li>
            <li><strong>palmGFP (BBa_J435106) 為 plamGFP 拼誤</strong>：${zh ? "實為 Alieva (2008) 珊瑚螢光蛋白 <code>plamGFP</code>（QY = 0.96，極亮胞質綠螢光），<strong>並非</strong>帶有棕櫚醯化訊號的細胞膜定位 GFP！" : "Original typo for Alieva (2008) coral <code>plamGFP</code> (ultra-bright cytoplasmic GFP, QY = 0.96)—NOT a palmitoylated membrane-targeted GFP!"}</li>
            <li><strong>跨套件同名元件骨架與抗性不同</strong>：${zh ? "如 <code>EiraCFP</code>、<code>amajLime</code>、<code>gfasPurple</code>、<code>cjBlue</code> 在不同盤位分屬 pOpen_v3 (AmpR) 或 pSB1C5* (CamR)，取用前請核對卡片抗性標示。" : "Duplicates like <code>EiraCFP</code>, <code>amajLime</code>, <code>gfasPurple</code>, and <code>cjBlue</code> sit on different backbones (pOpen_v3 AmpR vs. pSB1C5* CamR)—verify antibiotic resistance before plating."}</li>
          </ul>
        </div>
      </div>
    `;
  }

  // ---------- Same-Host Quantitative Comparison Charts (Requirement #4!) ----------
  function renderComparisonPanel(compKey) {
    const groups = DATA.comparisons[compKey];
    if (!groups || !groups.length) return "";
    const activeId = state.compTab[compKey] || groups[0].id;
    const grp = groups.find((g) => g.id === activeId) || groups[0];
    const ui = t();
    const curYearParts = new Set(getFilteredParts().map((p) => p.id));

    const tabsHtml = groups.map((g) => `
      <button class="host-tab ${g.id === grp.id ? "active" : ""}" data-comp-key="${compKey}" data-comp-id="${g.id}">
        ${esc(L(g, "tab"))}
      </button>
    `).join("");

    const barsHtml = grp.items.map((it) => {
      const inKit = it.id && PARTS_BY_ID[it.id] && curYearParts.has(it.id);
      const isExt = it.external || !inKit;
      const pct = Math.min(100, Math.max(3, (it.val / grp.maxVal) * 100));
      const extLabel = it.external
        ? (state.lang === "zh" ? it.extNote_zh : it.extNote_en) || ui.extRefBadge
        : (!inKit ? (state.lang === "zh" ? "非此 Kit 元件/外部參考" : "Not in selected Kit") : "");

      return `
        <div class="bar-row ${inKit ? "clickable" : "external"}" ${inKit ? `data-open-part="${esc(it.id)}"` : ""}>
          <div class="bar-label">
            <span>${esc(it.label)}</span>
            ${isExt ? `<span class="ext-badge">${esc(extLabel || ui.extRefBadge)}</span>` : ""}
          </div>
          <div class="bar-track"><div class="bar-fill" style="width:${pct}%;background:${isExt ? "#f59e0b" : grp.color}"></div></div>
          <div class="bar-val">${esc(it.valText)}</div>
        </div>
      `;
    }).join("");

    return `
      <div class="viz-panel">
        <h3>📊 ${state.lang === "zh" ? "同宿主同條件強度 / 效率定量比較" : "Same-Host Quantitative Strength / Efficiency Comparison"}</h3>
        <div class="host-tabs">${tabsHtml}</div>
        <div class="viz-sub">${esc(L(grp, "cond"))}</div>
        <div class="bar-chart">${barsHtml}</div>
      </div>
    `;
  }

  // ---------- Spectrum Chart for Reporters ----------
  function renderSpectrumHTML(parts) {
    const spectral = parts.filter((p) => p.em && p.em >= 400 && p.em <= 650);
    if (!spectral.length) return "";
    const zh = state.lang === "zh";
    const dots = spectral.map((p) => {
      const pct = Math.min(97, Math.max(3, ((p.em - 430) / (630 - 430)) * 100));
      return `<div class="spectrum-dot" style="left:${pct}%;background:${p.swatch || "#22c55e"}" title="${esc(p.name)} (${p.ex ? `Ex ${p.ex} / ` : ""}Em ${p.em} nm)" data-open-part="${esc(p.id)}"></div>`;
    }).join("");
    return `
      <div class="viz-panel">
        <h3>🌈 ${zh ? "螢光、雙功能與冷光放射光譜分佈 (430–630 nm)" : "Emission Wavelength Spectrum (430–630 nm)"}</h3>
        <div class="viz-sub">${zh ? "滑鼠移至圓點查看波長，點擊直接開啟元件詳情。" : "Hover dots for wavelengths; click any dot to inspect the reporter."}</div>
        <div class="spectrum-bar">${dots}</div>
        <div class="spectrum-ticks">
          <span>430 nm</span><span>470 nm</span><span>510 nm</span><span>550 nm</span><span>590 nm</span><span>630 nm</span>
        </div>
      </div>
    `;
  }

  // ---------- Part Card ----------
  function renderPartCard(p) {
    const subInfo = SUB_BY_ID[p.subcategory];
    const swatchHtml = p.swatch ? `<span class="swatch-dot" style="background:${p.swatch}"></span>` : "";
    const sp = state.lang === "zh" ? (p.specsZh || {}) : (p.specsEn || {});
    const firstSpecVal = Object.values(sp)[0];
    let metricChip = firstSpecVal ? `<span class="meta-chip accent">${esc(String(firstSpecVal).slice(0, 28))}</span>` : "";
    if (!metricChip && p.flank5 && p.flank3) metricChip = `<span class="meta-chip accent">${esc(p.flank5)}–${esc(p.flank3)}</span>`;

    const yrLocs = p.locations.filter((l) => l.well);
    const locChip = yrLocs.length ? `<span class="meta-chip">📍 ${esc(yrLocs[0].plate.replace("Kit ", ""))} ${esc(yrLocs[0].well)}</span>` : "";
    const cutText = p.oh5 || p.oh3 ? `✂ ${p.cutEnzyme}: ${p.oh5 || "?"}···${p.oh3 || "?"}` : `✂ ${p.cutEnzyme || "Type IIS"}`;
    const cutChip = `<span class="cut-chip" title="Enzyme & Overhangs">${esc(cutText)}</span>`;
    const compChip = p.composition
      ? `<span class="meta-chip" style="background:rgba(13,148,136,0.14);color:#0f766e;font-weight:700">🧬 ${p.composition.components.length} ${state.lang === "zh" ? "次單元" : "subparts"}</span>`
      : "";
    const vecChip = p.isVector ? `<span class="meta-chip" style="background:rgba(99,102,241,0.16);color:var(--primary);font-weight:700">⭕ Plasmid Map</span>` : "";
    const specBadge = state.lang === "zh" ? p.specialBadgeZh : p.specialBadgeEn;
    const specChip = specBadge ? `<span class="meta-chip" style="background:rgba(236,72,153,0.14);color:#db2777;font-weight:700">${esc(specBadge)}</span>` : "";
    const tbdChip = p.needsDetail
      ? `<span class="tbd-chip" title="${esc(state.lang === "zh" ? p.needsDetailZh : p.needsDetailEn)}">📝 ${state.lang === "zh" ? "待補充" : "TBD"}</span>`
      : "";
    const sum = state.lang === "zh" ? p.summaryZh : p.summaryEn;

    const kitNames = p.years.map((y) => (y === "STK" ? "STK" : y.startsWith("GEMS_") ? y.replace("GEMS_", "GEMS ") : `iGEM ${y}`)).join(" · ");

    return `
      <article class="part-card" data-open-part="${esc(p.id)}">
        <div class="part-card-head">
          <span class="part-id-badge">${esc(p.id)}</span>
          <span class="meta-chip">${esc(kitNames)}</span>
        </div>
        <div class="part-name">${swatchHtml}<span>${esc(p.name)}</span></div>
        <div class="part-desc">${esc(sum)}</div>
        <div class="part-meta-row">
          ${tbdChip}
          ${specChip}
          ${compChip}
          ${cutChip}
          ${vecChip}
          ${metricChip}
          ${locChip}
        </div>
      </article>
    `;
  }

  // ---------- Category View ----------
  function renderCategoryView(catId) {
    const ui = t();
    const cat = CAT_BY_ID[catId];
    if (!cat) return renderOverview();

    const yearParts = getFilteredParts().filter((p) => p.category === catId);
    const subCounts = {};
    yearParts.forEach((p) => (subCounts[p.subcategory] = (subCounts[p.subcategory] || 0) + 1));

    const displayedBase = state.subcat === "all" ? yearParts : yearParts.filter((p) => p.subcategory === state.subcat);
    const displayed = (catId === "cloning" && state.cloningRole !== "all")
      ? displayedBase.filter((p) => p.cloningRole === state.cloningRole)
      : displayedBase;

    let html = `
      <section class="section-header" style="border-left-color:${cat.color}">
        <h1><span class="cat-pill-num" style="background:${cat.color}">${ui.catPrefix} ${cat.num} ${ui.catSuffix}</span> ${esc(L(cat, "title"))}</h1>
        <div class="section-subtitle">${esc(L(cat, "subtitle"))}</div>
        <p class="section-overview">${esc(L(cat, "overview"))}</p>
      </section>

      <div class="subcat-bar">
        <button class="subcat-pill ${state.subcat === "all" ? "active" : ""}" data-sub="all">${esc(ui.allSubTab)} (${yearParts.length})</button>
        ${cat.subcategories.map((s) => `
          <button class="subcat-pill ${state.subcat === s.id ? "active" : ""}" data-sub="${s.id}">
            ${esc(L(s, "title").split("(")[0].trim())} (${subCounts[s.id] || 0})
          </button>
        `).join("")}
      </div>
    `;

    // Category 1 Home Page: Panel 1 = GGA Principle Spotlight, Panel 2 = MoClo Syntax Comparison Table!
    if (catId === "cloning" && state.subcat === "all") {
      html += renderSpotlightHTML("gga_home");
      html += renderMoCloTableHTML();
    }

    // Reporters Home Page when subcat === 'all'
    if (catId === "reporters" && state.subcat === "all") {
      html += renderReportersHomeHTML();
      html += renderSpectrumHTML(yearParts);
    }

    // Category 7 Home Page: Master Marionette Hill Equation Parameters Table!
    if (catId === "inducible" && state.subcat === "all" && DATA.hillMarionette) {
      const zh = state.lang === "zh";
      const rows = Object.entries(DATA.hillMarionette)
        .filter(([k]) => k.startsWith("ind_"))
        .map(([k, h]) => {
          const fold = Math.round(h.ymax / h.ymin);
          return `
            <tr style="cursor:pointer" data-jump-sub="${k}">
              <td><strong>${esc(h.inducer)}</strong></td>
              <td><code>${esc(h.sys)}</code></td>
              <td><strong>${h.ymax}</strong></td>
              <td>${h.ymin}</td>
              <td><strong>${h.K} ${esc(h.unit)}</strong></td>
              <td>${h.n}</td>
              <td style="color:#059669;font-weight:700">~${fold}×</td>
            </tr>
          `;
        }).join("");
      html += `
        <div class="viz-panel">
          <h3>📈 ${zh ? "誘導系統 Hill Equation 定量參數總表（Meyer et al., 2019 Nature Chemical Biology）" : "Inducible Sensors Hill Equation Parameters (Meyer et al., 2019)"}</h3>
          <div class="viz-sub">${zh ? "方程式：y(x) = y_min + (y_max − y_min) · xⁿ / (Kⁿ + xⁿ)（單位：RPU）。點擊任一列即可進入該誘導物分頁並使用互動式濃度—表現量計算器！" : "Model: y(x) = y_min + (y_max − y_min) · xⁿ / (Kⁿ + xⁿ) in RPU. Click any row to open its interactive dose-response simulator!"}</div>
          <div class="compare-table-wrap">
            <table class="compare-table">
              <thead><tr><th>${zh ? "誘導劑" : "Inducer"}</th><th>${zh ? "調控系統" : "System"}</th><th>y_max (RPU)</th><th>y_min (RPU)</th><th>K (EC50)</th><th>Hill n</th><th>${zh ? "動態範圍" : "Dynamic Range"}</th></tr></thead>
              <tbody>${rows}</tbody>
            </table>
          </div>
        </div>
      `;
    }

    // Subcategory Mechanism Spotlight (EVERY subcategory gets one!)
    if (state.subcat !== "all") {
      html += renderSpotlightHTML(state.subcat);
      // If this inducer subcategory has published Hill parameters, show live Hill simulator right below spotlight!
      if (DATA.hillMarionette && DATA.hillMarionette[state.subcat]) {
        const zh = state.lang === "zh";
        html += `<div class="viz-panel"><h3>📈 ${zh ? "Hill Equation 誘導劑濃度—表現量即時推算器" : "Interactive Hill Equation Dose-Response Simulator"}</h3><div id="subHillSim"></div></div>`;
      }
    } else if (catId !== "reporters" && catId !== "cloning") {
      html += renderSpotlightHTML(cat.subcategories[0].id);
    }

    // 2nd-level Sub-Tabs inside Category 1 (cloning): Vector / Linker / Adaptor / Tag / Secretion!
    if (catId === "cloning") {
      const zh = state.lang === "zh";
      const roleCounts = { vector: 0, linker: 0, adaptor: 0, tag: 0, secretion: 0 };
      displayedBase.forEach((p) => { if (p.cloningRole && roleCounts[p.cloningRole] !== undefined) roleCounts[p.cloningRole]++; });
      const roleDefs = [
        { id: "all", lbl: zh ? `全部元件 (${displayedBase.length})` : `All (${displayedBase.length})` },
        { id: "vector", lbl: zh ? `⭕ 載體 Vector (${roleCounts.vector})` : `⭕ Vectors (${roleCounts.vector})` },
        { id: "linker", lbl: zh ? `🔗 Linker / Spacer / 同源臂 (${roleCounts.linker})` : `🔗 Linkers / Spacers (${roleCounts.linker})` },
        { id: "adaptor", lbl: zh ? `🔌 Adaptor / 切位 / 絕緣支架 (${roleCounts.adaptor})` : `🔌 Adaptors / Scaffolds (${roleCounts.adaptor})` },
        { id: "tag", lbl: zh ? `🏷 純化與功能標籤 Tag (${roleCounts.tag})` : `🏷 Tags (${roleCounts.tag})` },
        { id: "secretion", lbl: zh ? `📤 分泌訊號胜肽 Secretion (${roleCounts.secretion})` : `📤 Secretion Tags (${roleCounts.secretion})` },
      ];
      html += `
        <div class="subrole-bar">
          <span class="subrole-lbl">${zh ? "依結構類型細分：" : "Filter by Role:"}</span>
          ${roleDefs.map((rd) => `
            <button class="subrole-pill ${state.cloningRole === rd.id ? "active" : ""}" data-crole="${rd.id}">
              ${esc(rd.lbl)}
            </button>
          `).join("")}
        </div>
      `;
      // When viewing Secretion Tags, show same-host secretion efficiency literature comparison!
      if (state.cloningRole === "secretion") {
        html += renderComparisonPanel("secretion");
      }
    }

    // Same-host Quantitative Comparison Charts in Regulatory
    if (catId === "regulatory") {
      if (state.subcat === "rbs") html += renderComparisonPanel("rbs");
      else if (state.subcat === "terminator") html += renderComparisonPanel("terminators");
      else html += renderComparisonPanel("promoters");
    }

    // Spectrum in FP / Dual / Luc sub-tabs
    if (catId === "reporters" && (state.subcat === "reporter_fp" || state.subcat === "reporter_dual" || state.subcat === "reporter_luc")) {
      html += renderSpectrumHTML(displayed);
    }

    html += `
      <div class="parts-toolbar"><span>${ui.showingParts(displayed.length)}</span></div>
      <div class="parts-grid">
        ${displayed.length ? displayed.map(renderPartCard).join("") : `<p>${esc(ui.noParts)}</p>`}
      </div>
    `;

    mainEl.innerHTML = html;

    mainEl.querySelectorAll(".subcat-pill").forEach((btn) => {
      btn.onclick = () => {
        state.subcat = btn.dataset.sub;
        state.cloningRole = "all";
        // Auto-switch to STK if user clicks an STK-only tab while on iGEM Distribution Kit!
        if ((state.subcat === "stk" || state.subcat === "ind_bsub_sugar") && state.source === "igem") {
          state.source = "stk";
          state.plateYear = "STK";
          document.querySelectorAll("#sourceSwitcher .year-btn").forEach((b) => b.classList.toggle("active", b.dataset.source === "stk"));
          render();
          return;
        }
        renderCategoryView(catId);
      };
    });
    mainEl.querySelectorAll("[data-crole]").forEach((btn) => {
      btn.onclick = () => {
        state.cloningRole = btn.dataset.crole;
        if (state.cloningRole === "secretion") {
          if (state.subcat === "stk") state.compTab.secretion = "bsub_sec";
          else if (state.subcat === "ecoli_toolkit") state.compTab.secretion = "ecoli_sec";
          else if (state.subcat === "oyc") state.compTab.secretion = "yeast_sec";
        }
        renderCategoryView(catId);
      };
    });
    mainEl.querySelectorAll("[data-jump-sub]").forEach((el) => {
      el.onclick = () => { state.subcat = el.dataset.jumpSub; renderCategoryView(catId); window.scrollTo({ top: 0, behavior: "smooth" }); };
    });
    mainEl.querySelectorAll("[data-spot-sub]").forEach((btn) => {
      btn.onclick = () => {
        state.spotlightState[btn.dataset.spotSub] = Number(btn.dataset.spotIdx);
        renderCategoryView(catId);
      };
    });
    mainEl.querySelectorAll("[data-comp-key]").forEach((btn) => {
      btn.onclick = () => {
        state.compTab[btn.dataset.compKey] = btn.dataset.compId;
        renderCategoryView(catId);
      };
    });
    const subHillEl = document.getElementById("subHillSim");
    if (subHillEl && DATA.hillMarionette && DATA.hillMarionette[state.subcat] && window.MOUNT_HILL_SIMULATOR) {
      const h = { ...DATA.hillMarionette[state.subcat] };
      h.fold = Math.round(h.ymax / h.ymin);
      window.MOUNT_HILL_SIMULATOR(subHillEl, h, state.lang);
    }
    bindPartOpeners(mainEl);
  }

  // ---------- Search View ----------
  function renderSearchView() {
    const ui = t();
    const q = state.search.trim();
    const results = getFilteredParts().filter((p) => matchesSearch(p, q));
    const yrLabel = getActiveSourceLabel();
    mainEl.innerHTML = `
      <section class="section-header">
        <h1>${esc(ui.searchTitle(q))}</h1>
        <p class="section-overview">${ui.searchSummary(yrLabel, results.length)}</p>
      </section>
      <div class="parts-grid">
        ${results.length ? results.map(renderPartCard).join("") : `<p>${esc(ui.noParts)}</p>`}
      </div>
    `;
    bindPartOpeners(mainEl);
  }

  // ---------- Plate Map View ----------
  function renderPlateMap() {
    const ui = t();
    const availYears = Object.keys(DATA.plates).sort().reverse();
    if (!DATA.plates[state.plateYear]) state.plateYear = availYears[0];
    const plateNames = Object.keys(DATA.plates[state.plateYear] || {});
    if (!plateNames.includes(state.plateName)) state.plateName = plateNames[0] || "";

    const wells = (DATA.plates[state.plateYear] || {})[state.plateName] || {};
    const is96 = state.plateYear === "STK" || state.plateName.includes("96");
    const rows = (is96 ? "ABCDEFGH" : "ABCDEFGHIJKLMNOP").split("");
    const cols = Array.from({ length: is96 ? 12 : 24 }, (_, i) => i + 1);
    const totalWells = is96 ? 96 : 384;
    const filledCount = Object.keys(wells).length;

    let legendHtml = "";
    if (state.plateColorBy === "category") {
      legendHtml = `<div class="legend-item ${state.plateCatFilter === "all" ? "" : "dimmed"}" data-pcat="all"><span class="legend-dot" style="background:#334155"></span>${ui.allYears} (${filledCount})</div>`;
      DATA.categories.forEach((c) => {
        const cnt = Object.values(wells).filter((w) => w.category === c.id).length;
        if (!cnt) return;
        const dim = state.plateCatFilter !== "all" && state.plateCatFilter !== c.id ? "dimmed" : "";
        legendHtml += `<div class="legend-item ${dim}" data-pcat="${c.id}"><span class="legend-dot" style="background:${c.color}"></span>${c.num}. ${esc(L(c, "title").split("：")[0])} (${cnt})</div>`;
      });
    } else if (state.plateColorBy === "appCategory") {
      legendHtml = `<div class="legend-item ${state.plateCatFilter === "all" ? "" : "dimmed"}" data-pcat="all"><span class="legend-dot" style="background:#334155"></span>${ui.allYears} (${filledCount})</div>`;
      APP_CATS.forEach((ac) => {
        const cnt = Object.values(wells).filter((w) => w.appCategory === ac.id).length;
        if (!cnt) return;
        const dim = state.plateCatFilter !== "all" && state.plateCatFilter !== ac.id ? "dimmed" : "";
        legendHtml += `<div class="legend-item ${dim}" data-pcat="${ac.id}"><span class="legend-dot" style="background:${ac.color}"></span>${ac.icon} ${ac.num}. ${esc(L(ac, "title"))} (${cnt})</div>`;
      });
    } else if (state.plateColorBy === "resistance") {
      Object.entries(RESISTANCE_COLORS).forEach(([k, col]) => {
        legendHtml += `<div class="legend-item"><span class="legend-dot" style="background:${col}"></span>${k.charAt(0).toUpperCase() + k.slice(1)}</div>`;
      });
      legendHtml += `<div class="legend-item"><span class="legend-dot" style="background:#64748b"></span>Other</div>`;
    } else {
      legendHtml = `<div class="legend-item"><span class="legend-dot" style="background:#22c55e"></span>${esc(ui.colorSwatch)}</div>`;
    }

    let gridHtml = `<div></div>` + cols.map((c) => `<div class="plate-col-hdr">${c}</div>`).join("");
    rows.forEach((r) => {
      gridHtml += `<div class="plate-row-hdr">${r}</div>`;
      cols.forEach((c) => {
        const wid = `${r}${c}`;
        const w = wells[wid];
        if (!w) {
          gridHtml += `<div class="well-cell" title="${wid}"></div>`;
        } else {
          let bg = CAT_BY_ID[w.category]?.color || "#64748b";
          if (state.plateColorBy === "appCategory") bg = APP_CAT_BY_ID[w.appCategory]?.color || "#64748b";
          else if (state.plateColorBy === "resistance") bg = getResColor(w.resistance);
          else if (state.plateColorBy === "swatch") bg = w.swatch || "#cbd5e1";
          const dimmed = (state.plateColorBy === "category" && state.plateCatFilter !== "all" && w.category !== state.plateCatFilter)
            || (state.plateColorBy === "appCategory" && state.plateCatFilter !== "all" && w.appCategory !== state.plateCatFilter)
            ? "dimmed" : "";
          const hi = state.highlightWell === wid ? "highlighted" : "";
          gridHtml += `<div class="well-cell filled ${dimmed} ${hi}" style="background:${bg}" data-well="${wid}" data-part="${esc(w.id)}"></div>`;
        }
      });
    });

    mainEl.innerHTML = `
      <section class="section-header" style="border-left-color:#0f766e">
        <h1>${esc(ui.plateTitle.replace("384-Well", is96 ? "96-Well" : "384-Well"))}</h1>
        <div class="section-subtitle">${esc(state.plateYear)} · ${esc(state.plateName)} · ${filledCount} / ${totalWells} wells</div>
        <p class="section-overview">${esc(ui.plateDesc)}</p>
      </section>
      <div class="plate-controls">
        <div><label for="selPlateYear">${esc(ui.lblPlateYear)}</label><select id="selPlateYear">${availYears.map((y) => `<option value="${y}" ${y === state.plateYear ? "selected" : ""}>${y === "STK" ? "SubtiToolKit (B. subtilis)" : "iGEM " + y + " Distribution Kit"}</option>`).join("")}</select></div>
        <div><label for="selPlateName">${esc(ui.lblPlateName)}</label><select id="selPlateName">${plateNames.map((n) => `<option value="${esc(n)}" ${n === state.plateName ? "selected" : ""}>${esc(n)}</option>`).join("")}</select></div>
        <div><label for="selColorBy">${esc(ui.lblColorBy)}</label><select id="selColorBy">
          <option value="category" ${state.plateColorBy === "category" ? "selected" : ""}>${esc(ui.colorCat)}</option>
          <option value="appCategory" ${state.plateColorBy === "appCategory" ? "selected" : ""}>${esc(ui.colorApp)}</option>
          <option value="resistance" ${state.plateColorBy === "resistance" ? "selected" : ""}>${esc(ui.colorRes)}</option>
          <option value="swatch" ${state.plateColorBy === "swatch" ? "selected" : ""}>${esc(ui.colorSwatch)}</option>
        </select></div>
      </div>
      <div class="plate-legend">${legendHtml}</div>
      <div class="plate-board-wrap"><div class="plate-grid ${is96 ? "plate-96" : ""}" id="plateGrid">${gridHtml}</div></div>
    `;

    document.getElementById("selPlateYear").onchange = (e) => { state.plateYear = e.target.value; state.plateName = ""; state.highlightWell = null; renderPlateMap(); };
    document.getElementById("selPlateName").onchange = (e) => { state.plateName = e.target.value; state.highlightWell = null; renderPlateMap(); };
    document.getElementById("selColorBy").onchange = (e) => { state.plateColorBy = e.target.value; state.plateCatFilter = "all"; renderPlateMap(); };
    mainEl.querySelectorAll("[data-pcat]").forEach((el) => (el.onclick = () => { state.plateCatFilter = el.dataset.pcat; renderPlateMap(); }));

    document.getElementById("plateGrid").querySelectorAll(".well-cell.filled").forEach((cell) => {
      const wid = cell.dataset.well;
      const w = wells[wid];
      cell.addEventListener("mouseenter", (ev) => {
        const catTitle = CAT_BY_ID[w.category] ? L(CAT_BY_ID[w.category], "title") : "";
        tooltipEl.innerHTML = `
          <div><strong>${wid}</strong> · <code>${esc(w.id)}</code></div>
          <div style="font-weight:700;margin:2px 0">${esc(w.name)}</div>
          <div style="opacity:0.85">${esc(catTitle)}</div>
          <div style="opacity:0.75">${esc(w.backbone || "-")} | ${esc(w.resistance || "-")}</div>
        `;
        tooltipEl.classList.remove("hidden");
        positionTooltip(ev);
      });
      cell.addEventListener("mousemove", positionTooltip);
      cell.addEventListener("mouseleave", () => tooltipEl.classList.add("hidden"));
      cell.addEventListener("click", () => { tooltipEl.classList.add("hidden"); openPartModal(w.id); });
    });
  }

  function positionTooltip(ev) {
    tooltipEl.style.left = `${Math.max(8, Math.min(window.innerWidth - 295, ev.clientX + 14))}px`;
    tooltipEl.style.top = `${Math.max(8, Math.min(window.innerHeight - 110, ev.clientY + 14))}px`;
  }

  // ---------- Modal ----------
  function openPartModal(partId) {
    const p = PARTS_BY_ID[partId];
    if (!p) return;
    const ui = t();
    const zh = state.lang === "zh";
    const cat = CAT_BY_ID[p.category];
    const sub = SUB_BY_ID[p.subcategory];
    const appCat = APP_CAT_BY_ID[p.appCategory];
    const appSub = APP_SUB_BY_ID[p.appSubcategory];

    const sw = document.getElementById("modalSwatch");
    if (p.swatch) { sw.style.background = p.swatch; sw.classList.remove("hidden"); } else { sw.classList.add("hidden"); }

    document.getElementById("modalBadges").innerHTML = `
      <span class="part-id-badge">${esc(p.id)}</span>
      <span class="cat-pill-num" style="background:${cat?.color || "#475569"}">${cat?.num}. ${esc(cat ? L(cat, "title") : "")}</span>
      ${sub ? `<span class="meta-chip">${esc(L(sub, "title").split("(")[0].trim())}</span>` : ""}
      ${appCat ? `<button class="cat-pill-num app-badge-link" style="background:${appCat.color}" data-jump-app="${esc(appCat.id)}" data-jump-appsub="${esc(p.appSubcategory || "all")}" title="${zh ? "切換至該應用分類" : "View in Application Domain"}">${appCat.icon} ${esc(L(appCat, "title"))}${appSub ? " · " + esc(L(appSub, "title").split("(")[0].trim()) : ""}</button>` : ""}
    `;
    document.getElementById("modalTitle").textContent = p.name;

    const baseSpecs = zh ? (p.specsZh || {}) : (p.specsEn || {});
    const allSpecs = {
      ...baseSpecs,
      [zh ? "適用宿主 (Host)" : "Host"]: zh ? p.hostZh : p.hostEn,
      [zh ? "元件角色 (Role)" : "Role"]: p.role || "-",
      [zh ? "所屬套件" : "Collection"]: p.collection || "-",
      [zh ? "組裝格式" : "Assembly Format"]: p.assembly || "-",
    };
    if (p.flank5 || p.flank3) allSpecs[zh ? "Flanking 黏性末端" : "Flanking Overhangs"] = `${p.flankSite || "BsaI"}: 5' ${p.flank5} — 3' ${p.flank3}`;
    if (p.asm5 || p.asm3) allSpecs[zh ? "載體組裝末端" : "Vector Assembly Sites"] = `${p.asmSite || "BsaI"}: 5' ${p.asm5} — 3' ${p.asm3}`;
    if (p.backbone) allSpecs[zh ? "質體骨架" : "Backbone"] = p.backbone;
    if (p.resistance) allSpecs[zh ? "抗藥性標記" : "Resistance"] = p.resistance;
    if (p.origin) allSpecs[zh ? "複製起點" : "Origin"] = p.origin;
    if (p.copyNumber) allSpecs[zh ? "拷貝數" : "Copy Number"] = p.copyNumber;
    if (!p.isVector && p.partLen) {
      allSpecs[zh ? "元件本身長度 (Insert)" : "Part Length (Insert)"] = `${p.partLenEst ? "~" : ""}${p.partLen} bp`;
    }
    if (p.seqLen && (p.isVector || String(p.seqLen) !== String(p.partLen))) {
      allSpecs[p.isVector ? (zh ? "質體全長" : "Plasmid Length") : (zh ? "承載質體全長 (含骨架)" : "Full Plasmid Length")] = `${p.seqLen} bp`;
    } else if (p.seqLen && !p.partLen) {
      allSpecs[zh ? "序列長度" : "Sequence Length"] = `${p.seqLen} bp`;
    }

    const specHtml = Object.entries(allSpecs).filter(([, v]) => v && v !== "-")
      .map(([k, v]) => `<div class="spec-item"><div class="spec-key">${esc(k)}</div><div class="spec-val">${esc(v)}</div></div>`).join("");

    const relatedHtml = (p.related || []).map((r) => {
      const rp = PARTS_BY_ID[r.id];
      if (!rp) return "";
      return `
        <button class="related-card" data-jump-part="${esc(rp.id)}">
          <div class="related-id">${esc(rp.id)}</div>
          <div class="related-name">${esc(rp.name)}</div>
          <div class="related-reason">🔗 ${esc(zh ? r.zh : r.en)}</div>
        </button>
      `;
    }).join("");

    const locHtml = (p.locations || []).map((l) => l.well ? `
      <button class="loc-chip" data-jump-plate="${esc(l.year)}" data-plate-name="${esc(l.plate)}" data-well="${esc(l.well)}">
        📍 <strong>${esc(l.year === "STK" ? "SubtiToolKit" : l.year.startsWith("GEMS_") ? l.year.replace("GEMS_", "GEMS-Taiwan ") : "iGEM " + l.year)}</strong> · ${esc(l.plate)} · <strong>${esc(l.well)}</strong> ${l.resistance ? `(${esc(l.resistance)})` : ""}
      </button>
    ` : `<span class="meta-chip">📚 ${esc(l.plate)}</span>`).join("");

    const refHtml = (p.refs || []).length
      ? `<ul class="ref-list">${p.refs.map((r) => `<li>${esc(r)}</li>`).join("")}</ul>`
      : `<p class="detail-text" style="color:var(--text-subtle)">iGEM Distribution Kit / Registry</p>`;

    const hasPlasmidMap = Boolean(p.isVector || p.backbone);
    const plasmidMapTitle = p.isVector
      ? (zh ? "質體圖譜 (Plasmid Map)" : "Circular Plasmid Map")
      : (zh ? "承載質體圖譜 (Part-in-Backbone Map)" : "Part-in-Backbone Plasmid Map");
    const plasmidMapHtml = hasPlasmidMap && window.RENDER_PLASMID_MAP
      ? `<div class="detail-block"><h4>⭕ ${plasmidMapTitle}</h4>${window.RENDER_PLASMID_MAP(p, state.lang)}</div>`
      : "";

    const ohBannerHtml = `
      <div class="overhang-banner">
        <span>✂ <strong>${zh ? "切割限制酶 (Enzyme)" : "Excision Enzyme"}:</strong> <code>${esc(p.cutEnzyme || "BsaI")}</code></span>
        <span>🔗 <strong>${zh ? "5' Overhang" : "5' Overhang"}:</strong> <span class="oh-code">${esc(p.oh5 || (zh ? "依載體規格" : "Standard"))}</span></span>
        <span>🔗 <strong>${zh ? "3' Overhang" : "3' Overhang"}:</strong> <span class="oh-code">${esc(p.oh3 || (zh ? "依載體規格" : "Standard"))}</span></span>
        ${p.asmSite ? `<span>🧬 <strong>${zh ? "載體接收端" : "Vector Acceptor"}:</strong> <code>${esc(p.asmSite)}</code> (${esc(p.asm5 || "")}–${esc(p.asm3 || "")})</span>` : ""}
      </div>
    `;

    const hillModalHtml = p.hill
      ? `<div class="detail-block"><h4>📈 ${zh ? "Hill Equation 濃度—表現量推算與劑量曲線" : "Hill Equation Dose-Response Simulator"}</h4><div id="modalHillSim"></div></div>`
      : "";

    const compModalHtml = p.composition
      ? `<div class="detail-block"><h4>🧬 ${zh ? "複合元件組成架構與互動檢視" : "Composite Part Architecture & Inspector"}</h4><div id="modalCompositeInspector"></div></div>`
      : "";

    const caveatText = zh ? p.caveatZh : p.caveatEn;
    const caveatHtml = caveatText
      ? `<div class="caveat-banner">${esc(caveatText)}</div>`
      : "";

    const tbdHtml = p.needsDetail
      ? `<div class="tbd-banner"><strong>📝 ${zh ? "待補充資訊：" : "Pending Details:"}</strong> ${esc(zh ? p.needsDetailZh : p.needsDetailEn)}</div>`
      : "";

    document.getElementById("modalBody").innerHTML = `
      ${ohBannerHtml}
      ${tbdHtml}
      ${caveatHtml}
      ${compModalHtml}
      ${plasmidMapHtml}
      ${hillModalHtml}
      <div class="detail-block">
        <h4>${esc(ui.modalDesc)}</h4>
        <p class="detail-text">${esc(zh ? p.summaryZh : p.summaryEn)}</p>
        ${p.registryDesc ? `<div class="registry-quote"><strong>iGEM Registry:</strong>\n${esc(p.registryDesc)}</div>` : ""}
      </div>
      <div class="detail-block"><h4>${esc(ui.modalUsage)}</h4><p class="detail-text">${esc(zh ? p.usageZh : p.usageEn)}</p></div>
      <div class="detail-block"><h4>${esc(ui.modalSpecs)}</h4><div class="spec-grid">${specHtml}</div></div>
      ${relatedHtml ? `<div class="detail-block"><h4>${esc(ui.modalRelated)}</h4><div class="related-list">${relatedHtml}</div></div>` : ""}
      <div class="detail-block"><h4>${esc(ui.modalLocs)}</h4><div class="loc-list">${locHtml || "-"}</div></div>
      <div class="detail-block">
        <h4>${esc(ui.modalRefs)}</h4>
        ${refHtml}
        ${p.url ? `<div style="margin-top:10px"><a class="ext-link-btn" href="${esc(p.url)}" target="_blank" rel="noopener">${esc(ui.modalExtBtn)}</a></div>` : ""}
      </div>
    `;

    modalEl.querySelectorAll("[data-jump-part]").forEach((btn) => (btn.onclick = () => openPartModal(btn.dataset.jumpPart)));
    modalEl.querySelectorAll("[data-jump-app]").forEach((btn) => {
      btn.onclick = () => {
        closeModal();
        switchNavMode("app", btn.dataset.jumpApp, btn.dataset.jumpAppsub);
      };
    });
    modalEl.querySelectorAll("[data-jump-plate]").forEach((btn) => {
      btn.onclick = () => {
        state.plateYear = btn.dataset.jumpPlate;
        state.plateName = btn.dataset.plateName;
        state.highlightWell = btn.dataset.well;
        state.plateColorBy = "category";
        state.plateCatFilter = "all";
        state.view = "platemap";
        closeModal();
        render();
        window.scrollTo({ top: 0, behavior: "smooth" });
      };
    });
    if (p.hill && window.MOUNT_HILL_SIMULATOR) {
      window.MOUNT_HILL_SIMULATOR(document.getElementById("modalHillSim"), p.hill, state.lang);
    }
    if (p.composition && window.MOUNT_COMPOSITE_INSPECTOR) {
      window.MOUNT_COMPOSITE_INSPECTOR(
        document.getElementById("modalCompositeInspector"),
        p,
        state.lang,
        (targetId) => { if (PARTS_BY_ID[targetId]) openPartModal(targetId); }
      );
    }
    italicizeTaxaInDOM(document.getElementById("modalTitle"));
    italicizeTaxaInDOM(document.getElementById("modalBody"));
    modalEl.classList.remove("hidden");
  }

  function closeModal() { modalEl.classList.add("hidden"); }
  function bindPartOpeners(c) {
    c.querySelectorAll("[data-open-part]").forEach((el) => (el.onclick = () => openPartModal(el.dataset.openPart)));
    italicizeTaxaInDOM(c);
  }

  function render() {
    applyThemeAndLangStatic();
    renderSubYearBar();
    renderSidebar();
    if (state.search.trim()) renderSearchView();
    else if (state.view === "overview") renderOverview();
    else if (state.view === "app_overview") renderAppOverview();
    else if (state.view === "platemap") renderPlateMap();
    else if (APP_CAT_BY_ID[state.view]) renderAppCategoryView(state.view);
    else renderCategoryView(state.view);
    italicizeTaxaInDOM(mainEl);
  }

  // Events
  const navModeSwitcher = document.getElementById("navModeSwitcher");
  if (navModeSwitcher) {
    navModeSwitcher.querySelectorAll("[data-navmode]").forEach((btn) => {
      btn.onclick = () => {
        const mode = btn.dataset.navmode;
        if (mode === state.navMode && (state.view === "overview" || state.view === "app_overview")) return;
        switchNavMode(mode);
      };
    });
  }
  document.getElementById("sourceSwitcher").querySelectorAll(".year-btn").forEach((btn) => {
    btn.onclick = () => {
      document.querySelectorAll("#sourceSwitcher .year-btn").forEach((b) => b.classList.remove("active"));
      btn.classList.add("active");
      state.source = btn.dataset.source;
      if (state.source === "stk") state.plateYear = "STK";
      else if (state.source === "igem" && state.igemYear !== "all") state.plateYear = state.igemYear;
      state.highlightWell = null;
      render();
    };
  });
  searchInput.addEventListener("input", () => {
    state.search = searchInput.value;
    clearSearchBtn.classList.toggle("hidden", !state.search);
    render();
  });
  clearSearchBtn.onclick = () => { searchInput.value = ""; state.search = ""; clearSearchBtn.classList.add("hidden"); render(); };
  document.getElementById("brandHome").onclick = () => {
    state.view = state.navMode === "app" ? "app_overview" : "overview";
    state.search = "";
    searchInput.value = "";
    clearSearchBtn.classList.add("hidden");
    render();
  };
  document.getElementById("closeModal").onclick = closeModal;
  modalEl.addEventListener("click", (e) => { if (e.target === modalEl) closeModal(); });
  document.addEventListener("keydown", (e) => { if (e.key === "Escape") closeModal(); });
  document.getElementById("menuToggle").onclick = () => sidebarEl.classList.toggle("open");

  themeBtn.onclick = () => {
    state.dark = !state.dark;
    localStorage.setItem("igem_dark", state.dark ? "1" : "0");
    applyThemeAndLangStatic();
  };
  langBtn.onclick = () => {
    state.lang = state.lang === "zh" ? "en" : "zh";
    localStorage.setItem("igem_lang", state.lang);
    render();
  };

  render();
})();
