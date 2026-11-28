import json

with open('data/books_web.json', 'r', encoding='utf-8') as f:
    books = json.load(f)['books']

with open('all_302_titles.txt', 'w', encoding='utf-8') as f:
    for b in books:
        f.write(f"{b['id']}\t{b['title_zh']}\t{b.get('title_en','')}\t{b.get('author_zh','')}\t{b.get('author_en','')}\n")

print(f"Exported {len(books)} titles to all_302_titles.txt")
