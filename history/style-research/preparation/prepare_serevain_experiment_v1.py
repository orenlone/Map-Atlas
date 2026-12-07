"""Prepare a reproducible map-style test package. Makes NO network/API calls."""
from pathlib import Path
import csv
import hashlib
import json
import shutil
from PIL import Image

root = Path(r'C:\temp-new-content\continent-maps')
rejected = root / 'Rejected'
chosen = root / 'Chosen'
dest = root / 'Style-Tests' / 'Serevain-v1'
if dest.exists():
    assert not list((dest / 'trials').glob('*.png')), 'Rendered experiment is immutable; use a new version.'
    assert not list(dest.rglob('*.request.json')), 'Submitted/prepared API requests exist; use a new version.'

source_paths = {
    'A': rejected / 'serevain-4k-v1.prompt.txt',
    'B': rejected / 'serevain-closer-v2-scaled.prompt.txt',
    'C': rejected / 'serevain-full-resolution-v1.inputs.json',
    'D': rejected / 'generate-other-continent.py',
    'E': rejected / 'finish-map-pass.py',
}
sources = {key: path.read_text(encoding='utf-8') for key, path in source_paths.items()}
terms = []

def add(number, label, text, source, quote, note='', diagnostic=False):
    offset = sources[source].find(quote)
    assert offset >= 0, (number, quote)
    terms.append({
        'id': f'S{number:02}', 'label': label, 'test_text': text,
        'source_file': str(source_paths[source]),
        'source_line': sources[source][:offset].count('\n') + 1,
        'source_quote': quote, 'derivation_note': note or 'Literal source wording.',
        'diagnostic_only_until_reviewed': diagnostic,
        'observed_effect': None,
    })

