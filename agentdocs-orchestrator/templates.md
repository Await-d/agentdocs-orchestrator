# Templates: Minimal Artifact Set

契约见 [schemas.md](schemas.md)，状态见 [state-machine.md](state-machine.md)。接受等价中文标题；emoji 不影响语义。占位项应填写实际值，无值写明原因。
Direct 不创建编排文件；Lightweight 仅用 workflow；Full 增加 master plan 和 final output。工作单与结果可通过原生接口传递，无须复制成独立文件。
下列 runtime 路径均为活动期创建位置；可选 MOVE 后按归档 workflow 的 Closure manifest 中实际 `runtime_path` 定位 master/final/result 等文件，不重建旧路径。

## Workflow Document

路径：`.agentdocs/workflow/<task-id>.md`；Lightweight / Full 使用。

```markdown
# Workflow: <task-id>

## Task Overview
[工作流 ID、原始目标、范围]

## Current Analysis
[约束、风险、现状]

## Solution Design
[方案、交付、验证策略]

## Complexity Assessment
- atomic_steps: [数量]
- parallel_streams: [数量与说明]
- persistence_needed: [yes/no + 原因]
- runtime_needed: [yes/no + 原因]
- chosen_mode: [Lightweight / Full orchestration]
- routing_rationale: [持久化及恢复需求依据]
- executor_capabilities: [实际执行/并发/收集/释放能力与限制]

## Implementation Plan
status_owner: coordinator
- [ ] T-01: pending — [任务描述]

| task_id | acceptance | deps | allowed_files | expected_output | output | status | executor | attempt | handle |
|---------|------------|------|---------------|-----------------|--------|--------|----------|---------|--------|
| T-01 | [可检查条件] | [] | [准确范围或 []] | [预期交付] | 未产出 | pending | coordinator | 0 | 未派发 |

- verification/evidence: T-01 — [方法、实际结果、证据路径/持久摘要与来源；未执行记待验证]

## Notes
[范围变更、失败/重试/废弃/重开理由、下游影响、协调者同步依据]

## Closure
| exact path/handle | owner | action | actual result |
|-------------------|-------|--------|---------------|
| .agentdocs/workflow/<task-id>.md | coordinator | 归档至下述目标 | 待处理 |
| [本任务 runtime/输出/尝试证据/临时文件/锁/句柄，逐项列出] | [归属] | [关闭/保留/迁移/删除] | 待处理 |
| [索引当前入口/受影响知识/证据目标，逐项列出] | coordinator | [更新/移除入口/保留] | 待处理 |

- writers: [已知写入者、关闭/释放核验及来源；未知则阻止归档]
- memory: [completed + 主题路径 / skipped (no-new-knowledge) / not applicable + 原因]
- evidence_destination: [准确持久路径、来源、保留理由；无需额外证据则说明]
- archive_path: .agentdocs/workflow/done/<task-id>.md — [实际结果或阻塞]
- runtime_path: [实际准确目录；无/已删除写状态及原路径；部分移动列两处残留]
- relocation: [未选用为 not selected；选用时展开下列字段]
  - source: .agentdocs/runtime/<task-id>/
  - target: .agentdocs/runtime/done/<task-id>/
  - task_identity: [工作流 ID、归属清单及内容身份依据]
  - move_status: [planned / moved / blocked / partial / unknown；实际结果]
  - verification_before: [completed、验收、已归档、写入停止/释放、全部归属、真实路径/符号链接、目标不存在、链接映射]
  - verification_after: [两端实际路径/内容/身份、manifest 实际位置、workflow/runtime 链接核验；中断列阻塞]
- cleanup: [待处理；核验后填 completed / retained]
- retained: [每项 path/handle、owner、reason、next_action、适用复查条件；无则 none]
```

清单按实际项展开，不用笼统路径替代准确归属；收尾依据 [cleanup-policy.md](cleanup-policy.md)。归档成功不等于清理完成。
授权明确且核验通过后直接删除 runtime；无删除授权时原地保留；暂存是可选 MOVE，仍为 retained。未知归属阻止整目录移动与删除并原地保留；碰撞停止，部分移动不重做、不重建、不盲删两端。
`done` 不作任务 ID；runtime 根、runtime/done 与根级 done 容器均不可作为任务移动/删除目标。移动 workflow 和 runtime 时分别重算双向链接并前后核验。
Direct 在上下文使用同样七个 Complexity Assessment 字段，将 chosen_mode 填为 Direct，不新建 workflow。

## Runtime Master Plan

路径：`.agentdocs/runtime/<task-id>/master_plan.md`；仅 Full。

