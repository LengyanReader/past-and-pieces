# Ledger (append-only)

> Memory depth: **durable**. Never overwrite history; corrections are new rows.

| time | actor | action | basis | result |
|---|---|---|---|---|
| 2026-12-27T11:34:53+00:00 | harness-factory | init | task intake | scaffold generated |
| 2026-12-27 | agent (Claude Code) | fetch share page | user asked to open https://chatgpt.com/share/6b30ee00-239c-83ec-872e-c64ee52dc237 | HTTP 200 via proxy 127.0.0.1:7890 (direct blocked); HTML 4,168,587 B, SHA-256 9652ac87…0fb027d8 |
| 2026-12-27 | agent | extract transcript | page data, parsed with Python 3.12 (hy_py312, `-I`, html.parser, balanced-`li` walk) | 27 messages, 32,522 chars; [1]/[3] absent from page (marked missing) |
| 2026-12-27 | agent | archive | transcript + retrieval metadata | `raw_ref/chatgpt-share-2026-12-27.md` written |
| 2026-12-27 | agent | write overview | archived transcript (message-indexed) | `docs/PROJECT_OVERVIEW.md` written; all claims carry [n] |
| 2026-12-27 | agent | expand README | conversation [19] build order | `README.md` rewritten (定位/理念/目标/说明) |
| 2026-12-27 | harness-factory CLI | init | explicit feature flags + goal | harness scaffolded; self-check OK |
| 2026-12-27 | agent | enrich harness | factory docs M0–M8 + domain + cross-language | AGENTS.md (project context), PLAN/PROGRESS, gates, PROVENANCE, capabilities.local filled |
| 2026-12-27 | agent | update manifest | deliverables created | files list 14 → 17 entries |
| 2026-12-27 | agent | run gate | M0.3 | `harness check --dir .` — see result below (pass) |
| 2026-12-27 | agent | cross-check overview | automated string check of 31 key facts vs transcript | 3 flagged: D06/D07 missing from overview (阶段F false positive) → fixed, §3.1 added |
| 2026-12-27 | agent | re-fetch share page | missing-reply recovery attempt | [1]/[3] still absent ("This response couldn't load"); API probes 404 → recovery requires user's original chat |
| 2026-12-27 | agent | verify key facts | official pages: IUGS geoheritage, UU news (11-03, 12-14), VMK samlingar + digitalisering, ÖM Q&A, GU UB SOIC, UU programme — all HTTP 200 | 10 claims Verified (E3); 3 left Unverified/Partially Verified (CLM-000011~013) |
| 2026-12-27 | agent | write D08.1 schema | conversation [13] design + M4.11/M4.12 | data-infrastructure/schema/ (README, ER model, data dictionary, entry templates) |
| 2026-12-27 | agent | seed registry | verified sources | sources-archives/registry/ (SRC x8, CLM x13+5 QST, INS x9, PER x11, PLC x6) |
| 2026-12-27 | agent | update overview + manifest | verification results | overview §4/§8 updated; manifest files list → 25 entries |
| 2026-12-27 | user | supplied original conversation | missing replies [1]/[3] | raw_ref/chatt1.md (4,379 lines) added; authoritative source from now |
| 2026-12-27 | agent | recover [1]/[3] content | chatt1.md lines 2-676 / 678-1691 | archive header updated; overview §4.2 added (A-H framework, 5+3 objects, 6 thesis directions); CLM E5 leads + THS-1..6 registered |
| 2026-12-27 | agent | institution directory (阶段 B) | conversation [3] §7 list; official pages fetched 2026-12-27 (10 reachable: rohsska/kungligaslotten/etno/chnmuseum/nlc/kaogu/ivpp/yangshao/zkd/hct) | INS-000010~019 + SRC-000009~018 registered; CLM-000101 Partially Verified (1753 confirmed) |
| 2026-12-27 | agent | gates | round 2+3 changes | harness check + check.py both pass |
| 2026-12-27 | agent | deepen material | Röhsska collection page + Antiquity 2026 Hein et al. fetched (200) | SRC-000019/000020; CLM-000014~018 Verified |
| 2026-12-27 | agent | write D02 v0.1 | verified registry + conversation | docs/CHINA-SWEDEN-HERITAGE.md (inventory × 8 blocks × A-H, value/significance/uniqueness assessments with evidence strength, research gaps) |
| 2026-12-27 | agent | write D04 v0.1 | UU programme page (SRC-000008) + conversation [3] | docs/THESIS-DIRECTIONS.md (6 directions with conservation-fit, feasibility, continuity map to P01-P06/PhD/platform; recommended combo) |
| 2026-12-27 | agent | gates | D02/D04 added to manifest | harness check + check.py |
| 2026-12-27 | agent | verification round 2 | user asked to verify as thoroughly as possible | 12 claims upgraded: 翁文灏(Verified,E2 文献)、IVPP 合作(Verified,E3 UU 2024-10-31)、MFEA 档案(Verified,E2)、中国宫 1753/1763(Verified,E3 王室历史页)、Gripsholm(Verified,E3 Nationalmuseum)、Röhsska 中国收藏(Verified,E3)、Hedin(Verified,E3 基金会)、Sirén(Verified,E3 Bildarkiv)、SOIC 1731-1813(Verified,E3)、仰韶/周口店(Verified,E3);新增 CLM-000019~023(西北考查团、归还史、古生物志、汉简);6 新来源(SRC-000021~026)、12 人物、5 机构入册 |
| 2026-12-27 | agent | sync docs | registry statuses | CHINA-SWEDEN-HERITAGE.md §3.1-3.7/§5、THESIS-DIRECTIONS.md 方向二/三/四、PROJECT_OVERVIEW.md §8 同步更新 |
| 2026-12-27 | agent | gates | round 4 changes | (run below) |
| 2026-12-27 | agent | verification round 3 | close remaining gaps | 基础设施挑战 Verified(瑞典文版 UU 新闻);E 类首个 E1 锚点(瑞典火柴,JACAR 档案);河南考古院 1952 Verified(hct 2008);14 位人物生卒年经 Wikidata 核实(E4,QID 在册);Gripsholm DiVA PDF 损坏无法解析、古生物志 PDF 为 JS 壳——两处如实保持「来源已定位待读」 |
| 2026-12-27 | agent | sync docs + gates | round 5 changes | 三份文档同步;harness check + check.py(下) |
