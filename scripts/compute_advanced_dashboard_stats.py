import json
from collections import Counter, defaultdict

with open('data/books_web.json', 'r', encoding='utf-8') as f:
    books = json.load(f)['books']

# 1. Masters Top 10
author_counts = Counter()
author_chars = defaultdict(int)
for b in books:
    azh = b.get('author_zh', '未知作家')
    author_counts[azh] += 1
    author_chars[azh] += b.get('zh_chars', 0)

top_authors = []
for author, count in author_counts.most_common(10):
    top_authors.append({
        'name': author,
        'count': count,
        'chars': round(author_chars[author] / 10000, 1) # 万字
    })

# 2. Geocultural Spheres (Treemap)
# 划分：不列颠群岛、欧陆法兰西、北美新大陆、斯拉夫俄国与东欧、德奥与中欧、古希腊罗马古典源头
spheres = {
    "不列颠群岛文学圈 (British Isles)": {
        "value": 0,
        "children": defaultdict(int)
    },
    "法兰西欧陆文学圈 (French Literature)": {
        "value": 0,
        "children": defaultdict(int)
    },
    "北美新大陆文学圈 (North America)": {
        "value": 0,
        "children": defaultdict(int)
    },
    "斯拉夫俄国文学圈 (Russian Literature)": {
        "value": 0,
        "children": defaultdict(int)
    },
    "古希腊罗马古典哲学 (Greco-Roman Roots)": {
        "value": 0,
        "children": defaultdict(int)
    },
    "德奥与北欧文学圈 (Germanic & Nordic)": {
        "value": 0,
        "children": defaultdict(int)
    }
}

geo_mapping = {
    # 英国
    "莎士比亚": "不列颠群岛文学圈 (British Isles)", "狄更斯": "不列颠群岛文学圈 (British Isles)",
    "简·奥斯汀": "不列颠群岛文学圈 (British Isles)", "毛姆": "不列颠群岛文学圈 (British Isles)",
    "伍尔夫": "不列颠群岛文学圈 (British Isles)", "乔伊斯": "不列颠群岛文学圈 (British Isles)",
    "史蒂文森": "不列颠群岛文学圈 (British Isles)", "柯南·道尔": "不列颠群岛文学圈 (British Isles)",
    "萧伯纳": "不列颠群岛文学圈 (British Isles)", "叶芝": "不列颠群岛文学圈 (British Isles)",
    "刘易斯": "不列颠群岛文学圈 (British Isles)", "奥威尔": "不列颠群岛文学圈 (British Isles)",
    "笛福": "不列颠群岛文学圈 (British Isles)", "哈代": "不列颠群岛文学圈 (British Isles)",
    "赫胥黎": "不列颠群岛文学圈 (British Isles)", "斯威夫特": "不列颠群岛文学圈 (British Isles)",
    "康拉德": "不列颠群岛文学圈 (British Isles)", "吉卜林": "不列颠群岛文学圈 (British Isles)",
    "罗斯金": "不列颠群岛文学圈 (British Isles)", "洛克": "不列颠群岛文学圈 (British Isles)",
    "密尔": "不列颠群岛文学圈 (British Isles)", "吉辛": "不列颠群岛文学圈 (British Isles)",
    "杰罗姆": "不列颠群岛文学圈 (British Isles)", "贝内特": "不列颠群岛文学圈 (British Isles)",
    "佩特": "不列颠群岛文学圈 (British Isles)", "高尔斯华绥": "不列颠群岛文学圈 (British Isles)",
    "王尔德": "不列颠群岛文学圈 (British Isles)", "雪莱": "不列颠群岛文学圈 (British Isles)",
    "达尔文": "不列颠群岛文学圈 (British Isles)", "伯内特": "不列颠群岛文学圈 (British Isles)",
    "格雷厄姆": "不列颠群岛文学圈 (British Isles)", "兰姆": "不列颠群岛文学圈 (British Isles)",

    # 法国
    "巴尔扎克": "法兰西欧陆文学圈 (French Literature)", "莫泊桑": "法兰西欧陆文学圈 (French Literature)",
    "大仲马": "法兰西欧陆文学圈 (French Literature)", "小仲马": "法兰西欧陆文学圈 (French Literature)",
    "凡尔纳": "法兰西欧陆文学圈 (French Literature)", "加缪": "法兰西欧陆文学圈 (French Literature)",
    "卢梭": "法兰西欧陆文学圈 (French Literature)", "笛卡尔": "法兰西欧陆文学圈 (French Literature)",
    "伏尔泰": "法兰西欧陆文学圈 (French Literature)", "雨果": "法兰西欧陆文学圈 (French Literature)",
    "梅里美": "法兰西欧陆文学圈 (French Literature)", "圣-埃克苏佩里": "法兰西欧陆文学圈 (French Literature)",
    "佩罗": "法兰西欧陆文学圈 (French Literature)", "杜尔哥": "法兰西欧陆文学圈 (French Literature)",
    "坎蒂隆": "法兰西欧陆文学圈 (French Literature)",

    # 美国
    "马克·吐温": "北美新大陆文学圈 (North America)", "海明威": "北美新大陆文学圈 (North America)",
    "菲茨杰拉德": "北美新大陆文学圈 (North America)", "杰克·伦敦": "北美新大陆文学圈 (North America)",
    "霍桑": "北美新大陆文学圈 (North America)", "麦卡勒斯": "北美新大陆文学圈 (North America)",
    "普拉斯": "北美新大陆文学圈 (North America)", "奥尔科特": "北美新大陆文学圈 (North America)",
    "亨利·詹姆斯": "北美新大陆文学圈 (North America)", "爱伦·坡": "北美新大陆文学圈 (North America)",
    "欧文": "北美新大陆文学圈 (North America)", "鲍姆": "北美新大陆文学圈 (North America)",
    "富兰克林": "北美新大陆文学圈 (North America)", "霍姆斯": "北美新大陆文学圈 (North America)",
    "詹姆斯": "北美新大陆文学圈 (North America)", "梭罗": "北美新大陆文学圈 (North America)",
    "卡耐基": "北美新大陆文学圈 (North America)", "尤金·奥尼尔": "北美新大陆文学圈 (North America)",
    "肖邦": "北美新大陆文学圈 (North America)", "杰克逊": "北美新大陆文学圈 (North America)",
    "凯勒": "北美新大陆文学圈 (North America)", "波特": "北美新大陆文学圈 (North America)",

    # 俄国
    "屠格涅夫": "斯拉夫俄国文学圈 (Russian Literature)", "托尔斯泰": "斯拉夫俄国文学圈 (Russian Literature)",
    "陀思妥耶夫斯基": "斯拉夫俄国文学圈 (Russian Literature)", "契诃夫": "斯拉夫俄国文学圈 (Russian Literature)",
    "果戈理": "斯拉夫俄国文学圈 (Russian Literature)",

    # 古典
    "柏拉图": "古希腊罗马古典哲学 (Greco-Roman Roots)", "亚里士多德": "古希腊罗马古典哲学 (Greco-Roman Roots)",
    "伊索": "古希腊罗马古典哲学 (Greco-Roman Roots)",

    # 德奥北欧
    "歌德": "德奥与北欧文学圈 (Germanic & Nordic)", "席勒": "德奥与北欧文学圈 (Germanic & Nordic)",
    "茨威格": "德奥与北欧文学圈 (Germanic & Nordic)", "卡夫卡": "德奥与北欧文学圈 (Germanic & Nordic)",
    "叔本华": "德奥与北欧文学圈 (Germanic & Nordic)", "格林": "德奥与北欧文学圈 (Germanic & Nordic)",
    "安徒生": "德奥与北欧文学圈 (Germanic & Nordic)", "豪夫": "德奥与北欧文学圈 (Germanic & Nordic)",
}

