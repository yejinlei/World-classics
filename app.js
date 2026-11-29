const DEFAULT_ADVANCED_STATS = {"top_authors": [{"name": "杰克·伦敦", "count": 25, "chars": 113.3}, {"name": "居伊·德·莫泊桑", "count": 19, "chars": 114.5}, {"name": "奥诺雷·德·巴尔扎克", "count": 16, "chars": 160.6}, {"name": "欧内斯特·海明威", "count": 8, "chars": 59.5}, {"name": "查尔斯·狄更斯", "count": 8, "chars": 90.1}, {"name": "C. S. 刘易斯", "count": 7, "chars": 58.8}, {"name": "马克·吐温", "count": 7, "chars": 83.5}, {"name": "奥斯卡·王尔德", "count": 7, "chars": 22.7}, {"name": "弗吉尼亚·伍尔夫", "count": 7, "chars": 79.8}, {"name": "伊凡·屠格涅夫", "count": 7, "chars": 87.0}], "treemap_data": [{"name": "不列颠群岛文学圈 (British Isles)", "value": 141, "children": [{"name": "C. S. 刘易斯", "value": 7}, {"name": "威廉·萨默塞特·毛姆", "value": 6}, {"name": "查尔斯·狄更斯", "value": 6}, {"name": "弗吉尼亚·伍尔夫", "value": 6}, {"name": "奥斯卡·王尔德", "value": 5}, {"name": "阿瑟·柯南·道尔", "value": 5}]}, {"name": "法兰西欧陆文学圈 (French Literature)", "value": 53, "children": [{"name": "居伊·德·莫泊桑", "value": 19}, {"name": "奥诺雷·德·巴尔扎克", "value": 15}, {"name": "儒勒·凡尔纳", "value": 4}, {"name": "让-雅克·卢梭", "value": 2}, {"name": "安托万·德·圣-埃克苏佩里", "value": 2}, {"name": "勒内·笛卡尔", "value": 2}]}, {"name": "北美新大陆文学圈 (North America)", "value": 77, "children": [{"name": "杰克·伦敦", "value": 25}, {"name": "欧内斯特·海明威", "value": 8}, {"name": "马克·吐温", "value": 6}, {"name": "华盛顿·欧文", "value": 5}, {"name": "F. 斯科特·菲茨杰拉德", "value": 4}, {"name": "纳撒尼尔·霍桑", "value": 3}]}, {"name": "斯拉夫俄国文学圈 (Russian Literature)", "value": 15, "children": [{"name": "伊凡·屠格涅夫", "value": 7}, {"name": "列夫·托尔斯泰", "value": 2}, {"name": "陀思妥耶夫斯基", "value": 2}, {"name": "屠格涅夫", "value": 2}, {"name": "尼古拉·果戈理", "value": 1}, {"name": "安东·契诃夫", "value": 1}]}, {"name": "古希腊罗马古典哲学 (Greco-Roman Roots)", "value": 6, "children": [{"name": "亚里士多德", "value": 3}, {"name": "柏拉图", "value": 2}, {"name": "伊索", "value": 1}]}, {"name": "德奥与北欧文学圈 (Germanic & Nordic)", "value": 10, "children": [{"name": "斯蒂芬·茨威格", "value": 1}, {"name": "威廉·豪夫", "value": 1}, {"name": "汉斯·克里斯蒂安·安徒生", "value": 1}, {"name": "格林兄弟", "value": 1}, {"name": "弗里德里希·席勒", "value": 1}, {"name": "约翰·沃尔夫冈·冯·歌德", "value": 1}]}], "scatter_data": [[33.91, 18.73, 51, "小妇人", "路易莎·梅·奥尔科特", "综合名篇大系"], [15.57, 7.09, 61, "月亮与六便士", "威廉·萨默塞特·毛姆", "综合名篇大系"], [13.98, 7.27, 85, "面纱", "威廉·萨默塞特·毛姆", "综合名篇大系"], [13.58, 6.37, 19, "美丽新世界", "阿道司·赫胥黎", "综合名篇大系"], [8.69, 3.72, 18, "没有女人的男人们：海明威短篇小说选", "欧内斯特·海明威", "综合名篇大系"], [9.7, 4.6, 6, "流动的盛宴", "欧内斯特·海明威", "综合名篇大系"], [17.77, 9.92, 26, "股票大作手回忆录", "埃德温·勒菲弗", "综合名篇大系"], [21.08, 11.42, 5, "心是孤独的猎手", "卡森·麦卡勒斯", "综合名篇大系"], [13.53, 6.07, 15, "非洲的百万富翁", "格兰特·艾伦", "综合名篇大系"], [12.2, 6.97, 21, "钟形罩", "西尔维娅·普拉斯", "综合名篇大系"], [18.7, 9.51, 4, "一个陌生女人的来信：茨威格中短篇小说选", "斯蒂芬·茨威格", "综合名篇大系"], [7.96, 3.8, 30, "从地球到月球", "儒勒·凡尔纳", "综合名篇大系"], [29.31, 15.93, 55, "曼斯菲尔德庄园", "简·奥斯汀", "综合名篇大系"], [6.48, 2.94, 5, "炉边蟋蟀", "查尔斯·狄更斯", "综合名篇大系"], [24.08, 10.78, 5, "夜色温柔", "F. 斯科特·菲茨杰拉德", "综合名篇大系"], [7.44, 4.13, 17, "魔法师的外甥", "C. S. 刘易斯", "综合名篇大系"], [6.92, 3.48, 21, "狮子、女巫与魔衣柜", "C. S. 刘易斯", "综合名篇大系"], [9.13, 4.85, 18, "能言马与男孩", "C. S. 刘易斯", "综合名篇大系"], [8.15, 4.51, 18, "凯斯宾王子", "C. S. 刘易斯", "综合名篇大系"], [9.34, 5.24, 4, "黎明踏浪号", "C. S. 刘易斯", "综合名篇大系"], [9.85, 5.15, 18, "银椅", "C. S. 刘易斯", "综合名篇大系"], [7.93, 4.34, 18, "最后一战", "C. S. 刘易斯", "综合名篇大系"], [9.84, 4.12, 14, "书屋环游记", "克里斯托弗·莫利", "综合名篇大系"], [23.05, 10.97, 12, "返老还童：菲茨杰拉德短篇小说选", "F. 斯科特·菲茨杰拉德", "综合名篇大系"], [23.29, 10.7, 26, "摸彩：雪莉·杰克逊短篇小说选", "雪莉·杰克逊", "综合名篇大系"], [15.91, 8.33, 7, "林肯传", "戴尔·卡耐基", "综合名篇大系"], [12.66, 6.62, 11, "聪明的消遣：毛姆谈英国文学", "威廉·萨默塞特·毛姆", "综合名篇大系"], [4.97, 2.5, 9, "特斯拉自传", "尼古拉·特斯拉", "综合名篇大系"], [15.23, 8.55, 33, "剧院风情", "威廉·萨默塞特·毛姆", "综合名篇大系"], [16.09, 8.48, 13, "一个想象力丰富的女人：哈代短篇小说选", "托马斯·哈代", "综合名篇大系"], [19.32, 11.21, 4, "邦斯舅舅", "奥诺雷·德·巴尔扎克", "综合名篇大系"], [13.83, 6.29, 38, "王子与贫儿", "马克·吐温", "综合名篇大系"], [5.97, 3.44, 32, "老实人", "伏尔泰", "综合名篇大系"], [6.78, 3.71, 5, "长腿叔叔", "简·韦伯斯特", "综合名篇大系"], [11.26, 6.53, 5, "欧也妮·葛朗台", "奥诺雷·德·巴尔扎克", "综合名篇大系"], [6.12, 1.9, 153, "永不凋谢的紫罗兰——英美爱情诗歌选", "英美抒情诗人群星", "综合名篇大系"], [22.84, 13.06, 4, "豪夫童话", "威廉·豪夫", "综合名篇大系"], [9.02, 4.33, 11, "伤心咖啡馆之歌", "卡森·麦卡勒斯", "综合名篇大系"], [6.07, 3.24, 12, "青鸟", "莫里斯·梅特林克", "综合名篇大系"], [7.73, 3.93, 8, "坎特维尔的幽灵——奥斯卡·王尔德短篇小说选", "奥斯卡·王尔德", "综合名篇大系"], [8.18, 4.19, 30, "彼得兔的故事", "碧雅翠丝·波特", "综合名篇大系"], [11.11, 4.89, 10, "热爱生命：杰克·伦敦短篇小说选", "杰克·伦敦", "综合名篇大系"], [7.73, 4.27, 29, "老屋子", "汉斯·克里斯蒂安·安徒生", "综合名篇大系"], [3.6, 1.75, 158, "莎士比亚十四行诗集", "威廉·莎士比亚", "综合名篇大系"], [15.31, 8.4, 12, "生活的真相：毛姆短篇小说选", "威廉·萨默塞特·毛姆", "综合名篇大系"], [15.93, 10.31, 13, "高老头", "奥诺雷·德·巴尔扎克", "综合名篇大系"], [10.49, 5.99, 25, "波兰吹号手", "埃里克·凯利", "综合名篇大系"], [7.38, 4.22, 22, "居里夫人的故事", "艾芙·居里", "综合名篇大系"], [12.04, 7.91, 50, "格林童话", "格林兄弟", "综合名篇大系"], [24.32, 11.74, 20, "死魂灵", "尼古拉·果戈理", "综合名篇大系"], [8.49, 4.44, 9, "睡谷的传说：欧文奇幻短篇小说选", "华盛顿·欧文", "综合名篇大系"], [6.75, 3.8, 23, "彩虹鸽", "达恩·戈帕尔·穆克吉", "综合名篇大系"], [6.71, 3.82, 286, "伊索寓言", "伊索", "综合名篇大系"], [4.67, 2.8, 23, "涡堤孩", "弗里德里希·德·拉·莫特·富凯", "综合名篇大系"], [5.07, 1.29, 59, "西尔维娅·普拉斯诗集", "西尔维娅·普拉斯", "综合名篇大系"], [23.03, 11.74, 10, "刀锋", "威廉·萨默塞特·毛姆", "综合名篇大系"], [7.31, 3.51, 5, "黑暗的心", "约瑟夫·康拉德", "综合名篇大系"], [26.34, 13.84, 51, "马丁·伊登", "杰克·伦敦", "综合名篇大系"], [8.89, 5.17, 26, "如何享受人生，享受工作", "戴尔·卡耐基", "综合名篇大系"], [4.58, 4.66, 47, "列那狐", "中世纪民间叙事", "综合名篇大系"], [12.71, 6.45, 12, "牧师的黑面纱：霍桑短篇小说集", "纳撒尼尔·霍桑", "综合名篇大系"], [8.81, 3.58, 20, "小约翰", "弗雷德里克·凡·伊登", "综合名篇大系"], [7.16, 3.46, 48, "阴谋与爱情", "弗里德里希·席勒", "综合名篇大系"], [14.3, 6.7, 33, "弗兰肯斯坦", "玛丽·雪莱", "综合名篇大系"], [20.49, 9.68, 29, "乞力马扎罗的雪：海明威短篇小说选", "欧内斯特·海明威", "综合名篇大系"], [24.74, 15.0, 19, "物种起源", "查尔斯·达尔文", "综合名篇大系"], [2.76, 1.32, 87, "园丁集", "罗宾德拉纳特·泰戈尔", "综合名篇大系"], [2.47, 1.23, 104, "吉檀迦利", "罗宾德拉纳特·泰戈尔", "综合名篇大系"], [11.46, 5.84, 19, "小勋爵", "弗朗西丝·霍奇森·伯内特", "综合名篇大系"], [7.09, 3.52, 39, "木偶奇遇记", "卡洛·科洛迪", "综合名篇大系"], [23.61, 12.43, 38, "丛林故事", "约瑟夫·鲁德亚德·吉卜林", "综合名篇大系"], [18.59, 8.49, 7, "一个青年艺术家的画像", "詹姆斯·乔伊斯", "综合名篇大系"], [21.77, 11.71, 16, "像爱丽丝的小镇", "内维尔·舒特", "综合名篇大系"], [8.66, 4.23, 8, "少年维特的烦恼", "约翰·沃尔夫冈·冯·歌德", "综合名篇大系"], [9.1, 4.47, 92, "泪与笑", "纪伯伦·哈利勒·纪伯伦", "综合名篇大系"], [12.19, 4.88, 20, "伍尔夫读书笔记", "弗吉尼亚·伍尔夫", "综合名篇大系"], [2.68, 1.57, 10, "鹅妈妈的故事", "夏尔·佩罗", "综合名篇大系"], [7.3, 3.56, 9, "论人类不平等的起源和基础", "让-雅克·卢梭", "综合名篇大系"], [14.44, 7.54, 17, "失落的世界", "阿瑟·柯南·道尔", "综合名篇大系"], [17.22, 8.45, 28, "金手指", "伊安·弗莱明", "综合名篇大系"], [5.6, 2.25, 13, "曼殊斐尔小说集", "凯瑟琳·曼斯菲尔德", "综合名篇大系"], [13.97, 8.05, 5, "诺桑觉寺", "简·奥斯汀", "综合名篇大系"], [12.53, 7.23, 21, "小公主", "弗朗西丝·霍奇森·伯内特", "综合名篇大系"], [11.52, 5.84, 16, "柳林风声", "肯尼斯·格雷厄姆", "综合名篇大系"], [6.37, 3.88, 28, "奥兹国历险记", "弗兰克·鲍姆", "综合名篇大系"], [2.13, 1.02, 4, "莎乐美", "奥斯卡·王尔德", "综合名篇大系"], [4.28, 2.24, 24, "怪医杜立德", "休·洛夫廷", "综合名篇大系"], [9.88, 5.91, 56, "黑骏马", "安娜·休厄尔", "综合名篇大系"], [26.35, 13.7, 30, "猎人笔记", "伊凡·屠格涅夫", "综合名篇大系"], [24.18, 11.02, 47, "哈克贝利·费恩历险记", "马克·吐温", "综合名篇大系"], [8.13, 4.08, 29, "小鹿斑比", "费利克斯·萨尔腾", "综合名篇大系"], [13.47, 6.06, 40, "汤姆·索亚历险记", "马克·吐温", "综合名篇大系"], [3.91, 1.65, 10, "仲夏夜之梦", "威廉·莎士比亚", "综合名篇大系"], [4.95, 2.13, 10, "威尼斯商人", "威廉·莎士比亚", "综合名篇大系"], [6.9, 3.16, 7, "哈姆雷特", "威廉·莎士比亚", "综合名篇大系"], [34.8, 18.51, 41, "简爱", "夏洛蒂·勃朗特", "综合名篇大系"], [10.95, 4.61, 12, "了不起的盖茨比", "F. 斯科特·菲茨杰拉德", "综合名篇大系"], [3.41, 1.58, 30, "小王子", "安托万·德·圣-埃克苏佩里", "综合名篇大系"], [6.25, 2.78, 4, "野性的呼唤", "杰克·伦敦", "综合名篇大系"], [23.07, 12.18, 67, "傲慢与偏见", "简·奥斯汀", "综合名篇大系"], [12.16, 4.12, 6, "假如给我三天光明", "海伦·凯勒", "综合名篇大系"], [5.78, 3.01, 13, "动物庄园", "乔治·奥威尔", "综合名篇大系"], [18.52, 10.61, 31, "一九八四", "乔治·奥威尔", "综合名篇大系"], [16.25, 7.82, 18, "墙上的斑点——伍尔夫短篇小说选", "弗吉尼亚·伍尔夫", "综合名篇大系"], [21.05, 13.19, 4, "摩尔·弗兰德斯", "丹尼尔·笛福", "综合名篇大系"], [11.31, 5.55, 35, "波莉安娜", "埃莉诺·霍奇曼·波特", "综合名篇大系"], [11.26, 4.77, 7, "公主的月亮：詹姆斯·瑟伯童话集", "詹姆斯·瑟伯", "综合名篇大系"], [22.12, 10.81, 9, "走出非洲", "伊萨克·迪内森", "综合名篇大系"], [6.55, 3.26, 6, "巴巴拉少校", "乔治·萧伯纳", "社会文化经典"], [5.89, 3.02, 26, "悲观论集：英汉对照", "阿图尔·叔本华", "社会文化经典"], [11.41, 6.49, 14, "本杰明·富兰克林自传", "本杰明·富兰克林", "社会文化经典"], [11.0, 6.21, 28, "博兹札记：场景", "查尔斯·狄更斯", "社会文化经典"], [3.08, 1.78, 10, "博兹札记：我们的教区", "查尔斯·狄更斯", "社会文化经典"], [5.31, 0.01, 15, "第一哲学沉思录", "勒内·笛卡尔", "社会文化经典"], [12.83, 6.76, 18, "都柏林人", "詹姆斯·乔伊斯", "社会文化经典"], [1.66, 0.01, 6, "法律之路", "奥利弗·温德尔·霍姆斯", "社会文化经典"], [2.74, 1.48, 4, "妇女再研究", "奥诺雷·德·巴尔扎克", "社会文化经典"], [6.44, 3.58, 9, "高尔吉亚篇", "柏拉图", "社会文化经典"], [18.39, 10.31, 12, "高老头", "奥诺雷·德·巴尔扎克", "社会文化经典"], [5.85, 3.04, 17, "给这最后来的", "约翰·罗斯金", "社会文化经典"], [2.99, 1.74, 11, "公墓里的妓女及其他", "爱德华·卡彭特", "社会文化经典"], [14.34, 7.51, 12, "公务员", "奥诺雷·德·巴尔扎克", "社会文化经典"], [2.94, 1.57, 4, "公主", "D. H. 劳伦斯", "社会文化经典"], [9.6, 5.5, 7, "古物陈列室", "奥诺雷·德·巴尔扎克", "社会文化经典"], [4.51, 2.33, 211, "关于财富的形成与分配的思考", "安·罗伯特·雅克·杜尔哥", "社会文化经典"], [4.16, 0.01, 7, "会饮篇", "柏拉图", "社会文化经典"], [5.51, 3.56, 18, "局外人", "阿尔贝·加缪", "社会文化经典"], [8.85, 4.97, 42, "觉醒", "凯特·肖邦", "社会文化经典"], [3.99, 2.4, 7, "卡门", "普罗斯珀·梅里美", "社会文化经典"], [6.61, 3.94, 45, "凯尔特的薄暮", "威廉·巴特勒·叶芝", "社会文化经典"], [8.24, 4.16, 17, "懒人闲思录", "杰罗姆·K·杰罗姆", "社会文化经典"], [25.14, 13.66, 27, "猎人笔记", "伊凡·屠格涅夫", "社会文化经典"], [8.43, 4.61, 23, "流动的盛宴", "欧内斯特·海明威", "社会文化经典"], [6.61, 3.23, 75, "论灵魂", "亚里士多德", "社会文化经典"], [5.03, 2.63, 15, "论人类不平等的起源和基础", "让-雅克·卢梭", "社会文化经典"], [5.08, 2.62, 54, "论生成与消亡", "亚里士多德", "社会文化经典"], [7.05, 3.65, 6, "漫游东西世界", "E. V. 卢卡斯", "社会文化经典"], [3.54, 1.93, 7, "某某人的行李", "查尔斯·狄更斯", "社会文化经典"], [2.16, 1.29, 12, "农民", "安东·契诃夫", "社会文化经典"], [9.76, 5.14, 21, "漂亮朋友", "居伊·德·莫泊桑", "社会文化经典"], [19.9, 0.01, 17, "普通法", "奥利弗·温德尔·霍姆斯", "社会文化经典"], [6.5, 3.41, 21, "塞文山驴伴之旅", "罗伯特·路易斯·史蒂文森", "社会文化经典"], [9.53, 5.33, 85, "商业性质概论", "理查德·坎蒂隆", "社会文化经典"], [1.84, 1.02, 5, "神秘的杰作", "奥诺雷·德·巴尔扎克", "社会文化经典"], [10.76, 5.2, 26, "实用主义", "威廉·詹姆斯", "社会文化经典"], [2.29, 0.01, 8, "式样哲学", "赫伯特·斯宾塞", "社会文化经典"], [12.31, 6.26, 47, "势利者集", "威廉·梅克庇斯·萨克雷", "社会文化经典"], [11.22, 6.16, 8, "四季随笔", "乔治·吉辛", "社会文化经典"], [7.74, 3.98, 15, "琐事集", "洛根·皮尔索尔·史密斯", "社会文化经典"], [3.81, 2.29, 20, "谈谈方法", "勒内·笛卡尔", "社会文化经典"], [6.31, 3.88, 31, "童年", "列夫·托尔斯泰", "社会文化经典"], [1.57, 0.88, 7, "外遇", "居伊·德·莫泊桑", "社会文化经典"], [9.54, 5.23, 12, "文艺复兴", "沃尔特·佩特", "社会文化经典"], [13.76, 8.11, 16, "我的童年", "马克西姆·高尔基", "社会文化经典"], [12.91, 7.51, 10, "我的知识之路", "约翰·斯图尔特·密尔", "社会文化经典"], [29.34, 15.81, 57, "雾都孤儿", "查尔斯·狄更斯", "社会文化经典"], [11.39, 6.98, 24, "小城畸人", "舍伍德·安德森", "社会文化经典"], [13.9, 6.5, 130, "修辞学：英汉对照", "亚里士多德", "社会文化经典"], [8.72, 4.34, 55, "寻找精神家园", "亨利·戴维·梭罗", "社会文化经典"], [6.87, 3.78, 9, "一个自己的房间", "弗吉尼亚·伍尔夫", "社会文化经典"], [2.74, 1.5, 9, "伊利亚随笔集（一）", "查尔斯·兰姆", "社会文化经典"], [2.89, 1.59, 9, "伊利亚随笔集（二）", "查尔斯·兰姆", "社会文化经典"], [1.94, 1.14, 15, "悠游度过一天的24小时", "阿诺德·贝内特", "社会文化经典"], [33.88, 18.44, 62, "远大前程", "查尔斯·狄更斯", "社会文化经典"], [10.67, 0.01, 22, "真理的意义", "威廉·詹姆斯", "社会文化经典"], [8.8, 0.07, 17, "政府论．上卷", "约翰·洛克", "社会文化经典"], [9.37, 0.07, 25, "政府论．下卷", "约翰·洛克", "社会文化经典"], [16.63, 9.23, 23, "芝麻与百合", "约翰·罗斯金", "社会文化经典"], [10.47, 0.01, 16, "自然的概念", "阿尔弗雷德·诺思·怀特海", "社会文化经典"], [11.33, 6.31, 4, "80天环游世界", "儒勒·凡尔纳", "悬疑冒险经典"], [4.76, 2.65, 4, "艾丽丝漫游奇境记", "刘易斯·卡罗尔", "悬疑冒险经典"], [1.86, 1.21, 4, "艾伦·特罗", "安东尼·特罗洛普", "悬疑冒险经典"], [2.49, 1.35, 4, "爱的力量", "居伊·德·莫泊桑", "悬疑冒险经典"], [3.86, 2.06, 4, "悲情人生", "杰克·伦敦", "悬疑冒险经典"], [8.78, 4.73, 4, "彼得·潘", "J. M. 巴里", "悬疑冒险经典"], [3.52, 2.19, 4, "变形记", "弗兰茨·卡夫卡", "悬疑冒险经典"], [1.32, 0.71, 4, "船员轶事", "杰克·伦敦", "悬疑冒险经典"], [7.12, 4.03, 4, "从地球到月球", "儒勒·凡尔纳", "悬疑冒险经典"], [7.63, 4.37, 4, "地下城", "儒勒·凡尔纳", "悬疑冒险经典"], [12.64, 7.5, 4, "弗兰克斯坦", "玛丽·沃斯通克拉夫特·雪莱", "悬疑冒险经典"], [3.02, 1.58, 4, "扶乩", "杰克·伦敦", "悬疑冒险经典"], [18.89, 11.22, 4, "福尔摩斯归来", "阿瑟·柯南·道尔", "悬疑冒险经典"], [15.22, 8.8, 4, "福尔摩斯回忆录", "阿瑟·柯南·道尔", "悬疑冒险经典"], [18.24, 10.47, 4, "福尔摩斯历险记", "阿瑟·柯南·道尔", "悬疑冒险经典"], [1.65, 0.94, 4, "歌利亚", "杰克·伦敦", "悬疑冒险经典"], [16.67, 10.24, 4, "格列佛游记", "乔纳森·斯威夫特", "悬疑冒险经典"], [2.0, 1.16, 4, "黑人渔夫萨姆历险记", "华盛顿·欧文", "悬疑冒险经典"], [2.28, 1.3, 4, "红房子旅馆", "A. A. 米尔恩", "悬疑冒险经典"], [1.97, 1.15, 4, "黄泉歧路", "杰克·伦敦", "悬疑冒险经典"], [11.54, 6.85, 4, "金银岛", "罗伯特·路易斯·史蒂文森", "悬疑冒险经典"], [2.77, 1.6, 4, "掘金者", "华盛顿·欧文", "悬疑冒险经典"], [1.95, 1.13, 4, "坎特维尔的幽灵", "奥斯卡·王尔德", "悬疑冒险经典"], [4.45, 2.66, 4, "老人与海", "欧内斯特·海明威", "悬疑冒险经典"], [4.26, 2.35, 4, "利欲熏心", "杰克·伦敦", "悬疑冒险经典"], [19.55, 12.11, 7, "鲁滨孙漂流记", "丹尼尔·笛福", "悬疑冒险经典"], [6.6, 3.95, 4, "绿野仙踪", "弗兰克·鲍姆", "悬疑冒险经典"], [6.94, 3.95, 4, "螺丝在拧紧", "亨利·詹姆斯", "悬疑冒险经典"], [11.32, 6.1, 4, "马丁·伊登", "陀思妥耶夫斯基", "悬疑冒险经典"], [3.44, 1.55, 4, "毛猿", "尤金·奥尼尔", "悬疑冒险经典"], [1.94, 1.05, 4, "没有被斗败的人", "欧内斯特·海明威", "悬疑冒险经典"], [2.15, 1.35, 4, "玫瑰对柏树做了什么", "安德鲁·朗格", "悬疑冒险经典"], [1.87, 0.94, 4, "墨西哥人", "杰克·伦敦", "悬疑冒险经典"], [6.73, 3.61, 4, "内河航行记", "罗伯特·路易斯·史蒂文森", "悬疑冒险经典"], [1.29, 0.67, 4, "男人和酒", "杰克·伦敦", "悬疑冒险经典"], [4.31, 2.43, 4, "讴歌生命", "杰克·伦敦", "悬疑冒险经典"], [3.55, 1.99, 4, "叛逃者", "杰克·伦敦", "悬疑冒险经典"], [7.04, 4.08, 4, "匹诺曹历险记", "卡洛•克洛迪", "悬疑冒险经典"], [1.61, 0.9, 4, "普鲁士军官", "D. H. 劳伦斯", "悬疑冒险经典"], [0.82, 0.42, 4, "人心险恶", "杰克·伦敦", "悬疑冒险经典"], [1.29, 0.72, 4, "人与自然", "杰克·伦敦", "悬疑冒险经典"], [2.15, 1.26, 4, "入侵", "杰克·伦敦", "悬疑冒险经典"], [27.84, 15.4, 4, "三个火枪手", "大仲马", "悬疑冒险经典"], [1.4, 0.77, 4, "蛇蝎美人", "杰克·伦敦", "悬疑冒险经典"], [5.43, 3.31, 4, "石榴屋童话集", "奥斯卡·王尔德", "悬疑冒险经典"], [2.28, 1.27, 4, "弑亲及其他", "居伊·德·莫泊桑", "悬疑冒险经典"], [1.39, 0.77, 4, "兽亦有情", "杰克·伦敦", "悬疑冒险经典"], [5.38, 3.05, 4, "双面人心", "杰克·伦敦", "悬疑冒险经典"], [11.32, 6.1, 4, "双重人格", "陀思妥耶夫斯基", "悬疑冒险经典"], [12.67, 7.16, 4, "汤姆·索亚历险记", "马克·吐温", "悬疑冒险经典"], [5.63, 3.38, 4, "汤姆·索耶在国外", "马克·吐温", "悬疑冒险经典"], [15.56, 8.66, 4, "铁蹄", "杰克·伦敦", "悬疑冒险经典"], [11.37, 6.59, 5, "王子与贫儿", "马克·吐温", "悬疑冒险经典"], [2.92, 1.73, 31, "小王子", "安托万·德·圣-埃克苏佩里", "悬疑冒险经典"], [1.03, 0.54, 4, "新型加速剂", "赫伯特·乔治·威尔斯", "悬疑冒险经典"], [15.08, 8.66, 4, "血字的研究·四签名", "阿瑟·柯南·道尔", "悬疑冒险经典"], [5.88, 3.18, 4, "野性的呼唤", "杰克·伦敦", "悬疑冒险经典"], [2.34, 1.37, 4, "一位神经质先生所说的奇异故事", "华盛顿·欧文", "悬疑冒险经典"], [3.95, 2.23, 4, "伊凡·伊里奇之死", "列夫·托尔斯泰", "悬疑冒险经典"], [4.72, 2.82, 4, "意大利强盗", "华盛顿·欧文", "悬疑冒险经典"], [3.79, 2.06, 4, "因为爱情", "居伊·德·莫泊桑", "悬疑冒险经典"], [2.24, 1.2, 4, "战乱那些事儿", "杰克·伦敦", "悬疑冒险经典"], [3.13, 1.76, 4, "战争岁月", "居伊·德·莫泊桑", "悬疑冒险经典"], [1.48, 0.8, 4, "志士英雄", "杰克·伦敦", "悬疑冒险经典"], [2.09, 1.22, 4, "致命黄金", "杰克·伦敦", "悬疑冒险经典"], [9.43, 5.43, 4, "走投无路", "约瑟夫·康拉德", "悬疑冒险经典"], [3.51, 1.87, 4, "最后一块净土", "欧内斯特·海明威", "悬疑冒险经典"], [6.61, 3.88, 4, "阿斯本文稿", "亨利·詹姆斯", "情感故事经典"], [3.3, 1.94, 4, "爱", "居伊·德·莫泊桑", "情感故事经典"], [15.21, 9.65, 4, "爱的教育", "居伊·德·莫泊桑", "情感故事经典"], [12.36, 7.19, 4, "巴彻斯特养老院", "安东尼·特罗洛普", "情感故事经典"], [18.41, 8.73, 4, "白猿", "约翰·高尔斯华绥", "情感故事经典"], [2.95, 1.69, 4, "被遗弃的女人", "奥诺雷·德·巴尔扎克", "情感故事经典"], [2.05, 1.24, 4, "不过是插曲罢了", "托马斯·哈代", "情感故事经典"], [22.5, 11.69, 4, "查泰莱夫人的情人", "D. H. 劳伦斯", "情感故事经典"], [12.2, 7.06, 4, "茶花女", "小仲马", "情感故事经典"], [4.25, 2.41, 4, "初恋", "伊凡·屠格涅夫", "情感故事经典"], [8.83, 4.88, 4, "春潮", "伊凡·屠格涅夫", "情感故事经典"], [12.05, 6.34, 4, "达洛维夫人", "弗吉尼亚·伍尔夫", "情感故事经典"], [3.88, 2.16, 6, "戴西·米勒", "亨利·詹姆斯", "情感故事经典"], [3.91, 2.04, 4, "德卡迪央王妃的秘密", "奥诺雷·德·巴尔扎克", "情感故事经典"], [12.23, 7.19, 4, "发明家的苦难（《幻灭第三部》）", "奥诺雷·德·巴尔扎克", "情感故事经典"], [2.94, 1.6, 4, "菲朵镇轶事", "布雷特·哈特", "情感故事经典"], [2.27, 1.17, 4, "弗朗西斯·麦康伯短暂的幸福生活", "欧内斯特·海明威", "情感故事经典"], [1.25, 0.74, 4, "父母亲", "居伊·德·莫泊桑", "情感故事经典"], [1.95, 1.2, 4, "孤单", "居伊·德·莫泊桑", "情感故事经典"], [11.8, 6.18, 4, "贵族之家", "伊凡·屠格涅夫", "情感故事经典"], [7.04, 4.01, 4, "果树园小夜曲", "露西·莫德·蒙哥马利", "情感故事经典"], [14.88, 7.7, 4, "海浪", "弗吉尼亚·伍尔夫", "情感故事经典"], [12.53, 7.36, 4, "黑郁金香", "大仲马", "情感故事经典"], [11.54, 6.98, 4, "红字", "纳撒尼尔·霍桑", "情感故事经典"], [5.23, 2.71, 4, "狐狸", "D. H. 劳伦斯", "情感故事经典"], [9.02, 4.92, 4, "婚约", "奥诺雷·德·巴尔扎克", "情感故事经典"], [32.08, 18.48, 4, "简·爱", "居伊·德·莫泊桑", "情感故事经典"], [15.86, 8.76, 4, "教师", "夏洛蒂·勃朗特", "情感故事经典"], [3.34, 1.86, 4, "老福赛特的印第安之夏", "约翰·高尔斯华绥", "情感故事经典"], [8.81, 4.82, 4, "老姑娘", "奥诺雷·德·巴尔扎克", "情感故事经典"], [2.31, 1.28, 4, "莉齐•利", "伊丽莎白•盖斯凯尔", "情感故事经典"], [7.97, 4.57, 4, "Pierre and Jean 两兄弟", "居伊·德·莫泊桑", "情感故事经典"], [9.62, 4.83, 4, "了不起的盖茨比", "F. 斯科特·菲茨杰拉德", "情感故事经典"], [3.89, 2.25, 4, "吝啬鬼", "莫里哀", "情感故事经典"], [8.61, 4.54, 4, "罗亭", "伊凡·屠格涅夫", "情感故事经典"], [13.44, 8.08, 30, "秘密花园", "弗朗西斯·霍奇森·伯内特", "情感故事经典"], [4.45, 2.78, 4, "魔沼", "乔治·桑", "情感故事经典"], [2.03, 1.15, 4, "木木", "伊凡·屠格涅夫", "情感故事经典"], [11.72, 6.55, 4, "欧仁妮·葛朗台", "奥诺雷·德·巴尔扎克", "情感故事经典"], [2.97, 1.76, 4, "平凡人和他的妻子", "阿诺德·贝内特", "情感故事经典"], [3.8, 1.97, 4, "苹果树", "约翰·高尔斯华绥", "情感故事经典"], [2.45, 1.45, 4, "骑马而去的女子", "D.H.劳伦斯", "情感故事经典"], [11.17, 5.64, 4, "前夜", "屠格涅夫", "情感故事经典"], [2.73, 1.57, 4, "情为何物", "居伊·德·莫泊桑", "情感故事经典"], [4.64, 2.22, 4, "屈身求爱", "居伊·德·莫泊桑", "情感故事经典"], [2.81, 1.52, 4, "拳赛", "杰克·伦敦", "情感故事经典"], [14.81, 8.32, 27, "Persuasion", "简·奥斯汀", "情感故事经典"], [11.24, 6.62, 4, "三人同舟", "杰罗姆·K·杰罗姆", "情感故事经典"], [2.0, 1.17, 4, "莎乐美", "奥斯卡·王尔德", "情感故事经典"], [2.64, 1.23, 4, "上帝的儿女都有翅膀", "尤金·奥尼尔", "情感故事经典"], [7.12, 4.23, 4, "少年维特之烦恼", "歌德", "情感故事经典"], [2.28, 1.16, 5, "Mrs. Skaggs' Husbands", "弗朗西斯·布雷特·哈特", "情感故事经典"], [3.23, 1.89, 4, "泰利耶公馆及其他", "居伊·德·莫泊桑", "情感故事经典"], [1.94, 1.06, 4, "萎缩的胳臂", "托马斯·哈代", "情感故事经典"], [3.06, 1.76, 4, "掀起的面纱", "乔治·艾略特", "情感故事经典"], [16.24, 9.99, 4, "乡村医生", "奥诺雷·德·巴尔扎克", "情感故事经典"], [3.56, 2.08, 4, "项链及其他", "居伊·德·莫泊桑", "情感故事经典"], [7.34, 4.2, 27, "The Diary of a Nobody", "乔治·格罗史密斯 & 威登·格罗史密斯", "情感故事经典"], [10.81, 5.46, 4, "雅各布的房间", "弗吉尼亚·伍尔夫", "情感故事经典"], [11.49, 6.37, 4, "烟", "屠格涅夫", "情感故事经典"], [2.52, 1.44, 4, "一个陌生女人的来信", "斯蒂芬•茨威格", "情感故事经典"], [9.88, 5.74, 4, "一生", "居伊·德·莫泊桑", "情感故事经典"], [1.02, 0.56, 4, "一声叹息", "居伊·德·莫泊桑", "情感故事经典"], [4.67, 2.67, 4, "意外", "居伊·德·莫泊桑", "情感故事经典"], [2.4, 1.29, 4, "英格兰，我的英格兰", "D. H. 劳伦斯", "情感故事经典"], [1.68, 0.95, 4, "追求至美的艺术家", "纳撒尼尔·霍桑", "情感故事经典"], [2.24, 1.44, 4, "贝尔科洛蕾夫人与神父", "薄伽丘", "综合名篇大系"], [2.07, 1.19, 3, "泄密的心", "埃德加·爱伦·坡", "悬疑冒险大系"], [2.95, 1.6, 3, "醋栗", "安东·契诃夫", "社会文化大系"], [2.03, 1.44, 2, "一个人需要许多土地吗？", "列夫·托尔斯泰", "社会文化大系"], [2.19, 1.47, 5, "一颗简单的心", "居斯塔夫·福楼拜", "情感故事大系"], [1.93, 1.18, 3, "傻子的一生", "芥川龙之介", "情感故事大系"], [1.7, 1.21, 1, "樱花树下的清酒", "吉田兼好", "综合名篇大系"], [0.56, 0.58, 6, "虎！虎！", "约瑟夫·鲁德亚德·吉卜林", "悬疑冒险大系"], [2.33, 1.23, 6, "给一个青年诗人的十封信", "莱内·马利亚·里尔克", "情感故事大系"], [1.21, 0.73, 1, "只有乏味的人会在早餐时才华横溢", "奥斯卡·王尔德", "情感故事大系"], [2.32, 1.52, 6, "打火匣", "汉斯·克里斯蒂安·安徒生", "综合名篇大系"], [2.37, 1.29, 4, "被偷的白象", "马克·吐温", "悬疑冒险大系"], [2.35, 1.32, 2, "无神论者做弥撒", "奥诺雷·德·巴尔扎克", "社会文化大系"], [2.57, 1.4, 2, "显微镜下的失误", "H. G. 威尔斯", "悬疑冒险大系"], [2.13, 1.06, 1, "明天", "约瑟夫·康拉德", "悬疑冒险大系"], [1.21, 0.69, 6, "夜晚在我周围变暗", "艾米莉·勃朗特", "情感故事大系"], [0.68, 0.61, 6, "一种可怕的美诞生了", "威廉·巴特勒·叶芝", "综合名篇大系"], [2.34, 1.2, 6, "被视为艺术的谋杀案", "托马斯·德·昆西", "社会文化大系"], [2.51, 1.25, 6, "漂亮的卡桑德拉", "简·奥斯汀", "社会文化大系"], [3.08, 1.74, 6, "温顺的女人", "费奥多尔·陀思妥耶夫斯基", "情感故事大系"], [0.2, 0.56, 2, "猫与维纳斯", "让·德·拉·封丹", "综合名篇大系"], [2.41, 1.43, 3, "黄昏之读", "查尔斯·狄更斯", "悬疑冒险大系"], [3.02, 1.39, 6, "屠夫之狗与寓言故事", "达·芬奇", "综合名篇大系"], [2.23, 1.25, 1, "亚瑟·萨维尔勋爵的罪行", "奥斯卡·王尔德", "情感故事大系"], [1.85, 1.24, 6, "我们为何为同一件事哭和笑", "米歇尔·德·蒙田", "综合名篇大系"], [0.34, 0.22, 6, "我的生命是一杆上实弹的枪", "艾米莉·狄金森", "情感故事大系"], [1.8, 0.81, 6, "独自在黑夜的海滩上", "沃尔特·惠特曼", "综合名篇大系"], [6.74, 3.47, 8, "弗勒希小传", "弗吉尼亚·伍尔夫", "社会文化大系"], [2.36, 1.29, 12, "绿茶", "谢里丹·勒法努", "悬疑冒险大系"], [2.73, 1.43, 4, "瑞普·凡·温克尔", "华盛顿·欧文", "悬疑冒险大系"], [1.76, 0.96, 1, "黑桃皇后", "亚历山大·普希金", "社会文化大系"], [2.57, 1.39, 3, "沙人", "E. T. A. 霍夫曼", "悬疑冒险大系"], [1.09, 0.62, 1, "断篇残句，略记迷思", "约翰·沃尔夫冈·冯·歌德", "综合名篇大系"], [0.41, 0.1, 6, "怎奈唇寒口难开", "查尔斯·狄更斯", "社会文化大系"], [2.85, 1.51, 6, "我亲爱的父亲", "弗兰茨·卡夫卡", "情感故事大系"], [2.6, 1.3, 6, "在我面前摇晃着的，不是一把刀子吗？", "威廉·莎士比亚", "综合名篇大系"], [2.41, 1.11, 1, "苏格拉底的申辩", "柏拉图", "综合名篇大系"], [2.34, 1.12, 6, "鬼哭", "蒲松龄", "综合名篇大系"], [2.39, 1.33, 3, "黄色墙纸", "夏洛特·珀金斯·吉尔曼", "情感故事大系"], [2.36, 1.26, 2, "清算", "卡尔·马克思", "社会文化大系"], [3.3, 1.56, 6, "地毯上的花纹", "亨利·詹姆斯", "社会文化大系"], [2.23, 1.24, 3, "蝴蝶漫天", "松尾芭蕉", "综合名篇大系"], [1.93, 1.05, 3, "布里尔小姐", "凯瑟琳·曼斯菲尔德", "社会文化大系"], [5.47, 2.99, 12, "七个被绞死的人", "列昂尼德·安德列耶夫", "社会文化大系"], [2.89, 1.45, 6, "我为什么如此聪明", "弗里德里希·尼采", "社会文化大系"], [1.17, 0.61, 14, "无理之诗", "爱德华·利尔", "综合名篇大系"]], "forms_data": [{"name": "中篇传奇与抒情经典", "value": 205}, {"name": "宏幅长篇小说巨著", "value": 90}, {"name": "中短篇小说与故事选萃", "value": 24}, {"name": "哲学思辨与思想随笔", "value": 20}, {"name": "经典戏剧与抒情诗歌", "value": 9}]};

