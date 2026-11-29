# -*- coding: utf-8 -*-
# @REASON 抓取无手写档案作家的详细生平，整合进 authors_content.json（enriched）。
#         多源策略：主源 zh.wikipedia 全文 extract（已验证可用、内容最全）；
#         次源 REST summary 补 description；wiki 失败者记录待 browser-use 抓百度百科补充。
# @CONSTRAINT 绝不编造：抓不到就留空走现有 fallback；生卒年仅当 wiki 给出且 life_years 缺失才补。
import os, re, json, time, html as html_mod, urllib.request, urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
BOOKS_PATH = os.path.join(DATA, "books_web.json")
CONTENT_PATH = os.path.join(DATA, "authors_content.json")

UA = {"User-Agent": "WorldClassicsBot/1.0 (https://example.org; worldclassics@example.com)",
      "Accept-Language": "zh-CN,zh;q=0.9"}

def http_get(url, tries=3, wait=8):
    """@REASON 规范 UA 绕 wikimedia 429；重试带退避。"""
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=25) as r:
                return r.read().decode("utf-8", "ignore")
        except Exception as e:
            if i == tries - 1:
                return None
            time.sleep(wait * (i + 1))
    return None

def wiki_extract(title, lang="zh"):
    """@REASON 全篇纯文本 extract：含'生平'章节，最丰富。redirects=1 自动重定向。"""
    url = ("https://%s.wikipedia.org/w/api.php?action=query&prop=extracts&explaintext"
           "&format=json&redirects=1&titles=" % lang + urllib.parse.quote(title))
    d = http_get(url)
    if not d:
        return None, None
    try:
        j = json.loads(d)
    except Exception:
        return None, None
    p = list(j.get("query", {}).get("pages", {}).values())[0]
    if p.get("missing"):
        return None, None
    ext = p.get("extract") or ""
    return p.get("title"), ext


def wiki_search(title, lang="zh", limit=5):
    """@REASON zh 直查失败（简体名/点号差异）时，搜索取首个高相关词条（繁体标题）。"""
    url = ("https://%s.wikipedia.org/w/api.php?action=query&list=search&srsearch=" % lang +
           urllib.parse.quote(title) + "&format=json&srlimit=%d" % limit)
    d = http_get(url)
    if not d:
        return []
    try:
        j = json.loads(d)
        return [(s["title"], s.get("wordcount", 0)) for s in j.get("query", {}).get("search", [])]
    except Exception:
        return []


def find_zh(name):
    """@REASON 多级回退定位中文词条：直查 -> 搜索。返回 (wiki_title, extract) 或 (None, None)。"""
    t, e = wiki_extract(name, "zh")
    if e:
        return t, e
    for cand, wc in wiki_search(name, "zh"):
        if wc < 200:  # 太短不是正文
            continue
        t2, e2 = wiki_extract(cand, "zh")
        if e2 and len(e2) > wc * 0.5:  # 确认正文长度
            return t2, e2
    return None, None

def wiki_summary(title):
    """@REASON REST summary：description + 引言 + 缩略图，补充信息。"""
    url = "https://zh.wikipedia.org/api/rest_v1/page/summary/" + urllib.parse.quote(title)
    d = http_get(url)
    if not d:
        return None
    try:
        return json.loads(d)
    except Exception:
        return None

def parse_years_from_text(text):
    """@REASON 从 wiki 全文首部提取生卒年（形如 1818年11月9日—1883年9月3日），不编造。"""
    if not text:
        return None, None
    m = re.search(r"(\d{3,4})年\d{1,2}月\d{1,2}日[—–-](\d{3,4})年\d{1,2}月\d{1,2}日", text)
    if m:
        return int(m.group(1)), int(m.group(2))
    m = re.search(r"(\d{3,4})年[—–-](\d{3,4})年", text)
    if m:
        return int(m.group(1)), int(m.group(2))
    return None, None

