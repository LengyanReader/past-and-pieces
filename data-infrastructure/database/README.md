# Past & Pieces · 数据库与知识图谱(实现层)

> **版本:** v0.3 · 2026-12-29(v0.2 · 2026-12-28;v0.1 · 2026-12-27)· **依赖:** Python 3.12(`hy_py312`,仅标准库 sqlite3 + PyYAML)
> **原则(M2.12/M0.5):** 登记区 Markdown(`sources-archives/registry/`)与 `seed.yaml` 是**单一事实源**;
> `heritage.db` 与 `graph/` 是**可重建的派生层**——更新事实源后重跑 `load.py`,永不手改库文件。

## 文件

| 文件 | 作用 |
|---|---|
| `schema.sql` | SQLite DDL(DB01–DB05 全表 + 多语言名称 + 类目挂接 + FTS 全文索引 + 视图 + `schema_meta` 模式版本表);头部含迁移记录 0.1–0.3 |
| `seed.yaml` | 机器种子:收藏 ×6、对象 ×5、事件 ×10(含参与关系)、关系 ×16(含 2 条 alias_of)、类目挂接;另含 `claim_meta`(主张范围分类)与 `registry_meta`(核查记录) |
| `load.py` | 重建库:registry Markdown + seed.yaml → heritage.db(幂等,删除重建)。v0.2:登记区的字段、证据链引文、机构/人物/地点各列与类目全部读入 |
| `validate.py` | **硬门**:对账 `../schema/02-data-dictionary.md`——必填、枚举、外键、已核实主张的证据链、登记区↔库覆盖、研究方向敏感性准入;不过即非零退出。软警告 = 尚未做到的事的清单 |
| `query.py` | 检索 CLI(见下) |
| `export_graph.py` | 知识图谱导出:`../graph/{nodes,edges}.json` + `graph.mmd`(Mermaid) |
| `heritage.db` | 生成的库(派生,可随时重建) |

## 架构

```
registry/*.md (人类界面,SSOT)  ─┐
seed.yaml      (机器种子,SSOT)  ─┼─▶ load.py ─▶ heritage.db (SQLite)
                                 │                 │
                                 │                 ├─▶ query.py  (检索)
                                 │                 └─▶ export_graph.py ─▶ graph/ (知识图谱)
                                 └─ 类目树: data-infrastructure/taxonomy.md
```

- **类目挂接:** 每个实体经 `classification` 表挂到类目树(五层:BLK / CS / CLS / REL / PRG·PERIOD·DIM·THS),检索按类目组织(见 `../taxonomy.md`)。
- **知识图谱:** 边由三部分组成——`relation`(非事件关系,如 located_at/member_of/part_of)、`event_participant`(事件参与,如 agent/subject/recipient/place)、`claim_support`(主张→来源的证据链,如 supports/contradicts)。CIDOC-CRM 风格的「事件中心」建模(对话 [13] DB04 设计)。
- **证据链:** 每条主张经 `claim_support` 指向来源(quote/span/direction)——「检索即溯源」。

## 检索用法(query.py)

```bash
cd data-infrastructure/database
python query.py stats                          # 库概况 + 主张状态分布
python query.py entity COL-000001              # 实体详情:类目 + 关系 + 事件 + 证据
python query.py claims --status Verified       # 已核实主张(状态: Verified/Partially_Verified/Unverified/Extracted/Disputed)
python query.py claims --level E3              # 按证据等级 E1–E5
python query.py sources --q 乌普萨拉           # 按关键词筛来源
python query.py search 火柴                    # 全文检索(主张/来源/实体;FTS + LIKE 兜底,中英文均可)
python query.py class CS02                     # 类目下的全部实体(如 CS02 / BLK-07 / RLG-DAO-01)
python query.py qst                            # 研究问题清单
python validate.py                            # 硬门(入库/改登记区后必跑);--json 供脚本调用
```

