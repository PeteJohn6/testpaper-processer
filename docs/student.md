# 学生：student

## 领域设计

student 表示一名学生，负责保存学生身份、姓名与昵称。

当前领域模型仅包含以下三个字段：

| 领域字段 | 类型 | 必需 | 含义 |
| --- | --- | --- | --- |
| id | string | 是 | 学生的唯一标识 |
| name | string | 是 | 学生姓名 |
| nick_name | string | 是 | 学生昵称 |

id 由创建方提供，作为稳定身份使用。姓名和昵称不作为身份标识，允许不同学生使用相同的姓名或昵称。

领域数据示例见 [student](../examples/student.json)。

## 数据库表：student

一行保存一名学生，领域字段直接映射到数据库列。

| 数据库字段 | 类型 | 可空 | 约束与映射 |
| --- | --- | --- | --- |
| id | TEXT | 否 | 主键；对应领域 id |
| name | TEXT | 否 | 对应领域 name |
| nick_name | TEXT | 否 | 对应领域 nick_name |

Prisma 模型为 Student，通过 @@map("student") 指定表名；模型属性 nickName 通过 @map("nick_name") 对应数据库列和领域字段。表仅保存上述三个字段，不添加时间元数据。
