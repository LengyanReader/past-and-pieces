-- Past & Pieces · heritage.sqlite schema (D08.1 v0.3 → SQLite)
-- 依据: data-infrastructure/schema/02-data-dictionary.md (DB01-DB05 字段字典)
-- 说明: SQLite 为实现层(MVP,阶段 E 之前);迁移 PostgreSQL 时本文件作为源 DDL。
-- 派生原则: 本库由 registry Markdown + seed.yaml 经 load.py 重建,不手改(M2.12)。
-- 迁移记录(schema-evolution,只增不删;每次重建写入 schema_meta 表):
--   0.1  2026-12-27  首建
--   0.2  2026-12-28  source.access_status 增加 unknown
--   0.3  2026-12-29  source 增权利与保存字段 + schema_version;claim / claim_support 增 schema_version;
--                    新增 schema_meta;event_type += designation;institution_type += company;
--                    宗教类目码 REL-* → RLG-*(与关系 ID REL-0000xx 解除前缀冲突);independence 三态;弃用 ID 机制(alias_of)

PRAGMA foreign_keys = ON;

-- ============ DB03 名称与实体 ============

CREATE TABLE entity (
  entity_id   TEXT PRIMARY KEY,          -- 形如 PER-000001;前缀决定类型
  entity_type TEXT NOT NULL CHECK (entity_type IN
    ('SRC','OBJ','COL','PER','INS','PLC','EVT','QST','CLM','PRJ')),
  preferred_name TEXT NOT NULL,
  description TEXT,
  source_refs TEXT                      -- JSON 数组 [SRC-...]
);

CREATE TABLE entity_name (               -- NAM: 多语言名称
  name_id    TEXT PRIMARY KEY,
  entity_id  TEXT NOT NULL REFERENCES entity(entity_id),
  name       TEXT NOT NULL,
  language   TEXT NOT NULL,
  name_type  TEXT NOT NULL CHECK (name_type IN
    ('preferred','original','historical','translated','alias')),
  source_id  TEXT
);

CREATE TABLE classification (           -- 类目挂接 (taxonomy.md)
  entity_id   TEXT NOT NULL REFERENCES entity(entity_id),
  scheme      TEXT NOT NULL,            -- BLK / CS / CLS / RLG / PRG / PERIOD / DIM / THS
  code        TEXT NOT NULL,
  PRIMARY KEY (entity_id, scheme, code)
);

-- ============ DB01 来源 ============

CREATE TABLE source (
  source_id    TEXT PRIMARY KEY,
  title        TEXT NOT NULL,
  original_title TEXT,
  creator      TEXT,
  source_category TEXT,                 -- S01-S08
  source_type  TEXT,
  publication_date TEXT,                -- fuzzy: expression 原文
  pub_earliest TEXT, pub_latest TEXT, pub_precision TEXT,
  historical_period TEXT,
  language     TEXT,
  repository   TEXT,
  collection_id TEXT,
  identifier   TEXT,
  url          TEXT,
  access_status TEXT,
  access_date  TEXT NOT NULL,           -- M4 溯源必填
  content_summary TEXT,
  rights       TEXT,
  evidence_level TEXT,                  -- E1-E5
  verification_status TEXT,
  reliability_notes TEXT,
  -- v0.3 (2026-12-29): 资料权利与数字保存 (02 §1;对话 [13] 10.3) —— 追加在表尾,既有列序不变
  copyright_holder TEXT,
  license TEXT,                         -- CC0 / CC BY / CC BY-NC-ND / © 保留 / unknown
  download_permitted TEXT,              -- yes / no / unknown
  display_permitted TEXT,               -- yes / no / unknown
  ai_training_permitted TEXT,           -- yes / no / unknown
  file_checksum TEXT,                   -- 原始文件 SHA-256(若保存)
  file_location TEXT,
  last_checked_at TEXT,
  schema_version TEXT                   -- 该记录提取时所用的数据字典版本
);

-- ============ 模式版本 (schema-evolution, v0.3) ============

CREATE TABLE schema_meta (
  version    TEXT PRIMARY KEY,          -- 数据字典版本,如 0.3
  applied_at TEXT NOT NULL,
  note       TEXT                       -- 变更摘要;整库由同一版本加载器重建,行级版本见各表 schema_version
);

-- ============ DB02 对象与收藏 ============

CREATE TABLE collection (
  collection_id TEXT PRIMARY KEY,
  collection_name TEXT NOT NULL,
  holding_institution TEXT,
  collection_type TEXT,
  size_estimate TEXT,
  formation_period TEXT,
  legal_basis TEXT,
  description TEXT,
  source_refs TEXT
);

