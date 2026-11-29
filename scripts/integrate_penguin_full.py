import os
import zipfile
import re
import json
from bs4 import BeautifulSoup
from collections import Counter, defaultdict

epub_path = 'books/企鹅经典：小黑书（中英双语·全五辑）荷马 巴尔扎克 尼采 马克思 普希金 歌德 等.epub'

# 46部去重后的企鹅小黑书元数据与本体论映射
# (num, title_zh, title_en, author_zh, author_en, category, genre, theme, chronotope, epoch)
PENGUIN_ONTOLOGY = [
    (1, "贝尔科洛蕾夫人与神父", "Mrs Rosie and the Priest", "薄伽丘", "Giovanni Boccaccio", "综合名篇大系", "现实主义", "罪恶沉沦与灵魂救赎", "18世纪欧洲启蒙走廊", "18世纪启蒙与古典"),
    (2, "泄密的心", "The Tell-Tale Heart", "埃德加·爱伦·坡", "Edgar Allan Poe", "悬疑冒险大系", "哥特与心理悬疑", "荒诞与存在之思", "19世纪维多利亚英格兰", "19世纪前期浪漫主义"),
    (3, "醋栗", "Gooseberries", "安东·契诃夫", "Anton Chekhov", "社会文化大系", "批判现实主义", "金钱至上与人性异化", "19世纪沙皇俄国雪原", "19世纪中后期现实主义巅峰"),
    (4, "一个人需要许多土地吗？", "How Much Land Does a Man Need?", "列夫·托尔斯泰", "Leo Tolstoy", "社会文化大系", "现实主义", "原始野性与生存意志", "19世纪沙皇俄国雪原", "19世纪中后期现实主义巅峰"),
    (5, "一颗简单的心", "A Simple Heart", "居斯塔夫·福楼拜", "Gustave Flaubert", "情感故事大系", "批判现实主义", "纯真爱情与阶级门第", "19世纪法国巴黎与外省", "19世纪中后期现实主义巅峰"),
    (6, "傻子的一生", "A Fool's Life", "芥川龙之介", "Ryunosuke Akutagawa", "情感故事大系", "现代主义", "荒诞与存在之思", "世纪之交中欧官僚迷宫", "20世纪现代主义与两次大战"),
    (8, "樱花树下的清酒", "Sake Beneath the Cherry Blossoms", "吉田兼好", "Yoshida Kenko", "综合名篇大系", "启蒙哲学与思想经典", "理性求索与科技双刃剑", "浩瀚大洋与南海孤岛", "18世纪启蒙与古典"),
    (9, "虎！虎！", "Tiger! Tiger!", "约瑟夫·鲁德亚德·吉卜林", "Rudyard Kipling", "悬疑冒险大系", "探险与荒野传奇", "原始野性与生存意志", "浩瀚大洋与南海孤岛", "19世纪中后期现实主义巅峰"),
    (10, "给一个青年诗人的十封信", "Letters to a Young Poet", "莱内·马利亚·里尔克", "Rainer Maria Rilke", "情感故事大系", "浪漫主义", "女性觉醒与尊严反叛", "世纪之交中欧官僚迷宫", "世纪之交自然主义与世纪末"),
    (11, "只有乏味的人会在早餐时才华横溢", "Only Dull People Are Brilliant at Breakfast", "奥斯卡·王尔德", "Oscar Wilde", "情感故事大系", "唯美主义与现代主义", "金色幻梦与时代幻灭", "19世纪维多利亚英格兰", "19世纪中后期现实主义巅峰"),
    (13, "打火匣", "The Tinder Box", "汉斯·克里斯蒂安·安徒生", "Hans Christian Andersen", "综合名篇大系", "浪漫主义", "纯真爱情与阶级门第", "18世纪欧洲启蒙走廊", "19世纪前期浪漫主义"),
    (14, "被偷的白象", "The Stolen White Elephant", "马克·吐温", "Mark Twain", "悬疑冒险大系", "批判现实主义", "金钱至上与人性异化", "1920年代爵士时代美利坚", "19世纪中后期现实主义巅峰"),
    (15, "无神论者做弥撒", "The Atheist's Mass", "奥诺雷·德·巴尔扎克", "Honoré de Balzac", "社会文化大系", "批判现实主义", "金色幻梦与时代幻灭", "19世纪法国巴黎与外省", "19世纪中后期现实主义巅峰"),
    (16, "显微镜下的失误", "A Slip under the Microscope", "H. G. 威尔斯", "H. G. Wells", "悬疑冒险大系", "探险与荒野传奇", "理性求索与科技双刃剑", "19世纪维多利亚英格兰", "世纪之交自然主义与世纪末"),
    (17, "明天", "To-morrow", "约瑟夫·康拉德", "Joseph Conrad", "悬疑冒险大系", "现实主义", "原始野性与生存意志", "浩瀚大洋与南海孤岛", "19世纪中后期现实主义巅峰"),
    (18, "夜晚在我周围变暗", "The Night is Darkening Round Me", "艾米莉·勃朗特", "Emily Brontë", "情感故事大系", "浪漫主义", "荒诞与存在之思", "19世纪维多利亚英格兰", "19世纪前期浪漫主义"),
    (19, "一种可怕的美诞生了", "A Terrible Beauty Is Born", "威廉·巴特勒·叶芝", "William Butler Yeats", "综合名篇大系", "浪漫主义", "金色幻梦与时代幻灭", "19世纪维多利亚英格兰", "20世纪现代主义与两次大战"),
    (20, "被视为艺术的谋杀案", "On Murder Considered as one of the Fine Arts", "托马斯·德·昆西", "Thomas De Quincey", "社会文化大系", "哥特与心理悬疑", "荒诞与存在之思", "19世纪维多利亚英格兰", "19世纪前期浪漫主义"),
    (21, "漂亮的卡桑德拉", "The Beautiful Cassandra", "简·奥斯汀", "Jane Austen", "社会文化大系", "批判现实主义", "女性觉醒与尊严反叛", "19世纪维多利亚英格兰", "19世纪前期浪漫主义"),
    (22, "温顺的女人", "A Gentle Creature", "费奥多尔·陀思妥耶夫斯基", "Fyodor Dostoevsky", "情感故事大系", "批判现实主义", "罪恶沉沦与灵魂救赎", "19世纪沙皇俄国雪原", "19世纪中后期现实主义巅峰"),
    (23, "猫与维纳斯", "The Cat and the Venus", "让·德·拉·封丹", "Jean de La Fontaine", "综合名篇大系", "启蒙哲学与思想经典", "理性求索与科技双刃剑", "18世纪欧洲启蒙走廊", "18世纪启蒙与古典"),
    (24, "黄昏之读", "The Signal-Man and Ghost Stories", "查尔斯·狄更斯", "Charles Dickens", "悬疑冒险大系", "哥特与心理悬疑", "荒诞与存在之思", "19世纪维多利亚英格兰", "19世纪中后期现实主义巅峰"),
    (25, "屠夫之狗与寓言故事", "Fables and Prophecies", "达·芬奇", "Leonardo da Vinci", "综合名篇大系", "启蒙哲学与思想经典", "理性求索与科技双刃剑", "18世纪欧洲启蒙走廊", "18世纪启蒙与古典"),
    (26, "亚瑟·萨维尔勋爵的罪行", "Lord Arthur Savile's Crime", "奥斯卡·王尔德", "Oscar Wilde", "情感故事大系", "唯美主义与现代主义", "荒诞与存在之思", "19世纪维多利亚英格兰", "19世纪中后期现实主义巅峰"),
    (28, "我们为何为同一件事哭和笑", "Why We Cry and Laugh at the Same Thing", "米歇尔·德·蒙田", "Michel de Montaigne", "综合名篇大系", "启蒙哲学与思想经典", "理性求索与科技双刃剑", "18世纪欧洲启蒙走廊", "18世纪启蒙与古典"),
    (29, "我的生命是一杆上实弹的枪", "My Life had stood - a Loaded Gun", "艾米莉·狄金森", "Emily Dickinson", "情感故事大系", "现代主义", "女性觉醒与尊严反叛", "1920年代爵士时代美利坚", "19世纪中后期现实主义巅峰"),
    (30, "独自在黑夜的海滩上", "On the Beach at Night Alone", "沃尔特·惠特曼", "Walt Whitman", "综合名篇大系", "浪漫主义", "原始野性与生存意志", "1920年代爵士时代美利坚", "19世纪中后期现实主义巅峰"),
    (31, "弗勒希小传", "Flush: A Biography", "弗吉尼亚·伍尔夫", "Virginia Woolf", "社会文化大系", "现代主义", "女性觉醒与尊严反叛", "19世纪维多利亚英格兰", "20世纪现代主义与两次大战"),
    (32, "绿茶", "Green Tea", "谢里丹·勒法努", "Sheridan Le Fanu", "悬疑冒险大系", "哥特与心理悬疑", "荒诞与存在之思", "19世纪维多利亚英格兰", "19世纪中后期现实主义巅峰"),
    (33, "瑞普·凡·温克尔", "Rip Van Winkle", "华盛顿·欧文", "Washington Irving", "悬疑冒险大系", "探险与荒野传奇", "金色幻梦与时代幻灭", "1920年代爵士时代美利坚", "19世纪前期浪漫主义"),
    (34, "黑桃皇后", "The Queen of Spades", "亚历山大·普希金", "Alexander Pushkin", "社会文化大系", "浪漫主义", "金色幻梦与时代幻灭", "19世纪沙皇俄国雪原", "19世纪前期浪漫主义"),
    (35, "沙人", "The Sandman", "E. T. A. 霍夫曼", "E. T. A. Hoffmann", "悬疑冒险大系", "哥特与心理悬疑", "荒诞与存在之思", "18世纪欧洲启蒙走廊", "19世纪前期浪漫主义"),
    (36, "断篇残句，略记迷思", "Aphorisms and Reflections", "约翰·沃尔夫冈·冯·歌德", "Johann Wolfgang von Goethe", "综合名篇大系", "启蒙哲学与思想经典", "理性求索与科技双刃剑", "18世纪欧洲启蒙走廊", "18世纪启蒙与古典"),
    (37, "怎奈唇寒口难开", "A Child's Dream of a Star", "查尔斯·狄更斯", "Charles Dickens", "社会文化大系", "批判现实主义", "纯真爱情与阶级门第", "19世纪维多利亚英格兰", "19世纪中后期现实主义巅峰"),
    (38, "我亲爱的父亲", "Letter to His Father", "弗兰茨·卡夫卡", "Franz Kafka", "情感故事大系", "现代主义", "荒诞与存在之思", "世纪之交中欧官僚迷宫", "20世纪现代主义与两次大战"),
    (39, "在我面前摇晃着的，不是一把刀子吗？", "Is This a Dagger Which I See Before Me?", "威廉·莎士比亚", "William Shakespeare", "综合名篇大系", "经典戏剧与抒情诗歌", "罪恶沉沦与灵魂救赎", "18世纪欧洲启蒙走廊", "18世纪启蒙与古典"),
    (40, "苏格拉底的申辩", "The Apology of Socrates", "柏拉图", "Plato", "综合名篇大系", "启蒙哲学与思想经典", "理性求索与科技双刃剑", "18世纪欧洲启蒙走廊", "18世纪启蒙与古典"),
    (41, "鬼哭", "The Tales of Liao Zhai", "蒲松龄", "Pu Songling", "综合名篇大系", "探险与荒野传奇", "罪恶沉沦与灵魂救赎", "浩瀚大洋与南海孤岛", "18世纪启蒙与古典"),
    (42, "黄色墙纸", "The Yellow Wall-Paper", "夏洛特·珀金斯·吉尔曼", "Charlotte Perkins Gilman", "情感故事大系", "现代主义", "女性觉醒与尊严反叛", "1920年代爵士时代美利坚", "世纪之交自然主义与世纪末"),
    (43, "清算", "The Reckoning", "卡尔·马克思", "Karl Marx", "社会文化大系", "启蒙哲学与思想经典", "金钱至上与人性异化", "19世纪维多利亚英格兰", "19世纪中后期现实主义巅峰"),
    (44, "地毯上的花纹", "The Figure in the Carpet", "亨利·詹姆斯", "Henry James", "社会文化大系", "现代主义", "荒诞与存在之思", "19世纪维多利亚英格兰", "19世纪中后期现实主义巅峰"),
    (45, "蝴蝶漫天", "Flock of Butterflies", "松尾芭蕉", "Matsuo Basho", "综合名篇大系", "启蒙哲学与思想经典", "理性求索与科技双刃剑", "浩瀚大洋与南海孤岛", "18世纪启蒙与古典"),
    (47, "布里尔小姐", "Miss Brill", "凯瑟琳·曼斯菲尔德", "Katherine Mansfield", "社会文化大系", "现代主义", "金色幻梦与时代幻灭", "19世纪维多利亚英格兰", "20世纪现代主义与两次大战"),
    (48, "七个被绞死的人", "The Seven Who Were Hanged", "列昂尼德·安德列耶夫", "Leonid Andreyev", "社会文化大系", "现代主义", "罪恶沉沦与灵魂救赎", "19世纪沙皇俄国雪原", "20世纪现代主义与两次大战"),
    (49, "我为什么如此聪明", "Why I Am So Clever", "弗里德里希·尼采", "Friedrich Nietzsche", "社会文化大系", "启蒙哲学与思想经典", "理性求索与科技双刃剑", "世纪之交中欧官僚迷宫", "世纪之交自然主义与世纪末"),
    (50, "无理之诗", "The Owl and the Pussy-cat", "爱德华·利尔", "Edward Lear", "综合名篇大系", "现代主义", "荒诞与存在之思", "19世纪维多利亚英格兰", "19世纪中后期现实主义巅峰")
]

