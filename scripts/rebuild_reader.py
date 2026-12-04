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

def _dp_align(items_a, items_b, metric_a, metric_b, ratio, max_match_cost=1.35, allow_merge=True):
    """通用内容长度 DP 对齐（可选 1:2/2:1 合并 + 最大失配拒配）。
    metric_a/b 是预计算好的数组（长度 = len(items)）。
    返回 list[('M'|'M12'|'M21'|'Z'|'E', ai_slice, bi_slice)]。
    为向后兼容，('M', ai, bi) 仍返回整数索引；('M12', ai, (bi0, bi1))、('M21', (ai0, ai1), bi)。
    """
    if callable(metric_a): metric_a = [metric_a(x) for x in items_a]
    if callable(metric_b): metric_b = [metric_b(x) for x in items_b]
    na, nb = len(items_a), len(items_b)
    INF = float('inf')
    dp = [[INF] * (nb + 1) for _ in range(na + 1)]
    back = [[None] * (nb + 1) for _ in range(na + 1)]
    dp[0][0] = 0.0

    def match_cost(ma, mb):
        if ma <= 0 or mb <= 0: return INF
        c = abs(math.log((ma / mb) / ratio))
        return c if c <= max_match_cost else INF

    def skip_cost(m):
        return 0.6 if m < 600 else 1.8

    for i in range(na + 1):
        for j in range(nb + 1):
            cur = dp[i][j]
            if cur >= INF: continue
            # 1:1
            if i + 1 <= na and j + 1 <= nb:
                c = match_cost(metric_a[i], metric_b[j])
                if c < INF and cur + c < dp[i + 1][j + 1]:
                    dp[i + 1][j + 1] = cur + c
                    back[i + 1][j + 1] = ('M', i, j)
            if allow_merge:
                # 1:2 (zh 1 章合并 en 2 章)
                if i + 1 <= na and j + 2 <= nb:
                    c = match_cost(metric_a[i], metric_b[j] + metric_b[j + 1])
                    if c < INF:
                        nd = cur + c + 0.35
                        if nd < dp[i + 1][j + 2]:
                            dp[i + 1][j + 2] = nd
                            back[i + 1][j + 2] = ('M12', i, (j, j + 2))
                # 2:1 (zh 2 章合并 en 1 章)
                if i + 2 <= na and j + 1 <= nb:
                    c = match_cost(metric_a[i] + metric_a[i + 1], metric_b[j])
                    if c < INF:
                        nd = cur + c + 0.35
                        if nd < dp[i + 2][j + 1]:
                            dp[i + 2][j + 1] = nd
                            back[i + 2][j + 1] = ('M21', (i, i + 2), j)
            # skip zh
            if i + 1 <= na:
                nd = cur + skip_cost(metric_a[i])
                if nd < dp[i + 1][j]:
                    dp[i + 1][j] = nd
                    back[i + 1][j] = ('Z', i, None)
            # skip en
            if j + 1 <= nb:
                nd = cur + skip_cost(metric_b[j])
                if nd < dp[i][j + 1]:
                    dp[i][j + 1] = nd
                    back[i][j + 1] = ('E', None, j)

    path = []
    i, j = na, nb
    while i > 0 or j > 0:
        step = back[i][j]
        if step is None:
            break
        typ, a, b = step
        path.append(step)
        if typ == 'M':
            i -= 1; j -= 1
        elif typ == 'M12':
            i -= 1; j -= 2
        elif typ == 'M21':
            i -= 2; j -= 1
        elif typ == 'Z':
            i -= 1
        elif typ == 'E':
            j -= 1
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
    # 源1(extracted) 已按文件独立分章，禁用 1:2/2:1 合并以防目录/前言文件并入正文第一章
    path = _dp_align(zinfo, einfo, z_metrics, e_metrics, ratio, allow_merge=False)

    chapters = []
    idx = 0
    for typ, zi0, ej0 in path:
        if typ not in ('M', 'M12', 'M21'): continue
        if typ == 'M':
            z_list = [zinfo[zi0]]; e_list = [einfo[ej0]]
        elif typ == 'M12':
            z_list = [zinfo[zi0]]; e_list = einfo[ej0[0]:ej0[1]]
        else:  # M21
            z_list = zinfo[zi0[0]:zi0[1]]; e_list = [einfo[ej0]]

        z_paras = [p for x in z_list for p in x['paras']]
        e_paras = [p for x in e_list for p in x['paras']]
        z_m = sum(x['m'] for x in z_list)
        e_m = sum(x['m'] for x in e_list)
        if is_trivial_file(z_paras, z_m) and is_trivial_file(e_paras, e_m):
            continue
        pairs = build_pairs(z_paras, e_paras)
        if not pairs: continue
        idx += 1
        z_title = ' / '.join(
            re.sub(r'^[\d]+_', '', x['f']).replace('.txt', '').strip()
            for x in z_list
        ).strip(' /')
        e_title = ' / '.join(
            re.sub(r'^[\d]+_', '', x['f']).replace('.txt', '').strip()
            for x in e_list
        ).strip(' /')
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


