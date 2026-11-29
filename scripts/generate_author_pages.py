# -*- coding: utf-8 -*-
# @REASON 生成全部作家的独立专辑页（authors/{slug}.html）+ data/authors_index.json。
#         与 generate_all_readers 管线同模式：纯 Python 模板批量生成纯静态页面。
#         每页包含：详细内容（手写档案或数据型简介）、作者风格化肖像（text_to_image 雕版风）、
#         "作者一生及作品信息图"（ECharts：生平时间轴/作品体量/题材占比/双语规模）、作品卡片深链。
# @CONSTRAINT 专辑页为纯静态（GitHub Pages），不依赖后端；引文只用手写内容，无 profile 用通用 fallback；
#             books_web.json 无 year 字段，作品时间线不得编造出版年，仅用生卒年与手写 milestones；
#             Windows 下不要用 PowerShell 内联 python -c 跑本脚本（引号冲突），直接 python 本文件。
import os
import json
import re
import html as html_mod
import unicodedata
import urllib.parse
from collections import Counter

# ROOT 用 __file__ 推导，规避路径中的零宽字符（U+200C）问题
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(ROOT, "data")
AUTHORS_DIR = os.path.join(ROOT, "authors")
ASSETS_DIR = os.path.join(ROOT, "assets", "portraits")   # @REASON 本地预生成肖像（download_portraits.py 产出）
os.makedirs(AUTHORS_DIR, exist_ok=True)

# ---------------- 数据加载 ----------------
with open(os.path.join(DATA_DIR, "books_web.json"), "r", encoding="utf-8") as f:
    books = json.load(f)["books"]

with open(os.path.join(DATA_DIR, "authors_content.json"), "r", encoding="utf-8") as f:
    content = json.load(f)
PROFILES = content["profiles"]      # 手写档案（28 位多产作家 + 马尔克斯专题）
ALIASES = content["aliases"]        # 异名 -> 正名
LIFE = content["life_years"]        # 正名 -> [birth, death, gender]（允许 null/负数=公元前）
# @REASON 抓取增强档案：无手写档案的作家用百科/Wikipedia 原文生平（scripts/enrich_authors.py 生成）
ENRICHED = content.get("enriched", {})  # 正名 -> {bio, desc, source, wiki_title, birth, death, thumbnail}

# @REASON 版本号与 index.html 保持一致，从 index.html 抓取 style.css?v=xxx，避免缓存旧样式
with open(os.path.join(ROOT, "index.html"), "r", encoding="utf-8") as f:
    index_html = f.read()
_m = re.search(r'style\.css\?v=([^"\']+)', index_html)
CSS_VER = _m.group(1) if _m else "V1"

# 通用 fallback 引文（与 app.js FEATURED_AUTHOR_PROFILES fallback 同句，不得编造）
FALLBACK_QUOTE = "经典之所以为经典，在于它经久不息地叩问着人类永恒的情感与命运。"

# ---------------- 工具函数 ----------------

def canon(name):
    """@REASON 异名归一：生卒年/档案查询前先把异名映射到正名"""
    return ALIASES.get(name, name)


def slugify(name_en, fallback):
    """@REASON 专辑页 slug：author_en NFKD 去音标转 kebab-case；空则用 fallback(author-N)"""
    s = unicodedata.normalize("NFKD", name_en or "")
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = re.sub(r"[^a-zA-Z0-9]+", "-", s).strip("-").lower()
    return s or fallback


def fmt_year(y):
    """@REASON 生卒年展示：负数为公元前（如 -427 -> 约前427 不带约；里程碑另有约）"""
    if y is None:
        return "?"
    if y < 0:
        return "前%d" % (-y)
    return str(y)


def fmt_wan(n):
    """字数/词数换算成万，保留 1 位小数"""
    return round((n or 0) / 10000.0, 1)


def esc(s):
    return html_mod.escape(str(s if s is not None else ""))


# ---------------- 肖像提示词（风格化雕版肖像） ----------------
# @REASON 用户要求"加上作者形象"，示例为莎士比亚经典铜版画风格 → 统一走
#         text_to_image 的 vintage engraving 单色雕版风格，非照片真人；
#         collective/生卒不详者不出图，img onerror 回退 CSS 字形头像。
IMG_API = "https://trae-api-cn.mchost.guru/api/ide/v1/text_to_image?prompt={prompt}&image_size=square_hd"


def portrait_url(name_en, hint, birth, death, gender):
    """生成风格化雕像/雕版肖像 URL；返回 None 表示不出图（集体作者/生卒不详）"""
    if not name_en or birth is None or gender == "x":
        return None
    look = hint or ("man" if gender == "m" else "woman")
    if birth < 1500:
        era = "classical antiquity style marble bust engraving"
    elif birth < 1650:
        era = "Renaissance era copperplate engraving"
    elif birth < 1780:
        era = "18th century neoclassical engraving"
    elif birth < 1870:
        era = "19th century steel engraving"
    else:
        era = "vintage early 20th century etching"
    prompt = ("vintage engraved book portrait of %s, %s, %s, "
              "monochrome etching, fine cross-hatching, oval vignette, "
              "plain background, classic literature frontispiece") % (name_en, look, era)
    return IMG_API.format(prompt=urllib.parse.quote(prompt))


