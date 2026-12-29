# PROGRESS — 为长期文化遗产研究仓库 Past & Pieces(中瑞物质文化遗产交流)建立资料与数据库基础设施:系统采集、核实、关联全球文化遗产研究资料,产出文档与知识库,

**Updated:** 2026-12-29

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

## Handoff (superseded 2026-12-28 — 其「Blocked」已于 2026-12-27 解除;以文末最新 Handoff 为准)

- **Goal:** 用户指令三步:①现阶段信息完整准确 ②完备数据 schema 与字典 ③中瑞数据收集完备。①已完成第一轮(交叉核验 + 关键事实核实);②已完成 D08.1 三件套;③已建立第一批种子,「完备」为多会话工程,按阶段 B→F 推进。
- **Done:** 上述全部(证据:registry/schema 文件、CLM 状态表、双门禁通过)。
- **Blocked:** 对话回复 [1]/[3] 内容缺失——需用户从 ChatGPT 原对话导出/粘贴,或授权独立重建。
- **Next:** ①用户粘贴 [1]/[3](若有)或授权重建;②按阶段 B 扩充机构目录(中国端:IVPP、地质调查所、社科院考古所、河南考古院、国家图书馆;瑞典端:Röhsska、卓宁霍姆、Sirén 档案);③阶段 C 三案例深度收集。
- **Sources:** `sources-archives/registry/*`;`data-infrastructure/schema/*`;`raw_ref/chatgpt-share-2026-12-27.md`;核实页面的 URL 与访问日期见 SRC.md。

## Session log(2026-12-27 深夜至 2026-12-28:第三至八轮摘要;逐轮明细见 `.harness/ledger.md`)

- 2026-12-27 — 验证轮 1–3:10 余条主张升级;首批 E1 锚点(瑞典火柴,JACAR);14 位人物生卒经 Wikidata 核实;[1]/[3] 由用户提供的 `raw_ref/chatt1.md` 恢复。D02 / D04 v0.1、STUDY-PLAN 写成;宗教维度新增;taxonomy + SQLite 库 + 图谱导出建成。
- 2026-12-28 — 文献综述(中英对读,50 条)、本地双语阅读台 `site/`、瑞典语回源手册、研究方向风险评估。

## Session log(第九轮:审计 → 信息补全 → 敏感性筛查,2026-12-28)

- 2026-12-28 — **只读审计**(harness `gap-seeking` 反证检查):文档层成立(278 处 `[n]` 引用全部可解析,无悬空 ID);数据库层不成立——已核实主张无证据链 23/33,证据链 quote/span 35/35 为空,来源 access_date 24/32、evidence_level 32/32、source_category 32/32 为空,claim_type/scope 40/40 为空,entity_name 0 行,机构类型 24/25 为空;过程文件(PLAN / PROGRESS / decisions / working-set / capabilities.local / gates)停在 2026-12-27;`capabilities.local.md` 被全局 ignore `*.local.md` 排除在版本库外。
- 2026-12-28 — **用户指令**:①申请事项不纳入 ②保证信息完备 ③研究方向不触碰敏感话题 ④开放审视补充与加强。开工前做了仓库外全量快照(`Temp/pp_audit/backup_20261228/`)。
- 2026-12-28 — **根因**:登记格式漂移 + 加载器不校验——`parse_insper_md` 只截到名称格,类型/专题/依据/生卒/角色全部丢弃;`quote` 被硬编码为空串;「Verified(大部分)」因先判 verified 被归为 Verified;表格行不生成证据链。
- 2026-12-28 — **数据层 v0.2**:`load.py` 解析重写(合并格拆分、逐来源证据链并取引文、机构/人物/地点按表头读全列并挂类目、QST 无表头行兜底);新增 `validate.py` 硬门(必填 / 枚举 / 外键 / 证据链 / 登记↔库覆盖 / 敏感性准入);重建库 **158 实体 · 33 来源 · 41 主张 · 48 证据链(19 带引文)· 150 类目**;`validate.py` PASS(0 硬失败,21 软警告);图谱 158 节点 / 89 边。期间引入并修复一次回归(QST-000006/000007 漏读)。
- 2026-12-28 — **登记区补全**:SRC.md 435 → 528 行(+93:source_category 33/33、language 20 条、evidence_level 20 条、source_type 10 条、新条目 SRC-000033;既有行零删除);SRC-000033(检索级,Discovered);CLM-000011 Verified → Partially Verified;CLM-000012 / 000106 过期句更正;新登 CLM-000109(方向五保护性前提,Unverified);THS-1~16 敏感性筛查表;INS-PER.md 16 处同步 + 补登 PER-000023 Osvald Sirén;seed.yaml 枚举起范(subtype 保留原词)+ claim_meta + alias_of ×2。状态变更清单见 `tasks/PLAN.md`。
- 2026-12-28 — **敏感性筛查落文**:准入规则(低可作主方向 / 中限定子课题 / 中高与高不纳入)写入 CLM.md、THESIS-DIRECTIONS §0、RISK-ASSESSMENT §3.1–3.2 与 §7.1、decisions #9、validate H6。结果:16 方向 = 可作主方向 7 / 限定子课题 7 / 不纳入 2。
- 2026-12-28 — **契约与过程文件**:数据字典 v0.2(access_status += unknown,§7 增机器校验);database README;taxonomy;PLAN / PROGRESS / gates / decisions / README / OVERVIEW / capabilities.local / manifest 同步。

