# scripts/generate_all_readers_v4_precision.py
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
print(f'[v4-Precision] Generating strictly aligned multi-chapter readers for {len(books)} books...')

yilin_dir = os.path.join(data_dir, 'extracted')
fltrp_dir = os.path.join(data_dir, 'extracted_fltrp')

series_subdirs = {
    '社会文化': '社会文化书系',
    '悬疑冒险': '悬疑冒险书系',
    '情感故事': '情感故事书系'
}

def is_toc_or_meta_file(file_path):
    fn = os.path.basename(file_path).lower()
    if any(k in fn for k in ['cover', 'title', '扉页', '版权', 'cip']):
        return True
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            text = f.read()
    except Exception:
        return True
    if len(text.strip()) < 120:
        return True
    paras = [p.strip() for p in text.split('\n\n') if p.strip()]
    if not paras:
        return True
    # If file has TOC keywords and many short chapter lines
    short_lines = sum(1 for p in paras if len(p) < 30)
    if ('目录' in text or 'contents' in text.lower()) and len(paras) > 5 and (short_lines / len(paras)) > 0.5:
        return True
    return False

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
        if any(kw in norm for kw in ['书名页', '总目录', '返回总目录', '译林出版社', '外语教学与研究出版社', '图书在版编目', 'ISBN', '版权所有', '责任编辑']):
            continue
        seen.add(norm)
        cleaned.append(norm)
    return cleaned

def extract_valid_chapter_files(dir_path):
    if not os.path.exists(dir_path):
        return []
    valid = []
    for f in sorted(os.listdir(dir_path)):
        if not f.endswith('.txt'):
            continue
        p = os.path.join(dir_path, f)
        if not is_toc_or_meta_file(p):
            valid.append(f)
    return valid

def get_chapter_title_and_paras(file_path, is_zh=True):
    with open(file_path, 'r', encoding='utf-8') as f:
        text = f.read()
    paras = clean_paragraph_list(text)
    if not paras:
        return ('', [])
    
    # Identify title from filename or first line
    fn = os.path.basename(file_path).replace('.txt', '')
    raw_title = re.sub(r'^\d+_', '', fn).strip()
    
    first_p = paras[0].replace('#', '').strip()
    if len(first_p) < 40 and not first_p.endswith('。') and not first_p.endswith('.'):
        raw_title = first_p
        paras = paras[1:] # Consume header para
    elif paras[0].startswith('#'):
        paras = paras[1:]
        
    return (raw_title, paras)

# Story Opening Detector for single-volume / long-corpus books
def locate_story_start_zh(paras):
    # Skip prefaces or author bio introductions
    for idx, p in enumerate(paras[:120]):
        # Literary opening cues: narrative start, quotes, famous openings
        if any(cue in p for cue in ['巴克不看报', '近来，这个世界', '菲利斯·福格', '作者描述了一下自己', '毋庸讳言', '凡是有钱的单身汉', '再一次从寒冬', '我年轻的时候', '“', '在']):
            if len(p) > 25:
                return idx
    # Fallback to the first substantial paragraph
    for idx, p in enumerate(paras[:40]):
        if len(p) > 50 and not any(kw in p for kw in ['简介', '作者', '序', '出版', '导读']):
            return idx
    return 0

def locate_story_start_en(paras):
    for idx, p in enumerate(paras[:120]):
        if any(cue in p for cue in ['Buck did not read', 'The world is so taken up', 'Mr Phileas Fogg', 'PART I', 'I confess', 'It is a truth', 'Again from its', '“', 'When I was']):
            if len(p) > 20:
                return idx
    for idx, p in enumerate(paras[:40]):
        if len(p) > 60 and not any(kw in p.lower() for kw in ['cover', 'title', 'preface', 'contents']):
            return idx
    return 0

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