_EN_WORD_NUM = (
    r'(?:ONE|TWO|THREE|FOUR|FIVE|SIX|SEVEN|EIGHT|NINE|TEN|'
    r'ELEVEN|TWELVE|THIRTEEN|FOURTEEN|FIFTEEN|SIXTEEN|SEVENTEEN|EIGHTEEN|NINETEEN|'
    r'TWENTY|THIRTY|FORTY|FIFTY)(?:[\-\s](?:ONE|TWO|THREE|FOUR|FIVE|SIX|SEVEN|EIGHT|NINE))?'
)

def _is_boilerplate_para(p):
    """过滤外研社版权/封面/目录引导残余行。"""
    s = p.strip()
    if not s: return True
    low = s.lower()
    if 'fltrp.com' in low or 'banquan@' in low or '举报电话' in s or '法律顾问' in s:
        return True
    if s in ('Cover', '北京 Beijing', '目 录', '目录', '返回总目录', '正文', '正 文', '书名页'):
        return True
    return False


def _is_toc_chunk(chunk, lang):
    """判断 __START__ 块是否主要是目录/封面页而非正文。"""
    paras = [p for p in clean_paras(chunk) if not _is_boilerplate_para(p)]
    if not paras:
        return True
    if lang == 'en':
        # 若超过 40% 的段落都是短标题/含中文对照目录行，则视为 TOC
        toc_like = sum(
            1 for p in paras
            if len(p) < 160 and (
                re.match(r'^(?:CHAPTER|Chapter|PART|Part|BOOK|Book|ACT|Act|SECTION|Section|LETTER|Letter)\b', p)
                or len(re.findall(r'[\u4e00-\u9fff]', p)) >= 3
            )
        )
        if toc_like >= 3 and toc_like / len(paras) >= 0.35:
            return True
        if en_words(paras) < 80:
            return True
    else:
        toc_like = sum(
            1 for p in paras
            if len(p) < 60 and re.match(r'^第[一二三四五六七八九十百千万零\d]+[章节回部卷篇节幕]', p)
        )
        if toc_like >= 3 and toc_like / len(paras) >= 0.35:
            return True
        if zh_chars(paras) < 100:
            return True
    return False