## 更新契约(随时更新的操作)

1. **新增/修改事实** → 改 `sources-archives/registry/*.md`(人类界面)或 `seed.yaml`(机器种子),按 `../schema/03-entry-templates.md` 的字段规范;台账 `.harness/ledger.md` 追加一行。
2. **重建** → `python load.py`(整库重建,幂等)+ `python export_graph.py`(重建图谱)。**库与图谱不手改。**
3. **新增类目节点** → 先改 `../taxonomy.md` + `.harness/decisions.md` 提案,批准后再让记录挂新代码。
4. **校验(硬门)** → `python validate.py`:不过(非零退出)则回到第 1 步修事实源,**不得发布**;通过后逐条看软警告(无引文的证据链、未做反向检索、缺权威 ID 等),能补的当场补。`load.py` 自身的 `[warn]` 只是提示,不替代本步。
5. **站点** → 回仓库根运行 `python site/build.py`,使阅读台与库同步。

## 当前规模(2026-12-28,v0.2)

158 实体 · 33 来源 · 41 主张(32 Verified / 3 Partially Verified / 4 Extracted / 2 Unverified)· 48 条证据链(19 条带原文引述)· 23 人物(14 有 Wikidata QID)· 25 机构 · 8 地点 · 6 收藏 · 5 对象 · 10 事件 · 25 参与关系 · 16 关系 · 150 类目挂接 · 7 研究问题;图谱 158 节点 / 89 边。`validate.py`:硬门通过;软警告见其输出(当前 21 条)。

> v0.1(2026-12-27 首建)时的问题——已核实主张无证据链 23/33、来源访问日期与证据等级在库中为空、机构类型与主张范围全空——由 v0.2 修复;过程记录见 `.harness/ledger.md`(2026-12-28)。

## 规划(后续阶段,对话 [13] 路线)

| 阶段 | 内容 | 状态 |
|---|---|---|
| A 数据标准 | 字段字典 + 类目树(§4 表定义 + taxonomy.md) | ✅ v0.1 |
| B 机构调查 | 机构目录(INS 25 家,官网登记) | ✅ 第一批 |
| C 资料收集 | 三案例深度收集(逐条按模板入库) | 🔜 进行中(种子已建) |
| D 清理核实 | 消歧、去重、证据核查(loader 的 warn 即覆盖率检查) | 🔜 |
| E 数据库 MVP | **SQLite 已先行**;迁 PostgreSQL 时以 schema.sql 为源 DDL(结构逐表可平移);对接 Carlotta/馆方 API 导入 | ⏳ 后期 |
| F 扩展 | 全文检索 ✅(FTS);知识图谱 ✅(JSON/Mermaid 导出);后续:Neo4j/RDF 导出、Web 检索界面、时间线/地图可视化 | ⏳ 后期 |

> **迁移注:** SQLite → PostgreSQL 时,DDL 差异仅在建表语法与类型;`load.py` 的 INSERT 逻辑不变,可加 `--engine postgres` 参数复用。知识图谱到 Neo4j/RDF 时,以 `graph/edges.json` 为交换格式(节点/边已类型化)。

> **弃用 ID(v0.3):** 同一实体出现重复 ID 时,在 `seed.yaml` 登记 `alias_of` 关系即完成弃用——旧 ID 保持可解析、描述标注「已弃用 · 重定向 → 规范 ID」、类目转给规范 ID;`validate.py` H8 禁止旧 ID 再被使用。现有弃用 ID:INS-000008(→ INS-000016)、INS-000009(→ PLC-000005)。永不删除旧 ID。
>
> **模式版本:** 库内 `schema_meta` 表记录 0.1 / 0.2 / 0.3;`claim`、`claim_support`、`source` 每行带 `schema_version`。模式变更须同步三处:数据字典版本、`schema.sql` 头部、`load.py` 的 `SCHEMA_HISTORY`。
