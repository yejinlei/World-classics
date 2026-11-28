# scripts/generate_all_readers_v3.py
import os
import json
import re

base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
data_dir = os.path.join(base_dir, 'data')
reader_out_dir = os.path.join(data_dir, 'reader')
os.makedirs(reader_out_dir, exist_ok=True)

with open(os.path.join(data_dir, 'books_web.json'), 'r', encoding='utf-8') as f:
    web_data = json.load(f)

books = web_data['books']
print(f'[v3] Generating robust multi-chapter reader files for {len(books)} books...')

yilin_dir = os.path.join(data_dir, 'extracted')
fltrp_dir = os.path.join(data_dir, 'extracted_fltrp')

series_subdirs = {
    '社会文化': '社会文化书系',
    '悬疑冒险': '悬疑冒险书系',
    '情感故事': '情感故事书系'
}

def clean_paragraph_list(text):
    raw = [p.strip() for p in text.split('\n\n') if p.strip()]
    cleaned = []
    seen = set()
    for p in raw:
        norm = re.sub(r'\s+', ' ', p).strip()
        if not norm or norm in seen:
            continue
        if len(norm) <= 2 and norm.isdigit():
            continue
        # Filter publisher & copyright boilerplate
        if any(kw in norm for kw in ['书名', '作者', '译林出版社', '外语教学与研究出版社', '图书在版编目', 'ISBN', '版权所有', '责任编辑']):
            continue
        seen.add(norm)
        cleaned.append(norm)
    return cleaned

def is_junk_file(text, filename=''):
    if len(text.strip()) < 350:
        return True
    lower = filename.lower()
    if any(kw in lower for kw in ['cover', 'title', '扉页', '版权', 'cip', '目录', 'contents']):
        return True
    return False

def extract_chapters_from_files(dir_path, max_chapters=12):
    if not os.path.exists(dir_path):
        return []
    files = sorted(os.listdir(dir_path))
    valid = []
    for f in files:
        if not f.endswith('.txt'):
            continue
        fp = os.path.join(dir_path, f)
        try:
            with open(fp, 'r', encoding='utf-8') as file_obj:
                content = file_obj.read()
        except Exception:
            continue
        if is_junk_file(content, f):
            continue
        paras = clean_paragraph_list(content)
        if len(paras) >= 3:
            raw_title = f.replace('.txt', '')
            raw_title = re.sub(r'^\d+_', '', raw_title).strip()
            if paras and (paras[0].startswith('#') or len(paras[0]) < 35):
                heading = paras[0].replace('#', '').strip()
                if len(heading) > 1 and not heading.isdigit():
                    raw_title = heading
            valid.append({
                'filename': f,
                'title': raw_title,
                'paragraphs': paras[:65]
            })
            if len(valid) >= max_chapters:
                break
    return valid

SECTION_TITLES_ZH = [
    '第 1 讲: 缘起与序章',
    '第 2 讲: 命运初显',
    '第 3 讲: 剧情渐进',
    '第 4 讲: 冲突交织',
    '第 5 讲: 沉浮试炼',
    '第 6 讲: 核心转折',
    '第 7 讲: 激流回响',
    '第 8 讲: 命运抉择',
    '第 9 讲: 潮落渐息',
    '第 10 讲: 归宿终章'
]

SECTION_TITLES_EN = [
    'Part 1: The Beginning',
    'Part 2: Destiny Unfolds',
    'Part 3: Rising Drama',
    'Part 4: Entwined Conflicts',
    'Part 5: Trials and Tribulations',
    'Part 6: Critical Turning Point',
    'Part 7: Resonating Currents',
    'Part 8: Crucial Choices',
    'Part 9: Settling Waters',
    'Part 10: Final Resolution'
]

