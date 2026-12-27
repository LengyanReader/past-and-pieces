# 01 · ER Model · 实体关系模型

> 声明在抽取之前(M4.11):实体类型、关系方向、允许值先定,后采集。无法按本模型表达的内容 = 缺陷记录,不悄悄保留。

## 1. 实体总览(10 类 + 1 名称表)

| 实体 | ID 前缀 | 说明 | 所属逻辑库 |
|---|---|---|---|
| Source 来源资料 | SRC- | 论文、书籍、档案、照片、地图、网页、机构报告、原始记录 | DB01 |
| Heritage Object 遗产对象 | OBJ- | 文物、化石、科学标本、历史仪器、建筑、园林、工艺品 | DB02 |
| Collection 收藏 | COL- | 一批对象的馆藏/收藏集合(如 Lagrelius 收藏、安特生收藏) | DB02 |
| Person 人物 | PER- | 研究人员、收藏家、考古学家、科学家等 | DB03 |
| Institution 机构 | INS- | 博物馆、大学、档案馆、研究机构、政府机构 | DB03 |
| Place 地点 | PLC- | 遗址、城市、地点、馆址 | DB03 |
| Event 事件 | EVT- | 考察、发掘、采集、运输、收藏、转让、研究、展览、修复、合作、协议、数字化 | DB04 |
| Research Question 研究问题 | QST- | 待核实问题、研究空白 | DB05 |
| Claim 事实主张 | CLM- | 历史事实、学术解释、评价、法律主张、规范建议 | DB05 |
| Project 研究项目 | PRJ- | 专题资料集/研究项目(CS02-A 等) | 跨库 |
| Entity Name 实体名称 | NAM- | 多语言名称、别名,关联到任一实体 | DB03 |

## 2. ER 图(Mermaid)

```mermaid
erDiagram
    SRC ||--o{ CLM_SUPPORT : supports
    CLM ||--o{ CLM_SUPPORT : "is supported by"
    SRC }o--|| COL : "describes (collection_id)"
    OBJ }o--|| COL : "belongs to"
    OBJ }o--o| PLC : "origin_place / current_location"
    OBJ }o--o| PER : "collector / creator"
    OBJ }o--o| INS : "held by"
    OBJ }o--o| SRC : "source_refs"
    EVT ||--o{ EVT_PARTICIPANT : involves
    EVT_PARTICIPANT }o--o| OBJ : "object"
    EVT_PARTICIPANT }o--o| PER : "person"
    EVT_PARTICIPANT }o--o| INS : "institution"
    EVT_PARTICIPANT }o--o| PLC : "place"
    EVT_PARTICIPANT }o--o| COL : "collection"
    EVT_PARTICIPANT }o--o| SRC : "witness/source"
    EVT }o--o| SRC : "evidenced by"
    REL }o--o| OBJ : "from"
    REL }o--o| PER : "from"
    REL }o--o| INS : "from"
    REL }o--o| PLC : "from"
    REL }o--o| COL : "from"
    REL }o--o| SRC : "attested by"
    QST }o--o| CLM : "related"
    QST }o--o| PRJ : "scoped by"
    CLM }o--o| PRJ : "scoped by"
    PRJ }o--o| SRC : "collects"
    NAM }o--o| PER : "names"
    NAM }o--o| INS : "names"
    NAM }o--o| PLC : "names"
    NAM }o--o| OBJ : "names"
    NAM }o--o| COL : "names"
```

## 3. 关系方向与允许值(先声明的本体契约)

**EVT_PARTICIPANT.role(事件参与角色,方向:实体 → 事件):**

| role | 语义 | 示例 |
|---|---|---|
| agent | 行动主体(组织者/领导者) | 安特生 → 考察事件 |
| collector | 采集者 | Zdansky → 标本采集 |
| subject | 事件作用对象 | 化石 → 运输事件 |
| place | 事件发生地 | 周口店 → 发掘事件 |
| origin | 来源地 | 中国采集地 → 运输事件 |
| recipient | 接收方 | 乌普萨拉大学 → 运输/收藏事件 |
| witness | 记录者/见证文献 | 原始档案 → 事件 |
| institution | 参与机构 | 地质调查所 → 合作事件 |
| co_participant | 其他参与方 | IVPP → 当代合作 |

**REL.relation_type(非事件性关系,方向: from → to):**

| relation_type | 语义 | 反向 |
|---|---|---|
| member_of | 对象属于收藏 / 人属于机构 | has_member |
| located_at | 位于 | hosts |
| part_of | 地点/机构的层级归属 | contains |
| same_as_authority | 本地实体 ↔ 权威 ID(GETTY TGN / GeoNames / VIAF) | — |
| alias_of | 别名指向规范实体(与 NAM 表互证) | has_alias |
| related_person | 人物间关系(师生/合作) | — |
| supersedes | 记录被新记录取代(只重定向,不删除) | superseded_by |

**CLM_SUPPORT.direction(证据方向):** `supports`(支持)/ `contradicts`(相反证据)/ `context`(背景)。

**CLM.claim_type(事实与解释分离,对话 [13] 10.1):**
`historical_fact`(历史事实)/ `scholarly_interpretation`(学术解释)/ `heritage_assessment`(遗产评价)/ `legal_claim`(法律主张)/ `normative_recommendation`(规范建议)。

## 4. 证据链模型(对话 [13] 五)

```
CLM (主张) ── CLM_SUPPORT ──> SRC (来源)
                  │
                  ├─ quote          原文片段(落到原文,不落到摘要;M4.16)
                  ├─ span           定位(页码 / URL 片段 / 档案号)
                  ├─ direction      supports | contradicts | context
                  ├─ level          E1–E5 证据等级
                  └─ independence   是否独立来源(三个网站复制同一介绍 ≠ 三个独立证据)
```

- 每条主张 → 具体来源 → 具体位置 → 该位置实际支持什么;集合级证据不自动下放到单件。
- 相反证据必须登记;「暂无足够证据」是合法结论。
- 主张状态(Verified 等)与证据链分开:状态是评估结果,证据链是原始依据。

## 5. 知识图谱导出

知识图谱边 = `EVT_PARTICIPANT` + `REL` + `CLM_SUPPORT` 的投影(人物、物品、地点、机构、事件、档案、结论的连接)。图谱建立在经过整理的结构化数据之上(对话 [13] 7.2),不作为原始存储。

## 6. 时间模型(对话 [13] 10.2)

所有时间字段统一用 **FUZZY_DATE** 结构:

```
{ earliest: date | null      -- 最早可能日期
, latest:   date | null      -- 最晚可能日期
, precision: year|month|day|decade|century|unknown
, expression_original: text  -- 原文表述(如「20世纪初」「1918至1923年间」)
, source_id: SRC-            -- 该日期表述的来源
}
```

## 7. 数据流(对话 [13] 六)

发现资料 → 登记来源(SRC)→ 提取内容(保留原文与页码)→ 提取事实主张(CLM)→ 实体关联(NAM/EVT_PARTICIPANT/REL,处理别名与重复)→ 交叉核实(独立来源、原始档案、矛盾登记)→ 研究评估(状态/证据等级/未决问题)→ 正式入库(质量检查 + 修改历史)。
