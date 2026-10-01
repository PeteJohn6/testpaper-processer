# 普通单选题：`single_choice`

## 适用范围

`single_choice` 表示单个作答点的普通单选题。题目内容本身包含题干和一组选项，作答者从当前选项组中选出一个答案。

典型场景：

- 听力单题选择题。
- 没有共享材料的独立选择题。
- 独立知识点或语境下的三选一、四选一。

阅读材料或听力段落下的多道单选题不使用本题型，应使用 [`source_based_single_choice`](source_based_single_choice.md)。

## 结构示例

```json
{
  "id": "q-single-expedition-audience",
  "type": "single_choice",
  "content": {
    "instruction": "选择最佳答案。",
    "stem": "Who is Expedition Entomology most suitable for?",
    "options": [
      {
        "label": "A",
        "content": "Students interested in insects."
      },
      {
        "label": "B",
        "content": "People looking for a quiet holiday."
      },
      {
        "label": "C",
        "content": "Teachers planning a lecture."
      },
      {
        "label": "D",
        "content": "Families with young children."
      }
    ]
  }
}
```

`content.options` 使用 [`single_select_options`](../components.md#single_select_options) 组件。

## 字段说明

### `question_item`

| 字段 | 类型 | 必需 | 说明 |
| --- | --- | --- | --- |
| `id` | string | 是 | 独立题目 ID |
| `type` | string | 是 | 固定为 `single_choice` |
| `content` | object | 是 | 当前题目纯内容 |

### `content`

| 字段 | 类型 | 必需 | 说明 |
| --- | --- | --- | --- |
| `instruction` | string | 否 | 作答说明；没有独立说明时可省略 |
| `stem` | string | 是 | 题干文本 |
| `options` | array | 是 | 当前题自己的单选选项组 |

## 容器挂载提示

本题型只有一个作答点。挂载到 `exam_paper` 时，`question_instance` 通常使用 `number` 表示卷面题号。

## 题型内校验规则

- `type` 必须是 `single_choice`。
- `content.instruction` 如存在，应是非空文本。
- `content.stem` 应是非空文本。
- `content.options` 必须符合 `single_select_options` 组件规则。
- `content` 不应包含 `source_material`、`items` 或 `option_bank`。
- 正确答案不写入 `question_item`。
