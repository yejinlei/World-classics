# scripts/apply_dashboard_upgrade.py
with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

start_marker = '<div id="tab-dashboard" class="tab-content space-y-8">'
end_marker = '<!-- Tab 2: Ontology Explorer -->'

new_dashboard_html = '''<div id="tab-dashboard" class="tab-content space-y-6">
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
          <div id="chart-publisher" style="height: 320px;"></div>
        </div>

        <div class="glass-panel p-6 rounded-2xl space-y-4">
          <h3 class="text-base font-bold text-white flex items-center font-cinzel">
            <i class="fa-solid fa-chart-simple text-indigo-400 mr-2"></i>代表作中英文规模对照 (Top 8)
          </h3>
          <div id="chart-length" style="height: 320px;"></div>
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
          <div id="chart-ontology-genres" style="height: 320px;"></div>
        </div>

        <div class="glass-panel p-6 rounded-2xl space-y-4">
          <div class="flex items-center justify-between">
            <h3 class="text-base font-bold text-white flex items-center font-cinzel">
              <i class="fa-solid fa-compass-drafting text-pink-400 mr-2"></i>8 大核心哲学与美学主题热度
            </h3>
            <span class="text-xs text-slate-400 font-mono">南丁格尔玫瑰图</span>
          </div>
          <div id="chart-ontology-themes" style="height: 320px;"></div>
        </div>
      </div>

      <!-- Charts Row 3: Chronotopes Radar & Epochs Area Stream -->
      <div class="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <div class="glass-panel p-6 rounded-2xl space-y-4">
          <div class="flex items-center justify-between">
            <h3 class="text-base font-bold text-white flex items-center font-cinzel">
              <i class="fa-solid fa-globe text-purple-400 mr-2"></i>巴赫金文学时空体 (Chronotope) 叙事分布
            </h3>
            <span class="text-xs text-slate-400 font-mono">叙事拓扑维度</span>
          </div>
          <div id="chart-ontology-chronotopes" style="height: 320px;"></div>
        </div>

        <div class="glass-panel p-6 rounded-2xl space-y-4">
          <div class="flex items-center justify-between">
            <h3 class="text-base font-bold text-white flex items-center font-cinzel">
              <i class="fa-solid fa-timeline text-emerald-400 mr-2"></i>跨世纪文学思潮演进与创作峰峦
            </h3>
            <span class="text-xs text-slate-400 font-mono">历史发生学</span>
          </div>
          <div id="chart-ontology-epochs" style="height: 320px;"></div>
        </div>
      </div>
    </div>

    '''

s_idx = html.find(start_marker)
e_idx = html.find(end_marker)

if s_idx != -1 and e_idx != -1:
    html = html[:s_idx] + new_dashboard_html + html[e_idx:]
    with open('index.html', 'w', encoding='utf-8') as f:
        f.write(html)
    print("Successfully applied full dashboard upgrade to index.html!")
else:
    print(f"Could not find markers: s_idx={s_idx}, e_idx={e_idx}")
