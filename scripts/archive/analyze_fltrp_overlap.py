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
        if f.lower().endswith(".epub"):
            epubs.append(os.path.join(root, f))

catalog_by_file = {}

for ep_path in epubs:
    fname = os.path.basename(ep_path)
    with zipfile.ZipFile(ep_path, 'r') as z:
        for name in z.namelist():
            if name.endswith("toc.ncx"):
                toc_content = z.read(name)
                toc_root = ET.fromstring(toc_content)
                top_navs = toc_root.find("{http://www.daisy.org/z3986/2005/ncx/}navMap").findall("{http://www.daisy.org/z3986/2005/ncx/}navPoint")
                titles = []
                for np in top_navs:
                    t = np.find(".//{http://www.daisy.org/z3986/2005/ncx/}text").text.strip()
                    if t != "总目录":
                        titles.append(t)
                catalog_by_file[fname] = titles
                break

print("=== Book Count Per Series ===")
all_unique_titles = set()
for fname, titles in catalog_by_file.items():
    print(f"{fname[:35]}... : {len(titles)} books")
    all_unique_titles.update(titles)

print(f"\nTotal distinct book titles across all 4 files: {len(all_unique_titles)}")

# Check overlap matrix
file_keys = list(catalog_by_file.keys())
for i in range(len(file_keys)):
    for j in range(i+1, len(file_keys)):
        f1, f2 = file_keys[i], file_keys[j]
        s1 = set(catalog_by_file[f1])
        s2 = set(catalog_by_file[f2])
        common = s1.intersection(s2)
        print(f"Overlap between [{f1[:20]}] and [{f2[:20]}]: {len(common)} books")
