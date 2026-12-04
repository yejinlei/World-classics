# -*- coding: utf-8 -*-
"""恢复被跨书系错配覆盖的 56 册小黑书(32) + 莎士比亚(24) reader 文件。

根因：早期某次按 NNN 编号索引的脚本将 fltrp 的旧占位结构（'第 1 讲: 缘起与序章'）
误写入了 CL_小黑书_NNN 与 CL_莎士比亚_NNN，导致 56 册书正文串书或被截断。
原始未污染的正文完整保存在 data/reader_bak_pre_align/ 中。

本脚本从 data/reader_bak_pre_align/ 读取原始章节的非空 zh/en 段落，
调用 aligner.build_pairs 重新做段落级 DP 对齐（消除莎士比亚原始 zip_longest 的空 zh 填充），
并保留当前 reader 的最新元数据字段。
"""
import os, sys, glob, json

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from aligner import build_pairs


def extract_nonempty_paras(ch):
    pairs = ch.get('pairs') or []
    z_src = ch.get('zh_paragraphs') or [p.get('zh', '') for p in pairs]
    e_src = ch.get('en_paragraphs') or [p.get('en', '') for p in pairs]
    z_paras = [z.strip() for z in z_src if z and z.strip()]
    e_paras = [e.strip() for e in e_src if e and e.strip()]
    return z_paras, e_paras


def main():
    apply = '--apply' in sys.argv
    reader_dir = os.path.join(ROOT, 'data', 'reader')
    bak_dir = os.path.join(ROOT, 'data', 'reader_bak_pre_align')

    restored = 0
    total_old_pairs = 0
    total_new_pairs = 0

    for pat in ['CL_小黑书_*.json', 'CL_莎士比亚_*.json']:
        for fp in sorted(glob.glob(os.path.join(reader_dir, pat))):
            fn = os.path.basename(fp)
            bak_fp = os.path.join(bak_dir, fn)
            if not os.path.isfile(bak_fp):
                continue

            cur = json.load(open(fp, encoding='utf-8'))
            cur_chs = cur.get('chapters') or []
            if not cur_chs or '第 1 讲: 缘起与序章' not in (cur_chs[0].get('title_zh') or ''):
                continue

            bak = json.load(open(bak_fp, encoding='utf-8'))
            bak_chs = bak.get('chapters') or []
            old_pairs = sum(len(c.get('pairs') or []) for c in cur_chs)

            new_chs = []
            idx = 0
            for ch in bak_chs:
                z_paras, e_paras = extract_nonempty_paras(ch)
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

            if not new_chs:
                print(f'  {fn}: SKIP (no valid aligned chapters)')
                continue

            new_pairs = sum(len(c['pairs']) for c in new_chs)
            emp_z = sum(1 for c in new_chs for z in c['zh_paragraphs'] if not z.strip())
            emp_e = sum(1 for c in new_chs for e in c['en_paragraphs'] if not e.strip())
            print(f'  {fn:22s} ({cur.get("title_zh","")}): {len(cur_chs)}->{len(new_chs)}章, pairs {old_pairs}->{new_pairs} ({new_pairs-old_pairs:+d}), 空zh={emp_z}, 空en={emp_e}')

            if apply:
                nd = dict(cur)
                nd['chapters'] = new_chs
                if 'total_pairs' in nd:
                    nd['total_pairs'] = new_pairs
                with open(fp, 'w', encoding='utf-8') as f:
                    json.dump(nd, f, ensure_ascii=False, indent=1)
                    f.write('\n')

            restored += 1
            total_old_pairs += old_pairs
            total_new_pairs += new_pairs

    print(f'\n总计恢复并重对齐: {restored} 本, pairs {total_old_pairs} -> {total_new_pairs} ({total_new_pairs-total_old_pairs:+d})')


if __name__ == '__main__':
    main()
