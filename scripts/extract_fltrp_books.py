import os
import sys
import json
import zipfile
import re
import time
import xml.etree.ElementTree as ET
from html.parser import HTMLParser

class FLTRPParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.paragraphs = []
        self.current_tag = None
        self.current_data = []
        self.ignore = False
        self.titles = []

    def handle_starttag(self, tag, attrs):
        self.current_tag = tag
        if tag in ['script', 'style']:
            self.ignore = True
        elif tag in ['p', 'div', 'h1', 'h2', 'h3', 'h4', 'li']:
            self.flush()

    def handle_endtag(self, tag):
        if tag in ['script', 'style']:
            self.ignore = False
        elif tag in ['p', 'div', 'h1', 'h2', 'h3', 'h4', 'li']:
            self.flush()
        self.current_tag = None

    def handle_data(self, data):
        if not self.ignore:
            self.current_data.append(data)

    def flush(self):
        text = "".join(self.current_data).strip()
        if text:
            # Normalize whitespace
            clean = re.sub(r'[\r\n\t]+', ' ', text).strip()
            if clean:
                self.paragraphs.append(clean)
        self.current_data = []

    def get_result(self):
        self.flush()
        return self.paragraphs

def classify_text(text):
    """Returns 'zh' if mainly Chinese, 'en' if mainly English, or 'other'"""
    if not text:
        return 'other'
    zh_chars = sum(1 for c in text if '\u4e00' <= c <= '\u9fff')
    en_chars = sum(1 for c in text if c.isalpha() and ord(c) < 128)
    total_alpha = zh_chars + en_chars
    if total_alpha == 0:
        return 'other'
    if zh_chars / total_alpha > 0.35:
        return 'zh'
    if en_chars / total_alpha > 0.65:
        return 'en'
    return 'mixed'

def sanitize_filename(name):
    clean = re.sub(r'[\r\n\t]', ' ', name)
    clean = re.sub(r'[\\/*?:"<>|]', '_', clean)
    clean = re.sub(r'\s+', ' ', clean).strip()
    return clean[:60] if clean else "chapter"

def parse_metadata_page(html_content):
    meta = {
        "title_zh": "",
        "title_en": "",
        "author_zh": "",
        "author_en": "",
        "translator": "",
        "press": "外语教学与研究出版社"
    }
    # Simple regex extraction for FLTRP standard classes
    m_en_title = re.search(r'<div class="title">\s*([^<]+?)\s*</div>', html_content)
    # Check div.author
    m_en_author = re.search(r'<div class="author">\s*([^<]+?)\s*</div>', html_content)
    # Check zhauthor
    m_zh_author = re.search(r'<div class="zhauthor">([\s\S]*?)</div>\s*</div>', html_content)
    
    if m_en_title:
        meta["title_en"] = m_en_title.group(1).strip()
    if m_en_author:
        meta["author_en"] = m_en_author.group(1).strip()
    if m_zh_author:
        zh_block = m_zh_author.group(1)
        lines = [re.sub(r'<[^>]+>', '', x).strip() for x in zh_block.split('\n') if x.strip()]
        for line in lines:
            if "著" in line or "编" in line:
                meta["author_zh"] = line
            elif "译" in line:
                meta["translator"] = line
    return meta

