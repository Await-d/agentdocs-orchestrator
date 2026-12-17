# 完整设计输出契约

用用户语言输出 Markdown，默认按以下顺序组织。只要求某种产物时省略无关章节。若有需要确认的关键决策，可在概述前列出问题、选择及影响，不重复列出已明确的信息。

## 第一部分：概述

说明系统范围、实体数量、关键关系、目标数据库及版本假设。

## 第二部分：关系分析

```markdown
| 实体 A | 关系 | 实体 B | 基数 | 可选性 | 级联行为 | 实现方式 |
|--------|------|--------|------|--------|---------|---------|
| 用户（讲师） | 创建 | 课程 | 1:N | 必需 | 讲师删除→RESTRICT | `courses.instructor_id` FK |
```

说明两端的可选性和实现依据；关系含属性时标出关联表及其业务字段。

## 第三部分：ER 图

用 Mermaid `erDiagram` 展示实体及关系。`A ||--o{ B` 表示每个 B 对应一个 A，每个 A 有零到多个 B；`A ||--|{ B` 要求每个 A 至少有一个 B；`A |o--o{ B` 允许 B 没有 A。`||--||` 表示双方均恰好一个。概念层可用 `}o--o{` 表达双方零到多；物理图展开 N:N 关联表。

## 第四部分：表定义与 SQL DDL

按依赖顺序逐表说明用途，保留字段、索引和删除策略。下面的格式示例使用 MySQL，交付时按实际方言替换。

```markdown
### `table_name`（表的简短说明）

> 这张表存储什么。

| 字段 | 类型 | 约束 | 说明 |
|------|------|------|------|
| id | BIGINT | PK, AUTO_INCREMENT | 主键 |
| name | VARCHAR(255) | NOT NULL | ... |
| other_table_id | BIGINT | FK → other_tables.id, NOT NULL | ... |
| created_at | TIMESTAMP | NOT NULL, DEFAULT CURRENT_TIMESTAMP | 创建时间 |
| updated_at | TIMESTAMP | NOT NULL, DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP | 最后修改时间 |

**索引：**
- `idx_table_name_column` on `column` — 建立这个索引的原因

**删除策略：**
- `other_table_id` → ON DELETE RESTRICT — 保留被引用记录（示例）
```

所有表定义之后用 `sql` 代码块给出完整建表语句、主外键、约束及已采用的索引。声明方言及所需前提，不用占位符代替可执行定义。

## 第五部分：索引策略分析

保留独立章节。按“高频查询场景 → 索引清单（含理由）→ 不建议的索引”组织。区分真实与假设查询，按表说明列序、覆盖关系、成本和验证依据。

| # | 查询描述 | SQL 模式 | 推荐索引 |
|---|---|---|---|
| Q1 | 用户订单按时间分页 | `WHERE user_id=? ORDER BY created_at DESC LIMIT ?` | `orders: INDEX idx_user_orders(user_id, created_at)` |

## 第六部分：设计备注

汇总业务假设、未决问题、备选方案、特殊关系取舍、索引验证限制和有依据的扩展点。
