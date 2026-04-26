# 七选五 / 共享选项补全：`shared_option_gap_filling`

## 适用范围

`shared_option_gap_filling` 表示一组空格共享同一个选项池的补全题。作答者从题后选项池中选择句子或短语填回文章，选项池通常包含多余选项。

典型场景：

- 七选五。
- 六选五。
- 从共享选项池中选句子还原文章。

每个空格都有独立选项组的完形填空不使用本题型，应使用 [`blank_choice`](blank_choice.md)。

## 结构示例

```json
{
  "id": "q-gap-filling-better-habits",
  "type": "shared_option_gap_filling",
  "content": {
    "instruction": "根据短文内容，从短文后的选项中选出能填入空白处的最佳选项。选项中有两项为多余选项。",
    "source_material": {
      "id": "src-better-habits",
      "title": "How to Build Better Habits",
      "text": "Building better habits is not only about willpower. {{blank:g1}}\n\nA clear plan can make the process easier. {{blank:g2}}",
      "fragments": [
        {
          "id": "s1",
          "kind": "sentence",
          "text": "Building better habits is not only about willpower."
        }
      ]
    },
    "option_bank": [
      {
        "label": "A",
        "content": "Start with a small and specific action."
      },
      {
        "label": "B",
        "content": "However, not every habit is worth keeping."
      },
      {
        "label": "C",
        "content": "This is why environment matters."
      },
      {
        "label": "D",
        "content": "Track your progress in a visible way."
      },
      {
        "label": "E",
        "content": "The same idea applies to study habits."
      },
      {
        "label": "F",
        "content": "People often ignore this simple step."
      },
      {
        "label": "G",
        "content": "A habit becomes easier when it has a clear cue."
      }
    ],
    "items": [
      {
        "id": "g1",
        "allowed_option_labels": ["A", "B", "C", "D", "E", "F", "G"]
      },
      {
        "id": "g2",
        "allowed_option_labels": ["A", "B", "C", "D", "E", "F", "G"]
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
| `type` | string | 是 | 固定为 `shared_option_gap_filling` |
| `content` | object | 是 | 当前题目纯内容 |

### `content`

| 字段 | 类型 | 必需 | 说明 |
| --- | --- | --- | --- |
| `instruction` | string | 否 | 作答说明；没有独立说明时可省略 |
| `source_material` | object | 是 | 带空格的语篇材料来源对象；标题写入 `source_material.title`，正文写入 `source_material.text`，空格用 `{{blank:<item_id>}}` 占位 |
| `option_bank` | array | 是 | 整组题共享的选项池 |
| `option_bank[].label` | string | 是 | 选项标签 |
| `option_bank[].content` | string | 是 | 选项内容 |
| `items` | array | 是 | 每个空格对应的有序作答点 |
| `items[].id` | string | 是 | 当前空格作答点稳定标识，必须匹配材料中的 `{{blank:...}}` |
| `items[].allowed_option_labels` | array | 否 | 当前空格允许使用的选项标签；省略时表示可使用整个选项池 |

## 容器挂载提示

本题型通常包含多个空格作答点。挂载到 `exam_paper` 时，`question_instance.numbers` 按顺序绑定 `content.items[]`；`items[].id` 不是卷面题号。

## 题型内校验规则

- `type` 必须是 `shared_option_gap_filling`。
- `content.instruction` 如存在，应是非空文本。
- `content.source_material.text` 应是非空文本，并至少包含一个 `{{blank:...}}` 占位符。
- `content.items[].id` 和材料文本中的 `{{blank:...}}` 应使用同一组内容内部引用。
- `content.option_bank` 必须是非空数组。
- 同一 `content.option_bank` 内的 `label` 不应重复。
- `content.items[].allowed_option_labels` 如存在，必须是 `content.option_bank[].label` 的子集。
- 不要把共享选项池题型拆成多个完全独立的 `single_choice`，否则共享选项和多余选项关系会丢失。
- 正确答案不写入 `question_item`。
