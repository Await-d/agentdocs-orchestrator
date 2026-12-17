# 编排示例

四例均在已有用户授权内执行，不增加逐任务审批。路由与执行器分别判断，见 [execution-adapters.md](execution-adapters.md)。
各例记录 atomic_steps、parallel_streams、persistence_needed、runtime_needed、chosen_mode、routing_rationale、executor_capabilities：

| 场景 | 步骤 | 独立流 | 持久协调 | runtime | 模式与理由 |
|------|------|--------|----------|---------|------------|
| 旧索引迁移 | 4 | 0 | yes | no | Lightweight：需迁移映射 |
| 两个 runtime 收尾 | 5 | 0 | yes | yes | Full orchestration：恢复既有执行及尝试证据 |
| 原生成员并行 | 3 | 2 | yes | yes | Full orchestration：需中断恢复与逐次证据 |
| 轻量审阅与中断 | 3 | 0 | yes | no | Lightweight：持久协调 |

## 1. 有边界的旧索引迁移

请求：把索引里的缓存知识整理成主题，保留用户说明。读取 [memory-policy.md](memory-policy.md)，仅盘点受影响段落。
发现当前会话无可执行任务的原生委派；本例顺序执行，无需 CLI 或 runtime。
创建 `workflow/260701-index-migration.md`，记录输入版本、旧段落到新位置的映射和四个验收步骤：

1. T-01 分类：导航、持久知识、任务细节、用户内容；`allowed_files` 仅该 workflow。
2. T-02 暂存：将缓存结论合并进 `knowledge/cache.md`，保留来源和差异；只写该主题及 workflow。
3. T-03 核验：逐项确认知识完整、任务细节能从既有归档找到，并核验目标链接；只更新 workflow 证据。
4. T-04 收拢：核验通过后更新 `index.md` 链接并删除已迁移段落；不删用户内容。

依赖为 T-01 → T-02 → T-03 → T-04；每项记录 acceptance、deps、attempt=1、handle=无及 evidence。
迁移前索引有 126 个非空行，完成后为 74 行、关键约束 7 条；主题为 118 行，均在默认预算内。
若用户内容导致预算无法满足，保留内容并记录超限；不能以预算为由扩大删除范围。
若在 T-02 后中断，旧索引仍完整，恢复时核对映射和输入版本，复用暂存，不重复追加结论。
验证映射覆盖及新链接后协调者逐项勾选 TODO，记录 `memory: completed` 和主题路径。
无运行时与执行句柄；按 [cleanup-policy.md](cleanup-policy.md) 核验归档目标、移动 workflow、移除索引当前入口。
结果：迁移可追溯，索引只保留导航，用户内容完整，`cleanup: completed`。

## 2. 两个 runtime，只收尾本任务

请求：收尾任务 A。现有 `runtime/260701-a/` 和仍在运行的 `runtime/260701-b/`；B 不在授权范围。
先读取 A 的 workflow、master plan、结果和真实句柄；不能把“没有当前入口”直接判成可删孤儿。
在 A 的 workflow 记录 manifest：准确路径、归属、操作、证据目标及负责人。
原生 API 支持查询和释放分配句柄；仅收集并确认 A 的写入者退出，保留 B 的成员与运行进程。
五步为核对归属 → 收集验收 → 同步计划 → 保存证据并归档 → 精确清理，每步完成即记证据。

| 项目 | 核验与动作 |
|------|------------|
| A 的分配句柄 | 已完成且结果已收集，释放本任务拥有的句柄并核验 |
| A 的失败 attempt-1 与成功 attempt-2 | 审计需要，保存至 `evidence/260701-a/`，核验完整性并更新引用 |
| A 的 workflow / master plan | 验收通过后同步 TODO、状态与计划漂移，生成 `final_output.md` |
| A 的 runtime | 无活跃写入者，但发现未列入 manifest 的 `external-note.txt`，暂不整目录移动或删除 |
| B 的 runtime、成员与锁 | 不操作，不因 A 完成而停止或清理 |

按 [schemas.md](schemas.md) 核验 A 的产物；两次 attempt 使用独立证据，零退出不能替代验收。
记录 `memory: skipped (no-new-knowledge)`；最小审计证据保留，不全量复制 runtime。
归档门槛通过后移至 `workflow/done/260701-a.md`，移除 A 的索引当前入口；检查归档后的证据链接。
结果记录 `cleanup: retained`：`runtime/260701-a/` 因未知文件保留，协调者负责核实归属后复查准确路径。
B 保持原状态；不能因 A 已归档而宣称 runtime 已清空。恢复收尾时复用归档与 manifest，不覆盖目标。
所有删除须另通过 [cleanup-policy.md](cleanup-policy.md) 的路径、符号链接、归属及写入者检查。

### 后续归属已核实，选择可选暂存

