import os
import zipfile
import xml.etree.ElementTree as ET

base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
books_dir = os.path.join(base_dir, "books")

target_dir = None
for d in os.listdir(books_dir):
    if "外研社" in d:
        target_dir = os.path.join(books_dir, d)
        break

epubs = []
for root, dirs, files in os.walk(target_dir):
    for f in files:
        if f.lower().endswith(".epub") and "大套装" not in f:
            epubs.append(os.path.join(root, f))

for ep in epubs:
    print(f"\nAnalyzing: {os.path.basename(ep)}")
    with zipfile.ZipFile(ep, 'r') as z:
        for name in z.namelist():
            if name.endswith("toc.ncx"):
                root = ET.fromstring(z.read(name))
                top_navs = root.find("{http://www.daisy.org/z3986/2005/ncx/}navMap").findall("{http://www.daisy.org/z3986/2005/ncx/}navPoint")
                print(f"Total top navPoints: {len(top_navs)}")
                # inspect first 3 books
                for np in top_navs[1:4]:
                    t = np.find(".//{http://www.daisy.org/z3986/2005/ncx/}text").text.strip()
                    c = np.find(".//{http://www.daisy.org/z3986/2005/ncx/}content").attrib.get("src")
                    subs = np.findall("{http://www.daisy.org/z3986/2005/ncx/}navPoint")
                    print(f"  Book: {t} (src: {c}, sub_navPoints: {len(subs)})")
                    for sub in subs[:3]:
                        st = sub.find(".//{http://www.daisy.org/z3986/2005/ncx/}text").text.strip()
                        sc = sub.find(".//{http://www.daisy.org/z3986/2005/ncx/}content").attrib.get("src")
                        print(f"    - {st} -> {sc}")
                break
