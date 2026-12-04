import json
import re
from collections import Counter, defaultdict

print("=== Step 1: Loading existing and new books ===")
with open('data/books_web.json', 'r', encoding='utf-8') as f:
    web_data = json.load(f)
existing_books = web_data['books']
print(f"Existing books: {len(existing_books)}")

with open('data/penguin_new_books.json', 'r', encoding='utf-8') as f:
    new_books = json.load(f)
print(f"New Penguin books to merge: {len(new_books)}")

# Merge books list
all_books = existing_books + new_books
total_zh_chars = sum(b.get('zh_chars', 0) for b in all_books)
total_en_words = sum(b.get('en_words', 0) for b in all_books)
print(f"New total books: {len(all_books)}")
print(f"New total ZH chars: {total_zh_chars}")
print(f"New total EN words: {total_en_words}")

web_data['books'] = all_books
web_data['total_works'] = len(all_books)
web_data['total_zh_chars'] = total_zh_chars
web_data['total_en_words'] = total_en_words

with open('data/books_web.json', 'w', encoding='utf-8') as f:
    json.dump(web_data, f, ensure_ascii=False, indent=2)
print("Updated data/books_web.json")

# Update data/catalog.json
with open('data/catalog.json', 'r', encoding='utf-8') as f:
    catalog = json.load(f)
catalog.extend(new_books)
with open('data/catalog.json', 'w', encoding='utf-8') as f:
    json.dump(catalog, f, ensure_ascii=False, indent=2)
print("Updated data/catalog.json")

# === Step 2: Update Knowledge Graph (graph_data.json) ===
print("=== Step 2: Updating Knowledge Graph ===")
with open('data/graph_data.json', 'r', encoding='utf-8') as f:
    graph = json.load(f)

nodes = graph['nodes']
edges = graph['edges']
existing_node_ids = {n['id'] for n in nodes}
existing_node_names = {n.get('name') for n in nodes}
existing_edges = {(e['source'], e['target']) for e in edges}

# Category colors
cat_colors = {
    "综合名篇大系": "#f59e0b",
    "社会文化大系": "#3b82f6",
    "悬疑冒险大系": "#8b5cf6",
    "情感故事大系": "#ec4899"
}

for b in new_books:
    bid = b['id']
    # Add book node
    if bid not in existing_node_ids:
        nodes.append({
            'id': bid,
            'name': b['title_zh'],
            'title_en': b['title_en'],
            'author': b['author_zh'],
            'author_en': b['author_en'],
            'category': '经典著作',
            'category_name': b['category'],
            'symbolSize': 20,
            'itemStyle': {'color': cat_colors.get(b['category'], '#f59e0b')}
        })
        existing_node_ids.add(bid)
        
    # Add Author node
    azh = b['author_zh']
    aid = f"AUTHOR_{azh}"
    if azh not in existing_node_names:
        nodes.append({
            'id': aid,
            'name': azh,
            'name_en': b['author_en'],
            'category': '创作者',
            'symbolSize': 26,
            'desc': f"世界文学大师，代表作《{b['title_zh']}》等。"
        })
        existing_node_names.add(azh)
        existing_node_ids.add(aid)
    else:
        # Find existing author node id
        for n in nodes:
            if n.get('name') == azh and n.get('category') == '创作者':
                aid = n['id']
                break
                
    # Add edge: Author -> Book
    edge_key = (aid, bid)
    if edge_key not in existing_edges:
        edges.append({
            'source': aid,
            'target': bid,
            'relation': '创作了',
            'lineStyle': {'curveness': 0.15, 'color': '#10b981'}
        })
        existing_edges.add(edge_key)

graph['nodes'] = nodes
graph['edges'] = edges
with open('data/graph_data.json', 'w', encoding='utf-8') as f:
    json.dump(graph, f, ensure_ascii=False, indent=2)
print(f"Updated graph_data.json: {len(nodes)} nodes, {len(edges)} relations.")

# === Step 3: Compute New Ontology Stats & Advanced Dashboard Stats ===
print("=== Step 3: Recomputing Dashboard Analytics ===")

with open('data/ontology_stats.json', 'r', encoding='utf-8') as f:
    ont_stats = json.load(f)

ont_stats['total_books'] = len(all_books)
ont_stats['total_zh_words'] = total_zh_chars
ont_stats['total_en_words'] = total_en_words
ont_stats['total_ontology_nodes'] = len(nodes)
ont_stats['total_ontology_edges'] = len(edges)

