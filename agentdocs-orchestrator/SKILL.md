---
name: agentdocs-orchestrator
description: >-
  Plan and execute complex work with dependency-aware parallel delegation and maintained .agentdocs workflows.
  Use for task breakdowns, implementation plans, progress synchronization, archive/cleanup, bloated index.md knowledge,
  or coordination of agents, team members, teammates, workers, 成员、队友、协作者 and 子代理, even when the host uses different names.
  Detect actual native execution capabilities and proactively dispatch useful independent work; do not stop at a parallel plan.
  Keep the index bounded, consolidate durable knowledge by topic, and reconcile task-owned artifacts at closure.
  Do not activate for a tiny standalone edit, a simple explanation, ordinary group membership management, or a request explicitly excluding orchestration.
---

# Agentdocs Orchestrator

将复杂工作拆成可验收单元，以最少的协调文档完成执行、验证、知识整理和收尾。
使用用户语言记录内容；任务 ID 和结构字段保持稳定。用户的目标、已有授权和宿主规则优先。

## 1. 判断需要保留什么

先读项目的 `.agentdocs/local-rules.md`（如有）、`index.md` 和本次相关主题，不扫描整个知识库。
记录简短的 `Complexity Assessment`：步骤与独立工作流、持久协调需求、恢复需求、实际执行能力、模式及理由。
这是需求判断，不要求输出冗长评分表；旧数字评分仅用于解释历史记录。

| 模式 | 选择依据 | 产物 |
|------|----------|------|
| Direct | 无持久协调或恢复需求 | 上下文中的计划与验证；不创建编排文件 |
| Lightweight | 需跨步骤、跨会话协调或持久决策，无独立运行时需求 | 一个 workflow |
| Full orchestration | 外部进程、恢复协调或逐次尝试证据需要独立运行时 | workflow + runtime/master_plan + final_output |

平台名字、可用工具、步骤数或模块数本身不强制改变持久化模式。
明确要求仅规划时交付计划；要求执行且已授权时继续执行，不逐任务重新索取批准。
可直接交付的评审报告不一定需要额外编排文档。

## 2. 发现并使用真实执行能力

按 [execution-adapters.md](execution-adapters.md) 核实当前工具及参数。
`agent/member/teammate/worker`、成员、队友、协作者、子代理均可承担执行者角色。
不能因为软件没有名为“子代理”或 `task()` 的工具就放弃原生成员执行。

- 至少两条工作流独立、并行收益超过派发与整合成本，且原生能力可用时，主动在同一轮派发。
- 默认最多并发 3 个，可按资源和用户要求调整；相依工作顺序执行。
- 优先复用可分配的原生成员；配置成员或打开聊天不等于实际启动任务。
- 不自动修改用户团队配置；无法委派时说明具体缺失能力并顺序完成。
- CLI 仅在选用且可用时读取 [cli-integration.md](cli-integration.md)。

派发要给出输入、验收条件、依赖、允许文件、尝试序号和结果位置；逻辑任务 ID 与执行句柄分开。
共享源码写入范围有重叠时串行化或指定集成者。worker 返回结果，不修改共享计划。
优先接收完成通知，按需查询；只收集必要摘要和证据路径，不反复轮询或灌入完整大日志。

## 3. 执行与同步

1. 定义目标、验收、文件范围及验证方式；按需要创建 workflow 并注册当前索引入口。
2. 以可独立验收、可安全重试为边界拆分任务，记录依赖；避免为每个短步骤创建成员。
3. Full 创建任务独立 runtime 和 master plan；原生调用无需再抄写一份 agent task 文件。
4. 执行已就绪任务。worker 回复、进程零退出和工具“done”均只表示待核验结果。
5. 协调者核验产出和文件范围，再更新 workflow；Full 同步 master plan 镜像，然后解锁下游。
6. 失败、重试、新发现、废弃或范围变化发生时同步实施计划，并记录原因及依赖影响。

workflow 是协调者确认状态的权威来源；结果是证据，master plan 是运行记录和状态镜像。
中断后先核对现有结果、输入版本和活跃执行者，验证后补同步，不盲目重跑。
重试前确认旧执行停止，保留前次证据；仅对安全可重复的暂时性失败自动重试。
状态定义见 [state-machine.md](state-machine.md)，计划维护见 [plan-maintenance-policy.md](plan-maintenance-policy.md)。

## 4. 知识整理与索引瘦身

按 [memory-policy.md](memory-policy.md) 将知识按主题合并，保持索引只负责导航：

```text
.agentdocs/
├── index.md                    # 关键约束、当前任务和主题入口
├── knowledge/<topic>.md        # 可复用结论及来源
├── workflow/<task-id>.md       # 活动计划
├── workflow/done/<task-id>.md  # 任务详情与收尾记录
├── evidence/<task-id>/         # 确有长期需要的最小证据
└── runtime/<task-id>/          # 临时执行资料；应 gitignore
```

- 索引默认不超过 80 个非空行、10 条全局关键约束；不逐任务追加已完成历史。
- 只更新受影响主题：修订已有结论、合并重复项、标明失效与替代，不每次追加总结。
- 没有新知识可记录 `memory: skipped (no-new-knowledge)`。
- 旧索引先迁移、验证覆盖与链接，再移除已迁移正文；保留用户内容。

## 5. 收尾必须对账

按 [cleanup-policy.md](cleanup-policy.md) 执行，不以“已归档”代替“已清理”。

1. 盘点本任务准确路径和句柄：计划、runtime、临时文件、锁、成员分配、索引链接及必要证据。
2. 核验本任务写入已停止或写入权已释放，保留复用成员；验收和状态同步完成；Full 汇总最终输出。
3. 主题知识合并，必要证据持久化并更新引用；不复制全部 runtime。
4. 有持久 workflow 时归档并移除当前索引入口；已归档时复用记录，不覆盖目标。Direct 收尾只在上下文记录。
5. 仅删除已核实归属及路径的本任务临时资料，释放本任务拥有的执行句柄。
6. 再检查归档链接、索引、runtime、临时产物与成员状态，逐项记录结果。

无未解释残留时记 `cleanup: completed`；需保留时记 `cleanup: retained`，列准确路径/句柄、负责人、理由及下一步。
不删除其他任务、未知归属文件或用户源码；历史残留先分类盘点，不按年龄批量删除。
保留有理由的 runtime 不阻止已验收工作归档，但不得宣称清理完成。

## 按需参考

| 需要 | 阅读 |
|------|------|
| 原生能力、成员并发、句柄回收 | [execution-adapters.md](execution-adapters.md) |
| 字段、兼容旧文档 | [schemas.md](schemas.md) |
| 创建产物 | [templates.md](templates.md) 中对应模板 |
| 失败、解锁和重开 | [state-machine.md](state-machine.md) |
| 计划变更 | [plan-maintenance-policy.md](plan-maintenance-policy.md) |
| 知识与旧索引迁移 | [memory-policy.md](memory-policy.md) |
| 收尾、遗留与重复执行 | [cleanup-policy.md](cleanup-policy.md) |
| 实施原则 | [RULES.md](RULES.md) |
| 检查或恢复 | [validation.md](validation.md) / [workflow.md](workflow.md) |
| 具体情景 | [examples.md](examples.md) |
