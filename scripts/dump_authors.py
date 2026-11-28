import json

with open('data/books_web.json', 'r', encoding='utf-8') as f:
    books = json.load(f)['books']

with open('data/corpus_summary_fltrp.json', 'r', encoding='utf-8') as f:
    fltrp = json.load(f)

print(f"Total books: {len(books)}")
print("\n--- First 108 books (Yilin series) ---")
for b in books[:108]:
    print(f"{b['id']}\t{b['title_zh']}")

print("\n--- Sample FLTRP books (108..130) ---")
for b in books[108:130]:
    print(f"{b['id']}\t{b['title_zh']}\tAuthorZH: {b.get('author_zh')}\tAuthorEN: {b.get('author_en')}")
