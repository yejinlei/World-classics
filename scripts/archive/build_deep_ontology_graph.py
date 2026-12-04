# scripts/build_deep_ontology_graph.py
import os
import json
import re

base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
data_dir = os.path.join(base_dir, "data")

with open(os.path.join(data_dir, "books_web.json"), 'r', encoding='utf-8') as f:
    web_data = json.load(f)

books = web_data["books"]
print(f"[Deep Ontology] Deeply constructing 4x7xN Knowledge Graph for all {len(books)} classics...")

def sanitize_entity_id(text):
    return re.sub(r'[^\w]', '_', text)

# 1. Literary Movements & Genres Definition
GENRES = {
    "GENRE_REALISM": {
        "id": "GENRE_REALISM",
        "name_zh": "现实主义",
        "name_en": "Realism",
        "description": "客观、细腻地观照社会阶层、人情世故与时代历史变迁，代表文学的现实批判锋芒。"
    },
    "GENRE_CRITICAL_REALISM": {
        "id": "GENRE_CRITICAL_REALISM",
        "name_zh": "批判现实主义",
        "name_en": "Critical Realism",
        "description": "深刻解剖资本主义金钱关系、官僚腐败与阶级压迫，以巴尔扎克、狄更斯、托尔斯泰为典范。"
    },
    "GENRE_ROMANTICISM": {
        "id": "GENRE_ROMANTICISM",
        "name_zh": "浪漫主义",
        "name_en": "Romanticism",
        "description": "高扬个性解放、激情想象、崇高自然与理想追求，雨果、歌德、雪莱为代表。"
    },
    "GENRE_MODERNISM": {
        "id": "GENRE_MODERNISM",
        "name_zh": "现代主义",
        "name_en": "Modernism",
        "description": "颠覆传统线性时空叙事，探索意识流、荒诞、内省心理与主观体验，卡夫卡、伍尔夫为代表。"
    },
    "GENRE_NATURALISM": {
        "id": "GENRE_NATURALISM",
        "name_zh": "自然主义",
        "name_en": "Naturalism",
        "description": "深受生物进化论与环境决定论影响，刻画人性的原始野性冲动与严酷生存斗争，杰克·伦敦、左拉为代表。"
    },
    "GENRE_EXISTENTIALISM": {
        "id": "GENRE_EXISTENTIALISM",
        "name_zh": "存在主义文学",
        "name_en": "Existentialist Literature",
        "description": "追问人生的存在先于本质、荒诞处境中的自由选择与个体责任，加缪、萨特为代表。"
    },
    "GENRE_GOTHIC": {
        "id": "GENRE_GOTHIC",
        "name_zh": "哥特与心理悬疑",
        "name_en": "Gothic & Psychological Thriller",
        "description": "融合阴郁古堡、超自然氛围、潜意识梦魇与理性侦破，玛丽·雪莱、爱伦·坡、柯南·道尔为代表。"
    },
    "GENRE_ADVENTURE": {
        "id": "GENRE_ADVENTURE",
        "name_zh": "探险与荒野传奇",
        "name_en": "Adventure & Wilderness Travel",
        "description": "跨越大洋、极地与未知大陆的地理考察与荒岛求生，笛福、凡尔纳、斯蒂文森为代表。"
    },
    "GENRE_PHILOSOPHY_ENLIGHTENMENT": {
        "id": "GENRE_PHILOSOPHY_ENLIGHTENMENT",
        "name_zh": "启蒙哲学与思想经典",
        "name_en": "Enlightenment & Social Thought",
        "description": "启蒙理性的光辉，探讨社会契约、自由平等、科技文明与伦理道德秩序。"
    }
}

