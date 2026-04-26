from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
SCHEMA_DIR = ROOT / "schema" / "ir"
DOCS_DIR = ROOT / "docs" / "generated"
COMMAND = "uv run python tools/generate_schema_docs.py"


def load_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def type_name(schema: dict[str, Any]) -> str:
    if "$ref" in schema:
        return f"`$ref` {schema['$ref']}"
    if "const" in schema:
        return f"`const` {json.dumps(schema['const'], ensure_ascii=False)}"
    if "enum" in schema:
        return "`enum` " + ", ".join(json.dumps(item, ensure_ascii=False) for item in schema["enum"])
    for keyword in ("oneOf", "anyOf", "allOf"):
        if keyword in schema:
            return keyword
    value = schema.get("type")
    if isinstance(value, list):
        return " / ".join(value)
    if isinstance(value, str):
        return value
    return "unspecified"


def bullet_list(values: list[str]) -> str:
    if not values:
        return "_None._\n"
    return "\n".join(f"- `{value}`" for value in values) + "\n"


def render_properties(schema: dict[str, Any]) -> list[str]:
    properties = schema.get("properties")
    if not isinstance(properties, dict):
        return ["_No direct properties._", ""]

    required = set(schema.get("required", []))
    lines = ["| Field | Required | Type / Constraint |", "| --- | --- | --- |"]
    for name, definition in sorted(properties.items()):
        if not isinstance(definition, dict):
            definition = {}
        lines.append(f"| `{name}` | {'yes' if name in required else 'no'} | {type_name(definition)} |")
    lines.append("")
    return lines


def render_defs(schema: dict[str, Any]) -> list[str]:
    defs = schema.get("$defs")
    if not isinstance(defs, dict):
        return ["_No `$defs`._", ""]

    lines: list[str] = []
    for name, definition in sorted(defs.items()):
        if not isinstance(definition, dict):
            definition = {}
        lines.extend([f"### `{name}`", "", f"- Type: {type_name(definition)}"])
        required = definition.get("required", [])
        if isinstance(required, list):
            lines.append(f"- Required: {', '.join(f'`{item}`' for item in required) if required else '_None._'}")
        if "additionalProperties" in definition:
            lines.append(f"- Additional properties: `{json.dumps(definition['additionalProperties'])}`")
        lines.extend(["", *render_properties(definition)])
    return lines


def render_schema_doc(schema_path: Path) -> str:
    schema = load_json(schema_path)
    source = schema_path.relative_to(ROOT).as_posix()
    title = schema.get("title") or schema_path.name
    description = schema.get("description")
    required = schema.get("required", [])

    lines = [
        "<!-- Generated from JSON Schema. Do not edit directly. -->",
        f"<!-- Source: {source} -->",
        f"<!-- Regenerate: {COMMAND} -->",
        "",
        f"# {title}",
        "",
        f"- Source: `{source}`",
        f"- Root type: {type_name(schema)}",
        f"- Required: {', '.join(f'`{item}`' for item in required) if required else '_None._'}",
    ]
    if description:
        lines.extend(["", str(description)])
    lines.extend(["", "## Properties", "", *render_properties(schema), "## Definitions", "", *render_defs(schema)])
    return "\n".join(lines).rstrip() + "\n"


def doc_path_for(schema_path: Path) -> Path:
    relative = schema_path.relative_to(SCHEMA_DIR)
    return DOCS_DIR / relative.with_suffix(".md")


def generate() -> dict[Path, str]:
    return {doc_path_for(path): render_schema_doc(path) for path in sorted(SCHEMA_DIR.rglob("*.schema.json"))}


def write_docs(rendered: dict[Path, str]) -> None:
    DOCS_DIR.mkdir(parents=True, exist_ok=True)
    for stale in sorted(DOCS_DIR.rglob("*.schema.md")):
        if stale not in rendered:
            stale.unlink()
    for path, content in rendered.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")


def check_docs(rendered: dict[Path, str]) -> int:
    problems: list[str] = []
    existing = set(DOCS_DIR.rglob("*.schema.md")) if DOCS_DIR.exists() else set()
    expected = set(rendered)

    for path in sorted(expected):
        if not path.exists():
            problems.append(f"missing generated doc: {path.relative_to(ROOT)}")
            continue
        actual = path.read_text(encoding="utf-8")
        if actual != rendered[path]:
            problems.append(f"outdated generated doc: {path.relative_to(ROOT)}")

    for path in sorted(existing - expected):
        problems.append(f"stale generated doc: {path.relative_to(ROOT)}")

    if problems:
        print("\n".join(problems))
        print(f"\nRun `{COMMAND}` to update generated docs.")
        return 1
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate Markdown docs from IR JSON Schemas.")
    parser.add_argument("--check", action="store_true", help="Fail if generated docs are missing or stale.")
    args = parser.parse_args()

    rendered = generate()
    if not rendered:
        print(f"no schema files found under {SCHEMA_DIR.relative_to(ROOT)}", file=sys.stderr)
        return 1
    if args.check:
        return check_docs(rendered)
    write_docs(rendered)
    print(f"Generated {len(rendered)} schema docs.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