const DEFAULT_ONTOLOGY_STATS = {
  "total_books": 348,
  "total_zh_words": 28978279,
  "total_en_words": 15171242,
  "total_aligned_pairs": 82839,
  "total_ontology_nodes": 615,
  "total_ontology_edges": 1637,
  "genres": [
    {
      "name": "现实主义",
      "value": 305
    },
    {
      "name": "现代主义",
      "value": 9
    },
    {
      "name": "启蒙哲学与思想经典",
      "value": 9
    },
    {
      "name": "批判现实主义",
      "value": 7
    },
    {
      "name": "浪漫主义",
      "value": 6
    },
    {
      "name": "哥特与心理悬疑",
      "value": 5
    },
    {
      "name": "探险与荒野传奇",
      "value": 4
    },
    {
      "name": "唯美主义与现代主义",
      "value": 2
    },
    {
      "name": "经典戏剧与抒情诗歌",
      "value": 1
    }
  ],
  "themes": [
    {
      "name": "金色幻梦与时代幻灭",
      "value": 308
    },
    {
      "name": "荒诞与存在之思",
      "value": 11
    },
    {
      "name": "理性求索与科技双刃剑",
      "value": 9
    },
    {
      "name": "罪恶沉沦与灵魂救赎",
      "value": 5
    },
    {
      "name": "女性觉醒与尊严反叛",
      "value": 5
    },
    {
      "name": "原始野性与生存意志",
      "value": 4
    },
    {
      "name": "金钱至上与人性异化",
      "value": 3
    },
    {
      "name": "纯真爱情与阶级门第",
      "value": 3
    }
  ],
  "chronotopes": [
    {
      "name": "19世纪维多利亚英格兰",
      "value": 318
    },
    {
      "name": "18世纪欧洲启蒙走廊",
      "value": 9
    },
    {
      "name": "19世纪沙皇俄国雪原",
      "value": 5
    },
    {
      "name": "浩瀚大洋与南海孤岛",
      "value": 5
    },
    {
      "name": "1920年代爵士时代美利坚",
      "value": 5
    },
    {
      "name": "世纪之交中欧官僚迷宫",
      "value": 4
    },
    {
      "name": "19世纪法国巴黎与外省",
      "value": 2
    }
  ],
  "epochs": [
    {
      "name": "19世纪中后期现实主义巅峰",
      "value": 320
    },
    {
      "name": "18世纪启蒙与古典",
      "value": 10
    },
    {
      "name": "19世纪前期浪漫主义",
      "value": 8
    },
    {
      "name": "20世纪现代主义与两次大战",
      "value": 6
    },
    {
      "name": "世纪之交自然主义与世纪末",
      "value": 4
    }
  ]
};