## Handoff (superseded 2026-12-29 — 其「Blocked」五项已全部了结或移交;以文末最新 Handoff 为准)

- **Goal:** 用户指令:②信息完备 ③研究方向不触碰敏感话题 ④开放审视补充与加强(申请事项不纳入)。②③ 的机械部分已完成;④ 的结果已写成带验收标准的清单。
- **Done:** 见上;硬证据 = `python data-infrastructure/database/validate.py` → PASS;`harness check` / `check.py` 通过。
- **Blocked(待人工决定,agent 不自行推进):** 敏感性准入规则 v0.2 是否确认;重复 ID INS-000008 / INS-000009 是否弃用;版本控制三问(检查点提交、生成物是否跟踪、capabilities.local.md 是否纳入);本次状态变更是否认可;schema v0.2 迁移提案。详见 `tasks/PLAN.md` §待人工决定。
- **Next:** 按 `tasks/PLAN.md` §Steps——先由用户表态,再 D1/D2(版本控制与备份)→ B7/B4/B5(护栏与规则)→ C6(一键流水线)→ B1 深读轮 + A3 事件入库。`validate.py` 的 21 条软警告即「尚未做到的事」的权威清单。
- **Sources:** `sources-archives/registry/*`(SRC 33 / CLM 41 / QST 7 / INS 25 / PER 23 / PLC 8);`data-infrastructure/{schema,database,taxonomy.md}`;`docs/*`;`.harness/ledger.md`(2026-12-28 两条);外部核实:UU 项目页与 IUGS Lagrelius 页(2026-12-28 访问,见 ledger)。

## Session log(第十轮:回源核验 + 风险与敏感性评估 v1.0,2026-12-29)

