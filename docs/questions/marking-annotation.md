# 疑问标记与学习批注：marking & annotation

## 领域职责与归属

marking 记录“这里不懂”，annotation 记录“这个原文表达对应这个学习点”。两者都属于一名 student 在一道 [question](question.md) 上的学习内容，在题目正文之外保存。不同学生在同一道题上的记录和关联 [note](note.md) 可以不同。

一个 marking 对象表示一处疑问，一个 annotation 对象表示一个已识别的学习点。两类对象分别创建和维护。

单个领域对象见 [marking 示例](../../examples/questions/markings.json)、[annotation 示例](../../examples/questions/annotations.json)。[存储内容示例](../../examples/questions/marking-annotation.json) 展示一名学生在一道题上的完整学习内容：一个包含 marking 数组和 annotation 数组的 JSON 对象。学生与题目身份由存储或读取上下文提供。

```text
学习内容
├── marking[] → 疑问对象数组
└── annotation[] → 学习批注对象数组
```

一个整句疑问可以涉及多个学习点，每个学习点由一个 annotation 对象表达。例如组合案例中，关于放弃计划的整句疑问与 give up、after doing 两个学习点各自保存。疑问范围由 context 和 selection 描述，学习点位置由 context 和 match 描述。展示时按实际原文匹配位置排列。

## marking 字段

| JSON 字段 | 类型 | 必需 | 含义 |
| --- | --- | --- | --- |
| path | string | 是 | 以 question.content 为根的文本字段路径 |
| context | string | 是 | 原文背景，通常是一句，也可为连续多句 |
| selection | array of string | 否 | 用户觉得不懂的原文片段，存在时非空 |
| question | string | 否 | 用户的疑问描述，存在时非空 |

selection 可以覆盖词汇、搭配、语法结构或更大范围。用户尚未确定疑问位置时，以 context 保存背景。疑问描述 question 是文本字段，所属题目身份由上下文中的 question_id 提供。

## annotation 字段

| JSON 字段 | 类型 | 必需 | 含义 |
| --- | --- | --- | --- |
| path | string | 是 | 以 question.content 为根的文本字段路径 |
| context | string | 是 | 当前学习点的原文背景 |
| match | array of string | 是 | 定位该学习点的原文片段，非空 |
| note_ref | string | 是 | 一个具体义项的路径引用，格式为 note_id.sense_id |
| explanation | string | 否 | 此义项在当前语境中的解释，存在时非空 |

一条 annotation 选择一个具体义项，全部 match 片段共同表达该学习点。give up 可以匹配 gave 与 up 两段，它们共同属于一个 annotation。不同学习点保存为 annotation 数组中的独立对象。

note_ref 在当前 student 的笔记范围内解析，先找到 note_id 对应的笔记，再匹配 senses 中的 id。该路径表达当前批注选择的具体义项，由领域逻辑解析和维护。

通用释义、用法、例句位于 note.senses；“这里表示交通拥堵威胁行程安排”等语境解释位于 annotation.explanation。批注展示读取 annotation 及其引用的笔记义项。

## 原文定位

path 以题目的 content 为根。例如 source_material.text 对应 question.content.source_material.text；items[0].stem 表示首个作答点题干，items[0].options[1].content 表示其第二个选项。对象字段用点分隔，数组下标从零开始；字段名不含点或方括号。路径最终必须指向字符串。

先在该字符串中精确匹配 context，再在 context 中精确匹配 selection 或 match。精确匹配保留大小写、空白、标点和屈折形式。context 与各片段均须非空且唯一匹配；片段按原文顺序排列，彼此分离，相邻片段合并。

selection 是疑问选区，match 是已识别学习点的位置，两者可以不同。模糊疑问可以仅提供 context；annotation 提供明确的 match。位置以原文为准，例如原文 poses a serious threat 对应笔记中的规范表达 pose a threat。

展示时根据匹配结果计算高亮位置。匹配缺失、存在多个匹配或 path 失效时需要重新核对。context 是原文快照，题目正文变化后需要验证定位的有效性。

## 存储 JSON

| JSON 字段 | 类型 | 必需 | 含义 |
| --- | --- | --- | --- |
| marking | array of marking | 是 | 当前学生在当前题目上的疑问对象数组；无条目时为 [] |
| annotation | array of annotation | 是 | 当前学生在当前题目上的学习批注对象数组；无条目时为 [] |

单个领域示例可作为相应数组的一项；组合案例展示完整存储对象。导入或读取这份内容时，调用上下文提供 student_id 与 question_id。

## 数据库表：marking_annotation

一行保存一名 student 在一道 question 上的完整学习内容，content JSON 的结构见上节及组合案例。

| 数据库字段 | 类型 | 可空 | 说明 |
| --- | --- | --- | --- |
| student_id | TEXT | 否 | 所属 student，主键组成部分 |
| question_id | TEXT | 否 | 外键指向 question.id，主键组成部分 |
| content | JSON | 否 | 包含 marking 数组和 annotation 数组的完整对象 |
| created_at | TIMESTAMP | 否 | 创建时间，存储层维护 |
| updated_at | TIMESTAMP | 否 | 最近修改时间，存储层维护 |

主键为 (student_id, question_id)，同一学生与题目最多一行。student_id 关联模块外部学生身份；question_id 使用外键关联共享题目。按题目查询所有学习记录时可增加 question_id 索引。

数据库约束负责所属关系、非空及 content 的对象和数组形状；领域逻辑负责数组条目的字段合法性、文本匹配及 note_ref 的有效性。note_ref 必须指向当前学生的现存笔记义项，其引用有效性由领域逻辑维护。

## 领域 JSON 与数据库映射

| 领域位置 | 数据库位置 | 映射规则 |
| --- | --- | --- |
| 所属上下文 student_id | student_id | 提供当前学生归属 |
| 所属上下文 question_id | question_id | 提供原文所属题目 |
| 完整存储对象 | content | 原样保存包含两个数组的对象 |
| marking 数组 | content.marking | 完整保留疑问对象及数组顺序 |
| annotation 数组 | content.annotation | 完整保留批注对象及数组顺序 |
| annotation 数组条目的 note_ref | content.annotation 相应条目的 note_ref | 原样保存义项路径 |
| 存储元数据 | created_at、updated_at | 由存储层维护 |

读取时按 student_id 与 question_id 定位记录，从 content 恢复完整存储对象。记录身份随外层上下文提供，数组条目保存各自的领域内容。

## 修改、读取与依赖

添加、修改或删除某个标记或批注时，更新 content 中相应数组的条目。采用数据库 JSON 路径更新，或在事务中锁定整行后修改。按数组位置编辑时，需要在当前记录版本中确认目标条目；并发写入通过事务锁或版本校验协调，保证其他编辑得到保留。

marking 和 annotation 各自维护生命周期。删除疑问条目后，已有学习批注继续保存；删除批注后，疑问条目继续保存。明确要求同时删除相关内容时，在同一事务中更新两个数组。

修改或删除 note 义项时，领域逻辑检查当前学生各份 content.annotation 数组中的 note_ref。有效性检查、义项变更与引用修改使用一致的事务协调。

question.full 按 student_id 与 question_id 读取共享题目和这一行个人内容，再加载所需笔记义项，组装为完整读取视图。删题前处理对应学生学习行；note 的内容删除由领域逻辑处理相关义项引用。
