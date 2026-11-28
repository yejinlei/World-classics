# 《世界名著 4×7×N 全景本体论体系规范》
# (World Classics 4×7×N Comprehensive Ontology Specification - WCO)

## 0. 体系概述与设计哲学

世界名著本体论（World Classics Ontology, 简称 **WCO**）旨在解决文学经典的计算语义表征难题。文学经典不仅是一串文本字符，更是具有**历史生产性、审美建构性、叙事多维性与跨文化互文流变性**的复合精神存在。

本体系采用 **$4 \times 7 \times N$** 三维超立方体矩阵架构：
* **4 大宏观核心领域（Macro Domains, $D_1 \sim D_4$）**：覆盖文学作品从社会历史孕育、文本物理生成、虚构宇宙建构到跨时空传播的全生命周期。
* **28 个一级核心范畴（Fundamental Facets, $F_{1.1} \sim F_{4.7}$）**：每个宏观领域解构为 7 个严密的学术与工程学范畴。
* **$N$ 个细粒度子类、属性网络与形式化公理（Fine-grained Entities, Properties & Axioms）**：支撑从细粒度文本分析、语义推理到 GraphRAG 增强检索。

---

## 一、 顶层架构矩阵（4 × 7 范畴总览）

| 宏观领域 (Domains) | 范畴代码 | 范畴名称 (Facet Name) | 核心语义与学科对齐 |
| :--- | :--- | :--- | :--- |
| **$D_1$: 文学生产与创作者域**<br>*(Literary Production & Agent)* | $F_{1.1}$ | 创作者身份与谱系 (Agent Profile) | FOAF / PROV-O：作者、译者、编者、原名、笔名、生卒、族裔 |
| | $F_{1.2}$ | 创作生命期与编年 (Chronology & Trajectory) | CIDOC-CRM：早年、创作爆发期、流亡、沉默期与重大转折事件 |
| | $F_{1.3}$ | 思想渊源与师承网 (Ideological Genealogy) | 哲学思潮承袭、文学师承、交际圈（如布鲁姆斯伯里圈、失落的一代） |
| | $F_{1.4}$ | 时代背景与历史场域 (Historical Context) | 经济形态、社会阶层变迁、政治运动、世界大战、时代精神 (Zeitgeist) |
| | $F_{1.5}$ | 文学流派与美学纲领 (Literary Movement) | 古典主义、浪漫主义、现实主义、自然主义、现代主义、魔幻现实主义等 |
| | $F_{1.6}$ | 赞助与出版生态 (Patronage & Publication System) | 书商契约、皇家/私人赞助、报刊连载、审查制度 (Censorship) |
| | $F_{1.7}$ | 创作者精神与心理动力 (Psychological Profile) | 创伤经验、抑郁质/多血质、身体病理（如肺结核）、精神原动力 |
| **$D_2$: 文本载体与形式结构域**<br>*(Textual Form & Linguistic Artifact)* | $F_{2.1}$ | 书目抽象层级 (FRBR/LRM Abstract Hierarchy) | Work(作品概念) -> Expression(语种形态) -> Manifestation(版本载体) -> Item(实体副本) |
| | $F_{2.2}$ | 文本构型与微观构件 (Textual Morphology) | 卷、章、回、节、序跋、题记、正文段落、批注、尾注 |
| | $F_{2.3}$ | 文学体裁与亚体裁谱系 (Genre Taxonomy) | 史诗、书信体小说、成长小说、心理现实主义、游记、十四行诗等 |
| | $F_{2.4}$ | 语体风格与修辞计量 (Stylistics & Rhetoric) | 词汇丰富度、隐喻系统、句法复杂度、讽刺/戏仿、方言/双关语 |
| | $F_{2.5}$ | 媒介形态与版本源流 (Textual Transmission) | 原始手稿 (Stemma)、手稿修正、初版连载、作者修订版、权威校勘本 |
| | $F_{2.6}$ | 语言形式与平行对齐 (Linguistic Alignment) | 源语言 vs 目标语言、跨语种段落对齐、分词与句对映射 |
| | $F_{2.7}$ | 伴随文本与副文本 (Paratext - Genette) | 封面图像、版式排版、序言、插图、腰封、书评引言、CIP数据 |
| **$D_3$: 叙事世界与虚拟宇宙域**<br>*(Narrative Universe & Storyworld)* | $F_{3.1}$ | 人物原型与本体特征 (Character Profile) | 主角、反派、副角色、社会身份、性格特质、象征意义 |
| | $F_{3.2}$ | 动态角色关系网 (Dynamic Relationship Network) | 亲属、情爱、敌对、盟友、主仆、权力从属（带时空与状态演进） |
| | $F_{3.3}$ | 空间设定与拓扑地理 (Spatial Topology) | 真实物理地名、虚构地理、空间移动轨迹、象征空间（沙龙/旷野/阁楼） |
| | $F_{3.4}$ | 叙事时间与时间构型 (Temporal Configuration - Genette) | 故事时间 (Story Time) vs 话语时间 (Discourse Time)、倒叙、预叙、停顿 |
| | $F_{3.5}$ | 事件流与情节因果链 (Event Flow & Causality) | 触发事件、核心冲突、转折点 (Peripeteia)、高潮、解围 (Denouement) |
| | $F_{3.6}$ | 叙述学维度与视角透视 (Narratological Perspective) | 零聚焦 (全知视角)、内聚焦 (限知视角)、第一人称不可靠叙述者、意识流 |
| | $F_{3.7}$ | 核心母题与戏剧冲突 (Motifs & Tropes) | 俄狄浦斯冲突、浮士德式交易、寻父旅程、复仇循环、36种戏剧冲突 |
| **$D_4$: 思想接受与互文流变域**<br>*(Reception, Ideology & Intertextuality)* | $F_{4.1}$ | 哲学内核与核心命题 (Philosophical Themes) | 存在主义焦虑、荒谬感、道德救赎、自由意志、阶级异化、神义论 |
| | $F_{4.2}$ | 伦理困境与价值冲突 (Ethical Dilemmas) | 功利与正义、激情与责任、个体与极权、伦理背叛与忏悔 |
| | $F_{4.3}$ | 意象系统与象征象征网 (Symbolism & Tropology) | 核心意象（绿灯/白鲸/复活节/镜子）、象征语义场、多义性 |
| | $F_{4.4}$ | 互文性与典故渊源 (Intertextuality & Allusions) | 圣经神话互文、荷马史诗戏仿、莎翁剧作引用、跨作品重写 |
| | $F_{4.5}$ | 跨媒介改编与衍生 (Transmedia Adaptation) | 影视改编、戏剧舞台剧、歌剧、漫画、同人再创作、音乐衍生 |
| | $F_{4.6}$ | 文学批评与经典化历程 (Criticism & Canonization) | 新批评、精神分析、女性主义、马克思主义批评、各历史时期经典化评分 |
| | $F_{4.7}$ | 翻译变异与跨文化传播 (Translation Variations) | 归化 vs 异化、文化过滤、误译、译本影响史（如朱生豪译莎士比亚） |