// World Classics Ontology & Corpus Platform - Main App JS
let g_booksData = [];
let g_activeTab = 'dashboard';
let g_currentReaderBookId = 'CL_001'; // Default to Little Women
let g_currentChapterIdx = 1;
let g_readerMode = 'bilingual';
let g_chartInstance1 = null;
let g_chartInstance2 = null;
let g_cachedReaderData = {}; // Cache loaded reader texts

// 4x7xN Domains & Facets Definition
const ONTOLOGY_DOMAINS = [
  {
    id: "d1",
    title: "第一域：发生域 (Genesis Domain)",
    en_title: "Context & Authorial Origin",
    color: "from-amber-500/20 to-orange-500/20 border-amber-500/40",
    text_color: "text-amber-400",
    desc: "解构文学作品的历史唯物背景、作者生命史、思潮母体与生成语境。",
    facets: [
      { id: "F1.1", name: "原作者心智与传记", desc: "作者的生平轨迹、创伤体验、心理投射与创作冲动", owl: "wco:hasAuthor" },
      { id: "F1.2", name: "时代精神与社会结构", desc: "作品诞生的历史阶级矛盾、社会形态与时代脉动", owl: "wco:createdEra" },
      { id: "F1.3", name: "文学思潮与流派谱系", desc: "文艺复兴、启蒙主义、浪漫主义、现实主义、存在主义流变", owl: "wco:belongsToMovement" },
      { id: "F1.4", name: "母题溯源与前置文本", desc: "古代神话、圣经叙事、民间传说等深层原始母题沉淀", owl: "wco:alludesTo" },
      { id: "F1.5", name: "地理与精神场域", desc: "创作者的空间移动轨迹与精神原乡（如马孔多、都柏林）", owl: "wco:spatialOrigin" },
      { id: "F1.6", name: "文本物质载体与演进", desc: "手稿演化、历代抄本流存与原始定稿过程", owl: "wco:manuscriptHistory" },
      { id: "F1.7", name: "跨文化交流与原动力", desc: "多元异质文化碰撞对作者世界观的激发与重构", owl: "wco:crossCulturalContext" }
    ]
  },
  {
    id: "d2",
    title: "第二域：构型域 (Configuration Domain)",
    en_title: "Structural & Stylistic Form",
    color: "from-blue-500/20 to-cyan-500/20 border-blue-500/40",
    text_color: "text-blue-400",
    desc: "解构文学文本的微观语言学、文体美学、叙述声音与宏观篇章建筑结构。",
    facets: [
      { id: "F2.1", name: "文本长度与规模计量", desc: "汉字字符数、英文词数、段落密度与词汇丰富度(TTR)", owl: "wco:charCount / wco:wordCount" },
      { id: "F2.2", name: "篇章建筑与结构形态", desc: "卷/部/章/回/幕的宏观分层组织与节奏掌控", owl: "wco:chapterCount" },
      { id: "F2.3", name: "叙述声音与视角聚焦", desc: "第一人称限知、全知上帝视角、不可靠叙述者、自由间接引语", owl: "wco:narrativePerspective" },
      { id: "F2.4", name: "语言风格与句式文体", desc: "古典雅致、海明威电报式短句、普鲁斯特长句迷宫、意识流", owl: "wco:stylisticFeature" },
      { id: "F2.5", name: "时序装置与时间变形", desc: "叙述时间与故事时间的变形（倒叙、插叙、预叙、停顿、省略）", owl: "wco:temporalArrangement" },
      { id: "F2.6", name: "复调与对话主义", desc: "巴赫金式的多重声音狂欢、异质价值观的未完成争鸣", owl: "wco:polyphonicVoice" },
      { id: "F2.7", name: "双语互文与语言对齐", desc: "中英双语对齐、跨语种语义映射与多语言文本表达", owl: "wco:bilingualExpression" }
    ]
  },
  {
    id: "d3",
    title: "第三域：叙事世界域 (Narrative World Domain)",
    en_title: "Storyworld & Dramatic Tension",
    color: "from-purple-500/20 to-pink-500/20 border-purple-500/40",
    text_color: "text-purple-400",
    desc: "解构虚构世界的本体实在：角色行动主体、社会关系网、事件动力学与时空设定。",
    facets: [
      { id: "F3.1", name: "角色行动元与人物谱系", desc: "主角、反派、导师、恋人、替罪羊等原型与身份系统", owl: "wco:hasCharacter" },
      { id: "F3.2", name: "动态人物关系网络", desc: "亲属、同盟、宿敌、爱情、阶级依附等关系的动态量化变迁", owl: "wco:CharacterRelationship" },
      { id: "F3.3", name: "事件流与核心情节链", desc: "开端、诱发冲突、危机转折、高潮决战、结局悬念", owl: "wco:involvesEvent" },
      { id: "F3.4", name: "时空体 (Chronotope)", desc: "巴赫金时空体（道路时空体、城堡时空体、客厅沙龙时空体）", owl: "wco:settingChronotope" },
      { id: "F3.5", name: "戏剧动机与内在欲望", desc: "角色的核心驱动力（生存、尊严、权力、复仇、爱欲、知识救赎）", owl: "wco:dramaticMotive" },
      { id: "F3.6", name: "空间拓扑与虚构地理", desc: "现实城市与虚构微缩宇宙的隐喻对位", owl: "wco:fictionalGeography" },
      { id: "F3.7", name: "象征物与关键道具", desc: "绿灯、白鲸、红字、六便士等高密度文化符号", owl: "wco:symbolicObject" }
    ]
  },
  {
    id: "d4",
    title: "第四域：超越与接受域 (Transcendence Domain)",
    en_title: "Ideology, Reception & Canonization",
    color: "from-emerald-500/20 to-teal-500/20 border-emerald-500/40",
    text_color: "text-emerald-400",
    desc: "解构作品跨越时空的形而上哲学命题、经典化机制与跨文化世界文学演进。",
    facets: [
      { id: "F4.1", name: "形而上哲学与核心主题", desc: "存在主义焦虑、异化、虚无、救赎、自由意志与宿命论", owl: "wco:manifestsTheme" },
      { id: "F4.2", name: "伦理困境与道德抉择", desc: "善恶模糊性、功利 vs 道义、家庭伦理与个体自由的撕裂", owl: "wco:ethicalDilemma" },
      { id: "F4.3", name: "文学批评与多维阐释", desc: "精神分析批评、女性主义、后殖民主义、新批评的多重视角解读", owl: "wco:criticalReception" },
      { id: "F4.4", name: "正典地位与文学史定位", desc: "世界文学正典入选、经典化历程与人类文化遗产地位", owl: "wco:canonStatus" },
      { id: "F4.5", name: "跨媒介衍生与重构", desc: "电影翻拍、话剧歌剧、图像小说等跨媒介艺术转化", owl: "wco:hasAdaptation" },
      { id: "F4.6", name: "互文戏仿与后代致敬", desc: "后世文学对经典的戏仿、重写与引用致敬", owl: "wco:intertextualInfluence" },
      { id: "F4.7", name: "世界文学化与普适传播", desc: "歌德世界文学概念的演进，跨越语言壁垒的人类普遍共鸣", owl: "wco:worldLiteratureTransmission" }
    ]
  }
];