def clean_bio(text, max_len=5200):
    """@REASON 截断到段落边界，去导航/编辑标记，保持可读。"""
    if not text:
        return ""
    # 去掉 == 标题 == 保留（作为小节分隔更清晰），但去掉多余空行
    lines = [ln.rstrip() for ln in text.split("\n")]
    # 去掉维基脚注引用残留 [1][2]
    txt = "\n".join(lines)
    txt = re.sub(r"\[\d+(?:[，,]\s*\d+)*\]", "", txt)
    txt = re.sub(r"\n{3,}", "\n\n", txt).strip()
    if len(txt) <= max_len:
        return txt
    cut = txt[:max_len]
    # 在最近段落边界截断
    idx = cut.rfind("\n\n")
    return cut[:idx] if idx > 300 else cut

def main(limit=None, delay=1.2):
    books = json.load(open(BOOKS_PATH, encoding="utf-8"))["books"]
    content = json.load(open(CONTENT_PATH, encoding="utf-8"))
    profiles = content.get("profiles", {})
    aliases = content.get("aliases", {})
    life = content.get("life_years", {})
    enriched = content.setdefault("enriched", {})  # name -> {bio, desc, wiki_title, birth, death, source}

    def canon(n):
        return aliases.get(n, n)

    groups = {}
    for b in books:
        groups.setdefault(b["author_zh"], []).append(b)

    # 无 profile 作家（正名），已 enriched 的可跳过
    no_prof = sorted({canon(g) for g in groups if canon(g) not in profiles})
    todo = [n for n in no_prof if n not in enriched or not enriched[n].get("bio")]
    if limit:
        todo = todo[:limit]
    print("无档案作家 %d，待抓取 %d（limit=%s）" % (len(no_prof), len(todo), limit))

    ok, miss, err = 0, 0, 0
    for i, name in enumerate(todo, 1):
        entry = enriched.get(name, {})
        # ① zh.wikipedia 直查/搜索
        title, ext = find_zh(name)
        src = "zh.wikipedia"
        if not ext:
            # ② en.wikipedia 英文名兜底
            en_name = None
            for b in groups.get(name, []):
                if b.get("author_en"):
                    en_name = b["author_en"]
                    break
            if en_name:
                t, e = wiki_extract(en_name, "en")
                if e:
                    title, ext, src = t, e, "en.wikipedia"
        if ext:
            entry["bio"] = clean_bio(ext)
            entry["wiki_title"] = title
            entry["source"] = src
            b, d = parse_years_from_text(ext[:800])
            if b and d:
                entry["birth"], entry["death"] = b, d
                if name not in life:
                    life[name] = [b, d, "x"]
            ok += 1
        else:
            miss += 1
            entry["wiki_miss"] = True
        # summary 补充 description（zh 优先）
        summ = wiki_summary(name) or wiki_summary(title)
        if summ:
            if summ.get("description") and not entry.get("desc"):
                entry["desc"] = summ["description"]
            if summ.get("thumbnail") and not entry.get("thumbnail"):
                entry["thumbnail"] = summ["thumbnail"].get("source")
        enriched[name] = entry
        print("[%d/%d] %s -> %s (%s字, %s)" % (i, len(todo), name,
              "OK" if ext else "MISS", len(entry.get("bio", "")), entry.get("source", "")))
        time.sleep(delay)

    # 写回
    content["enriched"] = enriched
    content["life_years"] = life
    content["updated"] = time.strftime("%Y-%m-%d")
    json.dump(content, open(CONTENT_PATH, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("\n完成：ok=%d miss=%d err=%d，已写回 authors_content.json" % (ok, miss, err))
    if miss:
        print("MISS 名单（待百度百科补充）：")
        for n in todo:
            if not enriched[n].get("bio"):
                print("  ", n)

if __name__ == "__main__":
    import sys
    limit = int(sys.argv[1]) if len(sys.argv) > 1 else None
    main(limit=limit)
