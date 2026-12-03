# -*- coding: utf-8 -*-
"""从 extracted/{zh,en}/ 按章文件重建 reader 的 chapters + pairs（修复 zip+55 截断+章错位）。

根因：
1. 原生成器 zip(zh_paras, en_paras) 按索引配对，zh 越界补 '' -> 空段。
2. [:55] 截断 -> 长章丢段。
3. extract_chapter_num 对 zh（`04_一.txt` 无 `第X章`）返回 None，对 en 返回数字，
   导致 zh_map 空、en_map 有，章节映射错位 -> zh/en 来自不同章。

修复：
- 用"内容长度 DP 对齐"匹配 zh/en 章文件（zh 字数 vs en 词数，全局比率锚点），
  允许 zh 或 en 单侧跳过（前言/后记/歌/封面文件）。
- 对每个对齐后的章节对，用 aligner 生成完整 pairs（消除段落粒度漂移，不截断）。
"""
import os, sys, json, re, math

# 导入 aligner（同目录模块）
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from aligner import build_pairs, audit


def file_seq(f):
    """文件名前缀序号。"""
    m = re.match(r'^(\d+)_', f)
    if m:
        return int(m.group(1))
    m = re.match(r'^(\d+)', f)
    if m:
        return int(m.group(1))
    return -1


def clean_paras(text):
    if not text:
        return []
    text = text.replace('\r\n', '\n').replace('\r', '\n')
    paras = re.split(r'\n\s*\n', text)
    out = []
    for p in paras:
        p = p.strip()
        if not p:
            continue
        if re.match(r'^[\s#\-=*_]+$', p):
            continue
        # 去掉行首 # 标题标记
        if p.startswith('#'):
            p = p.lstrip('#').strip()
        out.append(p)
    return out


def zh_chars(paras):
    return sum(len(re.sub(r'[\s\u3000]', '', p)) for p in paras)


def en_words(paras):
    return sum(len(re.findall(r'[A-Za-z]+', p)) for p in paras)


def is_trivial_file(paras, metric):
    """纯目录/封面/纯标题文件：无真实长段且总长度极小。"""
    real = [p for p in paras if len(p) > 30]
    if metric < 300 and len(real) <= 1 and not any(len(p) > 100 for p in paras):
        return True
    if metric < 100 and len(paras) <= 2 and not any(len(p) > 100 for p in paras):
        return True
    # 目录/人物表/封面标志：首段含目录或人物表词，且无长正文段
    if len(paras) > 0:
        head = paras[0].lower()
        toc_flags = ('目录', 'contents', '第01章', 'chapter_01', '第1章', 'chapter 1',
                     'dramatis', 'personae', '人物', '地点', 'scene', '第一幕第一场 威尼斯',
                     'cover', '封面')
        if any(flag in head for flag in toc_flags) and len(real) <= 15:
            # 无 >120 字长段（正文对话通常长；目录/人物表说明文字较短）
            if not any(len(p) > 120 for p in paras):
                return True
    return False


def align_files(zinfo, einfo, ratio):
    """内容长度 DP 对齐 zh/en 章文件。返回 list[(zi0, ej0)] 或 ('Z'/'E', idx)。"""
    nz, ne = len(zinfo), len(einfo)
    INF = float('inf')
    dp = [[INF] * (ne + 1) for _ in range(nz + 1)]
    dp[0][0] = 0.0

    def match_cost(zm, em):
        if zm <= 0 or em <= 0:
            return 3.0
        return abs(math.log((zm / em) / ratio))

    def skip_cost(m):
        return 0.6 if m < 600 else 2.5

    for i in range(nz + 1):
        for j in range(ne + 1):
            if dp[i][j] >= INF:
                continue
            if i + 1 <= nz and j + 1 <= ne:
                c = match_cost(zinfo[i]['m'], einfo[j]['m'])
                nd = dp[i][j] + c
                if nd < dp[i + 1][j + 1]:
                    dp[i + 1][j + 1] = nd
            if i + 1 <= nz:
                c = skip_cost(zinfo[i]['m'])
                nd = dp[i][j] + c
                if nd < dp[i + 1][j]:
                    dp[i + 1][j] = nd
            if j + 1 <= ne:
                c = skip_cost(einfo[j]['m'])
                nd = dp[i][j] + c
                if nd < dp[i][j + 1]:
                    dp[i][j + 1] = nd

    path = []
    i, j = nz, ne
    while i > 0 or j > 0:
        if i >= 1 and j >= 1:
            c = match_cost(zinfo[i - 1]['m'], einfo[j - 1]['m'])
            if abs(dp[i][j] - (dp[i - 1][j - 1] + c)) < 1e-9:
                path.append(('M', i - 1, j - 1)); i -= 1; j -= 1; continue
        if i >= 1:
            c = skip_cost(zinfo[i - 1]['m'])
            if abs(dp[i][j] - (dp[i - 1][j] + c)) < 1e-9:
                path.append(('Z', i - 1, None)); i -= 1; continue
        if j >= 1:
            c = skip_cost(einfo[j - 1]['m'])
            if abs(dp[i][j] - (dp[i][j - 1] + c)) < 1e-9:
                path.append(('E', None, j - 1)); j -= 1; continue
        break
    path.reverse()
    return path


