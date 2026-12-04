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
print(f"Generating full multi-chapter reader files for {len(books)} books...")

yilin_dir = os.path.join(data_dir, "extracted")
fltrp_dir = os.path.join(data_dir, "extracted_fltrp")

series_subdirs = {
    "社会文化": "社会文化书系",
    "悬疑冒险": "悬疑冒险书系",
    "情感故事": "情感故事书系"
}

def is_table_of_contents_or_junk(text, filename=""):
    # File size too small
    if len(text.strip()) < 400:
        return True
    lower_fn = filename.lower()
    if any(kw in lower_fn for kw in ['目录', 'contents', 'cover', 'title', '扉页', '版权']):
        return True
        
    paragraphs = [p.strip() for p in text.split('\n\n') if p.strip()]
    if not paragraphs:
        return True
        
    # Check if paragraphs are mostly chapter titles (TOC)
    short_paras = sum(1 for p in paragraphs if len(p) < 30)
    if len(paragraphs) > 8 and (short_paras / len(paragraphs)) > 0.65:
        return True
        
    # Check TOC keywords
    first_chunk = "\n".join(paragraphs[:5])
    if '目录' in first_chunk and ('第一章' in text or 'Chapter 1' in text or 'Chapter I' in text):
        if len(paragraphs) > 10 and short_paras > 8:
            return True
            
    return False

def clean_chapter_paragraphs(text, max_paras=75):
    raw_paras = [p.strip() for p in text.split('\n\n') if p.strip()]
    cleaned = []
    seen = set()
    for p in raw_paras:
        norm = re.sub(r'\s+', ' ', p).strip()
        if not norm:
            continue
        if norm in seen and len(norm) < 60:
            continue
        seen.add(norm)
        cleaned.append(norm)
        if len(cleaned) >= max_paras:
            break
    return cleaned

def get_real_chapters_from_dir(dir_path, max_chapters=5):
    if not os.path.exists(dir_path):
        return []
    files = sorted(os.listdir(dir_path))
    valid_chapters = []
    
    for f in files:
        if not f.endswith(".txt"):
            continue
        full_p = os.path.join(dir_path, f)
        try:
            with open(full_p, 'r', encoding='utf-8') as fp:
                text = fp.read()
        except Exception:
            continue
            
        if is_table_of_contents_or_junk(text, f):
            continue
            
        paras = clean_chapter_paragraphs(text)
        if len(paras) >= 3:
            # Derive title from first line or filename
            title = f.replace(".txt", "")
            title = re.sub(r'^\d+_', '', title).strip()
            if paras[0].startswith('#') or len(paras[0]) < 35:
                title = paras[0].replace('#', '').strip()
            valid_chapters.append({
                "filename": f,
                "title": title,
                "paragraphs": paras
            })
            if len(valid_chapters) >= max_chapters:
                break
                
    return valid_chapters

