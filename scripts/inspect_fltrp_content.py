import os
import zipfile

base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
books_dir = os.path.join(base_dir, "books")

target_dir = None
for d in os.listdir(books_dir):
    if "外研社" in d:
        target_dir = os.path.join(books_dir, d)
        break

# Pick the first series epub
epub_path = None
for root, dirs, files in os.walk(target_dir):
    for f in files:
        if "社会文化书系" in f and f.endswith(".epub"):
            epub_path = os.path.join(root, f)
            break

print(f"Inspecting: {epub_path}")

with zipfile.ZipFile(epub_path, 'r') as z:
    for name in ["text/part0001.html", "text/part0002.html", "text/part0006.html"]:
        if name in z.namelist():
            raw = z.read(name).decode('utf-8', errors='ignore')
            print(f"\n--- Sample from {name} ({len(raw)} chars) ---")
            print(raw[:1500])
