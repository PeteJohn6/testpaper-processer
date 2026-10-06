# 试卷容器：exam_paper

本文档描述 container.type = exam_paper 的类型内容。通用字段、container 表与映射见 [container](../container.md)，独立题目模型见 [question](../question.md)。容器负责章节、题目引用顺序和小节计分；题目正文由独立 question 保存。

通用内容以 type、metadata、content 表达，数据库记录身份由存储或读取上下文提供。下文的 notices 与 sections 位于 container.content，试卷 metadata 位于 container 顶层；exam_paper 类型要求提供 metadata。

## 1. 结构

```text
container（type = exam_paper）
├── type
├── metadata
└── content
    ├── notices
    └── sections
        └── subsections
            ├── title
            ├── score
            └── questions[] → 数据库提供的 question_id
```

| 字段 | 类型 | 必需 | 说明 |
| --- | --- | --- | --- |
| `metadata` | object | 是 | 地区、年份、科目、考试名称、日期等元信息 |
| `content.notices` | string | 是 | 卷首说明、答题要求等；多段说明在字符串中换行 |
| `content.sections` | array | 是 | 非空的大题 / 部分数组 |

[通用容器案例](../../../examples/questions/container.json) 展示 container 内容，身份由外层上下文提供。[既有试卷类型案例](../../../examples/questions/container-type/exampaper.json) 展示 exam_paper 包装，导入映射见 [container](../container.md#json-与数据库映射)。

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
| `questions` | array of string | 是 | 非空的题目引用数组，每项使用存储上下文提供的 question_id |

数组顺序表示题目在小节中的排列顺序。重复引用时，每次出现都参与作答点数量和均分计分；当前结构不能为这些出现分别设置标签或分值。

`subsection` 不定义作答说明字段。小节标题之外的作答说明应写入对应 `question.content.instruction`。

## 4. 计分规则

`subsection.score` 支持以下形式：

- 均分：`per_item + total`。`per_item` 指每个作答点的分值，不是每个题目引用的分值。
- 非均分：`items + total`。每项包含 `question_id`、可选 `item_id` 和 `score`，使用稳定 ID 定位作答点。
- 仅总分：`total`。不推导逐作答点分值。

包含 `content.items[]` 的题目按数组长度计作答点；没有该数组的单选题、写作题等按一个作答点计。均分总分应等于 `per_item × 当前小节所有题目出现的作答点数量`。

非均分项必须引用当前小节中的题目。题目有 `content.items[]` 时必须提供存在的 `item_id`；没有该数组时省略 `item_id`。计分项应按题目引用及其作答点顺序完整列出，且分值之和等于 `total`。重复题目引用无法通过稳定 ID 区分各次出现，非均分计分不支持这种情况。

均分表达见 [试卷类型案例](../../../examples/questions/container-type/exampaper.json)。

该案例为满分 30 分的题型综合示例卷，题目导入上下文使用下列 ID。各题型文件只保存 content，导入时由上下文提供对应 type 和 question_id，不在容器中复制题目正文。

| question_id | 题型内容案例 | 作答点数 | 小节总分 |
| --- | --- | --- | --- |
| `q-reading-single-choice-21-23` | [source_based_single_choice](../../../examples/questions/question-type/source_based_single_choice.json) | 3 | 7.5 |
| `q-shared-option-gap-36-40` | [shared_option_gap_filling](../../../examples/questions/question-type/shared_option_gap_filling.json) | 5 | 10 |
| `q-blank-choice-41-45` | [blank_choice](../../../examples/questions/question-type/blank_choice.json) | 5 | 5 |
| `q-grammar-gap-56-60` | [grammar_gap](../../../examples/questions/question-type/grammar_gap.json) | 5 | 7.5 |

## 5. 关联对象

题型内容由 [题型索引](../question.md#题型索引)导航，复用组件见 [共享组件](../question-types/components.md)。exam_paper 不定义题型内容。

试卷不保存正确答案。答案、解析和评分细则与题目及作答点关联，不进入容器的章节组织内容。

学生学习对象见 [marking-annotation](../marking-annotation.md) 与 [note](../note.md)。试卷引用共享题目，读题时按 student 加载个人记录；不把个人疑问或笔记保存进 container.content。

## 6. 类型内容的存储映射

exam_paper 使用 container 表，不另建试卷表或章节表。container.type 固定为 exam_paper；metadata 保存试卷元信息；content 保存 notices、sections、小节计分与 question ID 数组。数组顺序与重复引用原样保存，题目正文从 question 表读取。

题目引用位于 JSON，写入层负责题目存在性和计分一致性；数据库不会自动对每个题目 ID 建立外键。通用表字段及 JSON 映射见 [container](../container.md#数据库表container)。

## 7. 既有形式化实现边界

- `schema/ir/containers/exam_paper.schema.json`：根对象、章节及题目 ID 数组。
- `schema/ir/containers/common.schema.json`：元信息和计分规则。
- `schema/ir/question/question.schema.json`：独立 `question` 与题型分发。
- `schema/ir/question/question-types/*.schema.json`：各题型的内容。

这些入口仍使用既有 exam_paper 包装，尚未全部迁移到通用 container 对象或本文的数据库映射，不能将其结果等同于新模型已实现。题目存在性、作答点数量和计分一致性仍是领域规则；缺少被引用正文时，不能声称已核对计分。

设计与实现发生冲突时，应调查关联规则和案例，再同步修改文档、examples、Schema 和测试。
