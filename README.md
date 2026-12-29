# Past & Pieces — 往昔拾遗

> A research workspace for exploring cultural heritage, material culture, museum collections, historical archives, provenance and digital heritage.
> 一个用于探索和整理文化遗产、物质文化、博物馆收藏、历史档案、来源流转与数字遗产的研究工作库。
> A curious journey through objects, archives, people and places. / 一场关于物件、档案、人物与地点的持续探索。

## 项目定位 · What This Is

Past & Pieces 是 **Global Cultural Heritage Research Initiative(全球文化遗产研究与实践计划)** 的工作仓库——一个长期、跨学科的文化遗产研究与实践计划。中国—瑞典物质文化遗产交流是它的**第一个切入点,而不是边界**;乌普萨拉大学 Master's Programme in Cultural Heritage and Sustainability 是其中的**一个教育与实践阶段,而不是容量上限**。

- **研究主线:** 人、物、知识、技术、制度和环境如何在不同的社会之间发生联系,并在此过程中形成新的文化遗产及其价值。
- **两条基本约束:** ① 保证整体观;② 从中瑞交流入手。
- **项目全貌与规划:** 见 [docs/PROJECT_OVERVIEW.md](docs/PROJECT_OVERVIEW.md)(含三层架构、D01 总体框架、中瑞研究计划、D08 数据基础设施的完整梳理);原始依据见 [raw_ref/chatgpt-share-2026-12-27.md](raw_ref/chatgpt-share-2026-12-27.md)。

## 研究理念 · Research Principles

1. **历史真实性优先于宏大叙事** — 每个对象都必须有可追溯的证据;没有核实的内容必须明确标注。
2. **实物与实践优先于空泛理论** — 理论必须能帮助我们理解真实的文物、档案、保护问题与社会关系。
3. **开放性优先于预设结论** — 不预设某种技术一定有效、不预设统一的归属方案;让研究证据决定结论。

配套的六项研究原则(证据优先 · 跨学科 · 全球视野 · 实物与实践 · 技术审慎 · 长期可持续)与证据等级 E1–E5 见 [docs/PROJECT_OVERVIEW.md](docs/PROJECT_OVERVIEW.md) §3。

## 总体目标 · Goals

| 阶段 | 目标 |
|---|---|
| 近期 | 建立 D08 资料与数据库基础设施(DB01–DB05 + 知识图谱);完成中国—瑞典研究资料基础库第一期(D08.1 schema 先行) |
| 中期 | 完成中国—瑞典物质文化遗产图谱(Project 01,八个板块);以 Lagrelius 收藏、安特生收藏、瑞典东印度公司贸易三个案例检验整体研究方法;完成有真实一手材料的硕士论文(2027–2029) |
| 长期 | 发展为跨国文化遗产研究与实践网络;成果包括论文、数字档案、知识图谱、藏品研究、数字化工具与实际保护项目 |

## 使用说明 · How to Use This Repo

**目录蓝图**(依据对话规划 [19]):

```
past-and-pieces/
├── README.md                 # 本文件:定位、理念、目标、说明
├── docs/                     # 文档(项目概览等)
├── raw_ref/                  # 原始资料存档(对话转写、原始数据,只读)
├── research-framework/       # D01 总体研究框架、六大板块
├── data-infrastructure/      # D08 数据库设计、数据字典、证据管理规范
├── sources-archives/         # 资料来源目录、机构/档案馆目录
├── research-projects/        # 中瑞交流专题及其他研究项目
├── methods-tools/            # 数字人文、AI、数据分析工具
├── roadmap/                  # 阶段目标、进度、待解决问题
├── tasks/                    # PLAN.md / PROGRESS.md(计划与进度)
├── site/                     # 本地 HTML 阅读台(静态页面,见 site/README.md)
├── .harness/                 # harness 配置与溯源(gates、manifest、check 等)
└── AGENTS.md                 # agent 操作手册(能力、规则、门禁)
```

**本地阅读台(推荐入口):** `site/` 是由仓库内容自动生成的静态 HTML 站点(文档阅读页 + 资料与主张库搜索 + 交互式知识图谱)。
- 直接双击 `site/index.html`,或运行 `python site/serve.py`(自动构建并在浏览器打开 http://127.0.0.1:8765/index.html)。
- 更新后重建:先在 `data-infrastructure/database/` 依次运行 `python load.py`、`python export_graph.py`、`python validate.py`(硬门,须通过),再回仓库根运行 `python site/build.py`。说明见 [site/README.md](site/README.md)。

**工作约定:**

- **语言:** 中文和英文为主要使用语言;涉及其他语言(瑞典文、德文、法文等)时作为引用语言体现,保留原文。
- **测试环境:** conda 环境 `hy_py312`(Python 3.12)。
- **溯源纪律:** 每个事实主张标注来源 + 访问日期;未核实内容标 `unverified`;事实主张与解释、规范判断分列,不混在同一字段。
- **仓库双重身份:** 既是研究资料库,也是研究过程的记录系统——保存结论,也保存结论如何形成、依据是什么、哪些尚不确定、后来如何修正。
- **协作:** agent 工作遵循 [AGENTS.md](AGENTS.md) 与 `.harness/gates.md`;破坏性动作(删除、推送、发布)须用户明确同意。

## 当前状态 · Status(2026-12-29)

- ✅ 2026-12-27:仓库建立、项目概览、对话原文存档(含 [1]/[3],由 `raw_ref/chatt1.md` 恢复)、harness 落盘;D08.1 schema 与数据字典;第一批种子;D02 / D04 v0.1;验证轮 1–3
- ✅ 2026-12-27~28:机构目录 25 家;来源 33 条;SQLite 库 + 知识图谱导出;类目体系;文献综述;瑞典语回源手册;研究方向风险评估;本地双语阅读台 `site/`
- ✅ 2026-12-28:只读审计与数据层 v0.2(登记区信息全部入库,`validate.py` 硬门通过);16 个研究方向全部完成敏感性定级与准入
- ✅ 2026-12-29:schema v0.3 迁移(权利字段/版本/枚举/宗教类目改码)+ 重复 ID 弃用;**回源核验轮 1**(36 来源全量重取、52/53 条证据链带逐字引文且比对 0 失败,见 `sources-archives/registry/VERIFY-LOG.md`);风险与敏感性评估 v1.0 + 站点发布门(`site/build.py --publish`)
- ⏳ 进行中:第一批资料收集(对话 [13] 目标的约 15–50%,逐类见 `tasks/PLAN.md`);人工复核尚未记录(VERIFY-LOG 12 项处置与 RISK-ASSESSMENT v1.0 待审阅);工作尚有未提交部分(`git status`,用户决定暂缓)
- ⚠️ 已知缺口(以 `data-infrastructure/database/validate.py` 的软警告为权威清单):证据链定位 span 0/53;反向证据检索 1/42;权威 ID 机构 0/25、地点 0/8;来源许可 35/36 unknown;多语言名称表为空;主张全部未挂类目
- 🔒 对外发布状态:**未达发布门**(`docs/RISK-ASSESSMENT.md` §12:许可未查明 + 人工检查未做);站点与仓库仅限本机使用
