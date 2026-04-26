<!-- Generated from JSON Schema. Do not edit directly. -->
<!-- Source: schema/ir/question/question-types/shared_option_gap_filling.schema.json -->
<!-- Regenerate: uv run python tools/generate_schema_docs.py -->

# Question IR Shared Option Gap Filling Content

- Source: `schema/ir/question/question-types/shared_option_gap_filling.schema.json`
- Root type: `$ref` #/$defs/shared_option_gap_filling_content
- Required: _None._

## Properties

_No direct properties._

## Definitions

### `shared_option_gap_filling_content`

- Type: object
- Required: `source_material`, `option_bank`, `items`
- Additional properties: `false`

| Field | Required | Type / Constraint |
| --- | --- | --- |
| `instruction` | no | `$ref` ../common.schema.json#/$defs/non_empty_string |
| `items` | yes | array |
| `option_bank` | yes | array |
| `source_material` | yes | `$ref` ../common.schema.json#/$defs/blank_source_material |

### `shared_option_gap_filling_item`

- Type: object
- Required: `id`
- Additional properties: `false`

| Field | Required | Type / Constraint |
| --- | --- | --- |
| `allowed_option_labels` | no | array |
| `id` | yes | `$ref` ../common.schema.json#/$defs/item_id |
