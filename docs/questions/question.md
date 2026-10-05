# Question IR

本文档定义独立题目实体的 `id`、`type`、`metadata` 字段及关联方式。`content` 的具体结构由对应 `type` 的题型文档定义。

题目实体结构：

```text
question
├── id
├── type
├── metadata
└── content
```

## 1. `question`

`question` 表示题库级或作者侧可复用题目。

| 字段 | 类型 | 必需 | 说明 |
| --- | --- | --- | --- |
| `id` | string | 是 | 题目实体的稳定标识 |
| `type` | string | 是 | 题型枚举，决定 `content` 内部结构 |
| `metadata` | object | 否 | 题库领域元信息 |
| `content` | object | 是 | 结构由 `type` 对应的题型定义 |

[完整题目案例](../../examples/questions/question.json)展示顶层字段；各题型案例单独展示 `content`。

### `id`

`id` 是独立题目实体的稳定标识，必须是非空字符串。答案解析和语言分析通过该标识关联题目；题目独立保存和复用时保持同一身份。

### `type`

`type` 是必需的题型枚举，取值见下方题型索引。它决定 `content` 使用哪一份题型定义；题目中的 `content` 必须符合对应题型的结构与规则。

### `metadata`

`metadata` 是可选的题库领域元信息对象，例如 `tags`、`source`、`difficulty`、`topic`、`skill`。这些信息用于描述题目的领域属性，具体作答内容由 `content` 保存。

| 字段 | 类型 | 必需 | 说明 |
| --- | --- | --- | --- |
| `source` | string | 否 | 非空的来源标识字符串，如案例中的 `jiangsu-2026-00000` |

`metadata` 允许扩展领域字段。`source` 不规定字符串编码格式；其他元信息字段的类型和取值尚未统一定义。

## 2. 题型索引

当前支持以下 7 个题型，各题型文档定义对应的 `content`：

| 中文题型 | `type` | `content` 文档 |
| --- | --- | --- |
| 普通单选题 | `single_choice` | [question/question-types/single_choice.md](question/question-types/single_choice.md) |
| 基于材料/情境的单选题组 | `source_based_single_choice` | [question/question-types/source_based_single_choice.md](question/question-types/source_based_single_choice.md) |
| 完形填空 | `blank_choice` | [question/question-types/blank_choice.md](question/question-types/blank_choice.md) |
| 七选五 / 共享选项补全 | `shared_option_gap_filling` | [question/question-types/shared_option_gap_filling.md](question/question-types/shared_option_gap_filling.md) |
| 语法填空 | `grammar_gap` | [question/question-types/grammar_gap.md](question/question-types/grammar_gap.md) |
| 简答题 | `short_answer` | [question/question-types/short_answer.md](question/question-types/short_answer.md) |
| 写作题 | `writing` | [question/question-types/writing.md](question/question-types/writing.md) |

复用组件见 [question/components.md](question/components.md)。

## 3. 答案与解析

`question` 不保存正确答案。答案、解析、评分细则进入独立的 `answer_explanation` companion 文件，并通过 `target.question_id` 与可选 `target.item_id` 定位。多作答点题目的单题答案应使用 `question_id + item_id` 定位。

语言分析通过 `language_analysis.question_id` 关联题目，再通过 `target.text_path`、分词标识和 token 区间定位正文。结构与语义检查见 [语言分析](question/language_analysis.md)。
