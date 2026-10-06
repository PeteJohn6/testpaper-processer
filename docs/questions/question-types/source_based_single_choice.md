# 基于材料/情境的单选题组：`source_based_single_choice`

本文档定义 `type = source_based_single_choice` 对应的 `content`。题目顶层字段见 [题目模型](../question.md)。

## 适用范围

`source_based_single_choice` 表示“共同材料或共同情境 + 多个单选作答点”的题目内容。阅读理解 A/B/C/D、听力长对话/独白后的多小题，以及其他共享同一段材料或情境说明的单选题组，都应使用这一结构。

典型场景：

- 阅读材料后跟多道四选一题。
- 听一段录音后回答多道三选一题。
- 一段图文、公告、对话场景后跟多道单选题。

单个作答点、没有共享材料或情境的选择题应使用 [`single_choice`](single_choice.md)。

## 结构示例

阅读题组：

[设计案例 `source_based_single_choice`](../../../examples/questions/question-type/source_based_single_choice.json)。

当前保留的案例为阅读题组，尚无独立的完整听力题组案例。

## `content` 字段

| 字段 | 类型 | 必需 | 说明 |
| --- | --- | --- | --- |
| `instruction` | string | 否 | 非空的作答说明 |
| `source_material` | object | 是 | 共享材料或情境正文 |
| `items` | array | 是 | 非空的有序单选作答点数组 |
| `items[].id` | string | 是 | 当前内容内唯一的作答点标识 |
| `items[].stem` | string | 是 | 非空的问题文本 |
| `items[].options` | array | 是 | 当前作答点的单选选项组，使用 [`single_select_options`](components.md#single_select_options) 组件 |

`content.source_material` 保存必需的 `text` 与可选的 `title`。材料归属于当前 question，不保存独立材料 ID 或预切分片段。学生的疑问标记与学习批注定位题目中的原始文本，见 [marking-annotation](../marking-annotation.md)。

没有听力原文时，`source_material.text` 应写入明确占位说明，避免把共享录音情境拆散到多个独立 `single_choice` 题目中。

## 题型内校验规则

- `content.items[]` 按作答点顺序排列，保留共享材料及其全部子问题。
- 每个 `items[].id` 是当前内容内唯一的非空标识，只在当前题目内容内有效。
- 每个 `items[].options` 必须符合 `single_select_options` 组件规则。

`schema/ir/question/question-types/source_based_single_choice.schema.json` 直接检查 `content` 结构，作答点标识和选项标签唯一性由语义检查补充。
