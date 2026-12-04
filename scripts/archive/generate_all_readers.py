import os
import json
import re

base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
data_dir = os.path.join(base_dir, "data")
reader_out_dir = os.path.join(data_dir, "reader")
os.makedirs(reader_out_dir, exist_ok=True)

with open(os.path.join(data_dir, "books_web.json"), 'r', encoding='utf-8') as f:
    web_data = json.load(f)

books = web_data["books"]
print(f"Generating high-precision bilingual reader files for {len(books)} books...")

yilin_dir = os.path.join(data_dir, "extracted")
fltrp_dir = os.path.join(data_dir, "extracted_fltrp")

series_subdirs = {
    "社会文化": "社会文化书系",
    "悬疑冒险": "悬疑冒险书系",
    "情感故事": "情感故事书系"
}

def clean_paragraphs_from_file(filepath, max_paras=40):
    if not os.path.exists(filepath):
        return []
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            text = f.read()
    except Exception:
        return []
        
    raw_paras = [p.strip() for p in text.split('\n\n') if p.strip()]
    cleaned = []
    seen = set()
    for p in raw_paras:
        # Normalize text
        norm = re.sub(r'\s+', ' ', p).strip()
        # Deduplicate consecutive identical headings
        if norm in seen and len(norm) < 60:
            continue
        seen.add(norm)
        # Skip pure navigation markers
        if norm in ['目 录', 'CONTENTS', 'TABLE OF CONTENTS', '返回总目录']:
            continue
        cleaned.append(norm)
        if len(cleaned) >= max_paras:
            break
            
    return cleaned

def find_best_chapter_paras(dir_path):
    if not os.path.exists(dir_path):
        return []
    files = sorted(os.listdir(dir_path))
    # Try chapter 1 or main files first
    for f in files:
        if not f.endswith(".txt"):
            continue
        if any(kw in f.lower() for kw in ['目录', 'cover', 'title', '扉页', '版权']):
            continue
        paras = clean_paragraphs_from_file(os.path.join(dir_path, f), 45)
        if len(paras) >= 3:
            return paras
            
    # Fallback to any txt with content
    for f in files:
        if f.endswith(".txt"):
            paras = clean_paragraphs_from_file(os.path.join(dir_path, f), 45)
            if len(paras) > 0:
                return paras
    return []

success_count = 0

for b in books:
    b_id = b["id"]
    zh_paras = []
    en_paras = []
    
    # 1. Yilin collection (CL_001 ~ CL_108)
    if b["category"] == "综合名篇大系":
        m = re.search(r'CL_(\d+)', b_id)
        if m:
            num = int(m.group(1))
            target_folder = None
            for folder in os.listdir(yilin_dir):
                if folder.startswith(f"{num:03d}_"):
                    target_folder = os.path.join(yilin_dir, folder)
                    break
            if target_folder:
                zh_paras = find_best_chapter_paras(os.path.join(target_folder, "zh"))
                en_paras = find_best_chapter_paras(os.path.join(target_folder, "en"))
                
                # Fallback to full_zh.txt / full_en.txt if chapter empty
                if not zh_paras and os.path.exists(os.path.join(target_folder, "full_zh.txt")):
                    zh_paras = clean_paragraphs_from_file(os.path.join(target_folder, "full_zh.txt"), 40)
                if not en_paras and os.path.exists(os.path.join(target_folder, "full_en.txt")):
                    en_paras = clean_paragraphs_from_file(os.path.join(target_folder, "full_en.txt"), 40)

    # 2. FLTRP collection (194 books)
    else:
        for cat_key, sub_name in series_subdirs.items():
            if cat_key in b["category"]:
                m = re.search(r'CL_[^_]+_(\d+)', b_id)
                if m:
                    num = int(m.group(1))
                    cat_dir = os.path.join(fltrp_dir, sub_name)
                    if os.path.exists(cat_dir):
                        for folder in os.listdir(cat_dir):
                            if folder.startswith(f"{num:03d}_"):
                                target_folder = os.path.join(cat_dir, folder)
                                zh_paras = find_best_chapter_paras(os.path.join(target_folder, "zh"))
                                en_paras = find_best_chapter_paras(os.path.join(target_folder, "en"))
                                if not zh_paras and os.path.exists(os.path.join(target_folder, "full_zh.txt")):
                                    zh_paras = clean_paragraphs_from_file(os.path.join(target_folder, "full_zh.txt"), 40)
                                if not en_paras and os.path.exists(os.path.join(target_folder, "full_en.txt")):
                                    en_paras = clean_paragraphs_from_file(os.path.join(target_folder, "full_en.txt"), 40)
                                break
                break

    # Build aligned pairs
    # Align headings first if present
    aligned_pairs = []
    max_count = max(len(zh_paras), len(en_paras))
    for i in range(max_count):
        zp = zh_paras[i] if i < len(zh_paras) else ""
        ep = en_paras[i] if i < len(en_paras) else ""
        aligned_pairs.append({
            "zh": zp,
            "en": ep
        })

    reader_data = {
        "id": b_id,
        "title_zh": b["title_zh"],
        "title_en": b["title_en"] or b["title_zh"],
        "category": b["category"],
        "author": b["author_zh"],
        "pairs": aligned_pairs,
        "zh_paragraphs": zh_paras,
        "en_paragraphs": en_paras,
        "zh_text": "\n\n".join(zh_paras),
        "en_text": "\n\n".join(en_paras)
    }

    out_file = os.path.join(reader_out_dir, f"{b_id}.json")
    with open(out_file, 'w', encoding='utf-8') as f:
        json.dump(reader_data, f, ensure_ascii=False, indent=2)

    if len(zh_paras) > 0 or len(en_paras) > 0:
        success_count += 1

print("\n" + "="*50)
print(f"High-precision Reader Pairs generated: {success_count} / {len(books)}")
# Test sample CL_001
sample_path = os.path.join(reader_out_dir, "CL_001.json")
with open(sample_path, 'r', encoding='utf-8') as f:
    s = json.load(f)
print(f"Sample CL_001 (Little Women): {len(s['pairs'])} pairs aligned!")
for idx, p in enumerate(s['pairs'][:4]):
    print(f"  Pair {idx}:")
    print(f"    ZH: {p['zh'][:40]}")
    print(f"    EN: {p['en'][:40]}")
print("="*50)
