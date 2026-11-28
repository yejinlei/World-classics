# World Classics Multidimensional Ontology (世界名著 4×7×N 超维度本体知识平台)

[![GitHub Pages](https://img.shields.io/badge/GitHub%20Pages-Live%20Demo-brightgreen?logo=github)](https://<your-username>.github.io/<your-repo>/)
[![W3C OWL](https://img.shields.io/badge/Ontology-W3C%20OWL%20%2F%20TTL-blue)](ontology/world_classics_4x7.ttl)
[![Corpus Scale](https://img.shields.io/badge/Corpus-302%20Classics%20%7C%2028M%20Words-amber)](data/master_corpus_manifest.json)
[![Architecture](https://img.shields.io/badge/Serverless-Pure%20Static%20SPA-purple)](#)

本项目是一个融合**文学哲学理论、叙事学、知识工程与数字人文**的大型开源知识图谱与语料平台。通过 $4 \times 7 \times N$ 超维度本体论，对世界文学经典进行了语义化形式建模，并提供了全静态、无服务器（Serverless）架构的交互式前端平台，支持一键部署到 **GitHub Pages**。

---

## 🌟 核心特色与数据规模

* **📚 302 册世界名著完整语料底座**：
  * **双语译林文库**：108 册世界文学名著（毛姆、海明威、菲茨杰拉德、奥斯汀、马克·吐温等）。
  * **外研社双语读库**：194 册经典巨构（涵盖社会文化书系 61 册、悬疑冒险书系 67 册、情感故事书系 66 册）。
* **📝 纯正文规模**：
  * **中文字符数**：`27,956,107` 字（约 2800 万汉字）。
  * **英文单词数**：`14,602,855` 词（约 1460 万词汇）。
* **🌐 4×7×N 超维度本体**：
  * **四大存在域**：发生域（$D_1$）、构型域（$D_2$）、叙事世界域（$D_3$）、超越与接受域（$D_4$）。
  * **28个核心分面**：融合 IFLA LRM、CIDOC-CRM 与文论流派标准。
* **🚀 纯静态无服务器架构**：
  * 零后端依赖，无需服务器即可在浏览器中完成秒级检索、图表分析与双语对比阅读。

---

## 🚀 部署至 GitHub Pages 步骤

### 第一步：在 GitHub 上创建仓库
在 GitHub 个人主页点击 **New Repository**，命名为 `World-classics`（或您喜欢的名字），设为 Public。

### 第二步：推送本地代码到远程仓库
在终端中执行以下命令（将 `<your-username>` 替换为您的 GitHub 用户名）：

```bash
# 1. 初始化并提交本地文件
git init
git add .
git commit -m "feat: release World Classics 4x7xN ontology and web platform"

# 2. 关联远程仓库并推送到 main 分支
git branch -M main
git remote add origin https://github.com/<your-username>/World-classics.git
git push -u origin main
```

### 第三步：启用 GitHub Pages 服务
1. 进入 GitHub 仓库页面，点击顶部的 **Settings**（设置）；
2. 在左侧菜单中找到 **Pages**；
3. 在 **Build and deployment** 下：
   * **Source** 选择：`Deploy from a branch`
   * **Branch** 选择：`main` 分支，目录选择 `/ (root)`
4. 点击 **Save** 保存。
5. 稍等 1~2 分钟，GitHub 会为您生成公网访问链接：
   `https://<your-username>.github.io/World-classics/`

---

## 📂 核心文件目录索引

```
├── index.html                   # 现代化静态单页应用 (SPA 界面)
├── app.js                       # 交互逻辑、ECharts 图表、检索与阅读器
├── style.css                    # 典雅学者风样式与响应式设计
├── ontology/
│   └── world_classics_4x7.ttl   # W3C OWL/TTL 核心本体规范文件
├── data/
│   ├── books_web.json           # 前端高性能检索索引与精选章节库 (145KB)
│   ├── master_corpus_manifest.json # 302册名著总语料统计清单
│   └── ...
└── scripts/
    ├── extract_books.py         # 译林 108 册提取脚本
    └── extract_fltrp_books.py   # 外研社 194 册段落级对照提取脚本
```

---

## 📄 License
MIT License.
