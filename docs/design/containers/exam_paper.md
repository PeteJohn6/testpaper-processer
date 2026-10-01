# Exam Paper Container IR

本文档描述 `exam_paper` 这一试卷容器的推荐结构。独立题目模型见 [question.md](../question.md)；`exam_paper` 只负责把题目组织成试卷层级，并赋予本次试卷中的题号、标签和计分规则。

JSON Schema 是字段级结构的权威来源；本文档、[question.md](../question.md) 以及题型文档只说明建模意图、命名边界和设计取舍。字段、必填性、枚举、`$ref` 与校验约束以 `schema/ir/` 和 `docs/generated/` 为准。

## 1. 核心原则

`exam_paper` 是一种容器形态，和 `quiz`、`testpaper` 一样属于题目的组织形式。题目本身由 `question_item` 表达，题目内容由 `question_item.content` 表达。

试卷容器只表达以下信息：

- `section` / `subsection`：试卷层级。
- `question_instance`：题目在当前试卷中的一次挂载。
- `number` / `numbers`：当前试卷上的卷面题号。
- `label`：当前试卷上的卷面标签。
- `score`：当前试卷上的计分规则。

`question_instance` 不直接拥有题型内容。它通过必需的 `question_id` 引用题库中的 `question_item.id`，并可选通过 `question_item` 内嵌题目实体。若存在 `question_item`，语义规则要求 `question_item.id == question_id`。

```text
subsection.questions = 小节下的 question_instance 数组
question_instance.question_id = 引用 question_item.id
question_instance.question_item = 可选内嵌 question_item
question_item.type = 题型枚举，决定 question_item.content 内部结构
```

这里的 `number` / `numbers` 表示卷面题号，不是题库 ID，也不是题型内部作答点 ID。

结构层只保留 `section` / `subsection` / `questions` / `question_instance`。阅读文章、共享选项、空格、子题等题型细节都收敛到对应 `question_item.content` 内部，不再额外暴露 `question_group`。

## 2. 主结构

```text
exam_paper
├── metadata
├── notices
└── sections
    └── subsections
        └── questions
            └── question_instance
                ├── question_id
                ├── question_item
                ├── number / numbers
                ├── label
                └── score
```

| 中文 | 名称 | 说明 |
| --- | --- | --- |
| 试卷容器 | `exam_paper` | 整份试卷 |
| 元信息 | `metadata` | 地区、年份、科目、考试名称、日期等 |
| 注意事项 | `notices` | 卷首说明、答题要求、考试时间等 |
| 大题 / 部分 | `section` | 如“第一部分 听力”“第二部分 阅读理解” |
| 小节 | `subsection` | 如“第一节”“第二节” |
| 题目挂载数组 | `questions` | 当前小节下的 `question_instance` 数组 |
| 题目挂载 | `question_instance` | 某个题目在当前试卷中的一次出现 |
| 独立题目 | `question_item` | 可复用题目实体，见 [question.md](../question.md) |

推荐主结构：

```json
{
  "exam_paper": {
    "metadata": {
      "subject": "english",
      "exam_name": "普通高等学校招生全国统一考试",
      "year": 2025
    },
    "notices": [
      "本试卷分选择题和非选择题两部分。"
    ],
    "sections": [
      {
        "title": "第二部分 阅读理解",
        "subsections": [
          {
            "title": "第一节",
            "score": {
              "per_item": 2.5,
              "total": 37.5
            },
            "questions": [
              {
                "question_item": {
                  "id": "q-reading-expedition-entomology",
                  "type": "source_based_single_choice",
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
                        "id": "q21",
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
                        "id": "q22",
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
                },
                "question_id": "q-reading-expedition-entomology",
                "label": "A",
                "numbers": [21, 22]
              }
            ]
          }
        ]
      }
    ]
  }
}
```

引用已有题目时，`questions[]` 中也可以只保存挂载信息：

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

## 3. 公共结构

### `section`

| 字段 | 类型 | 必需 | 说明 |
| --- | --- | --- | --- |
| `title` | string | 是 | 大题或部分标题 |
| `subsections` | array | 是 | 当前大题下的小节数组 |

`section` 只负责组织层级。分值规则推荐放在 `subsection.score` 中；如需展示大题总分，可由处理器从小节和题目挂载分值汇总得到。

### `subsection`

| 字段 | 类型 | 必需 | 说明 |
| --- | --- | --- | --- |
| `title` | string | 是 | 小节标题 |
| `score` | object | 否 | 当前小节的默认计分规则 |
| `questions` | array | 是 | 当前小节下的 `question_instance` 数组 |

`subsection` 不定义作答说明字段。小节标题之外的作答说明应写入对应 `question_item.content.instruction`，避免把同一小节内不同题型的说明混在结构层。

