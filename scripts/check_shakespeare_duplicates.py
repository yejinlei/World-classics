import json

with open('data/books_web.json', 'r', encoding='utf-8') as f:
    books = json.load(f)['books']

existing_titles = [b['title_zh'].strip() for b in books]
print(f"Total existing books: {len(books)}")

sh_existing = [b for b in books if '莎士比亚' in b['author_zh'] or 'Shakespeare' in b.get('author_en', '')]
print(f"Existing Shakespeare works in database ({len(sh_existing)}):")
for b in sh_existing:
    print(f"  {b['id']}: 《{b['title_zh']}》 -> {b['title_en']}")

# Check overlap with 39 plays
with open('data/shakespeare_toc.json', 'r', encoding='utf-8') as f:
    toc = json.load(f)

# The 39 plays are the first 39 items
plays39 = toc[:39]

duplicates = []
unique_plays = []

for p in plays39:
    title = p['title']
    # Check exact or fuzzy in existing_titles
    dup_match = None
    for ex_t in existing_titles:
        if title == ex_t:
            dup_match = ex_t
            break
        # Special fuzzy: 哈姆莱特 vs 哈姆雷特
        if title in ['哈姆莱特', '哈姆雷特'] and ex_t in ['哈姆莱特', '哈姆雷特']:
            dup_match = ex_t
            break
        # 莎士比亚诗集 vs 莎士比亚十四行诗集
        if '诗集' in title and '诗集' in ex_t and '莎士比亚' in ex_t:
            dup_match = ex_t
            break
            
    if dup_match:
        duplicates.append((title, dup_match))
    else:
        unique_plays.append(p)

print(f"\n=== 重复已存在书籍 ({len(duplicates)} 部，坚决剔除) ===")
for d in duplicates:
    print(f"  ❌ 《{d[0]}》 (已存在: 《{d[1]}》)")

print(f"\n=== 全新独特莎士比亚剧作 ({len(unique_plays)} 部，将加入系统) ===")
for u in unique_plays:
    print(f"  ⭐ 《{u['title']}》 -> filepos={u['filepos']}")