def split_into_chapters(text, lang):
    """从正文中按章节标题切分（严格行锚定，防止误切普通自然段）。返回 [{'title':..., 'text':...}]。"""
    text = text.replace('\r\n', '\n').replace('\r', '\n').strip()
    if lang == 'zh':
        body_start = find_body(text, 'zh')
        body = text[body_start:].strip()
        # (pattern, flags) —— 均要求独占一行（行尾为换行或结尾），严禁匹配正文段落首字
        pats = [
            (r'(?:^|\n\s*\n)[ \t]*(第[一二三四五六七八九十百千万零\d]+[章节回部卷篇节幕](?:[^\n]{0,120})?)(?=[ \t]*(?:\n|$))', 0),
            (r'(?:^|\n\s*\n)[ \t]*([一二三四五六七八九十百千万]{1,5}[、.．]?)(?=[ \t]*(?:\n|$))', 0),
            (r'(?:^|\n\s*\n)[ \t]*(卷[一二三四五六七八九十百千万\d]+(?:[^\n]{0,80})?)(?=[ \t]*(?:\n|$))', 0),
        ]
    else:
        body = text
        pats = [
            (rf'(?:^|\n\s*\n)[ \t]*((?:CHAPTER|Chapter)\s+(?:[\dIVXLCDM]+|{_EN_WORD_NUM})(?:[^\n]{{0,240}})?)(?=[ \t]*(?:\n|$))', 0),
            (rf'(?:^|\n\s*\n)[ \t]*((?:PART|Part|BOOK|Book|ACT|Act|SECTION|Section|LETTER|Letter)\s+(?:[\dIVXLCDM]+|{_EN_WORD_NUM})(?:[^\n]{{0,200}})?)(?=[ \t]*(?:\n|$))', 0),
            # 严格区分大小写的独立罗马数字行，避免匹配小写 i / dim / did / mix
            (r'(?:^|\n\s*\n)[ \t]*([IVXLCDM]{1,6}\.?)(?=[ \t]*(?:\n|$))', 0),
        ]

    breaks = []
    for pat, flags in pats:
        for m in re.finditer(pat, body, flags):
            pos = m.start(1)
            title = m.group(1).strip()[:60]
            # 英文行若包含大量汉字（双语目录行），跳过
            if lang == 'en' and len(re.findall(r'[\u4e00-\u9fff]', title)) >= 2:
                continue
            breaks.append((pos, title))
    breaks.sort(key=lambda x: x[0])

    # 去重（太近的 break 合并，例如目录区连续短行）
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
        if title == '__START__' and _is_toc_chunk(chunk, lang):
            continue
        if len(chunk) > 150:
            chapters.append({'title': title, 'text': chunk})

    # 若未切出任何章节，整本作为单章回退（仅在非纯目录时）
    if not chapters and len(body) > 300:
        chapters.append({'title': '全文' if lang == 'zh' else 'Full Text', 'text': body})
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

    # 单语源保护：避免将纯中文书强行配对到外研社版权 URL
    tot_z = zh_chars(zh_full)
    tot_e = en_words(en_full)
    if tot_z < 300 or tot_e < 300 or (tot_z / max(tot_e, 1)) > 10.0 or (tot_e / max(tot_z, 1)) > 5.0:
        return None, f'monolingual_source (zh={tot_z}, en={tot_e})'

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
        if typ not in ('M', 'M12', 'M21'): continue
        if typ == 'M':
            zc_list = [zh_chs[zi0]]; ec_list = [en_chs[ej0]]
        elif typ == 'M12':
            zc_list = [zh_chs[zi0]]; ec_list = en_chs[ej0[0]:ej0[1]]
        else:  # M21
            zc_list = zh_chs[zi0[0]:zi0[1]]; ec_list = [en_chs[ej0]]

        z_paras = [p for c in zc_list for p in clean_paras(c['text']) if not _is_boilerplate_para(p)]
        e_paras = [p for c in ec_list for p in clean_paras(c['text']) if not _is_boilerplate_para(p)]
        if zh_chars(z_paras) < 50 or en_words(e_paras) < 30:
            continue
        pairs = build_pairs(z_paras, e_paras)
        if not pairs: continue
        idx += 1
        zt = ' / '.join(c['title'] for c in zc_list if c['title'] and c['title'] != '__START__')
        et = ' / '.join(c['title'] for c in ec_list if c['title'] and c['title'] != '__START__')
        chapters.append({
            'chapter_idx': idx,
            'title_zh': zt or f'第 {idx} 章',
            'title_en': et or f'Chapter {idx}',
            'pairs': pairs,
            'zh_paragraphs': [p['zh'] for p in pairs],
            'en_paragraphs': [p['en'] for p in pairs],
        })

    # 若章节切分不对称导致 DP 产出为 0 章（如散文集/无章标题书），回退到整本段落级对齐
    if not chapters:
        zh_body = zh_full[find_body(zh_full, 'zh'):].strip()
        z_paras = [p for p in clean_paras(zh_body) if not _is_boilerplate_para(p)]
        e_paras = [p for p in clean_paras(en_full) if not _is_boilerplate_para(p)]
        if zh_chars(z_paras) >= 200 and en_words(e_paras) >= 150:
            pairs = build_pairs(z_paras, e_paras)
            if pairs:
                chapters.append({
                    'chapter_idx': 1,
                    'title_zh': '全文',
                    'title_en': 'Full Text',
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
        if 'total_pairs' in nd:
            nd['total_pairs'] = new_pairs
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
