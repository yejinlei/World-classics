import json

books_to_check = ['CL_001', 'CL_002', 'CL_099', 'CL_105']
for b_id in books_to_check:
    with open('data/reader/' + b_id + '.json', 'r', encoding='utf-8') as f:
        d = json.load(f)
        print('='*70)
        print(d['id'], d['title_zh'], '| Chapters:', d['total_chapters'])
        ch1 = d['chapters'][0]
        print('Ch 1:', ch1['title_zh'], '/', ch1['title_en'], '| Pairs:', len(ch1['pairs']))
        for idx in range(min(4, len(ch1['pairs']))):
            p = ch1['pairs'][idx]
            print(f'  [Pair {idx+1}]')
            print('    ZH:', p['zh'][:80])
            print('    EN:', p['en'][:80])
