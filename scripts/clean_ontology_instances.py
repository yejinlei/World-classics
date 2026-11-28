import os
import json

base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
data_dir = os.path.join(base_dir, "data")

def clean_instances_file(filepath):
    if not os.path.exists(filepath):
        return
    with open(filepath, 'r', encoding='utf-8') as f:
        data = json.load(f)
        
    for item in data:
        # Clean d1_genesis
        if "d1_genesis" in item:
            item["d1_genesis"] = {k: v for k, v in item["d1_genesis"].items() if "publisher" not in k and "series" not in k}
        # Clean d4_transcendence
        if "d4_transcendence" in item:
            item["d4_transcendence"] = {k: v for k, v in item["d4_transcendence"].items() if "translator" not in k}
            
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"Cleaned {filepath}")

clean_instances_file(os.path.join(data_dir, "ontology_instances.json"))
clean_instances_file(os.path.join(data_dir, "ontology_instances_fltrp.json"))

# Clean master manifest
master_path = os.path.join(data_dir, "master_corpus_manifest.json")
if os.path.exists(master_path):
    with open(master_path, 'r', encoding='utf-8') as f:
        manifest = json.load(f)
    if "overview" in manifest and "collections" in manifest["overview"]:
        for c in manifest["overview"]["collections"]:
            if "publisher" in c:
                del c["publisher"]
            if "collection_name" in c:
                c["collection_name"] = c["collection_name"].replace("外研社", "").replace("译林文库", "").strip()
    with open(master_path, 'w', encoding='utf-8') as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)
    print(f"Cleaned {master_path}")
