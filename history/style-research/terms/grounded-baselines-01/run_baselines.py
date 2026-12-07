from pathlib import Path
import base64
import contextlib
from datetime import datetime, timezone
import hashlib
import io
import json
import runpy
import time
import urllib.error
from PIL import Image

root = Path(__file__).resolve().parent
source = root.parent / 'inputs' / 'serevain-generation-wireframe.png'
raw = source.read_bytes()
source_hash = hashlib.sha256(raw).hexdigest()
assert source_hash == '3cdf024c5b798b4a3fabf2c62abf39e0591def7084341c9c7098b6b0c13314bd'
api = runpy.run_path(r'C:\Work\DungeonDraft\Maps\WS\scripts\vertex_generate.py')

candidates = [
    ('B01', 'Softly painted — proposed anchor', 'Create a softly painted fantasy map illustration, using soft diffused light and even illumination across the map.'),
    ('B02', 'Soft gouache atlas', 'Create a softly painted fantasy atlas map in gouache, with smoothly blended color and hand-painted terrain. Use soft diffused light and even illumination across the map.'),
    ('B03', 'Soft watercolor with integrated contours', 'Create a softly painted fantasy map with translucent watercolor washes and delicate integrated ink contours. Use soft diffused light and even illumination across the map.'),
    ('B04', 'Sculpted painted terrain', 'Create a softly painted high-fantasy atlas illustration with sculpted painted terrain and textured painted forests. Use soft diffused light and even illumination across the map.'),
]

common = '''Use the attached Serevain geographic wireframe as the geographic plan.
Preserve its coastline, north-up orientation, relative proportions, framing, ridge axes, lake, waterways, region positions and marked location positions. Keep the complete landmass within the image with the wireframe's ocean margins.
Gray ridge lines indicate elevated terrain; blue lines indicate waterways. Colored region blocks mark geographic areas, not rectangular surface objects or finished artistic fills. Interpret those regions as continuous terrain in the stated painting style. The violet area denotes underground cavern country with living surface terrain; it is not a violet surface patch or crater field. Dots and squares mark site positions, not labels.
The northwestern high ground contains the mountain lake and connected ridges. Western slopes contain forest. The eastern interior contains the existing dry/volcanic country and cultivated terrace regions. Maintain these regions and the drainage relationships in the wireframe. Do not introduce additional rivers, landmasses, settlements or agricultural areas.
Keep marked sites at their established positions and at continental scale: an entire settlement mark occupies at most 1-4 pixels at the requested output size. Preserve route connections without enlarging structures.
Use clear color variation across vegetation, rock and water. Keep illumination diffuse and even, without a dominant light direction.
Return a landscape 3:2 image at native 1K, 1264 x 848, with no text, labels, numbers, frame, compass, North Star, north arrow, scale bar or inset.
'''

records = []
for identifier, label, art in candidates:
    prompt = art + '\n\n' + common
    assert 'shadow' not in prompt.lower()
    record = {'id':identifier, 'label':label, 'artistic_anchor':art, 'prompt':prompt,
              'source':str(source), 'source_sha256':source_hash,
              'output':str(root/(identifier+'.png')), 'status':'pending'}
    records.append(record)
    path = root/(identifier+'.prompt.txt')
    if path.exists(): assert path.read_text(encoding='utf-8') == prompt
    else: path.write_bytes(prompt.encode('utf-8'))

(root/'candidates.json').write_text(json.dumps(records,indent=2),encoding='utf-8')
(root/'common-geography.txt').write_bytes(common.encode('utf-8'))

def index():
    notes_path = root/'observations.json'
    notes=json.loads(notes_path.read_text(encoding='utf-8')) if notes_path.exists() else {}
    text='''# Grounded baseline candidates — 1K

Four whole artistic briefs for selection, not isolated-word causal tests. The same wireframe, geography body, resolution and diffuse lighting are used throughout. Artistic grounding is at the beginning of every prompt. The earlier term experiment remains paused. No automatic improvement passes.

| Candidate | Image | Exact prompt | Observed notes |
| --- | --- | --- | --- |
'''
    for r in records:
        p=Path(r['output'])
        link=f'[Open image]({p.as_posix()})' if p.exists() else 'Rendering / pending'
        note=notes.get(r['id'],'Review pending.' if p.exists() else '')
        text+=f"| {r['id']} — {r['label']} | {link} | [Prompt]({(root/(r['id']+'.prompt.txt')).as_posix()}) | {note} |\n"
    (root/'INDEX.md').write_text(text,encoding='utf-8')

index()
for r in records:
    identifier=r['id']; output=Path(r['output'])
    if output.exists():
        assert output.with_suffix('.result.json').exists(), 'Unresolved existing output; preserve and inspect.'
        print('SKIP '+identifier,flush=True);continue
    payload=api['build_payload'](r['prompt'],[],aspect_ratio='3:2',image_size='1K')
    payload['generationConfig']['responseModalities']=['TEXT','IMAGE']
    payload['contents'][0]['parts'].append({'inlineData':{'mimeType':'image/png','data':base64.b64encode(raw).decode('ascii')}})
    data=json.dumps(payload,ensure_ascii=False,separators=(',',':')).encode('utf-8')
    output.with_suffix('.request.json').write_bytes(data)
    attempt=0
    while True:
        attempt+=1
        capture=io.StringIO()
        try:
            with contextlib.redirect_stdout(capture),contextlib.redirect_stderr(capture):
                api['run_generation'](payload,output)
            break
        except urllib.error.HTTPError as exc:
            if exc.code != 429: raise
            delay=min(30*attempt,60)
            with output.with_suffix('.rate-limits.jsonl').open('a',encoding='utf-8') as f:
                f.write(json.dumps({'status':429,'attempt':attempt,'delay_seconds':delay})+'\n')
            print(f'RATE LIMIT {identifier}; waiting {delay}s before identical retry.',flush=True)
            time.sleep(delay)
    with Image.open(output) as im:
        assert im.format=='PNG' and im.size==(1264,848)
        im.verify()
    assert hashlib.sha256(source.read_bytes()).hexdigest()==source_hash
    result={**r,'status':'complete','size':[1264,848],'request_sha256':hashlib.sha256(data).hexdigest(),
            'output_sha256':hashlib.sha256(output.read_bytes()).hexdigest(),
            'completed_utc':datetime.now(timezone.utc).isoformat()}
    output.with_suffix('.result.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    output.with_suffix('.runner.log').write_text(capture.getvalue(),encoding='utf-8')
    index()
    print('COMPLETE '+identifier+' '+str(output),flush=True)
    time.sleep(8)
