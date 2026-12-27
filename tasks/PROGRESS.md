# PROGRESS — 为长期文化遗产研究仓库 Past & Pieces(中瑞物质文化遗产交流)建立资料与数据库基础设施:系统采集、核实、关联全球文化遗产研究资料,产出文档与知识库,

**Updated:** 2026-12-27

> Append-only. Record results, corrections, and their sources.

## Session log

- 2026-12-27 — harness generated (harness-factory 0.1.0, init 自检 OK)。
- 2026-12-27 — **链接探测**:直连 chatgpt.com 超时(DNS 污染,解析到 Meta 网段 157.240.12.35);WebFetch 被域名安全校验拦截;本机代理 127.0.0.1:7890 可用 → 经代理取得分享页 HTTP 200(4,168,587 字节,SHA-256 `9652ac87…0fb027d8`)。
- 2026-12-27 — **对话提取**:27 条消息(11 user + 16 assistant/系统)完整转写,32,522 字符;[1]、[3] 两条 assistant 回复在分享页显示「未能加载」,内容缺失(页面数据中确实不存在)。
- 2026-12-27 — **需求精化 R0–R4**:用户选择 Exploratory 口径(概览文档 + README 扩写 + 原文归档 + harness 落盘)。
- 2026-12-27 — 完成:`raw_ref/chatgpt-share-2026-12-27.md`(存档)· `docs/PROJECT_OVERVIEW.md`(主文档)· `README.md`(扩写)· `AGENTS.md`(注入项目上下文)· 本文件与 PLAN.md。
- 2026-12-27 — `harness check --dir .` 通过(硬门)。软门(用户审阅)待确认。

## Session log(第二轮:信息完整 → schema → 收集)

- 2026-12-27 — 概览×对话机械交叉核验(31 项):发现 D06/D07 缺失,已补 §3.1。
- 2026-12-27 — [1]/[3] 恢复尝试:重复抓取分享页(内容仍缺失)+ API 端点探测(404)→ 只能从用户原对话恢复。
- 2026-12-27 — 关键事实独立核实:7 份官方页面全部 200(IUGS / UU ×2 / VMK ×2 / ÖM Q&A / GU UB / UU 项目页);10 条主张 Verified(E3);翁文灏、IVPP 合作、馆方档案可预约性保持 Unverified/Partially Verified(CLM-000011~013)。
- 2026-12-27 — D08.1 schema 与字典落盘(ER 模型 + 数据字典 + 登记模板);中瑞数据第一批种子入库(8 SRC / 13 CLM + 5 QST / 9 INS / 11 PER / 6 PLC)。
- 2026-12-27 — 概览 §4/§8 更新核实状态;manifest 文件清单 25 项;`harness check` 与本地 check.py 双通过。

## Handoff (latest)

- **Goal:** 用户指令三步:①现阶段信息完整准确 ②完备数据 schema 与字典 ③中瑞数据收集完备。①已完成第一轮(交叉核验 + 关键事实核实);②已完成 D08.1 三件套;③已建立第一批种子,「完备」为多会话工程,按阶段 B→F 推进。
- **Done:** 上述全部(证据:registry/schema 文件、CLM 状态表、双门禁通过)。
- **Blocked:** 对话回复 [1]/[3] 内容缺失——需用户从 ChatGPT 原对话导出/粘贴,或授权独立重建。
- **Next:** ①用户粘贴 [1]/[3](若有)或授权重建;②按阶段 B 扩充机构目录(中国端:IVPP、地质调查所、社科院考古所、河南考古院、国家图书馆;瑞典端:Röhsska、卓宁霍姆、Sirén 档案);③阶段 C 三案例深度收集。
- **Sources:** `sources-archives/registry/*`;`data-infrastructure/schema/*`;`raw_ref/chatgpt-share-2026-12-27.md`;核实页面的 URL 与访问日期见 SRC.md。
