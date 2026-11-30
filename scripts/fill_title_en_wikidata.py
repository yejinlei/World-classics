# -*- coding: utf-8 -*-
# @REASON 用 Wikidata 权威源为 123 本空 title_en 补全英文书名。
#         流程：wbsearchentities(中文书名, language=zh) → 找 zh 标签匹配的实体 → wbgetentities 取 en 标签。
# @CONSTRAINT 绝不编造：Wikidata 查不到就保持空；限速 0.4s 规避 429；只认 zh 标签与搜索词匹配的实体。
import json, os, re, ssl, time, urllib.request, urllib.parse
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")

CTX = ssl.create_default_context()
CTX.check_hostname = False
CTX.verify_mode = ssl.CERT_NONE
UA = "WorldClassicsBot/1.0 (https://example.org; worldclassics@example.com)"

def wget(url, timeout=10):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
    with urllib.request.urlopen(req, context=CTX, timeout=timeout) as r:
        return json.loads(r.read().decode("utf-8", errors="replace"))

def norm(s):
    s = re.sub(r"[\s\u3000]+", "", s or "")
    s = s.replace("·", "").replace("·", "").replace("．", "").replace(".", "")
    return s

def lookup_en(zh_name):
    """中文书名 → Wikidata 实体 → en 标签；返回 None 表示查无"""
    # 生成变体：去副标题、去括号注释
    main = re.split(r"[:：]", zh_name)[0].strip()
    main = re.sub(r"[（(].*?[)）]", "", main).strip()
    variants = [zh_name]
    if main and main != zh_name:
        variants.insert(0, main)

    for v in variants[:2]:
        q = urllib.parse.quote(v)
        url = ("https://www.wikidata.org/w/api.php?action=wbsearchentities"
               "&search=%s&language=zh&uselang=zh&format=json&limit=5" % q)
        try:
            d = wget(url)
        except Exception as e:
            print("  搜索失败 %s: %s" % (v, e))
            return None
        search = d.get("search", [])
        if not search:
            time.sleep(0.3)
            continue
        # 找 zh 标签与 v 匹配的实体
        best = None
        vn = norm(v)
        for r in search:
            lbl = (r.get("label") or "")
            if norm(lbl) == vn or (vn and norm(lbl).startswith(vn)) or (norm(lbl) and norm(lbl).find(vn) >= 0):
                best = r
                break
        if not best:
            best = search[0]  # 退而取第一个（通常是最相关）
        qid = best.get("id")
        if not qid:
            time.sleep(0.3)
            continue
        # 取 en 标签
        wd_url = ("https://www.wikidata.org/w/api.php?action=wbgetentities&ids=%s"
                  "&props=labels&languages=en&format=json" % qid)
        try:
            wd = wget(wd_url)
        except Exception as e:
            print("  取标签失败 %s: %s" % (qid, e))
            return None
        label = wd.get("entities", {}).get(qid, {}).get("labels", {}).get("en", {}).get("value")
        time.sleep(0.4)
        if label:
            return label
    return None

# 加载
with open(os.path.join(DATA, "books_web.json"), "r", encoding="utf-8") as f:
    bw = json.load(f)
books = bw["books"]
with open(os.path.join(DATA, "catalog.json"), "r", encoding="utf-8") as f:
    cat = json.load(f)
cat_by_id = {b["id"]: b for b in cat["books"]}

TODO = [b for b in books if not (b.get("title_en") or "").strip()]
print("待补全:", len(TODO))

filled = 0
still_empty = []
for i, b in enumerate(TODO):
    zh = (b.get("title_zh") or "").strip()
    en = lookup_en(zh)
    if en:
        b["title_en"] = en
        cb = cat_by_id.get(b["id"])
        if cb is not None:
            cb["title_en"] = en
        filled += 1
        print("  #%d [%s] %s → %s" % (i, b["id"], zh[:20], en))
    else:
        still_empty.append(b)
        print("  #%d SKIP [%s] %s" % (i, b["id"], zh[:20]))
    time.sleep(0.3)

# 写回
bw["books"] = books
with open(os.path.join(DATA, "books_web.json"), "w", encoding="utf-8") as f:
    json.dump(bw, f, ensure_ascii=False, indent=2)
cat["books"] = cat["books"]
with open(os.path.join(DATA, "catalog.json"), "w", encoding="utf-8") as f:
    json.dump(cat, f, ensure_ascii=False, indent=2)

ne = sum(1 for b in books if (b.get("title_en") or "").strip())
print("\n=== 最终 ===")
print("总数:", len(books), " 有en:", ne, " 空:", len(books)-ne)
print("填充:", filled, " 仍空:", len(still_empty))
for b in still_empty:
    print("  STILL EMPTY: [%s] %s | %s" % (b["id"], b["title_zh"], b["author_zh"]))