add(1, 'Illustration cue', 'illustrated', 'A', 'finished illustrated fantasy')
add(2, 'Paint cue', 'painted', 'A', 'finely painted natural forests')
add(3, 'Ink treatment', 'subtle fine ink', 'A', 'subtle fine ink')
add(4, 'View angle', 'high-angle', 'A', 'high-angle sweeping pictorial perspective')
add(5, 'Composition cue', 'sweeping', 'A', 'high-angle sweeping pictorial perspective', diagnostic=True)
add(6, 'Projection cue', 'pictorial perspective', 'A', 'high-angle sweeping pictorial perspective')
add(7, 'Dimensional cue', 'dimensional', 'A', 'dimensional cream limestone')
add(8, 'Relief wording', 'three-dimensional relief', 'A', 'three-dimensional relief', 'Test independently of S07; equivalence is not assumed.')
add(9, 'Modeling wording', 'richly modeled', 'B', 'richly modeled warm cream rock', 'Test independently of S07/S08; equivalence is not assumed.')
add(10, 'Material cue', 'limestone', 'A', 'dimensional cream limestone', 'May change geology/content, not merely rendering. Score that separately.', True)
add(11, 'Rock hue', 'cream rock', 'B', 'warm cream rock', 'Remove warm from the original compound to isolate the cream-rock wording.')
add(12, 'Temperature cue', 'warm', 'B', 'warm cream rock', 'Isolated source adjective; record whether its effect is global or local.')
add(13, 'Rock shading', 'shaded rock', 'A', 'shaded rock')
add(14, 'Shadow depth', 'deep shadows', 'B', 'deep cool shadows', 'Remove cool from the original compound; retain deep and shadows.')
add(15, 'Shadow hue', 'cool shadows', 'B', 'deep cool shadows', 'Remove deep from the original compound; retain cool and shadows.')
add(16, 'Color wording', 'richly colored', 'B', 'richly colored')
add(17, 'Palette restraint', 'restrained colors', 'A', 'rich restrained colors', 'Separate restraint from richness; do not presume they reinforce each other.')
add(18, 'Forest texture', 'fine natural forest texture', 'B', 'fine natural forest texture')
add(19, 'Vegetation variety', 'varied vegetation', 'B', 'varied rich vegetation', 'Remove rich so vegetation variety is not bundled with color richness.')
add(20, 'Atmospheric depth', 'subtle atmospheric depth', 'B', 'subtle atmospheric depth')
add(21, 'Biome edges', 'natural transitions', 'A', 'natural transitions', 'Region boundaries stay fixed; any moved boundary is recorded as drift.')
add(22, 'Water treatment', 'finely painted water', 'B', 'finely painted water')
add(23, 'Softness wording', 'softly painted', 'A', 'softly painted blue-green ocean')
add(24, 'Ocean hue', 'blue-green ocean', 'A', 'softly painted blue-green ocean')
add(25, 'Coast lighting', 'modest coastal glow', 'A', 'modest coastal glow')
add(26, 'Negative diagram cue', 'not a flat diagram', 'B', 'not a flat diagram or coarse cartoon')
add(27, 'Negative cartoon cue', 'not a coarse cartoon', 'B', 'not a flat diagram or coarse cartoon', 'Restore the shared grammatical negation as a standalone clause; do not test coarse cartoon as a positive request.')
add(28, 'Quality cue: refined', 'refined', 'B', 'refined painted Vael finish', 'Vague cue tested explicitly; not presumed to define a visual style.')
add(29, 'Quality cue: finished', 'finished', 'A', 'finished illustrated fantasy', 'Test separately from refined; equivalence is not assumed.')
add(30, 'Quality cue: craftsmanship', 'craftsmanship', 'A', 'craftsmanship', 'Vague source cue; record any actual effect.')
add(31, 'Quality cue: carefully', 'carefully', 'A', 'carefully painted continent', 'Isolate the adverb from painted; no predicted effect is asserted.')
add(32, 'General detail cue', 'fine detail', 'C', 'refine fine painted terrain, water, rock and vegetation detail', 'Extract the generic fine/detail words; the source compound also contains the separately tested painted cue.')
add(33, 'Genre cue', 'fantasy', 'A', 'finished illustrated fantasy', 'Genre can alter style or invent content; score both rather than silently holding this word fixed.', True)
add(34, 'Clarity cue', 'clear', 'A', 'clear miniature architecture', 'Hold site positions/footprints fixed; record if clear instead enlarges symbols.', True)
add(35, 'Quality cue in reference caption', 'beautiful', 'D', 'beautiful modeled relief', 'This word occurred in an actual reference-role caption, outside the saved main prompt.')
add(36, 'Painterly cue in reference caption', 'painterly', 'E', 'rich painterly modeling', 'This word occurred in the style-reference role caption. No style image is supplied in this experiment.')
add(37, 'Painterly-depth wording', 'painterly depth', 'A', 'painterly depth', 'Test the complete source phrase separately from painterly and three-dimensional relief; equivalence is not assumed.')
add(38, 'Cleanliness cue', 'visually clean', 'A', 'visually clean', 'May change texture, clutter or contrast. Do not presume it only improves readability.')
add(39, 'Negative flat-shape cue', "Do not copy the wireframe's flat shapes", 'A', "Do not copy the wireframe's flat shapes, straight polygon corners or diagram appearance", 'Split the shared source negative into its own clause; test separately from not a flat diagram.')
add(40, 'Negative polygon-corner cue', "Do not copy the wireframe's straight polygon corners", 'A', "Do not copy the wireframe's flat shapes, straight polygon corners or diagram appearance", 'Potentially changes the coast geometry; diagnostic until the resulting geographic effect is assessed.', True)
add(41, 'Negative diagram-appearance wording', "Do not copy the wireframe's diagram appearance", 'A', "Do not copy the wireframe's flat shapes, straight polygon corners or diagram appearance", 'Test separately from S26 and S39; shared meaning does not establish equal model behavior.')
add(42, 'Water-motion cue', 'calm water', 'A', 'water calm and visually clean', 'Reorder the source water/calm words as a standalone phrase; keep visually clean in its separate condition.')
add(43, 'Shallow-water cue', 'natural shallows', 'A', 'Natural shallows', 'A physical-water/content cue as well as an appearance cue; score invented bathymetry/content separately.', True)