def chunk_long_corpus_into_chapters(all_paras, lang='zh', target_chunks=8, paras_per_chunk=35):
    total = len(all_paras)
    if total == 0:
        return []
    if total < 60:
        c_count = max(2, min(total // 10, target_chunks))
    else:
        c_count = min(target_chunks, max(4, total // paras_per_chunk))
        
    chunk_size = max(15, total // c_count)
    chunks = []
    
    for i in range(c_count):
        start = i * chunk_size
        end = (i + 1) * chunk_size if i < c_count - 1 else total
        c_paras = all_paras[start:end]
        if not c_paras:
            continue
            
        title = None
        for p in c_paras[:3]:
            fl = p.split('\n')[0].strip().replace('#', '').strip()
            if re.match(r'^(第[一二三四五六七八九十百\d]+[章卷部篇节]|Chapter\s+\d+|PART\s+\d+|Book\s+\d+)', fl, re.I):
                title = fl[:35]
                break
                
        if not title:
            if lang == 'zh':
                title = SECTION_TITLES_ZH[i] if i < len(SECTION_TITLES_ZH) else f'第 {i+1} 讲: 正文续篇'
            else:
                title = SECTION_TITLES_EN[i] if i < len(SECTION_TITLES_EN) else f'Part {i+1}: Continuation'
                
        chunks.append({
            'title': title,
            'paragraphs': c_paras[:60]
        })
        
    return chunks

def get_chapters_for_book(book_dir):
    zh_dir = os.path.join(book_dir, 'zh')
    en_dir = os.path.join(book_dir, 'en')
    
    zh_chapters = extract_chapters_from_files(zh_dir, max_chapters=12)
    en_chapters = extract_chapters_from_files(en_dir, max_chapters=12)
    
    # If file-based chapters are fewer than 3, it is a single-large-volume or few-files book!
    # Chunk the comprehensive text corpus
    if len(zh_chapters) < 3:
        all_zh_text = ''
        if os.path.exists(os.path.join(book_dir, 'full_zh.txt')):
            with open(os.path.join(book_dir, 'full_zh.txt'), 'r', encoding='utf-8') as f:
                all_zh_text = f.read()
        elif zh_chapters:
            all_zh_text = '\n\n'.join(['\n\n'.join(c['paragraphs']) for c in zh_chapters])
            
        zh_all_paras = clean_paragraph_list(all_zh_text)
        if zh_all_paras:
            zh_chapters = chunk_long_corpus_into_chapters(zh_all_paras, lang='zh', target_chunks=8)

    if len(en_chapters) < 3:
        all_en_text = ''
        if os.path.exists(os.path.join(book_dir, 'full_en.txt')):
            with open(os.path.join(book_dir, 'full_en.txt'), 'r', encoding='utf-8') as f:
                all_en_text = f.read()
        elif en_chapters:
            all_en_text = '\n\n'.join(['\n\n'.join(c['paragraphs']) for c in en_chapters])
            
        en_all_paras = clean_paragraph_list(all_en_text)
        if en_all_paras:
            en_chapters = chunk_long_corpus_into_chapters(en_all_paras, lang='en', target_chunks=8)
            
    return zh_chapters, en_chapters

count_generated = 0
for b in books:
    b_id = b['id']
    target_folder = None
    
    # 1. Yilin (CL_001 ~ CL_108)
    if b['category'] == '综合名篇大系':
        m = re.search(r'CL_(\d+)', b_id)
        if m:
            num = int(m.group(1))
            for folder in os.listdir(yilin_dir):
                if folder.startswith(f'{num:03d}_'):
                    target_folder = os.path.join(yilin_dir, folder)
                    break
    # 2. FLTRP (194 books)
    else:
        for cat_key, sub_name in series_subdirs.items():
            if cat_key in b['category']:
                m = re.search(r'CL_[^_]+_(\d+)', b_id)
                if m:
                    num = int(m.group(1))
                    cat_dir = os.path.join(fltrp_dir, sub_name)
                    if os.path.exists(cat_dir):
                        for folder in os.listdir(cat_dir):
                            if folder.startswith(f'{num:03d}_'):
                                target_folder = os.path.join(cat_dir, folder)
                                break
                break

    zh_chs = []
    en_chs = []
    if target_folder and os.path.exists(target_folder):
        zh_chs, en_chs = get_chapters_for_book(target_folder)
        
    num_chs = max(len(zh_chs), len(en_chs), 3) # Guarantee at least 3 chapters!
    
    final_chapters = []
    for c_i in range(num_chs):
        zc = zh_chs[c_i] if c_i < len(zh_chs) else {'title': f'第 {c_i+1} 讲', 'paragraphs': []}
        ec = en_chs[c_i] if c_i < len(en_chs) else {'title': f'Part {c_i+1}', 'paragraphs': []}
        
        zp_list = zc.get('paragraphs', [])
        ep_list = ec.get('paragraphs', [])
        
        # Build paragraph pairs
        pairs = []
        max_p = max(len(zp_list), len(ep_list))
        for p_i in range(max_p):
            zp = zp_list[p_i] if p_i < len(zp_list) else ''
            ep = ep_list[p_i] if p_i < len(ep_list) else ''
            pairs.append({'zh': zp, 'en': ep})
            
        final_chapters.append({
            'chapter_idx': c_i + 1,
            'title_zh': zc.get('title', f'第 {c_i+1} 讲'),
            'title_en': ec.get('title', f'Part {c_i+1}'),
            'pairs': pairs,
            'zh_paragraphs': zp_list,
            'en_paragraphs': ep_list
        })
        
    reader_file_data = {
        'id': b_id,
        'title_zh': b['title_zh'],
        'title_en': b['title_en'] or b['title_zh'],
        'category': b['category'],
        'author': b['author_zh'],
        'total_chapters': len(final_chapters),
        'chapters': final_chapters
    }
    
    out_file = os.path.join(reader_out_dir, f'{b_id}.json')
    with open(out_file, 'w', encoding='utf-8') as f:
        json.dump(reader_file_data, f, ensure_ascii=False, indent=2)
    count_generated += 1

print(f'Done! Successfully generated {count_generated} reader files.')
