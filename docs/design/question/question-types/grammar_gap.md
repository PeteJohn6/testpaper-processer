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
  "id": "q-grammar-gap-city-history",
  "type": "grammar_gap",
  "content": {
    "instruction": "阅读下面短文，在空白处填入1个适当的单词或括号内单词的正确形式。",
    "source_material": {
      "id": "src-city-history",
      "text": "The city has become one of the most popular places {{blank:g1}} tourists.\n\nMany visitors are deeply {{blank:g2}} (impress) by its history.",
      "fragments": [
        {
          "id": "s1",
          "kind": "sentence",
          "text": "Many visitors are deeply {{blank:g2}} (impress) by its history."
        }
      ]
    },
    "items": [
      {
        "id": "g1",
        "prompt_word": null,
        "answer_constraints": {
          "max_words": 1
        }
      },
      {
        "id": "g2",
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

### `question_item`

| 字段 | 类型 | 必需 | 说明 |
| --- | --- | --- | --- |
| `id` | string | 是 | 独立题目 ID |
| `type` | string | 是 | 固定为 `grammar_gap` |
| `content` | object | 是 | 当前题目纯内容 |

### `content`

| 字段 | 类型 | 必需 | 说明 |
| --- | --- | --- | --- |
| `instruction` | string | 否 | 作答说明；没有独立说明时可省略 |
| `source_material` | object | 是 | 带空格的语篇材料来源对象；正文写入 `source_material.text`，空格用 `{{blank:<item_id>}}` 占位 |
| `items` | array | 是 | 每个空格对应的有序作答点 |
| `items[].id` | string | 是 | 当前空格作答点稳定标识，必须匹配材料中的 `{{blank:...}}` |
| `items[].prompt_word` | string/null | 否 | 提示词；无提示词时为 `null` |
| `items[].answer_constraints` | object | 否 | 作答限制，如最大词数、是否需要词形变化 |

## 容器挂载提示

本题型通常包含多个空格作答点。挂载到 `exam_paper` 时，`question_instance.numbers` 按顺序绑定 `content.items[]`；`items[].id` 不是卷面题号。

## 题型内校验规则

- `type` 必须是 `grammar_gap`。
- `content.instruction` 如存在，应是非空文本。
- `content.source_material.text` 应是非空文本，并至少包含一个 `{{blank:...}}` 占位符。
- `content.items[].id` 和材料文本中的 `{{blank:...}}` 应使用同一组内容内部引用。
- `content.items[].prompt_word` 应与正文中对应空格后的括号提示词保持一致；无提示词时可为 `null`。
- `content` 不应包含 `options` 或 `option_bank`。
- 正确答案不写入 `question_item`。
