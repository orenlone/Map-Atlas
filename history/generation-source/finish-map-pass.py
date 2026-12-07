from pathlib import Path
import base64
import json
import runpy
import sys
import time
import urllib.error
from PIL import Image

root = Path(r'C:\temp-new-content\continent-maps')
runner = runpy.run_path(r'C:\Work\DungeonDraft\Maps\WS\scripts\vertex_generate.py')
improve_prompt = 'no frame, no north star, no text or labels, keep everything in the image the same but improve it.'

def render(name, source, prompt, style=False):
    out = root / (name + '.png')
    if out.exists():
        with Image.open(out) as im:
            assert im.size == (5056, 3392), 'Existing output has unexpected dimensions'
        print('CHECKPOINT: keeping existing ' + out.name, flush=True)
        return out
    (root / (name + '.prompt.txt')).write_text(prompt, encoding='utf-8')
    payload = runner['build_payload'](prompt, [], aspect_ratio='3:2', image_size='4K')
    payload['generationConfig']['responseModalities'] = ['TEXT', 'IMAGE']
    with Image.open(source) as im:
        dim = max(im.size)
    parts = payload['contents'][0]['parts']
    parts += [{'text': 'IMAGE 1: the actual image to edit. Preserve its geography and composition.'},
              {'inlineData': {'mimeType': 'image/jpeg', 'data': runner['encode_image'](source, max_dim=dim)}}]
    if style:
        parts += [{'text': 'IMAGE 2: approved Vael painted finish and color reference ONLY. Do not copy its geography or oversized buildings. Match its rich painterly modeling.'},
                  {'inlineData': {'mimeType': 'image/jpeg', 'data': base64.b64encode((root / 'painted-continent-style-reference.jpg').read_bytes()).decode('ascii')}}]
    for attempt in range(1, 9):
        print(f'START {name}, attempt {attempt}', flush=True)
        try:
            runner['run_generation'](payload, out)
            break
        except (urllib.error.HTTPError, urllib.error.URLError, RuntimeError, TimeoutError) as exc:
            if out.exists():
                raise
            transient = isinstance(exc, (urllib.error.URLError, TimeoutError)) or (
                isinstance(exc, urllib.error.HTTPError) and exc.code in (429, 500, 502, 503, 504)
            ) or (isinstance(exc, RuntimeError) and ('inlineData' in str(exc) or 'No candidates' in str(exc)))
            if not transient or attempt == 8:
                raise
            pause = min(15 * attempt, 60)
            print(f'TRANSIENT {name}: {type(exc).__name__}; retrying sequentially after {pause}s', flush=True)
            time.sleep(pause)
    with Image.open(out) as im:
        im.verify()
    with Image.open(out) as im:
        assert im.format == 'PNG' and im.size == (5056, 3392)
        prev = im.convert('RGB')
        prev.thumbnail((1600, 1600), Image.Resampling.LANCZOS)
        prev.save(root / (name + '-preview.jpg'), quality=94)
    print('COMPLETE ' + str(out), flush=True)
    return out

def clean_vael():
    prompt = '''Keep this exact map and its painting exactly the same. Remove ONLY the ornate decorative frame around the outside edge and the compass/north-star rose at the lower left, including its radiating guide lines and any decorative ruling lines over the ocean. Seamlessly continue the adjoining painted blue ocean/background into the former decoration areas, and continue the immediately adjoining land texture only where it already touches the edge. Do not zoom, reframe, move or redesign the continent. Keep every existing town, elven building, tower, cliff, tree, river, road, shoreline, color and shadow exactly as it is. No replacement frame, compass, star, north arrow, title, scale bar, text or labels. The blue ocean/background must reach the image edges naturally. Return the same landscape 4K image, 5056 x 3392.'''
    return render('the-vael-clean-master-v1', root / 'talon-try-1-no-border.png', prompt)

def finish_vael_cleanup():
    prompt = '''Keep this exact map and every detail exactly the same, except remove the tiny isolated cream-colored compass-remnant/blob in the open ocean just west of the southwestern marsh coast, near 9.6 percent from the left and 77.8 percent down the image. Fill only that tiny blemish with the matching adjacent blue ocean texture. Do not alter any mainland coast, real coastal rocks, land, town, tree, mountain, river, road, color or composition. Do not add anything. No frame, no compass or north star, no text or labels. Return the same landscape 4K image.'''
    return render('the-vael-clean-master-v2', root / 'the-vael-clean-master-v1.png', prompt)

