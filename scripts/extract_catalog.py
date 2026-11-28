import os
import json
import zipfile
import re
import xml.etree.ElementTree as ET

books_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "books")
epub_path = os.path.join(books_dir, "双语译林文库 世界名著(108册) 毛姆 海明威 麦卡勒斯 等.epub")

def extract_catalog():
    with zipfile.ZipFile(epub_path, 'r') as z:
        toc_content = z.read("OEBPS/toc.ncx")
        toc_root = ET.fromstring(toc_content)
        top_navs = toc_root.find("{http://www.daisy.org/z3986/2005/ncx/}navMap").findall("{http://www.daisy.org/z3986/2005/ncx/}navPoint")
        
        books = []
        # Index 0 is "总目录", 1..108 are the actual books
        for idx in range(1, len(top_navs)):
            np = top_navs[idx]
            title = np.find(".//{http://www.daisy.org/z3986/2005/ncx/}text").text.strip()
            src = np.find(".//{http://www.daisy.org/z3986/2005/ncx/}content").attrib.get('src', '')
            
            # Recursive function to gather all chapters under this book
            def get_sub_navs(nav_elem):
                res = []
                for sub_np in nav_elem.findall("{http://www.daisy.org/z3986/2005/ncx/}navPoint"):
                    sub_title = sub_np.find(".//{http://www.daisy.org/z3986/2005/ncx/}text").text.strip()
                    sub_src = sub_np.find(".//{http://www.daisy.org/z3986/2005/ncx/}content").attrib.get('src', '')
                    sub_children = get_sub_navs(sub_np)
                    res.append({
                        "title": sub_title,
                        "src": sub_src,
                        "children": sub_children
                    })
                return res
            
            sub_chapters = get_sub_navs(np)
            
            # Determine start part
            match = re.search(r'part(\d+)\.xhtml', src)
            start_part = int(match.group(1)) if match else None
            
            books.append({
                "book_id": idx,
                "title": title,
                "src": src,
                "start_part": start_part,
                "chapter_count": len(sub_chapters),
                "chapters": sub_chapters
            })
            
        # Determine end_part for each book based on the next book's start_part
        for i in range(len(books)):
            if i < len(books) - 1:
                books[i]["end_part"] = books[i+1]["start_part"] - 1
            else:
                books[i]["end_part"] = 6087 # Total spine length - 1 approx
            books[i]["part_range"] = f"part{books[i]['start_part']:04d} - part{books[i]['end_part']:04d}"
            
        out_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")
        os.makedirs(out_dir, exist_ok=True)
        catalog_path = os.path.join(out_dir, "catalog.json")
        with open(catalog_path, 'w', encoding='utf-8') as f:
            json.dump(books, f, ensure_ascii=False, indent=2)
            
        print(f"Successfully generated catalog: {catalog_path}")
        print(f"Total books parsed: {len(books)}")
        for b in books[:10]:
            print(f"Book {b['book_id']:03d}: {b['title']} [{b['part_range']}] (Top chapters: {b['chapter_count']})")
        print(f"... and {len(books)-10} more books.")

if __name__ == "__main__":
    extract_catalog()