def build_aligned_chapters_for_book(book_dir):
    zh_dir = os.path.join(book_dir, 'zh')
    en_dir = os.path.join(book_dir, 'en')
    
    zh_files = extract_valid_chapter_files(zh_dir)
    en_files = extract_valid_chapter_files(en_dir)
    
    # CASE 1: File-based chaptered book (both ZH & EN have >= 3 valid chapter files)
    if len(zh_files) >= 3 and len(en_files) >= 3:
        num_chs = min(len(zh_files), len(en_files), 12)
        chapters = []
        for c_i in range(num_chs):
            z_title, z_paras = get_chapter_title_and_paras(os.path.join(zh_dir, zh_files[c_i]), is_zh=True)
            e_title, e_paras = get_chapter_title_and_paras(os.path.join(en_dir, en_files[c_i]), is_zh=False)
            
            # Align pairs
            pairs = []
            max_p = max(len(z_paras), len(e_paras))
            for p_i in range(min(max_p, 55)):
                zp = z_paras[p_i] if p_i < len(z_paras) else ''
                ep = e_paras[p_i] if p_i < len(e_paras) else ''
                pairs.append({'zh': zp, 'en': ep})
                
            chapters.append({
                'chapter_idx': c_i + 1,
                'title_zh': z_title or f'第 {c_i+1} 章',
                'title_en': e_title or f'Chapter {c_i+1}',
                'pairs': pairs,
                'zh_paragraphs': z_paras[:55],
                'en_paragraphs': e_paras[:55]
            })
        return chapters

    # CASE 2: Single-volume / long-corpus book (requires precision start detection and synchronized chunking)
    all_zh_text = ''
    if os.path.exists(os.path.join(book_dir, 'full_zh.txt')):
        with open(os.path.join(book_dir, 'full_zh.txt'), 'r', encoding='utf-8') as f:
            all_zh_text = f.read()
    elif zh_files:
        all_zh_text = '\n\n'.join([open(os.path.join(zh_dir, f), 'r', encoding='utf-8').read() for f in zh_files])

    all_en_text = ''
    if os.path.exists(os.path.join(book_dir, 'full_en.txt')):
        with open(os.path.join(book_dir, 'full_en.txt'), 'r', encoding='utf-8') as f:
            all_en_text = f.read()
    elif en_files:
        all_en_text = '\n\n'.join([open(os.path.join(en_dir, f), 'r', encoding='utf-8').read() for f in en_files])

    zh_paras = clean_paragraph_list(all_zh_text)
    en_paras = clean_paragraph_list(all_en_text)

    # Locate true story start index
    z_start = locate_story_start_zh(zh_paras)
    e_start = locate_story_start_en(en_paras)

    zh_narrative = zh_paras[z_start:]
    en_narrative = en_paras[e_start:]

    target_chs = 8
    paras_per_ch = 35

    chapters = []
    for c_i in range(target_chs):
        z_slice = zh_narrative[c_i * paras_per_ch : (c_i + 1) * paras_per_ch]
        e_slice = en_narrative[c_i * paras_per_ch : (c_i + 1) * paras_per_ch]
        
        if not z_slice and not e_slice:
            break
            
        pairs = []
        max_p = max(len(z_slice), len(e_slice))
        for p_i in range(max_p):
            zp = z_slice[p_i] if p_i < len(z_slice) else ''
            ep = e_slice[p_i] if p_i < len(e_slice) else ''
            pairs.append({'zh': zp, 'en': ep})
            
        title_z = SECTION_TITLES_ZH[c_i] if c_i < len(SECTION_TITLES_ZH) else f'第 {c_i+1} 讲'
        title_e = SECTION_TITLES_EN[c_i] if c_i < len(SECTION_TITLES_EN) else f'Part {c_i+1}'
        
        # If the first paragraph is a short heading, adapt title
        if z_slice and len(z_slice[0]) < 35 and ('章' in z_slice[0] or '节' in z_slice[0] or '卷' in z_slice[0]):
            title_z = z_slice[0]
        if e_slice and len(e_slice[0]) < 40 and ('chapter' in e_slice[0].lower() or 'part' in e_slice[0].lower()):
            title_e = e_slice[0]
            
        chapters.append({
            'chapter_idx': c_i + 1,
            'title_zh': title_z,
            'title_en': title_e,
            'pairs': pairs,
            'zh_paragraphs': z_slice,
            'en_paragraphs': e_slice
        })
        
    return chapters

# Run for all 302 books
total_done = 0
for b in books:
    b_id = b['id']
    target_folder = None
    
    if b['category'] == '综合名篇大系':
        m = re.search(r'CL_(\d+)', b_id)
        if m:
            num = int(m.group(1))
            for folder in os.listdir(yilin_dir):
                if folder.startswith(f'{num:03d}_'):
                    target_folder = os.path.join(yilin_dir, folder)
                    break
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

    chapters = []
    if target_folder and os.path.exists(target_folder):
        chapters = build_aligned_chapters_for_book(target_folder)
        
    if not chapters:
        chapters = [{
            'chapter_idx': 1,
            'title_zh': '第一章',
            'title_en': 'Chapter 1',
            'pairs': [{'zh': b['title_zh'], 'en': b['title_en'] or b['title_zh']}],
            'zh_paragraphs': [b['title_zh']],
            'en_paragraphs': [b['title_en'] or b['title_zh']]
        }]
        
    reader_file_data = {
        'id': b_id,
        'title_zh': b['title_zh'],
        'title_en': b['title_en'] or b['title_zh'],
        'category': b['category'],
        'author': b['author_zh'],
        'total_chapters': len(chapters),
        'chapters': chapters
    }
    
    out_file = os.path.join(reader_out_dir, f'{b_id}.json')
    with open(out_file, 'w', encoding='utf-8') as f:
        json.dump(reader_file_data, f, ensure_ascii=False, indent=2)
    total_done += 1

print(f'Successfully generated {total_done} precision-aligned reader files!')