geography_path = rejected / 'Other_Continents_Layout.json'
geography = next(item for item in json.loads(geography_path.read_text(encoding='utf-8'))['continents'] if item['key'] == 'serevain')
wireframe_path = rejected / 'serevain-generation-wireframe.png'
target_path = chosen / 'serevain-full-resolution-v1-clean.png'
key_path = Path(r'C:\temp-new-content\map-keys\Continent_Key_Markers.json')
runner_path = Path(r'C:\Work\DungeonDraft\Maps\WS\scripts\vertex_generate.py')
locked_paths = [wireframe_path, target_path, geography_path, key_path, runner_path] + list(source_paths.values())

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

locks = [{'path': str(path), 'sha256': sha(path), 'bytes': path.stat().st_size} for path in locked_paths]
with Image.open(wireframe_path) as im:
    wireframe_size = list(im.size)
with Image.open(target_path) as im:
    target_size = list(im.size)

dest.mkdir(parents=True, exist_ok=True)
(dest / 'inputs').mkdir(exist_ok=True)
(dest / 'trials').mkdir(exist_ok=True)
wireframe_copy = dest / 'inputs' / wireframe_path.name
if not wireframe_copy.exists():
    shutil.copyfile(wireframe_path, wireframe_copy)
assert sha(wireframe_copy) == sha(wireframe_path)

baseline = '''Create a continent map from the attached Serevain geographic wireframe.
Preserve its coastline, north-up orientation, relative proportions, framing, ridge axes, lake, waterways, region positions and marked location positions. Keep the complete landmass within the image with the wireframe's ocean margins.
Gray ridge lines indicate elevated terrain; blue lines indicate waterways; region blocks indicate geographic areas, not rectangular surface objects. The violet area denotes underground cavern country with living surface terrain. Dots and squares mark site positions, not labels.
The northwestern high ground contains the mountain lake and connected ridges. Western slopes contain forest. The eastern interior contains the existing dry/volcanic country and cultivated terrace regions. Maintain these regions and the drainage relationships in the wireframe. Do not introduce additional rivers, landmasses, settlements or agricultural areas.
Keep marked sites at their established positions and at continental scale: an entire settlement mark occupies at most 5-15 pixels at the requested output size. Preserve route connections without enlarging structures.
Return a landscape 3:2 image at native 4K, 5056 x 3392, with no text, labels, numbers, frame, compass, North Star, north arrow, scale bar or inset.
'''

term_by_id = {term['id']: term for term in terms}
settings = {
    'endpoint': 'https://aiplatform.googleapis.com/v1/projects/agro-5noh/locations/global/publishers/google/models/gemini-3.1-flash-image:generateContent',
    'generationConfig': {'responseModalities': ['TEXT', 'IMAGE'], 'imageConfig': {'aspectRatio': '3:2', 'imageSize': '4K'}},
    'temperature_top_p_seed': 'Omitted consistently; do not invent unsupported settings. Repeated conditions measure ordinary variation.',
    'request_context': 'Fresh single-turn request per trial; no chat history or additional style captions.',
    'generation_image_input': str(wireframe_copy),
    'generation_input_sha256': sha(wireframe_copy),
    'generation_input_size': wireframe_size,
    'input_encoding': 'Original PNG bytes, without resizing or recompression.',
    'style_image_inputs': [],
    'comparison_target_not_sent_to_model': str(target_path),
}

def generation_prompt(ids):
    text = baseline
    if ids:
        text += '\n' + '\n'.join(term_by_id[identifier]['test_text'] + '.' for identifier in ids) + '\n'
    return text

conditions = []

