with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

charts = [
    'chart-publisher', 'chart-length',
    'chart-ontology-genres', 'chart-ontology-themes',
    'chart-ontology-chronotopes', 'chart-ontology-epochs',
    'chart-top-authors', 'chart-geocultural-treemap',
    'chart-bilingual-scatter', 'chart-literary-forms'
]

print("=== Checking 10 Dashboard Charts ===")
all_exist = True
for c in charts:
    exists = c in html
    status = "OK" if exists else "MISSING"
    print(f"  {c}: {status}")
    if not exists:
        all_exist = False

print(f"All 10 charts present in index.html: {all_exist}")
