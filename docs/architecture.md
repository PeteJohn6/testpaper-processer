# Architecture

## 1. 项目定位

本项目用于定义并维护面向英语试题处理的 IR（Intermediate Representation，中间表示）。

IR 的目标不是直接面向最终用户，而是作为程序内部可处理、可验证、可转换、可复用的数据表达层。它用于承接从试卷、题目、答案解析、语言分析到后续渲染、转换、生成、校验等流程的结构化数据。

当前项目重点包括：

1. 定义 Question IR。
2. 定义 `exam_paper` 等容器结构。
3. 定义不同 question type 的结构表达。
4. 定义答案解析和语言分析的结构表达。
5. 使用 JSON Schema 对 IR 进行精确约束。
6. 使用 Markdown 记录设计意图和建模取舍。
7. 使用 fixtures 验证真实业务场景。

典型下游目标包括：

* Markdown 输出
* Docx 输出
* HTML 输出
* 题库数据
* 试卷结构化处理
* 答案解析处理
* 词汇、短语、固定搭配、长难句等语言分析处理
* 面向 LLM 的结构化输入与输出约束

---

## 2. 核心架构原则

本项目采用 schema-first workflow。

也就是说：

```text
JSON Schema      = canonical IR / source of truth
Markdown docs    = human-facing design explanation
Generated docs   = readable schema view
Examples         = data-shape preview
Fixtures         = real scenario validation assets
Tests            = drift prevention
```

最重要的原则是：

```text
Do not maintain field-level structure in two places.
```

字段级结构包括：

* 字段名
* 字段类型
* required 字段
* enum 值
* `oneOf` / `anyOf` / `allOf`
* `$ref` 引用关系
* array items
* `additionalProperties`
* validation constraints

这些内容只由 JSON Schema 负责表达。

Markdown 负责解释设计，不负责维护字段级结构真相。

---

## 3. 分层职责

### 3.1 JSON Schema Layer

JSON Schema 是 IR 的权威表达。

当前项目路径为：

```text
schema/ir/
```

如果后续迁移为：

```text
schemas/ir/
```

则需要同步更新：

* `$ref` 路径
* tests
* tools
* docs
* AGENTS.md
* examples / fixtures 中的引用或说明

JSON Schema 层负责：

* 结构定义
* 类型约束
* 字段必填性
* 枚举约束
* 分支结构约束
* 引用复用
* 对象是否允许扩展字段
* 数据校验边界

JSON Schema 不适合承载大量设计解释。设计解释应放在 Markdown 文档中。

---

### 3.2 Markdown Design Layer

Markdown 设计文档位于：

```text
docs/design/
```

它负责解释：

* 为什么这样设计
* 为什么这样命名
* 为什么抽象出某个对象
* 为什么不抽象某个对象
* 某个字段或结构的领域含义
* 不同方案的取舍
* 尚未解决的问题
* 后续扩展方向

Markdown 设计文档可以包含高层结构图，例如：

```text
exam_paper
└── sections
    └── questions
```

但不应手写完整字段表、required 列表、enum 列表或完整 schema 约束。

这些内容应从 JSON Schema 自动生成。

---

### 3.3 Generated Documentation Layer

生成文档位于：

```text
docs/generated/
```

生成文档由 JSON Schema 派生，主要用于提升可读性。

它可以包含：

* 结构树
* 字段表
* required 摘要
* enum 摘要
* `$ref` 引用关系
* array items 摘要
* `oneOf` / `anyOf` 分支摘要
* 约束摘要

生成文档不应手工编辑。

如果生成文档和 JSON Schema 不一致，应重新生成生成文档，而不是修改生成文档本身。

推荐关系：

```text
schema/ir/**/*.schema.json
        ↓ generate
docs/generated/**/*.schema.md
```

---

### 3.4 Examples Layer

Examples 位于：

```text
examples/
```

Examples 的作用是帮助开发者快速理解 IR 数据大概长什么样。

它们属于预览资产，不是验证权威。

Example 可以是：

1. 手写的预览样例。
2. 从 JSON Schema 生成的 generated example。

建议后续将生成样例放入：

```text
examples/generated/
```

Example 的定位是：

```text
preview data shape
```

不是：

```text
proof of design correctness
```

---

### 3.5 Fixtures Layer

Fixtures 位于：

```text
fixtures/
├── valid/
└── invalid/
```

Fixtures 是人工维护的真实测试资产。

它们用于验证 IR 是否覆盖真实业务场景。

`fixtures/valid/` 应包含应该通过 schema 校验的真实样例。

`fixtures/invalid/` 应包含应该无法通过 schema 校验的非法样例。

