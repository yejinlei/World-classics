# -*- coding: utf-8 -*-
# @REASON 用 books_web.json 的权威 title_en 修复 reader 目录 133 个被污染文件（title_en=中文书名）。
#         reader 是双语阅读器，title_en 应与 books_web 一致。
# @CONSTRAINT 不编造：只写 books_web.json 已确认的 title_en；books_web 无则保持原值（可能还是中文，但那是源问题）。
import json, os, re, glob
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")

with open(os.path.join(DATA, "books_web.json"), "r", encoding="utf-8") as f:
    books = json.load(f)["books"]
# id -> title_en（权威）
en_by_id = {}
for b in books:
    en = (b.get("title_en") or "").strip()
    if en and not re.search(r"[\u4e00-\u9fff]", en):
        en_by_id[b["id"]] = en

def has_cn(s): return bool(re.search(r"[\u4e00-\u9fff]", s or ""))

fixed = 0; still_cn = 0
for fn in glob.glob(os.path.join(DATA, "reader", "*.json")):
    bid = os.path.basename(fn)[:-5]
    try:
        with open(fn, "r", encoding="utf-8") as f:
            d = json.load(f)
    except Exception:
        continue
    cur_en = (d.get("title_en") or "").strip()
    if bid in en_by_id and (not cur_en or has_cn(cur_en) or cur_en != en_by_id[bid]):
        d["title_en"] = en_by_id[bid]
        with open(fn, "w", encoding="utf-8") as f:
            json.dump(d, f, ensure_ascii=False, indent=1)
        fixed += 1
    elif has_cn(cur_en):
        still_cn += 1

print("修复 reader title_en:", fixed, " 仍含中文(源无权威en):", still_cn)

# 验证
cnt = 0; total = 0
for fn in glob.glob(os.path.join(DATA, "reader", "*.json")):
    total += 1
    try:
        d = json.load(open(fn, encoding="utf-8"))
        if has_cn((d.get("title_en") or "")):
            cnt += 1
    except Exception:
        pass
print("reader 总:", total, " 仍污染:", cnt)