# @REASON 修复"很多作者没有画像"：text_to_image 接口对带 Origin/Referer 的浏览器请求返回 403，
#         页面直接引用该 URL 必然加载失败 → onerror 回退字形头像。
#         方案：① 优先用 Wikipedia 真实缩略图（enriched.thumbnail，117 位，Wikimedia CDN 支持 CORS，
#          浏览器实测可达 status=200/type=cors）→ ② 回退本地预生成肖像 assets/portraits/{slug}.jpg
#          （download_portraits.py 用无来源头的 urllib 下载，规避 403）→ ③ 无则返回 None（字形头像）。
# @CONSTRAINT 不编造：Wikimedia 缩略图是真实作者照片/画像；本地生成图须校验非占位图（见 download_portraits.py）。
def resolve_portrait(rec):
    """按 缩略图 → 本地生成 → None 的顺序返回可被浏览器加载的肖像 URL 与来源标注"""
    # ① Wikipedia 真实缩略图（来自 enrich_authors.py 抓取，真实作者像，浏览器可达）
    enriched = rec.get("enriched") or {}
    thumb = (enriched.get("thumbnail") or "").strip()
    if thumb and thumb.startswith("http"):
        return {"url": thumb, "source": "wikipedia"}
    # ② 本地预生成肖像（构建时下载，规避 text_to_image 的浏览器 403）
    slug = rec.get("slug", "")
    local = os.path.join(ASSETS_DIR, "%s.jpg" % slug)
    if slug and os.path.isfile(local):
        return {"url": "assets/portraits/%s.jpg" % slug, "source": "generated"}
    # ③ 无可用画像
    return {"url": None, "source": None}

# ---------------- 按作家聚合（原始 author_zh 为分组键，与站内矩阵一致） ----------------
groups = {}   # name -> {"books": [...], "name_en": ...}
for b in books:
    g = groups.setdefault(b["author_zh"], {"books": [], "name_en": b.get("author_en", "")})
    g["books"].append(b)
    if not g["name_en"] and b.get("author_en"):
        g["name_en"] = b["author_en"]

# @REASON slug 分配：多产作家优先取 profile.slug（编辑指定），其余 slugify(author_en)；
#         异名重复（奥斯卡•王尔德 等）会导致 slug 冲突，按 -2 后缀去重。
used_slugs = set()
author_records = []  # 每项 = 一位作家的完整渲染数据

# 排序：作品多者优先（拿干净 slug），同数按名字序保证可复现
ordered = sorted(groups.items(), key=lambda kv: (-len(kv[1]["books"]), kv[0]))

for idx, (raw_name, g) in enumerate(ordered, 1):
    c_name = canon(raw_name)
    profile = PROFILES.get(raw_name) or PROFILES.get(c_name)
    life = LIFE.get(raw_name) or LIFE.get(c_name)
    if life:
        birth, death, gender = life[0], life[1], life[2]
    else:
        # @REASON life_years 不含 29 位 profile 作家，其生卒/性别在 profile 内，需回退
        birth = (profile or {}).get("birth")
        death = (profile or {}).get("death")
        gender = (profile or {}).get("gender", "x")

    name_en = (profile or {}).get("name_en") or g["name_en"] or ""
    if profile and profile.get("slug") and profile["name_zh"] == raw_name:
        slug = profile["slug"]
    else:
        slug = slugify(name_en, "author-%d" % idx)
    base = slug
    n = 2
    while slug in used_slugs:
        slug = "%s-%d" % (base, n)
        n += 1
    used_slugs.add(slug)

    wks = g["books"]
    zh_total = sum(w.get("zh_chars", 0) for w in wks)
    en_total = sum(w.get("en_words", 0) for w in wks)
    genres = Counter(w.get("genre", "未分类") for w in wks).most_common()
    themes = Counter(w.get("theme", "未分类") for w in wks).most_common()
    forms = sorted({w.get("form", "") for w in wks if w.get("form")})

    # 生卒年展示串
    if profile and profile.get("years"):
        years = profile["years"]
    elif birth is None and death is None:
        years = "生卒年不详"
    else:
        years = "%s – %s" % (fmt_year(birth), fmt_year(death))

    author_records.append({
        "raw": raw_name, "c_name": c_name, "slug": slug, "name_en": name_en,
        "profile": profile, "birth": birth, "death": death, "gender": gender,
        "years": years, "books": wks, "zh_total": zh_total, "en_total": en_total,
        "genres": genres, "themes": themes, "forms": forms,
        # @REASON 抓取增强：profile 缺失时的详细生平来源
        "enriched": ENRICHED.get(c_name) or ENRICHED.get(raw_name) or None,
    })

# ---------------- data/authors_index.json（供矩阵"专辑→"链接与页内导航） ----------------
authors_index = [{
    "slug": r["slug"], "name": r["raw"], "name_en": r["name_en"],
    "count": len(r["books"]), "years": r["years"],
    "featured": bool(r["profile"]),
} for r in author_records]

