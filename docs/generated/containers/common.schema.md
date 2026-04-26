<!-- Generated from JSON Schema. Do not edit directly. -->
<!-- Source: schema/ir/containers/common.schema.json -->
<!-- Regenerate: uv run python tools/generate_schema_docs.py -->

# Exam Paper Container IR Common Definitions

- Source: `schema/ir/containers/common.schema.json`
- Root type: unspecified
- Required: _None._

## Properties

_No direct properties._

## Definitions

### `metadata`

- Type: object
- Required: _None._
- Additional properties: `true`

| Field | Required | Type / Constraint |
| --- | --- | --- |
| `date` | no | string |
| `exam_name` | no | `$ref` #/$defs/non_empty_string |
| `region` | no | `$ref` #/$defs/non_empty_string |
| `subject` | no | `$ref` #/$defs/non_empty_string |
| `year` | no | integer |

### `non_empty_string`

- Type: string
- Required: _None._

_No direct properties._

### `question_number`

- Type: integer
- Required: _None._

_No direct properties._

### `question_numbers`

- Type: array
- Required: _None._

_No direct properties._

### `score`

- Type: oneOf
- Required: _None._

_No direct properties._
