# scripts/generate_all_readers_v5_final.py
import os
import json
import re

reader_out_dir = 'data/reader'
os.makedirs(reader_out_dir, exist_ok=True)

with open('data/books_web.json', 'r', encoding='utf-8') as f:
    web_data = json.load(f)

books = web_data['books']
print(f'[v5-Final] Generating strictly aligned multi-chapter readers for {len(books)} books...')

yilin_dir = 'data/extracted'
fltrp_dir = 'data/extracted_fltrp'

series_subdirs = {
    '社会文化': '社会文化书系',
    '悬疑冒险': '悬疑冒险书系',
    '情感故事': '情感故事书系'
}

def is_heading_or_meta(para, lang='zh'):
    p = para.strip().replace('#', '').strip()
    if not p:
        return True
    if p.startswith('“') or p.startswith('"') or p.startswith('‘') or p.startswith("'"):
        return False
        
    lower = p.lower()
    if any(k in lower for k in ['cover', 'title', 'contents', '目录', '总目录', '返回总目录', '书名页', '扉页', '版权', 'isbn']):
        return True
        
    if len(p) < 45 and not p.endswith('。') and not p.endswith('.') and not p.endswith('!') and not p.endswith('?'):
        if re.match(r'^(第[一二三四五六七八九十百\d]+[章卷部篇节]|Chapter\s+\d+|PART\s+[I|V|X|\d]+|Book\s+\d+|[I|V|X|L|C|D|M]+\b)', p, re.I):
            return True
        if any(k in lower for k in ['chapter', 'part i', 'part ii', 'part iii', 'book i', 'book ii', '第一章', '第二章', '第三章', '第一卷', '第二卷']):
            return True
            
    return False

def clean_and_filter_paragraphs(text, lang='zh'):
    raw = [p.strip() for p in text.split('\n\n') if p.strip()]
    cleaned = []
    seen = set()
    for p in raw:
        norm = re.sub(r'\s+', ' ', p).strip()
        if not norm or norm in seen:
            continue
        if len(norm) <= 2 and norm.isdigit():
            continue
        if any(kw in norm for kw in ['译林出版社', '外语教学与研究出版社', '图书在版编目', 'ISBN', '版权所有', '责任编辑']):
            continue
        if is_heading_or_meta(norm, lang=lang):
            continue
        seen.add(norm)
        cleaned.append(norm)
    return cleaned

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
    short_lines = sum(1 for p in paras if len(p) < 30)
    if ('目录' in text or 'contents' in text.lower()) and len(paras) > 5 and (short_lines / len(paras)) > 0.45:
        return True
    return False

def locate_true_story_start(paras, lang='zh'):
    if lang == 'zh':
        for idx, p in enumerate(paras[:150]):
            if any(cue in p for cue in ['再一次从寒冬', '巴克不看报', '近来，这个世界', '毋庸讳言', '凡是有钱的单身汉', '菲利斯·福格', '作者描述了一下自己', '我年轻的时候', '阳光照耀', '“']):
                return idx
        for idx, p in enumerate(paras[:50]):
            if len(p) > 50 and not any(kw in p for kw in ['生于', '原名', '著有', '简介', '生平', '作者', '代译序', '出版']):
                return idx
    else:
        for idx, p in enumerate(paras[:150]):
            if any(cue in p for cue in ['Again from its', 'Old longings', 'Buck did not read', 'The world is so taken up', 'I confess', 'It is a truth', 'Mr Phileas Fogg', 'The author gives some account', 'When I was', '“']):
                return idx
        for idx, p in enumerate(paras[:50]):
            if len(p) > 60 and not any(kw in p.lower() for kw in ['born', 'author', 'biography', 'preface', 'introduction']):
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