# 2. Philosophical & Literary Themes
THEMES = {
    "THEME_EXISTENTIAL_CRISIS": {
        "id": "THEME_EXISTENTIAL_CRISIS",
        "name_zh": "荒诞与存在之思",
        "name_en": "Absurdity & Existential Reflection",
        "axiom": "人类在冷漠宇宙中对意义的徒劳追寻与绝境坚守"
    },
    "THEME_MONEY_CORRUPTION": {
        "id": "THEME_MONEY_CORRUPTION",
        "name_zh": "金钱至上与人性异化",
        "name_en": "Mammonism & Alienation of Human Nature",
        "axiom": "资本金钱异化一切亲情、伦理与理想的社会悲剧"
    },
    "THEME_FEMALE_AWAKENING": {
        "id": "THEME_FEMALE_AWAKENING",
        "name_zh": "女性觉醒与尊严反叛",
        "name_en": "Female Awakening & Rebellion",
        "axiom": "女性在男权与门第秩序重压下的自我意识抗争与精神成长"
    },
    "THEME_WILDERNESS_INSTINCT": {
        "id": "THEME_WILDERNESS_INSTINCT",
        "name_zh": "原始野性与生存意志",
        "name_en": "Primordial Instinct & Will to Survive",
        "axiom": "文明外衣剥离后生命最本真的野性复苏与适者生存"
    },
    "THEME_SIN_REDEMPTION": {
        "id": "THEME_SIN_REDEMPTION",
        "name_zh": "罪恶沉沦与灵魂救赎",
        "name_en": "Guilt, Sin & Spiritual Redemption",
        "axiom": "经由苦难试炼、良知谴责而重获新生的精神圣途"
    },
    "THEME_CLASS_LOVE": {
        "id": "THEME_CLASS_LOVE",
        "name_zh": "纯真爱情与阶级门第之堑",
        "name_en": "True Love vs. Class Divide",
        "axiom": "灵魂之契合遭受社会等级、世俗偏见与财产屏障的严酷考验"
    },
    "THEME_ILLUSION_DISILLUSION": {
        "id": "THEME_ILLUSION_DISILLUSION",
        "name_zh": "金色幻梦与时代幻灭",
        "name_en": "Golden Illusions & Disillusionment",
        "axiom": "理想主义青年在工业商业社会的狂热逐梦与凄凉破灭"
    },
    "THEME_REASON_SCIENCE": {
        "id": "THEME_REASON_SCIENCE",
        "name_zh": "理性求索与科技双刃剑",
        "name_en": "Rational Inquiry & Dual Edge of Science",
        "axiom": "科技探险对未知边界的征服，以及对僭越自然法则的深刻警惕"
    }
}

# 3. Bakhtin Chronotopes (时空体)
CHRONOTOPES = {
    "CHRONO_VICTORIAN_LONDON": {
        "id": "CHRONO_VICTORIAN_LONDON",
        "name_zh": "19世纪维多利亚英格兰（雾都与乡村庄园）",
        "name_en": "Victorian England (Foggy London & Country Estates)"
    },
    "CHRONO_PARIS_PROVINCE": {
        "id": "CHRONO_PARIS_PROVINCE",
        "name_zh": "19世纪拿破仑后法国（巴黎名利场与外省幽闭）",
        "name_en": "19th-Century France (Parisian Vanity Fair & Provinces)"
    },
    "CHRONO_TSARIST_RUSSIA": {
        "id": "CHRONO_TSARIST_RUSSIA",
        "name_zh": "19世纪沙皇俄国（圣彼得堡阁楼与广袤雪原庄园）",
        "name_en": "Imperial Russia (St. Petersburg Garrets & Snowy Steppes)"
    },
    "CHRONO_JAZZ_AGE_AMERICA": {
        "id": "CHRONO_JAZZ_AGE_AMERICA",
        "name_zh": "1920年代爵士时代美利坚（曼哈顿与长岛金色海岸）",
        "name_en": "1920s Jazz Age America (Manhattan & Long Island Coast)"
    },
    "CHRONO_ARCTIC_WILDERNESS": {
        "id": "CHRONO_ARCTIC_WILDERNESS",
        "name_zh": "北极圈与阿拉斯加淘金荒野（雪原孤寂与极昼极夜）",
        "name_en": "Arctic & Klondike Gold Rush Frontier"
    },
    "CHRONO_OCEAN_ISLAND": {
        "id": "CHRONO_OCEAN_ISLAND",
        "name_zh": "浩瀚大洋与南海孤岛（航海风暴与原始未开之境）",
        "name_en": "Vast Oceans & Uncharted Pacific Islands"
    },
    "CHRONO_CENTRAL_EUROPE": {
        "id": "CHRONO_CENTRAL_EUROPE",
        "name_zh": "世纪之交中欧都城（布拉格与维也纳的幽闭官僚迷宫）",
        "name_en": "Turn-of-Century Central Europe (Prague & Vienna Maze)"
    },
    "CHRONO_GLOBAL_ENLIGHTENMENT": {
        "id": "CHRONO_GLOBAL_ENLIGHTENMENT",
        "name_zh": "18世纪欧洲启蒙运动与大西洋思想走廊",
        "name_en": "18th-Century Enlightenment & Atlantic Republic of Letters"
    }
}