def condition(identifier, stage, kind, ids=None, parent=None, improve=None, repeat_of=None, prompt=None):
    if prompt is None and kind == 'generation' and repeat_of != 'SELECT_AFTER_SCORING':
        prompt = generation_prompt(ids or [])
    row = {'id': identifier, 'stage': stage, 'kind': kind, 'term_ids': ids or [],
           'parent_condition': parent, 'improve_it': improve, 'repeat_of': repeat_of,
           'prompt': prompt, 'status': 'planned' if prompt is not None else 'awaiting_result_selection',
           'output_png': str(dest / 'trials' / (identifier + '.png')),
           'prompt_file': str(dest / 'trials' / (identifier + '.prompt.txt'))}
    if prompt is not None:
        row['prompt_sha256'] = hashlib.sha256(prompt.encode('utf-8')).hexdigest()
        Path(row['prompt_file']).write_bytes(prompt.encode('utf-8'))
    conditions.append(row)
    return row

condition('C00A', '1-controls-and-singles', 'generation')
condition('C00B', '1-controls-and-singles', 'generation', repeat_of='C00A')
for term in terms:
    condition(term['id'], '1-controls-and-singles', 'generation', [term['id']])

groups = [
    ('G01', 'Medium and ink', ['S01', 'S02', 'S03']),
    ('G02', 'View and relief', ['S04', 'S05', 'S06', 'S07', 'S08', 'S09']),
    ('G03', 'Rock color and shading', ['S10', 'S11', 'S12', 'S13', 'S14', 'S15', 'S16', 'S17']),
    ('G04', 'Forests and region edges', ['S02', 'S18', 'S19', 'S21']),
    ('G05', 'Water and atmosphere', ['S20', 'S22', 'S23', 'S24', 'S25']),
]
for identifier, label, ids in groups:
    condition(identifier, '2-combinations', 'generation', ids)
condition('ALL', '2-combinations', 'generation', list(term_by_id))

edit_base = '''Keep the supplied map exactly the same.
Preserve its coastline, orientation, composition, elevations, waterways, region positions, site positions and site sizes. Keep the same landscape 3:2 canvas. Return native 4K, 5056 x 3392, with no text, labels, frame, compass, North Star, north arrow, scale bar or inset.
'''
for family, parent in [('I00', 'C00A'), ('I01', 'ALL')]:
    condition(family + 'A', '3-improvement-pairs', 'edit', parent=parent, improve=False, prompt=edit_base)
    condition(family + 'B', '3-improvement-pairs', 'edit', parent=parent, improve=True, prompt=edit_base + '\nImprove it.\n')

for number in range(1, 5):
    condition(f'R{number:02}', '4-confirmation', 'generation', prompt=None, repeat_of='SELECT_AFTER_SCORING')
for number, identifier in enumerate(['I00A', 'I00B', 'I01A', 'I01B'], start=5):
    original = next(row for row in conditions if row['id'] == identifier)
    condition(f'R{number:02}', '4-confirmation', 'edit', parent=original['parent_condition'],
              improve=original['improve_it'], repeat_of=identifier, prompt=original['prompt'])

for identifier, label in [('V01', 'Nacre Crown'), ('V02', 'Avarra'), ('V03', 'The Vael')]:
    conditions.append({'id': identifier, 'stage': '5-transfer-validation', 'kind': 'generation',
                       'continent': label, 'term_ids': [], 'prompt': None,
                       'status': 'awaiting_confirmed_style_and_validated_geography',
                       'output_png': str(dest / 'trials' / (identifier + '.png')),
                       'prompt_file': str(dest / 'trials' / (identifier + '.prompt.txt'))})

initial = [row for row in conditions if row['stage'].startswith(('1-', '2-', '3-'))]
counts = {stage: sum(row['stage'] == stage for row in conditions) for stage in sorted({row['stage'] for row in conditions})}

