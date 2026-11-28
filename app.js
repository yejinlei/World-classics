const DEFAULT_ONTOLOGY_STATS = {
  "total_books": 302,
  "total_zh_words": 27956107,
  "total_en_words": 14602855,
  "total_aligned_pairs": 82839,
  "total_ontology_nodes": 544,
  "total_ontology_edges": 1591,
  "genres": [
    {
      "name": "批判现实主义",
      "value": 108
    },
    {
      "name": "现实主义",
      "value": 66
    },
    {
      "name": "探险与荒野传奇",
      "value": 64
    },
    {
      "name": "启蒙哲学与思想经典",
      "value": 61
    },
    {
      "name": "哥特与心理悬疑",
      "value": 3
    },
    {
      "name": "浪漫主义",
      "value": 0
    },
    {
      "name": "现代主义",
      "value": 0
    },
    {
      "name": "自然主义",
      "value": 0
    },
    {
      "name": "存在主义文学",
      "value": 0
    }
  ],
  "themes": [
    {
      "name": "金色幻梦与时代幻灭",
      "value": 108
    },
    {
      "name": "女性觉醒与尊严反叛",
      "value": 66
    },
    {
      "name": "纯真爱情与阶级门第",
      "value": 66
    },
    {
      "name": "原始野性与生存意志",
      "value": 64
    },
    {
      "name": "理性求索与科技双刃剑",
      "value": 64
    },
    {
      "name": "荒诞与存在之思",
      "value": 0
    },
    {
      "name": "金钱至上与人性异化",
      "value": 0
    },
    {
      "name": "罪恶沉沦与灵魂救赎",
      "value": 0
    }
  ],
  "chronotopes": [
    {
      "name": "19世纪维多利亚英格兰",
      "value": 177
    },
    {
      "name": "浩瀚大洋与南海孤岛",
      "value": 64
    },
    {
      "name": "18世纪欧洲启蒙走廊",
      "value": 61
    },
    {
      "name": "19世纪法国巴黎与外省",
      "value": 0
    },
    {
      "name": "19世纪沙皇俄国雪原",
      "value": 0
    },
    {
      "name": "1920年代爵士时代美利坚",
      "value": 0
    },
    {
      "name": "北极阿拉斯加淘金荒野",
      "value": 0
    },
    {
      "name": "世纪之交中欧官僚迷宫",
      "value": 0
    }
  ],
  "epochs": [
    {
      "name": "18世纪启蒙与古典",
      "value": 61
    },
    {
      "name": "19世纪前期浪漫主义",
      "value": 5
    },
    {
      "name": "19世纪中后期现实主义巅峰",
      "value": 236
    },
    {
      "name": "世纪之交自然主义与世纪末",
      "value": 0
    },
    {
      "name": "20世纪现代主义与两次大战",
      "value": 0
    },
    {
      "name": "20世纪中叶存在主义与战后",
      "value": 0
    }
  ]
};

// World Classics Ontology & Corpus Platform - Main App JS
let g_booksData = [];
let g_activeTab = 'dashboard';
let g_currentReaderBookId = 'CL_001'; // Default to Little Women
let g_currentChapterIdx = 1;
let g_readerMode = 'bilingual';
let g_chartInstance1 = null;
let g_chartInstance2 = null;
let g_cachedReaderData = {}; // Cache loaded reader texts

// 4x7xN Domains & Facets Definition
const ONTOLOGY_DOMAINS = [
  {
    id: "d1",
    title: "第一域：发生域 (Genesis Domain)",
    en_title: "Context & Authorial Origin",
    color: "from-amber-500/20 to-orange-500/20 border-amber-500/40",
    text_color: "text-amber-400",
    desc: "解构文学作品的历史唯物背景、作者生命史、思潮母体与生成语境。",
    facets: [
      { id: "F1.1", name: "原作者心智与传记", desc: "作者的生平轨迹、创伤体验、心理投射与创作冲动", owl: "wco:hasAuthor" },
      { id: "F1.2", name: "时代精神与社会结构", desc: "作品诞生的历史阶级矛盾、社会形态与时代脉动", owl: "wco:createdEra" },
      { id: "F1.3", name: "文学思潮与流派谱系", desc: "文艺复兴、启蒙主义、浪漫主义、现实主义、存在主义流变", owl: "wco:belongsToMovement" },
      { id: "F1.4", name: "母题溯源与前置文本", desc: "古代神话、圣经叙事、民间传说等深层原始母题沉淀", owl: "wco:alludesTo" },
      { id: "F1.5", name: "地理与精神场域", desc: "创作者的空间移动轨迹与精神原乡（如马孔多、都柏林）", owl: "wco:spatialOrigin" },
      { id: "F1.6", name: "文本物质载体与演进", desc: "手稿演化、历代抄本流存与原始定稿过程", owl: "wco:manuscriptHistory" },
      { id: "F1.7", name: "跨文化交流与原动力", desc: "多元异质文化碰撞对作者世界观的激发与重构", owl: "wco:crossCulturalContext" }
    ]
  },
  {
    id: "d2",
    title: "第二域：构型域 (Configuration Domain)",
    en_title: "Structural & Stylistic Form",
    color: "from-blue-500/20 to-cyan-500/20 border-blue-500/40",
    text_color: "text-blue-400",
    desc: "解构文学文本的微观语言学、文体美学、叙述声音与宏观篇章建筑结构。",
    facets: [
      { id: "F2.1", name: "文本长度与规模计量", desc: "汉字字符数、英文词数、段落密度与词汇丰富度(TTR)", owl: "wco:charCount / wco:wordCount" },
      { id: "F2.2", name: "篇章建筑与结构形态", desc: "卷/部/章/回/幕的宏观分层组织与节奏掌控", owl: "wco:chapterCount" },
      { id: "F2.3", name: "叙述声音与视角聚焦", desc: "第一人称限知、全知上帝视角、不可靠叙述者、自由间接引语", owl: "wco:narrativePerspective" },
      { id: "F2.4", name: "语言风格与句式文体", desc: "古典雅致、海明威电报式短句、普鲁斯特长句迷宫、意识流", owl: "wco:stylisticFeature" },
      { id: "F2.5", name: "时序装置与时间变形", desc: "叙述时间与故事时间的变形（倒叙、插叙、预叙、停顿、省略）", owl: "wco:temporalArrangement" },
      { id: "F2.6", name: "复调与对话主义", desc: "巴赫金式的多重声音狂欢、异质价值观的未完成争鸣", owl: "wco:polyphonicVoice" },
      { id: "F2.7", name: "双语互文与语言对齐", desc: "中英双语对齐、跨语种语义映射与多语言文本表达", owl: "wco:bilingualExpression" }
    ]
  },
  {
    id: "d3",
    title: "第三域：叙事世界域 (Narrative World Domain)",
    en_title: "Storyworld & Dramatic Tension",
    color: "from-purple-500/20 to-pink-500/20 border-purple-500/40",
    text_color: "text-purple-400",
    desc: "解构虚构世界的本体实在：角色行动主体、社会关系网、事件动力学与时空设定。",
    facets: [
      { id: "F3.1", name: "角色行动元与人物谱系", desc: "主角、反派、导师、恋人、替罪羊等原型与身份系统", owl: "wco:hasCharacter" },
      { id: "F3.2", name: "动态人物关系网络", desc: "亲属、同盟、宿敌、爱情、阶级依附等关系的动态量化变迁", owl: "wco:CharacterRelationship" },
      { id: "F3.3", name: "事件流与核心情节链", desc: "开端、诱发冲突、危机转折、高潮决战、结局悬念", owl: "wco:involvesEvent" },
      { id: "F3.4", name: "时空体 (Chronotope)", desc: "巴赫金时空体（道路时空体、城堡时空体、客厅沙龙时空体）", owl: "wco:settingChronotope" },
      { id: "F3.5", name: "戏剧动机与内在欲望", desc: "角色的核心驱动力（生存、尊严、权力、复仇、爱欲、知识救赎）", owl: "wco:dramaticMotive" },
      { id: "F3.6", name: "空间拓扑与虚构地理", desc: "现实城市与虚构微缩宇宙的隐喻对位", owl: "wco:fictionalGeography" },
      { id: "F3.7", name: "象征物与关键道具", desc: "绿灯、白鲸、红字、六便士等高密度文化符号", owl: "wco:symbolicObject" }
    ]
  },
  {
    id: "d4",
    title: "第四域：超越与接受域 (Transcendence Domain)",
    en_title: "Ideology, Reception & Canonization",
    color: "from-emerald-500/20 to-teal-500/20 border-emerald-500/40",
    text_color: "text-emerald-400",
    desc: "解构作品跨越时空的形而上哲学命题、经典化机制与跨文化世界文学演进。",
    facets: [
      { id: "F4.1", name: "形而上哲学与核心主题", desc: "存在主义焦虑、异化、虚无、救赎、自由意志与宿命论", owl: "wco:manifestsTheme" },
      { id: "F4.2", name: "伦理困境与道德抉择", desc: "善恶模糊性、功利 vs 道义、家庭伦理与个体自由的撕裂", owl: "wco:ethicalDilemma" },
      { id: "F4.3", name: "文学批评与多维阐释", desc: "精神分析批评、女性主义、后殖民主义、新批评的多重视角解读", owl: "wco:criticalReception" },
      { id: "F4.4", name: "正典地位与文学史定位", desc: "世界文学正典入选、经典化历程与人类文化遗产地位", owl: "wco:canonStatus" },
      { id: "F4.5", name: "跨媒介衍生与重构", desc: "电影翻拍、话剧歌剧、图像小说等跨媒介艺术转化", owl: "wco:hasAdaptation" },
      { id: "F4.6", name: "互文戏仿与后代致敬", desc: "后世文学对经典的戏仿、重写与引用致敬", owl: "wco:intertextualInfluence" },
      { id: "F4.7", name: "世界文学化与普适传播", desc: "歌德世界文学概念的演进，跨越语言壁垒的人类普遍共鸣", owl: "wco:worldLiteratureTransmission" }
    ]
  }
];

