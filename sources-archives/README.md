# Sources & Archives · 资料与档案登记区(DB01/DB03/DB05 种子数据)

> 本目录实现 D08 五库中三个库的**种子登记**(在 PostgreSQL MVP 建成之前,以结构化 Markdown 登记;schema 与字段定义见 `../data-infrastructure/schema/`)。登记纪律遵循对话 [13] 与 `.harness/gates.md`:
> **每条来源可溯源(URL + 访问日期)、每个事实主张带证据指针、不确定信息不自动填充为事实。**

## 文件结构

| 文件 | 对应库 | 内容 |
|---|---|---|
| `registry/SRC.md` | DB01 Sources & Literature | 来源资料登记(source_id / 标题 / 机构 / URL / 访问状态 / 摘要 / 权利) |
| `registry/INS-PER.md` | DB03 People, Institutions & Places | 人物、机构、地点登记(多语言名称、别名、类型) |
| `registry/CLM.md` | DB05 Research Questions & Evidence | 事实主张登记(claim → 支持来源+原文引述 → 状态 → 未决问题) |

## 约定

- **ID 前缀**:SRC- / OBJ- / COL- / PER- / INS- / PLC- / EVT- / QST- / CLM- / PRJ-(对话 [13] 4.1)
- **证据等级 E1–E5**:E1 原始档案/记录 · E2 学术研究 · E3 机构正式资料 · E4 二手报道 · E5 待核实线索(对话 [9] 7.2)
- **核实状态**:Discovered / Extracted / Verified / Partially Verified / Disputed / Unverified / Rejected(对话 [13] 6.1)
- **访问日期必填**;引用必须落到原文片段(quote),不落到摘要。
- **集合证据 ≠ 单件证据**:「一批标本」的表述不得自动下放到每件标本(对话 [13] 五)。
- **历史事实 / 解释 / 评价 / 法律主张 / 规范建议分列**(对话 [13] 10.1)。
- 瑞典文/中文名称按引用语言保留原文;多语言名称关联同一实体 ID。

## 当前状态(2026-12-27)

- 已登记来源:8 条(三个优先案例 + 硕士项目,全部 E3 机构正式资料,2026-12-27 访问核实)
- 已登记人物/机构/地点:待续补(见 INS-PER.md)
- 已登记事实主张:见 CLM.md(核心主张已从「对话转述(E5)」升级为「机构资料核实(Verified)」)
- 阶段目标(对话 [13]):来源 100–150 · 人物 30–50 · 机构 15–25 · 对象 30–60 · 事件 30–50 · 主张 50–100 · 问题 30–50 —— 本目录为**第一批种子**,后续按阶段 B/C 扩充。
