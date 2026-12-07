from pathlib import Path
import base64
import hashlib
import json
import runpy
import sys
import time
import urllib.error
from PIL import Image

root = Path(r'C:\temp-new-content\continent-maps')
api = runpy.run_path(r'C:\Work\DungeonDraft\Maps\WS\scripts\vertex_generate.py')
improve_prompt = 'no frame, no north star, no text or labels, keep everything in the image the same but improve it.'

def submit(name, prompt, references):
    target = root / (name + '.png')
    if target.exists():
        with Image.open(target) as im:
            assert im.size == (5056, 3392)
        print('CHECKPOINT: ' + target.name, flush=True)
        return target
    (root / (name + '.prompt.txt')).write_text(prompt, encoding='utf-8')
    payload = api['build_payload'](prompt, [], aspect_ratio='3:2', image_size='4K')
    payload['generationConfig']['responseModalities'] = ['TEXT', 'IMAGE']
    provenance = []
    for filename, role in references:
        source = root / filename
        raw = source.read_bytes()
        with Image.open(source) as im:
            size = list(im.size)
        payload['contents'][0]['parts'].extend([
            {'text': role},
            {'inlineData': {'mimeType': 'image/jpeg' if source.suffix.lower() in ('.jpg', '.jpeg') else 'image/png', 'data': base64.b64encode(raw).decode('ascii')}}
        ])
        provenance.append({'file': str(source), 'role': role, 'size': size,
                           'sha256': hashlib.sha256(raw).hexdigest(), 'input_encoding': 'original file bytes; no resizing or recompression'})
    (root / (name + '.inputs.json')).write_text(json.dumps(provenance, indent=2), encoding='utf-8')
    for attempt in range(1, 5):
        print(f'START {name} attempt {attempt}', flush=True)
        try:
            api['run_generation'](payload, target)
            break
        except (urllib.error.HTTPError, RuntimeError) as exc:
            transient = (isinstance(exc, urllib.error.HTTPError) and exc.code in (429, 500, 502, 503, 504)) or (isinstance(exc, RuntimeError) and ('inlineData' in str(exc) or 'No candidates' in str(exc)))
            if target.exists() or not transient or attempt == 4:
                raise
            print('Transient rejection/empty response; retrying sequentially.', flush=True)
            time.sleep(min(15 * attempt, 45))
    with Image.open(target) as im:
        assert im.size == (5056, 3392)
        im.verify()
    with Image.open(target) as im:
        preview = im.convert('RGB')
        preview.thumbnail((1600, 1600), Image.Resampling.LANCZOS)
        preview.save(root / (name + '-preview.jpg'), quality=95)
    print('COMPLETE ' + str(target), flush=True)
    return target

