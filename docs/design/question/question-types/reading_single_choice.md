# 阅读理解单选题：`reading_single_choice`

## 适用范围

`reading_single_choice` 表示“材料 + 多个单选作答点”的题目内容。整篇阅读材料及其多个作答点属于同一个 `question_item.content`，每个作答点有自己的题干和选项。

典型场景：

- 阅读理解 A/B/C/D 篇。
- 一段材料后跟多道四选一题。
- 一段材料后跟多道三选一题。

单个作答点、没有共享材料的选择题应使用 [`single_choice`](single_choice.md)。

## 结构示例

```json
{
  "id": "q-reading-expedition-entomology",
  "type": "reading_single_choice",
  "content": {
    "instruction": "阅读下面短文，从每题所给的A、B、C和D四个选项中选出最佳选项。",
    "source_material": {
      "id": "src-expedition-entomology",
      "title": "Expedition Entomology",
      "text": "Expedition Entomology is a programme designed for students...",
      "fragments": [
        {
          "id": "s1",
          "kind": "sentence",
          "text": "Expedition Entomology is a programme designed for students..."
        }
      ]
    },
    "items": [
      {
        "id": "q1",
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
      },
      {
        "id": "q2",
        "stem": "What will participants probably do?",
        "options": [
          {
            "label": "A",
            "content": "Observe insects in the field."
          },
          {
            "label": "B",
            "content": "Write a travel guide."
          },
          {
            "label": "C",
            "content": "Organize a public concert."
          },
          {
            "label": "D",
            "content": "Design a new classroom."
          }
        ]
      }
    ]
  }
}
```

每个 `content.items[].options` 使用 [`single_select_options`](../components.md#single_select_options) 组件。

## 字段说明

### `question_item`

| 字段 | 类型 | 必需 | 说明 |
| --- | --- | --- | --- |
| `id` | string | 是 | 独立题目 ID |
| `type` | string | 是 | 固定为 `reading_single_choice` |
| `content` | object | 是 | 当前题目纯内容 |

### `content`

| 字段 | 类型 | 必需 | 说明 |
| --- | --- | --- | --- |
| `instruction` | string | 否 | 作答说明；没有独立说明时可省略 |
| `source_material` | object | 是 | 阅读材料来源对象；标题写入 `source_material.title`，正文写入 `source_material.text` |
| `items` | array | 是 | 材料下的有序单选作答点 |
| `items[].id` | string | 是 | 当前作答点稳定标识，用于答案解析定位 |
| `items[].stem` | string | 是 | 作答点题干 |
| `items[].options` | array | 是 | 当前作答点自己的单选选项组 |

## 容器挂载提示

本题型通常包含多个作答点。挂载到 `exam_paper` 时，`question_instance.numbers` 按顺序绑定 `content.items[]`。

## 题型内校验规则

- `type` 必须是 `reading_single_choice`。
- `content.instruction` 如存在，应是非空文本。
- `content.source_material.text` 应是非空文本。
- `content.items` 应是非空数组。
- 每个 `content.items[].id` 应是当前题目内容内唯一的非空标识。
- 每个 `content.items[].stem` 应是非空文本。
- 每个 `content.items[].options` 必须符合 `single_select_options` 组件规则。
- `content` 不应包含 `option_bank`。
- 正确答案不写入 `question_item`。
