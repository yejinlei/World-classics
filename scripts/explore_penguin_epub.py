import os
import zipfile
import xml.etree.ElementTree as ET
import re

epub_path = 'books/企鹅经典：小黑书（中英双语·全五辑）荷马 巴尔扎克 尼采 马克思 普希金 歌德 等.epub'

with zipfile.ZipFile(epub_path, 'r') as zf:
    namelist = zf.namelist()
    
    # Find toc or nav
    toc_files = [n for n in namelist if 'toc' in n.lower() or 'nav' in n.lower()]
    print("TOC candidates:", toc_files)
    
    # Read toc.ncx if exists
    for tf in toc_files:
        if tf.endswith('.ncx'):
            print(f"--- Reading {tf} ---")
            raw = zf.read(tf).decode('utf-8', errors='ignore')
            # Extract navPoints
            nav_matches = re.findall(r'<navLabel>\s*<text>(.*?)</text>\s*</navLabel>\s*<content src="(.*?)"', raw, re.DOTALL)
            print(f"Found {len(nav_matches)} navPoints in {tf}:")
            for text, src in nav_matches[:30]:
                print(f"  {text.strip()} -> {src}")
            break