# Recompute genres, themes, chronotopes, epochs
genre_counter = Counter(b.get('genre', '现实主义') for b in all_books)
theme_counter = Counter(b.get('theme', '金色幻梦与时代幻灭') for b in all_books)
chrono_counter = Counter(b.get('chronotope', '19世纪维多利亚英格兰') for b in all_books)
epoch_counter = Counter(b.get('epoch', '19世纪中后期现实主义巅峰') for b in all_books)

ont_stats['genres'] = [{'name': k, 'value': v} for k, v in genre_counter.most_common()]
ont_stats['themes'] = [{'name': k, 'value': v} for k, v in theme_counter.most_common()]
ont_stats['chronotopes'] = [{'name': k, 'value': v} for k, v in chrono_counter.most_common()]
ont_stats['epochs'] = [{'name': k, 'value': v} for k, v in epoch_counter.most_common()]

with open('data/ontology_stats.json', 'w', encoding='utf-8') as f:
    json.dump(ont_stats, f, ensure_ascii=False, indent=2)

# Advanced Dashboard Stats
# 1. Top 10 authors
author_counts = Counter(b['author_zh'] for b in all_books)
author_chars = defaultdict(int)
for b in all_books:
    author_chars[b['author_zh']] += b.get('zh_chars', 0)
    
top_authors = []
for author, count in author_counts.most_common(10):
    top_authors.append({
        'name': author,
        'count': count,
        'chars': round(author_chars[author] / 10000, 1)
    })

# 2. Scatter points
scatter_data = []
for b in all_books:
    zh_w = round(b.get('zh_chars', 0) / 10000, 2)
    en_w = round(b.get('en_words', 0) / 10000, 2)
    ch = b.get('zh_chapters', 1)
    scatter_data.append([
        zh_w,
        en_w,
        ch,
        b['title_zh'],
        b['author_zh'],
        b['category']
    ])

# 3. Forms
forms_counter = Counter()
for b in all_books:
    ch = b.get('zh_chapters', 1)
    zh = b.get('zh_chars', 0)
    title = b['title_zh']
    
    if any(k in title for k in ['选', '集', '短篇', '故事集', '散文']):
        forms_counter["中短篇小说与故事选萃"] += 1
    elif any(k in title for k in ['论', '篇', '哲学', '思考', '自传', '随笔', '方法', '史', '书信', '申辩', '清算']):
        forms_counter["哲学思辨与思想随笔"] += 1
    elif any(k in title for k in ['剧', '诗', '莎士比亚', '仲夏夜', '威尼斯商人', '哈姆雷特', '莎乐美', '刀子', '诗篇']):
        forms_counter["经典戏剧与抒情诗歌"] += 1
    elif zh > 150000 or ch > 20:
        forms_counter["宏幅长篇小说巨著"] += 1
    else:
        forms_counter["中篇传奇与抒情经典"] += 1

forms_data = [{"name": k, "value": v} for k, v in forms_counter.most_common()]

# Read treemap from existing or update
with open('data/advanced_dashboard_stats.json', 'r', encoding='utf-8') as f:
    adv_stats_old = json.load(f)

treemap_data = adv_stats_old.get('treemap_data', [])

adv_stats_new = {
    'top_authors': top_authors,
    'treemap_data': treemap_data,
    'scatter_data': scatter_data,
    'forms_data': forms_data
}

with open('data/advanced_dashboard_stats.json', 'w', encoding='utf-8') as f:
    json.dump(adv_stats_new, f, ensure_ascii=False, indent=2)

print("Updated data/advanced_dashboard_stats.json")

# === Step 4: Synchronize embedded constants in app.js ===
print("=== Step 4: Updating app.js embedded datasets ===")
with open('app.js', 'r', encoding='utf-8') as f:
    app_js = f.read()

ont_str = json.dumps(ont_stats, ensure_ascii=False, indent=2)
adv_str = json.dumps(adv_stats_new, ensure_ascii=False)

# Replace DEFAULT_ONTOLOGY_STATS
app_js = re.sub(
    r'const DEFAULT_ONTOLOGY_STATS\s*=\s*\{[\s\S]*?\};',
    f'const DEFAULT_ONTOLOGY_STATS = {ont_str};',
    app_js,
    count=1
)

# Replace DEFAULT_ADVANCED_STATS
app_js = re.sub(
    r'const DEFAULT_ADVANCED_STATS\s*=\s*\{[\s\S]*?\};',
    f'const DEFAULT_ADVANCED_STATS = {adv_str};',
    app_js,
    count=1
)

with open('app.js', 'w', encoding='utf-8') as f:
    f.write(app_js)

print("Synchronized app.js embedded datasets successfully.")
print("=== All Penguin Books Integration Complete! ===")