avarra_prompt = '''Paint a NEW finished high-fantasy CONTINENT MAP FROM SCRATCH, landscape 3:2 at native 4K. IMAGE 1 is the analytical geography wireframe and controls the silhouette, orientation, drainage, biome positions and site anchors. IMAGE 2 is a painting-craft reference ONLY: use its fine dimensional terrain rendering, subtle ink and sophisticated detail. Do not copy any of its geography or buildings. Do not copy its muted palette. Do not trace a previous painted Avarra map: no painted Avarra map is supplied.

COLOR IS ESSENTIAL. Give this map a rich, varied, fully colored fantasy palette with clearly different local colors, not a brown/olive earth-tone wash. Deep sapphire and cobalt blue open ocean; luminous turquoise and aquamarine shallows; clear blue freshwater channels; deep emerald and blue-green woodland; vivid jade and fresh spring-green river plains; distinct golden-green meadow and warm amber grass on dry ridges; reddish and copper accents in mixed woodland; small plum and rose flowering-grove accents; cool slate and lavender exposed rock with warm sunlit edges. Maintain distinct hue families across the land, not just different brightnesses of the same muddy olive. Use strong warm/cool separation, rich midtones, atmospheric blue-violet shadows and clean luminous highlights. The colors should feel lush and intentional like an excellent painted fantasy atlas, with carefully shaded terrain and fine detail. Color variety comes from different vegetation, geology and water depth; no arbitrary rainbow stripes, posterization, flat diagram fills or neon outlines.

AVARRA GEOGRAPHY: broad leaf-like western land, deeply incised southern river mouths and an eastern marsh projection toward The Vael. Low wooded northwest ridges ONLY; most of the continent is fertile low river plain, not alpine mountains. Rivers follow the wireframe's paths and split around stable raised islands and natural gravel ridges. Central orchard islands and living wetland mosaics lead to southern brackish reeds and tidal mouths. Keep large areas of connected land: do not break the whole continent into scattered offshore islands or replace its river valleys with huge sea straits. Natural continuous transitions replace the wireframe's rectangular biome blocks. Organic coves and detailed marsh fringes soften the polygonal guide coast without changing the broad outline. Fine shaded vegetation masses and distant canopy texture convey a huge continent, rather than individually enormous trees. Agricultural country is subtle fine land-use texture rather than giant individual farm plots. Retain complete coast and the wireframe's closer framing, with comfortable ocean margins on every side.

Location planning metadata, not labels: Dawnmere at the upper river junction's raised inland island; Bellwater downstream at the freshwater/brackish transition; Fen Lantern on the far eastern marsh approach; Sedge Neck inland of it toward the mainland. Dry woodland enclaves on northwest ridges, orchards centrally, brackish steps farther south, foothill gardens west. The guide's square points are hubs and dots are smaller sites. All are tiny in relation to a continent. Architecture may be invisible at this distance; at most minute roof specks under about 8 pixels for an entire cluster in the 5056-wide output. No readable individual houses, enormous towers, decorative castle icons or village scenes. Later Python key circles identify sites; never enlarge them for readability. Water travel is important, and paths are fine threads.

Deliver refined, detailed, richly colored, dimensional painted terrain. No frame, no border, no compass or North Star, no north arrow, no text, no labels, no numbers, no banners, no scale bar, no grid, no inset. Ocean reaches all four image edges. Native landscape 4K.'''

talon_prompt = '''Keep this EXACT supplied map, its composition, geography, palette, all its buildings and all other artwork the same. Remove ONLY the decorative frame around the outside of the image and the entire North Star/compass rose in the lower-left ocean, including its radiating ruling lines and the thin straight decorative lines extending across the ocean. Seamlessly continue the adjacent ocean painting into those former decoration areas; preserve the existing land even where it approaches the edge. Do not zoom, crop, reposition or redesign anything. Do not substitute another version of this map.

At the highest available native output resolution, refine pixelated or blocky details while preserving the exact design: clean fine inkwork, natural continuous texture, crisp existing architectural detail, forest and rock detail, and smooth painted shading. Preserve building positions, proportions, shapes and colors. No invented structures, no changes to the roads, coasts, forests, mountain ranges, river courses, cliff shelves, gardens or landmarks. No plastic smoothing, sharpening halos or new stylistic treatment. The original full-resolution PNG is supplied, not a thumbnail. Return native landscape 4K, with the same aspect ratio. No replacement frame, North Star, compass, north arrow, text or labels.'''

mode = sys.argv[1]
if mode == 'finished-fullres':
    jobs = [
        ('the-vael-full-resolution-v1', 'talon-try-2-no-frame-no-star-v1.png', 'The finished Vael map: preserve its exact coast, connected mountain ranges, all roads/rivers, every current building and landmark position, ravine/cliff relationships, palette and framing. Keep the existing architecture designs and scale. Do not redesign or relocate anything.'),
        ('avarra-full-resolution-v1', 'avarra-southeast-hills-v4-final.png', 'The finished corrected Avarra map: preserve its connected walkable southern/southeastern hills, central river islands and their main channels, all four existing small adventure sites, rich varied colors and framing. Do not restore delta fans or coastal micro-island/channel mazes, do not add cave openings, do not duplicate sites or enlarge landmarks.'),
        ('serevain-full-resolution-v1', 'serevain-closer-v2-final.png', 'The finished Serevain map: preserve its exact coastline, northwestern mountains and lake, western forest, central inhabited cavern-margin country, eastern dry/volcanic terrain, rivers, existing routes and all locations. Do not turn cavern country into evil blight, create large buildings, add new sites or spread cultivation into wild areas.')
    ]
    for name, source, constraints in jobs:
        submit(name, improve_prompt, [(source, 'ACTUAL FINISHED FULL-RESOLUTION PNG, not a preview. Apply the same full-resolution improvement treatment used for the finished Nacre Crown: refine fine painted terrain, water, rock and vegetation detail while keeping the map exactly the same. ' + constraints + ' No new geography or landmarks; no text, labels, frame, compass or North Star. Preserve all existing terrain relationships and site scale.')])