// Initialize app

// =========================================================================
// Day/Night Theme Management (白天/黑夜主题切换)
// =========================================================================

function initTheme() {
  const saved = localStorage.getItem('world_classics_theme');
  const isLight = saved === 'light';
  applyTheme(isLight);
}

function toggleTheme() {
  const isCurrentLight = document.body.classList.contains('theme-light') || document.documentElement.classList.contains('theme-light');
  const nextIsLight = !isCurrentLight;
  applyTheme(nextIsLight);
  localStorage.setItem('world_classics_theme', nextIsLight ? 'light' : 'dark');
}

function applyTheme(isLight) {
  const icon = document.getElementById('theme-icon');
  const btn = document.getElementById('theme-toggle-btn');
  
  if (isLight) {
    document.body.classList.add('theme-light');
    document.documentElement.classList.add('theme-light');
    if (icon) {
      icon.className = 'fa-solid fa-moon text-indigo-500';
    }
    if (btn) {
      btn.title = '当前为白天模式，点击切换至黑夜深邃主题';
    }
  } else {
    document.body.classList.remove('theme-light');
    document.documentElement.classList.remove('theme-light');
    if (icon) {
      icon.className = 'fa-solid fa-sun text-amber-400';
    }
    if (btn) {
      btn.title = '当前为黑夜模式，点击切换至白天典雅主题';
    }
  }

  // Trigger charts resize & redraw to fit new background
  setTimeout(() => {
    window.dispatchEvent(new Event('resize'));
  }, 100);
}

document.addEventListener("DOMContentLoaded", () => {
  initTheme();
  setupNavigation();
  loadData();
  renderOntologyTree();
});

function setupNavigation() {
  document.querySelectorAll(".nav-tab").forEach(tab => {
    tab.addEventListener("click", () => {
      document.querySelectorAll(".nav-tab").forEach(t => t.classList.remove("active"));
      tab.classList.add("active");
      const target = tab.getAttribute("data-tab");
      switchTab(target);
    });
  });
}

function switchTab(tabId) {
  g_activeTab = tabId;
  document.querySelectorAll(".tab-content").forEach(el => el.classList.add("hidden"));
  const activeEl = document.getElementById(`tab-${tabId}`);
  if (activeEl) activeEl.classList.remove("hidden");

  if (tabId === 'dashboard') {
    renderCharts();
    setTimeout(initOntologyDashboardCharts, 50);
  } else if (tabId === 'graph') {
    setTimeout(initDedicatedGraphStudio, 50);
  } else if (tabId === 'ontology') {
    setTimeout(initOntologyGraph, 50);
  } else if (tabId === 'sparql') {
    setTimeout(initSparqlModule, 50);
  } else if (tabId === 'catalog') {
    filterAndRenderCatalog();
  } else if (tabId === 'reader') {
    loadAndRenderReader(g_currentReaderBookId);
  }
}

