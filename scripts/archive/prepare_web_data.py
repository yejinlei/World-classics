import os
import json

base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
data_dir = os.path.join(base_dir, "data")

# 1. Load Yilin 108
with open(os.path.join(data_dir, "corpus_summary.json"), 'r', encoding='utf-8') as f:
    yilin_list = json.load(f)

# 2. Load FLTRP 194
with open(os.path.join(data_dir, "corpus_summary_fltrp.json"), 'r', encoding='utf-8') as f:
    fltrp_list = json.load(f)

combined_books = []

# Process Series A (108 books)
for item in yilin_list:
    combined_books.append({
        "id": f"CL_{item['book_id']:03d}",
        "title_zh": item["title"],
        "title_en": "",
        "category": "综合名篇大系",
        "author_zh": "经典大师",
        "author_en": "",
        "zh_chars": item["zh_chars"],
        "en_words": item["en_words"],
        "zh_chapters": item["zh_chapters"],
        "en_chapters": item["en_chapters"],
        "has_sample": False
    })

# Process Series B (194 books)
for item in fltrp_list:
    cat = item["series"].replace("书系", "").strip()
    combined_books.append({
        "id": f"CL_{cat}_{item['book_id']:03d}",
        "title_zh": item["title_zh"],
        "title_en": item.get("title_en", ""),
        "category": f"{cat}经典",
        "author_zh": item.get("author_zh", "经典作者"),
        "author_en": item.get("author_en", ""),
        "zh_chars": item["stats"]["zh_chars"],
        "en_words": item["stats"]["en_words"],
        "zh_chapters": item["stats"]["chapter_files"],
        "en_chapters": item["stats"]["chapter_files"],
        "has_sample": False
    })

# Sample chapters for reader demonstration
sample_books = [
    ("CL_002", "月亮与六便士", "extracted/002_月亮与六便士/zh/02_第一章.txt", "extracted/002_月亮与六便士/en/02_Chapter 1.txt"),
    ("CL_001", "小妇人", "extracted/001_小妇人/zh/02_第一章.txt", "extracted/001_小妇人/en/03_CHAPTER 1 PLAYING PILGRIMS.txt"),
    ("CL_悬疑冒险_015", "福尔摩斯历险记", "extracted_fltrp/悬疑冒险书系/015_福尔摩斯历险记/zh/01_part0004.txt", "extracted_fltrp/悬疑冒险书系/015_福尔摩斯历险记/en/01_part0004.txt"),
    ("CL_100", "傲慢与偏见", "extracted/100_傲慢与偏见/zh/02_第一章.txt", "extracted/100_傲慢与偏见/en/02_Chapter 1.txt"),
    ("CL_102", "动物庄园", "extracted/102_动物庄园/zh/02_第一章.txt", "extracted/102_动物庄园/en/02_Chapter 1.txt")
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
            
    for b in combined_books:
        if b["id"] == sid:
            b["has_sample"] = True
            
    reader_samples[sid] = {
        "id": sid,
        "title": sname,
        "zh_text": zh_content[:4000],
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

print(f"Generated clean {out_web_path} (Size: {os.path.getsize(out_web_path)/1024:.2f} KB)")
