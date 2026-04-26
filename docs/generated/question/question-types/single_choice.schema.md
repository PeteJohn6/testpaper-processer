<!-- Generated from JSON Schema. Do not edit directly. -->
<!-- Source: schema/ir/question/question-types/single_choice.schema.json -->
<!-- Regenerate: uv run python tools/generate_schema_docs.py -->

# Question IR Single Choice Content

- Source: `schema/ir/question/question-types/single_choice.schema.json`
- Root type: `$ref` #/$defs/single_choice_content
- Required: _None._

## Properties

_No direct properties._

## Definitions

### `single_choice_content`

- Type: object
- Required: `stem`, `options`
- Additional properties: `false`

| Field | Required | Type / Constraint |
| --- | --- | --- |
| `instruction` | no | `$ref` ../common.schema.json#/$defs/non_empty_string |
| `options` | yes | `$ref` ../components.schema.json#/$defs/single_select_options |
| `stem` | yes | `$ref` ../common.schema.json#/$defs/non_empty_string |
