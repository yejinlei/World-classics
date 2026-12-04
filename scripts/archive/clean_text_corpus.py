import os
import re
import json
import time

base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
data_dir = os.path.join(base_dir, "data")

# Patterns to completely eliminate lines/paragraphs
TRANSLATOR_PATTERNS = [
    re.compile(r'^\s*([^\n\r]+?)\s*(?:[（(].*?[)）])?\s*(?:译|翻译|英译|中译|校译|编译)\s*$', re.I),
    re.compile(r'^\s*(?:译者|翻译|译\s*者|译\s*注|校\s*译)\s*[:：]\s*.*$', re.I),
    re.compile(r'^\s*Translated\s+by\s+.*$', re.I),
    re.compile(r'^\s*Translator(?:\'s)?(?:\s+Note)?\s*[:：]?.*$', re.I),
    re.compile(r'^\s*【?\s*译者(?:简介|序|前言|后记|的话)?\s*】?\s*$', re.I),
]

PUBLISHER_PATTERNS = [
    re.compile(r'.*(?:外语教学与研究出版社|译林出版社|人民文学出版社|商务印书馆|上海译文出版社).*', re.I),
    re.compile(r'.*(?:Foreign\s+Language\s+Teaching\s+and\s+Research\s+Press|Yilin\s+Press|Commercial\s+Press).*', re.I),
    re.compile(r'.*(?:Published\s+by|Publication\s+date|Publisher|All\s+rights\s+reserved|Copyright\s*©).*', re.I),
    re.compile(r'.*(?:版权所有|版权声明|翻印必究|独家所有|图书在版编目|CIP数据|ISBN\s*[\d\-X]+).*', re.I),
    re.compile(r'^\s*(?:责任编辑|特约编辑|装帧设计|责任印制|版次|印次|印张|字数|开本|定\s*价)\s*[:：].*$', re.I),
    re.compile(r'^\s*http://www\.[a-zA-Z0-9\-\.]+\.(?:com|cn|org|net).*$', re.I),
    re.compile(r'^\s*Beijing,\s*China\s*\d{5,6}.*$', re.I),
    re.compile(r'^\s*No\.\s*\d+\s+Xisanhuan.*$', re.I),
    re.compile(r'^\s*北京市海淀区西三环北路.*$', re.I),
]

def should_remove_line(line):
    s = line.strip()
    if not s:
        return False
    # Check translator
    for p in TRANSLATOR_PATTERNS:
        if p.match(s):
            return True
    # Check publisher
    for p in PUBLISHER_PATTERNS:
        if p.match(s):
            return True
    return False

def clean_text_file(filepath):
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
    except Exception:
        return 0
        
    lines = content.split('\n')
    new_lines = []
    removed_count = 0
    for line in lines:
        if should_remove_line(line):
            removed_count += 1
            continue
        new_lines.append(line)
        
    if removed_count > 0:
        cleaned_content = '\n'.join(new_lines)
        # Collapse multiple empty lines
        cleaned_content = re.sub(r'\n{3,}', '\n\n', cleaned_content).strip()
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(cleaned_content + '\n')
            
    return removed_count

def clean_meta_json(filepath):
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            meta = json.load(f)
    except Exception:
        return
        
    # Remove translator and publisher keys
    keys_to_del = ["translator", "publisher", "press", "series"]
    modified = False
    for k in keys_to_del:
        if k in meta:
            del meta[k]
            modified = True
            
    if modified:
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(meta, f, ensure_ascii=False, indent=2)

def main():
    start_time = time.time()
    total_files_checked = 0
    total_lines_removed = 0
    
    target_dirs = [
        os.path.join(data_dir, "extracted"),
        os.path.join(data_dir, "extracted_fltrp")
    ]
    
    for td in target_dirs:
        if not os.path.exists(td):
            continue
        for root, dirs, files in os.walk(td):
            for file in files:
                full_path = os.path.join(root, file)
                if file.endswith(".txt"):
                    total_files_checked += 1
                    cnt = clean_text_file(full_path)
                    total_lines_removed += cnt
                elif file == "meta.json":
                    clean_meta_json(full_path)
                    
    elapsed = time.time() - start_time
    print("="*60)
    print(f"Corpus Text Cleaning Finished in {elapsed:.2f} seconds")
    print(f"Total Text Files Checked: {total_files_checked}")
    print(f"Total Publisher / Translator Lines Stripped: {total_lines_removed}")
    print("="*60)

if __name__ == "__main__":
    main()
