# -*- coding: utf-8 -*-
# @REASON 补全 title_en：① penguin_new_books.json 同源匹配 ② Wikipedia 在线搜索兜底。
# @CONSTRAINT 绝不编造：Wikipedia 查不到的保持为空。限速 0.5s 规避 Wikimedia 429。
import json
import os
import re
import time
import urllib.request
import urllib.parse
import urllib.error
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")

UA = "WorldClassicsBot/1.0 (https://example.org; worldclassics@example.com)"

def canon(s):
    if not s:
        return ""
    s = re.sub(r"[\s\u3000]+", "", str(s))
    return s

def wget(url, timeout=10):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode("utf-8", errors="replace"))

# ---------- 加载 ----------
with open(os.path.join(DATA, "books_web.json"), "r", encoding="utf-8") as f:
    bw = json.load(f)
books = bw["books"]

with open(os.path.join(DATA, "catalog.json"), "r", encoding="utf-8") as f:
    cat = json.load(f)
cat_books = cat["books"]

penguin = None
pp = os.path.join(DATA, "penguin_new_books.json")
if os.path.isfile(pp):
    with open(pp, "r", encoding="utf-8") as f:
        penguin = json.load(f)
print("penguin:", len(penguin) if penguin else 0)

# ---------- 构建辅助映射 ----------
def index(items):
    d = defaultdict(list)
    for b in items:
        d[(canon(b.get("title_zh")), canon(b.get("author_zh")))].append(b)
    return d

p_idx = index(penguin or [])
print("penguin index 唯一键:", len(p_idx))

# ---------- 步骤 1: penguin 回填 ----------
filled_penguin = 0
for b in books:
    k = (canon(b.get("title_zh")), canon(b.get("author_zh")))
    if (b.get("title_en") or "").strip():
        continue
    # 先查同源（同一作者同一书名在 penguin 里有没有 en）
    matches = p_idx.get(k, [])
    en = next((m.get("title_en") for m in matches if (m.get("title_en") or "").strip()), None)
    if en:
        b["title_en"] = en.strip()
        filled_penguin += 1
print("penguin 回填 title_en:", filled_penguin)

# ---------- 步骤 2: Wikipedia 搜索兜底 ----------
empty_after_penguin = [b for b in books if not (b.get("title_en") or "").strip()]
print("penguin 后仍空:", len(empty_after_penguin))

# 构造搜索候选：(中文书名, 作者)
def wiki_search(name_zh, author_zh):
    """Wikipedia 搜索中文书名，尝试从搜索摘要找英文译名，或查 enwiki 链接"""
    q = "%s %s" % (name_zh, author_zh.split(" ")[0].split("·")[0].split("•")[0])
    url = "https://zh.wikipedia.org/w/api.php?action=query&list=search&srsearch=%s&format=json&utf8=1&srlimit=3" % urllib.parse.quote(q)
    try:
        data = wget(url)
    except Exception as e:
        print("  搜索失败:", name_zh, e)
        return None
    results = data.get("query", {}).get("search", [])
    if not results:
        return None
    # 取第一个结果标题（中文），然后查该页面的 langlinks 找英文标题
    page_title = results[0].get("title", "")
    if not page_title:
        return None
    time.sleep(0.3)
    # 用 REST API summary 拿 enwiki 标题
    try:
        summary_url = "https://zh.wikipedia.org/api/rest_v1/page/summary/%s" % urllib.parse.quote(page_title)
        summ = wget(summary_url)
    except Exception:
        return None
    # REST summary 里的 langlinks 可能是 "en": {"title": "xxx"}
    langlinks = summ.get("langlinks", [])
    if langlinks:
        for ll in langlinks:
            if ll.get("lang") == "en":
                return ll.get("title")
    # fallback: pageimage 之后有 originalimage.source 或 title_en? 没有就 None
    return None

filled_wiki = 0
still_empty = []
for b in empty_after_penguin:
    zh = (b.get("title_zh") or "").strip()
    au = (b.get("author_zh") or "").strip()
    en = wiki_search(zh, au)
    if en and en != zh:
        b["title_en"] = en
        filled_wiki += 1
        print("  + wiki: [%s] %s → %s" % (au[:10], zh[:15], en))
    else:
        still_empty.append(b)
    time.sleep(0.3)

print("\nWikipedia 回填:", filled_wiki)
print("最终仍空 title_en:", len(still_empty))
for b in still_empty[:50]:
    print("  - [%s] %s — %s" % (b.get("id",""), b.get("title_zh"), b.get("author_zh")))

# ---------- 同步到 catalog.json ----------
# 按 id 匹配，catalog 的对应记录也更新
cat_by_id = {b.get("id"): b for b in cat_books}
for b in books:
    cb = cat_by_id.get(b.get("id"))
    if cb is not None:
        if not (cb.get("title_en") or "").strip() and (b.get("title_en") or "").strip():
            cb["title_en"] = b["title_en"]

# ---------- 写回 ----------
# 更新 books_web
has_en = sum(1 for b in books if (b.get("title_en") or "").strip())
bw["books"] = books
bw["total_works"] = len(books)
bw["total_zh_chars"] = sum(b.get("zh_chars", 0) for b in books)
bw["total_en_words"] = sum(b.get("en_words", 0) for b in books)
with open(os.path.join(DATA, "books_web.json"), "w", encoding="utf-8") as f:
    json.dump(bw, f, ensure_ascii=False, indent=2)

# 更新 catalog
cat["books"] = cat_books
cat["total_works"] = len(cat_books)
cat["total_zh_chars"] = sum(b.get("zh_chars", 0) for b in cat_books)
cat["total_en_words"] = sum(b.get("en_words", 0) for b in cat_books)
with open(os.path.join(DATA, "catalog.json"), "w", encoding="utf-8") as f:
    json.dump(cat, f, ensure_ascii=False, indent=2)

print("\n=== 最终统计 ===")
print("total_works:", len(books), " 含 title_en:", has_en, " 空:", len(books)-has_en)
print("zh_chars:", bw["total_zh_chars"], " en_words:", bw["total_en_words"])
print("待更新 index.html KPI 从 383 → %d" % len(books))
