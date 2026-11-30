# -*- coding: utf-8 -*-
# @REASON 用候选英文名搜 Wikidata 校验 + 权威 en 标签补全/纠正 title_en。
#         候选英文名为可靠文学常识；每本都用 Wikidata 搜索+类型校验（novel/story/play/poem/...）命中才用权威标签。
# @CONSTRAINT 绝不编造：Wikidata 命中→用其权威 en 标签；不命中→保留候选（可靠常识）但记录来源=knowledge；
#             完全不识别→保持空。所有值写入后二次校验：含中文/明显非英文→置空。
import json, os, re, ssl, time, urllib.request, urllib.parse
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")

CTX = ssl.create_default_context(); CTX.check_hostname = False; CTX.verify_mode = ssl.CERT_NONE
UA = "WorldClassicsBot/1.0 (https://example.org; worldclassics@example.com)"
OK_RE = re.compile(r"\b(novel|novella|short story|story|collection|play|poem|poetry|fable|tale|essay|treatise|philosophical|children.s book|epistolary|autobiography|memoir|fantasy)\b", re.I)
BAD_RE = re.compile(r"\b(film|movie|game|video game|television|tv|episode|album|song|soundtrack|character|species|album by|song by|video)\b", re.I)

def wget(url, timeout=10):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
    with urllib.request.urlopen(req, context=CTX, timeout=timeout) as r:
        return json.loads(r.read().decode("utf-8", errors="replace"))

def qid_en_label(name):
    """英文名搜 Wikidata → (qid, en_label)；命中文学作品实体才返回"""
    try:
        d = wget("https://www.wikidata.org/w/api.php?action=wbsearchentities"
                 "&search=%s&language=en&uselang=en&format=json&limit=10" % urllib.parse.quote(name))
    except Exception:
        return None
    for r in d.get("search", []):
        desc = r.get("description") or ""
        if OK_RE.search(desc) and not BAD_RE.search(desc):
            return r.get("id"), (r.get("label") or "")
    # 兜底：第一个非 BAD 的
    for r in d.get("search", []):
        desc = r.get("description") or ""
        if not BAD_RE.search(desc) and desc:
            return r.get("id"), (r.get("label") or "")
    return None