async function loadData() {
  try {
    const res = await fetch("data/books_web.json");
    const json = await res.json();
    g_booksData = json.books || [];
    
    document.getElementById("kpi-total-books").textContent = json.total_works || 302;
    document.getElementById("kpi-total-zh").textContent = (json.total_zh_chars || 27956107).toLocaleString();
    document.getElementById("kpi-total-en").textContent = (json.total_en_words || 14602855).toLocaleString();
    
    renderCharts();
    initOntologyDashboardCharts();
    setupCatalogFilters();
    filterAndRenderCatalog();
    populateReaderSelect();
  } catch (err) {
    console.error("Failed to load books_web.json:", err);
  }
}

function renderCharts() {
  if (typeof echarts === "undefined" || !g_booksData.length) return;
  
  const dom1 = document.getElementById("chart-publisher");
  if (dom1) {
    if (!g_chartInstance1) g_chartInstance1 = echarts.init(dom1);
    
    let comp = 0, soc = 0, adv = 0, emo = 0;
    g_booksData.forEach(b => {
      if (b.category.includes("综合")) comp++;
      else if (b.category.includes("社会文化")) soc++;
      else if (b.category.includes("悬疑冒险")) adv++;
      else if (b.category.includes("情感故事")) emo++;
    });
    
    const option1 = {
      backgroundColor: 'transparent',
      tooltip: { trigger: 'item', formatter: '{b}: {c} 部 ({d}%)' },
      legend: { bottom: '0%', textStyle: { color: '#94a3b8' } },
      series: [
        {
          name: '文学大系构成',
          type: 'pie',
          radius: ['45%', '72%'],
          avoidLabelOverlap: false,
          itemStyle: { borderRadius: 6, borderColor: '#0f172a', borderWidth: 2 },
          label: { show: false },
          emphasis: { label: { show: true, fontSize: 14, fontWeight: 'bold', color: '#f8fafc' } },
          data: [
            { value: comp, name: '综合名篇大系 (108部)', itemStyle: { color: '#f59e0b' } },
            { value: soc, name: '社会文化大系 (61部)', itemStyle: { color: '#3b82f6' } },
            { value: adv, name: '悬疑冒险大系 (67部)', itemStyle: { color: '#8b5cf6' } },
            { value: emo, name: '情感故事大系 (66部)', itemStyle: { color: '#ec4899' } }
          ]
        }
      ]
    };
    g_chartInstance1.setOption(option1);
  }

  const dom2 = document.getElementById("chart-length");
  if (dom2) {
    if (!g_chartInstance2) g_chartInstance2 = echarts.init(dom2);
    
    const sorted = [...g_booksData].sort((a,b) => b.zh_chars - a.zh_chars).slice(0, 8);
    const names = sorted.map(b => b.title_zh.length > 8 ? b.title_zh.slice(0,7)+'…' : b.title_zh).reverse();
    const chars = sorted.map(b => Math.round(b.zh_chars / 10000)).reverse();
    const words = sorted.map(b => Math.round(b.en_words / 10000)).reverse();
    
    const option2 = {
      backgroundColor: 'transparent',
      tooltip: { trigger: 'axis', axisPointer: { type: 'shadow' } },
      legend: { textStyle: { color: '#94a3b8' } },
      grid: { left: '3%', right: '4%', bottom: '3%', containLabel: true },
      xAxis: { type: 'value', name: '万字/词', axisLabel: { color: '#94a3b8' }, splitLine: { lineStyle: { color: '#1e293b' } } },
      yAxis: { type: 'category', data: names, axisLabel: { color: '#94a3b8' } },
      series: [
        { name: '中文字数(万)', type: 'bar', stack: 'total', data: chars, itemStyle: { color: '#f59e0b' } },
        { name: '英文词数(万)', type: 'bar', stack: 'total', data: words, itemStyle: { color: '#6366f1' } }
      ]
    };
    g_chartInstance2.setOption(option2);
  }
  // Immediately cascade render all ontology & advanced charts
  initOntologyDashboardCharts();
}

function renderOntologyTree() {
  const container = document.getElementById("ontology-cards-container");
  if (!container) return;
  container.innerHTML = "";
  
  ONTOLOGY_DOMAINS.forEach((domain, idx) => {
    const card = document.createElement("div");
    card.className = `glass-panel rounded-xl p-6 border bg-gradient-to-br ${domain.color} transition-all hover:scale-[1.01] duration-300`;
    
    let facetsHtml = domain.facets.map(f => `
      <div class="bg-slate-900/60 rounded-lg p-3 border border-slate-700/50 hover:border-slate-500 transition">
        <div class="flex items-center justify-between mb-1">
          <span class="text-xs font-mono font-bold px-2 py-0.5 rounded bg-slate-800 text-amber-300">${f.id}</span>
          <span class="text-xs font-mono text-slate-400">${f.owl}</span>
        </div>
        <h5 class="text-sm font-semibold text-slate-200">${f.name}</h5>
        <p class="text-xs text-slate-400 mt-1 leading-relaxed">${f.desc}</p>
      </div>
    `).join("");
    
    card.innerHTML = `
      <div class="flex items-center justify-between mb-3 border-b border-slate-700/60 pb-3">
        <div>
          <span class="text-xs font-mono uppercase tracking-wider font-bold ${domain.text_color}">Domain 0${idx+1}</span>
          <h3 class="text-xl font-bold text-white font-cinzel mt-0.5">${domain.title}</h3>
          <p class="text-xs text-slate-400 font-mono mt-0.5">${domain.en_title}</p>
        </div>
        <div class="text-right">
          <span class="inline-block px-2.5 py-1 rounded-full text-xs font-semibold bg-slate-800 text-slate-300 border border-slate-700">7 核心分面</span>
        </div>
      </div>
      <p class="text-sm text-slate-300 mb-4 leading-relaxed">${domain.desc}</p>
      <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-3">
        ${facetsHtml}
      </div>
    `;
    container.appendChild(card);
  });
}

let g_filteredBooks = [];
let g_currentPage = 1;
const PAGE_SIZE = 24;

function setupCatalogFilters() {
  const searchInput = document.getElementById("catalog-search");
  const seriesFilter = document.getElementById("catalog-series-filter");
  const sortFilter = document.getElementById("catalog-sort");
  
  if (searchInput) searchInput.addEventListener("input", () => { g_currentPage = 1; filterAndRenderCatalog(); });
  if (seriesFilter) seriesFilter.addEventListener("change", () => { g_currentPage = 1; filterAndRenderCatalog(); });
  if (sortFilter) sortFilter.addEventListener("change", () => { g_currentPage = 1; filterAndRenderCatalog(); });
}

function filterAndRenderCatalog() {
  const search = (document.getElementById("catalog-search")?.value || "").toLowerCase().trim();
  const category = document.getElementById("catalog-series-filter")?.value || "all";
  const sort = document.getElementById("catalog-sort")?.value || "default";
  
  let list = g_booksData.filter(b => {
    const matchText = !search || 
      b.title_zh.toLowerCase().includes(search) || 
      b.title_en.toLowerCase().includes(search) || 
      b.author_zh.toLowerCase().includes(search) ||
      b.author_en.toLowerCase().includes(search);
      
    let matchCat = true;
    if (category === 'comp') matchCat = b.category.includes("综合");
    else if (category === 'soc') matchCat = b.category.includes("社会文化");
    else if (category === 'adv') matchCat = b.category.includes("悬疑冒险");
    else if (category === 'emo') matchCat = b.category.includes("情感故事");
    
    return matchText && matchCat;
  });
  
  if (sort === 'zh_chars_desc') list.sort((a,b) => b.zh_chars - a.zh_chars);
  else if (sort === 'en_words_desc') list.sort((a,b) => b.en_words - a.en_words);
  else if (sort === 'title') list.sort((a,b) => a.title_zh.localeCompare(b.title_zh, 'zh'));
  
  g_filteredBooks = list;
  document.getElementById("catalog-count-badge").textContent = `共呈现 ${list.length} 部世界名著`;
  
  renderCatalogPage();
}

function renderCatalogPage() {
  const grid = document.getElementById("catalog-grid");
  if (!grid) return;
  grid.innerHTML = "";
  
  const total = g_filteredBooks.length;
  const totalPages = Math.ceil(total / PAGE_SIZE) || 1;
  const start = (g_currentPage - 1) * PAGE_SIZE;
  const pageBooks = g_filteredBooks.slice(start, start + PAGE_SIZE);
  
  if (pageBooks.length === 0) {
    grid.innerHTML = `<div class="col-span-full py-12 text-center text-slate-500">未找到符合条件的世界名著</div>`;
    return;
  }
  
  pageBooks.forEach(b => {
    const card = document.createElement("div");
    card.className = "glass-panel rounded-xl p-5 border border-slate-700/60 hover:border-amber-500/50 transition duration-200 flex flex-col justify-between";
    
    card.innerHTML = `
      <div>
        <div class="flex items-center justify-between mb-2">
          <span class="text-[11px] font-mono px-2 py-0.5 rounded border bg-amber-950/60 text-amber-300 border-amber-800">${b.category}</span>
          <span class="text-xs font-mono text-slate-400">${b.id}</span>
        </div>
        <h4 class="text-lg font-bold text-white mb-1 tracking-tight">${b.title_zh}</h4>
        <div class="text-xs text-slate-400 font-serif italic mb-3 truncate">${b.title_en || 'World Classic Edition'}</div>
        
        <div class="space-y-1.5 text-xs text-slate-300 mb-4 border-t border-slate-800 pt-2.5">
          <div class="flex justify-between"><span class="text-slate-400">创作者:</span> <span class="truncate max-w-[150px] font-medium text-slate-200">${b.author_zh || '名家作品'}</span></div>
          <div class="flex justify-between"><span class="text-slate-400">中文规模:</span> <span class="font-mono text-amber-400">${b.zh_chars.toLocaleString()} 字</span></div>
          <div class="flex justify-between"><span class="text-slate-400">英文规模:</span> <span class="font-mono text-indigo-400">${b.en_words.toLocaleString()} 词</span></div>
          <div class="flex justify-between"><span class="text-slate-400">章节规模:</span> <span>${b.zh_chapters} 章节</span></div>
        </div>
      </div>
      
      <div class="flex gap-2 pt-2 border-t border-slate-800/80">
        <button onclick="showBookDetail('${b.id}')" class="flex-1 py-1.5 rounded-lg bg-slate-800 hover:bg-slate-700 text-xs text-slate-200 font-medium transition text-center">
          <i class="fa-solid fa-circle-nodes mr-1 text-amber-400"></i>本体映射
        </button>
        <button onclick="openInReader('${b.id}')" class="px-3 py-1.5 rounded-lg bg-amber-500/20 hover:bg-amber-500/30 text-amber-300 text-xs font-semibold transition">
          <i class="fa-solid fa-book-open mr-1"></i>阅读
        </button>
      </div>
    `;
    grid.appendChild(card);
  });
  
  renderPagination(totalPages);
}

function renderPagination(totalPages) {
  const container = document.getElementById("catalog-pagination");
  if (!container) return;
  container.innerHTML = "";
  if (totalPages <= 1) return;
  
  const prevBtn = document.createElement("button");
  prevBtn.className = `px-3 py-1 rounded text-xs ${g_currentPage === 1 ? 'text-slate-600 cursor-not-allowed' : 'text-slate-300 hover:bg-slate-800'}`;
  prevBtn.innerHTML = `<i class="fa-solid fa-chevron-left"></i> 上一页`;
  prevBtn.onclick = () => { if (g_currentPage > 1) { g_currentPage--; renderCatalogPage(); window.scrollTo({top: 400, behavior:'smooth'}); } };
  container.appendChild(prevBtn);
  
  const info = document.createElement("span");
  info.className = "text-xs text-slate-400 px-3 self-center font-mono";
  info.textContent = `第 ${g_currentPage} / ${totalPages} 页`;
  container.appendChild(info);
  
  const nextBtn = document.createElement("button");
  nextBtn.className = `px-3 py-1 rounded text-xs ${g_currentPage === totalPages ? 'text-slate-600 cursor-not-allowed' : 'text-slate-300 hover:bg-slate-800'}`;
  nextBtn.innerHTML = `下一页 <i class="fa-solid fa-chevron-right"></i>`;
  nextBtn.onclick = () => { if (g_currentPage < totalPages) { g_currentPage++; renderCatalogPage(); window.scrollTo({top: 400, behavior:'smooth'}); } };
  container.appendChild(nextBtn);
}

