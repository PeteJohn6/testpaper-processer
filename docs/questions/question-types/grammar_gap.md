# 语法填空：`grammar_gap`

本文档定义 `type = grammar_gap` 对应的 `content`。题目顶层字段见 [题目模型](../question.md)。

## 适用范围

`grammar_gap` 表示语篇中的语法填空题。每个空格需要作答者填入一个或少量单词，空格可能带括号提示词，也可能没有提示词。

典型场景：

- 语法填空。
- 短文填空。
- 给词变形。
- 无提示词填空。

## 结构示例

[完整语法填空案例](../../../examples/questions/question-type/grammar_gap.json)展示不带提示词和词形转换两种空格。

## `content` 字段

| 字段 | 类型 | 必需 | 说明 |
| --- | --- | --- | --- |
| `instruction` | string | 否 | 作答说明；没有独立说明时可省略 |
| `source_material` | object | 是 | 带空格的语篇材料来源对象；正文写入 `source_material.text`，空格用 `{{blank:<item_id>}}` 占位 |
| `items` | array | 是 | 每个空格对应的有序作答点 |
| `items[].id` | string | 是 | 当前空格作答点稳定标识，必须匹配材料中的 `{{blank:...}}` |
| `items[].prompt_word` | string/null | 否 | 提示词；无提示词时为 `null` |
| `items[].answer_constraints` | object | 否 | 作答限制，如最大词数、是否需要词形变化 |

`content.source_material` 保存必需的 `text` 与可选的 `title`。材料归属于当前 question，不保存独立材料 ID 或预切分片段。学生的疑问标记与学习批注定位题目中的原始文本，见 [marking-annotation](../marking-annotation.md)。

## 题型内校验规则

- `content.instruction` 如存在，应是非空文本。
- `content.source_material.text` 应是非空文本，并至少包含一个 `{{blank:...}}` 占位符。
- `content.items[].id` 和材料文本中的 `{{blank:...}}` 应使用同一组内容内部引用。
- `content.items[].prompt_word` 应与正文中对应空格后的括号提示词保持一致；无提示词时可为 `null`。
- `content` 不应包含 `options` 或 `option_bank`。
