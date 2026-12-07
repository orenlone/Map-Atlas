from pathlib import Path
import base64
import json
import runpy
import sys
from PIL import Image

root = Path(r'C:\temp-new-content\continent-maps')
key = sys.argv[1]
assert key in ['avarra', 'serevain', 'nacre']
layout = json.loads((root / 'Other_Continents_Layout.json').read_text(encoding='utf-8'))
data = next(c for c in layout['continents'] if c['key'] == key)
basename = {'avarra': 'avarra-4k-v1', 'serevain': 'serevain-4k-v1', 'nacre': 'nacre-crown-4k-v1'}[key]
output = root / (basename + '.png')
assert not output.exists(), 'Refusing to overwrite an existing continent'
specific = {
    'avarra': '''A broad leaf-like wetland continent with a substantial western body, wooded low northwest ridges, deeply cut southern river mouths and a narrow eastern marsh projection. Preserve the exact provided broad silhouette and shoreline orientation. Rivers spread through the broad plain, divide around stable raised islands, and reach the southern brackish coast and eastern neck. Paint emerald wet forests, raised orchard islands, freshwater channels, natural gravel ridges, rich green marsh and tidal reeds. The land is a living river-and-island country, not one huge mountain range or uniformly flooded swamp. Permanent homes occupy high natural islands and ridges. The two hubs are small and distinct: Dawnmere on a raised inland island at the upper river junction; Bellwater downstream at the fresh-to-brackish transition. Fen Lantern is on the eastern marsh approach; the Sedge Neck continues to its east with drowned reeds, shoals and interrupted ground leading OUT TOWARD the distant mainland beyond this crop. Do not show the other continent or create a solid land bridge. Woodland enclaves occupy dry northwest ridges, orchard households lie centrally, river households and brackish steps farther south, and foothill gardens to the west. Use small graceful high-fantasy waterland architecture: low island houses, bridges, garden courts, modest mooring steps and raised paths. Boat channels are more important than grand paved roads. No frontier forts or dominant human military city.''',
    'serevain': '''A broad northern shoulder with an estuary approach and sheltered coves, a steep moist western coast, a wide southern foot and irregular old volcanic promontories on the eastern shore. Preserve the exact provided broad silhouette and orientation. The Resonant Mountains rise inland from the northwestern escarpment, with altitude snow near their crests, connected ridges and deeply cut valleys. Their western slopes are moist and wooded; the sheltered interior east of the ridge grades into dry grassland, warm stone terraces and old Cinder Uplands volcanic ridges. Living cultivated basins and small orchards occupy reliable water. Mountain runoff supplies a small headwater lake and river channels that descend toward those farms and lower outlets. Khar Dorum is the compact mountain settlement at a lake outlet in the northwest high country, not an enormous castle; Embercrown is a compact settlement on lower dry eastern/southeastern terraces. Salt Ladder marks the northwest coastal/escarpment approach; escarpment villages lie below the western ridge; spring compact terraces lie farther east; old volcanic ridges occupy the southeast; the northern estuary approach lies on the north shoulder. The small violet area in the guide is UNDERGROUND CAVERN INFORMATION, not surface blight: keep living ground above it, with a few minute cave openings in rock. Small stone terrace halls, mountain galleries, water channels and upland farm compounds express the region's varied high-fantasy cultures. No giant purple surface scar or continent-wide lava eruption.''',
    'nacre': '''A compact island continent shaped as the provided angular crescent/hook, with a broad northern arc, a deep western indentation, an eastern high spine and a shorter lower horn. Preserve its exact outline, proportions and orientation; do not stretch it into a long thin banana. A long convex eastern sea wall, exposed headlands, sheer cliffs, jagged reefs and narrow habitable shelves define its coast. The western indentation is not a functional harbor. Moist outer slopes support rich cloud forest; protected inner ledges support small gardens and short grass. High rock follows the eastern curve, with fine short streams, small falls, cisterns and water collection rather than a giant inland river or snow cap. Lumenreach is one compact scholarly settlement on the stable eastern-inner shelf marked by the square point, not a sprawling city. Windward Mooring is on a separate receiving ledge farther down the eastern curve; lower shelf refuges continue near the southern horn. Cliff-garden households occupy the broad northern-inner arc; cloud-forest sites lie near the eastern spine; exposed weather posts are at the northern rim; Reef Window is on the outer eastern side. Dots just beside the coast represent isolated rock shelves, not permission to enlarge the main island. Small refined magical scholarly buildings, cliff gardens, guest houses and instrument workshops fit the narrow shelves. Outside access is by maintained airship landing ledges: no docks, ships, sea-port city, long safe beach harbor or solid bridge to another continent. A few pale wisps of cliff mist may cross the cloud forest, preserving clear terrain visibility.''',
}[key]
locations = '\n'.join(f"- {s['name']}: ({s['position'][0]:g}, {s['position'][1]:g})" for s in data['hubs'] + data['sites'])
prompt = '''Create ONE finished illustrated fantasy CONTINENT MAP, LANDSCAPE 3:2, native 4K. Use the two supplied references with strictly separate roles.

IMAGE 1 is the geographic wireframe for THIS continent: its exact coastline silhouette, orientation, relative proportions, ridge axes, drainage paths, biome positions and location points govern the layout. Keep the whole landmass centered at the same reduced size, with the generous ocean margins already provided. Do not zoom the island to fill the frame. Most land stays inside roughly the central 60 percent of the image width and 65 percent of its height, with substantial open ocean on every side, including south. No other continent or accidental connected land cut off at the image edge.

IMAGE 2 supplies only the APPROVED PAINTED ART STYLE: dimensional cream limestone and shaded rock, high-angle sweeping pictorial perspective, finely painted natural forests, rich restrained colors, clear miniature architecture and subtle fine ink. It is a crop of terrain from the approved map, not this continent's geography. Do not copy its buildings, landform arrangement or coast. Paint the geography of image 1 with the craftsmanship and three-dimensional relief of image 2. Do not copy the wireframe's flat shapes, straight polygon corners or diagram appearance.

CONTINENT GEOGRAPHY AND LOCATION GUIDE:
''' + specific + '''

LOCATION ANCHORS, invisible planning metadata in the original 1000-by-800 construction grid (north up; image 1 already maps these positions onto the finished landscape canvas):
''' + locations + '''

The square points are the principal hubs; small dots are minor places. Retain their placement precisely, but render all as SMALL, clear painted settlement glyphs subordinate to a whole continent. A tiny site can be one or two attractive roofed buildings, a landing ledge, a shrine, a farm or a grove, as appropriate to its guide. Do not turn each dot into a sprawling city or a giant foreground landmark. Draw fine local paths only where they suit the actual terrain and settlement connections. Do not invent political borders or a grid of major roads.

Convert grey ridge axes into physically connected miniature mountain families with passes and valleys. Blue guide lines become fine naturally flowing waterways in the same positions, with organic tributary details and realistic mouths. Biome blocks become richly painted natural transitions, never visible rectangles. Shade the rocky relief and canopy layers with the same care as the approved style reference. Keep geography readable through the painterly depth. Add fine believable rocky shores, small coves, reefs, beaches or marsh fringes appropriate to this specific guide while retaining its broad silhouette. The continent is a living high-fantasy setting.

OCEAN AND PRESENTATION: generous softly painted blue-green ocean extends uninterrupted ALL THE WAY to the four image edges. Natural shallows and a modest coastal glow are fine. Keep the water calm and visually clean so this continent can later be arranged beside other maps. No decorative furniture anywhere: NO FRAME, NO BORDER, NO PARCHMENT EDGE, NO COMPASS, NO NORTH STAR, NO NORTH ARROW, NO SYMBOL ROSE, NO SCALE BAR, NO TITLE, NO TEXT, NO WORDS, NO NUMBERS, NO LOCATION LABELS, NO BANNERS, NO UI, NO INSETS. No artificial cutout rectangle around the island. Return only the same carefully painted continent surrounded by open ocean, LANDSCAPE 3:2, native 4K.'''
(root / (basename + '.prompt.txt')).write_text(prompt, encoding='utf-8')
runner = runpy.run_path(r'C:\Work\DungeonDraft\Maps\WS\scripts\vertex_generate.py')
payload = runner['build_payload'](prompt, [], aspect_ratio='3:2', image_size='4K')
parts = payload['contents'][0]['parts']
parts += [
    {'text': 'IMAGE 1: THIS CONTINENT GEOGRAPHIC WIREFRAME. Exact physical layout and generous ocean margins. Dots are tiny sites. Never copy the schematic rendering style.'},
    {'inlineData': {'mimeType': 'image/png', 'data': base64.b64encode((root / (key + '-generation-wireframe.png')).read_bytes()).decode('ascii')}},
    {'text': 'IMAGE 2: PAINTED STYLE ONLY. Match the beautiful modeled relief, fine painted textures, colors and miniature architecture. Do not copy any geographic placement or landmass shape from it. Final image has NO frame, compass, star or text.'},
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
    print(json.dumps({'continent': data['name'], 'size': im.size, 'master': str(output)}))
