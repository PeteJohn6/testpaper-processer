# Exam Paper Container IR

本文档描述 `exam_paper` 试卷容器。独立题目模型见 [question.md](../question.md)。容器负责章节、题目引用顺序和小节计分；题目正文由独立的 `question` 保存。

本文档与关联 examples 共同定义容器设计；

## 1. 结构

```text
exam_paper
├── metadata
├── notices
└── sections
    └── subsections
        ├── title
        ├── score
        └── questions[] → question.id
```

| 字段 | 类型 | 必需 | 说明 |
| --- | --- | --- | --- |
| `metadata` | object | 是 | 地区、年份、科目、考试名称、日期等元信息 |
| `notices` | string | 是 | 卷首说明、答题要求等；多段说明在字符串中换行 |
| `sections` | array | 是 | 非空的大题 / 部分数组 |

[设计案例 `containers.exam_paper-1`](../../../examples/questions/containers/exam_paper-1.json)引用一个包含两个作答点的阅读题组，每个作答点 2.5 分，总计 5 分。

## 3. 章节与题目引用

### `section`

| 字段 | 类型 | 必需 | 说明 |
| --- | --- | --- | --- |
| `title` | string | 是 | 大题或部分标题 |
| `subsections` | array | 是 | 非空的小节数组 |

`section` 只负责组织层级。大题总分可由小节分值汇总得到。

### `subsection`

| 字段 | 类型 | 必需 | 说明 |
| --- | --- | --- | --- |
| `title` | string | 是 | 小节标题 |
| `score` | object | 否 | 当前小节的计分规则 |
| `questions` | array of string | 是 | 非空的题目 ID 数组，每项引用 `question.id` |

数组顺序表示题目在小节中的排列顺序。重复引用时，每次出现都参与作答点数量和均分计分；当前结构不能为这些出现分别设置标签或分值。

`subsection` 不定义作答说明字段。小节标题之外的作答说明应写入对应 `question.content.instruction`。

## 4. 计分规则

`subsection.score` 支持以下形式：

- 均分：`per_item + total`。`per_item` 指每个作答点的分值，不是每个题目引用的分值。
- 非均分：`items + total`。每项包含 `question_id`、可选 `item_id` 和 `score`，使用稳定 ID 定位作答点。
- 仅总分：`total`。不推导逐作答点分值。

包含 `content.items[]` 的题目按数组长度计作答点；没有该数组的单选题、写作题等按一个作答点计。均分总分应等于 `per_item × 当前小节所有题目出现的作答点数量`。

非均分项必须引用当前小节中的题目。题目有 `content.items[]` 时必须提供存在的 `item_id`；没有该数组时省略 `item_id`。计分项应按题目引用及其作答点顺序完整列出，且分值之和等于 `total`。重复题目引用无法通过稳定 ID 区分各次出现，非均分计分不支持这种情况。

均分案例见 [components.exam_paper-3](../../../examples/questions/components/exam_paper-3.json)；非均分案例见 [components.exam_paper-4](../../../examples/questions/components/exam_paper-4.json)。

## 5. 题型、答案与语言分析

题型内容由 [题目模型的题型索引](../question.md#5-题型索引)导航，复用组件见 [共享组件](../question/components.md)。`exam_paper` 不定义题型内容。

试卷不保存正确答案。答案、解析和评分细则进入独立的 `answer_explanation` companion 文件，通过 `target.question_id` 与可选 `target.item_id` 定位。

题目级语言分析按同一个题目 ID 加载，通过文本路径和 token 区间定位正文。旧 fragment 方案及新方案的结构检查缺口见 [语言分析](../question/language_analysis.md)。

## 6. JSON Schema 与语义检查

- `schema/ir/containers/exam_paper.schema.json`：根对象、章节及题目 ID 数组。
- `schema/ir/containers/common.schema.json`：元信息和计分规则。
- `schema/ir/question/question.schema.json`：独立 `question` 与题型分发。
- `schema/ir/question/question-types/*.schema.json`：各题型的内容。

Schema 拒绝题目引用位置的对象、内嵌题目和空 ID。语义检查负责引用的题目存在、均分总分与作答点数量一致，以及非均分计分目标和总分正确。缺少被引用正文时，不能声称已核对计分。

设计与实现发生冲突时，应调查关联规则和案例，再同步修改文档、examples、Schema 和测试。
