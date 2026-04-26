<!-- Generated from JSON Schema. Do not edit directly. -->
<!-- Source: schema/ir/question/question-types/writing.schema.json -->
<!-- Regenerate: uv run python tools/generate_schema_docs.py -->

# Question IR Writing Content

- Source: `schema/ir/question/question-types/writing.schema.json`
- Root type: `$ref` #/$defs/writing_content
- Required: _None._

## Properties

_No direct properties._

## Definitions

### `continuation_prompt`

- Type: object
- Required: `paragraph_no`, `opening_sentence`
- Additional properties: `false`

| Field | Required | Type / Constraint |
| --- | --- | --- |
| `opening_sentence` | yes | `$ref` ../common.schema.json#/$defs/non_empty_string |
| `paragraph_no` | yes | integer |

### `writing_content`

- Type: object
- Required: `instruction`, `writing_task_type`
- Additional properties: `false`

| Field | Required | Type / Constraint |
| --- | --- | --- |
| `answer_constraints` | no | `$ref` ../common.schema.json#/$defs/writing_answer_constraints |
| `continuation_prompts` | no | array |
| `instruction` | yes | `$ref` ../common.schema.json#/$defs/non_empty_string |
| `prompt` | no | object |
| `source_material` | no | `$ref` ../common.schema.json#/$defs/source_material |
| `writing_task_type` | yes | `$ref` ../common.schema.json#/$defs/non_empty_string |
