#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Past & Pieces · site builder (static, local, offline-friendly, bilingual zh/en).

Reads repo Markdown docs + SQLite (heritage.db) + graph JSON and writes:
  site/index.html, site/registry.html, site/graph.html, site/pages/*.html
  site/assets/data.js (window.HP_DATA)
Every page carries a 中文 / EN language switch (localStorage key hp_lang).
Rebuild after updating any source doc / DB:  python site/build.py
View: double-click site/index.html, or run  python site/serve.py

Publication gate (docs/RISK-ASSESSMENT.md §8): pages marked "publish": False are built for local
reading only (with a visible banner). `python site/build.py --publish` skips them, removes their
stale HTML and drops them from navigation — use that mode for anything that leaves this machine.
"""
import datetime
import html
import json
import re
import sqlite3
import sys
from pathlib import Path

import markdown
from markdown.extensions.toc import slugify_unicode

SITE = Path(__file__).resolve().parent
ROOT = SITE.parent
DB = ROOT / "data-infrastructure" / "database" / "heritage.db"
GRAPH_DIR = ROOT / "data-infrastructure" / "graph"

TODAY = datetime.date.today().isoformat()

# page registry: slug, source path, 中文标题, English title, 中文摘要, English summary, group
PAGES = [
    {"slug": "project-overview", "src": "docs/PROJECT_OVERVIEW.md",
     "zh": "项目概览", "en": "Project Overview",
     "s_zh": "项目来历、三层架构、D01 框架、D08 五库规划、当前状态",
     "s_en": "Origin, three-level architecture, D01 framework, D08 five-database plan, current status",
     "group": "reading"},
    {"slug": "china-sweden-heritage", "src": "docs/CHINA-SWEDEN-HERITAGE.md",
     "zh": "中瑞遗产总览", "en": "China–Sweden Heritage",
     "s_zh": "D02 遗产清单、深度条目、价值评估与研究空白",
     "s_en": "D02 inventory, in-depth entries, value assessment and research gaps",
     "group": "reading"},
    {"slug": "thesis-directions", "src": "docs/THESIS-DIRECTIONS.md",
     "zh": "论文方向", "en": "Thesis Directions",
     "s_zh": "六个候选方向、连续性路线图、方向空间评估",
     "s_en": "Six candidate directions, continuity roadmap, direction-space assessment",
     "group": "reading"},
    {"slug": "research-positioning", "src": "docs/RESEARCH-POSITIONING.md",
     "zh": "研究定位与硕博贯通", "en": "Research Positioning & Master's–PhD Continuity",
     "s_zh": "宏大愿景与阶段、UU 项目精神四坐标、博士级论文五标准、十六方向硕博版问题",
     "s_en": "Vision and stage, four coordinates from the UU programme, five PhD-level thesis standards, M–PhD question pairs",
     "group": "reading"},
    {"slug": "uu-programme-dossier", "src": "docs/UU-PROGRAMME-DOSSIER.md",
     "zh": "UU 项目全览", "en": "UU Programme Dossier",
     "s_zh": "课程结构、教师与学者、研究、博士延伸、Campus Gotland——官方页面族全档案",
     "s_en": "Courses, teachers and scholars, research, PhD extension, Campus Gotland — full official-page dossier",
     "group": "reading"},
    {"slug": "phd-pathways", "src": "docs/PHD-PATHWAYS.md",
     "zh": "博士延伸路径", "en": "PhD Pathways",
     "s_zh": "不限于 UU 与瑞典:已核实的博士环境(哥德堡/约克/北大)、联合培养与项目通道、选择四轴",
     "s_en": "Beyond UU and Sweden: verified PhD environments (Gothenburg/York/PKU), joint and project channels, four selection criteria",
     "group": "reading"},
    {"slug": "study-plan", "src": "docs/STUDY-PLAN.md", "publish": False,
     "zh": "选课与学习计划", "en": "Study Plan",
     "s_zh": "课程清单、学分结构、按方向的选课矩阵",
     "s_en": "Course list, credit structure, course matrix per direction",
     "group": "reading"},
    {"slug": "swedish-sources", "src": "docs/SWEDISH-SOURCES.md",
     "zh": "瑞典语资料回源手册", "en": "Swedish Sources & Translations",
     "s_zh": "瑞典语原文、译文对照与查询链接(便于回源查看)",
     "s_en": "Swedish quotes with translations and links for source-tracing",
     "group": "reading"},
    {"slug": "risk-assessment", "src": "docs/RISK-ASSESSMENT.md",
     "zh": "研究方向风险评估", "en": "Risk Assessment",
     "s_zh": "各方向的风险评估与规避措施(政治、民族、宗教等敏感议题)",
     "s_en": "Risk register for research directions with mitigations",
     "group": "reading"},
    {"slug": "literature-review", "src": "docs/LITERATURE-REVIEW.md",
     "zh": "文献综述(中英对读)", "en": "Literature Review",
     "s_zh": "六条文献脉络、研究缺口、50 条参考文献(带核实等级)",
     "s_en": "Six strands, research gaps, 50 references with verification status (ZH–EN parallel)",
     "group": "reading"},
    {"slug": "taxonomy", "src": "data-infrastructure/taxonomy.md",
     "zh": "类目体系", "en": "Taxonomy",
     "s_zh": "五层类目树、编码约定、更新规则",
     "s_en": "Five-level category tree, coding rules, update contract",
     "group": "data"},
    {"slug": "er-model", "src": "data-infrastructure/schema/01-er-model.md",
     "zh": "ER 模型", "en": "ER Model",
     "s_zh": "实体类型、关系方向、证据链模型",
     "s_en": "Entity types, relation directions, evidence-chain model",
     "group": "data"},
    {"slug": "data-dictionary", "src": "data-infrastructure/schema/02-data-dictionary.md",
     "zh": "数据字典", "en": "Data Dictionary",
     "s_zh": "DB01–DB05 全表字段、词表、入库校验",
     "s_en": "DB01–DB05 fields, vocabularies, intake validation",
     "group": "data"},
    {"slug": "entry-templates", "src": "data-infrastructure/schema/03-entry-templates.md",
     "zh": "登记模板", "en": "Entry Templates",
     "s_zh": "YAML 登记模板(来源/主张/对象/事件/人物)",
     "s_en": "YAML entry templates (source / claim / object / event / person)",
     "group": "data"},
    {"slug": "database-readme", "src": "data-infrastructure/database/README.md",
     "zh": "数据库与图谱说明", "en": "Database & Graph",
     "s_zh": "架构、检索用法、更新契约、A–F 路线",
     "s_en": "Architecture, query usage, update contract, A–F roadmap",
     "group": "data"},
    {"slug": "schema-readme", "src": "data-infrastructure/schema/README.md",
     "zh": "Schema 说明", "en": "Schema README",
     "s_zh": "D08.1 数据模式与数据字典总览",
     "s_en": "D08.1 schema and data-dictionary overview",
     "group": "other"},
    {"slug": "chat-archive", "src": "raw_ref/chatgpt-share-2026-12-27.md", "publish": False,
     "zh": "对话存档 · ChatGPT 分享页", "en": "Chat Archive",
     "s_zh": "原始对话转写(27 条消息,含获取元数据与 SHA-256)",
     "s_en": "Raw conversation transcript (27 messages, retrieval metadata, SHA-256)",
     "group": "other"},
    {"slug": "chat-original", "src": "raw_ref/chatt1.md", "publish": False,
     "zh": "对话原文 · 用户提供", "en": "Original Conversation",
     "s_zh": "用户提供的原始对话全文(4,379 行,含已恢复的 [1]/[3])",
     "s_en": "User-supplied original conversation (4,379 lines; includes restored [1]/[3])",
     "group": "other"},
    {"slug": "readme", "src": "README.md",
     "zh": "README", "en": "README",
     "s_zh": "仓库总说明", "s_en": "Repository overview",
     "group": "other"},
    {"slug": "agents", "src": "AGENTS.md", "publish": False,
     "zh": "AGENTS 工作手册", "en": "Agent Operating Manual",
     "s_zh": "harness 操作手册:任务、硬规则、门禁、会话协议",
     "s_en": "Harness operating manual: task, hard rules, gates, session protocol",
     "group": "other"},
]

SLUG_BY_BASENAME = {
    "PROJECT_OVERVIEW.md": "project-overview.html",
    "CHINA-SWEDEN-HERITAGE.md": "china-sweden-heritage.html",
    "THESIS-DIRECTIONS.md": "thesis-directions.html",
    "RESEARCH-POSITIONING.md": "research-positioning.html",
    "UU-PROGRAMME-DOSSIER.md": "uu-programme-dossier.html",
    "PHD-PATHWAYS.md": "phd-pathways.html",
    "STUDY-PLAN.md": "study-plan.html",
    "LITERATURE-REVIEW.md": "literature-review.html",
    "taxonomy.md": "taxonomy.html",
    "01-er-model.md": "er-model.html",
    "02-data-dictionary.md": "data-dictionary.html",
    "03-entry-templates.md": "entry-templates.html",
    "chatgpt-share-2026-12-27.md": "chat-archive.html",
    "chatt1.md": "chat-original.html",
    "CLM.md": "../registry.html",
    "SRC.md": "../registry.html",
    "INS-PER.md": "../registry.html",
    "AGENTS.md": "agents.html",
}

# group: (zh, en), items: (href, zh, en)
NAV = [
    ("阅读", "Reading", [
        ("index.html", "首页", "Home"),
        ("pages/swedish-sources.html", "瑞典语资料回源", "Swedish Sources"),
        ("pages/risk-assessment.html", "风险评估", "Risk Assessment"),
        ("pages/project-overview.html", "项目概览", "Project Overview"),
        ("pages/china-sweden-heritage.html", "中瑞遗产总览", "China–Sweden Heritage"),
        ("pages/thesis-directions.html", "论文方向", "Thesis Directions"),
        ("pages/research-positioning.html", "研究定位与硕博贯通", "Positioning & M–PhD Continuity"),
        ("pages/uu-programme-dossier.html", "UU 项目全览", "UU Programme Dossier"),
        ("pages/phd-pathways.html", "博士延伸路径", "PhD Pathways"),
        ("pages/study-plan.html", "选课与学习计划", "Study Plan"),
        ("pages/literature-review.html", "文献综述", "Literature Review"),
    ]),
    ("数据", "Data", [
        ("registry.html", "资料来源与主张库", "Registry & Claims"),
        ("graph.html", "知识图谱", "Knowledge Graph"),
        ("pages/taxonomy.html", "类目体系", "Taxonomy"),
        ("pages/data-dictionary.html", "数据字典", "Data Dictionary"),
        ("pages/er-model.html", "ER 模型", "ER Model"),
        ("pages/entry-templates.html", "登记模板", "Entry Templates"),
        ("pages/database-readme.html", "数据库说明", "Database & Graph"),
    ]),
    ("其他", "Other", [
        ("pages/chat-archive.html", "对话存档", "Chat Archive"),
        ("pages/chat-original.html", "对话原文", "Original Conversation"),
        ("pages/readme.html", "README", "README"),
        ("pages/agents.html", "AGENTS 工作手册", "AGENTS Manual"),
        ("pages/schema-readme.html", "Schema 说明", "Schema Overview"),
    ]),
]

# ---- publication gate (docs/RISK-ASSESSMENT.md §8) ----
PUBLISH = "--publish" in sys.argv     # 对外发布模式:不生成并清除 publish=False 的页面
PRIVATE = {p["slug"] for p in PAGES if not p.get("publish", True)}


def public_pages():
    return [p for p in PAGES if not (PUBLISH and p["slug"] in PRIVATE)]


def is_private_href(href):
    return PUBLISH and href.split("/")[-1][:-5] in PRIVATE


def esc(s):
    return html.escape(str(s or ""))


def bi(zh, en):
    """Inline bilingual span; CSS shows one according to html.lang-en."""
    return ('<span class="i18n-zh">' + esc(zh) + '</span>'
            '<span class="i18n-en">' + esc(en) + "</span>")


def bi_div(zh, en):
    return ('<div class="i18n-zh">' + zh + '</div><div class="i18n-en">' + en + "</div>")


# ---------------- data ----------------

def load_data():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row

    sources = [dict(r) for r in conn.execute(
        "SELECT source_id, title, creator, source_type, source_category, language, url, "
        "evidence_level, access_date, access_status, content_summary, reliability_notes, "
        "publication_date, repository FROM source ORDER BY source_id")]
    claims = [dict(r) for r in conn.execute(
        "SELECT claim_id, claim_text, claim_type, verification_status, evidence_level, "
        "next_step, contradiction_notes FROM claim ORDER BY claim_id")]
    sup_rows = [dict(r) for r in conn.execute(
        "SELECT claim_id, source_id, direction, quote FROM claim_support")]
    sup_map = {}
    for r in sup_rows:
        sup_map.setdefault(r["claim_id"], []).append(r)
    src_by_id = {s["source_id"]: s for s in sources}
    for c in claims:
        sup = sup_map.get(c["claim_id"], [])
        c["supports"] = [{"source_id": x["source_id"], "direction": x["direction"],
                          "source_title": (src_by_id.get(x["source_id"]) or {}).get("title", ""),
                          "url": (src_by_id.get(x["source_id"]) or {}).get("url", "")}
                         for x in sup]

    classes = {}
    for r in conn.execute("SELECT entity_id, scheme, code FROM classification ORDER BY code"):
        classes.setdefault(r["entity_id"], []).append(r["code"])

    entities = []
    for r in conn.execute(
            "SELECT entity_id, entity_type, preferred_name, description FROM entity ORDER BY entity_id"):
        d = dict(r)
        d["classes"] = classes.get(d["entity_id"], [])
        entities.append(d)
    ent_name = {e["entity_id"]: e["preferred_name"] for e in entities}

    events = []
    parts = {}
    for r in conn.execute("SELECT event_id, entity_id, role FROM event_participant ORDER BY event_id"):
        parts.setdefault(r["event_id"], []).append({"id": r["entity_id"], "role": r["role"],
                                                     "name": ent_name.get(r["entity_id"], r["entity_id"])})
    for r in conn.execute("SELECT event_id, event_type, event_name, event_period, description "
                          "FROM event ORDER BY event_id"):
        d = dict(r)
        d["participants"] = parts.get(d["event_id"], [])
        events.append(d)

    questions = [dict(r) for r in conn.execute(
        "SELECT question_id, question_text, status FROM research_question ORDER BY question_id")]

    def n(table):
        return conn.execute("SELECT count(*) FROM " + table).fetchone()[0]

    stats = {
        "sources": n("source"), "claims": n("claim"), "entities": n("entity"),
        "events": n("event"), "relations": n("relation"), "classes": n("classification"),
        "questions": n("research_question"), "collections": n("collection"),
        "objects": n("heritage_object"), "supports": n("claim_support"),
    }
    status_counts = {}
    for r in conn.execute("SELECT ifnull(verification_status,'unknown') s, count(*) c FROM claim GROUP BY 1"):
        status_counts[r["s"]] = r["c"]

    graph_nodes = json.loads((GRAPH_DIR / "nodes.json").read_text(encoding="utf-8"))
    graph_edges = json.loads((GRAPH_DIR / "edges.json").read_text(encoding="utf-8"))
    conn.close()
    return {
        "generated": TODAY,
        "stats": stats,
        "status_counts": status_counts,
        "sources": sources,
        "claims": claims,
        "entities": entities,
        "events": events,
        "questions": questions,
        "graph": {"nodes": graph_nodes, "edges": graph_edges},
    }


# ---------------- markdown ----------------

MD_EXT = ["tables", "fenced_code", "toc", "sane_lists", "attr_list"]


def fix_links(html_text):
    """Rewrite repo .md links to generated page links (pages/ is the base dir)."""
    def repl(m):
        href = m.group(1)
        if not href.startswith(("http://", "https://", "#", "mailto:")):
            base = href.split("#")[0].split("/")[-1]
            if base.endswith(".md"):
                if base == "README.md":
                    if "database" in href:
                        return 'href="database-readme.html"'
                    if "schema" in href:
                        return 'href="schema-readme.html"'
                    return 'href="readme.html"'
                if base in SLUG_BY_BASENAME:
                    frag = ("#" + href.split("#", 1)[1]) if "#" in href else ""
                    return 'href="' + SLUG_BY_BASENAME[base] + frag + '"'
        return m.group(0)

    return re.sub(r'href="([^"]+)"', repl, html_text)


def md_to_html(text):
    md = markdown.Markdown(
        extensions=MD_EXT,
        extension_configs={"toc": {"slugify": slugify_unicode, "permalink": False}},
    )
    return fix_links(md.convert(text))


# ---------------- page shells ----------------

def sidebar_html(prefix, current):
    out = []
    for g_zh, g_en, items in NAV:
        out.append('<div class="side-title">' + bi(g_zh, g_en) + "</div>")
        for href, zh, en in items:
            if is_private_href(href):
                continue
            cls = ' class="active"' if href == current else ""
            out.append('<a href="' + prefix + href + '"' + cls + ">" + bi(zh, en) + "</a>")
    return "\n".join(out)


def shell(title_zh, title_en, content, prefix="", current="", body_class="", extra_scripts=""):
    head_script = (
        "<script>try{if(localStorage.getItem('hp_lang')==='en')"
        "document.documentElement.classList.add('lang-en');}catch(e){}</script>"
    )
    return (
        "<!doctype html>\n<html lang=\"zh-CN\" class=\"lang-zh\" data-title-zh=\"" + esc(title_zh)
        + "\" data-title-en=\"" + esc(title_en) + "\">\n<head>\n<meta charset=\"utf-8\">\n"
        "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">\n"
        "<title>" + esc(title_zh) + " / " + esc(title_en) + " · Past &amp; Pieces</title>\n"
        "<link rel=\"stylesheet\" href=\"" + prefix + "assets/style.css\">\n"
        + head_script + "\n</head>\n"
        "<body class=\"" + body_class + "\">\n"
        "<header class=\"topbar\">\n"
        "  <a class=\"brand\" href=\"" + prefix + "index.html\">Past &amp; Pieces "
        "<span>" + bi("往昔拾遗 · 阅读台", "Local Reading Desk") + "</span></a>\n"
        "  <div class=\"top-right\">"
        "<span class=\"topmeta\">" + bi("本地静态视图", "Local static view") + " · build " + TODAY + "</span>"
        "<span class=\"lang-switch\" id=\"lang-switch\">"
        "<button type=\"button\" data-lang=\"zh\" class=\"active\">中文</button>"
        "<button type=\"button\" data-lang=\"en\">EN</button></span></div>\n"
        "</header>\n"
        "<div class=\"layout\">\n"
        "<nav class=\"sidebar\">\n" + sidebar_html(prefix, current) + "\n</nav>\n"
        "<main class=\"content " + body_class + "\">\n" + content + "\n</main>\n"
        "</div>\n"
        "<footer class=\"footer\">" + bi(
            "数据源: 仓库 Markdown + heritage.db + graph/*.json · 由 site/build.py 生成 · " + TODAY,
            "Data: repo Markdown + heritage.db + graph/*.json · generated by site/build.py · " + TODAY)
        + "</footer>\n"
        "<script src=\"" + prefix + "assets/i18n.js\"></script>\n"
        + extra_scripts + "\n</body>\n</html>\n"
    )


# ---------------- pages ----------------

def write_pages(data):
    (SITE / "pages").mkdir(parents=True, exist_ok=True)
    if PUBLISH:                                   # 清掉本地模式遗留的不对外页面
        for slug in PRIVATE:
            stale = SITE / "pages" / (slug + ".html")
            if stale.exists():
                stale.unlink()
    pages = public_pages()
    n = len(pages)
    for i, p in enumerate(pages):
        path = ROOT / p["src"]
        if not path.exists():
            print("  [warn] missing source:", p["src"])
            continue
        body = md_to_html(path.read_text(encoding="utf-8"))
        if p["slug"] in PRIVATE:
            body = ('<div class="banner-local">' + bi(
                "⚠ 本页仅限本地阅读,不对外发布(含个人数据 / 机器生成内容 / 本机信息)。",
                "⚠ Local-only page — not for publication (personal data / machine-generated content / "
                "machine-specific information).") + "</div>\n" + body)
        if i > 0:
            q = pages[i - 1]
            prev_link = '<a href="' + q["slug"] + '.html">← ' + bi(q["zh"], q["en"]) + "</a>"
        else:
            prev_link = "<span></span>"
        if i < n - 1:
            q = pages[i + 1]
            next_link = '<a href="' + q["slug"] + '.html">' + bi(q["zh"], q["en"]) + " →</a>"
        else:
            next_link = "<span></span>"
        content = (
            '<div class="doc-head">'
            '<span class="crumb">' + esc(p["src"]) + "</span>"
            '<div class="doc-title">' + bi(p["zh"], p["en"]) + "</div>"
            '<div class="doc-sum">' + bi(p["s_zh"], p["s_en"]) + "</div>"
            "</div>\n"
            '<article class="doc">\n' + body + "\n</article>\n"
            '<div class="pager">' + prev_link + next_link + "</div>"
        )
        html_doc = shell(p["zh"], p["en"], content, prefix="../", current="pages/" + p["slug"] + ".html")
        (SITE / "pages" / (p["slug"] + ".html")).write_text(html_doc, encoding="utf-8")
    print("  pages written:", len(pages), "(publish mode)" if PUBLISH else "(local mode; private pages banner-marked)")


def _card(slug, zh, en, s_zh, s_en):
    return ('<a class="card" href="pages/' + slug + '.html"><h3>' + bi(zh, en) + "</h3>"
            "<p>" + bi(s_zh, s_en) + "</p></a>")


def write_index(data):
    st = data["stats"]
    cards = [_card(p["slug"], p["zh"], p["en"], p["s_zh"], p["s_en"])
             for p in public_pages() if p["group"] == "reading"]
    data_cards = (
        '<a class="card" href="registry.html"><h3>' + bi("资料来源与主张库", "Registry &amp; Claims") + "</h3>"
        "<p>" + bi("可按关键词搜索、按标签浏览:来源、主张、实体、事件、问题。",
                   "Searchable: sources, claims, entities, events, questions.") + "</p></a>"
        '<a class="card" href="graph.html"><h3>' + bi("知识图谱", "Knowledge Graph") + "</h3>"
        "<p>" + bi("交互式:拖拽、筛选类型、点击查看实体关系。",
                   "Interactive: drag, filter by type, click for relations.") + "</p></a>"
        + "".join(_card(p["slug"], p["zh"], p["en"], p["s_zh"], p["s_en"])
                  for p in public_pages() if p["group"] == "data")
    )
    stats_items = [("资料来源", "Sources", st["sources"]), ("事实主张", "Claims", st["claims"]),
                   ("实体", "Entities", st["entities"]), ("事件", "Events", st["events"]),
                   ("关系", "Relations", st["relations"]), ("类目挂接", "Class links", st["classes"]),
                   ("研究问题", "Questions", st["questions"]), ("收藏", "Collections", st["collections"])]
    stats_html = "".join(
        '<div class="stat"><div class="n">' + str(v) + '</div><div class="l">' + bi(zh, en) + "</div></div>"
        for zh, en, v in stats_items)
    sc = data["status_counts"]
    sc_html = " · ".join(esc(k) + " " + str(v) for k, v in sorted(sc.items()))
    content = (
        '<section class="hero"><h1>Past &amp; Pieces · 往昔拾遗</h1>'
        '<p class="sub">' + bi("中瑞物质文化遗产研究 · 本地阅读台",
                               "China–Sweden Material Cultural Heritage · Local Reading Desk") + "</p>"
        '<p class="lede">' + bi(
            "本页是仓库内容的静态阅读视图:文档、文献综述、资料来源与主张库、知识图谱统一入口。"
            "所有内容由 site/build.py 从仓库 Markdown 与 SQLite(heritage.db)自动生成,改源文件后重跑即可更新。",
            "This is a static reading view of the repository: documents, literature review, the "
            "registry of sources and claims, and the knowledge graph. Everything is generated by "
            "site/build.py from the repo Markdown and SQLite (heritage.db); edit the sources and rerun to update.")
        + "</p></section>\n"
        '<div class="stat-grid">' + stats_html + "</div>\n"
        '<p class="muted">' + bi("主张核实状态", "Claim verification status") + ": " + sc_html + "</p>\n"
        '<h2 class="section-title">' + bi("阅读 · Reading", "Reading · 阅读") + '</h2>\n'
        '<div class="card-grid">' + "".join(cards) + "</div>\n"
        '<h2 class="section-title">' + bi("数据 · Data", "Data · 数据") + '</h2>\n'
        '<div class="card-grid">' + data_cards + "</div>\n"
        '<h2 class="section-title">' + bi("更新方式 · How to update", "How to update · 更新方式") + "</h2>\n"
        '<div class="card"><p>' + bi(
            "修改 docs/*.md 或 sources-archives/registry/*.md 后,在 data-infrastructure/database 运行 "
            "python load.py 重建库,再运行 python site/build.py;或者直接运行 python site/serve.py 启动本地服务并自动打开浏览器。",
            "After editing docs/*.md or sources-archives/registry/*.md, run python load.py in "
            "data-infrastructure/database to rebuild the database, then python site/build.py; or run "
            "python site/serve.py to start a local server and open the browser automatically.")
        + "</p></div>"
    )
    (SITE / "index.html").write_text(
        shell("首页 Dashboard", "Home Dashboard", content, prefix="", current="index.html"),
        encoding="utf-8")


def write_registry(data):
    st = data["stats"]
    def tab_btn(tab, zh, en, count, active=False):
        return ('<button data-tab="' + tab + '"' + (' class="active"' if active else "") + ">"
                + bi(zh, en) + ' <span class="cnt">' + str(count) + "</span></button>")
    content = (
        '<section class="hero"><h1>' + bi("资料来源与主张库", "Registry &amp; Claims") + "</h1>"
        '<p class="sub">Sources · Claims · Entities · Events · Questions</p>'
        '<p class="lede">' + bi(
            "数据来自 heritage.db(由 data-infrastructure/database/load.py 从登记区重建)。"
            "支持关键词搜索;点击标签切换类别。",
            "Data comes from heritage.db (rebuilt from the registry by data-infrastructure/database/load.py). "
            "Keyword search; use the tabs to switch category.")
        + "</p></section>\n"
        '<div class="toolbar">'
        '<input id="reg-q" type="search" data-ph-zh="搜索:编号 / 标题 / 文本 / 实体名 / 类型 …" '
        'data-ph-en="Search: ID / title / text / entity / type …" placeholder="搜索 Search…">'
        '<div class="tabs" id="reg-tabs">'
        + tab_btn("claims", "主张", "Claims", st["claims"], True)
        + tab_btn("sources", "来源", "Sources", st["sources"])
        + tab_btn("entities", "实体", "Entities", st["entities"])
        + tab_btn("events", "事件", "Events", st["events"])
        + tab_btn("questions", "研究问题", "Questions", st["questions"])
        + "</div></div>\n"
        '<div class="count" id="reg-count"></div>\n'
        '<div id="reg-out"></div>'
    )
    html_doc = shell("资料来源与主张库", "Registry & Claims", content, prefix="",
                     current="registry.html", body_class="wide",
                     extra_scripts='<script src="assets/data.js"></script><script src="assets/app.js"></script>')
    (SITE / "registry.html").write_text(html_doc, encoding="utf-8")


def write_graph():
    content = (
        '<section class="hero"><h1>' + bi("知识图谱", "Knowledge Graph") + "</h1>"
        '<p class="sub">nodes / edges from <code>data-infrastructure/graph/</code></p>'
        '<p class="lede">' + bi(
            "交互说明:点击节点查看详情;文本搜索高亮;左侧勾选可按实体类型筛选。",
            "Interaction: click a node for details; text search highlights; tick types on the left to filter.")
        + "</p></section>\n"
        '<div class="graph-wrap">'
        '<div class="canvas-box"><canvas id="graph-canvas"></canvas></div>'
        '<aside class="graph-side">'
        '<h3>' + bi("类型筛选 · Legend", "Legend · 类型筛选") + '</h3><div class="legend" id="graph-legend"></div>'
        '<div class="edge-legend">' + bi_div(
            "<span>—— 关系 relation(灰)</span><span>—— 事件参与 event_participant(紫)</span>"
            "<span>—— 主张—来源证据链 claim_support(橙)</span>",
            "<span>—— relation (grey)</span><span>—— event_participant (purple)</span>"
            "<span>—— claim_support evidence (orange)</span>")
        + "</div>"
        '<h3>' + bi("搜索", "Search") + '</h3>'
        '<input id="graph-search" type="search" data-ph-zh="输入实体名或编号 …" '
        'data-ph-en="Type an entity name or ID …" placeholder="搜索 Search…">'
        '<div style="margin-top:8px">'
        '<button class="btn" id="graph-reset" data-i18n-zh="重新布局" data-i18n-en="Regenerate layout">重新布局</button> '
        '<button class="btn" id="graph-toggle-labels" data-i18n-zh="显示全部标签" '
        'data-i18n-en="Show all labels">显示全部标签</button></div>'
        '<h3>' + bi("详情 · Detail", "Detail · 详情") + '</h3>'
        '<div class="graph-detail" id="graph-detail"></div>'
        "</aside></div>"
    )
    html_doc = shell("知识图谱", "Knowledge Graph", content, prefix="",
                     current="graph.html", body_class="wide",
                     extra_scripts='<script src="assets/data.js"></script><script src="assets/graph.js"></script>')
    (SITE / "graph.html").write_text(html_doc, encoding="utf-8")


def write_data_js(data):
    (SITE / "assets" / "data.js").parent.mkdir(parents=True, exist_ok=True)
    js = "window.HP_DATA = " + json.dumps(data, ensure_ascii=False).replace("</", "<\\/") + ";\n"
    (SITE / "assets" / "data.js").write_text(js, encoding="utf-8")


def main():
    data = load_data()
    write_data_js(data)
    write_pages(data)
    write_index(data)
    write_registry(data)
    write_graph()
    print("site built:", SITE, "· PUBLISH mode" if PUBLISH else "· local mode (use --publish for outward builds)")
    print("  private pages (never published):", sorted(PRIVATE))
    print("  stats:", data["stats"])
    print("  open site/index.html  or run: python site/serve.py")


if __name__ == "__main__":
    main()
