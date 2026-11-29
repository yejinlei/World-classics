# -*- coding: utf-8 -*-
import json

KNOWN_AUTHOR_CORRECTIONS = {
    "三个火枪手": ("亚历山大·仲马", "Alexandre Dumas"),
    "猎人笔记": ("伊凡·屠格涅夫", "Ivan Turgenev"),
    "基督山伯爵": ("亚历山大·仲马", "Alexandre Dumas"),
    "二十年后": ("亚历山大·仲马", "Alexandre Dumas"),
    "黑郁金香": ("亚历山大·仲马", "Alexandre Dumas"),
    "茶花女": ("小仲马", "Alexandre Dumas fils"),
    "巴黎圣母院": ("维克多·雨果", "Victor Hugo"),
    "悲惨世界": ("维克多·雨果", "Victor Hugo"),
    "九三年": ("维克多·雨果", "Victor Hugo"),
    "红与黑": ("司汤达", "Stendhal"),
    "帕尔马修道院": ("司汤达", "Stendhal"),
    "高老头": ("奥诺雷·德·巴尔扎克", "Honoré de Balzac"),
    "欧也妮·葛朗台": ("奥诺雷·德·巴尔扎克", "Honoré de Balzac"),
    "包法利夫人": ("居斯塔夫·福楼拜", "Gustave Flaubert"),
    "情感教育": ("居斯塔夫·福楼拜", "Gustave Flaubert"),
    "战争与和平": ("列夫·托尔斯泰", "Leo Tolstoy"),
    "安娜·卡列尼娜": ("列夫·托尔斯泰", "Leo Tolstoy"),
    "复活": ("列夫·托尔斯泰", "Leo Tolstoy"),
    "罪与罚": ("费奥多尔·陀思妥耶夫斯基", "Fyodor Dostoevsky"),
    "卡拉马佐夫兄弟": ("费奥多尔·陀思妥耶夫斯基", "Fyodor Dostoevsky"),
    "白痴": ("费奥多尔·陀思妥耶夫斯基", "Fyodor Dostoevsky"),
    "死屋手记": ("费奥多尔·陀思妥耶夫斯基", "Fyodor Dostoevsky"),
    "地下室手记": ("费奥多尔·陀思妥耶夫斯基", "Fyodor Dostoevsky"),
    "傲慢与偏见": ("简·奥斯汀", "Jane Austen"),
    "理智与情感": ("简·奥斯汀", "Jane Austen"),
    "爱玛": ("简·奥斯汀", "Jane Austen"),
    "劝导": ("简·奥斯汀", "Jane Austen"),
    "简·爱": ("夏洛蒂·勃朗特", "Charlotte Brontë"),
    "呼啸山庄": ("艾米莉·勃朗特", "Emily Brontë"),
    "艾格妮丝·格雷": ("安妮·勃朗特", "Anne Brontë"),
    "大卫·科波菲尔": ("查尔斯·狄更斯", "Charles Dickens"),
    "双城记": ("查尔斯·狄更斯", "Charles Dickens"),
    "远大前程": ("查尔斯·狄更斯", "Charles Dickens"),
    "雾都孤儿": ("查尔斯·狄更斯", "Charles Dickens"),
    "艰难时世": ("查尔斯·狄更斯", "Charles Dickens"),
    "双重赔偿": ("詹姆斯·凯恩", "James M. Cain"),
    "邮差总按两遍铃": ("詹姆斯·凯恩", "James M. Cain"),
    "马耳他之鹰": ("达希尔·哈米特", "Dashiell Hammett"),
    "瘦子": ("达希尔·哈米特", "Dashiell Hammett"),
    "玻璃钥匙": ("达希尔·哈米特", "Dashiell Hammett"),
    "红收割": ("达希尔·哈米特", "Dashiell Hammett"),
    "无人生还": ("阿加莎·克里斯蒂", "Agatha Christie"),
    "罗杰疑案": ("阿加莎·克里斯蒂", "Agatha Christie"),
    "东方快车谋杀案": ("阿加莎·克里斯蒂", "Agatha Christie"),
    "尼罗河上的惨案": ("阿加莎·克里斯蒂", "Agatha Christie"),
    "福尔摩斯探案集": ("阿瑟·柯南·道尔", "Arthur Conan Doyle"),
    "巴斯克维尔的猎犬": ("阿瑟·柯南·道尔", "Arthur Conan Doyle"),
    "四签名": ("阿瑟·柯南·道尔", "Arthur Conan Doyle"),
    "血字的研究": ("阿瑟·柯南·道尔", "Arthur Conan Doyle"),
    "最后致意": ("阿瑟·柯南·道尔", "Arthur Conan Doyle"),
    "莫尔格街凶杀案": ("埃德加·爱伦·坡", "Edgar Allan Poe"),
    "黑猫": ("埃德加·爱伦·坡", "Edgar Allan Poe"),
    "厄舍府的倒塌": ("埃德加·爱伦·坡", "Edgar Allan Poe"),
    "金甲虫": ("埃德加·爱伦·坡", "Edgar Allan Poe"),
    "红死病的假面具": ("埃德加·爱伦·坡", "Edgar Allan Poe"),
    "老人与海": ("欧内斯特·海明威", "Ernest Hemingway"),
    "太阳照常升起": ("欧内斯特·海明威", "Ernest Hemingway"),
    "永别了，武器": ("欧内斯特·海明威", "Ernest Hemingway"),
    "丧钟为谁而鸣": ("欧内斯特·海明威", "Ernest Hemingway"),
    "乞力马扎罗的雪": ("欧内斯特·海明威", "Ernest Hemingway"),
    "了不起的盖茨比": ("F. 斯科特·菲茨杰拉德", "F. Scott Fitzgerald"),
    "夜色温柔": ("F. 斯科特·菲茨杰拉德", "F. Scott Fitzgerald"),
    "最后的大亨": ("F. 斯科特·菲茨杰拉德", "F. Scott Fitzgerald"),
    "人间天堂": ("F. 斯科特·菲茨杰拉德", "F. Scott Fitzgerald"),
    "返老还童": ("F. 斯科特·菲茨杰拉德", "F. Scott Fitzgerald"),
    "汤姆·索亚历险记": ("马克·吐温", "Mark Twain"),
    "哈克贝利·费恩历险记": ("马克·吐温", "Mark Twain"),
    "王子与贫儿": ("马克·吐温", "Mark Twain"),
    "百万英镑": ("马克·吐温", "Mark Twain"),
    "卡拉维拉斯县驰名的跳蛙": ("马克·吐温", "Mark Twain"),
    "白鲸": ("赫尔曼·梅尔维尔", "Herman Melville"),
    "抄写员巴特比": ("赫尔曼·梅尔维尔", "Herman Melville"),
    "比利·伯德": ("赫尔曼·梅尔维尔", "Herman Melville"),
    "红字": ("纳撒尼尔·霍桑", "Nathaniel Hawthorne"),
    "七角阁楼": ("纳撒尼尔·霍桑", "Nathaniel Hawthorne"),
    "野性的呼唤": ("杰克·伦敦", "Jack London"),
    "白牙": ("杰克·伦敦", "Jack London"),
    "海狼": ("杰克·伦敦", "Jack London"),
    "马丁·伊登": ("杰克·伦敦", "Jack London"),
    "热爱生命": ("杰克·伦敦", "Jack London"),
    "生火": ("杰克·伦敦", "Jack London"),
    "变形记": ("弗兰茨·卡夫卡", "Franz Kafka"),
    "审判": ("弗兰茨·卡夫卡", "Franz Kafka"),
    "城堡": ("弗兰茨·卡夫卡", "Franz Kafka"),
    "饥饿艺术家": ("弗兰茨·卡夫卡", "Franz Kafka"),
    "致父亲的信": ("弗兰茨·卡夫卡", "Franz Kafka"),
    "尤利西斯": ("詹姆斯·乔伊斯", "James Joyce"),
    "青年艺术家的画像": ("詹姆斯·乔伊斯", "James Joyce"),
    "都柏林人": ("詹姆斯·乔伊斯", "James Joyce"),
    "达洛维夫人": ("弗吉尼亚·伍尔夫", "Virginia Woolf"),
    "到灯塔去": ("弗吉尼亚·伍尔夫", "Virginia Woolf"),
    "奥兰多": ("弗吉尼亚·伍尔夫", "Virginia Woolf"),
    "一间自己的房间": ("弗吉尼亚·伍尔夫", "Virginia Woolf"),
    "海浪": ("弗吉尼亚·伍尔夫", "Virginia Woolf"),
    "月亮和六便士": ("威廉·萨默塞特·毛姆", "W. Somerset Maugham"),
    "人性的枷锁": ("威廉·萨默塞特·毛姆", "W. Somerset Maugham"),
    "刀锋": ("威廉·萨默塞特·毛姆", "W. Somerset Maugham"),
    "面纱": ("威廉·萨默塞特·毛姆", "W. Somerset Maugham"),
    "雨": ("威廉·萨默塞特·毛姆", "W. Somerset Maugham"),
    "道林·格雷的画像": ("奥斯卡·王尔德", "Oscar Wilde"),
    "快乐王子": ("奥斯卡·王尔德", "Oscar Wilde"),
    "夜莺与玫瑰": ("奥斯卡·王尔德", "Oscar Wilde"),
    "自私的巨人": ("奥斯卡·王尔德", "Oscar Wilde"),
    "不可儿戏": ("奥斯卡·王尔德", "Oscar Wilde"),
    "温夫人的扇子": ("奥斯卡·王尔德", "Oscar Wilde"),
    "狱中记": ("奥斯卡·王尔德", "Oscar Wilde"),
    "局外人": ("阿尔贝·加缪", "Albert Camus"),
    "鼠疫": ("阿尔贝·加缪", "Albert Camus"),
    "西西弗神话": ("阿尔贝·加缪", "Albert Camus"),
    "堕落": ("阿尔贝·加缪", "Albert Camus"),
    "反抗者": ("阿尔贝·加缪", "Albert Camus"),
    "恶之花": ("夏尔·波德莱尔", "Charles Baudelaire"),
    "巴黎的忧郁": ("夏尔·波德莱尔", "Charles Baudelaire"),
    "地狱一季": ("阿尔蒂尔·兰波", "Arthur Rimbaud"),
    "彩画集": ("阿尔蒂尔·兰波", "Arthur Rimbaud"),
    "查拉图斯特拉如是说": ("弗里德里希·尼采", "Friedrich Nietzsche"),
    "善恶的彼岸": ("弗里德里希·尼采", "Friedrich Nietzsche"),
    "悲剧的诞生": ("弗里德里希·尼采", "Friedrich Nietzsche"),
    "偶像的黄昏": ("弗里德里希·尼采", "Friedrich Nietzsche"),
    "瞧！这个人": ("弗里德里希·尼采", "Friedrich Nietzsche"),
    "共产党宣言": ("卡尔·马克思 / 弗里德里希·恩格斯", "Karl Marx / Friedrich Engels"),
    "资本论（节选）": ("卡尔·马克思", "Karl Marx"),
    "1844年经济学哲学手稿": ("卡尔·马克思", "Karl Marx"),
    "论人类不平等的起源和基础": ("让-雅克·卢梭", "Jean-Jacques Rousseau"),
    "社会契约论": ("让-雅克·卢梭", "Jean-Jacques Rousseau"),
    "忏悔录": ("让-雅克·卢梭", "Jean-Jacques Rousseau"),
    "爱弥儿": ("让-雅克·卢梭", "Jean-Jacques Rousseau"),
    "哲学通信": ("伏尔泰", "Voltaire"),
    "老实人": ("伏尔泰", "Voltaire"),
    "天真汉": ("伏尔泰", "Voltaire"),
    "论法的精神": ("孟德斯鸠", "Montesquieu"),
    "波斯人信札": ("孟德斯鸠", "Montesquieu"),
    "纯粹理性批判": ("伊曼努尔·康德", "Immanuel Kant"),
    "实践理性批判": ("伊曼努尔·康德", "Immanuel Kant"),
    "判断力批判": ("伊曼努尔·康德", "Immanuel Kant"),
    "永久和平论": ("伊曼努尔·康德", "Immanuel Kant"),
    "作为意志和表象的世界": ("亚瑟·叔本华", "Arthur Schopenhauer"),
    "人生的智慧": ("亚瑟·叔本华", "Arthur Schopenhauer"),
    "附录与补遗": ("亚瑟·叔本华", "Arthur Schopenhauer"),
    "浮士德": ("约翰·沃尔夫冈·冯·歌德", "Johann Wolfgang von Goethe"),
    "少年维特之烦恼": ("约翰·沃尔夫冈·冯·歌德", "Johann Wolfgang von Goethe"),
    "亲和力": ("约翰·沃尔夫冈·冯·歌德", "Johann Wolfgang von Goethe"),
    "阴谋与爱情": ("弗里德里希·席勒", "Friedrich Schiller"),
    "强盗": ("弗里德里希·席勒", "Friedrich Schiller"),
    "审美教育书简": ("弗里德里希·席勒", "Friedrich Schiller"),
    "叶甫盖尼·奥涅金": ("亚历山大·普希金", "Alexander Pushkin"),
    "上尉的女儿": ("亚历山大·普希金", "Alexander Pushkin"),
    "黑桃皇后": ("亚历山大·普希金", "Alexander Pushkin"),
    "别尔金小说集": ("亚历山大·普希金", "Alexander Pushkin"),
    "死魂灵": ("尼古拉·果戈理", "Nikolai Gogol"),
    "钦差大臣": ("尼古拉·果戈理", "Nikolai Gogol"),
    "外套": ("尼古拉·果戈理", "Nikolai Gogol"),
    "鼻涕": ("尼古拉·果戈理", "Nikolai Gogol"),
    "契诃夫短篇小说选": ("安东·契诃夫", "Anton Chekhov"),
    "变色龙": ("安东·契诃夫", "Anton Chekhov"),
    "装在套子里的人": ("安东·契诃夫", "Anton Chekhov"),
    "樱桃园": ("安东·契诃夫", "Anton Chekhov"),
    "万尼亚舅舅": ("安东·契诃夫", "Anton Chekhov"),
    "三姊妹": ("安东·契诃夫", "Anton Chekhov"),
    "海鸥": ("安东·契诃夫", "Anton Chekhov"),
    "童年": ("马克西姆·高尔基", "Maxim Gorky"),
    "在人间": ("马克西姆·高尔基", "Maxim Gorky"),
    "我的大学": ("马克西姆·高尔基", "Maxim Gorky"),
    "母亲": ("马克西姆·高尔基", "Maxim Gorky"),
    "底层": ("马克西姆·高尔基", "Maxim Gorky"),
    "静静的顿河": ("米哈伊尔·肖洛霍夫", "Mikhail Sholokhov"),
    "一个人的遭遇": ("米哈伊尔·肖洛霍夫", "Mikhail Sholokhov"),
    "大师与玛格丽特": ("米哈伊尔·布尔加科夫", "Mikhail Bulgakov"),
    "狗心": ("米哈伊尔·布尔加科夫", "Mikhail Bulgakov"),
    "白卫军": ("米哈伊尔·布尔加科夫", "Mikhail Bulgakov"),
    "日瓦戈医生": ("鲍里斯·帕斯捷尔纳克", "Boris Pasternak"),
    "古希腊神话与传说": ("古希腊传说 / 斯威布 编", "Greek Mythology / Gustav Schwab"),
    "伊利亚特": ("荷马", "Homer"),
    "奥德赛": ("荷马", "Homer"),
    "被缚的普罗米修斯": ("埃斯库罗斯", "Aeschylus"),
    "俄狄浦斯王": ("索福克勒斯", "Sophocles"),
    "安提戈涅": ("索福克勒斯", "Sophocles"),
    "美狄亚": ("欧里庇得斯", "Euripides"),
    "理想国": ("柏拉图", "Plato"),
    "申辩篇": ("柏拉图", "Plato"),
    "会饮篇": ("柏拉图", "Plato"),
    "尼各马可伦理学": ("亚里士多德", "Aristotle"),
    "诗学": ("亚里士多德", "Aristotle"),
    "政治学": ("亚里士多德", "Aristotle"),
    "神曲": ("但丁·阿利吉耶里", "Dante Alighieri"),
    "新生": ("但丁·阿利吉耶里", "Dante Alighieri"),
    "十日谈": ("乔万尼·薄伽丘", "Giovanni Boccaccio"),
    "歌集": ("弗朗切斯科·彼特拉克", "Francesco Petrarch"),
    "君主论": ("尼可罗·马基雅维利", "Niccolò Machiavelli"),
    "堂吉诃德": ("米格尔·德·塞万提斯", "Miguel de Cervantes"),
    "惩恶扬善故事集": ("米格尔·德·塞万提斯", "Miguel de Cervantes"),
    "一千零一夜": ("阿拉伯民间故事集", "One Thousand and One Nights"),
    "鲁滨逊漂流记": ("丹尼尔·笛福", "Daniel Defoe"),
    "摩尔·弗兰德斯": ("丹尼尔·笛福", "Daniel Defoe"),
    "格列佛游记": ("乔纳森·斯威夫特", "Jonathan Swift"),
    "一个木桶的故事": ("乔纳森·斯威夫特", "Jonathan Swift"),
    "爱丽丝梦游仙境": ("刘易斯·卡罗尔", "Lewis Carroll"),
    "爱丽丝镜中奇遇记": ("刘易斯·卡罗尔", "Lewis Carroll"),
    "金银岛": ("罗伯特·路易斯·史蒂文森", "Robert Louis Stevenson"),
    "化身博士": ("罗伯特·路易斯·史蒂文森", "Robert Louis Stevenson"),
    "绑架": ("罗伯特·路易斯·史蒂文森", "Robert Louis Stevenson"),
    "卡斯特桥市长": ("托马斯·哈代", "Thomas Hardy"),
    "德伯家的苔丝": ("托马斯·哈代", "Thomas Hardy"),
    "无名的裘德": ("托马斯·哈代", "Thomas Hardy"),
    "还乡": ("托马斯·哈代", "Thomas Hardy"),
    "丛林之书": ("约瑟夫·鲁德亚德·吉卜林", "Rudyard Kipling"),
    "吉姆": ("约瑟夫·鲁德亚德·吉卜林", "Rudyard Kipling"),
    "黑暗的心": ("约瑟夫·康拉德", "Joseph Conrad"),
    "吉姆爷": ("约瑟夫·康拉德", "Joseph Conrad"),
    "秘密间谍": ("约瑟夫·康拉德", "Joseph Conrad"),
    "时间机器": ("H. G. 威尔斯", "H. G. Wells"),
    "世界大战": ("H. G. 威尔斯", "H. G. Wells"),
    "隐形人": ("H. G. 威尔斯", "H. G. Wells"),
    "莫洛博士岛": ("H. G. 威尔斯", "H. G. Wells"),
    "美丽新世界": ("阿道司·赫胥黎", "Aldous Huxley"),
    "一九八四": ("乔治·奥威尔", "George Orwell"),
    "动物农场": ("乔治·奥威尔", "George Orwell"),
    "缅甸岁月": ("乔治·奥威尔", "George Orwell"),
    "巴黎伦敦落魄记": ("乔治·奥威尔", "George Orwell")
}

