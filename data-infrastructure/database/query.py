#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Past & Pieces · retrieval CLI over heritage.db (派生层,由 load.py 重建)。

用法:
  python query.py stats
  python query.py entity PER-000001            # 实体详情 + 类目 + 邻域
  python query.py claims --status Verified     # 按状态筛主张
  python query.py claims --level E3
  python query.py sources --q 乌普萨拉
  python query.py search 安特生                # FTS 全文检索(主张/来源/实体名)
  python query.py class CS02                   # 类目下的全部实体
  python query.py qst                          # 研究问题清单
"""
import argparse
import json
import sqlite3
import sys
from pathlib import Path

DB = Path(__file__).parent / "heritage.db"

def conn():
    return sqlite3.connect(DB)

def row_to_dict(row, keys):
    return dict(zip(keys, row))

def cmd_stats(c):
    def n(t): return c.execute(f"SELECT count(*) FROM {t}").fetchone()[0]
    print(f"entities={n('entity')}  sources={n('source')}  claims={n('claim')}  "
          f"persons={n('person')}  institutions={n('institution')}  places={n('place')}")
    print(f"collections={n('collection')}  objects={n('heritage_object')}  events={n('event')}  "
          f"relations={n('relation')}  classifications={n('classification')}")
    print("\nclaims by status:")
    for r in c.execute("SELECT verification_status, count(*) FROM claim GROUP BY 1 ORDER BY 2 DESC"):
        print(f"  {r[0] or '(未标)'}: {r[1]}")
    print("claims by evidence level:")
    for r in c.execute("SELECT evidence_level, count(*) FROM claim GROUP BY 1 ORDER BY 1"):
        print(f"  {r[0] or '(未标)'}: {r[1]}")

def cmd_entity(c, eid):
    e = c.execute("SELECT entity_id, entity_type, preferred_name, description, source_refs "
                  "FROM entity WHERE entity_id=?", (eid,)).fetchone()
    if not e:
        print(f"not found: {eid}"); return
    print(f"== {e[0]} [{e[1]}] {e[2]}")
    if e[3]: print(f"   desc: {e[3][:300]}")
    if e[4]: print(f"   srcs: {e[4]}")
    cls = c.execute("SELECT scheme, code FROM classification WHERE entity_id=? ORDER BY 1,2", (eid,)).fetchall()
    if cls: print("   classes: " + " ".join(f"{s}:{cd}" for s, cd in cls))
    # neighborhood
    rels = c.execute("SELECT relation_id, relation_type, from_entity_id, to_entity_id "
                     "FROM relation WHERE from_entity_id=? OR to_entity_id=?", (eid, eid)).fetchall()
    if rels:
        print("   relations:")
        for r in rels:
            other = r[3] if r[2] == eid else r[2]
            oname = c.execute("SELECT preferred_name FROM entity WHERE entity_id=?", (other,)).fetchone()
            arrow = "->" if r[2] == eid else "<-"
            print(f"     {eid} {arrow}[{r[1]}] {other} {(oname[0] if oname else '?')}")
    evs = c.execute("SELECT p.event_id, p.role, e.event_name FROM event_participant p "
                    "JOIN event e ON e.event_id=p.event_id WHERE p.entity_id=?", (eid,)).fetchall()
    if evs:
        print("   participates in events:")
        for ev in evs:
            print(f"     {ev[0]} as {ev[1]}: {ev[2][:80]}")
    if e[1] == "CLM":
        for r in c.execute("SELECT source_id, quote, direction FROM claim_support WHERE claim_id=?", (eid,)):
            print(f"   supported by {r[0]} [{r[2]}]: {(r[1] or '')[:120]}")
    if e[1] == "SRC":
        for r in c.execute("SELECT claim_id FROM claim_support WHERE source_id=?", (eid,)):
            print(f"   supports {r[0]}")

def cmd_claims(c, args):
    q = "SELECT claim_id, claim_text, verification_status, evidence_level FROM claim WHERE 1=1"
    params = []
    if args.status:
        q += " AND verification_status=?"; params.append(args.status)
    if args.level:
        q += " AND evidence_level=?"; params.append(args.level)
    q += " ORDER BY claim_id"
    for r in c.execute(q, params):
        print(f"[{r[0]}] ({r[2] or '?'}/{r[3] or '?'}) {r[1][:200]}")

def cmd_sources(c, args):
    q = "SELECT source_id, title, evidence_level, access_date, url FROM source WHERE 1=1"
    params = []
    if args.q:
        q += " AND (title LIKE ? OR content_summary LIKE ?)"
        params += [f"%{args.q}%", f"%{args.q}%"]
    q += " ORDER BY source_id"
    for r in c.execute(q, params):
        print(f"[{r[0]}] ({r[2] or '?'} · {r[3] or '?'}) {r[1][:100]}\n     {r[4]}")

def cmd_search(c, term):
    like = f"%{term}%"
    print("== claims:")
    seen = set()
    for r in c.execute("SELECT rowid, claim_text FROM claim_fts WHERE claim_text MATCH ? "
                       "ORDER BY rank LIMIT 10", (term,)):
        print(f"  CLM row {r[0]}: {r[1][:160]}"); seen.add(r[0])
    for r in c.execute("SELECT rowid, claim_text FROM claim WHERE claim_text LIKE ? LIMIT 20", (like,)):
        if r[0] not in seen:
            print(f"  CLM row {r[0]}: {r[1][:160]}"); seen.add(r[0])
    print("== sources:")
    seen = set()
    for r in c.execute("SELECT rowid, title, content_summary FROM source_fts "
                       "WHERE source_fts MATCH ? ORDER BY rank LIMIT 10", (term,)):
        print(f"  SRC row {r[0]}: {r[1][:160]}"); seen.add(r[0])
    for r in c.execute("SELECT rowid, title FROM source WHERE title LIKE ? "
                       "OR ifnull(content_summary,'') LIKE ? LIMIT 20", (like, like)):
        if r[0] not in seen:
            print(f"  SRC row {r[0]}: {r[1][:160]}"); seen.add(r[0])
    print("== entities:")
    seen = set()
    for r in c.execute("SELECT rowid, preferred_name FROM entity_fts WHERE entity_fts MATCH ? "
                       "ORDER BY rank LIMIT 10", (term,)):
        print(f"  entity row {r[0]}: {r[1][:120]}"); seen.add(r[0])
    for r in c.execute("SELECT rowid, preferred_name FROM entity WHERE preferred_name LIKE ? LIMIT 20",
                       (like,)):
        if r[0] not in seen:
            print(f"  entity row {r[0]}: {r[1][:120]}"); seen.add(r[0])

def cmd_class(c, code):
    scheme = code.split("-")[0] if "-" in code else code
    print(f"== class {code}:")
    for r in c.execute("SELECT cl.entity_id, e.entity_type, e.preferred_name "
                       "FROM classification cl JOIN entity e ON e.entity_id=cl.entity_id "
                       "WHERE cl.code=? ORDER BY e.entity_type, e.entity_id", (code,)):
        print(f"  {r[0]} [{r[1]}] {r[2][:90]}")

def cmd_qst(c):
    for r in c.execute("SELECT question_id, question_text, status FROM research_question ORDER BY 1"):
        print(f"[{r[0]}] ({r[2] or 'open'}) {r[1][:200]}")

def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("stats")
    p = sub.add_parser("entity"); p.add_argument("id")
    p = sub.add_parser("claims"); p.add_argument("--status"); p.add_argument("--level")
    p = sub.add_parser("sources"); p.add_argument("--q")
    p = sub.add_parser("search"); p.add_argument("term")
    p = sub.add_parser("class"); p.add_argument("code")
    sub.add_parser("qst")
    args = ap.parse_args()
    c = conn()
    if args.cmd == "stats": cmd_stats(c)
    elif args.cmd == "entity": cmd_entity(c, args.id)
    elif args.cmd == "claims": cmd_claims(c, args)
    elif args.cmd == "sources": cmd_sources(c, args)
    elif args.cmd == "search": cmd_search(c, args.term)
    elif args.cmd == "class": cmd_class(c, args.code)
    elif args.cmd == "qst": cmd_qst(c)

if __name__ == "__main__":
    main()
