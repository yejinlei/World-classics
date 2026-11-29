import os
import zipfile
import re
import json

epub_path = 'books/企鹅经典：小黑书（中英双语·全五辑）荷马 巴尔扎克 尼采 马克思 普希金 歌德 等.epub'

with zipfile.ZipFile(epub_path, 'r') as zf:
    raw_ncx = zf.read('OEBPS/toc.ncx').decode('utf-8', errors='ignore')

# Extract top level navPoints or match patterns like '01 ...', '02 ...'
# Let's inspect navPoint hierarchy
nav_points = re.findall(r'<navPoint[^>]*>.*?<navLabel>\s*<text>(.*?)</text>\s*</navLabel>\s*<content src="(.*?)"', raw_ncx, re.DOTALL)

# Let's see all entries that start with digits or are book titles
book_entries = []
for label, src in nav_points:
    label_s = label.strip()
    # Matches like "01 ...", "10 ...", or "辑"
    if re.match(r'^\d{2}\s+', label_s):
        book_entries.append((label_s, src))

print(f"Total numbered book entries found: {len(book_entries)}")
for b in book_entries:
    print(b[0], "-->", b[1])

# Load existing 302 books
with open('data/books_web.json', 'r', encoding='utf-8') as f:
    existing_books = json.load(f)['books']

existing_titles = {b['title_zh'].strip() for b in existing_books}
print(f"Existing books count in database: {len(existing_titles)}")
