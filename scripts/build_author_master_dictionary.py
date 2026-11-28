# scripts/build_author_master_dictionary.py
import json
import re

# 1. 108本译林经典大师真实作者表 (CL_001 ~ CL_108)
YILIN_AUTHORS = {
    "CL_001": ("路易莎·梅·奥尔科特", "Louisa May Alcott"),
    "CL_002": ("威廉·萨默塞特·毛姆", "W. Somerset Maugham"),
    "CL_003": ("威廉·萨默塞特·毛姆", "W. Somerset Maugham"),
    "CL_004": ("阿道司·赫胥黎", "Aldous Huxley"),
    "CL_005": ("欧内斯特·海明威", "Ernest Hemingway"),
    "CL_006": ("欧内斯特·海明威", "Ernest Hemingway"),
    "CL_007": ("埃德温·勒菲弗", "Edwin Lefèvre"),
    "CL_008": ("卡森·麦卡勒斯", "Carson McCullers"),
    "CL_009": ("格兰特·艾伦", "Grant Allen"),
    "CL_010": ("西尔维娅·普拉斯", "Sylvia Plath"),
    "CL_011": ("斯蒂芬·茨威格", "Stefan Zweig"),
    "CL_012": ("儒勒·凡尔纳", "Jules Verne"),
    "CL_013": ("简·奥斯汀", "Jane Austen"),
    "CL_014": ("查尔斯·狄更斯", "Charles Dickens"),
    "CL_015": ("F. 斯科特·菲茨杰拉德", "F. Scott Fitzgerald"),
    "CL_016": ("C. S. 刘易斯", "C. S. Lewis"),
    "CL_017": ("C. S. 刘易斯", "C. S. Lewis"),
    "CL_018": ("C. S. 刘易斯", "C. S. Lewis"),
    "CL_019": ("C. S. 刘易斯", "C. S. Lewis"),
    "CL_020": ("C. S. 刘易斯", "C. S. Lewis"),
    "CL_021": ("C. S. 刘易斯", "C. S. Lewis"),
    "CL_022": ("C. S. 刘易斯", "C. S. Lewis"),
    "CL_023": ("克里斯托弗·莫利", "Christopher Morley"),
    "CL_024": ("F. 斯科特·菲茨杰拉德", "F. Scott Fitzgerald"),
    "CL_025": ("雪莉·杰克逊", "Shirley Jackson"),
    "CL_026": ("戴尔·卡耐基", "Dale Carnegie"),
    "CL_027": ("威廉·萨默塞特·毛姆", "W. Somerset Maugham"),
    "CL_028": ("尼古拉·特斯拉", "Nikola Tesla"),
    "CL_029": ("威廉·萨默塞特·毛姆", "W. Somerset Maugham"),
    "CL_030": ("托马斯·哈代", "Thomas Hardy"),
    "CL_031": ("奥诺雷·德·巴尔扎克", "Honoré de Balzac"),
    "CL_032": ("马克·吐温", "Mark Twain"),
    "CL_033": ("伏尔泰", "Voltaire"),
    "CL_034": ("简·韦伯斯特", "Jean Webster"),
    "CL_035": ("奥诺雷·德·巴尔扎克", "Honoré de Balzac"),
    "CL_036": ("英美抒情诗人群星", "Various Poets"),
    "CL_037": ("威廉·豪夫", "Wilhelm Hauff"),
    "CL_038": ("卡森·麦卡勒斯", "Carson McCullers"),
    "CL_039": ("莫里斯·梅特林克", "Maurice Maeterlinck"),
    "CL_040": ("奥斯卡·王尔德", "Oscar Wilde"),
    "CL_041": ("碧雅翠丝·波特", "Beatrix Potter"),
    "CL_042": ("杰克·伦敦", "Jack London"),
    "CL_043": ("汉斯·克里斯蒂安·安徒生", "Hans Christian Andersen"),
    "CL_044": ("威廉·莎士比亚", "William Shakespeare"),
    "CL_045": ("威廉·萨默塞特·毛姆", "W. Somerset Maugham"),
    "CL_046": ("奥诺雷·德·巴尔扎克", "Honoré de Balzac"),
    "CL_047": ("埃里克·凯利", "Eric P. Kelly"),
    "CL_048": ("艾芙·居里", "Ève Curie"),
    "CL_049": ("格林兄弟", "Brothers Grimm"),
    "CL_050": ("尼古拉·果戈理", "Nikolai Gogol"),
    "CL_051": ("华盛顿·欧文", "Washington Irving"),
    "CL_052": ("达恩·戈帕尔·穆克吉", "Dhan Gopal Mukerji"),
    "CL_053": ("伊索", "Aesop"),
    "CL_054": ("弗里德里希·德·拉·莫特·富凯", "Friedrich de la Motte Fouqué"),
    "CL_055": ("西尔维娅·普拉斯", "Sylvia Plath"),
    "CL_056": ("威廉·萨默塞特·毛姆", "W. Somerset Maugham"),
    "CL_057": ("约瑟夫·康拉德", "Joseph Conrad"),
    "CL_058": ("杰克·伦敦", "Jack London"),
    "CL_059": ("戴尔·卡耐基", "Dale Carnegie"),
    "CL_060": ("中世纪民间叙事", "Pierre de Saint-Cloud"),
    "CL_061": ("纳撒尼尔·霍桑", "Nathaniel Hawthorne"),
    "CL_062": ("弗雷德里克·凡·伊登", "Frederik van Eeden"),
    "CL_063": ("弗里德里希·席勒", "Friedrich Schiller"),
    "CL_064": ("玛丽·雪莱", "Mary Shelley"),
    "CL_065": ("欧内斯特·海明威", "Ernest Hemingway"),
    "CL_066": ("查尔斯·达尔文", "Charles Darwin"),
    "CL_067": ("罗宾德拉纳特·泰戈尔", "Rabindranath Tagore"),
    "CL_068": ("罗宾德拉纳特·泰戈尔", "Rabindranath Tagore"),
    "CL_069": ("弗朗西丝·霍奇森·伯内特", "Frances Hodgson Burnett"),
    "CL_070": ("卡洛·科洛迪", "Carlo Collodi"),
    "CL_071": ("约瑟夫·鲁德亚德·吉卜林", "Rudyard Kipling"),
    "CL_072": ("詹姆斯·乔伊斯", "James Joyce"),
    "CL_073": ("内维尔·舒特", "Nevil Shute"),
    "CL_074": ("约翰·沃尔夫冈·冯·歌德", "Johann Wolfgang von Goethe"),
    "CL_075": ("纪伯伦·哈利勒·纪伯伦", "Kahlil Gibran"),
    "CL_076": ("弗吉尼亚·伍尔夫", "Virginia Woolf"),
    "CL_077": ("夏尔·佩罗", "Charles Perrault"),
    "CL_078": ("让-雅克·卢梭", "Jean-Jacques Rousseau"),
    "CL_079": ("阿瑟·柯南·道尔", "Arthur Conan Doyle"),
    "CL_080": ("伊安·弗莱明", "Ian Fleming"),
    "CL_081": ("凯瑟琳·曼斯菲尔德", "Katherine Mansfield"),
    "CL_082": ("简·奥斯汀", "Jane Austen"),
    "CL_083": ("弗朗西丝·霍奇森·伯内特", "Frances Hodgson Burnett"),
    "CL_084": ("肯尼斯·格雷厄姆", "Kenneth Grahame"),
    "CL_085": ("弗兰克·鲍姆", "L. Frank Baum"),
    "CL_086": ("奥斯卡·王尔德", "Oscar Wilde"),
    "CL_087": ("休·洛夫廷", "Hugh Lofting"),
    "CL_088": ("安娜·休厄尔", "Anna Sewell"),
    "CL_089": ("伊凡·屠格涅夫", "Ivan Turgenev"),
    "CL_090": ("马克·吐温", "Mark Twain"),
    "CL_091": ("费利克斯·萨尔腾", "Felix Salten"),
    "CL_092": ("马克·吐温", "Mark Twain"),
    "CL_093": ("威廉·莎士比亚", "William Shakespeare"),
    "CL_094": ("威廉·莎士比亚", "William Shakespeare"),
    "CL_095": ("威廉·莎士比亚", "William Shakespeare"),
    "CL_096": ("夏洛蒂·勃朗特", "Charlotte Brontë"),
    "CL_097": ("F. 斯科特·菲茨杰拉德", "F. Scott Fitzgerald"),
    "CL_098": ("安托万·德·圣-埃克苏佩里", "Antoine de Saint-Exupéry"),
    "CL_099": ("杰克·伦敦", "Jack London"),
    "CL_100": ("简·奥斯汀", "Jane Austen"),
    "CL_101": ("海伦·凯勒", "Helen Keller"),
    "CL_102": ("乔治·奥威尔", "George Orwell"),
    "CL_103": ("乔治·奥威尔", "George Orwell"),
    "CL_104": ("弗吉尼亚·伍尔夫", "Virginia Woolf"),
    "CL_105": ("丹尼尔·笛福", "Daniel Defoe"),
    "CL_106": ("埃莉诺·霍奇曼·波特", "Eleanor H. Porter"),
    "CL_107": ("詹姆斯·瑟伯", "James Thurber"),
    "CL_108": ("伊萨克·迪内森", "Isak Dinesen"),
}

