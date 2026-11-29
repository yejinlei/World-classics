# -*- coding: utf-8 -*-
import re
import datetime

def update_index_html():
    with open("index.html", "r", encoding="utf-8") as f:
        html = f.read()

    # 1. Add cache control meta tags in head if not present
    cache_meta = """  <!-- Cache Control to guarantee latest data and assets -->
  <meta http-equiv="Cache-Control" content="no-cache, no-store, must-revalidate">
  <meta http-equiv="Pragma" content="no-cache">
  <meta http-equiv="Expires" content="0">"""
    if "Cache-Control" not in html:
        html = html.replace("<head>", f"<head>\n{cache_meta}")

    # 2. Update CSS & JS version hash to bust all browser caches
    # @CONSTRAINT 版本号必须自增生成，禁止写死（曾写死 V20 导致重跑时缓存版本降级）
    # @REASON 从 index.html 现有 ?v= 中取最大序号 +1，保持 V{N} 命名演进
    existing_v = [int(m) for m in re.findall(r'\?v=\d{8}_V(\d+)', html)]
    version = f"{datetime.date.today():%Y%m%d}_V{(max(existing_v) + 1) if existing_v else 1}_INDEX_SYNC"
    html = re.sub(r'style\.css\?v=[^\"]+', f'style.css?v={version}', html)
    html = re.sub(r'app\.js\?v=[^\"]+', f'app.js?v={version}', html)

    # 3. Update top KPI Cards in Dashboard view
    old_card_1 = r'<p class="text-xs font-mono uppercase tracking-wider text-slate-400">名著典藏总册数</p>\s*<div class="text-3xl font-extrabold text-white font-cinzel">.*?</div>\s*<p class="text-\[11px\] text-slate-500 font-mono">.*?</p>'
    new_card_1 = """<p class="text-xs font-mono uppercase tracking-wider text-slate-400">名著典藏总册数</p>
          <div class="text-3xl font-extrabold text-white font-cinzel">383 <span class="text-xs text-amber-400 font-sans font-normal">部全量收录</span></div>
          <p class="text-[11px] text-slate-500 font-mono">108 综合名篇 + 194 经典对应 + 46 企鹅小黑书 + 35 莎翁名剧</p>"""
    html = re.sub(old_card_1, new_card_1, html, flags=re.DOTALL)

    old_card_2 = r'<p class="text-xs font-mono uppercase tracking-wider text-slate-400">双语纯文本语料</p>\s*<div class="text-3xl font-extrabold text-white font-cinzel">.*?</div>\s*<p class="text-\[11px\] text-slate-500 font-mono">.*?</p>'
    new_card_2 = """<p class="text-xs font-mono uppercase tracking-wider text-slate-400">双语纯文本语料</p>
          <div class="text-3xl font-extrabold text-white font-cinzel">50.2 <span class="text-xs text-sky-400 font-sans font-normal">百万字/词</span></div>
          <p class="text-[11px] text-slate-500 font-mono">3,045万汉字 + 1,975万英文单词</p>"""
    html = re.sub(old_card_2, new_card_2, html, flags=re.DOTALL)

    old_card_3 = r'<p class="text-xs font-mono uppercase tracking-wider text-slate-400">段落级中英对齐</p>\s*<div class="text-3xl font-extrabold text-white font-cinzel">.*?</div>\s*<p class="text-\[11px\] text-slate-500 font-mono">.*?</p>'
    new_card_3 = """<p class="text-xs font-mono uppercase tracking-wider text-slate-400">段落级中英对齐</p>
          <div class="text-3xl font-extrabold text-white font-cinzel">234,673 <span class="text-xs text-emerald-400 font-sans font-normal">对严格映射</span></div>
          <p class="text-[11px] text-slate-500 font-mono">剔除TOC与导读，均值 612 对/部</p>"""
    html = re.sub(old_card_3, new_card_3, html, flags=re.DOTALL)

    old_card_4 = r'<p class="text-xs font-mono uppercase tracking-wider text-slate-400">本体知识网络</p>\s*<div class="text-3xl font-extrabold text-white font-cinzel">.*?</div>\s*<p class="text-\[11px\] text-slate-500 font-mono">.*?</p>'
    new_card_4 = """<p class="text-xs font-mono uppercase tracking-wider text-slate-400">本体知识网络</p>
          <div class="text-3xl font-extrabold text-white font-cinzel">2,430 <span class="text-xs text-purple-400 font-sans font-normal">实体与关系</span></div>
          <p class="text-[11px] text-slate-500 font-mono">650 概念节点 + 1,780 条三元组</p>"""
    html = re.sub(old_card_4, new_card_4, html, flags=re.DOTALL)

    # 4. Update Header Top Stats Banner
    html = re.sub(r'id="kpi-total-books">\d+<', 'id="kpi-total-books">383<', html)
    html = re.sub(r'id="kpi-total-zh">[\d,]+<', 'id="kpi-total-zh">30,455,054<', html)
    html = re.sub(r'id="kpi-total-en">[\d,]+<', 'id="kpi-total-en">19,755,007<', html)

    # 5. Update Tab Button title
    html = re.sub(r'\d+名著书库', '383名著书库', html)

    with open("index.html", "w", encoding="utf-8") as f:
        f.write(html)
    print("index.html 成功更新完成！")

if __name__ == "__main__":
    update_index_html()
