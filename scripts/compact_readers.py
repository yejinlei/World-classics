# -*- coding: utf-8 -*-
"""精简 data/reader/*.json 体积：
1. 移除与 pairs 100% 重复的 zh_paragraphs / en_paragraphs 冗余数组（app.js 已支持从 pairs 动态派生）。
2. 采用紧凑 JSON 序列化（separators=(',', ':')），减少网络传输与 GitHub Pages 部署体积。
"""
import os, glob, json

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
READER_DIR = os.path.join(ROOT, 'data', 'reader')

def main():
    before = 0
    after = 0
    count = 0
    for fp in sorted(glob.glob(os.path.join(READER_DIR, '*.json'))):
        before += os.path.getsize(fp)
        d = json.load(open(fp, encoding='utf-8'))
        for ch in d.get('chapters') or []:
            if ch.get('pairs'):
                ch.pop('zh_paragraphs', None)
                ch.pop('en_paragraphs', None)
        with open(fp, 'w', encoding='utf-8') as f:
            json.dump(d, f, ensure_ascii=False, separators=(',', ':'))
        after += os.path.getsize(fp)
        count += 1
    print(f'Compacted {count} reader JSONs: {before/1024/1024:.1f} MB -> {after/1024/1024:.1f} MB (saved {(before-after)/1024/1024:.1f} MB, {(1-after/before)*100:.1f}%)')

if __name__ == '__main__':
    main()
