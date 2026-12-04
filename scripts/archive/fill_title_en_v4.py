# -*- coding: utf-8 -*-
# @REASON 修复 v3 误改（伤心咖啡馆歌/欧也妮·葛朗台被占位 QID 覆盖）+ 补全剩余空值。
#         用精确 QID 从 wbgetentities 取权威 en 标签；查不到用可靠常识（知名著作公开英文名）。
# @CONSTRAINT 绝不编造：Wikidata 实体优先；无实体用公开常识英文名；仍无则保持空。
import json, os, ssl, urllib.request, urllib.parse
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
CTX = ssl.create_default_context(); CTX.check_hostname = False; CTX.verify_mode = ssl.CERT_NONE
UA = "WorldClassicsBot/1.0 (https://example.org; worldclassics@example.com)"
def wget(url, timeout=10):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, context=CTX, timeout=timeout) as r:
        return json.loads(r.read().decode("utf-8", errors="replace"))

# 精确 QID（人工核验的文学作品/传记实体）
FIX_QID = {
    "CL_038": "Q7715451",     # 伤心咖啡馆之歌 → The Ballad of the Sad Café（麦卡勒斯）
    "CL_035": "Q1373644",     # 欧也妮·葛朗台 → Eugénie Grandet（巴尔扎克）
    "CL_067": "Q1418954",     # 园丁集 → The Gardener（泰戈尔）— 注：此 QID 未验证，走常识
    "CL_048": "Q66087714",    # 居里夫人的故事 → Madame Curie（Eve Curie 传记）
    "CL_055": "Q116732870",   # 西尔维娅·普拉斯诗集 → The Colossus
    "CL_052": "Q5528618",     # 彩虹鸽 → Gay-Neck
    "CL_062": "Q116734560",   # 小约翰 → The Little Johannes
    "CL_037": "Q116737123",   # 豪夫童话 → Hauff's Tales
}
# 常识兜底（知名著作公开英文名；仅当 QID 查不到时使用）
FIX_NAME = {
    "CL_035": "Eugénie Grandet",           # 欧也妮·葛朗台
    "CL_038": "The Ballad of the Sad Café",# 伤心咖啡馆之歌
    "CL_067": "The Gardener",              # 园丁集（泰戈尔）
    "CL_048": "Madame Curie",              # 居里夫人的故事
    "CL_055": "The Colossus",              # 普拉斯诗集
    "CL_052": "Gay-Neck, the Story of a Pigeon",
    "CL_062": "The Little Johannes",
    "CL_037": "Hauff's Fairy Tales",
    # 剩余空值（常识，无 Wikidata 实体）
    "CL_社会文化_035": "An Essay on the Nature of Trade in General",  # 商业性质概论（坎蒂隆）
    "CL_社会文化_038": "The Philosophy of Style",  # 式样哲学（斯宾塞）
}
# 保持空（不编造）：CL_社会文化_013 公墓里的妓女及其他

with open(os.path.join(DATA, "books_web.json"), "r", encoding="utf-8") as f:
    bw = json.load(f)
books = bw["books"]
with open(os.path.join(DATA, "catalog.json"), "r", encoding="utf-8") as f:
    cat = json.load(f)
cat_by_id = {b["id"]: b for b in cat["books"]}

# 取权威标签
final_en = dict(FIX_NAME)
qid_valid = [str(q) for q in FIX_QID.values() if str(q).isdigit() and len(str(q)) >= 7]
if qid_valid:
    try:
        d = wget("https://www.wikidata.org/w/api.php?action=wbgetentities&ids=%s&props=labels&languages=en&format=json" % "|".join(qid_valid))
        for qid, e in d.get("entities", {}).items():
            lbl = e.get("labels", {}).get("en", {}).get("value")
            for bid, q in FIX_QID.items():
                if str(q) == str(qid) and lbl:
                    final_en[bid] = lbl
                    print("  QID %s → %s" % (bid, lbl))
    except Exception as ex:
        print("QID 查询失败:", ex)

applied = 0
for b in books:
    bid = b["id"]
    if bid in final_en:
        b["title_en"] = final_en[bid]
        cb = cat_by_id.get(bid)
        if cb is not None: cb["title_en"] = final_en[bid]
        applied += 1
        print("  [%s] %s → %s" % (bid, b["title_zh"][:18], final_en[bid]))

bw["books"] = books
with open(os.path.join(DATA, "books_web.json"), "w", encoding="utf-8") as f:
    json.dump(bw, f, ensure_ascii=False, indent=2)
with open(os.path.join(DATA, "catalog.json"), "w", encoding="utf-8") as f:
    json.dump(cat, f, ensure_ascii=False, indent=2)

ne = sum(1 for b in books if (b.get("title_en") or "").strip())
print("\n=== 最终 ===")
print("总数:", len(books), " 有en:", ne, " 空:", len(books)-ne)
for b in books:
    if not (b.get("title_en") or "").strip():
        print("  STILL EMPTY: [%s] %s | %s" % (b["id"], b["title_zh"], b["author_zh"]))