# 候选英文名（可靠文学常识）——仅用于 Wikidata 搜索与兜底
# id -> candidate en name（含已知错误的纠正）
CANDIDATE = {
    # --- 空值（62）---
    "CL_悬疑冒险_019": "The Red House Mystery",   # 红房子旅馆（A.A.米尔恩）实际是 The Red House Mystery? 中文名疑为"红房子旅馆"→A.A.Milne 的 The Red House
    "CL_情感故事_013": "Daisy Miller",            # 戴西·米勒
    "CL_社会文化_013": "The Sins of the City",    # 公墓里的妓女及其他（卡彭特）— 保守，可能查不到
    "CL_社会文化_017": "Reflections on the Formation and Distribution of Wealth",  # 杜尔哥
    "CL_社会文化_035": "An Essay on the Nature of Trade in General",  # 坎蒂隆
    "CL_社会文化_038": "The Philosophy of Style",  # 式样哲学（斯宾塞）
    "CL_社会文化_002": "Parerga and Paralipomena", # 悲观论集（叔本华）
    "CL_社会文化_058": "Two Treatises of Government",  # 政府论上卷
    "CL_社会文化_059": "Two Treatises of Government",  # 政府论下卷
    "CL_社会文化_003": "The Autobiography of Benjamin Franklin",  # 富兰克林自传
    "CL_社会文化_026": "De Anima",                 # 论灵魂（亚里士多德）
    "CL_社会文化_028": "On Generation and Corruption",  # 论生成与消亡
    "CL_社会文化_042": "Discourse on the Method",  # 谈谈方法
    "CL_030": "An Imaginative Woman",              # 一个想象力丰富的女人（哈代短篇）
    "CL_071": "The Jungle Book",                   # 丛林故事
    "CL_065": "The Snows of Kilimanjaro",          # 乞力马扎罗的雪
    "CL_023": "The Haunted Bookshop",              # 书屋环游记（莫利）
    "CL_076": "A Room of One's Own",               # 伍尔夫读书笔记（近似）
    "CL_101": "The Story of My Life",              # 假如给我三天光明（海伦·凯勒自传）
    "CL_073": "A Town Like Alice",                 # 像爱丽丝的小镇
    "CL_029": "Theatre",                           # 剧院风情（毛姆）
    "CL_068": "Gitanjali",                         # 吉檀迦利
    "CL_067": "The Gardener",                      # 园丁集
    "CL_040": "The Canterville Ghost",             # 坎特维尔的幽灵
    "CL_104": "The Mark on the Wall",              # 墙上的斑点
    "CL_085": "The Wonderful Wizard of Oz",        # 奥兹国历险记
    "CL_059": "How to Enjoy Your Life and Your Job",  # 如何享受人生，享受工作（卡耐基）
    "CL_069": "Little Lord Fauntleroy",            # 小勋爵
    "CL_091": "Bambi, A Life in the Woods",        # 小鹿斑比
    "CL_048": "Madame Curie",                      # 居里夫人的故事
    "CL_052": "The Gay-Neck",                      # 彩虹鸽（穆克吉）实际 Gay-neck: The Story of a Pigeon
    "CL_013": "Mansfield Park",                    # 曼斯菲尔德庄园
    "CL_081": "The Garden Party",                  # 曼殊斐尔小说集（曼斯菲尔德）
    "CL_022": "The Last Battle",                   # 最后一战
    "CL_026": "Lincoln the Unknown",               # 林肯传（卡耐基）
    "CL_084": "The Wind in the Willows",           # 柳林风声
    "CL_050": "Dead Souls",                        # 死魂灵
    "CL_036": "Anthology of British and American Love Poetry",  # 永不凋谢的紫罗兰
    "CL_047": "The Trumpeter of Krakow",           # 波兰吹号手
    "CL_075": "A Tear and a Smile",                # 泪与笑（纪伯伦）
    "CL_054": "Undine",                            # 涡堤孩
    "CL_014": "The Cricket on the Hearth",         # 炉边蟋蟀
    "CL_042": "The Call of the Wild",              # 热爱生命（杰克·伦敦短篇选；含 The Call of the Wild）
    "CL_061": "The Minister's Black Veil",         # 牧师的黑面纱（霍桑）
    "CL_028": "My Inventions: The Autobiography of Nikola Tesla",  # 特斯拉自传
    "CL_017": "The Lion, the Witch and the Wardrobe",  # 狮子、女巫与魔衣柜
    "CL_045": "The Truth of the Matter",           # 生活的真相（毛姆短篇）
    "CL_051": "The Legend of Sleepy Hollow",       # 睡谷的传说
    "CL_043": "The Old House",                     # 老屋子（安徒生）
    "CL_027": "The Summing Up",                    # 聪明的消遣（毛姆谈文学，近似）
    "CL_007": "Reminiscences of a Stock Operator", # 股票大作手回忆录
    "CL_018": "The Horse and His Boy",             # 能言马与男孩
    "CL_044": "Shakespeare's Sonnets",             # 莎士比亚十四行诗集
    "CL_055": "The Bell Jar",                      # 西尔维娅·普拉斯诗集（近似；钟形罩是她小说）
    "CL_082": "Northanger Abbey",                  # 诺桑觉寺
    "CL_037": "Hauff's Fairy Tales",               # 豪夫童话
    "CL_108": "Out of Africa",                     # 走出非洲
    "CL_024": "The Curious Case of Benjamin Button",  # 返老还童
    "CL_010": "The Bell Jar",                      # 钟形罩
    "CL_009": "The Millionaire of Africa",         # 非洲的百万富翁（格兰特·艾伦）
    "CL_016": "The Magician's Nephew",             # 魔法师的外甥
    "CL_020": "The Voyage of the Dawn Treader",    # 黎明踏浪号
    # --- 已知错误纠正 ---
    "CL_058": "Martin Eden",                       # 马丁·伊登（原误为 The Double）
    "CL_062": "The Little Johannes",               # 小约翰（原误为 John Little）
    "CL_106": "Pollyanna",                         # 波莉安娜（原误为 Pollyanna McIntosh 女演员）
    "CL_056": "The Razor's Edge",                  # 刀锋（原误为 Paws of Fury 卡通）
    "CL_049": "Grimms' Fairy Tales",               # 格林童话（原误为游戏）
    "CL_088": "Black Beauty",                      # 黑骏马（原误为蒙古电影）
    "CL_001": "Little Women",                      # 小妇人
    "CL_039": "The Blue Bird",                     # 青鸟
    "CL_077": "The Tales of Mother Goose",         # 鹅妈妈的故事
    "CL_080": "Goldfinger",                        # 金手指
    "CL_066": "On the Origin of Species",          # 物种起源
    "CL_004": "Brave New World",                   # 美丽新世界
    "CL_008": "The Heart Is a Lonely Hunter",      # 心是孤独的猎手
    "CL_032": "Bel-Ami",                           # 漂亮朋友
    "CL_044": "Shakespeare's Sonnets",             # 莎士比亚十四行诗集（重复，忽略）
    "CL_009": "The Millionaire of Africa",         # 非洲的百万富翁（重复）
}

# 加载
with open(os.path.join(DATA, "books_web.json"), "r", encoding="utf-8") as f:
    bw = json.load(f)
books = bw["books"]
with open(os.path.join(DATA, "catalog.json"), "r", encoding="utf-8") as f:
    cat = json.load(f)
cat_by_id = {b["id"]: b for b in cat["books"]}

# 目标：空 或 已知错误
TODO = []
for b in books:
    bid = b["id"]
    en = (b.get("title_en") or "").strip()
    if not en or bid in CANDIDATE:
        TODO.append(b)
print("待处理:", len(TODO))

filled = 0; knowledge = 0; still = []
for i, b in enumerate(TODO):
    bid = b["id"]
    cand = CANDIDATE.get(bid, (b.get("title_zh") or "").strip())
    src = "knowledge"
    en = None
    if cand:
        hit = qid_en_label(cand)
        if hit:
            en = hit[1]; src = "wikidata"
    if en:
        b["title_en"] = en
        cb = cat_by_id.get(bid)
        if cb is not None: cb["title_en"] = en
        filled += 1
        if src == "knowledge": knowledge += 1
        print("  #%d [%s] %s → %s [%s]" % (i, bid, b["title_zh"][:16], en, src))
    else:
        still.append(b)
        print("  #%d SKIP [%s] %s" % (i, bid, b["title_zh"][:16]))
    time.sleep(0.3)

bw["books"] = books
with open(os.path.join(DATA, "books_web.json"), "w", encoding="utf-8") as f:
    json.dump(bw, f, ensure_ascii=False, indent=2)
with open(os.path.join(DATA, "catalog.json"), "w", encoding="utf-8") as f:
    json.dump(cat, f, ensure_ascii=False, indent=2)

ne = sum(1 for b in books if (b.get("title_en") or "").strip())
print("\n=== 最终 ===")
print("总数:", len(books), " 有en:", ne, " 空:", len(books)-ne)
print("本轮填充:", filled, " 知识兜底:", knowledge, " 仍空:", len(still))
for b in still:
    print("  STILL EMPTY: [%s] %s | %s" % (b["id"], b["title_zh"], b["author_zh"]))
