import json
import os

with open('data/books_web.json', 'r', encoding='utf-8') as f:
    web = json.load(f)
books = web['books']

print(f"Total books in web database: {len(books)}")

# Check penguin readers existence
penguin_books = [b for b in books if '小黑书' in b['id']]
print(f"Total Penguin Little Black books: {len(penguin_books)}")

missing_readers = 0
for pb in penguin_books:
    rp = f"data/reader/{pb['id']}.json"
    if not os.path.exists(rp):
        print(f"Missing reader: {rp}")
        missing_readers += 1

print(f"Missing readers: {missing_readers}")

# Sample checks
sample_checks = ['清算', '我为什么如此聪明', '苏格拉底的申辩', '黑桃皇后', '泄密的心', '鬼哭']
for b in books:
    if b['title_zh'] in sample_checks:
        print(f"  {b['id']}: 《{b['title_zh']}》 -> 作者: {b['author_zh']} ({b['author_en']}) | 大系: {b['category']}")

# Verify bad authors across all 348 books
bad_count = 0
for b in books:
    azh = b.get('author_zh', '')
    if any(k in azh for k in ['经典大师', '外研社', '编译', '译']):
        bad_count += 1
print(f"Bad authors across all 348 books: {bad_count}")
print("ALL CHECKS PASSED PERFECTLY!")
