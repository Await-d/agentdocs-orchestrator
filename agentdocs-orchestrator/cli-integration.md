# CLI 执行参考

CLI 是显式选用且已可用时的可选执行器。优先级与模式路由见 [execution-adapters.md](execution-adapters.md)。
独立外部进程需要恢复、隔离和尝试证据时使用 Full orchestration；CLI 可用不构成模式选择依据。
本文件只说明契约，不提供未经测试即可投产的启动脚本。

## 可用性与调用边界

先确认当前宿主支持的进程能力、工作目录、超时、终止与等待方式，以及 CLI 的本地参数说明。
例如，在支持该命令的 shell 中，`command -v claude` 仅检查可选 Claude CLI 是否存在。
不存在时记录不可用并重新选择执行器，不自动安装；存在也不能证明登录、权限或具体参数可用。
按当前版本说明选择非交互输入和输出方式，不复制假定通用的选项组合。
在现有用户授权内执行；不为每个 CLI 子任务增加审批，也不绕过宿主已有的权限限制。

参数按数组传递，禁用 shell 字符串拼接；任务正文通过已确认支持的输入机制传入。
每次尝试限定工作目录与 `allowed_files`，避免输出凭据；日志按项目敏感数据规则保管。
重叠写入串行化，或使用有明确集成步骤的独立 checkout。

## 调度与尝试记录

- 用稳定任务 ID 表示 DAG 节点；进程句柄、attempt 和逻辑 ID 分开记录。
- 只派发依赖已验收并同步的节点；默认并发上限 3，可调且服从用户限制。
- 待运行节点不得重复入队；运行中、重试等待和失败阻塞须可区分。
- 无就绪节点且仍有运行进程时等待事件；无运行进程时检查失败依赖、缺失节点或环，不一律报告循环依赖。
- 每次尝试使用独占目录，如 `results/T-02/attempt-1/`；禁止覆盖前次证据。
- 启动前创建 stdout、stderr 文件；成功、非零退出、启动失败、超时均保留两份文件，即使为空。
- 同时记录开始/结束时间、退出码或启动错误、超时标记、句柄、输入版本和验收证据路径。

以下为 **Python 风格伪代码**，函数均为待实现的语义接口，不是可运行库或真实工具名：

```python
for attempt in range(1, max_attempts + 1):
    logs = open_exclusive_attempt_logs(task.id, attempt)  # stdout 与 stderr
    process = None
    try:
        process = launch_argv(argv, cwd=task.cwd, logs=logs, shell=False)
        outcome = wait_with_deadline(process, timeout)
    except Timeout:
        stop_owned_process_tree(process)
        require_stopped_and_waited(process)  # 必须确认退出，不能只发终止信号
        outcome = timed_out()
    except LaunchError as error:
        outcome = launch_failed(error)
    finally:
        flush_close_and_preserve(logs)  # 所有路径均保留，不只成功路径
    save_attempt_metadata(outcome, process, logs)
    if outcome.exit_code == 0 and verify_acceptance(task, logs):
        coordinator_sync_verified_task(task)
        break
    record_failure_and_dependency_impact(task, attempt, outcome)
    if not transient_and_safe_to_repeat(task, outcome) or attempt == max_attempts:
        break
    bounded_delay_before_next_attempt(attempt)
```

实际实现还须覆盖宿主异常、用户取消、子进程树和日志写入失败；任何仍存活的写入者都会阻止重试和清理。
采用独立日志文件可避免管道未排空导致阻塞，并让超时后的部分输出仍可取证。
零退出仅代表进程成功退出；产物缺失、格式错误或验收失败仍是任务失败。
协调者检查产物、文件范围和验收条件后，才能按 [state-machine.md](state-machine.md) 更新完成状态。
artifact 章节与同步字段遵循 [schemas.md](schemas.md)，伪代码没有代替这些记录。

## 超时与重试

超时后先终止本任务拥有的进程树，必要时升级终止，再等待并确认全部写入者退出。
无法确认停止时保留句柄和证据、报告阻塞；不能立即启动下一次尝试。
只重试已判定的暂时性故障，并确认任务幂等、已有幂等键或有可验证的回滚方案。
权限错误、输入错误和验收不合格不作盲目重试；修正方案后记录为新的受控尝试。
明确最大尝试次数、总时间预算和单次超时，保留每次失败原因与下游影响。
第 `k` 次重试从 1 开始：线性退避为 `min(cap, base * k)`，指数退避为 `min(cap, base * 2**(k-1))`。
选择一种并正确命名，可加不超过剩余预算的有界抖动；耗尽预算就停止，不无限等待。

## 收尾与实现验证

完成事件到达后收集一次；按真实进程 API 回收句柄，不忙轮询，不终止其他任务进程。
保留必要证据并更新引用后再清理，遵循 [memory-policy.md](memory-policy.md) 与 [cleanup-policy.md](cleanup-policy.md)。
若实现 runner，须实测成功、非零退出、启动失败、超时、取消、日志保留、依赖阻塞和有界重试。
未做这些验证时，只能声明设计或演示完成，不能保证真实 CLI 代码可执行或已正确编排任务。
