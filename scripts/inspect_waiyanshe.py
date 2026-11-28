import os
import glob

base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
books_dir = os.path.join(base_dir, "books")

target_dir = None
for d in os.listdir(books_dir):
    if "外研社" in d:
        target_dir = os.path.join(books_dir, d)
        break

print(f"Target directory: {target_dir}")
if not target_dir:
    print("Directory not found!")
    exit(1)

all_files = []
for root, dirs, files in os.walk(target_dir):
    for f in files:
        full_path = os.path.join(root, f)
        ext = os.path.splitext(f)[1].lower()
        all_files.append((ext, f, full_path, os.path.getsize(full_path)))

ext_stats = {}
for ext, f, path, sz in all_files:
    ext_stats[ext] = ext_stats.get(ext, 0) + 1

print("\n--- File format statistics ---")
for ext, count in sorted(ext_stats.items()):
    print(f"  {ext or '(no ext)'}: {count} files")

print(f"\nTotal files: {len(all_files)}")

# Group by format
epubs = [x for x in all_files if x[0] == '.epub']
mobis = [x for x in all_files if x[0] == '.mobi']
azw3s = [x for x in all_files if x[0] in ['.azw3', '.azw']]

print(f"EPUB files: {len(epubs)}")
print(f"MOBI files: {len(mobis)}")
print(f"AZW3 files: {len(azw3s)}")

print("\n--- Subdirectory Breakdown ---")
for d in os.listdir(target_dir):
    sub_path = os.path.join(target_dir, d)
    if os.path.isdir(sub_path):
        sub_files = [f for r, _, fs in os.walk(sub_path) for f in fs]
        sub_epubs = [f for f in sub_files if f.lower().endswith('.epub')]
        sub_mobis = [f for f in sub_files if f.lower().endswith('.mobi')]
        print(f"[{d}] Total: {len(sub_files)} (EPUB: {len(sub_epubs)}, MOBI: {len(sub_mobis)})")

# Print first 10 epubs
print("\n--- Sample EPUBs ---")
for ext, f, p, sz in epubs[:10]:
    print(f"  - {f} ({sz/1024/1024:.2f} MB)")
