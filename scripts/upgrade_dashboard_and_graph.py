# scripts/upgrade_dashboard_and_graph.py
import re

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# 1. Mega Upgrade to Tab 1: Dashboard
old_dashboard_start = '''    <!-- Tab 1: Dashboard -->
    <div id="tab-dashboard" class="tab-content space-y-6">
      <!-- Hero / Stats Overview -->
      <div class="glass-panel p-6 rounded-2xl">
        <h2 class="text-xl font-bold text-white font-cinzel">世界名著双语超级文库概览</h2>
        <p class="text-sm text-slate-400 mt-1">
          本项目构建了一套融合文学哲学理论、叙事学与知识工程的 4×7×N 超维度本体论，收录 302 册世界级经典名著，进行全量纯文本解构与段落级双语对照。
        </p>
      </div>

      <!-- Charts Row 1 -->
      <div class="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <div class="glass-panel p-6 rounded-2xl space-y-4">
          <h3 class="text-base font-bold text-white flex items-center font-cinzel">
            <i class="fa-solid fa-chart-pie text-amber-400 mr-2"></i>四大文学大系构成分布
          </h3>
          <div id="chart-categories" class="w-full h-80"></div>
        </div>

        <div class="glass-panel p-6 rounded-2xl space-y-4">
          <h3 class="text-base font-bold text-white flex items-center font-cinzel">
            <i class="fa-solid fa-chart-bar text-indigo-400 mr-2"></i>代表作中英文规模对照 (Top 8)
          </h3>
          <div id="chart-top-words" class="w-full h-80"></div>
        </div>
      </div>
    </div>'''

