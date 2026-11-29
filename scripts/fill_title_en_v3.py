# -*- coding: utf-8 -*-
# @REASON 最终版 Wikipedia 补全：REST summary 拿 wikibase_item → Wikidata 取 en 标题。
# @CONSTRAINT 关 SSL 验证 + UA 规避 403；限速 0.4s；绝不编造。
import json, os, re, ssl, time, urllib.request, urllib.parse, urllib.error
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")

UA = "WorldClassicsBot/1.0 (https://example.org; worldclassics@example.com)"
CTX = ssl.create_default_context()
CTX.check_hostname = False
CTX.verify_mode = ssl.CERT_NONE

def wget(url, timeout=12):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
    with urllib.request.urlopen(req, context=CTX, timeout=timeout) as r:
        return json.loads(r.read().decode("utf-8", errors="replace"))

with open(os.path.join(DATA, "books_web.json"), "r", encoding="utf-8") as f:
    bw = json.load(f)
books = bw["books"]

# 待处理：空 title_en + 可疑（马丁·伊登被错配 The Double）
FIX = []
for b in books:
    en = (b.get("title_en") or "").strip()
    if not en:
        FIX.append(b)
    elif en == "The Double" and "杰克·伦敦" in b.get("author_zh", ""):
        FIX.append(b)
print("待补全:", len(FIX))

cache = {}
errors = []

def get_en_title(zh_name, author_zh):
    """zh 书名 → wikibase_item → Wikidata en 标题"""
    if zh_name in cache:
        return cache[zh_name]

    # 尝试列表：完整名 → 主名（去副标题）→ 主名+作者姓
    au_simple = re.sub(r"[·•·・]", " ", author_zh).split()[0] if author_zh else ""
    main_name = re.split(r"[:：]", zh_name)[0].strip()
    variants = [zh_name]
    if main_name != zh_name:
        variants.append(main_name)
    if au_simple and main_name:
        variants.append("%s %s" % (main_name, au_simple))

    for v in variants[:3]:
        # 1. REST summary 查中文页面
        url = "https://zh.wikipedia.org/api/rest_v1/page/summary/%s" % urllib.parse.quote(v)
        try:
            data = wget(url)
        except urllib.error.HTTPError as e:
            if e.code == 404:
                continue
            errors.append("%s HTTP %d" % (v, e.code))
            continue
        except Exception as e:
            errors.append("%s: %s" % (v, e))
            continue

        qid = data.get("wikibase_item")
        if not qid:
            time.sleep(0.4)
            continue

        # 2. Wikidata 取 en 标签
        wd_url = "https://www.wikidata.org/w/api.php?action=wbgetentities&ids=%s&props=labels&languages=en&format=json" % qid
        try:
            wd = wget(wd_url)
        except Exception as e:
            errors.append("%s wd: %s" % (qid, e))
            time.sleep(0.4)
            continue

        label = wd.get("entities", {}).get(qid, {}).get("labels", {}).get("en", {}).get("value")
        if label:
            cache[zh_name] = label
            time.sleep(0.4)
            return label
        time.sleep(0.4)

    cache[zh_name] = None
    return None

filled = 0
still_empty = 0
for i, b in enumerate(FIX):
    zh = b["title_zh"]
    au = b.get("author_zh", "")
    old_en = b.get("title_en", "")
    new_en = get_en_title(zh, au)
    if new_en:
        b["title_en"] = new_en
        filled += 1
        tag = "OVERRIDE" if old_en else "FILL"
        print("  #%d %s: [%s] %s → %s (old=%r)" % (i, tag, b["id"], zh[:20], new_en, old_en))
    else:
        still_empty += 1
        print("  #%d SKIP: [%s] %s" % (i, b["id"], zh[:20]))

# 同步 catalog.json
with open(os.path.join(DATA, "catalog.json"), "r", encoding="utf-8") as f:
    cat = json.load(f)
cat_by_id = {b["id"]: b for b in cat["books"]}
for b in books:
    cb = cat_by_id.get(b["id"])
    if cb is not None and cb.get("title_en", "") != b["title_en"]:
        cb["title_en"] = b["title_en"]
with open(os.path.join(DATA, "catalog.json"), "w", encoding="utf-8") as f:
    json.dump(cat, f, ensure_ascii=False, indent=2)

# 写回 books_web.json
bw["books"] = books
with open(os.path.join(DATA, "books_web.json"), "w", encoding="utf-8") as f:
    json.dump(bw, f, ensure_ascii=False, indent=2)

has_en = sum(1 for b in books if (b.get("title_en") or "").strip())
print("\n=== 最终 ===")
print("总数:", len(books), " 有 en:", has_en, " 仍空:", len(books)-has_en)
print("填充:", filled, " 仍空:", still_empty, " 错误:", len(errors))
if errors:
    print("错误样例:", errors[:5])
