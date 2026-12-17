# Workflow: 执行与恢复

主入口见 [SKILL.md](SKILL.md)。本文件仅补充调度与恢复步骤，不重新定义模式、状态或清理规则。

## 调度边界

模式选择和读取范围见 [SKILL.md](SKILL.md)。仅持久模式注册当前 workflow；Direct 在上下文跟踪验收、范围和本任务拥有的路径及句柄。
按 [execution-adapters.md](execution-adapters.md) 调度已就绪且未运行的节点。派发前核对依赖引用及环；并发遵守用户限制、可用槽位和写入边界。
成员回复或进程退出只提供证据。验收并同步后才解锁下游。无就绪节点时，有运行任务则等通知或按需查询；否则区分依赖失败、缺失输入和环，说明实际阻塞。

## 计划维护

每个有意义的状态变化都执行 [plan-maintenance-policy.md](plan-maintenance-policy.md)。
workflow 保存协调者确认的状态，master plan 镜像；result 保存事实及证据。
worker 仅返回结果、证据和计划变更建议；共享 workflow 和 master plan 仅由协调者验收后更新。
计划与结果冲突时，重新检查验收证据，更新 workflow 并修复镜像，记录判断依据。

## 中断恢复

| 发现 | 恢复动作 |
|------|----------|
| 仍有活跃执行者 | 先接回已有句柄，不重复派发 |
| 有结果但 TODO 未完成 | 检查输入版本与验收，验证后补同步 |
| TODO 已完成但证据缺失 | 记录不一致，按状态机显式重开，重新评估下游 |
| workflow 与 master plan 不一致 | 核验证据，以协调者确认状态修复镜像 |
| workflow 已归档、runtime 尚在 | 读取 Closure manifest 的实际 runtime_path（活动或 runtime/done 下），核对身份、保留原因与复查条件，继续剩余收尾 |
| runtime 移动中断或状态不明 | 检查 relocation 的两个准确 source/target 及内容身份；部分移动/两处并存记 retained，不重做 MOVE、不重建旧路径、不盲删任一端 |
| runtime 暂存目标碰撞 | 停止，不覆盖或合并；记录准确路径、身份冲突及下一步 |
| 活动与归档同名文件都存在 | 停止移动或覆盖，核实身份与冲突 |
| 旧索引迁移中断 | 使用迁移映射复查，保留原文至覆盖验证通过 |

重试、取消和失效结果遵循 [state-machine.md](state-machine.md)，不盲目重跑有副作用的任务。
master plan、final output、文件式结果创建于活动 runtime；恢复时按 manifest 定位，已移动则验证新位置与 workflow 的双向链接。

## 收尾

按 [memory-policy.md](memory-policy.md) 记录记忆决定，按 [cleanup-policy.md](cleanup-policy.md) 核对授权、实际路径、写入者、证据与归档条件并完成后检查。
Direct 仅在上下文对账。清理受阻或暂存时记录 `cleanup: retained` 和每项后续动作。
