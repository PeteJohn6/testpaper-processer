# 阅读理解单选题：`reading_single_choice`

## 适用范围

`reading_single_choice` 表示“材料 + 多个单选作答点”的题目单元。整篇阅读材料及其多个题号作为一个 `question`，每个作答点有自己的题干和选项。

典型场景：

- 阅读理解 A/B/C/D 篇。
- 一段材料后跟多道四选一题。
- 一段材料后跟多道三选一题。

单个题号、没有共享材料的选择题应使用 [`single_choice`](single_choice.md)。

## 结构示例

```json
{
  "type": "reading_single_choice",
  "label": "A",
  "numbers": [21, 22, 23],
  "content": {
    "instruction": "阅读下面短文，从每题所给的A、B、C和D四个选项中选出最佳选项。",
    "source_material": "Expedition Entomology is a programme designed for students...",
    "items": [
      {
        "number": 21,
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
        "number": 22,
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

### 公共外壳

| 字段 | 类型 | 必需 | 说明 |
| --- | --- | --- | --- |
| `type` | string | 是 | 固定为 `reading_single_choice` |
| `numbers` | array | 是 | 当前材料覆盖的卷面题号 |
| `label` | string | 否 | 卷面标签，如 `A`、`B` |
| `content` | object | 是 | 当前题目自包含内容 |

### `content`

| 字段 | 类型 | 必需 | 说明 |
| --- | --- | --- | --- |
| `instruction` | string | 否 | 作答说明；没有独立说明时可省略 |
| `source_title` | string | 否 | 材料标题；无标题时省略 |
| `source_material` | string | 是 | 阅读材料内容；多段材料用空行 `\n\n` 分隔 |
| `items` | array | 是 | 材料下的单选作答点 |
| `items[].number` | number | 是 | 作答点卷面题号 |
| `items[].stem` | string | 是 | 作答点题干 |
| `items[].options` | array | 是 | 当前作答点自己的单选选项组 |

## 题型内校验规则

- `type` 必须是 `reading_single_choice`。
- 必须使用 `numbers`，不使用单题 `number`。
- `content.instruction` 如存在，应是非空文本。
- `content.source_material` 应是非空文本。
- `content.items` 应是非空数组。
- 每个 `content.items[].number` 必须出现在 `numbers` 中。
- 每个 `content.items[].stem` 应是非空文本。
- 每个 `content.items[].options` 必须符合 `single_select_options` 组件规则。
- `content` 不应包含 `option_bank`。
- 正确答案不写入试卷 IR。