// Initialize app
document.addEventListener("DOMContentLoaded", () => {
  setupNavigation();
  loadData();
  renderOntologyTree();
});

function setupNavigation() {
  document.querySelectorAll(".nav-tab").forEach(tab => {
    tab.addEventListener("click", () => {
      document.querySelectorAll(".nav-tab").forEach(t => t.classList.remove("active"));
      tab.classList.add("active");
      const target = tab.getAttribute("data-tab");
      switchTab(target);
    });
  });
}

function switchTab(tabId) {
  g_activeTab = tabId;
  document.querySelectorAll(".tab-content").forEach(el => el.classList.add("hidden"));
  const activeEl = document.getElementById(`tab-${tabId}`);
  if (activeEl) activeEl.classList.remove("hidden");

  if (tabId === 'dashboard') {
    renderCharts();
    setTimeout(initOntologyDashboardCharts, 50);
  } else if (tabId === 'graph') {
    setTimeout(initDedicatedGraphStudio, 50);
  } else if (tabId === 'ontology') {
    setTimeout(initOntologyGraph, 50);
  } else if (tabId === 'sparql') {
    setTimeout(initSparqlModule, 50);
  } else if (tabId === 'catalog') {
    filterAndRenderCatalog();
  } else if (tabId === 'reader') {
    loadAndRenderReader(g_currentReaderBookId);
  }
}

async function loadData() {
  try {
    const res = await fetch("data/books_web.json");
    const json = await res.json();
    g_booksData = json.books || [];
    
    document.getElementById("kpi-total-books").textContent = json.total_works || 302;
    document.getElementById("kpi-total-zh").textContent = (json.total_zh_chars || 27956107).toLocaleString();
    document.getElementById("kpi-total-en").textContent = (json.total_en_words || 14602855).toLocaleString();
    
    renderCharts();
    setupCatalogFilters();
    filterAndRenderCatalog();
    populateReaderSelect();
  } catch (err) {
    console.error("Failed to load books_web.json:", err);
  }
}

function renderCharts() {
  if (typeof echarts === "undefined" || !g_booksData.length) return;
  
  const dom1 = document.getElementById("chart-publisher");
  if (dom1) {
    if (!g_chartInstance1) g_chartInstance1 = echarts.init(dom1);
    
    let comp = 0, soc = 0, adv = 0, emo = 0;
    g_booksData.forEach(b => {
      if (b.category.includes("综合")) comp++;
      else if (b.category.includes("社会文化")) soc++;
      else if (b.category.includes("悬疑冒险")) adv++;
      else if (b.category.includes("情感故事")) emo++;
    });
    
    const option1 = {
      backgroundColor: 'transparent',
      tooltip: { trigger: 'item', formatter: '{b}: {c} 部 ({d}%)' },
      legend: { bottom: '0%', textStyle: { color: '#94a3b8' } },
      series: [
        {
          name: '文学大系构成',
          type: 'pie',
          radius: ['45%', '72%'],
          avoidLabelOverlap: false,
          itemStyle: { borderRadius: 6, borderColor: '#0f172a', borderWidth: 2 },
          label: { show: false },
          emphasis: { label: { show: true, fontSize: 14, fontWeight: 'bold', color: '#f8fafc' } },
          data: [
            { value: comp, name: '综合名篇大系 (108部)', itemStyle: { color: '#f59e0b' } },
            { value: soc, name: '社会文化大系 (61部)', itemStyle: { color: '#3b82f6' } },
            { value: adv, name: '悬疑冒险大系 (67部)', itemStyle: { color: '#8b5cf6' } },
            { value: emo, name: '情感故事大系 (66部)', itemStyle: { color: '#ec4899' } }
          ]
        }
      ]
    };
    g_chartInstance1.setOption(option1);
  }

  const dom2 = document.getElementById("chart-length");
  if (dom2) {
    if (!g_chartInstance2) g_chartInstance2 = echarts.init(dom2);
    
    const sorted = [...g_booksData].sort((a,b) => b.zh_chars - a.zh_chars).slice(0, 8);
    const names = sorted.map(b => b.title_zh.length > 8 ? b.title_zh.slice(0,7)+'…' : b.title_zh).reverse();
    const chars = sorted.map(b => Math.round(b.zh_chars / 10000)).reverse();
    const words = sorted.map(b => Math.round(b.en_words / 10000)).reverse();
    
    const option2 = {
      backgroundColor: 'transparent',
      tooltip: { trigger: 'axis', axisPointer: { type: 'shadow' } },
      legend: { textStyle: { color: '#94a3b8' } },
      grid: { left: '3%', right: '4%', bottom: '3%', containLabel: true },
      xAxis: { type: 'value', name: '万字/词', axisLabel: { color: '#94a3b8' }, splitLine: { lineStyle: { color: '#1e293b' } } },
      yAxis: { type: 'category', data: names, axisLabel: { color: '#94a3b8' } },
      series: [
        { name: '中文字数(万)', type: 'bar', stack: 'total', data: chars, itemStyle: { color: '#f59e0b' } },
        { name: '英文词数(万)', type: 'bar', stack: 'total', data: words, itemStyle: { color: '#6366f1' } }
      ]
    };
    g_chartInstance2.setOption(option2);
  }
}

