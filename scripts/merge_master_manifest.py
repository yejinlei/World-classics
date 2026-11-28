import os
import json

base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
data_dir = os.path.join(base_dir, "data")

yilin_summary_path = os.path.join(data_dir, "corpus_summary.json")
fltrp_summary_path = os.path.join(data_dir, "corpus_summary_fltrp.json")

with open(yilin_summary_path, 'r', encoding='utf-8') as f:
    yilin_list = json.load(f)

with open(fltrp_summary_path, 'r', encoding='utf-8') as f:
    fltrp_list = json.load(f)

yilin_zh = sum(x["zh_chars"] for x in yilin_list)
yilin_en = sum(x["en_words"] for x in yilin_list)

fltrp_zh = sum(x["stats"]["zh_chars"] for x in fltrp_list)
fltrp_en = sum(x["stats"]["en_words"] for x in fltrp_list)

master_manifest = {
    "title": "世界名著超维度语料库与本体知识库总汇 (World Classics Master Corpus & Ontology Base)",
    "overview": {
        "total_works": len(yilin_list) + len(fltrp_list),
        "total_zh_chars": yilin_zh + fltrp_zh,
        "total_en_words": yilin_en + fltrp_en,
        "collections": [
            {
                "collection_name": "双语译林文库 世界名著",
                "publisher": "译林出版社",
                "works_count": len(yilin_list),
                "zh_chars": yilin_zh,
                "en_words": yilin_en,
                "format": "中英文全本分别建制",
                "storage_dir": "data/extracted/"
            },
            {
                "collection_name": "外研社双语读库",
                "publisher": "外语教学与研究出版社",
                "sub_series": ["社会文化书系(61本)", "悬疑冒险书系(67本)", "情感故事书系(66本)"],
                "works_count": len(fltrp_list),
                "zh_chars": fltrp_zh,
                "en_words": fltrp_en,
                "format": "段落级中英双语对齐与分章",
                "storage_dir": "data/extracted_fltrp/"
            }
        ]
    }
}

master_path = os.path.join(data_dir, "master_corpus_manifest.json")
with open(master_path, 'w', encoding='utf-8') as f:
    json.dump(master_manifest, f, ensure_ascii=False, indent=2)

print("Master Manifest saved successfully!")
print(f"Total Combined Classic Works: {master_manifest['overview']['total_works']}")
print(f"Total Chinese Characters: {master_manifest['overview']['total_zh_chars']:,}")
print(f"Total English Words: {master_manifest['overview']['total_en_words']:,}")
