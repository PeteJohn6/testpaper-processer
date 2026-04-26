<!-- Generated from JSON Schema. Do not edit directly. -->
<!-- Source: schema/ir/question/question_answer_explanation.schema.json -->
<!-- Regenerate: uv run python tools/generate_schema_docs.py -->

# Answer Explanation IR

- Source: `schema/ir/question/question_answer_explanation.schema.json`
- Root type: object
- Required: `answer_explanation`

Companion structure for answers, explanations, distractor analysis, reference answers, and scoring rubrics. It references question_instance.question_id and optional content.items[].id without embedding question content.

## Properties

| Field | Required | Type / Constraint |
| --- | --- | --- |
| `answer_explanation` | yes | `$ref` #/$defs/answer_explanation |

## Definitions

### `answer_explanation`

- Type: object
- Required: `items`
- Additional properties: `false`

| Field | Required | Type / Constraint |
| --- | --- | --- |
| `items` | yes | array |

### `answer_target`

- Type: object
- Required: `question_id`
- Additional properties: `false`

| Field | Required | Type / Constraint |
| --- | --- | --- |
| `item_id` | no | `$ref` #/$defs/non_empty_string |
| `question_id` | yes | `$ref` #/$defs/non_empty_string |

### `answer_value`

- Type: oneOf
- Required: _None._

_No direct properties._

### `distractor_analysis_item`

- Type: object
- Required: `label`, `analysis`
- Additional properties: `false`

| Field | Required | Type / Constraint |
| --- | --- | --- |
| `analysis` | yes | `$ref` #/$defs/non_empty_string |
| `label` | yes | `$ref` #/$defs/non_empty_string |

### `explanation_item`

- Type: object
- Required: `target`
- Additional properties: `false`

| Field | Required | Type / Constraint |
| --- | --- | --- |
| `distractor_analysis` | no | array |
| `reference_answers` | no | array |
| `scoring_rubric` | no | `$ref` #/$defs/scoring_rubric |
| `solution_explanation` | no | `$ref` #/$defs/non_empty_string |
| `standard_answers` | no | array |
| `target` | yes | `$ref` #/$defs/answer_target |

### `non_empty_string`

- Type: string
- Required: _None._

_No direct properties._

### `rubric_criterion`

- Type: object
- Required: `description`
- Additional properties: `false`

| Field | Required | Type / Constraint |
| --- | --- | --- |
| `description` | yes | `$ref` #/$defs/non_empty_string |
| `score` | no | number |

### `scoring_rubric`

- Type: object
- Required: _None._
- Additional properties: `false`

| Field | Required | Type / Constraint |
| --- | --- | --- |
| `criteria` | no | array |
| `notes` | no | `$ref` #/$defs/non_empty_string |
| `total_score` | no | number |