# 4. Literary Influence Chains (文学谱系影响网络)
INFLUENCES = [
    ("莎士比亚", "雨果", "莎士比亚式的宏大崇高与悲喜交融启发了浪漫主义戏剧革命"),
    ("莎士比亚", "麦尔维尔", "《哈姆雷特》式的深刻独白直接孕育了《白鲸》中亚哈船长的崇高悲剧意识"),
    ("笛福", "斯威夫特", "《鲁滨逊漂流记》奠定纪实冒险传统，直接引发斯威夫特《格列佛游记》的讽刺对立"),
    ("笛福", "凡尔纳", "荒岛生存与地理求索范式启发凡尔纳《神秘岛》与现代科幻冒险"),
    ("巴尔扎克", "左拉", "《人间喜剧》全景式社会历史记录催生了左拉的《卢贡-马卡尔家族》自然主义巨著"),
    ("巴尔扎克", "福楼拜", "对世态炎凉的冷峻解剖直接启发福楼拜开创客观精确的现代小说范式"),
    ("陀思妥耶夫斯基", "卡夫卡", "地下室人式的无休止自我剖析与生存焦虑开启现代主义荒诞内省"),
    ("陀思妥耶夫斯基", "加缪", "对虚无主义与存在审判的追问成为存在主义哲理小说《局外人》《堕落》的先驱"),
    ("简·奥斯汀", "夏洛蒂·勃朗特", "女性自我观察与婚恋社会学描写启发了《简·爱》更为炽烈的平等宣言"),
    ("狄更斯", "毛姆", "对伦敦底层市民百态与命运波折的关注深刻浸润毛姆早期的写实传统"),
    ("爱伦·坡", "阿瑟·柯南·道尔", "坡所创造的杜宾侦探演绎推理法直接奠定福尔摩斯侦探小说的叙事基石"),
    ("爱伦·坡", "凡尔纳", "奇幻严密的科学假说与怪诞美学促成科幻文学的开端")
]

def infer_book_ontology_attributes(book):
    title = book["title_zh"]
    author = book["author_zh"] or ""
    cat = book["category"]
    
    assigned_genre = "GENRE_REALISM"
    assigned_themes = ["THEME_ILLUSION_DISILLUSION"]
    assigned_chrono = "CHRONO_VICTORIAN_LONDON"
    
    if cat == "社会文化经典":
        assigned_genre = "GENRE_PHILOSOPHY_ENLIGHTENMENT"
        assigned_themes = ["THEME_REASON_SCIENCE"]
        assigned_chrono = "CHRONO_GLOBAL_ENLIGHTENMENT"
    elif cat == "悬疑冒险经典":
        if any(kw in title for kw in ["福尔摩斯", "探案", "神探", "侦探", "凶杀"]):
            assigned_genre = "GENRE_GOTHIC"
            assigned_themes = ["THEME_REASON_SCIENCE"]
            assigned_chrono = "CHRONO_VICTORIAN_LONDON"
        elif any(kw in title for kw in ["环游", "金银岛", "白鲸", "鲁滨逊", "航海", "历险", "孤岛"]):
            assigned_genre = "GENRE_ADVENTURE"
            assigned_themes = ["THEME_WILDERNESS_INSTINCT", "THEME_REASON_SCIENCE"]
            assigned_chrono = "CHRONO_OCEAN_ISLAND"
        else:
            assigned_genre = "GENRE_ADVENTURE"
            assigned_themes = ["THEME_WILDERNESS_INSTINCT"]
            assigned_chrono = "CHRONO_OCEAN_ISLAND"
    elif cat == "情感故事经典":
        assigned_genre = "GENRE_REALISM"
        assigned_themes = ["THEME_CLASS_LOVE", "THEME_FEMALE_AWAKENING"]
        assigned_chrono = "CHRONO_VICTORIAN_LONDON"
    
    if any(k in author for k in ["加缪", "卡夫卡"]):
        assigned_genre = "GENRE_EXISTENTIALISM"
        assigned_themes = ["THEME_EXISTENTIAL_CRISIS"]
        assigned_chrono = "CHRONO_CENTRAL_EUROPE"
    elif any(k in author for k in ["伍尔夫", "海明威", "菲茨杰拉德", "毛姆", "麦卡勒斯"]):
        assigned_genre = "GENRE_MODERNISM"
        assigned_themes = ["THEME_ILLUSION_DISILLUSION"]
        if "菲茨杰拉德" in author:
            assigned_chrono = "CHRONO_JAZZ_AGE_AMERICA"
        elif "海明威" in author:
            assigned_themes = ["THEME_WILDERNESS_INSTINCT"]
            assigned_chrono = "CHRONO_OCEAN_ISLAND"
        elif "毛姆" in author:
            assigned_chrono = "CHRONO_VICTORIAN_LONDON"
    elif any(k in author for k in ["杰克·伦敦"]):
        assigned_genre = "GENRE_NATURALISM"
        assigned_themes = ["THEME_WILDERNESS_INSTINCT"]
        assigned_chrono = "CHRONO_ARCTIC_WILDERNESS"
    elif any(k in author for k in ["巴尔扎克", "司汤达", "莫泊桑", "福楼拜", "雨果", "大仲马"]):
        assigned_genre = "GENRE_CRITICAL_REALISM" if "雨果" not in author else "GENRE_ROMANTICISM"
        assigned_themes = ["THEME_MONEY_CORRUPTION", "THEME_SIN_REDEMPTION"]
        assigned_chrono = "CHRONO_PARIS_PROVINCE"
    elif any(k in author for k in ["托尔斯泰", "陀思妥耶夫斯基", "契诃夫", "屠格涅夫", "果戈理"]):
        assigned_genre = "GENRE_CRITICAL_REALISM"
        assigned_themes = ["THEME_SIN_REDEMPTION", "THEME_MONEY_CORRUPTION"]
        assigned_chrono = "CHRONO_TSARIST_RUSSIA"
    elif any(k in author for k in ["狄更斯", "夏洛蒂·勃朗特", "艾米莉·勃朗特", "奥斯汀", "盖斯凯尔"]):
        assigned_genre = "GENRE_REALISM"
        assigned_themes = ["THEME_CLASS_LOVE", "THEME_FEMALE_AWAKENING"]
        assigned_chrono = "CHRONO_VICTORIAN_LONDON"
    elif any(k in author for k in ["笛福", "斯威夫特"]):
        assigned_genre = "GENRE_ADVENTURE"
        assigned_themes = ["THEME_WILDERNESS_INSTINCT", "THEME_REASON_SCIENCE"]
        assigned_chrono = "CHRONO_OCEAN_ISLAND"

    return assigned_genre, assigned_themes, assigned_chrono

