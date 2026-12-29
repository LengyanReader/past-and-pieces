# 02 · Data Dictionary · 数据字典

> 字段类型约定:`text`(自由文本,建议多语言时用 NAM 表)、`fuzzy_date`(见 01 §6)、`enum`(词表见文末)、`ref`(外键 → 实体 ID)、`json`(结构化子对象)、`bool`、`int`、`float`、`timestamp`。
> 必填(NOT NULL)字段标注 ★;其余可空但登记时应尽量填写。**所有 `★` 字段缺一则记录不可入库。**
> **版本:** v0.3(2026-12-29,`decisions.md` #17;增量变更,只增不删):§1 新增 `schema_version` 行并说明权利三枚举的默认值;§5 `independence` 改为三态、`claim`/`claim_support` 记 `schema_version`;§6 `event_type += designation`、新增 `institution_type` 词表行(含 `company`);弃用 ID 机制见 §7.7。
> **v0.2**(2026-12-28):§1 / §6 `access_status` 增加 `unknown`(未打开、可访问性未核的检索级来源)。
> 入库后的机器校验:`../database/validate.py`(硬门;含模式版本与弃用 ID 检查)。迁移记录亦见 `database/schema.sql` 头部与库内 `schema_meta` 表。

## §1 DB01 · Sources & Literature(来源资料表 SRC)

| 字段 | 类型 | 约束 | 说明 |
|---|---|---|---|
| source_id ★ | text | PK,格式 `SRC-\d{6}` | 唯一 ID |
| title ★ | text | | 资料标题(显示语言) |
| original_title | text | | 原始语言标题 |
| creator | text | | 作者/机构/形成者 |
| source_category ★ | enum S01–S08 | | 官方机构资料/原始历史档案/学术文献/收藏目录/图像资料/数字资源/政策与规范/口述与实践资料(对话 [13] 2.1) |
| source_type ★ | text | | 细分:档案/论文/书籍/网页/数据库/照片… |
| publication_date | fuzzy_date | | 出版或形成时间 |
| historical_period | text | | 资料所涉及的历史时期(可与出版时间不同) |
| language ★ | text | ISO 639-1 或 BCP47;双语来源以 `+` 连接(如 `ja+en`) | 资料语言(引用语言保留原文;引文须与来源所登记语言之一的文字一致) |
| repository | ref INS- | | 保存机构 |
| collection_id | ref COL- | | 所属档案系列或收藏 |
| identifier | text | | 档案号 / DOI / ISBN |
| url ★ | text | | 官方网址或数字对象链接 |
| access_status ★ | enum | open / restricted / by_request / not_digitized / unknown | 开放 / 限制 / 需申请 / 未数字化(对话 [13] 4.1);unknown = 未打开、可访问性未核(v0.2) |
| access_date ★ | date | | 访问日期(M4:溯源必填) |
| content_summary | text | | 内容摘要(注明是摘要,引用须回原文) |
| rights | text | | 版权与使用限制 |
| copyright_holder | text | | 版权持有人(对话 [13] 10.3) |
| license | text | | 许可(CC0/CC BY/© 保留…) |
| download_permitted | enum | yes / no / unknown | 下载权限 |
| display_permitted | enum | yes / no / unknown | 公开展示权限 |
| ai_training_permitted | enum | yes / no / unknown | AI 训练使用权限(对话 [13] 10.3) |
| file_checksum | text | | 原始文件校验值(SHA-256) |
| file_location | text | | 原始文件保存位置(本地/对象存储路径) |
| evidence_level | enum E1–E5 | | 证据等级(对话 [9] 7.2) |
| verification_status | enum | Discovered/Extracted/Verified/Partially Verified/Disputed/Unverified/Rejected | 核实状态(对话 [13] 6.1) |
| reliability_notes | text | | 来源质量说明(类型、形成背景、具体支持什么事实——不打笼统可信度分) |
| last_checked_at | timestamp | | 最后核查时间 |
| schema_version | text | | 该记录提取时所用的数据字典版本(v0.3 起由加载器写入;整库版本见 `schema_meta`) |

> **权利三枚举的默认值(v0.3):** `download_permitted` / `display_permitted` / `ai_training_permitted` 未登记时,加载器写入 `unknown`(= 未查明,不是「允许」也不是「禁止」);`license` 未登记时留空,由 `validate.py` 逐条报出。

## §2 DB02 · Heritage Objects & Collections(对象 OBJ / 收藏 COL)

### OBJ 遗产对象表

| 字段 | 类型 | 约束 | 说明 |
|---|---|---|---|
| object_id ★ | text | PK,`OBJ-\d{6}` | 唯一 ID |
| object_name ★ | text | | 对象名称(规范显示名,多语言见 NAM) |
| original_name | text | | 原始名称 |
| alternative_names | json | [ {name, language, name_type, source_id} ] | 其他名称 |
| object_type ★ | enum | artifact / fossil / specimen / instrument / building / garden / craft / other | 文物/化石/科学标本/历史仪器/建筑/园林/工艺品/其他 |
| material | text | | 材料 |
| production_date | fuzzy_date | | 制作年代(模糊日期结构) |
| origin_place_id | ref PLC- | | 可能的原产地(≠确定事实,可能有争议) |
| current_location_id | ref PLC- | | 当前所在地点 |
| collection_id | ref COL- | | 所属收藏 |
| collector_id | ref PER- | | 收藏者/采集者(可多个,经 EVT_PARTICIPANT) |
| creator_id | ref PER- | | 制作者 |
| provenance_status | enum | none / partial / researched / disputed | 来源研究状态 |
| conservation_status | text | | 保存状态 |
| digital_status | enum | not_digitized / partially / fully | 数字化状态 |
| description | text | | 描述 |
| significance | text | | 研究价值(评价类,与事实分列) |
| source_refs ★ | json | [src_id, ...] | 对应来源记录(证据指针) |

### COL 收藏表

| 字段 | 类型 | 约束 | 说明 |
|---|---|---|---|
| collection_id ★ | text | PK,`COL-\d{6}` | 唯一 ID |
| collection_name ★ | text | | 收藏名称(多语言见 NAM) |
| holding_institution | ref INS- | | 保存机构 |
| collection_type | enum | museum / private / university / archive / other | |
| size_estimate | text | | 规模(注明口径与来源,集合级) |
| formation_period | fuzzy_date | | 形成时期 |
| legal_basis | text | | 法律依据(协议/捐赠…,法律主张单独登记 CLM) |
| description | text | | 描述 |
| source_refs ★ | json | [src_id, ...] | 证据指针 |

## §3 DB03 · People, Institutions & Places(实体共用设计 + NAM)

### PER 人物表

| 字段 | 类型 | 约束 | 说明 |
|---|---|---|---|
| person_id ★ | text | PK,`PER-\d{6}` | 唯一 ID |
| preferred_name ★ | text | | 规范显示名 |
| birth_date / death_date | fuzzy_date | | 生卒(待核时可空) |
| occupation | json | [text, ...] | 职业/身份 |
| active_period | fuzzy_date | | 活动时期 |
| biography_note | text | | 生平注记(事实性) |
| authority_id | text | | VIAF/ORCID/权威 ID(权威优先,M4.12) |
| source_refs ★ | json | [src_id, ...] | 证据指针 |

### INS 机构表

| 字段 | 类型 | 约束 | 说明 |
|---|---|---|---|
| institution_id ★ | text | PK,`INS-\d{6}` | 唯一 ID |
| official_name ★ | text | | 正式名称(现名) |
| historical_names | json | [ {name, period, source_id} ] | 历史名称与沿革 |
| entity_type ★ | enum | Person/Institution/Organization/Community(对话 [13] 4.2 通用设计) | |
| institution_type | enum | museum / university / archive / library / research / government / international / other | |
| location_id | ref PLC- | | 所在地 |
| founded / dissolved | fuzzy_date | | 成立/变更时间 |
| authority_id | text | | 权威 ID |
| source_refs ★ | json | [src_id, ...] | 证据指针 |

### PLC 地点表

| 字段 | 类型 | 约束 | 说明 |
|---|---|---|---|
| place_id ★ | text | PK,`PLC-\d{6}` | 唯一 ID |
| place_name ★ | text | | 地点名(多语言见 NAM) |
| place_type | enum | site / city / building / region / country / geopark / other | |
| coordinates | text | | 经纬度(注明坐标系与来源) |
| parent_place_id | ref PLC- | | 层级归属(rel: part_of) |
| authority_id | text | | Getty TGN / GeoNames / Pleiades(权威优先) |
| source_refs ★ | json | [src_id, ...] | 证据指针 |

### NAM 实体名称表(多语言,对话 [13] 7.3)

| 字段 | 类型 | 约束 | 说明 |
|---|---|---|---|
| name_id ★ | text | PK,`NAM-\d{6}` | 唯一 ID |
| entity_id ★ | ref(任一实体) | FK 指向实体表 | 名称所属实体 |
| name ★ | text | | 名称(原文,不翻译) |
| language ★ | text | ISO 639-1 | 语言 |
| name_type ★ | enum | preferred / original / historical / translated / alias | 名称类型 |
| source_id | ref SRC- | | 该名称出处的来源 |

示例(对话 [13] 7.3):`PER-000001` 关联 `en: Johan Gunnar Andersson (Preferred)`、`zh: 安特生 (Historical Chinese name)`、`sv: Johan Gunnar Andersson (Original-language form)`。

## §4 DB04 · Events, Relationships & Provenance(事件 EVT / 参与 / 关系 REL)

### EVT 事件表

| 字段 | 类型 | 约束 | 说明 |
|---|---|---|---|
| event_id ★ | text | PK,`EVT-\d{6}` | 唯一 ID |
| event_type ★ | enum | expedition / excavation / collection_formation / transport / accession / transfer / research / exhibition / conservation / cooperation / agreement / digitization / other | 考察/发掘/收藏形成/运输/入藏/转让/研究/展览/修复/合作/协议/数字化 |
| event_name ★ | text | | 事件名称 |
| event_date | fuzzy_date | | 事件时间(模糊日期结构) |
| description | text | | 描述 |
| source_refs ★ | json | [src_id, ...] | 证据指针(一个对象可经历很多事件,证据逐事件登记) |

### EVT_PARTICIPANT 事件参与表(DB04 关系核心)

| 字段 | 类型 | 约束 | 说明 |
|---|---|---|---|
| participation_id ★ | text | PK | 唯一 ID |
| event_id ★ | ref EVT- | FK | 事件 |
| entity_id ★ | ref(OBJ/PER/INS/PLC/COL/SRC) | FK | 参与实体 |
| role ★ | enum | agent/collector/subject/place/origin/recipient/witness/institution/co_participant | 见 01 §3 |

### REL 关系表(非事件性关系)

| 字段 | 类型 | 约束 | 说明 |
|---|---|---|---|
| relation_id ★ | text | PK | 唯一 ID |
| from_entity_id ★ | ref | FK | 起点实体 |
| to_entity_id ★ | ref | FK | 终点实体 |
| relation_type ★ | enum | member_of/located_at/part_of/same_as_authority/alias_of/related_person/supersedes | 见 01 §3 |
| attested_by | ref SRC- | | 证据来源 |

## §5 DB05 · Research Questions & Evidence(主张 CLM / 支撑 / 问题 QST)

### CLM 事实主张表

| 字段 | 类型 | 约束 | 说明 |
|---|---|---|---|
| claim_id ★ | text | PK,`CLM-\d{6}` | 唯一 ID |
| claim_text ★ | text | | 主张原文(完整句子,含数量/时间/关系) |
| claim_type ★ | enum | historical_fact / scholarly_interpretation / heritage_assessment / legal_claim / normative_recommendation | 事实与解释分离(对话 [13] 10.1) |
| verification_status ★ | enum | Discovered/Extracted/Verified/Partially Verified/Disputed/Unverified/Rejected | 核实状态 |
| evidence_level | enum E1–E5 | | 支撑证据的最高等级 |
| scope | enum | collection / object / person / institution / event | 主张的覆盖范围(**集合级主张不得自动下放到单件**) |
| contradiction_notes | text | | 相反证据与争议登记 |
| checked_by / checked_at | text / timestamp | | 核查人与核查日期(对话 [13] 6.1) |
| next_step | text | | 待解决事项/下一步 |
| schema_version | text | | 该主张提取/核实时所用的数据字典版本(v0.3) |

### CLM_SUPPORT 证据支撑表

| 字段 | 类型 | 约束 | 说明 |
|---|---|---|---|
| support_id ★ | text | PK | 唯一 ID |
| claim_id ★ | ref CLM- | FK | 被支撑的主张 |
| source_id ★ | ref SRC- | FK | 来源 |
| quote | text | | 原文引述(落到原文片段,不落到摘要,M4.16) |
| span | text | | 定位:页码 / URL 片段 / 档案号 |
| direction ★ | enum | supports / contradicts / context | 证据方向 |
| independence | 三态 | | v0.3:**NULL = 未评估;1 = 独立来源;0 = 与主张对象不独立**(如持有机构对自身收藏的表述、据持有机构提名形成的登记页)。不得默认填 1 |

### QST 研究问题表

| 字段 | 类型 | 约束 | 说明 |
|---|---|---|---|
| question_id ★ | text | PK,`QST-\d{6}` | 唯一 ID |
| question_text ★ | text | | 问题(可溯源到对话/文献) |
| status | enum | open / investigating / answered / deferred | |
| related_claims | json | [claim_id, ...] | 相关主张 |
| related_project | ref PRJ- | | 所属专题 |
| source_id | ref SRC- | | 问题出处 |

## §6 词表汇总(枚举值)

| 词表 | 值 |
|---|---|
| source_category S01–S08 | 官方机构资料 · 原始历史档案 · 学术文献 · 收藏目录 · 图像资料 · 数字资源 · 政策与规范 · 口述与实践资料 |
| access_status | open / restricted / by_request / not_digitized / unknown(v0.2) |
| evidence_level E1–E5 | primary_evidence(E1)/ scholarly_evidence(E2)/ institutional_evidence(E3)/ secondary_reporting(E4)/ preliminary_lead(E5) |
| verification_status | Discovered / Extracted / Verified / Partially_Verified / Disputed / Unverified / Rejected |
| claim_type | historical_fact / scholarly_interpretation / heritage_assessment / legal_claim / normative_recommendation |
| event_type | expedition / excavation / collection_formation / transport / accession / transfer / research / exhibition / conservation / cooperation / agreement / digitization / designation(v0.3) / other |
| evt_role | agent / collector / subject / place / origin / recipient / witness / institution / co_participant |
| rel_type | member_of / located_at / part_of / same_as_authority / alias_of / related_person / supersedes |
| name_type | preferred / original / historical / translated / alias |
| institution_type | museum / university / archive / library / research / government / international / company(v0.3) / other |

## §7 约束与校验规则(入库前)

1. `source_id/url/access_date` 三件套缺一 → 拒收(M4)。
2. CLM 无任何 CLM_SUPPORT 且状态非 Unverified → 拒收(证据链)。
3. 日期字段缺 `precision` 与 `expression_original` → 拒收(模糊日期不得伪装精确)。
4. 集合级主张(scope=collection)不得同时指向单件 OBJ 作为直接支撑。
5. 同实体重复登记须先过实体消歧(NAM 别名核对);不可判的合并交人类门(M4.12)。
6. **机器校验(v0.2):** 入库后运行 `python ../database/validate.py`——以上 1–5 中的可机判项(必填、枚举、外键、已核实主张的证据链、登记区↔库覆盖、研究方向敏感性准入)为**硬门**,不过即非零退出、不得发布;其余为软警告,每次逐条过目。
7. **弃用 ID(v0.3,schema-evolution):** 同一实体出现重复 ID 时,在 `database/seed.yaml` 登记一条 `alias_of` 关系(旧 ID → 规范 ID)即完成弃用——旧 ID 保持可解析、描述标注「已弃用 · 重定向」、类目转给规范 ID;弃用 ID 不得再用于事件参与、收藏归属、地点层级等位置(`validate.py` H8)。永不删除旧 ID。每次模式变更须同步三处:本文件版本、`database/schema.sql` 头部迁移记录、`database/load.py` 的 `SCHEMA_HISTORY`(`validate.py` H7 校验一致)。
