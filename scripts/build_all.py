# -*- coding: utf-8 -*-
"""World Classics Ontology 统一离线构建入口。

串联核心静态资产生成管线（按数据血缘单向执行）：
  1. align   : rebuild_reader.py --apply         (双层 DP 重建双语 reader)
  2. polish  : polish_alignment_tail.py          (长尾去重、英文粘连清洗、单语标注)
  3. compact : compact_readers.py                (剥离冗余数组并紧凑序列化)
  4. ontology: build_ontology.py                 (主数据驱动生成 data/ontology.json)
  5. kg      : build_knowledge_graph.py          (生成 data/graph_data.json / TTL / CQ)
  6. stats   : recompute_all_stats.py            (以 reader 为 SSOT 重算全站统计)
  7. sync    : sync_stats_to_app_js.py           (内嵌统计常量并递增 index.html ?v=)
  8. authors : generate_author_pages.py          (批量生成 162 个静态作家专辑页)

用法示例：
  python scripts/build_all.py --dry-run
  python scripts/build_all.py --steps stats,sync
  python scripts/build_all.py --steps align,polish,compact,stats,sync
"""
import argparse
import os
import subprocess
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

PIPELINE = [
    ("align",    ["scripts/rebuild_reader.py", "--apply"], "双层 DP 对齐重建双语 reader"),
    ("polish",   ["scripts/polish_alignment_tail.py"],     "长尾精修（英文粘连清洗 + 单语标注）"),
    ("compact",  ["scripts/compact_readers.py"],           "去冗余数组并紧凑化 reader JSON"),
    ("ontology", ["scripts/build_ontology.py"],            "构建权威作者-作品本体网络"),
    ("kg",       ["scripts/build_knowledge_graph.py"],     "构建知识图谱 JSON/TTL 与 CQ"),
    ("stats",    ["scripts/recompute_all_stats.py"],       "以 reader 为 SSOT 重算全站统计"),
    ("sync",     ["scripts/sync_stats_to_app_js.py"],      "同步统计至 app.js 与 index.html"),
    ("authors",  ["scripts/generate_author_pages.py"],     "批量生成 162 个作家静态专辑页"),
]


def main():
    parser = argparse.ArgumentParser(description="World Classics Ontology 统一构建入口")
    parser.add_argument(
        "--steps",
        default=",".join(name for name, _, _ in PIPELINE),
        help="逗号分隔的步骤名（默认全量）：" + ",".join(name for name, _, _ in PIPELINE),
    )
    parser.add_argument("--dry-run", action="store_true", help="仅打印执行计划，不实际运行")
    parser.add_argument("--list", action="store_true", help="列出所有可用构建步骤")
    args = parser.parse_args()

    if args.list:
        for name, cmd, desc in PIPELINE:
            print(f"  {name:10s} | {' '.join(cmd):40s} | {desc}")
        return

    wanted = [s.strip() for s in args.steps.split(",") if s.strip()]
    step_map = {name: (cmd, desc) for name, cmd, desc in PIPELINE}
    invalid = [s for s in wanted if s not in step_map]
    if invalid:
        print(f"未知步骤: {invalid}。可用步骤: {list(step_map.keys())}")
        sys.exit(1)

    t0 = time.time()
    for idx, name in enumerate(wanted, 1):
        cmd, desc = step_map[name]
        full_cmd = [sys.executable, "-u"] + cmd
        print(f"\n[{idx}/{len(wanted)}] {name} — {desc}")
        print(f"    $ {' '.join(full_cmd)}")
        if args.dry_run:
            continue
        st = time.time()
        res = subprocess.run(full_cmd, cwd=ROOT)
        if res.returncode != 0:
            print(f"步骤 '{name}' 失败（exit={res.returncode}），已中止流水线。")
            sys.exit(res.returncode)
        print(f"    ✓ 完成 ({time.time() - st:.1f}s)")

    print(f"\n全部完成！总耗时: {time.time() - t0:.1f}s")


if __name__ == "__main__":
    main()
