# scripts/sync_all_ontology_and_readers.py
import os
import json
import re

print("=== Step 1: Loading updated books_web.json ===")
with open('data/books_web.json', 'r', encoding='utf-8') as f:
    web_data = json.load(f)
books = web_data['books']
book_map = {b['id']: b for b in books}

print(f"Loaded {len(books)} books.")

# 1. Update data/reader/*.json
print("=== Step 2: Updating reader files in data/reader/ ===")
reader_dir = 'data/reader'
updated_readers = 0
for b in books:
    rf_path = os.path.join(reader_dir, f"{b['id']}.json")
    if os.path.exists(rf_path):
        try:
            with open(rf_path, 'r', encoding='utf-8') as rf:
                rdata = json.load(rf)
            rdata['author'] = b['author_zh']
            rdata['author_en'] = b['author_en']
            with open(rf_path, 'w', encoding='utf-8') as rf:
                json.dump(rdata, rf, ensure_ascii=False, indent=2)
            updated_readers += 1
        except Exception as e:
            print(f"Error updating reader {b['id']}: {e}")

print(f"Updated {updated_readers} reader files with authoritative authors.")

# 2. Update data/catalog.json
print("=== Step 3: Updating data/catalog.json ===")
catalog_path = 'data/catalog.json'
if os.path.exists(catalog_path):
    with open(catalog_path, 'r', encoding='utf-8') as f:
        catalog = json.load(f)
    if isinstance(catalog, list):
        for item in catalog:
            bid = item.get('id')
            if bid in book_map:
                item['author_zh'] = book_map[bid]['author_zh']
                item['author_en'] = book_map[bid]['author_en']
        with open(catalog_path, 'w', encoding='utf-8') as f:
            json.dump(catalog, f, ensure_ascii=False, indent=2)
        print("Updated data/catalog.json successfully.")

# 3. Update data/graph_data.json and build author nodes & writtenBy edges
print("=== Step 4: Updating Knowledge Graph (graph_data.json) ===")
graph_path = 'data/graph_data.json'
if os.path.exists(graph_path):
    with open(graph_path, 'r', encoding='utf-8') as f:
        graph = json.load(f)
    
    # Update book nodes
    nodes = graph.get('nodes', [])
    author_nodes = {}
    
    for n in nodes:
        nid = n.get('id', '')
        if nid in book_map:
            b = book_map[nid]
            n['author'] = b['author_zh']
            n['author_en'] = b['author_en']
            azh = b['author_zh']
            if azh and azh not in author_nodes:
                author_nodes[azh] = {
                    'id': f"AUTHOR_{len(author_nodes)+1:03d}",
                    'name': azh,
                    'name_en': b['author_en'],
                    'category': '创作者',
                    'symbolSize': 26,
                    'desc': f"世界文学大师，代表作《{b['title_zh']}》等。"
                }
                
    # Update edges and nodes list
    existing_node_names = {n.get('name') for n in nodes}
    for aname, anode in author_nodes.items():
        if aname not in existing_node_names:
            nodes.append(anode)
            existing_node_names.add(aname)
            
    # Connect books to authors
    edges = graph.get('edges', [])
    existing_edges = {(e['source'], e['target']) for e in edges}
    
    for b in books:
        azh = b['author_zh']
        if azh in author_nodes:
            aid = author_nodes[azh]['id']
            edge_key = (aid, b['id'])
            if edge_key not in existing_edges:
                edges.append({
                    'source': aid,
                    'target': b['id'],
                    'relation': '创作了',
                    'lineStyle': {'curveness': 0.15, 'color': '#10b981'}
                })
                existing_edges.add(edge_key)

    graph['nodes'] = nodes
    graph['edges'] = edges
    
    with open(graph_path, 'w', encoding='utf-8') as f:
        json.dump(graph, f, ensure_ascii=False, indent=2)
    print(f"Updated graph_data.json: {len(nodes)} nodes, {len(edges)} relations.")

# 4. Update data/ontology_stats.json and app.js
print("=== Step 5: Updating ontology stats and app.js ===")
stats_path = 'data/ontology_stats.json'
with open(stats_path, 'r', encoding='utf-8') as f:
    stats = json.load(f)

stats['total_ontology_nodes'] = len(nodes)
stats['total_ontology_edges'] = len(edges)

with open(stats_path, 'w', encoding='utf-8') as f:
    json.dump(stats, f, ensure_ascii=False, indent=2)

# Update DEFAULT_ONTOLOGY_STATS in app.js
stats_json_str = json.dumps(stats, ensure_ascii=False, indent=2)
with open('app.js', 'r', encoding='utf-8') as f:
    app_code = f.read()

# Replace or insert DEFAULT_ONTOLOGY_STATS
if 'const DEFAULT_ONTOLOGY_STATS =' in app_code:
    app_code = re.sub(
        r'const DEFAULT_ONTOLOGY_STATS\s*=\s*\{[\s\S]*?\};',
        f'const DEFAULT_ONTOLOGY_STATS = {stats_json_str};',
        app_code,
        count=1
    )
else:
    app_code = f"const DEFAULT_ONTOLOGY_STATS = {stats_json_str};\n\n" + app_code

# Ensure initOntologyDashboardCharts is async and robust
dashboard_fn = """async function initOntologyDashboardCharts() {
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
}"""

# Replace in app.js
app_code = re.sub(
    r'(?:async\s+)?function\s+initOntologyDashboardCharts\s*\(\)\s*\{[\s\S]*?(?=(?:async\s+)?function\s+initDedicatedGraphStudio|\Z)',
    dashboard_fn + '\n\n',
    app_code
)

# Replace initDedicatedGraphStudio with async
app_code = app_code.replace('function initDedicatedGraphStudio() {', 'async function initDedicatedGraphStudio() {')

# Hook window resize
if "window.addEventListener('resize'" not in app_code:
    app_code += """
window.addEventListener('resize', () => {
  if (typeof echarts === 'undefined') return;
  [g_chartGenre, g_chartTheme, g_chartChrono, g_chartEpoch, g_dedicatedGraphChart, g_ontologyGraphChart].forEach(c => {
    if (c) { try { c.resize(); } catch(e){} }
  });
});
"""

# Make sure index.html uses updated cache buster
with open('app.js', 'w', encoding='utf-8') as f:
    f.write(app_code)

print("Saved updated app.js.")

# Update index.html script tag
with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

html = re.sub(r'app\.js\?v=[^"\'\s>]+', f'app.js?v=20261129_V10_AUTHOR_FIXED', html)
with open('index.html', 'w', encoding='utf-8') as f:
    html = html.replace('app.js"', f'app.js?v=20261129_V10_AUTHOR_FIXED"')
    f.write(html)

print("Updated index.html cache buster to 20261129_V10_AUTHOR_FIXED.")
print("=== All Synchronizations Completed Successfully! ===")
