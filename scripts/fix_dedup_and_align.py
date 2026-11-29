# -*- coding: utf-8 -*-
# @REASON 书籍去重 + 中英对齐补全。核心：按 (书名+作者) 分组 → 组内字段互补（title_en 互填）→ 每组保留最完整条目。
# @CONSTRAINT 不编造：只填已存在于同源条目里的 title_en/author_en，缺失的保持为空。
#             同时写回 books_web.json 与 catalog.json（同源两份）。
import json
import os
import re
import unicodedata
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")

def canon(s):
    """归一：去空格、全角半角、Unicode 组合符"""
    if not s:
        return ""
    s = unicodedata.normalize("NFKD", str(s))
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = re.sub(r"[\s\u3000]+", "", s)          # 所有空白（含全角）
    s = s.replace("•", "·").replace("•", "·").replace("·", "·")
    return s

def key(b):
    return (canon(b.get("title_zh")), canon(b.get("author_zh")))

for fname in ["books_web.json", "catalog.json"]:
    path = os.path.join(DATA, fname)
    with open(path, "r", encoding="utf-8") as f:
        raw = json.load(f)
    books = raw["books"]
    print("\n=== 处理 %s（原始 %d 条） ===" % (fname, len(books)))

    # 1. 分组
    groups = defaultdict(list)
    for i, b in enumerate(books):
        groups[key(b)].append((i, b))

    # 2. 组内字段互补 + 选代表
    seen_indices = set()
    deduped = []
    merged_count = 0
    fill_en = 0
    fill_author_en = 0

    for k, members in groups.items():
        # 收集所有 title_en/author_en 候选
        title_en_candidates = [(b.get("title_en") or "").strip() for _, b in members]
        title_en_best = next((t for t in title_en_candidates if t), "")
        author_en_candidates = [(b.get("author_en") or "").strip() for _, b in members]
        author_en_best = next((t for t in author_en_candidates if t), "")

        # 选出最完整代表
        def score(item):
            _, b = item
            s = 0
            if (b.get("title_en") or "").strip():
                s += 1000
            if (b.get("author_en") or "").strip():
                s += 200
            s += (b.get("zh_chars") or 0) // 1000   # 更多中文字数优先
            if b.get("zh_chapters", 0) > 0:
                s += 10
            if b.get("has_sample"):
                s += 5
            return s

        members_sorted = sorted(members, key=score, reverse=True)
        rep_idx, rep = members_sorted[0]

        # 统计互补填充（不管最终保留哪条，只要该条目原来缺就补）
        for _, b in members:
            if not (b.get("title_en") or "").strip() and title_en_best:
                fill_en += 1
            if not (b.get("author_en") or "").strip() and author_en_best:
                fill_author_en += 1

        # 对代表补全
        if not (rep.get("title_en") or "").strip() and title_en_best:
            rep["title_en"] = title_en_best
        if not (rep.get("author_en") or "").strip() and author_en_best:
            rep["author_en"] = author_en_best

        if len(members) > 1:
            merged_count += 1

        deduped.append(rep)
        seen_indices.add(rep_idx)

    # 3. 排序保持原始顺序，id 重连续化（CL_001 ~ CL_N 形式不好，保持原 id 即可，但统一类别前缀避免混乱）
    # 排序：按 category → title_zh（近似）
    deduped.sort(key=lambda b: (b.get("category", ""), canon(b.get("title_zh"))))

    # 4. 更新统计
    total_zh = sum(b.get("zh_chars", 0) for b in deduped)
    total_en = sum(b.get("en_words", 0) for b in deduped)

    new = {
        "total_works": len(deduped),
        "total_zh_chars": total_zh,
        "total_en_words": total_en,
        "books": deduped,
    }

    # catalog.json 保留 metadata 字段
    if fname == "catalog.json" and "metadata" in raw:
        out = {"metadata": raw["metadata"], "total_works": len(deduped),
               "total_zh_chars": total_zh, "total_en_words": total_en, "books": deduped}
    else:
        out = new

    with open(path, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)

    print("去重后:", len(deduped), " 合并组:", merged_count)
    print("title_en 补填:", fill_en, " author_en 补填:", fill_author_en)
    has_en = sum(1 for b in deduped if (b.get("title_en") or "").strip())
    print("含 title_en:", has_en, "/", len(deduped))
    print("zh_chars:", total_zh, " en_words:", total_en)

print("\n完成。请重新运行 generate_author_pages.py 重生成作者页。")