with open(os.path.join(DATA_DIR, "authors_index.json"), "w", encoding="utf-8") as f:
    json.dump({"updated": content.get("updated", ""), "total": len(authors_index),
               "authors": authors_index}, f, ensure_ascii=False, indent=1)

print("authors_index.json: %d 位作家" % len(authors_index))
# ---------------- 页面模板 ----------------
# @REASON 纯静态独立页：页内预置主题脚本 + Tailwind/FontAwesome/ECharts CDN + ../style.css；
#         数据内嵌 AUTHOR_DATA，避免 fetch file:// 失败；@@TOKEN@@ 替换法避开 f-string 花括号冲突。

TEMPLATE = r"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta http-equiv="Cache-Control" content="no-cache, no-store, must-revalidate">
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>@@NAME_ZH@@ · 作家专辑 | World Classics Ontology</title>
<link rel="icon" href="data:image/svg+xml,<svg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 100 100%22><text y=%22.9em%22 font-size=%2290%22>✒️</text></svg>">
<script>
(function(){var s=localStorage.getItem('world_classics_theme');if(s==='light'){document.documentElement.classList.add('theme-light');}})();
</script>
<script src="https://cdn.tailwindcss.com"></script>
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
<script src="https://cdn.jsdelivr.net/npm/echarts@5.4.3/dist/echarts.min.js"></script>
<link rel="stylesheet" href="../style.css?v=@@CSS_VER@@">
<style>
.portrait-frame{position:relative;width:100%;max-width:280px;aspect-ratio:1/1;border-radius:1rem;overflow:hidden;border:1px solid rgba(245,158,11,.45);box-shadow:0 8px 30px rgba(0,0,0,.45);background:#0f172a}
.portrait-frame img{width:100%;height:100%;object-fit:cover;filter:sepia(.15) contrast(1.05)}
.portrait-fallback{width:100%;height:100%;display:flex;align-items:center;justify-content:center;font-size:4.5rem;font-weight:700;color:#fbbf24;background:linear-gradient(135deg,#1e293b,#334155)}
.tl-item{position:relative;padding-left:1.4rem;padding-bottom:1rem;border-left:2px solid rgba(245,158,11,.35)}
.tl-item:before{content:"";position:absolute;left:-.42rem;top:.35rem;width:.75rem;height:.75rem;border-radius:9999px;background:#f59e0b}
.tl-year{font-family:ui-monospace,monospace;color:#fbbf24;font-size:.8rem;letter-spacing:.05em}
.chart-box{width:100%;height:320px}
</style>
</head>
<body class="min-h-screen flex flex-col">
<header class="sticky top-0 z-50 glass-nav">
  <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 h-16 flex items-center justify-between">
    <div class="flex items-center space-x-3">
      <a href="../index.html" class="flex items-center space-x-2 group">
        <span class="text-2xl text-amber-400"><i class="fa-solid fa-feather-pointed"></i></span>
        <div>
          <h1 class="text-lg font-bold tracking-tight text-white font-cinzel group-hover:text-amber-300 transition">World Classics Ontology</h1>
          <p class="text-[10px] text-amber-400/90 font-mono tracking-wider uppercase">世界名著 4×7×N 超维度本体知识平台</p>
        </div>
      </a>
    </div>
    <div class="flex items-center space-x-2">
      <select onchange="if(this.value)location.href=this.value+'.html'" class="bg-slate-800/80 border border-slate-700 text-slate-200 text-xs rounded-lg px-2 py-1.5 max-w-[180px]" title="切换作家专辑">
        <option value="">✍ 全部作家专辑</option>
        @@AUTHOR_OPTIONS@@
      </select>
      <a href="../index.html?tab=authors" class="px-3 py-1.5 text-xs rounded-lg bg-amber-500/15 text-amber-300 border border-amber-500/40 hover:bg-amber-500/30 transition"><i class="fa-solid fa-arrow-left mr-1"></i>返回专题</a>
      <button id="theme-toggle-btn" onclick="toggleTheme()" class="p-2 text-slate-400 hover:text-amber-400 transition rounded-full hover:bg-slate-800 w-9 h-9 flex items-center justify-center" title="切换白天/黑夜主题">
        <i id="theme-icon" class="fa-solid fa-sun text-amber-400"></i>
      </button>
    </div>
  </div>
</header>

<main class="flex-1 max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8 w-full">
  <!-- 作者形象 + 基本信息 -->
  <section class="flex flex-col md:flex-row gap-8 items-start">
    <div class="portrait-frame shrink-0">
      @@PORTRAIT_HTML@@
    </div>
    <div class="flex-1 min-w-0">
      <div class="flex items-center gap-3 flex-wrap">
        <h2 class="text-3xl md:text-4xl font-bold text-white font-cinzel">@@NAME_ZH@@</h2>
        <span class="text-lg text-amber-300/90 italic">@@NAME_EN@@</span>
      </div>
      <p class="mt-2 text-slate-300 font-mono text-sm"><i class="fa-regular fa-calendar mr-1.5 text-amber-400"></i>@@YEARS@@</p>
      <div class="mt-3 flex flex-wrap gap-2">
        <span class="px-2.5 py-1 rounded-full text-xs bg-slate-800/80 border border-slate-700 text-slate-300"><i class="fa-solid fa-hourglass-half mr-1 text-amber-400"></i>@@EPOCH@@</span>
        <span class="px-2.5 py-1 rounded-full text-xs bg-slate-800/80 border border-slate-700 text-slate-300"><i class="fa-solid fa-earth-americas mr-1 text-amber-400"></i>@@REGION@@</span>
        <span class="px-2.5 py-1 rounded-full text-xs bg-slate-800/80 border border-slate-700 text-slate-300"><i class="fa-solid fa-masks-theater mr-1 text-amber-400"></i>@@GENRE@@</span>
      </div>
      <blockquote class="mt-5 glass-panel rounded-xl border border-amber-500/30 p-4 text-slate-200 italic leading-relaxed">
        <i class="fa-solid fa-quote-left text-amber-400/70 mr-2"></i>@@QUOTE@@
      </blockquote>
      <div class="mt-5 grid grid-cols-3 gap-3">
        <div class="glass-panel rounded-xl border border-slate-800 p-3 text-center">
          <div class="text-2xl font-bold text-amber-300">@@COUNT@@</div><div class="text-xs text-slate-400 mt-1">馆藏作品（部）</div></div>
        <div class="glass-panel rounded-xl border border-slate-800 p-3 text-center">
          <div class="text-2xl font-bold text-amber-300">@@ZH_WAN@@</div><div class="text-xs text-slate-400 mt-1">中文语料（万字）</div></div>
        <div class="glass-panel rounded-xl border border-slate-800 p-3 text-center">
          <div class="text-2xl font-bold text-amber-300">@@EN_WAN@@</div><div class="text-xs text-slate-400 mt-1">英文语料（万词）</div></div>
      </div>
    </div>
  </section>
  <!-- 传记与创作赏析 -->
  <section class="mt-10 grid grid-cols-1 lg:grid-cols-3 gap-6">
    <div class="glass-panel rounded-xl border border-slate-800 p-6 lg:col-span-2">
      <h3 class="text-xl font-bold text-white mb-3"><i class="fa-solid fa-book-open-reader text-amber-400 mr-2"></i>生平传记</h3>
      <p class="text-slate-300 leading-[1.9] text-[15px]">@@BIO@@</p>
      @@CREATION_HTML@@
      @@INFLUENCE_HTML@@
    </div>
    <div class="glass-panel rounded-xl border border-slate-800 p-6">
      <h3 class="text-xl font-bold text-white mb-4"><i class="fa-solid fa-hourglass-half text-amber-400 mr-2"></i>生平纪年</h3>
      <div class="max-h-[430px] overflow-y-auto pr-2">
        @@TIMELINE_HTML@@
      </div>
    </div>
  </section>

  <!-- 作者一生及作品信息图 -->
  <section class="mt-10">
    <h3 class="text-xl font-bold text-white mb-1"><i class="fa-solid fa-chart-line text-amber-400 mr-2"></i>作者一生及作品信息图</h3>
    <p class="text-slate-400 text-sm mb-4">基于馆藏语料与生平纪年自动生成；作品出版年份未收录，时间维度仅采用生卒年与生平里程碑。</p>
    <div class="grid grid-cols-1 lg:grid-cols-2 gap-6">
      <div class="glass-panel rounded-xl border border-slate-800 p-4"><h4 class="text-sm font-semibold text-slate-300 mb-2">生平时间轴</h4><div id="chart-timeline" class="chart-box"></div></div>
      <div class="glass-panel rounded-xl border border-slate-800 p-4"><h4 class="text-sm font-semibold text-slate-300 mb-2">作品体量分布（中文万字）</h4><div id="chart-volume" class="chart-box"></div></div>
      <div class="glass-panel rounded-xl border border-slate-800 p-4"><h4 class="text-sm font-semibold text-slate-300 mb-2">题材占比</h4><div id="chart-theme" class="chart-box"></div></div>
      <div class="glass-panel rounded-xl border border-slate-800 p-4"><h4 class="text-sm font-semibold text-slate-300 mb-2">双语规模对比（万字 / 万词）</h4><div id="chart-bilingual" class="chart-box"></div></div>
    </div>
  </section>

  <!-- 代表作 -->
  <section class="mt-10">
    <h3 class="text-xl font-bold text-white mb-4"><i class="fa-solid fa-star text-amber-400 mr-2"></i>代表作</h3>
    <div class="flex flex-wrap gap-2">
      @@MASTERPIECE_CHIPS@@
    </div>
  </section>

  <!-- 馆藏作品 -->
  <section class="mt-10">
    <h3 class="text-xl font-bold text-white mb-4"><i class="fa-solid fa-book-bookmark text-amber-400 mr-2"></i>馆藏作品（@@COUNT@@ 部）</h3>
    <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
      @@WORKS_HTML@@
    </div>
  </section>

  <!-- 全部作家索引 -->
  <section class="mt-10 glass-panel rounded-xl border border-slate-800 p-6">
    <h3 class="text-lg font-bold text-white mb-3"><i class="fa-solid fa-users text-amber-400 mr-2"></i>全部作家专辑索引</h3>
    <div class="flex flex-wrap gap-2">
      @@ALL_AUTHORS_LINKS@@
    </div>
  </section>

</main>
<script>
const AUTHOR_DATA = @@DATA_JSON@@;
@@PAGE_JS@@
</script>
</body>
</html>"""
# ---------------- 片段构建 ----------------

def build_timeline_html(rec):
    prof = rec["profile"]
    items = []
    if prof and prof.get("milestones"):
        for m in prof["milestones"]:
            items.append((m.get("year"), m.get("text", "")))
    else:
        # @REASON 无手写纪年时不编造事件，仅呈现公认生卒年
        if rec["birth"] is not None:
            items.append((rec["birth"], "出生"))
        if rec["death"] is not None:
            items.append((rec["death"], "逝世"))
    if not items:
        return '<p class="text-slate-500 text-sm">生平纪年暂缺。</p>'
    out = []
    for y, t in items:
        out.append('<div class="tl-item"><div class="tl-year">%s 年</div>'
                   '<div class="text-slate-300 text-sm leading-relaxed">%s</div></div>'
                   % (esc(fmt_year(y)), esc(t)))
    return "\n".join(out)


def build_works_html(rec):
    cards = []
    for w in sorted(rec["books"], key=lambda x: -(x.get("zh_chars", 0))):
        cards.append(
            '<a href="../index.html?tab=reader&book=%s" class="glass-panel rounded-xl border border-slate-800 p-4 hover:border-amber-500/50 hover:-translate-y-0.5 transition block">'
            '<div class="flex items-start justify-between gap-2">'
            '<h4 class="text-white font-semibold leading-snug">%s</h4>'
            '<i class="fa-solid fa-book-open text-amber-400/70 mt-1"></i></div>'
            '<p class="text-xs text-slate-400 mt-1 italic">%s</p>'
            '<div class="flex flex-wrap gap-1.5 mt-2">'
            '<span class="px-2 py-0.5 rounded-full text-[11px] bg-slate-800/80 border border-slate-700 text-slate-300">%s</span>'
            '<span class="px-2 py-0.5 rounded-full text-[11px] bg-slate-800/80 border border-slate-700 text-slate-300">%s</span></div>'
            '<div class="text-[11px] text-slate-500 mt-2 font-mono">中文 %s 万字 · 英文 %s 万词 · 点击进入双语阅读 →</div></a>'
            % (esc(w.get("id", "")), esc(w.get("title_zh", "")), esc(w.get("title_en", "")),
               esc(w.get("genre", "")), esc(w.get("theme", "")),
               fmt_wan(w.get("zh_chars")), fmt_wan(w.get("en_words"))))
    return "\n".join(cards)


def build_masterpiece_chips(rec):
    prof = rec["profile"]
    if prof and prof.get("masterpieces"):
        names = prof["masterpieces"]
    else:
        names = [w.get("title_zh", "") for w in
                 sorted(rec["books"], key=lambda x: -(x.get("zh_chars", 0)))[:5]]
    return "\n".join(
        '<span class="px-3 py-1.5 rounded-full text-sm bg-amber-500/10 border border-amber-500/40 text-amber-200">'
        '<i class="fa-solid fa-crown mr-1.5 text-amber-400"></i>%s</span>' % esc(n)
        for n in names if n)


def build_portrait_html(rec, url):
    initial = esc((rec["name_en"] or rec["raw"])[0])
    if not url:
        return ('<div class="portrait-fallback">%s</div>'
                '<div class="absolute bottom-0 inset-x-0 text-center text-[10px] text-slate-400 bg-slate-950/70 py-1">合集/生卒不详 · 字形头像</div>' % initial)
    return ('<img src="%s" alt="%s" '
            'onerror="this.style.display=\'none\';document.getElementById(\'portrait-fallback\').style.display=\'flex\'">'
            '<div id="portrait-fallback" class="portrait-fallback" style="display:none">%s</div>'
            % (esc(url), esc(rec["name_en"] or rec["raw"]), initial))


def build_all_authors_links(records, cur_slug):
    return "\n".join(
        '<a href="%s.html" class="px-2.5 py-1 rounded-full text-xs border transition %s">%s'
        '<span class="ml-1 text-slate-500">%d</span></a>'
        % (r["slug"],
           "bg-amber-500/15 border-amber-500/50 text-amber-200" if r["slug"] == cur_slug
           else "bg-slate-800/60 border-slate-700 text-slate-300 hover:border-amber-500/40 hover:text-amber-200",
           esc(r["raw"]), len(r["books"]))
        for r in records)
# ---------------- 页内 JS：主题切换 + ECharts 信息图 ----------------
# @REASON 专辑页独立于 app.js，需自带 toggleTheme（复用 localStorage 'world_classics_theme' 与
#         theme-light class 约定，与 index.html 主题互通）；主题切换后图表需重绘以更新文字/配色。
PAGE_JS = r"""
function toggleTheme(){
  var light = !document.documentElement.classList.contains('theme-light');
  document.documentElement.classList.toggle('theme-light', light);
  document.body.classList.toggle('theme-light', light);
  localStorage.setItem('world_classics_theme', light ? 'light' : 'dark');
  var icon = document.getElementById('theme-icon');
  if (icon) icon.className = light ? 'fa-solid fa-moon text-indigo-500' : 'fa-solid fa-sun text-amber-400';
  renderCharts();
}
(function(){
  if (document.documentElement.classList.contains('theme-light')) {
    document.body.classList.add('theme-light');
    var icon = document.getElementById('theme-icon');
    if (icon) icon.className = 'fa-solid fa-moon text-indigo-500';
  }
})();

var CHARTS = {};
function isLight(){ return document.documentElement.classList.contains('theme-light'); }
function themeColors(){
  return isLight()
    ? { text:'#334155', sub:'#64748b', axis:'#cbd5e1', line:'#94a3b8',
        pie:['#d97706','#0ea5e9','#8b5cf6','#10b981','#ef4444','#f59e0b','#6366f1','#14b8a6'] }
    : { text:'#e2e8f0', sub:'#94a3b8', axis:'#475569', line:'#64748b',
        pie:['#f59e0b','#38bdf8','#a78bfa','#34d399','#f87171','#fbbf24','#818cf8','#2dd4bf'] };
}
function yAxisFmt(v){ return v < 0 ? '前' + (-v) : '' + v; }

function renderCharts(){
  var c = themeColors();
  var D = AUTHOR_DATA;
  Object.keys(CHARTS).forEach(function(k){ if (CHARTS[k]) { CHARTS[k].dispose(); CHARTS[k] = null; } });

  // 1. 生平时间轴：生卒跨度 markArea + 里程碑散点（支持公元前负年份）
  var tlEl = document.getElementById('chart-timeline');
  if (tlEl) {
    CHARTS.tl = echarts.init(tlEl);
    var pts = (D.milestones || []).map(function(m){ return [m.year, 1, m.text]; });
    var minV = Math.min.apply(null, [D.birth, D.death].concat(pts.map(function(p){return p[0];})).filter(function(v){return v!=null;}));
    var maxV = Math.max.apply(null, [D.birth, D.death].concat(pts.map(function(p){return p[0];})).filter(function(v){return v!=null;}));
    if (!isFinite(minV)) { minV = 0; maxV = 1; }
    var span = maxV - minV || 10;
    CHARTS.tl.setOption({
      tooltip: { trigger:'item', formatter: function(p){
        if (p.seriesType === 'scatter') return yAxisFmt(p.data[0]) + ' 年<br/>' + p.data[2];
        return p.name; } },
      grid: { left:50, right:30, top:40, bottom:40 },
      xAxis: { type:'value', min: Math.floor(minV - span*0.08), max: Math.ceil(maxV + span*0.08),
        axisLabel: { color:c.sub, formatter: yAxisFmt }, axisLine:{ lineStyle:{ color:c.axis } },
        splitLine:{ lineStyle:{ color: isLight()?'#e2e8f0':'#1e293b' } } },
      yAxis: { type:'value', min:0, max:2, show:false },
      series: [
        { type:'line', data:[], markArea: (D.birth!=null && D.death!=null) ? {
            itemStyle:{ color: isLight()?'rgba(245,158,11,.18)':'rgba(245,158,11,.12)' },
            label:{ color:c.sub, formatter:'生卒跨度' },
            data:[[{ xAxis:D.birth, name:'生卒跨度' },{ xAxis:D.death }]] } : undefined },
        { type:'scatter', data: pts, symbolSize: 16,
          itemStyle:{ color:'#f59e0b', borderColor: isLight()?'#fff':'#0f172a', borderWidth:2 },
          label:{ show:true, position:'top', color:c.text, fontSize:11,
            formatter: function(p){ return yAxisFmt(p.data[0]); } } }
      ]
    });
  }

  // 2. 作品体量分布（横向 bar，中文万字）
  var volEl = document.getElementById('chart-volume');
  if (volEl) {
    CHARTS.vol = echarts.init(volEl);
    var top = (D.works || []).slice().sort(function(a,b){ return b.zh_chars - a.zh_chars; }).slice(0, 8).reverse();
    CHARTS.vol.setOption({
      tooltip: { trigger:'axis', axisPointer:{ type:'shadow' },
        formatter: function(ps){ var p = ps[0]; return p.name + '<br/>中文 ' + p.value + ' 万字'; } },
      grid: { left:10, right:50, top:10, bottom:25, containLabel:true },
      xAxis: { type:'value', axisLabel:{ color:c.sub }, splitLine:{ lineStyle:{ color: isLight()?'#e2e8f0':'#1e293b' } } },
      yAxis: { type:'category', data: top.map(function(w){ return w.title_zh.length > 9 ? w.title_zh.slice(0,9)+'…' : w.title_zh; }),
        axisLabel:{ color:c.text }, axisLine:{ lineStyle:{ color:c.axis } } },
      series: [{ type:'bar', data: top.map(function(w){ return Math.round(w.zh_chars/1000)/10; }),
        barMaxWidth: 22, itemStyle:{ color:'#f59e0b', borderRadius:[0,6,6,0] },
        label:{ show:true, position:'right', color:c.sub, fontSize:11 } }]
    });
  }

  // 3. 题材占比（pie）
  var thEl = document.getElementById('chart-theme');
  if (thEl) {
    CHARTS.th = echarts.init(thEl);
    CHARTS.th.setOption({
      color: c.pie,
      tooltip: { trigger:'item', formatter:'{b}<br/>{c} 部（{d}%）' },
      legend: { bottom:0, textStyle:{ color:c.sub } },
      series: [{ type:'pie', radius:['38%','66%'], center:['50%','45%'],
        label:{ color:c.text, formatter:'{b}\n{d}%' },
        data: (D.themes || []).map(function(t){ return { name:t[0], value:t[1] }; }),
        itemStyle:{ borderColor: isLight()?'#f8fafc':'#0f172a', borderWidth:2 } }]
    });
  }

  // 4. 双语规模对比（分组 bar）
  var biEl = document.getElementById('chart-bilingual');
  if (biEl) {
    CHARTS.bi = echarts.init(biEl);
    var top2 = (D.works || []).slice().sort(function(a,b){ return b.zh_chars - a.zh_chars; }).slice(0, 6);
    CHARTS.bi.setOption({
      tooltip: { trigger:'axis', axisPointer:{ type:'shadow' } },
      legend: { textStyle:{ color:c.sub }, top:0 },
      grid: { left:10, right:20, top:36, bottom:5, containLabel:true },
      xAxis: { type:'category', data: top2.map(function(w){ return w.title_zh.length > 6 ? w.title_zh.slice(0,6)+'…' : w.title_zh; }),
        axisLabel:{ color:c.text, interval:0, rotate:18, fontSize:10 }, axisLine:{ lineStyle:{ color:c.axis } } },
      yAxis: { type:'value', axisLabel:{ color:c.sub }, splitLine:{ lineStyle:{ color: isLight()?'#e2e8f0':'#1e293b' } } },
      series: [
        { name:'中文（万字）', type:'bar', barMaxWidth:18, itemStyle:{ color:'#f59e0b', borderRadius:[4,4,0,0] },
          data: top2.map(function(w){ return Math.round(w.zh_chars/1000)/10; }) },
        { name:'英文（万词）', type:'bar', barMaxWidth:18, itemStyle:{ color:'#38bdf8', borderRadius:[4,4,0,0] },
          data: top2.map(function(w){ return Math.round(w.en_words/1000)/10; }) }
      ]
    });
  }
}
renderCharts();
window.addEventListener('resize', function(){
  Object.keys(CHARTS).forEach(function(k){ if (CHARTS[k]) CHARTS[k].resize(); });
});
"""
# ---------------- 单页渲染 ----------------

def auto_bio(rec):
    """@REASON 无手写档案的作家只用馆藏数据组织简介，不虚构生平"""
    genre_txt = "、".join(g for g, _ in rec["genres"][:3]) or "多种文类"
    theme_txt = "、".join(t for t, _ in rec["themes"][:3]) or "多种题材"
    forms_txt = "、".join(rec["forms"][:2]) or "文学作品"
    return ("本页为数据型专辑页。%s%s创作涉及%s。"
            "本站收录其作品 %d 部（%s），题材涵盖%s，"
            "合计中文语料约 %s 万字、英文语料约 %s 万词。"
            "编辑部手写传记与赏析尚未覆盖该作家，作品原文与双语对照均可点击下方卡片进入阅读。"
            % (esc(rec["raw"]), ("（%s）" % esc(rec["name_en"])) if rec["name_en"] else "",
               esc(genre_txt), len(rec["books"]), esc(forms_txt), esc(theme_txt),
               fmt_wan(rec["zh_total"]), fmt_wan(rec["en_total"])))


def render_bio_html(rec):
    """@REASON 生平和创作渲染：优先手写档案 bio（单段）；无档案则用百科/Wikipedia 抓取原文，
         按段落渲染并折叠超长内容，标注来源（绝不编造，抓不到走 auto_bio）。"""
    prof = rec["profile"]
    if prof and prof.get("bio"):
        return '<p class="text-slate-300 leading-[1.9] text-[15px]">%s</p>' % esc(prof["bio"])
    enr = rec.get("enriched")
    if enr and enr.get("bio"):
        paras = [p.strip() for p in enr["bio"].split("\n") if p.strip()]
        if not paras:
            return ""
        def render(p):
            return '<p class="text-slate-300 leading-[1.9] text-[15px] mb-3">%s</p>' % esc(p)
        head = render(paras[0])
        src = (enr.get("source") or "zh.wikipedia").replace("zh.wikipedia", "维基百科").replace("en.wikipedia", "维基百科")
        wiki_t = enr.get("wiki_title") or ""
        if len(paras) > 1:
            rest = "".join(render(p) for p in paras[1:])
            more = ('<details class="group mt-3"><summary class="cursor-pointer text-sm font-semibold '
                     'text-amber-400/90 hover:text-amber-300 transition">'
                     '<i class="fa-solid fa-chevron-right text-[10px] mr-1.5 transition group-open:rotate-90"></i>'
                     '展开全文（%d 段生平详情）</summary><div class="mt-3 space-y-3">%s</div></details>'
                     % (len(paras) - 1, rest))
        else:
            more = ""
        cite = ('<p class="text-[11px] text-slate-500 mt-3 pt-3 border-t border-slate-700/60">'
                 '<i class="fa-solid fa-book-open mr-1"></i>生平资料引自%s词条'
                 '%s</p>' % (src, ('「%s」' % esc(wiki_t)) if wiki_t else ""))
        return head + more + cite
    return ""


def render_page(rec, all_records):
    prof = rec["profile"]
    quote = (prof or {}).get("quote") or FALLBACK_QUOTE
    bio_html = render_bio_html(rec)
    if not bio_html:  # @REASON 抓不到任何资料时退回馆藏数据型简介
        bio_html = '<p class="text-slate-300 leading-[1.9] text-[15px]">%s</p>' % esc(auto_bio(rec))

    creation_html = ""
    if prof and prof.get("creation"):
        creation_html = ('<h3 class="text-xl font-bold text-white mt-6 mb-3">'
                         '<i class="fa-solid fa-pen-nib text-amber-400 mr-2"></i>创作赏析</h3>'
                         '<p class="text-slate-300 leading-[1.9] text-[15px]">%s</p>' % esc(prof["creation"]))
    influence_html = ""
    if prof and prof.get("influence"):
        influence_html = ('<h3 class="text-xl font-bold text-white mt-6 mb-3">'
                          '<i class="fa-solid fa-earth-europe text-amber-400 mr-2"></i>影响与地位</h3>'
                          '<p class="text-slate-300 leading-[1.9] text-[15px]">%s</p>' % esc(prof["influence"]))

    epoch = (prof or {}).get("epoch") or (rec["books"][0].get("epoch", "古典至近现代") if rec["books"] else "古典至近现代")
    region = (prof or {}).get("region") or (rec["books"][0].get("region", "世界文学") if rec["books"] else "世界文学")
    genre_txt = (prof or {}).get("genre") or "、".join(g for g, _ in rec["genres"][:2])

    url = portrait_url(rec["name_en"], (prof or {}).get("portrait_hint"), rec["birth"], rec["death"], rec["gender"])
    # @REASON 优先真实画像：Wikipedia 缩略图 / 本地生成，避免 text_to_image 浏览器 403 导致的"无画像"
    portrait = resolve_portrait(rec)

    data_json = json.dumps({
        "name_zh": rec["raw"], "name_en": rec["name_en"], "years": rec["years"],
        "birth": rec["birth"], "death": rec["death"],
        "milestones": (prof or {}).get("milestones", []),
        "themes": rec["themes"],
        "works": [{"id": w.get("id", ""), "title_zh": w.get("title_zh", ""),
                   "zh_chars": w.get("zh_chars", 0), "en_words": w.get("en_words", 0)}
                  for w in rec["books"]],
    }, ensure_ascii=False)

    author_options = "\n".join(
        '<option value="%s" %s>%s（%d）</option>'
        % (r["slug"], "selected" if r["slug"] == rec["slug"] else "", esc(r["raw"]), len(r["books"]))
        for r in sorted(all_records, key=lambda x: (-len(x["books"]), x["raw"])))

    reps = {
        "@@CSS_VER@@": CSS_VER,
        "@@NAME_ZH@@": esc(rec["raw"]),
        "@@NAME_EN@@": esc(rec["name_en"] or "—"),
        "@@YEARS@@": esc(rec["years"]),
        "@@EPOCH@@": esc(epoch),
        "@@REGION@@": esc(region),
        "@@GENRE@@": esc(genre_txt),
        "@@QUOTE@@": esc(quote),
        "@@COUNT@@": str(len(rec["books"])),
        "@@ZH_WAN@@": str(fmt_wan(rec["zh_total"])),
        "@@EN_WAN@@": str(fmt_wan(rec["en_total"])),
        "@@PORTRAIT_HTML@@": build_portrait_html(rec, portrait["url"]),
        "@@BIO@@": bio_html,
        "@@CREATION_HTML@@": creation_html,
        "@@INFLUENCE_HTML@@": influence_html,
        "@@TIMELINE_HTML@@": build_timeline_html(rec),
        "@@MASTERPIECE_CHIPS@@": build_masterpiece_chips(rec),
        "@@WORKS_HTML@@": build_works_html(rec),
        "@@ALL_AUTHORS_LINKS@@": build_all_authors_links(all_records, rec["slug"]),
        "@@AUTHOR_OPTIONS@@": author_options,
        "@@DATA_JSON@@": data_json,
        "@@PAGE_JS@@": PAGE_JS,
    }
    html = TEMPLATE
    for k, v in reps.items():
        html = html.replace(k, v)
    out_path = os.path.join(AUTHORS_DIR, "%s.html" % rec["slug"])
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(html)
    return out_path


for rec in author_records:
    render_page(rec, author_records)

print("generated %d author pages -> %s" % (len(author_records), AUTHORS_DIR))
print("css version: %s" % CSS_VER)
