<!-- Generated from JSON Schema. Do not edit directly. -->
<!-- Source: schema/ir/question/question.schema.json -->
<!-- Regenerate: uv run python tools/generate_schema_docs.py -->

# Question IR

- Source: `schema/ir/question/question.schema.json`
- Root type: `$ref` #/$defs/question_item
- Required: _None._

## Properties

_No direct properties._

## Definitions

### `question_item`

- Type: oneOf
- Required: `id`, `type`, `content`
- Additional properties: `false`

| Field | Required | Type / Constraint |
| --- | --- | --- |
| `content` | yes | object |
| `id` | yes | `$ref` common.schema.json#/$defs/non_empty_string |
| `metadata` | no | `$ref` #/$defs/question_metadata |
| `type` | yes | `$ref` #/$defs/question_type |

### `question_metadata`

- Type: object
- Required: _None._
- Additional properties: `true`

_No direct properties._

### `question_type`

- Type: `enum` "single_choice", "source_based_single_choice", "blank_choice", "shared_option_gap_filling", "grammar_gap", "short_answer", "writing"
- Required: _None._

_No direct properties._
