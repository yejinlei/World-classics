import os
import sys
import json
import zipfile
import re
import time
from html.parser import HTMLParser

class TextExtractor(HTMLParser):
    def __init__(self):
        super().__init__()
        self.text_parts = []
        self.in_title = False
        self.title = ""
        self.ignore = False

    def handle_starttag(self, tag, attrs):
        if tag in ['h1', 'h2', 'h3', 'h4', 'h5', 'h6']:
            self.in_title = True
        elif tag in ['script', 'style']:
            self.ignore = True

    def handle_endtag(self, tag):
        if tag in ['h1', 'h2', 'h3', 'h4', 'h5', 'h6']:
            self.in_title = False
        elif tag in ['script', 'style']:
            self.ignore = False
        elif tag in ['p', 'div', 'br']:
            self.text_parts.append('\n')

    def handle_data(self, data):
        if self.ignore:
            return
        if self.in_title:
            self.title += data
        else:
            self.text_parts.append(data)

    def get_text(self):
        raw = "".join(self.text_parts)
        lines = [line.strip() for line in raw.split('\n')]
        paragraphs = [p for p in lines if p]
        return self.title.strip(), "\n\n".join(paragraphs)

def sanitize_filename(name):
    clean = re.sub(r'[\r\n\t]', ' ', name)
    clean = re.sub(r'[\\/*?:"<>|]', '_', clean)
    clean = re.sub(r'\s+', ' ', clean).strip()
    return clean[:50] if clean else "chapter"

def clean_html(html_str):
    cleaned = re.sub(r'<span class="math-super"><a[^>]*>\[\d+\]<\/a><\/span>', '', html_str)
    parser = TextExtractor()
    parser.feed(cleaned)
    return parser.get_text()

def is_english_text(text):
    if not text:
        return False
    alpha_chars = [c for c in text[:500] if c.isalpha()]
    if not alpha_chars:
        return False
    ascii_count = sum(1 for c in alpha_chars if ord(c) < 128)
    return (ascii_count / len(alpha_chars)) > 0.75

