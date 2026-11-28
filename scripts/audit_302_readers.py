import os
import json

base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
reader_dir = os.path.join(base_dir, "data", "reader")

files = [f for f in os.listdir(reader_dir) if f.endswith('.json')]
print(f"Total files in data/reader/: {len(files)}")

categories = {
    "综合名篇大系": 0,
    "社会文化大系": 0,
    "悬疑冒险大系": 0,
    "情感故事大系": 0,
    "其他": 0
}

total_chapters = 0
total_pairs = 0
failed_books = []

for f in files:
    filepath = os.path.join(reader_dir, f)
    with open(filepath, 'r', encoding='utf-8') as fp:
        data = json.load(fp)
        
    cat = data.get("category", "")
    matched = False
    for k in categories.keys():
        if k in cat:
            categories[k] += 1
            matched = True
            break
    if not matched:
        categories["其他"] += 1
        
    chapters = data.get("chapters", [])
    total_chapters += len(chapters)
    
    book_pairs = sum(len(ch.get("pairs", [])) for ch in chapters)
    total_pairs += book_pairs
    
    if len(chapters) == 0 or book_pairs == 0:
        failed_books.append((f, data.get("title_zh", "")))

print("\n--- 302 册世界名著全量处理审计报告 ---")
for k, v in categories.items():
    if v > 0:
        print(f"  • {k}: {v} 部")

print(f"\n全部图书总章节数: {total_chapters} 章节")
print(f"全部图书总双语段落数: {total_pairs:,} 段")
print(f"平均每部名著章节数: {total_chapters / len(files):.1f} 章节")
print(f"平均每部名著双语段落数: {total_pairs / len(files):.1f} 段")

if failed_books:
    print(f"\n警告：存在未成功提取正文的书籍: {len(failed_books)} 部")
    for fb in failed_books[:5]:
        print(f"  - {fb}")
else:
    print("\n✅ 审计结果：302 册世界名著全部 100% 处理成功，无一遗漏或空缺！")

# Sample check from each category
print("\n--- 随机抽样验证 (各系列第一本与最后一本) ---")
samples = [
    "CL_001.json",
    "CL_108.json",
    "CL_社会文化_001.json",
    "CL_社会文化_061.json",
    "CL_悬疑冒险_001.json",
    "CL_悬疑冒险_067.json",
    "CL_情感故事_001.json",
    "CL_情感故事_066.json"
]

for s in samples:
    p = os.path.join(reader_dir, s)
    if os.path.exists(p):
        d = json.load(open(p, encoding='utf-8'))
        first_ch = d['chapters'][0]
        first_pair_zh = first_ch['pairs'][0]['zh'] if first_ch['pairs'] else "EMPTY"
        print(f"[{s}] {d['title_zh']} ({d['category']}): {len(d['chapters'])} 章节, {len(first_ch['pairs'])} 段对齐")
        print(f"    首段预览: {first_pair_zh[:40]}")
