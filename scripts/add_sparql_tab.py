# scripts/add_sparql_tab.py
import re

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Check if tab-sparql already exists
if 'id="tab-sparql"' in html:
    print("tab-sparql already exists in index.html!")
else:
    # Build the rich tab-sparql HTML
    sparql_html = '''
    <!-- Tab 3: SPARQL Reasoning Sandbox -->
    <div id="tab-sparql" class="tab-content hidden space-y-6">
      <div class="glass-panel p-6 rounded-2xl flex flex-col md:flex-row items-start md:items-center justify-between gap-4">
        <div>
          <h2 class="text-xl font-bold text-white flex items-center font-cinzel">
            <i class="fa-solid fa-terminal text-amber-400 mr-2.5"></i>
            4×7×N 本体论 SPARQL 文学能力推理沙箱
          </h2>
          <p class="text-xs text-slate-400 mt-1">
            基于 W3C SPARQL 1.1 图查询标准，对 302 部名著知识图谱进行跨作家、跨流派、跨时空体的深度逻辑推理。
          </p>
        </div>
        <div class="flex items-center gap-2">
          <span class="px-2.5 py-1 rounded bg-slate-800 text-xs text-amber-300 font-mono border border-slate-700">
            <i class="fa-solid fa-database mr-1"></i>405 实体 / 1289 关系三元组
          </span>
          <button onclick="executeCurrentSparql()" class="px-4 py-2 rounded-lg bg-amber-500 hover:bg-amber-400 text-slate-950 font-bold text-xs flex items-center transition shadow-lg shadow-amber-500/20">
            <i class="fa-solid fa-play mr-1.5"></i>运行 SPARQL 推理
          </button>
        </div>
      </div>

      <div class="grid grid-cols-1 lg:grid-cols-12 gap-6">
        <!-- Left: 7 Competency Questions List -->
        <div class="lg:col-span-4 glass-panel p-5 rounded-2xl space-y-3">
          <h3 class="text-sm font-bold text-slate-200 flex items-center uppercase tracking-wider font-mono">
            <i class="fa-solid fa-clipboard-question text-indigo-400 mr-2"></i>
            7 大核心文学能力问题 (CQs)
          </h3>
          <p class="text-xs text-slate-400 pb-2 border-b border-slate-800">
            点击预置经典文学本体问题，自动载入 SPARQL 查询语句：
          </p>
          <div id="cq-list" class="space-y-2 max-h-[600px] overflow-y-auto pr-1">
            <!-- Dynamically populated -->
          </div>
        </div>

        <!-- Right: SPARQL Query Editor & Reasoning Output -->
        <div class="lg:col-span-8 space-y-6">
          <!-- Editor -->
          <div class="glass-panel p-5 rounded-2xl space-y-3">
            <div class="flex items-center justify-between">
              <div class="flex items-center space-x-2">
                <span class="text-xs text-amber-400 font-mono font-bold">SPARQL 1.1 查询终端</span>
                <span id="active-cq-badge" class="px-2 py-0.5 rounded text-[10px] bg-indigo-500/20 text-indigo-300 font-mono">CQ1</span>
              </div>
              <button onclick="resetDefaultSparql()" class="text-xs text-slate-400 hover:text-white transition">
                <i class="fa-solid fa-rotate-right mr-1"></i>重置
              </button>
            </div>
            <textarea id="sparql-editor" class="w-full h-44 p-3 rounded-xl bg-slate-950 border border-slate-800 text-amber-200 font-mono text-xs leading-relaxed focus:border-amber-500 focus:outline-none focus:ring-1 focus:ring-amber-500" spellcheck="false"></textarea>
          </div>

          <!-- Reasoning Output Table -->
          <div class="glass-panel p-5 rounded-2xl space-y-3">
            <div class="flex items-center justify-between border-b border-slate-800 pb-3">
              <h4 class="text-sm font-bold text-white flex items-center font-cinzel">
                <i class="fa-solid fa-project-diagram text-amber-400 mr-2"></i>
                知识图谱推理结果 (Reasoning Results)
              </h4>
              <span id="sparql-result-count" class="text-xs text-slate-400 font-mono">0 个命中实体</span>
            </div>
            <div id="sparql-result-body" class="overflow-x-auto min-h-[220px]">
              <!-- Populated by JS -->
            </div>
          </div>
        </div>
      </div>
    </div>
'''
    # Insert before Tab 4 (tab-catalog or tab-reader)
    if '<div id="tab-catalog"' in html:
        html = html.replace('<div id="tab-catalog"', sparql_html + '\n    <div id="tab-catalog"', 1)
        with open('index.html', 'w', encoding='utf-8') as f:
            f.write(html)
        print("Successfully added tab-sparql to index.html!")
    else:
        print("Could not find tab-catalog to insert tab-sparql.")
