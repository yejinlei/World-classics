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

print(f"Found {len(epubs)} EPUB files.")

for ep_idx, ep_path in enumerate(epubs, 1):
    fname = os.path.basename(ep_path)
    print(f"\n================ [{ep_idx}/4] {fname} ({os.path.getsize(ep_path)/1024/1024:.2f} MB) ================")
    with zipfile.ZipFile(ep_path, 'r') as z:
        # Check container
        try:
            container_xml = z.read("META-INF/container.xml")
            root = ET.fromstring(container_xml)
            rootfile_path = root.find(".//{urn:oasis:names:tc:opendocument:xmlns:container}rootfile").attrib["full-path"]
            opf_dir = os.path.dirname(rootfile_path)
            opf_content = z.read(rootfile_path)
            opf_root = ET.fromstring(opf_content)
            
            # Find TOC
            toc_id = opf_root.find(".//{http://www.idpf.org/2007/opf}spine").attrib.get("toc")
            manifest = {item.attrib['id']: item.attrib for item in opf_root.findall(".//{http://www.idpf.org/2007/opf}item")}
            
            toc_full_path = None
            if toc_id and toc_id in manifest:
                toc_href = manifest[toc_id]['href']
                toc_full_path = os.path.normpath(os.path.join(opf_dir, toc_href)).replace('\\', '/')
            elif "OEBPS/toc.ncx" in z.namelist():
                toc_full_path = "OEBPS/toc.ncx"
            elif "toc.ncx" in z.namelist():
                toc_full_path = "toc.ncx"
                
            print(f"OPF: {rootfile_path}, TOC: {toc_full_path}")
            
            if toc_full_path and toc_full_path in z.namelist():
                toc_content = z.read(toc_full_path)
                toc_root = ET.fromstring(toc_content)
                top_navs = toc_root.find("{http://www.daisy.org/z3986/2005/ncx/}navMap").findall("{http://www.daisy.org/z3986/2005/ncx/}navPoint")
                print(f"Top-level Nav Points count: {len(top_navs)}")
                for i, np in enumerate(top_navs[:10]):
                    text_el = np.find(".//{http://www.daisy.org/z3986/2005/ncx/}text")
                    content_el = np.find(".//{http://www.daisy.org/z3986/2005/ncx/}content")
                    title = text_el.text if text_el is not None else "Unknown"
                    src = content_el.attrib.get('src') if content_el is not None else ""
                    sub_points = np.findall("{http://www.daisy.org/z3986/2005/ncx/}navPoint")
                    print(f"  [{i+1:02d}] {title} (src: {src}, children: {len(sub_points)})")
                if len(top_navs) > 10:
                    print(f"  ... and {len(top_navs)-10} more top-level entries.")
        except Exception as e:
            print(f"Error inspecting {fname}: {e}")
