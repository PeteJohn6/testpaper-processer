# 语法填空：`grammar_gap`

## 适用范围

`grammar_gap` 表示语篇中的语法填空题。每个空格需要作答者填入一个或少量单词，空格可能带括号提示词，也可能没有提示词。

典型场景：

- 语法填空。
- 短文填空。
- 给词变形。
- 无提示词填空。

## 结构示例

```json
{
  "type": "grammar_gap",
  "numbers": [56, 57, 58, 59, 60],
  "content": {
    "instruction": "阅读下面短文，在空白处填入1个适当的单词或括号内单词的正确形式。",
    "source_material": "The city has become one of the most popular places {{blank:56}} tourists.\n\nMany visitors are deeply {{blank:57}} (impress) by its history.",
    "items": [
      {
        "number": 56,
        "prompt_word": null,
        "answer_constraints": {
          "max_words": 1
        }
      },
      {
        "number": 57,
        "prompt_word": "impress",
        "answer_constraints": {
          "max_words": 1,
          "requires_word_transformation": true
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
| `type` | string | 是 | 固定为 `grammar_gap` |
| `numbers` | array | 是 | 当前语法填空覆盖的卷面题号 |
| `content` | object | 是 | 当前题目自包含内容 |

### `content`

| 字段 | 类型 | 必需 | 说明 |
| --- | --- | --- | --- |
| `instruction` | string | 否 | 作答说明；没有独立说明时可省略 |
| `source_title` | string | 否 | 材料标题；无标题时省略 |
| `source_material` | string | 是 | 带空格的语篇材料；多段材料用空行 `\n\n` 分隔，空格用 `{{blank:n}}` 占位 |
| `items` | array | 是 | 每个空格对应的作答点 |
| `items[].number` | number | 是 | 空格对应卷面题号 |
| `items[].prompt_word` | string/null | 否 | 提示词；无提示词时为 `null` |
| `items[].answer_constraints` | object | 否 | 作答限制，如最大词数、是否需要词形变化 |

## 题型内校验规则

- `type` 必须是 `grammar_gap`。
- 必须使用 `numbers`，不使用单题 `number`。
- `content.instruction` 如存在，应是非空文本。
- `content.source_material` 应是非空文本，并至少包含一个 `{{blank:n}}` 占位符。
- `content.items[].number` 和材料文本中的 `{{blank:n}}` 应使用同一组卷面题号。
- 每个 `content.items[].number` 必须出现在 `numbers` 中。
- `content.items[].prompt_word` 应与正文中对应空格后的括号提示词保持一致；无提示词时可为 `null`。
- `content` 不应包含 `options` 或 `option_bank`。
- 正确答案不写入试卷 IR。
