import json

with open('data/books_web.json', 'r', encoding='utf-8') as f:
    books = json.load(f)['books']

for b in books:
    if any(k in b['title_zh'] for k in ['瑞普', '温克尔', '面纱', '苏格拉底', '萎缩', '伊凡·伊里奇', '蛇蝎', '泄密', '打火匣', '黑桃皇后', '黄色墙纸']):
        print(f"{b['id']}\t《{b['title_zh']}》\t作者:{b['author_zh']}")
