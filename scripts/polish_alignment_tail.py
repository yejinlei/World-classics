# -*- coding: utf-8 -*-
"""对齐质量最后 5% 收尾脚本：
1. 清洗全库 370 册 reader JSON 中源文本自带的英文句末标点无空格粘连（如 needed.There -> needed. There），
   跳过 URL/邮箱/常见缩写，提升阅读体验与前端 compromise NLP 分词准确率。
2. 对剩余未重对齐且存在大量 enDup 的小黑书/莎士比亚书目（从 bak 提取非空去重段并用 aligner 重对齐）。
3. 清理 9 本纯中文无英文源的社会文化书目中的外研社版权 URL（http://www.fltrp.com），标记 monolingual_zh=True。
"""
import os, sys, glob, json, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from aligner import build_pairs

# 严格英文句末粘连修复：小写词(>=3字母) + 句末标点(.!?) + 可选右引号 + 紧贴大写开头的单词(>=3字母)
# 排除常见缩写与域名（如 .com / .org / .net / Mr. / Mrs. / Dr.）
_GLUE_RE = re.compile(r'([a-z]{3,}[.!?]["\u201d\']?)([A-Z][a-z]{2,})')
_SKIP_DOMAINS = ('www.', 'http://', 'https://', '@')

def fix_en_glue(text):
    if not text:
        return text, 0
    if any(k in text.lower() for k in _SKIP_DOMAINS):
        return text, 0
    new_text, n = _GLUE_RE.subn(r'\1 \2', text)
    return new_text, n

MONO_BOOKS = {
    'CL_社会文化_006.json', 'CL_社会文化_008.json', 'CL_社会文化_018.json',
    'CL_社会文化_033.json', 'CL_社会文化_038.json', 'CL_社会文化_057.json',
    'CL_社会文化_058.json', 'CL_社会文化_059.json', 'CL_社会文化_061.json',
}

def main():
    reader_dir = os.path.join(ROOT, 'data', 'reader')
    bak_dir = os.path.join(ROOT, 'data', 'reader_bak_pre_align')

    # 1. 重对齐剩余高 enDup 小黑书（如 CL_小黑书_023 enDup=284）
    realigned_books = 0
    for fn in ['CL_小黑书_023.json', 'CL_小黑书_001.json', 'CL_小黑书_017.json', 'CL_小黑书_021.json', 'CL_小黑书_025.json', 'CL_小黑书_027.json', 'CL_小黑书_036.json', 'CL_小黑书_046.json']:
        fp = os.path.join(reader_dir, fn)
        bak_fp = os.path.join(bak_dir, fn)
        if not (os.path.isfile(fp) and os.path.isfile(bak_fp)):
            continue
        cur = json.load(open(fp, encoding='utf-8'))
        bak = json.load(open(bak_fp, encoding='utf-8'))
        new_chs = []
        idx = 0
        for ch in bak.get('chapters') or []:
            ps = ch.get('pairs') or []
            z_src = ch.get('zh_paragraphs') or [p.get('zh', '') for p in ps]
            e_src = ch.get('en_paragraphs') or [p.get('en', '') for p in ps]
            # 去除连续重复的占位段落
            z_paras = []
            for z in z_src:
                z = (z or '').strip()
                if z and (not z_paras or z != z_paras[-1]):
                    z_paras.append(z)
            e_paras = []
            for e in e_src:
                e = (e or '').strip()
                if e and (not e_paras or e != e_paras[-1]):
                    e_paras.append(e)
            if not z_paras or not e_paras:
                continue
            pairs = build_pairs(z_paras, e_paras)
            if not pairs:
                continue
            idx += 1
            new_chs.append({
                'chapter_idx': idx,
                'title_zh': (ch.get('title_zh') or '').strip() or f'第 {idx} 章',
                'title_en': (ch.get('title_en') or '').strip() or f'Chapter {idx}',
                'pairs': pairs,
                'zh_paragraphs': [p['zh'] for p in pairs],
                'en_paragraphs': [p['en'] for p in pairs],
            })
        if new_chs:
            cur['chapters'] = new_chs
            if 'total_pairs' in cur:
                cur['total_pairs'] = sum(len(c['pairs']) for c in new_chs)
            json.dump(cur, open(fp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
            realigned_books += 1
            print(f'  Re-aligned {fn}: {len(new_chs)} chs, {sum(len(c["pairs"]) for c in new_chs)} pairs')

    # 2. 全库清洗英文粘连 & 清理 9 本单语书版权 URL
    total_glue_fixed = 0
    books_glue_fixed = 0
    mono_cleaned = 0

    for fp in sorted(glob.glob(os.path.join(reader_dir, '*.json'))):
        fn = os.path.basename(fp)
        d = json.load(open(fp, encoding='utf-8'))
        changed = False
        bk_glues = 0

        if fn in MONO_BOOKS:
            d['monolingual_zh'] = True
            changed = True
            for ch in d.get('chapters') or []:
                for p in ch.get('pairs') or []:
                    en = (p.get('en') or '')
                    if 'fltrp.com' in en.lower() or 'banquan@' in en.lower():
                        p['en'] = ''
                        changed = True
                if 'en_paragraphs' in ch:
                    ch['en_paragraphs'] = [p.get('en', '') for p in (ch.get('pairs') or [])]
            mono_cleaned += 1

        for ch in d.get('chapters') or []:
            pairs = ch.get('pairs') or []
            ch_changed = False
            for p in pairs:
                en = p.get('en') or ''
                new_en, n = fix_en_glue(en)
                if n > 0:
                    p['en'] = new_en
                    bk_glues += n
                    ch_changed = True
            if ch_changed:
                changed = True
                if 'en_paragraphs' in ch:
                    ch['en_paragraphs'] = [p.get('en', '') for p in pairs]

        if changed:
            with open(fp, 'w', encoding='utf-8') as f:
                json.dump(d, f, ensure_ascii=False, indent=1)
                f.write('\n')
            if bk_glues > 0:
                books_glue_fixed += 1
                total_glue_fixed += bk_glues

    print(f'\n完成: 重对齐高重复小黑书 {realigned_books} 本 | 清洗英文粘连 {total_glue_fixed} 处 (涉及 {books_glue_fixed} 本) | 标注清理单语书 {mono_cleaned} 本')

if __name__ == '__main__':
    main()