function renderOntologyTree() {
  const container = document.getElementById("ontology-cards-container");
  if (!container) return;
  container.innerHTML = "";
  
  ONTOLOGY_DOMAINS.forEach((domain, idx) => {
    const card = document.createElement("div");
    card.className = `glass-panel rounded-xl p-6 border bg-gradient-to-br ${domain.color} transition-all hover:scale-[1.01] duration-300`;
    
    let facetsHtml = domain.facets.map(f => `
      <div class="bg-slate-900/60 rounded-lg p-3 border border-slate-700/50 hover:border-slate-500 transition">
        <div class="flex items-center justify-between mb-1">
          <span class="text-xs font-mono font-bold px-2 py-0.5 rounded bg-slate-800 text-amber-300">${f.id}</span>
          <span class="text-xs font-mono text-slate-400">${f.owl}</span>
        </div>
        <h5 class="text-sm font-semibold text-slate-200">${f.name}</h5>
        <p class="text-xs text-slate-400 mt-1 leading-relaxed">${f.desc}</p>
      </div>
    `).join("");
    
    card.innerHTML = `
      <div class="flex items-center justify-between mb-3 border-b border-slate-700/60 pb-3">
        <div>
          <span class="text-xs font-mono uppercase tracking-wider font-bold ${domain.text_color}">Domain 0${idx+1}</span>
          <h3 class="text-xl font-bold text-white font-cinzel mt-0.5">${domain.title}</h3>
          <p class="text-xs text-slate-400 font-mono mt-0.5">${domain.en_title}</p>
        </div>
        <div class="text-right">
          <span class="inline-block px-2.5 py-1 rounded-full text-xs font-semibold bg-slate-800 text-slate-300 border border-slate-700">7 核心分面</span>
        </div>
      </div>
      <p class="text-sm text-slate-300 mb-4 leading-relaxed">${domain.desc}</p>
      <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-3">
        ${facetsHtml}
      </div>
    `;
    container.appendChild(card);
  });
}

let g_filteredBooks = [];
let g_currentPage = 1;
const PAGE_SIZE = 24;

function setupCatalogFilters() {
  const searchInput = document.getElementById("catalog-search");
  const seriesFilter = document.getElementById("catalog-series-filter");
  const sortFilter = document.getElementById("catalog-sort");
  
  if (searchInput) searchInput.addEventListener("input", () => { g_currentPage = 1; filterAndRenderCatalog(); });
  if (seriesFilter) seriesFilter.addEventListener("change", () => { g_currentPage = 1; filterAndRenderCatalog(); });
  if (sortFilter) sortFilter.addEventListener("change", () => { g_currentPage = 1; filterAndRenderCatalog(); });
}

function filterAndRenderCatalog() {
  const search = (document.getElementById("catalog-search")?.value || "").toLowerCase().trim();
  const category = document.getElementById("catalog-series-filter")?.value || "all";
  const sort = document.getElementById("catalog-sort")?.value || "default";
  
  let list = g_booksData.filter(b => {
    const matchText = !search || 
      b.title_zh.toLowerCase().includes(search) || 
      b.title_en.toLowerCase().includes(search) || 
      b.author_zh.toLowerCase().includes(search) ||
      b.author_en.toLowerCase().includes(search);
      
    let matchCat = true;
    if (category === 'comp') matchCat = b.category.includes("综合");
    else if (category === 'soc') matchCat = b.category.includes("社会文化");
    else if (category === 'adv') matchCat = b.category.includes("悬疑冒险");
    else if (category === 'emo') matchCat = b.category.includes("情感故事");
    
    return matchText && matchCat;
  });
  
  if (sort === 'zh_chars_desc') list.sort((a,b) => b.zh_chars - a.zh_chars);
  else if (sort === 'en_words_desc') list.sort((a,b) => b.en_words - a.en_words);
  else if (sort === 'title') list.sort((a,b) => a.title_zh.localeCompare(b.title_zh, 'zh'));
  
  g_filteredBooks = list;
  document.getElementById("catalog-count-badge").textContent = `共呈现 ${list.length} 部世界名著`;
  
  renderCatalogPage();
}

function renderCatalogPage() {
  const grid = document.getElementById("catalog-grid");
  if (!grid) return;
  grid.innerHTML = "";
  
  const total = g_filteredBooks.length;
  const totalPages = Math.ceil(total / PAGE_SIZE) || 1;
  const start = (g_currentPage - 1) * PAGE_SIZE;
  const pageBooks = g_filteredBooks.slice(start, start + PAGE_SIZE);
  
  if (pageBooks.length === 0) {
    grid.innerHTML = `<div class="col-span-full py-12 text-center text-slate-500">未找到符合条件的世界名著</div>`;
    return;
  }
  
  pageBooks.forEach(b => {
    const card = document.createElement("div");
    card.className = "glass-panel rounded-xl p-5 border border-slate-700/60 hover:border-amber-500/50 transition duration-200 flex flex-col justify-between";
    
    card.innerHTML = `
      <div>
        <div class="flex items-center justify-between mb-2">
          <span class="text-[11px] font-mono px-2 py-0.5 rounded border bg-amber-950/60 text-amber-300 border-amber-800">${b.category}</span>
          <span class="text-xs font-mono text-slate-400">${b.id}</span>
        </div>
        <h4 class="text-lg font-bold text-white mb-1 tracking-tight">${b.title_zh}</h4>
        <div class="text-xs text-slate-400 font-serif italic mb-3 truncate">${b.title_en || 'World Classic Edition'}</div>
        
        <div class="space-y-1.5 text-xs text-slate-300 mb-4 border-t border-slate-800 pt-2.5">
          <div class="flex justify-between"><span class="text-slate-400">创作者:</span> <span class="truncate max-w-[150px] font-medium text-slate-200">${b.author_zh || '名家作品'}</span></div>
          <div class="flex justify-between"><span class="text-slate-400">中文规模:</span> <span class="font-mono text-amber-400">${b.zh_chars.toLocaleString()} 字</span></div>
          <div class="flex justify-between"><span class="text-slate-400">英文规模:</span> <span class="font-mono text-indigo-400">${b.en_words.toLocaleString()} 词</span></div>
          <div class="flex justify-between"><span class="text-slate-400">章节规模:</span> <span>${b.zh_chapters} 章节</span></div>
        </div>
      </div>
      
      <div class="flex gap-2 pt-2 border-t border-slate-800/80">
        <button onclick="showBookDetail('${b.id}')" class="flex-1 py-1.5 rounded-lg bg-slate-800 hover:bg-slate-700 text-xs text-slate-200 font-medium transition text-center">
          <i class="fa-solid fa-circle-nodes mr-1 text-amber-400"></i>本体映射
        </button>
        <button onclick="openInReader('${b.id}')" class="px-3 py-1.5 rounded-lg bg-amber-500/20 hover:bg-amber-500/30 text-amber-300 text-xs font-semibold transition">
          <i class="fa-solid fa-book-open mr-1"></i>阅读
        </button>
      </div>
    `;
    grid.appendChild(card);
  });
  
  renderPagination(totalPages);
}

