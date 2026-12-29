# 03 · Entry Templates · 采集登记模板

> 配合采集流程(对话 [13] 六)与 `.harness/gates.md` 使用:发现资料 → 登记来源 → 提取内容 → 提取主张 → 实体关联 → 交叉核实 → 评估 → 入库。
> YAML 模板;★ 字段必填。正式入库前按 `02-data-dictionary.md` §7 校验。

## 来源资料 SRC

```yaml
source_id: SRC-000001          # ★ 格式 SRC-\d{6}
title: ""                      # ★
original_title: ""             # 原始语言标题(引用语言保留原文)
creator: ""                    # 作者/机构
source_category: S01           # ★ S01–S08 之一
source_type: ""                # 档案/论文/书籍/网页/数据库…
publication_date:
  earliest: null
  latest: null
  precision: unknown           # year|month|day|decade|century|unknown
  expression_original: ""      # 原文表述
  source_id: null
historical_period: ""          # 资料涉及的历史时期
language: zh                   # ★ ISO 639-1(原文语言)
repository: INS-000000         # 保存机构(可空)
identifier: ""                 # 档案号/DOI/ISBN
url: ""                        # ★
access_status: open            # ★ open|restricted|by_request|not_digitized|unknown(未打开或可访问性未核)
access_date: 2026-12-27        # ★
content_summary: ""            # 摘要(引用必须回原文)
rights: ""                     # 版权与使用限制
copyright_holder: ""
license: ""
download_permitted: unknown    # yes|no|unknown
display_permitted: unknown
ai_training_permitted: unknown
file_checksum: ""              # SHA-256(若保存原始文件)
file_location: ""              # 本地/对象存储路径
evidence_level: E3             # E1–E5
verification_status: Extracted # ★ Discovered|Extracted|Verified|Partially_Verified|Disputed|Unverified|Rejected
reliability_notes: ""          # 类型、形成背景、具体支持什么事实
last_checked_at: 2026-12-27
```

## 事实主张 CLM(提取主张时)

```yaml
claim_id: CLM-000000           # ★
claim_text: ""                 # ★ 完整句子(数量/时间/关系)
claim_type: historical_fact    # ★ 五类之一
verification_status: Extracted # ★
evidence_level: E3
scope: collection              # collection|object|person|institution|event
supports:
  - source_id: SRC-000000      # ★ 至少一条
    quote: ""                  # ★ 原文引述
    span: ""                   # 页码/URL 片段/档案号
    direction: supports        # supports|contradicts|context
    independence: null         # 三态(v0.3):null=未评估;true=独立来源;false=与主张对象不独立(机构自述)
contradiction_notes: ""        # 相反证据
checked_by: ""                 # 核查人
checked_at: 2026-12-27
next_step: ""                  # 待解决
```

## 遗产对象 OBJ(阶段 C 起用)

```yaml
object_id: OBJ-000000
object_name: ""
original_name: ""
alternative_names: []          # [{name, language, name_type, source_id}]
object_type: fossil            # artifact|fossil|specimen|instrument|building|garden|craft|other
material: ""
production_date: {earliest: null, latest: null, precision: unknown, expression_original: "", source_id: null}
origin_place_id: null
current_location_id: null
collection_id: COL-000000
collector_id: null
creator_id: null
provenance_status: none        # none|partial|researched|disputed
conservation_status: ""
digital_status: not_digitized
description: ""
significance: ""               # 评价类,与事实分列
source_refs: []                # ★ [src_id]
```

## 事件 EVT(含参与,对话 [13] 4.2 示例)

```yaml
event_id: EVT-000000
event_type: transport          # 词表见 02 §6
event_name: "标本运输:1918–1923 年 800+ 箱运往乌普萨拉"
event_date: {earliest: "1918-01-01", latest: "1923-12-31", precision: year, expression_original: "1918年至1923年间", source_id: SRC-000001}
description: ""
participants:                  # EVT_PARTICIPANT
  - entity_id: COL-000000
    role: subject
  - entity_id: INS-000001
    role: recipient
source_refs: []                # ★
```

## 人物 PER / 机构 INS / 地点 PLC(同名异人/异名同人先过消歧)

```yaml
person_id: PER-000000
preferred_name: ""
birth_date: {earliest: null, latest: null, precision: unknown, expression_original: "", source_id: null}
death_date: {earliest: null, latest: null, precision: unknown, expression_original: "", source_id: null}
occupation: []
active_period: {earliest: null, latest: null, precision: unknown, expression_original: "", source_id: null}
authority_id: ""               # VIAF/ORCID(权威优先)
names:                         # → NAM 表
  - {name: "Johan Gunnar Andersson", language: en, name_type: preferred, source_id: SRC-000001}
  - {name: "安特生", language: zh, name_type: historical, source_id: SRC-000005}
source_refs: []
```

## 收藏 COL / 问题 QST / 项目 PRJ

```yaml
collection_id: COL-000000
collection_name: ""
holding_institution: INS-000000
collection_type: museum
size_estimate: ""              # 注明口径与来源(集合级)
formation_period: {earliest: null, latest: null, precision: unknown, expression_original: "", source_id: null}
legal_basis: ""                # 法律主张单独登记 CLM
source_refs: []

question_id: QST-000000
question_text: ""
status: open
related_claims: []
related_project: PRJ-000000
source_id: SRC-000000

project_id: PRJ-000000         # 例:PRJ-000001 = CS02-A Lagrelius 专题
project_title: ""
research_programme: P02        # 所属板块 P01–P06
scope: ""
questions: []
sources: []
```

## 登记时的三问(M4.13 / 对话 [13])

1. 这条记录能被哪条 schema 表达?表达不了的 → 记缺陷,不悄悄塞字段。
2. 引用落在原文哪一段(quote + span),还是落在某人的摘要上?
3. 这是集合级还是单件级的证据?集合级证据不得自动下放到单件。
