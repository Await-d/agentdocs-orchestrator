# Agent Skills

根目录的两套 Skill 是维护源码。按需读取各自入口引用的文档；客户端安装副本独立同步。

| 技能 | 用途 | 入口 |
|------|------|------|
| Agentdocs Orchestrator | 显式依赖拆解、成员协调、持久计划、恢复与收尾 | [SKILL.md](agentdocs-orchestrator/SKILL.md) |
| Schema Architect | 从业务关系或代码生成数据库表结构、ER 图和索引方案 | [SKILL.md](schema-architect/SKILL.md) |

## Agentdocs Orchestrator 2.0

按持久协调与恢复需求选择 Direct、Lightweight 或 Full，再按实际能力选择原生成员、顺序执行或可选 CLI。
支持软件中 agent、member、teammate、worker、成员、队友、子代理等名称；符合条件时实际同轮派发独立工作。
原生 API、权限和用户并发限制以当前宿主为准，配置成员或打开对话不能代替执行。

```text
.agentdocs/
├── index.md                    # 导航与关键约束，默认最多 80 个非空行
├── knowledge/<topic>.md        # 当前可复用知识，合并更新
├── workflow/<task-id>.md       # 当前实施计划
├── workflow/done/<task-id>.md  # 归档任务与收尾记录
├── evidence/<task-id>/         # 有必要保留的最小证据
├── runtime/<task-id>/          # Full 活动运行资料，应忽略进 git
└── runtime/done/<task-id>/     # 可选待清理暂存，仍为 retained
```

只有所选模式需要时才创建相关目录；不要为简单任务初始化整套结构。
`index.md` 不逐任务追加总结或完成历史。旧知识先迁移、验证覆盖和引用，再移除索引正文。
任务收尾盘点准确路径与句柄，先验收及保存必要证据，再归档、清理和后检查。
有保留项时明确记录路径、理由、负责人和下一步，不以“已归档”代替“已清理”。
明确授权删除并通过归属、路径与证据核验后可直接删除 runtime；仅执行 completed、验收且归档完成、写入者已停或释放写入权、内容全属本任务时可选 MOVE 至 runtime/done。
未知归属文件阻止整目录移动和删除，原路径保留。暂存不是永久副本，实际路径与移动状态见归档 workflow 的 Closure；规则见清理策略。

## Schema Architect

明确要求关系型表设计、ER 模型或配套索引方案时使用。默认按 [输出契约](schema-architect/references/output-contract.md) 交付六部分；只要局部产物时按要求裁剪。
[建模](schema-architect/references/modeling.md)、[约定](schema-architect/references/conventions.md)、[方言](schema-architect/references/dialects.md) 和 [索引](schema-architect/references/indexes.md) 按需查阅。

## Agentdocs 参考文档

| 文档 | 作用 |
|------|------|
| [execution-adapters.md](agentdocs-orchestrator/execution-adapters.md) | 跨软件能力发现、并发与句柄回收 |
| [memory-policy.md](agentdocs-orchestrator/memory-policy.md) | 索引预算、主题知识、安全迁移 |
| [cleanup-policy.md](agentdocs-orchestrator/cleanup-policy.md) | 归属清单、归档、残留对账、重复收尾 |
| [schemas.md](agentdocs-orchestrator/schemas.md) / [templates.md](agentdocs-orchestrator/templates.md) | 最小产物契约与模板 |
| [state-machine.md](agentdocs-orchestrator/state-machine.md) | 验收、失败、重试、依赖和重开 |
| [plan-maintenance-policy.md](agentdocs-orchestrator/plan-maintenance-policy.md) | 实施计划维护 |
| [RULES.md](agentdocs-orchestrator/RULES.md) | 授权、分段与验证原则 |
| [workflow.md](agentdocs-orchestrator/workflow.md) / [examples.md](agentdocs-orchestrator/examples.md) | 调度、恢复和具体情景 |
| [cli-integration.md](agentdocs-orchestrator/cli-integration.md) | 可选外部执行契约，不提供未经测试的 runner |
| [validation.md](agentdocs-orchestrator/validation.md) | 手动检查、评估格式和后续自动化边界 |

## 检查

从仓库根目录运行：

```bash
python3 agentdocs-orchestrator/evals/check_contracts.py
python3 -B agentdocs-orchestrator/evals/test_contracts.py
git diff --check
```

静态检查覆盖文档、模板、链接与案例结构；行为案例需隔离执行。当前没有自动管理目标项目的 `agentdocs` CLI。
runtime 通常加入 `.gitignore`；workflow、索引与知识属于持久项目资料，证据按敏感性与项目策略保管。
