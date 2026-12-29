# Past & Pieces — 往昔拾遗 · 项目概览 / Project Overview

> **依据 · Source of record:** [`raw_ref/chatgpt-share-2026-12-27.md`](../raw_ref/chatgpt-share-2026-12-27.md)(对话全文转写,消息编号 `[n]`)。
> 本文所有关于项目由来与规划的陈述,均以该对话原文为准;凡原文缺失或未经独立核实之处,一律如实标注。
> **版本:** v1.1 · 2026-12-28 · 语言约定:中文/英文为主,其他语言(瑞典文、德文、法文等)仅作引用语言。

## English Executive Summary

**Past & Pieces — 往昔拾遗** is a long-running research workspace (`github.com/LengyanReader/past-and-pieces`) born from a ChatGPT conversation of 2026-12-27 titled *China–Sweden Material Cultural Heritage Exchange* (中瑞物质文化遗产交流). The repository houses the **Global Cultural Heritage Research Initiative** — a multi-year, cross-disciplinary research-and-practice programme. China–Sweden exchange is its *first entry point, not its boundary*; the Uppsala University Master's Programme in Cultural Heritage and Sustainability is one *stage* of the programme, not its container. The programme is organised as: a three-level architecture (global initiative → research programmes → educational stage), the master framework document **D01** (six programmes P01–P06, six research principles), the **China–Sweden Material Heritage Atlas** (Project 01, eight thematic blocks, three priority cases), and **D08**, a data infrastructure of five interconnected databases (DB01 sources & literature, DB02 heritage objects & collections, DB03 people/institutions/places, DB04 events/relationships/provenance, DB05 research questions & evidence) plus a cross-database knowledge graph, with a unified ID system, an evidence-chain discipline, and a stage-A–F build plan. The repo is both a research-material store and a record system of the research process itself. Two assistant replies in the source conversation ([1], [3]) had failed to load in the shared page; both were recovered on 2026-12-27 from the user's original transcript (`raw_ref/chatt1.md`). Research directions are screened for sensitivity before they may be proposed (16 directions classified on 2026-12-28).

---

## 1. 项目来历与命名 · Origin & Naming

