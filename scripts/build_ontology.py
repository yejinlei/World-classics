# -*- coding: utf-8 -*-
# @REASON 从馆藏作品数据 + 作家档案统一构建「作者↔作品」本体论，产出 data/ontology.json 供主页渲染。
#         节点：Author（正名，异名归一）/ Book；边：wrote（作者→作品）。
#         分面（facets）：文学流派/题材/地域/时代/文体/大系；全部由馆藏真实字段聚合，不编造。
import os, json, unicodedata, re, time
from collections import Counter, defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")

def slugify(name_en, fallback):
    """@REASON 与专辑页 slug 规则一致：NFKD 去音标转 kebab-case，保证深链可对齐"""
    s = unicodedata.normalize("NFKD", name_en or "")
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = re.sub(r"[^a-zA-Z0-9]+", "-", s).strip("-").lower()
    return s or fallback

def main():
    books = json.load(open(os.path.join(DATA, "books_web.json"), encoding="utf-8"))["books"]
    content = json.load(open(os.path.join(DATA, "authors_content.json"), encoding="utf-8"))
    index = json.load(open(os.path.join(DATA, "authors_index.json"), encoding="utf-8"))
    aliases = content.get("aliases", {})
    profiles = content.get("profiles", {})
    life = content.get("life_years", {})
    enriched = content.get("enriched", {})

    def canon(n):
        return aliases.get(n, n)

    # ---------------- 作者节点（以专辑页 slug 为权威清单，保证与站内 162 位一致） ----------------
    author_nodes = {}   # slug -> node
    raw_to_slug = {}    # 原始 author_zh -> slug
    for a in index["authors"]:
        slug = a["slug"]
        author_nodes[slug] = {
            "id": "A:" + slug, "kind": "author", "name": a["name"], "name_en": a.get("name_en", ""),
            "years": a.get("years", ""), "works": a.get("count", 0), "featured": bool(a.get("featured")),
            "slug": slug,
        }
        raw_to_slug[a["name"]] = slug

    # 馆藏中出现的作者（应全在 index 内；异常名兜底补建节点）
    extra = []
    for b in books:
        raw = b["author_zh"]
        if raw not in raw_to_slug:
            slug = "author-" + (slugify(b.get("author_en", ""), unicodedata.normalize("NFKD", raw)) or raw)
            raw_to_slug[raw] = slug
            author_nodes[slug] = {
                "id": "A:" + slug, "kind": "author", "name": raw,
                "name_en": b.get("author_en", ""), "years": "", "works": 0,
                "featured": False, "slug": slug,
            }
            extra.append(raw)

    # 作者属性：生卒年/性别（正名 life_years 优先，其次 profile，其次抓取）
    for slug, node in author_nodes.items():
        raw = node["name"]
        c = canon(raw)
        l = life.get(raw) or life.get(c)
        p = profiles.get(raw) or profiles.get(c)
        e = enriched.get(c) or enriched.get(raw)
        birth = death = None
        if l:
            birth, death = l[0], l[1]
        elif p:
            birth, death = p.get("birth"), p.get("death")
        if birth is None and e:
            birth, death = e.get("birth"), e.get("death")
        node["birth"], node["death"] = birth, death
        node["gender"] = (l or [None, None, "x"])[2] if l else ((p or {}).get("gender") or "x")
        if p and p.get("region"):
            node["region"] = p["region"]

    # ---------------- 作品节点 + wrote 边 ----------------
    book_nodes, edges = [], []
    seen_bid = set()
    genre_cnt = Counter(); theme_cnt = Counter(); region_cnt = Counter()
    epoch_cnt = Counter(); form_cnt = Counter(); series_cnt = Counter()
    zh_total = en_total = 0
    years_of_author = defaultdict(list)   # slug -> [(birth, death), ...] 用于时代分面

    for b in books:
        bid = b.get("id")
        if not bid:
            continue
        bid = "B:" + str(bid)
        if bid in seen_bid:
            continue
        seen_bid.add(bid)
        slug = raw_to_slug.get(b["author_zh"]) or ("author-" + b["author_zh"])
        node = {
            "id": bid, "kind": "book", "name": b.get("title_zh", ""), "name_en": b.get("title_en", ""),
            "author": slug, "author_name": b["author_zh"],
            "genre": b.get("genre", ""), "theme": b.get("theme", ""),
            "region": b.get("region", ""), "epoch": b.get("epoch", ""),
            "form": b.get("form", ""), "category": b.get("category", ""),
            "zh_chars": b.get("zh_chars", 0), "en_words": b.get("en_words", 0),
        }
        book_nodes.append(node)
        edges.append({"source": "A:" + slug, "target": bid, "rel": "wrote"})
        genre_cnt[node["genre"]] += 1
        theme_cnt[node["theme"]] += 1
        region_cnt[node["region"]] += 1
        epoch_cnt[node["epoch"]] += 1
        if node["form"]:
            form_cnt[node["form"]] += 1
        series_cnt[b.get("category", "")] += 1
        zh_total += node["zh_chars"]; en_total += node["en_words"]

    # 作品按语种规模排序，供前端截断取 TopN 渲染
    book_nodes.sort(key=lambda x: -(x["zh_chars"] + x["en_words"]))

    # ---------------- 分面 ----------------
    def facet(counter, limit=14):
        return [{"name": k, "value": v} for k, v in counter.most_common(limit) if k]

    # 作者时代分面（按生年粗分，仅用于统计展示）
    def era_of(birth):
        if birth is None:
            return "生年不详"
        if birth < 0:
            return "古典时代（公元前后）"
        if birth <= 1600:
            return "文艺复兴与早期近代"
        if birth <= 1800:
            return "启蒙与古典"
        if birth <= 1900:
            return "十九世纪"
        if birth <= 1950:
            return "二十世纪初"
        return "二十世纪中后期"

    era_cnt = Counter()
    for node in author_nodes.values():
        era_cnt[era_of(node["birth"])] += 1

    def fmt_year(y):
        if y is None:
            return "?"
        return "前%d" % (-y) if y < 0 else str(y)

    graph_nodes = []
    for slug, node in author_nodes.items():
        graph_nodes.append({"id": node["id"], "name": node["name"], "name_en": node["name_en"],
                            "years": node["years"],
                            "years_full": "%s – %s" % (fmt_year(node["birth"]), fmt_year(node["death"])),
                            "kind": "author", "symbolSize": min(46, 14 + node["works"] * 2.6),
                            "works": node["works"], "featured": node["featured"], "slug": node["slug"],
                            "region": node.get("region", ""), "birth": node["birth"], "death": node["death"]})
    for n in book_nodes:
        graph_nodes.append({"id": n["id"], "name": n["name"], "name_en": n["name_en"],
                            "kind": "book", "genre": n["genre"], "theme": n["theme"],
                            "region": n["region"], "epoch": n["epoch"], "form": n["form"],
                            "zh_chars": n["zh_chars"], "en_words": n["en_words"]})

    graph_edges = [{"source": e["source"], "target": e["target"]} for e in edges]

    ontology = {
        "meta": {"updated": time.strftime("%Y-%m-%d"),
                 "sources": ["data/books_web.json", "data/authors_content.json", "data/authors_index.json"]},
        "stats": {
            "authors": len(author_nodes), "books": len(book_nodes),
            "edges": len(edges),
            "zh_chars": zh_total, "en_words": en_total,
            "zh_wan": round(zh_total / 10000.0, 1), "en_wan": round(en_words_wan(en_total)),
        },
        "facets": {
            "genre": facet(genre_cnt), "theme": facet(theme_cnt),
            "region": facet(region_cnt, 20), "epoch": facet(epoch_cnt, 20),
            "form": facet(form_cnt, 20), "series": facet(series_cnt, 12),
            "era": facet(era_cnt, 20),
        },
        "graph": {"nodes": graph_nodes, "edges": graph_edges},
        "authors": sorted(author_nodes.values(), key=lambda x: (-x["works"], x["name"])),
    }

    out = os.path.join(DATA, "ontology.json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump(ontology, f, ensure_ascii=False, separators=(",", ":"))
    print("ontology.json -> %s" % out)
    print("authors=%d books=%d edges=%d facets=%s" % (
        ontology["stats"]["authors"], ontology["stats"]["books"], ontology["stats"]["edges"],
        {k: len(v) for k, v in ontology["facets"].items()}))
    if extra:
        print("警告：馆藏中未在 authors_index 的原始作者名（已兜底补节点）：", extra)


def en_words_wan(n):
    return round(n / 10000.0, 1)


if __name__ == "__main__":
    main()
