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
  "type": "blank_choice",
  "numbers": [41, 42, 43, 44, 45],
  "content": {
    "instruction": "阅读下面短文，从每题所给的A、B、C和D四个选项中选出可以填入空白处的最佳选项。",
    "source_material": "I still remember the day when I first met Mr. Smith. He looked at me with a warm {{blank:41}}.",
    "items": [
      {
        "number": 41,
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

### 公共外壳

| 字段 | 类型 | 必需 | 说明 |
| --- | --- | --- | --- |
| `type` | string | 是 | 固定为 `blank_choice` |
| `numbers` | array | 是 | 当前完形填空覆盖的卷面题号 |
| `content` | object | 是 | 当前题目自包含内容 |

### `content`

| 字段 | 类型 | 必需 | 说明 |
| --- | --- | --- | --- |
| `instruction` | string | 否 | 作答说明；没有独立说明时可省略 |
| `source_title` | string | 否 | 材料标题；无标题时省略 |
| `source_material` | string | 是 | 带空格的语篇材料；多段材料用空行 `\n\n` 分隔，空格用 `{{blank:n}}` 占位 |
| `items` | array | 是 | 每个空格对应的作答点 |
| `items[].number` | number | 是 | 空格对应卷面题号 |
| `items[].options` | array | 是 | 当前空格自己的单选选项组 |

## 题型内校验规则

- `type` 必须是 `blank_choice`。
- 必须使用 `numbers`，不使用单题 `number`。
- `content.instruction` 如存在，应是非空文本。
- `content.source_material` 应是非空文本，并至少包含一个 `{{blank:n}}` 占位符。
- `content.items[].number` 和材料文本中的 `{{blank:n}}` 应使用同一组卷面题号。
- 每个 `content.items[].number` 必须出现在 `numbers` 中。
- 每个 `content.items[].options` 必须符合 `single_select_options` 组件规则。
- `content` 不应包含 `option_bank`。
- 正确答案不写入试卷 IR。