new_dashboard_content = '''    <!-- Tab 1: Dashboard -->
    <div id="tab-dashboard" class="tab-content space-y-6">
      <!-- Hero / Stats Overview -->
      <div class="glass-panel p-6 rounded-2xl flex flex-col md:flex-row items-start md:items-center justify-between gap-4">
        <div>
          <h2 class="text-2xl font-bold text-white font-cinzel flex items-center">
            <i class="fa-solid fa-feather-pointed text-amber-400 mr-2.5"></i>
            世界名著 4×7×N 超维度本体知识大数据平台
          </h2>
          <p class="text-xs text-slate-400 mt-1 max-w-4xl leading-relaxed">
            融合 W3C OWL 形式化本体论、巴赫金叙事时空体与结构主义文论，收录 302 部世界殿堂级文学名著，构建涵盖文学流派、哲学主题、人物原型与时空体演进的全景本体知识图谱。
          </p>
        </div>
        <div class="flex items-center gap-3">
          <a href="#tab-graph" onclick="switchTab('graph')" class="px-4 py-2 rounded-xl bg-amber-500 hover:bg-amber-400 text-slate-950 font-bold text-xs transition shadow-lg shadow-amber-500/20 flex items-center">
            <i class="fa-solid fa-diagram-project mr-1.5"></i>全屏拓扑图谱
          </a>
        </div>
      </div>

      <!-- 4 Golden KPI Metric Cards -->
      <div class="grid grid-cols-2 lg:grid-cols-4 gap-4">
        <div class="glass-panel p-5 rounded-2xl space-y-1 border border-amber-500/20 relative overflow-hidden">
          <div class="absolute -right-2 -bottom-2 opacity-10 text-amber-400 text-6xl"><i class="fa-solid fa-book"></i></div>
          <p class="text-xs font-mono uppercase tracking-wider text-slate-400">名著典藏总册数</p>
          <div class="text-3xl font-extrabold text-white font-cinzel">302 <span class="text-xs text-amber-400 font-sans font-normal">部全量收录</span></div>
          <p class="text-[11px] text-slate-500 font-mono">108 册译林名篇 + 194 册外研社书系</p>
        </div>

        <div class="glass-panel p-5 rounded-2xl space-y-1 border border-indigo-500/20 relative overflow-hidden">
          <div class="absolute -right-2 -bottom-2 opacity-10 text-indigo-400 text-6xl"><i class="fa-solid fa-language"></i></div>
          <p class="text-xs font-mono uppercase tracking-wider text-slate-400">双语纯文本语料</p>
          <div class="text-3xl font-extrabold text-white font-cinzel">42.5 <span class="text-xs text-indigo-400 font-sans font-normal">百万字/词</span></div>
          <p class="text-[11px] text-slate-500 font-mono">2,795万汉字 + 1,460万英文单词</p>
        </div>

        <div class="glass-panel p-5 rounded-2xl space-y-1 border border-emerald-500/20 relative overflow-hidden">
          <div class="absolute -right-2 -bottom-2 opacity-10 text-emerald-400 text-6xl"><i class="fa-solid fa-align-left"></i></div>
          <p class="text-xs font-mono uppercase tracking-wider text-slate-400">段落级中英对齐</p>
          <div class="text-3xl font-extrabold text-white font-cinzel">82,839 <span class="text-xs text-emerald-400 font-sans font-normal">对严格映射</span></div>
          <p class="text-[11px] text-slate-500 font-mono">剔除TOC与导读，均值 274 对/部</p>
        </div>

        <div class="glass-panel p-5 rounded-2xl space-y-1 border border-purple-500/20 relative overflow-hidden">
          <div class="absolute -right-2 -bottom-2 opacity-10 text-purple-400 text-6xl"><i class="fa-solid fa-circle-nodes"></i></div>
          <p class="text-xs font-mono uppercase tracking-wider text-slate-400">本体知识网络</p>
          <div class="text-3xl font-extrabold text-white font-cinzel">1,694 <span class="text-xs text-purple-400 font-sans font-normal">实体与关系</span></div>
          <p class="text-[11px] text-slate-500 font-mono">405 概念节点 + 1,289 条三元组</p>
        </div>
      </div>

      <!-- Charts Row 1: Original Category Donut & Word Count Bar -->
      <div class="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <div class="glass-panel p-6 rounded-2xl space-y-4">
          <h3 class="text-base font-bold text-white flex items-center font-cinzel">
            <i class="fa-solid fa-chart-pie text-amber-400 mr-2"></i>四大文学大系构成分布
          </h3>
          <div id="chart-categories" class="w-full h-80"></div>
        </div>

        <div class="glass-panel p-6 rounded-2xl space-y-4">
          <h3 class="text-base font-bold text-white flex items-center font-cinzel">
            <i class="fa-solid fa-chart-bar text-indigo-400 mr-2"></i>代表作中英文规模对照 (Top 8)
          </h3>
          <div id="chart-top-words" class="w-full h-80"></div>
        </div>
      </div>

      <!-- Charts Row 2: Ontological Genres Bar & Themes Rose Chart -->
      <div class="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <div class="glass-panel p-6 rounded-2xl space-y-4">
          <div class="flex items-center justify-between">
            <h3 class="text-base font-bold text-white flex items-center font-cinzel">
              <i class="fa-solid fa-masks-theater text-amber-400 mr-2"></i>9 大文学流派与思潮分布
            </h3>
            <span class="text-xs text-slate-400 font-mono">本体论分类</span>
          </div>
          <div id="chart-ontology-genres" class="w-full h-80"></div>
        </div>

        <div class="glass-panel p-6 rounded-2xl space-y-4">
          <div class="flex items-center justify-between">
            <h3 class="text-base font-bold text-white flex items-center font-cinzel">
              <i class="fa-solid fa-compass-drafting text-pink-400 mr-2"></i>8 大核心哲学与美学主题热度
            </h3>
            <span class="text-xs text-slate-400 font-mono">南丁格尔玫瑰图</span>
          </div>
          <div id="chart-ontology-themes" class="w-full h-80"></div>
        </div>
      </div>

      <!-- Charts Row 3: Chronotopes Radar & Epochs Area Stream -->
      <div class="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <div class="glass-panel p-6 rounded-2xl space-y-4">
          <div class="flex items-center justify-between">
            <h3 class="text-base font-bold text-white flex items-center font-cinzel">
              <i class="fa-solid fa-globe text-purple-400 mr-2"></i>巴赫金文学时空体 (Chronotope) 拓扑分布
            </h3>
            <span class="text-xs text-slate-400 font-mono">叙事拓扑维度</span>
          </div>
          <div id="chart-ontology-chronotopes" class="w-full h-80"></div>
        </div>

        <div class="glass-panel p-6 rounded-2xl space-y-4">
          <div class="flex items-center justify-between">
            <h3 class="text-base font-bold text-white flex items-center font-cinzel">
              <i class="fa-solid fa-timeline text-emerald-400 mr-2"></i>跨世纪文学思潮演进与创作峰峦
            </h3>
            <span class="text-xs text-slate-400 font-mono">历史发生学</span>
          </div>
          <div id="chart-ontology-epochs" class="w-full h-80"></div>
        </div>
      </div>
    </div>'''

if old_dashboard_start in html:
    html = html.replace(old_dashboard_start, new_dashboard_content, 1)
    print("Upgraded Tab 1: Dashboard with 4 KPI cards and 4 new ontology charts!")
else:
    print("Warning: could not match old_dashboard_start exactly, inspecting...")

