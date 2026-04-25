from pathlib import Path
import subprocess


ROOT = Path(__file__).resolve().parents[1]
SCHEMA_DIR = ROOT / "schema" / "IR" / "exampaper"
SCHEMA = SCHEMA_DIR / "exampaper.schema.json"
SCHEMAS = sorted(SCHEMA_DIR.rglob("*.schema.json"))
EXAMPLES = sorted((ROOT / "exmaple").glob("*.json"))


def run_check_jsonschema(*args: str) -> None:
    result = subprocess.run(
        ["check-jsonschema", *args],
        cwd=ROOT,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        check=False,
    )
    assert result.returncode == 0, result.stdout


def test_exampaper_schemas_are_valid_json_schema() -> None:
    assert SCHEMAS, "expected exampaper schema files"
    run_check_jsonschema("--check-metaschema", *(str(path) for path in SCHEMAS))


def test_exampaper_examples_match_schema() -> None:
    assert EXAMPLES, "expected at least one exam paper example"
    run_check_jsonschema("--schemafile", str(SCHEMA), *(str(path) for path in EXAMPLES))
