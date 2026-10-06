# 学习笔记：note

## 领域设计与学生归属

note 是一名 student 的独立学习笔记，保存一个表达及已整理的具体义项。它可以脱离题目保存和展示，不需要原文定位。不同 student 的笔记内容、义项数量及解释可以不同；同一表达不能在所有学生间自动合并。

annotation 将原文表达对应到当前学生 note 的一个义项，关系见 [marking-annotation](marking-annotation.md)。note 不保存 question_id、path、context 或 match。原文语境解释属于 annotation，通用释义及例句属于 note。

```text
note
├── type
├── text
└── senses[]
    ├── id
    ├── meaning
    ├── definition（可选）
    ├── usage（可选）
    └── example（可选）
```

| JSON 字段 | 类型 | 必需 | 含义 |
| --- | --- | --- | --- |
| type | string | 是 | 学习对象类型；现有案例使用 phrase、collocation，词汇可使用 vocabulary |
| text | string | 是 | 表达的规范形式，不要求与原文的屈折形式或插入词一致 |
| senses | array of object | 是 | 非空的已整理义项或用法，不要求一次记录全部知识 |
| senses[].id | string | 是 | 当前 note 内唯一、稳定的义项标识 |
| senses[].meaning | string | 是 | 该学习点的中文释义 |
| senses[].definition | string | 否 | 该义项的英文释义 |
| senses[].usage | string | 否 | 该义项的用法或表达模式 |
| senses[].example | string | 否 | 用于独立学习的例句 |

上述字符串均非空。可选字段缺省时省略，不用空字符串占位。当前只固定上述三类表达对象及义项级字段，不扩展完整知识库、词典条目或句子分析模型。

案例见 [take off](../../examples/questions/note_phrase_take_off.json)、[give up](../../examples/questions/note_phrase_give_up.json)、[after doing](../../examples/questions/note_phrase_after_doing.json) 与 [pose a threat](../../examples/questions/note_collocation_pose_threat.json)。内容 JSON 不保存顶层 note id 或 student_id；它们由存储或读取上下文提供。内部 senses[].id 是路径定位所需的义项标识，继续保留。

这些内容案例分别使用上下文中的 note_take_off、note_give_up、note_after_doing、note_pose_threat 作为笔记记录 ID，供 annotation.note_ref 解析。案例文件名不充当数据库主键。

## 义项身份与投影

存储上下文提供的 note_id 与内容内部的 sense.id 都不含点。annotation 的 note_ref 为 note_id.sense_id，例如 note_take_off.departure。它先在当前 student 的笔记范围中找到记录，再选择内容中 id 为 departure 的义项。该路径由领域逻辑解析和维护。

take off 可以逐步积累“起飞”和“脱下”两个义项。起飞处只投影 departure，脱下处只投影 remove_clothing。后来新增义项不扩大已有批注的选择；调整 senses 顺序不改变义项身份。一个原文批注只选择一个具体义项。

投影读取所选义项的当前内容。修改一个义项会影响该学生所有引用它的批注。修改或删除被引用义项时，领域逻辑检查该学生各份 marking_annotation.content 中的 annotation 数组，并在一致事务内处理引用。义项修改与新增引用使用一致的事务协调，保证路径持续有效。

同一个学生也可以有 text 相同的多份笔记，数据库不按 type + text 自动去重。是否整理合并属于明确的学习操作，不由字符串相同推导。

## 数据库表：note

一行保存一名学生的一份 note，内部义项数组整体保存在 senses JSON 列中。

| 数据库字段 | 类型 | 可空 | 说明 |
| --- | --- | --- | --- |
| student_id | TEXT | 否 | 所属 student，主键组成部分 |
| id | TEXT | 否 | 存储层提供的学生内笔记 ID，主键组成部分 |
| type | TEXT | 否 | vocabulary、phrase 或 collocation |
| text | TEXT | 否 | 规范表达 |
| senses | JSON | 否 | 完整、有序的义项对象数组 |
| created_at | TIMESTAMP | 否 | 创建时间，存储层维护 |
| updated_at | TIMESTAMP | 否 | 最近修改时间，存储层维护 |

主键为 (student_id, id)，允许不同学生使用相同笔记局部 ID。可为 (student_id, type, text) 建立非唯一查询索引，便于学生查找已整理表达。

student_id 关联模块外部的学生身份。所有读取和修改都限定到该学生。annotation.note_ref 的解析和引用维护规则见 [义项身份与投影](#义项身份与投影)。

数据库列约束负责主键、非空和类型取值；领域逻辑按上述领域设计校验笔记内容及引用有效性。

## JSON 与数据库映射

| 领域位置 | 数据库位置 | 映射规则 |
| --- | --- | --- |
| 所属上下文 student_id | note.student_id | 明确笔记所属学生 |
| 存储或读取上下文 note_id | note.id | 由上下文提供，身份在学生范围内唯一 |
| type | note.type | 原样保存 |
| text | note.text | 原样保存规范表达 |
| senses | note.senses | 完整数组，保留义项 ID、内容和顺序 |
| 无 | created_at、updated_at | 由存储层维护的元数据 |

存储请求通过上下文明确所有者和笔记记录身份，新建时可由存储层分配身份。两名学生导入同一份内容时形成各自记录，之后分别维护。读取笔记时使用 student_id 与 note_id 共同确定记录。

读取时从 type、text、senses 列恢复 note 内容，笔记身份随外层上下文提供；完整视图可按数据库提供的 note_id 组织这些内容或输出所选义项。个人笔记内容保存在当前学生的 note 记录中。
