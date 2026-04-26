# AGENTS.md

## Purpose

This file is the entry point for code agents working in this repository.

It defines the project’s core working rules, source-of-truth policy, repository navigation, and the expected editing workflow.

Detailed architecture, modeling rationale, schema design principles, and long-form explanations should live in `docs/architecture.md`. More specific domain design notes should live under `docs/design/`.

## Project Goal

This project defines and maintains a Question IR for English exam questions, together with container structures such as `exam_paper`.

The IR is intended to be:

* machine-processable
* schema-validated
* reusable across question types
* suitable for gradual implementation in processors, converters, renderers, and downstream formats

Typical downstream targets may include Markdown, Docx, HTML, teaching materials, question banks, answer explanations, and language-analysis outputs.

---

## Source of Truth

JSON Schema files under the schema IR directory are the canonical source of truth for IR structures.

Current repository path:

```text
schema/ir/
```

If the project later migrates to:

```text
schemas/ir/
```

then update this file, tests, tools, `$ref` paths, and documentation references consistently.

JSON Schema owns field-level structure, including:

* field names
* field types
* required fields
* enum values
* `oneOf` / `anyOf` / `allOf`
* `$ref` relationships
* array item definitions
* `additionalProperties`
* validation constraints

Do not treat Markdown design docs as authoritative for field-level schema definitions.

---

## Documentation Policy

`docs/design/` contains human-written design documentation.

Use it for:

* domain concepts
* modeling intent
* naming rationale
* design trade-offs
* unresolved questions
* architecture notes
* future extension notes

Do not manually duplicate full field tables, required-field lists, enum lists, or schema constraints in design docs. Those should be generated from JSON Schema.

`docs/generated/` is reserved for generated documentation derived from JSON Schema.

Generated docs may include:

* structure trees
* field tables
* required-field summaries
* enum summaries
* `$ref` relationships
* constraint summaries

Do not edit generated docs directly.

---

## Examples and Fixtures

`examples/` contains preview JSON files.

Examples help developers and agents understand the approximate shape of IR data. They are not the primary validation authority.

`fixtures/` contains manually maintained validation assets.

Recommended structure:

```text
fixtures/
├── valid/
└── invalid/
```

`fixtures/valid/` should contain realistic JSON files expected to pass validation.

`fixtures/invalid/` should contain JSON files expected to fail validation.

Fixtures are more important than generated examples for validating real IR behavior.

---

## Repository Navigation

Current high-level layout:

```text
.
├── AGENTS.md
├── docs/
│   ├── design/
│   └── generated/
├── examples/
├── fixtures/
├── schema/
│   └── ir/
├── tests/
├── pyproject.toml
└── uv.lock
```

Important paths:

```text
schema/ir/                 canonical JSON Schema IR definitions
schema/ir/containers/      container-level schemas, such as exam_paper
schema/ir/question/        question-level schemas and shared components
schema/ir/question/question-types/  specific question-type schemas

docs/design/               human-written design docs
docs/generated/            generated schema docs

examples/                  preview JSON examples
fixtures/valid/            JSON fixtures expected to pass validation
fixtures/invalid/          JSON fixtures expected to fail validation

tests/                     automated tests
```

---

## Editing Workflow

When changing IR structure, follow this order:

1. Update the relevant JSON Schema under `schema/ir/`.
2. Update or add fixtures under `fixtures/valid/` and `fixtures/invalid/`.
3. Update examples if they are affected.
4. Regenerate generated docs if generation tooling exists.
5. Regenerate generated examples if generation tooling exists.
6. Run tests.

Do not make schema changes without considering fixture coverage.

Do not edit generated files directly.

---

## Conflict Resolution

If `docs/design/` conflicts with JSON Schema, trust JSON Schema.

If `docs/generated/` conflicts with JSON Schema, regenerate generated docs.

If `examples/` conflicts with JSON Schema, either update the example or move it into `fixtures/invalid/` if it represents an invalid case.

If `fixtures/valid/` fails validation, decide whether the schema is too strict or the fixture is outdated.

If `fixtures/invalid/` passes validation, decide whether the schema is too loose or the invalid fixture no longer represents an invalid case.

---

## uv Workflow

This is a uv-managed Python project.

Prefer running commands through `uv run`.

Common commands:

```bash
uv run pytest
```

When tool scripts exist, prefer commands such as:

```bash
uv run python tools/validate_fixtures.py
uv run python tools/generate_schema_docs.py
uv run pytest
```

Do not edit `uv.lock` manually. Dependency changes should go through `uv`.

---

## Agent Rules

1. Read this file before modifying schemas, docs, examples, fixtures, or tests.
2. Treat JSON Schema under `schema/ir/` as the canonical IR definition.
3. Do not treat Markdown design docs as field-level schema truth.
4. Do not manually edit generated files.
5. Keep schema, fixtures, examples, generated docs, and tests consistent.
6. Prefer small, focused changes.
7. Preserve existing naming conventions unless a rename is explicitly requested.
8. When renaming fields or paths, update schemas, `$ref` references, fixtures, examples, generated docs, tests, and docs together.
9. When adding a new question type, update the corresponding schema, fixtures, examples, generated docs, tests, and design notes if needed.
10. If unsure whether a conflict means the schema is wrong or a fixture is stale, make the smallest consistent change and state the assumption.

---

## Architecture References

Long-form project architecture should be documented outside this file.

Recommended locations:

```text
docs/architecture.md                       overall architecture and design principles
docs/design/question.md                    question IR overview
docs/design/containers/exam_paper.md       exam_paper container notes
docs/design/question/components.md         shared question components
docs/design/question/question-types/       specific question-type design notes
```

`AGENTS.md` should remain short enough to function as an agent-facing navigation and rule file.

---

## Summary

The core rule is:

```text
Do not maintain field-level structure in two places.
```

JSON Schema owns structure.

Markdown explains design.

Generated docs visualize schema.

Examples preview data shape.

Fixtures validate real scenarios.

Tests prevent drift.
