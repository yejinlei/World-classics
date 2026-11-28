// World Classics Ontology & Corpus Platform - Main App JS
let g_booksData = [];
let g_readerSamples = {};
let g_activeTab = 'dashboard';
let g_currentReaderBookId = 'YL_002';
let g_readerMode = 'bilingual'; // 'bilingual', 'zh', 'en'
let g_chartInstance1 = null;
let g_chartInstance2 = null;

// 4x7xN Domains & Facets Definition
const ONTOLOGY_DOMAINS = [
  {
    id: "d1",
    title: "第一域：发生域 (Genesis Domain)",
    en_title: "Context & Authorial Origin",
    color: "from-amber-500/20 to-orange-500/20 border-amber-500/40",
    text_color: "text-amber-400",
    desc: "解构文学作品的历史唯物背景、作者生命史、思潮母体与初始生产语境。",
    facets: [
      { id: "F1.1", name: "原作者心智与传记", desc: "作者的生平轨迹、创伤体验、心理投射与创作冲动", owl: "wco:hasAuthor" },
      { id: "F1.2", name: "时代精神与社会结构", desc: "作品诞生的历史阶级矛盾、经济生产关系与主流意识形态", owl: "wco:createdEra" },
      { id: "F1.3", name: "文学思潮与流派谱系", desc: "文艺复兴、启蒙主义、浪漫主义、现实主义、存在主义流变", owl: "wco:belongsToMovement" },
      { id: "F1.4", name: "母题溯源与前置文本", desc: "古代神话、圣经叙事、民间传说等深层原始母题沉淀", owl: "wco:alludesTo" },
      { id: "F1.5", name: "地理与空间场域", desc: "创作者的空间移动轨迹与精神原乡（如马孔多、都柏林）", owl: "wco:spatialOrigin" },
      { id: "F1.6", name: "文学生产与物质载体", desc: "出版契约、赞助人机制、期刊连载与审查制度", owl: "wco:publisher" },
      { id: "F1.7", name: "跨文化接受语境", desc: "外来思潮对作者本人的跨国激发与异质文化撞击", owl: "wco:crossCulturalContext" }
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
      { id: "F2.7", name: "双语互文与翻译表达", desc: "中英双语对齐、术语迁移、文采转译度与语码转换", owl: "wco:bilingualExpression" }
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
      { id: "F3.1", name: "角色行动元与人物谱系", desc: "主角、反派、导师、恋人、替罪羊等荣格原型与社会身份", owl: "wco:hasCharacter" },
      { id: "F3.2", name: "动态人物关系网络", desc: "亲属、同盟、宿敌、爱情、阶级依附等关系的动态量化变迁", owl: "wco:CharacterRelationship" },
      { id: "F3.3", name: "事件流与核心情节链", desc: "开端、诱发冲突、危机转折、高潮决战、结局悬念", owl: "wco:involvesEvent" },
      { id: "F3.4", name: "时空体 (Chronotope)", desc: "巴赫金时空体（如道路时空体、城堡时空体、客厅沙龙时空体）", owl: "wco:settingChronotope" },
      { id: "F3.5", name: "戏剧动机与内在欲望", desc: "角色的核心驱动力（生存、尊严、权力、复仇、爱欲、知识救赎）", owl: "wco:dramaticMotive" },
      { id: "F3.6", name: "空间拓扑与虚构地理", desc: "伦敦贫民窟 vs 巴黎沙龙、现实城市与虚构微缩宇宙的隐喻对位", owl: "wco:fictionalGeography" },
      { id: "F3.7", name: "象征物与关键道具", desc: "绿灯、白鲸、红字、金色圣杯、六便士等高密度文化符号", owl: "wco:symbolicObject" }
    ]
  },
  {
    id: "d4",
    title: "第四域：超越与接受域 (Transcendence Domain)",
    en_title: "Ideology, Reception & Canonization",
    color: "from-emerald-500/20 to-teal-500/20 border-emerald-500/40",
    text_color: "text-emerald-400",
    desc: "解构作品跨越时空的形而上哲学命题、跨文化接受、经典化机制与衍生互文。",
    facets: [
      { id: "F4.1", name: "形而上哲学与核心主题", desc: "存在主义焦虑、异化、虚无、救赎、自由意志与宿命论", owl: "wco:manifestsTheme" },
      { id: "F4.2", name: "伦理困境与道德抉择", desc: "善恶模糊性、功利 vs 道义、家庭伦理与个体自由的撕裂", owl: "wco:ethicalDilemma" },
      { id: "F4.3", name: "文学批评与阐释流变", desc: "精神分析批评、女性主义、后殖民主义、新批评的多重视角解读", owl: "wco:criticalReception" },
      { id: "F4.4", name: "经典化与正典地位", desc: "哈罗德·布鲁姆西方正典入选、文学史评价、诺贝尔文学奖", owl: "wco:canonStatus" },
      { id: "F4.5", name: "跨媒介衍生与重构", desc: "电影翻拍、话剧歌剧、图像小说、游戏叙事等跨媒介流转", owl: "wco:hasAdaptation" },
      { id: "F4.6", name: "互文戏仿与后代致敬", desc: "后世作家对该经典的戏仿、重写、引用（如《尤利西斯》重写《奥德赛》）", owl: "wco:intertextualInfluence" },
      { id: "F4.7", name: "跨语种翻译与世界文学化", desc: "歌德所倡导的'世界文学'演进，从地方性文本跃迁为人类共同记忆", owl: "wco:worldLiteratureTransmission" }
    ]
  }
];

