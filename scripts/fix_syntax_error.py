# scripts/fix_syntax_error.py
import re

with open('app.js', 'r', encoding='utf-8') as f:
    text = f.read()

# Fix switchTab
new_switch = """function switchTab(tabId) {
  g_activeTab = tabId;
  document.querySelectorAll(".tab-content").forEach(el => el.classList.add("hidden"));
  const activeEl = document.getElementById(`tab-${tabId}`);
  if (activeEl) activeEl.classList.remove("hidden");

  if (tabId === 'dashboard') {
    renderCharts();
    setTimeout(initOntologyDashboardCharts, 50);
  } else if (tabId === 'graph') {
    setTimeout(initDedicatedGraphStudio, 50);
  } else if (tabId === 'ontology') {
    setTimeout(initOntologyGraph, 50);
  } else if (tabId === 'sparql') {
    setTimeout(initSparqlModule, 50);
  } else if (tabId === 'catalog') {
    filterAndRenderCatalog();
  } else if (tabId === 'reader') {
    loadAndRenderReader(g_currentReaderBookId);
  }
}"""

# Replace the entire broken switchTab function
pattern = r'function switchTab\(tabId\) \{[\s\S]*?else if \(tabId === \'reader\'\) loadAndRenderReader\(g_currentReaderBookId\);\s*\}'

text = re.sub(pattern, new_switch, text, count=1)

with open('app.js', 'w', encoding='utf-8') as f:
    f.write(text)

print("Fixed app.js syntax error!")
