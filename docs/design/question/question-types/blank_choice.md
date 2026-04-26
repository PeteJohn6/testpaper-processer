# 完形填空：`blank_choice`

## 适用范围

`blank_choice` 表示一篇语篇中有多个空格，每个空格都有自己的单选选项组。作答者针对每个空格从当前空格的选项中选出一个答案。

典型场景：

- 完形填空。
- 语篇内多个空格，每空 A/B/C/D 选项。
- 每个空格独立给出三选一或四选一选项的题型。

共享选项池补全文章不使用本题型，应使用 [`shared_option_gap_filling`](shared_option_gap_filling.md)。

## 结构示例

```json
{
  "id": "q-blank-choice-first-meeting",
  "type": "blank_choice",
  "content": {
    "instruction": "阅读下面短文，从每题所给的A、B、C和D四个选项中选出可以填入空白处的最佳选项。",
    "source_material": {
      "id": "src-first-meeting",
      "text": "I still remember the day when I first met Mr. Smith. He looked at me with a warm {{blank:b1}}.",
      "fragments": [
        {
          "id": "s1",
          "kind": "sentence",
          "text": "He looked at me with a warm {{blank:b1}}."
        }
      ]
    },
    "items": [
      {
        "id": "b1",
        "options": [
          {
            "label": "A",
            "content": "smile"
          },
          {
            "label": "B",
            "content": "voice"
          },
          {
            "label": "C",
            "content": "step"
          },
          {
            "label": "D",
            "content": "idea"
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
| `type` | string | 是 | 固定为 `blank_choice` |
| `content` | object | 是 | 当前题目纯内容 |

### `content`

| 字段 | 类型 | 必需 | 说明 |
| --- | --- | --- | --- |
| `instruction` | string | 否 | 作答说明；没有独立说明时可省略 |
| `source_material` | object | 是 | 带空格的语篇材料来源对象；正文写入 `source_material.text`，空格用 `{{blank:<item_id>}}` 占位 |
| `items` | array | 是 | 每个空格对应的有序作答点 |
| `items[].id` | string | 是 | 当前空格作答点稳定标识，必须匹配材料中的 `{{blank:...}}` |
| `items[].options` | array | 是 | 当前空格自己的单选选项组 |

## 容器挂载提示

本题型通常包含多个空格作答点。挂载到 `exam_paper` 时，`question_instance.numbers` 按顺序绑定 `content.items[]`；`items[].id` 不是卷面题号。

## 题型内校验规则

- `type` 必须是 `blank_choice`。
- `content.instruction` 如存在，应是非空文本。
- `content.source_material.text` 应是非空文本，并至少包含一个 `{{blank:...}}` 占位符。
- `content.items[].id` 和材料文本中的 `{{blank:...}}` 应使用同一组内容内部引用。
- 每个 `content.items[].options` 必须符合 `single_select_options` 组件规则。
- `content` 不应包含 `option_bank`。
- 正确答案不写入 `question_item`。
