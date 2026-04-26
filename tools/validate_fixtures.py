from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
FIXTURES_DIR = ROOT / "fixtures"

SCHEMA_MAP = {
    "exam_paper": ROOT / "schema" / "ir" / "containers" / "exam_paper.schema.json",
    "question": ROOT / "schema" / "ir" / "question" / "question.schema.json",
    "answer_explanation": ROOT
    / "schema"
    / "ir"
    / "question"
    / "question_answer_explanation.schema.json",
    "language_analysis": ROOT
    / "schema"
    / "ir"
    / "question"
    / "question_language_analysis.schema.json",
}


def json_files(path: Path) -> list[Path]:
    if not path.exists():
        return []
    return sorted(path.rglob("*.json"))


def run_check(schema: Path, files: list[Path]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [
            sys.executable,
            "-m",
            "check_jsonschema",
            "--schemafile",
            str(schema),
            "--base-uri",
            schema.as_uri(),
            *(str(path) for path in files),
        ],
        cwd=ROOT,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        check=False,
    )


def validate_group(kind: str, name: str, schema: Path, files: list[Path]) -> list[str]:
    if not files:
        return []

    if kind == "invalid":
        failures: list[str] = []
        for path in files:
            result = run_check(schema, [path])
            if result.returncode == 0:
                failures.append(f"fixture should fail but passed: {path.relative_to(ROOT)}")
        return failures

    result = run_check(schema, files)
    if result.returncode != 0:
        return [f"fixtures/{kind}/{name} should pass:\n{result.stdout}"]
    return []


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate fixture JSON files against IR schemas.")
    parser.parse_args()

    failures: list[str] = []
    for name, schema in SCHEMA_MAP.items():
        if not schema.exists():
            failures.append(f"missing schema for {name}: {schema.relative_to(ROOT)}")
            continue
        for kind in ("valid", "invalid"):
            files = json_files(FIXTURES_DIR / kind / name)
            failures.extend(validate_group(kind, name, schema, files))

    if failures:
        print("\n\n".join(failures))
        return 1

    print("Fixture validation completed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
