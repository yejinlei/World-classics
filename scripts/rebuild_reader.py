# -*- coding: utf-8 -*-
"""从 extracted/{zh,en}/ 或 extracted_fltrp/{full_zh,full_en}.txt 重建 reader。

两种源结构：
1. data/extracted/NNN_书名/{zh,en}/*.txt —— 每章一个文件（数字编号书）
2. data/extracted_fltrp/书系/NNN_书名/{full_zh.txt, full_en.txt, meta.json} —— 整本一大文件（悬疑/情感/社会）

重建流程：
- 源1（extracted）：文件级 DP 对齐 → aligner 段落对齐
- 源2（fltrp）：正文内切章节 → 章节级 DP 对齐 → aligner 段落对齐
"""
import os, sys, json, re, math

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from aligner import build_pairs, audit


# ============================================================
# 通用工具
# ============================================================

def file_seq(f):
    m = re.match(r'^(\d+)_', f)
    if m: return int(m.group(1))
    m = re.match(r'^(\d+)', f)
    if m: return int(m.group(1))
    return -1


def clean_paras(text):
    if not text: return []
    text = text.replace('\r\n', '\n').replace('\r', '\n')
    paras = re.split(r'\n\s*\n', text)
    out = []
    for p in paras:
        p = p.strip()
        if not p: continue
        if re.match(r'^[\s#\-=*_]+$', p): continue
        if p.startswith('#'): p = p.lstrip('#').strip()
        out.append(p)
    return out


def zh_chars(paras):
    if isinstance(paras, str): paras = clean_paras(paras)
    return sum(len(re.sub(r'[\s\u3000]', '', p)) for p in paras)


def en_words(paras):
    if isinstance(paras, str): paras = clean_paras(paras)
    return sum(len(re.findall(r'[A-Za-z]+', p)) for p in paras)


def is_trivial_file(paras, metric):
    real = [p for p in paras if len(p) > 30]
    if metric < 300 and len(real) <= 1 and not any(len(p) > 100 for p in paras):
        return True
    if metric < 100 and len(paras) <= 2 and not any(len(p) > 100 for p in paras):
        return True
    if len(paras) > 0:
        head = paras[0].lower()
        toc_flags = ('目录', 'contents', '第01章', 'chapter_01', '第1章', 'chapter 1',
                     'dramatis', 'personae', '人物', '地点', 'scene',
                     'cover', '封面')
        if any(flag in head for flag in toc_flags) and len(real) <= 15:
            if not any(len(p) > 120 for p in paras):
                return True
    return False


# ============================================================
# 公共 DP 对齐（文件级 / 章节级 共用）
# ============================================================

def _dp_align(items_a, items_b, metric_a, metric_b, ratio):
    """通用内容长度 DP 对齐。metric_a/b 是预计算好的数组（长度 = len(items)）。
    返回 list[('M'|'Z'|'E', ai, bi)]。
    """
    # metric_a / metric_b 可以是 callable 或预计算好的数组
    if callable(metric_a): metric_a = [metric_a(x) for x in items_a]
    if callable(metric_b): metric_b = [metric_b(x) for x in items_b]
    na, nb = len(items_a), len(items_b)
    INF = float('inf')
    dp = [[INF] * (nb + 1) for _ in range(na + 1)]
    dp[0][0] = 0.0

    def match_cost(ma, mb):
        if ma <= 0 or mb <= 0: return 3.0
        return abs(math.log((ma / mb) / ratio))
    def skip_cost(m): return 0.6 if m < 600 else 2.5

    for i in range(na + 1):
        for j in range(nb + 1):
            if dp[i][j] >= INF: continue
            if i + 1 <= na and j + 1 <= nb:
                c = match_cost(metric_a[i], metric_b[j])
                nd = dp[i][j] + c
                if nd < dp[i + 1][j + 1]: dp[i + 1][j + 1] = nd
            if i + 1 <= na:
                c = skip_cost(metric_a[i])
                nd = dp[i][j] + c
                if nd < dp[i + 1][j]: dp[i + 1][j] = nd
            if j + 1 <= nb:
                c = skip_cost(metric_b[j])
                nd = dp[i][j] + c
                if nd < dp[i][j + 1]: dp[i][j + 1] = nd

    path = []
    i, j = na, nb
    while i > 0 or j > 0:
        if i >= 1 and j >= 1:
            c = match_cost(metric_a[i - 1], metric_b[j - 1])
            if abs(dp[i][j] - (dp[i - 1][j - 1] + c)) < 1e-9:
                path.append(('M', i - 1, j - 1)); i -= 1; j -= 1; continue
        if i >= 1:
            c = skip_cost(metric_a[i - 1])
            if abs(dp[i][j] - (dp[i - 1][j] + c)) < 1e-9:
                path.append(('Z', i - 1, None)); i -= 1; continue
        if j >= 1:
            c = skip_cost(metric_b[j - 1])
            if abs(dp[i][j] - (dp[i][j - 1] + c)) < 1e-9:
                path.append(('E', None, j - 1)); j -= 1; continue
        break
    path.reverse()
    return path


