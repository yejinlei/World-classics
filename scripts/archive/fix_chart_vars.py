with open('app.js', 'r', encoding='utf-8') as f:
    code = f.read()

# 1. Ensure all chart variables are declared at the top of the chart section
old_decl = """let g_ontologyStatsCache = null;
let g_chartGenre = null;
let g_chartTheme = null;
let g_chartChrono = null;
let g_chartEpoch = null;
let g_dedicatedGraphChart = null;"""

new_decl = """let g_ontologyStatsCache = null;
let g_chartGenre = null;
let g_chartTheme = null;
let g_chartChrono = null;
let g_chartEpoch = null;
let g_chartTopAuthors = null;
let g_chartTreemap = null;
let g_chartScatter = null;
let g_chartForms = null;
let g_dedicatedGraphChart = null;
let g_ontologyGraphChart = null;"""

if old_decl in code:
    code = code.replace(old_decl, new_decl)
    print("Replaced chart variable declarations.")
else:
    print("Warning: old_decl not matched exactly.")

# 2. Replace window.g_chartTopAuthors with g_chartTopAuthors
code = code.replace('window.g_chartTopAuthors', 'g_chartTopAuthors')
code = code.replace('window.g_chartTreemap', 'g_chartTreemap')
code = code.replace('window.g_chartScatter', 'g_chartScatter')
code = code.replace('window.g_chartForms', 'g_chartForms')

# 3. Bulletproof resize handler
old_resize = """window.addEventListener('resize', () => {
  if (typeof echarts === 'undefined') return;
  [g_chartGenre, g_chartTheme, g_chartChrono, g_chartEpoch, g_chartTopAuthors, g_chartTreemap, g_chartScatter, g_chartForms, g_dedicatedGraphChart, g_ontologyGraphChart].forEach(c => {
    if (c) { try { c.resize(); } catch(e){} }
  });
});"""

new_resize = """window.addEventListener('resize', () => {
  if (typeof echarts === 'undefined') return;
  const allCharts = [
    typeof g_chartInstance1 !== 'undefined' ? g_chartInstance1 : null,
    typeof g_chartInstance2 !== 'undefined' ? g_chartInstance2 : null,
    typeof g_chartGenre !== 'undefined' ? g_chartGenre : null,
    typeof g_chartTheme !== 'undefined' ? g_chartTheme : null,
    typeof g_chartChrono !== 'undefined' ? g_chartChrono : null,
    typeof g_chartEpoch !== 'undefined' ? g_chartEpoch : null,
    typeof g_chartTopAuthors !== 'undefined' ? g_chartTopAuthors : null,
    typeof g_chartTreemap !== 'undefined' ? g_chartTreemap : null,
    typeof g_chartScatter !== 'undefined' ? g_chartScatter : null,
    typeof g_chartForms !== 'undefined' ? g_chartForms : null,
    typeof g_dedicatedGraphChart !== 'undefined' ? g_dedicatedGraphChart : null,
    typeof g_ontologyGraphChart !== 'undefined' ? g_ontologyGraphChart : null
  ];
  allCharts.forEach(c => {
    if (c && typeof c.resize === 'function') {
      try { c.resize(); } catch(e){}
    }
  });
});"""

if old_resize in code:
    code = code.replace(old_resize, new_resize)
    print("Replaced resize listener with bulletproof handler.")
else:
    print("Warning: old_resize not matched exactly.")

with open('app.js', 'w', encoding='utf-8') as f:
    f.write(code)

print("Saved updated app.js.")
