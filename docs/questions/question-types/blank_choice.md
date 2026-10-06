# 完形填空：`blank_choice`

本文档定义 `type = blank_choice` 对应的 `content`。题目顶层字段见 [题目模型](../question.md)。

## 适用范围

`blank_choice` 表示一篇语篇中有多个空格，每个空格都有自己的单选选项组。作答者针对每个空格从当前空格的选项中选出一个答案。

典型场景：

- 完形填空。
- 语篇内多个空格，每空 A/B/C/D 选项。
- 每个空格独立给出三选一或四选一选项的题型。

共享选项池补全文章不使用本题型，应使用 [`shared_option_gap_filling`](shared_option_gap_filling.md)。

## 结构示例

[设计案例 `blank_choice`](../../../examples/questions/question-type/blank_choice.json)。

每个 `content.items[].options` 使用 [`single_select_options`](components.md#single_select_options) 组件。

## `content` 字段

| 字段 | 类型 | 必需 | 说明 |
| --- | --- | --- | --- |
| `instruction` | string | 否 | 作答说明；没有独立说明时可省略 |
| `source_material` | object | 是 | 带空格的语篇材料来源对象；正文写入 `source_material.text`，空格用 `{{blank:<item_id>}}` 占位 |
| `items` | array | 是 | 每个空格对应的有序作答点 |
| `items[].id` | string | 是 | 当前空格作答点稳定标识，必须匹配材料中的 `{{blank:...}}` |
| `items[].options` | array | 是 | 当前空格自己的单选选项组 |

`content.source_material` 保存必需的 `text` 与可选的 `title`。材料归属于当前 question，不保存独立材料 ID 或预切分片段。学生的疑问标记与学习批注定位题目中的原始文本，见 [marking-annotation](../marking-annotation.md)。

## 题型内校验规则

- `content.instruction` 如存在，应是非空文本。
- `content.source_material.text` 应是非空文本，并至少包含一个 `{{blank:...}}` 占位符。
- `content.items[].id` 和材料文本中的 `{{blank:...}}` 应使用同一组内容内部引用。
- 每个 `content.items[].options` 必须符合 `single_select_options` 组件规则。
- `content` 不应包含 `option_bank`。