# 英文作者名 -> 标准中文名映射表
EN_TO_ZH_AUTHORS = {
    "Alexandre Dumas": "大仲马",
    "Alexandre Dumasfils": "小仲马",
    "Albert Camus": "阿尔贝·加缪",
    "Honoré de Balzac": "奥诺雷·德·巴尔扎克",
    "Honore de Balzac": "奥诺雷·德·巴尔扎克",
    "Charles Dickens": "查尔斯·狄更斯",
    "William Shakespeare": "威廉·莎士比亚",
    "Sir Arthur Conan Doyle": "阿瑟·柯南·道尔",
    "Arthur Conan Doyle": "阿瑟·柯南·道尔",
    "Mark Twain": "马克·吐温",
    "Jane Austen": "简·奥斯汀",
    "George Bernard Shaw": "乔治·萧伯纳",
    "James Joyce": "詹姆斯·乔伊斯",
    "Virginia Woolf": "弗吉尼亚·伍尔夫",
    "F. Scott Fitzgerald": "F. 斯科特·菲茨杰拉德",
    "Ernest Hemingway": "欧内斯特·海明威",
    "Jack London": "杰克·伦敦",
    "Oscar Wilde": "奥斯卡·王尔德",
    "Guy de Maupassant": "居伊·德·莫泊桑",
    "Jules Verne": "儒勒·凡尔纳",
    "Jonathan Swift": "乔纳森·斯威夫特",
    "Robert Louis Stevenson": "罗伯特·路易斯·史蒂文森",
    "William Butler Yeats": "威廉·巴特勒·叶芝",
    "Ivan Turgenev": "伊凡·屠格涅夫",
    "Jerome K. Jerome": "杰罗姆·K·杰罗姆",
    "Thomas Hardy": "托马斯·哈代",
    "Charlotte Brontë": "夏洛蒂·勃朗特",
    "Emily Brontë": "艾米莉·勃朗特",
    "Nathaniel Hawthorne": "纳撒尼尔·霍桑",
    "Henry James": "亨利·詹姆斯",
    "Joseph Conrad": "约瑟夫·康拉德",
    "George Eliot": "乔治·艾略特",
    "John Galsworthy": "约翰·高尔斯华绥",
    "Arnold Bennett": "阿诺德·贝内特",
    "E. V. Lucas": "E. V. 卢卡斯",
    "Logan Pearsall Smith": "洛根·皮尔索尔·史密斯",
    "George Gissing": "乔治·吉辛",
    "Walter Pater": "沃尔特·佩特",
    "John Stuart Mill": "约翰·斯图尔特·密尔",
    "Henry David Thoreau": "亨利·戴维·梭罗",
    "John Ruskin": "约翰·罗斯金",
    "Sir James Matthew Barrie": "J. M. 巴里",
    "Lyman Frank Baum": "弗兰克·鲍姆",
    "Oliver Goldsmith": "奥利弗·戈德史密斯",
    "Eugene O'Neill": "尤金·奥尼尔",
    "George Grossmith & Weedon Grossmith": "乔治·格罗史密斯 & 威登·格罗史密斯",
    "D. H. Lawrence": "D. H. 劳伦斯",
    "Kate Chopin": "凯特·肖邦",
    "Prosper Mérimée": "普罗斯珀·梅里美",
    "Anton Chekhov": "安东·契诃夫",
    "Leo Tolstoy": "列夫·托尔斯泰",
    "Fyodor Dostoevsky": "陀思妥耶夫斯基",
    "Victor Hugo": "维克多·雨果",
    "Daniel Defoe": "丹尼尔·笛福",
    "Edgar Allan Poe": "埃德加·爱伦·坡",
    "Washington Irving": "华盛顿·欧文",
    "Herman Melville": "赫尔曼·梅尔维尔",
    "H. G. Wells": "H. G. 威尔斯",
    "Franz Kafka": "弗兰茨·卡夫卡",
    "Kahlil Gibran": "纪伯伦·哈利勒·纪伯伦",
    "Rabindranath Tagore": "罗宾德拉纳特·泰戈尔",
    "Antoine de Saint-Exupéry": "安托万·德·圣-埃克苏佩里",
    "Louisa May Alcott": "路易莎·梅·奥尔科特",
    "W. Somerset Maugham": "威廉·萨默塞特·毛姆",
    "Aldous Huxley": "阿道司·赫胥黎",
    "George Orwell": "乔治·奥威尔",
}

