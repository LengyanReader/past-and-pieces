#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Past & Pieces · validate: 入库后的硬门(对账 data-infrastructure/schema/02-data-dictionary.md)。

用法: python validate.py [--json]      退出码 0 = 硬门通过;1 = 硬门失败(不得发布)。
硬门(HARD,字典 §7 + §6 词表 + 敏感性筛查准入规则)不过即失败;
软警告(SOFT)是「尚未做到的事」的如实清单,不阻断,但每次都要看。
与 load.py 同目录运行;只读 heritage.db 与登记区,不改任何文件。
"""
import json
import re
import sqlite3
import sys
from pathlib import Path

from load import DB, REG, SCHEMA_VERSION, SEED, col, tables
ROOT = REG.parents[1]
DOCS = ROOT / "docs"
SOURCES = {"CLM.md": REG / "CLM.md", "SRC.md": REG / "SRC.md", "INS-PER.md": REG / "INS-PER.md",
           "seed.yaml": SEED, "THESIS-DIRECTIONS.md": DOCS / "THESIS-DIRECTIONS.md"}
TEXT, MISSING = {}, []
for _name, _p in SOURCES.items():
    try:
        TEXT[_name] = _p.read_text(encoding="utf-8")
    except OSError:
        TEXT[_name], MISSING = "", str(_p)
CLM_MD, SRC_MD, INP_MD = TEXT["CLM.md"], TEXT["SRC.md"], TEXT["INS-PER.md"]

# ---- 词表(字典 §6;标 v0.2 者为 2026-12-28 的增量扩展,只增不删) ----
ENUM = {
    ("source", "source_category"): {f"S0{i}" for i in range(1, 9)},
    ("source", "access_status"): {"open", "restricted", "by_request", "not_digitized", "unknown"},  # v0.2:+unknown(未打开)
    ("source", "evidence_level"): {f"E{i}" for i in range(1, 6)},
    ("heritage_object", "object_type"): {"artifact", "fossil", "specimen", "instrument", "building", "garden", "craft", "other"},
    ("collection", "collection_type"): {"museum", "private", "university", "archive", "other"},
    ("institution", "institution_type"): {"museum", "university", "archive", "library", "research", "government", "international", "company", "other"},  # v0.3:+company
    ("place", "place_type"): {"site", "city", "building", "region", "country", "geopark", "other"},
    ("relation", "relation_type"): {"member_of", "located_at", "part_of", "same_as_authority", "alias_of", "related_person", "supersedes"},
    ("event", "event_type"): {"expedition", "excavation", "collection_formation", "transport", "accession", "transfer", "research",
                              "exhibition", "conservation", "cooperation", "agreement", "digitization", "designation", "other"},  # v0.3:+designation
    ("event_participant", "role"): {"agent", "collector", "subject", "place", "origin", "recipient", "witness", "institution", "co_participant"},
    ("research_question", "status"): {"open", "investigating", "answered", "deferred"},
    ("claim", "claim_type"): {"historical_fact", "scholarly_interpretation", "heritage_assessment", "legal_claim", "normative_recommendation"},
    ("claim", "verification_status"): {"Discovered", "Extracted", "Verified", "Partially_Verified", "Disputed", "Unverified", "Rejected"},
    ("claim", "evidence_level"): {f"E{i}" for i in range(1, 6)},
    ("claim", "scope"): {"collection", "object", "person", "institution", "event"},
}
FK_CHECKS = [
    ("relation endpoints", "SELECT from_entity_id, to_entity_id FROM relation"),
    ("event_participant.entity_id", "SELECT entity_id FROM event_participant"),
    ("event_participant.event_id", "SELECT event_id FROM event_participant"),
    ("claim_support claim/source", "SELECT claim_id, source_id FROM claim_support"),
    ("classification.entity_id", "SELECT entity_id FROM classification"),
    ("object.collection_id", "SELECT collection_id FROM heritage_object"),
    ("object collector/creator", "SELECT collector_id, creator_id FROM heritage_object"),
    ("object origin/current place", "SELECT origin_place_id, current_location_id FROM heritage_object"),
    ("collection.holding_institution", "SELECT holding_institution FROM collection"),
    ("institution.location_id", "SELECT location_id FROM institution"),
    ("place.parent_place_id", "SELECT parent_place_id FROM place"),
    ("relation.attested_by", "SELECT attested_by FROM relation"),
]
LEVELS = ("低", "中", "中高", "高")
SENSITIVE_TERMS = ("掠夺", "窃取", "殖民罪责", "殖民地", "压迫")
# 敏感性术语分组(只报位置供人工复核语境,不作自动判定;见 docs/RISK-ASSESSMENT.md §8)
SENSITIVE_CLASSES = {
    "A 战时/历史定性用语": ("在支", "敵性", "敌性", "伪满", "满洲国", "大東亜", "大东亚战争", "殖民罪责", "殖民地", "掠夺", "窃取",
                      "plunder", "looted"),
    "B 领土/主权相关表述": ("台湾", "台北", "Taiwan", "西藏", "Tibet", "新疆", "Xinjiang"),
    "C 归还/归属": ("归还", "repatriat"),
    "D 鸦片/战争贸易": ("鸦片", "opium"),
    "E 民族/宗教": ("瑶族", "Iu Mien", "藏传", "少数民族"),
    "F 个人数据(邮箱)": (r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",),
}
SENSITIVE_PATTERNS = {k: [re.compile(t) for t in v] for k, v in SENSITIVE_CLASSES.items()}


def empty(v):
    return v is None or (isinstance(v, str) and not v.strip())


def dist(cur, table, column):
    return cur.execute(f'SELECT "{column}", count(*) FROM "{table}" GROUP BY 1').fetchall()


def main():
    as_json = "--json" in sys.argv
    if not DB.exists():
        sys.exit("heritage.db 不存在:先运行 python load.py")
    con = sqlite3.connect(f"file:{DB}?mode=ro", uri=True)
    cur = con.cursor()
    hard, soft = [], []

    def h(ok, name, detail=""):
        if not ok:
            hard.append(f"{name}{': ' + detail if detail else ''}")

    def s(name, detail=""):
        soft.append(f"{name}{': ' + detail if detail else ''}")

    # ---- H0 事实源文件齐备 ----
    h(not MISSING, "H0 事实源文件缺失", MISSING)

    # ---- H1 来源必填(字典 §1 ★) ----
    for r in cur.execute("SELECT source_id, title, source_type, url, access_date, language FROM source"):
        miss = [n for n, v in zip(("title", "source_type", "url", "access_date", "language"), r[1:]) if empty(v)]
        if miss:
            h(False, "H1 来源必填缺失", f"{r[0]} 缺 {miss}")
        if not empty(r[4]) and not re.match(r"\d{4}-\d{2}-\d{2}", str(r[4])):
            h(False, "H1 access_date 非 YYYY-MM-DD", r[0])
        if not empty(r[5]) and not re.fullmatch(r"[a-z]{2}(?:\+[a-z]{2})*", str(r[5])):   # 单语或 ja+en 多语
            s("W 语言码非 ISO 639-1", f"{r[0]} = {r[5]}")
    # ---- H2 主张必填 + 证据链(字典 §5 ★、§7.2) ----
    for r in cur.execute("SELECT claim_id, claim_text, claim_type, verification_status, scope, evidence_level FROM claim"):
        cid = r[0]
        for n, v in zip(("claim_text", "claim_type", "verification_status", "scope"), r[1:5]):
            if empty(v):
                h(False, "H2 主张必填缺失", f"{cid} 缺 {n}")
        if r[3] in ("Verified", "Partially_Verified"):
            n = cur.execute("SELECT count(*) FROM claim_support WHERE claim_id=? AND direction='supports'", (cid,)).fetchone()[0]
            h(n > 0, "H2 已核实主张无证据链(§7.2 应拒收)", cid)
            h(not empty(r[5]), "H2 已核实主张无证据等级", cid)
        if empty(r[5]):
            s("W 主张未标证据等级", cid)
    # ---- H3 枚举 ----
    for (table, column), allowed in ENUM.items():
        bad = [(v, n) for v, n in dist(cur, table, column) if not empty(v) and v not in allowed]
        h(not bad, f"H3 枚举越界 {table}.{column}", str(bad))
    # ---- H4 外键 ----
    ent = {r[0] for r in cur.execute("SELECT entity_id FROM entity")}
    for label, sql in FK_CHECKS:
        dang = sorted({x for row in cur.execute(sql) for x in row if not empty(x) and x not in ent})
        h(not dang, f"H4 悬空引用 {label}", str(dang))
    # ---- H5 登记区 ↔ 库 覆盖 ----
    md = SRC_MD + CLM_MD + INP_MD + TEXT["seed.yaml"]
    reg_ids = set(re.findall(r"(?m)^#{2,3} (?:SRC|CLM)-\d{6}", md)) | set(re.findall(r"(?m)^\| (?:CLM|QST|PER|INS|PLC)-\d{6} \|", md))
    reg_ids = {re.search(r"[A-Z]+-\d{6}", x).group(0) for x in reg_ids} | set(re.findall(r"id: ((?:COL|OBJ|EVT|INS|PLC|PER)-\d{6})", md))
    h(reg_ids <= ent, "H5 登记区有而库中无", str(sorted(reg_ids - ent)))
    db_reg = {e for e in ent if e.split("-")[0] in ("SRC", "CLM", "QST", "PER", "INS", "PLC", "COL", "OBJ", "EVT")}
    h(db_reg <= reg_ids, "H5 库中有而登记区无", str(sorted(db_reg - reg_ids)))
    # ---- H6 敏感性筛查准入规则(CLM.md「敏感性筛查」表) ----
    screen = {}
    for header, rows in tables(CLM_MD):
        if header and header[0] == "方向" and "敏感性" in header:
            c_lv, c_ad = header.index("敏感性"), header.index("准入")
            for r in rows:
                m = re.match(r"(THS-\d+)", r[0])
                if m:
                    screen[m.group(1)] = (col(r, c_lv), col(r, c_ad))
    h(bool(screen), "H6 缺敏感性筛查表")
    for tid, (lv, ad) in screen.items():
        h(lv in LEVELS, "H6 敏感性等级不在词表", f"{tid} = {lv}")
        if lv in ("高", "中高"):
            h(ad == "不纳入", "H6 中高/高必须「不纳入」", f"{tid} = {ad}")
        elif lv == "中":
            h(ad.startswith("限定子课题"), "H6 中级必须「限定子课题」", f"{tid} = {ad}")
        elif lv == "低":
            h(ad.startswith("可作"), "H6 低级准入表述异常", f"{tid} = {ad}")
    thesis = TEXT["THESIS-DIRECTIONS.md"]
    mentioned = set(re.findall(r"THS-\d+", thesis))
    h(mentioned <= set(screen), "H6 论文方向文档引用了未定级的 THS", str(sorted(mentioned - set(screen))))
    banned = {t for t, (lv, _) in screen.items() if lv in ("高", "中高")}
    if mentioned & banned:
        s("W 论文方向文档提及「不纳入」的方向(须确认仅为排除性表述)", str(sorted(mentioned & banned)))
    if screen:
        s("I 敏感性筛查覆盖", f"{len(screen)} 个方向;不纳入 {len(banned)};限定子课题 "
                           f"{sum(1 for lv, _ in screen.values() if lv == '中')};可作主方向 "
                           f"{sum(1 for lv, _ in screen.values() if lv == '低')}")
    # ---- H7 模式版本(schema-evolution) ----
    versions = {r[0] for r in cur.execute("SELECT version FROM schema_meta")}
    h(SCHEMA_VERSION in versions, "H7 schema_meta 缺当前版本记录", SCHEMA_VERSION)
    for table in ("claim", "source", "claim_support"):
        bad = cur.execute(f"SELECT count(*) FROM {table} WHERE schema_version IS NULL OR schema_version<>?",
                          (SCHEMA_VERSION,)).fetchone()[0]
        h(bad == 0, f"H7 {table}.schema_version 不是当前版本", f"{bad} 行")
    # ---- H8 弃用 ID 不得再被使用(只能作为 alias_of 的起点出现) ----
    deprecated = {r[0] for r in cur.execute("SELECT from_entity_id FROM relation WHERE relation_type='alias_of'")}
    for label, sql in (
            ("event_participant", "SELECT entity_id FROM event_participant"),
            ("relation.to", "SELECT to_entity_id FROM relation"),
            ("relation 非重定向关系的起点", "SELECT from_entity_id FROM relation WHERE relation_type<>'alias_of'"),
            ("collection.holding_institution", "SELECT holding_institution FROM collection"),
            ("object.holder", "SELECT current_location_id FROM heritage_object"),
            ("object.collection_id", "SELECT collection_id FROM heritage_object"),
            ("institution.location_id", "SELECT location_id FROM institution"),
            ("place.parent_place_id", "SELECT parent_place_id FROM place")):
        used = sorted({x for (x,) in cur.execute(sql) if x in deprecated})
        h(not used, f"H8 弃用 ID 仍被使用于 {label}", str(used))

    # ---- 软警告:尚未做到的事 ----
    one = lambda sql: cur.execute(sql).fetchone()[0]
    tot = one("SELECT count(*) FROM claim_support")
    s("W 证据链无原文引述(quote)", f"{one('SELECT count(*) FROM claim_support WHERE quote IS NULL OR length(trim(quote))=0')} / {tot} 条 —— 待回原文补引文与页码")
    s("W 证据链无定位(span)", f"{one('SELECT count(*) FROM claim_support WHERE span IS NULL OR length(trim(span))=0')} / {tot} 条")
    s("W 主张未做反向证据检索(contradiction_notes 空)",
      f"{one('SELECT count(*) FROM claim WHERE contradiction_notes IS NULL OR length(trim(contradiction_notes))=0')} 条")
    s("W 主张人工复核未记录(checked_by 为 agent)",
      f"{one('SELECT count(*) FROM claim WHERE checked_by IS NOT NULL')} 条已登记;0 条经人工复核")
    s("W 来源独立性未评估(independence 空)", f"{one('SELECT count(*) FROM claim_support WHERE independence IS NULL')} / {tot} 条")
    s("W 多语言名称表(entity_name)为空", "名称仍以「EN / SV / ZH」字符串存于 preferred_name")
    for t in ("person", "institution", "place"):
        n, f = cur.execute(f"SELECT count(*), sum(case when authority_id is not null and length(authority_id)>0 then 1 else 0 end) FROM {t}").fetchone()
        s(f"W {t} 缺权威 ID", f"{n - (f or 0)} / {n}")
    s("W 事件缺结构化日期(earliest/latest/precision)",
      f"{one('SELECT count(*) FROM event WHERE precision IS NULL OR length(precision)=0')} / {one('SELECT count(*) FROM event')}")
    s("W 来源缺权利说明(rights)", f"{one('SELECT count(*) FROM source WHERE rights IS NULL OR length(trim(rights))=0')} 条")
    s("I 来源使用许可未查明(license 空;权限三枚举默认 unknown)", f"{one('SELECT count(*) FROM source WHERE license IS NULL OR length(trim(license))=0')} / {one('SELECT count(*) FROM source')} 条")
    s("I 已弃用 ID(仅作重定向,保持可解析)", f"{len(deprecated)} 个" + (f": {sorted(deprecated)}" if deprecated else ""))
    for pfx, label in (("CLM", "主张"), ("INS", "机构"), ("PER", "人物"), ("PLC", "地点")):
        n = one(f"SELECT count(*) FROM entity WHERE entity_type='{pfx}' AND entity_id NOT IN (SELECT entity_id FROM classification)")
        if n:
            s(f"W {label}未挂类目", f"{n} 个")
    iso = one("SELECT count(*) FROM entity WHERE entity_type NOT IN ('CLM','QST','SRC') AND entity_id NOT IN "
              "(SELECT from_entity_id FROM relation UNION SELECT to_entity_id FROM relation UNION SELECT entity_id FROM event_participant)")
    s("W 实体无实体级关系(图谱孤立点,不含来源/主张)", f"{iso} 个")
    pend = len(re.findall(r"待核|待读|检索级|待查|待确认", CLM_MD + SRC_MD + INP_MD))
    s("I 登记区待办标记(待核/待读/检索级/待查/待确认)", f"{pend} 处")
    hits, sensitive_hits = [], {}
    for p in sorted(DOCS.glob("*.md")) + sorted(REG.glob("*.md")):
        if p.name == "RISK-ASSESSMENT.md":          # 评估文件本身必然列举这些词,不作扫描对象
            continue
        rel = p.relative_to(ROOT).as_posix()
        for ln, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
            if any(t in line for t in SENSITIVE_TERMS):
                hits.append(f"{rel}:{ln}")
            for cls, pats in SENSITIVE_PATTERNS.items():
                found = sorted({m.group(0) for pat in pats for m in pat.finditer(line)})
                if found:
                    sensitive_hits.setdefault(cls, []).append({"at": f"{rel}:{ln}", "terms": found})
    s("I 敏感性术语出现位置(供人工复核语境)", f"{len(hits)} 处" + (f",如 {hits[:4]}" if hits else ""))
    for cls, rows in sensitive_hits.items():
        s(f"I 敏感性术语 · {cls}", f"{len(rows)} 行,如 " + ", ".join(f"{r['at']}({'/'.join(r['terms'][:3])})" for r in rows[:3]))

    con.close()
    ok = not hard
    if as_json:
        print(json.dumps({"ok": ok, "hard": hard, "soft": soft, "screen": screen, "sensitive_hits": sensitive_hits},
                         ensure_ascii=False, indent=1))
    else:
        print(f"validate: {'PASS' if ok else 'FAIL'}  (hard failures: {len(hard)}; soft warnings: {len(soft)})")
        for x in hard:
            print(f"  [HARD] {x}")
        for x in soft:
            print(f"  [soft] {x}")
        if not ok:
            print("  → 修复事实源(registry / seed.yaml)后重跑 load.py;不得发布。")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    main()