def scale_first(key):
    if key == 'nacre':
        source = root / 'nacre-crown-closer-v1.png'
        prefix = 'nacre-crown'
    else:
        source = root / (key + '-closer-v1-input.jpg')
        prefix = key
    regional = {
        'avarra': 'Retain low wooded hills, natural raised river islands, orchard country, wetland channels, the two hub positions and eastern marsh neck. Do not turn its low hills into a high alpine range.',
        'serevain': 'Retain the northwestern mountain lake and high ridges, western forest, eastern dry/old volcanic country, living terraces and inhabited cavern margins. Do not turn the cavern region into surface necrotic blight.',
        'nacre': 'Retain the exact crescent/hook coast and horns, eastern cliff spine, cloud forest, existing garden country, landing-site positions and short stream system. Landing ledges are for airships; do not create a seaport.',
    }[key]
    prompt = '''Keep the exact continent geography, closer framing, coast, mountains, rivers, forests, biome positions, roads, and location positions of IMAGE 1. Preserve the complete visible shoreline and current ocean margins. This is a CONTINENT, not a village-scale adventure map.

The existing town and building pictures are FAR TOO LARGE. Correct only the scale of the built symbols: shrink EVERY town, city, tower, individual building, landing platform and other built landmark to about ONE THIRTIETH of its current width and height, keeping each site at the same geographic point. At native 5056-pixel width, a whole settlement should be only a minute 5-15-pixel cluster of roof specks, with individual houses smaller still. Tiny sites can be barely visible. Do not magnify architecture for readability; coded circles will be added later by Python. Remove oversized old building outlines and restore the natural ground they used to cover. Natural islands, hills, cliffs, coastlines and river valleys keep their existing extent. Agricultural regions may remain, but large individual garden/terrace blocks become fine distant field texture, not continent-sized household gardens. Roads are fine distant threads.

Put all artistic refinement into the actual CONTINENT TERRAIN: richly modeled warm cream rock with deep cool shadows, fine natural forest texture, subtle atmospheric depth, varied rich vegetation, believable coast and finely painted water. Match IMAGE 2's refined painted Vael finish and color quality while preserving IMAGE 1's geography. Do not copy the Vael's oversized architecture. Keep the painting dimensional and richly colored, not a flat diagram or coarse cartoon. Do not add, remove or relocate named sites, river branches or landmasses.

''' + regional + '''

No frame, no compass, no north star, no north arrow, no scale bar, no text, no letters, no labels, no banners, no title, no inset. Return the same closer continent at native landscape 4K, 5056 x 3392, with tiny properly scaled settlement marks.'''
    return render(prefix + '-closer-v2-scaled', source, prompt, style=True)

def improve(key):
    prefix = 'nacre-crown' if key == 'nacre' else key
    terrain = root / (prefix + '-closer-v2-terrain.png')
    corrected = root / (prefix + '-closer-v2-scaled-corrected.png')
    source = terrain if terrain.exists() else corrected if corrected.exists() else root / (prefix + '-closer-v2-scaled.png')
    return render(prefix + '-closer-v2-improved', source, improve_prompt)

def correct_scale(key):
    prefix = 'nacre-crown' if key == 'nacre' else key
    prompt = '''Keep this exact map, but REMOVE ALL of the oversized building pictures. This is a huge CONTINENT, not a local village map. Replace EVERY town, castle, house, tower, dock, landing platform and built landmark with only a TINY DISTANT DOT OR CLUSTER OF ROOF SPECKS at the SAME LOCATION. Make the built symbols about 95 percent smaller in both width and height. No individually readable houses or towers at this scale. Restore the original natural ground where the oversized building pictures were. Keep all coastlines, islands, mountains, rock, forests, rivers, roads, agricultural regions, colors, painting style and framing exactly unchanged. Do not move any site or add any site. Tiny site positions will be identified later with a separate map key. No frame, no north star, no compass, no text or labels. Return the same landscape 4K map.'''
    return render(prefix + '-closer-v2-scaled-corrected', root / (prefix + '-closer-v2-scaled.png'), prompt)

def remove_oversized_symbols(key):
    prefix = 'nacre-crown' if key == 'nacre' else key
    prompt = '''Keep this exact continent map and painting, but REMOVE EVERY building, town picture, house, tower, castle, dock and built landmark. Do not replace them with more little buildings, dots, villages or clusters. Restore the unaltered natural ground beneath the former buildings. At the physical scale of a whole continent, these structures would be invisible; their exact locations will be shown later by separate tiny Python map-key circles. Keep all coastline, islands, natural rock, mountains, cliffs, forest, rivers, fine roads, agricultural land-use texture and ocean exactly unchanged. Where a huge artificial staircase or wall was drawn, keep the terrain and only the fine route line. Do not add any features. No text, labels, frame, compass or north star. Return the same landscape native 4K map.'''
    return render(prefix + '-closer-v2-terrain', root / (prefix + '-closer-v2-scaled-corrected.png'), prompt)

def final_continental_scale(key):
    prefix = 'nacre-crown' if key == 'nacre' else key
    prompt = '''Keep this exact painted continent map, its richer color, fine texture and all physical geography exactly the same. Remove EVERY visible drawing of a house, town, village, castle, tower, pier or architectural landmark. Fill only those former building areas with the matching natural ground already around them. Do NOT replace them with any other buildings, dots, village clusters or new landmarks. At this continental scale, actual buildings would not be individually visible. The settlement locations have already been recorded separately and will be indicated by tiny coded Python overlays, not giant painted architecture. Preserve the exact existing coastline, mountains, cliffs, forests, rivers, fine road alignments, agricultural land-use texture, fields, water, orientation and framing. Keep the refined painted finish and color of this image. Do not add anything. No frame, no north star, no compass, no text or labels. Return the same native 4K landscape image.'''
    return render(prefix + '-closer-v2-final', root / (prefix + '-closer-v2-improved.png'), prompt)

mode = sys.argv[1]
if mode == 'vael':
    clean_vael()
elif mode == 'first-passes':
    for key in ['avarra', 'serevain', 'nacre']:
        scale_first(key)
elif mode == 'improve-passes':
    for key in ['avarra', 'serevain', 'nacre']:
        improve(key)
elif mode == 'scale-corrections':
    for key in ['serevain', 'nacre']:
        correct_scale(key)
elif mode == 'terrain-scale':
    for key in ['serevain', 'nacre']:
        remove_oversized_symbols(key)
elif mode == 'final-passes':
    for key in ['avarra', 'serevain', 'nacre']:
        improve(key)
    finish_vael_cleanup()
elif mode == 'final-scale':
    for key in ['avarra', 'serevain', 'nacre']:
        final_continental_scale(key)
else:
    raise ValueError('Unknown mode')