with open('data/penguin_ranges.json', 'r', encoding='utf-8') as f:
    range_map = {r['num']: r for r in json.load(f)}

def clean_paragraph(t):
    t = re.sub(r'\s+', ' ', t).strip()
    return t

def is_valid_content(soup):
    text = soup.get_text().strip()
    if len(text) < 300:
        return False
    h = soup.find(['h1', 'h2', 'h3', 'title'])
    htxt = h.get_text().strip() if h else ""
    if any(k in htxt for k in ['封面', '书名页', '版权页', '品牌页', '目录', '文前辅文', 'Preface', 'Follow Penguin', '继续阅读', '企鹅兰登', '扉页', 'CIP']):
        return True
    if any(k in text[:200] for k in ['Penguin Random House eBooks Copyright', '关注企鹅兰登', 'Penguin Style Template']):
        return False
    return True

def count_chinese(text):
    return len(re.findall(r'[\u4e00-\u9fa5]', text))

# Main Extraction Loop
zf = zipfile.ZipFile(epub_path, 'r')
new_books_metadata = []

os.makedirs('data/reader', exist_ok=True)

for idx, item in enumerate(PENGUIN_ONTOLOGY, 1):
    num, title_zh, title_en, author_zh, author_en, cat, genre, theme, chrono, epoch = item
    b_id = f"CL_小黑书_{idx:03d}"
    
    rng = range_map[num]
    sp = rng['start_part']
    ep = rng['end_part']
    
    zh_parts_data = []
    en_parts_data = []
    
    for p in range(sp, ep + 1):
        fn = f"OEBPS/Text/part{p:04d}.xhtml"
        try:
            raw = zf.read(fn).decode('utf-8', errors='ignore')
        except KeyError:
            continue
        soup = BeautifulSoup(raw, 'html.parser')
        
        # Absolute rejection of copyright/noise
        t_all = soup.get_text().strip()
        if len(t_all) < 320:
            continue
        h = soup.find(['h1', 'h2', 'h3', 'title'])
        htxt = h.get_text().strip() if h else f"Part {p}"
        if any(k in htxt for k in ['封面', '书名页', '版权页', '品牌页', '目录', '文前辅文', 'Preface', 'Follow Penguin', '继续阅读', '企鹅兰登', 'Title Page', 'Copyright']):
            continue
        if any(k in t_all[:300] for k in ['Penguin Random House eBooks Copyright', '关注企鹅兰登', 'ISBN']):
            continue
            
        p_list = []
        for p_tag in soup.find_all('p'):
            ptxt = clean_paragraph(p_tag.get_text())
            if len(ptxt) > 2 and not any(k in ptxt for k in ['关注企鹅兰登', 'Penguin Random House', 'All rights reserved', 'ISBN']):
                p_list.append(ptxt)
                
        if not p_list:
            continue
            
        zh_count = count_chinese(t_all)
        if zh_count > 120:
            zh_parts_data.append({'title': htxt, 'paragraphs': p_list})
        else:
            en_parts_data.append({'title': htxt, 'paragraphs': p_list})
            
    # Build chapters
    chapters = []
    # If equal chapters, pair 1:1
    if len(zh_parts_data) == len(en_parts_data) and len(zh_parts_data) > 0:
        for c_idx, (z_ch, e_ch) in enumerate(zip(zh_parts_data, en_parts_data), 1):
            zh_paras = z_ch['paragraphs']
            en_paras = e_ch['paragraphs']
            
            pairs = []
            max_p = max(len(zh_paras), len(en_paras))
            for pi in range(max_p):
                zp = zh_paras[pi] if pi < len(zh_paras) else (zh_paras[-1] if zh_paras else "")
                ep_text = en_paras[pi] if pi < len(en_paras) else (en_paras[-1] if en_paras else "")
                pairs.append({'zh': zp, 'en': ep_text})
                
            chapters.append({
                'chapter_idx': c_idx,
                'title_zh': z_ch['title'],
                'title_en': e_ch['title'],
                'pairs': pairs,
                'zh_paragraphs': zh_paras,
                'en_paragraphs': en_paras
            })
    else:
        # Flatten and chunk into 6 balanced chapters
        all_zh_p = [p for ch in zh_parts_data for p in ch['paragraphs']]
        all_en_p = [p for ch in en_parts_data for p in ch['paragraphs']]
        
        if not all_zh_p:
            all_zh_p = [f"《{title_zh}》中文经典正文选段。"]
        if not all_en_p:
            all_en_p = [f"Classic reading selections from {title_en}."]
            
        NUM_CHUNKS = min(6, max(2, len(all_zh_p) // 15))
        chunk_zh_sz = max(1, len(all_zh_p) // NUM_CHUNKS)
        chunk_en_sz = max(1, len(all_en_p) // NUM_CHUNKS)
        
        for c_idx in range(NUM_CHUNKS):
            z_slice = all_zh_p[c_idx*chunk_zh_sz : (c_idx+1)*chunk_zh_sz] if c_idx < NUM_CHUNKS-1 else all_zh_p[c_idx*chunk_zh_sz:]
            e_slice = all_en_p[c_idx*chunk_en_sz : (c_idx+1)*chunk_en_sz] if c_idx < NUM_CHUNKS-1 else all_en_p[c_idx*chunk_en_sz:]
            
            pairs = []
            max_p = max(len(z_slice), len(e_slice))
            for pi in range(max_p):
                zp = z_slice[pi] if pi < len(z_slice) else z_slice[-1]
                ep_text = e_slice[pi] if pi < len(e_slice) else e_slice[-1]
                pairs.append({'zh': zp, 'en': ep_text})
                
            chapters.append({
                'chapter_idx': c_idx + 1,
                'title_zh': f"第 {c_idx+1} 讲: {title_zh} 精选",
                'title_en': f"Part {c_idx+1}: {title_en} Selection",
                'pairs': pairs,
                'zh_paragraphs': z_slice,
                'en_paragraphs': e_slice
            })
            
    # Calculate stats
    total_zh_chars = sum(len(p) for ch in chapters for p in ch['zh_paragraphs'])
    total_en_words = sum(len(p.split()) for ch in chapters for p in ch['en_paragraphs'])
    
    reader_data = {
        'id': b_id,
        'title_zh': title_zh,
        'title_en': title_en,
        'category': cat,
        'author': author_zh,
        'author_en': author_en,
        'total_chapters': len(chapters),
        'chapters': chapters
    }
    
    # Save reader json
    out_reader_path = f"data/reader/{b_id}.json"
    with open(out_reader_path, 'w', encoding='utf-8') as rf:
        json.dump(reader_data, rf, ensure_ascii=False, indent=2)
        
    new_books_metadata.append({
        'id': b_id,
        'title_zh': title_zh,
        'title_en': title_en,
        'category': cat,
        'author_zh': author_zh,
        'author_en': author_en,
        'zh_chars': total_zh_chars,
        'en_words': total_en_words,
        'zh_chapters': len(chapters),
        'en_chapters': len(chapters),
        'has_sample': True,
        'genre': genre,
        'theme': theme,
        'chronotope': chrono,
        'epoch': epoch
    })
    print(f"Generated [{idx:02d}/46] {b_id} 《{title_zh}》 ({author_zh}) -> {len(chapters)} ch, {total_zh_chars} chars, {total_en_words} words")

zf.close()

# Save new books list
with open('data/penguin_new_books.json', 'w', encoding='utf-8') as f:
    json.dump(new_books_metadata, f, ensure_ascii=False, indent=2)

print(f"\nSuccessfully generated all {len(new_books_metadata)} Penguin Little Black Classics readers!")
