<!-- Generated from JSON Schema. Do not edit directly. -->
<!-- Source: schema/ir/question/common.schema.json -->
<!-- Regenerate: uv run python tools/generate_schema_docs.py -->

# Question IR Common Definitions

- Source: `schema/ir/question/common.schema.json`
- Root type: unspecified
- Required: _None._

## Properties

_No direct properties._

## Definitions

### `answer_constraints`

- Type: object
- Required: _None._
- Additional properties: `true`

| Field | Required | Type / Constraint |
| --- | --- | --- |
| `answer_language` | no | `$ref` #/$defs/non_empty_string |
| `max_words` | no | integer |
| `requires_word_transformation` | no | boolean |

### `blank_source_material`

- Type: allOf
- Required: _None._

_No direct properties._

### `item_id`

- Type: string
- Required: _None._

_No direct properties._

### `non_empty_string`

- Type: string
- Required: _None._

_No direct properties._

### `source_fragment`

- Type: object
- Required: `id`, `kind`, `text`
- Additional properties: `false`

| Field | Required | Type / Constraint |
| --- | --- | --- |
| `id` | yes | `$ref` #/$defs/non_empty_string |
| `kind` | yes | `$ref` #/$defs/non_empty_string |
| `text` | yes | `$ref` #/$defs/non_empty_string |

### `source_material`

- Type: object
- Required: `id`, `text`
- Additional properties: `false`

| Field | Required | Type / Constraint |
| --- | --- | --- |
| `fragments` | no | array |
| `id` | yes | `$ref` #/$defs/non_empty_string |
| `text` | yes | `$ref` #/$defs/non_empty_string |
| `title` | no | `$ref` #/$defs/non_empty_string |

### `word_count`

- Type: object
- Required: _None._
- Additional properties: `false`

| Field | Required | Type / Constraint |
| --- | --- | --- |
| `max` | no | integer |
| `min` | no | integer |

### `writing_answer_constraints`

- Type: object
- Required: _None._
- Additional properties: `true`

| Field | Required | Type / Constraint |
| --- | --- | --- |
| `format` | no | `$ref` #/$defs/non_empty_string |
| `language` | no | `$ref` #/$defs/non_empty_string |
| `paragraph_count` | no | integer |
| `word_count` | no | `$ref` #/$defs/word_count |
