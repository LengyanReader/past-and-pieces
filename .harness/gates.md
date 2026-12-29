# Gates — Definition of Done

> Gate strictness: **standard**
> Every criterion starts `false`. It may be set `true` only after the required evidence is attached (M0.3).
> **仪器对应(M3.10):** 每条硬门写明用哪个仪器测量;仪器测不到的,不得借别的仪器的通过来打勾。最后全量复核:2026-12-29(2026-12-28 首查)。

## Hard gates · 硬门 (mechanical)

- [x] 引用到的文件全部存在且无模板占位符 · 仪器:`python .harness/check.py .` + `harness check --dir .` · 证据:2026-12-28 两者均通过
- [x] `.harness/manifest.json` 合法 · 仪器:同上
- [x] 每次会话变更后 `harness check` 仍通过 · 证据:2026-12-28 通过
- [x] 消息编号 `[n]` 可解析到 `raw_ref/chatgpt-share-2026-12-27.md` 的消息标题;`[1]` / `[3]` 解析到 `raw_ref/chatt1.md` 第 2–676 / 678–1691 行 · 证据:2026-12-28 机械检查 278 处全部可解析(只读审计脚本)
- [x] `raw_ref/` 只读 · 证据:2026-12-28 `git status` 显示 raw_ref 无改动
- [x] 数据库条目遵循数据字典:必填字段、枚举、外键、已核实主张必有证据链、登记区 ID 与库一一对应 · 仪器:`python data-infrastructure/database/validate.py`(硬门) · 证据:2026-12-28 PASS,0 硬失败
- [x] **研究方向敏感性准入**:所有登记方向(THS)已定级;中高 / 高不纳入;中仅限定子课题 · 仪器:`validate.py` H6 · 证据:2026-12-28 PASS(16 个方向)
- [x] 事实 / 解释 / 评价 / 法律主张 / 规范建议分列(对话 [13] 10.1)· 仪器:`validate.py` H3(claim_type 词表) · 证据:41/41 条主张 claim_type=historical_fact;评估类内容在 D02 另标 Assessment。注:CLM-000008 等少数主张含机构评价语句,已在登记区注明
- [x] 双语交付:术语表同步;专名、ID、标识符照录;不可译词音译 + 加注(M4.10)· 证据:`docs/SWEDISH-SOURCES.md`(原文 + 工作译文 + 术语注)、`docs/PROJECT_OVERVIEW.md` §10 术语表
- [ ] **证据链落到原文**:每条已核实主张 ≥ 1 条带原文引述(quote)与定位(span)的证据链(M4.16)· 仪器:`validate.py` 软警告 + 回源比对脚本(仓库外,方法见 `registry/VERIFY-LOG.md` 轮次 1)· 现状:quote 52/53(唯一无引文的是未核实主张的语境链接,设计如此),回源比对 0 失败(23 VERBATIM + 28 FRAGMENTS_OK,2026-12-29);span 0/53 → 未达标(定位/页码仍缺)
- [ ] **人工复核记录**:已核实主张经用户复核并留痕 · 现状:0/42(checked_by 均为 agent;VERIFY-LOG 12 项处置待签认)
- [ ] **工作已提交版本库**:`git status` 干净或仅剩有意不跟踪的生成物 · 现状:约 50 个文件未提交——用户 2026-12-29 决定「先不用」(decisions #16),单点丢失风险已登记于 RISK-ASSESSMENT R7
- [x] **对外构建发布门**:`site/build.py --publish` 不生成并清除 `publish: False` 的 4 页(对话存档/对话原文/学习计划/工作手册),导航与首页零引用 · 仪器:构建后检查 `site/pages/` 清单与 `index.html` 链接数 · 证据:2026-12-29 两种模式实测(本地 17 页 / 发布 13 页)

## Soft gates · 软门 (human judgment)

- [ ] Deliverable matches the stated goal.(用户审阅)
- [ ] 概览文档的取舍与详略符合用户预期(用户审阅)
- [ ] 中文语域自然,无翻译腔/欧化句式(M4.14)
- [ ] **敏感性准入规则 v0.2 经用户确认**(低可作主方向 / 中限定子课题 / 中高与高不纳入;`decisions.md` #9)—— v1.0 评估已成文(`docs/RISK-ASSESSMENT.md`,2026-12-29),待用户审阅后定案(decisions #19 开放)
- [ ] 本次状态变更经用户认可(`tasks/PLAN.md` §本次状态变更)
- [ ] **对外发布前的人工门**:论文 / 站点 / 数据集发布前,敏感段落与在世人物条目经用户复核——`docs/RISK-ASSESSMENT.md` v1.0 §12 发布门清单(当前未通过:A 段许可 unknown + B 段人工检查全缺)

## Evidence rule · 证据规则

- Evidence is a first-class artifact (a test result, a file, a log line, a screenshot). No evidence → no pass.
- An independent evaluator (fresh context, no write access) confirms the hard gates where possible.
- 仪器必须测量它所证明的那条门:结构检查(`harness check`)只证明文件存在与 manifest 合法,不证明任何主张有来源。
- 对话转写的完整性证据:SHA-256 `9652ac872eb9bdcad874ba384d722a288714f4db5add1af58d8e37dd0fb027d8`(原始 HTML,2026-12-27 经代理获取);[1]、[3] 已由 `raw_ref/chatt1.md` 恢复(2026-12-27),不凭推断填补(M0.4)。
