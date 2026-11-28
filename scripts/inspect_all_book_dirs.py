import os
import json

base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
data_dir = os.path.join(base_dir, "data")

with open(os.path.join(data_dir, "books_web.json"), 'r', encoding='utf-8') as f:
    web_data = json.load(f)

books = web_data["books"]
print(f"Total books in web catalog: {len(books)}")

# Check first 5 books in Yilin and first 5 in FLTRP
yilin_dir = os.path.join(data_dir, "extracted")
fltrp_dir = os.path.join(data_dir, "extracted_fltrp")

print("\n--- Checking Sample Yilin Folders ---")
yilin_folders = sorted(os.listdir(yilin_dir))[:5]
for yf in yilin_folders:
    yp = os.path.join(yilin_dir, yf)
    zh_dir = os.path.join(yp, "zh")
    en_dir = os.path.join(yp, "en")
    zh_files = os.listdir(zh_dir) if os.path.exists(zh_dir) else []
    en_files = os.listdir(en_dir) if os.path.exists(en_dir) else []
    print(f"Folder: {yf}")
    print(f"  zh files ({len(zh_files)}): {zh_files[:3]}")
    print(f"  en files ({len(en_files)}): {en_files[:3]}")

print("\n--- Checking Sample FLTRP Folders ---")
for s in os.listdir(fltrp_dir):
    sp = os.path.join(fltrp_dir, s)
    if os.path.isdir(sp):
        sub_folders = sorted(os.listdir(sp))[:2]
        print(f"Series: {s}")
        for sf in sub_folders:
            sfp = os.path.join(sp, sf)
            zh_dir = os.path.join(sfp, "zh")
            en_dir = os.path.join(sfp, "en")
            zh_files = os.listdir(zh_dir) if os.path.exists(zh_dir) else []
            en_files = os.listdir(en_dir) if os.path.exists(en_dir) else []
            print(f"  Folder: {sf} -> zh: {len(zh_files)}, en: {len(en_files)}")
