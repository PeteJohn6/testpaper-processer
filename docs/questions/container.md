# 容器：container

## 领域设计

container 组织可复用 question，保存章节、引用顺序及容器类型特有信息，不复制题目正文。题目字段见 [question](question.md)，本模块关系见 [architecture](architecture.md)。当前容器类型为 [exam_paper](containers-types.md/exam_paper.md)。

```text
container
├── type
├── metadata（可选）
└── content
    └── 类型定义的章节与 question 引用
```

| JSON 字段 | 类型 | 必需 | 含义 |
| --- | --- | --- | --- |
| type | string | 是 | 容器类型，当前为 exam_paper |
| metadata | object | 否 | 容器领域元信息，例如名称、年份、地区 |
| content | object | 是 | 按 type 定义的组织结构和类型特有内容 |

通用表达见 [container 内容案例](../../examples/questions/container.json)。内容 JSON 不保存顶层 id，容器记录身份由存储或读取上下文提供。exam_paper 的 content 保存 notices 和 sections；metadata 位于 container 顶层，字段含义沿用试卷元信息定义。通用 metadata 可选，exam_paper 的类型规则要求提供。

各小节通过有序 question ID 数组引用题目。数组顺序是容器的组织信息，不是 question 的身份。同一道题可出现在不同容器中，题目修改后各容器读取同一份正文。

container 不关联 student 的 marking、annotation 或 note。这些记录在读题时按当前 student 加载。当前模型将 container 视为共享组织内容，不加入学生个人容器或笔记本类型。

## 数据库表：container

一行保存一个容器。为保持本模块四张表的设计，章节与题目引用保存在 content JSON 中，不另建章节表或题目排列关系表。

| 数据库字段 | 类型 | 可空 | 说明 |
| --- | --- | --- | --- |
| id | TEXT | 否 | 数据库主键，由存储层分配或导入上下文提供 |
| type | TEXT | 否 | 容器类型 |
| metadata | JSON | 是 | 元信息对象；缺省时为 NULL |
| content | JSON | 否 | 类型内容对象，包含章节与题目引用 |
| created_at | TIMESTAMP | 否 | 创建时间，存储层维护 |
| updated_at | TIMESTAMP | 否 | 最近修改时间，存储层维护 |

主键为 id。按 type 列表查询可建立 type 索引。当前不按题目反查容器建立第五张关系表；需要反查时由数据库 JSON 查询能力或应用遍历 content 完成。

content 内部的 question ID 不是普通外键列，数据库无法用常规外键约束每个 JSON 数组元素。写入或修改容器时，应用应核对所有引用题目存在，并检查顺序、作答点与计分规则。删除仍被容器引用的 question，应先调整容器，不能遗留无效引用。

## JSON 与数据库映射

| 领域 JSON | 数据库位置 | 读写规则 |
| --- | --- | --- |
| 存储或读取上下文 container_id | container.id | 内容 JSON 没有对应字段，不由题目位置或名称生成 |
| type | container.type | 原样保存，决定 content 的解释 |
| metadata | container.metadata | 完整对象；缺省映射为 NULL，读取时省略 |
| content | container.content | 完整保存组织树，不额外内嵌题目正文 |
| content.sections[].subsections[].questions[] | content JSON 的相同位置 | 保留数组顺序、重复引用及题目 ID |
| 无 | created_at、updated_at | 存储元数据，不回填进领域 content |

既有 [exam_paper 类型案例](../../examples/questions/container-type/exampaper.json) 使用 exam_paper 包装，未保存容器 id。导入时由调用上下文提供稳定 id，type 固定为 exam_paper；包装内 metadata 映射到 container.metadata，notices 与 sections 映射到 container.content。不能把整个包装原样塞入 content，也不能从试卷年份推断唯一 id。

读取 container 时返回 type、metadata 与 content，容器身份由外层上下文携带。消费者再按 question ID 加载正文。当前内容案例可由导入上下文赋予 container_travel_exam 身份。组装 container.full 时增加当前 student 的学习视图，但不把该读取结果反写为共享容器内容。
