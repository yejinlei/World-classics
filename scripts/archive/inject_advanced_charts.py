import json
import re

# 1. Load advanced stats
with open('data/advanced_dashboard_stats.json', 'r', encoding='utf-8') as f:
    adv_data = json.load(f)
adv_json_str = json.dumps(adv_data, ensure_ascii=False)

# 2. Update index.html
with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

new_charts_html = """
      <!-- Charts Row 4: Top Authors Bar & Geocultural Treemap -->
      <div class="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <div class="glass-panel p-6 rounded-2xl space-y-4">
          <div class="flex items-center justify-between">
            <h3 class="text-base font-bold text-white flex items-center font-cinzel">
              <i class="fa-solid fa-trophy text-amber-400 mr-2"></i>世界文学巨匠创作丰碑 Top 10
            </h3>
            <span class="text-xs text-slate-400 font-mono">典藏部数与字数</span>
          </div>
          <div id="chart-top-authors" style="height: 340px;"></div>
        </div>

        <div class="glass-panel p-6 rounded-2xl space-y-4">
          <div class="flex items-center justify-between">
            <h3 class="text-base font-bold text-white flex items-center font-cinzel">
              <i class="fa-solid fa-map-location-dot text-emerald-400 mr-2"></i>全球文学地缘与文化圈层版图
            </h3>
            <span class="text-xs text-slate-400 font-mono">地域发生学 (Treemap)</span>
          </div>
          <div id="chart-geocultural-treemap" style="height: 340px;"></div>
        </div>
      </div>

      <!-- Charts Row 5: Bilingual Scatter & Literary Form Spectrum -->
      <div class="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <div class="glass-panel p-6 rounded-2xl space-y-4">
          <div class="flex items-center justify-between">
            <h3 class="text-base font-bold text-white flex items-center font-cinzel">
              <i class="fa-solid fa-atom text-cyan-400 mr-2"></i>中英语篇膨胀率与翻译稠密度散点图
            </h3>
            <span class="text-xs text-slate-400 font-mono">302部全景坐标 (万字/万词)</span>
          </div>
          <div id="chart-bilingual-scatter" style="height: 340px;"></div>
        </div>

        <div class="glass-panel p-6 rounded-2xl space-y-4">
          <div class="flex items-center justify-between">
            <h3 class="text-base font-bold text-white flex items-center font-cinzel">
              <i class="fa-solid fa-layer-group text-purple-400 mr-2"></i>叙事体裁形态与经典文体谱系
            </h3>
            <span class="text-xs text-slate-400 font-mono">结构主义体裁</span>
          </div>
          <div id="chart-literary-forms" style="height: 340px;"></div>
        </div>
      </div>
"""

# Insert after Row 3 in index.html
anchor = '<!-- Charts Row 3: Chronotopes Radar & Epochs Area Stream -->'
if anchor in html and 'chart-top-authors' not in html:
    # Find the closing </div> of Row 3
    pos_row3 = html.find(anchor)
    pos_closing = html.find('</div>\n      </div>', pos_row3)
    if pos_closing != -1:
        insert_point = pos_closing + len('</div>\n      </div>')
        html = html[:insert_point] + '\n' + new_charts_html + html[insert_point:]
        print("Inserted Row 4 and Row 5 into index.html")

# Update cache buster
html = re.sub(r'app\.js\?v=[^"\'\s>]+', 'app.js?v=20261129_V11_MEGA_CHARTS', html)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)

# 3. Update app.js
with open('app.js', 'r', encoding='utf-8') as f:
    app_js = f.read()

# Add DEFAULT_ADVANCED_STATS
if 'const DEFAULT_ADVANCED_STATS =' not in app_js:
    app_js = f"const DEFAULT_ADVANCED_STATS = {adv_json_str};\n\n" + app_js