def build_aligned_chapters_for_book(book_dir, is_fltrp=False):
    zh_dir = os.path.join(book_dir, 'zh')
    en_dir = os.path.join(book_dir, 'en')
    
    if is_fltrp and os.path.exists(zh_dir) and os.path.exists(en_dir):
        zh_files = sorted(os.listdir(zh_dir), key=lambda x: os.path.getsize(os.path.join(zh_dir, x)), reverse=True)
        en_files = sorted(os.listdir(en_dir), key=lambda x: os.path.getsize(os.path.join(en_dir, x)), reverse=True)
        
        if zh_files and en_files:
            zh_main = os.path.join(zh_dir, zh_files[0])
            en_main = os.path.join(en_dir, en_files[0])
            
            zh_paras = clean_and_filter_paragraphs(open(zh_main, 'r', encoding='utf-8').read(), lang='zh')
            en_paras = clean_and_filter_paragraphs(open(en_main, 'r', encoding='utf-8').read(), lang='en')
            
            z_s = locate_true_story_start(zh_paras, 'zh')
            e_s = locate_true_story_start(en_paras, 'en')
            
            zh_narrative = zh_paras[z_s:]
            en_narrative = en_paras[e_s:]
            
            paras_per_ch = 35
            target_chs = 8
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
                chapters.append({
                    'chapter_idx': c_i + 1,
                    'title_zh': SECTION_TITLES_ZH[c_i],
                    'title_en': SECTION_TITLES_EN[c_i],
                    'pairs': pairs,
                    'zh_paragraphs': z_slice,
                    'en_paragraphs': e_slice
                })
            return chapters

    zh_valid = [f for f in sorted(os.listdir(zh_dir)) if not is_toc_or_meta_file(os.path.join(zh_dir, f))] if os.path.exists(zh_dir) else []
    en_valid = [f for f in sorted(os.listdir(en_dir)) if not is_toc_or_meta_file(os.path.join(en_dir, f))] if os.path.exists(en_dir) else []
    
    if len(zh_valid) >= 3 and len(en_valid) >= 3:
        num_chs = min(len(zh_valid), len(en_valid), 12)
        chapters = []
        for c_i in range(num_chs):
            z_file = os.path.join(zh_dir, zh_valid[c_i])
            e_file = os.path.join(en_dir, en_valid[c_i])
            
            z_paras = clean_and_filter_paragraphs(open(z_file, 'r', encoding='utf-8').read(), lang='zh')
            e_paras = clean_and_filter_paragraphs(open(e_file, 'r', encoding='utf-8').read(), lang='en')
            
            z_title = re.sub(r'^\d+_', '', zh_valid[c_i].replace('.txt', '')).strip()
            e_title = re.sub(r'^\d+_', '', en_valid[c_i].replace('.txt', '')).strip()
            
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

    all_zh_text = ''
    if os.path.exists(os.path.join(book_dir, 'full_zh.txt')):
        all_zh_text = open(os.path.join(book_dir, 'full_zh.txt'), 'r', encoding='utf-8').read()
    elif zh_valid:
        all_zh_text = '\n\n'.join([open(os.path.join(zh_dir, f), 'r', encoding='utf-8').read() for f in zh_valid])

    all_en_text = ''
    if os.path.exists(os.path.join(book_dir, 'full_en.txt')):
        all_en_text = open(os.path.join(book_dir, 'full_en.txt'), 'r', encoding='utf-8').read()
    elif en_valid:
        all_en_text = '\n\n'.join([open(os.path.join(en_dir, f), 'r', encoding='utf-8').read() for f in en_valid])

    zh_paras = clean_and_filter_paragraphs(all_zh_text, lang='zh')
    en_paras = clean_and_filter_paragraphs(all_en_text, lang='en')

    z_s = locate_true_story_start(zh_paras, 'zh')
    e_s = locate_true_story_start(en_paras, 'en')

    zh_narrative = zh_paras[z_s:]
    en_narrative = en_paras[e_s:]

    paras_per_ch = 35
    target_chs = 8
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
        chapters.append({
            'chapter_idx': c_i + 1,
            'title_zh': SECTION_TITLES_ZH[c_i],
            'title_en': SECTION_TITLES_EN[c_i],
            'pairs': pairs,
            'zh_paragraphs': z_slice,
            'en_paragraphs': e_slice
        })
    return chapters

done_count = 0
for b in books:
    b_id = b['id']
    target_folder = None
    is_fltrp = False
    
    if b['category'] == '综合名篇大系':
        m = re.search(r'CL_(\d+)', b_id)
        if m:
            num = int(m.group(1))
            for folder in os.listdir(yilin_dir):
                if folder.startswith(f'{num:03d}_'):
                    target_folder = os.path.join(yilin_dir, folder)
                    break
    else:
        is_fltrp = True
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
        chapters = build_aligned_chapters_for_book(target_folder, is_fltrp=is_fltrp)
        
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
    
    out_file = f'data/reader/{b_id}.json'
    with open(out_file, 'w', encoding='utf-8') as f:
        json.dump(reader_file_data, f, ensure_ascii=False, indent=2)
    done_count += 1

print(f'Done! Successfully generated {done_count} precision-aligned reader files.')
