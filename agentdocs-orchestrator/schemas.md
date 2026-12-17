# Schemas: Artifact Contracts

本文件定义最小语义契约，模板见 [templates.md](templates.md)。标题使用下列稳定英文名，也接受语义等价的中文标题；字段可用表格、列表或 YAML 表达，不要求精确大小写、标点或 emoji。
执行映射遵循 [execution-adapters.md](execution-adapters.md)，记忆与收尾分别遵循 [memory-policy.md](memory-policy.md)、[cleanup-policy.md](cleanup-policy.md)。

兼容已有产物：按现存语义与实际证据恢复，仅补本次验收、安全归档及清理所需的信息。
不因缺少新章节、字段或新模板重写历史文件，不重建已删除 runtime；旧状态别名需明确映射至规范状态并记录依据。

## Routing and Authority

| chosen_mode | 必需编排产物 |
|-------------|--------------|
| Direct | 无；评估与任务记录留在当前上下文，不创建编排文件 |
| Lightweight | 仅 workflow；不创建 runtime、master plan 或独立执行结果文件 |
| Full orchestration | workflow、`runtime/<task-id>/master_plan.md`、`runtime/<task-id>/final_output.md` |

先按持久化和恢复需求选模式，再按真实能力选执行器。平台是否可用只影响执行器，不改变持久化模式；不使用数字评分阈值。
原生派发与原生结果可承载工作单元契约，无须另建 `agent_tasks/` 或 `results/` 文件。Full 中须在 master plan 或 final output 保存可持久读取的证据摘要；仅有易失句柄不足以验收或清理。
workflow 是协调者确认的状态权威，master plan 是镜像；执行者结果只提供证据。`status_owner: coordinator`，执行者不写共享计划。
下文 master plan、final output、工作单和文件式结果路径均为活动期创建位置。可选暂存后通过 Closure manifest 的 `runtime_path` 定位保留文件，不按旧路径重建；Direct 仍无产物。
`done` 为保留容器名，不能作为任务 ID；`runtime/`、`runtime/done/`、根级 `done/` 均不可作为任务移动/删除目标。

## Complexity Assessment

以下字段必须可映射；Direct 在上下文记录，其他模式写入 workflow。

| 字段 | 语义 |
|------|------|
| atomic_steps | 有验收意义的原子步骤数 |
| parallel_streams | 独立有用流的数量及简短说明，0 表示无 |
| persistence_needed | 是否需要持久化协调及原因 |
| runtime_needed | 是否需要外部进程、恢复或逐次尝试运行时及原因 |
| chosen_mode | Direct / Lightweight / Full orchestration |
| routing_rationale | 持久化需求与模式选择的依据 |
| executor_capabilities | 实际发现的执行、并发、收集、释放能力及用户限制 |

`modules_or_systems`、`long_step_over_5_min`、`persisted_review_artifacts` 可补充背景。
`total_score`、`opencode_available` 仅作可选历史字段，不参与路由。

## Work Unit

workflow 的 Implementation Plan 按稳定逻辑 ID 保存以下字段；Full 镜像到 master plan，派发时传给执行者。记录尚无值时明确写 `none`、`未派发` 或 `待验证`。

| 字段 | 必需内容 |
|------|----------|
| task_id | 稳定 ID，如 T-01；重试不改 ID，与工作流目录的 `<task-id>` 区分 |
| acceptance | 可检查的验收条件 |
| deps / dependencies | 前置逻辑任务 ID 列表；空列表表示无依赖，两种字段名等价 |
| allowed_files | 准确允许写入的文件范围；只读为 [] |
| executor | coordinator、执行器标识或实际原生成员名称 |
| handle | 真实分配、任务或进程句柄；同步无句柄明确记 none |
| attempt | 尝试序号；首次执行为 1，重试递增，未开始为 0 |
| expected_output / output | 预期交付及实际路径或摘要引用，清楚区分二者 |
| verification / evidence | 验收方法、实际结果、证据路径或持久摘要及来源 |
| status / status_owner | 状态见 state-machine.md；所有者为 coordinator |

## Workflow Document

路径：`.agentdocs/workflow/<task-id>.md`；归档：`.agentdocs/workflow/done/<task-id>.md`。
必需章节：Task Overview、Current Analysis、Solution Design、Complexity Assessment、Implementation Plan、Notes、Closure。
Task Overview 记录工作流 ID、原始目标与范围；分析记录约束，设计记录方案与验证策略。
Implementation Plan 覆盖 Work Unit 契约，并保留可追踪的 TODO；如 `- [ ] T-01: pending`、`- [x] T-02: completed`。emoji 可选，显式状态优先；abandoned 不冒充已验收。
Notes 记录范围变化、失败、重试、废弃、重开和下游影响；不得静默删去逻辑任务。

Closure 必须包含：