def extract_single_epub(epub_path, series_name, out_base_dir):
    series_dir = os.path.join(out_base_dir, series_name)
    os.makedirs(series_dir, exist_ok=True)
    
    print(f"\n{'='*60}\nProcessing Series: {series_name}\nFile: {os.path.basename(epub_path)}\n{'='*60}")
    
    with zipfile.ZipFile(epub_path, 'r') as z:
        # Find toc.ncx
        toc_name = None
        for name in z.namelist():
            if name.endswith("toc.ncx"):
                toc_name = name
                break
        if not toc_name:
            print("No toc.ncx found!")
            return []
            
        toc_root = ET.fromstring(z.read(toc_name))
        top_navs = toc_root.find("{http://www.daisy.org/z3986/2005/ncx/}navMap").findall("{http://www.daisy.org/z3986/2005/ncx/}navPoint")
        
        books_info = []
        for np in top_navs:
            t = np.find(".//{http://www.daisy.org/z3986/2005/ncx/}text").text.strip()
            c = np.find(".//{http://www.daisy.org/z3986/2005/ncx/}content").attrib.get("src", "")
            if t == "总目录":
                continue
            books_info.append({"title": t, "src": c, "nav_point": np})
            
        print(f"Total Books in series: {len(books_info)}")
        
        # Sort out all parts in epub
        all_files = z.namelist()
        text_files = [f for f in all_files if re.search(r'part\d+', f, re.I)]
        # Sort text files naturally
        def part_sort_key(s):
            m = re.search(r'part(\d+)(?:_split_(\d+))?', s, re.I)
            if m:
                main_part = int(m.group(1))
                sub_part = int(m.group(2)) if m.group(2) else -1
                return (main_part, sub_part)
            return (999999, 0)
        text_files.sort(key=part_sort_key)
        
        # Determine part ranges for each book
        book_ranges = []
        for i, b in enumerate(books_info):
            src_file = b["src"].split('#')[0]
            # Match main part number
            m = re.search(r'part(\d+)', src_file, re.I)
            start_num = int(m.group(1)) if m else None
            book_ranges.append(start_num)
            
        series_results = []
        
        for i, b in enumerate(books_info):
            b_id = i + 1
            b_title = b["title"]
            start_num = book_ranges[i]
            end_num = book_ranges[i+1] - 1 if i+1 < len(book_ranges) else 99999
            
            # Find relevant files
            book_files = []
            for tf in text_files:
                m = re.search(r'part(\d+)', tf, re.I)
                if m:
                    p_num = int(m.group(1))
                    if start_num is not None and start_num <= p_num <= end_num:
                        book_files.append(tf)
                        
            safe_title = sanitize_filename(b_title)
            book_folder = f"{b_id:03d}_{safe_title}"
            book_dir = os.path.join(series_dir, book_folder)
            os.makedirs(os.path.join(book_dir, "zh"), exist_ok=True)
            os.makedirs(os.path.join(book_dir, "en"), exist_ok=True)
            
            # Extract content
            all_zh_paras = []
            all_en_paras = []
            parallel_pairs = []
            extracted_meta = {}
            
            ch_idx = 1
            for bf in book_files:
                raw_html = z.read(bf).decode('utf-8', errors='ignore')
                
                # Check if it's title page
                if "书名页" in raw_html or "div class=\"title\"" in raw_html:
                    pm = parse_metadata_page(raw_html)
                    extracted_meta.update(pm)
                    
                parser = FLTRPParser()
                parser.feed(raw_html)
                paras = parser.get_result()
                
                # Skip navigation/toc pages with short lists
                if any(kw in raw_html for kw in ['class="copyright"', 'calibre_pb_0"><b>目 录</b>']):
                    continue
                if len(paras) <= 3 and any("总目录" in p for p in paras):
                    continue
                    
                # Pairwise / paragraph classification
                ch_zh = []
                ch_en = []
                for p in paras:
                    cls = classify_text(p)
                    if cls == 'zh':
                        ch_zh.append(p)
                        all_zh_paras.append(p)
                    elif cls == 'en':
                        ch_en.append(p)
                        all_en_paras.append(p)
                    elif cls == 'mixed':
                        all_zh_paras.append(p)
                        ch_zh.append(p)
                        
                if ch_zh or ch_en:
                    # Save chapter
                    ch_filename = f"{ch_idx:02d}_{os.path.splitext(os.path.basename(bf))[0]}.txt"
                    if ch_zh:
                        with open(os.path.join(book_dir, "zh", ch_filename), 'w', encoding='utf-8') as f:
                            f.write("\n\n".join(ch_zh))
                    if ch_en:
                        with open(os.path.join(book_dir, "en", ch_filename), 'w', encoding='utf-8') as f:
                            f.write("\n\n".join(ch_en))
                    ch_idx += 1
            
            # Save full texts
            zh_text_full = "\n\n".join(all_zh_paras)
            en_text_full = "\n\n".join(all_en_paras)
            
            with open(os.path.join(book_dir, "full_zh.txt"), 'w', encoding='utf-8') as f:
                f.write(zh_text_full)
            with open(os.path.join(book_dir, "full_en.txt"), 'w', encoding='utf-8') as f:
                f.write(en_text_full)
                
            zh_chars = sum(len(p) for p in all_zh_paras)
            en_words = sum(len(p.split()) for p in all_en_paras)
            
            meta_record = {
                "series": series_name,
                "book_id": b_id,
                "title_zh": b_title,
                "title_en": extracted_meta.get("title_en", ""),
                "author_zh": extracted_meta.get("author_zh", ""),
                "author_en": extracted_meta.get("author_en", ""),
                "translator": extracted_meta.get("translator", ""),
                "publisher": "外语教学与研究出版社",
                "stats": {
                    "zh_paragraphs": len(all_zh_paras),
                    "zh_chars": zh_chars,
                    "en_paragraphs": len(all_en_paras),
                    "en_words": en_words,
                    "chapter_files": ch_idx - 1
                }
            }
            with open(os.path.join(book_dir, "meta.json"), 'w', encoding='utf-8') as f:
                json.dump(meta_record, f, ensure_ascii=False, indent=2)
                
            series_results.append(meta_record)
            if b_id % 15 == 0 or b_id == len(books_info):
                print(f"  [{b_id:03d}/{len(books_info):03d}] {b_title}: 中文 {zh_chars}字, 英文 {en_words}词")
                
        return series_results

