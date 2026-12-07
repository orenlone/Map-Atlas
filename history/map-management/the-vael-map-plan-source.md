# The Vael continent map: current construction plan

Current delivery: [four clean 4K masters and Python keys](C:/temp-new-content/continent-maps/FINAL_MAP_DELIVERY.md). The render records below retain the history; the final delivery section supersedes their earlier stop/retry status.

The current coast, terrain, rivers, roads and location chart is [The_Vael_Continent_Layout.png](The_Vael_Continent_Layout.png), generated from [the shared geographic data](The_Vael_Continent_Layout.json). Use these together with the written relationships below. All data use a 100-by-80 planning grid; the coordinates express proposed composition rather than literal miles. No Lore Catalog ingestion is authorized.

The approved regional art remains `C:\temp-new-content\Vael-redo\harrowed-road-vey-elven-grounds-v1.png`. That folder retains only that approved image. The continent image is landscape 3:2 at native 4K, with the whole coast visible and ocean margins on all sides.

## Layout corrections from owner review

- Northern alpine ranges span the northern land, with connected ridges and passes; ice follows high ground and the cold headland.
- Ironwood country is inland and north of Oakhaven. Oakhaven stands near its southern edge, by the meeting of western and eastern forest drainage. The road goes north through the forest toward the mire, Dead Man's Curve and the Reliquary ascent.
- Thorne's Folly is west of that forest road. Old Ada-Rell Estate is northeast of Oakhaven; logging and flumes occupy its eastern river/forest side. Farmland and cattle grounds are southwest, market tents east/southeast, and the mill downstream southeast.
- The Drowned March is farther southeast of Oakhaven within the western basin drainage, distant from the Harrowed district. Do not turn all western wetlands into the March.
- The west road from the eastern district crosses foggy wet country and joins near a small access south of Dead Man's Curve, above the northern Ironwood margin. Do not divert that connection into Oakhaven.
- The existing eastern layout remains intact but is reduced to a seven-by-ten-and-a-half-unit district around x60-67,y33-43.5. Eagle's Nest is north of Talon; Talon north of the T; Vey southwest of the T on a wooded high shelf above the eastern valley; tiny meadow and Harrowed entrance southeast. Western swamp and eastern blight remain distinct.
- All settlements are very small compared with the continent. Buildings are miniature symbols. A source adventure map's enlarged locations do not establish enormous cities, mesas, forests, rivers or ruins at continent scale.
- Eastern coastal forest remains extensive north of Elen-Solaar. Living southern country continues well beyond the local Harrowed entrance. Avarra remains west, Serevain south, Nacre Crown offshore east; this map covers The Vael alone.

## Shared location chart

| Key | Location | x | y |
| --- | --- | --- | --- |
| W1 | Oakhaven | 27 | 52 |
| W2 | Thorne's Folly | 23 | 46 |
| W3 | Old Ada-Rell Estate | 33 | 43 |
| W4 | Spore-scarred Logging Camp | 34 | 47 |
| W5 | Timber flumes | 33 | 49 |
| W6 | Fallow farm | 23 | 54 |
| W7 | Reed cattle grounds | 24 | 57 |
| W8 | Miller's Watermill | 29 | 56 |
| W9 | Mud-market tents | 30 | 54 |
| N1 | Reliquary Grounds | 27 | 27 |
| N2 | Dead Man's Curve | 27 | 34 |
| N3 | West-road connection | 27 | 37 |
| N4 | Ghost Woods | 23 | 27 |
| N5 | Shrouded Road Mire | 27 | 39 |
| S1 | Drowned March | 32 | 62 |
| E1 | Eagle's Nest | 62.17 | 34.54 |
| E2 | Talon Outpost | 62.73 | 36.36 |
| E3 | T-junction | 63.01 | 37.9 |
| E4 | Vey upper buildings | 62.1 | 38.95 |
| E5 | Tiny meadow / east entrance | 65.18 | 40.8 |
| E6 | Ilyrath | 83 | 30 |

## Geographic source and drawing authority

Owner-provided `Hypothetical_Realm_Road_Map_4K.png` and `Sector 7 - v3 - w text.png` establish relative western placement. Their decorative sizes and superseded eastern architecture are not transferred. The corrected regional reference remains `C:\Work\DungeonDraft\Maps\Regional\HYPOTHETICAL_REALM_ROAD_MAP.md`. Exact coastline bends, drainage paths between regions, and continental coordinates remain proposed connective geography. The shared chart is the generation layout reference; painted maps are not used to determine its geometry.