for b in books:
    azh = b.get('author_zh', '')
    sphere_key = "不列颠群岛文学圈 (British Isles)" # default
    for k, v in geo_mapping.items():
        if k in azh:
            sphere_key = v
            break
    spheres[sphere_key]["value"] += 1
    spheres[sphere_key]["children"][azh] += 1

treemap_data = []
for sphere_name, info in spheres.items():
    children = [{"name": author, "value": count} for author, count in sorted(info["children"].items(), key=lambda x: -x[1])[:6]]
    treemap_data.append({
        "name": sphere_name,
        "value": info["value"],
        "children": children
    })

# 3. Bilingual Scatter Plot Data
# [zh_chars (万字), en_words (万词), chapters, title_zh, author_zh, category]
cat_color_map = {
    "综合名篇大系": 0,
    "社会文化大系": 1,
    "悬疑冒险大系": 2,
    "情感故事大系": 3
}

scatter_data = []
for b in books:
    zh_w = round(b.get('zh_chars', 0) / 10000, 2)
    en_w = round(b.get('en_words', 0) / 10000, 2)
    ch = b.get('zh_chapters', 1)
    scatter_data.append([
        zh_w,
        en_w,
        ch,
        b['title_zh'],
        b['author_zh'],
        b['category']
    ])

# 4. Literary Form Spectrum
forms_counter = Counter()
for b in books:
    ch = b.get('zh_chapters', 1)
    zh = b.get('zh_chars', 0)
    title = b['title_zh']
    
    if any(k in title for k in ['选', '集', '短篇', '故事集', '散文']):
        forms_counter["中短篇小说与故事选萃"] += 1
    elif any(k in title for k in ['论', '篇', '哲学', '思考', '自传', '随笔', '方法', '史', '书信']):
        forms_counter["哲学思辨与思想随笔"] += 1
    elif any(k in title for k in ['剧', '诗', '莎士比亚', '仲夏夜', '威尼斯商人', '哈姆雷特', '莎乐美']):
        forms_counter["经典戏剧与抒情诗歌"] += 1
    elif zh > 150000 or ch > 20:
        forms_counter["宏幅长篇小说巨著"] += 1
    else:
        forms_counter["中篇传奇与抒情经典"] += 1

forms_data = [{"name": k, "value": v} for k, v in forms_counter.most_common()]

out_data = {
    "top_authors": top_authors,
    "treemap_data": treemap_data,
    "scatter_data": scatter_data,
    "forms_data": forms_data
}

with open('data/advanced_dashboard_stats.json', 'w', encoding='utf-8') as f:
    json.dump(out_data, f, ensure_ascii=False, indent=2)

print("Successfully computed advanced dashboard stats:")
print(f"  Top authors: {len(top_authors)}")
print(f"  Treemap spheres: {len(treemap_data)}")
print(f"  Scatter points: {len(scatter_data)}")
print(f"  Literary forms: {forms_data}")
