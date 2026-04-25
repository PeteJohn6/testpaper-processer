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
  "type": "short_answer",
  "label": "阅读表达",
  "numbers": [61, 62, 63],
  "content": {
    "instruction": "阅读下面短文，并根据短文内容回答问题。",
    "source_title": "A Meaningful Volunteer Experience",
    "source_material": "Last summer, I worked as a volunteer in a small village school...",
    "items": [
      {
        "number": 61,
        "stem": "Why did the writer decide to volunteer in the village school?",
        "answer_constraints": {
          "max_words": 15,
          "answer_language": "english"
        }
      },
      {
        "number": 62,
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

### 公共外壳

| 字段 | 类型 | 必需 | 说明 |
| --- | --- | --- | --- |
| `type` | string | 是 | 固定为 `short_answer` |
| `numbers` | array | 是 | 当前简答题覆盖的卷面题号 |
| `label` | string | 否 | 卷面标签；没有独立标签时省略 |
| `content` | object | 是 | 当前题目自包含内容 |

### `content`

| 字段 | 类型 | 必需 | 说明 |
| --- | --- | --- | --- |
| `instruction` | string | 否 | 作答说明；没有独立说明时可省略 |
| `source_title` | string | 否 | 材料标题；无标题时省略 |
| `source_material` | string | 否 | 题目前置材料；无材料时可省略，多段材料用空行 `\n\n` 分隔 |
| `items` | array | 是 | 简答作答点 |
| `items[].number` | number | 是 | 作答点卷面题号 |
| `items[].stem` | string | 是 | 问题文本 |
| `items[].answer_constraints` | object | 否 | 作答限制，如最大词数和作答语言 |

## 题型内校验规则

- `type` 必须是 `short_answer`。
- 必须使用 `numbers`，不使用单题 `number`。
- `content.instruction` 如存在，应是非空文本。
- `content.items` 应是非空数组。
- 每个 `content.items[].number` 必须出现在 `numbers` 中。
- 每个 `content.items[].stem` 应是非空文本。
- `content` 不应包含 `options` 或 `option_bank`。
- `content.items[].answer_constraints.max_words` 如存在，应为正整数。
- 正确答案不写入试卷 IR。
