"""Check a supplied domain JSON instance by its primitive kind."""
from __future__ import annotations

import argparse
import json
import sys
import re
from dataclasses import asdict, dataclass, field
from decimal import Decimal
from pathlib import Path
from urllib.parse import unquote, urldefrag, urljoin

from jsonschema import Draft202012Validator, FormatChecker
from jsonschema.exceptions import SchemaError
from referencing import Registry, Resource

SCHEMA_ROOT = Path(__file__).resolve().parents[1] / 'schema/ir'
QUESTION_TYPES = (
    'single_choice', 'source_based_single_choice', 'blank_choice',
    'shared_option_gap_filling', 'grammar_gap', 'short_answer', 'writing',
)
SCHEMAS = {
    'question': 'question/question.schema.json',
    'container': 'containers/container.schema.json',
    'exam_paper': 'containers/exam_paper.schema.json',
    'marking': 'question/marking.schema.json',
    'annotation': 'question/annotation.schema.json',
    'marking_annotation': 'question/marking_annotation.schema.json',
    'note': 'question/note.schema.json',
    'answer_explanation': 'question/question_answer_explanation.schema.json',
    **{kind: f'question/question-types/{kind}.schema.json' for kind in QUESTION_TYPES},
}


def load_json(path: Path):
    def reject_constant(value):
        raise ValueError(f'Invalid JSON constant: {value}')
    return json.loads(path.read_text(encoding='utf-8'), parse_constant=reject_constant)


def pointer(data, path):
    if path == '':
        return data
    if not path.startswith('/') or re.search(r'~(?![01])', path):
        raise ValueError(f'Invalid JSON Pointer: {path}')
    for part in path[1:].split('/'):
        part = part.replace('~1', '/').replace('~0', '~')
        if isinstance(data, list):
            if not re.fullmatch(r'0|[1-9][0-9]*', part):
                raise ValueError(f'Invalid array index: {part}')
            data = data[int(part)]
        else:
            data = data[part]
    return data


def location(parts):
    return ''.join('/' + str(p).replace('~', '~0').replace('/', '~1') for p in parts)


@dataclass(frozen=True)
class Issue:
    rule: str
    path: str
    message: str


@dataclass
class ValidationResult:
    issues: list[Issue] = field(default_factory=list)

    @property
    def status(self):
        return 'invalid' if self.issues else 'valid'

    @property
    def exit_code(self):
        return 1 if self.issues else 0


class JsonValidator:
    """Load local schemas once and reuse validators for incoming instances."""

    def __init__(self, schema_root=SCHEMA_ROOT):
        self.schema_root = Path(schema_root).resolve()
        self.schemas = {}
        self.registry = Registry()
        self.validators = {}
        for path in sorted(self.schema_root.rglob('*.json')):
            schema = load_json(path)
            Draft202012Validator.check_schema(schema)
            self.schemas[path.as_uri()] = schema
            self.registry = self.registry.with_resource(path.as_uri(), Resource.from_contents(schema))
        if not self.schemas:
            raise ValueError(f'No schemas found: {self.schema_root}')
        self.check_references()
        for kind, relative in SCHEMAS.items():
            uri = (self.schema_root / relative).as_uri()
            if uri not in self.schemas:
                raise ValueError(f'Missing schema for {kind}: {relative}')
            self.validators[kind] = Draft202012Validator(
                {'$ref': uri}, registry=self.registry, format_checker=FormatChecker())

    def check_references(self):
        def walk(node, base):
            if isinstance(node, dict):
                base = urljoin(base, node.get('$id', ''))
                if '$ref' in node:
                    uri, fragment = urldefrag(urljoin(base, node['$ref']))
                    if uri not in self.schemas:
                        raise ValueError(f'Unregistered local schema reference: {uri}')
                    if fragment:
                        pointer(self.schemas[uri], unquote(fragment))
                for value in node.values():
                    walk(value, base)
            elif isinstance(node, list):
                for value in node:
                    walk(value, base)
        for uri, schema in self.schemas.items():
            walk(schema, uri)

    def validate(self, kind, data):
        if kind not in self.validators:
            raise ValueError(f'Unknown instance kind: {kind}')
        result = ValidationResult([
            Issue(f'schema.{error.validator}', location(error.absolute_path), error.message)
            for error in self.validators[kind].iter_errors(data)
        ])
        if result.issues:
            return result

        def bad(rule, path, message):
            result.issues.append(Issue(rule, path, message))

        if kind == 'question' or kind in QUESTION_TYPES:
            question = data if kind == 'question' else {'type': kind, 'content': data}
            question_issues(question, bad, '/content' if kind == 'question' else '')
        elif kind == 'note':
            ids = [sense['id'] for sense in data['senses']]
            if len(ids) != len(set(ids)):
                bad('note.unique-sense-ids', '/senses', 'Sense IDs must be unique within a note')
        elif kind in {'marking', 'annotation'}:
            fragment_issues(data, kind, bad, '')
        elif kind == 'marking_annotation':
            for entry_kind in ('marking', 'annotation'):
                for i, entry in enumerate(data[entry_kind]):
                    fragment_issues(entry, entry_kind, bad, f'/{entry_kind}/{i}')
        elif kind in {'container', 'exam_paper'}:
            key = 'content' if kind == 'container' else 'exam_paper'
            for i, section in enumerate(data[key]['sections']):
                for j, sub in enumerate(section['subsections']):
                    path = f'/{key}/sections/{i}/subsections/{j}/score'
                    score = sub.get('score')
                    if score is not None:
                        score_issues(score, bad, path)
                        if 'items' in score and len(set(sub['questions'])) != len(sub['questions']):
                            bad('score.duplicate-questions', path + '/items', 'Nonuniform scoring requires distinct question references')
                        for k, item in enumerate(score.get('items', [])):
                            if item['question_id'] not in sub['questions']:
                                bad('score.question', f'{path}/items/{k}/question_id', 'Scored question must occur in this subsection')
        elif kind == 'answer_explanation':
            for i, item in enumerate(data['answer_explanation']['items']):
                rubric = item.get('scoring_rubric', {})
                criteria = rubric.get('criteria')
                if criteria and 'total_score' in rubric and all('score' in x for x in criteria):
                    if sum(decimal(x['score']) for x in criteria) != decimal(rubric['total_score']):
                        bad('score.rubric', f'/answer_explanation/items/{i}/scoring_rubric', 'Rubric scores must sum to total_score')
        return result


