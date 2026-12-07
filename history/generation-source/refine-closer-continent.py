from pathlib import Path
import base64
import json
import runpy
import sys
from PIL import Image

root = Path(r'C:\temp-new-content\continent-maps')
key = sys.argv[1]
assert key in ['avarra', 'serevain', 'nacre']
record = next(r for r in json.loads((root / 'Closer_Continent_Inputs.json').read_text(encoding='utf-8')) if r['key'] == key)
basename = {'avarra': 'avarra-closer-v1', 'serevain': 'serevain-closer-v1', 'nacre': 'nacre-crown-closer-v1'}[key]
output = root / (basename + '.png')
assert not output.exists(), 'Refusing to overwrite an existing version'
specific = {
    'avarra': 'Preserve the LOW WOODED HILLS, the river-island hubs, the orchard islands, all tributaries, wetland channels and eastern marsh neck. Refine the hills with natural rock and trees while keeping them LOW; do not turn them into an alpine wall. Maintain the exact raised island settlements and brackish tidal steps already shown.',
    'serevain': 'Preserve the northwestern high mountain lake and snow, the western wooded escarpment, living cultivated terraces and drier eastern old volcanic ridges. Refine the mountain stone halls and upland households without enlarging their footprints. The pale cavern margin represents underground inhabited country, not an evil wasteland; do not add undead features or new eruptions.',
    'nacre': 'Preserve this exact crescent/hook outline, the cliff spine, forested eastern shelves, northern cliff gardens, lower refuges and the existing small structures. Refine the stone, cloud-forest canopies, tiny gardens and scholarly houses. Preserve the original streams and landing ledges. Do not create a seaport, ships or new harbor. Do not stretch the island or change its horns.',
}[key]
prompt = '''Refine IMAGE 1 into a more detailed, more polished LANDSCAPE 4K version of EXACTLY THE SAME continent map. This input is already cropped to the desired CLOSER FRAMING. Keep that exact composition: the continent is larger in the picture than before, with the full coast visible and a modest ocean margin all around. Do not zoom back out or add more ocean padding.

IMAGE 1 is the approved map and governs ALL GEOGRAPHY: retain its exact coastline, island proportions, orientation, mountain positions, river paths, forests, settlements, building footprints, landing sites and road layout. Do not add, remove or relocate features. Do not add new settlements or structures to make the map seem more detailed.

IMAGE 2 is the approved VAEL PAINTING STYLE reference only. Match its higher level of refinement and beautiful dimensional rendering: nuanced painterly light on carved rock, natural warm cream limestone, fine selective ink, rich varied foliage, delicate shadow transitions, luminous natural color and crisp miniature architectural detail. The goal is to bring image 1 up to that same finished quality. Do not copy the Vael's geography, cliffs or buildings into this continent.

Improve quality THROUGH FINER RENDERING OF EXISTING FEATURES: individual layered tree crowns rather than repeated blobs; finely shaded rock strata and weathered cliff faces rather than simple outlines; clean detailed roofs, windows, stonework and garden edges on existing small buildings; clear riverbanks, tiny rapids where appropriate and subtle water reflections; richer variation and depth within existing woods, hills, farms, marshes and beaches. Keep recognizable small high-fantasy communities rather than replacing them with large castles. The closer framing gives more pixels to these existing details. Preserve the existing terrain heights and physical geography. Keep the detailed high-angle pictorial painting of the style master, not a flat schematic or thick cartoon drawing.

REGION-SPECIFIC PRESERVATION:
''' + specific + '''

No decorative furniture: no frame or border, no compass, no north star, no north arrow, no scale bar, no banner, no title, no text, no names, no labels, no numbers, no insets. Only the refined continent and its ocean. Maintain the closer composition of IMAGE 1 and its exact map layout. Native 4K, landscape 3:2, 5056 x 3392. Return only the finished image.'''
(root / (basename + '.prompt.txt')).write_text(prompt, encoding='utf-8')
runner = runpy.run_path(r'C:\Work\DungeonDraft\Maps\WS\scripts\vertex_generate.py')
payload = runner['build_payload'](prompt, [], aspect_ratio='3:2', image_size='4K')
payload['contents'][0]['parts'] += [
    {'text': 'IMAGE 1: APPROVED CONTINENT MAP, already framed closer. Preserve its precise geography and composition; refine only the existing drawing.'},
    {'inlineData': {'mimeType': 'image/jpeg', 'data': base64.b64encode((root / record['input']).read_bytes()).decode('ascii')}},
    {'text': 'IMAGE 2: APPROVED VAEL PAINTERLY FINISH AND DETAIL ONLY. Match this refined art quality; do not transfer its layout or features.'},
    {'inlineData': {'mimeType': 'image/jpeg', 'data': base64.b64encode((root / 'painted-continent-style-reference.jpg').read_bytes()).decode('ascii')}},
]
runner['run_generation'](payload, output)
with Image.open(output) as im:
    im.verify()
with Image.open(output) as im:
    assert im.format == 'PNG' and im.size == (5056, 3392)
    preview = im.convert('RGB')
    preview.thumbnail((1600, 1600), Image.Resampling.LANCZOS)
    preview.save(root / (basename + '-preview.jpg'), quality=94)
    print(json.dumps({'continent': key, 'size': im.size, 'output': str(output)}))
