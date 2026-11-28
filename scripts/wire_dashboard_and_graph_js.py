# scripts/wire_dashboard_and_graph_js.py
with open('app.js', 'r', encoding='utf-8') as f:
    js = f.read()

dashboard_charts_code = '''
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
      if (!res.ok) throw new Error("HTTP " + res.status);
      g_ontologyStatsCache = await res.json();
    } catch (e) {
      console.error("Failed to fetch ontology stats:", e);
      return;
    }
  }

  const stats = g_ontologyStatsCache;
  if (!stats) return;

  // Chart 1: Genres Bar
  const domGenre = document.getElementById("chart-ontology-genres");
  if (domGenre) {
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
  }

  // Chart 2: Themes Nightingale Rose Chart
  const domTheme = document.getElementById("chart-ontology-themes");
  if (domTheme) {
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
        label: { color: '#cbd5e1', fontSize: 10, formatter: '{b}\\n{c}部' },
        data: stats.themes.map((t, idx) => {
          const colors = ['#ec4899', '#f43f5e', '#a855f7', '#6366f1', '#3b82f6', '#06b6d4', '#10b981', '#f59e0b'];
          return { value: t.value, name: t.name, itemStyle: { color: colors[idx % colors.length] } };
        })
      }]
    });
  }

  // Chart 3: Chronotopes Radar
  const domChrono = document.getElementById("chart-ontology-chronotopes");
  if (domChrono) {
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
  }

  // Chart 4: Epochs Area Stream
  const domEpoch = document.getElementById("chart-ontology-epochs");
  if (domEpoch) {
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
        name: '创作时代峰峦',
        type: 'line',
        smooth: true,
        data: epochValues,
        lineStyle: { color: '#10b981', width: 3 },
        areaStyle: {
          color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
            { offset: 0, color: 'rgba(16, 185, 129, 0.45)' },
            { offset: 1, color: 'rgba(16, 185, 129, 0.05)' }
          ])
        },
        itemStyle: { color: '#34d399' }
      }]
    });
  }
}

// Dedicated Knowledge Graph Studio Controller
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
'''

# Hook into switchTab
if 'initOntologyDashboardCharts' not in js:
    js = js.replace('function switchTab(tabId) {', 'function switchTab(tabId) {\n  if (tabId === "dashboard") { setTimeout(initOntologyDashboardCharts, 100); }\n  else if (tabId === "graph") { setTimeout(initDedicatedGraphStudio, 100); }')
    js += dashboard_charts_code
    with open('app.js', 'w', encoding='utf-8') as f:
        f.write(js)
    print("Added Dashboard Charts & Dedicated Graph to app.js successfully!")
else:
    print("Already in app.js!")
