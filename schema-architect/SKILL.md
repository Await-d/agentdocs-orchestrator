---
name: schema-architect
description: >-
  Use when the requested deliverable is a relational database design, table schema,
  ER model or schema-level index strategy (建表、表结构、关系建模、配套索引), including
  designs inferred from requirements, source types, API samples or diagrams.
  Exclude query writing, mechanical translation, migrations or column additions alone,
  database selection, concept explanations, cache keys and API-only design.
---

# Schema Architect

用户当前明确指令优先于本 Skill 的默认行为。遵守适用的权限及项目约定，用用户的语言交付。默认只设计，不执行数据库变更；示例使用虚构数据，不输出凭证。

## 交付范围

- 完整设计默认按 [输出契约](references/output-contract.md) 交付概述、关系分析、Mermaid ER 图、表定义及 DDL、索引策略、设计备注。用户只要部分产物时仅交付指定内容。
- 可逆歧义标注假设、理由和备选后继续。核心身份、资金归属、权限边界、唯一性或数据留存无法确定时，仅询问影响设计的关键问题，先交付能确定的部分；不把待确认的级联删除等操作写成既定规则。
- 接口字段和样例数据只提供线索。认证、软删除、状态机等业务约束以需求为准。

## 按任务查阅

| 需要解决的问题 | 参考 |
|---|---|
| 识别实体、双向基数、关联实体、自引用或多态 | [关系建模](references/modeling.md) |
| 表列命名、主外键、标准字段及唯一性 | [建表约定](references/conventions.md) |
| 类型、DDL、循环依赖或软删除唯一性 | [方言差异](references/dialects.md) |
| 查询与索引对应、覆盖和维护成本 | [索引设计](references/indexes.md) |

## 完成标准

在要求的交付范围内，关系两端基数、字段、键、可空性、删除策略与索引在图、表、DDL 中一致。说明尚未确认的假设和数据库无法直接保证的业务约束；未运行的 SQL 不声称已验证。