nodes = []
edges = []
node_ids = set()

def add_node(n_id, label, category, symbol_size=20, extra=None):
    if n_id not in node_ids:
        node_ids.add(n_id)
        node_obj = {
            "id": n_id,
            "name": label,
            "category": category,
            "symbolSize": symbol_size
        }
        if extra:
            node_obj.update(extra)
        nodes.append(node_obj)

def add_edge(source, target, relation, label=""):
    edges.append({
        "source": source,
        "target": target,
        "relation": relation,
        "label": label or relation
    })

for g_id, g in GENRES.items():
    add_node(g_id, g["name_zh"], "文学流派", symbol_size=42, extra={
        "name_en": g["name_en"],
        "desc": g["description"]
    })

for t_id, t in THEMES.items():
    add_node(t_id, t["name_zh"], "核心主题", symbol_size=38, extra={
        "name_en": t["name_en"],
        "desc": t["axiom"]
    })

for c_id, c in CHRONOTOPES.items():
    add_node(c_id, c["name_zh"], "文学时空体", symbol_size=35, extra={
        "name_en": c["name_en"]
    })

authors_map = {}

for b in books:
    b_id = b["id"]
    author_name = b["author_zh"] or "经典大师"
    
    add_node(b_id, b["title_zh"], "经典著作", symbol_size=24, extra={
        "title_en": b["title_en"] or b["title_zh"],
        "author": author_name,
        "category_name": b["category"]
    })
    
    clean_a = sanitize_entity_id(author_name)
    a_id = f"AUTHOR_{clean_a}"
    if a_id not in authors_map:
        authors_map[a_id] = author_name
        add_node(a_id, author_name, "创作者", symbol_size=32)
        
    add_edge(a_id, b_id, "created", "创作作品")
    
    g_id, t_ids, c_id = infer_book_ontology_attributes(b)
    
    add_edge(b_id, g_id, "belongsToGenre", "归属流派")
    add_edge(b_id, c_id, "situatedInChronotope", "植根时空体")
    for t_id in t_ids:
        add_edge(b_id, t_id, "embodiesTheme", "昭示主题")

