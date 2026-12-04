# -*- coding: utf-8 -*-
# @REASON 修正 ontology_instances.json：4 部已建有深度叙事子图（build_knowledge_graph.py 的
#         DEEP_NARRATIVE_SUBGRAPHS：CL_001 小妇人 / CL_002 月亮与六便士 / CL_004 美丽新世界 /
#         CL_100 傲慢与偏见）的作品，其 f3_1_character_network_ready 此前被硬编码为 False。
#         本脚本仅就地更新这 4 条的 d3_narrative 标记，不重跑提取管线（避免依赖 epub 与耗时）。
# @CONSTRAINT 只改标记，不动其余 104 条记录；运行后可安全重复执行（幂等）。
import json
import os

base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
path = os.path.join(base, "data", "ontology_instances.json")

# 已建深度叙事子图的作品 ID -> {备注}
NETWORK_READY = {
    "wco:Work_001": "《小妇人》人物关系网络已建（CL_001，5 人物/5 关系）",
    "wco:Work_002": "《月亮与六便士》人物关系网络已建（CL_002，5 人物/5 关系）",
    "wco:Work_004": "《美丽新世界》人物关系网络已建（CL_004，5 人物/4 关系）",
    "wco:Work_100": "《傲慢与偏见》人物关系网络已建（CL_100，4 人物/3 关系）",
}

with open(path, "r", encoding="utf-8") as f:
    instances = json.load(f)

updated = 0
for inst in instances:
    iid = inst.get("@id")
    if iid in NETWORK_READY:
        inst.setdefault("d3_narrative", {})
        inst["d3_narrative"]["f3_1_character_network_ready"] = True
        inst["d3_narrative"]["f3_1_character_network_note"] = NETWORK_READY[iid]
        updated += 1

with open(path, "w", encoding="utf-8") as f:
    json.dump(instances, f, ensure_ascii=False, indent=2)

print(f"已更新 {updated} 条记录（共 {len(instances)} 条）")
