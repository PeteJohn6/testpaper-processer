<!-- Generated from JSON Schema. Do not edit directly. -->
<!-- Source: schema/ir/question/components.schema.json -->
<!-- Regenerate: uv run python tools/generate_schema_docs.py -->

# Question IR Components

- Source: `schema/ir/question/components.schema.json`
- Root type: unspecified
- Required: _None._

## Properties

_No direct properties._

## Definitions

### `option`

- Type: object
- Required: `label`, `content`
- Additional properties: `false`

| Field | Required | Type / Constraint |
| --- | --- | --- |
| `content` | yes | `$ref` common.schema.json#/$defs/non_empty_string |
| `label` | yes | `$ref` common.schema.json#/$defs/non_empty_string |

### `single_select_options`

- Type: array
- Required: _None._

_No direct properties._