## Render record

The first continent render is preserved as `the-vael-continent-landscape-v1.png`. It enlarged local landmarks and cropped the southern coast. The next render uses the corrected chart, full coast containment and tiny settlement symbols.

## Current continent render

[Landscape 4K map, version 2](the-vael-continent-landscape-v2.png), [generation prompt](the-vael-continent-landscape-v2.prompt.txt), and [clean generation wireframe](The_Vael_Continent_Generation_Wireframe.png). Native image dimensions: 5056 by 3392. The layout input was the analytic chart generated from the shared JSON; no previous painted map was supplied as a layout reference.

Visual review: the complete coastline is inside the frame; alpine ranges extend across the north and connect to the interior; Oakhaven is at the southern forest edge beside the river junction; the northern road and eastern forest tributary are recognizable; the eastern district and blight are reduced substantially from version 1. The output is text-free. Decorative settlement glyphs remain illustrative rather than measured footprints. Owner review remains open.

## Painted-style correction: version 3

[Version 3 landscape 4K](the-vael-continent-landscape-v3.png); [exact prompt](the-vael-continent-landscape-v3.prompt.txt). Vertex input 1 was the corrected analytic geographic wireframe; input 2 was the original painted continent version 1, explicitly assigned to style only. Native output is 5056 by 3392. No original or approved regional image was overwritten.

Visual result: the dimensional painted style is restored, and the western forest-edge settlement was adjusted. However, the image still follows version 1 too strongly for the eastern landmark scale and cropped southern edge. The complete geographic chart has not been faithfully realized. This remains a review render, not a replacement for the construction data; no further generation has been submitted after this significant geometry failure.

## Owner selection and improvement test

The owner selected [continent version 3](the-vael-continent-landscape-v3.png) to keep. Its original file remains unchanged.

A separate [landscape 4K improvement test](the-vael-continent-landscape-v3-improved-test.png) used that full-resolution map as its sole image input and the exact prompt `keep the exact same map but improve it`. Vertex added invented place names, additional buildings, a compass and a scale bar. These additions are experimental artwork, not approved lore; the test does not replace the selected original.

## Local Talon / elven-house edit attempt

The owner selected the text-free improvement-test map as the base, requesting the tower moved from Vey to just north of the T-junction and the two houses restored to clear elven styling. Native base dimensions: 5056 by 3392. The mask used separate small patches covering 0.48 percent of the image.

The Vertex request supplied the base image and same-size black/white guide. Result: `the-vael-continent-talon-correction-v1-vertex-edit.png`. The model ignored the guide, placed the tower far north of the requested road junction, and enlarged/moved the houses outside the intended patches. This attempt is rejected; the approved source is unchanged. Further editing is stopped for consultation. A crop restricted to Vey and the nearby T-junction is the proposed next approach, pending owner direction.

## Owner retained the Arctic tower / two further tests

The owner likes `the-vael-continent-talon-correction-v1-vertex-edit.png` and explicitly retained its northern Arctic tower as a separate additional landmark. It is not Talon Outpost. That original is preserved unchanged; no new landmark name or catalog ingestion is implied. This owner selection supersedes the earlier rejection of that image as a whole. Talon still belongs north of the local T-junction.

Two requested tests were already running from the earlier text-free base when the Arctic-tower selection arrived:

- [TRY 1](talon-try-1.png): one same-size black rectangle covering the Vey / T / Talon area, with a separate [wireframe document](talon-try-1-wireframe.md) and [wireframe drawing](talon-try-1-wireframe.png). Vertex redrew the local buildings and moved the outpost closer to the local junction, but it also drew a visible black rectangle border.
- [TRY 2](talon-try-2.png): exactness-preserving cleanup/fine-tune wording, without the mask. Vertex added extra elaborate buildings beyond the requested cleanup.

Both test outputs are native 5056 by 3392 and are saved as experiments; neither replaces the retained Arctic-tower version. These in-flight tests did not contain the Arctic tower in their input. No additional render has been submitted after the tests.

## Separate 4K continents: current batch

Owner direction: retain every map version; render the other three continents separately in the approved painted style, with generous ocean and no compass, north star, text or frame. The original continent location and biome wireframes supply the geometry; the current painted terrain crop supplies style only. Exact composition through Vertex is not guaranteed; a later canvas arrangement can preserve the finished artworks. No combined-map generation is requested as part of this batch.

