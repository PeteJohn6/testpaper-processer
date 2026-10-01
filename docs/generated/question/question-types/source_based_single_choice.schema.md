<!-- Generated from JSON Schema. Do not edit directly. -->
<!-- Source: schema/ir/question/question-types/source_based_single_choice.schema.json -->
<!-- Regenerate: uv run python tools/generate_schema_docs.py -->

# Question IR Source-Based Single Choice Content

- Source: `schema/ir/question/question-types/source_based_single_choice.schema.json`
- Root type: `$ref` #/$defs/source_based_single_choice_content
- Required: _None._

## Properties

_No direct properties._

## Definitions

### `source_based_single_choice_content`

- Type: object
- Required: `source_material`, `items`
- Additional properties: `false`

| Field | Required | Type / Constraint |
| --- | --- | --- |
| `instruction` | no | `$ref` ../common.schema.json#/$defs/non_empty_string |
| `items` | yes | array |
| `source_material` | yes | `$ref` ../common.schema.json#/$defs/source_material |

### `source_based_single_choice_item`

- Type: object
- Required: `id`, `stem`, `options`
- Additional properties: `false`

| Field | Required | Type / Constraint |
| --- | --- | --- |
| `id` | yes | `$ref` ../common.schema.json#/$defs/item_id |
| `options` | yes | `$ref` ../components.schema.json#/$defs/single_select_options |
| `stem` | yes | `$ref` ../common.schema.json#/$defs/non_empty_string |
