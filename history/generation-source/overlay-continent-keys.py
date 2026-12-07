"""Create separate marker layers, keyed copies, and a location list.

The source master PNGs are never changed. Run only after all closer masters
exist and have been reviewed. Change marker coordinates in the JSON rather
than regenerating the artwork. Use a new version argument to retain exports.
"""
from pathlib import Path
import csv
import hashlib
import json
import math
import sys
from PIL import Image, ImageChops, ImageDraw, ImageFont

root = Path(r'C:\temp-new-content')
maps_root = root / 'continent-maps'
keys_root = root / 'map-keys'
version = sys.argv[1] if len(sys.argv) > 1 else 'v1'
assert version.isalnum(), 'Use a simple version such as v1 or v2'
output_root = keys_root / ('continent-key-set-' + version)
assert not output_root.exists(), 'Use a new version; existing exports are preserved'
metadata = json.loads((keys_root / 'Continent_Key_Markers.json').read_text(encoding='utf-8'))
crops = {r['key']: r for r in json.loads((maps_root / 'Closer_Continent_Inputs.json').read_text(encoding='utf-8'))}
font_path = Path(r'C:\Windows\Fonts\arialbd.ttf')
assert font_path.is_file(), 'Required Windows font is missing'
for record in metadata['maps']:
    assert (maps_root / record['source']).is_file(), 'Closer master is not ready: ' + record['source']
output_root.mkdir()

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def marker_patch(code, radius=22):
    # Supersample just the tiny marker patch, not the entire 4K image.
    scale = 3
    edge = radius * 2 + 6
    patch = Image.new('RGBA', (edge * scale, edge * scale), (0, 0, 0, 0))
    draw = ImageDraw.Draw(patch)
    center = edge * scale / 2
    draw.ellipse((3 * scale, 3 * scale, (edge - 3) * scale, (edge - 3) * scale),
                 fill=(250, 246, 232, 242), outline=(44, 44, 40, 255), width=2 * scale)
    size = (18 if len(code) == 2 else 16) * scale
    font = ImageFont.truetype(str(font_path), size)
    draw.text((center, center), code, font=font, anchor='mm', fill=(27, 30, 29, 255))
    return patch.resize((edge, edge), Image.Resampling.LANCZOS)

csv_rows = []
manifest = []
markdown = '# Continent map keys\n\nTiny coded circles are on separate transparent PNG layers. The clean masters are unchanged. Keyed PNGs are convenient flattened copies. Locations are indexed by continent: A = The Vael, B = Avarra, C = Serevain, D = The Nacre Crown. Coordinates refer to the illustrative maps, not measured travel distances.\n'
for record in metadata['maps']:
    source = maps_root / record['source']
    original_hash = sha(source)
    with Image.open(source) as im:
        assert im.size == (5056, 3392)
        clean = im.convert('RGB')
        info = im.info.copy()
    w, h = clean.size
    layer = Image.new('RGBA', clean.size, (0, 0, 0, 0))
    positions = []
    for item in record['markers']:
        x, y = item['previous_preview_xy']
        if record['transform_from_previous_preview']:
            crop = crops[record['key']]
            sw, sh = crop['source_size']
            left, top, right, bottom = crop['crop_box']
            px = (x * sw / 1600 - left) / (right - left) * w
            py = (y * sh / 1073 - top) / (bottom - top) * h
        else:
            px, py = x / 1600 * w, y / 1073 * h
        # Place the tiny code beside the site rather than over its roof mark.
        px, py = round(px + 32), round(py - 24)
        assert 30 <= px < w - 30 and 30 <= py < h - 30, 'Marker outside map: ' + item['code']
        for other_code, ox, oy in positions:
            assert math.hypot(px - ox, py - oy) >= 57, 'Overlapping marker circles: ' + item['code'] + '/' + other_code
        positions.append((item['code'], px, py))
        patch = marker_patch(item['code'])
        layer.alpha_composite(patch, (px - patch.width // 2, py - patch.height // 2))
        csv_rows.append({'Continent': record['name'], 'Key': item['code'], 'Location': item['name'],
                         'Notes': item['notes'], 'PixelX': px, 'PixelY': py})
    keyed = Image.alpha_composite(clean.convert('RGBA'), layer).convert('RGB')
    alpha = layer.getchannel('A')
    untouched = alpha.point(lambda v: 255 if v == 0 else 0)
    changed = ImageChops.difference(clean, keyed)
    leak = ImageChops.multiply(changed, Image.merge('RGB', (untouched, untouched, untouched)))
    assert leak.getbbox() is None, 'Unexpected change outside the label layer'
    layer_path = output_root / (record['key'] + '-transparent-overlay.png')
    keyed_path = output_root / (record['key'] + '-keyed-4k.png')
    layer.save(layer_path)
    save_options = {'icc_profile': info['icc_profile']} if 'icc_profile' in info else {}
    keyed.save(keyed_path, **save_options)
    preview = keyed.copy()
    preview.thumbnail((1600, 1600), Image.Resampling.LANCZOS)
    preview.save(output_root / (record['key'] + '-keyed-preview.jpg'), quality=94)
    assert sha(source) == original_hash, 'The source master changed'
    manifest.append({'continent': record['name'], 'clean_master': str(source), 'source_sha256': original_hash,
                     'keyed_map': str(keyed_path), 'transparent_overlay': str(layer_path),
                     'size': [w, h], 'markers': positions, 'outside_overlay_unchanged': True})
    markdown += '\n## ' + record['name'] + '\n\n'
    markdown += f'[Keyed 4K map]({keyed_path.as_posix()}) · [Transparent overlay]({layer_path.as_posix()}) · [Clean master]({source.as_posix()})\n\n'
    markdown += '| Key | Location | Notes |\n| --- | --- | --- |\n'
    for item in record['markers']:
        markdown += f"| {item['code']} | {item['name']} | {item['notes']} |\n"
with (output_root / 'continent-locations.csv').open('w', newline='', encoding='utf-8-sig') as f:
    writer = csv.DictWriter(f, fieldnames=['Continent', 'Key', 'Location', 'Notes', 'PixelX', 'PixelY'])
    writer.writeheader()
    writer.writerows(csv_rows)
(output_root / 'Continent_Location_Key.md').write_text(markdown, encoding='utf-8')
(output_root / 'overlay-verification.json').write_text(json.dumps(manifest, indent=2), encoding='utf-8')
print(json.dumps({'maps': len(manifest), 'locations': len(csv_rows), 'folder': str(output_root),
                  'all_originals_preserved': True, 'outside_label_layers_unchanged': True}))