这是上述保留之后的一次明确复查：协调者依据创建记录与内容核验，确认 `external-note.txt` 属于 A，补入 manifest；原先未知时必须原地保留的结论不变。
A 的任务执行均 completed、验收通过且 workflow 已归档；再次确认全部目录内容归属、A 写入者已停止/释放写入权，B 仍不操作。
因等待复核尝试日志而暂留，选择 MOVE：source=`runtime/260701-a/`，target=`runtime/done/260701-a/`；先记录身份清单、前检查和 planned，确认真实路径/符号链接安全、目标不存在。
用不覆盖、不合并的移动后，核验源不存在、目标内容身份完整，回填 `runtime_path` 为目标、`move_status: moved`、各输出的实际路径及后检查。
workflow 归档时已重算链接；runtime 移动后再次重算并验证归档 workflow → master/final/result、runtime → workflow 和证据链接。
仍记录 `cleanup: retained`：reason=等待尝试日志复核，owner=协调者，next_action=复核后按准确路径删除，复查条件=日志复核结论已记录；不复制永久 runtime 档案。
若目标已存在则停止；若中断且两端有残留，逐一核对两处准确路径与任务身份、记 partial/retained，不重做 MOVE、不重建、不盲删任一端。

## 3. API 称为 members，仍执行真实并行

请求：分别核查导入器的格式兼容性和重试行为，保留可恢复证据，再形成统一结论。
发现实际原生 API 使用 members，能向既有成员分配工作，并返回异步分配句柄；支持完成通知、结果收集和释放。
读取完整 schema 后按原有职责选成员甲和乙；不创建配置 agent，不修改用户团队配置。
用户并发上限为 2，覆盖默认 3；两条独立只读流都已就绪。

| id | acceptance | deps | allowed_files | attempt | handle | evidence |
|----|------------|------|---------------|---------|--------|----------|
| T-01 | 核对旧/新样本并列出兼容差异 | [] | [] | 1 | 实际返回的 H甲 | 独立结果及样本引用 |
| T-02 | 复核暂时故障重试和幂等约束 | [] | [] | 1 | 实际返回的 H乙 | 独立结果及调用依据 |
| T-03 | 将已验收发现整合为结论 | [T-01,T-02] | [最终报告] | 1 | 无，协调者执行 | 集成报告及验证记录 |

H甲、H乙只是本例返回值的代称，不是调用参数或工具名；任务 ID 始终保持 T-01、T-02。
**执行当轮同时发出两次原生分配调用**，再处理返回值；不能先等甲结束再派乙，也不能停在并行计划。
同步 API 若支持同轮并发则按其 schema 同轮调用；不能为模拟后台而添加不存在的参数。
Full runtime 记录两份 attempt 结果与句柄映射，artifact 必需章节按 [schemas.md](schemas.md) 补齐。
等待完成通知时协调者可检查集成验收条件；只在确需状态或恢复时查询，不忙轮询。
甲先完成，收集一次并标记已收集；核验来源、只读范围和验收条件后同步 workflow 与 master plan。
乙完成后同样收集并验收；两项均为 completed 才启动 T-03，不能只看成员回复文字。
协调者验证集成报告、同步状态并生成最终输出，遵循 [state-machine.md](state-machine.md)。
确认无写入者后释放本任务拥有的 H甲、H乙，核验释放结果；不关闭复用的用户成员。
若 API 不支持释放，记录句柄、归属、保留原因、负责人及下一步，整体清理状态为 retained。
按记忆与清理策略保留必要来源、归档并只处理本任务路径；结果为可验证的并行执行及句柄收尾记录。

## 4. 轻量协调，结果到达后同步前中断

请求：审阅一份部署说明并留存修改决定。需要下次接续，但无需独立进程或尝试日志，选择 Lightweight。
只创建 `workflow/260701-deploy-review.md`，记录事实、验收、三步计划和结果；不创建 runtime 或 master plan。
三步为 T-01 读取说明 → T-02 顺序核对部署约束 → T-03 更新决定并核验链接。
原生能力发现结果为不可用；三步本就相依，协调者顺序处理，不为短步骤制造执行者。
每项记录 id、acceptance、deps、allowed_files、attempt=1、handle=无和证据；共享状态由协调者维护。
T-02 结果已写入 workflow 的结果段并注明“待验证、未同步”，此时会话中断，TODO 仍未勾选。
恢复时先读 workflow、输入版本和现有结果，核对无活跃执行者；不因看见结果就重跑或直接宣称 completed。
若输入未变，复核原结果与 acceptance 后勾选 T-02，并释放 T-03 的依赖；若已变，记录漂移和新尝试。
T-03 完成后逐项核验输出和 TODO，记录 `memory: skipped (no-new-knowledge)`，无需制造知识主题。
按 [cleanup-policy.md](cleanup-policy.md) 归档并移除当前任务入口，记录无 runtime、无句柄及 `cleanup: completed`。
结果：利用已有结果恢复同步，没有额外运行时负担。
若同类请求连持久化或恢复都不需要，则记录相同事实后走 Direct，在上下文内完成验收，不创建 workflow。

记忆边界见 [memory-policy.md](memory-policy.md)；所有完成结论均受 [state-machine.md](state-machine.md) 约束。
