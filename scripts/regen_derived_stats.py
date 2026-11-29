# -*- coding: utf-8 -*-
# @REASON 从 books_web.json 最新数据重新生成所有依赖统计：
#   ontology.json stats, catalog.json metadata, ontology_stats.json, advanced_dashboard_stats.json
import json
import os
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")

with open(os.path.join(DATA, "books_web.json"), "r", encoding="utf-8") as f:
    bw = json.load(f)
books = bw["books"]
NB = len(books)
ZH = bw["total_zh_chars"]
EN = bw["total_en_words"]
print("books_web.json: %d 本, zh=%d, en=%d" % (NB, ZH, EN))

# ---------- 从 books 重新算分布 ----------
def dist(keyfn):
    c = Counter()
    for b in books:
        k = keyfn(b)
        if k:
            c[k] += 1
    return [{"name": k, "value": v} for k, v in c.most_common()]

genres = dist(lambda b: b.get("genre"))
themes = dist(lambda b: b.get("theme"))
regions = dist(lambda b: b.get("region"))
epochs = dist(lambda b: b.get("epoch"))
chronotopes = dist(lambda b: b.get("chronotope"))
forms = dist(lambda b: b.get("form"))
print("genres 分布:", {g["name"]: g["value"] for g in genres[:5]})

# ---------- 1. ontology.json stats ----------
op = os.path.join(DATA, "ontology.json")
with open(op, "r", encoding="utf-8") as f:
    ont = json.load(f)

ont["stats"] = {
    "authors": ont["stats"].get("authors", 162),
    "books": NB,
    "edges": NB,
    "zh_chars": ZH,
    "zh_wan": round(ZH / 10000.0, 1),
    "en_words": EN,
    "en_wan": round(EN / 10000.0, 1),
}
# facets 里也有 books 统计
if "facets" in ont:
    fac = ont["facets"]
    if isinstance(fac, dict):
        for k, v in fac.items():
            if isinstance(v, dict) and "value" in v and isinstance(v["value"], int):
                if abs(v["value"] - 383) < 5:   # 可能就是 books 数
                    v["value"] = NB
            elif isinstance(v, list):
                for item in v:
                    if isinstance(item, dict) and "value" in item and isinstance(item["value"], int):
                        if abs(item["value"] - 383) < 5:
                            item["value"] = NB

with open(op, "w", encoding="utf-8") as f:
    json.dump(ont, f, ensure_ascii=False, indent=2)
print("ontology.json stats 更新完成")

# ---------- 2. catalog.json metadata ----------
cp = os.path.join(DATA, "catalog.json")
with open(cp, "r", encoding="utf-8") as f:
    cat = json.load(f)
cat["metadata"]["total_books"] = NB
cat["metadata"]["total_zh_chars"] = ZH
cat["metadata"]["total_en_words"] = EN
with open(cp, "w", encoding="utf-8") as f:
    json.dump(cat, f, ensure_ascii=False, indent=2)
print("catalog.json metadata 更新完成")

# ---------- 3. ontology_stats.json ----------
# 尝试保留原有结构，只更新可重建字段
sp = os.path.join(DATA, "ontology_stats.json")
old = None
if os.path.isfile(sp):
    with open(sp, "r", encoding="utf-8") as f:
        old = json.load(f)

stats = {
    "total_books": NB,
    "total_zh_words": ZH,
    "total_en_words": EN,
    "total_aligned_pairs": old.get("total_aligned_pairs", 234673) if old else 234673,
    "total_ontology_nodes": old.get("total_ontology_nodes", 650) if old else 650,
    "total_ontology_edges": old.get("total_ontology_edges", 1780) if old else 1780,
    "genres": genres,
    "themes": themes,
    "regions": regions,
    "epochs": epochs,
    "chronotopes": chronotopes,
    "forms": forms,
}
with open(sp, "w", encoding="utf-8") as f:
    json.dump(stats, f, ensure_ascii=False, indent=2)
print("ontology_stats.json 重建完成")

# ---------- 4. advanced_dashboard_stats.json ----------
dp = os.path.join(DATA, "advanced_dashboard_stats.json")
if os.path.isfile(dp):
    with open(dp, "r", encoding="utf-8") as f:
        ds = json.load(f)
    # 递归替换 value=383 的 int 字段
    def fix(o):
        if isinstance(o, dict):
            for k, v in o.items():
                if isinstance(v, int) and abs(v - 383) < 5:
                    o[k] = NB
                else:
                    fix(v)
        elif isinstance(o, list):
            for x in o:
                fix(x)
    fix(ds)
    with open(dp, "w", encoding="utf-8") as f:
        json.dump(ds, f, ensure_ascii=False, indent=2)
    print("advanced_dashboard_stats.json 更新完成")

print("\n完成。现在更新 index.html 展示文字 + app.js fallback。")