| Continent | Current 4K master | Preview | Prompt |
| --- | --- | --- | --- |
| Avarra | [avarra-4k-v1-clean.png](avarra-4k-v1-clean.png) | [Preview](avarra-4k-v1-clean-preview.jpg) | [Prompt](avarra-4k-v1-clean.prompt.txt) |
| Serevain | [serevain-4k-v1.png](serevain-4k-v1.png) | [Preview](serevain-4k-v1-preview.jpg) | [Prompt](serevain-4k-v1.prompt.txt) |
| The Nacre Crown | [nacre-crown-4k-v1.png](nacre-crown-4k-v1.png) | [Preview](nacre-crown-4k-v1-preview.jpg) | [Prompt](nacre-crown-4k-v1.prompt.txt) |

All three current masters are native 5056 by 3392 PNGs. Visual checks confirmed complete landmasses with surrounding ocean, no printed names, no outer frame and no compass/north-star decoration. The Avarra cleanup removes its first render's labels and unrelated right-edge shoreline and returns its exaggerated peaks to lower wooded ridges. Both the initial and cleaned Avarra versions remain saved. All earlier Vael, world-map and test versions remain saved. The source geography for this batch is `Other_Continents_Layout.json`; its three clean generation wireframes remain alongside the masters.

## Closer, refined versions and Python keys: final delivery

The earlier transient failures were retried sequentially. All three closer continents now have native 5056 x 3392 outputs, the owner's exact Vertex improvement pass, and a final architecture-scale cleanup. The improvement pass re-expanded some buildings; that cleanup removed individually visible architecture while retaining the improved terrain and recorded site positions. Python codes identify those small sites.

The Vael clean version preserves the selected `talon-try-1-no-border.png` artwork, removing its frame, compass and remaining compass blemish. Its architecture was retained as requested for that exact-image edit.

See [the final delivery index](C:/temp-new-content/continent-maps/FINAL_MAP_DELIVERY.md) for the four clean masters, keyed copies, transparent layers, location lists and verification. All prior images and prompts remain retained. Combined-world assembly is a later choice; no further world render is part of this batch. No Lore Catalog ingestion occurred.

## Latest owner-requested color and alternate-source revisions

Avarra was repainted from its analytical wireframe with a richer varied palette, then its actual rendered PNG received the exact improvement pass and a scale cleanup. The new output is `avarra-from-scratch-v3-final.png`. The exact `talon-try-2.png` was independently resubmitted at full resolution for frame/North Star removal and detail refinement; its output is `talon-try-2-no-frame-no-star-v1.png`. Both are native 5056 × 3392, with every preceding version preserved. See the top of the delivery index for these revisions. The older keyed set continues to refer to its original sources.

## Nacre Crown wild-terrain correction

Owner direction removes farmland from the Nacre map. The new `nacre-crown-wild-color-v3-improved.png` replaces cultivated plots and ordered orchards with wild woodland, meadows and rock, uses richer colors, and includes the actual revised-image improvement pass. Native size is 5056 × 3392. Both revision stages and all earlier versions remain saved; see the delivery index.

## Avarra southeast: connected adventure terrain

The owner approves Avarra's richer color and central island divisions but rejects the fragmented southeast delta and eastern marsh maze. Those coastal areas are being replaced with connected, walkable wild hills containing a small cave entrance, ruins, bone yard and cemetery, with fine overland paths. This owner-directed change supersedes old southeast delta/marsh-maze instructions in earlier prompts and analytic guides; keep the central islands and their main channels. Preserve the rest of the map and its palette, and improve the actual revised image.

Permanent design rules are recorded in `AGENTS.md` and `MAP_GENERATION_WORKFLOW.md`: readable drainage and terrain, useful overland access, no gratuitous coastal micro-islands, rich varied color, wild high-fantasy areas and tiny continental-scale sites. All prior artwork remains retained. Earlier map-key coordinates remain attached to their own source maps and are not automatically valid for the revised coastal geography.

## Finished-map full-resolution refinements

The owner requested the finished Vael, Avarra and Serevain receive the same full-resolution improvement method as the liked Nacre Crown. [The current four-map set](C:/temp-new-content/continent-maps/Full_Resolution_Map_Set_v1.md) links the selected native 5056 × 3392 images, previews and validation. Actual full PNG inputs were used. Targeted Avarra/Serevain cleanup removes unwanted refinement additions; both raw and cleaned outputs are retained. All source images remain unchanged.
