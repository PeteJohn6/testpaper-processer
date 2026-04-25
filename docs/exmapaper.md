# Exam Paper IR

本文档描述试卷中间表示（IR）的推荐结构，是 Exam Paper IR 的唯一总入口。当前阶段以本文档和其链接的题型文档为准；已有 schema 只作为历史实现参考，不作为本设计的约束来源。后续如需实现 JSON Schema，应从本文档反向落地。

## 1. 核心原则

`question.content` 是可脱离试卷、可独立保存和复用的题目完整内容载体，包含作答说明、材料、题干、选项、空格、作答点、写作任务和作答限制。

试卷结构、计分、卷面标签、展示层级等排版或组织问题统一由公共结构表达：

- `section` / `subsection` 表达试卷层级和分值规则。
- `question` 公共外壳表达题型、题号、卷面标签和题型内容入口。
- `content` 表达题目自包含内容；各题型文档只定义 `content` 内部字段，不再定义排版字段。

```text
subsection.questions = 小节下的题目单元数组
question = questions[] 中的一个独立答题单元
question.type = 题型枚举，决定 question.content 内部结构
```

`question` 是试卷结构中的题目挂载单元，承载卷面题号、标签、题型和内容入口。`content` 是题目内容单元，不依赖 `section` / `subsection` / `question` 外壳即可表达作答所需信息。

这里的 `number` / `numbers` 表示卷面题号，不是内部稳定 ID。当前源 IR 不保存题目单元、作答点、空格的显式稳定 ID；处理器如需内部引用，可根据树路径派生，例如 `sections[1].subsections[0].questions[0]`。

结构层只保留 `section` / `subsection` / `questions` / `question`。阅读文章、共享选项、空格、子题等题型细节都收敛到对应 `question.content` 内部，不再额外暴露 `question_group`。

## 2. 主结构

```ascii
exam_paper
├── metadata
├── notices
└── sections
    └── subsections
        └── questions
            └── question
                └── content
```