def process_books(limit=None):
    start_time = time.time()
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    books_dir = os.path.join(base_dir, "books")
    catalog_path = os.path.join(base_dir, "data", "catalog.json")
    out_dir = os.path.join(base_dir, "data", "extracted")
    os.makedirs(out_dir, exist_ok=True)
    
    with open(catalog_path, 'r', encoding='utf-8') as f:
        catalog = json.load(f)
        
    epub_files = [f for f in os.listdir(books_dir) if f.endswith(".epub")]
    if not epub_files:
        print("EPUB file not found.")
        return
    epub_path = os.path.join(books_dir, epub_files[0])
    
    target_books = catalog[:limit] if limit else catalog
    total_books = len(target_books)
    print(f"=== Starting extraction of {total_books} books ===")
    
    summary_records = []
    ontology_instances = []
    
    with zipfile.ZipFile(epub_path, 'r') as z:
        all_zip_names = set(z.namelist())
        
        for idx, b in enumerate(target_books, 1):
            b_id = b["book_id"]
            safe_title = sanitize_filename(b["title"])
            book_folder_name = f"{b_id:03d}_{safe_title}"
            book_dir = os.path.join(out_dir, book_folder_name)
            os.makedirs(os.path.join(book_dir, "zh"), exist_ok=True)
            os.makedirs(os.path.join(book_dir, "en"), exist_ok=True)
            
            start_p = b["start_part"]
            end_p = b["end_part"]
            
            zh_chapters = []
            en_chapters = []
            zh_full_text = []
            en_full_text = []
            
            ch_zh_idx = 1
            ch_en_idx = 1
            
            for p_num in range(start_p, end_p + 1):
                part_name = f"OEBPS/Text/part{p_num:04d}.xhtml"
                if part_name not in all_zip_names:
                    continue
                
                raw_html = z.read(part_name).decode('utf-8', errors='ignore')
                title, text = clean_html(raw_html)
                
                if not text and not title:
                    continue
                if len(text) < 40 and any(kw in title.lower() for kw in ['cover', '封面', '书名页', '目录']):
                    continue
                
                if is_english_text(text):
                    ch_title = sanitize_filename(title) if title else f"Chapter_{ch_en_idx:02d}"
                    filename = f"{ch_en_idx:02d}_{ch_title}.txt"
                    filepath = os.path.join(book_dir, "en", filename)
                    with open(filepath, 'w', encoding='utf-8') as f:
                        f.write(f"# {ch_title}\n\n{text}")
                    word_cnt = len(text.split())
                    en_chapters.append({"idx": ch_en_idx, "title": ch_title, "part": p_num, "words": word_cnt})
                    en_full_text.append(f"# {ch_title}\n\n{text}")
                    ch_en_idx += 1
                else:
                    ch_title = sanitize_filename(title) if title else f"第{ch_zh_idx:02d}章"
                    filename = f"{ch_zh_idx:02d}_{ch_title}.txt"
                    filepath = os.path.join(book_dir, "zh", filename)
                    with open(filepath, 'w', encoding='utf-8') as f:
                        f.write(f"# {ch_title}\n\n{text}")
                    char_cnt = len(text)
                    zh_chapters.append({"idx": ch_zh_idx, "title": ch_title, "part": p_num, "chars": char_cnt})
                    zh_full_text.append(f"# {ch_title}\n\n{text}")
                    ch_zh_idx += 1
            
            zh_chars = sum(c["chars"] for c in zh_chapters)
            en_words = sum(c["words"] for c in en_chapters)
            
            if zh_full_text:
                with open(os.path.join(book_dir, "full_zh.txt"), 'w', encoding='utf-8') as f:
                    f.write("\n\n\n".join(zh_full_text))
            if en_full_text:
                with open(os.path.join(book_dir, "full_en.txt"), 'w', encoding='utf-8') as f:
                    f.write("\n\n\n".join(en_full_text))
                    
            book_meta = {
                "book_id": b_id,
                "title": b["title"],
                "folder": book_folder_name,
                "part_range": [start_p, end_p],
                "stats": {
                    "zh_chapters": len(zh_chapters),
                    "zh_total_chars": zh_chars,
                    "en_chapters": len(en_chapters),
                    "en_total_words": en_words,
                },
                "chapters_zh": zh_chapters,
                "chapters_en": en_chapters
            }
            with open(os.path.join(book_dir, "meta.json"), 'w', encoding='utf-8') as f:
                json.dump(book_meta, f, ensure_ascii=False, indent=2)
                
            summary_records.append({
                "book_id": b_id,
                "title": b["title"],
                "folder": book_folder_name,
                "zh_chapters": len(zh_chapters),
                "zh_chars": zh_chars,
                "en_chapters": len(en_chapters),
                "en_words": en_words
            })
            
            # 4x7xN Ontology Instance Skeleton
            ontology_instances.append({
                "@id": f"wco:Work_{b_id:03d}",
                "@type": "wco:ClassicWork",
                "d1_genesis": {
                    "f1_1_title_zh": b["title"],
                    "f1_6_publisher": "译林出版社",
                    "f1_6_series": "双语译林文库(108册)"
                },
                "d2_configuration": {
                    "f2_1_zh_char_count": zh_chars,
                    "f2_1_en_word_count": en_words,
                    "f2_2_zh_chapter_count": len(zh_chapters),
                    "f2_2_en_chapter_count": len(en_chapters),
                    "f2_7_is_bilingual": bool(zh_chars > 0 and en_words > 0)
                },
                "d3_narrative": {
                    "f3_1_character_network_ready": False,
                    "f3_3_event_flow_ready": False
                },
                "d4_transcendence": {
                    "f4_7_translation_bilingual_aligned": bool(zh_chars > 0 and en_words > 0)
                }
            })
            
            if idx % 10 == 0 or idx == total_books:
                print(f"[{idx:03d}/{total_books:03d}] {b['title']}: 中文 {len(zh_chapters)}章 ({zh_chars}字), 英文 {len(en_chapters)}章 ({en_words}词)")

    # Save summary and ontology metadata
    summary_path = os.path.join(base_dir, "data", "corpus_summary.json")
    with open(summary_path, 'w', encoding='utf-8') as f:
        json.dump(summary_records, f, ensure_ascii=False, indent=2)
        
    ontology_path = os.path.join(base_dir, "data", "ontology_instances.json")
    with open(ontology_path, 'w', encoding='utf-8') as f:
        json.dump(ontology_instances, f, ensure_ascii=False, indent=2)
        
    elapsed = time.time() - start_time
    total_zh_chars = sum(r["zh_chars"] for r in summary_records)
    total_en_words = sum(r["en_words"] for r in summary_records)
    print("\n" + "="*50)
    print(f"Extraction Completed in {elapsed:.2f} seconds!")
    print(f"Total Books: {total_books}")
    print(f"Total Chinese Characters: {total_zh_chars:,}")
    print(f"Total English Words: {total_en_words:,}")
    print(f"Corpus Summary saved to: {summary_path}")
    print(f"Ontology Skeleton saved to: {ontology_path}")
    print("="*50)

if __name__ == "__main__":
    limit = int(sys.argv[1]) if len(sys.argv) > 1 and sys.argv[1].isdigit() else None
    process_books(limit=limit)
