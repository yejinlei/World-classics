import json
import re

with open('data/ontology_stats.json', 'r', encoding='utf-8') as f:
    stats_data = json.load(f)
stats_json_str = json.dumps(stats_data, ensure_ascii=False, indent=2)

with open('app.js', 'r', encoding='utf-8') as f:
    code = f.read()

# 1. Prepend fallback if not present
if 'const DEFAULT_ONTOLOGY_STATS =' not in code:
    code = f"const DEFAULT_ONTOLOGY_STATS = {stats_json_str};\n\n" + code

# 2. Build bulletproof async initOntologyDashboardCharts
dashboard_fn = """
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
          label: { color: '#cbd5e1', fontSize: 10, formatter: '{b}\\n{c}部' },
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
"""

code = re.sub(r'function initOntologyDashboardCharts\(\)\s*\{[\s\S]*?(?=function initDedicatedGraphStudio|async function initDedicatedGraphStudio|\Z)', dashboard_fn + '\n\n', code)

# Fix initDedicatedGraphStudio
code = code.replace('function initDedicatedGraphStudio() {', 'async function initDedicatedGraphStudio() {')

# Hook window resize for all charts
resize_hook = """
window.addEventListener('resize', () => {
  if (typeof echarts === 'undefined') return;
  [g_chartGenre, g_chartTheme, g_chartChrono, g_chartEpoch, g_dedicatedGraphChart, g_ontologyGraphChart].forEach(c => {
    if (c) { try { c.resize(); } catch(e){} }
  });
});
"""
if 'window.addEventListener(\'resize\'' not in code:
    code += '\n' + resize_hook

# Ensure loadData calls initOntologyDashboardCharts
if 'initOntologyDashboardCharts();' not in code[code.find('async function loadData'):code.find('async function loadData') + 800]:
    code = code.replace('populateReaderSelect();', 'populateReaderSelect();\n    initOntologyDashboardCharts();')

with open('app.js', 'w', encoding='utf-8') as f:
    f.write(code)

print("Applied fix successfully!")