elif mode == 'nacre-light-illustrated':
    submit('nacre-crown-light-illustrated-v1', '''Make a SMALL, restrained stylistic adjustment to IMAGE 1, the finished Nacre Crown map. The owner likes this map, but its photographic surface texture is slightly too realistic beside the lightly illustrated Vael map. IMAGE 2 is The Vael and supplies ONLY a reference for delicate drawn linework and hand-painted terrain treatment. Do not transfer its geography, palette, buildings, sites or composition.

THIS IS A LIGHT TOUCH, NOT A BIG RESTYLE. Preserve Nacre's existing rich colors, dimensional shading, detailed terrain, lighting, atmosphere, ocean depth, composition and essentially all its current painting. Nudge its rendering only a little toward an illustrated ink-and-paint fantasy map: add subtle fine drawn contours to major coast/cliff edges, mountain folds and a selection of canopy boundaries; gently interpret the finest photographic rock, foliage and water microtexture as elegant painted brushwork. Leave the bulk of the modeling and natural detail intact. The result should sit comfortably between the original Nacre painting and The Vael's line-drawing treatment, closer to Nacre's existing finish. Maintain high craft and crisp full-resolution detail.

Do not turn it into a cartoon, cel-shaded illustration, flat diagram, comic-book picture or a coarse outline drawing. No thick black outlines, universal heavy edge tracing, broad flat fills, posterization, blur, plastic smoothing or dramatic color changes. Linework is delicate, selective and integrated into the painting, rather than a dark filter over the image. Do not impose a muted earth-tone wash. Retain varied emerald/jade/cool forest greens, the current warm/cool stone colors, natural foliage accents and the richly colored sea and shallows.

Preserve IMAGE 1's EXACT crescent coast, complete landmass, orientation, scale, ocean margins, eastern ridge/spine, inner rock shelves, cloud forest, wild clearings, river/stream courses, rocks, paths and all location positions. No landform changes and no new sites. This remains WILD high-fantasy terrain: no farmland, crop rows, orchard grids or agricultural terraces. No buildings or enlarged landmark icons. Preserve the original continental scale; do not enlarge trees or rocks for readability. Do not zoom, crop or move anything.

Return the same map at native landscape 4K, 5056 x 3392. No text, labels, frame, North Star, compass, north arrow, scale bar or inset.''', [
        ('nacre-crown-wild-color-v3-improved.png', 'IMAGE 1: The ACTUAL finished Nacre Crown PNG to adjust lightly. Preserve its geography, rich color, composition and most of its painted detail.'),
        ('the-vael-full-resolution-v1.png', 'IMAGE 2: The Vael, STYLE REFERENCE ONLY for delicate illustrated linework. Borrow a restrained hint of its drawing treatment, not a full transformation. Copy no geography, palette or structures.')])
