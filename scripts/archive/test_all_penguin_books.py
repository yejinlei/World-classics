import zipfile
import re
from bs4 import BeautifulSoup
import json

epub_path = 'books/企鹅经典：小黑书（中英双语·全五辑）荷马 巴尔扎克 尼采 马克思 普希金 歌德 等.epub'

with open('data/penguin_ranges.json', 'r', encoding='utf-8') as f:
    ranges = json.load(f)

# Duplicate titles to skip
SKIP_TITLES = {"萎缩的胳膊", "蛇蝎美人", "伊凡·伊里奇之死", "掀开的面纱"}

def is_noise_part(soup, raw_text):
    text = soup.get_text().strip()
    if len(text) < 350:
        return True
    # Blacklist patterns in headers or text
    h = soup.find(['h1', 'h2', 'h3', 'title'])
    htxt = h.get_text().strip() if h else ""
    if any(k in htxt for k in ['封面', '书名页', '版权页', '品牌页', '目录', '文前辅文', 'Preface', 'Follow Penguin', '继续阅读', '企鹅兰登']):
        return True
    if any(k in text[:200] for k in ['Penguin Random House eBooks Copyright', '关注企鹅兰登', 'Penguin Style Template']):
        return True
    return False

def count_chinese_chars(text):
    return len(re.findall(r'[\u4e00-\u9fa5]', text))

results = []
with zipfile.ZipFile(epub_path, 'r') as zf:
    for item in ranges:
        title = item['title']
        if title in SKIP_TITLES:
            continue
            
        sp = item['start_part']
        ep = item['end_part']
        
        zh_chapters = []
        en_chapters = []
        
        for p in range(sp, ep + 1):
            fn = f"OEBPS/Text/part{p:04d}.xhtml"
            try:
                raw = zf.read(fn).decode('utf-8', errors='ignore')
            except KeyError:
                continue
            soup = BeautifulSoup(raw, 'html.parser')
            if is_noise_part(soup, raw):
                continue
                
            text = soup.get_text().strip()
            h = soup.find(['h1', 'h2', 'h3'])
            htxt = h.get_text().strip() if h else f"Part {p}"
            # Extract paragraphs
            p_list = []
            for p_tag in soup.find_all('p'):
                ptxt = re.sub(r'\s+', ' ', p_tag.get_text().strip())
                if ptxt and len(ptxt) > 2 and not any(k in ptxt for k in ['关注企鹅兰登', 'Penguin Random House']):
                    p_list.append(ptxt)
                    
            if not p_list:
                continue
                
            zh_chars = count_chinese_chars(text)
            if zh_chars > 100:
                zh_chapters.append({'part': p, 'title': htxt, 'p_count': len(p_list), 'paragraphs': p_list})
            else:
                en_chapters.append({'part': p, 'title': htxt, 'p_count': len(p_list), 'paragraphs': p_list})
                
        results.append({
            'num': item['num'],
            'title': title,
            'zh_count': len(zh_chapters),
            'en_count': len(en_chapters),
            'zh_parts': [c['part'] for c in zh_chapters],
            'en_parts': [c['part'] for c in en_chapters]
        })

print(f"Tested {len(results)} books.")
for r in results[:15]:
    status = "OK (Balanced)" if r['zh_count'] == r['en_count'] else f"Diff ({r['zh_count']} vs {r['en_count']})"
    print(f"  [{r['num']:02d}] 《{r['title']}》: ZH={r['zh_count']} ch, EN={r['en_count']} ch -> {status}")