- manifest 表：`exact path/handle`、`owner`、`action`、`actual result`；执行前列清单，执行后逐项回填。
- 清单覆盖工作流及归档目标、runtime/输出/尝试证据、临时文件和锁、原生分配句柄、索引入口、受影响知识与证据目标；不适用项说明原因。
- 写入者关闭的实际核验及证据；未知状态明确保留并阻止归档。
- `memory` 决策：completed + 主题路径；skipped (no-new-knowledge)；或 not applicable + 原因。
- `evidence_destination`：最小持久证据的准确路径、来源与保留理由；无需额外证据时注明原因。
- `archive_path`：准确归档目标及实际移动结果，未归档时记阻塞。
- `runtime_path`：实际 runtime 目录；未移动为活动路径，已移动为核验后的暂存路径，无 runtime 或已删除时说明实际状态及原准确路径；部分移动时列两处实际残留。
- `relocation`：未选用记 not selected；选用则含准确 `source`、`target`、`task_identity`、`move_status`（planned / moved / blocked / partial / unknown）及 `verification_before`、`verification_after`；记录碰撞、中断或部分移动的事实，不把计划当结果。
- `cleanup`：completed 或 retained；收尾前可记待处理，不宣称已完成。
- retained 每项记录准确 path/handle、owner、reason、next_action 及适用复查条件；部分成功整体仍为 retained。

归档与清理分开判定；满足归档门槛后可保留 runtime，不能因此判实施失败，也不能声称已清理。
明确授权并核验通过后直接删除；无删除授权时原地保留并记 retained；可选 MOVE 严格遵循 [cleanup-policy.md](cleanup-policy.md#optional-runtime-staging)，移动后仍 retained，不复制永久 runtime 档案。
workflow 归档与 runtime 移动均须重算双向链接、回填 manifest 各项实际位置并前后验证；未知归属原地保留，冲突或部分移动不覆盖、合并或重做。

## Runtime Master Plan

路径：`.agentdocs/runtime/<task-id>/master_plan.md`；仅 Full 必需。
必需章节：Workflow Reference、Task Decomposition、Execution Log、Verification、Final Output。
Workflow Reference 指向权威 workflow，注明镜像同步时间/依据及状态所有者。
Task Decomposition 表至少含 task_id、acceptance、deps、output、status、executor、attempt、handle；同一行或关联记录补齐 allowed_files、expected_output、verification/evidence、status_owner。
Execution Log 按 task_id + attempt 记录派发、收集、失败、重试、同步及句柄状态，保留前次证据。
Verification 记录验收、范围检查、实际结果与持久证据摘要；原生结果保留来源句柄和必要结论。
Final Output 指向 final_output.md，记录生成状态；runtime 删除前将必要证据迁入 workflow 或 evidence 并更新引用。

## Worker Task

仅文件式交接需要独立文件，可置于 `runtime/<task-id>/agent_tasks/<task_id>-attempt-<n>.md`。
必需章节：Task Information、Input、Task Description、Expected Output、Constraints。
Task Information 元数据：task_id、deps、allowed_files、acceptance、expected_output、status_owner；并关联 executor、attempt、handle（派发后由协调者捕获）。
原生派发须传递相同语义。Constraints 明确执行者只返回证据和计划变更建议，不修改 workflow 或 master plan。

## Worker Result

可为原生返回或 `runtime/<task-id>/results/<task_id>-attempt-<n>.md`，不强制单独建文件。
必需章节/等价语义：Execution Summary、Output Result、Verification、Warnings and Errors、Plan Sync Confirmation。
Execution Summary 关联 task_id、executor、attempt、handle 和尝试结果；Output Result 给实际交付与证据位置。
Verification 对照 acceptance 与 allowed_files 记录方法、实际结果及局限；警告、失败和下游影响不得省略，可写 none。
Plan Sync Confirmation 默认 `pending coordinator`；只有协调者实际批准并应用同步后，才引用其确认人、时间、workflow 位置和 Full 镜像依据。执行者不得凭推测宣称已同步。

## Final Output

路径：`.agentdocs/runtime/<task-id>/final_output.md`；仅 Full 必需。
必需章节：Execution Summary、Original Goal、Completion Status、Integrated Results、Verification、Notes。
Completion Status 按稳定 task_id 引用协调者确认的状态、attempt 与工作流；包含废弃理由和目标缺口。
Integrated Results 记录集成交付及原生结果的持久证据摘要或其引用；Verification 给验收实际结果与证据。
Notes 记录失败/重试依据、残余风险、记忆和收尾记录入口；报告必须反映维护后的计划，不能自行成为状态权威。

## Index Navigation

路径：`.agentdocs/index.md`；纯导航默认不超过 80 个非空行、10 条全局规则。
最小章节：Global Rules、Knowledge、Current Task、Archive；只链接实际存在的主题、当前 workflow 和归档目录。
无主题或活动任务时注明 none，不创建空文件凑导航，不保留占位链接。
归档后移除当前入口，不追加已完成历史、逐任务总结或原始结果。既有索引不是 Direct 模式新建产物的理由。

## Topic Knowledge

路径：`.agentdocs/knowledge/<topic>.md`；仅有可复用知识时创建或更新，每主题约 200 行以内。
最小章节：Provenance、Current Conclusions、Scope、Verification、Replaced Rules、References。
记录来源工作流/证据、更新时间、当前结论及假设、适用边界、验证依据和被替代规则的原因/新入口；无替代项写 none。
更新原条目、合并重复内容；超限按语义拆分并更新引用，不按日期堆日志。