---

## 二、 4 大宏观领域与 28 范畴细化定义

### 领域 1：文学生产与创作者域 ($D_1$)
* **$F_{1.1}$ 创作者身份与谱系**
  * 类：`Author`, `Translator`, `Editor`, `Illustrator`
  * 属性：`birthName`, `penName`, `birthDate`, `deathDate`, `nationality`, `ethnicity`, `nativeLanguage`
* **$F_{1.2}$ 创作生命期与编年**
  * 类：`CreativePeriod`, `LifeEvent` (如 `ExileEvent`, `ImprisonmentEvent`, `MarriageEvent`)
  * 关系：`hasCreativePhase`, `occurredDuring`, `triggeredTurningPoint`
* **$F_{1.3}$ 思想渊源与师承网**
  * 关系：`influencedBy` (受其思想启发), `mentorOf` (指导), `dialoguesWith` (思想论辩), `belongsToLiteraryCircle` (所属文人社群)
* **$F_{1.4}$ 时代背景与历史场域**
  * 类：`HistoricalEra`, `SocioPoliticalMovement`, `WarEvent`, `EconomicSystem`
  * 关系：`witnessedHistory`, `reflectsHistoricalCondition`, `contemporaryWith`
* **$F_{1.5}$ 文学流派与美学纲领**
  * 类：`LiteraryMovement`, `Manifesto`
  * 关系：`pioneeredMovement`, `subscribesToManifesto`, `advocatesAestheticPrinciple`