def _ratio(z_metrics, e_metrics):
    """计算全局 zh/en 比率，接受预计算好的 metric 数组。"""
    zt = sum(x for x in z_metrics if x > 50)
    et = sum(x for x in e_metrics if x > 50)
    r = (zt / et) if et else 1.75
    return max(1.2, min(r, 2.6))


# ============================================================
# 源1: data/extracted/NNN_书名/{zh,en}/*.txt —— 文件级对齐
# ============================================================

def align_files(zinfo, einfo, ratio):
    return _dp_align(zinfo, einfo,
                     lambda x: x['m'], lambda x: x['m'], ratio)


def load_chapters(zh_dir, en_dir):
    zh_files = sorted([f for f in os.listdir(zh_dir) if f.endswith('.txt')],
                      key=lambda f: file_seq(f))
    en_files = sorted([f for f in os.listdir(en_dir) if f.endswith('.txt')],
                      key=lambda f: file_seq(f))
    if not zh_files or not en_files: return None

    zinfo = []
    for f in zh_files:
        ps = clean_paras(open(os.path.join(zh_dir, f), encoding='utf-8').read())
        m = zh_chars(ps)
        zinfo.append({'f': f, 'm': m, 'paras': ps})
    einfo = []
    for f in en_files:
        ps = clean_paras(open(os.path.join(en_dir, f), encoding='utf-8').read())
        m = en_words(ps)
        einfo.append({'f': f, 'm': m, 'paras': ps})

    z_metrics = [x['m'] for x in zinfo]
    e_metrics = [x['m'] for x in einfo]
    ratio = _ratio(z_metrics, e_metrics)
    path = _dp_align(zinfo, einfo, z_metrics, e_metrics, ratio)

    chapters = []
    idx = 0
    for typ, zi0, ej0 in path:
        if typ != 'M': continue
        z = zinfo[zi0]; e = einfo[ej0]
        if is_trivial_file(z['paras'], z['m']) and is_trivial_file(e['paras'], e['m']):
            continue
        pairs = build_pairs(z['paras'], e['paras'])
        if not pairs: continue
        idx += 1
        z_title = re.sub(r'^[\d]+_', '', z['f']).replace('.txt', '').strip()
        e_title = re.sub(r'^[\d]+_', '', e['f']).replace('.txt', '').strip()
        chapters.append({
            'chapter_idx': idx,
            'title_zh': z_title or f'第 {idx} 章',
            'title_en': e_title or f'Chapter {idx}',
            'pairs': pairs,
            'zh_paragraphs': [p['zh'] for p in pairs],
            'en_paragraphs': [p['en'] for p in pairs],
        })
    return chapters if chapters else None


def rebuild_book(src_dir):
    """从 data/extracted/NNN_书名 重建。"""
    zh_dir = os.path.join(src_dir, 'zh')
    en_dir = os.path.join(src_dir, 'en')
    if not (os.path.isdir(zh_dir) and os.path.isdir(en_dir)):
        return None, 'no_zh_en_dirs'
    chs = load_chapters(zh_dir, en_dir)
    if not chs: return None, 'no_chapters'
    return chs, 'ok'


# ============================================================
# 源2: data/extracted_fltrp/书系/NNN_书名 —— 正文内按标题切分
# ============================================================

def find_body(text, lang='zh'):
    """找到正文起始位置。zh 搜中文标记，en 搜英文标记。"""
    if lang == 'zh':
        for m in ['返回总目录', '正 文', '正文']:
            idx = text.find(m)
            if idx >= 0:
                idx += len(m)
                return idx
        return 0
    else:
        for m in ['CONTINUED', 'CONTINUATION', 'PART FIRST']:
            idx = text.find(m)
            if idx >= 0:
                return idx
        return 0


