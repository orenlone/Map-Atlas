from pathlib import Path
import json
from datetime import datetime, timezone

root = Path(__file__).resolve().parent

def update_index():
    registry = json.loads((root / 'conditions.json').read_text(encoding='utf-8'))
    terms = {t['id']: t['test_text'] for t in json.loads((root / 'terms.json').read_text(encoding='utf-8'))['factors']}
    notes = {}
    for path in sorted(root.glob('observations*.json')):
        notes.update(json.loads(path.read_text(encoding='utf-8')))
    sections = {}
    done, failed, initial_done, confirmation_done = [], [], [], []
    for row in registry['conditions']:
        image_path = Path(row['output_png'])
        record_path = image_path.with_suffix('.result.json')
        failure_path = image_path.with_suffix('.failure.json')
        initial = row['stage'].startswith(('1-', '2-', '3-'))
        if not initial and not (row['stage'].startswith('4-') and (record_path.exists() or failure_path.exists())):
            continue
        identifier = row['id']
        if identifier in terms:
            label = terms[identifier]
        elif identifier.startswith('C00'):
            label = 'Baseline control' + (' repeat' if identifier.endswith('B') else '')
        elif identifier == 'ALL':
            label = 'All 43 terms'
        elif identifier.startswith('R'):
            record = json.loads(record_path.read_text(encoding='utf-8')) if record_path.exists() else {}
            repeated = record.get('repeat_of', row.get('repeat_of',''))
            label = 'Repeat: ' + terms.get(repeated,repeated)
        elif identifier.startswith('G'):
            label = ' + '.join(terms[t] for t in row['term_ids'])
        else:
            label = ('Improve it' if row['improve_it'] else 'Same-image resubmission control') + ' — parent ' + row['parent_condition']
        if record_path.exists() and image_path.exists():
            record = json.loads(record_path.read_text(encoding='utf-8'))
            assert record['status'] == 'complete'
            done.append(identifier)
            (initial_done if initial else confirmation_done).append(identifier)
            link = f'[Open image]({image_path.as_posix()})'
            item = notes.get(identifier)
            note = item.get('note', '') if isinstance(item, dict) else item
            note = note or 'Rendered; visual comparison pending.'
        elif failure_path.exists():
            failed.append(identifier)
            link, note = 'Stopped', 'Request failed; no automatic retry.'
        else:
            link, note = 'Pending', ''
        sections.setdefault(row['stage'], []).append((identifier, label, link, note))
    text = f'# Prompt-term tests — live image index\n\n**{len(initial_done)}/55 initial trials rendered; {len(confirmation_done)} confirmation renders.** 1K, 3:2; one unchanged Serevain wireframe.\n\n'
    text += 'Notes describe the observed samples, not proven keyword effects. The single-term screen is unreplicated; compare both controls before drawing conclusions.\n\n'
    text += '[Test plan](' + (root / 'TEST_PLAN.md').as_posix() + ') · [Full term inventory](' + (root / 'terms.json').as_posix() + ')\n'
    if (root/'ANALYSIS.md').exists():
        text += '\n[Live analysis and conclusion rules]('+(root/'ANALYSIS.md').as_posix()+')\n'
    for stage, values in sections.items():
        text += '\n## ' + stage + '\n\n| ID | Term / condition | Image | Observed notes |\n| --- | --- | --- | --- |\n'
        for identifier, label, link, note in values:
            text += '| ' + ' | '.join(str(v).replace('|', '\\|').replace('\n', ' ') for v in [identifier, label, link, note]) + ' |\n'
    (root / 'INDEX.md').write_text(text, encoding='utf-8')
    (root / 'execution_state.json').write_text(json.dumps({'initial_screen_authorized':True, 'imageSize':'1K', 'initial_planned_calls':55, 'completed':done, 'initial_completed':len(initial_done),'confirmation_completed':len(confirmation_done), 'failures':failed, 'updated_utc':datetime.now(timezone.utc).isoformat()}, indent=2), encoding='utf-8')
    return len(done)

if __name__ == '__main__':
    print(json.dumps({'completed':update_index(), 'index':str(root / 'INDEX.md')}))
