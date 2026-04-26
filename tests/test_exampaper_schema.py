from pathlib import Path
import json
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]
SCHEMA_DIR = ROOT / "schema" / "IR"
EXAM_PAPER_SCHEMA = SCHEMA_DIR / "containers" / "exam_paper.schema.json"
QUESTION_SCHEMA = SCHEMA_DIR / "question.schema.json"
SCHEMAS = sorted(SCHEMA_DIR.rglob("*.schema.json"))
EXAMPLES = sorted((ROOT / "exmaple").glob("*.json"))


def run_check_jsonschema(*args: str) -> None:
    result = subprocess.run(
        [sys.executable, "-m", "check_jsonschema", *args],
        cwd=ROOT,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        check=False,
    )
    assert result.returncode == 0, result.stdout


def run_check_jsonschema_result(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, "-m", "check_jsonschema", *args],
        cwd=ROOT,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        check=False,
    )


def write_temp_json(tmp_path: Path, name: str, data: object) -> str:
    path = tmp_path / name
    path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    return str(path)


def test_ir_schemas_are_valid_json_schema() -> None:
    assert SCHEMAS, "expected IR schema files"
    run_check_jsonschema("--check-metaschema", *(str(path) for path in SCHEMAS))


def test_exampaper_examples_match_schema() -> None:
    assert EXAMPLES, "expected at least one exam paper example"
    run_check_jsonschema(
        "--schemafile",
        str(EXAM_PAPER_SCHEMA),
        "--base-uri",
        EXAM_PAPER_SCHEMA.as_uri(),
        *(str(path) for path in EXAMPLES),
    )


def test_standalone_question_item_matches_schema(tmp_path: Path) -> None:
    question = {
        "id": "q-single-choice-standalone",
        "type": "single_choice",
        "content": {
            "instruction": "Choose the best answer.",
            "stem": "Which option is correct?",
            "options": [
                {"label": "A", "content": "Option A"},
                {"label": "B", "content": "Option B"},
            ],
        },
    }

    run_check_jsonschema(
        "--schemafile",
        str(QUESTION_SCHEMA),
        "--base-uri",
        QUESTION_SCHEMA.as_uri(),
        write_temp_json(tmp_path, "question.json", question),
    )


def test_question_ref_instance_matches_schema(tmp_path: Path) -> None:
    paper = {
        "exam_paper": {
            "metadata": {"subject": "english"},
            "notices": [],
            "sections": [
                {
                    "title": "第一部分",
                    "subsections": [
                        {
                            "title": "第一节",
                            "questions": [
                                {
                                    "question_ref": "q-single-choice-1",
                                    "number": 1,
                                    "score": {"per_item": 1, "total": 1},
                                }
                            ],
                        }
                    ],
                }
            ],
        }
    }

    run_check_jsonschema(
        "--schemafile",
        str(EXAM_PAPER_SCHEMA),
        "--base-uri",
        EXAM_PAPER_SCHEMA.as_uri(),
        write_temp_json(tmp_path, "paper.json", paper),
    )


def test_legacy_inline_question_shape_is_rejected(tmp_path: Path) -> None:
    paper = {
        "exam_paper": {
            "metadata": {"subject": "english"},
            "notices": [],
            "sections": [
                {
                    "title": "第一部分",
                    "subsections": [
                        {
                            "title": "第一节",
                            "questions": [
                                {
                                    "type": "single_choice",
                                    "number": 1,
                                    "content": {
                                        "stem": "Choose the best answer.",
                                        "options": [
                                            {"label": "A", "content": "A"},
                                            {"label": "B", "content": "B"},
                                        ],
                                    },
                                }
                            ],
                        }
                    ],
                }
            ],
        }
    }

    result = run_check_jsonschema_result(
        "--schemafile",
        str(EXAM_PAPER_SCHEMA),
        "--base-uri",
        EXAM_PAPER_SCHEMA.as_uri(),
        write_temp_json(tmp_path, "legacy-paper.json", paper),
    )
    assert result.returncode != 0, result.stdout
