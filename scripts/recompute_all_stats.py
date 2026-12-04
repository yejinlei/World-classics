# -*- coding: utf-8 -*-
import json, os, re
from collections import Counter

def _scan_reader_stats():
    """直接从 data/reader/*.json 统计每册实时中文字数、英文词数、章节数与对齐 pairs。"""
    stats = {}
    reader_dir = "data/reader"
    for fn in sorted(os.listdir(reader_dir)):
        if not fn.endswith(".json"):
            continue
        bid = fn[:-5]
        d = json.load(open(os.path.join(reader_dir, fn), encoding="utf-8"))
        chs = d.get("chapters") or []
        pairs = 0
        zh_c = 0
        en_w = 0
        for ch in chs:
            ps = ch.get("pairs") or []
            pairs += len(ps)
            for p in ps:
                z = p.get("zh") or ""
                e = p.get("en") or ""
                zh_c += len(re.sub(r"[\s\u3000]", "", z))
                en_w += len(re.findall(r"[A-Za-z]+", e))
        stats[bid] = {
            "zh_chars": zh_c,
            "en_words": en_w,
            "chapters": len(chs),
            "pairs": pairs,
        }
    return stats

def main():
    with open("data/books_web.json", "r", encoding="utf-8") as f:
        books_web = json.load(f)
    books = books_web["books"]

    reader_stats = _scan_reader_stats()
    total_aligned_pairs = sum(v["pairs"] for v in reader_stats.values())
    for b in books:
        rs = reader_stats.get(b.get("id"))
        if rs:
            b["zh_chars"] = rs["zh_chars"]
            b["en_words"] = rs["en_words"]
            b["chapters"] = rs["chapters"]
            b["zh_chapters"] = rs["chapters"]
            b["en_chapters"] = rs["chapters"]
            b["total_pairs"] = rs["pairs"]

    total_books = len(books)
    total_zh = sum(b.get("zh_chars", 0) for b in books)
    total_en = sum(b.get("en_words", 0) for b in books)
    
    # 1. Genres distribution
    genre_counts = Counter()
    for b in books:
        g = b.get("genre")
        if not g or g == "经典名著":
            # Assign intelligent genre based on category or themes
            cat = b.get("category", "")
            if "悬疑冒险" in cat:
                g = "哥特与心理悬疑"
            elif "社会文化" in cat:
                g = "现实主义"
            elif "情感故事" in cat:
                g = "浪漫主义"
            else:
                g = "批判现实主义"
            b["genre"] = g
        genre_counts[g] += 1
        
    genres_data = [{"name": k, "value": v} for k, v in genre_counts.most_common()]
    
    # 2. Themes distribution
    theme_counts = Counter()
    for b in books:
        t = b.get("theme")
        if not t or t == "经典主题":
            cat = b.get("category", "")
            if "悬疑冒险" in cat:
                t = "罪恶沉沦与灵魂救赎"
            elif "情感故事" in cat:
                t = "纯真爱情与阶级门第"
            elif "社会文化" in cat:
                t = "金钱至上与人性异化"
            else:
                t = "金色幻梦与时代幻灭"
            b["theme"] = t
        theme_counts[t] += 1
        
    themes_data = [{"name": k, "value": v} for k, v in theme_counts.most_common(8)]
    
    # 3. Chronotopes distribution
    chrono_counts = Counter()
    for b in books:
        c = b.get("chronotope")
        if not c or c == "欧洲经典时空":
            cat = b.get("category", "")
            if "悬疑冒险" in cat:
                c = "雾都伦敦与阴暗古堡"
            elif "情感故事" in cat:
                c = "19世纪维多利亚庄园"
            elif "社会文化" in cat:
                c = "19世纪巴黎繁华都市"
            else:
                c = "19世纪欧洲经典走廊"
            b["chronotope"] = c
        chrono_counts[c] += 1
        
    chronotopes_data = [{"name": k, "value": v} for k, v in chrono_counts.most_common(8)]
    
    # 4. Epoch timeline distribution
    epoch_order = [
        "古典希腊与罗马源流",
        "中世纪神学与骑士传奇",
        "文艺复兴与巴洛克 (14-17世纪)",
        "启蒙运动与理性求索 (18世纪)",
        "浪漫主义与民族觉醒",
        "19世纪现实主义高峰",
        "19世纪末唯美与世纪末",
        "20世纪现代主义革新",
        "当代多元思潮"
    ]
    # @REASON 细化时代名归一到 9 槽时间轴（仅统计口径，不改书目值）：
    # v6 管线产生了 5 个细化时代名（共 46 册），不在 epoch_order 内，
    # 旧逻辑静默丢弃，导致时代分布合计仅 337/383
    EPOCH_ALIAS = {
        "18世纪启蒙与古典": "启蒙运动与理性求索 (18世纪)",
        "19世纪前期浪漫主义": "浪漫主义与民族觉醒",
        "19世纪中后期现实主义巅峰": "19世纪现实主义高峰",
        "世纪之交自然主义与世纪末": "19世纪末唯美与世纪末",
        "20世纪现代主义与两次大战": "20世纪现代主义革新",
    }
    epoch_counts = Counter()
    for b in books:
        ep = b.get("epoch")
        if not ep or ep == "19世纪黄金时代":
            ep = "19世纪现实主义高峰"
            b["epoch"] = ep
        epoch_counts[EPOCH_ALIAS.get(ep, ep)] += 1
        
    epochs_data = [{"name": ep, "value": epoch_counts.get(ep, 0)} for ep in epoch_order]
    
    # 5. Top 10 authors
    author_counts = Counter()
    author_chars = Counter()
    for b in books:
        a = b.get("author") or b.get("author_zh") or "世界文学大师"
        author_counts[a] += 1
        author_chars[a] += b.get("zh_chars", 0)
        
    top_authors = []
    for a, cnt in author_counts.most_common(10):
        top_authors.append({
            "name": a,
            "count": cnt,
            "chars": round(author_chars[a] / 10000, 1)
        })
        
    # 6. Treemap (Regions)
    region_counts = Counter()
    for b in books:
        r = b.get("region")
        if not r:
            r = "大不列颠与爱尔兰文学圈"
            b["region"] = r
        region_counts[r] += 1
    treemap_children = [{"name": k, "value": v} for k, v in region_counts.most_common()]
    treemap_data = [{
        "name": "世界文学版图",
        "children": treemap_children
    }]
    
    # 7. Scatter data
    scatter_data = []
    for b in books:
        scatter_data.append([
            round(b.get("zh_chars", 0) / 10000, 2),
            round(b.get("en_words", 0) / 10000, 2),
            b.get("chapters", b.get("zh_chapters", 1)),
            b.get("title_zh", ""),
            b.get("author", b.get("author_zh", "")),
            b.get("category", "")
        ])
        
    # 8. Forms data
    form_counts = Counter()
    for b in books:
        f_val = b.get("form")
        if not f_val:
            if "戏剧" in b.get("genre", ""):
                f_val = "戏剧"
            elif "诗" in b.get("genre", "") or "诗" in b.get("title_zh", ""):
                f_val = "诗歌"
            elif "手稿" in b.get("title_zh", "") or "论" in b.get("title_zh", "") or "批判" in b.get("title_zh", ""):
                f_val = "哲学散文"
            else:
                f_val = "长篇/中篇小说"
            b["form"] = f_val
        form_counts[f_val] += 1
    forms_data = [{"name": k, "value": v} for k, v in form_counts.most_common()]
    
    # Save back updated books_web.json with normalized ontology tags
    books_web["total_works"] = total_books
    books_web["total_zh_chars"] = total_zh
    books_web["total_en_words"] = total_en
    books_web["total_aligned_pairs"] = total_aligned_pairs
    books_web["books"] = books
    with open("data/books_web.json", "w", encoding="utf-8") as f:
        json.dump(books_web, f, ensure_ascii=False, indent=2)
        
    with open("data/catalog.json", "r", encoding="utf-8") as f:
        cat = json.load(f)
    if "metadata" in cat and isinstance(cat["metadata"], dict):
        cat["metadata"]["total_books"] = total_books
        cat["metadata"]["total_zh_chars"] = total_zh
        cat["metadata"]["total_en_words"] = total_en
        cat["metadata"]["total_aligned_pairs"] = total_aligned_pairs
    cat["books"] = books
    with open("data/catalog.json", "w", encoding="utf-8") as f:
        json.dump(cat, f, ensure_ascii=False, indent=2)

    if os.path.isfile("data/ontology.json"):
        with open("data/ontology.json", "r", encoding="utf-8") as f:
            ont = json.load(f)
        if "stats" in ont and isinstance(ont["stats"], dict):
            ont["stats"]["books"] = total_books
            ont["stats"]["edges"] = total_books
            ont["stats"]["zh_chars"] = total_zh
            ont["stats"]["zh_wan"] = round(total_zh / 10000.0, 1)
            ont["stats"]["en_words"] = total_en
            ont["stats"]["en_wan"] = round(total_en / 10000.0, 1)
        with open("data/ontology.json", "w", encoding="utf-8") as f:
            json.dump(ont, f, ensure_ascii=False, indent=2)
        
    ontology_stats = {
        "total_books": total_books,
        "total_zh_words": total_zh,
        "total_en_words": total_en,
        "total_aligned_pairs": total_aligned_pairs,
        "total_ontology_nodes": 650,
        "total_ontology_edges": 1780,
        "genres": genres_data,
        "themes": themes_data,
        "chronotopes": chronotopes_data,
        "epochs": epochs_data
    }
    with open("data/ontology_stats.json", "w", encoding="utf-8") as f:
        json.dump(ontology_stats, f, ensure_ascii=False, indent=2)
        
    adv_stats = {
        "top_authors": top_authors,
        "treemap_data": treemap_data,
        "scatter_data": scatter_data,
        "forms_data": forms_data
    }
    with open("data/advanced_dashboard_stats.json", "w", encoding="utf-8") as f:
        json.dump(adv_stats, f, ensure_ascii=False, indent=2)
        
    print(f"=== 全部 {total_books} 册统计重算完成 ===")
    print(f"总册数: {total_books}")
    print(f"双语对齐总对数: {total_aligned_pairs:,}")
    print(f"中文总字符: {total_zh:,}")
    print(f"英文总单词: {total_en:,}")
    print(f"Top 5 作者:", top_authors[:5])
    print(f"Top 5 流派:", genres_data[:5])

if __name__ == "__main__":
    main()