def decimal(value):
    return Decimal(str(value))


def answer_point_ids(question):
    items = question['content'].get('items')
    if items is None:
        return [None]
    return items if question['type'] == 'shared_option_gap_filling' else [x['id'] for x in items]


def question_issues(question, bad, path):
    content = question['content']
    ids = answer_point_ids(question)
    if len(set(ids)) != len(ids):
        bad('question.unique-item-ids', path + '/items', 'Answer-point IDs must be unique')
    if question['type'] in {'blank_choice', 'shared_option_gap_filling', 'grammar_gap'}:
        markers = re.findall(r'\{\{blank:([^}]+)\}\}', content['source_material']['text'])
        if markers != ids:
            bad('question.blank-markers', path + '/source_material/text', 'Blank markers must match ordered answer-point IDs')

    groups = [(path + '/' + key, content[key]) for key in ('options', 'option_bank') if key in content]
    groups.extend((f'{path}/items/{i}/options', item['options'])
                  for i, item in enumerate(content.get('items', []))
                  if isinstance(item, dict) and 'options' in item)
    for group_path, options in groups:
        labels = [option['label'] for option in options]
        if len(labels) != len(set(labels)):
            bad('options.unique-labels', group_path, 'Option labels must be unique within a group')
    wc = content.get('answer_constraints', {}).get('word_count', {})
    if wc.get('min', 0) > wc.get('max', float('inf')):
        bad('writing.word-count', path + '/answer_constraints/word_count', 'Minimum word count must not exceed maximum')
    paragraphs = [x['paragraph_no'] for x in content.get('continuation_prompts', [])]
    if len(set(paragraphs)) != len(paragraphs):
        bad('writing.unique-paragraphs', path + '/continuation_prompts', 'Paragraph numbers must be unique')


def score_issues(score, bad, path):
    if 'items' in score:
        actual = [(item['question_id'], item.get('item_id')) for item in score['items']]
        if len(set(actual)) != len(actual):
            bad('score.targets', path + '/items', 'Score targets must be unique')
        if sum(decimal(x['score']) for x in score['items']) != decimal(score['total']):
            bad('score.total', path, 'Item scores must sum to total')


def fragment_issues(entry, kind, bad, path):
    key = 'selection' if kind == 'marking' else 'match'
    previous = -1
    for i, fragment in enumerate(entry.get(key, [])):
        start = unique_match(entry['context'], fragment)
        fragment_path = f'{path}/{key}/{i}'
        if start is None:
            bad('text.fragment', fragment_path, 'Fragment must match exactly once in context')
            continue
        if start <= previous:
            bad('text.ordered-disjoint-nonadjacent', fragment_path, 'Fragments must be ordered, separated and nonoverlapping')
        previous = start + len(fragment)


def unique_match(text, fragment):
    if not fragment:
        return None
    start = text.find(fragment)
    return None if start < 0 or text.find(fragment, start + 1) >= 0 else start


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', help='JSON file, or - for stdin')
    parser.add_argument('--kind', required=True, choices=sorted(SCHEMAS))
    parser.add_argument('--schema-root', type=Path, default=SCHEMA_ROOT)
    parser.add_argument('--format', choices=('text', 'json'), default='text')
    args = parser.parse_args(argv)
    try:
        if args.input == '-':
            def reject_constant(value):
                raise ValueError(f'Invalid JSON constant: {value}')
            data = json.loads(sys.stdin.read(), parse_constant=reject_constant)
        else:
            data = load_json(Path(args.input))
        validator = JsonValidator(args.schema_root)
        result = validator.validate(args.kind, data)
    except (OSError, ValueError, LookupError, SchemaError) as error:
        if args.format == 'json':
            print(json.dumps({'status': 'error', 'message': str(error)}, ensure_ascii=False))
        else:
            print(f'error: {error}', file=sys.stderr)
        return 2
    if args.format == 'json':
        print(json.dumps({'status': result.status, 'issues': [asdict(x) for x in result.issues]}, ensure_ascii=False))
    else:
        print(f'{args.input}: {result.status}')
        for issue in result.issues:
            print(f'  error {issue.path or "/"} [{issue.rule}] {issue.message}')
    return result.exit_code


if __name__ == '__main__':
    raise SystemExit(main())