def chunk_single_large_text(text, max_chapters=5, paras_per_ch=35):
    all_paras = clean_chapter_paragraphs(text, max_paras=max_chapters * paras_per_ch)
    chapters = []
    for i in range(0, min(len(all_paras), max_chapters * paras_per_ch), paras_per_ch):
        ch_idx = (i // paras_per_ch) + 1
        ch_paras = all_paras[i:i + paras_per_ch]
        if ch_paras:
            chapters.append({
                "title": f"第 {ch_idx} 节 / Part {ch_idx}",
                "paragraphs": ch_paras
            })
    return chapters

for b in books:
    b_id = b["id"]
    zh_chapters = []
    en_chapters = []
    
    # 1. Yilin (CL_001 ~ CL_108)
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
                zh_chapters = get_real_chapters_from_dir(os.path.join(target_folder, "zh"), max_chapters=5)
                en_chapters = get_real_chapters_from_dir(os.path.join(target_folder, "en"), max_chapters=5)
                
                # Fallback to full text chunking if chapters list empty
                if not zh_chapters and os.path.exists(os.path.join(target_folder, "full_zh.txt")):
                    with open(os.path.join(target_folder, "full_zh.txt"), 'r', encoding='utf-8') as fp:
                        zh_chapters = chunk_single_large_text(fp.read(), 5)
                if not en_chapters and os.path.exists(os.path.join(target_folder, "full_en.txt")):
                    with open(os.path.join(target_folder, "full_en.txt"), 'r', encoding='utf-8') as fp:
                        en_chapters = chunk_single_large_text(fp.read(), 5)

    # 2. FLTRP (194 books)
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
                                zh_chapters = get_real_chapters_from_dir(os.path.join(target_folder, "zh"), max_chapters=5)
                                en_chapters = get_real_chapters_from_dir(os.path.join(target_folder, "en"), max_chapters=5)
                                
                                if not zh_chapters and os.path.exists(os.path.join(target_folder, "full_zh.txt")):
                                    with open(os.path.join(target_folder, "full_zh.txt"), 'r', encoding='utf-8') as fp:
                                        zh_chapters = chunk_single_large_text(fp.read(), 5)
                                if not en_chapters and os.path.exists(os.path.join(target_folder, "full_en.txt")):
                                    with open(os.path.join(target_folder, "full_en.txt"), 'r', encoding='utf-8') as fp:
                                        en_chapters = chunk_single_large_text(fp.read(), 5)
                                break
                break

    # Build multi-chapter schema
    final_chapters = []
    num_chs = max(len(zh_chapters), len(en_chapters), 1)
    
    for c_i in range(num_chs):
        zc = zh_chapters[c_i] if c_i < len(zh_chapters) else {"title": f"第 {c_i+1} 章", "paragraphs": []}
        ec = en_chapters[c_i] if c_i < len(en_chapters) else {"title": f"Chapter {c_i+1}", "paragraphs": []}
        
        zp_list = zc.get("paragraphs", [])
        ep_list = ec.get("paragraphs", [])
        
        # Build pairs
        pairs = []
        max_p = max(len(zp_list), len(ep_list))
        for p_i in range(max_p):
            zp = zp_list[p_i] if p_i < len(zp_list) else ""
            ep = ep_list[p_i] if p_i < len(ep_list) else ""
            pairs.append({"zh": zp, "en": ep})
            
        final_chapters.append({
            "chapter_idx": c_i + 1,
            "title_zh": zc.get("title", f"第 {c_i+1} 章"),
            "title_en": ec.get("title", f"Chapter {c_i+1}"),
            "pairs": pairs,
            "zh_paragraphs": zp_list,
            "en_paragraphs": ep_list
        })
        
    reader_file_data = {
        "id": b_id,
        "title_zh": b["title_zh"],
        "title_en": b["title_en"] or b["title_zh"],
        "category": b["category"],
        "author": b["author_zh"],
        "total_chapters": len(final_chapters),
        "chapters": final_chapters
    }
    
    out_file = os.path.join(reader_out_dir, f"{b_id}.json")
    with open(out_file, 'w', encoding='utf-8') as f:
        json.dump(reader_file_data, f, ensure_ascii=False, indent=2)

print("="*60)
print(f"Successfully generated multi-chapter readers for all {len(books)} books!")
# Inspect CL_002 (Moon & Sixpence)
sample_002 = json.load(open(os.path.join(reader_out_dir, "CL_002.json"), encoding='utf-8'))
print(f"\n--- Checking CL_002 (The Moon and Sixpence) ---")
print(f"Total Chapters: {sample_002['total_chapters']}")
for ch in sample_002['chapters'][:3]:
    print(f"Chapter {ch['chapter_idx']}: {ch['title_zh']} / {ch['title_en']}")
    print(f"  Pairs: {len(ch['pairs'])}, ZH paras: {len(ch['zh_paragraphs'])}, EN paras: {len(ch['en_paragraphs'])}")
    if ch['pairs']:
        print(f"  First pair ZH: {ch['pairs'][0]['zh'][:45]}")
        print(f"  First pair EN: {ch['pairs'][0]['en'][:45]}")
print("="*60)
