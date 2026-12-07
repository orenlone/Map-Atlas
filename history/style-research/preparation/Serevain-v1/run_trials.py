"""Execute only explicitly listed experiment IDs. Default is a no-network dry run."""
from pathlib import Path
import argparse
import base64
import hashlib
import json
import runpy
from datetime import datetime, timezone
from PIL import Image

root = Path(__file__).resolve().parent
parser = argparse.ArgumentParser()
parser.add_argument('--ids', nargs='+', required=True)
mode = parser.add_mutually_exclusive_group()
mode.add_argument('--dry-run', action='store_true')
mode.add_argument('--execute', action='store_true')
args = parser.parse_args()
assert len(set(args.ids)) == len(args.ids), 'Duplicate IDs are not allowed.'

def digest(raw):
    return hashlib.sha256(raw).hexdigest()

def read_json(path):
    return json.loads(path.read_text(encoding='utf-8'))

settings = read_json(root / 'request_settings.json')
manifest = read_json(root / 'conditions.json')
locks = read_json(root / 'input_manifest.json')
by_id = {row['id']: row for row in manifest['conditions']}
for locked in locks['source_locks']:
    assert digest(Path(locked['path']).read_bytes()) == locked['sha256'], 'Locked source changed: ' + locked['path']
assert digest(Path(settings['generation_image_input']).read_bytes()) == settings['generation_input_sha256']

def resolve(identifier):
    assert identifier in by_id, 'Unknown condition: ' + identifier
    row = dict(by_id[identifier])
    if identifier in ['R01', 'R02', 'R03', 'R04']:
        choices = read_json(root / 'confirmation_selection.json')
        selected = choices['repeat_single_term_ids'] + choices['repeat_group_ids']
        assert len(selected) == 4 and all(isinstance(item, str) for item in selected), 'Confirmation choices are not filled.'
        assert all(item.startswith('S') and item in by_id for item in selected[:2]), 'First two choices must be single terms.'
        assert all(item in choices['eligible_group_ids'] for item in selected[2:]), 'Last two choices must be groups or ALL.'
        assert len(set(selected)) == 4, 'Choose four different confirmation conditions.'
        source = by_id[selected[int(identifier[1:]) - 1]]
        row.update(prompt=source['prompt'], term_ids=source['term_ids'], repeat_of=source['id'])
    assert row.get('prompt') is not None, 'Condition needs a confirmed style/geography specification before execution: ' + identifier
    return row

prepared = []
for identifier in args.ids:
    row = resolve(identifier)
    if row['kind'] == 'edit':
        image_path = Path(by_id[row['parent_condition']]['output_png'])
        assert image_path.exists(), 'Generate the fixed parent first: ' + row['parent_condition']
    else:
        image_path = Path(settings['generation_image_input'])
    raw = image_path.read_bytes()
    with Image.open(image_path) as im:
        im.verify()
    payload = {
        'contents': [{'role': 'user', 'parts': [
            {'text': row['prompt']},
            {'inlineData': {'mimeType': 'image/png', 'data': base64.b64encode(raw).decode('ascii')}}
        ]}],
        'generationConfig': settings['generationConfig'],
    }
    request_raw = json.dumps(payload, ensure_ascii=False, separators=(',', ':')).encode('utf-8')
    prepared.append((row, payload, request_raw, image_path, digest(raw)))

if not args.execute:
    print(json.dumps({'mode': 'dry_run', 'image_requests': 0, 'ids': args.ids,
                      'single_image_input_per_trial': True, 'source_locks_verified': True,
                      'original_png_bytes': True, 'request_prompts': 'Exact registered text; no style captions added.'}))
    raise SystemExit(0)

api = runpy.run_path(r'C:\Work\DungeonDraft\Maps\WS\scripts\vertex_generate.py')
assert api['VERTEX_ENDPOINT'] == settings['endpoint'], 'Renderer/model endpoint changed; create a new experiment version.'
for row, payload, request_raw, image_path, image_hash in prepared:
    identifier = row['id']
    output = Path(row['output_png'])
    record_path = output.with_suffix('.result.json')
    failure_path = output.with_suffix('.failure.json')
    request_path = output.with_suffix('.request.json')
    request_hash = digest(request_raw)
    if output.exists():
        assert record_path.exists() and not failure_path.exists(), 'Existing unresolved/failed artifact; no automatic rerender: ' + identifier
        prior = read_json(record_path)
        assert prior['request_sha256'] == request_hash and prior['output_sha256'] == digest(output.read_bytes()), 'Existing output differs from the registered request.'
        print('SKIP completed ' + identifier, flush=True)
        continue
    assert not failure_path.exists(), 'Previous attempt failed; no automatic retry: ' + identifier
    assert not request_path.exists(), 'An earlier submission has no completed result; stop instead of risking a duplicate request: ' + identifier
    record = {'id': identifier, 'started_utc': datetime.now(timezone.utc).isoformat(),
              'endpoint': settings['endpoint'], 'request_sha256': request_hash,
              'prompt_sha256': digest(row['prompt'].encode('utf-8')),
              'input_image': str(image_path), 'input_sha256': image_hash,
              'parent_condition': row.get('parent_condition'), 'repeat_of': row.get('repeat_of')}
    request_path.write_bytes(request_raw)
    Path(row['prompt_file']).write_bytes(row['prompt'].encode('utf-8'))
    try:
        api['run_generation'](payload, output)
        with Image.open(output) as im:
            assert im.format == 'PNG' and im.size == (5056, 3392), 'Unexpected output format or dimensions.'
            im.verify()
        with Image.open(output) as im:
            preview = im.convert('RGB')
            preview.thumbnail((1600, 1600), Image.Resampling.LANCZOS)
            preview.save(output.with_name(output.stem + '-preview.jpg'), quality=94)
        assert digest(image_path.read_bytes()) == image_hash, 'Input source changed.'
        record.update(status='complete', output_sha256=digest(output.read_bytes()), size=[5056, 3392],
                      finished_utc=datetime.now(timezone.utc).isoformat())
        record_path.write_text(json.dumps(record, indent=2), encoding='utf-8')
    except Exception as exc:
        record.update(status='failed_no_automatic_retry', error_type=type(exc).__name__,
                      finished_utc=datetime.now(timezone.utc).isoformat())
        failure_path.write_text(json.dumps(record, indent=2), encoding='utf-8')
        raise
    print('COMPLETE ' + identifier, flush=True)
