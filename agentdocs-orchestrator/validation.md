# Validation: 检查与回归

当前没有 `agentdocs init/lint/doctor/sync/archive` CLI；不要宣称这些命令已经执行。
按变更范围选择检查：文案检查链接与一致性；行为变更验证受影响场景；完整回归覆盖下列行为清单。仓库内 `python3 agentdocs-orchestrator/evals/check_contracts.py` 只检查技能包文档与案例，不自动清理项目。

## 包级检查

- Markdown 引用目标存在，代码围栏闭合，主入口控制在 150 行左右。
- 每种模板的章节满足 [schemas.md](schemas.md)，结果及报告含 Verification。
- JSON 案例可解析，ID 唯一，有预期、初始状态和可检查断言。
- 旧阈值、worker 自行同步、索引追加历史、无条件删除 runtime 等指令不再出现在有效流程中。
- 数字/静态检查通过不代表各宿主的真实工具调用已经验证。

## 项目检查

| 阶段 | 检查 |
|------|------|
| 路由 | 持久协调和 runtime 需求有依据，执行能力独立判断；Direct 不创建编排文件 |
| 任务 | ID 唯一、依赖存在且无环、验收和文件权限明确、句柄与尝试可追溯 |
| 状态 | 只读结果不决定完成，协调者验证后同步权威 workflow 与镜像 |
| 知识 | index 导航预算、主题合并、来源、旧索引覆盖迁移、有效链接 |
| 归档 | 无活跃写入者，任务 completed/abandoned，必要证据已保存且引用已调整 |
| 清理 | manifest 逐项有实际结果，路径归属核验，索引入口移除，成员分配已处理 |
| 可选暂存 | completed + 已验收 + 已归档、任务写入者停止/释放且核验、全目录归属确认；不覆盖/合并，移动前后身份及链接有效 |
| 后检查 | manifest 实际 runtime_path、relocation source/target/move_status 与磁盘一致；retained 项有路径/句柄、owner、reason、next_action、复查条件 |

对整个项目盘点时，同时关联当前与归档 workflow：有归档及保留原因的 runtime 是合法 retained；两处都找不到才列为 orphan 候选。
实际盘点 `runtime/` 中除 done 容器外的任务子目录，以及 `runtime/done/` 内的任务子目录；关联 manifest 的实际路径、任务身份与移动记录，不把 done 容器本身列为 orphan。
确认明确授权后正常直接删除；未授权原地保留，暂存仍 retained 且无永久副本；未知文件阻止整目录 MOVE 和删除并原地保留。拒绝 done 任务 ID 及 runtime 根、runtime/done、根级 done 容器作为操作目标，不按年龄批量清理。
workflow 和 runtime 每次移动均按目标位置重算双向链接，验证 master/final/result 及证据实际可访问；活动期创建路径不能代替移动后 manifest 定位。
未知锁/成员不能只凭年龄判定可删；历史残留按 [cleanup-policy.md](cleanup-policy.md) 先报告。

## 状态修复

先读已有结果和真实执行状态，再核验 acceptance；协调者确认后更新 workflow、修复 master plan 镜像并记录依据。
不采用“谁写 completed 就相信谁”，不覆盖历史失败，结果已收集时避免重复消费。
已归档工作流从归档记录继续收尾，不重建 runtime，不覆盖同名目标。
移动中断检查 relocation 两个准确路径及内容身份；碰撞停止，部分移动记 retained，不重新执行 MOVE、不重建、不盲删两端，核验完成后才补记 moved。

## 行为回归

[evals/evals.json](evals/evals.json) 使用 `fixture` 表达初始文本、状态和工具语义，并以 `expectations` 定义检查点。
`fixture` 是本仓库的扩展格式；评估驱动必须先将文本落入隔离目录、将状态转换为项目文件，并提供标明为测试替身的工具。
不向真实项目写测试数据，不将 fixture 中的成员工具当作真实宿主工具；不支持该扩展的运行器必须先转换，不能假装已执行。

完整回归至少验证：只规划不实施、无删除授权时保留、旧索引迁移无丢失、重复知识不增长、无新知识可跳过、双 runtime 隔离、重复收尾与归档冲突、成员实际同轮派发、配置界面不冒充执行、中断补同步、失败阻塞下游。
可选暂存还须隔离验证：未知归属原地阻止移动、归属核实后受控 MOVE、目标碰撞、中断/部分移动保留两端、双向链接重算及两层实际任务目录盘点；此处定义检查要求，不表示已有自动行为覆盖。
将执行输出与调用顺序和文件差异一起评分；仅复述策略不算执行通过。
[evals/trigger-evals.json](evals/trigger-evals.json) 检查触发边界，包含成员管理及并发概念解释等近似反例。

## 后续工具边界

优先实现只读 lint/doctor，验证字段、状态、依赖、链接和清理清单。
自动 sync/archive/cleanup 须在真实失败、取消、中断与重复收尾案例通过后另行实现，不把文档里的语义接口当作可运行 API。
