#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Past & Pieces · loader: registry Markdown + seed.yaml -> heritage.db (idempotent rebuild).

架构(M2.12): registry Markdown 与 seed.yaml 是**单一事实源**;本库是**可重建的派生层**。
任何更新 = 改事实源 + 重跑本脚本;不要手改 heritage.db。
用法: python load.py [--db PATH]      入库后必跑硬门: python validate.py

v0.2(2026-12-28)· 登记区写了的信息不再丢失:
  - 来源:拆分合并格「开放 · access_date … · evidence_level …」;读 source_category;摘要入 content_summary
  - 主张:支持证据按来源逐条建证据链并取原文引述(quote);表格行同样建证据链;读 claim_type / scope / 核查记录
         (来自 seed.yaml 的 claim_meta / registry_meta);「Verified(大部分/核心/部分)」按状态机记为 Partially_Verified
  - 机构·人物·地点:按表头读全部列(类型→枚举、相关专题→类目挂接、依据→source_refs、生卒、角色)

v0.3(2026-12-29,schema-evolution 迁移;记录见 schema_meta 表与 schema.sql 头部):
  - 来源增权利与保存字段(copyright_holder / license / download·display·ai_training_permitted / file_checksum / file_location / last_checked_at)
  - claim / claim_support / source 记录 schema_version;整库写入 schema_meta 版本历史
  - 弃用 ID 机制:seed.yaml 中 type=alias_of 的关系即「重定向声明」——旧 ID 保留可解析、描述标注「已弃用」、类目转给规范 ID
  - 宗教类目码 REL-* 改为 RLG-*(与关系 ID REL-0000xx 解除前缀冲突);event_type += designation;institution_type += company