elif mode == 'finished-avarra-cleanup':
    submit('avarra-full-resolution-v1-clean', '''Keep this EXACT map and its refined painted detail, colors, composition and geography. Remove ONLY the newly invented little brown conical/thatched huts around the pale scatter in the sheltered southeastern hollow, near 58-66 percent from the left and 69-77 percent down the image. This place is a BONE YARD, not a village, camp or collection of huts. Replace those little brown roof-like structures with matching wild grass/ground and just a few tiny pale bone flecks. Do not replace them with other buildings, tents, mushrooms, giant bones or grave markers. Keep this site minute and unobtrusive at continent scale.

Do not change the existing cave opening, ruined walls, the separate dry-coast cemetery farther east, the fine paths, any other site, or any land/river/forest/coast. Preserve every aspect of the enhanced fine detail and rich color elsewhere. Preserve the connected southern/southeastern hills and approved central river-island divisions. No delta, no micro-island maze, no farmland, no additional buildings or cave openings. No frame, no North Star or compass, no text or labels. Return the same native 4K landscape image.''', [
        ('avarra-full-resolution-v1.png', 'The actual full-resolution refinement. Make only the tiny bone-yard hut-removal correction; preserve its finished painting and all other locations.')])
elif mode == 'finished-serevain-cleanup':
    submit('serevain-full-resolution-v1-clean', '''Keep this exact refined Serevain painting, geography, richer fine texture, color and composition. Correct ONLY new oversized architecture and the enlarged cave illustration introduced by the refinement.

REMOVE the individually visible little houses, huts, settlement chains and big roofed entrances scattered across the central/southern terrace ledges and among the existing farm areas. They were not on the finished base map at this scale. Restore just the adjoining natural rock/ground texture in their small footprints. Do not replace them with other buildings, symbols, tents, towns or dots. Locations remain in separate map metadata and would be invisible on a continent.

Remove the huge new black/purple cavern-mouth illustration on the central basalt shelf, around 38 percent across and 60 percent down the canvas. Restore the existing natural basalt slope/rock surface at that spot, with only a minute dark rock fissure if necessary, not a giant pit or hollow. The region represents inhabited cavern margins, not a continent-sized excavation or evil blight. Do not reshape the shelf or change its broad elevation.

Preserve the entire enhanced terrain painting elsewhere: coastline, northwestern mountains and lake, high central shelf, western forest, eastern volcanic ridges, rivers, fine roads, existing cultivated terrace areas, tiny site positions, rich colors, lighting, shadows, detail and framing. Do not add, enlarge or relocate any landmark. Do not add farmland, deltas, islands or other geography. No frame, compass or North Star, no text or labels. Return the same native 4K landscape image.''', [
        ('serevain-full-resolution-v1.png', 'The actual refined map. Only remove new oversized architectural glyphs and the overgrown cave symbol; retain all fine terrain/water/forest detail.')])
elif mode == 'avarra-first':
    submit('avarra-from-scratch-v3', avarra_prompt, [
        ('avarra-v3-color-wireframe.png', 'IMAGE 1: GEOGRAPHY ONLY. Biome tint colors are diagram categories, NOT the painting palette. Small squares/dots are planning anchors, not visible labels.'),
        ('painted-continent-style-reference.jpg', 'IMAGE 2: PAINTED CRAFT ONLY. Do not copy its muted colors, geography or oversized architecture. Use the much richer varied colors requested in the prompt.')])
elif mode == 'avarra-improve':
    submit('avarra-from-scratch-v3-improved', improve_prompt, [
        ('avarra-from-scratch-v3.png', 'The actual newly painted Avarra image to improve. Preserve its full color palette, tiny site scale, coast and all geography.')])
elif mode == 'talon':
    submit('talon-try-2-no-frame-no-star-v1', talon_prompt, [
        ('talon-try-2.png', 'The exact ORIGINAL full-resolution map to edit. Preserve this version of the artwork.')])
elif mode == 'avarra-scale':
    submit('avarra-from-scratch-v3-final', '''Keep this exact rich, fully colored map and every aspect of its painted terrain exactly the same. Remove only the visible individual house/building drawings on the central orchard island and any other individually readable architecture. Fill those small areas with the adjoining orchard/green ground texture. At continental scale these houses would not be individually visible; separate Python keys identify their sites. Do not add any replacement buildings, dots, towns or landmarks. Preserve ALL color variation, deep sapphire water, turquoise shallows, emerald and jade foliage, gold meadow, purple/rose/copper grove accents, lavender rock, fine shading and painted texture. Preserve the exact coast, islands, rivers, marshes, terrain, vegetation, orchard regions, fine routes, composition and framing. No other changes. No frame, no North Star, no compass, no text or labels. Return the same native landscape 4K.''', [
        ('avarra-from-scratch-v3-improved.png', 'The actual new two-pass Avarra painting. Preserve its rich colors and all geography; only eliminate individually oversized architectural symbols.')])
