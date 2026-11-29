import zipfile
import re
from bs4 import BeautifulSoup
import json

epub_path = 'books/企鹅经典：小黑书（中英双语·全五辑）荷马 巴尔扎克 尼采 马克思 普希金 歌德 等.epub'

def extract_paragraphs_from_xhtml(raw_html):
    soup = BeautifulSoup(raw_html, 'html.parser')
    # Remove script, style, comments
    for s in soup(['script', 'style']):
        s.extract()
    
    # Check headers
    h = soup.find(['h1', 'h2', 'h3'])
    title = h.get_text().strip() if h else ""
    
    paragraphs = []
    for p in soup.find_all('p'):
        text = p.get_text().strip()
        # Clean whitespaces
        text = re.sub(r'\s+', ' ', text)
        if text and len(text) > 2: # Filter noise
            # Skip advertisement or publisher lines
            if any(k in text for k in ['关注企鹅兰登', 'Penguin Random House', 'All rights reserved', 'ISBN']):
                continue
            paragraphs.append(text)
            
    return title, paragraphs

# Test Book 2: 泄密的心 (part0023 ~ part0039)
with zipfile.ZipFile(epub_path, 'r') as zf:
    # 中文 chapters: part0030, part0031, part0032
    # 英文 chapters: part0035, part0036, part0037
    zh_parts = [30, 31, 32]
    en_parts = [35, 36, 37]
    
    for zp, ep in zip(zh_parts, en_parts):
        raw_zh = zf.read(f"OEBPS/Text/part{zp:04d}.xhtml").decode('utf-8', errors='ignore')
        raw_en = zf.read(f"OEBPS/Text/part{ep:04d}.xhtml").decode('utf-8', errors='ignore')
        
        zh_title, zh_p = extract_paragraphs_from_xhtml(raw_zh)
        en_title, en_p = extract_paragraphs_from_xhtml(raw_en)
        
        print(f"Chapter: ZH='{zh_title}' ({len(zh_p)}p) <--> EN='{en_title}' ({len(en_p)}p)")
        if zh_p and en_p:
            print("  ZH P1:", zh_p[0][:50])
            print("  EN P1:", en_p[0][:50])
