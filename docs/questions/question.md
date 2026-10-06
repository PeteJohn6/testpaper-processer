# 题目：question

本文档定义题目的领域字段、question 表及 JSON 映射。content 的具体结构由对应 type 的题型文档定义；模块关系见 [architecture](architecture.md)。

题目内容结构：

```text
question
├── type
├── metadata
└── content
```

## 领域设计

question 表示题库级或作者侧可复用题目，正文由不同学生共享。每个学生的疑问标记、学习批注和笔记分别维护。

| 字段 | 类型 | 必需 | 说明 |
| --- | --- | --- | --- |
| `type` | string | 是 | 题型枚举，决定 `content` 内部结构 |
| `metadata` | object | 否 | 题库领域元信息 |
| `content` | object | 是 | 结构由 `type` 对应的题型定义 |

[题目内容案例](../../examples/questions/question.json) 的顶层字段为 `type`、`metadata` 与 `content`；各题型案例单独展示 content。题目身份由数据库记录或存储、读取上下文提供。

### 身份与关系

数据库 question.id 提供题目的稳定身份，container 的题目引用和 marking_annotation.question_id 使用该身份。存储与读取上下文提供 question_id，完整读取或导出结果可在外层携带该身份。容器位置和展示数组下标用于表达题目的组织顺序。

题型内部的作答点标识保存在 content 中。例如当前案例的 `content.items[].id` 为 `travel_departure`，用于定位题目内的作答点。

### `type`

`type` 是必需的题型枚举，取值见下方题型索引。它决定 `content` 使用哪一份题型定义；题目中的 `content` 必须符合对应题型的结构与规则。

### `metadata`

`metadata` 是可选的题库领域元信息对象，例如 `tags`、`source`、`difficulty`、`topic`、`skill`。这些信息用于描述题目的领域属性，具体作答内容由 `content` 保存。

| 字段 | 类型 | 必需 | 说明 |
| --- | --- | --- | --- |
| `source` | string | 否 | 非空的来源标识字符串，如案例中的 `jiangsu-2026-00000` |

`metadata` 允许扩展领域字段。`source` 的字符串编码格式由使用方约定；其他元信息字段的类型和取值由具体领域需求定义。

## 题型索引

当前支持以下 7 个题型，各题型文档定义对应的 `content`：

| 中文题型 | `type` | `content` 文档 |
| --- | --- | --- |
| 普通单选题 | `single_choice` | [single_choice](question-types/single_choice.md) |
| 基于材料/情境的单选题组 | `source_based_single_choice` | [source_based_single_choice](question-types/source_based_single_choice.md) |
| 完形填空 | `blank_choice` | [blank_choice](question-types/blank_choice.md) |
| 七选五 / 共享选项补全 | `shared_option_gap_filling` | [shared_option_gap_filling](question-types/shared_option_gap_filling.md) |
| 语法填空 | `grammar_gap` | [grammar_gap](question-types/grammar_gap.md) |
| 简答题 | `short_answer` | [short_answer](question-types/short_answer.md) |
| 写作题 | `writing` | [writing](question-types/writing.md) |

复用组件见 [components](question-types/components.md)。

## 关联对象

container 组织题目引用。学生学习内容由 [marking-annotation](marking-annotation.md) 和 [note](note.md) 独立保存，不同 student 分别维护同题上的学习记录。

答案、解析和评分细则属于关联的 answer_explanation，多作答点答案需对应题目与作答点。

## 数据库表：question

一行保存一道共享题目，各题型使用同一张 question 表，题型内部字段保存在 content JSON 中。

| 数据库字段 | 类型 | 可空 | 说明 |
| --- | --- | --- | --- |
| id | TEXT | 否 | 数据库主键，由存储层分配或导入上下文提供 |
| type | TEXT | 否 | 七种题型之一，决定 content 结构 |
| metadata | JSON | 是 | 题库元信息对象；缺省时为 NULL |
| content | JSON | 否 | 完整题型内容对象 |
| created_at | TIMESTAMP | 否 | 创建时间，存储层维护 |
| updated_at | TIMESTAMP | 否 | 最近修改时间，存储层维护 |

主键为 id，type 可以建立普通索引。元信息以可扩展对象保存在 metadata JSON 列中。学生归属与学习数组由 marking_annotation 记录维护。

列约束负责 id、type、content 非空及 type 取值；写入层根据 type 校验 content 的对象结构、作答点、占位符和选项等领域规则。container 中 JSON 题目引用的有效性在容器写入层维护，marking_annotation.question_id 则使用普通外键关联本表。

修改正文可能影响所有学生的 context 匹配。学习记录通过 question_id 确定归属，容器顺序由容器内容维护。正文变更后定位失败应明确报告，由调用方处理定位问题。删除被容器或学生记录引用的题目前需先处理依赖关系。

## JSON 与数据库映射

| 领域 JSON | 数据库位置 | 读写规则 |
| --- | --- | --- |
| 存储或读取上下文 question_id | question.id | 由上下文提供题目身份；完整视图可携带 |
| type | question.type | 原样保存，作为 content 的判别字段 |
| metadata | question.metadata | 完整对象；缺省映射为 NULL，读取时省略 |
| content | question.content | 完整保存题型内容对象 |
| 存储元数据 | created_at、updated_at | 由存储层维护 |

读取时用 type、metadata、content 列恢复题目内容 JSON，id 随读取上下文或外层记录提供。题型案例，例如 [single_choice content](../../examples/questions/question-type/single_choice.json)，提供 content；导入时由调用上下文提供题目身份与 type。当前 question 内容案例的上下文身份为 `q-travel-annotations`，与 container 中的题目引用一致。该题的学生学习内容见 [存储内容示例](../../examples/questions/marking-annotation.json)，由 student_id 与 question_id 确定归属。

question.full 按 student_id 与 question_id 读取 marking_annotation.content，组装 marking、annotation 数组及需要展示的义项。完整视图和领域题目分别承担读取用途与共享内容职责。
