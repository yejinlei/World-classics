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
print(f"Generating readers for all {len(books)} books...")

yilin_dir = os.path.join(data_dir, "extracted")
fltrp_dir = os.path.join(data_dir, "extracted_fltrp")

# Map of series folders
series_subdirs = {
    "社会文化": "社会文化书系",
    "悬疑冒险": "悬疑冒险书系",
    "情感故事": "情感故事书系"
}

def extract_meaningful_sample(filepath, max_chars=4000):
    if not os.path.exists(filepath):
        return ""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            text = f.read()
    except Exception:
        return ""
        
    paragraphs = [p.strip() for p in text.split('\n\n') if p.strip()]
    meaningful = []
    curr_len = 0
    for p in paragraphs:
        # Skip pure title tags or very short navigation text
        if len(p) < 15 and ('目录' in p or 'PART' in p or '章' in p or 'Chapter' in p):
            continue
        meaningful.append(p)
        curr_len += len(p)
        if curr_len >= max_chars:
            break
            
    return "\n\n".join(meaningful)

def get_first_valid_chapter(dir_path):
    if not os.path.exists(dir_path):
        return ""
    files = sorted(os.listdir(dir_path))
    # Filter files that contain text
    for f in files:
        if not f.endswith(".txt"):
            continue
        # Skip table of contents or book cover
        if any(kw in f.lower() for kw in ['目录', 'cover', 'title', '扉页', '版权']):
            continue
        p = os.path.join(dir_path, f)
        sample = extract_meaningful_sample(p, 4000)
        if len(sample) > 100:
            return sample
    # Fallback to any file
    for f in files:
        if f.endswith(".txt"):
            sample = extract_meaningful_sample(os.path.join(dir_path, f), 4000)
            if len(sample) > 50:
                return sample
    return ""

success_count = 0

for b in books:
    b_id = b["id"]
    zh_sample = ""
    en_sample = ""
    
    # 1. Check Yilin (CL_001 ~ CL_108)
    if b["category"] == "综合名篇大系":
        m = re.search(r'CL_(\d+)', b_id)
        if m:
            num = int(m.group(1))
            # Find folder starting with {num:03d}_
            target_folder = None
            for folder in os.listdir(yilin_dir):
                if folder.startswith(f"{num:03d}_"):
                    target_folder = os.path.join(yilin_dir, folder)
                    break
            if target_folder:
                zh_sample = get_first_valid_chapter(os.path.join(target_folder, "zh"))
                en_sample = get_first_valid_chapter(os.path.join(target_folder, "en"))
                # Fallback to full_zh.txt / full_en.txt
                if not zh_sample and os.path.exists(os.path.join(target_folder, "full_zh.txt")):
                    zh_sample = extract_meaningful_sample(os.path.join(target_folder, "full_zh.txt"), 4000)
                if not en_sample and os.path.exists(os.path.join(target_folder, "full_en.txt")):
                    en_sample = extract_meaningful_sample(os.path.join(target_folder, "full_en.txt"), 4000)
                    
    # 2. Check FLTRP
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
                                zh_sample = get_first_valid_chapter(os.path.join(target_folder, "zh"))
                                en_sample = get_first_valid_chapter(os.path.join(target_folder, "en"))
                                if not zh_sample and os.path.exists(os.path.join(target_folder, "full_zh.txt")):
                                    zh_sample = extract_meaningful_sample(os.path.join(target_folder, "full_zh.txt"), 4000)
                                if not en_sample and os.path.exists(os.path.join(target_folder, "full_en.txt")):
                                    en_sample = extract_meaningful_sample(os.path.join(target_folder, "full_en.txt"), 4000)
                                break
                break

    # Save individual reader json
    reader_data = {
        "id": b_id,
        "title_zh": b["title_zh"],
        "title_en": b["title_en"],
        "category": b["category"],
        "author": b["author_zh"],
        "zh_text": zh_sample,
        "en_text": en_sample,
        "has_content": bool(zh_sample or en_sample)
    }
    
    b["has_sample"] = reader_data["has_content"]
    
    out_file = os.path.join(reader_out_dir, f"{b_id}.json")
    with open(out_file, 'w', encoding='utf-8') as f:
        json.dump(reader_data, f, ensure_ascii=False, indent=2)
        
    if reader_data["has_content"]:
        success_count += 1

# Re-save books_web.json with updated has_sample
with open(os.path.join(data_dir, "books_web.json"), 'w', encoding='utf-8') as f:
    json.dump(web_data, f, ensure_ascii=False)

print("\n" + "="*50)
print(f"All Reader Files Generated in: {reader_out_dir}")
print(f"Total Books: {len(books)}")
print(f"Books with verified reader content: {success_count} / {len(books)} ({success_count/len(books)*100:.1f}%)")
print("="*50)
