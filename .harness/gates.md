# Gates — Definition of Done

> Gate strictness: **standard**
> Every criterion starts `false`. It may be set `true` only after the required evidence is attached (M0.3).

## Hard gates · 硬门 (mechanical)

- [x] All referenced files exist and are fully rendered (no template placeholders). · 证据:`harness check --dir .` 输出为空(无 problems),2026-12-27
- [x] `.harness/manifest.json` validates. · 证据:同上
- [x] Every load-bearing claim has a source + access date, or is marked `unverified`. · 证据:`docs/PROJECT_OVERVIEW.md` 每条关键陈述带消息编号 [n];对话原文见 `raw_ref/chatgpt-share-2026-12-27.md`(含访问日期 2026-12-27 与 SHA-256)
- [ ] `harness check --dir .`(或 `PYTHONPATH=<HF>/src python -m harness_factory check --dir .`)每次会话变更后仍通过
- [ ] 消息编号引用 [n] 必须能在 `raw_ref/chatgpt-share-2026-12-27.md` 中解析;无法解析即悬空引用(M4.16),不得入库
- [ ] `raw_ref/` 只读:只追加原始资料与转写,不修改既有内容;任何再获取须记录新元数据行
- [ ] 数据库条目(将来)遵循核实状态机:每条来源记录带 source_id + URL/identifier + access_date;不确定信息不得自动填充为事实
- [ ] 双语交付:双语术语表同步更新;专名、ID、标识符照录不翻译;不可译词音译 + 加注(M4.10)
- [ ] 事实 / 解释 / 评价 / 法律主张 / 规范建议分列(对话 [13] 10.1),不得混在同字段

## Soft gates · 软门 (human judgment)

- [ ] Deliverable matches the stated goal.(用户审阅)
- [ ] 概览文档的取舍与详略符合用户预期(用户审阅)
- [ ] 中文语域自然,无翻译腔/欧化句式(M4.14)
- [ ] 与硕士论文选题的衔接方向是否认可(用户判断)

## Evidence rule · 证据规则

- Evidence is a first-class artifact (a test result, a file, a log line, a screenshot). No evidence → no pass.
- An independent evaluator (fresh context, no write access) confirms the hard gates where possible.
- 对话转写的完整性证据:SHA-256 `9652ac872eb9bdcad874ba384d722a288714f4db5add1af58d8e37dd0fb027d8`(原始 HTML,2026-12-27 经代理获取);已知缺失 [1]、[3] 如实标注,不凭推断填补(M0.4)。
