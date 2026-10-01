# Question IR

本文档定义可独立保存、复用和挂载到不同容器中的题目模型。`exam_paper`、`quiz`、`testpaper` 等结构只是题目的组织形式；它们不拥有题型内容定义。

题目模型分为三层：

```text
question_item
├── id
├── type
├── metadata
└── content

container
└── question_instance
    ├── question_id
    ├── question_item
    ├── number / numbers
    ├── label
    └── score
```

## 1. 命名边界

| 名称 | 位置 | 说明 |
| --- | --- | --- |
| `question_item` | 题库或作者侧 | 可复用的独立题目实体 |
| `question_content` | `question_item.content` | 作答所需的纯内容，由题型文档定义内部字段 |
| `question_instance` | 容器内部 | 某个题目在试卷、练习或测验中的一次挂载 |

`question_item` 与题型内部的 `content.items[]` 不是同一层概念。`question_item` 是完整题目实体；`content.items[]` 是某些题型内容中的作答点、空格或子问题。

## 2. `question_item`

`question_item` 表示题库级或作者侧可复用题目。它不表达卷面位置、卷面题号、分值或容器层级。

| 字段 | 类型 | 必需 | 说明 |
| --- | --- | --- | --- |
| `id` | string | 是 | 题目实体的稳定标识 |
| `type` | string | 是 | 题型枚举，决定 `content` 内部结构 |
| `metadata` | object | 否 | 题库领域元信息 |
| `content` | object | 是 | 题目纯内容 |

`metadata` 只收录领域级题库信息，例如 `tags`、`source`、`difficulty`、`topic`、`skill`。不要把数据库实现细节写入 `metadata`，例如自增主键、表名、权限、索引字段、导入流水线状态或临时处理状态。

示例：

```json
{
  "id": "q-reading-expedition-entomology",
  "type": "source_based_single_choice",
  "metadata": {
    "tags": ["reading", "advertisement"],
    "difficulty": "medium",
    "source": "sample"
  },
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
          }
        ]
      }
    ]
  }
}
```

## 3. `question_content`

`question_content` 是题目作答所需内容的唯一载体，包含作答说明、材料、题干、选项、空格、作答点、写作任务和作答限制。

`question_content` 不包含以下信息：

- `id` 或题库元数据。
- 卷面题号、卷面标签、分值。
- `section` / `subsection` / `question_instance` 等容器层级。
- 数据库表名、权限、索引、导入状态等实现细节。

题型文档只定义 `content` 内部字段。带多个作答点的题型必须为 `content.items[].id` 提供稳定标识；空格类题型用同一个 `id` 连接材料中的 `{{blank:<item_id>}}` 占位符和作答点。该 `id` 只在当前 `question_content` 内有效，不是题目 ID，也不是卷面题号。

带材料题型的 `source_material` 使用对象表达文本来源。标题写入 `source_material.title`；可被语言解析引用的文本片段写入 `source_material.fragments[]`。

## 4. `question_instance`

`question_instance` 表示容器中对题目的挂载。它可以引用题库题目，也可以内嵌一个 `question_item`。

| 字段 | 类型 | 必需 | 说明 |
| --- | --- | --- | --- |
| `question_id` | string | 是 | 当前挂载引用的题目 ID，语义上等于 `question_item.id` |
| `question_item` | object | 否 | 内嵌题目实体；存在时 `question_item.id` 应等于 `question_id` |
| `number` | number | 条件必需 | 单个卷面题号 |
| `numbers` | array | 条件必需 | 多个卷面题号 |
| `label` | string | 否 | 卷面标签，如 `A`、`应用文写作` |
| `score` | object | 否 | 本次挂载的计分规则或分值覆盖 |

`question_id` 是题库级 `question_item.id` 在容器中的显式引用，不是卷面题号，也不是一次挂载 ID。外部题库题目只保留 `question_id`；内嵌题目时同时提供 `question_id` 和 `question_item`。`number` 与 `numbers` 的具体要求由容器决定；在 `exam_paper` 中，每个 `question_instance` 应使用其中之一表达卷面题号。

引用题目示例：

```json
{
  "question_id": "q-reading-expedition-entomology",
  "label": "A",
  "numbers": [21, 22],
  "score": {
    "per_item": 2.5,
    "total": 5
  }
}
```

内嵌题目示例：

```json
{
  "question_id": "q-writing-email-invitation",
  "question_item": {
    "id": "q-writing-email-invitation",
    "type": "writing",
    "content": {
      "instruction": "假定你是李华，请给外教 Chris 写一封邮件。",
      "writing_task_type": "practical_writing",
      "prompt": {
        "role": "李华",
        "audience": "外教 Chris",
        "task": "邀请他担任英语戏剧节评委"
      }
    }
  },
  "number": 66,
  "label": "应用文写作",
  "score": {
    "total": 15
  }
}
```

## 5. 题型索引

当前推荐先支持 7 个题型：

```json
[
  "single_choice",
  "source_based_single_choice",
  "blank_choice",
  "shared_option_gap_filling",
  "grammar_gap",
  "short_answer",
  "writing"
]
```

| 中文题型 | `type` | `content` 文档 |
| --- | --- | --- |
| 普通单选题 | `single_choice` | [question/question-types/single_choice.md](question/question-types/single_choice.md) |
| 基于材料/情境的单选题组 | `source_based_single_choice` | [question/question-types/source_based_single_choice.md](question/question-types/source_based_single_choice.md) |
| 完形填空 | `blank_choice` | [question/question-types/blank_choice.md](question/question-types/blank_choice.md) |
| 七选五 / 共享选项补全 | `shared_option_gap_filling` | [question/question-types/shared_option_gap_filling.md](question/question-types/shared_option_gap_filling.md) |
| 语法填空 | `grammar_gap` | [question/question-types/grammar_gap.md](question/question-types/grammar_gap.md) |
| 简答题 | `short_answer` | [question/question-types/short_answer.md](question/question-types/short_answer.md) |
| 写作题 | `writing` | [question/question-types/writing.md](question/question-types/writing.md) |

复用组件见 [question/components.md](question/components.md)。

## 6. 答案与解析

`question_item` 不保存正确答案。答案、解析、评分细则进入独立的 `answer_explanation` companion 文件，并通过 `target.question_id` 与可选 `target.item_id` 定位。多作答点题目的单题答案应使用 `question_id + item_id` 定位。

语言材料解析进入独立的 `language_analysis` companion 文件，并通过 `target.source_id + target.fragment_id` 绑定 `source_material` 中的文本来源与片段；它不绑定 `question_id`、`question_type` 或 `item_id`。
