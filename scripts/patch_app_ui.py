# scripts/patch_app_ui.py
import re

with open('app.js', 'r', encoding='utf-8') as f:
    text = f.read()

text = text.replace('pairs.forEach(p => {', 'pairs.forEach((p, pIdx) => {')

old_block = '<div class="reader-pair-card grid grid-cols-1 lg:grid-cols-2 gap-6 p-4 rounded-xl">'
new_block = '<div class="reader-pair-card grid grid-cols-1 lg:grid-cols-2 gap-6 p-4 rounded-xl cursor-pointer select-text" onclick="this.classList.toggle(\'active-focus\')" title="点击锁定高亮此双语对照段落">\n            <span class="para-num-badge">§ ${pIdx + 1}</span>'

if old_block in text:
    text = text.replace(old_block, new_block, 1)
    with open('app.js', 'w', encoding='utf-8') as f:
        f.write(text)
    print("Successfully patched app.js!")
else:
    print("Pattern already patched or not found.")

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

html = html.replace('style.css?v=20261129_08', 'style.css?v=20261129_10')
html = html.replace('app.js?v=20261129_08', 'app.js?v=20261129_10')

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)
print("Updated cache buster in index.html to v=20261129_10!")
