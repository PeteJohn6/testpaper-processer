# 写作题：`writing`

## 适用范围

`writing` 表示需要生成较长文本的主观写作题。题目可以只有写作任务，也可以带阅读材料、段落开头语或格式要求。

典型场景：

- 应用文写作。
- 读后续写。
- 概要写作。
- 开放作文。

## 结构示例

应用文写作：

```json
{
  "id": "q-writing-email-invitation",
  "type": "writing",
  "content": {
    "instruction": "假定你是李华，请给外教 Chris 写一封邮件。",
    "writing_task_type": "practical_writing",
    "prompt": {
      "role": "李华",
      "audience": "外教 Chris",
      "situation": "你校将举办英语戏剧节",
      "task": "邀请他担任评委",
      "requirements": [
        "介绍活动时间和地点",
        "说明邀请原因",
        "期待回复"
      ]
    },
    "answer_constraints": {
      "word_count": {
        "min": 80,
        "max": 120
      },
      "language": "english",
      "format": "email"
    }
  }
}
```

读后续写：

```json
{
  "id": "q-writing-continuation-rainy-afternoon",
  "type": "writing",
  "content": {
    "instruction": "阅读下面材料，根据其内容和所给段落开头语续写两段，使之构成一篇完整的短文。",
    "writing_task_type": "continuation_writing",
    "source_material": {
      "id": "src-rainy-afternoon",
      "text": "It was a rainy afternoon when Tom found a small dog under the bridge...",
      "fragments": [
        {
          "id": "s1",
          "kind": "sentence",
          "text": "It was a rainy afternoon when Tom found a small dog under the bridge..."
        }
      ]
    },
    "continuation_prompts": [
      {
        "paragraph_no": 1,
        "opening_sentence": "Tom decided to take the dog home."
      },
      {
        "paragraph_no": 2,
        "opening_sentence": "The next morning, a surprising visitor came to Tom's house."
      }
    ],
    "answer_constraints": {
      "word_count": {
        "min": 130,
        "max": 170
      },
      "language": "english",
      "paragraph_count": 2
    }
  }
}
```

## 字段说明

### `question_item`

| 字段 | 类型 | 必需 | 说明 |
| --- | --- | --- | --- |
| `id` | string | 是 | 独立题目 ID |
| `type` | string | 是 | 固定为 `writing` |
| `content` | object | 是 | 当前题目纯内容 |

### `content`

| 字段 | 类型 | 必需 | 说明 |
| --- | --- | --- | --- |
| `instruction` | string | 是 | 当前写作题的作答说明 |
| `writing_task_type` | string | 是 | 写作任务类型，如 `practical_writing`、`continuation_writing` |
| `prompt` | object | 否 | 应用文、开放作文等任务提示 |
| `source_material` | object | 否 | 读后续写、概要写作等前置材料来源对象；标题写入 `source_material.title`，正文写入 `source_material.text` |
| `continuation_prompts` | array | 否 | 读后续写的段落开头语 |
| `answer_constraints` | object | 否 | 字数、语言、格式、段落数量等限制 |

## 容器挂载提示

本题型通常对应一个卷面写作任务。挂载到 `exam_paper` 时，`question_instance` 通常使用 `number` 表示卷面题号，并可使用 `label` 表示“应用文写作”“读后续写”等卷面标签。

## 题型内校验规则

- `type` 必须是 `writing`。
- `content.instruction` 必须是非空文本。
- `content.writing_task_type` 应是非空文本。
- `content.writing_task_type = practical_writing` 时，通常应提供 `content.prompt` 或足够完整的 `content.instruction`。
- `content.writing_task_type = continuation_writing` 时，应提供 `content.source_material` 和 `content.continuation_prompts`。
- `content.continuation_prompts[].paragraph_no` 不应重复。
- `content.answer_constraints.word_count.min` 和 `content.answer_constraints.word_count.max` 如同时存在，`min` 不应大于 `max`。
- `content` 不应包含 `options`、`option_bank` 或 `items`。
- 正确答案不写入 `question_item`；评分量表应放在独立 rubric 文件或答案结构中。