elif mode == 'nacre-color':
    submit('nacre-crown-wild-color-v3', '''Repaint IMAGE 1 as the same Nacre Crown continent with much richer, varied fantasy color and genuinely WILD terrain. Preserve its exact crescent/hook silhouette, orientation, framing, complete shoreline, eastern mountain spine, sea cliffs, natural valleys, river courses and broad cloud-forest distribution. IMAGE 2 is COLOR QUALITY ONLY: its rich blues, turquoise, varied vegetation and warm/cool distinction show the desired color range. Do not copy its geography, orchards, agriculture or structures.

REMOVE ALL FARMLAND from IMAGE 1. Every rectangular crop plot, plowed stripe, planted row, orderly orchard grid, agricultural terrace, retaining wall and engineered stepped garden must disappear. Replace the entire cultivated upper-left/inner crescent with continuous wild cloud woodland, irregular fern meadows, mossy heath, natural flowering clearings, tangled forest margins, rock outcrops and organic gullies. These are wild Dungeons & Dragons high-fantasy regions. The left/inner slopes must not look like a cultivated rural landscape or commercial tree plantation. Replace parallel man-made terrace edges with irregular natural rock shelves and rounded wild slopes, keeping the same broad elevation and coast. Remove field-access grids; any surviving paths are very fine winding tracks. No farms, barns, fields, cultivation, rectangular enclosures, straight planting lines or replacement orchards anywhere.

COLOR: deep sapphire/cobalt ocean with luminous aquamarine and turquoise shallows; lush emerald, jade and cool blue-green cloud forest; varied spring-green wild meadows and deep moss; scattered plum, rose and copper natural foliage accents; cool slate and lavender-gray stone with warm peach-gold sunlit edges and deep blue-violet shaded cliffs. Show several distinct local hue families and rich saturation. Avoid a uniform muted olive/brown earth-tone wash, beige landscape, sepia tint or monochrome coloring. Keep refined dimensional painting, natural fine detail, fine ink and convincing relief. Evoke a wild magical fantasy continent with organic biome transitions; do not turn it into a flat diagram, neon terrain or a new cartoon style.

This is CONTINENT SCALE: individual houses and towers would be invisible. Do not add towns, building icons, landing-platform monuments, farms or oversized landmarks for readability. Do not create a seaport. Leave all site locations in their existing geographic areas without enlarging them. Retain the full coast with open ocean to every canvas edge. No frame, border, North Star, compass, north arrow, text, labels, title, scale bar or inset. Native landscape 4K, same 3:2 composition.''', [
        ('nacre-crown-closer-v2-final.png', 'IMAGE 1: Exact Nacre Crown map to edit. Preserve geography; eliminate ALL cultivated land, field rows and artificial agricultural terraces.'),
        ('avarra-from-scratch-v3-final.png', 'IMAGE 2: Varied rich COLOR QUALITY only. Do not transfer its terrain, farmland, orchards, roads, buildings or silhouette.')])
elif mode == 'nacre-improve':
    submit('nacre-crown-wild-color-v3-improved', improve_prompt, [
        ('nacre-crown-wild-color-v3.png', 'The actual revised wild Nacre Crown image to improve. Preserve its varied rich colors and WILD uncultivated terrain. No farmland, crop rows, agricultural terraces, orchards, huge architecture or new sites.')])