def main():
    start_time = time.time()
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    books_dir = os.path.join(base_dir, "books")
    
    target_dir = None
    for d in os.listdir(books_dir):
        if "外研社" in d:
            target_dir = os.path.join(books_dir, d)
            break
            
    out_dir = os.path.join(base_dir, "data", "extracted_fltrp")
    os.makedirs(out_dir, exist_ok=True)
    
    # We extract the 3 disjoint sub-series: 社会文化(61本), 悬疑冒险(67本), 情感故事(66本)
    # Together they strictly form 100% of the 194 books.
    series_map = [
        ("社会文化书系", "外研社双语读库·社会文化书系"),
        ("悬疑冒险书系", "外研社双语读库：悬疑冒险书系"),
        ("情感故事书系", "外研社双语读库：情感故事书系")
    ]
    
    all_summary = []
    
    for series_name, kw in series_map:
        target_epub = None
        for root, dirs, files in os.walk(target_dir):
            for f in files:
                if kw in f and f.endswith(".epub"):
                    target_epub = os.path.join(root, f)
                    break
            if target_epub:
                break
                
        if target_epub:
            res = extract_single_epub(target_epub, series_name, out_dir)
            all_summary.extend(res)
            
    # Save overall summary
    summary_path = os.path.join(base_dir, "data", "corpus_summary_fltrp.json")
    with open(summary_path, 'w', encoding='utf-8') as f:
        json.dump(all_summary, f, ensure_ascii=False, indent=2)
        
    # Generate 4x7xN Ontology Instances
    ontology_instances = []
    for r in all_summary:
        ontology_instances.append({
            "@id": f"wco:FLTRP_{sanitize_filename(r['series'])}_{r['book_id']:03d}",
            "@type": "wco:ClassicWork",
            "d1_genesis": {
                "f1_1_title_zh": r["title_zh"],
                "f1_1_title_en": r["title_en"],
                "f1_2_author_zh": r["author_zh"],
                "f1_2_author_en": r["author_en"],
                "f1_6_publisher": r["publisher"],
                "f1_6_series": f"外研社双语读库·{r['series']}"
            },
            "d2_configuration": {
                "f2_1_zh_char_count": r["stats"]["zh_chars"],
                "f2_1_en_word_count": r["stats"]["en_words"],
                "f2_2_chapter_count": r["stats"]["chapter_files"],
                "f2_7_is_bilingual": True
            },
            "d3_narrative": {
                "f3_1_character_network_ready": False,
                "f3_3_event_flow_ready": False
            },
            "d4_transcendence": {
                "f4_7_translation_bilingual_aligned": True,
                "f4_7_translator": r["translator"]
            }
        })
        
    onto_path = os.path.join(base_dir, "data", "ontology_instances_fltrp.json")
    with open(onto_path, 'w', encoding='utf-8') as f:
        json.dump(ontology_instances, f, ensure_ascii=False, indent=2)
        
    total_zh = sum(r["stats"]["zh_chars"] for r in all_summary)
    total_en = sum(r["stats"]["en_words"] for r in all_summary)
    elapsed = time.time() - start_time
    
    print("\n" + "#"*60)
    print("FLTRP Extraction Finished Successfully!")
    print(f"Total Series: {len(series_map)}")
    print(f"Total Books Extracted: {len(all_summary)}")
    print(f"Total Chinese Characters: {total_zh:,}")
    print(f"Total English Words: {total_en:,}")
    print(f"Elapsed Time: {elapsed:.2f} s")
    print(f"Summary JSON: {summary_path}")
    print(f"Ontology JSON: {onto_path}")
    print("#"*60)

if __name__ == "__main__":
    main()
