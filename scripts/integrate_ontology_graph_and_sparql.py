# scripts/integrate_ontology_graph_and_sparql.py
import re

# 1. Update index.html to add graph box
with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

graph_box_html = '''
      <!-- Knowledge Graph Interactive Visualizer -->
      <div class="glass-panel p-6 rounded-2xl space-y-4">
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3">
          <div>
            <h3 class="text-base font-bold text-white flex items-center font-cinzel">
              <i class="fa-solid fa-circle-nodes text-amber-400 mr-2"></i>
              4×7×N 交互式本体知识拓扑网络 (405 实体 / 1289 关系边)
            </h3>
            <p class="text-xs text-slate-400 mt-0.5">
              涵盖全量 302 部名著、经典创作者、9大流派、8大哲学主题与巴赫金时空体；支持滚轮缩放与分类过滤。
            </p>
          </div>
          <div class="flex items-center gap-2">
            <span class="text-xs font-mono text-slate-400 mr-2">提示: 点击名著节点可直接进入双语阅读</span>
            <button onclick="resetOntologyGraphZoom()" class="px-3 py-1.5 rounded-lg bg-slate-800 hover:bg-slate-700 text-xs text-slate-300 font-mono transition border border-slate-700">
              <i class="fa-solid fa-compress mr-1"></i>复位视角
            </button>
          </div>
        </div>
        <div id="ontology-graph-box" class="w-full h-[540px] rounded-xl bg-slate-950/80 border border-slate-800/80"></div>
      </div>
'''

if 'id="ontology-graph-box"' not in html:
    html = html.replace('<div id="ontology-cards-container"', graph_box_html + '\n      <div id="ontology-cards-container"', 1)
    with open('index.html', 'w', encoding='utf-8') as f:
        f.write(html)
    print("Added ontology-graph-box to index.html successfully!")
else:
    print("ontology-graph-box already in index.html.")

# 2. Add SPARQL and Graph JS logic to app.js
with open('app.js', 'r', encoding='utf-8') as f:
    js = f.read()

sparql_and_graph_js = '''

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
'''

if 'initOntologyGraph' not in js:
    # Hook into switchTab
    old_switch = 'function switchTab(tabId) {'
    new_switch = '''function switchTab(tabId) {
  if (tabId === "ontology") {
    setTimeout(initOntologyGraph, 100);
  } else if (tabId === "sparql") {
    setTimeout(initSparqlModule, 100);
  }'''
    js = js.replace(old_switch, new_switch, 1)
    js += sparql_and_graph_js
    with open('app.js', 'w', encoding='utf-8') as f:
        f.write(js)
    print("Added Graph and SPARQL modules to app.js successfully!")
else:
    print("initOntologyGraph already in app.js.")
