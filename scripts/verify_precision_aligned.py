import json

books = ['CL_001', 'CL_002', 'CL_099', 'CL_105', 'CL_悬疑冒险_001', 'CL_悬疑冒险_017']
for b_id in books:
    with open('data/reader/' + b_id + '.json', 'r', encoding='utf-8') as f:
        d = json.load(f)
    print('='*75)
    print(d['id'], d['title_zh'], '(' + d['title_en'] + ') | Chs:', d['total_chapters'])
    ch1 = d['chapters'][0]
    print('Chapter 1:', ch1['title_zh'], '/', ch1['title_en'], '| Pairs:', len(ch1['pairs']))
    for idx in range(min(4, len(ch1['pairs']))):
        p = ch1['pairs'][idx]
        print(f'  [Pair {idx+1}]')
        print('    ZH:', p['zh'][:80])
        print('    EN:', p['en'][:80])