exclusions = [
    {'cue': 'miniature architecture / SMALL settlement glyphs / site footprint limits', 'treatment': 'Fixed content/scale constraint. Test the clear cue separately; do not change site size to obtain a style effect.'},
    {'cue': 'warm stone terraces, stone halls, volcanic country, snow, forest, cultivation', 'treatment': 'Geographic/content requirements stay fixed. The explicit limestone factor is diagnostic and is rejected for production if it changes the required material/content.'},
    {'cue': 'fine local paths, organic tributaries, fine believable rocky shores', 'treatment': 'Existing route, waterway and shoreline placement stays fixed. Test the generic detail cue separately. Never add geography to satisfy a styling term.'},
    {'cue': 'rich restrained colors / warm cream rock / deep cool shadows', 'treatment': 'Split into separately listed factor texts. The full source compound remains in provenance; no claim of equivalence or additivity.'},
    {'cue': 'finely painted natural forests / fine painted textures', 'treatment': 'Paint, forest texture and generic detail are separately tested; G04 is the declared combination. These wordings are not assumed to be interchangeable.'},
    {'cue': 'richly painted natural transitions', 'treatment': 'Paint, richness and transition treatment are separately listed. The untested exact compound is not declared proven by its parts.'},
    {'cue': 'artistic refinement, color quality, same care, beautiful modeled relief', 'treatment': 'Individual quality cues finished/refined/craftsmanship/carefully/beautiful and modeling are explicit tests. Relational phrases referring to an absent reference are not supplied as hidden instructions.'},
    {'cue': 'match IMAGE 2 / approved Vael finish / same Nacre improvement treatment', 'treatment': 'Reference context is excluded from word tests. No style image or undeclared text-only reference is used; reference-image dependence would require a later separate experiment.'},
    {'cue': 'finished/full-resolution labels, native 4K, 3:2', 'treatment': 'Resolution and framing are fixed settings. Finished is also tested as the literal quality word, not as a resolution change.'},
    {'cue': 'no frame/text/compass, ocean margins, preserve coast and geography', 'treatment': 'Fixed presentation/geography requirements in every condition, not artistic factors.'},
    {'cue': 'painterly depth / visually clean / calm / natural shallows', 'treatment': 'Explicit separate conditions S37/S38/S42/S43; these source cues are not silently merged into other factors.'},
    {'cue': 'flat shapes / straight polygon corners / diagram appearance', 'treatment': 'Explicit separate negative conditions S39-S41. Negation is preserved; geometry effects are scored rather than repaired.'},
]

def write_json(name, value):
    (dest / name).write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

write_json('terms.json', {'factors': terms, 'source_context_classification': exclusions})
write_json('request_settings.json', settings)
write_json('conditions.json', {'status': 'prepared_only_no_images_generated', 'initial_render_count': len(initial),
                              'stage_counts': counts, 'conditions': conditions})
write_json('input_manifest.json', {'source_locks': locks, 'wireframe_copy': str(wireframe_copy),
                                 'wireframe_copy_sha256': sha(wireframe_copy),
                                 'comparison_target_size': target_size})
write_json('confirmation_selection.json', {'repeat_single_term_ids': [None, None],
                                          'repeat_group_ids': [None, None],
                                          'eligible_group_ids': [identifier for identifier, _, _ in groups] + ['ALL'],
                                          'instruction': 'Fill only after scoring stages 1-3. R01-R04 copy those four exact prompts with no wording changes. ALL can occupy a group slot; editing the first ALL parent does not count as a fresh generation repeat. R05-R08 repeat the four already-fixed improvement arms from the same parent bytes.'})
(dest / 'baseline.prompt.txt').write_bytes(baseline.encode('utf-8'))

with (dest / 'render_matrix.csv').open('w', newline='', encoding='utf-8-sig') as f:
    writer = csv.DictWriter(f, fieldnames=['id', 'stage', 'kind', 'term_ids', 'parent_condition', 'improve_it', 'repeat_of', 'status', 'prompt_file', 'output_png'])
    writer.writeheader()
    for row in conditions:
        writer.writerow({key: ';'.join(row.get(key, [])) if key == 'term_ids' else row.get(key, '') for key in writer.fieldnames})

score_fields = ['id', 'linework_0_4', 'modeled_shading_0_4', 'photo_texture_0_4', 'palette_description',
                'coast_water_appearance', 'forest_appearance', 'material_changes', 'geography_pass_fail',
                'site_scale_pass_fail', 'invented_features', 'match_to_chosen_serevain_0_4',
                'observed_difference_from_control', 'repeat_consistent_yes_no_uncertain', 'reviewer_notes']
