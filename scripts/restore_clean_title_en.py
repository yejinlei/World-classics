# -*- coding: utf-8 -*-
# @REASON 用干净的备份（.bak，title_en 无污染）重建 books_web.json/catalog.json 的 title_en。
#         当前文件被污染：reader 的 title_en 是中文占位，脚本误当英文写回 → 246 本被污染成中文。
#         方案：以 .bak 的 title_en 为权威（无污染），按 id 恢复；再对空值尝试从 .bak 的同源（zh+author）互补。
import json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")

def has_chinese(s):
    return bool(re.search(r"[\u4e00-\u9fff]", s or ""))

# 1. 读备份权威 title_en
def load(fn):
    with open(os.path.join(DATA, fn), "r", encoding="utf-8") as f:
        d = json.load(f)
    return d["books"] if isinstance(d, dict) and "books" in d else d

bak_books = load("books_web.json.bak")
bak_by_id = {}
bak_by_key = {}  # (zh,author) -> title_en 列表
for b in bak_books:
    bid = b.get("id")
    if bid:
        bak_by_id[bid] = b
    zh = (b.get("title_zh") or "").strip()
    au = (b.get("author_zh") or "").strip()
    en = (b.get("title_en") or "").strip()
    if zh and au and en and not has_chinese(en):
        bak_by_key.setdefault((zh, au), []).append(en)

print("备份: %d 本, 有干净 title_en: %d" % (len(bak_books), len(bak_by_id)))

# 2. 读当前（污染）文件
for fname in ["books_web.json", "catalog.json"]:
    with open(os.path.join(DATA, fname), "r", encoding="utf-8") as f:
        d = json.load(f)
    books = d["books"]
    restored = 0
    key_restored = 0
    cleared = 0
    for b in books:
        bid = b.get("id")
        cur_en = (b.get("title_en") or "").strip()
        # 若当前值含中文 → 污染，清空待权威恢复
        if has_chinese(cur_en):
            b["title_en"] = ""
            cleared += 1
        # 权威恢复：优先按 id 从备份
        src = bak_by_id.get(bid)
        if src:
            en = (src.get("title_en") or "").strip()
            if en and not has_chinese(en):
                if not b.get("title_en"):
                    b["title_en"] = en
                    restored += 1
                continue
        # 兜底：按 (zh,author) 从备份键找
        k = ((b.get("title_zh") or "").strip(), (b.get("author_zh") or "").strip())
        cands = bak_by_key.get(k, [])
        if cands and not b.get("title_en"):
            b["title_en"] = cands[0]
            key_restored += 1
    # 写回
    d["books"] = books
    d["total_works"] = len(books)
    with open(os.path.join(DATA, fname), "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=2)
    ne = sum(1 for b in books if (b.get("title_en") or "").strip())
    print("%s: 恢复=%d, 键恢复=%d, 清污染=%d, 有en=%d, 空=%d" %
          (fname, restored, key_restored, cleared, ne, len(books)-ne))

# 3. 验证
with open(os.path.join(DATA, "books_web.json"), "r", encoding="utf-8") as f:
    books = json.load(f)["books"]
chinese = sum(1 for b in books if has_chinese((b.get("title_en") or "").strip()))
print("\n最终 books_web.json: total=%d, 有en=%d, 空=%d, 污染=%d" %
      (len(books), sum(1 for b in books if (b.get('title_en') or '').strip()),
       sum(1 for b in books if not (b.get('title_en') or '').strip()), chinese))