function renderPagination(totalPages) {
  const container = document.getElementById("catalog-pagination");
  if (!container) return;
  container.innerHTML = "";
  if (totalPages <= 1) return;
  
  const prevBtn = document.createElement("button");
  prevBtn.className = `px-3 py-1 rounded text-xs ${g_currentPage === 1 ? 'text-slate-600 cursor-not-allowed' : 'text-slate-300 hover:bg-slate-800'}`;
  prevBtn.innerHTML = `<i class="fa-solid fa-chevron-left"></i> 上一页`;
  prevBtn.onclick = () => { if (g_currentPage > 1) { g_currentPage--; renderCatalogPage(); window.scrollTo({top: 400, behavior:'smooth'}); } };
  container.appendChild(prevBtn);
  
  const info = document.createElement("span");
  info.className = "text-xs text-slate-400 px-3 self-center font-mono";
  info.textContent = `第 ${g_currentPage} / ${totalPages} 页`;
  container.appendChild(info);
  
  const nextBtn = document.createElement("button");
  nextBtn.className = `px-3 py-1 rounded text-xs ${g_currentPage === totalPages ? 'text-slate-600 cursor-not-allowed' : 'text-slate-300 hover:bg-slate-800'}`;
  nextBtn.innerHTML = `下一页 <i class="fa-solid fa-chevron-right"></i>`;
  nextBtn.onclick = () => { if (g_currentPage < totalPages) { g_currentPage++; renderCatalogPage(); window.scrollTo({top: 400, behavior:'smooth'}); } };
  container.appendChild(nextBtn);
}

function showBookDetail(id) {
  const b = g_booksData.find(x => x.id === id);
  if (!b) return;
  
  const modal = document.getElementById("book-modal");
  const modalTitle = document.getElementById("modal-book-title");
  const modalContent = document.getElementById("modal-book-content");
  
  modalTitle.textContent = `${b.title_zh} (${b.id})`;
  modalContent.innerHTML = `
    <div class="grid grid-cols-1 md:grid-cols-2 gap-4 mb-4">
      <div class="bg-slate-900/80 p-3 rounded-lg border border-slate-800">
        <h5 class="text-xs font-mono text-amber-400 mb-2">D1 发生域本体映射</h5>
        <p class="text-xs text-slate-300"><strong>wco:hasAuthor:</strong> ${b.author_zh || '经典作者'} (${b.author_en || 'Author'})</p>
        <p class="text-xs text-slate-300"><strong>wco:literaryCategory:</strong> ${b.category}</p>
      </div>
      <div class="bg-slate-900/80 p-3 rounded-lg border border-slate-800">
        <h5 class="text-xs font-mono text-blue-400 mb-2">D2 构型域本体映射</h5>
        <p class="text-xs text-slate-300"><strong>wco:charCount (中文):</strong> ${b.zh_chars.toLocaleString()} 字符</p>
        <p class="text-xs text-slate-300"><strong>wco:wordCount (英文):</strong> ${b.en_words.toLocaleString()} 单词</p>
        <p class="text-xs text-slate-300"><strong>wco:chapterCount:</strong> ${b.zh_chapters} 章节</p>
      </div>
      <div class="bg-slate-900/80 p-3 rounded-lg border border-slate-800">
        <h5 class="text-xs font-mono text-purple-400 mb-2">D3 叙事世界域状态</h5>
        <p class="text-xs text-slate-300"><strong>wco:hasCharacter:</strong> 待LLM抽取人物网络 (7-15 关键行动元)</p>
        <p class="text-xs text-slate-300"><strong>wco:involvesEvent:</strong> 核心冲突情节链与时空体设定就绪</p>
      </div>
      <div class="bg-slate-900/80 p-3 rounded-lg border border-slate-800">
        <h5 class="text-xs font-mono text-emerald-400 mb-2">D4 超越与接受域映射</h5>
        <p class="text-xs text-slate-300"><strong>wco:bilingualExpression:</strong> 完全中英双语对齐</p>
        <p class="text-xs text-slate-300"><strong>wco:canonStatus:</strong> 世界文学经典正典著作</p>
      </div>
    </div>
    <div class="bg-slate-950 p-3 rounded-lg border border-slate-800 font-mono text-xs text-slate-400 overflow-x-auto">
      <span class="text-slate-500"># RDF/TTL 形式化描述节点样例</span><br/>
      wco:${b.id} a wco:ClassicWork ;<br/>
      &nbsp;&nbsp;rdfs:label "${b.title_zh}" ;<br/>
      &nbsp;&nbsp;wco:hasAuthor "${b.author_zh || 'Author'}" ;<br/>
      &nbsp;&nbsp;wco:charCount ${b.zh_chars} ;<br/>
      &nbsp;&nbsp;wco:wordCount ${b.en_words} .
    </div>
  `;
  modal.classList.remove("hidden");
}

function closeModal() {
  document.getElementById("book-modal")?.classList.add("hidden");
}

// ==================== 302 Books Full Reader Module ====================

// Populate the select dropdown with all 302 books grouped by category
function populateReaderSelect() {
  const selector = document.getElementById("reader-book-select");
  if (!selector || !g_booksData.length) return;
  
  selector.innerHTML = "";
  
  const categories = [
    { key: "综合名篇大系", label: "📚 综合名篇大系 (108部)" },
    { key: "社会文化经典", label: "🏛️ 社会文化大系 (61部)" },
    { key: "悬疑冒险经典", label: "🔍 悬疑冒险大系 (67部)" },
    { key: "情感故事经典", label: "🌹 情感故事大系 (66部)" }
  ];
  
  categories.forEach(cat => {
    const group = document.createElement("optgroup");
    group.label = cat.label;
    
    const booksInCat = g_booksData.filter(b => b.category.includes(cat.key.replace("经典","")));
    booksInCat.forEach(b => {
      const opt = document.createElement("option");
      opt.value = b.id;
      opt.textContent = `${b.title_zh} (${b.author_zh || '名作'})`;
      if (b.id === g_currentReaderBookId) {
        opt.selected = true;
      }
      group.appendChild(opt);
    });
    
    selector.appendChild(group);
  });
  
  selector.addEventListener("change", (e) => {
    g_currentReaderBookId = e.target.value;
    g_currentChapterIdx = 1;
    loadAndRenderReader(g_currentReaderBookId);
  });

  // Chapter Select Listener
  const chSelector = document.getElementById("reader-chapter-select");
  if (chSelector) {
    chSelector.addEventListener("change", (e) => {
      g_currentChapterIdx = parseInt(e.target.value, 10) || 1;
      renderCurrentReaderContent();
      window.scrollTo({ top: 350, behavior: 'smooth' });
    });
  }
}

function openInReader(bookId) {
  g_currentReaderBookId = bookId;
  g_currentChapterIdx = 1;
  const selector = document.getElementById("reader-book-select");
  if (selector) selector.value = bookId;
  
  document.querySelectorAll(".nav-tab").forEach(t => t.classList.remove("active"));
  document.querySelector('.nav-tab[data-tab="reader"]')?.classList.add("active");
  switchTab("reader");
  loadAndRenderReader(bookId);
}

function setReaderMode(mode) {
  g_readerMode = mode;
  document.querySelectorAll(".reader-mode-btn").forEach(btn => {
    btn.classList.remove("bg-amber-500", "text-slate-950");
    btn.classList.add("bg-slate-800", "text-slate-300");
  });
  const activeBtn = document.getElementById(`btn-mode-${mode}`);
  if (activeBtn) {
    activeBtn.classList.remove("bg-slate-800", "text-slate-300");
    activeBtn.classList.add("bg-amber-500", "text-slate-950");
  }
  renderCurrentReaderContent();
}

