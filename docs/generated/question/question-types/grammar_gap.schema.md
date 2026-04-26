<!-- Generated from JSON Schema. Do not edit directly. -->
<!-- Source: schema/ir/question/question-types/grammar_gap.schema.json -->
<!-- Regenerate: uv run python tools/generate_schema_docs.py -->

# Question IR Grammar Gap Content

- Source: `schema/ir/question/question-types/grammar_gap.schema.json`
- Root type: `$ref` #/$defs/grammar_gap_content
- Required: _None._

## Properties

_No direct properties._

## Definitions

### `grammar_gap_content`

- Type: object
- Required: `source_material`, `items`
- Additional properties: `false`

| Field | Required | Type / Constraint |
| --- | --- | --- |
| `instruction` | no | `$ref` ../common.schema.json#/$defs/non_empty_string |
| `items` | yes | array |
| `source_material` | yes | `$ref` ../common.schema.json#/$defs/blank_source_material |

### `grammar_gap_item`

- Type: object
- Required: `id`
- Additional properties: `false`

| Field | Required | Type / Constraint |
| --- | --- | --- |
| `answer_constraints` | no | `$ref` ../common.schema.json#/$defs/answer_constraints |
| `id` | yes | `$ref` ../common.schema.json#/$defs/item_id |
| `prompt_word` | no | string / null |