CREATE TABLE heritage_object (
  object_id    TEXT PRIMARY KEY,
  object_name  TEXT NOT NULL,
  original_name TEXT,
  object_type  TEXT,
  material     TEXT,
  production_period TEXT,
  origin_place_id TEXT,
  current_location_id TEXT,
  collection_id TEXT,
  collector_id TEXT,
  creator_id   TEXT,
  provenance_status TEXT,
  conservation_status TEXT,
  digital_status TEXT,
  description  TEXT,
  significance TEXT,
  source_refs  TEXT
);

-- ============ DB03 人物/机构/地点 ============

CREATE TABLE person (
  person_id  TEXT PRIMARY KEY,
  preferred_name TEXT NOT NULL,
  birth_earliest TEXT, birth_latest TEXT,
  death_earliest TEXT, death_latest TEXT,
  occupation TEXT,
  biography_note TEXT,
  authority_id TEXT,                    -- Wikidata QID 等
  source_refs TEXT
);

CREATE TABLE institution (
  institution_id TEXT PRIMARY KEY,
  official_name TEXT NOT NULL,
  institution_type TEXT,
  location_id TEXT,
  founded_period TEXT,
  authority_id TEXT,
  source_refs TEXT
);

CREATE TABLE place (
  place_id  TEXT PRIMARY KEY,
  place_name TEXT NOT NULL,
  place_type TEXT,
  coordinates TEXT,
  parent_place_id TEXT,
  authority_id TEXT,
  source_refs TEXT
);

-- ============ DB04 事件与关系 ============

CREATE TABLE event (
  event_id  TEXT PRIMARY KEY,
  event_type TEXT NOT NULL,
  event_name TEXT NOT NULL,
  event_period TEXT,                    -- fuzzy 原文
  earliest TEXT, latest TEXT, precision TEXT,
  description TEXT,
  source_refs TEXT
);

CREATE TABLE event_participant (
  participation_id INTEGER PRIMARY KEY AUTOINCREMENT,
  event_id TEXT NOT NULL REFERENCES event(event_id),
  entity_id TEXT NOT NULL REFERENCES entity(entity_id),
  role TEXT NOT NULL
);

CREATE TABLE relation (
  relation_id TEXT PRIMARY KEY,
  from_entity_id TEXT NOT NULL REFERENCES entity(entity_id),
  to_entity_id   TEXT NOT NULL REFERENCES entity(entity_id),
  relation_type  TEXT NOT NULL,
  attested_by    TEXT
);

-- ============ DB05 主张/问题 ============

CREATE TABLE claim (
  claim_id   TEXT PRIMARY KEY,
  claim_text TEXT NOT NULL,
  claim_type TEXT,
  verification_status TEXT,
  evidence_level TEXT,
  scope      TEXT,
  contradiction_notes TEXT,
  checked_by TEXT,
  checked_at TEXT,
  next_step  TEXT,
  schema_version TEXT                   -- v0.3:该主张提取/核实时所用的数据字典版本
);

CREATE TABLE claim_support (
  support_id TEXT PRIMARY KEY,
  claim_id  TEXT NOT NULL REFERENCES claim(claim_id),
  source_id TEXT NOT NULL REFERENCES source(source_id),
  quote     TEXT,
  span      TEXT,
  direction TEXT,
  independence INTEGER,                 -- 三态(v0.3):NULL = 未评估;1 = 独立来源;0 = 与主张对象不独立(如机构自述)
  schema_version TEXT                   -- v0.3
);

CREATE TABLE research_question (
  question_id TEXT PRIMARY KEY,
  question_text TEXT NOT NULL,
  status TEXT,
  related_claims TEXT,
  related_project TEXT,
  source_id TEXT
);

CREATE TABLE project (
  project_id TEXT PRIMARY KEY,
  project_title TEXT NOT NULL,
  programme TEXT,                       -- P01-P06
  scope TEXT,
  source_refs TEXT
);

-- ============ 检索层 ============

CREATE VIRTUAL TABLE claim_fts USING fts5(claim_text, content='claim', content_rowid='rowid');
CREATE VIRTUAL TABLE source_fts USING fts5(title, content_summary, content='source', content_rowid='rowid');
CREATE VIRTUAL TABLE entity_fts USING fts5(preferred_name, content='entity', content_rowid='rowid');

CREATE VIEW v_claim_with_source AS
SELECT c.claim_id, c.claim_text, c.verification_status, c.evidence_level,
       s.source_id, s.title AS source_title, s.url, cs.quote, cs.direction
FROM claim c
LEFT JOIN claim_support cs ON cs.claim_id = c.claim_id
LEFT JOIN source s ON s.source_id = cs.source_id;

CREATE VIEW v_entity_graph AS
SELECT e.entity_id, e.entity_type, e.preferred_name,
       group_concat(DISTINCT c.code) AS class_codes
FROM entity e
LEFT JOIN classification c ON c.entity_id = e.entity_id
GROUP BY e.entity_id;
