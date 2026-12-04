# -*- coding: utf-8 -*-
# @REASON 人工复核后的错配清理：搜索回退曾把无关词条（作品页/同名词/错误人物）当作作者生平，
#         违反"绝不编造"约束，必须清空让其退回馆藏数据型简介。
import json, io, os, re

DATA = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")
p = os.path.join(DATA, "authors_content.json")
c = json.load(io.open(p, encoding="utf-8"))
e = c["enriched"]

# @CONSTRAINT 经逐条复核确认"词条主题与该作家无关"的名字（含简繁/音译差异的可保留）
MISMATCH = {
    "E. V. 卢卡斯": "卢卡斯数",
    "中世纪民间叙事": "阿诗玛",
    "乔治·格罗史密斯 & 威登·格罗史密斯": "史密斯樂團",
    "伊萨克·迪内森": "萨克森统治者列表",
    "凯特·肖邦": "觉醒 (小说)",
    "埃德温·勒菲弗": "鲍德温一世 (耶路撒冷)",
    "埃莉诺·霍奇曼·波特": "哈利波特角色列表",
    "威廉·梅克庇斯·萨克雷": "飢餓遊戲：黎明收割",
    "安娜·休厄尔": "黑神駒",
    "普罗斯珀·梅里美": "梅麗·史翠普",
    "格兰特·艾伦": "加里·格兰特",
    "洛根·皮尔索尔·史密斯": "亚当·斯密",
    "英美抒情诗人群星": "中國朝鮮族",
    "达恩·戈帕尔·穆克吉": "雅尔穆克战役",
    "阿诺德·贝内特": "斯科特·貝森特",
    "弗兰克·鲍姆": "弗兰克·鲍姆",      # 词条为同名德国足球运动员，与《绿野仙踪》作者无关
    "奥利弗·温德尔·霍姆斯": "奥利弗·温德尔·霍姆斯",  # 消歧义页，非人物正文
}

cleared = 0
for name, wrong in MISMATCH.items():
    v = e.get(name)
    if not v:
        continue
    if (v.get("wiki_title") or "").replace(" ", "") == wrong.replace(" ", ""):
        v.clear()
        v["wiki_miss"] = True
        v["note"] = "搜索回退误配（%s）已清空，不回写错误生平" % wrong
        cleared += 1

json.dump(c, io.open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("cleared:", cleared)
ok = [k for k, v in e.items() if v.get("bio")]
print("now with bio:", len(ok))
# 短 bio 清单，供人工判断是否仍可信
short = [(k, len(v["bio"]), v.get("wiki_title")) for k, v in e.items()
         if v.get("bio") and len(v["bio"]) < 600]
print("\nshort bio (<600字) 需人工确认：")
for k, n, t in short:
    print("  %r %d字 title=%r" % (k, n, t))