| 中文 | 名称 | 说明 |
| --- | --- | --- |
| 试卷 | `exam_paper` | 整份试卷 |
| 元信息 | `metadata` | 地区、年份、科目、考试名称、日期等 |
| 注意事项 | `notices` | 卷首说明、答题要求、考试时间等 |
| 大题 / 部分 | `section` | 如“第一部分 听力”“第二部分 阅读理解” |
| 小节 | `subsection` | 如“第一节”“第二节” |
| 题目单元数组 | `questions` | 当前小节下的独立答题单元数组 |
| 题目单元 | `question` | `questions[]` 中的一道题或一组共享材料的题目单元 |
| 题型内容 | `content` | 由 `question.type` 决定的题目自包含内容结构 |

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
                "type": "reading_single_choice",
                "label": "A",
                "numbers": [21, 22, 23],
                "content": {
                  "instruction": "阅读下面短文，从每题所给的A、B、C和D四个选项中选出最佳选项。",
                  "source_material": "Expedition Entomology is a programme designed for students...",
                  "items": [
                    {
                      "number": 21,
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
                    }
                  ]
                }
              }
            ]
          }
        ]
      }
    ]
  }
}
```

## 3. 公共结构

### `section`

| 字段 | 类型 | 必需 | 说明 |
| --- | --- | --- | --- |
| `title` | string | 是 | 大题或部分标题 |
| `subsections` | array | 是 | 当前大题下的小节数组 |

`section` 只负责组织层级。分值规则推荐放在 `subsection.score` 中；如需展示大题总分，可由处理器从小节分值汇总得到。

### `subsection`

| 字段 | 类型 | 必需 | 说明 |
| --- | --- | --- | --- |
| `title` | string | 是 | 小节标题 |
| `score` | object | 否 | 当前小节的计分规则 |
| `questions` | array | 是 | 当前小节下的题目单元数组 |

`subsection` 不定义作答说明字段。小节标题之外的作答说明应写入对应 `question.content.instruction`，避免把同一小节内不同题型的说明混在结构层。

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

### `question`

| 字段 | 类型 | 必需 | 说明 |
| --- | --- | --- | --- |
| `type` | string | 是 | 题型枚举，决定 `content` 内部结构 |
| `number` | number | 条件必需 | 单题号题目单元使用 |
| `numbers` | array | 条件必需 | 覆盖多个题号的题目单元使用 |
| `label` | string | 否 | 卷面标签，如 `A`、`应用文写作`；没有独立标签时省略 |
| `content` | object | 是 | 题目自包含内容 |

`number` 与 `numbers` 应二选一。`label` 是非必要字段，只用于卷面上确有独立标签的题目单元；小节标题已经由 `subsection.title` 表达时，不要重复写入 `label`。

## 4. 题型索引

当前推荐先支持 7 个题型：

```json
[
  "single_choice",
  "reading_single_choice",
  "blank_choice",
  "shared_option_gap_filling",
  "grammar_gap",
  "short_answer",
  "writing"
]
```

| 中文题型 | `type` | 文档 |
| --- | --- | --- |
| 普通单选题 | `single_choice` | [exmapaper/question-types/single_choice.md](exmapaper/question-types/single_choice.md) |
| 阅读理解单选题 | `reading_single_choice` | [exmapaper/question-types/reading_single_choice.md](exmapaper/question-types/reading_single_choice.md) |
| 完形填空 | `blank_choice` | [exmapaper/question-types/blank_choice.md](exmapaper/question-types/blank_choice.md) |
| 七选五 / 共享选项补全 | `shared_option_gap_filling` | [exmapaper/question-types/shared_option_gap_filling.md](exmapaper/question-types/shared_option_gap_filling.md) |
| 语法填空 | `grammar_gap` | [exmapaper/question-types/grammar_gap.md](exmapaper/question-types/grammar_gap.md) |
| 简答题 | `short_answer` | [exmapaper/question-types/short_answer.md](exmapaper/question-types/short_answer.md) |
| 写作题 | `writing` | [exmapaper/question-types/writing.md](exmapaper/question-types/writing.md) |

复用组件只放在 [exmapaper/components.md](exmapaper/components.md)。当前仅定义“从若干选项中选出一个”的选项集合；共享选项池、材料、作答约束暂不抽象成公共组件。

## 5. 全局编号规则

- 每个 `question` 应使用 `number` 或 `numbers` 表示自己覆盖的卷面题号。
- `number` 用于只覆盖一个卷面题号的题目单元；`numbers` 用于覆盖多个卷面题号的题目单元。
- 同一 `subsection.questions[]` 内，各题目单元覆盖的题号不应互相冲突。
- 同一个 `question` 内的题型内部作答点、空格或段落开头语如果绑定卷面题号，应全部落在当前 `number` / `numbers` 范围中。
- 带空格的题型应使用同一个卷面题号绑定文本占位符和对应作答点，例如 `{{blank:37}}` 和作答点 `number = 37`。
- `number` / `numbers` 只表达卷面编号，不承载排序以外的稳定身份语义。

## 6. 答案与解析

试卷 IR 不保存正确答案。答案、解析、评分细则应进入独立的 `answer_key`、`answer_analysis` 或 rubric 文件。

## 7. JSON Schema 实现说明

`schema/IR/exampaper/exampaper.schema.json` 是本文档和各题型文档的 JSON Schema 入口实现。

Schema 文件按以下边界组织：

- `exampaper.schema.json`：根对象、`exam_paper` / `section` / `subsection` 结构，以及题型分发。
- `common.schema.json`：共享基础类型、计分规则、题目外壳和作答限制。
- `components.schema.json`：跨题型复用组件。
- `question-types/*.schema.json`：每个支持的 `question.type` 对应一个 schema 文件。

Schema 当前校验：

- 公共 `exam_paper` / `section` / `subsection` / `question` 结构。
- 当前 7 个题型。
- 各题型必需字段和不应出现的字段。
- 非空文本、正整数题号、正分值和空格标记等基础约束。

以下规则保留给语义校验器处理，不依赖纯 JSON Schema 表达：

- `content.items[].number` 必须落在父级 `question.number` 或 `question.numbers` 范围内。
- `source_material` 中的空格标记必须与 `content.items[].number` 匹配。
- 同一选项集合内的 `label` 不应重复。
- `allowed_option_labels` 必须是 `option_bank[].label` 的子集。
- 写作字数限制同时存在 `min` 和 `max` 时，`min` 应小于或等于 `max`。
