# Prisma 开发指南

Prisma 实现 [Question 模块架构](questions/architecture.md) 与 [Student 模型](student.md) 定义的存储契约，本文说明其开发流程与维护规则。

## 本地开发

`prisma/schema.prisma` 使用 Prisma 定义 student、question、container、marking_annotation 与 note 五张数据库表；`prisma/migrations/` 保存版本化迁移。当前本地数据库使用 SQLite，连接由根目录 `prisma7.config.ts` 与 `DATABASE_URL` 配置。

首次使用将 `.env.example` 复制为 `.env`，然后执行 `npm run db:deploy` 和 `npm run db:generate`。从项目根目录执行命令，默认 `DATABASE_URL="file:./dev.db"` 对应根目录的 `dev.db`；本地数据库、环境文件和生成的 Client 不提交到版本库。现有 Python 检查继续由 uv 管理。

模型修改后执行 `npm run db:format`、`npm run db:validate`、`npm run db:migrate -- --name <变更名称>` 和 `npm run db:generate`。`npm run db:studio` 用于查看本地数据。

## 实现与迁移维护

Prisma 模型通过 `@map` 与 `@@map` 保留文档中的数据库表名和列名。初始迁移为 SQLite 补充类型取值与学习记录 JSON 对象、数组形状的 CHECK 约束；这些约束不能由 Prisma schema 表达，后续涉及表重建的迁移需核对并保留。`updated_at` 由 Prisma 写入时维护，直接执行 SQL 的写入方需自行维护。

Client 生成到 `generated/prisma`，供后续 TypeScript 应用使用；运行时连接 SQLite 使用 `@prisma/adapter-better-sqlite3`。当前实现提供表结构与迁移，领域内容校验、容器 JSON 中的题目引用、学生身份及 `note_ref` 的有效性仍需由写入层实现。
