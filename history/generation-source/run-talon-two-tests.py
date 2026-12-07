from pathlib import Path
import base64
import json
import runpy
import sys
from PIL import Image

root = Path(r'C:\temp-new-content\continent-maps')
source = root / 'the-vael-continent-landscape-v3-improved-test-text-free.png'
which = sys.argv[1]
assert which in ['1', '2']
output = root / ('talon-try-' + which + '.png')
assert not output.exists(), 'Refusing to overwrite an existing test'
runner = runpy.run_path(r'C:\Work\DungeonDraft\Maps\WS\scripts\vertex_generate.py')
if which == '1':
    prompt = '''Keep the map exactly the same except for the black mask area in IMAGE 2. Everything outside that one black rectangle must remain exactly unchanged.

IMAGE 1 is the original full map. IMAGE 2 is the exact same size, 5056 x 3392, WHITE everywhere except ONE SMALL BLACK BOX around Vey's surface buildings, the misplaced tower, the road T-junction, and Talon's intended position. IMAGE 3 is a separate LOCAL WIREFRAME for that black box only. Rebuild the local drawing inside the box according to that wireframe. Do not apply the local wireframe to the whole continent. North means up within the black box, not the northern coast of the continent.

Within the single black box, replace the muddled buildings with two attractive small horizontal ELVEN residence/work houses on Vey's high wooded shelf: western house 1A and eastern house 1B. Give them graceful pale carved stone, elegant slightly swept grey-blue slate roofs, slender arches, fine leaf detailing and a subtle luminous elven finish. Integrate them cleanly with the trees and small courtyard. Vey's tower must be removed; Vey has no tall surface tower. Preserve the shelf's underlying contour and cliffs.

TALON OUTPOST belongs just NORTH of the T-junction on the northbound road toward Eagle's Nest. It is in the upper-right part of the masked box, above the east-west road, as shown in the local wireframe. Give it one compact square tower and two clearly readable small roofed annexes. It is separate from Vey's houses and must not be placed elsewhere on the continent.

The east-west road stays north of Vey. Going west from the T, three separate small south branches lead in order to the eastern cave approach, the public entrance and the cargo entrance. Keep all three separate. The eastern cave track joins the existing cave-side terrain below the box; do not invent a west cave. Keep the north road and T distinct and readable.

Keep the exact original painted art style, scale, colors, lighting and miniature detail. Keep all geography, every feature, the frame and compass outside the black rectangle exactly unchanged. Do not add text or labels. Return the same whole landscape map, native 4K, 5056 x 3392.'''
else:
    prompt = '''Keep the image exactly the same, but clean up and fine-tune the drawing. Keep the exact same map, geography, buildings, positions, scale, colors and painted art style. Make the existing architectural details clearer, cleaner and more refined, especially the elven houses. Preserve the coastline, mountains, rivers, roads, forests, all landmarks, frame and compass exactly. Do not add, remove or relocate features. No text or text labels. Return the same landscape 4K image.'''
(root / ('talon-try-' + which + '.prompt.txt')).write_text(prompt, encoding='utf-8')
payload = runner['build_payload'](prompt, [], aspect_ratio='3:2', image_size='4K')
with Image.open(source) as im:
    size = im.size
parts = payload['contents'][0]['parts']
parts += [{'text': 'IMAGE 1: Original map. Preserve its exact painted style and full composition.'}, {'inlineData': {'mimeType': 'image/jpeg', 'data': runner['encode_image'](source, max_dim=max(size))}}]
if which == '1':
    mask = root / 'talon-try-1-mask.png'
    with Image.open(mask) as im:
        assert im.size == size == (5056, 3392)
    for filename, caption in [
        ('talon-try-1-mask.png', 'IMAGE 2: Same-size edit mask. Only the ONE BLACK RECTANGLE may change; preserve WHITE areas.'),
        ('talon-try-1-wireframe.png', 'IMAGE 3: Separate LOCAL WIREFRAME. Fit this arrangement ONLY INSIDE THE BLACK RECTANGLE in image 2; use the painted style of image 1, never the diagram style.'),
    ]:
        parts += [{'text': caption}, {'inlineData': {'mimeType': 'image/png', 'data': base64.b64encode((root / filename).read_bytes()).decode('ascii')}}]
runner['run_generation'](payload, output)
with Image.open(output) as im:
    im.verify()
with Image.open(output) as im:
    assert im.size == (5056, 3392)
    preview = im.convert('RGB')
    preview.thumbnail((1600, 1600), Image.Resampling.LANCZOS)
    preview.save(root / ('talon-try-' + which + '-preview.jpg'), quality=94)
    print(json.dumps({'try': which, 'size': im.size, 'output': str(output)}))
