<!-- Generated from JSON Schema. Do not edit directly. -->
<!-- Source: schema/ir/containers/exam_paper.schema.json -->
<!-- Regenerate: uv run python tools/generate_schema_docs.py -->

# Exam Paper IR

- Source: `schema/ir/containers/exam_paper.schema.json`
- Root type: object
- Required: `exam_paper`

JSON Schema entry point and container structure definitions for the Exam Paper IR described by docs/design/containers/exam_paper.md and linked question documents.

## Properties

| Field | Required | Type / Constraint |
| --- | --- | --- |
| `exam_paper` | yes | `$ref` #/$defs/exam_paper |

## Definitions

### `exam_paper`

- Type: object
- Required: `metadata`, `notices`, `sections`
- Additional properties: `false`

| Field | Required | Type / Constraint |
| --- | --- | --- |
| `metadata` | yes | `$ref` common.schema.json#/$defs/metadata |
| `notices` | yes | array |
| `sections` | yes | array |

### `question_instance`

- Type: allOf
- Required: `question_id`
- Additional properties: `false`

| Field | Required | Type / Constraint |
| --- | --- | --- |
| `label` | no | `$ref` common.schema.json#/$defs/non_empty_string |
| `number` | no | `$ref` common.schema.json#/$defs/question_number |
| `numbers` | no | `$ref` common.schema.json#/$defs/question_numbers |
| `question_id` | yes | `$ref` common.schema.json#/$defs/non_empty_string |
| `question_item` | no | `$ref` ../question/question.schema.json#/$defs/question_item |
| `score` | no | `$ref` common.schema.json#/$defs/score |

### `section`

- Type: object
- Required: `title`, `subsections`
- Additional properties: `false`

| Field | Required | Type / Constraint |
| --- | --- | --- |
| `subsections` | yes | array |
| `title` | yes | `$ref` common.schema.json#/$defs/non_empty_string |

### `subsection`

- Type: object
- Required: `title`, `questions`
- Additional properties: `false`

| Field | Required | Type / Constraint |
| --- | --- | --- |
| `questions` | yes | array |
| `score` | no | `$ref` common.schema.json#/$defs/score |
| `title` | yes | `$ref` common.schema.json#/$defs/non_empty_string |