// Initialize app
document.addEventListener("DOMContentLoaded", () => {
  setupNavigation();
  loadData();
  renderOntologyTree();
});

// Setup nav switching
function setupNavigation() {
  document.querySelectorAll(".nav-tab").forEach(tab => {
    tab.addEventListener("click", (e) => {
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
  if (activeEl) {
    activeEl.classList.remove("hidden");
  }
  
  if (tabId === 'dashboard') {
    renderCharts();
  } else if (tabId === 'catalog') {
    filterAndRenderCatalog();
  } else if (tabId === 'reader') {
    renderReader();
  }
}

// Load data
async function loadData() {
  try {
    const res = await fetch("data/books_web.json");
    const json = await res.json();
    g_booksData = json.books || [];
    g_readerSamples = json.reader_samples || {};
    
    // Update KPI counters
    document.getElementById("kpi-total-books").textContent = json.total_works || 302;
    document.getElementById("kpi-total-zh").textContent = (json.total_zh_chars || 27956107).toLocaleString();
    document.getElementById("kpi-total-en").textContent = (json.total_en_words || 14602855).toLocaleString();
    
    renderCharts();
    setupCatalogFilters();
    filterAndRenderCatalog();
    setupReaderControls();
  } catch (err) {
    console.error("Failed to load books_web.json:", err);
  }
}

// Render ECharts
function renderCharts() {
  if (typeof echarts === "undefined" || !g_booksData.length) return;
  
  // 1. Publisher Distribution Chart
  const dom1 = document.getElementById("chart-publisher");
  if (dom1) {
    if (!g_chartInstance1) g_chartInstance1 = echarts.init(dom1);
    
    // Count collections
    let yilin = 0, fltrp_soc = 0, fltrp_adv = 0, fltrp_emo = 0;
    g_booksData.forEach(b => {
      if (b.collection.includes("译林")) yilin++;
      else if (b.series.includes("社会文化")) fltrp_soc++;
      else if (b.series.includes("悬疑冒险")) fltrp_adv++;
      else if (b.series.includes("情感故事")) fltrp_emo++;
    });
    
    const option1 = {
      backgroundColor: 'transparent',
      tooltip: { trigger: 'item', formatter: '{b}: {c} 册 ({d}%)' },
      legend: { bottom: '0%', textStyle: { color: '#94a3b8' } },
      series: [
        {
          name: '书目分布',
          type: 'pie',
          radius: ['45%', '72%'],
          avoidLabelOverlap: false,
          itemStyle: { borderRadius: 6, borderColor: '#0f172a', borderWidth: 2 },
          label: { show: false },
          emphasis: { label: { show: true, fontSize: 14, fontWeight: 'bold', color: '#f8fafc' } },
          data: [
            { value: yilin, name: '译林文库名著 (108册)', itemStyle: { color: '#f59e0b' } },
            { value: fltrp_soc, name: '外研社·社会文化 (61册)', itemStyle: { color: '#3b82f6' } },
            { value: fltrp_adv, name: '外研社·悬疑冒险 (67册)', itemStyle: { color: '#8b5cf6' } },
            { value: fltrp_emo, name: '外研社·情感故事 (66册)', itemStyle: { color: '#ec4899' } }
          ]
        }
      ]
    };
    g_chartInstance1.setOption(option1);
  }

  // 2. Length (Words / Chars) Comparison Top 10
  const dom2 = document.getElementById("chart-length");
  if (dom2) {
    if (!g_chartInstance2) g_chartInstance2 = echarts.init(dom2);
    
    // Get top 8 longest books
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

// Render Ontology 4x7 Hierarchy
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

// Catalog filters & search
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
  const series = document.getElementById("catalog-series-filter")?.value || "all";
  const sort = document.getElementById("catalog-sort")?.value || "default";
  
  let list = g_booksData.filter(b => {
    // text search
    const matchText = !search || 
      b.title_zh.toLowerCase().includes(search) || 
      b.title_en.toLowerCase().includes(search) || 
      b.author_zh.toLowerCase().includes(search) ||
      b.author_en.toLowerCase().includes(search) ||
      b.translator.toLowerCase().includes(search);
      
    // series filter
    let matchSeries = true;
    if (series === 'yilin') matchSeries = b.collection.includes("译林");
    else if (series === 'fltrp_soc') matchSeries = b.series.includes("社会文化");
    else if (series === 'fltrp_adv') matchSeries = b.series.includes("悬疑冒险");
    else if (series === 'fltrp_emo') matchSeries = b.series.includes("情感故事");
    
    return matchText && matchSeries;
  });
  
  // Sort
  if (sort === 'zh_chars_desc') list.sort((a,b) => b.zh_chars - a.zh_chars);
  else if (sort === 'en_words_desc') list.sort((a,b) => b.en_words - a.en_words);
  else if (sort === 'title') list.sort((a,b) => a.title_zh.localeCompare(b.title_zh, 'zh'));
  
  g_filteredBooks = list;
  document.getElementById("catalog-count-badge").textContent = `共筛选出 ${list.length} 部经典`;
  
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
    
    const isYilin = b.collection.includes("译林");
    const tagClass = isYilin ? "bg-amber-950/60 text-amber-300 border-amber-800" : "bg-indigo-950/60 text-indigo-300 border-indigo-800";
    
    card.innerHTML = `
      <div>
        <div class="flex items-center justify-between mb-2">
          <span class="text-[11px] font-mono px-2 py-0.5 rounded border ${tagClass}">${b.series}</span>
          <span class="text-xs font-mono text-slate-400">${b.id}</span>
        </div>
        <h4 class="text-lg font-bold text-white mb-1 tracking-tight">${b.title_zh}</h4>
        <div class="text-xs text-slate-400 font-serif italic mb-3 truncate">${b.title_en || 'World Classic Edition'}</div>
        
        <div class="space-y-1.5 text-xs text-slate-300 mb-4 border-t border-slate-800 pt-2.5">
          <div class="flex justify-between"><span class="text-slate-400">创作者:</span> <span class="truncate max-w-[150px] font-medium text-slate-200">${b.author_zh || '名家作品'}</span></div>
          <div class="flex justify-between"><span class="text-slate-400">出版社:</span> <span>${b.publisher}</span></div>
          <div class="flex justify-between"><span class="text-slate-400">中文规模:</span> <span class="font-mono text-amber-400">${b.zh_chars.toLocaleString()} 字</span></div>
          <div class="flex justify-between"><span class="text-slate-400">英文规模:</span> <span class="font-mono text-indigo-400">${b.en_words.toLocaleString()} 词</span></div>
        </div>
      </div>
      
      <div class="flex gap-2 pt-2 border-t border-slate-800/80">
        <button onclick="showBookDetail('${b.id}')" class="flex-1 py-1.5 rounded-lg bg-slate-800 hover:bg-slate-700 text-xs text-slate-200 font-medium transition text-center">
          <i class="fa-solid fa-circle-nodes mr-1 text-amber-400"></i>本体映射
        </button>
        ${b.has_sample ? `
          <button onclick="openInReader('${b.id}')" class="px-3 py-1.5 rounded-lg bg-amber-500/20 hover:bg-amber-500/30 text-amber-300 text-xs font-medium transition">
            <i class="fa-solid fa-book-open"></i> 阅读
          </button>
        ` : ''}
      </div>
    `;
    grid.appendChild(card);
  });
  
  // Render Pagination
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

// Book detail modal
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
        <p class="text-xs text-slate-300"><strong>wco:hasAuthor:</strong> ${b.author_zh || '经典作家'} (${b.author_en || 'Author'})</p>
        <p class="text-xs text-slate-300"><strong>wco:publisher:</strong> ${b.publisher}</p>
        <p class="text-xs text-slate-300"><strong>wco:belongsToSeries:</strong> ${b.collection} / ${b.series}</p>
      </div>
      <div class="bg-slate-900/80 p-3 rounded-lg border border-slate-800">
        <h5 class="text-xs font-mono text-blue-400 mb-2">D2 构型域本体映射</h5>
        <p class="text-xs text-slate-300"><strong>wco:charCount (中文):</strong> ${b.zh_chars.toLocaleString()} 字符</p>
        <p class="text-xs text-slate-300"><strong>wco:wordCount (英文):</strong> ${b.en_words.toLocaleString()} 单词</p>
        <p class="text-xs text-slate-300"><strong>wco:chapterCount:</strong> ${b.zh_chapters} 章</p>
      </div>
      <div class="bg-slate-900/80 p-3 rounded-lg border border-slate-800">
        <h5 class="text-xs font-mono text-purple-400 mb-2">D3 叙事世界域状态</h5>
        <p class="text-xs text-slate-300"><strong>wco:hasCharacter:</strong> 待LLM抽取人物网络 (7-15 关键行动元)</p>
        <p class="text-xs text-slate-300"><strong>wco:involvesEvent:</strong> 核心冲突情节链与巴赫金时空体已切片就绪</p>
      </div>
      <div class="bg-slate-900/80 p-3 rounded-lg border border-slate-800">
        <h5 class="text-xs font-mono text-emerald-400 mb-2">D4 超越与接受域映射</h5>
        <p class="text-xs text-slate-300"><strong>wco:bilingualExpression:</strong> 完全中英双语对齐 (100%)</p>
        <p class="text-xs text-slate-300"><strong>wco:hasTranslator:</strong> ${b.translator || '译林/外研社名家翻译团队'}</p>
      </div>
    </div>
    <div class="bg-slate-950 p-3 rounded-lg border border-slate-800 font-mono text-xs text-slate-400 overflow-x-auto">
      <span class="text-slate-500"># RDF/TTL 形式化描述节点样例</span><br/>
      wco:${b.id} a wco:ClassicWork ;<br/>
      &nbsp;&nbsp;rdfs:label "${b.title_zh}" ;<br/>
      &nbsp;&nbsp;wco:charCount ${b.zh_chars} ;<br/>
      &nbsp;&nbsp;wco:wordCount ${b.en_words} ;<br/>
      &nbsp;&nbsp;wco:publisher "${b.publisher}" .
    </div>
  `;
  modal.classList.remove("hidden");
}

function closeModal() {
  document.getElementById("book-modal")?.classList.add("hidden");
}

// Reader functionality
function setupReaderControls() {
  const selector = document.getElementById("reader-book-select");
  if (selector) {
    selector.addEventListener("change", (e) => {
      g_currentReaderBookId = e.target.value;
      renderReader();
    });
  }
}

function openInReader(bookId) {
  g_currentReaderBookId = bookId;
  const selector = document.getElementById("reader-book-select");
  if (selector) selector.value = bookId;
  
  document.querySelectorAll(".nav-tab").forEach(t => t.classList.remove("active"));
  document.querySelector('.nav-tab[data-tab="reader"]')?.classList.add("active");
  switchTab("reader");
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
  renderReader();
}

function renderReader() {
  const container = document.getElementById("reader-content-body");
  if (!container) return;
  
  const sample = g_readerSamples[g_currentReaderBookId];
  if (!sample) {
    container.innerHTML = `<div class="p-8 text-center text-slate-400">暂无该作品的精选章节预览</div>`;
    return;
  }
  
  const zhParas = sample.zh_text.split("\n\n").filter(p => p.trim());
  const enParas = sample.en_text.split("\n\n").filter(p => p.trim());
  
  if (g_readerMode === 'bilingual') {
    let rowsHtml = "";
    const maxLen = Math.max(zhParas.length, enParas.length);
    for (let i = 0; i < maxLen; i++) {
      const zp = zhParas[i] || "";
      const ep = enParas[i] || "";
      rowsHtml += `
        <div class="grid grid-cols-1 md:grid-cols-2 gap-6 p-4 rounded-lg hover:bg-slate-900/60 transition border-b border-slate-800/60">
          <div class="reader-zh text-slate-200">${zp.replace(/#\s*/g, '')}</div>
          <div class="reader-en text-slate-400">${ep.replace(/#\s*/g, '')}</div>
        </div>
      `;
    }
    container.innerHTML = `<div class="space-y-2">${rowsHtml}</div>`;
  } else if (g_readerMode === 'zh') {
    container.innerHTML = `
      <div class="max-w-2xl mx-auto space-y-4 reader-zh text-slate-200">
        ${zhParas.map(p => `<p class="leading-relaxed indent-8">${p.replace(/#\s*/g, '')}</p>`).join("")}
      </div>
    `;
  } else if (g_readerMode === 'en') {
    container.innerHTML = `
      <div class="max-w-2xl mx-auto space-y-4 reader-en text-slate-300">
        ${enParas.map(p => `<p class="leading-relaxed">${p.replace(/#\s*/g, '')}</p>`).join("")}
      </div>
    `;
  }
}
