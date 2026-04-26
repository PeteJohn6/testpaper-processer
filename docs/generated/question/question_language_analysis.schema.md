<!-- Generated from JSON Schema. Do not edit directly. -->
<!-- Source: schema/ir/question/question_language_analysis.schema.json -->
<!-- Regenerate: uv run python tools/generate_schema_docs.py -->

# Language Analysis IR

- Source: `schema/ir/question/question_language_analysis.schema.json`
- Root type: object
- Required: `language_analysis`

Companion structure for language analysis bound to source_material fragments, not to question type or answer points.

## Properties

| Field | Required | Type / Constraint |
| --- | --- | --- |
| `language_analysis` | yes | `$ref` #/$defs/language_analysis |

## Definitions

### `analysis_target`

- Type: object
- Required: `source_id`, `fragment_id`
- Additional properties: `false`

| Field | Required | Type / Constraint |
| --- | --- | --- |
| `fragment_id` | yes | `$ref` #/$defs/non_empty_string |
| `source_id` | yes | `$ref` #/$defs/non_empty_string |

### `complex_sentence_entry`

- Type: object
- Required: `type`, `target`, `sentence`, `analysis`
- Additional properties: `false`

| Field | Required | Type / Constraint |
| --- | --- | --- |
| `analysis` | yes | `$ref` #/$defs/non_empty_string |
| `sentence` | yes | `$ref` #/$defs/non_empty_string |
| `target` | yes | `$ref` #/$defs/analysis_target |
| `translation` | no | `$ref` #/$defs/non_empty_string |
| `type` | yes | `const` "complex_sentence" |

### `entry`

- Type: oneOf
- Required: _None._

_No direct properties._

### `key_phrase_entry`

- Type: object
- Required: `type`, `target`, `phrase`, `explanation`
- Additional properties: `false`

| Field | Required | Type / Constraint |
| --- | --- | --- |
| `explanation` | yes | `$ref` #/$defs/non_empty_string |
| `phrase` | yes | `$ref` #/$defs/non_empty_string |
| `target` | yes | `$ref` #/$defs/analysis_target |
| `type` | yes | `const` "key_phrase" |
| `usage_note` | no | `$ref` #/$defs/non_empty_string |

### `key_vocabulary_entry`

- Type: object
- Required: `type`, `target`, `term`, `explanation`
- Additional properties: `false`

| Field | Required | Type / Constraint |
| --- | --- | --- |
| `example` | no | `$ref` #/$defs/non_empty_string |
| `explanation` | yes | `$ref` #/$defs/non_empty_string |
| `part_of_speech` | no | `$ref` #/$defs/non_empty_string |
| `target` | yes | `$ref` #/$defs/analysis_target |
| `term` | yes | `$ref` #/$defs/non_empty_string |
| `type` | yes | `const` "key_vocabulary" |

### `language_analysis`

- Type: object
- Required: `entries`
- Additional properties: `false`

| Field | Required | Type / Constraint |
| --- | --- | --- |
| `entries` | yes | array |

### `non_empty_string`

- Type: string
- Required: _None._

_No direct properties._
