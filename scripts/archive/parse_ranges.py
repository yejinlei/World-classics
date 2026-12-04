import zipfile
import re
import json

epub_path = 'books/企鹅经典：小黑书（中英双语·全五辑）荷马 巴尔扎克 尼采 马克思 普希金 歌德 等.epub'

with zipfile.ZipFile(epub_path, 'r') as zf:
    ncx = zf.read('OEBPS/toc.ncx').decode('utf-8', errors='ignore')

# Match navPoint id="...", text, content src="..."
# We want the main numbered books
matches = re.findall(r'<navPoint[^>]*id="([^"]+)"[^>]*>\s*<navLabel>\s*<text>(.*?)</text>\s*</navLabel>\s*<content src="(Text/part\d+\.xhtml)[^"]*"', ncx)

numbered_books = []
for np_id, label, src in matches:
    label = label.strip()
    m = re.match(r'^(\d{2})\s+(.*)', label)
    if m:
        book_num = int(m.group(1))
        title = m.group(2).strip()
        part_num = int(re.search(r'part(\d+)', src).group(1))
        numbered_books.append({
            'num': book_num,
            'title': title,
            'start_part': part_num,
            'src': src
        })

# Total parts in epub
part_files = [f for f in zipfile.ZipFile(epub_path).namelist() if f.startswith('OEBPS/Text/part') and f.endswith('.xhtml')]
max_part = max([int(re.search(r'part(\d+)', f).group(1)) for f in part_files])
print(f"Max part number in EPUB: {max_part}")

for i in range(len(numbered_books)):
    if i < len(numbered_books) - 1:
        numbered_books[i]['end_part'] = numbered_books[i+1]['start_part'] - 1
    else:
        numbered_books[i]['end_part'] = max_part

print(f"Parsed {len(numbered_books)} books with part ranges:")
for b in numbered_books[:10]:
    print(f"  [{b['num']:02d}] {b['title']}: part{b['start_part']:04d} ~ part{b['end_part']:04d}")

with open('data/penguin_ranges.json', 'w', encoding='utf-8') as f:
    json.dump(numbered_books, f, ensure_ascii=False, indent=2)
