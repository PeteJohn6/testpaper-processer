# JSON 实例检查

[check_json.py](check_json.py) 按指定的原语对象类型检查提供的 JSON，包括 IR Schema 定义的结构与对象内部约束。`--kind` 指定对象类型，question 中的 type 指定题型。

## 使用

```bash
uv run python tools/check_json.py --kind question incoming.json
uv run python tools/check_json.py --kind note incoming-note.json
uv run python tools/check_json.py --kind annotation incoming-annotation.json
```

输入文件使用 `-` 时从 stdin 读取。`--format json` 输出结构化检查结果；`--schema-root` 可指定 Schema 目录，默认使用项目的 `schema/ir/`。

## 类型与 Schema 入口

| kind | 输入内容 | Schema |
| --- | --- | --- |
| question | type、metadata 与 content | [question](../schema/ir/question/question.schema.json) |
| container | type、metadata 与 content | [container](../schema/ir/containers/container.schema.json) |
| exam_paper | exam_paper 包装对象 | [exam_paper](../schema/ir/containers/exam_paper.schema.json) |
| marking | 单个疑问对象 | [marking](../schema/ir/question/marking.schema.json) |
| annotation | 单个批注对象 | [annotation](../schema/ir/question/annotation.schema.json) |
| marking_annotation | marking、annotation 两个数组 | [marking_annotation](../schema/ir/question/marking_annotation.schema.json) |
| note | type、text 与 senses | [note](../schema/ir/question/note.schema.json) |
| answer_explanation | answer_explanation 包装对象 | [answer_explanation](../schema/ir/question/question_answer_explanation.schema.json) |

直接检查题型 content 时，kind 使用 single_choice、source_based_single_choice、blank_choice、shared_option_gap_filling、grammar_gap、short_answer 或 writing，对应 Schema 位于 `schema/ir/question/question-types/` 的同名文件。

## 检查结果

结构检查覆盖字段类型、必需项、允许字段和嵌套结构。对象内部规则包括 ID 和标签唯一性、空格与作答点的对应、片段在 context 内的精确匹配和顺序，以及计分项分值汇总。

输出的 status 为 valid 或 invalid；错误项包含字段路径 path、规则标识 rule 和说明 message。

| 退出码 | 含义 |
| --- | --- |
| 0 | 所提供实例的检查通过 |
| 1 | 实例结构或内部规则错误 |
| 2 | 参数、文件、JSON 读取或 Schema 配置错误 |

## 在代码中使用

命令入口与可复用校验器位于同一文件。初始化 JsonValidator 后可检查多份实例。

```python
from tools.check_json import JsonValidator

validator = JsonValidator()
result = validator.validate("question", data)
```
