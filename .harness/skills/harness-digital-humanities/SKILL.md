---
name: harness-digital-humanities
description: Derived agent workflow for "为长期文化遗产研究仓库 Past & Pieces(中瑞物质文化遗产交流)建立资料与数据库基础设施:系统采集、核实、关联" (domain digital-humanities; modules M0, M1, M2, M3, M4, M5, M6, M7, M8). Load when resuming this project's agent work to apply its context, memory, verification, and governance rules.
---

# harness-digital-humanities — task harness skill

> Portable [Agent Skills](https://agentskills.io) skill emitted by **harness-factory**.
> Load it whenever you resume this project's agent work: it carries the derived invariants,
> gates, and the load-on-trigger index.

**Derived for:** 为长期文化遗产研究仓库 Past & Pieces(中瑞物质文化遗产交流)建立资料与数据库基础设施:系统采集、核实、关联全球文化遗产研究资料,产出文档与知识库,
**Domain:** Digital humanities (`digital-humanities`) · **Modules:** M0, M1, M2, M3, M4, M5, M6, M7, M8
**Capabilities:** baseline-discipline, verification-gate, resumable-memory, traceable-sources, self-improving-loop, tool-use, human-review-gate, sandboxed-execution, portable-skills, ambition-elevation, expert-instruments, cross-field-crew, bidirectional-capability-flow, context-budget-policy, untrusted-content-discipline, durable-execution, cost-budget-caps, eval-driven-development, loop-discipline, graph-orchestration, ontology-as-contract, entity-resolution, evidence-bounded-generation, schema-evolution

## What this skill enforces

| M0 | Meta-principles / 元原则 | Truth and traceability outrank speed; automate only observe/record/rank |
| M1 | Context engineering / 上下文工程 | Context is a finite, scarce resource - curate, don't dump |
| M2 | Long-running agents / 长时程 agent | Externalize memory; advance incrementally; make every run resumable |
| M3 | Verification & gates / 验证与门禁 | Define done before work; verify the verifier; hard vs soft gates |
| M4 | Provenance & integrity / 来源与完整性 | Every fact traceable to a primary source; uncertain means uncertain |
| M5 | Self-evolution / 自演化 | signal -> audit -> mutation -> journal, human-gated |
| M6 | Tools & skills / 工具与技能 | Minimal toolset; biased errors; skills load progressively |
| M7 | Change governance / 变更治理 | Single source of truth; reviewable diffs; no unsolicited destructive acts |
| M8 | Collaboration & sessions / 协作与会话 | Explicit contracts; escalate decisions; hand off with state |

## How to use it

1. Read `AGENTS.md` at the project root — it holds the load-bearing invariants (M0).
2. Keep durable state in `tasks/PROGRESS.md` (and `.harness/ledger.md` when present); resume from it (M2).
3. Obey the gates in `.harness/gates.md`; run `python .harness/check.py` before declaring done (M3).
4. Load only the module you need (progressive disclosure — M1/M6); do not dump every doc into context.
5. Log irreversible decisions in `.harness/decisions.md` when present (M8).

## Gates

- [ ] All referenced files exist and are fully rendered (no template placeholders).
- [ ] `.harness/manifest.json` validates.
- [ ] Every load-bearing claim has a source + access date, or is marked `unverified`.
- [ ] Deliverable matches the stated goal.
- [ ] Reviewer approved the deliverable.

## Index

The load-on-trigger index lives in `.harness/skills/README.md`.