* **$F_{1.6}$ 赞助与出版生态**
  * 类：`Publisher`, `Periodical`, `CensorshipRecord`, `Patron`
  * 属性：`censorshipReason`, `serialPublicationOutlet`, `patronageType`
* **$F_{1.7}$ 创作者精神与心理动力**
  * 类：`PsychologicalComplex`, `TraumaExperience`, `Pathology`
  * 关系：`manifestsComplex` (如俄狄浦斯情结、自卑补偿), `sublimatesTrauma` (创伤升华)

---

### 领域 2：文本载体与形式结构域 ($D_2$)
* **$F_{2.1}$ 书目抽象层级 (IFLA LRM / FRBR)**
  * 四大核心基类：
    * `LRM_Work`: 抽象精神构想（如《红与黑》抽象作品概念）
    * `LRM_Expression`: 具体语言或符号体现（如《红与黑》法文原版、罗玉君中译版）
    * `LRM_Manifestation`: 物理/数字出版物（如 2019年双语译林精装版，带ISBN）
    * `LRM_Item`: 读者所持有的特定单个副本
* **$F_{2.2}$ 文本构型与微观构件**
  * 类：`Volume`, `Chapter`, `Section`, `Paragraph`, `Sentence`, `Epigraph`, `Preface`, `Footnote`
  * 关系：`hasPart`, `precedes`, `follows`, `anchorsAnnotation`
* **$F_{2.3}$ 文学体裁与亚体裁谱系**
  * 类：`Genre`, `SubGenre`
  * 实例：`Epic`, `Tragedy`, `EpistolaryNovel`, `Bildungsroman` (成长小说), `StreamOfConsciousness`
* **$F_{2.4}$ 语体风格与修辞计量**
  * 类：`RhetoricalFigure` (Metaphor, Irony, Allegory), `StylisticMetric` (Type-Token Ratio, Mean Sentence Length)
  * 属性：`lexicalRichness`, `toneQuality` (Tragic, Sarcastic, Sublime)
* **$F_{2.5}$ 媒介形态与版本源流**
  * 类：`Manuscript`, `FirstEdition`, `RevisedEdition`, `CriticalEdition`
  * 关系：`derivedFromManuscript`, `revisedByAuthor`, `stemmaPrecedence`
* **$F_{2.6}$ 语言形式与平行对齐**
  * 类：`BilingualAlignment`, `AlignedSegment`
  * 属性：`sourceLang`, `targetLang`, `alignmentConfidence`, `segmentIndex`
* **$F_{2.7}$ 伴随文本与副文本 (Paratext)**
  * 类：`BookCover`, `Blurb`, `PublisherNote`, `Illustration`
  * 属性：`illustrator`, `blurbAuthor`, `coverTypography`

---

### 领域 3：叙事世界与虚拟宇宙域 ($D_3$)
* **$F_{3.1}$ 人物原型与本体特征**
  * 类：`Character`, `Archetype` (Hero, Shadow, Mentor, Trickster)
  * 属性：`socialClass`, `moralStance`, `psychologicalTraits`, `fateOutcome` (Martyrdom, Redemption, Madness)
* **$F_{3.2}$ 动态角色关系网 (Reified Relationship)**
  * 类：`CharacterRelationEvent` (动态关系实体，包含时态与强度)
  * 关系：`sourceChar`, `targetChar`, `relationType` (Lover, Rival, Master-Servant, Kinsman), `validDuringChapter`
* **$F_{3.3}$ 空间设定与拓扑地理**
  * 类：`StoryLocation`, `GeoMapping`
  * 属性：`isFictional`, `latitude`, `longitude`, `spatialSymbolism` (如“高处象征纯洁，地下象征罪恶”)
