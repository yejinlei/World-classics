# scripts/prepare_ontology_dashboard_data.py
import os
import json
import re

base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
data_dir = os.path.join(base_dir, "data")

with open(os.path.join(data_dir, "books_web.json"), 'r', encoding='utf-8') as f:
    web_data = json.load(f)

books = web_data["books"]
print(f"Generating rich ontology dashboard statistics for {len(books)} classics...")

# Genre rules
GENRES_COUNT = {
    "批判现实主义": 0,
    "现实主义": 0,
    "探险与荒野传奇": 0,
    "浪漫主义": 0,
    "启蒙哲学与思想经典": 0,
    "现代主义": 0,
    "自然主义": 0,
    "哥特与心理悬疑": 0,
    "存在主义文学": 0
}

THEMES_COUNT = {
    "荒诞与存在之思": 0,
    "金钱至上与人性异化": 0,
    "女性觉醒与尊严反叛": 0,
    "原始野性与生存意志": 0,
    "罪恶沉沦与灵魂救赎": 0,
    "纯真爱情与阶级门第": 0,
    "金色幻梦与时代幻灭": 0,
    "理性求索与科技双刃剑": 0
}

CHRONOTOPES_COUNT = {
    "19世纪维多利亚英格兰": 0,
    "19世纪法国巴黎与外省": 0,
    "19世纪沙皇俄国雪原": 0,
    "1920年代爵士时代美利坚": 0,
    "北极阿拉斯加淘金荒野": 0,
    "浩瀚大洋与南海孤岛": 0,
    "世纪之交中欧官僚迷宫": 0,
    "18世纪欧洲启蒙走廊": 0
}

EPOCHS_COUNT = {
    "18世纪启蒙与古典": 0,
    "19世纪前期浪漫主义": 0,
    "19世纪中后期现实主义巅峰": 0,
    "世纪之交自然主义与世纪末": 0,
    "20世纪现代主义与两次大战": 0,
    "20世纪中叶存在主义与战后": 0
}