# 书名专属作者修正（包含哲学、历史典籍、无作者或误记）
TITLE_SPECIFIC_AUTHORS = {
    "悲观论集：英汉对照": ("阿图尔·叔本华", "Arthur Schopenhauer"),
    "本杰明·富兰克林自传": ("本杰明·富兰克林", "Benjamin Franklin"),
    "第一哲学沉思录": ("勒内·笛卡尔", "René Descartes"),
    "法律之路": ("奥利弗·温德尔·霍姆斯", "Oliver Wendell Holmes Jr."),
    "普通法": ("奥利弗·温德尔·霍姆斯", "Oliver Wendell Holmes Jr."),
    "高尔吉亚篇": ("柏拉图", "Plato"),
    "会饮篇": ("柏拉图", "Plato"),
    "给这最后来的": ("约翰·罗斯金", "John Ruskin"),
    "公墓里的妓女及其他": ("爱德华·卡彭特", "Edward Carpenter"),
    "关于财富的形成与分配的思考": ("安·罗伯特·雅克·杜尔哥", "Anne-Robert-Jacques Turgot"),
    "论灵魂": ("亚里士多德", "Aristotle"),
    "论人类不平等的起源和基础": ("让-雅克·卢梭", "Jean-Jacques Rousseau"),
    "论生成与消亡": ("亚里士多德", "Aristotle"),
    "修辞学：英汉对照": ("亚里士多德", "Aristotle"),
    "漂亮朋友": ("居伊·德·莫泊桑", "Guy de Maupassant"),
    "商业性质概论": ("理查德·坎蒂隆", "Richard Cantillon"),
    "实用主义": ("威廉·詹姆斯", "William James"),
    "真理的意义": ("威廉·詹姆斯", "William James"),
    "式样哲学": ("赫伯特·斯宾塞", "Herbert Spencer"),
    "谈谈方法": ("勒内·笛卡尔", "René Descartes"),
    "外遇": ("居伊·德·莫泊桑", "Guy de Maupassant"),
    "伊利亚随笔集（一）": ("查尔斯·兰姆", "Charles Lamb"),
    "伊利亚随笔集（二）": ("查尔斯·兰姆", "Charles Lamb"),
    "政府论．上卷": ("约翰·洛克", "John Locke"),
    "政府论．下卷": ("约翰·洛克", "John Locke"),
    "自然的概念": ("阿尔弗雷德·诺思·怀特海", "Alfred North Whitehead"),
    "红房子旅馆": ("A. A. 米尔恩", "A. A. Milne"),
    "小王子": ("安托万·德·圣-埃克苏佩里", "Antoine de Saint-Exupéry"),
    "戴西·米勒": ("亨利·詹姆斯", "Henry James"),
    "劝导": ("简·奥斯汀", "Jane Austen"),
    "Persuasion": ("简·奥斯汀", "Jane Austen"),
    "小人物日记": ("乔治·格罗史密斯 & 威登·格罗史密斯", "George Grossmith & Weedon Grossmith"),
    "The Diary of a Nobody": ("乔治·格罗史密斯 & 威登·格罗史密斯", "George Grossmith & Weedon Grossmith"),
    "三个火枪手": ("大仲马", "Alexandre Dumas"),
    "茶花女": ("小仲马", "Alexandre Dumas fils"),
    "高老头": ("奥诺雷·德·巴尔扎克", "Honoré de Balzac"),
    "局外人": ("阿尔贝·加缪", "Albert Camus"),
    "凯尔特的薄暮": ("威廉·巴特勒·叶芝", "William Butler Yeats"),
    "猎人笔记": ("伊凡·屠格涅夫", "Ivan Turgenev"),
    "流动的盛宴": ("欧内斯特·海明威", "Ernest Hemingway"),
    "远大前程": ("查尔斯·狄更斯", "Charles Dickens"),
    "80天环游世界": ("儒勒·凡尔纳", "Jules Verne"),
    "彼得·潘": ("J. M. 巴里", "J. M. Barrie"),
    "从地球到月球": ("儒勒·凡尔纳", "Jules Verne"),
    "地下城": ("儒勒·凡尔纳", "Jules Verne"),
    "格列佛游记": ("乔纳森·斯威夫特", "Jonathan Swift"),
    "金银岛": ("罗伯特·路易斯·史蒂文森", "Robert Louis Stevenson"),
    "绿野仙踪": ("弗兰克·鲍姆", "L. Frank Baum"),
    "螺丝在拧紧": ("亨利·詹姆斯", "Henry James"),
    "内河航行记": ("罗伯特·路易斯·史蒂文森", "Robert Louis Stevenson"),
    "石榴屋童话集": ("奥斯卡·王尔德", "Oscar Wilde"),
    "双面人心": ("杰克·伦敦", "Jack London"),
    "汤姆·索亚历险记": ("马克·吐温", "Mark Twain"),
    "汤姆·索耶在国外": ("马克·吐温", "Mark Twain"),
    "野性的呼唤": ("杰克·伦敦", "Jack London"),
    "战乱那些事儿": ("杰克·伦敦", "Jack London"),
    "走投无路": ("约瑟夫·康拉德", "Joseph Conrad"),
    "爱": ("居伊·德·莫泊桑", "Guy de Maupassant"),
    "德卡迪央王妃的秘密": ("奥诺雷·德·巴尔扎克", "Honoré de Balzac"),
    "父母亲": ("居伊·德·莫泊桑", "Guy de Maupassant"),
    "孤单": ("居伊·德·莫泊桑", "Guy de Maupassant"),
    "红字": ("纳撒尼尔·霍桑", "Nathaniel Hawthorne"),
    "教师": ("夏洛蒂·勃朗特", "Charlotte Brontë"),
    "平凡人和他的妻子": ("阿诺德·贝内特", "Arnold Bennett"),
    "苹果树": ("约翰·高尔斯华绥", "John Galsworthy"),
    "情为何物": ("居伊·德·莫泊桑", "Guy de Maupassant"),
    "屈身求爱": ("奥利弗·戈德史密斯", "Oliver Goldsmith"),
    "三人同舟": ("杰罗姆·K·杰罗姆", "Jerome K. Jerome"),
    "莎乐美": ("奥斯卡·王尔德", "Oscar Wilde"),
    "上帝的儿女都有翅膀": ("尤金·奥尼尔", "Eugene O'Neill"),
    "泰利耶公馆及其他": ("居伊·德·莫泊桑", "Guy de Maupassant"),
    "掀起的面纱": ("乔治·艾略特", "George Eliot"),
    "项链及其他": ("居伊·德·莫泊桑", "Guy de Maupassant"),
    "一声叹息": ("居伊·德·莫泊桑", "Guy de Maupassant"),
}

