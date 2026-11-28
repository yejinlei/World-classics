# scripts/inject_button.py
with open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('id="btn-mode-en"')
if idx != -1:
    end_tag = text.find('</div>', idx)
    btn_html = '''
            <button onclick="forceRefreshReaderData()" title="强制重新同步线上最新对齐数据" class="ml-2 px-3 py-1.5 rounded-lg bg-amber-500/20 hover:bg-amber-500 text-amber-300 hover:text-slate-950 font-bold text-xs transition border border-amber-500/30 flex items-center shadow-lg shadow-amber-500/10">
              <i class="fa-solid fa-arrows-rotate mr-1.5"></i>重载最新数据
            </button>'''
    text = text[:end_tag+6] + btn_html + text[end_tag+6:]
    with open('index.html', 'w', encoding='utf-8') as f:
        f.write(text)
    print("Injected refresh button!")
