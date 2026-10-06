# 七选五 / 共享选项补全：`shared_option_gap_filling`

本文档定义 `type = shared_option_gap_filling` 对应的 `content`。题目顶层字段见 [题目模型](../question.md)。

## 适用范围

`shared_option_gap_filling` 表示一组空格共享同一个选项池的补全题。作答者从题后选项池中选择句子或短语填回文章，选项池通常包含多余选项。

典型场景：

- 七选五。
- 六选五。
- 从共享选项池中选句子还原文章。

每个空格都有独立选项组的完形填空不使用本题型，应使用 [`blank_choice`](blank_choice.md)。

## 结构示例

[设计案例 `shared_option_gap_filling`](../../../examples/questions/question-type/shared_option_gap_filling.json)。

## `content` 字段

| 字段 | 类型 | 必需 | 说明 |
| --- | --- | --- | --- |
| `instruction` | string | 否 | 作答说明；没有独立说明时可省略 |
| `source_material` | object | 是 | 带空格的语篇材料来源对象；标题写入 `source_material.title`，正文写入 `source_material.text`，空格用 `{{blank:<item_id>}}` 占位 |
| `option_bank` | array | 是 | 整组题共享的选项池 |
| `option_bank[].label` | string | 是 | 选项标签 |
| `option_bank[].content` | string | 是 | 选项内容 |
| `items` | array | 是 | 每个空格对应的有序作答点 ID 数组 |
| `items[]` | string | 是 | 当前空格作答点稳定标识，必须匹配材料中的 `{{blank:...}}` |

每个空格都使用完整的 `option_bank`，不单独声明允许使用的选项标签。`items[]` 直接保存 ID 字符串，不包装为对象。

`content.source_material` 保存必需的 `text` 与可选的 `title`。材料归属于当前 question，不保存独立材料 ID 或预切分片段。学生的疑问标记与学习批注定位题目中的原始文本，见 [marking-annotation](../marking-annotation.md)。

## 题型内校验规则

- `content.instruction` 如存在，应是非空文本。
- `content.source_material.text` 应是非空文本，并至少包含一个 `{{blank:...}}` 占位符。
- `content.items` 必须是非空数组，其中每个元素都是当前题目内容内唯一的非空 ID 字符串。
- `content.items[]` 必须与材料文本中的 `{{blank:...}}` 按出现顺序逐一对应。
- `content.option_bank` 必须是非空数组。
- 同一 `content.option_bank` 内的 `label` 不应重复。
- 不要把共享选项池题型拆成多个完全独立的 `single_choice`，否则共享选项和多余选项关系会丢失。
