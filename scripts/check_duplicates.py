import json
import re

with open('data/books_web.json', 'r', encoding='utf-8') as f:
    existing_books = json.load(f)['books']

existing_titles = [b['title_zh'].strip() for b in existing_books]

penguin_titles = [
    (1, "贝尔科洛蕾夫人与神父", "薄伽丘", "Giovanni Boccaccio"),
    (2, "泄密的心", "埃德加·爱伦·坡", "Edgar Allan Poe"),
    (3, "醋栗", "安东·契诃夫", "Anton Chekhov"),
    (4, "一个人需要许多土地吗？", "列夫·托尔斯泰", "Leo Tolstoy"),
    (5, "一颗简单的心", "居斯塔夫·福楼拜", "Gustave Flaubert"),
    (6, "傻子的一生", "芥川龙之介", "Ryunosuke Akutagawa"),
    (7, "萎缩的胳膊", "托马斯·哈代", "Thomas Hardy"),
    (8, "樱花树下的清酒", "吉田兼好", "Yoshida Kenko"),
    (9, "虎！虎！", "约瑟夫·鲁德亚德·吉卜林", "Rudyard Kipling"),
    (10, "给一个青年诗人的十封信", "莱内·马利亚·里尔克", "Rainer Maria Rilke"),
    (11, "只有乏味的人会在早餐时才华横溢", "奥斯卡·王尔德", "Oscar Wilde"),
    (12, "蛇蝎美人", "居斯塔夫·福楼拜", "Gustave Flaubert"),
    (13, "打火匣", "汉斯·克里斯蒂安·安徒生", "Hans Christian Andersen"),
    (14, "被偷的白象", "马克·吐温", "Mark Twain"),
    (15, "无神论者做弥撒", "奥诺雷·德·巴尔扎克", "Honoré de Balzac"),
    (16, "显微镜下的失误", "H. G. 威尔斯", "H. G. Wells"),
    (17, "明天", "约瑟夫·康拉德", "Joseph Conrad"),
    (18, "夜晚在我周围变暗", "艾米莉·勃朗特", "Emily Brontë"),
    (19, "一种可怕的美诞生了", "威廉·巴特勒·叶芝", "William Butler Yeats"),
    (20, "被视为艺术的谋杀案", "托马斯·德·昆西", "Thomas De Quincey"),
    (21, "漂亮的卡桑德拉", "简·奥斯汀", "Jane Austen"),
    (22, "温顺的女人", "费奥多尔·陀思妥耶夫斯基", "Fyodor Dostoevsky"),
    (23, "猫与维纳斯", "让·德·拉·封丹", "Jean de La Fontaine"),
    (24, "黄昏之读", "查尔斯·狄更斯", "Charles Dickens"),
    (25, "一个可怕的故事是如何被一条普通的屠夫的狗公之于众的", "达·芬奇", "Leonardo da Vinci"),
    (26, "亚瑟·萨维尔勋爵的罪行", "奥斯卡·王尔德", "Oscar Wilde"),
    (27, "伊凡·伊里奇之死", "列夫·托尔斯泰", "Leo Tolstoy"),
    (28, "我们为何为同一件事哭和笑", "米歇尔·德·蒙田", "Michel de Montaigne"),
    (29, "我的生命是一杆上实弹的枪", "艾米莉·狄金森", "Emily Dickinson"),
    (30, "独自在黑夜的海滩上", "沃尔特·惠特曼", "Walt Whitman"),
    (31, "弗勒希小传", "弗吉尼亚·伍尔夫", "Virginia Woolf"),
    (32, "绿茶", "谢里丹·勒法努", "Sheridan Le Fanu"),
    (33, "瑞普·凡·温克尔", "华盛顿·欧文", "Washington Irving"),
    (34, "黑桃皇后", "亚历山大·普希金", "Alexander Pushkin"),
    (35, "沙人", "E. T. A. 霍夫曼", "E. T. A. Hoffmann"),
    (36, "断篇残句，略记迷思", "约翰·沃尔夫冈·冯·歌德", "Johann Wolfgang von Goethe"),
    (37, "怎奈唇寒口难开", "查尔斯·狄更斯", "Charles Dickens"),
    (38, "我亲爱的父亲", "弗兰茨·卡夫卡", "Franz Kafka"),
    (39, "在我面前摇晃着的，不是一把刀子吗？", "威廉·莎士比亚", "William Shakespeare"),
    (40, "苏格拉底的申辩", "柏拉图", "Plato"),
    (41, "鬼哭", "蒲松龄", "Pu Songling"),
    (42, "黄色墙纸", "夏洛特·珀金斯·吉尔曼", "Charlotte Perkins Gilman"),
    (43, "清算", "卡尔·马克思", "Karl Marx"),
    (44, "地毯上的花纹", "亨利·詹姆斯", "Henry James"),
    (45, "蝴蝶漫天", "松尾芭蕉", "Matsuo Basho"),
    (46, "掀开的面纱", "乔治·艾略特", "George Eliot"),
    (47, "布里尔小姐", "凯瑟琳·曼斯菲尔德", "Katherine Mansfield"),
    (48, "七个被绞死的人", "列昂尼德·安德列耶夫", "Leonid Andreyev"),
    (49, "我为什么如此聪明", "弗里德里希·尼采", "Friedrich Nietzsche"),
    (50, "无理之诗", "爱德华·利尔", "Edward Lear")
]

duplicates = []
unique_books = []

for num, title, author_zh, author_en in penguin_titles:
    # Check exact or partial match
    is_dup = False
    dup_reason = ""
    for ex_t in existing_titles:
        if title == ex_t:
            is_dup = True
            dup_reason = f"完全相同: 《{ex_t}》"
            break
        # Check special similarities like 萎缩的胳臂 vs 萎缩的胳膊, 掀起的面纱 vs 掀开的面纱
        if ("萎缩" in title and "萎缩" in ex_t) or ("面纱" in title and "面纱" in ex_t and "毛姆" not in author_zh and "艾略特" in author_zh):
            is_dup = True
            dup_reason = f"高度相似已存在: 《{ex_t}》"
            break
        if "瑞普·凡·温克尔" in title and "瑞普·凡·温克尔" in ex_t:
            is_dup = True
            dup_reason = f"完全相同篇目: 《{ex_t}》"
            break
            
    if is_dup:
        duplicates.append((num, title, author_zh, dup_reason))
    else:
        unique_books.append((num, title, author_zh, author_en))

print(f"=== 重复/已存在书籍 ({len(duplicates)} 部，坚决剔除) ===")
for d in duplicates:
    print(f"  [{d[0]:02d}] 《{d[1]}》({d[2]}) -> {d[3]}")

print(f"\n=== 全新独特企鹅小黑书名著 ({len(unique_books)} 部，将加入系统) ===")
for u in unique_books:
    print(f"  [{u[0]:02d}] 《{u[1]}》 -> 作者: {u[2]} ({u[3]})")
