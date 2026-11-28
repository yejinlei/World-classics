import os
import zipfile
import re

books_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "books")
epub_path = os.path.join(books_dir, "双语译林文库 世界名著(108册) 毛姆 海明威 麦卡勒斯 等.epub")

with zipfile.ZipFile(epub_path, 'r') as z:
    for p in ["part0104.xhtml", "part0160.xhtml", "part0165.xhtml"]:
        name = f"OEBPS/Text/{p}"
        if name in z.namelist():
            raw = z.read(name).decode('utf-8', errors='ignore')
            print(f"=== {p} ({len(raw)} chars) ===")
            print(raw[:1200])
            print("...")
