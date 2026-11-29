# -*- coding: utf-8 -*-
# @REASON 修复"很多作者没有画像"：text_to_image 接口对浏览器(带 Origin/Referer)请求返回 403，
#         导致页面引用该 URL 必然失败 → onerror 回退字形头像。
#         本脚本为全部作者从 Wikipedia REST summary API 补抓真实缩略图（Wikimedia CDN，支持 CORS，
#         浏览器实测 status=200/type=cors），写入 authors_content.json 的 enriched[正名].thumbnail。
#         生成器 resolve_portrait 优先用该真实画像，彻底摆脱 text_to_image 依赖。
# @CONSTRAINT 真实抓取不编造：只用 Wikipedia 返回的 thumbnail.source；抓不到则保持原样（走字形/本地回退）。
#             可重复执行（幂等）：已存在的 thumbnail 且以 http 开头则跳过。
import os
import json
import time
import urllib.request
import urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
path = os.path.join(ROOT, "data", "authors_content.json")

UA = "WorldClassicsBot/1.0 (https://example.org; worldclassics@example.com)"

with open(path, "r", encoding="utf-8") as f:
    content = json.load(f)

ALIASES = content.get("aliases", {})
ENRICHED = content.setdefault("enriched", {})  # 正名 -> {...}

# @REASON 需要补抓的键 = enriched 里已有条目但缺 thumbnail，或 profile 作家未在 enriched
#         统一以"正名"为键写入 enriched。
# 收集候选：enriched 现有键 + profiles 键 + life_years 键
keys = set(ENRICHED.keys())
keys.update(content.get("profiles", {}).keys())
keys.update(content.get("life_years", {}).keys())

# 正名化（enriched 键已是正名；profiles/life 可能用异名）
def canon(k):
    return ALIASES.get(k, k)

# 需要抓的 = 无 http thumbnail 的
todo = []
for k in keys:
    ck = canon(k)
    en = ENRICHED.setdefault(ck, {})   # @REASON 确保写到 enriched[正名] 原字典（此前用局部 {} 导致丢写）
    th = (en.get("thumbnail") or "").strip()
    if not th.startswith("http"):
        todo.append((ck, en))

print("需补抓缩略图的作者:", len(todo))


def get_thumbnail(wiki_title):
    """取 wikipedia summary 的 thumbnail.source；wiki_title 为已解析词条名"""
    u = "https://zh.wikipedia.org/api/rest_v1/page/summary/" + urllib.parse.quote(wiki_title)
    req = urllib.request.Request(u, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        d = json.loads(r.read())
    return ((d.get("thumbnail") or {}).get("source") or "").strip()


def search_wiki(name):
    """搜索回退：zh.wikipedia 全站搜索，取首个词条标题"""
    u = ("https://zh.wikipedia.org/w/api.php?action=query&list=search&srsearch=" +
         urllib.parse.quote(name) + "&srlimit=3&format=json")
    req = urllib.request.Request(u, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        d = json.loads(r.read())
    hits = d.get("query", {}).get("search", [])
    return hits[0]["title"] if hits else None


got = 0
fail = []
for ck, en in todo:
    # 尝试用已有 wiki_title 直查，再搜索
    title = en.get("wiki_title") or ck
    try:
        th = get_thumbnail(title)
        if not th:
            st = search_wiki(ck)
            if st:
                th = get_thumbnail(st)
    except Exception as e:
        # 直查失败尝试搜索
        try:
            st = search_wiki(ck)
            th = get_thumbnail(st) if st else ""
        except Exception:
            th = ""
    if th:
        en["thumbnail"] = th
        got += 1
    else:
        fail.append(ck)
    time.sleep(0.3)  # 温和限速

with open(path, "w", encoding="utf-8") as f:
    json.dump(content, f, ensure_ascii=False, indent=2)

print("成功补抓:", got, "| 失败:", len(fail))
if fail:
    print("失败清单:", fail)