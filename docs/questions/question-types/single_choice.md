# 普通单选题：`single_choice`

本文档定义 `type = single_choice` 对应的 `content`。题目顶层字段见 [题目模型](../question.md)。

## 适用范围

`single_choice` 表示单个作答点的普通单选题。题目内容本身包含题干和一组选项，作答者从当前选项组中选出一个答案。

典型场景：

- 听力单题选择题。
- 没有共享材料的独立选择题。
- 独立知识点或语境下的三选一、四选一。

阅读材料或听力段落下的多道单选题不使用本题型，应使用 [`source_based_single_choice`](source_based_single_choice.md)。

## 结构示例

[设计案例 `single_choice`](../../../examples/questions/question-type/single_choice.json)。

`content.options` 使用 [`single_select_options`](components.md#single_select_options) 组件。

## `content` 字段

| 字段 | 类型 | 必需 | 说明 |
| --- | --- | --- | --- |
| `stem` | string | 是 | 题干文本 |
| `options` | array | 是 | 当前题自己的单选选项组 |

## 题型内校验规则

- `content.stem` 应是非空文本。
- `content.options` 必须符合 `single_select_options` 组件规则。
- `content` 仅包含 `stem` 和 `options`，不定义 `instruction`、`source_material`、`items` 或 `option_bank`。
