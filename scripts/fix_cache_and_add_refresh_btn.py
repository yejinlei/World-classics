# scripts/fix_cache_and_add_refresh_btn.py
with open('app.js', 'r', encoding='utf-8') as f:
    js = f.read()

# 1. Update loadAndRenderReader to bypass memory cache and force network fetch
old_fetch_logic = '''  if (g_cachedReaderData[bookId]) {
    updateChapterDropdown();
    renderCurrentReaderContent();
    return;
  }
  
  try {
    const res = await fetch(`data/reader/${bookId}.json?v=${Date.now()}`);
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    const data = await res.json();
    g_cachedReaderData[bookId] = data;'''

new_fetch_logic = '''  // Force bypass memory and disk cache
  try {
    const res = await fetch(`data/reader/${bookId}.json?_t=${Date.now()}_${Math.random()}`, {
      cache: "no-store",
      headers: { "Cache-Control": "no-cache, no-store, must-revalidate" }
    });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    const data = await res.json();
    g_cachedReaderData[bookId] = data;'''

if old_fetch_logic in js:
    js = js.replace(old_fetch_logic, new_fetch_logic, 1)
    print("Replaced fetch logic in app.js successfully!")
else:
    print("Warning: old_fetch_logic pattern not found directly, checking...")

# Add forceRefreshReaderData global function
force_refresh_func = '''
function forceRefreshReaderData() {
  g_cachedReaderData = {};
  if (g_currentReaderBookId) {
    loadAndRenderReader(g_currentReaderBookId);
  }
}
'''
if 'forceRefreshReaderData' not in js:
    js += force_refresh_func
    with open('app.js', 'w', encoding='utf-8') as f:
        f.write(js)
    print("Added forceRefreshReaderData to app.js!")

# 2. Update index.html to add Force Sync button in reader header
with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Add button near reader controls
old_controls = '''            <div class="flex items-center space-x-1 bg-slate-900 p-1 rounded-lg border border-slate-800">
              <button onclick="setReaderMode('bilingual')" id="btn-mode-bilingual" class="reader-mode-btn active px-3 py-1 rounded text-xs font-semibold bg-amber-500 text-slate-950 transition">双语对照</button>
              <button onclick="setReaderMode('zh')" id="btn-mode-zh" class="reader-mode-btn px-3 py-1 rounded text-xs font-medium text-slate-300 hover:text-white transition">中文纯读</button>
              <button onclick="setReaderMode('en')" id="btn-mode-en" class="reader-mode-btn px-3 py-1 rounded text-xs font-medium text-slate-300 hover:text-white transition">英文纯读</button>
            </div>'''

new_controls = '''            <div class="flex items-center space-x-1 bg-slate-900 p-1 rounded-lg border border-slate-800">
              <button onclick="setReaderMode('bilingual')" id="btn-mode-bilingual" class="reader-mode-btn active px-3 py-1 rounded text-xs font-semibold bg-amber-500 text-slate-950 transition">双语对照</button>
              <button onclick="setReaderMode('zh')" id="btn-mode-zh" class="reader-mode-btn px-3 py-1 rounded text-xs font-medium text-slate-300 hover:text-white transition">中文纯读</button>
              <button onclick="setReaderMode('en')" id="btn-mode-en" class="reader-mode-btn px-3 py-1 rounded text-xs font-medium text-slate-300 hover:text-white transition">英文纯读</button>
            </div>
            <button onclick="forceRefreshReaderData()" title="强制刷新云端最新严格对齐正文" class="px-2.5 py-1.5 rounded-lg bg-slate-800 hover:bg-slate-700 text-amber-400 text-xs font-mono border border-slate-700 transition flex items-center">
              <i class="fa-solid fa-arrows-rotate mr-1"></i>重载最新
            </button>'''

if old_controls in html:
    html = html.replace(old_controls, new_controls, 1)
    print("Added refresh button to index.html successfully!")

# Bump cache buster in index.html
html = html.replace('v=20261129_11', 'v=20261129_PERFECT_SYNC')
html = html.replace('v=20261129_10', 'v=20261129_PERFECT_SYNC')
html = html.replace('v=20261129_09', 'v=20261129_PERFECT_SYNC')
html = html.replace('v=20261129_08', 'v=20261129_PERFECT_SYNC')

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)
print("Updated cache buster in index.html to v=20261129_PERFECT_SYNC!")
