import os
import zipfile
import xml.etree.ElementTree as ET

books_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "books")
epub_path = os.path.join(books_dir, "双语译林文库 世界名著(108册) 毛姆 海明威 麦卡勒斯 等.epub")

with zipfile.ZipFile(epub_path, 'r') as z:
    toc_content = z.read("OEBPS/toc.ncx")
    toc_root = ET.fromstring(toc_content)
    top_navs = toc_root.find("{http://www.daisy.org/z3986/2005/ncx/}navMap").findall("{http://www.daisy.org/z3986/2005/ncx/}navPoint")
    
    # Check Little Women (navPoint 1) and Moon and Sixpence (navPoint 2)
    for idx in [1, 2]:
        np = top_navs[idx]
        title = np.find(".//{http://www.daisy.org/z3986/2005/ncx/}text").text
        src = np.find(".//{http://www.daisy.org/z3986/2005/ncx/}content").attrib.get('src')
        print(f"\n================ Book {idx}: {title} (src: {src}) ================")
        
        children = np.findall("{http://www.daisy.org/z3986/2005/ncx/}navPoint")
        print(f"Children count: {len(children)}")
        for c in children[:15]:
            c_title = c.find(".//{http://www.daisy.org/z3986/2005/ncx/}text").text
            c_src = c.find(".//{http://www.daisy.org/z3986/2005/ncx/}content").attrib.get('src')
            sub_c = c.findall("{http://www.daisy.org/z3986/2005/ncx/}navPoint")
            print(f"  - {c_title} (src: {c_src}, subs: {len(sub_c)})")
            if sub_c:
                for sc in sub_c[:5]:
                    sc_title = sc.find(".//{http://www.daisy.org/z3986/2005/ncx/}text").text
                    sc_src = sc.find(".//{http://www.daisy.org/z3986/2005/ncx/}content").attrib.get('src')
                    print(f"      * {sc_title} ({sc_src})")
                    
    # Read text sample of Little Women first few parts
    print("\n--- Sample content of part0001.xhtml ---")
    content_0001 = z.read("OEBPS/Text/part0001.xhtml").decode('utf-8', errors='ignore')
    print(content_0001[:800])
    
    print("\n--- Sample content of part0002.xhtml ---")
    content_0002 = z.read("OEBPS/Text/part0002.xhtml").decode('utf-8', errors='ignore')
    print(content_0002[:800])
