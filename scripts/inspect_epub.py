import os
import sys
import zipfile
import xml.etree.ElementTree as ET

# Find epub file in books directory
books_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "books")
epub_files = [f for f in os.listdir(books_dir) if f.endswith(".epub")]
if not epub_files:
    print(f"No epub found in {books_dir}")
    sys.exit(1)

epub_path = os.path.join(books_dir, epub_files[0])
print(f"Opening EPUB: {epub_path} ({os.path.getsize(epub_path)} bytes)")

with zipfile.ZipFile(epub_path, 'r') as z:
    file_list = z.namelist()
    print(f"Total files in zip: {len(file_list)}")
    
    # Locate container.xml
    container_xml = z.read("META-INF/container.xml")
    root = ET.fromstring(container_xml)
    rootfile_path = root.find(".//{urn:oasis:names:tc:opendocument:xmlns:container}rootfile").attrib["full-path"]
    print(f"Rootfile (OPF): {rootfile_path}")
    
    opf_dir = os.path.dirname(rootfile_path)
    opf_content = z.read(rootfile_path)
    opf_root = ET.fromstring(opf_content)
    
    # Metadata
    metadata = opf_root.find("{http://www.idpf.org/2007/opf}metadata")
    for child in metadata:
        tag = child.tag.split("}")[-1]
        if child.text and child.text.strip():
            print(f"Meta [{tag}]: {child.text.strip()[:100]}")
            
    # Manifest & Spine
    manifest = {item.attrib['id']: item.attrib for item in opf_root.findall(".//{http://www.idpf.org/2007/opf}item")}
    spine = [item.attrib['idref'] for item in opf_root.findall(".//{http://www.idpf.org/2007/opf}itemref")]
    print(f"Spine length (reading order items): {len(spine)}")
    
    # TOC (ncx or nav)
    toc_id = opf_root.find(".//{http://www.idpf.org/2007/opf}spine").attrib.get("toc")
    if toc_id and toc_id in manifest:
        toc_href = manifest[toc_id]['href']
        toc_full_path = os.path.normpath(os.path.join(opf_dir, toc_href)).replace('\\', '/')
        print(f"TOC NCX file: {toc_full_path}")
        toc_content = z.read(toc_full_path)
        toc_root = ET.fromstring(toc_content)
        
        # Parse navPoints
        nav_points = toc_root.findall(".//{http://www.daisy.org/z3986/2005/ncx/}navPoint")
        print(f"Total navPoints in TOC: {len(nav_points)}")
        
        # Inspect top-level navPoints
        top_navs = toc_root.find("{http://www.daisy.org/z3986/2005/ncx/}navMap").findall("{http://www.daisy.org/z3986/2005/ncx/}navPoint")
        print(f"\n--- Top-level Nav Points ({len(top_navs)}) ---")
        for i, np in enumerate(top_navs[:30]):
            text_el = np.find(".//{http://www.daisy.org/z3986/2005/ncx/}text")
            content_el = np.find(".//{http://www.daisy.org/z3986/2005/ncx/}content")
            title = text_el.text if text_el is not None else "Unknown"
            src = content_el.attrib.get('src') if content_el is not None else ""
            sub_points = np.findall("{http://www.daisy.org/z3986/2005/ncx/}navPoint")
            print(f"[{i+1:03d}] {title} (src: {src}, children: {len(sub_points)})")
        if len(top_navs) > 30:
            print(f"... and {len(top_navs) - 30} more top-level entries.")