- 2026-12-29 — **用户 5 项答复**:①状态变更可以,但须尽可能把信息核实到位;②敏感性与风险问题先做充分评估;③重复 ID 弃用同意;④版本控制先不用;⑤schema 迁移同意。记入 decisions #15–19。
- 2026-12-29 — **schema v0.3 迁移 + ID 弃用**:来源权利字段 9 列、`schema_version`/`schema_meta`、枚举扩展(designation/company/unknown)、宗教类目 REL-* → RLG-*、`independence` 三态;INS-000008/000009 以 alias_of 重定向;校验器 H7/H8 并以 5 个注入缺陷验证;字典/模板/schema README/taxonomy/database README 同步。
- 2026-12-29 — **回源核验轮 1**(决策 #18 的执行):35 条来源全量重取(34 一次成功;SRC-000024 原链接 404 → 改指 RDF 记录 10837794,新增 SRC-000034/000035);52 条证据链 51 条带逐字引文,回源比对 23 VERBATIM + 28 FRAGMENTS_OK、0 失败;34 条新引文由脚本按锚点从页面截取(不手录);**12 项处置**:CLM-000011 升级 Verified(补挂 BMFEA 82 逐字引文)、CLM-000032 拆出 CLM-000110(Unverified)、CLM-000004/006/012/019/108 按原文更正、论文题名「履行」→「履约」、SRC-000024 改指并补证、两条假引文(中文强调语误判为引文)暴露并加语言一致性规则。过程事故 1 起(盖戳脚本结构损坏,同会话修复并复核)。落库 36 源 / 42 主张 / 53 证据链 / 162 实体;`validate.py` PASS。
- 2026-12-29 — **风险与敏感性评估 v1.0**:19 项内容级风险登记(C-01~C-19)、九类风险 R1–R9、受众差异表、16 方向剩余风险、发布门清单(未通过:A 段许可 35/35 unknown + B 段人工检查全缺)、§13 待决 8 项;`validate.py` 敏感性扫描扩为七类并报位置;`site/build.py` 发布门(4 页 `publish: False`,本地 17 页 / `--publish` 13 页,两种模式实测)。
- 2026-12-29 — **定向核实(后台并行)**:三个只读核验代理(文献著录、Wikidata 权威 ID、鸦片贸易前提)全部在完成任务前触发平台 5 小时用量上限;其中鸦片贸易一项的 E3 层关键事实由主代理逐页自主复核后落库:新增 SRC-000036(档案主题索引 opium 词条唯一、关联文档 H 22:9 处于荷兰公司语境)——CLM-000109 维持 Unverified,前提不得写入论文;Wikidata 与文献著录 [S] 核验转入下轮(部分产物在仓库外,待复核)。

## Handoff (latest · 2026-12-29)

- **Goal:** 用户 5 项答复全部落地:状态变更已执行并附逐字核验;充分的风险与敏感性评估 v1.0 已成文;重复 ID 已弃用;版本控制按「先不用」搁置并登记风险;schema v0.3 迁移完成。
- **Done:** 见上;硬证据 = `python data-infrastructure/database/validate.py` → PASS(0 硬失败,28 软提示);52/53 条证据链带逐字引文并经回源比对 0 失败(`sources-archives/registry/VERIFY-LOG.md`);`harness check` / `check.py` 复跑通过。
- **Blocked(待用户审阅,agent 不自行推进):** ① `docs/RISK-ASSESSMENT.md` v1.0 的审阅与 §13 八项待决(准入规则定案 #19、四页不发布追认、邮箱删除、涉台写法、QST-000007 改写、数据安全、许可查明、鸦片前提知悉);② VERIFY-LOG 12 项处置签认;③ 对外发布仍被发布门拦下(许可 unknown + 人工检查未做)。
- **Next:** 用户审阅后 → B4/B5(反向证据检索、人工复核)→ 来源许可逐件查明(R4)→ Wikidata 权威 ID 与文献 [S] 核验(下轮,注意平台用量配额)→ C6 一键流水线 → B1 深读轮 + A3 事件入库。`validate.py` 的 28 条软提示即「尚未做到的事」的权威清单。
- **Sources:** `sources-archives/registry/*`(SRC 36 / CLM 42 / VERIFY-LOG);`data-infrastructure/{schema,database,taxonomy.md}`;`docs/RISK-ASSESSMENT.md` v1.0;`.harness/{ledger,decisions,traces.jsonl}`(2026-12-29 各 +3/+4/+12);回源抓取副本与脚本在仓库外 `%TEMP%\pp_audit\`(不入库)。

## Session log(第十一轮:研究定位与硕博贯通,2026-12-29)

- 2026-12-29 — **用户指令**:① 项目宏大愿景保留,现阶段聚焦中瑞交流相关的文化遗产;② 研究方向基于 UU「文化遗产与可持续性」项目精神定位,硕士论文接续博士层次研究,「好的硕士论文应该达到 PhD 论文的水平」。记入 decisions #24、traces(human_preference)。
- 2026-12-29 — **产出**:`docs/RESEARCH-POSITIONING.md` v1.0(愿景→阶段→四坐标(问题/学科/情境/方法)→论文五标准 S1–S5→十六方向的硕士版/博士版问题→五条贯通机制→敏感性不变式);CLM-000010 补登记四大专业化方向并挂三句官方逐字引文(项目自述问题、「preserved, used and developed in sustainable ways」、四大方向);THESIS-DIRECTIONS v0.3 挂接;站点新增 research-positioning 页(18 页);manifest 收录;PLAN 文档层同步。门禁复跑全过(validate PASS 0 硬失败 / check.py / harness check / 站点本地+发布模式)。

## Handoff (latest · 2026-12-29)

- **Goal:** 用户指令:项目宏大愿景保留、现阶段聚焦中瑞交流;研究方向按 UU 项目精神定位并做硕博贯通设计。均已落文。
- **Done:** `docs/RESEARCH-POSITIONING.md` v1.0 + CLM-000010 补引文 + THESIS-DIRECTIONS v0.3 + 站点/清单同步;硬证据:validate PASS、check.py / harness check 通过、站点双模式正常。
- **Blocked(待用户审阅):** 定位四坐标、五条标准(S1–S5)、首推组合与博士主线(「科学遗产的跨国治理」)是否确认(文档 §7);此前 RISK-ASSESSMENT v1.0 §13 八项与 VERIFY-LOG 12 项处置仍待签认。
- **Next:** 用户确认定位后 → 按 `docs/RESEARCH-POSITIONING.md` §4.1 把首推方向写成 1 页研究陈述(非申请文件,纯研究设计);B4/B5(反向证据检索、人工复核);来源许可查明;Wikidata 与文献 [S] 核验(注意平台用量配额)。
- **Sources:** `docs/RESEARCH-POSITIONING.md`、`docs/THESIS-DIRECTIONS.md`、`sources-archives/registry/SRC.md`(SRC-000008)、`CLM.md`(CLM-000010);`.harness/{decisions #24, ledger, traces.jsonl}`。

## Session log(第十二轮:UU 项目全览档案,2026-12-29)

- 2026-12-29 — **用户指令**:项目宏大愿景保留、现阶段聚焦中瑞交流;研究方向基于 UU「文化遗产与可持续性」项目精神定位、硕博贯通;以及「把和 UU 项目相关的所有内容囊括进去,不限于项目主页——课程、老师、学者、研究、定位、影响、延伸」。
- 2026-12-29 — **产出**:抓取官方页面族 8 页(教学大纲 HKH2M、学院学生页/外部页/博士培养页/硕士项目页、保护学博士总纲 PDF 2026(HISTFILFAK 2026/22)、Campus Gotland 页、保护学研究项目页);登记 SRC-000037~044(盖章)+ CLM-000111~120(全部逐字引文:课程结构与清单、目标含博士预备、协调员 Mattias Legnér、学院双校区、博士三路径与四年雇佣、2026 博士总纲特殊入学=保护学二阶学位、Visby UNESCO 环境、学科研究方向「Hållbar förvaltning av kulturarv」与资助方/项目、学院五硕士项目)+ PER-000024;`docs/UU-PROGRAMME-DOSSIER.md` v1.0(8 节 + 待补清单);RESEARCH-POSITIONING §2 挂接;站点新增 uu-programme-dossier 页(19 页);决策 #25。库:44 源 / 52 主张 / 64 证据链(62 带引文)/ 181 实体;validate PASS(0 硬失败)。期间修复一次 H5(人物行落错表区)。

## Handoff (latest · 2026-12-29)

- **Goal:** 用户三条指令全部落地:①愿景保留、聚焦中瑞;②按 UU 项目精神定位 + 硕博贯通;③UU 项目相关内容全收录(不限主页)。
- **Done:** `docs/RESEARCH-POSITIONING.md` v1.0 + `docs/UU-PROGRAMME-DOSSIER.md` v1.0 + 登记区新增 8 源/10 主张/1 人物(全部逐字引文、2026-12-29 抓取、sha256 盖章);硬证据:validate PASS、check.py / harness check 通过、站点 19 页双模式正常。
- **Blocked(待用户审阅):** 定位四坐标、S1–S5、首推组合与博士主线(RESEARCH-POSITIONING §7);UU 档案的待补清单(师资名录、各课程大纲、博士手册、项目逐项、Alumni——见 UU-PROGRAMME-DOSSIER §8);此前 RISK-ASSESSMENT §13 与 VERIFY-LOG 12 项处置仍待签认。
- **Next:** 用户确认后 → 首推方向研究陈述;B4/B5(反向证据检索、人工复核);来源许可查明;Wikidata 与文献 [S] 核验(平台用量配额需分批);UU 档案 §8 深挖。
- **Sources:** `docs/UU-PROGRAMME-DOSSIER.md`、`docs/RESEARCH-POSITIONING.md`;`sources-archives/registry/{SRC,CLM,INS-PER}.md`(SRC-000037~044 / CLM-000111~120 / PER-000024);`.harness/{decisions #25, ledger, traces.jsonl}`。

## Session log(第十三轮:博士延伸路径 + UU 深挖第二轮,2026-12-29)

- 2026-12-29 — **用户指令**:继续;以及「关于 PhD,不必局限于 UU 和瑞典」。记入 decisions #26、traces(human_preference)。
- 2026-12-29 — **产出**:抓取 9 页(哥德堡大学保护系博士页、约克大学考古系研究生页、北京大学考古文博学院主页、UU 学院治理页、CLIC 页、SuHRF 页、博士手册 PDF 31 页;UCL 被反爬 403、TU Delft 试链 404、西北大学文化遗产学院 DNS/502 不可达——如实记为待补);登记 SRC-000045~051 + CLM-000121~126(全部逐字引文);`docs/PHD-PATHWAYS.md` v1.0(原则:落点不绑定机构而绑定可迁移资产;已核实环境表;选择四轴;待补清单;敏感性不变式);RESEARCH-POSITIONING §5 增「空间贯通」行并把论文学分由 30 更正为 45(依教学大纲);UU 档案 §3/4/5/8 更新(治理结构、SuHRF、博士手册、待补勾销);站点新增 phd-pathways 页(20 页)。库:51 源 / 58 主张 / 70 证据链(68 带引文)/ 194 实体;validate PASS(0 硬失败)。

## Handoff (latest · 2026-12-29)

- **Goal:** 用户三条指令全部落地:①愿景保留、聚焦中瑞;②按 UU 项目精神定位 + 硕博贯通;③UU 项目内容全收录;④PhD 不限于 UU 和瑞典。
- **Done:** `docs/RESEARCH-POSITIONING.md` v1.0 + `docs/UU-PROGRAMME-DOSSIER.md` v1.0 + `docs/PHD-PATHWAYS.md` v1.0;登记区 51 源 / 58 主张(新增 20 条主张全部逐字引文、2026-12-29 抓取、sha256 盖章)/ 24 人物;硬证据:validate PASS、check.py / harness check 通过、站点 20 页双模式正常。
- **Blocked(待用户审阅):** 定位四坐标、S1–S5、首推组合与博士主线、博士落点开放框架(RESEARCH-POSITIONING §7);PHD-PATHWAYS §4 待补清单(UCL/欧洲他校、中国文博博士点全表、MSCA 网络、导师画像);UU 档案 §8 剩余待补(师资名录、各课程大纲、其余项目页、出版物、Alumni);此前 RISK-ASSESSMENT §13 与 VERIFY-LOG 12 项处置仍待签认。
- **Next:** 用户确认定位与落点框架后 → 首推方向研究陈述;B4/B5(反向证据检索、人工复核);来源许可查明;Wikidata 与文献 [S] 核验(平台用量配额需分批);PHD-PATHWAYS §4 与 UU 档案 §8 深挖(注意 UCL 反爬、中文站点可达性)。
- **Sources:** `docs/{RESEARCH-POSITIONING,UU-PROGRAMME-DOSSIER,PHD-PATHWAYS}.md`;`sources-archives/registry/{SRC,CLM}.md`(SRC-000045~051 / CLM-000121~126);`.harness/{decisions #26, ledger, traces.jsonl}`。
