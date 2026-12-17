# State Machine: Task and Workflow Status Contract

workflow 是协调者确认的状态权威；Full 的 master plan 镜像该状态。执行者报告进度与证据，只有协调者更新共享计划。标题允许等价中文，emoji 可选，显式状态语义优先。
字段与模板分别见 [schemas.md](schemas.md)、[templates.md](templates.md)。Direct 在上下文采用同样验收原则，不因此创建文件。

## Status Values

| 状态 | 含义 | 所有者 |
|------|------|--------|
| pending | 依赖已满足，尚未开始 | coordinator |
| waiting | 依赖未满足，不能派发 | coordinator |
| running | 本次尝试已派发/开始，等待结果及验收确认 | coordinator |
| completed | 验收通过且 workflow 与适用镜像已同步 | coordinator |
| failed | 本次尝试失败或取消，等待明确处置 | coordinator |
| abandoned | 有意终止该逻辑任务并记录理由 | coordinator |
| archived | 仅工作流级：已通过归档门槛并移至 workflow/done/ | coordinator |

原生进程退出、成员回复或平台显示 done 只代表执行事件，不代表 completed。
不增加 submitted 或 Retrying 状态；收集、验收、同步进度记录在日志中。

## Allowed Transitions

| 流转 | 条件与记录 |
|------|------------|
| pending → waiting | 发现依赖未满足，记录阻塞 |
| waiting → pending | 所有必要依赖已完成，经协调者确认 |
| pending → running | 依赖已满足，记录 executor、attempt、真实 handle |
| pending / waiting → abandoned | 明确放弃理由并处理下游影响 |
| running → completed | 验收及同步门槛全部通过 |
| running → failed | 执行失败、验收失败或取消，保存本次证据 |
| failed → running | 明确重试决定，依赖仍就绪，attempt++，关联新句柄/无句柄说明 |
| failed → abandoned | 明确停止重试，记录理由及依赖影响 |
| completed → pending | 显式重开：记录失效原因、证据、协调者决定并重评下游；依赖未满足再转 waiting |
| workflow → archived | 仅工作流级，满足下述归档门槛且移动已核验 |

waiting 不直接进入 running；先确认就绪转 pending。禁止把单个任务写成 archived。
其他流转不因补一句备注就合法；应先调整计划，依照上述路径执行。

## Completion Contract

协调者按稳定 task_id 核对后，才能将任务标为 completed：

1. 预期交付存在，实际输出及 allowed_files 范围检查符合约定。
2. acceptance 逐项通过，verification/evidence 记录方法、实际结果、来源及局限。
3. workflow 的 Implementation Plan 状态与 TODO 已更新；Full 对应 master plan 行同步完成。
4. 新增、废弃、失败、重试、范围变化或计划外工作已写入计划和 Notes。
5. 下游依赖已重评；可运行节点转 pending，仍阻塞的保持 waiting。

同步部分失败时记录阻塞并修复镜像，不宣称 completed；执行者的“成功”报告不能覆盖此门槛。
原生结果可由 master plan/final output 的持久证据摘要承载，无须单独结果文件；仅有易失句柄不够。

## Failure, Cancellation and Retry

- 每次失败记录 task_id、attempt、handle、观察结果、证据、重试/废弃决定和下游影响。
- 首次尝试为 1；重试保留逻辑 ID、递增 attempt，保存前次证据，不能覆盖失败依据。
- failed → running 前重新检查依赖；未就绪则保持 failed 并记录阻塞，不能借重试绕过依赖。
- 取消运行中的分配映射为 running → failed，核验写入者退出，再明确选择 abandoned 或重试；禁止直接当作 completed。
- 尚未运行的工作可按 pending / waiting → abandoned 有意取消，须记录原因。
- completed 验收失效必须显式重开；复用同一逻辑 ID，保留历史验收与失效证据，不能静默改结果。

## Dependency Rules

- deps 构成 DAG；任务只有在所有必要前置任务 completed 后才可派发。
- 上游 failed、abandoned 或重开时，重评受影响下游的验收、运行状态及产物有效性。
- 下游尚未启动且依赖不满足时置 waiting；已运行时先处理取消与失败，避免继续写入失效结果。
- 下游 completed 的验收也已失效时，显式重开并记录依据；仍有效则记录判断证据。
- 需要移除或替换废弃依赖时，协调者明确改计划并写理由，不把 abandoned 自动视为 completed。

## Workflow Archival

归档必须同时满足 [cleanup-policy.md](cleanup-policy.md) 的门槛：

- 所有任务 completed 或有明确理由的 abandoned；目标缺口与依赖影响已说明，不要求所有任务都 completed。
- 验收证据、workflow TODO、实际结果及 Full 的 master plan 一致；Full 已生成 final_output.md。
- 记忆决定按 [memory-policy.md](memory-policy.md) 记录为 completed、skipped (no-new-knowledge) 或 not applicable，并提供所需路径/原因。
- 所有已知写入者已退出或释放写入权，无 running、活跃写入者或未知写入状态。
- Closure manifest 已列准确路径/句柄、owner、action、actual result；必要证据已持久保存且引用有效。
- 归档目标无冲突，移动至 workflow/done/<task-id>.md 并核验；索引移除当前任务入口，不追加完成历史。

archived 只描述工作流。归档与 runtime 删除是独立判定：门槛通过后可归档并记录 cleanup: retained。
保留本身不表示实施失败；每项必须列准确 path/handle、owner、reason、next_action 及适用复查条件。
可选 runtime/done 暂存还须执行 completed、验收且归档完成、写入者已核验停止/释放写入权及全部内容归属确认；允许 abandoned 的工作流归档门槛不能自动授权此移动。
暂存只改变 manifest 中的实际路径，仍为 cleanup: retained；runtime/done 的 done 不代表任务状态或清理完成。未知归属阻止整目录移动与删除并原地保留，细则以清理策略为准。
仅逐项后检查通过且无未解释遗留时才写 cleanup: completed；部分清理成功整体仍为 retained，不声称已全部清理。
