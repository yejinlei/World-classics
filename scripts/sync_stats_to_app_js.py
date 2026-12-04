# -*- coding: utf-8 -*-
import json
import re
import datetime

def main():
    with open("data/ontology_stats.json", "r", encoding="utf-8") as f:
        onto_stats = json.load(f)
    with open("data/advanced_dashboard_stats.json", "r", encoding="utf-8") as f:
        adv_stats = json.load(f)
        
    with open("app.js", "r", encoding="utf-8") as f:
        app_js = f.read()
        
    # Replace DEFAULT_ONTOLOGY_STATS (compact single-line to reduce app.js size)
    onto_str = "const DEFAULT_ONTOLOGY_STATS = " + json.dumps(onto_stats, ensure_ascii=False, separators=(",", ":")) + ";"
    app_js = re.sub(r'const DEFAULT_ONTOLOGY_STATS = \{.*?\};', onto_str, app_js, flags=re.DOTALL)
    
    # Replace DEFAULT_ADVANCED_STATS (compact single-line to reduce app.js size)
    adv_str = "const DEFAULT_ADVANCED_STATS = " + json.dumps(adv_stats, ensure_ascii=False, separators=(",", ":")) + ";"
    app_js = re.sub(r'const DEFAULT_ADVANCED_STATS = \{.*?\};', adv_str, app_js, flags=re.DOTALL)
    
    with open("app.js", "w", encoding="utf-8") as f:
        f.write(app_js)
    print("已成功将 383 册最新统计数据内嵌至 app.js！")
    
    # Update index.html
    with open("index.html", "r", encoding="utf-8") as f:
        html_content = f.read()
        
    # Update version string to bust cache
    # @CONSTRAINT 版本号必须自增生成，禁止写死（曾写死 V17 导致重跑时缓存版本降级）
    # @REASON 从 index.html 现有 ?v= 中取最大序号 +1，保持 V{N} 命名演进
    existing_v = [int(m) for m in re.findall(r'\?v=\d{8}_V(\d+)', html_content)]
    new_version = f"{datetime.date.today():%Y%m%d}_V{(max(existing_v) + 1) if existing_v else 1}_STATS_SYNC"
    html_content = re.sub(r'app\.js\?v=[a-zA-Z0-9_]+', f'app.js?v={new_version}', html_content)
    
    # Update numbers in index.html
    html_content = re.sub(r'id="kpi-total-books">[^<]*<', f'id="kpi-total-books">{onto_stats["total_books"]}<', html_content)
    html_content = re.sub(r'id="kpi-total-zh">[^<]*<', f'id="kpi-total-zh">{onto_stats["total_zh_words"]:,}<', html_content)
    html_content = re.sub(r'id="kpi-total-en">[^<]*<', f'id="kpi-total-en">{onto_stats["total_en_words"]:,}<', html_content)
    html_content = re.sub(r'id="dash-total-books">[^<]*<', f'id="dash-total-books">{onto_stats["total_books"]}<', html_content)
    html_content = re.sub(r'id="dash-total-aligned">[^<]*<', f'id="dash-total-aligned">{onto_stats["total_aligned_pairs"]:,}<', html_content)
    
    # Update tab title and badge
    html_content = re.sub(r'\d+名著书库', f'{onto_stats["total_books"]}名著书库', html_content)
    html_content = re.sub(r'全量收录 \d+ 部', f'全量收录 {onto_stats["total_books"]} 部', html_content)
    html_content = re.sub(r'世界名著 4×7×N 超维度本体大屏（收录 \d+ 部', f'世界名著 4×7×N 超维度本体大屏（收录 {onto_stats["total_books"]} 部', html_content)
    
    with open("index.html", "w", encoding="utf-8") as f:
        f.write(html_content)
    print(f"已更新 index.html，版本号升级为 {new_version}，全库显示为 {onto_stats['total_books']} 册！")

if __name__ == "__main__":
    main()
