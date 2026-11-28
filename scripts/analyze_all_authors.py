import json
import re

with open('data/books_web.json', 'r', encoding='utf-8') as f:
    books = json.load(f)['books']

with open('data/corpus_summary_fltrp.json', 'r', encoding='utf-8') as f:
    fltrp_list = json.load(f)

fltrp_map = {}
for item in fltrp_list:
    key = f"{item['series']}_{item['book_id']}"
    fltrp_map[key] = item

print(f"Loaded {len(books)} books and {len(fltrp_map)} fltrp items.")

# Let's inspect all 194 fltrp books' titles and authors
fltrp_rows = []
for b in books[108:]:
    bid = b['id']
    title_zh = b['title_zh']
    title_en = b.get('title_en', '')
    azh = b.get('author_zh', '')
    aen = b.get('author_en', '')
    fltrp_rows.append((bid, title_zh, title_en, azh, aen))

print(f"FLTRP rows count: {len(fltrp_rows)}")
# Print samples where azh is empty or contains '译' or '编译'
dirty = [r for r in fltrp_rows if not r[3] or '译' in r[3] or '外研社' in r[3] or not r[4]]
print(f"Dirty FLTRP rows: {len(dirty)}")
for r in dirty[:25]:
    print(r)
