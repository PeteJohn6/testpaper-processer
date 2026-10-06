# Question 模块架构

## 范围与文档职责

本模块的领域设计分为四部分：`question | container | marking & annotation | note`。`docs/questions/` 说明职责、字段、关系和规则；`examples/questions/` 用具体 JSON 展示设计。每份同名对象文档分别说明领域设计、数据库表和字段映射，避免把展示形式当成存储结构。

本文提供模型关系与四张表的概览。student 身份由模块外部提供，本模块使用 `student_id` 关联学生，不在这里设计 student 表。

## 领域模型与关系

| 模型 | 职责 | 归属 | 详细文档 |
| --- | --- | --- | --- |
| question | 可复用题目、题型正文与作答点 | 共享题库内容 | [question](question.md) |
| container | 组织 question 的章节、顺序及类型特有信息 | 共享组织内容 | [container](container.md) |
| marking & annotation | marking 记录疑问；annotation 将已识别的学习点对应到原文 | 同时关联 student 与 question | [marking-annotation](marking-annotation.md) |
| note | 可脱离原文保存的学习笔记，逐步整理表达及其义项 | 关联 student | [note](note.md) |

container 通过有序题目 ID 引用共享 question 正文。一道 question 可以出现在多个 container 中，同一 container 也可以按其类型规则多次引用同一道题。

question 上可以有多条 marking 和 annotation。它们归属于具体 student，保存在该学生的学习记录中；不同 student 在同一道题上的疑问、批注和关联笔记可以不同。读取某学生的题目学习内容，需要同时指定 `student_id` 与 `question_id`。

annotation 引用同一 student 的 note，并选择其中一个具体义项用于原文展示。一份 note 可以被多处 annotation 引用，也可以独立保存和展示。

义项是 note 的内部内容，保存在 `senses[]` 数组中，每项通过稳定的 `id` 标识。annotation 使用 `note_ref = note_id.sense_id`，在当前学生范围内定位笔记及所选义项。内部身份、投影与引用维护规则见 [note](note.md#义项身份与投影)。

一个 marking 对象表示一处疑问，一个 annotation 对象表示一个学习点，两类对象分别创建和维护。一名学生在一道题上的学习内容保存为一个包含 marking 数组和 annotation 数组的 JSON 对象。一个整句疑问可以涉及多个独立学习点，每个学习点由一个 annotation 对象表达。

类型内容见 [题型索引](question.md#题型索引)、[共享组件](question-types/components.md) 与 [exam_paper](containers-types.md/exam_paper.md)。原文匹配规则集中在 [marking-annotation](marking-annotation.md#原文定位)。

## 四张数据库表

| 表 | 一行表示什么 | 主键 | 主要关系 |
| --- | --- | --- | --- |
| question | 一道独立题目 | `id` | 被 container 和学生学习记录引用 |
| container | 一个组织题目的容器 | `id` | 类型内容中的 question ID 引用 |
| marking_annotation | 一名学生在一道题上的完整学习内容，包含 marking 与 annotation 两个数组 | `(student_id, question_id)` | 外部 student 与共享 question |
| note | 一名学生的一份笔记 | `(student_id, id)` | student 归属；供 annotation 引用 |

marking_annotation.content JSON 列保存包含 marking 数组和 annotation 数组的完整对象，整行由 student_id 与 question_id 确定。数组条目保存领域对象的字段，annotation.note_ref 由领域逻辑在当前学生范围内解析。题型内容、容器章节和笔记义项同样使用 JSON 列。

表字段采用通用 `TEXT`、`JSON`、`TIMESTAMP` 类型表达逻辑设计，具体数据库可采用对应原生类型。时间字段作为存储元数据，由数据库或写入服务维护。四张表的完整字段与约束分别放在同名对象文档中，定义本模块的存储契约。

question、container 与 note 的记录身份由存储或读取上下文提供，内容 JSON 保存各自的领域字段。

两个学生可以使用相同的笔记局部 ID，实际笔记身份由 student_id + id 确定；note_ref 在当前学生范围内解析。marking 和 annotation 的归属由所在记录的 student_id 与 question_id 提供。

## 目录与修改边界

- `docs/questions/`：四份对象文档及 architecture；题型细节在 `question-types/`，容器类型细节在 `containers-types.md/`。
- `examples/questions/`：对象及组合案例；题型内容案例在 `question-type/`，容器类型案例在 `container-type/`。案例只保存领域数据，不加入测试注册信息。
- `schema/ir/`、`tools/`、`tests/`：现有形式化实现与检查。它们尚未全部迁移到本文的学生归属、文本匹配及四表设计，不能据此声称新契约已实现。

修改时先确定领域含义与案例，再同步同名文档的字段、存储映射和约束。发现例子、文档或实现冲突，应明确是设计变化、案例遗漏还是实现尚未迁移，避免用旧检查反向决定领域对象的边界。