def main():
    import os
    workspace = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    books_file = os.path.join(workspace, "data", "books_web.json")
    catalog_file = os.path.join(workspace, "data", "catalog.json")
    
    with open(books_file, "r", encoding="utf-8") as f:
        data = json.load(f)
    books = data["books"]
    
    fixed_count = 0
    for b in books:
        t = b.get("title_zh", "")
        # Check correction
        for k, (az, ae) in KNOWN_AUTHOR_CORRECTIONS.items():
            if k in t or t in k:
                if b.get("author_zh") != az or b.get("author") != az:
                    b["author_zh"] = az
                    b["author"] = az
                    b["author_en"] = ae
                    fixed_count += 1
                break
        
        # Clean up any leftover translator/editor keywords
        cur_a = b.get("author_zh") or b.get("author") or ""
        if "译" in cur_a or "编" in cur_a or "经典" in cur_a:
            for k, (az, ae) in KNOWN_AUTHOR_CORRECTIONS.items():
                if k in t or t in k:
                    b["author_zh"] = az
                    b["author"] = az
                    b["author_en"] = ae
                    fixed_count += 1
                    break
        
        # Ensure consistency between author and author_zh
        a = b.get("author") or b.get("author_zh") or "世界文学大师"
        b["author"] = a
        b["author_zh"] = a
        if not b.get("author_en"):
            b["author_en"] = "World Classic Master"
            
    print(f"修正了 {fixed_count} 处创作者信息！")
    
    with open(books_file, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    
    with open(catalog_file, "r", encoding="utf-8") as f:
        cat_data = json.load(f)
    cat_data["books"] = books
    with open(catalog_file, "w", encoding="utf-8") as f:
        json.dump(cat_data, f, ensure_ascii=False, indent=2)
    print("已同步更新 books_web.json 与 catalog.json")

if __name__ == "__main__":
    main()
