# AGENTS.md

## 项目核心目的

本项目的核心目的，是定义并维护面向英语试题的 Question IR，以及 `exam_paper` 等容器组织形式：一种可被程序处理、可复用、可逐步落地为 schema 或处理器实现的题目与试卷中间表示。

当前设计分为 `question_item` / `question_content` / `question_instance` 三层。`question_item.content` 是题目完整内容载体，将作答说明、材料、题干、选项、空格、作答点、写作任务和作答限制收敛到题型内容内部；试卷层级、题号、标签和计分规则则由 `exam_paper` 容器中的 `section` / `subsection` / `question_instance` 结构表达。

本项目现阶段的权威设计来源是 `docs/question.md`、`docs/question/` 以及 `docs/containers/exam_paper.md`。已有 schema 可作为历史实现参考，但不应覆盖当前文档中的设计约束。

## 文档导航

题目表示参照 `docs/question.md` 和 `docs/question/`；试卷容器表示参照 `docs/containers/exam_paper.md`。

## uv 项目声明

本项目是 uv 管理的 Python 项目。相关工作流直接使用 `$uv-workflow`。

## 当前约束

暂不在本文档中声明项目布局。需要理解项目结构时，先从文档总入口和当前任务相关文件读取上下文。
