"""Shared deterministic checks for design examples; no model judge is enabled."""
from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import urldefrag, urljoin, unquote

from jsonschema import Draft202012Validator, FormatChecker
from referencing import Registry, Resource

ROOT = Path(__file__).resolve().parents[1]
TOKENIZER = 'tests.regex-english-v1'


def tokenize_regex_english_v1(text: str) -> list[re.Match[str]]:
    """Registered test tokenizer; preserve original character offsets."""
    return list(re.finditer(r"\{\{blank:[^}\s]+\}\}|[A-Za-z]+(?:'[A-Za-z]+)*|[0-9]+|[^\s]", text))


def pointer(data, path):
    if path == '':
        return data
    if not isinstance(path, str) or not path.startswith('/') or re.search(r'~(?![01])', path):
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
    path: str = ''


def load(path):
    return json.loads(path.read_text(encoding='utf-8'))


def repo_path(root, relative):
    if not isinstance(relative, str) or Path(relative).is_absolute():
        raise ValueError(f'Expected repository-relative path: {relative!r}')
    path = (root / relative).resolve()
    if not path.is_relative_to(root.resolve()) or not path.is_file():
        raise ValueError(f'Missing or escaping repository path: {relative}')
    return path


def make_registry(root):
    registry = Registry()
    schemas = {}
    for path in sorted((root / 'schema/ir').rglob('*.json')):
        data = load(path)
        Draft202012Validator.check_schema(data)
        schemas[path.as_uri()] = data
        registry = registry.with_resource(path.as_uri(), Resource.from_contents(data))
    # Validate references even if no example exercises that branch. Never fetch remote refs.
    def refs(node, base):
        if isinstance(node, dict):
            base = urljoin(base, node.get('$id', ''))
            if '$ref' in node:
                uri, fragment = urldefrag(urljoin(base, node['$ref']))
                if uri not in schemas:
                    raise ValueError(f'Unregistered local Schema reference: {uri}')
                if fragment:
                    pointer(schemas[uri], unquote(fragment))
            for value in node.values():
                refs(value, base)
        elif isinstance(node, list):
            for value in node:
                refs(value, base)
    for uri, schema in schemas.items():
        refs(schema, uri)
    return registry


def schema_errors(data, config, root, registry):
    path = repo_path(root, config['file'])
    fragment = config.get('entry', '')
    pointer(load(path), fragment)
    wrapper = {'$schema': 'https://json-schema.org/draft/2020-12/schema',
               '$ref': path.as_uri() + ('#' + fragment if fragment else '')}
    data = pointer(data, config.get('data_entry', ''))
    return list(Draft202012Validator(wrapper, registry=registry,
                                    format_checker=FormatChecker()).iter_errors(data))