with (dest / 'scorecard.csv').open('w', newline='', encoding='utf-8-sig') as f:
    writer = csv.DictWriter(f, fieldnames=score_fields)
    writer.writeheader()
    writer.writerows({'id': row['id']} for row in conditions)

rois = [
    {'id': 'mountains', 'box_normalized': [0.27, 0.18, 0.56, 0.46]},
    {'id': 'western_forest', 'box_normalized': [0.19, 0.40, 0.43, 0.73]},
    {'id': 'eastern_rock', 'box_normalized': [0.53, 0.41, 0.75, 0.68]},
    {'id': 'coast_ocean', 'box_normalized': [0.61, 0.66, 0.86, 0.86]},
]
write_json('review_regions.json', {'status': 'provisional_coordinates_lock_after_control_only',
                                  'instruction': 'Review C00A before single-term requests. If needed adjust these inspection boxes once, without changing the image or wireframe, then lock them for all comparisons. Use identical canvas coordinates; do not realign images to hide drift.',
                                  'regions': rois})

term_table = '\n'.join(f"| {term['id']} | {term['test_text']} |" for term in terms)
group_table = '\n'.join(f"| {identifier} | {label} | {', '.join(ids)} |" for identifier, label, ids in groups)
plan = f'''# Serevain map-style experiment v1 — ready-to-review specification

Status: preparation only. **No Vertex/image request has been made by this package.** The owner's current request is to make the plan actionable. Existing maps, lore, geometry and map keys are preserved.

## 1. Fixed inputs and settings

- Exact existing wireframe: `{wireframe_path}` ({wireframe_size[0]} × {wireframe_size[1]}). The copy in `inputs/` has identical bytes/hash. No redraw, crop, neutralization or simplification.
- Comparison target: `{target_path}`. It is inspected beside results and is **not** an input to the word tests.
- Only image input to initial generation conditions: that one wireframe PNG, supplied at its existing native size without recompression.
- Existing Vertex model/endpoint and request settings: `request_settings.json`; native landscape 4K, 3:2, expected 5056 × 3392. Fresh request per trial, no conversation history, no style-image references, no hidden descriptive captions. Temperature/top-p/seed remain consistently unspecified, as in the existing method; do not silently add unsupported controls.
- Geographic interpretation, locations, size limits and presentation requirements are in the exact common `baseline.prompt.txt`. None changes between word conditions.

## 1a. First runnable action

The no-network preflight command is:

```powershell
py -B "{dest / 'run_trials.py'}" --ids C00A C00B --dry-run
```

It validates the locked input bytes, exact registered prompts and settings, and makes zero image requests. This preflight has been run during preparation. When image generation is subsequently requested, the first actual batch is exactly two controls:

```powershell
py -B "{dest / 'run_trials.py'}" --ids C00A C00B --execute
```

Review those two outputs before the single-term screen. Later batches use the exact IDs already in `render_matrix.csv`: S01–S{len(terms):02}; then G01–G05 and ALL; then I00A, I00B, I01A, I01B. `--execute` is an explicit network/cost switch; no paid execution is part of preparing this plan. The default without that switch is also a dry run.

## 2. Numbered execution sequence and budget

| Stage | Action | Image requests |
| --- | --- | ---: |
| 1 | C00A and C00B identical baselines; then S01–S{len(terms):02} individually | {counts['1-controls-and-singles']} |
| 2 | G01–G05 fixed combinations, then ALL | {counts['2-combinations']} |
| 3 | Two same-parent improvement/control pairs | {counts['3-improvement-pairs']} |
| Initial screen total | No automatic extra passes or repairs | **{len(initial)}** |
| 4 | Confirm two shortlisted terms, two shortlisted groups, and repeat all four improvement arms | {counts['4-confirmation']} |
| 5 | Validate confirmed style on Nacre, corrected Avarra, and validated Vael wireframes | {counts['5-transfer-validation']} |
| Complete maximum as currently reserved | Includes conditional confirmation and cross-map validation | **{len(conditions)}** |

These are deliberately staged counts, not a command to render the whole table now. Preparation is the only completed stage. Begin execution with C00A and C00B; inspect the control's geographic legibility and record its ordinary variation before single-term requests. If the common baseline must change, create a new experiment version and discard no existing results; do not change it midway through a comparison.

Stage 1 is a screen: one result per term is provisional, not proof of a repeatable effect. After the screen, evaluate the fixed groups, then ALL, then the improvement pairs. Review those outcomes before filling `confirmation_selection.json`. Stage 4 supplies the second observation for the shortlisted terms/groups and each improvement arm. Select the two terms and two groups closest to the liked Serevain rendering **among those that preserve geography and site scale**; ALL is eligible for a group slot. Its editing arms reuse one parent and do not establish repeatability of generating ALL. Record ties/uncertainty rather than manufacture a winner. If fewer qualify, leave unused slots unrun and report the lower actual count.

## 3. Exact baseline

```text
{baseline.rstrip()}
```

Each single condition appends exactly its one listed phrase and a period. Group prompts append only their listed phrases, in ID order. ALL appends every listed term in ID order. Every fully resolved request prompt is already saved beside its planned output name in `trials/`; there is no opportunity for a runner to paraphrase it.

## 4. Single-term conditions

These are candidate clauses or short phrases, not statements about known effects. Some are compound source phrases; their result establishes only the effect of that phrase, not of every adjective within it. Original bundled descriptions are explicitly split where practical; `terms.json` preserves the exact source quotes and every normalization. Dimensional, three-dimensional relief and richly modeled are separate conditions: synonym equivalence is not assumed.

| ID | Exact appended test text |
| --- | --- |
{term_table}

The material, sweeping/angle, genre and clarity cues can also change content or layout. They are included to expose that behavior, not automatically endorsed as production style instructions. All original instructions classified as fixed content, reference context or presentation are documented in `terms.json`. No claim is made that the exact original compound wording behaves identically to these decomposed clauses. If that wording comparison becomes necessary, preregister it as a separate condition rather than silently rewriting a group.

## 5. Fixed combinations and all-terms test

| ID | Group | Term IDs |
| --- | --- | --- |
{group_table}
| ALL | Every candidate, including negatives and quality cues | S01–S{len(terms):02} |

These groups test selected combinations; they do not establish all possible interactions. ALL is an experiment, **not a proposed final style prompt**. Contradictory or content-altering results are valid evidence and must be retained. Do not adjust the group membership after seeing its result without assigning a new condition ID and logging the extra call.

## 6. Exact “improve it” experiment

Use the original C00A output for both I00A/I00B. Use the original ALL output for both I01A/I01B. Parent PNG bytes must match within each pair; neither arm uses the other arm's output.

- A arms: the common edit prompt, without an improvement phrase.
- B arms: the exact same prompt plus the separate sentence **`Improve it.`**
- Both arms get the same single full-resolution parent PNG, the same request settings and the same preservation/presentation constraints. Original creation prompt/IDs/hashes stay in provenance; no extra reference image or unlogged prose is added.
- Compare parent → ordinary resubmission, parent → improvement, and ordinary resubmission → improvement. Record color, detail, added clutter/landmarks, geographic drift and any style shift. Do not assume improvement is harmful or beneficial.
- R05–R08 repeat those four arms from the **same original parent bytes**, not from their first edit outputs.

## 7. Review procedure

1. Inspect the entire frame for coastline, ridge/lake/drainage, biome positions, site positions, landmark scale, extra features and forbidden decorations. Use the wireframe/recorded geography as authority.
2. At the same zoom, compare the mountain, forest, rock and coast/ocean regions. `review_regions.json` defines inspection windows; lock them after checking the first control, before scoring terms. Record separate matched-feature windows for the chosen Serevain comparison target, whose framing differs; do not pretend pixel-wise alignment. Never geometrically realign experimental results to conceal moved geography.
3. Use neutral condition IDs when displaying the review images; consult the keyword legend after describing what changed. Compare controls to each other before attributing every difference to a term.
4. Fill `scorecard.csv` with observed differences; all fields are currently blank. Suggested descriptive anchors: linework 0 none → 4 dominant; modeled shading 0 flat → 4 strongly volumetric; photographic texture 0 absent → 4 photographic; Serevain match 0 unlike → 4 close. High numbers are not automatically better. Describe hue, forest treatment and material changes in words.
5. Grade geography and site scale separately as pass/fail/uncertain. A style match with wrong geography is not a production candidate. Preserve the failed image; do not initiate a repair request inside the experiment.
6. Record contradictory repeats as uncertain. Do not publish a standardized style guide from one attractive image or from a combination that has never repeated.

## 8. Execution safeguards and outputs

- The matrix in `conditions.json` and `render_matrix.csv` is the execution specification. IDs, full prompt texts, settings, image inputs and dependency parents are fixed before a request.
- Log the actual request, input hashes, output hash/dimensions, returned model identifier if available, elapsed time and error status beside each trial. Never log access tokens. Copy no rejected result into Chosen automatically.
- Execute sequentially. An API/auth/empty-output failure is logged and stops the batch; there is no automatic billed retry or alternate model. An aesthetically unsuccessful but valid image remains a completed experimental observation, not a reason for an unplanned retry.
- No automatic second pass. Only the numbered improvement arms perform that operation.
- The preparation code does not invoke an API. The existing Vertex runner has not been executed or modified. The included `run_trials.py` adapter consumes the saved prompts verbatim, preserves original PNG input bytes and defaults to a no-network dry run. It stops on errors or unresolved previous submissions and does not automatically retry.

## 9. Converting evidence to a standardized style

After confirmation, write a compact style block using only the tested wording and combinations supported by the results. Document observed behavior and limitations; do not assume that synonyms, reordered clauses or newly merged wording are equivalent.

Transfer validation uses each continent's own correct geographic wireframe with the same confirmed style block and request method. **Avarra requires its connected, walkable southeast correction first; its selected delta image is not approved geography. The Vael's layout must be validated from written scenes and pre-existing battlemaps, not copied from a generated painting.** Nacre keeps its established outline and wild terrain. Validate those inputs before V01–V03; the three reserved transfer calls cannot run from guessed geometry. Reuse all existing lore/location/key data.

Matching Serevain on one wireframe does not yet establish cross-map consistency. If transfer fails, record what changed and design a bounded follow-up experiment. Do not restart a cycle of unrecorded whole-map repairs.
'''
(dest / 'TEST_PLAN.md').write_text(plan, encoding='utf-8')