elif mode == 'avarra-southeast':
    submit('avarra-southeast-hills-v4', '''Edit the supplied APPROVED Avarra map. Its rich colors, painted style and most of its layout are already correct. Make ONE geographic revision: REPLACE THE ENTIRE SOUTHEAST DELTA AND EASTERN MARSH MAZE with continuous, connected, WALKABLE hilly coastal land suitable for Dungeons & Dragons adventures. Do not repaint the whole continent or redesign the other regions.

EDIT AREA: the lower-right/southeastern quadrant, including the many skinny island strips and water slits along the bottom-right shore, and the far-right/eastern projecting marsh maze. Turn these fragmented areas into a substantial continuous green, wooded, rocky hill country, attached broadly to the existing mainland. Fill the dozens of distributary channels, shallow lagoons, isolated marsh cells and micro-island gaps with solid natural ground. Retain the broad southeast/eastern land envelope, a few organic bays and the general continental silhouette, but simplify its shore to an irregular solid coast. NO DELTA FAN, NO ARCHIPELAGO, NO NETWORK OF TIDAL CREEKS. The new hills are moderate coastal relief, not an alpine wall. They must be connected overland to the central mainland without needing boats, stepping stones, bridges or arbitrary causeways everywhere.

PRESERVE THE MIDDLE: keep the approved central orchard/river islands and the main river channels dividing those central islands. The owner specifically likes those divisions. Do not fill or remove them. Keep the northwestern low ridges, northern country, western woodland, central island shapes, main upstream rivers and their established locations. At the transition to the new southeast hill country, keep only a narrow, physically readable river valley and a simple outlet where necessary. No water running uphill, no channels slicing across every ridge, no enormous multiply branching depositional fan around raised hills. Make gentle natural divides and minor gullies fit the terrain.

FOUR SMALL ADVENTURE SITES WITHIN THE NEW HILL COUNTRY: (1) a tiny dark cave opening in an inland rocky slope near the northwestern edge of the revised area; (2) a small group of broken ancient stone walls on a low ridge farther east; (3) a minute bone yard in a sheltered southern hollow, visible only as a few pale specks among stones; (4) a tiny old cemetery on dry coastal high ground, with a handful of small grave marks. All four are reachable by very fine winding footpaths from the mainland, with connected land between them. These are small quest sites on a CONTINENT, not giant foreground monuments. Each entire site should occupy only about 8-15 pixels across at native 5056-pixel width; individual bones, graves and building parts need not be readable. Do not use giant skull icons, huge ruin complexes, immense tombstones, cavern mouths the size of mountains or oversized architecture. Positions can be indexed later with separate keys; do not add labels now. Keep the new hill country WILD: natural forest clusters, flowering heath, grass, boulders and rocky slopes, not cultivated farmland, field rectangles or new orchard rows.

PRESERVE THE APPROVED PALETTE: deep sapphire ocean, luminous turquoise shallows, varied emerald/jade woodland, bright meadow, warm amber upland accents, slate/lavender rock and natural rose/copper foliage accents. Preserve the finely inked dimensional painted style, lighting and texture. Do not mute the colors, change art style, zoom, rotate, reframe, crop the coast, alter the western/northern land or enlarge any towns. No frame, no compass, no North Star, no text or labels, no numbers, no scale bar, no inset. Native landscape 4K, 5056 x 3392.''', [
        ('avarra-from-scratch-v3-final.png', 'EXACT APPROVED BASE TO EDIT. Preserve its central islands, major central channels, palette, painting style and all geography outside the southeast/eastern delta revision.')])