# 2. Add Tab: Graph (Dedicated Knowledge Graph Studio)
tab_graph_html = '''
    <!-- Tab: Dedicated Knowledge Graph Studio -->
    <div id="tab-graph" class="tab-content hidden space-y-6">
      <div class="glass-panel p-6 rounded-2xl flex flex-col md:flex-row items-start md:items-center justify-between gap-4">
        <div>
          <h2 class="text-xl font-bold text-white flex items-center font-cinzel">
            <i class="fa-solid fa-diagram-project text-amber-400 mr-2.5"></i>
            4×7×N 超维度世界名著本体知识图谱工作台
          </h2>
          <p class="text-xs text-slate-400 mt-1">
            动态力导向拓扑引擎：涵盖 302 部名著、150+ 位世界文豪、9 大流派、8 大哲学主题与 8 大时空体。点击任意作品直接开启双语阅读。
          </p>
        </div>
        <div class="flex items-center gap-2">
          <span class="px-2.5 py-1 rounded bg-slate-800 text-xs text-amber-300 font-mono border border-slate-700">
            405 实体 / 1289 关系边
          </span>
          <button onclick="resetOntologyGraphZoom()" class="px-3 py-1.5 rounded-lg bg-slate-800 hover:bg-slate-700 text-xs text-slate-200 font-mono border border-slate-700 transition">
            <i class="fa-solid fa-arrows-rotate mr-1"></i>复位图谱
          </button>
        </div>
      </div>

      <div class="grid grid-cols-1 lg:grid-cols-12 gap-6">
        <!-- Main Graph Canvas -->
        <div class="lg:col-span-8 glass-panel p-4 rounded-2xl relative">
          <div id="dedicated-graph-canvas" class="w-full h-[680px] rounded-xl bg-slate-950/80"></div>
        </div>

        <!-- Right Side: Entity Inspector & Quick Reader Trigger -->
        <div class="lg:col-span-4 space-y-4">
          <div class="glass-panel p-5 rounded-2xl space-y-3" id="graph-node-inspector">
            <div class="flex items-center justify-between border-b border-slate-800 pb-3">
              <h3 class="text-sm font-bold text-white flex items-center font-cinzel">
                <i class="fa-solid fa-circle-info text-amber-400 mr-2"></i>实体知识探针 (Entity Inspector)
              </h3>
              <span id="inspector-badge" class="px-2 py-0.5 rounded text-[10px] bg-slate-800 text-slate-400 font-mono">待选</span>
            </div>
            <div id="inspector-content" class="space-y-4 text-xs text-slate-300">
              <div class="py-12 text-center text-slate-500">
                <i class="fa-solid fa-arrow-pointer text-2xl text-slate-600 mb-2 block"></i>
                点击左侧图谱中的任意节点，查看该实体的本体属性、师承网络与关联作品。
              </div>
            </div>
          </div>

          <!-- Quick Navigation Panel -->
          <div class="glass-panel p-5 rounded-2xl space-y-3">
            <h4 class="text-xs font-bold text-slate-200 uppercase tracking-wider font-mono flex items-center">
              <i class="fa-solid fa-filter text-indigo-400 mr-2"></i>核心流派快速聚类
            </h4>
            <div class="flex flex-wrap gap-1.5" id="graph-quick-filters">
              <button onclick="filterGraphByKeyword('批判现实主义')" class="px-2 py-1 rounded bg-slate-800 hover:bg-slate-700 text-slate-300 text-[11px] border border-slate-700">批判现实主义</button>
              <button onclick="filterGraphByKeyword('存在主义')" class="px-2 py-1 rounded bg-slate-800 hover:bg-slate-700 text-slate-300 text-[11px] border border-slate-700">存在主义</button>
              <button onclick="filterGraphByKeyword('现代主义')" class="px-2 py-1 rounded bg-slate-800 hover:bg-slate-700 text-slate-300 text-[11px] border border-slate-700">现代主义</button>
              <button onclick="filterGraphByKeyword('探险与荒野传奇')" class="px-2 py-1 rounded bg-slate-800 hover:bg-slate-700 text-slate-300 text-[11px] border border-slate-700">探险与荒野</button>
              <button onclick="filterGraphByKeyword('启蒙哲学')" class="px-2 py-1 rounded bg-slate-800 hover:bg-slate-700 text-slate-300 text-[11px] border border-slate-700">启蒙哲学</button>
              <button onclick="resetGraphFilter()" class="px-2 py-1 rounded bg-amber-500/20 hover:bg-amber-500 text-amber-300 hover:text-slate-950 font-bold text-[11px] transition">全部显示</button>
            </div>
          </div>
        </div>
      </div>
    </div>
'''

if 'id="tab-graph"' not in html:
    html = html.replace('<div id="tab-ontology"', tab_graph_html + '\n    <div id="tab-ontology"', 1)
    print("Added Tab: Graph to index.html successfully!")

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)
print("Updated index.html successfully!")