```markdown
# Master Plan: <task-id>

## Workflow Reference
- workflow: .agentdocs/workflow/<task-id>.md
- status_owner: coordinator
- mirror_sync: [确认人、时间、workflow 状态依据]

## Task Decomposition
| task_id | acceptance | deps | output | status | executor | attempt | handle |
|---------|------------|------|--------|--------|----------|---------|--------|
| T-01 | [验收条件] | [] | 未产出 | pending | [实际成员名/执行器/coordinator] | 0 | 未派发 |

- T-01: allowed_files=[准确范围或 []]; expected_output=[预期交付]; verification/evidence=[方法、实际结果与证据入口]

## Execution Log
[按 task_id + attempt 记录派发、收集、失败、重试、句柄状态和协调者同步；保留各次证据]

## Verification
[验收与允许范围检查、实际结果、原生来源句柄及持久证据摘要；待验证项明确列出]

## Final Output
- path: .agentdocs/runtime/<task-id>/final_output.md
- generation: [待生成/实际结果]
```

## Worker Task

原生派发可直接传下列语义；文件式交接路径：`runtime/<task-id>/agent_tasks/<task_id>-attempt-<n>.md`（相对 `.agentdocs/`）。

```markdown
# Worker Task: T-01

## Task Information
- task_id: T-01
- deps: []
- allowed_files: [准确写入范围；只读为 []]
- acceptance: [可检查条件]
- expected_output: [交付格式与位置/原生返回]
- status_owner: coordinator
- executor: [实际原生成员名/执行器]
- attempt: 1
- handle: [协调者派发后捕获；同步无句柄为 none]

## Input
[输入与已满足依赖的证据]

## Task Description
[单个有验收意义的工作单元]

## Expected Output
[结果内容、证据及失败信息要求，与元数据一致]

## Constraints
仅在 allowed_files 内执行；返回结果、验收证据及计划变更建议。
共享 workflow 与 master plan 由协调者维护，执行者不修改。
```

## Worker Result

原生返回可直接承载；可选路径：`runtime/<task-id>/results/<task_id>-attempt-<n>.md`（相对 `.agentdocs/`）。

```markdown
# Worker Result: T-01

## Execution Summary
- task_id: T-01
- executor: [实际成员名/执行器]
- attempt: 1
- handle: [真实句柄或 none]
- attempt_result: [实际执行结果；不代表协调者验收完成]

## Output Result
[实际交付路径/内容、证据位置与原生来源的持久摘要]

## Verification
[对照 acceptance 与 allowed_files：方法、实际结果、证据及局限]

## Warnings and Errors
[警告、失败、下游影响、建议计划调整；无则 none]

## Plan Sync Confirmation
pending coordinator
[收到实际批准并应用同步的确认后，可记录确认人、时间、workflow 位置及 Full 镜像依据]
```

## Final Output

路径：`.agentdocs/runtime/<task-id>/final_output.md`；仅 Full。

```markdown
# Final Output: <task-id>

## Execution Summary
[执行结果摘要、workflow 权威来源、协调者确认依据]

## Original Goal
[原始目标与最终范围]

## Completion Status
| task_id | status | attempt | coordinator confirmation |
|---------|--------|---------|--------------------------|
| T-01 | [workflow 已确认状态] | [序号] | [位置、确认人及时间] |

[废弃理由及剩余目标缺口；无则 none]

## Integrated Results
[集成交付、结果引用；原生结果以持久摘要记录来源、结论和必要证据]

## Verification
[验收方法、实际结果、证据路径、未解决项]

## Notes
[失败/重试证据、风险、workflow Closure 入口、证据迁移目标与保留项]
```

runtime 删除前迁移必要证据并更新引用；final output 不能成为唯一长期证据副本。

## Index Navigation

路径：`.agentdocs/index.md`；默认最多 80 个非空行、10 条全局规则。归档后移除当前任务入口，通过目录发现归档，不追加完成历史。

```markdown
# Knowledge Index

## Global Rules
- [跨任务关键约束；最多 10 条]

## Knowledge
- [主题](knowledge/<topic>.md) — [适用范围]

## Current Task
- [当前任务](workflow/<task-id>.md) — [目标]

## Archive
- [归档目录](workflow/done/)
```

## Topic Knowledge

路径：`.agentdocs/knowledge/<topic>.md`；约 200 行以内，超限按语义拆分，仅复查受影响主题。更新原条目，避免重复任务总结。

```markdown
# Knowledge: <topic>

## Provenance
[来源 workflow/证据路径、更新时间]

## Current Conclusions
[当前可用结论；明确标注待验证假设]

## Scope
[适用边界、前提与例外]

## Verification
[验证方法、实际依据与局限]

## Replaced Rules
[被替代条目、原因、新入口及来源；无则 none]

## References
[有效来源链接；必要历史留在归档 workflow 或最小证据集中]
```