Fixtures 应覆盖：

* 基础合法结构
* 复杂合法结构
* 典型题型
* 边界情况
* 缺少 required 字段
* enum 值非法
* 字段类型错误
* 嵌套结构错误
* 多余字段
* `oneOf` 匹配失败

Fixtures 比 generated examples 更重要，因为 fixtures 表达的是项目认可的真实业务场景。

---

### 3.6 Test Layer

测试位于：

```text
tests/
```

测试负责防止 schema、fixtures、examples、generated docs 之间发生漂移。

测试至少应覆盖：

1. JSON Schema 文件本身是否合法。
2. `fixtures/valid/` 是否全部通过校验。
3. `fixtures/invalid/` 是否全部按预期失败。
4. examples 如果被声明为合法预览，是否通过对应 schema 校验。
5. generated docs 是否与当前 JSON Schema 同步。
6. generated examples 是否与当前 JSON Schema 同步。

推荐测试拆分：

```text
tests/
├── test_schema_validity.py
├── test_fixtures.py
├── test_examples.py
├── test_generated_docs_are_current.py
└── test_generated_examples_are_current.py
```

---

## 4. 当前目录结构

当前高层目录结构：

```text
.
├── AGENTS.md
├── docs/
│   ├── design/
│   └── generated/
├── examples/
├── fixtures/
├── schema/
│   └── ir/
├── tests/
├── pyproject.toml
└── uv.lock
```

### 4.1 `schema/ir/`

当前 schema 目录：

```text
schema/ir/
├── containers/
└── question/
```

`containers/` 存放容器级结构，例如：

```text
exam_paper
```

`question/` 存放题目级结构，例如：

```text
question
components
question_answer_explanation
question_language_analysis
question-types
```

`question/question-types/` 存放具体题型 schema，例如：

```text
single_choice
blank_choice
grammar_gap
source_based_single_choice
shared_option_gap_filling
short_answer
writing
```

---

### 4.2 `docs/`

文档目录：

```text
docs/
├── architecture.md
├── design/
└── generated/
```

`docs/architecture.md` 是全局架构说明。

`docs/design/` 是具体领域对象和题型的人工设计说明。

`docs/generated/` 是从 JSON Schema 生成的文档。

---

### 4.3 `examples/`

`examples/` 存放预览 JSON。

当前 examples 可以继续放在根目录下。后续如果自动生成 example，建议迁移到：

```text
examples/generated/
```

---

### 4.4 `fixtures/`

`fixtures/` 存放真实验证样例。

推荐结构：

```text
fixtures/
├── valid/
└── invalid/
```

---

### 4.5 `tools/`

当前项目可以后续新增：

```text
tools/
├── generate_schema_docs.py
└── validate_fixtures.py
```

`tools/` 负责生成和校验，不负责承载设计内容。

---

## 5. IR 设计边界

### 5.1 Question IR

Question IR 负责表达一道题目的结构。

它应覆盖：

* 题目 ID
* 题型
* 题干
* 材料
* 选项
* 空格
* 作答要求
* 分值
* 子题
* 题型特定字段

具体字段以 JSON Schema 为准。

Question IR 不应直接绑定最终渲染格式。例如，不应为了某一种 Markdown 或 Docx 样式而污染 IR 结构。

IR 应表达语义结构，而不是具体排版。

---

### 5.2 Question Type Schema

不同题型可以拥有不同 schema。

例如：

```text
single_choice
source_based_single_choice
grammar_gap
blank_choice
shared_option_gap_filling
short_answer
writing
```

题型 schema 的作用是表达题型特有结构。

公共结构应放入 common 或 components schema 中复用。

题型 schema 不应重复定义大量公共字段，除非确实存在题型差异。

---

### 5.3 Answer Explanation IR

Answer explanation IR 负责表达答案解析结构。

它应关注：

* 正确答案
* 答案依据
* 解题步骤
* 干扰项分析
* 评分要点
* 题型相关解析字段

答案解析不应和卷面题目结构完全混在一起。

题目结构负责“学生看到什么、如何作答”。

答案解析负责“答案是什么、为什么”。

---

### 5.4 Language Analysis IR

Language analysis IR 负责表达语言学习相关分析。

它可覆盖：

* vocabulary
* phrases
* collocations
* fixed expressions
* complex sentences
* grammar points
* discourse features
* writing patterns

语言分析不应强行塞入 question schema 的核心结构中。

它应作为独立分析层，与题目、答案解析形成可组合关系。

---

### 5.5 Exam Paper Container

`exam_paper` 是容器结构，负责组织整份试卷。

它通常包含：

* metadata
* notices
* sections
* subsections
* questions

