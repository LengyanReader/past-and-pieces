# D08.1 · Research Data Schema & Data Dictionary · 数据模式与数据字典

> **版本:** v0.1(草案,2026-12-27)· **依据:** 对话 [13](D08 五库、ID 体系、字段种子、证据链、核实状态、三项重要设计)· 实施纪律见 `AGENTS.md` §Project context 与 `.harness/gates.md`。
> 本目录是 D08.1 的第一轮产出:ER 结构、字段字典、词表、登记模板。PostgreSQL DDL 留待**阶段 E**(数据库 MVP)按本字典生成——先定标准,后建库(对话 [13] 十二)。

## 文件

| 文件 | 内容 |
|---|---|
| `01-er-model.md` | ER 模型:10 类实体 + 统一 ID 体系 + 关系方向 + 证据链模型 + 数据流 |
| `02-data-dictionary.md` | 数据字典:每表字段、类型、约束、词表(状态/类型/角色/证据等级) |
| `03-entry-templates.md` | 采集登记模板(YAML):每类实体的最小登记字段,配合采集流程使用 |

## 设计原则(来自对话 [13],不可违反)

1. **统一 ID**:实体 ID 前缀 SRC-/OBJ-/COL-/PER-/INS-/PLC-/EVT-/QST-/CLM-/PRJ- + 6 位序号;ID 永不变,名称可变。
2. **多语言名称**:每个实体支持多个名称及来源;不只有单一 name 字段(NAM 表);保留原文,不只存译文。
3. **证据链**:每条结论可追溯到 具体来源 → 来源中的具体位置(引文/页码/URL 片段)→ 该位置实际支持什么 → 独立来源与相反证据 → 结论程度。
4. **事实与解释分离**:Historical Fact / Scholarly Interpretation / Heritage Assessment / Legal Claim / Normative Recommendation 分列字段,不混存。
5. **时间不确定性**:earliest_possible_date / latest_possible_date / date_precision / date_expression_original / date_source_id;模糊日期不得伪装成精确日期。
6. **集合证据 ≠ 单件证据**:「一批标本」的证据不得自动分配到集合中每个对象;集合级与单件级证据分列。
7. **核实状态机**:Discovered → Extracted → Verified / Partially Verified / Disputed / Unverified / Rejected;外加证据数量、来源独立性、反向证据、核查人、核查日期。
8. **权利与数字保存**:版权持有人、使用许可、下载/展示/AI 训练权限、原始文件保存位置、文件校验值、最后核查时间。
9. **本体即契约(M4.11)**:抽取前先声明实体类型、关系方向、允许值;无法按 schema 表达的内容记为缺陷,不悄悄保留。
10. **权威标识优先(M4.12)**:地点/人名优先复用 Getty TGN、GeoNames、VIAF/ORCID 等权威 ID;本地 ID 为最后手段并留痕。

## 与五库的对应

| 逻辑库 | 实体表 | 本目录 |
|---|---|---|
| DB01 | SRC 来源资料 | 02-data-dictionary.md §1 |
| DB02 | OBJ 遗产对象 · COL 收藏 | 同上 §2 |
| DB03 | PER 人物 · INS 机构 · PLC 地点 · NAM 名称 | 同上 §3 |
| DB04 | EVT 事件 · EVT_PARTICIPANT 参与 · REL 关系 | 同上 §4 |
| DB05 | QST 研究问题 · CLM 事实主张 · CLM_SUPPORT 证据支撑 | 同上 §5 |
| 知识图谱 | 由 EVT_PARTICIPANT / REL / CLM_SUPPORT 导出的边 | 01-er-model.md §知识图谱 |

## 版本与演化(M4.11 / schema-evolution)

- 每次变更递增版本号;模式变更 = 迁移(声明版本、重验受影响切片、记录每条断言提取时所用的模式版本)。
- 弃用以重定向代替删除,旧 ID 保持可解析。
- 变更提案先入 `.harness/decisions.md` 讨论,人类批准后生效。

### 迁移日志

| 版本 | 日期 | 变更(只增不删) | 批准 | 重验 |
|---|---|---|---|---|
| 0.1 | 2026-12-27 | 首建(ER、数据字典、登记模板) | — | — |
| 0.2 | 2026-12-28 | §1/§6 `access_status` 增加 `unknown` | agent(检索级来源需要) | `validate.py` 通过 |
| 0.3 | 2026-12-29 | §1 增 `schema_version` 行与权利三枚举默认值说明;§5 `independence` 三态、`claim`/`claim_support` 记 `schema_version`;§6 `event_type += designation`、增 `institution_type` 词表行(含 `company`);§7.7 弃用 ID 机制;库增 `schema_meta` 与来源权利字段;宗教类目码 `REL-*` → `RLG-*` | 用户(`decisions.md` #17) | `validate.py` 通过(0 硬失败);弃用 ID 的类目已转给规范 ID |
