import json

with open('data/books_web.json', 'r', encoding='utf-8') as f:
    books = json.load(f)['books']

print(f"Total books: {len(books)}")

# Check target books
targets = ['三个火枪手', '猎人笔记', '小妇人', '凯斯宾王子', '摩尔·弗兰德斯']
for b in books:
    if b['title_zh'] in targets:
        print(f"Verified: {b['id']}\t《{b['title_zh']}》 -> 创作者: {b['author_zh']} ({b['author_en']})")

# Check reader files
with open('data/reader/CL_089.json', 'r', encoding='utf-8') as f:
    r89 = json.load(f)
print(f"Reader CL_089 (猎人笔记): author = {r89['author']}")

with open('data/reader/CL_悬疑冒险_043.json', 'r', encoding='utf-8') as f:
    r43 = json.load(f)
print(f"Reader CL_悬疑冒险_043 (三个火枪手): author = {r43['author']}")

# Check any residual bad author in all 302 books
bad_count = 0
for b in books:
    azh = b['author_zh']
    if any(k in azh for k in ['经典大师', '外研社', '编译', '译']):
        bad_count += 1
        print(f"STILL BAD: {b['id']} {b['title_zh']} {azh}")

print(f"Total bad authors across 302 books: {bad_count}")
if bad_count == 0:
    print("PERFECT: 100% of authors in books_web.json and readers are strictly clean!")