* **$F_{3.4}$ 叙事时间与时间构型**
  * 类：`NarrativeTimeSpan`
  * 属性：`storyDuration`, `discoursePace` (Summary, Scene, Ellipsis, Pause), `chronologyType` (Linear, Analepsis, Prolepsis)
* **$F_{3.5}$ 事件流与情节因果链**
  * 类：`NarrativeEvent`, `Conflict`
  * 属性：`causesEvent`, `resolvesConflict`, `peripeteiaType` (转折点类型), `climacticIntensity`
* **$F_{3.6}$ 叙述学维度与视角透视**
  * 类：`Narrator`, `Focalization`
  * 实例：`ZeroFocalization` (全知), `InternalFocalization` (限知), `UnreliableNarrator` (不可靠叙述)
* **$F_{3.7}$ 核心母题与戏剧冲突**
  * 类：`Motif`, `DramaticConflict`
  * 实例：`FaustianBargain`, `OedipalStruggle`, `QuestForFather`, `RevengeCycle`

---

### 领域 4：思想接受与互文流变域 ($D_4$)
* **$F_{4.1}$ 哲学内核与核心命题**
  * 类：`PhilosophicalConcept`
  * 实例：`ExistentialAbsurdity` (存在荒谬), `WillToPower` (权力意志), `Estrangement` (异化), `Salvation` (救赎)
* **$F_{4.2}$ 伦理困境与价值冲突**
  * 类：`EthicalDilemma`
  * 属性：`utilitarianVsDeontological`, `dutyVsDesire`, `collectiveVsIndividual`
* **$F_{4.3}$ 意象系统与象征网**
  * 类：`LiterarySymbol`
  * 关系：`symbolizesConcept`, `recurrentInChapters`, `semanticPolarity`
* **$F_{4.4}$ 互文性与典故渊源**
  * 类：`IntertextualReference`
  * 关系：`alludesTo` (典故引用), `parodies` (戏仿), `subverts` (颠覆解构), `rewrites` (现代重写)
* **$F_{4.5}$ 跨媒介改编与衍生**
  * 类：`Adaptation`, `Film`, `TheatrePlay`, `Opera`
  * 属性：`adaptationFidelity` (原著忠实度), `mediumType`, `director`, `releaseYear`
* **$F_{4.6}$ 文学批评与经典化历程**
  * 类：`CriticismEssay`, `CriticalSchool` (Psychoanalytic, Marxist, Deconstructive, Feminist)
  * 关系：`criticizedFromPerspective`, `awardedPrize`, `canonRank`
* **$F_{4.7}$ 翻译变异与跨文化传播**
  * 类：`TranslationStudy`, `CulturalShift`
  * 属性：`translationStrategy` (Domestication/Foreignization), `lostInTranslation`, `gainedInTranslation`

---

## 三、 形式化公理（Axioms）与推理规则（Inference Rules）

在 OWL DL 中，名著本体支持高级文学推理：
1. **跨代互文可传递性**：
   $$\forall x, y, z: \text{alludesTo}(x, y) \land \text{alludesTo}(y, z) \implies \text{indirectlyAlludesTo}(x, z)$$
2. **原型继承公理**：
   $$\forall c \in \text{Character}: \exists a (\text{instantiatesArchetype}(c, a) \implies \text{inheritsMotif}(c, a.\text{associatedMotif}))$$
3. **双语平行对齐对称性**：
   $$\forall s_1, s_2: \text{alignedWith}(s_1, s_2) \iff \text{alignedWith}(s_2, s_1)$$
4. **反向必然性（版本约束）**：
   $$\text{LRM\_Expression} \sqsubseteq \exists \text{isExpressionOf}.\text{LRM\_Work}$$

---

## 四、 存储与持久化规范

* **文档位置**：`ontology/world_classics_ontology_spec.md`
* **TTL 代码**：`ontology/world_classics_ontology.ttl`
* **数据目录**：`data/catalog.json`（已解析 108 册名著书目），`data/extracted/`（已结构化分出中文、英文与章节正文）。