def semantic_errors(name, data, checks, related, root):
    issues = []
    def bad(rule, path=''):
        issues.append(Issue(rule, path))
    questions = {}
    for d in related:
        if isinstance(d, dict) and 'id' in d and 'type' in d:
            if d['id'] in questions:
                raise ValueError(f'Duplicate related question ID: {d["id"]}')
            questions[d['id']] = d
    def walk(node):
        if isinstance(node, dict):
            yield node
            for value in node.values():
                yield from walk(value)
        elif isinstance(node, list):
            for value in node:
                yield from walk(value)
    def options(node):
        for obj in walk(node):
            for key in ('options', 'option_bank'):
                if key in obj:
                    labels = [x['label'] for x in obj[key]]
                    if len(set(labels)) != len(labels):bad('options.unique-labels')
    def question(q):
        content = q['content'];items = content.get('items', [])
        ids = items if q['type'] == 'shared_option_gap_filling' else [x['id'] for x in items]
        if len(set(ids)) != len(ids):bad('question.unique-item-ids')
        if q['type'] in {'blank_choice','shared_option_gap_filling','grammar_gap'}:
            markers = re.findall(r'\{\{blank:([^}]+)\}\}', content['source_material']['text'])
            if markers != ids:bad('question.blank-markers')
        options(content)
        wc = content.get('answer_constraints', {}).get('word_count', {})
        if wc.get('min', 0) > wc.get('max', float('inf')):bad('writing.word-count')
        paragraphs = [x['paragraph_no'] for x in content.get('continuation_prompts', [])]
        if len(set(paragraphs)) != len(paragraphs):bad('writing.unique-paragraphs')
    def score(s, count=None, numbers=None):
        if 'per_item' in s:
            if count is not None and s['total'] != s['per_item'] * count:bad('score.total')
        elif 'items' in s:
            actual = [x['number'] for x in s['items']]
            if len(set(actual)) != len(actual) or (numbers is not None and actual != numbers):bad('score.numbers')
            if sum(x['score'] for x in s['items']) != s['total']:bad('score.total')
    if name == 'question':question(data)
    elif name == 'options':options(data)
    elif name == 'score':score(data, len(checks['numbers']), checks['numbers'])
    elif name == 'paper':
        paper=data['exam_paper']
        for section in paper['sections']:
            for sub in section['subsections']:
                count=0;resolved=True
                for qid in sub['questions']:
                    q=questions.get(qid)
                    if q is None:
                        bad('reference.question');resolved=False;continue
                    question(q)
                    count += len(q['content'].get('items', [None]))
                # Missing question content prevents a reliable answer-point count.
                if 'score' in sub and resolved:
                    score(sub['score'],count)
    elif name == 'answer':
        for item in data['answer_explanation']['items']:
            target=item['target'];q=questions.get(target['question_id'])
            if q is None:bad('reference.question');continue
            items=q['content'].get('items', [])
            ids=items if q['type']=='shared_option_gap_filling' else [x['id'] for x in items]
            if (ids and target.get('item_id') not in ids) or (not ids and 'item_id' in target):bad('reference.item')
            content=q['content']
            answer_item=content if q['type']=='shared_option_gap_filling' else next((x for x in items if x['id']==target.get('item_id')),content)
            labels={x['label'] for x in answer_item.get('options',content.get('option_bank',[]))}
            if labels:
                for answer in item.get('standard_answers',[]):
                    if isinstance(answer,str) and answer not in labels:bad('answer.option-label')
                for distractor in item.get('distractor_analysis',[]):
                    if distractor['label'] not in labels:bad('answer.option-label')
            rubric=item.get('scoring_rubric')
            if rubric and sum(x['score'] for x in rubric['criteria'])!=rubric['total_score']:bad('score.rubric')
    elif name == 'token':
        analysis=data['language_analysis'];q=questions.get(analysis['question_id'])
        if q is None:bad('reference.question');return issues
        entries=analysis['entries']
        if 'selections' in checks and len(entries)!=len(checks['selections']):bad('token.selections')
        for i,entry in enumerate(entries):
            target=entry['target']
            if target['tokenizer']!=TOKENIZER:bad('token.tokenizer');continue
            try:text=pointer(q,target['text_path'])
            except (KeyError,IndexError,ValueError,TypeError):bad('token.text-path');continue
            if not isinstance(text,str):bad('token.text-path');continue
            if re.search(r'[\u3400-\u4dbf\u4e00-\u9fff]',text):bad('token.english-text')
            tokens=tokenize_regex_english_v1(text);previous=-1;selected=[];valid=True
            if not target['index']:bad('token.nonempty');valid=False
            for span in target['index']:
                start,end=span['start'],span['end']
                if type(start)!=int or type(end)!=int or not 0<=start<end<=len(tokens):
                    bad('token.bounds');valid=False;continue
                if start<=previous:bad('token.ordered-disjoint-nonadjacent');valid=False
                selected.append(text[tokens[start].start():tokens[end-1].end()]);previous=end
            if valid:
                if 'selections' in checks and i<len(checks['selections']) and selected!=checks['selections'][i]:bad('token.selections')
                if entry['type']=='complex_sentence' and selected!=[entry['sentence']]:bad('token.sentence')
    else:raise ValueError(f'Unknown semantic check: {name}')
    return issues


def markdown_anchors(text):
    return {re.sub(r'[^\w\-\s]', '', m.lower()).replace(' ','-') for m in re.findall(r'^#+ (.+)$',text,re.M)}


def markdown_errors(root):
    errors=[]
    for path in [root/'AGENTS.md',*(root/'docs/questions').rglob('*.md'),*(root/'examples/questions').rglob('*.md')]:
        text=path.read_text()
        if re.search(r'```json\s',text):errors.append(f'{path}: embedded formal JSON case')
        for target in re.findall(r'\[[^\]]+\]\(([^)]+)\)',text):
            if '://' in target:continue
            rel,anchor=urldefrag(target);dest=(path.parent/unquote(rel)).resolve() if rel else path
            if not dest.is_file():errors.append(f'{path}: broken link {target}')
            elif anchor and dest.suffix=='.md' and anchor not in markdown_anchors(dest.read_text()):errors.append(f'{path}: broken anchor {target}')
    return errors
