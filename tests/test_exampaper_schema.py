from pathlib import Path
import json
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]
SCHEMA_DIR = ROOT / "schema" / "ir"
EXAM_PAPER_SCHEMA = SCHEMA_DIR / "containers" / "exam_paper.schema.json"
QUESTION_SCHEMA = SCHEMA_DIR / "question" / "question.schema.json"
ANSWER_EXPLANATION_SCHEMA = SCHEMA_DIR / "question" / "question_answer_explanation.schema.json"
LANGUAGE_ANALYSIS_SCHEMA = SCHEMA_DIR / "question" / "question_language_analysis.schema.json"
SCHEMAS = sorted(SCHEMA_DIR.rglob("*.schema.json"))
EXAM_PAPER_EXAMPLES = sorted((ROOT / "examples").glob("exampaper*.json"))
ANSWER_EXPLANATION_EXAMPLES = sorted((ROOT / "examples").glob("answer_explanation*.json"))
LANGUAGE_ANALYSIS_EXAMPLES = sorted((ROOT / "examples").glob("language_analysis*.json"))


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


def run_project_command(*args: str) -> None:
    result = subprocess.run(
        [sys.executable, *args],
        cwd=ROOT,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        check=False,
    )
    assert result.returncode == 0, result.stdout


def write_temp_json(tmp_path: Path, name: str, data: object) -> str:
    path = tmp_path / name
    path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    return str(path)


def test_ir_schemas_are_valid_json_schema() -> None:
    assert SCHEMAS, "expected IR schema files"
    run_check_jsonschema("--check-metaschema", *(str(path) for path in SCHEMAS))


def test_fixture_validation_tool() -> None:
    run_project_command("tools/validate_fixtures.py")


def test_generated_schema_docs_are_current() -> None:
    run_project_command("tools/generate_schema_docs.py", "--check")


def test_exampaper_examples_match_schema() -> None:
    assert EXAM_PAPER_EXAMPLES, "expected at least one exam paper example"
    run_check_jsonschema(
        "--schemafile",
        str(EXAM_PAPER_SCHEMA),
        "--base-uri",
        EXAM_PAPER_SCHEMA.as_uri(),
        *(str(path) for path in EXAM_PAPER_EXAMPLES),
    )


def test_answer_explanation_examples_match_schema() -> None:
    assert ANSWER_EXPLANATION_EXAMPLES, "expected at least one answer explanation example"
    run_check_jsonschema(
        "--schemafile",
        str(ANSWER_EXPLANATION_SCHEMA),
        "--base-uri",
        ANSWER_EXPLANATION_SCHEMA.as_uri(),
        *(str(path) for path in ANSWER_EXPLANATION_EXAMPLES),
    )