summary = {'status': 'prepared_only', 'single_terms': len(terms), 'group_tests': len(groups),
           'initial_screen_renders': len(initial), 'confirmation_reserved': counts['4-confirmation'],
           'transfer_reserved': counts['5-transfer-validation'], 'maximum_reserved_renders': len(conditions),
           'image_requests_made': 0, 'folder': str(dest)}
write_json('preparation_summary.json', summary)

# Preparation checks: prompt isolation, controls, dependencies, and preservation.
assert conditions[0]['prompt'] == next(row['prompt'] for row in conditions if row['id'] == 'C00B')
for term in terms:
    row = next(row for row in conditions if row['id'] == term['id'])
    assert row['term_ids'] == [term['id']]
    assert row['prompt'] == baseline + '\n' + term['test_text'] + '.\n'
for family in ['I00', 'I01']:
    a = next(row for row in conditions if row['id'] == family + 'A')
    b = next(row for row in conditions if row['id'] == family + 'B')
    assert b['prompt'] == a['prompt'] + '\nImprove it.\n'
    assert a['parent_condition'] == b['parent_condition']
assert len({row['id'] for row in conditions}) == len(conditions)
assert len(initial) == 2 + len(terms) + len(groups) + 1 + 4
for locked in locks:
    assert sha(Path(locked['path'])) == locked['sha256'], locked['path']
assert not list((dest / 'trials').glob('*.png'))
print(json.dumps(summary))
