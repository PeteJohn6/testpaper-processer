# Question 模块架构

## 范围

本模块的领域设计分为四部分：`question | container | marking & annotation | note`。本文定义模型职责、关系与存储设计；各对象的详细字段、约束和数据库映射由同名对象文档定义。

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

## 校验职责

领域对象的校验包括结构约束、对象内部规则和对象间关联规则。

结构约束定义字段、类型、必需项和引用格式。对象内部规则包括作答点、选项标签和义项 ID 的唯一性，空格与作答点的对应，片段在 context 内的匹配与排列，以及分值汇总。

对象间关联规则包括容器题目引用的有效性、基于题目正文的作答点计分、原文定位，以及当前学生范围内的笔记义项引用。关联规则由持有相关对象的应用逻辑维护。数据库读写、并发事务、删除依赖和完整读取视图遵循各对象文档定义的存储契约。