"""
import difflib
import json
import re
import sqlite3
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DB = Path(__file__).parent / "heritage.db"
SCHEMA = Path(__file__).parent / "schema.sql"
SEED = Path(__file__).parent / "seed.yaml"
REG = ROOT / "sources-archives" / "registry"

SCHEMA_VERSION = "0.3"   # 与 schema.sql 头部迁移记录、02-data-dictionary.md 的版本一致
SCHEMA_HISTORY = (
    ("0.1", "2026-12-27", "首建:DB01–DB05 + NAM + classification + FTS"),
    ("0.2", "2026-12-28", "source.access_status += unknown;加载器 v0.2(登记区信息不再丢失)"),
    ("0.3", "2026-12-29", "source 权利与保存字段;schema_version;schema_meta;event_type += designation;"
                         "institution_type += company;宗教类目 REL-* -> RLG-*;independence 三态;弃用 ID(alias_of)"),
)

# 登记区字段名 -> 数据库列名(02-data-dictionary.md §1)
FIELD_KEYS = {
    "title": "title", "original_title": "original_title", "creator": "creator",
    "source_category": "source_category", "source_type": "source_type",
    "publication_date": "publication_date", "historical_period": "historical_period",
    "language": "language", "repository": "repository", "identifier": "identifier",
    "url": "url", "access_status": "access_status", "access_date": "access_date",
    "content_summary": "content_summary", "rights": "rights",
    "evidence_level": "evidence_level", "verification_status": "verification_status",
    "reliability_notes": "reliability_notes",
    "copyright_holder": "copyright_holder", "license": "license",
    "download_permitted": "download_permitted", "display_permitted": "display_permitted",
    "ai_training_permitted": "ai_training_permitted", "file_checksum": "file_checksum",
    "file_location": "file_location", "last_checked_at": "last_checked_at",
}
ACCESS_ENUM = (("开放", "open"), ("open", "open"), ("限制", "restricted"), ("restricted", "restricted"),
               ("需申请", "by_request"), ("by_request", "by_request"), ("未数字化", "not_digitized"),
               ("unknown", "unknown"), ("未打开", "unknown"))
STATUS_TOKEN = re.compile(
    r"\**\s*(Partially\s+Verified|Verified|Unverified|Extracted|Disputed|Rejected)"
    r"\s*(?:[（(]\s*([^）)]{1,16}?)\s*[）)])?\s*\**", re.I)
SRC_TOKEN = re.compile(r"SRC-(\d{6})((?:/\d{6})*)")
QUOTE = re.compile(r"「(.+?)」", re.S)
CLASS_TOKEN = re.compile(
    r"\b(CS\d{2}(?:-[A-Z])?|CLS-[A-H]|BLK-\d{2}|RLG-(?:BUD|DAO|OTH)(?:-\d{2})?|PERIOD-[0-9A-Z]+|P0[1-6])\b")


def warn(msg):
    print(f"  [warn] {msg}", file=sys.stderr)


# ---------- generic markdown helpers ----------

def cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def tables(text):
    """yield (header_cells, [row_cells, ...]) for every markdown table in `text`."""
    lines = text.splitlines()
    i = 0
    while i < len(lines):
        if (lines[i].lstrip().startswith("|") and i + 1 < len(lines)
                and re.match(r"^\s*\|[\s:\-|]+\|\s*$", lines[i + 1])):
            header, rows, j = cells(lines[i]), [], i + 2
            while j < len(lines) and lines[j].lstrip().startswith("|"):
                rows.append(cells(lines[j]))
                j += 1
            yield header, rows
            i = j
        else:
            i += 1


def hidx(header, *keys):
    for i, h in enumerate(header):
        if any(k in h for k in keys):
            return i
    return None


def col(row, i):
    return row[i] if i is not None and i < len(row) else ""


def fold(s):
    s = unicodedata.normalize("NFKD", s or "")
    return re.sub(r"[^a-z0-9 ]", "", "".join(ch for ch in s if not unicodedata.combining(ch)).lower()).strip()


# ---------- status / evidence parsing ----------

def parse_status(cell):
    """'**Verified(大部分)**(E3,SRC-…)' -> (Partially_Verified, E3). 带限定的 Verified 按状态机记为部分核实。"""
    m = STATUS_TOKEN.search(cell or "")
    if not m:
        return None, None
    tok = re.sub(r"\s+", "_", m.group(1).title())
    if tok == "Verified" and re.search(r"大部分|核心|部分", m.group(2) or ""):
        tok = "Partially_Verified"
    em = re.search(r"E([1-5])", cell[m.end():])
    return tok, ("E" + em.group(1) if em else None)


def ev_dir(status):
    """证据方向随主张状态走:未核实主张所附来源只是「已定位的语境」,不记为 supports。"""
    return "supports" if status in ("Verified", "Partially_Verified") else "context"


def quote_matches_lang(quote, lang):
    """「…」在登记区既用于原文引述,也用于中文强调;只有与来源语言文字一致的才算引文。
    来源可登记多语(如 ja+en:目录日文、所收文件英文),引文与其中任一语言一致即可。"""
    q = quote or ""
    for part in re.split(r"[+/]", lang or ""):
        if part in ("zh", "ja"):
            if re.search(r"[\u4e00-\u9fff]", q):
                return True
        elif part == "und" or not part:
            return True                          # 来源语言未定:保持原样,由 validate 报出
        elif re.search(r"[A-Za-zÅÄÖåäöÉéÈèÜüß]{3,}", q):   # en / sv / de / fr … 拉丁字母来源
            return True
    return False


def add_supports(supports, cid, cell, status="Verified", direction=None, src_lang=None):
    """来源提及 -> 证据链。原文引述只在该段恰有一个来源、且文字与来源语言一致时归给该来源(不替来源发明引文)。"""
    if not cell:
        return
    direction = direction or ev_dir(status)
    src_lang = src_lang or {}
    ms = list(SRC_TOKEN.finditer(cell))
    for k, m in enumerate(ms):
        ids = [m.group(1)] + m.group(2).split("/")[1:]
        tail = cell[m.end(): ms[k + 1].start() if k + 1 < len(ms) else len(cell)]
        q = next((x for x in QUOTE.finditer(tail)
                  if quote_matches_lang(x.group(1), src_lang.get("SRC-" + ids[0]))), None)
        quote = q.group(1).strip() if (q and len(ids) == 1) else ""
        for sid in ids:
            supports.append({"support_id": f"SUP-{cid[4:]}-{sid}", "claim_id": cid,
                             "source_id": "SRC-" + sid, "quote": quote, "direction": direction})


# ---------- registry parsers ----------

def parse_src_md(text):
    out = []
    sections = re.split(r"^#{2,3}\s+(SRC-\d{6})\s*·", text, flags=re.M)
    for i in range(1, len(sections), 2):
        sid, body = sections[i], sections[i + 1]
        title_line = body.splitlines()[0].strip() if body.splitlines() else ""
        rec = {"source_id": sid, "title": title_line or sid}
        for header, rows in tables(body):
            if not header or header[0] != "字段":
                continue
            for r in rows:
                if len(r) < 2:
                    continue
                k = re.sub(r"\s+", "_", r[0].strip().lower())
                v = r[1].strip()
                if k in FIELD_KEYS and not rec.get(FIELD_KEYS[k]):
                    rec[FIELD_KEYS[k]] = v
        # 合并格:开放 · access_date 2026-12-27 · rights © UU · evidence_level **E3**
        packed = rec.pop("access_status", "")
        if "·" in packed:
            for part in re.split(r"\s*·\s*", packed):
                m = re.match(r"(access_date|rights|evidence_level|access_status)\s*:?\s*(.*)", part.strip(), re.I)
                if m:
                    rec.setdefault(m.group(1).lower(), m.group(2).strip())
                else:
                    rec.setdefault("access_status", part.strip())
        else:
            rec["access_status"] = packed
        for key in ("evidence_level", "rights"):
            if rec.get(key):
                rec[key] = rec[key].replace("**", "").strip()
        m = re.match(r"E([1-5])\b", rec.get("evidence_level", "") or "")
        if m:
            rec["evidence_level"] = "E" + m.group(1)
        # access_status -> 枚举词表(02 §6)
        raw = rec.get("access_status", "")
        rec["access_status"] = next((enum for zh, enum in ACCESS_ENUM if raw.lower().startswith(zh.lower())), raw)
        # source_category:取 S 码;缺行时从 source_type 里已写的 S 码推断
        m = re.match(r"(S0[1-8])", rec.get("source_category", "") or "")
        if m:
            rec["source_category"] = m.group(1)
        else:
            m = re.search(r"\bS0([1-8])\b", rec.get("source_type", "") or "")
            rec["source_category"] = "S0" + m.group(1) if m else None
        # language:取首字母对的 ISO 639-1 码(多语以 + 相连,如 ja+en);备注留在原行
        m = re.match(r"([a-z]{2}(?:\s*\+\s*[a-z]{2})*)\b", rec.get("language", "") or "")
        rec["language"] = m.group(1) if m else (rec.get("language") or None)
        # publication_date -> 模糊日期三件套(只处理可机械解析的 YYYY / YYYY-MM-DD)
        pd = rec.get("publication_date", "") or ""
        if re.fullmatch(r"\d{4}-\d{2}-\d{2}", pd):
            rec.update(pub_earliest=pd, pub_latest=pd, pub_precision="day")
        elif re.fullmatch(r"\d{4}", pd):
            rec.update(pub_earliest=pd, pub_latest=pd, pub_precision="year")
        # 内容摘要(项目符号并入一行)
        m = re.search(r"\*\*内容摘要[^*]*\*\*[:：]?\s*(.*?)(?=\n\n#{2,3}\s|\Z)", body, re.S)
        if m and not rec.get("content_summary"):
            rec["content_summary"] = re.sub(r"\s*\n\s*[-•]\s*", " ; ", m.group(1)).strip(" ;")
        out.append(rec)
    return out


def parse_clm_md(text, src_lang=None):
    src_lang = src_lang or {}
    claims, supports, by_id = [], [], {}
    # ---- 字段表形式:## CLM-000001 · … + | 字段 | 值 | ----
    sections = re.split(r"^#{2,3}\s+(CLM-\d{6})\s*·", text, flags=re.M)
    for i in range(1, len(sections), 2):
        cid, body = sections[i], sections[i + 1]
        title_line = body.splitlines()[0].strip() if body.splitlines() else ""
        rec = {"claim_id": cid, "claim_text": title_line or cid, "_status_cell": ""}
        for header, rows in tables(body):
            if not header or header[0] != "字段":
                continue
            for r in rows:
                if len(r) < 2:
                    continue
                k, v = r[0].strip(), r[1].strip()
                if k in ("claim", "主张") and len(v) > len(rec["claim_text"]):
                    rec["claim_text"] = v
                elif "支持证据" in k:
                    rec["_evidence"] = v
                elif k == "状态":
                    rec["_status_cell"] = v
                elif "相反证据" in k or "争议" in k:
                    rec["contradiction_notes"] = v
                elif "未决" in k:
                    rec["next_step"] = v
                elif "证据等级" in k or k.lower() == "evidence_level":
                    rec["_level_row"] = v
                elif k.lower() in ("claim_type", "scope", "checked_by", "checked_at"):
                    rec[k.lower()] = v
        claims.append(rec)
    # ---- 表格行形式:| CLM-xxxxxx | 主张 | 状态与证据 |(列义取自表头) ----
    for header, rows in tables(text):
        if not header or not re.search(r"编号", header[0]):
            continue
        c_claim = hidx(header, "主张", "线索")
        c_status = hidx(header, "状态", "待核实点")
        c_next = hidx(header, "下一步")
        c_origin = hidx(header, "出处")
        for r in rows:
            if not r or not re.fullmatch(r"CLM-\d{6}", r[0]):
                continue
            rec = {"claim_id": r[0], "claim_text": col(r, c_claim) or r[0], "_status_cell": col(r, c_status),
                   "_flat": True}
            if col(r, c_next):
                rec["next_step"] = col(r, c_next)
            if col(r, c_origin):
                rec["next_step"] = f"出处: {col(r, c_origin)}"
            claims.append(rec)
    # ---- 状态 / 证据等级 / 证据链 ----
    for rec in claims:
        rec["verification_status"], rec["evidence_level"] = parse_status(rec.pop("_status_cell", ""))
        if not rec.get("evidence_level") and rec.get("_level_row"):
            m = re.search(r"E([1-5])", rec["_level_row"])
            rec["evidence_level"] = "E" + m.group(1) if m else None
        rec.pop("_level_row", None)
        add_supports(supports, rec["claim_id"], rec.pop("_evidence", None), rec["verification_status"],
                     src_lang=src_lang)
        by_id[rec["claim_id"]] = rec
    # 表格行的来源写在状态格里:回到原始表格逐行取
    for header, rows in tables(text):
        if not header or not re.search(r"编号", header[0]):
            continue
        c_status = hidx(header, "状态", "待核实点")
        for r in rows:
            if r and r[0] in by_id and by_id[r[0]].get("_flat"):
                add_supports(supports, r[0], col(r, c_status), by_id[r[0]]["verification_status"], src_lang=src_lang)
    for rec in claims:
        rec.pop("_flat", None)
        if rec.get("contradiction_notes"):
            add_supports(supports, rec["claim_id"], rec["contradiction_notes"], direction="contradicts", src_lang=src_lang)
    # ---- 研究问题:| QST-xxxxxx | 问题 | 来源/状态 | ----
    questions = []
    for header, rows in tables(text):
        if not header or not re.search(r"QST", header[0]):
            continue
        c_q = hidx(header, "问题")
        c_s = hidx(header, "状态")
        c_src = hidx(header, "来源")
        for r in rows:
            if not r or not re.fullmatch(r"QST-\d{6}", r[0]):
                continue
            qtext = col(r, c_q)
            src_cell = col(r, c_src)
            status = col(r, c_s) if c_s is not None else ""
            if not status and src_cell.lower() in ("open", "investigating", "answered", "deferred"):
                status, src_cell = src_cell, ""
            related = sorted(set(re.findall(r"CLM-\d{6}", qtext + " " + src_cell)))
            sm = re.search(r"SRC-\d{6}", qtext + " " + src_cell)
            questions.append({"question_id": r[0], "question_text": qtext,
                              "status": status or "open", "related_claims": related or None,
                              "source_id": sm.group(0) if sm else None})
    # 无表头的登记行(如「研究问题新增」小节):逐行兜底,避免漏登记
    seen = {x["question_id"] for x in questions}
    for m in re.finditer(r"^\|\s*(QST-\d{6})\s*\|\s*(.*?)\s*\|\s*([a-z]+)\s*\|\s*$", text, flags=re.M):
        if m.group(1) not in seen:
            seen.add(m.group(1))
            sm = re.search(r"SRC-\d{6}", m.group(2))
            questions.append({"question_id": m.group(1), "question_text": m.group(2), "status": m.group(3),
                              "related_claims": sorted(set(re.findall(r"CLM-\d{6}", m.group(2)))) or None,
                              "source_id": sm.group(0) if sm else None})
    return claims, supports, questions


def parse_insper_md(text):
    people, insts, places = [], [], []

    def inst_type(t):
        for key, val in (("博物馆", "museum"), ("图书馆", "library"), ("大学", "university"),
                         ("档案", "archive"), ("科研", "research"), ("国际", "international"),
                         ("政府", "government")):
            if key in t:
                return val
        return "other"

    def place_type(t):
        for key, val in (("遗址", "site"), ("城市", "city"), ("建筑", "building"), ("宫", "building"),
                         ("地质公园", "geopark"), ("地区", "region"), ("省", "region"), ("国家", "country")):
            if key in t:
                return val
        return "other"

    def years(s):
        m = re.search(r"(\d{4})\s*[–-]\s*(\d{4})", s or "")
        return (m.group(1), m.group(2)) if m else (None, None)

    for header, rows in tables(text):
        if not header or header[0] != "ID":
            continue
        c_type, c_birth = hidx(header, "类型"), hidx(header, "生卒")
        c_role = hidx(header, "角色", "作用", "备注")
        c_topic, c_src = hidx(header, "专题"), hidx(header, "依据", "官网")
        for r in rows:
            if len(r) < 2 or not re.fullmatch(r"(PER|INS|PLC)-\d{6}", r[0]):
                continue
            eid, name = r[0], r[1]
            prefix = eid[:3]
            srcs = sorted(set("SRC-" + m.group(1) for m in SRC_TOKEN.finditer(col(r, c_src))))
            codes = CLASS_TOKEN.findall(col(r, c_topic) or "")
            b, d = years(col(r, c_birth))
            if prefix == "PER":
                role = col(r, c_role)
                people.append({"person_id": eid, "preferred_name": name, "birth_earliest": b, "death_latest": d,
                               "occupation": re.split(r"[;(;;]", role)[0].strip()[:60] if role else None,
                               "biography_note": role or None, "_classes": codes,
                               "source_refs": srcs or None})
            elif prefix == "INS":
                t = col(r, c_type)
                fm = re.search(r"\d{4} 年成立", t)
                insts.append({"institution_id": eid, "official_name": name, "institution_type": inst_type(t),
                              "_type_raw": t, "_role": col(r, c_role), "_classes": codes, "source_refs": srcs or None,
                              "founded_period": fm.group(0) if fm else None})
            else:
                t = col(r, c_type)
                places.append({"place_id": eid, "place_name": name, "place_type": place_type(t),
                               "_type_raw": t, "_classes": codes, "source_refs": srcs or None})
    # 生卒年核实表:| 人物 | 生卒 | Wikidata QID |(权威优先,覆盖登记行的「待核」年份)
    for header, rows in tables(text):
        if not header or "Wikidata" not in " ".join(header):
            continue
        for r in rows:
            if len(r) < 3 or not re.match(r"Q\d+", r[2].strip()):
                continue
            nm = fold(r[0].split(" / ")[0])
            best, ratio = None, 0.0
            for p in people:
                k = fold(p["preferred_name"].split(" / ")[0])
                s = 1.0 if k == nm else difflib.SequenceMatcher(None, k, nm).ratio()
                if s > ratio:
                    best, ratio = p, s
            if best and ratio >= 0.8:
                b, d = years(r[1])
                best.update(birth_earliest=b, birth_latest=b, death_earliest=d, death_latest=d,
                            authority_id=r[2].strip())
    return people, insts, places


def parse_seed_yaml():
    import yaml
    return yaml.safe_load(SEED.read_text(encoding="utf-8")) or {}


# ---------- db build ----------

def build(conn, srcs, claims, supports, questions, people, insts, places, seed):
    c = conn.cursor()
    c.execute("BEGIN")
    # 弃用 ID(seed.yaml 中 type=alias_of 的关系 = 重定向声明):旧 ID 保留可解析,类目转给规范 ID
    alias = {r["from"]: r["to"] for r in seed.get("relations", []) if r.get("type") == "alias_of"}
    moved = {}

    def put_entity(eid, etype, name, desc=None, srcs=None):
        c.execute("INSERT INTO entity(entity_id, entity_type, preferred_name, description, source_refs)"
                  " VALUES(?,?,?,?,?)", (eid, etype, name, desc,
                                          json.dumps(srcs, ensure_ascii=False) if srcs else None))

    def deprecate(eid, desc, codes):
        if eid in alias:
            moved[eid] = (alias[eid], codes)
            return f"[已弃用 · 重定向 → {alias[eid]}] " + (desc or ""), []
        return desc, codes

    def cls(eid, codes):
        for code in codes:
            scheme = code.split("-")[0]
            c.execute("INSERT OR IGNORE INTO classification VALUES(?,?,?)", (eid, scheme, code))

    # ---- DB01 来源 ----
    for s in srcs:
        put_entity(s["source_id"], "SRC", s.get("title", s["source_id"]), s.get("content_summary"))
        perm = lambda k: s.get(k) or "unknown"   # 权利三枚举:未查明即 unknown,不留空
        c.execute(
            "INSERT INTO source(source_id,title,original_title,creator,source_category,source_type,publication_date,"
            "pub_earliest,pub_latest,pub_precision,historical_period,language,repository,collection_id,identifier,url,"
            "access_status,access_date,content_summary,rights,evidence_level,verification_status,reliability_notes,"
            "copyright_holder,license,download_permitted,display_permitted,ai_training_permitted,file_checksum,"
            "file_location,last_checked_at,schema_version) VALUES (" + ",".join("?" * 32) + ")",
            (s["source_id"], s.get("title", ""), s.get("original_title"), s.get("creator"),
             s.get("source_category"), s.get("source_type"), s.get("publication_date"),
             s.get("pub_earliest"), s.get("pub_latest"), s.get("pub_precision"),
             s.get("historical_period"), s.get("language"), s.get("repository"), None,
             s.get("identifier"), s.get("url"), s.get("access_status"), s.get("access_date"),
             s.get("content_summary"), s.get("rights"), s.get("evidence_level"),
             s.get("verification_status"), s.get("reliability_notes"),
             s.get("copyright_holder"), s.get("license"), perm("download_permitted"), perm("display_permitted"),
             perm("ai_training_permitted"), s.get("file_checksum"), s.get("file_location"),
             s.get("last_checked_at"), SCHEMA_VERSION))
    # ---- DB05 主张 / 证据链 / 问题 ----
    claim_meta = seed.get("claim_meta", {})
    reg_meta = seed.get("registry_meta", {}).get("claims", {})
    for cl in claims:
        meta = claim_meta.get(cl["claim_id"], {})
        put_entity(cl["claim_id"], "CLM", (cl.get("claim_text") or cl["claim_id"])[:120], cl.get("claim_text"))
        c.execute("INSERT INTO claim(claim_id,claim_text,claim_type,verification_status,evidence_level,scope,"
                  "contradiction_notes,checked_by,checked_at,next_step,schema_version) VALUES(?,?,?,?,?,?,?,?,?,?,?)",
                  (cl["claim_id"], cl.get("claim_text", ""),
                   cl.get("claim_type") or meta.get("claim_type") or reg_meta.get("claim_type"),
                   cl.get("verification_status"), cl.get("evidence_level"),
                   cl.get("scope") or meta.get("scope"), cl.get("contradiction_notes"),
                   cl.get("checked_by") or meta.get("checked_by") or reg_meta.get("checked_by"),
                   cl.get("checked_at") or meta.get("checked_at") or reg_meta.get("checked_at"),
                   cl.get("next_step"), SCHEMA_VERSION))
    for sp in supports:
        c.execute("INSERT OR IGNORE INTO claim_support(support_id,claim_id,source_id,quote,span,direction,independence,"
                  "schema_version) VALUES(?,?,?,?,?,?,?,?)",
                  (sp["support_id"], sp["claim_id"], sp["source_id"], sp.get("quote") or "",
                   sp.get("span"), sp["direction"], None, SCHEMA_VERSION))
    for q in questions:
        put_entity(q["question_id"], "QST", q["question_text"][:120], q["question_text"])
        c.execute("INSERT INTO research_question VALUES(?,?,?,?,?,?)",
                  (q["question_id"], q["question_text"], q["status"],
                   json.dumps(q["related_claims"], ensure_ascii=False) if q.get("related_claims") else None,
                   None, q.get("source_id")))
    # ---- DB03 人物 / 机构 / 地点(登记区) ----
    for p in people:
        put_entity(p["person_id"], "PER", p["preferred_name"], p.get("biography_note"), p.get("source_refs"))
        c.execute("INSERT INTO person VALUES(?,?,?,?,?,?,?,?,?,?)",
                  (p["person_id"], p["preferred_name"], p.get("birth_earliest"), p.get("birth_latest"),
                   p.get("death_earliest"), p.get("death_latest"), p.get("occupation"),
                   p.get("biography_note"), p.get("authority_id"), json.dumps(p["source_refs"], ensure_ascii=False)
                   if p.get("source_refs") else None))
        cls(p["person_id"], p.get("_classes", []))
    for i in insts:
        desc = " ; ".join(x for x in (i.get("_type_raw"), i.get("_role")) if x)
        desc, codes = deprecate(i["institution_id"], desc, i.get("_classes", []))
        put_entity(i["institution_id"], "INS", i["official_name"], desc, i.get("source_refs"))
        c.execute("INSERT OR IGNORE INTO institution VALUES(?,?,?,?,?,?,?)",
                  (i["institution_id"], i["official_name"], i.get("institution_type"), None,
                   i.get("founded_period"), None,
                   json.dumps(i["source_refs"], ensure_ascii=False) if i.get("source_refs") else None))
        cls(i["institution_id"], codes)
    for pl in places:
        desc, codes = deprecate(pl["place_id"], pl.get("_type_raw"), pl.get("_classes", []))
        put_entity(pl["place_id"], "PLC", pl["place_name"], desc, pl.get("source_refs"))
        c.execute("INSERT OR IGNORE INTO place VALUES(?,?,?,?,?,?,?)",
                  (pl["place_id"], pl["place_name"], pl.get("place_type"), None, None, None,
                   json.dumps(pl["source_refs"], ensure_ascii=False) if pl.get("source_refs") else None))
        cls(pl["place_id"], codes)
    # ---- seed: collections / objects / places / institutions / events / relations / classes ----
    for col in seed.get("collections", []):
        put_entity(col["id"], "COL", col.get("en") or col["name"], col.get("size"), col.get("srcs"))
        c.execute("INSERT INTO collection VALUES(?,?,?,?,?,?,?,?,?)",
                  (col["id"], col["name"], col.get("holder"), col.get("type"),
                   col.get("size"), col.get("formation"), col.get("legal"),
                   " ; ".join(f"{k}: {v}" for k, v in col.items() if k in ("subtype", "note")),
                   json.dumps(col.get("srcs", []), ensure_ascii=False)))
        cls(col["id"], col.get("classes", []))
    for o in seed.get("objects", []):
        put_entity(o["id"], "OBJ", o["name"], o.get("significance"), o.get("srcs"))
        c.execute("INSERT INTO heritage_object VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                  (o["id"], o["name"], None, o.get("type"), None, o.get("period"),
                   None, o.get("holder"), o.get("collection"), None, None,
                   None, None, None,
                   " ; ".join(f"{k}: {v}" for k, v in o.items() if k in ("subtype", "note")),
                   o.get("significance"), json.dumps(o.get("srcs", []), ensure_ascii=False)))
        cls(o["id"], o.get("classes", []))
    for pl in seed.get("places", []):
        put_entity(pl["id"], "PLC", pl["name"], None, pl.get("srcs"))
        c.execute("INSERT OR IGNORE INTO place VALUES(?,?,?,?,?,?,?)",
                  (pl["id"], pl["name"], pl.get("type"), None, pl.get("parent"), None,
                   json.dumps(pl.get("srcs", []), ensure_ascii=False)))
        cls(pl["id"], pl.get("classes", []))
    for i in seed.get("institutions", []):
        put_entity(i["id"], "INS", i["name"],
                   " ; ".join(f"{k}: {v}" for k, v in i.items() if k in ("subtype", "note")) or i.get("type"),
                   i.get("srcs"))
        c.execute("INSERT OR IGNORE INTO institution VALUES(?,?,?,?,?,?,?)",
                  (i["id"], i["name"], i.get("type"), None, i.get("founded"), None,
                   json.dumps(i.get("srcs", []), ensure_ascii=False)))
        cls(i["id"], i.get("classes", []))
    for ev in seed.get("events", []):
        put_entity(ev["id"], "EVT", ev["name"], ev.get("period"), ev.get("srcs"))
        c.execute("INSERT INTO event VALUES(?,?,?,?,?,?,?,?,?)",
                  (ev["id"], ev.get("type"), ev["name"], ev.get("period"),
                   ev.get("earliest"), ev.get("latest"), ev.get("precision"),
                   " ; ".join(f"{k}: {v}" for k, v in ev.items() if k in ("subtype", "note")),
                   json.dumps(ev.get("srcs", []), ensure_ascii=False)))
        for p in ev.get("parts", []):
            c.execute("INSERT INTO event_participant(event_id, entity_id, role) VALUES(?,?,?)",
                      (ev["id"], p["e"], p["r"]))
        cls(ev["id"], ev.get("classes", []))
    for r in seed.get("relations", []):
        c.execute("INSERT INTO relation VALUES(?,?,?,?,?)",
                  (r["id"], r["from"], r["to"], r["type"], r.get("att")))
    # 弃用 ID 的类目转给规范 ID(此时全部实体已入库)
    for old, (new, codes) in moved.items():
        cls(new, codes)
    # ---- 模式版本历史(schema-evolution) ----
    c.executemany("INSERT OR REPLACE INTO schema_meta VALUES(?,?,?)", SCHEMA_HISTORY)
    # ---- 类目挂接补全:来源挂综合类 CS00;主张/机构/人物/地点在登记区无类目时保持空(由 validate 报告) ----
    for s in srcs:
        c.execute("INSERT OR IGNORE INTO classification VALUES(?,?,?)", (s["source_id"], "CS00", "CS00"))
    c.execute("COMMIT")


def rebuild_fts(conn):
    c = conn.cursor()
    c.execute("INSERT INTO claim_fts(rowid, claim_text) SELECT rowid, claim_text FROM claim")
    c.execute("INSERT INTO source_fts(rowid, title, content_summary) "
              "SELECT rowid, title, ifnull(content_summary,'') FROM source")
    c.execute("INSERT INTO entity_fts(rowid, preferred_name) SELECT rowid, preferred_name FROM entity")
    conn.commit()


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    if DB.exists():
        DB.unlink()  # 派生层:整库重建,幂等(M2.12/M0.7)
    conn = sqlite3.connect(DB)
    conn.executescript(SCHEMA.read_text(encoding="utf-8"))
    conn.commit()
    src_text = (REG / "SRC.md").read_text(encoding="utf-8")
    clm_text = (REG / "CLM.md").read_text(encoding="utf-8")
    inp_text = (REG / "INS-PER.md").read_text(encoding="utf-8")
    srcs = parse_src_md(src_text)
    claims, supports, questions = parse_clm_md(
        clm_text, src_lang={s["source_id"]: s.get("language") for s in srcs})
    people, insts, places = parse_insper_md(inp_text)
    seed = parse_seed_yaml()
    build(conn, srcs, claims, supports, questions, people, insts, places, seed)
    rebuild_fts(conn)
    c = conn.cursor()

    def n(t):
        return c.execute(f"SELECT count(*) FROM {t}").fetchone()[0]

    print(f"== heritage.db rebuilt: {DB}")
    print(f"   sources={n('source')}  claims={n('claim')}  supports={n('claim_support')}  "
          f"persons={n('person')}  institutions={n('institution')}  places={n('place')}  "
          f"collections={n('collection')}  objects={n('heritage_object')}  "
          f"events={n('event')}  participants={n('event_participant')}  "
          f"relations={n('relation')}  entities={n('entity')}  classes={n('classification')}")
    # 覆盖诚实性:登记区 ID 必须全部入库
    ids_in_md = set(re.findall(r"(?:SRC|CLM|PER|INS|PLC)-\d{6}", src_text + clm_text + inp_text))
    ids_in_db = set(r[0] for r in c.execute("SELECT entity_id FROM entity"))
    missing = sorted(ids_in_md - ids_in_db)
    if missing:
        warn(f"registry IDs not loaded into DB: {missing}")
    unsupported = [r[0] for r in c.execute(
        "SELECT claim_id FROM claim WHERE verification_status='Verified' "
        "AND claim_id NOT IN (SELECT claim_id FROM claim_support)")]
    if unsupported:
        warn(f"Verified claims without any evidence link: {unsupported}")
    no_quote = c.execute("SELECT count(*) FROM claim_support WHERE quote IS NULL OR quote=''").fetchone()[0]
    if no_quote:
        warn(f"evidence links without a source quote (待回原文补 quote): {no_quote}")
    conn.close()
    print("   next: python validate.py  (硬门;不过则不得发布)")


if __name__ == "__main__":
    main()