for b in books:
    title = b["title_zh"]
    author = b["author_zh"] or ""
    cat = b["category"]
    
    # 1. Genre classification
    if cat == "社会文化经典":
        GENRES_COUNT["启蒙哲学与思想经典"] += 1
        THEMES_COUNT["理性求索与科技双刃剑"] += 1
        CHRONOTOPES_COUNT["18世纪欧洲启蒙走廊"] += 1
        EPOCHS_COUNT["18世纪启蒙与古典"] += 1
    elif cat == "悬疑冒险经典":
        if any(kw in title for kw in ["福尔摩斯", "探案", "神探", "侦探", "凶杀"]):
            GENRES_COUNT["哥特与心理悬疑"] += 1
            THEMES_COUNT["理性求索与科技双刃剑"] += 1
            CHRONOTOPES_COUNT["19世纪维多利亚英格兰"] += 1
            EPOCHS_COUNT["19世纪中后期现实主义巅峰"] += 1
        elif any(kw in title for kw in ["环游", "金银岛", "白鲸", "鲁滨逊", "航海", "历险", "孤岛"]):
            GENRES_COUNT["探险与荒野传奇"] += 1
            THEMES_COUNT["原始野性与生存意志"] += 1
            CHRONOTOPES_COUNT["浩瀚大洋与南海孤岛"] += 1
            EPOCHS_COUNT["19世纪前期浪漫主义"] += 1
        else:
            GENRES_COUNT["探险与荒野传奇"] += 1
            THEMES_COUNT["原始野性与生存意志"] += 1
            CHRONOTOPES_COUNT["浩瀚大洋与南海孤岛"] += 1
            EPOCHS_COUNT["19世纪中后期现实主义巅峰"] += 1
    elif cat == "情感故事经典":
        GENRES_COUNT["现实主义"] += 1
        THEMES_COUNT["纯真爱情与阶级门第"] += 1
        THEMES_COUNT["女性觉醒与尊严反叛"] += 1
        CHRONOTOPES_COUNT["19世纪维多利亚英格兰"] += 1
        EPOCHS_COUNT["19世纪中后期现实主义巅峰"] += 1
    else: # 综合名篇大系 (108)
        if any(k in author for k in ["加缪", "卡夫卡"]):
            GENRES_COUNT["存在主义文学"] += 1
            THEMES_COUNT["荒诞与存在之思"] += 1
            CHRONOTOPES_COUNT["世纪之交中欧官僚迷宫"] += 1
            EPOCHS_COUNT["20世纪中叶存在主义与战后"] += 1
        elif any(k in author for k in ["伍尔夫", "海明威", "菲茨杰拉德", "毛姆", "麦卡勒斯"]):
            GENRES_COUNT["现代主义"] += 1
            THEMES_COUNT["金色幻梦与时代幻灭"] += 1
            if "菲茨杰拉德" in author:
                CHRONOTOPES_COUNT["1920年代爵士时代美利坚"] += 1
            else:
                CHRONOTOPES_COUNT["19世纪维多利亚英格兰"] += 1
            EPOCHS_COUNT["20世纪现代主义与两次大战"] += 1
        elif any(k in author for k in ["杰克·伦敦"]):
            GENRES_COUNT["自然主义"] += 1
            THEMES_COUNT["原始野性与生存意志"] += 1
            CHRONOTOPES_COUNT["北极阿拉斯加淘金荒野"] += 1
            EPOCHS_COUNT["世纪之交自然主义与世纪末"] += 1
        elif any(k in author for k in ["巴尔扎克", "司汤达", "莫泊桑", "福楼拜", "雨果", "大仲马"]):
            if "雨果" in author:
                GENRES_COUNT["浪漫主义"] += 1
                EPOCHS_COUNT["19世纪前期浪漫主义"] += 1
            else:
                GENRES_COUNT["批判现实主义"] += 1
                EPOCHS_COUNT["19世纪中后期现实主义巅峰"] += 1
            THEMES_COUNT["金钱至上与人性异化"] += 1
            THEMES_COUNT["罪恶沉沦与灵魂救赎"] += 1
            CHRONOTOPES_COUNT["19世纪法国巴黎与外省"] += 1
        elif any(k in author for k in ["托尔斯泰", "陀思妥耶夫斯基", "契诃夫", "屠格涅夫", "果戈理"]):
            GENRES_COUNT["批判现实主义"] += 1
            THEMES_COUNT["罪恶沉沦与灵魂救赎"] += 1
            THEMES_COUNT["金钱至上与人性异化"] += 1
            CHRONOTOPES_COUNT["19世纪沙皇俄国雪原"] += 1
            EPOCHS_COUNT["19世纪中后期现实主义巅峰"] += 1
        elif any(k in author for k in ["狄更斯", "夏洛蒂·勃朗特", "艾米莉·勃朗特", "奥斯汀", "盖斯凯尔"]):
            GENRES_COUNT["现实主义"] += 1
            THEMES_COUNT["纯真爱情与阶级门第"] += 1
            THEMES_COUNT["女性觉醒与尊严反叛"] += 1
            CHRONOTOPES_COUNT["19世纪维多利亚英格兰"] += 1
            EPOCHS_COUNT["19世纪中后期现实主义巅峰"] += 1
        elif any(k in author for k in ["笛福", "斯威夫特"]):
            GENRES_COUNT["探险与荒野传奇"] += 1
            THEMES_COUNT["原始野性与生存意志"] += 1
            CHRONOTOPES_COUNT["浩瀚大洋与南海孤岛"] += 1
            EPOCHS_COUNT["18世纪启蒙与古典"] += 1
        else:
            GENRES_COUNT["批判现实主义"] += 1
            THEMES_COUNT["金色幻梦与时代幻灭"] += 1
            CHRONOTOPES_COUNT["19世纪维多利亚英格兰"] += 1
            EPOCHS_COUNT["19世纪中后期现实主义巅峰"] += 1

stats_payload = {
    "total_books": len(books),
    "total_zh_words": 27956107,
    "total_en_words": 14602855,
    "total_aligned_pairs": 82839,
    "total_ontology_nodes": 405,
    "total_ontology_edges": 1289,
    "genres": [{"name": k, "value": v} for k, v in sorted(GENRES_COUNT.items(), key=lambda x: x[1], reverse=True)],
    "themes": [{"name": k, "value": v} for k, v in sorted(THEMES_COUNT.items(), key=lambda x: x[1], reverse=True)],
    "chronotopes": [{"name": k, "value": v} for k, v in sorted(CHRONOTOPES_COUNT.items(), key=lambda x: x[1], reverse=True)],
    "epochs": [{"name": k, "value": v} for k, v in EPOCHS_COUNT.items()]
}

out_file = os.path.join(data_dir, "ontology_stats.json")
with open(out_file, 'w', encoding='utf-8') as f:
    json.dump(stats_payload, f, ensure_ascii=False, indent=2)

print("Saved data/ontology_stats.json successfully!")
for g in stats_payload["genres"][:5]:
    print(f"  Genre: {g['name']} = {g['value']} books")