function navigateChapter(delta) {
  const data = g_cachedReaderData[g_currentReaderBookId];
  if (!data || !data.chapters) return;
  
  const total = data.chapters.length;
  const target = g_currentChapterIdx + delta;
  if (target >= 1 && target <= total) {
    g_currentChapterIdx = target;
    const chSelector = document.getElementById("reader-chapter-select");
    if (chSelector) chSelector.value = target.toString();
    renderCurrentReaderContent();
    window.scrollTo({ top: 350, behavior: 'smooth' });
  }
}

async function loadAndRenderReader(bookId) {
  const container = document.getElementById("reader-content-body");
  if (!container) return;
  
  container.innerHTML = `
    <div class="py-20 text-center text-slate-400 space-y-3">
      <i class="fa-solid fa-spinner fa-spin text-3xl text-amber-400"></i>
      <p class="text-sm font-medium">正在拉取名著正文与双语对齐段落...</p>
    </div>
  `;
  
  // Force bypass memory and disk cache
  try {
    const res = await fetch(`data/reader/${bookId}.json?_t=${Date.now()}_${Math.random()}`, {
      cache: "no-store",
      headers: { "Cache-Control": "no-cache, no-store, must-revalidate" }
    });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    const data = await res.json();
    g_cachedReaderData[bookId] = data;
    updateChapterDropdown();
    renderCurrentReaderContent();
  } catch (err) {
    console.error("Failed to fetch reader data:", err);
    container.innerHTML = `
      <div class="py-16 text-center text-slate-400 space-y-2">
        <i class="fa-solid fa-triangle-exclamation text-2xl text-amber-400"></i>
        <p class="text-sm">该作品正文加载失败，请检查网络或刷新页面重试。</p>
      </div>
    `;
  }
}