def load_chapters(zh_dir, en_dir):
    """内容长度 DP 对齐 zh/en 章文件，返回章节列表。"""
    zh_files = sorted([f for f in os.listdir(zh_dir) if f.endswith('.txt')],
                      key=lambda f: file_seq(f))
    en_files = sorted([f for f in os.listdir(en_dir) if f.endswith('.txt')],
                      key=lambda f: file_seq(f))
    if not zh_files or not en_files:
        return None

    zinfo = []
    for f in zh_files:
        ps = clean_paras(open(os.path.join(zh_dir, f), encoding='utf-8').read())
        m = zh_chars(ps)
        zinfo.append({'f': f, 'm': m, 'paras': ps, 'path': os.path.join(zh_dir, f)})
    einfo = []
    for f in en_files:
        ps = clean_paras(open(os.path.join(en_dir, f), encoding='utf-8').read())
        m = en_words(ps)
        einfo.append({'f': f, 'm': m, 'paras': ps, 'path': os.path.join(en_dir, f)})

    # 全局期望比率（zh总字数 / en总词数），用所有正文文件（排除极小封面/目录）
    z_total = sum(x['m'] for x in zinfo if x['m'] > 50)
    e_total = sum(x['m'] for x in einfo if x['m'] > 50)
    ratio = (z_total / e_total) if e_total else 1.75
    # 诗歌/戏剧等文件粒度差异大，限制 ratio 在合理范围
    ratio = max(1.2, min(ratio, 2.6))

    path = align_files(zinfo, einfo, ratio)

    chapters = []
    idx = 0
    for typ, zi0, ej0 in path:
        if typ != 'M':
            continue
        z = zinfo[zi0]
        e = einfo[ej0]
        # 跳过平凡文件对（封面/目录互对）
        if is_trivial_file(z['paras'], z['m']) and is_trivial_file(e['paras'], e['m']):
            continue
        z_paras = z['paras']
        e_paras = e['paras']
        z_title = re.sub(r'^[\d]+_', '', z['f']).replace('.txt', '').strip()
        e_title = re.sub(r'^[\d]+_', '', e['f']).replace('.txt', '').strip()
        z_title = re.sub(r'^#+\s*', '', z_title)
        e_title = re.sub(r'^#+\s*', '', e_title)

        # 用 aligner 对齐生成 pairs（消除 zh/en 段落粒度漂移）
        pairs = build_pairs(z_paras, e_paras)
        # 空 pairs = 对齐彻底失败（内容悬殊/错配/trivial 对）。跳过该对，不污染 reader。
        if not pairs:
            continue
        z_ps = [p['zh'] for p in pairs]
        e_ps = [p['en'] for p in pairs]

        idx += 1
        chapters.append({
            'chapter_idx': idx,
            'title_zh': z_title or f'第 {idx} 章',
            'title_en': e_title or f'Chapter {idx}',
            'pairs': pairs,
            'zh_paragraphs': z_ps,
            'en_paragraphs': e_ps,
        })
    return chapters if chapters else None


def rebuild_book(src_dir):
    zh_dir = os.path.join(src_dir, 'zh')
    en_dir = os.path.join(src_dir, 'en')
    if not (os.path.isdir(zh_dir) and os.path.isdir(en_dir)):
        return None, 'no_zh_en_dirs'
    chs = load_chapters(zh_dir, en_dir)
    if not chs:
        return None, 'no_chapters'
    return chs, 'ok'


def main():
    ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    apply = '--apply' in sys.argv
    ext_map = {}
    for d in os.listdir(os.path.join(ROOT, 'data', 'extracted')):
        m = re.match(r'(\d{3})_', d)
        if m:
            ext_map[m.group(1)] = d

    names = [a for a in sys.argv[1:] if a.endswith('.json')]
    if names:
        targets = [os.path.join(ROOT, 'data', 'reader', n) for n in names
                   if os.path.exists(os.path.join(ROOT, 'data', 'reader', n))]
    else:
        import glob
        targets = sorted(glob.glob(os.path.join(ROOT, 'data', 'reader', '*.json')))

    for fp in targets:
        b = os.path.basename(fp)
        m = re.match(r'CL_(\d{3})', b)
        if not m:
            continue
        num = m.group(1)
        src = os.path.join(ROOT, 'data', 'extracted', ext_map.get(num, ''))
        if not os.path.isdir(src):
            continue
        chs, reason = rebuild_book(src)
        if reason != 'ok':
            print(f'  {b}: skip ({reason})')
            continue
        d = json.load(open(fp, encoding='utf-8'))
        old_pairs = sum(len(c.get('pairs') or []) for c in d.get('chapters', []))
        old_empty = sum(1 for c in d.get('chapters', [])
                        for z in (c.get('zh_paragraphs') or []) if not (z or '').strip())
        nd = dict(d)
        nd['chapters'] = chs
        new_pairs = sum(len(c['pairs']) for c in chs)
        new_empty = sum(1 for c in chs for z in c['zh_paragraphs'] if not z.strip())
        print(f'  {b}: 节 {len(chs)}, pairs {old_pairs}->{new_pairs}, 空zh {old_empty}->{new_empty}')
        if apply:
            with open(fp, 'w', encoding='utf-8') as f:
                json.dump(nd, f, ensure_ascii=False, indent=1)
                f.write('\n')


if __name__ == '__main__':
    main()
else:
    pass
