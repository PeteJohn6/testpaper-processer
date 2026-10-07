"""Guard repository IR using the existing design examples and document links."""
from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path
from urllib.parse import unquote, urldefrag

from jsonschema.exceptions import SchemaError

if __package__ in (None, ''):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from tools.check_json import JsonValidator, QUESTION_TYPES, load_json

ROOT = Path(__file__).resolve().parents[1]
EXAMPLE_KINDS = {
    **{f'question-type/{kind}.json': kind for kind in QUESTION_TYPES if kind != 'short_answer'},
    'question.json': 'question',
    'question-type/question.json': 'question',
    'container.json': 'container',
    'container-type/exampaper.json': 'exam_paper',
    'question-type/exam_paper.json': 'exam_paper',
    'markings.json': 'marking',
    'annotations.json': 'annotation',
    'marking-annotation.json': 'marking_annotation',
    'note_after_doing.json': 'note',
    'note_pose_threat.json': 'note',
}


@dataclass
class GuardResult:
    checked: int = 0
    errors: list[str] = field(default_factory=list)


def markdown_anchors(text):
    return {re.sub(r'[^\w\-\s]', '', heading.lower()).replace(' ', '-')
            for heading in re.findall(r'^#+ (.+)$', text, re.M)}


def check_document_links(root):
    errors = []
    paths = [root / 'AGENTS.md', root / 'tools/README.md', *(root / 'docs/questions').rglob('*.md')]
    for path in paths:
        if not path.is_file():
            continue
        text = path.read_text(encoding='utf-8')
        if re.search(r'```json\s', text):
            errors.append(f'{path.relative_to(root)}: formal JSON examples belong in examples/')
        for target in re.findall(r'\[[^\]]+\]\(([^)]+)\)', text):
            if '://' in target:
                continue
            relative, anchor = urldefrag(target)
            destination = (path.parent / unquote(relative)).resolve() if relative else path
            if not destination.is_file():
                errors.append(f'{path.relative_to(root)}: broken link {target}')
            elif anchor and destination.suffix == '.md' and anchor not in markdown_anchors(destination.read_text(encoding='utf-8')):
                errors.append(f'{path.relative_to(root)}: broken anchor {target}')
    return errors


def check_ir(root=ROOT):
    root = Path(root).resolve()
    validator = JsonValidator(root / 'schema/ir')
    base = root / 'examples/questions'
    report = GuardResult()
    actual = {str(path.relative_to(base)) for path in base.rglob('*.json')}
    for relative in sorted(actual - set(EXAMPLE_KINDS)):
        report.errors.append(f'examples/questions/{relative}: missing IR entry mapping')
    for relative in sorted(set(EXAMPLE_KINDS) - actual):
        report.errors.append(f'examples/questions/{relative}: missing design example')
    for relative, kind in EXAMPLE_KINDS.items():
        if relative not in actual:
            continue
        try:
            data = load_json(base / relative)
        except (OSError, ValueError) as error:
            report.errors.append(f'examples/questions/{relative}: {error}')
            continue
        report.checked += 1
        result = validator.validate(kind, data)
        if result.issues:
            for issue in result.issues:
                report.errors.append(f'examples/questions/{relative}{issue.path}: [{issue.rule}] {issue.message}')
    report.errors.extend(check_document_links(root))
    return report


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=ROOT, help='Repository root')
    args = parser.parse_args(argv)
    try:
        report = check_ir(args.root)
    except (OSError, ValueError, LookupError, SchemaError) as error:
        print(f'IR guard error: {error}', file=sys.stderr)
        return 1
    for error in report.errors:
        print(f'ERROR {error}')
    print(f'IR guard: {report.checked} examples checked, {len(report.errors)} errors')
    return 1 if report.errors else 0


if __name__ == '__main__':
    raise SystemExit(main())
