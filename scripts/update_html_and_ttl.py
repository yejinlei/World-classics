import re
import json

# 1. Update index.html KPI texts & Tab
with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Replace tab label
html = html.replace('302册名著书库', '348册名著书库')

# Replace KPI card numbers
html = html.replace(
    '302 <span class="text-xs text-amber-400 font-sans font-normal">部全量收录</span>',
    '348 <span class="text-xs text-amber-400 font-sans font-normal">部全量收录</span>'
)
html = html.replace(
    '108 册译林名篇 + 194 册外研社书系',
    '108 册译林 + 194 册外研社 + 46 册企鹅经典小黑书'
)
html = html.replace(
    '42.5 <span class="text-xs text-indigo-400 font-sans font-normal">百万字/词</span>',
    '44.1 <span class="text-xs text-indigo-400 font-sans font-normal">百万字/词</span>'
)
html = html.replace(
    '2,795万汉字 + 1,460万英文单词',
    '2,897万汉字 + 1,517万英文单词'
)
html = html.replace(
    '1,694 <span class="text-xs text-purple-400 font-sans font-normal">实体与关系</span>',
    '2,252 <span class="text-xs text-purple-400 font-sans font-normal">实体与关系</span>'
)
html = html.replace(
    '405 概念节点 + 1,289 条三元组',
    '615 概念实体 + 1,637 条三元组'
)

# Update cache buster
html = re.sub(r'app\.js\?v=[^"\'\s>]+', 'app.js?v=20261129_V16_PENGUIN_INTEGRATED', html)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("Updated index.html KPI metrics and cache buster.")

# 2. Append Turtle triples to data/world_classics_graph.ttl
with open('data/penguin_new_books.json', 'r', encoding='utf-8') as f:
    penguin_books = json.load(f)

ttl_snippets = ["\n# =========================================================================\n# 企鹅经典·小黑书中英双语典藏 (46部全新扩充三元组)\n# =========================================================================\n"]
for b in penguin_books:
    bid = b['id']
    title_zh = b['title_zh']
    title_en = b['title_en']
    author = b['author_zh']
    cat = b['category']
    genre = b.get('genre', '现实主义')
    theme = b.get('theme', '金色幻梦与时代幻灭')
    
    snippet = f"""wco:{bid} a wco:ClassicWork ;
    rdfs:label "{title_zh}"@zh , "{title_en}"@en ;
    wco:writtenBy wco:Author_{author.replace(' ', '_')} ;
    wco:belongsToSeries "{cat}"@zh ;
    wco:hasLiteraryGenre "{genre}"@zh ;
    wco:exploresTheme "{theme}"@zh ;
    wco:wordCountZH {b.get('zh_chars', 0)} ;
    wco:wordCountEN {b.get('en_words', 0)} .
"""
    ttl_snippets.append(snippet)

with open('data/world_classics_graph.ttl', 'a', encoding='utf-8') as f:
    f.write("".join(ttl_snippets))

print(f"Appended {len(penguin_books)} Turtle RDF blocks to data/world_classics_graph.ttl.")
