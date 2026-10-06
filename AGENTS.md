# AGENTS.md

## Purpose

This file is the entry point for code agents working in this repository. It lists the project's main modules and directs agents to their architecture documentation under `docs/`.

Module architecture documents describe responsibilities, design principles, asset organization, validation, and editing workflows. Keep those details in the corresponding architecture document rather than duplicating them here.

## Database Toolkit

Use Prisma as the project's database toolkit.

## Modules

The project currently has one module.

### Question Data Model

Defines the domain models and database mappings for reusable questions, question containers, student markings and annotations, and student notes. Question types, shared components, and answer explanations are parts of this module, not separate modules.

Architecture: [docs/questions/architecture.md](docs/questions/architecture.md).

Relevant paths:

- `docs/questions/`: model design documents.
- `examples/questions/`: design examples.
- `schema/ir/`: machine-readable structure checks.
- `tests/`: automated checks that reuse design examples.
- `tools/`: deterministic example validation.

## Working in a Module

1. Read the module's architecture document before making changes.
2. Use that document to locate the relevant design, examples, implementation, and checks.
3. Follow the user's current instructions when they change an existing architecture rule.
4. When adding a module, add its purpose and architecture link here; document its details under `docs/`.
