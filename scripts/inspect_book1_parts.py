import zipfile
import re
from bs4 import BeautifulSoup

epub_path = 'books/企鹅经典：小黑书（中英双语·全五辑）荷马 巴尔扎克 尼采 马克思 普希金 歌德 等.epub'

with zipfile.ZipFile(epub_path, 'r') as zf:
    # Read part0003 ~ part0021
    print("=== Book 1: 贝尔科洛蕾夫人与神父 files ===")
    for p_id in range(3, 22):
        fn = f"OEBPS/Text/part{p_id:04d}.xhtml"
        raw = zf.read(fn).decode('utf-8', errors='ignore')
        # Title or first 100 chars
        soup = BeautifulSoup(raw, 'html.parser')
        h = soup.find(['h1', 'h2', 'h3', 'title'])
        htxt = h.get_text().strip() if h else 'No Header'
        p_count = len(soup.find_all('p'))
        text_len = len(soup.get_text().strip())
        print(f"  {fn}: header='{htxt[:30]}' | p_count={p_count} | text_len={text_len}")