def split_into_chapters(text, lang):
    """从正文中按章节标题切分。返回 [{'title':..., 'text':...}]。"""
    text = text.strip()
    if lang == 'zh':
        body_start = find_body(text, 'zh')
        body = text[body_start:].strip()
        pats = [
            r'\n\s*\n\s*(第[一二三四五六七八九十百千万零\d]+[章节回部卷篇节幕])',
            r'\n\s*\n\s*([一二三四五六七八九十百千万]+)',
        ]
    else:
        body = text  # en 可能无中文标记，直接搜
        pats = [
            r'\n\s*\n\s*(CHAPTER\s*[\dIVXLCDM]+)',
            r'\n\s*\n\s*(Chapter\s*\d+)',
            r'\n\s*\n\s*(PART\s*\d+)',
            r'\n\s*\n\s*(ACT\s*[\dIVXLCDM]+)',
            r'\n\s*\n\s*(Act\s*[\dIVXLCDM]+)',
            r'\n\s*\n\s*([IVXLCDM]{1,6})\s*\n',
        ]

    breaks = []
    for pat in pats:
        for m in re.finditer(pat, body, re.IGNORECASE):
            breaks.append((m.start(), m.group(1).strip()[:50]))
    breaks.sort(key=lambda x: x[0])

    # 去重（太近的 break 合并）
    deduped = [(0, '__START__')]
    for pos, title in breaks:
        if pos - deduped[-1][0] > 300:
            deduped.append((pos, title))
    deduped.append((len(body), '__END__'))

    chapters = []
    for i in range(len(deduped) - 1):
        start = deduped[i][0]
        end = deduped[i + 1][0]
        title = deduped[i][1]
        chunk = body[start:end].strip()
        if len(chunk) > 200:
            chapters.append({'title': title, 'text': chunk})
    return chapters


def _ch_metric(ch, lang):
    """章节度量。"""
    if lang == 'zh':
        return zh_chars(ch['text'])
    else:
        return en_words(ch['text'])


def align_chapter_groups(zh_chs, en_chs, ratio):
    """章节级 DP 对齐。"""
    return _dp_align(zh_chs, en_chs,
                     lambda x: _ch_metric(x, 'zh'),
                     lambda x: _ch_metric(x, 'en'), ratio)


def rebuild_fltrp(src_dir):
    """从 extracted_fltrp/书系/NNN_书名 重建。"""
    zpath = os.path.join(src_dir, 'full_zh.txt')
    epath = os.path.join(src_dir, 'full_en.txt')

    if os.path.isfile(zpath) and os.path.isfile(epath):
        zh_full = open(zpath, encoding='utf-8').read()
        en_full = open(epath, encoding='utf-8').read()
    else:
        # 退回用 zh/en 子目录合并
        def merge_dir(d):
            if not os.path.isdir(d): return ''
            files = sorted([f for f in os.listdir(d) if f.endswith('.txt')])
            return '\n\n'.join(open(os.path.join(d, f), encoding='utf-8').read() for f in files)
        zh_full = merge_dir(os.path.join(src_dir, 'zh'))
        en_full = merge_dir(os.path.join(src_dir, 'en'))

    if not zh_full or not en_full:
        return None, 'no_text'

    zh_chs = split_into_chapters(zh_full, 'zh')
    en_chs = split_into_chapters(en_full, 'en')
    if not zh_chs or not en_chs:
        return None, f'split_failed (zh={len(zh_chs)}, en={len(en_chs)})'

    # 预计算所有 metric（避免 DP 内反复计算）
    z_metrics = [_ch_metric(x, 'zh') for x in zh_chs]
    e_metrics = [_ch_metric(x, 'en') for x in en_chs]
    ratio = _ratio(z_metrics, e_metrics)
    path = _dp_align(zh_chs, en_chs, z_metrics, e_metrics, ratio)

    chapters = []
    idx = 0
    for typ, zi0, ej0 in path:
        if typ != 'M': continue
        zc = zh_chs[zi0]; ec = en_chs[ej0]
        z_paras = clean_paras(zc['text'])
        e_paras = clean_paras(ec['text'])
        if len(z_paras) < 5 or len(e_paras) < 5:
            continue
        pairs = build_pairs(z_paras, e_paras)
        if not pairs: continue
        idx += 1
        chapters.append({
            'chapter_idx': idx,
            'title_zh': zc['title'] or f'第 {idx} 章',
            'title_en': ec['title'] or f'Chapter {idx}',
            'pairs': pairs,
            'zh_paragraphs': [p['zh'] for p in pairs],
            'en_paragraphs': [p['en'] for p in pairs],
        })
    return (chapters, 'ok') if chapters else (None, 'no_chapters')