| 项 | 内容 | 依据 |
|---|---|---|
| 起点 | 2026-12-27 的 ChatGPT 对话,标题「中瑞物质文化遗产交流」;首问:中瑞物质文化遗产交流、双方相关有价值文物 | [0] |
| 论文目标 | 用户计划从中建立**完备清单**,并以此为乌普萨拉大学 [Master's Programme in Cultural Heritage and Sustainability](https://www.uu.se/en/study/programme/masters-programme-cultural-heritage-and-sustainability) 的论文题材 | [2] |
| 定位升级 | 中瑞交流 = 「更宏大研究实践板块的起点」;硕士项目只是整体计划中的一环 | [4], [6] |
| 命名 | 候选 7 个(Heritage Trail / **Past & Pieces** / Artifact Atlas / CurioLab / Object Stories / Archive Garden / Relic Rabbit),用户选定第二个 | [14]–[16] |
| 名称含义 | Pieces = 历史物件、档案碎片、零散线索、尚未拼合的知识片段;从 pieces 出发建立联系、重新理解过去 | [17] |
| 英文简介 | A research workspace for exploring cultural heritage, material culture, museum collections, historical archives, provenance and digital heritage. | [15], [17] |
| 中文简介 | 一个用于探索和整理文化遗产、物质文化、博物馆收藏、历史档案、来源流转与数字遗产的研究工作库。 | [15] |

## 2. 三层架构 · Three-Level Architecture

正式确立(对话调整后):[7]

- **Level 1 · 总体层 — Global Cultural Heritage Research Initiative(全球文化遗产研究与实践计划)**:长期项目,范围不受国家、地区、学科或单一学位限制。
- **Level 2 · 研究板块 — Research Programmes**:多个可独立发展、彼此关联的板块,如中国—瑞典物质文化遗产交流、全球博物馆收藏与来源研究、数字文化遗产与 AI、科学技术与知识遗产、文化遗产保护与可持续发展、跨文化物质交流与全球历史。
- **Level 3 · 教育与实践阶段 — Uppsala Master's Programme in Cultural Heritage and Sustainability**:阶段性平台,承担学术基础、方法训练、实践经验、专业网络、初步研究成果五项任务 [7]。

**两条基本约束**(用户提出,全程生效):[10], [11]
1. **保证整体观** — 不把中瑞交流孤立为两国关系专题;同时考虑物、知识、技术、人物、机构、环境、社会、历史和未来。
2. **从中瑞交流入手** — 不先建脱离实际的宏大理论,以真实物品、收藏、考古、科学合作、贸易、档案和博物馆实践为入口。

> 中瑞交流是第一个观察窗口,而不是研究边界;硕士项目是其中一个教育与实践阶段,而不是研究计划的容量上限。[11]

## 3. 总体研究框架 D01 · Global Cultural Heritage Research Framework

D01 是整个长期计划的总纲(Framework Version 1.0 · Foundational Architecture,基础版,非定稿):[9]

- **核心定义:** 跨学科、跨地域、跨历史时期,探索文化遗产的形成、保存、流动、转化、传承及其未来发展;三个维度:认识与解释 / 保存与传承 / 转化与发展。[9] 1.1
- **六项研究原则:** 证据优先 · 跨学科 · 全球视野 · 实物与实践 · 技术审慎 · 长期可持续。[9] 1.2
- **六大研究板块 P01–P06:** [9] 第二部分

| 编号 | 板块(英文) | 板块(中文) |
|---|---|---|
| P01 | Material Culture and Global Heritage | 物质文化与全球文化遗产 |
| P02 | History of Science, Technology and Knowledge | 科学、技术与知识遗产 |
| P03 | Heritage Conservation and Sustainability | 文化遗产保护与可持续发展 |
| P04 | Digital Heritage, AI and Computational Research | 数字遗产、人工智能与计算研究 |
| P05 | Cultural Landscapes, Environment and Society | 文化景观、环境与社会 |
| P06 | Heritage, Society and Future | 遗产、社会与未来 |

- **交叉研究架构:** 对象(Object)— 问题(Questions)— 方法(Methods)— 实践(Outcomes)四要素。[9] 第三部分
- **研究尺度 S1–S6:** Object → Collection → Institution → Network → Comparative → Theoretical。[9] 第四部分
- **项目分级:** Core Projects / Focused Studies / Pilot Projects / Collaborative Projects;中瑞物质文化遗产图谱 = 大型 Core Project。[9] 第四部分
- **成果体系五类:** Academic / Documentary / Computational / Practical / Institutional。[9] 第六部分
- **证据等级 E1–E5:** [9] 7.2

| 等级 | 含义 |
|---|---|
| E1 | Primary Evidence — 原始档案、原始记录、实物、原始清单 |
| E2 | Scholarly Evidence — 经同行评审或专业机构核实的研究 |
| E3 | Institutional Evidence — 博物馆、大学、政府、遗产机构正式资料 |
| E4 | Secondary Reporting — 可靠媒体与一般二手资料 |
| E5 | Preliminary Leads — 尚未核实的线索、推测、待调查信息 |

- **研究状态标注:** 已核实 / 部分核实 / 存在争议 / 尚待核实 / 暂无足够证据。[9] 7.3
- **发展路线:** Foundation 基础建设 → Empirical Development 实证积累 → Research Expansion 研究扩展 → Doctoral Research 博士研究 → International Collaboration 国际合作 → Long-term Platform 长期平台。[9] 第八部分
- **D01 下一建设任务:** D01.1 研究哲学与理论基础(文化遗产的定义、价值判断、真实性与来源、保护的意义、AI 时代的遗产知识生产等根本问题)。[9] 第九部分

**三条总原则**(贯穿始终):[5] 第六部分
1. **历史真实性优先于宏大叙事** — 每个对象必须有可追溯证据,不为证明交流丰富而夸大联系。
2. **实物与实践优先于空泛理论** — 理论须能理解真实文物、档案、保护问题与社会关系。
3. **开放性优先于预设结论** — 不预设技术一定有效、不预设统一归属方案,让研究证据决定结论。

### 3.1 核心成果文件体系 D01–D07

对话确立的长期工作体系([5] 初版 D01–D05;[7] 重新定位并新增 D06、D07;[13] 增设 D08):

| 编号 | 成果(英文) | 定位 |
|---|---|---|
| D01 | Global Cultural Heritage Research Framework | 整个长期计划的战略与学术框架(总纲,§3) |
| D02 | China–Sweden Heritage Atlas | P01 等板块下的第一个大型实证专题(近期工作重点,§4) |
| D03 | Museums, Collections & Archives Directory | 横跨所有研究板块的机构资源库 |
| D04 | Research Questions & Thesis Opportunities | 论文及研究机会库;同时服务硕士、博士及独立研究(硕士论文选择的直接依据) |
| D05 | Digital Heritage Methods & Project Portfolio | 为各研究板块提供技术和实践支撑(连接未来博物馆 AI 与数字化) |
| D06 | Academic and Professional Development Roadmap | 硕士课程、技能训练、实习、导师网络、博士申请和职业发展的长期路线([7] 新增) |
| D07 | Research Projects Portfolio | 记录每个具体研究项目的目标、范围、证据、进展、成果和后续发展([7] 新增) |
| D08 | Global Cultural Heritage Research Data Infrastructure | 资料与数据库基础设施(第一项基础工程,§5;[13] 增设) |

## 4. 中瑞研究计划 · Project 01 — China–Sweden Material Heritage Atlas

中瑞物质文化遗产图谱是第一个大型实证专题(Core Project),第一阶段覆盖**八个板块**:[5] 第三部分

| # | 板块 | 优先级 |
|---|---|---|
| 01 | 瑞典收藏的中国文物 | 极高 |
| 02 | 中国境内的瑞典相关遗产 | 高 |
| 03 | 中瑞考古与科学合作 | 极高 |
| 04 | 中国外销商品与瑞典贸易 | 高 |
| 05 | 中国文化对瑞典建筑、设计的影响 | 高 |
| 06 | 中瑞博物馆收藏史及来源研究 | 极高 |
| 07 | 中瑞自然科学标本与科学遗产 | 极高 |
| 08 | 当代博物馆合作、数字化与保护 | 极高 |

**三个优先实证案例**(性质各不相同,共同检验整体研究方法):[11]

| 案例 | 主题 | 机构 | 核心时期 |
|---|---|---|---|
| 案例 A | Lagrelius 中国古生物收藏 | Uppsala University Museum of Evolution | 20 世纪初至今 |
| 案例 B | 安特生与中国考古收藏 | Museum of Far Eastern Antiquities | 20 世纪初至今 |
| 案例 C | 瑞典东印度公司与中国贸易 | Gothenburg University Library | 1731–1813 年 |

**八个研究维度:** 物质对象 · 人物与知识 · 技术与生产 · 制度与权力 · 环境与景观 · 收藏与保存 · 数字化与知识 · 社会与未来。[11]

**五个历史分期(待验证的工作框架):** 17–18 世纪早期接触与商业交流 → 19 世纪科学、艺术与知识交流 → 20 世纪初至中期考古、地质和科学收藏合作 → 20 世纪后期博物馆制度与文化交流 → 21 世纪数字化、共同研究与全球遗产治理。[11]

**重要方法论原则 — 不强求中瑞对称:** 研究实际发生的关系,不人为寻找一一配对的对称结构;也不把所有跨国收藏简单归为殖民掠夺,或反之否认权力差异,须逐案例考察。[11]

**五组长期核心问题:** 遗产如何形成 / 知识如何形成 / 价值如何改变 / 如何保存与管理 / 技术如何改变研究。[11]

> ✅ **核实进度(2026-12-27 更新):** 对话 [11] 引用的核心事实已完成**第一轮独立核实**——IUGS 官方登记页、乌普萨拉大学新闻(2026-11-03 / 2026-12-14)、世界文化博物馆系统(Världskulturmuseerna)官方页面、哥德堡大学图书馆数字档案平台、乌普萨拉大学硕士项目官方页均已访问并引证。Lagrelius 收藏规模(约 6,000 件)、1918–1923 年 800+ 箱运输、中国以外最大收藏、2026 年 IUGS 认定、4 枚北京人牙齿、安特生收藏约 55,000 件等主张已升级为 **Verified(E3 机构资料互证)**;逐条见 [sources-archives/registry/CLM.md](../sources-archives/registry/CLM.md)。后续核实轮(2026-12-27)已升级:IVPP 合作与三维扫描 Verified(E3,CLM-000012);翁文灏参与 Partially Verified(CLM-000011;来源为检索级,2026-12-28 复核调整);馆方档案内容 Partially Verified、「可预约访问」仍未核实(CLM-000013)。逐条状态以 `sources-archives/registry/CLM.md` 为准。**独立性提示(2026-12-28):** IUGS 登记页与乌普萨拉大学新闻共享同一批底层文献(Mateer & Lucas 1985 等),上文「机构资料互证」的独立性未经证实——机构自述类证据按 E3 使用,不视为独立第三方。

### 4.2 中瑞物质文化遗产清单与论文方向(对话 [1]/[3],2026-12-27 恢复)

> 原分享页缺失的两条回复已由用户提供的原始对话([`raw_ref/chatt1.md`](../raw_ref/chatt1.md))恢复。以下为其中要点;**清单项目的事实细节为对话中 ChatGPT 的表述,按 E5 待核实逐项处理**(登记见 CLM.md)。[1], [3]

**清单框架([3] 的 A–H 类):** A 中国文物及自然科学标本在瑞典的收藏(A01 远东文物博物馆考古收藏 · A02 Röhsska 工艺品收藏 · A03 Lagrelius 化石收藏 · A04 Sven Hedin 考察及民族志收藏 · A05 Osvald Sirén 中国摄影及研究档案)· B 中国制造、在瑞典使用或收藏的历史物品 · C 中国境内与瑞典考古学家/科学家有关的遗址和文物 · D 瑞典境内与中国贸易有关的物质文化遗产 · E 瑞典制造、进入中国的物质文化遗产 · F 中瑞博物馆与遗产机构合作 · G 建筑、园林和室内装饰 · H 非传统但值得纳入的遗产。

**瑞典端五大对象([1]):** ① 卓宁霍姆宫中国宫(Kina Slott,1753 年始建、1763 年重建,欧洲中国风 Chinoiserie 的实物见证)② 瑞典东印度公司与中国外销瓷(Gripsholm 餐具组等)③ 远东文物博物馆中国收藏 ④ Röhsska 设计博物馆中国工艺品收藏 ⑤ 乌普萨拉 Lagrelius 中国化石收藏。

**中国端三大对象([1]):** ① 河南仰韶遗址与仰韶文化 ② 北京周口店遗址与北京人化石 ③ 中国西北地区的考古与科学考察遗产。

**瑞典→中国方向([1] 四):** ① 瑞典钢铁、金属工业与中国近代工业化 ② 瑞典近代科学技术与中国科学机构的建立 ③ 瑞典建筑、设计和工业产品在中国的历史遗存 ④ 瑞典与中国的博物馆合作及现代遗产保护。

**六个硕士论文方向([3] 四,D04 种子):**

| # | 方向 | 拟定英文题目([3] 原文) |
|---|---|---|
| 1 | 安特生中国考古收藏的来源、数字化与跨国遗产管理 | 以安特生收藏为中心 |
| 2 | Lagrelius 化石收藏的可持续保护与数字遗产 | 以自然科学标本纳入跨国文化遗产治理为问题 |
| 3 | Röhsska 博物馆中国收藏的来源研究与博物馆伦理 | 以来源研究(Provenance)为核心 |
| 4 | 卓宁霍姆中国宫——中国物质文化在瑞典的再创造 | 以再创造/再诠释为中心 |
| 5 | 瑞典东印度公司与中国外销瓷——全球贸易与物质文化遗产 | 以贸易网络为中心 |
| 6 | 中瑞博物馆藏品数字化与 AI 辅助遗产保护 | 以数字化条件与效果为中心 |

**研究策略([3] 六):** Work Package 1 Heritage Inventory(遗产清单)→ WP2 Academic Research(学术研究)→ WP3 Digital Heritage(数字遗产)。**优先机构网络([3] 七):** 瑞典端 6 家(Östasiatiska museet / Museum of Evolution / Röhsska / 卓宁霍姆中国宫 / 哥德堡大学图书馆 / Etnografiska museet)+ 中国端 7 家(中国国家博物馆 / 国家图书馆 / 社科院考古所 / IVPP / 河南省文物考古研究院 / 仰韶文化博物馆 / 周口店遗址博物馆)——本仓库机构目录(INS 登记)即按此名单建立。**建议的下一步([3] 八):** ①《中瑞物质文化遗产总目录 V1.0》②《硕士论文候选题目与研究机会数据库》(对应 D02/D04)。

## 5. 数据基础设施 D08 · Global Cultural Heritage Research Data Infrastructure

第一项基础工程;第一期 = **China–Sweden Research Data Foundation(中国—瑞典研究资料基础库)**。不是简单文物清单,而是可积累、核查、关联、分析的研究资料系统。[13]

### 5.1 五个核心数据库 + 知识图谱 [13]

| 编号 | 名称(英文) | 名称(中文) | 内容 |
|---|---|---|---|
| DB01 | Sources & Literature | 文献、档案与来源数据库 | 论文、书籍、档案、历史照片、地图、网页、机构报告、原始记录 |
| DB02 | Heritage Objects & Collections | 遗产对象与收藏数据库 | 文物、化石、科学标本、历史仪器、建筑、园林、工艺品及其收藏 |
| DB03 | People, Institutions & Places | 人物、机构与地点数据库 | 研究人员、收藏家、考古学家、博物馆、大学、遗址、城市、历史地点 |
| DB04 | Events, Relationships & Provenance | 历史事件、关系与来源流转数据库 | 考察、发掘、贸易、运输、收藏、转让、研究、展览、修复、国际合作 |
| DB05 | Research Questions & Evidence | 研究问题、事实主张与证据数据库 | 待核实问题、历史事实、证据链、争议、研究结论、研究空白、后续任务 |
| — | Knowledge Graph | 跨数据库知识关联 | 连接人物、物品、地点、机构、事件、档案和研究结论 |

### 5.2 统一 ID 体系 [13] 4.1

SRC-(来源) · OBJ-(遗产对象) · COL-(收藏) · PER-(人物) · INS-(机构) · PLC-(地点) · EVT-(事件) · QST-(研究问题) · CLM-(事实主张) · PRJ-(研究项目)。名称可变,ID 不变;支持多语言名称关联同一实体(如 Johan Gunnar Andersson / 安特生 / Andersson, Johan Gunnar)。

### 5.3 资料来源体系 [13] 二

- **八大来源类别 S01–S08:** 官方机构资料 · 原始历史档案 · 学术文献 · 收藏目录 · 图像资料 · 数字资源 · 政策与规范 · 口述与实践资料。
- **来源优先级:** 原始材料 → 学术研究 → 机构资料 → 专业数据库和国际组织 → 其他二手资料(不作简单可靠性排名,须记录资料类型、形成背景与具体支持的事实)。
- **主题目录 CS01–CS08:** 中国文物在瑞典的收藏 · 中国自然科学标本在瑞典 · 中瑞考古合作 · 中瑞科学与技术交流 · 中瑞贸易与物质文化 · 中国文化在瑞典的历史呈现 · 瑞典相关物品在中国 · 中瑞博物馆与遗产合作。
- **第一批六个专题资料集:** CS02-A Lagrelius 收藏(第一优先)· CS01-A 安特生收藏(第一优先)· CS05-A 东印度公司贸易(第二优先)· CS01-B Röhsska 中国收藏(第二优先)· CS06-A 卓宁霍姆中国宫(第二优先)· CS01-C Osvald Sirén 研究档案(待核实范围)。

### 5.4 采集与核查流程 [13] 六

发现资料 → 登记来源 → 提取内容 → 提取事实主张 → 实体关联 → 交叉核实 → 研究评估 → 正式入库。
**核实状态:** Discovered / Extracted / Verified / Partially Verified / Disputed / Unverified / Rejected;另记录证据数量、来源独立性、原始材料可访问性、反向证据、核查人与日期。

### 5.5 技术架构建议 [13] 七

PostgreSQL 为核心(精确关系、时间、出处、档案编号、证据链);SQLAlchemy/Pydantic 建模;PyMuPDF/OCR;全文检索(PostgreSQL FTS);语义检索与知识图谱(Qdrant/pgvector、Neo4j)为**后期**选项;S3 兼容或本地对象存储;Django Admin 或轻量界面;PostGIS/GeoJSON 后期。**先关系库,后图谱/向量;知识图谱建立在整理好的数据之上。**

### 5.6 MVP 目标与阶段 [13] 八、九

- **第一批数据规模(建设目标,非已掌握事实):** 来源资料 100–150 条 · 人物 30–50 · 机构 15–25 · 地点 20–40 · 遗产对象/收藏 30–60 · 历史事件 30–50 · 事实主张 50–100 · 研究问题 30–50;围绕 Lagrelius、安特生、东印度公司三个案例。
- **第一阶段完成标准:** 每条来源可溯源;核心人物/机构唯一 ID;事件关联参与者、地点、资料;核心主张追溯到具体证据;不确定信息不自动填充为事实;可识别重复;同对象多语言名称;可检索;可导出、不被平台锁定。
- **阶段 A–F:** A 数据标准与架构(现在开始,1–2 周)→ B 机构与资源调查(2–4 周)→ C 第一批资料收集(3–6 周)→ D 数据清理与交叉核实(2–4 周)→ E 数据库 MVP 与检索(2–3 周)→ F 试运行与扩展(2–3 周);可部分并行。
- **三项必须提前的设计:** ① 历史事实与现代解释分离(Historical Fact / Scholarly Interpretation / Heritage Assessment / Legal Claim / Normative Recommendation 分字段);② 时间支持不确定性(earliest/latest/date_precision/original_expression/date_source_id);③ 资料权利与数字保存(版权持有人、使用许可、AI 训练权限、文件校验值、最后核查时间)。
- **第一期七项成果 D08.1–D08.7:** 来源目录 · 机构与档案目录 · 中瑞专题结构化数据 · 遗产对象与收藏目录 · 人物、事件与来源流转目录 · 证据与待解决问题 · 数据库 MVP。
- **下一明确步骤:** D08.1 — Research Data Schema & Data Dictionary(ER 结构、字段与约束、多语言名称机制、不确定日期机制、证据链机制、统一 ID 与导入规范、第一批中瑞数据标准化模板)。

## 6. 与乌普萨拉硕士项目的衔接 · Academic Path

| 阶段 | 内容 |
|---|---|
| 2027–2029 · Master's | UU Cultural Heritage and Sustainability:建立中瑞遗产数据库;研究一个具体博物馆收藏/遗产案例;争取博物馆实习或合作;完成有真实一手材料的硕士论文 |
| 2029 onwards · PhD | 不限瑞典;重点方向:Digital Cultural Heritage、AI and Computational Heritage、Museum Studies、Heritage Conservation、History of Science and Technology、Sustainability and Heritage Governance |
| Long-term | 跨国文化遗产研究与实践网络;成果不止论文,还包括数字档案、知识图谱、藏品研究、数字化工具和实际保护项目 |

**硕士论文选题标准**(不止看题目是否有趣):学术价值 · 一手材料可获得性 · 导师能力 · 实习与机构合作可能 · 所需时间 · 能否自然延伸为博士研究 · 能否留下可继续使用的成果。[5], [9]
**硕士论文定位:** 不需要代表整个研究计划,只需成为一个质量足够高、可以继续发展的研究节点。[7]

## 7. 仓库建设计划 · Repository Build Plan

按对话 [19] 的建议顺序(即本仓库的目录蓝图):

| 目录/文件 | 内容 |
|---|---|
| `README.md` | 项目定位、研究理念、总体目标、使用说明 |
| Research Framework | 六大研究板块及总体研究框架(D01 系列) |
| Data Infrastructure | 数据库设计、数据字典、实体关系和证据管理规范(D08 系列) |
| Sources & Archives | 资料来源目录、机构档案馆目录和文献目录(DB01/DB03 素材) |
| Research Projects | 中瑞交流专题及其他后续研究项目(D02 系列) |
| Methods & Tools | 数字人文、AI、数据分析和文化遗产研究工具 |
| Roadmap | 阶段目标、进度、待解决问题和未来方向 |

**重要原则:** 仓库既是研究资料库,也是研究过程的记录系统——不仅保存结论,还保存结论如何形成、依据是什么、哪些地方尚未确定、后来如何修正。[19]

## 8. 当前状态与已知缺口 · Current Status & Known Gaps

**当前仓库状态(2026-12-28 更新):**
- Git 仓库已建立,remote: `github.com/LengyanReader/past-and-pieces`,首个提交为 Initial commit。
- 原有内容仅单行 README;本会话新增:本概览文档、`raw_ref/` 对话存档、扩写版 README、harness(`AGENTS.md` + `tasks/` + `.harness/`)。
- 第二轮新增(用户指令「先保证信息完整准确 → schema → 收集中瑞数据」):D01–D07 文件体系补入 §3.1;核心事实第一轮独立核实(E3,登记于 `sources-archives/registry/`);**D08.1 数据 schema 与字典**(`data-infrastructure/schema/`:ER 模型、数据字典、登记模板);中瑞数据收集第一批种子(8 条来源、13 条主张、9 机构、11 人物、6 地点)。
- 第三轮新增(2026-12-27 深夜至 12-28):验证轮 1–3;D02 / D04 v0.1;选课计划;类目体系;SQLite 库与图谱导出;文献综述;本地双语阅读台;瑞典语回源手册;风险评估。
- 第四轮新增(2026-12-28,用户指令「保证信息完备 / 研究方向不触碰敏感话题 / 开放审视」):只读审计;数据层 v0.2——登记区信息全部入库,新增硬门 `data-infrastructure/database/validate.py`;**16 个研究方向的敏感性定级与准入规则**(`docs/THESIS-DIRECTIONS.md` §0)。现状数字以 `validate.py` 输出与 `tasks/PLAN.md` 为准,本节不再逐一维护。

**已知缺口:**

| 缺口 | 状态 | 恢复途径 |
|---|---|---|
| 对话回复 [1](中瑞文物清单,41s) | ✅ **已恢复**(用户提供原始对话 chatt1.md,第 2–676 行;要点见 §4.2) | — |
| 对话回复 [3](完备清单 + 论文选题方向,50s) | ✅ **已恢复**(同上,第 678–1691 行;六个论文方向见 §4.2) | — |
| 翁文灏参与中瑞合作 | ✅ **已核实**(E2 学术文献:与丁文江共同主持地质调查所、新生代研究室谈判、与赫定谈判西北考查团;见 CLM-000011) | 1918–1923 化石协议原文仍待寻 |
| UU 与 IVPP 合作、三维扫描、联合培养博士生、保护基础设施挑战 | ✅ **全部已核实**(E3:UU 新闻 2024-10-31 英/瑞典文版;CLM-000012/000028) | 20,000 vs 6,000 件口径差异待查 |
| 远东文物博物馆档案 | ✅ **已核实档案内容**(E2:87 箱档案含分配收藏谈判文件,CLM-000013/000017) | 「可预约访问」仍待直接问询馆方 |
| [1]/[3] 清单项目的事实细节 | ✅ **大部分已核实**(中国宫 1753/1763、Gripsholm、Röhsska、Hedin、Sirén、东印度公司年代、翁文灏、IVPP 合作——见 CLM.md 验证轮 1/2) | 仅剩:瑞典钢铁与中国工业化(E 类)、部分规模数字与协议原文 |
| 中瑞资料收集(阶段 B/C 全量) | 第一批种子已建,距对话目标(来源 100–150 等)尚远 | 后续会话按阶段推进 |

## 9. 工作约定 · Working Conventions

- **语言:** 中文和英文为主要使用语言;涉及其他语言(瑞典文、德文、法文等)时作为引用语言体现,保留原文,不只用翻译。
- **测试环境:** conda 环境 `hy_py312`(Python 3.12.13)。
- **溯源纪律:** 每条事实主张标注来源 + 访问日期;未核实标 `unverified`;不把研究线索写成历史事实。[5], [9]
- **harness 常驻参考:** harness_factory(能力路由、需求精化 R0–R5、M0 十条不变式),直到用户明确说停止。
- **版本管理:** 仓库同时记录研究过程;结论修正以追加方式留痕。

## 10. 双语术语表 · Bilingual Glossary

| 中文 | English |
|---|---|
| 往昔拾遗 | Past & Pieces |
| 全球文化遗产研究与实践计划 | Global Cultural Heritage Research Initiative |
| 中国—瑞典物质文化遗产图谱 | China–Sweden Material Heritage Atlas |
| 中瑞研究资料基础库 | China–Sweden Research Data Foundation |
| 物质文化 | Material Culture |
| 来源研究 / 来源流转 | Provenance Research / Provenance |
| 知识图谱 | Knowledge Graph |
| 数字人文 | Digital Humanities |
| 文化遗产保护与可持续发展 | Heritage Conservation and Sustainability |
| 文献、档案与来源数据库 | Sources & Literature (DB01) |
| 遗产对象与收藏数据库 | Heritage Objects & Collections (DB02) |
| 人物、机构与地点数据库 | People, Institutions & Places (DB03) |
| 历史事件、关系与来源流转数据库 | Events, Relationships & Provenance (DB04) |
| 研究问题、事实主张与证据数据库 | Research Questions & Evidence (DB05) |
| 证据链 | Evidence Chain |
| 一手资料 / 原始档案 | Primary Sources / Original Archives |
| 东印度公司(瑞典) | Swedish East India Company |
| 远东文物博物馆 | Museum of Far Eastern Antiquities (Östasiatiska museet) |
| 乌普萨拉大学进化博物馆 | Uppsala University Museum of Evolution |
| 卓宁霍姆中国宫 | Chinese Pavilion at Drottningholm (Kina slott) |

## 附录 · 对话消息索引 / Message Index

| 消息 | 摘要 |
|---|---|
| [0] | 用户首问:中瑞物质文化遗产交流与双方相关文物 |
| [1] | ChatGPT 首答:中瑞物质文化遗产清单(五大瑞典端对象、三大中国端对象、瑞典→中国四类、专题 A–E)——**已恢复**(chatt1.md 2–676 行) |
| [2] | 用户:建完备清单,作 UU 硕士论文题材(附项目链接) |
| [3] | ChatGPT:China–Sweden Material Heritage Atlas(清单框架 A–H、六个论文方向、3 个 Work Package、机构网络、推进顺序)——**已恢复**(chatt1.md 678–1691 行) |
| [4] | 用户:中瑞交流作为宏大研究实践板块的起点 |
| [5] | ChatGPT:总体框架、五大领域、三尺度、Project 01 八板块、D01–D05、三条原则、学术路径 |
| [6] | 用户:硕士项目只是整体计划的一环 |
| [7] | ChatGPT:三层架构、六板块 P01–P06、D06/D07、硕士五项任务、六阶段路径 |
| [8] | 用户:请开始 |
| [9] | ChatGPT:D01 v1.0 全文(定位、六原则、六板块、尺度 S1–S6、成果体系、E1–E5、路线) |
| [10] | 用户:两条约束——保证整体观、从中瑞交流入手 |
| [11] | ChatGPT:D01.1 方法论、三案例、八维度、五分期、资料入口、五组核心问题 |
| [12] | 用户:第一步补齐资料、建数据库,请规划 |
| [13] | ChatGPT:D08 全文(五库、ID 体系、S01–S08、CS01–CS08、六专题、流程、技术栈、MVP、阶段 A–F、D08.1–D08.7) |
| [14] | 用户:请为 GitHub 仓库起名(有趣、不太宏大、中英) |
| [15] | ChatGPT:七个候选名 + 排序,首推 Heritage Trail |
| [16] | 用户:喜欢第二个(Past & Pieces) |
| [17] | ChatGPT:定名 Past & Pieces — 往昔拾遗,规划仓库建设 |
| [18] | 用户:仓库已经建立好了 |
| [19] | ChatGPT:仓库基础结构建设顺序(README、框架、数据、来源、项目、方法、路线图) |
| [20]–[26] | 网络中断 / ChatGPT 服务问题 / 会话结束(系统消息) |