function updateChapterDropdown() {
  const data = g_cachedReaderData[g_currentReaderBookId];
  const chSelector = document.getElementById("reader-chapter-select");
  if (!chSelector || !data || !data.chapters) return;
  
  chSelector.innerHTML = "";
  data.chapters.forEach((ch, idx) => {
    const opt = document.createElement("option");
    opt.value = (idx + 1).toString();
    const t_zh = ch.title_zh ? ch.title_zh.replace(/#\s*/g, '') : `第 ${idx+1} 章`;
    opt.textContent = `第 ${idx+1} 讲: ${t_zh}`;
    if (idx + 1 === g_currentChapterIdx) {
      opt.selected = true;
    }
    chSelector.appendChild(opt);
  });
}

function renderCurrentReaderContent() {
  const container = document.getElementById("reader-content-body");
  if (!container) return;
  
  const data = g_cachedReaderData[g_currentReaderBookId];
  if (!data || !data.chapters || data.chapters.length === 0) {
    container.innerHTML = `<div class="py-16 text-center text-slate-500">本名著暂无正文段落</div>`;
    return;
  }
  
  const chapters = data.chapters;
  const currentChapter = chapters[g_currentChapterIdx - 1] || chapters[0];
  const totalChapters = chapters.length;
  
  // Update nav footer
  const progressEl = document.getElementById("reader-chapter-progress");
  if (progressEl) {
    progressEl.textContent = `第 ${g_currentChapterIdx} / ${totalChapters} 节`;
  }
  const btnPrev = document.getElementById("btn-prev-chapter");
  const btnNext = document.getElementById("btn-next-chapter");
  if (btnPrev) {
    btnPrev.disabled = g_currentChapterIdx <= 1;
    btnPrev.classList.toggle("opacity-40", g_currentChapterIdx <= 1);
  }
  if (btnNext) {
    btnNext.disabled = g_currentChapterIdx >= totalChapters;
    btnNext.classList.toggle("opacity-40", g_currentChapterIdx >= totalChapters);
  }
  
  const pairs = currentChapter.pairs || [];
  const zhParas = currentChapter.zh_paragraphs || [];
  const enParas = currentChapter.en_paragraphs || [];
  
  // Header info in reader
  const headerHtml = `
    <div class="mb-6 pb-4 border-b border-slate-800 flex items-center justify-between flex-wrap gap-2">
      <div>
        <h3 class="text-2xl font-bold text-white font-cinzel">${data.title_zh}</h3>
        <p class="text-xs text-amber-400 font-serif italic mt-0.5">${data.title_en || 'World Classics Reading'}</p>
      </div>
      <div class="text-xs text-slate-300 font-mono">
        <span class="mr-3">创作者: <strong class="text-amber-300 font-medium">${data.author || '经典名家'}</strong></span>
        <span>大系: <span class="px-2 py-0.5 rounded bg-slate-800 text-amber-300 border border-slate-700">${data.category}</span></span>
      </div>
    </div>
  `;
  
  let bodyHtml = "";
  
  if (g_readerMode === 'bilingual') {
    let rowsHtml = "";
    pairs.forEach((p, pIdx) => {
      const zp = (p.zh || "").trim();
      const ep = (p.en || "").trim();
      
      const isZhHeading = zp.startsWith('#') || zp.startsWith('第') && zp.length < 25;
      const isEnHeading = ep.startsWith('#') || ep.toUpperCase().startsWith('CHAPTER') && ep.length < 35;
      
      if (isZhHeading || isEnHeading) {
        rowsHtml += `
          <div class="grid grid-cols-1 lg:grid-cols-2 gap-6 p-4 rounded-xl bg-amber-500/10 border border-amber-500/20 mb-3">
            <div class="reader-zh text-amber-300 font-bold text-lg">
              ${zp.replace(/#\s*/g, '')}
            </div>
            <div class="reader-en text-amber-200 font-bold text-lg font-cinzel">
              ${ep.replace(/#\s*/g, '')}
            </div>
          </div>
        `;
      } else {
        rowsHtml += `
          <div class="reader-pair-card grid grid-cols-1 lg:grid-cols-2 gap-6 p-4 rounded-xl cursor-pointer select-text" onclick="this.classList.toggle('active-focus')" title="点击锁定高亮此双语对照段落">
            <span class="para-num-badge">§ ${pIdx + 1}</span>
            <div class="reader-zh leading-relaxed text-justify">
              ${zp}
            </div>
            <div class="reader-en leading-relaxed text-justify">
              ${ep}
            </div>
          </div>
        `;
      }
    });
    bodyHtml = `<div class="space-y-2">${rowsHtml}</div>`;
  } else if (g_readerMode === 'zh') {
    bodyHtml = `
      <div class="max-w-3xl mx-auto space-y-6 reader-zh leading-relaxed text-justify">
        ${zhParas.map(p => {
          if (p.startsWith('#') || p.startsWith('第') && p.length < 25) {
            return `<h4 class="text-xl font-bold text-amber-400 pt-4 pb-2 text-center border-b border-slate-800 font-cinzel">${p.replace(/#\s*/g, '')}</h4>`;
          }
          return `<p class="indent-8">${p}</p>`;
        }).join("")}
      </div>
    `;
  } else if (g_readerMode === 'en') {
    bodyHtml = `
      <div class="max-w-3xl mx-auto space-y-6 reader-en leading-relaxed text-justify font-serif">
        ${enParas.map(p => {
          if (p.startsWith('#') || p.toUpperCase().startsWith('CHAPTER') && p.length < 35) {
            return `<h4 class="text-xl font-bold text-indigo-400 pt-4 pb-2 text-center font-cinzel border-b border-slate-800">${p.replace(/#\s*/g, '')}</h4>`;
          }
          return `<p>${p}</p>`;
        }).join("")}
      </div>
    `;
  }
  
  container.innerHTML = headerHtml + bodyHtml;
}


// =========================================================================
// 4x7xN Knowledge Graph & SPARQL Reasoning Engine
// =========================================================================

let g_ontologyGraphChart = null;
let g_graphDataCache = null;
let g_cqDataCache = [];
let g_currentActiveCQIndex = 0;

async function initOntologyGraph() {
  const dom = document.getElementById("ontology-graph-box");
  if (!dom || typeof echarts === "undefined") return;

  if (!g_ontologyGraphChart) {
    g_ontologyGraphChart = echarts.init(dom);
    window.addEventListener("resize", () => {
      if (g_ontologyGraphChart) g_ontologyGraphChart.resize();
    });
  }

  if (g_graphDataCache) {
    renderGraphOption(g_graphDataCache);
    return;
  }

  g_ontologyGraphChart.showLoading({
    text: '正在载入 4×7×N 本体拓扑图谱...',
    color: '#f59e0b',
    textColor: '#9ca3af',
    maskColor: 'rgba(10, 14, 23, 0.8)'
  });

  try {
    const res = await fetch(`data/graph_data.json?v=${Date.now()}`);
    if (!res.ok) throw new Error("HTTP " + res.status);
    g_graphDataCache = await res.json();
    g_ontologyGraphChart.hideLoading();
    renderGraphOption(g_graphDataCache);

    // Node click to open in reader if it's a book
    g_ontologyGraphChart.on("click", (params) => {
      if (params.dataType === "node") {
        const node = params.data;
        if (node.category === 0 && node.id.startsWith("CL_")) { // 经典著作
          if (confirm(`是否立即打开《${node.name}》的双语沉浸式阅读器？`)) {
            openInReader(node.id);
          }
        }
      }
    });
  } catch (err) {
    console.error("Failed to load graph data:", err);
    g_ontologyGraphChart.hideLoading();
    dom.innerHTML = '<div class="py-20 text-center text-slate-500">拓扑图谱载入失败，请刷新页面重试。</div>';
  }
}

function renderGraphOption(graph) {
  if (!g_ontologyGraphChart || !graph) return;

  const categories = graph.metadata.categories || [
    { name: "经典著作" },
    { name: "创作者" },
    { name: "文学流派" },
    { name: "核心主题" },
    { name: "文学时空体" }
  ];

  const catMap = {
    "经典著作": 0,
    "创作者": 1,
    "文学流派": 2,
    "核心主题": 3,
    "文学时空体": 4
  };

  const formattedNodes = graph.nodes.map(n => ({
    id: n.id,
    name: n.name,
    category: catMap[n.category] !== undefined ? catMap[n.category] : 0,
    symbolSize: n.symbolSize || 20,
    value: n.category,
    tooltip: {
      formatter: `<strong>${n.name}</strong><br/><span style="color:#f59e0b">${n.category}</span>`
    }
  }));

  const option = {
    backgroundColor: 'transparent',
    tooltip: {},
    legend: {
      data: categories.map(c => c.name),
      textStyle: { color: '#94a3b8', fontSize: 11 },
      top: 10,
      left: 10
    },
    series: [
      {
        name: '4×7×N本体论',
        type: 'graph',
        layout: 'force',
        data: formattedNodes,
        links: graph.edges,
        categories: categories,
        roam: true,
        label: {
          show: true,
          position: 'right',
          formatter: '{b}',
          fontSize: 10,
          color: '#cbd5e1'
        },
        lineStyle: {
          color: 'source',
          curveness: 0.1,
          opacity: 0.45,
          width: 1.2
        },
        emphasis: {
          focus: 'adjacency',
          lineStyle: { width: 3, opacity: 0.9 }
        },
        force: {
          repulsion: 85,
          gravity: 0.12,
          edgeLength: [40, 90],
          friction: 0.6
        }
      }
    ]
  };

  g_ontologyGraphChart.setOption(option);
}

function resetOntologyGraphZoom() {
  if (g_ontologyGraphChart) {
    g_ontologyGraphChart.dispatchAction({
      type: 'restore'
    });
  }
}

// SPARQL Engine Module
async function initSparqlModule() {
  const cqContainer = document.getElementById("cq-list");
  if (!cqContainer) return;

  try {
    const res = await fetch(`data/competency_questions.json?v=${Date.now()}`);
    if (!res.ok) throw new Error("HTTP " + res.status);
    g_cqDataCache = await res.json();
    renderCQList();
    selectCompetencyQuestion(0);
  } catch (err) {
    console.error("Failed to load CQs:", err);
  }
}

function renderCQList() {
  const container = document.getElementById("cq-list");
  if (!container || !g_cqDataCache.length) return;

  container.innerHTML = "";
  g_cqDataCache.forEach((q, idx) => {
    const card = document.createElement("div");
    card.className = `p-3 rounded-xl border cursor-pointer transition ${
      idx === g_currentActiveCQIndex
        ? "bg-amber-500/15 border-amber-500/40 text-amber-200"
        : "bg-slate-900/60 border-slate-800 text-slate-300 hover:border-slate-700"
    }`;
    card.onclick = () => selectCompetencyQuestion(idx);

    card.innerHTML = `
      <div class="flex items-center justify-between mb-1">
        <span class="text-[10px] font-mono px-1.5 py-0.5 rounded bg-slate-800 text-amber-400 font-bold">${q.id}</span>
        <i class="fa-solid fa-chevron-right text-[10px] text-slate-500"></i>
      </div>
      <h4 class="text-xs font-bold leading-snug">${q.title}</h4>
      <p class="text-[11px] text-slate-400 mt-1 line-clamp-2">${q.description}</p>
    `;
    container.appendChild(card);
  });
}

function selectCompetencyQuestion(idx) {
  g_currentActiveCQIndex = idx;
  renderCQList();

  const q = g_cqDataCache[idx];
  if (!q) return;

  const editor = document.getElementById("sparql-editor");
  if (editor) editor.value = q.sparql;

  const badge = document.getElementById("active-cq-badge");
  if (badge) badge.textContent = `${q.id} : ${q.title.split(':')[1] || q.id}`;

  executeCurrentSparql();
}

function resetDefaultSparql() {
  selectCompetencyQuestion(g_currentActiveCQIndex);
}

function executeCurrentSparql() {
  const resultBody = document.getElementById("sparql-result-body");
  const countEl = document.getElementById("sparql-result-count");
  if (!resultBody) return;

  const q = g_cqDataCache[g_currentActiveCQIndex];
  if (!q || !q.reasoning_result) {
    resultBody.innerHTML = '<div class="py-10 text-center text-slate-500">该查询暂无推理匹配结果。</div>';
    if (countEl) countEl.textContent = "0 个命中实体";
    return;
  }

  const results = q.reasoning_result;
  if (countEl) countEl.textContent = `${results.length} 个命中推理实体`;

  // Render Table
  let tableHtml = `
    <table class="w-full text-left text-xs text-slate-300">
      <thead class="bg-slate-900/80 uppercase font-mono text-[10px] text-amber-400/90 border-b border-slate-800">
        <tr>
          <th class="py-2.5 px-3">实体名称</th>
          <th class="py-2.5 px-3">作者 / 源节点</th>
          <th class="py-2.5 px-3">本体流派 / 主题</th>
          <th class="py-2.5 px-3">时空体 / 影响特征</th>
          <th class="py-2.5 px-3 text-right">操作</th>
        </tr>
      </thead>
      <tbody class="divide-y divide-slate-800/60 font-serif">
  `;

  results.forEach(row => {
    const title = row.work || row.source || "名作";
    const author = row.author || row.target || "名家";
    const theme = row.theme || "文学流派传承";
    const chrono = row.chrono || row.impact || "经典时空";

    tableHtml += `
      <tr class="hover:bg-slate-800/40 transition">
        <td class="py-2.5 px-3 font-bold text-white">${title}</td>
        <td class="py-2.5 px-3 text-amber-300">${author}</td>
        <td class="py-2.5 px-3"><span class="px-2 py-0.5 rounded bg-slate-800 text-[11px] text-slate-300 border border-slate-700">${theme}</span></td>
        <td class="py-2.5 px-3 text-slate-400 text-[11px]">${chrono}</td>
        <td class="py-2.5 px-3 text-right">
          <button onclick="searchAndReadBook('${title.split(' ')[0]}')" class="px-2 py-1 rounded bg-amber-500/10 hover:bg-amber-500 text-amber-400 hover:text-slate-950 font-sans text-[10px] font-bold transition">
            <i class="fa-solid fa-book-open mr-1"></i>阅读
          </button>
        </td>
      </tr>
    `;
  });

  tableHtml += `</tbody></table>`;
  resultBody.innerHTML = tableHtml;
}

function searchAndReadBook(keyword) {
  const match = g_booksData.find(b => b.title_zh.includes(keyword) || keyword.includes(b.title_zh));
  if (match) {
    openInReader(match.id);
  } else {
    // Switch to catalog
    switchTab("catalog");
    const input = document.getElementById("search-input");
    if (input) {
      input.value = keyword;
      input.dispatchEvent(new Event("input"));
    }
  }
}

function forceRefreshReaderData() {
  g_cachedReaderData = {};
  if (g_currentReaderBookId) {
    loadAndRenderReader(g_currentReaderBookId);
  }
}

// =========================================================================
// Advanced Ontology Analytics Dashboard Charts
// =========================================================================

let g_ontologyStatsCache = null;
let g_chartGenre = null;
let g_chartTheme = null;
let g_chartChrono = null;
let g_chartEpoch = null;
let g_dedicatedGraphChart = null;

async function initOntologyDashboardCharts() {
  if (typeof echarts === "undefined") return;

  if (!g_ontologyStatsCache) {
    try {
      const res = await fetch(`data/ontology_stats.json?_t=${Date.now()}`);
      if (res.ok) {
        g_ontologyStatsCache = await res.json();
      } else {
        g_ontologyStatsCache = DEFAULT_ONTOLOGY_STATS;
      }
    } catch (e) {
      console.warn("Using default ontology stats fallback:", e);
      g_ontologyStatsCache = DEFAULT_ONTOLOGY_STATS;
    }
  }

  const stats = g_ontologyStatsCache || DEFAULT_ONTOLOGY_STATS;
  if (!stats) return;

  // Chart 1: Genres Bar
  const domGenre = document.getElementById("chart-ontology-genres");
  if (domGenre) {
    try {
      if (!g_chartGenre) g_chartGenre = echarts.init(domGenre);
      const genreNames = stats.genres.map(g => g.name);
      const genreValues = stats.genres.map(g => g.value);
      g_chartGenre.setOption({
        backgroundColor: 'transparent',
        tooltip: { trigger: 'axis', axisPointer: { type: 'shadow' } },
        grid: { left: '3%', right: '4%', bottom: '8%', top: '8%', containLabel: true },
        xAxis: {
          type: 'category',
          data: genreNames,
          axisLabel: { color: '#94a3b8', fontSize: 10, interval: 0, rotate: 25 },
          axisLine: { lineStyle: { color: '#334155' } }
        },
        yAxis: {
          type: 'value',
          axisLabel: { color: '#94a3b8', fontSize: 10 },
          splitLine: { lineStyle: { color: '#1e293b' } }
        },
        series: [{
          name: '作品数量',
          type: 'bar',
          data: genreValues,
          itemStyle: {
            borderRadius: [6, 6, 0, 0],
            color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
              { offset: 0, color: '#f59e0b' },
              { offset: 1, color: '#d97706' }
            ])
          },
          label: { show: true, position: 'top', color: '#fcd34d', fontSize: 10 }
        }]
      });
      g_chartGenre.resize();
    } catch(err) { console.error('Error rendering genre chart:', err); }
  }

  // Chart 2: Themes Nightingale Rose Chart
  const domTheme = document.getElementById("chart-ontology-themes");
  if (domTheme) {
    try {
      if (!g_chartTheme) g_chartTheme = echarts.init(domTheme);
      g_chartTheme.setOption({
        backgroundColor: 'transparent',
        tooltip: { trigger: 'item', formatter: '{b}: {c} 部 ({d}%)' },
        legend: { show: false },
        series: [{
          name: '核心主题',
          type: 'pie',
          radius: [25, 110],
          center: ['50%', '50%'],
          roseType: 'radius',
          itemStyle: { borderRadius: 5 },
          label: { color: '#cbd5e1', fontSize: 10, formatter: '{b} ({c}部)' },
          data: stats.themes.map((t, idx) => {
            const colors = ['#ec4899', '#f43f5e', '#a855f7', '#6366f1', '#3b82f6', '#06b6d4', '#10b981', '#f59e0b'];
            return { value: t.value, name: t.name, itemStyle: { color: colors[idx % colors.length] } };
          })
        }]
      });
      g_chartTheme.resize();
    } catch(err) { console.error('Error rendering theme chart:', err); }
  }

  // Chart 3: Chronotopes Radar
  const domChrono = document.getElementById("chart-ontology-chronotopes");
  if (domChrono) {
    try {
      if (!g_chartChrono) g_chartChrono = echarts.init(domChrono);
      const maxVal = Math.max(...stats.chronotopes.map(c => c.value)) * 1.15;
      g_chartChrono.setOption({
        backgroundColor: 'transparent',
        tooltip: {},
        radar: {
          indicator: stats.chronotopes.map(c => ({ name: c.name, max: maxVal })),
          splitArea: { show: false },
          axisLine: { lineStyle: { color: '#334155' } },
          splitLine: { lineStyle: { color: '#1e293b' } },
          axisName: { color: '#cbd5e1', fontSize: 10 }
        },
        series: [{
          name: '文学时空体',
          type: 'radar',
          data: [{
            value: stats.chronotopes.map(c => c.value),
            name: '名著时空分布',
            symbol: 'circle',
            symbolSize: 6,
            lineStyle: { width: 2, color: '#8b5cf6' },
            areaStyle: { color: 'rgba(139, 92, 246, 0.35)' },
            itemStyle: { color: '#c084fc' }
          }]
        }]
      });
      g_chartChrono.resize();
    } catch(err) { console.error('Error rendering chrono chart:', err); }
  }

  // Chart 4: Epochs Area Stream
  const domEpoch = document.getElementById("chart-ontology-epochs");
  if (domEpoch) {
    try {
      if (!g_chartEpoch) g_chartEpoch = echarts.init(domEpoch);
      const epochNames = stats.epochs.map(e => e.name);
      const epochValues = stats.epochs.map(e => e.value);
      g_chartEpoch.setOption({
        backgroundColor: 'transparent',
        tooltip: { trigger: 'axis' },
        grid: { left: '3%', right: '4%', bottom: '8%', top: '8%', containLabel: true },
        xAxis: {
          type: 'category',
          boundaryGap: false,
          data: epochNames,
          axisLabel: { color: '#94a3b8', fontSize: 10, interval: 0, rotate: 18 },
          axisLine: { lineStyle: { color: '#334155' } }
        },
        yAxis: {
          type: 'value',
          axisLabel: { color: '#94a3b8', fontSize: 10 },
          splitLine: { lineStyle: { color: '#1e293b' } }
        },
        series: [{
          name: '名著创作思潮',
          type: 'line',
          smooth: true,
          data: epochValues,
          lineStyle: { width: 3, color: '#10b981' },
          areaStyle: {
            color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
              { offset: 0, color: 'rgba(16, 185, 129, 0.45)' },
              { offset: 1, color: 'rgba(16, 185, 129, 0.02)' }
            ])
          },
          itemStyle: { color: '#34d399' }
        }]
      });
      g_chartEpoch.resize();
    } catch(err) { console.error('Error rendering epoch chart:', err); }
  }
}

async function initDedicatedGraphStudio() {
  const dom = document.getElementById("dedicated-graph-canvas");
  if (!dom || typeof echarts === "undefined") return;

  if (!g_dedicatedGraphChart) {
    g_dedicatedGraphChart = echarts.init(dom);
    window.addEventListener("resize", () => {
      if (g_dedicatedGraphChart) g_dedicatedGraphChart.resize();
    });
  }

  if (!g_graphDataCache) {
    try {
      const res = await fetch(`data/graph_data.json?_t=${Date.now()}`);
      if (!res.ok) throw new Error("HTTP " + res.status);
      g_graphDataCache = await res.json();
    } catch (err) {
      console.error("Failed to load dedicated graph:", err);
      return;
    }
  }

  renderDedicatedGraph(g_graphDataCache);

  // Inspector on click
  g_dedicatedGraphChart.on("click", (params) => {
    if (params.dataType === "node") {
      inspectGraphNode(params.data);
    }
  });
}

function renderDedicatedGraph(graph) {
  if (!g_dedicatedGraphChart || !graph) return;

  const categories = graph.metadata.categories || [
    { name: "经典著作" },
    { name: "创作者" },
    { name: "文学流派" },
    { name: "核心主题" },
    { name: "文学时空体" }
  ];

  const catMap = { "经典著作": 0, "创作者": 1, "文学流派": 2, "核心主题": 3, "文学时空体": 4 };

  const formattedNodes = graph.nodes.map(n => ({
    id: n.id,
    name: n.name,
    category: catMap[n.category] !== undefined ? catMap[n.category] : 0,
    symbolSize: n.symbolSize || 22,
    raw: n
  }));

  g_dedicatedGraphChart.setOption({
    backgroundColor: 'transparent',
    tooltip: {
      formatter: (p) => {
        if (p.dataType === 'node') {
          return `<strong>${p.data.name}</strong><br/><span style="color:#f59e0b">${p.data.raw.category}</span>`;
        }
        return `${p.data.relation || '关联'}`;
      }
    },
    legend: {
      data: categories.map(c => c.name),
      textStyle: { color: '#94a3b8', fontSize: 11 },
      top: 10,
      left: 10
    },
    series: [{
      name: '4×7×N全量知识图谱',
      type: 'graph',
      layout: 'force',
      data: formattedNodes,
      links: graph.edges,
      categories: categories,
      roam: true,
      label: {
        show: true,
        position: 'right',
        formatter: '{b}',
        fontSize: 10,
        color: '#cbd5e1'
      },
      lineStyle: {
        color: 'source',
        curveness: 0.12,
        opacity: 0.4,
        width: 1.2
      },
      emphasis: {
        focus: 'adjacency',
        lineStyle: { width: 3.5, opacity: 0.95 }
      },
      force: {
        repulsion: 95,
        gravity: 0.1,
        edgeLength: [40, 110],
        friction: 0.6
      }
    }]
  });
}

function inspectGraphNode(nodeData) {
  const inspector = document.getElementById("inspector-content");
  const badge = document.getElementById("inspector-badge");
  if (!inspector || !nodeData) return;

  const raw = nodeData.raw || {};
  const isBook = raw.category === "经典著作" && raw.id.startsWith("CL_");

  if (badge) {
    badge.textContent = raw.category || "实体";
    badge.className = "px-2 py-0.5 rounded text-[10px] font-mono " + (
      isBook ? "bg-blue-500/20 text-blue-300" :
      raw.category === "创作者" ? "bg-emerald-500/20 text-emerald-300" :
      raw.category === "文学流派" ? "bg-amber-500/20 text-amber-300" : "bg-purple-500/20 text-purple-300"
    );
  }

  let html = `
    <div class="space-y-3">
      <div>
        <h4 class="text-base font-bold text-white font-cinzel">${raw.name}</h4>
        <p class="text-xs text-amber-400 font-serif mt-0.5">${raw.title_en || raw.name_en || ''}</p>
      </div>
  `;

  if (isBook) {
    html += `
      <div class="space-y-1.5 p-3 rounded-xl bg-slate-900/80 border border-slate-800 text-[11px]">
        <div><span class="text-slate-500">作者:</span> <strong class="text-slate-200">${raw.author || '名家'}</strong></div>
        <div><span class="text-slate-500">大系:</span> <span class="text-amber-300">${raw.category_name || '经典名篇'}</span></div>
      </div>
      <button onclick="openInReader('${raw.id}')" class="w-full py-2 px-3 rounded-xl bg-gradient-to-r from-amber-500 to-amber-600 hover:from-amber-400 hover:to-amber-500 text-slate-950 font-bold text-xs flex items-center justify-center gap-1.5 transition shadow-lg shadow-amber-500/20">
        <i class="fa-solid fa-book-open"></i>立即在双语阅读器中沉浸阅读
      </button>
    `;
  } else if (raw.desc) {
    html += `
      <div class="p-3 rounded-xl bg-slate-900/80 border border-slate-800 text-[11px] leading-relaxed text-slate-300">
        ${raw.desc}
      </div>
    `;
  }

  html += `</div>`;
  inspector.innerHTML = html;
}

function filterGraphByKeyword(kw) {
  if (!g_dedicatedGraphChart || !g_graphDataCache) return;
  const filteredNodes = g_graphDataCache.nodes.filter(n => 
    n.name.includes(kw) || n.category.includes(kw) || (n.category_name && n.category_name.includes(kw))
  );
  const matchedIds = new Set(filteredNodes.map(n => n.id));
  const filteredEdges = g_graphDataCache.edges.filter(e => matchedIds.has(e.source) || matchedIds.has(e.target));
  renderDedicatedGraph({ metadata: g_graphDataCache.metadata, nodes: filteredNodes, edges: filteredEdges });
}

function resetGraphFilter() {
  if (g_graphDataCache) renderDedicatedGraph(g_graphDataCache);
}

window.addEventListener('resize', () => {
  if (typeof echarts === 'undefined') return;
  [g_chartGenre, g_chartTheme, g_chartChrono, g_chartEpoch, g_dedicatedGraphChart, g_ontologyGraphChart].forEach(c => {
    if (c) { try { c.resize(); } catch(e){} }
  });
});