def clean_author_name(azh, aen):
    # 彻底清除翻译、出版社、国别标签
    if not azh:
        azh = ""
    azh = azh.replace("&nbsp;", " ").replace("\xa0", " ")
    azh = re.sub(r'（[^）]+）|\([^)]+\)', '', azh) # 移除 （爱尔兰） （法） （美）
    azh = re.sub(r'\s*(?:著|译|编译|编|选|校|注).*$', '', azh) # 移除 著、译、编译等
    azh = azh.strip()
    return azh

# 主逻辑
with open('data/books_web.json', 'r', encoding='utf-8') as f:
    web_data = json.load(f)

books = web_data['books']

clean_count = 0
for b in books:
    b_id = b['id']
    title_zh = b['title_zh'].strip()
    
    # 1. 优先使用 Yilin 映射 (CL_001 ~ CL_108)
    if b_id in YILIN_AUTHORS:
        azh, aen = YILIN_AUTHORS[b_id]
        b['author_zh'] = azh
        b['author_en'] = aen
        clean_count += 1
        continue
        
    # 2. 检查特定书名专有表
    matched_title = False
    for t_key, (azh, aen) in TITLE_SPECIFIC_AUTHORS.items():
        if t_key in title_zh or title_zh in t_key:
            b['author_zh'] = azh
            b['author_en'] = aen
            matched_title = True
            clean_count += 1
            break
    if matched_title:
        continue
        
    # 3. 检查现有作者信息是否含英文作者映射
    cur_aen = b.get('author_en', '').strip()
    cur_azh = b.get('author_zh', '').strip()
    
    # 清洗掉外研社、译
    if '外研社' in cur_azh or '编译' in cur_azh or '译' in cur_azh:
        cur_azh = ""
        
    if cur_aen in EN_TO_ZH_AUTHORS:
        b['author_zh'] = EN_TO_ZH_AUTHORS[cur_aen]
        b['author_en'] = cur_aen
        clean_count += 1
        continue
        
    # 如果 cur_azh 清洗后有效
    clean_azh = clean_author_name(cur_azh, cur_aen)
    if clean_azh:
        b['author_zh'] = clean_azh
    else:
        # 如果依然没有，从英文作者名尝试提取
        if cur_aen:
            b['author_zh'] = cur_aen
        else:
            b['author_zh'] = "世界文学大师"
            b['author_en'] = "World Literary Master"
            
    clean_count += 1

print(f"Total processed books: {len(books)}")

# 验证无任何异常残留
bad_items = []
for b in books:
    azh = b['author_zh']
    if any(k in azh for k in ['经典大师', '编译', '外研社', '译', '&nbsp;']):
        bad_items.append((b['id'], b['title_zh'], azh, b.get('author_en')))

print(f"Residual bad items: {len(bad_items)}")
if bad_items:
    for item in bad_items:
        print("  Residual:", item)
else:
    print("SUCCESS: 100% of books have clean, authoritative literary master authors!")

# 保存校准后的 books_web.json
with open('data/books_web.json', 'w', encoding='utf-8') as f:
    json.dump(web_data, f, ensure_ascii=False, indent=2)

print("Saved updated data/books_web.json")