for src_author, tgt_author, reason in INFLUENCES:
    clean_src = sanitize_entity_id(src_author)
    clean_tgt = sanitize_entity_id(tgt_author)
    src_id = f"AUTHOR_{clean_src}"
    tgt_id = f"AUTHOR_{clean_tgt}"
    if src_id in node_ids and tgt_id in node_ids:
        add_edge(src_id, tgt_id, "influences", "深刻影响")

print(f"Graph Construction Complete:")
print(f"  • Total Entities (Nodes): {len(nodes)}")
print(f"  • Total Semantic Relations (Edges): {len(edges)}")

graph_payload = {
    "metadata": {
        "title": "World Classics 4x7xN Knowledge Graph",
        "total_works": len(books),
        "total_nodes": len(nodes),
        "total_edges": len(edges),
        "categories": [
            {"name": "经典著作", "itemStyle": {"color": "#3b82f6"}},
            {"name": "创作者", "itemStyle": {"color": "#10b981"}},
            {"name": "文学流派", "itemStyle": {"color": "#f59e0b"}},
            {"name": "核心主题", "itemStyle": {"color": "#ec4899"}},
            {"name": "文学时空体", "itemStyle": {"color": "#8b5cf6"}}
        ]
    },
    "nodes": nodes,
    "edges": edges
}

with open(os.path.join(data_dir, "graph_data.json"), 'w', encoding='utf-8') as f:
    json.dump(graph_payload, f, ensure_ascii=False, indent=2)

print("Saved data/graph_data.json successfully!")

ttl_lines = [
    "@prefix : <https://yejinlei.github.io/World-classics/ontology#> .",
    "@prefix wco: <https://yejinlei.github.io/World-classics/ontology/4x7xN#> .",
    "@prefix owl: <http://www.w3.org/2002/07/owl#> .",
    "@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .",
    "@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .",
    "@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .",
    "",
    "### --- WORLD CLASSICS 4x7xN ONTOLOGICAL KNOWLEDGE BASE --- ###",
    ""
]

for g_id, g in GENRES.items():
    ttl_lines.append(f":{g_id} rdf:type wco:LiteraryGenre ;")
    ttl_lines.append(f'  rdfs:label "{g["name_zh"]}"@zh , "{g["name_en"]}"@en ;')
    ttl_lines.append(f'  rdfs:comment "{g["description"]}"@zh .')
    ttl_lines.append("")

for t_id, t in THEMES.items():
    ttl_lines.append(f":{t_id} rdf:type wco:PhilosophicalTheme ;")
    ttl_lines.append(f'  rdfs:label "{t["name_zh"]}"@zh , "{t["name_en"]}"@en ;')
    ttl_lines.append(f'  wco:axiomStatement "{t["axiom"]}"@zh .')
    ttl_lines.append("")

for c_id, c in CHRONOTOPES.items():
    ttl_lines.append(f":{c_id} rdf:type wco:Chronotope ;")
    ttl_lines.append(f'  rdfs:label "{c["name_zh"]}"@zh , "{c["name_en"]}"@en .')
    ttl_lines.append("")

for a_id, a_name in authors_map.items():
    ttl_lines.append(f":{a_id} rdf:type wco:Author ;")
    ttl_lines.append(f'  rdfs:label "{a_name}"@zh .')
    ttl_lines.append("")

for b in books:
    b_id = b["id"]
    author_name = b["author_zh"] or "经典大师"
    clean_a = sanitize_entity_id(author_name)
    a_id = f"AUTHOR_{clean_a}"
    g_id, t_ids, c_id = infer_book_ontology_attributes(b)
    
    ttl_lines.append(f":{b_id} rdf:type wco:Work ;")
    ttl_lines.append(f'  rdfs:label "{b["title_zh"]}"@zh ;')
    if b["title_en"]:
        ttl_lines.append(f'  wco:titleEn "{b["title_en"]}"@en ;')
    ttl_lines.append(f'  wco:category "{b["category"]}"@zh ;')
    ttl_lines.append(f'  wco:createdBy :{a_id} ;')
    ttl_lines.append(f'  wco:belongsToGenre :{g_id} ;')
    ttl_lines.append(f'  wco:situatedInChronotope :{c_id} ;')
    for t_id in t_ids:
        ttl_lines.append(f'  wco:embodiesTheme :{t_id} ;')
    ttl_lines[-1] = ttl_lines[-1][:-2] + " ."
    ttl_lines.append("")

with open(os.path.join(data_dir, "world_classics_graph.ttl"), 'w', encoding='utf-8') as f:
    f.write("\n".join(ttl_lines))

print("Saved data/world_classics_graph.ttl successfully!")