function showBookDetail(id) {
  const b = g_booksData.find(x => x.id === id);
  if (!b) return;
  
  const modal = document.getElementById("book-modal");
  const modalTitle = document.getElementById("modal-book-title");
  const modalContent = document.getElementById("modal-book-content");
  
  modalTitle.textContent = `${b.title_zh} (${b.id})`;
  modalContent.innerHTML = `
    <div class="grid grid-cols-1 md:grid-cols-2 gap-4 mb-4">
      <div class="bg-slate-900/80 p-3 rounded-lg border border-slate-800">
        <h5 class="text-xs font-mono text-amber-400 mb-2">D1 发生域本体映射</h5>
        <p class="text-xs text-slate-300"><strong>wco:hasAuthor:</strong> ${b.author_zh || '经典作者'} (${b.author_en || 'Author'})</p>
        <p class="text-xs text-slate-300"><strong>wco:literaryCategory:</strong> ${b.category}</p>
      </div>
      <div class="bg-slate-900/80 p-3 rounded-lg border border-slate-800">
        <h5 class="text-xs font-mono text-blue-400 mb-2">D2 构型域本体映射</h5>
        <p class="text-xs text-slate-300"><strong>wco:charCount (中文):</strong> ${b.zh_chars.toLocaleString()} 字符</p>
        <p class="text-xs text-slate-300"><strong>wco:wordCount (英文):</strong> ${b.en_words.toLocaleString()} 单词</p>
        <p class="text-xs text-slate-300"><strong>wco:chapterCount:</strong> ${b.zh_chapters} 章节</p>
      </div>
      <div class="bg-slate-900/80 p-3 rounded-lg border border-slate-800">
        <h5 class="text-xs font-mono text-purple-400 mb-2">D3 叙事世界域状态</h5>
        <p class="text-xs text-slate-300"><strong>wco:hasCharacter:</strong> 待LLM抽取人物网络 (7-15 关键行动元)</p>
        <p class="text-xs text-slate-300"><strong>wco:involvesEvent:</strong> 核心冲突情节链与时空体设定就绪</p>
      </div>
      <div class="bg-slate-900/80 p-3 rounded-lg border border-slate-800">
        <h5 class="text-xs font-mono text-emerald-400 mb-2">D4 超越与接受域映射</h5>
        <p class="text-xs text-slate-300"><strong>wco:bilingualExpression:</strong> 完全中英双语对齐</p>
        <p class="text-xs text-slate-300"><strong>wco:canonStatus:</strong> 世界文学经典正典著作</p>
      </div>
    </div>
    <div class="bg-slate-950 p-3 rounded-lg border border-slate-800 font-mono text-xs text-slate-400 overflow-x-auto">
      <span class="text-slate-500"># RDF/TTL 形式化描述节点样例</span><br/>
      wco:${b.id} a wco:ClassicWork ;<br/>
      &nbsp;&nbsp;rdfs:label "${b.title_zh}" ;<br/>
      &nbsp;&nbsp;wco:hasAuthor "${b.author_zh || 'Author'}" ;<br/>
      &nbsp;&nbsp;wco:charCount ${b.zh_chars} ;<br/>
      &nbsp;&nbsp;wco:wordCount ${b.en_words} .
    </div>
  `;
  modal.classList.remove("hidden");
}

function closeModal() {
  document.getElementById("book-modal")?.classList.add("hidden");
}

// ==================== 302 Books Full Reader Module ====================

// Populate the select dropdown with all 302 books grouped by category
function populateReaderSelect() {
  const selector = document.getElementById("reader-book-select");
  if (!selector || !g_booksData.length) return;
  
  selector.innerHTML = "";
  
  const categories = [
    { key: "综合名篇大系", label: "📚 综合名篇大系 (108部)" },
    { key: "社会文化经典", label: "🏛️ 社会文化大系 (61部)" },
    { key: "悬疑冒险经典", label: "🔍 悬疑冒险大系 (67部)" },
    { key: "情感故事经典", label: "🌹 情感故事大系 (66部)" }
  ];
  
  categories.forEach(cat => {
    const group = document.createElement("optgroup");
    group.label = cat.label;
    
    const booksInCat = g_booksData.filter(b => b.category.includes(cat.key.replace("经典","")));
    booksInCat.forEach(b => {
      const opt = document.createElement("option");
      opt.value = b.id;
      opt.textContent = `${b.title_zh} (${b.author_zh || '名作'})`;
      if (b.id === g_currentReaderBookId) {
        opt.selected = true;
      }
      group.appendChild(opt);
    });
    
    selector.appendChild(group);
  });
  
  selector.addEventListener("change", (e) => {
    g_currentReaderBookId = e.target.value;
    g_currentChapterIdx = 1;
    loadAndRenderReader(g_currentReaderBookId);
  });

  // Chapter Select Listener
  const chSelector = document.getElementById("reader-chapter-select");
  if (chSelector) {
    chSelector.addEventListener("change", (e) => {
      g_currentChapterIdx = parseInt(e.target.value, 10) || 1;
      renderCurrentReaderContent();
      window.scrollTo({ top: 350, behavior: 'smooth' });
    });
  }
}

function openInReader(bookId) {
  g_currentReaderBookId = bookId;
  g_currentChapterIdx = 1;
  const selector = document.getElementById("reader-book-select");
  if (selector) selector.value = bookId;
  
  document.querySelectorAll(".nav-tab").forEach(t => t.classList.remove("active"));
  document.querySelector('.nav-tab[data-tab="reader"]')?.classList.add("active");
  switchTab("reader");
  loadAndRenderReader(bookId);
}

function setReaderMode(mode) {
  g_readerMode = mode;
  document.querySelectorAll(".reader-mode-btn").forEach(btn => {
    btn.classList.remove("bg-amber-500", "text-slate-950");
    btn.classList.add("bg-slate-800", "text-slate-300");
  });
  const activeBtn = document.getElementById(`btn-mode-${mode}`);
  if (activeBtn) {
    activeBtn.classList.remove("bg-slate-800", "text-slate-300");
    activeBtn.classList.add("bg-amber-500", "text-slate-950");
  }
  renderCurrentReaderContent();
}

function navigateChapter(delta) {
  const data = g_cachedReaderData[g_currentReaderBookId];
  if (!data || !data.chapters) return;
  
  const total = data.chapters.length;
  const target = g_currentChapterIdx + delta;
  if (target >= 1 && target <= total) {
    g_currentChapterIdx = target;
    const chSelector = document.getElementById("reader-chapter-select");
    if (chSelector) chSelector.value = target.toString();
    renderCurrentReaderContent();
    window.scrollTo({ top: 350, behavior: 'smooth' });
  }
}

async function loadAndRenderReader(bookId) {
  const container = document.getElementById("reader-content-body");
  if (!container) return;
  
  container.innerHTML = `
    <div class="py-20 text-center text-slate-400 space-y-3">
      <i class="fa-solid fa-spinner fa-spin text-3xl text-amber-400"></i>
      <p class="text-sm font-medium">正在拉取名著正文与双语对齐段落...</p>
    </div>
  `;
  
  // Force bypass memory and disk cache
  try {
    const res = await fetch(`data/reader/${bookId}.json?_t=${Date.now()}_${Math.random()}`, {
      cache: "no-store",
      headers: { "Cache-Control": "no-cache, no-store, must-revalidate" }
    });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    const data = await res.json();
    g_cachedReaderData[bookId] = data;
    updateChapterDropdown();
    renderCurrentReaderContent();
  } catch (err) {
    console.error("Failed to fetch reader data:", err);
    container.innerHTML = `
      <div class="py-16 text-center text-slate-400 space-y-2">
        <i class="fa-solid fa-triangle-exclamation text-2xl text-amber-400"></i>
        <p class="text-sm">该作品正文加载失败，请检查网络或刷新页面重试。</p>
      </div>
    `;
  }
}

