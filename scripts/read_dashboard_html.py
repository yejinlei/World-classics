with open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

pos_start = text.find('id="tab-dashboard"')
pos_end = text.find('id="tab-graph"')
print(text[pos_start:pos_end])