# ============================================================
# main：遍历所有 reader，匹配源并重建
# ============================================================

def _build_source_maps(ROOT):
    """建立：
    - ext_map: {'001': '001_小妇人'}
    - fltrp_map: {('悬疑冒险书系', title_zh): '001_80天环游世界'}
    - fltrp_title_index: {title_zh: ('悬疑冒险书系', '001_80天环游世界')}
    """
    ext_map = {}
    ext_dir = os.path.join(ROOT, 'data', 'extracted')
    if os.path.isdir(ext_dir):
        for d in os.listdir(ext_dir):
            m = re.match(r'(\d{3})_', d)
            if m: ext_map[m.group(1)] = d

    fltrp_title_index = {}
    fltrp_dir = os.path.join(ROOT, 'data', 'extracted_fltrp')
    if os.path.isdir(fltrp_dir):
        for series in os.listdir(fltrp_dir):
            series_path = os.path.join(fltrp_dir, series)
            if not os.path.isdir(series_path): continue
            for book in os.listdir(series_path):
                book_path = os.path.join(series_path, book)
                if not os.path.isdir(book_path): continue
                mp = os.path.join(book_path, 'meta.json')
                if os.path.isfile(mp):
                    meta = json.load(open(mp, encoding='utf-8'))
                    tz = meta.get('title_zh', '').strip()
                    if tz and tz not in fltrp_title_index:
                        fltrp_title_index[tz] = (series, book_path)

    return ext_map, fltrp_title_index


def main():
    ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    apply = '--apply' in sys.argv
    verbose = '--verbose' in sys.argv

    ext_map, fltrp_title_index = _build_source_maps(ROOT)

    names = [a for a in sys.argv[1:] if a.endswith('.json')]
    if names:
        targets = [os.path.join(ROOT, 'data', 'reader', n) for n in names]
    else:
        import glob
        targets = sorted(glob.glob(os.path.join(ROOT, 'data', 'reader', '*.json')))

    rebuild_count = 0
    skip_count = 0

    for fp in targets:
        b = os.path.basename(fp)
        d = json.load(open(fp, encoding='utf-8'))
        title_zh = d.get('title_zh', '').strip()

        chs = None; reason = None; src_kind = None

        # 源1: extracted/NNN_ （数字编号）
        m = re.match(r'CL_(\d{3})', b)
        if m:
            num = m.group(1)
            src = os.path.join(ROOT, 'data', 'extracted', ext_map.get(num, ''))
            if os.path.isdir(src):
                chs, reason = rebuild_book(src)
                src_kind = 'extracted'

        # 源2: extracted_fltrp/ （非数字编号）
        if chs is None and title_zh and title_zh in fltrp_title_index:
            series, book_path = fltrp_title_index[title_zh]
            if verbose: print(f'    fltrp 匹配: {title_zh} -> {series}')
            chs, reason = rebuild_fltrp(book_path)
            src_kind = 'fltrp'

        if chs is None:
            if verbose: print(f'  {b}: skip ({reason})')
            skip_count += 1
            continue

        old_pairs = sum(len(c.get('pairs') or []) for c in d.get('chapters', []))
        old_empty = sum(1 for c in d.get('chapters', [])
                        for z in (c.get('zh_paragraphs') or []) if not (z or '').strip())
        nd = dict(d)
        nd['chapters'] = chs
        new_pairs = sum(len(c['pairs']) for c in chs)
        new_empty = sum(1 for c in chs for z in c['zh_paragraphs'] if not z.strip())
        delta = new_pairs - old_pairs
        flag = '✓' if new_empty == 0 else '⚠'
        print(f'  {b}: [{src_kind}] {len(chs)}章, pairs {old_pairs}->{new_pairs} ({delta:+d}), 空zh {old_empty}->{new_empty} {flag}')

        if apply:
            with open(fp, 'w', encoding='utf-8') as f:
                json.dump(nd, f, ensure_ascii=False, indent=1)
                f.write('\n')
        rebuild_count += 1

    print(f'\n总计: 重建 {rebuild_count} 本, skip {skip_count} 本')


if __name__ == '__main__':
    main()
else:
    pass
