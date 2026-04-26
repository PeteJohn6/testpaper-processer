# 简答题：`short_answer`

## 适用范围

`short_answer` 表示根据材料或题干进行简短主观作答的题型。作答通常有词数、语言或格式限制，但没有选项。

典型场景：

- 阅读表达。
- 回答问题。
- 根据短文简要回答。
- 主观短答。

## 结构示例

```json
{
  "id": "q-short-answer-volunteer-experience",
  "type": "short_answer",
  "content": {
    "instruction": "阅读下面短文，并根据短文内容回答问题。",
    "source_material": {
      "id": "src-volunteer-experience",
      "title": "A Meaningful Volunteer Experience",
      "text": "Last summer, I worked as a volunteer in a small village school...",
      "fragments": [
        {
          "id": "s1",
          "kind": "sentence",
          "text": "Last summer, I worked as a volunteer in a small village school..."
        }
      ]
    },
    "items": [
      {
        "id": "q1",
        "stem": "Why did the writer decide to volunteer in the village school?",
        "answer_constraints": {
          "max_words": 15,
          "answer_language": "english"
        }
      },
      {
        "id": "q2",
        "stem": "What did the writer learn from the experience?",
        "answer_constraints": {
          "max_words": 20,
          "answer_language": "english"
        }
      }
    ]
  }
}
```

## 字段说明

### `question_item`

| 字段 | 类型 | 必需 | 说明 |
| --- | --- | --- | --- |
| `id` | string | 是 | 独立题目 ID |
| `type` | string | 是 | 固定为 `short_answer` |
| `content` | object | 是 | 当前题目纯内容 |

### `content`

| 字段 | 类型 | 必需 | 说明 |
| --- | --- | --- | --- |
| `instruction` | string | 否 | 作答说明；没有独立说明时可省略 |
| `source_material` | object | 否 | 题目前置材料来源对象；标题写入 `source_material.title`，正文写入 `source_material.text` |
| `items` | array | 是 | 有序简答作答点 |
| `items[].id` | string | 是 | 当前作答点稳定标识，用于答案解析定位 |
| `items[].stem` | string | 是 | 问题文本 |
| `items[].answer_constraints` | object | 否 | 作答限制，如最大词数和作答语言 |

## 容器挂载提示

本题型通常包含多个作答点。挂载到 `exam_paper` 时，`question_instance.numbers` 按顺序绑定 `content.items[]`。若只有一个作答点，也可以由容器选择使用 `number`。

## 题型内校验规则

- `type` 必须是 `short_answer`。
- `content.instruction` 如存在，应是非空文本。
- `content.items` 应是非空数组。
- 每个 `content.items[].id` 应是当前题目内容内唯一的非空标识。
- 每个 `content.items[].stem` 应是非空文本。
- `content` 不应包含 `options` 或 `option_bank`。
- `content.items[].answer_constraints.max_words` 如存在，应为正整数。
- 正确答案不写入 `question_item`。
