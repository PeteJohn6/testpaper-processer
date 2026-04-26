<!-- Generated from JSON Schema. Do not edit directly. -->
<!-- Source: schema/ir/question/question-types/short_answer.schema.json -->
<!-- Regenerate: uv run python tools/generate_schema_docs.py -->

# Question IR Short Answer Content

- Source: `schema/ir/question/question-types/short_answer.schema.json`
- Root type: `$ref` #/$defs/short_answer_content
- Required: _None._

## Properties

_No direct properties._

## Definitions

### `short_answer_content`

- Type: object
- Required: `items`
- Additional properties: `false`

| Field | Required | Type / Constraint |
| --- | --- | --- |
| `instruction` | no | `$ref` ../common.schema.json#/$defs/non_empty_string |
| `items` | yes | array |
| `source_material` | no | `$ref` ../common.schema.json#/$defs/source_material |

### `short_answer_item`

- Type: object
- Required: `id`, `stem`
- Additional properties: `false`

| Field | Required | Type / Constraint |
| --- | --- | --- |
| `answer_constraints` | no | `$ref` ../common.schema.json#/$defs/answer_constraints |
| `id` | yes | `$ref` ../common.schema.json#/$defs/item_id |
| `stem` | yes | `$ref` ../common.schema.json#/$defs/non_empty_string |
