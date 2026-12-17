---
name: agentdocs-orchestrator
description: >-
  Use for explicit requests to break down work by dependencies or parallel streams,
  maintain an implementation plan, choose an orchestration mode, coordinate agents
  (member, teammate, worker, 成员、队友、协作者、子代理), or manage .agentdocs workflows,
  runtime recovery, knowledge migration, archive and cleanup. Ordinary implementation,
  standalone reviews, brief plans, group administration and explanations alone do not
  trigger this skill. Respect requests to skip orchestration.
---

# Agentdocs Orchestrator

用户当前明确指令优先于本 Skill 的默认行为。遵守宿主权限和适用的项目规则（含已有 `.agentdocs/local-rules.md`），使用用户语言，保持任务 ID 和结构字段稳定。
仅规划或审阅时交付相应结果，不派发实施任务或改动目标。已授权执行时推进到验收或具体阻塞，范围与验证见 [RULES.md](RULES.md)。
涉及凭证、删除、付款、对外发布或不可逆操作时核实明确授权；不暴露密钥。清单、归档或路径核验不替代授权。

## 按需要保留的状态选择模式

| 需求 | 模式与产物 |
|---|---|
| 无持久协调或恢复需求 | Direct：在上下文判断、执行和验证，不创建编排文件，不另交评分表 |
| 跨步骤、跨会话维护计划或决策 | Lightweight：一个 workflow，无 runtime |
| 需要独立运行时、恢复协调或逐次尝试证据 | Full orchestration：workflow + 任务 runtime 内的 master_plan.md、final_output.md |

模式与执行器分开选择。步骤数、平台或工具可用性本身不要求升级模式。只在依赖已有状态或知识时读取相关索引、工作流和主题。

## 按当前任务查阅

| 场景 | 参考 |
|---|---|
| 协调成员、原生派发、收集与释放 | [execution-adapters.md](execution-adapters.md)；允许执行、有独立收益且原生并发可用时实际同轮派发 |
| 显式选用且已可用的外部 CLI | [cli-integration.md](cli-integration.md) |
| 持久计划、字段兼容、创建产物 | [schemas.md](schemas.md) 和 [templates.md](templates.md) 的对应章节 |
| 同步进度、调整范围 | [plan-maintenance-policy.md](plan-maintenance-policy.md) |
| 调度、中断恢复、失败、重试及重开 | [workflow.md](workflow.md) 和 [state-machine.md](state-machine.md) |
| 合并知识、修订索引、保存最小证据 | [memory-policy.md](memory-policy.md) |
| 收尾、归档、暂存、删除或遗留盘点 | [cleanup-policy.md](cleanup-policy.md)；归属或写入状态未知时原地保留 |
| 检查或核对特殊情景 | [validation.md](validation.md)、[examples.md](examples.md) |

## 完成标准

协调者核实验收证据与文件范围后才确认完成、同步适用计划并解锁下游。区分实施、归档与清理结果；保留项说明路径或句柄、负责人、理由和下一步。
