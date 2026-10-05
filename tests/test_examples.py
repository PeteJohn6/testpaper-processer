"""Examples contain data only; checks and assertions live here."""
import pytest

from tools import validate_examples as v

BASE = v.ROOT / 'examples/questions'
QUESTION_SCHEMA = {'file': 'schema/ir/question/question.schema.json'}
PAPER_SCHEMA = {'file': 'schema/ir/containers/exam_paper.schema.json'}


def read(relative):
    return v.load(BASE / relative)


@pytest.fixture(scope='module')
def registry():
    return v.make_registry(v.ROOT)


@pytest.mark.parametrize('path', [BASE / name for name in (
    'single_choice.json',
    'source_based_single_choice.json',
    'blank_choice.json',
    'shared_option_gap_filling.json',
    'grammar_gap.json',
    'writing.json',
)], ids=lambda p:p.stem)
def test_question_content_examples(path, registry):
    data = v.load(path)
    schema = {'file': f'schema/ir/question/question-types/{path.stem}.schema.json'}
    assert not v.schema_errors(data, schema, v.ROOT, registry)
    assert not v.semantic_errors('question', {'type': path.stem, 'content': data}, {}, [], v.ROOT)


def test_question_entity_example(registry):
    data = read('question.json')
    assert not v.schema_errors(data, QUESTION_SCHEMA, v.ROOT, registry)
    assert not v.semantic_errors('question', data, {}, [], v.ROOT)


def test_paper_example(registry):
    data = read('exam_paper.json')
    related = [read('source_based_single_choice.json')]
    assert not v.schema_errors(data, PAPER_SCHEMA, v.ROOT, registry)
    assert not v.semantic_errors('paper', data, {}, related, v.ROOT)


def test_token_offsets_and_selection():
    text = "We either swim or run."
    tokens = v.tokenize_regex_english_v1(text)
    assert [m.group() for m in tokens] == ['We','either','swim','or','run','.']
    assert text[tokens[1].start():tokens[2].end()] == 'either swim'


def test_language_analysis_matches_original_text(registry):
    analysis = read('language_analysis.json')
    question = read('source_based_single_choice.json')
    schema = {'file': 'schema/ir/question/question_language_analysis.schema.json'}
    assert not v.schema_errors(analysis, schema, v.ROOT, registry)
    assert not v.semantic_errors('token', analysis, {'selections': [['designed for']]},
                                 [question], v.ROOT)


@pytest.mark.parametrize('field,value', [
    ('id', 'src-expedition-entomology'),
    ('fragments', [{'id': 's1', 'kind': 'sentence', 'text': 'Old text copy.'}]),
])
def test_removed_material_fields_are_rejected(field, value, registry):
    # These fields were accepted by the previous material contract.
    material = read('source_based_single_choice.json')['source_material']
    material[field] = value
    schema = {'file': 'schema/ir/question/common.schema.json',
              'entry': '/$defs/source_material'}
    errors = v.schema_errors(material, schema, v.ROOT, registry)
    assert any(e.validator == 'additionalProperties' and not e.absolute_path for e in errors)


def test_old_language_analysis_target_is_rejected(registry):
    analysis = read('language_analysis.json')
    analysis['language_analysis'].pop('question_id')
    analysis['language_analysis']['entries'][0]['target'] = {
        'source_id': 'src-expedition-entomology', 'fragment_id': 's1'}
    schema = {'file': 'schema/ir/question/question_language_analysis.schema.json'}
    errors = v.schema_errors(analysis, schema, v.ROOT, registry)
    assert any(e.validator == 'required' and v.location(e.absolute_path) == '/language_analysis'
               for e in errors)
    def descendants(error):
        yield error
        for child in error.context:
            yield from descendants(child)
    assert any(e.validator == 'additionalProperties'
               and v.location(e.absolute_path) == '/language_analysis/entries/0/target'
               for error in errors for e in descendants(error))


def test_examples_have_no_registration_metadata():
    assert not list(BASE.rglob('cases.json'))
    assert not v.markdown_errors(v.ROOT)
    for path in BASE.rglob('*.json'):
        data = v.load(path)
        assert 'cases' not in data
        material = data.get('content', data).get('source_material')
        if material is not None:
            assert set(material) <= {'text', 'title'}
