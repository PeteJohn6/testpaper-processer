# AGENTS.md

## Purpose

This file is the entry point for code agents working in this repository. It lists the project's main modules and directs agents to their architecture documentation under `docs/`.

Module architecture documents describe domain responsibilities, design principles, model relationships, and storage and validation responsibilities. This file describes project navigation, editing workflows, and development checks.

## Database Toolkit

Use Prisma as the project's database toolkit.

Development and maintenance: [docs/prisma-rule.md](docs/prisma-rule.md).

## Modules

The project currently has two modules.

### Student Data Model

Defines student identity, name, nickname, and the corresponding database table.

Architecture and field definitions: [docs/student.md](docs/student.md).

### Question Data Model

Defines the domain models and database mappings for reusable questions, question containers, student markings and annotations, and student notes. Question types, shared components, and answer explanations are parts of this module, not separate modules.

Architecture: [docs/questions/architecture.md](docs/questions/architecture.md).

Relevant paths:

- `docs/questions/`: model design documents; question types are under `question-types/`, container types under `containers-types.md/`.
- `examples/questions/`: domain design examples; question content cases are under `question-type/`, container cases under `container-type/`.
- `schema/ir/`: machine-readable structure checks.
- `hack/`: development guard scripts.
- `tools/`: runtime JSON validation tools; usage and Schema entries are documented in [tools/README.md](tools/README.md).

## Working in a Module

1. Read the module architecture and relevant object or type documents before making changes.
2. Determine the intended domain rules from docs and examples, then synchronize IR and implementation. Follow the user's current instructions when adjusting design.
3. Keep field definitions, storage mappings, and constraints in the corresponding object documents. Examples contain domain data; Example-to-type mappings belong in the development guard; Schema entries are documented in the tool documentation.
4. Run the applicable development checks below before completing changes.
5. When adding a module, add its purpose and architecture link here; document its design under `docs/`.

## Development Checks

[IR guard](hack/check_ir.py) uses the checked-in examples to check IR against the design, and checks document links. Each example is validated independently by its mapped primitive type. It reports checked examples and validation errors. Errors produce a nonzero exit code.

```bash
uv run python hack/check_ir.py
```

Development guards belong in `hack/`; runtime tools belong in `tools/`. Tool parameters and usage belong in the tool documentation.
