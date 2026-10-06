# 写作题：`writing`

本文档定义 `type = writing` 对应的 `content`。题目顶层字段见 [题目模型](../question.md)。

## 适用范围

`writing` 表示需要生成较长文本的主观写作题。题目可以只有写作任务，也可以带阅读材料、段落开头语或格式要求。

典型场景：

- 应用文写作。
- 读后续写。
- 概要写作。
- 开放作文。

## 结构示例

应用文写作：

[设计案例 `writing`](../../../examples/questions/question-type/writing.json)。

当前保留的案例展示应用文写作，尚无独立的读后续写案例。

## `content` 字段

| 字段 | 类型 | 必需 | 说明 |
| --- | --- | --- | --- |
| `instruction` | string | 是 | 当前写作题的作答说明 |
| `writing_task_type` | string | 是 | 写作任务类型，如 `practical_writing`、`continuation_writing` |
| `prompt` | object | 否 | 应用文、开放作文等任务提示 |
| `source_material` | object | 否 | 读后续写、概要写作等前置材料来源对象；标题写入 `source_material.title`，正文写入 `source_material.text` |
| `continuation_prompts` | array | 否 | 读后续写的段落开头语 |
| `answer_constraints` | object | 否 | 字数、语言、格式、段落数量等限制 |

`content.source_material` 保存必需的 `text` 与可选的 `title`。材料归属于当前 question，不保存独立材料 ID 或预切分片段。学生的疑问标记与学习批注定位题目中的原始文本，见 [marking-annotation](../marking-annotation.md)。

## 题型内校验规则

- `content.instruction` 必须是非空文本。
- `content.writing_task_type` 应是非空文本。
- `content.writing_task_type = practical_writing` 时，通常应提供 `content.prompt` 或足够完整的 `content.instruction`。
- `content.writing_task_type = continuation_writing` 时，应提供 `content.source_material` 和 `content.continuation_prompts`。
- `content.continuation_prompts[].paragraph_no` 不应重复。
- `content.answer_constraints.word_count.min` 和 `content.answer_constraints.word_count.max` 如同时存在，`min` 不应大于 `max`。
- `content` 不应包含 `options`、`option_bank` 或 `items`。