def test_language_analysis_examples_match_schema() -> None:
    assert LANGUAGE_ANALYSIS_EXAMPLES, "expected at least one language analysis example"
    run_check_jsonschema(
        "--schemafile",
        str(LANGUAGE_ANALYSIS_SCHEMA),
        "--base-uri",
        LANGUAGE_ANALYSIS_SCHEMA.as_uri(),
        *(str(path) for path in LANGUAGE_ANALYSIS_EXAMPLES),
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


def test_source_based_single_choice_question_item_matches_schema(tmp_path: Path) -> None:
    question = {
        "id": "q-source-based-single-choice-standalone",
        "type": "source_based_single_choice",
        "content": {
            "instruction": "Read the material and choose the best answer.",
            "source_material": {
                "id": "src-campus-notice",
                "text": "The library will close at 5 pm during the winter break.",
            },
            "items": [
                {
                    "id": "q1",
                    "stem": "When will the library close?",
                    "options": [
                        {"label": "A", "content": "At 4 pm."},
                        {"label": "B", "content": "At 5 pm."},
                    ],
                }
            ],
        },
    }

    run_check_jsonschema(
        "--schemafile",
        str(QUESTION_SCHEMA),
        "--base-uri",
        QUESTION_SCHEMA.as_uri(),
        write_temp_json(tmp_path, "source-based-question.json", question),
    )


def test_legacy_source_based_single_choice_name_is_rejected(tmp_path: Path) -> None:
    question = {
        "id": "q-source-based-single-choice-legacy-name",
        "type": "reading" + "_single_choice",
        "content": {
            "source_material": {
                "id": "src-short-reading",
                "text": "A short reading passage for legacy-name validation.",
            },
            "items": [
                {
                    "id": "q1",
                    "stem": "What is this passage for?",
                    "options": [
                        {"label": "A", "content": "Validation."},
                        {"label": "B", "content": "Scoring."},
                    ],
                }
            ],
        },
    }

    result = run_check_jsonschema_result(
        "--schemafile",
        str(QUESTION_SCHEMA),
        "--base-uri",
        QUESTION_SCHEMA.as_uri(),
        write_temp_json(tmp_path, "legacy-source-based-question.json", question),
    )
    assert result.returncode != 0, result.stdout


def test_question_id_instance_matches_schema(tmp_path: Path) -> None:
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
                                    "question_id": "q-single-choice-1",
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


def test_source_based_single_choice_group_instance_uses_numbers(tmp_path: Path) -> None:
    paper = {
        "exam_paper": {
            "metadata": {"subject": "english"},
            "notices": [],
            "sections": [
                {
                    "title": "第一部分",
                    "subsections": [
                        {
                            "title": "第二节",
                            "questions": [
                                {
                                    "question_id": "q-listening-8-10",
                                    "question_item": {
                                        "id": "q-listening-8-10",
                                        "type": "source_based_single_choice",
                                        "content": {
                                            "instruction": "听第7段录音，回答第8至10题。",
                                            "source_material": {
                                                "id": "src-listening-7",
                                                "text": "试卷图片未提供听力原文；该题组来源为第7段录音。",
                                            },
                                            "items": [
                                                {
                                                    "id": "q8",
                                                    "stem": "What is the man doing right now?",
                                                    "options": [
                                                        {"label": "A", "content": "Decorating his office."},
                                                        {"label": "B", "content": "Buying furniture."},
                                                    ],
                                                },
                                                {
                                                    "id": "q9",
                                                    "stem": "What is the man's friend expert in?",
                                                    "options": [
                                                        {"label": "A", "content": "Design."},
                                                        {"label": "B", "content": "Management."},
                                                    ],
                                                },
                                                {
                                                    "id": "q10",
                                                    "stem": "How does the man sound?",
                                                    "options": [
                                                        {"label": "A", "content": "Respectful."},
                                                        {"label": "B", "content": "Encouraging."},
                                                    ],
                                                },
                                            ],
                                        },
                                    },
                                    "numbers": [8, 9, 10],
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
        write_temp_json(tmp_path, "source-based-group-paper.json", paper),
    )


def test_inline_question_instance_matches_schema(tmp_path: Path) -> None:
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
                                    "question_id": "q-single-choice-inline",
                                    "question_item": {
                                        "id": "q-single-choice-inline",
                                        "type": "single_choice",
                                        "content": {
                                            "stem": "Choose the best answer.",
                                            "options": [
                                                {"label": "A", "content": "A"},
                                                {"label": "B", "content": "B"},
                                            ],
                                        },
                                    },
                                    "number": 1,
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
        write_temp_json(tmp_path, "inline-paper.json", paper),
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


def test_legacy_question_ref_instance_is_rejected(tmp_path: Path) -> None:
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
        write_temp_json(tmp_path, "legacy-ref-paper.json", paper),
    )
    assert result.returncode != 0, result.stdout


def test_answer_explanation_rejects_embedded_question_content(tmp_path: Path) -> None:
    answer_explanation = {
        "answer_explanation": {
            "items": [
                {
                    "target": {"question_id": "q-single-choice-1"},
                    "standard_answers": ["A"],
                    "stem": "Which option is correct?",
                }
            ]
        }
    }

    result = run_check_jsonschema_result(
        "--schemafile",
        str(ANSWER_EXPLANATION_SCHEMA),
        "--base-uri",
        ANSWER_EXPLANATION_SCHEMA.as_uri(),
        write_temp_json(tmp_path, "bad-answer-explanation.json", answer_explanation),
    )
    assert result.returncode != 0, result.stdout


def test_language_analysis_rejects_question_binding(tmp_path: Path) -> None:
    language_analysis = {
        "language_analysis": {
            "entries": [
                {
                    "type": "key_vocabulary",
                    "target": {
                        "source_id": "src-expedition-entomology",
                        "fragment_id": "s1",
                    },
                    "term": "expedition",
                    "explanation": "A journey made for a particular purpose.",
                    "question_type": "source_based_single_choice",
                }
            ]
        }
    }

    result = run_check_jsonschema_result(
        "--schemafile",
        str(LANGUAGE_ANALYSIS_SCHEMA),
        "--base-uri",
        LANGUAGE_ANALYSIS_SCHEMA.as_uri(),
        write_temp_json(tmp_path, "bad-language-analysis.json", language_analysis),
    )
    assert result.returncode != 0, result.stdout


def test_language_analysis_requires_fragment_target(tmp_path: Path) -> None:
    language_analysis = {
        "language_analysis": {
            "entries": [
                {
                    "type": "key_phrase",
                    "target": {"source_id": "src-expedition-entomology"},
                    "phrase": "be designed for",
                    "explanation": "To be made for a particular purpose.",
                }
            ]
        }
    }

    result = run_check_jsonschema_result(
        "--schemafile",
        str(LANGUAGE_ANALYSIS_SCHEMA),
        "--base-uri",
        LANGUAGE_ANALYSIS_SCHEMA.as_uri(),
        write_temp_json(tmp_path, "missing-fragment-language-analysis.json", language_analysis),
    )
    assert result.returncode != 0, result.stdout