`exam_paper` 不应承担每种题型内部细节定义。

题型内部结构应由 question type schema 管理。

---

## 6. Schema-first Workflow

修改 IR 时应遵循以下流程：

```text
change schema
    ↓
update fixtures
    ↓
update examples
    ↓
generate docs / generated examples
    ↓
run tests
```

具体步骤：

1. 修改 `schema/ir/` 下的 JSON Schema。
2. 更新 `fixtures/valid/` 和 `fixtures/invalid/`。
3. 更新 `examples/` 中受影响的预览样例。
4. 重新生成 `docs/generated/`。
5. 如有 generated example，重新生成 examples。
6. 运行测试。

推荐命令：

```bash
uv run pytest
```

未来工具脚本存在后：

```bash
uv run python tools/validate_fixtures.py
uv run python tools/generate_schema_docs.py
uv run pytest
```

---

## 7. 冲突处理原则

### 7.1 Design Docs vs JSON Schema

如果 `docs/design/` 与 JSON Schema 冲突，以 JSON Schema 为准。

处理方式：

1. 如果 schema 正确，更新设计文档。
2. 如果设计文档揭示 schema 错误，先修改 schema，再更新 fixtures、examples 和 generated docs。

---

### 7.2 Generated Docs vs JSON Schema

如果 `docs/generated/` 与 JSON Schema 冲突，重新生成 generated docs。

不要手工修 generated docs。

---

### 7.3 Examples vs JSON Schema

如果 `examples/` 与 JSON Schema 冲突，以 JSON Schema 为准。

处理方式：

1. 更新 example，使其重新符合 schema。
2. 或将该 example 移入 `fixtures/invalid/`，作为非法场景。

---

### 7.4 Fixtures vs JSON Schema

如果 `fixtures/valid/` 校验失败，判断：

* schema 是否过严
* fixture 是否过期
* 该真实场景是否尚未被支持

如果 `fixtures/invalid/` 意外通过，判断：

* schema 是否过松
* invalid fixture 是否已经不再非法
* 是否需要增加更精确约束

---

## 8. 命名原则

IR 字段和 schema 文件名优先使用 snake_case。

推荐：

```text
exam_paper
single_choice
source_based_single_choice
shared_option_gap_filling
answer_explanation
language_analysis
```

避免在同一层级混用多种命名风格。

当前项目中存在 `question-types/`，如果后续改为 `question_types/`，必须统一修改：

* 目录路径
* `$ref` 引用
* docs 链接
* tests
* tools
* examples
* fixtures

命名变更应作为单独变更处理，避免和 schema 语义变更混在一起。

---

## 9. 生成产物原则

Generated files should be reproducible.

生成产物应满足：

1. 可以通过工具重新生成。
2. 不依赖手工修改。
3. 在测试或 CI 中可检查是否过期。
4. 文件顶部可注明来源和生成命令。

推荐 generated docs 文件头：

```markdown
<!--
AUTO-GENERATED FILE. DO NOT EDIT DIRECTLY.

Source:
- schema/ir/...

Regenerate with:
- uv run python tools/generate_schema_docs.py
-->
```

---

## 10. 当前非目标

当前阶段不优先解决：

1. 复杂 UI 编辑器。
2. 完整题库管理系统。
3. 完整 Docx 渲染引擎。
4. 所有历史 schema 的向后兼容。
5. 复杂版本迁移系统。
6. 完整数据库 schema 设计。

当前优先级是：

```text
先把 IR 表达、schema 约束、fixture 验证、文档职责边界稳定下来。
```

---

## 11. 演进方向

推荐后续演进顺序：

1. 稳定 `schema/ir/` 中的核心 schema。
2. 为每类核心 schema 增加 `fixtures/valid/` 和 `fixtures/invalid/`。
3. 增加 fixture validation 工具。
4. 增加 generated docs 工具。
5. 增加 generated example 工具。
6. 将 examples 分为 generated examples 和 hand-written examples。
7. 增加 CI 检查。
8. 根据真实试卷材料继续迭代 question type schema。
9. 再考虑 Markdown / Docx / HTML 等输出转换器。

---

## 12. 总结

本项目的核心架构可以概括为：

```text
schema/ir/                 canonical IR schema

docs/architecture.md       global architecture

docs/design/               human-written design explanation

docs/generated/            generated schema reading view

examples/                  data-shape preview

fixtures/                  real validation assets

tests/                     consistency checks

tools/                     generation and validation scripts
```

核心规则：

```text
JSON Schema owns structure.
Markdown explains design.
Generated docs visualize schema.
Examples preview data shape.
Fixtures validate real scenarios.
Tests prevent drift.
```