# Add rendering code inside initOntologyDashboardCharts
advanced_charts_render_code = """
  // ==========================================
  // Chart 5: Top 10 Literary Master Authors
  // ==========================================
  const advStats = DEFAULT_ADVANCED_STATS;
  const domAuthors = document.getElementById("chart-top-authors");
  if (domAuthors && advStats && advStats.top_authors) {
    try {
      if (!window.g_chartTopAuthors) window.g_chartTopAuthors = echarts.init(domAuthors);
      const authors = [...advStats.top_authors].reverse();
      window.g_chartTopAuthors.setOption({
        backgroundColor: 'transparent',
        tooltip: {
          trigger: 'axis',
          axisPointer: { type: 'shadow' },
          formatter: (p) => {
            const d = authors[p[0].dataIndex];
            return `<strong>${d.name}</strong><br/>收录作品: <span style="color:#f59e0b">${d.count} 部</span><br/>中文总字数: <span style="color:#38bdf8">${d.chars} 万字</span>`;
          }
        },
        grid: { left: '3%', right: '12%', bottom: '3%', top: '5%', containLabel: true },
        xAxis: {
          type: 'value',
          name: '部数',
          axisLabel: { color: '#94a3b8', fontSize: 10 },
          splitLine: { lineStyle: { color: '#1e293b' } }
        },
        yAxis: {
          type: 'category',
          data: authors.map(a => a.name),
          axisLabel: { color: '#e2e8f0', fontSize: 11 },
          axisLine: { lineStyle: { color: '#334155' } }
        },
        series: [{
          name: '收录部数',
          type: 'bar',
          data: authors.map(a => a.count),
          itemStyle: {
            borderRadius: [0, 6, 6, 0],
            color: new echarts.graphic.LinearGradient(0, 0, 1, 0, [
              { offset: 0, color: '#f59e0b' },
              { offset: 1, color: '#ef4444' }
            ])
          },
          label: {
            show: true,
            position: 'right',
            color: '#fcd34d',
            fontSize: 10,
            formatter: '{c} 部'
          }
        }]
      });
      window.g_chartTopAuthors.resize();
    } catch(err) { console.error('Error rendering top authors chart:', err); }
  }

  // ==========================================
  // Chart 6: Geocultural Spheres Treemap
  // ==========================================
  const domTreemap = document.getElementById("chart-geocultural-treemap");
  if (domTreemap && advStats && advStats.treemap_data) {
    try {
      if (!window.g_chartTreemap) window.g_chartTreemap = echarts.init(domTreemap);
      window.g_chartTreemap.setOption({
        backgroundColor: 'transparent',
        tooltip: {
          formatter: (p) => {
            return `<strong>${p.name}</strong><br/>名著典藏: <span style="color:#10b981">${p.value} 部</span>`;
          }
        },
        series: [{
          name: '地缘圈层',
          type: 'treemap',
          visibleMin: 1,
          label: {
            show: true,
            formatter: '{b}\\n{c}部',
            fontSize: 11,
            color: '#ffffff'
          },
          upperLabel: {
            show: true,
            height: 24,
            color: '#f8fafc',
            backgroundColor: '#0f172a'
          },
          itemStyle: {
            borderColor: '#020617',
            borderWidth: 2,
            gapWidth: 2
          },
          levels: [
            {
              itemStyle: { borderWidth: 0, gapWidth: 4 }
            },
            {
              itemStyle: { gapWidth: 2 },
              colorMappingBy: 'value',
              color: ['#047857', '#0284c7', '#7c3aed', '#db2777', '#d97706', '#475569']
            }
          ],
          data: advStats.treemap_data
        }]
      });
      window.g_chartTreemap.resize();
    } catch(err) { console.error('Error rendering treemap chart:', err); }
  }

  // ==========================================
  // Chart 7: Bilingual Scatter Plot
  // ==========================================
  const domScatter = document.getElementById("chart-bilingual-scatter");
  if (domScatter && advStats && advStats.scatter_data) {
    try {
      if (!window.g_chartScatter) window.g_chartScatter = echarts.init(domScatter);
      window.g_chartScatter.setOption({
        backgroundColor: 'transparent',
        tooltip: {
          formatter: (p) => {
            const v = p.value;
            return `<strong>《${v[3]}》</strong> (${v[4]})<br/>大系: <span style="color:#38bdf8">${v[5]}</span><br/>中文字数: ${v[0]} 万字<br/>英文词数: ${v[1]} 万词<br/>章节数: ${v[2]} 章`;
          }
        },
        grid: { left: '4%', right: '8%', bottom: '10%', top: '10%', containLabel: true },
        xAxis: {
          name: '中文规模 (万字)',
          type: 'value',
          axisLabel: { color: '#94a3b8', fontSize: 10 },
          splitLine: { lineStyle: { color: '#1e293b' } }
        },
        yAxis: {
          name: '英文规模 (万词)',
          type: 'value',
          axisLabel: { color: '#94a3b8', fontSize: 10 },
          splitLine: { lineStyle: { color: '#1e293b' } }
        },
        series: [{
          name: '名著双语分布',
          type: 'scatter',
          symbolSize: (data) => Math.min(24, Math.max(6, data[2] * 0.8)),
          data: advStats.scatter_data,
          itemStyle: {
            color: (params) => {
              const cat = params.value[5];
              if (cat === '综合名篇大系') return 'rgba(245, 158, 11, 0.75)';
              if (cat === '社会文化大系') return 'rgba(59, 130, 246, 0.75)';
              if (cat === '悬疑冒险大系') return 'rgba(168, 85, 247, 0.75)';
              return 'rgba(236, 72, 153, 0.75)';
            },
            borderColor: '#ffffff',
            borderWidth: 0.5
          }
        }]
      });
      window.g_chartScatter.resize();
    } catch(err) { console.error('Error rendering scatter chart:', err); }
  }

  // ==========================================
  // Chart 8: Literary Forms Doughnut
  // ==========================================
  const domForms = document.getElementById("chart-literary-forms");
  if (domForms && advStats && advStats.forms_data) {
    try {
      if (!window.g_chartForms) window.g_chartForms = echarts.init(domForms);
      window.g_chartForms.setOption({
        backgroundColor: 'transparent',
        tooltip: { trigger: 'item', formatter: '{b}: {c} 部 ({d}%)' },
        legend: {
          orient: 'vertical',
          right: '5%',
          top: 'center',
          textStyle: { color: '#94a3b8', fontSize: 10 }
        },
        series: [{
          name: '体裁形态',
          type: 'pie',
          radius: ['45%', '72%'],
          center: ['35%', '50%'],
          avoidLabelOverlap: false,
          itemStyle: {
            borderRadius: 6,
            borderColor: '#020617',
            borderWidth: 2
          },
          label: { show: false },
          emphasis: {
            label: {
              show: true,
              fontSize: 12,
              fontWeight: 'bold',
              color: '#ffffff',
              formatter: '{b}\\n{c}部'
            }
          },
          data: advStats.forms_data.map((item, idx) => {
            const colors = ['#8b5cf6', '#3b82f6', '#10b981', '#f59e0b', '#ec4899'];
            return {
              value: item.value,
              name: item.name,
              itemStyle: { color: colors[idx % colors.length] }
            };
          })
        }]
      });
      window.g_chartForms.resize();
    } catch(err) { console.error('Error rendering forms chart:', err); }
  }
"""

# Insert inside initOntologyDashboardCharts right before the closing brace
if 'chart-top-authors' not in app_js:
    # Find the end of initOntologyDashboardCharts
    fn_start = app_js.find('async function initOntologyDashboardCharts()')
    fn_end = app_js.find('async function initDedicatedGraphStudio', fn_start)
    # The last closing brace before fn_end
    last_brace = app_js.rfind('}', fn_start, fn_end)
    app_js = app_js[:last_brace] + '\n' + advanced_charts_render_code + '\n' + app_js[last_brace:]
    print("Injected advanced charts into app.js")

# Update resize hook
app_js = app_js.replace(
    '[g_chartGenre, g_chartTheme, g_chartChrono, g_chartEpoch, g_dedicatedGraphChart, g_ontologyGraphChart]',
    '[g_chartGenre, g_chartTheme, g_chartChrono, g_chartEpoch, g_chartTopAuthors, g_chartTreemap, g_chartScatter, g_chartForms, g_dedicatedGraphChart, g_ontologyGraphChart]'
)

with open('app.js', 'w', encoding='utf-8') as f:
    f.write(app_js)

print("Saved updated app.js with 10 Mega Charts!")
