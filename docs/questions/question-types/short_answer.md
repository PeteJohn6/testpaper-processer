# 简答题：`short_answer`

本文档定义 `type = short_answer` 对应的 `content`。题目顶层字段见 [题目模型](../question.md)。

## 适用范围

`short_answer` 表示根据材料或题干进行简短主观作答的题型。作答通常有词数、语言或格式限制，但没有选项。

典型场景：

- 阅读表达。
- 回答问题。
- 根据短文简要回答。
- 主观短答。

## 结构示例

当前没有保留的独立简答题案例，题型结构由下述规则定义。

## `content` 字段

| 字段 | 类型 | 必需 | 说明 |
| --- | --- | --- | --- |
| `instruction` | string | 否 | 作答说明；没有独立说明时可省略 |
| `source_material` | object | 否 | 题目前置材料来源对象；标题写入 `source_material.title`，正文写入 `source_material.text` |
| `items` | array | 是 | 有序简答作答点 |
| `items[].id` | string | 是 | 当前作答点稳定标识，用于答案解析定位 |
| `items[].stem` | string | 是 | 问题文本 |
| `items[].answer_constraints` | object | 否 | 作答限制，如最大词数和作答语言 |

`content.source_material` 保存必需的 `text` 与可选的 `title`。材料归属于当前 question，不保存独立材料 ID 或预切分片段。学生的疑问标记与学习批注定位题目中的原始文本，见 [marking-annotation](../marking-annotation.md)。

## 题型内校验规则

- `content.instruction` 如存在，应是非空文本。
- `content.items` 应是非空数组。
- 每个 `content.items[].id` 应是当前题目内容内唯一的非空标识。
- 每个 `content.items[].stem` 应是非空文本。
- `content` 不应包含 `options` 或 `option_bank`。
- `content.items[].answer_constraints.max_words` 如存在，应为正整数。
