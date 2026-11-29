import re

with open('app.js', 'r', encoding='utf-8') as f:
    code = f.read()

# 1. Update loadData to explicitly call initOntologyDashboardCharts
old_load_data = """    renderCharts();
    setupCatalogFilters();
    filterAndRenderCatalog();
    populateReaderSelect();"""

new_load_data = """    renderCharts();
    initOntologyDashboardCharts();
    setupCatalogFilters();
    filterAndRenderCatalog();
    populateReaderSelect();"""

if old_load_data in code:
    code = code.replace(old_load_data, new_load_data)
    print("Added initOntologyDashboardCharts to loadData")

# 2. Update renderCharts to call initOntologyDashboardCharts at the end
old_render_charts_end = """    const option2 = {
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
}"""

new_render_charts_end = """    const option2 = {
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
  // Immediately cascade render all ontology & advanced charts
  initOntologyDashboardCharts();
}"""

if old_render_charts_end in code:
    code = code.replace(old_render_charts_end, new_render_charts_end)
    print("Chained initOntologyDashboardCharts to renderCharts")

# 3. Make initOntologyDashboardCharts synchronous and instant without async fetch blocking
old_init_dashboard_head = """async function initOntologyDashboardCharts() {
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
  if (!stats) return;"""

new_init_dashboard_head = """function initOntologyDashboardCharts() {
  if (typeof echarts === "undefined") return;

  const stats = DEFAULT_ONTOLOGY_STATS;
  const advStats = DEFAULT_ADVANCED_STATS;
  if (!stats) return;"""

if old_init_dashboard_head in code:
    code = code.replace(old_init_dashboard_head, new_init_dashboard_head)
    print("Made initOntologyDashboardCharts synchronous and instant!")
else:
    print("Warning: old_init_dashboard_head not matched exactly, trying regex...")
    code = re.sub(
        r'async\s+function\s+initOntologyDashboardCharts\s*\(\)\s*\{[\s\S]*?const stats =[^;]+;(?:\s*if\s*\(!stats\)\s*return;)?',
        new_init_dashboard_head,
        code,
        count=1
    )

# 4. Add window.addEventListener('load') to ensure charts resize after web fonts/CSS load
window_load_hook = """
window.addEventListener('load', () => {
  setTimeout(() => {
    initOntologyDashboardCharts();
    window.dispatchEvent(new Event('resize'));
  }, 200);
});
"""

if "window.addEventListener('load'" not in code:
    code += '\n' + window_load_hook

with open('app.js', 'w', encoding='utf-8') as f:
    f.write(code)

print("Saved updated app.js!")
