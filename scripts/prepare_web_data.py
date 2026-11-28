import os
import json
import re

base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
data_dir = os.path.join(base_dir, "data")

# 1. Load Yilin 108
with open(os.path.join(data_dir, "corpus_summary.json"), 'r', encoding='utf-8') as f:
    yilin_list = json.load(f)

# 2. Load FLTRP 194
with open(os.path.join(data_dir, "corpus_summary_fltrp.json"), 'r', encoding='utf-8') as f:
    fltrp_list = json.load(f)

combined_books = []

# Process Yilin books
for item in yilin_list:
    combined_books.append({
        "id": f"YL_{item['book_id']:03d}",
        "title_zh": item["title"],
        "title_en": "", # From folder or metadata
        "collection": "双语译林文库(108册)",
        "series": "世界名著大套装",
        "publisher": "译林出版社",
        "author_zh": "经典大师",
        "author_en": "",
        "translator": "名家译林团队",
        "zh_chars": item["zh_chars"],
        "en_words": item["en_words"],
        "zh_chapters": item["zh_chapters"],
        "en_chapters": item["en_chapters"],
        "folder": item["folder"],
        "has_sample": False
    })

# Process FLTRP books
for item in fltrp_list:
    combined_books.append({
        "id": f"FL_{item['series'][:2]}_{item['book_id']:03d}",
        "title_zh": item["title_zh"],
        "title_en": item.get("title_en", ""),
        "collection": "外研社双语读库",
        "series": item["series"],
        "publisher": item["publisher"],
        "author_zh": item.get("author_zh", "经典作者"),
        "author_en": item.get("author_en", ""),
        "translator": item.get("translator", ""),
        "zh_chars": item["stats"]["zh_chars"],
        "en_words": item["stats"]["en_words"],
        "zh_chapters": item["stats"]["chapter_files"],
        "en_chapters": item["stats"]["chapter_files"],
        "folder": f"{item['series']}/{item['book_id']:03d}_{item['title_zh']}",
        "has_sample": False
    })

# Pick sample chapters for reader demonstration
sample_books = [
    # (id, name, path_zh, path_en)
    ("YL_002", "月亮与六便士", "extracted/002_月亮与六便士/zh/02_第一章.txt", "extracted/002_月亮与六便士/en/02_Chapter 1.txt"),
    ("YL_001", "小妇人", "extracted/001_小妇人/zh/02_第一章.txt", "extracted/001_小妇人/en/03_CHAPTER 1 PLAYING PILGRIMS.txt"),
    ("FL_悬疑_015", "福尔摩斯历险记", "extracted_fltrp/悬疑冒险书系/015_福尔摩斯历险记/zh/01_part0004.txt", "extracted_fltrp/悬疑冒险书系/015_福尔摩斯历险记/en/01_part0004.txt"),
    ("YL_100", "傲慢与偏见", "extracted/100_傲慢与偏见/zh/02_第一章.txt", "extracted/100_傲慢与偏见/en/02_Chapter 1.txt"),
    ("YL_102", "动物庄园", "extracted/102_动物庄园/zh/02_第一章.txt", "extracted/102_动物庄园/en/02_Chapter 1.txt")
]

reader_samples = {}

for sid, sname, rel_zh, rel_en in sample_books:
    p_zh = os.path.join(data_dir, rel_zh)
    p_en = os.path.join(data_dir, rel_en)
    
    zh_content = ""
    en_content = ""
    
    if os.path.exists(p_zh):
        with open(p_zh, 'r', encoding='utf-8') as f:
            zh_content = f.read()
    if os.path.exists(p_en):
        with open(p_en, 'r', encoding='utf-8') as f:
            en_content = f.read()
            
    # Mark in combined books
    for b in combined_books:
        if b["id"] == sid:
            b["has_sample"] = True
            
    reader_samples[sid] = {
        "id": sid,
        "title": sname,
        "zh_text": zh_content[:4000], # First 4000 chars for lightweight web reader
        "en_text": en_content[:4000]
    }

web_data = {
    "generated_at": "2026-11-29",
    "total_works": len(combined_books),
    "total_zh_chars": sum(b["zh_chars"] for b in combined_books),
    "total_en_words": sum(b["en_words"] for b in combined_books),
    "books": combined_books,
    "reader_samples": reader_samples
}

out_web_path = os.path.join(data_dir, "books_web.json")
with open(out_web_path, 'w', encoding='utf-8') as f:
    json.dump(web_data, f, ensure_ascii=False)

print(f"Generated {out_web_path} (Size: {os.path.getsize(out_web_path)/1024:.2f} KB)")