均分题型使用：

```json
{
  "per_item": 2.5,
  "total": 12.5
}
```

非均分题型使用：

```json
{
  "total": 5,
  "items": [
    {
      "number": 61,
      "score": 2
    },
    {
      "number": 62,
      "score": 3
    }
  ]
}
```

### `question_instance`

| 字段 | 类型 | 必需 | 说明 |
| --- | --- | --- | --- |
| `question_id` | string | 是 | 当前挂载引用的题目 ID，语义上等于 `question_item.id` |
| `question_item` | object | 否 | 内嵌题目实体；存在时 `question_item.id` 应等于 `question_id` |
| `number` | number | 条件必需 | 单题号题目挂载使用 |
| `numbers` | array | 条件必需 | 覆盖多个题号的题目挂载使用 |
| `label` | string | 否 | 卷面标签，如 `A`、`应用文写作`；没有独立标签时省略 |
| `score` | object | 否 | 当前挂载的计分规则；存在时覆盖或细化 `subsection.score` |

外部题库题目只保留 `question_id`；内嵌题目时同时提供 `question_id` 和 `question_item`。`number` 与 `numbers` 应二选一。`label` 只用于卷面上确有独立标签的题目挂载；小节标题已经由 `subsection.title` 表达时，不要重复写入 `label`。

`question_instance` 不直接包含 `type` 或 `content`；这些字段属于 `question_item`。

## 4. 题型与题目内容

`exam_paper` 不维护题型内容结构。`type` 如何导航到题型内容结构，由 [question.md](../question.md#5-题型索引) 统一说明。

题型内容文档由 [question.md#5-题型索引](../question.md#5-题型索引) 统一导航。复用组件见 [question/components.md](../question/components.md)。

## 5. 全局编号规则

- 每个 `exam_paper` 中的 `question_instance` 应使用 `number` 或 `numbers` 表示自己覆盖的卷面题号。
- `number` 用于只覆盖一个卷面题号的题目挂载；`numbers` 用于覆盖多个卷面题号的题目挂载。
- 同一 `subsection.questions[]` 内，各题目挂载覆盖的题号不应互相冲突。
- 当 `question_item.content` 内存在有序 `items[]` 时，`question_instance.numbers` 按顺序绑定这些作答点。
- 多作答点题型中的 `content.items[].id` 是作答点稳定标识；显示题号仍由 `question_instance.numbers` 提供。
- 空格类题型使用材料占位符 `{{blank:<item_id>}}`，其中 `<item_id>` 必须匹配 `content.items[].id`。
- `number` / `numbers` 只表达卷面编号，不承载排序以外的稳定身份语义。

## 6. 答案与解析

试卷容器不保存正确答案。答案、解析、评分细则应进入独立的 `answer_explanation` companion 文件，并通过 `target.question_id` 与可选 `target.item_id` 定位。多作答点题目的单题答案应使用 `question_id + item_id` 定位。

语言材料解析进入独立的 `language_analysis` companion 文件，并通过 `target.source_id + target.fragment_id` 绑定 `source_material` 中的文本来源与片段；它不绑定题型或题目作答点。

## 7. JSON Schema 实现说明

`schema/ir/containers/exam_paper.schema.json` 是当前 `exam_paper` 容器 schema 入口实现；`schema/ir/question/question.schema.json` 是当前 `question_item` schema 入口实现。

当前 schema 已经把 `question_item` 与容器中的 `question_instance` 分离。设计文档若与 schema 发生字段级冲突，应先以 schema 为准；如果确认 schema 需要调整，再同步更新 fixtures、examples、generated docs 和测试。

Schema 当前按以下边界组织：

- `schema/ir/question/question.schema.json`：`question_item`、`question_content` 分发和题型索引。
- `schema/ir/containers/exam_paper.schema.json`：根对象、`exam_paper` / `section` / `subsection` / `question_instance` 结构。
- `schema/ir/question/common.schema.json`：题目内容使用的基础类型和作答限制。
- `schema/ir/containers/common.schema.json`：容器使用的基础类型、计分规则和卷面编号。
- `schema/ir/question/components.schema.json`：跨题型复用组件。
- `schema/ir/question/question-types/*.schema.json`：每个支持的 `question_item.type` 对应一个 schema 文件。

以下规则适合保留给语义校验器处理：

- `question_instance.numbers` 数量应与对应题型内容的作答点数量匹配。
- `question_item.id` 应等于同一挂载中的 `question_instance.question_id`。
- `source_material.text` 中的空格标记必须与 `content.items[].id` 匹配。
- 同一选项集合内的 `label` 不应重复。
- `allowed_option_labels` 必须是 `option_bank[].label` 的子集。
- 写作字数限制同时存在 `min` 和 `max` 时，`min` 应小于或等于 `max`。