function updateChapterDropdown() {
  const data = g_cachedReaderData[g_currentReaderBookId];
  const chSelector = document.getElementById("reader-chapter-select");
  if (!chSelector || !data || !data.chapters) return;
  
  chSelector.innerHTML = "";
  data.chapters.forEach((ch, idx) => {
    const opt = document.createElement("option");
    opt.value = (idx + 1).toString();
    const t_zh = ch.title_zh ? ch.title_zh.replace(/#\s*/g, '') : `第 ${idx+1} 章`;
    opt.textContent = `第 ${idx+1} 讲: ${t_zh}`;
    if (idx + 1 === g_currentChapterIdx) {
      opt.selected = true;
    }
    chSelector.appendChild(opt);
  });
}

function renderCurrentReaderContent() {
  const container = document.getElementById("reader-content-body");
  if (!container) return;
  
  const data = g_cachedReaderData[g_currentReaderBookId];
  if (!data || !data.chapters || data.chapters.length === 0) {
    container.innerHTML = `<div class="py-16 text-center text-slate-500">本名著暂无正文段落</div>`;
    return;
  }
  
  const chapters = data.chapters;
  const currentChapter = chapters[g_currentChapterIdx - 1] || chapters[0];
  const totalChapters = chapters.length;
  
  // Update nav footer
  const progressEl = document.getElementById("reader-chapter-progress");
  if (progressEl) {
    progressEl.textContent = `第 ${g_currentChapterIdx} / ${totalChapters} 节`;
  }
  const btnPrev = document.getElementById("btn-prev-chapter");
  const btnNext = document.getElementById("btn-next-chapter");
  if (btnPrev) {
    btnPrev.disabled = g_currentChapterIdx <= 1;
    btnPrev.classList.toggle("opacity-40", g_currentChapterIdx <= 1);
  }
  if (btnNext) {
    btnNext.disabled = g_currentChapterIdx >= totalChapters;
    btnNext.classList.toggle("opacity-40", g_currentChapterIdx >= totalChapters);
  }
  
  const pairs = currentChapter.pairs || [];
  const zhParas = currentChapter.zh_paragraphs || [];
  const enParas = currentChapter.en_paragraphs || [];
  
  // Header info in reader
  const headerHtml = `
    <div class="mb-6 pb-4 border-b border-slate-800 flex items-center justify-between flex-wrap gap-2">
      <div>
        <h3 class="text-2xl font-bold text-white font-cinzel">${data.title_zh}</h3>
        <p class="text-xs text-amber-400 font-serif italic mt-0.5">${data.title_en || 'World Classics Reading'}</p>
      </div>
      <div class="text-xs text-slate-300 font-mono">
        <span class="mr-3">创作者: <strong class="text-amber-300 font-medium">${data.author || '经典名家'}</strong></span>
        <span>大系: <span class="px-2 py-0.5 rounded bg-slate-800 text-amber-300 border border-slate-700">${data.category}</span></span>
      </div>
    </div>
  `;
  
  let bodyHtml = "";
  
  if (g_readerMode === 'bilingual') {
    let rowsHtml = "";
    pairs.forEach((p, pIdx) => {
      const zp = (p.zh || "").trim();
      const ep = (p.en || "").trim();
      
      const isZhHeading = zp.startsWith('#') || zp.startsWith('第') && zp.length < 25;
      const isEnHeading = ep.startsWith('#') || ep.toUpperCase().startsWith('CHAPTER') && ep.length < 35;
      
      if (isZhHeading || isEnHeading) {
        rowsHtml += `
          <div class="grid grid-cols-1 lg:grid-cols-2 gap-6 p-4 rounded-xl bg-amber-500/10 border border-amber-500/20 mb-3">
            <div class="reader-zh text-amber-300 font-bold text-lg">
              ${zp.replace(/#\s*/g, '')}
            </div>
            <div class="reader-en text-amber-200 font-bold text-lg font-cinzel">
              ${ep.replace(/#\s*/g, '')}
            </div>
          </div>
        `;
      } else {
        rowsHtml += `
          <div class="reader-pair-card grid grid-cols-1 lg:grid-cols-2 gap-6 p-4 rounded-xl cursor-pointer select-text" onclick="this.classList.toggle('active-focus')" title="点击锁定高亮此双语对照段落">
            <span class="para-num-badge">§ ${pIdx + 1}</span>
            <div class="reader-zh leading-relaxed text-justify">
              ${zp}
            </div>
            <div class="reader-en leading-relaxed text-justify">
              ${ep}
            </div>
          </div>
        `;
      }
    });
    bodyHtml = `<div class="space-y-2">${rowsHtml}</div>`;
  } else if (g_readerMode === 'zh') {
    bodyHtml = `
      <div class="max-w-3xl mx-auto space-y-6 reader-zh leading-relaxed text-justify">
        ${zhParas.map(p => {
          if (p.startsWith('#') || p.startsWith('第') && p.length < 25) {
            return `<h4 class="text-xl font-bold text-amber-400 pt-4 pb-2 text-center border-b border-slate-800 font-cinzel">${p.replace(/#\s*/g, '')}</h4>`;
          }
          return `<p class="indent-8">${p}</p>`;
        }).join("")}
      </div>
    `;
  } else if (g_readerMode === 'en') {
    bodyHtml = `
      <div class="max-w-3xl mx-auto space-y-6 reader-en leading-relaxed text-justify font-serif">
        ${enParas.map(p => {
          if (p.startsWith('#') || p.toUpperCase().startsWith('CHAPTER') && p.length < 35) {
            return `<h4 class="text-xl font-bold text-indigo-400 pt-4 pb-2 text-center font-cinzel border-b border-slate-800">${p.replace(/#\s*/g, '')}</h4>`;
          }
          return `<p>${p}</p>`;
        }).join("")}
      </div>
    `;
  }
  
  container.innerHTML = headerHtml + bodyHtml;
}


// =========================================================================
// 4x7xN Knowledge Graph & SPARQL Reasoning Engine
// =========================================================================

let g_ontologyGraphChart = null;
let g_graphDataCache = null;
let g_cqDataCache = [];
let g_currentActiveCQIndex = 0;

async function initOntologyGraph() {
  const dom = document.getElementById("ontology-graph-box");
  if (!dom || typeof echarts === "undefined") return;

  if (!g_ontologyGraphChart) {
    g_ontologyGraphChart = echarts.init(dom);
    window.addEventListener("resize", () => {
      if (g_ontologyGraphChart) g_ontologyGraphChart.resize();
    });
  }

  if (g_graphDataCache) {
    renderGraphOption(g_graphDataCache);
    return;
  }

  g_ontologyGraphChart.showLoading({
    text: '正在载入 4×7×N 本体拓扑图谱...',
    color: '#f59e0b',
    textColor: '#9ca3af',
    maskColor: 'rgba(10, 14, 23, 0.8)'
  });

  try {
    const res = await fetch(`data/graph_data.json?v=${Date.now()}`);
    if (!res.ok) throw new Error("HTTP " + res.status);
    g_graphDataCache = await res.json();
    g_ontologyGraphChart.hideLoading();
    renderGraphOption(g_graphDataCache);

    // Node click to open in reader if it's a book
    g_ontologyGraphChart.on("click", (params) => {
      if (params.dataType === "node") {
        const node = params.data;
        if (node.category === 0 && node.id.startsWith("CL_")) { // 经典著作
          if (confirm(`是否立即打开《${node.name}》的双语沉浸式阅读器？`)) {
            openInReader(node.id);
          }
        }
      }
    });
  } catch (err) {
    console.error("Failed to load graph data:", err);
    g_ontologyGraphChart.hideLoading();
    dom.innerHTML = '<div class="py-20 text-center text-slate-500">拓扑图谱载入失败，请刷新页面重试。</div>';
  }
}

function renderGraphOption(graph) {
  if (!g_ontologyGraphChart || !graph) return;

  const categories = graph.metadata.categories || [
    { name: "经典著作" },
    { name: "创作者" },
    { name: "文学流派" },
    { name: "核心主题" },
    { name: "文学时空体" }
  ];

  const catMap = {
    "经典著作": 0,
    "创作者": 1,
    "文学流派": 2,
    "核心主题": 3,
    "文学时空体": 4
  };

  const formattedNodes = graph.nodes.map(n => ({
    id: n.id,
    name: n.name,
    category: catMap[n.category] !== undefined ? catMap[n.category] : 0,
    symbolSize: n.symbolSize || 20,
    value: n.category,
    tooltip: {
      formatter: `<strong>${n.name}</strong><br/><span style="color:#f59e0b">${n.category}</span>`
    }
  }));

  const option = {
    backgroundColor: 'transparent',
    tooltip: {},
    legend: {
      data: categories.map(c => c.name),
      textStyle: { color: '#94a3b8', fontSize: 11 },
      top: 10,
      left: 10
    },
    series: [
      {
        name: '4×7×N本体论',
        type: 'graph',
        layout: 'force',
        data: formattedNodes,
        links: graph.edges,
        categories: categories,
        roam: true,
        label: {
          show: true,
          position: 'right',
          formatter: '{b}',
          fontSize: 10,
          color: '#cbd5e1'
        },
        lineStyle: {
          color: 'source',
          curveness: 0.1,
          opacity: 0.45,
          width: 1.2
        },
        emphasis: {
          focus: 'adjacency',
          lineStyle: { width: 3, opacity: 0.9 }
        },
        force: {
          repulsion: 85,
          gravity: 0.12,
          edgeLength: [40, 90],
          friction: 0.6
        }
      }
    ]
  };

  g_ontologyGraphChart.setOption(option);
}

function resetOntologyGraphZoom() {
  if (g_ontologyGraphChart) {
    g_ontologyGraphChart.dispatchAction({
      type: 'restore'
    });
  }
}

// SPARQL Engine Module
async function initSparqlModule() {
  const cqContainer = document.getElementById("cq-list");
  if (!cqContainer) return;

  try {
    const res = await fetch(`data/competency_questions.json?v=${Date.now()}`);
    if (!res.ok) throw new Error("HTTP " + res.status);
    g_cqDataCache = await res.json();
    renderCQList();
    selectCompetencyQuestion(0);
  } catch (err) {
    console.error("Failed to load CQs:", err);
  }
}

function renderCQList() {
  const container = document.getElementById("cq-list");
  if (!container || !g_cqDataCache.length) return;

  container.innerHTML = "";
  g_cqDataCache.forEach((q, idx) => {
    const card = document.createElement("div");
    card.className = `p-3 rounded-xl border cursor-pointer transition ${
      idx === g_currentActiveCQIndex
        ? "bg-amber-500/15 border-amber-500/40 text-amber-200"
        : "bg-slate-900/60 border-slate-800 text-slate-300 hover:border-slate-700"
    }`;
    card.onclick = () => selectCompetencyQuestion(idx);

    card.innerHTML = `
      <div class="flex items-center justify-between mb-1">
        <span class="text-[10px] font-mono px-1.5 py-0.5 rounded bg-slate-800 text-amber-400 font-bold">${q.id}</span>
        <i class="fa-solid fa-chevron-right text-[10px] text-slate-500"></i>
      </div>
      <h4 class="text-xs font-bold leading-snug">${q.title}</h4>
      <p class="text-[11px] text-slate-400 mt-1 line-clamp-2">${q.description}</p>
    `;
    container.appendChild(card);
  });
}

function selectCompetencyQuestion(idx) {
  g_currentActiveCQIndex = idx;
  renderCQList();

  const q = g_cqDataCache[idx];
  if (!q) return;

  const editor = document.getElementById("sparql-editor");
  if (editor) editor.value = q.sparql;

  const badge = document.getElementById("active-cq-badge");
  if (badge) badge.textContent = `${q.id} : ${q.title.split(':')[1] || q.id}`;

  executeCurrentSparql();
}

function resetDefaultSparql() {
  selectCompetencyQuestion(g_currentActiveCQIndex);
}

function executeCurrentSparql() {
  const resultBody = document.getElementById("sparql-result-body");
  const countEl = document.getElementById("sparql-result-count");
  if (!resultBody) return;

  const q = g_cqDataCache[g_currentActiveCQIndex];
  if (!q || !q.reasoning_result) {
    resultBody.innerHTML = '<div class="py-10 text-center text-slate-500">该查询暂无推理匹配结果。</div>';
    if (countEl) countEl.textContent = "0 个命中实体";
    return;
  }

  const results = q.reasoning_result;
  if (countEl) countEl.textContent = `${results.length} 个命中推理实体`;

  // Render Table
  let tableHtml = `
    <table class="w-full text-left text-xs text-slate-300">
      <thead class="bg-slate-900/80 uppercase font-mono text-[10px] text-amber-400/90 border-b border-slate-800">
        <tr>
          <th class="py-2.5 px-3">实体名称</th>
          <th class="py-2.5 px-3">作者 / 源节点</th>
          <th class="py-2.5 px-3">本体流派 / 主题</th>
          <th class="py-2.5 px-3">时空体 / 影响特征</th>
          <th class="py-2.5 px-3 text-right">操作</th>
        </tr>
      </thead>
      <tbody class="divide-y divide-slate-800/60 font-serif">
  `;

  results.forEach(row => {
    const title = row.work || row.source || "名作";
    const author = row.author || row.target || "名家";
    const theme = row.theme || "文学流派传承";
    const chrono = row.chrono || row.impact || "经典时空";

    tableHtml += `
      <tr class="hover:bg-slate-800/40 transition">
        <td class="py-2.5 px-3 font-bold text-white">${title}</td>
        <td class="py-2.5 px-3 text-amber-300">${author}</td>
        <td class="py-2.5 px-3"><span class="px-2 py-0.5 rounded bg-slate-800 text-[11px] text-slate-300 border border-slate-700">${theme}</span></td>
        <td class="py-2.5 px-3 text-slate-400 text-[11px]">${chrono}</td>
        <td class="py-2.5 px-3 text-right">
          <button onclick="searchAndReadBook('${title.split(' ')[0]}')" class="px-2 py-1 rounded bg-amber-500/10 hover:bg-amber-500 text-amber-400 hover:text-slate-950 font-sans text-[10px] font-bold transition">
            <i class="fa-solid fa-book-open mr-1"></i>阅读
          </button>
        </td>
      </tr>
    `;
  });

  tableHtml += `</tbody></table>`;
  resultBody.innerHTML = tableHtml;
}

function searchAndReadBook(keyword) {
  const match = g_booksData.find(b => b.title_zh.includes(keyword) || keyword.includes(b.title_zh));
  if (match) {
    openInReader(match.id);
  } else {
    // Switch to catalog
    switchTab("catalog");
    const input = document.getElementById("search-input");
    if (input) {
      input.value = keyword;
      input.dispatchEvent(new Event("input"));
    }
  }
}

function forceRefreshReaderData() {
  g_cachedReaderData = {};
  if (g_currentReaderBookId) {
    loadAndRenderReader(g_currentReaderBookId);
  }
}

// =========================================================================
// Advanced Ontology Analytics Dashboard Charts
// =========================================================================

let g_ontologyStatsCache = null;
let g_chartGenre = null;
let g_chartTheme = null;
let g_chartChrono = null;
let g_chartEpoch = null;
let g_chartTopAuthors = null;
let g_chartTreemap = null;
let g_chartScatter = null;
let g_chartForms = null;
let g_dedicatedGraphChart = null;
function initOntologyDashboardCharts() {
  if (typeof echarts === "undefined") return;

  const stats = DEFAULT_ONTOLOGY_STATS;
  const advStats = DEFAULT_ADVANCED_STATS;
  if (!stats) return;

  // Chart 1: Genres Bar
  const domGenre = document.getElementById("chart-ontology-genres");
  if (domGenre) {
    try {
      if (!g_chartGenre) g_chartGenre = echarts.init(domGenre);
      const genreNames = stats.genres.map(g => g.name);
      const genreValues = stats.genres.map(g => g.value);
      g_chartGenre.setOption({
        backgroundColor: 'transparent',
        tooltip: { trigger: 'axis', axisPointer: { type: 'shadow' } },
        grid: { left: '3%', right: '4%', bottom: '8%', top: '8%', containLabel: true },
        xAxis: {
          type: 'category',
          data: genreNames,
          axisLabel: { color: '#94a3b8', fontSize: 10, interval: 0, rotate: 25 },
          axisLine: { lineStyle: { color: '#334155' } }
        },
        yAxis: {
          type: 'value',
          axisLabel: { color: '#94a3b8', fontSize: 10 },
          splitLine: { lineStyle: { color: '#1e293b' } }
        },
        series: [{
          name: '作品数量',
          type: 'bar',
          data: genreValues,
          itemStyle: {
            borderRadius: [6, 6, 0, 0],
            color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
              { offset: 0, color: '#f59e0b' },
              { offset: 1, color: '#d97706' }
            ])
          },
          label: { show: true, position: 'top', color: '#fcd34d', fontSize: 10 }
        }]
      });
      g_chartGenre.resize();
    } catch(err) { console.error('Error rendering genre chart:', err); }
  }

  // Chart 2: Themes Nightingale Rose Chart
  const domTheme = document.getElementById("chart-ontology-themes");
  if (domTheme) {
    try {
      if (!g_chartTheme) g_chartTheme = echarts.init(domTheme);
      g_chartTheme.setOption({
        backgroundColor: 'transparent',
        tooltip: { trigger: 'item', formatter: '{b}: {c} 部 ({d}%)' },
        legend: { show: false },
        series: [{
          name: '核心主题',
          type: 'pie',
          radius: [25, 110],
          center: ['50%', '50%'],
          roseType: 'radius',
          itemStyle: { borderRadius: 5 },
          label: { color: '#cbd5e1', fontSize: 10, formatter: '{b} ({c}部)' },
          data: stats.themes.map((t, idx) => {
            const colors = ['#ec4899', '#f43f5e', '#a855f7', '#6366f1', '#3b82f6', '#06b6d4', '#10b981', '#f59e0b'];
            return { value: t.value, name: t.name, itemStyle: { color: colors[idx % colors.length] } };
          })
        }]
      });
      g_chartTheme.resize();
    } catch(err) { console.error('Error rendering theme chart:', err); }
  }

  // Chart 3: Chronotopes Radar
  const domChrono = document.getElementById("chart-ontology-chronotopes");
  if (domChrono) {
    try {
      if (!g_chartChrono) g_chartChrono = echarts.init(domChrono);
      const maxVal = Math.max(...stats.chronotopes.map(c => c.value)) * 1.15;
      g_chartChrono.setOption({
        backgroundColor: 'transparent',
        tooltip: {},
        radar: {
          indicator: stats.chronotopes.map(c => ({ name: c.name, max: maxVal })),
          splitArea: { show: false },
          axisLine: { lineStyle: { color: '#334155' } },
          splitLine: { lineStyle: { color: '#1e293b' } },
          axisName: { color: '#cbd5e1', fontSize: 10 }
        },
        series: [{
          name: '文学时空体',
          type: 'radar',
          data: [{
            value: stats.chronotopes.map(c => c.value),
            name: '名著时空分布',
            symbol: 'circle',
            symbolSize: 6,
            lineStyle: { width: 2, color: '#8b5cf6' },
            areaStyle: { color: 'rgba(139, 92, 246, 0.35)' },
            itemStyle: { color: '#c084fc' }
          }]
        }]
      });
      g_chartChrono.resize();
    } catch(err) { console.error('Error rendering chrono chart:', err); }
  }

  // Chart 4: Epochs Area Stream
  const domEpoch = document.getElementById("chart-ontology-epochs");
  if (domEpoch) {
    try {
      if (!g_chartEpoch) g_chartEpoch = echarts.init(domEpoch);
      const epochNames = stats.epochs.map(e => e.name);
      const epochValues = stats.epochs.map(e => e.value);
      g_chartEpoch.setOption({
        backgroundColor: 'transparent',
        tooltip: { trigger: 'axis' },
        grid: { left: '3%', right: '4%', bottom: '8%', top: '8%', containLabel: true },
        xAxis: {
          type: 'category',
          boundaryGap: false,
          data: epochNames,
          axisLabel: { color: '#94a3b8', fontSize: 10, interval: 0, rotate: 18 },
          axisLine: { lineStyle: { color: '#334155' } }
        },
        yAxis: {
          type: 'value',
          axisLabel: { color: '#94a3b8', fontSize: 10 },
          splitLine: { lineStyle: { color: '#1e293b' } }
        },
        series: [{
          name: '名著创作思潮',
          type: 'line',
          smooth: true,
          data: epochValues,
          lineStyle: { width: 3, color: '#10b981' },
          areaStyle: {
            color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
              { offset: 0, color: 'rgba(16, 185, 129, 0.45)' },
              { offset: 1, color: 'rgba(16, 185, 129, 0.02)' }
            ])
          },
          itemStyle: { color: '#34d399' }
        }]
      });
      g_chartEpoch.resize();
    } catch(err) { console.error('Error rendering epoch chart:', err); }
  }


  // ==========================================
  // Chart 5: Top 10 Literary Master Authors
  // ==========================================
  const domAuthors = document.getElementById("chart-top-authors");
  if (domAuthors && advStats && advStats.top_authors) {
    try {
      if (!g_chartTopAuthors) g_chartTopAuthors = echarts.init(domAuthors);
      const authors = [...advStats.top_authors].reverse();
      g_chartTopAuthors.setOption({
        backgroundColor: 'transparent',
        tooltip: {
          trigger: 'axis',
          axisPointer: { type: 'shadow' },
          formatter: (p) => {
            const d = authors[p[0].dataIndex];
            return `<strong>${d.name}</strong><br/>收录作品: <span style="color:#f59e0b">${d.count} 部</span><br/>中文总字数: <span style="color:#38bdf8">${d.chars} 万字</span>`;
          }
        },
        grid: { left: '3%', right: '12%', bottom: '3%', top: '5%', containLabel: true },
        xAxis: {
          type: 'value',
          name: '部数',
          axisLabel: { color: '#94a3b8', fontSize: 10 },
          splitLine: { lineStyle: { color: '#1e293b' } }
        },
        yAxis: {
          type: 'category',
          data: authors.map(a => a.name),
          axisLabel: { color: '#e2e8f0', fontSize: 11 },
          axisLine: { lineStyle: { color: '#334155' } }
        },
        series: [{
          name: '收录部数',
          type: 'bar',
          data: authors.map(a => a.count),
          itemStyle: {
            borderRadius: [0, 6, 6, 0],
            color: new echarts.graphic.LinearGradient(0, 0, 1, 0, [
              { offset: 0, color: '#f59e0b' },
              { offset: 1, color: '#ef4444' }
            ])
          },
          label: {
            show: true,
            position: 'right',
            color: '#fcd34d',
            fontSize: 10,
            formatter: '{c} 部'
          }
        }]
      });
      g_chartTopAuthors.resize();
    } catch(err) { console.error('Error rendering top authors chart:', err); }
  }

  // ==========================================
  // Chart 6: Geocultural Spheres Treemap
  // ==========================================
  const domTreemap = document.getElementById("chart-geocultural-treemap");
  if (domTreemap && advStats && advStats.treemap_data) {
    try {
      if (!g_chartTreemap) g_chartTreemap = echarts.init(domTreemap);
      g_chartTreemap.setOption({
        backgroundColor: 'transparent',
        tooltip: {
          formatter: (p) => {
            return `<strong>${p.name}</strong><br/>名著典藏: <span style="color:#10b981">${p.value} 部</span>`;
          }
        },
        series: [{
          name: '地缘圈层',
          type: 'treemap',
          visibleMin: 1,
          label: {
            show: true,
            formatter: '{b}\n{c}部',
            fontSize: 11,
            color: '#ffffff'
          },
          upperLabel: {
            show: true,
            height: 24,
            color: '#f8fafc',
            backgroundColor: '#0f172a'
          },
          itemStyle: {
            borderColor: '#020617',
            borderWidth: 2,
            gapWidth: 2
          },
          levels: [
            {
              itemStyle: { borderWidth: 0, gapWidth: 4 }
            },
            {
              itemStyle: { gapWidth: 2 },
              colorMappingBy: 'value',
              color: ['#047857', '#0284c7', '#7c3aed', '#db2777', '#d97706', '#475569']
            }
          ],
          data: advStats.treemap_data
        }]
      });
      g_chartTreemap.resize();
    } catch(err) { console.error('Error rendering treemap chart:', err); }
  }

  // ==========================================
  // Chart 7: Bilingual Scatter Plot
  // ==========================================
  const domScatter = document.getElementById("chart-bilingual-scatter");
  if (domScatter && advStats && advStats.scatter_data) {
    try {
      if (!g_chartScatter) g_chartScatter = echarts.init(domScatter);
      g_chartScatter.setOption({
        backgroundColor: 'transparent',
        tooltip: {
          formatter: (p) => {
            const v = p.value;
            return `<strong>《${v[3]}》</strong> (${v[4]})<br/>大系: <span style="color:#38bdf8">${v[5]}</span><br/>中文字数: ${v[0]} 万字<br/>英文词数: ${v[1]} 万词<br/>章节数: ${v[2]} 章`;
          }
        },
        grid: { left: '4%', right: '8%', bottom: '10%', top: '10%', containLabel: true },
        xAxis: {
          name: '中文规模 (万字)',
          type: 'value',
          axisLabel: { color: '#94a3b8', fontSize: 10 },
          splitLine: { lineStyle: { color: '#1e293b' } }
        },
        yAxis: {
          name: '英文规模 (万词)',
          type: 'value',
          axisLabel: { color: '#94a3b8', fontSize: 10 },
          splitLine: { lineStyle: { color: '#1e293b' } }
        },
        series: [{
          name: '名著双语分布',
          type: 'scatter',
          symbolSize: (data) => Math.min(24, Math.max(6, data[2] * 0.8)),
          data: advStats.scatter_data,
          itemStyle: {
            color: (params) => {
              const cat = params.value[5];
              if (cat === '综合名篇大系') return 'rgba(245, 158, 11, 0.75)';
              if (cat === '社会文化大系') return 'rgba(59, 130, 246, 0.75)';
              if (cat === '悬疑冒险大系') return 'rgba(168, 85, 247, 0.75)';
              return 'rgba(236, 72, 153, 0.75)';
            },
            borderColor: '#ffffff',
            borderWidth: 0.5
          }
        }]
      });
      g_chartScatter.resize();
    } catch(err) { console.error('Error rendering scatter chart:', err); }
  }

  // ==========================================
  // Chart 8: Literary Forms Doughnut
  // ==========================================
  const domForms = document.getElementById("chart-literary-forms");
  if (domForms && advStats && advStats.forms_data) {
    try {
      if (!g_chartForms) g_chartForms = echarts.init(domForms);
      g_chartForms.setOption({
        backgroundColor: 'transparent',
        tooltip: { trigger: 'item', formatter: '{b}: {c} 部 ({d}%)' },
        legend: {
          orient: 'vertical',
          right: '5%',
          top: 'center',
          textStyle: { color: '#94a3b8', fontSize: 10 }
        },
        series: [{
          name: '体裁形态',
          type: 'pie',
          radius: ['45%', '72%'],
          center: ['35%', '50%'],
          avoidLabelOverlap: false,
          itemStyle: {
            borderRadius: 6,
            borderColor: '#020617',
            borderWidth: 2
          },
          label: { show: false },
          emphasis: {
            label: {
              show: true,
              fontSize: 12,
              fontWeight: 'bold',
              color: '#ffffff',
              formatter: '{b}\n{c}部'
            }
          },
          data: advStats.forms_data.map((item, idx) => {
            const colors = ['#8b5cf6', '#3b82f6', '#10b981', '#f59e0b', '#ec4899'];
            return {
              value: item.value,
              name: item.name,
              itemStyle: { color: colors[idx % colors.length] }
            };
          })
        }]
      });
      g_chartForms.resize();
    } catch(err) { console.error('Error rendering forms chart:', err); }
  }

}

async function initDedicatedGraphStudio() {
  const dom = document.getElementById("dedicated-graph-canvas");
  if (!dom || typeof echarts === "undefined") return;

  if (!g_dedicatedGraphChart) {
    g_dedicatedGraphChart = echarts.init(dom);
    window.addEventListener("resize", () => {
      if (g_dedicatedGraphChart) g_dedicatedGraphChart.resize();
    });
  }

  if (!g_graphDataCache) {
    try {
      const res = await fetch(`data/graph_data.json?_t=${Date.now()}`);
      if (!res.ok) throw new Error("HTTP " + res.status);
      g_graphDataCache = await res.json();
    } catch (err) {
      console.error("Failed to load dedicated graph:", err);
      return;
    }
  }

  renderDedicatedGraph(g_graphDataCache);

  // Inspector on click
  g_dedicatedGraphChart.on("click", (params) => {
    if (params.dataType === "node") {
      inspectGraphNode(params.data);
    }
  });
}

function renderDedicatedGraph(graph) {
  if (!g_dedicatedGraphChart || !graph) return;

  const categories = graph.metadata.categories || [
    { name: "经典著作" },
    { name: "创作者" },
    { name: "文学流派" },
    { name: "核心主题" },
    { name: "文学时空体" }
  ];

  const catMap = { "经典著作": 0, "创作者": 1, "文学流派": 2, "核心主题": 3, "文学时空体": 4 };

  const formattedNodes = graph.nodes.map(n => ({
    id: n.id,
    name: n.name,
    category: catMap[n.category] !== undefined ? catMap[n.category] : 0,
    symbolSize: n.symbolSize || 22,
    raw: n
  }));

  g_dedicatedGraphChart.setOption({
    backgroundColor: 'transparent',
    tooltip: {
      formatter: (p) => {
        if (p.dataType === 'node') {
          return `<strong>${p.data.name}</strong><br/><span style="color:#f59e0b">${p.data.raw.category}</span>`;
        }
        return `${p.data.relation || '关联'}`;
      }
    },
    legend: {
      data: categories.map(c => c.name),
      textStyle: { color: '#94a3b8', fontSize: 11 },
      top: 10,
      left: 10
    },
    series: [{
      name: '4×7×N全量知识图谱',
      type: 'graph',
      layout: 'force',
      data: formattedNodes,
      links: graph.edges,
      categories: categories,
      roam: true,
      label: {
        show: true,
        position: 'right',
        formatter: '{b}',
        fontSize: 10,
        color: '#cbd5e1'
      },
      lineStyle: {
        color: 'source',
        curveness: 0.12,
        opacity: 0.4,
        width: 1.2
      },
      emphasis: {
        focus: 'adjacency',
        lineStyle: { width: 3.5, opacity: 0.95 }
      },
      force: {
        repulsion: 95,
        gravity: 0.1,
        edgeLength: [40, 110],
        friction: 0.6
      }
    }]
  });
}

function inspectGraphNode(nodeData) {
  const inspector = document.getElementById("inspector-content");
  const badge = document.getElementById("inspector-badge");
  if (!inspector || !nodeData) return;

  const raw = nodeData.raw || {};
  const isBook = raw.category === "经典著作" && raw.id.startsWith("CL_");

  if (badge) {
    badge.textContent = raw.category || "实体";
    badge.className = "px-2 py-0.5 rounded text-[10px] font-mono " + (
      isBook ? "bg-blue-500/20 text-blue-300" :
      raw.category === "创作者" ? "bg-emerald-500/20 text-emerald-300" :
      raw.category === "文学流派" ? "bg-amber-500/20 text-amber-300" : "bg-purple-500/20 text-purple-300"
    );
  }

  let html = `
    <div class="space-y-3">
      <div>
        <h4 class="text-base font-bold text-white font-cinzel">${raw.name}</h4>
        <p class="text-xs text-amber-400 font-serif mt-0.5">${raw.title_en || raw.name_en || ''}</p>
      </div>
  `;

  if (isBook) {
    html += `
      <div class="space-y-1.5 p-3 rounded-xl bg-slate-900/80 border border-slate-800 text-[11px]">
        <div><span class="text-slate-500">作者:</span> <strong class="text-slate-200">${raw.author || '名家'}</strong></div>
        <div><span class="text-slate-500">大系:</span> <span class="text-amber-300">${raw.category_name || '经典名篇'}</span></div>
      </div>
      <button onclick="openInReader('${raw.id}')" class="w-full py-2 px-3 rounded-xl bg-gradient-to-r from-amber-500 to-amber-600 hover:from-amber-400 hover:to-amber-500 text-slate-950 font-bold text-xs flex items-center justify-center gap-1.5 transition shadow-lg shadow-amber-500/20">
        <i class="fa-solid fa-book-open"></i>立即在双语阅读器中沉浸阅读
      </button>
    `;
  } else if (raw.desc) {
    html += `
      <div class="p-3 rounded-xl bg-slate-900/80 border border-slate-800 text-[11px] leading-relaxed text-slate-300">
        ${raw.desc}
      </div>
    `;
  }

  html += `</div>`;
  inspector.innerHTML = html;
}

function filterGraphByKeyword(kw) {
  if (!g_dedicatedGraphChart || !g_graphDataCache) return;
  const filteredNodes = g_graphDataCache.nodes.filter(n => 
    n.name.includes(kw) || n.category.includes(kw) || (n.category_name && n.category_name.includes(kw))
  );
  const matchedIds = new Set(filteredNodes.map(n => n.id));
  const filteredEdges = g_graphDataCache.edges.filter(e => matchedIds.has(e.source) || matchedIds.has(e.target));
  renderDedicatedGraph({ metadata: g_graphDataCache.metadata, nodes: filteredNodes, edges: filteredEdges });
}

function resetGraphFilter() {
  if (g_graphDataCache) renderDedicatedGraph(g_graphDataCache);
}

window.addEventListener('resize', () => {
  if (typeof echarts === 'undefined') return;
  const allCharts = [
    typeof g_chartInstance1 !== 'undefined' ? g_chartInstance1 : null,
    typeof g_chartInstance2 !== 'undefined' ? g_chartInstance2 : null,
    typeof g_chartGenre !== 'undefined' ? g_chartGenre : null,
    typeof g_chartTheme !== 'undefined' ? g_chartTheme : null,
    typeof g_chartChrono !== 'undefined' ? g_chartChrono : null,
    typeof g_chartEpoch !== 'undefined' ? g_chartEpoch : null,
    typeof g_chartTopAuthors !== 'undefined' ? g_chartTopAuthors : null,
    typeof g_chartTreemap !== 'undefined' ? g_chartTreemap : null,
    typeof g_chartScatter !== 'undefined' ? g_chartScatter : null,
    typeof g_chartForms !== 'undefined' ? g_chartForms : null,
    typeof g_dedicatedGraphChart !== 'undefined' ? g_dedicatedGraphChart : null,
    typeof g_ontologyGraphChart !== 'undefined' ? g_ontologyGraphChart : null
  ];
  allCharts.forEach(c => {
    if (c && typeof c.resize === 'function') {
      try { c.resize(); } catch(e){}
    }
  });
});


window.addEventListener('load', () => {
  setTimeout(() => {
    initOntologyDashboardCharts();
    window.dispatchEvent(new Event('resize'));
  }, 200);
});
