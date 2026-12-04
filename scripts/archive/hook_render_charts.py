# scripts/hook_render_charts.py
with open('app.js', 'r', encoding='utf-8') as f:
    text = f.read()

target = 'renderCharts();'
replacement = 'renderCharts();\n    initOntologyDashboardCharts();'

if replacement not in text:
    text = text.replace(target, replacement, 1)
    with open('app.js', 'w', encoding='utf-8') as f:
        f.write(text)
    print("Hooked initOntologyDashboardCharts into loadData()!")
else:
    print("Already hooked.")

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

html = html.replace('v=20261129_PERFECT_SYNC', 'v=20261129_MEGA_DASHBOARD')
with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)
print("Updated cache buster in index.html to v=20261129_MEGA_DASHBOARD!")