elif mode == 'avarra-southeast-refine':
    submit('avarra-southeast-hills-v4-refined', '''Keep this exact richly colored painted map. The new eastern/southeastern connected hill country is correct. Make only these two targeted corrections before final refinement:

1. Remove the REMAINING DELTA FINGERS and tiny water-maze islands along the LOWER/SOUTHERN edge, southwest of the new hill country (approximately 25-54 percent across and 72-94 percent down the image). Merge those skinny marsh fingers and little islets into broad continuous wild coastal ground connected to the adjoining land. Replace the maze with a simple irregular southern shore, a few natural coves, wild low hills, grasses and scattered woodland. Retain only the principal river channel around the approved central river islands and a single clean main outlet to the southern sea. Do NOT erase or merge the central orchard islands in the upper middle of the map, and do not erase the large approved central island divisions/main river corridors. Keep those broad divisions; eliminate the numerous minor branching coastal fingers, not the main rivers. Do not create another delta fan elsewhere.

2. The four adventure-site drawings in the southeastern hills are still too large for a CONTINENT. Shrink the cave opening (near 69 percent across, 50 percent down), ruined walls (75 percent across, 54 percent down), bone yard (61 percent across, 74 percent down) and cemetery (80 percent across, 71 percent down) by about 90 percent in WIDTH AND HEIGHT around their existing centers. Each WHOLE site should be a tiny 10-18-pixel mark at native 5056 width, not a big illustration. Restore natural rock, grass and forest in the spaces the oversized icons previously covered. The cave is a minute dark nick in the rock; the ruins a few tiny stone flecks; the bone yard a few tiny pale specks; the cemetery a tiny modest grey fleck cluster. Do not enlarge any grave, bone, skull or broken wall for readability. Keep their site positions and connected fine footpaths. Do not remove their locations or create new ones.

Everything else is already approved: retain the exact rich color, painting style, coast elsewhere, northwestern ridges, main river geometry, central islands, eastern hills, fine paths and framing. No farmland in the revised southern hills. No new buildings or giant symbols. No labels, no text, no frame, no compass or North Star. Return the same landscape native 4K image.''', [
        ('avarra-southeast-hills-v4.png', 'Edit only the remaining southern delta fingers and the oversized four site drawings. Preserve approved central river-island divisions and connected southeast hills.')])
elif mode == 'avarra-southeast-improve':
    submit('avarra-southeast-hills-v4-improved', improve_prompt, [
        ('avarra-southeast-hills-v4-refined.png', 'The actual revised Avarra map. Preserve the new connected walkable southern/southeastern hills and MINUTE cave/ruins/bone-yard/cemetery sites at their tiny size. Keep the main central river islands. Do not recreate any delta, coastal micro-island maze, farmland or huge architecture. Preserve its approved rich colors and painted style.')])
elif mode == 'avarra-southeast-final':
    submit('avarra-southeast-hills-v4-final', '''Keep the supplied map's improved painting, rich colors, coastline, hills, forests, river islands, drainage and composition EXACTLY the same. Correct ONLY accidental extra cave openings and oversized site symbols added by the improvement pass.

There must be exactly ONE modest cave entrance: retain the original small entrance at about 69 percent from the left and 50 percent down, in the northern rocky slope of the new southeastern hill country. Make that entrance a tiny dark nick rather than a huge cave-mouth icon. REMOVE every other cave, arched hole, pit or black mouth from all mountain and hill slopes. In particular remove the huge invented cave in the NORTHWESTERN ridge at about 42 percent across and 15 percent down; restore that small patch to uninterrupted natural shaded rock and its tiny existing headwater trickle. Fill the accidental additional holes on the southeastern ridges and coastal rocks with the adjoining rock texture. Do not remove rivers or reshape any ridge.

Keep ONLY the original four requested small southeastern adventure sites at their existing locations: that single cave entrance, the tiny ruins on the eastern ridge, the minute pale bone scatter in the sheltered southern hollow, and the little cemetery on dry southeast high ground. The cemetery must have only a few TINY grave marks, not enormous tombstone/bone objects. The bone yard is a few tiny pale specks, not a big settlement or grave-marker cluster. Ruins are a minute broken-stone fleck group, not a giant complex. Keep these site marks small enough to be unobtrusive at continent scale, and keep their fine path connections. Do not add further caves, ruins, villages or other landmarks.

Do not change anything else. Keep the new connected walkable southeast and southern coast, the approved central river-island divisions, all other land, the improved rich color, lighting, painterly finish, framing and fine detail. No delta, no micro-island maze, no new farmland, no frame, no compass or North Star, no text or labels. Return the same native 4K landscape image.''', [
        ('avarra-southeast-hills-v4-improved.png', 'The actual improved map. Preserve it; only remove accidental extra cave holes and return the four original site marks to modest continental scale.')])
else:
    raise ValueError('Unknown mode')
