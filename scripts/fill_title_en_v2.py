# -*- coding: utf-8 -*-
# @REASON 用 Wikipedia 权威源为剩余空 title_en 补全，并校验已有的 title_en 是否正确。
# @CONSTRAINT 原始 CL_小黑书 / CL_莎士比亚 / 已被证明正确的（如 The Great Gatsby）保留；
#             只对空 title_en + 可疑（如 The Double 被错配给马丁·伊登）做 Wikipedia 补全。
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

def wget(url, timeout=15):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode("utf-8", errors="replace"))

with open(os.path.join(DATA, "books_web.json"), "r", encoding="utf-8") as f:
    bw = json.load(f)
books = bw["books"]
print("总数:", len(books))

# 标记：哪些 title_en 是之前同源互补来的（可疑）？
# 策略：category 是"社会文化经典/悬疑冒险经典/情感故事经典"且 id 不是 CL_小黑书/CL_莎士比亚 的，
# 且 title_en 不是原生值（原生值通常来自 penguin 原始源）的视为可校验。
# 简单策略：先列出现有 title_en 全部，按 author 检查是否有一本的 en 与同作者其他书差异巨大。

# 更直接：对所有有 title_en 的书，做 Wikipedia 校验——取 enwiki 标题看是否大致匹配
# 但更高效的做法是：只对空的 + 明显错配的补全
# 先看所有空 title_en + 列出已有 title_en 让我抽查

# 实际策略：对剩余空的 125 本 + 对所有书用 Wikipedia 补全（如果 enwiki 存在）
# 分批跑，每 30 本停一下，避免 429

TODO = [b for b in books if not (b.get("title_en") or "").strip()]
print("待补全（空 title_en）:", len(TODO))
# 再加上已有的但可疑的：检查同 author_zh + title_zh 但 en 与书名明显不匹配的
# 比如 CL_悬疑冒险_029 马丁·伊登 → The Double（杰克·伦敦显然不会写 The Double）
# 简单 heuristic：en 是 The Double 但 author_zh 不是陀思妥耶夫斯基
SUSPECT = []
for b in books:
    en = (b.get("title_en") or "").strip()
    if not en:
        continue
    if en == "The Double" and "陀思妥耶夫斯基" not in b.get("author_zh", ""):
        SUSPECT.append((b, "wrong_book"))
    # 还可以检查：author_zh 包含 Jack London/杰克·伦敦 但 en 是陀思妥耶夫斯基的书
    if "杰克·伦敦" in b.get("author_zh", "") and en in ("The Double",):
        SUSPECT.append((b, "wrong_book"))

print("可疑 title_en:", len(SUSPECT))
for b, r in SUSPECT:
    print("  [%s] zh=%s en=%s reason=%s" % (b["id"], b["title_zh"], b["title_en"], r))

# 合并待处理列表
FIX_IDS = {b["id"] for b in TODO} | {b["id"] for b, _ in SUSPECT}
FIX = [b for b in books if b["id"] in FIX_IDS]
print("总待处理:", len(FIX))

# ---------- Wikipedia 补全 ----------
cache = {}   # zh_title -> en_title 缓存（同一本书可能在多个系列出现）

def wiki_en_title(zh_name, author_zh):
    """用 Wikipedia REST summary 拿 zh 页面的 enwiki 标题"""
    global cache
    if zh_name in cache:
        return cache[zh_name]
    # 先尝试精确页面名（直接用中文书名查 summary）
    candidates = [zh_name]
    # 去掉副标题部分（如 "：茨威格中短篇小说选"）再查
    main = re.split(r"[:：—\-]", zh_name)[0].strip()
    if main and main != zh_name:
        candidates.insert(0, main)
    # 搜索词加作者（去"·"等点分隔符）
    au_simple = re.sub(r"[·•·・]", " ", author_zh).split()[0] if author_zh else ""
    if au_simple:
        candidates.append("%s %s" % (main, au_simple))

    for c in candidates[:3]:
        q = urllib.parse.quote(c)
        try:
            # 先直接当页面名
            url = "https://zh.wikipedia.org/api/rest_v1/page/summary/%s" % q
            data = wget(url)
            ll = data.get("langlinks", [])
            for l in ll:
                if l.get("lang") == "en":
                    cache[zh_name] = l["title"]
                    time.sleep(0.3)
                    return l["title"]
        except urllib.error.HTTPError as e:
            if e.code != 404:
                pass
        except Exception:
            pass
        # 再搜索
        try:
            url = "https://zh.wikipedia.org/w/api.php?action=query&list=search&srsearch=%s&format=json&utf8=1&srlimit=2" % q
            data = wget(url)
            results = data.get("query", {}).get("search", [])
            if results:
                page_title = results[0]["title"]
                url2 = "https://zh.wikipedia.org/api/rest_v1/page/summary/%s" % urllib.parse.quote(page_title)
                summ = wget(url2)
                ll = summ.get("langlinks", [])
                for l in ll:
                    if l.get("lang") == "en":
                        cache[zh_name] = l["title"]
                        time.sleep(0.3)
                        return l["title"]
        except Exception:
            pass
        time.sleep(0.3)
    cache[zh_name] = None
    return None

filled = 0
still_empty = 0
for i, b in enumerate(FIX):
    zh = b.get("title_zh", "")
    au = b.get("author_zh", "")
    old_en = b.get("title_en", "")
    new_en = wiki_en_title(zh, au)
    if new_en:
        b["title_en"] = new_en
        filled += 1
        if old_en and old_en != new_en:
            print("  #%d OVERRIDE: [%s] %s %s → %s (old=%s)" % (i, b["id"], au[:8], zh[:15], new_en, old_en))
        else:
            print("  #%d FILL: [%s] %s %s → %s" % (i, b["id"], au[:8], zh[:15], new_en))
    else:
        still_empty += 1
        print("  #%d SKIP: [%s] %s %s" % (i, b["id"], au[:8], zh[:15]))

# 同步到 catalog.json
with open(os.path.join(DATA, "catalog.json"), "r", encoding="utf-8") as f:
    cat = json.load(f)
cat_by_id = {b["id"]: b for b in cat["books"]}
for b in books:
    cb = cat_by_id.get(b["id"])
    if cb is not None and b["title_en"] != cb.get("title_en", ""):
        cb["title_en"] = b["title_en"]
with open(os.path.join(DATA, "catalog.json"), "w", encoding="utf-8") as f:
    json.dump(cat, f, ensure_ascii=False, indent=2)

# 写回 books_web.json
has_en = sum(1 for b in books if (b.get("title_en") or "").strip())
bw["books"] = books
with open(os.path.join(DATA, "books_web.json"), "w", encoding="utf-8") as f:
    json.dump(bw, f, ensure_ascii=False, indent=2)

print("\n=== 最终 ===")
print("总数:", len(books), " 有 en:", has_en, " 仍空:", len(books)-has_en)
print("Wikipedia 填充:", filled, " 仍空:", still_empty)
